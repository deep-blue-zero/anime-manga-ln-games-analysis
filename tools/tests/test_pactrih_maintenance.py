"""Tests for the PACTRIH maintenance ledgers: sequence, evidence binding and refusals."""

from __future__ import annotations

import copy
import datetime as dt
import hashlib
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import pactrih_maintenance as pm  # noqa: E402
from character_index_core import DomainError, GitSnapshot, schema_errors  # noqa: E402

SUBJECT = "series-a:person@manga"
PROFILE = SUBJECT + "~whole-run"
READING = "series/series-a/READING.md"
LEDGER = "series/series-a/LEDGER.md"
FRONT = "---\nstatus: {status}\nsupersedes: []\nsuperseded_by: []\ndo_not_use_as_current_authority: {veto}\n---\n"
TEXT = FRONT.format(status="canonical", veto="false") + "# Reading\n\n## Kept promise\n\nShe keeps it.\n\n## Other\n\nUnrelated.\n"
CSV_HEADER = "Character,P,A,C,T,R,I,H,Type,Humane Regard,Moral Structure,Unit\n"
CSV_ROW = "Old Person,5,5,5,5,5,5,5,Type,5.0,5.0,Character\n"
POLICY = {
    "schema": pm.POLICY_SCHEMA, "operating_phase": "PILOT", "pilot_acceptance_record": None,
    "workload": {"new_screenings_per_run": 5, "new_assessments_per_run": 2, "new_assessments_per_pr": 2,
                 "calibration_interval_days": 7},
}
PROTOCOL = "# Protocol\n\nMethod version: `{}`. Records cite this string.\n"
BASELINE = {
    "record_type": "BASELINE", "schema_version": "1", "baseline_id": "baseline:old-person",
    "csv_character": "Old Person", "provenance_release": "v12", "profile_id": None, "analysis_subject_id": None,
    "binding_status": "UNBOUND", "binding_note": "No recorded basis.", "basis_commit": None, "evidence": [],
    "evidence_set_sha256": None,
}


def context(name: str, family: str = "Family A") -> dict:
    return {"context_id": name, "model_family": family, "configuration": "NOT_OBSERVABLE",
            "context_description": "Test context."}


def deferred(record: dict, disposition: str = "PARTIALLY_SUPPORTED") -> dict:
    """The same screening with T unsupported."""
    record["axes"]["T"]["sufficiency"] = "INSUFFICIENT"
    record["deferral"] = {"reason": "No reading of T.", "triggers": [{"condition": "New volume.", "paths": [LEDGER]}]}
    record["disposition"] = record["review"]["adopted_disposition"] = disposition
    return record


def git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-c", "user.name=T", "-c", "user.email=t@example.invalid", "-c", "core.autocrlf=false", *args],
        cwd=root, check=True, capture_output=True, text=True, encoding="utf-8").stdout.strip()


class PactrihCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporary = tempfile.TemporaryDirectory()
        cls.root = Path(cls.temporary.name)
        git(cls.root, "init", "-q", "-b", "main")
        for path in sorted(set(pm.SCHEMA_PATHS.values())):
            cls.put(path, (ROOT / path).read_bytes())
        cls.put(pm.POLICY_PATH, json.dumps(POLICY))
        cls.put(pm.PROTOCOL_PATH, PROTOCOL.format("PACTRIH-ASSESSMENT-1.0"))
        cls.put(READING, TEXT)
        cls.put(LEDGER, TEXT)
        cls.put(pm.CSV_PATH, CSV_HEADER + CSV_ROW)
        cls.first = cls.commit("evidence")
        cls.put(pm.BASELINE_PATH, json.dumps(BASELINE) + "\n")
        cls.publish_overlay([], version="v20")
        cls.put(pm.EXERCISES_PATH, "")
        cls.put(pm.ANCHOR_BANK_PATH, json.dumps({"anchors": [
            {"csv_character": "Old Person", "configuration": "MIDDLE", "pattern": {"C": ">=5"}, "blind_ready": False}]}))
        cls.put(pm.CHECKPOINT_PATH, json.dumps({"schema": "pactrih/checkpoint/v1", "reviewed_main_sha": cls.first,
                                                "updated_on": "2026-12-14", "open_leads": []}))
        cls.base = cls.commit("baseline")
        cls.schemas = pm.load_schemas(lambda path: (cls.root / path).read_bytes())

    @classmethod
    def tearDownClass(cls):
        cls.temporary.cleanup()

    @classmethod
    def put(cls, path: str, data) -> None:
        target = cls.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))

    @classmethod
    def publish_overlay(cls, entries, version="v21"):
        data = pm.successors.encode(entries)
        cls.put(pm.OVERLAY_PATH, data)
        cls.put(pm.RELEASE_MANIFEST_PATH, json.dumps({"dataset_version": version, "artifacts": {
            pm.successors.OVERLAY_PATH: {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}}}))

    @classmethod
    def commit(cls, message: str) -> str:
        git(cls.root, "add", "-A")
        git(cls.root, "commit", "-q", "--allow-empty", "-m", message)
        return git(cls.root, "rev-parse", "HEAD")

    def setUp(self):
        git(self.root, "reset", "-q", "--hard", self.base)
        git(self.root, "clean", "-fdq")

    def evidence(self, commit=None, anchor="kept-promise"):
        snapshot = GitSnapshot.from_commit(self.root, commit or self.first, paths={READING})
        return pm.bind_evidence(snapshot, [
            {"evidence_id": "e01", "role": "SEQUENTIAL_READING", "repository_path": READING, "anchor": anchor}])

    def screening(self, **changes):
        evidence = self.evidence()
        cite = [{"evidence_id": "e01", "finding": "Keeps a costly promise in chapter two."}]
        record = {
            "record_type": "SCREENING", "schema_version": "1", "screening_id": "screening:person-1",
            "profile_id": PROFILE, "analysis_subject_id": SUBJECT, "display_name": "Person",
            "discovery_status": "INCLUDED", "analysis_unit": "INDIVIDUAL_FICTIONAL_CHARACTER",
            "continuity": "Manga", "medium": "Manga", "temporal_scope": "Volumes 1-3", "assessed_on": "2026-12-14",
            "basis_commit": self.first, "methodology_version": "PACTRIH-ASSESSMENT-1.0", "evidence": evidence,
            "evidence_set_sha256": pm.evidence_digest(PROFILE, evidence),
            "gates": {gate: {"finding": "PASS", "basis": "Definite."} for gate in ("E1", "E2", "E3", "E4", "E5")},
            "axes": {axis: {"sufficiency": "SUFFICIENT", "supporting": cite, "contrary": [],
                            "diagnostic_limits": "One volume.", "untested_circumstances": "Extremes."}
                     for axis in pm.AXES},
            "competing_interpretations": [], "limits": [], "qualitative_findings": "Keeps promises.",
            "disposition": "ELIGIBLE", "deferral": None,
            "review": {"screener_disposition": "ELIGIBLE", "reviewer_disposition": "ELIGIBLE",
                       "adopted_disposition": "ELIGIBLE", "admission_challenges": [], "deferral_challenges": [],
                       "reconciliation": "Both agree."},
            "execution": {"screener": context("screener"), "reviewer": context("reviewer")},
            "distinct_from": [], "supersedes_screening_id": None,
        }
        record.update(changes)
        return record

    def assessment(self, **changes):
        evidence = self.evidence()
        cite = [{"evidence_id": "e01", "finding": "Keeps a costly promise in chapter two."}]
        blind = {axis: {"score": 6, "rationale": "Reason.", "confidence": "MODERATE"} for axis in pm.AXES}
        record = {
            "record_type": "ASSESSMENT", "schema_version": "1", "assessment_id": "assessment:person-1",
            "profile_id": PROFILE, "analysis_subject_id": SUBJECT, "csv_character": "Person (manga)",
            "screening_id": "screening:person-1", "relation": "INITIAL", "supersedes": None, "continuity": "Manga",
            "temporal_scope": "Volumes 1-3", "assessed_on": "2026-12-14",
            "methodology_version": "PACTRIH-ASSESSMENT-1.0", "basis_commit": self.first, "evidence": evidence,
            "evidence_set_sha256": pm.evidence_digest(PROFILE, evidence),
            "axes": {axis: {"score": 6, "rationale": "Reason.", "supporting": cite, "contrary": [],
                            "alternative": {"score": 7, "reason_not_adopted": "Thin."}, "confidence": "MODERATE",
                            "limits": "One volume.", "anchor_comparison": "Near the middle anchor."}
                     for axis in pm.AXES},
            "independent": {"principal": blind, "critic": copy.deepcopy(blind)},
            "reconciliation": {"summary": "Agreed.", "axes": {}, "eligibility_reconsidered": "Still supported."},
            "execution": {"principal": context("principal"), "critic": context("critic"),
                          "integrator": context("integrator"), "independence_class": "SAME_MODEL_FAMILY",
                          "critic_blinding": "Saw only the packet."},
            "limits": ["One volume."],
        }
        record.update(changes)
        return record

    def transition(self, target, before, after, cites=(), number=1, decision=None):
        return {"record_type": "TRANSITION", "schema_version": "1", "transition_id": f"transition:person-{number}",
                "analysis_subject_id": SUBJECT, "target_id": target, "recorded_on": "2026-12-14", "from": before,
                "to": after, "reason": "Stated reason.", "cites": list(cites), "decision_record": decision}

    def review(self, target, conclusion="REASSESSMENT_REQUIRED", number=1):
        evidence = self.evidence()
        return {"record_type": "EVIDENCE_REVIEW", "schema_version": "1", "review_id": f"review:person-{number}",
                "profile_id": PROFILE, "analysis_subject_id": SUBJECT, "target_id": target,
                "reviewed_on": "2026-12-14", "methodology_version": "PACTRIH-ASSESSMENT-1.0",
                "basis_commit": self.first, "evidence": evidence,
                "evidence_set_sha256": pm.evidence_digest(PROFILE, evidence), "evidence_difference": "A correction.",
                "axis_effects": {"C": "The promise was coerced."}, "critic_finding": "Agrees.",
                "conclusion": conclusion, "rationale": "Reason.",
                "execution": {"reviewer": context("review-1"), "critic": context("review-2")}}

    def problems(self, *records, policy=None):
        rows = [(pm.partition_path(record), index, record)
                for index, record in enumerate([BASELINE, *records], 1)]
        failures = []
        for path, line, record in rows:
            failures.extend(schema_errors(record, self.schemas[record["record_type"]], path, line_number=line))
        return failures or pm.sequence_errors(pm.Ledgers(rows), policy or POLICY)

    def refuse(self, text, *records, policy=None):
        self.assertRegex("\n".join(self.problems(*records, policy=policy)), text)


class SequenceTests(PactrihCase):
    def test_complete_candidate_is_accepted(self):
        self.assertEqual(self.problems(self.screening(), self.assessment()), [])

    def test_unsupported_axis_blocks_eligibility_and_scoring(self):
        screening = self.screening()
        screening["axes"]["T"]["sufficiency"] = "INSUFFICIENT"
        self.refuse("unsupported axes T", screening)
        screening.update(disposition="PARTIALLY_SUPPORTED", deferral={
            "reason": "No test of T.", "triggers": [{"condition": "New volume.", "paths": [LEDGER]}]})
        screening["review"]["adopted_disposition"] = "PARTIALLY_SUPPORTED"
        self.assertEqual(self.problems(screening), [])
        self.refuse("must not be scored", screening, self.assessment())

    def test_scoring_needs_a_screening_and_every_axis(self):
        self.refuse("no recorded screening", self.assessment())
        assessment = self.assessment()
        del assessment["axes"]["H"]
        self.refuse("lacks a required property", self.screening(), assessment)

    def test_invalid_scores_are_rejected(self):
        for value in (11, -1, 6.5, "6", True, None):
            with self.subTest(value=value):
                assessment = self.assessment()
                assessment["axes"]["P"]["score"] = value
                self.assertTrue(self.problems(self.screening(), assessment))

    def test_screening_cannot_carry_a_score(self):
        for text in ("Suggests P=8.", "A clear 8/10.", "Would score about 7."):
            with self.subTest(text=text):
                self.refuse("must not propose", self.screening(limits=[text]))
        self.assertEqual(self.problems(self.screening(competing_interpretations=["Episode 8 scene 3 reads both ways."])), [])

    def test_eligible_with_limits_must_state_them(self):
        screening = self.screening(disposition="ELIGIBLE_WITH_LIMITS")
        screening["review"]["adopted_disposition"] = "ELIGIBLE_WITH_LIMITS"
        self.refuse("must state its limits", screening)

    def test_independent_contexts_are_required(self):
        same = self.screening(execution={"screener": context("same"), "reviewer": context("same")})
        self.refuse("not an independent context", same)
        assessment = self.assessment()
        assessment["execution"]["critic"] = context("principal")
        self.refuse("separate contexts", self.screening(), assessment)
        assessment["execution"]["critic"] = context("screener")
        self.refuse("screening context must not also score", self.screening(), assessment)

    def test_one_model_family_is_not_cross_provider_review(self):
        assessment = self.assessment()
        assessment["execution"]["independence_class"] = "DIFFERENT_MODEL_FAMILIES"
        self.refuse("SAME_MODEL_FAMILY", self.screening(), assessment)

    def test_disagreement_needs_a_resolution_and_limits_confidence(self):
        assessment = self.assessment()
        assessment["independent"]["critic"]["C"]["score"] = 3
        self.refuse("C: independent or adopted scores differ", self.screening(), assessment)
        assessment["reconciliation"]["axes"]["C"] = "The promise in chapter two decides it."
        self.assertEqual(self.problems(self.screening(), assessment), [])
        assessment["axes"]["C"]["confidence"] = "HIGH"
        self.refuse("cannot carry HIGH confidence", self.screening(), assessment)

    def test_routing_records_cannot_support_an_axis(self):
        evidence = [{**self.evidence()[0], "role": "ROUTING"}]
        self.refuse("beyond a routing record", self.screening(
            evidence=evidence, evidence_set_sha256=pm.evidence_digest(PROFILE, evidence)))

    def test_ambiguous_identity_is_rejected(self):
        self.refuse("not a profile of", self.screening(analysis_subject_id="series-a:other@manga"))
        self.assertTrue(self.problems(self.screening(analysis_subject_id="series-a:person")))
        self.assertTrue(self.problems(self.screening(analysis_unit="Faction")))

    def test_a_second_profile_must_explain_the_first(self):
        first, other = self.screening(), PROFILE + "-late"
        second = self.screening(screening_id="screening:person-2", profile_id=other,
                                evidence_set_sha256=pm.evidence_digest(other, self.evidence()))
        self.refuse("distinct_from must explain", first, second)
        second["distinct_from"] = [{"record_id": "screening:person-1", "distinction": "Later period."}]
        self.assertEqual(self.problems(first, second), [])

    def test_duplicates_are_rejected(self):
        self.refuse("must supersede the current screening", self.screening(),
                    self.screening(screening_id="screening:person-2"))
        self.refuse("duplicate assessment", self.screening(), self.assessment(),
                    self.assessment(assessment_id="assessment:person-2", csv_character="Other"))
        self.refuse("duplicate record id", self.screening(), self.screening())
        self.refuse("already names", self.screening(), self.assessment(csv_character="Old Person"))

    def test_own_outputs_are_never_evidence(self):
        evidence = [{**self.evidence()[0], "repository_path": pm.STUDY_ROOT + "audits/DOSSIER.md"}]
        self.refuse("never evidence", self.screening(
            evidence=evidence, evidence_set_sha256=pm.evidence_digest(PROFILE, evidence)))

    def test_studies_of_real_people_are_neither_evidence_nor_leads(self):
        excluded = "studies/historical-ethical-agents/subjects/person/05_MONOGRAPH.md"
        scanned = "studies/other-study/person/05_MONOGRAPH.md"
        evidence = [{**self.evidence()[0], "repository_path": excluded}]
        self.refuse("real people", self.screening(
            evidence=evidence, evidence_set_sha256=pm.evidence_digest(PROFILE, evidence)))
        for path in (excluded, scanned):
            self.put(path, TEXT)
        commit = self.commit("two studies")

        class Unenrolled(pm.State):
            def discovery_at(self, _commit):
                return {}

        self.assertEqual(pm.unenrolled_leads(Unenrolled(self.root, commit), self.base), [scanned])


class LifecycleTests(PactrihCase):
    target = "assessment:person-1"

    def accepted(self):
        return {**POLICY, "operating_phase": "ROUTINE", "pilot_acceptance_record": "governance/reports/A.md"}

    def test_a_score_needs_the_routine_phase_and_its_control(self):
        move = self.transition(self.target, "CANDIDATE", "REVIEWED", decision=pm.POLICY_PATH)
        records = (self.screening(), self.assessment(), move)
        self.refuse("requires the ROUTINE phase", *records)
        self.assertEqual(self.problems(*records, policy=self.accepted()), [])
        self.refuse("decision record", *records[:2], {**move, "decision_record": "a comment"}, policy=self.accepted())

    def test_reassessment_must_cite_a_material_review(self):
        move = self.transition(self.target, "CANDIDATE", "REASSESSMENT_REQUIRED", ["review:person-1"])
        base = (self.screening(), self.assessment())
        self.refuse("must cite the review", *base, self.review(self.target, "NO_MATERIAL_EFFECT"), move)
        self.assertEqual(self.problems(*base, self.review(self.target), move), [])

    def test_candidate_never_retires_accepted_authority(self):
        records = [self.screening(), self.assessment(),
                   self.transition(self.target, "CANDIDATE", "REVIEWED", decision=pm.POLICY_PATH),
                   self.review(self.target),
                   self.transition(self.target, "REVIEWED", "REASSESSMENT_REQUIRED", ["review:person-1"], 2),
                   self.screening(screening_id="screening:person-2", supersedes_screening_id="screening:person-1"),
                   self.assessment(assessment_id="assessment:person-2", supersedes=self.target,
                                   screening_id="screening:person-2", relation="EVIDENCE_UPDATE"),
                   self.transition(self.target, "REASSESSMENT_REQUIRED", "SUPERSEDED", ["assessment:person-2"], 3)]
        self.refuse("a candidate never retires", *records, policy=self.accepted())
        promote = self.transition("assessment:person-2", "CANDIDATE", "REVIEWED", (), 4, pm.POLICY_PATH)
        self.assertEqual(self.problems(*records[:-1], promote, records[-1], policy=self.accepted()), [])

    def test_invalid_transitions_are_rejected(self):
        self.refuse("not a lifecycle transition", self.screening(), self.assessment(),
                    self.transition(self.target, "CANDIDATE", "INHERITED"))
        self.refuse("is CANDIDATE, not REVIEWED", self.screening(), self.assessment(),
                    self.transition(self.target, "REVIEWED", "SUPERSEDED"))

    def test_canonical_rows_need_acceptance(self):
        rows = [(pm.partition_path(record), 1, record) for record in (BASELINE, self.screening(), self.assessment())]
        scores = pm.load_scores((CSV_HEADER + CSV_ROW + CSV_ROW.replace("Old Person", "Person (manga)")).encode())
        self.assertIn("no baseline record or REVIEWED assessment", "\n".join(pm.admission_errors(pm.Ledgers(rows), scores)))
        move = self.transition(self.target, "CANDIDATE", "REVIEWED", decision=pm.POLICY_PATH)
        rows.append((pm.partition_path(move), 2, move))
        self.assertIn("differs from its REVIEWED", "\n".join(pm.admission_errors(pm.Ledgers(rows), scores)))
        scores["Person (manga)"].update({axis: "6" for axis in pm.AXES})
        self.assertEqual(pm.admission_errors(pm.Ledgers(rows), scores), [])
        del scores["Old Person"]
        self.assertIn("is missing", "\n".join(pm.admission_errors(pm.Ledgers(rows), scores)))


class EvidenceTests(PactrihCase):
    def change(self, path, text):
        self.put(path, text)
        return self.commit("change")

    def changes(self, commit, evidence=None):
        prefixes = ("series/",)
        basis, current = (GitSnapshot.from_commit(self.root, sha, paths=(), prefixes=prefixes) for sha in (self.first, commit))
        return [item["change"] for item in pm.evidence_changes(
            evidence or self.evidence(), basis, current, pm.AuthorityGraph(basis), pm.AuthorityGraph(current))]

    def test_change_outside_the_cited_section_is_distinguished(self):
        self.assertEqual(self.changes(self.change(READING, TEXT.replace("Unrelated", "Edited"))), ["CITED_SECTION_UNCHANGED"])
        self.assertEqual(self.changes(self.change(READING, TEXT.replace("keeps it", "breaks it"))), ["CITED_SECTION_CHANGED"])
        self.assertEqual(self.changes(self.change(READING, TEXT.replace("Kept promise", "Renamed"))), ["ANCHOR_MISSING"])

    def test_lost_authority_and_removal_are_reported(self):
        retired = TEXT.replace("do_not_use_as_current_authority: false", "do_not_use_as_current_authority: true")
        self.assertIn("AUTHORITY_CHANGED", self.changes(self.change(READING, retired)))
        (self.root / READING).unlink()
        self.assertEqual(self.changes(self.commit("remove")), ["MISSING"])

    def test_digest_binds_profile_evidence_and_bytes(self):
        evidence = self.evidence()
        digest = pm.evidence_digest(PROFILE, evidence)
        self.assertNotEqual(digest, pm.evidence_digest(PROFILE + "-x", evidence))
        self.assertNotEqual(digest, pm.evidence_digest(PROFILE, [{**evidence[0], "artifact_sha256": "0" * 64}]))
        self.assertEqual(digest, pm.evidence_digest(PROFILE, [dict(reversed(list(evidence[0].items())))]))
        self.refuse("evidence_set_sha256", self.screening(evidence_set_sha256="0" * 64))

    def test_append_is_idempotent_and_detects_midrun_change(self):
        record = self.screening()
        self.assertIn("appended", pm.append_record(self.root, record, self.base))
        path = self.root / pm.partition_path(record)
        before = path.read_bytes()
        self.assertIn("already recorded", pm.append_record(self.root, record, self.base))
        self.assertEqual(path.read_bytes(), before)
        with self.assertRaisesRegex(DomainError, "different content"):
            pm.append_record(self.root, {**record, "medium": "Anime"}, self.base)
        path.unlink()
        moved = self.change(READING, TEXT.replace("keeps it", "breaks it"))
        with self.assertRaisesRegex(DomainError, "evidence changed during the run"):
            pm.append_record(self.root, record, moved)
        self.assertFalse(path.exists())

    def test_append_refuses_another_method_version(self):
        with self.assertRaisesRegex(DomainError, "method in force is PACTRIH-ASSESSMENT-1.0"):
            pm.append_record(self.root, self.screening(methodology_version="PACTRIH-ASSESSMENT-0.9"), self.base)

    def test_blind_packet_withholds_judgment(self):
        packet = pm.blind_packet(self.screening(qualitative_findings="SECRET", limits=["Volumes 1-3 only."]))
        self.assertTrue({pm.STUDY_ROOT + "CHANGELOG.md", pm.STUDY_ROOT + "methodology/HALF_POINT_CALIBRATION_EXPERIMENT.md"}
                        <= set(packet["withheld"]))
        self.assertNotIn("SECRET", json.dumps(packet))
        self.assertTrue({"axes", "gates", "disposition", "review"}.isdisjoint(packet))


class RepositoryTests(PactrihCase):
    def setUp(self):
        super().setUp()
        # Exercise the real pin check against this repository's one-row import.
        pins = mock.patch.multiple(pm.successors, V12_ROWS=1,
                                   V12_SHA256=hashlib.sha256((CSV_HEADER + CSV_ROW).encode()).hexdigest())
        pins.start()
        self.addCleanup(pins.stop)

    def validate(self, changed=None):
        git(self.root, "add", "-A")
        return pm.validate_pactrih_domain(self.root, GitSnapshot.from_index(self.root), base=self.base, changed=changed)

    def write(self, *records):
        for record in records:
            path = self.root / pm.partition_path(record)
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("ab") as handle:
                handle.write(json.dumps(record).encode() + b"\n")

    def test_valid_records_pass(self):
        self.assertEqual(self.validate(), [])
        self.write(self.screening(), self.assessment())
        self.assertEqual(self.validate(), [])

    def test_published_history_is_append_only(self):
        self.put(pm.BASELINE_PATH, json.dumps({**BASELINE, "binding_note": "Rewritten."}) + "\n")
        self.assertIn("append-only", "\n".join(self.validate()))
        (self.root / pm.BASELINE_PATH).unlink()
        self.assertIn("append-only", "\n".join(self.validate()))

    def test_noncurrent_or_unintegrated_evidence_is_refused(self):
        self.put(READING, TEXT.replace("status: canonical", "status: draft_noncurrent"))
        side = self.commit("unmerged draft")
        evidence = self.evidence(side)
        self.write(self.screening(basis_commit=side, evidence=evidence,
                                  evidence_set_sha256=pm.evidence_digest(PROFILE, evidence)))
        self.assertIn("not integrated main history", "\n".join(self.validate()))
        graph = pm.AuthorityGraph(GitSnapshot.from_commit(self.root, side, paths=(), prefixes=("series/",)))
        self.assertIn("not current authority", "\n".join(pm.authority_errors(self.screening(), graph)))

    def test_fabricated_fingerprints_are_refused(self):
        evidence = [{**self.evidence()[0], "artifact_sha256": "0" * 64}]
        self.write(self.screening(evidence=evidence, evidence_set_sha256=pm.evidence_digest(PROFILE, evidence)))
        self.assertIn("fingerprints do not match", "\n".join(self.validate()))

    def test_anchor_bank_must_agree_with_the_dataset(self):
        self.put(pm.ANCHOR_BANK_PATH, json.dumps({"anchors": [
            {"csv_character": "Old Person", "configuration": "X", "pattern": {"C": ">=8"}, "blind_ready": True}]}))
        found = "\n".join(self.validate())
        self.assertIn("no longer shows C>=8", found)
        self.assertIn("no bound evidence", found)

    def test_phase_control_is_strict(self):
        for change in ({"operating_phase": "ROUTINE"}, {"operating_phase": "ON"}, {"pilot_acceptance_record": "x"},
                       {"accepted_assessments": []}):
            with self.subTest(change=change), self.assertRaises(DomainError):
                pm.load_policy(json.dumps({**POLICY, **change}).encode())
        self.put(pm.POLICY_PATH, json.dumps({**POLICY, "operating_phase": "ROUTINE",
                                             "pilot_acceptance_record": "governance/reports/ABSENT.md"}))
        self.assertIn("is absent", "\n".join(self.validate()))

    def test_per_pr_assessment_limit_is_enforced(self):
        self.put(pm.POLICY_PATH, json.dumps({**POLICY, "workload": {**POLICY["workload"], "new_assessments_per_pr": 0,
                                                                    "new_assessments_per_run": 0}}))
        self.write(self.screening(), self.assessment())
        self.assertIn("1 new assessments exceed new_assessments_per_pr (0)", "\n".join(self.validate()))
        replay = pm.validate_pactrih_domain(self.root, GitSnapshot.from_index(self.root), base=None)
        self.assertNotIn("exceed new_assessments_per_pr", "\n".join(replay))

    def test_per_pr_limit_cannot_be_below_per_run(self):
        with self.assertRaises(DomainError):
            pm.load_policy(json.dumps({**POLICY, "workload": {**POLICY["workload"], "new_assessments_per_pr": 1}}).encode())

    def activate(self):
        self.put("governance/reports/A.md", "Accepted.\n")
        self.put(pm.POLICY_PATH, json.dumps({**POLICY, "operating_phase": "ROUTINE",
                                             "pilot_acceptance_record": "governance/reports/A.md"}))

    def test_an_assessment_arrives_published(self):
        """The owner's merge publishes it, so it cannot arrive without its row and release."""
        self.activate()
        self.write(self.screening(), self.assessment())
        self.assertIn("must be published by the change that adds it", "\n".join(self.validate()))
        self.write(self.transition("assessment:person-1", "CANDIDATE", "REVIEWED", decision=pm.POLICY_PATH))
        found = "\n".join(self.validate({pm.CSV_PATH}))
        self.assertIn("absent from the canonical dataset", found)
        self.assertIn("must arrive with the canonical release", found)
        self.put(pm.CSV_PATH, CSV_HEADER + CSV_ROW + "Person (manga),6,6,6,6,6,6,6,Type,6.0,6.0,Character\n")
        self.assertEqual(self.validate({pm.CSV_PATH, pm.RELEASE_MANIFEST_PATH}), [])

    def test_a_release_cannot_alter_a_published_row(self):
        """Baseline rows have no recorded vector, so compare them with the published dataset."""
        self.activate()
        for row in (CSV_ROW.replace("5,5,5,5,5,5,5", "5,5,5,5,6,5,5"), CSV_ROW.replace("Type", "Other")):
            with self.subTest(row=row):
                self.put(pm.CSV_PATH, CSV_HEADER + row)
                self.assertIn("changed without a REVIEWED successor", "\n".join(self.validate()))

    def test_import_pin_checks_bytes_even_if_cells_are_unchanged(self):
        self.put(pm.CSV_PATH, CSV_HEADER + CSV_ROW.replace("Type", '"Type"'))
        self.assertIn("prefix changed", "\n".join(self.validate()))

    def test_first_overlay_starts_empty_and_becomes_required(self):
        (self.root / pm.OVERLAY_PATH).unlink()
        self.assertIn("missing successor history", "\n".join(self.validate()))
        self.base = self.commit("before overlays")
        self.publish_overlay([], version="v20")
        self.assertEqual(self.validate({pm.OVERLAY_PATH}), [])

    def inherited_profile(self):
        self.activate()
        self.put(pm.BASELINE_PATH, json.dumps({
            **BASELINE, "analysis_subject_id": SUBJECT, "profile_id": SUBJECT + "~inherited-v12",
            "binding_status": "IDENTITY_ONLY", "basis_commit": self.first}) + "\n")
        self.base = self.commit("bound identity before review")

    def correction(self, number=1, score=8):
        previous = BASELINE["baseline_id"] if number == 1 else f"assessment:person-{number - 1}"
        screening = self.screening(screening_id=f"screening:person-{number}",
                                   supersedes_screening_id=None if number == 1 else f"screening:person-{number - 1}")
        assessment = self.assessment(assessment_id=f"assessment:person-{number}", supersedes=previous,
                                     relation="EVIDENCE_UPDATE", csv_character=BASELINE["csv_character"],
                                     screening_id=screening["screening_id"])
        for vector in [assessment["axes"], *assessment["independent"].values()]:
            for axis in pm.AXES:
                vector[axis]["score"] = score
        review = self.review(previous, number=number)
        for record in (review, screening, assessment):
            record["profile_id"] = SUBJECT + "~inherited-v12"
            record["evidence_set_sha256"] = pm.evidence_digest(record["profile_id"], record["evidence"])
        current = assessment["assessment_id"]
        flag = self.transition(previous, "INHERITED" if number == 1 else "REVIEWED", "REASSESSMENT_REQUIRED",
                               [review["review_id"]], number * 3 - 2)
        accept = self.transition(current, "CANDIDATE", "REVIEWED", (), number * 3 - 1, pm.POLICY_PATH)
        retire = self.transition(previous, "REASSESSMENT_REQUIRED", "SUPERSEDED", [current], number * 3)
        entry = {"baseline_id": BASELINE["baseline_id"], "predecessor_id": previous, "assessment_id": current,
                 "csv_character": BASELINE["csv_character"], "scores": {axis: score for axis in pm.AXES},
                 "description": f"Reviewed {number}"}
        return (review, flag, screening, assessment, accept, retire), entry

    def report(self, command):
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(pm.main(["--repo", str(self.root), command]), 0)
        return json.loads(output.getvalue())

    def test_inherited_correction_can_be_appended_incrementally_and_published_once(self):
        self.inherited_profile()
        records, entry = self.correction()
        for record in records[:2]:
            pm.append_record(self.root, record, self.base)
        self.assertEqual(self.validate(), [])
        self.assertEqual(self.report("coverage")["axes"]["C"], {"M": 1})
        for record in records[2:]:
            pm.append_record(self.root, record, self.base)
        self.assertIn("missing published successor", "\n".join(self.validate()))
        self.publish_overlay([entry])
        self.assertEqual(self.validate({pm.OVERLAY_PATH, pm.RELEASE_MANIFEST_PATH}), [])
        self.assertEqual((self.root / pm.CSV_PATH).read_text(), CSV_HEADER + CSV_ROW)
        self.assertEqual(self.report("coverage")["axes"]["C"], {"H": 1})
        with mock.patch.object(pm, "drift_report", return_value={}) as drift:
            self.report("drift")
        self.assertEqual(pm.vector_of(drift.call_args.args[1]["Old Person"]), entry["scores"])

    def test_same_scores_still_need_a_release_and_both_transitions(self):
        self.inherited_profile()
        records, entry = self.correction(score=5)
        self.write(*records[:-1])
        self.publish_overlay([entry])
        self.assertIn("both lifecycle transitions", "\n".join(self.validate()))
        self.write(records[-1])
        self.publish_overlay([entry], version="v20")
        self.assertIn("new dataset version", "\n".join(self.validate()))
        self.publish_overlay([entry])
        self.assertIn("must arrive with the canonical release", "\n".join(self.validate({pm.OVERLAY_PATH})))
        self.assertEqual(self.validate({pm.OVERLAY_PATH, pm.RELEASE_MANIFEST_PATH}), [])
        self.put(pm.OVERLAY_PATH, pm.successors.encode([{**entry, "description": "Changed"}]))
        self.assertIn("fingerprint mismatch", "\n".join(self.validate()))

    def test_reflag_and_second_correction_preserve_history_and_anchor(self):
        self.inherited_profile()
        first, old = self.correction()
        self.write(*first)
        self.publish_overlay([old])
        self.base = self.commit("first inherited release")
        second, new = self.correction(number=2, score=4)
        self.write(*second[:3])
        self.assertEqual(self.validate(), [])
        self.assertEqual(pm.validate_pactrih_domain(self.root, GitSnapshot.from_index(self.root), base=None), [])
        self.assertEqual(self.report("coverage")["axes"]["C"], {"H": 1})
        self.write(*second[3:])
        self.publish_overlay([old, new], version="v22")
        self.assertEqual(self.validate(), [])
        self.assertEqual(pm.validate_pactrih_domain(self.root, GitSnapshot.from_index(self.root), base=None), [])
        self.assertEqual(self.report("coverage")["axes"]["C"], {"M": 1})
        for entries in ([new], [{**old, "description": "Rewritten"}, new], [new, old]):
            self.publish_overlay(entries, version="v22")
            self.assertIn("append-only", "\n".join(self.validate()))

    def test_new_assessment_cannot_claim_historical_status_in_its_own_delta(self):
        self.inherited_profile()
        first, old = self.correction()
        second, new = self.correction(number=2, score=4)
        self.write(*first, *second)
        self.publish_overlay([old, new])
        self.assertIn("assessment:person-1: requires the latest screening", "\n".join(self.validate()))

    def test_replaying_history_still_checks_the_original_screening(self):
        self.inherited_profile()
        first, old = self.correction()
        first[2]["methodology_version"] = "PACTRIH-ASSESSMENT-0.9"
        second, new = self.correction(number=2, score=4)
        self.write(*first, *second)
        self.publish_overlay([old, new], version="v22")
        git(self.root, "add", "-A")
        found = pm.validate_pactrih_domain(self.root, GitSnapshot.from_index(self.root), base=None)
        self.assertIn("assessment:person-1: method differs from its screening", "\n".join(found))

    def test_correction_requires_same_identity_and_fresh_screening(self):
        self.inherited_profile()
        first, _ = self.correction()
        (review, flag, screening, assessment, *_), _ = self.correction(number=2)
        policy = pm.load_policy((self.root / pm.POLICY_PATH).read_bytes())
        for changes, expected in (({"screening_id": first[2]["screening_id"]}, "fresh screening"),
                                  ({"assessed_on": "2026-12-13"}, "fresh screening"),
                                  ({"csv_character": "Other"}, "csv_character differs"),
                                  ({"profile_id": PROFILE}, "profile_id differs"),
                                  ({"analysis_subject_id": "other:person@manga"}, "analysis_subject_id differs"),
                                  ({"relation": "INITIAL"}, "INITIAL")):
            with self.subTest(changes=changes):
                ledgers = pm.read_ledgers(pm.worktree_bytes(self.root))
                for record in (*first, review, flag, screening, {**assessment, **changes}):
                    ledgers.rows.append((pm.partition_path(record), 1, record))
                self.assertIn(expected, "\n".join(pm.sequence_errors(ledgers, policy)))

        ledgers = pm.read_ledgers(pm.worktree_bytes(self.root))
        for record in (*first, {**review, "target_id": BASELINE["baseline_id"]}):
            ledgers.rows.append((pm.partition_path(record), 1, record))
        self.assertIn("baseline:old-person is not a live profile", "\n".join(pm.sequence_errors(ledgers, policy)))

    def test_new_judgments_use_the_method_in_force(self):
        """A screening kept only as history may cite the method it was made under."""
        first = deferred(self.screening())
        self.write(first)
        self.put(pm.PROTOCOL_PATH, PROTOCOL.format("PACTRIH-ASSESSMENT-1.1"))
        self.assertIn("the method in force is PACTRIH-ASSESSMENT-1.1", "\n".join(self.validate()))
        self.write(self.screening(screening_id="screening:person-2", methodology_version="PACTRIH-ASSESSMENT-1.1",
                                  supersedes_screening_id=first["screening_id"]))
        self.assertEqual(self.validate(), [])
        self.put(pm.PROTOCOL_PATH, "# Protocol\n")
        self.assertIn("exactly one method version", "\n".join(self.validate()))

    def test_method_change_requires_a_valid_declaration_even_without_new_rows(self):
        self.put(pm.PROTOCOL_PATH, PROTOCOL.format("one") + PROTOCOL.format("two"))
        self.assertIn("exactly one method version", "\n".join(self.validate()))

    def test_an_assessment_needs_the_current_screening_on_append_and_audit(self):
        old = self.screening()
        self.write(old)
        version = "PACTRIH-ASSESSMENT-1.1"
        self.put(pm.PROTOCOL_PATH, PROTOCOL.format(version))
        self.base = self.commit("previously screened under the old method")
        assessment = self.assessment(methodology_version=version)
        with self.assertRaisesRegex(DomainError, "requires the latest screening"):
            pm.append_record(self.root, assessment, self.base)
        self.assertFalse((self.root / pm.partition_path(assessment)).exists())
        self.write(assessment)
        self.assertIn("requires the latest screening", "\n".join(self.validate()))

    def test_same_method_supersession_cannot_be_bypassed(self):
        old = self.screening()
        new = deferred(self.screening(screening_id="screening:person-2",
                                     supersedes_screening_id=old["screening_id"]))
        self.write(old, new, self.assessment())
        self.assertIn("requires the latest screening", "\n".join(self.validate()))

    def test_upgrade_protects_history_and_checks_new_reviews(self):
        self.write(self.screening(), self.assessment())
        self.base = self.commit("old judgments")
        version = "PACTRIH-ASSESSMENT-1.1"
        self.put(pm.PROTOCOL_PATH, PROTOCOL.format(version))
        self.assertEqual(self.validate(), [])
        review = self.review("assessment:person-1")
        with self.assertRaisesRegex(DomainError, "method in force"):
            pm.append_record(self.root, review, self.base)
        self.write(review)
        self.assertIn("review:person-1: uses PACTRIH-ASSESSMENT-1.0", "\n".join(self.validate()))

    def test_new_screening_unlocks_assessment_without_rewriting_history(self):
        self.write(self.screening())
        self.base = self.commit("first screening")
        version = "PACTRIH-ASSESSMENT-1.1"
        self.put(pm.PROTOCOL_PATH, PROTOCOL.format(version))
        new = self.screening(screening_id="screening:person-2", methodology_version=version,
                             supersedes_screening_id="screening:person-1")
        pm.append_record(self.root, new, self.base)
        pm.append_record(self.root, self.assessment(screening_id=new["screening_id"],
                                                    methodology_version=version), self.base)
        self.assertEqual(self.validate(), [])

    def test_unauthorized_paths_are_refused(self):
        study = pm.STUDY_ROOT
        self.assertEqual(pm.delta_errors({pm.CHECKPOINT_PATH, pm.EXERCISES_PATH,
                                          pm.ELIGIBILITY_PREFIX + "a/b@c.jsonl"}, "routine"), [])
        for path in ("AGENTS.md", pm.POLICY_PATH, "characters/registry/a.jsonl", "series/a/b.md",
                     pm.BASELINE_PATH, pm.ANCHOR_BANK_PATH, study + "methodology/SCORING_PROTOCOL.md",
                     study + "scripts/build_atlas.py", pm.CSV_PATH, pm.OVERLAY_PATH):
            with self.subTest(path=path):
                self.assertTrue(pm.delta_errors({path}, "routine"))
        self.assertEqual(pm.delta_errors({pm.CSV_PATH, pm.OVERLAY_PATH, study + "scripts/validate_scores.py"},
                                         "release"), [])
        self.assertTrue(pm.delta_errors({study + "methodology/SCORING_PROTOCOL.md"}, "release"))

    def test_repository_without_records_needs_nothing(self):
        bare = GitSnapshot.from_commit(self.root, self.first)
        self.assertEqual(pm.validate_pactrih_domain(self.root, bare, base=None), [])


class MethodChangeTests(PactrihCase):
    """Unchanged evidence suppresses a deferral only under the method that judged it."""

    def queue(self, *records, method="PACTRIH-ASSESSMENT-1.1"):
        class Bare(pm.State):
            def discovery_at(self, commit):
                return {}

        self.put(pm.PROTOCOL_PATH, PROTOCOL.format(method))
        commit = self.commit("method")
        ledgers = {}
        for record in records:
            path = pm.partition_path(record)
            ledgers[path] = ledgers.get(path, b"") + json.dumps(record).encode() + b"\n"
        return pm.work_queue(Bare(self.root, commit, ledgers), None, dt.date(2026, 12, 14), POLICY)

    def reasons(self, output):
        return [(item["tier"], item["reason"]) for item in output["items"]]

    def test_a_new_method_reopens_a_deferral_once(self):
        first = deferred(self.screening())
        same = self.queue(first, method="PACTRIH-ASSESSMENT-1.0")
        self.assertEqual((same["items"], same["suppressed"]), ([], {"DEFERRED_UNCHANGED": 1}))
        reopened = self.queue(first)
        self.assertEqual(self.reasons(reopened), [(2, "METHOD_CHANGED_RESCREEN")])
        self.assertEqual(reopened["items"][0]["screened_under"], "PACTRIH-ASSESSMENT-1.0")
        again = deferred(self.screening(screening_id="screening:person-2", supersedes_screening_id=first["screening_id"],
                                        methodology_version="PACTRIH-ASSESSMENT-1.1"))
        settled = self.queue(first, again)
        self.assertEqual((settled["items"], settled["suppressed"]), ([], {"DEFERRED_UNCHANGED": 1}))

    def test_an_unscored_eligible_profile_is_rescreened_before_scoring(self):
        self.assertEqual(self.reasons(self.queue(self.screening())), [(2, "METHOD_CHANGED_RESCREEN")])
        self.assertEqual(self.reasons(self.queue(self.screening(), method="PACTRIH-ASSESSMENT-1.0")),
                         [(2, "ELIGIBLE_AWAITING_ASSESSMENT")])

    def test_scored_and_source_blocked_profiles_stay_closed(self):
        scored = self.queue(self.screening(), self.assessment())
        self.assertEqual((scored["items"], scored["suppressed"]["ALREADY_ASSESSED"]), ([], 1))
        blocked = self.queue(deferred(self.screening(), "BLOCKED_AUTHORITY"))
        self.assertEqual((blocked["items"], blocked["suppressed"]), ([], {"DEFERRED_UNCHANGED": 1}))

    def test_a_project_hold_stops_new_judgments_but_not_the_review_of_changed_evidence(self):
        entrypoint = "series/series-a/STATE.md"
        run = "```yaml\nsequential_execution:\n  run_state: {}\n```\n"
        row = {"analysis_subject_id": SUBJECT, "curation_status": "INCLUDED", "preferred_name": "Person",
               "entity_aliases": [], "subject_aliases": [], "analytical_dimensions": [],
               "evidence": [{"repository_path": READING, "review_state": "REVIEWED", "dimensions": []}]}

        class Enrolled(pm.State):
            def discovery_at(self, commit):
                return {SUBJECT: row}

        def queue(state, *records, reading=TEXT):
            self.put("series/registry.json", json.dumps({"series": [
                {"repository_path": "series/series-a/", "canonical_entrypoint": entrypoint}]}))
            self.put(entrypoint, run.format(state))
            self.put(READING, reading)
            ledgers = {}
            for record in records:
                path = pm.partition_path(record)
                ledgers[path] = ledgers.get(path, b"") + json.dumps(record).encode() + b"\n"
            return pm.work_queue(Enrolled(self.root, self.commit("state"), ledgers), None,
                                 dt.date(2026, 12, 14), POLICY)

        self.assertEqual(self.reasons(queue("completed")), [(5, "BACKFILL_NEVER_SCREENED")])
        held = queue("active")
        self.assertEqual((held["items"], held["suppressed"]), ([], {"EVALUATION_HOLD": 1}))
        self.assertEqual([hold["project"] for hold in held["evaluation_holds"]], ["series/series-a"])
        waiting = queue("active", self.screening())
        self.assertEqual((waiting["items"], waiting["suppressed"]["EVALUATION_HOLD"]), ([], 1))
        changed = queue("active", self.screening(), self.assessment(), reading=TEXT.replace("She keeps", "She breaks"))
        self.assertEqual(self.reasons(changed), [(1, "EXISTING_ASSESSMENT_EVIDENCE_CHANGED")])
        self.assertEqual(changed["items"][0]["evaluation_hold"][0]["source"], "RUN_STATE")
        # ITEM-like case: reading complete, but downstream synthesis and audit are pending.
        # The only change across these states is the canonical entrypoint, not evidence or discovery.
        for pending in ("PENDING_ANALYSIS", "PENDING_AUDIT", "PENDING_CORRECTIONS"):
            state = f"completed\n  evaluation_readiness: {pending}"
            pending_queue = queue(state)
            self.assertEqual((pending_queue["items"], pending_queue["suppressed"]), ([], {"EVALUATION_HOLD": 1}))
            self.assertEqual(pending_queue["evaluation_holds"][0]["source"], "EVIDENCE_READINESS")
        self.assertEqual(self.reasons(queue("completed\n  evaluation_readiness: ACCEPTED")),
                         [(5, "BACKFILL_NEVER_SCREENED")])

    def test_outcomes_are_counted_by_method_and_axis(self):
        records = [("a", 1, deferred(self.screening()))]
        self.assertEqual(pm.screening_outcomes(pm.Ledgers(records)), {"PACTRIH-ASSESSMENT-1.0": {
            "dispositions": {"PARTIALLY_SUPPORTED": 1}, "unsupported_axes": {"T": 1}}})


class OwnerReviewTests(PactrihCase):
    URL = "https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/7#issuecomment-123"

    def reopened(self, **changes):
        item = {"trigger": "PR_REVIEW", "review_url": self.URL, "axes": ["I"],
                "question": "Can one act bear on both A and I under Reading I?", "prior": {"I": 6},
                "adjudicator": context("adjudicator"), "outcome": "Decided from the evidence."}
        item.update(changes)
        record = self.assessment(reopenings=[item])
        record["axes"]["I"]["score"] = 5
        record["axes"]["I"]["alternative"]["score"] = 6
        record["reconciliation"]["axes"]["I"] = "Re-decided by a fresh adjudicator after a review comment."
        return record

    def test_reopening_with_its_own_adjudicator_is_accepted(self):
        self.assertEqual(self.problems(self.screening(), self.reopened()), [])

    def test_adjudicator_must_be_a_new_context(self):
        for role in ("principal", "critic", "integrator", "screener", "reviewer"):
            with self.subTest(role=role):
                self.refuse("adjudicator must be a context", self.screening(), self.reopened(adjudicator=context(role)))

    def test_two_reopenings_need_two_adjudicators(self):
        record = self.reopened()
        record["reopenings"].append(copy.deepcopy(record["reopenings"][0]))
        self.refuse("adjudicator must be a context", self.screening(), record)

    def test_adjudicator_must_be_fresh_across_screenings_and_assessments(self):
        first = self.screening(execution={"screener": context("old-screener"), "reviewer": context("old-reviewer")})
        previous = self.reopened(adjudicator=context("old-adjudicator"))
        for role in ("principal", "critic", "integrator"):
            previous["execution"][role] = context("old-" + role)
        target = previous["assessment_id"]
        replacement = self.screening(screening_id="screening:person-2", supersedes_screening_id=first["screening_id"])
        history = [first, previous, self.review(target),
                   self.transition(target, "CANDIDATE", "REASSESSMENT_REQUIRED", ["review:person-1"]), replacement]
        current = self.reopened()
        current.update(assessment_id="assessment:person-2", screening_id=replacement["screening_id"],
                       supersedes=target, relation="EVIDENCE_UPDATE")
        self.assertEqual(self.problems(*history, current), [])
        for role in ("screener", "reviewer", "principal", "critic", "integrator", "adjudicator"):
            with self.subTest(role=role):
                current["reopenings"][0]["adjudicator"] = context("old-" + role)
                self.refuse("adjudicator must be a context", *history, current)

    def test_prior_must_match_the_reopened_axes(self):
        self.refuse("prior must give", self.screening(), self.reopened(prior={"I": 6, "A": 6}))
        self.refuse("prior must give", self.screening(), self.reopened(axes=["I", "A"]))

    def test_reopened_axis_needs_a_resolution(self):
        record = self.reopened(axes=["A"], prior={"A": 6})
        self.refuse("A: a reopened axis needs a recorded resolution", self.screening(), record)

    def test_review_url_must_point_at_this_repository(self):
        self.refuse("review_url", self.screening(), self.reopened(review_url="https://example.com/review"))

    def test_outcomes_count_direction(self):
        rows = [(pm.partition_path(record), index, record)
                for index, record in enumerate([self.screening(), self.reopened()], 1)]
        self.assertEqual(pm.reopening_outcomes(pm.Ledgers(rows)),
                         {"axes_reopened": 1, "raised": 0, "lowered": 1, "unchanged": 0})

    def test_outcomes_follow_each_axis_through_successive_reopenings(self):
        record = self.reopened()
        first = record["reopenings"][0]
        record["reopenings"].extend([
            {**first, "axes": ["A"], "prior": {"A": 6}, "adjudicator": context("second")},
            {**first, "prior": {"I": 5}, "adjudicator": context("third")},
        ])
        record["reconciliation"]["axes"]["A"] = "The original score stands."
        record["axes"]["I"]["score"] = 7
        self.assertEqual(self.problems(self.screening(), record), [])
        self.assertEqual(pm.reopening_outcomes(pm.Ledgers([(pm.partition_path(record), 1, record)])),
                         {"axes_reopened": 3, "raised": 1, "lowered": 1, "unchanged": 1})


class DriftTests(PactrihCase):
    def test_signed_deviation_and_flags(self):
        scores = pm.load_scores((CSV_HEADER + CSV_ROW).encode())
        axes = {axis: {"score": 5, "rationale": "R", "confidence": "LOW"} for axis in pm.AXES}
        axes["C"] = {**axes["C"], "score": 8}
        axes["T"] = {**axes["T"], "score": 4}
        record = {"record_type": "CALIBRATION", "exercise_id": "calibration:1", "csv_character": "Old Person",
                  "methodology_version": "V", "evidence_scope_relation": "SAME_AS_ESTABLISHED", "run_on": "2026-12-14",
                  "evaluators": [{"execution": context("a"), "axes": axes, "notes": "N"}]}
        report = pm.drift_report(pm.Ledgers([(pm.EXERCISES_PATH, 1, record)]), scores)
        self.assertEqual(report["axes"]["C"]["mean_signed_deviation"], 3)
        self.assertTrue(report["axes"]["C"]["investigate"])
        self.assertEqual(report["axes"]["T"]["adjacent_agreement"], 1)
        self.assertFalse(report["axes"]["T"]["investigate"])


class HalfPointTests(PactrihCase):
    """Method 1.2 adds half points. Records made under earlier methods stay whole."""

    METHOD = "PACTRIH-ASSESSMENT-1.2"
    # Borrow the repository helpers without inheriting, and rerunning, their tests.
    validate, write, activate, inherited_profile, correction, report = (
        getattr(RepositoryTests, name)
        for name in ("validate", "write", "activate", "inherited_profile", "correction", "report"))

    def setUp(self):
        super().setUp()
        pins = mock.patch.multiple(pm.successors, V12_ROWS=1,
                                   V12_SHA256=hashlib.sha256((CSV_HEADER + CSV_ROW).encode()).hexdigest())
        pins.start()
        self.addCleanup(pins.stop)

    def screening(self, **changes):
        return super().screening(**{"methodology_version": self.METHOD, **changes})

    def assessment(self, **changes):
        return super().assessment(**{"methodology_version": self.METHOD, **changes})

    def scored(self, principal, critic, adopted, kinds=None, axis="T"):
        """An otherwise agreed assessment with the given scores on one axis."""
        record = self.assessment()
        positions = record["independent"]
        for finding, score in ((positions["principal"][axis], principal), (positions["critic"][axis], critic),
                               (record["axes"][axis], adopted)):
            finding["score"] = score
            if type(score) is float:
                finding["intermediate_basis"] = "Wider ends recur, yet most chosen effort stays local."
        record["axes"][axis]["alternative"]["score"] = 3
        record["reconciliation"]["axes"][axis] = "Chapter two decides it."
        if kinds is not None:
            record["reconciliation"]["disagreements"] = {axis: kinds}
        return record

    def exercise(self, score, method=METHOD):
        evidence = self.evidence()
        axes = {axis: {"score": 5, "rationale": "R", "confidence": "LOW"} for axis in pm.AXES}
        axes["T"] = {**axes["T"], "score": score, **({"intermediate_basis": "Why"} if type(score) is float else {})}
        return {"record_type": "CALIBRATION", "schema_version": "1", "exercise_id": "calibration:1",
                "csv_character": "Old Person", "profile_id": PROFILE, "analysis_subject_id": SUBJECT,
                "run_on": "2026-12-22", "methodology_version": method, "basis_commit": self.first,
                "evidence": evidence, "evidence_set_sha256": pm.evidence_digest(PROFILE, evidence),
                "evidence_scope_relation": "SAME_AS_ESTABLISHED", "packet_sha256": "0" * 64, "blinding": "Packet only.",
                "evaluators": [{"execution": context("evaluator-a"), "axes": axes, "notes": "N"}],
                "interpretation": "None.", "disposition": "NO_ACTION"}

    def test_all_21_values_are_accepted_on_every_axis(self):
        self.assertEqual(len(pm.scale.SCORES), 21)
        seen = set()
        for shift in range(21):   # Each record gives the seven axes seven different values.
            record = self.assessment()
            for number, axis in enumerate(pm.AXES):
                value = pm.scale.SCORES[(shift + 3 * number) % 21]
                seen.add((axis, value))
                record["axes"][axis]["alternative"]["score"] = pm.scale.SCORES[(shift + 3 * number + 1) % 21]
                for finding in (record["axes"][axis], *(record["independent"][role][axis] for role in ("principal", "critic"))):
                    finding["score"] = value
                    if type(value) is float:
                        finding["intermediate_basis"] = "Neither whole neighbour fits."
            self.assertEqual(self.problems(self.screening(), record), [], shift)
        self.assertEqual(len(seen), 7 * 21)

    def test_other_values_are_refused_wherever_a_score_is_recorded(self):
        def alternative(record, value):
            record["axes"]["T"]["alternative"]["score"] = value
        places = {
            "/axes/T/score": lambda record, value: record["axes"]["T"].update(score=value),
            "/axes/T/alternative/score": alternative,
            "/independent/principal/T/score": lambda record, value: record["independent"]["principal"]["T"].update(score=value),
            "/independent/critic/T/score": lambda record, value: record["independent"]["critic"]["T"].update(score=value),
        }
        for place, put in places.items():
            for value in (0.1, 5.25, 9.75, 5.0, 10.5, -0.5, 11, float("nan"), float("inf"), "5.5", True, None):
                with self.subTest(place=place, value=value):
                    record = self.assessment()
                    put(record, value)
                    problems = "\n".join(self.problems(self.screening(), record))
                    self.assertTrue(f"instance={place}:" in problems or f"{value!r} is not a score from" in problems, problems)

    def test_the_tool_refuses_other_values_without_the_schema(self):
        for value in (0.1, 5.25, 9.75, 5.0, 10.5, -0.5, 11, float("nan"), float("inf"), "5.5", True, None):
            record = self.assessment()
            errors = pm.resolution_errors("a", record, [("T", {"score": value})])
            self.assertIn("is not a score from", errors[0], value)

    def test_a_decimal_that_parsing_would_round_is_refused(self):
        for token in ("5.4999999999999999999", "5.50", "55e-1"):
            with self.subTest(token=token), self.assertRaisesRegex(pm.DomainError, "shortest exact form"):
                pm.exact_numbers(('{"score":' + token + '}\n').encode(), "ledger")
        self.assertEqual(pm.exact_numbers(b'{"score":5.5}\n{"score":5}\n', "ledger"), b'{"score":5.5}\n{"score":5}\n')
        self.put(pm.partition_path(self.assessment()), re.sub(r'"score": \d', '"score": 5.50', json.dumps(self.assessment()), count=1) + "\n")
        self.assertIn("shortest exact form", "\n".join(pm.read_ledgers(pm.worktree_bytes(self.root)).errors))

    def test_earlier_methods_stay_whole(self):
        for method in ("PACTRIH-ASSESSMENT-1.0", "PACTRIH-ASSESSMENT-1.1"):
            record = self.scored(6, 6, 5.5)
            record["methodology_version"] = method
            self.refuse("allows whole scores only", self.screening(methodology_version=method), record)
            self.refuse("allows whole scores only", self.exercise(5.5, method))
            # The classification is new in 1.2, so an older record without it stays valid.
            old = self.scored(5, 6, 6)
            old["methodology_version"] = method
            self.assertEqual(self.problems(self.screening(methodology_version=method), old), [])

    def test_a_half_point_states_why_neither_neighbour_fits(self):
        record = self.scored(5.5, 5.5, 5.5)
        self.assertEqual(self.problems(self.screening(), record), [])
        for finding in (record["axes"]["T"], record["independent"]["principal"]["T"], record["independent"]["critic"]["T"]):
            basis = finding.pop("intermediate_basis")
            self.refuse("needs an intermediate_basis", self.screening(), record)
            finding["intermediate_basis"] = basis
        whole = self.scored(5, 5, 5)
        whole["axes"]["T"]["intermediate_basis"] = "Unneeded."
        self.refuse("a whole score has none", self.screening(), whole)

    def test_each_disagreement_is_classified(self):
        self.refuse("must classify every axis", self.screening(), self.scored(5, 6, 6))
        self.refuse("must classify every axis", self.screening(), self.scored(6, 6, 6, ["CALIBRATION"]))
        self.assertEqual(self.problems(self.screening(), self.scored(5, 6, 6, ["EVIDENTIARY", "INTERPRETIVE"])), [])
        self.refuse("enum", self.screening(), self.scored(5, 6, 6, ["COMPROMISE"]))

    def test_a_midpoint_cannot_settle_a_dispute_about_evidence_or_meaning(self):
        for kinds in (["EVIDENTIARY"], ["INTERPRETIVE"], ["EVIDENTIARY", "INTERPRETIVE"]):
            self.refuse("cannot settle a disagreement", self.screening(), self.scored(5, 6, 5.5, kinds))
        for kinds in (["CALIBRATION"], ["RESOLUTION_LIMIT"], ["EVIDENTIARY", "CALIBRATION"]):
            self.assertEqual(self.problems(self.screening(), self.scored(5, 6, 5.5, kinds)), [])
        self.refuse("stands alone", self.screening(), self.scored(5, 6, 5.5, ["EVIDENTIARY", "RESOLUTION_LIMIT"]))
        self.refuse("at most one point", self.screening(), self.scored(5, 7, 5.5, ["RESOLUTION_LIMIT"]))
        self.refuse("leaves the score between them", self.screening(), self.scored(5, 6, 2, ["RESOLUTION_LIMIT"]))
        self.refuse("cannot settle a disagreement", self.screening(), self.scored(4.5, 5.5, 5, ["EVIDENTIARY"]))
        # Adopting a half point that one evaluator argued for is not a compromise.
        self.assertEqual(self.problems(self.screening(), self.scored(5, 5.5, 5.5, ["EVIDENTIARY"])), [])

    def test_a_reopened_half_point_keeps_its_prior(self):
        record = self.scored(6, 6, 5.5)
        record["reopenings"] = [{
            "trigger": "PR_REVIEW", "review_url": OwnerReviewTests.URL, "axes": ["T"], "question": "What counts?",
            "prior": {"T": 6.5}, "adjudicator": context("adjudicator"), "outcome": "Decided from the evidence."}]
        self.assertEqual(self.problems(self.screening(), record), [])
        rows = [(pm.partition_path(record), 1, record)]
        self.assertEqual(pm.reopening_outcomes(pm.Ledgers(rows))["lowered"], 1)
        record["reopenings"][0]["prior"]["T"] = 6.25
        self.assertTrue(self.problems(self.screening(), record))

    def test_append_preserves_half_points_exactly(self):
        self.put(pm.PROTOCOL_PATH, PROTOCOL.format(self.METHOD))
        record = self.scored(5, 6, 5.5, ["RESOLUTION_LIMIT"])
        for item in (self.screening(), record):
            pm.append_record(self.root, item, self.base)
        line = (self.root / pm.partition_path(record)).read_bytes()
        self.assertIn(b'"score":5.5,', line)
        self.assertEqual(json.loads(line), record)
        self.assertIn("already recorded", pm.append_record(self.root, record, self.base))

    def test_a_published_half_point_reaches_every_report(self):
        self.put(pm.PROTOCOL_PATH, PROTOCOL.format(self.METHOD))
        self.inherited_profile()
        records, entry = self.correction(score=6.5)
        for vector in [records[3]["axes"], *records[3]["independent"].values()]:
            for axis in pm.AXES:
                vector[axis]["intermediate_basis"] = "Between the anchors."
        records[0]["methodology_version"] = self.METHOD
        self.write(*records)
        self.publish_overlay([entry])
        self.assertEqual(self.validate(), [])
        self.assertEqual(self.report("coverage")["axes"]["C"], {"H": 1})
        self.write(self.exercise(6))
        drift = self.report("drift")["axes"]["T"]
        self.assertEqual([drift[key] for key in ("mean_signed_deviation", "exact_agreement", "within_half_point",
                                                 "adjacent_agreement", "largest_absolute_deviation", "investigate")],
                         [-0.5, 0, 1, 1, 0.5, False])

    def test_screening_still_cannot_hint_at_a_half_point(self):
        for text in ("Suggests P=8.5.", "About 5.5/10.", "Would score about 6.5.", "P=7½", "scored 7½", "5½/10", "P=.5", "a score of .5"):
            self.refuse("must not propose", self.screening(limits=[text]))


if __name__ == "__main__":
    unittest.main()
