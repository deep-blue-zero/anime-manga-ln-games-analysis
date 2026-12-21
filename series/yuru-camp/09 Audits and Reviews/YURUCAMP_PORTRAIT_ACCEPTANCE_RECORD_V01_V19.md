---
title: Yuru Camp Individual Portrait Acceptance Record, V01–V19
artifact_id: YURUCAMP_PORTRAIT_ACCEPTANCE_RECORD_V01_V19
artifact_type: audit_record
series: YURUCAMP
status: active_provisional
source_boundary: Japanese main manga V01–V19 only
boundary_key: V01_V19
source_basis_commit: 7b2b7ef7dc22bf8d90beb8f66d9b3f4bc71b13cb
governing_standard: MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md §5.5.1
qualification_record: 04 Longitudinal Ledgers/YURUCAMP_CHARACTER_STATE_LEDGER.md#individual-portrait-acceptance--v01v19-recorded-2026-12-21
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
created: '2026-12-21'
updated: '2026-12-21'
---

# Individual portrait acceptance record, V01–V19

This record documents how 15 individual character portraits at the V01–V19 boundary were reviewed and accepted on 2026-12-21. It is the acceptance and integration record that initiation policy §5.5.1 requires before a qualified person is recorded `COMPLETE_AT_BOUNDARY`. The [Character State Ledger](../04%20Longitudinal%20Ledgers/YURUCAMP_CHARACTER_STATE_LEDGER.md#individual-portrait-acceptance--v01v19-recorded-2026-12-21) references it from each person's qualification outcome.

It records reviews and their provenance. It adds no finding about the source. Where the inputs disagree, the disagreement is recorded, not resolved.

## 1. Portraits covered

| ID | Portrait |
|---|---|
| YC-RIN | [Document 02](../05%20Full-Series%20Synthesis/02_SHIMA_RIN_CHARACTER_VOICE_SOLITUDE_AND_RELATIONSHIPS.md) (revised body) |
| YC-NADESHIKO | [Document 03](../05%20Full-Series%20Synthesis/03_KAGAMIHARA_NADESHIKO_CHARACTER_VOICE_CURIOSITY_AND_HOSPITALITY.md) (revised body) |
| YC-CHIAKI | [monograph](../05%20Full-Series%20Synthesis/Individual%20Portraits/YURUCAMP_YC-CHIAKI_V01_V19_CHARACTER_MONOGRAPH.md) |
| YC-AOI | [monograph](../05%20Full-Series%20Synthesis/Individual%20Portraits/YURUCAMP_YC-AOI_V01_V19_CHARACTER_MONOGRAPH.md) |
| YC-ENA | [monograph](../05%20Full-Series%20Synthesis/Individual%20Portraits/YURUCAMP_YC-ENA_V01_V19_CHARACTER_MONOGRAPH.md) |
| YC-TOBA | [monograph](../05%20Full-Series%20Synthesis/Individual%20Portraits/YURUCAMP_YC-TOBA_V01_V19_CHARACTER_MONOGRAPH.md) |
| YC-SAKURA | [monograph](../05%20Full-Series%20Synthesis/Individual%20Portraits/YURUCAMP_YC-SAKURA_V01_V19_CHARACTER_MONOGRAPH.md) |
| YC-AYANO | [monograph](../05%20Full-Series%20Synthesis/Individual%20Portraits/YURUCAMP_YC-AYANO_V01_V19_CHARACTER_MONOGRAPH.md) |
| YC-EMA | [monograph](../05%20Full-Series%20Synthesis/Individual%20Portraits/YURUCAMP_YC-EMA_V01_V19_CHARACTER_MONOGRAPH.md) |
| YC-MEI | [monograph](../05%20Full-Series%20Synthesis/Individual%20Portraits/YURUCAMP_YC-MEI_V01_V19_CHARACTER_MONOGRAPH.md) |
| YC-AKARI | [monograph](../05%20Full-Series%20Synthesis/Individual%20Portraits/YURUCAMP_YC-AKARI_V01_V19_CHARACTER_MONOGRAPH.md) |
| YC-RIN-GRANDFATHER | [monograph](../05%20Full-Series%20Synthesis/Individual%20Portraits/YURUCAMP_YC-RIN-GRANDFATHER_V01_V19_CHARACTER_MONOGRAPH.md) |
| YC-SAKI | [monograph](../05%20Full-Series%20Synthesis/Individual%20Portraits/YURUCAMP_YC-SAKI_V01_V19_CHARACTER_MONOGRAPH.md) |
| YC-OGAWA | [monograph](../05%20Full-Series%20Synthesis/Individual%20Portraits/YURUCAMP_YC-OGAWA_V01_V19_CHARACTER_MONOGRAPH.md) (short portrait) |
| YC-ODANI | [monograph](../05%20Full-Series%20Synthesis/Individual%20Portraits/YURUCAMP_YC-ODANI_V01_V19_CHARACTER_MONOGRAPH.md) (short portrait; accepted later on 2026-12-21, after the QA-K2 qualification ruling) |

## 2. Method

### 2.1 Roles

Each role ran in its own fresh context and wrote only to its own working folder. The working folders, briefs, logs and frozen copies of every review are kept outside this repository.

| Role | What it did | Model and effort (from the run log) | Original pages |
|---|---|---|---|
| Writer | Wrote a new portrait (12 people), or the reviser revised an existing document (Rin, Nadeshiko). Read original pages at full size and the project records at commit `7b2b7ef7`. | `claude-opus-5-5`; effort `high` where recorded | yes |
| Reviser | Applied fidelity and self-containment corrections. For the 12 new portraits the reviser was the same agent as the writer. | `claude-opus-5-5`; `high` where recorded | yes |
| Self-containment reader (S, S2) | Read only the portrait and a fixed question set; judged usability, not accuracy. S2 is a fresh reader on the revised text. | `claude-sonnet-5-5`; effort `medium` where recorded | none, by design |
| Fidelity reviewer (F) | Checked a sample of load-bearing claims against original pages at full size, with crops where needed. | `claude-opus-5-5`; `high` where recorded | yes |
| Fidelity recheck (F2, later rounds) | Rechecked the corrections and the new material. Every recheck round was run by the same agent as that person's first fidelity review. | `claude-opus-5-5`; `high` where recorded | yes |
| Adjudicator (two rulings) | Ruled on a disputed page from the pages alone, without the portraits. | `claude-opus-5-5`; `high` where recorded | yes |
| Coordinator | Wrote the briefs, ran the loop, applied a few named edits and confirmed final edits by diff. Not independent. | main session | — |

Some log entries record no effort value; none records a different one.

### 2.2 Self-containment review

The reader answered 14 fixed questions from the portrait alone (values and motives; typical and exceptional decisions; reasoning; speech; relationships; habits; change; a new comparable situation; evidence limits; identity and boundary; formative past; capacities; intimate matters; traceability of three claims) and checked six failure patterns, such as personality explained through links to other files. Each answer was graded `ANSWERED`, `ANSWERED_AS_UNKNOWN`, `PARTIAL` or `MISSING`. **PASS** means no `MISSING` answer and no `PARTIAL` on questions 1–9.

### 2.3 Fidelity review

The reviewer sampled the portrait's load-bearing claims (36–69 per portrait) and graded each against the original page: `SUPPORTED`, `SUPPORTED_NEEDS_QUALIFICATION` (SNQ), `WRONG_LOCATOR`, `MISATTRIBUTED`, `CONTRADICTED` or `UNSUPPORTED`, and listed omissions, marking any that distort the portrait. Any `CONTRADICTED`, `MISATTRIBUTED` or `UNSUPPORTED` claim, or a distorting omission, gives **FAIL**. Otherwise the verdict is **PASS_WITH_CORRECTIONS** (exact replacement text supplied) or **PASS**.

### 2.4 Loop and acceptance rule

After a failing or corrected review the reviser revised the text and listed every change; the fidelity reviewer then rechecked the corrections and the new material, normally reopening the pages. The loop repeated until the acceptance rule held:

- **self-containment:** S PASS, or S2 PASS on the revised text; and
- **fidelity:** F PASS; or PASS_WITH_CORRECTIONS with every correction applied and verified, either by a further fidelity round or by a coordinator diff showing that only those edits were made.

The accepted text of each portrait was frozen by SHA-256, and the files in this repository were written from those frozen copies (§6).

## 3. Results by person

Grade counts are for the first fidelity review: S = SUPPORTED, SNQ, WL = WRONG_LOCATOR, MIS = MISATTRIBUTED, CON = CONTRADICTED, UNS = UNSUPPORTED. "Pages" is the number of distinct original pages logged for the fidelity reviewer across all its rounds.

| ID | Self-containment | First fidelity review | Later fidelity rounds | Final edits verified by | Pages |
|---|---|---|---|---|---|
| YC-RIN | S FAIL (PARTIAL on Q1, 3, 8, 10; also 11, 12). S2 PASS, 0 deficiencies; read before round 2, after which 3 sentences changed | FAIL. 36 claims: S 27, SNQ 6, MIS 1, CON 2, WL 0, UNS 0; one distorting omission (V13/0050) | F2 FAIL: all first-round items fixed, but one new claim CONTRADICTED (§13 reading of V02/0107). Round 2 PASS: three sentences rechecked, compared without reopening the pages (all three had been opened at full size earlier in the recheck) | fidelity reviewer (round 2) | 82 |
| YC-NADESHIKO | S FAIL (PARTIAL on Q1, 3, 6, 8). S2 PASS, 0 deficiencies; round-2 edits came after | FAIL. 40 claims: S 35, SNQ 5, none in any other grade; one distorting omission (the lamp purchase, V06/0045–0046) | F2 PASS_WITH_CORRECTIONS (6 wording fixes; 23 new claims checked, none failing). Round 2 PASS, pages reopened, including the V08 race per the V08/0139 adjudication | fidelity reviewer (round 2); one optional hedge applied by the coordinator (§6) | 87 |
| YC-CHIAKI | S PASS (PARTIAL only on Q11, Q12). S2 PASS, 0 deficiencies; later edits one-line fixes | FAIL. 58 claims: S 46, SNQ 7, WL 2, MIS 2, CON 1, UNS 0 | F2 FAIL (one new MIS: a cast-list line given to Rin). Round 2 PASS. **Reopened** by the V08/0139 adjudication (§4.1). Round 3 PASS, V08/0127–0135 and 0139 reopened at full size | fidelity reviewer (round 3); one optional speaker tag applied by the coordinator (§6) | 78 |
| YC-AOI | S FAIL (Q6 PARTIAL). S2 PASS, 0 deficiencies | FAIL. 58 claims: S 40, SNQ 15, WL 1, CON 2, MIS 0, UNS 0; one distorting omission (her own V06 altitude lapse) | F2 PASS_WITH_CORRECTIONS (2 wording fixes) | coordinator diff: only those 2 edits | 73 |
| YC-ENA | S PASS, 0 deficiencies; no S2 (revision additions minor) | PASS_WITH_CORRECTIONS. 69 claims: S 55, SNQ 10, WL 4, none failing; claim 1 concerns the ledger record, not the portrait | F2 PASS, pages reopened | fidelity reviewer (F2) | 79 |
| YC-TOBA | S FAIL (Q4 PARTIAL; also Q12). S2 PASS; round-2 edits came after | FAIL. 62 claims: S 42, SNQ 14, MIS 2, UNS 2, CON 2, WL 0 | F2 PASS_WITH_CORRECTIONS (5) | coordinator diff: only those edits plus one optional countercondition; the coordinator also fixed one locator flagged by the writer (§6) | 72 |
| YC-SAKURA | S FAIL (PARTIAL on Q1, 3, 4, 6; also Q12). S2 PASS; round-2 edits came after | FAIL. 45 claims: S 35, SNQ 4, WL 2, CON 3, MIS 1, UNS 0; one distorting omission (V19/s110) | F2 PASS_WITH_CORRECTIONS (6) | coordinator diff: only those edits | 69 |
| YC-AYANO | S PASS, 0 deficiencies; no S2 (revision additions minor) | FAIL. 62 claims: S 47, SNQ 9, WL 3, MIS 1, CON 1, UNS 1 | F2 PASS_WITH_CORRECTIONS (6) | coordinator diff: only those edits | 70 |
| YC-EMA | S FAIL (PARTIAL on Q6, Q7; also Q12). S2 PASS (Q11, Q13 answered as unknown); round-2 one-line edits came after | FAIL. 55 claims: S 40, SNQ 10, MIS 2, UNS 3, CON 0, WL 0; one distorting omission (V16/s048) | F2 PASS_WITH_CORRECTIONS (4) | coordinator diff: only those edits, plus removal of a duplicated §12 paragraph | 73 |
| YC-MEI | S PASS (Q13 answered as unknown); no S2 | FAIL. 57 claims: S 43, SNQ 6, MIS 4, CON 1, WL 3, UNS 0 | F2 PASS_WITH_CORRECTIONS (3) | coordinator diff: only those edits plus one optional glossary rewording | 70 |
| YC-AKARI | S PASS (Q12 PARTIAL, outside 1–9); no S2, although the revision added Q12 material | FAIL. 64 claims: S 45, SNQ 11, MIS 3, WL 2, CON 2, UNS 1; one distorting omission (V13/0159) | F2 PASS_WITH_CORRECTIONS (3) | coordinator diff: only those edits | 53 |
| YC-RIN-GRANDFATHER | S FAIL (PARTIAL on Q1, Q6). S2 PASS; one round-2 one-line edit came after | PASS_WITH_CORRECTIONS. 64 claims: S 48, SNQ 9, WL 7, none failing; 16 corrections | F2 PASS_WITH_CORRECTIONS (1; 21 new claims checked) | coordinator diff, carriage returns stripped: only that edit | 75 |
| YC-SAKI | S PASS, 0 deficiencies (4 minor notes); no S2 | FAIL. 52 claims: S 38, SNQ 12, WL 1, CON 1, MIS 0, UNS 0 | F2 PASS_WITH_CORRECTIONS (7) | coordinator diff: only those edits | 48 |
| YC-OGAWA | S PASS (13 answered, 1 answered as unknown); no S2 | FAIL. 46 claims: S 36, SNQ 6, MIS 2, WL 1, CON 1, UNS 0 | F2 PASS_WITH_CORRECTIONS (1; the reviewer withdrew one item) | coordinator diff: only that edit; the coordinator confirmed that the short-portrait qualification still holds | 43 |
| YC-ODANI | S FAIL (PARTIAL on Q1, Q2; also Q12). S2 PASS, 0 deficiencies | FAIL. 42 claims: S 27, SNQ 11, CON 2, WL 2, MIS 0, UNS 0; 13 required corrections | F2 PASS_WITH_CORRECTIONS (four wording fixes, including one overreach left from a first-round correction); applied verbatim in round 2; one optional item not applied | coordinator diff: exactly those 4 changed lines | 45 |

**Outcome.** All 15 portraits meet the acceptance rule. Thirteen first fidelity reviews failed and were corrected through the loop; two (Ena, the grandfather) began at PASS_WITH_CORRECTIONS. Eight first self-containment reads failed, and each passed on a fresh S2 read.

**小谷's review.** The fidelity reviewer settled these attributions within the pages it opened: the glasses man is 小谷, VERIFIED in V13 (V13/0020) and carried to V19 through V19/s050; on V19/s097 the contact-sharing proposal and the refusal announcement are his (PROBABLE), 「そういうものかなぁ」 is his (VERIFIED), and the farewell 「縁があったら…穴場キャンプ場でね」 is UNCERTAIN; V19/s089 is a thought, PROBABLE (strong); 「中学生」 at V13/0012 is a sincere guess, PROBABLE; V19/s092 「リンちゃんも!?」 is Aya's, PROBABLE (strong). It found the qualification holds narrowly, at PROBABLE, with test 3 resting on V13/0012–0013, V13/0018, V19/s058 and s066, s089 and s097. Writer and reviser: `claude-opus-5-5`, `high`; S and S2: `claude-sonnet-5-5`, `medium`; F and F2: `claude-opus-5-5`, `high` (where recorded).

## 4. Adjudications

### 4.1 V08/0139: the race and the bet

**Why.** Three accounts of the V08 race disagreed. The existing qualification record said Chiaki "loses a bet to the children". The Nadeshiko fidelity recheck took the girl who protests to be Aoi. The Chiaki fidelity review took her to be Akari, and the accepted Chiaki text said Akari lost to Nadeshiko.

**Ruling** (an adjudicator who read V08/0127–0139 at full size, 18 pages, without the portraits):
- The runners were Nadeshiko, a shorter Kansai-speaking girl (P), and Chiaki. Nadeshiko won (VERIFIED). P came second (PROBABLE). Chiaki came last (VERIFIED) and owes juice to both (VERIFIED). Payment is not shown.
- P is not Aoi (PROBABLE). Her name is UNCERTAIN on the pages opened; she is most likely Akari. The figure who did not run is PROBABLE Aoi.

**What it settled.** Chiaki's acceptance was reopened: the round-2 accepted text said Akari lost to Nadeshiko, which the ruling contradicts. The reviser rewrote the race passage, and the fidelity reviewer accepted it in round 3 after reopening V08/0127–0135 and 0139; the reviewer recorded that its own first review had shared the error. The superseded Chiaki text is preserved outside the repository. The Nadeshiko portrait was also corrected to the ruling in its round 2. The repository record is corrected in CR134.

### 4.2 V19 pair: 小川 and 小谷 at V19/s089 and s097

**Why.** The 小川 qualification ruling (QA-O) and the 小川 writer disagreed on who speaks key balloons on V19/s089 and s097.

**Ruling** (an adjudicator who read 19 original pages, including V19/s089, s096–s098 and V13/0049–0054, without the portraits):
- The pair in V13 and V19 is the same (PROBABLE, strong). That {W, M} are 小川 and 小谷 is VERIFIED at pair level; which name belongs to which face is UNCERTAIN on the pages it opened (it did not open V13/0013 or 0020), with a weak lean to W = 小川.
- s097: M suggests sharing contacts; W refuses with the 「ドラマチック」 reason; M announces 「あえて教えてあげません」 (PROBABLE M) while W gives a thumbs-up. s089 (o) is M's thought (PROBABLE).
- V13/0053: the farewell is split; W begins it (VERIFIED) and M finishes it (PROBABLE).
- No repository record is contradicted.

**What it settled.** The 小川 portrait's attributions at s089 and s097 agree with the ruling, and the fidelity review settled independently in the same way. The ruling was later given to the second 小谷 qualification reader (QA-K2), which agreed with it on most balloons, disagreed on one s097 balloon, and raised the name-to-face grade to PROBABLE from V13/0013 and 0020 (Character State Ledger, 2026-12-21 section). The 小谷 portrait's fidelity review later found one credit in the ruling wrong: V19/s092 「リンちゃんも!?」 is Aya's (PROBABLE, strong), not the man's.

**s089 after PR review (2026-12-21).** An independent readback noted that QA-K2 counted 小谷's private wish to laze as a preference 小川 overrode. A bounded recheck by the 小谷 fidelity reviewer (F3, Opus 5.5 high; V19/s089 reopened at full size) upheld it. 小川 signs the pair up unasked (VERIFIED); his 「えっ」 is surprise, not objection (PROBABLE his, weak); the thought is private, so nothing is overridden. The portrait's s089 wording was corrected at ten lines, using F3's replacement text verbatim. F3 re-applied test 3 without the override reading: a short portrait stays qualified at PROBABLE, with a narrower margin (Character State Ledger, 小谷 entry).

## 5. Disagreements recorded, not resolved

- **V08/0139.** The adjudication ruled the pom-pom racer P not Aoi (PROBABLE) and left her name UNCERTAIN, because none of the 18 pages it opened prints a name. It asked for a naming page to be checked before any portrait relied on the name. The Akari and Chiaki portraits go one step further, as their fidelity reviews checked: P is Akari, PROBABLE, by costume continuity (striped pom-pom hat with horn-shaped clips, striped scarf, Kansai speech, あきちゃん for Chiaki) with pages that name her, chiefly V09/0130, where Nadeshiko addresses the same costume as あかりちゃん. The coordinator viewed V08/0139 and V09/0130 on 2026-12-21 and confirmed the match. Both portraits keep the name at PROBABLE and her second place at PROBABLE. The Nadeshiko recheck's earlier reading (protester = Aoi) is superseded by the adjudication. The claim ledger records this later grade as CR156 and keeps CR134 unchanged as the original ruling.
- **Ema's tablet.** The Ema portrait says how she paid is not shown on the pages its writer opened. The independently reviewed purchasing ledger (row PT-A43, reviewer CORRECT) records at V14/0109 that her parents paid half as an entrance gift and she plans to repay the rest from wages.
- **小川 at V19/s097, 「縁があったら…穴場キャンプ場でね」.** The 小川 portrait now grades it PROBABLE hers (lowered from VERIFIED after the §15.6 check; §8); the pair adjudication grades it PROBABLE 小川; QA-K2, the 小谷 portrait and its fidelity review grade it UNCERTAIN. The 小川 portrait also grades 「小谷君」 at V13/0013 VERIFIED as her line; QA-K2 grades that balloon PROBABLE. Apart from the s097 grade, the portrait was not edited on this point.
- **The V09 reading on Toba's 「まだ本当に大変な目…」.** The Toba writer's notes treat a V09 reading claim as in error, while the blind-audit reconciliation (R35) already records the blind item as the error and lets the V09 reading stand.
- **V14/0077 (Aoi, thought or speech).** The Aoi writer and the fidelity reviewer disagree; the reviewer says the page does not separate them.

## 6. Limits

- **What self-containment readers could not check.** They saw only the text, by design, and judged nothing about accuracy. Where the acceptance list notes edits after S2 (Rin, Nadeshiko, Chiaki, Toba, Sakura, Ema, the grandfather), those edits were not re-read for self-containment; for Aoi the list does not say whether the two final wording fixes came before or after S2; for 小谷, S2 read the first revision, and the four round-2 wording fixes came after it. Ena, Ayano, Akari, Mei, Saki and 小川 had no S2; Akari's revision added material on Q12 after S.
- **What fidelity reviewers could not check.** Each reviewer sampled 36–69 claims, not every sentence. Each portrait lists its record-only claims (taken from project records without reopening the page). Contact sheets and page indexes located pages but were never evidence. Rin's last round compared three sentences with pages viewed earlier in the same recheck, without reopening them.
- **Same authors, same reviewers.** For the 13 new portraits the reviser was the writer. Every recheck round was run by the same agent as the first fidelity review. Rechecks therefore tested corrections against a reviewer's own earlier reading, and could inherit its errors; the V08 case shows this happening and being caught only by an adjudicator. Rechecks were cued by the reviser's change lists.
- **Edits applied by the coordinator**, each named in the acceptance list and confirmed by diff:
  - Nadeshiko: an optional hedge in §13 suggested by the fidelity reviewer;
  - Chiaki: an optional PROBABLE speaker tag suggested by the fidelity reviewer;
  - Toba: an optional countercondition, and the §1 locator V04/0040 → V04/0041 flagged by the writer;
  - Ema: removal of a duplicated §12 paragraph;
  - Mei: an optional glossary rewording;
  - line-ending normalisation to LF for several accepted copies.
- **Edits made at integration** (2026-12-21, no change to any claim): pointers to working files outside this repository were rewritten as plain statements in the Ayano, Mei, 小川 and Toba monographs; the status lines on ID adoption in the Saki, 小川 and 小谷 monographs (for 小谷 also the qualification-status paragraph and the source-routes line naming the ledger record) were updated to say the ledger adopted the IDs and recorded the outcomes; front matter was set to `active_provisional` with an `acceptance_record` key; Documents 02 and 03 kept their front matter with `updated` set. The frozen copies are otherwise reproduced byte for byte after line-ending normalisation.
- **Coordinator.** The coordinator had seen earlier outcomes and records and is not independent.
- **Isolation** was enforced by instructions, not a technical sandbox.

## 7. Accepted-text identities

SHA-256 prefixes (16 hex) of the frozen accepted copies from which the repository files were written:

| ID | Prefix | ID | Prefix |
|---|---|---|---|
| YC-RIN | `620a99df03adee5f` | YC-AYANO | `41e9a680bef2e23d` |
| YC-NADESHIKO | `30d97b0536cc16cf` | YC-EMA | `b2e64e81466fdb37` |
| YC-CHIAKI | `609108bef37a5274` | YC-MEI | `679eb2982e436960` |
| YC-AOI | `8d486038cd23bcb0` | YC-AKARI | `e2f7ed8e2a13f0e0` |
| YC-ENA | `941395b7302fdbdc` | YC-RIN-GRANDFATHER | `a5ed0e8d9eb0c458` |
| YC-TOBA | `c7767dafda54610b` | YC-SAKI | `95d7e6465a2fa08b` |
| YC-SAKURA | `b509a0d6b5074d32` | YC-OGAWA | `57ec8e8d54c19920` |
| YC-ODANI | `323541e5ff8440d4` | | |

The superseded round-2 Chiaki copy (`70a89cfc5e731a65`) is preserved outside the repository.

The identities above are those of the texts as accepted. The repository texts differ from them by the corrections listed in §8.

## 8. Name-and-reference check (§15.6) and post-acceptance corrections

Recorded 2026-12-21, after PR review noted that this round lacked the bounded check required by §15.6 of the analytical handoff contract.

**Method.** Three checkers (`claude-opus-5-5`, effort `high`) each took a set of portraits and applied §15.6(1)–(3) to the integrated texts. Each read its portraits in full, which exceeds the minimum sample. None had seen the coordinator's notes or the reviews.
- N1: Documents 02 and 03, 咲 and Rin's grandfather. It opened 14 pages.
- N2: Chiaki, Aoi, Akari, Ena and Toba. It opened 20 pages.
- N3: Ema, Mei, Ayano, Sakura, 小川 and 小谷. It opened 15 pages.

Pages were opened only where an attribution or identity looked wrong or ambiguous. The coordinator also viewed V03/0148 and V04/0027, which confirmed the two largest attribution findings. All front-matter IDs match the Character State Ledger. Two names the 2026-12-04 record left unchecked are now page-checked:
- 瑞浪: the V14/0132 badge, and Sakura's 「瑞浪さん…だったわよね」 at V16/s054;
- 桜さん: V07/0012.

**Classification (sampled scope above).**
- `JUSTIFIED_ROLE_REFERENCE`: family and staff labels where the pages give no name (Rin's father, Nadeshiko's parents, the grandfather's neighbour, the 先輩 at V17/s044).
- `SOURCE_REQUIRED_ANONYMITY`: the strangers who are never named stay unnamed.
- `KNOWLEDGE_BOUNDARY_REQUIRED`: 咲 is unnamed before V08/0045, and the Rin and grandfather texts now say so; 遥 is unnamed in V18; Sakura before V07/0012; Ena as a stranger to Ema in V13.
- `UNNECESSARY_GENERICIZATION`: 小川 and 小谷 appeared only as "a camper" or "the pair" in Rin's document and the Ayano portrait; Mei was unnamed in the Ema portrait where V14 names her; 遥 was "the classmate" in the Ayano portrait. Names were restored.
- `AMBIGUOUS_REFERENT`: unclear "she" or "their" (Chiaki, the grandfather, Sakura); unglossed 綾, Aya and 瑞浪; "Mother's consent" in Rin's document, meaning Nadeshiko's mother; "Saki's album"; the two dogs called はんぺん; "a false etymology for Nadeshiko". All were resolved.
- `INCORRECT_IDENTITY_OR_ATTRIBUTION`: corrected as listed below.

**Substantive corrections (errata).** Each changes an attribution, grade or claim. Each was checked on the page by the checker named, and the two marked * were also viewed by the coordinator.
1. **Chiaki, 大町* (N2; V04/0026–0028).** 大町先生 is the 登山部 adviser who approved the circle's fire, not the circle's earlier adviser, and 大町's gender is not established. Toba became the circle's adviser at V04/0028, not V06. Eight places were corrected. The full names 鳥羽美波 and 犬山あかり are now marked as paratext-only.
2. **Aoi, V03/0148* (N2).** 「ちょっと残念。」 is Nadeshiko's; Aoi is not on the page. The claim that Aoi "accepts Rin's refusal" was removed in three places.
3. **Toba, V08/0101 (N2).** 「お酒はまだだめです」 is spoken by a student who is PROBABLE Aoi, not Nadeshiko.
4. **Toba, V18/s162 (N2).** The project record identifies the doorway figure as Ena (JV58). The audience is Nadeshiko, with Chiaki co-presenting.
5. **Akari and Ena (N2).** Three lines that read as VERIFIED are PROBABLE: the ホラ吹き姉妹 speaker (Rin, V08/0092); the tombolo explainer (Ena, V09/0064); the 「なんだこの姉妹」 thinker (Rin, V09/0065). Ena's two summary sentences now carry these exceptions.
6. **Aoi address table (N2).** The V18/s160 speaker is marked UNCERTAIN, as in the portrait's own §13.
7. **Ema, Mei (N3; V14/0086, 0147, named at V14/0070 and 0128).** The V14 friend is Mei. The V13 friend and the V17 message partner remain PROBABLE Mei.
8. **Ayano (N3; V18/s064).** The grandfather is minding a sick neighbour's dog, not his own.
9. **小川 (N3; V19/s050, s097).** She tells 綾 that Rin picked up the rubbish; the old text could be read as crediting it to 綾. The V19/s097 farewell is lowered from VERIFIED to PROBABLE hers, because the short tail leans toward 小谷's torso.
10. **Rin's document (N1, with the 小谷 fidelity review).** In the s097 exchange, 小谷 doubts 小川's reason aloud (VERIFIED) before announcing the nonexchange (PROBABLE); "adopts" was removed. The V19/s093 eyewitness is named as 小谷.
11. **Nadeshiko's document (N1).** The routes table now gives the V08 opponent as PROBABLE Akari, matching its §7 and §13. The "child" reading is no longer marked for revisiting, because CR134 lets it stand.
12. **小谷 (N3).** The meetings are about five weeks apart (31 March; 3–4 May, PROBABLE), in place of "no in-story interval".

**Other corrections from PR review, 2026-12-21.**
- 小谷, s089: wording corrected (§4.2).
- §5, V08/0139: reconciled with the portraits, which identify P as PROBABLE Akari by costume.
- Chiaki: Akari's second place is marked PROBABLE.
- Purchasing ledger PT-A43: the ~¥10,000 price belongs to the earlier phone-linked pen tablet (CM140), so the later tablet's price is unknown.
- Ledgers: wording about review status and working files was revised.

**Referred, not changed.**
- The V19/s064 detail of what 小川 holds: the 小谷 portrait has her ladling, the 小川 portrait has a jar. Either way it is the same person, and the page was not checked.
- PACTRIH rows that cite Document 02's former heading anchor "11. Attention, memory and the limits of this account" are left to the PACTRIH assessor.

**Limits.**
- Each checker opened pages only where something looked wrong. Many cited locators were checked against records and the other portraits, not reopened.
- N2 notes that the Aoi portrait's record-only routes were not reopened apart from V03/0148, which was wrong, so similar errors may remain.
- The corrections themselves were not re-reviewed for self-containment or fidelity.

The three checkers' records are kept with the working records outside this repository.
