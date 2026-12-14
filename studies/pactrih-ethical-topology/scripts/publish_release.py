#!/usr/bin/env python3
"""Turn REVIEWED assessments into the next CSV/atlas release.

The scores come only from the assessment ledgers. The script adds or replaces
their rows, rebuilds the atlas, then updates the counts, pins, manifest and
changelog together. It stops if any other row would change. It decides nothing:
the owner's merge is what accepts and publishes a score. See README.md.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path

import build_atlas
import validate_scores as validator

ROOT = Path(__file__).resolve().parents[1]
CSV_FILE, HTML_FILE = "data/pactrih_scores.csv", "interactive/atlas.html"
VALIDATOR_FILE, MANIFEST_FILE = "scripts/validate_scores.py", "audits/release_manifest.json"
check = validator.check


def reviewed_assessments(root: Path) -> list[dict]:
    """Assessments whose last recorded state is REVIEWED, each with the row name it replaces."""
    files = [root / "maintenance/baseline_profiles.jsonl", *sorted((root / "maintenance/assessments").rglob("*.jsonl"))]
    records = [json.loads(line) for path in files for line in path.read_text(encoding="utf-8").splitlines() if line]
    states = {record["target_id"]: record["to"] for record in records if record["record_type"] == "TRANSITION"}
    names = {record.get("assessment_id") or record.get("baseline_id"): record["csv_character"]
             for record in records if record["record_type"] in {"ASSESSMENT", "BASELINE"}}
    return [{**record, "replaces": names.get(record["supersedes"])} for record in records
            if record["record_type"] == "ASSESSMENT" and states.get(record["assessment_id"]) == "REVIEWED"]


def csv_line(row: dict[str, str]) -> bytes:
    stream = io.StringIO(newline="")
    csv.DictWriter(stream, fieldnames=validator.COLUMNS, lineterminator="\n").writerow(row)
    return stream.getvalue().encode("utf-8")


def released_csv(data: bytes, assessments: list[dict], types: dict[str, str]) -> tuple[bytes, list[dict]]:
    """Add each unpublished assessment; every other line keeps its exact bytes."""
    rows = validator.load_csv(data, expected_count=None, expected_counts=None)
    lines = data.splitlines(keepends=True)
    check(len(lines) == len(rows) + 1, "Multi-line CSV fields are not supported")
    position = {row["Character"]: index for index, row in enumerate(rows, 1)}
    published = []
    for record in assessments:
        name = record["csv_character"]
        scores = {axis: record["axes"][axis]["score"] for axis in validator.AXES}
        if name in position and all(int(rows[position[name] - 1][axis]) == scores[axis] for axis in scores):
            continue
        check(bool(types.get(name, "").strip()), f"Give a one-line description: --type \"{name}=...\"")
        line = csv_line({"Character": name, **{axis: str(value) for axis, value in scores.items()},
                         "Type": types[name].strip(), "Humane Regard": f"{(scores['P'] + scores['A']) / 2:.1f}",
                         "Moral Structure": f"{(scores['C'] + scores['T']) / 2:.1f}", "Unit": "Character"})
        target = position.get(record["replaces"])
        if target is None:
            check(name not in position, f"{name}: the published row differs and this assessment does not supersede it")
            lines.append(line)
        else:
            check(target > validator.BASELINE_ROWS, f"{name}: imported v12 rows are pinned and cannot be replaced")
            lines[target] = line
        published.append({"name": name, "scores": scores})
    unknown = set(types) - {item["name"] for item in published}
    check(not unknown, f"--type names nothing to publish: {sorted(unknown)}")
    return b"".join(lines), published


def write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def replace_once(text: str, pattern: str, value: str) -> str:
    result, count = re.subn(pattern, lambda _match: value, text, flags=re.M | re.S)
    check(count == 1, f"Expected one match for {pattern!r}, found {count}")
    return result


def set_constants(source: str, version: str, counts: dict[str, int]) -> str:
    source = replace_once(source, r'^DATASET_VERSION = "v\d+"$', f'DATASET_VERSION = "{version}"')
    return replace_once(source, r"^COUNTS = \{[^}]*\}$", f"COUNTS = {json.dumps(counts)}")


def set_pins(source: str, root: Path) -> str:
    lines = [f'    "{path}": ({len(data)}, "{validator.sha256(data)}"),\n'
             for path in validator.PINS for data in [(root / path).read_bytes()]]
    return replace_once(source, r"^PINS = \{\n.*?^\}$", "PINS = {\n" + "".join(lines) + "}")


def refresh_manifest(root: Path, **changes: object) -> None:
    path = root / MANIFEST_FILE
    manifest = json.loads(path.read_text(encoding="utf-8"))
    manifest.update(changes)
    for name, pin in manifest["artifacts"].items():
        data = (root / name).read_bytes()
        pin.update(bytes=len(data), sha256=validator.sha256(data))
    write(path, json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")


def clusters(root: Path) -> dict[str, tuple]:
    records, _ = validator.load_atlas((root / HTML_FILE).read_bytes())
    return {record[0]: tuple(record[11:14]) for record in records}


def publish(root: Path, types: dict[str, str], date: str) -> list[dict]:
    before, old_clusters = (root / CSV_FILE).read_bytes(), clusters(root)
    data, published = released_csv(before, reviewed_assessments(root), types)
    if not published:
        return []
    validator.baseline_prefix(data)
    rows = validator.load_csv(data, expected_count=None, expected_counts=None)
    tally = Counter(row["Unit"] for row in rows)
    counts = {unit: tally[unit] for unit in validator.COUNTS}
    version = f"v{int(validator.DATASET_VERSION[1:]) + 1}"
    source = (root / VALIDATOR_FILE).read_text(encoding="utf-8")
    (root / CSV_FILE).write_bytes(data)
    write(root / VALIDATOR_FILE, set_constants(source, version, counts))
    validator.DATASET_VERSION = version
    html, metadata = build_atlas.build(root)
    (root / HTML_FILE).write_bytes(html)
    (root / "audits/projection_metadata.json").write_bytes(metadata)
    write(root / VALIDATOR_FILE, set_pins((root / VALIDATOR_FILE).read_text(encoding="utf-8"), root))

    new_clusters = clusters(root)
    moved = [sum(new_clusters[name][k] != old[k] for name, old in old_clusters.items() if name in new_clusters)
             for k in range(3)]
    entry = [f"## {date} — CSV {version} / Interactive Atlas v4", ""]
    entry += [f"- Publish {item['name']}: " + " ".join(f"{axis}{score}" for axis, score in item["scores"].items()) + "."
              for item in published]
    entry += [f"- Refit the PCA and Ward projection over {len(rows)} profiles. Among profiles already published, the "
              f"cluster changes for {moved[0]} at k=8, {moved[1]} at k=10 and {moved[2]} at k=12. "
              "That is an effect of the larger cohort; no other score changes.", "", ""]
    changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    first = re.search(r"^## \d{4}-", changelog, re.M)
    check(first is not None, "CHANGELOG.md has no dated release")
    write(root / "CHANGELOG.md", changelog[:first.start()] + "\n".join(entry) + changelog[first.start():])

    records, _ = validator.load_atlas(html)
    embedding = json.dumps(records, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    refresh_manifest(root, dataset_version=version, release_date=date, subject_count=len(rows), unit_counts=counts,
                     added_characters=len(rows) - validator.BASELINE_ROWS, embedding_sha256=validator.sha256(embedding))
    return published


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--type", action="append", default=[], metavar="NAME=DESCRIPTION",
                        help="one-line ethical description for a row being published")
    parser.add_argument("--date", help="release date, YYYY-MM-DD; required to publish")
    parser.add_argument("--refresh", action="store_true",
                        help="only update the manifest's file fingerprints, after editing a study document")
    args = parser.parse_args()
    try:
        if args.refresh:
            refresh_manifest(ROOT)
            print("PASS: manifest fingerprints updated")
            return 0
        check(bool(args.date) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.date) is not None, "--date is required")
        check(all("=" in item for item in args.type), "--type needs NAME=DESCRIPTION")
        published = publish(ROOT, dict(item.split("=", 1) for item in args.type), args.date)
    except (OSError, ValueError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    if not published:
        print("PASS: every REVIEWED assessment is already published")
        return 0
    for item in published:
        print(item["name"], item["scores"])
    print("NEXT: check the atlas in a real browser, record it in audits/BROWSER_ACCEPTANCE.md, then run --refresh.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
