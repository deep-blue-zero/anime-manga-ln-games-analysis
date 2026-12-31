---
title: "Birdie Wing — Current State and Corpus Map"
artifact_id: BW_CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
series: birdie-wing
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Canonical project routing, initiation state and admitted-source boundary"
source_boundary: "BW-E01–BW-E25 (S01E01–S02E12) admitted"
created: 2026-12-11
last_updated: 2026-12-14
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
character_evaluation:
  state: HOLD
  reason: 'Analysis still in progress, with no final analytical products, as the owner said on 2026-12-15'
  release_when: 'The BW-ASTRA-63 reconciliation is accepted and merged as current, and this entrypoint names it as the current generation'
---

# Birdie Wing — Current State and Corpus Map

**Scope.** The 25 numbered episodes of the original Japanese television anime, in release order across two seasons. The [source register](BW_SOURCE_REGISTER.md) identifies the local candidates and their provenance limits. Git holds the analytical foundation. The extraction workspace holds the witnesses, derivatives and historical E01 review.

```yaml
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: BW_ANALYTICAL_METHOD.md
  synthesis_architecture: BW_SYNTHESIS_ARCHITECTURE.md
  method_status: canonical
  source_reconnaissance_complete: true
  required_ledgers_initialized: true
  sequential_analysis_lock: open
  next_permitted_operation: NONE
sequential_execution:
  mode: continuous_sequential
  unit_type: episode
  authorized_start: BW-E01
  terminal_boundary: BW-E25
  committed_high_water_mark: BW-E25
  next_candidate_operation: NONE
  confirmation_between_units: false
  run_state: completed
```

**SEQUENTIAL_ANALYSIS_LOCK = OPEN (Sequential Run & Post-Sequential Synthesis/Monograph Phase Completed at Terminal Boundary `BW-E25`).** The authorized `continuous_sequential` run across all `25` numbered episodes of *BIRDIE WING -Golf Girls' Story-* (`BW-E01` / `S01E01` through `BW-E25` / `S02E12`, with `confirmation_between_units: false` and the Season 1 Architecture Review Checkpoint completed at `BW-E13` `v1.1`) is **COMPLETE** (`committed_high_water_mark: BW-E25`, `run_state: completed`, `next_permitted_operation: NONE`, `next_candidate_operation: NONE`), and the owner-authorized **post-sequential synthesis and character-monograph phase (`v1.2`)** is now **COMPLETE** with zero new source admission and all `25/25` sequential episode readings, entering freezes, and checkpoints preserved byte-untouched. All `40` individually assessed subjects in [BW_CHARACTER_AND_RELATIONSHIP_LEDGER.md](BW_CHARACTER_AND_RELATIONSHIP_LEDGER.md) are resolved at boundary: **`27 / 27` qualified subjects upgraded to `COMPLETE_AT_BOUNDARY`** after separate independent Self-Containment, Fidelity, and Handoff Contract §15.6 Named-Subject acceptance (plus `7` isolated fresh monograph-only Tier-1 retrieval probes), **`13` individually assessed `DEFERRED_EVIDENCE` subjects** synthesized in [BW_ENSEMBLE_AND_SUPPORTING_CAST_SYNTHESIS.md](synthesis/specialists/BW_ENSEMBLE_AND_SUPPORTING_CAST_SYNTHESIS.md), **`0` remaining `QUALIFIED_PENDING` obligations**, and minor single-scene/incidental figures explicitly left unassessed. `BW-E23`'s audio-first verification and residual independent-text `OPEN` boundary (`BW-CL-0075`) and all permanent series-end `OPEN` epistemic firewalls remain preserved across all `35` synthesis artifacts. The existing private E01 analysis remains historical and unreferenced outside this generation's admitted evidence.

## Shared execution profile

- **Principal analyst and analytical integrator:** Gemini 4 Neon with Extra High reasoning (observed via Antigravity session setting `Gemini 4 Neon (XHigh)`), running on the local owner Windows workstation.
- **Independent multi-agent configuration (topology §4.1):** Per episode, two freshly spawned subagent contexts (`bw_independent_specialist` and `bw_critical_reviewer`) inheriting the parent model (`Model: inherit`; per-subagent reasoning control not separately exposed by runtime), operating read-only on the Git worktree with direct witness inspection and two-stage blind-first critical review.
- **Media processing and inspection:** Preview encoding runs on NVIDIA GeForce RTX 3080 Ti GPU (`h264_nvenc`). Hardware decode (`-hwaccel cuda`) is attempted first on every video decode; Season 1 IrizaRaws H.264 `High 10` (`yuv420p10le`, 10-bit) witnesses exceed NVDEC H.264 8-bit capability and explicitly fall back to CPU decode (logged per episode), while HEVC 10-bit / H.264 8-bit witnesses decode on NVDEC. Standing lane is `BUNDLE_MEDIATED`, with direct multimodal frame, Japanese audio, and targeted continuous clip/high-fps burst inspection verified per episode.

## Start here

| Artifact | Responsibility |
| --- | --- |
| [Analytical method](BW_ANALYTICAL_METHOD.md) | Episode procedure, source horizons, golf and character lenses, evidence and audiovisual review |
| [Synthesis architecture](BW_SYNTHESIS_ARCHITECTURE.md) | Cumulative responsibilities, independent reading roles, synthesis dependencies and completion gates |
| [Source register](BW_SOURCE_REGISTER.md) | Candidate episode identities, numbering and derivative limitations |
| [Competitive state](BW_COMPETITIVE_STATE_LEDGER.md) | Match state, techniques and access to competition |
| [Character and relationship state](BW_CHARACTER_AND_RELATIONSHIP_LEDGER.md) | Directed relationships, knowledge and conduct |
| [Evidence and claims](BW_EVIDENCE_AND_CLAIM_LEDGER.md) | Stable locators, prospective adjudication, claim revisions and AV evidence obligations |

Source and locator administration uses `BOUNDED_STANDARD`. Episode reading, specialist examination and critical review use `SUBSTANTIVE_ANALYSIS`. Cross-season convergence and substantial monographs use `DEEP_SYNTHESIS`.

## Admitted episodes

| Episode | Season alias | Entering freeze | Deep reading | Checkpoint |
| --- | --- | --- | --- | --- |
| `BW-E01` | `S01E01` | [Entering freeze](episodes/e01/BW_E01_ENTERING_FREEZE.md) | [Deep reading](episodes/e01/BW_E01_DEEP_READING.md) | [Checkpoint](episodes/e01/BW_E01_CHECKPOINT.md) |
| `BW-E02` | `S01E02` | [Entering freeze](episodes/e02/BW_E02_ENTERING_FREEZE.md) | [Deep reading](episodes/e02/BW_E02_DEEP_READING.md) | [Checkpoint](episodes/e02/BW_E02_CHECKPOINT.md) |
| `BW-E03` | `S01E03` | [Entering freeze](episodes/e03/BW_E03_ENTERING_FREEZE.md) | [Deep reading](episodes/e03/BW_E03_DEEP_READING.md) | [Checkpoint](episodes/e03/BW_E03_CHECKPOINT.md) |
| `BW-E04` | `S01E04` | [Entering freeze](episodes/e04/BW_E04_ENTERING_FREEZE.md) | [Deep reading](episodes/e04/BW_E04_DEEP_READING.md) | [Checkpoint](episodes/e04/BW_E04_CHECKPOINT.md) |
| `BW-E05` | `S01E05` | [Entering freeze](episodes/e05/BW_E05_ENTERING_FREEZE.md) | [Deep reading](episodes/e05/BW_E05_DEEP_READING.md) | [Checkpoint](episodes/e05/BW_E05_CHECKPOINT.md) |
| `BW-E06` | `S01E06` | [Entering freeze](episodes/e06/BW_E06_ENTERING_FREEZE.md) | [Deep reading](episodes/e06/BW_E06_DEEP_READING.md) | [Checkpoint](episodes/e06/BW_E06_CHECKPOINT.md) |
| `BW-E07` | `S01E07` | [Entering freeze](episodes/e07/BW_E07_ENTERING_FREEZE.md) | [Deep reading](episodes/e07/BW_E07_DEEP_READING.md) | [Checkpoint](episodes/e07/BW_E07_CHECKPOINT.md) |
| `BW-E08` | `S01E08` | [Entering freeze](episodes/e08/BW_E08_ENTERING_FREEZE.md) | [Deep reading](episodes/e08/BW_E08_DEEP_READING.md) | [Checkpoint](episodes/e08/BW_E08_CHECKPOINT.md) |
| `BW-E09` | `S01E09` | [Entering freeze](episodes/e09/BW_E09_ENTERING_FREEZE.md) | [Deep reading](episodes/e09/BW_E09_DEEP_READING.md) | [Checkpoint](episodes/e09/BW_E09_CHECKPOINT.md) |
| `BW-E10` | `S01E10` | [Entering freeze](episodes/e10/BW_E10_ENTERING_FREEZE.md) | [Deep reading](episodes/e10/BW_E10_DEEP_READING.md) | [Checkpoint](episodes/e10/BW_E10_CHECKPOINT.md) |
| `BW-E11` | `S01E11` | [Entering freeze](episodes/e11/BW_E11_ENTERING_FREEZE.md) | [Deep reading](episodes/e11/BW_E11_DEEP_READING.md) | [Checkpoint](episodes/e11/BW_E11_CHECKPOINT.md) |
| `BW-E12` | `S01E12` | [Entering freeze](episodes/e12/BW_E12_ENTERING_FREEZE.md) | [Deep reading](episodes/e12/BW_E12_DEEP_READING.md) | [Checkpoint](episodes/e12/BW_E12_CHECKPOINT.md) |
| `BW-E13` | `S01E13` | [Entering freeze](episodes/e13/BW_E13_ENTERING_FREEZE.md) | [Deep reading](episodes/e13/BW_E13_DEEP_READING.md) | [Checkpoint](episodes/e13/BW_E13_CHECKPOINT.md) |
| `BW-E14` | `S02E01` | [Entering freeze](episodes/e14/BW_E14_ENTERING_FREEZE.md) | [Deep reading](episodes/e14/BW_E14_DEEP_READING.md) | [Checkpoint](episodes/e14/BW_E14_CHECKPOINT.md) |
| `BW-E15` | `S02E02` | [Entering freeze](episodes/e15/BW_E15_ENTERING_FREEZE.md) | [Deep reading](episodes/e15/BW_E15_DEEP_READING.md) | [Checkpoint](episodes/e15/BW_E15_CHECKPOINT.md) |
| `BW-E16` | `S02E03` | [Entering freeze](episodes/e16/BW_E16_ENTERING_FREEZE.md) | [Deep reading](episodes/e16/BW_E16_DEEP_READING.md) | [Checkpoint](episodes/e16/BW_E16_CHECKPOINT.md) |
| `BW-E17` | `S02E04` | [Entering freeze](episodes/e17/BW_E17_ENTERING_FREEZE.md) | [Deep reading](episodes/e17/BW_E17_DEEP_READING.md) | [Checkpoint](episodes/e17/BW_E17_CHECKPOINT.md) |
| `BW-E18` | `S02E05` | [Entering freeze](episodes/e18/BW_E18_ENTERING_FREEZE.md) | [Deep reading](episodes/e18/BW_E18_DEEP_READING.md) | [Checkpoint](episodes/e18/BW_E18_CHECKPOINT.md) |
| `BW-E19` | `S02E06` | [Entering freeze](episodes/e19/BW_E19_ENTERING_FREEZE.md) | [Deep reading](episodes/e19/BW_E19_DEEP_READING.md) | [Checkpoint](episodes/e19/BW_E19_CHECKPOINT.md) |
| `BW-E20` | `S02E07` | [Entering freeze](episodes/e20/BW_E20_ENTERING_FREEZE.md) | [Deep reading](episodes/e20/BW_E20_DEEP_READING.md) | [Checkpoint](episodes/e20/BW_E20_CHECKPOINT.md) |
| `BW-E21` | `S02E08` | [Entering freeze](episodes/e21/BW_E21_ENTERING_FREEZE.md) | [Deep reading](episodes/e21/BW_E21_DEEP_READING.md) | [Checkpoint](episodes/e21/BW_E21_CHECKPOINT.md) |
| `BW-E22` | `S02E09` | [Entering freeze](episodes/e22/BW_E22_ENTERING_FREEZE.md) | [Deep reading](episodes/e22/BW_E22_DEEP_READING.md) | [Checkpoint](episodes/e22/BW_E22_CHECKPOINT.md) |
| `BW-E23` | `S02E10` | [Entering freeze](episodes/e23/BW_E23_ENTERING_FREEZE.md) | [Deep reading](episodes/e23/BW_E23_DEEP_READING.md) | [Checkpoint](episodes/e23/BW_E23_CHECKPOINT.md) |
| `BW-E24` | `S02E11` | [Entering freeze](episodes/e24/BW_E24_ENTERING_FREEZE.md) | [Deep reading](episodes/e24/BW_E24_DEEP_READING.md) | [Checkpoint](episodes/e24/BW_E24_CHECKPOINT.md) |
| `BW-E25` | `S02E12` | [Entering freeze](episodes/e25/BW_E25_ENTERING_FREEZE.md) | [Deep reading](episodes/e25/BW_E25_DEEP_READING.md) | [Checkpoint](episodes/e25/BW_E25_CHECKPOINT.md) |

## Synthesis, specialist studies, and character monographs

All `35` post-sequential synthesis artifacts (`1` full-series integrated synthesis, `4` specialist and ensemble studies, `27` independently accepted character monographs, and `3` governance/validation audits) are complete at the `BW-E25` boundary with zero new source admission.

### Full-series synthesis and governance audits

| Artifact | Responsibility |
| --- | --- |
| [Full-series integrated synthesis](synthesis/BW_FULL_SERIES_SYNTHESIS.md) | Cross-workstream literary, competitive, relational, formal/speech, and monograph synthesis across `BW-E01`–`BW-E25` |
| [Synthesis readiness and role-gap audit](synthesis/audits/BW_SYNTHESIS_READINESS_AND_ROLE_GAP_AUDIT.md) | Post-sequential specialist-readiness gate, role-gap check, and frozen dispatch boundary |
| [Character monograph acceptance audit](synthesis/audits/BW_CHARACTER_MONOGRAPH_ACCEPTANCE_AUDIT.md) | Separate independent Self-Containment, Fidelity, Handoff Contract §15.6, and isolated Tier-1 probe acceptance ledger (`27/27` `PASS`) |
| [Full-series validation and release audit](synthesis/audits/BW_FULL_SERIES_VALIDATION_AND_RELEASE_AUDIT.md) | Cross-specialist convergence, primary-text reconciliation audit, §15.6 certification, and frozen SHA-256 release manifest |

### Specialist and ensemble syntheses (`4 / 4`)

| Workstream | Artifact | Focus |
| --- | --- | --- |
| Workstream 1 | [Competitive access and golf dramaturgy](synthesis/specialists/BW_COMPETITIVE_ACCESS_AND_GOLF_DRAMATURGY.md) | Rules, `36` contests, `45` techniques, `43` access gates, sanctions, and bodily limits |
| Workstream 2 | [Eve–Aoi relationship synthesis](synthesis/specialists/BW_EVE_AOI_RELATIONSHIP_SYNTHESIS.md) | Six-phase dyadic evolution, six mediators, permanent epistemic firewalls, and disciplined romantic/intimate reading |
| Workstream 3 | [Audiovisual form and Japanese speech](synthesis/specialists/BW_AUDIOVISUAL_FORM_AND_JAPANESE_SPEECH_SYNTHESIS.md) | `48 kHz` first-person pronoun economy, three-tier Rainbow Bullet staging, camera-locked `📱`/`⚟` POV, and `[lion crest] Arios` geography |
| Workstream 4 | [Ensemble and supporting cast synthesis](synthesis/specialists/BW_ENSEMBLE_AND_SUPPORTING_CAST_SYNTHESIS.md) | Eight institutional collectives, all `13` individually deferred `DEFERRED_EVIDENCE` subjects, and unassessed incidental figures |

### Independently accepted character monographs (`27 / 27` `COMPLETE_AT_BOUNDARY`)

- **Tier 1 — Central Cast (`7`):** [Eve](synthesis/characters/BW_EVE_CHARACTER_MONOGRAPH.md) · [Aoi Amawashi](synthesis/characters/BW_AOI_AMAWASHI_CHARACTER_MONOGRAPH.md) · [Amane Shinjō](synthesis/characters/BW_AMANE_SHINJO_CHARACTER_MONOGRAPH.md) · [Ichina Saotome](synthesis/characters/BW_ICHINA_SAOTOME_CHARACTER_MONOGRAPH.md) · [Reiya Amuro](synthesis/characters/BW_REIYA_AMURO_CHARACTER_MONOGRAPH.md) · [Seira Amawashi](synthesis/characters/BW_SEIRA_AMAWASHI_CHARACTER_MONOGRAPH.md) · [Rose Aleon](synthesis/characters/BW_ROSE_ALEON_CHARACTER_MONOGRAPH.md)
- **Tier 2 — Major Supporting and Rival Cast (`12`):** [Vipère](synthesis/characters/BW_VIPERE_CHARACTER_MONOGRAPH.md) · [Kinue Jingūji](synthesis/characters/BW_KINUE_JINGUJI_CHARACTER_MONOGRAPH.md) · [Leo Millafoden](synthesis/characters/BW_LEO_MILLAFODEN_CHARACTER_MONOGRAPH.md) · [Alan Harvey](synthesis/characters/BW_ALAN_HARVEY_CHARACTER_MONOGRAPH.md) · [Michael Barton](synthesis/characters/BW_MICHAEL_BARTON_CHARACTER_MONOGRAPH.md) · [Reika Shikishima](synthesis/characters/BW_REIKA_SHIKISHIMA_CHARACTER_MONOGRAPH.md) · [Juha Hamilail](synthesis/characters/BW_JUHA_HAMILAIL_CHARACTER_MONOGRAPH.md) · [Aisha Kanbatta](synthesis/characters/BW_AISHA_KANBATTA_CHARACTER_MONOGRAPH.md) · [Klein Clara](synthesis/characters/BW_KLEIN_CLARA_CHARACTER_MONOGRAPH.md) · [Mizuho Himekawa](synthesis/characters/BW_MIZUHO_HIMEKAWA_CHARACTER_MONOGRAPH.md) · [Kaoruko Iijima](synthesis/characters/BW_KAORUKO_IIJIMA_CHARACTER_MONOGRAPH.md) · [Kazuhiko Hodaka](synthesis/characters/BW_KAZUHIKO_HODAKA_CHARACTER_MONOGRAPH.md)
- **Tier 3 — Bounded-Arc Supporting Cast (`8`):** [Lily Lipman](synthesis/characters/BW_LILY_LIPMAN_CHARACTER_MONOGRAPH.md) · [Akihiro Date](synthesis/characters/BW_AKIHIRO_DATE_CHARACTER_MONOGRAPH.md) · [Gōzō Amawashi](synthesis/characters/BW_GOZO_AMAWASHI_CHARACTER_MONOGRAPH.md) · [Madame Catherine](synthesis/characters/BW_MADAME_CATHERINE_CHARACTER_MONOGRAPH.md) · [Makoto Kutsugi](synthesis/characters/BW_MAKOTO_KUTSUGI_CHARACTER_MONOGRAPH.md) · [Kuyō Iseshiba](synthesis/characters/BW_KUYO_ISESHIBA_CHARACTER_MONOGRAPH.md) · [Anri](synthesis/characters/BW_ANRI_CHARACTER_MONOGRAPH.md) · [Rimelda](synthesis/characters/BW_RIMELDA_CHARACTER_MONOGRAPH.md)

## Active candidate operation

**NONE — Sequential Run (`BW-E01`–`BW-E25`) and Post-Sequential Synthesis/Monograph Phase Complete.** All `25/25` numbered episodes (`BW-E01`–`BW-E25`, Season 1 + Season 1 Architecture Review Checkpoint `v1.1` + Season 2) are admitted and preserved byte-untouched at `committed_high_water_mark: BW-E25` with `run_state: completed`, `next_permitted_operation: NONE`, and `next_candidate_operation: NONE`. The owner-authorized post-sequential synthesis and character-monograph phase (`BW_SYNTHESIS_ARCHITECTURE.md` `v1.2`) is complete across all `35` deliverables: `4/4` specialist and ensemble studies, `27/27` individually qualified character monographs upgraded to **`COMPLETE_AT_BOUNDARY`** (`0` remaining `QUALIFIED_PENDING` obligations; `13` individually assessed `DEFERRED_EVIDENCE` subjects covered in [BW_ENSEMBLE_AND_SUPPORTING_CAST_SYNTHESIS.md](synthesis/specialists/BW_ENSEMBLE_AND_SUPPORTING_CAST_SYNTHESIS.md)), [BW_FULL_SERIES_SYNTHESIS.md](synthesis/BW_FULL_SERIES_SYNTHESIS.md), and all `3` readiness, acceptance, and release validation audits. Any further source admission, formal reconstruction modeling, or future remote action requires separate owner authorization.
