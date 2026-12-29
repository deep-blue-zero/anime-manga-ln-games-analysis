#!/usr/bin/env python3
"""Reproduce a three-member train locally. No GitHub transport or remote writes.

The small fixture models provider receipts and B/C. With --full the fixture
roots are added to a disposable copy of HEAD and both exact trees must also
pass the real validator, complete regression suite and whitespace check.
"""
from __future__ import annotations

import argparse
import contextlib
import hmac
import io
import secrets
import subprocess
import tempfile
import time
from pathlib import Path

from test_analytical_preflight import DESCRIPTOR, ENTRYPOINT, fixture
from test_integration_train import (
    PERMISSIONS, ROUTING_OUTPUTS, TOOLS, LocalGraph, Provider, admission, audit, author, gate,
    preview, provision, rehearsal, seed, sign, train,
)


def full_seed(graph: LocalGraph) -> str:
    root = TOOLS.parent
    subprocess.run(["git", "diff", "--exit-code", "HEAD", "--"], cwd=root, check=True)
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root).decode().strip()
    graph.git("fetch", "--no-tags", str(root), f"{head}:refs/replay/implementation")
    admission.verify_runtime(graph, head)
    source = fixture()
    changes, branches = {}, []
    for slug in ("alpha", "beta", "delta", "gamma"):
        name = "train-fixture-" + slug
        branch = "series/" + name
        if graph.git("ls-tree", "-r", head, "--", branch):
            raise gate.Halt("Synthetic fixture name already in use")
        branches.append(branch)
        for path in (ENTRYPOINT, DESCRIPTOR):
            changes[path.replace("example", name)] = (
                source.entries[path].data.replace(b"example", name.encode()).replace(b"Example", name.encode())
            )
        changes[branch + "/reading.md"] = b"Synthetic test fixture only.\n"
    initial = graph.commit(head, changes)
    inputs = author.snapshot(graph, initial, paths=ROUTING_OUTPUTS | {author.descriptor(b) for b in branches})
    return graph.commit(initial, author.projection(inputs, branches), generated=True)


class SerialGraph(LocalGraph):
    """Record the existing serial gate's source pushes in a local namespace."""
    def push(self, branch, sha, token):
        if token or self.git("remote"):
            raise AssertionError("Comparison requires an offline fixture")
        old = self.provider.head(branch)
        self.git("update-ref", "refs/simulation/" + branch, sha, old)
        pr = next(p for p in self.provider.prs.values() if p["head"]["ref"] == branch)
        pr["head"]["sha"] = sha
        self.provider.certify(sha, branch)


class SerialProvider(Provider):
    def request(self, method, path, payload=None):
        if method != "PUT":
            return super().request(method, path, payload)
        number = int(path.split("/")[1])
        head = self.prs[number]["head"]["sha"]
        if (path != f"pulls/{number}/merge" or payload != {"sha": head, "merge_method": "merge"}
                or not self.graph.ancestor(self.base, head)):
            raise AssertionError("Unexpected serial merge intent")
        merged = train.merge_commit(self.graph, self.graph.tree(head), self.base, head, f"Fixture #{number}")
        self.graph.git("update-ref", "refs/simulation/main", merged, self.base)
        self.base = merged
        self.prs[number].update(state="closed", merged=True, merge_commit_sha=merged)
        self.certify(merged, "main")
        return {"merged": True, "sha": merged}


def simulate_train(graph, provider, plan, key, directory):
    stage = plan["staging"]
    graph.git("update-ref", "refs/rehearsal/main", plan["base"])
    provider.follow_rehearsal = True
    provider.add(42, stage["branch"], stage["head"])
    lease = rehearsal.Reservation(directory, stage["id"])
    lease.acquire()
    receipt = admission.trusted_push(provider, graph, plan["base"], stage["branch"], stage["head"])
    decision = rehearsal.owner_subject(plan, 42, receipt, lease)
    owner_key = secrets.token_bytes(32)
    approval = hmac.digest(owner_key, author.canonical(decision), "sha256").hex()
    rehearsal.rehearse(provider, graph, plan, key, 42, lease, directory / "result.json",
                       approval, owner_key, PERMISSIONS)


def compare(first_current: bool) -> dict:
    """Compare identical clean inputs. Timers omit CI, human review and network latency."""
    with gate.temporary_graph_directory() as temporary, tempfile.TemporaryDirectory() as logs:
        graph = SerialGraph(Path(temporary))
        original = seed(graph)
        base = original if first_current else graph.commit(original, {"series/beta/reading.md": b"New main\n"})
        heads = {branch: graph.commit(original, {branch + "/reading.md": b"New analysis\n"})
                 for branch in ("series/alpha", "series/delta", "series/gamma")}
        for branch, sha in {"main": base, **heads}.items():
            graph.git("update-ref", "refs/simulation/" + branch, sha)
            graph.git("update-ref", "refs/heads/" + branch, sha)
        provider = graph.provider = SerialProvider(graph, base, heads)
        worker = gate.Integrator(provider, graph, preview=False, report_path=Path(logs) / "serial.json")
        start = time.monotonic()
        with contextlib.redirect_stdout(io.StringIO()):
            tip = worker.preflight()
            for branch, head in heads.items():
                worker.rows.append({"branch": branch})
                tip = worker.process(branch, head, tip, worker.rows[-1])
                if worker.rows[-1]["outcome"] != "merged_verified":
                    raise AssertionError("Serial fixture did not complete")
        serial = {"seconds": time.monotonic() - start, "audit_events": len(provider.runs) - 1,
                  "sync_pushes": sum("reconciled_sha" in row for row in worker.rows),
                  "tree": graph.tree(tip)}
        provider = Provider(graph, base, heads)
        key = secrets.token_bytes(32)
        start = time.monotonic()
        forecast = preview(provider, graph, {}, key)
        reviews = {row["pr"]: sign(row["review_subject"], key) for row in forecast["dispositions"]}
        plan = preview(provider, graph, reviews, key)
        simulate_train(graph, provider, plan, key, Path(logs))
        combined = {"seconds": time.monotonic() - start, "audit_events": len(provider.runs) - 1,
                    "sync_pushes": sum(graph.git("rev-parse", "refs/heads/" + b) != h for b, h in heads.items()),
                    "tree": plan["post_integration"]["tree"]}
        if (serial["tree"] != combined["tree"] or combined["sync_pushes"]
                or any(not graph.ancestor(h, plan["post_integration"]["merge"]) for h in heads.values())):
            raise AssertionError("History, tree or ref mismatch")
        return {"synthetic": True, "first_current": first_current, "provider_receipts": "simulated",
                "timing": "local controller only", "heads": heads, "base": base, "serial": serial, "train": combined}


def replay(output: Path, full: bool) -> None:
    if output.is_relative_to(TOOLS.parent):
        raise SystemExit("Choose a new output directory outside the checkout")
    output.mkdir(parents=True, exist_ok=False)
    with gate.temporary_graph_directory() as temporary:
        graph = LocalGraph(Path(temporary))
        seed = full_seed(graph) if full else None
        start = time.monotonic()
        _, provider, key, forecast, plan = provision(graph, seed, "train-fixture-" if full else "")
        for report in (forecast, plan):
            report["synthetic"] = True
            report["provider_receipts"] = "simulated"
            report["complete_local_audits"] = full
        plan["fixture_and_planning_seconds"] = time.monotonic() - start
        admission.persist(output / "preview.json", forecast)
        admission.persist(output / "manifest.json", plan)
        stage = plan["staging"]
        print(f"Constructed {stage['head']} tree {stage['tree']}", flush=True)
        if full:
            audit.run_local_audit(graph, plan, output / "manifest.json", key)
            admission.persist(output / "manifest.json", plan)
            print("Local prospective audit passed", flush=True)
        if full:
            certify = provider.certify

            def after_local_audit(sha, branch, state="success"):
                if state != "success":
                    raise gate.Halt("Rehearsal requires successful local validation")
                if branch == stage["branch"] and sha == stage["head"]:
                    return certify(sha, branch, tests=plan["tier_b"]["tests"])
                if branch != "main":
                    raise gate.Halt("Unexpected post-integration branch")
                post = {"head": sha, "branch": "main", "tree": graph.tree(sha)}
                with tempfile.TemporaryDirectory(prefix="train-post-") as directory:
                    try:
                        plan["local_tier_c"] = audit.audit_commit(graph, sha, post, time.monotonic() + 3600,
                                                                  Path(directory))
                    finally:
                        audit.preserve_reports(Path(directory), output / "result.json", "post")
                certify(sha, branch, tests=plan["local_tier_c"]["tests"])

            provider.certify = after_local_audit
        simulate_train(graph, provider, plan, key, output)
        print("Disposable rehearsal verified", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--compare", action="store_true", help="also replay clean histories through both gates")
    args = parser.parse_args()
    replay(args.output.resolve(), args.full)
    if args.compare:
        results = [compare(fresh) for fresh in (True, False)]
        admission.persist(args.output.resolve() / "comparison.json", {"comparisons": results})
        print("Matched serial and train trees for both clean histories")
