#!/usr/bin/env python3
"""Tier A for a narrow, independently reviewable analytical change.

Read Git objects only. This command neither publishes a status nor attests to
an integrated tree. The steward separately requires a trusted source run.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import posixpath
import re
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote

import nightly_integration as gate
from character_evaluation_hold import completion_transition_errors, read_declarations
from character_index_core import (
    DISCOVERY_REGISTRY_PREFIX, AuthorityGraph, DomainError, GitSnapshot, SnapshotEntry, decode_json,
    parse_authority_front_matter, read_blob_objects, read_discovery_registry,
)
from synchronize_global_registries import synchronize_snapshot
from update_repository_indexes import ROUTING_OUTPUTS, expected_outputs
from validate_repository import (
    MARKDOWN_LINK, TRACKED_FILE_POLICY_PATH, validate_bytes, validate_markdown_links,
    validate_paths,
)

AUTHOR_CHECK = "Analytical author validation"
FOCUSED_TESTS = ("test_character_evaluation_hold.py", "test_global_index_automation.py")
# Pilot scope is intentionally smaller than the serial branch contract.
BOUNDARY_PATH = re.compile(
    r"\.tabs(?:/|$)|(?:^|[^a-z])(?:rights?|licen[cs]es?|provenance|"
    r"source[-_ ]?(?:locks?|admissions?|boundar(?:y|ies))|publication[-_ ]?manifests?|"
    r"run[-_ ]?closures?|authority[-_ ]?scopes?)(?:[^a-z]|$)", re.I
)
DECLARATION = (
    r"(?:[ \t-]*|[^\n]*?[{,][ \t]*)['\"]?"
    r"(?:source_(?:admission|boundary|boundaries|rights|scope|lock|license|provenance)|"
    r"rights(?:_basis)?|licen[cs]e|provenance|authorized_start|terminal_boundary|"
    r"authority_epoch|publication_grant)['\"]?[ \t]*[:=]"
)
BOUNDARY_FIELD = re.compile(rb"^[+-]" + DECLARATION.encode(), re.I | re.M)
BOUNDARY_LINE = re.compile(DECLARATION, re.I | re.ASCII)
VALUE_SPACE = re.compile(r"\s*")
WHITESPACE = (
    ".", ":(top,glob,exclude)**/*.md",
    ":(top,literal,exclude)series/idoly-pride/V2 Analysis/02 Source Audits and Longitudinal Ledgers/"
    "02.01 Corpus Coverage and Priority Ledger/IDOLY_PRIDE_V2_SOURCE_TO_BUNDLE_PROVENANCE.csv",
)


class Refusal(gate.Blocked):
    def __init__(self, reason: str, kind: str = "eligibility"):
        super().__init__(reason)
        self.kind = kind


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical(value) -> bytes:
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode()


def digest(value) -> str:
    return sha256(canonical(value))


def descriptor(branch: str) -> str:
    name = "series" if branch.startswith("series/") else "study"
    return f"{branch}/.repository/{name}-registry.json"


def projection(base: GitSnapshot, branches: list[str]) -> dict[str, bytes]:
    """Start from trusted main wrappers and rows. Apply descriptors, then render once."""
    if gate.GENERATED != ROUTING_OUTPUTS:
        raise Refusal("Routing allowlists disagree", "generated")
    entries = dict(base.entries)
    try:
        for path in ROUTING_OUTPUTS:
            if path not in entries or not entries[path].qualifies_as_evidence:
                raise DomainError(f"Missing or nonregular routing input: {path}")
        for branch in branches:
            snapshot = GitSnapshot(base.root, base.identity, entries)
            for path, text in synchronize_snapshot(snapshot, branch).items():
                if path not in ROUTING_OUTPUTS:
                    raise DomainError("Unexpected registry output")
                entries[path] = SnapshotEntry(path, "100644", text.encode())
        rendered = expected_outputs(GitSnapshot(base.root, base.identity, entries))
        if set(rendered) - ROUTING_OUTPUTS:
            raise DomainError("Unexpected catalog output")
        return {p: rendered.get(p, entries[p].data) for p in sorted(ROUTING_OUTPUTS)}
    except (DomainError, KeyError, ValueError) as error:
        raise Refusal(f"Cannot project routing: {error}", "generated") from error


def snapshot(graph, revision: str, *, paths=(), prefixes=(), inventory=False) -> GitSnapshot:
    """Keep the optional full path inventory, loading bytes only for the selected scope."""
    tree = gate.exact_sha(revision)
    wanted = set(paths)
    names = sorted(wanted | set(prefixes))
    # Avoid platform command-line limits on a large tranche.
    selection = [] if inventory or sum(len(p) + 3 for p in names) > 12000 else ["--", *names]
    raw = graph.git("--literal-pathspecs", "ls-tree", "-r", "-z", tree, *selection, raw=True)
    entries, blobs = {}, {}
    for item in raw.split(b"\0"):
        if not item:
            continue
        header, name = item.split(b"\t", 1)
        mode, kind, oid = header.decode("ascii").split()
        path = name.decode()
        selected = path in wanted or path.startswith(tuple(prefixes))
        if not selected and not inventory:
            continue
        if kind != "blob" or mode != "100644":
            raise Refusal(f"Nonregular tree entry: {path}")
        if selected:
            blobs[path] = oid
        entries[path] = SnapshotEntry(path, mode, b"")
    # Raw, content-verified immutable bytes only. No decisions or validation
    # results survive a read, and the cache never leaves this object store.
    cache = getattr(graph, "blob_cache", None)
    data = read_blob_objects(graph.directory, blobs.values(), cache=cache)
    if cache and sum(map(len, cache.values())) > 64 * 1024 * 1024:
        cache.clear()
    for path, oid in blobs.items():
        entries[path] = SnapshotEntry(path, "100644", data[oid])
    return GitSnapshot(graph.directory, tree, entries)


def path_delta(graph, before: str, after: str) -> dict[str, list[str]]:
    """No rename detection. A review binds both modes and both complete object IDs."""
    raw = graph.git("diff", "--raw", "-z", "--no-abbrev", "--no-renames", "--no-ext-diff",
                    gate.exact_sha(before), gate.exact_sha(after), "--", raw=True)
    parts = raw.split(b"\0")
    result = {}
    for i in range(0, len(parts) - 1, 2):
        old_mode, mode, old, new, change = parts[i][1:].decode("ascii").split()
        result[parts[i + 1].decode()] = [old_mode, mode, old, new, change]
    return result


def scope(branch: str, delta: dict) -> None:
    paths = set(delta)
    if (not gate.BRANCH.fullmatch(branch) or branch + "/" == gate.PACTRIH
            or not gate.eligible_paths(branch, paths) or gate.character_paths(paths)):
        raise Refusal("Owner, curation or out-of-root change")
    for path, (previous, mode, _, _, change) in delta.items():
        if mode != "100644" or previous not in {"000000", "100644"} or change not in {"A", "M"}:
            raise Refusal(f"Delete, replacement or mode transition: {path}")
        if path in ROUTING_OUTPUTS or path == descriptor(branch):
            continue
        relative = path[len(branch) + 1:]
        if (not relative.endswith((".md", ".txt", ".json", ".jsonl", ".csv", ".tsv", ".yaml", ".yml"))
                or any(part.startswith(".") for part in relative.split("/"))
                or BOUNDARY_PATH.search(relative)):
            raise Refusal(f"Outside routine analytical content: {path}")


def boundary_blocks(data: bytes) -> list[str]:
    """Compare declarations in prose, YAML and JSON even when only a child line changed."""
    text = data.decode("utf-8-sig")
    lines = text.splitlines(keepends=True)
    blocks = []
    offset = 0
    for i, line in enumerate(lines):
        field = BOUNDARY_LINE.match(line)
        start = offset
        offset += len(line)
        if not field:
            continue
        indent = len(line) - len(line.lstrip(" \t-"))
        empty_value = not line[field.end():].split("#", 1)[0].strip()
        end = i + 1
        for j in range(end, len(lines)):
            child = lines[j].lstrip(" \t")
            depth = len(lines[j]) - len(child)
            if not child.strip() or child.startswith("#"):
                continue
            # YAML also permits a sequence at the same indentation as its key.
            sequence = empty_value and depth == indent and (child.startswith("- ") or child.strip() == "-")
            if depth <= indent and not sequence:
                break
            end = j + 1
        blocks.append("".join(lines[i:end]).rstrip("\r\n"))
        # JSON objects and arrays need not use indentation, even inside a Markdown fence.
        value = VALUE_SPACE.match(text, start + field.end()).end()
        if text.startswith(("{", "["), value):
            try:
                _, stop = json.JSONDecoder().raw_decode(text, value)
                blocks.append(text[value:stop])
            except json.JSONDecodeError:
                pass  # YAML flow syntax still has the line and indentation checks.
    return blocks


def verify_history(graph, base: str, head: str, branch: str, policy: dict) -> list[str]:
    """Check even reverted paths. The only side parents admitted are clean main imports."""
    graph.verify_identities(base, head)
    commits = []
    for line in graph.git("rev-list", "--parents", f"{base}..{head}").splitlines():
        commit, *parents = line.split()
        commits.append(commit)
        if len(parents) == 2 and graph.ancestor(parents[1], base):
            if graph.merge_tree(*parents) != graph.tree(commit):
                raise Refusal("Source merge includes a manual resolution", "conflict")
            continue
        if len(parents) != 1:
            raise Refusal("Ambiguous source ancestry")
        parent = parents[0]
        delta = path_delta(graph, parent, commit)
        scope(branch, delta)
        if not delta:
            continue
        # Validate intermediate blobs too. These commits will become reachable.
        checked = snapshot(graph, commit, paths=set(delta) | set(policy["allowed_workflows"]))
        local_policy = {**policy, "named_text_exceptions": [
            row for row in policy.get("named_text_exceptions", []) if row["path"] in delta
        ]}
        errors = validate_paths(checked, policy) + validate_bytes(checked, local_policy, "current")
        if errors:
            raise Refusal(errors[0], "validator")
        try:
            graph.git("diff", "--check", parent, commit, "--", *WHITESPACE)
        except gate.GitError as error:
            if error.returncode == 2:
                raise Refusal("Non-Markdown whitespace check failed", "validator") from error
            raise
        if set(delta) & ROUTING_OUTPUTS:
            if set(delta) - ROUTING_OUTPUTS:
                raise Refusal("Housekeeping must be a separate generated commit", "generated")
            identity = graph.git("show", "-s", "--format=%an%n%ae%n%cn%n%ce%n%B", commit).splitlines()
            if (identity[:4] != [gate.AUTHOR["name"], gate.AUTHOR["email"],
                                gate.COMMITTER["name"], gate.COMMITTER["email"]]
                    or f"Generated-From: {parent}" not in identity[4:]):
                raise Refusal("Missing housekeeping provenance", "generated")
            verify_generated(graph, parent, commit, branch)
        else:
            patch = graph.git("diff", "--no-renames", "--no-ext-diff", "--no-textconv", "--unified=0",
                              parent, commit, "--", branch + "/", raw=True)
            if BOUNDARY_FIELD.search(patch):
                raise Refusal("Source, rights or provenance declaration needs owner review")
            old_ids = [old for _, _, old, _, change in delta.values() if change == "M"]
            previous = read_blob_objects(graph.directory, old_ids, cache=getattr(graph, "blob_cache", None))
            for path, (_, _, old, _, change) in delta.items():
                before = previous[old] if change == "M" else b""
                if boundary_blocks(before) != boundary_blocks(checked.entries[path].data):
                    raise Refusal(f"Source, rights or provenance block needs owner review in {path}")
            if descriptor(branch) in delta:
                prior = snapshot(graph, parent, paths=ROUTING_OUTPUTS)
                checked_descriptor(checked.entries, branch, routing_row(prior.entries, branch))
    return commits


def routing_row(entries, branch: str) -> dict:
    namespace, slug = branch.split("/")
    registry = f"{namespace}/registry.json"
    rows = decode_json(entries[registry].data, registry)[namespace]
    identity = "series_id" if namespace == "series" else "study_id"
    matches = [r for r in rows if r.get(identity) == slug or r.get("stable_slug") == slug]
    if (len(matches) != 1 or matches[0].get(identity) != slug or matches[0].get("stable_slug") != slug
            or matches[0].get("repository_path") != branch + "/"):
        raise Refusal(f"Requires one registered root for {branch}", "generated")
    return matches[0]


def checked_descriptor(entries, branch: str, row: dict) -> None:
    # Re-routing, new roots and changes to entrypoint or authority require a separate review.
    path = descriptor(branch)
    if path in entries:
        source = decode_json(entries[path].data, path)
        if not isinstance(source, dict) or (
            {**row, "catalog_note": None} != {**source, "catalog_note": None}
        ):
            raise Refusal(f"Descriptor changes more than catalog_note: {path}", "generated")


def verify_generated(graph, parent: str, commit: str, branch: str) -> None:
    before = snapshot(graph, parent, paths=ROUTING_OUTPUTS)
    after = snapshot(graph, commit, paths=ROUTING_OUTPUTS | {descriptor(branch)})
    if descriptor(branch) in after.entries:
        before.entries[descriptor(branch)] = after.entries[descriptor(branch)]
    checked_descriptor(before.entries, branch, routing_row(before.entries, branch))
    expected = projection(before, [branch])
    if any(after.entries[p].data != content for p, content in expected.items()):
        raise Refusal("Non-reproducible change inside a shared routing file", "generated")


def references(source: GitSnapshot, changed: set[str], branch: str) -> list[str]:
    roots = set()
    for path in changed:
        if not path.endswith(".md"):
            continue
        for link in MARKDOWN_LINK.findall(source.entries[path].data.decode()):
            target = unquote(link.split("#", 1)[0])
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), target))
            root = "/".join(resolved.split("/")[:2])
            if gate.BRANCH.fullmatch(root) and root != branch:
                roots.add(root)
    return sorted(roots)


def author_check(graph, base: str, head: str, branch: str) -> dict:
    base, head = gate.exact_sha(base), gate.exact_sha(head)
    if not gate.BRANCH.fullmatch(branch) or branch + "/" == gate.PACTRIH:
        raise Refusal("Not a routine analytical branch")
    bases = graph.git("merge-base", "--all", base, head).splitlines()
    if len(bases) != 1 or bases[0] == head:
        raise Refusal("No unique unintegrated review basis")
    basis = gate.exact_sha(bases[0])
    delta = path_delta(graph, basis, head)
    scope(branch, delta)
    authored = set(delta) - ROUTING_OUTPUTS
    if not authored:
        raise Refusal("No authored change")
    if graph.git("diff", "--name-only", "-z", basis, base, "--", branch + "/"):
        raise Refusal("Main also changed this project since review basis", "conflict")
    policy = decode_json(graph.git("show", f"{base}:{TRACKED_FILE_POLICY_PATH}", raw=True),
                         TRACKED_FILE_POLICY_PATH)
    commits = verify_history(graph, base, head, branch, policy)
    source = snapshot(graph, head, paths=ROUTING_OUTPUTS, prefixes=(branch + "/",), inventory=True)
    errors = validate_paths(source, policy) + validate_markdown_links(source)
    project = GitSnapshot(graph.directory, head, {
        p: entry for p, entry in source.entries.items() if p.startswith(branch + "/")
    })
    authority = AuthorityGraph(project)
    errors.extend(authority.errors)
    original = snapshot(graph, basis, paths=authored | ROUTING_OUTPUTS)
    row = routing_row(original.entries, branch)
    current = snapshot(graph, base, paths=ROUTING_OUTPUTS, prefixes=(DISCOVERY_REGISTRY_PREFIX,))
    if row != routing_row(current.entries, branch):
        raise Refusal("Registered project changed on main", "conflict")
    checked_descriptor(source.entries, branch, row)
    entrypoint = row.get("canonical_entrypoint")
    if (not isinstance(entrypoint, str) or not entrypoint.startswith(branch + "/")
            or entrypoint not in project.entries or row.get("canonical_entrypoint_status") != "PRESENT_VERIFIED"
            or not authority.current_eligible(entrypoint)):
        raise Refusal("No verified project entrypoint")
    before = original.get(entrypoint)
    tag, state = read_declarations(project.entries[entrypoint].data, entrypoint)
    if entrypoint in authored:
        errors.extend(completion_transition_errors(
            before.data if before else None, project.entries[entrypoint].data, entrypoint))
        if (tag and tag["source"] == "MALFORMED_TAG") or any(
                hold["source"] == "UNREADABLE_RUN_STATE" for hold in state):
            raise Refusal("Unresolved evaluation declaration", "validator")
    authority_changes = []
    for path in sorted(authored):
        if path.endswith(".md"):
            prior = original.get(path)
            old = parse_authority_front_matter(prior.data, path) if prior else None
            if old != authority.metadata.get(path):
                authority_changes.append(path)
    subjects = set()
    if before:
        previous, _ = read_declarations(before.data, entrypoint)
        if previous:
            subjects.update(previous.get("subjects", []))
    if entrypoint in authored and tag:
        subjects.update(tag.get("subjects", []))
    for record in read_discovery_registry(current).records:
        for item in record.get("evidence", []):
            path = item.get("repository_path")
            if path in authored or (entrypoint in authored and path.startswith(branch + "/")):
                subjects.add(record["analysis_subject_id"])
            if path in authored and record.get("curation_status") == "INCLUDED" and not authority.current_eligible(path):
                errors.append(f"Discovery repair required for {path}")
    if errors:
        raise Refusal(errors[0], "validator")
    patch = graph.git("diff", "--binary", "--full-index", "--no-renames", "--no-ext-diff",
                      "--no-textconv", basis, head, "--", branch + "/", raw=True)
    generated = projection(source, [branch])
    deferred = sorted(p for p in generated if source.entries[p].data != generated[p])
    referenced = set(references(source, set(project.entries), branch))
    referenced.update(references(original, authored & original.entries.keys(), branch))
    identities = graph.git("log", "--format=%H%x09%an%x09%ae%x09%cn%x09%ce", f"{base}..{head}")
    return {
        "check": AUTHOR_CHECK, "tier": "A", "branch": branch, "head": head, "main": base,
        "tree": graph.tree(head), "merge_base": basis, "commits": commits,
        "identities": [{"commit": c, "author": [a, ae], "committer": [k, ke]}
                       for c, a, ae, k, ke in (line.split("\t") for line in identities.splitlines())],
        "authored_sha256": sha256(patch), "delta": delta, "authority_changes": authority_changes,
        "routing_deferred": deferred, "referenced_roots": sorted(referenced),
        "subjects": sorted(subjects), "evaluation": {"tag": tag, "run": state} if entrypoint in authored else None,
    }


def focused_regressions(graph, base: str) -> dict:
    """Run a small local suite against verified controller code, never a member checkout."""
    from train_gate import verify_runtime

    verify_runtime(graph, base)
    tests = Path(__file__).resolve().parent / "tests"
    suite = unittest.TestSuite()
    for name in FOCUSED_TESTS:
        if (tests / name).read_bytes() != graph.git("show", f"{base}:tools/tests/{name}", raw=True):
            raise gate.Halt("Run author regressions from the pinned main checkout")
        loader = unittest.TestLoader()
        part = loader.discover(str(tests), pattern=name)
        if loader.errors or not part.countTestCases():
            raise gate.Halt("Incomplete author regression discovery")
        suite.addTest(part)
    expected = suite.countTestCases()
    prior = os.environ.get("MANGA_ANIME_TEST_TMP")
    try:
        with tempfile.TemporaryDirectory() as temporary:
            os.environ["MANGA_ANIME_TEST_TMP"] = temporary
            result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
    finally:
        if prior is None:
            os.environ.pop("MANGA_ANIME_TEST_TMP", None)
        else:
            os.environ["MANGA_ANIME_TEST_TMP"] = prior
    if result.testsRun != expected or not result.wasSuccessful() or result.skipped:
        raise Refusal("Incomplete or failed author regressions", "validator")
    return {"modules": list(FOCUSED_TESTS), "passed": expected}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--branch", required=True)
    parser.add_argument("--base", required=True, help="Full pinned main SHA")
    parser.add_argument("--head", required=True, help="Full source SHA")
    args = parser.parse_args()
    # Use an isolated local object store. Never update a ref in the author's clone.
    with gate.temporary_graph_directory() as directory:
        graph = gate.Graph(Path(directory))
        base, head = gate.exact_sha(args.base), gate.exact_sha(args.head)
        graph.git("fetch", "--no-tags", str(Path.cwd()), base, head)
        result = author_check(graph, base, head, args.branch)
        result["local_regressions"] = focused_regressions(graph, base)
        print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (gate.Blocked, gate.Halt, DomainError, OSError, ValueError) as exc:
        raise SystemExit(f"FAIL: {exc}") from exc
