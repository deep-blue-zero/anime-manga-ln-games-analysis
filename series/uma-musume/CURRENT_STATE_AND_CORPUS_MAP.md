---
title: "Uma Musume — current state and corpus map"
artifact_id: UM_CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
series: uma-musume
installment: road-to-the-top
generation: V1
version: "2.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
source_boundary: "Supplied Blu-ray theatrical film UM-RTTT-2024-FILM-BD-W01 ([0, 5948485) ms) canonically reconciled and synthesized; 2023 web episodes and 1999 historical JRA records remain excluded"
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
  next_permitted_operation: NONE
sequential_execution:
  mode: single_operation
  unit_type: film
  authorized_teams: [codex, gemini]
  authorized_start: RTTT_FILM_BD
  terminal_boundary: RTTT_FILM_BD
  committed_high_water_mark: RTTT_FILM_BD
  next_candidate_operation: NONE
  confirmation_between_units: false
  run_state: completed
  authorization_reference: installments/road-to-the-top/05_Run_State/UM_RTTT_CROSS_MODEL_RECONCILIATION_RECORD.md
source_admission: CANONICAL_RECONCILED_FILM_ADMITTED
run_authorization: CROSS_MODEL_RECONCILIATION_AND_FINAL_SYNTHESIS_COMPLETED
execution_profile:
  profile_scope: CROSS_MODEL_RECONCILIATION_AND_SYNTHESIS_RUNTIME
  other_team_capabilities: RECONCILED_FROM_FROZEN_PACKAGES_AND_BLIND_VERIFICATION
  inspection_lanes: [TEXT, STILL_IMAGE, CONTINUOUS_AV, DETERMINISTIC_SIGNAL]
  source_transport: VERIFIED
  filesystem_read: VERIFIED
  image_inspection: VERIFIED
  audio_content_inspection: VERIFIED
  continuous_av_inspection: VERIFIED_1FPS_PLUS_STEREO_AUDIO
  auditory_observer_mode: VERIFIED_DIRECT_PLUS_24BIT_FLAC_DSP
  required_temporal_and_auditory_gaps: RESOLVED_WITH_SOURCE_INTRINSIC_LIMITS_LOGGED
  readiness_receipt: installments/road-to-the-top/05_Run_State/UM_RTTT_CROSS_MODEL_RECONCILIATION_RECORD.md
accepted_film_readings: 1
accepted_episode_readings: 0
accepted_primary_observations: 90
---

# Current state and corpus map

Canonical root: `series/uma-musume/`. The sole admitted primary narrative corpus is the **supplied Blu-ray theatrical edition of ROAD TO THE TOP** (`RTTT_FILM_BD`, witness `UM-RTTT-2024-FILM-BD-W01`, `[0, 5948485)` ms). The original 2023 episodes (`RTTT-HYP0020`) and 1999 historical JRA racing records (`RTTT-HYP0018`) remain strictly excluded (`DEFERRED_CONTEXT`).

**SEQUENTIAL_ANALYSIS_LOCK = OPEN** (active admission closing transaction on `series/uma-musume`; `run_state: completed`, `committed_high_water_mark: RTTT_FILM_BD`, `next_permitted_operation: NONE`, `next_candidate_operation: NONE`). Following owner-authorized cross-model reconciliation of the frozen [Codex](installments/road-to-the-top/07_Pre_Reconciliation/codex/README.md) and [Gemini](installments/road-to-the-top/07_Pre_Reconciliation/gemini/README.md) pre-reconciliation packages plus blind source-first audiovisual verification and deterministic 24-bit FLAC / 10-bit BT.709 checks, the canonical film reading (`1/1`), all five shared analytical ledgers (`37` scenes, `90` observations, `52` character states, `53` directed relationships, `28` claims, `11` depicted races, `8` AV motif chains), the updated research register (`23` questions), four self-contained character monographs (`NTR`, `ADV`, `TMO`, `OKT` — all `4/4` promoted to `COMPLETE_AT_BOUNDARY` after passing separate Phase VII document-only self-containment and adversarial source-fidelity reviews), four specialist syntheses, and the finished integrated installment synthesis have been produced and passed independent Phase VII adversarial and Contract Section 15.6 auditing (`PASS`). Both frozen pre-reconciliation packages remain preserved byte-for-byte untouched.

| Responsibility | Canonical route |
| --- | --- |
| Franchise identity and version policy | [Franchise README](README.md) |
| Primary analytical target and source-unit navigation | [Installment README](installments/road-to-the-top/README.md) |
| Canonical reconciled film reading (`1/1`) | [Canonical Film Deep Reading](installments/road-to-the-top/02_Episodes/UM_RTTT_FILM_BD_DEEP_READING.md) |
| Cross-model reconciliation & blind adjudication | [Cross-Model Reconciliation Record](installments/road-to-the-top/05_Run_State/UM_RTTT_CROSS_MODEL_RECONCILIATION_RECORD.md) |
| Finished integrated installment synthesis | [Integrated Film Synthesis](installments/road-to-the-top/06_Synthesis/UM_RTTT_INTEGRATED_FILM_SYNTHESIS.md) |
| Specialist syntheses (`06_Synthesis/`) | [Protagonists & Excellence](installments/road-to-the-top/06_Synthesis/UM_RTTT_PROTAGONISTS_AND_EXCELLENCE_SYNTHESIS.md) · [Rivalry & Recognition](installments/road-to-the-top/06_Synthesis/UM_RTTT_RIVALRY_AND_INTERPERSONAL_RECOGNITION_SYNTHESIS.md) · [Racing as AV Narrative](installments/road-to-the-top/06_Synthesis/UM_RTTT_RACING_AS_AUDIOVISUAL_NARRATIVE_SYNTHESIS.md) · [Visual & Musical Dramaturgy](installments/road-to-the-top/06_Synthesis/UM_RTTT_VISUAL_MUSICAL_DRAMATURGY_AND_FILM_FORM_SYNTHESIS.md) |
| Character monographs (`06_Synthesis/Characters/`) | [Narita Top Road](installments/road-to-the-top/06_Synthesis/Characters/UM_RTTT_NTR_CHARACTER_MONOGRAPH.md) · [Admire Vega](installments/road-to-the-top/06_Synthesis/Characters/UM_RTTT_ADV_CHARACTER_MONOGRAPH.md) · [T.M. Opera O](installments/road-to-the-top/06_Synthesis/Characters/UM_RTTT_TMO_CHARACTER_MONOGRAPH.md) · [Okita Trainer](installments/road-to-the-top/06_Synthesis/Characters/UM_RTTT_OKT_CHARACTER_MONOGRAPH.md) |
| Five populated canonical ledgers (`03_Ledgers/`) | [Scene/Evidence](installments/road-to-the-top/03_Ledgers/UM_RTTT_SCENE_EVIDENCE_LEDGER.md) · [Character/Relationship](installments/road-to-the-top/03_Ledgers/UM_RTTT_CHARACTER_AND_RELATIONSHIP_STATE_LEDGER.md) · [Claim/Interpretation](installments/road-to-the-top/03_Ledgers/UM_RTTT_CLAIM_INTERPRETATION_LEDGER.md) · [Race/Competition](installments/road-to-the-top/03_Ledgers/UM_RTTT_RACE_COMPETITION_LEDGER.md) · [AV/Motif/Performance](installments/road-to-the-top/03_Ledgers/UM_RTTT_AV_MOTIF_PERFORMANCE_LEDGER.md) |
| Reconciled research questions | [Research Questions](installments/road-to-the-top/04_Research/UM_RTTT_RESEARCH_QUESTIONS.md) |
| How evidence is inspected and interpreted | [Analytical method](installments/road-to-the-top/00_Method/UM_RTTT_ANALYTICAL_METHOD.md) |
| What readings build and how synthesis converges | [Synthesis architecture](installments/road-to-the-top/00_Method/UM_RTTT_SYNTHESIS_ARCHITECTURE.md) |
| Available witnesses, tracks, hashes and admission status | [Source inventory](installments/road-to-the-top/01_Sources/UM_RTTT_SOURCE_INVENTORY.md) |
| Qualification decisions, gates and final audit receipts | [Readiness audit](installments/road-to-the-top/05_Run_State/UM_RTTT_READINESS_AUDIT.md) |
| Common evidence schema and independent-team boundaries | [Team contract](installments/road-to-the-top/00_Method/UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md) |
| Preserved noncurrent pre-reconciliation artifacts | [Codex](installments/road-to-the-top/07_Pre_Reconciliation/codex/README.md) / [Gemini](installments/road-to-the-top/07_Pre_Reconciliation/gemini/README.md) |
| Cross-installment reservation; no imported findings | [Franchise integration register](franchise/UM_FRANCHISE_INTEGRATION_REGISTER.md) |

No further sequential reading operation is queued for `RTTT_FILM_BD` (`next_permitted_operation: NONE`). Formal terminal governance closure (`terminal_closures` in `governance/repository-controls/project-initiation-gate.json`) remains reserved to owner governance outside analytical branch work. Any future admission of the 2023 four-episode ONA release, historical 1999 JRA racing comparison, or other *Uma Musume* installments requires separate scope authorization.
