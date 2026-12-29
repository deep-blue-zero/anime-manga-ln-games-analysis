"""Real disposable Git graphs, with the provider boundary replaced by a GET-only fixture."""
from __future__ import annotations

import copy
import hmac
import json
import os
import secrets
import sys
import tempfile
import time
import unittest
import urllib.parse
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

TOOLS = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(TOOLS), str(TOOLS / "tests")]
import integration_train as train
import nightly_integration as gate
import train_audit as audit
import train_author as author
import train_gate as admission
import train_rehearsal as rehearsal
from test_analytical_preflight import fixture
from test_nightly_integration import RULESET
from update_repository_indexes import ROUTING_OUTPUTS

PERMISSIONS = {"contents": "write", "pull_requests": "write", "actions": "read",
               "statuses": "read", "administration": "read"}
BASE_TIME = "2026-10-25T10:00:00Z"
REGISTRY = "series/registry.json"


class LocalGraph(train.TrainGraph):
    def __init__(self, directory):
        super().__init__(directory)
        # Replays may fetch from a local clone. Give fixtures no network remote.
        self.git("remote", "remove", "origin")
        self.git("config", "protocol.allow", "never")
        self.git("config", "protocol.file.allow", "always")

    def fetch(self, sha):
        self.git("cat-file", "-e", gate.exact_sha(sha) + "^{commit}")

    def commit(self, parent, changes, *, generated=False, identity=None, extra_parent=None):
        self.git("read-tree", parent or "--empty")
        updates = []
        for path, data in changes.items():
            if data is None:
                updates.append(f"0 {'0' * 40}\t{path}\0")
                continue
            oid = self.git("hash-object", "-w", "--stdin", input_text=data.decode())
            updates.append(f"100644 {oid}\t{path}\0")
        self.git("update-index", "-z", "--index-info", input_text="".join(updates))
        tree = self.git("write-tree")
        committer = gate.COMMITTER if generated else gate.AUTHOR
        env = {"GIT_AUTHOR_NAME": identity or gate.AUTHOR["name"], "GIT_AUTHOR_EMAIL": gate.AUTHOR["email"],
               "GIT_COMMITTER_NAME": committer["name"], "GIT_COMMITTER_EMAIL": committer["email"],
               "GIT_AUTHOR_DATE": "@1792922400 +0000", "GIT_COMMITTER_DATE": "@1792922400 +0000"}
        parents = [arg for p in (parent, extra_parent) if p for arg in ("-p", p)]
        return self.git("commit-tree", tree, *parents, input_text=(
            f"Generate\n\nGenerated-From: {parent}\n" if generated else "Synthetic analysis fixture\n"
        ), extra_env=env)

    def project(self, parent, branch):
        selected = author.snapshot(self, parent, paths=ROUTING_OUTPUTS | {author.descriptor(branch)})
        return self.commit(parent, author.projection(selected, [branch]), generated=True)

    def advance(self, parent, branch, *, generated=True, prose=b"# A new observation\n"):
        data = author.snapshot(self, parent, paths={REGISTRY})
        row = dict(author.routing_row(data.entries, branch), catalog_note="Scope of " + branch)
        edited = self.commit(parent, {branch + "/reading.md": prose,
                                      author.descriptor(branch): json.dumps(row).encode() + b"\n"})
        return self.project(edited, branch) if generated else edited


def seed(graph):
    files = {p: e.data for p, e in fixture(new_root=False).entries.items()}
    registry = json.loads(files[REGISTRY])
    for slug in ("alpha", "beta", "delta", "gamma", "zeta"):
        root = f"series/{slug}/"
        route = {"stable_slug": slug, "series_id": slug, "repository_path": root,
                 "canonical_title": slug, "canonical_entrypoint": root + "CURRENT.md",
                 "canonical_entrypoint_status": "PRESENT_VERIFIED"}
        registry["series"].append(route)
        files[root + "CURRENT.md"] = (
            b"---\nstatus: canonical\nsupersedes: []\nsuperseded_by: []\n"
            b"do_not_use_as_current_authority: false\n---\n# State\n")
        files[root + "reading.md"] = b"Original\n"
    files[REGISTRY] = json.dumps(registry, indent=2).encode() + b"\n"
    for path in (*admission.LOADED, admission.TRAIN_CONTROL_PATH, gate.AUDIT_WORKFLOW, author.TRACKED_FILE_POLICY_PATH,
                 ".github/workflows/global-index-housekeeping.yml", ".github/workflows/nightly-integration.yml",
                 ".gitattributes", "AGENTS.md"):
        files[path] = (TOOLS.parent / path).read_bytes()
    files["governance/policies/fixture.md"] = files["governance/schemas/fixture.json"] = b"{}\n"
    policy = json.loads(files[author.TRACKED_FILE_POLICY_PATH])
    files[author.TRACKED_FILE_POLICY_PATH] = json.dumps(policy).encode()
    return graph.project(graph.commit(None, files), "series/alpha")


def pull(number, branch, head, base):
    return {"number": number, "state": "open", "draft": False, "labels": [], "mergeable": True,
            "mergeable_state": "clean", "user": {"login": gate.OWNER}, "created_at": BASE_TIME,
            "base": {"ref": "main", "repo": {"full_name": gate.REPOSITORY}, "sha": base},
            "head": {"sha": head, "ref": branch, "repo": {"full_name": gate.REPOSITORY}}}


class Provider(gate.GitHub):
    """Use the real status and workflow trust functions against local data."""
    def __init__(self, graph, base, heads, *, deferred=None):
        super().__init__("", preview=True)
        self.graph, self.base = graph, base
        self.prs, self.statuses, self.runs = {}, {}, {}
        self.main_rule = copy.deepcopy(RULESET)
        self.refs_rule = {"id": rehearsal.CONTINUING_RULESET, "enforcement": "active", "target": "branch",
                          "conditions": {"ref_name": {"include": [
                              "refs/heads/series/**", "refs/heads/studies/**", "refs/heads/integration-train/**"
                          ], "exclude": []}}, "current_user_can_bypass": "never", "bypass_actors": [],
                          "rules": [{"type": "deletion"}, {"type": "non_fast_forward"}]}
        self.certify(base, "main")
        for number, (branch, head) in enumerate(heads.items(), 1):
            self.add(number, branch, head, "pending" if branch == deferred else "success")

    def add(self, number, branch, head, state="success"):
        self.prs[number] = pull(number, branch, head, self.base)
        self.certify(head, branch, state)

    def certify(self, sha, branch, state="success", *, tests=10):
        run = 100 + len(self.runs)
        counts = f"{tests} tests, 0 failed, 0 errors, 0 skipped"
        description = (f"Authored content passed ({counts}); awaiting housekeeping to regenerate routing outputs"
                       if state == "pending" else f"Exact commit passed the repository audit: {counts}")
        self.statuses[sha] = {"state": state, "context": gate.AUDIT, "id": run + 500,
                              "description": description,
                              "creator": {"id": gate.AUDIT_REPORTER_ID, "login": "github-actions[bot]"},
                              "target_url": f"https://github.com/{gate.REPOSITORY}/actions/runs/{run}",
                              "created_at": BASE_TIME}
        self.runs[run] = {"id": run, "run_attempt": 1, "run_started_at": BASE_TIME,
                          "head_sha": sha, "head_branch": branch, "event": "push",
                          "actor": {"login": gate.OWNER}, "triggering_actor": {"login": gate.OWNER},
                          "head_repository": {"full_name": gate.REPOSITORY},
                          "repository": {"full_name": gate.REPOSITORY}, "status": "completed",
                          "path": gate.AUDIT_WORKFLOW, "workflow_id": gate.AUDIT_WORKFLOW_ID,
                          "conclusion": "success"}

    def head(self, branch):
        if branch == "main":
            if getattr(self, "follow_rehearsal", False):
                tip = self.graph.git("rev-parse", "refs/rehearsal/main")
                if tip != self.base:
                    self.base = tip
                    self.certify(tip, "main")
            return self.base
        return next(p["head"]["sha"] for p in self.prs.values() if p["head"]["ref"] == branch)

    def pages(self, path):
        if path.startswith("commits/"):
            value = self.statuses.get(path.split("/")[1])
            return [] if value is None else [value]
        if path.startswith("pulls?"):
            query = urllib.parse.parse_qs(path.split("?", 1)[1])
            return [pr for pr in reversed(list(self.prs.values()))
                    if pr["state"] == "open" and ("head" not in query or
                      query["head"] == [gate.OWNER + ":" + pr["head"]["ref"]])]
        if path in ("keys", "invitations"):
            return []
        if path == "collaborators?affiliation=all":
            return [{"login": gate.OWNER}]
        raise AssertionError(path)

    def request(self, method, path, payload=None):
        if method != "GET":
            raise AssertionError("Unexpected remote mutation")
        if path.startswith("pulls/"):
            return self.prs[int(path.split("/")[1])]
        if path.startswith("actions/runs/") and path.endswith("/jobs"):
            run = self.runs[int(path.split("/")[2])]
            if path != f"actions/runs/{run['id']}/attempts/{run['run_attempt']}/jobs":
                raise AssertionError("Wrong attempt")
            passed = {"status": "completed", "conclusion": "success"}
            return {"total_count": 2, "jobs": [
                {"id": run["id"] * 10 + i, "name": name, "run_id": run["id"], **passed,
                 "run_attempt": run["run_attempt"], "head_sha": run["head_sha"],
                 "steps": [{"name": step, **passed} for step in steps]}
                for i, (name, steps) in enumerate(admission.AUDIT_JOBS.items())
            ]}
        if path.startswith("actions/runs/"):
            return self.runs[int(path.split("/")[-1])]
        if path.startswith("actions/workflows/"):
            if "event=repository_dispatch" in path:
                return {"workflow_runs": [r for r in reversed(list(self.runs.values()))
                                          if r["event"] == "repository_dispatch"]}
            sha = urllib.parse.parse_qs(path.split("?", 1)[1])["head_sha"][0]
            return {"workflow_runs": [r for r in reversed(list(self.runs.values())) if r["head_sha"] == sha]}
        if path == f"rulesets/{gate.MAIN_RULESET_ID}":
            return self.main_rule
        if path == f"rulesets/{rehearsal.CONTINUING_RULESET}":
            return self.refs_rule
        if not path:
            return {"allow_merge_commit": True, "full_name": gate.REPOSITORY, "default_branch": "main"}
        if path == "/user":
            return {"login": gate.OWNER}
        raise AssertionError(path)


def sign(subject, key, **overrides):
    receipt = {"schema": admission.REVIEW_SCHEMA, "subject": subject, "reviewer": gate.OWNER,
               "role": "integration-steward", "findings": copy.deepcopy(admission.REQUIRED_FINDINGS),
               "reviewed_at": admission.now(), **overrides}
    return {**receipt, "mac": hmac.digest(key, author.canonical(receipt), "sha256").hex()}


def preview(provider, graph, reviews, key, size=3):
    plan = {}
    train.plan_train(provider, graph, plan, reviews, key, size, time.monotonic() + 120)
    return plan


def provision(graph, original=None, prefix=""):
    original = original or seed(graph)
    base = graph.advance(original, f"series/{prefix}beta")
    heads = {branch: graph.advance(original, branch, generated=i != 2)
             for i, branch in enumerate(f"series/{prefix}{slug}" for slug in ("alpha", "delta", "gamma"))}
    for branch, head in {"main": base, **heads}.items():
        graph.git("update-ref", f"refs/heads/{branch}", head)
    provider = Provider(graph, base, heads, deferred=f"series/{prefix}gamma")
    key = secrets.token_bytes(32)
    forecast = preview(provider, graph, {}, key)
    reviews = {row["pr"]: sign(row["review_subject"], key) for row in forecast["dispositions"]}
    plan = preview(provider, graph, reviews, key)
    return original, provider, key, forecast, plan


class TrainTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.store = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.store.cleanup)
        cls.graph = LocalGraph(Path(cls.store.name))
        cls.original, cls.api, cls.key, cls.forecast, cls.plan = provision(cls.graph)

    def setUp(self):
        self.api = copy.deepcopy(type(self).api)
        self.plan = copy.deepcopy(type(self).plan)
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.out = Path(temp.name)
        self.stage = self.plan["staging"]
        self.base = self.plan["base"]
        self.members = self.plan["members"]
        self.head = self.members[0]["head"]

    def test_no_review_means_no_train_and_age_then_pr_order_is_stable(self):
        self.assertEqual(self.forecast["order"], [])
        self.assertEqual(self.forecast["forecast"], [1, 2, 3])
        self.assertNotIn("staging", self.forecast)
        self.assertEqual(self.plan["order"], [1, 2, 3])
        self.assertEqual(self.plan["outcome"], "constructed_preview")
        self.assertIsNone(self.plan["tier_b"])
        self.assertIsNone(self.plan["post_integration"])
        self.assertTrue(all(m["author"]["merge_base"] == self.original for m in self.members))
        for limit in (1, 6, True):
            with self.assertRaises(author.Refusal):
                preview(self.api, self.graph, {}, self.key, limit)

    def test_stale_controller_cannot_report_a_forecast_without_reviews(self):
        for path in ("tools/train_gate.py", gate.CONTROLLER):
            source = author.snapshot(self.graph, self.base, paths={path}).entries[path].data
            api = copy.deepcopy(self.api)
            api.base = self.graph.commit(self.base, {path: source + b"# Moved main\n"})
            api.certify(api.base, "main")
            report = {}
            with self.subTest(path=path), self.assertRaises(gate.Halt):
                train.plan_train(api, self.graph, report, {}, self.key, 3, time.monotonic() + 120)
            self.assertNotIn("dispositions", report)
            self.assertNotIn("forecast", report)
            self.assertNotEqual(report["outcome"], "insufficient_reviewed_members")

    def test_forecast_retains_author_evidence_but_blocks_failed_push(self):
        self.api.statuses[self.head]["state"] = "failure"
        report = preview(self.api, self.graph, {}, self.key)
        row = report["dispositions"][0]
        self.assertEqual(row["tier_a"]["outcome"], "reviewable")
        self.assertFalse(row["tier_a"]["integrated"])
        self.assertFalse(row["source_audit"]["verified"])
        self.assertEqual(row["kind"], "audit")
        self.assertNotIn(row["pr"], report["forecast"])
        self.assertNotIn("review_subject", row)
        self.assertNotIn("staging", report)

    def test_train_transport_and_log_remain_read_only(self):
        self.assertEqual(self.graph.git("remote"), "")
        with self.assertRaises(gate.Halt):
            self.graph.push("series/alpha", self.head, "")
        with self.assertRaises(gate.Halt):
            gate.GitHub("", preview=True).request("POST", "pulls")
        report = {"labels": ["one\n::warning::two", "##[warning]example", "é"]}
        line = train.log_json(report)
        self.assertFalse(any(token in line for token in ("\n", "::", "##[")))
        self.assertEqual(json.loads(line), report)

    def test_audit_isolates_credentials_without_overriding_disposable_git_fixtures(self):
        sensitive = {"OWNER_TOKEN", "READ_TOKEN", "TRAIN_REVIEW_KEY", "GITHUB_TOKEN", "GH_TOKEN",
                     "GIT_CONFIG_COUNT", "GIT_REPLACE_REF_BASE", "GIT_DIR", "PYTHONPATH"}
        with mock.patch.dict(os.environ, dict.fromkeys(sensitive | {"GIT_NO_REPLACE_OBJECTS"}, "untrusted")):
            for step in ("clone", "validate", "regressions", "whitespace"):
                env = audit.audit_environment(self.out, self.stage["branch"], step)
                self.assertFalse(sensitive.intersection(env))
                self.assertEqual(env["GIT_CONFIG_GLOBAL"], os.devnull)
                self.assertEqual(env["GIT_TERMINAL_PROMPT"], "0")
                self.assertEqual(env.get("GIT_NO_REPLACE_OBJECTS"), None if step == "regressions" else "1")

    def test_raw_cache_cannot_reuse_a_different_blob_for_the_same_path(self):
        path = "series/alpha/reading.md"
        self.graph.blob_cache.clear()
        from character_index_core import GIT_METRICS
        original = author.snapshot(self.graph, self.original, paths={path})
        prior = GIT_METRICS["cached_blob_reads"]
        repeated = author.snapshot(self.graph, self.original, paths={path})
        self.assertEqual(original.entries, repeated.entries)
        self.assertEqual(GIT_METRICS["cached_blob_reads"], prior + 1)
        edited = author.snapshot(self.graph, self.head, paths={path})
        self.assertNotEqual(original.get(path).data, edited.get(path).data)

    def test_real_conflicts_regenerate_once_preserving_every_parent_and_authored_blob(self):
        graph = self.graph
        self.assertTrue(any(s["routing_conflicts"] for s in self.stage["merges"]))
        self.assertEqual(graph.git("rev-parse", "refs/heads/main"), self.base)
        with mock.patch.object(train, "projection", wraps=train.projection) as render:
            self.assertEqual(train.assemble(graph, self.base, self.members), self.stage)
            self.assertEqual(render.call_count, 1)
        for member in self.members:
            branch, head = member["branch"], member["head"]
            self.assertEqual(graph.git("rev-parse", "refs/heads/" + branch), head)
            self.assertTrue(graph.ancestor(head, self.stage["head"]))
            self.assertFalse(graph.ancestor(self.base, head))
            self.assertEqual(graph.git("diff", "--name-only", head, self.stage["head"], "--", branch), "")
        snapshot = author.snapshot(graph, self.stage["head"], paths=ROUTING_OUTPUTS)
        for branch in ("series/alpha", "series/beta", "series/delta", "series/gamma"):
            self.assertEqual(author.routing_row(snapshot.entries, branch)["catalog_note"], "Scope of " + branch)
        self.assertEqual(self.members[-1]["source_audit"]["state"], "pending")
        self.assertTrue(self.members[-1]["author"]["routing_deferred"])
        self.assertEqual(set(self.stage["generated_sha256"]), ROUTING_OUTPUTS)

    def test_scope_and_owner_exclusions_even_when_reverted(self):
        for path in ("tools/train_author.py", "tools/train_gate.py", "tools/train_audit.py",
                     "tools/integration_train.py", "tools/tests/train_rehearsal.py",
                     "governance/policies/ANALYTICAL_TRAIN_PREVIEW.md"):
            self.assertFalse(gate.eligible_paths("agent/fix", {path}))
        self.assertFalse(gate.eligible_paths(self.stage["branch"], {"series/alpha/reading.md"}))
        for path in ("series/other/file.md", "governance/policies/a.md", ".github/workflows/a.yml",
                     "series/alpha/SOURCE_BOUNDARY.json", "series/alpha/.repository/run-closure.json",
                     "series/alpha/Ledger.tabs/Sheet1.tsv", "series/alpha/Sub/Ledger.tabs",
                     "series/alpha/SOURCE_BOUNDARIES.json", "series/alpha/source_locks.json",
                     "series/alpha/RUN_CLOSURES.md", "series/alpha/source admissions.md",
                     "series/alpha/publication-manifests.json", "series/alpha/authority_scopes.md",
                     "series/alpha/Licences.txt", "series/alpha/Licenses.txt",
                     "series/alpha/rights.md", "series/alpha/analysis.py", "characters/registry/a.jsonl",
                     "characters/reconstruction_capabilities/a/b.jsonl", "provenance/rights.md"):
            with self.subTest(path=path), self.assertRaises(gate.Blocked):
                author.scope("series/alpha", {path: ["000000", "100644", "", "", "A"]})
        for name in ("Bright.md", "Ledger.tabsheet.tsv", "sources.md"):
            author.scope("series/alpha", {"series/alpha/" + name: ["000000", "100644", "", "", "A"]})
        with self.assertRaises(gate.Blocked):
            author.scope(gate.PACTRIH.rstrip("/"), {gate.PACTRIH + "maintenance/checkpoint.json": []})
        path = gate.AUDIT_WORKFLOW
        changed = self.graph.commit(self.original, {path: b"spoof\n"})
        hidden = self.graph.commit(changed, {path: (TOOLS.parent / path).read_bytes(),
                                             "series/alpha/new.md": b"new\n"})
        with self.assertRaisesRegex(gate.Blocked, "out-of-root"):
            author.author_check(self.graph, self.base, hidden, "series/alpha")

    def test_real_conflicts_replacements_and_unapproved_commits_stop(self):
        graph = self.graph
        conflicting = graph.commit(self.original, {"series/alpha/reading.md": b"Different\n"})
        with self.assertRaisesRegex(author.Refusal, "Authored merge conflict"):
            train.mechanical_merge(graph, conflicting, self.head)
        with self.assertRaisesRegex(author.Refusal, "Main also changed"):
            author.author_check(graph, conflicting, self.head, "series/alpha")
        for content, reason in ((None, "Delete"), (b"source_boundary: changed\n", "provenance")):
            bad = graph.commit(self.original, {"series/alpha/reading.md": content})
            with self.assertRaisesRegex(author.Refusal, reason):
                author.author_check(graph, self.base, bad, "series/alpha")
        foreign = graph.commit(self.original, {"series/alpha/reading.md": b"ok\n"}, identity="untrusted")
        with self.assertRaisesRegex(gate.Halt, "identity"):
            author.author_check(graph, self.base, foreign, "series/alpha")

    def test_identity_stop_records_pr_commit_and_cause_before_aborting(self):
        branch = "series/zeta"
        foreign = self.graph.commit(self.original, {branch + "/reading.md": b"new\n"}, identity="untrusted")
        self.api.add(4, branch, foreign)
        report = {}
        with self.assertRaisesRegex(gate.Halt, f"PR #4.*{foreign}"):
            train.plan_train(self.api, self.graph, report, {}, self.key, 3, time.monotonic() + 120)
        row = report["dispositions"][-1]
        self.assertEqual((row["pr"], row["kind"], row["tier_a"]["outcome"]), (4, "identity", "blocked"))
        self.assertIn(foreign, row["reason"])
        self.assertNotIn("staging", report)
        with mock.patch.object(self.graph, "verify_identities", side_effect=gate.GitError("log", 128)), \
                self.assertRaises(gate.GitError):
            preview(self.api, self.graph, {}, self.key)

    def test_generated_files_are_not_an_authored_escape_hatch(self):
        graph = self.graph
        bad = graph.commit(self.head, {"series/README.md": b"tamper with the wrapper\n"}, generated=True)
        with self.assertRaisesRegex(author.Refusal, "Non-reproducible"):
            author.author_check(graph, self.base, bad, "series/alpha")
        bad = graph.commit(self.original, {author.descriptor("series/alpha"): b'{"stable_slug":"beta"}\n'})
        with self.assertRaisesRegex(author.Refusal, "Descriptor"):
            author.author_check(graph, self.base, bad, "series/alpha")
        sample = author.snapshot(graph, self.original, paths=ROUTING_OUTPUTS)
        registry = json.loads(sample.entries[REGISTRY].data)
        registry["series"].append(registry["series"][0])
        sample.entries[REGISTRY] = author.SnapshotEntry(REGISTRY, "100644", json.dumps(registry).encode())
        with self.assertRaisesRegex(author.Refusal, "duplicate|conflicting"):
            author.projection(sample, ["series/alpha"])

    def test_union_rejects_hidden_authored_generated_owner_or_workflow_bytes(self):
        allowed = {p: change for m in self.members for p, change in m["author"]["delta"].items()
                   if p not in ROUTING_OUTPUTS}
        outputs = author.snapshot(self.graph, self.stage["tree"], paths=ROUTING_OUTPUTS)
        expected = {p: e.data for p, e in outputs.entries.items()}
        for path, data in (("series/alpha/reading.md", b"replacement"), ("series/delta/reading.md", None),
                           ("series/alpha/hidden.md", b"extra"), ("series/README.md", b"forged"),
                           (gate.AUDIT_WORKFLOW, b"reduced"), ("LICENSE.md", b"altered")):
            corrupt = self.graph.commit(self.stage["head"], {path: data})
            with self.subTest(path=path), self.assertRaises(author.Refusal):
                train.prove_union(self.graph, self.base, self.graph.tree(corrupt), allowed, expected)

    def test_review_cannot_follow_a_new_head_or_assert_owner_authority(self):
        member = self.members[0]
        subject = member["review"]["subject"]
        for receipt in ({}, {**member["review"], "mac": "0" * 64}, sign(subject, self.key, reviewer="other"),
                        sign(subject, self.key, reviewed_at=BASE_TIME),
                        sign(subject, self.key, findings={**admission.REQUIRED_FINDINGS, "dependencies": [2]}),
                        sign(subject, self.key, findings={**admission.REQUIRED_FINDINGS, "owner_decision_required": True})):
            with self.subTest(receipt=receipt.keys()), self.assertRaises(author.Refusal):
                admission.verify_review(subject, receipt, self.key)
        with self.assertRaises(author.Refusal):
            admission.verify_review({**subject, "head": self.base}, member["review"], self.key)
        with self.assertRaises(author.Refusal):
            admission.verify_review(subject, member["review"], secrets.token_bytes(32))

    def test_foreign_held_closed_draft_repair_duplicate_and_advanced_pr_are_ineligible(self):
        for path, value in ((("user", "login"), "outsider"), (("head", "repo", "full_name"), "other/repo"),
                            (("base", "repo", "full_name"), "fork/other"), (("base", "ref"), "other"),
                            (("head", "repo"), None), (("labels",), [{"name": "NIGHTLY-HOLD"}]),
                            (("labels",), [{"name": "nightly-hold"}]), (("draft",), True),
                            (("labels",), [{"name": "character-repair"}]), (("state",), "closed"),
                            (("head", "sha"), self.base)):
            provider = copy.deepcopy(self.api)
            target = provider.prs[1]
            for part in path[:-1]:
                target = target[part]
            target[path[-1]] = value
            with self.subTest(path=path), self.assertRaises(gate.Blocked):
                admission.live_pr(provider, self.members[0])
        self.api.prs[88] = self.api.prs[1]
        with self.assertRaisesRegex(gate.Blocked, "duplicate"):
            admission.live_pr(self.api, self.members[0])

    def test_trusted_status_must_be_latest_successful_exact_push(self):
        for field, bad in (("creator", {"login": "someone"}), ("context", author.AUTHOR_CHECK),
                           ("target_url", "invalid"), ("created_at", "2020-01-01T00:00:00Z"),
                           *(("state", bad) for bad in ("failure", "neutral", "pending", "error", "skipped"))):
            api = copy.deepcopy(self.api)
            api.statuses[self.base][field] = bad
            with self.subTest(field=field, bad=bad), self.assertRaises(gate.Blocked):
                admission.trusted_push(api, self.graph, self.base, "main", self.base)
        for field, bad in (("event", "repository_dispatch"), ("event", "workflow_dispatch"),
                           ("head_sha", self.head), ("head_branch", "other"), ("path", "other.yml"),
                           ("workflow_id", 12), ("triggering_actor", {"login": "outsider"}),
                           ("status", "queued"), ("run_attempt", 0),
                           *(("conclusion", state) for state in ("skipped", "neutral", "cancelled", "timed_out", None))):
            api = copy.deepcopy(self.api)
            api.runs[100][field] = bad
            with self.subTest(field=field, bad=bad), self.assertRaises(gate.Blocked):
                admission.trusted_push(api, self.graph, self.base, "main", self.base)
        self.api.runs[999] = {**self.api.runs[100], "id": 999, "status": "queued"}
        with self.assertRaises(gate.Blocked):
            admission.trusted_push(self.api, self.graph, self.base, "main", self.base)

    def test_incomplete_job_or_counts_block_even_a_green_push(self):
        status = self.api.statuses[self.base]
        for description in ("test counts unavailable", "", status["description"].replace("0 skipped", "1 skipped"),
                            status["description"].replace("10 tests", "0 tests")):
            with mock.patch.dict(status, {"description": description}), self.assertRaisesRegex(
                    author.Refusal, "regression totals"):
                admission.trusted_push(self.api, self.graph, self.base, "main", self.base)
        request = self.api.request
        path = "actions/runs/100/attempts/1/jobs"
        for problem in ("missing", "attempt", "sha", "skipped", "wrong step", "reporter", "null job", "null step"):
            data = request("GET", path)
            job, reporter = data["jobs"]
            if problem == "missing":
                data["jobs"].pop()
            if problem == "attempt":
                job["run_attempt"] += 1
            if problem == "sha":
                job["head_sha"] = self.head
            if problem == "skipped":
                job["steps"][2]["conclusion"] = "skipped"
            if problem == "wrong step":
                job["steps"][2]["name"] = "Run author checks"
            if problem == "reporter":
                reporter["status"] = "queued"
            if problem == "null job":
                data["jobs"][0] = None
            if problem == "null step":
                job["steps"][0] = None
            with self.subTest(problem=problem), mock.patch.object(
                    self.api, "request", side_effect=lambda m, p: data if p == path else request(m, p)
            ), self.assertRaises(author.Refusal):
                admission.trusted_push(self.api, self.graph, self.base, "main", self.base)

    def test_dispatch_requires_an_exact_generated_child_and_a_trusted_parent(self):
        member = self.members[0]
        parent = self.graph.git("rev-parse", self.head + "^")
        self.api.certify(parent, member["branch"], "pending")
        run = self.api.runs[101]
        run.update(event="repository_dispatch", head_branch="main", head_sha=self.base,
                   display_title="Routing audit " + self.head, actor={"login": "github-actions[bot]"},
                   triggering_actor={"login": "github-actions[bot]"})
        receipt = admission.trusted_source(self.api, self.graph, self.base, member["author"])
        self.assertEqual(receipt["parent"]["sha"], parent)
        for inputs in ([False], [True, False]):
            with mock.patch.object(admission, "same_audit_inputs", side_effect=inputs), \
                    self.assertRaisesRegex(author.Refusal, "Audit inputs differ"):
                admission.trusted_source(self.api, self.graph, self.base, member["author"])
        for field, value in (("display_title", "Routing audit " + parent), ("head_branch", member["branch"]),
                             ("triggering_actor", {"login": gate.OWNER}), ("run_attempt", 2)):
            with self.subTest(field=field), mock.patch.dict(run, {field: value}), self.assertRaises(gate.Blocked):
                admission.trusted_source(self.api, self.graph, self.base, member["author"])
        with mock.patch.dict(self.api.runs, {902: {**run, "id": 902, "status": "queued"}}), \
                self.assertRaisesRegex(gate.Blocked, "current exact dispatch"):
            admission.trusted_source(self.api, self.graph, self.base, member["author"])
        self.api.statuses[parent]["state"] = "failure"
        with self.assertRaises(gate.Blocked):
            admission.trusted_source(self.api, self.graph, self.base, member["author"])

    def test_control_hashes_and_credential_isolation_are_binding(self):
        from validate_repository import validate_nightly_integration, validate_train_controls
        source = author.snapshot(self.graph, self.base, paths={admission.TRAIN_CONTROL_PATH, gate.CONTROLLER},
                                 prefixes=(".github/workflows/",))
        policy_path = admission.TRAIN_CONTROL_PATH
        self.assertEqual(validate_train_controls(source), [])
        self.assertEqual(validate_nightly_integration(source), [])
        for field, value in (("mode", "APPLY"), ("allow_remote_writes", True),
                             ("allow_post_merge_reuse", True), ("integration_check", author.AUTHOR_CHECK)):
            policy = json.loads(source.entries[policy_path].data)
            policy[field] = value
            entry = author.SnapshotEntry(policy_path, "100644", json.dumps(policy).encode())
            with self.subTest(field=field), mock.patch.dict(source.entries, {policy_path: entry}):
                self.assertTrue(validate_train_controls(source))
        path = ".github/workflows/nightly-integration.yml"
        for old, new in ((b"--train --mode preview", b"--train --mode apply"),
                         (b"READ_TOKEN:", b"OWNER_TOKEN:"), (b"train-preview", b"train-apply"),
                         (b"git init .", b"echo ${{ secrets.NIGHTLY_INTEGRATION_TOKEN }}"),
                         (b"--require-hashes", b"--no-cache-dir")):
            entry = author.SnapshotEntry(path, "100644", source.entries[path].data.replace(old, new, 1))
            with self.subTest(old=old), mock.patch.dict(source.entries, {path: entry}):
                self.assertTrue(validate_nightly_integration(source))
                self.assertTrue(validate_train_controls(source))
        path = gate.AUDIT_WORKFLOW
        entry = author.SnapshotEntry(path, "100644", source.entries[path].data.replace(
            b"python tools/audit_execution.py", b"echo skipped"))
        with mock.patch.dict(source.entries, {path: entry}):
            self.assertTrue(validate_train_controls(source))

    def test_members_fail_closed_on_recheck_without_any_write(self):
        for change in ("main", "source", "hold", "receipt", "missing"):
            api = copy.deepcopy(self.api)
            if change == "main":
                api.base = self.head
            if change == "source":
                api.prs[1]["head"]["sha"] = self.base
            if change == "hold":
                api.prs[1]["labels"] = [{"name": "nightly-hold"}]
            if change == "receipt":
                api.statuses[self.head]["id"] += 1
            if change == "missing":
                del api.statuses[self.head]
            with self.subTest(change=change), self.assertRaises(gate.Blocked):
                admission.recheck(api, self.graph, self.plan, self.key)

    def test_disjoint_directories_do_not_prove_independence(self):
        for field, values in (("subjects", (["subject"], ["subject"])),
                              ("referenced_roots", (["series/delta"], [])),
                              ("commits", ([self.head], [self.head]))):
            members = copy.deepcopy(self.members)
            for member, value in zip(members, values):
                member["author"][field] = value
            with self.subTest(field=field), self.assertRaises(author.Refusal):
                train.assemble(self.graph, self.base, members)

    def test_combined_evaluation_conflict_from_real_entrypoints_survives_individual_checks(self):
        members = []
        for i, state in enumerate(("HOLD", "OPEN")):
            branch = self.members[i]["branch"]
            data = (f"# Evaluation\n\n```yaml\ncharacter_evaluation:\n  state: {state}\n"
                    "  reason: review\n  release_when: checked\n  subjects: ['sample:person@anime']\n```\n")
            path = branch + "/CURRENT.md"
            original = self.graph.git("show", f"{self.original}:{path}", raw=True)
            head = self.graph.commit(self.original, {path: original + data.encode()})
            members.append({"pr": i + 1, "branch": branch, "head": head,
                            "author": author.author_check(self.graph, self.base, head, branch)})
        with self.assertRaisesRegex(author.Refusal, "evaluation state"):
            train.assemble(self.graph, self.base, members)
        # Even ignoring the planner's summary, the merged declarations are incompatible.
        joined = self.graph.merge_tree(members[0]["head"], members[1]["head"])
        with self.assertRaisesRegex(author.Refusal, "held subjects .*sample:person"):
            train.check_combined_impacts(self.graph, joined, members)

    def test_valid_author_link_can_be_invalid_in_the_combined_tree(self):
        graph = self.graph
        ref = "series/zeta/reading.md"
        later = graph.commit(self.base, {ref: None})
        heads = [graph.commit(self.original, {f"series/{slug}/reading.md": data})
                 for slug, data in (("alpha", b"[Read earlier](../zeta/reading.md)\n"), ("delta", b"OK\n"))]
        members = []
        for i, head in enumerate(heads):
            branch = self.members[i]["branch"]
            members.append({"pr": i + 1, "branch": branch, "head": head,
                            "author": author.author_check(graph, later, head, branch)})
        self.assertIsNone(train.interaction(*members))
        with self.assertRaisesRegex(author.Refusal, "unresolved Markdown link"):
            train.assemble(graph, later, members)

    def test_reverted_source_admission_and_inline_rights_changes_are_held(self):
        path = "series/alpha/reading.md"
        for change in (b"source_admission: new\n", b'{"key": 4, "rights_basis": "new"}\n'):
            bad = self.graph.commit(self.original, {path: change})
            edited = self.graph.commit(bad, {path: b"Ordinary new reading\n"})
            with self.assertRaisesRegex(author.Refusal, "provenance"):
                author.author_check(self.graph, self.base, edited, "series/alpha")

    def test_nested_boundary_edits_are_held_even_if_reverted_with_unchanged_key(self):
        for name, data in (
                ("reading.md", b"~~~yaml\nsource_boundary:\n  through: S01E12\n~~~\n"),
                ("limits.yaml", b"source_boundary:\n  - S01E12\n  - extra\n"),
                ("limits.yaml", b"source_boundary:\n- S01E12\n"),
                ("limits.yaml", b"source_boundary:\n# admitted range\n  through: S01E12\n"),
                ("limits.yaml", b"  - source_boundary:\n      included:\n        - S01E12\n"),
                ("limits.json", b'{\n  "source_boundary": {\n    "through": "S01E12"\n  }\n}\n'),
                ("limits.json", b'{\n"rights": {\n"through": "S01E12"\n}\n}\n'),
                ("reading.md", b'~~~json\n{\n  "rights": {\n    "through": "S01E12"\n  }\n}\n~~~\n')):
            path = "series/alpha/" + name
            base = self.graph.commit(self.base, {path: data})
            changed = self.graph.commit(base, {path: data.replace(b"S01E12", b"S02E12")})
            reverted = self.graph.commit(changed, {path: data, "series/alpha/other.md": b"Ordinary\n"})
            with self.subTest(data=data), self.assertRaisesRegex(author.Refusal, "provenance"):
                author.author_check(self.graph, base, reverted, "series/alpha")

    def test_unchanged_boundary_allows_sibling_edits(self):
        path = "series/alpha/reading.md"
        data = b"source_boundary:\n  through: S01E12\nobservations:\n  note: old\n"
        base = self.graph.commit(self.base, {path: data})
        head = self.graph.commit(base, {path: data.replace(b"old", b"new")})
        self.assertEqual(author.author_check(self.graph, base, head, "series/alpha")["head"], head)

    def test_singletons_are_only_bounded_diagnostics(self):
        results = audit.isolate(self.members, lambda subset, _: train.assemble(self.graph, self.base, subset),
                                time.monotonic() + 120)
        self.assertEqual([r["prs"] for r in results], [[1, 2], [3]])
        self.assertTrue(all(r["diagnostic_only"] for r in results))
        self.assertEqual(audit.isolate(self.members, self.fail, 0), [])
        deferred = audit.isolate(self.members, self.fail, time.monotonic() + 1200, previous_seconds=1800)
        self.assertEqual(len(deferred), 1)
        self.assertEqual(deferred[0]["outcome"], "not_run")
        self.assertEqual(deferred[0]["kind"], "budget")
        with self.assertRaises(author.Refusal):
            train.verify_combination(self.graph, {**self.plan, "members": self.members[:1]}, self.key)
        probe = mock.Mock(side_effect=author.Refusal("timed out", "timeout"))
        audit.isolate(self.members, probe, time.monotonic() + 10)
        probe.assert_called_once()

    def test_construction_failure_keeps_bounded_diagnostics_without_publishing_a_subset(self):
        construct = train.assemble

        def incompatible(graph, base, members, **options):
            if len(members) > 2:
                raise author.Refusal("Incompatible projection", "generated")
            return construct(graph, base, members, **options)

        report = {}
        reviews = {m["pr"]: m["review"] for m in self.members}
        with mock.patch.object(train, "assemble", side_effect=incompatible), self.assertRaises(author.Refusal):
            train.plan_train(self.api, self.graph, report, reviews, self.key, 3, time.monotonic() + 120)
        self.assertEqual(report["kind"], "generated")
        self.assertEqual(len(report["isolation"]), 2)
        self.assertTrue(all(not r["probe"]["audited"] for r in report["isolation"]))
        self.assertNotIn("staging", report)

    def test_infrastructure_and_missing_reports_do_not_trigger_deterministic_retries(self):
        with self.assertRaisesRegex(author.Refusal, "timed out"):
            train.assemble(self.graph, self.base, self.members, deadline=0)
        self.assertEqual(audit.failure_kind("validate", 1, self.out, self.head), "infrastructure")
        admission.persist(self.out / "audit-timings.json", {"audited_commit": self.head, "outcome": "failure"})
        (self.out / "validate.log").write_text("FAIL: broken link\n", encoding="utf-8")
        self.assertEqual(audit.failure_kind("validate", 1, self.out, self.head), "validator")
        self.assertEqual(audit.failure_kind("validate", 1, self.out, self.base), "infrastructure")
        self.assertEqual(audit.failure_kind("validate", 2, self.out, self.head), "infrastructure")
        regression = {"commit": self.head, "tests_run": 2, "discovered_tests": 2,
                      "failures": 1, "errors": 0, "skipped": 0}
        for changes, expected in [({}, "regression"), ({"skipped": 1}, "infrastructure"),
                                  ({"errors": 1}, "infrastructure"), ({"tests_run": 1}, "infrastructure")]:
            admission.persist(self.out / "tests.json", {**regression, **changes})
            self.assertEqual(audit.failure_kind("regressions", 1, self.out, self.head), expected)

    def test_cli_retains_specific_failures_and_blocks_later_races(self):
        def construct(api, graph, report, *args):
            report.update(self.plan)
            if outcome == "construction_failed":
                report.update(outcome=outcome, isolation=[{"diagnostic_only": True}])
                raise author.Refusal("construction conflict", "conflict")

        def local(graph, report, *args):
            report["outcome"] = outcome
            if outcome == "local_audit_failed":
                raise author.Refusal("suite failed", "regression")

        for outcome, expected, kind in (("construction_failed", "construction_failed", "conflict"),
                                        ("local_audit_failed", "local_audit_failed", "regression"),
                                        ("local_audit_passed", "blocked", "race")):
            path = self.out / (outcome + ".json")
            args = SimpleNamespace(report=path, reviews=self.out / "reviews", batch_size=3, audit_train=True)
            with self.subTest(outcome=outcome), mock.patch.dict(os.environ, {
                    "GITHUB_ACTIONS": "false", "GITHUB_STEP_SUMMARY": "", "TRAIN_REVIEW_KEY": self.key.hex()
            }), mock.patch.object(train, "read_reviews", return_value={}), \
                    mock.patch.object(train, "TrainGraph") as graph, mock.patch("builtins.print"), \
                    mock.patch.object(train, "plan_train", side_effect=construct), \
                    mock.patch.object(audit, "run_local_audit", side_effect=local), \
                    mock.patch.object(train, "recheck", side_effect=author.Refusal("main moved", "race")):
                graph.return_value.discovery_tip.return_value = None
                self.assertEqual(train.cli(args), 1)
                saved = json.loads(path.read_bytes())
                self.assertEqual((saved["outcome"], saved["kind"]), (expected, kind))
                if expected == "construction_failed":
                    self.assertTrue(saved["isolation"][0]["diagnostic_only"])

    def test_cli_never_routes_a_train_to_apply(self):
        for args in (["--mode", "apply", "--train"], ["--batch-size", "2"],
                     ["--train", "--branch", "series/a"], ["--audit-train"], ["--train", "--batch-size", "6"]):
            with self.subTest(args=args), mock.patch.object(sys, "argv", ["gate", *args]), \
                    mock.patch.object(gate, "GitHub", side_effect=AssertionError), \
                    mock.patch.object(sys, "stderr"), self.assertRaises(SystemExit):
                gate.main()

    def setup_rehearsal(self):
        self.graph.git("update-ref", "refs/rehearsal/main", self.base)
        self.api.follow_rehearsal = True
        self.api.add(42, self.stage["branch"], self.stage["head"])
        lease = rehearsal.Reservation(self.out, self.stage["id"])
        lease.acquire()
        owner_key = secrets.token_bytes(32)
        receipt = admission.trusted_push(self.api, self.graph, self.base, self.stage["branch"], self.stage["head"])
        subject = rehearsal.owner_subject(self.plan, 42, receipt, lease)
        approval = hmac.digest(owner_key, author.canonical(subject), "sha256").hex()
        return dict(api=self.api, graph=self.graph, plan=self.plan, key=self.key, number=42,
                    reservation=lease, approval=approval, owner_key=owner_key, permissions=PERMISSIONS)

    def test_end_to_end_local_cas_preserves_history_and_only_succeeds_after_c(self):
        args = self.setup_rehearsal()
        path = self.out / "result.json"
        rehearsal.rehearse(**args, path=path)
        receipt = json.loads(path.read_bytes())
        self.assertEqual(receipt["outcome"], "rehearsal_verified")
        self.assertEqual(receipt["request"], {"path": "pulls/42/merge", "sha": self.stage["head"],
                                               "merge_method": "merge"})
        post = receipt["post_integration"]
        self.assertEqual(post["audit"]["sha"], post["merge"])
        self.assertEqual(post["tree"], self.stage["tree"])
        self.assertEqual([m["disposition"] for m in post["members"]], ["inspect_pr"] * 3)
        self.assertEqual(self.graph.git("rev-parse", "refs/heads/main"), self.base)
        self.assertFalse(args["reservation"].path.exists())
        with self.assertRaisesRegex(gate.Halt, "already attempted"):
            rehearsal.rehearse(**args, path=path)

    def test_staging_head_mutation_and_wrong_owner_or_scope_block_handoff(self):
        args = self.setup_rehearsal()
        with self.assertRaisesRegex(gate.Halt, "credential scope"):
            rehearsal.protected_request(**{**args, "permissions": {}})
        with mock.patch.object(rehearsal, "verify_combination") as replay:
            self.api.prs[42]["head"]["sha"] = self.base
            with self.assertRaises(gate.Blocked):
                rehearsal.protected_request(**args)
            self.api.prs[42]["head"]["sha"] = self.stage["head"]
            with mock.patch.dict(self.api.main_rule, clear=False):
                self.api.main_rule.pop("bypass_actors", None)
                with self.assertRaisesRegex(gate.Halt, "bypass"):
                    rehearsal.protected_request(**args)
            with self.assertRaisesRegex(gate.Blocked, "Owner did not accept"):
                rehearsal.protected_request(**{**args, "approval": "0" * 64})
            self.api.refs_rule["enforcement"] = "disabled"
            with self.assertRaisesRegex(gate.Halt, "protection"):
                rehearsal.protected_request(**args)
            self.assertEqual(replay.call_count, 4)
        self.assertEqual(self.graph.git("rev-parse", "refs/rehearsal/main"), self.base)

    def test_race_after_final_read_is_not_retried_and_blocks_the_next_writer(self):
        args = self.setup_rehearsal()
        path = self.out / "ambiguous.json"
        checked = rehearsal.protected_request

        def move_main(**kwargs):
            result = checked(**kwargs)
            self.graph.git("update-ref", "refs/rehearsal/main", self.head, self.base)
            return result

        with mock.patch.object(rehearsal, "protected_request", side_effect=lambda *a: move_main(**args)) as intent:
            with self.assertRaisesRegex(gate.Halt, "not confirmed"):
                rehearsal.rehearse(**args, path=path)
            intent.assert_called_once()
        self.assertEqual(json.loads(path.read_bytes())["kind"], "race")
        self.assertEqual(self.graph.git("rev-parse", "refs/rehearsal/main"), self.head)
        with self.assertRaisesRegex(gate.Halt, "reserved"):
            rehearsal.Reservation(self.out, "another").acquire()

    def test_wrong_tree_timeout_and_failed_main_are_integrated_unverified(self):
        stage = self.stage
        for failure in ("tree", "failure", "timeout", "ancestry"):
            plan = copy.deepcopy(self.plan)
            tree = self.graph.tree(self.base) if failure == "tree" else stage["tree"]
            merged = train.merge_commit(self.graph, tree, self.base, self.head if failure == "ancestry"
                                        else stage["head"], failure)
            self.api.base = merged
            self.api.certify(merged, "main", {"failure": "failure", "timeout": "pending"}.get(failure, "success"))
            path = self.out / f"{failure}.json"
            with self.subTest(failure=failure), self.assertRaises((gate.Halt, gate.Blocked)):
                rehearsal.verify_integrated(self.api, self.graph, plan, merged, path, wait_seconds=0)
            receipt = json.loads(path.read_bytes())
            self.assertEqual(receipt["outcome"], "integrated_unverified")
            self.assertEqual(receipt["post_integration"]["merge"], merged)
            self.assertTrue(receipt["post_integration"]["reason"])
            self.assertNotIn("members", receipt["post_integration"])

    def test_constituent_advance_is_preserved_after_main_passes(self):
        merged = train.merge_commit(self.graph, self.stage["tree"], self.base, self.stage["head"], "aggregate")
        self.api.base = merged
        self.api.certify(merged, "main")
        advanced = self.graph.commit(self.head, {"series/alpha/reading.md": b"Unseen work\n"})
        self.api.prs[1]["head"]["sha"] = advanced
        self.api.prs[2].update(state="closed", merged=True, merge_commit_sha=merged)
        self.api.prs[3].update(state="closed", merged=True, merge_commit_sha=self.stage["merges"][0]["commit"])
        rehearsal.verify_integrated(self.api, self.graph, self.plan, merged, self.out / "post.json", wait_seconds=0)
        rows = self.plan["post_integration"]["members"]
        self.assertEqual(rows[0]["integrated_head"], self.head)
        self.assertEqual(rows[0]["observed_head"], advanced)
        self.assertEqual(rows[0]["disposition"], "preserve_advanced_branch")
        self.assertEqual(rows[1]["disposition"], "provider_recognized")
        self.assertEqual(rows[2]["disposition"], "inspect_pr")
        self.assertFalse(self.graph.ancestor(advanced, merged))

    def test_full_validation_failure_is_not_waived_by_green_authors(self):
        path = self.out / "failed.json"
        failure = author.Refusal("cross-project invariant failed", "validator")
        with mock.patch.object(audit, "audit_commit", side_effect=failure) as check, \
                self.assertRaisesRegex(author.Refusal, "cross-project"):
            audit.run_local_audit(self.graph, self.plan, path, self.key)
        self.assertEqual(check.call_count, 3)
        self.assertEqual([call.kwargs["validator_only"] for call in check.call_args_list], [False, True, True])
        self.assertEqual(self.plan["tier_b"]["outcome"], "failure")
        self.assertEqual(len(self.plan["isolation"]), 2)
        self.assertNotIn("request", self.plan)
        self.assertIsNone(self.plan["post_integration"])
        with self.assertRaises(gate.Halt):
            rehearsal.rehearse(**self.setup_rehearsal(), path=self.out / "attempt.json")

    def test_tampered_saved_manifest_and_changed_control_bytes_are_not_authority(self):
        self.stage["head"] = self.head
        with self.assertRaisesRegex(author.Refusal, "Recomputed"):
            train.verify_combination(self.graph, self.plan, self.key)
        self.plan["controls"]["tools"] = "0" * 40
        with self.assertRaisesRegex(author.Refusal, "control"):
            train.verify_combination(self.graph, self.plan, self.key)
        changed = self.graph.commit(self.base, {gate.AUDIT_WORKFLOW: b"forged audit\n"})
        self.api.add(86, "series/untrusted", changed)
        with self.assertRaisesRegex(author.Refusal, "Audit inputs differ.*merge main.*push"):
            admission.trusted_push(self.api, self.graph, self.base, "series/untrusted", changed)

    def test_regression_failure_preserves_evidence_without_splitting(self):
        path = self.out / "regression.json"
        with mock.patch.object(audit, "verify_combination"), mock.patch.object(
                audit, "audit_commit", side_effect=author.Refusal("suite failed", "regression")) as check, \
                self.assertRaisesRegex(author.Refusal, "suite failed"):
            audit.run_local_audit(self.graph, self.plan, path, self.key)
        check.assert_called_once()
        saved = json.loads(path.read_bytes())
        self.assertEqual(saved["outcome"], "local_audit_failed")
        self.assertEqual(saved["tier_b"]["kind"], "regression")
        self.assertNotIn("isolation", saved)
        self.assertNotIn("request", saved)

    def test_lease_is_exclusive_and_not_automatically_reclaimed_after_interruption(self):
        a = rehearsal.Reservation(self.out, "first")
        b = rehearsal.Reservation(self.out, "second")
        a.acquire()
        with self.assertRaises(gate.Halt):
            b.acquire()
        with self.assertRaises(gate.Halt):
            b.release()
        a.release()
        b.acquire()
        with self.assertRaises(gate.Halt):
            a.verify()
        b.release()

    def test_indented_evaluation_holds_cannot_disappear_between_review_and_assembly(self):
        def change(branch, block):
            path = branch + "/CURRENT.md"
            original = self.graph.git("show", f"{self.original}:{path}", raw=True)
            data = f"\n```yaml\n# Current declaration\n{block}\n```\n".encode()
            return self.graph.commit(self.original, {path: original + data})

        branch = self.members[0]["branch"]
        for malformed in ("  character_evaluation:\n    state: [OPEN]", "  sequential_execution: ["):
            head = change(branch, malformed)
            with self.subTest(block=malformed), self.assertRaisesRegex(author.Refusal, "Unresolved evaluation"):
                author.author_check(self.graph, self.base, head, branch)
        members = []
        for i, state in enumerate(("HOLD", "OPEN")):
            branch = self.members[i]["branch"]
            head = change(branch, f"  character_evaluation:\n    state: {state}\n    reason: review\n"
                          "    release_when: checked\n    subjects: ['sample:person@anime']")
            receipt = author.author_check(self.graph, self.base, head, branch)
            self.assertEqual(receipt["evaluation"]["tag"]["state"], state)
            self.assertEqual(receipt["subjects"], ["sample:person@anime"])
            members.append({"pr": i + 1, "branch": branch, "head": head, "author": receipt})
        with self.assertRaisesRegex(author.Refusal, "evaluation state"):
            train.assemble(self.graph, self.base, members)
        joined = self.graph.merge_tree(members[0]["head"], members[1]["head"])
        with self.assertRaisesRegex(author.Refusal, "held subjects .*sample:person"):
            train.check_combined_impacts(self.graph, joined, members)

    def test_partial_and_legacy_reservations_remain_blocked_without_takeover(self):
        lease = rehearsal.Reservation(self.out, "original")
        with mock.patch.object(os, "fsync", side_effect=OSError("uncertain write")), \
                self.assertRaisesRegex(gate.Halt, "Cannot confirm"):
            lease.acquire()
        self.assertTrue(lease.path.is_file())
        with self.assertRaises(gate.Halt):
            rehearsal.Reservation(self.out, "second").acquire()
        lease.path.write_bytes(b"")
        with self.assertRaisesRegex(gate.Halt, "Lost"):
            lease.release()
        legacy = rehearsal.Reservation(self.out / "prior", "next")
        legacy.path.mkdir(parents=True)
        with self.assertRaises(gate.Halt):
            legacy.acquire()
        self.assertTrue(legacy.path.is_dir())

    def test_denied_release_keeps_holder_and_never_reports_a_completed_rehearsal(self):
        args = self.setup_rehearsal()
        lease = args["reservation"]
        original = lease.release
        path = self.out / "result.json"

        def deny():
            receipt = json.loads(path.read_bytes())
            self.assertEqual(receipt["outcome"], "verified_pending_release")
            self.assertEqual(receipt["post_integration"]["audit"]["state"], "success")
            with mock.patch.object(Path, "unlink", side_effect=PermissionError("read-only")):
                original()

        with mock.patch.object(lease, "release", side_effect=deny) as release, \
                self.assertRaisesRegex(gate.Halt, "release unconfirmed"):
            rehearsal.rehearse(**args, path=path)
        release.assert_called_once()
        receipt = json.loads(path.read_bytes())
        self.assertEqual(receipt["outcome"], "release_unconfirmed")
        self.assertEqual(receipt["error"], "PermissionError")
        self.assertNotIn("reservation_released_at", receipt)
        lease.verify()
        with self.assertRaises(gate.Halt):
            rehearsal.Reservation(self.out, "another").acquire()
        with self.assertRaisesRegex(gate.Halt, "already attempted"):
            rehearsal.rehearse(**args, path=path)
        self.assertEqual(self.graph.git("rev-parse", "refs/rehearsal/main"), receipt["post_integration"]["merge"])

    def test_an_independent_process_cannot_acquire_a_held_writer(self):
        import subprocess

        script = (
            "import sys\n"
            "from pathlib import Path\n"
            "import nightly_integration as gate\n"
            "sys.path.insert(0, 'tests')\n"
            "from train_rehearsal import Reservation\n"
            "lease = Reservation(Path(sys.argv[1]), 'child')\n"
            "try:\n"
            "    lease.acquire()\n"
            "except gate.Halt as exc:\n"
            "    print(exc)\n"
            "else:\n"
            "    lease.release()\n"
            "    print('released')\n"
        )

        def attempt():
            return subprocess.check_output(
                [sys.executable, "-c", script, str(self.out)], cwd=TOOLS,
                env=audit.audit_environment(self.out, "main", "lease"), text=True,
            ).strip()

        lease = rehearsal.Reservation(self.out, "parent")
        lease.acquire()
        self.assertIn("already reserved", attempt())
        lease.verify()
        lease.release()
        self.assertEqual(attempt(), "released")
        self.assertFalse(lease.path.exists())


if __name__ == "__main__":
    unittest.main()
