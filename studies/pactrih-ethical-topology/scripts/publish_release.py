#!/usr/bin/env python3
"""Turn REVIEWED assessments into the next CSV/atlas release.

The scores come only from the assessment ledgers. The script appends inherited
successors or updates scoped rows, rebuilds the atlas, then updates the counts,
pins, manifest and changelog together. The owner's merge accepts and publishes
the scores. See README.md.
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


def publication_reviews(records: list[dict]) -> tuple[list[dict], list[dict]]:
    """Split current reviews by publication destination, including repeat corrections."""
    states = {record["target_id"]: record["to"] for record in records if record["record_type"] == "TRANSITION"}
    names = {record.get("assessment_id") or record.get("baseline_id"): record["csv_character"]
             for record in records if record["record_type"] in {"ASSESSMENT", "BASELINE"}}
    inherited = {review["assessment_id"]: key for key, chain in validator.successors.reviewed_chains(records).items()
                 for review in chain[1:]}
    scoped, corrections = [], []
    for record in records:
        if record["record_type"] != "ASSESSMENT" or states.get(record["assessment_id"]) != "REVIEWED":
            continue
        if record["assessment_id"] in inherited:
            corrections.append({**record, "baseline_id": inherited[record["assessment_id"]]})
        else:
            scoped.append({**record, "replaces": names.get(record["supersedes"])})
    return scoped, corrections


def reviewed_assessments(root: Path) -> list[dict]:
    """Return the current reviews eligible for direct CSV publication."""
    return publication_reviews(validator.publication_records(root))[0]


def description(name: str, types: dict[str, str]) -> str:
    value = types.get(name, "")
    check(bool(value.strip()) and value.splitlines() == [value], f'Give a one-line description with --type "{name}=..."')
    return value.strip()


def inherited_additions(entries: list[dict], assessments: list[dict], types: dict[str, str]) -> list[dict]:
    """A new review is a publication even if its seven scores are unchanged."""
    published_ids = {entry["assessment_id"] for entry in entries}
    additions = []
    for record in assessments:
        if record["assessment_id"] in published_ids:
            continue
        name = record["csv_character"]
        additions.append({"baseline_id": record["baseline_id"], "predecessor_id": record["supersedes"],
                          "assessment_id": record["assessment_id"], "csv_character": name,
                          "scores": {axis: record["axes"][axis]["score"] for axis in validator.AXES},
                          "description": description(name, types)})
    return additions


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
        line = csv_line({"Character": name, **{axis: str(value) for axis, value in scores.items()},
                         "Type": description(name, types), "Humane Regard": f"{(scores['P'] + scores['A']) / 2:.1f}",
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
    manifest["artifacts"].setdefault(validator.successors.OVERLAY_PATH, {})
    for name, pin in manifest["artifacts"].items():
        data = (root / name).read_bytes()
        pin.update(bytes=len(data), sha256=validator.sha256(data))
    write(path, json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")


def clusters(root: Path) -> dict[str, tuple]:
    records, _ = validator.load_atlas((root / HTML_FILE).read_bytes())
    return {record[0]: tuple(record[11:14]) for record in records}


def publish(root: Path, types: dict[str, str], date: str) -> list[dict]:
    before, old_clusters = (root / CSV_FILE).read_bytes(), clusters(root)
    overlay = root / validator.successors.OVERLAY_PATH
    entries = validator.successors.decode(overlay.read_bytes())
    records = validator.publication_records(root)
    scoped, corrections = publication_reviews(records)
    additions = inherited_additions(entries, corrections, types)
    inherited_names = {item["csv_character"] for item in additions}
    data, published = released_csv(before, scoped, {k: v for k, v in types.items() if k not in inherited_names})
    published.extend({"name": item["csv_character"], "scores": item["scores"]} for item in additions)
    validator.baseline_prefix(data)
    rows = validator.load_csv(data, expected_count=None, expected_counts=None)
    entries.extend(additions)
    rows = validator.successors.effective_rows(rows, entries, records)
    if not published:
        return []
    tally = Counter(row["Unit"] for row in rows)
    counts = {unit: tally[unit] for unit in validator.COUNTS}
    version = f"v{int(validator.DATASET_VERSION[1:]) + 1}"
    source = (root / VALIDATOR_FILE).read_text(encoding="utf-8")
    if additions:
        overlay.write_bytes(validator.successors.encode(entries))
    if data != before:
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
    label = "Dataset" if additions else "CSV"
    entry = [f"## {date} — {label} {version} / Interactive Atlas {validator.ATLAS_VERSION}", ""]
    entry += [f"- Publish {item['name']} with " + " ".join(f"{axis}{score}" for axis, score in item["scores"].items()) + "."
              for item in published]
    entry += [f"- `{item['assessment_id']}` supersedes `{item['predecessor_id']}`. The v12 row is preserved."
              for item in additions]
    entry += [f"- Refit the PCA and Ward projection over {len(rows)} profiles. Among profiles already published, the "
              f"cluster changes for {moved[0]} at k=8, {moved[1]} at k=10 and {moved[2]} at k=12.", "", ""]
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
