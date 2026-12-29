#!/usr/bin/env python3
"""Deterministic CSV -> standalone atlas successor (Python standard library).

Does not assign scores, change the CSV, or update release acceptance pins.
See README.md for numerical conventions, provenance and review obligations.
"""

from __future__ import annotations

import argparse
import heapq
import json
import math
import re
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

import validate_scores

scale = validate_scores.scale
AXES = list("PACTRIH")
UNIT_CODES = {"Character": 0, "Faction": 1, "Historical Agent": 2}
SOLUTIONS = (8, 10, 12)
COORDINATE_DIGITS = 6
SERIES_FILE = "data/series_index.json"


def rounded(value: float, digits: int = 12) -> float:
    result = round(value, digits)
    return 0.0 if result == 0 else result


def pca(vectors: list[list[int | float]]) -> tuple[list[list[float]], dict]:
    """Centered, unscaled covariance PCA via deterministic Jacobi rotations."""
    count, width = len(vectors), len(AXES)
    if count < 2 or any(len(row) != width for row in vectors):
        raise ValueError("PCA needs at least two seven-axis vectors")
    means = [math.fsum(row[j] for row in vectors) / count for j in range(width)]
    centered = [[value - means[j] for j, value in enumerate(row)] for row in vectors]
    matrix = [[math.fsum(row[i] * row[j] for row in centered) / (count - 1)
               for j in range(width)] for i in range(width)]
    eigenvectors = [[float(i == j) for j in range(width)] for i in range(width)]
    for _ in range(10000):
        # First axis pair wins equal magnitudes; no platform-dependent solver.
        p, q = max(((i, j) for i in range(width) for j in range(i + 1, width)),
                   key=lambda pair: (abs(matrix[pair[0]][pair[1]]), -pair[0], -pair[1]))
        off = matrix[p][q]
        if abs(off) <= 1e-14:
            break
        tau = (matrix[q][q] - matrix[p][p]) / (2 * off)
        tangent = (1 if tau >= 0 else -1) / (abs(tau) + math.sqrt(1 + tau * tau))
        cosine = 1 / math.sqrt(1 + tangent * tangent)
        sine = tangent * cosine
        pp, qq = matrix[p][p], matrix[q][q]
        matrix[p][p], matrix[q][q] = pp - tangent * off, qq + tangent * off
        matrix[p][q] = matrix[q][p] = 0.0
        for k in range(width):
            if k not in (p, q):
                kp, kq = matrix[k][p], matrix[k][q]
                matrix[k][p] = matrix[p][k] = cosine * kp - sine * kq
                matrix[k][q] = matrix[q][k] = sine * kp + cosine * kq
            vp, vq = eigenvectors[k][p], eigenvectors[k][q]
            eigenvectors[k][p] = cosine * vp - sine * vq
            eigenvectors[k][q] = sine * vp + cosine * vq
    else:
        raise ValueError("Jacobi PCA did not converge")
    order = sorted(range(width), key=lambda j: (-matrix[j][j], j))
    values = [max(0.0, matrix[j][j]) for j in order]
    components = []
    for j in order[:2]:
        component = [eigenvectors[i][j] for i in range(width)]
        anchor = max(range(width), key=lambda i: (abs(component[i]), -i))
        if component[anchor] < 0:
            component = [-value for value in component]
        components.append(component)
    total = math.fsum(values)
    ratios = [value / total if total else 0.0 for value in values]
    coordinates = [[rounded(math.fsum(a * b for a, b in zip(row, component)), COORDINATE_DIGITS)
                    for component in components] for row in centered]
    metadata = {
        "method": "sample covariance eigendecomposition; deterministic maximum-pivot Jacobi",
        "axes": AXES, "centered": True, "scaled": False, "axes_inverted": False,
        "means": [rounded(value) for value in means],
        "eigenvalues": [rounded(value) for value in values],
        "components": [[rounded(value) for value in row] for row in components],
        "explained_variance_ratios": [rounded(value) for value in ratios],
        "sign_convention": "largest absolute loading positive; axis-order tie break",
        "coordinate_decimal_places": COORDINATE_DIGITS,
        "metadata_decimal_places": 12,
        "convergence_absolute_off_diagonal": 1e-14,
    }
    return coordinates, metadata


def ward_partitions(vectors: list[list[int | float]], names: list[str],
                    solutions: tuple[int, ...] = SOLUTIONS) -> tuple[dict[int, list[list[int]]], list[dict]]:
    """Ward minimum-SSE merging with exact rational costs and explicit ties."""
    if len(vectors) != len(names) or len(set(names)) != len(names):
        raise ValueError("Ward identities must be unique and match the vectors")
    if not solutions or min(solutions) < 1 or max(solutions) > len(vectors):
        raise ValueError("Invalid Ward cut")
    # Each active value is (members, integer sums of half points, sorted identity tuple).
    active = {i: ([i], tuple(map(scale.half_units, row)), (names[i],)) for i, row in enumerate(vectors)}
    queue = []

    def enqueue(left: int, right: int) -> None:
        if active[right][2] < active[left][2]:
            left, right = right, left
        a, sa, ka = active[left]
        b, sb, kb = active[right]
        na, nb = len(a), len(b)
        # n_a*n_b/(n_a+n_b) * squared centroid distance, exactly. Sums count half
        # points, so squared distances carry a factor of four.
        numerator = sum((nb * x - na * y) ** 2 for x, y in zip(sa, sb))
        cost = Fraction(numerator, 4 * na * nb * (na + nb))
        heapq.heappush(queue, (cost, ka, kb, left, right))

    for i in range(len(vectors)):
        for j in range(i + 1, len(vectors)):
            enqueue(i, j)
    partitions, merges = {}, []
    next_id = len(vectors)
    while len(active) >= min(solutions):
        if len(active) in solutions:
            partitions[len(active)] = [entry[0][:] for entry in sorted(active.values(), key=lambda x: x[2])]
        if len(active) == min(solutions):
            break
        while True:
            cost, _, _, left, right = heapq.heappop(queue)
            if left in active and right in active:
                break
        a, sa, ka = active.pop(left)
        b, sb, kb = active.pop(right)
        members = sorted(a + b)
        active[next_id] = (members, tuple(x + y for x, y in zip(sa, sb)), tuple(sorted(ka + kb)))
        merges.append({"left": left, "right": right, "node": next_id, "size": len(members),
                       "sse_increment": [cost.numerator, cost.denominator]})
        for other in active:
            if other != next_id:
                enqueue(other, next_id)
        next_id += 1
    return partitions, merges


def align_clusters(groups: list[list[int]], names: list[str], reference: dict[str, int]) -> tuple[list[int], dict]:
    """Maximum-overlap one-to-one legacy IDs, lexicographic tie resolution."""
    k = len(groups)
    overlap = [[sum(reference.get(names[i]) == old_id for i in group)
                for old_id in range(1, k + 1)] for group in groups]

    @lru_cache(None)
    def solve(group_index: int, mask: int) -> tuple[int, tuple[int, ...]]:
        if group_index == k:
            return 0, ()
        best = None
        for label in range(k):
            if mask & (1 << label):
                continue
            score, tail = solve(group_index + 1, mask | (1 << label))
            candidate = (score + overlap[group_index][label], (label + 1,) + tail)
            if best is None or candidate[0] > best[0] or (candidate[0] == best[0] and candidate[1] < best[1]):
                best = candidate
        assert best is not None
        return best

    score, assignment = solve(0, 0)
    labels = [0] * len(names)
    for group, label in zip(groups, assignment):
        for member in group:
            labels[member] = label
    changed = [name for name, label in zip(names, labels) if name in reference and reference[name] != label]
    return labels, {"reference_matches": score, "reference_subjects": len(reference),
                    "group_to_legacy_label": list(assignment), "changed_reference_subjects": changed}


def inline_json(value: object) -> str:
    # HTML parses a script end tag before JavaScript parses the string literal.
    embedded = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return embedded.replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


def series_groups(rows: list[dict[str, str]], records: list[dict], index: dict) -> list[list]:
    """Group every subject except historical agents by series title, for display only.

    A series ID recorded in the ledgers wins over the index's hand-assigned one.
    An ID without a title shows as its words, so a new series never blocks a release.
    """
    slugs = dict(index["imported"])
    slugs.update((record["csv_character"], record["profile_id"].split(":", 1)[0]) for record in records
                 if record["record_type"] in {"BASELINE", "ASSESSMENT"} and record.get("profile_id"))
    groups: dict[str, list[int]] = {}
    for position, row in enumerate(rows):
        if row["Unit"] != "Historical Agent":
            slug = slugs.get(row["Character"])
            title = index["titles"].get(slug) or slug.replace("-", " ").title() if slug else "Other"
            groups.setdefault(title, []).append(position)
    return [[title, groups[title]] for title in sorted(groups, key=lambda title: (title.casefold(), title))]


def generate(rows: list[dict[str, str]], reference: dict, template: str,
             history: dict[str, list[dict]] | None = None, series: list[list] | None = None) -> tuple[bytes, dict]:
    """Project the current profiles once. Earlier assessments and series are display-only."""
    names = [row["Character"] for row in rows]
    vectors = [[scale.parse_score(row[axis]) for axis in AXES] for row in rows]
    coordinates, pca_metadata = pca(vectors)
    partitions, merges = ward_partitions(vectors, names)
    anchors = reference["subjects"]
    labels, alignment = {}, {}
    for k in SOLUTIONS:
        old = {entry[0]: entry[{8: 1, 10: 2, 12: 3}[k]] for entry in anchors}
        labels[k], alignment[str(k)] = align_clusters(partitions[k], names, old)
    priority = {entry[0]: entry[4] for entry in anchors}
    raw = [[row["Character"], *vector, row["Type"], *coordinate,
            labels[8][i], labels[10][i], labels[12][i], UNIT_CODES[row["Unit"]], priority.get(row["Character"], 0)]
           for i, (row, vector, coordinate) in enumerate(zip(rows, vectors, coordinates))]
    tokens = {"@@RAW@@": inline_json(raw),
              "@@SERIES@@": inline_json(series or []),
              "@@COUNT@@": str(len(rows)),
              "@@PC1_VARIANCE@@": f"{100 * pca_metadata['explained_variance_ratios'][0]:.1f}",
              "@@PC2_VARIANCE@@": f"{100 * pca_metadata['explained_variance_ratios'][1]:.1f}"}
    # Without a reviewed successor, preserve the accepted atlas byte for byte.
    template = re.sub(r"^@@IF_HISTORY@@\n(.*?)^@@END_HISTORY@@\n", r"\1" if history else "",
                      template, flags=re.MULTILINE | re.DOTALL)
    if history:
        tokens["@@HISTORY@@"] = inline_json(sorted(history.items()))
    token_pattern = re.compile(r"@@[A-Z0-9_]+@@")
    present = set(token_pattern.findall(template))
    if present != set(tokens):
        raise ValueError(f"Unexpected template tokens: missing={set(tokens) - present}, extra={present - set(tokens)}")
    # Substitute once in the original template. Token-looking subject text is
    # data and must never undergo a second round of template expansion.
    template = token_pattern.sub(lambda match: tokens[match.group(0)], template)
    metadata = {"schema": "pactrih/projection/v1", "generator_version": 1,
                "dataset_version": validate_scores.DATASET_VERSION,
                "atlas_version": validate_scores.ATLAS_VERSION, "subjects": len(rows),
                "pca": pca_metadata,
                "ward": {"distance": "Euclidean, raw equally weighted unstandardized seven axes",
                         "objective": "minimum increase in within-cluster sum of squared errors",
                         "cost_arithmetic": "exact fractions of integer sums and member counts",
                         "merge_ties": "lexicographic sorted Unicode subject tuples",
                         "cut_rule": "stop at exactly k active clusters; k = 8, 10, 12",
                         "label_rule": "maximum total overlap with v3 IDs; lexicographically smallest assignment on ties",
                         "palette": "unchanged v3 clusterColors indexed by aligned cluster ID",
                         "alignment": alignment, "merges_through_k8": merges},
                "priority_labels": "v3 flags preserved by exact identity; new subjects default to 0",
                "dependencies": "Python 3.10+ standard library; no NumPy/SciPy required"}
    return template.encode("utf-8"), metadata


def build(root: Path) -> tuple[bytes, bytes]:
    data = (root / "data/pactrih_scores.csv").read_bytes()
    validate_scores.baseline_prefix(data)
    rows = validate_scores.load_csv(data, expected_count=None, expected_counts=None)
    current, history = validate_scores.apply_successors(root, rows)
    reference = json.loads((root / "data/atlas_reference.json").read_text(encoding="utf-8"))
    template = (root / "scripts/atlas_template.html").read_text(encoding="utf-8")
    index = json.loads((root / SERIES_FILE).read_text(encoding="utf-8"))
    series = series_groups(current, validate_scores.publication_records(root), index)
    html, metadata = generate(current, reference, template, history, series)
    return html, (json.dumps(metadata, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--write", action="store_true", help="write generated HTML and projection metadata; never acceptance pins")
    args = parser.parse_args()
    root = args.root.resolve()
    html, metadata = build(root)
    outputs = {"interactive/atlas.html": html, "audits/projection_metadata.json": metadata}
    for name, data in outputs.items():
        path = root / name
        if args.write:
            path.write_bytes(data)
        elif not path.exists() or path.read_bytes() != data:
            print(f"STALE: {name}; run build_atlas.py --write then review the successor")
            return 1
    print(f"PASS: {'generated' if args.write else 'reproduced'} atlas and projection metadata")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
