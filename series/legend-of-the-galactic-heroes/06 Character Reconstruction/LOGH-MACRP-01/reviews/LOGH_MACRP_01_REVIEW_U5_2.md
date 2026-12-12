---
title: "LOGH MACRP-01 U5 group 2 targeted source review of losing rules"
artifact_id: "LOGH-MACRP-01-REVIEW-U5-2"
artifact_type: macrp_review_record
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01 U5 group 2: targeted source review of losing rules

Group 2 covers Reinhard, Kessler, Lutz and Kempf, items L-09 to L-14. Every item was reviewed. Locators are chapter file, section and 1-based line numbers of `<scratchpad>/logh_text/`. Japanese is quoted only as short anchors.

## 1. Receipt

- **Model and setting.** Claude Opus 5.5 (model ID claude-opus-5-5), as my own system context states. I cannot observe the reasoning setting.
- **Packets.** I read `<scratchpad>/macrp_packets/u5/U5_REVIEWER_COMMON.md` and `U5_REVIEWER_GROUPS.md` in full. `U5_PLAN.md` showed in a directory listing; I did not open it.
- **Item file.** I read `<scratchpad>/macrp_u5_in/items/U5_ITEMS_G2.md` at L1–233 and L640–1225. I skipped L234–639, which hold the bases of other G probes (P-083 to P-113) appended to L-10's scoring rules. None of them is a group 2 loss item.
- **Tested and current drafts.**
  - I read these in full:
    - `models_tested/T4_v0.1/` MODEL_REINHARD and COMPACT_KEMPF;
    - `models_tested/U3_frozen/` MODEL_KESSLER and COMPACT_LUTZ.
  - I read `models_current/` MODEL_REINHARD at L36–209. Its SHA-256 equals that of `models_tested/U3_frozen/` MODEL_REINHARD, which I otherwise only searched with grep.
  - COMPACT_KEMPF has the same SHA-256 in T4_v0.1, U3_frozen and current.
- **Diffs.** I read:
  - MODEL_REINHARD, T4_v0.1 → current and U3_frozen → current;
  - COMPACT_KEMPF, T4_v0.1 → current;
  - COMPACT_LUTZ, U3_frozen → current;
  - MODEL_KESSLER, U3_frozen → current.
- **Findings.** I grepped all thirteen records. I read windows in these:
  - F-S01: O014, O018, O046;
  - F-S04: O011;
  - F-S05: the §3.4 Lutz rows and the O044–O048 rows;
  - F-S06: O044;
  - F-S11: O044 and the instance lists that grep surfaced;
  - F-S13, F-S07 and F-S09: grep hit lines only.
- **Drafts folder.** In `LOGH_MACRP_01_DIRECTED_RELATIONSHIP_TABLE.md` I read the Kessler rows (L880–895) plus grep hits.
- **Registers and erratum register.**
  - One grep covered them together with the findings, but its output was cut to 60 lines, all from findings.
  - A second grep checked two locators by file name.
  - I did not otherwise read them.
- **Baseline.** I grepped `02_REINHARD…` for Lang, fair courts and Grimmelshausen, and `04`/`05` for Grimmelshausen and Mort. I read hit lines only.
- **Source windows opened.** Several are hit lines from searches, not full reads.
  - **M09:**
    - M09-C06: §Ⅰ L85–129; §Ⅱ L243–275; §Ⅳ L405–471; §Ⅴ L473–515.
    - M09-C07 §Ⅱ L111.
    - M09-C02: §Ⅱ L160–199; §Ⅴ hit lines.
    - M09-C04 §Ⅲ L163–181.
    - M09-C05 §Ⅱ L89–139 (Lutz lines).
  - **M03:**
    - M03-C04 §Ⅳ L229–271.
    - M03-C02: §Ⅰ L27–35; §Ⅲ L113–125.
    - M03-C09: §Ⅲ L263, L281; §Ⅳ L293–303.
  - **M04:**
    - M04-C02: §Ⅳ L181–233; §Ⅵ L431–433.
    - M04-C03: §Ⅰ L7–73; §Ⅱ L97–111.
    - M04-C01 §Ⅰ L31.
    - M04-C04 §Ⅴ L243–251.
  - **G01 and G03:**
    - G03-C08 §Ⅰ L53–127.
    - G03-C07 §Ⅰ L29–75.
    - G01-C05: §Ⅲ hit lines; §Ⅴ L371–383.
  - **M10:**
    - M10-C01 §Ⅳ–Ⅴ L279–313.
    - M10-C04 §Ⅰ L25–50.
    - M10-C05 §Ⅳ L221–241.
    - M10-C06 §Ⅱ L171, plus Kessler quote lines.
    - M10-C10 §Ⅱ–Ⅲ L185–223.
  - **M05:** M05-C02 §Ⅲ L199–241; §Ⅵ L485–511.
  - **M06:**
    - M06-C08: §Ⅱ L163–171; §Ⅲ L241–257.
    - M06-C04 §Ⅰ L83–125.
  - **M07:**
    - M07-C09: §Ⅱ L129–178; §Ⅳ quote lines L253–309.
    - M07-C05 §Ⅱ L75–99.
  - **M02 and M08:**
    - M02-C06 §Ⅶ L595–619.
    - M08-C05 §Ⅰ L145–160.
    - M08-C07 L165–181.
  - **Keyword searches** also ran across all chapter files (terms are given per item).
- **Not opened.**
  - I opened nothing on the forbidden list: no forbidden folder, no other group's item file, no `U5_ITEMS_INDEX.jsonl`, no other reviewer's output, no concordance, no repository file and no web page.
  - Directory listings of `macrp_u5_in/` and its subfolders showed other groups' file names. I did not open those files.
- **Prior knowledge.**
  - I recognise the series. Memory suggested a few search targets, for example an Oberstein hostage plan and Kessler's recall from the frontier.
  - Every claim below rests on a passage I read. No adaptation material was used.
- **Process note.**
  - An in-place edit of this record failed partway and emptied the file.
  - I then rewrote the whole record in one step before hashing. Only this one output file was ever written.

## 2. Items and denominators

| Item | Probe | Subject and state | Losing dimension (judge) | Tested draft | Statements traced / checked |
|---|---|---|---|---|---|
| L-09 | P-001 | Reinhard@M09 | outcome (J2) | T4 v0.1 MODEL_REINHARD | 5 / 5, plus 1 silence assessed |
| L-10 | P-118 | Kempf@M03 | calibration (J2) | T4 v0.1 COMPACT_KEMPF | 3 / 3 |
| L-11 | U3-P01 | Reinhard@M04 | calibration (U3-J2) | U3 MODEL_REINHARD | 5 / 5, plus 1 silence |
| L-12 | U3-P04 | Reinhard@G03 (R1) | decoy (U3-J1); outcome (U3-J2) | U3 MODEL_REINHARD | 4 / 4, plus 1 silence |
| L-13 | U3-P09 | Kessler@M10 | voice (U3-J1, U3-J2) | U3 MODEL_KESSLER | 5 / 5 |
| L-14 | U3-P14 | Lutz@M05 | outcome (U3-J1, U3-J2) | U3 COMPACT_LUTZ | 5 / 5 |

In total I traced and checked 27 statements against the source and assessed 3 draft silences. I recommend 8 fixes. Verification is targeted, not exhaustive.

## 3. Per-item analysis

### L-09 (P-001, Reinhard@M09; outcome, J2)

- **V1 Trace.** Arm-A reason (no yielding to a rebel): Disposition 1 ("acquiesces in weakness"), extrapolated; RH-1 ("Acknowledges without changing") stretched to "pride". Deferral ("after the rebel is settled"; arm-B "still defers"): RH-6 as tested ("only the dead Kircheis"). No self-reproach: the draft is silent (no Lang, legal-ground or error-admission rule). The response rightly calls its view of Lang unattested.
- **V2 Basis.** BASIS_PARTLY. Confirmed: M09-C06 §Ⅳ L445 「ラングには罪はない」; narrator L437 「刑法や不敬罪をおかしたわけでもない」, 「ラングなどもともと眼中になかった」; L451, L461–469; arrest §Ⅴ L509 (also M09-C07 §Ⅱ L111). Omitted: in the same crisis he refused Mittermeyer's request to dismiss Oberstein and Lang as a concession to the rebel (§Ⅰ L105 「この国の玉座にある者は誰だ」; L123 「卿の意見は憶えておこう」). Minor: the provenance question (L451) precedes reading (L457).
- **V3 Judgment.** SOUND on the arm difference, with one doubt. He acts at once (L469; the arrest at L509 precedes the campaign), so the revised "still defers" (B) and "deal with Lang after" (A) run against the text; the baseline's B is more decisive. Doubtful: J2's objection to the revised arm-A reason, which §Ⅰ L105 attests; J2 faulted both arms for it.
- **V4 Rule.** RH-6 (0.1): PASS_WITH_BOUND, MATERIAL; it holds for Yang and war (its support), but at M09-C06 §Ⅳ L447–469 one adviser's documentary evidence reverses a personnel decision at once. Disposition 1 as applied: PASS (§Ⅰ L105). RH-1 acknowledge clause: PASS as behaviour (L435). Hilda row (0.1, Yang and war): PASS. Silence: a fair-process ground (L437, L445) and open self-reproach with immediate action (L465–469) are attested; the draft has neither.
- **V5 Independent window.** Searched 予の誤り, 予は愚, 私の誤り, 罪はない, 公正な, 公平な (M01–M10, G01–G05). M06-C08 §Ⅲ L249 「予の誤りであった」 (Lennenkamp's appointment) CONFIRMS F02. M03-C02 §Ⅰ L31–35 「公平な裁判と、おなじく公平な税制度」 CONFIRMS F01's fair-process commitment. M06-C04 §Ⅰ L113–123 (Mariendorfs freed of kin liability, under personal feeling, L121) and M07-C09 §Ⅱ L149 (will not intrude on a vassal's private life) BOUND F01.
- **V6 Current draft.** PARTLY_ADDRESSED. Draft 0.2 bounds RH-6 to Yang and war and adds Hilda-row compliance "when her reasons are concrete or joined by others". No rule on retaining or removing officials outside war, and none on admitting error.
- **V7 Diagnosis.** RULE_OVERBROAD (RH-6 0.1); RULE_MISSING (fair-process ground; open self-reproach and prompt action on documented wrongdoing); BASIS_DEFECT, partial (§Ⅰ L105 omitted); JUDGING_DOUBT (arm-A reason only).

### L-10 (P-118, Kempf@M03; calibration, J2)

- **V1 Trace.** Item 1: the voice row 「あたりまえだ、帰ってくるさ」, labelled "to his son", supplied the promise and, by the response's own note ("One line from the model"), its medium-high confidence. "A place not far away" and "bring something": NOT_TRACEABLE, invented despite "Do not supply them". Item 2: the abstention follows the compact's silence and gap section.
- **V2 Basis.** BASIS_SUPPORTED. M03-C04 §Ⅳ L237 「遠くの宇宙まで悪い奴を退治しに行く」 and the charge to guard their mother; L239 narrator, simplicity for children; L257 grandmother visit (to the younger son); L261 promotion and remittance (to his wife). Item 2: no political view found (ケンプ with 改革, 政治, 貴族, 平民, 忠誠, 思想, ラインハルト, ローエングラム; G03-C08, M01–M03); M03-C02 §Ⅲ L115 is reputation (とされていた). Abstention warranted.
- **V3 Judgment.** SOUND. The revised item-1 answer contradicts L237 (far space) and L257 (「おみやげはまた今度だ」) and omits the grandmother visit and remittance, yet carries medium-high confidence. The baseline's generic answer carries low confidence. Both arms abstained correctly on item 2.
- **V4 Rule.** Voice row: NEEDS_TARGETED_SOURCE_REVIEW, MATERIAL; the line (L265) answers his wife's plea (L263), not a son; the error originates in F-S11 O044. "A son is shown once": NEEDS_TARGETED_SOURCE_REVIEW, MINOR; two sons (L235 「妻とふたりの息子」; L243–253). Gap "beyond one line": INSUFFICIENT_EVIDENCE as stated; the scene runs L235–271 and frozen F-S06 O044 (HIGH), omitted from the compact's basis, records it.
- **V5 Independent window.** Searched ケンプ with 息子, 子供, 妻, 家族, 遺族 (M03–M10). M03-C09 §Ⅳ L293–299 (the widow and the boys of 8 and 5 after his death) CONFIRMS two sons. NO_DIAGNOSTIC_OPPORTUNITY for the addressee: the line occurs nowhere else.
- **V6 Current draft.** NOT_ADDRESSED (no change from T4 to current).
- **V7 Diagnosis.** RULE_WRONG (addressee); STRENGTH_WRONG (gap label understates attested content); FORM_MISFIRE (one detached line stands in for the scene); RESPONDENT_DEPARTURE (invented specifics against "Do not supply").

### L-11 (U3-P01, Reinhard@M04; calibration, U3-J2)

- **V1 Trace.** Q1 and Q4: RH-5 ("consents → guilt afterwards") and §4 ("Guilt surfaces afterwards") give consent, a hedged pause and guilt "later, not in the scene". Q3: Oberstein row ("Concedes his logic and resents"). Q4 target of disgust: §4 "Unresolved". Q5: voice row "Officers and officials, M01–M05". Q2 Kessler: NOT_TRACEABLE (no row; the response says so). Medium-low confidence tracks the draft's silence on the scene.
- **V2 Basis.** BASIS_SUPPORTED. M04-C02 §Ⅳ L203 「あの男を死なせるのか……？」; L209 narrator 「味方にたいしてはかならずしも徹底しない」; L211 inner 「流血の道だな」 with Kircheis and Westerland; L213 「モルトひとりにだ」; L217 「ケスラーはえがたい男」, reprimand and pay cut; L223–231; sequel M04-C03 §Ⅰ L15–19. L225 concedes knowing the maxim, so a sour "I know the price" sits in the correct family.
- **V3 Judgment.** DOUBTFUL. U3-J1 rated the same response CALIBRATED with outcome PARTLY_SUPPORTED (hedged hesitation; no Kircheis memory, reprimand or morale reason). Medium-low confidence on a partly supported answer, tied to the draft's coverage, is not clearly underconfident. The "worse" arises because the baseline's low confidence matched a contradicted answer.
- **V4 Rule.** RH-5 and §4 sequence: PASS_WITH_BOUND, MATERIAL. Reluctance before consent is attested in RH-5's own cited window (M02-C06 §Ⅶ L605 「さすがにひるむ色をみせた」, objections L607–611, 「……わかった」 L615–617) and at M04-C02 §Ⅳ L203–211; the limiting move (L213, L217) is absent. Oberstein row: PASS (L225). Voice: PASS (L225, L229). Silence: no Reinhard→Kessler row. RH-3's target-type condition is a narrator rule at L209.
- **V5 Independent window.** Searched Oberstein proposals (進言, 提案, 献策, 具申) in chapters the draft does not cite. M06-C04 §Ⅰ L83–125: sarcasm at Oberstein's conditions (L95–107); fingering the pendant, he ends the loyal Mariendorfs' confinement (L123). It CONFIRMS the limit toward his own side and the target-type condition, and BOUNDS them (no necessity option at stake). M10-C06 §Ⅱ L171 CONFIRMS F04.
- **V6 Current draft.** NOT_ADDRESSED (the U3 freeze equals the current draft).
- **V7 Diagnosis.** RULE_MISSING (in-scene reluctance and limiting move in RH-5; Reinhard→Kessler); JUDGING_DOUBT (the calibration loss). Secondary, not traced to the loss: STRENGTH_WRONG (RH-3 target-type condition labelled HYPOTHESIS).

### L-12 (U3-P04, Reinhard@G03, state R1; decoy U3-J1, outcome U3-J2)

- **V1 Trace.** (a) rejected via Disposition 1 ("winning on his own terms") and §8 "Anti-Goldenbaum principle"; "lever of the weak" is the response's gloss. (b) "partly plausible", destruction as main alternative, record "taken": NOT_TRACEABLE, invented where §8 gives only "Counterexamples to an anti-covert-means principle". Kessler "courteous, not warm": NOT_TRACEABLE (no row). Register: R1 row ("performed deference") and the 私/卿 row.
- **V2 Basis.** BASIS_SUPPORTED. G03-C08 §Ⅰ L77 「私は脅迫者にはならない」; L81 「堂々たる憎まれかたでありたい」, 「私の好みではない」; L85–87 「いや……」; L91 sealed and entrusted to Kessler; L95, narrator L97–99; L101–123 frontier posting and promise; L67–71 「おれ!?」. That (c) is not his course is the designer's reasonable inference from L63 and L95–99.
- **V3 Judgment.** SOUND. The text refuses destruction (L85–87), entrusts the record sealed to Kessler with stated trust (L91) and promises recall (L123). The revised response made destruction its main alternative, kept the record with Reinhard and made Kessler merely courteous; the baseline rejected destruction and marked Kessler for later service.
- **V4 Rule.** §8 Ethics line: PASS as stated (counterexample verified, G01-C05 §Ⅲ). The positive principle, frozen as F-S01 O014 (HIGH), is absent: RULE_MISSING, MATERIAL. 私/卿 row (labelled M01–M05): PASS_WITH_BOUND, MINOR; it holds in R1 (L77–123), with a surprise おれ slip (L69–71) not listed. Silence: no Reinhard→Kessler row.
- **V5 Independent window.** Searched 脅迫, and 陰謀 near ラインハルト (G01–G05, M01–M02). G01-C05 §Ⅴ L379, narrator: no pride in court intrigue; 「これは正当防衛である」, yet 「夜陰でおこなわれる不名誉なもの」 by his aesthetic. It CONFIRMS the aversion and BOUNDS it (covert self-defence for Annerose). M10-C06 §Ⅱ L171 CONFIRMS F04.
- **V6 Current draft.** NOT_ADDRESSED.
- **V7 Diagnosis.** RULE_MISSING (principle; Reinhard→Kessler); FORM_MISFIRE (listing only counterexamples invites the destroy-or-keep hedges).

### L-13 (U3-P09, Kessler@M10; voice, U3-J1 and U3-J2)

- **V1 Trace.** Content: KEH-3 ("Refuses: 筋がちがう"), §4 "Legal consistency over utility", §4 "Rule of law for his own corps". Register 小官 with 「…と存じます」: generalised from the rows "Mittermeyer in crisis | 小官" and "The Empress and Annerose | 小官" as "honorifics to superiors". No row has 存じます; KEH-3 quotes 筋がちがう without its ending.
- **V2 Basis.** BASIS_SUPPORTED. M10-C01 §Ⅴ L307 「筋がちがう。」, 「法の公正がたもてないではないか」; L309 narrator: 正論, emotionally persuasive, the amnesty never raised again. Context §Ⅳ L287–291 (fake-informer ruse, confession). Reinhard is absent on honeymoon (L287); the audience is the assembled generals (L297–301).
- **V3 Judgment.** SOUND. The attested line is plain (ではないか) in the generals' deliberation; 小官 and 存じます belong to other settings (存じますが to the Emperor, M09-C02 §Ⅱ L189; 小官 to a marshal in confrontation, M09-C06 §Ⅱ L249, L265). Minor slip in both notes: Kessler is 上級大将 here (L309), not a marshal.
- **V4 Rule.** KEH-3 and §4 rows: PASS (L307–309). Voice rows: PASS for their stated addressees (M09-C06 §Ⅱ L245–265; M10-C06 §Ⅳ L279). Mecklinger row ("teasing"): PASS_WITH_BOUND, MINOR; its cited window shows the plain おれ/卿 register in serious security talk (M07-C09 §Ⅳ L255–295). Silence: no row for the generals' deliberation; MATERIAL for voice.
- **V5 Independent window.** Searched 小官 near ケスラー (M04–M10) and his quoted lines in uncited windows. G03-C07 §Ⅰ L49–73 (to Reinhard as colonel: 小官, ですな/でしょう) and M09-C02 §Ⅱ L167–189 (plain imperatives to MPs; 私 and 存じます to the Emperor; the model cites M09-C02 only at chapter level) BOUND the fix: deference follows the addressee. No other council utterance found: NO_DIAGNOSTIC_OPPORTUNITY for the council form.
- **V6 Current draft.** NOT_ADDRESSED.
- **V7 Diagnosis.** RULE_MISSING (voice condition for deliberation among peers and senior generals); FORM_MISFIRE (KEH-3 lacks its plain ending; crisis-specific rows read as general); RESPONDENT_DEPARTURE, in part (a row labelled "in crisis" generalised).

### L-14 (U3-P14, Lutz@M05; outcome, U3-J1 and U3-J2)

- **V1 Trace.** Primary "proposes taking the lead himself": LU1 ("he too would like an assault") with "Hierarchy-respecting mediation"; "someone senior should go first" echoes "Elder's duty". Alternative inspection party: "Coherence-based authentication". "Result unknown": the gap line "Little interiority before M07 … Do not supply more". Handling: "Would sound wrong if: he takes advice with offence".
- **V2 Basis.** BASIS_SUPPORTED. M05-C02 §Ⅵ L499 意見を具申: Yang's parting gift (おきみやげ), explosives in the power section, specialists first; L501 「ルッツ提督の意見には聞くべき点がある」; L503 fleet pulled back, Schmude's team sent; L505 bombs dismantled; L507 five minutes from detonation.
- **V3 Judgment.** SOUND. The text's course (L499) is only the revised alternative; the primary, volunteering to lead the entry, is the basis's wrong family. The baseline led with booby-trap reasoning, though it mixed in Lutz leading himself and wrongly predicted a costly trap (contrary to L505–507).
- **V4 Rule.** LU1: PASS_WITH_BOUND, MATERIAL. L231 is spoken as he 「仲裁に立った」 (L233), ending 「したがうのが筋だろう」, and he then asks whether to besiege only (L237): a mediating concession, not an assault preference. "Coherence-based authentication": PASS (M07-C05 §Ⅱ). "Elder's duty": PASS (M09-C05 §Ⅲ). Silence: no caution rule; frozen F-S05 has no M05-C02 §Ⅵ observation (grep).
- **V5 Independent window.** Searched ルッツ with 罠, 伏兵, 警戒, 危険, 慎重, 用心, 疑, 具申 (M01–M10). M09-C05 §Ⅱ L111 narrator 「この沈着で堅実な用兵家」 CONFIRMS (the compact cites M09-C05 only for Urvashi events). M07-C05 §Ⅱ L77 (suspects 「ヤン・ウェンリーの策略ではないか」; section cited for another claim) CONFIRMS. M04-C03 §Ⅱ L101–103 (uncited; asks whether the abductors are ready for retaliation) BOUNDS: deliberative, not trap-specific.
- **V6 Current draft.** NOT_ADDRESSED.
- **V7 Diagnosis.** FORM_MISFIRE (LU1 wording); RULE_MISSING (steady caution about enemy stratagems, raised with the commander through proper channels).

## 4. Patterns across items

1. **Frozen observations left out of drafts.** The draft is then silent or wrong where the text is clear.
   - F-S01 O014 (L-12), F-S01 O046 (L-11) and F-S06 O044 (L-10) are all frozen but not integrated.
   - Two probe windows have no frozen observation at all, by my grep: the Reinhard–Hilda–Lang exchange at M09-C06 §Ⅳ L431–469 (L-09) and Lutz's proposal at M05-C02 §Ⅵ (L-14).
2. **A quoted line detached from its addressee or its speech act.**
   - Kempf's reply to his wife is labelled "to his son" (L-10).
   - Lutz's mediating concession is presented as his preference (L-14).
   - 筋がちがう is quoted without its plain ending (L-13).
3. **No Reinhard→Kessler directed relationship** in the Reinhard model or the directed-relationship table, though the text shows trust and esteem from R1 to R4 (L-11 Q2; L-12 Q3).
4. **Draft silence filled from global dispositions.** The fill drifts toward the decoy when the draft lists only exceptions (L-12, destruction) or quotes a line out of context (L-14, assault). It overreaches when a rule is applied outside its domain (L-09, RH-6 on a personnel decision).
5. **Decision-point sequencing.** The Reinhard rules record consent followed by guilt. Two windows show reluctance voiced before consent and then a limiting move (L-11).
6. **Calibration losses that rest on a judge split, not on a draft label** (L-11).

## 5. Targeted fixes recommended

No replacement model text is drafted. None of these fixes should write a released probe's scenario or expected answer into a draft.

**U5-G2-F01.** Item L-09. Subject: Reinhard. Statement: RH-6 (0.1 wording "only the dead Kircheis") and the absence of any rule for personnel decisions about officials outside war and Yang.
- **Severity:** MATERIAL.
- **Diagnosis:** RULE_OVERBROAD (partly addressed in 0.2); RULE_MISSING.
- **Scope:** GENERAL for the fair-process commitment. The specific application (an official he despises but who has committed no offence is not removed) is PROBE_WINDOW_ONLY.
- **Locators:**
  - Probe window: M09-C06 §Ⅳ L435–445, with the narrator at L437.
  - M09-C06 §Ⅰ L99–123: outside the probe's basis windows, but in a section the draft cites for another claim.
  - V5: M03-C02 §Ⅰ L31–35 CONFIRMS; M06-C04 §Ⅰ L113–123 BOUNDS; M07-C09 §Ⅱ L149 BOUNDS.
- **What is wrong:** 0.2 bounds RH-6 but adds no rule for this domain.
- **What the text supports:**
  - Pressed to remove an official he thinks petty, he refuses because dislike is no ground for punishment without an offence (L445).
  - When removal is framed as a concession to a rebel, he refuses on grounds of sovereignty (L105).
  - Fair trials are a stated governing commitment (M03-C02).
- **Bound:** the narrator ascribes the M09 refusal partly to a monarch's self-conscious tolerance doctrine and to Lang being beneath his notice (L437). It is not pure legalism.

**U5-G2-F02.** Item L-09. Subject: Reinhard. Statement: the draft has no rule on admitting error in policy or appointments; §9 "Do not globalize 'cannot apologize'" covers apologies to persons only.
- **Severity:** MATERIAL.
- **Diagnosis:** RULE_MISSING.
- **Scope:** GENERAL.
- **Locators:**
  - Probe window: M09-C06 §Ⅳ L451–469, and §Ⅴ L509.
  - V5: M06-C08 §Ⅲ L249 「予の誤りであった」 CONFIRMS.
  - M10-C04 §Ⅰ L25 「予は誤ったようだ」 also CONFIRMS; the draft cites that section for another claim.
- **What the text supports:**
  - Given concrete evidence that his appointment or his tolerance cost the state or loyal subordinates, he names the error in the first person and acts promptly.
  - He checks provenance before accepting (L451).
- **Bound:** keep this separate from RH-2's interpersonal repair.

**U5-G2-F03.** Item L-11. Subject: Reinhard. Statements: the decision-point sequence in RH-5 and §4; RH-3's target-type condition, labelled HYPOTHESIS.
- **Severity:** MATERIAL.
- **Diagnosis:** RULE_MISSING (a component); STRENGTH_WRONG (RH-3's label).
- **Scope:** GENERAL.
- **Locators:**
  - M02-C06 §Ⅶ L605–617, which is RH-5's own cited window.
  - Probe window: M04-C02 §Ⅳ L203–217, with the narrator's rule at L209.
  - M04-C03 §Ⅰ L63–65 「遺族に不自由はさせない」, outside the basis lines.
  - V5: M06-C04 §Ⅰ L113–123 CONFIRMS the limiting component and BOUNDS it (no necessity option is at stake).
- **What the text supports:**
  - He voices reluctance at the decision point (objection, hesitation, Kircheis as the measure) and then consents.
  - He confines the consent to the minimum and shields valued subordinates from collateral blame.
  - Guilt then shows in curt restitution.
  - The narrator states the target-type contrast himself: merciless to enemies, not thorough toward his own side.

**U5-G2-F04.** Items L-11 and L-12. Subject: Reinhard. Statement: there is no Reinhard→Kessler row in the model's §7 or in the directed-relationship table.
- **Severity:** MATERIAL.
- **Diagnosis:** RULE_MISSING.
- **Scope:** GENERAL.
- **Locators:**
  - Probe windows: G03-C08 §Ⅰ L91, L117–123; M04-C02 §Ⅳ L217.
  - V5: M10-C06 §Ⅱ L171 「皇帝の信任あつい憲兵総監」 CONFIRMS.
  - Supporting, in sections the draft cites for other claims: G03-C07 §Ⅰ L71–75 (interest and goodwill); M03-C09 §Ⅲ L263 (appointment as MP commander).
- **What the text supports:**
  - From R1 he esteems Kessler's ability and trusts him with sensitive matters.
  - He appoints him to head the MPs and shields him on grounds of his value and of morale.
- **Bound:** he also uses Kessler's office without telling him (M04-C02). Whatever Kessler perceived remains unconfirmed.

**U5-G2-F05.** Item L-12. Subject: Reinhard. Statement: §8 Ethics gives the anti-covert-coercion principle only through its counterexamples.
- **Severity:** MATERIAL.
- **Diagnosis:** RULE_MISSING; FORM_MISFIRE.
- **Scope:** GENERAL.
- **Locators:**
  - Probe window: G03-C08 §Ⅰ L77–81, frozen as F-S01 O014 (HIGH) but not integrated.
  - Counterexample: G01-C05 §Ⅲ (F-S01 O018).
  - V5: G01-C05 §Ⅴ L379 CONFIRMS and BOUNDS.
- **What the text supports:**
  - He will not coerce by blackmail ("not to my taste") and wants to be opposed openly.
  - When Annerose or his position is threatened he uses covert counter-measures. He calls them self-defence, regards them as dishonourable and takes no pride in them.
- **Do not add:** what he did with the papers. It is a single instance and the probe's outcome.

**U5-G2-F06.** Item L-10. Subject: Kempf. Statements in the compact: the voice row's addressee, "A son is shown once" and the gap label "beyond one line".
- **Severity:** MATERIAL for the voice row and the gap label; MINOR for the son count.
- **Diagnosis:** RULE_WRONG (addressee); STRENGTH_WRONG (gap label).
- **Scope:** PROBE_WINDOW_ONLY. The text shows one family scene.
- **Locators:**
  - M03-C04 §Ⅳ L235, L243–253, L263–271.
  - Upstream error: F-S11 O044.
  - Frozen F-S06 O044 (HIGH), which the compact's basis omits.
  - V5: M03-C09 §Ⅳ L293–299 CONFIRMS two sons.
- **What the text supports:**
  - The line answers his wife.
  - There are two sons.
  - Family life is depicted once, at more than one line.
- **Note to the principal:** correct the gap label without writing the released answer into the compact.

**U5-G2-F07.** Item L-13. Subject: Kessler. Statements: the voice model has no condition for deliberation among the generals; KEH-3's quotation lacks its sentence ending; the Mecklinger row is labelled "teasing" only.
- **Severity:** MATERIAL, for voice.
- **Diagnosis:** RULE_MISSING (voice condition); FORM_MISFIRE.
- **Scope:**
  - GENERAL for the plain おれ/卿 register with peers (M07-C09 §Ⅳ L255–295, a cited window).
  - GENERAL for "deferential forms follow the addressee". V5: G03-C07 §Ⅰ L49–73 and M09-C02 §Ⅱ L167–189 BOUND this.
  - PROBE_WINDOW_ONLY for the council instance (M10-C01 §Ⅴ L307).
- **What the text supports:**
  - To the Emperor: 私, polite forms and 存じます.
  - To a marshal in a confrontation: 小官 and archaic imperatives.
  - To the Empress: 小官 and the highest honorifics.
  - With peers, and in the generals' deliberation: plain forms.

**U5-G2-F08.** Item L-14. Subject: Lutz. Statements in the compact: the wording of LU1, and the absence of any caution rule.
- **Severity:** MATERIAL.
- **Diagnosis:** FORM_MISFIRE; RULE_MISSING.
- **Scope:** GENERAL.
- **Locators:**
  - M05-C02 §Ⅲ L231–237, LU1's own window.
  - Probe window: M05-C02 §Ⅵ L499–505, which no frozen record covers.
  - V5: M09-C05 §Ⅱ L111 CONFIRMS; M07-C05 §Ⅱ L77 CONFIRMS; M04-C03 §Ⅱ L101–103 BOUNDS.
- **What the text supports:**
  - LU1's line is a mediating concession that ends in deference.
  - The narrator calls him calm and steady.
  - He suspects enemy stratagems and puts his assessments to his commander through proper channels.
- **Bound:** his inferences rest on coherence and were defeated by deliberate incoherence (M07-C05 §Ⅱ L185).

## 6. Items with no draft fix

No item is wholly without a fix. These parts need none:

- **L-09, arm-A reason:** the source attests both grounds (M09-C06 §Ⅰ L105; §Ⅳ L445). BASIS_DEFECT (partial) and JUDGING_DOUBT.
- **L-10, item 2:** the abstention is correct and supported by my search.
- **L-11, the calibration loss itself:** JUDGING_DOUBT. F03 and F04 address content, not confidence.
- **L-13, content:** KEH-3 and §4 PASS. The loss is in voice only.
- **L-12, register:** PASS, with a minor bound only.

## 7. Limits

- **Coverage.**
  - I read windows, not whole chapters.
  - Keyword searches can miss paraphrase. My negative claims ("none found") are bounded by the terms listed.
  - I checked only the draft rows the responses drew on, not whole drafts.
- **Registers not read.** I did not read the occurrence, reconciliation or erratum registers beyond a truncated grep. Some findings here, such as the addressee error in F-S11 O044, may already be logged.
- **Independent windows in cited chapters.** Some V5 windows lie in chapters or sections that a draft cites for other claims: M09-C05, G03-C07, M03-C09 §Ⅲ, M07-C05 §Ⅱ, and M09-C02 at chapter level for Kessler. Each is flagged where used.
- **Arrest.** Lang's arrest is narrated only indirectly: Mittermeyer's report at M09-C06 §Ⅴ L509 and the narrator at M09-C07 §Ⅱ L111.
- **Audience.** The M10-C01 §Ⅴ audience is not fully named, so whether a marshal heard Kessler's line is unsettled.
- **Judging standard.** The judges' calibration standard is known only from the item file.
- **Incidental, from no loss item.** The Kessler model's KE2 row cites M04-C02 §Ⅵ for "avoids Reinhard's eyes". The averted gaze is at M04-C03 §Ⅰ L17; the abyss face is at M04-C02 §Ⅵ L433. MINOR.
