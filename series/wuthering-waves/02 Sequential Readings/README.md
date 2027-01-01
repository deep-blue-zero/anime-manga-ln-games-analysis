---
series: WUWA
artifact_type: sequential_reading_index
scope: TITLE_WIDE
source_boundary: "Future Wuthering Waves quest, arc, event, and companion-story readings"
generation: V0.2
status: canonical
release_state: mutable_active
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# WUWA sequential readings

No Git-native sequential deep reading has been completed. Story blocks accepted: 0. The character packets and the Chapter II audiovisual reconciliation are not sequential readings and give no story coverage.

## Unit convention

The unit is a causal block, taken from the pinned `flowState` and closed before it is read. The [narrative protocol](../00%20Frameworks%20and%20Methods/WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#story-unit-the-causal-block) defines membership, closure, size, the acceptance test and the identifiers. A block may come from the main story, a companion story, a regional quest chain, an event or a message thread.

Each block has two files, `WUWA_<CLASS>_<PLACE>_B<nn>_DEEP_READING.md`, an essay, and `WUWA_<CLASS>_<PLACE>_B<nn>_PROSPECTIVE_RECORD.md`, its attached record. The [narrative protocol](../00%20Frameworks%20and%20Methods/WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#the-reading-and-its-attached-record) says what belongs in each. Technical IDs are recorded in front matter and the body. Checkpoints use `WUWA_<PLACE>_STORY_CHECKPOINT_<nn>.md` and stand in this directory.

Recommended future subdivision, created only when populated:

```text
02 Sequential Readings/
├── Main Story/
├── Companion Stories/
├── Regional Quests/
├── Events/
└── Message Threads/
```

## Mandatory closeout

Every reading meets the [closeout](../00%20Frameworks%20and%20Methods/WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#closeout) in the narrative protocol. Its results go to the [story ledger](../03%20Longitudinal%20Ledgers/WUWA_STORY_LEDGER.md), and the entrypoint's story coverage is updated. The [update transactions](../00%20Frameworks%20and%20Methods/WUWA_LONGITUDINAL_STORY_ANALYSIS_ARCHITECTURE.md#update-transactions) say what follows at once and what waits for the next checkpoint. A completed reading does not automatically authorize the next unit.

## Revision history

- 2026-12-31: V0.2. Replaced the list of possible units with the causal block and aligned the closeout with the story ledger and checkpoints. No reading existed under V0.1.
