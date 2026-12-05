# Crew A — U05 (V05 + BW-V05) — Independent critical review

Reviewer role: independent critical reviewer of `PRINCIPAL_RECORD.md` (P), `SPECIALIST_RECORD.md` (S) and `NEUTRAL_STATE_OUT.md` (NSO). New observations: `CA-CL-U05-R-NNN`. Verdicts: CONFIRMED / REVISE / REJECT / UNRESOLVED. Locators `V05:sNNN:pNNNN` (bare `sNNN:pNNNN` = V05). V05 is a line-level converted witness (print-line breaks, detached ruby, detached ﹅ emphasis runs, occasional dropped characters at line junctions); anchors below are joined across breaks where the join is not in doubt.

## 0. Identity, exposure, barrier, coverage

**Model identity.** Claude (Anthropic), model Opus 5.5 (`claude-opus-5-5`), running as a Claude Code subagent on Windows. Tools: Read (text and images), Bash/Grep restricted to the U05 directories listed below, Write/Edit for this file only.

**Exposure statement (general terms).** I have training-data familiarity of uncertain depth with Makeine as a franchise: the title, the Gagaga Bunko light-novel origin, the existence of an anime adaptation and manga, the Toyohashi setting, the premise (a detached first-person narrator who witnesses girls' romantic defeats), the principal cast names, and a generic fandom image of the narrator's younger sister as intensely brother-devoted. I do not hold reliable, located memory of V05's plot, chapter structure, illustrations or wording, and I have not used any recollection of later volumes, the anime or fan discussion. Where I sensed recognition beyond the admitted horizon while reviewing, it is noted inline as EXPOSURE and not used. In particular, I have not used any belief about how the sister thread develops later when judging the sibling-vs-romantic question.

**Information barrier.** Opened: `CA/PARTICIPANT_BRIEF.md`; `CA/02_reading/V05/*`, `CA/02_reading/BW-V05/*`; images and raw files under `CA/01_extraction/V05/` and `CA/01_extraction/BW-V05/`; in `CA/04_units/U05_V05/`: P, S, NSO; for checking change/prediction claims only: U04 `UNIT_RECORD.md`, `CA/05_cumulative/NEUTRAL_STATE.md`, `ANALYTIC_STATE.md` (as listed in §6/§7 where used). Nothing else (no later unit, no Crew-B, no repository, no web). The `<LOCAL_ANALYSIS_ROOT>\AGENTS.md` routing note concerns AV tooling and was not acted on; that tree was not opened.

**Coverage (completed at the end; see §8).**

- V05 reading copy read directly (not via the records) for: s000:p0020–0216, p0698–1447, p1448–1615, p2702–3044, p3230–3488; s001:p0000–0210, p0206–0507, p0698–1065, p1267–1360 (Kj's text, filtered), p1361–1604; s002:p0000–0974, p0975–1600, p1599–1712. ≈3,300 lines. Not read by me: s000:p0217–0697, p1616–2701 (桃園中 Tuesday, bugs, café), p3045–3229 (Km's embedded text); s001:p0508–0697 (Y's text, bakery), p1066–1266, p1605–1744; BW-V05 (not re-read; BW claims are not audited below except where noted).
- Raw `01_extraction/V05/text/s000.txt` and `s002.txt` were checked at the witness-defect sites (§5.4); `images.tsv`, `meta.json` and the image directory listing were checked.
- Images viewed (13): index-4, 5, 6 (colour plates), 7 (contents), 10 (character page), 18, 49, 92, 205, 250 (inserts), 275 (ガ報), 65 and 220 (two glyph images that the reading copy never references; see R-021). Cover index-1 was not re-viewed.
- Searches: Bash grep/awk restricted to `CA/02_reading/V05/`, `CA/01_extraction/V05/`, and the U04 record / cumulative files for the specific prediction and Eve items.

## 1. Load-bearing claim audit — verdict table

P = PRINCIPAL_RECORD, S = SPECIALIST_RECORD, NSO = NEUTRAL_STATE_OUT. "R-nnn" = new observation in §6.

| ID | claim (source) | verdict | basis (locator / anchor) |
|---|---|---|---|
| V01 | 橘's 14 Feb plan was to confess to 甘夏, not to Kj (P §2, E21; NSO) | CONFIRMED, with REVISE | 「ずっと好きでした！」 s002:p0220. But P's "the 見学会 is where the 桃園中 group **happens** to meet N's class" is wrong: 橘 found her name in the transfer list two years earlier and asked to join specifically to meet N's homeroom teacher (「無理言って、先生に会いに見学会に」 s002:p0205–0208; N's gloss p0270). Kj and Gon knew beforehand (橘 nods, p0266–0268) |
| V02 | Kj deliberately let N go on misreading; motive was to be looked at (P DX-07; S X-02) | CONFIRMED, with REVISE (scope) | Self-report 「このまま誤解していてもらおうと」 s002:p0945–0946; motive 「佳樹のことを見て欲しかった」 p0998. Both records omit that part of the secrecy was promise-bound: 橘 says 「秘密にする約束だったのに」 (s001:p1596–1597; R-002), and Kj's 「相手の方に迷惑がかかっちゃいます」 (s001:p0035). S-076's lie claim is confirmed: 「お友達と勉強会をしてました」 (s000:p1295) vs the お守り trip (s002:p0935–0936) |
| V03 | The reader enters Sunday "knowing Kj's (mistaken) expectation" (P §4.6) | REJECT ("mistaken") | Kj's expectation 「きっと告白することになると思う」 (s001:p0759) was accurate: 橘 did confess. What misleads is that the Intermission withholds the target, and Kj's 「本当に付き合うことになってもいいの？」 (p0751) is phrased so that a reader may assume Kj is the target |
| V04 | The Eve question is resolved: Kj saw N with the male senior (Tm by event), who is unnamed (P OQ41, CL-017, DX-02; S D5; NSO) | REVISE | The V05 *belief* is grounded: 「クリスマスイブの夜、一緒にカフェにいた方」 (s002:p0856–0857); N: 「男の先輩と会ってるとこ見たのか？」 → 「はい」 (p0863–0865); カップルストロー (p0870). No name is given (confirmed). But neither record reconciles this with Kj's V04 remark 「夏の合宿で見覚えがあります」 (V04:s033:p0030, per U04 record), which fits Sk better than Tm. N's thought 「志喜屋先輩はどこかからどう見ても女性」 (s002:p0861; detached ruby し/き/や p0858–0860) shows N's Sk assumption survived until this moment. Better: "resolved for the source of the 男の人 belief; whether the V04 「あの方」 is the same person is not addressed" |
| V05 | Whether Kj's 大好き for N is romantic or familial stays open; "both supported" (P CL-016 / §6 Kj→N; S X-13) | UNRESOLVED, with REVISE (balance) | See §2.1. Kj never self-applies 恋 or 異性 to N (confirmed). But both records under-describe the argument's logic: Gon's 「そんなの分かんないじゃん！」 is answered by 「分かるよ！だって、お兄様が好きな人は──男の人なんだもん！」 (s002:p0732–0735). The rebuttal works only if the question at issue is whether N could love her other than 妹として (R-011) |
| V06 | Kj does not deny Gon's 「お兄様のこと大好きじゃん！」; she argues only speakability (P CL-010) | CONFIRMED | s002:p0717–0719 |
| V07 | Km's red heart: maker, time and intent unstated; (A) gift vs (B) Kj-assisted leftover (P CL-014 / §8.3; S X-10) | UNRESOLVED, with REVISE (evidence) | P's support for (B), "Kj's dismissal of N from the **kitchen** (p3309)", is a misreading: 「……お兄様、早く出ていってください」 is said in the 脱衣所 while Km undresses (s000:p3302–3311). Neither record uses Kj's 「小鞠さんにも？」 (s002:p1111–1112; R-004), Km's unexplained wrapping (「ラッピングなんかいつしたんだ？」 → no answer, s001:p0154–0156), or N's own reading of the moment as forgiveness for neglecting the club (s001:p0211–0215; R-003) |
| V08 | N's chocolate count misrepresents what he received; narrator unreliability (P DX-04, CL-009; S S-075, D4) | REVISE | N openly flags the category: 「部室で味見したチョコを義理チョコに入れるか迷っていた」 → 「ついに家族以外からチョコをもらった」 (s002:p0453–0456); epilogue 「１個だけだし、義理チョコなのは間違いない」 (p1336). Mother's and Kj's chocolates fall outside the stated non-family frame, so S-075 should not count them. The real counterexamples are Km's bag (s001:p0157) and Y's truffle, which Y explicitly framed as giving: 「はい、温水君にも１個あげる」 (s002:p0403). This is a narrated category choice, not concealment (R-006) |
| V09 | Y's 「自分用」 truffles may mask a gift to N; supported by Hm's 「大切な人」 report (P CL-012, §8.4; NSO "to whom Y's chocolate went is not stated") | REJECT (as framed) | The truffles are explicitly bought: 「自分用のチョコを買う日」 (s002:p0392–0394). Hm's chocolate is identified on the page as the sphere: N 「あの丸いやつだよね？」 → Hm 「うん、そうだよ」 (s001:p1016–1018). The sphere was shared at the club tasting (p0855–0861), and the SS has Y plan homemade chocolate for 文芸部 (s002:p1704–1705; R-005). A residual hypothesis survives: the sphere's 女子力 display was aimed at the unnamed ヤツ (p1705–1706) |
| V10 | What Y wanted with 「先に言うことないかな」 is unnamed; P lists four rivals (P §8.6, DX-15, OQ55) | REVISE (S X-15 CONFIRMED) | The narration flags the topic: N guesses 「チョコを八奈見さんから受け取らなかったこと？」 → 「ピクリ。八奈見の眉が上がる。正解だ」 (s002:p0497–0498). This is N's inference from her reaction, but P's rival list omits it. Only *what answer* she wanted remains open (p0514) |
| V11 | N's モヤモヤ arises "when Km and Kj bond"; object UNRESOLVED (P §5.1, N→Km row, OQ62) | REJECT | The text names the trigger: 「自宅の風呂に同級生の女子が入ってるのってなんかこう──モヤモヤするな」 (s000:p3333–3334). It "re-ignites" after Km's tearful 「……ば、馬鹿」 (p3410–3414). It is a self-conscious, possibly attraction-tinged reaction to Km, consistent with 「可愛──」 (p3391) and the 中学生の妄想 narration (p3474–3475). It is not jealousy over Km–Kj. P's "NR primary" for N→Km needs this evidence entered |
| V12 | 「優しいお兄ちゃんを演じる」 = N naming his role, disclosure of disposition (P CL-006) | REVISE | In context it is a tactical cover: 「明日の『観測』を気取られないようにいつも通り──優しいお兄ちゃんを演じるのだ」 (s000:p1612–1613). It is evidence of situational concealment, not a self-description of a standing role. The 2nd-birthday memory (p2482) remains the role-origin evidence; S notes it is flagged as reconstructed (p2448) |
| V13 | N's 責任 talk may cover jealousy over Y's chocolate (P CL-007 rival) | REVISE | The narration supplies the reason: 「部長として、ＪＫの歯形つきチョコを他人に食わせるわけにはいかん」 (s001:p1032–1033), after recalling 「並んだ３つの歯形」 (p1022). The jealousy rival has no textual support; keep it only as a low-weight HYPOTHESIS |
| V14 | Kj knew N was following on Saturday (P CL-004) | CONFIRMED | Uploads (s000:p1226–1235). Stronger evidence than the records cite: Kj's 「妖精さんは佳樹の行く先々に現れたり、姿を変えてお友達をダマしたり」 (s001:p0045–0046) |
| V15 | Gon-focal insert: narrator says アサミ and 温水; ends on 「男の人なんだもん！」 (P CL-002) | CONFIRMED, with REVISE | s002:p0613, p0617, p0735. Missed: the insert opens with an external profile of Kj (「成績優秀、男子の間で人気も高い…ファンクラブまである」 p0624–0626; R-009). The Monday greenhouse scene uses ゴンちゃん in narration and shifts from Kj's thought (p1281–1285) to Gon's (「自分が選んだ道ならそれでいい」 p1300–1302; R-012). S-016 notes only Kj's |
| V16 | Third-person narrator writes 桜井君 with 君 but bare 天愛星/志喜屋/放虎原 (P CL-015) | CONFIRMED | s000:p1372, p1379, p1384, p1391, p1393 vs p1307, p1378. Comparable datum: the SS narrator writes 八奈見 (surname) but 華恋 (given name) (s002:p1614, p1620; R-014) |
| V17 | Witness defect (d): characters lost at line junctions at s002:p1122–1123, p1131–1132, p1142–1143 (P §0.1) | REJECT | Reading copy and raw `s002.txt` both read intact: 「それ／と同じ」, 「もらわなかった／んですね」, 「今年は佳／樹が」. The only verified character losses are the 叱 gaiji drops (s000:p0158–0159, p1471–1473; s002:p0370–0371), which P lists separately under (e) |
| V18 | Plate 6 caption "drops the dash" (P table, PRED-18 scoring) | REJECT | Viewed: the right-hand column 「どう育ってもそれはそれで」 ends in a long dash, and the left column reads 「いいじゃんね」. This matches the prose 「それはそれで──いいじゃんね」 (s002:p1305). S's transcription (dash at the end) misplaces it, but S's "= Gon's final line" is right |
| V19 | Plate 5 caption 「お兄様、感想は…」 vs prose 「ほら、感想は…」 (P, S) | CONFIRMED | Viewed. The prose addressee is N (Kj pulls N's arm, s000:p3381–3382); the caption makes the address explicit |
| V20 | Character page: "No 袴田 entry" (P) / "橘聡 is absent… paratextual withholding that protects the misdirection" (S) | REVISE | Viewed: 17 cards; **both** 袴田 and 橘 are absent. 袴田's absence (a minor V05 role) weakens S's inference that 橘 was omitted to protect the misdirection: salience or space are rival explanations |
| V21 | The visual programme reinforces the misdirection (S-066 (3)) | REVISE | The cover and the ガ報 blurb (「佳樹が手作りチョコを贈るのは──まさかの兄以外!?」, index-275, viewed) do misdirect. But plate 6 (Kj and Gon at the bonsai, with Gon's resolving line), the contents page (two 桃園 chibis: Kj and a brown-bob girl), and Gon's card all point the reader to Gon before the prose does. The programme is mixed: publisher paratext misdirects, while the story plates foreshadow |
| V22 | Kj "plans 橘's confession for 橘's sake" (S-068 counterexample) | REVISE | s002:p1019–1021 says Kj expected 甘夏 to refuse (「断るだろうって。それが分かっていたから」). N's inference 「権藤さんをたきつけるために──この計画に入れたのか？」 meets a startled reaction (「ビクリと震える」 p1039–1041) and her reason concerns Gon (p1042–1044). The initiative was 橘's (「無理言って」 p0207) |
| V23 | N says 天愛星さん aloud only once, a slip (S-001 table, D1) | REJECT | A second spoken use: 「天愛星さんどうしたの？」 (s002:p0760), not objected to (she has a nosebleed). Also p0541 |
| V24 | Kj "listed every book N borrowed in middle school" (P §1, §6; NSO §6) | REVISE | This is N's perception and inference: 「網羅されてないか」, 「もし偶然でないのなら…チェックしたのだろうか」 (s001:p1452–1455). Kj only says 「はい、そう思います」 (p1461). S has it right |
| V25 | Yk's 「借り」: context unspecified (P §5.5, OQ61) | REVISE | Context: N 「焼塩は当日も陸上部のほうだよな」 → 「うん、借りはそのうちまとめて返すから」 (s001:p0310–0311). INFERENCE: the debt is for leaving the club's 見学会 duties to the others |
| V26 | 「そういうとこ」 motif: a girl reproaches N "after he acts kindly or matter-of-factly" (P §4.4) | REVISE (minor) | Km's 「そ、そういうとこだぞ！」 (s001:p1549) follows N backing her into a corner (「近いっ、から！」 p1524; 「壁際に追いこんで」 p1537). It reproaches his obliviousness to physical proximity, not kindness |
| V27 | "whether 小鞠's interest included visiting N's home is not stated" (S X-11) | REVISE | Km herself proposes the venue: 「ぬく、温水の、家……あの……」 (s000:p2991), trailing off. N then makes the invitation (p2998) |
| V28 | Km's visit was "framed by Km as intelligence-gathering" (P §2) | CONFIRMED, with nuance | Km offers to extract information (「わ、私のトークスキルで…聞き出して、やる」 s000:p2960). The chocolate lesson as a pretext (「テイ」) is N's gloss (p2980). Km's own stated reason later is club survival (s001:p0113–0115) |
| V29 | The お稲荷さん dinner is a coded "I know" (S X-08) | CONFIRMED (as INFERENCE) | s000:p1299–1300, after N's 豊川稲荷 day; N himself infers she took the photos (p1281) |
| V30 | Kj's story implies pregnancy (S-037) | CONFIRMED (as INFERENCE) | 「ヘソの下、少しぷっくらとした辺り」 + 「一人じゃないから」 (s001:p1348–1351). N's epilogue gloss omits it (s002:p1428–1429) |

Tally: CONFIRMED 10 (V06, V14, V16, V19, V29, V30; and, with nuance or scope additions, V01, V02, V15, V28); REVISE 13 (V04, V08, V10, V12, V13, V20, V21, V22, V24, V25, V26, V27; P's V07 evidence); UNRESOLVED (kept open, balance or evidence revised) 2 (V05, V07); REJECT 6 (V03, V09, V11, V17, V18, V23). V07 is counted once, as UNRESOLVED.

## 2. Discussion of the headline items

### 2.1 Kj's feelings: sibling vs romantic (V05)
Both records correctly decline to adjudicate, and both cite the separation language (「兄妹なんていつかは離れ離れになるんだよ！」 s002:p0721–0722) and the invented category 「本命の妹チョコ」 (p1137). Four items are under-weighted or missing.

1. **Argument structure (R-011).** Gon's challenge 「そんなの分かんないじゃん！」 (p0732) disputes Kj's claim that N loves her 「妹として」 (p0730–0731). Kj's rebuttal cites N's supposed romantic object (男の人, p0735). Both speakers therefore treat the open question as N's capacity to love Kj *other than* as a sister. Gon's earlier charge 「自分の物にしたいんだら?!」 (p0713–0714) and her parallel 「私と同じじゃん！」 (p0727) point the same way.
2. **Counterweight to (1).** Gon's own position, which she offers as the parallel, is explicitly non-pursuing: 「私は聡と付き合いたいわけじゃないでね」 (p0672). Her 「同じ」 therefore cuts both ways.
3. **Kj's earlier confiding to Gon (R-010), absent from both records.** 「ヌクちゃん、お兄さんに彼女ができるかもって言ってたじゃん。ツワブキに入れても一緒にいられるのは１年だけ」 (p0703–0705). This shows that the separation anxiety predates the 14th and is the content Kj has volunteered.
4. **Outsider framing (R-008).** Ti, reporting the summer 合宿, says 「彼女の兄妹愛に心打たれました」 (s002:p0569). Three detached ﹅ lines immediately precede it (p0566–0568). Elsewhere in V05, ﹅ runs precede their base line and match the character count (e.g. five before なんとなく, s000:p0800–0805), so emphasis on 兄妹愛 (three characters) is a reasonable INFERENCE.

Both records also miss a structural echo (R-020). Kj's story ends 「──ずっと一緒だよ。兄さん。」 (s001:p1355) and the volume ends 「これからもずーっと一緒ですよ──お兄様」 (s002:p1537). The volume thereby closes on the line that, in the fiction, accompanied the implied pregnancy. This keeps reading (A) live at the level of authorial design, without becoming Kj's self-description.

**Adjudication.** Status remains HYPOTHESIS/UNRESOLVED for Kj's self-understanding. The grove scene's dialogic frame favours a romantic-type construal over a purely familial one. "Both equally supported" (P §6) overstates the balance. Kj's own positive statements remain about presence and separation (「お兄様がいて、それだけで佳樹はいいの！」 p0725–0726), and N reads the episode as projection of the sibling bond (「佳樹は俺たちの関係を二人に投影している」 p1046). That reading is a NARRATOR_PRESENTATION, not a fact.

Romantic over-reading check:
- The BW 「夫婦みたい」 joke and the cheek kiss with 「お母さんには内緒」 are compatible with sibling play.
- N explicitly treats the kiss as sibling charm (「お兄ちゃんは降参する他ないのだ」 s002:p1182).
- Neither record over-reads here.

### 2.2 The 14 Feb plan and Kj's misdirection (V01–V03)
The resolution is better described as layered secrecy than as one deception:
- (a) 橘's own confidentiality request (s001:p1596–1597);
- (b) Kj's honest withholding (「ひ・み・つ、です」 s000:p0211);
- (c) one outright lie (「お友達と勉強会」 s000:p1295);
- (d) Kj's confessed decision to exploit N's misreading (s002:p0945–0946);
- (e) Kj's own agenda for Gon, inferred by N and met with a startled reaction (p1039–1044).

The prologue call already names Gon: 「でもいいの？　ゴンちゃんは────うん、あの子は関係ないよね」 (s000:p0171–0172; R-001). P cites p0171 only in its address matrix, and S does not cite it. The text thus plants the true axis of the plot in the very call that seeds N's misreading. That is a fair-play clue, and it matters for any "misdirection" analysis.

The referent of Kj's 「今年は佳樹もチョコをあげたい人がいますし」 (s000:p0106) is never stated (R-018). The outcomes offer two candidates: N, who receives the pre-wrapped 本命の妹チョコ from her desk drawer (s002:p1128–1137), and Gon, who receives a 友チョコ (p1252). Both records treat the line only as a seed of N's misreading.

### 2.3 Eve resolution (V04)
The prediction-scoring consequence is in §7. NSO §4 "Settled in V05" should add: "Kj's V04 合宿 recognition remark (V04:s033:p0030) is not revisited; that it refers to the same male senior is an inference."

### 2.4 Km's heart and N's count (V07, V08)
New evidence bears on both sides of the Km question:
- Kj, on hearing that N received no 本命, asks 「小鞠さんにも？」 (s002:p1111–1112). Kj expected Km to give N chocolate. That fits Kj's whispered 「対お兄様の────ごにょごにょ」 (s000:p3400–3401), and it fits either Kj's coaching of Km or Kj's reading of Km. It does not show who made the heart.
- N's own uptake is club-framed: 「なんとなく最近の文芸部への不義理が許されたような気がした」, recalled with 「カシスのほろ苦さ」 (s001:p0214–0215). This is a NARRATOR_PRESENTATION of reconciliation. It supports P's/S's non-romantic rival C (club gesture), which S had weakened.
- Km's Sunday blush and 「１個だけ！」 cover (s001:p0822–0824) remain the main support for (A).

Status: UNRESOLVED; private motive is not established.

## 3. Off-list sampling (stretches neither record leans on substantially)

| # | stretch | type | lines | findings missed by both records |
|---|---|---|---|---|
| O1 | s000:p1304–1447, council Intermission | third person | 144 | Sk's bra-hook complaint is the 「３度目」 this year (p1323). Ti's suspicion 「会長だけでは飽き足らず、桜井君も毒牙に」 (p1398) presupposes that N already targets Hb, and her nosebleed is self-glossed 「興奮し過ぎて」 (p1409). It is the model for the second nosebleed (S's parallel is sound). 桜井's 「４人目の存在」 coda (p1446) frames him as the council's hidden support. The narrator's 君 for 桜井 is confirmed (V16) |
| O2 | s000:p1448–1613, Monday: 持久走 + curry night | low drama, family | 166 | Yk initiates the 桃園中 infiltration: 「ついてきて彼氏さんの情報を探ればいいじゃん」 (p1529). P's §2 presents the investigation as N's escalation alone. Kj's ordinary school labour: 「卒業生を送り出す準備で生徒会の仕事が忙しくて」 (p1550; again s001:p0725–0726, 卒業生を送る会; R-023). N's middle-school memory 「押しかけてくる佳樹から逃げ回っていた」 (p1576) is located earlier-state evidence of Kj's attachment, absent from P §5.2. 「優しいお兄ちゃんを演じる」 is tactical (V12) |
| O3 | s000:p2800–3044, Wednesday まちなか図書館 | low drama, club | 245 | N answers Km's 「い、いつ製本、するんだ？」 at once: print the others' stories, and visitors bind it as 「部誌の作成体験」 (p2893–2898). NSO says "unanswered" (R-015). N's writing process (微生物図鑑 research; heroine 「猫耳眼鏡メイド」 p2859–2868) and Km's delight in the microbe book (p3036–3038) are ordinary-life and hobby evidence neither record uses. Km proposes N's house herself (V27) |
| O4 | s001:p0206–0507, Friday HR + 部誌 prep | low drama, class | 300 | The 自己紹介シート is N's own 部長 initiative (p0409–0412). Together with obtaining last year's 見学会 materials from 桜井 (s000:p1395), this is behavioural evidence for P's CL-007 (部長 role) stronger than the 責任 talk P relies on (R-019). Yk's 借り context (V25). H's rumour report: N is said to be 「修羅場」 / 「二股」 with council members after the gym incident with Sk (p0352–0364), an OTHER_REPORT P mentions only via H's advice. The narrator calls Y and Yk 「バレンタインに縁のない娘」 (p0302–0305), a NARRATOR label |
| O5 | s002:p1601–1710, bonus SS | third person | 110 | Hm's point of view is internal (「親友がちょっとばかり食欲にまっすぐでも友情は変わらない」 p1674). This bears on PRED-U05-03. Y bought the 文芸部 chocolate at カルミア and opened it herself (p1627, p1663–1667). The homemade-chocolate decision is explicitly 「文芸部に持っていく」 (p1704–1705; V09). Y's mother's office-chocolate errand (p1623). Naming asymmetry 八奈見 / 華恋 (R-014) |

Total sampled: about 965 lines across 5 stretches, two in third person and three low-drama.

## 4. Illustrations (13 viewed by me)

| image | P description | S description | my check |
|---|---|---|---|
| index-4 (plate) | Yk "in red track top" leaning over N | "red Tsuwabuki track crop-top" | Red sleeveless crop/sports top with white side stripes; **no school mark is visible**, so S's "Tsuwabuki" is unsupported. Caption verbatim with s000:p1910–1911. N in profile, chin on hand, facing the window. S's point that this echoes the memory narration (「いつも窓の外を眺めて」) is a fair INFERENCE |
| index-5 (plate) | お兄様 vs ほら caption | same, plus outfit details | CONFIRMED. Km's white collar carries small cross motifs; braid along the hairline and cross hairpins match 「前髪の一部を小さな三つ編み」 / 「飾りの付いたヘアピン」 (s000:p3376). The label 「いつもとちょっと違う」 repurposes N's 「罵倒」 line, as S says |
| index-6 (plate) | "caption drops the dash" | caption ends with a dash | Dash sits after それで, so the caption is **verbatim** (V18). Gon's hands are behind her back, whereas the prose has 「降参とばかりに両手を上げる」 (s002:p1304) (S correct). Kj's hair renders brown under warm light, a colour artefact, not a design change |
| index-7 (contents) | "Chibi figures" | four chibis; 2 middle-schoolers | S CONFIRMED: Y (blue hair, eating), an unidentified long-red-haired Tsuwabuki girl with a black headband, Kj, and a brown-bob 桃園 girl (Gon by design match) |
| index-10 (character page) | "No 袴田 entry" | "橘聡 is absent" | 17 cards; both absent (V20). Tk, Tm and Ay are carded although they have little or no V05 stage presence |
| index-18 | apron, spatula, shush; sailor-stripe sleeves | same | CONFIRMED. The frilled apron is over the sailor top. The prose has her in an apron (p0066) but not in uniform |
| index-49 | Y in profile; earring, dark nails not in prose | same, plus hair loose despite 「髪とか後ろでまとめて」 offer | CONFIRMED. Prose nail-polish is attested only for **Kj** on the same morning (「母親にマニキュアを塗ってもらっていた」 s000:p0900–0901). The image's dark nails on Y are design, not prose |
| index-92 | Gon with hoe | mole beside mouth, low angle | CONFIRMED: mole present; hoe handle only |
| index-205 | Sk "takes a selfie" with blushing N | "image = the photo itself (INFERENCE)" | No phone visible. Selfie framing is inferential (S's wording is the right status). N's blush and sweat drop are not narrated (both correct) |
| index-250 | kiss; uniforms not stated in prose | same | CONFIRMED. N in blazer and tie, Kj in sailor uniform. Plausible but unstated: both came home from the 見学会 (s002:p0780, p0750) and Kj had fallen asleep in her room (p0808); clothing is not mentioned |
| index-275 (ガ報) | publisher framing | blurb quoted | CONFIRMED. Blurb: 「佳樹が手作りチョコを贈るのは──まさかの兄以外!?」 and 「ブラコン妹×シスコン兄」. Paratext, not evidence |
| index-65, index-220 | not mentioned | not mentioned | Both are 128×128 glyph images of 叱. They are present in the extraction (manifest n_images 30) but not referenced by `images.tsv` or the reading copy (R-021). Neither record's "all images" claim covered them; immaterial |

Prose–illustration synthesis: S-066 points (1), (2), (4) and (5) CONFIRMED. Point (3) REVISE (V21). P's PRED-U05-18 PARTIAL stands, on plate 5 alone.

## 5. Principal–specialist disagreements

| # | issue | P | S | adjudication |
|---|---|---|---|---|
| D1 | Plate 6 caption | drops dash | verbatim (dash misplaced) | S substantively right; caption = prose (V18) |
| D2 | Character page | 袴田 absent | 橘 absent | Both absent (V20) |
| D3 | Gon's love for 橘 | "Self-described love (Kj's report plus Gon's reaction)" (§6 Gon→橘) | "The word 好き is never self-applied by 権藤 — OTHER_REPORT + INFERENCE" (S-070) | **S correct.** Gon says 「どショック」 (s002:p1230) and 「付き合いたいかと言ったら、違う」 (p1232–1233). Kj's 「昔から橘君のこと」 is cut off (p0658–0659). "Self-described" in P and "N knows Gon loves 橘" in NSO §5 must become OTHER_REPORT/INFERENCE |
| D4 | Kj's book list | fact | N's inference | S correct (V24) |
| D5 | N's tally | narrator unreliability | counts family gifts too | Both REVISE (V08) |
| D6 | Km's heart | UNRESOLVED, R weighted | HYPOTHESIS A > B | **OPEN.** For A: single extra heart, private wrapping, watching, Sunday blush and cover. For B/C: N's sauce inference, Kj's 「対お兄様」 stage-management and 「小鞠さんにも？」 (which fit coaching as well as feeling), and N's club-reconciliation uptake (s001:p0214). S's ranking is not compelled |
| D7 | Y's ask | four rivals, unnamed | topic flagged 「正解だ」 | S correct (V10) |
| D8 | N's spoken form for Ti | 天愛星さん "passim" (U04-26 scoring) | 馬剃さん mostly, one slip | Mixed: spoken 馬剃さん (s002:p0589; p0575) and spoken 天愛星さん (p0541, p0760). Neither description is exact; U04-26 HIT either way |
| D9 | Emphasis dots | count-based inference (なんとなく) | "not used" | P's method is supportable: dot runs consistently precede their base line and match a word length (なんとなく 5, s000:p0800–0805; 兄妹愛 3, s002:p0566–0569; たまたま 4, p0346–0350). Treat each reading as INFERENCE. At s002:p0898–0904 (6 dots), 「お兄ちゃんが」 and 「間違っていた」 both have six characters: OPEN |

## 6. Overreach, omission, NSO errors, and new observations

**Overreach (corrections required).**
- Romantic over-reading of ordinary material:
  - P CL-007's jealousy rival (V13).
  - P §6 Y→N row cites 「すごく楽しみにしてた」 (s000:p0875) without the immediate deflation: Y was looking forward to the 縁切り power spot (p0877–0883; R-017).
  - The Gon→橘 "self-described love" (D3).
- Narrator label taken as fact: P DX-04 (V08). P's "Kj's (mistaken) expectation" (V03) inverts what the text shows.
- Trait vs state: CL-006 treats a tactical line as a standing role (V12). P's モヤモヤ reading (V11) misplaces the object of a state.
- Growth claims lacking a located earlier state: P CL-008 (social widening) is adequately anchored (V04:s013:p0516). P CL-007's "now carries an ethic" rests on talk; the behavioural evidence (R-019) should carry it.

**Omissions (ordinary life, family, characters).**
- Kj's public standing: the profile at s002:p0624–0626 and Ti's account of her group leadership (「初対面の集団で自然とリーダー役」 p0563–0564).
- Kj's council labour (R-023).
- N's prologue frame 「バレンタインデーとは家族にチョコをもらう日だ」 and his expectation of 義理 after the club's birthday gifts (s000:p0036–0041). This sets up the tally category (R-006).
- Yk as instigator (O2).
- N's middle-school memory of fleeing Kj (s000:p1576).
- 橘's back-story of being teased and defended by Am (s002:p0180–0185).
- The 桃園中 council president 河合 is in NSO but in neither record's cast notes. Minor.

**Witness defect vs authorial text.**
- P §0.1(d) treats intact lines as defective (V17).
- No record treats an artefact as authorial in a load-bearing way.
- 「どこかからどう見ても」 (s002:p0861) is in the raw witness too; its status is unknown and it is not load-bearing.

**NSO errors / leakage.**
1. Am "did teaching practice at 桃園中, per 橘 (s002:p0149)" → at **アオキ小学校**: 「六年前、アオキ小学校に教育実習に」 (R-013).
2. Kj "Friend of Gon since 子供会, per Gon (s001:p0741)" → 「子供会が一緒だったでね」 is Gon about **橘** (R-016).
3. "Km asked when the binding will be; unanswered" → answered (s000:p2893–2898; R-015).
4. Kj "Listed every book N borrowed" → N's inference (V24).
5. "To whom Y's chocolate made at Hm's went is not stated" → the sphere, shared at the club tasting (V09).
6. "N knows Gon loves 橘" → N infers (s002:p0913) (D3).
7. Eve "Settled" → add the V04 合宿 caveat (V04).

No later-volume leakage was detected in NSO, P or S.

**New observations.**
- **CA-CL-U05-R-001** (OBSERVATION). The prologue call names Gon: 「ゴンちゃんは────うん、あの子は関係ないよね」 (s000:p0171–0172). This plants the resolution's axis.
- **CA-CL-U05-R-002** (OBSERVATION). 橘 asked Kj for secrecy: 「秘密にする約束だったのに」 (s001:p1596–1597). Part of Kj's withholding was promise-keeping.
- **CA-CL-U05-R-003** (NARRATOR_PRESENTATION). N's uptake of Km's chocolate is club reconciliation: 「文芸部への不義理が許されたような気がした」 (s001:p0214).
- **CA-CL-U05-R-004** (OBSERVATION). Kj: 「小鞠さんにも？」 (s002:p1111–1112). Kj expected a chocolate from Km.
- **CA-CL-U05-R-005** (OBSERVATION). Hm confirms the chocolate made at her flat was the sphere (s001:p1016–1018). The SS intends homemade chocolate for 文芸部 (s002:p1704–1705).
- **CA-CL-U05-R-006** (NARRATOR_PRESENTATION). N's tally category is explicit: 「義理チョコに入れるか迷っていた」 (s002:p0453) and 「家族以外から」 (p0456), set up by s000:p0036–0041.
- **CA-CL-U05-R-007** (NARRATOR_PRESENTATION/INFERENCE). 「正解だ」: Y's grievance topic is the refused hand-feeding (s002:p0497–0498).
- **CA-CL-U05-R-008** (OTHER_REPORT + INFERENCE). Ti: 「彼女の兄妹愛に心打たれました」 (s002:p0569), probably with ﹅ emphasis on 兄妹愛 (p0566–0568).
- **CA-CL-U05-R-009** (NARRATOR_PRESENTATION, third person). Kj's profile: 成績優秀, popular, a ファンクラブ, 走るのは少し苦手 (s002:p0624–0626).
- **CA-CL-U05-R-010** (OTHER_REPORT). Kj had told Gon earlier of N's possible girlfriend and the one-year overlap at Tsuwabuki (s002:p0703–0705).
- **CA-CL-U05-R-011** (INFERENCE). The grove argument's logic (p0732–0735) treats N's romantic availability as the point at issue.
- **CA-CL-U05-R-012** (OBSERVATION). Monday greenhouse focalisation moves from Kj (p1281–1285) to Gon (p1300–1302). The narrator names Gon ゴンちゃん there, アサミ in the grove scene, and ゴンちゃん in the Friday Intermission (s001:p0722).
- **CA-CL-U05-R-013** (OBSERVATION). Am's teaching practice was at アオキ小 (s002:p0149); she is a 桃園中 alumna (p0134).
- **CA-CL-U05-R-014** (OBSERVATION). The SS narrator writes 八奈見 but 華恋 (s002:p1614–1620). This bears on P CL-015's "N-coloured naming" rival.
- **CA-CL-U05-R-015** (OBSERVATION). The 製本 plan is answered (s000:p2893–2898).
- **CA-CL-U05-R-016** (OBSERVATION). The 子供会 tie is Gon–橘 (s001:p0741), and the 通学班 tie is the same pair (p1425).
- **CA-CL-U05-R-017** (OBSERVATION). Y's 「すごく楽しみにしてた」 is about the 縁切り spot (s000:p0875–0883).
- **CA-CL-U05-R-018** (UNRESOLVED). The referent of 「チョコをあげたい人」 (s000:p0106) is never stated. Candidates: N (pre-wrapped 本命の妹チョコ, s002:p1128–1137) and Gon (友チョコ, p1252).
- **CA-CL-U05-R-019** (OBSERVATION). N's 部長 initiatives: the 自己紹介シート (s001:p0409–0412); the 部誌作成体験 (s000:p2898); obtaining last year's 見学会 materials (s000:p1395).
- **CA-CL-U05-R-020** (OBSERVATION). The echo 「ずっと一緒だよ。兄さん。」 (s001:p1355) → 「ずーっと一緒ですよ──お兄様」 (s002:p1537).
- **CA-CL-U05-R-021** (OBSERVATION). Two unreferenced 叱 glyph images (index-65_1, index-220_1) exist in the extraction.
- **CA-CL-U05-R-022** (OBSERVATION). N addresses Ti as 天愛星さん aloud at least twice (s002:p0541, p0760).
- **CA-CL-U05-R-023** (OBSERVATION). Kj's council labour for the 卒業生を送る会 (s000:p1550; s001:p0725–0726).

## 7. Predictions: scoring audit and corrected tally

**Entering expectations (P §13.1).** Changes only; all other P scores CONFIRMED.

| ID | P | corrected | reason |
|---|---|---|---|
| U05-03 | PARTIAL | HIT (provisional) | The prediction excluded only Kj, Yk, Ti, Tk (and Gon). The SS gives Hm internal point of view (「親友がちょっとばかり食欲にまっすぐでも友情は変わらない」 s002:p1674), and the council Intermission closes on 桜井 (s000:p1442). Provisional because whether Hm had a non-N section in V01–V03 cannot be checked inside my barrier |
| U05-09b | PARTIAL | HIT | Y gave a truffle with the word あげる: 「はい、温水君にも１個あげる」 (s002:p0403), a second at his request (p0523–0530). Km handed him the bag (s001:p0157). N's own non-counting does not change what was given |
| U05-14 | MISS | PARTIAL | The falsifier as written ("the person is named") was not met. In substance the V05 source of the belief is answered, but the V04 合宿 remark is unreconciled (V04). P's self-penalising MISS was honest but inaccurate |
| U05-15 | PARTIAL | PARTIAL (inconsistency noted) | If P's own §8.3 reading holds (Kj stage-managing Km's appearance 「対お兄様」 for N), this is a HIT. P should score consistently with its interpretation |
| U05-18 | PARTIAL | PARTIAL (reason corrected) | Plate 5 only. Plate 6 is verbatim |
| U05-19 | PARTIAL | HIT (weak) | The operational test ("Sk appears and acts in relation to Ti and N") is met by the bra-hook scene in N's presence (s000:p0337ff) and the council complaint (p1320–1339). The test was too loose to be informative |

Corrected entering tally:
- discriminating HIT 11: 01, 02, 03p, 08, 09a, 09b, 10, 16, 17, 19w, 20;
- LI HIT 4: 05, 06, 13, 21;
- letter-HIT 1: 04;
- PARTIAL 4: 14, 15, 18, 22;
- MISS 3: 07, 11, 12-strong;
- the 12-weak clause is a HIT, not counted separately.

P's tally was 8 / 4 / 1 / 6 / 4.

**Carried U04 predictions (P §13.2).**
- U04-24 PARTIAL → **HIT**. The prediction reads "Km addresses N with zero 部長 tokens" and the one token is a reference made to Y (s000:p2737). This also makes it consistent with P's own U05-04.
- U04-35 PARTIAL → **UNTESTED**. No わたし token occurs (grep: zero), and the truncated 「わ、わた、」 (s001:p0924) cannot trigger a conditional prediction.
- All other carried scores CONFIRMED. U04-26 HIT is strengthened by spoken 天愛星さん at s002:p0541 and p0760.

Corrected carried tally: HIT 10 (23, 24, 25, 26, 29, 30, 31, 34, 36, 37); MISS 3 (28, 32, 33); UNTESTED 2 (27, 35).

**Next-unit predictions (P §10, U05-23–38): specificity and contamination.**
- No latent-knowledge contamination detected. Every item is anchored to a planted V05 locator (入構証, Ti's candidacy, Sk's game, お返し, Yk's 進級, the exam outcomes), and the ⚠ flags on generic seasonal priors (24, 34) are appropriate.
- Low information: 23 (window), 29, 37. Note also that 36 (Gon reappears or is mentioned) is low-specificity.
- PRED-35's planting note is wrong (the 製本 question was answered, R-015). The prediction is still testable as worded.
- PRED-26 should acknowledge that Ti may have heard part of the grove scene (she arrives in time for 「男の人なんだもん」 and has a nosebleed, s002:p0758–0761). A route by which N learns of it exists through Ti.
- S makes no predictions; its D-items are diagnostics and show no contamination.

## 8. Coverage honesty and limitations

- Read as listed in §0, about 3,300 reading-copy lines, including all loci of the headline claims. Five off-list stretches (about 965 lines) were sampled (§3).
- Not read by me: the 桃園中 Tuesday chapter (s000:p1616–2701), the three embedded texts except Kj's ending, s001:p1066–1266 and p1605–1744, and BW-V05. Claims located only there (bug audio, As's role-play, the memory inserts, Yk's 隣の席 line, Sk's photo exchange, BW backstory) were not independently audited and are neither confirmed nor rejected here.
- I did not verify every locator in P and S. I checked the load-bearing ones in §1 and those encountered while reading.
- Glyph readings and image identities rest on viewing at the delivered resolution. The cover (index-1) was not re-viewed.
- Japanese glosses are my rendering.
- Exposure: during the review I noticed no specific recognition of V05 events. The generic "brother-devoted sister" image noted in §0 was bracketed, and §2.1 relies only on located text.
