"""Offline model of an owner-approved handoff, used only by tests and replay.

The protected request produces data. Its only executor uses local Git refs
inside a disposable repository. There is no remote merge adapter.
"""
from __future__ import annotations

import hmac
import os
import secrets
import time
from pathlib import Path

import nightly_integration as gate
from integration_train import merge_commit, verify_combination
from train_author import Refusal, canonical, digest
from train_gate import RESERVED, live_pr, now, persist, recheck, trusted_push, verify_runtime

CONTINUING_RULESET = 25700804


def require_protections(api) -> None:
    repository = api.request("GET", "")
    if (repository.get("full_name") != gate.REPOSITORY or repository.get("default_branch") != "main"
            or api.request("GET", "/user").get("login") != gate.OWNER):
        raise gate.Halt("Wrong repository, default branch or principal")
    main = api.request("GET", f"rulesets/{gate.MAIN_RULESET_ID}")
    gate.protection_method(main, repository)
    if main.get("bypass_actors") != []:
        raise gate.Halt("Main protection bypass list is unreadable or nonempty")
    rules = api.request("GET", f"rulesets/{CONTINUING_RULESET}")
    refs = rules.get("conditions", {}).get("ref_name", {})
    if (rules.get("id") != CONTINUING_RULESET or rules.get("target") != "branch"
            or rules.get("enforcement") != "active" or rules.get("bypass_actors") != []
            or rules.get("current_user_can_bypass") != "never" or refs.get("exclude") != []
            or not {"refs/heads/series/**", "refs/heads/studies/**", f"refs/heads/{RESERVED}**"}
            <= set(refs.get("include", []))
            or not {"non_fast_forward", "deletion"} <= {r["type"] for r in rules.get("rules", [])}):
        raise gate.Halt("Continuing and staging ref protection is unverified")


class Reservation:
    """One writer per shared, trusted store. No TTL or automatic orphan takeover.

    All writers must use the SAME atomic-create filesystem. Use a single
    exclusive file so failure to remove a directory cannot lose its holder.
    A private runner's disk is only suitable for the disposable rehearsal.
    """
    def __init__(self, shared: Path, train_id: str):
        self.path = shared / "integration-writer"
        self.token = train_id + "-" + secrets.token_hex(16)

    def acquire(self) -> None:
        try:
            with self.path.open("x", encoding="ascii") as stream:
                stream.write(self.token)
                stream.flush()
                os.fsync(stream.fileno())
        except (FileExistsError, IsADirectoryError):
            raise gate.Halt("Integration writer already reserved or awaiting recovery") from None
        except OSError as exc:
            # An uncertain creation may already have left an exclusive marker.
            raise gate.Halt("Cannot confirm writer reservation, reconcile before retrying") from exc

    def verify(self) -> None:
        try:
            current = self.path.read_bytes()
        except OSError as exc:
            raise gate.Halt("Unreadable writer reservation") from exc
        if current != self.token.encode("ascii"):
            raise gate.Halt("Lost writer reservation")

    def release(self) -> None:
        self.verify()
        self.path.unlink()


def owner_subject(plan: dict, number: int, receipt: dict, reservation: Reservation) -> dict:
    return {"repository": gate.REPOSITORY, "base": plan["base"], "stage_pr": number,
            "controls": plan["controls"], "base_audit": plan["base_audit"],
            "staging": plan["staging"], "audit": receipt, "reservation": reservation.token,
            "scope": "disposable-rehearsal", "owner": gate.OWNER}


def protected_request(api, graph, plan: dict, key: bytes, number: int, reservation: Reservation,
                      approval: str, owner_key: bytes, permissions: dict) -> tuple[str, dict]:
    """Build a protected merge intent, never an API write. Re-derive every input."""
    reservation.verify()
    if (len(owner_key) < 32 or hmac.compare_digest(key, owner_key) or permissions != {
        "contents": "write", "pull_requests": "write", "actions": "read",
        "statuses": "read", "administration": "read",
    }):
        raise gate.Halt("Independent owner acceptance or exact credential scope unavailable")
    verify_combination(graph, plan, key)
    stage, base = plan["staging"], plan["base"]
    verify_runtime(graph, base)
    worker = gate.Integrator(api, graph, preview=True)
    worker.access_check()
    require_protections(api)

    def check_stage():
        pr = live_pr(api, {"branch": stage["branch"], "head": stage["head"], "pr": number})
        if (pr.get("mergeable") is not True or pr.get("mergeable_state") != "clean"
                or pr["base"]["sha"] != base or graph.tree(stage["head"]) != stage["tree"]):
            raise Refusal("Staging PR is not ready on the pinned base", "race")

    check_stage()
    receipt = trusted_push(api, graph, base, stage["branch"], stage["head"])
    subject = owner_subject(plan, number, receipt, reservation)
    if not hmac.compare_digest(approval, hmac.digest(owner_key, canonical(subject), "sha256").hex()):
        raise Refusal("Owner did not accept this exact reservation and audited plan")
    recheck(api, graph, plan, key)
    require_protections(api)
    check_stage()
    if (api.head("main") != base
            or trusted_push(api, graph, base, stage["branch"], stage["head"]) != receipt):
        raise Refusal("Staging audit or main changed", "race")
    reservation.verify()
    plan.update(trusted_tier_b=receipt, acceptance={"owner": gate.OWNER, "scope": subject["scope"],
                "subject_sha256": digest(subject), "verified_at": now()})
    return f"pulls/{number}/merge", {"sha": stage["head"], "merge_method": "merge"}


def verify_integrated(api, graph, plan: dict, merged: str, path: Path, *, wait_seconds=1800) -> None:
    """An ambiguous result, mismatch, timeout or failed C leaves the halt in place."""
    post = {"merge": merged, "started": now(), "audit": None}
    plan.update(outcome="integrated_unverified", post_integration=post)
    persist(path, plan)
    try:
        _confirm_integration(api, graph, plan, merged, wait_seconds)
    except Exception as exc:
        post.update(kind=getattr(exc, "kind", "verification"), reason=str(exc), stopped=now())
        raise
    else:
        post["finished"] = now()
        plan["outcome"] = "verified_pending_release"
    finally:
        persist(path, plan)


def _confirm_integration(api, graph, plan: dict, merged: str, wait_seconds: int) -> None:
    stage, post = plan["staging"], plan["post_integration"]
    parents = graph.git("show", "-s", "--format=%P", gate.exact_sha(merged)).split()
    post.update(parents=parents, tree=graph.tree(merged))
    if (parents != [plan["base"], stage["head"]] or post["tree"] != stage["tree"]
            or not all(graph.ancestor(m["head"], merged) for m in plan["members"])):
        raise gate.Halt("Integrated ancestry or tree mismatch, stop and repair forward")
    end = time.monotonic() + wait_seconds
    while True:
        if api.head("main") != merged:
            raise gate.Halt("Main moved before verification")
        status = api.status(merged)
        if status and status.get("state") != "pending":
            post["audit"] = trusted_push(api, graph, merged, "main", merged)
            break
        remaining = end - time.monotonic()
        if remaining <= 0:
            raise Refusal("Timed out waiting for the main audit, stop and repair forward", "timeout")
        time.sleep(min(15, remaining))
    post["members"] = []
    train_merges = {step["commit"] for step in stage["merges"]} | {merged}
    for member in plan["members"]:
        current = api.head(member["branch"])
        pr = api.request("GET", f"pulls/{member['pr']}")
        if (pr["head"]["ref"] != member["branch"] or pr["head"]["repo"]["full_name"] != gate.REPOSITORY
                or pr["base"]["ref"] != "main" or pr["base"]["repo"]["full_name"] != gate.REPOSITORY
                or pr["number"] != member["pr"] or pr["user"]["login"] != gate.OWNER):
            raise gate.Halt("Constituent PR identity changed")
        reported = pr.get("merge_commit_sha")
        outcome = "inspect_pr"
        if current != member["head"] or pr["head"]["sha"] != member["head"]:
            outcome = "preserve_advanced_branch"
        elif (pr.get("merged") is True and pr.get("state") == "closed" and reported in train_merges
              and graph.ancestor(member["head"], reported) and graph.ancestor(reported, merged)):
            outcome = "provider_recognized"
        post["members"].append({"pr": member["pr"], "integrated_head": member["head"],
                                "observed_head": current, "pr_head": pr["head"]["sha"],
                                "provider_merge": reported, "disposition": outcome})
    if api.head("main") != merged or trusted_push(api, graph, merged, "main", merged) != post["audit"]:
        raise gate.Halt("Main verification changed during reconciliation")


def rehearse(api, graph, plan: dict, key: bytes, number: int, reservation: Reservation, path: Path,
             approval: str, owner_key: bytes, permissions: dict, *, wait_seconds=0) -> None:
    """Exercise the endpoint contract with local compare-and-swap only.

    No ref used here is a production branch. A reservation remains held on
    interruption or failure. Discard a failed rehearsal, never replay a write.
    """
    if path.exists() or plan.get("outcome") not in {"constructed_preview", "local_audit_passed"}:
        raise gate.Halt("Rehearsal already attempted or not admitted")
    route, payload = protected_request(api, graph, plan, key, number, reservation,
                                       approval, owner_key, permissions)
    plan.update(outcome="merge_requested", request={"path": route, **payload})
    persist(path, plan)
    stage = plan["staging"]
    merged = merge_commit(graph, stage["tree"], plan["base"], payload["sha"], f"Rehearse aggregate #{number}")
    reservation.verify()
    try:
        # Model expected-head + strict up-to-date protection, not a multi-ref
        # comparison of the member branches (which GitHub does not provide).
        graph.git("update-ref", "--stdin", input_text=(
            f"verify refs/heads/{stage['branch']} {payload['sha']}\n"
            f"update refs/rehearsal/main {merged} {plan['base']}\n"
        ))
    except gate.GitError as exc:
        plan.update(outcome="unconfirmed", kind="race" if (
            graph.git("rev-parse", "refs/rehearsal/main") != plan["base"]
            or graph.git("rev-parse", "refs/heads/" + stage["branch"]) != payload["sha"]
        ) else "infrastructure")
        persist(path, plan)
        raise gate.Halt("Update not confirmed, inspect without retrying") from exc
    verify_integrated(api, graph, plan, merged, path, wait_seconds=wait_seconds)
    try:
        reservation.release()
    except (OSError, gate.Halt) as exc:
        plan.update(outcome="release_unconfirmed", kind="reservation", error=type(exc).__name__,
                    reason="Writer release unconfirmed after verification, reconcile without replaying the merge")
        persist(path, plan)
        raise gate.Halt(plan["reason"]) from exc
    plan.update(outcome="rehearsal_verified", reservation_released_at=now())
    persist(path, plan)
