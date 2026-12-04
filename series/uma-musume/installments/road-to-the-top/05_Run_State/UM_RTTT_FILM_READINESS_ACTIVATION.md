---
title: "ROAD TO THE TOP — final Phase A readiness activation"
artifact_id: UM_RTTT_FILM_READINESS_ACTIVATION
artifact_type: readiness_activation_record
series: uma-musume
installment: road-to-the-top
generation: V1
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
source_boundary: "Supplied Blu-ray film; supported independent working observation only, no accepted narrative findings"
created: 2026-12-04
last_updated: 2026-12-04
recommended_reasoning_class: BOUNDED_STANDARD
---

# Final Phase A readiness activation

This record adds completed neutral source/clock checks to the [initial preparation receipt](UM_RTTT_FILM_ARCHITECTURE_REVISION.md), preserving that earlier state. It supports the one OPEN/active film declaration at the [entrypoint](../../../CURRENT_STATE_AND_CORPUS_MAP.md) for supported independent working observation. It creates no second run. **Phase B must wait until this final activated Phase A candidate is audited and integrated into main.** Record that exact integrated commit as both teams' common analytical basis; an earlier branch commit is insufficient. No substantive reading is performed or accepted by activation.

## Source and Japanese evidence

The [inventory](../01_Sources/UM_RTTT_SOURCE_INVENTORY.md) and [manifest](../01_Sources/UM_RTTT_SOURCE_MANIFEST.json) bind `UM-RTTT-2024-FILM-BD-W01` / `RTTT_FILM_BD` to SHA-256 `6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f`, the complete technically decodable film, Japanese main audio stream 1, original PGS stream 2 and a continuous source clock. Supplied-edition provenance is disclosed; official-master byte authentication and comparative editorial completeness are not claimed or invented as prerequisites.

The technical verifier independently parsed original SUP display/clear timestamps and rendered original film PGS over source frames. Three dispersed language/navigation anchors were corroborated by new bounded Japanese ASR without episodic references or supplied dialogue prompts:

| Anchor | Original PGS interval, seconds | Actual source-frame PTS, seconds | Result and limit |
| --- | --- | --- | --- |
| Early | 50.008–54.638 | 51.009 | Source-rendered PGS glyphs/crop agree; matching wording in the enclosing Japanese ASR clip |
| Middle | 3000.080–3003.667 | 3001.040 | Source-rendered PGS agrees; ASR phonetics corroborate wording with kana/kanji orthographic variation |
| Late | 5200.737–5203.031 | 5201.530 | Source-rendered PGS agrees; ASR corroborates wording with numeral orthographic variation |

Original SUP and recorded PGS display/clear coordinates have 0-ms residual at those selected anchors. This is a recorded-coordinate result, not a measurement of speech onset or perceptual subtitle latency. The four submitted audio clips match the source-matched full native FLAC sample-for-sample. Their actual source starts differ from the original requested starts by −0.166667, +0.500000, +0.833333 and +0.166667 milliseconds respectively. Additive sample maps preserve the original approximate harness metadata rather than rewriting it.

One initial late crowd-chant transcription omitted the captioned chant while returning other speech. The actual PGS overlay and timing matched, so the omission remains an unresolved ASR/overlap issue, not evidence of a clock shift. An alternate late spoken anchor succeeded. The receipt also preserves initial false text mismatches caused by literal ASS line-break markup; a separate formatting addendum records corrected normalization and selected-cue agreement. Neither selected-cue success nor normalization establishes a verbatim full-film transcript. Consequential names, register, speaker labels and translation-sensitive wording still return to the actual film PGS/audio.

The external neutral QA route is the unified workspace relative location `validation/20261204-rttt-film-source-verification/japanese-clock-anchors/`. `japanese-clock-anchor-qa-receipt.json` SHA-256 is `58547b768a67ac6221d40bf6729150e264ebb56a4544356f487184ae7c121ca0`; `japanese-clock-anchor-qa-formatting-addendum.json` is `25725abd07f54f4d25508d8dd2ab3f9b1f8bae3d5af0e36845255e74430eaa08`. Four new transcription calls reported 47 billable seconds, calculated charge $0.003525; original request journals/cache and the existing task ledger were preserved, with no unresolved new request. The estimate is not an invoice.

## Actual inspection routes and required limits

| Capability / route | Actual verified scope | Remaining restriction |
| --- | --- | --- |
| Filesystem/source processing | Source hash, full decode, packet clocks, native PGS and exact audio sample lineage | Processing is not perception |
| Text / still image | Technical verifier read source PGS crops and source overlays; principal integrator independently inspected a native Japanese PGS crop and 1080p end-credit text through the image tool | Native PGS is the wording authority; sampled images establish static content only, no whole-film reading yet |
| Bundle-mediated route | Original clean frames, PGS timing/crops, indexed Japanese machine text and complete source-matched audio are accessible | Indexes, deduplicated frame selection and prior model outputs do not prove complete inspection or replace diagnostic originals |
| Native API audio observer | Existing toolkit supplies `MUSIC_STRUCTURE`, `SPEECH_DELIVERY` and `PERFORMANCE_MUSIC` through native audio Chat Completions; three neutral task request/response smoke calls passed | EXPERIMENTAL/UNQUALIFIED; all abstained on the 1-second synthetic tone; plumbing is not musical or acting competence |
| Auditory understanding qualification | Broad synthetic probe retained: 19/24, signal presence 12/12, pitch direction 7/12 | `audio_content_inspection: UNVERIFIED`; no broad primary auditory-observation upgrade from transport, ASR or diagnostic success |
| Continuous synchronized AV | No such model input/perception route in this session | `continuous_av_inspection: UNAVAILABLE`; no inferred motion or image–music synchronization from separate stills/audio |

The native-audio adapter was checked against current official OpenAI model/interface documentation and supports the authorized tasks already; no replacement code or toolkit modification was necessary. The external `music-voice-route-assessment.json` at `validation/20261204-rttt-audio-capability/`, SHA-256 `11ada90539e025d1b0d96ab1a710f1f429084eea4845192d7640c6038b0e638c`, preserves exact task receipts, endpoint/model and official references. Neutral native-audio calls total a calculated $0.0309975 including the earlier broad probe, not an invoice. This does not include the separate transcription estimate above. User authorization has no spending ceiling; finite tool guards and immutable historical ledgers remain distinguishable from that authorization.

Neutral bundle enumeration found 3,390 retained clean JPG selections, 1,504 deduplication removals, 170 contact sheets and 1,664 PGS caption records. Retained image labels are requested CFR-rounded event coordinates, not measured source PTS. The maximum retained-coordinate gap is 8.258 seconds, with the final selection 6.055 seconds before container end. This is availability/selection metadata only; inspect diagnostic originals and the final tail directly when needed, and do not call it continuous or frame-complete coverage.

Experimental auditory reports may be retained as attributed, source-timed hypotheses/proposals with raw response and media provenance. They do not become direct primary auditory observations or qualified musical claims merely because JSON validation passes. Claim-appropriate verification, independent scrutiny, measurements where relevant and explicit uncertainty remain required.

## Supported activation and independence

The directive permits preserving supported findings when required continuous AV is unavailable and explicitly queuing temporal, musical, motion and performance questions. The verified original-Japanese text/still/bundle routes therefore support beginning the independent working reading; absent auditory/temporal competence is a required completion limitation rather than a universal bar to supported observation. Do not lower the responsibilities or call the comprehensive AV layer complete. Keep affected music, delivery, bodily motion, sound/image ordering and fine editing claims OPEN or unverified, with source intervals, required observation, next owner and resolution condition.

Both owner-authorized independent teams, Codex and Gemini, operate under one complete-film declaration using `single_operation`, start=terminal=both active next tokens `RTTT_FILM_BD`. Each crew owns only its designated contribution; this Codex chat executes the Codex reading. Canonical accepted counts stay zero and `committed_high_water_mark: NONE`. No team freeze, internal adoption or branch publication advances them. The one common run remains open for the later separately authorized cross-model acceptance transaction; this phase does not execute it.

The standing principal, independent source-aware specialists and distinct critical reviewer responsibilities are defined in the method/contract, and native independent contexts are available. After final main integration, assign actual fresh participants, verify each participant's required channels, provide neutral source/frontier packets and freeze their source-first observations before interpretive release. Specialists/reviewers may expand beyond principal-selected material and inspect independent coverage samples. Ten separate initialized team ledgers and the film template are present; neither team shares mutable analytical state.

Technical QA exposure is disclosed. The source verifier saw sparse opening/ending identity images, selected early/middle/late PGS/source overlays and short machine transcript snippets; that participant is not an unexposed prospective reader. The principal integrator has read neutral QA wording, including the unresolved late chant reference, and independently viewed the middle PGS crop and end-credit still; do not manufacture unspoiled predictions about these details. New independent participants receive only the source and neutral assignment. No Gemini findings or audience/franchise interpretation was consumed.

## Shared-authorization clarification

A Gemini technical architecture objection to the initial draft correctly identified inconsistent wording: shared paths and namespaces covered both crews while several execution clauses named only Codex. The owner raised this specific operational issue before final activation integration. The final revision explicitly records both authorized independent teams, distinguishes this chat's Codex assignment from shared project authorization, and preserves the single run, common integrated basis, isolated ledgers, prerequisite gates and later cross-model acceptance. Only the architecture-objection section was inspected; Gemini analytical findings were not read.

## Independent review disposition

A source-aware architecture critic independently checked the neutral QA, governing policies and capability boundaries. The critic found supported-route activation justified while auditory/temporal completeness and canonical high-water remain pending. The integrator adopted the requirement to keep auditory inspection UNVERIFIED, continuous AV UNAVAILABLE, experimental reports separate, unknown spoken onset/latency explicit, the chant omission preserved and actual exposure recoverable. The same review removed an unnecessary implication of two separate architecture merge cycles: final activation may be part of this Phase A PR, while B strictly waits for integration of the final candidate.

This receipt is preparation evidence, not a narrative reading or semantic acceptance of any character, race, relationship, formal or musical claim. The [film run plan](UM_RTTT_FILM_RUN_PLAN.md) and [team contract](../00_Method/UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md) retain the full deliverable/freeze/publication boundary and the prohibition on cross-model acceptance, canonical ledger population, monographs and final synthesis in this phase.
