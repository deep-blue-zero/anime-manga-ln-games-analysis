#!/usr/bin/env python3
"""Deterministic support for PACTRIH ethical assessment maintenance.

The governing policy is
``governance/policies/PACTRIH_ETHICAL_ASSESSMENT_MAINTENANCE.md``. This module
finds work from exact Git state, binds evidence, keeps the study-local ledgers
append-only, and refuses records that skip a required stage. It never proposes
a score, an eligibility disposition or a materiality judgment: those are
recorded by independent evaluators and only checked here for form, provenance
and sequence. A passing check is not evidence that a judgment is correct.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import io
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Mapping, MutableMapping, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pactrih_scale as scale  # noqa: E402
import pactrih_successors as successors  # noqa: E402
from character_evaluation_hold import evaluation_holds, holds_by_project  # noqa: E402
from character_index_core import (  # noqa: E402
    FULL_COMMIT_RE,
    UNICODE_VERSION,
    AuthorityGraph,
    DomainError,
    GitSnapshot,
    canonical_json_bytes,
    concerns_real_people,
    coverage_projection,
    decode_json,
    decode_jsonl_with_lines,
    is_ancestor_commit,
    read_discovery_registry,
    reviewed_evidence_membership,
    run_git,
    schema_errors,
    subject_scope_projection,
    validate_anchor,
    validate_character_evidence_path,
    validate_nfc_tree,
)
from reconstruction_status import (  # noqa: E402
    DEFAULT_FRONTIER_MIN_MENTIONS,
    _mention_count,
    evidence_roots,
    subject_mention_pattern,
)

STUDY_ROOT = "studies/pactrih-ethical-topology/"
STUDY_BRANCH = "studies/pactrih-ethical-topology"
MAINTENANCE = STUDY_ROOT + "maintenance/"
ELIGIBILITY_PREFIX = MAINTENANCE + "eligibility/"
ASSESSMENT_PREFIX = MAINTENANCE + "assessments/"
BASELINE_PATH = MAINTENANCE + "baseline_profiles.jsonl"
CHECKPOINT_PATH = MAINTENANCE + "checkpoint.json"
ANCHOR_BANK_PATH = MAINTENANCE + "calibration/anchor_bank.json"
EXERCISES_PATH = MAINTENANCE + "calibration/exercises.jsonl"
CSV_PATH = STUDY_ROOT + "data/pactrih_scores.csv"
OVERLAY_PATH = STUDY_ROOT + successors.OVERLAY_PATH
PROTOCOL_PATH = STUDY_ROOT + "methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md"
# Records made under these methods used whole scores. Every later method allows halves.
INTEGER_METHODS = frozenset({"PACTRIH-ASSESSMENT-1.0", "PACTRIH-ASSESSMENT-1.1"})
METHOD_RE = re.compile(r"^Method version: `([A-Za-z0-9][A-Za-z0-9.-]*)`", re.MULTILINE)
RELEASE_MANIFEST_PATH = STUDY_ROOT + "audits/release_manifest.json"
POLICY_PATH = "governance/repository-controls/pactrih-assessment-policy.json"
POLICY_SCHEMA = "anime-manga-ln-games-analysis/pactrih-assessment-policy/v2"
PHASES = frozenset({"PILOT", "ROUTINE"})
SCHEMA_PATHS = {
    "SCREENING": "governance/schemas/pactrih-eligibility.schema.json",
    "BASELINE": "governance/schemas/pactrih-assessment-history.schema.json",
    "ASSESSMENT": "governance/schemas/pactrih-assessment-history.schema.json",
    "EVIDENCE_REVIEW": "governance/schemas/pactrih-assessment-history.schema.json",
    "TRANSITION": "governance/schemas/pactrih-assessment-history.schema.json",
    "CALIBRATION": "governance/schemas/pactrih-calibration.schema.json",
}
RECORD_ID = {
    "SCREENING": "screening_id",
    "BASELINE": "baseline_id",
    "ASSESSMENT": "assessment_id",
    "EVIDENCE_REVIEW": "review_id",
    "TRANSITION": "transition_id",
    "CALIBRATION": "exercise_id",
}
AXES = tuple("PACTRIH")
EVIDENCE_SET_ALGORITHM = "PACTRIH_EVIDENCE_SET_V1"
SCOREABLE = frozenset({"ELIGIBLE", "ELIGIBLE_WITH_LIMITS"})
TRANSITIONS = {
    "CANDIDATE": {"REVIEWED", "REASSESSMENT_REQUIRED", "SUPERSEDED", "WITHDRAWN"},
    "INHERITED": {"REASSESSMENT_REQUIRED", "SUPERSEDED"},
    "REVIEWED": {"REASSESSMENT_REQUIRED", "SUPERSEDED"},
    "REASSESSMENT_REQUIRED": {"SUPERSEDED", "WITHDRAWN"},
    "SUPERSEDED": set(),
    "WITHDRAWN": set(),
}
LIVE_STATES = frozenset({"CANDIDATE", "INHERITED", "REVIEWED", "REASSESSMENT_REQUIRED"})
ROUTING_OUTPUTS = frozenset({
    "governance/MANGA_ANIME_CORPUS_INDEX.md", "series/README.md", "series/registry.json",
    "studies/README.md", "studies/registry.json",
})
# Files under maintenance/ that define what the routine agent is compared with.
OWNER_MAINTENANCE_PATHS = frozenset({MAINTENANCE + "README.md", BASELINE_PATH, ANCHOR_BANK_PATH})
RELEASE_PREFIXES = tuple(STUDY_ROOT + part for part in ("data/", "interactive/", "audits/"))
RELEASE_FILES = frozenset(STUDY_ROOT + part for part in (
    "README.md", "CHANGELOG.md", "scripts/validate_scores.py",
    "scripts/tests/test_validate_scores.py", "scripts/tests/test_build_atlas.py",
))
SUBJECT_RE = re.compile(r"[a-z0-9][a-z0-9-]*:[a-z0-9][a-z0-9-]*@[a-z0-9][a-z0-9-]*")
PROFILE_RE = re.compile(rf"({SUBJECT_RE.pattern})~[a-z0-9][a-z0-9-]*")
# Screening is separated from scoring, so its prose may not carry a vector.
SCORE_TEXT = r"(?:(?:10|[0-9])(?:\.[0-9]+|½)?|\.5|½)"
SCORE_LEAK_RE = re.compile(
    rf"(?<!\w){SCORE_TEXT}\s*/\s*10\b|\b[PACTRIH]\s*(?:=|:|~)\s*{SCORE_TEXT}(?!\w)"
    rf"|\b(?i:scor(?:e|es|ed|ing))\b[^.\n]{{0,24}}(?<!\w){SCORE_TEXT}(?!\w)"
)


def exact_numbers(data: bytes, label: str, *, lines: bool = True) -> bytes:
    """Refuse a decimal that parsing would round, such as 5.4999999999999999999."""

    def parse(token: str) -> float:
        value = float(token)
        check(str(value) == token, f"{label}: write the number {token} in its shortest exact form")
        return value

    for text in data.splitlines() if lines else [data]:
        try:
            json.loads(text, parse_float=parse)
        except (json.JSONDecodeError, UnicodeDecodeError):
            pass   # The strict decoder reports broken JSON.
    return data


def check(condition: bool, message: str) -> None:
    if not condition:
        raise DomainError(message)


# --------------------------------------------------------------------------
# Evidence binding


def evidence_digest(profile_id: str, evidence: Sequence[Mapping[str, Any]]) -> str:
    """Hash the exact evidence identity and bytes one profile was judged on.

    This reuses the repository's restricted RFC 8785 serialization. The
    algorithm name and the profile identity differ from the reconstruction
    registry's, so the two fingerprints can never be mistaken for each other.
    """

    entries = sorted(
        (
            {key: item.get(key) for key in ("anchor", "artifact_sha256", "evidence_id", "repository_path")}
            for item in evidence
        ),
        key=lambda item: item["evidence_id"].encode("ascii"),
    )
    return hashlib.sha256(canonical_json_bytes({
        "canonicalization": EVIDENCE_SET_ALGORITHM,
        "evidence": entries,
        "hash_algorithm": "SHA-256",
        "profile_id": profile_id,
        "unicode_version": UNICODE_VERSION,
    })).hexdigest()


def anchored_section(data: bytes, anchor: str | None) -> bytes | None:
    """Bytes of the Markdown section a GitHub-style heading anchor names."""

    if anchor is None:
        return data
    seen: Counter[str] = Counter()
    lines = data.decode("utf-8", "replace").split("\n")
    start = level = None
    fenced = False
    for number, line in enumerate(lines):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
        heading = None if fenced else re.match(r"(#{1,6})\s+(.*?)\s*#*$", line)
        if heading is None:
            continue
        if start is not None and len(heading[1]) <= level:
            return "\n".join(lines[start:number]).encode("utf-8")
        text = re.sub(r"[^\w\- ]", "", heading[2].casefold()).replace(" ", "-")
        slug = text if not seen[text] else f"{text}-{seen[text]}"
        seen[text] += 1
        if start is None and slug == anchor:
            start, level = number, len(heading[1])
    return None if start is None else "\n".join(lines[start:]).encode("utf-8")


def bind_evidence(snapshot: GitSnapshot, items: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    bound = []
    for item in items:
        path, anchor = item["repository_path"], item.get("anchor")
        check_evidence_path(path)
        entry = {
            "evidence_id": item["evidence_id"], "repository_path": path, "anchor": anchor,
            "artifact_sha256": snapshot.artifact_sha256(path), "role": item["role"],
        }
        if anchor is not None:
            validate_anchor(anchor)
            check(anchored_section(snapshot.entries[path].data, anchor) is not None,
                  f"anchor #{anchor} does not resolve in {path}")
        bound.append(entry)
    return bound


def check_evidence_path(path: str) -> None:
    validate_character_evidence_path(path)
    check(not path.startswith(STUDY_ROOT),
          f"{path}: a PACTRIH output is never evidence about a character")


def evidence_changes(
    evidence: Sequence[Mapping[str, Any]],
    basis: GitSnapshot,
    current: GitSnapshot,
    basis_authority: AuthorityGraph | None = None,
    authority: AuthorityGraph | None = None,
) -> list[dict[str, Any]]:
    """Describe how bound evidence differs at ``current``; never judge whether it matters."""

    changes = []
    for item in evidence:
        path, anchor = item["repository_path"], item.get("anchor")
        entry = current.get(path)
        if entry is None or not entry.qualifies_as_evidence:
            changes.append({"evidence_id": item["evidence_id"], "repository_path": path, "change": "MISSING"})
            continue
        if hashlib.sha256(entry.data).hexdigest() != item["artifact_sha256"]:
            change = "BYTES_CHANGED"
            before = basis.get(path)
            if anchor is not None and before is not None:
                old, new = anchored_section(before.data, anchor), anchored_section(entry.data, anchor)
                change = ("ANCHOR_MISSING" if new is None else
                          "CITED_SECTION_UNCHANGED" if old == new else "CITED_SECTION_CHANGED")
            changes.append({"evidence_id": item["evidence_id"], "repository_path": path, "change": change})
        if authority is not None and basis_authority is not None:
            before_class, after_class = basis_authority.classification(path), authority.classification(path)
            if before_class != after_class:
                changes.append({"evidence_id": item["evidence_id"], "repository_path": path,
                                "change": "AUTHORITY_CHANGED", "from": before_class, "to": after_class})
    return changes


# --------------------------------------------------------------------------
# Ledgers


def partition_path(record: Mapping[str, Any]) -> str:
    kind = record["record_type"]
    if kind == "BASELINE":
        return BASELINE_PATH
    if kind == "CALIBRATION":
        return EXERCISES_PATH
    namespace, subject = record["analysis_subject_id"].split(":", 1)
    prefix = ELIGIBILITY_PREFIX if kind == "SCREENING" else ASSESSMENT_PREFIX
    return f"{prefix}{namespace}/{subject}.jsonl"


def is_ledger(path: str) -> bool:
    return path in {BASELINE_PATH, EXERCISES_PATH} or (
        path.startswith((ELIGIBILITY_PREFIX, ASSESSMENT_PREFIX)) and path.endswith(".jsonl"))


@dataclass
class Ledgers:
    """Every maintenance record, in append order, with its location."""

    rows: list[tuple[str, int, dict[str, Any]]] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    def of(self, kind: str) -> list[dict[str, Any]]:
        return [record for _path, _line, record in self.rows if record.get("record_type") == kind]

    def by_id(self) -> dict[str, dict[str, Any]]:
        return {record[RECORD_ID[record["record_type"]]]: record for _p, _l, record in self.rows}

    def targets(self) -> dict[str, dict[str, Any]]:
        return {record[RECORD_ID[kind]]: record for kind in ("BASELINE", "ASSESSMENT") for record in self.of(kind)}

    def states(self) -> dict[str, str]:
        """Recorded lifecycle state of every baseline profile and assessment."""

        states = {key: initial_state(record) for key, record in self.targets().items()}
        for record in self.of("TRANSITION"):
            if record["target_id"] in states:
                states[record["target_id"]] = record["to"]
        return states

    def current_screenings(self) -> dict[str, dict[str, Any]]:
        """The latest screening per profile; superseded screenings stay in history."""

        replaced = {record.get("supersedes_screening_id") for record in self.of("SCREENING")}
        return {record["profile_id"]: record for record in self.of("SCREENING")
                if record["screening_id"] not in replaced}

    def effective_evidence(self, target_id: str) -> tuple[str | None, list[dict[str, Any]]]:
        """The basis and evidence a target was last judged against."""

        target = self.targets()[target_id]
        basis, evidence = target.get("basis_commit"), target.get("evidence", [])
        for record in self.of("EVIDENCE_REVIEW"):
            if record["target_id"] == target_id and record["conclusion"] != "REASSESSMENT_REQUIRED":
                basis, evidence = record["basis_commit"], record["evidence"]
        return basis, evidence


def initial_state(record: Mapping[str, Any]) -> str:
    if record["record_type"] == "ASSESSMENT":
        return "CANDIDATE"
    return "INHERITED" if record["provenance_release"] == "v12" else "REVIEWED"


def read_ledgers(entries: Mapping[str, bytes]) -> Ledgers:
    ledgers = Ledgers()
    for path in sorted(path for path in entries if is_ledger(path)):
        try:
            rows = decode_jsonl_with_lines(exact_numbers(entries[path], path), path)
        except DomainError as exc:
            ledgers.errors.append(str(exc))
            continue
        if not rows and path != EXERCISES_PATH:
            ledgers.errors.append(f"{path}: an empty ledger partition is not allowed")
        ledgers.rows.extend((path, line, record) for line, record in rows)
    return ledgers


def snapshot_bytes(snapshot: GitSnapshot) -> dict[str, bytes]:
    return {path: entry.data for path, entry in snapshot.entries.items() if path.startswith(MAINTENANCE)}


def worktree_bytes(root: Path) -> dict[str, bytes]:
    base = root / MAINTENANCE
    return {path.relative_to(root).as_posix(): path.read_bytes()
            for path in sorted(base.rglob("*")) if path.is_file()} if base.is_dir() else {}


def load_policy(data: bytes | None) -> dict[str, Any]:
    check(data is not None, f"missing owner control: {POLICY_PATH}")
    policy = decode_json(data, POLICY_PATH)
    check(isinstance(policy, dict) and set(policy) == {
        "schema", "operating_phase", "pilot_acceptance_record", "workload",
    }, f"{POLICY_PATH}: unexpected fields")
    check(policy["schema"] == POLICY_SCHEMA, f"{POLICY_PATH}: unexpected schema")
    check(policy["operating_phase"] in PHASES, f"{POLICY_PATH}: unknown operating_phase")
    record = policy["pilot_acceptance_record"]
    if policy["operating_phase"] == "PILOT":
        check(record is None, f"{POLICY_PATH}: PILOT must not name an acceptance record")
    else:
        check(isinstance(record, str) and record.startswith("governance/reports/"),
              f"{POLICY_PATH}: ROUTINE requires pilot_acceptance_record under governance/reports/")
    workload = policy["workload"]
    expected = {"new_screenings_per_run", "new_assessments_per_run", "new_assessments_per_pr",
                "calibration_interval_days"}
    check(isinstance(workload, dict) and set(workload) == expected
          and all(type(value) is int and 0 <= value <= 60 for value in workload.values()),
          f"{POLICY_PATH}: workload must hold small nonnegative integers for {sorted(expected)}")
    check(workload["new_assessments_per_pr"] >= workload["new_assessments_per_run"],
          f"{POLICY_PATH}: new_assessments_per_pr must be at least new_assessments_per_run")
    return policy


def load_schemas(read: Mapping[str, bytes] | Any) -> dict[str, dict[str, Any]]:
    """One self-contained schema per record type, selected from the shared definitions."""

    result = {}
    for kind, path in SCHEMA_PATHS.items():
        data = read(path)
        check(data is not None, f"missing schema: {path}")
        document = decode_json(data, path)
        check(kind in document.get("$defs", {}), f"{path}: no definition for {kind}")
        result[kind] = {"$schema": document["$schema"], "$ref": f"#/$defs/{kind}", "$defs": document["$defs"]}
    return result


def load_scores(data: bytes) -> dict[str, dict[str, str]]:
    rows = list(csv.DictReader(io.StringIO(data.decode("utf-8", "strict"), newline=""), strict=True))
    scores = {row["Character"]: row for row in rows}
    check(len(rows) == len(scores), f"{CSV_PATH}: duplicate Character")
    return scores


def effective_scores(scores: Mapping[str, dict[str, str]], overlay: list[dict[str, Any]],
                     ledgers: Ledgers) -> dict[str, dict[str, str]]:
    """Resolve one published row per name, retaining the CSV's order."""

    rows = successors.effective_rows(list(scores.values()), overlay, [record for _, _, record in ledgers.rows])
    return {row["Character"]: row for row in rows}


def vector_of(row: Mapping[str, str]) -> dict[str, int | float]:
    return {axis: scale.parse_score(row[axis]) for axis in AXES}


def declared_method(data: bytes | None) -> str:
    """The method version in force. The owner-merged protocol is its only source."""

    found = METHOD_RE.findall(data.decode("utf-8")) if data is not None else []
    check(len(found) == 1, f"{PROTOCOL_PATH}: must declare exactly one method version")
    return found[0]


# --------------------------------------------------------------------------
# Record rules that a JSON Schema cannot state


def prose(value: Any) -> Iterable[str]:
    if isinstance(value, str):
        yield value
    elif isinstance(value, Mapping):
        for child in value.values():
            yield from prose(child)
    elif isinstance(value, list):
        for child in value:
            yield from prose(child)


def _citation_errors(label: str, axes: Mapping[str, Any], evidence: Sequence[Mapping[str, Any]],
                     required: Iterable[str]) -> list[str]:
    roles = {item["evidence_id"]: item["role"] for item in evidence}
    errors = []
    for axis, finding in axes.items():
        cited = [item["evidence_id"] for side in ("supporting", "contrary") for item in finding[side]]
        errors.extend(f"{label}.{axis}: cites unbound evidence {ref}" for ref in cited if ref not in roles)
        if axis in required and not any(roles.get(item["evidence_id"], "ROUTING") != "ROUTING"
                                        for item in finding["supporting"]):
            errors.append(f"{label}.{axis}: needs supporting analysis beyond a routing record")
    return errors


def _evidence_errors(label: str, record: Mapping[str, Any]) -> list[str]:
    errors = []
    evidence = record["evidence"]
    ids = [item["evidence_id"] for item in evidence]
    if len(ids) != len(set(ids)):
        errors.append(f"{label}: duplicate evidence_id")
    for item in evidence:
        try:
            check_evidence_path(item["repository_path"])
        except DomainError as exc:
            errors.append(f"{label}: {exc}")
    if evidence and record["evidence_set_sha256"] != evidence_digest(record["profile_id"], evidence):
        errors.append(f"{label}: evidence_set_sha256 does not match its evidence")
    return errors


def screening_errors(record: Mapping[str, Any]) -> list[str]:
    label = record["screening_id"]
    errors = _evidence_errors(label, record)
    sufficiency = {axis: record["axes"][axis]["sufficiency"] for axis in AXES}
    findings = {gate: record["gates"][gate]["finding"] for gate in ("E1", "E2", "E3", "E4", "E5")}
    disposition = record["disposition"]
    insufficient = [axis for axis in AXES if sufficiency[axis] == "INSUFFICIENT"]
    if disposition in SCOREABLE:
        if insufficient:
            errors.append(f"{label}: {disposition} with unsupported axes {''.join(insufficient)}")
        if "FAIL" in findings.values():
            errors.append(f"{label}: {disposition} with a failed gate")
        if record["deferral"] is not None:
            errors.append(f"{label}: an eligible screening carries no deferral")
        limited = "SUFFICIENT_WITH_LIMITS" in sufficiency.values() or "PASS_WITH_LIMITS" in findings.values()
        if disposition == "ELIGIBLE" and limited:
            errors.append(f"{label}: limited support requires ELIGIBLE_WITH_LIMITS")
        if disposition == "ELIGIBLE_WITH_LIMITS" and not record["limits"]:
            errors.append(f"{label}: ELIGIBLE_WITH_LIMITS must state its limits")
    else:
        if record["deferral"] is None:
            errors.append(f"{label}: {disposition} must state a deferral reason and reassessment trigger")
        if disposition == "PARTIALLY_SUPPORTED" and not 0 < len(insufficient) < len(AXES):
            errors.append(f"{label}: PARTIALLY_SUPPORTED needs both supported and unsupported axes")
        if disposition == "BLOCKED_AUTHORITY" and findings["E2"] != "FAIL":
            errors.append(f"{label}: BLOCKED_AUTHORITY requires a failed E2 gate")
        if disposition == "DEFERRED_EVIDENCE" and not insufficient and "FAIL" not in findings.values():
            errors.append(f"{label}: DEFERRED_EVIDENCE names no failed gate or unsupported axis")
    supported = [axis for axis in AXES if sufficiency[axis] != "INSUFFICIENT"]
    errors.extend(_citation_errors(label, record["axes"], record["evidence"], supported))
    contexts = [record["execution"][role]["context_id"] for role in ("screener", "reviewer")]
    if contexts[0] == contexts[1]:
        errors.append(f"{label}: the eligibility reviewer is not an independent context")
    if record["review"]["adopted_disposition"] != disposition:
        errors.append(f"{label}: disposition differs from the reconciled review")
    if any(SCORE_LEAK_RE.search(text) for key in ("gates", "axes", "limits", "competing_interpretations", "review")
           for text in prose(record[key])):
        errors.append(f"{label}: screening must not propose or mention a numerical score")
    return errors


def resolution_errors(label: str, record: Mapping[str, Any],
                      findings: Iterable[tuple[str, Mapping[str, Any]]],
                      others: Iterable[tuple[str, Any]] = ()) -> list[str]:
    """Check each score's spelling, its method's resolution and the case for a half point.

    ``findings`` hold a score with its reasons; ``others`` are bare scores. Whether
    the stated case is convincing is for the evaluators and the owner to judge.
    """

    findings = list(findings)
    integer_only = record["methodology_version"] in INTEGER_METHODS
    errors = []
    for where, value in [*((where, item["score"]) for where, item in findings), *others]:
        if not scale.is_score(value):
            errors.append(f"{label}.{where}: {value!r} is not a score from {scale.DOMAIN}, written as 5 or 5.5")
        elif scale.is_half(value) and integer_only:
            errors.append(f"{label}.{where}: {record['methodology_version']} allows whole scores only")
    for where, item in findings:
        if scale.is_half(item["score"]) != ("intermediate_basis" in item):
            errors.append(f"{label}.{where}: a half-point score needs an intermediate_basis, and a whole score has none")
    return errors


def disagreement_errors(label: str, record: Mapping[str, Any]) -> list[str]:
    """Require the kind of each scoring disagreement, and refuse an unexplained midpoint."""

    if record["methodology_version"] in INTEGER_METHODS:
        return []
    first, second = record["independent"]["principal"], record["independent"]["critic"]
    kinds = record["reconciliation"].get("disagreements", {})
    differing = {axis for axis in AXES if first[axis]["score"] != second[axis]["score"]}
    errors = []
    if set(kinds) != differing:
        errors.append(f"{label}: disagreements must classify every axis where the independent scores differ, and no "
                      f"other; expected {sorted(differing)}, found {sorted(kinds)}")
    for axis in sorted(differing & set(kinds)):
        low, high = sorted((first[axis]["score"], second[axis]["score"]))
        adopted = record["axes"][axis]["score"]
        if "RESOLUTION_LIMIT" in kinds[axis] and (
                len(kinds[axis]) > 1 or high - low > 1 or not low <= adopted <= high):
            errors.append(f"{label}.{axis}: RESOLUTION_LIMIT stands alone, covers positions at most one point apart "
                          "and leaves the score between them")
        if (low < adopted < high and (scale.is_half(adopted) or high - low <= 1)
                and not {"CALIBRATION", "RESOLUTION_LIMIT"} & set(kinds[axis])):
            errors.append(f"{label}.{axis}: a score chosen between two positions cannot settle a disagreement about "
                          "evidence or meaning; resolve it, or name the calibration question that remains")
    return errors


def assessment_errors(record: Mapping[str, Any], screening: Mapping[str, Any] | None,
                      profile_contexts: set[str]) -> list[str]:
    label = record["assessment_id"]
    errors = _evidence_errors(label, record)
    errors.extend(_citation_errors(label, record["axes"], record["evidence"], AXES))
    if screening is None:
        errors.append(f"{label}: no recorded screening {record['screening_id']}")
    else:
        if screening["disposition"] not in SCOREABLE:
            errors.append(f"{label}: screening {screening['screening_id']} is {screening['disposition']}; "
                          "an ineligible profile must not be scored")
        if screening["profile_id"] != record["profile_id"]:
            errors.append(f"{label}: profile differs from its screening")
        if screening["methodology_version"] != record["methodology_version"]:
            errors.append(f"{label}: method differs from its screening")
        screened = {(item["repository_path"], item["artifact_sha256"]) for item in screening["evidence"]}
        extra = [item["repository_path"] for item in record["evidence"]
                 if (item["repository_path"], item["artifact_sha256"]) not in screened]
        if extra:
            errors.append(f"{label}: evidence was not screened at these bytes: {sorted(extra)}")
    independent = record["independent"]
    errors.extend(resolution_errors(
        label, record,
        [*((axis, record["axes"][axis]) for axis in AXES),
         *((f"{role}.{axis}", independent[role][axis]) for role in ("principal", "critic") for axis in AXES)],
        [*((f"{axis}.alternative", record["axes"][axis]["alternative"]["score"]) for axis in AXES),
         *((f"reopenings[{number}].prior.{axis}", value) for number, item in enumerate(record.get("reopenings", []), 1)
           for axis, value in item["prior"].items())]))
    errors.extend(disagreement_errors(label, record))
    execution = record["execution"]
    roles = {role: execution[role]["context_id"] for role in ("principal", "critic", "integrator")}
    if len(set(roles.values())) != 3:
        errors.append(f"{label}: principal, critic and integrator must be separate contexts")
    if screening is not None:
        used = {screening["execution"][role]["context_id"] for role in ("screener", "reviewer")}
        if used & {roles["principal"], roles["critic"]}:
            errors.append(f"{label}: a screening context must not also score the profile")
    profile_contexts.update(roles.values())
    errors.extend(reopening_errors(record, label, profile_contexts))
    families = {execution[role]["model_family"] for role in ("principal", "critic")}
    if len(families) == 1 and execution["independence_class"] != "SAME_MODEL_FAMILY":
        errors.append(f"{label}: one model family must be reported as SAME_MODEL_FAMILY")
    first, second = record["independent"]["principal"], record["independent"]["critic"]
    resolutions = record["reconciliation"]["axes"]
    for axis in AXES:
        one, two, adopted = first[axis]["score"], second[axis]["score"], record["axes"][axis]["score"]
        if one == two == adopted:
            continue
        if axis not in resolutions:
            errors.append(f"{label}.{axis}: independent or adopted scores differ without a recorded resolution")
        if abs(one - two) >= 3 and record["axes"][axis]["confidence"] == "HIGH":
            errors.append(f"{label}.{axis}: a gap of {abs(one - two)} cannot carry HIGH confidence")
    errors.extend(f"{label}.{axis}: the alternative repeats the adopted score" for axis in AXES
                  if record["axes"][axis]["alternative"]["score"] == record["axes"][axis]["score"])
    return errors


def reopening_errors(record: Mapping[str, Any], label: str, profile_contexts: set[str]) -> list[str]:
    """Check axes re-decided after a review comment on the unmerged PR.

    Each reopening needs its own adjudicator context, a prior value for every
    reopened axis and a written resolution. Whether the adjudicator saw only what
    the policy allows cannot be checked here; the record states it.
    """

    errors: list[str] = []
    for number, item in enumerate(record.get("reopenings", []), 1):
        where = f"{label}.reopenings[{number}]"
        adjudicator = item["adjudicator"]["context_id"]
        if adjudicator in profile_contexts:
            errors.append(f"{where}: the adjudicator must be a context that has not screened, scored, "
                          "integrated or adjudicated this profile")
        profile_contexts.add(adjudicator)
        if set(item["prior"]) != set(item["axes"]):
            errors.append(f"{where}: prior must give the earlier adopted score of each reopened axis, and no other")
        for axis in item["axes"]:
            if axis not in record["reconciliation"]["axes"]:
                errors.append(f"{where}.{axis}: a reopened axis needs a recorded resolution")
    return errors


def reopening_outcomes(ledgers: Ledgers) -> dict[str, int]:
    """Count reopened axes by the direction of the change.

    Reopenings that only ever move one way are a reason to look at how reviews are
    handled. They are not evidence that any score is wrong.
    """

    count = Counter({"axes_reopened": 0, "raised": 0, "lowered": 0, "unchanged": 0})
    for _path, _line, record in ledgers.rows:
        if record["record_type"] != "ASSESSMENT":
            continue
        # The next reopening of the same axis records this decision as its prior.
        after = {axis: finding["score"] for axis, finding in record["axes"].items()}
        for item in reversed(record.get("reopenings", [])):
            for axis, before in item["prior"].items():
                result = after[axis]
                count["axes_reopened"] += 1
                count["raised" if result > before else "lowered" if result < before else "unchanged"] += 1
                after[axis] = before
    return dict(count)


def sequence_errors(ledgers: Ledgers, policy: Mapping[str, Any]) -> list[str]:
    """Check identity, supersession and lifecycle order across all ledgers."""

    errors: list[str] = []
    seen: set[str] = set()
    states: dict[str, str] = {}
    records: dict[str, dict[str, Any]] = {}
    order = {"BASELINE": 0, "SCREENING": 1, "CALIBRATION": 2}
    # Assessment partitions are read in append order after the records they cite.
    rows = sorted(ledgers.rows, key=lambda row: order.get(row[2]["record_type"], 3))
    screened: dict[str, str] = {}
    # Supersession retires a decision, but its participants still worked on this profile.
    profile_contexts: dict[str, set[str]] = defaultdict(set)
    used_screenings: set[str] = set()
    flagged_on: dict[str, str] = {}
    names: dict[str, str] = {}
    for path, line, record in rows:
        kind = record["record_type"]
        label = record[RECORD_ID[kind]]
        if label in seen:
            errors.append(f"{path}:{line}: duplicate record id {label}")
            continue
        seen.add(label)
        if partition_path(record) != path:
            errors.append(f"{path}:{line}: {label} belongs in {partition_path(record)}")
        profile = record.get("profile_id")
        if profile is not None and PROFILE_RE.fullmatch(profile)[1] != record["analysis_subject_id"]:
            errors.append(f"{label}: profile_id is not a profile of {record['analysis_subject_id']}")
        if kind == "SCREENING":
            previous = record["supersedes_screening_id"]
            if screened.get(profile) != previous:
                errors.append(f"{label}: must supersede the current screening of {profile} "
                              f"({screened.get(profile)}), not {previous}")
            siblings = {key for key, item in records.items()
                        if item.get("analysis_subject_id") == record["analysis_subject_id"]
                        and item.get("profile_id") != profile
                        and (item["record_type"] == "BASELINE" or item["record_type"] == "SCREENING"
                             and screened.get(item["profile_id"]) == key)}
            named = {item["record_id"] for item in record["distinct_from"]}
            if siblings != named:
                errors.append(f"{label}: distinct_from must explain every existing profile of this subject; "
                              f"missing {sorted(siblings - named)}, unknown {sorted(named - siblings)}")
            screened[profile] = label
            profile_contexts[profile].update(record["execution"][role]["context_id"] for role in ("screener", "reviewer"))
            errors.extend(screening_errors(record))
        elif kind == "ASSESSMENT":
            screening = records.get(record["screening_id"])
            errors.extend(assessment_errors(record, screening, profile_contexts[profile]))
            live = [key for key, value in states.items() if value in LIVE_STATES and key in records
                    and records[key].get("profile_id") == profile and key != record["supersedes"]]
            if live:
                errors.append(f"{label}: duplicate assessment of {profile}; live: {live}")
            target = record["supersedes"]
            if (target is None) != (record["relation"] == "INITIAL"):
                errors.append(f"{label}: INITIAL requires no predecessor and a correction requires one")
            if target is not None and states.get(target) != "REASSESSMENT_REQUIRED":
                errors.append(f"{label}: supersedes {target}, which is {states.get(target)} "
                              "rather than REASSESSMENT_REQUIRED")
            elif target is not None:
                for key in ("analysis_subject_id", "profile_id", "csv_character"):
                    if record[key] != records[target][key]:
                        errors.append(f"{label}: {key} differs from predecessor {target}")
                if screening and (record["screening_id"] in used_screenings
                                  or not flagged_on[target] <= screening["assessed_on"] <= record["assessed_on"]):
                    errors.append(f"{label}: requires a fresh screening after {target} was flagged for reassessment")
            used_screenings.add(record["screening_id"])
            owner = names.get(record["csv_character"])
            if owner is not None and owner != target and states.get(owner) in LIVE_STATES:
                errors.append(f"{label}: {record['csv_character']!r} already names {owner}")
            names[record["csv_character"]] = label
            states[label] = "CANDIDATE"
        elif kind == "BASELINE":
            states[label] = initial_state(record)
            names[record["csv_character"]] = label
            if record["evidence"]:
                errors.extend(_evidence_errors(label, record))
        elif kind == "EVIDENCE_REVIEW":
            errors.extend(_evidence_errors(label, record))
            if states.get(record["target_id"]) not in LIVE_STATES:
                errors.append(f"{label}: target {record['target_id']} is not a live profile")
            elif records[record["target_id"]].get("profile_id") not in {None, profile}:
                errors.append(f"{label}: reviews a different profile than {record['target_id']}")
            contexts = record["execution"]
            if contexts["reviewer"]["context_id"] == contexts["critic"]["context_id"]:
                errors.append(f"{label}: the evidence review has no independent critic")
        elif kind == "TRANSITION":
            target, before, after = record["target_id"], record["from"], record["to"]
            if target in records and records[target]["analysis_subject_id"] != record["analysis_subject_id"]:
                errors.append(f"{label}: transition belongs to a different subject than {target}")
            if states.get(target) != before:
                errors.append(f"{label}: {target} is {states.get(target)}, not {before}")
            elif after not in TRANSITIONS[before]:
                errors.append(f"{label}: {before} -> {after} is not a lifecycle transition")
            else:
                states[target] = after
                if after == "REASSESSMENT_REQUIRED":
                    flagged_on[target] = record["recorded_on"]
            cited = [records.get(ref) for ref in record["cites"]]
            if None in cited:
                errors.append(f"{label}: cites an unrecorded or later record")
                cited = [item for item in cited if item is not None]
            if after == "REVIEWED":
                # The owner's merge is the acceptance. The merge gate refuses every
                # path that can carry a score, so no agent can supply it.
                if policy["operating_phase"] != "ROUTINE":
                    errors.append(f"{label}: REVIEWED requires the ROUTINE phase in {POLICY_PATH}")
                if record["decision_record"] != POLICY_PATH:
                    errors.append(f"{label}: REVIEWED must cite {POLICY_PATH} as its decision record")
            if after == "REASSESSMENT_REQUIRED" and not any(
                item["record_type"] == "EVIDENCE_REVIEW" and item["conclusion"] == "REASSESSMENT_REQUIRED"
                and item["target_id"] == target for item in cited
            ):
                errors.append(f"{label}: REASSESSMENT_REQUIRED must cite the review that found the change material")
            if after == "SUPERSEDED" and not any(
                item["record_type"] == "ASSESSMENT" and item["supersedes"] == target
                and states.get(item["assessment_id"]) == "REVIEWED" for item in cited
            ):
                errors.append(f"{label}: SUPERSEDED must cite a REVIEWED successor; "
                              "a candidate never retires accepted authority")
        elif kind == "CALIBRATION":
            errors.extend(_evidence_errors(label, record))
            contexts = [item["execution"]["context_id"] for item in record["evaluators"]]
            if len(contexts) != len(set(contexts)):
                errors.append(f"{label}: blind evaluators must be separate contexts")
            errors.extend(resolution_errors(label, record, (
                (f"evaluators[{number}].{axis}", item["axes"][axis])
                for number, item in enumerate(record["evaluators"], 1) for axis in AXES)))
        records[label] = record
    return errors


def admission_errors(ledgers: Ledgers, scores: Mapping[str, Mapping[str, str]]) -> list[str]:
    """Every canonical row must be a recorded baseline or a REVIEWED assessment."""

    errors = []
    states = ledgers.states()
    allowed: dict[str, dict[str, int | float] | None] = {}
    for record in ledgers.of("BASELINE"):
        if record["csv_character"] not in scores and states[record["baseline_id"]] != "SUPERSEDED":
            errors.append(f"{record['baseline_id']}: canonical row {record['csv_character']!r} is missing")
        if states[record["baseline_id"]] != "SUPERSEDED":
            allowed[record["csv_character"]] = None
    for record in ledgers.of("ASSESSMENT"):
        if states[record["assessment_id"]] in {"REVIEWED", "REASSESSMENT_REQUIRED"} and any(
            item["target_id"] == record["assessment_id"] and item["to"] == "REVIEWED"
            for item in ledgers.of("TRANSITION")
        ):
            allowed[record["csv_character"]] = {axis: record["axes"][axis]["score"] for axis in AXES}
    for name, row in scores.items():
        if name not in allowed:
            errors.append(f"{CSV_PATH}: {name!r} has no baseline record or REVIEWED assessment")
        elif allowed[name] is not None and vector_of(row) != allowed[name]:
            errors.append(f"{CSV_PATH}: {name!r} differs from its REVIEWED assessment")
    errors.extend(f"{name!r} is REVIEWED but absent from the canonical dataset"
                  for name, vector in allowed.items() if vector is not None and name not in scores)
    return errors


def anchor_bank_errors(data: bytes | None, scores: Mapping[str, Mapping[str, str]],
                       ledgers: Ledgers) -> list[str]:
    if data is None:
        return [f"missing calibration bank: {ANCHOR_BANK_PATH}"]
    bank = decode_json(data, ANCHOR_BANK_PATH)
    errors = []
    baselines = {record["csv_character"]: record for record in ledgers.of("BASELINE")}
    for item in bank["anchors"]:
        name = item["csv_character"]
        if name not in scores:
            errors.append(f"{ANCHOR_BANK_PATH}: {name!r} is not a canonical row")
            continue
        vector = vector_of(scores[name])
        for axis, rule in item["pattern"].items():
            relation, bound = rule[:2], scale.parse_score(rule[2:])
            if not (vector[axis] >= bound if relation == ">=" else vector[axis] <= bound):
                errors.append(f"{ANCHOR_BANK_PATH}: {name!r} no longer shows {axis}{rule}")
        if item["blind_ready"] and not baselines.get(name, {}).get("evidence"):
            errors.append(f"{ANCHOR_BANK_PATH}: {name!r} has no bound evidence for a blind exercise")
    return errors


def delta_errors(changed: Iterable[str], mode: str) -> list[str]:
    """Confine the recurring agent's authored delta to its authorized outputs."""

    errors = []
    for path in sorted(changed):
        routine = path in ROUTING_OUTPUTS or (
            path.startswith(MAINTENANCE) and path not in OWNER_MAINTENANCE_PATHS)
        release = path.startswith(RELEASE_PREFIXES) or path in RELEASE_FILES
        if not routine and not (mode == "release" and release):
            errors.append(f"unauthorized path for a {mode} delta: {path}")
    return errors


# --------------------------------------------------------------------------
# Repository audit entry point


def published_overlay(snapshot: GitSnapshot, previous: GitSnapshot | None,
                      added: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Check the release receipt and the immutable prefix of published corrections."""

    def manifest(tree: GitSnapshot) -> dict[str, Any]:
        entry = tree.get(RELEASE_MANIFEST_PATH)
        check(entry is not None, f"missing canonical release: {RELEASE_MANIFEST_PATH}")
        document = decode_json(entry.data, RELEASE_MANIFEST_PATH)
        check(isinstance(document, dict) and isinstance(document.get("artifacts"), dict)
              and re.fullmatch(r"v[1-9][0-9]*", str(document.get("dataset_version"))) is not None,
              f"invalid release manifest: {RELEASE_MANIFEST_PATH}")
        return document

    entry = snapshot.get(OVERLAY_PATH)
    check(entry is not None, f"missing successor history: {OVERLAY_PATH}")
    overlay = successors.decode(entry.data)
    receipt = manifest(snapshot)
    fingerprint = {"bytes": len(entry.data), "sha256": hashlib.sha256(entry.data).hexdigest()}
    check(receipt["artifacts"].get(successors.OVERLAY_PATH) == fingerprint,
          f"{RELEASE_MANIFEST_PATH}: fingerprint mismatch for {OVERLAY_PATH}")
    if previous is None:
        return overlay
    # The governance change introducing the file has no earlier overlay.
    prior = previous.get(OVERLAY_PATH)
    old = successors.decode(prior.data) if prior else []
    check(overlay[:len(old)] == old, f"{OVERLAY_PATH}: published successors are append-only")
    new = overlay[len(old):]
    if new:
        check(int(receipt["dataset_version"][1:]) > int(manifest(previous)["dataset_version"][1:]),
              f"{OVERLAY_PATH}: publishing a successor requires a new dataset version")
        transitions = {(record["target_id"], record["to"]) for record in added
                       if record["record_type"] == "TRANSITION"}
        for item in new:
            check((item["assessment_id"], "REVIEWED") in transitions
                  and (item["predecessor_id"], "SUPERSEDED") in transitions,
                  f"{item['assessment_id']}: publish both lifecycle transitions with the successor")
    return overlay


def validate_pactrih_domain(
    root: Path,
    snapshot: GitSnapshot,
    *,
    base: str | None,
    changed: set[str] | None = None,
) -> list[str]:
    """Validate the maintenance ledgers of one snapshot against published history."""

    entries = snapshot_bytes(snapshot)
    policy_entry = snapshot.get(POLICY_PATH)
    try:
        policy = load_policy(policy_entry.data) if policy_entry else None
    except DomainError as exc:
        return [str(exc)]
    if policy and policy["operating_phase"] == "ROUTINE" and snapshot.get(policy["pilot_acceptance_record"]) is None:
        return [f"{POLICY_PATH}: pilot acceptance record is absent: {policy['pilot_acceptance_record']}"]
    previous = None
    published: dict[str, bytes] = {}
    if base is not None:
        try:
            previous = GitSnapshot.from_commit(root, base, paths=(CSV_PATH, OVERLAY_PATH, RELEASE_MANIFEST_PATH),
                                               prefixes=(MAINTENANCE,))
            published = snapshot_bytes(previous)
        except DomainError as exc:
            return [f"unable to read published PACTRIH history at {base}: {exc}"]
    errors = [
        f"{path}: published history changed; ledgers are append-only"
        for path, data in published.items() if is_ledger(path) and not entries.get(path, b"").startswith(data)
    ]
    if not entries:
        return errors
    if policy is None:
        return errors + [f"PACTRIH maintenance records require {POLICY_PATH}"]
    unexpected = [path for path in entries if path.startswith((ELIGIBILITY_PREFIX, ASSESSMENT_PREFIX))
                  and not is_ledger(path)]
    errors.extend(f"unexpected file among the ledgers: {path}" for path in unexpected)
    ledgers = read_ledgers(entries)
    errors.extend(ledgers.errors)
    if ledgers.errors:
        return errors
    try:
        schemas = load_schemas(lambda path: entry.data if (entry := snapshot.get(path)) else None)
    except DomainError as exc:
        return errors + [str(exc)]
    failures = []
    for path, line, record in ledgers.rows:
        kind = record.get("record_type")
        if kind not in schemas:
            failures.append(f"{path}:{line}: unknown record_type {kind!r}")
            continue
        try:
            validate_nfc_tree(record, f"{path}:{line}")
        except DomainError as exc:
            failures.append(str(exc))
        failures.extend(schema_errors(record, schemas[kind], path, line_number=line))
    if failures:
        return errors + failures
    errors.extend(sequence_errors(ledgers, policy))
    old_counts = {path: len(decode_jsonl_with_lines(data, path)) for path, data in published.items() if is_ledger(path)}
    added = [record for path, _line, record in _new_rows(ledgers, old_counts)]
    new_assessments = sum(record["record_type"] == "ASSESSMENT" for record in added)
    if base is not None and new_assessments > policy["workload"]["new_assessments_per_pr"]:
        errors.append(f"{new_assessments} new assessments exceed new_assessments_per_pr "
                      f"({policy['workload']['new_assessments_per_pr']}) in {POLICY_PATH}")
    scores_entry = snapshot.get(CSV_PATH)
    if scores_entry is None:
        errors.append(f"missing canonical dataset: {CSV_PATH}")
    else:
        try:
            scores = load_scores(scores_entry.data)
            before = previous.get(CSV_PATH) if previous else None
            if before:
                errors.extend(published_row_errors(ledgers, added, load_scores(before.data), scores))
            successors.check_prefix(scores_entry.data)
            # Historical anchor patterns describe the frozen CSV configurations.
            errors.extend(anchor_bank_errors(entries.get(ANCHOR_BANK_PATH), scores, ledgers))
            overlay = published_overlay(snapshot, previous, added)
            errors.extend(admission_errors(ledgers, effective_scores(scores, overlay, ledgers)))
        except (ValueError, KeyError, csv.Error) as exc:
            errors.append(f"invalid PACTRIH publication: {exc}")
    errors.extend(checkpoint_errors(root, entries.get(CHECKPOINT_PATH), base))
    errors.extend(basis_errors(root, ledgers, added, base))
    protocol = snapshot.get(PROTOCOL_PATH)
    judgments = added
    if base is None:
        # A snapshot replay sees every assessment as new. An already published
        # assessment that was later reopened belongs to its own screening, even
        # while the next screening is pending. With a base, check every addition.
        reopened = {event["target_id"] for event in ledgers.of("TRANSITION")
                    if event["from"] == "REVIEWED" and event["to"] == "REASSESSMENT_REQUIRED"}
        judgments = [record for record in added if record.get("assessment_id") not in reopened]
    errors.extend(method_errors(ledgers, judgments, protocol.data if protocol else None))
    if changed is not None and any(record["record_type"] == "TRANSITION" and record["to"] == "REVIEWED"
                                   for record in added) and RELEASE_MANIFEST_PATH not in changed:
        errors.append("a REVIEWED transition must arrive with the canonical release that admits it "
                      f"({RELEASE_MANIFEST_PATH} is unchanged)")
    if policy["operating_phase"] == "ROUTINE":
        errors.extend(unpublished_errors(ledgers, added))
    return errors


def method_errors(ledgers: Ledgers, added: Sequence[Mapping[str, Any]], protocol: bytes | None) -> list[str]:
    """Check new judgments against the protocol, leaving published decisions intact."""

    try:
        method = declared_method(protocol)
    except DomainError as exc:
        return [str(exc)]
    current = ledgers.current_screenings()
    errors = []
    for record in added:
        if "methodology_version" not in record:
            continue
        kind = record["record_type"]
        label = record[RECORD_ID[kind]]
        screening = current.get(record.get("profile_id"))
        if kind == "SCREENING" and screening and screening["screening_id"] != label:
            # A superseded line is retained as history, never as an admission ticket.
            continue
        if record["methodology_version"] != method:
            errors.append(f"{label}: uses {record['methodology_version']}, but the method in force is {method}")
        if kind == "ASSESSMENT" and (
            screening is None or screening["screening_id"] != record["screening_id"]
            or screening["methodology_version"] != method
        ):
            errors.append(f"{label}: requires the latest screening of {record['profile_id']} under {method}")
    return errors


def unpublished_errors(ledgers: Ledgers, added: Iterable[Mapping[str, Any]]) -> list[str]:
    """Merging an assessment publishes it, so it must arrive with its release."""

    states = ledgers.states()
    return [f"{record['assessment_id']}: a new assessment must be published by the change that adds it"
            for record in added if record["record_type"] == "ASSESSMENT"
            and states[record["assessment_id"]] == "CANDIDATE"]


def published_row_errors(ledgers: Ledgers, added: Iterable[Mapping[str, Any]],
                         before: Mapping[str, Mapping[str, str]],
                         after: Mapping[str, Mapping[str, str]]) -> list[str]:
    """A published row changes only in the change that retires its profile."""

    targets = ledgers.targets()
    replaced = {targets[record["target_id"]]["csv_character"] for record in added
                if record["record_type"] == "TRANSITION" and record["to"] == "SUPERSEDED"
                and record["target_id"] in targets}
    return [f"{CSV_PATH}: published row {name!r} changed without a REVIEWED successor"
            for name, row in before.items() if after.get(name) != row and name not in replaced]


def _new_rows(ledgers: Ledgers, old_counts: Mapping[str, int]) -> list[tuple[str, int, dict[str, Any]]]:
    position: Counter[str] = Counter()
    added = []
    for path, line, record in ledgers.rows:
        position[path] += 1
        if position[path] > old_counts.get(path, 0):
            added.append((path, line, record))
    return added


def checkpoint_errors(root: Path, data: bytes | None, base: str | None) -> list[str]:
    if data is None:
        return [f"missing checkpoint: {CHECKPOINT_PATH}"]
    try:
        checkpoint = decode_json(data, CHECKPOINT_PATH)
        check(set(checkpoint) == {"schema", "reviewed_main_sha", "updated_on", "open_leads"},
              f"{CHECKPOINT_PATH}: unexpected fields")
        sha = checkpoint["reviewed_main_sha"]
        check(isinstance(sha, str) and FULL_COMMIT_RE.fullmatch(sha) is not None,
              f"{CHECKPOINT_PATH}: reviewed_main_sha must be a full commit")
        check(base is None or is_ancestor_commit(root, sha, base),
              f"{CHECKPOINT_PATH}: reviewed_main_sha is not integrated history")
    except DomainError as exc:
        return [str(exc)]
    return []


def basis_errors(root: Path, ledgers: Ledgers, added: Sequence[Mapping[str, Any]], base: str | None) -> list[str]:
    """Verify evidence bytes at every basis, and authority for newly added records.

    Published records are immutable and were checked for authority when added,
    so only their bytes are re-read.
    """

    errors: list[str] = []
    bound = [record for _p, _l, record in ledgers.rows if record.get("evidence")]
    by_basis: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in bound:
        by_basis[record["basis_commit"]].append(record)
    new_ids = {id(record) for record in added}
    cache: dict[str, bytes] = {}
    for basis, records in sorted(by_basis.items()):
        try:
            if base is not None and not is_ancestor_commit(root, basis, base):
                errors.append(f"basis {basis} is not integrated main history")
                continue
            paths = {item["repository_path"] for record in records for item in record["evidence"]}
            needs_authority = [record for record in records if id(record) in new_ids
                               and record["record_type"] != "BASELINE"]
            # Authority needs the whole analytical tree, and a long list of exact
            # paths would exceed the Windows command-line limit.
            whole = bool(needs_authority) or len(paths) > 60
            snapshot = GitSnapshot.from_commit(
                root, basis, paths=() if whole else paths,
                prefixes=("series/", "studies/") if whole else (), blob_cache=cache)
        except DomainError as exc:
            errors.append(f"unable to verify basis {basis}: {exc}")
            continue
        for record in records:
            label = record[RECORD_ID[record["record_type"]]]
            try:
                expected = bind_evidence(snapshot, record["evidence"])
                if expected != record["evidence"]:
                    errors.append(f"{label}: evidence fingerprints do not match {basis}")
            except DomainError as exc:
                errors.append(f"{label}: {exc}")
        if needs_authority:
            graph = AuthorityGraph(snapshot)
            for record in needs_authority:
                errors.extend(authority_errors(record, graph))
    return errors


def authority_errors(record: Mapping[str, Any], graph: AuthorityGraph) -> list[str]:
    label = record[RECORD_ID[record["record_type"]]]
    blocked = record.get("disposition") == "BLOCKED_AUTHORITY"
    errors = []
    for item in record["evidence"]:
        path = item["repository_path"]
        if not graph.current_eligible(path) and not blocked:
            errors.append(f"{label}: {path} is {graph.classification(path)}, not current authority")
    return errors


# --------------------------------------------------------------------------
# Work discovery


def _stable_order(commit: str, subject: str) -> str:
    """A reproducible order that ignores fame, role and conspicuous conduct."""

    return hashlib.sha256(f"{commit}\0{subject}".encode("ascii")).hexdigest()


class State:
    """One exact commit with its discovery rows, ledgers and authority."""

    def __init__(self, root: Path, commit: str, ledger_bytes: Mapping[str, bytes] | None = None):
        self.root, self.commit = root, commit
        self.cache: MutableMapping[str, bytes] = {}
        self.snapshots: dict[str, GitSnapshot] = {}
        self.graphs: dict[str, AuthorityGraph] = {}
        self.rows: dict[str, dict[str, dict[str, Any]]] = {}
        self.snapshot = self.at(commit)
        self.maintenance = snapshot_bytes(self.snapshot) if ledger_bytes is None else ledger_bytes
        self.ledgers = read_ledgers(self.maintenance)
        check(not self.ledgers.errors, "; ".join(self.ledgers.errors))
        self.discovery = self.discovery_at(commit)
        protocol = self.snapshot.get(PROTOCOL_PATH)
        self.method = declared_method(protocol.data if protocol else None)

    def at(self, commit: str) -> GitSnapshot:
        if commit not in self.snapshots:
            self.snapshots[commit] = GitSnapshot.from_commit(
                self.root, commit, paths=(), blob_cache=self.cache,
                prefixes=("series/", "studies/", "characters/registry/"))
        return self.snapshots[commit]

    def authority(self, commit: str) -> AuthorityGraph:
        if commit not in self.graphs:
            self.graphs[commit] = AuthorityGraph(self.at(commit))
        return self.graphs[commit]

    def discovery_at(self, commit: str) -> dict[str, dict[str, Any]]:
        if commit not in self.rows:
            registry = read_discovery_registry(self.at(commit))
            self.rows[commit] = {record["analysis_subject_id"]: record for record in registry.records}
        return self.rows[commit]

    def row_changed(self, subject: str, since: str) -> bool:
        before, after = self.discovery_at(since).get(subject), self.discovery.get(subject)
        if before is None or after is None:
            return before is not after
        return any(view(before) != view(after) for view in (
            subject_scope_projection, coverage_projection, reviewed_evidence_membership))

    def cited_bytes_changed(self, subject: str, since: str) -> bool:
        row = self.discovery.get(subject)
        before = self.at(since)
        return row is not None and any(
            (old.data if (old := before.get(item["repository_path"])) else None)
            != (new.data if (new := self.snapshot.get(item["repository_path"])) else None)
            for item in row["evidence"])

    def growth(self, subject: str, since: str, cited: set[str]) -> list[dict[str, Any]]:
        """Uncited current analysis that has grown around a subject since ``since``."""

        row = self.discovery.get(subject)
        pattern = subject_mention_pattern(row) if row else None
        if pattern is None:
            return []
        prefixes = tuple(prefix + "/" for prefix in evidence_roots(row))
        before, result = self.at(since), []
        for path, entry in self.snapshot.entries.items():
            # The study's own dossiers name every scored subject and are never evidence about one.
            if (not path.startswith(prefixes) or path.startswith(STUDY_ROOT)
                    or not path.endswith(".md") or path in cited):
                continue
            old = before.get(path)
            if old is not None and old.data == entry.data or not self.authority(self.commit).current_eligible(path):
                continue
            gained = _mention_count(pattern, entry.data) - (_mention_count(pattern, old.data) if old else 0)
            if gained >= DEFAULT_FRONTIER_MIN_MENTIONS:
                result.append({"repository_path": path, "mentions_gained": gained})
        return sorted(result, key=lambda item: (-item["mentions_gained"], item["repository_path"]))


def currentness(state: State) -> list[dict[str, Any]]:
    """Report evidence change for every live profile, separately from its recorded state."""

    report = []
    states = state.ledgers.states()
    for target_id, record in state.ledgers.targets().items():
        recorded = states[target_id]
        if recorded not in LIVE_STATES:
            continue
        basis, evidence = state.ledgers.effective_evidence(target_id)
        item = {"target_id": target_id, "csv_character": record["csv_character"],
                "profile_id": record.get("profile_id"), "recorded_state": recorded, "basis_commit": basis}
        if not evidence:
            # An imported row records no evidence. Its import commit still bounds
            # what its scores can have taken into account.
            growth = state.growth(record["analysis_subject_id"], basis, set()) if basis else []
            item.update(evidence_state="ANALYSIS_POSTDATES_IMPORT" if growth else "NO_BOUND_EVIDENCE",
                        changes=[], growth=growth)
        else:
            changes = evidence_changes(evidence, state.at(basis), state.snapshot,
                                       state.authority(basis), state.authority(state.commit))
            growth = state.growth(record["analysis_subject_id"], basis,
                                  {entry["repository_path"] for entry in evidence})
            material = [change for change in changes if change["change"] != "CITED_SECTION_UNCHANGED"]
            item.update(evidence_state="EVIDENCE_CHANGED" if material else
                        "NEW_ANALYSIS_NEARBY" if growth else "CURRENT", changes=changes, growth=growth)
        report.append(item)
    return report


def work_queue(state: State, since: str | None, today: dt.date, policy: Mapping[str, Any]) -> dict[str, Any]:
    ledgers, commit = state.ledgers, state.commit
    items: list[dict[str, Any]] = []
    suppressed: Counter[str] = Counter()
    report = currentness(state)
    occupied: dict[str, list[str]] = defaultdict(list)
    represented: Counter[str] = Counter()
    for entry in report:
        subject = (entry["profile_id"] or "").split("~")[0]
        if subject:
            occupied[subject].append(entry["csv_character"])
            represented[subject.split(":")[0]] += 1
        if entry["recorded_state"] == "REASSESSMENT_REQUIRED" or entry["evidence_state"] == "EVIDENCE_CHANGED":
            items.append({"tier": 1, "reason": "EXISTING_ASSESSMENT_EVIDENCE_CHANGED", **entry})
        elif entry["evidence_state"] in {"NEW_ANALYSIS_NEARBY", "ANALYSIS_POSTDATES_IMPORT"}:
            items.append({"tier": 4, "reason": "EXISTING_ASSESSMENT_NEW_ANALYSIS", **entry})
        elif entry["evidence_state"] == "NO_BOUND_EVIDENCE":
            suppressed["INHERITED_WITHOUT_BOUND_EVIDENCE"] += 1
    assessed = {record["screening_id"] for record in ledgers.of("ASSESSMENT")}
    for profile, record in ledgers.current_screenings().items():
        subject, basis = record["analysis_subject_id"], record["basis_commit"]
        represented[subject.split(":")[0]] += profile not in {entry["profile_id"] for entry in report}
        changes = evidence_changes(record["evidence"], state.at(basis), state.snapshot,
                                   state.authority(basis), state.authority(commit))
        reasons = [f"{change['change']}: {change['repository_path']}" for change in changes
                   if change["change"] != "CITED_SECTION_UNCHANGED"]
        if state.row_changed(subject, basis):
            reasons.append("DISCOVERY_ROW_CHANGED")
        item = {"profile_id": profile, "analysis_subject_id": subject, "screening_id": record["screening_id"],
                "disposition": record["disposition"], "basis_commit": basis, "evidence_changes": reasons}
        # A new method can change what unchanged evidence supports. A profile that
        # lacks current sources, or is already scored, does not depend on that.
        outdated = record["methodology_version"] != state.method
        if outdated:
            item["screened_under"] = record["methodology_version"]
        if record["disposition"] in SCOREABLE:
            if record["screening_id"] in assessed:
                suppressed["ALREADY_ASSESSED"] += 1
            elif reasons:
                items.append({"tier": 2, "reason": "ELIGIBILITY_BASIS_CHANGED_RESCREEN", **item})
            elif outdated:
                items.append({"tier": 2, "reason": "METHOD_CHANGED_RESCREEN", **item})
            else:
                items.append({"tier": 2, "reason": "ELIGIBLE_AWAITING_ASSESSMENT", **item})
        else:
            triggers = [path for trigger in record["deferral"]["triggers"] for path in trigger["paths"]]
            reasons += [f"TRIGGER_CHANGED: {path}" for path in triggers
                        if (old.data if (old := state.at(basis).get(path)) else None)
                        != (new.data if (new := state.snapshot.get(path)) else None)]
            growth = state.growth(subject, basis, {entry["repository_path"] for entry in record["evidence"]})
            reasons += [f"NEW_ANALYSIS: {entry['repository_path']}" for entry in growth]
            if reasons:
                items.append({"tier": 2, "reason": "DEFERRED_EVIDENCE_CHANGED", **item, "evidence_changes": reasons})
            elif outdated and record["disposition"] != "BLOCKED_AUTHORITY":
                items.append({"tier": 2, "reason": "METHOD_CHANGED_RESCREEN", **item})
            else:
                suppressed["DEFERRED_UNCHANGED"] += 1
        occupied[subject].append(record["display_name"])
    for subject, row in state.discovery.items():
        if row["curation_status"] != "INCLUDED":
            continue
        if subject in occupied:
            suppressed["SUBJECT_ALREADY_SCREENED_OR_SCORED"] += 1
            continue
        fresh = since is not None and (state.row_changed(subject, since) or state.cited_bytes_changed(subject, since))
        items.append({
            "tier": 3 if fresh else 5,
            "reason": "NEW_OR_REVISED_ANALYSIS" if fresh else "BACKFILL_NEVER_SCREENED",
            "analysis_subject_id": subject, "preferred_name": row["preferred_name"],
            "analytical_dimensions": row["analytical_dimensions"],
            "conduct_analysis": any(
                {"ETHICS", "DECISION_MAKING"} & set(item["dimensions"])
                for item in row["evidence"] if item["review_state"] == "REVIEWED"),
            "namespace_profiles": represented[subject.split(":")[0]],
        })
    # A project still writing its evidence asks scoring to wait. The check that a
    # published score survives changed evidence goes on; new judgments do not.
    held = evaluation_holds(state.snapshot, {
        subject: evidence_roots(row) for subject, row in state.discovery.items()})
    waiting, items = items, []
    for item in waiting:
        holds = held.get(item.get("analysis_subject_id") or (item.get("profile_id") or "").split("~")[0])
        if not holds:
            items.append(item)
        elif item.get("evidence_state") == "EVIDENCE_CHANGED" and item["recorded_state"] != "REASSESSMENT_REQUIRED":
            items.append({**item, "evaluation_hold": holds})
        else:
            suppressed["EVALUATION_HOLD"] += 1
    leads = unenrolled_leads(state, since) if since else []
    bank = (decode_json(state.maintenance[ANCHOR_BANK_PATH], ANCHOR_BANK_PATH)
            if ANCHOR_BANK_PATH in state.maintenance else {"anchors": []})
    due = calibration_due(ledgers, bank, today, policy["workload"]["calibration_interval_days"])
    # Within a tier: reviewed analysis of choices first, then the least-represented
    # franchise, then a content-blind stable order. Volume of evidence, prominence
    # and conspicuous conduct never set priority.
    items.sort(key=lambda item: (
        item["tier"], not item.get("conduct_analysis", True), item.get("namespace_profiles", 0),
        _stable_order(commit, item.get("analysis_subject_id") or item.get("target_id") or ""),
    ))
    return {
        "schema": "pactrih/work-queue/v1", "commit": commit, "since": since, "method": state.method,
        "counts": dict(sorted(Counter(item["reason"] for item in items).items())),
        "suppressed": dict(sorted(suppressed.items())),
        "evaluation_holds": holds_by_project(held),
        "calibration": due, "unenrolled_leads": leads, "items": items,
    }


LEAD_NAME_RE = re.compile(r"CHARACTER|MONOGRAPH|MODEL|RELATIONSHIP|BEHAVIO|PROFILE|LEDGER|DEEP_READING", re.IGNORECASE)


def unenrolled_leads(state: State, since: str) -> list[str]:
    """Changed current analysis that no discovery row cites; a person-shaped lead, never a subject."""

    cited = {item["repository_path"] for row in state.discovery.values() for item in row["evidence"]}
    before, graph = state.at(since), state.authority(state.commit)
    return sorted(
        path for path, entry in state.snapshot.entries.items()
        if path.endswith(".md") and path not in cited and not path.startswith(STUDY_ROOT)
        and not concerns_real_people(path)
        and LEAD_NAME_RE.search(path.rsplit("/", 1)[1])
        and ((old := before.get(path)) is None or old.data != entry.data)
        and graph.current_eligible(path)
    )


def calibration_due(ledgers: Ledgers, bank: Mapping[str, Any], today: dt.date, interval: int) -> dict[str, Any]:
    last: dict[str, str] = {}
    for record in ledgers.of("CALIBRATION"):
        last[record["csv_character"]] = max(record["run_on"], last.get(record["csv_character"], ""))
    latest = max(last.values(), default=None)
    ready = [item["csv_character"] for item in bank["anchors"] if item["blind_ready"]]
    ready.sort(key=lambda name: (last.get(name, ""), _stable_order("0" * 40, name.encode("utf-8").hex())))
    due = latest is None or (today - dt.date.fromisoformat(latest)).days >= interval
    return {"due": due and bool(ready), "last_exercise_on": latest, "next_anchors": ready[:3]}


# --------------------------------------------------------------------------
# Calibration


def drift_report(ledgers: Ledgers, scores: Mapping[str, Mapping[str, str]]) -> dict[str, Any]:
    """Summarize blind exercises. Differences are prompts to investigate, not corrections."""

    per_axis: dict[str, list[int | float]] = {axis: [] for axis in AXES}
    spread: dict[str, list[int | float]] = {axis: [] for axis in AXES}
    rows = []
    for record in ledgers.of("CALIBRATION"):
        if record["csv_character"] not in scores:
            continue
        established = vector_of(scores[record["csv_character"]])
        for evaluator in record["evaluators"]:
            deviation = {axis: evaluator["axes"][axis]["score"] - established[axis] for axis in AXES}
            for axis in AXES:
                per_axis[axis].append(deviation[axis])
            rows.append({"exercise_id": record["exercise_id"], "csv_character": record["csv_character"],
                         "context_id": evaluator["execution"]["context_id"],
                         "model_family": evaluator["execution"]["model_family"],
                         "evidence_scope_relation": record["evidence_scope_relation"],
                         "methodology_version": record["methodology_version"], "signed_deviation": deviation})
        for axis in AXES:
            values = [item["axes"][axis]["score"] for item in record["evaluators"]]
            if len(values) > 1:
                spread[axis].append(max(values) - min(values))
    summary = {}
    for axis, values in per_axis.items():
        if not values:
            continue
        count = len(values)
        same_sign = max(sum(value > 0 for value in values), sum(value < 0 for value in values))
        summary[axis] = {
            "comparisons": count, "mean_signed_deviation": round(sum(values) / count, 3),
            "exact_agreement": round(sum(value == 0 for value in values) / count, 3),
            "within_half_point": round(sum(abs(value) <= 0.5 for value in values) / count, 3),
            "adjacent_agreement": round(sum(abs(value) <= 1 for value in values) / count, 3),
            "largest_absolute_deviation": max(abs(value) for value in values),
            "mean_evaluator_spread": round(sum(spread[axis]) / len(spread[axis]), 3) if spread[axis] else None,
            # Flag only a repeated direction, or one gap too wide to be an adjacent reading.
            "investigate": max(abs(value) for value in values) >= 3 or (count >= 5 and same_sign / count >= 0.8),
        }
    return {"schema": "pactrih/drift-report/v1", "interpretation":
            "Indicators for investigation. They neither validate nor correct any score.",
            "axes": summary, "comparisons": rows}


def screening_outcomes(ledgers: Ledgers) -> dict[str, Any]:
    """Count current screenings and their unsupported axes under each method version.

    One axis failing far more often than the rest is a reason to check its rule.
    It is not evidence that the rule is wrong.
    """

    result: dict[str, dict[str, Counter[str]]] = {}
    for record in ledgers.current_screenings().values():
        group = result.setdefault(record["methodology_version"],
                                  {"dispositions": Counter(), "unsupported_axes": Counter()})
        group["dispositions"][record["disposition"]] += 1
        group["unsupported_axes"].update(
            axis for axis in AXES if record["axes"][axis]["sufficiency"] == "INSUFFICIENT")
    return {method: {key: dict(sorted(count.items())) for key, count in group.items()}
            for method, group in sorted(result.items())}


def coverage_report(scores: Mapping[str, Mapping[str, str]]) -> dict[str, Any]:
    """Count occupied low, middle and high regions of the individual-character rows.

    Thin regions say where the dataset knows least. They are not targets: no
    candidate may be sought, admitted or scored to fill one.
    """

    def band(value: int | float) -> str:
        return "L" if value <= 3 else "M" if value <= 6 else "H"

    vectors = [vector_of(row) for row in scores.values() if row["Unit"] == "Character"]
    sparse = {}
    for index, one in enumerate(AXES):
        for two in AXES[index + 1:]:
            count = Counter(band(vector[one]) + band(vector[two]) for vector in vectors)
            sparse[one + two] = [a + b for a in "LMH" for b in "LMH" if count[a + b] <= 1]
    return {"schema": "pactrih/coverage-report/v1", "individual_characters": len(vectors),
            "bands": "L 0 to 3, M above 3 to 6, H above 6",
            "axes": {axis: dict(sorted(Counter(band(vector[axis]) for vector in vectors).items())) for axis in AXES},
            "regions_with_at_most_one_row": sparse}


def blind_packet(record: Mapping[str, Any]) -> dict[str, Any]:
    """The scope and evidence routes an independent evaluator may see before scoring."""

    packet = {key: record.get(key) for key in (
        "profile_id", "analysis_subject_id", "basis_commit", "temporal_scope", "continuity", "limits")}
    packet["display_name"] = record.get("display_name") or record["csv_character"]
    packet["evidence"] = [{key: item.get(key) for key in ("evidence_id", "repository_path", "anchor", "role")}
                          for item in record["evidence"]]
    packet["withheld"] = ["established or proposed scores", "type description", "other evaluators' findings",
                          STUDY_ROOT + "data/", STUDY_ROOT + "audits/", STUDY_ROOT + "interactive/", MAINTENANCE,
                          STUDY_ROOT + "CHANGELOG.md", STUDY_ROOT + "methodology/HALF_POINT_CALIBRATION_EXPERIMENT.md"]
    packet["packet_sha256"] = hashlib.sha256(
        json.dumps(packet, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()
    return packet


# --------------------------------------------------------------------------
# Appending


def append_record(root: Path, record: dict[str, Any], main: str) -> str:
    """Validate one record against the worktree ledgers and append it once.

    Repeating an append after an interruption is a no-op. Evidence that moved
    on ``main`` since the record's basis stops the append, because the judgment
    was made on bytes that are no longer current.
    """

    entries = worktree_bytes(root)
    ledgers = read_ledgers(entries)
    check(not ledgers.errors, "; ".join(ledgers.errors))
    kind = record.get("record_type")
    check(kind in SCHEMA_PATHS, f"unknown record_type {kind!r}")
    schemas = load_schemas(lambda path: (root / path).read_bytes() if (root / path).is_file() else None)
    failures = schema_errors(record, schemas[kind], "record")
    check(not failures, "\n".join(failures))
    validate_nfc_tree(record)
    label = record[RECORD_ID[kind]]
    existing = ledgers.by_id().get(label)
    if existing is not None:
        check(existing == record, f"{label} is already recorded with different content")
        return f"already recorded: {label}"
    policy_file = root / POLICY_PATH
    policy = load_policy(policy_file.read_bytes() if policy_file.is_file() else None)
    if record.get("evidence") and kind != "BASELINE":
        paths = {item["repository_path"] for item in record["evidence"]}
        snapshot = GitSnapshot.from_commit(root, main, paths=paths)
        basis = GitSnapshot.from_commit(root, record["basis_commit"], paths=paths)
        check(is_ancestor_commit(root, record["basis_commit"], main), f"{label}: basis is not on main")
        moved = [change for change in evidence_changes(record["evidence"], basis, snapshot)
                 if change["change"] != "CITED_SECTION_UNCHANGED"]
        check(not moved, f"{label}: evidence changed during the run; re-evaluate at {main}: {moved}")
    path = partition_path(record)
    ledgers.rows.append((path, 0, record))
    problems = sequence_errors(ledgers, policy)
    if "methodology_version" in record:
        protocol = root / PROTOCOL_PATH
        problems.extend(method_errors(ledgers, [record], protocol.read_bytes() if protocol.is_file() else None))
    check(not problems, "\n".join(problems))
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(record, ensure_ascii=False, separators=(",", ":")).encode("utf-8") + b"\n"
    previous = entries.get(path, b"")
    temporary = target.with_name(f".{target.name}.tmp")
    temporary.write_bytes(previous + line)
    temporary.replace(target)
    return f"appended {label} to {path}"


# --------------------------------------------------------------------------
# Command line


def resolve(root: Path, revision: str) -> str:
    return run_git(root, "rev-parse", "--verify", "-q", f"{revision}^{{commit}}").decode("ascii").strip()


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    commands = parser.add_subparsers(dest="command", required=True)
    queue = commands.add_parser("queue", help="derive the candidate queue from an exact main commit")
    queue.add_argument("--commit", default="origin/main")
    queue.add_argument("--since", help="defaults to the checkpoint recorded at --commit")
    queue.add_argument("--today", type=dt.date.fromisoformat, default=None)
    queue.add_argument("--limit", type=int, default=25, help="items printed per reason; 0 prints all")
    queue.add_argument("--ledgers", choices=["commit", "worktree"], default="commit",
                       help="worktree includes records already appended on the study branch")
    current = commands.add_parser("currentness", help="compare bound evidence with an exact commit")
    current.add_argument("--commit", default="origin/main")
    current.add_argument("--ledgers", choices=["commit", "worktree"], default="commit")
    bind = commands.add_parser("bind", help="fingerprint evidence for one profile")
    bind.add_argument("--profile-id", required=True)
    bind.add_argument("--commit", required=True)
    bind.add_argument("--evidence", action="append", required=True, metavar="ID|ROLE|PATH[#ANCHOR]")
    packet = commands.add_parser("blind-packet", help="print scope and evidence without any judgment")
    packet.add_argument("--record", required=True, help="a screening_id or baseline_id")
    append = commands.add_parser("append", help="validate and append one record to its ledger")
    append.add_argument("--file", type=Path, required=True)
    append.add_argument("--main", default="origin/main")
    commands.add_parser("drift", help="summarize blind calibration exercises")
    commands.add_parser("coverage", help="show thinly represented regions of the canonical dataset")
    delta = commands.add_parser("check-delta", help="confine the staged or committed delta to authorized paths")
    delta.add_argument("--base", default="origin/main")
    delta.add_argument("--mode", choices=["routine", "release"], default="routine")
    validate = commands.add_parser("validate", help="validate the ledgers of the index or a commit")
    validate.add_argument("--commit", help="defaults to the index")
    validate.add_argument("--base", default="origin/main")
    commands.add_parser("phase", help="print the owner-controlled operating phase")
    args = parser.parse_args(argv)
    root = args.repo.resolve()
    output: Any
    if args.command in {"queue", "currentness"}:
        commit = resolve(root, args.commit)
        state = State(root, commit, worktree_bytes(root) if args.ledgers == "worktree" else None)
        if args.command == "currentness":
            output = currentness(state)
        else:
            policy = load_policy(GitSnapshot.from_commit(root, commit, paths={POLICY_PATH}).entries[POLICY_PATH].data
                                 if args.ledgers == "commit" else (root / POLICY_PATH).read_bytes())
            since = args.since
            if since is None and CHECKPOINT_PATH in state.maintenance:
                since = decode_json(state.maintenance[CHECKPOINT_PATH], CHECKPOINT_PATH)["reviewed_main_sha"]
            since = resolve(root, since) if since else None
            check(since is None or is_ancestor_commit(root, since, commit), "checkpoint is not an ancestor of --commit")
            output = work_queue(state, since, args.today or dt.datetime.now(dt.timezone.utc).date(), policy)
            if args.limit:
                shown: Counter[str] = Counter()
                kept = []
                for item in output["items"]:
                    shown[item["reason"]] += 1
                    if shown[item["reason"]] <= args.limit:
                        kept.append(item)
                output["items"] = kept
                output["unenrolled_leads"] = output["unenrolled_leads"][:args.limit]
    elif args.command == "bind":
        check(PROFILE_RE.fullmatch(args.profile_id) is not None, "invalid profile_id")
        items = []
        for value in args.evidence:
            evidence_id, role, location = value.split("|", 2)
            path, _, anchor = location.partition("#")
            items.append({"evidence_id": evidence_id, "role": role, "repository_path": path, "anchor": anchor or None})
        commit = resolve(root, args.commit)
        evidence = bind_evidence(GitSnapshot.from_commit(
            root, commit, paths={item["repository_path"] for item in items}), items)
        output = {"basis_commit": commit, "evidence": evidence,
                  "evidence_set_sha256": evidence_digest(args.profile_id, evidence)}
    elif args.command == "blind-packet":
        record = read_ledgers(worktree_bytes(root)).by_id().get(args.record)
        check(record is not None and record["record_type"] in {"SCREENING", "BASELINE"} and bool(record["evidence"]),
              f"no screening or evidence-bound baseline named {args.record}")
        output = blind_packet(record)
    elif args.command == "append":
        print(append_record(root, decode_json(exact_numbers(args.file.read_bytes(), str(args.file), lines=False),
                                               str(args.file)), resolve(root, args.main)))
        return 0
    elif args.command in {"coverage", "drift"}:
        ledgers = read_ledgers(worktree_bytes(root))
        check(not ledgers.errors, "; ".join(ledgers.errors))
        data = (root / CSV_PATH).read_bytes()
        successors.check_prefix(data)
        overlay = successors.decode((root / OVERLAY_PATH).read_bytes())
        scores = effective_scores(load_scores(data), overlay, ledgers)
        if args.command == "drift":
            output = drift_report(ledgers, scores)
        else:
            output = coverage_report(scores)
            output["screenings"] = screening_outcomes(ledgers)
            output["review_reopenings"] = reopening_outcomes(ledgers)
    elif args.command == "phase":
        policy_file = root / POLICY_PATH
        output = load_policy(policy_file.read_bytes() if policy_file.is_file() else None)
    else:
        base = run_git(root, "merge-base", "HEAD", resolve(root, args.base)).decode("ascii").strip()
        commit = resolve(root, args.commit) if getattr(args, "commit", None) else None
        selection = [base, commit] if commit else ["--cached", base]
        changed = {item.decode("utf-8") for item in run_git(
            root, "diff", "--name-only", "--no-renames", "-z", *selection, "--").split(b"\0") if item}
        if args.command == "check-delta":
            problems = delta_errors(changed, args.mode)
        else:
            snapshot = GitSnapshot.from_commit(root, commit) if commit else GitSnapshot.from_index(root)
            problems = validate_pactrih_domain(root, snapshot, base=base, changed=changed)
        for problem in problems:
            print(f"FAIL: {problem}")
        print(f"{'FAIL' if problems else 'PASS'}: {args.command} against {base} ({len(changed)} changed paths)")
        return 1 if problems else 0
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        raise SystemExit(main())
    except (DomainError, OSError, KeyError, ValueError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f"FAIL: {exc}") from exc
