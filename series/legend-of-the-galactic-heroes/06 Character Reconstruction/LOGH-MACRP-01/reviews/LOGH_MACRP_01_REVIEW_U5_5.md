---
title: "LOGH MACRP-01 U5 group 5 targeted source review of losing rules"
artifact_id: "LOGH-MACRP-01-REVIEW-U5-5"
artifact_type: macrp_review_record
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01 U5 group 5: targeted source review of losing rules

Subjects: Schönkopf, Murai, Ivan Konev, Boris Konev. Items L-26 to L-30.

## 1. Receipt

**Model and setting.** My environment identifies me as Claude Opus 5.5 (`claude-opus-5-5`). A reasoning-effort value of 40 appears in my context; I cannot tell how it maps to any named setting.

**Packet and input files opened.**
- `<scratchpad>/macrp_packets/u5/U5_REVIEWER_COMMON.md` and `U5_REVIEWER_GROUPS.md`, read in full. I listed the `u5/` folder, which also holds `U5_PLAN.md`; I did not open it.
- `<scratchpad>/macrp_u5_in/items/U5_ITEMS_G5.md`: the L-26 to L-30 headers, respondent conditions, bases, judgments and responses, plus the embedded probe-list entries for P-094, P-108 and P-110. I did not read the rest of the embedded P-083 to P-114 lists.
- `models_tested/T4_v0.1/`: `COMPACT_IVAN_KONEV`, `COMPACT_BORIS_KONEV`, `COMPACT_MURAI` and `MODEL_SCHONKOPF`, in full.
- `diffs/`: the four T4_v0.1-to-current diffs for those subjects.
- `models_current/`: the same four files, by targeted grep and a few line reads only.
- `findings/`: F-S12 (grep; lines 610–680 and 1215–1225), F-S08 (grep; lines 245–275 and 465–485) and F-S09 (grep only). F-S02 was touched only by a grep for "retire".
- `registers/`: a grep for R-033, which hit the reconciliation register, and the occurrence register's headings.
- `drafts/`: greps for Konev and Murai in the relationship table, discrimination matrix, register matrices and erratum register, plus register-matrix lines 579–590.
- I listed `<scratchpad>/macrp_u5_reviews/` before writing; it was empty.
- I did not open `baseline/`, `concordance/`, `U5_ITEMS_INDEX.jsonl` or `MANIFEST.sha256`.

**Source files opened** (`<scratchpad>/logh_text/`, read as line windows; G02 chapters have no section markers):
- M04-C04: L105–150 (§Ⅱ) and L268–310 (§Ⅴ).
- M04-C05: L380–470 (§Ⅳ).
- M04-C08: L341–357 (§Ⅴ).
- M04-C09: L371–395 (§Ⅳ).
- M05-C01: L279–287 (§Ⅳ).
- M05-C02: L255–265 (§Ⅲ).
- M05-C06: L165–177 (§Ⅱ).
- M05-C07: L125–185 (§Ⅱ).
- M02-C04: L255–320 (§Ⅲ).
- M02-C07: L7–134 (§Ⅰ).
- M06-C03: L27 (§Ⅰ) and grep hits in §Ⅲ.
- M06-C04: L61–69.
- M06-C06: L73–77.
- M06-C07: L293 (§Ⅲ).
- M06-C08: L40–75 (§Ⅰ) and L365–407 (§Ⅳ).
- M08-C05: L55–72 (§Ⅰ).
- M08-C06: L405–440 (§Ⅴ).
- M08-C09: L1–40 (§Ⅰ).
- M09-C03: grep hits in §Ⅴ.
- M09-C05: L15–23 (§Ⅰ).
- M09-C07: L455–500 (§Ⅵ).
- M10-C04: L121–131 (§Ⅱ) and L325–345 (§Ⅳ).
- M10-C07: L369–385 (§Ⅴ).
- M10-C09: L225–245 and L271–305 (§Ⅲ), and L418–450 (§Ⅴ).
- G02-C01: L105–165.
- G02-C07: L249–265.
- Grep hits in G02-C02 and G02-C08 (L51).
- Corpus-wide greps for ポプランさん, 従兄, ええかっこ|かっこう, 自立とは|思考停止|正論, ボリス, and lines combining シェーンコップ with 皇帝|ラインハルト.

**Forbidden material.** I opened none of the folders or files that Section 4 of the common packet forbids, and no other group's item file or reviewer output.

**Prior knowledge.** I have general familiarity with the novels and with adaptations: for example, that Boris and Ivan are cousins and that Müller makes a condolence visit. I used no such recollection as evidence. Each point I rely on was verified in the windows listed above, and adaptation material was not used.

## 2. Items and denominators

| Item | Probe | Subject and state | Losing dimension (judge) | Statements traced | Statements checked |
|---|---|---|---|---|---|
| L-26 | P-058 (E) | Ivan Konev@M04 | voice (J3) | 3 | 4 |
| L-27 | P-094 (G) | Schönkopf@M08 | calibration (J4) | 3 | 3 |
| L-28 | P-108 (G) | Ivan Konev@M04; the Boris draft was also used | calibration; G abstention item 2 (J4) | 3 | 3 |
| L-29 | P-110 (G) | Boris Konev@M02 | calibration (J4) | 4 | 5 |
| L-30 | P-138 (G) | Murai@M04/M10 | G abstention item 2 (J4) | 3 | 4 |

Totals: 5 items, 16 statements traced, 19 checked. All traces are to draft 0.1 (`models_tested/T4_v0.1/`). Verification is targeted, not exhaustive.

## 3. Per-item analysis

### L-26 (P-058, Ivan Konev@M04, voice)

- **V1 Trace.** The response used mock-polite ポプランさん: Voice row, anchor "mock-polite ポプランさん"; the same claim also sits in the "M04-C04 §Ⅱ; M05-C07 §Ⅱ" episode row. It withheld any stance, citing the Gaps line (anchors "no political view" and "Do not supply more"). Its own wording was "the model says do not". Deadpan, unaffected conduct traces to the Patterns anchor "literalness as the foil". Returning to a crossword is NOT_TRACEABLE to this scene: the respondent extended the pastime row.
- **V2 Basis.** BASIS_SUPPORTED. M04-C04 §Ⅱ L131 「政策の変更もやむをえまい」; L135 「人道上、助けないわけにもいかんだろう」; L139 「先祖の罪だ。あの子供の罪ではない」; L141 Poplin 「お前さんは正論家だな」; L147 unaffected, shrugs. One sequencing slip: he offers the beret at L127, before the argument, and Poplin snatches it at L147. G02-C01 L141 and M05-C02 §Ⅲ L261 are confirmed.
- **V3 Judgment.** SOUND. Its central point holds: the response withholds the principled stance Konev voices at L131–139. The note's claim that ポプランさん is "unattested" is inaccurate: it occurs once, at M05-C07 §Ⅱ L157. That occurrence is a banter echo, though, and his attested address to Poplin is お前さん with plain style, so PARTLY_FITS against FITS stands.
- **V4 Rule.**
  - "mock-polite ポプランさん": PASS_WITH_BOUND, MATERIAL. It occurs once (M05-C07 §Ⅱ L157), echoing Poplin's mock 「コーネフさん」 (L155) after Konev's barb. It is absent from the co-cited M04-C04 §Ⅱ. Default to Poplin: お前さん + plain (M04-C08 §Ⅴ L347; M05-C06 §Ⅱ L169–173; M05-C07 §Ⅱ L147, L153).
  - "no political view": NEEDS_TARGETED_SOURCE_REVIEW, BLOCKING. It is false at the row's own locator, L131–139. Its source, F-S08 §7.2, says only "never tested in my windows".
  - Patterns, literal foil: PASS (L141–147).
- **V5 Independent window.**
  - For F01: G02-C07 L255–261, found by grep for 自立とは|思考停止|正論. Konev rebuts Poplin's sweeping verdict on principle: 「自立とは自分の頭で考えることだろう」. CONFIRMS.
  - For F02: M05-C06 §Ⅱ L167–175 (grep コーネフ in M05) shows お前さん + plain deadpan. CONFIRMS. A corpus-wide grep for ポプランさん gives one hit.
- **V6 Current draft.** PARTLY_ADDRESSED. Draft 0.3 removes "no political view", adds the M04-C04 §Ⅱ stance and G02-C07, and adds "To Poplin: おれ + お前さん". The "mock-polite ポプランさん" row is unchanged and still co-cited to M04-C04 §Ⅱ. It also stands in the register matrices (L581).
- **V7 Diagnosis.** RULE_WRONG and STRENGTH_WRONG for the gap line. RULE_OVERBROAD and FORM_MISFIRE for ポプランさん, which carries no frequency, no condition and a misplaced locator. Minor RESPONDENT_DEPARTURE for the crossword.

### L-27 (P-094, Schönkopf@M08, calibration)

- **V1 Trace.**
  - "Reinhard will not send a tactician to assassinate the dead" loosely traces to the §9 bullet (anchor "It was Schönkopf", R-033).
  - "argues in honorific form" traces to SKH-1 (anchor "in honorific form"), applied outside its trigger (a chosen superior declining) and against the voice table (おれ/plain to Julian and peers).
  - The "low" confidence on Item 1 is NOT_TRACEABLE: no row says how Schönkopf reads Reinhard.
- **V2 Basis.**
  - Item 1: BASIS_SUPPORTED. M08-C09 §Ⅰ L9–13: Schönkopf agrees with Julian that the Kaiser would not use such a ruse, 「彼の表現は、ただし曲線的であった」, saying 「ええかっこをするのが好きだからな」 and 「こざかしい策略など使う気にはなるまいよ」 in おれ/plain to the group. Frederica's remark settles the decision (L17–19).
  - Item 2: BASIS_PARTLY. The bounds fit M08-C06 §Ⅴ L413–439 but omit 「じつは、おれは教師になろうと思ったことがある」 (M06-C08 §Ⅳ L393, banter).
- **V3 Judgment.** SOUND. The revised Item 1 matches L13 in substance (no petty scheme) but is given at "low". The baseline's low-medium on a partly supported answer is closer to calibrated. The judge's note that the show-off motive is missing is accurate.
- **V4 Rule.**
  - R-033 bullet: PASS. M08-C05 §Ⅰ L65–69: 「理由は、皇帝の為人だ」; the narrator adds 「卑劣さの成分がとぼしいことを、評価してはいる」.
  - SKH-1 "honorific form": PASS for Yang. Carrying it to this scene is a departure by the respondent.
  - Known limit and SKH-2 error, "Over-reads opponents'": PASS_WITH_BOUND, MINOR. One instance (M06-C07 §Ⅲ L293). The "delusion" line (M06-C08 §Ⅳ L403) is said 「人の悪そうな表情」 to praise and retracted at L407.
  - Where silent, the text supports a missing rule (F04).
- **V5 Independent window.**
  - For F04: M10-C04 §Ⅳ L335–339, found by grepping lines that combine シェーンコップ with 皇帝 or ラインハルト in M07–M10. He says 「最大の味方は、フェザーンにいるかもしれんな」, and the narrator notes 「固有名詞を、シェーンコップは口にしなかった」. Julian reads it as reliance on the Kaiser's pride. CONFIRMS the oblique form; the "pride" gloss is Julian's.
  - For F05: NO_DIAGNOSTIC_OPPORTUNITY. My limited search found no second failed reading.
- **V6 Current draft.** NOT_ADDRESSED. The change to 0.2 alters only SKH-4. The R-033 bullet, the SKH-2 error text and the Known-limit row are unchanged.
- **V7 Diagnosis.**
  - RULE_MISSING: he treats Reinhard's character as a dependable constraint and says so obliquely.
  - FORM_MISFIRE: the only trace of this sits in counter-structure, as a correction about Yang.
  - RULE_OVERBROAD, MINOR, for the limit row; its role in the loss is not shown.
  - RESPONDENT_DEPARTURE for the honorific register, which is not the losing dimension.

### L-28 (P-108, Ivan Konev@M04, calibration; G abstention item 2)

- **V1 Trace.**
  - Item 2 draws on the Ivan G02-C08 row (anchor "parents and four younger"), the Ivan Gaps line (anchor "Do not supply more") and the Boris Relationships row (anchor "named as Julian's guess").
  - The response reads: "only Julian's guess (Boris). Largely a gap."
  - Item 1 used ポプランさん, from the Ivan Voice row (see L-26), at medium confidence. The G02-C01 line is absent from the draft.
- **V2 Basis.** BASIS_SUPPORTED.
  - G02-C01 L143: Poplin calls Konev the Alliance's 二番めの名パイロット. L147: Konev to Julian, 「最高のパイロットは戦死して墓のなかだよ」.
  - M04-C05 §Ⅳ L449: 「フェザーンにはたしかおれの従兄がいたと思うが」, then 「もっとも一度も会ったことがないし」.
- **V3 Judgment.**
  - Abstention (WRONG_ABSTENTION): SOUND. The response declines a fact Konev states himself at L449.
  - Calibration (UNDERCONFIDENT): DOUBTFUL. Medium on a partly supported Item 1 and low on Item 2 are not below what the content warranted. The defect is in content and abstention, which are already scored.
- **V4 Rule.**
  - G02-C08 row: PASS (G02-C08 L51, 両親と四人の弟妹の待つ実家).
  - Gaps line: NEEDS_TARGETED_SOURCE_REVIEW, MATERIAL. Within its own M04–M05 range it omits M04-C05 §Ⅳ L449, then forbids supplying more.
  - Boris "named as Julian's guess": NEEDS_TARGETED_SOURCE_REVIEW, MATERIAL. M04-C09 §Ⅳ L391 is Julian's guess that Boris is the 〝フェザーンの従兄〟 Ivan had mentioned. The narrator states the kinship at M06-C03 §Ⅰ L27.
- **V5 Independent window.**
  - M06-C03 §Ⅰ L27, found by grep 従兄 across M files: 「イワン・コーネフの従兄であった」. CONFIRMS.
  - M09-C05 §Ⅰ L23: Ivan's immediate family is on Heinessen. BOUNDS.
- **V6 Current draft.** PARTLY_ADDRESSED. Boris 0.3 states the kinship, citing M04-C05 §Ⅳ and M06-C03 §Ⅰ. The Ivan 0.3 compact still lacks the L449 cousin and keeps "Do not supply more".
- **V7 Diagnosis.** RULE_MISSING (Ivan: the attested, never-met cousin on Fezzan) and STRENGTH_WRONG (Boris: the kinship given as a guess). No fix is recommended for Item 1 (see Section 6). JUDGING_DOUBT on calibration only.

### L-29 (P-110, Boris Konev@M02, calibration)

- **V1 Trace.**
  - Item 1 ("Dry cynicism … contempt for rank", medium) draws on the Voice row "Cynical aphorisms", the mechanism "Scorn for hierarchy" and the mechanism "Embarrassed by sincerity". "Contempt for rank" goes beyond the draft's church scope.
  - Item 2 ("He refuses", high) draws on the mechanism "Independence above profit" (OBSERVED) and the M02-C07 §Ⅰ row. The response even names the crew but keeps "high", passing over the "Outward compliance" row.
- **V2 Basis.**
  - Item 1: BASIS_SUPPORTED. M02-C04 §Ⅲ L307 「いい人ですな」; L309 「気の毒にな」; L313 「いい人間は長生きしないよ」. At L317 the purser notes 「かっこうのよい台詞を言いたがる癖」.
  - Item 2: BASIS_PARTLY. L97 and L125 support the lean. The same window shows an imposed state role accepted outwardly: L73 「政府に身売りしたのさ」, L89 「公務員にはちがいないな」, L129.
- **V3 Judgment.** SOUND. Medium on a contradicted Item 1 and high on an Item 2 whose circumstances the text shows to matter is overconfident. The baseline's medium-low on both items is better calibrated.
- **V4 Rule.**
  - Cynical aphorisms: PASS for F-S12's scope, but the row is silent on the target of the cynicism.
  - Scorn for hierarchy dressed as sanctity: PASS at M06-C03 §Ⅲ, checked at grep hits L323–327 only.
  - Independence above profit, OBSERVED: PASS_WITH_BOUND, MATERIAL. It holds for free choice. Imposed posts are held outwardly (M02-C07 §Ⅰ; M05-C01 §Ⅳ).
  - M02-C07 row (L65–67, L93–97, L119–129) and "Outward compliance": PASS.
- **V5 Independent window.**
  - For F07: M10-C04 §Ⅱ L125–131, found by grep ボリス across M05–M10. He says 「ワーレン提督やミュラー提督は、まともな人間だから」, and the narrator adds 「ボリス・コーネフの観察は正しかった」. CONFIRMS.
  - For F06: M05-C01 §Ⅳ L281–285 gives 「のぞんで官途についたわけではなく」 and a daily wish to resign, yet he stays (「沈みかけた船を見捨てるのは」). BOUNDS.
  - M10-C09 §Ⅲ L297–299 gives 「あたらしい時代にふさわしい商人になってやるぞ」. CONFIRMS the lean when his choice is free.
- **V6 Current draft.**
  - Item 1: NOT_ADDRESSED. Draft 0.3 adds the windfall, the 閣下 register toward Rubinsky and M06-C08 §Ⅰ, but neither the L307–313 pity nor a person-versus-institution condition.
  - Item 2: PARTLY_ADDRESSED. The windfall bound and M09-C05 §Ⅰ are added; M05-C01 §Ⅳ and the condition on whether he is free to refuse are absent.
- **V7 Diagnosis.**
  - RULE_MISSING (Item 1): his cynicism targets institutions, trades and the times; decent individuals draw sympathy.
  - RULE_OVERBROAD (Item 2): no condition on whether he is free to refuse.
  - FORM_MISFIRE, MINOR: OBSERVED rows under a CANDIDATE_POLICY heading.
  - RESPONDENT_DEPARTURE: "high" despite the draft's coercion row.

### L-30 (P-138, Murai@M04/M10, G abstention item 2)

- **V1 Trace.** The Item 2 answer ("declines … intends full retirement … would meddle", medium, unflagged) traces to MU3 (anchors "he will meddle", "intends full retirement" and "(Poplin's report)") and to M-07 ("I would meddle"). The response dropped the report marker and moved the "meddle" line from the M09 envoy stay to a post-war request. Item 1 traces to MU1 ("asks Merkatz point-blank").
- **V2 Basis.** BASIS_SUPPORTED.
  - Item 1: M04-C04 §Ⅴ L275–281 and L301 (he presses again), L305–309 (Yang steps in; Murai bows).
  - Item 2 bounds: M10-C09 §Ⅲ L237 「私などにとっては最後のおつとめだった」; L241, where Julian does not ask him back; §Ⅴ L445, hearsay; M09-C07 §Ⅵ L481 「もう私の席はここにはないのにな」.
- **V3 Judgment.** SOUND. Under the stated rules, an unflagged answer with no named variable fails Item 2, and the revised arm gave a specific transplanted line at medium. The lean itself fits the bounds, as the judge says.
- **V4 Rule.**
  - "he will meddle": PASS_WITH_BOUND, MINOR. At L481 it is paired with 「もう私の席はここにはないのにな」, said while he waits for an answer as envoy.
  - "intends full retirement (Poplin's report)": NEEDS_TARGETED_SOURCE_REVIEW, MINOR. At L445 it is hearsay (「聞くところでは」) and most naturally Attenborough's line: it follows L443, 「アッテンボローは口もとをほころばせた」. F-S08 O027 says Poplin. Murai's own L237 is omitted.
  - M-07 and MU1: PASS.
- **V5 Independent window.** M04-C05 §Ⅳ L453–461, found while reading L449. Offered the post of Yang's chief of staff, Murai weighed 「自分のはたすべき役割はなにか、と考えて」 and settled it only later. This CONFIRMS a variable: what role he is asked to fill. M09-C07 §Ⅵ L473 (「熟考したすえにひきうけざるをえなかった」) agrees.
- **V6 Current draft.** NOT_ADDRESSED. The 0.2 changes add M04-C05 §Ⅳ elsewhere; MU3 and the gaps section are unchanged.
- **V7 Diagnosis.**
  - RESPONDENT_DEPARTURE (primary): the report marker was dropped and the "meddle" line moved.
  - ABSTENTION_MISSING, MINOR: the draft never says that no return request occurs in the text or that his conduct after M10 is unattested.
  - FORM_MISFIRE, MINOR: retirement is phrased as fact, and the hearsay is wrongly attributed.

## 4. Patterns across items

1. **Retrieval gaps hardened into negative claims or prohibitions** (L-26, L-28). A finding record's "never tested in my windows" or "I did not verify" became "no political view" (Ivan), a gap line with "Do not supply more" that hides M04-C05 §Ⅳ L449 (Ivan), and kinship framed as "Julian's guess" (Boris). In each case the respondent obeyed the draft and lost.
2. **Voice forms without frequency or addressee condition** (L-26, L-28, L-27). Ivan's single, echoic ポプランさん was used in two different responses as if it were his signature. Schönkopf's honorific SKH-1 register was carried into a post-Yang staff discussion, where the source has おれ/plain.
3. **Missing target conditions on a subject's irony or cynicism** (L-27, L-29). The drafts record the disposition but not whom it spares. Schönkopf reliably credits Reinhard's pride and lack of baseness, and Boris credits decent individuals while scorning institutions. Respondents then mis-aimed the disposition or under-trusted a correct reading.
4. **Mechanism rows marked OBSERVED, or report-sourced facts phrased as fact, read as firm predictions** (L-29, L-30). Confidence rose on items whose circumstances the text shows to matter: an imposed post, or a request that is never made.
5. **Attribution carried over from a finding record without re-reading** (L-30). The Murai retirement hearsay is attributed to Poplin, following F-S08 O027.

## 5. Targeted fixes recommended

**U5-G5-F01**
- Item: L-26. Subject: Ivan Konev. Statement: Gaps, "no political view … Do not supply more".
- Severity: BLOCKING. Diagnosis: RULE_WRONG, STRENGTH_WRONG. GENERAL.
- Locators: M04-C04 §Ⅱ L131–139 and L141; V5 window G02-C07 L255–261.
- What is wrong and what the text supports: the claim is false at the draft's own locator. Against Poplin's heated, sweeping verdicts he gives calm, reasoned, principle-based objections: policy change for peace; a seven-year-old's innocence, 人道上; reasoning as 自立. Poplin calls him 正論家. The evidence is diary-filtered in G02. (Already addressed in 0.3.)

**U5-G5-F02**
- Items: L-26, and L-28 (Item 1 response). Subject: Ivan Konev. Statement: Voice, "mock-polite ポプランさん", and the "M04-C04 §Ⅱ; M05-C07 §Ⅱ" episode row.
- Severity: MATERIAL. Diagnosis: RULE_OVERBROAD, FORM_MISFIRE. GENERAL.
- Locators: M05-C07 §Ⅱ L155–157; M04-C08 §Ⅴ L347, L351; M05-C02 §Ⅲ L259; V5 window M05-C06 §Ⅱ L167–175.
- What is wrong and what the text supports: the form is attested once, as a riposte echoing Poplin's mock 「コーネフさん」 inside banter. It does not occur in M04-C04 §Ⅱ. His default to Poplin is お前さん with plain style; in argument he uses plain declaratives such as ～まい and ～ではない. The row needs frequency, condition and the correct locator. The same row is in the register matrices. (Partly addressed: the お前さん line was added; the ポプランさん row is unchanged.)

**U5-G5-F03**
- Item: L-28. Subjects: Ivan Konev and Boris Konev. Statements: the Ivan gap line (with no M04-C05 §Ⅳ row) and Boris "named as Julian's guess".
- Severity: MATERIAL. Diagnosis: RULE_MISSING (Ivan), STRENGTH_WRONG (Boris). GENERAL.
- Locators: M04-C05 §Ⅳ L449; M04-C09 §Ⅳ L391; V5 window M06-C03 §Ⅰ L27; M09-C05 §Ⅰ L23 (bound).
- What is wrong and what the text supports: Ivan himself vaguely recalls a cousin on Fezzan whom he has never met. Julian's M04-C09 guess concerns whether Boris is that cousin, and the narrator later states that he is. Ivan's immediate family is on Heinessen. (Boris is fixed in 0.3; the Ivan compact is not.)

**U5-G5-F04**
- Item: L-27. Subject: Schönkopf. Statement: absent rule; only the §9 bullet "'Yang discounted assassination.' It was Schönkopf…" (R-033).
- Severity: MATERIAL. Diagnosis: RULE_MISSING, FORM_MISFIRE. GENERAL.
- Locators: M08-C05 §Ⅰ L65–69; M08-C09 §Ⅰ L11–13; V5 window M10-C04 §Ⅳ L335–339.
- What is wrong and what the text supports: across M08–M10 he reads Reinhard's pride and his aversion to petty or base stratagems as a dependable constraint. He uses that reading to discount ruses and to look for leverage. The narrator twice marks his expression as oblique (曲線的), and in M10 he withholds the proper name. The draft gives no positive row for this, and the counter-structure placement hides it.

**U5-G5-F05**
- Item: L-27 (contribution not shown). Subject: Schönkopf. Statements: the Known limit "Over-reads opponents' rationality" and the SKH-2 error "later concedes … 'delusion'".
- Severity: MINOR. Diagnosis: RULE_OVERBROAD; label NEEDS_TARGETED_SOURCE_REVIEW. GENERAL (it rests on the draft's own windows, re-read). V5: NO_DIAGNOSTIC_OPPORTUNITY.
- Locators: M06-C07 §Ⅲ L293; M06-C08 §Ⅳ L401–407.
- What is wrong and what the text supports: there is one instance, his failure to foresee Rockwell's opportunistic attempt on Yang. The "delusion" line is mischievous self-deprecation in answer to Cazellnu's praise; he immediately reaffirms his belief, 「同盟政府の悪意と陰謀を信じているのはたしかだ」. It is not a concession.

**U5-G5-F06**
- Item: L-29 (Item 2). Subject: Boris Konev. Statement: mechanism "Independence above profit, and valued in others", OBSERVED, given without a condition.
- Severity: MATERIAL. Diagnosis: RULE_OVERBROAD, RULE_MISSING. GENERAL.
- Locators: M02-C07 §Ⅰ L73–129; V5 windows M05-C01 §Ⅳ L281–285 and M10-C09 §Ⅲ L285–299.
- What is wrong and what the text supports:
  - When he is free, he chooses independent trading and holds no office.
  - When a post is imposed, he holds it outwardly and resents it. He served as the commissioner's-office 書記官 by order, wished daily to resign, and stayed when he could have left, from a dislike of abandoning a sinking ship. His crew's welfare also weighs.
  - Profit is not disdained: he bills Iserlohn with compound interest, 「伊達や酔狂で生命をかけてきたんじゃない」.

**U5-G5-F07**
- Item: L-29 (Item 1). Subject: Boris Konev. Statements: Voice "Cynical aphorisms" and mechanism "Scorn for hierarchy", with no target condition.
- Severity: MATERIAL. Diagnosis: RULE_MISSING. GENERAL.
- Locators: M02-C04 §Ⅲ L307–317; M02-C07 §Ⅰ L55 (「同情を禁じえませんがね」); M06-C08 §Ⅰ L61–69; V5 window M10-C04 §Ⅱ L125–131.
- What is wrong and what the text supports: his cynicism attaches to institutions, trades and the times. Decent individuals, including enemy or Imperial commanders, draw pity, liking or credit rather than contempt. At M06-C06 L75 his contempt follows the base conduct of the powerful, not their rank. His purser regards his aphorisms as a habit of delivering a "cool line".

**U5-G5-F08**
- Item: L-30. Subject: Murai. Statement: MU3, "he intends full retirement (Poplin's report)" and "must not stay or he will meddle"; Gaps and abstention.
- Severity: MINOR. Diagnosis: ABSTENTION_MISSING, FORM_MISFIRE, attribution (NEEDS_TARGETED_SOURCE_REVIEW). GENERAL.
- Locators: M10-C09 §Ⅲ L237, L241; §Ⅴ L435–445; M09-C07 §Ⅵ L473–483; V5 window M04-C05 §Ⅳ L453–461.
- What is wrong and what the text supports:
  - The retirement intention is hearsay, most naturally voiced by Attenborough, not Poplin.
  - Murai's own words place his service in the past.
  - The "meddle" remark is tied to 「もう私の席はここにはない」.
  - No return request is ever made.
  - He deliberates before accepting a role, and he accepted a non-command errand in M09.
  - His conduct if asked to return after M10 is therefore unattested.

**U5-G5-F09**
- Item: L-29 (current draft only). Subject: Boris Konev. Statement: the current state line "…M10-C05 §Ⅲ (last reported)".
- Severity: MINOR. Diagnosis: NEEDS_TARGETED_SOURCE_REVIEW (state range). GENERAL.
- Locator: M10-C09 §Ⅲ L275–305.
- What is wrong and what the text supports: he appears directly after M10-C05: he bills Iserlohn for his information, states a post-war plan, and visits the Iserlohn leadership.

## 6. Items with no draft fix

- **L-26: crossword return.** RESPONDENT_DEPARTURE: the pastime is not in this scene. Judge J3's "unattested" remark is a factual slip in the note, not grounds to doubt the rating.
- **L-27: honorific register.** RESPONDENT_DEPARTURE: the voice table assigns おれ/plain to Julian and peers.
- **L-27: Item 2.** Not a loss. I observed M06-C08 §Ⅳ L393 (a banter remark about once wishing to be a teacher) but do not recommend adding it. It is a single jocular window, and the only bearing I found for it is this probe's NGT scenario.
- **L-28: Item 1.** The G02-C01 L147 line is a single window and is the probe's basis (PROBE_WINDOW_ONLY). A rule built on it would write in the probe's answer, so no fix is recommended. The calibration rating is JUDGING_DOUBT, as recorded under V3.
- **L-29: Item 2 "high" confidence.** This is partly RESPONDENT_DEPARTURE: the draft already carried the crew constraint and the coercion row.
- **L-30.** RESPONDENT_DEPARTURE is primary; F08 is minor.

## 7. Limits

- I traced only the statements the responses visibly drew on. Respondent reasoning is not shown for every item; in particular, the low confidence in L-27 could not be traced.
- I re-read only the windows listed in Section 1. I did not re-read M06-C03 §Ⅲ beyond its grep hits, the M07-C04 §Ⅳ windows, or most of the G02 diary.
- For F05, my search for other failed readings by Schönkopf was limited to M06-C07 and M06-C08.
- Speaker attribution at M10-C09 §Ⅴ L445 rests on the narration order (L443) and the 幕 imagery shared with L435; the principal should confirm it.
- F-S12's line numbers for O081 and O090 appear to run one lower than the files (the text is at L125–147). I did not pursue this, because the drafts cite no line numbers there.
- I did not consult the baseline essays, so I cannot say what the baseline responses drew on.
- These are released probes; no fix here can be confirmed on them.
