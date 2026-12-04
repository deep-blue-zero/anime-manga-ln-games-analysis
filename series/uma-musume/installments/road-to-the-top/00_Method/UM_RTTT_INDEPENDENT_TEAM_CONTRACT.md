---
title: "ROAD TO THE TOP — independent-team evidence contract"
artifact_id: UM_RTTT_INDEPENDENT_TEAM_CONTRACT
artifact_type: analytical_execution_contract
series: uma-musume
installment: road-to-the-top
generation: V1
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
source_boundary: "Supplied Blu-ray theatrical film only; independent noncurrent readings before cross-model reconciliation"
created: 2026-12-04
last_updated: 2026-12-04
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Independent-team evidence contract

This contract implements the [method](UM_RTTT_ANALYTICAL_METHOD.md) and [architecture](UM_RTTT_SYNTHESIS_ARCHITECTURE.md) for two independent readings of the same film. The [series entrypoint](../../../CURRENT_STATE_AND_CORPUS_MAP.md) remains the only current execution declaration. The integrated Phase A revision, not a team's subsequent branch tip, is the common analytical basis. Record its exact full commit in each team's checkpoint before source reading. An integration receipt may live beside the film run plan; commit/publication facts do not belong in entrypoint prose.

## Shared authorization and team assignment

The owner's project operation authorizes both independent crews: Codex writes only `07_Pre_Reconciliation/codex/`, and Gemini writes only `07_Pre_Reconciliation/gemini/`. Both begin substantive reading only after the final Phase A architecture/activation is integrated into main and their actual source/execution prerequisites hold. There is one shared project-level film declaration, not one canonical run per crew. This Codex chat is assigned the Codex analytical contribution and common Phase A preparation; it does not execute or manage Gemini's reading. Both packages remain noncurrent pending separately authorized cross-model acceptance.

## Source unit and clocks

`RTTT_FILM_BD` denotes the entire supplied film. `UM-RTTT-2024-FILM-BD-W01` identifies its actual hash-bound witness. Neither identifier implies verification against an official master. The [inventory](../01_Sources/UM_RTTT_SOURCE_INVENTORY.md) owns byte identity, stream configuration, edition evidence and limitations.

Use the continuous film source clock `HH:MM:SS.mmm`, with a second machine form of integer source milliseconds. Retain source PTS/time-base and selected stream indices where relevant. Intervals are half-open `[start_ms,end_ms)`; single stills use their actual PTS or a qualified requested-seek value. No scene, checkpoint or flashback resets the clock. A derivative states its own hash, exact source interval, transform, offset and any drift/precision limitation. Container duration is not automatically the final video/audio extent.

Create sequence checkpoints in presentation order at actual changes of dramatic action, setting, time or focalization. A checkpoint stores the last inspected source position per channel and participant, current hypotheses frozen before the next exposure, unresolved work and next source interval. It is an internal resumability boundary, not another primary source unit or an accepted high-water advance. Attributions about character knowledge retain their scene horizon; a full-film synopsis is finalized only after prospective captures freeze.

## Ownership and authority

| Surface | Writer and role |
| --- | --- |
| `07_Pre_Reconciliation/codex/` | Codex crew only after Phase A; five local ledgers and contributions |
| `07_Pre_Reconciliation/gemini/` | Gemini crew only after Phase A; five separate local ledgers and contributions |
| `03_Ledgers/` and shared research/readiness/source state | Accepted-state homes; remain unpopulated by either independent crew |
| Shared method, source records, templates and run declaration | Phase A architecture/preparation operator; no unilateral team modification after Phase A |

Every analytical working artifact carries `status: draft_noncurrent`, `supersedes: []`, `superseded_by: []`, and `do_not_use_as_current_authority: true`. Use accurate roles: the integrated team film reading is `artifact_type: deep_reading`; ledgers are ledgers, specialist observations contributions, reviews review records and checkpoints checkpoints. Noncurrent status does not exempt a reading from initiation/admission validation. Operational team state uses `stage_state`, `team_checkpoint` and `freeze_state`; no team creates a second `sequential_execution` declaration.

Phase A initializes both empty team ledger schemas without analytical findings. Each team thereafter writes only its own area and one integrator owns each mutable team ledger. No crew reads the other's analytical artifacts, messages, review results or interpretive PR content until its independent observation and interpretation freeze. Neutral source metadata and the integrated common architecture may be shared. A publication operator can reconcile repository history without exposing the analytical crew to the other team's findings; the operator must not relay those findings.

## Noncolliding identities and common evidence envelope

Team namespaces are `CX` for Codex and `GM` for Gemini. New IDs use `RTTT-BD-<team>-<kind><ordinal>`; examples are `RTTT-BD-CX-SC001`, `RTTT-BD-CX-OBS0001`, `RTTT-BD-CX-CS0001`, `RTTT-BD-CX-RS0001`, `RTTT-BD-CX-CLM0001`, `RTTT-BD-CX-RACE01`, `RTTT-BD-CX-HYP0001` and `RTTT-BD-CX-Q0001`. The equivalent GM IDs are distinct. Participant-level notes allocate a kind/ordinal range or append a stable participant suffix documented before use. Never reuse rejected IDs, silently renumber frozen rows or treat matching ordinals as corresponding evidence.

Historical episodic IDs retain their identity and are not mapped to film evidence by arithmetic. The shared research register's existing `RTTT-HYP...` IDs remain question identities, not jointly accepted claims. Each team may cite them while recording its own answers under its namespace.

All five ledger responsibilities retain their specialized columns and add this common envelope through columns or an explicit joined record:

| Field group | Required content |
| --- | --- |
| Identity | Record ID, team, participant, analytical role, revision and creation/freeze stage |
| Source | Unit `RTTT_FILM_BD`, source ID, source SHA-256, edition, Japanese language route, selected streams |
| Locator | Scene/checkpoint, integer start/end ms and display clock, cue/frame/shot/clip reference, derivative hash/mapping and achieved precision |
| Inspection | Actual lane, content inspected by whom, complete/partial interval coverage, sampling, capability receipt and limitations |
| Attribution | Named subjects, speaker/recipient where established, character and analyst knowledge horizons |
| Evidence type | Direct observation; explicit character statement; inferred state; grounded interpretation; tentative hypothesis; external context; or unavailable/unverified |
| Reasoning | Concise observation or proposition; brief Japanese anchor plus translation where consequential; support/adverse IDs; credible rival account; uncertainty and reason |
| Lineage | Originating independent contribution/freeze, later exposure, review/disposition/revision links, downstream dependencies |

Confidence does not replace evidence type. A character statement establishes that the statement occurs, not that its content is true. Audio observer text is an attributed model report linked to source bytes, never the source itself. Cross-agent agreement based on one report is dependent evidence.

For stable later reconciliation, the neutral anchor tuple is `(source_sha256, video_stream, audio_stream, start_ms, end_ms, cue_or_frame_ref)`. Preserve each original ID and anchor independently; differing segmentation is allowed. Later reconciliation creates explicit many-to-many mappings from team IDs to an accepted observation/claim, recording match type, disputed premises, reviewer and decision. No automatic ID collapse, consensus promotion or cross-model mapping is performed during independent reading.

## Independent participants and order

Each crew records an accountable principal/integrator, one or more independent source-aware specialists and a distinct critical reviewer. For this feature film distribute source-language/performed characterization, psychology/directed relationships, cinematic form, sound/music/voice and racing responsibilities according to verified capability. Roles may be grouped proportionally; duplicate summaries do not count as specialization. Use `SUBSTANTIVE_ANALYSIS` for source reading and review, with justified escalation for dense interpretation or integration; mechanical source work can use `BOUNDED_STANDARD` or `ROUTINE_FAST`. Preserve observed model/effort facts only.

Give each participant the integrated architecture, neutral source route and assignment before any principal interpretation. Participants independently inspect material proportional to their task, form observations and alternatives, and freeze those records before receiving another participant's claims. The principal must inspect the complete film through adequate routes. Record prior exposure, assignment, exact inspected intervals/channels, observation freeze hash/time, claim exposure and subsequent amendments. An exposed contribution remains usable with disclosure but receives no unearned independent or prospective credit.

The critical reviewer independently inspects diagnostic source material before seeing claims, then tests consequential interpretations, omissions, locators, knowledge boundaries, ordinary-life and counterexample evidence. The integrator preserves every material contribution and review issue with `PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT` or `OPEN`, supporting source IDs, reasons and downstream effects. Unresolved required evidence stays unresolved. Internal reconciliation is required; cross-model reconciliation is separately authorized later.

## Channels and API audio

Prefer verified `CONTINUOUS_AV` for the film's temporal construction. Record its actual effective visual sampling rate or `UNKNOWN`. `TEXT` verifies Japanese wording; `STILL_IMAGE` verifies particular frames; `BUNDLE_MEDIATED` combines sampled images and aligned text; a verified audio-only route inspects auditory content. Separate audio plus stills never becomes native continuous AV. Signal measurements establish bounded quantities, not emotion or musical meaning.

The owner authorized OpenAI API audio calls on 2026-12-04 with no spending ceiling. Reuse existing authorized infrastructure, verify the exact endpoint/model/account route and qualify it on task-appropriate material. Preserve source/clip hashes, selected streams, prompts, raw responses, returned model, request identity, usage and estimated cost outside public Git; publish only concise sanitized provenance and adopted findings. Transcription endpoints supply machine text, not independent delivery/music inspection. Existing cache and request journals must remain intact; never replay uncertain requests or invent accounting. Operational tool caps may remain protective batching limits, without falsely calling them owner budget limits.

Queue unsupported movement, performance, timing and music-image questions with source intervals, affected claims, REQUIRED/OPTIONAL status, missing observation, next owner and resolution condition. Missing channels limit the corresponding claims and completion statements; preserve supported findings. No new episode, external interpretation or franchise material fills the gap.

## Frozen package and handoff

Each team's package contains its complete integrated independent film reading; the five populated local ledgers (or truthful no-observation outcomes); research questions/hypotheses; source-aware specialist contributions; independent critical review and internal reconciliation; evidence-channel coverage and verification queue; provenance/clock calibration; checkpoint/exposure and analytical freeze manifest; and one cross-model handoff packet using the repository [stage handoff template](../../../../../governance/source-policies/templates/MANGA_ANIME_ANALYTICAL_STAGE_HANDOFF_TEMPLATE.md).

Freeze observation records before internal interpretation exposure; freeze the internally reconciled full contribution before any cross-model exposure. The manifest identifies the exact integrated architecture commit, source hash, all output paths/bytes/SHA-256 except itself, participation/exposure, channel coverage, unresolved claims, and completion limitations. Record its own digest externally or in the publication receipt. A later correction creates an attributable addendum/manifest revision preserving frozen bytes. The handoff includes full substantive artifacts, source/knowledge boundaries, permitted next action, required unresolved work and receiving acceptance criteria; an abstract alone is insufficient.

Publish exact owned paths through the continuing branch and existing PR, current remote-head reconciliation, non-force push, author preflight and exact-head audit. Preserve other commits. Each crew finishes its independent-reading phase at its own frozen published package or a documented material evidence/publication blocker. This Codex execution finishes at the Codex package. Neither a team freeze nor publication advances the project's canonical analytical high-water. Monographs, definitive specialist/final synthesis, shared accepted ledgers and cross-model adjudication remain beyond this phase.
