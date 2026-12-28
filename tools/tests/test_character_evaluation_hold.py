"""Tests for evaluation holds: which subjects wait, why, and what releases them."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from character_evaluation_hold import evaluation_holds, holds_by_project  # noqa: E402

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
        for state in ("active", "active_after_E0040", "blocked", "interrupted_pending_recovery"):
            with self.subTest(state=state):
                self.assertEqual(self.sources(RUN.format(state)), {ALICE: ["RUN_STATE"], BOB: ["RUN_STATE"]})
        for text in (RUN.format("completed"), RUN.format("V031_to_V040_complete"), "No state.\n"):
            with self.subTest(text=text):
                self.assertEqual(holds(text), {})

    def test_an_unfinished_character_pass_holds_until_it_completes(self) -> None:
        macrp = "```yaml\nmacrp_run:\n  run_id: X\n  pass_state: {}\n```\n"
        for state in ("active", "blocked", "interrupted_pending_recovery"):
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

    def test_any_holding_project_is_enough_and_unknown_roots_hold_nothing(self) -> None:
        text = RUN.format("active")
        self.assertEqual(len(holds(text, roots=("series/missing", "series/example"))[ALICE]), 1)
        self.assertEqual(holds(text, roots=("series/missing", "series/absent")), {})

    def test_the_summary_counts_waiting_subjects_once_per_cause(self) -> None:
        summary = holds_by_project(holds(RUN.format("active")))
        self.assertEqual([(row["project"], row["subjects"]) for row in summary], [("series/example", 2)])


if __name__ == "__main__":
    unittest.main()
