---
title: Maebashi Witches Source Anomaly Ledger
series: MAEBASHI
artifact_type: source_anomaly_ledger
scope: Source integrity, edition identity, derivative quality, alignment, and inspection limitations
generation: V2
status: canonical
source_boundary: "V2 source verification not started; no observed source defects entered"
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Maebashi Witches — source anomaly ledger

## Responsibility and initial state

This ledger preserves actual source defects and unresolved evidence limitations. It is initialized with **zero observed anomalies** because no V2 source object has been inspected. That count is not a source-integrity pass. Missing source delivery, edition verification, and perception checks remain explicit outstanding prerequisites in the [source manifest](MAEBASHI_V2_SOURCE_MANIFEST.md) and [current map](../../MAEBASHI_CURRENT_STATE_AND_CORPUS_MAP.md).

Record technical/source uncertainty here; adjudicate interpretations in the [claim revision ledger](../03%20Longitudinal%20Ledgers/MAEBASHI_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER.md). An ambiguous speaker may require both a source limitation and a claim-level unresolved finding, linked by ID. Do not convert every analytical disagreement into a defective-source allegation.

## Record contract

Use stable IDs `MAEBASHI-SRC-ANOM-0001` onward. Do not recycle an ID. Each real entry includes:

| Field | Required meaning |
|---|---|
| Identity and discovery | Anomaly ID, source-object/unit IDs, discovering participant and actual inspection date, exact affected interval or unknown interval |
| Classification | Edition mismatch; truncation/omission; decode/access; audio/video synchronization; text error/alignment; visual sampling/resolution; audio channel/mix loss; uncertain attribution; provenance; or explained new category |
| Observed defect | What was actually seen, heard, measured, or failed; distinguish reported failure from independently reproduced failure |
| Expected basis | Why the object is expected to differ; comparison witness or contract; no assumed ideal edition |
| Analytical consequence | Affected evidence/claim IDs and whether the defect blocks unit completion, only a specific conclusion, or neither |
| Required repair | Correct source, contextual clip, Japanese text check, alignment, independent verification, or explicit bounded uncertainty; owner and acceptance condition |
| History | Original state, dated actions and evidence, result, residual limits, and affected downstream homes |

Operational states are `OPEN`, `UNDER_RECHECK`, `RESOLVED_VERIFIED`, `UNRESOLVED_BOUNDED`, and `INVALIDATED`. These describe the defect record, not analytical authority. Never resolve an anomaly merely because the run advanced or another worker did not notice it.

## Anomaly records

No entries. Append real records below after source inspection; do not insert demonstration rows that could be mistaken for observed defects.

## Severity and closeout

A blocker is consequential, not a numeric score: name the required observation the source cannot support and what work cannot be accepted. A missing full-episode route blocks the independent principal's whole-unit responsibility. A missing detail may leave one claim `OPEN` while unrelated work remains usable. If the task's required responsibility cannot be met, do not claim complete coverage or silently switch to a lower-evidence lane.

On repair, preserve the original record and link the replacement source identity, actual verification, new locators, and necessary claim revisions. If a transform changes clock or content, recheck affected source anchors and derivative dependents. Unresolved anomalies travel with every relevant handoff and synthesis input.

The source coordinator maintains technical records; the analytical integrator determines claim and completion effects. Blind workers receive only the neutral source-quality information needed for their assignment, without disclosing V1 conclusions or later episodes. Raw failure logs, private media locations, and transport secrets stay outside Git.
