"""Read-only admission and verification boundaries for the analytical train.

The controller has no aggregate GitHub writer. A shared reservation and an
independent owner decision are mandatory even in the disposable rehearsal.
"""
from __future__ import annotations

import hmac
import json
import os
import re
import secrets
import urllib.parse
from datetime import datetime, timedelta, timezone
from pathlib import Path

import nightly_integration as gate
from character_index_core import decode_json
from train_author import Refusal, canonical, digest, sha256, snapshot
from validate_repository import TRAIN_CONTROL_PATH, TRAIN_POLICY, validate_train_controls

REVIEW_SCHEMA = "analytical-train-review/v1"
CONTINUING_RULESET = 25700804
RESERVED = TRAIN_POLICY["staging_prefix"]
TRUSTED_PATHS = ("tools", ".github", "governance/repository-controls", "governance/policies",
                 "governance/schemas", "AGENTS.md", ".gitattributes")
TOOLS = Path(__file__).resolve().parent
LOADED = {
    "tools/" + path.name: sha256(path.read_bytes())
    for path in (*TOOLS.glob("*.py"), TOOLS / "requirements-validation.txt")
}
REQUIRED_FINDINGS = {
    "complete_diff_and_evidence": "accepted",
    "authority_and_supersession": "reviewed",
    "source_rights_provenance": "unchanged",
    "character_repair": "none",
    "interpretive_ambiguity": "none",
    "owner_decision_required": False,
    "dependencies": [],
}


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def instant(value: str) -> datetime:
    if not isinstance(value, str):
        raise Refusal("Missing receipt time")
    try:
        stamp = datetime.fromisoformat(value)
    except ValueError as exc:
        raise Refusal("Invalid receipt time") from exc
    if stamp.tzinfo is None:
        raise Refusal("Receipt requires an offset")
    return stamp


def controls(graph, base: str) -> dict:
    entries = graph.git("ls-tree", "-z", gate.exact_sha(base), "--", *TRUSTED_PATHS)
    result = {}
    for item in entries.split("\0"):
        if item:
            header, path = item.split("\t", 1)
            result[path] = gate.exact_sha(header.split()[-1])
    if result.keys() != set(TRUSTED_PATHS):
        raise gate.Halt("Missing trusted train inputs")
    return result


def verify_runtime(graph, base: str) -> None:
    graph.verify_runtime(base)
    trusted = snapshot(graph, base, paths={TRAIN_CONTROL_PATH}, prefixes=("tools/", ".github/workflows/"))
    hashes = {p: sha256(entry.data) for p, entry in trusted.entries.items()
              if p.startswith("tools/") and p.count("/") == 1
              and (p.endswith(".py") or p == "tools/requirements-validation.txt")}
    if hashes != LOADED or validate_train_controls(trusted):
        raise gate.Halt("Current main does not match the loaded train tools or preview-only policy")


def check_pr(pr: dict, *, branch: str, head: str, number: int) -> None:
    if (type(number) is not int or number <= 0 or not isinstance(pr.get("labels"), list)
            or not (pr["head"].get("repo") or {}).get("full_name")):
        raise Refusal("Missing PR identity, source repository or labels")
    gate.Integrator.allowed_pr(pr)
    if (pr["head"]["ref"] != branch or pr["head"]["sha"] != head or pr["number"] != number
            or pr["base"]["repo"]["full_name"] != gate.REPOSITORY or pr.get("draft") is not False):
        raise Refusal("PR number, repository, draft, branch or head changed", "race")
    labels = {label["name"].casefold() for label in pr["labels"]}
    if "nightly-hold" in labels:
        raise Refusal("Owner hold")
    if {"character-repair", "substantive"} & labels:
        raise Refusal("Outstanding character repair or substantive decision")


def live_pr(api, member: dict) -> dict:
    branch, head, number = member["branch"], member["head"], member["pr"]
    query = urllib.parse.urlencode({"state": "open", "head": gate.OWNER + ":" + branch})
    matches = api.pages("pulls?" + query)
    if len(matches) != 1 or api.head(branch) != head:
        raise Refusal("Missing, duplicate or advanced branch PR", "race")
    check_pr(matches[0], branch=branch, head=head, number=number)
    pr = api.request("GET", f"pulls/{number}")
    check_pr(pr, branch=branch, head=head, number=number)
    if "created_at" in member and pr["created_at"] != member["created_at"]:
        raise Refusal("PR creation time differs from admission order", "race")
    return pr


def same_audit_inputs(graph, base: str, head: str) -> bool:
    """A stale branch may carry old analytics, never a different audit implementation."""
    return not graph.git("diff", "--name-only", "-z", gate.exact_sha(base), gate.exact_sha(head), "--",
                         *TRUSTED_PATHS)


AUDIT_JOBS = {
    "Read-only integrity and publication audit": [
        "Check out the exact public commit", "Install hash-locked validation dependencies",
        "Validate authored content or the exact integration commit", "Summarize audit execution",
    ],
    "Report the result on the audited commit": ["Publish only the exact audit status"],
}


def execution_receipt(api, run: dict, status: dict) -> dict:
    """Require the bound attempt's actual jobs, steps and positive test count."""
    data = api.request("GET", f"actions/runs/{run['id']}/attempts/{run['run_attempt']}/jobs")
    rows = data.get("jobs") if isinstance(data, dict) else None
    if (not isinstance(rows, list) or type(data.get("total_count")) is not int
            or data["total_count"] != len(AUDIT_JOBS) or len(rows) != len(AUDIT_JOBS)
            or any(not isinstance(job, dict) for job in rows)):
        raise Refusal("Incomplete audit job inventory", "audit")
    jobs = {}
    for job in rows:
        name = job.get("name")
        steps = job.get("steps")
        if (not isinstance(name, str) or name not in AUDIT_JOBS or name in jobs
                or type(job.get("id")) is not int or type(job.get("run_attempt")) is not int
                or job["id"] <= 0 or job["id"] in jobs.values() or job.get("run_id") != run["id"]
                or job.get("run_attempt") != run["run_attempt"] or job.get("head_sha") != run["head_sha"]
                or not isinstance(steps, list)
                or any(not isinstance(item, dict) or not isinstance(item.get("name"), str)
                       or item.get("status") != "completed" or item.get("conclusion") != "success"
                       for item in [job, *steps])
                or [s.get("name") for s in steps if s.get("name") not in {"Set up job", "Complete job"}]
                != AUDIT_JOBS[name]):
            raise Refusal("Wrong attempt, missing, skipped or unsuccessful audit step", "audit")
        jobs[name] = job["id"]
    counts = r"([1-9][0-9]*) tests, 0 failed, 0 errors, 0 skipped"
    pattern = (r"Authored content passed \(" + counts + r"\); awaiting housekeeping to regenerate routing outputs"
               if status["state"] == "pending" else "Exact commit passed the repository audit: " + counts)
    description = status.get("description")
    match = re.fullmatch(pattern, description) if isinstance(description, str) else None
    if not match:
        raise Refusal("Missing or unsuccessful regression totals", "audit")
    return {"jobs": jobs, "tests": int(match[1])}


def trusted_push(api, graph, base: str, branch: str, sha: str, *, pending=False, observed=None) -> dict:
    """Use the newest exact status AND push run. Dispatch is not an exact push."""
    status = api.status(sha) if observed is None else observed[0]
    state = "pending" if pending else "success"
    if not status or status.get("context") != gate.AUDIT or status.get("state") != state:
        raise Refusal(f"Missing {state} {gate.AUDIT} on {sha}", "audit")
    run = api.audit_run(sha, status) if observed is None else observed[1]
    latest = api.source_audit(branch, sha)
    if (not run or not latest or run.get("event") != "push" or run.get("head_branch") != branch
            or run.get("head_sha") != sha or run.get("path") != gate.AUDIT_WORKFLOW
            or run.get("workflow_id") != gate.AUDIT_WORKFLOW_ID
            or run.get("repository", {}).get("full_name") != gate.REPOSITORY
            or run.get("head_repository", {}).get("full_name") != gate.REPOSITORY
            or run.get("actor", {}).get("login") != gate.OWNER
            or run.get("triggering_actor", {}).get("login") != gate.OWNER
            or type(run.get("id")) is not int or type(status.get("id")) is not int
            or type(run.get("run_attempt")) is not int or run["run_attempt"] < 1
            or status.get("target_url") != f"https://github.com/{gate.REPOSITORY}/actions/runs/{run['id']}"
            or run.get("status") != "completed" or run.get("conclusion") != "success"
            or any(run.get(field) != latest.get(field) for field in ("id", "run_attempt", "status", "conclusion"))
            or instant(status.get("created_at")) < instant(run.get("run_started_at"))
            or not same_audit_inputs(graph, base, sha)):
        raise Refusal("Untrusted, stale, incomplete or mismatched push audit", "audit")
    return {"context": gate.AUDIT, "state": state, "sha": sha, "branch": branch, "event": "push",
            "workflow_id": gate.AUDIT_WORKFLOW_ID, "run": run["id"], "attempt": run["run_attempt"],
            "actor": run["actor"]["login"], "reporter": gate.AUDIT_REPORTER_ID,
            "status_id": status["id"], "reported_at": status["created_at"],
            **execution_receipt(api, run, status)}


def trusted_source(api, graph, base: str, author: dict) -> dict:
    """A dispatch names main as its head. Bind its payload through trusted run metadata too."""
    sha, branch = author["head"], author["branch"]
    status = api.status(sha)
    run = api.audit_run(sha, status)
    if not run or run.get("event") != "repository_dispatch":
        return trusted_push(api, graph, base, branch, sha, pending=bool(author["routing_deferred"]),
                            observed=(status, run))
    # The author history scan has independently checked the exact marker, both
    # identities and generator bytes of every housekeeping child.
    parents = graph.git("show", "-s", "--format=%P", sha).split()
    dispatcher = gate.exact_sha(run.get("head_sha"))
    changed = graph.paths(parents[0], sha) if len(parents) == 1 else set()
    if (not changed or not changed <= gate.GENERATED or author["routing_deferred"]
            or status.get("state") != "success" or status.get("context") != gate.AUDIT
            or type(status.get("id")) is not int or type(run.get("id")) is not int
            or status.get("target_url") != f"https://github.com/{gate.REPOSITORY}/actions/runs/{run['id']}"
            or run.get("repository", {}).get("full_name") != gate.REPOSITORY
            or run.get("head_branch") != "main" or run.get("path") != gate.AUDIT_WORKFLOW
            or run.get("status") != "completed" or run.get("run_attempt") != 1
            or run.get("display_title") != f"Routing audit {sha}"
            or any(run.get(k, {}).get("login") != "github-actions[bot]" for k in ("actor", "triggering_actor"))
            or instant(status.get("created_at")) < instant(run.get("run_started_at"))
            or not graph.ancestor(dispatcher, base)
            or not same_audit_inputs(graph, base, dispatcher) or not same_audit_inputs(graph, base, sha)):
        raise Refusal("Dispatch does not prove an audited housekeeping child", "audit")
    dispatches = api.request("GET", "actions/workflows/repository-audit.yml/runs?"
                             "event=repository_dispatch&per_page=100")["workflow_runs"]
    latest = next((r for r in dispatches if r.get("display_title") == run["display_title"]), None)
    if not latest or any(run.get(k) != latest.get(k) for k in ("id", "run_attempt", "status", "conclusion")):
        raise Refusal("No current exact dispatch receipt for the generated child", "audit")
    parent = trusted_push(api, graph, base, branch, parents[0], pending=True)
    return {"context": gate.AUDIT, "state": "success", "sha": sha, "branch": branch,
            "event": "repository_dispatch", "workflow_id": gate.AUDIT_WORKFLOW_ID,
            "run": run["id"], "attempt": run["run_attempt"], "status_id": status["id"],
            "actor": run["actor"]["login"], "reporter": gate.AUDIT_REPORTER_ID,
            "reported_at": status["created_at"], "dispatcher": dispatcher, "parent": parent,
            **execution_receipt(api, run, status)}


def review_subject(number: int, author: dict, source: dict) -> dict:
    return {
        "repository": gate.REPOSITORY, "base": "main", "pr": number,
        **{key: author[key] for key in ("branch", "head", "tree", "main", "merge_base", "authored_sha256")},
        "author_sha256": digest(author), "source_receipt_sha256": digest(source),
    }


def read_reviews(path: Path) -> dict[int, dict]:
    data = decode_json(path.read_bytes(), "external train receipts")
    if not isinstance(data, list) or not data:
        raise Refusal("Expected a nonempty array of independent review receipts")
    reviews = {}
    for item in data:
        number = item["subject"]["pr"]
        if type(number) is not int or number <= 0 or number in reviews:
            raise Refusal("Invalid or duplicate review PR")
        reviews[number] = item
    return reviews


def verify_review(subject: dict, receipt: dict, key: bytes) -> None:
    """The secret is a separate, owner-controlled review credential, never a PR field."""
    expected = {"schema": REVIEW_SCHEMA, "reviewer": gate.OWNER, "role": "integration-steward",
                "subject": subject, "findings": REQUIRED_FINDINGS, "reviewed_at": receipt.get("reviewed_at")}
    mac = receipt.get("mac")
    if (len(key) < 32 or not isinstance(mac, str) or not re.fullmatch("[0-9a-f]{64}", mac)
            or canonical(receipt) != canonical({**expected, "mac": mac})
            or not hmac.compare_digest(mac, hmac.digest(key, canonical(expected), "sha256").hex())):
        raise Refusal("Missing or invalid review, changed content, dependency or owner decision")
    age = datetime.now(timezone.utc) - instant(expected["reviewed_at"])
    if not timedelta(0) <= age <= timedelta(hours=TRAIN_POLICY["review_max_age_hours"]):
        raise Refusal("Expired or future review")


def recheck(api, graph, plan: dict, key: bytes) -> None:
    """Any observed hold or drift ends this attempt. No automatic retry."""
    base = plan["base"]
    if api.head("main") != base or controls(graph, base) != plan["controls"]:
        raise Refusal("Main or trusted definitions moved", "race")
    if trusted_push(api, graph, base, "main", base) != plan["base_audit"]:
        raise Refusal("Base receipt changed", "race")
    for member in plan["members"]:
        live_pr(api, member)
        source = trusted_source(api, graph, base, member["author"])
        if source != member["source_audit"]:
            raise Refusal("Source validation receipt changed", "race")
        verify_review(review_subject(member["pr"], member["author"], source), member["review"], key)
    if api.head("main") != base:
        raise Refusal("Main advanced during final reads", "race")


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


def persist(path: Path, report: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + "." + secrets.token_hex(8) + ".tmp")
    with temp.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(report, stream, indent=2, ensure_ascii=False, sort_keys=True)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temp, path)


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
