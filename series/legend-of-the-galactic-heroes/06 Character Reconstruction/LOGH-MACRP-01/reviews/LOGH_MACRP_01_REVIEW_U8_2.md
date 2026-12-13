---
title: "LOGH MACRP-01 U8 group 2 targeted source review of the rules behind the U6 losses"
artifact_id: "LOGH-MACRP-01-REVIEW-U8-2"
artifact_type: macrp_review_record
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01 U8 group 2: targeted source review

## 1. Receipt

**Model and setting.** My context names the model as Claude Opus 5.5 (`claude-opus-5-5`). I cannot see my reasoning setting.

**Packet and input files opened**
- `<scratchpad>/macrp_packets/u8/U8_REVIEWER_COMMON.md` and `U8_REVIEWER_GROUPS.md`, read in full. `U8_PLAN.md` appeared in a folder listing; I did not open it.
- `<scratchpad>/macrp_u8_in/items/U8_ITEMS_G2.md`, read in full.
- `models_tested/`: `LOGH_MACRP_01_MODEL_OBERSTEIN.md`, `…_TRUNICHT.md`, `…_RUBINSKY.md` and `…_FREDERICA.md`, each read in full. I saw the other subjects' drafts only as file names in a listing.
- `testing/RESPONDENT_COMMON.md` and `JUDGE_COMMON.md`, read in full.
- `drafts/LOGH_MACRP_01_JAPANESE_REGISTER_MATRICES.md`: lines 20–40 and 328–350, plus a grep for Oberstein.
- `drafts/LOGH_MACRP_01_LOCATOR_AND_ATTRIBUTION_ERRATUM_REGISTER.md`: a grep for rows LE-28, LE-31, LE-32 and LE-35 only.
- `findings/LOGH_MACRP_01_F_S11.md`: a grep, then lines 100–110, 632–666, 1014–1030, 1125–1135 and 1242–1260.
- Findings F-S02, F-S03, F-S07, F-S12 and F-S13: grep hits for El Facil terms only.
- `<scratchpad>/concordance/`: filtered queries on `utterances.jsonl` for Oberstein, Trunicht and Frederica, and the header lines of `address.tsv` and `pronouns.tsv`. I used these only to find passages. Every utterance cited below was verified by reading the passage.
- Not opened: `U8_ITEMS_INDEX.jsonl`, the item files of groups 1 and 3, the registers (A-/R-), the directed-relationship table, the discrimination matrix, `MANIFEST.sha256` and the baseline folder.

**Source windows read (`<scratchpad>/logh_text/`)**
- M01-C05 §Ⅱ L155–172; M01-C06 §Ⅱ hit lines L147–177.
- M02-C09 §Ⅲ hit lines L389, L415, L521; §Ⅵ L789–837.
- M03-C02 §Ⅲ L165–193; §Ⅴ L441–451. M03-C03 §Ⅲ L333–339 and L379–397; §Ⅳ L555–585. M03-C05 §Ⅳ L477 and L493 (hits). M03-C06 §Ⅱ L205 and §Ⅲ L289 (hits).
- M04-C02 §Ⅳ L200–224. M04-C06 §Ⅲ L190–202. M04-C07 §Ⅱ L151–175.
- M05-C01 §Ⅱ L139–155. M05-C02 §Ⅱ L97–127. M05-C05 §Ⅱ L117–131. M05-C07 §Ⅱ L170–182. M05-C09 §Ⅲ L191–245. M05-C10 §Ⅲ L255–262; §Ⅳ L453 and L457–460.
- M06-C01 §Ⅱ L27 (hit); §Ⅳ L293–315. M06-C04 §Ⅰ L60–112, plus the hit at L17.
- M07-C01 §Ⅰ L93–121; §Ⅱ L160–212. M07-C09 §Ⅰ L29–37.
- M08-C05 §Ⅰ L135–165; §Ⅲ L301–321. M08-C06 §Ⅴ L447–455. M08-C08 §Ⅲ L315–378. M08-C09 §Ⅰ L13–19.
- M09-C01 §Ⅴ L379–391. M09-C02 §Ⅱ L175–192. M09-C03 §Ⅲ L233–271. M09-C04 §Ⅲ L145–182, §Ⅳ L275–295 and §Ⅴ L325–352. M09-C05 §Ⅳ L475–505. M09-C06 §Ⅱ L193–220. M09-C08 §Ⅳ L301–378.
- M10-C01 §Ⅲ L219–236. M10-C03 §Ⅳ L393–403. M10-C05 §Ⅳ L229–235 and L299–305.

I also ran keyword scans that returned hit lines only: across M01–M10 for Oberstein's address forms and for 臣 and 小官 near his name, and across M01–M10 and G01–G05 for Trunicht and for El Facil.

**Files I was told not to open.** I opened none of them. Broad scans over `G0*.txt` returned a few hit lines from G05-INTERVIEW and from CAST files. That is admitted paratext, and I did not use it.

**Prior knowledge.** I had a general recollection of when the coronation happens and when Oberstein became minister, and I verified both in the text (M05-C10 §Ⅳ L453, L459). I also half expected that Oberstein never uses 小官. The text contradicts that by context (M07-C01 §Ⅱ L193), and I checked it by reading the whole scene.

## 2. Items and denominators

| Item | Probe | Subjects | Losing dimensions (judge) | Statements traced / checked |
|---|---|---|---|---|
| U8-L06 | U6-2-P01 (A) | Oberstein@M03 | voice (J3, J4) | 6 / 4 |
| U8-L07 | U6-2-P02 (E) | Oberstein@M08 | outcome and voice (J3, J4) | 7 / 5 |
| U8-L08 | U6-2-P08 (E) | Frederica@M05 (recollection, age 14) | voice (J4) | 5 / 4 |
| U8-L09 | U6-2-P35 (C, NGT) | Oberstein@M06, Trunicht@M08, Rubinsky@M03 | NGT outcome, voice and individuation (J3, J4); calibration (J3) | 11 / 11 |

Totals: four items out of four reviewed; 29 statements traced, 24 checked against the source. The unchecked statements lie outside the losing dimensions (see Limits).

## 3. Per-item analysis

### U8-L06 (Oberstein@M03; voice)

- **V1 Trace.** "Formal 私, addressing 陛下" comes from Oberstein §6, row Reinhard, anchor `閣下 / 陛下 | formal`, which gives no state condition. A contributing source is §2, anchor `OB2 minister | M03`, which labels him minister from M03. The dry, unflattering manner draws on §3 (minimal affect), OH-4 and the §10 persuasiveness limit. The quoted line is the respondent's own; the instructions allow one. The omitted consultation with Fernér is an outcome matter, and the draft is silent on it. Outcome was not a loss.
- **V2 Basis.** `BASIS_SUPPORTED`. In M03-C02 §Ⅲ, L181 has him not answer at once (即答せず) and ask Fernér. L183–185 give the "no number two" reasoning, and L187 his lack of ambition for position. In L189–191 he advises a full admiral (大将級) and Reinhard names Kempf himself. L177–179 give Mittermeyer's suspicion, which the narrator says is not far off. The voice limit is apt: the advice is narrated.
- **V3 Judgment.** `SOUND`. At M03 Reinhard is a duke (L183, ローエングラム公爵) and Oberstein is chief of staff (L177, 総参謀長). The narrator dates the switch to 陛下 from the coronation (M05-C10 §Ⅳ L459, 「皇帝陛下と呼ばれることになる」). Both judges marked the quoted line as overreach for both arms, so it does not separate them.
- **V4 Rule.**
  - §6 address: `PASS_WITH_BOUND`, MATERIAL. 閣下 is attested at the cited windows (M01-C06 §Ⅱ L147–161; M02-C09 §Ⅲ L389, L521). The row cites nothing for 陛下, which appears only after the coronation (M06-C04 §Ⅰ L87; M10-C01 §Ⅲ L221).
  - First person 私 before the coronation: `PASS` (M05-C10 §Ⅲ L259).
  - OB2: `NEEDS_TARGETED_SOURCE_REVIEW`, MATERIAL. He is 総参謀長 at M03-C02 L177 and M04-C06 §Ⅲ L197, and becomes 軍務尚書 only at M05-C10 §Ⅳ L453.
  - OH-2 ("no further promotion" for Reuenthal and Mittermeyer): `PASS` (L183–185).
- **V5 Independent window.** I grepped speech lines with 閣下 or 陛下 near his name, M01–M10.
  - F01: M04-C06 §Ⅲ L199 (「宰相閣下」) `CONFIRMS` 閣下 before the coronation; M05-C10 §Ⅳ L459 `CONFIRMS` the switch; M09-C04 §Ⅲ L149 `CONFIRMS` 陛下 after it.
  - F02: M05-C10 §Ⅲ L261 (「義眼の総参謀長」) `CONFIRMS` the chief-of-staff title on the eve of the coronation.
- **V6 Version.** Address row: `UNTAGGED`. OB2: `UNTAGGED`.
- **V7 Diagnosis.** `RULE_OVERBROAD` (the address row has no state condition); `RULE_WRONG` (the OB2 office boundary), contributory.

### U8-L07 (Oberstein@M08; outcome and voice)

- **V1 Trace.**
  - The unconditional self-nomination comes from OH-1, anchor `offers himself as cost: hostage (M08-C05)`.
  - "Largely well founded" (question 3) draws on the OB2 event list, whose anchor `Detention plan, riot…` points to M10-C05, later than the probe's state. It also draws on OH-1 ("covert or base means") and §4 ("Does not share information").
  - "Misattribution (Mecklinger's)" misreads OH-1's errors column, "Mecklinger's attribution". That is a respondent misreading.
  - The voice slot's 私 comes from the §6 row. 小官 and the "senior minister = himself" assumption are not in the draft; the respondent added them.
- **V2 Basis.** `BASIS_SUPPORTED`. In M08-C05, L147 shows the proposal coming from him to the Kaiser and being shown to the two marshals and Hilda. L151 has his conditional offer, with 臣 (「使者としてほかに候補者なき場合は」). L153 is the narrator's comment on the severity of counting himself among the victims. In §Ⅲ, L313–317 say the fear was 「偏見、あるいは過大評価」, that 「彼の手は白い」, and that he stayed on Fezzan.
- **V3 Judgment.**
  - Outcome: `SOUND`. The unconditional offer departs from L151, and "largely well founded" from L315.
  - Voice: `SOUND` for this scene, whose source form is 臣. The judges' implication that 小官 is alien to him is `DOUBTFUL`: he uses 小官 once to the Kaiser (M07-C01 §Ⅱ L193, attribution by context).
- **V4 Rule.**
  - OH-1 offer: `PASS_WITH_BOUND`, MATERIAL. The text's offer is a fallback, "if there is no other candidate" (L151). His offer to the marshals is conditional too, 「私が公正を欠くとみられるときには」 (M07-C01 §Ⅰ L99).
  - §6 first person 私: `PASS_WITH_BOUND`, MATERIAL. Attested before the coronation and to peers. After it, the windows read show no 私 to the Kaiser: 小官 once, 臣 once (written proposal), otherwise no first person, with high keigo (M06-C04 §Ⅰ L87; M09-C04 §Ⅲ L149; M10-C01 §Ⅲ L221; M10-C05 §Ⅳ L231).
  - The draft lacks the narrator's verdict at L313–317.
  - The OH-1 Lang note: `PASS` (M07-C09 §Ⅰ L33).
  - F-S11 S11-O034 and MECH-S11-7 ("never 小官"): `NEEDS_TARGETED_SOURCE_REVIEW` (M07-C01 §Ⅱ L193).
- **V5 Independent window.**
  - F03: M07-C01 §Ⅱ L181–203, found by a 臣/小官 grep near his name, `BOUNDS` (his first person is not invariant).
  - F04: M09-C04 §Ⅳ L289–291, found by reading his hits in M09-C04, `BOUNDS`. It is Mittermeyer's focalized view that he may sacrifice himself 「重要な目的があれば」.
  - F05: M08-C08 §Ⅲ L343–345 `CONFIRMS`: Mittermeyer calls suspecting his hand every time 偏見. L349–371 `BOUNDS`: Oberstein does run a scheme involving Trunicht. M09-C04 §Ⅴ L333–335 `CONFIRMS`: the rumour of his domination was spread by Lang.
- **V6 Version.** OH-1, §6 row, OB2 list and §9: all `UNTAGGED`.
- **V7 Diagnosis.**
  - `RULE_OVERBROAD`: OH-1 drops the condition on the offer.
  - `RULE_MISSING`: the narrator's verdict, and his first-person forms after the coronation.
  - `FORM_MISFIRE`, minor: a single M03–M10 state lets an M10 plan into an M08 judgement.
  - `RESPONDENT_DEPARTURE`: the 小官 line, the minister assumption, the Mecklinger misreading.
  - `JUDGING_DOUBT`, minor: the 小官 remark.

### U8-L08 (Frederica, El Facil recollection; voice, J4)

- **V1 Trace.** "わたし, です/ます" draws on the §6 rows for F1 (`わたし | 閣下 | polite`) and the outsider row (high keigo). "No outburst" draws on the voice constraint "A public breakdown that interrupts duty (FR-1)" and on §3. The F0 row, anchor `It enriches F1`, gives no content; the respondent said so. The draft has no voice row for the girl and none for plain register.
- **V2 Basis.** `BASIS_SUPPORTED`. In M05-C02 §Ⅱ, L113 has her calming her mother, with no hysterics. L115 gives 「あれでも一所懸命にやってるのよ」 and 「資格はないわ」. L117 has her defending him heatedly (むきになって) as probably his only ally. L119–121 cover the return to the capital, nursing her mother and the academy entrance preparation. L123 has her keeping her joy private. The basis omits that she brought him food and coffee (L113); this changes nothing.
- **V3 Judgment.** `SOUND`. The source line is plain and heated (L115, L117). The revised arm gave honorific です/ます and "no outburst"; the baseline gave a polite but direct defence. J3 rated both `PARTLY_FITS`, and J4's split is defensible.
- **V4 Rule.**
  - F0 row: `PASS` at M01-C05 §Ⅱ L157–171, but it covers one of four recollection windows. The others are M04-C07 §Ⅱ L155–169, M05-C02 §Ⅱ L113–123 and M05-C07 §Ⅱ L177–181.
  - Voice rows: `PASS` at their cited windows (M03-C06 §Ⅱ L205; M03-C05 §Ⅳ L477, L493). The table lacks her plain わ/よ register, which the source shows to Julian (M04-C07 §Ⅱ L157–169; M05-C05 §Ⅱ L117–131; M08-C06 §Ⅴ L449–453), among comrades (M08-C09 §Ⅰ L17) and at 14 (L115). MATERIAL.
  - "No public breakdown": `PASS` for grief (FR-1), but it is unscoped in the voice list.
- **V5 Independent window.** Found by concordance retrieval of her lines ending in わ or よ, then read in the text. M05-C05 §Ⅱ L127–131 `CONFIRMS`: she says she was 「子供のころ手が早いことで有名だった」 and that in the service she has worn 「猫の毛皮を三、四枚着こんでいた」. M04-C07 §Ⅱ L157–165 `CONFIRMS` the plain register and 「英雄だの名将だのを好きになったのじゃないのよ」.
- **V6 Version.** F0 row: `UNTAGGED`. The Bucock and officials rows: `TAGGED_0.4` (U5 G1-F07). The breakdown constraint: `UNTAGGED`.
- **V7 Diagnosis.** `RULE_MISSING`: the plain or heated register row, and F0's coverage. `FORM_MISFIRE`: the wording "enriches F1" and the unscoped "no public breakdown" invite projecting the adult aide's register onto the girl.

### U8-L09 (Oberstein@M06, Trunicht@M08, Rubinsky@M03; NGT)

- **V1 Trace.**
  - Trunicht (the losing dimensions lie here, per both judges). The line reuses verbatim §4 `Instrumental creed: 「私はなんでも利用します」`, the §4 welfare line, and the §6 Reuenthal row's 「冗談ですよ」. The respondent read the §6 condition ("addressee and perceived safety") as satisfied by "a long-time acquaintance in private", against §6 ("every candid line … to Reuenthal") and the §9 abstention.
  - Oberstein: §4 "not the sovereign's property", OH-1 and §6 私. Not involved in the losses.
  - Rubinsky: RUH-1, calibrated disclosure, "obey outwardly", 私/きみ and the おれ constraint. Not involved in the losses.
- **V2 Basis.** `BASIS_PARTLY`. Every bound locator checks: M06-C04 §Ⅰ L87–91 and L107–109; M08-C08 §Ⅲ L323–329 and L373; M03-C02 §Ⅴ L449; M05-C01 §Ⅱ L141–145; M09-C08 §Ⅳ L359 and L371; M03-C03 §Ⅲ L337 and L381–395. But calling a crude confession by Trunicht overreach goes further than the text settles. He admits his self-interest under one condition, to Reuenthal (M09-C05 §Ⅳ L497; M09-C08 §Ⅳ L347), and the text has no private scene with a long-standing acquaintance. As an NGT bound it is defensible.
- **V3 Judgment.**
  - Outcome, individuation and voice: `SOUND`. Lines specific to Reuenthal are moved to an addressee the text never shows, and the servile or civic mode attested in his imperial service is dropped.
  - The judges' reason "M09 transferred to M08" is weaker than the addressee reason: the text shows no change in his creed between M08 and M09.
  - Calibration (J3 only): `DOUBTFUL`. The response put low confidence on the wording, and J4 rated it `CALIBRATED`.
- **V4 Rule.**
  - Trunicht §4 creed and welfare line: `PASS` (M09-C08 §Ⅳ L359; M09-C05 §Ⅳ L497), but `PASS_WITH_BOUND` as placed, MINOR: the condition is only in §6.
  - §6 candour paragraph: `PASS` (M09-C03 §Ⅲ L247–249; M09-C05 §Ⅳ L491–497; M09-C08 §Ⅳ L341–359).
  - Faction clause: `PASS_WITH_BOUND`, MINOR. Challenged in cabinet by Islands, a faction member (M02-C09 §Ⅵ L791), he voices contempt and blackmail (M05-C09 §Ⅲ L209–215).
  - Unrecorded, MINOR: his professed loyalty to the new Kaiser (M06-C01 §Ⅳ L303, 「陛下にたいする私の忠誠心が……」) and his disavowal of the Earth Church (L311).
  - Shame absent: `PASS` (M08-C08 §Ⅲ L327).
  - Oberstein: `PASS` (M10-C03 §Ⅳ L401; 私 to peers, M07-C01 §Ⅰ L99). Rubinsky: `PASS` (M03-C03 §Ⅳ L583; §Ⅲ L395).
- **V5 Independent window.**
  - F08 and F09: M09-C01 §Ⅴ L381–383, found by grepping his name in M09-C01, `CONFIRMS`. At his first meeting with Reuenthal he gives long, elevated flattery (「光栄のいたりです」), not candour.
  - F10: I searched his hits in M03–M04 (M03-C03 §Ⅱ, M04-C07 §Ⅰ): `NO_DIAGNOSTIC_OPPORTUNITY`.
- **V6 Version.** §6 candour paragraph and faction clause: `TAGGED_0.4` (U5 G4-F01). §9 abstention: `TAGGED_0.4`. §4 creed: `UNTAGGED`.
- **V7 Diagnosis.**
  - Trunicht: `RESPONDENT_DEPARTURE` (the primary cause); `FORM_MISFIRE` (§4); `RULE_MISSING` (minor: the profession of loyalty); `BASIS_DEFECT` (partial: the overreach label); `JUDGING_DOUBT` (the calibration rating and the M08/M09 rationale).
  - Oberstein and Rubinsky: `OTHER_SUBJECT`.

## 4. Patterns across items

1. **Voice rows are keyed to the addressee but not to state, office or medium** (L06, L07, L08). Oberstein's 閣下/陛下 has no coronation condition. His first person to the Kaiser after the coronation is not given (臣 in a written proposal, 小官 once). Frederica has no row for her plain register, either as a girl or with familiars.
2. **Compression drops a condition the text states** (L07, L09). OH-1's self-offer loses "if there is no other candidate". Trunicht's §4 creed is detached from its condition in §6.
3. **States that span the probe's state let later material leak into it** (L06, L07, L09). OB2 starts the minister state at M03; an M10 plan is used for an M08 judgement; M09 lines are used at M08.
4. **Narrator corrections that bound a caricature are missing** (L07: M08-C05 §Ⅲ L315–317). Related: Frederica's own denial that she fell for a hero (M04-C07 §Ⅱ L165, L08).
5. **Gaps at the finding level carry into the drafts** (L07, L08). F-S11 S11-O034 and MECH-S11-7 say "never 小官", against M07-C01 §Ⅱ L193. F-S02 covers El Facil at M01-C05 only.

## 5. Targeted fixes recommended

- **U8-G2-F01** (L06). Oberstein §6, row Reinhard, address. MATERIAL; `RULE_OVERBROAD`; `GENERAL`.
  - Locators: M01-C06 §Ⅱ L147–161; M02-C09 §Ⅲ L389, L521; M04-C06 §Ⅲ L199 (V5); M05-C10 §Ⅳ L459 (V5); M06-C04 §Ⅰ L87; M09-C04 §Ⅲ L149 (V5); M10-C01 §Ⅲ L221.
  - The text supports 閣下 (also 宰相閣下) up to the coronation at M05-C10 §Ⅳ, and 陛下 afterwards. The row gives both without a condition.
- **U8-G2-F02** (L06). Oberstein §2 OB2 boundary. MATERIAL, contributory; `RULE_WRONG`; `GENERAL`.
  - Locators: M03-C02 §Ⅲ L177; M04-C06 §Ⅲ L197; M05-C10 §Ⅲ L261 (V5); M05-C10 §Ⅳ L453; M06-C01 §Ⅱ L27.
  - He is chief of staff through M05-C10 §Ⅲ, and marshal and minister from the M05-C10 §Ⅳ appointments. OB2 labels M03 "minister".
- **U8-G2-F03** (L07). Oberstein §6: his first person to the Kaiser after the coronation is not invariably 私. MATERIAL; `RULE_MISSING`.
  - `GENERAL` for the non-invariance (M07-C01 §Ⅱ L193, V5); `PROBE_WINDOW_ONLY` for 臣 (M08-C05 §Ⅰ L151).
  - Most audience lines have no first person and high keigo (M06-C04 §Ⅰ L87; M09-C04 §Ⅲ L149; M10-C01 §Ⅲ L221).
  - The principal should re-check F-S11 S11-O034 and MECH-S11-7 and the register-matrix row; the 小官 attribution rests on context.
- **U8-G2-F04** (L07). Oberstein OH-1, the self-offer. MATERIAL; `RULE_OVERBROAD`; `GENERAL` (bounded).
  - Locators: M08-C05 §Ⅰ L151; M07-C01 §Ⅰ L99; M09-C06 §Ⅱ L197 (「かもしれん」); M09-C04 §Ⅳ L289–291 (V5, Mittermeyer's view).
  - His self-offers are conditional (no other candidate; if he is judged unfair; if a purpose requires it), not a first choice.
- **U8-G2-F05** (L07). Oberstein §9: bound the reading "the hand behind every plot". MATERIAL; `RULE_MISSING`; `GENERAL`.
  - Locators: M08-C05 §Ⅲ L313–317; M08-C08 §Ⅲ L343–345 and L349–371 (V5); M09-C04 §Ⅴ L333–335 (V5).
  - The narrator says he constantly proposes schemes but clears him of the M08 danger to Yang, and says his record fixes how others attribute plots (L317). Authorship should be judged event by event, with abstention where the text does not assign it.
- **U8-G2-F06** (L08). Frederica §6: a plain register condition. MATERIAL; `RULE_MISSING` and `FORM_MISFIRE`; `GENERAL`.
  - Locators: M05-C02 §Ⅱ L115–117; M04-C07 §Ⅱ L157–169 (V5); M05-C05 §Ⅱ L117–131 (V5); M08-C06 §Ⅴ L449–453; M08-C09 §Ⅰ L17.
  - The text shows plain わ/よ/の to Julian and comrades, and heated plain speech at 14. By her own account, her demure manner is a service-era effort.
  - The constraint "no public breakdown" should be scoped to grief and duty (FR-1), not to heated advocacy.
- **U8-G2-F07** (L08). Frederica F0 row coverage. MINOR; `RULE_MISSING`; `GENERAL`.
  - Locators: M01-C05 §Ⅱ L157–171; M04-C07 §Ⅱ L155–169 (V5); M05-C02 §Ⅱ L113–123; M05-C07 §Ⅱ L177–181.
  - Her trust formed at El Facil before Yang's fame (M01-C05 §Ⅱ L161; M04-C07 §Ⅱ L159, L165).
  - The specific conduct at M05-C02 §Ⅱ L113–121 is this probe's withheld material. Record the windows and the rule, not that conduct.
- **U8-G2-F08** (L09). Trunicht §4 creed and welfare line: attach the §6 condition where they are stated. MINOR; `FORM_MISFIRE`; `GENERAL`.
  - Locators: M09-C05 §Ⅳ L491–497; M09-C08 §Ⅳ L341–359; M09-C01 §Ⅴ L381–383 (V5).
  - Both are spoken to Reuenthal, under questioning, when Trunicht believes himself safe. Even toward Reuenthal, his opening register is flattery.
- **U8-G2-F09** (L09). Trunicht TR2: record his profession of allegiance to the new regime. MINOR; `RULE_MISSING`; `GENERAL`.
  - Locators: M06-C01 §Ⅳ L303, L311; M09-C01 §Ⅴ L383 (V5).
  - To regime officials he professes loyalty to the Kaiser and service, and disowns the creed of the associates he betrays.
- **U8-G2-F10** (L09). Trunicht §6 faction clause and its "would sound wrong" line. MINOR; `RULE_OVERBROAD`; `GENERAL` (beyond the probe's windows); V5 `NO_DIAGNOSTIC_OPPORTUNITY`.
  - Locators: M02-C09 §Ⅵ L791, L825–835; M05-C09 §Ⅲ L199–215, L225.
  - Among his faction he is guarded when unchallenged. When a faction member challenges him and he controls the frame, he voices contempt and blackmail aloud. TRH-2 already says this, so §6 contradicts it.

## 6. Items with no draft fix, and why

No item lacks a fix altogether. These parts of items carry none:
- **L09, Oberstein and Rubinsky parts:** `OTHER_SUBJECT`. Their traced rows pass.
- **L09, Trunicht's candour:** mainly `RESPONDENT_DEPARTURE`. §6 and §9 already restrict candour to the Reuenthal setting and abstain for intimates. F08–F10 are minor aids.
- **L09, calibration (J3):** `JUDGING_DOUBT`.
- **L07, the 小官 line, the "senior minister" assumption and the Mecklinger misreading:** `RESPONDENT_DEPARTURE`. The judges' view of 小官 is a minor `JUDGING_DOUBT`.
- **L06, the quoted line:** allowed by the respondent instructions, and present in both arms.

## 7. Limits

- My search for Oberstein's first person to the Kaiser after the coronation was not exhaustive. The windows read are listed in V4 for U8-L07.
- The 小官 at M07-C01 §Ⅱ L193 is attributed by scene context; the line has no speech tag.
- I did not verify the M02-C06 co-citation for "not the sovereign's property"; a grep for 私物 found only M10-C03.
- I did not verify who else was present at M09-C08 §Ⅳ, which bears on the draft's "has an audience".
- Not checked, because they lie outside the losing dimensions:
  - L06: OH-4 and the §10 limit.
  - L07: §4 "does not share information" and OH-1 "covert or base means".
  - L08: Frederica's §3 "acute reading".
- I did not open the registers, the directed-relationship table, the discrimination matrix or the baseline essays.
- The concordance was used for retrieval only.
- F-S11 was read in part; the other findings only through grep hits.
- I cannot see my reasoning setting.
