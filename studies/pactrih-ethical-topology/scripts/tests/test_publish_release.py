"""Release-script safeguards: scores come only from assessments and other rows keep their bytes."""

import json
import py_compile
import shutil
import subprocess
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

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=T", "-c", "user.email=t@example.invalid", "-c",
                        "core.autocrlf=false", *args], cwd=self.root.parent, capture_output=True, check=True)

    def publish_base(self):
        self.git("init", "-q", "-b", "main")
        self.git("add", "--", "study")
        self.git("commit", "-qm", "Published study")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")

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

    def test_a_display_change_republishes_the_atlas_without_touching_scores(self):
        before, version = self.snapshot(), validator.DATASET_VERSION
        template = self.root / "scripts/atlas_template.html"
        release.write(template, template.read_text(encoding="utf-8").replace("</h1>", " (display fixture)</h1>"))
        release.republish_atlas(self.root, "2026-12-30")
        files = self.snapshot()
        changed = {path for path in files if files[path] != before[path]}
        self.assertEqual(changed, {release.HTML_FILE, release.VALIDATOR_FILE, release.MANIFEST_FILE})
        self.assertEqual(validator.load_atlas(files[release.HTML_FILE])[0], validator.load_atlas(before[release.HTML_FILE])[0])
        manifest = json.loads(files[release.MANIFEST_FILE])
        self.assertEqual((manifest["dataset_version"], manifest["release_date"]), (version, "2026-12-30"))
        source = files[release.VALIDATOR_FILE].decode("utf-8")
        self.assertEqual(release.set_pins(source, self.root), source)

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

    def test_rebuild_replays_stacked_releases_from_main_after_both_reviews_change(self):
        first = self.correction(self.scores)
        release.publish(self.root, {self.name: "Published"}, "2026-12-19")
        self.publish_base()
        version = int(validator.DATASET_VERSION[1:])
        history = validator.successors.decode(self.overlay.read_bytes())
        changelog = (self.root / "CHANGELOG.md").read_bytes()

        self.append({**assessment(), "record_type": "ASSESSMENT", "assessment_id": "assessment:scoped",
                     "supersedes": None, "relation": "INITIAL"},
                    {"record_type": "TRANSITION", "target_id": "assessment:scoped", "from": "CANDIDATE", "to": "REVIEWED"})
        release.publish(self.root, {NAME: "New"}, "2026-12-20")
        second = self.correction(self.changed, first)
        release.publish(self.root, {self.name: "Proposed"}, "2026-12-21")
        self.assertEqual(validator.DATASET_VERSION, f"v{version + 2}")

        ledger = self.root / "maintenance/assessments/fixture.jsonl"
        records = [json.loads(line) for line in ledger.read_text(encoding="utf-8").splitlines()]
        for record in records:
            if record.get("assessment_id") == second:
                record["axes"]["P"]["score"] = self.scores["P"]
            if record.get("assessment_id") == "assessment:scoped":
                record["axes"]["P"]["score"] = 8
        release.write(ledger, "".join(json.dumps(record) + "\n" for record in records))
        descriptions = {self.name: "Reconfirmed", NAME: "Revised"}
        with self.assertRaisesRegex(validator.ValidationError, "does not supersede"):
            release.publish(self.root, descriptions, "2026-12-22")
        cached = Path(py_compile.compile(str(self.root / release.VALIDATOR_FILE), doraise=True))
        release.publish(self.root, descriptions, "2026-12-22", rebuild_pending=True)
        self.assertFalse(cached.exists())
        files = self.snapshot()
        self.assertEqual(json.loads(files[release.MANIFEST_FILE])["dataset_version"], f"v{version + 1}")
        self.assertTrue(files[release.CSV_FILE].startswith(self.csv))
        rows = validator.load_csv(files[release.CSV_FILE], expected_count=validator.EXPECTED_ROWS + 1, expected_counts=None)
        self.assertEqual((rows[-1]["Character"], rows[-1]["P"]), (NAME, "8"))
        entries = validator.successors.decode(self.overlay.read_bytes())
        self.assertEqual(entries[:-1], history)
        self.assertEqual((entries[-1]["assessment_id"], entries[-1]["scores"]), (second, self.scores))
        atlas, _ = validator.load_atlas(files[release.HTML_FILE])
        self.assertEqual({r[0]: (r[1], r[8]) for r in atlas if r[0] in descriptions},
                         {NAME: (8, "Revised"), self.name: (self.scores["P"], "Reconfirmed")})
        self.assertTrue(files["CHANGELOG.md"].endswith(changelog[changelog.index(b"## "):]))
        self.assertEqual(files["CHANGELOG.md"].count(b"## "), changelog.count(b"## ") + 1)
        source = files[release.VALIDATOR_FILE].decode("utf-8")
        self.assertEqual(release.set_pins(source, self.root), source)
        release.publish(self.root, descriptions, "2026-12-22", rebuild_pending=True)
        self.assertEqual(self.snapshot(), files)

    def test_rebuild_keeps_a_pending_scoped_correction_that_returns_to_the_published_scores(self):
        self.publish_base()
        predecessor = release.reviewed_assessments(self.root)[0]
        name, old = predecessor["csv_character"], predecessor["assessment_id"]
        key = "assessment:scoped-correction"
        self.append({"record_type": "TRANSITION", "target_id": old, "to": "SUPERSEDED"},
                    {**predecessor, "assessment_id": key, "relation": "EVIDENCE_UPDATE", "supersedes": old},
                    {"record_type": "TRANSITION", "target_id": key, "to": "REVIEWED"})
        result = release.publish(self.root, {name: "Reconfirmed"}, "2026-12-22", rebuild_pending=True)
        self.assertEqual([item["name"] for item in result], [name])
        rows = validator.load_csv((self.root / release.CSV_FILE).read_bytes())
        self.assertEqual([r["Type"] for r in rows if r["Character"] == name], ["Reconfirmed"])

    def test_rebuild_rejects_changed_published_ledgers_and_unmerged_main(self):
        self.publish_base()
        before = self.snapshot()
        ledger = next((self.root / "maintenance/assessments").rglob("*.jsonl"))
        ledger.write_bytes(b"\n" + ledger.read_bytes())
        with self.assertRaisesRegex(validator.ValidationError, "published history changed"):
            release.publish(self.root, {}, "2026-12-20", rebuild_pending=True)
        self.git("commit", "--allow-empty", "-qm", "New main")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.git("switch", "--detach", "HEAD^")
        with self.assertRaisesRegex(validator.ValidationError, "merge it into this branch"):
            release.publish(self.root, {}, "2026-12-20", rebuild_pending=True)
        self.assertEqual(self.snapshot(), before)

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
