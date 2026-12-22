"""Half-point scores through parsing, statistics, release and atlas, on synthetic data only."""

import json
import re
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_atlas as builder
import half_point_fixture as fixture
import publish_release as release
import validate_scores as validator

ROOT = Path(__file__).resolve().parents[2]
scale = validator.scale
DOMAIN = ["0", "0.5", "1", "1.5", "2", "2.5", "3", "3.5", "4", "4.5", "5", "5.5", "6", "6.5", "7", "7.5", "8",
          "8.5", "9", "9.5", "10"]


def csv_with(value, axis="P"):
    row = {**dict.fromkeys(validator.AXES, "5"), "Character": "Someone", "Type": "Text", "Unit": "Character",
           "Humane Regard": "5.0", "Moral Structure": "5.0", axis: value}
    if value in DOMAIN:
        means = {key: scale.mean_text(*(scale.parse_score(row[part]) for part in pair))
                 for key, pair in (("Humane Regard", "PA"), ("Moral Structure", "CT"))}
        row.update(means)
    return (",".join(validator.COLUMNS) + "\n").encode() + release.csv_line(row)


def load(data):
    return validator.load_csv(data, expected_count=None, expected_counts=None)


class DomainTests(unittest.TestCase):
    def test_exactly_the_21_values_are_scores_and_keep_their_spelling(self):
        self.assertEqual([str(score) for score in scale.SCORES], DOMAIN)
        self.assertEqual([type(score) for score in scale.SCORES], [int, float] * 10 + [int])
        for text, score in zip(DOMAIN, scale.SCORES):
            self.assertTrue(scale.is_score(score))
            self.assertEqual(scale.parse_score(text), score)
            restored = json.loads(json.dumps(score))
            self.assertEqual((restored, type(restored), json.dumps(restored)), (score, type(score), text))
            self.assertEqual(Fraction(scale.half_units(score), 2), Fraction(text))

    def test_everything_else_is_refused_and_never_rounded(self):
        for value in (0.1, 5.1, 5.25, 5.75, 9.75, 5.0, 0.0, 10.0, -0.5, -1, 10.5, 11, float("nan"), float("inf"),
                      float("-inf"), True, False, None, "5", "5.5", [5]):
            with self.subTest(value=value):
                self.assertFalse(scale.is_score(value))
                with self.assertRaises(ValueError):
                    scale.half_units(value)
        for text in ("", " 5", "5.0", "05", ".5", "5.", "5.50", "5,5", "0.1", "5.25", "9.75", "-1", "10.5", "11",
                     "NaN", "inf", "True", "5e0", "\u0665", 5):
            with self.subTest(text=text), self.assertRaises(ValueError):
                scale.parse_score(text)

    def test_every_axis_of_the_csv_accepts_the_domain_and_refuses_the_rest(self):
        for axis in validator.AXES:
            for text in DOMAIN:
                self.assertEqual(load(csv_with(text, axis))[0][axis], text)
            for text in ("5.25", "9.75", "5.0", "10.5", "-0.5", "NaN", "True"):
                with self.subTest(axis=axis, text=text), self.assertRaisesRegex(validator.ValidationError, f"{axis} must be"):
                    load(csv_with(text, axis))

    def test_a_missing_score_is_not_a_zero(self):
        self.assertEqual(load(csv_with("0"))[0]["P"], "0")
        with self.assertRaisesRegex(validator.ValidationError, "missing, extra, or empty"):
            load(csv_with(""))

    def test_means_keep_quarters(self):
        self.assertEqual([scale.mean_text(*pair) for pair in ((5, 5), (5, 6), (5.5, 6), (5.5, 5.5), (0, 0.5))],
                         ["5.0", "5.5", "5.75", "5.5", "0.25"])
        with self.assertRaisesRegex(validator.ValidationError, "Humane Regard mismatch"):
            load(csv_with("5.5").replace(b"5.25", b"5.3"))


class StatisticsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rows = validator.load_csv((ROOT / "data/pactrih_scores.csv").read_bytes())
        cls.names = [row["Character"] for row in rows]
        cls.vectors = [[scale.parse_score(row[axis]) for axis in validator.AXES] for row in rows]

    def test_halving_a_dataset_halves_the_map_and_quarters_ward_costs(self):
        # Exact scaling holds only if no half is truncated or rounded on the way.
        whole_vectors = [[int(value) for value in row] for row in self.vectors]
        halved = [[scale.SCORES[value] for value in row] for row in whole_vectors]
        self.assertTrue(any(scale.is_half(value) for row in halved for value in row))
        whole_points, whole = builder.pca(whole_vectors)
        points, half = builder.pca(halved)
        for one, two in zip(points, whole_points):
            for a, b in zip(one, two):
                self.assertAlmostEqual(2 * a, b, delta=2e-6)
        for a, b in zip(half["components"], whole["components"]):
            for x, y in zip(a, b):
                self.assertAlmostEqual(x, y, places=9)
        groups, merges = builder.ward_partitions(whole_vectors, self.names)
        half_groups, half_merges = builder.ward_partitions(halved, self.names)
        self.assertEqual(half_groups, groups)
        self.assertEqual([4 * Fraction(*item["sse_increment"]) for item in half_merges],
                         [Fraction(*item["sse_increment"]) for item in merges])

    def test_ward_cost_of_one_half_point_is_exact(self):
        _, merges = builder.ward_partitions([[0] * 7, [0.5, 0, 0, 0, 0, 0, 0], [10] * 7], ["a", "b", "c"], (2,))
        self.assertEqual(merges[0]["sse_increment"], [1, 8])


class ReleaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temporary = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temporary.cleanup)
        cls.addClassCleanup(setattr, validator, "DATASET_VERSION", validator.DATASET_VERSION)
        cls.root = Path(temporary.name) / "study"
        cls.name = fixture.build(cls.root)
        cls.csv = (cls.root / release.CSV_FILE).read_bytes()
        cls.html = (cls.root / release.HTML_FILE).read_bytes()

    def setUp(self):
        # The fixture has one row more than the release this checkout pins.
        any_count = patch.object(validator.load_csv, "__kwdefaults__", {"expected_count": None, "expected_counts": None})
        any_count.start()
        self.addCleanup(any_count.stop)

    def test_scores_and_exact_means_survive_every_published_file(self):
        rows, records, script = validator.validate_pair(self.csv, self.html, root=self.root)
        validator.check_javascript(script)
        current, history = validator.apply_successors(self.root, rows)
        atlas = {record[0]: record for record in records}
        for name, scores, means in ((fixture.NEW, fixture.NEW_SCORES, ("5.75", "5.0")),
                                    (self.name, fixture.CORRECTED_SCORES, ("5.75", "6.25"))):
            row = next(row for row in current if row["Character"] == name)
            self.assertEqual([row[axis] for axis in validator.AXES], [str(value) for value in scores.values()])
            self.assertEqual((row["Humane Regard"], row["Moral Structure"]), means)
            self.assertEqual([(value, type(value)) for value in atlas[name][1:8]],
                             [(value, type(value)) for value in scores.values()])
        self.assertEqual(history[self.name][-1]["scores"], list(fixture.CORRECTED_SCORES.values()))
        self.assertIn("P5.5 A6 C0.5 T9.5 R7 I2.5 H3.5", (self.root / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_every_other_published_score_is_untouched(self):
        original = (ROOT / release.CSV_FILE).read_bytes()
        self.assertTrue(self.csv.startswith(original))
        before = {record[0]: record[1:9] for record in validator.load_atlas((ROOT / release.HTML_FILE).read_bytes())[0]}
        after = {record[0]: record[1:9] for record in validator.load_atlas(self.html)[0]}
        self.assertEqual({name for name in after if after[name] != before.get(name)}, {self.name, fixture.NEW})

    def test_the_release_rebuilds_byte_for_byte(self):
        html, metadata = builder.build(self.root)
        self.assertEqual(html, self.html)
        self.assertEqual(metadata, (self.root / "audits/projection_metadata.json").read_bytes())

    def test_publishing_again_changes_nothing(self):
        self.assertEqual(release.publish(self.root, {}, "2026-12-23"), [])
        self.assertEqual((self.root / release.CSV_FILE).read_bytes(), self.csv)

    def test_the_atlas_shows_quarter_means_without_rounding(self):
        source = re.search(r"^function mean\(v\)\{.*\}$", self.html.decode("utf-8"), re.M)[0]
        shown = subprocess.run(["node", "-e", source + "console.log([5,5.5,5.75,0.25,10].map(mean).join(' '))"],
                               capture_output=True, text=True, check=True).stdout.strip()
        self.assertEqual(shown, "5.0 5.5 5.75 0.25 10.0")
        # The tooltip and the side panel both use it. test_atlas_dom.js checks what they display.
        text = self.html.decode("utf-8")
        self.assertEqual([text.count("mean(d.humane)"), text.count("mean(d.structure)")], [2, 2])

    def test_embedded_scores_outside_the_domain_are_refused(self):
        for value in (5.25, 5.0, True):
            text = self.html.decode("utf-8")
            match = validator.RAW_PATTERN.search(text)
            records = json.loads(match[1])
            records[-1][1] = value
            changed = text[:match.start(1)] + json.dumps(records, ensure_ascii=False) + text[match.end(1):]
            with self.subTest(value=value), self.assertRaisesRegex(validator.ValidationError, "P mismatch"):
                validator.validate_pair(self.csv, changed.encode("utf-8"), root=self.root)


if __name__ == "__main__":
    unittest.main()
