---
title: "Maebashi Witches MACRP run MAEBASHI-MACRP-R-2026-12-A"
artifact_id: "MAEBASHI-MACRP-R-2026-12-A"
artifact_type: macrp_run_record
series: MAEBASHI
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_protocol_version: "1.0"
created: '2026-12-09'
updated: '2026-12-09'
---

# Maebashi Witches MACRP run MAEBASHI-MACRP-R-2026-12-A

This is operational provenance for one Multi-Agent Character Reconstruction Pass. It is never character evidence. The title's canonical entrypoint remains `series/maebashi-witches/MAEBASHI_CURRENT_STATE_AND_CORPUS_MAP.md`; this record is not a second entrypoint.

## 1. Start here

**Current stage and state:**
- Stage 1 (configuration and baseline): `IN_PROGRESS` with this tranche. Configuration, baseline, eligibility, diagnosis, roster and packets are recorded here. Independent participants were dispatched on 2026-12-09 before this record was published; their dispatch is recorded in Section 6 and their outputs stay in the local working plane until frozen.
- Stage 2 (independent findings): `IN_PROGRESS` locally. No finding has been read by the principal.
- Stages 3–4: `PLANNED`.

**Next authorized action:** wait for the exact-head repository audit of this tranche; meanwhile receive and freeze the specialist findings and the sealed probe digest, then publish them as tranche 2.

**Open blockers and holds:**
- **Integration dependency.** The baseline is frozen on `main`. The Phase 2 corrections, the qualification record and the 17 provisional manuscripts are in the unintegrated delta of PR #854 (Section 3). No subject can be accepted until that delta is integrated or the run is refrozen on a `main` that contains it, with the drift check of Protocol Section 2.1 repeated.
- **Acceptance is Codex's.** The owner handoff assigns the independent acceptance audit to Codex. This run submits candidates; it does not promote any draft.

```yaml
macrp_run:
  run_id: MAEBASHI-MACRP-R-2026-12-A
  modes:
    all_in_scope_subjects: MACRP-R   # retrospective reconciliation with bounded verification; no MACRP-T or MACRP-F
  pass_state: active
  accepted_subjects: []
  next_stage: 2 independent findings frozen
  project_root: series/maebashi-witches
  canonical_entrypoint: series/maebashi-witches/MAEBASHI_CURRENT_STATE_AND_CORPUS_MAP.md
  run_record_path: series/maebashi-witches/V2 Analysis/07 Audits and Manifests/MAEBASHI_MACRP_R_2026-12-A/MAEBASHI_MACRP_RUN_RECORD_2026-12-A.md
  held_artifacts:
    - series/maebashi-witches/V2 Analysis/07 Audits and Manifests/MAEBASHI_MACRP_R_2026-12-A/
    - series/maebashi-witches/V2 Analysis/04 Character and Specialist Analysis/MAEBASHI_*_TV_E01-E12_CHARACTER_MONOGRAPH.md   # the 17 provisional portraits plus new KEROPPE and EIKO paths
    - series/maebashi-witches/V2 Analysis/04 Character and Specialist Analysis/MAEBASHI_ENSEMBLE_AND_DIRECTED_RELATIONSHIPS.md
    - series/maebashi-witches/V2 Analysis/04 Character and Specialist Analysis/MAEBASHI_MAGIC_CUSTOMER_AND_INSTITUTIONAL_ETHICS_PROVISIONAL.md
    - series/maebashi-witches/V2 Analysis/04 Character and Specialist Analysis/MAEBASHI_AUDIOVISUAL_FORM_AND_MUSICAL_DRAMATURGY.md   # new
    - series/maebashi-witches/V2 Analysis/06 Synthesis/MAEBASHI_V2_FULL_SERIES_SYNTHESIS.md   # new
  governing_method: series/maebashi-witches/V2 Analysis/00 Frameworks/MAEBASHI_ANALYTICAL_METHOD_V2.md (V2, canonical)
  governing_architecture: series/maebashi-witches/V2 Analysis/00 Frameworks/MAEBASHI_SYNTHESIS_ARCHITECTURE_V2.md (V2, canonical)
  reconstruction_method: governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md (adopted; the title has no reconstruction method of its own)
  baseline_commit: b1eddff51081e3e24fd0ad840a9f17511b177050
  unintegrated_dependency: PR #854 head e3c00bec6d33552ce006a4051eccdb23839d1054 (70 title files over main)
  publication_branch: series/maebashi-witches
  pull_request: 854
  last_audited_head: e3c00bec6d33552ce006a4051eccdb23839d1054   # handoff commit; exact-head repository audit passed before this run
  last_verified_checkpoint: handoff commit e3c00bec6d33552ce006a4051eccdb23839d1054
```

## 2. Authorization and scope

| Item | Value |
|---|---|
| Owner instruction | Owner handoff to Claude Code, 2026-12-09, local file `Audiovisual Analysis tooling/audits/maebashi-witches-phase2-20261205/CLAUDE_CODE_MAEBASHI_FINAL_OUTPUTS_HANDOFF.md` (not published; the workspace is local). It assigns authorship of the 19 portraits, title-level reconstruction, three specialist studies and the full-series synthesis, and directs: "configure and execute **MACRP-R** for the Maebashi Witches Japanese TV E01–E12 subjects among those 19 whose integrated, current evidence satisfies the protocol's eligibility test. Record the disposition of each subject." It also directs: "Freeze a full eligible `main` commit for the formal run and record any unintegrated PR delta separately." Codex performs the independent acceptance audit. |
| Configure only, or execute | Execute, through submission for audit. Acceptance and promotion are outside this run's authority until Codex's audit. |
| Mode per subject, and the reason | MACRP-R for every subject. The handoff limits scope to "retrospective reconciliation with bounded verification and counterexample checks". Material capture gaps that would call for MACRP-T or MACRP-F are recorded as proposals (Section 13), not executed. |
| Target subjects | The 19 qualified people of the qualification record: Akagi Yuina (SUBJ-0001), Azu (SUBJ-0002), Kyoka (SUBJ-0003), Choko / Mitsumata Chiyoko (SUBJ-0004), Mai (SUBJ-0005), Keroppe (SUBJ-0006), Zen Eiko (SUBJ-0007), the Tokyo proprietor credited as 悟りの魔女 (SUBJ-0008), Rinko (SUBJ-0009), Yua (SUBJ-0011), Tsubaki (SUBJ-0014), Yayoi (SUBJ-0015), Choko's mother and Choko's grandmother (both within SUBJ-0016), Kyoka's mother (SUBJ-0017), Mogutan (SUBJ-0018), Yuina's mother (SUBJ-0020), Eiko's mother (SUBJ-0021), 寧音 (SUBJ-0023). Discovery rows exist for seven: `maebashi-witches:{yuina,azu,kyouka,choco,mai,keroppe,eiko}@anime`. The 22 deferrals stay deferred unless a finding materially changes their evidence. |
| States in scope | One state per subject, `<Character>@MAEBASHI-TV-E01–E12`, with developmental sub-states recorded inside each model (`valid_from`/`valid_until`). E12's dream sequence, performed song imagery, recollections and the end-credit coda are separate frames, never waking states. |
| Source and continuity boundary | Japanese TV WebRip E01–E12 as locked in `V2 Analysis/01 Source Lock and Inventory/MAEBASHI_V2_SOURCE_MANIFEST.md`. Previews E01–E11 are quarantined. Admitted comparison witnesses, as attributed in the Phase 2 correction record: the AT-X-labelled SRT (supplied archive SHA-256 `3f57a73ab1eaf15217c8151fd473b81f92701ae4becd5a6c855271bf6497d94f`, 140,740 bytes), published insert-song lyrics, and owner playback observations and screenshots. No new source is admitted. |
| Diagnostic units or selection rule | Not MACRP-T. Bounded verification windows are chosen by need: author-flagged passages, owner-listed checks, and decisive claims whose locator is disputed or thin (Section 4). |
| MACRP-F gate route | Not applicable. |
| Workstreams in scope | All twelve, proportionate to each subject's evidence (Section 5). |
| Write paths inside the project root | This run folder; the held monograph and study paths above; at acceptance only, the designated magic home `04 …/MAEBASHI_MAGIC_CUSTOMER_AND_INSTITUTIONAL_ETHICS.md`, the qualification record and the entrypoint's state prose. |
| Artifacts held by this run as mutable owner | As listed in `held_artifacts`. The six ledgers and the magic home are **not** edited by this run before acceptance; proposed changes travel as change sets in this folder (Protocol Section 9.2). |
| Run-specific acceptance criteria | (1) Every portrait meets initiation policy §5.5.1, with self-containment and fidelity recorded separately. (2) Every handoff check (E02 apologies, E03 正解, E12 ドーナツ/輪, E06 click, E08 ゲロー, E11 まざなし/まなざし, recall, 寧音, register span, E12 separations, the three flagged passages) is resolved or bounded with clock and evidence ID. (3) Models predict, abstain and name what would disconfirm them. (4) No grade, tier or registry write. |
| Stop conditions | A finding that the source edition differs from the lock; a contradiction with an owner determination in the correction record that this run cannot resolve; exhausted execution budget (record state and stop). |

**Scope changes:** none.

## 3. Baseline and eligibility

**Baseline:** `baseline_commit` `b1eddff51081e3e24fd0ad840a9f17511b177050` on `main`, frozen 2026-12-09. Drift check at execution start: `origin/main` was still `b1eddff5` when participants were dispatched and when this record was written.

**Unintegrated delta, recorded separately.** PR #854 (`series/maebashi-witches`, head `e3c00bec6d33552ce006a4051eccdb23839d1054`, open, mergeable, exact-head audit passed) adds or modifies 70 title files over the baseline: the Phase 2 correction record, the Phase 2 assurance audit folder, the publication handoff, the character monograph qualification record, 17 provisional portraits, the provisional ensemble and magic arguments, and corrected ledgers, readings and reconciliations. Participants were told which material is baseline and which is delta, and that the delta governs where it corrects the baseline (packet `PACKET_00_COMMON`, Section 6).

**Baseline artifacts at `baseline_commit`:**

| Subject | Artifact | Path | Role and authority state |
|---|---|---|---|
| All | Character state ledger | `V2 Analysis/03 Longitudinal Ledgers/MAEBASHI_CHARACTER_STATE_LEDGER.md` | canonical ledger; populated through REC-01 |
| All | Behavior and decision ledger | `…/MAEBASHI_CHARACTER_BEHAVIOR_AND_DECISION_LEDGER.md` | canonical ledger |
| All | Japanese voice and register ledger | `…/MAEBASHI_JAPANESE_VOICE_AND_REGISTER_LEDGER.md` | canonical ledger |
| All | Directed relationship matrix | `…/MAEBASHI_DIRECTED_RELATIONSHIP_MATRIX.md` | canonical ledger |
| All | Musical dramaturgy ledger | `…/MAEBASHI_MUSICAL_DRAMATURGY_LEDGER.md` | canonical ledger |
| All | Locator and claim-revision ledger | `…/MAEBASHI_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER.md` | canonical ledger; consulted by ID, not wholesale |
| Customers, Keroppe, proprietor | Magic, customer and institutional ethics home | `V2 Analysis/04 …/MAEBASHI_MAGIC_CUSTOMER_AND_INSTITUTIONAL_ETHICS.md` | canonical evidence home; converged argument not started |
| All | Independent episode readings E01–E12 | `V2 Analysis/02 Sequential Episode Readings/Independent AV/` | frozen `draft_noncurrent`, original hashes preserved |
| All | Per-episode V1 reconciliations | `V2 Analysis/07 …/Reconciliation/` | accepted records |
| — | Monographs, models | none on `main` | No monograph or reconstruction model exists at the baseline. The 17 provisional portraits are delta artifacts (`draft_noncurrent`, `mutable_in_place: true`). |

Main ledger rows per subject (state / behavior), counted at the baseline: Yuina 13/15; Azu 13/12; Kyoka 13/13; Choko 13/13; Mai 13/11; Keroppe 13/8; Eiko 8/5; Tokyo proprietor 3/0; Rinko 3/2; Yua 3/2; Tsubaki 4/0; Yayoi 3/0; Choko's mother and grandmother (SUBJ-0016) 1/0; Kyoka's mother 3/1; Mogutan 3/0; Yuina's mother 2/2; Eiko's mother 3/1; 寧音 2/0. Counts measure ledger coverage, not evidence: guest and family evidence lives mostly in readings, reconciliations, the magic home and the qualification record.

**Eligibility outcome: `ELIGIBLE_WITH_LIMITS`** (Protocol Section 2.2).
- Source admitted and locked, with an inspectable local route (picture, Japanese audio track, Japanese cue TSV, AT-X witness).
- Populated ledgers and readings exist on `main`; the subjects' qualification and the corrections that govern current claims exist only in the delta. Eligibility is assessed on the integrated evidence the handoff names ("integrated, current evidence") and is conditional on PR #854's integration.
- No prior model or validation history exists, so there is no exposed-test history to account for; all tests in this run are new.
- Limits: no qualified audio-content lane in this run (hosted auditory models remain unqualified; owner playback is used only as attributed testimony); participants are separate contexts of one model family, so latent familiarity cannot be excluded; three subjects (Tsubaki, 寧音, Choko's grandmother) have evidence concentrated in one or two scenes.

**Per-subject disposition (configuration; confirmed or revised at reconciliation with the reason recorded):**

| Subject | Eligibility | Planned output | Reason |
|---|---|---|---|
| Yuina, Azu, Kyoka, Choko, Mai | ELIGIBLE | Monograph + full model | Twelve-episode evidence across all layers, decisive scenes for each, ledger coverage 11–15 rows per table |
| Keroppe | ELIGIBLE | First monograph + full model | Present in every episode; rule assertions, register span, E12 frame determination; non-human speaker needs separate treatment of asserted rules |
| Zen Eiko | ELIGIBLE_WITH_LIMITS | First monograph + full model with limits | E01, E09–E12 concentrated; private motive partly open; E12 dream/waking separation decisive |
| Tokyo proprietor (悟りの魔女) | ELIGIBLE_WITH_LIMITS | Monograph + bounded model | E11–E12 only; institutional role; credited name not a personal name |
| Rinko, Yua | ELIGIBLE_WITH_LIMITS | Monograph + bounded model | Two-episode customer arcs with return visits |
| Mogutan, Kyoka's mother, Yuina's mother, Eiko's mother, Choko's mother, Yayoi | ELIGIBLE_WITH_LIMITS | Monograph + bounded model | Family or companion roles in a few scenes; conduct varies by interlocutor in at least two scenes each |
| Tsubaki, 寧音, Choko's grandmother | ELIGIBLE_WITH_LIMITS | Monograph + one conditional prediction or a documented evidence limit | Evidence concentrated in one or two scenes; the handoff allows a single conditional prediction |

**Baseline assessment.** Maturity: Phase 1 readings and reconciled ledgers; Phase 2 corrected attribution and counts. Source: locked, locally available. Qualification: 41 decisions, 19 qualified (delta). Validation history: none for character models. Chronology: twelve episodes, linear except recollections and the E12 dream; the E01–E11 previews are excluded. Execution capability: see Section 4.

**Current-state consistency findings:**
- CS-01. The entrypoint's front matter carries `project_initialization` and `sequential_execution` for the completed source run. This run records its own state under `macrp_run` and does not touch those fields.
- CS-02. The entrypoint says "17 provisional manuscripts, 2 awaiting drafts, 0 accepted" while the 17 are not on `main`. This is correct for the branch and is bounded by the integration dependency.
- CS-03. Three provisional passages were flagged by their author as unchecked. Principal inspection (Section 7) finds two wrong and one misleading as worded; the baseline readings and location ledger were already correct on the E06 staging.

**Limitation diagnosis:**

| Deficiency | Subject and workstream | Evidence | Principal limitation (Protocol Section 2.4) | Work it calls for |
|---|---|---|---|---|
| No model exists; portraits describe rather than predict | All; 1, 2, 8, 9, 10 | Provisional portraits narrate scenes with few conditions or abstentions | Integration | Models with decision rules, triggers, competing priorities and abstention |
| Provisional portraits omit §5.5.1 responsibilities (ordinary life, voice by interlocutor, limiting example) | All; 4–7 | e.g. Yuina's portrait gives no register matrix and no limiting counterexample | Coverage | Specialist findings by workstream; rewritten portraits |
| Three passages misattribute action or staging | Azu, Kyoka, Yuina, Choko; 4, 8 | Section 7, PC-1 to PC-3 | Fidelity | Source verification; corrected wording |
| Disputed lexical and speaker points govern readings | Kyoka, Mai, Azu, Eiko; 6 | Correction record: E02 apologies, E11 まざなし/まなざし, E03 正解, E12 ドーナツ/輪 | Evidence (attribution) | Attributed-witness reconciliation; no audio claim beyond attributed hearings |
| Dream, song image and waking events are merged in places | Yuina, Eiko, Keroppe; 3, 11 | E12 dream vs waking; performed imagery | Frame discipline | Frame tags on every E12 observation |
| Guest and family evidence is thin and scene-bound | 12 bounded subjects; all | Ledger counts above | Evidence quantity | Proportionate portraits; conditional predictions; documented limits |

## 4. Source inventory and inspection lanes

| Source or tranche | Admitted? | Requirement | Inspection state | Lane | Route and limits |
|---|---|---|---|---|---|
| WebRip E01–E12 picture | yes | REQUIRED | PARTIAL (bounded windows) | STILL_IMAGE | Local MKVs listed in the source manifest; frames extracted with ffmpeg at 960 px into the local working plane; not published |
| Japanese cue TSVs E01–E12 | yes (derivative) | REQUIRED | COMPLETE_FOR_DECLARED_SCOPE | TEXT | `_mw_working/media/E##/E##_ja_cues.tsv`; WebRip clock |
| AT-X SRT witness | yes (comparison witness) | OPTIONAL | COMPLETE_FOR_DECLARED_SCOPE | TEXT | Supplied archive (hash above), joined to the WebRip cues with the two registered cluster offsets per episode; matched cues per episode 295–383; speaker labels cited as `AT-X #n` |
| Japanese audio | yes | OPTIONAL for this run | UNAVAILABLE as a lane | — | No qualified audio-content lane. Owner playback and the Phase 2 uncued listening are used only as attributed testimony |
| Published lyrics | yes (comparison witness) | OPTIONAL | As recorded in the correction record | TEXT | Not reproduced |
| Previews E01–E11 | quarantined | OUT_OF_SCOPE | NOT_APPLICABLE | — | — |

**Uncited-source search.** Each specialist must report at least one fifth of its observations from source windows not cited by the baseline for that subject (packet `PACKET_10_SPECIALIST`).

```yaml
execution_profile:
  product_surface: Claude Code desktop app (Code tab), Windows 11
  tool_runtime_location: local Windows host
  observation_date: 2026-12-09
  capability_scope: principal and all participants run as claude-opus-5-5 contexts; participants are background subagents with no shared conversation history
  source_transport: local filesystem (no upload of source media)
  filesystem_read: VERIFIED
  filesystem_write: VERIFIED
  image_inspection: VERIFIED
  audio_content_inspection: UNAVAILABLE
  continuous_av_inspection: UNAVAILABLE
  git_write: VERIFIED   # principal only; participants never write to Git
  inspection_method: ffmpeg still extraction at chosen clocks (NVDEC GPU decoding from Stage 2 onward, byte-identical to CPU decoding) plus Japanese cue text and AT-X witness text
  inspection_lanes: [TEXT, STILL_IMAGE]
  independent_contexts: VERIFIED
```

## 5. Configuration, roster and workstream ownership

**Configuration:** Standard. Seven specialists split by subject cluster (each owning workstreams 1–11 for its subjects), a probe designer, two reviewers per subject group, respondents and judges. A Dense split by workstream was rejected: for this cast the same scenes carry most workstreams, and a subject split keeps each specialist's source reading coherent. Reduced independence is recorded: one model family throughout.

**Planned roster:**

| Role | Context type and runtime | Split | Independence notes |
|---|---|---|---|
| Principal | Claude Code session (claude-opus-5-5) | Configuration, reconciliation, drafting, publication | Reads no sealed probe before drafts freeze; performed the three flagged-passage checks before reading any finding |
| Specialist S1–S7 | Fresh background subagents (claude-opus-5-5) | S1 Yuina + Yuina's mother; S2 Azu + Rinko; S3 Kyoka + Kyoka's mother + Mogutan; S4 Choko + mother + grandmother + Yayoi + Tsubaki; S5 Mai + Yua; S6 Keroppe + Tokyo proprietor; S7 Eiko + Eiko's mother + 寧音 | Saw baseline and delta analysis (assess-not-adopt); never see probes or other specialists' findings |
| Reviewer A (fidelity) | Fresh subagents, separate from specialists and drafters | By subject group | Checks drafts against source and frozen findings |
| Reviewer B (adversarial, workstream 12) | Fresh subagents, separate from Reviewer A | By subject group | Seeks counterexamples and rival mechanisms |
| Self-containment reader | Fresh subagents that see only one portrait | Per portrait | Answers person-level questions from the document alone |
| Probe designer | Fresh subagent | All 19 | Never a reviser; seals before drafting begins |
| Probe respondents | Fresh subagents, one condition each | Per subject and condition | See only the artifact for their condition |
| Probe judges | Fresh subagents | Per subject group | Blind to condition labels; source-checked rubric |

| Workstream | Owner role | Applicable? |
|---|---|---|
| 1 Psychology | Specialists | Yes |
| 2 Cognition | Specialists | Yes |
| 3 Interiority | Specialists | Yes, limited: the series gives little voice-over; interiority is inferred from conduct, song frames and disclosures, with frame tags |
| 4 Behavioral microanalysis | Specialists | Yes (still-image lane; no continuous AV) |
| 5 Ordinary life | Specialists | Yes |
| 6 Linguistic behavior | Specialists | Yes, Japanese text and attributed hearings |
| 7 Humor and play | Specialists | Yes |
| 8 Relationship conditioning | Specialists | Yes |
| 9 Ethics and conflict | Specialists | Yes |
| 10 Competence and agency | Specialists | Yes |
| 11 Longitudinal development | Specialists | Yes for the seven full subjects; bounded for the rest |
| 12 Adversarial evidence | Reviewer B, with every specialist reporting adverse evidence | Yes |

## 6. Assignment packets and participation receipts

**Assignment packets** (kept in the local working plane `Audiovisual Analysis tooling/audits/maebashi-witches-phase2-20261205/claude-final-20261209/packets/`; source media and full subtitles never enter Git):

| Packet | SHA-256 | Contents | Withheld |
|---|---|---|---|
| `PACKET_00_COMMON.md` | `f23cb8f93b08ab698088ef3ca00942344b7c01ad096b4d96c98c8aaa5a105f49` | Source and frame boundary; baseline vs delta materials; local source routes; no audio lane; clock, quotation, status, evidence-class and preference conventions; mechanism form; independence order; receipt | Sealed probes; other participants' outputs |
| `PACKET_10_SPECIALIST.md` | `1bf04057b65e855408d5c77d543b0c7b018fd6ef094b8eec2478b422ad80a79a` | Workstreams 1–11; uncited-source quota; finding-record format; baseline assessment table | As above |
| `PACKET_20_PROBE_DESIGNER.md` | `63404a3e0586c0b5d62ea273a22e2fc08a8178a48562b46e00d032ae2b5b89a4` | Battery A–G per subject class, untargeted quota, sealing and digest | Drafts |
| `PACKET_30_STUDY_AUTHOR.md` | `e0bc00eb152cd5f56bce04856e680e702e77ae883da13cf0affe513e276d8204` | Drafting brief for two specialist studies (not a MACRP role) | Findings, drafts, probes |
| `DISPATCH_LOG.md` | `db709a1b0527b7c86cc1720c4c7c584d07c859e11241e49f1a6a73560f8e34e3` | Per-participant assigned checks and output paths | — |

Working-plane tools used by the principal: `scripts/align_atx.py` (`3a543c3f07379ce879ee149a2cd3b5a02b98d77bc8a14420dc64eff9067d6e73`), `scripts/grab_frames.py` (first version `9642222861ef79fa590815d7b98cf58c36a113e369f0b0d6847ae38b9b85619d`, CPU decoding; current version `22d3c8ca2f4f340afb27a50497e7fe03f98a2ff05be84af21b81697c69594a79`, NVIDIA GPU decoding with a CPU fallback, switched during Stage 2 at the owner's request; the principal verified byte-identical JPEG output against CPU decoding on E07 15:00–15:18 and E09 18:01.92–18:12), `scripts/sheet.py` (`dad96dcc7b34865145cd17ddc0637e694eed25f03a305f18c505822a638f6e83`).

**Dispatch (2026-12-09):** PD (probe designer), S1–S7 (specialists), and two study-drafting contexts (ST-AV for the audiovisual-form and musical-dramaturgy study; ST-ME for the magic, customer and ethics argument). The study-drafting contexts are not MACRP roles and are excluded from reviewing or judging.

**Participation receipts:** recorded at tranche 2 from each participant's own receipt section.

**Exposure incidents:** none so far.

## 7. Observations, occurrences and frozen findings

**Principal checks before any finding was read** (STILL_IMAGE + TEXT, principal; frames in the local working plane):

| Check | Interval (WebRip) | Result | Consequence for the provisional text |
|---|---|---|---|
| PC-1 E09, who challenges whom over Azu | 15:22–18:12; cues 356–440; AT-X #250–#300 | 15:23.65–15:31.79 (cues 362–365, AT-X labelled マイ): Mai challenges Yuina for pressing her own idea of fun while Azu has been forcing herself; Azu is absent. 16:04–16:08 (cues 377–378): Azu declines Keroppe's offer. 18:03.74–18:12 (cues 418–421, AT-X labelled ユイナ): Yuina waives Azu's explanation | Azu portrait's "She later stops Yuina pressing her" is wrong; corrected in revision |
| PC-2 E07, Yuina's appearance at the Mitsumata dinner | 15:08–15:54; cues 320–341 | The picture keeps Yuina's own appearance; the family addresses and treats her as Choko; Keroppe tells the watching Choko that Yuina is Choko now and they cannot see her (cues 334–335) | Portraits may say the family takes Yuina for Choko; not that she appears as Choko on screen |
| PC-3 E06, staging of Kyoka's disclosure | 09:48–11:40; cues 520–559 | Kyoka speaks to Yuina in the dusk shopping arcade (LOC-E06_0005); bedroom images at 10:52–11:16 are cutaway illustration without Yuina | Kyoka portrait's "In bed with Yuina…" is wrong; corrected in revision. Baseline reading and location ledger were already correct |

Specialist finding records and the occurrence register: tranche 2.

## 8. Reconciliation register

Tranche 3.

## 9. Planned and delivered outputs

| Output | Subject | Canonical home or successor path | Draft path | New, revised or successor | Authority at acceptance | Acceptance reviews |
|---|---|---|---|---|---|---|
| 17 portraits | 17 subjects | `V2 Analysis/04 …/MAEBASHI_<ID>_TV_E01-E12_CHARACTER_MONOGRAPH.md` (existing) | Same path (already `draft_noncurrent`, `mutable_in_place`) | Revised | Current portrait, after Codex audit | Self-containment; fidelity; name-and-reference |
| 2 portraits | Keroppe, Eiko | `…/MAEBASHI_KEROPPE_TV_E01-E12_CHARACTER_MONOGRAPH.md`, `…/MAEBASHI_EIKO_TV_E01-E12_CHARACTER_MONOGRAPH.md` | Same path, `draft_noncurrent` | New | As above | As above |
| 19 reconstruction models | 19 subjects | Proposed `V2 Analysis/05 Reconstruction Models/` (needs an architecture amendment at acceptance; the architecture names no model home) | This run folder `models/` | New | Title-level model, no grade | Fidelity; adversarial; probe results |
| Ensemble and directed relationships | Ensemble | `04 …/MAEBASHI_ENSEMBLE_AND_DIRECTED_RELATIONSHIPS.md` | Same path | Revised | Specialist synthesis | Fidelity |
| Audiovisual form and musical dramaturgy | — | `04 …/MAEBASHI_AUDIOVISUAL_FORM_AND_MUSICAL_DRAMATURGY.md` | Same path, `draft_noncurrent` | New | Specialist synthesis | Fidelity |
| Magic, customers and institutional ethics | — | Argument incorporated into `04 …/MAEBASHI_MAGIC_CUSTOMER_AND_INSTITUTIONAL_ETHICS.md` at acceptance, preserving evidence IDs | `04 …/MAEBASHI_MAGIC_CUSTOMER_AND_INSTITUTIONAL_ETHICS_PROVISIONAL.md` | Revised | Converged argument in the designated home | Fidelity |
| Full-series synthesis | — | `06 Synthesis/MAEBASHI_V2_FULL_SERIES_SYNTHESIS.md` | Same path, `draft_noncurrent` | New | Series synthesis | Fidelity; skeptical-reader |
| Ledger change sets | — | The six ledgers | This run folder `ledger-changes/` | Proposed | Applied at acceptance | Fidelity |

## 10. Test strategy and results

**Strategy.** Per full subject: A (counterfactual decision, 7 full + 2 bounded subjects), B (ensemble discrimination across the five apprentices), C (two shared scenarios answered by six subjects), D (one longitudinal-state probe), E (two voice/register probes per full subject, one per bounded subject where speech evidence allows), F (eight known-outcome or masked probes per full subject; five for Rinko, Yua, Choko's mother and Eiko's mother), G (two abstention probes each), and at least six untargeted probes. Control arms: monograph-only, provisional-baseline (the 9 December portrait), revised model, and a no-artifact control for a sample. Outcome exposure is recorded per probe; because the run is retrospective and participants are one model family, most probes are `SOURCE_KNOWN_RETROSPECTIVE` with latent knowledge `CANNOT_BE_EXCLUDED`.

**Probe set:** designer PD; custodian: the principal holds the sealed file in the local working plane unopened; sealed digest recorded at tranche 2 before revision; full set committed after the revised artifacts are frozen.

## 11. Baseline comparison

Tranche 4.

## 12. Acceptance

Not this run's authority. Submitted for Codex's independent acceptance audit.

## 13. Completion, remaining gaps and leads

Pending.

## 14. Checkpoints and resumption

| Stage | Stage state | Commit | Audit (head and result) | Verified by | Next authorized action |
|---|---|---|---|---|---|
| 1 Configuration and baseline | IN_PROGRESS | this tranche | pending | — | Freeze and publish findings |
| 2 Independent findings frozen | PLANNED | | | | |
| 3 Drafts | PLANNED | | | | |
| 4 Submission for acceptance audit | PLANNED | | | | |

To resume: read Section 1, the dispatch log and the local working plane's `findings/` folder; do not open `sealed-probes/` before Stage 3 drafts are frozen.
