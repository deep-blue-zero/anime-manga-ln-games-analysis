"""Local prospective validation for the read-only analytical train."""
from __future__ import annotations

import importlib.metadata
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from integration_train import assemble, isolate, verify_combination
from train_author import Refusal, WHITESPACE, sha256
from train_gate import controls, now, persist, verify_runtime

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
        return "whitespace"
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
                return "regression"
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


def audit_commit(graph, base: str, staging: dict, deadline: float, directory: Path, *,
                 validator_only: bool = False) -> dict:
    """Run the complete local audit. Diagnostic halves stop at the validator and never attest."""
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
    result = json.loads((directory / "audit-result.json").read_bytes())
    if (result.get("audited_commit") != head or result.get("integration_state") != "success"
            or result.get("deferred_routing_paths") != []):
        raise Refusal("Incomplete validation evidence", "infrastructure")
    if validator_only:
        return {"head": head, "validator": "passed", "audited": False, "timings": timings}
    reject_replacements("before_tests")
    run("regressions", sys.executable, "tools/audit_execution.py", "--snapshot", "commit", "--commit",
        head, "--report-json", str(directory / "tests.json"))
    reject_replacements("after_tests")
    run("whitespace", "git", "show", "--check", "--format=", head, "--", *WHITESPACE)
    if base != head:
        run("delta", "git", "diff", "--check", base, head, "--", *WHITESPACE)
    run("clean", "git", "diff", "--exit-code", head, "--")
    tests = json.loads((directory / "tests.json").read_bytes())
    if (tests.get("commit") != head or tests.get("outcome") != "success" or not tests.get("tests_run")
            or tests["tests_run"] != tests.get("discovered_tests")
            or any(tests.get(k) != 0 for k in ("skipped", "errors", "failures", "unexpected_successes"))):
        raise Refusal("Incomplete regression evidence", "infrastructure")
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

    def audit(staging: dict, end: float, *, validator_only=False) -> dict:
        with tempfile.TemporaryDirectory(prefix="train-audit-") as temp:
            directory = Path(temp)
            try:
                return audit_commit(graph, plan["base"], staging, end, directory, validator_only=validator_only)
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
                return audit(assemble(graph, plan["base"], subset, deadline=end), end, validator_only=True)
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
