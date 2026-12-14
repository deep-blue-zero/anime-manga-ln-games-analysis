"""Release-script safeguards: scores come only from assessments and other rows keep their bytes."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import publish_release as release
import validate_scores as validator

ROOT = Path(__file__).resolve().parents[2]
NAME = "New Person (manga, V01–V02)"


def assessment(name=NAME, replaces=None, score=6):
    return {"csv_character": name, "replaces": replaces, "axes": {axis: {"score": score} for axis in validator.AXES}}


class PublishTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = (ROOT / "data/pactrih_scores.csv").read_bytes()
        cls.rows = validator.load_csv(cls.data)

    def test_current_release_publishes_every_reviewed_assessment(self):
        reviewed = release.reviewed_assessments(ROOT)
        self.assertTrue(reviewed)
        self.assertEqual(release.released_csv(self.data, reviewed, {}), (self.data, []))

    def test_a_new_row_is_appended_and_nothing_else_changes(self):
        data, published = release.released_csv(self.data, [assessment()], {NAME: "Keeps promises; asks first"})
        self.assertTrue(data.startswith(self.data))
        self.assertEqual([item["name"] for item in published], [NAME])
        row = validator.load_csv(data, expected_count=None, expected_counts=None)[-1]
        self.assertEqual([row[key] for key in ("Character", "P", "H", "Humane Regard", "Unit")],
                         [NAME, "6", "6", "6.0", "Character"])

    def test_descriptions_are_required_and_must_match(self):
        with self.assertRaisesRegex(validator.ValidationError, "one-line description"):
            release.released_csv(self.data, [assessment()], {})
        with self.assertRaisesRegex(validator.ValidationError, "names nothing to publish"):
            release.released_csv(self.data, [], {"Typo": "Text"})

    def test_a_published_row_changes_only_by_supersession(self):
        imported, scoped = self.rows[0]["Character"], self.rows[validator.BASELINE_ROWS]["Character"]
        for name in (imported, scoped):
            with self.assertRaisesRegex(validator.ValidationError, "does not supersede"):
                release.released_csv(self.data, [assessment(name, score=0)], {name: "Text"})
        with self.assertRaisesRegex(validator.ValidationError, "pinned and cannot be replaced"):
            release.released_csv(self.data, [assessment(replaces=imported)], {NAME: "Text"})
        data, _ = release.released_csv(self.data, [assessment(replaces=scoped)], {NAME: "Text"})
        old, new = self.data.splitlines(), data.splitlines()
        self.assertEqual([i for i, pair in enumerate(zip(old, new)) if pair[0] != pair[1]], [validator.BASELINE_ROWS + 1])
        self.assertEqual(len(old), len(new))

    def test_constants_and_pins_round_trip(self):
        source = (ROOT / release.VALIDATOR_FILE).read_text(encoding="utf-8")
        self.assertEqual(release.set_constants(source, validator.DATASET_VERSION, validator.COUNTS), source)
        self.assertEqual(release.set_pins(source, ROOT), source)


if __name__ == "__main__":
    unittest.main()
