---
title: "Uma Musume — current state and corpus map"
artifact_id: UM_CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
series: uma-musume
installment: road-to-the-top
generation: V1
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
source_boundary: "Supplied Blu-ray theatrical film only; independent noncurrent readings before cross-model acceptance"
created: 2026-11-22
last_updated: 2026-12-04
recommended_reasoning_class: BOUNDED_STANDARD
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: installments/road-to-the-top/00_Method/UM_RTTT_ANALYTICAL_METHOD.md
  synthesis_architecture: installments/road-to-the-top/00_Method/UM_RTTT_SYNTHESIS_ARCHITECTURE.md
  method_status: canonical
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_ledgers_initialized: true
  required_day_one_infrastructure:
    - installments/road-to-the-top/01_Sources/UM_RTTT_SOURCE_INVENTORY.md
    - installments/road-to-the-top/03_Ledgers/UM_RTTT_SCENE_EVIDENCE_LEDGER.md
    - installments/road-to-the-top/03_Ledgers/UM_RTTT_CHARACTER_AND_RELATIONSHIP_STATE_LEDGER.md
    - installments/road-to-the-top/03_Ledgers/UM_RTTT_CLAIM_INTERPRETATION_LEDGER.md
    - installments/road-to-the-top/03_Ledgers/UM_RTTT_RACE_COMPETITION_LEDGER.md
    - installments/road-to-the-top/03_Ledgers/UM_RTTT_AV_MOTIF_PERFORMANCE_LEDGER.md
    - installments/road-to-the-top/04_Research/UM_RTTT_RESEARCH_QUESTIONS.md
    - franchise/UM_FRANCHISE_INTEGRATION_REGISTER.md
    - installments/road-to-the-top/00_Method/UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md
    - installments/road-to-the-top/02_Episodes/UM_RTTT_FILM_ANALYSIS_TEMPLATE.md
    - installments/road-to-the-top/05_Run_State/UM_RTTT_FILM_READINESS_ACTIVATION.md
    - installments/road-to-the-top/07_Pre_Reconciliation/codex/README.md
    - installments/road-to-the-top/07_Pre_Reconciliation/gemini/README.md
    - installments/road-to-the-top/07_Pre_Reconciliation/codex/03_Ledgers/UM_RTTT_SCENE_EVIDENCE_LEDGER.md
    - installments/road-to-the-top/07_Pre_Reconciliation/codex/03_Ledgers/UM_RTTT_CHARACTER_AND_RELATIONSHIP_STATE_LEDGER.md
    - installments/road-to-the-top/07_Pre_Reconciliation/codex/03_Ledgers/UM_RTTT_CLAIM_INTERPRETATION_LEDGER.md
    - installments/road-to-the-top/07_Pre_Reconciliation/codex/03_Ledgers/UM_RTTT_RACE_COMPETITION_LEDGER.md
    - installments/road-to-the-top/07_Pre_Reconciliation/codex/03_Ledgers/UM_RTTT_AV_MOTIF_PERFORMANCE_LEDGER.md
    - installments/road-to-the-top/07_Pre_Reconciliation/gemini/03_Ledgers/UM_RTTT_SCENE_EVIDENCE_LEDGER.md
    - installments/road-to-the-top/07_Pre_Reconciliation/gemini/03_Ledgers/UM_RTTT_CHARACTER_AND_RELATIONSHIP_STATE_LEDGER.md
    - installments/road-to-the-top/07_Pre_Reconciliation/gemini/03_Ledgers/UM_RTTT_CLAIM_INTERPRETATION_LEDGER.md
    - installments/road-to-the-top/07_Pre_Reconciliation/gemini/03_Ledgers/UM_RTTT_RACE_COMPETITION_LEDGER.md
    - installments/road-to-the-top/07_Pre_Reconciliation/gemini/03_Ledgers/UM_RTTT_AV_MOTIF_PERFORMANCE_LEDGER.md
  sequential_analysis_lock: OPEN
  next_permitted_operation: RTTT_FILM_BD
sequential_execution:
  mode: single_operation
  unit_type: film
  authorized_teams: [codex, gemini]
  authorized_start: RTTT_FILM_BD
  terminal_boundary: RTTT_FILM_BD
  committed_high_water_mark: NONE
  next_candidate_operation: RTTT_FILM_BD
  confirmation_between_units: false
  run_state: active
  authorization_reference: installments/road-to-the-top/05_Run_State/UM_RTTT_FILM_RUN_PLAN.md
source_admission: INDEPENDENT_FILM_READING_ONLY
run_authorization: TWO_INDEPENDENT_FILM_READINGS_AFTER_PHASE_A
execution_profile:
  profile_scope: CODEX_PHASE_A_PREPARATION_RUNTIME_ONLY
  other_team_capabilities: VERIFY_IN_OWN_TEAM_CHECKPOINT
  inspection_lanes: [TEXT, STILL_IMAGE, BUNDLE_MEDIATED]
  source_transport: VERIFIED
  filesystem_read: VERIFIED
  image_inspection: VERIFIED
  audio_content_inspection: UNVERIFIED
  continuous_av_inspection: UNAVAILABLE
  auditory_observer_mode: EXPERIMENTAL_UNQUALIFIED
  required_temporal_and_auditory_gaps: PENDING_CLAIM_APPROPRIATE_VERIFICATION
  readiness_receipt: installments/road-to-the-top/05_Run_State/UM_RTTT_FILM_READINESS_ACTIVATION.md
accepted_film_readings: 0
accepted_episode_readings: 0
accepted_primary_observations: 0
---

# Current state and corpus map

Canonical root: `series/uma-musume/`. The sole intended primary narrative corpus is the **supplied Blu-ray theatrical edition of ROAD TO THE TOP**, treated as one complete film source unit `RTTT_FILM_BD` with a continuous film clock. The original 2023 episodes remain historical source records, without present availability or admission implied; they are not completion prerequisites. No edition comparison, other franchise installment or historical race source is admitted by this operation.

**SEQUENTIAL_ANALYSIS_LOCK = OPEN.** The V1 governing pair and five cumulative responsibilities are retained, with separate initialized team-local schemas. **Zero canonically accepted film readings, scene observations or interpretations.** The one active project-level film operation authorizes both Codex and Gemini crews to conduct their independent working readings through each crew's verified evidence routes. The [readiness activation](installments/road-to-the-top/05_Run_State/UM_RTTT_FILM_READINESS_ACTIVATION.md) records source/clock/Japanese checks and required unresolved auditory/temporal channels. Phase B begins only after this final Phase A candidate is integrated into main. No reading has begun through this activation, and cross-model acceptance remains separately authorized. Team checkpoints cannot supersede this declaration.

| Responsibility | Canonical route |
| --- | --- |
| Franchise identity and version policy | [Franchise README](README.md) |
| Primary analytical target and source-unit navigation | [Installment README](installments/road-to-the-top/README.md) |
| How evidence is inspected and interpreted | [Analytical method](installments/road-to-the-top/00_Method/UM_RTTT_ANALYTICAL_METHOD.md) |
| What readings build and how synthesis converges | [Synthesis architecture](installments/road-to-the-top/00_Method/UM_RTTT_SYNTHESIS_ARCHITECTURE.md) |
| Available witnesses, tracks, hashes and admission limitations | [Source inventory](installments/road-to-the-top/01_Sources/UM_RTTT_SOURCE_INVENTORY.md) |
| Current gaps and exact resolving actions | [Readiness audit](installments/road-to-the-top/05_Run_State/UM_RTTT_READINESS_AUDIT.md) |
| Film operation, activation and authorized stop | [Film run plan](installments/road-to-the-top/05_Run_State/UM_RTTT_FILM_RUN_PLAN.md) |
| Verified preparation and remaining channel limits | [Readiness activation](installments/road-to-the-top/05_Run_State/UM_RTTT_FILM_READINESS_ACTIVATION.md) |
| Common evidence schema and independent-team boundaries | [Team contract](installments/road-to-the-top/00_Method/UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md) |
| Noncurrent independent artifacts | [Codex](installments/road-to-the-top/07_Pre_Reconciliation/codex/README.md) / [Gemini](installments/road-to-the-top/07_Pre_Reconciliation/gemini/README.md) |
| Historical bootstrap and validation receipt | [Checkpoint](installments/road-to-the-top/05_Run_State/UM_RTTT_BOOTSTRAP_CHECKPOINT.md) |
| Cross-installment reservation; no imported findings | [Franchise integration register](franchise/UM_FRANCHISE_INTEGRATION_REGISTER.md) |

The next permitted source operation is the already authorized independent complete-film reading after final Phase A integration. Actual participant assignments and independent source-first freezes precede their source work. The single declaration uses identical `RTTT_FILM_BD` start, terminal and both next-operation tokens; its accepted high-water remains `NONE`. Required unavailable or unqualified channels remain completion limitations, with affected claims queued rather than invented. No fresh owner instruction is needed to begin supported reading once the integrated basis is verified. A new source/access/independence blocker is recorded truthfully without erasing supported work.

Each independent crew uses an accountable principal/integrator, independent source-aware specialists and a distinct critical reviewer. The preferred principal lane is verified continuous AV; text, still-image, audio-only and deterministic routes retain their respective claim limits. OpenAI API audio use is owner-authorized without a spending ceiling; actual audio capability still requires verification. Each team freezes and publishes its own contribution under its noncurrent team path, with internal reconciliation and unresolved-channel accounting. This Codex execution owns only the Codex analytical contribution. Before its freeze, neither crew reads the other's findings; neither populates shared accepted ledgers, advances canonical high-water, or performs cross-model reconciliation, final synthesis or monographs. The common run remains uncompleted until its separately authorized cross-model acceptance gate is satisfied.
