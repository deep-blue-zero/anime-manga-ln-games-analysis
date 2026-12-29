#!/usr/bin/env python3
"""Run the discovered regression tests against the exact audited snapshot.

Every test runs by default. With ``--scope auto``, a commit that changes only
analytical content leaves the tests in ``DEFERRED_FOR_CONTENT`` to main's own
audit, which always runs every test. The report names the deferred tests and
records per-test timings for the audit summary.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import unittest
from pathlib import Path

from audit_timing import AuditTimer, report_path, write_report
from character_index_core import DomainError, FULL_COMMIT_RE, run_git

# The paths an analytical change may touch. The repository's own tools, tests
# and controls all live elsewhere.
CONTENT_ROOTS = ("series/", "studies/", "characters/")
CONTENT_FILES = frozenset({"CHARACTER_ANALYSIS_INDEX.md", "governance/MANGA_ANIME_CORPUS_INDEX.md"})
# Slow tests that such a change does not need before it merges. The first three
# repeat a stage the validator already runs on the same commit; the others clone
# the repository to exercise the preflight tooling.
DEFERRED_FOR_CONTENT = frozenset({
    "test_character_index_v2.LiveCurationTests.test_current_registry_satisfies_live_discovery_contract",
    "test_project_initiation_gate.ProjectInitiationGateTests.test_current_repository_examples_remain_compatible",
    "test_reconstruction_capability.IntegrationControlTests"
    ".test_live_production_registry_and_index_follow_the_activation_contract",
    "test_analytical_preflight.AnalyticalPreflightTests.test_cli_fixture_does_not_mix_unpublished_reconstruction_outputs",
    "test_analytical_preflight.AnalyticalPreflightTests.test_cli_fixture_from_a_policy_amending_checkout",
    "test_analytical_preflight.AnalyticalPreflightTests.test_cli_pending_then_materialized_integration",
})


def content_only(root: Path, commit: str) -> bool:
    """Whether a commit differs from main only in analytical content.

    Any doubt means no. A commit main already contains has no difference left,
    so main's audits always run every test.
    """
    try:
        base = run_git(root, "merge-base", commit, "refs/remotes/origin/main").decode("ascii").strip()
        changed = run_git(root, "diff", "--name-only", "--no-renames", "-z", base, commit, "--")
    except DomainError:
        return False
    paths = [path for path in changed.decode("utf-8", "replace").split("\0") if path]
    return bool(paths) and all(path.startswith(CONTENT_ROOTS) or path in CONTENT_FILES for path in paths)


def flatten(suite):
    for test in suite:
        if isinstance(test, unittest.TestSuite):
            yield from flatten(test)
        else:
            yield test


class TimedResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.timings = []
        self._started = {}

    def startTest(self, test):
        self._started[test.id()] = time.perf_counter()
        super().startTest(test)

    def stopTest(self, test):
        self.timings.append({"id": test.id(), "seconds": time.perf_counter() - self._started.pop(test.id())})
        super().stopTest(test)


def execute_suite(suite, stream=None):
    return unittest.TextTestRunner(stream=stream or sys.stderr, verbosity=1, resultclass=TimedResult).run(suite)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--snapshot", choices=("index", "commit"), default="index")
    parser.add_argument("--commit")
    parser.add_argument("--scope", choices=("full", "auto"), default="full",
                        help="auto: defer DEFERRED_FOR_CONTENT when the commit changes only analytical content")
    parser.add_argument("--print-scope", action="store_true",
                        help="print what --scope auto selects for --commit, content or full, and run nothing")
    parser.add_argument("--report-json", type=Path)
    args = parser.parse_args(argv)
    root = args.repo.resolve()
    if args.print_scope:
        print("content" if args.commit and content_only(root, args.commit) else "full")
        return 0
    timer = AuditTimer()
    report = {"schema": "repository-test-execution/v2", "outcome": "failure", "snapshot": args.snapshot, "commit": args.commit}
    output = None
    try:
        if args.report_json:
            output = report_path(root, args.report_json)
        # Tests import the checked-out tools, so the checkout must be exactly the audited bytes.
        if args.snapshot == "commit":
            if not args.commit or not FULL_COMMIT_RE.fullmatch(args.commit):
                raise DomainError("commit execution requires an exact commit SHA")
            if run_git(root, "rev-parse", "HEAD").decode().strip() != args.commit:
                raise DomainError("test checkout does not match the audited commit")
            run_git(root, "diff", "--exit-code", "HEAD", "--")
        else:
            if args.commit or args.scope != "full":
                raise DomainError("--commit and --scope auto are valid only with --snapshot commit")
            run_git(root, "diff", "--exit-code", "--")
        loader = unittest.TestLoader()
        suite = timer.call("discovery", loader.discover, str(root / "tools/tests"), pattern="test_*.py")
        if loader.errors:
            raise DomainError("test discovery failed: " + "\n".join(loader.errors))
        ids = [test.id() for test in flatten(suite)]
        if not ids or len(ids) != len(set(ids)):
            raise DomainError("empty or duplicated test discovery")
        deferred = []
        if args.scope == "auto" and content_only(root, args.commit):
            deferred = sorted(DEFERRED_FOR_CONTENT.intersection(ids))
            suite = unittest.TestSuite(test for test in flatten(suite) if test.id() not in DEFERRED_FOR_CONTENT)
        report.update(discovered_tests=len(ids), deferred=len(deferred), deferred_tests=deferred)
        print(f"EXECUTION: {'content change' if deferred else 'full'} ({len(ids) - len(deferred)} tests, "
              f"{len(deferred)} deferred to main's audit)", flush=True)
        result = timer.call("regressions", execute_suite, suite)
        report.update(tests_run=result.testsRun, failures=len(result.failures), errors=len(result.errors), skipped=len(result.skipped), expected_failures=len(result.expectedFailures), unexpected_successes=len(result.unexpectedSuccesses), tests=result.timings)
        if result.testsRun != len(ids) - len(deferred):
            raise DomainError("test execution did not cover every selected test")
        success = result.wasSuccessful() and not result.skipped
        report["outcome"] = "success" if success else "failure"
        return 0 if success else 1
    except (DomainError, OSError, ValueError) as exc:
        report["error"] = str(exc)
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    finally:
        report.update(timer.report())
        if output:
            write_report(root, output, report)
        summary = {key: report[key] for key in ("outcome", "seconds")}
        summary["tests_run"] = report.get("tests_run", 0)
        summary["deferred"] = report.get("deferred", 0)
        summary["slowest_tests"] = sorted(report.get("tests", []), key=lambda row: row["seconds"], reverse=True)[:20]
        summary["git_in_process"] = report.get("git_in_process", {})
        print("TEST_EXECUTION_SUMMARY: " + json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    raise SystemExit(main())
