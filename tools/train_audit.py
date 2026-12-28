"""Prospective validation and the disabled-by-design aggregate handoff.

There is no live train merge transport. The only executor below is a local
rehearsal whose compare-and-swap operates inside a disposable bare graph.
"""
from __future__ import annotations

import hmac
import importlib.metadata
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import nightly_integration as gate
from integration_train import assemble, isolate, merge_commit, verify_combination
from train_author import Refusal, WHITESPACE, canonical, digest, sha256
from train_gate import (
    Reservation, controls, live_pr, now, persist, recheck, require_protections, trusted_push, verify_runtime,
)

LOCAL_CHECK = "Local prospective integration validation"


def environment_receipt(graph, base: str) -> dict:
    """Local evidence only. Actions still installs with --require-hashes."""
    lock = graph.git("show", f"{base}:tools/requirements-validation.txt", raw=True)
    versions = {}
    for line in lock.decode().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        name, expected = line.split()[0].split("==")
        try:
            actual = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError as exc:
            raise Refusal(f"Missing locked dependency {name}", "infrastructure") from exc
        if actual != expected or "--hash=sha256:" not in line:
            raise Refusal(f"Dependency mismatch for {name}", "infrastructure")
        versions[name] = actual
    if not versions:
        raise Refusal("Empty dependency lock", "infrastructure")
    return {"python": sys.version, "platform": sys.platform, "dependencies": versions,
            "requirements_sha256": sha256(lock), "git": graph.git("--version")}


def failure_kind(name: str, code: int, directory: Path, head: str) -> str:
    """Only a completed, attributable validation failure justifies a costly split."""
    if name in {"whitespace", "delta"} and code == 2:
        return "validator"
    if code != 1:
        return "infrastructure"
    try:
        if name == "validate":
            data = json.loads((directory / "audit-timings.json").read_bytes())
            if (data["audited_commit"] == head and data["outcome"] == "failure"
                    and any(line.startswith(b"FAIL: ") for line in (directory / "validate.log").read_bytes().splitlines())):
                return "validator"
        if name == "regressions":
            data = json.loads((directory / "tests.json").read_bytes())
            if (data["commit"] == head and data["tests_run"] == data["discovered_tests"]
                    and not data["skipped"] and not data["errors"] and data["failures"]):
                return "validator"
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return "infrastructure"


def audit_environment(scratch: Path, branch: str, operation: str) -> dict[str, str]:
    """Keep host credentials and local Git overrides out of every audit process."""
    env = {k: v for k, v in os.environ.items() if k.upper() in {
        "PATH", "SYSTEMROOT", "COMSPEC", "WINDIR", "PATHEXT", "TMP", "TEMP", "TMPDIR",
        "LANG", "LC_ALL", "LD_LIBRARY_PATH",
    }}
    env.update(PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", GIT_CONFIG_NOSYSTEM="1",
               GIT_CONFIG_GLOBAL=os.devnull, GIT_TERMINAL_PROMPT="0",
               MANGA_ANIME_TEST_TMP=str(scratch), AUDIT_EVENT="push", AUDIT_BRANCH=branch)
    # The suite deliberately creates replacement refs in a different temporary
    # repository to prove the immutable reader's --no-replace-objects behavior.
    if operation != "regressions":
        env["GIT_NO_REPLACE_OBJECTS"] = "1"
    return env


def audit_commit(graph, base: str, staging: dict, deadline: float, directory: Path) -> dict:
    """Run the exact current audit commands, including full discovery and whitespace."""
    head = staging["head"]
    if graph.tree(head) != staging["tree"] or controls(graph, head) != controls(graph, base):
        raise Refusal("Prospective code or tree differs", "race")
    verify_runtime(graph, base)
    environment = environment_receipt(graph, base)
    # Never import or execute tools from a member. Only the verified main tool
    # tree can be checked out here and no review, GitHub or CI token is passed.
    checkout = directory / "checkout"
    scratch = directory / "tests"
    scratch.mkdir()
    timings = {}

    def run(name, *command):
        start = time.monotonic()
        if start >= deadline:
            raise Refusal("Audit budget exhausted", "timeout")
        try:
            log = directory / f"{name}.log"
            env = audit_environment(scratch, staging["branch"], name)
            with log.open("wb") as stream:
                process = subprocess.run(command, cwd=directory if name == "clone" else checkout,
                                         env=env, stdout=stream, stderr=subprocess.STDOUT,
                                         timeout=deadline - start, check=False)
            if process.returncode:
                kind = failure_kind(name, process.returncode, directory, head)
                raise Refusal(f"{name} failed (exit {process.returncode}), inspect {log.name}", kind)
        except subprocess.TimeoutExpired as exc:
            raise Refusal(f"{name} timed out", "timeout") from exc
        finally:
            timings[name] = time.monotonic() - start

    def reject_replacements(name):
        run(name, "git", "for-each-ref", "--format=%(refname)", "refs/replace/")
        if (directory / f"{name}.log").read_bytes():
            raise Refusal("Unexpected replacement ref in audit checkout", "infrastructure")

    run("clone", "git", "clone", "--shared", "--no-checkout", "--no-tags", "-c", "core.longpaths=true",
        "-c", "core.autocrlf=false", "-c", "core.safecrlf=true", str(graph.directory), str(checkout))
    run("pin", "git", "update-ref", "refs/remotes/origin/main", base)
    run("checkout", "git", "checkout", "--detach", head)
    run("history", "git", "rev-parse", "--is-shallow-repository", "HEAD", "origin/main")
    if (directory / "history.log").read_text().splitlines() != ["false", head, base]:
        raise Refusal("Wrong checkout, integration base or incomplete history", "infrastructure")
    run("validate", sys.executable, "tools/validate_repository.py", "--phase", "current", "--snapshot",
        "commit", "--commit", head, "--repo", ".", "--result-json", str(directory / "audit-result.json"),
        "--timings-json", str(directory / "audit-timings.json"))
    reject_replacements("before_tests")
    run("regressions", sys.executable, "tools/audit_execution.py", "--snapshot", "commit", "--commit",
        head, "--report-json", str(directory / "tests.json"))
    reject_replacements("after_tests")
    run("whitespace", "git", "show", "--check", "--format=", head, "--", *WHITESPACE)
    if base != head:
        run("delta", "git", "diff", "--check", base, head, "--", *WHITESPACE)
    run("clean", "git", "diff", "--exit-code", head, "--")
    result = json.loads((directory / "audit-result.json").read_bytes())
    tests = json.loads((directory / "tests.json").read_bytes())
    if (result.get("audited_commit") != head or result.get("integration_state") != "success"
            or result.get("deferred_routing_paths") != [] or tests.get("commit") != head
            or tests.get("outcome") != "success" or not tests.get("tests_run")
            or tests["tests_run"] != tests.get("discovered_tests")
            or any(tests.get(k) != 0 for k in ("skipped", "errors", "failures", "unexpected_successes"))):
        raise Refusal("Incomplete validation or regression evidence", "validator")
    return {"check": LOCAL_CHECK, "published": False, "head": head, "tree": staging["tree"],
            "base": base, "environment": environment, "tests": tests["tests_run"],
            "reports_sha256": {p.name: sha256(p.read_bytes()) for p in directory.glob("*.json")},
            "timings": timings, "finished": now(), "outcome": "success"}


def run_local_audit(graph, plan: dict, path: Path, key: bytes) -> None:
    verify_combination(graph, plan, key)
    plan.update(outcome="auditing_locally", tier_b={"check": LOCAL_CHECK, "started": now()})
    persist(path, plan)
    started = time.monotonic()
    deadline = started + 3600

    def audit(staging: dict, end: float) -> dict:
        with tempfile.TemporaryDirectory(prefix="train-audit-") as temp:
            directory = Path(temp)
            try:
                return audit_commit(graph, plan["base"], staging, end, directory)
            finally:
                preserve_reports(directory, path, staging["id"][:12])

    try:
        plan["tier_b"].update(audit(plan["staging"], deadline))
        plan["outcome"] = "local_audit_passed"
    except Refusal as exc:
        plan["tier_b"].update(outcome="failure", kind=exc.kind, reason=str(exc))
        plan["outcome"] = "local_audit_failed"
        persist(path, plan)
        if exc.kind == "validator":
            def probe(subset, end):
                return audit(assemble(graph, plan["base"], subset, deadline=end), end)
            stopped = time.monotonic()
            plan["isolation"] = isolate(plan["members"], probe, min(deadline, stopped + 1200),
                                        previous_seconds=stopped - started)
        raise
    finally:
        persist(path, plan)


def preserve_reports(directory: Path, path: Path, label: str) -> None:
    """Keep receipts and failures outside Git. Never emit candidate text into Actions."""
    for log in directory.iterdir():
        if log.is_file() and log.suffix in {".json", ".log"}:
            target = path.with_name(f"{path.stem}-{label}-{log.name}")
            target.write_bytes(log.read_bytes())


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
