---
title: "ROAD TO THE TOP — independent Blu-ray film reading template"
artifact_id: UM_RTTT_FILM_ANALYSIS_TEMPLATE
artifact_type: analysis_template
series: uma-musume
installment: road-to-the-top
generation: V1
version: "1.1"
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
source_boundary: "Blu-ray theatrical film only; no substantive observations in this template"
created: 2026-12-04
last_updated: 2026-12-04
source_unit: RTTT_FILM_BD
recommended_reasoning_class: SUBSTANTIVE_ANALYSIS
---

# Independent Blu-ray film reading template

**TEMPLATE ONLY — no source reading, synopsis, scene, claim or completion result recorded.** The complete film is one substantive source unit, with a continuous clock and resumable sequence checkpoints. Start at the [canonical entrypoint](../../../CURRENT_STATE_AND_CORPUS_MAP.md), [governing method](../00_Method/UM_RTTT_ANALYTICAL_METHOD.md), [film-run plan](../05_Run_State/UM_RTTT_FILM_RUN_PLAN.md) and [independent-team contract](../00_Method/UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md).

Create the actual reading only after the architecture has been integrated into `main` and the execution gate is satisfied. Place it in the selected team's own `07_Pre_Reconciliation/codex/` or `07_Pre_Reconciliation/gemini/` package, relative to the installment root. Rebase copied links. The substantive reading must carry `artifact_type: deep_reading`, a unique team-qualified artifact ID, `status: draft_noncurrent`, `supersedes: []`, `superseded_by: []`, and `do_not_use_as_current_authority: true`. Set literary-evidence metadata to the actual bounded analytical role rather than implying that this empty template is evidence. No status change alone turns a template into a reading.

## Identity, analytical basis and entering boundary

Complete the identity and actual access record before substantive inspection. `UNSET` and `UNASSIGNED` below are intentional non-records, not successful checks. There is one project execution declaration at the canonical entrypoint; this team record creates no second `sequential_execution` declaration.

```yaml
source_unit: RTTT_FILM_BD
source_id: UM-RTTT-2024-FILM-BD-W01
source_sha256: UNSET_VERIFIED_MANIFEST_HASH
edition: BLU_RAY_THEATRICAL_FILM
analytical_basis_commit: UNSET_VERIFIED_INTEGRATED_PHASE_A_COMMIT
team_owner: UNSET_CODEX_OR_GEMINI
team_namespace: UNSET_CX_OR_GM
admission_and_readiness_refs: []
source_clock: SOURCE_PRESENTATION_TIME_ZERO
clock_calibration_ref: UNSET
inspection_lanes_and_capability_receipts: []
principal_and_integrator: UNASSIGNED
independent_specialists: []
distinct_independent_critical_reviewer: UNASSIGNED
authorized_source_frontier: COMPLETE_FILM_ONLY
entering_state_freeze_ref: UNSET
actual_prior_source_exposure: UNSET
other_team_exposure: UNSET
independence_mitigation: UNSET
canonical_acceptance: PENDING_CROSS_MODEL_RECONCILIATION
```

Record observed model and reasoning settings only where actually exposed. The principal inspects the complete film through adequate declared routes; specialists and the reviewer inspect source material proportional to their assignments. Japanese text, still images, audio-only inspection, deterministic measurements, bundle-mediated inspection and synchronized continuous AV retain distinct evidentiary responsibilities. A decoded movie or an audio-model response is not proof of synchronized audiovisual perception.

## Current-unit story synopsis — finalize after prospective captures freeze

Write coherent, source-bounded prose explaining the opening circumstances, named participants and stakes, consequential actions and decisions, causal turns, major disclosures and state at the film's ending. Preserve physical event mechanics where observed. Distinguish depicted events, recollection, testimony, uncertain attribution and conjecture. Cite material events through stable scene/observation IDs without replacing the prose with a table. This synopsis may disclose the complete film, so it must not be shown to an earlier-checkpoint reader before that reader's freeze. No synopsis is supplied by this template.

## Chronological sequence checkpoints

Create checkpoints from observed dramatic situations, changes of place, time, focalization and consequential action. Keep source presentation order separate from inferred fictional chronology. Checkpoints are internal working boundaries within one film, not four inherited episodic units.

| Team checkpoint ID | Source interval / precision | Entering knowledge and hypothesis freeze | Inspected channels and actual coverage | Consequential turn / exit state | Frozen contribution refs and resume position |
| --- | --- | --- | --- | --- | --- |

Use half-open source intervals `[start,end)` with integer milliseconds and readable `HH:MM:SS.mmm`. Preserve PTS/time-base, sample positions and derivative offsets when a claim needs finer timing. A neutral witness/interval anchor supports later source retrieval; it does not equate independently generated scene or claim IDs. Preserve earlier checkpoint captures when later sequences alter their interpretation.

## Scene chronology and feature-length construction

| Team scene ID | Source interval / neutral anchor | Depicted action and named participants | Focalization / knowledge boundary | Causal or disclosure function | Observation IDs |
| --- | --- | --- | --- | --- | --- |

Analyze the film's preparation, transitions, anticipation, climaxes, pauses and aftermath across the full running time. Explain how later passages recontextualize earlier ones when supported, keeping earlier prospective interpretations recoverable. Do not import episodic divisions, franchise information or historical outcomes as if they were observations from this edition.

## Visual direction, animation, editing and audiovisual construction

For consequential passages, record inspected composition, staging, runner positions, expressions, bodily performance, simulated camera movement, cuts and durations, sound perspective, voice and exertion, music entry/development/release, and aftermath. Distinguish a static endpoint, a measured boundary, an auditory observation, a continuous audiovisual observation and an interpretation of dramatic function.

| Team OBS ID | Source interval and witness | Observed detail | Lane / capability receipt / actual coverage | AV or race ledger ref | Missing channel / competing explanation |
| --- | --- | --- | --- | --- | --- |

For audio-model contributions, retain the source and derivative hashes, selected stream, source interval, model/request identity where observed, prompt/exposure scope, raw response receipt in the external evidence plane, adopted bounded findings and verification limits. No raw response or full source transcript is copied into public Git. Verified audio-only observations may support sound and delivery within their scope; image–music synchronization and motion still need adequate corresponding evidence. Preserve unresolved temporal, musical, motion and performance questions explicitly.

## Character and directed relationship changes

| Team CS/RS ID | Named character or directed pair | Entering state / context | Observed behavior or explicit statement | Interpretation / strongest alternative | Exit state / later disclosure | OBS/CLM refs |
| --- | --- | --- | --- | --- | --- | --- |

Investigate Narita Top Road, Admire Vega and T.M. Opera O as individuals, adding other evidenced people without a fixed eligibility roster. Retain ordinary conduct, preferences, speech habits, self-reference and address, attention, cognition, decisions, coping, contextual variation, interpersonal asymmetry, contradictions and developmental change. A self-report is evidence of a statement; an inferred motive remains inference. Do not substitute an abstract theme for a differentiated portrait or produce final monographs in this phase.

Assess friendship, admiration, rivalry, recognition, intimacy and possible romantic subtext as distinct source-grounded possibilities with contrary evidence and uncertainty. Emotional intensity alone establishes none of these. Keep a character's scene-level knowledge separate from the principal's film-end knowledge and from accepted project knowledge.

## Japanese dialogue and translation-sensitive evidence

| Team OBS ID / interval | Speaker / addressee | Brief Japanese anchor | Text/audio provenance and confidence | Literal / contextual translation | Material ambiguity and next check |
| --- | --- | --- | --- | --- | --- |

Use the identified Japanese text route, preserving OCR, ASR and listening-transcription provenance and uncertainty. Compare consequential wording against the better witness rather than silently smoothing it. Separate speech, commentary, onscreen text, lyrics and nonverbal vocalization. Quote only what the bounded argument requires; full subtitles and lyrics remain outside Git.

## Racing and competitive performance

| Team RACE ID | Depicted participants and phases | Spatial, temporal and sound construction | Character stakes and aftermath | OBS/CS/RS/CLM refs | Required verification / counterreading |
| --- | --- | --- | --- | --- | --- |

Explain how the film constructs athletic performance and the viewer's experience beyond a finishing order. Separate observed tactics from editorial impressions and inferred emotion. Real racing history and edition comparison are optional future work outside the present operation; neither supplies unseen film mechanics or results.

## Claims, alternatives and unresolved research

| Team CLM/HYP ID | Named-subject proposition / epistemic state | Supporting OBS refs | Adverse evidence / strongest alternative | Confidence and actual source frontier | Discriminating check / disposition |
| --- | --- | --- | --- | --- | --- |

Link tests to the stable shared research-question IDs while keeping team-refined hypotheses and answers local. Distinguish direct observation, explicit statement, inferred state, grounded interpretation and tentative hypothesis. Record absence only where actual inspection and an opportunity make it evidence. Preserve consequential rejected or revised formulations with their original IDs and source/knowledge boundary.

## Independent participant assignments and observation freezes

| Participant / independent context | Assignment and reasoning class | Actual source/intervals/channels inspected | Interpretive exposure before source and before freeze | Independent observation freeze / content digest | Limits and later exposure |
| --- | --- | --- | --- | --- | --- |

Specialists form source-located observations and alternatives before receiving the principal's interpretation. The distinct critical reviewer inspects decisive material independently before reading claims where practical, then tests material claims, omissions, counterevidence and actual coverage. Preserve any premature exposure and the specific findings it affects; do not relabel informed agreement as independent corroboration.

## Critical review and internal reconciliation

| Contribution or objection ID | Independently inspected source and finding | Affected observation / claim | Integrator disposition and source-grounded reason | Preserved disagreement / required reinspection | Revised artifact refs |
| --- | --- | --- | --- | --- | --- |

Preserve significant findings, corrections, counterexamples and useful detail. Use adopted/qualified/rejected/open dispositions and the claim-transition vocabulary where a formulation changes. A generic “review passed” receipt does not establish source awareness, meaningful independence or semantic completeness. This is internal reconciliation within the selected team; cross-model reconciliation remains outside the phase.

## Evidence coverage and unresolved verification queue

| Required channel or responsibility | Full-film requirement | Actual inspected intervals / artifacts | Contributor and capability receipt | Gap / affected claims | Next neutral verification question |
| --- | --- | --- | --- | --- | --- |

The principal's complete-film coverage must be recoverable from actual inspected evidence rather than extraction counts. Report omissions, sampling rates, unsupported rapid motion, untranslated cues, unresolved source clock issues and unavailable listening/AV routes. A partial or channel-bounded reading remains accurately incomplete for affected responsibilities; supported findings survive without manufacturing the missing observations.

## Five ledger and research write-through

| Responsibility | Team-local output path | Material added/revised or explicit no-change result | Review / consistency result | Remaining obligation |
| --- | --- | --- | --- | --- |

Write through to the selected team's scene/evidence, character/directed-relationship, claim/interpretation, race/competition, and AV/motif/performance ledgers. Keep the shared canonical ledgers empty during independence. Record team-local research tests and unresolved hypotheses without adjudicating the other team's register.

## Freeze manifest, closeout and cross-model handoff

Record the exact integrated architecture basis, source hashes and calibrated clock, participant assignments and actual exposure, checkpoint freezes, complete named artifact list and content hashes, internal-review dispositions, coverage and unresolved queue, and the final observation/interpretation freeze time. Keep neutral technical provenance separate from interpretive findings. Use the repository handoff contract and its producer closeout for the full packet; an abstract alone is insufficient.

Before closeout, perform the bounded name-and-reference check on the synopsis, a substantial middle section and exit account, expanding to major relationships where needed. Record sampled scope and supported repairs without rewriting earlier frozen knowledge. Check that all team artifacts retain noncurrent authority metadata and accurate artifact types.

Freeze the completed team package before exposure to the other team's analytical work. Publish only the selected team's artifacts through the continuing series branch and required exact-head audit; record actual publication and audit results without inventing commits or treating a branch push as `main` integration. Stop at the frozen, published independent package or a precisely documented material evidence/publication blocker. Final monographs, accepted canonical ledger population, definitive synthesis, cross-model reconciliation and accepted high-water advancement require the later separately authorized phase.
