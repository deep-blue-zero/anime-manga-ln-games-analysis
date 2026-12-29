"""Numerical, legacy-regression and reproducibility checks for the successor."""

import json
import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_atlas as builder
import validate_scores as validator

ROOT = Path(__file__).resolve().parents[2]


class ProjectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        prefix = validator.baseline_prefix((ROOT / "data/pactrih_scores.csv").read_bytes())
        cls.rows = validator.load_csv(prefix, expected_count=100, expected_counts=validator.BASELINE_COUNTS)
        cls.vectors = [[int(row[axis]) for axis in builder.AXES] for row in cls.rows]
        cls.names = [row["Character"] for row in cls.rows]
        cls.reference = json.loads((ROOT / "data/atlas_reference.json").read_text(encoding="utf-8"))

    def test_baseline_pca_reproduces_every_supplied_coordinate_at_v3_precision(self):
        coordinates, _ = builder.pca(self.vectors)
        for name, point, anchor in zip(self.names, coordinates, self.reference["subjects"]):
            self.assertEqual(name, anchor[0])
            for current, historical in zip(point, anchor[5:7]):
                self.assertAlmostEqual(current, historical, delta=0.0000501)

    def test_baseline_all_ward_cuts_reproduce_every_supplied_membership(self):
        partitions, _ = builder.ward_partitions(self.vectors, self.names)
        for k in builder.SOLUTIONS:
            old = {row[0]: row[{8: 1, 10: 2, 12: 3}[k]] for row in self.reference["subjects"]}
            labels, audit = builder.align_clusters(partitions[k], self.names, old)
            self.assertEqual(audit["reference_matches"], 100)
            self.assertEqual(labels, [old[name] for name in self.names])

    def test_eigenvectors_satisfy_covariance_equation_and_orthonormality(self):
        _, metadata = builder.pca(self.vectors)
        means = [sum(row[j] for row in self.vectors) / len(self.vectors) for j in range(7)]
        centered = [[value - means[j] for j, value in enumerate(row)] for row in self.vectors]
        covariance = [[sum(row[i] * row[j] for row in centered) / (len(centered) - 1)
                       for j in range(7)] for i in range(7)]
        for vector, eigenvalue in zip(metadata["components"], metadata["eigenvalues"]):
            self.assertAlmostEqual(sum(x * x for x in vector), 1, places=10)
            for i in range(7):
                self.assertAlmostEqual(sum(covariance[i][j] * vector[j] for j in range(7)),
                                       eigenvalue * vector[i], places=9)
        self.assertAlmostEqual(sum(a * b for a, b in zip(*metadata["components"])), 0, places=10)
        self.assertAlmostEqual(sum(metadata["eigenvalues"]), sum(covariance[i][i] for i in range(7)), places=9)
        self.assertAlmostEqual(sum(metadata["explained_variance_ratios"]), 1, places=10)

    def test_pca_translation_and_zero_variance(self):
        first, _ = builder.pca(self.vectors)
        shifted, _ = builder.pca([[x + 5 for x in row] for row in self.vectors])
        self.assertEqual(first, shifted)
        points, metadata = builder.pca([[1] * 7 for _ in range(3)])
        self.assertEqual(points, [[0.0, 0.0]] * 3)
        self.assertEqual(metadata["explained_variance_ratios"], [0.0] * 7)

    def test_exact_ward_cost_and_tie_rule_are_order_independent(self):
        vectors = [[0] * 7, [2, 0, 0, 0, 0, 0, 0], [10, 0, 0, 0, 0, 0, 0]]
        groups, merges = builder.ward_partitions(vectors, ["a", "b", "c"], (2,))
        self.assertEqual(merges[0]["sse_increment"], [2, 1])
        self.assertEqual(groups[2], [[0, 1], [2]])
        tied = [[0] * 7, [2, 0, 0, 0, 0, 0, 0], [4, 0, 0, 0, 0, 0, 0]]
        names = ["z", "a", "b"]
        groups, _ = builder.ward_partitions(tied, names, (2,))
        order = [2, 0, 1]
        shuffled, _ = builder.ward_partitions([tied[i] for i in order], [names[i] for i in order], (2,))
        normal = sorted(sorted(names[i] for i in group) for group in groups[2])
        reordered = sorted(sorted(names[order[i]] for i in group) for group in shuffled[2])
        self.assertEqual(normal, reordered)
        self.assertIn(["a", "b"], normal)

    def test_matching_tie_uses_lexicographically_smallest_assignment(self):
        labels, audit = builder.align_clusters([[0], [1]], ["x", "y"], {})
        self.assertEqual(labels, [1, 2])
        self.assertEqual(audit["group_to_legacy_label"], [1, 2])

    def test_matching_maximizes_total_overlap_instead_of_greedy_first_group(self):
        names = ["a", "b", "c", "d", "e"]
        old = dict(zip(names, [1, 1, 2, 1, 1]))
        labels, audit = builder.align_clusters([[0, 1, 2], [3, 4]], names, old)
        self.assertEqual(labels, [2, 2, 2, 1, 1])
        self.assertEqual(audit["reference_matches"], 3)

    def test_current_release_build_is_byte_reproducible(self):
        first = builder.build(ROOT)
        second = builder.build(ROOT)
        self.assertEqual(first, second)
        self.assertEqual(first[0], (ROOT / "interactive/atlas.html").read_bytes())
        self.assertEqual(first[1], (ROOT / "audits/projection_metadata.json").read_bytes())

    def test_successor_history_round_trips_without_entering_the_projection(self):
        template = (ROOT / "scripts/atlas_template.html").read_text(encoding="utf-8")
        versions = [
            {"id": "v12", "scores": self.vectors[0], "description": self.rows[0]["Type"]},
            {"id": "assessment:first", "scores": [5] * 7,
             "description": "Earlier </script> @@END_HISTORY@@ \u2028\u2029"},
            {"id": "assessment:second", "scores": [1, 2, 3, 4, 5, 6, 7],
             "description": "Current </script> @@HISTORY@@"},
        ]
        rows = [dict(row) for row in self.rows]
        rows[0].update(zip(builder.AXES, map(str, versions[-1]["scores"])))
        rows[0]["Type"] = versions[-1]["description"]
        html, metadata = builder.generate(rows, self.reference, template, {self.names[0]: versions})
        records, script = validator.load_atlas(html)
        validator.check_javascript(script)
        self.assertEqual(html.count(b"</script>"), 1)
        history, _ = json.JSONDecoder().raw_decode(script.split("const scoreHistory=new Map(", 1)[1])
        self.assertEqual(history, [[self.names[0], versions]])
        self.assertEqual([r[0] for r in records], self.names)
        self.assertTrue(all(len(r) == 16 for r in records))
        self.assertEqual(records[0][1:9], [*versions[-1]["scores"], versions[-1]["description"]])
        vectors = [versions[-1]["scores"], *self.vectors[1:]]
        coordinates, pca = builder.pca(vectors)
        self.assertEqual([r[9:11] for r in records], coordinates)
        self.assertEqual(metadata["pca"], pca)
        partitions, merges = builder.ward_partitions(vectors, self.names)
        self.assertEqual(metadata["ward"]["merges_through_k8"], merges)
        for offset, k in enumerate(builder.SOLUTIONS, 11):
            for members in partitions[k]:
                self.assertEqual(len({records[i][offset] for i in members}), 1)

    def test_every_subject_except_historical_agents_has_one_titled_series(self):
        index = json.loads((ROOT / builder.SERIES_FILE).read_text(encoding="utf-8"))
        rows = validator.load_csv((ROOT / "data/pactrih_scores.csv").read_bytes())
        groups = builder.series_groups(rows, validator.publication_records(ROOT), index)
        members = [position for _, positions in groups for position in positions]
        self.assertEqual(sorted(members), [i for i, row in enumerate(rows) if row["Unit"] != "Historical Agent"])
        self.assertNotIn("Other", dict(groups))
        names = {row["Character"] for row in rows[:validator.BASELINE_ROWS]}
        self.assertLessEqual(set(index["imported"]), names)
        self.assertLessEqual(set(index["imported"].values()), set(index["titles"]))
        script = validator.load_atlas((ROOT / "interactive/atlas.html").read_bytes())[1]
        self.assertEqual(json.JSONDecoder().raw_decode(script.split("const seriesList=", 1)[1])[0], groups)

    def test_ledger_series_wins_and_an_unknown_series_never_blocks_a_release(self):
        rows = [{"Character": name, "Unit": unit} for name, unit in
                (("A", "Character"), ("B", "Character"), ("C", "Faction"), ("D", "Historical Agent"), ("E", "Character"))]
        records = [{"record_type": "BASELINE", "csv_character": "A", "profile_id": "first-series:a@tv~x"},
                   {"record_type": "ASSESSMENT", "csv_character": "B", "profile_id": "new-series:b@tv~x"},
                   {"record_type": "BASELINE", "csv_character": "C", "profile_id": None}]
        index = {"titles": {"first-series": "First!"}, "imported": {"A": "other-series", "C": "first-series"}}
        self.assertEqual(builder.series_groups(rows, records, index), [["First!", [0, 2]], ["New Series", [1]], ["Other", [4]]])

    def test_embedded_text_round_trips_script_tags_and_template_tokens(self):
        template = (ROOT / "scripts/atlas_template.html").read_text(encoding="utf-8")
        for text in ("literal </script> marker", "literal @@COUNT@@ placeholder", "literal @@OTHER@@ placeholder"):
            with self.subTest(text=text):
                rows = [dict(row) for row in self.rows]
                rows[0]["Type"] = text
                html, _ = builder.generate(rows, self.reference, template)
                records, script = validator.load_atlas(html)
                self.assertEqual(records[0][8], text)
                validator.check_javascript(script)


if __name__ == "__main__":
    unittest.main()
