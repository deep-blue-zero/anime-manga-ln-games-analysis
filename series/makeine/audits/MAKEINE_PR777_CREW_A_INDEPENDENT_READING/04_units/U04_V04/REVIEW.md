# Crew A · U04 (V04 + BW-V04) · Independent critical review

IDs: verdict rows `R-Vnn`; new observations `CA-CL-U04-R-NNN`. P = PRINCIPAL_RECORD, S = SPECIALIST_RECORD, NSO = NEUTRAL_STATE_OUT. Locators are `V04:` unless they are marked `BW:`. Anchors are short verified Japanese, and the English glosses are my rendering.

## 0. Identity, exposure, coverage

**Model.** Claude Opus 5.5 (`claude-opus-5-5`), running as a Claude Code subagent in the role of independent critical reviewer. I did not author P, S or NSO, and I had no contact with their authors.

**Exposure (honest, general terms).** From training data I know Makeine as a franchise: the premise, the names and broad roles of the early-volume cast (the narrator, his sister, the club members and the council members), and the fact that an anime adaptation exists. I have vague and unreliable impressions that some later volumes centre on council-adjacent girls. While reviewing, two things felt familiar. I had a faint sense that this volume belongs to the council secretary and vice-president, and I recognised the treasurer's name 桜井 as belonging to the franchise. I hold no scene-level recall of V04 outcomes. Nothing latent is used as evidence. Where latent knowledge could contaminate the predictions I check in §6, I say so.

**Barrier and coverage (performed).**
- Read in full: `PARTICIPANT_BRIEF.md`; P (all 906 lines); S (all 239 lines); NSO (all).
- Consulted narrowly to check prediction-provenance claims:
  - `NEUTRAL_STATE.md` §5;
  - grep hits for `CA-PRED-U03-15…29` in `U03_V03/UNIT_RECORD.md` and `ANALYTIC_STATE.md`.
- Did not open the U01 or U02 records. No web, no repository, no Crew-B, no later unit.
- Source text I read directly from `02_reading/V04` (about 1,450 lines). All ranges are listed by section:
  - s007; s010:p0000–0060; s011:p0366–0460;
  - s013:p0000–0245, 0470–0590;
  - s015:p0000–0140, 0300–0462;
  - s016 (all); s019:p0050–0140, 0195–0500;
  - s021:p0028–0145; s023 (all); s024:p0000–0300;
  - s026:p0000–0030, 0170–0362; s027 (all);
  - s029:p0000–0076; s030 (all);
  - s033:p0000–0360; s035:p0000–0165;
  - s036:p0040–0123; s038; s039 (all);
  - `BW:s001:p0045–0060, 0170–0214`.
- Targeted greps were restricted to `02_reading/V04`, for わたし, 部長, ハンカチ, お前, 合宿, and hair descriptors.
- Images viewed with the Read tool (8): `00002`, `00003`, `00004` (colour plates); `00005` (contents); `00012`, `00014`, `00017`, `00018` (inline).
- Not read: the rest of s011, s013–s015 and s026; s017; s031–s032; the rest of BW. My review of claims located there relies on the records' anchors, and I mark those claims accordingly.

**Tooling.** I used a small awk extractor (scratchpad) to print a section and line range from the reading copy. Every locator below was checked through it.

## 1. Load-bearing claim audit

### 1.1 Verdict table

| ID | source · claim | locator check | verdict |
|---|---|---|---|
| R-V01 | P CL-U04-001: all three colour-plate captions are in-context lines | 00002 = s019:p0266; 00003 = s015:p0391; 00004 = s027:p0037–0038 (viewed) | CONFIRMED |
| R-V02 | P §1: plate 00004 shows Tk with a single bun, but prose has 「髪を後ろで二つに縛った」 | s021:p0048 verified | CONFIRMED (+ minor: Sk's coat is a toggle/pompom coat in the plate; prose says 「トレンチコート」, s027:p0040) |
| R-V03 | P/S: Sk's self-account in s027 (「古都さんに……なりたかったの」; method: love whom Tk loves) | s027:p0091, p0095, p0100, p0111–0117 exact | CONFIRMED |
| R-V04 | P §5.4: "Tk recalls Tm calling her 「ただの幼馴染」 at last Christmas" | s027:p0006 reads 「その時はまだ、慎太郎とはただの幼馴染で」: Tk-focal narration states the relation. Nobody is quoted | REVISE (attribution) |
| R-V05 | P §2/E27/§6: Tk's "refusal" is 「だって私、彼氏いるから」, and Sk→Tk is the volume's central attachment-loss | s027:p0167–0170: an answer to 「古都さん……抱かれる方？」, self-cancelled at once (「──って、なんの話よ」). Tk's substantive moves are restraint: 「これ以上はいけない」 (p0104); 「そっとしておこう」 (p0184–0185). She then pampers Sk (p0190) | REVISE (comic, deflective boundary; not a staged refusal; Sk shows no loss affect) |
| R-V06 | P §2: Sk's 「……そっか……間違えた……」 is her "second loss" | s033:p0127–0150: she immediately turns to Ti, 「次は……天愛星ちゃんの番」, and offers to speak for her | REVISE (P's own I-2 keeps this UNRESOLVED; the §2 framing and PRED-17 scoring do not) |
| R-V07 | S-014: 間違えた is ambiguous; the Ti turn weakens a pure-confession reading | as R-V06 | CONFIRMED |
| R-V08 | P E30, §5.8, CA-DX-U04-10; NSO §5 Kj: Kj "recognised Sk from the summer 合宿"; "believes Sk is N's 恋愛対象" | s033:p0021–0038. Kj never names Sk. 「志喜屋さんとは何もない」 (p0032) is N's assumption | REJECT as fact → UNRESOLVED (see R-V09) |
| R-V09 | S-083: whom Kj saw is ambiguous (Tm vs Sk) | Supported by 「新たな旅立ち」, 「少し驚きました」 and 「色々あるかもしれませんが」 (p0021–0036); N sharing a heart-straw couples' drink with Tm in an all-couples café (s027:p0205–0232); Tk's 『慎太郎との浮気を見逃してあげる』 (s035:p0060); the zine casting N as 攻め | CONFIRMED |
| R-V10 | P §5.3 / S-048: Ti's motives shift across occasions | s015:p0457 (「過去の亡霊」); s019:p0372 (Sk's 寂しそうな顔); s033:p0301. A further stated motive both omit: 「志喜屋先輩にも会長にも、あの問題児のことを正しく認識してもらいたい」 (s015:p0358) | CONFIRMED (core) |
| R-V11 | P §6 Ti→Tk and S-048: 「月之木さんの後輩として」 is Ti positioning *herself* as Tk's junior | s033:p0301 「月之木さんの後輩として、あなたに問題を共有して欲しかったんです」. The として-phrase can attach to あなた: N is Tk's club 後輩, and Ti wanted the club to share responsibility for Tk's mess (cf. her irresponsibility complaint, s015:p0333; Sk's 「古都さんの後始末」, s021:p0096). Ti was never Tk's council junior (Tk left before Ti entered, s015:p0331, p0339) | UNRESOLVED (the N-as-後輩 reading is at least as strong; drop it as evidence of Ti→Tk development. The token 月之木さん itself stands) |
| R-V12 | P §7.1 / DX-05: Km's single hiragana わたし is in anger, not distress | s024:p0194, preceded by 「小鞠も舌打ちしながら俺を睨む」 (p0193). Only token in V04 (grep) | CONFIRMED |
| R-V13 | P CL-017: Km never calls N 部長 in V04 | grep: no Km 部長 token | CONFIRMED (minor addition to the "outsiders" list: Ti's private 「文芸部部長、温水和彦」, s030:p0009) |
| R-V14 | P/S: N lies to Y about the muffler; the narration withholds the reason | s036:p0109–0117 (「前から冷える日にはたまにしてたよ」 / 「俺は八奈見に噓をついた」 / 「ただ少しだけ、そうしたかっただけだ」) | CONFIRMED |
| R-V15 | P CL-005: in s036 the object of 「抜け駆けは禁止」 is the scarf | The gesture is on the scarf (p0122), but the referent is not stated. S-004 keeps solidarity vs jealousy open | REVISE (INFERENCE, not OBSERVATION) |
| R-V16 | P CL-008 / I-4: pen = HYPOTHESIS (paired pens) vs rival (engraving error) | s036:p0084–0105 verified | CONFIRMED |
| R-V17 | S-016: Y's offence at 余計 makes (a) paired pens "stronger" | Under either reading, calling her name 余計 is a personal slight, so 余計 does not discriminate. Y's own remedy, 「じゃあ名前だけ直してもらうから」 (p0103), and 「また今度、新しいのあげるね」 (p0099) fit a fixable engraving error better than a hidden second pen | REVISE → UNRESOLVED |
| R-V18 | P CL-007: in Y's story "××君 is with Ｊ子 at a crossing" | s026:p0255–0263: ××君 is the classmate in the store who brings the latte. **○○君** is with Ｊ子 | REVISE (attribution error; S's version is correct) |
| R-V19 | P CL-009, §5.5, DX-08: Y's family-dinner claim (s024:p0192) is "contradicted" by 「円周率」 (s033:p0088) | Y first gave the family plan **spontaneously**, before any offence: 「へ？　普通に家族と過ごす予定だけど」 (s024:p0141). Counting π 「イブの夜を乗り切るために」 (s033:p0093) is compatible with a family dinner | REVISE (no contradiction shown) |
| R-V20 | S-012: the π remark "recasts the first as at least partly a cover" | as R-V19 | REVISE (p0141 undercuts the cover reading) |
| R-V21 | P I-5: Ti's blush "follows N's words [Kj's script], not the act of giving" | Ti first reddens 「耳まで顔を真っ赤に」 at s033:p0332, after N's spontaneous 「すごくいいじゃん」 and before the scripted closing line (p0352) | REVISE |
| R-V22 | P §13.1 PRED-10: "Tk's 『ありがとう』 (s035:p0057) is met with no minimising" | s035:p0059, N: 「すいません、余計なお世話とは思いましたけど…ああせざるを得なくて」 | REJECT (a main-text instance exists; the PARTIAL becomes a HIT) |
| R-V23 | P §5.3/§6: anchor 「あなたくらいの方が、私にはちょうどいい」 | s013:p0552 actually ends 「…ちょうどいいのかなって」 (hedged), and Ti glosses it herself: 「また相談に乗ってください…今度はあなた本人が」 (p0555) | REVISE (anchor truncation drops the hedge and the self-gloss) |
| R-V24 | S §5, S-072, §10: locators `s025:p0182–0236` (Yk train, protein bar) and `s025:p0249` (Y's story) | s025 contains only `[IMG 00014]`. The material is at s026:p0182–0236 and s026:p0249 | REVISE (systematic section slip) |
| R-V25 | S §2: "Four passages are third-person" | It lists five (s016, s023, s027, s030, s039) | REVISE (count) |
| R-V26 | P §1: plate 00014 shows the bag (face sticker) and a flat item | Viewed; matches s024:p0277–0284. Gift identity is INFERENCE | CONFIRMED |
| R-V27 | P/S: 00017 and 00018 show the same plaid scarf | Viewed | CONFIRMED |
| R-V28 | P CL-003: the narration calls Tm 部長 twice | s024:p0062; s027:p0225 | CONFIRMED |
| R-V29 | S-091: Ti says 温水さん (s013:p0476) a day before asking his name (s015:p0407) | verified | CONFIRMED (P's address table cites p0476 without flagging it) |
| R-V30 | P CL-004/§6: "Yk and Ti agree N is 「天然」 and a 「女の敵」" | 天然 is Yk's alone (s023:p0039); 女の敵 is Ti's (p0048), said in shared laughter (p0050); Yk adds 「好きになった子は、きっと苦労するよ」 (p0047) | REVISE (split the attributions; register is banter) |
| R-V31 | P CL-004/E29: s030 shows "Ti's private softening" | s030:p0009–0015: Ti recasts N's approach in the council room as the zine's 『温水』, 「こ、これはあくまで物語です！」; 「これもあの男のせいだ」 (p0040). Embarrassed, BL-inflected preoccupation | REVISE (label) |
| R-V32 | P/S: 「それ温水、だけ」 answers N's assumption of a gift exchange | s026:p0009–0011 | CONFIRMED |
| R-V33 | P/S: Km bites **N's** crepe; N then eats the rest | s013:p0584; s015:p0002, p0031–0032 | CONFIRMED |
| R-V34 | NSO §1 Sk: "In the 2nd-year autumn … she pushed Tm down" | s026:p0327: 「俺と古都が２年生」. Tk: 「去年の１１月」 (s027:p0075). Sk was then a 1st-year | REVISE |
| R-V35 | NSO §5 N: "Knows from Sk: Ti's poor grades" | N learned it from the 成績票 Y pocketed (s013:p0060–0063, p0191–0192); Sk only confirms (p0218) | REVISE |
| R-V36 | NSO §3: s039 is "after exams per Ti" | 「受験勉強がひと段落付いたら」 (s039:p0045) is Ti's condition for Tk joining the board-game gathering, not the scene's date | REVISE |
| R-V37 | P CL-014: Sk's self-reported affective opacity, with a rival reading (social style) | s027:p0111–0113 verified | CONFIRMED (add counterevidence: N's 「先輩って、結構よく笑ってませんか？」, s029:p0015) |
| R-V38 | P DX-07 / S-015: N misreads Y's party excuse | s033:p0241–0263 verified; N's reading rests on Y's polite formula 「私もすっごく出たかったけど」 (p0241) | CONFIRMED |

**Counts (38 rows).** CONFIRMED 18 · REVISE 17 · REJECT 2 · UNRESOLVED 1. By origin: P carries most of the substantive REVISEs (attributions R-V04/18/30, scope R-V05/06/19/21). S's errors are mostly locator and count slips (R-V24/25) plus one over-weighted inference (R-V17). NSO has 3 factual errors and one leakage (R-V08).

### 1.2 Notes on the headline items

- **s027, the third-person Tk-focal section.** Both records place it correctly. It is unlabelled, sits under a timestamp header, is Tk-focal, and is withheld from N; N says 「俺に知るすべはないが」 (s029:p0039).
  - Sk's stated motive is verbatim and correctly attributed.
  - P's error is one of framing. It treats the 彼氏 line as the decisive "refusal", which turns a comic exchange into a romance outcome.
  - The kiss itself is not narrated as refused. Tk pulls back in shock (p0159–0160), and the scene ends in care.
  - The romantic reading of Sk→Tk stays a HYPOTHESIS, as P's I-1 itself concludes.
- **s033:p0127–0135, 「間違えた」.** Attribution is clean: Sk speaks, N answers 「違っ！…恐れ多い」, and N later narrates 「バッドエンド回避のナイスプレー」 (p0205). The three-way ambiguity in S (misread / mis-said / wrong step in imitation) is the best-supported framing.
  - Add 「私を……よく見てるんだね……」 (p0124) as the immediate trigger. Sk asks after N explains he caught her because she was unsteady. That makes "I misread your attentiveness" the most context-anchored gloss, though it is still not settled.
- **天愛星's motives.** Ti gives at least four stated motives:
  - (1) institutional: 「過去の亡霊には退場してもらいましょう」;
  - (2) corrective: make Sk and Hb 「正しく認識」 Tk;
  - (3) protective: Sk's 寂しそうな顔;
  - (4) retrospective: 「問題を共有して欲しかった」, whose role-holder is ambiguous (R-V11).
  - Interest in the zine is shown but never stated. P's and S's "shifting motives" claim holds. The fourth motive should not be cited as Ti→Tk filiation.
- **Km's わたし and 部長.** Both claims are confirmed by exhaustive grep. P is correct that the distribution widens from distress to angry arousal (one token only, so the base is thin).
- **Who 佳樹 saw.** P, NSO and the narration all treat it as Sk. The text never resolves it and seems built to sustain the comic Tm reading (R-V09). Kj's 「お兄様が誰をお誘いしたのか、どうしても気になって」 (p0028) favours Sk, and so might the council 交流合宿 link (p0031, which is N's gloss). Her 「新たな旅立ち」 and 「色々あるかもしれませんが」 favour the gag. Status: UNRESOLVED.
- **The muffler lie.** Confirmed. Both records miss its setup: see CA-CL-U04-R-001.
- **The engraved pen.** P handles it soundly. S's tie-breaker fails (R-V17).

## 2. Off-list sampling (stretches neither record leans on)

Five stretches, about 580 lines in total. Each was read in full; the third-person and low-drama requirements are covered.

| # | stretch | lines | type |
|---|---|---|---|
| O1 | s015:p0034–0132, Km 『婚約破棄は高らかに！ 第６話』 | 99 | embedded fiction; P gives it two sentences, S says "noted, not analysed" |
| O2 | s035:p0080–0159, Tk 『教師と生徒は蜜の味』 | 80 | embedded fiction; both only lightly analyse it |
| O3 | s016 + s023 + s030 + s039 | ≈201 | all four third-person non-Tk sections; the records cite only scattered lines |
| O4 | s013:p0017–0145, council-room infiltration, Sakurai/Hb, club briefing | 129 | low-drama comic stretch |
| O5 | s019:p0290–0360, Sunday tutoring before the motive talk | 71 | low-drama, ordinary life |

Both records missed one further item, in a stretch they do cite: s011:p0414 (R-001 below).

**Missed material (new observations).**

**CA-CL-U04-R-001 (OBSERVATION + INFERENCE). The muffler is planted on Day 1.**
- *Plant.* While accepting Sk's plan, N indulges Y's "treat her like a sister" suggestion. He fantasises that 「天愛星（妹）は誕生日に手編みのマフラーまでくれたのだ」 (s011:p0414).
- *Payoff.* On the 25th, his birthday, Ti gives him a muffler (s033:p0330). It is shop-bought at アピタ (p0347), not hand-knitted, and it is priced as wages.
- *Why it matters.* N's epilogue lie about the muffler (s036:p0111) gains a narrated prehistory. The object fulfils N's own daydream, which is one candidate reason for 「ただ少しだけ、そうしたかっただけだ」 (INFERENCE; rivals as in S-057).
- Neither record links the fantasy to the gift. P's CL-008 and S-043 each touch one end.

**CA-CL-U04-R-002 (OBSERVATION; focalisation). s016 answers a question N raises at s033.**
- Kj's ideal-partner list includes 「夜中にさびしくてお布団に忍び込むと寝ぼけてギュッとしてくれて」 (s016:p0039).
- On the 25th, N reads Kj's katakana 「…………ソウデスネ」 as evasive and wonders whether she sneaks into his futon (s033:p0057–0058).
- The Intermission has already told the reader yes, at least by her own account to Gon.
- This is a third-person disclosure of information N lacks. It is a fourth instance for P's CL-004, which counts only three.
- The same list supplies N facts per Kj: 白はんぺん as his favourite food, blood type A, 12/25 (p0039). These are NSO-grade ordinary-life facts, attributed "per Kj".

**CA-CL-U04-R-003 (OBSERVATION). Km's BL literacy and apparent foreknowledge of the zine.**
- When N briefs her about the confiscated ナマモノ, Km shrieks 「うなっ!?」, hides behind a book, and blurts 「ど、同好の士違う！　温水が攻めなのは、か、解釈違い！」 (s013:p0118–0127).
- N infers that Tk had brought the zine to lend to Km (p0129).
- So Km knows, or has guessed, N's role in it.
- Neither record nor NSO §5 (Km's knowledge) records this. It bears on Km's later alarm when she tells Tk about Sk (s021:p0069), and it is the only prose support for the character-page epithet 「腐ってる」.

**CA-CL-U04-R-004 (OBSERVATION). Y's first Eve answer is unprompted.** See R-V19: 「普通に家族と過ごす予定だけど」 (s024:p0141). It precedes the 「──床」 scene. P's DX-08 should be withdrawn or reframed as "two compatible Eve accounts".

**CA-CL-U04-R-005 (OBSERVATION; s023). Ti's 「結婚サギ師」 analysis of N.**
- Yk realises nobody actually invited her (「あれ、あたし呼ばれてたっけ……？」, p0023).
- Ti then diagnoses N's method as a con-man's technique: 「どちらにも採れる言動で相手を誘導しつつ、責任を回避する技術です」 (p0031). She adds that using a 「第三者やサクラ」 is typical (p0036).
- Yk demurs: 「天然というか、駆け引きとは無縁」 (p0039). Ti concedes he lacks the 適性 (p0040).
- This is the women's explicit theory of N's ambiguity, deliberate versus oblivious. It is more pointed than the 女の敵 tag P cites.
- Yk's 「好きになった子は、きっと苦労するよ」 (p0047) is a possible self-reference given her V02 history. HYPOTHESIS only.

**CA-CL-U04-R-006 (INFERENCE). Tk's rewrite transposes Sk's Eve confession into fiction.**
- In the rewritten zine, 志喜屋夢路 helps N bind the president: 「会長と同じ景色を見たい──俺はあの人のそんなささやかな願いをかなえてあげるだけです」 and 「会長……私も一緒……だから……」 (s035:p0151–0153).
- This echoes Sk's s027 identification motive (「古都さんに……なりたい」, s027:p0117).
- It is located evidence that Tk processed what she heard on Eve, though Tk is the only character who heard it.
- The piece also continues the confiscated story's setting, 「魔法学園を裏で牛耳る温水」 (s015:p0412). It is a sequel, not new work.

**CA-CL-U04-R-007 (OBSERVATION). Km's 第６話 is built around a status rival, not only the 隠し子 rumour.**
- Sylvia's anxiety centres on Elisa: a red-haired heiress, Philip's old schoolmate, who talks with him 「男同士のように仲良く」 (s015:p0063). Sylvia thinks 「エリサならフィリップの婚約者としても相応しい」 (p0067).
- Sylvia's reincarnation slips (「ザンギョウ手当」 p0081; 「私の国──いえ」 p0086) are matched by Elisa's 「まるでクリスマスね」 (p0124). This seeds a second reincarnator.
- P's summary (CL-007) omits the rival entirely. Mapping the story onto club relations would be HYPOTHESIS and is not proposed here.

**CA-CL-U04-R-008 (NARRATOR_PRESENTATION). N's reading of Y's story.**
- N's only comment classes it as 「例のコンビニグルメ小説」 with 「新展開の気配」 (s026:p0225).
- Meanwhile its ××君 has N's seat-gap habit, sitting 「２つ離れた椅子」 (s026:p0267; cf. Yk's 一人分 gap, p0182). He also gets the sugar count wrong.
- The narrator's genre label makes no self-referential reading. This is an instance of P's I-8 (N blind to signals aimed at himself) that neither record uses.

**CA-CL-U04-R-009 (OBSERVATION + HYPOTHESIS). Ti's own name.**
- s030:p0023: 「自分と違って普通な名前を付けた理由は親にはまだ聞いていない」 (about her brother 貴司).
- Ti thus marks her own name as unusual.
- HYPOTHESIS: this bears on her six objections to 「下の名前で呼ばないでください」 (S §1). The rival reading is plain propriety, which matches her rule-citation register.
- Neither record links the two.

**CA-CL-U04-R-010 (OBSERVATION; ordinary life). Ti's actual Sunday agenda.**
- The karaoke meeting opens as a 塾 consultation, with pamphlets and a choice between 個別指導 and lecture classes (s019:p0302–0313).
- Ti is uncomfortable with Ay/As's displays of affection (p0308).
- She gives a prior on the seniors: 「あの二人は嫌い合ってるようには見えません」 (p0356), with the caution that facing each other could break them (p0360).
- Her academic anxiety is therefore an active, practical thread, not just a grade figure. Her later financial reasoning (p0389–0395) follows from it.

**CA-CL-U04-R-011 (OBSERVATION). N's perception contradicts Sk's self-report.**
- N: 「先輩って、結構よく笑ってませんか？」 (s029:p0015). Sk reacts eagerly: 「私……笑えてる……？」.
- This bears on P's change claim, that Sk "now smiles deliberately".
- What changes is Sk's deliberate smile-making, not her expressivity as N perceives it. The "cannot smile" premise is hers, not the narration's.

**CA-CL-U04-R-012 (OBSERVATION). The N–Tm comic thread.**
The thread runs through four points:
- the zine casts N as 攻め;
- the heart-straw drink with Tm (s027:p0217–0232);
- Kj's 「新たな旅立ち」;
- Tk's 『慎太郎との浮気を見逃してあげる』 (s035:p0060).

This is a deliberate running gag that both records under-use. It is the reason the Kj witness cannot be closed as "Sk".

**CA-CL-U04-R-013 (OBSERVATION). Minimise-while-credited occurs in the main text.** s035:p0057–0059: after Tk's thanks, N says 「余計なお世話とは思いましたけど…ああせざるを得なくて」. This is relevant to PRED-10 (§6).

**Low-drama notes (O4/O5), recorded for completeness.**
- Sakurai skips meetings because 「人前が苦手」 (s013:p0083). P records only the skipping.
- N's narration genders Sakurai: 「八奈見よりよっぽど女らしい」 (p0068), a narrator label.
- Y's 「ストイックなロッカー」 analogy to her own no-snack-stock rule (p0045–0047) is diet-comedy evidence missing from P's CL-016 list.
- Y's karaoke rules (s019:p0323–0327) are pure humour, but they establish Y as N's social tutor, a role S-007 notes.

## 3. Illustrations (8 viewed)

| file | what I see | prose relation | assessment of records |
|---|---|---|---|
| 00002 (plate) | Y, blue hair in a half-up bun, brown T-shirt, eyes closed, singing into a mic and holding an onion ring; inset N in a cardigan over a white T, holding a plate of onion rings, sweat drop, open mouth; caption 「まだ時間あるよね。少し歌おうか」; label シング・シング・オニオンリング | s019:p0266. Y's hair matches 「セミロングの髪をハーフアップ」 (p0222). The caption is in-scene, and the sing-along it promises is refused at p0271 | P accurate. S did not view it. The plate stages a duet that the prose cancels: a mild "trailer" inversion |
| 00003 (plate) | Ti in a pale-grey blazer with navy trim, blue bow and jabot, hands over face; lettering 「はいっ?! 会長が?! 男っ?!」; background: a shirtless dark-haired boy and a long red-haired figure with a black hairband, eyes closed; KEEP OUT tape; label ナマモノ×ナンタイカ？ | s015:p0391 exact | P and S accurate. The background pair = the zine's 会長 (男体化) × 温水 is INFERENCE from the label. The red-haired, hairbanded figure matches the contents chibi (00005), which gives moderate support to that chibi being Hb; P left it UNRESOLVED, and prose never describes Hb's hair (grep) |
| 00004 (plate) | Back view of Tk (glasses, single bun, fur-hood parka); Sk facing her in a striped pompom beanie, long wavy pale hair, coat with pompom ties, dark short skirt; caption 「……志喜屋」 + narration line | s027:p0037–0038 exact | P's hair-variance note holds. Also: the prose coat is 「トレンチコート」 (p0040) and N saw 「茶系のロングコート」 (s026:p0356). The plate's toggle coat is a further minor variance |
| 00005 (contents) | Chibis: long red-haired girl with black hairband in a white blazer and orange bow; short wavy-haired woman in a purple vest (angry); long blonde woman in a 白衣; man in shirt and tie, arms crossed; page numbers | — | P's identifications (Am; Ko) are reasonable INFERENCE. The man stays UNRESOLVED |
| 00012 (inline) | Yk bursting through a door, waving; Ti (dark dress, white collar, hair in a low bun) and N (cardigan) side by side holding pens, both startled | s019:p0293 dress; s021:p0000 entrance. Visually corroborates Yk's 「普通、勉強会であんなにくっつかないよね？」 (s023:p0012) | P and S accurate |
| 00014 (inline) | Km on the stair landing: earmuffs, thick scarf, padded hanten; holds a ribboned clear bag containing a bread stick and a cartoon-face sticker; her hands rest on a flat item | s024:p0277–0284 | P accurate. Whether the flat item is the 栞 packet is INFERENCE, as P says |
| 00017 (inline) | N, eyes closed, smiling; Ti wide-eyed, blushing, sweat drop; both in the same plaid scarf; SFX ボッ | s033:p0352–0354 (after the scripted thanks) | P and S accurate. Given R-V21, the plate depicts the second, peak blush, not the first |
| 00018 (inline) | Y, smiling, ahoge, turtleneck, gripping a plaid scarf at the viewer's (N's) neck; a window frame with a cityscape behind | s036:p0121–0123, 市役所展望ルーム (window matches) | P and S accurate. The plate fixes 「ニマリ」 as an open smile. It cannot settle motive (brief §2) |

**Prose–illustration verdict.** No caption is used out of context (P's PRED-16 MISS stands). The only substantive plate–prose tensions are costume and hair details (00004). Two inline plates, 00017 and 00018, serve to identify the epilogue scarf as Ti's gift through matching plaid, which both records note. Colour cannot be read from the greyscale inlines.

## 4. Principal–specialist disagreements, adjudicated

| # | issue | P | S | adjudication |
|---|---|---|---|---|
| D1 | Whom Kj saw on Eve | Sk (as fact, also in NSO) | UNRESOLVED (Tm vs Sk) | **S upheld.** UNRESOLVED. The comic Tm reading is actively sustained (R-V09, R-012) |
| D2 | The engraved pen | HYPOTHESIS, open | paired pens "stronger" | **P upheld.** UNRESOLVED. 余計 does not discriminate; 「名前だけ直してもらう」 leans slightly toward an engraving error (R-V17) |
| D3 | Sk's 「間違えた」 | §2 calls it Sk's "second loss" (but I-2 UNRESOLVED) | UNRESOLVED; the Ti turn weakens a confession reading | **S upheld.** P should align §2 with its own I-2 |
| D4 | Y's Eve accounts | contradiction; one is cover | compatible, but partly cover | **Neither fully.** Compatible. The unprompted p0141 answer removes the basis for "cover" |
| D5 | Tk's response to Sk | refusal by 「彼氏いるから」 | Tk's key decisions are restraint decisions | **S upheld.** The 彼氏 line is a self-cancelled joke; the boundary is real but comic |
| D6 | 「抜け駆けは禁止」 (s036) | object = the scarf | (a) solidarity vs (b) jealousy, UNRESOLVED | **S upheld** on status. P's scarf link is a fair INFERENCE from the gesture, not an observation |
| D7 | Ti's 温水さん before learning N's name | not flagged | flagged as slip-or-feigning, UNRESOLVED | **S upheld** |
| D8 | Image coverage | all 27 + BW viewed | 13 viewed, not 00002/00004 | P's coverage is fuller. S's plate claims are limited to what it viewed (honestly declared) |
| D9 | Locators for the Yk train / Y's story | s026 | s025 | **P correct.** S's slip is mechanical (R-V24) |
| D10 | Y's karaoke dismissal | N's dessert reading is a misreading | adds substitutability and transactional-thanks readings; N's dessert reading unsupported | Compatible. S's richer reading is supported by 「今日はありがと、助かったよ」 (s019:p0276) |

**Still OPEN (both sides hold textual basis):** D1 and D2. Also the referent of the chapter title's 私 (「私の心に名前をつけて」): P names Sk or Ti; S says Sk is the best fit. Basis: Sk's s027 self-account (p0113) versus Ti's s030 confusion. No text decides it.

## 5. Overreach, omission, NSO leakage

**Romantic over-reading.**
- P §2 makes Sk's attachments the "central attachment-loss" and builds its PRED-17 HIT on it. Both legs are interpretive. The Sk→Tk leg is HYPOTHESIS by P's own I-1, and the Tk "refusal" is comic (R-V05). The Sk→N leg is UNRESOLVED (R-V06).
- P's description of Km's crepe question as 「jealousy-coded」 (E10) is an EVALUATION label. It should be marked as such. Km's own words are about what couples do: 「付き合ってもないのに」.
- S is generally careful here. Its one tilt is R-V17.

**Narrator's label taken as fact.**
- (a) Kj "recognised Sk". This is N's assumption, and it propagated into P §5.8, the DX table and NSO §5 (R-V08).
- (b) NSO §1: "Her white eyes are coloured contacts". The source is N's narration (「白いコンタクトレンズ」 s013:p0243; 「白いカラコン」 s021:p0064). It is acceptable as narrator-presented, but it should carry "per N's narration".
- (c) P CL-003's "slip" framing is fine because P keeps it a HYPOTHESIS.

**Trait vs state.**
- P and S both treat Ti's 「チョロい」 as a narrator label to be resisted. Good.
- P's "Sk now smiles deliberately" (change) should be weighed against N's s029:p0015 observation (R-011). What is new is a rehearsed technique. Whether her expressivity has changed is not shown.

**Growth claims and earlier states.**
- P's two developmental claims, N's 部長 identity (CL-012) and Ti's address sequence toward Tk (CL-015), both rest on located earlier states. They pass.
- But CL-015's third step should not cite 「月之木さんの後輩として」 as Ti's self-positioning (R-V11).
- P's 「Kj states a policy of watching… endurance untested」 is correctly hedged.

**Missing ordinary life and missing characters.**
The following are absent from P, and mostly also from S:
- Ti's 塾 consultation (R-010).
- Kj's futon habit and the list of N's attributes (R-002).
- Km's BL literacy (R-003).
- Am's Eve 残業 (s033:p0223). P has only the cake.
- Yk's return to the track club 「明日から部活復帰」 (s026:p0184). P has 部活禁止 only; NSO does record it.
- Ti's brother's appearance and banter as a family-routine scene (s030:p0017–0038). P lists the facts but not the routine: the mother cutting the cake, the Eve gathering.

Sakurai and Gon are covered adequately. Ay/As appear only as ranks and the apple pie. Ti's discomfort at their displays of affection (s019:p0308) is a small addition.

**NSO errors, leakage and gaps** (each needs correction before integration):
1. §1 Sk: "2nd-year autumn" should read "Tm/Tk's 2nd year, after the ツワブキ祭 (per Tm, s026:p0327); 「去年の１１月」 per Tk (s027:p0075); Sk was a 1st-year" (R-V34).
2. §5 Kj: "recognised Sk… believes Sk is N's 恋愛対象" should read "followed N on Eve; says she recognised 「あの方」 from the summer 合宿; the identity is unstated (Sk per N's assumption; Tm possible)" (R-V08).
3. §5 N: "Knows from Sk: Ti's poor grades" should read "Saw Ti's 成績票 (pocketed by Y); Sk confirmed" (R-V35).
4. §3: drop "after exams per Ti" for s039 (R-V36).
5. Add to §5 Km: "apparently knew Tk's zine casts N as 攻め (s013:p0127); per N's inference Tk had brought it for Km (p0129)".
6. Add to §6 Kj: "sneaks into N's bed at night, per her own list to Gon (s016:p0039)". Add to §6 N: "白はんぺん favourite; blood type A, per Kj (s016:p0039)".
7. Add to §6 Ti: "consulting about 塾 (個別指導 vs lecture) with family cost in mind (s019:p0302–0311, p0391–0395)".
8. §1 Y: the V03 "near" birthday remark against 29 Nov is fine as stated.
9. §4 "Settled points: Ti now uses 先輩 for Tk (s039:p0045)". Correct, but note that the face-to-face form at p0008 is 「月之木──さん」.

## 6. Predictions: scrutiny and corrected tally

**6.1 Provenance and specificity.**
- Twelve of the 22 entering items restate U03 predictions almost verbatim:
  - 03 ← U03-15; 04 ← U03-19; 05 ← U03-16+17; 06 ← U03-18;
  - 07 ≈ U03-22; 08 ← U03-23; 09 ≈ U03-24; 12 ← U03-21;
  - 14 ← U03-25; 18 ← U03-27; 19 ≈ U03-26; 21 ← U03-28.
- They are then scored a second time in §13.2. The two tallies (17/4/1 and 12/2/1) therefore double-count the same expectations. Only one of them should be cited as predictive performance.
- By specificity:
  - *Near-certain or low-information* (13): 01, 03, 06, 08, 09, 12, 13, 14, 15, 19, 20, 21, 22. They would hold for almost any continuation. 20 offers four alternative event types (exams / sports / Christmas / trip) for a December volume, which is effectively unfalsifiable.
  - *Moderately specific, falsifiable* (9): 02, 04, 05, 07, 10, 11, 16, 17, 18. Of these, 16 missed, and 02 and 05 failed on a component.
- No prediction anticipated any of the volume's consequential new content: the ナマモノ zine and blackmail, the Sk–Tm–Tk incident, Ti's arc, or the Tk–Tm 幼馴染 fact. P says so honestly in its caveat.

**6.2 Latent-knowledge check.** I found no entering item that names a person, event or setting not inferable from U01–U03.
- "Christmas" in 20 is calendar inference.
- The council demand (04) is U03-19, flagged ⚠ by P.
- Y's birthday (18) comes from V03's 「近い」 remark.
- P's decision to omit "which heroine V04 centres on" is appropriate and visible.

One forward item does warrant a flag. P's exposure addendum admits it recognised 桜井 as franchise-associated, yet it issues CA-PRED-U04-40 ("桜井 recurs in a council role") with no ⚠. The item is weakly inferable from V04 (named treasurer, character page), but under the brief it should carry ⚠ and be discounted when scored. **CA-CL-U04-R-014.** The other U05 items (30, 39 ⚠) are inferable from V04 text (共通テスト, s027:p0248; calendar).

**6.3 HIT honesty, item by item (changes only).**

| ID | P score | corrected | reason |
|---|---|---|---|
| 07 | HIT | HIT (evidence corrected) | P cites Km biting N's crepe, but the prediction concerns an N↔Y transfer. The valid evidence is Y eating N's cake unasked (s011:p0373, 「俺のケーキ勝手に食ってる」) and N's yōkan to Y (s036:p0068) |
| 10 | PARTIAL | **HIT** | Main-text instance at s035:p0059 (R-V22), plus BW |
| 17 | HIT | **PARTIAL** | Female-held unreciprocated attachment exists only on the HYPOTHESIS reading of Sk→Tk (P I-1). Tk's "refusal" is comic. The Sk→N leg is UNRESOLVED. P's HIT requires adopting readings P itself keeps open |
| 18 | PARTIAL | **HIT** (by its own test) | The stated test is "any mention", and BW-V04 is part of U04 (BW:s001:p0213). The main-text silence is worth noting but does not fail the test |
| 13 | HIT | HIT (LI) | Absence of the V02 handkerchief and the fake-boyfriend request confirmed. The new handkerchief beats (s019:p0065; s021:p0159) do not refer back to V02 |
| 02, 05 | PARTIAL | PARTIAL | Honest. Strictly these are conjunctions with a failed or untested component; PARTIAL is a lenient but declared convention |
| 16 | MISS | MISS | Honest; confirmed by viewing the plates |

**Corrected tally (entering expectations, n = 22): 18 HIT · 3 PARTIAL (02, 05, 17) · 1 MISS (16).** The HIT count rises by one, but this is not an improvement in substance. Weighting by information, about 13 of the 18 HITs are low-information. Among the 9 moderately specific items the record is 5 HIT (04, 07, 10, 11, 18), 3 PARTIAL and 1 MISS. §13.2 (U03-carried) is unaffected except that U03-27 should match item 18. By the same test it is HIT, giving 13 HIT · 1 PARTIAL · 1 UNTESTED. It should not be added to the entering tally.

## 7. Summary of the most consequential corrections

1. **Kj's Eve witness is UNRESOLVED, not "Sk"** (R-V08/09, R-012). P, its DX table and NSO all carry N's assumption as fact.
2. **The muffler's Day-1 setup is missed by both** (R-001, s011:p0414 → s033:p0330). This changes how the epilogue lie should be read.
3. **P's "central loss" framing overreaches** (R-V05/06). Tk's 「彼氏いるから」 is a self-cancelled joke inside restraint, and 「間違えた」 is UNRESOLVED. PRED-17 drops to PARTIAL.
4. **Attribution slips in P:** the 「ただの幼馴染」 line is narration, not Tm's words (R-V04); in Y's story the boy with Ｊ子 is ○○君 (R-V18); 天然 and 女の敵 belong to different speakers (R-V30). Y's two Eve accounts do not contradict each other (R-V19, s024:p0141).
5. **Ti's 「月之木さんの後輩として」 probably refers to N** (R-V11). Both records over-read it as Ti→Tk filiation.
6. **S's s025/s026 locator slip** (R-V24) and its pen tie-breaker (R-V17).
7. **NSO needs four factual fixes plus three additions** (§5).
