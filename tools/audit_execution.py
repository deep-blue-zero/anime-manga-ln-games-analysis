#!/usr/bin/env python3
"""Run every discovered regression test against the exact audited snapshot.

Every audit runs every test; nothing is selected or skipped by path. The
report records per-test timings for the audit summary.
"""
from __future__ import annotations

import argparse
import json
import multiprocessing
import sys
import time
import unittest
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool
from pathlib import Path

from audit_timing import AuditTimer, report_path, write_report
from character_index_core import DomainError, FULL_COMMIT_RE, run_git

# Keep all fixtures for the clone-based CLI tests in the same interpreter.
PREFLIGHT_MODULE = "test_analytical_preflight"
COUNTS = ("tests_run", "failures", "errors", "skipped", "expected_failures", "unexpected_successes")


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


def run_partition(cases):
    """Return only counts and timings. The runner prints failures in the process that saw them."""
    started = time.perf_counter()
    result = execute_suite(unittest.TestSuite(cases))
    return dict(tests_run=result.testsRun, failures=len(result.failures), errors=len(result.errors),
                skipped=len(result.skipped), expected_failures=len(result.expectedFailures),
                unexpected_successes=len(result.unexpectedSuccesses), tests=result.timings,
                successful=result.wasSuccessful() and not result.skipped, seconds=time.perf_counter() - started)


def run_discovery(cases):
    """Run the independent preflight module beside the rest, sharing the audited checkout."""
    preflight, rest = [], []
    for case in cases:
        (preflight if type(case).__module__ == PREFLIGHT_MODULE else rest).append(case)
    if not preflight or not rest:
        return [run_partition(cases)]
    # Spawn before running any tests so environment patches cannot leak between suites.
    with ProcessPoolExecutor(max_workers=1, mp_context=multiprocessing.get_context("spawn")) as pool:
        worker = pool.submit(run_partition, preflight)
        other = run_partition(rest)
        return [worker.result(), other]


def combine_results(ids, results):
    totals = {key: sum(part[key] for part in results) for key in COUNTS}
    timings = [row for part in results for row in part["tests"]]
    if (not results or totals["tests_run"] != len(ids) or sorted(row["id"] for row in timings) != sorted(ids)
            or any(not part["tests_run"] or part["tests_run"] != len(part["tests"]) for part in results)):
        raise DomainError("test execution did not cover every discovered test exactly once")
    return dict(**totals, tests=timings, partitions=[
        {"tests_run": part["tests_run"], "seconds": part["seconds"]} for part in results
    ])


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--snapshot", choices=("index", "commit"), default="index")
    parser.add_argument("--commit")
    parser.add_argument("--report-json", type=Path)
    args = parser.parse_args(argv)
    root = args.repo.resolve()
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
            if args.commit:
                raise DomainError("--commit is valid only with --snapshot commit")
            run_git(root, "diff", "--exit-code", "--")
        loader = unittest.TestLoader()
        suite = timer.call("discovery", loader.discover, str(root / "tools/tests"), pattern="test_*.py")
        if loader.errors:
            raise DomainError("test discovery failed: " + "\n".join(loader.errors))
        cases = list(flatten(suite))
        ids = [test.id() for test in cases]
        if not ids or len(ids) != len(set(ids)):
            raise DomainError("empty or duplicated test discovery")
        report["discovered_tests"] = len(ids)
        print(f"EXECUTION: full ({len(ids)} tests)", flush=True)
        results = timer.call("regressions", run_discovery, cases)
        report.update(combine_results(ids, results))
        success = all(part["successful"] for part in results) and not any(
            report[field] for field in ("failures", "errors", "skipped", "unexpected_successes")
        )
        report["outcome"] = "success" if success else "failure"
        return 0 if success else 1
    except (DomainError, OSError, ValueError, BrokenProcessPool) as exc:
        report["error"] = str(exc)
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    finally:
        report.update(timer.report())
        if output:
            write_report(root, output, report)
        summary = {key: report[key] for key in ("outcome", "seconds")}
        summary["tests_run"] = report.get("tests_run", 0)
        summary["slowest_tests"] = sorted(report.get("tests", []), key=lambda row: row["seconds"], reverse=True)[:20]
        summary["git_in_process"] = report.get("git_in_process", {})
        print("TEST_EXECUTION_SUMMARY: " + json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    raise SystemExit(main())
