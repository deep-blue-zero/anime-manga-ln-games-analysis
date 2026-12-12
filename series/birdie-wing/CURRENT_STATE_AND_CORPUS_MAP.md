---
title: "Birdie Wing — Current State and Corpus Map"
artifact_id: BW_CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
series: birdie-wing
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Canonical project routing, initiation state and admitted-source boundary"
source_boundary: "No episodes admitted"
created: 2026-12-11
last_updated: 2026-12-11
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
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
  next_permitted_operation: BW-E01
sequential_execution:
  mode: continuous_sequential
  unit_type: episode
  authorized_start: BW-E01
  terminal_boundary: BW-E25
  committed_high_water_mark: NONE
  next_candidate_operation: BW-E01
  confirmation_between_units: false
  run_state: active
```

**SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Owner authorization is active for a `continuous_sequential` run across `BW-E01` (`S01E01`) through `BW-E25` (`S02E12`), with `confirmation_between_units: false`, an architecture review checkpoint at the `BW-E13` season break, and separate authorization required for remote publication. No episodes are committed yet (`committed_high_water_mark: NONE`). The existing private E01 analysis is historical and outside this generation's admitted evidence; the active principal analyst and freshly spawned episode specialists and reviewers have zero exposure to it or to unadmitted episodes.

## Shared execution profile

- **Principal analyst and analytical integrator:** Gemini 4 Neon with Extra High reasoning (observed via Antigravity session setting `Gemini 4 Neon (XHigh)`), running on the local owner Windows workstation.
- **Independent multi-agent configuration (topology §4.1):** Per episode, two freshly spawned subagent contexts (`bw_independent_specialist` and `bw_critical_reviewer`) inheriting the parent model (`Model: inherit`; per-subagent reasoning control not separately exposed by runtime), operating read-only on the Git worktree with direct witness inspection and two-stage blind-first critical review.
- **Media processing and inspection:** Local GPU hardware decoding and preview encoding verified on NVIDIA GeForce RTX 3080 Ti (`ffmpeg -hwaccel cuda` and `h264_nvenc`). Standing lane is `BUNDLE_MEDIATED`, with direct multimodal frame, Japanese audio, and targeted continuous clip inspection verified per episode.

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

## Active candidate operation

The active run's next candidate is `BW-E01` (`S01E01`), opening the authorized `BW-E01`–`BW-E25` continuous sequential range. The INITIAL foundation, day-one ledgers, source register, and multi-agent configuration are verified. Before admitting `BW-E01`, bind its exact witness, prepared derivatives, main Japanese stereo stream, shared clock, and pre-exposure entering freeze, then run the full three-role episode transaction before advancing.
