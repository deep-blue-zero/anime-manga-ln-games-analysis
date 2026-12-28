"""Tests for evaluation holds: which subjects wait, why, and what releases them."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from character_evaluation_hold import completion_transition_errors, evaluation_holds, holds_by_project  # noqa: E402

ALICE, BOB = "example:alice@novel", "example:bob@novel"
RUN = "```yaml\nsequential_execution:\n  run_state: {}\n```\n"
HOLD = "```yaml\ncharacter_evaluation:\n  state: HOLD\n  reason: Reread in progress\n  release_when: The reread is integrated\n{}```\n"
OPEN = "```yaml\ncharacter_evaluation:\n  state: OPEN\n  reason: The run is idle\n{}```\n"


def holds(entrypoint: str, *, subjects=(ALICE, BOB), roots=("series/example",)):
    files = {
        "series/registry.json": json.dumps({"series": [
            {"repository_path": "series/example/", "canonical_entrypoint": "series/example/STATE.md"},
            {"repository_path": "series/missing/", "canonical_entrypoint": None}]}),
        "series/example/STATE.md": "# State\n\n" + entrypoint,
    }
    snapshot = SimpleNamespace(
        get=lambda path: SimpleNamespace(data=files[path].encode("utf-8")) if path in files else None)
    return evaluation_holds(snapshot, {subject: roots for subject in subjects})


class EvaluationHoldTests(unittest.TestCase):
    def sources(self, entrypoint: str) -> dict[str, list[str]]:
        return {subject: [hold["source"] for hold in found] for subject, found in holds(entrypoint).items()}

    def test_an_unfinished_run_holds_and_a_finished_or_undeclared_one_does_not(self) -> None:
        for state in ("active", "active_after_E0040", "blocked", "interrupted_pending_recovery", "paused", "paused_waiting_for_owner"):
            with self.subTest(state=state):
                self.assertEqual(self.sources(RUN.format(state)), {ALICE: ["RUN_STATE"], BOB: ["RUN_STATE"]})
        for text in (RUN.format("completed"), RUN.format("V031_to_V040_complete"), "No state.\n"):
            with self.subTest(text=text):
                self.assertEqual(holds(text), {})

    def test_an_unfinished_character_pass_holds_until_it_completes(self) -> None:
        macrp = "```yaml\nmacrp_run:\n  run_id: X\n  pass_state: {}\n```\n"
        for state in ("active", "blocked", "interrupted_pending_recovery", "paused"):
            with self.subTest(state=state):
                found = holds(RUN.format("completed") + macrp.format(state))
                self.assertEqual(found[ALICE], [{"project": "series/example", "source": "RUN_STATE",
                                                 "reason": f"macrp_run.pass_state is {state}"}])
        self.assertEqual(holds(RUN.format("completed") + macrp.format("completed")), {})
        self.assertEqual(len(holds(RUN.format("active") + macrp.format("active"))[ALICE]), 2)
        self.assertEqual(holds(macrp.format("active") + OPEN.format("")), {})

    def test_a_paused_run_kept_as_history_never_holds(self) -> None:
        past = RUN.format("interrupted_pending_recovery").replace("sequential_execution", "historical_pause")
        self.assertEqual(holds(RUN.format("completed") + past), {})

    def test_current_declarations_allow_uniform_indentation_without_promoting_history(self) -> None:
        paused = "```yaml\n# Comment outside the root indentation\n  sequential_execution:\n    run_state: paused\n```\n"
        self.assertEqual(self.sources(paused), {ALICE: ["RUN_STATE"], BOB: ["RUN_STATE"]})
        tag = "```yaml\n  character_evaluation:\n    state: [OPEN]\n    reason: x\n```\n"
        self.assertEqual(self.sources(tag), {ALICE: ["MALFORMED_TAG"], BOB: ["MALFORMED_TAG"]})
        unreadable = "```yaml\n  sequential_execution: [\n```\n"
        self.assertEqual(self.sources(unreadable), {ALICE: ["UNREADABLE_RUN_STATE"], BOB: ["UNREADABLE_RUN_STATE"]})
        misindented = "```yaml\n  note: x\nsequential_execution:\n  run_state: paused\n```\n"
        self.assertEqual(self.sources(misindented), {ALICE: ["UNREADABLE_RUN_STATE"], BOB: ["UNREADABLE_RUN_STATE"]})
        for prefix in ("", "  "):
            historical = ("```yaml\n" + prefix + "historical:\n" + prefix + "  sequential_execution:\n" +
                          prefix + "    run_state: paused\n" + prefix + "  character_evaluation: [OPEN]\n```\n")
            self.assertEqual(holds(historical), {})
        completed = paused.replace("run_state: paused", "run_state: completed")
        self.assertTrue(completion_transition_errors(paused.encode(), completed.encode(), "series/example/STATE.md"))

    def test_the_tag_overrides_the_run_state_in_both_directions(self) -> None:
        found = holds(RUN.format("completed") + HOLD.format(""))
        self.assertEqual(found[ALICE], [{"project": "series/example", "source": "TAG", "reason": "Reread in progress",
                                         "release_when": "The reread is integrated"}])
        self.assertEqual(holds(RUN.format("active") + OPEN.format("")), {})

    def test_a_tag_limited_to_subjects_leaves_the_others_to_the_run_state(self) -> None:
        only_alice = f"  subjects:\n    - {ALICE}\n"
        self.assertEqual(self.sources(RUN.format("completed") + HOLD.format(only_alice)), {ALICE: ["TAG"]})
        self.assertEqual(self.sources(RUN.format("active") + OPEN.format(only_alice)), {BOB: ["RUN_STATE"]})

    def test_front_matter_declares_the_tag_too(self) -> None:
        files = "---\nstatus: canonical\ncharacter_evaluation:\n  state: HOLD\n  reason: Audit\n  release_when: Done\n---\n"
        entry = SimpleNamespace(data=files.encode())
        registry = SimpleNamespace(data=json.dumps({"studies": [
            {"repository_path": "studies/s/", "canonical_entrypoint": "studies/s/README.md"}]}).encode())
        snapshot = SimpleNamespace(get={"studies/registry.json": registry, "studies/s/README.md": entry}.get)
        self.assertEqual(evaluation_holds(snapshot, {ALICE: ("studies/s",)})[ALICE][0]["reason"], "Audit")

    def test_a_malformed_tag_holds_the_project_and_says_why(self) -> None:
        for text, message in (
            ("```yaml\ncharacter_evaluation:\n  state: PAUSED\n  reason: x\n```\n", "HOLD or OPEN"),
            ("```yaml\ncharacter_evaluation: {state: [OPEN], reason: x}\n```\n", "HOLD or OPEN"),
            ("```yaml\ncharacter_evaluation: {state: {x: OPEN}, reason: x}\n```\n", "HOLD or OPEN"),
            ("```yaml\ncharacter_evaluation: {state: true, reason: x}\n```\n", "HOLD or OPEN"),
            ("```yaml\ncharacter_evaluation:\n  state: HOLD\n  reason: x\n```\n", "release_when"),
            ("```yaml\ncharacter_evaluation:\n  state: OPEN\n  reason: x\n  until: y\n```\n", "unknown keys"),
            ("```yaml\ncharacter_evaluation:\n  state: OPEN\n  reason: x\n  subjects: []\n```\n", "nonempty list"),
            ("```yaml\ncharacter_evaluation: OPEN\n```\n", "one mapping"),
            ("```yaml\ncharacter_evaluation: [\n```\n", "invalid restricted YAML"),
            (HOLD.format("") + OPEN.format(""), "2 character_evaluation blocks"),
        ):
            with self.subTest(message=message):
                found = holds(text)
                self.assertEqual(set(found), {ALICE, BOB})
                self.assertEqual(found[ALICE][0]["source"], "MALFORMED_TAG")
                self.assertIn(message, found[ALICE][0]["reason"])

    def test_an_unreadable_run_state_holds(self) -> None:
        self.assertEqual(self.sources("```yaml\nsequential_execution: [\n```\n")[ALICE], ["UNREADABLE_RUN_STATE"])

    def test_parsed_invalid_run_state_and_duplicate_blocks_fail_closed_even_with_open(self) -> None:
        for body in (
            "sequential_execution: [active]", "sequential_execution: null",
            '"sequential_execution": {run_state: [active]}',
            '{"sequential_execution": {run_state: [active]}}',
            "sequential_execution: {run_state: [active]}",
            "sequential_execution: {run_state: {state: active}}",
            "sequential_execution: {run_state: true}",
            "sequential_execution: {run_state: ''}",
            "sequential_execution: {run_state: typo}",
            "sequential_execution: {}",
            "macrp_run: {pass_state: [active]}",
            "macrp_run: {pass_state: completed, evaluation_readiness: [ACCEPTED]}",
            "sequential_execution: {run_state: completed, evaluation_readiness: {state: ACCEPTED}}",
        ):
            with self.subTest(body=body):
                text = "```yaml\n" + body + "\n```\n" + OPEN.format(f"  subjects:\n    - {ALICE}\n")
                self.assertEqual(self.sources(text), {ALICE: ["UNREADABLE_RUN_STATE"], BOB: ["UNREADABLE_RUN_STATE"]})
        duplicate = RUN.format("completed") + RUN.format("active")
        self.assertEqual(self.sources(duplicate)[ALICE], ["UNREADABLE_RUN_STATE"])

    def test_source_completion_does_not_release_pending_evidence(self) -> None:
        def declared(state, readiness):
            return RUN.format(state).replace(f"run_state: {state}\n", f"run_state: {state}\n  evaluation_readiness: {readiness}\n")
        self.assertEqual(self.sources(RUN.format("active"))[ALICE], ["RUN_STATE"])
        for state in ("PENDING_ANALYSIS", "PENDING_AUDIT", "PENDING_CORRECTIONS"):
            with self.subTest(state=state):
                pending = declared("completed", state)
                self.assertEqual(self.sources(pending), {ALICE: ["EVIDENCE_READINESS"], BOB: ["EVIDENCE_READINESS"]})
                # A bounded, explicit exception releases only that subject.
                self.assertEqual(self.sources(pending + OPEN.format(f"  subjects:\n    - {ALICE}\n")),
                                 {BOB: ["EVIDENCE_READINESS"]})
        self.assertEqual(holds(declared("completed", "ACCEPTED")), {})
        self.assertEqual(self.sources(declared("active", "ACCEPTED"))[ALICE], ["RUN_STATE"])
        self.assertEqual(self.sources(declared("completed", "PENDING_AUDIT").replace(
            "sequential_execution", "macrp_run").replace("run_state", "pass_state"))[ALICE], ["EVIDENCE_READINESS"])

    def test_new_completion_requires_explicit_readiness_without_reopening_legacy(self) -> None:
        active, legacy = RUN.format("active").encode(), RUN.format("completed").encode()
        pending = legacy.replace(b"run_state: completed", b"run_state: completed\n  evaluation_readiness: PENDING_ANALYSIS")
        accepted = pending.replace(b"PENDING_ANALYSIS", b"ACCEPTED")
        path = "series/example/STATE.md"
        self.assertEqual(completion_transition_errors(legacy, legacy, path), [])
        self.assertTrue(completion_transition_errors(active, legacy, path))
        self.assertTrue(completion_transition_errors(None, legacy, path))
        self.assertTrue(completion_transition_errors(pending, legacy, path))
        self.assertTrue(completion_transition_errors(pending, b"# Empty", path))
        self.assertTrue(completion_transition_errors(active, b"# Empty", path))
        self.assertEqual(completion_transition_errors(active, pending, path), [])
        self.assertEqual(completion_transition_errors(pending, accepted, path), [])
        self.assertEqual(completion_transition_errors(accepted, b"# Archived run", path), [])
        revised = legacy.replace(b"run_state: completed", b"run_state: completed\n  terminal_boundary: V2")
        self.assertTrue(completion_transition_errors(legacy, revised, path))

    def test_any_holding_project_is_enough_and_unknown_roots_hold_nothing(self) -> None:
        text = RUN.format("active")
        self.assertEqual(len(holds(text, roots=("series/missing", "series/example"))[ALICE]), 1)
        self.assertEqual(holds(text, roots=("series/missing", "series/absent")), {})

    def test_the_summary_counts_waiting_subjects_once_per_cause(self) -> None:
        summary = holds_by_project(holds(RUN.format("active")))
        self.assertEqual([(row["project"], row["subjects"]) for row in summary], [("series/example", 2)])


if __name__ == "__main__":
    unittest.main()
