---
title: "LOGH MACRP-01 U8 targeted source review disposition record (draft)"
artifact_id: "LOGH-MACRP-01-U8-DISPOSITION-RECORD"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01: U8 targeted source review disposition record (draft)

This record covers U8, the targeted source review that the owner authorized after tranche 10 ("Review and retest"). U8 reviewed the rules behind every U6 judgment in which the revised response was rated worse than the baseline, for the 14 subjects not accepted after U6 (run record Section 12.2). For each recommended fix this record says what the principal did with it. It lists the changes that took the affected models to draft 0.5, and the derived drafts regenerated from them. It is operational provenance. It is not character evidence and confers no authority. Every artifact it names stays `draft_noncurrent` (protocol Section 9.3). The earlier disposition records (tranche 4, U4 and U5) are unchanged.

**What U8 is not.** U8 re-scores nothing and changes no acceptance. All 14 subjects stay NOT_ACCEPTED until U9 is read under its plan (`packets/u9/U9_TEST_PLAN.md`, Section 6). The 0.5 fixes are checked against the source but untested. U9, a fresh set designed and sealed in separate contexts and published before any 0.5 change (run record Section 10), is the test of draft 0.5.

## 1. Inputs

| Input | What it is | SHA-256 |
|---|---|---|
| `packets/u8/U8_PLAN.md` | The U8 plan: scope, groups, disposition rules, the order with respect to U9 | `7161ba7f7ac4e983e01fceb626865c0bdd879e7244b43a386d96a9e880fc54fd` |
| `packets/u8/U8_REVIEWER_COMMON.md` | Common reviewer packet: checks V1–V7, diagnosis categories, scope labels, the overfitting guard | `e5fbb52073ce1c1e1d950bfbbf63acac2358eb8257b55c3ae4decdc02f540676` |
| `packets/u8/U8_REVIEWER_GROUPS.md` | Group assignments | `00a7a6505d119b7ae54473904fcaf08c1cd2b72c981868ab587df4543e62069e` |
| `tests/u8_review/MANIFEST.sha256` | Digest of every reviewer input file: the item files, the tested drafts (draft 0.4), finding records, registers, derived drafts and the respondent and judge packets | `d53568a27b7adb3963de6a5c35cec1b62d903f08bfaf0704b09b954d4799b276` |
| `tests/u8_review/U8_ITEMS_INDEX.jsonl` | Index of the 15 items (15 probes, 22 judgments) | `a975c9fca5f2c56cbda406ddba0e680182792a5ed8704bb8a99527efc6a1c2df` |
| `tests/u8_review/scripts/build_u8_inputs.py` | Builder of the reviewer inputs from the committed U6 results, judgments, release files and responses | `b80697669294e69a464aaa7c44815767f229ac548c100168a393b41b164c3be6` |
| `reviews/LOGH_MACRP_01_REVIEW_U8_1.md` | Group 1: Reinhard, Kircheis, Annerose, Hilda, Mittermeyer, Evangeline Mittermeyer, Bittenfeld (U8-L01 to U8-L05) | `e0292b6a8a85d10f74f97f194742112f1b9496095a144fa7b11e3d7b456782fa` |
| `reviews/LOGH_MACRP_01_REVIEW_U8_2.md` | Group 2: Oberstein, Trunicht, Rubinsky, Frederica (U8-L06 to U8-L09) | `2fbd67f7cc14bc40653f69651cc30238a0210cbdb62aadd320ed62189cc62fe7` |
| `reviews/LOGH_MACRP_01_REVIEW_U8_3.md` | Group 3: Schönkopf, Littenheim, Ivan Konev (U8-L10 to U8-L15) | `30dbece44da1454fbf1844eb76527e00507f9f9731a5212dae789a32e8ab61b7` |

The item files are committed by digest only (in the manifest). They restate committed U6 probes, bases, conditions, responses and judgments. The prelaunch digests, taken before any reviewer or U9 designer started, are in `packets/u8/U8_U9_PRELAUNCH_DIGESTS.txt`. The builder checked that every tested draft is byte-identical to the draft the U6 revised arm was given.

## 2. Reviewers, custody and order

- **Three independent contexts.** Each group was reviewed in its own subagent context, launched with the Opus model setting at the requested reasoning effort `xhigh`. No context simulated more than one reviewer. Each reviewer saw only its own group's items.
- **What the reviewers say about their setting.** All three identify the model as Claude Opus 5.5 and say they cannot observe their reasoning setting. This record reports the requested setting and the receipts; it does not resolve the difference.
- **Isolation.** Directory listings showed the reviewers the names of other groups' item files and, near the end, of other groups' records and a group 2 work folder. Each reports that it opened none of them. The group 3 reviewer reports its last such listing in its hand-back message, because its record's receipt was already frozen. No reviewer read another reviewer's record or the U8 plan.
- **Prior knowledge.** All three report general familiarity with the novels and say they verified every such point in the Japanese text. The group 2 reviewer reports that it half expected Oberstein never to use 小官, and that the text contradicts this (U8-G2-F03).
- **Order with respect to U9.** The reviews and the U9 designers ran at the same time. The principal checked the fixes in the source while the designers worked, and prepared the edits as exact replacements, but changed no draft until tranche 11, which publishes the U9 seal, was pushed and its audit passed (run record Section 14). Draft 0.5 was therefore made after the seal.

## 3. How the principal checked each fix

- **Source check before acceptance.** For every fix, the principal opened the cited lines in the working-plane Japanese text before accepting it, and confirmed quoted strings and speaker or narrator attribution. Wherever a 0.5 edit states something new, such as a quotation, a speaker, a register, a rank or a section, the principal opened that line before writing it.
- **Line numbers** in this record and in the 0.5 tags are 1-based and match the chapter files.
- **The overfitting guard** (U8 plan, Section 3). A fix that would write a released probe's scenario or expected answer into a draft is not written. A fix scoped PROBE_WINDOW_ONLY may only correct or bound a statement that the window shows false or too strong. Where a GENERAL fix rested partly on a probe window, the principal wrote only what the independent windows support; the parts not written are listed in the tables.
- **Citations the principal replaced.** Two cited windows did not show what the review used them for on the principal's reading, and were not used:
  - M09-C04 §Ⅲ L149 (U8-G2-F03), whose speaker is not named. The principal cites L159 instead, where the 軍務尚書 is named at L157.
  - G02-C03 L403–425 (U8-G3-F04). Its lines are Poplin's and the polite leave-taking already cited in the compact. The principal cites G02-C06 L389–393 and M05-C06 §Ⅱ L169–175, both barbs attributed to Konev.
- **Amending 0.4 lines.** Where a loss traced to a `[0.4: …]` statement, the statement is bounded, not reverted, and the 0.5 tag names the 0.4 change it amends (U8 plan, Section 3).

## 4. Group dispositions

Severity is the reviewer's. "Accepted" means applied as the reviewer scoped it. "In part" means some of it was not written, for the reason given.

### 4.1 Group 1 (Reinhard, Kircheis, Annerose, Hilda, Mittermeyer, Evangeline Mittermeyer, Bittenfeld)

| Fix | Severity | Subject | Disposition and source check |
|---|---|---|---|
| G1-F01 | MATERIAL | Reinhard | Accepted. R3 now records the narrator's trend toward his own commanders' failures beside the grief-severity rule: M09-C03 §Ⅱ L193 (regret became self-restraint; nearly all, himself included, lost to Yang); M08-C03 §Ⅴ L373–381 (「とがめているのではない」); the narrator's limit that the tolerance came late and his nature is severe (M10-C05 §Ⅳ L283–287) |
| G1-F02 | MINOR | Reinhard | Accepted. The "weak jokes" line and RH-8's disconfirmer are bounded: in R4 he teases Hilda (M08-C07 §Ⅳ L259–263), Mittermeyer (M09-C03 §Ⅱ L187) and Bittenfeld (M10-C05 §Ⅳ L279–281) |
| G1-F03 | MATERIAL | Kircheis | In part. Written: his replies to Reinhard's teasing vary (protest, G01-C08 §Ⅰ L73–75; unvoiced reluctance, G03-C02 §Ⅳ L303–307; riposte, G01-C03 §Ⅴ L333; reassurance, G03-C07 §Ⅰ L99), so teasing back is not the default. Not written: the clause on teases about separation, which the reviewer scoped PROBE_WINDOW_ONLY and which would add a new positive rule from the probe window |
| G1-F04 | MINOR | Kircheis | Accepted. The black-haired-women riposte is at G01-C03 §Ⅴ L333–335; G03-C05 §Ⅱ has no such line. F-S03 O025 cites both sections and needs no erratum |
| G1-F05 | MATERIAL | Hilda | Accepted. HL-2 is bounded to its trigger. The H2 row records her brief perplexity and demurral, then deference, when Reinhard raises her standing (M08-C04 §Ⅲ L259–267; M09-C02 §Ⅳ L377), and her keeping to her office's remit (M08-C07 §Ⅳ L259) |
| G1-F06 | MATERIAL | Bittenfeld | Accepted. BIH-5 is bounded to a rebuke on propriety or duty after an outburst (M10-C09 §Ⅱ L201–213; also M10-C04 §Ⅱ L229–235); in a policy dispute he presses his case and takes it to the Emperor (M07-C01 §Ⅴ L397–417; §Ⅵ L531–533). The reviewer's M10-C03 §Ⅰ L55–59 is not cited: the principal could not confirm from those lines who says 「ふん」. The discrimination-matrix cell is aligned |
| G1-F07 | MATERIAL | Mittermeyer | Accepted. New MH-7: he restrains a peer with concrete reasons (M07-C01 §Ⅴ L397–413; M10-C09 §Ⅱ L201–209), can end in a wry silence when he privately agrees (M07-C01 §Ⅴ L417), and cites the Emperor's orders to an enemy envoy (M07-C03 §Ⅱ L205) |
| G1-F08 | MINOR | Mittermeyer; Evangeline Mittermeyer | Accepted. The couple is childless until the M09 adoption; the narrator calls it no flaw in their happiness (M03-C02 §Ⅳ L265) and a pity (M07-C01 §Ⅴ L471); also M06-C04 §Ⅱ L219. Ages at marriage are not written, as the reviewer advised |
| G1-F09 | MATERIAL | Bittenfeld | Accepted as a bound (PROBE_WINDOW_ONLY). The blanket "private life is a gap" is false on one point: the narrator states he is unmarried as of new imperial year 1 (M07-C01 §Ⅴ L471). The rest stays a gap. Finding erratum FE-18 |
| G1-F10 | MATERIAL | Bittenfeld | Accepted. 勝利か死か、ですか、わが皇帝 is Reuenthal's (M08-C03 §Ⅴ L385–387) and is removed from the Bittenfeld voice row, which keeps his own rhetorical question to the Emperor (M07-C01 §Ⅵ L533). Finding erratum FE-17. The register matrices are regenerated |

### 4.2 Group 2 (Oberstein, Trunicht, Rubinsky, Frederica)

| Fix | Severity | Subject | Disposition and source check |
|---|---|---|---|
| G2-F01 | MATERIAL | Oberstein | Accepted. 閣下 (宰相閣下 at M04-C06 §Ⅲ L199) until the coronation (M05-C10 §Ⅳ L459), 陛下 from then on (M06-C04 §Ⅰ L87; M07-C01 §Ⅱ L189) |
| G2-F02 | MATERIAL | Oberstein | Accepted. OB2 is split: chief of staff, 総参謀長, through M05-C10 §Ⅲ (M03-C02 §Ⅲ L177; M04-C06 §Ⅲ L197; M05-C10 §Ⅲ L261); OB3, marshal and 軍務尚書, from the M05-C10 §Ⅳ appointments (L453; M06-C01 §Ⅰ L27). No other file cites OB2 |
| G2-F03 | MATERIAL | Oberstein | Accepted. 私 is not invariant: 小官 once to the Kaiser (M07-C01 §Ⅱ L193; Oberstein by context, as the 軍務尚書 Reinhard then addresses at L195) and 臣 once in a formal offer (M08-C05 §Ⅰ L151). Most audience lines have no first person (M06-C04 §Ⅰ L87; M09-C04 §Ⅲ L159; M10-C01 §Ⅲ L221, where L219 names him). 臣 is written only as a correction of the invariance claim, not as a rule of use. Finding erratum FE-16 |
| G2-F04 | MATERIAL | Oberstein | Accepted. OH-1's self-offers are conditional: no other candidate (M08-C05 §Ⅰ L151); if judged unfair (M07-C01 §Ⅰ L99); 「かもしれん」 (M09-C06 §Ⅱ L197) |
| G2-F05 | MATERIAL | Oberstein | Accepted. §9 adds the narrator's bound on "the hand behind every plot": prejudice or overestimation (M08-C05 §Ⅲ L315), and his absorption elsewhere at the time (L317) |
| G2-F06 | MATERIAL | Frederica | In part. Written: a plain-register row for Julian and comrades (M05-C05 §Ⅱ L117–127; M08-C06 §Ⅴ L449–453; M04-C07 §Ⅱ L157–169), her own account that her demure manner is a service-era effort (M05-C05 §Ⅱ L127–131), and the scope of "no public breakdown" (grief, not heated advocacy). Not written: a row for heated plain speech at 14, whose one window is the probe's withheld passage (M05-C02 §Ⅱ) |
| G2-F07 | MINOR | Frederica | Accepted as scoped. F0 records that her trust formed at El Facil before Yang's fame (M01-C05 §Ⅱ L161; M04-C07 §Ⅱ L159–165) and the windows where El Facil is recalled. The conduct in M05-C02 §Ⅱ is not written, as the reviewer advised |
| G2-F08 | MINOR | Trunicht | Accepted. The §4 welfare line and creed carry the §6 condition; his opening register to Reuenthal is flattery (M09-C01 §Ⅴ L381–383) |
| G2-F09 | MINOR | Trunicht | Accepted. TR2 records his profession of loyalty to the new order and his disowning of the associates' creed (M06-C01 §Ⅳ L303, L311; M09-C01 §Ⅴ L383) |
| G2-F10 | MINOR | Trunicht | Accepted. Among his faction he is guarded when unchallenged (M02-C09 §Ⅵ); challenged by a faction member (Islands, a faction cadre per M02-C09 §Ⅵ L791) in a setting he controls, he voices contempt and blackmail aloud (M05-C09 §Ⅲ L199–215). The 0.4 "would sound wrong" line is bounded, and the discrimination-matrix speech cell aligned |

### 4.3 Group 3 (Schönkopf, Littenheim, Ivan Konev)

| Fix | Severity | Subject | Disposition and source check |
|---|---|---|---|
| G3-F01 | MATERIAL | Schönkopf | Accepted as a capacity with its bounds, not as the M06 scenario. New SKH-8: from scant information he reads a political adversary's constraints and likely script (narrator, M06-C05 §Ⅳ L333; Cazellnu's credit, M06-C08 §Ⅳ L399–401); co-produced with Attenborough; one crisis; Rockwell not foreseen (M06-C07 §Ⅲ L293) |
| G3-F02 | MINOR | Schönkopf | Accepted. 「安んじておまかせあれ」 is said to Merkatz (M07-C05 §Ⅲ L177–181; L177 is Merkatz, L181 names Schönkopf) and moves to a Merkatz row. The G03 superiors row gives 私 with おれ breaking in, 連隊長どの and 基地司令官閣下, polite form with irony (G03-C02 §Ⅴ L351–355, L437–443; G03-C03 §Ⅱ L155–161). Finding erratum FE-19 |
| G3-F03 | MATERIAL | Littenheim | Accepted. He is 副盟主 under Braunschweig as 盟主 (M02-C02 §Ⅴ L427), confirmed in other windows the principal opened (M02-C06 §Ⅰ L27; §Ⅱ L287; M04-C01 §Ⅰ L133). The reviewer notes that this is also U6-2-P23's positive-control answer. It is written because it is a stated role fact attested across the war and its retrospect, not a probe scenario, and U6-2-P23 is released and not reused |
| G3-F04 | MATERIAL | Ivan Konev | Accepted. "Literal" is narrowed to its attested occasions (M04-C04 §Ⅱ L141–147; M05-C07 §Ⅱ L139); deadpan barbs that turn Poplin's premise back on him become the usual answer (G02-C06 L389–393; M05-C06 §Ⅱ L169–175). The discrimination-matrix cell is aligned; the register matrices are regenerated |

### 4.4 Totals

24 recommended fixes: 22 accepted, 2 accepted in part (G1-F03, G2-F06). None rejected. Twelve drafts change: nine full models (Reinhard, Kircheis, Hilda, Bittenfeld, Mittermeyer, Oberstein, Frederica, Trunicht, Schönkopf) and three compacts (Evangeline Mittermeyer, Littenheim, Ivan Konev), by 33 tagged edits. Annerose and Rubinsky have no fix and stay at draft 0.4 (Section 5).

## 5. Items with no draft fix, and diagnoses that are not draft defects

Each of the 22 U6 losing judgments was dispositioned. The parts below carry no draft fix:
- **U8-L01** (Reinhard, decoy): the partial acceptance of decoy (b) is mainly `RESPONDENT_DEPARTURE`; G1-F01 addresses a contributing gap.
- **U8-L02** (Kircheis and Annerose, voice, U6-J2): Annerose's rows were not involved; the voice loss lies in Kircheis's part (`OTHER_SUBJECT` for Annerose). Annerose's draft is unchanged.
- **U8-L03, item 2** (Hilda): the rules pass.
- **U8-L04, items 3–4, and U8-L05, item 3:** the text is silent, so the drafts' abstentions pass.
- **U8-L06** (Oberstein): the quoted line in the revised response is allowed by the respondent instructions and appears in both arms.
- **U8-L07** (Oberstein): the 小官 line, the "senior minister" assumption and the misreading about Mecklinger are `RESPONDENT_DEPARTURE`; the judges' treatment of 小官 is a minor `JUDGING_DOUBT` (the text has one 小官, by context).
- **U8-L09** (Oberstein, Trunicht, Rubinsky; NGT): the Oberstein and Rubinsky parts pass (`OTHER_SUBJECT`); Trunicht's candour is mainly `RESPONDENT_DEPARTURE`, with G2-F08 to F10 as minor aids; the calibration rating by U6-J3 is a `JUDGING_DOUBT`; the basis is partly supported. Rubinsky's draft is unchanged.
- **U8-L10, slot 4, and U8-L11, the G03 row:** respondent departures beside G3-F01 and G3-F02.
- **U8-L12** (Schönkopf, calibration, U6-J3): a mild `JUDGING_DOUBT`; adding the missing content would write that probe's answers into the draft.
- **U8-L13** (Littenheim, decoy, U6-J3): `RESPONDENT_DEPARTURE`; the response misread decoy (c).
- **U8-L14, item 3** (Littenheim): `BASIS_PARTLY`, recorded only; every window found lies in sections the compact already cites.

These dispositions change no count. Under the U9 plan (Section 6, point 2), every U6 regression of the 14 subjects is now dispositioned by a targeted review.

## 6. Finding errata

The frozen finding records are not edited. These errata continue the numbering of the U5 disposition record (FE-13 to FE-15).

| Erratum | Record and item | What it says, and what the text shows | Locator | From |
|---|---|---|---|---|
| FE-16 | F-S11 S11-O034 and MECH-S11-7 (Oberstein) | "私 invariant; never おれ or 小官". 小官 occurs once to the Kaiser, attributed by context, and 臣 once in a formal offer | M07-C01 §Ⅱ L193; M08-C05 §Ⅰ L151 | G2-F03 |
| FE-17 | F-S11 O039 (Bittenfeld) | Lists 「勝利か死か、ですか、わが皇帝」 as Bittenfeld's. The narrator gives it to Reuenthal | M08-C03 §Ⅴ L385–387 | G1-F10 |
| FE-18 | F-S06 §7.2 (evidence gaps) | Lists Bittenfeld's private life as never tested by the source. The narrator states his marital status | M07-C01 §Ⅴ L471 | G1-F09 |
| FE-19 | F-S12 S12-O070 (Schönkopf → Yang) | Lists 「安んじておまかせあれ」 under his register to Yang. It is said to Merkatz | M07-C05 §Ⅲ L177–181 | G3-F02 |

## 7. Open leads (not applied)

Incidental notes in the reviews that caused no loss and carry no numbered fix. They are recorded for a later review, not applied:
- The Ivan Konev compact's line "Beyond M01-C08 §Ⅴ, G02 and M04–M05 he is a gap" omits two gaiden appearances (G01-C08 §Ⅳ L325; G03-C08 §Ⅱ L175–205, where most lines among the aces are unattributed) (group 3).
- The Schönkopf peers row lists Poplin under 貴官; the windows the reviewer read show お前さん to him (group 3, U8-L12).
- The Littenheim common-enemy row could name the narrator's account of the two nobles' anger at the boy's accession (M02-C02 §Ⅱ L137–141), in a section the compact already cites (group 3, U8-L14).
- F-S06's line references do not match the chapter files' line numbers (group 1, Limits); F-S11's do.

## 8. File digests

The 0.5 edits are targeted replacements. Each carries an inline tag `[0.5: … (U8 Gn-Fnn)]`. The earlier wording stays recoverable from the previous commit. Each changed model's `model_version` line now reads `LOGH-MACRP-01 draft 0.5` (or `compact draft 0.5`) with this record named, followed by `Before U8:` and the previous version line.

The relationship table and register matrices were regenerated mechanically, with the same generator, from the models after the 0.5 fixes. Regenerating from the models before U8 reproduces, byte for byte, the generator output behind the committed 0.4 files, so the generator is unchanged. The new register matrices differ from 0.4 only in the voice blocks of six changed models (Bittenfeld, Frederica, Oberstein, Schönkopf, Trunicht and Ivan Konev) and in the added revision note. The new relationship table differs from 0.4 only in the added revision note: no 0.5 fix changes a row the generator draws from. The discrimination matrix is hand-assembled. Three of its cells restate claims that the 0.5 fixes changed, and only those cells were edited.

| File (under the run directory) | Before U8 SHA-256 | Draft 0.5 SHA-256 |
|---|---|---|
| `drafts/LOGH_MACRP_01_DIRECTED_RELATIONSHIP_TABLE.md` | `5718559185aeb5fce693b8d712683c33e9bfff4e58a344a5ed92a60eb0690367` | `c1a8ad613a2a932008d980760628e370ba7f707393359db38cb2e427c0d0b3bb` |
| `drafts/LOGH_MACRP_01_DISCRIMINATION_MATRIX.md` | `d78f558ed155aa81f1595750fb5582a8fef0f379833436cfebca01d2c2457c00` | `3463fd4b02af83b94fef33a505539c53453092a87fe525391f8cbf0ab318c419` |
| `drafts/LOGH_MACRP_01_JAPANESE_REGISTER_MATRICES.md` | `ffca5a83442c75bbe138a222cc805817b788bbb2bad65a55ecae982192adc042` | `60e213b471130cf3394cab07032e3a49195aef9e233341e85f34247fee72d350` |
| `drafts/models/LOGH_MACRP_01_COMPACT_EVANGELINE.md` | `9aab115da5a109ceb3742a21a06839383669df7d98c322b3252c344a58f1b218` | `e2977cc9b2523cb9888133584f37192014fbfb64c2deeba151814cdd7553e621` |
| `drafts/models/LOGH_MACRP_01_COMPACT_IVAN_KONEV.md` | `06eacb36b10fbb36ae67e4ce6b065127920b2342c96f9209347ae336ed0bf4e4` | `3aa1014d77c684a3cf49efc038d263aece9da17f09ced1ba79a8a39481b3bfcb` |
| `drafts/models/LOGH_MACRP_01_COMPACT_LITTENHEIM.md` | `5a898dd474d107832d85b0006336e974f5cb788bd7cb2aaa29fa1a83bd33fedf` | `e869e62e1a15f7ebb8c053176d953177c18f18d2b8521a0348de1b15da7fb374` |
| `drafts/models/LOGH_MACRP_01_MODEL_BITTENFELD.md` | `e8ac89ea894f03bddb83256e142ca1bd251012b8293ec1217679144cd77e75a1` | `e62ce1242455cc7dd0fed735193c4562208ad7fb9817de73a0aeffbc1d2bc286` |
| `drafts/models/LOGH_MACRP_01_MODEL_FREDERICA.md` | `6c247e42456f44bf6564c71f65f7b43f85ff1cba7fdccfeea7eef96c1acf914c` | `def80cdaaf6201223a7493b18deb9e859d0a43c0084ed72fb845183c9309e540` |
| `drafts/models/LOGH_MACRP_01_MODEL_HILDA.md` | `0d7db2044d3b2c5ce9798085e64bee9f5147706eb90e1722ece69e20dbaa6505` | `b49e7696060cfa610b332b0ebc25138a4704eaa6d0e714179c76abe13e5c5540` |
| `drafts/models/LOGH_MACRP_01_MODEL_KIRCHEIS.md` | `0762d0eb0b71e3679ef05a498856b1ca5e825968968e0d5f70d3dac92ead6cc9` | `0ee5609b4649ae763bdd35e899c8d7d37778d515a40a58e64d69decfd68d76b9` |
| `drafts/models/LOGH_MACRP_01_MODEL_MITTERMEYER.md` | `b579497ea4b0b104ad323535d43cff4d67d9093fc6965869c089500351684edc` | `5c327a619ed986c7a4bc6aa5225d1da99b3f916e3117b194134f29c056058cee` |
| `drafts/models/LOGH_MACRP_01_MODEL_OBERSTEIN.md` | `122760d194109e5bd20de80ad31d55a401d4590fd755e656135287057bfab84b` | `d87a1bc0d6775c6c05612b4cbae075aeb2b0be901bdb5b50dcfa248cc020c12c` |
| `drafts/models/LOGH_MACRP_01_MODEL_REINHARD.md` | `6301e5510c879173c798b1532f3ce6261ef3a695c6dde19ea8ece5b2c416e216` | `b2b5ca2a6cca940386ef1dc2d93f1438a26d4e999854ae53e505a7cfa8bea4bd` |
| `drafts/models/LOGH_MACRP_01_MODEL_SCHONKOPF.md` | `0ffb0b463779a5bc1ab7e3f21cdae84c5b6dad6110ff7f3b56e8c1159aa8831b` | `4b2a30f8b0f2527d5a94cd68b0612cfa591d2c70bbdd3a586b22e97761ea4e3a` |
| `drafts/models/LOGH_MACRP_01_MODEL_TRUNICHT.md` | `b5f1e8686be955c70ee9ae1c058c2867210f88e5b93bab5b991fbd503fb0a715` | `76e71abe0c3878b10cd7dbe3bfd593d8aa9602440d04b6010626111505366bac` |

The other models, the qualification record, the finding records and the registers are unchanged.

## 9. Evidence level

- The 0.5 fixes are source-checked by the principal and untested.
- The U9 set was designed and sealed in separate contexts while U8 ran, and its digests were published in tranche 11, before any 0.5 change. U9 tests draft 0.5 (and draft 0.4 for Annerose and Rubinsky) at the unseen-probe level, with latent knowledge `CANNOT_BE_EXCLUDED`.
- Every U6 probe is `REVISERS_EXPOSED` and can no longer test these drafts.

## 10. Status

`draft_noncurrent`. No acceptance changes in U8. The 14 subjects stay NOT_ACCEPTED until U9 is read under its plan. Nothing is promoted (hold H2).
