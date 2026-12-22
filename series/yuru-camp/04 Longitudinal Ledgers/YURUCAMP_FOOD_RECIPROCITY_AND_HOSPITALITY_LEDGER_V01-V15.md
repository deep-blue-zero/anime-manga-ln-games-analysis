---
title: "Yuru Camp Food, Reciprocity and Hospitality Ledger, V01–V15, with V19 Chain Continuation"
artifact_id: YURUCAMP_FOOD_RECIPROCITY_AND_HOSPITALITY_LEDGER_V01_V15
artifact_type: ledger
series: YURUCAMP
status: active_provisional
source_boundary: Japanese main manga V01–V15; V16–V19 only to continue a chain begun in V01–V15 (one row, V19/s128)
source_basis_commit: 7b2b7ef7dc22bf8d90beb8f66d9b3f4bc71b13cb
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
created: '2026-12-21'
updated: '2026-12-21'
---

# Food, reciprocity and hospitality ledger — principal reading

> **Provenance (2026-12-21).** One principal reader built this ledger from full-size page reading. A separate independent reviewer, who swept V04 and V12 and opened 63 original pages, returned **ACCEPT_WITH_CORRECTIONS** (35 of 37 rows checked at full size correct; about ten omitted food acts). The principal answered the review in §8, checking each item on the full-size page before applying it. Both roles ran on `claude-opus-5-5` at effort `high` where recorded. Integrated on 2026-12-21 as `active_provisional`; the review response was not itself re-reviewed.

## 1. Purpose and scope

This ledger supplies the prerequisite record for Document 09 (food, hospitality, routine, ordinary flourishing). The reconciliation (Part 7.3) asked for four things:
- the named お返し chain from V01;
- hospitality's costs, including those borne by the guest;
- family recipes and the pork deception;
- Rin's routine dishes.

It also asked that the food acts moved by errata be checked on the page: the bento (ER-011), the warmers (ER-008), the miso soup (ER-018), the Saratoga Cooler (ER-052), the energy bars (ER-054) and the dumplings (ER-060).

The ledger has four tables:
- Table A records food and drink acts.
- Table B links each return, thanks or debt to the act that prompted it.
- Table C records what hosting and gifting cost, and who bore the cost.
- Table D records family dishes, recipes that travel, and each person's routine food.

Four analytical summaries follow the tables.

The range is V01–V15. One V19 row continues the V01 nabe chain. Volumes V16–V18 were not opened.

## 2. Row conventions

- **Locator.** Every row cites at least one raw page that this reader opened at full size; the list is kept with the working records outside this repository. Two pages were read as full-resolution crops of the cited region: V13/0123 and V15/0093. Page indexes and contact sheets were used only to find pages. Context marked "(sheet …)" is supporting context located on a contact sheet. It is not separately evidenced, and no row rests on it alone.
- **Mode.** Each note gives how the act reaches the reader:
  - `DB`: drawn behaviour.
  - `DS`: spoken line.
  - `TH`: thought balloon.
  - `MSG`: phone message.
  - `CAP`: caption or narration box.
  - `RPT`: a character's own report of something not shown.
  - `RCL`: a recalled line or recalled panel.
  - `OTH`: another character's interpretation.
  - `INF`: this reader's supported inference.
- **Attribution grade.** Each actor carries a grade:
  - VERIFIED: face, name or an unambiguous icon on the page.
  - PROBABLE: context, costume or speech style, with no direct mark.
  - UNCERTAIN: rivals remain.

  A grade attaches to the actor named. When roles differ in certainty, the note says so.
- **Act types.**
  - `cook`, `serve`, `offer`, `share`, `gift`, `souvenir`, `treat` (one party pays for another's food), `request`, `refuse`.
  - `plan`: food that is announced but not yet made.
  - `report`: food known only from a character's account.
- **Quotations.** Japanese appears only as short anchors of a few words.
- **Counting.** An event is counted once. Retellings and later references are linked in Table B rather than given new rows.
- **Errata.** Where a project record and the page disagree, the row follows the page and the disagreement is listed in Section 6.

## 3. Ledger tables

### Table A — Food acts

| Row | Locator | Food or drink | Who prepares | Who provides or pays | Who receives | Act type | Grade | Note |
|---|---|---|---|---|---|---|---|---|
| A01 | V01/0023, 0024 | Curry cup noodle | Rin (boils water on her stove; DB) | Rin | Nadeshiko | offer / share | VERIFIED | Rin offers it 「ラーメン食べる?」 (DS) and jokes a price of 1500円, then retracts it 「ウソだよ」. Opens chain B01. |
| A02 | V01/0088, 0099 | Nabe cooked at Rin's camp (donabe and ingredients brought in a basket) | Nadeshiko | Nadeshiko | Rin | cook / serve | VERIFIED | Nadeshiko arrives announcing the nabe 「今からお鍋!!」 (DS). At 0099 Rin says 「うまい…」, and Rin teases Nadeshiko's old-woman diction 「いなかのおばあちゃん気に入ったのか」. |
| A03 | V01/0094, 0095 | (non-food) stick-on hand warmers | — | Rin | Nadeshiko | offer | VERIFIED | Rin offers them 「貼るカイロあるけど使う?」 and gives her reason: 「好きなだけ使いなよ 鍋作ってくれてるし」 (DS). Nadeshiko names her nabe 「あの時のお返し」 for the curry noodle (DS). Confirms ER-008. Included because the warmers are part of the food chain B01. |
| A04 | V01/0160, 0161, 0162 | ボルシチセット with a caramel macchiato, ordered at a café; planned food souvenir | Café (Rin orders and eats; she does not cook it) | Rin | Rin; then Nadeshiko (planned) | purchase / plan | VERIFIED | At 0160 Rin orders the set and the server says 「ごゆっくりどうぞ」. At 0161–0162 Rin thinks about a souvenir 「鍋のお返しもあるし」 and decides 「食べ物の方が喜びそうだな」 (TH). Corrected after review: an earlier draft had Rin cooking the borscht. |
| A05 | V02/0061 | Bento | Rin's mother (preparation not shown; PROBABLE) | Rin's mother | Rin | gift | VERIFIED (giver and recipient) | Mother 「はい お弁当」; Rin 「ありがと」. Nadeshiko is absent. Confirms ER-011. The mother also hands over a parcel that was delivered for Rin 「あなた宛に」. It is not her gift. |
| A06 | V02/0027 | Soup pasta | Rin | Rin | Rin | cook | VERIFIED | Solo meal 「うまっ」 (DS). Routine-dish evidence, Table D. |
| A07 | V02/0040 | Curry made with tonkotsu ramen soup | UNCERTAIN (club camp: Nadeshiko, Aoi, Chiaki) | UNCERTAIN | Club members | cook / share | UNCERTAIN | The line naming the soup is PROBABLE Nadeshiko (crop checked). Aoi 「キャンプの醍醐味やぁ」. The cook is not settled. |
| A08 | V02/0070, 0074 | 生チョコまんじゅう (Nagano souvenir) | — | Rin | Nadeshiko | souvenir | VERIFIED | At 0070 Ena declines to deliver it for Rin 「リンが渡してあげなよ」. At 0074 Rin hands it over herself 「これ 長野のお土産」 and urges 「生菓子だから早く食べなよ」. (Sheet ~0078: it is eaten.) |
| A09 | V02/0077 | Proposed meat-grilling camp | — | Rin (proposes) | Rin and Nadeshiko | plan | VERIFIED | Rin 「今度肉焼いてみる?」 (DS). Nadeshiko volunteers to find a site. |
| A10 | V02/0088 | Small nabe planned around Rin's dislikes | Nadeshiko (plan) | Nadeshiko | Rin | plan | VERIFIED | Nadeshiko asks what Rin dislikes. Rin names shellfish, and Nadeshiko adjusts 「魚と野菜で何か作るよー」. |
| A11 | V02/0090 | Canned coffee bought for the driver | — | Nadeshiko (sheet ~0085: Sakura asked her to buy it) | Sakura | request / gift | PROBABLE | Sakura drives and opens the windows over the smell of the menchi-katsu (DB). The coffee request is located on the sheet only. |
| A12 | V02/0130 | 鱈鍋 | Nadeshiko | Nadeshiko | Rin | cook | VERIFIED | — |
| A13 | V02/0136, 0137 | Pork skewers and soup; a counter-dish; a bottle of sake | Rin and Nadeshiko; the neighbour sisters | Rin; the younger sister; the drunk older sister | The neighbours; Rin and Nadeshiko | gift / gift / refuse | VERIFIED (Rin, younger sister); PROBABLE (Rin as speaker at 0137) | Rin thanks the sisters for lighting the charcoal (0127) 「これよかったらお二人でどうぞ」. The younger sister returns a dish 「これ持っていってよ」, saying 「ちょっと多く作りすぎたし」. The older sister's offered bottle is waved off by the younger. Chain B02. |
| A14 | V03/0058 | ほうじ茶 | — | Female hiker at 夜叉神峠 | Rin | gift | VERIFIED | Given for warmth, with a cold warning. Rin thanks her. Chain B03. |
| A15 | V03/0090 | ほうとう | Chiaki (reported by Nadeshiko) | Chiaki | Nadeshiko | cook / report | PROBABLE (Chiaki as cook: MSG/RPT) | Nadeshiko's message 「あきちゃんが作ってくれたほうとう」. Rin thinks 「やるじゃん大垣」 and advises cooling plus 七味 and butter (MSG). |
| A16 | V03/0143 | 焼き豚まん and the hiker's ほうじ茶 | Rin (grills the 豚まん in butter; DB) | Rin (豚まん); the hiker (tea) | Rin | cook (self) | VERIFIED | Rin thinks 「山ガールのお姉さんに感謝だ」 (TH). |
| A17 | V04/0006, 0007 | 2 kg of A5 wagyu won in a raffle | — | Aoi | The club | offer | VERIFIED (Aoi); PROBABLE (who asks Chiaki) | Aoi offers it for camp, then demands 「一人4000円ずつや。」. Chiaki 「ぐぬぬ」. Retracted 「うそやでー」 (PROBABLE Aoi). Deception: Table C. Planning at A63; fulfilment at A64. |
| A18 | V04/0054, 0055, 0057 | S'mores (toasted marshmallow between chocolate biscuits); senbei in return | Rin (s'mores) | Rin; Nadeshiko (senbei) | Nadeshiko; Rin | offer / share; return offer | VERIFIED | At 0054 Rin says 「ここで軽くおやつ食べるか」. At 0055 she serves 「はい できた」 (Rin icon) and Nadeshiko is delighted. At 0057 Nadeshiko at once offers her own 「おせんべい持って来たよ 食べる?」, and Rin accepts 「うん 食べる」. Chain B24. (Sheet ~0053: Nadeshiko is low on allowance.) |
| A19 | V04/0107, 0108 | Sukiyaki as a special-occasion family dish | — | — | — | report | VERIFIED (Aoi); PROBABLE (variant speakers) | Aoi 「すき焼きは特別な日にみんなで頂くもんや」. Chiaki teases 「ばーちゃんに騙されてる」 (OTH, a joke). Family variants: 白菜 PROBABLE Rin, 餅巾着 PROBABLE Ena. Source of the custom: A65. Table D. |
| A20 | V04/0129 | Jambalaya (the neighbours' V02 counter-dish) | The 四尾連湖 neighbours | The neighbours | Rin and Nadeshiko | report / thanks | VERIFIED (Toba, Nadeshiko) | Toba thanks Nadeshiko for the おすそ分け. Nadeshiko praises the jambalaya. Toba remembers only being drunk. This identifies the V02 drunk older sister as Toba. Closes B02. |
| A21 | V04/0144 | 野菜と納豆の味噌汁 (miso soup only) | PROBABLE Rin (balloons without faces) | Group stores | Group | cook | PROBABLE | Aoi asks what Rin is making, answered 「野菜と納豆の味噌汁」. Confirms ER-018 for the soup only. The rest of the breakfast, with its direction and serving, is Nadeshiko's (A67). Split after review. |
| A22 | V05/0021 | Food souvenirs promised to Chiaki | — | Rin, Aoi and Nadeshiko (promises) | Chiaki | plan / souvenir | VERIFIED (MSG icons) | Rin 「千明 お土産は食べ物でいい?」. Aoi will also buy. Nadeshiko 「うなぎのお菓子」. Chain B06. |
| A23 | V05/0040, 0041 | Tea bought on an errand; thanks for the earlier ほうじ茶 | — | Rin's mother (money); Rin (buys) | Rin's mother | request / purchase | VERIFIED | At 0040 the shop clerk is the V03 hiker, and Rin thanks her 「この間はほうじ茶ありがとうございました」. At 0041 Rin bought 2千円 of tea (MSG). Her mother's own messages point her to the tea café upstairs 「2階緑茶カフェ」 and add 「1000円多く渡したでしょ」 (MSG). Closes B03. |
| A24 | V05/0120 | 浜名湖のうなぎ at a restaurant (the dish is named in the father's reported line) | Restaurant | Nadeshiko, using a banknote from her father (denomination not legible at page size) | Rin and Nadeshiko | treat | VERIFIED (payer, recipient); father's motive and the dish are RPT | Nadeshiko 「お代は私にまかせてっ!!」. She reports her father's reason 「なでしこがいつも世話になってるからなー」. Rin 「ごちそうさまですっ!!」. |
| A25 | V05/0144 | Souvenir for Chiaki, forgotten | — | Rin | (Chiaki) | — | VERIFIED | Rin realizes 「千明のお土産買うの忘れた」 (DS or TH). See A27. |
| A26 | V06/0005 | 飛騨 souvenir: 栗きんとんクッキーサンド | — | Aoi (PROBABLE: her Takayama trip) | Chiaki | souvenir | PROBABLE (giver) | Chiaki eats it (DB). |
| A27 | V06/0006 | 浜松 すっぽんビスケット; 磐田 おもろカレー with pig's trotter | — | Nadeshiko (PROBABLE) for the biscuit; UNCERTAIN for the curry | Chiaki | souvenir | PROBABLE / UNCERTAIN | Nadeshiko had promised an eel sweet (A22) and gave a different Hamamatsu sweet. The Iwata curry's giver is not shown, although Iwata was on Rin's route and Rin said she forgot (A25). Chiaki will eat it at home; Aoi 「賢明な判断やで」. |
| A28 | V06/0043, 0044 | 大海老天重セット, 1700円 each | Restaurant | Sakura (PROBABLE; payment not drawn) | Nadeshiko | treat / request (mock) | VERIFIED (inviter); PROBABLE (payer) | Sakura invites her (sheet ~0041: a 天丼 shop near 身延 station). Nadeshiko 「今日何か特別な日だっけ?」. Sakura 「たまには奢って貰おうかと思って」; Nadeshiko panics over 3400円 and her lamp and camp funds. Sakura 「冗談よ」, then points out the job poster 「あれ探してたでしょ」. Chain B07. |
| A29 | V06/0053 | (non-food) refillable ハンディカイロ with a note | — | Nadeshiko (from her own money; sheet ~0046) | Sakura | gift | VERIFIED | Sakura finds it in her car. The note reads 「お姉ちゃんいつもありがとう!」. (Sheet ~0054: Sakura thinks Nadeshiko is overstretching her camp fund.) Return within B07. |
| A30 | V06/0152 | Two nabe; 日本酒 | The 飯田 couple (unnamed until V09) | The couple | Chiaki, Ena, Aoi and Toba (the rescued party) | serve / share | VERIFIED | Toba drinks: 「お鍋にはにほんしゅれすねー」. The man 「そうだらー!」. (Sheet ~0151: the invitation to the teacher.) Chain B08. |
| A31 | V06/0154 | (farewell) invitation to their shop, which stocks the Izu sake | — | The couple | The trio and Toba | offer | VERIFIED | The trio 「どうもお世話になりました!」. The man 「鍋パーティー楽しかったにぃー」. The woman invites them to call at the shop in Itō; the man mentions the sake the teacher liked. Toba replies drunkenly. |
| A32 | V06/0158 | 山中湖 souvenir requested | — | (Ena or the group, requested) | Rin | request | VERIFIED (MSG icons) | Ena 「リン、心配してくれてありがとね」. Rin 「山中湖みやげよろしくな」 (MSG). Fulfilment not checked: B09 is open. |
| A33 | V07/0023, 0026 | Planned お礼 for the couple; Toba browses the 飯田酒店 web page (no purchase shown) | — | Toba (plan) | The 飯田 couple | plan / thanks | VERIFIED (Toba) | Toba 「私もお酒を少しごちそうになった訳だし」, with the caption correcting 少し to がぶがぶ (CAP). Then 「近いうちに何かお礼をしなければ」 (0023) and 「お礼も兼ねて…伊豆へキャンプ」 (0026; speech or thought UNCERTAIN). |
| A34 | V07/0115, 0116 | Charcoal-roasted sweet potato from a ¥100 supermarket bag | Nadeshiko | Nadeshiko | A stranger girl (unnamed) | gift / teaching | VERIFIED (Nadeshiko); the recipient is a stranger | The girl reheats a convenience-store bento by boiling it. Nadeshiko 「とっておきをあげましょう」. The girl 「すっごい甘っ!!」. Nadeshiko teaches 「はじめはお肉焼くだけでもいいんだよ」. (Sheet ~0120: the girl means to cook next time.) |
| A35 | V08/0022 | (non-food) two wooden tableware sets at ¥3,000 each, split three ways | — | Rin, Chiaki and Ena, at ¥2,000 each | Nadeshiko and Aoi (birthday) | gift (planned) | VERIFIED (MSG icons) | Line 「1人2000円ずつだな」. Chiaki will buy them at Caribou. Chiaki jokes 「3倍にして返してやっからなー!!」, met with 「絶対やめろよ」. Delivered at A38. |
| A36 | V08/0044 | Family dinner (hamburger-like dish, bread) | Rin's mother (PROBABLE; she serves, cooking not shown) | Rin's household | Rin, her father and her grandfather | serve | PROBABLE (cook); VERIFIED (server) | Mother 「出来たんならごはんにしましょ」 (DS). |
| A37 | V08/0156 | Beer (sheet ~0155: 生 BEER after the bath) leading to a designated-driver service | — | Toba | Toba | — | VERIFIED (Toba drinking, 代行 van) | The caption advises using a taxi or 代行 after drinking (CAP). The van reads 西伊豆代行運転. Toba apologises to the site keeper for arriving late. Payment is not drawn (INF: a commercial service). Consistent with ER-031. Table C. |
| A38 | V09/0085, 0089 | Birthday cake with a hot-cake base; CARIBOU gift bags | The hosts Rin, Chiaki and Ena (PROBABLE; individual roles not shown) | The hosts | Nadeshiko and Aoi | cook / gift | PROBABLE (cake makers); VERIFIED (Rin presents the bags) | At 0085 Nadeshiko reports her family's birthday dish (Table D). At 0089: 「中身はホットケーキだけどね」 (icon PROBABLE Ena); Rin 「二人にこれも」; Aoi 「プレゼントまで用意しとったん!?」; Chiaki 「まーな」. (Sheet ~0090: 「大事に使うね」.) |
| A39 | V09/0111 | 山梨のワイン and a raisin sandwich | — | Toba | The 飯田 couple | gift / thanks | VERIFIED | Toba 「山中湖の時は本当にお世話になりました」, presenting the gift. The man 「こっちも大勢で楽しかったでー」. Ena thanks them for the campsite tip. Closes B08. (Sheet ~0113: Toba holding several bottles of the sake; purchase PROBABLE.) |
| A40 | V10/0068 | Homemade sausage (failed) | Chiaki | Chiaki | Nadeshiko, Ena and Chiaki | cook | VERIFIED | (Sheet ~0067: Chiaki 「ぶっちゃけすげえマズい」.) Nadeshiko shows the recipe's ice-water step and diagnoses the problem: hand warmth while kneading. Confirms ER-036. (Sheet ~0069: Chiaki will remake it as soboro.) Revision at A53. |
| A41 | V10/0089 | Beef stew planned for three; the mother's pressure cooker lent | Rin (plan) | Rin's mother (the pot) | Rin, Nadeshiko and Ayano | plan / lend | VERIFIED | Rin 「キャンプでビーフシチュー作ろうと思うんだけど」. Mother 「凝ったもの作るようになったじゃない」. Rin 「ルー入れて煮るだけだし」. (Sheet ~0090: the cooker is from the mother's single life.) |
| A42 | V10/0092, 0093 | 川根茶 (mother's errand); 川根茶ソフト tip and mock demands | — | — | Rin's mother (requested); Ena and others (mock) | request / refuse | VERIFIED (MSG icons); the mother's line is RCL | Rin recalls her mother 「川根茶買って来てねー」 (0092, recalled panel). At 0093 Ena passes on the soft-serve tip, then mock-demands with Chiaki and Nadeshiko 「ひどいざます!!」 and 「私の分も買って来てねー」. Rin 「身延に着く前に溶けてなくなるわ」. |
| A43 | V11/0014 | Snacks on the Ikawa train | — | Two Mie women (unnamed) and Nadeshiko | Each other | offer / share | VERIFIED | 「一緒にお菓子食べへん?」. Nadeshiko 「いいんですかっ?」, then offers her own 「じゃ私のもどうぞー」. (Sheet V11 ~0007–0009: Nadeshiko's self-bought food tour, including 川根茶ソフト.) |
| A44 | V11/0080 | 「うまうま100%ハンバーグ」 cooked low-temperature; Rin's stew | Nadeshiko (hamburger); Rin (stew, sheet ~0083) | Ayano (hamburger); Rin (stew ingredients) | Rin, Nadeshiko and Ayano | cook / share | VERIFIED | Nadeshiko 「アヤちゃん待ったぁ!!」. Ayano 「ビーフ100%で」. Nadeshiko takes the pack 「まず袋のままで 低温加熱だよっ!!」. (Sheet ~0083: 63℃ for about 30 minutes; Rin 「こっちもビーフシチュー作るかな」.) |
| A45 | V11/0158, 0159 | The same hamburger, bought for Sakura | — | Nadeshiko (detour by train to 掛川) | Sakura | gift | VERIFIED (0158); UNCERTAIN (0159 speakers) | Nadeshiko 「お姉ちゃんしばらく食べてないって言ってたから」. At 0159 a short-bob figure in glasses says it can be bought by mail order 「通販でも買えるわよ」; the reply is 「そうなの!?」. The speaker identity is unresolved (Section 6). |
| A46 | V12/0005 | 石炭おかき (寸又峡) ↔ 白樺昔話 white-chocolate cookie | — | Nadeshiko ↔ Chiaki | Chiaki ↔ Nadeshiko | souvenir (crossed) | VERIFIED | Nadeshiko 「大井川でお土産買ってきたよーっ!!」. Chiaki 「お土産返しだぁーっ!!」. (Sheet ~0006: Aoi 「お土産クロスカウンターや」.) |
| A47 | V12/0125, 0129 | 背徳のトマト焼きそば (recipe by 「なでしこパパ」 on a recipe site) | Aoi and Ena together at the 瑞牆 camp | — | Chiaki, Aoi, Ena and Toba | cook | VERIFIED (cooks; recipe author's handle) | At 0125 Aoi says 「作ろか恵那ちゃん!!」 and Ena answers 「だね!!」; Aoi is drawn stirring. Corrected after review: an earlier draft had Aoi alone, PROBABLE. At 0129 Nadeshiko (present-day frame) 「うちの「クックレシピ」に投稿してあるレシピ」. Chiaki 「ネーミングはなでしこ父かい!!」. Family genres: Table D. |
| A48 | V12/0147 | Smoked homemade sausage (revised) | Chiaki | Chiaki (sheet ~0146: 「人数分ちゃんとある」) | Ena, Aoi and Toba | cook / serve | VERIFIED | Ena 「これおいしいよ。」. Aoi: far better than at the yard camp, though not up to shop-bought. Present-day Nadeshiko inset 「ついに自家製ソーセージ成功」. |
| A49 | V12/0150 | Leftover tomatoes (two whole bags) | — | Chiaki, Aoi and Ena (stuff-a-bag purchase) | — | report | VERIFIED | Ena 「まだ二袋分まるまる残ってる」. Aoi: the three of them need not have done the stuff-a-bag offer. Blame on Chiaki's 「みんなでやった方が楽しい」; Chiaki 「おめえらだよ」. Confirms ER-046 (Nadeshiko absent). (Sheet ~0149: トマトソースの3段活用.) |
| A50 | V13/0019 | Black coffee | — | A stranger couple (man PROBABLE) | Rin | offer | PROBABLE (giver); VERIFIED (Rin) | Rin 「にがい…」. The man 「ごめん苦かったかな 砂糖もあるよ」. Rin 「す すみません」. (Sheet ~0017: the couple offer to carry off the rubbish Rin collected.) Guest cost: Table C. |
| A51 | V13/0021 | Bag of tomatoes; Rin's spinach-and-tomato pasta | Rin (pasta) | Ena (tomatoes) | Rin | souvenir / cook | VERIFIED (Ena: icon and face; Rin) | Recalled hand-over 「瑞牆キャンプのお土産だよー」 and 「ピザとか作ったけどすごく美味しかった」. Rin 「お おう…」. The caption names Rin's breakfast pasta. (Sheet ~0022–0024: Rin cooks and eats it.) Continues A49. |
| A52 | V13/0123 (crop) | Hanami cooking promised for the next day | Toba (volunteered) | Toba | The hanami group | plan | VERIFIED (Chiaki's thought; Toba as the promiser is RPT) | Chiaki thinks back to Toba saying 「明日の花見の料理は私に任せて下さい」 and wonders 「何すんだろ?」 (TH). Follows the page against the V13 deep reading (Section 6). |
| A53 | V14/0018 | Annual family hanami and dinner in 甲府 | — | Rin's family | Rin as a child | report | VERIFIED (Rin) | Rin 「毎年春になると家族で花見に出かけて甲府で夕飯を食べた後は」, recalling the 笠形焼 view. The dish is not named. Table D. |
| A54 | V14/0040 | Saratoga Cooler (ginger ale with lime) | Chiaki (offers to make it) | Chiaki | Rin | offer | VERIFIED (MSG icons) | Chiaki 「材料残ってるから明日作ってやるよ」. Rin 「楽しみにしとく」. Confirms ER-052. Fulfilment not checked: B18. |
| A55 | V14/0049 | Frog meat made into karaage | Toba (PROBABLE cook; CAP says it was made into karaage) | Toba (bought at a special-meat shop on the clerk's advice) | The hanami group | serve | VERIFIED (Toba buying) | Toba 「買ってきたという訳です」. Small text: not very expensive. Aoi (PROBABLE) 「鶏肉っぽいなら鶏肉食べればええんやないですかね」. Disclosed food. (Sheet ~0050: the eaters cannot forget it is frog.) |
| A56 | V14/0053, 0054 | Pork marinated in jingisukan sauce; the Inuyama family's jingisukan | Toba (marinade); the grandmother (family dish over the years) | Toba | The group; the Inuyama household (past) | serve / report | VERIFIED (Aoi calling; the grandmother on the phone) | Aoi 「先生が豚肉をジンギスカンだれに漬けたもの」 and 「うちのジンギスカンの味がするんよ!!」. Grandmother 「ついに気づいてもうたか」 and 「豚肉や。」. 「だましとったん!?」: PROBABLE Aoi, UNCERTAIN against Akari. Pork deception: Tables C and D. |
| A57 | V14/0157 | Energy bars (portable food) | — | Chiaki | Mei and Aoi | gift | VERIFIED | Chiaki 「水分と栄養補給が大事なんだろ?」. Mei 「携行食持ってくるのすっかり忘れてました」 and 「あき先輩サンキューっス!」. Aoi accepts. Confirms ER-054 (Ema absent). |
| A58 | V15/0080 | 9% can (雁坂 STRONG) | — | Toba | Toba | — | VERIFIED | The girls start 「温泉に――…」. Toba opens the can. Caption 「千明 温泉はお預け」. Mei 「フラグ回収っすか!!」. (Sheet ~0083: Chiaki and Toba overate cookies.) Table C. |
| A59 | V15/0085 | Chunky-vegetable cheese gratin and hot dogs | Nadeshiko (menu, absent); Chiaki (prep at home); Aoi and Mei (on-site, sheet ~0086–0090) | Group | Aoi, Mei, Chiaki and Toba | plan / cook | VERIFIED (Nadeshiko inset 「私が考えました。」; Chiaki's prep) | Aoi 「野菜の下ごしらえして来てくれたん?」. Chiaki 「まーな」, citing slimy yam peeling. |
| A60 | V15/0092, 0093 (crop) | Rin's solo pasta (sheet ~0091: bacon and grilled aubergine) | Rin | Rin | Rin | cook / report | VERIFIED (TH) | 「ソロキャンだとパスタばっか作ってんな私」. Pasta is easy, but the cleanup argues against cooking hard alone. At 0093 Rin resolves to ask Nadeshiko for an easy-cleanup recipe other than pasta. Open: B20. |
| A61 | V15/0122 | Rin's 秩父 souvenir | — | Rin | Chiaki (eating it) | souvenir | VERIFIED (caption 「リンの秩父土産」); hand-over not shown | Aoi met Rin at the tunnel (sheet ~0121). Chiaki's small aside: she could have dropped in, since it was on her way. |
| A62 | V19/s128 | Hamamatsu dumplings from 丸寿 (the last ones); gyoza nabe | Nadeshiko's father (Nadeshiko's small aside 「お父さんが作っちゃってたけど」) | Kagamihara household | Rin, Ayano and Nadeshiko | cook / serve | VERIFIED (speakers); RPT (cook) | Ayano 「浜松餃子っぽくないこれ?」 and 「うちもよく買ってたよ」. Nadeshiko 「リンちゃんとキャンプで食べた餃子鍋を作って」. Confirms ER-060. Continuation of A02. |
| A63 | V04/0019, 0021 | Food hosting (おもてなし) replaces the Christmas present exchange; dinner and breakfast assigned | Aoi (dinner); Nadeshiko (breakfast) | Aoi (her prize meat) | The Christmas-camp group | plan / offer | VERIFIED (Aoi; Nadeshiko); UNCERTAIN (proposer) | At 0019 Aoi says she will make her meat her present 「私お肉をプレゼントに」; Chiaki 「ずりーぞイヌ子!!」. The proposal 「プレゼントのかわりにおもてなし」 is UNCERTAIN between Chiaki and Nadeshiko. Nadeshiko (icon) suggests Aoi host with a meat dish and herself with breakfast. At 0021 Nadeshiko messages Rin that dinner is Aoi's and breakfast hers (MSG); Rin 「期待しとく」 and offers 「何か持ってく物あったら言って」. Added after review. |
| A64 | V04/0101, 0114 | Sukiyaki (called トマすき at 0114) from Aoi's prize meat; cheese-pasta shime | Aoi | Aoi (meat) | The group, including Toba | cook / serve | VERIFIED (Aoi; Chiaki; Rin) | At 0101 Aoi (icon) 「そろそろ頃合いやな」 and 「あき みんなに卵配って」; Chiaki (icon) 「あいよ!」. At 0114 Rin 「犬山さんごちそうさま すごくおいしかった」 and Aoi (icon) 「おそまつさま」. Aoi then produces the shime 「チーズパスタ」 and asks who wants it; Chiaki and Ena (icons) ask for a bite. Fulfils A17 and A63. Added after review. |
| A65 | V04/0107 | The grandmother's advice that good meat should become sukiyaki, and that Christmas is a special day | — | — | Aoi (and Akari, present) | report (RCL) | VERIFIED (recalled scene) | Recalled scene: Aoi floats beef stroganoff; her grandmother answers 「お肉を美味しく頂くならすき焼きにし。」 and 「クリスマスは特別な日やろ?」. This is the same grandmother as in D08. Added after review. |
| A66 | V04/0119 | Gas and tube ginger fetched on Nadeshiko's money; snack requests; Toba's sake request refused | — | Nadeshiko 「お金出すから」 | The group (ginger for A67) | request / refuse | VERIFIED (Nadeshiko, Chiaki, Ena, Toba); PROBABLE (Rin as refuser) | Nadeshiko first asks Aoi whether meat and 割り下 are left 「まだ残ってる?」; Aoi 「少しならあるで」. Then: 「リンちゃん お金出すからガス2本とチューブしょうがお願い!!」; Rin 「分かった」. Chiaki 「じゃあたしグミー」, Ena 「ミント系のガムー」; Rin 「調子にのるなよお前ら」. Toba 「にほんしゅうー」 is refused 「未成年だから買えません」. Added after review. Supersedes the narrower reading of V04/0118 in C04. |
| A67 | V04/0145 (direction at 0144) | Breakfast: rice topped with 大和煮 made from the leftover sukiyaki meat with 割り下 and ginger; salmon and brown rice; miso soup (A21) | Nadeshiko (PROBABLE; balloons without faces, consistent with 0119 and the A63 assignment) | Group stores; Nadeshiko's ginger (A66) | The group | cook / serve | PROBABLE | 「さ どうぞーおかわりたくさんあるからねー」; 「割り下としょうがで大和煮にしてみましたー」. Others remark 「みそ汁あったかー」 and 「鮭と玄米あうなぁ」. Fulfils A63. Added after review. |
| A68 | V04/0086, 0087, 0088 | Hand-made cookies received; cocoa and coffee brought; cocoa offered to Toba | Rin (cocoa); Chiaki (coffee) | Giver of the cookies not on these pages; Rin; Chiaki | The group; Toba | gift (received) / serve / offer | VERIFIED (Rin, Chiaki, Ena, Toba by icon or face); PROBABLE (Rin serves at 0087) | At 0086 Nadeshiko 「クッキーもらっちゃったね」 and Rin 「手作りだってさ」. Rin 「私ココア持って来たよ」; Chiaki 「私はコーヒー持って来たぞ」. At 0087 「ほいっココア一丁」. At 0088 Ena 「先生ココア飲みますか?」; Toba 「ありがとー頂くわぁ」, then pours in rum 「ラム酒が合うのよ」. Added after review. |
| A69 | V12/0071 | Nadeshiko's hoard of snacks, offered to Chiaki and Aoi | — | Nadeshiko | Chiaki and Aoi | offer / share | VERIFIED (Nadeshiko); UNCERTAIN (thanker) | Present-day frame. Nadeshiko (icon) explains she brought plenty 「お菓子をたくさん用意しました」 and offers 「二人も好きに食べていいからね」. The thanks 「あ ありがとなぁ」 comes from a small icon that does not settle Aoi against Chiaki (the review said Chiaki). Added after review. |
| A70 | V12/0075, 0121, 0122 | Ten take-away yakitori for Toba, paired with her Izu sake | Shop | Chiaki (idea, PROBABLE); Aoi (orders); payer not shown | Toba | treat / gift | VERIFIED (Aoi ordering; Toba's thanks); PROBABLE (Chiaki's idea; Aoi handing over) | At 0075 a glasses figure (PROBABLE Chiaki) says 「先生喜ぶんじゃね?」; Aoi orders 「もう10本お持ち帰りで」. At 0121 Toba arrives late from work with the luggage she was asked to carry 「頼まれていた荷物」; a back-view figure (PROBABLE Aoi) offers the yakitori, saying it was bought on the way. At 0122 Toba 「ありがとうございます」, brings out the sake bought in Izu, then 「やきとりおいひー」. Added after review. |
| A71 | V12/0120, 0132 | Pizza crust shown and promised; the dish turns out as okonomiyaki | Aoi and Ena (PROBABLE) | Aoi and Ena (crust) | Chiaki and the group | plan / cook | VERIFIED (promise and crust); UNRESOLVED (whether a deliberate tease) | At 0120 Ena holds up a pizza crust and Aoi says 「今日はピザも焼くんやでー」; Chiaki is delighted; 「そこはうちらに任しとき」. At 0132 the caption reads 「お好み焼きになっちまったよ。」 over Chiaki's silent 「……」. Later real pizza (V12/0139–0142) not opened. Added after review (partly confirmed). |

### Table B — Reciprocity chains

Status: CLOSED means a return or thanks is shown. OPEN means a return is expected but not shown in the pages opened. REFUSED means the offer is declined. "Food" means the return is food or drink.

| Chain | Prompting act (row, locator) | Return or thanks (row, locator) | Medium of return | Status | Note |
|---|---|---|---|---|---|
| B01 | Curry noodle, A01 V01/0023 | Nabe, A02 V01/0088–0099, named 「あの時のお返し」 at V01/0095. Warmers, A03 V01/0095, given 「鍋作ってくれてるし」. Food souvenir, A04 V01/0161 「鍋のお返しもあるし」, delivered as A08 V02/0074. | Food → food, with a non-food counter-gesture at the same time | CLOSED (V02/0074; eaten, sheet ~0078) | The named お返し chain from V01. Each side frames its giving as a return for the other's, so the account crosses. The 1500円 joke (A01) is a mock price that is never collected. |
| B02 | The neighbour sister lights the charcoal, V02/0127 (non-food help) | Skewers and soup as thanks, A13 V02/0136. The counter-dish, A13 V02/0136–0137. The bottle, refused, A13 V02/0137. Toba's later thanks and the jambalaya praise, A20 V04/0129. | Help → food → food | CLOSED (V04/0129) | Escalating mutual giving between strangers, damped by the younger sister refusing the bottle. The V04 page reveals the drunk sister is Toba, which later becomes a teacher relationship. |
| B03 | ほうじ茶, A14 V03/0058 | Thanks in thought, A16 V03/0143. Spoken thanks on meeting her again by chance, A23 V05/0040. | Drink → words | CLOSED (verbal only) | No counter-gift. The return is thanks given when chance brings them together. |
| B04 | Wagyu offer with a fake 4000円 price, A17 V04/0006–0007 | Retracted 「うそやでー」 | — | CLOSED (no debt) | A mock debt, cancelled by the person who created it. |
| B05 | Eel meal paid with a banknote from Nadeshiko's father, A24 V05/0120 | Rin 「ごちそうさまですっ!!」 | Words | CLOSED | The father's reported motive (RPT) frames the treat as a return for Rin's care of Nadeshiko: reciprocity at the level of households. |
| B06 | Souvenir promises, A22 V05/0021 | Hida sweet, A26 V06/0005. Hamamatsu biscuit, A27 V06/0006. Iwata curry, giver UNCERTAIN, A27. Rin forgot, A25 V05/0144. | Food | CLOSED for Aoi and Nadeshiko; UNRESOLVED for Rin | Nadeshiko's promised eel sweet became a different Hamamatsu sweet. |
| B07 | Sakura's tempura-set treat and job lead, A28 V06/0043–0044 | Handy warmer with the note 「いつもありがとう」, A29 V06/0053. Later, the hamburger bought because Sakura had not had one for a while, A45 V11/0158. | Food → non-food gift; later food | CLOSED (V06/0053) | The note thanks Sakura for everything 「いつも」, not for the meal. The link to the meal is INF from timing. Sakura's mock demand for a treat is a joke-debt. |
| B08 | The 飯田 couple's nabe, sake and shelter, A30–A31 V06/0152–0154 | Toba acknowledges the debt and plans お礼, A33 V07/0023, 0026. Gift and visit, A39 V09/0111. | Food and drink → drink and sweets, plus custom | CLOSED (V09/0111) | The longest earnest debt chain, carried by an adult. The hosts disclaim the debt 「こっちも大勢で楽しかった」. |
| B09 | Rin's worry and warning (V06 context) | Rin requests a 山中湖 souvenir, A32 V06/0158 | Food requested in return | OPEN (fulfilment not checked) | Rin turns thanks into a light request. |
| B10 | Birthday (occasion) | Tableware, cost split, A35 V08/0022, delivered at A38 V09/0089 together with the cake | Non-food and food | CLOSED (thanks, sheet ~0090) | A gift for an occasion, not a return. |
| B11 | Mother's errands: tea money with 1000円 extra, A23 V05/0041; 川根茶 request, A42 V10/0092 | — | — | V05 CLOSED; V10 OPEN (not checked) | Family errands paid with family money. |
| B12 | Mock demand for 川根茶ソフト, A42 V10/0093 | Rin 「溶けてなくなるわ」 | — | REFUSED (because the food is perishable) | — |
| B13 | The Mie women's snacks, A43 V11/0014 | Nadeshiko's snacks, A43 | Food → food | CLOSED (immediate) | — |
| B14 | 石炭おかき, A46 V12/0005 | 「お土産返し」 cookie, A46 | Food ↔ food | CLOSED (simultaneous) | The page names the exchange as a return. |
| B15 | Leftover tomatoes, A49 V12/0150 | Given to Rin as a souvenir, A51 V13/0021, and cooked by Rin | Food | CLOSED as a gift; no return shown | Surplus from one sub-group becomes a gift to someone who was not there. |
| B16 | Rin gathers other campers' rubbish (sheet V13 ~0015–0017) | The couple offer to carry it away; coffee, A50 V13/0019 | Help → help and drink | CLOSED | Mutual help between strangers. |
| B17 | Failed sausage, A40 V10/0068 | Revised sausage, A48 V12/0147 | — | CLOSED | A competence chain, not reciprocity. Listed so that A48 is not counted as a new event. |
| B18 | Saratoga Cooler offer, A54 V14/0040 | — | — | OPEN (not checked) | — |
| B19 | Energy bars, A57 V14/0157 | 「サンキューっス!」 and Aoi's acceptance | Words | CLOSED | — |
| B20 | Rin's monotonous solo pasta, A60 V15/0092 | Resolves to ask Nadeshiko for a recipe, V15/0093 | (request) | OPEN | A recipe requested in thought, not yet sent. |
| B21 | Rin's 秩父 souvenir, A61 V15/0122 | — | Food | Gift; no return shown | Delivered through Aoi (PROBABLE). |
| B22 | Rin and Nadeshiko's camp nabe, A02 V01/0088–0099 | Recreated at home for Rin and Ayano, A62 V19/s128 | Food | Continuation (V19) | The camp dish returns as hospitality at home, cooked by Nadeshiko's father. |
| B23 | Nadeshiko's sweet potato to a stranger, A34 V07/0116 | (Sheet ~0120: the girl means to cook next time) | — | No return expected | Gift and teaching. |
| B24 | Rin's s'mores, A18 V04/0055 | Nadeshiko's senbei offered at once and accepted, A18 V04/0057 | Food → food | CLOSED (immediate) | An immediate in-kind return between friends. Added after review. |
| B25 | Food as the Christmas present, planned A63 V04/0019, 0021 | Aoi's dinner A64 V04/0101, thanked 「ごちそうさま」 V04/0114; Nadeshiko's breakfast A67 V04/0145 | Food as hospitality, in place of gifts | CLOSED | The exchange of presents is explicitly replaced by taking turns to host with food. Aoi's meat runs through both meals (sukiyaki → 大和煮). Added after review. |
| B26 | Toba drives late from work carrying the group's luggage and pot, V12/0121 | Yakitori bought for her, A70 V12/0075, 0121; her thanks and her own sake, V12/0122 | Help → food → thanks and drink | CLOSED | Students give food to their teacher. Whether the yakitori was meant as a return for the luggage is not stated (INF from timing only). Added after review. |
| B27 | Nadeshiko's snack hoard, A69 V12/0071 | 「ありがとなぁ」 | Words | CLOSED | Friend-level share, thanked at once. Added after review. |
| B28 | Toba asks for sake on the errand, A66 V04/0119 | 「未成年だから買えません」 | — | REFUSED (age) | Added after review. |

### Table C — Hospitality costs

| Row | Locator | Cost type | Borne by | Host or guest side | Grade | Note |
|---|---|---|---|---|---|---|
| C01 | V01/0023 | Deception (mock price 1500円) | Nadeshiko (briefly) | Guest | VERIFIED | Retracted at once and recalled at V01/0094. |
| C02 | V02/0090 | Labour (driving); discomfort (smell) | Sakura | Host or driver | VERIFIED (driving); PROBABLE (the coffee as payment, sheet) | Sakura opens the windows over the menchi smell. |
| C03 | V04/0007 | Deception and embarrassment (4000円 fib) | Chiaki | Guest | VERIFIED (Chiaki's reaction) | Aoi's fib, retracted. |
| C04 | V04/0118, 0119 | Labour (errand for gas and tube ginger); money for it | Rin (labour); Nadeshiko (money 「お金出すから」) | Group members | VERIFIED | Nadeshiko thanks Rin in tears (0118). Chiaki and Ena add snack requests and Toba asks for sake (A66). Revised after review. |
| C05 | V05/0041 | Money (errand cash plus 1000円) | Rin's mother | Family | VERIFIED | — |
| C06 | V05/0120 | Money (one banknote; denomination not legible at page size) | Nadeshiko's father, through Nadeshiko | Host side (payer) | VERIFIED (cash); RPT (source) | — |
| C07 | V06/0044 | Embarrassment and panic from a mock demand to be treated | Nadeshiko | Guest | VERIFIED | Sakura 「冗談よ」. The real payer is PROBABLE Sakura. |
| C08 | V06/0053 | Money (a gift bought from her camp fund) | Nadeshiko | Giver | VERIFIED (gift); sheet ~0054 (Sakura's worry) | — |
| C09 | V07/0023 | Embarrassment (drinking heavily as a guest) | Toba | Guest | VERIFIED (CAP 少し→がぶがぶ) | Leads to the お礼 in B08. |
| C10 | V08/0022 | Money (¥2,000 each) | Rin, Chiaki and Ena | Givers | VERIFIED | Chiaki's 「3倍にして返して」 joke turns the pooled money into a mock debt. |
| C11 | V08/0156 | Money (designated driver, INF) and delay; apology to the site keeper | Toba | Adult escort | VERIFIED (service, apology); INF (payment) | ER-031. |
| C12 | V11/0158, 0159 | Effort (train detour to 掛川) | Nadeshiko | Giver | VERIFIED (detour); UNCERTAIN (the deflating speaker) | Mail order would have served. |
| C13 | V12/0150 | Overbuying (two bags of tomatoes left) | Chiaki, Aoi and Ena | Hosts | VERIFIED | Comic blame (ER-046). The surplus is redistributed (B15). |
| C14 | V10/0068 | Wasted effort and ingredients (failed sausage) | Chiaki | Host-cook | VERIFIED | — |
| C15 | V13/0019 | Discomfort (bitter black coffee drunk politely) | Rin | Guest | VERIFIED | 「す すみません」. |
| C16 | V14/0049 | Discomfort (frog meat) | The hanami group | Guests | VERIFIED (disclosure); sheet ~0050 (reaction) | Disclosed, not concealed. |
| C17 | V14/0053, 0054 | Deception (a family dish that was pork all along); distress on discovery | Aoi (and PROBABLE Akari) | Family members as diners | VERIFIED | The pork deception. The grandmother frames such lies as common. Aoi collapses 「どういうことやねん……」. |
| C18 | V15/0080 | A lost outing (hot spring cancelled because the driver drank) | Chiaki | Companion | VERIFIED | — |
| C19 | V15/0085 | Labour (vegetable prep at home) | Chiaki | Host-cook | VERIFIED | — |
| C20 | V06/0152, 0154 | Food, drink, shelter and warmth (cost not stated) | The 飯田 couple | Hosts | VERIFIED (provision); cost not stated | The hosts deny any burden. |
| C21 | V04/0019, 0101, 0145 | Labour and food (hosting a meal in place of a present) | Aoi (dinner, her prize meat); Nadeshiko (breakfast) | Hosts | VERIFIED (Aoi); PROBABLE (Nadeshiko) | Labour divided by prior agreement (A63). Added after review. |
| C22 | V12/0120, 0132 | Disappointed expectation (a promised pizza arrives as okonomiyaki) | Chiaki (PROBABLE) | Guest | VERIFIED (promise and caption); UNRESOLVED (deliberate or not) | Later pizza not opened. Added after review. |

### Table D — Recipes, family food and routine dishes

**D-1. Family dishes and recipes that travel**

| Row | Locator | Family or household | Item | What travels, and how | Grade | Note |
|---|---|---|---|---|---|---|
| D01 | V02/0061 | Shima (Rin's mother) | Bento for Rin's trip | Home food → camp | VERIFIED | ER-011. |
| D02 | V04/0107, 0108, 0101 | Inuyama (Aoi's grandmother) | Sukiyaki as the way to eat good meat, and as a special-day dish | Grandmother's advice (V04/0107, recalled) → Aoi → cooked for friends at camp (V04/0101) | VERIFIED | The same grandmother is the source of the pork jingisukan (D08). Chiaki's 「ばーちゃんに騙されてる」 (0108) is a joke here (OTH). It anticipates V14 but is not evidence of it. Revised after review. |
| D03 | V08/0044 | Shima | Home dinner served by the mother | Home | PROBABLE (cook) | — |
| D04 | V09/0085 | Kagamihara | 「お父さんが作ってくれるビーフシチュー」 as the birthday dish | Family custom, reported | VERIFIED (Nadeshiko's RPT) | — |
| D05 | V10/0089 (sheet ~0090) | Shima | The mother's pressure cooker from her single life | A tool, mother → Rin → camp stew (A44) | VERIFIED (lending request); sheet (provenance) | A tool travels, not a recipe. |
| D06 | V12/0129 | Kagamihara | A family recipe-site account. The father posts unusual dishes, the mother everyday menus, Sakura five-minute lazy sweets (e.g. みたらし団子アイス), and Nadeshiko camp dishes. | Recipe: father → public site → cooked at camp by Aoi and Ena (V12/0125) | VERIFIED (page, cooks and RPT) | Aoi 「一家全員でクックレシピやっとる」. |
| D07 | V14/0018 | Shima | Annual hanami and dinner in 甲府 | Family custom, reported | VERIFIED (Rin) | — |
| D08 | V14/0053, 0054 | Inuyama (grandmother) | 「うちのジンギスカン」 is pork | A family dish whose identity was hidden. Recognized through a teacher's marinade. | VERIFIED | The pork deception. The grandmother made it 「昔からずーっと」 (RPT). |
| D09 | V19/s128 | Kagamihara (father); Toki (Ayano's household) | Gyoza nabe from the camp; 丸寿 dumplings | Camp dish → home, cooked by the father. Ayano's household habit of buying them. | VERIFIED (speakers); RPT (father as cook) | ER-060. |

**D-2. Each person's routine or characteristic food** (only what the opened pages show; silence in other volumes is not absence)

| Person | Rows | Pattern | Mode |
|---|---|---|---|
| Rin | A01, A06, A16, A18, A21, A41, A44, A51, A60, A66, A68 | Solo meals are simple one-pot or pan dishes: cup noodles, soup pasta, grilled 豚まん, tomato pasta, Japanese-style pasta. The V01 borscht was a café order (A04), not her cooking. With friends she supplies snacks and drinks (s'mores, cocoa) and runs errands. She self-reports that her solo food is mostly pasta and calls this monotonous (V15/0092). For groups she makes a soup or stew she calls simple 「ルー入れて煮るだけ」. | DB, DS, TH (own report) |
| Nadeshiko | A02, A10, A12, A18, A34, A43, A44, A59, A63, A66, A67, A69, D06 | Cooks for others, adjusts to a recipient's dislikes, teaches strangers, handles technique (low-temperature hamburger) and designs menus for camps she misses. She took breakfast as her hosting turn and turned leftovers into a new dish (A67, PROBABLE), paying for the ingredient she sent for (A66). She shares snacks at once. Her family genre is camp dishes (her own report). | DB, DS, RPT |
| Chiaki | A15, A40, A48, A54, A57, A59, A64, A68, A70 | Experimental and procedural (sausage, failure then revision). Prepares in advance; provisions others (energy bars, Saratoga Cooler, coffee). Helps at others' meals (hands out the eggs, A64). Proposes the yakitori for Toba (A70, PROBABLE). Solo meals are 手抜き (sheet V13 ~0121–0124). | DB, DS, MSG |
| Aoi | A17, A19, A47, A59, A63, A64, A65, A70, A71 | Hosts and cooks main dishes: the V04 sukiyaki from her prize meat, with the shime (A64); the tomato yakisoba with Ena (A47). Orders the yakitori for Toba (A70). Supplies windfall food with a fib attached (A17), and at least once a promise that turns out otherwise (A71, deliberateness UNRESOLVED). Her family food comes from her grandmother (A65, D08). | DB, DS |
| Ena | A38 (PROBABLE), A42, A47, A49, A51, A68, A71 | Co-cooks with Aoi (tomato yakisoba, VERIFIED V12/0125; pizza crust, PROBABLE). Offers Toba cocoa. Passes on tips and leftovers. | MSG, DS, DB |
| Toba | A30, A33, A37, A39, A52, A55, A56, A58, A66, A68, A70 | Provides drink and unusual or marinated meat; receives food from students (A68, A70) and pairs it with her own alcohol (rum in cocoa; Izu sake with yakitori). Her sake request to a minor is refused (A66). Volunteered the hanami cooking. Her drinking imposes costs (C09, C11, C18). Repays debts formally. | DB, DS, CAP |
| Sakura | A11, A28, A45, D06 | Driver and occasional treater. Nadeshiko reports her recipe genre as five-minute lazy sweets. | DB, DS, RPT |
| Ayano | A44, A62 | Supplies purchased regional food (the hamburger). Her household bought 丸寿 dumplings. | DS |
| Parents and grandparents | A05, A24, A36, A41, D04, D06, D08, D09 | Rin's mother: bento, dinner, errand money, a tool. Nadeshiko's father: cash for a treat, birthday stew, recipes, the gyoza nabe. Aoi's grandmother: pork jingisukan. | DB, RPT |

## 4. Analytical summaries

Labels follow CDBI §11.1:
- `DIRECT_OBSERVATION`: what the page shows.
- `SOURCE_ATTRIBUTED`: a character's own account.
- `ANALYTICAL_INFERENCE`: this reader's reasoning across observations.
- `HYPOTHESIS`: a proposal not yet supported.
- `UNRESOLVED`: rival readings remain.

### 4.1 Food as a medium of reciprocal accounting and hosting

**DIRECT_OBSERVATION.** The cast name their accounts out loud:
- お返し: V01/0095, V01/0161, and 「お土産返し」 at V12/0005.
- お礼: V07/0023, 0026.
- お世話になりました: V06/0154, V09/0111.
- ごちそうさまです: V05/0120.
- いつもありがとう: V06/0053.
- ごちそうさま and おそまつさま between host and guest: V04/0114.

The most direct single page is V04/0019 (A63). For the Christmas camp the friends explicitly replace an exchange of presents with taking turns to host through food 「プレゼントのかわりにおもてなし」, and divide the meals in advance (V04/0021).

Of the 28 chains in Table B, at least 20 involve food or drink as the prompting act or the return: B01–B03, B05–B09, B12–B15, B18, B19, B21, B22 and B24–B27. These are lower bounds. The review's sweep of V04 and V12 showed that Table A is selective (Section 7). Non-food items carry part of several chains: the warmers (B01), the handy warmer (B07) and the tableware (B10). Thanks in words alone close two chains (B03, B05).

**ANALYTICAL_INFERENCE.** Food is the most common medium of exchange in these pages, but not the only one.

Given the recurring pattern (B01, B02, B08, B13, B14), we might expect a gift of food to be returned. In B01 and B14 the return is food. In B02 and B08 the return is food or drink plus a gesture.

Tempo, stated as a tendency only:
- Strangers return at once and in kind (B02, B13, B16).
- Friends do both. They return at once and in kind (B24: senbei for s'mores, V04/0057; B27: snacks thanked at once, V12/0071), and they also carry returns across trips (B01 spans V01–V02; B14 is simultaneous but planned; B25 spreads hosting across a dinner and a breakfast).
- One adult debt is acknowledged in earnest and repaid formally (B08, Toba). Students also give food to the teacher (B26).

So the pages do not support a rule that friends return only later. What friends show and strangers do not is returns spread over time; this is `ANALYTICAL_INFERENCE`. Revised after review.

The strongest contrary case is B03. A stranger's tea is repaid only with words when chance brings them together, so food does not always demand food.

The cast also manage the accounting itself. Repeated mock prices and mock debts make the accounting explicit only to cancel it:
- 1500円 (A01);
- 4000円 (A17);
- 奢って貰おう (A28);
- 3倍にして返して (A35).

In the most generous cases, hosts deny that any debt exists: 「こっちも大勢で楽しかった」 (A39). The B07 note thanks Sakura for everything 「いつも」, not for one meal.

A narrower reading is that this is a genre convention of polite Japanese gift-giving, not anything specific to these characters. The pages cannot separate the two readings; that is `UNRESOLVED`.

Transfer bound: these observations support "food is the common currency of thanks among these characters in leisure and travel settings" (`transfer_supported`). They do not support claims about money obligations in other domains (`transfer_unsupported`).

### 4.2 Is food labour person-specific?

**DIRECT_OBSERVATION.** Who cooks, supplies, pays and drinks varies by person and stays fairly stable across volumes (Table D-2). The errata matter here because they moved acts between people:
- the bento is the mother's (ER-011);
- the miso soup is PROBABLE Rin's (ER-018);
- the sausage diagnosis is Nadeshiko's (ER-036);
- the Saratoga Cooler offer is Chiaki's (ER-052);
- the energy bars are Chiaki's (ER-054);
- the dumpling household is Ayano's (ER-060).

On the corrected pages each act belongs to a named actor.

**ANALYTICAL_INFERENCE.** Labour is actor-specific in style. Assignment is sometimes fixed by agreement in advance (V04: Aoi dinner, Nadeshiko breakfast, A63) and otherwise follows who is present:
- Nadeshiko is the habitual cook-for-others and recipe source. She designs a menu even in absence (A59) and leads the V04 breakfast (A67, PROBABLE).
- Aoi hosts main dishes (the V04 sukiyaki, A64; the tomato yakisoba with Ena, A47).
- Rin cooks simple food for herself, makes stews for groups, and supplies snacks, drinks and errands (A18, A66, A68).
- Chiaki experiments, preps and helps (eggs, A64).
- Ena co-cooks with Aoi (A47).
- Toba supplies drink and meat, and her drinking costs others.
- Parents supply money, tools and home dishes.

Roles rotate with who is present. On the trips without Rin or Nadeshiko, Aoi, Ena and Chiaki cook (A47, A48, A59). The V04 miso soup (A21) is PROBABLE Rin's contribution to a breakfast that Nadeshiko leads (A67), not Rin making breakfast.

The V13 deep reading's assignment of the hanami cooking to Chiaki is contradicted by the page (A52; Section 6). This is a reminder that role attribution needs the page.

Confidence: HIGH for "distinct styles"; MODERATE for "stable roles", because presence confounds it.

### 4.3 Do recipes travel through families?

**DIRECT_OBSERVATION / SOURCE_ATTRIBUTED.** Two families show recipes or dishes moving:
- **Kagamihara.** The father's recipe goes to a public site and is then cooked at a camp (D06). The father's birthday stew (D04). The camp gyoza nabe is cooked back at home by the father (D09).
- **Inuyama.** The same grandmother is the source of two things: the rule that good meat becomes sukiyaki, which Aoi carries out for her friends (V04/0107 → V04/0101, D02), and the jingisukan that was pork all along (V14/0054, D08).

For the Shima family the pages show customs (D07), a tool (D05) and home food (D01, D03), but no recipe being passed on.

**ANALYTICAL_INFERENCE.** Recipes travel in both directions:
- family → friends: the tomato yakisoba (Kagamihara, cooked by Aoi and Ena) and the sukiyaki custom (Inuyama, cooked by Aoi);
- camp → family: the gyoza nabe.

A family's identity can also travel as a misnomer. The pork deception is a family "recipe" that was mislabelled for years and was found out only when an outsider's marinade reproduced it.

Transfer is supported for the Kagamihara and Inuyama households. It is `UNRESOLVED` for the Shima household: silence on the pages opened does not show that no recipe was transmitted. The V17 pippimeshi (said to be the father's recipe) was not opened.

### 4.4 Flourishing (HOLD)

**Status: HOLD.** The pages show enjoyment (うまい, すっごい甘っ, おいしいよ) and costs that are absorbed without lasting harm (C15–C18). That is consistent with ordinary flourishing but does not establish it.

The best direct self-report is ambivalent: Rin finds her solo pasta routine monotonous (A60). The pork deception is absorbed as comedy, but its later effect on Aoi's family was not checked.

These kinds of evidence would decide the question:
1. Characters' own evaluations that link food practices to how their lives are going.
2. A cross-volume pattern in which costs recur without resentment, *and* chains close, *and* routines adapt; checking B09, B18 and B20 would test this.
3. An in-source contrast, such as a meal that fails socially, against which ordinary meals stand out.

Until then, "ordinary flourishing" stays `UNSUPPORTED` as a thesis. The narrower claim "meals are routinely pleasurable and shared" is `DIRECT_OBSERVATION`.

## 5. Count summary

- **Table A:** 71 rows (A63–A71 added after review).
- **Table B:** 28 chains.
  - 18 CLOSED: B01–B05, B07, B08, B10, B13–B17, B19, B24–B27.
  - 4 OPEN: B09, B11 (V10 part), B18, B20.
  - 2 REFUSED: B12, B28.
  - 1 UNRESOLVED in part: B06 (Rin).
  - B21 is a gift with no return shown, B22 is the V19 continuation, and B23 is a gift for which no return is expected.
- **Table C:** 22 rows.
- **Table D:** 9 family rows and 9 person profiles.
- **Raw pages opened at full size:** 100 distinct (two as full-resolution crops). This counts 20 pages first opened in the review response; 5 more were re-opened to check the review's notes.

## 6. Disagreements with project records

1. **V13 deep reading l.361** says Chiaki "has been entrusted with cooking for the coming blossom camp." The page V13/0123 (crop) shows Chiaki recalling *Toba's* promise 「明日の花見の料理は私に任せて下さい」 and wondering what she will make. **Follow the page:** Toba volunteered. The anxiety is Chiaki's thought about Toba's cooking, not about her own task.
2. **V11 deep reading l.469** says that Sakura "punctures the travel-gift grandeur." On V11/0159 the speaker of 「通販でも買えるわよ」 is drawn short-bobbed and in glasses, and the listener is seen from behind. The page does not identify Sakura (who is long-haired elsewhere), and no rival is settled. **Downgrade the speaker to UNCERTAIN;** the event itself (the gift deflated) stands.
3. **Errata checked and upheld on the page:** ER-008 (V01/0095), ER-011 (V02/0061), ER-018 (V04/0144), ER-036 (V10/0068), ER-046 (V12/0150), ER-052 (V14/0040), ER-054 (V14/0157), ER-060 (V19/s128).
   - **ER-031:** the page shows the beer (sheet 0155) and the designated-driver van (0156). Payment is not drawn, so "paid" rests on inference from a commercial service.
4. **Reconciliation, comparator-only omission "the お返し framing" (l.1065):** present and explicit at V01/0095 and V01/0161. It is recorded here as B01.
5. **Blind-audit seed "Sakura offers dinner ~V07/0157":** not found on sheet V07 0157–0162; no row was made. This is a locating failure, not a contradiction (Section 7).
6. **Attribution refinements, not contradictions:**
   - V01/0095 「なでしこの恩返し…」 is graded PROBABLE Rin.
   - V02/0040 the tonkotsu line is PROBABLE Nadeshiko, and the cook is UNCERTAIN.
   - V14/0054 「だましとったん!?」 is PROBABLE Aoi, with Akari a rival.

## 7. Coverage limits

- **Table A is selective.** The review swept V04 and V12 in full and found about ten food acts this ledger had missed (now A63–A71). Other volumes were not swept page by page and are likely to hold unlisted acts. Counts are lower bounds.
- **Sheet-located context.** Every row has a raw page opened at full size, but several notes add context located on contact sheets only, marked "(sheet …)". Those clauses should be re-checked at full size before being used as evidence.
- **Not opened, or not located, among the seed items:**
  - V08/0047 (Chiaki's ¥6,048 purchase and cover story);
  - V08 wasabi soft-serve (~0083, 0095–0096);
  - V08/0101 (「お酒はまだだめです」);
  - V09 seafood cooking;
  - V11 amazake cookies;
  - the V12 missed bus (~0077–0078) (the yakitori is now A70);
  - the V12 real pizza (0139–0142) and the V04 cookies' giver;
  - V14 recruitment food (~0057–0118, Ema 0103–0104);
  - V15/0066 「イマジナリーなでしこ」;
  - the V15 butter cookies and cheese dinner (0099–0105);
  - V06 kiritanpo planning (0087–0096);
  - the V07 Sakura dinner seed;
  - V13 food for the cat (sheet only);
  - V17 pippimeshi;
  - V16–V18 in general.
- **Fulfilment not checked:** the 山中湖 souvenir (B09), 川根茶 for the mother (B11), the Saratoga Cooler (B18) and Rin's recipe request (B20). These are OPEN by method, not shown to be unfulfilled.
- **Unidentified givers:** who gave the 磐田 おもろカレー (A27) is UNCERTAIN, given V05/0144. The pages opened do not settle it.
- **Thin coverage:**
  - Ena's cooking outside V12;
  - Aoi's cooking in V01–V03;
  - what the 飯田 couple's hospitality cost them (never stated).
- **CR ledger.** Consulted by targeted search, not swept. Only the errata listed in brief 43 and those met in passing were checked against the pages.
- **Counting.** Chains are counted per prompting act. Counts are descriptive and carry no weight as evidence of frequency in the source.
- **Files opened.** Nothing outside the permitted paths was opened.

## 8. Review response

Reviewer: LR-FOOD_RECIPROCITY (verdict ACCEPT_WITH_CORRECTIONS; the review is kept with the working records outside this repository). Every item below was checked by this reader on the page at full size before it was applied.

| Item | Locator checked | Decision | What changed |
|---|---|---|---|
| Corr. 1: A04, the borscht was a café order | V01/0160, 0161, 0162 | APPLIED | A04 rewritten. Borscht removed from Rin's solo cooking in D-2. |
| Corr. 2: A47 cooks are Aoi and Ena | V12/0125 | APPLIED | A47 and D06 now read Aoi and Ena, VERIFIED. The Ena and Aoi profiles and §4.2 revised; "little cooking shown" deleted. |
| Corr. 3 / M01: food hosting replaces presents | V04/0019, 0021 | APPLIED | A63 added. The proposer stays UNCERTAIN; 0021 is now confirmed at full size (MSG). |
| M02: Aoi's sukiyaki, Chiaki's eggs | V04/0101 | APPLIED | A64. |
| M03: the grandmother's sukiyaki advice | V04/0107 | APPLIED | A65; D02 revised. |
| M04: Rin thanks Aoi; shime shared | V04/0114 | APPLIED (merged into A64) | Confirmed at full size. The dish is called トマすき at 0114. |
| M05: errand money; snacks; sake refused | V04/0119 | APPLIED | A66, C04 revised, and B28 (REFUSED) added. |
| M06: Nadeshiko's breakfast and 大和煮 | V04/0144, 0145 | APPLIED | A67 (PROBABLE Nadeshiko). |
| M07: the senbei counter-offer | V04/0055, 0057 | APPLIED (merged into A18) | A18 raised to VERIFIED and extended. B24 added. |
| M08: cocoa, coffee, cookies, rum | V04/0086, 0087, 0088 | APPLIED | A68. The cookies' giver is not on these pages. |
| M09: Nadeshiko's snacks | V12/0071 | APPLIED with a change | A69 and B27. The thanker is UNCERTAIN (Aoi or Chiaki), not Chiaki as the review had it. |
| M10: yakitori for Toba | V12/0075, 0121, 0122 | APPLIED | A70 and B26. Chiaki's idea is PROBABLE and Aoi's order VERIFIED; the payer is not shown. The §7 entry was removed. |
| M11: pizza and okonomiyaki | V12/0120, 0132 | PARTLY APPLIED | A71 and C22. The promise and the okonomiyaki outcome are confirmed; whether it was a "tease" is UNRESOLVED. 0119 and 0130–0131 were not re-opened, and the real pizza (0139–0142) was not opened. |
| Corr. 4: the §4.1 tempo claim; cite V04/0019 | V04/0057; V12/0071; V04/0019 | APPLIED | Recast as a tendency. Friends return both at once and across trips. V04/0019 cited. |
| Corr. 5: D02 and §4.3 tie to the same grandmother | V04/0107; V14/0054 | APPLIED | D02 and §4.3. |
| Corr. 6: split A21 | V04/0144, 0145, 0119 | APPLIED | A21 is now the soup only (PROBABLE Rin, ER-018). The rest is A67, with the link from the ginger fetched at A66. |
| Corr. 7: C04 money; refuse row | V04/0119 | APPLIED | C04 revised; A66 and B28. |
| Minor: A05 parcel | V02/0061 | APPLIED | The parcel is a delivery addressed to Rin, not the mother's gift. |
| Minor: A16 prepare column | V03/0143 | APPLIED | Rin grills the 豚まん. |
| Minor: A18 grade | V04/0055 | APPLIED | VERIFIED. |
| Minor: A19 variant speakers | V04/0108 (earlier full-size reading) | APPLIED | PROBABLE Rin (白菜) and PROBABLE Ena (餅巾着), on the review's reading. This reader did not re-open the page for this. |
| Minor: A23 mode | V05/0041 | APPLIED | MSG, not INF. |
| Minor: A24 dish and banknote | V05/0120 | APPLIED | 浜名湖のうなぎ (RPT). The denomination is not legible, so B05 and C06 no longer say ¥10,000. The §7 thin-coverage line was removed. |
| Minor: A33 wording | V07/0026 | APPLIED | Toba is browsing the shop's page; no purchase is shown. |
| Corr. 9: §7 limits | — | APPLIED | Added a statement that Table A is selective; updated the not-opened list. |
| Summary checks for §4.2 and §4.4 | — | APPLIED / NO CHANGE | §4.2 now says assignment is sometimes fixed by agreement. §4.4 is unchanged (HOLD). |

Items rejected: none. M09 and M11 were applied with the changes noted above.

END OF RECORD: LEDGER FOOD_RECIPROCITY
