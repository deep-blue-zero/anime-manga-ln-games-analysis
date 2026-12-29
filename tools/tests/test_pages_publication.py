from __future__ import annotations

import contextlib
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

TOOLS = Path(__file__).resolve().parents[1]
ROOT = TOOLS.parent
sys.path[:0] = [str(TOOLS), str(TOOLS / "tests")]
import stage_pages_site as pages  # noqa: E402
from character_index_core import GitSnapshot, SnapshotEntry, _restricted_yaml_load  # noqa: E402
from test_audit_reporting import install_stubs, with_stubs  # noqa: E402
from validate_repository import validate_pages_publication  # noqa: E402

ATLAS = "studies/pactrih-ethical-topology/interactive/atlas.html"
MANIFEST = "studies/pactrih-ethical-topology/audits/release_manifest.json"
SHA, OTHER = "1" * 40, "2" * 40


def workflow_step(job: str, name: str) -> str:
    text = (ROOT / pages.WORKFLOW).read_text(encoding="utf-8").replace("\non:", '\n"on":')
    steps = _restricted_yaml_load(text, pages.WORKFLOW)["jobs"][job]["steps"]
    return next(step["run"] for step in steps if step["name"] == name)


class ContractTests(unittest.TestCase):
    def failures(self, **changes: bytes) -> list[str]:
        """Validate the committed files with one of them replaced, or removed when None."""
        data = {path: (ROOT / path).read_bytes() for path in (pages.WORKFLOW, pages.PUBLICATION_PATH, ATLAS, MANIFEST)}
        data.update({{"workflow": pages.WORKFLOW, "allowlist": pages.PUBLICATION_PATH, "atlas": ATLAS}[key]: value
                     for key, value in changes.items()})
        return validate_pages_publication(GitSnapshot(ROOT, "TEST", {
            path: SnapshotEntry(path, "100644", value) for path, value in data.items() if value is not None}))

    def test_reviewed_contract_validates(self) -> None:
        self.assertEqual(self.failures(), [])

    def test_workflow_cannot_be_widened_or_skip_a_check(self) -> None:
        original = (ROOT / pages.WORKFLOW).read_text(encoding="utf-8")
        variants = {
            "pull request trigger": ("  workflow_dispatch:\n", "  workflow_dispatch:\n  pull_request:\n"),
            "schedule": ("  workflow_dispatch:\n", "  workflow_dispatch:\n  schedule:\n    - cron: \"0 7 * * *\"\n"),
            "dispatch input": ("  workflow_dispatch:\n", "  workflow_dispatch:\n    inputs:\n      ref:\n        type: string\n"),
            "study branches": ("      - main\n  workflow_dispatch", "      - main\n      - \"studies/**\"\n  workflow_dispatch"),
            "default token": ("permissions: {}\n\n#", "permissions:\n  contents: read\n\n#"),
            "build token": ("      statuses: read\n", "      statuses: read\n      pages: write\n"),
            "deploy token": ("      id-token: write\n", "      id-token: write\n      contents: write\n"),
            "failed audit": ("workflow_run.conclusion == 'success'", "workflow_run.conclusion != ''"),
            "dispatched audit of another commit": ("      github.event.workflow_run.event == 'push' &&\n", ""),
            "any dispatcher": (" && github.actor == github.repository_owner", ""),
            "audit status ignored": ('if [[ "${state}" != "success" ]]; then', 'if [[ -z "${state}" ]]; then'),
            "release check tolerated": ("scripts/validate_scores.py\n", "scripts/validate_scores.py || true\n"),
            "release tests removed": ("          python -m unittest discover -s studies/pactrih-ethical-topology/scripts/tests -p 'test_*.py'\n", ""),
            "atlas regenerated": ("scripts/build_atlas.py\n", "scripts/build_atlas.py --write\n"),
            "changed tree tolerated": ('          test -z "$(git status --porcelain --untracked-files=all)"\n', ""),
            "conditional check": ("      - name: Validate the PACTRIH release without changing it\n",
                                  "      - name: Validate the PACTRIH release without changing it\n        if: github.event_name == 'workflow_run'\n"),
            "whole checkout uploaded": ("path: ${{ runner.temp }}/site", "path: ."),
            "unpinned upload": ("upload-pages-artifact@184611a949513b20f61dfa428290541c8711cfdf", "upload-pages-artifact@v5"),
            "other action": ("actions/deploy-pages@", "someone/deploy-pages@"),
            "unprotected environment": ("      name: github-pages\n", "      name: preview\n"),
            "superseded commit": ('if [[ "${head}" != "${SOURCE_SHA}" ]]; then', "if false; then"),
            "unconditional deployment": ("        if: steps.current.outputs.current == 'true'\n", ""),
            "cancelled deployment": ("cancel-in-progress: false", "cancel-in-progress: true"),
            "self-hosted runner": ("    timeout-minutes: 10\n", "    timeout-minutes: 10\n    container: example/image\n"),
            "file added after staging": ("      - name: Upload the staged directory\n",
                                         "      - name: Extra\n        shell: bash\n        run: cp -r studies \"${RUNNER_TEMP}/site\"\n\n"
                                         "      - name: Upload the staged directory\n"),
            "other artifact deployed": ("actions/deploy-pages@368f82528645a54fb793d4d04e342629a3f51346 # v5.0.1\n",
                                        "actions/deploy-pages@368f82528645a54fb793d4d04e342629a3f51346 # v5.0.1\n        with:\n          artifact_name: other\n"),
            "secret": ("${{ github.token }}", "${{ secrets.PAGES_TOKEN }}"),
        }
        for label, (old, new) in variants.items():
            with self.subTest(label):
                self.assertEqual(original.count(old), 1)
                self.assertTrue(self.failures(workflow=original.replace(old, new).encode("utf-8")))

    def test_checks_must_precede_staging(self) -> None:
        original = (ROOT / pages.WORKFLOW).read_text(encoding="utf-8")
        start = original.index("      - name: Require a successful audit")
        end = original.index("      - name: Validate the PACTRIH release")
        upload = original.index("      - name: Upload the staged directory")
        moved = original[:start] + original[end:upload] + original[start:end] + original[upload:]
        self.assertTrue(any("out of order" in failure for failure in self.failures(workflow=moved.encode("utf-8"))))

    def test_missing_or_mismatched_release_fails_before_merge(self) -> None:
        for label, changes in (("missing workflow", {"workflow": None}), ("missing atlas", {"atlas": None}),
                               ("stale atlas", {"atlas": (ROOT / ATLAS).read_bytes() + b"\n"}),
                               ("missing allowlist", {"allowlist": None})):
            with self.subTest(label):
                self.assertTrue(self.failures(**changes))


class AllowlistTests(unittest.TestCase):
    def setUp(self) -> None:
        self.publication = json.loads((ROOT / pages.PUBLICATION_PATH).read_bytes())

    def load(self) -> dict:
        return pages.load_publication(json.dumps(self.publication).encode("utf-8"))

    def test_only_the_pactrih_atlas_and_two_generated_files_are_approved(self) -> None:
        publication = self.load()
        self.assertEqual([surface["source"] for surface in publication["surfaces"]], [ATLAS])
        self.assertEqual([surface["published_path"] for surface in publication["surfaces"]], ["pactrih/index.html"])
        self.assertEqual(publication["generated_files"], ["index.html", "release.json"])

    def test_unsafe_or_ambiguous_published_paths_are_refused(self) -> None:
        for path in ("../index.html", "/pactrih/index.html", "pactrih/../index.html", ".github/index.html", "pactrih/data.csv",
                     "PACTRIH/index.html", "pactrih\\index.html", "index.html", "release.json", "pactrih/", "a b.html", "a.html\n"):
            with self.subTest(path=path):
                self.publication["surfaces"][0]["published_path"] = path
                with self.assertRaises(ValueError):
                    self.load()

    def test_shape_changes_are_refused(self) -> None:
        original = json.dumps(self.publication)
        for change in (lambda p: p.update(extra=True), lambda p: p.update(production_branch="studies/a"),
                       lambda p: p.update(surfaces=[]), lambda p: p["surfaces"][0].update(glob="**"),
                       lambda p: p["surfaces"][0].pop("release_manifest"), lambda p: p["generated_files"].append("data.json"),
                       lambda p: p["surfaces"].append(dict(p["surfaces"][0]))):
            self.publication = json.loads(original)
            change(self.publication)
            with self.assertRaises(ValueError):
                self.load()


class StagingTests(unittest.TestCase):
    """Run the real command against a disposable repository."""

    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root, self.output = Path(temporary.name) / "repo", Path(temporary.name) / "site"
        self.root.mkdir()
        self.git("init", "--quiet")
        self.atlas = b"<!doctype html>\n<title>Atlas</title>\n"
        self.write(pages.PUBLICATION_PATH, (ROOT / pages.PUBLICATION_PATH).read_bytes())
        self.write("private-notes.md", b"never published\n")
        self.release(self.atlas)

    def git(self, *args: str) -> str:
        return subprocess.run(
            ["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid", "-c", "core.autocrlf=false", "-C", str(self.root), *args],
            check=True, capture_output=True, text=True).stdout.strip()

    def write(self, path: str, data: bytes) -> None:
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)

    def commit(self) -> None:
        self.git("add", "--all")
        self.git("commit", "--quiet", "--message", "release")
        self.sha = self.git("rev-parse", "HEAD")

    def release(self, atlas: bytes, *, title: str = "v35") -> None:
        pin = {"bytes": len(atlas), "sha256": hashlib.sha256(atlas).hexdigest()}
        self.write(ATLAS, atlas)
        self.write(MANIFEST, json.dumps({"dataset_version": title, "atlas_version": "v4", "release_date": "2026-12-27",
                                         "artifacts": {"interactive/atlas.html": pin}}).encode("utf-8"))
        self.commit()

    def run_tool(self, *extra: str) -> tuple[int, str, str]:
        argv = ["stage_pages_site.py", "--repo", str(self.root), "--commit", self.sha, "--output", str(self.output), *extra]
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = pages.main()
        return code, out.getvalue(), err.getvalue()

    def test_stages_only_the_allowlisted_files_with_exact_atlas_bytes(self) -> None:
        code, checksums, error = self.run_tool()
        self.assertEqual((code, error), (0, ""))
        staged = {path.relative_to(self.output).as_posix(): path.read_bytes() for path in self.output.rglob("*") if path.is_file()}
        self.assertEqual(set(staged), {"index.html", "release.json", "pactrih/index.html"})
        self.assertEqual(staged["pactrih/index.html"], self.atlas)
        self.assertEqual(checksums, "".join(f"{hashlib.sha256(data).hexdigest()}  {name}\n" for name, data in sorted(staged.items())))
        provenance = json.loads(staged["release.json"])
        self.assertEqual(provenance["source_commit"], self.sha)
        self.assertEqual(provenance["surfaces"][0]["dataset_version"], "v35")
        self.assertEqual(provenance["surfaces"][0]["sha256"], hashlib.sha256(self.atlas).hexdigest())
        self.assertIn(b'<a href="pactrih/">PACTRIH Interactive Ethical Atlas</a>', staged["index.html"])
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_uses_committed_bytes_not_the_checkout(self) -> None:
        self.write(ATLAS, b"uncommitted edit\n")
        self.assertEqual(self.run_tool()[0], 0)
        self.assertEqual((self.output / "pactrih/index.html").read_bytes(), self.atlas)

    def test_mismatched_or_missing_artifact_stages_nothing(self) -> None:
        self.write(ATLAS, self.atlas + b"unaccepted\n")
        self.commit()
        code, checksums, error = self.run_tool()
        self.assertEqual((code, checksums), (1, ""))
        self.assertIn("bytes differ from the accepted release manifest", error)
        self.assertFalse(self.output.exists())
        (self.root / ATLAS).unlink()
        self.commit()
        self.assertEqual(self.run_tool()[0], 1)
        self.assertFalse(self.output.exists())

    @unittest.skipIf(os.name == "nt", "needs symlinks")
    def test_symlinked_source_is_refused(self) -> None:
        (self.root / ATLAS).unlink()
        (self.root / ATLAS).symlink_to("../../../private-notes.md")
        self.commit()
        self.assertIn("Not a regular file", self.run_tool()[2])
        self.assertFalse(self.output.exists())

    def test_unexpected_missing_or_altered_staged_files_are_refused(self) -> None:
        self.output.mkdir()
        self.assertEqual(self.run_tool()[0], 1)  # A directory that already exists is never reused.
        self.output.rmdir()
        self.assertEqual(self.run_tool()[0], 0)
        self.assertEqual(self.run_tool("--check")[0], 0)
        extra = self.output / "pactrih/.notes"
        extra.write_bytes(b"unexpected")
        self.assertIn("pactrih/.notes", self.run_tool("--check")[2])
        extra.unlink()
        (self.output / "pactrih/index.html").write_bytes(self.atlas + b" ")
        self.assertIn("differs from the accepted bytes", self.run_tool("--check")[2])
        (self.output / "pactrih/index.html").unlink()
        self.assertIn("pactrih/index.html", self.run_tool("--check")[2])

    def test_partial_commit_ids_and_markup_in_release_metadata_are_handled(self) -> None:
        self.release(self.atlas, title="<script>alert(1)</script>")
        self.assertEqual(self.run_tool()[0], 0)
        self.assertNotIn(b"<script>", (self.output / "index.html").read_bytes())
        self.sha = "main"
        self.assertEqual(self.run_tool("--check")[0], 1)


class WorkflowStepTests(unittest.TestCase):
    """Execute the workflow's own shell with stubbed network commands."""

    def run_step(self, job: str, name: str, stubs: dict[str, str], **env: str) -> tuple[subprocess.CompletedProcess[str], str]:
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            (work / "bin").mkdir()
            install_stubs(work / "bin", stubs)
            output = work / "output"
            output.touch()
            script = with_stubs(workflow_step(job, name), work / "bin", tuple(stubs))
            result = subprocess.run(["bash", "-c", script], cwd=work, text=True, capture_output=True, check=False,
                                    env={**os.environ, "GITHUB_REPOSITORY": "owner/repo", "GITHUB_OUTPUT": str(output),
                                         "SOURCE_SHA": SHA, **env})
            return result, output.read_text(encoding="utf-8")

    def test_only_a_successful_audit_of_the_exact_commit_passes(self) -> None:
        stub = "import os, sys\nassert os.environ['SOURCE_SHA'] in sys.argv[2]\nprint(os.environ['STATE'])\n"
        for state, code in (("success", 0), ("pending", 1), ("failure", 1), ("error", 1), ("", 1)):
            with self.subTest(state=state):
                result, _ = self.run_step("build", "Require a successful audit of this commit", {"gh": stub}, STATE=state)
                self.assertEqual(result.returncode, code, result.stderr)

    def test_superseded_commit_is_not_deployed(self) -> None:
        stub = "import os\nprint(os.environ['HEAD_SHA'] + '\\trefs/heads/main')\n"
        for head, expected in ((SHA, "current=true\n"), (OTHER, "")):
            with self.subTest(head=head):
                result, output = self.run_step("deploy", "Confirm the commit is still the head of main", {"git": stub}, HEAD_SHA=head)
                self.assertEqual((result.returncode, output), (0, expected), result.stderr)
        failed, output = self.run_step("deploy", "Confirm the commit is still the head of main", {"git": "raise SystemExit(2)\n"})
        self.assertNotEqual(failed.returncode, 0)
        self.assertEqual(output, "")

    def test_public_site_must_match_the_staged_files(self) -> None:
        stub = ("import os, sys\nfrom pathlib import Path\ntarget = Path(sys.argv[sys.argv.index('--output') + 1])\n"
                "target.parent.mkdir(parents=True, exist_ok=True)\ntarget.write_text(os.environ['BODY'])\n"
                "with open(os.environ['GITHUB_OUTPUT'], 'a') as log:\n    log.write(sys.argv[-1] + '\\n')\n")
        digest = hashlib.sha256(b"accepted").hexdigest()
        checksums = f"{digest}  index.html\n{digest}  pactrih/index.html"
        for body, code in (("accepted", 0), ("stale", 1)):
            with self.subTest(body=body):
                result, urls = self.run_step("verify", "Fetch every published page anonymously", {"curl": stub}, BODY=body,
                                             CHECKSUMS=checksums, PAGE_URL="https://example.invalid/site/", RETRY_SECONDS="0")
                self.assertEqual(result.returncode, code, result.stderr)
                self.assertEqual(urls.splitlines()[:2], [f"https://example.invalid/site/?commit={SHA}",
                                                         f"https://example.invalid/site/pactrih/?commit={SHA}"])


if __name__ == "__main__":
    unittest.main()
