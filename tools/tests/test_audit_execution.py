from __future__ import annotations

import contextlib
import importlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import audit_execution as execution
from audit_timing import AuditTimer, write_report


class ExecutionResultTests(unittest.TestCase):
    def run_main(self, suite, argv=()):
        with mock.patch.object(execution, "run_git", return_value=b""), \
                mock.patch.object(unittest.TestLoader, "discover", return_value=suite), \
                contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return execution.main(list(argv))

    def test_timed_runner_preserves_failures_errors_subtests_and_skips(self):
        class Cases(unittest.TestCase):
            def test_pass(self):
                pass
            def test_failure(self):
                with self.subTest(case="broken"):
                    self.fail("expected fixture failure")
            def test_error(self):
                raise RuntimeError("expected fixture error")
            @unittest.skip("fixture skip")
            def test_skip(self):
                pass
        result = execution.execute_suite(unittest.defaultTestLoader.loadTestsFromTestCase(Cases), io.StringIO())
        self.assertFalse(result.wasSuccessful())
        self.assertEqual((result.testsRun, len(result.failures), len(result.errors), len(result.skipped)), (4, 1, 1, 1))
        self.assertEqual(len(result.timings), 4)

    def test_every_discovered_test_runs_exactly_once(self):
        class Cases(unittest.TestCase):
            calls = 0
            def test_first(self):
                Cases.calls += 1
            def test_second(self):
                Cases.calls += 1
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(Cases)
        self.assertEqual(self.run_main(suite), 0)
        self.assertEqual(Cases.calls, 2)

    def test_a_failing_test_fails_the_run(self):
        class Cases(unittest.TestCase):
            def test_failure(self):
                self.fail("expected fixture failure")
        self.assertEqual(self.run_main(unittest.defaultTestLoader.loadTestsFromTestCase(Cases)), 1)

    def test_a_skipped_test_fails_the_run_and_is_reported(self):
        class Cases(unittest.TestCase):
            @unittest.skip("fixture skip")
            def test_skip(self):
                pass

        suite = unittest.defaultTestLoader.loadTestsFromTestCase(Cases)
        with tempfile.TemporaryDirectory() as temp:
            report_path = Path(temp) / "test-timings.json"
            self.assertEqual(self.run_main(suite, ["--report-json", str(report_path)]), 1)
            report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["outcome"], "failure")
        self.assertEqual(report["tests_run"], 1)
        self.assertEqual(report["skipped"], 1)

    def test_empty_discovery_cannot_succeed(self):
        self.assertEqual(self.run_main(unittest.TestSuite()), 1)

    def test_commit_execution_requires_the_exact_checked_out_commit(self):
        suite = unittest.TestSuite()
        for argv in (["--snapshot", "commit"], ["--snapshot", "commit", "--commit", "main"],
                     ["--snapshot", "index", "--commit", "a" * 40], ["--snapshot", "index", "--scope", "auto"]):
            with self.subTest(argv=argv):
                self.assertEqual(self.run_main(suite, argv), 1)
        with mock.patch.object(execution, "run_git", return_value=b"b" * 40 + b"\n"), \
                contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(execution.main(["--snapshot", "commit", "--commit", "a" * 40]), 1)

    def test_content_change_defers_only_the_listed_tests_and_reports_them(self):
        class Cases(unittest.TestCase):
            calls = []
            def test_kept(self):
                Cases.calls.append("kept")
            def test_slow(self):
                Cases.calls.append("slow")

        slow = Cases("test_slow").id()
        for scope, content, expected in (("auto", True, ["kept"]), ("auto", False, ["kept", "slow"]),
                                         ("full", True, ["kept", "slow"])):
            with self.subTest(scope=scope, content=content), tempfile.TemporaryDirectory() as temp:
                Cases.calls.clear()
                report_path = Path(temp) / "test-timings.json"
                suite = unittest.defaultTestLoader.loadTestsFromTestCase(Cases)
                with mock.patch.object(execution, "DEFERRED_FOR_CONTENT", frozenset({slow})), \
                        mock.patch.object(execution, "content_only", return_value=content), \
                        mock.patch.object(execution, "run_git", return_value=b"a" * 40), \
                        mock.patch.object(unittest.TestLoader, "discover", return_value=suite), \
                        contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(execution.main([
                        "--snapshot", "commit", "--commit", "a" * 40, "--scope", scope,
                        "--report-json", str(report_path)]), 0)
                report = json.loads(report_path.read_text(encoding="utf-8"))
                self.assertEqual(Cases.calls, expected)
                self.assertEqual(report["deferred_tests"], [] if "slow" in expected else [slow])
                self.assertEqual((report["discovered_tests"], report["tests_run"], report["deferred"]),
                                 (2, len(expected), 2 - len(expected)))

    def test_every_deferred_test_exists(self):
        # A renamed test would silently stop being deferred.
        for test_id in execution.DEFERRED_FOR_CONTENT:
            with self.subTest(test_id=test_id):
                module, case, name = test_id.split(".")
                self.assertTrue(callable(getattr(getattr(importlib.import_module(module), case), name)))

    def test_telemetry_cannot_pollute_repository_and_records_failure(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            with self.assertRaisesRegex(ValueError, "outside"):
                write_report(root, root / "inside.json", {})
        timer = AuditTimer()
        def fail():
            raise RuntimeError("fixture")
        with self.assertRaises(RuntimeError):
            timer.call("failing-stage", fail)
        self.assertFalse(timer.report()["stages"][0]["completed"])


class ContentScopeTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.git("init", "--quiet")
        self.git("config", "user.name", "Scope fixture")
        self.git("config", "user.email", "scope@example.invalid")
        self.base = self.commit("series/a/analysis.md", "tools/tool.py")
        self.git("update-ref", "refs/remotes/origin/main", self.base)

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True, text=True).stdout.strip()

    def commit(self, *paths, parent=None):
        if parent:
            self.git("checkout", "--quiet", "--detach", parent)
        for path in paths:
            target = self.root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("a", encoding="utf-8") as stream:
                stream.write("changed\n")
            self.git("add", "--", path)
        self.git("commit", "--quiet", "-m", "fixture")
        return self.git("rev-parse", "HEAD")

    def test_only_analytical_paths_are_content(self):
        content = ("series/a/analysis.md", "studies/b/study.md", "characters/registry/a.jsonl",
                   "CHARACTER_ANALYSIS_INDEX.md", "governance/MANGA_ANIME_CORPUS_INDEX.md")
        self.assertTrue(execution.content_only(self.root, self.commit(*content, parent=self.base)))
        for other in ("tools/tool.py", ".github/workflows/repository-audit.yml", "AGENTS.md",
                      "governance/repository-controls/project-initiation-gate.json", "seriesx/a.md"):
            with self.subTest(other=other):
                self.assertFalse(execution.content_only(
                    self.root, self.commit("series/a/analysis.md", other, parent=self.base)))

    def test_an_earlier_tooling_commit_on_the_branch_still_counts(self):
        self.commit("tools/tool.py", parent=self.base)
        self.assertFalse(execution.content_only(self.root, self.commit("series/a/analysis.md")))

    def test_printed_scope_matches_the_selection(self):
        content = self.commit("series/a/analysis.md", parent=self.base)
        tooling = self.commit("tools/tool.py", parent=self.base)
        for commit, expected in ((content, "content"), (tooling, "full"), (self.base, "full"), ("f" * 40, "full")):
            with self.subTest(expected=expected), contextlib.redirect_stdout(io.StringIO()) as output:
                self.assertEqual(execution.main(["--repo", str(self.root), "--commit", commit, "--print-scope"]), 0)
            self.assertEqual(output.getvalue(), expected + "\n")

    def test_main_and_unreadable_history_run_everything(self):
        head = self.commit("series/a/analysis.md", parent=self.base)
        self.git("update-ref", "refs/remotes/origin/main", head)
        for commit in (head, self.base):
            self.assertFalse(execution.content_only(self.root, commit))
        self.git("update-ref", "-d", "refs/remotes/origin/main")
        self.assertFalse(execution.content_only(self.root, head))


if __name__ == "__main__":
    unittest.main()
