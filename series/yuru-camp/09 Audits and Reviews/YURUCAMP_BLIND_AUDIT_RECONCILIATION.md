---
title: Yuru Camp Blind Audit Reconciliation and Errata ER-007–ER-062
artifact_id: YURUCAMP_BLIND_AUDIT_RECONCILIATION
artifact_type: audit_record
series: YURUCAMP
status: active_provisional
source_boundary: Japanese main manga V01–V19; reconciliation against the published V1 corpus
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
created: '2026-11-28'
---

# Yuru Camp△ blind-source audit reconciliation, V01–V19

This record reconciles an image-first audit of the Japanese main manga 『ゆるキャン△』 Volumes 01–19 with the published V1 analytical corpus. It was run as a blind audit, but departed from its task in ways that limit its independence. Part 1.5 lists these departures and limits every description of the audit as "blind" or "independent" in this record. It is a new attributable review layer under `09 Audits and Reviews/`, not a V2 rewrite. It does not replace any sequential reading, checkpoint, ledger or synthesis. Frozen readings, checkpoints and the frozen blind record keep their bytes. Corrections enter current use only through the errata below (ER-007 onward), the claim-revision rows proposed for the locator ledger (CR57 onward) and tagged sentence-level repairs in current mutable artifacts.

Companion record: [YURUCAMP_BLIND_SOURCE_AUDIT_V01-V19.md](YURUCAMP_BLIND_SOURCE_AUDIT_V01-V19.md), the verbatim frozen Stage A body. Existing correction authority: [YURUCAMP_CONTINUATION_REPAIR_AUDIT.md](YURUCAMP_CONTINUATION_REPAIR_AUDIT.md) (ER-001–006). First-read route: [current-state map](../CURRENT_STATE_AND_CORPUS_MAP.md).

**State of this record (snapshot).** When composed on 2026-11-28, this record had been drafted, and RECON-REVIEW had checked the claimed errors on the page; it had not yet been committed. It was amended on 2026-11-29 UTC (Part 1.5). For its current status, see [PR #753](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/753). Commit and push, the audit of an exact head, and merge into `main` are separate states. This text does not certify any of them. Nothing here authorizes Volume 20 or later, a definitive release, a simulation, a readiness grade or a global registry edit.

**Short artifact names used below.** "V01 reading" … "V19 reading" = `03 Volume Deep Readings/YURUCAMP_Vnn_DEEP_READING.md`. "CP03", "CP06", "CP09", "CP12", "CP15", "CP18" = the six checkpoints `YURUCAMP_V01-V03_CHECKPOINT.md` … `YURUCAMP_V16-V18_CHECKPOINT.md`. "Locator ledger" = `04 Longitudinal Ledgers/YURUCAMP_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER.md`; "CS", "RS", "JV", "CM" rows are in the Character State, Relationship State, Japanese Voice and Camping Competence and Material Culture ledgers. "Doc02" … "Doc12" = the files in `05 Full-Series Synthesis/`. "Map" = `CURRENT_STATE_AND_CORPUS_MAP.md`. Line numbers ("l.") are retrieval aids against the files at the reconciliation date; filename, section and quoted wording are the durable anchors.

**Locators.** `Vnn/0000` is the raw CBZ member (V01–V15; printed folio = member − 2 where a folio is printed). `Vnn/s000` is the one-based EPUB spine position (V16–V19). These are the same locator systems the V1 ledgers use.

---

## Part 1 — Scope, stage separation, exposure and independence

### 1.1 Stages and frozen inputs

| Stage | What it did | Frozen evidence (outside Git) | Digest |
|---|---|---|---|
| A — blind source audit | Read every page image of V01–V19 without any V1 analysis; 61 agent records plus the PR-RETRO retrospective and the composed blind record | `stageA/freeze/STAGE_A_FREEZE.json` (63 files), frozen 2026-11-28T15:45:54Z | files digest `cda7a07a244ecd5e041a372ff6dd16dabecb1339007382de156c05ff03ce9cbf`; blind record SHA-256 `a6b3dbcaada4d30f3d6dc7bfd82d3d7e0fa2c01f84104596a16b4a9e68cc87b6`; PR-RETRO conclusions `808a385df23dedb629f9b62d882f75daf64512de56445436ae54303e2cf60401` |
| B — adversarial comparison | Ten comparators read the frozen blind record and the complete relevant V1 artifacts, then re-opened the original pages for every contradiction they claimed | `stageB/freeze/STAGE_B_FREEZE.json` (10 files), frozen 2026-11-28T16:42:54Z | files digest `b1c34fa6619e7ca00daf7ba4a39b1cc80b727330d7b57b4b9bc4661bd46551d4` |
| C — reconciliation review | An independent reviewer that took part in neither earlier stage re-inspected every claimed error on the page | `stageC/RECON_REVIEW.json`, frozen 2026-11-28T16:58:27Z | record SHA-256 `aa3064605f69f6c0f589d4caa83d499b0aa2dc223948292efa1b273dad115b03`; files digest `ea8db1500f4d4ccd4a2d8a67f202f46188259a5ec3e2cf6a7f990be2ceb795b6` |
| C — composition | RECON-COMPOSE wrote this record, the proposed CR rows and the proposed sentence repairs | this file and two companions in `stageC/` | — |

Each Stage A record was frozen, and the whole of Stage A was frozen before Stage B began. No Stage A agent was given a V1 artifact. However, later batches started before earlier ones were frozen, and some instructions were not neutral (Part 1.5). Stage B comparators drafted their matrices before opening the correction layer (ER-001–006, CR01–CR56) and saved those drafts; only their "Already corrected?" cells were completed afterwards.

### 1.2 Independence and exposure

1. **The coordinator was not blind.** A Claude Code session (model configured as claude-opus-5-5) inspected repository governance, the current-state map, source records and ledger counts before launching the audit, and performed no blind reading. The coordinator also had the task's list of known corrections, and wrote every brief and prompt except those RECON-REVIEW wrote for its forks (Part 1.5). Subagents were launched as `general-purpose` agents with no model override; their runtime model was not independently observed.
2. **Isolation was by instruction, not a technical sandbox.** Agents ran on one workstation with filesystem tools. Prompts named only the audit directory and forbade other paths, web and Git; each agent wrote an exposure declaration. The Stage A briefs contained no character names. However, the shared brief contained rules that matched known corrections and published positions, and several prompts pointed agents to particular subjects (Part 1.5).
3. **Prior familiarity was declared by every agent.** All had general training-data familiarity with the manga or anime (premise, main cast, and for many the given names 桜, 美波, チクワ, あかり or Rin's bookshop job). Integrators used a remembered fact only where a page attested it. One outside-knowledge intrusion was caught in Stage A (a campsite name written from memory, corrected on the page; blind record §2).
4. **Incidental exposures were declared and not used.** Directory listings showed sibling or later-batch file names; the session harness displayed the workspace `AGENTS.md`, a memory index and an unrelated Git status; one specialist saw the headings of its own role's aborted partial; two agents wrote and deleted transient copies of their own text outside the audit folder. In Stage B, ledger searches by CMP-B3, CMP-B4 and CMP-B5 displayed fragments of later-volume rows, and CMP-LEDGER and CMP-CHAR knew the topics of ER-001–006 before reading the repair audit, because the ledgers and documents name them. No comparator used these fragments to judge an earlier-volume claim.
5. **Excluded material.** Two aborted partial specialist records from 2026-11-17 (S-F-B2, S-DE-B2) were stopped at the owner's weekly-usage rule, renamed read-only and never used as evidence.
6. **Known process defects.** The first batch's specialist brief pointed to a register format inside a brief the specialists could not read, so all four B1 specialists used their own columns (fixed for later batches). S-F-B2's visual census rests on only 35 full-resolution pages plus reduced views; it is proportional sampling, disclosed, and no supplemental pass was run. Several specialists' voice coverage of solo passages was thumbnail-only, and S-C-B5 covered V15 at 17 %. Every one of the 3,386 images was nevertheless opened at full resolution by its volume's principal reader.
7. **Reviewer method.** RECON-REVIEW split its work across seven forks of itself (one per batch, sharing its brief and context, none in Stage A or B). It personally re-inspected the contested and highest-consequence pages (V13/0017–0018 with crops; V11/0079; V09/0025) and settled the supplementary rows directly. It read the tail of the coordination log, which contains one-line Stage B summaries; it states that these were not used as evidence. It opened about 200 distinct pages at full resolution and wrote 56 crops. It names the pages cited by comparators but not reopened.
8. **This composer's exposure.** RECON-COMPOSE read the frozen Stage A, B and C records, the coordination log, the resumption checkpoint, the freeze manifests, the original task instruction §9–§16, and the cited V1 artifacts and governance §15. It opened no page image. Every page fact below rests on RECON-REVIEW's verdict, or, where marked "comparator-only", on a Stage B comparator's own page re-inspection that Stage C did not repeat.

### 1.3 Source identities

All page facts concern the same nineteen preferred source objects that the locator ledger identifies. Stage A copied the 3,386 images byte for byte after re-verifying each archive against the current source manifest.

| Vol. | Kind | Archive SHA-256 | Images |
|---|---|---|---|
| V01 | cbz | `decc38731d708147c1bc04916876ef0aa94e862859d5e5e43991260677efb11c` | 182 |
| V02 | cbz | `c49747fea5326cc9e18f5b682f0989e1858a1f0efbf56817af4ccb1e505d8fe9` | 182 |
| V03 | cbz | `246c28ce24844cbefa37e2e3ced82494703a262f89a6e707d366c9d0026d2967` | 182 |
| V04 | cbz | `f2c1a70d276d2243828dc7b5d8401f16471a578e507f32259d9e2de0c03dca3c` | 182 |
| V05 | cbz | `b63502cfa371059182e387b0b8886866b0eac9951f08010405a1ce4432c99e59` | 182 |
| V06 | cbz | `ecbf52418229e3ea710c3fc4a12c8ea3506879414c0f77e12cc0939f345892c2` | 184 |
| V07 | cbz | `81ebb21630205536d3db86ae4f67aa739dd8835f9ead59bc182ba4b78f1ea6c6` | 183 |
| V08 | cbz | `7be122c49a2d95ccb3255139ad8fdd1d57dd0d1e9d5caaee4991a157bcf03d38` | 184 |
| V09 | cbz | `e9017f5626fc64725d090f885fdd6f2cd26031b3bdccaae4b936d611c4d4fc3c` | 183 |
| V10 | cbz | `b9d2d5e2a04240808dc6dd3c4e9245b3cdbaefe3aad5172eca02d173fef95c19` | 183 |
| V11 | cbz | `729c013dd93006b0400618245fc0ce2c5e19c8eeaaa7b6661d5460d887912187` | 182 |
| V12 | cbz | `e9f6c074dd6309314dfe1d315e1371983ca82bec78337017c0bf29491481cf61` | 182 |
| V13 | cbz | `0cc621edc83ccf18ec6b0efa4bfbc2754de4613e6a4c0a6b2e6a2969b6a2e941` | 182 |
| V14 | cbz | `935b42462214b1b599e1aa77a9b239f93a30dd5ae422c8db6f88e246bb4e1ce7` | 183 |
| V15 | cbz | `ca425887506860398242d09cc9eb21ddde3dec60fa9dd4db55bdc40dee9860cd` | 166 |
| V16 | epub (rtl) | `89a0c141bcffc614f08c470be93782e9358845eca59ed8f901e9861138214aa3` | 166 |
| V17 | epub (rtl) | `4c0e269486348e18ebd35a584347f06a1c5928775a752e7a6366d6c911a9ac3c` | 166 |
| V18 | epub (rtl) | `2bea54a3bdefb97905910bd0038d3066e662bfb770ddf446164f8d7e99053395` | 166 |
| V19 | epub (rtl) | `b77d071322e1321e52b6d68b254843becedc339b807c982865d99b0d5e32a043` | 166 |

Each erratum in Part 4 also gives the 16-hex prefix of the decisive page image's SHA-256 from the audit's per-image index, so the exact member bytes can be re-identified. Source images remain in the governed evidence environment, not Git.

### 1.4 Verdicts and what is published

RECON-REVIEW settled 95 rows: the 82 rows of the main packet (the packet brief stated 86; the file holds 82) and 13 supplementary rows from CMP-REL and CMP-CHAR. Its verdicts were UPHELD 74, UPHELD_NARROWER 4 (R08, R21, R27, R66), DUPLICATE 17 and NOT_UPHELD 0. The rows establish **68 distinct V1 factual errors**, of which 5 were already corrected by ER-001–006 (R11, R14, R26, R31, R65), leaving **63 uncorrected errors**, and **9 distinct blind-record errors** in which V1 stands.

Publication rule applied here:
- Only UPHELD and UPHELD_NARROWER findings are published as errors, in the reviewer's wording or its narrower formulation.
- The comparator claim that Rin gives the V13/0018 site-closure rationale (CMP-LEDGER L04 and CMP-CHAR CHAR-08) was rejected on the page and is **not** published. The closure lines belong to the capped, long-haired van camper.
- Other comparator elements the reviewer rejected or narrowed are listed in Part 3.12 and are not carried forward as stated.
- Omissions, weak inferences, thematic inflation, supported improvements, legitimate alternatives, editorial defects and governance gaps that Stage C did not itself re-inspect are reported with the label **comparator-only**. They carry proposed dispositions (STRENGTHEN, DOWNGRADE, OPEN and so on) but no erratum, and they change no current authority until separately verified.

### 1.5 Departures from the task and limits on independence (added 2026-11-29 UTC)

This section corrects this record's earlier account of the audit's independence. On 2026-11-29 UTC the coordinator read all 84 instructions sent from the main session (77 launch prompts and 7 follow-up messages), the six Stage A briefs, the two Stage B briefs and the seven prompts that RECON-REVIEW wrote for its forks. The specialist brief was amended once, on 2026-11-17; only the amended version was read. Exact copies of the prompts are kept with the audit, outside Git: `prompts/INDEX.tsv` (SHA-256 `f6eef091bae739113e83629d7896ef4eb2cf420ed77952016a4909827f33377f`) and `prompts/recon_review_forks/INDEX_FORKS.tsv` (SHA-256 `076e3962148cf3e67857fb39cf73b9e8d93162fb77437d9d352631786fb3d64e`). The shared brief, `00_BLIND_METHOD_BRIEF.md`, has SHA-256 `92b919633de48a4ac4227c7790f8451394b8b8f1b604f7fc02e66ba6cdfe7c9d`.

Apart from RECON-REVIEW's fork prompts, these problems come from the coordinator's planning, briefs and prompts. The coordinator had read the current-state map and had the task's list of known corrections. No frozen record was changed.

**Owner decision (2026-11-29 UTC): accepted with limits.** After these departures were disclosed, the owner accepted the audit with the limits in this section instead of asking for a rerun. The departures are recorded as deviations from the task; acceptance does not mean that the audit met it. Acceptance restores no independent credit. It does not release the merge hold on the PR or change the V19 source boundary.

1. **Reading order.** The task asked for one principal reader to read V01–V19 in order, and for each batch to be frozen before the next began. Instead, 19 readers each read one volume, and batches overlapped. P-V04 to P-V06 were launched at 06:19 UTC on 2026-11-17, before any B1 record was frozen, and their records were frozen that day; batch B1 was frozen 11 days later. All other times here are UTC on 2026-11-28. By 10:23 all 19 readers had been launched, but only B1 was frozen (B1 09:49; B2 10:46; B3 11:55; B4 13:04; B5 13:54; B6 15:01; B7 15:12). All 19 reader records were frozen by 11:03, before B3. The specialists also overlapped batches: for example, S-F-B7 was frozen at 12:11, before B4. Each specialist role worked through the batches in order, using its own earlier records; in eight cases the next launch was logged about a second before the previous record's freeze time. PL-B7 was launched at 14:33, before PL-B6 was frozen. No Stage A agent read the whole series in order; continuity across volumes comes from the specialists' and integrators' records.
2. **Comparators.** The task expected the relevant blind agents to make the Stage B comparison. Ten new agents made it instead. CMP-CHAR and CMP-REL were also given defects that earlier comparators had found, so their agreement on those defects is not independent.
3. **Shared-brief rules that match known corrections.** Every Stage A agent received the shared brief.
   - **ER-006.** Brief section 4 says "a remembered remark belongs to the person remembered, not the person recalling it". The task told its voice specialist not to assign "a dialect, maxim or sentence" to someone who merely reports or repeats it without checking the original scene. The shared brief gave every agent a stronger general rule, even though the task listed the ER-006 distinction as a regression test and said not to give blind agents the answers.
   - **ER-005.** Brief section 1 tells agents to cite the raw member number, "which is **not** the printed page", and uses a V05 locator as its example. Agents needed a locator system, but printed-page and source-member numbering was also on the task's regression list.
4. **Shared-brief rules that match published positions.** The brief says not to pathologize independent activity, that intensity, familiarity or aesthetic framing alone is not romantic evidence, that competence is domain-specific, that seniority is not expertise, that a quiet reaction does not prove a particular belief, and that a landscape is not automatically symbolic. These follow the task, the project's method or its reconstruction specification; the romance rule also closely resembles the current-state map's published wording. The task asked for the method to be preserved, so giving agents these cautions is not itself a departure. But agreement with a rule the agents were given is not independent confirmation.
5. **Supplied themes.** Brief `50_RETROSPECTIVE_PRINCIPAL.md` gave PR-RETRO the task's nine readings to test. Its rejections answer a supplied list; they are not unprompted findings.
6. **Cues in individual prompts.** The following wording went beyond neutral role instructions or stressed particular subjects for one batch. Some of these categories also appear in the task. P-V17 had already reported the V17 dreams, and P-V18 the date conflict, so some cues may have come from blind records. The saved prompts do not show where each cue came from.

   | Agent(s) | Prompt wording | Subjects affected |
   |---|---|---|
   | S-C-B5 | "pay particular attention to lines whose speaker could be confused between similar-looking or newly introduced characters" (the prompt also mentions newly prominent speakers and "junior/senior forms") | Speakers in V13–V15, including ER-001 |
   | S-AB-B4; S-C-B4 | "note any newly introduced recurring characters with the evidence for their identity"; "note any newly introduced recurring speakers" | New people and speakers in V10–V12 |
   | S-AB-B5 | "establish each newly prominent character's identity from page evidence, distinguish what is planned, reported, imagined or completed" | Identities and event modes in V13–V15, including ER-001 |
   | S-AB-B6; S-AB-B7 | "separate dreams, memories, reports and plans from enacted events, note what one character knows that another does not"; "separate dreams, memories, reports, plans and enacted events" | Event modes in V16–V19; who knows what in V16–V18 |
   | S-C-B6; S-C-B7 | Attention to "chibi-only exchanges, dreams, messages and any newly prominent speakers" and "separate reported, remembered and dreamt speech from live speech"; "separate live speech, thought, messages, recalled speech, dreams and projections" | Speakers and speech modes in V16–V19 |
   | S-F-B6; S-F-B7 | Coverage of "dream/imagined sequences"; "dream and imagined sequences" | Dreams and imagined scenes in V16–V19 |
   | S-DE-B6; S-DE-B7 | "record routes, closures, detours, transport, cost and weather exactly as shown", then separate "planned, attempted, abandoned and completed journeys"; S-DE-B7 adds "reported" and "what remains unshown at the V19 boundary" | Routes and journey outcomes in V16–V19 |
   | R-B6 | "Pay particular attention to the boundaries of dreams, memories and projections, and to dates and calendars." | These subjects in V16–V18. The cue came before its page-first phase, although its packet was content-free |
   | R-B7 | "Pay particular attention to dream boundaries, projections, dates and identities of unnamed figures." | These subjects in V19. The cue came before its page-first phase, although its packet was content-free |

7. **Other directions.**
   - On 2026-11-28, the four B2 specialists launched that day (two of them relaunches) were told "Usage is tight", and R-B1 was told "Usage is tight tonight" when resumed. This may have reduced coverage; S-F-B2 opened only 35 full pages.
   - R-B1's resume message repeated four points that R-B1 had raised itself. R-B2 and PL-B2 were told about S-F-B2's 35-page coverage, and later S-F agents were told that it had opened few pages at full resolution.
   - PL-B4 to PL-B7 were directed to coverage gaps, or to disputed or unchecked findings. PL-B6 and PL-B7 were also told to reconcile the calendar, and PR-RETRO to reconcile their different calendars. These roles were meant to read earlier records. CMP-B6 was told that the Stage A calendar reconciliation superseded PL-B6's open calendar.
   - RECON-REVIEW and its forks knew each comparator claim. The fork prompts also named likely duplicates and rows needing close inspection. The V18–V19 fork prompt described Rin as having "short/light hair, flat eyes" and "Aya" (Ayano) as having "long dark hair"; it told the fork to check those designs on the pages before relying on them. Stage C was therefore a separate page check, not a blind one.

**How to use the findings.**

- "Independent credit" here means only that an agent had seen neither V1 nor a cue on that point. All agents had declared general knowledge of the manga or anime (item 3 in Part 1.2).
- ER-005 and ER-006 get no independent credit. Part 5.1 gives the result for each of ER-001 to ER-006.
- For the subjects in item 6, the named agents get no independent or prospective credit, and nor does any later claim that relies on their records. This is the default for every Stage A claim on those subjects unless this record names another agent's uncued page reading.
- The only other uncued readings traced for this amendment are P-V17's identification of both V17 dreams, P-V18's record of the conflict between the 5月2日 permit and the 05/02 camera image, and P-V19's identification of Ayano's V19 dream. Their prompts had no cue on these points, although every agent used the shared brief's general mode labels. R-B6, which had been cued, corrected P-V17's account of how the V17 dreams are marked; the marked sleep-onset panel at V17/s150 therefore gets no independent credit. Neither does the calendar reconciliation. No uncued support was traced for identifying 小谷 and 小川.
- Other claims on these subjects were not traced one by one.
- The corrections in Part 4 rest on Stage C page checks, not on agreement among blind agents. This amendment does not reopen them. Those checks support the corrections but do not restore blindness.
- BA-089 in the frozen blind record grades its whole V15/0157–0160 entry VERIFIED. Treat the V15/0160 line "興味あるなら一回やってみたら分かると思うよ" as PROBABLE, as in PL-B5-063. The frozen row is unchanged. ER-001 has its own evidence in the repair audit and was checked again in Stage C.

---

## Part 2 — Participation

| Stage | Agent(s) | Scope and role | Coverage (as declared and checked) | Frozen digest |
|---|---|---|---|---|
| A | P-V01 … P-V19 | One principal reader per volume | Every image of its volume at full resolution (3,386 in all); dated self-corrections disclosed (for example P-V19 rewrote two entries first drafted from a contact sheet) | per-agent manifests; batch digests below |
| A | S-AB, S-C, S-DE, S-F × 7 batches | Specialists: character/relationship; Japanese voice and attribution; material, competence and place; visual form | Proportional samples, from 35 (S-F-B2) to 476 (S-AB-B6) full-resolution pages per batch | — |
| A | R-B1 … R-B7 | Independent reviewers: Phase 1 page record from a content-free packet before opening any record, then Phase 2 verdicts | 111–138 verdicts per batch plus 8–24 random coverage pages; no contradicted principal coverage claim | — |
| A | PL-B1 … PL-B7 | Longitudinal integrators adjudicating disagreements on the page | 27–44 adjudications per batch; 64–77-claim registers | B1 `dda88cb1…daa4`; B2 `9d2a8d37…3692`; B3 `1a165085…4680`; B4 `17899bd3…837b`; B5 `a31c4a5f…538a`; B6 `a93a2fe1…809a`; B7 `e4586309…9f8d` |
| A | PR-RETRO | V01–V19 retrospective and blind-record composer | 7 integrator records in full; 9 diagnostic pages re-inspected | `808a385d…0401` (conclusions); `a6b3dbca…87b6` (blind record) |
| B | CMP-B1 … CMP-B7 | Batch comparators against the V01–V19 readings and checkpoints | 23, 29, 40, 32, 27, 19 and 23 matrix rows; each re-opened every page behind a claimed contradiction | `34d1b267…97bf1`, `ab1a1cd1…6410`, `bbf7c1f2…0540`, `1b08234d…2cb78`, `b6cb027e…42a8c6`, `458f939b…90288`, `b39678f9…d900` |
| B | CMP-LEDGER | Evidence register, 22 ANALYSIS_EXTRACTED rows, 30-row PRIMARY_VERIFIED sample, ER-001–006 regression, Documents 07/08/09/11 readiness | about 95 pages | `2daf9f9c…48242` |
| B | CMP-CHAR | Documents 02–04, Character State Ledger, reconstruction specification, policy §5.5.1 | 35 rows | `2e3eb6a5…cc4e` |
| B | CMP-REL | Documents 05, 06, 10, 12, Relationship State and Japanese Voice ledgers | 36 rows | `854e2519…7f73` |
| C | RECON-REVIEW (seven forks) | Page re-inspection of every claimed error | 95 rows; about 200 pages; 56 crops | `aa306460…5b03` |
| C | RECON-COMPOSE | This record and the proposed ledger and sentence repairs | No page opened | — |

Run history: launched 2026-11-17; paused at the owner's 80 % weekly-usage rule; an owner-authorized early run on 2026-11-27; resumed after the 2026-11-28 reset. Stage A was frozen at 15:45 UTC, Stage B at 16:42 UTC and the Stage C review at 16:58 UTC on 2026-11-28. The coordination log in the audit environment records each launch, completion and freeze.

Part 1.5 qualifies this table. Nineteen single-volume readers replaced the one continuous reader the task called for; the R-B6 and R-B7 prompts named particular subjects before the page-first phase; PL-B7 started before PL-B6 was frozen; and Stage B used new comparators instead of the blind agents.

---

## Part 3 — Reconciliation matrix

Revision vocabulary: PRESERVE, STRENGTHEN, REVISE, DOWNGRADE, REJECT, OPEN. Classes follow the governing task: confirmed factual error; incomplete coverage; weak inference; supported improvement; legitimate alternative; unnecessary thematic inflation; retrieval or editorial defect; governance gap; no substantive change. "Stage C" means RECON-REVIEW re-inspected the page; "comparator-only" means a Stage B comparator re-inspected it and Stage C did not. Consequence tiers: **A** changes a character, relationship or thematic claim used by current syntheses or ledgers; **B** changes the actor or outcome of a scene used locally as state evidence; **C** is a local detail.

### 3.1 Disposition summary

| Class | Distinct points | Review status | Authority change |
|---|---|---|---|
| Confirmed V1 factual error, uncorrected | 63 (56 errata, ER-007–ER-062) | Stage C UPHELD or UPHELD_NARROWER | Errata; CR57–CR129; tagged sentence repairs |
| Confirmed V1 factual error, already corrected | 5 (ER-001, -002, -003, -004, -006) | Stage C verified the correction | Two residuals: CR130 (ER-003), CR131 (ER-006) |
| Blind-record error (V1 stands) | 9, plus 3 minor blind components | Stage C UPHELD | PRESERVE V1; frozen blind record unchanged |
| Omission | 1 Stage C (R36) and 38 comparator-only topics | mixed | STRENGTHEN or OPEN; no erratum |
| Weak inference | 19 topics | comparator-only | REVISE or DOWNGRADE proposed; no erratum |
| Unnecessary thematic inflation | 5 topics | three follow from errata; two comparator-only | DOWNGRADE or REVISE proposed |
| Supported improvement / legitimate alternative | 5 / 7 topics, plus points where V1 is more precise than the blind record | mostly comparator-only; one name mapping confirmed in Stage C | STRENGTHEN optional; OPEN |
| Retrieval or editorial defect | 15 topics | comparator-only | REVISE in a later editorial transaction |
| Governance gap | 9 topics | records and Stage C counts | OPEN; routed in Part 5 and the map |
| No substantive change | 17 preserved findings | comparators and Stage C | PRESERVE |

### 3.2 Confirmed V1 factual errors (uncorrected) — index to Part 4

Each row is a distinct source error. "V1 primary route" names the principal location; Part 4 lists every carrier. Narrower verdicts are marked (N).

| RID | Comparator row | Locator | V1 primary route | Upheld correction | ER | Transition | Tier |
|---|---|---|---|---|---|---|---|
| R08 (N) | CMP-B1-10 | V01/0022 | V01 §2.2 l.148 | Arrival story is Rin's recap of Nadeshiko's off-panel account | 007 | REVISE mode | C |
| R04 | CMP-B1-05 | V01/0094–0095 | V01 §2.5 l.321; §8 l.976 | Rin supplies the warmers, in return for the hot pot | 008 | REVISE actor | C |
| R01 | CMP-B1-01 | V01/0105–0111 | V01 §2.5 l.383; §22 l.1679 | Nadeshiko's sister wakes her for sunrise; Rin said she would sleep | 009 | REVISE; REJECT stage | A |
| R06 | CMP-B1-08 | V01/0166 | V01 §2.7 l.494; §3.2 l.683 | Chiaki explains Kirigamine; Aoi reads the feed | 010 | REVISE | B |
| R02 | CMP-B1-02 | V02/0060–0061 | V02 §2.4 l.296; §3.2 #2; CP03 §7.2 | Rin's mother gives the bento and passes on the parcel | 011 | REVISE; DOWNGRADE claim | A |
| R03 | CMP-B1-03 | V02/0145–0151 | V02 §2.7 l.595, l.601; §13.4 | Rin is the one frightened at night; no frost reaction shown | 012 | REVISE; REJECT frost item | B |
| R07 | CMP-B1-09 | V03/0062 | V03 §2.3 l.262 | Rin sends photo and verdict; Nadeshiko only replies 「?」 | 013 | REVISE; STRENGTHEN | C |
| R85 | CMP-REL R03 | V03/0147–0151 | JV06; JV08; Doc10 §4 l.63 | Refusal by phone and reopening by text both go to Chiaki | 014 | REVISE | A |
| R09 | CMP-B2-01 | V04/0016 | V04 §3.2 l.176 | Ena, not Chiaki, answers 「だね!」 | 015 | REVISE | C |
| R10 | CMP-B2-02 | V04/0013, 0031–0032 | V04 §3.4 l.220–226 | Nadeshiko identifies Toba by message; Rin assents | 016 | REVISE | B |
| R12 | CMP-B2-05 | V04/0115 | E04-06; CS89; CM130; RS90 | Teacher's-gas idea is PROBABLE Rin (Ena not excluded), not Chiaki | 017 | REVISE (correction layer) | A |
| R13 | CMP-B2-08 | V04/0143–0145 | V04 §7.5 l.526 | Rin makes the miso soup under Nadeshiko's direction | 018 | REVISE | B |
| R15 | CMP-B2-12 | V05/0036–0037 | V05 §4.1 l.333–338 | Rin suppresses the shout; excitement goes into nearly 50 photos | 019 | REVISE | B |
| R16 | CMP-B2-13 | V05/0038–0043 | V05 §4.2 l.344–360 | Tea-shop rest is Rin's, on her mother's errand; Nadeshiko is working | 020 | REVISE scene | A |
| R17 | CMP-B2-15 | V05/0049–0052 | V05 §4.4 l.375–377 | Unnamed year-round seaside site at 磐田, not "Nagisaen", not lakeside | 021 | REVISE; REJECT name | C |
| R18 | CMP-B2-19 | V05/0109 | V05 §6.7 l.632 | Nadeshiko asks 「待った?」; Rin answers | 022 | REVISE | C |
| R19 | CMP-B2-21 | V05/0135–0139 | V05 §7.11 l.816; V05-E29 | The night lookout is Nadeshiko's idea and place | 023 | REVISE; REJECT Ayano trait | A |
| R20 | CMP-B2-22 | V06/0008–0010 | V06 §2.1 l.238–252 | The hexagon tarp is Chiaki's post-Christmas purchase | 024 | REVISE | B |
| R23 | CMP-B3 C03 | V07/0005–0006 | V07 §2.1 l.214 | Ena credits Rin for alerting Toba; Rin only deflects | 025 | REVISE | B |
| R24 | CMP-B3 C08 | V07/0098–0102 | V07 §2.4 l.439–447; §7.4; §8.3 | The figure who notices the silence and escalates is Rin, not Sakura | 026 | REVISE; REJECT two-person model | A |
| R25 | CMP-B3 C13 | V07/0152–0155 | V07 §2.6 l.653–657 | Chiaki and Toba miss the free wood by timing; not recovered | 027 | REVISE | B |
| R27 (N) | CMP-B3 C16 | V08/0020–0022 | V08 §3.4 l.676–677 | Rin proposes tableware and does the budget; Chiaki names, decides and buys | 028 | REVISE (narrow) | B |
| R28 | CMP-B3 C18 | V08/0059 | V08 §2.3 l.280 | Chiaki announces the trip themes; the geopark idea is Akari's | 029 | REVISE | B |
| R29 | CMP-B3 C19 | V08/0105–0106 | V08 §1 l.133; §2.4 l.357 | Winter ban follows the landowner's wish, not residents' | 030 | REVISE | C |
| R30 | CMP-B3 C21 | V08/0154–0156 | V08 §2.6 l.457 | Toba drinks real beer (PROBABLE inadvertently); a designated driver follows | 031 | REVISE | B |
| R32 (+R39, R79) | CMP-B3 C24, T2; CMP-LEDGER L03 | V09/0022–0026, 0043 | V09 §1 l.115–130; §3.4; CP09 §1, §19.3; E09-01 | The night talk is Ena–Nadeshiko; Rin is absent | 032 | REVISE; DOWNGRADE; REJECT dyad | A |
| R34 | CMP-B3 C26 | V09/0043–0047 | V09 §1 l.132; §2.2 l.195 | Group reunites with Rin at lunch, not breakfast | 033 | REVISE | C |
| R37 | CMP-B3 C31 | V09/0136 | V09 §2.6 l.231; §12.2 | Akari asks and offers the plush; the split is a 原付 road restriction | 034 | REVISE; REJECT inference | B |
| R33 | CMP-B3 C25 | V09/0152–0154 | V09 §11.5; §35 l.2355; CP09 §4.3 | Hot-spring and birthday-gladness lines are Nadeshiko's | 035 | REVISE | B |
| R42 | CMP-B4 C03 | V10/0068–0069 | V10 §2.3 l.227; §14.4 l.876 | Nadeshiko diagnoses hand warmth from the recipe | 036 | REVISE | B |
| R41 | CMP-B4 C02 | V10/0083 | V10 §1 l.117–130; §2.4 l.253 | Rin asks whether Nadeshiko will be all right alone | 037 | REVISE | B |
| R40 | CMP-B4 C01 | V10/0085–0088 | V10 §2.4 l.255–263; §10 | The spoiler scene is Nadeshiko and Sakura; Rin and her mother are absent | 038 | REVISE; REJECT §10 thesis | A |
| R43 | CMP-B4 C04 | V10/0135–0136 | V10 §2.6 l.315–321 | The special episode is Rin's trip; licence reported; canon status OPEN | 039 | REVISE | B |
| R47 | CMP-B4 C13 | V11/0043–0054 | V11 l.269; §3.3 l.578–582 | Rin pushes for the bridge and gives the verdict; Ayano resists, then holds her to it | 040 | REVISE | A |
| R46 (+R86, R90) | CMP-B4 C12; CMP-REL R04; CHAR-01 | V11/0078–0079 | V11 §1 l.162–166; §2.3 l.338–343; E11-02; JV17; Doc02 §6 | Ayano does not pitch; Rin's line is a retort | 041 | REJECT exemplar; withdraw JV17 | A |
| R45 | CMP-B4 C11 | V11/0105–0106 | V11 §2.4 l.361–372 | Only two campers awake; speech PROBABLE Nadeshiko; Rin asleep | 042 | REVISE; DOWNGRADE | A |
| R44 | CMP-B4 C10 | V11/0119 | V11 §1 l.131–136; CP12 §2.3 l.193 | Rin (strong PROBABLE) remarks that Nadeshiko gets along with anyone | 043 | REVISE voice | B |
| R48, R49 | CMP-B4 C16, C19 | V11/0145–0147 | V11 §2.6 l.404; §4.3 l.650; CP12 §18.3 l.1449 | Pre-move worry was Nadeshiko's; Ayano gives both reassurances | 044 | REVISE | A |
| R50 | CMP-B4 C21 | V12/0031, 0033, 0114 | V12 §2.2 l.199–201; CP12 §3.2 l.380 | Aoi planned Mizugaki and found the site | 045 | REVISE | B |
| R51, R53 | CMP-B4 C22, C24 | V12/0036, 0150 | V12 §2.2 l.195, l.201; §8.4 l.873–877 | Chikuwa did not go; Nadeshiko absent; the tomato blame line is Ena's | 046 | REVISE; DOWNGRADE inference | B |
| R52 (+R87, R91) | CMP-B4 C23; CMP-REL R05; CHAR-02 | V12/0153–0154 | V12 §2.6 l.287–292; JV18; Doc04 §3.3; Doc12 §7 | 部活 line and パワハラ check are Nadeshiko's | 047 | REVISE | B |
| R55, R80 (+R94) | CMP-B5-02; CMP-LEDGER L04; CHAR-08 | V13/0014–0020 | V13 §2.1 l.211–217; E13-01; CM23 | Closure reasoning is the van camper's; knowledge reaches Rin | 048 | REVISE | B |
| R56, R57 | CMP-B5-04, -05 | V13/0068–0078 | V13 §2.3 l.291–295 | Rin's childhood memory; Rin then meets the sisters | 049 | REVISE | A |
| R60 | CMP-B5-12 | V13/0127–0156 | V13 §2.6 l.385, l.387; §4.4 l.568 | Aoi's deliberate surprise visit; kickstand research is Aoi's | 050 | REVISE | A |
| R58, R59 (+R77, R89, R93) | CMP-B5-09, -10; L01; CMP-REL R25; CHAR-05 | V13/0135–0138, 0159, 0182; V14/0129 | V13 §2.6 l.371; V14 §3.1 l.450; E13-04; CR06; CR15; RS24 | The 高山 aunt offers and gives the bike; V14 misquotes おばちゃん | 051 | REVISE | A |
| R61 | CMP-B5-15 | V14/0039–0040 | V14 §2.2 l.203–209 | Chiaki offers the Saratoga Cooler; Rin accepts | 052 | REVISE direction | B |
| R62 | CMP-B5-17 | V14/0125–0127, 0132 | V14 §2.5 l.325; l.1192 | Rin notices the Caribou poster; Ema absent | 053 | REVISE | B |
| R63 | CMP-B5-20 | V14/0138, 0156–0158; V15/0018 | V14 §2.6 l.408–422; E14-05; CR11 | Chiaki brings the bars and rides with Toba; Ema absent | 054 | REVISE; withdraw chain | A |
| R64 | CMP-B5-22 | V15/0073–0078, 0119–0123 | V15 §1 l.96; §2.3 l.234–238; §2.5 l.268 | Day-one give-up 9 km short and Toba's two-trip pickup | 055 | REVISE | B |
| R67, R68 (+R78, R83) | CMP-B7-01, -02; L02; CMP-REL R01 | V19/s005–s010 | V19 §3.1 l.79, l.81; §4.3 l.207; E19-01; CS78; Doc05 l.129; Map l.273 | Ayano mispredicts Rin; Ayano draws the closure lesson | 056 | REVISE direction | A |
| R69, R70 (+R84) | CMP-B7-03, -04; CMP-REL R02 | V19/s011–s012, s031 | V19 §3.1 l.83; CM105; JV59; Doc10 §7 l.97 | Rin makes the site contact; 夜露死苦 is Ayano's | 057 | REVISE | B |
| R71 | CMP-B7-05 | V19/s023 | V19 §3.1 l.89; §5 l.225 | Rin proposes the easy meal; Ayano agrees | 058 | REVISE | B |
| R73 | CMP-B7-14 | V19/s117–s118 | V19 §3.5 l.147; Doc02 l.125 | Ayano greets Nadeshiko; Rin does not call her name | 059 | REVISE | B |
| R74 | CMP-B7-16 | V19/s128 | V19 §3.5 l.155 | Ayano recognizes the Hamamatsu dumplings; her household bought them | 060 | REVISE | B |
| R75 | CMP-B7-17 | V19/s132, s157–s158 | V19 §1 l.57; §3.5 l.159; §3.6 l.177; E19-14; CR49 | Sent photo is a separate posed shot; the woman is PROBABLE Rin's mother | 061 | REVISE; DOWNGRADE identity | B |
| R76 | CMP-B7-18 | V19/s148 | V19 §3.6 l.171; E19-18 | Mei fell asleep petting Hanpen; 「毛布」 joke; no dream, no towel | 062 | REVISE mode | B |

Distribution of the 63 by volume: V01 4, V02 2, V03 2, V04 4, V05 5, V06 1, V07 3, V08 4, V09 4, V10 4, V11 6, V12 4, V13 7, V14 3, V15 1, V16–V18 0, V19 9. Four of the 63 do not touch the volume readings: R12 exists only in the 2026-10-24 complement and its derivatives, R49 only in CP12, and R70 and R85 only in the voice ledger and the syntheses built on it.

### 3.3 Already corrected (verified accurate) and residuals

| RID | Comparator row | Correction | Stage C verdict | Residual |
|---|---|---|---|---|
| R65 | CMP-B5-26 | ER-001 / CR09 (V15 advice is Rin's) | Accurate; propagated to CS36, RS30, JV24, E15-05 and Docs 02/04/05/06/10 | None |
| R31 | CMP-B3 C23 | ER-002 / CR10 (Akari is Aoi's sister) | Accurate, including withdrawal of V08/0058 | The surname is inferred from the sibling statement; ER-002 already says no full-name caption occurs |
| R14 | CMP-B2-10 | ER-003 / CR23 (V05 liquor-store worker is Chiaki) | Accurate | V05/0022 shows Rin at the 武田書店 counter, so "these pages do not establish Rin's employer" holds only for 0017–0020; V05 §3.5 l.284 and §18.2 l.1588–1590 were not reviewed by ER-003. CR130 |
| R26 | CMP-B3 C15 | ER-004 / CR24 (V08 mitigation is Chiaki's) | Accurate | Frozen originals keep the error by design |
| R11 | CMP-B2-04 | ER-006 / CR54 (V04 maxim is the grandmother's) | Accurate | V04 §24.3 l.1193–1195 presents the maxim as Aoi's dialect vehicle and is not among ER-006's six targets. CR131 |

### 3.4 Blind-record errors (V1 stands)

All Stage C UPHELD; the frozen blind record keeps its bytes. Disposition for V1 in every row: PRESERVE.

| RID | Comparator row | Locator | Blind formulation | Page (Stage C) | V1 route preserved |
|---|---|---|---|---|---|
| R05 | CMP-B1-07 | V01/0094–0095 | Nadeshiko's warmers repay the curry noodles (PL-B1-010; BA-004) | The warmers are Rin's; Nadeshiko's お返し is the hot pot. Pattern P1 survives with a second link | V01 does not make the link |
| R21 (N) | E05-05 row (CMP-B2) | V05/0144 | Scooter in the van left OPEN (PL-B2 l.671) | Handlebar, grips, mirror and body visibly strapped in the van | E05-05 |
| R22 | CMP-B3 C02 | V07–V09 chapter spans | Span headers applied folio + 0 | Each chapter starts two members after the printed start | V07–V09 §0.3 maps |
| R35 | CMP-B3 C28 | V09/0096 | Toba warns that real trouble has not yet come (PL-B3-046; BA-138) | The warning carries her sister's chibi; Toba concedes | V09 §2.4 l.217; CP09 §11.3 |
| R38 | CMP-B3 C32 | V09/0145 | 400 km in a day against a 450 record | 400 km since leaving home; 450+ on return sets a new record | V09 §2.6 l.233; §8.3 |
| R54 (+R82) | CMP-B4 C30; L14 | V10/0092 | Maxim speaker graded PROBABLE grandfather | Rin writes that her grandfather said it: VERIFIED as her attribution | V10 §1 l.143–150; E10-04 |
| R66 (N) | CMP-B6-14 | V18/s071, s116 | Licence class unstated; Rin already holds a 小型二輪 licence per V10 | 二輪免許 is stated twice; Ayano's line presupposes no two-wheel licence; only the subclass is unstated. The V10 tension stays OPEN | V18 l.111, l.133, l.270 |
| R72 (+R81) | CMP-B7-12; L07 | V19/s097 | The refusal announcement given to the woman | The tail goes to the bespectacled man; the woman supplied the rationale | V19 l.135; E19-10; RS74 |
| R95 | CHAR-28 | V13/0138, 0159 | S-AB-B7 states the father once raced, unretracted | Only the aunt's claim (a hardcore road rider, not a racer), retracted at 0159 | Doc04 §3.4 l.119 |

Minor blind components, also UPHELD: R23 (Ena, not Nadeshiko, names the 飯田 pair at V07/0006), R29 (an attendant reports a standing ban; the city-office check is omitted), R36 (the 山中湖 「死にかけた」 line is Ena's, V09/0103). Three patterns recur: an integrator or consolidation slip where the specialist records were right (R35, R36, R95); a grade carried over from another page (R54); a span-header formula misapplied (R22). No blind error changes a V1 verdict.

### 3.5 Omissions (incomplete coverage)

R36 is Stage C UPHELD. All other rows are comparator-only; their dispositions propose a bounded primary complement or a synthesis strengthening, not an erratum.

| Topic | Locator(s) | Source rows | V1 state | Proposed disposition | Tier |
|---|---|---|---|---|---|
| Ena, Chiaki and Aoi thank Rin for 山中湖; Rin deflects the credit to Toba and the 飯田 pair | V09/0103 | R36 (Stage C); CMP-B3 C30 | V09 §2.4–2.5 jump from l.219 to l.223 | STRENGTHEN care, credit-deflection and weak-tie claims | B |
| Rin's owed camp invitation: promise, one invitation cancelled by illness, counted unkept at V13/0050, none through V19 | V02/0147; V03/0024, 0037; V13/0049–0050 | CMP-B1-04; L12; CHAR-03; CMP-REL R07, R08; PR-RETRO re-inspected V13/0050 | Never cited; Doc02 l.113 says Rin's initiative "persists later"; Doc05 §2 distributes initiative "in both directions" | STRENGTHEN; admit a bounded complement; REVISE the initiation framing in Doc02 §7 and Doc05 §2–3 (care is reciprocal, camp initiation is not) | A |
| The explicit お返し chain | V01/0095 (the pot repays the curry noodles; page confirmed by Stage C under R05); V01/0161; V02/0051; V03/0037 | CMP-B1-06; CHAR-15; CMP-LEDGER Doc 09 | Structural parallel only; Doc03 l.42 "cooks with Rin", "not a debt" | STRENGTHEN reciprocity on the named exchange | B |
| Rin's stated motive and guilt behind her refusal; her first apology, which Nadeshiko had not registered | V01/0061–0062, 0085–0086, 0101 | CMP-B1-11; CMP-REL R09 | Doc05 §3.1 "conflict"; Doc12 §2 and Doc06 §3 partial | STRENGTHEN; REVISE "conflict" | B |
| Rin's mother's call: inherited roaming, a wish that Rin were calmer | V02/0107 | CMP-B1-12 | Not mentioned | STRENGTHEN family origin | C |
| The friends already work (Aoi at a register, Chiaki at 酒の川本), prompting Nadeshiko's 「私も」 | V02/0088–0089; V03/0027, 0032 | CMP-B1-13; CHAR-25 | Not recorded; would have given upstream support to ER-003 | STRENGTHEN | B |
| Named substitute teacher 鳥羽, her shop nickname and Nadeshiko's half-recognition | V03/0028 | CMP-B1-14 | Omitted (over-correction against hindsight) | STRENGTHEN as an open V03 setup | C |
| The grandfather's maxims governing improvisation and complacency | V03/0041; V10/0092 | CMP-B1-15; L14 | V03 quotes the echo without its source | STRENGTHEN family transmission | C |
| Rin's "research" is asking her grandfather; she pays for the firewood | V04/0057–0058, 0065 | CMP-B2-03 | "Rin researches the campground" | REVISE | B |
| Address network: Rin moves from 大垣 to 千明 (V05) and to bare あおい (V15); Ema moves from 各務原先輩 to なでしこ先輩 (V17/s149); Rin uses 私 in all batches | V05/0021, 0144; V15/0121; V16/s080; V17/s149 | CMP-B2-11; CMP-B6-07; CHAR-22; CMP-REL R14, R16 | Doc10 and the voice ledger declare the address model missing | STRENGTHEN: admit the blind voice patterns as bounded complements, keeping their coverage limits | A |
| Rin opens the first sincere Rin–Ena exchange (dogs' short lives); Ena knows of the V07 watch and lets Rin know | V05/0046–0048; V07/0148–0149, 0156–0157 | CMP-B2-14; CMP-B3 C14; CHAR-23; CMP-REL R32 | V05 §14.2 "no major structural delta"; Doc05 §4 "mediation" | STRENGTHEN Rin–Ena | B |
| Rin's fireside murmur on the year's company | V05/0057 | CMP-B2-16 | Cited only for greetings | STRENGTHEN (referents stay unstated) | C |
| Nadeshiko recalls Rin's deck words and wishes to try solo camping | V06/0027–0028 | CMP-B2-23 | Not cited | STRENGTHEN bidirectional repertoire | B |
| Nadeshiko's hand warmer and note for her sister | V06/0049–0054 | CMP-B2-25 | "Assignment of every small item is less important" | STRENGTHEN | C |
| The 山中湖 shelterers are the earlier corgi owner and her father (the 飯田 pair) | V06/0115–0154 | CMP-B2-26; CHAR-27; CMP-REL R21 | "Nearby campers" (E06-02, RS11, Doc05 l.155, Doc06 l.83, Doc12 l.63) | REVISE (father–daughter PROBABLE) | B |
| Five numbered solo tips, the fifth predicting post-dinner idleness | V07/0016–0019 | CMP-B3 C04 | "Three safety rules" | REVISE the count | C |
| Toba originates the Izu trip as thanks to the 飯田 pair | V07/0024–0026, 0141–0142 | CMP-B3 C05 | "Toba and the club begin considering" | STRENGTHEN weak-tie reciprocity | B |
| Ena retrieves the 飯田 tie | V08/0115 | CMP-B3 C20 | "Someone proposes" | STRENGTHEN | C |
| Rin's father's recalled Izu ride overlays her own | V09/0073–0074 | CMP-B3 C27 | Omitted | STRENGTHEN | C |
| Nadeshiko and Sakura intercept a silent Rin; mirrored worry; corrected sequence | V09/0148–0154 | CMP-B3 C34, T3 | V09 §2.6 mis-sequences; E09-03 has the facts | REVISE the sequence; STRENGTHEN reciprocal care | B |
| The grandfather's parcel and letter; the 飯田 shop's advice reaches Rin's family | V09/0157–0158 | CMP-B3 C35 | Omitted | STRENGTHEN | C |
| Ayano's direct invitation dated before Izu | V10/0018–0021 | CMP-B4 C05 | Narrated as present | REVISE the dating | C |
| Recalled pre-move 「さみしい」, which is Nadeshiko's | V11/0145 | CMP-B4 C17; speaker settled by Stage C under R48 | V11 §5.3 l.745 (no other 寂しさ statement "equivalent to Rin's V09 compound feeling") | STRENGTHEN: record the recalled affect; V1's statement holds only as scoped | B |
| 「半分ソロ」, 「電車キャンパー」 and Rin's dissatisfaction with the moped | V11/0091, 0130, 0144 | CMP-B4 C18 | Absent | STRENGTHEN V1's own "not a clean second solo" limit | B |
| Nadeshiko's later solo thread to the V16 plan that becomes a trio; Sakura's group-camping counsel | V13/0078; V14/0137; V15/0151–0154; V16/s031–s051 | CMP-B5-06; CHAR-17; CMP-REL R13 | Doc03 §3 stops at Oigawa | STRENGTHEN | A |
| Corrected fibs: the father's pedigree, the pork ジンギスカン, the statue nickname | V13/0138, 0159; V14/0053–0054; V15/0023 | CMP-B5-11; CHAR-25 | CP15 l.1537 "no new distortion case" | REVISE: unreliable retelling recurs | B |
| Rin invites the sisters to the lit 笈形焼 and names it a family custom | V14/0013–0021 | CMP-B5-13 | "No major new Rin thesis" | REVISE the Rin V14 freeze | B |
| Rin appears on the webcam for Chiaki's first solo camp | V14/0024, 0037–0044 | CMP-B5-14; CHAR-24; CMP-REL R14 | "Sends something strange" | STRENGTHEN care at a distance | B |
| Mei's ¥120,000 parent-funded bike and her job | V14/0114; V15/0126–0130, 0150 | CMP-B5-18 | Absent | STRENGTHEN material access | B |
| Food recruitment misfires; Aoi invites Mei directly | V14/0116–0121 | CMP-B5-19 | "Institutional interface" | REVISE | C |
| Rin's V15 state: a wish to ride with Ayano again, bare 「あおい」, a haircut request for riding | V15/0094, 0121, 0158–0159 | CMP-B5-24; CHAR-10 | "Rin only intersects"; Doc02 l.71 gives the after-cut remarks as the motive | REVISE | B |
| Ema lights the fire at her first camp | V17/s050 | CMP-B6-06 | Unassigned; Ena credited with "fire" | REVISE E17-05 | C |
| Rin thinks of Nadeshiko in Gunma during the contact pause, mirroring V17/s130 | V18/s049 | CMP-B6-13 | Absent; V18 §3 understates Rin's knowledge | STRENGTHEN in current use | B |
| Rin refuses the せっかく lever when it is used on her, then applies it herself | V19/s006, s047, s103 | CMP-B7-08 | The thread disappears under the reversal corrected by ER-056 | STRENGTHEN | C |
| Chiaki is the source of Aoi's knowledge of Rin's house | V19/s148, s157 | CMP-B7-19 | "Aoi remembers" | STRENGTHEN the knowledge route | C |
| Ayano's unconfirmed 「それが寂しんだよ」 about Rin; Ayano's 心細い beside Rin's unspoken habituation | V19/s048, s129 | CMP-REL R11, R12 | Absent from Doc06 | STRENGTHEN Doc06's knowledge limits | B |
| Rin's bookshop job from V05 | V05/0022–0025 (0022 confirmed by Stage C under R14) | L18; CHAR-09 | The register starts at V16; Doc02 l.63–65 stretches ER-003's caveat | STRENGTHEN; CR130 | B |
| Nadeshiko buys the lamp with her own money | V06/0046 | CHAR-16 | Doc03 table "no actual payday/purchase" | STRENGTHEN | B |
| Character coverage gaps: Chiaki (hōtō, Diamond Fuji, tarp, firewood, solo camp, 部長); Aoi (main-story tall tales, planning, address); Ena (father-paid bag, secret job, haircuts); the Rin–Chiaki and Rin–Aoi dyads; Nadeshiko–Ayano history; Doc12's best single page (V18/s096 quarrel named and denied) and the two-way pressure cases | various | CHAR-24, -25, -26; CMP-REL R14, R15, R19, R20, R33 | Absent from Docs 04, 05 and 12 | STRENGTHEN | A |

### 3.6 Weak inferences

All comparator-only. None is an erratum.

| Topic | Locator | Source | V1 formulation | Proposed disposition |
|---|---|---|---|---|
| The 四尾連湖 fire-helper is "he" in one place and one of two "sisters" in another | V02/0124, 0135 | CMP-B1-16 | V02 l.529, l.1110 against l.559, §20.9 | DOWNGRADE to a helper (gender unstated) and the helper's older sister, a teacher in training |
| Boat "promise" drawn from a gag strip | V02/0142, 0153 | CMP-B1-17 | "immediate refusal → future dyadic possibility" | PRESERVE the voiced condition; DOWNGRADE its weight; cite 0142 for the refusal |
| 寂しく paraphrased away | V03/0115 | CMP-B1-18 | "suddenly dark" | REVISE the wording; PRESERVE "no line applies it to her solitude" |
| Christmas attendance routed through the Ena conversation | V04/0016, 0122 | CMP-B2-09 | V04 §29.1 l.1343 | DOWNGRADE to IN |
| The job lead found "by chance" | V06/0033–0045 | CMP-B2-24 | V06 §2.2 | REVISE: the sister directs Nadeshiko to it |
| Sakura's monitoring called unconsented | V07/0032, 0119–0125, 0157 | CMP-B3 C06; CHAR-11; CMP-REL R17 | V07 §1, §8.4; Doc02 l.117; Doc03 l.70; Doc12 §6 | REVISE into three stages: an app installed in Nadeshiko's presence, an unrequested in-person check, family concealment afterwards |
| Toba's stated preference against alcohol stoves softened | V10/0026–0027 | CMP-B4 C07 | V10 §2.1, §7 | REVISE |
| Nadeshiko "enjoying" the wait | V10/0117 | CMP-B4 C09 | V10 §2.5 | REVISE: add the flat counter-beat |
| Chiaki heightens, Aoi calibrates | V12/0031–0152 | CMP-B4 C25; CHAR-20 | V12 §3.1–3.2; CP12 §19.4, §24.5 | REVISE: fabrication is distributed; Aoi co-fabricates and corrects |
| Touring advice solicited by Rin | V12/0057–0068 | CMP-B4 C26 | V12 §2.3, §3.5 | REVISE: volunteered and recalled; add the club visit, both deferrals and the licence remark |
| Ena absent because of work | V12/0007 | CMP-B4 C27 | V12 §3.3 l.408 | DOWNGRADE/OPEN |
| Shifts prevent Ena's participation | V13/0089, 0153; V14/0051 | CMP-B5-07 | V13 §4.5 l.574 | REVISE: shifts delayed the scheduling; Ena attends |
| Family technical teaching "not strengthened" | V14/0077 | CMP-B5-16 | V15 §3.12 | REVISE (E14-01 already records the instruction) |
| E11-01 conflates the bridge retreat with a Rin → Nadeshiko loan | V11/0047–0051, 0063 | L05 | E11-01; RS18; CS22 | REVISE (narrow) |
| E12-01 "months of drying" | V12/0013–0025 | L11 | E12-01 | REVISE: duration unstated |
| The 稲武 lines given to Ayano | V19/s084–s085 | CMP-B7-11 | V19 §3.4 l.125 | REVISE to PROBABLE Rin |
| The s120 speaker split | V19/s120 | CMP-B7-15 | V19 §3.5 l.149 | OPEN |
| Identity grades asserted as fact: the V17 chat partner (Mei); the V18/s152 untagged line (Rin) | V17/s007–s009; V18/s152 | CMP-B6-05, -17; CMP-REL R31 | JV39; Doc10 §2; V18 l.149 | DOWNGRADE to PROBABLE |
| Rin's haircut motive; who supplies the V19 昔話 premise; who taught Ena paracord | V15/0158; V16/s014, s017; V19/s086; V17/s122 | CHAR-10, -18; CMP-REL R10 | Doc02 l.71; Doc05 §5.3 l.141; Doc04 l.193 | REVISE: riding convenience is the stated motive; Rin supplies the premise; a 野クル friend taught Ena (PROBABLE Chiaki) |

### 3.7 Unnecessary thematic inflation

| Thesis | Source | Finding | Disposition |
|---|---|---|---|
| CP09 "change without self-repudiation (Rin): VERY STRONGLY SUPPORTED", with Rin's own words as its direct-evidence pillar | CMP-B3 T1; CHAR-06; follows from ER-032 (Stage C) | No V07–V09 page has Rin naming her own change; repertoire expansion survives on behaviour | DOWNGRADE to behaviour-based IN (CR82) |
| V12 "doing together can itself be the appeal" | CMP-B4 C24; follows from ER-046 (Stage C) | The line is a comic blame exchange that Chiaki denies | DOWNGRADE (CR102) |
| V13 configuration flexibility built on parallel lives and geographic chance | follows from ER-049 and ER-050 (Stage C) | It rests on a childhood memory, an omitted meeting and a deliberate visit | REVISE the basis (CR108) |
| CP06 risk-sensitive competence graded "VERY STRONGLY SUPPORTED RP" at the V06 boundary | CMP-B2-28 (comparator-only) | One consequential incident plus one weather adaptation | DOWNGRADE to strong IN until recurrence |
| Doc06's coined terms, and the consent-cost thesis cited through the same three E-records in three documents | CMP-REL thematic table and R18 (comparator-only) | Vocabulary-led on a re-cited base; at least seven covert-care episodes exist | STRENGTHEN the base; do not count re-citation as independent support |

### 3.8 Supported improvements and legitimate alternatives

| Topic | Locator | Source | Status | Disposition |
|---|---|---|---|---|
| 小谷 is the bespectacled man (direct address); 小川 the capped woman (strong PROBABLE) | V13/0013, 0020; V19/s073, s098 | R81 (Stage C: "supported"); L07; CMP-B7-13; CMP-REL R22 | Blind improvement | STRENGTHEN, optional (E19-10, RS74, Map l.326, Doc02 l.185, Doc05 l.237, Doc12 l.79). V1's withholding is not an error |
| V18–V19 tour calendar: nights of 1–3 May, arrival on Monday 4 May (V19/s073 lock screen), with two retained CAs: the 佐久間 permit dated 5月2日 and Rin's unrevised 1 May shift | V18/s008, s018, s096; V16/s019, s051; V19/s073 | CMP-B6-11; CMP-B7-09; L08; CHAR-13 (comparator-only) | Blind improvement; V1's V18-layer abstention is correct | OPEN at the current-use layer: adopt as a V19-dated inference with both CAs after a page check; frozen V18 and CP18 unchanged |
| Dream 2 has a marked sleep-onset panel | V17/s150 | CMP-B6-08 | Blind improvement | REVISE V17 §9 in current use |
| The V17 and V18 tent insets redraw one shop occasion | V17/s042; V18/s024 | CMP-B6-09 | Blind improvement | STRENGTHEN the E17-04 / E18-02 cross-reference |
| Ena's window sunrise is framed by oversleeping | V05/0086–0087 | CMP-B2-17 | Fact agreed; V1's gloss over-strong | PRESERVE the fact; DOWNGRADE the gloss |
| Where V1 is better than the blind record | V02/0045 (Rin opens the night-view exchange); V03/0037 (南部町); V07/0119–0127 (the hiding); V08/0037–0043 (the relay); V11/0051, 0099; V13/0011, 0051–0053, 0146; V16/s022; V18/s024; V19/s039–s040 (recipe hands); V07/0136 (debrief to Aoi); V14/0077 | CMP-B1-19, -20; CMP-B3 C10, C17; CMP-B4 C14, C15, C31; CMP-B5-01; CMP-B6-02, -10; CMP-B7-07; CHAR-29, -30 | V1 more precise | PRESERVE |
| Legitimate alternatives | V04/0121–0122 (tone of the repeated 分かった); V12/0155–0158 (coda identities); V18/s152; V19/s066–s072 (dream-figure labels); the V19 loss theme; V03/0146 (Chiaki's family memory plus photo inference); covert care read as a consent cost or as benign | CMP-B2-06; CMP-B4 C28; CMP-B6-17; CMP-B7-10, -22; L13; CHAR-19; CMP-REL R18 | Both readings defensible | PRESERVE V1, stating both readings |

"Blind improvement" says which record a point came from, not that it was found independently. The rows on 小谷 and 小川, the calendar and the V17 sleep-onset panel cover subjects named in later prompts. Part 1.5 states what was and was not traced to uncued readings.

### 3.9 Retrieval and editorial defects

Comparator-only; for a later editorial transaction. None changes an actor except where noted.

| Defect | Location | Source |
|---|---|---|
| Printed-for-member locator slips (0033→0035, 0034→0036); しまリン for しまりん | V01 §2.2; V03; CP03 | CMP-B1-21, -22 |
| ER-005 residual: V05-E26, V05-E27 and §30.15 still use folios as members | V05 reading | CMP-B2-20 |
| E02-02 cites 0072–0079; the prompt is on V02/0070 | Locator ledger | CMP-B1 regression 6 |
| E10-01's locator should be 0019–0021 | Locator ledger | CMP-LEDGER §A |
| The chapter title 「カフェとしぐれと一人旅」 printed as 「カフェこしぐれ…」 | V07 §0.3, §2.3 | CMP-B3 C01 |
| 「次はソロキャンでも行こうなぁ…」 quoted with an extra かな | V10 §1, §2.3, §17.1; CP12 | CMP-B4 C06 |
| The stove relocation narrated in two chapters | V10 §2.2, §2.3 | CMP-B4 C08 |
| A saw for the ナタ; Ayano's grandfather "rides" for rode | V11; CP12 §26 | CMP-B4 C20 |
| Site, oven, rental and Golden Week details | V13 l.139; V14 l.84, l.285, l.919 | CMP-B5 non-material list |
| E18-04 "nonriding classmate": the classmate rides a bicycle; "not a motorcyclist" is right, and CM88 is correct | Locator ledger | CMP-B6-12; L16 |
| 萱野 printed as 菅野 and indexed as "Sugano" | V19 §2, §3.1; CS76; source notes l.169 | CMP-B7-06 |
| 志摩ンソ printed as 志摩シンソ | V19 §3.7 | CMP-B7-20 |
| JV03 swaps V01/0081 (Ena's self-talk) and 0105 (Rin's speech) | Voice ledger | CMP-REL R06 |
| Doc04 l.129 places the daily commuting on Aoi; it is Mei's (V19/s136) (actor blur) | Doc04 §3.5 | CHAR-21 |
| Residual unhedged "agreed" for the contact pause that only Rin reports | V18 §2.4 l.123; CR32 | CMP-B6-15 |

### 3.10 Governance gaps

| Gap | Evidence | Disposition |
|---|---|---|
| Given names used before page disclosure in prospective readings | Ena (恵那, first page-attested V04/0039) and Sakura (桜, V07/0012) are named throughout the V01–V06 readings and CP03–CP06; 美波 (attested only in the V15/0034 chapter title) appears in V09 §14, CP09 §18.5, V10 §14.6, the V11–V12 freezes and V14 §3.7; "Nagisaen" is imported (ER-021); V05 says "Shizuoka" where the pages give only 浜松, 磐田 and 掛川. 咲 is page-attested at V08/0045, so its V10 use is an attribution error (ER-038), not a name leak | OPEN. Frozen readings stay unchanged; current syntheses should mark the disclosure point when citing V01–V06 acts (CMP-B1-23; CMP-B2-29; CMP-B3 prospective item 2; CMP-B5 P-02) |
| Disclaimers that themselves disclose later identity knowledge; boundary over-correction that suppresses in-boundary evidence | V02 §2.7 l.561, §2.8 l.673; V03 omits V03/0028; V18 §3 understates V16/s051 and V18/s049 | OPEN (CMP-B1; CMP-B6) |
| PRIMARY_VERIFIED rows that fail on the page | E04-06, CS89, CM130, RS90 (ER-017); E11-02, CM19 (ER-041); E13-04, RS24 (ER-051); E19-01, CS78, CM102 (ER-056); E19-14, RS85, CM126 (ER-061); E19-18, CS84, CM125 (ER-062); CM105 (ER-057); JV06, JV08 (ER-014); JV17 (ER-041); JV18 (ER-047); JV59 (ER-057) | Corrected through Part 4, CR57–CR129 and the sentence repairs; see Part 5.3 |
| Correction-layer statements no longer true for current use | Repair audit l.104 ("no additional identity defect is asserted") and l.118 ("no unresolved attribution conflict"); locator ledger l.392 (resolved conflicts listed as ER-001–006); Map l.326 ("No disputed attribution is asserted…") | The historical statements are preserved; current use is routed through this record by the map overlay |
| Inspection windows missed the error pages, and some in-window checks certified errors | 9 of 11 B3 errors lie outside every logged window; V08/0059 and V09/0153 were inside windows and missed; E01-02's window covers the ER-008 and ER-009 pages; E11-02's window covers and certifies ER-041; E12-03 is right but unpropagated; the V19 root sample of 23 originals omitted the ch.105 opening, where five of the nine V19 errors sit; CP12 §26 routes at least seven misattributed locators; CP09 §30 routes V09/0025 as a high-value anchor | OPEN: anchor-level image check of every routing anchor before high-consequence reuse (Part 5.4) |
| ANALYSIS_EXTRACTED rows that span uncorrected errors | E09-01, E10-04, E11-03, E13-01, E14-05. Of the 22 extracted rows, 16 are supported, 4 narrowed (E05-03, E11-01, E12-01, E14-05) and 2 contradicted (E09-01, E13-01) (CMP-LEDGER §A table). E13-02 is supported but incomplete: it omits the V13/0049–0050 recall (L12). CMP-LEDGER's prose summary gives 15 because it omits E13-02; this row repeated that error until 2026-11-29 | CR83, CR90, CR99, CR105, CR116; others OPEN |
| No §5.5.1 qualification record exists for any character | CHAR-33 | OPEN; due before Documents 07–11 (Part 6.3) |
| The global registry holds a CANDIDATE tier-D Rin record built from Doc02 alone | CHAR-34 | Report only; no registry edit |
| CR03 widens a V12 disposition against CP12; the CP15 entering freeze recovered accepted analysis without a source reread, so E14-05's error entered V16 | CMP-B4 R10; CMP-B5 regression table | OPEN (comparator-only) |

### 3.11 No substantive change — preserved findings

These V1 findings stand after comparison with the Stage A record and the comparators' checks. PRESERVE. Agreement is not independent confirmation where the agents' instructions stated a similar rule or supplied the theme to test. This includes items 1, 2, 5, 8 and 9 (Part 1.5).

1. Chosen solitude is positive and compatible with companionship; there is no cure narrative (CR01, CR19, CR47; blind TH1, BA-134).
2. Romance is unsupported (CR12, CR22, CR46, CR53; blind BA-135).
3. Rin's V03 refusal and reconsideration: 「考えとく」 reopens; it does not accept (CMP-B1-21; E03-01/02). ER-014 corrects only its channel and recipient in the voice layer.
4. The V04–V06 interpretive architecture: repertoire expansion, chosen 寂しさ, supported autonomy, low-shame correction (CMP-B2 net assessment).
5. Competence is domain-specific, shared and fallible (CR04 apart from its E11-02 citation; CR13, CR18, CR28, CR34, CR41; blind TH2).
6. Modular travel is narrowed to deliberately designed trips (CR41, CR43).
7. V16–V18 contain no V1 factual error in event, actor, speech or outcome (CMP-B6; Stage C). CR38's three corrections are accurate; ER-001 is propagated.
8. Ordinary flourishing stays HOLD (blind: weak).
9. Landscape is not given symbolic meaning (blind BA-142; no visual-form agent found a symbolic gloss).
10. Voice is action addressed to somebody; politeness follows age and role (Doc10 thesis, supported).
11. Non-escalation is a distinct-observation thesis (Doc12), though mis-weighted (Part 3.5).
12. Recoverability is narrowed to resource-dependent, partial revised activity (CR39, CR48).
13. Formal promotion and literal V12 firewood transfer remain OPEN through V19.
14. Nadeshiko's V07 debrief goes to Aoi (CR56).
15. The V09 return affect: a little loneliness held inside liking the feeling (E09-02).
16. Family riding history (E08-07); Rin's licence is considered only (CR35, CR44).
17. Every blind-error row in 3.4: V1 stands.

### 3.12 Comparator elements rejected or narrowed by Stage C — not to be published as stated

- **L04 and CHAR-08:** "Rin states the site-closure rationale" at V13/0018 is wrong. The rationale carries the chibi of the capped, long-haired van camper; Rin's only line there is 「そうなんですか?」.
- **R06:** the proposed DOWNGRADE of Aoi's V01 "interpreter of preferences" baseline is not established. V01/0166 concerns place, and Aoi does announce Kirigamine from the feed.
- **R08:** "verbally high-affect rests on a sob" is wrong; V01/0022 has several high-affect lines of Nadeshiko's.
- **R13:** upheld at MEDIUM only; the soup-maker rests on the address 志摩さん and the staging.
- **R21:** the blind record left the scooter point OPEN; it did not grade it PROBABLE.
- **R25:** the comparator's doubt about Aoi is settled; she stays behind at V07/0152.
- **R27:** "Rin initiates" overstates. Ena convenes the chat and Rin calls Chiaki the 「言い出しっぺ」.
- **R28:** the proposed trim of V08 l.636 (Toba coordinates the itinerary) is rejected; V08/0005 supports it.
- **R42:** "Aoi does not speak" is true of V10/0068 only; she comments at 0069.
- **R45:** re-attributing the dawn speech to Nadeshiko is PROBABLE only.
- **R47:** V1's joint "came this far" lines are a lesser error than the reversed verdict and the risk style.
- **R51:** "Chikuwa remains a planning factor" is partly defensible.
- **R58:** the comparator understates Aoi's side of the call; the initiative is still the caller's.
- **R66:** only the licence subclass is unstated.
- **R75:** the identity point is a grading issue; V1's description of the s158 window moment is itself accurate.
- **R85:** Doc12 §2 l.39 is loose, not wrong.
- **R90:** Doc02 §6 l.99 ("assist Ayano's first tent setup") is not false.
- **R93:** Doc04 §3.6 l.141 is ambiguous, not wrong.
- **Quotation slips:** "50 sea photos" (the page says nearly 50); L03 truncates Ena's line; L04 splits the 殺し屋 maxim and misquotes Rin's reply; CHAR-08 truncates the closure line.

---

## Part 4 — New errata ER-007 … ER-062

Each erratum covers one source cluster: one scene, or one continuous sequence whose errors share a cause. A repeated error is one erratum, not one per repetition. All 56 errata rest on RECON-REVIEW's page re-inspection on 2026-11-28 (verdict UPHELD unless marked narrower). RECON-COMPOSE opened no page. Frozen readings, checkpoints and the frozen blind record keep their bytes; each erratum governs current use of the affected claims. No later-volume evidence beyond V19 was used. The CR rows proposed for the locator ledger carry the same ER numbers (CR57–CR129); tagged sentence repairs to current mutable artifacts are listed separately with `[corrected 2026-11-28, ER-0nn]`.

Field key: **Source** gives the archive SHA-256 and the 16-hex prefix of the decisive page image's SHA-256 from the audit's per-image index. **Original formulation** quotes the V1 wording at its principal location and lists every verified carrier. **Correction** states what the page shows. **Transition** uses the project vocabulary. **Confidence** is RECON-REVIEW's. **Alternatives** are the readings tested and rejected. Japanese is quoted only where the exact wording is itself at issue.

### ER-007 — V01 arrival story is Rin's recap of Nadeshiko's account (narrower; tier C)

- **Source.** V01 CBZ `decc38731d708147c1bc04916876ef0aa94e862859d5e5e43991260677efb11c`; Ch.1, members 0021–0023; decisive 0022 (image `93d74294a85d1148`).
- **Original formulation.** V01 §2.2 l.148: "At night Nadeshiko runs to Rin in panic. She explains that she recently moved to Yamanashi, cycled out to see Fuji, fell asleep, and then discovered that she had left her phone behind." No other carrier.
- **Correction.** The two balloons stating the move and the cycling trip sit in Rin's panel, and the balloon about falling asleep ends in the restating quotative と with its tail pointing toward Rin's side. Nadeshiko, crying, only sobs there. The drawn arrival story is Rin restating an account Nadeshiko evidently gave off-panel. The forgotten-phone point stands: Rin suggests calling home and Nadeshiko produces a deck of cards instead (0023).
- **Transition.** REVISE speech mode (Nadeshiko's REPORTED account, voiced in Rin's recap). PRESERVE the content, the phone point and l.152 ("verbally and physically high-affect"), which rests on other lines on the same page.
- **Confidence.** HIGH for the narrower formulation; Rin's voicing is PROBABLE-strong (tail and と).
- **Alternatives.** Nadeshiko as live speaker of the arrival lines (rejected: tail, panel placement, quotative). The comparator's side claim that "high-affect" rests on a sob (rejected).
- **Carriers and repairs.** None in current mutable artifacts. CR57. **RID:** R08 (CMP-B1-10).

### ER-008 — V01 hand warmers are Rin's, given in return for the hot pot (tier C)

- **Source.** V01 CBZ `decc38731d708147c1bc04916876ef0aa94e862859d5e5e43991260677efb11c`; Ch.4, 0094–0096; decisive 0095 (image `0ee8aa5258eb9feb`).
- **Original formulation.** V01 §2.5 l.321: "Nadeshiko brings hand warmers and prepares 坦々餃子鍋 / tantan gyoza hot pot." §8 item 3 l.976: "Hand warmers: Nadeshiko brings bodily warmth alongside food." The §19 label at l.1592 names no giver and needs no change.
- **Correction.** Rin offers the stick-on warmers (0094) and tells Nadeshiko to use as many as she likes because Nadeshiko is cooking the hot pot (0095). Nadeshiko brings and cooks the pot and names it as her return for the earlier curry noodles. The page therefore names an exchange in both directions.
- **Transition.** REVISE the giver. PRESERVE Nadeshiko's hot-pot competence. STRENGTHEN reciprocity: the お返し is named on the page (Part 3.5).
- **Confidence.** HIGH.
- **Alternatives.** Nadeshiko as the giver of the warmers (rejected; the frozen blind record makes the opposite error, R05).
- **Carriers and repairs.** None current (E01-03 does not repeat it). CR58. **RID:** R04 (CMP-B1-05).

### ER-009 — V01 sunrise: Nadeshiko's sister wakes her; Rin had said she would be asleep (tier A)

- **Source.** V01 CBZ `decc38731d708147c1bc04916876ef0aa94e862859d5e5e43991260677efb11c`; Ch.4, 0105–0111; decisive 0108 (image `2006074ad9c4c8d8`).
- **Original formulation.** V01 §2.5 l.383: "Later, Nadeshiko wants to wake for sunrise. Rin remembers this and wakes her." Carriers: §4.1 stage table l.741 ("Rin remembers sunrise request / small preference remembered"); V01-E17 l.1548; §19 l.1595; §22 l.1679 ("A sunrise request gets remembered").
- **Correction.** At 0105 Nadeshiko wonders whether she can wake in time and Rin answers that she herself will probably be asleep. At 0107 a dashboard reads AM 5:40 and an alarm wakes the bespectacled driver in the car, Nadeshiko's older sister (named Sakura only from V07/0012). At 0108 the sister wakes Nadeshiko for the sunrise she wanted to see. At 0111 Rin is still in her tent while Nadeshiko watches alone.
- **Transition.** REVISE the actor. REJECT the V01 relationship stage "small preference remembered" and the §22 freeze sentence as Rin evidence. V01's person-specific attentiveness claim keeps V01/0162 (Rin predicting a food souvenir).
- **Confidence.** HIGH.
- **Alternatives.** Rin waking her off-panel (rejected: Rin's stated intention, the sister's explicit waking line, Rin still in her tent).
- **Carriers and repairs.** Frozen only. E01-02's logged PRIMARY_VERIFIED window (0081–0108) covers these pages without catching the error (Part 5.4). CR59. **RID:** R01 (CMP-B1-01).

### ER-010 — V01 Kirigamine: Chiaki explains the place; Aoi reads the feed (tier B)

- **Source.** V01 CBZ `decc38731d708147c1bc04916876ef0aa94e862859d5e5e43991260677efb11c`; Ch.6, 0166 (image `e8f68f806cb11f3f`).
- **Original formulation.** V01 §2.7 l.494: "Aoi identifies the place as a highland near Lake Suwa in Nagano." §3.2 l.683: "By Chapter 6 Aoi also casually interprets Rin's Kirigamine location for the others." Indirect: §20 Aoi row l.1622 ("early mediator/interpreter of preferences").
- **Correction.** Aoi reads the live-camera caption and announces that Rin is at Kirigamine. Nadeshiko asks where that is. Chiaki, in the large panel, explains that it is a highland near Lake Suwa in Nagano and adds that it must be very cold there.
- **Transition.** REVISE the actor at l.494 and l.683. PRESERVE l.1086 (Aoi's own line, quoted correctly). The comparator's proposed DOWNGRADE of Aoi's "interpreter of preferences" baseline is not established; re-check only whether that cell relied on l.683.
- **Confidence.** HIGH.
- **Alternatives.** Aoi as explainer (rejected: chibi icons and the large Chiaki panel).
- **Carriers and repairs.** None current; CS06's extracted "conversational calibration" is the only residue of the Aoi baseline. CR60. **RID:** R06 (CMP-B1-08).

### ER-011 — V02 breakfast: Rin's mother gives the bento; Nadeshiko is absent (tier A)

- **Source.** V02 CBZ `c49747fea5326cc9e18f5b682f0989e1858a1f0efbf56817af4ccb1e505d8fe9`; members 0058–0062; decisive 0061 (image `e36fdefc80aa2c90`).
- **Original formulation.** V02 §2.4 l.296: "A remembered interaction shows Nadeshiko noticing that Rin had skipped or lacked breakfast and giving her food to take." l.300: "Nadeshiko does not only receive food from Rin; she notices a practical need and gives food herself." Carriers: §3.2 #2 l.834–836 ("She becomes a source of practical care — SUPPORTED"); §9.2 l.1335; §15 l.1746 ("breakfast gift"); §16.2 l.1784; §16.4 l.1819; V02-E13 l.1889; §19.6 l.2049 ("school breakfast care"); §22 l.2178; CP03 §7.2 l.550.
- **Correction.** Nadeshiko is not on 0058–0062. At 0060, captioned as that morning, Rin's mother (named 咲 from V08/0045) asks about breakfast and Rin skips it for lack of time. At 0061 the mother hands her a bento and a parcel that arrived for her, and Rin's thought confirms she took it from her mother. At 0062 the parcel is a small grill Rin ordered before her Nagano trip.
- **Transition.** REVISE the actor. DOWNGRADE V02 §3.2 #2: its first half loses all V02 support; its second half (food offered to the neighbouring campers in thanks, 0130–0137) is untouched. Withdraw the "breakfast gift" input to the food-as-care status; reciprocity rests instead on the named お返し chain. Add a V02 datum of maternal care.
- **Confidence.** HIGH.
- **Alternatives.** Nadeshiko off-panel (rejected: the mother is drawn and named in Rin's thought).
- **Carriers and repairs.** Frozen V02 and CP03 §7.2; no current mutable carrier. CR61. **RID:** R02 (CMP-B1-02).

### ER-012 — V02 四尾連湖 night: Rin is the one frightened; no frost reaction (tier B)

- **Source.** V02 CBZ `c49747fea5326cc9e18f5b682f0989e1858a1f0efbf56817af4ccb1e505d8fe9`; members 0145–0152; decisive 0149 (image `e4bc66cadfca0927`).
- **Original formulation.** V02 §2.7 l.595: "Nadeshiko is susceptible to the imagery and later reacts dramatically to an animal silhouette." l.599–601: "Morning frost and seasonal embodiment … The next morning the tent and campsite are visibly cold/frosted, and Nadeshiko reacts bodily to the temperature." Carriers: §13.4 l.1650–1654 ("intensified by Nadeshiko's suggestibility"); V02-E33 l.1909.
- **Correction.** Nadeshiko asks to share Rin's tent and voices fear of the lake's ox ghost; Rin refuses (0145–0146), so "susceptible to the imagery" is half-supported. At night Rin goes to the toilet, screams at a horned silhouette and flees; it is revealed as a hooded, flushed woman (PROBABLE the drunk neighbour). Rin then, PROBABLE, slips into Nadeshiko's tent after having refused to share; the morning shows the two in one tent (0150–0151). No frost and no bodily cold reaction appear on 0148–0152.
- **Transition.** REVISE the frightened actor. REJECT the morning-frost item and V02-E33 at this locator. STRENGTHEN: Rin's fright overturns her own refusal, a comic reversal V1 omits.
- **Confidence.** HIGH; whose tent is PROBABLE.
- **Alternatives.** Nadeshiko as the frightened party (rejected: Rin's hair down and black top, her scream and her line on 0150).
- **Carriers and repairs.** Frozen only. CR62. **RID:** R03 (CMP-B1-03).

### ER-013 — V03 dog photo: Rin sends the photo and the verdict (tier C)

- **Source.** V03 CBZ `246c28ce24844cbefa37e2e3ced82494703a262f89a6e707d366c9d0026d2967`; Ch.15, 0062 (image `171d5a1d186b3f86`).
- **Original formulation.** V03 §2.3 l.262: "Rin sees a fluffy dog and sends Nadeshiko a picture because it resembles her. Nadeshiko replies with a comparison image and `完全に一致`-style gag."
- **Correction.** At 8:26 Rin sends both the photo of a drowsy shaggy dog and the verdict 「完全に一致」, under her own helmet icon. Nadeshiko, waking, replies only 「?」.
- **Transition.** REVISE the author of the verdict. STRENGTHEN l.264 (Rin's person-specific attention on a solo trip).
- **Confidence.** HIGH.
- **Alternatives.** Nadeshiko replying with a comparison (rejected: her only response is the question mark; 0063 has no further message).
- **Carriers and repairs.** None (searched). CR63. **RID:** R07 (CMP-B1-09).

### ER-014 — V03 refusal and reopening both go to Chiaki, by phone then by text (tier A)

- **Source.** V03 CBZ `246c28ce24844cbefa37e2e3ced82494703a262f89a6e707d366c9d0026d2967`; Ch.18, 0147–0151; decisive 0147 (image `d0363cfca7a3c351`) and 0151 (image `d3347b5f73fdfb21`).
- **Original formulation.** Voice ledger JV06 (l.41): "Rin → Chiaki (message) | V03 / 0147.jpg | それは遠慮しとく". JV08 (l.43): "Rin → Ena (message) | V03 / 0151.jpg | 考えとく". Doc10 §4 l.63: "Rin's V03 message refusing Chiaki's invitation and her later reply to Ena are different turns with different recipients." The frozen V03 reading is right (l.501, l.872, V03-E38 l.1948).
- **Correction.** At 0147 Chiaki holds a phone to her ear and Rin's refusal has a jagged phone tail with Rin's chibi: a spoken refusal. At 0149 Rin texts Ena (surnamed 斉藤 on V01–V03 pages; her given name is first page-attested at V04/0039) that Ōgaki invited her and she declined, while Ena texts about different kinds of enjoyment. At 0151, at 20:45, Rin's message that she will think about camping after all arrives on Chiaki's phone, right after Chiaki says to herself that she had wanted to camp with Rin a little. One recipient, two channels.
- **Transition.** REVISE JV06's mode (spoken, not message) and JV08's recipient (Chiaki, not Ena). REVISE the Doc10 §4 sentence. Doc12 §2 l.39 names no recipient and is loose, not wrong. CR01's theme carry is unaffected.
- **Confidence.** HIGH.
- **Alternatives.** A message refusal and a reply to Ena (rejected: phone drawn, jagged tail, the 20:45 message on Chiaki's screen).
- **Carriers and repairs.** Mutable layers only: JV06, JV08 and Doc10 §4 (sentence repairs). CR64. **RID:** R85 (CMP-REL R03).

### ER-015 — V04/0016: Ena, not Chiaki, answers (tier C)

- **Source.** V04 CBZ `f2c1a70d276d2243828dc7b5d8401f16471a578e507f32259d9e2de0c03dca3c`; Ch.19, 0016 (image `0ea5b83e4ae76a0e`).
- **Original formulation.** V04 §3.2 l.176: "Chiaki answers affirmatively."
- **Correction.** Nadeshiko's remark that it is good Rin decided to come is answered by Ena (black bob, plaid scarf, no glasses); Chiaki is the bespectacled figure in the first panel.
- **Transition.** REVISE the responder. PRESERVE the inference that Rin's decision is reported, not shown, and that her tent is counted.
- **Confidence.** HIGH. **Alternatives.** Chiaki (rejected: no glasses on the answering figure).
- **Carriers and repairs.** None. CR65. **RID:** R09 (CMP-B2-01).

### ER-016 — V04 Toba identification is Nadeshiko's message; Rin assents (tier B)

- **Source.** V04 CBZ `f2c1a70d276d2243828dc7b5d8401f16471a578e507f32259d9e2de0c03dca3c`; members 0013, 0031–0032; decisive 0032 (image `2060cb801b87b06b`).
- **Original formulation.** V04 §3.4 l.220–224: "Nadeshiko stages a photograph so Rin can identify Toba. Rin sees it and immediately replies: 酔っぱらいのお姉さんだ!!!!" Carriers: §26 l.1282 ("Rin's recognition of Toba"); §31 l.1406 ("Rin identifies Toba as the drunk woman from Shibireko").
- **Correction.** The line is a 16:47 message under Nadeshiko's own icon, sent with the photo she staged at 0031 (hood, glasses and bottles drawn with Ena's phone pen). Rin, dozing in the library, reads it and only assents, resolving her own 0013 wondering whom the teacher resembled.
- **Transition.** REVISE: the identification is Nadeshiko's and Rin agrees. PRESERVE its status as a V04-dated retrospective identification.
- **Confidence.** HIGH. **Alternatives.** Rin's reply (rejected: icon and timestamp).
- **Carriers and repairs.** Frozen only. CR66. **RID:** R10 (CMP-B2-02).

### ER-017 — V04 fuel suggestion is PROBABLE Rin, not Chiaki (correction-layer error; tier A)

- **Source.** V04 CBZ `f2c1a70d276d2243828dc7b5d8401f16471a578e507f32259d9e2de0c03dca3c`; Christmas camp, 0115–0116; decisive 0115 (image `46eab1d0643df646`).
- **Original formulation.** Introduced by the 2026-10-24 complement, not the frozen reading (V04 §6.5 l.382–388 names no proposer, correctly). Locator ledger E04-06 (l.290, PRIMARY_VERIFIED): "Chiaki suggests the teacher's fuel". CS89 (l.125): "later suggests the teacher's fuel when gas runs out". CM130 (l.163): "Chiaki suggests Toba's supply". RS90 (l.126): "Chiaki suggests teacher fuel". Doc04 §3.2 l.99: "Chiaki's suggested resource". Doc05 §6 l.149: "Chiaki suggests the teacher's resource".
- **Correction.** The suggestion to use the teacher's burner gas, since it is a CB can, carries a chibi with a Santa hat, tone-shaded straight bangs, half-lidded eyes and no glasses. It matches the hair-down Rin at the left of the 0116 group panel and differs from Ena's solid-black hair and from Chiaki, whose chibi always wears glasses. The proposer is PROBABLE Rin; Ena is not wholly excluded; Chiaki is excluded.
- **Transition.** REVISE (correction-layer regression). Withdraw Chiaki from four PRIMARY_VERIFIED rows and two syntheses. Doc02 §2 may optionally add the suggestion to Rin's errand initiative, keeping "PROBABLE Rin; Ena not excluded".
- **Confidence.** HIGH that it is not Chiaki; PROBABLE for Rin over Ena.
- **Alternatives.** Chiaki (rejected: no glasses); Ena (not wholly excluded; hair tone favours Rin).
- **Carriers and repairs.** E04-06 (CR67); CS89, CM130, RS90, Doc04 l.99, Doc05 l.149 (sentence repairs). **RIDs:** R12 (CMP-B2-05); duplicates R88 (CMP-REL R24), R92 (CHAR-04).

### ER-018 — V04 breakfast is co-produced: Rin makes the miso soup (tier B)

- **Source.** V04 CBZ `f2c1a70d276d2243828dc7b5d8401f16471a578e507f32259d9e2de0c03dca3c`; Ch.23, 0143–0145; decisive 0144 (image `bb610e6564c734b1`).
- **Original formulation.** V04 §7.5 l.526: "She prepares a recognizably Japanese breakfast including rice, grilled salmon, and `野菜と納豆の味噌汁` -- vegetable-and-natto miso soup." Compressions to qualify: §22.4 l.1102–1108 ("another feeds it in the morning"); §31 l.1416; §32 l.1478 ("Nadeshiko executes breakfast").
- **Correction.** Nadeshiko leads the breakfast (grilled salmon in her pan, rice, leftover beef made into 大和煮 with ginger) and directs it. The vegetable-and-natto miso soup is made under her direction by the person Aoi addresses as 志摩さん: Rin, strongly PROBABLE.
- **Transition.** REVISE §7.5; qualify the sole-cook framing elsewhere.
- **Confidence.** MEDIUM (the answering balloons are faceless; the soup-maker rests on the address and the staging).
- **Alternatives.** Nadeshiko cooking the soup (rejected: the direction exchange and the answer to Aoi's question).
- **Carriers and repairs.** Frozen only (Doc03 l.96 is not wrong; it omits the soup). CR68. **RID:** R13 (CMP-B2-08).

### ER-019 — V05 sea: Rin suppresses the shout (tier B)

- **Source.** V05 CBZ `b63502cfa371059182e387b0b8886866b0eac9951f08010405a1ce4432c99e59`; members 0036–0037; decisive 0036 (image `2869cb29dfd3201b`).
- **Original formulation.** V05 §4.1 l.333–338: "Rin reaches the coast and reacts with an unusually overt exclamation: … The moment is funny partly because Rin, normally terse, briefly sounds much closer to Nadeshiko's high-affect mode." Carriers: §25 l.1962 ("Rin's unusually loud sea excitement"); V05-E07 l.2202 ("Rin reacts strongly to reaching the sea").
- **Correction.** The shout panel is retracted on the same page: a caption says Rin was about to shout it and held it back, with Rin's own thought naming Nadeshiko as the model. She then says quietly that the sea is nice and the view is good. Her excitement goes into nearly 50 sea photographs (0037), which she attributes to being from a landlocked prefecture.
- **Transition.** REVISE: the gag is restraint of a Nadeshiko-style outburst, not an outburst. V1's sense that the shout belongs to Nadeshiko's register is borne out by the page's own label. V05-E07 survives reworded as a restrained reaction plus photographs.
- **Confidence.** HIGH. **Alternatives.** Rin utters the shout (rejected: the retraction caption and her closed mouth).
- **Carriers and repairs.** Frozen only. CR69. **RID:** R15 (CMP-B2-12).

### ER-020 — V05 tea-shop rest is Rin's, on her mother's errand; Nadeshiko is working (tier A)

- **Source.** V05 CBZ `b63502cfa371059182e387b0b8886866b0eac9951f08010405a1ce4432c99e59`; members 0038–0043; decisive 0043 (image `458fcc08ad692029`).
- **Original formulation.** V05 §4.2 l.344–360: "Nadeshiko's parallel leisure remains materially different. Nadeshiko spends time at a tea shop/café during her own holiday period, buys recommended tea, relaxes, and reaches the comic state …". Carriers: §25 l.1961; V05-E08 l.2203 ("Nadeshiko relaxes at tea shop and wonders about Rin"). Actor-neutral §9.6 l.1119 and §21.2 l.1733–1740 survive.
- **Correction.** On her own coastal trip Rin runs her mother's errand to the たかくら tea shop in 掛川 (her mother asked her to buy tea; a phone call settles the amount). The clerk is the hiker who gave Rin hōjicha at 夜叉神峠 in V03, and Rin thanks her. With extra money from her mother she goes to the second-floor café, eats a matcha tiramisu and green-tea set, and under her own chibi says she cannot move and wants to pitch a tent there. Nadeshiko appears only afterwards, outdoors with mail, finishing a delivery round and wondering where Rin is under dark clouds: she is working, not on holiday at a café.
- **Transition.** REVISE the whole scene's actor. Restore the mother's errand (a Rin–mother care thread) and the V03 clerk link (a recurring weak tie). Withdraw Nadeshiko's "own holiday leisure" here.
- **Confidence.** HIGH. **Alternatives.** Nadeshiko at the café (rejected: the headband-beanie figure, the errand call and the chibi on the tent line are Rin's; Nadeshiko is shown delivering mail).
- **Carriers and repairs.** Frozen only. CR70. **RID:** R16 (CMP-B2-13).

### ER-021 — V05 New Year's Eve site: an unnamed seaside site at 磐田, not "Nagisaen" (tier C)

- **Source.** V05 CBZ `b63502cfa371059182e387b0b8886866b0eac9951f08010405a1ce4432c99e59`; members 0031, 0049–0052; decisive 0049 (image `67fc570a4f0e72c2`).
- **Original formulation.** V05 §4.4 heading l.375 ("Nagisaen: solo camping remains procedural") and l.377: "Rin reaches Nagisaen in the late afternoon of December 31, pays the campsite fee, chooses/uses her site, sets up, and explores the lakeside environment." Carriers: §15.1 l.1427; §22 l.1783; V05-E10 l.2205.
- **Correction.** At 16:00 on 31 December (her phone shows 磐田市) Rin reaches an unnamed, year-round seaside campsite she found online at 0031, pays ¥3,540 for one night on the free site, pitches quickly, notes a public bath within walking distance, and walks to the sea and a lighthouse with Fuji faintly visible. No page in 0031 or 0049–0052 letters a site name, and the surroundings are sea, not lake.
- **Transition.** REVISE the place. REJECT the name "Nagisaen", which appears imported from outside the pages, contrary to the MANGA_INTERNAL rule and to V05 §22's statement that no external guide material was used.
- **Confidence.** HIGH. **Alternatives.** A named lakeside site (rejected: no lettered name; sea and lighthouse drawn).
- **Carriers and repairs.** Frozen only. CR71. **RID:** R17 (CMP-B2-15).

### ER-022 — V05 station: Nadeshiko asks whether Rin waited (tier C)

- **Source.** V05 CBZ `b63502cfa371059182e387b0b8886866b0eac9951f08010405a1ce4432c99e59`; member 0109 (image `494e2675568a05b0`).
- **Original formulation.** V05 §6.7 l.632: "At the station Nadeshiko calls out to Rin. Rin asks whether she waited; Nadeshiko says she has just arrived."
- **Correction.** Nadeshiko, arriving on foot, asks whether Rin waited; Rin, seated by her parked scooter, says she has just arrived; Nadeshiko reacts to the date-cliché exchange.
- **Transition.** REVISE asker and answerer. PRESERVE the point that the reunion is ordinary.
- **Confidence.** HIGH. **Alternatives.** None material.
- **Carriers and repairs.** Frozen only. CR72. **RID:** R18 (CMP-B2-19).

### ER-023 — V05 Lake Hamana lookout is Nadeshiko's idea and place (tier A)

- **Source.** V05 CBZ `b63502cfa371059182e387b0b8886866b0eac9951f08010405a1ce4432c99e59`; Ch.28, 0135–0142; decisive 0135 (image `f447eff75e8f3e91`) and 0138 (image `d93a73342e0c10bb`).
- **Original formulation.** V05 §7.11 l.816: "At night Ayano shows Rin and Nadeshiko a viewpoint over Lake Hamana and points out visible areas/lights", with its bullet "Ayano brings local childhood/place knowledge". Carriers: V05-E29 l.2224 ("Ayano supplies local night-view knowledge"); §12 l.1290; §19.2 l.1663 ("Ayano contributes: local knowledge"); §32 l.2273; CP06 §15.7 l.1250 ("local Lake Hamana knowledge").
- **Correction.** At 0135 Nadeshiko (open-mouthed, light-haired; the tail is hers) invites Ayano to the lookout after work, and Ayano asks "the lookout?". At 0138 Nadeshiko says she loves the view of the lake from there and used to cycle there often. At 0139 Ayano says she rarely came because it tired her. The landmark-naming lines are tailless, so their speaker is UNCERTAIN. Ayano's own contribution is her 0142 admission that she had thought winter camping absurd and now understands it a little.
- **Transition.** REVISE initiative and place knowledge to Nadeshiko. REJECT Ayano's "local Lake Hamana knowledge" trait at the V05–V06 boundary unless another page supports it.
- **Confidence.** HIGH. **Alternatives.** Ayano as guide (rejected: invitation tail, Nadeshiko's ownership of the view, Ayano's own statement).
- **Carriers and repairs.** Frozen V05 and CP06. CR73; composite Ayano baseline CR100. **RID:** R19 (CMP-B2-21).

### ER-024 — V06 hexagon tarp is Chiaki's purchase (tier B)

- **Source.** V06 CBZ `ecbf52418229e3ea710c3fc4a12c8ea3506879414c0f77e12cc0939f345892c2`; Ch.29, 0008–0010; decisive 0008 (image `7b1a833d7b51251d`).
- **Original formulation.** V06 §2.1 l.238: "…Nadeshiko's earlier statement that she would work in order to buy camping gear has now produced an actual object…"; l.240: "Nadeshiko has acquired a tarp." Carriers: Ch.29 freeze l.295 ("Nadeshiko's tarp requires setup knowledge"); V06-E002 l.1957; V06-E013 l.1968 (tarp link only). §7.2 l.1189 is actor-neutral.
- **Correction.** Chiaki (glasses) brandishes the ¥6,000 hexagon tarp she bought because the Christmas camp made her want one; Aoi and Nadeshiko react. At the site Chiaki finds she left the poles at home, ties one end to a tree and makes Nadeshiko the other pole.
- **Transition.** REVISE the owner. Withdraw the tarp from Nadeshiko's wage → purchase chain, which still stands on the Caribou visit (0024–0028) and her own lamp purchase (V06/0046, Part 3.5). Add the episode to Chiaki's record of enthusiasm ahead of checking.
- **Confidence.** HIGH. **Alternatives.** Nadeshiko's tarp (rejected: Chiaki's purchase statement and reason).
- **Carriers and repairs.** Frozen only. CR74. **RID:** R20 (CMP-B2-22).

### ER-025 — V07 opening: Ena credits Rin for alerting Toba; Rin only deflects (tier B)

- **Source.** V07 CBZ `81ebb21630205536d3db86ae4f67aa739dd8835f9ead59bc182ba4b78f1ea6c6`; Ch.35, 0005–0006; decisive 0006 (image `a22a1321ad584be5`).
- **Original formulation.** V07 §2.1 l.214: "Rin explains that Toba and the Iida family helped the club at Lake Yamanaka. Nadeshiko understands that Rin contacted Toba because she was worried."
- **Correction.** Ena (black-bob icon) reports the 山中湖 photos, names the 飯田 father and daughter who helped them, and says it was thanks to Rin worrying and telling the teacher. Nadeshiko spots Toba in the photos and recalls that Rin once helped her at 本栖湖. Rin's only line tells Nadeshiko not to bow to her.
- **Transition.** REVISE the explainer. Ena states the credit; Rin deflects. This fits V1's own point (V07 §14.10) that Rin's care is behaviourally legible rather than verbally self-authored better than l.214 does.
- **Confidence.** HIGH. **Alternatives.** Rin explaining (rejected: icons; Rin's single line).
- **Carriers and repairs.** Frozen only (searched). CR75. **RID:** R23 (CMP-B3 C03).

### ER-026 — V07 the figure who notices the silence and escalates is Rin, not Sakura (tier A)

- **Source.** V07 CBZ `81ebb21630205536d3db86ae4f67aa739dd8835f9ead59bc182ba4b78f1ea6c6`; Ch.38, 0098–0103; decisive 0101 (image `f7920c03059d57e3`).
- **Original formulation.** V07 §2.4 l.441–447: "Sakura notices that Nadeshiko's photos have stopped arriving and that a sent message remains unread. She tries calling and cannot connect. … Sakura initially reasons that Nadeshiko may simply be in an area without signal. After waiting, concern becomes action." Carriers: l.164 ("Sakura notices her messages have stopped"); l.435 and §13.4 l.1496 (Sakura learns of road disruption and landslide repair); l.476; l.598; §7.4 l.1261 ("Rin and Sakura both wait and reason before acting"); §8.3 seven-stage sequence (l.1289 ff.); l.913 (Sakura "monitors, waits, investigates, then acts"); V07-E06 l.1976.
- **Correction.** The figure at 0101–0102 (long hair down after a bath, no glasses, black top, in a massage chair) is Rin. She bathes at 雨畑 (0098), asks the staff about the closed forest road wearing her plaid-scarf down jacket (0099–0100), and rides off in the same outfit (0103). The stopped photos, the unread message, the failed call and the conclusion that it is probably just no signal are Rin's. Sakura's noticing and reasoning are not drawn; she next appears arriving at the campsite (0119). Her motive is inferable (her V07/0066 worry and the watch app installed at 0032), not shown.
- **Transition.** REVISE the actor in every carrier. REJECT the two-person "both wait and reason" escalation model (§7.4, §8.3), Sakura's care-style freeze (l.913) and her road-knowledge line (l.435, §13.4). The noticing and escalation are Rin's alone; Sakura's arrival is shown, her reasoning is not.
- **Confidence.** HIGH. **Alternatives.** Sakura in the massage chair (rejected: hair, no glasses, clothing continuity with 0098–0103).
- **Carriers and repairs.** Frozen only; E07-02 ("Rin and Sakura independently check") stays accurate because its window begins at 0103. CR76. **RID:** R24 (CMP-B3 C08).

### ER-027 — V07 free firewood: Chiaki and Toba miss it by timing; no wood is obtained (tier B)

- **Source.** V07 CBZ `81ebb21630205536d3db86ae4f67aa739dd8835f9ead59bc182ba4b78f1ea6c6`; Ch.40, 0150–0158; decisive 0155 (image `fe28bbdb7857ecfc`).
- **Original formulation.** V07 §2.6 l.653–657: "Information mistakes remain low-stakes and correctable. Chiaki and Aoi initially misunderstand where the wood is located and have to correct their interpretation of the site/instructions. … A location misunderstanding about free wood can still be fixed through information-seeking." Carriers: §16.5 l.1676; Chiaki freeze l.933; l.927 ("ordinary planning mistakes that can be corrected cheaply"); §11.2 l.1406 ("The firewood only becomes usable because Chiaki finds the information").
- **Correction.** Chiaki leaves by car with Toba while Aoi and Nadeshiko stay behind (0152). They reach the riverbank site that the map indicates, on the date the website gives (0153). Chiaki's phone call reveals that the free distribution near 落居駅 ended after only three hours (0155). No wood is obtained in V07.
- **Transition.** REVISE actors (Chiaki and Toba), cause (timing with correct information, not a misreading of place) and outcome (not recovered on the page).
- **Confidence.** HIGH. **Alternatives.** Aoi present (settled at 0152).
- **Carriers and repairs.** Frozen only. CR77. **RID:** R25 (CMP-B3 C13).

### ER-028 — V08 gift chat: Rin proposes tableware and does the budget (narrower; tier B)

- **Source.** V08 CBZ `7be122c49a2d95ccb3255139ad8fdd1d57dd0d1e9d5caaee4991a157bcf03d38`; Ch.41, 0020–0022; decisive 0021 (image `9e8300a318198511`) and 0022 (image `5154fecba25e29cd`).
- **Original formulation.** V08 §3.4 l.676–677 lists among Chiaki's deltas "secret gift coordination; budget calculation". §21 Chiaki seed l.1658: "gift/budget organizer". V08 §2.1 l.192–197 is speaker-neutral and correct.
- **Correction.** In the 22:05–22:19 chat Ena opens the thread and asks what Rin has in mind. Rin rules out chairs and tables as expensive and already owned, proposes tableware, and computes ¥2,000 each for two items at ¥6,000. Chiaki names the bowl she saw at the 富士吉田 Caribou, declares it decided and buys it. Rin calls Chiaki the one who first proposed a gift.
- **Transition.** REVISE (narrow). Move the tableware proposal and the budget arithmetic to Rin. Chiaki's "secret gift coordination" survives as originator and purchaser. This adds a Rin-initiative datum to V08.
- **Confidence.** HIGH. **Alternatives.** "Rin initiates the gift" (rejected as an overstatement by Stage C).
- **Carriers and repairs.** Frozen only. CR78. **RID:** R27 (CMP-B3 C16).

### ER-029 — V08 trip themes are announced by Chiaki; the geopark idea is Akari's (tier B)

- **Source.** V08 CBZ `7be122c49a2d95ccb3255139ad8fdd1d57dd0d1e9d5caaee4991a157bcf03d38`; Ch.41 0005 and Ch.43 0059; decisive 0059 (image `2112e0ba4be949b2`).
- **Original formulation.** V08 §2.3 l.280: "Toba articulates the trip's main focus as visiting Izu geopark locations and eating Izu ingredients at camp."
- **Correction.** Chiaki (glasses-and-beanie icon; Toba wears no glasses) announces the two main themes. Ena and Akari then credit the geopark idea to Akari's guidebook. V08 §3.3 l.636 (Toba coordinates the itinerary while soliciting student preferences) stands on V08/0005.
- **Transition.** REVISE the speaker; PRESERVE l.636.
- **Confidence.** HIGH. **Alternatives.** Toba (rejected: icon). The comparator's proposed trim of l.636 (rejected by Stage C).
- **Carriers and repairs.** Frozen only. CR79. **RID:** R28 (CMP-B3 C18).

### ER-030 — V08 beach ban follows the landowner's wish (tier C)

- **Source.** V08 CBZ `7be122c49a2d95ccb3255139ad8fdd1d57dd0d1e9d5caaee4991a157bcf03d38`; Ch.44, 0105–0108; decisive 0106 (image `b452c70ed76a3dad`).
- **Original formulation.** V08 §1 l.133: "At the site, however, she learns that local residents' wishes led to winter camping being prohibited as well." §2.4 l.357: "…following local residents' wishes, winter camping had also become prohibited." Dependent wording: V08 l.1305; §22 no.13 l.1802 ("Local residents are unreasonable…"); V09 l.860 ("double-check local office and residents"); V09 §23.2 l.1708 ("resident preferences").
- **Correction.** Toba knew the prefectural summer ban and had confirmed with the city office that winter camping was acceptable. The site attendant says camping is prohibited there and that some years ago the ban was extended to winter at the landowner's wish. No residents are mentioned on 0105–0108.
- **Transition.** REVISE the cause to the landowner's wish. PRESERVE V1's point that verification failed anyway.
- **Confidence.** HIGH. **Alternatives.** Residents' wishes (rejected: the attendant's words).
- **Carriers and repairs.** Frozen only. CR80. **RID:** R29 (CMP-B3 C19).

### ER-031 — V08 Toba drinks real beer; a paid designated driver follows (tier B)

- **Source.** V08 CBZ `7be122c49a2d95ccb3255139ad8fdd1d57dd0d1e9d5caaee4991a157bcf03d38`; Ch.46, 0154–0156; decisive 0155 (image `4fccdd4459cbdccf`) and 0156 (image `6e5d1b990f92f787`).
- **Original formulation.** V08 §2.6 l.455–457: "Toba's abstinence remains comic but behaviorally real. The volume continues the running alcohol material around Toba, including her abstinence count and nonalcoholic/beer-like drink gag."
- **Correction.** After Chiaki praises milk coffee after a bath, Toba echoes her, drinks from a can lettered as a draft beer with an alcohol mark, and then says "ah". The van then leaves driven by a local designated-driver service, Toba pays, and a footnote advises using taxis or designated drivers after drinking. The drink is real and apparently inadvertent (PROBABLE, from the echo followed by her "ah").
- **Transition.** REVISE: a real drink answered by a paid service, not a non-alcohol gag. The correction gives CP09 §11.4 ("If she must drive, drinking is constrained") a concrete V08 datum.
- **Confidence.** HIGH; inadvertence PROBABLE. **Alternatives.** A beer-like soft drink (rejected: can lettering, mark, service and footnote). V09/0080 not re-inspected.
- **Carriers and repairs.** Frozen only. CR81. **RID:** R30 (CMP-B3 C21).

### ER-032 — V09 night talk is Ena–Nadeshiko; Rin is absent (tier A; highest consequence)

- **Source.** V09 CBZ `e9017f5626fc64725d090f885fdd6f2cd26031b3bdccaae4b936d611c4d4fc3c`; Ch.47 0022–0026 and Ch.48 0043; decisive 0025 (image `306f8ac71953fe2e`), personally re-inspected by the reviewer.
- **Original formulation.** V09 §1 l.115: "The most important direct statement occurs during a quiet campsite conversation between Ena and Rin." l.120–128: "Rin answers: … `色々変わったと思う` … Rin herself believes that meeting the others changed her 'in various ways.'" §2.1 l.185–187 ("The scene then narrows to Ena and Rin. … Rin tells her that Chikuwa is fortunate … Rin answers that meeting everyone changed various things for her as well"). CP09 §1 l.110–114 ("Volume 9 gives direct self-recognition of change. … It proves that Rin herself recognizes change"); CP09 l.175 ("Volume 9 gives Rin and Ena a reflective dyad…"). Further carriers: V09 §3.4 l.298–307; §11.1 l.973; §13.2–13.3 l.1127–1141 ("Ena is also the conversational witness to Rin's change"); §15.2; §16.2 no.1; §24.1 l.1763–1765; §28.1; §29.1; §31 E03; §32; §33; §35; CP09 §3.4 l.284; §4 l.332; §9.3 l.770–776; §18.1 delta 7; §19.3 l.1472–1474; §20.2 l.1538–1542; §21.6 l.1609; §24.4; §30; l.1347 ("role as reflective witness"); l.2136; locator ledger E09-01 l.148 (Rin clause); Doc02 §12 l.222 ("CP09 adds changed self-understanding").
- **Correction.** Only Ena (black bob, no hat) and Nadeshiko (striped beanie with a rectangular tag) are at the shelter; they greet each other by name (0022). Nadeshiko says she heard from her mother that Ena works at a convenience store (0023). Ena states her plan to get a car licence at eighteen so she can take Chikuwa farther (0024). Nadeshiko says Chikuwa is lucky and Ena answers that it is really she who wants to take him (0025). Ena says that since Nadeshiko moved there many things seem to have changed, and Nadeshiko answers that meeting everyone changed her in various ways (0025; written いろいろ, which V1 quotes as 色々). They part at 3:30 (0026), and next day Ena says she talked with Nadeshiko until 3:30 (0043). Rin is absent from 0022–0026.
- **Transition.** REVISE speaker and dyad in every carrier. REJECT the V09 "Rin–Ena reflective dyad" delta (CP09 §9.3, §19.3, §20.2, l.175, l.1347; V09 §13.3, §15.2, §33). DOWNGRADE CP09's "change without self-repudiation (Rin): VERY STRONGLY SUPPORTED" from a direct-evidence claim to a behaviour-based inference: repertoire expansion survives on V07/0137 and V08–V09 behaviour; V05/0097 and 0140 remain separate, hedged Rin anchors. STRENGTHEN by adding an Ena–Nadeshiko dyad (Ena's job learned through Nadeshiko's mother, Ena's licence plan for Chikuwa, the mutual change statements) and Nadeshiko's only explicit statement of her own change, made to Ena.
- **Confidence.** HIGH.
- **Alternatives.** Rin present off-panel, or an ambiguous partner (rejected: named greetings, the beanie tag, Ena's 0043 confirmation). Rin–Ena teasing and advocacy in V07–V08 are not affected but were not re-inspected for this point.
- **Carriers and repairs.** E09-01 (CR83); Doc02 l.222 (sentence repair). CS18 and CM14 cite E09-01 only for the licence and are unaffected. CR82. **RIDs:** R32 (CMP-B3 C24); duplicates R39 (CMP-B3 T2), R79 (CMP-LEDGER L03).

### ER-033 — V09 Rin rejoins the group at lunch, not breakfast (tier C)

- **Source.** V09 CBZ `e9017f5626fc64725d090f885fdd6f2cd26031b3bdccaae4b936d611c4d4fc3c`; Ch.48, 0036, 0043–0047; decisive 0047 (image `b2a134f22153c763`).
- **Original formulation.** V09 §1 l.132: "She visits geospots and a hot spring, then rejoins breakfast." §2.2 l.195: "The group later resumes breakfast and tourism together."
- **Correction.** The 8:15 message about an early solo ride is at 0036 (V1's locator is right) and is read at 0043. The others go back to sleep until Rin returns (0044); the next scene is a 西伊豆 diner (0045); Rin is teased for bathing alone (0046) and tells Toba it is already noon (0047).
- **Transition.** REVISE breakfast to lunch. PRESERVE the modular-travel point.
- **Confidence.** HIGH. **Alternatives.** None material.
- **Carriers and repairs.** Frozen only. CR84. **RID:** R34 (CMP-B3 C26).

### ER-034 — V09 return: Akari asks about loneliness and offers the plush; the split is a 原付 road restriction (tier B)

- **Source.** V09 CBZ `e9017f5626fc64725d090f885fdd6f2cd26031b3bdccaae4b936d611c4d4fc3c`; Ch.52, 0136 (image `5b85f9dabd506f5b`).
- **Original formulation.** V09 §2.6 l.231: "Because a road near Shuzenji is not passable in the same way for the scooter route, Rin chooses to return more slowly on her own (V09/0136). … Nadeshiko asks whether Rin will be lonely alone … Toba even jokingly offers Akari's capybara plush as a passenger before Rin declines." Carriers: §1 l.132 ("the damaged road"); §8.1 l.631 ("The damaged/closed road situation near Shuzenji"); §8.2 l.655 (gives the offer to Akari, inconsistent with l.231); §12.2 l.1061–1074 ("Her question … is especially interesting because Nadeshiko has now personally experienced solo camping"); §19.2 l.1487–1495; CP09 §7.5 l.596–598 (speaker-neutral; framing only).
- **Correction.** Rin says that a moped apparently cannot use the 修善寺道路, so she will ride home slowly alone. The child at the van window (pom-and-earflap knit hat, fur-trimmed hood: Akari) asks whether Rin will not be lonely alone and, holding the plush, offers to lend her capybara toy in Kansai speech. Rin says she is fine and declines. Toba gives only safety advice. Chiaki offers to take over when Rin is tired, and Rin retorts that Chiaki has no licence.
- **Transition.** REVISE both speakers to Akari and the cause to a vehicle-class restriction, not road damage (l.231's "not passable in the same way for the scooter route" is acceptable; l.132 and l.631 are not). REJECT §12.2's inference about Nadeshiko. CP09 §7.5's "others can express concern" stands with Akari as the concerned party.
- **Confidence.** HIGH. **Alternatives.** Nadeshiko asking (rejected: hat, hood and hair clips; Nadeshiko wears a striped tagged beanie).
- **Carriers and repairs.** Frozen only. CR85. **RID:** R37 (CMP-B3 C31).

### ER-035 — V09 trip review: the hot-spring and birthday lines are Nadeshiko's (tier B)

- **Source.** V09 CBZ `e9017f5626fc64725d090f885fdd6f2cd26031b3bdccaae4b936d611c4d4fc3c`; Ch.52, 0152–0154; decisive 0153 (image `13bf145aade553f2`).
- **Original formulation.** V09 §2.6 l.237: "They count roughly twelve geospots and name places, hot springs, and the birthday celebration among the things they enjoyed." §11.5 l.1028–1038 lists "hot springs" and "the birthday celebration" among Rin's goods. §35 l.2355: "But she also remembers the birthday celebration among the things that made the trip good." CP09 §4.3 l.357: "she accepts group celebrations as part of what made the trip good".
- **Correction.** Asked what was best, Rin (dark jacket, striped scarf) names the geospots. The next panel shows one figure from behind in Nadeshiko's white down coat, saying the hot springs were good too and she was glad everyone celebrated her birthday: an honoree's line (the celebrated birthdays are Nadeshiko's and Aoi's, V09/0089). Nadeshiko then says the trip ending is lonely, and Rin answers that they can just go again somewhere.
- **Transition.** REVISE. Withdraw the birthday and hot-spring items from Rin's V09 "expansion" evidence.
- **Confidence.** HIGH; line-level speaker PROBABLE-high on staging and content.
- **Alternatives.** A shared "they" list (l.237 is loose; §11.5, §35 and CP09 §4.3 give it to Rin, which the page does not support).
- **Carriers and repairs.** Frozen only. CR86. **RID:** R33 (CMP-B3 C25).

### ER-036 — V10 sausage: Nadeshiko diagnoses the hand warmth (tier B)

- **Source.** V10 CBZ `b9d2d5e2a04240808dc6dd3c4e9245b3cdbaefe3aad5172eca02d173fef95c19`; Ch.55, 0068–0069; decisive 0068 (image `867988b5c2cfd5aa`).
- **Original formulation.** V10 §2.3 l.227: "Aoi recognizes the missing variable: the warmth of their hands could still heat the mixture during kneading (V10/0068)." §6.4 l.513: "Aoi identifies the overlooked variable—heat transferred from hands during mixing." §14.4 l.876 (Aoi delta): "contributes causal diagnosis to the failed sausage by recognizing heat from hands as the omitted variable".
- **Correction.** Nadeshiko, holding her phone open at a homemade-sausage recipe, reads out the ice instruction; Chiaki admits she skipped the ice because the day was cold; Nadeshiko's chibi gives the diagnosis that the meat warmed from their hands while kneading. At 0069 Nadeshiko also relays the meat/fat explanation; Aoi's only remark is a general comment that temperature control is strict.
- **Transition.** REVISE the diagnosis to Nadeshiko (V10 §14.2); delete the §14.4 Aoi delta.
- **Confidence.** HIGH. **Alternatives.** Aoi as diagnoser (rejected: Aoi has no line on 0068).
- **Carriers and repairs.** Frozen only; E10-03 names no diagnoser. CR87. **RID:** R42 (CMP-B4 C03).

### ER-037 — V10 Oigawa planning: Rin asks whether Nadeshiko will be all right alone (tier B)

- **Source.** V10 CBZ `b9d2d5e2a04240808dc6dd3c4e9245b3cdbaefe3aad5172eca02d173fef95c19`; Ch.56, 0083 (image `4a2d559fe64debc7`).
- **Original formulation.** V10 §1 l.117: "Ayano therefore asks Nadeshiko explicitly whether she will be all right alone until they meet" (the lines are then quoted correctly). Carriers: §2.4 l.253; §3.2 l.341; CP12 §4.2 l.427 ("Ayano asks whether Nadeshiko is comfortable alone"); CP12 §26 0083 row l.1966. CP12 §2.1 l.169 is speaker-neutral.
- **Correction.** Rin's bun-hair icon (the same icon as her other messages on the page) sends both 17:13 messages: the plan to tour 井川 by motorbike first, and the question whether Nadeshiko will be all right alone until then. Ayano's icon supplies the midpoint research (17:12) and the hamburger promise (17:15).
- **Transition.** REVISE the asker. The modular-design point survives with Rin as the asker; Rin's care through calibration is strengthened; Ayano's organizing role stands on the midpoint research.
- **Confidence.** HIGH. **Alternatives.** Ayano (rejected: icon).
- **Carriers and repairs.** Frozen only. CR88; retrieval note on E10-04, CR90. **RID:** R41 (CMP-B4 C02).

### ER-038 — V10 "spoilers" scene is Nadeshiko and Sakura; Rin and her mother are absent (tier A)

- **Source.** V10 CBZ `b9d2d5e2a04240808dc6dd3c4e9245b3cdbaefe3aad5172eca02d173fef95c19`; Ch.56, 0085–0088; decisive 0086 (image `7d27e3ca97e13e03`).
- **Original formulation.** V10 §2.4 l.255–263: "Rin's mother Saki has prior experience in the Oigawa area. She mentions Sumatakyo hot springs and begins to list attractions. Rin stops her: `お母ちゃん待って!!` … What she resists is exhaustive advance consumption of the experience." §10 l.664–666: "Research versus discovery — Rin draws an epistemic boundary … when Saki begins telling Rin about Oigawa attractions and Rin stops her". Carriers: §9.2 l.636–642 (Saki "provides local Oigawa knowledge"); §14.1 l.833; §14.8 l.925–929; §17.5 l.1028–1030; §20 FAM row l.1114; §22 YC-FAM-01 l.1182 ("Saki + grandfather knowledge travels into Rin's current practice"); §23 0085–0086 row l.1209; §27 l.1328; CP12 §2.10 l.272 ("Saki supplies local knowledge"); CP12 §28 Q23 l.2111.
- **Correction.** At the Kagamihara house Nadeshiko talks with her sister Sakura (glasses, topknot), who has been to 大井川 and starts listing places, including 寸又峡 and a footbath café. Nadeshiko stops her, addressing her as big sister, because she wants to be moved when she goes there herself; Sakura teases her. No member of the Shima family is on 0085–0087; Rin's house appears only at the bottom of 0088. V1 misquotes お姉ちゃん as お母ちゃん.
- **Transition.** REVISE the participants. REJECT §10's thesis that Rin draws an epistemic boundary, and the Saki-knowledge parts of §9.2, §14.8, YC-FAM-01 and CP12 §2.10. A Nadeshiko-side reading (preparation versus surprise) may be re-proposed from this page but needs its own test. The pressure-cooker loan on later pages is not challenged. 咲 is page-attested at V08/0045, so this is an attribution error, not a name leak.
- **Confidence.** HIGH. **Alternatives.** Rin and her mother (rejected: designs, address form, setting).
- **Carriers and repairs.** Frozen only; E10-04 (ANALYSIS_EXTRACTED) spans the scene without correcting it (CR90). CR89. **RID:** R40 (CMP-B4 C01).

### ER-039 — V10 special episode follows Rin; a licence is reported; canon status OPEN (tier B)

- **Source.** V10 CBZ `b9d2d5e2a04240808dc6dd3c4e9245b3cdbaefe3aad5172eca02d173fef95c19`; special episode, 0135–0136 (image `8c910b9b71ade7f5`); context V11/0091, V12/0066.
- **Original formulation.** V10 §2.6 l.315: "The volume includes a self-contained special episode following an adult leisure trip involving a 125cc three-wheeled motorcycle … The main volume does not name the protagonist clearly enough to justify importing her into the main character ledger, so this document treats the episode as supplementary material rather than mainline character evidence." §12.4 l.790–792 classifies the protagonist by omission.
- **Correction.** At 0136 a bespectacled man (PROBABLE her father) addresses the girl as リン and explains that her scooter is at its one-year inspection, that the three-wheeler is a loaner, that she recently obtained a 小型二輪 licence, and that at 125cc it can be ridden on her licence; she had planned to camp the next day. At 0135 she is a student-age girl in a school skirt, not an adult. V11/0091 (Rin no longer wants to travel by moped; a wish) and V12/0066 (a recalled remark that she has only just got a licence, type unnamed) extend a vehicle and licence thread V1 does not record.
- **Transition.** REVISE the protagonist's identity and age. Admit the licence only as REPORTED inside an episode whose main-timeline status is OPEN: it first ran in an external magazine (afterword 0179), and V18/s071 and s116 presuppose that Rin lacks a two-wheel licence (R66). No main-line licence fact follows.
- **Confidence.** HIGH for the identity; the licence is a report. **Alternatives.** An unnamed adult (rejected: the name on 0136 and the school skirt on 0135).
- **Carriers and repairs.** Frozen only. CR91. **RID:** R43 (CMP-B4 C04).

### ER-040 — V11 suspension bridge: Rin pushes and gives the verdict; Ayano resists, then holds her to it (tier A)

- **Source.** V11 CBZ `729c013dd93006b0400618245fc0ce2c5e19c8eeaaa7b6661d5460d887912187`; Ch.59, 0043–0054; decisive 0043 (image `c31e05071730ebc0`) and 0054 (image `3bc18788b0c81ef7`).
- **Original formulation.** V11 §2.2 l.269: "After the difficult route and a hot spring, Ayano openly acknowledges fatigue and fear while also saying she is glad they made it to the bridge. Rin agrees." §3.3 l.578–582: "[Ayano] is willing to continue toward difficult suspension bridges. … Current characterization: enthusiastic novice/intermediate rider whose appetite for experience can outrun calibration…". Narrower joint wording: §1 l.153, §2.2 l.246, §6.2 l.780–786, CP12 §8.4 l.746. CP12 §24.3 l.1840 ("willingness to attempt difficult routes", in Ayano's list).
- **Correction.** At 0043 Rin proposes going on to the bridge and argues that, having come this far, not going would be a waste; Ayano resists, saying the bridge can be skipped and that Rin has become reckless. On the bridge (0049) Rin wavers and Ayano holds her to her own plan. In the bath (0053) Rin says it was tiring and scary but worth reaching the bridge, and Ayano agrees (0054).
- **Transition.** REVISE: Rin supplies the push and the retrospective verdict; Ayano first resists, later holds Rin to her plan, then agrees. REVISE Ayano's risk style; the "came this far" momentum is Rin's (consistent with the V18/s152 caption describing Rin as weak to "since we came all this way").
- **Confidence.** HIGH. **Alternatives.** Joint momentum (a lesser error than the reversed verdict and risk style, per Stage C).
- **Carriers and repairs.** Frozen only. CR92; composite CR100. **RID:** R47 (CMP-B4 C13).

### ER-041 — V11 Ayano did not pitch her tent; Rin's line is a retort (tier A)

- **Source.** V11 CBZ `729c013dd93006b0400618245fc0ce2c5e19c8eeaaa7b6661d5460d887912187`; Ch.60, 0078–0079; decisive 0079 (image `d1deb828fa6e2c10`), personally re-inspected by the reviewer.
- **Original formulation.** V11 §1 l.162–166: "When she asks about her simple single-wall tent, Rin does not take over. Rin tells her: `じゃあ自分で立てろよ`. Ayano sets it up successfully (V11/0079). This is a clean local example of support that leaves authorship with the learner." §2.3 l.338–343: "Nadeshiko remarks that even a beginner like Ayano should be able to erect it. … Ayano successfully sets it up." Carriers: §3.2 l.544; §6.6 l.1020; §9.4 l.934 ("The page then validates that expectation"); §11.3; §12.7; §14 row l.1201; §16 #6 l.1118; §18.1; CP12 §2.7 l.236; CP12 §7.2 l.657 ("Ayano struggles with a simple tent … Ayano succeeds"); CP12 §21 #8; CP12 §22 supported-autonomy row; CP12 §26 row l.1978; E11-02 l.156 ("learns tent setup and erects it herself", PRIMARY_VERIFIED); CR04 l.322 (cites E11-02); CM19 l.52 ("she erects the simple tent herself", PRIMARY_VERIFIED); CS22 l.50 ("selects used compact gear and erects her own tent"); JV17 l.52 ("Ayano → friends | 自分で立てるよ | Claims agency for own tent setup"); RS18 (citation only); Doc02 §6 l.101 ("V11 offers a particularly clear positive instance of bounded assistance. … The performed setup belongs to Ayano"); Doc02 §7 l.117 (tail clause); Doc02 §9 l.151; Doc02 R13 l.207; Doc05 §5.1 l.121 ("Ayano's own setup").
- **Correction.** At 0079 Nadeshiko, working at Ayano's single-wall tent, exclaims how easy it is to pitch. Ayano, sitting by the fire, boasts that even a camping beginner like her can pitch it easily. Rin's icon retorts that she should pitch it herself, then. In the "setup complete" panel Rin and Nadeshiko cheer behind the pitched tents while Ayano lies on the grass, arrowed as the person who in the end did nothing. Nadeshiko (PROBABLE) pitched it. V1 also gives Ayano's beginner line to Nadeshiko (l.338). Ayano's used compact gear (0078) stands. The JV17 excerpt 「自分で立てるよ」 appears nowhere on 0079 or elsewhere in V1 (Stage C search): it garbles Rin's imperative and gives it to Ayano.
- **Transition.** REJECT the scene as a supported-autonomy exemplar in the V11 reading, CP12, E11-02, CR04, Doc02 and Doc05. REVISE CS22 and CM19 (the used gear stands; the setup does not). WITHDRAW JV17 (wrong speaker, wording and sense). RS18 needs re-grounding, not rewording. Doc02 §6 l.99 ("assist Ayano's first tent setup") is not false. Comparators suggest V09/0005–0006 (Rin teaches Akari to light a fire) and V11/0063–0067 (Nadeshiko batons alone after Rin's lesson) as replacement grounds; Stage C did not inspect them.
- **Confidence.** HIGH. **Alternatives.** Ayano pitches after the retort (rejected: the "setup complete" panel and its arrow).
- **Carriers and repairs.** E11-02 (CR94), CR04 (CR95); CS22, CM19, JV17, Doc02 l.101, l.117, l.151, l.207, Doc05 l.121 (sentence repairs). CR93; composite CR100. **RIDs:** R46 (CMP-B4 C12); duplicates R86 (CMP-REL R04), R90 (CHAR-01).

### ER-042 — V11 dawn: only two campers are awake; the speech is PROBABLE Nadeshiko's; Rin sleeps (tier A)

- **Source.** V11 CBZ `729c013dd93006b0400618245fc0ce2c5e19c8eeaaa7b6661d5460d887912187`; Ch.61, 0105–0106; decisive 0106 (image `5498e23818247c87`).
- **Original formulation.** V11 §2.4 l.361–372: "The following morning gives Ayano her first clear independent camping preference. Holding a hot drink while dawn gradually brightens the surroundings, she says: … Rin and Nadeshiko respond with recognition rather than surprise (V11/0106)." Carriers: §3.2 l.552 ("Rin agrees with Ayano's dawn preference"); §3.3 l.572 ("a positive camping-morning preference"); §9.5 l.938; §10.3 l.751; §12.1 l.992; §14 row l.1206; §17.9 l.1044; §18.1 l.1344, l.1369; CP12 §3.2 l.376 ("Ayano develops her own morning-camp preference"); CP12 §24.3 l.1842 ("own camping-morning preference"); CP12 §26 0105 row l.1982; CP12 §28 Q7 l.2095.
- **Correction.** Only two campers are awake at the fire: the light-haired beanie-wearer (Nadeshiko) and the long dark-haired one (Ayano). The third, Rin, sleeps in a mummy bag and is photographed while the other two giggle. The 0105 preference balloons have no tail, and the dark-haired figure has her cup at her lips in the first panel, so the speech is PROBABLE Nadeshiko's and the reply ("I get that") PROBABLE Ayano's. V1's three-person version is false under any assignment, and "holding a hot drink" as she speaks tells against Ayano.
- **Transition.** REVISE. DOWNGRADE (withdraw) Ayano's "own camping-morning preference" from the V11 freeze, CP12 §3.2, §24.3 and Q7; the scene cannot ground an Ayano-specific preference. "Rin agrees with Ayano's dawn preference" is false.
- **Confidence.** HIGH for the three-person error; MEDIUM for the re-attribution. **Alternatives.** Ayano as speaker (not established).
- **Carriers and repairs.** Frozen only. CR96; composite CR100. **RID:** R45 (CMP-B4 C11).

### ER-043 — V11 Rin, not Ayano, remarks that Nadeshiko gets along with anyone (tier B)

- **Source.** V11 CBZ `729c013dd93006b0400618245fc0ce2c5e19c8eeaaa7b6661d5460d887912187`; Ch.62, 0119 (image `933e4e0f26cc8d80`); outfit reference 0091.
- **Original formulation.** V11 §1 l.131: "…introduces them to Rin and Ayano. Ayano then says directly:" (the remark follows). Carriers: §2.5 l.387 ("Ayano notices the pattern and says"); §3.1 d2 l.490; §9.1 l.916 ("consistent with Ayano's later explicit characterization"); CP12 §2.3 l.193 ("Ayano's direct characterization"); CP12 §6.2 l.593.
- **Correction.** The remark's tail points to the right-hand walker, in the dark quilted down jacket with a white fur collar that Rin wears at V11/0091; the agreeing "true, true" tails to the long-haired walker in the fur-trimmed parka (Ayano); Nadeshiko demurs. In the next panel Ayano jokes that Nadeshiko is a dog, Rin agrees, and Ayano tells a supermarket anecdote from their early school years.
- **Transition.** REVISE the voice to Rin (strong PROBABLE). The Nadeshiko-specific porosity claim survives, now voiced by Rin; Ayano's contribution is the joke and the anecdote.
- **Confidence.** HIGH. **Alternatives.** Ayano (rejected: tail and outfit).
- **Carriers and repairs.** Frozen only; E11-03 spans the page (CR99). CR97; composite CR100. **RID:** R44 (CMP-B4 C10).

### ER-044 — V11 farewell: the pre-move worry was Nadeshiko's; Ayano gives both reassurances (tier A)

- **Source.** V11 CBZ `729c013dd93006b0400618245fc0ce2c5e19c8eeaaa7b6661d5460d887912187`; Ch.63, 0145–0147; decisive 0145 (image `bdf6875514cf541c`) and 0147 (image `8084d33f3fe4b3f6`).
- **Original formulation.** (a) V11 §2.6 l.404: "As the trip approaches its end, Ayano recalls concern about Nadeshiko's move to Yamanashi. Her earlier worry was that Nadeshiko knew nobody there and might struggle to make friends." §4.3 l.650: "Ayano's retrospective concern about Nadeshiko moving somewhere with no acquaintances reveals old protective awareness." (b) CP12 §18.3 l.1449: "Ayano responds with ordinary future repeatability, and Rin adds mobility-based reassurance." The V11 reading attributes the 0146–0147 lines correctly.
- **Correction.** (a) In the recalled scene the young Nadeshiko says she is looking forward to Yamanashi but is a little lonely because she knows no one there; the young Ayano tells her she will make friends quickly; present Ayano thinks that it came true just as she said. The worry and loneliness were Nadeshiko's; Ayano reassured her, correctly. V1's own quotation of Ayano's "just as I said" contradicts its reading. (b) At 0146 Ayano, on her motorcycle, answers Nadeshiko's question whether they can camp together again by saying any time, since she rides; at 0147 the same helmeted rider says she will ride anywhere if the two call her. Rin has no line on either page.
- **Transition.** REVISE (a) the owner of the worry and (b) the CP12 speaker. V11 §14 l.1210 ("Ayano recognizes Nadeshiko's newer friendships") survives. V11 §5.3 l.745's statement that there is no other 寂しさ statement "equivalent to Rin's V09 compound feeling" holds as scoped, but the recalled loneliness, which is Nadeshiko's, should be recorded.
- **Confidence.** HIGH. **Alternatives.** Ayano's own worry (rejected: who speaks in the recalled panels and Ayano's thought).
- **Carriers and repairs.** Frozen only. CR98; E11-03 retrieval CR99; composite CR100. **RIDs:** R48 (CMP-B4 C16), R49 (CMP-B4 C19).

### ER-045 — V12 Aoi planned the Mizugaki trip and found the site (tier B)

- **Source.** V12 CBZ `e9f6c074dd6309314dfe1d315e1371983ca82bec78337017c0bf29491481cf61`; Ch.65 0031, 0033 and Ch.68 0114; decisive 0114 (image `bd58ac7551cb5378`).
- **Original formulation.** V12 §2.2 l.199: "The trip is motivated partly by Chiaki's newly widened interest in geography after Izu. Later in the arc she explains that looking at a national-park map led her toward the Chichibu-Tama-Kai area and Mizugaki…". l.201: "Chiaki handles much of the route enthusiasm and improvisational planning". Carriers: §3.1 d2 l.355–359; §7.5 l.805–809; §14 0114 row l.1311 ("Chiaki links Izu experience to national-park interest and Mizugaki planning | attention repertoire expansion"); CP12 §3.2 l.380; CP12 §24.4 l.1866 ("increased geographic curiosity after Izu", in Chiaki's list); CP12 §26 0114 row l.1998.
- **Correction.** At 0114 Aoi (beanie, wavy hair, Kansai speech) says the Izu geo-spot tour made her a little curious about national parks, that she was looking at the 秩父多摩甲斐 national-park area on a map app and happened to find this site, and proposes going north as it warms. Chiaki answers that the area is still unknown territory for them and might be good. At 0033 Chiaki says she still does not know the day's destination, and Aoi replies that usually Chiaki plans while the others don't know, so this makes a change. At 0031 the trip itself comes from a late-night social-media impulse of the three.
- **Transition.** REVISE: Aoi planned the trip, drew the national-park interest from Izu and found the site; Chiaki was kept in the dark. Withdraw Chiaki's "attention repertoire expansion" example.
- **Confidence.** HIGH. **Alternatives.** Chiaki (rejected: speaker icon and the 0033 exchange).
- **Carriers and repairs.** Frozen only. CR101. **RID:** R50 (CMP-B4 C21).

### ER-046 — V12 retelling frame: Chikuwa did not go; Nadeshiko was absent; the tomato blame is Ena's (tier B)

- **Source.** V12 CBZ `e9f6c074dd6309314dfe1d315e1371983ca82bec78337017c0bf29491481cf61`; Ch.65 0036 and Ch.69 0150; decisive 0036 (image `6424044dab81edbd`) and 0150 (image `fb4875a17dc37e73`).
- **Original formulation.** (a) V12 §2.2 l.195: "The retrospective begins with Chiaki, Aoi, Ena, and Chikuwa traveling toward the Mizugaki area." l.201: "Ena brings Chikuwa". §3.3 l.406 ("Chikuwa remains a major mobility and planning factor"); §18.1 Ena l.1495. (b) V12 §8.4 l.873–877: "Doing together can itself be the appeal. Near the end, Nadeshiko explains that one activity was chosen because Chiaki said it would be more fun if everyone did it together. This is direct evidence that practical activities can have social utility in addition to instrumental utility." Carriers: §14 0150 row l.1317; CP12 §13.4 l.1161; CP12 §26 0150 row l.2003.
- **Correction.** (a) At 0036 Aoi explains that Ena really wanted to bring Chikuwa that day but March in Yamanashi was still too cold for a chihuahua. Ena asks Chiaki to let her camp with Chikuwa at least in the retelling; Chiaki relents, and an invented second, large white dog (はんぺん) appears in the tale. At 0150 the group asks where Chikuwa went, and Aoi points out that he is asleep in the present-day wipe. (b) 0150 belongs to the retelling (Chiaki, Aoi, Ena); Nadeshiko is not present. Ena notes that two whole bags of tomatoes are left; Aoi says the three of them need not have done the stuff-a-bag offer; Ena (tail confirmed) blames Chiaki for saying it would be more fun with everyone; Chiaki retorts that it was them.
- **Transition.** REVISE Ena's V12 freeze (Chikuwa is not a travelling participant; "planning factor" is partly defensible, since his absence was a weather decision) and the 0150 speaker. DOWNGRADE the "social utility" inference: the line regrets a joint activity in a comic blame exchange. Both corrections strengthen V1's own thesis that a retelling is not an archive.
- **Confidence.** HIGH. **Alternatives.** Chikuwa present (rejected: Aoi's explanation and the wipe); Nadeshiko as speaker (rejected: she is not in the retelling).
- **Carriers and repairs.** Frozen only. CR102. **RIDs:** R51 (CMP-B4 C22), R53 (CMP-B4 C24).

### ER-047 — V12 firewood: the 部活 line and the パワハラ check are Nadeshiko's (tier B)

- **Source.** V12 CBZ `e9f6c074dd6309314dfe1d315e1371983ca82bec78337017c0bf29491481cf61`; Ch.69, 0153–0154; decisive 0154 (image `2fcdb2b7ad20749f`).
- **Original formulation.** V12 §2.6 l.287–292: "Aoi responds at V12/0154: `そうやって代々受け継いで行けたら 何か部活らしいなって` … Chiaki jokes … the others identify that prospect as `パワハラ`." Carriers: §1 l.125 ("Aoi answers that such intergenerational transmission would feel 'club-like'"); §3.2 d3 l.389–396 ("institutional imagination is not only Chiaki's"); §4.3; §11.4 l.1037 ("The others immediately identify…"); §18.1 Aoi l.1491; CP12 §11.1 l.995; CP12 §11.3 l.1012; CP12 §14.4 l.1220; CP12 §24.5 l.1884–1886 ("calibration"); JV18 l.53 ("Aoi → Chiaki | パワハラはだめよ"); Doc04 §3.3 l.107 ("she tells Chiaki `パワハラはだめよ`"); Doc04 §5.1 l.217 ("her junior-labor objection concerns fantasy"); Doc04 §7 l.266 (routes JV18); Doc12 §7 l.99 ("Aoi's objection to imagined compulsory junior labor marks a limit inside a fantasy"). E12-03 (PRIMARY_VERIFIED) already gives the right roles.
- **Correction.** The tail of the line about handing the wood down from year to year feeling like a real club points to Nadeshiko (centre, open mouth); Aoi only assents. After Chiaki's fantasy of making juniors split a thousand logs, Nadeshiko's icon says 「パワハラはだめだよぅ あきちゃん」, using her own address form for Chiaki (Aoi says あき). Aoi adds that it is not even certain juniors will join; Chiaki vows to win club status this year.
- **Transition.** REVISE. Delete Aoi's "institutional imagination" delta and the "the others" wording. Reassign JV18 to Nadeshiko with the exact wording (だめだよぅ, not だめよ). Repair the Doc04 and Doc12 sentences. Optionally add the line to Doc03's Nadeshiko voice samples.
- **Confidence.** HIGH. **Alternatives.** Aoi (rejected: tails, icon and address form).
- **Carriers and repairs.** JV18, Doc04 l.107, l.217, l.266, Doc12 l.99 (sentence repairs). CR103. **RIDs:** R52 (CMP-B4 C23); duplicates R87 (CMP-REL R05), R91 (CHAR-02).

### ER-048 — V13 cleanup: the closure reasoning is the van camper's; knowledge reaches Rin (tier B)

- **Source.** V13 CBZ `0cc621edc83ccf18ec6b0efa4bfbc2754de4613e6a4c0a6b2e6a2969b6a2e941`; Ch.70, 0013–0020; decisive 0018 (image `8c21a162404a74ec`, re-checked with crops by the reviewer) and 0020 (image `2aefbe57d7050226`).
- **Original formulation.** (a) V13 §2.1 l.211–217: "The discussion that follows is one of the volume's most important pieces of direct evidence. Rin points out that an unmanaged, free campsite is especially vulnerable if users abandon waste because closure is an obvious eventual outcome" (both closure balloons then quoted as Rin's). Carriers: §3.1 l.417–421 ("New delta: stewardship and pedagogy"); §7.1 l.690–696 ("Stewardship as competence"); locator l.1086 ("Rin links litter to closure risk"). (b) E13-01 l.162: "Cleanup includes Rin transmitting practical knowledge" (ANALYSIS_EXTRACTED); CM23 l.56: "Rin / cleanup teaching | Shares a specific practical technique"; Doc02 §8 l.141 ("V13's cleanup/teaching sequence"); Map §6 l.302 ("Locally strong evidence exists, especially in V13").
- **Correction.** At 0018 the closure reasoning is spoken by the capped, long-haired camper from the van (小川, strong PROBABLE from the address at V13/0020): her chibi is on the first balloon and the second continues her sentence. Rin's only line on 0018 is a polite "is that so?". Rin's stewardship rests on her own remark that the site has no manager (0015), on bagging other people's rubbish (0016) and on her private recall and wish (0020). At 0019 the bespectacled man (小谷, VERIFIED by address at V13/0013) passes on an acquaintance's maxim about leaving no trace when breaking camp, and Rin finds it easy to understand. At 0020 Rin privately recalls her grandfather's rule to take home everything brought from home. Knowledge reaches Rin; she transmits nothing.
- **Not published.** The comparator claim that Rin states the site-closure rationale (CMP-LEDGER L04; CMP-CHAR CHAR-08) was rejected by Stage C.
- **Transition.** REVISE the closure speaker in the V13 reading. REVISE E13-01 and CM23 to the direction couple → Rin (spoken maxim) and grandfather → Rin (recalled rule). Requalify V13 "campsite stewardship" as local evidence carried by Rin's acts and by maxims she receives.
- **Confidence.** HIGH. **Alternatives.** Rin as speaker (rejected on the reviewer's own crops).
- **Carriers and repairs.** E13-01 (CR105); CM23, Doc02 l.141, Map l.302 (sentence repairs). CR104. **RIDs:** R55 (CMP-B5-02), R80 (CMP-LEDGER L04, corrected direction only); duplicate R94 (CHAR-08).

### ER-049 — V13 Rin's strand: a childhood memory, then a meeting with the sisters (tier A)

- **Source.** V13 CBZ `0cc621edc83ccf18ec6b0efa4bfbc2754de4613e6a4c0a6b2e6a2969b6a2e941`; Ch.72, 0068–0078; decisive 0070 (image `1c73d0d63ce24b56`) and 0078 (image `d5aa5c4ccd538670`); context V14/0005, 0018.
- **Original formulation.** (a) V13 §2.3 l.291: "A particularly useful formal sequence places Rin at a basin overlook while, in parallel, Nadeshiko and Sakura stop their car because the view has become worth pausing for (V13/0069–0070). The women are not on one modular trip." l.293: "This supports configuration flexibility … the manga does not need to reunite them physically for the juxtaposition to matter." Locator l.1098 omits the memory. (b) V13 §2.3 l.295: "Nadeshiko notices a preserved locomotive near the station and sends Rin a message about it (V13/0075). Again, digital exchange adds information to another person's day without collapsing the trips into one event." Carriers: §6 l.649 ("incidental meetings occur without turning the day into one group event"); l.659; §15.2 l.923.
- **Correction.** (a) 0069–0070 interleave Rin at the basin overlook with her own remembered childhood car ride: a small child at the back-seat window, a wavy-haired woman beside her saying the lights increase if you keep looking, and a bespectacled driver proposing to stop and look. The sequence closes on Rin realising that this was the road she travelled then, after her sense at 0068 of having passed it before. V14/0018 confirms a family spring outing from Rin's childhood. The sisters are not on these pages. (b) After Nadeshiko's 16:50 photo message (0075), Rin walks up to the sisters at the locomotive park (0078), saying she thought they would be there. The three continue together through V14 Ch.76 (the temple visit at V14/0005; the night overlook at V14/0018, where Rin explains her family memory). Whether the meeting was arranged is not shown.
- **Transition.** REVISE both: (a) memory, not a parallel trip; (b) the message produces co-presence. Withdraw both as configuration-flexibility examples (CR108). The adults stay unnamed in V13.
- **Confidence.** HIGH. **Alternatives.** The sisters' car at 0069–0070 (rejected: the child and adults are Rin's family memory; no sister is drawn).
- **Carriers and repairs.** Frozen only. CR106; composite CR108. **RIDs:** R56 (CMP-B5-04), R57 (CMP-B5-05).

### ER-050 — V13 Aoi's deliberate surprise visit to Chiaki; the kickstand research is Aoi's (tier A)

- **Source.** V13 CBZ `0cc621edc83ccf18ec6b0efa4bfbc2754de4613e6a4c0a6b2e6a2969b6a2e941`; Ch.74–75, 0127, 0131, 0149–0156; decisive 0150 (image `4d414944b6caf911`) and 0155 (image `a206aa0ef7f33a55`).
- **Original formulation.** V13 §2.6 l.385: "Her route unexpectedly intersects Chiaki's solo-camp day. The two had not planned a joint excursion. Their temporary overlap is produced by geography rather than by a group itinerary (V13/0149–0151). This is strong evidence for configuration flexibility…". §4.4 l.568: "geography produces a temporary shared interval". §2.6 l.387: "Chiaki meanwhile researches the immediate bicycle problem and adapts her newly practiced paracord knowledge…".
- **Correction.** Aoi had messaged at 15:05 that she had an errand and the others would come the next day (0127). At 身延駅 she recalls that Chiaki is camping a day ahead and impulsively decides to ride on to her (0149–0150), then turns up unannounced in the bath at Chiaki's inn, to Chiaki's surprise (0131). This is a deliberate surprise visit: not a pre-planned joint trip, and not geographic chance. The kickstand research is Aoi's (0155); Chiaki's contribution is the paracord brake-hold (0156).
- **Transition.** REVISE the cause of the overlap and the research actor (CR108). RS23 ("Aoi visits, Chiaki provides improvised help") is consistent.
- **Confidence.** HIGH. **Alternatives.** Chance meeting (rejected: Aoi's stated decision at 0149–0150).
- **Carriers and repairs.** Frozen only. CR107; composite CR108. **RID:** R60 (CMP-B5-12).

### ER-051 — Aoi's road bike: the 高山 aunt offers and gives it; V14 misquotes おばちゃん (tier A)

- **Source.** V13 CBZ `0cc621edc83ccf18ec6b0efa4bfbc2754de4613e6a4c0a6b2e6a2969b6a2e941`; Ch.75, 0135–0138, 0159, and the under-jacket 0182 (PARATEXT); decisive 0136 (image `9cc3eb1c9a4dc6fc`) and 0138 (image `2cd3c25478415101`). V14 CBZ `935b42462214b1b599e1aa77a9b239f93a30dd5ae422c8db6f88e246bb4e1ce7`; 0129 (image `d42c44a5a485d49c`).
- **Original formulation.** (a) V13 §2.6 l.371: "Aoi asks about an unused family bicycle because she has begun imagining cycling as another practical/outdoor option." Locator l.1111. (b) V14 §3.1 l.450: "Aoi says the road bike came from her grandmother (`おばあちゃんにロードバイクをもろてから…`, V14/0129). The bike is inherited, but the practice is not predetermined." Carriers: V14 §1 l.155 ("Aoi also explicitly says the road bike came from her grandmother"); l.345; §20 l.1105 ("Aoi's grandmother bike"); locator l.1195; §23.1 l.1216 ("grandmother-linked equipment lineage"); V15 §3.12 l.408; CP15 §3.7 l.332, §17 l.973, §34 l.1661; E13-04 l.165 ("Aoi receives her grandmother's road bike…", PRIMARY_VERIFIED); CR06 l.324 ("inherited-bike"); CR15 l.333 ("V13 Aoi reports father road-cycling experience via grandmother"); RS24 l.52 ("Grandmother / father → Aoi"); Doc04 §3.6 l.141 (ambiguous: "grandmother's menu rationale and bicycle provision").
- **Correction.** (a) A week before 1 April the aunt from 高山 phones, recalls that Aoi has taken up camping, and offers an unused bicycle suited to camping that she can bring on a coming visit; Aoi asks whether it would also do for commuting, privately thinks of camp-food weight gain and cycling to school, and accepts. The initiative is the caller's. (b) The road bike is given by that aunt (0136), a young woman who calls Aoi's father 達雄兄さん (0138); the V13/0182 under-jacket strip (PARATEXT) identifies her as his much-younger cousin. V14/0129 reads おばちゃん (crop: no あ). The father's past as a hardcore road cyclist is the aunt's claim at 0138 (not a racing past), and the father denies it in the 0159 boundary vignette, an unnumbered page after the last story page (0158), as an April-fool fib.
- **Transition.** REVISE the giver and the initiative everywhere; correct the quotation. Replace "inherited" with "gifted". Label the 0159 retraction as a boundary vignette, not Ch.75 story body. Disambiguate Doc04 l.141: the aunt gave the bicycle; the father's V14 instruction and the grandmother's V04 maxim remain separate occasions.
- **Confidence.** HIGH. The cousin relationship rests on PARATEXT only.
- **Alternatives.** The grandmother (rejected: the page reads おばちゃん; the giver is young and calls the father 兄さん).
- **Carriers and repairs.** E13-04 (CR110), CR06 (CR111), CR15 (CR112); RS24, Doc04 l.141 (sentence repairs). CR109. **RIDs:** R58 (CMP-B5-09), R59 (CMP-B5-10); duplicates R77 (CMP-LEDGER L01), R89 (CMP-REL R25), R93 (CHAR-05).

### ER-052 — V14 Saratoga Cooler: Chiaki offers it to Rin (tier B)

- **Source.** V14 CBZ `935b42462214b1b599e1aa77a9b239f93a30dd5ae422c8db6f88e246bb4e1ce7`; Ch.77, 0039–0040; decisive 0040 (image `739f9f7d8eec0873`).
- **Original formulation.** V14 §2.2 l.203: "Chiaki describes a quiet site with some blossoms and a good hot spring; Rin describes her own sparse blossom site and local meal." l.205: "Rin also says she had a Saratoga Cooler while viewing blossoms and promises to make one for Chiaki the next day because ingredients remain". Carriers: §12 l.879 ("future reciprocity: Rin promising Chiaki a drink"); locator l.1176 ("Rin promises Saratoga Cooler"). CP15 §20 l.1065 is generic and survives with the direction reversed.
- **Correction.** At 0040 Chiaki's icon says she drank a Saratoga Cooler (ginger ale with lime) while viewing blossoms and offers to make one tomorrow since ingredients remain; Rin, on her way home, asks what that is and says she will look forward to it. At 0039 the report of a few blossoms, a nice spot and a good hot spring is Rin's, about her own camp; Chiaki reports many blossoms and an empty hidden-gem site.
- **Transition.** REVISE the direction of the offer (Chiaki → Rin) and the hot-spring praise (Rin's).
- **Confidence.** HIGH. **Alternatives.** Rin's offer (rejected: icons; Rin's question).
- **Carriers and repairs.** Frozen only. CR113. **RID:** R61 (CMP-B5-15).

### ER-053 — V14 Caribou poster: Rin notices it; Ema is absent (tier B)

- **Source.** V14 CBZ `935b42462214b1b599e1aa77a9b239f93a30dd5ae422c8db6f88e246bb4e1ce7`; Ch.79–80, 0104, 0125–0127, 0132; decisive 0127 (image `1249b8a3d1f960c5`).
- **Original formulation.** V14 §2.5 l.325: "Ema sees a Caribou recruitment notice and later takes the job (V14/0127, 0132)." Locator l.1192: "Ema sees Caribou job notice". §2.4 l.317 ("Permission is granted") is actorless and is an omission only.
- **Correction.** The recruitment poster at the Caribou 身延 shop is noticed by Rin while she is shopping with Nadeshiko (0125–0127); Ema is not present. Ema later works there (0132, name badge), and Rin is glad the hiring came in time, which implies but does not show that Rin passed the notice on. At 0104 the bun-haired library monitor who sets the quiet-use condition for Ema is Rin (identity via V15/0159).
- **Transition.** REVISE the actor. Add a Rin–Ema relation from V14 (library and job lead).
- **Confidence.** HIGH. **Alternatives.** Ema seeing the poster (rejected: she is not on 0125–0127).
- **Carriers and repairs.** Frozen only. CR114. **RID:** R62 (CMP-B5-17).

### ER-054 — V14 cycling departure: Chiaki brings the energy bars and rides with Toba; Ema is absent (tier A)

- **Source.** V14 CBZ `935b42462214b1b599e1aa77a9b239f93a30dd5ae422c8db6f88e246bb4e1ce7`; Ch.81, 0138, 0156–0158; decisive 0157 (image `ab2f38a28c481acf`); context V15/0018.
- **Original formulation.** V14 §1 l.118: "…and participates in the cycling-camp departure by providing portable food while traveling separately in Toba's car." §2.6 l.408–422: "Immediately before departure, Ema remembers advice from work that long-distance cyclists need water and nutrition. She has brought portable food as backup … Ema then says she will go in the teacher's car … Ema warns them about cars". Carriers: §1 l.138; §3.3 l.502; §7.2 l.717; §8.5; §12 l.883; §21.2 l.1124; locator l.1206–1207; freeze l.1328 ("Ema enters the same outdoor ecosystem through the library, Caribou, and support logistics"); V15 §1; V15 §12 (l.364, l.1182); CP15 §1 l.193, l.235, l.485, §14 l.863, §29.7, §34 l.1667; E14-05 l.170 ("Costs and portable food knowledge matter to the developing plan; Ema contributes without demonstrated camping participation", ANALYSIS_EXTRACTED); CR11 l.329; CM29 l.62 ("Ema / food and work knowledge | Portable food information enters from a non-camping route"); the CP15 entering-freeze Ema row in the execution record.
- **Correction.** At the pre-dawn departure Chiaki (glasses; she lives nearby and has come to see them off) hands Aoi and Mei two boxes of energy bars, saying that long-distance cycling needs water and nutrition. Mei says she forgot portable food and thanks her senior; Chiaki says she will go in the teacher's car and calls after them to watch for cars. Ema appears on none of 0156–0158; the 0138 participant list names four (Mei, Aoi, Toba, Chiaki); V15/0018 has only Chiaki and Toba in the car. Ema's V14 work knowledge concerns gear prices from her shop job (V14/0149; comparator-only).
- **Transition.** REVISE the actors. WITHDRAW Ema's trip participation, the "work knowledge → care" chain and "support logistics" from V14, V15, CP15, the entering freeze, E14-05, CR11 and CM29. Ema's non-member route survives on the library, the Caribou job and her V15 talk with Rin. The modular case survives without Ema.
- **Confidence.** HIGH. **Alternatives.** Ema speaking Chiaki's lines (rejected: glasses, address forms, absence from the participant list and the car). Ema's work talk at 0147–0149 was not re-inspected.
- **Carriers and repairs.** E14-05 (CR116), CR11 (CR117); CM29 (sentence repair); the execution record's entering-freeze row is a historical record and is routed by the overlay, not edited. CR115. **RID:** R63 (CMP-B5-20).

### ER-055 — V15 day one: the riders give up 9 km short and Toba fetches them (tier B)

- **Source.** V15 CBZ `ca425887506860398242d09cc9eb21ddde3dec60fa9dd4db55bdc40dee9860cd`; Ch.84–86, 0073–0078, 0119–0123; decisive 0076 (image `1c88f4d754eb40fd`) and 0078 (image `d3380cb92f18f3f0`).
- **Original formulation.** V15 §1 l.96: "The support vehicle remains available throughout and is ultimately used to recover the cyclists after the endpoint of their ride." §2.3 l.236–238: "The hot-spring stop is particularly useful evidence. Recovery does not merely restore a numerical stamina meter… By the end of the chapter, the cycling module and support module reconverge at camp." §2.5 l.268: "After the cyclists reach their limit/goal area, the support arrangement becomes concrete rather than hypothetical." Locators l.970–980 (l.970 "hot-spring recovery during cycling module"; l.971 "modules reconverge at camp"; l.978–979).
- **Correction.** On day one Aoi and Mei reach a hot spring with 9 km of climbing left (0073), plan a last effort after the bath (0075), give up in the bath (0076), and Aoi calls the bath stop a blunder (0077). Toba drives riders and bicycles to camp in two round trips (0078). On day two they reach the 雁坂 toll-gate goal almost under their own power (0119); the planned pickup by Aoi's parent (0122) is moved to the previous day's roadside station so they can ride the descent (0123; descent not shown).
- **Transition.** REVISE the sequence and locators: the first support use is on day one, and the teacher's car and the parent's pickup are distinct. PRESERVE and STRENGTHEN the conclusion that support use is not shamed, which is better evidenced at 0076–0078.
- **Confidence.** HIGH. **Alternatives.** Recovery before reconvergence by bicycle (rejected: the give-up and the two round trips).
- **Carriers and repairs.** Frozen only; E15-03 (extracted) is too coarse to correct it. CR118. **RID:** R64 (CMP-B5-22).

### ER-056 — V19 closed ranch gate: Ayano mispredicts Rin; Ayano draws the closure lesson (tier A)

- **Source.** V19 EPUB `b77d071322e1321e52b6d68b254843becedc339b807c982865d99b0d5e32a043`; Ch.105, spine s005–s010 (members `item/image/i-003.jpg`–`i-008.jpg`); decisive s006 (image `a83c54375fc25076`) and s010 (image `8eb8ef3e778503f3`).
- **Original formulation.** (a) V19 §3.1 l.79: "The gate does not open for the riders. Ayano wonders whether a typhoon caused the damage; Rin had relied on recent SNS pictures and assumed access. Her phone cannot obtain a signal005. … Rin then privately anticipates another long climb, remembers prior experiences, and prepares to resist a likely 「せっかくだから」. The narrator's punchline006 supplies a different actual thought: Ayano is admiring the grass as a place to camp. Rin's expectation is understandable and wrong." Carriers: §4.3 l.207 ("E19-01 adds Rin's mistaken prediction and Ayano's modest actual thought"); §5 l.225 ("She thinks of grass006"); E19-01 l.259 ("Rin predicts a climb but Ayano actually admires grass for camping", PRIMARY_VERIFIED); CS78 l.107 ("At the ranch she thinks of camping on the grass rather than proposing the climb Rin predicts"); Doc05 §5.2 l.129 ("Familiarity gives Rin a prediction, and the prediction is wrong"); Map §5 l.273 ("Ayano's restrained ranch thought contradicts Rin's expected climbing proposal"); CR50 cites E19-01. Doc05 §13 l.277 (generic "wrong predictions") and §15 l.319 (routing) need no rewording. (b) V19 §3.1 l.81: "Rin says to check closures next time; they descend." CM102 l.135: "Rin proposes checking closure information next time".
- **Correction.** (a) At the closed gate it is Ayano (long dark hair, hair clips, holding the phone) who says she relied on recent social-media photos and assumed they could ride up, and whose phone has no signal. The typhoon line carries Rin's flat-eyed chibi (PROBABLE, icon only). At s006 Ayano's pip-tailed thought balloons fear that Rin will insist, as at 畑薙, on walking up because they have come this far; the narration box over the arms-folded Rin says Rin was only thinking that she would like to camp on the good grass. V1's "Ayano wonders whether the photographer walked from here" is right. (b) At s010 Ayano draws the lesson to check for closures next time (the tail ends over her head), and Rin agrees drily.
- **Transition.** REVISE the direction: Ayano's model of Rin misfires and the narration corrects it (the first narrator caption reporting a character's actual thought, blind record §5.6). The proposition "familiarity yields a wrong prediction" survives with the actors reversed, and it strengthens Doc05's argument against fixed roles: Ayano expects Rin to push, as Rin did at the V11 bridge (ER-040). CR50 must be re-grounded without E19-01.
- **Confidence.** HIGH (the typhoon speaker rests on an icon only). **Alternatives.** Rin's prediction (rejected: pip-tails beside Ayano; narration over Rin).
- **Carriers and repairs.** E19-01 (CR120), CR50 (CR121); CS78, CM102, Doc05 l.129, Map l.273 (sentence repairs). CR119. **RIDs:** R67 (CMP-B7-01), R68 (CMP-B7-02); duplicates R78 (CMP-LEDGER L02), R83 (CMP-REL R01).

### ER-057 — V19 late check-in and biker banter: Rin calls the site; 夜露死苦 is Ayano's (tier B)

- **Source.** V19 EPUB `b77d071322e1321e52b6d68b254843becedc339b807c982865d99b0d5e32a043`; Ch.105–106, s011 (`i-009.jpg`, image `32be76dbfc444717`), s012 (`i-010.jpg`, image `cdb878c568516d42`), s031 (`i-029.jpg`, image `48b84ef086ae320d`).
- **Original formulation.** (a) V19 §3.1 l.83: "At the junction it is already4pm, and the campsite is still53km away012. Ayano says she will inform the site of late arrival; the completed call is not shown." CM105 l.138: "Ayano apologizes for late check-in" (PRIMARY_VERIFIED). (b) JV59 l.94: "Rin → Ayano / live playful riding speech | V19 / spine012 / item/image/i-010.jpg | 夜露死苦 | Adopts a comic biker spelling…" (PRIMARY_VERIFIED). Doc10 §7 l.97: "Rin's playful biker spelling … has an adjacent safe-driving qualification".
- **Correction.** (a) At s011 Ayano reads the time (4 p.m. is on s011; s012 carries the 53 km caption) and Rin (striped helmet; the tail points to her) says she will tell the campsite that check-in will be late. At s031 Rin's chibi carries the apology for lateness and the acknowledgement at reception while Ayano slumps against her. Rin makes and keeps the site contact; the call itself is not shown. (b) At s012 「バリバリだぜ」 tails to the scooter rider in the white hoodie (Rin) and 「夜露死苦」 to the motorcycle rider (Ayano). Rin's own playful line is 「バリバリだぜ」, beside her retort that Ayano has just been hurt by getting carried away.
- **Transition.** REVISE the actor in l.83 and CM105 and the locator for 4 p.m. Reassign JV59 to Ayano, or replace it with Rin's 「バリバリだぜ」 as the Rin specimen. Re-point Doc10 §7's point (Rin has a playful rough register checked by safety talk) to the correct line.
- **Confidence.** HIGH. **Alternatives.** Ayano calling the site; Rin's biker spelling (rejected: tails and chibis).
- **Carriers and repairs.** CM105, JV59, Doc10 l.97 (sentence repairs). CR122. **RIDs:** R69 (CMP-B7-03), R70 (CMP-B7-04); duplicate R84 (CMP-REL R02).

### ER-058 — V19 supermarket: Rin proposes the easy meal (tier B)

- **Source.** V19 EPUB `b77d071322e1321e52b6d68b254843becedc339b807c982865d99b0d5e32a043`; Ch.105, s023 (`i-021.jpg`, image `526d0ab0cb32215c`); context s036.
- **Original formulation.** V19 §3.1 l.89: "Ayano proposes easy food, Rin agrees, and Rin nevertheless wants the campsite's night view." §5 l.225: "…proposes convenient dinner023".
- **Correction.** At the 高遠 supermarket Rin proposes buying something quick to eat because they are tired; Ayano agrees, wanting to lie down as soon as they arrive; Rin warns that falling asleep would cost them the night view. The cup-hayashi recipe is separately Ayano's design (s036), so E19-04, RS72 and l.207's E19-04 reference stand.
- **Transition.** REVISE the proposer.
- **Confidence.** HIGH. **Alternatives.** Ayano proposing (rejected: tail to the short-haired rider on the scooter).
- **Carriers and repairs.** Frozen only. CR123. **RID:** R71 (CMP-B7-05).

### ER-059 — V19 arrival: Ayano greets Nadeshiko; Rin does not call her name (tier B)

- **Source.** V19 EPUB `b77d071322e1321e52b6d68b254843becedc339b807c982865d99b0d5e32a043`; Ch.109, s117–s118 (`i-115.jpg`, image `eac815b206388f43`; `i-116.jpg`, image `014b3254736199a0`).
- **Original formulation.** V19 §3.5 l.147: "Ayano's earlier warm-season promise to visit Yamanashi appears as recollection; Rin now actually calls Nade's name." Doc02 §7 l.125: "Rin calls Nadeshiko's name on arrival".
- **Correction.** The rider who lifts her goggles and says Nadeshiko's name (s117, last panel) is Ayano: goggles are her helmet attribute throughout V19, and the same goggled, long-haired rider says she has come to Yamanashi as promised and topples over with the bike as Nadeshiko cries out her name (s118). The recalled promise panel precedes the greeting, so promise and greeting are one act of Ayano's.
- **Transition.** REVISE.
- **Confidence.** HIGH. **Alternatives.** Rin (rejected: goggles and continuity into s118).
- **Carriers and repairs.** Doc02 l.125 (sentence repair). CR124. **RID:** R73 (CMP-B7-14).

### ER-060 — V19 dumplings: Ayano recognizes them; her household bought them (tier B)

- **Source.** V19 EPUB `b77d071322e1321e52b6d68b254843becedc339b807c982865d99b0d5e32a043`; Ch.109, s128 (`i-126.jpg`, image `dd9cf4418a130c0e`).
- **Original formulation.** V19 §3.5 l.155: "Rin recognizes the light Hamamatsu-style dumplings128. Nade explains these are the 'last' from the closing shop, and Rin says her family also often bought them."
- **Correction.** Ayano (long dark hair) says the dumplings seem like Hamamatsu ones, being light; after Nadeshiko says these are the last ones, Ayano laments that the 丸寿 dumplings are disappearing and says her household often bought them; Nadeshiko adds that 丸寿 was the place for Hamamatsu dumplings. Rin's only line asks why there are so many.
- **Transition.** REVISE. Restore Ayano's Hamamatsu household tie; withdraw the invented Rin household habit. This removes an Ayano-centred support from V1's account of lost places without changing its conclusion.
- **Confidence.** HIGH. **Alternatives.** Rin (rejected: speakers drawn).
- **Carriers and repairs.** Frozen only. CR125. **RID:** R74 (CMP-B7-16).

### ER-061 — V19 photograph: the sent picture is a separate posed shot; the woman is PROBABLE Rin's mother (tier B)

- **Source.** V19 EPUB `b77d071322e1321e52b6d68b254843becedc339b807c982865d99b0d5e32a043`; Ch.109–110, s132 (`i-130.jpg`, image `40842079c2462cfa`), s157–s158 (`i-155.jpg`, `i-156.jpg`; s158 image `77e710c12584e863`).
- **Original formulation.** V19 §1 l.57: "The132 photograph has two helmeted students and a window figure identified as unhelmeted Saki158." §3.5 l.159: "Two helmeted students are in front of the house, with a third unhelmeted person visible at its window. … The next chapter identifies … the window figure as Saki". §3.6 l.177: "They actually find the house158, pose, and Saki appears at the window as the shutter goes. The third figure in132 is now explained." Carriers: E19-14 l.272 ("Saki appearing unhelmeted at window", PRIMARY_VERIFIED); RS85 l.114; CM126 l.159; CR49 l.367 ("all four private review compressions resolved"); execution record l.144; Map l.326; source notes l.185; Doc02 l.137; Doc04 l.131, l.276; Doc05 l.175; Doc06 l.77.
- **Correction.** The 19:51 photograph Aoi sends (s132) shows the helmeted Aoi taking a selfie in the foreground and the helmeted Mei beside an unhelmeted, short-wavy-haired woman who stands outdoors by the bikes making a V sign in front of a slatted lattice door, not a figure at a window. s158 separately shows the woman appearing at an open window, phone in hand, as the shutter sounds, while both girls look startled. The sent picture is a different, posed image; the sequence between the two is not shown. The woman is at Rin's house and has Rin's mother's design, but no name appears on s132, s157 or s158.
- **Transition.** REVISE the composition of the photograph. DOWNGRADE the identity to PROBABLE Rin's mother (咲, named in earlier volumes). V1 l.177's description of the s158 window moment is itself accurate; its error is equating that moment with the s132 photograph. Qualify CR49's fourth item.
- **Confidence.** HIGH for the composition; MEDIUM for the identity grading. **Alternatives.** A window shot (rejected: the woman stands outdoors in s132).
- **Carriers and repairs.** E19-14 (CR127), CR49 (CR128); RS85, CM126, Map l.326, Doc02 l.137, Doc04 l.131, l.276, Doc05 l.175, Doc06 l.77 (sentence repairs). The execution record and the source notes are not in the repair scope and are routed by the overlay. CR126. **RID:** R75 (CMP-B7-17).

### ER-062 — V19 Hanpen: Mei fell asleep petting the dog; no dream, no towel (tier B)

- **Source.** V19 EPUB `b77d071322e1321e52b6d68b254843becedc339b807c982865d99b0d5e32a043`; Ch.110, s148 (`i-146.jpg`, image `95f68ac55df53ef0`).
- **Original formulation.** V19 §3.6 l.171: "Conversation shifts to sleep, bath and Hanpen148: Mei's petting of a huge dog becomes explicitly a dream, and Aoi reminds her Hanpen is a towel." Carriers: §7 E19-18 row l.266 ("Dog dream/towel"); E19-18 l.276 ("Hanpen petting is dream/towel joke", PRIMARY_VERIFIED); CS84 l.113 ("the towel-related dream"); CM125 l.158 ("the earlier dog dream/towel joke"); Doc05 §7 l.177 ("a dog/towel dream").
- **Correction.** Mei says that after work and her bath she was petting はんぺん, a huge white dog drawn present in both panels, and then she was off in dreamland: she fell asleep, and is shown asleep against the dog. Aoi jokes that はんぺん is a blanket (毛布), and Chiaki agrees. There is no dream content and no towel.
- **Transition.** REVISE the mode (actual petting, then sleep; a fluffiness joke). This also removes V1's internal clash with its own s149–s150 account of the filmed dog.
- **Confidence.** HIGH. **Alternatives.** A dreamed dog and a towel (rejected: the dog drawn present; 毛布 on the page).
- **Carriers and repairs.** E19-18 (covered by CR129); CS84, CM125, Doc05 l.177 (sentence repairs). CR129. **RID:** R76 (CMP-B7-18).

---

## Part 5 — Regression results and correction-layer defects

### 5.1 ER-001–006

No Stage A agent was given the errata. However, the shared brief stated the distinctions behind ER-005 and ER-006, so neither gets independent credit. The second column was revised on 2026-11-29 after checking the cited entries in the agents' records; Part 1.5 defines independent credit. Stage B tested them only after drafting, and Stage C re-inspected the five that overlap the error rows.

| Erratum | Reached independently by the blind audit? | Page re-check | Accurate? | Propagation and residuals |
|---|---|---|---|---|
| ER-001 / CR09 — V15 advice is Rin's, not Ena's | Partly, at PROBABLE. P-V15 and R-B5's page-first phase had no speaker cue. Each read the key V15/0160 line as PROBABLE Rin, and R-B5 recorded a counter-reading. BA-089 says VERIFIED for the whole entry, but PL-B5-063 keeps this line PROBABLE. No credit for S-AB-B5 (VERIFIED), which was told to establish newly prominent characters' identities, or for S-C-B5, which had the speaker cue but opened none of V15/0157–0160. V16/s010 adds no credit: P-V16 gave no source for the remembered line, and PL-B6 A-11 links it to V15 only as PROBABLE | Stage C R65; CMP-LEDGER; CMP-B5 | Yes | Propagated to CS36, RS30, JV24, E15-05, Docs 02/04/05/06/10, Map. Several CP15 passages are covered only by the audit's catch-all "related synthesis passages" |
| ER-002 / CR10 — Akari is Aoi's younger sister | Yes, on the page; prior knowledge limits one reading. S-AB-B3-024 identifies Akari as Aoi's younger sister (V08/0007–0010, VERIFIED), and S-AB-B3 did not declare knowing this beforehand. P-V08 had already declared knowing it, and R-B3 saw V08/0007–0009 only on contact sheets. BA-057, cited here before, concerns V09/0136 and does not show the relationship | Stage C R31 | Yes, including the withdrawal of V08/0058 | Frozen CP09 §18.8 heading preserved by design; the surname is an inferred label, as ER-002 itself says |
| ER-003 / CR23 — V05 liquor-store worker is Chiaki | Yes. P-V05 records Chiaki working at the liquor shop and reporting full shifts through the 4th (V05/0017–0018); no prompt pointed to this scene. (PR-RETRO §4.3 agrees; V03/0027 also places Chiaki at 酒の川本; V19/s021 recalls her shifts there) | Stage C R14 | Yes | Residual: V05/0022 shows Rin at the 武田書店 counter, so the caveat "these pages do not establish Rin's employer" is true only of 0017–0020; V05 §3.5 l.284 and §18.2 l.1588–1590 were not reviewed (CR130). Root cause partly a V03 coverage gap |
| ER-004 / CR24 — V08 mitigation is Chiaki's; Toba permits | Yes, in the agent records. P-V08, S-AB-B3, S-DE-B3 and R-B3's page-first phase (D019) all credit the proposal to Chiaki, and no prompt pointed to it. PL-B3-019 and the consolidated Stage A record omit who proposed it | Stage C R26 | Yes | Frozen originals keep the error by design; V08 §1, V08-E005 and CP09 l.2121 are correct |
| ER-005 / CR25 — V05 literal members 0126/0127 | No independent credit. The shared brief told every agent to use raw member numbers and said they are not printed pages. Using them shows only that the agents followed that rule | CMP-LEDGER | Yes | Residual folio-for-member slips remain in V05-E26, V05-E27 and §30.15, and the same failure class appears unflagged in V01 (0033→0035, 0034→0036) (comparator-only) |
| ER-006 / CR54 — V04 maxim is the grandmother's | No independent credit. P-V04, S-AB-B2, S-C-B2 and R-B2 all attribute the maxim to the grandmother in Aoi's recollection. But the shared brief told every agent that a remembered remark belongs to the person remembered | Stage C R11 | Yes | Residual: V04 §24.3 l.1193–1195 still presents the maxim as Aoi's dialect vehicle and is not among ER-006's six targets (CR131) |

All six errata are accurate on the page. None survives unqualified in Documents 02–06, 10 or 12 or in the map (CMP-LEDGER targeted searches). The present audit does not merely rediscover them: the 63 errors it adds are uncorrected, and four of them sit inside the correction layer itself.

### 5.2 Claim-revision rows tested

| Rows | Result |
|---|---|
| CR01, CR12, CR19, CR22, CR35, CR43, CR46, CR47, CR53 (solitude, companionship, romance) | Consistent with the blind record and the pages. CR47's "comfort with darkness" has no E row for V19/s048, where Rin's line is pip-tailed and unspoken beside Ayano's unease (comparator-only) |
| CR02 (V07 consent cost) | Directionally right; lacks the consented watch app (V07/0032) and the family concealment (0157) (comparator-only) |
| CR03 (modular travel) | Counts the V12 outing as modular practice against CP12's own rejection (comparator-only) |
| CR04 (distributed competence) | Thesis sound; its E11-02 citation certifies a reversed scene (CR95) |
| CR05, CR13, CR16, CR55, CR56 | Accurate |
| CR06 (V13 rider is Aoi) | Rider correct; "inherited-bike" wrong (CR111) |
| CR08 (promotion application) | Accurate; the club name is also undecided (V15/0138) |
| CR09, CR10, CR23, CR24, CR25, CR54 (ER rows) | Accurate (5.1) |
| CR11 (Ema contribution) | Inherits E14-05's invented departure role (CR117) |
| CR15 (father's expertise) | April-fool retraction correct, but it sits in a boundary vignette; "via grandmother" wrong (CR112) |
| CR32 | Residual unhedged "agreed" for a pause only Rin reports (comparator-only) |
| CR36 and the CP18 calendar abstention | Correct at the V18 boundary; the blind reconciliation using V19/s073 is an OPEN current-use improvement (Part 3.8) |
| CR38 | All three precision corrections accurate (CMP-B6) |
| CR41 (no fixed planner/improviser roles) | Survives; it lacks the V11 bridge and V18 下栗 pushes that support it best |
| CR49 (four V19 pre-admission corrections) | Three accurate; the fourth (two cyclists with Saki at the window) wrong on composition and over-grades identity (CR128) |
| CR50 (Aoi/Mei practice; Rin/Ayano types) | Cites the reversed E19-01. Rejecting fixed types still holds on counterexamples (Rin misjudges the tower distance; Ayano designs the dinner), but V19 ch.105 leans toward the V18/s013 labels, with Rin making the site contact and the meal proposal and Ayano relying on photos (CR121) |
| CR51 | "Family-produced dog persona" accurate; its cited E19-18 carries the dream/towel error (CR129) |

### 5.3 Correction-layer defects

These defects sit in the mutable correction layer (E rows, CR rows and derived ledger rows), not only in frozen readings.

| Record(s) | Defect | Route |
|---|---|---|
| E04-06; CS89; CM130; RS90 | Chiaki credited with Rin's PROBABLE fuel suggestion; introduced 2026-10-24 and certified PRIMARY_VERIFIED | ER-017; CR67 |
| E09-01 | Rin given Ena's and Nadeshiko's change exchange; she is absent | ER-032; CR83 |
| E11-02; CM19; CS22; JV17; CR04 | Ayano "erects it herself"; JV17 quotes a line that does not exist | ER-041; CR94, CR95 |
| E13-01; CM23 | Rin "transmitting" knowledge; it flows to her | ER-048; CR105 |
| E13-04; CR06; CR15; RS24 | "Grandmother's road bike"; the giver is the 高山 aunt | ER-051; CR110–CR112 |
| E14-05; CR11; CM29 | Ema's portable-food contribution and departure role; Chiaki brings the food, Ema is absent | ER-054; CR116, CR117 |
| E19-01; CS78; CM102; CR50 | Prediction and closure lesson reversed between Rin and Ayano | ER-056; CR120, CR121 |
| E19-14; RS85; CM126; CR49 | Photograph composition; identity over-graded | ER-061; CR127, CR128 |
| E19-18; CS84; CM125 | Dream/towel mode | ER-062; CR129 |
| CM105; JV59 | Late check-in actor; biker spelling speaker | ER-057; CR122 |
| JV06; JV08 | Mode and recipient of the V03 refusal and reopening | ER-014; CR64 |
| JV18 | Speaker and wording of the パワハラ check | ER-047; CR103 |
| E18-04 | "Nonriding classmate"; the classmate rides a bicycle (CM88 is right) | Comparator-only editorial defect; later editorial transaction |
| JV03 | V01/0081 and 0105 roles swapped | Comparator-only editorial defect |
| V05-E26, V05-E27, §30.15 | ER-005 residual locators | Comparator-only editorial defect |

**PRIMARY_VERIFIED rows that fail.** Six of the 122 PRIMARY_VERIFIED E rows are wrong in at least one certified clause: E04-06, E11-02, E13-04, E19-01, E19-14 and E19-18. CMP-LEDGER's own sample found 3 failures in 30 (E13-04, E19-01, and an over-graded identity in E19-14). Seventeen PRIMARY_VERIFIED derived rows inherit or repeat failures: CS78, CS84, CS89, RS24, RS85, RS90, CM19, CM102, CM105, CM125, CM126, CM130, JV06, JV08, JV17, JV18 and JV59. Of the 22 ANALYSIS_EXTRACTED rows, two are contradicted (E09-01, E13-01) and four narrowed (E05-03, already routed by ER-005; E11-01; E12-01; E14-05, whose Ema clause ER-054 now refutes).

**Verification labels.** This record does not change any row's verification label, except that it withdraws JV17, whose quoted line does not occur (ER-041); that row's label now reads `WITHDRAWN (was PRIMARY_VERIFIED)` and its identifier is kept. [corrected 2026-11-29] The CR rows state, for each failing row, that its certification does not extend to the refuted clause. This follows the CR38 precedent, which corrected mutable summaries without changing identifiers, locators or verification scope.

### 5.4 Why the correction layer missed these errors

- **Inspection windows did not cover the error pages.** In V07–V09, 9 of the 11 new errors lie outside every logged inspection window (CMP-B3 G1). The repair audit inspected selected scenes and said so; it was not a full reread.
- **In-window checks certified errors.** V08/0059 sat inside a "complete Ch.43" span and V09/0153 inside the 0145–0154 window, and both errors survived. E11-02's logged window (0075–0080) contains V11/0079 and certifies its reversal. E01-02's window (0081–0108) contains the ER-008 and ER-009 pages. E12-03 is right but its correction was never propagated to V12 or CP12.
- **Samples skipped the error pages.** The V19 root sample of 23 originals was weighted toward pages already under review and omitted the ch.105 opening, where five of the nine V19 errors sit (CMP-B7-23). The CP15 entering freeze was built as "recovery of accepted analysis, not another full source reread", so E14-05's error entered V16 unchallenged.
- **Routing tables carried the errors forward.** CP12 §26 routes at least seven misattributed locators; CP09 §30 routes V09/0025 as a high-value anchor; Docs 02–04 use three failing PRIMARY_VERIFIED rows as decisive evidence.
- **The correction-layer statements were true of what was then known.** The repair audit's "no unresolved attribution conflict" (l.118) and "no additional identity defect is asserted" (l.104), the ledger's list of resolved conflicts (l.392) and the map's "No disputed attribution is asserted" (l.326) are historical statements. They are preserved, and current use is routed through this record.

**Proposed control (OPEN).** Before any high-consequence reuse, an anchor-level image check of every routing anchor (CP09 §30, CP12 §26 and the decisive PRIMARY_VERIFIED rows used by Docs 02–05), recording the exact members viewed and the actor, speaker, recipient and mode distinctions checked. A PRIMARY_VERIFIED stamp should certify those distinctions explicitly, not a page range.

### 5.5 Ledger counts after this reconciliation

No E observation is added or removed: 144 E = 122 PRIMARY_VERIFIED + 22 ANALYSIS_EXTRACTED. Claim-revision rows rise from 56 to 131 (CR57–CR131). Derived row counts are unchanged at 98 CS, 99 RS, 89 JV and 140 CM; JV17 stays as a withdrawn row so that identifiers remain stable.

---

## Part 6 — Character quality, qualification and reconstruction readiness

Sources: CMP-CHAR (sections B–E), CMP-REL, the errata above and the blind record §5.2. Self-containment and fidelity are judged separately: a coherent portrait can be self-contained but inaccurate, and an accurate list can fail as a portrait. Fidelity judgments rest on Stage C errata where cited; self-containment grades are comparator-only.

### 6.1 Fidelity by subject

| Subject (home) | Fidelity after this reconciliation | Main defects |
|---|---|---|
| Rin (Doc02) | Good on most scenes; one showcase error | Doc02 uses the reversed V11 tent scene as its clearest example of bounded assistance (ER-041); a V13 "teaching" label (ER-048); the CP09 "self-understanding" carry (ER-032); the V19 name-call (ER-059) and window photo (ER-061). Comparator-only: the owed invitation is missing and Doc02 says her initiative "persists"; the haircut motive; the employer caveat stretched beyond its pages; the V07 consent framing |
| Nadeshiko (Doc03) | Good on the scenes it routes; no upheld error in Doc03 itself | Corrections elsewhere give her lines and acts the corpus had assigned to others: the V12 パワハラ check and 部活 line (ER-047), the V10 sausage diagnosis (ER-036), the V10 spoiler boundary (ER-038), her V09 change statement (ER-032), her V11 pre-move loneliness (ER-044), her V05 lookout (ER-023). Comparator-only omissions: the lamp purchase, the solo thread to V16, the お返し framing |
| Chiaki (Doc04 §2) | Accurate where it speaks, but thin | The fuel suggestion is not hers (ER-017). Corrections add the tarp (ER-024), the missed firewood (ER-027), the gift purchase (ER-028), the trip themes (ER-029), the Saratoga Cooler offer (ER-052) and the energy bars (ER-054). Comparator-only: no usable speech account |
| Aoi (Doc04 §3) | One voice-sample error and one family-source error | The パワハラ line with altered wording (ER-047); the bike giver (ER-051). Corrections add Mizugaki planning (ER-045) and the deliberate visit (ER-050). Comparator-only: the commuting actor blur; main-story tall tales missing |
| Ena (Doc04 §4) | Accurate and selective | The V09 dyad with Nadeshiko is missing (ER-032); V07 credit to Rin (ER-025); the V12 tomato line is hers (ER-046). Comparator-only: the dogs exchange, the secret job, the 飯田 retrieval |
| Ayano (Doc05 and the V11/CP12 freezes; no monograph) | Her pre-V16 baseline is largely wrong | Lookout knowledge (ER-023), risk style (ER-040), tent setup (ER-041), dawn preference (ER-042), Rin's remark (ER-043), protective worry (ER-044) and the V19 prediction (ER-056), closure lesson, check-in, biker spelling, greeting and dumplings (ER-056 to ER-060). Corrected, she is a motorcycle rider who resists hard detours, leaves work to others, reassured Nadeshiko before the move, keeps her promise, and wrongly predicts Rin (CR100) |
| Sakura, Toba, Ema, Mei | Bounded dossiers in Doc05 | Sakura loses the V07 escalation sequence (ER-026) and gains the V10 spoiler scene (ER-038); Toba drinks real beer (ER-031); Ema loses her V14 departure role (ER-054) and the Caribou poster (ER-053); Mei's Hanpen scene is actual (ER-062) |

### 6.2 Self-containment (comparator-only)

CMP-CHAR answered thirteen questions for each subject from the subject's own account alone:

| Subject | Adequate | Partial | Missing | Overall |
|---|---|---|---|---|
| Rin | 3 | 10 | 0 | PARTIAL |
| Nadeshiko | 8 | 5 | 0 | PARTIAL, nearer adequate |
| Chiaki | 1 | 11 | 1 (speech and humour) | PARTIAL, thin |
| Aoi | 5 | 8 | 0 | PARTIAL |
| Ena | 7 | 6 | 0 | PARTIAL, nearer adequate |

The common gap is voice: no account models first-person reference or directed address, although the blind voice chain supplies full-coverage patterns (Rin uses 私 in every batch and is polite to every non-family adult; address changes run toward given names without comment). Doc04 houses three subjects; each section must meet the standard on its own, and none does yet.

### 6.3 Qualification candidates under policy §5.5.1 (proposal only)

No character has a recorded §5.5.1 outcome. The five subjects of Documents 02–04 are grandfathered but have no acceptance review recording self-containment and fidelity separately, so none can be called complete at the boundary. Policy §10 requires an established project to record these decisions when it next enters character or specialist synthesis; Documents 07–11 are the next operation, so the record falls due first.

| Character | Evidence | Proposed outcome |
|---|---|---|
| Rin, Nadeshiko | Every batch; many interlocutors and counterexamples | Qualified; first recorded outcome QUALIFIED_PENDING until the portraits are corrected |
| Chiaki, Aoi, Ena | Every batch through V18 (Ena absent in V19) | Qualified; QUALIFIED_PENDING (each Doc04 section falls short of a standalone portrait) |
| Toki Ayano | V05, V10–V11, V16, V18–V19 | Qualifies clearly; QUALIFIED_PENDING. Her baseline must first be rebuilt (CR100) |
| Kagamihara Sakura | V01–V19 | Qualifies (moderate); QUALIFIED_PENDING |
| Toba | V03–V15 | Qualifies (moderate; evidence ends at V15); QUALIFIED_PENDING |
| Mizunami Ema | V13–V17 | Qualifies; QUALIFIED_PENDING |
| Nakatsugawa Mei | V14–V19 | Qualifies narrowly; QUALIFIED_PENDING or a bounded monograph |
| Rin's grandfather | V02 (reported), V05, V08, V18–V19 | Borderline; assess |
| Rin's mother (咲) | Mostly role and report | DEFERRED_EVIDENCE |
| Akari, Nadeshiko's parents and grandmother, the 飯田 pair, 小谷 and 小川, and other recurring adults | Few units each | DEFERRED_EVIDENCE |

### 6.4 Reconstruction readiness (report only)

The local reconstruction specification records no readiness determination. The global registry holds one generated record, a CANDIDATE tier-D Rin model built from Doc02 alone; it inherits Doc02's defects (ER-041, ER-048, ER-059, ER-061 and the comparator-only gaps). Nothing here edits the registry, discovery indexes or capability assessments; the findings are reported for the authorized evaluation workflow.

Assessed by subject × time × domain × situation × output mode (CMP-CHAR §E, adjusted for the errata):

- **Rin.** Canon retrieval with locators: supported for bounded testing once ER-041, ER-048, ER-059, ER-061 and the owed-invitation gap are repaired. In-sample reconstruction: provisional for solo/group choice, refusal and reconsideration, Rin–Nadeshiko and Rin–Ayano conditioning from V04 on; insufficient for V01–V03 interiority beyond drawn thoughts. Japanese dialogue: insufficient in V1 (no first-person or address model). Novel scenarios: insufficient.
- **Nadeshiko.** Retrieval supported for bounded testing once her reassigned lines (ER-023, -032, -036, -038, -044, -047) are added; in-sample provisional for hosting, planning error and recovery; dialogue provisional at most.
- **Chiaki, Aoi, Ena.** Retrieval provisional; in-sample provisional only in narrow domains (Chiaki: planning and craft; Aoi: cooking and beginner cycling; Ena: selective participation and knowledge relay); dialogue insufficient (JV18 must be corrected before Aoi's samples are used).
- **Ayano, Sakura, Toba, Ema, Mei, the grandfather.** Retrieval only, through Documents 02–05; no modelling.
- **Abstain** for every subject on conflict, romance, unshown interiority, post-V19 states and the licence outcome. The blind record's absence findings (no romance, no pathologised loneliness, no sustained conflict, across full principal coverage) support abstention rather than generation.
- **Validation.** No held-out scenes exist. The frozen blind record is a separately produced reading of the same pages; it cannot supply unseen scenes. Within the limits in Part 1.5, it can serve as a separate attribution and identity check, and as a comparison set for evaluators who have not read V1.

---

## Part 7 — Visual quality, thematic discipline, pending specialists and the V19 boundary

### 7.1 Visual quality

V1 has no form ledger and no counts; its own condition is that "a formal claim requires spread/sequence reinspection at sufficient resolution" (locator ledger l.384). The blind visual-form chain is the only counted dataset (PR-RETRO §8; S-F-B2's 35 full pages are the thinnest):

| Feature | B1 | B2 | B3 | B4 | B5 | B6 | B7 |
|---|---|---|---|---|---|---|---|
| Chapter-end 4-koma | 6/6, 3/7, 0/5 | 0/16 | 0/18 | 0/18 | 0/18 | 0/18 | 0/6 |
| Two-page spreads | 12 | 7 | 6 | 2 | 1 | 3 | 0 |
| Title on a page turn | 12/18 | 9/16 | — | 14/18 | 10/18 | 11/17 | 0/6 |
| Blank pause panels (sampled full pages) | — | — | — | 7 | 9 | 14 of 89 | 25 of 111 |

Constant throughout: the cold open before the title; an impersonal polite explanatory layer carrying recipes, gear and rules; timestamped message panels carrying simultaneity; mock endings overturned at once. Mode marking shifts from batch to batch with no single convention. No agent found a page that gives a landscape a symbolic gloss.

**What the errata show about V1's visual reading.** Most of the 63 errors are failures of manga-reading mechanics, not of interpretation: balloon tails (ER-007, -043, -047, -056, -057), chibi icons in message and speech panels (ER-014, -016, -017, -037, -048), costume and hair continuity across pages (ER-026, -034, -035, -059), pip-tailed thought against speech and narration boxes (ER-056), recalled panels read as present action (ER-044, -049), a present-day wipe inside a retelling (ER-046), a retraction caption on the same page (ER-019), and the composition of a sent photograph (ER-061). V1 handles scenic attention and pacing well at the level of general statements, and its own V17 dream analysis is close (CMP-B6-08 adds only the sleep-onset panel). It is not yet reliable on the panel-level evidence that decides who acts, speaks, thinks or receives.

**Readiness for Document 11.** Not ready on V1 data. The blind census is the usable base, subject to its disclosed coverage; V1 would need its own full-resolution spread and page-turn re-inspection before admitting counts.

### 7.2 Thematic discipline

| Status | Theses |
|---|---|
| Well supported by distinct, recurrent observations | Solitude and companionship are compatible, not competing; no cure narrative (TH1). Competence is domain-specific, incremental, shared and fallible (TH2). Risk is handled without moral drama, though one adult safety lecture exists (TH7). Care that watches without intruding, and care at a distance (TH8). Family history carried by practice (TH9), once the bike provenance is corrected (ER-051). Retelling whose unreliability is part of the pleasure (TH10), strengthened by ER-046 and the corrected fibs. Non-escalation (Doc12). Voice as action addressed to somebody (Doc10) |
| Overextended; downgraded or re-based here | CP09's "change without self-repudiation" with Rin's own words as its pillar (ER-032). V13 configuration flexibility (ER-049, ER-050). The V10 research-versus-discovery thesis and YC-FAM-01's Saki strand (ER-038). V12 "doing together is the appeal" (ER-046). V11 supported-autonomy exemplar (ER-041). Familiarity yielding Rin's wrong prediction (direction reversed, ER-056). CP06's risk-sensitive competence as very strong RP (comparator-only) |
| Unresolved and correctly held | Ordinary flourishing (HOLD; blind: weak). Changed or closed places (emerging, local to V18–V19). Formal promotion and the V12 firewood transfer. The V18–V19 calendar's two contrary anchors |
| Unnecessary | Romance (no distinct evidence across full coverage). Landscape as symbol |

The Stage A theme tests used readings supplied by the task. Their rejections, including those for romance and landscape symbolism, are not unprompted findings (Part 1.5).

Two disciplines need tightening. First, several theses are vocabulary-led: Doc06's coined terms and the consent-cost thesis rest on a small set of E-records re-cited across documents, while the pages offer more distinct observations than V1 uses (CMP-REL). Second, a thesis is only as strong as its anchor scenes: the most-cited anchors in CP09 and CP12 contained several of the errors corrected here.

### 7.3 Documents 07, 08, 09 and 11 — readiness

None of these documents exists; their absence is not a defect. The assessment feeds the pending tasks (CMP-LEDGER §E, comparator-only except where errata are cited).

| Document | Is existing evidence adequate? | Missing coverage | Warranted arguments | Must stay provisional |
|---|---|---|---|---|
| 07 — Competence, hobby knowledge, material culture | For V16–V19, yes. For V01–V15, no: CM01–CM33 serve fifteen volumes (15 extracted); purchasing has no V01–V06 price row, and teaching has only CM16 and the corrected CM23 | Prices and purchasing (for example ¥980 tent, ¥45,000 bag paid by Ena's father, ¥120,000 parent-funded bike); teaching chains (five solo tips V07/0016–0019, fire to Akari V09/0005–0006, batoning V11/0063–0067); 50cc limits | Fallible, shared competence; failure → diagnosis → revision → success; novices correct veterans; gear mostly lent; easy activity depends on family money and others' vehicles; scarcity shifts from money to time | "Campsite stewardship" (re-based by ER-048); generational succession; global mastery grades |
| 08 — Place, travel, season, weather, landscape | No. There is no place, season or travel ledger | A raw-member place ledger seeded from the blind inventories; the reconciled calendar (OPEN, Part 3.8); "geography as fact" needs the separate evidence layer of the geography amendment | Off-season emptiness valued; closures accepted without drama; cold as the baseline into May at altitude; range moves outward and returns; many journeys left uncompleted | Symbolism (rejected); changed or closed places as motif (emerging, low confidence) |
| 09 — Food, hospitality, routine, ordinary flourishing | Partly (V16–V19 labour is actor-specific) | The named お返し chain from V01; hospitality's costs on the guest's side; family recipes and the pork deception; Rin's routine dishes. The errata move several food acts: the bento (ER-011), the warmers (ER-008), the miso soup (ER-018), the Saratoga Cooler (ER-052), the energy bars (ER-054), the dumplings (ER-060) | Food as the main medium of reciprocal accounting and hosting; labour is actor-specific; recipes travel through families | Ordinary flourishing (HOLD); the architecture's genre-recurrence test is unanswered |
| 11 — Visual form, rhythm, comedy, environmental attention | No V1 data | Form ledger; spread and page-turn census at full resolution; panel density | Vista function moves from spreads to bands and pause panels; the cold open structures attention; mock endings overturned at once; landscape as pleasure, orientation, pause and reveal | Causes of the decline of spreads; meaning of grey or black bars beyond function |

Preconditions common to all four: read the corpus through ER-007–ER-062; record §5.5.1 outcomes; do not let the 22 extracted rows or the failing PRIMARY_VERIFIED rows carry high-consequence claims.

### 7.4 What remains unknown at the V19 boundary

These are things the admitted pages leave unshown or unsettled, not predictions (blind record §7; PR-RETRO §10).

1. **Rin's licence and her mother's motorcycle.** Her last states are that a moped suits her for now and that she will think about a licence (V18/s072, s117). V19 is silent. Whether the V10 special episode's reported licence belongs to the main continuity is unsettled (ER-039).
2. **Rin's owed camp invitation to Nadeshiko.** Promised at V02/0147; one invitation cancelled at V03/0037; counted unkept at V13/0050; none through V19.
3. **The reunion's content.** Only the start of the trip-story exchange is shown (V19/s131–s132). Not shown: whether Nadeshiko hears of the grandfather, the Shiba, the photographs or the 稲武 closure; whether she confirms the contact pause that only Rin reported; where Rin and Ayano slept, and their rides home.
4. **Conflicting hearsay.** The 奥浜名湖 lookout is "removed" by local news (s080) and "to be rebuilt" by Nadeshiko's grandmother via neighbours (s130). The fates of the mountain lodge and of the 丸寿 shop are open.
5. **Plans left open.** Rin and Ayano riding again; the three climbing the rebuilt lookout; meeting the camper couple again; Aoi and Mei reaching 本栖湖; Mei retrying 雁坂; Diamond Fuji next year; Ema's second camp; Chiaki's post-Golden-Week camp; club status and the club's name.
6. **Knowledge never transferred on the page.** Nadeshiko is never told of the V07 watch. Rin never learns what the 四尾連湖 silhouette was (ER-012) or exactly what her parents' unspecified good news was. Rin's mother is never shown learning that her photographs were shown. Rin's reply to Aoi's message is not shown.
7. **Identities graded PROBABLE only.** Rin's father; the grandfather's kinship and surname; Toba's sister as the 四尾連湖 helper; 揖斐川 as the shop manager; the V17 chat partner as Mei; 小川 as the woman of the couple; the woman in Aoi's photograph and at the window as Rin's mother (ER-061).
8. **Dates.** Which of the 佐久間 permit date (V18/s018) or the aligned anchors is in error; whether Rin worked her 1 May shift; the day-4 distance behind "about 400 km".
9. **Interpretive limits.** No page shows romance, hidden trauma or pathologised loneliness for any character. Rin's V19 sadness at vanished places is situational: she calls it ordinary, Ayano calls it 寂しい, and news on the page partly dissolves it.

---

## Part 8 — Ranked summary of consequences

### 8.1 The pattern

- **Error type.** Almost every one of the 63 uncorrected errors is an attribution error: a balloon tail or chibi icon misread, a scene participant swapped, a recalled or narrated line treated as live speech, or a message given the wrong sender or recipient. Two are place or name errors (ER-021, ER-030) and a few are mode or outcome errors (ER-027, ER-031, ER-039, ER-062). Interpretive overreach is mostly downstream: a thesis built on a misattributed anchor.
- **Generation.** The older V1 generation of readings and checkpoints (V01–V15, created in August 2026) carries 52 of the errors, about 3.5 per volume, unevenly spread (V13 7, V11 6, V05 5; V06 and V15 1 each). Two more sit in later correction layers about V01–V15 pages (R12 in the 2026-10-24 complement; R85 in the voice ledger). V16–V18, read in October 2026 with full source-order passes, contain none (CMP-B6; Stage C). V19 contains nine, seven of them swaps between Rin and Ayano, five in its first chapter alone, on pages the V19 verification sample did not include.
- **The correction layer.** It fixed six real errors accurately, but it also introduced one (ER-017) and certified five others as PRIMARY_VERIFIED (ER-041, ER-051, ER-056, ER-061, ER-062). Its declared limits were honest; its acceptance statements were broader than its inspection windows.
- **The blind record.** It made nine errors of its own, none of which changes a V1 verdict, and in several places V1 is the more precise reading (Part 3.8). Disagreement alone did not decide any point: every disposition here rests on the page.

### 8.2 Most consequential corrections, ranked

1. **ER-032 — V09 night talk.** V1's "most important page" for Rin's self-recognised change is an exchange between Ena and Nadeshiko from which Rin is absent. It removes the Rin–Ena "reflective dyad", the direct-evidence pillar of CP09's change thesis and E09-01's Rin clause, and it adds an Ena–Nadeshiko dyad and Nadeshiko's only explicit statement of her own change.
2. **ER-038 — V10 spoiler scene.** Nadeshiko and her sister, not Rin and her mother. It removes all of V10 §10's "Rin draws an epistemic boundary" thesis, the "Saki supplies local knowledge" role and part of YC-FAM-01.
3. **ER-026 — V07 escalation.** The figure who notices the silence and acts is Rin. One misidentified figure produced at least eight V07 claims, including a two-person escalation model and Sakura's care-style freeze.
4. **ER-041 — V11 tent.** Ayano did nothing; Rin's line was a retort. The case was V1's supported-autonomy exemplar, certified PRIMARY_VERIFIED, quoted through a non-existent line in JV17 and offered in Doc02 as "a particularly clear positive instance of bounded assistance". With ER-023 and ER-040 to ER-044 it means Ayano's pre-V16 baseline must be rebuilt (CR100).
5. **ER-054 — V14 departure.** Ema is absent; Chiaki brings the energy bars and rides with Toba. Ema's trip participation and her "work knowledge → care" chain are withdrawn from V14, V15, CP15, the V16 entering freeze, E14-05 and CR11.
6. **ER-056 — V19 ranch gate.** The prediction that fails is Ayano's, about Rin, and the narration corrects it. Doc05's argument about the limits of familiarity survives with its direction reversed, and it becomes stronger.
7. **ER-009 and ER-011 — V01 sunrise and V02 bento.** Family members' acts credited to the Rin–Nadeshiko dyad. A V01 relationship stage and closing image, and V02's "Nadeshiko as a source of practical care — SUPPORTED", lose their support.
8. **ER-049 and ER-050 — V13 configuration flexibility.** The "parallel lives, geographic overlap" thesis rests on a childhood memory, an omitted meeting and a deliberate surprise visit. It needs re-basing, not line edits.
9. **ER-020 — V05 tea shop.** A whole-scene swap: the rest, the mother's errand and the recurring V03 clerk are Rin's; Nadeshiko was working.
10. **ER-051 and ER-017 — family and material sources.** V14 misquotes おばちゃん as おばあちゃん, and the error spreads to about fourteen locations and four ledger rows. The 2026-10-24 complement credits Chiaki with Rin's probable fuel suggestion in four PRIMARY_VERIFIED rows.
11. **ER-014, ER-047 and ER-057 — voice ledger.** Six voice rows misassign speaker, recipient or mode (JV06, JV08, JV17, JV18, JV59, and the comparator-only JV03), and Doc10 and Doc12 argue from three of them.
12. **ER-023 — V05 lookout.** Ayano's baseline "local knowledge" trait loses its only support.
13. **ER-061 — V19 photograph.** A composition error certified as resolved by CR49 and repeated in about ten references outside the reading.

The remaining errata are local: they change who acted in a scene but not a current thesis.

### 8.3 What the corrected corpus can now answer

Measured against the governing task's definition of success (§16), after these corrections are applied:

- **How Rin behaves with Nadeshiko, Ena, Ayano and less familiar companions.** Answerable for care and refusal; incomplete for initiation until the owed invitation is admitted (comparator-only), and for Ena until the V09 dyad is replaced by the V05 and V07 evidence.
- **Which changes in Nadeshiko's independence are demonstrated.** Answerable for V07 and V11; incomplete for the solo thread after V11 and for her own statement of change (ER-032).
- **How Chiaki, Aoi and Ena remain distinct.** Partly; the errata restore several acts to each, but Doc04's sections remain thin, and Chiaki has no speech account.
- **Which habits and speech patterns make each character recognizable.** Not yet: there is no first-person or address model, and the voice ledger needed six corrections.
- **How later juniors change the group.** Answerable for Mei; Ema's route must drop the V14 departure (ER-054) and gain the Rin links (ER-053).
- **Which acts of care are reciprocal.** Answerable once the named お返し chain and the V09 mirrored worry are admitted; several "reciprocal" examples were misattributed (ER-008, ER-011, ER-052).
- **Where effortless-looking activity depends on money, vehicles, labour or outside help.** Answerable for V16–V19; for V01–V15 it needs the purchasing and teaching complements listed for Document 07.
- **How quiet panels, landscape and page rhythm change a trip.** Only through the blind visual census; V1 has no form data.
- **Which patterns support a broad theme.** Part 7.2.
- **What remains unknown at V19.** Part 7.4.

### 8.4 Status and next steps

This section is also a snapshot. When composed, the record had been drafted, and RECON-REVIEW had checked the claimed errors on the page. For its current status, see [PR #753](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/753). On 2026-11-29 UTC, the owner accepted the audit with the limits in Part 1.5. Its departures are recorded there as deviations from the task. Publication requires the repository's own validation sequence, an exact-path commit and the protected pull-request procedure; integration and verification on `main` are separate later states. Preconditions for Documents 07, 08, 09 and 11 are in Part 7.3. No final-series completion, definitive release, simulation, readiness grade or Volume 20 access follows from this record.

---

## Name-and-reference check (governance §15.6)

RECON-COMPOSE performed a bounded check of this record before handoff, as the handoff contract §15.6 requires.

- **Sampled scope.** The opening statement and Part 1; the Part 3.2 index; a middle sample of relationship-dense errata (ER-009, ER-011, ER-026, ER-032, ER-038, ER-041, ER-044, ER-047, ER-051, ER-054, ER-056, ER-061); Part 6.1; and Part 8. Every major dyad touched by the errata was covered: Rin–Nadeshiko, Rin–Ena, Rin–Ayano, Nadeshiko–Ayano, Nadeshiko–Sakura, Ena–Nadeshiko, Aoi–Chiaki, Aoi–Mei, and the families.
- **Questions asked.** Are known people consistently identifiable? Do titles serve a purpose? Is anyone reduced to a functional label? Are pronouns unambiguous? Is concealment preserved where the source requires it? Are speaker, thinker and recipient correctly attributed? Does each description respect its knowledge boundary?
- **Findings.**
  - `KNOWLEDGE_BOUNDARY_REQUIRED`, applied: Nadeshiko's sister is identified as Sakura in V01–V06 contexts only with her disclosure point (V07/0012) stated (ER-009); Rin's mother is named 咲 with its disclosure point (V08/0045) (ER-011, ER-038); Toba's given name is not used, because it appears only in a V15 chapter title; Ena's given name is used for a V03 act with its disclosure point (V04/0039) stated (ER-014).
  - `SOURCE_REQUIRED_ANONYMITY` and inference marking, applied: the V19 woman at Rin's house is "PROBABLE Rin's mother", not named as fact (ER-061); the V13 campers are identified by design with 小谷 (VERIFIED by address) and 小川 (strong PROBABLE) graded explicitly (ER-048); the 高山 aunt's kinship is marked as resting on paratext (ER-051).
  - `JUSTIFIED_ROLE_REFERENCE`: "the van camper", "the attendant", "the bespectacled driver" and "the teacher" are used only where the role carries the evidence (who is drawn where) or where the page gives no name.
  - Naming consistency: Ayano is used throughout, following V1's convention; the blind records' short form "Aya" is not used.
  - `INCORRECT_IDENTITY_OR_ATTRIBUTION`: none found in this record's own prose. Each attribution follows RECON-REVIEW's verdict, including the narrower formulations for R08, R21, R27 and R66, and the rejected L04/CHAR-08 claim is reported only as rejected.
  - No `UNNECESSARY_GENERICIZATION` or `AMBIGUOUS_REFERENT` requiring repair remained after the check.

**Amendment of 2026-11-29 UTC.** The coordinator made a bounded check of every passage changed in this amendment: the opening and status note; Parts 1.1, 1.2, 1.5, 2, 3.8, 3.10, 3.11, 5.1, 5.3, 6.4, 7.2 and 8.4; and the matching changes in the companion record, the locator ledger and the current-state map. The check used the questions above.

- `JUSTIFIED_ROLE_REFERENCE`: "the grandmother" in the ER-006 row means Aoi's grandmother, who is not named in that scene.
- Naming: Part 1.5 quotes one prompt's short form "Aya" and identifies her as Ayano. Akari is identified as Aoi's younger sister. 小谷 and 小川 keep the identity grades given in Part 3.8.
- Attribution: where the V15/0160 speaker is discussed, the PROBABLE grade is stated. Agent IDs identify audit roles, not characters.
- No `UNNECESSARY_GENERICIZATION`, `AMBIGUOUS_REFERENT` or `INCORRECT_IDENTITY_OR_ATTRIBUTION` was found in the amended passages.
