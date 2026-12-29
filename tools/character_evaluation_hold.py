#!/usr/bin/env python3
"""Find the character subjects whose scoring should wait for their project.

The reconstruction evaluator and the PACTRIH assessor both bind a judgment to
evidence bytes, so evidence that a project is still writing costs a
reassessment each time it changes. A project asks both agents to wait with a
``character_evaluation`` block in its canonical entrypoint. Without a block
that covers a subject, the work the entrypoint declares decides: an unfinished
reading run (``sequential_execution.run_state``) or multi-agent character pass
(``macrp_run.pass_state``) holds. ``evaluation_readiness`` keeps completed
source runs held until the analytical evidence is accepted. Historical runs
kept under another key have no effect.

A hold never affects discovery. A malformed tag or an unreadable run state
holds, so that a typing error cannot release unfinished evidence, and the
report names the project so the error is easy to find. The rule itself is
specified in ``characters/README.md``, "Evaluation holds".
"""

from __future__ import annotations

import json
import re
from typing import Any, Iterable, Mapping

from character_index_core import DomainError, GitSnapshot, _restricted_yaml_load

TAG = "character_evaluation"
STATES = frozenset({"HOLD", "OPEN"})
TAG_KEYS = frozenset({"state", "reason", "release_when", "subjects"})
PROJECT_REGISTRIES = (("series/registry.json", "series"), ("studies/registry.json", "studies"))
_FENCED_YAML = re.compile(r"(?ms)^```ya?ml[ \t]*\n(.*?)^```[ \t]*$")
_FRONT_MATTER = re.compile(r"(?s)\A---\n(.*?\n)---(?:\n|\Z)")
def _declared_key(text: str, key: str) -> bool:
    # A fenced YAML document may indent its whole root mapping. Determine
    # root indentation from its first content line, not comments, directives
    # or document marker lines. Nested historical keys remain ineligible.
    # A column-zero key always counts: under an indented first line the block
    # is malformed, so it must reach the parser and hold as unreadable.
    first = next((line for line in text.splitlines() if line.strip()
                  and not line.lstrip().startswith(("#", "%"))
                  and line.split(" #", 1)[0].strip() not in {"---", "..."}), "")
    indent = len(first) - len(first.lstrip(" "))
    pattern = rf"(?:{key}|\"{key}\"|'{key}')[ \t]*:"
    return (re.search(rf"(?m)^(?: {{{indent}}})?{pattern}", text) is not None or
            (first.lstrip().startswith("{") and re.search(rf"(?:[{{,]\s*){pattern}", text) is not None))

# Entrypoint sections that say whether work which revises the evidence is unfinished.
RUN_KEYS = (("sequential_execution", "run_state"), ("macrp_run", "pass_state"))
READINESS_KEY = "evaluation_readiness"
PENDING_READINESS = frozenset({"PENDING_ANALYSIS", "PENDING_AUDIT", "PENDING_CORRECTIONS"})
READINESS_STATES = PENDING_READINESS | {"ACCEPTED"}
# These fields distinguish a new source boundary from an unchanged legacy closeout.
RUN_IDENTITY_KEYS = ("run_id", "authorized_start", "terminal_boundary", "committed_high_water_mark")
# Projects qualify the continuation policy's values, as in ``active_after_E0040``.
_UNFINISHED_RUN = re.compile(r"(?:active|blocked|interrupted|paused|running|in_progress|pending|stalled)(?:$|_)", re.IGNORECASE)
# Preserve the terminal spellings actually used by legacy projects, without
# treating an arbitrary unknown or misspelled state as an accepted closure.
_FINISHED_RUN = re.compile(r"(?:complete[d]?|current_source_complete|V[0-9]+_to_V[0-9]+_complete|expanded_literary_synthesis_audited)$", re.IGNORECASE)


def _tag_error(value: Any) -> str | None:
    if not isinstance(value, Mapping):
        return "the tag must be one mapping"
    if unknown := sorted(set(value) - TAG_KEYS):
        return f"unknown keys: {unknown}"
    if not isinstance(value.get("state"), str) or value["state"] not in STATES:
        return "state must be HOLD or OPEN"
    required = ("reason", "release_when") if value["state"] == "HOLD" else ("reason",)
    for key in required:
        if not isinstance(value.get(key), str) or not value[key].strip():
            return f"{key} must be a nonempty string"
    subjects = value.get("subjects")
    if "subjects" in value and not (
        isinstance(subjects, list) and subjects and all(isinstance(item, str) and item for item in subjects)
    ):
        return "subjects must be a nonempty list of analysis subject IDs"
    return None


def _declarations(data: bytes, path: str) -> tuple[Mapping[str, Any] | None, list[dict[str, Any]], dict[str, Mapping[str, Any]]]:
    """Parse the explicit tag and the current run blocks, never historical runs.

    Type errors in valid YAML and unparseable or ambiguous declarations hold
    even when another scope attempts an OPEN override.
    """
    text = data.decode("utf-8", "replace").replace("\r\n", "\n")
    front = _FRONT_MATTER.match(text)
    tags: list[Any] = []
    problems: list[str] = []
    unfinished: list[dict[str, Any]] = []
    runs: dict[str, Mapping[str, Any]] = {}

    def unreadable(reason: str) -> None:
        unfinished.append({"source": "UNREADABLE_RUN_STATE", "reason": reason})

    for body in ([front.group(1)] if front else []) + _FENCED_YAML.findall(text):
        tagged = _declared_key(body, TAG)
        has_run = any(_declared_key(body, section) for section, _ in RUN_KEYS)
        if not tagged and not has_run:
            continue
        try:
            loaded = _restricted_yaml_load(body, path)
        except DomainError as exc:
            if tagged:
                problems.append(str(exc))
            if has_run:
                unreadable(str(exc))
            continue
        if not isinstance(loaded, Mapping):
            if tagged:
                problems.append("the tag must be declared in a mapping")
            if has_run:
                unreadable("run declarations must be in a mapping")
            continue
        if TAG in loaded:
            tags.append(loaded[TAG])
        for section, key in RUN_KEYS:
            if section not in loaded:
                continue
            run = loaded[section]
            if section in runs:
                unreadable(f"multiple {section} blocks")
                continue
            if not isinstance(run, Mapping):
                unreadable(f"{section} must be one mapping")
                continue
            runs[section] = run
            state = run.get(key)
            if not isinstance(state, str) or not state.strip():
                unreadable(f"{section}.{key} must be a nonempty string")
            elif _UNFINISHED_RUN.match(state):
                unfinished.append({"source": "RUN_STATE", "reason": f"{section}.{key} is {state}"})
            elif not _FINISHED_RUN.fullmatch(state):
                unreadable(f"{section}.{key} is unrecognized: {state}")
            if READINESS_KEY in run:
                readiness = run[READINESS_KEY]
                if not isinstance(readiness, str) or readiness not in READINESS_STATES:
                    unreadable(f"{section}.{READINESS_KEY} must be one of {sorted(READINESS_STATES)}")
                elif readiness in PENDING_READINESS:
                    unfinished.append({"source": "EVIDENCE_READINESS", "reason": f"{section}.{READINESS_KEY} is {readiness}"})
    if len(tags) > 1:
        problems.append(f"{len(tags)} {TAG} blocks; an entrypoint declares at most one")
    elif tags and (error := _tag_error(tags[0])):
        problems.append(error)
    if problems:
        return {"state": "HOLD", "source": "MALFORMED_TAG", "reason": "; ".join(problems)}, unfinished, runs
    return ({**tags[0], "source": "TAG"} if tags else None), unfinished, runs


def read_declarations(data: bytes, path: str) -> tuple[Mapping[str, Any] | None, list[dict[str, Any]]]:
    tag, unfinished, _ = _declarations(data, path)
    return tag, unfinished


def completion_transition_errors(previous: bytes | None, candidate: bytes, path: str) -> list[str]:
    """Require explicit readiness on a newly completed run, not on legacy ones.

    The existing repository integration history selects the prior main
    entrypoint. Unchanged legacy completed runs are compatible; a new
    completion, changed completed scope, or removal of a readiness receipt
    must not silently release characters. A manual HOLD is independent and
    is not an excuse for omitting the closeout state of a current run.
    """
    _, _, before = _declarations(previous, path) if previous is not None else (None, [], {})
    _, _, after = _declarations(candidate, path)
    errors: list[str] = []
    for section, key in RUN_KEYS:
        prior = before.get(section, {})
        run = after.get(section)
        if run is None:
            # Do not permit deleting a pending receipt to bypass release.
            if isinstance(prior.get(READINESS_KEY), str) and prior[READINESS_KEY] in PENDING_READINESS:
                errors.append(f"{path}: {section}.{READINESS_KEY} is pending; record accepted closeout before removing the current run declaration")
            prior_state = prior.get(key)
            if isinstance(prior_state, str) and _UNFINISHED_RUN.match(prior_state):
                errors.append(f"{path}: {section}.{key} is unfinished; record the run closeout before removing the current declaration")
            continue
        state = run.get(key)
        if not isinstance(state, str) or not _FINISHED_RUN.fullmatch(state):
            continue
        prior_state = prior.get(key)
        legacy = (READINESS_KEY not in prior and prior_state == state
                  and all(prior.get(field) == run.get(field) for field in RUN_IDENTITY_KEYS))
        readiness = run.get(READINESS_KEY)
        if not isinstance(readiness, str) or readiness not in READINESS_STATES:
            if not legacy or READINESS_KEY in run:
                errors.append(f"{path}: new or changed completed {section} needs {READINESS_KEY}: PENDING_ANALYSIS, PENDING_AUDIT, PENDING_CORRECTIONS or ACCEPTED")
    return errors


def _entrypoints(snapshot: GitSnapshot) -> dict[str, str]:
    result: dict[str, str] = {}
    for registry_path, key in PROJECT_REGISTRIES:
        entry = snapshot.get(registry_path)
        rows = json.loads(entry.data).get(key, []) if entry is not None else []
        for row in rows:
            if row.get("canonical_entrypoint"):
                result[row["repository_path"].rstrip("/")] = row["canonical_entrypoint"]
    return result


def evaluation_holds(
    snapshot: GitSnapshot, roots_by_subject: Mapping[str, Iterable[str]]
) -> dict[str, list[dict[str, Any]]]:
    """Map each held subject to the holds that apply to it, one or more per project.

    ``roots_by_subject`` gives the project roots of each subject's reviewed
    evidence. A subject waits while any of its projects holds it.
    """

    entrypoints = _entrypoints(snapshot)
    declared: dict[str, tuple[Mapping[str, Any] | None, list[dict[str, Any]]]] = {}
    held: dict[str, list[dict[str, Any]]] = {}
    for subject, roots in roots_by_subject.items():
        for root in roots:
            if root not in declared:
                path = entrypoints.get(root)
                entry = snapshot.get(path) if path else None
                declared[root] = read_declarations(entry.data, path) if entry is not None else (None, [])
            tag, unfinished = declared[root]
            malformed = [hold for hold in unfinished if hold["source"] == "UNREADABLE_RUN_STATE"]
            if tag is not None and tag["source"] == "MALFORMED_TAG":
                holds = [{key: tag[key] for key in ("source", "reason")}]
            elif malformed:
                holds = malformed
            elif tag is not None and ("subjects" not in tag or subject in tag["subjects"]):
                holds = [] if tag["state"] == "OPEN" else [
                    {key: tag[key] for key in ("source", "reason", "release_when") if key in tag}]
            else:
                holds = unfinished
            held.setdefault(subject, []).extend({"project": root, **hold} for hold in holds)
    return {subject: holds for subject, holds in held.items() if holds}


def holds_by_project(held: Mapping[str, Iterable[Mapping[str, Any]]]) -> list[dict[str, Any]]:
    """Summarize holds once per project and cause, with the number of subjects waiting."""

    groups: dict[str, dict[str, Any]] = {}
    for holds in held.values():
        for hold in holds:
            key = json.dumps(hold, sort_keys=True, ensure_ascii=False)
            groups.setdefault(key, {**hold, "subjects": 0})["subjects"] += 1
    return [groups[key] for key in sorted(groups, key=lambda value: (groups[value]["project"], value))]
