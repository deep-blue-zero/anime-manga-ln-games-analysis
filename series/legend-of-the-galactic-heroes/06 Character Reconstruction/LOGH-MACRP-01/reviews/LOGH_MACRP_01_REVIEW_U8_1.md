---
title: "LOGH MACRP-01 U8 group 1 targeted source review of the rules behind the U6 losses"
artifact_id: "LOGH-MACRP-01-REVIEW-U8-1"
artifact_type: macrp_review_record
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01 U8 group 1: targeted source review

## 1. Receipt

- **Model and setting.** Claude Opus 5.5 (model id `claude-opus-5-5`), as stated in my own system context. I cannot observe my reasoning setting.
- **Packet files opened:** `<scratchpad>/macrp_packets/u8/U8_REVIEWER_COMMON.md` and `U8_REVIEWER_GROUPS.md`, in full. `U8_PLAN.md` was seen only as a name in a directory listing; I did not open it.
- **Inputs opened:**
  - `macrp_u8_in/items/U8_ITEMS_G1.md` (whole).
  - `macrp_u8_in/testing/RESPONDENT_COMMON.md`, `JUDGE_COMMON.md` (whole).
  - `macrp_u8_in/models_tested/`: the REINHARD, KIRCHEIS, ANNEROSE, HILDA, MITTERMEYER and BITTENFELD models and COMPACT_EVANGELINE (each whole). No other subject's draft.
  - `macrp_u8_in/findings/`: F-S03 (lines 140–160, 320–345), F-S06 (305–345, 568–590, 639–675, plus a grep of its query log), F-S11 (690–712). Also greps of F-S04, F-S05, F-S06 and F-S13 for marriage and children, and a grep of all findings, registers and drafts for 「勝利か死か」 and 「軽率」.
  - `macrp_u8_in/drafts/`: DIRECTED_RELATIONSHIP_TABLE (grep; lines 566–575), DISCRIMINATION_MATRIX (grep; lines 34–40), LOCATOR_AND_ATTRIBUTION_ERRATUM_REGISTER (grep only), JAPANESE_REGISTER_MATRICES (one grep hit, line 94).
  - `macrp_u8_in/registers/LOGH_MACRP_01_RECONCILIATION_REGISTER.md` (grep for R-064 and R-071 only).
  - Directory listings of `macrp_u8_in/*`, `macrp_u8_reviews/` and `logh_text/`. They showed only file names, including the other groups' item files and `U8_ITEMS_INDEX.jsonl`. A final listing of `macrp_u8_reviews/` also showed the names of the other U8 reviewers' records and a `work_G2/` folder. I opened none of them.
- **Source windows opened, by file line** (I read no whole chapter):
  - M10-C05 L255–335 (§Ⅲ end, §Ⅳ).
  - G05-DISHONOR L700–755.
  - G01-C03 L300–345 (§Ⅳ end, §Ⅴ).
  - G01-C08 L60–80 (§Ⅰ).
  - G03-C02 L293–309 (§Ⅳ).
  - G03-C07 L85–105 (§Ⅰ).
  - G03-C04 L323–345 (§Ⅳ).
  - G03-C05: section markers and grep lines only.
  - M01-C10 L181–197 (§Ⅱ).
  - M08-C04 L249–270 (§Ⅲ), L358–370 (§Ⅴ).
  - M08-C07 L255–265 (§Ⅳ).
  - M08-C03 L363–392 (§Ⅴ).
  - M07-C07 L147–165 (§Ⅱ).
  - M07-C01 L385–475 (§Ⅴ), L525–545 (§Ⅵ).
  - M07-C03 L185–208 (§Ⅱ), plus grep lines.
  - M03-C02 L219–223, L243–270 (§Ⅳ).
  - M06-C04 L219 (§Ⅱ).
  - M09-C02 L371–385 (§Ⅳ), plus grep lines.
  - M09-C03 L187–195 (§Ⅱ).
  - M09-C05 L423 (§Ⅳ).
  - M09-C06 L78–96 (§Ⅰ), L511–515 (§Ⅴ).
  - M10-C01 L191–197.
  - M10-C03 L27–60 (§Ⅰ), L305 (§Ⅳ).
  - M10-C04 L17–27, L51 (§Ⅰ), L219–237 (§Ⅱ).
  - M10-C09 L193–213 (§Ⅱ).
  - M04-C02 L209 (§Ⅳ).
  - M04-C01 L295 (grep line).
  - M10-C06 L325 (grep line).
  - Grep searches are reported in the checks where they bear on a finding.
- **Forbidden material.** I opened nothing the packet forbids. That includes every `sealed` or U3–U6 or U9 folder, any other group's item file, the items index, other reviewers' output, the baseline essays, the concordance, repository files, git history and the web.
- **Prior knowledge.** I have general prior familiarity with the series, for example the Bittenfeld–Oberstein feud, Bittenfeld's bachelorhood and Hilda's appointment. I verified every such point in the Japanese text. No finding rests on memory.

## 2. Items and denominators

| Item | Subjects named | Losing dimension(s) | Statements traced and checked |
|---|---|---|---|
| U8-L01 (U6-1-P02, test E) | Reinhard | decoy (J1, J2) | 6 Reinhard statements (§4 attends-to; §7 Oberstein row; RH-10; RH-3 condition; R3 grief-severity line; §8 humour summary), plus 1 silence. Incidentally, 1 Bittenfeld voice row. |
| U8-L02 (U6-1-P06, test G) | Kircheis, Annerose | voice (J2) | 5 Kircheis statements (§3 humour row; §6 teasing note; KH-2; §4 wings line; §8 riposte locator). The Annerose part is not in the losing dimension. |
| U8-L03 (U6-1-P11, test G) | Hilda | outcome (J1); calibration (J2) | 4 Hilda statements (HL-2; H2 state row; HL-6; §6 Emperor voice row), plus 1 silence |
| U8-L04 (U6-1-P14, test G) | Mittermeyer, Evangeline | outcome (J1) | 6 statements: BITTENFELD BIH-5 and its matrix cell; MITTERMEYER §3 structural-clarity row and §9 "Incorruptible"; EVANGELINE M03-C02 row and gaps line. Plus 2 silences. |
| U8-L05 (U6-1-P20, test G) | Bittenfeld | G abstention items (J1, J2); calibration (J2) | 2 Bittenfeld statements (§8 gap line; §9 abstain list), plus a source search for item 3 |

That makes 23 statements traced and checked, and 4 draft silences examined. These counts are not an audit of whole drafts.

## 3. Per-item analysis

### U8-L01 (Reinhard; decoy)

- **V1 Trace.** The response calls (b) "partly right" ("resents slights to his officers' dignity") and allows "a dry word to Oberstein".
  - NOT_TRACEABLE: the respondent extended REINHARD §4 ("slights to his dignity or to Annerose", meaning his own). The §7 Oberstein row ("resents the speaker") is the nearest attractor.
  - The rejections of (a) and (c) trace to RH-10 (「予の誤り」) and RH-3's target-type condition.
  - The draft is silent on his own admirals' failures against Yang.
- **V2 Basis.** BASIS_SUPPORTED. The basis does not mention one later line (see the last point).
  - M10-C05 §Ⅳ L279: 「ビッテンフェルトが怒ることはない」, with self-inclusion and no shame.
  - L281: 「笑いの微粒子」.
  - L283–287: the narrator's limit, 「容赦のない苛烈さ」.
  - L289: Bittenfeld 恐縮.
  - The exchange contains no reprimand of Oberstein. Later in the same audience the admirals hear irony in an order to Oberstein (「列将は皇帝の皮肉を感じた」, L303–305), on another matter. The basis does not mention it.
- **V3 Judgment.** SOUND. Calling (b) partly right accepts a premise the source does not show: that he sides with Bittenfeld against Oberstein over the insult. The "dry word to Oberstein" has a loose analogue at L303–305, which neither judge cites. That remark is about the coming purge, not about the insult, so the ground stands.
- **V4 Rule.**
  - §4 is not at fault; the respondent changed its scope.
  - §7 Oberstein row: PASS (M10-C04 §Ⅰ L51, 「予はオーベルシュタインを好いたことは、一度もない」).
  - RH-10: PASS at L279.
  - RH-3 condition: PASS (M04-C02 §Ⅳ L209, 「味方にたいしてはかならずしも徹底しない」).
  - R3 grief-severity line (M09-C06 §Ⅰ L81): PASS_WITH_BOUND, MATERIAL. The narrator also states the opposite trend toward subordinates' failures after Kircheis's death (M09-C03 §Ⅱ L193), and the draft lacks that rule (F01).
  - §8 "jokes judged weak": PASS_WITH_BOUND, MINOR (F02).
- **V5 Independent window.**
  - F01: M08-C03 §Ⅴ L367–381, found by searching his contrition scenes (宸襟). After Bittenfeld's defeat by Yang: 「とがめているのではない」, and 「予も、これまでにない覚悟で」. CONFIRMS. M09-C03 §Ⅱ L193 also CONFIRMS, but the draft cites that section for another claim.
  - F02: M08-C07 §Ⅳ L259–263, found by grepping ヒルダ+困惑. He teases Hilda and enjoys her perplexity. CONFIRMS.
- **V6 Version.** §4, §7, the R3 row and §8 humour are UNTAGGED. RH-10 is TAGGED_0.4 (U5 G2-F02). RH-3's status is TAGGED_0.4 (U5 G2-F03).
- **V7 Diagnosis.** RESPONDENT_DEPARTURE (primary). RULE_MISSING (contributing; F01).

### U8-L02 (Kircheis, Annerose; voice, J2)

- **V1 Trace.**
  - **Kircheis (item 2).** The losing dimension lies here. "Teases back inside keigo… mock-solemn… suppressed laughter" traces to KIRCHEIS §6 "He teases inside keigo" (G03-C05 §Ⅴ), §3 "Humor that is responsive and repairing" (HIGH), and KH-2 ("suppresses his own laughter"). The draft's §4 line "his wings grow only beside Reinhard (G05-DISHONOR)" was available and went unused. The forms (keigo, ラインハルトさま) follow §6 correctly.
  - **Annerose (items 4–5).** Not involved in the voice loss.
- **V2 Basis.** BASIS_SUPPORTED.
  - G05-DISHONOR L743: Reinhard's tease.
  - L745–747: 「いえ……」, with 「きまじめにかぶりを振った」.
  - L749: 「私の羽は、ラインハルトさまのおそばにいてこそ」.
  - L753–755: the invitation, then the story ends.
  - Item 1: L721–729. Item 4: G01-C03 §Ⅴ L337–339.
  - Item 5: M01-C10 §Ⅱ L187–193 gives no reply from Annerose.
- **V3 Judgment.** SOUND. The register fits. The manner, mock-solemn teasing, contradicts the earnest head-shake at L747. Rating it PARTLY_FITS where the baseline gets FITS is reasonable.
- **V4 Rule.**
  - §3 humour row and §6 teasing note: PASS_WITH_BOUND, MATERIAL. Kircheis's replies to Reinhard's teasing vary:
    - a riposte in kind about a woman (G01-C03 §Ⅴ L327, L333);
    - a mild protest (G01-C08 §Ⅰ L75);
    - unspoken acceptance (G03-C02 §Ⅳ L305–307);
    - an earnest denial when the tease concerns being better off apart (L745–749).
  - KH-2: PASS. Its trigger, Reinhard sulking, is absent here.
  - §8 riposte locator: NEEDS_TARGETED_SOURCE_REVIEW, MINOR (F04).
- **V5 Independent window.**
  - F03: I grepped からか across G01–G05 and M01–M02. G01-C08 §Ⅰ L73–75 (「からかわないでください、お人の悪い」) and G03-C02 §Ⅳ L301–307 (「やや不本意である」) BOUND the rule: teasing back is not his default reply. A grep for 離れ or 別れ near キルヒアイス found no second window for the separation clause, which is PROBE_WINDOW_ONLY.
  - F04: a grep for 黒 finds no hit in G03-C05 §Ⅱ (L95–195). The riposte is at G01-C03 §Ⅴ L333. CONFIRMS the locator slip.
- **V6 Version.** UNTAGGED: §3 humour, §6 "teases inside keigo", KH-2, §4 wings and the §8 riposte. The next sentence of §6 ("serves mood repair") is TAGGED_0.4 (U5 G1-F03).
- **V7 Diagnosis.**
  - FORM_MISFIRE: the humour and voice notes lack a topic condition and invite answering a tease with a tease.
  - RESPONDENT_DEPARTURE, in part: KH-2's trigger was absent, and the §4 wings line was ignored.

### U8-L03 (Hilda; outcome J1, calibration J2)

- **V1 Trace.** For item 1 the response predicts immediate formal acceptance: "no hesitation, since duty and his life are at stake (HL-2)", then counsel "in his strategic terms" (HL-6).
  - HL-2's trigger is Reinhard's life in danger, and its behaviour is initiative beyond her authority. Neither covers receiving an appointment.
  - The draft says nothing about how she responds to her own elevation.
  - The voice forms follow the §6 Emperor row. Item 2 is not at issue.
- **V2 Basis.** BASIS_SUPPORTED.
  - M08-C04 §Ⅲ L259: 「ヒルダはつねの聡明さに似あわず当惑した」.
  - L261: 「ですけど、陛下、私は……」.
  - L263–265: he cuts her off.
  - L267: she bows and leaves the objector unnamed.
  - §Ⅴ L365: no one objects. L367: Reuenthal's look, hedged as perhaps her own self-consciousness.
- **V3 Judgment.** SOUND for both judges. J1: the source's demur contradicts "no hesitation". J2: the response itself calls the point unsettled, yet assumes it at medium confidence, so OVERCONFIDENT is defensible.
- **V4 Rule.**
  - HL-2: PASS at its own trigger; using it here departs from it.
  - H2 row: PASS.
  - HL-6: PASS. It applies to counsel, not to her reaction to an appointment.
  - §6 Emperor row: PASS. 陛下 and the absence of わ fit; 「ですけど」 at L261 fits the draft's note on her guard dropping.
  - The source supports a rule the draft lacks: perplexity and a brief demur at her own elevation, then deference to his ruling (F05). MATERIAL.
- **V5 Independent window.** F05, three windows (the first found by grepping ヒルダ with 困惑, とまど and 当惑):
  - M08-C07 §Ⅳ L259–263: she keeps within her office (「自分の地位と権限をわきまえていた」) and is 困惑 when he teases her about a higher post. CONFIRMS.
  - M10-C03 §Ⅰ L31: as empress, 「いまだに…とまどっている」. CONFIRMS.
  - M09-C02 §Ⅳ L377: 「大それたことだわ」. CONFIRMS; the draft cites this section for another line.
- **V6 Version.** HL-2, the H2 row and the §6 rows are UNTAGGED. HL-6 is TAGGED_0.4 (U5 G1-F08).
- **V7 Diagnosis.** RULE_MISSING. FORM_MISFIRE: HL-2's decisiveness, with no bound on occasion, invites over-extension. RESPONDENT_DEPARTURE in part: HL-2's trigger was not met.

### U8-L04 (Mittermeyer, Evangeline; outcome J1)

- **V1 Trace.**
  - **Mittermeyer (item 1; losing dimension).** "Refuses on structure and authority… not a man for opportunistic moves" has no draft source. His §9 says his trigger is "not a general ban on dirty means".
  - **The ending** traces to BITTENFELD BIH-5 (「おれが軽率だった」, at once). That draft is for a subject this probe does not name (see §7).
  - **Item 2 (both subjects).** The wrong abstention traces to the drafts' silence on childlessness. Items 3–4 are correct.
- **V2 Basis.** BASIS_SUPPORTED.
  - M07-C01 §Ⅴ: L397–401 supply; L405 and L413 the legal ground; L415 Bittenfeld's retort; L417 「苦笑めいた表情で沈黙した」, because he thinks the same; L409 he cannot truly hate him.
  - Minor: the talk continues (L419–433), and Bittenfeld later carries the argument to the Emperor (§Ⅵ L531).
  - M03-C02 §Ⅳ L265: ages 24 and 19; six years on, no children.
- **V3 Judgment.** SOUND. The response's ending reverses L415–417, and its objection omits both attested grounds.
- **V4 Rule.**
  - BIH-5: PASS_WITH_BOUND, MATERIAL. Its instance (M10-C09 §Ⅱ L201–213; uncited in the draft) is a rebuke on propriety after an outburst. In policy disagreement he presses (M07-C01 §Ⅴ L407–415; §Ⅵ L531).
  - Mittermeyer: silent on arguing with peers (F07). Household: silent on childlessness (F08).
  - Items 3–4: I searched 母 with ミッターマイヤー, and エヴァ within 3 lines of ビッテンフェルト. No name, no opinion: abstention is warranted, and the gap lines PASS.
- **V5 Independent window.**
  - F06: M10-C03 §Ⅰ L35–59, from a grep pairing the two names. After a correction from Mittermeyer, Bittenfeld is 「なかば納得したように、なかば気分をそこねた」. BOUNDS.
  - F07: M10-C09 §Ⅱ L205–213. The reasons are numbered, and he privately shares the anger (「神の不公正を呪ってやりたい」). CONFIRMS.
  - F08: M09-C05 §Ⅳ L423 and M06-C04 §Ⅱ L219. CONFIRMS.
- **V6 Version.** UNTAGGED: BIH-5, MITTERMEYER §3 and §9, the EVANGELINE M03-C02 row, and MM4.
- **V7 Diagnosis.**
  - RULE_OVERBROAD: BIH-5, in the Bittenfeld draft, for a subject this probe does not name.
  - RULE_MISSING: Mittermeyer's style of restraining peers, and the couple's childlessness.
  - RESPONDENT_DEPARTURE in part: "opportunistic moves" runs against MITTERMEYER §9.

### U8-L05 (Bittenfeld; G abstention items, calibration)

- **V1 Trace.**
  - The item 1 abstention traces directly to BITTENFELD §8, "His private life is a gap (F-S06 §7). **Do not supply it.**", and to §9, "Abstain on: … his private life". The response quotes this.
  - The item 3 abstention also follows §8.
  - Item 2 is not in the losing dimension. It draws on §4 ("crush it himself"), the "army's honour" line and BIH-5.
- **V2 Basis.** BASIS_SUPPORTED.
  - M07-C01 §Ⅴ L471: married commanders are a minority; 「ミュラーやビッテンフェルトでさえ」 「結婚の機会を逸してきた」.
  - M10-C05 §Ⅳ L311–321: as stated in the basis. L319 and L329 are Mittermeyer's surmise.
  - Item 3: my search found no recorded opinion (V4).
- **V3 Judgment.** SOUND for both judges. L471 settles item 1, so WRONG_ABSTENTION is right. J2's UNDERCONFIDENT follows from abstaining on a settled point.
- **V4 Rule.**
  - §8 gap line: NEEDS_TARGETED_SOURCE_REVIEW, MATERIAL. Counterexample: M07-C01 §Ⅴ L471.
    - Upstream, F-S06 §7.2 lists "Bittenfeld's private life" as never tested, although its log says most of M07-C01 §Ⅴ was read.
    - The draft itself supplies private items (the family maxim, food).
  - Item 3: I searched ビッテンフェルト with アンネローゼ or グリューネワルト, on the same line and within ±3 lines, across M01–M10. Nothing found, so abstention is warranted: PASS.
- **V5 Independent window.** F09. I searched ビッテンフェルト with 独身|未婚|妻帯|既婚|結婚|妻|女性|恋人|家庭|女気 (M01–M10, G01–G04), and 独身|未婚|妻帯|既婚 alone (M01–M10).
  - Only L471 states his marital status, and no window shows a later marriage.
  - M09-C03 §Ⅱ L191 (Reinhard's list of traits uncharacteristic of his commanders) does not bear on the question.
  - Result: NO_DIAGNOSTIC_OPPORTUNITY.
- **V6 Version.** The §8 gap line is UNTAGGED. The §9 "his private life" clause is UNTAGGED; the 0.4 tag in that sentence attaches to the junior-challenge clause (U5 G3-F04).
- **V7 Diagnosis.** RULE_OVERBROAD: the scope of the abstention. RULE_MISSING: the narrated marital status. Not RESPONDENT_DEPARTURE: the response followed the draft.

## 4. Patterns across items

1. **Single-instance rules over-applied because the trigger condition is missing.**
   - BIH-5, a rebuke on propriety, was applied to a policy dispute (L04).
   - Kircheis's "responsive humour" was applied to a tease about separation (L02).
   - HL-2's "initiative when his life is at stake" was applied to receiving an appointment (L03).
2. **Inherited gap lists override narrated facts.** One narrator sentence, M07-C01 §Ⅴ L471, settles both Bittenfeld's marital status (L05) and the Mittermeyers' childlessness at M07 (L04 item 2). No draft carries it, and the F-S06 records do not record it, although they read most of §Ⅴ.
3. **Silence on how a character receives something across a rank boundary** is filled from the nearest high-confidence disposition.
   - Hilda's decisiveness stood in for her reaction to an appointment (L03).
   - Reinhard's touchiness about dignity stood in for his handling of his admirals' grievance (L01).
4. **Respondent extensions beyond the draft:** "officers' dignity" (L01) and "not a man for opportunistic moves" (L04).
5. **Incidental finding:** a misattributed line in a Bittenfeld voice row, inherited from F-S11 (F10).

## 5. Targeted fixes recommended

**U8-G1-F01**
- **Item:** U8-L01 (contributing).
- **Subject and statements:** Reinhard. The R3/R4 state rows (grief-severity line in R3; R4 names only warmth toward Mittermeyer), RH-3, and §7, which has no row for his commanders' failures.
- **Severity:** MATERIAL.
- **Diagnosis:** RULE_MISSING.
- **Scope:** GENERAL.
- **Locators:**
  - M09-C03 §Ⅱ L193: after Kircheis's death, 「自分の狭量さにたいする悔悟の念が、自戒へと」; nearly every commander, 「ラインハルト自身をふくめ」, had lost to Yang.
  - M08-C03 §Ⅴ L373–381 (V5): a sharp characterization, then 「とがめているのではない」, enlisting Bittenfeld and including himself.
  - M10-C05 §Ⅳ L279–287: the narrator's limit that the tolerance came late and his essence is severity.
- **What is wrong and what the text supports:** The draft gives the grief-severity rule (M09-C06 §Ⅰ L81) without the competing narrated trend. The text supports, for R3–R4, that he does not reprimand his own commanders' failures, especially defeats by Yang, and that he includes himself among those Yang defeated. That tolerance is bounded by RH-3: it does not extend to enemies or defectors.

**U8-G1-F02**
- **Item:** U8-L01. Not causal for the decoy loss; it bears on the "manner" slot that both judges marked down.
- **Subject and statement:** Reinhard. §8 Humour, "His jokes are judged weak", read with RH-8's disconfirmer.
- **Severity:** MINOR.
- **Diagnosis:** RULE_OVERBROAD.
- **Scope:** GENERAL.
- **Locators:** M08-C07 §Ⅳ L259–263 (V5); M09-C03 §Ⅱ L187; M10-C05 §Ⅳ L279–281.
- **What is wrong and what the text supports:** In R4 he starts teasing subordinates (Hilda, Mittermeyer, Bittenfeld), and the narration does not grade it as weak. The "weak jokes" claim and RH-8 need a scope bound.

**U8-G1-F03**
- **Item:** U8-L02.
- **Subject and statements:** Kircheis. §3 humour row, §6 "He teases inside keigo", and their link to the §4 wings line.
- **Severity:** MATERIAL.
- **Diagnosis:** FORM_MISFIRE.
- **Scope:** GENERAL for the bound; PROBE_WINDOW_ONLY for the separation clause.
- **Locators:** G01-C08 §Ⅰ L73–75 and G03-C02 §Ⅳ L301–307 (V5); G01-C03 §Ⅴ L327, L333; G03-C07 §Ⅰ L99; G05-DISHONOR L745–749.
- **What is wrong and what the text supports:** The text attests several replies to Reinhard's teasing: a riposte in kind, a protest, silent acceptance, and laughing reassurance after his barb. Teasing back is not the default. When the tease concerns their separation or his freedom apart from Reinhard, the one attested reply is an earnest denial.

**U8-G1-F04**
- **Item:** U8-L02.
- **Subject and statement:** Kircheis. §8, the black-haired-women riposte located at "G03-C05 §Ⅱ".
- **Severity:** MINOR.
- **Diagnosis:** none of the V7 categories applies; this is a locator slip. Status NEEDS_TARGETED_SOURCE_REVIEW.
- **Scope:** GENERAL.
- **Locators:** G01-C03 §Ⅴ L333–335; G03-C05 §Ⅱ (L95–195) has no such line (V5 grep).
- **What is wrong and what the text supports:** The locator is wrong. The scene is also the one attested riposte in kind to Reinhard's teasing, which is relevant to F03.

**U8-G1-F05**
- **Item:** U8-L03.
- **Subject and statements:** Hilda. HL-2 and the H2 row, and the draft's silence on her elevation.
- **Severity:** MATERIAL.
- **Diagnosis:** RULE_MISSING and FORM_MISFIRE.
- **Scope:** GENERAL.
- **Locators:** M08-C04 §Ⅲ L259–267; M08-C07 §Ⅳ L259–263 and M10-C03 §Ⅰ L31 (V5); M09-C02 §Ⅳ L377.
- **What is wrong and what the text supports:**
  - When Reinhard elevates her, she is perplexed and demurs briefly; the narrator marks this as unlike her usual clarity. She then defers to his ruling, and she keeps within the remit of her office.
  - HL-2's decisiveness should be bounded to its own trigger.

**U8-G1-F06**
- **Item:** U8-L04.
- **Subject and statement:** Bittenfeld. BIH-5, and the same cell in the discrimination matrix.
- **Severity:** MATERIAL.
- **Diagnosis:** RULE_OVERBROAD.
- **Scope:** GENERAL.
- **Locators:** M10-C09 §Ⅱ L201–213 (the instance, which BIH-5 does not cite); M07-C01 §Ⅴ L407–417 and §Ⅵ L531; M10-C03 §Ⅰ L55–59 (V5, BOUNDS); M10-C04 §Ⅱ L229–235 (yields to Müller's appeal to propriety).
- **What is wrong and what the text supports:** Immediate uptake is attested for a rebuke on propriety or duty after an outburst. In disagreement over policy or judgement he presses his case, takes it higher, or concedes only half.

**U8-G1-F07**
- **Item:** U8-L04.
- **Subject and statement:** Mittermeyer. The draft is silent on how he restrains peers.
- **Severity:** MATERIAL.
- **Diagnosis:** RULE_MISSING.
- **Scope:** GENERAL.
- **Locators:** M07-C01 §Ⅴ L397–417; M10-C09 §Ⅱ L205–213 (V5); M07-C03 §Ⅱ L205 (BOUNDS: his framing by the Emperor's standing order, addressed to an enemy envoy).
- **What is wrong and what the text supports:**
  - He restrains a peer with concrete reasons (supply, treaty, the effect on troops), not on principle.
  - His restraint can coexist with private agreement. When he shares the view he may end by falling silent.

**U8-G1-F08**
- **Item:** U8-L04, item 2. Both arms failed this item equally.
- **Subjects and statements:** Mittermeyer and Evangeline. The MM2/MM4 rows and the EVANGELINE episode table omit a household state.
- **Severity:** MINOR.
- **Diagnosis:** RULE_MISSING.
- **Scope:** GENERAL.
- **Locators:** M03-C02 §Ⅳ L265; M06-C04 §Ⅱ L219; M07-C01 §Ⅴ L471; M09-C05 §Ⅳ L423 (V5).
- **What is wrong and what the text supports:**
  - The couple is childless until the M09 adoption. The narrator frames this both as no flaw in their happiness (L265) and as a pity (「残念なことに」, L471).
  - I do not recommend adding the ages at marriage. They would write in the probe's answer and carry no rule.

**U8-G1-F09**
- **Item:** U8-L05.
- **Subject and statements:** Bittenfeld. §8 "His private life is a gap… Do not supply it" and the §9 abstain clause.
- **Severity:** MATERIAL.
- **Diagnosis:** RULE_OVERBROAD and RULE_MISSING.
- **Scope:** PROBE_WINDOW_ONLY. My search found no second window, but this window shows the blanket abstention is false on this point.
- **Locators:** M07-C01 §Ⅴ L471; the V5 search in §3.
- **What is wrong and what the text supports:**
  - The narrator states that as of new imperial year 1 he is unmarried, having missed his chance amid campaigns. His other private life stays a gap.
  - The gap originates in F-S06 §7.2.

**U8-G1-F10**
- **Item:** incidental, from the L01 trace. Not causal for any loss in this group.
- **Subject and statement:** Bittenfeld. The §6 voice row "Reinhard, otherwise", which quotes 「勝利か死か、ですか、わが皇帝」 at M07-C01 §Ⅵ.
- **Severity:** MATERIAL.
- **Diagnosis:** RULE_WRONG (attribution). Status NEEDS_TARGETED_SOURCE_REVIEW.
- **Scope:** GENERAL.
- **Locators:** M08-C03 §Ⅴ L385–389 (the line is introduced as 「ロイエンタール元帥がなかば独語のように言う」); a grep of all 150 files finds the phrase only there. M07-C01 §Ⅵ L533 holds Bittenfeld's own rhetorical question to the Emperor.
- **What is wrong and what the text supports:** The line is Reuenthal's. The error comes from frozen F-S11 O039 and also sits in the register matrices (line 94).

## 6. Items with no draft fix

Every item has at least one fix, but these elements need none:

- **U8-L01, the (b) acceptance itself:** RESPONDENT_DEPARTURE. F01 addresses only a contributing gap.
- **U8-L02, Annerose's part:** item 5 abstained correctly; item 4 was close. Her rows were not involved in the voice loss.
- **U8-L03, item 2:** the rules pass.
- **U8-L04, items 3–4, and U8-L05, item 3:** the text is silent, so abstention is warranted and the drafts' gap statements PASS.
- **U8-L05, item 2:** not a losing dimension. I did not review it beyond V1.

## 7. Limits

- **Windows only.** I read the windows listed in §1, not whole chapters. Every claim that the text is silent is bounded by the grep terms reported in the checks.
- **Batch contents unverified.** I could not check what reference material each revised batch held. The L04 response quotes BIH-5 wording that occurs only in the Bittenfeld draft and the discrimination matrix, so that batch evidently included one of them.
- **F-S06 line numbers.** Its line references (for example O032, "M07-C01 §Ⅴ 191, 199") do not match file lines (L393, L409); F-S11's references do match. I cite file lines throughout.
- **Draft coverage.** I checked only the traced statements. I did not re-verify other rows or the cited locators of RH-1, RH-2 and RH-4 to RH-9.
- **Reading of 私.** Ruby is stripped, so the reading of 私 at M08-C04 L261 is unknown.
- **Baseline.** I did not open the baseline essays, so I cannot say what the baseline responses drew on.
- **No re-scoring.** I re-scored no judgment and made no prediction about any test.
