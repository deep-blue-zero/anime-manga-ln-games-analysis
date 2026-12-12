---
title: "LOGH MACRP-01 erratum check under owner decision D4"
artifact_id: "LOGH-MACRP-01-ERRATUM-CHECK-D4"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "independent erratum checker (separate context); record written by the checker"
working_plane_sha256: "df90230b3701a02e797b168ea2ca8be1ecab629304a65549971f3c292cf1cc06"
sanitization: "Committed unaltered except that this front matter was prepended. The principal's grep and section checks of every anchor are in reviews/errata_check/."
---

# SPEC1_CHECK: independent erratum check, run LOGH-MACRP-01

Checker: independent erratum checker. Inputs: `<scratchpad>/logh_text/` (UTF-8 chapter files), `<scratchpad>/macrp_packets/baseline/` (documents 00–15), and `<scratchpad>/macrp_work/spec1_check/ROWS.md`. No other source was used.

Conventions:
- Line numbers are 1-based physical lines of the chapter file, the same as `grep -n` gives.
- § is the nearest preceding section-marker line (Ⅰ, Ⅱ …).
- "Count in baseline locator" is the number of occurrences of the anchor in the chapter the baseline cites. Every anchor below occurs exactly once in the whole corpus.
- Baseline line numbers refer to the numbered baseline document (for example "03 l.103" is line 103 of document 03).
- Anchors are also listed in `SPEC1_ANCHORS.jsonl`: 94 objects, each checked to be an exact substring of its line and at most 25 characters.

## Summary table

| ID | Verdict | One-line reason |
|---|---|---|
| LE-11 | CONFIRMED | The passage is Yang's reflection at M01-C01 §Ⅴ l.479, and both anchors count 0 in M01-C02. Doc 03 makes the same misattribution at l.56, 57, 82 and 95. |
| LE-12 | CONFIRMED | The passage is at G04-C01 §Ⅰ l.53, and the anchors count 0 in G04-C02. G04-C02 has only a related, different 虚名 passage (l.27). |
| LE-14 | CONFIRMED | Both passages are at G04-C05 §Ⅱ l.207 and l.209, with 0 hits in G04-C06. 螺旋 recurs for Yang at M09-C04 l.227. Doc 03 l.670 repeats the wrong locator. |
| LE-15 | CONFIRMED | Yang's thought is narrated at M03-C08 §Ⅰ l.57–71 (「と、ヤンは思う」 at l.69), not spoken. Anchors count 0 in M03-C09. |
| LE-16 | CONFIRMED | Yang's thought under house arrest is at M03-C05 §Ⅱ l.225. Anchors count 0 in M03-C06. |
| LE-18 | CONFIRMED | The memoir fragment published by Julian is at M10-C06 §Ⅰ l.31–35. Anchors count 0 in M10-C07. |
| LE-19 | CONFIRMED | フレデリカ and グリーンヒル count 0 in M02-C06. The conflict is at M02-C03 §Ⅴ l.505 and M02-C07 §Ⅴ l.527 and l.605. Doc 14 l.284 repeats the error. |
| LE-23 | CONFIRMED | The historians' phrase is at M09-C01 §Ⅰ l.45 and l.55, with 0 hits in M09-C03. Doc 06 l.84 repeats the error. |
| LE-24 | CONFIRMED | The "polished mirror" verdict is at M08-C02 §Ⅱ l.187, with 0 hits in M08-C04. |
| LE-25 | CONFIRMED | Julian's represented thought is at M09-C03 §Ⅳ l.315. Anchors count 0 in M09-C05, which has no 憎 at all. |
| LE-26 | CONFIRMED | The arrest and the execution are at G01-C04 §Ⅱ l.111–163, and the rescue is in §Ⅳ. G01-C06 only refers back to them (l.159). |
| LE-29 | CONFIRMED_WITH_CORRECTION | M03-C02 §Ⅳ is the first explicit passage. The row omits M05-C02 §Ⅲ l.183, which already gives the mother's act, her suicide and the father's ruin. M09-C05 §Ⅳ adds the father's own words, not the father. |
| LE-35 | CONFIRMED | Oberstein's claim is at M09-C02 §Ⅱ l.147–159. The anchors count 0 in each of M09-C03, C04 and C05. |
| LE-36 | CONFIRMED | Lang appears at M08-C08 §Ⅰ, M09-C09 §Ⅲ and M10-C06 §Ⅳ. ラング counts 0 in M08-C09 and M10-C07, and M09-C10 does not exist. |
| LE-41 | CONFIRMED | Fork appears at M08-C02 §Ⅵ and M08-C05 §Ⅲ and §Ⅴ. フォーク counts 0 in M08-C04. Doc 07 l.335 repeats the error. |
| LE-42 | CONFIRMED_WITH_CORRECTION | The locator is right: the G02-C02 diary at l.403–411, said in unison (異口同音) by Schönkopf and Poplin, and Poplin's reprise at M07-C05 §Ⅰ l.7–11. The row's "04 §4" should be 04 §IX.4 (l.584–586). |
| LE-46 | CONFIRMED_WITH_CORRECTION | The meeting is at M04-C01 §Ⅲ l.357–495 and is reported at M04-C02 §Ⅰ. Doc 07 §V.1 l.230 also mislocates it. The §X.1 flute image is at M04-C01 §Ⅰ l.183, before the meeting, not in it. |
| AE-01 | CONFIRMED | The surname idea is Mittermeyer's represented thought (M09-C09 §Ⅳ l.295–297), and Evangeline supplies the name Felix (l.283–287). The error is at 04 l.55 and l.655; 04 l.481 is correct. |
| AE-04 | CONFIRMED | Yang names Cazellnu among those who knew nothing (M06-C07 §Ⅲ l.409), and Cazellnu joins later by stripping his insignia (M06-C08 §Ⅳ l.325). Doc 09 l.799 lists him as an organizer. |
| AE-08 | CONFIRMED_WITH_CORRECTION | 悪い is confirmed as represented thought before the shot (M08-C05 §Ⅵ l.555). His final apology (l.591) is marked at l.593 as possibly unvoiced, so "last words" should read "last utterance, possibly not voiced". |
| AE-11 | CONFIRMED_WITH_CORRECTION | The default of neutrality and Hilda's persuasion are confirmed, but they are in M02-C02 §Ⅲ (l.179–291), not §Ⅳ. |
| AE-12 | CONFIRMED_WITH_CORRECTION | The office-keeping motive has no support for Lebello. Yielding to pressure is in the text, as critics' judgment (M06-C07 §Ⅱ l.143). Doc 09 l.795 states the motive collectively. Rockwell's self-interest is blame-avoidance. |
| AE-13 | CONFIRMED_WITH_CORRECTION | The day off and the regret (M03-C09 §Ⅱ l.155–173) and the counterfactual (M05-C03 §Ⅳ l.311) are present. The counterfactual is "scholar or artist", and the regret is toward the mother. Contrary cues remain, so UNRESOLVED stands. |
| AE-14 | CONFIRMED_WITH_CORRECTION | Guards behind a one-way mirror fire the shots (M04-C09 §Ⅱ l.169–185). The literal "kills" is at 07 §III.4 l.164; §IV.4 l.218 says "responsibility". The text itself calls him 息子殺しの父親 (M05-C03 l.291), so the erratum is a precision gloss, not a reversal. |
| AE-15 | CONFIRMED_WITH_CORRECTION | Recruitment is never shown, the motive is at M03-C09 §Ⅳ, and the bound holds (M05-C10 §Ⅳ l.415–419). The pendant refusal triggers only the final outburst: the attack is already under way (M06-C01 §Ⅲ l.237), and Cult involvement is shown (§Ⅳ l.399, §Ⅴ l.453). |
| AE-16 | CONFIRMED_WITH_CORRECTION | Confirmed: 予 first appears at M06-C01 §Ⅱ l.123, public speech used 私 before that, and おれ persists in private. My pattern gives 221 hits, not 220. Doc 02 §XIX l.685 already says "not a simple replacement"; the flat claim is at 15 l.198. |
| AE-17 | CONFIRMED | In quote lines near Hilda, 閣下 falls from 8 to 1, 陛下 rises from 0 to 43, and humble forms rise from 6.9% to 12.1% (16.3% in M09–M10). Asked to drop 陛下, she answers 「はい、ラインハルト……さま」. |
| AE-18 | CONFIRMED_WITH_CORRECTION | と思う and かな are near average (Yang 2.35% and 2.28%; corpus 1.89% and 1.99%). あまり with a negative (about 3×) and fillers (1.4×) support the row. どうだろう is too rare (5 lines) to rate, and the ellipsis proxy gives no support for self-interruption. |
| AE-19 | CONFIRMED | Schönkopf, not Yang, discounts the assassination plan (M08-C05 §Ⅰ l.67). The text's own reasons (§Ⅳ l.357–373, §Ⅱ l.205–207) are not court-like separation; avoiding barriers is a trait the text gives Reinhard. |

Totals: 18 CONFIRMED and 11 CONFIRMED_WITH_CORRECTION. No row is NOT_CONFIRMED or CANNOT_DETERMINE.

---

## Locator errata (LE)

### LE-11: CONFIRMED

- **Baseline.** 03 §III.3 l.103 quotes the full sentence beginning `人は人であるということじたいで…` and cites `M01-C02` at l.105 as "Yang's interior reflection".
- **Verified locator.** M01-C01 §Ⅴ (§Ⅴ starts at l.437). At l.479 Yang reflects on what his late father said about money. This follows l.477, where he is told he must repay his tuition if he leaves. It is narrated reflection, not dialogue.
- **Absent from the baseline locator.** Both anchors count 0 in M01-C02.
- **Anchors:**

| File:line | Anchor | Count in M01-C02 |
|---|---|---|
| M01-C01.txt:479 | `人は人であるということじたいで自由にはなれない` | 0 |
| M01-C01.txt:479 | `金銭にかんして亡父が言っていたこと` | 0 |

- **Additional sites with the same misattribution in doc 03:**
  - l.56: the §II table row "Merchant's son…" cites `M01-C02`.
  - l.82: the dictator lesson quote cites `M01-C02`. The source is M01-C01 §Ⅳ l.405.
  - l.95: Tai-long's money lesson cites `M01-C02`. The source is M01-C01 §Ⅳ l.419.
  - l.57: the El Facil row cites `M01-C02`. エル・ファシル occurs 8 times in M01-C01 and 0 times in M01-C02.
- These additional sites are outside the row and are reported for the ledger's information.

### LE-12: CONFIRMED

- **Baseline.** 03 §IV.2 l.131 says "`G04-C02` explicitly separates the actual Yang from the 'El Facil hero'".
- **Verified locator.** G04-C01 §Ⅰ (l.5–84). At l.53 Yang wonders how many would love the real person if the "hero" title were removed.
- **Absent from the baseline locator.** Both anchors count 0 in G04-C02. G04-C02 §Ⅰ l.27 has a related but different passage about the weight of an empty fame (虚名の重さ): his discomfort when elders call him a hero. It is not the passage the baseline paraphrases.
- **Anchors:**

| File:line | Anchor | Count in G04-C02 |
|---|---|---|
| G04-C01.txt:53 | `ヤン・ウェンリーという実体を愛してくれる人` | 0 |
| G04-C01.txt:53 | `という虚名に憧れる若い女性` | 0 |

### LE-14: CONFIRMED

- **Baseline.** 03 §V.3 l.181 quotes `もっとも単純で素朴な疑問を忘れると…` and cites `G04-C06`. 03 §V.4 l.187 cites `G04-C06` for the spiral-shaped thought.
- **Verified locator.** G04-C05 §Ⅱ (l.115–210):
  - l.207 has the "simplest, most naive question" passage.
  - l.209 has the narrator's spiral image for Yang's thinking.
- **Absent from the baseline locator.** Both anchors count 0 in G04-C06.
- **"Key term elsewhere."** 螺旋 occurs on about 20 lines across the corpus. It is applied to Yang's thought again at M09-C04 §Ⅲ l.227 (二律背反の螺旋模様). The row's note is accurate.
- **Anchors:**

| File:line | Anchor | Count in G04-C06 |
|---|---|---|
| G04-C05.txt:207 | `もっとも単純で素朴な疑問を忘れると` | 0 |
| G04-C05.txt:209 | `螺旋状をなして回転し、結論へと直行しない` | 0 |

- **Additional site.** 03 §XVI.3 l.670 says "`G04-C06` had already asked why people without hatred must fight". That question is the G04-C05 l.207 passage, so the locator is wrong there too. Doc 15 P27 cites G04-C06 l.275 (永遠はありえない), which is correct and is a different passage.

### LE-15: CONFIRMED

- **Baseline.** 03 §VII.3 l.266 says "`M03-C09` contains Yang's clearest comparative argument… weigh the cost of limiting a rare great person against the benefit of [preventing ordinary rulers] from receiving excessive power".
- **Verified locator.** M03-C08 §Ⅰ (l.5–72), l.57–71. The comparison at l.71 is narration of Yang's thought: l.69 carries 「と、ヤンは思う」, and there is no quoted speech in the window. The row's "represented thought, not dialogue" is correct.
- **Absent from the baseline locator.** Both anchors count 0 in M03-C09.
- **Anchors:**

| File:line | Anchor | Count in M03-C09 |
|---|---|---|
| M03-C08.txt:71 | `英雄や偉人の権力を制限する不利益より` | 0 |
| M03-C08.txt:71 | `凡庸な人間に強大すぎる権力をもたせない` | 0 |

### LE-16: CONFIRMED

- **Baseline.** 03 §X.1 l.447 quotes `慈悲深い皇帝の専制政治より、…` and cites `M03-C06`.
- **Verified locator.** M03-C05 §Ⅱ (l.105–248), l.225. This is Yang's thought while confined during the inquiry; l.219 has 「軟禁だな、これは」.
- **Absent from the baseline locator.** Both anchors count 0 in M03-C06.
- **Anchors:**

| File:line | Anchor | Count in M03-C06 |
|---|---|---|
| M03-C05.txt:225 | `慈悲深い皇帝の専制政治より` | 0 |
| M03-C05.txt:225 | `腐臭をはなつ中世的な権力者の鳥かご` | 0 |

- **Note.** Doc 15 P06 (around l.296) already gives M03-C05 for this passage, so the baseline is internally inconsistent.

### LE-18: CONFIRMED

- **Baseline.** 03 §VII.8 l.302 says "A posthumously preserved fragment in `M10-C07`…".
- **Verified locator.** M10-C06 §Ⅰ (l.7–72), l.31–35. Julian publishes a fragment of Yang's unfinished writing: Reinhard as the savior legend made real, and savior-expectation as the idea opposite to democratic republicanism.
- **Absent from the baseline locator.** Both anchors count 0 in M10-C07.
- **Anchors:**

| File:line | Anchor | Count in M10-C07 |
|---|---|---|
| M10-C06.txt:33 | `実体化した救世主伝説` | 0 |
| M10-C06.txt:33 | `民主共和主義の対極に立つ思想は、救世主待望思想` | 0 |

- **Observation outside the row.** The fragment does not name Tai-long. The baseline's link from this fragment to "Yang's childhood lesson" is the baseline's own inference.

### LE-19: CONFIRMED

- **Baseline.** 04 §VI.2 l.337 says Frederica's conflict between republican principle and filial attachment arises "(`M02-C06`)".
- **Absent from the baseline locator.** フレデリカ and グリーンヒル each count 0 in M02-C06, so Frederica does not appear there.
- **Verified locators:**
  - M02-C03: in §Ⅲ (l.383–387) she sees her father on the screen. In §Ⅴ (starts l.479), l.505 has the narrator's statement that she is on the opposite side from her own father.
  - M02-C07 §Ⅴ (starts l.461): l.527, and l.605, where after learning of her father's death she speaks to Yang.
- **Anchors:**

| File:line | Anchor | Count in M02-C06 |
|---|---|---|
| M02-C03.txt:505 | `じつの父親と敵味方なのである` | 0 |
| M02-C07.txt:605 | `父親の死を知ったあと、彼女はヤンに言ったのだ` | 0 |

- **Additional site.** 14 l.284 (volume ledger row "`M02-C06` | Frederica faces Greenhill conflict") has the same error.

### LE-23: CONFIRMED

- **Baseline.** 06 §III.6 l.172 says "Later historians' mockery of an 'orphan and widow coalition' (`M09-C03`)".
- **Verified locator.** M09-C01 §Ⅰ (l.5–96):
  - l.45 has the historians' coalition phrase.
  - l.55 says the crown of thorns was pressed on the widow and the orphan.
- **Absent from the baseline locator.** Both anchors count 0 in M09-C03.
- **Anchors:**

| File:line | Anchor | Count in M09-C03 |
|---|---|---|
| M09-C01.txt:45 | `孤児と未亡人による連合政権` | 0 |
| M09-C01.txt:55 | `茨の王冠を未亡人と孤児におしつけた` | 0 |

- **Additional site.** 06 §I l.84 ("a government of a widow and an orphan (`M09-C03`)") has the same error.

### LE-24: CONFIRMED

- **Baseline.** 06 §IV.5 l.229 says critics describe Julian "as a polished mirror of Yang and only a technician (`M08-C04`)".
- **Verified locator.** M08-C02 §Ⅱ (l.109–192), l.187. This is a historian's verdict quoted by the narrator.
- **Absent from the baseline locator.** Both anchors count 0 in M08-C04.
- **Anchors:**

| File:line | Anchor | Count in M08-C04 |
|---|---|---|
| M08-C02.txt:187 | `ヤン・ウェンリーのきわめて映りのよい磨かれた鏡` | 0 |
| M08-C02.txt:187 | `両方面における技術者であったにすぎない` | 0 |

### LE-25: CONFIRMED

- **Baseline.** 06 §IV.5 l.233 says "In `M09-C05`, the narration notes his love for Yang's small world and his hatred toward those who broke it."
- **Verified locator.** M09-C03 §Ⅳ (l.277–354), l.309–317. Julian recalls words of Yang's, and at l.315 his represented thought states the love and the hatred.
- **Absent from the baseline locator.** Both anchors count 0 in M09-C05, and M09-C05 contains no 憎 at all.
- **Anchors:**

| File:line | Anchor | Count in M09-C05 |
|---|---|---|
| M09-C03.txt:315 | `彼らのつくる小宇宙とを、どれほど愛し` | 0 |
| M09-C03.txt:315 | `砕いた者たちを、ユリアンは憎まずにいられない` | 0 |

### LE-26: CONFIRMED

- **Baseline.** 05 §VIII.1 l.413 says "`G01-C06` shows the event that brings Mittermeyer decisively into Reinhard's orbit… is imprisoned".
- **Verified locator.** G01-C04:
  - §Ⅱ (l.59–246): the arrest on the charge of shooting a subordinate and confinement in a transport ship's brig (l.111). The execution of the offender, a kinsman of Braunschweig, is told at l.117–163.
  - §Ⅱ end and §Ⅲ (l.247–324): Reuenthal's appeal to Reinhard.
  - §Ⅳ (l.325– ): the rescue from the cell, with Reinhard confronting Flegel at l.427–477.
  - G01-C05 §Ⅰ l.9–45 has the aftermath.
- **G01-C06.** It has only a back-reference (§Ⅱ l.159). Both arrest anchors count 0 there.
- **Anchors:**

| File:line | Anchor | Count in G01-C06 |
|---|---|---|
| G01-C04.txt:111 | `部下射殺の罪を問われて` | 0 |
| G01-C04.txt:111 | `輸送艦の一隻内にもうけられた営倉に放りこまれた` | 0 |
| G01-C06.txt:159 | `ミッターマイヤーを救ったときもそうだったが` | (back-reference; no absence expected) |

### LE-29: CONFIRMED_WITH_CORRECTION

- **Baseline.** 05 §VII.1 l.353 says "`M09` makes explicit what earlier volumes imply: Reuenthal's heterochromia, his mother's rejection, and the violence of his family history…".
- **Check.** The wound is explicit long before M09.
  - **M03-C02 §Ⅳ (l.199–340), l.309–320.** Reuenthal tells Mittermeyer that his mother almost gouged out his eye (l.313). The father already figures in his account of the marriage at l.305–307. This is the first explicit passage; the row is right.
  - **M05-C02 §Ⅲ (l.179– ), l.183.** The narration restates the mother's attempt and adds her suicide and the father's ruin through drink. The row omits this passage.
  - **M06-C04 §Ⅲ (l.391– ), l.409.** It is restated again. The row is right.
  - **M09-C05 §Ⅳ (l.337– ).** l.407 has the father's own words to the child. l.439 has the mother's background in decadent aristocratic society.
- **Other mentions.** M03-C09 §Ⅳ l.403 is a back-reference. G01-C05 §Ⅲ l.269 says only that his mother was a high noble's daughter.
- **Correction.** Change "M09-C05 §Ⅳ adds the father" to: "M09-C05 §Ⅳ adds the father's own words; the father's ruin is already stated at M05-C02 §Ⅲ l.183, which should be added to the verified locators."
- **Baseline locator.** "M09" is a volume, and the M09 passage does exist. The baseline is wrong to call M09 the point where the wound becomes explicit, but there is no single chapter to test for absence. In the JSONL, expect_absent_in is null for this row.
- **Anchors:**

| File:line | Anchor |
|---|---|
| M03-C02.txt:313 | `実の母親の手で右目をえぐりだされるところだった` |
| M05-C02.txt:183 | `母親によって片目をえぐりだされようとした` |
| M06-C04.txt:409 | `片目をナイフで突き刺そうとしたとき` |
| M09-C05.txt:407 | `お前は私たち夫婦を不幸にするために生まれてきた` |
| M09-C05.txt:439 | `彼の母親が、貴族社会のなまあたたかい湿地帯で` |

### LE-35: CONFIRMED

- **Baseline.** 10 §VI.3 l.314 says Oberstein "claims the atrocity shortened the war by at least three months and prevented perhaps ten million additional deaths (`M09-C03–05`, later Westerland accusation)".
- **Verified locator.** M09-C02 §Ⅱ (l.81–198), l.147–159. A Westerland survivor accuses Oberstein, and Oberstein answers:
  - l.147: he says he advised the Emperor to tolerate the attack.
  - l.155: the civil war ended at least three months earlier.
  - l.159: the additional dead would have numbered no fewer than ten million.
- **Absent from the baseline locators.** Each anchor counts 0 in M09-C03, M09-C04 and M09-C05. The marker 一〇〇〇万 also counts 0 in all three.
- **Anchors:**

| File:line | Anchor | M09-C03 | M09-C04 | M09-C05 |
|---|---|---|---|---|
| M09-C02.txt:159 | `あらたにくわわった死者の数は、一〇〇〇万をくだる` | 0 | 0 | 0 |
| M09-C02.txt:155 | `内乱の終結は、すくなくとも三カ月早まった` | 0 | 0 | 0 |
| M09-C02.txt:147 | `黙認するよう、皇帝に進言したのは私だ` | 0 | 0 | 0 |

### LE-36: CONFIRMED

- **Baseline.** 05 §XI.4 l.568 gives the Lang portrait with locators `M08-C09`, `M09-C10` and `M10-C07`.
- **Verified locators:**
  - **M08-C08 §Ⅰ.** l.63: surveillance and repression limited to three groups. l.73: he donated the whole sum to Fezzan's welfare office. l.107 gives Rubinsky's view of him.
  - **M09-C09 §Ⅲ (l.141–198), l.163–167.** Lang's wife petitions Kessler, saying she asks not because he is a good husband and gentle father.
  - **M10-C06 §Ⅳ (l.247–290), l.269–271.** Lang's execution.
- **Absent from the baseline locators.** ラング counts 0 in M08-C09 and 0 in M10-C07. M09-C10 does not exist: M09 has only C01–C09, so the row's statement is correct.
- **Anchors:**

| File:line | Anchor | Count in baseline locator |
|---|---|---|
| M08-C08.txt:63 | `監視と弾圧の対象を三者だけにかぎって` | M08-C09: 0 |
| M08-C08.txt:73 | `全額、フェザーンの福祉局に寄付してしまった` | M08-C09: 0 |
| M09-C09.txt:165 | `よき夫でやさしい父親だからではありません` | M09-C10: file does not exist |
| M10-C06.txt:269 | `ハイドリッヒ・ラングの死刑が執行された` | M10-C07: 0 |

### LE-41: CONFIRMED

- **Baseline.** 06 §X.4 l.463 says "the Earth Cult can manipulate him [Fork] by confirming what he wants to believe… (`M08-C04`)".
- **Verified locators:**
  - **M08-C02 §Ⅵ (l.449– ), l.465–483.** Cult agents flatter Fork as democracy's true savior (l.473).
  - **M08-C05 §Ⅲ (l.295–354), l.303–353.** Fork is a straw man made to be burned (l.339).
  - **M08-C05 §Ⅴ (l.409–516), l.437–457.** His escape from the asylum and his obsessive hatred (l.437).
  - Also M08-C05 §Ⅱ l.287, where Julian suspects someone freed Fork.
- **Absent from the baseline locator.** フォーク counts 0 in M08-C04.
- **Anchors:**

| File:line | Anchor | Count in M08-C04 |
|---|---|---|
| M08-C02.txt:473 | `フォーク准将、きみこそは民主共和政治の真の救い手` | 0 |
| M08-C05.txt:339 | `最初から燃やされるためにつくられた藁人形` | 0 |
| M08-C05.txt:437 | `精神病院を脱走し、狂気の域にはいった偏執的憎悪` | 0 |

- **Additional site.** 07 §VII.4 l.335 cites `M08-C04` for the same manipulation of Fork (spelled "Falk" there) and has the same error.

### LE-42: CONFIRMED_WITH_CORRECTION

- **Baseline.** 04 §IX.4 l.584 says "The New Year party in `G02-C03`…". l.586 says "Some observers object… War can happen again; New Year comes once."
- **Verified locator.** G02-C02 is in diary form. The window is the entry dated ◆七九六年一二月二九日 (l.401), l.403–411:
  - l.405: someone objects to partying at the front line.
  - l.407: Yang gives a strategic reason and accepts the party if he need not give a speech.
  - l.409: the rationale (war any time; the party once a year).
  - l.411: the narrator says it was said 異口同音 by Schönkopf and Poplin. The row's "spoken by Schönkopf and Poplin together" is correct.
- **G02-C03.** G02-C03 l.9–17 shows the party itself, but the rationale anchors count 0 there.
- **Reprise.** M07-C05 §Ⅰ: l.7 introduces Poplin (ポプランいわく), l.9 has his line, and at l.11 Schönkopf unusually agrees.
- **Correction.** The row's document locator "04 §4" should be "04 §IX.4" (heading at l.582; claim at l.584–586).
- **Anchors:**

| File:line | Anchor | Count in G02-C03 |
|---|---|---|
| G02-C02.txt:409 | `新年パーティーは年に一度きりだ` | 0 |
| G02-C02.txt:411 | `シェーンコップ准将とポプラン少佐だった` | 0 |
| M07-C05.txt:9 | `新年の乾杯はいましかできないからな` | (reprise; no absence expected) |

### LE-46: CONFIRMED_WITH_CORRECTION

- **Baseline.**
  - 07 §II.1 l.70: "In `M04-C02`, Reinhard destabilizes Nicholas Boltik by suggesting that Empire and Alliance could instead cooperate…"
  - 07 §II.5 l.102: "Reinhard's encounter with Boltik in `M04-C02`…"
  - 07 §X.1 l.452: the masks, scripts and "flute behind a curtain" language.
- **Verified locator.** M04-C01 §Ⅲ (l.353– ). The meeting runs l.357–495.
  - Boltik's performance: l.359, l.387 and l.399.
  - The demand for free passage through the Fezzan corridor: l.473.
  - The threat that Empire and Alliance might join to destroy Fezzan: l.493–495.
- **M04-C02 §Ⅰ.** It reports the meeting after the fact (l.7, where Boltik arrives at the Chancellor's office in good spirits, and l.29).
- **Absent from the baseline locator.** Both anchors in the table count 0 in M04-C02.
- **Corrections:**
  1. The row's document sections are incomplete. 07 §V.1 l.230 ("His first major encounter with Reinhard in `M04-C02`…") makes the same error, and 07 §V.2 (l.234– ) describes the passage bargain without a locator.
  2. The "flute behind a curtain" image in 07 §X.1 l.452 is Reinhard's remark about Rubinsky at M04-C01 §Ⅰ l.183, before the meeting, not within it. The related "script" and "dance" wording belongs to Oberstein at M04-C02 §Ⅳ l.147.
- **Anchors:**

| File:line | Anchor | Count in M04-C02 |
|---|---|---|
| M04-C01.txt:473 | `フェザーン回廊の自由航行権だ` | 0 |
| M04-C01.txt:495 | `帝国と同盟が手をたずさえてフェザーンを掃滅する` | 0 |
| M04-C02.txt:7 | `上機嫌で宰相府に出頭したボルテック弁務官` | (report of the meeting; no absence expected) |

---

## Attribution and characterization errata (AE)

### AE-01: CONFIRMED

- **Baseline.**
  - 04 §I l.55: "Evangeline accepts Felix and even gives him a name while leaving open the possibility that he may later reclaim his biological father's surname."
  - 04 §X.2 l.655: "Felix may later decide what surname and identity to claim." This makes no attribution, but follows l.55 by implication.
  - 04 §VII.5 l.481 is correct: "Mittermeyer also imagines… allowing him… to take Reuenthal's surname."
- **Source.** M09-C09 §Ⅳ (l.199–298).
  - l.283–287: Evangeline asks to choose the child's name and proposes Felix, in speech.
  - l.293: Mittermeyer approves.
  - l.295: the thought that the boy might later take his real father's surname. This is Mittermeyer's represented thought, closed at l.297 by the narrator: そこまで思案をめぐらせて、ミッターマイヤーは….
  - Speaker and mode as the row states.
- **Anchors:**

| File:line | Anchor |
|---|---|
| M09-C09.txt:283 | `わたしに決めさせてちょうだい。この子の名前を` |
| M09-C09.txt:295 | `実父の姓を名のらせてもよい` |
| M09-C09.txt:297 | `そこまで思案をめぐらせて、ミッターマイヤーは` |

### AE-04: CONFIRMED

- **Baseline.** 09 §VII.11 l.799: "Frederica, Schönkopf, Attenborough, Cazellnu, and former Yang personnel organize an extraction…" The locators on the line are `M06-C05` and `M06-C07`.
- **Source:**
  - **M06-C07 §Ⅲ, l.409.** In speech to Lebello, Yang says that Cazellnu, Fischer, Murai and Patrichev had no part in it at all.
  - **M06-C08 §Ⅳ (l.313– ), l.325.** The narrator relates that Cazellnu, cut off from information, learned the facts afterwards, tore off his rank insignia, left it on the desk and joined. Rockwell's attempt to keep him is answered with 「ふん！」.
- **Verdict basis.** Cazellnu is not an organizer of the extraction; he joins after it. The row is right.
- **Anchors:**

| File:line | Anchor |
|---|---|
| M06-C07.txt:409 | `彼らのまったくあずかり知らぬところ` |
| M06-C08.txt:325 | `階級章をはぎとってデスクにおくと` |

### AE-08: CONFIRMED_WITH_CORRECTION

- **Baseline.** 04 §VI.2 l.345: "Yang's last thoughts make the relational stakes explicit. He thinks death would be unfair to Frederica…"
- **Source.** M08-C05 §Ⅵ (l.517– ).
  - **l.555.** Represented thought, while he walks away from the assassins and before he is shot (l.573): to die would be wrong toward his wife Frederica (悪い). "Unfair" mistranslates 悪い, and this is not his last thought. The row is right on both points.
  - **l.581–587.** Further thoughts after he is wounded.
  - **l.591.** 「ごめん、フレデリカ。ごめん、ユリアン」.
  - **l.593.** The narrator adds that no one but Yang heard it, or perhaps he only thought he said it (否、自分でそう思っただけかもしれなかった).
- **Correction.** "His last words are an apology" should read: "his final utterance is an apology, which the narrator marks as possibly not voiced (M08-C05 §Ⅵ l.591–593)."
- **Anchors:**

| File:line | Anchor |
|---|---|
| M08-C05.txt:555 | `死ねば、妻のフレデリカに悪いと思う` |
| M08-C05.txt:591 | `ごめん、フレデリカ。ごめん、ユリアン` |
| M08-C05.txt:593 | `否、自分でそう思っただけかもしれなかった` |

### AE-11: CONFIRMED_WITH_CORRECTION

- **Baseline.** 05 §XI.1 l.545: "His support for Hilda and willingness to align with Reinhard provide social legitimacy…" It presents his alignment as his own disposition.
- **Source.** The exchange is in M02-C02 §Ⅲ (l.175–302):
  - l.179: Count Mariendorf would prefer neutrality.
  - l.215: he says he wants neutrality, and Braunschweig if forced to choose.
  - l.223–261: Hilda argues, and he cannot refute her (l.261).
  - l.291: he leaves it to her (「お前にまかせよう」).
  - §Ⅳ (l.303–418) contains only Hilda's visit to Reinhard, where she repeats what she told her father (l.337, l.347).
- **Correction.** The row's locator "M02-C02 §Ⅳ" should be "M02-C02 §Ⅲ (l.179–291)". The §Ⅳ anchor at l.347 confirms only that Hilda reports the decision.
- **Anchors:**

| File:line | Anchor |
|---|---|
| M02-C02.txt:215 | `私は中立をのぞんでいる` |
| M02-C02.txt:261 | `彼は娘に反論できなかったのである` |
| M02-C02.txt:291 | `お前にまかせよう` |
| M02-C02.txt:347 | `父に説明したことを若い元帥にむかってくりかえした` |

### AE-12: CONFIRMED_WITH_CORRECTION

- **Baseline.** 09 §VII.11 l.795: "Rebero and the Alliance government seek to satisfy Imperial pressure while preserving their own offices." This is a collective statement, not one about Lebello alone.
- **Source on Lebello:**
  - **M06-C02 §Ⅲ, l.207–219.** He took office knowing it meant hardship and works to preserve the Alliance's independence. At §Ⅰ l.69 he returned a quarter of his salary.
  - **M06-C05 §Ⅲ (l.221– ), l.239.** The narrator: he framed the matter as a binary choice and took the High Commissioner's will for the Emperor's. This is the row's "narrowness and a misreading of where authority lay".
  - **M06-C05 §Ⅴ (l.463– ), l.493.** His concern is the state's survival and security.
  - **M06-C08 §Ⅳ, l.487.** He is set apart from the privileged group (一線を画する人物), acting from a sense of duty and trust in the state.
- **Source on the others:**
  - **Oliveira.** M06-C07 §Ⅰ l.77–79: the justification and legalization of privilege (特権の正当化合法化). The narration attributes self-interest explicitly.
  - **Rockwell.** M06-C07 §Ⅰ l.63–67 (avoiding responsibility) and M06-C05 §Ⅴ l.555 (「私は知らん。政府に尋け」). This is self-protection and blame-avoidance rather than office-keeping.
- **Correction.** The office-preservation motive is unsupported for Lebello, so the row's core holds. The yielding-to-pressure half of the baseline is in the text: M06-C07 §Ⅱ l.143, where critics say the government yielded to pressure and anticipated its demands. The narrator qualifies that judgment at l.145.
- **Suggested wording for the row.** "Unsupported for Lebello personally as to keeping his office. Yielding to pressure is in the text (critics' judgment, M06-C07 §Ⅱ l.143). Self-interest is attributed to Oliveira explicitly; Rockwell's is blame-avoidance. The baseline sentence (09 l.795) is collective."
- **Anchors:**

| File:line | Anchor |
|---|---|
| M06-C02.txt:207 | `彼は苦難を承知で、荒れはてた果樹園をたがやしていた` |
| M06-C05.txt:239 | `弁務官の意思がそのまま皇帝の意思であると思いこんで` |
| M06-C08.txt:487 | `特権集団とは一線を画する人物である` |
| M06-C07.txt:77 | `特権の正当化合法化をおこなって` |
| M06-C07.txt:67 | `責任回避の前に、まず` |
| M06-C07.txt:143 | `圧力に屈し、さらにその要求をさきどりする` |

### AE-13: CONFIRMED_WITH_CORRECTION (status UNRESOLVED stands)

- **Baseline.** 07 §III.4 l.164: "The final confrontation reveals the limit of purely instrumental paternity."
- **Source in support of the row:**
  - **M03-C09 §Ⅱ (l.109–214).** Rupert notes that tomorrow is his mother's death anniversary and that Rubinsky takes the day off (l.155). Rubinsky says he did wrong by Rupert's mother (l.167) and answers 「ああ、ずっとな」 (l.173).
  - **M05-C03 §Ⅳ (l.253–326), l.311.** Rubinsky says that if Rupert had aimed to be a scholar or artist (学者か芸術家), he could have helped him without limit (いくらでも援助してやれた).
  - **M04-C09 §Ⅱ, l.175.** A faint grief seems to drip from Rubinsky's voice after Rupert's death. At l.187 he says that, had Rupert been less ambitious, his position and power might in time have passed to him.
- **Counter-evidence (why UNRESOLVED is right).** At M03-C09 l.169 the look between father and son is called 乾いた (dry). At M05-C03 l.291 the narrator calls him 「息子殺しの父親」, and at l.313 Dominique cannot read his true intent.
- **Corrections:**
  1. The counterfactual is "scholar or artist", not "scholar" alone.
  2. The admitted regret is toward Rupert's mother, not toward Rupert.
  - The overstatement finding and UNRESOLVED both stand.
- **Anchors:**

| File:line | Anchor |
|---|---|
| M03-C09.txt:155 | `明日はきみの母上の命日だったと思うが` |
| M03-C09.txt:167 | `きみの母親には悪いことをしたと思っているのだ` |
| M05-C03.txt:311 | `学者か芸術家でもこころざしておれば` |
| M04-C09.txt:175 | `わずかに沈痛な感情がしたたっているようでもある` |

### AE-14: CONFIRMED_WITH_CORRECTION

- **Baseline.**
  - The literal "Rubinsky kills the son trying to replace him" is at 07 §III.4 l.164.
  - The section the row cites, 07 §IV.4 l.218, says that Kesselring "dies in the countertrap… later material makes Rubinsky's responsibility and Dominique's complicity clear".
- **Source.** M04-C09 §Ⅱ (l.99–206), l.165–197.
  - l.169: three beams strike Rupert.
  - l.185: the shots come from guards hidden behind a one-way mirror (マジック・ミラー), armed with charged-particle rifles.
  - l.177: Rubinsky says he had prepared for this.
  - Rubinsky does not fire himself. The row's "guards he had prepared, behind a one-way mirror, fire in his presence" is accurate.
- **Corrections:**
  1. The literal claim is at 07 §III.4 l.164; the row's §IV.4 (l.218) is softer, saying "responsibility".
  2. The text itself licenses the baseline's wording figuratively. In M05-C03 §Ⅳ the narrator calls Rubinsky 「息子殺しの父親」 (l.291), and Dominique says 「あなたに殺される」 (l.287; also l.297). The erratum is therefore a precision gloss ("had him killed by guards he had prepared"), not a reversal of the baseline.
- **Anchors:**

| File:line | Anchor |
|---|---|
| M04-C09.txt:169 | `三本、あらたな光条が奔って` |
| M04-C09.txt:185 | `マジック・ミラーの背後にひそんで` |
| M04-C09.txt:177 | `だからこの準備をしていたのだ` |
| M05-C03.txt:291 | `息子殺しの父親は表面上` |
| M05-C03.txt:287 | `あなたに殺される寸前まで` |

### AE-15: CONFIRMED_WITH_CORRECTION

- **Baseline.**
  - 07 §VII.4 l.333: "The Cult offers a way to turn personal suffering into historical significance (`M06-C01`)…" The Cult supplies the narrative.
  - 10 §X.2 l.586–588: Kümmel's resentment and illness "are exploited", and "His vulnerability explains recruitment."
- **Confirmed:**
  - **Recruitment is never shown.** No chapter window read shows a Cult approach to Kümmel.
  - **Motive before any shown Cult presence.** M03-C09 §Ⅳ l.361–367: Kümmel's wish to leave proof on history that he lived, with no Cult figure in the scene.
  - **The bound holds.** M05-C10 §Ⅳ l.415–419: a Church agent reports that Kümmel has been prepared 「一年以上も前から」, that a doctor has been sent (医師も派遣), and that he is easy to steer through envy of Reinhard's capacity and health.
  - **Cult disparagement afterwards.** M06-C06 §Ⅰ l.117–123: the Cult disparages Kümmel after the attempt.
  - Calling the baseline claim a HYPOTHESIS presented as fact is accurate: the text shows Cult preparation, not recruitment.
- **Correction (the "trigger" clause).** The pendant refusal is not the trigger of the attempt.
  - In M06-C01 §Ⅲ (l.179– ), Kümmel has already revealed the Zephyr particles beneath the courtyard and is holding Reinhard hostage (l.237–285).
  - In §Ⅳ (l.291– ), Reinhard's refusal to hand over the pendant (l.347–371) provokes only Kümmel's final outburst.
  - The Cult's operational role is shown in the same chapter: Trunicht's tip (§Ⅳ l.303), the raid on the branch (l.327), Cult embroidery on a dead assailant (l.399–403), and the interrogation establishing a Cult-wide plot (§Ⅴ l.453).
- **Suggested wording.** "The pendant refusal triggers his final outburst, not the attempt."
- **Anchors:**

| File:line | Anchor |
|---|---|
| M03-C09.txt:367 | `生きていたという証を歴史のうえに残してから` |
| M05-C10.txt:415 | `一年以上も前から用意しております` |
| M05-C10.txt:419 | `ローエングラムの器量と健康に嫉妬しておりますれば` |
| M06-C01.txt:237 | `この中庭の下は地下室になっています` |
| M06-C01.txt:347 | `そのペンダントはよほど貴重なもののようですね` |
| M06-C01.txt:399 | `地球教の信徒であることをしるす刺繍` |

### AE-16: CONFIRMED_WITH_CORRECTION (searched)

- **Baseline.**
  - 02 §XIX.1 l.685: "The young and private Reinhard commonly uses `おれ`… As sovereign, `予` marks imperial self-positioning. The shift is not a simple replacement; register changes according to role and audience."
  - 15 §IV.1 l.198: "The shift from `おれ` to `予` marks political distance."
- **Searches**, run in `<scratchpad>/logh_text/` with `LC_ALL=C.UTF-8`:
  1. **First-person 予.**
     - Command: `grep -oP '(?<![\x{4E00}-\x{9FFF}])予(?=[はがのにをもとへやだ])' *.txt` (予 not preceded by a kanji and followed by a particle or だ).
     - Total: **221 matches on 159 lines**.
     - By volume: M01–M05 = 0; G01 = 2 and G03 = 2, spoken by the old Emperor Friedrich IV (G01-C06 l.211 and l.373, G03-C06 l.33 and l.37); M06 = 13; M07 = 52; M08 = 54; M09 = 61; M10 = 37.
     - Raw 予 occurs 801 times. My count differs from the row's 220 by one, which is within pattern variation.
  2. **おれ.** `grep -c 'おれ' M*-C*.txt`, summed by volume (lines, all speakers): M01 28, M02 41, M03 33, M04 32, M05 29, M06 51, M07 58, M08 58, M09 112, M10 69.
- **Reading the hits.**
  - **First Reinhard 予.** M06-C01 §Ⅱ l.123. This is the first M-volume 予 hit.
  - **Public 私 before M06.** M01-C01 l.127; M02-C06 l.493; M02-C09 l.513; M03-C04 §Ⅲ l.179, 183 and 217; M04-C01 §Ⅲ l.447 and l.481 (to Boltik).
  - **おれ persists:**
    - Toward the living Kircheis: M01-C01 l.281 and M02-C08 l.97.
    - Toward the dead Kircheis: M08-C03 §Ⅰ l.67, and M08-C05 §Ⅰ l.109–119. At l.111 the narrator remarks on his using that pronoun before someone other than the dead.
    - Soliloquy: M06-C08 §Ⅲ l.265.
    - Represented thought: M09-C02 §Ⅴ l.449.
    - Flashback: M10-C05 §Ⅳ l.285.
- **Verdict on the searches.** The counts support the row: 予 is absent before M06 in the main volumes, public speech before M06 uses 私, and おれ continues in private contexts.
- **Corrections:**
  1. The row understates the baseline. 02 §XIX already qualifies the shift as "not a simple replacement… according to role and audience". The flat おれ → 予 statement is at 15 l.198. The erratum applies fully to doc 15 and only partly to doc 02; both omit public 私.
  2. The count with the pattern above is 221, not 220.
- **Anchors:**

| File:line | Anchor |
|---|---|
| M06-C01.txt:123 | `予にはほかにやるべきことが多すぎる` |
| M04-C01.txt:447 | `それで、私はどうすればよいのだ` |
| M08-C05.txt:111 | `その一人称を、故人以外の前でもちいたことに` |
| M06-C08.txt:265 | `それとも、おれは内心で期待していたのだろうか` |
| M09-C02.txt:449 | `それなのに、おれはキルヒアイスを犠牲にして` |

### AE-17: CONFIRMED (searched)

- **Baseline.**
  - 11 §VII.4 l.542: "Her movement from `閣下` and courtly address toward the language of partner, Empress, and regent…"
  - 15 §IV.3 l.220: "formal court language becomes intellectual equality and then conjugal/sovereign partnership."
- **Search (heuristic proximity), over M*-C*.txt:**
  - Take every quote line (a line beginning with 「).
  - Keep it if a non-quote line within ±2 lines matches `ヒルダ(は|が|の声|も)`.
  - In kept lines, count lines containing 閣下, 陛下, the humble forms `ございま|存じま|申しあげ|おそれながら`, and あなた.
  - Speaker accuracy is not measured; some kept lines belong to the other party.

| Vol | Quote lines | 閣下 | 陛下 | Humble | あなた |
|---|---|---|---|---|---|
| M02 | 15 | 1 | 0 | 2 | 1 |
| M03 | 16 | 2 | 0 | 0 | 0 |
| M04 | 43 | 4 | 0 | 3 | 3 |
| M05 | 27 | 1 | 0 | 2 | 5 |
| M06 | 26 | 0 | 6 | 1 | 2 |
| M07 | 30 | 0 | 8 | 3 | 1 |
| M08 | 31 | 0 | 5 | 3 | 4 |
| M09 | 41 | 1 | 10 | 5 | 2 |
| M10 | 45 | 0 | 14 | 9 | 5 |

- **Aggregates.** M02–M05: 閣下 8, 陛下 0, humble 7 of 101 (6.9%). M06–M10: 閣下 1, 陛下 43, humble 21 of 173 (12.1%). M09–M10: humble 14 of 86 (16.3%). The あなた lines inspected near Hilda are spoken by Reinhard or Annerose, not by Hilda.
- **Key passages:**
  - **M10-C01 §Ⅱ l.121–139.** Reinhard asks her not to call him 陛下 but ラインハルト (l.133). She answers 「はい、陛下」 and then 「はい、ラインハルト……さま」 (l.139), keeping an honorific.
  - **After the marriage**, she still uses 陛下 with humble forms: M10-C03 §Ⅰ l.27; M10-C04 §Ⅰ l.35, 43 and 69; M10-C10 §Ⅳ l.357.
  - **Early register is lighter**: M03-C04 §Ⅲ l.181 and l.191 (ですわ).
- **Verdict on the search.** The counts support the row. At the level of forms, Hilda's address moves from 閣下 to 陛下 with more humble forms as Reinhard's office rises. There is no movement toward familiar or equal forms. The baseline's "partnership" may hold for content, but not for linguistic form.
- **Anchors:**

| File:line | Anchor |
|---|---|
| M03-C04.txt:181 | `そんな目をなさるとこわいですわ` |
| M10-C01.txt:133 | `予を陛下などと呼ばず、ラインハルトと呼んでほしい` |
| M10-C01.txt:139 | `はい、ラインハルト……さま` |
| M10-C04.txt:35 | `ご自分でハイネセンへいらして` |
| M10-C10.txt:357 | `座をはずしております、陛下` |

### AE-18: CONFIRMED_WITH_CORRECTION (heuristic)

- **Baseline.**
  - 03 §VI.4 l.236: "Yang often speaks with `と思う`, `かな`, rhetorical questions…"
  - 03 §XVIII.2 l.726–731: the list of "Common rhetorical forms" includes `と思う`, `かな` and "`どうだろう`-type uncertainty" (l.730).
- **Search (heuristic speaker attribution):**
  - Corpus: every file matching `^(M\d\d|G0[1-4])-C\d\d\.txt$`. Quote lines are lines beginning with 「; N = 12,886.
  - A quote line is attributed to NAME (ヤン, ラインハルト, ユリアン, ヒルダ) when the nearest non-empty line before or after it is a non-quote line matching `NAME(は|が)`.
  - Attribution accuracy is unmeasured.

| Measure (share of quote lines) | All | Yang | Reinhard | Julian | Hilda |
|---|---|---|---|---|---|
| N | 12,886 | 1,492 | 1,271 | 681 | 264 |
| `と思う\|と思います` | 1.89% | 2.35% | 1.65% | 2.79% | 3.41% |
| Final かな: `かな(?:あ\|ぁ\|ー)?(?=[」、。？！…])` | 1.99% | 2.28% | 2.12% | 1.76% | 1.52% |
| あまり…(ない\|ません\|なかった) | 0.19% | 0.60% | 0.39% | 0.15% | 0 |
| Fillers `ええと\|えーと\|ええっと\|うーん\|^「まあ\|^「いや、\|^「うん` | 1.98% | 2.75% | 1.65% | 2.20% | – |
| Ellipsis …… | 15.0% | 15.1% | 15.8% | 14.2% | 15.5% |

- **どうだろう** occurs on only 5 quote lines in the corpus. Three are adjacent to Yang: G04-C05 §Ⅲ l.313, M05-C05 §Ⅲ l.355 and M07-C08 §Ⅰ l.29. The other two are G01-C05 l.107 and M04-C01 l.187.
- **What the counts show:**
  - Yang's rates for と思う (2.35%) and かな (2.28%) are near the corpus average (1.89% and 1.99%). Julian and Hilda use と思う more often.
  - あまり with a negative is about 3× the corpus rate (0.60% against 0.19%).
  - Fillers are moderately elevated (2.75% against 1.98%, about 1.4×).
  - Example of understatement: M08-C05 §Ⅵ l.553, あまり死にたくはないな.
- **Correction:**
  1. "Heuristic rates are near the corpus average" holds for と思う and かな only.
  2. どうだろう is too rare (5 lines in the corpus) to rate as distinctive or not; it is not a "common" form for anyone.
  3. The understatement claim is supported for あまり with a negative and, more weakly, for fillers.
  4. "Self-interruption" is not supported by the ellipsis proxy (Yang 15.1% against 15.0%). It would need a different measure, or the clause should be dropped.
- **Anchors:**

| File:line | Anchor |
|---|---|
| M08-C05.txt:553 | `あまり死にたくはないな` |

### AE-19: CONFIRMED

- **Baseline.** 03 §XIX.5 l.786: "his security remains porous, partly because he resists court-like separation from ordinary people."
- **Source:**
  - **M08-C05 §Ⅰ (l.5–168).** At the staff meeting about Reinhard's invitation:
    - l.61: Murai raises the possibility that it is a lure to murder Yang.
    - l.67: Schönkopf, not Yang, judges that possibility thin, giving the Emperor's character as the reason.
    - l.71: someone warns that the Emperor's staff may hold different values.
    - l.65: Yang stays silent.
  - **M08-C05 §Ⅳ (l.355–408), l.357–373.** The text's own account of the lapse: his attention on Reinhard, the Cult's opaque logic, the common assumption that a terror target would be Reinhard (l.369), and the impossibility of refusing the meeting.
  - **M08-C05 §Ⅱ, l.205–207.** The senior escort was small because Yang deferred to Romsky's retinue of ten or more (ヤンのほうが遠慮したのである). This is deference to the delegation, not resistance to court-like separation.
- **Observation.** The trait of avoiding barriers and heavy guard is attached in the text to Reinhard: M06-C01 §Ⅴ l.449, in Godwin's confession, and M09-C02 §Ⅰ l.13, in narration. It is not attached to Yang in any window inspected. The row's "no support in the windows inspected" stands.
- **Anchors:**

| File:line | Anchor |
|---|---|
| M08-C05.txt:61 | `謀殺するつもりではないか` |
| M08-C05.txt:67 | `その可能性は薄いと思う。理由は、皇帝の為人だ` |
| M08-C05.txt:369 | `テロがくわだてられるとすればその標的は` |
| M08-C05.txt:207 | `ヤンのほうが遠慮したのである` |
| M09-C02.txt:13 | `ラインハルトがいかに過剰な警備をきらい` |
| M06-C01.txt:449 | `臣下や人民とのあいだに可能なかぎり垣をもうけない` |

---

## Receipt

### Inputs opened

- `<scratchpad>/macrp_work/spec1_check/CHECKER_PACKET.md` and `ROWS.md` (in full).
- Baseline, `<scratchpad>/macrp_packets/baseline/`:
  - Read in parts: 02, 03, 04, 05, 06, 07, 09, 10, 11 and 15.
  - Searched with grep only: 01, 08, 12, 13 and 14.
  - Not opened: 00_README and the two LOGH_* method files.
- Chapter files, `<scratchpad>/logh_text/`. Line ranges are approximate windows read. `_manifest.json` was opened for its head only.

M01–M05:
- M01-C01 405–482 (plus l.127 and l.281)
- M01-C02: counts only
- M02-C02 145–415, 523–527
- M02-C03 375–530
- M02-C05: grep hits l.93–175
- M02-C06: counts, plus l.493
- M02-C07 520–620
- M02-C08 97
- M02-C09 513
- M03-C02 303–330
- M03-C04 97–121, 175–222
- M03-C05 205–226
- M03-C08 55–72
- M03-C09 153–213, 351–370, 403
- M04-C01 179–186, 353–505
- M04-C02 7–69, 141–167
- M04-C09 105–199, 241
- M05-C02 183
- M05-C03 285–326
- M05-C05 355
- M05-C10 405–425

M06–M10:
- M06-C01 57–127, 199–463
- M06-C02 67–69, 205–222
- M06-C04 405–416
- M06-C05 221–268, 469–555
- M06-C06 117–123
- M06-C07 61–199, 405–435
- M06-C08 261–329, 387–423, 487
- M07-C05 1–12
- M07-C08 29
- M08-C02 183–191, 451–483
- M08-C03 61–69
- M08-C05 55–120, 195–225, 275–353, 357–375, 437–457, 549–600
- M08-C08 59–209
- M09-C01 45–55
- M09-C02 13, 129–161, 445–451
- M09-C03 309–317
- M09-C04 227
- M09-C05 401–445
- M09-C09 145–167, 270–298
- M10-C01 117–145
- M10-C03 25–29
- M10-C04 27–71
- M10-C05 281–287
- M10-C06 25–40, 269–271
- M10-C10 351–368

Gaiden:
- G01-C04 17–165, 193–507 (partly via grep)
- G01-C05 9–45, 107, 269
- G01-C06 155–213, 369–374
- G02-C02 303–447
- G02-C03 9–20
- G03-C06 25–39
- G04-C01 7–53
- G04-C02 25–33
- G04-C05 207–209, 313

Corpus-wide programmatic scans read every chapter file for counts only, not for reading. They covered:
- anchor counts and uniqueness;
- the AE-16 予 and おれ searches;
- the AE-17 proximity search;
- the AE-18 attribution heuristic;
- term counts (エル・ファシル, 螺旋, 憎, ラング, フォーク, フレデリカ, グリーンヒル, 一〇〇〇万);
- section-marker positions.

### Sources not used

No other folder, repository file, git history, web source, translation or adaptation was used. No verdict rests on memory of the work.

### Model and reasoning setting

I observe myself running as Claude Opus 5.5 (model id `claude-opus-5-5`), as stated in my environment. A reasoning-effort value of 40 appears in my context; I cannot verify the setting further.
