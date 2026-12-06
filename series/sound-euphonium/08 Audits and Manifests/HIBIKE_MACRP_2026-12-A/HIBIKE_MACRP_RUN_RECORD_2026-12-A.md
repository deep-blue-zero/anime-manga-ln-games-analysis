---
title: "Sound! Euphonium MACRP run HIBIKE-MACRP-2026-12-A"
artifact_id: "HIBIKE-MACRP-2026-12-A"
artifact_type: macrp_run_record
series: HIBIKE
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_protocol_version: "1.0"
created: '2026-12-06'
updated: '2026-12-06'
---

# Sound! Euphonium MACRP run HIBIKE-MACRP-2026-12-A

This is operational provenance for one Multi-Agent Character Reconstruction Pass. It is never character evidence. The project's canonical entrypoint remains `series/sound-euphonium/CURRENT_STATE_AND_CORPUS_MAP.md`; this record is not a second entrypoint.

## 1. Start here

**Current stage and state:** Stage 1 (configuration and baseline) / `IN_PROGRESS` → `READY_FOR_HANDOFF` once this tranche's exact-head audit passes. Stage 2 independent work is running in the working plane (outside Git).

**Next authorized action:** collect, verify and freeze the independent finding records; audit source coverage against the reread test; publish tranche 2 (frozen findings plus the targeted-evidence record).

**Open blockers and holds:** none. No owner hold. Current-state findings CS-02 and CS-03 (Section 3) are recorded obligations, not blockers for this run's declared scope.

```yaml
macrp_run:
  run_id: HIBIKE-MACRP-2026-12-A
  modes:
    all_in_scope_subjects: MACRP-R + MACRP-T   # see Section 2; no MACRP-F
  pass_state: active
  accepted_subjects: []
  next_stage: 2 independent findings frozen
  project_root: series/sound-euphonium
  canonical_entrypoint: series/sound-euphonium/CURRENT_STATE_AND_CORPUS_MAP.md
  run_record_path: series/sound-euphonium/08 Audits and Manifests/HIBIKE_MACRP_2026-12-A/HIBIKE_MACRP_RUN_RECORD_2026-12-A.md
  held_artifacts:
    - series/sound-euphonium/08 Audits and Manifests/HIBIKE_MACRP_2026-12-A/
    - series/sound-euphonium/04 Character Modeling/HIBIKE_KAORI_CHARACTER_MONOGRAPH.md
    - series/sound-euphonium/04 Character Modeling/HIBIKE_CHARACTER_QUALIFICATION_REGISTER.md   # planned new home
    - series/sound-euphonium/03 Longitudinal Ledgers/HIBIKE_CHARACTER_STATE_LEDGER.md
    - series/sound-euphonium/03 Longitudinal Ledgers/HIBIKE_RELATIONSHIP_STATE_LEDGER.md
    - series/sound-euphonium/03 Longitudinal Ledgers/HIBIKE_VOICE_REGISTER_LEDGER.md
    - series/sound-euphonium/03 Longitudinal Ledgers/HIBIKE_BEHAVIOR_GESTURE_LEDGER.md
    - series/sound-euphonium/03 Longitudinal Ledgers/HIBIKE_MUSIC_PEDAGOGY_PERFORMANCE_LEDGER.md
    - series/sound-euphonium/03 Longitudinal Ledgers/HIBIKE_INSTITUTIONAL_STATE_LEDGER.md
    - series/sound-euphonium/00 Frameworks and Methods/HIBIKE_CHARACTER_MODELING_METHOD.md      # revision note only
    - new monograph and reciprocal-audit paths under 04 and 08 named in Section 9 when created
  governing_method: series/sound-euphonium/00 Frameworks and Methods/HIBIKE_V2_ANALYTICAL_METHOD.md (V2, active_provisional)
  governing_architecture: series/sound-euphonium/CURRENT_STATE_AND_CORPUS_MAP.md (V2 corpus map, active_provisional)
  reconstruction_method: series/sound-euphonium/00 Frameworks and Methods/HIBIKE_CHARACTER_MODELING_METHOD.md (V2, active_provisional)
  baseline_commit: b477642a04756102962cbef6cefd2857f8ccb79b
  publication_branch: series/sound-euphonium
  pull_request: null
  last_audited_head: null
  last_verified_checkpoint: null
```

## 2. Authorization and scope

| Item | Value |
|---|---|
| Owner instruction | Owner message received in session chat on 2026-12-05: "Sound! Euphonium — Comprehensive Multi-Agent Character Reconstruction and Ensemble Expansion Pass". It explicitly authorizes **execution** of MACRP-R and MACRP-T, not configuration only. Key constraints, verbatim: "No new source admission, anime analysis or full sequential rereading is authorized." "Do not modify repository-global governance, discovery indexes or reconstruction capability registries. Do not assign global capability grades, admit new sources, publish raw primary materials, force-push or merge your own PR." "Do not claim independent native-speaker validation unless an actual qualified independent human reviewer participated." "Proceed autonomously within this authorization." The instruction also names the model and reasoning level for substantive analytical roles, the Dense configuration, no predetermined limit on agents or qualified characters, priority subjects, reciprocal configurations, validation battery and completion-report contents. |
| Configure only, or execute | Execute. |
| Mode per subject, and the reason | MACRP-R for every subject: reconcile readings, locator indexes, ledgers, monographs and audits. MACRP-T where a demonstrated material gap needs renewed source inspection: independent specialists inspect located Japanese source windows directly. No MACRP-F: not authorized; if diagnosis shows pervasive need, a separate proposal will be recorded (Section 13). |
| Target subjects | **Priority expansion:** Hisaishi Kanade, Yoroizuka Mizore, Kasaki Nozomi, Yoshikawa Yuuko, Nakagawa Natsuki; plus Kuroe Mayu (a Tier-A candidate in the project method §11; the owner's list is non-exhaustive). **Existing layer (status assessment and outstanding obligations):** Oumae Kumiko, Kousaka Reina, Tsukamoto Shuuichi, Tanaka Asuka, Nakaseko Kaori. **Reassessment pool (non-exhaustive, not presumed qualified):** Haruka, Aoi, Hazuki, Midori, Motomu, Sally, Mirei, Satsuki, Suzume, Tsubame, Ririka, Tomoe, Azusa, Amika and other Kitauji, Rikka and associated characters; teachers, mentors, family and adults where evidence warrants. A whole-corpus roster census decides further candidates. |
| States in scope | Every evidenced state of each subject inside HIBIKE-V01–V14, with the V11–V12 mainline final-movement checkpoint, the V13 retrospective expansion and the V14 polyphonic end-state/succession layer kept distinct. |
| Source and continuity boundary | The locked Japanese EPUB corpus HIBIKE-V01–V14 in `01 Source Lock and Inventory/HIBIKE_SOURCE_LOCK.md`. All 14 SHA-256 values re-verified against the local EPUBs on 2026-12-05 (14/14 PASS). Paratext (V07 interview, V13 commentary) is excluded from narrative evidence. Anime-divergence validation records keep their external-validation status only and are not Japanese novel evidence. No supplement, adaptation or new source is admitted. |
| Diagnostic units or selection rule (MACRP-T), and the reread test result | Rule: for each subject, locate occurrences by verified name-form search across V01–V14, then inspect targeted windows around decisive scenes (state changes, conflicts, repairs, ordinary-life scenes, adverse occurrences, focalized interiority), with priority regions V04 and V10 (polyphonic and ordinary life), V05–V06 (Rikka/Tachibana), V07 (post-nationals and mentorship), V13 (Natsuki-centered retrospective) and V14 (post-school, succession, ensemble). These regions are investigative priorities, not instructions to reread them in full. Reread test: per-participant bound in packet amendment A1 (no participant reads in full more than about one third of any volume; no per-unit record sequence). The union coverage across participants is audited from receipts before tranche 2 and reported in the targeted-evidence record. |
| MACRP-F gate route | Not applicable. |
| Workstreams in scope | 1–12, all applicable (Section 5). |
| Write paths inside the project root | `08 Audits and Manifests/HIBIKE_MACRP_2026-12-A/` (run record, finding records, targeted-evidence record, probe set after release, reviews); `04 Character Modeling/` (new monographs, Kaori revision, qualification register); `03 Longitudinal Ledgers/` (the six mutable cumulative ledgers listed above); `00 Frameworks and Methods/HIBIKE_CHARACTER_MODELING_METHOD.md` (revision note naming the qualification home); `CURRENT_STATE_AND_CORPUS_MAP.md` (run record and run summary). Frozen sequential readings, frozen checkpoints, the source lock, locator indexes, the blind prediction and its evaluation, and existing audits are read-only. |
| Artifacts held by this run as mutable owner | As listed in `macrp_run.held_artifacts` and in the entrypoint. The four audited monographs (Kumiko, Reina, Shuuichi, Asuka) are **not** held; any finding that would require revising one is recorded as an obligation, and holding it would need a recorded scope note before editing. |
| Run-specific acceptance criteria | R1 every qualification decision for the priority subjects and the reassessment pool recorded with outcome, reason and deciding evidence, independent of prominence or artifact length; R2 Kaori's independent fidelity and adversarial audit completed and its outcome applied; R3 Asuka–Kaori reciprocal investigation completed; R4 entrypoint inventory discrepancy (CS-01) resolved; R5 every promoted mechanism carries trigger, state validity, competing motives with arbitration or a recorded limit, inhibitors, supporting and disconfirming occurrences; R6 no regression of accepted constraints in existing audited models; R7 validation exposure facts recorded per probe, no accuracy percentages, and no native-speaker validation claim. |
| Stop conditions | Missing or inaccessible locked source; loss of independent contexts; a scope boundary the work would cross (including any need for MACRP-F or source admission); unresolved authority over a held artifact; semantically material drift of `main` over a governing input. |

**Scope changes:**

- 2026-12-06, packet amendment A1 (selection discipline within scope, not a scope change): after wave-1 launch the principal found the briefs did not bound per-participant reading volume, which could breach the reread test where a subject focalizes most of a volume (for example V13). A1 bounds each participant to targeted windows and at most about one third of any volume read in full, and requires reported ranges. It was delivered to all running participants before their findings were returned and is included in the packet for every later participant. SHA-256 of the amendment file is recorded in Section 6.

## 3. Baseline and eligibility

**Baseline:** `baseline_commit` `b477642a04756102962cbef6cefd2857f8ccb79b` (origin/main, merge of PR #814), frozen on 2026-12-05. The continuing branch `series/sound-euphonium` did not exist on the remote; it was created from this commit. Drift check at execution start: none (execution began from the same baseline).

**Baseline artifacts at `baseline_commit`** (SHA-256 of the Git bytes at the baseline):

| Subject | Artifact | Path | Role, authority state and hash state |
|---|---|---|---|
| Kumiko | monograph v0.3 | `04 Character Modeling/HIBIKE_KUMIKO_CHARACTER_MONOGRAPH.md` | front matter `status: historical_legacy`, veto `true`, legacy note `audited_provisional` (see CS-02); 147,741 bytes; `6a4333baad1694b96955acb1f6297a98d9b43ab59f11b14d02eec98d5c03af47` |
| Reina | monograph v0.3 | `04 Character Modeling/HIBIKE_REINA_CHARACTER_MONOGRAPH.md` | as Kumiko (CS-02); 113,360 bytes; `b8191940a7795bb4cd567da685185c8b1e233b1f99eba4f98ac35e23427be71b` |
| Shuuichi | monograph v0.2 | `04 Character Modeling/HIBIKE_SHUUICHI_CHARACTER_MONOGRAPH.md` | as Kumiko (CS-02); 63,849 bytes; `4e3c3e7365e05510922a20923ccc77b9dcffca196c21636c36d9b8030e89b850` |
| Asuka | monograph v0.2 | `04 Character Modeling/HIBIKE_ASUKA_CHARACTER_MONOGRAPH.md` | as Kumiko (CS-02); 115,783 bytes; `6a897aacdc56f5446fd94aa6068cbaceb261a03a1067a920252cbf0b2b776119` |
| Kaori | monograph v0.1 Tier B | `04 Character Modeling/HIBIKE_KAORI_CHARACTER_MONOGRAPH.md` | `active_provisional`, veto `false`, `validation_status: source_backtested_pre_independent_audit`; 55,248 bytes; `faba364fac0eb5212f699c3ed22b229a855b8a63fba27e793487661bfa0e9337` |
| all | character modeling method | `00 Frameworks and Methods/HIBIKE_CHARACTER_MODELING_METHOD.md` | `active_provisional`; `f61855b247c61d25deb96a42cec04cfb4fde5c1c3b962b23245a11bb664ab88c` |
| all | V2 analytical method | `00 Frameworks and Methods/HIBIKE_V2_ANALYTICAL_METHOD.md` | `793c44caf49bf01a1873687997eec9d56e7468bcee9e423bea47e0a61993ca63` |
| all | source lock | `01 Source Lock and Inventory/HIBIKE_SOURCE_LOCK.md` | `ce0e1c1dcffa6914169771d39f3af2d2b1c61fef25aedf4c9c72af51d3b3ada6` |
| all | entrypoint | `CURRENT_STATE_AND_CORPUS_MAP.md` | `active_provisional`; `75a451de27cd3fa5e129c6848074d81697cab5542ff3c133ed046575cc91ccac` |
| all | character-state ledger | `03 Longitudinal Ledgers/HIBIKE_CHARACTER_STATE_LEDGER.md` | mutable; `3687f2de56b532eab91de8318f32791aae22142b35bc26bd4330f4c1738220e7` |
| all | relationship-state ledger | `03 Longitudinal Ledgers/HIBIKE_RELATIONSHIP_STATE_LEDGER.md` | mutable; `df1a4dfa3a99b0830a54a83ae9874f64e83df18cde7d6261d3eb4b3a7becfbf9` |
| all | voice/register ledger | `03 Longitudinal Ledgers/HIBIKE_VOICE_REGISTER_LEDGER.md` | mutable; `0791b84856e4976d259eb8d44fdb1e0db2d39a9d6da74603a2b62a10785a678e` |
| all | behavior/gesture ledger | `03 Longitudinal Ledgers/HIBIKE_BEHAVIOR_GESTURE_LEDGER.md` | mutable; `f6c7b8eaefbb94876bd5a42612350e1f2f66674eab4586f55f174ae4c9ca5587` |
| all | music/pedagogy/performance ledger | `03 Longitudinal Ledgers/HIBIKE_MUSIC_PEDAGOGY_PERFORMANCE_LEDGER.md` | mutable; `d170722eed0149b9a8ca39d93589edb3484c03475919f09c2bb7f4cf728e0d78` |
| all | institutional-state ledger | `03 Longitudinal Ledgers/HIBIKE_INSTITUTIONAL_STATE_LEDGER.md` | mutable; `daac3dba1b14be12d43ae7549f20827bc57aa51192188877cfb107deb6dc77fe` |

Frozen and read-only: the 14 canonical deep readings (`02 Sequential Readings/`), the V01-03, V05-06, V08-09 and V11-12 checkpoints, the 14 locator indexes, the V1 claim-revision ledger, all existing audits in `08 Audits and Manifests/`, the blind anime-divergence prediction 01 (immutable) and its evaluation.

**Eligibility outcome:** `ELIGIBLE_WITH_LIMITS`. The registry row is `PRESENT_VERIFIED` with the entrypoint above; the admitted boundary is recoverable and byte-verified; a current-eligible method and character-modeling method exist; independent contexts and filesystem read/write are verified. Limits: CS-02 (authority metadata of the audited layer) and the absence of an independent human Japanese reviewer (native-speaker validation remains deferred).

**Baseline assessment.** Maturity: Phase 1 sequential reading complete and audited; Phase 2 has four Tier-A monographs with independent audits, three formal reciprocal audits (Kumiko–Reina, Kumiko–Shuuichi/Team Oumae, Kumiko–Asuka) and three Japanese realization audits, plus one unaudited Tier-B monograph (Kaori). Source route: locked local EPUBs, extracted in the working plane to paragraph text keyed to the canonical locators (38,577 paragraphs; 0 count or cue mismatches against all 14 locator indexes). Qualification record: none exists in the project; initiation policy §10 requires an established project to record qualification decisions when it next enters character synthesis, so this run creates one. Validation history: canonical backtests, uncited probes, counterfactual perturbations, Japanese realization suites and one blind anime-divergence evaluation, all run by internal evaluators with latent pretraining exposure that cannot be excluded; no independent native-speaker validation. Execution capability: verified (Section 4).

**Current-state consistency findings:**

- **CS-01 — Kaori inventory discrepancy.** The entrypoint's `phase2_next_authority_gate` field and its Model-expansion track state that no canonical `HIBIKE_KAORI_CHARACTER_MONOGRAPH.md` exists and that one should be built. The file exists at the baseline (v0.1, `active_provisional`, Tier B, `simulation_readiness: provisional_partial`, `validation_status: source_backtested_pre_independent_audit`, created 2026-08-26, migrated in commit `01561d0c`). The entrypoint's `updated` value (2026-08-26T15:47) predates the monograph being recorded. Resolution: the entrypoint is corrected in this tranche, with the historical gate text preserved as superseded wording; the Kaori independent audit is executed in this run (R2).
- **CS-02 — authority metadata of the audited layer.** On `main`, the Kumiko, Reina, Shuuichi and Asuka monographs carry `status: historical_legacy` with `do_not_use_as_current_authority: true` and a `legacy_supersession_notes` entry recording the earlier status `audited_provisional`. The repository's machine vocabulary has no `audited_provisional`; the migration recorded these as non-current. The entrypoint prose still describes them as `audited_provisional`. Under the validator's vocabulary they are therefore not current-eligible evidence, while the unaudited Kaori v0.1 is. The recorded SHA-256 and byte sizes in the entrypoint front matter describe pre-migration bytes; the current Git bytes differ (migration-added metadata) and the original bytes are not available to this run. This run does not change these four statuses: doing so is outside its modeling scope and would carry audit results to changed bytes without review. It uses them as read-only baseline context. Recommended route (owner obligation): verify byte equivalence apart from metadata against the recorded audited hashes, or review the current bytes, then restore a current-eligible status (`active_provisional`) in a separate project-local change.
- **CS-03 — tier list versus evidence.** Method §11 names Tier-A candidates (including Hazuki, Midori and Taki) and Tier-B candidates without a recorded qualification decision for any of them. This run treats every listed name as an investigative candidate and decides qualification from evidence (R1).

**Limitation diagnosis:**

| Deficiency | Subject and workstream | Evidence | Principal limitation | Work it calls for |
|---|---|---|---|---|
| No model for five owner-priority subjects or Mayu | Kanade, Mizore, Nozomi, Yuuko, Natsuki, Mayu; all workstreams | Only ledger rows and reading prose exist | Synthesis absent; source evidence dispersed across readings | Independent source-facing dossiers (MACRP-T), then proportionate monographs |
| Kaori model never independently audited | Kaori; fidelity and adversarial | `validation_status` field; no audit file | Validation absent | Independent fidelity and adversarial audits |
| Asuka–Kaori reciprocal untested | Asuka, Kaori; workstream 8 | No reciprocal audit exists | Validation absent | Directed reciprocal investigation and audit |
| No qualification record | whole cast | Initiation §10; method §11 lists candidates only | Governance record absent | Roster census and qualification register |
| Possible treatment of ensemble members as components of Kumiko's development | ensemble; workstreams 1–11 | To be established by source/artifact comparison, not assumed | Unknown until compared | Each specialist compares autonomous source evidence with what ledgers retain |
| Thin ordinary-life, humor and voice coverage outside the modeled layer | ensemble; workstreams 4–7 | Ledger coverage concentrated on modeled subjects | Possibly unretained source evidence | Voice and ordinary-life specialists with direct source inspection |

## 4. Source inventory and inspection lanes

| Source or tranche | Admitted? | Requirement | Inspection state | Lane | Route and limits |
|---|---|---|---|---|---|
| HIBIKE-V01–V14 locked Japanese EPUBs | yes | REQUIRED | PARTIAL (targeted inspection in progress) | TEXT | Local EPUBs verified 14/14 against the lock; working-plane paragraph text keyed to canonical locators, ruby readings removed; never committed. Quotation in records limited to brief anchors (about 20 characters or fewer). |
| Paratext (V07 interview, V13 commentary) | excluded from narrative evidence | OUT_OF_SCOPE | NOT_APPLICABLE | TEXT | Not extracted. |
| Supplements, adaptations, anime | not admitted | OUT_OF_SCOPE | NOT_APPLICABLE | — | None. |

**Diagnostic selection (MACRP-T):** see Section 2. Each participant records its own selection rule, what it inspected outside baseline citations, and what its selection cannot show, in its finding record. The consolidated selection, union coverage and reread-test result are recorded in the targeted-evidence record in tranche 2.

**Uncited-source search:** every specialist searches the whole admitted text for its subjects' verified name forms independently of baseline citations; the roster census searches the whole text for all named characters.

```yaml
execution_profile:
  product_surface: desktop coding agent session with background subagents
  tool_runtime_location: local workstation (Windows)
  observation_date: 2026-12-06
  capability_scope: text source inspection, file read/write, independent subagent contexts
  source_transport: local locked EPUBs extracted to working-plane text keyed to canonical locators
  filesystem_read: VERIFIED
  filesystem_write: VERIFIED
  image_inspection: UNVERIFIED          # not required: text lane only
  audio_content_inspection: UNAVAILABLE # not required
  continuous_av_inspection: UNAVAILABLE # not required
  git_write: VERIFIED                   # principal only; participants do not run git
  inspection_method: direct reading of Japanese paragraph text by name-form search and targeted context windows
  inspection_lanes: [TEXT]
  independent_contexts: VERIFIED        # each participant runs in its own subagent context; concurrent cap 20
```

## 5. Configuration, roster and workstream ownership

**Configuration:** Dense, as the owner instructed. Substantive analytical roles run on the owner-specified model and reasoning level (subagent effort parameter `xhigh`). Observed per-participant settings are recorded only where a participant's runtime exposes them; otherwise `UNKNOWN`. No reduced-configuration justification is needed.

**Planned roster:**

| Role | Context type and runtime | Split | Independence notes |
|---|---|---|---|
| Principal | this session | integration, reconciliation, drafting, publication | Has read baseline artifacts; does not open the probe custody location |
| Specialists — psychology, cognition, interiority, ethics, competence, longitudinal (S-PSY) | one independent subagent per subject | Kanade, Mizore, Nozomi, Yuuko, Natsuki, Mayu; workstreams 1–3, 9–11 | Separate contexts; no access to other participants' findings |
| Specialists — voice, register, humor, behavior, ordinary life (S-VOX) | one independent subagent per subject | same six subjects; workstreams 4–7 and Japanese concordance | as above |
| Specialists — directed relationships (S-REL) | independent subagents | Mizore–Nozomi; Yuuko–Natsuki; Kanade with others (incl. Kumiko–Kanade); Asuka–Kaori; workstream 8 | as above |
| Specialists — groups (S-GRP) | independent subagents | first-years of Kumiko's cohort; seniors; juniors; Rikka/Tachibana; adults, teachers and family | Reassessment pool; workstreams 1–11 at triage depth |
| Specialist — roster census (S-RC) | independent subagent | whole corpus; qualification triage | as above |
| Reviewer A — fidelity (AUD-KAORI-F; later per-draft) | independent subagents | Kaori v0.1 now; each new or revised draft in stage 4 | Never an author of the reviewed artifact |
| Reviewer B — adversarial, owns workstream 12 (AUD-KAORI-X; later per-draft) | independent subagents | Kaori v0.1 now (including self-containment); each draft in stage 4 | Never an author of the reviewed artifact |
| Probe designers (PD-1, PD-2, PD-3) | independent subagents | PD-1 priority subjects, pairs and regression probes for existing models; PD-2 Kaori, Asuka–Kaori and broader cast; PD-3 Japanese realization with near-miss controls | Never revisers; seal sets in a custody location the principal and authors do not open |
| Probe respondents | independent subagents (stage 4) | per condition (baseline / revised / control / monograph-only) | Exactly the recorded inputs |
| Probe judges | independent subagents (stage 4) | separate from respondents | Neutral labels |

| Workstream | Owner role | Applicable? |
|---|---|---|
| 1 Psychology | S-PSY, S-GRP | yes |
| 2 Cognition | S-PSY, S-GRP | yes |
| 3 Interiority | S-PSY, S-GRP | yes |
| 4 Behavioral microanalysis | S-VOX | yes |
| 5 Ordinary life | S-VOX | yes |
| 6 Linguistic behavior | S-VOX (Japanese voice, register, recipient conditioning) | yes |
| 7 Humor and play | S-VOX | yes |
| 8 Relationship conditioning | S-REL | yes |
| 9 Ethics and conflict | S-PSY | yes |
| 10 Competence and agency | S-PSY (musical competence, pedagogy, institutional conduct) | yes |
| 11 Longitudinal development | S-PSY, S-RC | yes |
| 12 Adversarial evidence | Reviewer B, with every specialist reporting adverse evidence | yes |

## 6. Assignment packets and participation receipts

**Assignment packets (working plane, outside Git; digests recorded here):** a common packet (authorized inputs, boundaries, evidence and wording rules, output format) plus one brief per participant, generated from fixed templates and frozen before launch. Participants are authorized to read the working-plane source text and the project root read-only; they are told not to read other participants' findings, drafts, the coordinator area or the probe custody location, not to use the web and not to run git. The packet withholds the principal's diagnosis and conclusions. Probe designers write only to the custody location and reply with path, digest and counts.

| Packet | SHA-256 |
|---|---|
| Common packet v1 | recorded in the wave-1 brief manifest; manifest digest added in tranche 2 |
| Amendment A1 (reread-test bound) | `da9f892a3442d3a4efdc662c2d1ab4aa2921cc141039165b4e65331018c7bf08` |
| 27 wave-1 briefs | per-brief digests in the wave-1 brief manifest; reproduced in tranche 2 |

**Receipts:** recorded per participant in tranche 2 from each frozen finding record's Receipt section (context separation, inputs and ranges actually inspected, source-before-baseline order, baseline/draft/probe exposure, auto-loaded instructions, latent knowledge, observed settings).

**Exposure incidents:** none recorded at this checkpoint.

## 7. Observations, occurrences and frozen findings

Pending (stage 2 and 3). Frozen finding records will be committed unaltered apart from source-text sanitization under `08 Audits and Manifests/HIBIKE_MACRP_2026-12-A/findings/`. The occurrence register is built in stage 3.

## 8. Reconciliation register

Pending (stage 3).

## 9. Planned and delivered outputs

| Output | Subject and state | Canonical home | Draft path (tranche 3) | New, revised or successor | Authority at acceptance | Acceptance reviews |
|---|---|---|---|---|---|---|
| Qualification register | whole cast | `04 Character Modeling/HIBIKE_CHARACTER_QUALIFICATION_REGISTER.md` | same path, `draft_noncurrent` | new | `active_provisional` | fidelity sample; Reviewer B |
| Monographs or bounded profiles for each subject that qualifies | per qualification decision | `04 Character Modeling/HIBIKE_<NAME>_CHARACTER_MONOGRAPH.md` (or `_PROFILE.md` for bounded profiles) | same path, `draft_noncurrent` | new | `active_provisional` | self-containment / fidelity / name-and-reference / rule audit |
| Kaori monograph revision (if the audits require it) | Kaori | `04 Character Modeling/HIBIKE_KAORI_CHARACTER_MONOGRAPH.md` | `08 Audits and Manifests/HIBIKE_MACRP_2026-12-A/drafts/HIBIKE_KAORI_CHARACTER_MONOGRAPH_v0.2_DRAFT.md` | revised in place at acceptance; draft retired | `active_provisional` | fidelity / adversarial / self-containment |
| Kaori independent audit | Kaori v0.1 | `08 Audits and Manifests/HIBIKE_KAORI_CHARACTER_MONOGRAPH_AUDIT.md` | run folder | new | canonical audit record at acceptance | — |
| Reciprocal audits | Asuka–Kaori; Mizore–Nozomi; Yuuko–Natsuki; Kumiko–Kanade; others as supported | `08 Audits and Manifests/HIBIKE_<A>_<B>_RECIPROCAL_MODEL_AUDIT.md` | run folder | new | canonical audit record at acceptance | — |
| Ledger additions | per subject | the six cumulative ledgers | run folder (separable change sets) | revised | as ledger | fidelity sample |
| Method revision note | qualification home | `00 Frameworks and Methods/HIBIKE_CHARACTER_MODELING_METHOD.md` | run folder | revised | as method | — |

## 10. Test strategy and results

**Strategy:** test letters follow Section 10.2 of the [reconstruction pass protocol](../../../../governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md#102-test-battery). Per changed or new subject, including an existing monograph the run revises: E (adversarial out-of-character), G (calibration and abstention), A (canonical encounter) or B (controlled counterfactual), and an individuation check (C cross-character discrimination, or the control arm of A); F (monograph-only usability) for every new or generally revised monograph of a central subject; D (extended interaction) for the reciprocal configurations; and source-constrained Japanese realization with source-grounded controls and fluent near-misses (addressee, authority, exposure, state, stakes and setting varied; dialect density, catchphrases and politeness not equated with voice). Contexts: ordinary social, competition, institutional conflict, friendship, mentorship, professional and post-school where supported. Untargeted regression probes cover the existing audited models.

**Exposure facts:** every respondent and author has latent knowledge of the work that cannot be excluded. Outcome exposure is at best `MASKED` (or rule-holdout `MASKED` for occurrences a rule does not cite); `HELD_OUT` is not claimed. Probes designed before revision and kept from revisers are `SEALED_FROM_REVISERS`. Results report denominators, never accuracy percentages. No independent native-speaker validation is claimed.

**Probe set:** designers PD-1, PD-2, PD-3; custodian: a working-plane custody location that the principal and every author are instructed not to open; sealed digests recorded here in tranche 2, before any revision; full set committed after drafts freeze, with digest check.

## 11. Baseline comparison

Pending (stage 4).

## 12. Acceptance

Pending (stage 4).

## 13. Completion, remaining gaps and leads

Pending. No MACRP-F proposal at this checkpoint.

## 14. Checkpoints and resumption

| Stage | Stage state | Commit | Audit (head and result) | Verified by | Next authorized action |
|---|---|---|---|---|---|
| 1 Configuration and baseline | IN_PROGRESS | this tranche | pending | principal | publish tranche 1; await exact-head audit |
| 2 Independent findings frozen | IN_PROGRESS (working plane) | — | — | — | verify receipts and coverage; publish tranche 2 |
| 3 Drafts | PLANNED | — | — | — | — |
| 4 Acceptance and completion | PLANNED | — | — | — | — |
