"""Release-script safeguards: scores come only from assessments and other rows keep their bytes."""

import json
import shutil
import sys
import tempfile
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


class InheritedPublishTests(unittest.TestCase):
    """Exercise the full publisher with synthetic ledger events in a disposable study."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(setattr, validator, "DATASET_VERSION", validator.DATASET_VERSION)
        self.root = shutil.copytree(ROOT, Path(temp.name) / "study", ignore=shutil.ignore_patterns("__pycache__"))
        self.overlay = self.root / validator.successors.OVERLAY_PATH
        self.csv = (self.root / release.CSV_FILE).read_bytes()
        records = validator.publication_records(self.root)
        touched = {r["target_id"] for r in records if r["record_type"] == "TRANSITION"}
        self.base = next(r for r in records if r["record_type"] == "BASELINE" and r["provenance_release"] == "v12"
                         and r["profile_id"] and r["baseline_id"] not in touched)
        self.name = self.base["csv_character"]
        row = next(r for r in validator.load_csv(self.csv) if r["Character"] == self.name)
        self.scores = {axis: int(row[axis]) for axis in validator.AXES}
        self.changed = {**self.scores, "P": (self.scores["P"] + 1) % 11}

    def append(self, *records):
        path = self.root / "maintenance/assessments/fixture.jsonl"
        with path.open("a", encoding="utf-8", newline="\n") as ledger:
            for record in records:
                ledger.write(json.dumps(record) + "\n")

    def correction(self, scores, previous=None, *, retire=True):
        key = f"assessment:{self.base['profile_id']}.r{2 if previous else 1}"
        predecessor = previous or self.base["baseline_id"]
        self.append(
            {"record_type": "TRANSITION", "target_id": predecessor, "from": "REVIEWED" if previous else "INHERITED",
             "to": "REASSESSMENT_REQUIRED"},
            {"record_type": "ASSESSMENT", "assessment_id": key, "supersedes": predecessor,
             "profile_id": self.base["profile_id"], "analysis_subject_id": self.base["analysis_subject_id"],
             "relation": "EVIDENCE_UPDATE", "csv_character": self.name,
             "axes": {axis: {"score": score} for axis, score in scores.items()}},
            {"record_type": "TRANSITION", "target_id": key, "from": "CANDIDATE", "to": "REVIEWED"})
        if retire:
            self.append({"record_type": "TRANSITION", "target_id": predecessor, "from": "REASSESSMENT_REQUIRED",
                         "to": "SUPERSEDED", "cites": [key]})
        return key

    def snapshot(self):
        paths = [*validator.PINS, release.VALIDATOR_FILE, release.MANIFEST_FILE, "CHANGELOG.md"]
        return {path: (self.root / path).read_bytes() for path in paths}

    def test_unchanged_review_then_repeated_correction_preserves_history_and_is_idempotent(self):
        first = self.correction(self.scores)
        original = validator.successors.decode(self.overlay.read_bytes())
        version = int(validator.DATASET_VERSION[1:])
        result = release.publish(self.root, {self.name: "Reconfirmed"}, "2026-12-20")
        self.assertEqual(result, [{"name": self.name, "scores": self.scores}])
        history = validator.successors.decode(self.overlay.read_bytes())
        self.assertEqual(history, original + [{"baseline_id": self.base["baseline_id"],
                         "predecessor_id": self.base["baseline_id"], "assessment_id": first,
                         "csv_character": self.name, "scores": self.scores, "description": "Reconfirmed"}])
        self.assertEqual((self.root / release.CSV_FILE).read_bytes(), self.csv)
        second = self.correction(self.changed, first)
        release.publish(self.root, {self.name: "Revised"}, "2026-12-21")
        current = validator.successors.decode(self.overlay.read_bytes())
        self.assertEqual(current[:-1], history)
        self.assertEqual((current[-1]["predecessor_id"], current[-1]["assessment_id"]), (first, second))
        files = self.snapshot()
        self.assertEqual(files[release.CSV_FILE], self.csv)
        _, atlas, _ = validator.validate_pair(self.csv, files[release.HTML_FILE], root=self.root)
        self.assertEqual([r[1:9] for r in atlas if r[0] == self.name], [[*self.changed.values(), "Revised"]])
        manifest = json.loads(files[release.MANIFEST_FILE])
        self.assertEqual(manifest["dataset_version"], f"v{version + 2}")
        self.assertEqual(manifest["subject_count"], validator.EXPECTED_ROWS)
        self.assertEqual(manifest["artifacts"][validator.successors.OVERLAY_PATH],
                         {"bytes": self.overlay.stat().st_size, "sha256": validator.sha256(self.overlay.read_bytes())})
        source = files[release.VALIDATOR_FILE].decode("utf-8")
        self.assertEqual(release.set_pins(source, self.root), source)
        self.assertEqual(release.released_csv(self.csv, release.reviewed_assessments(self.root), {}), (self.csv, []))
        self.assertEqual(release.publish(self.root, {}, "2026-12-22"), [])
        with self.assertRaisesRegex(validator.ValidationError, "names nothing to publish"):
            release.publish(self.root, {self.name: "Overwrite"}, "2026-12-22")
        self.append({"record_type": "TRANSITION", "target_id": second,
                     "from": "REVIEWED", "to": "REASSESSMENT_REQUIRED"})
        self.assertEqual(release.publish(self.root, {}, "2026-12-23"), [])
        self.assertEqual(self.snapshot(), files)

    def test_mixed_release_appends_only_the_new_scoped_row(self):
        self.correction(self.changed)
        self.append({**assessment(), "record_type": "ASSESSMENT", "assessment_id": "assessment:scoped",
                     "supersedes": None, "relation": "INITIAL"},
                    {"record_type": "TRANSITION", "target_id": "assessment:scoped", "from": "CANDIDATE", "to": "REVIEWED"})
        descriptions = {self.name: "Revised", NAME: "New"}
        result = release.publish(self.root, descriptions, "2026-12-20")
        self.assertCountEqual([item["name"] for item in result], descriptions)
        data, _ = release.released_csv(self.csv, [assessment()], {NAME: "New"})
        self.assertEqual((self.root / release.CSV_FILE).read_bytes(), data)
        atlas, _ = validator.load_atlas((self.root / release.HTML_FILE).read_bytes())
        self.assertEqual(len(atlas), validator.EXPECTED_ROWS + 1)
        self.assertEqual({r[0]: r[8] for r in atlas if r[0] in descriptions}, descriptions)

    def test_explicit_description_and_reciprocal_retirement_required_before_writing(self):
        key = self.correction(self.scores, retire=False)
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, "SUPERSEDED"):
            release.publish(self.root, {self.name: "Reconfirmed"}, "2026-12-20")
        self.append({"record_type": "TRANSITION", "target_id": self.base["baseline_id"],
                     "from": "REASSESSMENT_REQUIRED", "to": "SUPERSEDED", "cites": [key]})
        for types in ({}, {self.name: "  "}, {self.name: "one\ntwo"}, {self.name: "trailing\n"}):
            with self.subTest(types=types), self.assertRaisesRegex(validator.ValidationError, "one-line description"):
                release.publish(self.root, types, "2026-12-20")
        self.assertEqual(self.snapshot(), before)


if __name__ == "__main__":
    unittest.main()
