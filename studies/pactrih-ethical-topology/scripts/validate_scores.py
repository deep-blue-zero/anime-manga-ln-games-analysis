#!/usr/bin/env python3
"""Read-only validation of the current PACTRIH CSV and atlas, and their v12 lineage.

Validates the complete deterministic rebuild, release pins and the unchanged
100-row imported prefix. Never writes or automatically accepts new pins.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
import re
import subprocess
import sys
import tempfile
from collections import Counter
from decimal import Decimal, InvalidOperation
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
import pactrih_scale as scale  # noqa: E402
import pactrih_successors as successors  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
AXES = list("PACTRIH")
COLUMNS = ["Character", *AXES, "Type", "Humane Regard", "Moral Structure", "Unit"]
UNIT_CODES = {0: "Character", 1: "Faction", 2: "Historical Agent"}
# publish_release.py updates DATASET_VERSION, COUNTS and PINS together.
DATASET_VERSION = "v39"
ATLAS_VERSION = "v5"
COUNTS = {"Character": 158, "Faction": 7, "Historical Agent": 8}
BASELINE_COUNTS = {"Character": 85, "Faction": 7, "Historical Agent": 8}
BASELINE_ROWS = 100
EXPECTED_ROWS = sum(COUNTS.values())
# Pins are intentionally independent of the editable provenance manifest.
BASELINE_PINS = {
    "data/pactrih_scores.csv": (12554, "4687d3484e6014debacb6d87a852698a2fd198be95e44a4684fc401fd1df4837"),
    "interactive/atlas.html": (33741, "e2c491c34ee6f47e2dd0bebfec5f21eef09baf38236c5aacb3645c7ca38429d6"),
}
PINS = {
    "data/inherited_successors.json": (8451, "0904efcafaa63c4c2eca9131350ca88c9bcf7255f7ee7a8f4ce4731879ea7355"),
    "data/pactrih_scores.csv": (29232, "7d054d193e2ea02639e865720c3033f0a4dfb3caf2c0ac42345b34372114b461"),
    "interactive/atlas.html": (69530, "d0ec600231fa01906f6a9c328554a14e933cb76a82cacaafed6037fa12e2a664"),
    "audits/projection_metadata.json": (32625, "b98431d38ac1e7fcbf1fbfbfdbfa50a1a2a4559b347084d58b8b019ea6623196"),
    "data/atlas_reference.json": (10689, "f408ee7eb38a4b4660963b4bf762a46f3c6ea5b08c2318cd454aab85a3b5e7f7"),
    "data/series_index.json": (5426, "fafab3183b1afb3ee3601b05536deb7c9fa9f01f34d1de4420bf35b47da42004"),
}
SOURCE_CSV_PIN = (12658, "32d23e61134df1336af482e976e2006bb7a1321415b8b01cd13fdcf785d73f59")
RAW_PATTERN = re.compile(r"const raw\s*=\s*(\[.*?\])\s*;\s*const data\s*=", re.S)
SCRIPT_PATTERN = re.compile(r"<script(?:\s[^>]*)?>(.*?)</script>", re.S | re.I)
# Inline CSS and JavaScript can also load resources; the SVG namespace URI is an identifier, not a request.
INLINE_NETWORK_PATTERN = re.compile(
    r"url\s*\(|@import\b|\bfetch\s*\(|\bXMLHttpRequest\b|\bWebSocket\b|\bEventSource\b"
    r"|\bsendBeacon\b|\bimport\s*\(|\bimportScripts\b|\bnew\s+(?:Image|Worker|SharedWorker)\b"
    r"|(?:https?:)?//(?!www\.w3\.org/2000/svg\b)[A-Za-z0-9.-]+\.[A-Za-z]{2,}", re.I)


class ValidationError(ValueError):
    """An input is invalid, stale, or outside the reviewed release."""


def check(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def strict_text(data: bytes, label: str) -> str:
    check(not data.startswith(b"\xef\xbb\xbf"), f"{label}: UTF-8 BOM prohibited")
    check(b"\r" not in data and b"\0" not in data, f"{label}: expected LF text without NUL")
    return data.decode("utf-8", "strict")


def load_csv(data: bytes, *, expected_count: int | None = EXPECTED_ROWS,
             expected_counts: dict[str, int] | None = COUNTS) -> list[dict[str, str]]:
    reader = csv.DictReader(io.StringIO(strict_text(data, "CSV"), newline=""), strict=True)
    check(reader.fieldnames == COLUMNS, f"CSV headers differ: {reader.fieldnames}")
    rows = list(reader)
    if expected_count is not None:
        check(len(rows) == expected_count, f"Expected {expected_count} CSV records, got {len(rows)}")
    check(all(set(row) == set(COLUMNS) and all(isinstance(v, str) and v for v in row.values())
              for row in rows), "CSV row has missing, extra, or empty fields")
    check(len({row["Character"] for row in rows}) == len(rows), "Duplicate subjects")
    if expected_counts is not None:
        check(Counter(row["Unit"] for row in rows) == expected_counts, "Unexpected unit counts")
    check(all(row["Unit"] in UNIT_CODES.values() for row in rows), "Unknown analysis unit")
    for row in rows:
        name = row["Character"]
        for axis in AXES:
            try:
                scale.parse_score(row[axis])
            except ValueError as exc:
                raise ValidationError(f"{name}: {axis} must be {scale.DOMAIN}") from exc
        for field, left, right in (("Humane Regard", "P", "A"), ("Moral Structure", "C", "T")):
            try:
                value = Decimal(row[field])
            except InvalidOperation as exc:
                raise ValidationError(f"{name}: invalid {field}") from exc
            expected = (Decimal(row[left]) + Decimal(row[right])) / 2
            check(value.is_finite() and value == expected, f"{name}: {field} mismatch")
    return rows


def baseline_prefix(csv_data: bytes) -> bytes:
    """The adopted baseline has exactly 101 LF-terminated physical lines."""
    prefix = b"".join(csv_data.splitlines(keepends=True)[:BASELINE_ROWS + 1])
    check((len(prefix), sha256(prefix)) == BASELINE_PINS["data/pactrih_scores.csv"],
          "Imported 100-row baseline prefix changed")
    return prefix


class ResourceCheck(HTMLParser):
    inline: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs = dict(attrs)
        if tag in {"script", "style"}:
            self.inline = tag
        if tag in {"script", "img", "iframe", "audio", "video", "source", "embed", "object"}:
            check(not any(key in attrs for key in ("src", "srcset", "data")),
                  f"Atlas must remain standalone: external {tag} resource")
        if tag == "link":
            check("href" not in attrs, "Atlas must remain standalone: external link resource")
        check(INLINE_NETWORK_PATTERN.search(attrs.get("style") or "") is None,
              f"Atlas must remain standalone: network dependency in {tag} style attribute")

    def handle_endtag(self, tag: str) -> None:
        if tag == self.inline:
            self.inline = None

    def handle_data(self, data: str) -> None:
        if self.inline:
            check(INLINE_NETWORK_PATTERN.search(data) is None,
                  f"Atlas must remain standalone: network dependency in inline {self.inline}")


def load_atlas(data: bytes) -> tuple[list[list], str]:
    html = strict_text(data, "HTML")
    ResourceCheck().feed(html)
    matches = list(RAW_PATTERN.finditer(html))
    check(len(matches) == 1, "Expected one embedded raw data array")
    records = json.loads(matches[0].group(1))
    scripts = SCRIPT_PATTERN.findall(html)
    check(len(scripts) == 1, "Expected one embedded JavaScript block")
    return records, scripts[0]


def publication_records(root: Path) -> list[dict]:
    """Read the same per-subject ledgers in the publisher, validator and atlas build."""
    directory = root / "maintenance"
    paths = [directory / "baseline_profiles.jsonl", *sorted((directory / "assessments").rglob("*.jsonl"))]
    return [json.loads(line) for path in paths for line in path.read_text(encoding="utf-8").splitlines() if line]


def apply_successors(root: Path, rows: list[dict[str, str]]) -> tuple[list[dict[str, str]], dict[str, list[dict]]]:
    """Resolve publication history separately from its one-row-per-subject projection."""
    entries = successors.decode((root / successors.OVERLAY_PATH).read_bytes())
    current = successors.effective_rows(rows, entries, publication_records(root))
    original = {row["Character"]: row for row in rows[:BASELINE_ROWS]}
    history = {}
    for entry in entries:
        name = entry["csv_character"]
        if name not in history:
            row = original[name]
            history[name] = [{"id": "v12", "scores": [scale.parse_score(row[axis]) for axis in AXES], "description": row["Type"]}]
        history[name].append({"id": entry["assessment_id"], "scores": [entry["scores"][axis] for axis in AXES],
                              "description": entry["description"]})
    return current, history


def validate_pair(csv_data: bytes, html_data: bytes, *, root: Path = ROOT) -> tuple[list[dict[str, str]], list[list], str]:
    """Check semantics before snapshot pins so drift failures name their cause."""
    rows, _ = apply_successors(root, load_csv(csv_data))
    records, script = load_atlas(html_data)
    check(len(records) == len(rows), "Atlas entry count differs from CSV")
    for index, (record, row) in enumerate(zip(records, rows), 1):
        check(isinstance(record, list) and len(record) == 16, f"Atlas row {index}: expected 16 fields")
        check(record[0] == row["Character"], f"Atlas row {index}: identity/order mismatch")
        for offset, axis in enumerate(AXES, 1):
            check(scale.is_score(record[offset]) and record[offset] == scale.parse_score(row[axis]),
                  f"Atlas row {index}: {axis} mismatch")
        check(record[8] == row["Type"], f"Atlas row {index}: description mismatch")
        check(type(record[14]) is int and UNIT_CODES.get(record[14]) == row["Unit"],
              f"Atlas row {index}: unit mismatch")
        for offset in (9, 10):
            check(type(record[offset]) in (int, float) and math.isfinite(record[offset]),
                  f"Atlas row {index}: invalid PCA coordinate")
        for offset, cap in ((11, 8), (12, 10), (13, 12)):
            check(type(record[offset]) is int and 1 <= record[offset] <= cap,
                  f"Atlas row {index}: invalid cluster ID")
        check(type(record[15]) is int and record[15] in (0, 1), f"Atlas row {index}: invalid priority flag")
    return rows, records, script


def check_javascript(script: str) -> None:
    with tempfile.TemporaryDirectory(prefix="pactrih-js-") as directory:
        path = Path(directory) / "atlas.js"
        path.write_text(script, encoding="utf-8", newline="\n")
        try:
            result = subprocess.run(["node", "--check", str(path)], capture_output=True, text=True, check=False)
        except FileNotFoundError as exc:
            raise ValidationError("Node.js is required for the JavaScript syntax check") from exc
        check(result.returncode == 0, f"JavaScript syntax check failed: {result.stderr.strip()}")


def validate_snapshot(root: Path, *, javascript: bool = True) -> dict:
    csv_data = (root / "data/pactrih_scores.csv").read_bytes()
    html_data = (root / "interactive/atlas.html").read_bytes()
    rows, records, script = validate_pair(csv_data, html_data, root=root)
    manifest = json.loads((root / "audits/release_manifest.json").read_text(encoding="utf-8"))
    check(manifest.get("schema") == "pactrih/reviewed-successor/v1", "Unexpected manifest schema")
    check(manifest.get("dataset_version") == DATASET_VERSION and manifest.get("atlas_version") == ATLAS_VERSION,
          "Manifest version differs from reviewed successor")
    check(manifest.get("subject_count") == len(rows) and manifest.get("unit_counts") == COUNTS,
          "Manifest counts differ from dataset")
    check(manifest.get("columns") == COLUMNS, "Manifest schema differs from CSV")
    # The original 100 records remain verbatim, including their encoding history.
    prefix = baseline_prefix(csv_data)
    reconstructed_source = b"\xef\xbb\xbf" + prefix.replace(b"\n", b"\r\n")
    check((len(reconstructed_source), sha256(reconstructed_source)) == SOURCE_CSV_PIN,
          "CSV does not reconstruct the exact supplied v12 source bytes")
    historical = json.loads((root / "audits/source_manifest.json").read_text(encoding="utf-8"))
    check(historical.get("schema") == "pactrih/frozen-import/v1", "Historical import schema changed")
    csv_manifest = historical.get("artifacts", {}).get("data/pactrih_scores.csv", {})
    check((csv_manifest.get("source_bytes"), csv_manifest.get("source_sha256")) == SOURCE_CSV_PIN,
          "Manifest original CSV source pin mismatch")
    import build_atlas
    rebuilt_html, rebuilt_metadata = build_atlas.build(root)
    check(html_data == rebuilt_html, "Atlas differs from deterministic rebuild")
    check((root / "audits/projection_metadata.json").read_bytes() == rebuilt_metadata,
          "Projection metadata differs from deterministic rebuild")
    check(set(PINS) == {"data/pactrih_scores.csv", successors.OVERLAY_PATH, "interactive/atlas.html",
                        "audits/projection_metadata.json", "data/atlas_reference.json", build_atlas.SERIES_FILE},
          "Successor release pins have not been reviewed")
    fingerprints = {}
    for path, (size, digest) in PINS.items():
        data = (root / path).read_bytes()
        check((len(data), sha256(data)) == (size, digest),
              f"Reviewed release changed: {path}; successor review is required")
        source = manifest.get("artifacts", {}).get(path, {})
        check(source.get("bytes") == size and source.get("sha256") == digest,
              f"Manifest pin mismatch: {path}")
        fingerprints[path] = {"bytes": size, "sha256": digest}
    for path, expected in manifest.get("artifacts", {}).items():
        target = (root / path).resolve()
        check(target.is_relative_to(root.resolve()), "Manifest artifact escapes study root")
        data = target.read_bytes()
        check((len(data), sha256(data)) == (expected.get("bytes"), expected.get("sha256")),
              f"Manifest artifact fingerprint mismatch: {path}")
    browser_record = (root / "audits/BROWSER_ACCEPTANCE.md").read_text(encoding="utf-8")
    check(sha256(html_data) in browser_record, "The current atlas has no recorded real-browser check")
    embedding_digest = sha256(json.dumps(records, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
    check(manifest.get("embedding_sha256") == embedding_digest, "Manifest embedding fingerprint mismatch")
    if javascript:
        check_javascript(script)
    return {"result": "PASS", "subjects": len(rows), "unit_counts": COUNTS,
            "parity": "identity/order/PACTRIH/description/unit; derived coordinates exact",
            "projection": "exact deterministic PCA/Ward/template rebuild passed",
            "original_csv_reconstruction": "unchanged 100-row prefix; exact v12 source SHA-256 passed",
            "javascript": "node --check passed" if javascript else "not run",
            "embedding_sha256": embedding_digest, "artifacts": fingerprints}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        print(json.dumps(validate_snapshot(args.root.resolve()), ensure_ascii=False, indent=2))
    except (OSError, ValueError, csv.Error) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
