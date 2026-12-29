"""Plan a bounded analytical train and construct its exact tree without publishing."""
from __future__ import annotations

import json
import os
import time
from collections import Counter
from pathlib import Path

import nightly_integration as gate
from character_evaluation_hold import evaluation_holds, read_declarations
from character_index_core import DISCOVERY_REGISTRY_PREFIX, DomainError, read_discovery_registry
from train_author import (
    AUTHOR_CHECK, Refusal, author_check, descriptor, digest, path_delta, projection, routing_row, sha256, snapshot,
)
from train_gate import (
    RESERVED, check_pr, controls, instant, live_pr, now, persist, read_reviews, recheck,
    review_subject, trusted_push, trusted_source, verify_review, verify_runtime,
)
from update_repository_indexes import ROUTING_OUTPUTS
from validate_repository import validate_markdown_links

SCHEMA = "analytical-integration-train/v1"


class TrainGraph(gate.Graph):
    def __init__(self, directory: Path):
        super().__init__(directory)
        self.blob_cache = {}

    def push(self, *args, **kwargs):
        raise gate.Halt("Train preview prohibits remote writes")

    def fetch(self, sha: str) -> None:
        # Negotiation needs local refs. FETCH_HEAD alone would download the
        # same shared history again for each member of this disposable graph.
        sha = gate.exact_sha(sha)
        self.git("fetch", "--no-tags", "origin", f"{sha}:refs/train-inputs/{sha}")

    def discovery_tip(self) -> str | None:
        ref = "refs/heads/character-registry"
        result = self.git("ls-remote", "--heads", "origin", ref)
        if not result:
            return None
        sha, name = result.split("\t")
        if name != ref:
            raise gate.Halt("Unexpected discovery branch identity")
        return gate.exact_sha(sha)


def mechanical_merge(graph, left: str, right: str) -> tuple[str, list[str]]:
    """Return Git's merge tree, allowing conflicts only at the five exact paths."""
    try:
        result = graph.git("merge-tree", "--write-tree", "--name-only", "-z",
                           gate.exact_sha(left), gate.exact_sha(right), raw=True)
    except gate.GitError as error:
        if error.returncode != 1:
            raise
        fields = error.output.split(b"\0")
        if not fields or b"" not in fields[1:] or not gate.SHA.fullmatch(fields[0].decode()):
            raise
        paths = {p.decode() for p in fields[1:fields.index(b"", 1)]}
        if not paths or paths - ROUTING_OUTPUTS:
            raise Refusal(f"Authored merge conflict: {sorted(paths)}", "conflict") from error
        return fields[0].decode(), sorted(paths)
    return gate.exact_sha(result.split(b"\0", 1)[0].decode()), []


def materialize(graph, tree: str, outputs: dict[str, bytes]) -> str:
    """Use only an isolated bare repo's index. Never take a conflict side."""
    if set(outputs) != ROUTING_OUTPUTS:
        raise Refusal("Incomplete or unexpected generator output", "generated")
    graph.git("read-tree", gate.exact_sha(tree))
    rows = []
    for path, content in sorted(outputs.items()):
        oid = gate.exact_sha(graph.git("hash-object", "-w", "--stdin", input_text=content.decode()))
        rows.append(f"100644 {oid}\t{path}\0")
    graph.git("update-index", "-z", "--index-info", input_text="".join(rows))
    return gate.exact_sha(graph.git("write-tree"))


def merge_commit(graph, tree: str, left: str, right: str, message: str) -> str:
    # Replays with the same admission produce the same two-parent commit.
    when = max(int(graph.git("show", "-s", "--format=%ct", sha)) for sha in (left, right))
    identity = {
        f"GIT_{role}_{field}": value for role in ("AUTHOR", "COMMITTER")
        for field, value in (("NAME", gate.AUTHOR["name"]), ("EMAIL", gate.AUTHOR["email"]),
                             ("DATE", f"@{when} +0000"))
    }
    return gate.exact_sha(graph.git("commit-tree", tree, "-p", left, "-p", right,
                                    input_text=message + "\n", extra_env=identity))


def interaction(a: dict, b: dict) -> str | None:
    if a["branch"] == b["branch"] or a["pr"] == b["pr"] or a["head"] == b["head"]:
        return "Duplicate root, PR or head"
    first, second = a["author"], b["author"]
    if a["branch"] in second["referenced_roots"] or b["branch"] in first["referenced_roots"]:
        return "Cross-project link needs joint review"
    if set(first["subjects"]) & set(second["subjects"]):
        return "Shared discovery evidence or evaluation state requires reconciliation"
    if set(first["commits"]) & set(second["commits"]):
        return "Shared unpublished history"
    return None


def prove_union(graph, base: str, tree: str, expected: dict, generated: dict) -> None:
    actual = path_delta(graph, base, tree)
    authored = {p: change for p, change in actual.items() if p not in ROUTING_OUTPUTS}
    if authored != expected:
        raise Refusal("Combined paths, modes or blob identities differ from the reviewed union", "validator")
    outputs = snapshot(graph, tree, paths=ROUTING_OUTPUTS)
    if set(generated) != ROUTING_OUTPUTS or any(
        not outputs.get(p) or outputs.entries[p].data != data for p, data in generated.items()
    ):
        raise Refusal("Combined routing bytes differ from the canonical projection", "generated")


def check_combined_impacts(graph, tree: str, members: list[dict]) -> None:
    """Read the actual joined tree, independently of the forecast's summaries."""
    roots = {item["branch"] for item in members}
    changed = {p for item in members for p in item["author"]["delta"]} - ROUTING_OUTPUTS
    source = snapshot(graph, tree, paths=changed | ROUTING_OUTPUTS,
                      prefixes=(DISCOVERY_REGISTRY_PREFIX,), inventory=True)
    errors = validate_markdown_links(source)
    if errors:
        raise Refusal(errors[0], "validator")
    entrypoints, subjects = {}, {}
    for root in sorted(roots):
        entrypoint = routing_row(source.entries, root)["canonical_entrypoint"]
        entrypoints[root] = entrypoint
        if entrypoint in changed:
            tag, _ = read_declarations(source.entries[entrypoint].data, entrypoint)
            if tag:
                for subject in tag.get("subjects", []):
                    subjects.setdefault(subject, set()).add(root)
    for record in read_discovery_registry(source).records:
        for item in record.get("evidence", []):
            path = item["repository_path"]
            root = "/".join(path.split("/")[:2])
            if root in roots and (path in changed or entrypoints[root] in changed):
                subjects.setdefault(record["analysis_subject_id"], set()).add(root)
    shared = {s: sorted(affected) for s, affected in subjects.items() if len(affected) > 1}
    if shared:
        held = evaluation_holds(source, shared)
        raise Refusal(f"Combined discovery evidence or evaluation state requires review: "
                      f"{sorted(shared)} including held subjects {sorted(held)}", "conflict")


def assemble(graph, base: str, members: list[dict], *, deadline: float | None = None) -> dict:
    """Replay one ordered combination. A singleton is for isolation probes only."""
    if not 1 <= len(members) <= 5:
        raise Refusal("Invalid combination size")
    admission = digest({"base": base, "members": members})
    routing = snapshot(graph, base, paths=ROUTING_OUTPUTS)
    starting = {path: routing.entries[path].data for path in ROUTING_OUTPUTS}
    for i, member in enumerate(members):
        if deadline is not None and time.monotonic() >= deadline:
            raise Refusal("Construction timed out", "timeout")
        for prior in members[:i]:
            reason = interaction(member, prior)
            if reason:
                raise Refusal(reason, "conflict")
        branch, head = member["branch"], member["head"]
        if (head != member["author"]["head"] or branch != member["author"]["branch"]
                or graph.tree(head) != member["author"]["tree"]):
            raise Refusal("Source binding changed", "race")
        path = descriptor(branch)
        routing.entries.update(snapshot(graph, head, paths={path}).entries)
    # No member-provided registry or catalog becomes an input. Until the last
    # merge, keep the base projection in each intermediate, unpublished tree.
    combined = projection(routing, [member["branch"] for member in members])
    expected, steps, left = {}, [], base
    for i, member in enumerate(members):
        if deadline is not None and time.monotonic() >= deadline:
            raise Refusal("Construction timed out", "timeout")
        head = member["head"]
        tree, conflicts = mechanical_merge(graph, left, head)
        outputs = combined if i == len(members) - 1 else starting
        tree = materialize(graph, tree, outputs)
        for path, change in member["author"]["delta"].items():
            if path not in ROUTING_OUTPUTS:
                if path in expected or not path.startswith(member["branch"] + "/"):
                    raise Refusal("Duplicate or foreign authored path")
                expected[path] = change
        prove_union(graph, base, tree, expected, outputs)
        message = f"Train {admission}: merge #{member['pr']} {member['branch']} at {head}"
        commit = merge_commit(graph, tree, left, head, message)
        steps.append({"commit": commit, "tree": tree, "parents": [left, head], "routing_conflicts": conflicts})
        left = commit
    check_combined_impacts(graph, steps[-1]["tree"], members)
    graph.verify_identities(base, left)
    return {"id": admission, "branch": RESERVED + admission, "head": left, "tree": steps[-1]["tree"],
            "merges": steps, "generated_sha256": {p: sha256(data) for p, data in combined.items()}}


def verify_combination(graph, plan: dict, key: bytes) -> None:
    """A saved manifest is evidence, never an executable instruction or trusted input."""
    members, base = plan["members"], plan["base"]
    if (plan["schema"] != SCHEMA or plan["repository"] != gate.REPOSITORY or not 2 <= len(members) <= 5
            or type(plan["limit"]) is not int or not len(members) <= plan["limit"] <= 5
            or plan["order"] != [member["pr"] for member in members]
            or plan["controls"] != controls(graph, base)
            or members != sorted(members, key=lambda m: (instant(m["created_at"]), m["pr"]))):
        raise Refusal("Invalid train identity, size, order or control definition")
    for member in members:
        author = author_check(graph, base, member["head"], member["branch"])
        if digest(author) != digest(member["author"]):
            raise Refusal("Review scope or validation changed", "race")
        subject = review_subject(member["pr"], author, member["source_audit"])
        verify_review(subject, member["review"], key)
    if assemble(graph, base, members) != plan["staging"]:
        raise Refusal("Recomputed staging commit, parents, paths or tree differ", "race")


def inventory(api, graph, report: dict, reviews: dict, key: bytes, limit: int, deadline: float) -> None:
    if type(limit) is not int or not 2 <= limit <= 5:
        raise Refusal("Batch size must be between two and five")
    base = api.head("main")
    graph.fetch(base)
    # Bind every forecast, reviewed or not, to the controller on this exact main.
    verify_runtime(graph, base)
    report.update(base=base, controls=controls(graph, base), limit=limit, base_audit=None,
                  dispositions=[], forecast=[], members=[])
    try:
        report["base_audit"] = trusted_push(api, graph, base, "main", base)
    except Refusal as exc:
        report["base_blocker"] = str(exc)
    prs = api.pages("pulls?state=open")
    counts = Counter(p["head"]["ref"] for p in prs if
                     (p["head"].get("repo") or {}).get("full_name") == gate.REPOSITORY)
    forecast = []
    for pr in sorted(prs, key=lambda p: (instant(p["created_at"]), p["number"])):
        branch, number, head = pr["head"]["ref"], pr["number"], pr["head"]["sha"]
        row = {"pr": number, "branch": branch, "head": head, "draft": pr.get("draft"),
               "tier_a": None, "source_audit": None, "opened_by": (pr.get("user") or {}).get("login"),
               "created_at": pr["created_at"], "base_branch": pr["base"]["ref"],
               "repository": (pr["head"].get("repo") or {}).get("full_name"),
               "labels": sorted(label["name"] for label in (pr.get("labels") or [])), "outcome": "excluded"}
        report["dispositions"].append(row)
        try:
            if time.monotonic() >= deadline:
                raise Refusal("Planning budget exhausted", "timeout")
            check_pr(pr, branch=branch, head=head, number=number)
            if counts[branch] != 1 or not gate.BRANCH.fullmatch(branch) or branch + "/" == gate.PACTRIH:
                raise Refusal("Duplicate PR, owner route or non-analytical branch")
            candidate = {"pr": number, "branch": branch, "head": head, "created_at": pr["created_at"]}
            live_pr(api, candidate)
            graph.fetch(head)
            _, row["routing_conflicts"] = mechanical_merge(graph, base, head)
            row["tier_a"] = {"check": AUTHOR_CHECK, "outcome": "checking"}
            author = author_check(graph, base, head, branch)
            row["tier_a"].update(outcome="reviewable", integrated=False, tree=author["tree"],
                                 changed_paths=sorted(author["delta"]), subjects=author["subjects"],
                                 authority_changes=author["authority_changes"])
            row.update(merge_base=author["merge_base"], authored_sha256=author["authored_sha256"],
                       deferred=author["routing_deferred"], referenced_roots=author["referenced_roots"])
            try:
                source = trusted_source(api, graph, base, author)
            except gate.Blocked as exc:
                row["source_audit"] = {"verified": False, "reason": str(exc)}
                raise
            row["source_audit"] = {"verified": True, **source}
            subject = review_subject(number, author, source)
            row.update(review_subject=subject)
            candidate.update(author=author, source_audit=source)
            constraints = [{"pr": other["pr"], "reason": reason} for other in forecast
                           if (reason := interaction(candidate, other))]
            row["constraints"] = constraints
            if len(forecast) < limit and not constraints:
                forecast.append(candidate)
            if number not in reviews:
                raise Refusal("No independent review receipt")
            verify_review(subject, reviews[number], key)
            candidate["review"] = reviews[number]
            if not report["base_audit"]:
                raise Refusal("Main lacks the required successful push audit", "audit")
            for other in report["members"]:
                reason = interaction(candidate, other)
                if reason:
                    raise Refusal(f"With #{other['pr']}: {reason}", "conflict")
            if len(report["members"]) == limit:
                row.update(outcome="deferred", reason="Batch full, retain original age")
                continue
            report["members"].append(candidate)
            row.update(outcome="selected", reason="Reviewed, validated and independent")
        except gate.UnapprovedIdentity as exc:
            # Publication policy treats a possible non-owner commit as a repository-wide stop.
            reason = f"PR #{number} ({branch}) — {exc}"
            row["tier_a"].update(outcome="blocked", reason=reason)
            row.update(kind=exc.kind, reason=reason)
            raise gate.UnapprovedIdentity(reason) from exc
        except (gate.Blocked, DomainError) as exc:
            if row["tier_a"] and row["tier_a"]["outcome"] == "checking":
                row["tier_a"].update(outcome="blocked", reason=str(exc))
            row.update(reason=str(exc), kind=getattr(exc, "kind", "eligibility"))
    report.update(forecast=[c["pr"] for c in forecast], predicted_size=len(forecast),
                  order=[m["pr"] for m in report["members"]])
    report["observed_main"] = api.head("main")
    if report["observed_main"] != base:
        raise Refusal("Main reads disagree during preview", "race")


def isolate(members, probe, deadline: float, *, previous_seconds: float = 0) -> list[dict]:
    """At most two diagnostic halves. Never admit, publish or merge a subset."""
    middle = (len(members) + 1) // 2
    results = []
    for subset in (members[:middle], members[middle:]):
        start = time.monotonic()
        if not subset or start >= deadline:
            break
        row = {"prs": [item["pr"] for item in subset], "diagnostic_only": True}
        results.append(row)
        if previous_seconds > deadline - start:
            row.update(kind="budget", outcome="not_run", previous_seconds=previous_seconds,
                       reason="Previous check cost exceeds remaining diagnostic budget")
            break
        try:
            row["probe"] = probe(subset, deadline)
        except Refusal as exc:
            row.update(kind=exc.kind, reason=str(exc))
            if exc.kind not in {"conflict", "generated", "validator"}:
                break
        finally:
            previous_seconds = row["seconds"] = time.monotonic() - start
    return results


def plan_train(api, graph, report: dict, reviews: dict, key: bytes, limit: int, deadline: float) -> None:
    report.update(schema=SCHEMA, repository=gate.REPOSITORY, started=now(), preview=True,
                  outcome="planning", tier_b=None, post_integration=None)
    inventory(api, graph, report, reviews, key, limit, deadline)
    if len(report["members"]) < 2:
        report["outcome"] = "insufficient_reviewed_members"
        return
    if time.monotonic() >= deadline:
        raise Refusal("Planning deadline reached", "timeout")
    verify_runtime(graph, report["base"])
    recheck(api, graph, report, key)
    started = time.monotonic()
    try:
        staging = assemble(graph, report["base"], report["members"], deadline=deadline)
    except Refusal as exc:
        report.update(outcome="construction_failed", kind=exc.kind, reason=str(exc))
        if exc.kind in {"conflict", "generated", "validator"}:
            def probe(subset, end):
                trial = assemble(graph, report["base"], subset, deadline=end)
                return {"head": trial["head"], "tree": trial["tree"], "audited": False}
            stopped = time.monotonic()
            report["isolation"] = isolate(report["members"], probe, min(deadline, stopped + 120),
                                          previous_seconds=stopped - started)
        raise
    if time.monotonic() >= deadline:
        raise Refusal("Planning deadline reached during construction", "timeout")
    graph.git("update-ref", "refs/heads/" + staging["branch"], staging["head"], "0" * 40)
    report.update(staging=staging, outcome="rechecking")
    recheck(api, graph, report, key)
    report["outcome"] = "constructed_preview"


def log_json(report: dict) -> str:
    """Keep even legacy inline runner command delimiters out of the single log line."""
    encoded = json.dumps(report, ensure_ascii=True, sort_keys=True)
    return encoded.replace("#", r"\u0023").replace("::", r"\u003a\u003a")


def cli(args) -> int:
    from train_audit import run_local_audit

    path = args.report.resolve()
    root = Path(__file__).resolve().parents[1]
    if path.is_relative_to(root) or path.exists():
        raise SystemExit("Train reports require a new path outside the checkout")
    report = {"preview": True, "outcome": "initializing", "started": now()}
    key_text = os.environ.pop("TRAIN_REVIEW_KEY", "")
    result = 1
    try:
        key, reviews = b"", {}
        if args.reviews:
            if args.reviews.resolve().is_relative_to(root) or os.environ.get("GITHUB_ACTIONS") == "true":
                raise Refusal("Review receipts must be supplied outside the checkout by the trusted steward")
            reviews = read_reviews(args.reviews)
            key = bytes.fromhex(key_text)
            if len(key) < 32:
                raise Refusal("Missing separate review credential")
        elif args.audit_train:
            raise Refusal("A local prospective audit requires independent review receipts")
        api = gate.GitHub(os.environ.get("READ_TOKEN", ""), preview=True)
        with gate.temporary_graph_directory() as temporary:
            graph = TrainGraph(Path(temporary))
            plan_train(api, graph, report, reviews, key, args.batch_size, time.monotonic() + 900)
            persist(path, report)
            if args.audit_train and report.get("staging"):
                # Mirror the audit's live discovery ref, including verified absence.
                tip = graph.discovery_tip()
                report["discovery_ref"] = tip
                if tip:
                    graph.fetch(tip)
                    graph.git("update-ref", "refs/heads/character-registry", tip, "0" * 40)
                run_local_audit(graph, report, path, key)
                recheck(api, graph, report, key)
                if graph.discovery_tip() != tip:
                    raise Refusal("Discovery ref changed during validation", "race")
            result = int(args.audit_train and report["outcome"] != "local_audit_passed")
    except (gate.Halt, gate.Blocked, gate.ApiError, DomainError, OSError, ValueError, KeyError, TypeError) as exc:
        if report["outcome"] not in {"construction_failed", "local_audit_failed"}:
            report["outcome"] = "blocked"
        report.update(kind=getattr(exc, "kind", "infrastructure"), reason=str(exc))
    finally:
        report["finished"] = now()
        persist(path, report)
        # Untrusted PR labels and paths must never become runner commands or Markdown.
        print(log_json(report))
        if os.environ.get("GITHUB_STEP_SUMMARY"):
            summary = f"### Train preview\n\nForecast only, {report.get('predicted_size', 0)} compatible heads."
            Path(os.environ["GITHUB_STEP_SUMMARY"]).write_text(summary + "\n", encoding="utf-8")
    return result
