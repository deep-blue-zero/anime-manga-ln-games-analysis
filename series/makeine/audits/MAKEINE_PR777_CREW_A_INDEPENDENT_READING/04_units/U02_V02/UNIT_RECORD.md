# CA U02 (V02 + BW-V02): UNIT RECORD (accepted Crew-A observation record)

Crew A, unit U02. Integrated by the unit principal from three inputs:
- `PRINCIPAL_RECORD.md` (P);
- `SPECIALIST_RECORD.md` (S);
- `REVIEW.md` (R, with verdicts RV-NN).

Every load-bearing item that the review revised, rejected or left unresolved was re-checked against `02_reading/V02` and `02_reading/BW-V02`, or against the image, before disposition (§10). CA identifiers carry no canonical authority.

Claim IDs are kept from their source:
- `CA-CL-U02-NNN` (principal);
- `CA-CL-U02-S-NNN` (specialist);
- `CA-CL-U02-R-NNN` (reviewer).

Locators: `V02:sNNN:pNNNN`. A bare `sNNN:pNNNN` means V02. `BW:` means BW-V02.

Abbreviations: N 温水和彦 · Y 八奈見杏菜 · Yk 焼塩檸檬 · Km 小鞠知花 · Kj 温水佳樹 · Tk 月之木古都 · Tm 玉木慎太郎 · Sk 志喜屋夢子 · H 袴田草介 · Hm 姫宮華恋 · Ay 綾野光希 · As 朝雲千早 · Gm Lemon's grandmother · Gon 権藤アサミ.

## 1. Unit identity and source boundary

**Source witnesses.** The container SHA-256 values are supplied by the coordinator. They were not recomputed inside CA/, because the containers are outside the barrier.

| witness | container SHA-256 (coordinator) | extraction `normalized_text_sha256` (`01_extraction/*/meta.json`) | notes |
|---|---|---|---|
| V02 『負けヒロインが多すぎる！２』 (Gagaga, 小学館) | `fc9da80500b676cf3bd276b3442f9442852a646caaab89b7568689a4628f44f8` | `33aff873…cee777` | 52 spine items; 31 images; 112,266 chars; e-book 2021-11-18; base text 2021-11-23 初版第１刷; ISBN978-4-09-453041-4 (s040) |
| BW-V02 BOOK☆WALKER 購入特典 SS 「褐色娘、夜明けを走る」 | `90e733026f769ce62d5d908d1004183589154724bd1aea83fdbff6d1bfe177ab` | `a91ef127…9daf81` | 3 spine items; 2 images; 発行 2021-11-18 (colophon image) |

**Admitted components.**

| locator | component | status |
|---|---|---|
| s000–s009 | cover, title page, colour plates `00001`–`00005`, contents, mono frontispiece `00006`, character page `00007` | front matter. Plates and character-page epithets are **paratext** |
| s010 | untitled cold open (8月後半) | narrative, 1st-person N |
| s011–s021 | ～１敗目～ 八奈見杏菜は匂わせたい | narrative, 1st-person N |
| s022 | Intermission 「いざとなると違うんです」 | 3rd person, Kj-focal |
| s023–s027 | ～２敗目～ 朝雲千早は惑わせる | 1st-person N |
| s028–s032 | ～３敗目～ 振られたことのない者だけが負けヒロインに石を投げなさい | 1st-person N |
| s033 | Intermission 「東海旅客鉄道　飯田線本長篠駅」 | 3rd person; Yk-focal, with Gm's perspective at p0010–0012 |
| s034–s035 | ～４敗目～ 焼塩檸檬は口を開いた | mixed: 1st-person N (p0001–0092, p0275–0378); **3rd-person Yk-focal (p0094–0273)**; N-absent extradiegetic close (p0379–0392) |
| s036 | エピローグ ハッピーエンドの向こう側 | 1st-person N |
| s037 | あとがき | authorial paratext |
| s038 | 「俺の妹は正直○○かもしれない」 | 1st-person N; set on the return day from 新城 (s038:p0001) |
| s039–s040 | author profile; colophon | paratext |
| BW s001 | 「褐色娘、夜明けを走る」 | 1st-person N |

**Exclusions.**
- s041–s051 (`00020`–`00030`) are post-colophon Gagaga advertising: ガ報, line-ups, the prize call, reader Q&A. They include a Makeine 「おすすめマケイン診断チャート」 (`00026`) and a V02 advertisement whose tagline reads 「焼塩檸檬、まさかの"奪い愛"──!?」 (`00020`). They are classified as paratext and are **not evidence**.
- The page numbers on the illustrated contents (`00005`) are print-edition numbers, not locators.
- The two gaiji images are inline characters, not illustrations: `00013` = 𠮟 (s023:p0044; s036:p0167) and `00019` = 痩 (s036:p0181).

**Entering state.**
- `05_cumulative/NEUTRAL_STATE.md` (U01);
- `05_cumulative/ANALYTIC_STATE.md` (U01);
- `04_units/U01_V01/UNIT_RECORD.md`.

U01 locators cited below as earlier states are prefixed `V01:`.

---

## 2. Narrative orientation

V02 runs from 「８月後半」 (s010) to the first day of term (s036:p0001). Its causal spine is Yk's undeclared love for Ay, who is dating As.

**Opening in ordinary life.**
- Y arrives at N's house with sōmen; her father's July pay came as sōmen (s011:p0042, per Y).
- Kj carries out the interview she announced in V01 (s011:p0082).
- The student council requires summer activity reports, and the club decides on a 部誌 (s013:p0089–0107).

**Small observations that set up the case.**
- Km runs with Yk at dawn, and has seen Yk in town with someone (s017:p0059–0086). BW-V02 shows one of those runs.
- Yk primps in the club room (s019:p0030–0037).
- From a café, Y and N see Yk with Ay (s019:p0238–0258).

**Investigation.**
- As appears in disguise with a GPS device. She says she trusts both, wants to "see the facts", and is ready to step aside (s021:p0101–0149).
- Y joins "as Yk's friend", and N follows (p0161–0175).
- At the market N confronts Ay and learns that Ay had been asking Yk for 恋愛相談 about As.
- To keep As's surveillance secret and avoid becoming the cause of a break-up (s025:p0109–0111, p0134), N claims he was consulting As about a crush. Ay concludes the crush is in the literature club, and N lets it stand (p0132–0135).
- Ay organises a group outing to pair N with Y.

**The slip and its aftermath.**
- At the planetarium Yk refuses to be paired with Ay and blurts 「あたしの惚れた男なんだから」 (s027:p0161). She runs.
- As stops Ay from following (p0186–0195). N goes, and finds Yk at a bus stop. She tells a fairy tale and goes home (p0215–0276).
- Three days of silence follow. At midnight As comes to N's gate and offers to break up. N refuses on Yk's behalf (p0323–0338). He also refuses the GPS unit she offers and makes her promise not to use it (p0352–0354).
- Tk, asked by the girls' track captain and with Yk's mother informed (s030:p0105), drives the club to 新城, where Yk is staying with her grandmother.

**新城 trip.**
- Detours; Y throws stones at N (the 3敗目 title); Yk pulls Y into a river.
- An overnight stay, with sushi.
- At midnight Y gives N a glimpse of the wish 「取っちゃえばいいんだよ」 and concedes it is wrong (s030:p0514–0516).
- N decides to walk out (p0521–0525). Y tells him where Yk goes to think.
- At the shrine Yk confesses that she wanted to look cute for Ay, and once hoped the couple would split (p0643–0662). She promises to talk to Ay and As and asks N to come as a lookout (s032:p0056–0070).

**Resolution.**
- Yk meets As alone on the train home (s033).
- The next night, N walks Yk to their old elementary school (s034:p0001).
- In third person: Yk names Ay's past love for her, he does not deny it, and she lets him go (s034:p0216–0263).
- Ay and N declare themselves friends. N pushes Ay to walk Yk home. Her 「最初で最後のわがまま」 is withheld (p0388–0392).

**Epilogue.**
- Yk and As are friends (チハちゃん / 檸檬さん).
- Y's Instagram 匂わせ has trapped her into producing a boyfriend, and she asks N to arrange to borrow Ay.
- N closes with 「……八奈見さん、彼氏作ったら？」 (s036:p0282).

---

## 3. Consequential literary observations

**CA-CL-U02-002 (OBSERVATION; revised per RV-01). The narration leaves N inside a main chapter.** This is a change against V01, where the main chapters never left N's perception (V01 CL-002) and third-person sections were labelled Intermissions (CL-003). V02 keeps two labelled third-person Intermissions (s022 Kj-focal; s033 Yk-focal). But 4敗目 also contains an unlabelled third-person, Yk-focal section, marked off by ◇ at p0093 and p0274 and opening 「檸檬の記憶」 (s034:p0094).
- In that section the narration names its people 檸檬 / 光希 (光希 at p0207, p0218, p0269), not N's 焼塩 / 綾野.
- It does **not** clearly enter Ay. 「朝雲千早に対する自分の気持ち。そして檸檬に対する自分の気持ち」 (p0226) follows his spoken line (p0224). At p0269 the narrator must guess his mind: 「幕引きは自分の役目だと思ったのだろう」. So p0223–0226 is best read as narratorial paraphrase of Ay's speech.
- The close (p0379–0392) is **N-absent, not narrator-absent**: N went home at p0378, and extradiegetic narration continues. Its final sentence turns the chapter title into a line and uses the merged full name: 「そして焼塩檸檬は口を開いた」 (p0392).
- **CA-CL-U02-S-011 (adopted; RV-02).** Claims about Yk's and Gm's interiors in s033 and s034 rest on extradiegetic narration, not on N's appraisal. They carry a different status from N's labels:
  - 「祖母の贔屓目」 (s033:p0012);
  - the suppressed 「──たとえ、あなたの傍にいられなくても」 (s034:p0232);
  - 「これは気付いた瞬間に終わった恋だ」 (p0234).
- INFERENCE: the volume gives the decisive scene to the "loser heroine" and removes the narrator who calls himself 背景キャラ (s027:p0212).

**CA-CL-U02-003 (OBSERVATION; revised per RV-10). Withholding is graded by audience.**
1. *Withheld from everyone.* The わがまま (s034:p0388). The narration says only 「彼女が欲しいのは二人だけの小さな秘密」 (p0391).
   - Illustration `00018`, placed right after p0392, shows Yk on a night residential street leading by the fingers a hand whose owner is off-panel.
   - It is consistent with the walk home Ay offers (p0368), which N frames as 「秘密」 (p0377). It does not establish what the わがまま was.
   - **CA-CL-U02-S-050 (adopted)**: any claim that the わがまま *was* hand-holding is HYPOTHESIS from placement.
2. *Withheld from N, given to the reader.*
   - The school-ground exchange (s034:p0094–0273).
   - As throwing something away at 本長篠 and saying she had broken her promise to N 「最後に一回だけ」, 「温水さんには秘密に」 (s033:p0055–0061). The object is not named.
   - In the epilogue N asks whether she tracked Yk (s036:p0052) and gets a battery riddle (p0054–0059). This is dramatic irony in the reader's favour, as in V01 CL-004.
3. *Withheld by N from characters.*
   - Yk's tears (s032:p0001–0009).
   - That As already knew of the meetings (「それを言うのは俺じゃない」 s032:p0060).
   - The outcome, from Y until she asks (s036:p0159–0162).
4. *Disclosed out of order.* Yk polishing her lemon clip and changing in the club room (s019:p0030–0037) is explained about 40,000 characters later (「可愛く見られたいって、思っちゃったの」; spare uniform, s030:p0643–0647) (RV-39).

**CA-CL-U02-004 (INFERENCE; authorial patterning; extends V01 CL-023; RV-27 UNRESOLVED item kept open). Embedded texts rhyme with the plot.**
- Km's 『婚約破棄は高らかに！』 (s017:p0013–0050) has a villainess who *wants* the broken engagement and is thwarted by a too-kind prince. Compare As's 身を引く覚悟 (s021:p0149), later called 「口だけ」 (s027:p0306).
- Yk's oral fairy tale (s027:p0255–0263): a running girl is taught 礼儀作法 and ダンス by a reading prince until she reaches the castle, 「めでたしめでたし」. The 3rd-person section gives the literal referent: Ay coached her into Tsuwabuki by 推薦 (s034:p0159–0178).
- **CA-CL-U02-R-001 (adopted; replaces P's "self-exclusion").** Yk's 絵日記 shows 「車に乗った５人の男女」 heading for a castle bearing (perhaps) the Tsuwabuki crest (s036:p0206). Four people drove (s028:p0005–0006), and Yk went home by train (s033). N remarks 「焼塩は車に乗ってなかったはずだけど……」 (s036:p0207). So the drawing **includes** Yk where reality did not.
  - INFERENCE: it rewrites the fairy tale, reaching the castle with the club rather than with the prince.
  - Rival: carelessness; N shrugs at p0208.
- Y's 『君におはよう』 (s036:p0211–0237): a girl at a convenience store fails to greet ○○君 at a crossing.
  - HYPOTHESIS: an echo of her lost morning routine with H (V01:s023:p0194).
  - Rival: food comedy, which is how she frames it (「実際に食べた甲斐があった」 p0241).
- Tk's 『眠れる森の文士たち』 (s028:p0013–0107) is either (a) a rhyme only with her own BL appetite (P), or (b) a rhyme through its lie/噓 skill and its interrogation about an absent third party (p0100, p0107) (R). **UNRESOLVED** (RV-27).
- **CA-CL-U02-R-016 (adopted).** Tk's story carries the same header as Km's (「文芸部活動報告　～夏報」 s028:p0013). Tm had rejected the first version (s027:p0362), and it was printed by "guerrilla" means (s036:p0202). This is a club-politics thread.

**CA-CL-U02-005 (INFERENCE). The 悪い子 motif is spread across three women and the narrator licenses it.**
- Y: 「檸檬ちゃんを私みたいな悪い子にしてこよっか」 (s030:p0534). N's internal reply: 「悪い子はもう間に合っている」 (p0536).
- Yk: 「あたし……あたし、悪い子だ」 (s030:p0662).
- N's anonymous story about a 「女友達」, who is Y. Yk calls her 「悪い女じゃん！」, and N thanks her in thought: 「ありがとう、悪い女」 (s032:p0022, p0032).
- N on the escort: 「誰だって少しだけ悪い子でいいはずだ」 (s034:p0375).
- As: 「私こう見えて悪い子なんです」 / N: 「……もう知ってる」 (s036:p0067–0068).
- Counter-term: 「いい子の八奈見ちゃん」 / 「お帰り、いい子の八奈見さん」 (s030:p0503–0504).

The label shifts between two meanings: a wish that would harm a friend (Y, Yk), and a small sanctioned transgression (the escort; As's last broken promise).

**CA-CL-U02-007 (INFERENCE). The genre frame is tested on the girl who never confessed.** The afterword states this aim (s037:p0003); that is authorial paratext.
- **CA-CL-U02-S-008 (adopted; NARRATOR_PRESENTATION).** N assigns genre roles:
  - 正統派負けヒロイン (s011:p0009);
  - 勝ちヒロイン (s023:p0202);
  - 鈍感主人公 (s027:p0171; s036:p0093);
  - himself as 背景キャラ (s027:p0212).
- The text tests the roles. Ay blushes (「最終巻か」 s027:p0174). N runs after Yk though 「背景キャラの出番じゃない。だけど焼塩には、追いかけてくれる主人公はいないのだ」 (p0212–0213).
- The resolution is acknowledgement, not reversal (s034:p0216–0234).
- The epilogue title answers Yk's 「物語はね、いつだってめでたしめでたしで終わりなの」 (s027:p0267).
- **CA-CL-U02-S-009 (adopted, INFERENCE).** Game and genre metaphors (好感度リセット s013:p0042; フラグ…差分画像回収 s027:p0308) stand in for feeling vocabulary, and they drop out at the peaks (s027:p0203–0213; s030:p0554; s032:p0001–0002).

**CA-CL-U02-006 (OBSERVATION). Comic devices.**
- *Split tsukkomi* continues (V01 CL-019): spoken 「まあそんなとこだよ」 against thought 「それって本棚のラノベの登場人物は含まないよな」 (s025:p0133–0135).
- *Pseudo-rational food logic* (S humour H1): pear season (s013:p0017–0018); carb theory (s028:p0116–0133); diet arithmetic (s036:p0176–0191).
- *Coded BL taxonomy* (左/右) applied to souvenirs (s030:p0003–0048) and later to boys (s036:p0144).
- *Number gags*: 「末端価格３０万円分」 (s011:p0045); 「一年ぶり十五回目」 (s028:p0127).
- *Innuendo* in narration only (s015:p0007; s030:p0328, p0337).
- **CA-CL-U02-S-028 (adopted; RV-33).** A humour beat follows each climax rather than sitting inside it:
  - 「猫でも飼い始めた？」 (s032:p0038);
  - the ニャル子 alibi (s034:p0279).

**CA-CL-U02-008 (OBSERVATION). Pacing and juxtaposition.**
- *Countdown.* 「夏休みもあと四日」 (s027:p0285); 「明日が夏休み最終日」 (s034:p0029); 「あの夜から二日後」 (s036:p0001). Three days of silence pass in one paragraph (s027:p0282–0285).
- *Juxtaposition.* The sharpest one is made explicit by N. Y's 「取っちゃえばいいんだよ」 (s030:p0514) is recalled (p0657) when Yk says 「もしこのまま二人が別れたら」 (p0654).
- *Bonus placement.* The bonus s038 comes after the afterword, but the afterword places it after 3敗目 (s037:p0017–0018).

**CA-CL-U02-001 (OBSERVATION; revised per RV-13, RV-15). Prose–illustration relation.**
- In V01 four colour-plate captions quoted dialogue (V01 CL-001). In V02 only Kj's plate (`00003`) carries a quoted caption, compressed from s019:p0063.
- `00003`: the plate's costume is the denim overall dress from s010:p0012; the prose of the pancake morning has an apron (s019:p0054). The pale peeled fruit crescents are **compatible** with the prose's 白桃のコンポート; P's "apples" is withdrawn. The plate matches the prose's 粉砂糖 and ミントの葉 (p0064).
- `00002` (浮気調査) is a composite. All three figures wear Tsuwabuki summer uniform, whereas in the prose Y's disguise is her middle-school sailor uniform and As wears a dress with 冷えピタ and mirror shades (s023:p0013–0023, p0052–0053).
- `00004` stages a bath the prose only reports (s030:p0211–0247).
- Other mono discrepancies:
  - `00008`: Kj pouts with a puff mark; the prose has 子犬のように目を輝かせ (s011:p0080) (RV-14).
  - `00012`: sunglasses on As's forehead; the prose has them lowered (s019:p0299).
  - `00014`: no 冷えピタ or mirror shades.
  - `00015`: Y blushing and pouting; the prose has 能面のような表情 (s025:p0213).
  - `00017`: the top panel shows a buttoned collared shirt; the prose has a T-shirt (s030:p0573). The bottom bench panel shows a gap, with the left figure's hands raised to her face. It probably compresses p0582–0586 and the crying at p0663–0666; UNRESOLVED (RV-12).
  - `00018`: a T-shirt, where the prose has ランニングシャツ (s034:p0020).
- `00016`: Km's hand rests on Tk's waist mid-argument (s028:p0145–s030:p0048).
- INFERENCE: the colour plates are a trailer, not documentary. No illustration establishes a private motive.

---

## 4. Character observations

Rule: any claim of *change* cites the located earlier state (`V01:`). Otherwise the claim describes V02 only.

### 4.1 温水和彦 (N)

- **CA-CL-U02-009 (OBSERVATION + HYPOTHESIS; revised per RV-17, RV-18, RV-35). Initiative persists and is increasingly self-generated.**
  - *Earlier state:* new willingness to initiate (V01:s033:p0243–0257; s035:p0213). He "needs Yk's prod and Y's presence to act"; durability UNRESOLVED (U01 open Q8).
  - *V02 interventions:*
    - he joins the investigation (「自然と口が動いた」 s021:p0174–0175);
    - he chases Yk (s027:p0207);
    - he refuses As's break-up and takes Yk's case without a plan (s027:p0323–0351, incl. 「もう少しだけ責任を取らなくちゃいけない」 p0331);
    - he resolves to walk out to find Yk (「自分の気持ちもボンヤリと定まってくる」 s030:p0524–0525) **before** Y names the shrine (p0527–0529);
    - he arranges the escort: 「考えるより先に動くと決めた」 (s034:p0345).
  - **CA-CL-U02-S-040 (adopted).** He then minimises these acts: 「俺たちは見てることしかできません」 (s032:p0128); 「俺たちは最後まで外野の立場だ」 (s036:p0169). The gap between self-label and conduct is a finding.
  - Remaining external prompts: Y's 「温水君はどうする？」 (s021:p0172); her shaking him (s027:p0199); Tk's organisation of the trip.
  - *Status:* persistence across two volumes is OBSERVED. Self-generation is HYPOTHESIS, now favoured.
- **CA-CL-U02-010 (NARRATOR_PRESENTATION; wording corrected per R §5.1). Motive self-audit.** In narrated thought, not speech:
  - 「その先にハッピーエンドがあるなんて、そんな期待が心の隅に少しだけ……あった」 / 「甘えた妄想だ」 (s027:p0204–0206);
  - 「俺は焼塩が見つからないことを半ば祈っていた」 and 「希望の灯を消しに来た執行人」 (p0230–0234).
  - **CA-CL-U02-S-010 (adopted).** N attributes a hope to Yk (「あいつの中に…希望があったに違いない」 p0232) that she never states. His own hope (p0205) is its likely source.
  - Compare V01, where loneliness surfaced through denial (CL-025). Here the narrator indicts himself explicitly, and he remains the only authority for the indictment.
- **CA-CL-U02-R-009 (adopted).** N's apology 「ごめん、焼塩」 / 「結構大人だよな」 (s027:p0061–0063) rests on his own inference that she had 「折り合いをつけている」 (p0057). That inference is falsified at p0161, so a narratorial misreading became a speech act.
- **CA-CL-U02-011 (revised per RV-22, RV-23). Discretion is selective and sometimes careless, not a stable trait.**
  - He guards confidences: Yk's tears; As's knowledge (s032:p0060); the outcome, from Y (s036:p0162, 「他人に無闇に話せないだろ」).
  - He breaches Ay's disclosure **inadvertently**: 「え？　あいつら、キスはもう済ませてるんだろ？」 (s030:p0624), then 「しまった。そこまでは知らなかったのか」 (p0629).
  - His 「女友達」 story (s032:p0014–0032) is his own appraisal of Y (「俺の見立てだと」 p0019), framed positively (p0024). It does not quote her words. "Characterisation of an absent friend", not "breach".
- **CA-CL-U02-S-001 (adopted). Self-reference varies with status.**
  - 俺 with peers and family.
  - 自分 with strangers and adults: 「自分は」 to the library girl (s015:p0036); to Gm (s030:p0377, p0405).
  - お兄ちゃん to Kj (s021:p0073).
  - This is a politeness marker, not a character change.
- **Gaze and conduct (OBSERVATION; continues V01 §4.1).**
  - Narration leers: Yk's body (BW:s001:p0024–0025); Sk's 「俺好みな要素」 (s013:p0207); As's smell (s025:p0001); Y's 胸回り via the T-shirt (s032:p0118). He "cools down" by thinking of Kj (p0120).
  - Conduct protects: he averts his eyes (s019:p0016); he picks up Yk's sock through a handkerchief (p0044).
  - Km names the gaze: 「視線が、いやらしい」 (BW:s001:p0029); 「先輩にまで、セクハラ」 (s032:p0131).
- **CA-CL-U02-R-010 / R-014 (adopted).**
  - He enjoys the detour: 「正直、俺も満喫している」 (s030:p0071).
  - After Ay's のろけ, 「八奈見の気持ちが少し分かった気がする」 (s036:p0099) puts N briefly in Y's position as audience to a happy couple.
- **Self-model on romance (SELF_REPORT, mixed).**
  - 「付き合うイメージが全く出来ない」 (s023:p0201).
  - 「最近下手に人付き合いが増えた分、かえって恋愛が縁遠く思えてくる」 (p0203).
  - 「スマホ画面から出てこないくらいが丁度いい」 (s036:p0106).
  - Against these: 「ラノベで見たような展開に正直ちょっと心惹かれる」 (s036:p0266–0268); 「モテ期」 (BW:s001:p0076).
- **Friendship epistemics.**
  - 「意思疎通のプロセスを経てない」 (s034:p0308).
  - He recalls V01's "already friends" as 「わりと衝撃的な事件」 (p0310; cf. V01:s037).
  - Ay replays it: 「俺と温水もいつの間にか友達になってただろ」 → 「え、俺たち友達なんだ」 → 「ふつつか者ですが」 (p0319–0325); 「前回はプロポーズをする側で、今回はされる側だ」 (p0328).
- **CA-CL-U02-R-006 (adopted). His ethic has two sources.**
  - 「別に全てを解決する必要はない」 (s030:p0347) echoes Tk's 「何でもすぐに解決を急ぐのは君の悪い癖」 (p0222).
  - 「八奈見の言葉を借りれば」 (p0348) explicitly takes up Y's s023:p0130 norm.

### 4.2 八奈見杏菜 (Y)

- **CA-CL-U02-012 (SELF_REPORT vs OBSERVATION; RV-32 confirmed). Continuing attachment to H.**
  - *Earlier state:* declared continuing love (V01 CL-011; V01:s035:p0004).
  - *Self-reports of resolution:*
    - 「一学期の私じゃない」 (s013:p0174);
    - 「感謝しかないかな」 (p0182), supported by a self-help book (p0185);
    - 「当分彼氏とかいいかな」 (s019:p0222).
  - *Observed:*
    - 「……世界なんて滅べばいい」 after the 同窓会 (s019:p0146);
    - the couple's 「シットリ期」 catalogue (p0158–0162);
    - 「浮気だよ？」 for a hypothetical solo outing with H (p0258);
    - the Karen-shadow monologue, needing primes to escape (s030:p0466–0480).
  - Rival readings: performed resolution, or honest transition with relapses at contact points. Both stay live.
  - **CA-CL-U02-S-047 (adopted).** The 「一学期の私じゃない」 speech is a temporary state. It collapses the next day.
  - Her own later framing, 「八奈見また彼氏に振られたのか」 (s036:p0254), is flagged by N as inaccurate (p0255–0256).
- **CA-CL-U02-013 (OBSERVATION + INFERENCE). Moral agency.**
  - She commits first: 「私、檸檬ちゃんの友達だから彼女の味方だよ？」 (s021:p0166).
  - Protection and correction: 「守ってあげられるのも、𠮟ってあげられるのも。私たちだけでしょ？」 (s023:p0044).
  - Stated motive: 「檸檬ちゃん一人が悪者にされちゃうのが嫌だから」 (s030:p0457).
  - Restraint: 「良くないこと言っちゃいそうで」 (p0455).
  - At midnight she shows N 「今まで俺に見せたことのない顔」 (p0511) while saying 「取っちゃえばいいんだよ」 (p0514). She then concedes: 「納得は出来ないけど、それが正しいのは私にも分かるよ」 (p0516).
  - Her critique of As is principled (「中途半端に二人の仲を試そうとするのは違う」 p0464) and coloured by her own history, which she links to Hm (p0466).
- **CA-CL-U02-S-039 (adopted).** "Self-absorbed and food-driven" fails on the above. The counter-counter also stands: she forgot the trip's purpose (s030:p0095) and threw stones over a photo (p0163). Both dispositions coexist.
- **CA-CL-U02-R-007 (adopted).** She read N's acceptance of the planetarium as romantic strategy (「温水君もそのつもりだったんだ…男の子だね」; 「プラネタリウムのギャップで攻める」 s027:p0104–0113). She wanted romantic *atmosphere* from the outing (「ロマンティック成分」 p0125; 気合の入った格好 p0005–0007). This is consistent with her having heard of N's "crush" (s025:p0164–0166). The object is the occasion, not N.
- **Appetite and a new weight strand (OBSERVATION).**
  - Appetite: curry seconds (s011:p0060); 鮎 (s023:p0049); 五平餅 negotiation (s028:p0133–0140); sushi, 「完封勝利」 (s030:p0426); three toasts (s032:p0092); two おぐら sandwiches (s036:p0160, p0188).
  - **CA-CL-U02-S-029 (adopted).** Counterexamples: she orders only cream soda while venting (s019:p0169). She claims little breakfast (s032:p0091), which the narration contradicts (p0092).
  - *New in V02* (a topic, not evidence of change in her):
    - 「太ってないですけど!?」 (s019:p0177); 「太ってません」 (s028:p0127);
    - Yk's 「思ったより重──」 (s030:p0234); the clothing-size secret (p0244–0245; s032:p0110–0115);
    - the diet syllogism (s036:p0176–0191).
- **Social facts.**
  - Middle-school boys contacted her after the 同窓会; she fears seeming 「チョロそう」 (s019:p0214–0228).
  - 「友達みんな彼氏いるしね」 (s025:p0178).
  - LINE name Yana-Chan (s019:p0102).
  - **She did not know N's given name** (「私、知らなかったのに」 s021:p0079; S-003).

### 4.3 焼塩檸檬 (Yk)

- **CA-CL-U02-014 (SELF_REPORT + OBSERVATION; with counter-pattern per RV-25, R-005).**
  - *Earlier state:* coping was "two observations one day apart", not a trait (V01 CL-012).
  - *V02 self-report:* 「ごめん、あたしの悪い癖だよね。テンパるとすぐ逃げ出しちゃってさ」 (s030:p0590).
  - *Corroborated flight:* the planetarium (s027:p0180); the bus (p0270); no replies and skipped track (p0282).
  - *Located counter-pattern (self-management):*
    - she asks N to be her 見張り役 (「誰か見張ってくれてないと逃げ出しちゃうかもしんないの」 s032:p0068–0070);
    - she abandons her plan to stay 「始業式の前日まで」 (s030:p0343), returns the next day and arranges the talks herself (s032:p0056–0063; s033).
  - The epilogue's 「勝手に走り出そうとして𠮟られている」 (s036:p0167) means starting to run ahead at warm-up. It is **not** flight evidence (RV-24).
- **CA-CL-U02-R-008 (adopted; qualifies P). Supporter role enacted, then broken.**
  - She enacts the 応援団 role: 「今日は二人をできるだけ一緒にしたげるの」 (s027:p0048); steering at p0145–0150.
  - Self-image and conduct coexist until the slip (p0161).
  - The concealed side: primping (s019:p0030–0037), explained at s030:p0643–0647.
  - N's 「とっくに自分の気持ちに折り合いをつけている」 (s027:p0057) is narrator inference, falsified.
- **History (3rd-person narration; Ay's lines are his speech).**
  - She has known Ay since 小2 (s034:p0130–0137).
  - Ay retold book plots, and lied that Harry marries Hermione (p0150–0151).
  - The 推薦 strategy, including researching teachers' birthdays (p0159–0176).
  - Her pride: 「誰にも言えないけど自慢だった」 (p0183–0184). This shared secret prefigures 「二人だけの小さな秘密」 (p0391).
  - Track captain in middle school on his advice (p0178).
  - Her family of scholars and lawyers: Ay recalls her words (p0190) and she confirms (p0191).
  - Her goal: 「光希と一緒の学校に行きたかったの」 (p0195).
- **CA-CL-U02-S-046 (adopted).** "Carefree simpleton" fails:
  - N's 「結構大人だよな」 (s027:p0063);
  - the fairy-tale self-narration;
  - the shrine self-analysis (s030:p0641–0662).
  - Counter-counter: homework, the book report, the trespass gags (s027:p0066–0073; s034:p0030, p0077). The contrast is sharpened by Gm's professorship (s030:p0287).
- **Generosity and ease.**
  - Premium sushi to Km (s030:p0332–0336).
  - 「靴もくれたし」 and carrying Km (per Km s017:p0074; enacted BW:s001:p0069–0070).
  - She lends N a T-shirt (s032:p0104–0107).
  - She holds N's arm to read his watch (s034:p0043).
- **Closure.** The romantic hope is closed: 「気付いた瞬間に終わった恋」 (s034:p0234); 「好きだよ、光希」 (p0381). The affective aftermath is left open: the withheld わがまま; 「少しだけ休んだら、いつもの元気なあたしに戻るから」 (p0273). The epilogue shows recovery (s036:p0071–0086) and the self-inclusive 絵日記 (R-001).

### 4.4 小鞠知花 (Km)

- **Address and channels.**
  - Address: 温水 / お前 (「……お、お前、適当に言ってる、だろ」 s017:p0079).
  - Stutter throughout.
  - **CA-CL-U02-S-005 (adopted).** Her phone text is fluent and bossy (『ずいぶん早いな。時間まで本でも読んで待ってろ』 s013:p0039). Continues V01 CL-017.
- **Change, located.** *Earlier state:* she rated N's chapter lowest and promised to re-rate (V01:s031:p0104–0111). *V02:* encouragement as a peer, 「好きなモノ、書くのが一番。ぬ、温水も今のまま、頑張れ」 (s017:p0008). Critic → peer-encourager.
- **Competence.** 日間総合8位 under the pen name 久遠ウサギ (s015:p0071–0072); 3,000+ points (s017:p0001).
- **Perception.**
  - 「最近……ま、街中で焼塩が、だ、誰かと一緒のとこ」 (s017:p0086), not followed up.
  - She speculates that Yk has siblings (p0083). N's uncertain recall: 「妹がいるとか、前に言ってた気がする」 (p0085; R-011). This is not a fact about Yk.
  - Per N, 「小鞠も多分前から気付いてた」 (s030:p0609; N's inference).
- Easy BL disputation with Tk (s030:p0014–0048). Repartee token 「し、死ね」 (s017:p0072; BW:s001:p0040).
- **CA-CL-U02-S-045** restates the U01 analytic state ("timidity situational"). Confirmed, not new.
- **CA-CL-U02-S-037 (adopted).** In V02 she has low-stakes, reciprocal ordinary-life relationships, not a crisis arc.
- **New facts (BW).** Class 1-A (『１‐Ａ　小鞠』 BW:s001:p0006; S-049). A younger brother and sister, 「チビスケ」 (p0033–0038). Goldfish in a 火鉢 (p0026).

### 4.5 温水佳樹 (Kj)

- **The interview is carried out.** *Earlier state:* 「佳樹が責任持って面接しないと」 (V01:s023:p0055).
  - V02: paper and recorder (s011:p0082–0083); 「お兄様との馴れ初め」 (s013:p0001).
  - She later apologises to Y (s021:p0058).
  - **CA-CL-U02-R-003 (adopted).** 「面接もまだなのに」 (s022:p0028) shows the interview is a standing procedure that would apply to As too.
- **Concern vs gatekeeping (HYPOTHESIS; both still present, as at V01 §4.5).**
  - Concern: 「お兄様、少し楽しそうに見えます」 (s036:p0022); 切り火 (p0031–0033).
  - Gatekeeping and possessiveness:
    - 「友達でもその先を考えておくべきです！」 (s019:p0090);
    - 「……横恋慕？」 on hearing 和彦さん (s021:p0071);
    - 「お兄様が……遠くに行ってしまう……」 (s022:p0004);
    - her misreading of a 修羅場 with two women (p0017);
    - 「お兄様、二人で駆け落ちでもしますか？」 (s036:p0026; R-015).
  - **Bonus (s038):**
    - she is unusually lonely when N is away;
    - she once tried to follow him on a school trip and was caught at the station (p0004);
    - she searched his room and set out his imouto LNs with 付箋 (p0024–0035);
    - then: 「……お兄様、お昼ご飯の準備が出来ましたよ」 (p0040).
  - Readings: comic menace, tease, or hurt at being left out. All are live.
- **Register (revised per RV-09; P's formulation adopted over S-006).** With Gon she mostly keeps です/ます (「言いましたよね」 s022:p0013; 「変わりはありません」 p0015; 「呼びたくないですもん」 p0022). She keeps 佳樹 as self-reference and says お兄様 at school (p0004, p0020). Plain forms appear only at emotional peaks (「いざとなると違うのぉ」 p0030; 「お兄様がいいよぉ」 p0034; 「ならんもん」 p0039). Gon calls **her** ヌクちゃん (p0007, p0014).
- Age 14; 市立桃園中学 2年3組 (s022:p0001, p0041).

### 4.6 Asagumo, Ayano, seniors, others

- **朝雲千早 (As).**
  - Her stated trust and readiness to withdraw (s021:p0101–0149) coexist with GPS surveillance (s023:p0075–0080).
  - She retracts the withdrawal as 「口だけで」 (s027:p0306) and names her fear: 「下手なことを言って嫌われたくない」 (p0314).
  - She **keeps the device**. N declined it (s027:p0352–0354).
  - She seeks Yk directly: 「二人だけで会うのは初めてですね」; 「あなたのことが知りたいんです」 (s033:p0026, p0035).
  - She confesses a final breach to Yk (p0058) and evades N's question (s036:p0054–0059).
  - 「私こう見えて悪い子なんです」 (p0067). Claims to remember most text she sees once (s021:p0081). Aims to be a 司書 (s023:p0159).
  - Pseudo-technical register (S §1.5).
  - **CA-CL-U02-S-043 (adopted).** Neither antagonist nor victim: a well-meaning, intrusive actor who partly repairs.
- **綾野光希 (Ay).**
  - *Earlier state:* "fond, considerate and oblivious" (V01 §4.6).
  - V02 complicates "oblivious":
    - he asked Yk for advice on intimacy (s025:p0086–0095), which N labels 「超絶鈍感キャラ」 (p0097);
    - he knows the label: 「どいつもこいつも、俺のこと鈍感とかいうけどさ。汚名返上」 (s025:p0129; R-013), and then misreads N at once;
    - he planned Yk's 推薦 strategy (s034:p0159–0176) and organises well (s025:p0200–0201);
    - he concedes by silence a past love for Yk (s034:p0217), and his realisation covers both girls (p0226; RV-36);
    - he goes without As's bracelet that night (p0372). N: 「どこまでが天然なんだ……？」 (p0373).
  - **CA-CL-U02-S-035 (adopted as HYPOTHESIS).** His obliviousness is domain-specific.
  - Aims: a book-related job; a Tokyo university (s023:p0149–0154; s034:p0240–0249).
- **月之木古都 (Tk).**
  - Engineer of situations: the detour (「人生には冗長性が必要よ」 s030:p0087); the overnight, planned and kept from N only (p0366–0368).
  - Mentor: 「何でもすぐに解決を急ぐのは君の悪い癖だね」 / 「まずは彼女に寄り添ってあげなさい」 (p0222–0224).
  - Formerly on the student council (SELF_REPORT, p0105).
  - She got the whole story out of Y under pressure (s027:p0378–0381).
  - She calls herself お姉さん to N (s030:p0100; s032:p0129).
- **玉木慎太郎 (Tm).** 受験生. Tk skipped his study session (s030:p0138). He rejected her story's first version (s027:p0362).
- **志喜屋夢子 (Sk).**
  - Dependence comedy (s013:p0209–0216; s015:p0013).
  - **CA-CL-U02-S-007 (adopted).** The repair 「古都さん──月之木先輩は……」 (s015:p0020) suggests closer prior acquaintance with Tk. N: 「どういう仲なんだろう」 (p0028).
  - She asks whether Tk and Tm are dating (p0022).
  - Epilogue: she reties N's tie, finds a long black hair (Kj's, per N) and says 「……ごめん……野暮を……した」 (s036:p0125–0133).
  - Authorial paratext: 「じんわりと温水君の周りに忍び寄って」 (s037:p0006).
- **Lemon's grandmother (Gm).**
  - Former university professor (OTHER_REPORT, Y, s030:p0287).
  - Lives alone: 「いまはネットもあるし、不自由ないわ」 (p0353). Her husband is abroad; the guest room holds his engineering books (p0386–0387; R-010).
  - 「家族だからこそ聞けないことや言えないこと」 (p0397).
  - She conflates N with the boy of Yk's stories (p0399–0421).
- **Others.**
  - **CA-CL-U02-R-004 (adopted). An adult care network.** Tk and the girls' track captain *met Yk's mother*. Mother and grandmother were worried (s030:p0105–0108). N infers that Gm expected them, perhaps overnight (「泊まることも想定してたのかもしれない」 p0375, NARRATOR_PRESENTATION; he had asked Yk's mother for the place).
  - Gon: tall, mature, Mikawa-dialect forms; jokes about marrying Kj (s022:p0033–0038).
  - An unnamed 2nd-year 図書委員 (s015:p0040–0047).

---

## 5. Material ordinary-life evidence

- **Food and households.**
  - Second-day curry (s010:p0020).
  - Kj's rice-flour pancakes, 白桃 compote, lemonade (s019:p0059–0063); 小島 pears from relatives (s011).
  - N's parents gone by 9:00 (s019:p0056).
  - Y's sōmen salary, 「末端価格３０万円分」; the neighbours pretend to be out (s011:p0042–0052, per Y).
  - As's snacks: ブラックサンダー, うずらサブレ (s021:p0111–0126).
  - Trip food: 五平餅 (N loses his appetite and buys none, s028:p0142–0143); カツ丼 (s030:p0093); sushi with 赤だし and 茶碗蒸し (p0307–0338; N counts 「握り６貫と稲荷寿司１個」 p0338); Gm's marmalade (s032:p0090).
  - おぐらサンド and milk on the stairs (s036:p0160–0161).
  - Tk and Gm bond over cooking and 『花嫁修業』 (s030:p0330–0331).
- **Money.**
  - Y's bill threat 「じゃあ私、払わずに行くけど」 (s019:p0270). Who paid is **not stated**.
  - N buys Sk's drink with her own coins, exact change (s013:p0210–0215).
  - Gm orders the sushi (s030:p0294).
  - No ledger or debt in V02. V01's ledger stands at 0.
- **Study.**
  - Y and Yk have done no homework. N lends his notebook (s027:p0066–0081).
  - Yk's 読書感想文 dodge; N promises a suitable book (s034:p0028–0037).
  - Tk: exams and driving school (s013:p0094–0095).
  - Ay coached Yk's 内申 strategy (s034:p0159–0181).
- **Hobbies and media.**
  - N: LNs, a B2 tapestry (s021:p0036); ep. 5 of his web novel with 4 bookmarks (s013:p0119–0120); 0 Twitter followers (s027:p0111).
  - Y: Instagram (s019:p0184–0204).
  - Km: ranking (s015:p0071–0072).
  - Tk: BL code (s030).
  - Yk: 絵日記 and morning-glory diary (s027:p0071); a science picture book from パパ (p0129).
- **Clubs and institutions.**
  - Council summer-report requirement (s013:p0089).
  - Library help earns purchase discounts (s013:p0144–0146).
  - Track first-years get the room last, so Yk changes in the literature club room (s019:p0022).
  - The 部誌 is complete: Yk's 絵日記, Y's 『君におはよう』, a cover of two men with clothes added, Tk's story (s036:p0198–0211).
  - Amanatsu's お盆 婚活 failed (s036:p0196, narration).
- **Small help and care.**
  - N: carries Y's box (s013:p0058); opens and pours Sk's drink (p0214–0225); hands Y a tissue (s030:p0079); bags Yk's sock (s019:p0044).
  - Gm: pajamas and new underwear (s030:p0388).
  - Kj: ties N's tie and strikes 切り火 (s036:p0018–0033).
- **Boundaries.**
  - N asks for a fresh glass after Y drinks from his (回し飲み, s019:p0165–0167).
  - He refuses to share 五平餅 (s028:p0139).
  - He refuses to spy, then agrees (s021:p0129–0175).
  - Yk: 「あんま距離とられるとそれはそれで傷付くよ」 / 「近寄れって話じゃなくて」 (s030:p0586).
  - Y guards her clothing size (s030:p0245; s032:p0111–0115).
- **Recovery after conflict.**
  - Y and Yk giggle and poke each other the next morning (s032:p0093–0094).
  - As and Yk swap hair-care tips (s036:p0085–0086).
  - Yk returns to track (s036:p0166–0167).
- **Places (new).**
  - 豊橋: a café near 市役所 (s019:p0124); カルミア and the south plaza (s023); 西駅 and ヤマサちくわ (s025:p0041); 二川 地下資源館 and the 視聴覚教育センター (s025:p0186; s027).
  - 新城: 道の駅もっくる新城 (s028:p0002); 長篠城跡 and a hot spring (s030:p0071); Gm's villa (p0209).
  - 飯田線 本長篠駅 (s033). The elementary-school ground (s034:p0066). 精文館 コミック館 (s034:p0001).

---

## 6. Directed relationship developments

R = romantic reading; NR = non-romantic readings. Each direction is recorded separately.

| direction | V02 evidence | readings and weight | change vs V01 state |
|---|---|---|---|
| **N→Y** | 「八奈見と自分の差を感じる…焦燥に似た感覚」 (s030:p0519–0520); 「目が離せなくなる」 (p0513); stops her speech (p0491–0496) with 「理屈の通らない衝動」 (p0486); half-relieved 「これはデートじゃない」 (s019:p0151); 「八奈見の気持ちが少し分かった」 (s036:p0099); closing 「彼氏作ったら？」 (s036:p0282) | R-adjacent (the strongest passage so far; RV-28) vs NR: maturity comparison with a peer (the passage literally compares maturity) and protective idealisation. **UNRESOLVED**. **CA-CL-U02-S-030**: the evidence concerns her conduct and his self-comparison, not stated desire | Continues V01 diag 11 (V01:s033:p0417). Intensity up; no declaration |
| **Y→N** | Chooses him to vent (s019); LINE and call (p0102–0120); grips his arm (p0280); polices his reception of her (「私が口を付けたのそれほど嫌なの？」 p0166); manhandles him (s019:p0245; s025:p0228; s030:p0296); concedes him as safe audience for a size secret (s030:p0246–0247), reversed at s032:p0114–0115; asks to borrow **Ay** as fake boyfriend (s036:p0272); 「男子と関わるのはしばらくいいかな」 (s019:p0233) | **CA-CL-U02-S-031 (adopted)**: NR (confidant, familiarity, instrumental use: the bill, N's hand in the 匂わせ) better supported. R weak | Stable NR, as in V01 (「だって温水君だし」) |
| **N→Yk** | Chase; 「任せてくれないか」; shrine; 「───綺麗だな」 (s030:p0554); 「俺だけは彼女の涙を忘れないでいよう」 (s032:p0001–0002); hands the escort to Ay (s034:p0350) | **CA-CL-U02-S-032 (adopted)**: protective witness; NR club solidarity (「同じ文芸部員だしさ」 s027:p0335) and identification. Ceding the escort counts against R | From comradely to committed advocacy |
| **Yk→N** | Cries before him and asks for secrecy (s032:p0009); 見張り役 with a grip on his shirt hem (p0068–0070); reads his kindnesses (「ママに聞いたの？」 s030:p0257; 「ワザと変なこと言ったんでしょ？」 s034:p0080); 「……ぬっくん、ありがとね」 (s036:p0080); 「そーゆーとこだなー」 (s032:p0080) | Trusted friend and witness (NR). **CA-CL-U02-S-033**: Gm's remarks are evidence about Gm, not Yk→N. Her back-slapping is a family trait (s032:p0142–0143) | Ease → reliance and trust |
| **Yk→Ay** | Love disclosed by slip (s027:p0161), then declared (s034:p0381); release (p0231–0263) | Romantic hope closed; わがまま withheld | V01 hidden grief → V02 disclosure and release |
| **Ay→Yk** | Past love conceded by silence (s034:p0216–0217); 「眩しくて…遠くに行ったような」 (p0206); 「俺にとっては檸檬の方が凄いよ」 (p0251); walks her home (p0368) | Past R (in Yk-focal narration), present friendship; residue UNRESOLVED | New disclosure |
| **As→Ay / Ay→As** | Love with insecurity (s023:p0171; s027:p0191, p0314); GPS. Ay chooses her (s027:p0195); shared vocation (s034:p0249); her "pushiness" and his fear (s025:p0086–0091) | Both misread each other's needs (S §6.7). Repair reported only (s036:p0046, OTHER_REPORT) | Stable couple, tested |
| **As↔Yk** | 「あなたのことが知りたいんです」 (s033:p0035) → チハちゃん / 檸檬さん, arm in arm (s036:p0071–0086) | **CA-CL-U02-S-036 (adopted)**: the most measurable relationship change; the asymmetry follows each speaker's baseline register | New friendship |
| **Y→Yk / Yk→Y** | Loyalty, protection and correction (s021:p0166; s023:p0044); restraint (s030:p0455); Y gives N the shrine location (p0527–0529); horseplay, the river pull (p0200–0202), morning poking (s032:p0093–0094); small indiscretion about Y's size | **CA-CL-U02-S-034 (adopted)**: the clearest mutual NR friendship | Warmer and tested |
| **N↔Ay** | Ay: 「温水にはかなわないな」 (s025:p0059); 「お前、いいやつだな」 (s034:p0302); promises help in love (s036:p0103). N: irritation (「八奈見に振られた男」 s025:p0196); a protective lie; 「ふつつか者ですが」 (s034:p0325); N's joke 「……浮気かもな」 (p0358–0359) | Formed friendship; a structural echo of N–Y at V01's end | New |
| **N↔As** | N: firm, protective of Yk (s027:p0323–0338); standing 君 (§7); declines the GPS. As: 「温水さんって結構優しいんですね。私、誤解してました」 (s023:p0194), extending V01's 誤解 chain; mischievous rapport (s036:p0067–0068) | Confidant-adversary → rapport | New |
| **Kj→N / N→Kj** | §4.5. N: parental management (count to six, head pat s019:p0094–0098); お兄ちゃん aloud (s021:p0073); glances at her window at midnight (s027:p0344); anxiety on return (s038:p0002–0005) | Concern and possessiveness, both present | Intensified possessive edge (bonus) |
| **Km→N / N→Km** | Peer encouragement (s017:p0008); policing his gaze; 「温水、いけるか」 / 「わ、私もだ」 (BW:s001:p0090–0092); BL projection onto N and Ay (s036:p0144–0148). N: habituation (s013:p0048–0054); the careless promise (BW:p0009) | Rivalrous-supportive, now collegial | Critic → peer |
| **Tk→N** | 「温水君のリアクションが大好物」 (s030:p0100); 共犯者 request (s027:p0369); mentoring (s030:p0222–0224); 「よっ、色男」 (s032:p0121) | Teasing mentor | Warmer |
| **Sk→N** | Dependence-play; tie correction; 野暮 misreading (s036:p0125–0133) | Comic; motive opaque | New contact |
| **Gm→N** | Conflation and matchmaking (s030:p0399–0421); 「私は温水君のことを言ったつもりだけどね」 (s032:p0141) | Evidence about Gm | New |
| **Y→H, Hm** | §4.2. Hm: private epithets to N in V01 (乳牛女, 悪魔…) give way in V02 to 華恋 and 「草介も華恋も私の親友」 (s013:p0164, p0179), then 華恋ちゃん in the Karen-side reflection (s030:p0466, p0482) | Softening epithets → name (RV-26). Within-V02 step weak. H not on-page | Partial softening |
| **Km↔Yk** | 「強引にグイグイ来られると…断れない」 / 「別に、い、嫌なわけじゃない」 (s017:p0069–0074); Yk overfeeds Km (s030:p0332; s032:p0096) | Nurturing, tolerated | Nascent → established |
| **Km↔Tk** | 永久就職 grin (s013:p0081–0083); BL code; Km in the front seat (s030:p0060); `00016` | Repaired and close | Repaired (V01) → consolidated |

---

## 7. Linguistic and formal observations

### 7.1 Address and self-reference matrix (▲ = change or first attestation since U01)

| speaker (self) | → N | → Y | → Yk | → Km | → Ay / As | others |
|---|---|---|---|---|---|---|
| **N** (俺; ▲自分 to strangers and adults, s015:p0036, s030:p0377, p0405; ▲お兄ちゃん to Kj, s021:p0073) | — | 八奈見さん, unchanged (s030:p0494, p0504; s036:p0282); narration 八奈見 / こいつ | 焼塩 + お前 (s027:p0271; s032:p0035); ▲**檸檬さん** once, to Gm (s030:p0405) | 小鞠 + お前 (s017:p0007) | 綾野 + お前 (s025:p0053) / 朝雲さん + ▲**君** as standing pronoun (s021:p0000, p0154; s027:p0315, p0317, p0345) | Tk: 先輩 + です/ます; Sk: 志喜屋先輩 in speech, 志喜屋さん in narration; Kj: 佳樹, お前 |
| **Y** (私; ▲あたし once, s019:p0228; ▲八奈見ちゃん as persona, s028:p0127, s030:p0503) | 温水君, unchanged; 君 in scolding (s030:p0091) | — | 檸檬ちゃん | 小鞠ちゃん; no recorded direct address in V02 (OPEN, D-12) | 綾野君 (s023:p0037; s036:p0272) / 朝雲さん (s021:p0016) | Kj: 佳樹ちゃん (s011:p0078); Hm: 華恋 → 華恋ちゃん (see §6); H: 草介 |
| **Yk** (あたし; ▲私たち in a command, s027:p0154 — cf. V01 私 once in delirium, V01:s019:p0098; あたしら / うちら) | ぬっくん, unchanged | 八奈ちゃん | — | 小鞠ちゃん (BW:s001:p0026) | 光希 + あんた (s027:p0154, p0159) / 朝雲さん → ▲**チハちゃん** (s036:p0071) | お婆ちゃん; パパ; ママ |
| **Km** (私) | 温水 (ぬ、温水) + お前 (s017:p0079) | — (OPEN) | 焼塩 (s017:p0056; BW:p0011) | — | — | 部長; 先輩 |
| **Kj** (佳樹) | お兄様 | 八奈見さん (s019:p0077) | 日焼けした方 (descriptive, p0092) | 小柄な方 | — | Gon: ゴンちゃん. ▲**Gon → Kj: ヌクちゃん** (s022:p0007) |
| **As** (私; です/ます to all) | 温水さん; ▲**和彦さん** once, explicitly to tell N apart from Kj (s021:p0064, p0077); avoids a second-person pronoun | 八奈見さん | 焼塩さん → ▲**檸檬さん** (s036:p0075) | — | 光希さん | — |
| **Ay** (俺) | 温水 + お前 | 八奈見さん (s027:p0139; s034:p0298) | 檸檬 + お前 (s034:p0141, p0190) | — | 千早 | — |
| **Tk** (私; ▲お姉さん to N, s030:p0100) | 温水君 | 八奈見ちゃん (s027:p0375) | 焼塩ちゃん; 檸檬さん to Gm (s030:p0271) | 小鞠ちゃん | — | Tm: 慎太郎 / あいつ (s030:p0138) |
| **Sk** | 文芸部の……少年 (s013:p0204; s036:p0119) | — | — | — | — | Tk: ▲古都さん → 月之木先輩 (repair, s015:p0020) |
| **Gm** (お婆ちゃん to N, s030:p0399) | 温水君 / 君 | — | 檸檬 | — | — | 〜かい (s030:p0262) |

**CA-CL-U02-015 (OBSERVATION; RV-40 confirmed). The N↔Y invariant holds through V02.** It holds at the greatest intimacy (s030:p0494–0504) and at the close (s036:p0282).
- *New asymmetry (S-003):* Y did not know N's given name (s021:p0079). As learned it by sight (p0081).
- *The only given-name address to N in V02* is As's functional 和彦さん. No intimacy-bearing nickname arises.

### 7.2 Register, particles and form

- **As.** Uniform です/ます, even in tears at midnight (s027:p0303–0320). Pseudo-technical vocabulary: 「認知した情報にバイアスがかかってしまいます」 (s021:p0152); 「完全に理解しました」 (p0185).
- **Kj.** Keigo persists with Gon. Plain forms appear only at distress peaks (§4.5).
- **Gon.** Mikawa-dialect forms (-りん imperative, -ら, じゃんね, -で): 「言ってみりん」 (s022:p0011); 「鼻が高いら？」; 「お嫁になりんよ」 (p0038). This is the only sustained dialect speech in the CA record so far. The dialect identification is the participants' own; the text does not name it.
- **Sk.** Ellipsis-chains: 「新学期……ネクタイは……ちゃんと……締める……」 (s036:p0127). This is a prose feature; no vocal inference is drawn.
- **Y.**
  - Persona self-reference: 「八奈見ちゃん一年ぶり十五回目のナイスバディです」 is a sports-tournament formula (s028:p0127).
  - Emphatic keigo as a shield: 「太ってないですけど!?」.
  - Phonetic full-mouth speech: 「それふぁね、ふぉっふぉもっふぉ」 (s011:p0013); s036:p0189.
  - **CA-CL-U02-S-002 (adopted, INFERENCE).** あたし is an emotional slip; 八奈見ちゃん frames a managed stance.
- **Yk.**
  - **CA-CL-U02-S-004 (adopted).** Her 私 comes in her most commanding act (s027:p0154). It is not unprecedented (V01:s019:p0098).
  - The elongated 「みーつーき！」.
  - The collapse into repeated 違う: 「違くて……違……違うから……違う……違う……」 (s027:p0176–0178).
- **そういうとこ formula** (V01: s017:p0362 etc.):
  - Y: s027:p0009; s030:p0089, p0471.
  - **Taken up by Yk**: 「ぬっくん、そーゆーとこだなー」 / 「教えてやんないし」 (s032:p0080–0084).
  - The referent is never stated (S humour H4).
- **N.**
  - The hedge っていうか at his most sincere line: 「他の人を悪く言って欲しくないっていうか」 (s030:p0494). Then the narrated 「我ながら少しキモイ」 (p0495). The split tsukkomi is turned on his own sincerity.
  - His 「にゃっ!?」 yelps (s013:p0198; s015:p0006; s034:p0282) are a running gag that the narration remarks on (s013:p0199).
- **Pragmatics** (S §3, adopted as stated statuses):
  - 「それって早く帰れって意味？」 (s011:p0068–0072): teasing exposure (INFERENCE).
  - 「あたしの惚れた男」 (s027:p0161): the disclosure is made by the uptake. Ay blushes (p0173); Yk 「へ？」 (p0165).
  - 「光希、あたしのことが好きだったんだね」 (s034:p0216): the past tense だった makes it sayable without threatening As.
- **Titles.**
  - Chapters 1, 2 and 4 pair a girl's full name with a verb.
  - 3敗目 parodies John 8:7 and is literalised by Y's stones (s030:p0163–0166).
  - The 4敗目 title becomes the chapter's last sentence (s034:p0392).
- **Ambiguity anchors.**
  - 「君も急いだ方がいいかもね」 (s030:p0421): hurry toward Yk, or toward love in general?
  - 「……野暮を……した」 (s036:p0129): Sk's inference is unstated.

---

## 8. Evidence locators and short anchors

| ID | locator | anchor (≤25 chars) | supports |
|---|---|---|---|
| CA-EV-U02-001 | V02:s034:p0094 | 檸檬の記憶 (narration) | CL-002 (3rd-person section) |
| CA-EV-U02-002 | V02:s034:p0388–0391 | 「最初で最後のわがまま」 | CL-003, S-050 |
| CA-EV-U02-003 | V02:s027:p0205–0206 | 「甘えた妄想だ」 | CL-010 |
| CA-EV-U02-004 | V02:s030:p0514 | 「取っちゃえばいいんだよ」 | CL-013, CL-008 |
| CA-EV-U02-005 | V02:s030:p0519 | 「八奈見と自分の差を感じる」 | §6 N→Y |
| CA-EV-U02-006 | V02:s021:p0079 | 「私、知らなかったのに」 | CL-015, S-003 |
| CA-EV-U02-007 | V02:s019:p0258 | 「浮気だよ？」 | CL-012 |
| CA-EV-U02-008 | V02:s030:p0629 | 「しまった。そこまでは知らなかったのか」 | CL-011 (inadvertent) |
| CA-EV-U02-009 | V02:s030:p0643 | 「可愛く見られたいって、思っちゃったの」 | CL-003(4) |
| CA-EV-U02-010 | V02:s030:p0421 | 「君も急いだ方がいいかもね」 | S-033 |
| CA-EV-U02-011 | V02:s030:p0246–0247 | 「でもぬっくんだし、大丈夫でしょ？」 | §6 Y→N |
| CA-EV-U02-012 | V02:s030:p0348 | 「八奈見の言葉を借りれば」 | R-006 |
| CA-EV-U02-013 | V02:s036:p0129 | 「……ごめん……野暮を……した」 | §4.6 Sk |
| CA-EV-U02-014 | V02:s027:p0317 | 「君は彼女なんだから」 | §7.1 N→As 君 |
| CA-EV-U02-015 | V02:s036:p0206–0207 | 「車に乗った５人の男女」 | R-001 |
| CA-EV-U02-016 | V02:s021:p0149 | 「──身を引く覚悟です」 | §4.6 As |
| CA-EV-U02-017 | V02:s027:p0161 | 「あたしの惚れた男なんだから」 | §2 |
| CA-EV-U02-018 | V02:s027:p0350 | 「あいつのことは俺に任せてくれないか」 | CL-009 |
| CA-EV-U02-019 | V02:s030:p0590 | 「テンパるとすぐ逃げ出しちゃって」 | CL-014 |
| CA-EV-U02-020 | V02:s030:p0662 | 「あたし……あたし、悪い子だ」 | CL-005 |
| CA-EV-U02-021 | V02:s036:p0067 | 「私こう見えて悪い子なんです」 | CL-005 |
| CA-EV-U02-022 | V02:s023:p0044 | 「𠮟ってあげられるのも」 | CL-013 |
| CA-EV-U02-023 | V02:s034:p0345 | 「考えるより先に動くと決めた」 | CL-009 |
| CA-EV-U02-024 | V02:s038:p0040 | 「……お兄様、お昼ご飯の準備が出来ましたよ」 | §4.5 |
| CA-EV-U02-025 | V02:s036:p0272 | 「綾野君を借りれるように」 | S-031 |
| CA-EV-U02-026 | BW-V02:s001:p0038 | 「お、弟と妹、だ！」 | §4.4 |
| CA-EV-U02-027 | V02:s027:p0354 | 「……いや、遠慮しとく」 | GPS declined (RV-06) |
| CA-EV-U02-028 | V02:s034:p0358–0359 | 「……浮気かもな」 / 俺の軽口 | N's joke (RV-03) |
| CA-EV-U02-029 | V02:s022:p0007 | 「ヌクちゃん、なんかあったの？」 | Gon→Kj (RV-08) |
| CA-EV-U02-030 | V02:s032:p0068 | 「誰か見張ってくれてないと」 | CL-014 counter-pattern |
| CA-EV-U02-031 | V02:s030:p0524 | 自分の気持ちもボンヤリと定まってくる (narration) | CL-009 (RV-17) |
| CA-EV-U02-032 | V02:s025:p0134 | 「二人の破局の元凶になるのはごめんだ」 | §2 motive (RV-16) |
| CA-EV-U02-033 | V02:s030:p0105 | 「一緒に焼塩ちゃんのお母さんに会ってきたの」 | R-004 |
| CA-EV-U02-034 | V02:s034:p0001 | 「翌日の夜」 | timeline (s034 is the day after the return) |

---

## 9. Competing interpretations and counterevidence

**9.1 Why N goes after Yk and takes up her case.**
- (a) Solidarity: 「同じ文芸部員だしさ」 / 「焼塩の味方をしたい」 (s027:p0335).
- (b) Guilt repair, after his narrated hope for an Ay–Yk ending (p0204–0206).
- (c) Romantic interest: 「───綺麗だな」 (s030:p0554).
- (d) Genre script: 「追いかけてくれる主人公はいない」 (s027:p0213).
- Weight: (a), (b) and (d) are compatible and best supported. (c) is weak: he denies it to Ay (s025:p0138), shows no rivalry toward Ay, and cedes the escort to him (s034:p0350).
- What would move it: an N self-report naming attraction to Yk.

**9.2 Y's 「取っちゃえばいいんだよ」 (s030:p0514).**
- (a) Loyalty taken to its logic. As had offered to withdraw.
- (b) Projection of her own wish about H. It comes after the Hm-shadow speech (p0466–0482), and N's 「隙あらばワンチャン」 story makes it his reading (s032:p0021, NARRATOR_PRESENTATION).
- Counterevidence to "endorsement": she concedes at once (p0516) and has avoided Yk to prevent saying it (p0455).
- Weight: (a), with (b) as undertow (HYPOTHESIS).

**9.3 Why N stops Y's critique (s030:p0483–0507; revised per RV-19, R-012).**
- What he does:
  - He first argues the substance, shifting blame to the boyfriend: 「それは彼氏の側の問題もあるんじゃないか」 (p0483); 「鈍感だからって、人を不安にさせていいわけじゃない」 (p0489).
  - Then: 「それ以上はやめようよ」 (p0491); 「八奈見さんには他の人を悪く言って欲しくないっていうか」 (p0494).
  - Afterwards he endorses her argument: 「言い方はアレだが八奈見の言う通りだ」 (p0505).
- He polices the speaker, not the argument.
- Y complies formally (「はい、分かった！」 p0497) and then delivers a "last" tirade at all three (p0499–0501) (S-020).
- Readings: (a) protecting her "good-girl" self-presentation, 「いい子の八奈見さん」 (favoured); (b) discomfort with open conflict; (c) R-protectiveness (「理屈の通らない衝動」 p0486).
- Defending himself or As on the content is no longer supported.
- No consent-breach is framed (compare V01 CL-022).

**9.4 Is Ay oblivious?**
- (a) Yes: N's label, and the 恋愛相談 itself.
- (b) Domain-specific: competent planning; self-aware of the label (s025:p0129); his realisation covers both girls (s034:p0226).
- (c) Partly strategic: the missing bracelet; 「どこまでが天然なんだ」 (p0372–0373).
- (b) is favoured, (c) open (S-035, S-044).

**9.5 Does Yk's arc close?**
- *For closure:* the release (s034:p0231–0263); 「気付いた瞬間に終わった恋」; friendship with As; 「ありがとね」; the self-inclusive 絵日記 (R-001).
- *Against:* the withheld わがまま; 「少しだけ休んだら」 (p0273).
- The warm-up scolding is **not** counterevidence (RV-24).
- Weight: a closed romantic hope with an affective aftermath only partly shown.

**9.6 Is As antagonist or mirror?**
- Antagonist case: GPS; 「全部、私の計算通りでしたね」 (s023:p0161); she keeps the device and breaks her promise once (s033:p0058).
- Mirror case: her self-indictment (s027:p0303–0318); seeking Yk directly; the anxiety Yk perceives (s033:p0036).
- Y's verdict (s030:p0464) is partisan OTHER_REPORT. N's 「……もう知ってる」 is fond.
- Neither is the work's stance (S-043).

**9.7 Y→N romance (tracking).**
- For: N's hand in the 匂わせ (s019:p0191–0198); the glass-sharing pique (p0166).
- Against:
  - the fake-boyfriend choice (s036:p0272);
  - 「男子と関わるのはしばらくいいかな」 (s019:p0233);
  - her continuing attachment to H.
- Y's planetarium expectations concern the occasion (R-007).
- Gm's 「君も急いだ方がいいかもね」 concerns Yk, not Y, and is removed from this list (R §5.1).
- Weight: NR. No R evidence for Y→N in V02.

**9.8 Kj in the bonus (s038).** Menace, tease, or hurt at being left out? All three are live. Her epilogue care does not decide between them.

**9.9 What the misunderstandings show (revised per R §6.2).** Ay's belief in N's club crush has two steps:
1. N's deliberate cover story (s025:p0113–0117).
2. N's mild spoken acquiescence, 「まあそんなとこだよ」, over a sardonic private thought (p0133–0135). That is V01's split-tsukkomi mechanism (CL-019).

The belief produces the outing (p0141–0155), Yk's 任された misreading (s027:p0042), Y's planetarium misreading (p0104–0113), and the seating conflict that precedes the slip. The chain is consequential.

---

## 10. Independent review findings and disposition

**10.1 Review verdicts (every REVISE, REJECT and UNRESOLVED).** Each was re-checked at the cited lines or on the image.

| RV | item | review verdict | disposition | basis of my re-check |
|---|---|---|---|---|
| RV-01 | P CL-002 details (光希 locators; "enters Ayano"; "narrator-absent") | REVISE | **ADOPTED** | p0209 has only 檸檬. p0269 guesses his mind. p0389–0392 is narrated (§3) |
| RV-03 | 「……浮気かもな」 spoken by Ay | REJECT | **ADOPTED** (P error) | 「俺の軽口に綾野は…」 (s034:p0359). The joke is N's |
| RV-04 | N's 君 to As "once" | REJECT | **ADOPTED** (P error) | Five instances: s021:p0000, p0154; s027:p0315, p0317, p0345 |
| RV-06 | "GPS surrendered" / "gave N the device" | REJECT | **ADOPTED** (P and neutral-state error) | 「……いや、遠慮しとく」 (s027:p0354). The neutral state is corrected |
| RV-07 | 絵日記 "Lemon absent / self-exclusion" | REJECT | **ADOPTED** (P error) | 「車に乗った５人の男女」 (s036:p0206), against four drivers. Replaced by R-001 |
| RV-08 | ヌクちゃん as Kj's name for N | REJECT | **ADOPTED** (P error) | 「ヌクちゃん、なんかあったの？」 is Gon to Kj (s022:p0007) |
| RV-09 | S-006: Kj's keigo is home-only; it "drops" with Gon | REVISE | **ADOPTED**; S-006 REJECTED as worded | s022:p0013, p0015, p0022 keep です/ます; plain forms only at p0030–0039 |
| RV-10 | `00018` "supplements" the わがまま | REVISE | **ADOPTED** → HYPOTHESIS (S-050) | Re-viewed: off-panel hand, residential street; fits the walk home (p0368) |
| RV-12 | `00017` gap "matches p0583" | REVISE | **ADOPTED**; UNRESOLVED | Re-viewed: left figure's hands at face, so likely the crying moment; compression possible |
| RV-13 | `00003` "apples" | REVISE | **ADOPTED** | Re-viewed: pale peeled crescents, compatible with 白桃 compote; P's identification withdrawn |
| RV-16 | N's lie is "to cover his own part" | REVISE | **ADOPTED** | s025:p0111, p0134: the motive is not to cause a break-up and to protect As's secret |
| RV-17 | "Y sends N to the shrine" | REVISE | **ADOPTED** | s030:p0521–0525 precede p0527–0529 |
| RV-19 | Y "accepts cheerfully" | REVISE | **ADOPTED**, plus N's endorsement (p0505) | s030:p0497–0507 |
| RV-21 | "desexualised exception" (p0247) | REVISE | **ADOPTED** | p0246 Yk / p0247 Y. The topic is a size secret, reversed at s032:p0114–0115. The phrase is withdrawn |
| RV-22 | Kiss blurt as chosen breach | REVISE | **ADOPTED**: inadvertent | 「しまった。そこまでは知らなかったのか」 (s030:p0629) |
| RV-24 | Warm-up scolding as flight / against closure | REJECT | **ADOPTED** | 「勝手に走り出そうとして」 (s036:p0167) |
| RV-26 | S: 華恋 → 華恋ちゃん softening | REVISE | **ADOPTED** with the V01 baseline | §6. The located change is epithets → name. The within-V02 step is weak |
| RV-27 | Tk's story rhymes only with her appetite | UNRESOLVED | **OPEN** | Both rhymes kept (§3, CL-004) |
| RV-31 | "N buys his own 五平餅" | REJECT | **ADOPTED** | s028:p0142–0143: he loses his appetite and goes inside. The PRED-05 MISS stands |
| RV-36 | S-025: p0224 realisation is about As | REVISE | **ADOPTED** | p0226 names both |
| RV-37 | U01-03 HIT (qualified) | REVISE → PARTIAL | **ADOPTED** | The opening is a home visit; the club event follows next day |
| RV-38 | Neutral-state timeline (s038 order; s034 day) | REVISE | **ADOPTED, strengthened** | s034:p0001–0002 「翌日の夜」 / 「昨日の新城からの帰り道」 makes the s034 day explicit (the day after the return), not inference. s038:p0001 is the return day |

Confirmed verdicts (RV-02, 05, 11, 14, 15, 18, 20, 23, 25, 28–30, 32–35, 39–42) are incorporated as stated. Several carry review additions, which were adopted: RV-18 (s027:p0331), RV-25 (R-005 counter-pattern), RV-30 (R-004), RV-32 (s036:p0254).

**10.2 Specialist findings conflicting with, or additional to, the principal.**

| item | content | disposition |
|---|---|---|
| S-001 | N's 俺 / 自分 / お兄ちゃん | **ADOPTED** (§4.1, §7) |
| S-002, S-004 | Y's あたし; Yk's 私 | **ADOPTED**; Yk's 私 has a V01 precedent (RV-41) |
| S-005, S-017, S-045, S-049 | Km's channels; class 1-A | **ADOPTED**. S-045 is a confirmation of U01, not new |
| S-006 | Kj's keigo home-only | **REJECTED** as worded (RV-09) |
| S-007 | Sk's 古都さん repair | **ADOPTED** |
| S-008–S-011 | Narrator labelling; metaphors; projection; extradiegetic interiors | **ADOPTED** |
| S-012–S-027 | Pragmatic readings | **ADOPTED** at their stated statuses. S-025 **REVISED** (RV-36) |
| S-028 | Humour after the climax | **ADOPTED** |
| S-029 | Y skips food when distressed | **ADOPTED** |
| S-030–S-036 | Directed-relationship weights | **ADOPTED** |
| S-037–S-048 | Counterexamples | **ADOPTED**. S-040 is strengthened by RV-17 |
| S-050 | `00018` HYPOTHESIS | **ADOPTED** |
| S §1.2 | Y→Hm softening | **REVISED** (RV-26) |
| S §1.4 / D-12 | Km never addresses Y directly in V02 | **OPEN**. My own search found no Km→Y address form. Absence of a name is not absence of address |
| S §10 | Image discrepancies `00008`, `00002`, `00015`, `00016` | **ADOPTED** (§3) |
| D-11 | Exposure priors differed: P varied-heroine, omitted; S Komari-centred, recorded as wrong | **Preserved** as a genuine difference. S's mis-prior is a calibration datum. Neither used as evidence |

**10.3 Reviewer-originated observations.**
- R-001–R-016 are **ADOPTED** and placed in §3–§6.
- R-002 (BW-V02 dated before the planetarium) is **ADOPTED as INFERENCE**: 朝練 at BW:s001:p0080, against track skipped after the slip (s027:p0282).
- R-011 is adopted as a *restriction*: Yk's sibling is not asserted in the neutral state.

---

## 11. Prediction ledger

**11.1 Entering predictions (CA-PRED-U02-01…12), corrected scores.**

| ID | expectation | score | evidence |
|---|---|---|---|
| 01 | N↔Y address unchanged | HIT | s030:p0494, p0504; s036:p0282 |
| 02 | Y still carries H; no new interest | HIT | s019:p0146, p0258; s030:p0466–0482; s019:p0222 |
| 03 | 1st-person main chapters + ≥1 3rd-person non-N section | HIT (qualified: 4敗目 itself contains one) | s022; s033; s034:p0094–0273 |
| 04 | Y's appetite comic in ≥3 scenes | HIT | s011:p0060; s028:p0133–0140; s030:p0307–0323; s036:p0188 |
| 05 | N spends his own money on a girl | MISS | Sk's drink bought with her coins (s013:p0210–0215); bill threat, payer unstated (s019:p0270); no 五平餅 purchase (s028:p0142–0143) |
| 06 | Consequential misunderstanding from the mild-speech split | **HIT** (re-scored from PARTIAL; R §6.2) | 「まあそんなとこだよ」 over a sardonic thought (s025:p0133–0135) sustains Ay's misreading, which drives the outing and the slip (§9.9). The first step was a deliberate cover story |
| 07 | Km 温水/お前, stutter, phone | HIT | s015:p0054; s017:p0079; s013:p0039 |
| 08 | Tk–Tm couple used for comedy | HIT | s013:p0081–0083; s030:p0138–0139 |
| 09 | Unilateral act + consent lesson revisited | PARTIAL | The escort is unilateral (Yk: 「え、ちょっとぬっくん？」 / 「っ！」 s034:p0364–0366); stopping Y (s030:p0491). No consent reflection follows |
| 10 | Kj home scene | HIT | s011; s013; s019; s021; s036; s038 |
| 11 | 非常階段 used or mentioned | HIT | s036:p0156 |
| 12 | No new nickname or given-name address for N | MISS on the stated test | 和彦さん (s021:p0064), functional (p0077) |

Tally: **9 HIT / 1 PARTIAL / 2 MISS**. Pre-reading formation was checked by the reviewer: no hindsight phrasing and no V02 particulars (R §6.1).

**11.2 U01 predictions, corrected scores.**

| ID | score | evidence |
|---|---|---|
| U01-01 club stays hub | HIT | s013; s015; s028–s032 |
| U01-02 formula + Intermissions | HIT | 1敗目–4敗目; s022; s033 |
| U01-03 opens in summer break with a club outing or event | **PARTIAL** (RV-37) | The opening is a home visit (s010–s013:p0023); the meeting follows (s013:p0024 on) |
| U01-04 Y–H unresolved and referenced | HIT | §4.2 |
| U01-05 food and money as the Y–N medium | PARTIAL | Food yes; money only the bill threat |
| U01-08 Yk's grief resurfaces; Ay/As shown as a couple | HIT | central plot |
| U01-09 rating feud or N's novel | PARTIAL | ep. 5 and 4 bookmarks (s013:p0119–0120); no feud |
| U01-10 no romantic pairing for N | HIT | s036:p0282 |
| U01-11 Amanatsu's Obon or Konuki | HIT (minor) | s036:p0196 |
| U01-12 ledger-like numeric gag | PARTIAL (weak) | Isolated number gags; no running ledger |

Tally: **6 HIT / 4 PARTIAL / 0 MISS**. P's earlier tally of "6/4" miscounted its own table, which actually held 7 HIT / 3 PARTIAL. Applying RV-37 gives 6/4. The review's "5/5" was derived from P's miscount.

Withdrawn U01 items whose events occurred are recorded as observations only:
- *PRED-06:* the council's summer-report requirement (s013:p0089–0095).
- *PRED-07:* Kj meets Y (s011–s013) and As (s021:p0050–0077).

**11.3 New predictions for U03 (uncontaminated only).**
- Integrators should treat HITs on PRED-15 and PRED-21 as weakly diagnostic: both participants hold vague priors near those topics (R §6.3).
- Items about which heroine the next volume centres on, or about student-council plot, are omitted.
- (para) marks reliance on admitted afterword paratext.

| ID | expectation | basis | test | conf. |
|---|---|---|---|---|
| CA-PRED-U02-13 | N↔Y spoken address unchanged | CL-015 | any change = MISS | Medium-high |
| CA-PRED-U02-14 | Y's fake-boyfriend problem is referenced or resolved | s036:p0245–0282 | on-page mention | Medium (low information) |
| CA-PRED-U02-15 | Sk's handkerchief is returned or mentioned; at least one Sk–N scene | s015:p0029; s036:p0136; s037:p0006 (para) | mention / scene | Medium ⚠ weakly diagnostic |
| CA-PRED-U02-16 | Yk–As friendship continues (チハちゃん); no renewed Yk→Ay romantic bid | s036:p0071–0086; s034 | address recurs; no bid | Medium |
| CA-PRED-U02-17 | Main chapters 1st-person N with ≥1 3rd-person non-N section | CL-002 | form | Medium-high |
| CA-PRED-U02-18 | Ay appears at least once as N's friend | s034:p0319–0326; s036:p0103 | on-page exchange | Medium-low |
| CA-PRED-U02-19 | Y's weight or 糖質 comedy recurs | §4.2 | on-page diet talk | Medium-high |
| CA-PRED-U02-20 | Kj is shown monitoring N's social life | s011; s019; s038 | scene | Medium (generic) |
| CA-PRED-U02-21 | Km's writing standing or advice is referenced | s015:p0072; s017:p0008 | mention | Low-medium ⚠ weakly diagnostic |
| CA-PRED-U02-22 | N withholds from one girl a fact another confided, and the narration marks it | base revised to s032:p0060, s036:p0162 only (R §6.3) | narrated withholding | Medium-low |
| CA-PRED-U02-23 | 悪い子 / いい子 vocabulary recurs | CL-005 | lexical | Low-medium |
| CA-PRED-U02-24 | No romantic pairing for N | §6, §9.7 | any couple with N = MISS | Medium |
| CA-PRED-U02-25 | N's standing 君 to As persists if she speaks with him | §7.1 | pronoun count | Medium-low |

---

## 12. Unit diagnostic register

| # | locator | anchor | why it matters | tag |
|---|---|---|---|---|
| 1 | V02:s034:p0094–0273 | 檸檬の記憶 | An unlabelled 3rd-person section inside a main chapter breaks the V01 convention. The decisive scene excludes the narrator | LITERARY |
| 2 | V02:s034:p0388–0392; `00018` | 「最初で最後のわがまま」 | Content withheld. The image fits the walk home; any identification is HYPOTHESIS | LITERARY |
| 3 | V02:s027:p0204–0206 | 「甘えた妄想だ」 | The narrator indicts his own hope (narrated thought, not speech) | SUBTLE-CHAR |
| 4 | V02:s030:p0511–0516 | 「取っちゃえばいいんだよ」 | Y's never-seen face, then concession; echoed at p0657 | SUBTLE-CHAR |
| 5 | V02:s030:p0519–0520 | 「八奈見と自分の差を感じる」 | Strongest R-adjacent N passage, literally a maturity comparison | ROMANCE-COMPETING |
| 6 | V02:s021:p0079 | 「私、知らなかったのに」 | Y never knew N's given name: the asymmetry of the friendship | ORDINARY-LIFE |
| 7 | V02:s019:p0258 | 「浮気だよ？」 | Y frames a solo outing with H as cheating | SUBTLE-CHAR |
| 8 | V02:s030:p0624–0629 | 「しまった。そこまでは知らなかったのか」 | N's careless breach of Ay's confidence; against "discreet N" | COUNTER-GENERALISATION |
| 9 | V02:s019:p0030 → s030:p0643–0647 | 「昨日、きれいに磨いたばかり」 | Primping shown about 40k characters before it is explained | LITERARY |
| 10 | V02:s030:p0399–0421 | 「君も急いだ方がいいかもね」 | Gm's conflation; OTHER_REPORT is not Yk→N evidence | LING-AMBIGUITY |
| 11 | V02:s030:p0246–0247; s032:p0114–0115 | 「でもぬっくんだし、大丈夫でしょ？」 | N as safe audience for a size secret, reversed next day. Not a body-reading | ROMANCE-COMPETING |
| 12 | V02:s027:p0317 (+4 more) | 「君は彼女なんだから」 | N's standing 君 to As, his only second-person pronoun for her | LING-AMBIGUITY |
| 13 | V02:s036:p0206–0207 | 「車に乗った５人の男女」 | The 絵日記 puts Yk into the club's car. Easily misread as exclusion (P did) | SUBTLE-CHAR |
| 14 | V02:s034:p0358–0359 | 「……浮気かもな」 | N's joke, attributable only via 俺の軽口. Easily misattributed (P did) | LING-AMBIGUITY |
| 15 | V02:s022:p0007 | 「ヌクちゃん、なんかあったの？」 | Gon's nickname for Kj. Easily misattributed (P did) | LING-AMBIGUITY |
| 16 | V02:s027:p0354 | 「……いや、遠慮しとく」 | N declines the GPS. A state error here propagates (P and the neutral state did) | ORDINARY-LIFE |
| 17 | V02:s025:p0133–0135 | 「まあそんなとこだよ」 | Split tsukkomi sustaining the consequential misunderstanding | LITERARY |
| 18 | V02:s032:p0068–0070 | 「誰か見張ってくれてないと」 | Yk manages her own flight tendency, a counter to the trait reading | COUNTER-GENERALISATION |
| 19 | V02:s030:p0105 | 焼塩ちゃんのお母さんに会って | An adult care network behind the "club rescue" | ORDINARY-LIFE |
| 20 | V02:s036:p0167 | 「勝手に走り出そうとして」 | Over-eagerness, not flight. A gloss trap | COUNTER-GENERALISATION |

---

## 13. Coverage and limitations

- **Principal (P).**
  - Read V02 part00–06 (s000–s051) and BW-V02 in full, in order. part04 (s030) was read in two windows (p0000–0542, p0543–0666) because of the tool cap.
  - Viewed all 31 distinct V02 image files (32 placements) and both BW images. Re-viewed `00003` and `00017` at integration.
  - **Context was compacted once** after reading, while the post-colophon images were being viewed. Analysis rested on located notes. Errors RV-03, 04, 06, 07 and 08 are consistent with note-level compression (attribution and polarity slips). All load-bearing items were re-checked against the source at integration.
  - Opened the specialist and review records only after the principal record was complete, on the coordinator's instruction.
- **Specialist (S).**
  - Read V02 and BW-V02 in full and viewed 13 images; the cover, `00001`, `00003`–`00007`, `00020`–`00030` and the BW images were not viewed.
  - Entering state: `NEUTRAL_STATE.md` only, so change claims lacked the U01 analytic baseline (RV-26).
  - Recorded a Komari-centred prior that proved wrong.
  - Listed `04_units/` folder names inadvertently; opened nothing.
- **Reviewer (R).**
  - Targeted re-reading of about 1,600 lines plus five off-list stretches (471 lines); BW-V02 in full.
  - Viewed 8 images.
  - Did not read s029, s028:p0015–0099, s034:p0101–0173 and some other stretches. Absence claims were search-based.
- **Shared limitations.**
  - Locators come from the reading-copy segmentation.
  - Dialect identification is the participants' own.
  - Source container hashes are coordinator-supplied and were not recomputed in CA/.
  - Search-based absence claims (Km→Y address; 君 count; payments) could miss unusual spellings.
- **No barrier breach** is recorded for any participant: no web, no repositories, no other units, no Crew-B.

## 14. Participants

| role | model | files produced | notes |
|---|---|---|---|
| Unit principal (and integrator) | Claude Opus 5.5 (`claude-opus-5-5`) | `PRINCIPAL_RECORD.md`, `NEUTRAL_STATE_OUT.md`, this `UNIT_RECORD.md`; cumulative updates | Context compacted once; entering expectations written before opening V02 |
| Source-aware specialist | Claude Opus 5.5 (`claude-opus-5-5`) | `SPECIALIST_RECORD.md` | Independent of P; entering state limited to the U01 neutral state |
| Independent critical reviewer | Claude Opus 5.5 (`claude-opus-5-5`) | `REVIEW.md` | 42 verdicts: 20 CONFIRMED, 14 REVISE, 7 REJECT, 1 UNRESOLVED |
