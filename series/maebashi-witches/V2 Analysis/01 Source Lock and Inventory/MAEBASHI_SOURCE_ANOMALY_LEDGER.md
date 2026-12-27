---
title: Maebashi Witches Source Anomaly Ledger
series: MAEBASHI
artifact_type: source_anomaly_ledger
scope: Source integrity, edition identity, derivative quality, alignment, and inspection limitations
generation: V2
status: canonical
source_boundary: "Technical inventory of Japanese TV WebRip E01–E12 verified on 2026-12-05; 4 technical source/derivative observations logged (`MAEBASHI-SRC-ANOM-0001` through `0004`)"
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Maebashi Witches — source anomaly ledger

## Responsibility and initial state

This ledger preserves actual source defects and unresolved evidence limitations. Technical inventory verification on 2026-12-05 logged **4 technical source/derivative records** (`MAEBASHI-SRC-ANOM-0001` through `0004`) before narrative viewing began; none blocks continuous-AV execution once handled as recorded below. See the [source manifest](MAEBASHI_V2_SOURCE_MANIFEST.md) and [current map](../../MAEBASHI_CURRENT_STATE_AND_CORPUS_MAP.md).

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

| Anomaly ID | Unit / Source Object | Discovery | Classification | Observed defect & expected basis | Analytical consequence | Required repair / mitigation & state |
|---|---|---|---|---|---|---|
| `MAEBASHI-SRC-ANOM-0001` | E01–E12 (`MAEBASHI-E##-RAW-WEBRIP`) | Coordinator, 2026-12-05 (`ffprobe` + directory check); full E01–E12 | Edition mismatch / provenance label | Local parent folder is named `BD Raws/`, whereas filenames and stream metadata (`[WebRip 1080p HEVC-10bit AAC ASSx2]`, `Nekomoe kissaten&LoliHouse`, 44.1 kHz AAC) show WebRip television/streaming encodes rather than Blu-ray disc masters. | Does not block V2 execution; prohibits claiming Blu-ray-specific corrections or disc-exclusive animation changes. | `RESOLVED_VERIFIED` — Locked truthfully as WebRip 1080p edition in `MAEBASHI_V2_SOURCE_MANIFEST.md`; any V1/V2 comparison notes WebRip edition identity. |
| `MAEBASHI-SRC-ANOM-0002` | E01–E12 (`MAEBASHI-E##-PARTIAL-SHOTS`) | Coordinator, 2026-12-05 (directory & `analysis_stats.json` check); full E01–E12 | Provenance / derivative completeness | Pre-existing screenshot packages lack an embedded complete audio directory (`has_audio = false`) and extract frames from JP-hardsubbed MKVs (`*.jp-hardsub.mkv`) rather than clean video, failing the minimum `episode_bundle` contract. | Would block continuous-AV and clean-frame claims if treated as the sole source object. | `RESOLVED_VERIFIED` — Reclassified as `partial_episode_derivative`; V2 continuous-AV lane derives clean un-hardsubbed 1280x720 H.264/AAC MP4 segments + 44.1 kHz PCM WAV directly from `MAEBASHI-E##-RAW-WEBRIP`. |
| `MAEBASHI-SRC-ANOM-0003` | E01–E12 (`MAEBASHI-E##-JP-ASS`) | Coordinator, 2026-12-05 (`batch_summary.json` & ASS stream check); full E01–E12 | Text provenance / stripped sign styles | `jp-only.ass` is filtered from the bilingual fansub `JPSC` stream (`Nekomoe kissaten&LoliHouse`) rather than an official Japanese closed-caption track, and strips `Screen`/`Title`/`Staff` styles (which in JPSC contain Chinese typesets). Also E01 `dialogue_index.csv` retains 517 cues vs 520 raw Dialogue lines in `jp-only.ass`. | Fansub JP transcripts can contain occasional typos or lyric/dialogue transcription differences; onscreen Japanese signage/titles are absent from `jp-only.ass`. | `UNRESOLVED_BOUNDED` — Standing source constraint: workers cross-check all load-bearing Japanese wording against continuous Japanese audio (flagging `SUBTITLE_DIVERGENCE_SUSPECTED` on mismatches) and read onscreen Japanese text directly from clean video frames; raw `jp-only.ass` (preview-filtered) is supplied as the complete cue table rather than the reduced 517-row index. |
| `MAEBASHI-SRC-ANOM-0004` | E06 (`MAEBASHI-E06-HARDSUB`) | Coordinator, 2026-12-05 (`ffprobe`); 00:00:00–00:23:41 | Audio/video container duration rounding | `MAEBASHI-E06-HARDSUB` container duration is `1421.102s` vs `1421.103s` for `MAEBASHI-E06-RAW-WEBRIP` (`0.001s` delta). | Negligible (`0.001s` << `±0.5s` navigation tolerance); V2 AV segments derive directly from `MAEBASHI-E06-RAW-WEBRIP`. | `RESOLVED_VERIFIED` — Recorded for clock provenance; no analytical impact. |

## Severity and closeout

A blocker is consequential, not a numeric score: name the required observation the source cannot support and what work cannot be accepted. A missing full-episode route blocks the independent principal's whole-unit responsibility. A missing detail may leave one claim `OPEN` while unrelated work remains usable. If the task's required responsibility cannot be met, do not claim complete coverage or silently switch to a lower-evidence lane.

On repair, preserve the original record and link the replacement source identity, actual verification, new locators, and necessary claim revisions. If a transform changes clock or content, recheck affected source anchors and derivative dependents. Unresolved anomalies travel with every relevant handoff and synthesis input.

The source coordinator maintains technical records; the analytical integrator determines claim and completion effects. Blind workers receive only the neutral source-quality information needed for their assignment, without disclosing V1 conclusions or later episodes. Raw failure logs, private media locations, and transport secrets stay outside Git.
