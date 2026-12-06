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

**Current stage and state:**
- Stage 1 (configuration and baseline): `COMPLETED`. Tranche 1 was published on PR #819, and the exact-head repository audit passed at `a41e89df`. The owner-side correction `0890fb88` fixed the test-strategy sentence (Section 10).
- Stage 2 (independent findings): `COMPLETED` with this tranche. The 24 wave-1 finding records are frozen and committed under `findings/`, and the targeted-evidence record is published beside this record.
- Stage 3 (drafts): `IN_PROGRESS` in the working plane, outside Git. Seven integration drafts are under independent fidelity, adversarial and self-containment review: Natsuki, Yuuko, Mizore, Mayu, Kanade, Nozomi and the Kaori revision. Broad-cast drafts are being written for Taki and Azusa.

**Next authorized action:** finish the stage-3 reviews and revision rounds and freeze the revised drafts. Then run the reciprocal audits and administer the sealed tests (Section 10). After that, publish tranche 3: drafts, reviews, the qualification register and the ledger change sets.

**Open blockers and holds:** none.
- The reread test was met at run level by the union of participants' reading (Section 2 and the targeted-evidence record). On 2026-12-06 the owner chose to **waive** it as a recorded deviation rather than seek MACRP-F (Section 2, owner directions). No owner hold applies.
- Current-state findings CS-02 and CS-03 (Section 3) remain recorded obligations. They do not block this run's declared scope.

```yaml
macrp_run:
  run_id: HIBIKE-MACRP-2026-12-A
  modes:
    all_in_scope_subjects: MACRP-R + MACRP-T   # see Section 2; no MACRP-F
  pass_state: active
  accepted_subjects: []
  next_stage: 3 drafts frozen
  owner_deviations:
    - 2026-12-06 reread test met at run level by union coverage; owner waived it (no MACRP-F); see Section 2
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
  pull_request: 819
  last_audited_head: a41e89df161278f9e70399fd152011151e4d45c5   # tranche 1; repository audit passed
  last_verified_checkpoint: tranche 1 (a41e89df161278f9e70399fd152011151e4d45c5)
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
| Diagnostic units or selection rule (MACRP-T), and the reread test result | Rule: for each subject, locate occurrences by verified name-form search across V01–V14, then inspect targeted windows around decisive scenes (state changes, conflicts, repairs, ordinary-life scenes, adverse occurrences, focalized interiority), with priority regions V04 and V10 (polyphonic and ordinary life), V05–V06 (Rikka/Tachibana), V07 (post-nationals and mentorship), V13 (Natsuki-centered retrospective) and V14 (post-school, succession, ensemble). These regions are investigative priorities, not instructions to reread them in full. Reread test: the per-participant bound is packet amendment A1 (no participant reads in full more than about one third of any volume, and no per-unit record sequence). **Result (tranche 2): met at run level.** The union of participants' reported full reading covers 61–92% of the paragraphs of V01–V04 and V07–V14, about 73% of the boundary overall. No per-unit records were produced. See the targeted-evidence record, §3–§4. **Owner waiver of 2026-12-06**, recorded as a deviation (scope changes below). From amendment A4 onward, reading is limited to locator verification. |
| MACRP-F gate route | Not applicable. |
| Workstreams in scope | 1–12, all applicable (Section 5). |
| Write paths inside the project root | `08 Audits and Manifests/HIBIKE_MACRP_2026-12-A/` (run record, finding records, targeted-evidence record, probe set after release, reviews); `04 Character Modeling/` (new monographs, Kaori revision, qualification register); `03 Longitudinal Ledgers/` (the six mutable cumulative ledgers listed above); `00 Frameworks and Methods/HIBIKE_CHARACTER_MODELING_METHOD.md` (revision note naming the qualification home); `CURRENT_STATE_AND_CORPUS_MAP.md` (run record and run summary). Frozen sequential readings, frozen checkpoints, the source lock, locator indexes, the blind prediction and its evaluation, and existing audits are read-only. |
| Artifacts held by this run as mutable owner | As listed in `macrp_run.held_artifacts` and in the entrypoint. The four audited monographs (Kumiko, Reina, Shuuichi, Asuka) are **not** held; any finding that would require revising one is recorded as an obligation, and holding it would need a recorded scope note before editing. |
| Run-specific acceptance criteria | R1 every qualification decision for the priority subjects and the reassessment pool recorded with outcome, reason and deciding evidence, independent of prominence or artifact length; R2 Kaori's independent fidelity and adversarial audit completed and its outcome applied; R3 Asuka–Kaori reciprocal investigation completed; R4 entrypoint inventory discrepancy (CS-01) resolved; R5 every promoted mechanism carries trigger, state validity, competing motives with arbitration or a recorded limit, inhibitors, supporting and disconfirming occurrences; R6 no regression of accepted constraints in existing audited models; R7 validation exposure facts recorded per probe, no accuracy percentages, and no native-speaker validation claim. |
| Stop conditions | Missing or inaccessible locked source; loss of independent contexts; a scope boundary the work would cross (including any need for MACRP-F or source admission); unresolved authority over a held artifact; semantically material drift of `main` over a governing input. |

**Scope changes:**

- 2026-12-06, packet amendment A1 (selection discipline within scope, not a scope change): after wave-1 launch the principal found the briefs did not bound per-participant reading volume, which could breach the reread test where a subject focalizes most of a volume (for example V13). A1 bounds each participant to targeted windows and at most about one third of any volume read in full, and requires reported ranges. It was delivered to all running participants before their findings were returned and is included in the packet for every later participant. SHA-256 of the amendment file is recorded in Section 6.
- 2026-12-06, packet amendment A2 (input, not scope): the frozen roster-census record (`findings/S-RC.md`) became an **optional** input for the integration authors. Its tier labels use the census author's own definitions and do not decide qualification.
- 2026-12-06, packet amendment A3 (isolation): every participant got a private scratch directory inside the working plane. Participants must disclose whether they listed or opened anything in the runtime's shared session scratch space. Exposure incident X-01 (Section 6) explains why.
- 2026-12-06, packet amendment A4 (selection discipline): once the union coverage was found (below), every participant still reading the source was limited to the located paragraph with about five paragraphs of context, to check a specific locator. This applies to every later reviewer, auditor and test judge too. No new source-reading specialist was launched after A4.
- **Owner directions of 2026-12-06** (genuine owner messages in the session chat; recorded verbatim in the working-plane coordinator record):
  1. *Test lettering.* The owner endorsed the PR #819 review finding: "Test E (adversarial) and G (calibration) are required for every changed subject, including Kaori." The run applied this before any revision began. The probe sets already carried E and G for every changed priority subject and for Kaori (Section 10), and the strategy text was corrected (`0890fb88`, then Section 10).
  2. *Reread test — owner-approved deviation.* The reread test was met at run level by union coverage (targeted-evidence record §4). The principal asked for direction. The owner first chose to treat the work as MACRP-F. The principal then explained that MACRP-F cannot be applied retroactively: protocol §4.3 requires an initiation gate before the first reading, a new generation and entrypoint, and per-unit sequential readings. The owner then chose to **waive the test** for this run's union coverage, letting this MACRP-R + MACRP-T run proceed to acceptance and promotion. No MACRP-F is claimed. The waiver does not turn the union reading into sequential coverage, and it does not support any completeness claim about a volume or ledger (targeted-evidence record §6).
  3. *Cast scope.* The owner asked the run to produce as many broad-cast monographs as the weekly budget allows. Broad-cast candidates are drafted in order of sealed-probe coverage. A subject that qualifies but is not produced is recorded `QUALIFIED_PENDING` in the qualification register, with the reason.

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

Wave 1 covers the 24 specialists and auditors and the three probe designers. Wave 2 covers the integration authors. Wave 3 covers the draft reviewers. Each manifest maps a brief to its SHA-256, computed when the brief was frozen. Every brief was frozen before its participant was launched.

| Packet file (working plane `packets/`) | Wave | SHA-256 |
|---|---|---|
| `AMENDMENT_A1.md` | shared | `da9f892a3442d3a4efdc662c2d1ab4aa2921cc141039165b4e65331018c7bf08` |
| `AMENDMENT_A2.md` | shared | `72f2706acde026adef78764a9dfbbd2ec2d5db421743c4ff370a3bcc4bba3118` |
| `AMENDMENT_A3.md` | shared | `f9b76c8a2267a8d80079a9f47c710012da460bcb9b84d7e63f88f1f26a12f642` |
| `AMENDMENT_A4.md` | shared | `f4c38a14cb5e236693e550ec2b47ee1f2ae88b06f63c32d82a781808f9514fb8` |
| `COMMON_PACKET.md` | shared | `52dc497c1b80969519d8c8f930ad84951478837869a4a3bc80642d4b8966d31b` |
| `COMMON_PACKET_W2.md` | shared | `40eb959347d989f75bea92e925353412934a20da9e76696c30d90a60dbe570c1` |
| `REVISION_ROUND.md` | shared | `6a7ed202df8eef1198bd849d45f1691c641418ccec7b9057cc92edb7fe4cdf9c` |
| `W1_BRIEF_MANIFEST.json` (manifest) | W1 | `02dfbcda75c4f4df8f69af1cced2ae09d71022a792c405153e51fe32a10e1643` |
| `S-PSY-KANADE.md` | W1 | `7105e4facfcc514a15956bcdcc66ad304ebd7196262add60079e75f7c6d9bcee` |
| `S-VOX-KANADE.md` | W1 | `aa939b68566205866dcb1f103855fdcc4b09d512fe94e507d307e322b0f35434` |
| `S-PSY-MIZORE.md` | W1 | `ac20c2c516a4c36f82eff4f960e801cffd6631b7e7bf87fb71ad7519e0a5cb0f` |
| `S-VOX-MIZORE.md` | W1 | `dc5509bf69c124aeddcb861ef05cc75380a6c15c99dd99918ed72a61d4e4aa37` |
| `S-PSY-NOZOMI.md` | W1 | `68a9888911cce30862ff1eddbdaa65aeb14cf827ede5e6169594928cc77b3eee` |
| `S-VOX-NOZOMI.md` | W1 | `5496d78611e5057895e4f23a366ebf18948af2c53fa295634623228cf767a9ae` |
| `S-PSY-YUUKO.md` | W1 | `172944301ad73648cc8963aedffa330225e12c93b0dedc723e83dabc175b1835` |
| `S-VOX-YUUKO.md` | W1 | `bbec28a8c593bbecb6d037211a8396d97dd3327afaf888ab463390226a4a8fde` |
| `S-PSY-NATSUKI.md` | W1 | `0d5c45111b059bd1e1983dab5db2ca2e60b163fb2dddb2392812605adb38ec9c` |
| `S-VOX-NATSUKI.md` | W1 | `11c7f308103b6b3408ca802a0cbc64c9d5681627b7edb0bb682188841a8263f8` |
| `S-PSY-MAYU.md` | W1 | `fce9598175f50f12ccd0d44b1e5f4313726983320fac8f85fcf130b5c1395a5e` |
| `S-VOX-MAYU.md` | W1 | `20dd1d4ce6a93679a8f45aa37b41b74e3465edebd6f0b48f7f75cd37762c6c45` |
| `S-REL-MIZORE-NOZOMI.md` | W1 | `6b11ea68f2cb2734a68377507ffcdcac41e4cba2180d34adba48b1a978e7fb6e` |
| `S-REL-YUUKO-NATSUKI.md` | W1 | `b1f1a46bc8599d5165eded960033bcdda380fcb994c5fb75ef2715ca3940e2af` |
| `S-REL-KANADE.md` | W1 | `a25b2b44dca8adb955e0e57ec7df010b5168e2082ddf8516c92fb2dc9d45b5b1` |
| `S-REL-ASUKA-KAORI.md` | W1 | `95a9e4d2b70367802c3256e3d7650374065622e6d10175bfbcc3a5c52a3c8b77` |
| `AUD-KAORI-F.md` | W1 | `73457c6fff03b9b9f5e11f220f27c493aeb2a69cc8ebe4b61b80cfb34ea0ef5e` |
| `AUD-KAORI-X.md` | W1 | `a732a6cb9d20cb39450be5d28cc42e92ac7a5bf9c542978d0aa0504bd8dd827c` |
| `S-GRP-Y1.md` | W1 | `febf28b5d7ad296fb72fffaaed24c41f34e6b889cf767e4386b2db51c4534534` |
| `S-GRP-SENIORS.md` | W1 | `fedf94a30f507c25bb7eb20cc020fabd1c9f3d5c2fe891d7fb01f6b1448ec7e0` |
| `S-GRP-JUNIORS.md` | W1 | `e4d0562df664fd08acfde3dccb34b1d5603a0548d397cd291eca4865a0925a55` |
| `S-GRP-RIKKA.md` | W1 | `6cc8b5b003043a4d9451f90345821aaa353a17b9b6bb867216ccce38e6b313c1` |
| `S-GRP-ADULTS.md` | W1 | `93c8cc64daa6c59a270217c58ee1977304dc4a72c9b3398b2fc63833a9dde949` |
| `S-RC.md` | W1 | `5deae99b696b1ebf4c7a9c47124ce795dae7b7e8fc073e61231b50d1af3218cf` |
| `PD-1.md` | W1 | `4f2566277bc413aaacd596c7a4c30f1c4a30f3830ec54ed4fe7d1156ef776715` |
| `PD-2.md` | W1 | `a4b340f88c2c55f770cbbcff47d18af0bfe6b79241a9643dca49800fec686281` |
| `PD-3.md` | W1 | `171a014055a9b22510c30071159b999e5557e9aac205a665fa574b6cb04387e2` |
| `W2_BRIEF_MANIFEST.json` (manifest) | W2 | `9aa45281b7ac3da4fc89f3a44b6f4474056a999438f78e26cfd7e37d44ef4df5` |
| `INT-KANADE.md` | W2 | `fe9e84f7f15d02bd9d8457010166ba2b8d49d909a85db59a469246828e7f1c00` |
| `INT-MIZORE.md` | W2 | `49489c4827a37bb8a55932560380c4bb1744f7e71c572aa25ec805a60ac8f32e` |
| `INT-NOZOMI.md` | W2 | `8b1040dfafd05a444e7ffb7992d51239c55d757e49a7a2f261e27360cb40601d` |
| `INT-YUUKO.md` | W2 | `5cd6fdb7f7f68e2f14ba0adaffd720af0378c0186d4e4bdc6984bb8babbd7c6d` |
| `INT-NATSUKI.md` | W2 | `b33558e5077601a81c86cdf884f91977da8dba888430e4d30f5d142d4d68153b` |
| `INT-MAYU.md` | W2 | `a97aa19e5d27bf4b2b94afad19f85fcce90b95ccf79c02d1268e62480de3097c` |
| `INT-KAORI.md` | W2 | `be1f9383f3e21a903cca5ef962f469d4912b7fd7b4ee966e2196ea5bbe4c95be` |
| `INT-TAKI.md` | W2 | `95af4ae0395de2c75c4f575bd613e2cfd636d44098338156e6a03bd4e49a70e6` |
| `INT-AZUSA.md` | W2 | `541ac286d955eaff6d63bb709043cf30f5c9e7412351c8318a1b7057be48e217` |
| `W3_BRIEF_MANIFEST.json` (manifest) | W3 | `9354fc0fc7c2d811dffa7fdf3639ab4e88e2171b74209621b51db093472fc187` |
| `REV-F-NATSUKI.md` | W3 | `0e69653021030b3982e82d315e983d80f9c0bbf2f4eeb548c88eae2520c40cd4` |
| `REV-X-NATSUKI.md` | W3 | `15e41ed56daa0d36b07759a0ccdd2c2536272d61f9d022f2ba4b74129339bf99` |
| `REV-S-NATSUKI.md` | W3 | `a43045c469ff2479779935b45c0c3c38f0996edd87a6f5bb2f57a041b6fb9bf3` |
| `REV-F-YUUKO.md` | W3 | `f59fb505c8a467db9fac71a839b1236acb9f619d5687773f4f591ec329ed2bb5` |
| `REV-X-YUUKO.md` | W3 | `9a3e3922bb3e67f3229deadf164bc3ce03ad28c6114f9b28ee78da06a5b0ac8b` |
| `REV-S-YUUKO.md` | W3 | `a6baf6b04a5493d7fbdb95d6237307b423de2437cc0e01c25c46aeaee0307e7a` |
| `REV-F-MIZORE.md` | W3 | `a1f2144f2ff55de939b53a95a5e57e57aa373a899c5fdb443dc73c5ba4a973f2` |
| `REV-X-MIZORE.md` | W3 | `6be6ba70bc50fd0c823f79a6d34cc5cad5d87f97f5fc9d6ed324e4f1a49d34d1` |
| `REV-S-MIZORE.md` | W3 | `2bf3afc915cdcc7a39e42727886a918ab5563f1cacaac464a4df14689d99fc26` |
| `REV-F-MAYU.md` | W3 | `bc4130ffa08d6eee6aa1e2609c1066b3d07c7b9814de0dc74e772c486d3c408e` |
| `REV-X-MAYU.md` | W3 | `37bad070ed1a1385789655d999444be905b601b04e71ba92cbe9e8bfc5262fb0` |
| `REV-S-MAYU.md` | W3 | `c74954ebfb0a2ad36c8f50249591cbbad53d8aad406a3a4b645408f8f1607a8e` |
| `REV-F-KANADE.md` | W3 | `a483809109d94133d363c3d851b34968924833fe0d0b93e5d444d27d55b74082` |
| `REV-X-KANADE.md` | W3 | `f8247faeab758a05d6a98d2fa18f63a7c52ba9e615677fb9e0ad6718c2261fa7` |
| `REV-S-KANADE.md` | W3 | `d5ed7b68da6f0f6658e033ec8933723060f80673800da1c62bd427742c47dde5` |
| `REV-F-NOZOMI.md` | W3 | `3a59c47e9e30734c312f495aa4f792d38a7dc73974a2757f1b1a7eca36091074` |
| `REV-X-NOZOMI.md` | W3 | `9646f5710719c64b76b8c0da779857a0dd3d40f09bcadb2b26cabe2a8be98256` |
| `REV-S-NOZOMI.md` | W3 | `69cad1cf7bd063d62031cc547f4fba9c70d8d53587afb08ccf9d12f7ec5b3efd` |
| `REV-F-KAORI.md` | W3 | `5edfc40c7dd238f4d8b1f24fddee16cd17c3cabe976791036716d7647c1a230e` |
| `REV-X-KAORI.md` | W3 | `fa241fbed8793f3e07bb47cc5cd4021e4cf425863c7568de6d909e3a9c60c253` |
| `REV-S-KAORI.md` | W3 | `fe291883a71d90c87fc35f567c02db5ecf3abf2645a34f468d5134d8a7787869` |

**Receipts (wave 1).** Each frozen finding record opens with a Receipt section. The table condenses those Receipts. A clerical participant extracted it from the records, and the principal reviewed the extraction. Every cell is self-reported by the participant, not observed. Model identifiers are redacted as `[model]`. The source ranges each participant read are in its finding record and summarised in the targeted-evidence record §2. Integration authors and reviewers record their Receipts in their own files, which are committed with tranche 3.

| Participant | Context separation | Packets read | Baseline artifacts read, and order | Other findings or drafts seen | Probe material seen | Auto-loaded instructions | Latent knowledge | Observed settings | Incidents disclosed |
|---|---|---|---|---|---|---|---|---|---|
| AUD-KAORI-F | Independent subagent context; no principal diagnosis or other participant output seen; context compacted once | Not stated (method doc read in full; no packets listed) | Method doc in full first; monograph read in full AFTER own source sample; ledgers excerpts, Shuuichi/Asuka audits skimmed after; all baseline read before some later source windows | none (did not read coordinator/, probes_custody/, findings/, drafts/) | none | workspace AGENTS.md; user auto-memory index; neither used as evidence | Recognized the work, general familiarity incl. Asuka-Kaori; states none used as evidence, backtesting driven by grep hits | Model: [model]; effort UNKNOWN | Context compaction; two working-note locators corrected; no volume reached 1/3 (max ~12-13%); read monograph before source for some windows (approximate order) |
| AUD-KAORI-X | Independent subagent context; no principal diagnosis; did not read coordinator/, probes_custody/, findings/, drafts/, logs/ | Not stated (method doc read in full) | Method doc first; monograph read BEFORE source (self-containment answers frozen first); readings/ledgers/Shuuichi audit consulted after source work | none | none | workspace AGENTS.md, MEMORY.md index, commit-attribution text; not used | Recognized Sound! Euphonium; noted novel differs from anime; no recalled detail used as evidence | Model: [model]; effort UNKNOWN | Anchoring risk: monograph read before source; A1 arrived late (within bound, max ~15%); handoff 'section 15.6' and 'initiation 5.5.1' not among inputs |
| S-GRP-ADULTS | Independent subagent context; principal diagnosis not available | packets/COMMON_PACKET.md, AMENDMENT_A1.md, S-GRP-ADULTS.md (full) | Method doc first; run record by grep only; ledgers/readings/locator index read or grepped AFTER source (few late source checks after baseline grep) | none opened | none | workspace AGENTS.md, user auto-memory index; not used | Recognized the Sound! Euphonium novels; none used as evidence; hits found by grep | Model: [model]; effort UNKNOWN | Shared-scratchpad helper script overwritten by another process; traceback showed foreign path string; no other files opened; no volume past ~13-19% |
| S-GRP-JUNIORS | Own subagent context compacted more than once; shared scratchpad; saw sibling folder/file names; no content seen | packets/COMMON_PACKET.md, AMENDMENT_A1.md, S-GRP-JUNIORS.md | Method first; source before baseline for decisive passages; then readings 08-14, ledgers, checkpoints, monographs (name lines); some post-baseline source windows marked | Saw count of files in findings/ (no names, no content) | none | workspace AGENTS.md, user memory index, git-status snapshot, generic tool/safety instructions; not used | Recognized the work, franchise knowledge; not used as evidence; cannot exclude priming of window choice | Model ID [model]; effort UNKNOWN | Shared scratchpad: helper script overwritten by another participant's; moved to private subfolder; compaction; V14 ~33% |
| S-GRP-RIKKA | Independent subagent context, continued from compacted summary of own work; no other participant material | packets/COMMON_PACKET.md, AMENDMENT_A1.md, S-GRP-RIKKA.md (full) | Method + run record lines 1-210 BEFORE source; V05-V06 checkpoint/readings, ledger grep lines, locator indexes AFTER source; some baseline-prompted verification windows | none (only wrote own file) | none | workspace AGENTS.md, user memory index, unrelated git-status snapshot; not used | Recognized work (Takeda Ayano's novels); no recalled details used; name romanization marked UNRESOLVED | Model [model]; effort UNKNOWN | Context compaction; V06 about 33.6% (at/marginally above bound); saw run record before source (disclosed) |
| S-GRP-SENIORS | Own subagent context; compacted once; no principal diagnosis | packets/COMMON_PACKET.md, AMENDMENT_A1.md, S-GRP-SENIORS.md (full) | Method before source; readings/ledgers/monographs/audits grep extracts AFTER source; did not open run record | Saw directory listing of other participants' scratch names and about a dozen lines of shared read log (locators only); opened none of their notes/findings | none | workspace AGENTS.md, user memory index, outer-repo git status snapshot; not used | Recognized Takeda Ayano's novels; recalled facts (Tomoe, Gotou/Riko, Aoi); verified or not used | Model: [model]; effort UNKNOWN | Shared scratchpad: helper rd.py overwritten mid-session; saw other participants' scratch listing and shared read log lines; moved to private subfolder; V01/V04 near 1/3 |
| S-GRP-Y1 | Independent subagent context; compacted once; directory listing used only to confirm own output absent | packets/COMMON_PACKET.md, AMENDMENT_A1.md, S-GRP-Y1.md | Method first; source first; baseline (readings, ledgers, monographs, audits hit lines, locator-index header) after; some baseline-led verification windows; did not open run record | none | none | workspace AGENTS.md, user auto-memory index, git-status snapshot, commit-attribution reminder; not used | Recognized Sound! Euphonium; recalled facts none used as evidence; one wrong recall corrected by text | Model [model]; effort UNKNOWN | Context compaction (helper script logged windows); all volumes under 1/3 (max V04 0.21) |
| S-PSY-KANADE | Fresh subagent context; compacted once; read own session transcript (tool-call list) once to audit ranges after A1 | packets/COMMON_PACKET.md, S-PSY-KANADE.md, AMENDMENT_A1.md (received mid-task) | Method first; baseline (deep readings, checkpoints, ledgers, Kumiko monograph lines) after source; 07 indexes only as incidental grep lines; run record avoided | none | none | workspace AGENTS.md, user memory index, git-status snapshot, coordinator A1 notice; not evidence | Recognises the series incl. adaptations; none used as evidence; may have steered search | Model [model]; effort not exposed (UNKNOWN) | V14 33.7% and V08 30.7% (38.8% incl truncated) in full; scan ranges closer to read-through than A1 allows; A1 arrived after all source inspection |
| S-PSY-MAYU | Independent subagent context; compacted once; no principal diagnosis or other output | packets/COMMON_PACKET.md, S-PSY-MAYU.md, AMENDMENT_A1.md | Method first; source (focalized/decisive scenes) before baseline; baseline deep readings, ledgers, Kumiko monograph/audits, corpus map, one locator-index excerpt after | none | none | workspace AGENTS.md, user memory index; not used | Recognized Sound! Euphonium, aware adaptations diverge; no recalled detail used as evidence | Model [model]; effort UNKNOWN | Exceeded 1/3 bound before A1: V11 ~48%, V12 ~52%, V14 ~42%; no extension after A1 |
| S-PSY-MIZORE | Independent subagent context; saw three other participants' file names in findings/ listing, opened none | packets/COMMON_PACKET.md, S-PSY-MIZORE.md, AMENDMENT_A1.md (all full) | Method first; source before baseline; baseline grep-extracted after source; run record not opened; one locator-index grep result | Saw three file names only | none | workspace AGENTS.md, user MEMORY index, git-status snapshot; A1 notice via runtime message; not evidence | Recognized work, aware of Mizore/Nozomi film; none used as evidence; one working note withdrawn | Model [model]; effort not exposed (UNKNOWN) | Exceeded 1/3 in V02 (~37%) and V09 (~38%) before A1; V07 ~32% |
| S-PSY-NATSUKI | Session started from compacted summary of own earlier work; no other participant output; findings/ listing showed empty | packets/COMMON_PACKET.md, S-PSY-NATSUKI.md, AMENDMENT_A1.md | Method first; source first pass; baseline (ledgers, readings) after; only file-name inventory of 03/04/07/08 before; two verification windows after baseline | none (findings/ listed empty) | none | workspace AGENTS.md, user MEMORY.md index, git-status snapshot, commit-attribution reminder; not evidence | Recognized work, general franchise facts (V13 Natsuki-centred); none used as evidence | Model [model]; effort UNKNOWN | V13 truncated opening-scan touched every paragraph S02-S06 before A1 (author: exceedance of A1 spirit); full-text ~25% |
| S-PSY-NOZOMI | Own context; saw no principal diagnosis or other output; compacted mid-run | packets/COMMON_PACKET.md, S-PSY-NOZOMI.md, AMENDMENT_A1.md | Method first; baseline grep-targeted windows read only after source work; one V13 window first read after baseline | none | none | workspace AGENTS.md, user auto-memory index, auto-mode tooling note, compaction summary; not used | Recognized work, adaptations centred on Nozomi/Mizore; no recalled detail used | Model [model]; effort UNKNOWN | Mid-run compaction; V02 ~36% exceeded bound before A1; V09 ~33%; V13 reached about one third |
| S-PSY-YUUKO | Independent subagent context; no integrator diagnosis; compacted once | packets/COMMON_PACKET.md, S-PSY-YUUKO.md, AMENDMENT_A1.md | Method first (names Yuuko Tier-A candidate); baseline after source; targeted grep+partial reads; behavior/voice ledgers not opened; verification re-reads after baseline | none | none | workspace AGENTS.md, user auto-memory index, git-status snapshot; not evidence | Recognized Hibike! Euphonium, adaptations; used once as contamination check only; no evidence use | Model ID [model]; effort UNKNOWN | V13 ~38% (~1,060 of ~2,760) read before A1; no new V13 after A1 |
| S-RC | Independent subagent context; no principal diagnosis; compacted once | COMMON_PACKET.md, AMENDMENT_A1.md, S-RC.md (full) | Method, CURRENT_STATE map lines, run record lines 1-80 plus grep hits (principal planning record; seen before forming triage), ledger/readings excerpts; V05 deep reading line seen before V05 openings | Saw file-name listings of packets/ and tools/ incl other participants' script names and findings/ entry count; opened none | none | workspace AGENTS.md, user auto-memory index, git-status snapshot; not evidence | Recognized Sound! Euphonium, used only to build search strings; verified or marked | Model [model]; effort UNKNOWN | Disclosed seeing run record (CS-03) before forming triage; A1 in force from start; no volume reached 1/3; saw other participants' script names |
| S-REL-ASUKA-KAORI | Independent subagent context; no principal diagnosis; compacted once | packets/COMMON_PACKET.md, AMENDMENT_A1.md, S-REL-ASUKA-KAORI.md | Method first; source windows for decisive passages before baseline; then relationship ledger rows, Kaori monograph in full, Asuka monograph lines, audits; saw run-record folder name only | none (file count of findings/ only) | none | workspace AGENTS.md, user MEMORY.md titles, runtime reminders; not evidence | Recognized novels/anime, popular Asuka-Kaori reading; none used as evidence | Model [model]; effort UNKNOWN | Compaction; saw run-record file in listing, did not open; no volume beyond A1 bound |
| S-REL-KANADE | Own subagent context; no integrator diagnosis; compacted once (summary of own notes) | COMMON_PACKET.md, S-REL-KANADE.md, AMENDMENT_A1.md (mid-task) | Method first (V1 baseline notes on Kanade seen before source); ledgers, readings, Kumiko monograph, audit section after source; locator indexes not opened | none (listed findings/ to confirm existence) | none | workspace AGENTS.md, user auto-memory index, git-status snapshot; not evidence | Recognizes Sound! Euphonium and anime in general; none used as evidence | Model [model]; effort UNKNOWN | ~44% of V08 read before A1 (above bound); method doc contained V1 notes seen pre-source |
| S-REL-MIZORE-NOZOMI | Independent subagent context; principal diagnosis not available; counted findings/ entries only | COMMON_PACKET.md (v1), S-REL-MIZORE-NOZOMI.md, AMENDMENT_A1.md (mid-task) | Method first; decisive passages source before baseline; ledgers/readings/audit after source; run-record folder not opened | none | none | workspace AGENTS.md, user MEMORY.md index; not used | Recognises the work and that a Mizore/Nozomi arc was adapted; none used as evidence | Model [model]; effort UNKNOWN | Exceeded bound before A1: V02 ~46%, V09 ~36%; V13 stopped ~33% |
| S-REL-YUUKO-NATSUKI | Independent context; compacted mid-run into summary of own notes; findings/ file count only | packets/COMMON_PACKET.md, S-REL-YUUKO-NATSUKI.md, AMENDMENT_A1.md | Method first; baseline files opened only after source phase; post-baseline source checks listed (some baseline-prompted) | none | none | workspace AGENTS.md, user auto-memory index, git status snapshot; none used | Recognizes work and anime adaptations incl. anime-only Yuuko-Reina plea; no recalled detail used as evidence | Model [model]; effort UNKNOWN | V13 ~34% (at or marginally above bound) after A1 targeted windows; saw run-record folder name only |
| S-VOX-KANADE | Independent subagent context; no principal diagnosis | packets/COMMON_PACKET.md, S-VOX-KANADE.md, AMENDMENT_A1.md (mid-task) | Method first (two V1 Kanade notes seen before source); baseline Grep-targeted after source; V12 locator index cue lookups | none | none | workspace AGENTS.md, user auto-memory index, coordinator amendment message; no character content | Recognized work incl. adaptation-era impressions; none used as evidence | Model [model]; effort UNKNOWN | V08 ~32.5% and V14 ~33.3% at bound when A1 arrived; wrote tools under tools/ (not committed); two attribution errors fixed |
| S-VOX-MAYU | Not stated; read none of coordinator/, probes_custody/, findings/, drafts/; did not open scratchpad files of others | packets/COMMON_PACKET.md, S-VOX-MAYU.md, AMENDMENT_A1.md (reached partway) | Method Mayu lines before source; readings, ledgers, V14 locator index (grep) after source; run record, monographs not read | none | none | workspace AGENTS.md, user memory index; neither bears on content | Recalled only that Mayu is a transfer euphonium player from Seira; not used | Model [model]; effort UNKNOWN | Shared scratchpad holds others' files (not opened); passed 1/3 bound in V12 (35.4%) and V14 (39.7%) before A1 |
| S-VOX-MIZORE | Subagent fresh context; compacted once; no output from others | packets/COMMON_PACKET.md, S-VOX-MIZORE.md, AMENDMENT_A1.md (after source extraction essentially complete); method in full | All source extraction before any baseline interpretation; ledgers/readings read after | none (wrote own file in findings/) | none | workspace AGENTS.md, user memory index (unrelated), git-status snapshot, commit-attribution reminder, environment notes; not evidence | Recognises work, knows screen adaptations incl. one on this pair; no recalled detail used | Model [model]; effort UNKNOWN | Compaction; V13 at margin (~33%, mostly compact view); wrote tools (not committed) |
| S-VOX-NATSUKI | Independent context; did not open others' findings/briefs or tools/make_briefs_w1.py; compacted mid-task | packets/COMMON_PACKET.md, S-VOX-NATSUKI.md, AMENDMENT_A1.md (mid-task) | Method first; ledgers, readings, locator indexes (grep rows) after source pass; directory listings of 04/08 only | none | none | workspace AGENTS.md, auto-memory index (unrelated), git-status snapshot | Recognized the work and novels/anime, broad outline of arc; none used as evidence | Model [model]; reasoning-effort value 40 exposed; other settings UNKNOWN | ~97% of V13 read (truncated display) before A1; wrote working-plane scripts |
| S-VOX-NOZOMI | Independent subagent context; no principal diagnosis; counted findings/ entries once; did not open coordinator scripts | packets/COMMON_PACKET.md, S-VOX-NOZOMI.md, AMENDMENT_A1.md (mid-task) | Method first; every decisive source passage before baseline; ledgers and readings after; 08 run folder listed and found empty | none | none | workspace AGENTS.md, user auto-memory index, note that final report goes via hand-back tool, coordinator A1 notice | Recognized work; knows film centred on Mizore/Nozomi; none used as evidence | Model [model]; effort UNKNOWN | V13 displayed 44-51% (exceeds bound if displayed counts); V02, V09 at ~31%; one baseline-cited V13 passage uninspected |
| S-VOX-YUUKO | Fresh agent context; compacted once; scratchpad held files of concurrent agents (not opened) | packets/COMMON_PACKET.md, S-VOX-YUUKO.md, AMENDMENT_A1.md (mid-task) | Method in full; baseline read only after source (voice/behavior/state ledger lines, deep reading lines); one V04 S07 recheck prompted by baseline | none | none | workspace AGENTS.md, user auto-memory index, git status snapshot, Claude Code agent/system instructions | Recognizes work; generic picture of character from adaptations; used none as evidence | Model [model]; effort UNKNOWN, not exposed | V13 40% of locators touched (exceeds bound), before A1; shared scratchpad with other agents' files (not opened) |

**Exposure incidents and process defects:**

| ID | What happened | Who and what was exposed | Response and classification |
|---|---|---|---|
| X-01 | Every subagent runs inside a shared session scratch space at runtime. On 2026-12-06 the principal found a probe designer's helper directory there, holding source-line extracts and check scripts, plus a top-level script whose text names PD-1 (probably a sampling helper for untargeted units). The principal ran name and count checks on these files and did not open them. | Three wave-1 group specialists disclosed incidental sight of the shared space: S-GRP-SENIORS saw a directory listing and about 12 lines of another participant's read log (locators only); S-GRP-JUNIORS saw file names; S-GRP-ADULTS saw a foreign file path in an error traceback. Two integration authors listed the shared root once (names only): INT-KANADE and INT-NOZOMI. No participant reports opening the PD-1 script or the designer's helper directory. Specialists are not revisers. | Both items were moved, unopened, into the custody location, with a 15-file SHA-256 manifest. Amendment A3 gave every participant a private scratch directory and requires disclosure. Classification rule: if any reviser of subject X opened the PD-1 script, PD-1 untargeted probes are `REVISERS_EXPOSED` for X. No such disclosure exists, so `SEALED_FROM_REVISERS` holds. |
| X-02 | The probe sets were sealed after the integration authors were launched, but before any draft content existed. PD-3 was sealed at 00:33:57 EST on 2026-12-06, PD-2 at 00:43:22 and PD-1 at 00:52:06. The authors were launched at about 00:32, and the first draft content was written after 01:00. | None. Authors and revisers are barred from the custody location, and designers are barred from findings and drafts. | Every set was sealed before any revision began, so the protocol order (seal, then revise) holds. The launch-order deviation is disclosed. |
| D-01 | The wave-1 briefs did not bound how much of a volume one participant could read. | Wave-1 specialists, before A1 | A1 was delivered before any finding was returned. Section 2, scope changes. |
| D-02 | The wave-1 packet did not include the initiation-policy definition of qualification (§5.5.1). | Wave-1 specialists' tier labels use their own definitions | Wave-1 tier labels are treated as triage only. Integration authors and the qualification register apply §5.5.1. |
| D-03 | The run set no bound on the union of participants' reading, so the reread test was met at run level. | Whole run | A4 was issued; the owner waived the test (Section 2). Targeted-evidence record §4. |
| D-04 | Three integration authors exceeded the wave-2 limit of about 10% of a volume for additional reading: INT-YUUKO (V13, about 12%), INT-KANADE (V14, 14.2%) and INT-NOZOMI (V13, 11.5%). | Those volumes | Disclosed in their Receipts. Included in the union figures, which already exceed the reread threshold. |
| D-05 | Three fidelity reviewers disclosed reading beyond the A4 window of about ±5 paragraphs. REV-F-YUUKO made two over-window reads. REV-F-MAYU reached about 10.5% of V14 and read two dense scenes nearly whole. REV-F-MIZORE reached 12.2% of V09 and 10.7% of V02. Reviews still running at this checkpoint report in tranche 3. | Located scenes around cited locators | Disclosed in each review's Receipt. The reads verified existing locators; no new selection followed. The reads are counted with the union coverage disclosed in the targeted-evidence record. |

## 7. Observations, occurrences and frozen findings

**Frozen finding records (stage 2, wave 1).** The 24 records were frozen in the working plane, each byte-hashed on return, and are committed under `findings/` beside this record. The committed copies differ from the frozen originals in four ways only, all made by script (the working-plane sanitizer):
- any run of Japanese source text longer than 20 characters that matches the locked text is shortened to a brief anchor with an ellipsis;
- model identifiers in Receipts are replaced by a withheld marker;
- local absolute paths are made relative: the repository root is removed, and the working-plane root becomes `<working plane>/` (three records);
- line endings are normalized from CRLF to LF, the repository's byte convention.

The original digests let a reader confirm which frozen record each committed copy derives from. No other byte was changed. The records are retrospective source observations under the common packet's evidence rules. They are not character models and not current authority (`draft_noncurrent`; each carries `do_not_use_as_literary_evidence: true`).

| Participant | Frozen original SHA-256 (working plane) | Committed SHA-256 (`findings/`) | Verbatim runs truncated | Model identifiers redacted |
|---|---|---|---|---|
| AUD-KAORI-F | `bda1bcc60468a6b9837c3e6813962c9a82cb9864f24fda91cad4cc9e177e369f` | `3d8d40764245de97cc49c3827c72b9f26fef581cc8d847369d5f72e9d629372b` | 0 | 2 |
| AUD-KAORI-X | `f7f929381fbdc5bfee7a90e1926e98dff846fbd04271a68459d009c50b1c0c6e` | `10f10d5c83ff8a614828e3839139b5c7a5a01fa4dc6e3d52f73f0fbfa3034290` | 0 | 1 |
| S-GRP-ADULTS | `d9702f956a766832f3550dae23108536d1dbaa325f32a54b2f6ed2a101241dc5` | `ba495cd2825f3cfc1f896c810a8ff3a218cebd777011b8c874238be1e076855b` | 0 | 2 |
| S-GRP-JUNIORS | `29599612eaad4fb1ca07458c4600c06d550be890d3ca5fe93591199d942bb3a6` | `3a29e2e68a99ead2b18b7df2ecbe1fdfe828af8fae5811bc1a8f6824887f1aeb` | 3 | 1 |
| S-GRP-RIKKA | `c2bc1011314f5bf38abed34bab4b7535a153e498bd5a5121f68b9f8b41b2be24` | `5e3534e8877d9a0152737765a2f27264656e2e10e1fa1c57b60913f0e6cd200a` | 0 | 2 |
| S-GRP-SENIORS | `e33e9a6686ddf2b00e3b77686edcb803de6392b90f24a72e25eae51cfcc0de55` | `5f4ce9cd5aebb5b3d6a941ae613bb5b3a50a05cd4239099451a1eb2544c7d95b` | 0 | 2 |
| S-GRP-Y1 | `15d4af7f6f86232b5c88e7da04a63fa46ab82ee267cf587c471dab8e5fae76ad` | `36d5ddcfcdd233d631b84b76cf0708d9035a779b6159ed8d10030fafc3007703` | 2 | 2 |
| S-PSY-KANADE | `71b3f2bc03bd9775c48f4a1a0a770627f110bf4fad555f79b99acd818001a8d0` | `763a6ff2211df6231c2d8b32ed97781bc5fb0b17e4aa9b2cd324ec4e8dee2775` | 0 | 2 |
| S-PSY-MAYU | `561957208badeed62109866e1452a465b9cd2fed926ad0f15cd489fec409324d` | `35561b45fc2f037e1eda00b751044f53415d8ff8eaf3f6e0cc9c8bfb9585dd68` | 0 | 1 |
| S-PSY-MIZORE | `6e880848b6232bf36d084905309ef3b6a337ff7510f95559be856f54b0af32f8` | `0246ea5951d9153cf42ec500f91f872acfc25aada231e36f22b6d8af44a22a74` | 0 | 1 |
| S-PSY-NATSUKI | `72b13eb15b739981bc89ea873d7724478fa286de33c3a322b445534d60352ccf` | `9a016ec4f44dd72167c1f925b3eb1c59f2a5c1bc236e41a36c48a533fb8435a0` | 3 | 2 |
| S-PSY-NOZOMI | `686e2b527939fb29cc27ab6fa6ba09a902482dc078aec572df74b1563108c4de` | `716ff9b323b27a1245aac8e4077a649755b9057c36d1f0bc7442faaf352bae1b` | 0 | 1 |
| S-PSY-YUUKO | `248714aae453fe2ee0460f9ff3dca09689bf0b2047d364bf3deae72a4454b468` | `dcf63a4a5880ec11647afc437ba164779ef178b2f30de271f776b29a75ec4f53` | 0 | 1 |
| S-RC | `2de8c4c53eb110f5b9736da82543d85e513e5c3bd67e2475ff9681197f8540ce` | `93d031a7688587a45801beffe5f2b5fb783ee77cee2514c3367d9e2e53a3f173` | 0 | 1 |
| S-REL-ASUKA-KAORI | `21c0c26bdc5ccbd7b6fa5089bc34053008b9a98f22de80fdba372c3eeaedd03f` | `67e57e9b7930161438b3595a29183246e59dacef03de660c53d5735c003556a6` | 0 | 2 |
| S-REL-KANADE | `4ef89b32908a5fd418976d5a3142aa5ef791a2312a23ece6b2b7d6e320247225` | `2984bb4084b2c4430391cbc49bedb3ecf2b3978063648dfa4de092766feb4fa6` | 0 | 2 |
| S-REL-MIZORE-NOZOMI | `405355b2f2a0fd5d02ced67c986550a9ced7af85607700350e029020aa1593d7` | `b541505f1a0cfc92c44300232eefddd80771cc618f718b8bb414509486a0637c` | 0 | 1 |
| S-REL-YUUKO-NATSUKI | `42ef6fe6b44361d0cbb303b9962b49db9d867e4bc25703978f98668abcbc564d` | `24459484050c90c9498c77390120a6e38d21ac39b788f4b4fcfd9403306a0981` | 0 | 2 |
| S-VOX-KANADE | `2f1d08fcd0c56d1de478b0db878a238a4b821f0ad7731e540919026bfee3cbed` | `b6a2e5ae63891a12d9bc7f9456dd9abba86b076073c1acbb5f919b050c9b78e8` | 4 | 1 |
| S-VOX-MAYU | `6b32b40e7cdc2f501f1a4c78facc45fc9b6a2d7655d718579f664d9a1cc69ebd` | `e5fae9aa796ea9447cacdc254164ef9cc8981540cb4e16451aa27556b5f3a04b` | 0 | 2 |
| S-VOX-MIZORE | `f12affe4b879283c96b41167391c89d6728456c858ee5e56a025d5a029216436` | `e8cb0f7edeffba5fb2b66f568e66a119e11be4d7054e3ae5de9f3617ec3e333a` | 0 | 2 |
| S-VOX-NATSUKI | `59821df7104a1446d9698b7a6432f476e92c22a821b0cd3338d72a69c16f32f7` | `d2f4df7379dd8e777d45f26a2c3d05fe6ff77e42e0a7c48cd806fe30a9181980` | 0 | 2 |
| S-VOX-NOZOMI | `f458d25f8095ddd1f9812fc8364ecc7294ff17bafa1b1aeae6a8ab4e8d0f8ce5` | `9963f078df37cc0a9637b34bfe4a752714022761ccb4809071432831f2832bbe` | 0 | 2 |
| S-VOX-YUUKO | `2df58984fb20a3bb55eb03ed831b0f4fcda3db05c1bbd200a18f7928da9a2eea` | `312c34c7a25b74b728d3e1f182b1238384d956dd2ff18e7b5103e13dd320ed33` | 0 | 2 |

Each record's tier and qualification labels are triage (defect D-02, Section 6). The integration authors decided qualification recommendations under initiation §5.5.1. The occurrence register for each subject sits in its integration author's reconciliation file, published with tranche 3.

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

**Strategy (Section 10.2 default battery of the [reconstruction pass protocol](../../../../governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md#102-test-battery)).** For every subject whose model or monograph changes in this run (each new monograph or bounded profile, and the Kaori revision): **E** adversarial out-of-character and **G** calibration and abstention; at least one of **A** canonical encounter or **B** controlled counterfactual; and an individuation check (**C** cross-character discrimination, or the control arm of A). **F** monograph-only usability for every new or generally revised monograph of a central subject, the Kaori revision included; it complements and never replaces the initiation §5.5.1 self-containment review. **D** extended interaction for the reciprocal configurations (Mizore–Nozomi, Yuuko–Natsuki, Kumiko–Kanade, Asuka–Kaori) and wherever sustained interaction matters to the declared use. A, C and F include a control arm where feasible (a generic sketch of the same character, or no model, answered under the same conditions). If the full battery runs on a stratified sample of a large cast, the sample is recorded, E and G still run for every changed subject, and each omission is recorded with its reason. Contexts: ordinary social, competition, institutional conflict, friendship, mentorship, professional and post-school where the source supports them. Untargeted regression probes, drawn independently of the diagnostic units and of the deficiencies the revision addresses, cover each changed subject and the existing audited Kumiko, Reina, Shuuichi and Asuka models.

**Run-local extension J (not a protocol test letter).** Source-constrained Japanese realization with source-grounded controls and fluent near-misses: addressee, authority, exposure, state, stakes and setting are varied; dialect density, catchphrases and politeness are never equated with voice. J results are reported separately from A–G and make no native-speaker claim.

**Probe lettering.** The frozen probe-designer briefs (PD-1, PD-2, PD-3) define A–G with exactly the protocol §10.2 meanings above; PD-3 adds J. PD-2 reports a designer-local group `R` (untargeted regression probes); at administration each `R` probe is classified to its protocol test from its recorded design, and the classification is recorded with the results. *Correction (tranche 2):* the tranche-1 text of this section mislabeled the tests (E and F swapped, B described as an exposure category, counterfactuals labelled D) and restricted adversarial testing to new central monographs; a targeted correction of the strategy sentence was committed on the series branch on 2026-12-06 (`0890fb88`, after review against protocol §10.2), and tranche 2 extends it with the run-local J, probe-lettering and coverage paragraphs. The probe briefs were not affected.

**Coverage obligation.** The sealed sets cover the priority subjects, Kaori and a named broader cast. Any subject that qualifies later for a new monograph or profile and is not covered by a sealed set receives a supplementary sealed set (E and G at minimum) designed and sealed before its draft is written; otherwise its E/G omission is recorded and it cannot be promoted on test evidence.

**Exposure facts:** every respondent and author has latent knowledge of the work that cannot be excluded. Outcome exposure is at best `MASKED` (or rule-holdout `MASKED` for occurrences a rule does not cite); `HELD_OUT` is not claimed. Probes designed before revision and kept from revisers are `SEALED_FROM_REVISERS`. Results report denominators, never accuracy percentages. No independent native-speaker validation is claimed.

**Probe set:** three designers (PD-1, PD-2, PD-3). Custodian: a working-plane custody location that the principal and every author and reviser are instructed not to open. The full set will be committed after the drafts freeze, with a digest check against the values below. Every set was sealed before any revision began. Seal timing relative to the integration authors' launch is disclosed as X-02 (Section 6).

| Set | Designer scope | Sealed (2026-12-06, EST) | SHA-256 | Probes |
|---|---|---|---|---|
| PD-1 | priority subjects (Kanade, Mizore, Nozomi, Yuuko, Natsuki, Mayu); pairs Mizore–Nozomi, Yuuko–Natsuki, Kumiko–Kanade, Kanade–Mayu; untargeted regression for Kumiko, Reina, Shuuichi and Asuka | 00:52:06 | `ae839920aeafb38ba0f54457267cac41f812c034a5291b812f910fbbf4dd86bd` | 121 (A 45, B 15, C 8, D 5, E 16, F 20, G 12) |
| PD-2 | Kaori, Asuka–Kaori, and a broader cast (Haruka, Aoi, Hazuki, Midori, Motomu, Sally, Mirei, Satsuki, Suzume, Tsubame, Ririka, Tomoe, Azusa, Amika, Taki) | 00:43:22 | `7348d36e8d422260d9d909b67f9db79610e1d6629490b9f95796660e22c2ee17` | 127 (includes 10 designer-local `R` regression probes, classified as A by the custodian) |
| PD-3 | J realization with near-miss controls for the priority subjects and Kaori | 00:33:57 | `0e6f11cf5e1d907512ac7df138ff5bda88dd2d12bb43f61aeab2b0d289bb58a3` | 131 |

**Coverage check (custodian, counts only).** A separate custodian participant read the sealed sets and returned only a subject-by-letter count matrix (SHA-256 `2184a0fe1dd4c4e8c50e33c912804226c24b96039c49557f300efb256d0cff34`, 379 probes in all). The principal saw the counts and no probe content.
- Every changed priority subject, and Kaori, has E and G. E/G counts: Kanade 7/3, Mizore 5/4, Nozomi 4/4, Yuuko 5/4, Natsuki 5/6, Mayu 6/4, Kaori 9/7.
- Each of these seven also has A, B, C, D, F and J.
- Taki, Azusa, Hazuki and Haruka have E and G but no F. A monograph for one of them may count as a central-subject monograph under the F rule. In that case its F test either runs on a supplementary sealed set or is recorded as an omission with the reason.
- Midori has no G and Tsubame has no E. Under the coverage obligation above, either needs a supplementary sealed set before a draft is written.

## 11. Baseline comparison

Pending (stage 4).

## 12. Acceptance

Pending (stage 4).

## 13. Completion, remaining gaps and leads

Pending (stage 4). No MACRP-F proposal: the owner chose to waive the run-level reread test instead (Section 2). Recorded leads so far:
- Asuka-side obligation: the Asuka monograph should not use V10/S03/P0100 and P0107 as Asuka evidence (from the Kaori integration).
- Errata candidates in frozen readings and mutable ledgers, routed to the ledger change sets in tranche 3.
- CS-02 and CS-03.

## 14. Checkpoints and resumption

| Stage | Stage state | Commit | Audit (head and result) | Verified by | Next authorized action |
|---|---|---|---|---|---|
| 1 Configuration and baseline | COMPLETED | `a41e89df161278f9e70399fd152011151e4d45c5` (tranche 1); `0890fb88ad2e3f6725718e9c22bc8806ef5139e6` (owner-side strategy correction) | repository audit passed at `a41e89df` | principal; CI audit | — |
| 2 Independent findings frozen | COMPLETED | this tranche (tranche 2) | pending | principal | exact-head audit of tranche 2 |
| 3 Drafts | IN_PROGRESS (working plane) | — | — | — | reviews, revision rounds, reciprocal audits, freeze; publish tranche 3 |
| 4 Acceptance and completion | PLANNED | — | — | — | — |
