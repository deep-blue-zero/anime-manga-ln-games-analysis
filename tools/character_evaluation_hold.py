#!/usr/bin/env python3
"""Find the character subjects whose scoring should wait for their project.

The reconstruction evaluator and the PACTRIH assessor both bind a judgment to
evidence bytes, so evidence that a project is still writing costs a
reassessment each time it changes. A project asks both agents to wait with a
``character_evaluation`` block in its canonical entrypoint. Without a block
that covers a subject, the work the entrypoint declares decides: an unfinished
reading run (``sequential_execution.run_state``) or multi-agent character pass
(``macrp_run.pass_state``) holds. Historical runs kept under another key have
no effect.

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
_TAG_LINE = re.compile(rf"(?m)^{TAG}[ \t]*:")
# Entrypoint sections that say whether work which revises the evidence is unfinished.
RUN_KEYS = (("sequential_execution", "run_state"), ("macrp_run", "pass_state"))
_RUN_LINE = re.compile(r"(?m)^(?:" + "|".join(section for section, _ in RUN_KEYS) + r")[ \t]*:")
# Projects qualify the continuation policy's values, as in ``active_after_E0040``.
_UNFINISHED_RUN = re.compile(r"active|blocked|interrupted", re.IGNORECASE)


def _tag_error(value: Any) -> str | None:
    if not isinstance(value, Mapping):
        return "the tag must be one mapping"
    if unknown := sorted(set(value) - TAG_KEYS):
        return f"unknown keys: {unknown}"
    if value.get("state") not in STATES:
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


def read_declarations(data: bytes, path: str) -> tuple[Mapping[str, Any] | None, list[dict[str, Any]]]:
    """Return an entrypoint's tag, if any, and the holds its run states imply.

    A tag that cannot be used becomes a project-wide ``MALFORMED_TAG`` hold.
    """

    text = data.decode("utf-8", "replace").replace("\r\n", "\n")
    front = _FRONT_MATTER.match(text)
    tags: list[Any] = []
    problems: list[str] = []
    unfinished: list[dict[str, Any]] = []
    for body in ([front.group(1)] if front else []) + _FENCED_YAML.findall(text):
        tagged = _TAG_LINE.search(body) is not None
        if not tagged and _RUN_LINE.search(body) is None:
            continue
        try:
            loaded = _restricted_yaml_load(body, path)
        except DomainError as exc:
            if tagged:
                problems.append(str(exc))
            else:
                unfinished.append({"source": "UNREADABLE_RUN_STATE", "reason": str(exc)})
            continue
        if not isinstance(loaded, Mapping):
            continue
        if TAG in loaded:
            tags.append(loaded[TAG])
        for section, key in RUN_KEYS:
            run = loaded.get(section)
            state = run.get(key) if isinstance(run, Mapping) else None
            if isinstance(state, str) and _UNFINISHED_RUN.match(state):
                unfinished.append({"source": "RUN_STATE", "reason": f"{section}.{key} is {state}"})
    if len(tags) > 1:
        problems.append(f"{len(tags)} {TAG} blocks; an entrypoint declares at most one")
    elif tags and (error := _tag_error(tags[0])):
        problems.append(error)
    if problems:
        return {"state": "HOLD", "source": "MALFORMED_TAG", "reason": "; ".join(problems)}, unfinished
    return ({**tags[0], "source": "TAG"} if tags else None), unfinished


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
            if tag is not None and ("subjects" not in tag or subject in tag["subjects"]):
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
