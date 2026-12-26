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
updated: '2026-12-13'
---

# Maebashi Witches MACRP run MAEBASHI-MACRP-R-2026-12-A

This is operational provenance for one Multi-Agent Character Reconstruction Pass. It is never character evidence. The title's canonical entrypoint remains `series/maebashi-witches/MAEBASHI_CURRENT_STATE_AND_CORPUS_MAP.md`; this record is not a second entrypoint.

## 1. Start here

**Completed at the Japanese television E12 boundary on 13 December 2026.** The integrated Phase 2 work and original 17 manuscripts from PR #854 are present on main (merge 34bb2a7b165a6172534ac2679f0a67ce4244951c). The execution drift check against 7338fe241a2b875c5157479fd78fb47420c59ad3 found only the current map and this run’s record and findings added to the handoff within this title. The original baseline and the delta below remain historical facts.

The owner reassigned completion from Claude Code to Codex. All 19 pairs are accepted. The [acceptance guide](../MAEBASHI_V2_CLAUDE_FINAL_OUTPUTS_SUBMISSION.md) identifies the actual authorship, separate reviews, limits, specialist decisions and final file digests. The [source rulings](REVIEW_DECISIONS.md), [receipts](RECEIPTS.md) and [pre-reveal hashes](FREEZE.md) preserve the earlier checkpoints.

No further action is queued in this run. The [title map](../../../MAEBASHI_CURRENT_STATE_AND_CORPUS_MAP.md) links the current work. The [comparison](tests/COMPARISON.md) applies to the specified frozen versions and records separate targeted rechecks.

```yaml
macrp_run:
  run_id: MAEBASHI-MACRP-R-2026-12-A
  modes:
    all_in_scope_subjects: MACRP-R   # retrospective reconciliation with bounded verification; no MACRP-T or MACRP-F
  pass_state: completed
  accepted_subjects: [YUINA, AZU, KYOKA, CHOKO, MAI, KEROPPE, EIKO, TOKYO_WITCH, RINKO, YUA, TSUBAKI, YAYOI, MOGUTAN, SUBJ_0023, YUINA_MOTHER, KYOKA_MOTHER, CHOKO_MOTHER, CHOKO_GRANDMOTHER, EIKO_MOTHER]
  next_stage: NONE
  project_root: series/maebashi-witches
  canonical_entrypoint: series/maebashi-witches/MAEBASHI_CURRENT_STATE_AND_CORPUS_MAP.md
  run_record_path: series/maebashi-witches/V2 Analysis/07 Audits and Manifests/MAEBASHI_MACRP_R_2026-12-A/MAEBASHI_MACRP_RUN_RECORD_2026-12-A.md
  held_artifacts: []
  governing_method: series/maebashi-witches/V2 Analysis/00 Frameworks/MAEBASHI_ANALYTICAL_METHOD_V2.md (V2, canonical)
  governing_architecture: series/maebashi-witches/V2 Analysis/00 Frameworks/MAEBASHI_SYNTHESIS_ARCHITECTURE_V2.md (V2, canonical)
  reconstruction_method: governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md (adopted; the title has no reconstruction method of its own)
  baseline_commit: b1eddff51081e3e24fd0ad840a9f17511b177050
  unintegrated_dependency: none
  publication_branch: series/maebashi-witches
  pull_request: https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/925
  last_audited_head: b21bc71cedad45c9218bcbbec5a4873229cf8a3a   # last predecessor at the time of writing
  last_verified_checkpoint: tranche 3 at b21bc71cedad45c9218bcbbec5a4873229cf8a3a
```

## 2. Authorization and scope

Sections 2–7 record the original assignment and checkpoints. The owner’s reassignment and the completion record in §§1 and 8–14 govern final responsibility and current status.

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

**Participation receipts** (from each participant's own receipt section; facts as reported, model identity as stated by each context's system prompt, not independently observed):

| Participant | Context separation | Material actually inspected | Saw baseline, draft or probe material? | Auto-loaded instructions | Latent knowledge | Frozen findings (path, SHA-256 of the frozen local record) | Observed model |
|---|---|---|---|---|---|---|---|
| S1 | Fresh subagent; compacted once (own notes) | All twelve caption joins; 527 frames in bounded windows | Baseline and the two provisional portraits after the source pass; no probes | Root routing `AGENTS.md` | Title, premise and cast names; no recalled detail used | `findings/S1_FINDINGS.md`, `5d061780…29800` | claude-opus-5-5 |
| S2 | Fresh subagent; compacted once | Eight full caption joins, four grepped; about 70 frame intervals | Correction record and drafts after source; ledgers grepped; no probes | Routing notes | Title and cast names | `findings/S2_FINDINGS.md`, `02810e02…f0b5b` | claude-opus-5-5 |
| S3 | Fresh subagent; compacted once | Caption joins; bounded frame windows; follow-ups after baseline listed in its receipt | Baseline after decisive passages; no probes | Routing notes | Title and principal names | `findings/S3_FINDINGS.md`, `ab6d224a…161d6c` | claude-opus-5-5 |
| S4 | Fresh subagent; compacted once | Caption joins; bounded frame windows | Baseline after source; no probes | Routing notes | Premise only | `findings/S4_FINDINGS.md`, `29096e20…109c6d` | claude-opus-5-5 |
| S5 | Fresh subagent; compacted once | Caption joins; fine frame windows (E02 coda, E05 song) | Baseline after source; no probes | Routing notes | Title and premise; no Mai or Yua events | `findings/S5_FINDINGS.md`, `40bc787a…6c920` | claude-opus-5-5 |
| S6 | Fresh subagent; compacted once | Caption joins; bounded frame windows incl. E12 coda | Baseline after source; no probes | Routing notes | Title and premise | `findings/S6_FINDINGS.md`, `7645282b…607d6` | claude-opus-5-5 |
| S7 | Fresh subagent; compacted once | Caption joins; bounded frame windows incl. E11 03:19–06:14, E12 09:07–09:31 | Baseline after source; no probes | Routing notes | Title and cast names | `findings/S7_FINDINGS.md`, `d2e99036…6296d` | claude-opus-5-5 |
| PD | Fresh subagent; compacted once | All twelve caption joins in full before any baseline; seeded cue draws; bounded frames | Correction record, qualification record and provisional portraits after the source read, used only to find tempting misreadings; never read findings | Routing notes | Premise only | Sealed probe file (Section 10) | claude-opus-5-5 |

Published copies under `findings/` differ from the frozen local records only by replacing absolute local paths with neutral route labels (working-plane script `sanitize_findings.py`, SHA-256 `5ab0e7ea10ab63cc4696028134eec49be346ce96164d3f5006d4c27ac0af343a`). Published SHA-256: S1 `48a321721b8c12ec547493d01a0cae149fba59392caa629b2d4a51ae9b9c046e`; S2 `b5efe850ecbb3b2fb2abdd030d09b180ab856f93f187da7353072b81d466851c`; S3 `81c05a49157f1b3180a6642aa725e61c14f1682044418277c968199f108e2d14`; S4 `1fb90cd405584f9c6f2ee5e47acae1d5e6cec84a9db9b617be512c1b0340270f`; S5 `111d2ed67894200aa0a9c180ffa8f6b40581ce495aaf372dc8e1a4b0c51d9386`; S6 `4c983bc59bc80dcdd474b4ecde365918f408a82178222b0e9c21a7103a544ebf`; S7 `794c0d083e60f0b588187dc1c4f97228300d9f36e43bbdf3d105b9635d43564f`.

Study-drafting contexts (not MACRP roles): ST-ME returned `drafts/studies/MAEBASHI_MAGIC_CUSTOMER_AND_INSTITUTIONAL_ETHICS_PROVISIONAL.md` (`5dd3df6e…7cf4d`); ST-AV returned `drafts/studies/MAEBASHI_AUDIOVISUAL_FORM_AND_MUSICAL_DRAMATURGY.md` (`a3d62642…7aa4`). Both stay in the working plane until the principal's revision (tranche 3). ST-AV reported one permitted grep of the 583 KB independent state file that returned wider rows than needed.

**Exposure incidents:** none. Every participant's context was compacted once by the runtime; each reports that only its own earlier work was summarised. Participants report that a shared scratch contact-sheet script changed on disk during the run (the principal's switch of the frame extractor to GPU decoding; outputs verified byte-identical); S1 used its own copy.

## 7. Observations, occurrences and frozen findings

**Principal checks before any finding was read** (STILL_IMAGE + TEXT, principal; frames in the local working plane):

| Check | Interval (WebRip) | Result | Consequence for the provisional text |
|---|---|---|---|
| PC-1 E09, who challenges whom over Azu | 15:22–18:12; cues 356–440; AT-X #250–#300 | 15:23.65–15:31.79 (cues 362–365, AT-X labelled マイ): Mai challenges Yuina for pressing her own idea of fun while Azu has been forcing herself; Azu is absent. 16:04–16:08 (cues 377–378): Azu declines Keroppe's offer. 18:03.74–18:12 (cues 418–421, AT-X labelled ユイナ): Yuina waives Azu's explanation | Azu portrait's "She later stops Yuina pressing her" is wrong; corrected in revision |
| PC-2 E07, Yuina's appearance at the Mitsumata dinner | 15:08–15:54; cues 320–341 | The picture keeps Yuina's own appearance; the family addresses and treats her as Choko; Keroppe tells the watching Choko that Yuina is Choko now and they cannot see her (cues 334–335) | Portraits may say the family takes Yuina for Choko; not that she appears as Choko on screen |
| PC-3 E06, staging of Kyoka's disclosure | 09:48–11:40; cues 520–559 | Kyoka speaks to Yuina in the dusk shopping arcade (LOC-E06_0005); bedroom images at 10:52–11:16 are cutaway illustration without Yuina | Kyoka portrait's "In bed with Yuina…" is wrong; corrected in revision. Baseline reading and location ledger were already correct |

**Frozen findings** (published copies; record counts as reported by each specialist):

| Record | Subjects (rows; rows wholly uncited by the baseline) |
|---|---|
| [S1](findings/S1_FINDINGS.md) | Yuina 53 (12); Yuina's mother 14 (4) |
| [S2](findings/S2_FINDINGS.md) | Azu 57 (14); Rinko 20 (6) |
| [S3](findings/S3_FINDINGS.md) | Kyoka 58 (12); Kyoka's mother 16 (4); Mogutan 18 (5) |
| [S4](findings/S4_FINDINGS.md) | Choko 53 (14); Choko's mother 16 (5); Choko's grandmother 15 (4); Yayoi 19 (4); Tsubaki 15 (3) |
| [S5](findings/S5_FINDINGS.md) | Mai 60 (14); Yua 22 (6) |
| [S6](findings/S6_FINDINGS.md) | Keroppe 47 (13); Tokyo proprietor 20 (5) |
| [S7](findings/S7_FINDINGS.md) | Eiko 52 (16, whole or part); Eiko's mother 16 (5); 寧音 13 (3) |

Every specialist met the uncited-source quota (at least one fifth). Independent convergence on the three author-flagged passages: S2 confirms PC-1, S1 and S4 confirm PC-2 (S1 adds the 14:08 mirror), S3 confirms PC-3.

**Occurrence register.** Built mechanically (working-plane script `occurrences.py`, SHA-256 `d15f1c43510e90117a9a27e92ce08089d89f2a4e7e520e6e5e34c30c649d4d88`) from 564 located observation rows: each row is normalised to an episode and a set of WebRip cues (clock-only locators mapped to the nearest cue within 4 s); rows sharing a cue form one occurrence, named by its lowest cue. 346 occurrences; the 52 met by more than one specialist are listed below. Baseline citations are mapped in each finding row's "Baseline cites it?" column.

| Canonical occurrence ID | Episode | Cue span | Specialists | Specialist-local row IDs |
|---|---|---|---|---|
| OCC-E01-c035 | E01 | c35–c71 | S1, S6 | S1-SUBJ-0001-003, S1-SUBJ-0001-004, S6-KER-001, S6-KER-002, S6-KER-003, S6-KER-047 |
| OCC-E01-c151 | E01 | c143–c154 | S1, S6 | S1-SUBJ-0001-005, S6-KER-004 |
| OCC-E01-c293 | E01 | c283–c315 | S2, S6, S7 | S2-AZU-002, S6-KER-006, S7-EIKO-008, S7-EIKO-009 |
| OCC-E01-c353 | E01 | c347–c357 | S2, S5 | S2-AZU-003, S5-MAI-003 |
| OCC-E02-c138 | E02 | c127–c143 | S3, S6 | S3-KYOKA-002, S6-KER-011 |
| OCC-E02-c191 | E02 | c184–c229 | S2, S4, S6 | S2-AZU-007, S4-CHOKO-003, S4-CHOKO-006, S6-KER-012 |
| OCC-E02-c373 | E02 | c373–c402 | S2, S5, S6 | S2-AZU-010, S5-MAI-006, S5-MAI-007, S6-KER-014 |
| OCC-E02-c454 | E02 | c449–c461 | S2, S5, S6 | S2-RIN-003, S5-MAI-008, S6-KER-015 |
| OCC-E02-c536 | E02 | c512–c537 | S2, S5 | S2-AZU-012, S2-AZU-013, S2-RIN-005, S5-MAI-012 |
| OCC-E03-c007 | E03 | c1–c20 | S2, S6 | S2-AZU-014, S6-KER-016 |
| OCC-E03-c181 | E03 | c178–c205 | S1, S2, S5 | S1-SUBJ-0001-012, S2-AZU-017, S5-MAI-013, S5-MAI-014 |
| OCC-E03-c404 | E03 | c381–c416 | S3, S4, S6 | S3-KYOKA-008, S4-CHOKO-007, S6-KER-017 |
| OCC-E04-c191 | E04 | c191–c248 | S5, S6 | S5-MAI-019, S6-KER-019 |
| OCC-E04-c319 | E04 | c319–c321 | S4, S6 | S4-CHOKO-008, S6-KER-020 |
| OCC-E05-c185 | E05 | c185–c213 | S3, S6 | S3-KYOKA-013, S6-KER-021, S6-KER-022 |
| OCC-E05-c321 | E05 | c314–c326 | S3, S5 | S3-KYOKA-014, S5-MAI-033 |
| OCC-E06-c794 | E06 | c790–c794 | S3, S4 | S3-KYOKA-027, S4-CHOKO-016, S4-TSUBAKI-001, S4-TSUBAKI-002 |
| OCC-E07-c117 | E07 | c88–c132 | S3, S4 | S3-KYOKA-029, S4-CHOKO-020 |
| OCC-E07-c090 | E07 | c90–c103 | S3, S4, S5 | S3-KYOKA-028, S4-CHOKO-019, S5-MAI-046 |
| OCC-E07-c145 | E07 | c144–c177 | S3, S6 | S3-KYOKA-030, S6-KER-025, S6-KER-047 |
| OCC-E07-c290 | E07 | c283–c318 | S1, S4, S6 | S1-SUBJ-0001-018, S1-SUBJ-0001-019, S4-CHOKO-023, S4-GRANDMOTHER-001, S4-GRANDMOTHER-002, S4-GRANDMOTHER-003, S4-GRANDMOTHER-004, S4-GRANDMOTHER-005, S4-MOTHER-003, S6-KER-026 |
| OCC-E07-c319 | E07 | c319–c320 | S1, S4 | S1-SUBJ-0001-020, S4-YAYOI-001 |
| OCC-E07-c332 | E07 | c329–c340 | S1, S4 | S1-SUBJ-0001-021, S4-CHOKO-024, S4-GRANDMOTHER-008, S4-YAYOI-004, S4-YAYOI-005, S4-YAYOI-006, S4-YAYOI-007 |
| OCC-E07-c368 | E07 | c364–c371 | S1, S4, S6 | S1-SUBJ-0001-022, S4-CHOKO-027, S4-GRANDMOTHER-009, S4-YAYOI-008, S4-YAYOI-011, S6-KER-029 |
| OCC-E07-c417 | E07 | c417–c425 | S1, S3, S6 | S1-SUBJ-0001-024, S3-KYOKA-033, S3-MOGUTAN-007, S6-KER-027 |
| OCC-E08-c111 | E08 | c100–c153 | S1, S3 | S1-SUBJ-0001-026, S3-KYOKA-038 |
| OCC-E08-c137 | E08 | c118–c138 | S3, S4 | S3-KYOKA-037, S4-CHOKO-031, S4-GRANDMOTHER-010, S4-GRANDMOTHER-011, S4-GRANDMOTHER-012, S4-MOTHER-008, S4-MOTHER-009 |
| OCC-E08-c156 | E08 | c156–c184 | S2, S3, S5 | S2-AZU-033, S3-MOGUTAN-013, S3-MOGUTAN-014, S5-MAI-048 |
| OCC-E08-c328 | E08 | c309–c355 | S1, S3, S4, S5 | S1-SUBJ-0001-028, S1-SUBJ-0001-029, S1-SUBJ-0001-053, S3-KYOKA-041, S4-CHOKO-035, S4-YAYOI-012, S5-MAI-049 |
| OCC-E08-c461 | E08 | c454–c465 | S1, S3 | S1-SUBJ-0001-030, S3-KYOKA-044 |
| OCC-E09-c178 | E09 | c137–c198 | S1, S7 | S1-SUBJ-0001-031, S7-EIKO-017 |
| OCC-E09-c206 | E09 | c203–c226 | S1, S6, S7 | S1-SUBJ-0001-032, S6-KER-033, S7-EIKO-018, S7-EIKO-019 |
| OCC-E09-c239 | E09 | c239–c256 | S1, S3, S7 | S1-SUBJ-0001-033, S3-KYOKA-048, S7-EIKO-020 |
| OCC-E09-c296 | E09 | c294–c296 | S1, S7 | S1-SUBJ-0001-052, S7-EIKO-023 |
| OCC-E09-c367 | E09 | c367–c378 | S2, S6 | S2-AZU-038, S6-KER-034 |
| OCC-E10-c016 | E10 | c1–c25 | S5, S6 | S5-MAI-052, S6-KER-037 |
| OCC-E10-c083 | E10 | c80–c108 | S6, S7 | S6-KER-038, S6-KER-047, S7-EIKO-029, S7-EIKO-030 |
| OCC-E10-c199 | E10 | c177–c206 | S1, S7 | S1-SUBJ-0001-036, S1-SUBJ-0001-049, S7-EIKO-032 |
| OCC-E10-c249 | E10 | c246–c256 | S2, S3 | S2-AZU-044, S3-KYOKA-049 |
| OCC-E10-c289 | E10 | c275–c289 | S2, S4 | S2-AZU-045, S4-CHOKO-042 |
| OCC-E10-c424 | E10 | c394–c424 | S1, S5 | S1-SUBJ-0001-037, S5-MAI-055 |
| OCC-E11-c115 | E11 | c72–c120 | S6, S7 | S6-KER-039, S6-KER-047, S7-EIKO-035, S7-EIKO-036, S7-EIKO-037, S7-S0023-008, S7-S0023-009, S7-S0023-010, S7-S0023-012 |
| OCC-E11-c184 | E11 | c184–c186 | S1, S6 | S1-SUBJ-0001-040, S6-TKY-005 |
| OCC-E11-c281 | E11 | c277–c301 | S1, S2 | S1-SUBJ-0001-041, S2-AZU-050 |
| OCC-E11-c302 | E11 | c288–c302 | S2, S6 | S2-AZU-051, S6-TKY-013 |
| OCC-E11-c359 | E11 | c335–c385 | S2, S6, S7 | S2-AZU-052, S6-KER-041, S7-EIKO-040 |
| OCC-E11-c352 | E11 | c350–c352 | S1, S4 | S1-SUBJ-0001-051, S4-CHOKO-049 |
| OCC-E12-c037 | E12 | c37–c40 | S2, S6 | S2-AZU-053, S6-TKY-020 |
| OCC-E12-c055 | E12 | c47–c57 | S1, S7 | S1-SUBJ-0001-042, S7-EIKO-043 |
| OCC-E12-c190 | E12 | c168–c482 | S4, S6 | S4-CHOKO-051, S6-KER-044, S6-KER-046, S6-KER-047 |
| OCC-E12-c251 | E12 | c211–c413 | S1, S5 | S1-SUBJ-0020-014, S5-MAI-059, S5-MAI-060, S5-YUA-022 |
| OCC-E12-c346 | E12 | c339–c359 | S1, S3 | S1-SUBJ-0001-046, S3-KYOKA-057, S3-MOGUTAN-016 |


## 8. Reconciliation register

The [decision table](REVIEW_DECISIONS.md) resolves the drafting departures and links the reader and source checks. The [initial rulings](reconciliation/PRINCIPAL_RULINGS.md) and [occurrence index](reconciliation/OCCURRENCES.md) retain the earlier reasoning. Review the [dispatch history](reconciliation/DISPATCH_LOG.md) together with the [returns](RECEIPTS.md).

## 9. Planned and delivered outputs

The draft column identifies the status at freeze. The [acceptance guide](../MAEBASHI_V2_CLAUDE_FINAL_OUTPUTS_SUBMISSION.md) lists all final paths and decisions.

| Output | Subject | Canonical home or successor path | Draft path | New, revised or successor | Authority at acceptance | Acceptance reviews |
|---|---|---|---|---|---|---|
| 17 portraits | 17 subjects | `V2 Analysis/04 …/MAEBASHI_<ID>_TV_E01-E12_CHARACTER_MONOGRAPH.md` (existing) | Same path (already `draft_noncurrent`, `mutable_in_place`) | Revised | Current portrait, after Codex audit | Self-containment; fidelity; name-and-reference |
| 2 portraits | Keroppe, Eiko | `…/MAEBASHI_KEROPPE_TV_E01-E12_CHARACTER_MONOGRAPH.md`, `…/MAEBASHI_EIKO_TV_E01-E12_CHARACTER_MONOGRAPH.md` | Same path, `draft_noncurrent` | New | As above | As above |
| 19 reconstruction models | 19 subjects | `V2 Analysis/05 Reconstruction Models/` (architecture §8) | Same stable path, provisional for link stability | New | Title-level model, no grade | Fidelity; adversarial; probe results |
| Ensemble and directed relationships | Ensemble | `04 …/MAEBASHI_ENSEMBLE_AND_DIRECTED_RELATIONSHIPS.md` | Same path | Revised | Specialist synthesis | Fidelity |
| Audiovisual form and musical dramaturgy | — | `04 …/MAEBASHI_AUDIOVISUAL_FORM_AND_MUSICAL_DRAMATURGY.md` | Same path, `draft_noncurrent` | New | Specialist synthesis | Fidelity |
| Magic, customers and institutional ethics | — | Argument incorporated into `04 …/MAEBASHI_MAGIC_CUSTOMER_AND_INSTITUTIONAL_ETHICS.md` at acceptance, preserving evidence IDs | `04 …/MAEBASHI_MAGIC_CUSTOMER_AND_INSTITUTIONAL_ETHICS_PROVISIONAL.md` | Revised | Converged argument in the designated home | Fidelity |
| Full-series synthesis | — | `06 Synthesis/MAEBASHI_V2_FULL_SERIES_SYNTHESIS.md` | Working-plane essay reviewed before integration | New | Series synthesis | Fidelity; skeptical-reader |
| Ledger revisions | All affected subjects | Six ledgers, the ethics home and the Phase 2 correction record | [Source decisions](REVIEW_DECISIONS.md) and per-author comparisons | Revised | Applied at acceptance | Scoped review, with forecast history retained |

## 10. Test strategy and results

**Initial plan.** Per full subject: A (counterfactual decision, 7 full + 2 bounded subjects), B (ensemble discrimination across the five apprentices), C (two shared scenarios answered by six subjects), D (one longitudinal-state probe), E (two voice/register probes per full subject, one per bounded subject where speech evidence allows), F (eight known-outcome or masked probes per full subject; five for Rinko, Yua, Choko's mother and Eiko's mother), G (two abstention probes each), and at least six untargeted probes. Control arms: monograph-only, provisional-baseline (the 9 December portrait), revised model, and a no-artifact control for a sample. Outcome exposure is recorded per probe; because the run is retrospective and participants are one model family, most probes are `SOURCE_KNOWN_RETROSPECTIVE` with latent knowledge `CANNOT_BE_EXCLUDED`.

**Probe set:** designer PD; custodian: the original author held the file in the local working plane. Codex verified the digest and opened it after the candidate freeze. Sealed `2026-12-10T01:39:11Z` as `MAEBASHI_MACRP_R_2026-12-A_PROBES.json`: SHA-256 `a82e0738399a8e0a63fc05f41f2755973e2a3525d9488736cd57d899e7c4cfad`, 255,850 bytes, 165 probes (A 9, B 5, C 2 with six answers each, D 1, E 26, F 76, G 38, untargeted 8), recorded by the original team before the revision. The principal recomputed the digest from the file bytes without opening it. The [published set](tests/MAEBASHI_MACRP_R_2026-12-A_PROBES.json) accompanies the judgments. The [custody comparison](tests/COMPARISON.md#custody-and-exposure) records both receipt versions and verifies that all probe bytes are identical. Initial exposure was `SEALED_FROM_REVISERS`. Subsequent use is `REVISERS_EXPOSED`.

The [trial record](tests/COMPARISON.md) covers all 165 definitions, including eight untargeted probes, with four conditions for each of 175 decisions. [Receipts](tests/EXECUTION.md) identify the responding and judging contexts. [All 700 initial judgments](tests/DECISIONS.md) retain their original labels and calibration. Two key problems are reported with the [limits](tests/JUDGE_LIMITS.md). All eleven contradictions, non-diagnostic responses or poor transfers in the two revised conditions were rechecked. Latest targeted results were nine supported, one partial and one good-fidelity transfer. The partial response still misses Kyoka’s demurral. No score transfers to an untested version or to character capability.

## 11. Baseline comparison

On the 135 comparable questions with source outcomes for the original 17 subjects, supported counts were 54 for the prior portrait, 82 for the revised portrait, 83 for the revised model and 32 for the minimal control. Original portraits are absent for Keroppe and Eiko. The 13 decisions without ground truth yielded ten good fidelity judgments for the revised portraits and six for the separate models. Outcomes were retrospective or unknown. Latent knowledge cannot be excluded. Individual decisions, differences by subject, amended answers and the sensitivity check are in the [comparison](tests/COMPARISON.md).

## 12. Acceptance

All 19 subjects meet the declared E01–E12 scope. The [acceptance guide](../MAEBASHI_V2_CLAUDE_FINAL_OUTPUTS_SUBMISSION.md) records standalone usability separately from fidelity and adversarial checks, distinguishes the four narrower readings and links every current pair. The practical portrait sections were added by the editor. [Detached reviews](reviews/FINAL_CHECKS.md) describe their specific inputs, including the checks on the new essay and post-test additions. The version in each model header identifies its content. Original dispositions remain bounded by their evidence, with no automatic promotion of any individual policy.

## 13. Completion, remaining gaps and leads

Discovery leads cover the nineteen portraits at `#decisions-in-context`, the conditional models and three connected studies. The [subject table](../MAEBASHI_V2_CLAUDE_FINAL_OUTPUTS_SUBMISSION.md#acceptance-by-subject) pairs the links with the specific change of state, audience, speech, preference, priority or knowledge used for evaluation. The five apprentices, Keroppe and Eiko already have anime discovery identities. The other twelve are individual review leads. Yua, Mogutan, 寧音 and Eiko’s mother have especially narrow evidence of ordinary life or reciprocal relationships. The [lead record](../MAEBASHI_V2_CLAUDE_FINAL_OUTPUTS_SUBMISSION.md#discovery-and-evaluation-leads) and [trial report](tests/COMPARISON.md) qualify the tests. No grade, registration or broader viewing run follows automatically. No material capture gap requires MACRP-T or MACRP-F for the declared scope.

## 14. Checkpoints and resumption

| Stage | Stage state | Commit | Audit (head and result) | Verified by | Next authorized action |
|---|---|---|---|---|---|
| 1 Configuration and baseline | COMPLETED | `4092a49db62fa369545e697be4c82841ce24868f` | `4092a49d` passed | GitHub `Repository integration audit` | Freeze and publish findings |
| 2 Independent findings frozen | COMPLETED | 4384ca155475f8391be6f7747a1da552f5536902 | passed, 527 tests | GitHub repository integration audit, recorded at handover | Prepare manuscripts |
| 3 Drafts | COMPLETED | `ebe00e5a438a921d5c5b45c183ee6ec0e7b6b4a3` | `b21bc71cedad45c9218bcbbec5a4873229cf8a3a` [passed](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/49152445624) | GitHub repository integration audit | Compare frozen inputs and review synthesis |
| 4 Acceptance | COMPLETED | Commit containing this record | [PR #925 checks](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/925/checks) report the result on the actual head | Editorial review documented in the [acceptance guide](../MAEBASHI_V2_CLAUDE_FINAL_OUTPUTS_SUBMISSION.md) | None |

This record gives the acceptance decision for the title. Integration history and integrity results are separate GitHub records. The question set has been revealed. Future revisions must distinguish the measured versions from subsequent changes.
