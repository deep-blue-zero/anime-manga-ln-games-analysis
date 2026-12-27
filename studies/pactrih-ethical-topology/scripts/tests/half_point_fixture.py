#!/usr/bin/env python3
"""Build a disposable copy of the study that publishes synthetic half-point scores.

    python half_point_fixture.py OUTPUT_DIR

The invented scores exercise the whole release path: one correction of an
inherited row and one new profile. Run the copy's own ``check_atlas_browser.js``
and ``test_atlas_dom.js`` to see half points in the atlas. It is never evidence
about a character, and it never touches the checkout.
"""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import publish_release as release  # noqa: E402
import validate_scores as validator  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
NEW = "Synthetic Half-Point Profile (test fixture)"
NEW_SCORES = dict(zip(validator.AXES, (5.5, 6, 0.5, 9.5, 7, 2.5, 3.5)))
CORRECTED_SCORES = dict(zip(validator.AXES, (7.5, 4, 6.5, 6, 5, 0, 10)))
TYPES = {"corrected": "Synthetic correction with half points", "new": "Synthetic new profile with half points"}


def build(target: Path) -> str:
    """Create the copy at ``target`` and return the name of the corrected inherited row."""

    root = Path(shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns("__pycache__")))
    records = validator.publication_records(root)
    touched = {record["target_id"] for record in records if record["record_type"] == "TRANSITION"}
    base = next(record for record in records if record["record_type"] == "BASELINE"
                and record["provenance_release"] == "v12" and record["profile_id"]
                and record["baseline_id"] not in touched)
    name, corrected, new = base["csv_character"], "assessment:synthetic-correction", "assessment:synthetic-new"

    def assessment(key: str, scores: dict, **fields: object) -> dict:
        return {"record_type": "ASSESSMENT", "assessment_id": key, **fields,
                "axes": {axis: {"score": score} for axis, score in scores.items()}}

    def move(target_id: str, before: str, after: str, **fields: object) -> dict:
        return {"record_type": "TRANSITION", "target_id": target_id, "from": before, "to": after, **fields}

    lines = [
        move(base["baseline_id"], "INHERITED", "REASSESSMENT_REQUIRED"),
        assessment(corrected, CORRECTED_SCORES, supersedes=base["baseline_id"], relation="EVIDENCE_UPDATE",
                   csv_character=name, profile_id=base["profile_id"], analysis_subject_id=base["analysis_subject_id"]),
        move(corrected, "CANDIDATE", "REVIEWED"),
        move(base["baseline_id"], "REASSESSMENT_REQUIRED", "SUPERSEDED", cites=[corrected]),
        assessment(new, NEW_SCORES, supersedes=None, relation="INITIAL", csv_character=NEW),
        move(new, "CANDIDATE", "REVIEWED"),
    ]
    ledger = root / "maintenance/assessments/synthetic.jsonl"
    release.write(ledger, "".join(json.dumps(line) + "\n" for line in lines))
    release.publish(root, {name: TYPES["corrected"], NEW: TYPES["new"]}, "2026-12-22")
    return name


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Give a new directory outside the checkout")
    print(f"Built {sys.argv[1]}; corrected row: {build(Path(sys.argv[1]))}")
