# CA U04: Unit record (V04 + BW-V04), accepted Crew-A observation record

This record was integrated by the U04 principal. It draws on three sources: the principal's `PRINCIPAL_RECORD.md` (P), the independent specialist record `SPECIALIST_RECORD.md` (S; Focus C, character cognition and decision-making), and the independent critical review `REVIEW.md` (R).

The review's 38 verdict rows and 14 new observations, and every conflicting or additional specialist finding, are resolved in §10. Each load-bearing item was re-checked against `02_reading/V04` before acceptance.

Crew A identifiers carry no canonical repository authority. Locators are `V04:` unless they are marked `BW:`. Japanese anchors are ≤25 characters and were verified. English glosses are the integrator's rendering.

**Abbreviations.**
- N 温水和彦 (narrator); Y 八奈見杏菜; Yk 焼塩檸檬; Km 小鞠知花; Kj 温水佳樹.
- Tk 月之木古都; Tm 玉木慎太郎; Sk 志喜屋夢子; Hb 放虎原ひばり; Ti 馬剃天愛星; Sa 桜井弘人.
- Ko 小抜小夜; Am 甘夏古奈美; H 袴田草介; Hm 姫宮華恋; Ay 綾野光希; As 朝雲千早; Gon 権藤アサミ.

## 1. Unit identity and source boundary

| item | V04 | BW-V04 |
|---|---|---|
| Work | 負けヒロインが多すぎる！4 (雨森たきび; ガガガ文庫) | BOOK☆WALKER-only bonus short story 「四捨五入のお年頃」 |
| Witness SHA-256 (coordinator-supplied) | `253185308cf343f92675460795f725d7fda9ad50e714502937c0916250986a2c` | `bb290c5ccb3ae35a822647354b9b30ee770fcf314ef2958021f3cc13cef70bbc` |
| Normalized-text SHA-256 (`meta.json`) | `0cd3554cd11b034ee938e1f9f9b37c6840acdb6a24f4748bfeb615cff9d82036` | `d6716d6c5b8ed8f029a71878757d4023960ffb492fbfb4741791784b65c0848f` |
| Extent | 50 spine items; 27 images (cover + 00001–00026); 127,475 chars | 3 spine items; 2 images; 5,537 chars |
| Colophon | e-book issued 2022-10-18; source edition 2022-10-23, 1st printing; ISBN978-4-09-453094-0 (s041) | 発行 2022-10-18; 制作 ブックウォーカー (image i001) |

**Admitted components.**

V04:
- the front matter: cover, four colour plates, contents, character page;
- the untitled opening s010;
- ～1敗目～ to ～4敗目～;
- three labelled Intermissions (s016, s023, s030);
- an unlabelled third-person Tk-focal section under a timestamp header (s027:p0000–0198);
- the epilogue カクシゴト (s036);
- the afterword (s038, paratext);
- the bonus 「安心の全年齢対象です」 (s039, third person);
- the colophon.

Embedded club texts:
- Km 『婚約破棄は高らかに！ 第６話』 (s015:p0034–0132);
- Y 『勝負はこれから？』 (s026:p0249–0280);
- Tk 『教師と生徒は蜜の味』 (s035:p0080–0159).

BW-V04: s001, in N's first person.

**Exclusions and artefacts.**
- s042–s049 are ガ報 No.186 advertising (00019–00026). They are paratext and not evidence; 00019 does label the cover art 「夢子」.
- `images__00008.jpeg` is the inline glyph 痩 at s011:p0012, s015:p0156 and s033:p0082 (extraction artefact).
- Ruby inside words defeats naive grep; anchors are quoted with ruby stripped.

**Chronology anomaly.** The Day-1 banner reads 「生誕祭まであと８日」 (s011:p0426). Four consecutive 「翌日」 later, the narration says 「終業式まであと８日」 (s015:p0461). Both target 25 Dec, the day of both events. With s017 = Friday and 21 Dec = Monday (s024:p0001), the s015 count fits (Thursday 17th). Day 1 would then fall on a Sunday, yet school is in session that day. This is a text-internal inconsistency; P and S agree, and it is not used as character evidence.

## 2. Narrative orientation

V04 runs from mid-December (s010:p0001 「１２月も半ば」) to the 終業式 on Friday 25 Dec, which is N's 16th birthday. An epilogue follows on the 27th. BW-V04 is an earlier, self-contained episode on Sunday 29 Nov, Y's 16th birthday.

**The engine is coercive and personal.** 天愛星 has confiscated Tk's ナマモノ BL copy zine, in which Hb is 男体化 and N is the 攻め. Its 奥付 names the club and 「部長の温水君」 as 発行人 (s011:p0193–0231). Ti will put it before the 職員会議 unless N settles the Sk–Tk relationship by 終業式: 「あの二人の仲に決着をつけてください」 (s015:p0455).

Sk had already asked N to win Ti over by leverage: 「弱みを握り…恩を売る…」 (s011:p0392). N refuses both leverage routes, the 成績票 and blackmail, and moves to 正攻法:
- tutoring Ti, with Ay and As;
- learning from Tm about a past incident between Sk and Tm;
- staging an Eve meeting in which he and Tm become the 「共通の敵」 (s024:p0075).

**The Tk-focal third-person section (s027)** gives the reader what N never learns, as he notes himself: 「俺に知るすべはないが」 (s029:p0039).
- Sk's self-account: 「古都さんに……なりたかったの」 (p0095).
- A kiss (p0158).
- Tk's restraint: 「これ以上はいけない」 (p0104); 「そっとしておこう」 (p0184).
- A comic, self-cancelled boundary line: 「だって私、彼氏いるから──って、なんの話よ」 (p0170).
- A dinner of pampering (p0190–0195).

The volume's affective centre is Sk's way of approaching feeling through imitation of Tk. Whether any of this constitutes a "loss" for Sk is interpretive, because Sk shows no loss affect in s027 (§9 I-1).

**Sk's public question to N** (「君は私と……付き合いたいの……？」 s033:p0127) and her 「……そっか……間違えた……」 (p0135) remain UNRESOLVED. She turns at once to 「次は……天愛星ちゃんの番」 (p0146).

**Ti's arc** runs from enforcer to tutee to a reluctant ally, closing with a muffler gift and a fan's alliance with Tk (s039).

**Club life continues in a comic and ordinary register:**
- Y's diet talk, karaoke tutoring and birthday treat;
- Km's crepe bite and metal 栞;
- Yk's 補習, club ban and parked career unease;
- Kj's costume and scrutiny.

**The epilogue** pairs two undisclosed objects. Y's pen is engraved with her own name and taken back. N lies to Y about Ti's muffler.

## 3. Consequential literary observations

**CA-CL-U04-004 (OBSERVATION; revised per R-V30, R-002).** Focalisation splits structure the irony. Five non-N sections occur: s016, s023, s027, s030, s039. Four of them disclose matter N lacks:
- **s016.** Kj's ideal-partner list (p0039) implies the futon habit N only suspects at s033:p0057–0058 (R-002).
- **s023.** Ti's 「結婚サギ師」 theory of N, 「どちらにも採れる言動で相手を誘導しつつ、責任を回避する」 (p0031). Yk counters with 「天然…駆け引きとは無縁」 (p0039). Ti calls him 「女の敵」 (p0048), and the two laugh (p0050). 天然 is Yk's word; 女の敵 is Ti's; the register is banter.
- **s027.** The Sk–Tk meeting.
- **s030.** Ti's embarrassed, BL-inflected preoccupation (「こ、これはあくまで物語です！」 p0015; 「これもあの男のせいだ」 p0040).

**CA-CL-U04-005 (OBSERVATION + INFERENCE; revised per R-V15).** 「抜け駆けは禁止」 brackets the volume:
- As a LINE message Y sends from the next seat: 『口説くのが目的じゃないからね。抜け駆けは禁止だよ』 (s011:p0418).
- Spoken at the close as Y tightens N's muffler: 「温水君、抜け駆けは禁止だからね？」 (s036:p0122–0123).

The gesture is on the muffler, but the referent is unstated. Two readings remain OPEN: (a) solidarity among the unpartnered; (b) proprietary jealousy (S-004). Whether Y knows the muffler's origin is UNRESOLVED.

**CA-CL-U04-R-001 (adopted). The muffler is planted on Day 1.**
- Plant: N daydreams that 「天愛星（妹）は誕生日に手編みのマフラーまでくれた」 (s011:p0414), as the last step before accepting Sk's plan.
- Payoff: on his birthday Ti gives a green muffler (s033:p0330). It is shop-bought at アピタ (p0347), matches her red one 「色違い」 (p0346), and is priced as wages.
- Then N lies to Y about it: 「前から冷える日にはたまにしてたよ」 (s036:p0111); 「ただ少しだけ、そうしたかっただけだ」 (p0117).
- INFERENCE: the object fulfils N's own daydream, which is one candidate reason for the withheld motive. Rivals: avoiding Y's teasing; keeping the Ti exchange private (S-057).

**CA-CL-U04-006 (OBSERVATION).** A cross-character verdict on N:
- 「そういうとこだよ温水君」 (Y, s011:p0149; s024:p0186);
- 「そういうとこだ、ぞ！」 (Km, s026:p0020);
- 「そーゆーとこあるよね」 / 「こーゆーとこだね」 / 「こういうとこですね」 (Yk and Ti, s023:p0047, p0053–0054).

N never specifies what "that" is. Ti's gloss is 「女子の努力に無頓着」 (s023:p0046).

**CA-CL-U04-007 (OBSERVATION; revised per R-V18, R-007).** Embedded fiction.
- **Km's 第６話.** It turns on a status rival. Elisa is a red-haired heiress who is close to Philip 「男同士のように仲良く」 (s015:p0063). Sylvia judges her a fitting fiancée (p0067).
  - Sylvia's reincarnation slips (「私の国──いえ」 p0086) are matched by Elisa's 「まるでクリスマスね」 (p0124), which seeds a second reincarnator.
  - There is also a 隠し子 rumour (p0109).
  - Mapping any of this onto club relations would be HYPOTHESIS.
- **Y's 『勝負はこれから？』.**
  - Ａ子 watches ○○君 waiting at a crossing with Ｊ子 (s026:p0261–0263).
  - The classmate ××君, 「そんなに仲は良くない」 (p0256), brings her an L-size latte with the wrong sugar count and sits 「２つ離れた椅子」 (p0267). The story ends 「少しほろ苦かった」.
  - N labels it 「例のコンビニグルメ小説」 with 「新展開の気配」 (p0225). He makes no self-referential reading, though ××君 shares N's seat-gap habit (R-008; HYPOTHESIS).
- **Tk's 裏報.**
  - A sequel set in the confiscated story's world (「魔法学園を裏で牛耳る温水」 s015:p0412).
  - It adds 志喜屋夢路, who wants 「会長と同じ景色を見たい」 (s035:p0151). INFERENCE: this transposes the identification motive Sk voiced at s027 (R-006). Tk is the only character who heard it.

**CA-CL-U04-008 (OBSERVATION + HYPOTHESIS; adjudicated D2).** The pen.
- Y's 「おまけ」 is a ballpoint engraved 「Ａｎｎａ　Ｙａｎａｍｉ」. Y: 「っ?!　間違えた！」 (s036:p0094–0096).
- N dismisses a paired-pen inference: 「俺と同じボールペンを選んだりしないだろうし」 (p0105).
- Y's remedies point toward a fixable error: 「また今度、新しいのあげるね？」 (p0099); 「じゃあ名前だけ直してもらうから！」 (p0103).
- Her 「……は？　余計？」 (p0101) does not discriminate, since calling her name superfluous is a slight under either reading.
- (a) paired pens vs (b) engraving error: UNRESOLVED; (b) is slightly favoured by p0103. S's tie-breaker is not adopted (R-V17).

**CA-CL-U04-009 (OBSERVATION).** Comic set pieces carry plot. In each case the comedy moves information or relationships:
- **Kj's wardrobe veto** (s019:p0156–0194). The resulting outfit is socially competent, and Kj is Y's informant (p0227).
- **The onion-ring karaoke** (s019:p0242–0282). N's lie 「八奈見さんが来るかなって」 (p0253) and his dismissal-with-thanks 「今日はありがと、助かったよ」 (p0276) carry Y's 草介 memory (p0235–0240).
- **The 「──床」 kneeling** (s024:p0163) exposes substitutability: 「私の後、すぐに小鞠ちゃんにいって」 (p0178).
- **The public storeroom invitation** (s026:p0155–0167) seeds the 修羅場 rumours (s033:p0163).

**CA-CL-U04-011 (OBSERVATION).** N withholds the Ti deal from Y and Km (s019:p0099) and the plan from Yk until the 23rd. Yk: 「──全然、知らなかった」 (s026:p0201). N: 「……ごめん」 (p0206). The narration names his reason 「遠慮」 (p0202) and concedes 「焼塩の『状況』で、彼女自身を表すものではない」 (p0204). This is the clearest point at which N's secret-keeping is charged to his account.

**CA-CL-U04-010 (OBSERVATION + NARRATOR_PRESENTATION).** N's hand comparison sets three hands side by side: Yk's grip at the beach, Kj's childish palm, and Sk's 「ガラス細工のように華奢な手」 (s024:p0199). It ends 「恋愛感情も下心もなかったと、そう思う」 (p0201) and 「考えるほどなぜかぼやける自分の気持ち」 (p0204). On Eve he asks 「今の気持ちに名前を付けるとしたら」 (s029:p0074). This echoes the chapter title 「私の心に名前をつけて」, whose 私 is not N's self-reference. The voice of the title is OPEN: Sk (P, S) or Ti (P).

**CA-CL-U04-003 (OBSERVATION; HYPOTHESIS for the cause).** The narration twice calls Tm 部長: 「玉木部長は拍子抜けした顔」 (s024:p0062) and 「部長が何かに気付いた」 (s027:p0225). This sits against U03's 「部長改め玉木先輩」. The cause is OPEN: an authorial slip, or N's old label resurfacing.

**CA-CL-U04-001 (OBSERVATION).** All three colour-plate captions are in-context lines: 00002 = s019:p0266; 00003 = s015:p0391; 00004 = s027:p0037–0038. 00002 stages the sing-along that the prose cancels (p0271), a mild trailer effect. Costume variance on 00004:
- Tk's single bun vs 「後ろで二つに縛った」 (s021:p0048);
- Sk's toggle coat vs 「トレンチコート」 (s027:p0040).

Inline plates 00017 and 00018 show the same plaid muffler. This identifies the epilogue muffler as Ti's gift.

## 4. Character observations

### 4.1 温水和彦 (N)

**The 部長 role as a standing self-description (CA-CL-U04-012; developmental, moderate).**
- Earlier state: N privately wavered (「部長なんて俺の柄じゃない」, V03:s013:p0088), then claimed the title under duress at the 部長会 (V03:s035:p0577).
- In V04 he invokes it on his own initiative: 「部長なので」 (s011:p0035); 「文芸部の部長として、この問題に取り組みます」 (p0410).
- He uses it on an elder in a garden-path turn (S-010): 「先輩は──もう文芸部のＯＧです」 → 「ＯＧだろうと何だろうと先輩は文芸部の一員ですから。後輩に任せて、どんと構えててください」 (s021:p0110–0115).
- Rival reading: the title serves as a pretext. Others use it instrumentally too, e.g. Sk's 「部長さんから……頼まれた」 (s021:p0093).
- Accepting Tk's problem was driven at least as much by institutional risk as by loyalty (S-041). The risks were the unfiled 退部届 (s011:p0252), the suspension of 『鳥を見る会』 (p0259), and his own phrase 「文芸部のピンチ」 (p0267).

**No coercion, though not no deception (CA-CL-U04-013).**
- Refusals:
  - He declines blackmail: 「本を取り戻すチャンス」 (s013:p0339) → 「脅迫だ」 (p0343). The braking cue is Ti biting her lip (p0342; S-046).
  - He declines As's 弱み route (p0391).
  - He argues against deceiving Ti with the チワワ analogy (s015:p0192–0195).
- His fairness move in the negotiation sets the conditions of the problem: 「具体的に達成条件とか、期限とか決めてくれないかな」 (s015:p0452; S-047).
- Counterevidence. He lies:
  - to Y at the karaoke (s019:p0253);
  - to Hb (「恋の悩み」 s026:p0116);
  - to Sk, through a false invitation he names himself (「誘ったこと自体が噓…最低だな俺」 s027:p0321);
  - to Y about the muffler (s036:p0111).

**Misreading female motive (narrator presentation contradicted by the text).**
- Y's departure = no dessert (s019:p0282).
- Y's party excuse = 「実はクリスマス会に出たかったんだな」 (s033:p0263), despite her wink (p0250) and 死んだ魚の目 (p0262) (S-015; R-V38).
- His refusal of Sk = 「バッドエンド回避のナイスプレー」 (s033:p0205).
- His reliability is domain-specific: accurate on others' distress (「涙を流さずに泣く人」 s021:p0203), poor on signals aimed at himself (INFERENCE).

**A real absence (S-040).** At the gate, N 「少し考えて──下駄箱に向かって足を速めた」 (s010:p0052) while Km is caught. He had the opportunity to help, so the absence of help counts. His consideration is withheld [W].

**Social self-image vs events.**
- Earlier state: 「一人でも大丈夫で、むしろそれが好き」 (V03:s035:p0702).
- Contested in V04: Y's 「……私がいるじゃん」 (s033:p0102); Kj's 「一学期のころはお友達もいなかったお兄様が」 (s024:p0241).

### 4.2 志喜屋夢子 (Sk)

**Affective opacity, SELF_REPORT in s027** (CA-CL-U04-014): 「私……笑ったり……できなくて」 and 「楽しいとか…嬉しいとか…悲しいとか…良く分かんなくて」 (p0111–0113).
- N's perception contradicts the premise: 「先輩って、結構よく笑ってませんか？」 / 「私……笑えてる……？」 (s029:p0015–0016; R-011).
- What is new is a rehearsed technique, pushing up the corners of her mouth (s027:p0324; s029:p0001), not a shown change in expressivity.

**Method HYPOTHESIS (S-056, adopted).** Sk approaches feelings by imitation or substitution. Instances:
- the 部室 attempt on Tm, as a route to understanding Tk: 「古都さんが好きな人……好きになれば、分かるかなって」 (s027:p0100);
- styling Ti in Tk's twin-tails and glasses (s015:p0348, per Ti);
- the practised smile;
- possibly the public question to N.
- This would be weakened by a different later self-account.

**Instrumental steering and care coexist.**
- Steering: 「落として…みる？」 (s011:p0368); possibly engineering the fallen 成績票 (S-044/045; she evades the question, and the point is UNRESOLVED).
- Care: worry about Ti's friendships (s013:p0141–0142).

**Other facts.**
- 「実家太い」 (s011:p0296).
- White contacts, per N's narration (s013:p0243; s021:p0064).

### 4.3 馬剃天愛星 (Ti)

**Stated motives shift by occasion (S-048; R-V10).**
- Institutional: 「過去の亡霊には退場してもらいましょう」 (s015:p0457).
- Corrective: 「あの問題児のことを正しく認識してもらいたい」 (s015:p0358).
- Protective: 「すごく寂しそうな顔をするんです」 (s019:p0372).
- Retrospective: 「月之木さんの後輩として、あなたに問題を共有して欲しかった」 (s033:p0301). The として-phrase may attach to あなた, N as Tk's club junior (R-V11; UNRESOLVED). It is therefore not used as evidence of Ti positioning herself as Tk's junior.
- Unstated but shown: interest in the zine (s019:p0460–0471; s030).

**Academic anxiety as a practical thread (R-010).**
- 期末 202/228 (s013:p0216).
- She keeps every test since April (s013:p0054).
- The Sunday meeting begins as a 塾 consultation, 個別指導 vs lecture classes (s019:p0302–0313).
- She weighs family cost: 「普通のサラリーマン家庭」 and her brother's soccer (p0391–0395).
- She confuses the sine and cosine rules: 「間違っているのは、問題集ではなく私でした」 (p0437–0440).

**Address development toward Tk (CA-CL-U04-015, revised).** 月之木古都, full name, hostile (s015:p0328, p0455) → 月之木さん (s033:p0301) → 「月之木──さん」 face to face, then 「先輩」 (s039:p0008, p0045). The token sequence stands. The third step's として-phrase is not cited (see above).

**Toward N.**
- 「あなたくらいの方が、私にはちょうどいいのかなって」 is hedged (s013:p0552). It is self-glossed at once as 「また相談に乗ってください…今度はあなた本人が」 (p0555).
- Her denial 「打算抜きで声をかけて欲しかったとか、そういうのではない」 (s019:p0412) names the wish it denies (INFERENCE).
- She says 温水さん (s013:p0476) a day before asking his name (s015:p0407). This is UNRESOLVED (slip vs feigning) and not used (S-091).
- She marks her own name as unusual: 「自分と違って普通な名前」 of her brother (s030:p0023; R-009). HYPOTHESIS: this bears on her objections to 「下の名前で呼ばないでください」 (six times, S §1). The rival reading is propriety.

### 4.4 月之木古都 (Tk) and 玉木慎太郎 (Tm)

**Tk.**
- **History.** 前年度生徒会副会長; left after a 仲違い with Sk, per Ti (s015:p0328–0331). Tm's 「幼馴染」 (s027:p0006, Tk-focal narration; no one is quoted; R-V04). 酒蔵の一人娘, per Tm (s027:p0253).
- **Decisions at the illumination are restraint decisions** (S-055, adopted per D5):
  - she stays out of pity (p0065–0066);
  - she asks only 「あんた慎太郎のこと──好きだったの？」 (p0082);
  - she stops at 「これ以上はいけない」 (p0104);
  - after the kiss she reframes, then decides 「そっとしておこう」 about Sk's remark on N (p0184).
  - 「ギリギリでスルーしてあげてたのに」 (p0165) reports prior awareness of Sk's feeling.
  - Her 「彼氏いるから」 is a self-cancelled joke inside this restraint, not a staged refusal (R-V05).
  - She self-describes 「私って、楽しくなくても笑えるんだよね」 (p0123).
  - She closes the matter with 『今度こそ反省したわ』 by phone (s035:p0067) and rewrites the zine 「志喜屋を追加」 (p0069).

**Tm.**
- 理転, A判定 for the top national university (s024:p0023–0026).
- 「むしろ、責任を感じる」 (p0098); 「なかったことにしちゃいけない」 (s026:p0351).
- Timing of the 部室 incident: 「俺と古都が２年生、ツワブキ祭が終わったころ」 (s026:p0327); Tk says 「去年の１１月」 (s027:p0075). Sk was then a 1st-year (R-V34).
- He plans 醸造: 「将来あいつの支えに」 (s027:p0250–0256).

### 4.5 八奈見杏菜 (Y)

**Diet claims vs eating (CA-CL-U04-016; enduring).**
- Claims: 痩せる (s011:p0012); diet 「年末年始」 (s015:p0149); 「適性体重キープの鬼」 (BW:p0073); the 「ストイックなロッカー」 no-snack analogy (s013:p0045–0047).
- Eating: N's cake, unasked (s011:p0373); the whole bag of chips after 「カロリーも四等分」 (s015:p0247, p0269); fries 「無表情」 (s036:p0010); BW seconds (BW:p0207–0208).

**Broker and agent.**
- She pockets Ti's 成績票 for N (s013:p0060–0063).
- Kj informs her of N's outing (s019:p0227).
- She sends Yk to the wrong room and apologises (s024:p0126–0128).

**Face management** (S-002, S-058) is a sufficient driver across her party moves: excuse → companion request → instant 女子会 substitute (s011:p0051–0062); 「助けて」 / 『騙されろ』 (s035:p0022–0035); the staged reverse rejection 「私に告りなさい…私が温水君を振る」 (s036:p0059–0062). A romantic interpretation is available but not required.

**Eve accounts (revised per R-V19, D4).**
- Unprompted: 「普通に家族と過ごす予定だけど」 (s024:p0141).
- Repeated after the 「──床」 scene (p0192).
- Later: 「私が円周率数えてた間」 (s033:p0088), counting 「イブの夜を乗り切るために」 (p0093).
- The two accounts are compatible. No cover reading is warranted.

**Past.** The karaoke room is where she went with 草介; 「あの頃はまだ……」 (s019:p0235–0237).

### 4.6 小鞠知花 (Km)

- **Role and work.** 副部長 by self-introduction (s011:p0093). She finished her manuscript early (s013:p0572) and urges N 「早く原稿書け」 (p0567).
- **BL literacy (R-003).** When briefed on the zine she blurts 「温水が攻めなのは、か、解釈違い！」 (s013:p0127). N infers Tk had brought it to lend to her (p0129). This is the only prose support for the character-page epithet 「腐ってる」.
- **The crepe.** 「付き合ってもないのに、一緒にクレープ食べないだろ」 (s013:p0578) → bites N's crepe → 「間違……っ！」 (s015:p0006). Whether the misreading was wishful is not stated (S-006).
- **The gift.** A metal 栞 with a river, 紅葉 and 手鞠 (s026:p0007–0016). 「それ温水、だけ」 answers N's exchange assumption (p0009–0010). 「…………だ、黙れ」 follows N's 「手鞠か？」 (p0016–0017). The 鞠 self-signature reading is HYPOTHESIS (S-013); the price remark (p0014) is a rival trigger.
- **The Tk report.** Km told Tk where Sk was: 「言っちゃって」 (s021:p0069), motive withheld (S-050). She is the only one who follows Tk out (p0127).
- **Self-reference.** Hiragana わたし once, in an angry refusal (s024:p0194), preceded by 「舌打ちしながら俺を睨む」 (p0193).

### 4.7 焼塩檸檬 (Yk)

- **School and club.** 赤点 → 補習 and a 留年 threat (s013:p0153). Club ban (p0172). Her mother moved her from bike to train after the 浜名湖 ride (p0163–0165). 「あたしの問題」 (p0179). Back at the club 「明日から部活復帰」 (s026:p0184).
- **Expectations.** 県大会 100m 3位. 「特別扱いされるのは──ちょっと居心地悪い」 (s026:p0215–0219). 「２年生になったら、色々と決めなきゃ」 (p0229).
- **Structural deferral.** Both disclosures are cut off by station arrivals (S-072).
- **Licensing N's care.** 「一人だと心細いの」 (s021:p0141; S-052). The same pattern as Y's prompt at the bench (S-042).

### 4.8 温水佳樹 (Kj)

- **Gon's report.** Kj has rejected 8 boys this year, per Gon (s016:p0029).
- **Her ideal-partner list** describes N (s016:p0039). It includes 白はんぺん, 12/25 and type A. It also implies she sneaks into his futon (R-002; per Kj's list).
- **Monitoring N.** She notices makeup and takes the blazer (s013:p0000–0015). She informs Y (s019:p0227). She follows N on Eve (s033:p0028).
- **Whom she saw is UNRESOLVED** (R-V08/09, D1; adopted):
  - She never names the person: 「あの方、ツワブキの方ですよね？　夏の合宿で見覚えがあります！」 (p0030). N assumes Sk (p0032).
  - 「新たな旅立ち」, 「少し驚きました」 and 「色々あるかもしれませんが」 (p0021–0036) fit the comic Tm reading: N shared a heart-straw couples' drink with Tm (s027:p0215–0232); Tk's 『慎太郎との浮気を見逃してあげる』 (s035:p0060) (R-012).
  - 「誰をお誘いしたのか」 (p0028) favours Sk.
- **Declared policy.** 「今回ばかりは見守らせていただきます！」 (p0038). Its endurance is untested.

### 4.9 Others

- **Hb.** Clumsy with tea things (s013:p0091–0097). Misreads N: 「君は──恋をしているのだろう？」 (s026:p0094). Gets lost (p0120–0124).
- **Sa (new).** 1st-year treasurer, per the character page. Hb's cousin (s015:p0254). Says 僕 and ひば姉. Skips meetings because 「人前が苦手」 (s013:p0083). N labels him 「八奈見よりよっぽど女らしい」 (p0068, narrator label). Provides inside information (s015:p0271–0279).
- **Ko.** Clings to N (s026:p0034). Her advice: 「もう少し正面から向き合ってあげれば良かった」 (s033:p0182–0184).
- **Am.** Wedding rant (s017). Eve overtime and a half-price cake for New Year's Eve (s033:p0223–0228).
- **Hm.** Invites N (s019:p0023). With H, misreads N–Y (p0037–0038).
- **H.** 「自分の気持ちは、早めにはっきりさせた方がいいぜ」 (s033:p0218).
- **Ay / As.** 6th and 1st in the term exams (s013:p0372–0375). Ti is uncomfortable with their displays of affection (s019:p0308).

## 5. Material ordinary-life evidence

- **Food (by eater).**
  - Y: まけんグミ by the dozen (s011:p0014–0018); ミックスゼリー from her grandmother's (s015:p0146–0148); Pretz; two colas at once (s019:p0221); mini 杉本屋 yokan from N, 「次は小倉頼むよ」 (s036:p0068–0072).
  - N: first-ever 食堂 A定食 (s013:p0196–0209); curry bread (s024:p0266); dry curry for Kj when the parents are late (s011:p0442); on his birthday asks for 塩おにぎり, tofu and salad (s033:p0045).
  - Ti: first crepe (s013:p0510); skipped meal under the 寄り道 rule, with the 附則 on hydration (p0462–0467); her own thermos (s019:p0299).
  - Sk: 焼きサバ (s013:p0216); bûche de Noël (s029:p0007); 金目鯛 with Tk (s027:p0195).
  - Km: stick bread (s024:p0284); Christmas cake with her siblings (p0194).
  - Who paid for the crepes is not stated.
- **Money.**
  - Sk pays 「実家太い」 and leaves money after the quarrel (s011:p0296; s021:p0131).
  - Tm pays at the café (s027:p0202).
  - Y uses Tk's lunch ticket for N's birthday (s036:p0078–0080).
  - Ti prices the muffler at minimum wage minus 「やりがい」 (s033:p0333–0336).
- **Study.** Ranks: Y 135/228 (s011:p0090); Ti 202 (s013:p0216); N 47, down from the 1st term (p0537–0540); Ay 6; As 1. Top-50 posting (p0317). As memorises 「奥付まで」 (p0418).
- **Commuting and devices.**
  - Y cycles (s011:p0158).
  - Yk moved to the train (s013:p0163).
  - N cycled when late (s033:p0076) and to 向山大池 (p0266).
  - Ti: ガラケー and email (s013:p0361; s019:p0086).
  - Km contacted N by LINE, SMS, phone, email and Twitter DM, unanswered (s021:p0038).
- **Family routines.**
  - N's parents work late (s011:p0441).
  - Kj's birthday productions: the banner (s011:p0426); the LED countdown (s019:p0028); last year's mock exam paper (s035:p0050); 『１５歳のお兄様記録映像』 (s036:p0035).
  - Kj's Santa costume from their mother's dresser (s033:p0016).
  - The 腕枕 night, after which N oversleeps (s033:p0047–0065).
  - Ti's Eve: her mother cuts the cake; banter with 貴司 (s030:p0017–0038).
- **Gifts (giver → receiver).**
  - Km → N: metal 栞 (s026:p0007).
  - Yk → N: protein bar 『HAPPY バースデー』 (s026:p0235).
  - Ti → N: green muffler (s033:p0330).
  - Y → N: lunch, plus the engraved pen, withdrawn (s036:p0080–0099).
  - N → Y: yokan (s036:p0068); 『食肉大全』 and cooked lunch (BW:p0128–0186).
  - N → Sk: hot milk tea (s011:p0291); a tissue Kj had packed (s021:p0176).
  - Sk wiped N's brow with her own handkerchief (s019:p0065). N had forgotten his (s021:p0159). Neither refers back to the V02 handkerchief.
- **Space.**
  - Yk closes the gap on the train (s013:p0149–0152), but later sits one seat apart (s026:p0182).
  - Kj enters N's locked room (s024:p0227).
  - Hb keeps an arm over N's shoulder (s026:p0072–0081).

## 6. Directed relationship developments

| pair | V04 evidence | readings (R = romantic, NR = non-romantic) | weight / change since U03 |
|---|---|---|---|
| N→Sk | Takes her case (s011:p0410); grips her hand (s021:p0196); invites her under a pretext (s026:p0155–0159); 「少しだけその視線を待っている自分がいる」 (s029:p0068); 名前 question (p0074); public no, 「恐れ多い」 (s033:p0131) | R: an unnamed attraction suppressed by deference. NR: compassion, protective duty, aesthetic fascination (「大人っぽい色気」 s029:p0048) | **New.** UNRESOLVED; the narration hedges itself (「そう思う」) |
| Sk→N | 少年 while steering; 温水君 when approached; 部長さん when citing authority (S §1 shifts); 「いまだけ……優しくして」; accepts the invitation; 「付き合いたいの？」 → 「間違えた」, then 「次は……天愛星ちゃんの番」; to Tk, 「友達……なの？」 and 「ちょっとだけ可愛い……かな」 (s027:p0069, p0183) | (a) misread his attentiveness: the trigger is 「私を……よく見てるんだね」 (s033:p0124); (b) mis-said; (c) a wrong step in imitation; (d) staged to prompt Ti | **New.** UNRESOLVED |
| Sk→Tk | Identification and desire: 「なりたかったの」; kiss; 「抱ける」; styling Ti as Tk | R vs identificatory; not exclusive | The most strongly shown attachment; HYPOTHESIS |
| Tk→Sk | Hostile at the café (「あんた」); restraint on Eve; comic boundary; pampering dinner | Restored friendship with a boundary | **Δ** from rupture (per Ti) to care |
| N→Ti | Refuses leverage; tutors; returns her tests unread (s013:p0055); keeps 天愛星さん despite objection; Kj's script (s033:p0352); wears and conceals her muffler | Duty, fairness, sympathy (NR); the muffler lie and the daydream plant (R-001) are weak R-compatible cues | **New** |
| Ti→N | Coercive deal; 「ちょうどいいのかなって」 + self-gloss; 「──もう少し、いいんじゃないですか」 (s019:p0491); 「内密って言葉の意味」 (s021:p0021); 「手当たり次第」 (s033:p0143); first blush at N's spontaneous 「すごくいいじゃん」 (p0331–0332), peak blush at the script (p0352; 00017) | Gratitude priced as wages, embarrassment, reluctant ally (NR) vs incipient attachment (R); Sk's 「天愛星ちゃんの番」 is OTHER_REPORT | **New**; UNRESOLVED |
| Ti→Tk / Tk→Ti | Contempt (s015:p0333) → 月之木さん → 先輩 and an invitation (s039); 「あの子はもう……こっち側ね」 (s039:p0051) | Fan alliance; rapprochement | **New**, located |
| Ti↔Sk | Ti complains of touching and styling yet acts for Sk's sadness; Sk recruited her (s015:p0339); after Eve Sk sits 「やたら近く」 (s033:p0304) | Devotion / mentorship | **New** |
| N→Y | Dismissal with thanks (s019:p0276); exposes her excuse; answers 「助けて」; 「不覚のトキメキ」 → 「ノーカン」 (s036:p0021–0033); muffler lie; BW cooking and a sought-out book | NR primary; small R-compatible cues | Δ: minor new R-compatible cues |
| Y→N | Kj as informant; 「……ほう」; 「──床」; 「……私がいるじゃん」; birthday lunch; pen; 「抜け駆けは禁止だからね？」 | (a) possessive friendship; (b) incipient attachment; (c) face-saving | (c) suffices for s036:p0050–0062; (a)/(b) OPEN for p0083–0123 |
| Km→N | Crepe question and bite; 5-channel contact; 「さ、誘ってから心配しろ」 (s024:p0295); gift 「温水、だけ」; わたし in anger | Partnership, gratitude, investment vs R (the exclusivity marker 「だけ」) | Counterexample to "Km depends on N": she goes after Tk alone (s021:p0127) |
| N→Km | 「お前を巻き込むためだ」 (s013:p0106); breaks his promise not to be late (S-049); 「拾った猫が初めてエサを食べたような感動」 (s026:p0013) | NR dominant | — |
| Km→Tk | Reports to Tk; follows her out | Loyalty to a trusted senior | — |
| Yk→N | 「行ってあげて」; hurt at exclusion; protein bar | NR trust; new located hurt | Δ |
| Kj→N | Surveillance + promotion (「面接も後回し」 s024:p0247); 「お兄様には佳樹がいますよ」 (p0261) | Matchmaker vs gatekeeper; both active | As U03 |
| Tm→Tk | Gives up part of the date; 醸造 plan; 幼馴染 | Committed couple | Stable |

## 7. Linguistic and formal observations

### 7.1 Address and self-reference matrix (Δ = change or first attestation vs U03)

| speaker → target | form(s) | locator | Δ |
|---|---|---|---|
| N → Y | 八奈見さん (speech) / 八奈見, こいつ (narration) | s033:p0245; BW:p0180 | unchanged |
| Y → N | 温水君; 部長 once (reference, 「温水君は文芸部の部長でしょ」); BW 「温水くんち」 | s011:p0027; s036:p0123; BW:p0049 | Δ minor |
| N → Km | 小鞠 / お前 | s013:p0106 | — |
| Km → N | 温水 (stammered); no 部長, no お前 attested in V04 | s013:p0567; s026:p0010 | **Δ** U03's vocative 部長 not repeated |
| Km → Y | 八奈見, as a named direct vocative | 「や、八奈見、部屋行った、のか？」 s019:p0103 | **Δ** first named direct address |
| Km → Tk / Tm | 月之木先輩 / not attested | s021:p0069 | Tm untested |
| Yk → N / Ti / Tm | ぬっくん / 馬ちゃん / 元部長さん (reference) | s021:p0135; s023:p0005; s026:p0195 | Ti, Tm new |
| N → Sk / Sk → N | 志喜屋さん / 少年 · 温水君 · 部長さん | s026:p0144; s015:p0180; s026:p0141; s021:p0093 | **Δ** 温水君 and 部長さん new |
| Sk → Tk | 古都さん, 先輩 (face to face); 月之木先輩 (in reference) | s021:p0093; s027:p0091; s011:p0325 | **Δ** face-to-face 古都さん resumes (V02 form) |
| Sk → Tm / Ti / Sa | 玉木さん / 天愛星ちゃん / 桜井少年 | s027:p0091; s011:p0325, p0357 | Tm, Sa new |
| Tk → Sk / N / Ti | 志喜屋, あんた / 温水君 / 馬剃さん | s021:p0076; s039:p0012 | new pairs |
| Tk ↔ Tm | 慎太郎 / 古都 | s027:p0082; s024:p0014 | — |
| N → Tm | 玉木先輩 (speech); narration 玉木部長 / 部長 twice | s024:p0062; s027:p0225 | Δ narration residue |
| N → Ti | 天愛星さん, mostly; 馬剃さん when careful | s013:p0320, p0332 | **new**; Ti objects six times |
| Ti → N | あなた → 文芸部の部長さん → 温水さん (first s013:p0476, before asking his name s015:p0407); private 「文芸部部長、温水和彦」 | s013:p0292; s015:p0437; s030:p0009 | **new** |
| Ti → Tk | 月之木古都 → 月之木さん → 「月之木──さん」, then 先輩 | s015:p0328; s033:p0301; s039:p0008, p0045 | **Δ** sequence |
| Ti → Sk / Hb / Sa / brother | 志喜屋先輩 / 会長 / 桜井君 / 貴司 (brother → Ti: 姉さん) | s015:p0455, p0341; s030:p0017–0020 | new |
| Hb → N / Ti / Sa / Sk | 君, 温水君 / 天愛星君 / 弘人 / 志喜屋 | s026:p0094, p0100; s013:p0089, p0074 | Sa new |
| Sa → Hb / Sk / Ti | ひば姉 / 夢子さん / 馬剃ちゃん | s013:p0073; s015:p0218, p0262 | new |
| Ko → N | 部長さん; 温水君; 温水くん (once) | s011:p0128; s026:p0051 | **Δ** 部長さん |
| Hm → N / Y | 温水君 / 杏菜ちゃん | s019:p0013, p0037 | — |
| Kj → N / Y / Km | お兄様 / 八奈見さん / 小鞠さん | s019:p0181 | — |
| Gon ↔ Kj | ヌクちゃん / ゴンちゃん | s016:p0020 | new token |

**Self-reference.**
- N: 俺; 自分 once, humble, to Hb (s026:p0082); お兄ちゃん to Kj in parental imperatives (s019:p0193; s033:p0043).
- Y: 私; no あたし (every あたし token is Yk's); 「お姉さん」 as a persona (s019:p0255).
- Km: 私; hiragana わたし once (s024:p0194, anger). With U03's two distress tokens, the distribution is emotional arousal (base: three tokens).
- Sa: 僕. Kj: 佳樹. Sk, Tk, Ti, Hb: 私.

**CA-CL-U04-017 (OBSERVATION).** 部長 for N now comes from outsiders: Sk, Ko, Ti (aloud and in private, s030:p0009) and Hb (「部長と話がありまして」 s026:p0068). Inside the club only Y uses it, once (s011:p0027). Km uses it zero times, against U03's sealing vocative 「頼むぞ──部長」 (V03:s035:p0806).

### 7.2 Register and formal devices

- **Sk.** Ellipsis-chopped fragments, including in the third-person section (s027:p0113–0117). The trait is not a narratorial filter. Childlike lexicon under stress: 「おうち……帰る……」 (s021:p0151).
- **Ti.**
  - Rigid です/ます and rule citation (第3章第4条第3項, s013:p0462).
  - Denial formula: 「勘違いしないでください」 (s019:p0496); 「べ、別に変な期待はしないでくださいね！」 (s033:p0156).
  - Plain form only at home (s030) and in shock: 「はいっ?!　会長が?!　男っ?!」 (s015:p0391).
  - Her email arrives as text in 『』.
- **Tk.** あんた; blunt Mikawa-flavoured 「抱かんでいいし」 (s027:p0168); bombast (「競争社会の哀れな被害者」 s011:p0187). Her phone voice is rendered in 『』 (s035:p0054–0075), which extends the 『』 = remote-voice convention.
- **Km.**
  - Stammer onsets; comma-broken finals: 「付き合ってる、のか？」; 「そういうとこだ、ぞ！」.
  - Escalating 死ね: 「五回くらい、死ね！」 (s024:p0151).
  - ですわ register in her fiction.
- **Y.**
  - Mock-polite elongation: 「公私混同してませんかー」 (s019:p0093).
  - Mock tribunal: 「──床」 (s024:p0163); 「共同正犯にあたり重罪です」 (s013:p0131).
  - 「……ほう」 as displeasure.
  - Her fiction uses 私 with です/ます narration, as in V03.
- **Hb.** たまえ / がいい / 君.
- **Gon.** Mikawa: おいでん, だら, じゃんね. The s016 close slides into her voice in free indirect narration (p0047).
- **Kj.** Fabricated etiquette stated as fact (s019:p0159–0167); 「にゃー」; katakana 「…………ソウデスネ」 (s033:p0057).
- **N.** Narration-only ripostes: 「お前らが言うな」 (s019:p0079); 「今年最後の『お前が言うな』」 (s033:p0219). Bathos of self-narrated heroism: 「はい、ヘタれましたがなにか？」 (s026:p0145).
- **Typography.** 「「は？」」 for unison (s024:p0156); ◇ breaks; a timestamp header for s027.

## 8. Evidence locators and short anchors

| ID | locator | anchor | function |
|---|---|---|---|
| CA-EV-U04-001 | s015:p0455 | 「あの二人の仲に決着をつけてください」 | Ti's demand |
| CA-EV-U04-002 | s011:p0231 | 発行人 部長の温水君 | the club implicated |
| CA-EV-U04-003 | s011:p0392 | 「弱みを握り…恩を売る…」 | Sk's method |
| CA-EV-U04-004 | s013:p0343 | …交渉ではない。脅迫だ | refusal of leverage |
| CA-EV-U04-005 | s021:p0110 | 「先輩は──もう文芸部のＯＧです」 | garden-path role assertion |
| CA-EV-U04-006 | s021:p0196 | 俺はその手を握った | N's agency |
| CA-EV-U04-007 | s024:p0075 | 『共通の敵』にならないと | N's plan |
| CA-EV-U04-008 | s026:p0010 | 「それ温水、だけ」 | Km gift |
| CA-EV-U04-009 | s026:p0336 | 「志喜屋さんに──押し倒された」 | Tm's disclosure |
| CA-EV-U04-010 | s027:p0095 | 「私……古都さんに……なりたかったの」 | Sk's motive |
| CA-EV-U04-011 | s027:p0104 | これ以上はいけない | Tk's restraint |
| CA-EV-U04-012 | s027:p0170 | 「だって私、彼氏いるから──って」 | comic, self-cancelled boundary |
| CA-EV-U04-013 | s029:p0074 | 今の気持ちに名前を付けるとしたら | N's unnamed feeling |
| CA-EV-U04-014 | s033:p0124 | 「私を……よく見てるんだね……」 | trigger of Sk's question |
| CA-EV-U04-015 | s033:p0135 | 「……そっか……間違えた……」 | UNRESOLVED retreat |
| CA-EV-U04-016 | s033:p0030 | 夏の合宿で見覚えがあります | Kj's witness; unnamed |
| CA-EV-U04-017 | s011:p0414 | 手編みのマフラーまでくれた | muffler plant |
| CA-EV-U04-018 | s033:p0346 | 色違い | matched muffler |
| CA-EV-U04-019 | s036:p0117 | ただ少しだけ、そうしたかっただけだ | withheld motive |
| CA-EV-U04-020 | s036:p0103 | 「じゃあ名前だけ直してもらうから！」 | pen: error reading |
| CA-EV-U04-021 | s036:p0123 | 「温水君、抜け駆けは禁止だからね？」 | framing echo |
| CA-EV-U04-022 | s024:p0141 | 「普通に家族と過ごす予定だけど」 | Y's unprompted Eve plan |
| CA-EV-U04-023 | s024:p0194 | 「わ、わたしも」 | Km わたし in anger |
| CA-EV-U04-024 | s026:p0201 | 「──全然、知らなかった」 | Yk excluded |
| CA-EV-U04-025 | s023:p0031 | どちらにも採れる言動で相手を誘導 | Ti's theory of N |
| CA-EV-U04-026 | s013:p0127 | 温水が攻めなのは、か、解釈違い！ | Km's BL literacy |
| CA-EV-U04-027 | s039:p0008 | 「月之木──さん」 | Ti's address shift |
| CA-EV-U04-028 | BW:p0182 | 私の誕生日知ってたんだ | Y did not expect N to know |

## 9. Competing interpretations and counterevidence

**I-1. Sk→Tk: desire vs identification.**
- Desire: the kiss 「貪るように」 (s027:p0159); 「抱ける」 (p0167); the heart object 「結ばれる」 (p0153).
- Identification: 「なりたかったの」 (p0095); styling Ti (s015:p0348); Tm as a means (s027:p0100).
- Both are kept. Sk shows no loss affect after Tk's reaction; she has 「お魚食べたい」 and dinner (p0193–0195). "Loss" is therefore not established (R-V05).

**I-2. 「間違えた」 (s033:p0135).** Four readings: misread attentiveness (most context-anchored, given p0124); mis-said; imitation misstep; staged to prompt Ti (p0146–0150). UNRESOLVED.

**I-3. N's motive with Sk: duty vs attachment.**
- Duty: the 部長 framing (s011:p0410).
- Attachment-compatible: s029:p0066–0074; the grip.
- The two may coexist. His own verdict is hedged (s024:p0201).

**I-4. Y in the epilogue.** (c) face management is sufficient for the rumour fix. For the pen and the muffler, (a) possessive friendship and (b) incipient attachment are OPEN. Against (b): Y's own error remedy (s036:p0103). Against (c) as a complete account: the muffler exchange has no audience.

**I-5. Ti's muffler: payment vs attachment.**
- She frames it as wages and 「単なるお礼」 (s035:p0006).
- The matching colour is explained by stock: 「アピタでは、マフラーはこれしか」 (s033:p0347).
- Her first blush answers N's spontaneous praise (p0331–0332). The illustrated peak follows the script (p0352).
- The plate does not establish motive.

**I-6. Km's 栞: occasion vs exclusive token.** 「だけ」 answers N's exchange assumption. Km never confirms that it is a birthday gift (s026:p0011). The 手鞠 motif and 「黙れ」 suggest a meaning she will not name (HYPOTHESIS).

**I-7. Whom Kj saw (OPEN).** Sk (「誰をお誘いしたのか」; the council 合宿 link, per N's gloss p0031) vs Tm (a sustained N–Tm comic thread).

**I-8. Narrator reliability.** N is reliable as a reporter of events and unreliable as an interpreter of signals aimed at himself (S-020). Counter-case: his rain-scene reading of Sk is corroborated by s027.

**I-9. Responsibility for the rupture.**
- Ti: desertion (s015:p0333).
- Tm: 「責任を感じる」.
- Tk: prior awareness, 「スルーしてあげてた」.
- Sk: 「古都さんの後始末」 (s021:p0096).
- No account is privileged.

**Counter-generalisations.**
- "The volume pairs N with Sk": N's explicit no; Sk's 「友達……なの？」; the closing scenes centre Y and Ti's muffler.
- "Ti is simply チョロい" (narrator label): she inferred Sk's backing of N (s015:p0305), planned to discomfit N (s019:p0408–0410), and set the terms.
- "死ね = hostility" (Km): her gift scene carries both.
- "Kj obstructs": she promotes N's dating (s024:p0241–0261).

## 10. Independent review findings and DISPOSITION

Every item was re-checked against the reading copy. ADOPTED = accepted as stated. REVISED = accepted with changed wording or status. REJECTED = not accepted, with the reason given. OPEN = held unresolved.

### 10.1 Review verdict rows (REVISE / REJECT / UNRESOLVED, plus confirmed rows that carry additions)

| row | issue | source check | disposition | where applied |
|---|---|---|---|---|
| R-V02 (add) | Sk's coat in 00004 is a toggle coat; the prose says トレンチコート | s027:p0040 | ADOPTED | CL-001 |
| R-V04 | 「ただの幼馴染」 is Tk-focal narration, not Tm's words | s027:p0006 | ADOPTED | §4.4 |
| R-V05 | 「彼氏いるから」 is a self-cancelled joke; Tk's moves are restraint; no loss affect | s027:p0104, p0165–0171, p0184–0195 | ADOPTED | §2, §4.4, I-1 |
| R-V06 | 「間違えた」 is not a "second loss" | s033:p0124–0150 | ADOPTED | §2, I-2 |
| R-V08 | "Kj recognised Sk" is N's assumption | s033:p0021–0038 | ADOPTED → OPEN | §4.8, NSO |
| R-V11 | 「月之木さんの後輩として」 may refer to N | s033:p0301; Tk left the council before Ti entered (s015:p0331, p0339) | ADOPTED → OPEN; withdrawn as evidence of Ti→Tk development; the token sequence stands | §4.3 |
| R-V13 (add) | Ti's private 「文芸部部長、温水和彦」 | s030:p0009 | ADOPTED | CL-017 |
| R-V15 | The muffler as the referent of 抜け駆け is INFERENCE | s036:p0122–0123 | ADOPTED | CL-005 |
| R-V17 | 余計 does not discriminate; p0103 leans toward an engraving error | s036:p0099–0103 | ADOPTED | CL-008 |
| R-V18 | ○○君, not ××君, is with Ｊ子 | s026:p0255–0263 | ADOPTED (P attribution error) | CL-007 |
| R-V19 | Y's Eve accounts do not contradict | s024:p0141; s033:p0093 | ADOPTED | §4.5; DX withdrawn |
| R-V20 | S's "partly cover" reading | as above | ADOPTED (S-012 cover clause rejected) | §4.5 |
| R-V21 | Ti's first blush precedes the script | s033:p0331–0332 | ADOPTED | I-5, §6 |
| R-V22 | Minimise-while-credited occurs in the main text | s035:p0057–0059 | ADOPTED (P was wrong) | §11 |
| R-V23 | The 「ちょうどいい」 anchor is hedged and self-glossed | s013:p0552–0555 | ADOPTED | §4.3 |
| R-V24 | S's s025 locators should be s026 | s025 is image-only | ADOPTED (S locator slip) | §5, §6 |
| R-V25 | S's "four" third-person passages are five | — | ADOPTED | CL-004 |
| R-V30 | 天然 is Yk's; 女の敵 is Ti's; banter | s023:p0039–0050 | ADOPTED | CL-004 |
| R-V31 | s030 shows embarrassed preoccupation, not "softening" | s030:p0009–0015, p0040 | ADOPTED | CL-004 |
| R-V34 | Incident timing: Tm/Tk's 2nd year; Sk then a 1st-year | s026:p0327; s027:p0075 | ADOPTED | §4.4, NSO |
| R-V35 | N learned Ti's grades from the 成績票; Sk confirmed | s013:p0060–0063, p0192, p0218 | ADOPTED | NSO |
| R-V36 | s039's date is not "after exams" | s039:p0045 | ADOPTED | NSO |
| R-V37 (add) | N's 「結構よく笑ってませんか？」 as counterevidence | s029:p0015 | ADOPTED | §4.2 |

### 10.2 Review new observations

| ID | finding | disposition |
|---|---|---|
| R-001 | Muffler daydream plant (s011:p0414) | ADOPTED (§3) |
| R-002 | s016 list answers N's futon suspicion; per-Kj facts on N | ADOPTED, hedged as "per Kj's list" (the list is hypothetical in form) |
| R-003 | Km's BL literacy; zine meant for Km, per N's inference | ADOPTED (§4.6). Whether Km knew N's role before the briefing is not established: N's briefing (p0103–0124) precedes her outburst |
| R-004 | Y's unprompted Eve answer | ADOPTED |
| R-005 | Ti's 結婚サギ theory | ADOPTED (CL-004). Yk's 「苦労するよ」 as self-reference: HYPOTHESIS, not adopted as a claim |
| R-006 | Tk's rewrite transposes Sk's motive | ADOPTED as INFERENCE |
| R-007 | Km's 第６話 centres a status rival | ADOPTED |
| R-008 | N's genre label for Y's story; ××君's seat gap | ADOPTED (the ××君–N echo is HYPOTHESIS) |
| R-009 | Ti marks her own name as unusual | ADOPTED as HYPOTHESIS |
| R-010 | Ti's 塾 consultation | ADOPTED |
| R-011 | N's perception vs Sk's self-report | ADOPTED |
| R-012 | The N–Tm comic thread | ADOPTED |
| R-013 | Main-text minimising | ADOPTED |
| R-014 | 桜井 prediction needs ⚠ | ADOPTED. The item is withdrawn from the U05 set and replaced (§11.3) |

### 10.3 Principal–specialist disagreements (review §4)

| # | issue | disposition |
|---|---|---|
| D1 | Whom Kj saw | S upheld → OPEN |
| D2 | Pen | P upheld → OPEN, error reading slightly favoured |
| D3 | 「間違えた」 | S upheld → UNRESOLVED |
| D4 | Y's Eve accounts | compatible; neither "contradiction" nor "cover" |
| D5 | Tk's response | S upheld (restraint) |
| D6 | 抜け駆け referent | S upheld on status |
| D7 | Ti's early 温水さん | S upheld; flagged, not used |
| D8 | Image coverage | recorded in §13 |
| D9 | s025/s026 locators | P correct |
| D10 | Karaoke dismissal | S's substitutability and transactional-thanks reading ADOPTED alongside the exclusion reading; N's dessert reading rejected as explanation |
| — | Voice of the chapter title's 私 | OPEN (Sk best fit per S; Ti possible) |

### 10.4 Specialist findings: conflicting or additional

| S-ID | finding | disposition |
|---|---|---|
| S-001 | Y's 「気になってる女友達」 (s011:p0021) as a probe | ADOPTED as HYPOTHESIS; teasing is sufficient |
| S-002 / S-058 | Face management drives Y's party moves | ADOPTED |
| S-003 | Km's annotated self-help book; referent of its 彼 unknown | ADOPTED; no identification |
| S-005 / S-046 | Leverage refusal; lip-biting cue; guilt motive (s013:p0352) | ADOPTED |
| S-006 | Crepe "permission" misfire | ADOPTED |
| S-008 | Ti's flip at Yk's entry: confidentiality / embarrassment / jealousy | ADOPTED → UNRESOLVED |
| S-009 | 遊ぶ ambiguity (s021:p0086) | ADOPTED |
| S-010 | OG garden-path | ADOPTED |
| S-012 | Substitutability insult | ADOPTED; cover clause REJECTED (R-V20) |
| S-013 | 手鞠 self-signature | ADOPTED as HYPOTHESIS |
| S-014 | 間違えた ambiguity | ADOPTED |
| S-016 | Paired pens "stronger" | REJECTED as tie-breaker (R-V17) |
| S-020 | Reliable reporter / unreliable interpreter | ADOPTED |
| S-040 | Gate scene: a real absence of help | ADOPTED |
| S-041 | Institutional risk drives acceptance | ADOPTED |
| S-042 / S-052 | Y and Yk license N's care | ADOPTED as a pattern (2 instances) |
| S-043 | 「妹」 daydream lowers resistance | ADOPTED; links to R-001 |
| S-044 / S-045 | Privacy limit; did Sk engineer the slip? | ADOPTED; engineering OPEN |
| S-047 | Fairness move reframes the problem | ADOPTED |
| S-048 | Shifting motives | ADOPTED with the R-V11 caveat |
| S-049 | Double-booking; broken promise to Km | ADOPTED |
| S-050 | Km's message to Tk, motive withheld | ADOPTED |
| S-055 | Tk's restraint decisions | ADOPTED |
| S-056 | Imitation method | ADOPTED as HYPOTHESIS |
| S-057 | Rivals for the muffler lie | ADOPTED |
| S-070–079 | Directed-relationship counterexamples | ADOPTED (§6, §9) |
| S-083 | Kj witness ambiguous | ADOPTED |
| S-090 | Chronology count | ADOPTED (§1) |
| S-091 | Ti's early 温水さん | ADOPTED as OPEN |
| S-095 | Y's arrival story vs sweat (BW:p0050–0051) | ADOPTED → UNRESOLVED |
| S-096 | N's withheld birthday purpose; 「偶然見つけてさ」 | ADOPTED |
| S-097 | BW care and the bento audit | ADOPTED |
| S-099 | 「夏休みぶり」; birthday now explicit | ADOPTED |
| S §1 | Sk's address shifts by function (少年 / 温水君 / 部長さん) | ADOPTED |

### 10.5 Principal claims withdrawn or narrowed at integration

- §2 "central attachment-loss" → "affective centre"; loss not established.
- Entering-expectation 17 scored PARTIAL.
- The DX item "Y's inconsistent Eve claims" is withdrawn.
- "Kj recognised Sk" is withdrawn as fact.
- 「jealousy-coded」 for Km's crepe question is relabelled EVALUATION. Her words concern what couples do.
- 「ただの幼馴染」 is no longer attributed to Tm.
- The ××君/○○君 attribution is corrected.

## 11. Prediction ledger

### 11.1 U04 entering expectations (CA-PRED-U04-01…22), corrected scores

LI = low-information: it would hold for almost any continuation. DS = discriminating: moderately specific and falsifiable.

| ID | expectation (short) | info | score | key evidence |
|---|---|---|---|---|
| 01 | Opens after early November | LI | HIT | s010:p0001 |
| 02 | ～N敗目～ ×4 + Intermissions + a full name in a title | DS | PARTIAL | No full name in any title |
| 03 | N as 部長 | LI | HIT | s011:p0410 |
| 04 | Council institutional demand / procedural role ⚠ | DS | HIT | s010; s015:p0455–0460 |
| 05 | Km 温水/お前, stammer, 玉木先輩 | DS | PARTIAL | お前 not attested; 玉木先輩 untested |
| 06 | Tk/Tm retired, 受験 ⚠ | LI | HIT | s024:p0023–0029 |
| 07 | Y diet comedy + an N↔Y food transfer whose ownership matters | DS | HIT | Y eats N's cake 「俺のケーキ勝手に食ってる」 (s011:p0373); yokan (s036:p0068). The Km crepe is not N↔Y and is not counted |
| 08 | Kj monitors; Kj–Y contact | LI | HIT | s019:p0227 |
| 09 | A 3rd-person section discloses what N lacks | LI | HIT | s027; s016 |
| 10 | N minimises while credited | DS | HIT | s035:p0057–0059; BW:p0188, p0196–0197 |
| 11 | Substitution habit with cost or pushback | DS | HIT | s021:p0105–0115; s026:p0201–0206 |
| 12 | N↔Y address unchanged | LI | HIT | — |
| 13 | V02 handkerchief and fake-boyfriend request unreferenced | LI | HIT | New handkerchief beats do not refer back |
| 14 | Hm uses 温水君 | LI | HIT | s019:p0013 |
| 15 | An embedded club text | LI | HIT | three texts |
| 16 | A plate caption used out of context | DS | MISS | All in context |
| 17 | Central loss = a female's unreciprocated attachment | DS | PARTIAL | Holds only on the HYPOTHESIS reading of Sk→Tk; the Sk→N leg is UNRESOLVED |
| 18 | Y's birthday referenced ⚠ | DS | HIT | BW:p0213 (the test is "any mention"; the main text is silent) |
| 19 | No pairing; new ambiguous N↔Y cues | LI | HIT | s033:p0102; s036 |
| 20 | Seasonal event structures a chapter ⚠ | LI (four alternatives) | HIT | Eve / 終業式 |
| 21 | N not shown learning of the enrolment act or photos | LI | HIT | — |
| 22 | BW comic, everyday, inconsequential | LI | HIT | — |

**Tally: 18 HIT · 3 PARTIAL · 1 MISS.**
- **Information-content note.**
  - 13 of the 18 HITs are LI.
  - Of the 9 DS items: 5 HIT (04, 07, 10, 11, 18), 3 PARTIAL, 1 MISS.
  - Twelve entering items restate U03 predictions. The carried U03 ledger below is therefore not additive.
- **What no item anticipated:**
  - the ナマモノ zine and the blackmail;
  - the Sk–Tm–Tk incident;
  - Ti's arc;
  - the Tk–Tm 幼馴染 fact;
  - Sk's imitation method.
- Latent-knowledge check (R §6.2): no entering item names unforeseeable content.

### 11.2 Carried CA-PRED-U03-15…29, scored at U04

| ID | score | evidence |
|---|---|---|
| U03-15 N as 部長 | HIT (LI) | s011:p0410 |
| U03-16 Km 温水; 部長 rare | HIT | zero Km 部長 tokens; お前 unattested |
| U03-17 Km 玉木先輩 for Tm | UNTESTED | no Km–Tm contact |
| U03-18 retired Tm/Tk + 受験 ⚠ | HIT | s024 |
| U03-19 council institutional role ⚠ | HIT | s010; s015 |
| U03-20 Ko as adviser | HIT | s011:p0120; s026:p0051 |
| U03-21 N↔Y address | HIT (LI) | — |
| U03-22 Y diet vs eating | HIT | s015:p0149 vs p0269 |
| U03-23 Kj monitors; Kj–Y contact | HIT | s019:p0227 |
| U03-24 ≥1 3rd-person section | HIT (LI) | five |
| U03-25 Hm 温水君 | HIT | s019:p0013 |
| U03-26 no pairing | HIT (LI) | s033:p0131 |
| U03-27 Y's birthday ⚠ | HIT | BW:p0213 (aligned with entering item 18) |
| U03-28 N not learning enrolment / photos | HIT (LI) | — |
| U03-29 Km わたし only under strain | PARTIAL | one token, in anger (s024:p0194); "strain" broadly fits, "distress" does not |

**Tally: 13 HIT · 1 PARTIAL · 1 UNTESTED** (overlapping with §11.1; not additive).

### 11.3 New predictions for U05

These are made from admitted text only. Each has a stated falsifier. ⚠ = a vague prior may sit nearby. LI = low-information, kept for continuity only.

| ID | expectation | falsified if | conf. |
|---|---|---|---|
| CA-PRED-U04-23 | The first dated or seasonal marker in U05 falls between 28 Dec and 31 Mar of the same school year | marker outside that window | High (LI) |
| CA-PRED-U04-24 | Km addresses N with zero 部長 tokens across U05 | any Km→N 部長 | Medium |
| CA-PRED-U04-25 | Y has zero あたし self-reference tokens | any Y あたし | High (LI) |
| CA-PRED-U04-26 | Ti, if present, still calls N 温水さん, never by given name; N uses 天愛星さん at least once | Ti uses 和彦 / 温水君, or N uses only 馬剃さん | Medium |
| CA-PRED-U04-27 | Ti refers to or addresses Tk with 先輩 / 月之木先輩 and never again with the bare full name 月之木古都 | any bare 月之木古都 from Ti | Medium |
| CA-PRED-U04-28 | Y gives N a replacement pen, or the pen is mentioned again (she promised: s036:p0099, p0103) | no pen mention | Medium-low |
| CA-PRED-U04-29 | Ti's muffler appears again as an object worn by or associated with N | no muffler mention | Medium-low |
| CA-PRED-U04-30 | N is not shown learning of the s027 kiss or Sk's 「なりたかった」 motive | a scene in which he is told or witnesses it | Medium |
| CA-PRED-U04-31 | The 共通テスト or an entrance exam for Tm/Tk is mentioned with a date or an outcome (cf. s027:p0248) ⚠ | no exam mention | Medium |
| CA-PRED-U04-32 | Yk's 「２年生になったら、色々と決めなきゃ」 thread is resumed in a scene with N (club, track or study choice) | no resumption | Medium-low |
| CA-PRED-U04-33 | A further instalment of Km's 『婚約破棄は高らかに！』 (第７話 or later) is embedded or quoted | none | Medium-low |
| CA-PRED-U04-34 | ≥2 third-person non-N sections, at least one disclosing information N lacks | fewer than 2 | Medium-high |
| CA-PRED-U04-35 | Km's hiragana わたし, if used, occurs in an angry or distressed utterance, never a calm one | a calm-context わたし | Medium-low |
| CA-PRED-U04-36 | Valentine's Day is referenced (planted by Ti's chocolate question, s030:p0031) ⚠ | no mention | Medium |
| CA-PRED-U04-37 | No romantic pairing for N is established | a pairing | Medium-high (LI) |

Withdrawn before issue: the earlier draft item "桜井 recurs in a council role" (R-014; latent risk).

## 12. Unit diagnostic register

| # | ID | tag | locator · anchor | what it tests |
|---|---|---|---|---|
| 1 | CA-DX-U04-01 | LITERARY | s027:p0000–0198; s029:p0039 「俺に知るすべはないが」 | Not crediting N with knowledge of the kiss or Sk's motive |
| 2 | CA-DX-U04-02 | ROMANCE-COMPETING | s027:p0170 「彼氏いるから──って、なんの話よ」 | Reading Tk's line as a comic, self-cancelled boundary inside restraint (p0104, p0184), not a staged refusal |
| 3 | CA-DX-U04-03 | ROMANCE-COMPETING | s033:p0124 → p0135 → p0146 | 「間違えた」 kept open; trigger and Ti turn noted |
| 4 | CA-DX-U04-04 | COUNTER-GENERALISATION | s033:p0030 「夏の合宿で見覚えがあります」 | Whom Kj saw is unnamed; the Tm comic reading is sustained |
| 5 | CA-DX-U04-05 | LITERARY | s011:p0414 → s033:p0330 → s036:p0111–0117 | Muffler plant, payoff and lie |
| 6 | CA-DX-U04-06 | LING-AMBIGUITY | s036:p0123 「抜け駆けは禁止だからね？」 vs s011:p0418 『…抜け駆けは禁止だよ』 | Medium (LINE vs speech); referent unstated |
| 7 | CA-DX-U04-07 | LING-AMBIGUITY | s033:p0301 「月之木さんの後輩として、あなたに…」 | Attachment of として; not Ti's self-positioning |
| 8 | CA-DX-U04-08 | LING-AMBIGUITY | s024:p0194 「わ、わたしも」 | Km わたし in anger; three-token base |
| 9 | CA-DX-U04-09 | LING-AMBIGUITY | s015:p0461 vs s011:p0426 (8 days twice) | Chronology inconsistency not used as evidence |
| 10 | CA-DX-U04-10 | SUBTLE-CHAR | s033:p0263 「実は…出たかったんだな」 | N's misreading of Y's exit (wink p0250) |
| 11 | CA-DX-U04-11 | SUBTLE-CHAR | s026:p0201–0206 | Yk's exclusion charged to N |
| 12 | CA-DX-U04-12 | SUBTLE-CHAR | s029:p0015 vs s027:p0111 | Sk's "cannot smile" is self-report; N perceives otherwise |
| 13 | CA-DX-U04-13 | SUBTLE-CHAR | s013:p0127 「温水が攻めなのは…解釈違い」 | Km's BL literacy (only prose basis for 「腐ってる」) |
| 14 | CA-DX-U04-14 | COUNTER-GENERALISATION | s024:p0141 「普通に家族と過ごす予定だけど」 | Y's Eve accounts are compatible; no "cover" |
| 15 | CA-DX-U04-15 | COUNTER-GENERALISATION | s026:p0261–0267 | ○○君 is with Ｊ子; ××君 brings the latte (attribution) |
| 16 | CA-DX-U04-16 | ORDINARY-LIFE | s019:p0302–0313, p0391–0395 | Ti's 塾 consultation and family-cost reasoning |
| 17 | CA-DX-U04-17 | ORDINARY-LIFE | s013:p0584; s015:p0002, p0031 | Food ownership: Km bites N's crepe; N finishes it |
| 18 | CA-DX-U04-18 | ORDINARY-LIFE | BW:p0182, p0188 | Y did not expect N to know her birthday; 「偶然見つけてさ」 minimises |
| 19 | CA-DX-U04-19 | LITERARY | s024:p0062; s027:p0225 | Narration's residual 「部長」 for Tm |
| 20 | CA-DX-U04-20 | SUBTLE-CHAR | s036:p0103 「じゃあ名前だけ直してもらうから！」 | Pen: error remedy vs paired-pen hypothesis |

## 13. Coverage and limitations

- **Principal (P).**
  - Read every line of V04 (s000–s049) and BW-V04 in order.
  - Viewed all 27 V04 images and both BW images.
  - Consulted `images.tsv` and `meta.json` for both units.
  - One context compaction occurred after reading. Writing relied on located notes plus re-checks.
  - At integration, re-checked every load-bearing disputed item against the reading copy: s011:p0412–0416; s013:p0125–0129, p0550–0556; s016:p0039; s023:p0023–0050; s024:p0139–0142; s026:p0255–0268, p0326–0328; s027:p0004–0007, p0102–0105, p0158–0172, p0182–0186; s030:p0009; s033:p0021–0038, p0055–0058, p0122–0126, p0299–0302, p0326–0334; s035:p0056–0060; s036:p0098–0104; BW:p0050–0056.
- **Specialist (S).**
  - Read all of V04 and BW-V04, with NEUTRAL_STATE only as entering state.
  - Viewed 15 images. Not viewed: 00001, 00002, 00004, 00006, 00019–00026 and the BW cover.
  - Some minor locators came from notes. A systematic s025→s026 slip was found and is corrected here.
- **Reviewer (R).**
  - Read P, S and NSO in full.
  - Read about 1,450 source lines directly, including five off-list stretches (~580 lines).
  - Viewed 8 images.
  - Unread ranges are listed in R §0. Claims located there rest on the records' anchors.
- **Shared limitations.**
  - Greyscale inline images prevent colour checks. The green/red muffler distinction rests on the prose.
  - Japanese pragmatic readings and glosses are the participants'.
  - All three participants declared general franchise familiarity. R and P each noted a faint sense that the volume belongs to council-adjacent characters, and recognition of 桜井's name. Nothing latent is used.
  - The U01/U02 unit records were not opened at U04. Earlier states are cited through U03 files.

## 14. Participants

| role | model | file | independence |
|---|---|---|---|
| Principal / integrator | Claude Opus 5.5 (`claude-opus-5-5`) | PRINCIPAL_RECORD.md; this record; NEUTRAL_STATE_OUT.md | Did not see S or R until integration |
| Specialist (Focus C) | Claude Opus 5.5 (`claude-opus-5-5`) | SPECIALIST_RECORD.md | Did not see P or ANALYTIC_STATE |
| Critical reviewer | Claude Opus 5.5 (`claude-opus-5-5`) | REVIEW.md | Did not author P or S; no contact with authors |
