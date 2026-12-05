---
title: Maebashi Witches Audiovisual Coverage and Reconciliation Index
series: MAEBASHI
artifact_type: audiovisual_coverage_reconciliation_index
scope: Inspection coverage, participant exposure, visual and sound evidence retrieval, and reconciliation status
generation: V2
status: canonical
source_boundary: "TV E01–E12 WebRip technical inventory verified; MAEBASHI-E01 pilot accepted within MAEBASHI-V2-IND-AV-01 (1/12, draft_noncurrent); next MAEBASHI-E02"
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Maebashi Witches — AV coverage and reconciliation index

## State and responsibility

**Independent episodes accepted within the run: 1/12 (`MAEBASHI-E01`). Episode reconciliations accepted: 0/12. Indexed participant probe/stage receipts: 5 (E01). Accepted current-corpus V2 claims: 0 (run-local E01 candidate findings remain `draft_noncurrent`).**

This is initialized infrastructure for recording what each participant actually inspected, what prior analysis they saw, where visual and non-song sound evidence accumulates, and which evidence/acceptance obligations remain. It is not a second current entrypoint or a replacement claim ledger. See the [current map](../../MAEBASHI_CURRENT_STATE_AND_CORPUS_MAP.md), [architecture](../00%20Frameworks/MAEBASHI_SYNTHESIS_ARCHITECTURE_V2.md), [AV companion](../00%20Frameworks/MAEBASHI_CONTINUOUS_AV_COMPANION_METHOD_V2.md), and [reconciliation profile](../00%20Frameworks/MAEBASHI_AV_RECONCILIATION_PROFILE_V2.md).

Operational records may point to noncurrent independent candidates without promoting them. Before the whole-run freeze, blind participants receive only their neutral packet and permitted independent state. This repository-aware index and its eventual V1 links are not a shared analytical discussion board.

## 1. Per-participant capability and exposure receipt

Create an actual receipt in the relevant unit transaction or stage record, then index its path here. A principal's successful probe does not certify specialists or critic.

| Field group | Required information |
|---|---|
| Assignment | Run/stage/unit ID, participant ID, role, source and temporal boundary, responsibility and exact output home |
| Actual configuration | Requested and observed provider/surface/model/effort separately; observation basis and time; unexposed fields `UNKNOWN` or null |
| Access and perception | Access/decode test separately from a content-grounded synchronized AV probe; source ID, bounded interval, visible event, audible event, and their relationship |
| Required channels | Text, still detail, continuous audio, synchronized video, or measurement as the responsibility requires; pass/fail/unknown for each |
| Fidelity | Submitted image/video resolution and actual exposed effective sampling, audio transforms, rate or `UNKNOWN`, delivery segmentation, overlaps, dropped intervals |
| Knowledge exposure | Prior V1/project/episode/retrospective exposure, supplied packet/version, shared-board content, actual earlier run-local state, accidental exposure and containment |
| Independence | Fresh execution-context identity, source-first observation freeze, material seen before/after freeze, independent critical sampling scope |
| Outcome | Usable claim class, limitations, blocker/anomaly IDs, recheck or reassignment, actual receiver acceptance |

Do not certify freshness from a model switch, independence from provider diversity, or perception from file-opening/ffmpeg success. Known prior exposure cannot be erased by a fresh prompt; record it and replace the participant for genuinely blind responsibilities when needed. Unknown latent familiarity is disclosed as a limitation rather than claimed absent.

**Indexed participant receipts (E01 pre-lock entering-interval capability probes, 2026-12-05):**

All five E01 workers ran in genuinely separate Antigravity subagent execution contexts (`Model: inherit` requested; runtime transcript telemetry observed `model_id_observed: gemini-4-neon-xhigh` for all 5 workers; internal effort knob beyond model ID suffix `UNKNOWN`) and independently verified Neutral Worker Packet v2.0 (`SHA-256: d6dc11084291f25c0a9a3cd6184d8c6111f6271f5300ee14ab64a028cd88b380`) and the clean E01 entering-interval probe (`00:00:00.000`–`00:00:30.000`, `1280x720` H.264/AAC derived from `MAEBASHI-E01-RAW-WEBRIP`, `SHA-256: a87e3f1689976954918372f0d5ced138fbb4efbbc57e34a5c7281cd6b354dac7`). Mechanical transcript audit at the Stage 1 freeze (`2026-12-05T05:45:50Z`) confirmed `all_isolated: true` (`violations = 0` across all 5 transcripts, 113 independent source file reads). Every participant verified `continuous_av_inspection = PASS`, `audio_content_inspection = PASS`, `image_inspection = PASS`, `filesystem_read = PASS`, `filesystem_write = PASS`, observed effective visual sampling rate `1.0 fps` (plus targeted 1080p stills, subsecond ffmpeg bursts, and deterministic WAV measurements), and `blind_order_achieved = true`.

| Participant ID | Role | Probe Receipt SHA-256 | Observed Effective Visual Sampling | Required Channels | Exposure / Blind Order |
|---|---|---|---|---|---|
| `mw-principal-e01` | Principal AV Analyst & Run Integrator | `887c26416bab3b14cc89111bfd1c4be54f8a021edb625c05a67c61e1e8c34257` | `1.0 fps` + continuous Japanese audio | All 5 PASS | `blind_order_achieved: true` |
| `mw-jp-voice-char-e01` | JP Language, Voice & Character Specialist | `c2fe1911634f8539b29ca1429fa06a7500a2e5f8c0b7d31d76aceee7a435d48c` | `1.0 fps` + continuous Japanese audio | All 5 PASS | `blind_order_achieved: true` |
| `mw-music-sound-e01` | Music & Sound Specialist | `037dea97c1bfe273311c437d1355c9d99c76e8c3ae3703f15c86b2a6bf4799e7` | `1.0 fps` + continuous Japanese audio | All 5 PASS | `blind_order_achieved: true` |
| `mw-visual-acting-e01` | Visual Direction & Embodied Acting Specialist | `b748334b19d0098e53f74d53ef1d19995bbb076420b3014feb2d4fefa28f021d` | `1.0 fps` + continuous Japanese audio | All 5 PASS | `blind_order_achieved: true` |
| `mw-critic-e01` | Independent Critical Reviewer | `6ba7f356e1d8dd1ec60d0e66e1aad603fb046af98a039bf484dd237427c1317c` | `1.0 fps` + continuous Japanese audio | All 5 PASS | `blind_order_achieved: true` |

## 2. Unit coverage and transaction index

Each accepted unit needs a coverage record tied to exact source identities and the frozen transaction. Use `REQUIRED`, `OPTIONAL`, or `OUT_OF_SCOPE` for requirement, separately from inspection state `COMPLETE_FOR_DECLARED_SCOPE`, `PARTIAL`, `PENDING`, `UNAVAILABLE`, or `NOT_APPLICABLE`.

Record:

- Whole-unit principal coverage, exact inspected intervals and any gaps; current OP/ED, credits and post-credit narrative; previews separately classified and excluded from the current prospective interpretation unless explicitly admitted as paratext. Keep future-preview content out of the worker's first pass until the relevant prospective freeze.
- Specialist coverage by responsibility and actual intervals, not a duplicated claim that every worker watched everything.
- Critic's independent source sample, including material outside the principal's issue list, and any escalation to broader context.
- Japanese wording/speaker/lyric checks and unresolved source uncertainty for material claims.
- Complete frozen observation contributions, integration dispositions and run-local state deltas, including unchanged state only where meaningful.
- Source and claim obligations remaining, their analytical consequence, responsible owner and resolution condition.
- Unit reading/transaction paths and digests at freeze, acceptance within the independent run, next permitted unit, and separate publication/authority state.

For a whole-episode coverage claim, inspection of diagnostic or subset clips is `PARTIAL`. Faithful segmented delivery can satisfy whole-unit coverage when its inspected union covers every required interval in source order, with overlap, source mappings and no concealed gaps. Sampled stills are not continuous visual coverage. A provider's processing success is not evidence of the model's effective temporal resolution. Sparse or unknown sampling limits motion/microtiming claims even when the whole source was submitted.

**Indexed unit transactions:**

| Unit ID | Scope & Preview Quarantine | Stage 1 Freeze (`all_isolated`) | Critic Review & Dispositions | Independent Artifacts & SHA-256 (`draft_noncurrent`) | Pilot / Closeout Status |
|---|---|---|---|---|---|
| `MAEBASHI-E01` | `00:00:00.000`–`00:23:34.950` (`seg01`–`seg06`, `COMPLETE_FOR_DECLARED_SCOPE`); preview `00:23:34.950`–`00:23:41.010` `OUT_OF_SCOPE` / `QUARANTINED_PARATEXT` (uninspected) | `2026-12-05T05:45:50Z`, `true` (5/5 workers `gemini-4-neon-xhigh`, 0 violations) | 11 findings (`1 BLOCKING`, `6 MATERIAL`, `4 MINOR`); all 11 verified (`post-review`) & `ACCEPT_IN_FULL` (incl. `CRIT-FIND-E01-001` refuting 3-worker false consensus on custard manju at `21:56–21:58`) | [Reading](../02%20Sequential%20Episode%20Readings/Independent%20AV/MAEBASHI_V2_E01_INDEPENDENT_AV_READING.md) (`61c0f6d0...`); [Transaction](Independent%20AV/MAEBASHI_V2_E01_UNIT_TRANSACTION.md) (`64611864...`); [Run State](../03%20Longitudinal%20Ledgers/Independent%20AV/MAEBASHI_V2_INDEPENDENT_STATE.md) (`60af861e...`) | `ACCEPTED_WITHIN_INDEPENDENT_RUN`; pilot `CONDITIONALLY ADEQUATE` -> 5 procedural upgrades adopted for E02–E12 |

**E01 Pilot Procedural Upgrades Adopted for E02–E12:**
1. Mandatory multi-frame subsecond bursts (not single pre-movement frames) for any `post-release` physical-action reconciliation.
2. Explicit visual-vs-acoustic attribution tags (`ONSCREEN_LIP`, `TIMBRE_ONLY_REAR_OR_OVERHEAD`, `OFFSCREEN_TIMBRE`, `OPEN`) on non-frontal/rear/overhead dialogue shots.
3. Targeted isolated-WAV lyric spot-checks on vocal songs before recording zero subtitle divergence.
4. Explicit offscreen-gap duration disclosure whenever linking separated visual shots of a posture or emotional hold.
5. Full-resolution 1080p still verification of load-bearing onscreen credits/signage/text prior to Stage 1 freeze.

## 3. Visual and sound evidence retrieval

This section is the cumulative retrieval home for recurring formal observations that do not belong in a standalone principal ledger. Index a claim's evidence rather than maintaining a competing formulation. The [central locator/claim ledger](../03%20Longitudinal%20Ledgers/MAEBASHI_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER.md) owns `LOC`, `OBS`, and `CLM` identities and revisions. During independent work, the corresponding records remain in isolated run-local state and frozen transactions; this index may record their operational coverage without publishing their conclusions as current.

| Evidence family | Required analytical distinctions | Destination beyond this index |
|---|---|---|
| Shot, framing, editing, camera movement | Observed formal sequence, contextual function, technical sampling limits, alternatives such as routine production convention | Audiovisual specialist and source-facing reading |
| Bodily acting, gesture, gaze, choreography | Motion trajectory versus selected pose; visible action versus inferred emotion; role of temporal/sound alignment | Character/relationship claims and AV specialist |
| Place, objects, color, photography, local representation | Literal object/space, focalization, recurrence/variation, geographic claim versus depicted setting, unknown external referent | AV or earned place/photography specialist |
| Ambience, effects, silence, sound perspective | Actual audible signal, low level versus absent sound, listener access, acoustic location, mix/derivative limits | AV specialist and scene/character interpretation |
| Score and sound bridges | Cue onset/offset, interaction with speech/image, continuity, recurrence and transformation | Music ledger for recurring musical claims; AV specialist for cross-channel form |

A real index entry contains its stable evidence/claim IDs, unit and calibrated interval, source object/track, observation channel and fidelity, formal category, local-only or recurring status, recurrence/counterexample locators, current analytical owner, candidate/current authority, and source-facing argument link. Broad production-intent or real-location claims require their own admitted evidence; recurring style alone does not establish intent or external fact.

**Formal-evidence index entries (candidate run-local routing, `draft_noncurrent`):**
- `MAEBASHI-E01`: Run-local visual direction (`VA-FORM-E01-001`–`012`, `VA-ACT-E01-001`–`008`, `VA-SPACE-E01-001`–`005`, `diag01`–`diag07` subsecond motion bursts) and non-song soundscape/WAV evidence (`MS-SND-E01-001`–`016`, deterministic RMS/onset measurements) are indexed in [MAEBASHI_V2_INDEPENDENT_STATE.md](../03%20Longitudinal%20Ledgers/Independent%20AV/MAEBASHI_V2_INDEPENDENT_STATE.md) §8 and [MAEBASHI_V2_E01_UNIT_TRANSACTION.md](Independent%20AV/MAEBASHI_V2_E01_UNIT_TRANSACTION.md). Canonical current-corpus promotion awaits post-freeze V1 reconciliation.

## 4. Required evidence queue

Each unresolved obligation records an ID, affected source/claim, required observation, exact interval or why it is unknown, appropriate lane/fidelity, effect on completion, next owner and acceptance condition. Reuse anomaly IDs for technical defects. Do not reclassify required work as optional to make a gate pass.

**Actual evidence obligations:** E01 closed cleanly within `MAEBASHI-V2-IND-AV-01` with zero blocking evidence gaps; optional open prospective hypotheses (`MAEBASHI-V2-HYP-0001` onward) and standing fansub-subtitle check flags (`DIV-E01-001`–`007`) are preserved in [MAEBASHI_V2_INDEPENDENT_STATE.md](../03%20Longitudinal%20Ledgers/Independent%20AV/MAEBASHI_V2_INDEPENDENT_STATE.md). Next required unit: `MAEBASHI-E02`.

## 5. Independent-run freeze and V1 release

The release receipt must identify the complete set and hashes of independent unit readings, transaction contributions/deltas, final run-local state, completion/role-gap audit, material specialist work, and independent whole-run retrospective. Record the actual freeze and V1 release times and participants' exposure transitions. No V1 claim, correction list, or completed-series character portrait enters the independent team before this receipt verifies the whole intended boundary.

If an exposure breach occurs, record who saw what and when. Do not retroactively label contaminated findings blind; reassign uncompleted blind work or transparently reclassify the affected comparison. Preserve useful findings with their real provenance rather than deleting evidence of the breach.

**Independent-run freeze:** not performed. **V1 release:** not performed.

## 6. Reconciliation and acceptance index

Index actual records under `Reconciliation/MAEBASHI_V2_E01_V1_RECONCILIATION.md` through E12 when created. Each entry names:

- V1 baseline commit/file/section and applicable later correction;
- independent claim/evidence records and their frozen horizon;
- audited claim scope and residual unaudited claims;
- diagnostic source rechecks, disagreement and disposition;
- current ledger/specialist targets and propagation status;
- acceptance decision, reviewer, unresolved mandatory versus optional work, and authority boundary.

Claim dispositions belong in the central revision ledger. Evidence confirmation is not a vote, and an `OPEN` disagreement is not a failed attempt that must be repeated until one preferred answer wins. The reconciliation profile specifies the bounded escalation cycle.

**Reconciliation records:** none. No current V2 claim has superseded or qualified V1 through this index.

## Maintenance and handoff

The coordinator maintains operational coverage/exposure; the integrator maintains accepted evidence and reconciliation routes. Serialize writes. Preserve original receipts and frozen statements, appending corrections when necessary. Carry unresolved obligations into source-unit and synthesis handoffs with exact scope and actual access status. Keep raw media, private source locations and unnecessary runtime logs out of the public corpus.
