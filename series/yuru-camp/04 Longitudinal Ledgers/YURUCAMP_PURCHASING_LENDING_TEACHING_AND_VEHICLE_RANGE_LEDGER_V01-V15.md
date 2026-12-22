---
title: "Yuru Camp Purchasing, Lending, Teaching and Vehicle-Range Ledger, V01–V15"
artifact_id: YURUCAMP_PURCHASING_LENDING_TEACHING_AND_VEHICLE_RANGE_LEDGER_V01_V15
artifact_type: ledger
series: YURUCAMP
status: active_provisional
source_boundary: Japanese main manga V01–V15; V16–V19 only to continue chains begun in V01–V15
source_basis_commit: 7b2b7ef7dc22bf8d90beb8f66d9b3f4bc71b13cb
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
created: '2026-12-21'
updated: '2026-12-21'
---

# Ledger PURCHASING_TEACHING

> **Provenance (2026-12-21).** One principal reader built this ledger from full-size page reading. A separate independent reviewer, who swept V02 and V09 before reading the draft and opened 67 original pages, returned **ACCEPT_WITH_CORRECTIONS** (55 of 58 checked rows correct; seven verified missed rows). The principal answered the review in "Review response" below, checking each item on the full-size page before applying it. Both roles ran on `claude-opus-5-5` at effort `high` where recorded. Integrated on 2026-12-21 as `active_provisional`; the review response was not itself re-reviewed.

## 1. Purpose and scope

This ledger records four kinds of material and knowledge transfer in the Japanese main manga, V01–V15:

- **purchases and costs**: who buys what, at what shown price, and whose money pays;
- **lending and borrowing** of gear and goods;
- **teaching chains**: who passes which skill to whom, in what form, and whether the learner later uses it;
- **vehicle and range limits**: 50cc limits, licences, borrowed cars and the drivers relied on.

It is meant as a prerequisite for Document 07 (competence, hobby knowledge, material culture). It complements the camping competence ledger (`YURUCAMP_CAMPING_COMPETENCE_AND_MATERIAL_CULTURE_LEDGER.md`, rows CM01–CM140) rather than restating it. Where a row extends a CM row, the CM row is named in the note. No V16–V19 page was opened; no chain needed it within the time available.

Method:

- I swept contact sheets (`AUDIT\sheets\`) to find candidate pages.
- I opened each row's anchor page at full size (`AUDIT\pages\`). Exceptions are marked "sheet only".
- I did not use OCR, the web or Git.
- Every full-size page opened is listed in the reader's page list (90 distinct pages, after the review response; four were reopened). That list, the list of 65 contact sheets viewed and the working notes are kept with the working records outside this repository.

## 2. Row conventions

- **Locator**: the raw CBZ member number, `Vnn/NNNN`. The raw number is usually the printed page number plus 2. A range `a–b` means consecutive raw pages.
- **Price** is quoted exactly as shown on the page, with 税込 or 税抜 where printed. A price in an explainer caption is labelled "caption".
- **How shown** is one of: price tag/menu/caption; dialogue; narration; receipt/register (clerk speech); inferred.
- **Grades**:
  - **VERIFIED**: the anchor page, opened at full size, shows the act or statement.
  - **PROBABLE**: the page strongly implies it but does not show it, or the evidence is from a sheet only.
  - **UNCERTAIN**: the page leaves the point open.
- **Kinds of evidence**: each note says whether the point is shown conduct or speech, the character's own report ("reports"), another character's statement, or my inference ("inferred").
- **Missing information**: "Payer not shown" means the page shows the purchase but not who hands over the money. "Funder" is the person whose money it ultimately is, when the page says so.
- **Japanese anchors** are kept to a few words.
- **Counting**: each event is counted once. Retellings are linked in the note.
- **Row IDs**: PT-A (purchases), PT-B (lending), PT-C (teaching), PT-D (vehicles and range).

## 3. Table A — Purchases and costs

| row | locator | item | price or cost as shown | buyer | payer / funder | how shown | grade | note |
|---|---|---|---|---|---|---|---|---|
| PT-A01 | V01/0056 | Chiaki's tent, ordered online | 980円 (税込) caption; catalogue tents 3万9千–6万3千 read out | Chiaki | Chiaki; funding not shown | caption + dialogue | VERIFIED | Cheap online purchase set against catalogue prices that Nadeshiko reads out. |
| PT-A02 | V01/0065, 0073 | Fumoto campsite fee, tent only, arrival by bicycle | 2千円 | Rin | Rin (own report 「2千円も払ったし」); source of money not shown | dialogue (reception) + thought | VERIFIED | Rin later recalls fretting over this fee (PT-A07). |
| PT-A03 | V01/0072 | Firewood and fire-stand rental, considered and declined | 薪一束500円; three bundles a day = 1500円; with rental 2500円 | Rin (declines) | — | thought | VERIFIED | Rin decides to cover up with her sleeping bag instead: a cost-driven refusal. |
| PT-A04 | V01/0129–0133 | Sleeping-bag options researched by the club | summer bag 780円 (税込) caption; synthetic winter bag 「安くて5千円」; bag cover ¥5000 | club (research only) | — | caption + dialogue | PROBABLE (sheet only) | Leads to improvised insulation (PT-B02). |
| PT-A05 | V01/0144 | Chiaki's winter bag, plus one more tent | 冬用シュラフ 3980円 (化繊) caption | Chiaki | Funding not shown | caption + dialogue 「何とか手に入れた」 | VERIFIED (purchase); UNCERTAIN (funding) | — |
| PT-A06 | V01/0146 | Campsite for the club's first camp | 1泊1000円; firewood free | Chiaki (booking) | Not shown | dialogue | VERIFIED | Chiaki chose the site for cheapness (free firewood). Reached by train and a 4 km walk (PT-D04). |
| PT-A07 | V01/0159 | Café meal, Nagano trip | ボルシチ (drink set) ¥1300 on menu | Rin | Rin; her thought 「今はバイト代が入ったばかり」 | menu + thought | VERIFIED | Rin links the treat to new wages and contrasts it with her stinginess at Fumoto (PT-A02, PT-A03). |
| PT-A08 | V01/0170 | Day-camp fee | 300円 | Rin | Rin (not shown handing it over) | dialogue (staff) | VERIFIED | Rin: 「デイキャン安し」. |
| PT-A09 | V01/0173 | Compact chair, wanted and not bought | ¥13,000 (税抜) | Nadeshiko (wants) | — | caption + reaction 「たかい!!」 | VERIFIED | Price blocks a desire. |
| PT-A10 | V01/0174 | Nadeshiko's winter sleeping bag | Not shown | Nadeshiko (own thought 「冬用シュラフも買ったし」) | Not shown | thought | VERIFIED (purchase); UNCERTAIN (funding) | Used in PT-C03. |
| PT-A11 | V02/0010 | 温玉揚げ snack | 120円 caption | Chiaki, Aoi and Nadeshiko (all three drawn eating; Nadeshiko proposes, Aoi agrees) | Not shown | caption + dialogue | VERIFIED (price, buyers); UNCERTAIN (payer) | [corrected after review] |
| PT-A12 | V02/0062–0064 | Rin's compact fire grill, ordered (online is inferred; the page says only that it was ordered before Nagano) | Not shown | Rin (「買っちった」, sheet) | Rin, PROBABLE | dialogue | VERIFIED (purchase, 0062) | Ordered before the Nagano trip. |
| PT-A13 | V02/0068 | Imagined bill for a yakiniku camp | 「3万5千円」 (joke) | — | — | imagined dialogue | VERIFIED | Comic price anxiety; no transaction. |
| PT-A14 | V02/0070 | Nagano souvenir sweets for Nadeshiko | Not shown | Rin | Rin | dialogue | VERIFIED | A gift. Ena urges Rin to hand it over herself. It is handed over at V02/0074 (sheet). |
| PT-A15 | V02/0111–0112 | Tent styles and ground sheet, price knowledge | 「お高いですが (2万位から)」 applies to the quick-pitch variants only (one-side-insertion sleeve tents and reduced-hook hanging tents), not to sleeve tents in general; a 500円 leisure sheet 「で十分」 | — | — | caption + Rin's dialogue | VERIFIED | Rin gives the cheap substitute (PT-C04). |
| PT-A16 | V02/0124–0125 | Briquette charcoal (成型炭) given by a veteran camper | caption: 一箱400円前後 | — (gift) | The helper (gives it) | caption + conduct | VERIFIED | See PT-B05 and PT-C05. |
| PT-A17 | V02/0160–0161 | Chiaki's discount haul at ツカモト, Kofu | itemised: fork and spoon 各90円, skillet 460円, bowl 700円, trivet 190円, mat 370円, table 470円; 計2370円 (Aoi guessed 7–8千) | Chiaki (own report 「オトナ買い」) | Chiaki; funding not shown | captions + dialogue | VERIFIED | Followed by a finishing lesson from a book (PT-C06). |
| PT-A18 | V03/0014 | Candle gas lamp at Caribou, seen and not bought | 4690円 (税込) price card | Nadeshiko 「お金ためてまた来ます」 | — | price card + dialogue | VERIFIED | Becomes her wage goal (PT-A27); bought at PT-A36. |
| PT-A19 | V03/0020, 0029 | Silver mats | 特価600円 sign; 「600円の銀マットしか買えへん」 | Aoi and Chiaki, PROBABLE | Not shown | sign + dialogue (speaker PROBABLE Aoi) | PROBABLE | At 0029 both carry rolled mats out of the shop; the payment is not shown. |
| PT-A20 | V03/0029 | Minobu manju | 一個65円; Nadeshiko 10 (half for her family), Chiaki 3, Aoi 3 | each for herself | each, PROBABLE | dialogue (clerk) | VERIFIED (order); PROBABLE (payment) | — |
| PT-A21 | V04/0009 | Fire-pit set, about to be ordered and abandoned | コミコミ3万 (stand ¥20,000 + grill and base ¥5,000 each, illustrated) | Chiaki (aborted) | Would have been wages: 「バイト代入った全能感」 | dialogue + illustration | VERIFIED | Chiaki's own account of backing out. |
| PT-A22 | V04/0010 | Chiaki's fire pit, chosen instead | 年末セールで4500円 | Chiaki | Chiaki's wages, PROBABLE (from the 0009 context) | dialogue | VERIFIED (price); PROBABLE (funding) | Aoi: 「結構奮発した」. |
| PT-A23 | V04/0010 | Ena's アルピニスト800 sleeping bag | ¥45,000 (税込) caption | Ena (researched and ordered) | **Ena's father**, by Ena's report: 「お父さんがお金出してくれて」 | caption + own report | VERIFIED | The father's reason, quoted by Ena: outdoor activity is a good experience. The largest V01–V06 family-funded item. |
| PT-A24 | V04/0059 | A5-grade beef dinner, provided by Aoi's side | Not shown | Not shown | Not shown | dialogue | VERIFIED (talk); UNCERTAIN (funder) | Rin: 「高すぎて気を使う」. This is her stated motive for PT-A25. |
| PT-A25 | V04/0061, 0065 | Firewood bought at a roadside stall, 3 bundles | 1束300円 (vs 430円 at the campsite) | Rin | **Rin**: 「ここは私払うよ 夕飯ごちそうになっちゃうし」 | price sign + dialogue | VERIFIED | Reciprocity payment. Chiaki at 0066 (sheet): Rin both carries the wood and pays for it. 21 kg on the scooter (PT-D05). |
| PT-A26 | V04/0119 | Replacement gas (2 cans) and a tube; Toba also asks for sake | Not shown | Rin (errand) | Nadeshiko offers: 「お金出すから」; settlement not shown | dialogue | VERIFIED (arrangement); UNCERTAIN (payment) | Rin turns down the sake: 「未成年だから買えません」. Extends CM130. |
| PT-A27 | V05/0013 | Nadeshiko's New Year-card delivery job; goal set | — | Nadeshiko | Own wages, by her report | dialogue | VERIFIED | Target: the gas lamp (PT-A18). Job lead from Ena (PT-C09). Extends CM131–132. |
| PT-A28 | V05/0038, 0041 | Lodging paid by Rin's mother; tea errand | tea 「2千円分」; mother: 「1000円多く渡したでしょ」 | Rin | **Rin's mother**: 「宿泊代出してあげるから」 | dialogue + messages | VERIFIED | Rin thinks the night's site is expensive, so this helps. The extra ¥1,000 is for the café upstairs (ER-020). |
| PT-A29 | V05/0049 | Free (unassigned) site, 磐田市, Dec 31 | 3540円 | Rin | The mother's lodging money, PROBABLE (via PT-A28) | dialogue (reception) | VERIFIED (fee); PROBABLE (funder) | The site is unnamed on the page (ER-021). |
| PT-A30 | V05/0117–0120 | Hamana-ko eel lunch | menu 特上3800 / 上2800 / 並1400円; Rin's remaining cash 1290円 (caption, sheet) | Nadeshiko produces a ¥10,000 note at the table; payment at the register is not drawn | **Nadeshiko's father**, by her report (「なでしこがいつも世話になってる」) | menu + conduct + report | VERIFIED | Rin cannot afford it; she accepts: 「ごちそうさまですっ」. Extends CM55. |
| PT-A31 | V06/0008 | Chiaki's hexagon tarp | ¥6,000 | Chiaki 「買っちったぜ」 | Chiaki's wages, PROBABLE (chapter frame: what to buy with wages) | dialogue | VERIFIED (purchase) | ER-024: the tarp is Chiaki's, not Nadeshiko's. |
| PT-A32 | V06/0019 | Ena's dog tent for Chikuwa, ordered | ¥10,000 (税込) | Ena | Ena's wages, PROBABLE: Aoi's message asks what the two will buy 「バイト代で」 and Ena answers with this | caption + dialogue + message | VERIFIED (order); PROBABLE (funding) | CM133. Ena's wage source is PT-A48. |
| PT-A33 | V06/0022 | Rin saving | — | Rin 「次のキャンプ資金かな」 | Own | dialogue | VERIFIED | She has no purchase in mind and saves instead. |
| PT-A34 | V06/0043–0044 | Restaurant dinner, Sakura and Nadeshiko | 大海老天重 ¥1,700 (sheet); bill 3400円 | — | Sakura, PROBABLE: she jokes that Nadeshiko should treat her on payday, then says 「冗談よ」 | menu + dialogue | VERIFIED (bill); PROBABLE (payer) | Nadeshiko had earmarked her pay for the lamp and camping. |
| PT-A35 | V06/0045 | Restaurant part-time job lead | 時給800円~ 高校生OK (sign) | — | — | sign + Sakura's report | VERIFIED | Sakura relays the vacancy; Nadeshiko: 「やります」 (PT-C10). |
| PT-A36 | V06/0046 | Candle gas lamp plus spare globe at Caribou | 「2点で7370円」; paid with a ¥10,000 note | Nadeshiko | **Nadeshiko**; her wages, PROBABLE (payday at 0044) | clerk speech | VERIFIED (payer) | Completes the chain PT-A18 → PT-A27 → PT-A36. |
| PT-A37 | V08/0014 | Wage work for the Izu trip and firewood | — | Chiaki | Own wages | dialogue 「薪代も稼がねーと」 | VERIFIED | Follows the missed free firewood (ER-027). |
| PT-A38 | V08/0021–0022 | Pooled gift tableware for Nadeshiko and Aoi | ¥3000 (税込) each (sheet); 「2個で6000円だから1人2000円ずつ」 | Chiaki buys at Caribou | Rin, Chiaki and Ena, ¥2,000 each; Rin: 「明日お金渡すよ」 | chat messages | VERIFIED | Rin computes the shares and Chiaki buys (CR78/ER-028). Repayment is promised, not shown. |
| PT-A39 | V08/0031–0034 | Scooter rack and phone holder; service by the shop | Not shown; caption 点検整備洗車済 | Rin (parts, PROBABLE) | Parts: Rin, PROBABLE. Servicing: father arranges it, payer not shown | parcel + dialogue | VERIFIED (service, 0034); PROBABLE (parts, sheet) | Extends CM58. |
| PT-A40 | V08/0156 | Designated-driver service after Toba drinks | Not shown | Toba (arranges, PROBABLE) | Not shown | conduct + caption | VERIFIED (service used); UNCERTAIN (payment) | CR81/ER-031 calls it "paid". Payment follows from the kind of service but is not drawn. |
| PT-A41 | V11/0062 | Firewood at the campsite office | Not shown (sheet: 管理棟で購入) | Nadeshiko | Not shown | caption | PROBABLE (sheet only) | — |
| PT-A42 | V11/0078 | Ayano's camping kit (down bag, mountain tent, air mat, headlamp) | Not shown; 「全部中古だからそこまでかからなかった」 | Ayano | Ayano, PROBABLE | own report | VERIFIED | A used-market strategy; compact gear is costly. CM19. |
| PT-A43 | V14/0109 (→ V13/0097–0099) | Ema's drawing tablet | Price unknown on the pages opened. CM140's ~¥10,000 is the phone-linked pen tablet she already uses in V13 (V13/0098), not this proper drawing tablet. Here: parents paid half as an 入学祝い, and she plans to repay the rest with wages | Ema | **Parents (half) and Ema's future wages**, by her own report | own report | VERIFIED (funding report) | Follows the wish at CM140 (V13/0098) for a proper tablet, which she then called too expensive; it does not take CM140's price. She has no job yet. Rin: 「この辺求人少ないから」. |
| PT-A44 | V14/0114 | Mei's used road bike | 「中古だけどコミコミで12万円」 | Mei | **Mei's mother**, by Mei's report: 「お母さんに頼んで買ってもらった」; the refunded commuter rail pass is part of the case made | own report | VERIFIED | Justified as three years of commuting by bicycle. BA-082. |
| PT-A45 | V02/0089 | Aoi's supermarket job (wage source) | — | Aoi 「先週から」 | Own wages | conduct (at the till) + dialogue | VERIFIED | First wage source shown in V01–V02. Rin: 「バイトがんばってね」. |
| PT-A46 | V02/0102 | Hot chai | ¥400 sign; clerk 「はい 400円です」 | Sakura | Sakura (adult, for herself) | sign + clerk speech | VERIFIED | Minor. |
| PT-A47 | V02/0170 | Bus to 笛吹公園, learned of afterwards | 「片道100円」 | — (not taken) | — | Chiaki's report | VERIFIED | Aoi regrets carrying the luggage uphill; Chiaki: a little hardship 「記憶に残る」. The fare was unknown at the time, so this is not a chosen trade of effort for money. Also a range note. |
| PT-A48 | V09/0023 | Ena's convenience-store job near Nadeshiko's home (wage source) | — | Ena | Own wages | Nadeshiko's report (from her mother) + Ena's confirmation 「ついにバレたか」 | VERIFIED | — |
| PT-A49 | V09/0024 | Why Ena works | — | Ena | — | dialogue | VERIFIED | Nadeshiko: 「キャンプってやっぱりお金かかる」; Ena: 「それもあるんだけど」, then the car licence (PT-D18). Money is still named in V09. |
| PT-A50 | V09/0092 | Ise-ebi for the group's risotto stock | Not shown | Toba | **Toba** (adult), by Rin's report 「先生が買ってくれた伊勢エビ」 | own report | VERIFIED | Toba funds group food, not only transport. |

## 4. Table B — Lending and borrowing

| row | locator | item | from → to | returned / kept / unknown | grade | note |
|---|---|---|---|---|---|---|
| PT-B01 | V01/0060–0062 | Pole repair pipe from the lost-property box | lost-property box via Ena → club (for Chiaki's 980円 tent) | unknown | VERIFIED | The fix is Rin's idea, relayed by Ena (PT-C01). |
| PT-B02 | V01/0135–0137 | Aluminium foil (「理科室で借りてきた」), bubble wrap and cardboard (「もらって」) | school science room and office → club | unknown | PROBABLE (sheet only) | Improvised insulation in place of a ¥5,000 bag cover (PT-A04). |
| PT-B03 | V01/0094–0095 | Stick-on hand warmers ↔ hot pot | Rin → Nadeshiko (warmers); Nadeshiko's pot is 「あの時のお返し」 for the curry noodles | consumed | VERIFIED | Reciprocal exchange (ER-008). Nadeshiko's 「1500円??」 at 0094 has no shown referent: UNCERTAIN. |
| PT-B04 | V02/0117 | Grandfather's used camping gear | grandfather → Rin (winter of her first middle-school year) | kept | VERIFIED (Rin's own report) | The material origin of Rin's hobby. |
| PT-B05 | V02/0124 | 成型炭 | unnamed veteran camper → Rin and Nadeshiko | consumed | VERIFIED | A gift, with instruction (PT-C05). |
| PT-B06 | V08/0011 | 7-seat minivan | Toba's younger sister → Toba | unknown (implied return) | VERIFIED (Toba's statement of plan) | Carries the Izu group (PT-D08). |
| PT-B07 | V08/0019 | Unused windscreen | Rin's grandfather → Rin | kept (fitted, V08/0031–0036 sheet) | VERIFIED (offer and acceptance) | CM57–61. |
| PT-B08 | V09/0136 | Capybara plush, offered | Akari → Rin | declined: 「それは遠慮しとくよ」 | VERIFIED | CR85/ER-034: Akari is the one concerned. |
| PT-B09 | V10/0136 | 125cc three-wheel loaner (代車) while Rin's scooter has its yearly inspection | inspection shop (via father) → Rin | unknown | VERIFIED | Special episode; its status is OPEN (ER-039). |
| PT-B10 | V11/0063 | Rin's fire-stand set and hatchet | Rin → Nadeshiko: 「これなでしこに預けとくよ」 | unknown in the pages read | VERIFIED | Rin will arrive late. Nadeshiko uses the hatchet at once (PT-C15). |
| PT-B11 | V14/0109 | Half the tablet price, to be repaid | parents → Ema | repayment planned, not shown | PROBABLE (the reading of 「バイトして返す」 as a loan of the other half) | PT-A43. |
| PT-B12 | V14/0135, 0137 | Sleeping bag and mat | Nadeshiko → Mei: 「私の寝袋とマット貸してあげるよ」 | unknown in the pages read | VERIFIED | Nadeshiko herself cannot come because of work. |
| PT-B13 | V14/0138; V15/0078 | Car space for all the luggage, and later the bikes | Toba (with Chiaki) → Aoi and Mei | n/a (service) | VERIFIED | Mei's bike has no rack yet (PT-D15, PT-D16). |

## 5. Table C — Teaching chains

| row | locator range | teacher → learner | skill | form | learner's later use (locator) | grade |
|---|---|---|---|---|---|---|
| PT-C01 | V01/0060–0062 | Rin → Ena → club | Emergency repair of a broken pole with a repair pipe | verbal (Rin's explainer to Ena); relayed by Ena with the material | Club repairs the tent; Ena credits 「あそこの子に聞いた」 (0062) | VERIFIED |
| PT-C02 | V01/0129–0137 | club members (self-taught), explainer captions | Sleeping-bag types and improvised insulation | book/explainer, peer talk | Foil, bubble wrap and cardboard gathered (0135–0137) | PROBABLE (sheet only) |
| PT-C03 | V02/0044 | Rin → Nadeshiko | A warmer at the feet of the winter bag | message | Nadeshiko: 「やってみるよー」; use not shown | VERIFIED (advice); UNCERTAIN (use) |
| PT-C04 | V02/0109–0112 | Rin → Nadeshiko | Tent styles; ground sheet (clean, easy packing, tear protection); a 500円 leisure sheet is enough | verbal + example (Rin's tent) | Chiaki recalls Rin's ground sheet as needed and Nadeshiko agrees (V06/0012) | VERIFIED (lesson and uptake) |
| PT-C05 | V02/0121–0126 | unnamed veteran camper → Rin and Nadeshiko | Binchotan is hard to light; light briquettes first, crush them and spread, then lay the binchotan on top | correction + demonstration + verbal + given material | No independent later use shown. 「すぐついちゃった」 (0125) is a reaction during the camper's demonstration (who holds the lighter is not identifiable); the binchotan catches at 0126 under the helper's procedure | VERIFIED (demonstration); later use not shown [corrected after review] |
| PT-C06 | V02/0167–0168 | Aoi (「何かで読んだ」) → Chiaki | Finishing a wooden bowl with sanding and olive oil; skillet seasoning | book knowledge relayed verbally; Chiaki's explainer for the skillet | Chiaki: 「今からやるぞ!!」; sanding and oiling follow (0168, sheet) | VERIFIED (relay); PROBABLE (execution) |
| PT-C07 | V03/0127–0130 | **Chiaki (novice) → Rin (experienced)** | A road-closure sign is probably out of date, so try the road | message/phone call | Rin gets through and thanks her (0129–0130) | VERIFIED (advice, 0128); PROBABLE (outcome, sheet) |
| PT-C08 | V03/0020 | Aoi, PROBABLE → club | Mat types (explainer) | verbal + explainer | Mats bought (PT-A19) | PROBABLE |
| PT-C09 | V04/0101 → V05/0005–0013 | Ena → Nadeshiko | How to get a short-term job: the lead and 「まずネットでエントリー」 | verbal instruction | Nadeshiko works the New Year-card delivery (V05/0013 full; 0007–0012 sheet) | VERIFIED (CM129, CM131) |
| PT-C10 | V06/0045 | Sakura → Nadeshiko | A job lead not yet in the job magazines | verbal | Nadeshiko: 「やります」; the job itself not opened | VERIFIED (lead); UNCERTAIN (uptake beyond assent) |
| PT-C11 | V05/0014 | camp videos → Ena → Nadeshiko | Tents and snow | video self-study, then peer explanation | Ena considers buying a tent; buys a dog tent instead (V06/0019) | VERIFIED (CM132) |
| PT-C12 | V07/0016–0018 → V07/0031–0033 | Rin → Nadeshiko | Solo-camp precautions: signal coverage; tell family where you are going (「ダメだろ」 when Nadeshiko hesitates); research; weather; a −10℃ bag | verbal instruction with numbered captions | Nadeshiko tells Sakura; Sakura installs a monitoring app and Nadeshiko messages on arrival (V07/0032) | VERIFIED |
| PT-C13 | V08/0019 → V08/0031–0036 | grandfather → Rin; father → Rin | Windscreen for long rides; maintenance rationale (「いざという時自分にも人にも迷惑」); fitting the rack with a wrench; don't look at the phone while riding | advice + material; delegated practice under supervision | Rin fits the rack (0034 assignment; 0036 completed, sheet) | VERIFIED (0019, 0034); PROBABLE (completion) — extends CM57–59 |
| PT-C14 | V09/0005–0006 | Rin → Akari | Lighting a fire, thin sticks first and then thicker wood | verbal, learner's hands | Akari lights her first fire herself: 「自分でつけるのは初めて」 | VERIFIED (BA-054) |
| PT-C15 | V11/0063–0066 | Rin → Nadeshiko (Rin's knowledge reported as hearsay: 「…らしいから」) | Batoning to split wood; Rin's own earlier forceful chopping corrected | earlier verbal instruction, recalled; caption explainer | Nadeshiko batons (0064) and splits the wood (0065–0066, sheet) | VERIFIED (0064); PROBABLE (result) |
| PT-C16 | V13/0016–0020 | returning campers and grandfather (recalled) → Rin | Leave-no-trace maxim | verbal; recalled rule | — | Record only (CM23 corrected, CR105/ER-048); not re-opened here |
| PT-C17 | V14/0137 | Chiaki, Nadeshiko and Aoi (「たまに予定を合わせて…」) → Mei | Club norm: go with whoever is free; solo trips are fine | verbal | Mei's first camp goes ahead without Nadeshiko (V15) | VERIFIED (norm stated) |
| PT-C18 | V04/0119 | **Rin (student) → Toba (teacher)** | Refuses to buy sake: 「未成年だから買えません」 | correction | — | VERIFIED (a rule correction, not a camping skill) |
| PT-C19 | V09/0099 | Rin's mother → Rin → Nadeshiko | Thin vaseline on the face against drying while riding (「お母さんに教えてもらって」) | family advice relayed verbally to a peer | Nadeshiko links it to Rin's mother having ridden; she mentions her 年賀状 job dryness. Use not shown | VERIFIED (advice and stated source) |

## 6. Table D — Vehicle and range limits

| row | locator | limit, licence or vehicle | who depends on whom | grade | note |
|---|---|---|---|---|---|
| PT-D01 | V01/0065, 0170 | Rin arrives by bicycle (before the moped) | — | VERIFIED | 「自転車が一台」 at reception. |
| PT-D02 | V01/0143 | Newly licensed; told to avoid dangerous roads | Rin, warned by a woman PROBABLY her mother | VERIFIED (speech); PROBABLE (speaker) | 「免許取りたて」. |
| PT-D03 | V02/0008 | 40 km still to go; she judges the distance rash for a new licence; beginner mark; 2℃ | Rin (self-assessment) | VERIFIED | Range doubt in Rin's own thoughts. |
| PT-D04 | V01/0144–0146 | Club travels by train and walks 4 km (50 min) to the site | — | VERIFIED | No vehicle access. |
| PT-D05 | V01/0093; V02/0081, 0116 | Sakura drives Nadeshiko (V01), and both Nadeshiko and Rin with Rin's wood and charcoal (V02) | Nadeshiko and Rin → Sakura | VERIFIED (0093, 0081); PROBABLE (0116, Rin's thanks, sheet) | — |
| PT-D06 | V04/0066 | 21 kg of firewood carried on the scooter | Rin carries for the group | PROBABLE (sheet only) | One bundle left for Chiaki to bring. |
| PT-D07 | V05/0088 | Iced roads: the scooter cannot get home | Rin and her scooter → grandfather's van | VERIFIED | CM54; she gains two free days. |
| PT-D08 | V07/0013 | Nadeshiko thinks about a licence; expects family objection; Rin turns down a joke about towing a trailer on the moped (too heavy) | Nadeshiko → family consent | VERIFIED | Nadeshiko's own forecast that her family would object. |
| PT-D09 | V08/0010–0013 | Toba's own car seats 4; she borrows a 7-seat minivan; Rin opts for the moped; Toba: 「無理はしないで」 | club → Toba (driver) | VERIFIED (0011); PROBABLE (0010, 0013) | PT-B06. |
| PT-D10 | V08/0019, 0031–0036 | Long-distance comfort and load fixes (windscreen, rack, phone holder, USB charging) | Rin → grandfather and father | VERIFIED (0019, 0034) | CM57–61. |
| PT-D11 | V08/0156 | Driver has drunk; a designated-driver service drives the group | group → 代行 service | VERIFIED | ER-031. |
| PT-D12 | V09/0136 | A moped may not use the 修善寺道路; Rin rides home alone; Chiaki offers to take over, and Rin replies 「免許持ってねえだろ」 | Rin (alone) | VERIFIED | CR85/ER-034. |
| PT-D13 | V10/0135–0137 | Father reports that Rin has a small two-wheeler licence (小型二輪), so the 125cc three-wheeler is legal for her | Rin → father's arrangement | VERIFIED (speech) | Special episode; status OPEN (ER-039). Not used here as main-line evidence. Plate 376-66 elsewhere (BA-077). |
| PT-D14 | V11/0078 | Motorbike capacity forces compact, costly gear | Ayano (rider) | VERIFIED | Rin agrees: 「わかる」. |
| PT-D15 | V14/0138 | Toba drives all the luggage, with Chiaki riding along; the cyclists ride unloaded | Aoi and Mei → Toba | VERIFIED | ER-054: Chiaki rides with Toba. |
| PT-D16 | V15/0073–0078 | Give-up about 9 km short of the site; Toba makes two round trips | Aoi and Mei → Toba | VERIFIED (0078: Aoi apologises for 「2往復」) | ER-055. Day two luggage again goes in Toba's car (V15/0131, sheet). |
| PT-D17 | V14/0114 | Bike bought in place of the rail commuter pass | Mei → mother | VERIFIED | Mobility substitution (PT-A44). |
| PT-D18 | V09/0024 | Ena wants a car licence at 18: travel with a dog by bicycle or train 「限界がある」 | Ena (aspiration) | VERIFIED | CM14 (licence as future aspiration). |

## 7. Summaries

### 7.1 Who pays for what

Small, everyday costs are shown as prices, but the payer is usually not drawn. That the characters pay these themselves is an inference from who orders or uses the item, not something the pages show:

- fees of ¥300–¥2,000 (PT-A02, PT-A08; Rin's own report of paying at PT-A02);
- snacks and manju (PT-A11, PT-A20; payer not shown or PROBABLE);
- discount gear (PT-A01, PT-A17).

These are often weighed aloud and sometimes refused (PT-A03, PT-A09).

Wage sources are shown for four of the club members:

- Aoi at the supermarket (PT-A45);
- Chiaki at the liquor store (V03/0027; PT-A37);
- Nadeshiko's delivery and restaurant jobs (PT-A27, PT-A35);
- Ena at a convenience store (PT-A48).

Rin's bookstore work appears only on sheets (V05/0022–0024), plus her own reference to new wages (PT-A07).

Gear that marks a step up is bought with wages. The pages show this chain directly for Nadeshiko's lamp (PT-A18 → PT-A27 → PT-A36). Wage funding is PROBABLE, not shown, for:

- Chiaki's fire pit and tarp (PT-A22, PT-A31);
- Ena's dog tent (PT-A32).

The largest sums come from family, by the characters' own reports:

- Ena's ¥45,000 bag, from her father (PT-A23);
- the ¥10,000 eel money, from Nadeshiko's father (PT-A30);
- Rin's lodging, from her mother (PT-A28);
- Mei's ¥120,000 bike, from her mother (PT-A44);
- half of Ema's tablet, from her parents (PT-A43).

Gear also passes between generations: Rin's starting kit from her grandfather (PT-B04), and the windscreen (PT-B07).

Adults outside the family also pay. Toba buys the group's ise-ebi (PT-A50), and Sakura PROBABLY pays for the dinner (PT-A34).

Range beyond a 50cc moped or a bicycle depends on others' vehicles and driving:

- Sakura (PT-D05);
- the grandfather's van (PT-D07);
- Toba with a borrowed minivan and later her own car (PT-D09, PT-D15, PT-D16);
- a designated-driver service (PT-D11).

Among peers, costs are split or repaid where the pages show it (PT-A25, PT-A38).

Where the evidence cannot decide:

- For many purchases the page shows no payer (PT-A05, PT-A10, PT-A11, PT-A20, PT-A26, PT-A34, PT-A40).
- The pages never say whether Rin's fees come from wages or from an allowance.
- Whether the promised repayments (PT-A38, PT-B11) happen is not shown in the pages read.

### 7.2 How competence passes on

Instruction is mostly peer-to-peer and verbal. It often comes with a cheap substitute (PT-C04) or with the material itself (PT-C01, PT-C05).

The learner's later use is shown, as VERIFIED or PROBABLE, in 7 of the 19 chains, about a third: PT-C01, C04, C07, C09, C12, C14 and C15. PT-C05 is a demonstration with no independent later use shown. In C02, C06 and C08 the use rests on a sheet only or is not drawn.

The direction of teaching is not fixed:

- A novice corrects the experienced Rin on a road closure (PT-C07).
- A stranger corrects Rin's charcoal method, by demonstration (PT-C05).
- Rin, the student, corrects her teacher on buying alcohol (PT-C18).
- Rin's own batoning lesson is second-hand (「らしい」) and revises her earlier technique (PT-C15).

Knowledge also enters from other sources:

- books and video (PT-C06, PT-C11);
- family adults, who teach scooter maintenance as a shared task in which Rin does part of the work (PT-C13);
- a family-to-peer relay: Rin's mother's vaseline advice, passed on by Rin to Nadeshiko (PT-C19).

Where the evidence cannot decide:

- Whether advice was used is often left off the page (PT-C03, PT-C10, PT-C19).
- The source of the cadence advice in Mei's test ride (V14/0112–0113) was seen only on a sheet and is not ledgered.
- Nothing here measures skill. These are depicted transfers, not certified competence.

### 7.3 Does scarcity move from money towards time?

In V01–V06 the pages read are dense with prices, and money decides choices: refusals, deferrals, wage goals, discount buying. Time pressure is present early too. Chiaki reports 「時間貧乏」 while working her V05 holiday shifts (V05/0021, CM53), so her time scarcity is caused by earning money.

Money is still named in V08–V09:

- Chiaki works to earn 薪代 for the Izu trip (PT-A37). This is money scarcity, not time scarcity.
- Nadeshiko says camping costs money, and Ena partly agrees (PT-A49).
- Toba buys food for the group (PT-A50).

The clearest time evidence is V14/0137 (PT-C17). There the club states as a rule that wage-work schedules rarely line up, so they go with whoever is free, and Nadeshiko misses Mei's first camp for work (PT-B12). Here time is scarce *because of* wage work. The two scarcities are linked, not successive.

Money still binds newcomers in V14:

- Ema's job search and repayment plan (PT-A43);
- Mei's parent-funded bike (PT-A44);
- Rin's comment that local jobs are scarce, which recurs from V03/0027 to V14/0109.

Where the evidence cannot decide: this ledger samples anchor pages and does not count prices per volume, so it cannot confirm BA-140's density figures. The evidence supports two points at most:

- For the original members, wage work increasingly costs schedule time.
- Money remains a named constraint through V09 and for newcomers in V14.

It does not support money being replaced by time. Whether the pattern continues in V16–V19 is outside this reading.

## 8. Disagreements with project records

1. **Scope brief and reconciliation §7.3, "CM01–CM33".** The brief and `YURUCAMP_BLIND_AUDIT_RECONCILIATION.md` line 1156 say CM01–CM33 serve V01–V15. The competence ledger actually runs CM01–CM140. Rows CM53–CM61 and CM128–CM140 cover V04–V14.
2. **Reconciliation line 1156, "purchasing has no V01–V06 price row".**
   - As a description of Doc 07 and CM01–CM33, it may hold.
   - But the CM ledger itself has V05–V06 price content: CM55 (¥1,290) and CM133 (¥10,000).
   - The pages hold at least 30 shown V01–V06 prices (Table A, PT-A01 to PT-A36).
3. **BA-027 locator.** BA-027 cites V04/0059 for the firewood purchase. Raw V04/0059 is the A5-beef conversation. The firewood stall begins at raw V04/0061 (printed p.59), and Rin offers to pay at raw V04/0065. This is probably a mix-up between printed and raw page numbers. Follow the raw pages given in PT-A24 and PT-A25.
4. **ER-021 confirmed.** The V05 Dec 31 site is an unnamed free site in 磐田市, ¥3,540 (V05/0049). The original record's "Nagisaen" naming has no support on the page.
5. **CR81 / ER-031, "paid designated driver".** The service is shown (V08/0156), but payment is not drawn. "Paid" follows from the kind of service and is inferred.
6. **CM140, extended rather than contradicted.** V14/0109 adds the funding of the proper tablet Ema wanted at CM140: the parents paid half as an entrance gift, and the rest is to be repaid from wages. CM140's ~¥10,000 price belongs to the earlier phone-linked pen tablet, so the new tablet's price is unknown (corrected 2026-12-21 after PR review).

## 9. Coverage limits

- **Pages opened.** 90 distinct pages were opened at full size, seven of them during the review response, and 65 contact sheets were swept. Coverage is anchor-based, not page-complete:
  - V01–V06 are swept densely.
  - V07–V08 are swept partly.
  - **V09 is under-covered relative to its density.** Before the review, the ledger had three V09 rows; the review's sweep found about 20 candidates. Four verified rows have been added (PT-A48–A50, PT-C19, PT-D18).
  - V10–V15 are sampled at known anchors only.
  - V12 (firewood and kei truck), V13 (tablet price and maxim; CM23, CM140) and V10 (Toba's fuel stove, CM16) were not re-opened.
- **Sheet-only rows** are graded PROBABLE at most: PT-A04, A41; PT-B02; PT-C02, C08; PT-D06.
- **Unopened pages within rows:** PT-C12's tips ④–⑤ (V07/0017–0018) and several uptake pages (PT-C06 at 0168; PT-C07 at 0129–0130; PT-C13 at 0036; PT-C15 at 0065–0066) were seen on sheets only.
- **Unchecked leads.** These come from the reviewer's sheet sweep; they were not opened and are not ledgered:
  - V02: 0035 (free firewood; douse the fire), 0036–0037 (wood candle), 0083–0088 (camp food shopping), 0100 (free cart), 0107 (moped to Suwa), 0142 (luggage boat, 1時間500円).
  - V09: 0015 (金目鯛), 0018 (shop staff teach), 0071 (50cc and 30 km/h), 0109 (bike left at the campsite), 0117 (photo bought), 0130 (otoshidama), 0145 (grandfather's advice), 0148 (souvenir spending), 0151 (Sakura drives), 0157–0158 (thank-you gift to the grandfather).
- **Unresolved points:**
  - the referent of 「1500円??」 at V01/0094;
  - payers in PT-A05, A10, A11, A20, A26, A34, A40;
  - whether loans were returned (PT-B01, B06, B10, B12);
  - the V07 missed-firewood pages (ER-027), which were not opened.
- **ER-051 (Aoi's bike from the 高山 aunt) was not verified.** The aunt does not appear on the raw pages opened, V14/0135, 0137 and 0138.
- **V15/0127–0131 was a mislocated seed.** It shows Mei's mother's visit, not Mei's job, and was seen on a sheet only.
- **V16–V19** were not opened.
- **A file outside the role folder:** one image crop of V01/0094 (`v01_0094_bl.png`) was written to the session scratchpad. No other files outside the permitted inputs were opened.

## Review response

The independent review (ACCEPT_WITH_CORRECTIONS) is kept with the working records outside this repository. Each item was checked on the full-size page before being applied.

| # | review item | locator checked | response | change made |
|---|---|---|---|---|
| 1 | PT-A11 names the wrong people | V02/0010 | APPLIED | The eaters drawn are Chiaki, Aoi and Nadeshiko; "Sakura's party" removed. |
| 2 | PT-A15: 「2万位から」 scope | V02/0111 | APPLIED | The price now applies to the quick-pitch variants only. |
| 3 | PT-C05: demonstration, not later use | V02/0125, 0126 | APPLIED | Later-use cell rewritten; C05 removed from the §7.2 later-use list; proportion restated as 7 of 19. |
| 4a | Missed row: Aoi's job | V02/0089 | APPLIED | PT-A45. |
| 4b | Missed row: Sakura's chai ¥400 | V02/0102 | APPLIED | PT-A46. |
| 4c | Missed row: bus 片道100円 | V02/0170 | APPLIED | PT-A47; the fare was learned afterwards. |
| 4d | Missed row: Ena's convenience-store job | V09/0023 | APPLIED | PT-A48. |
| 4e | Missed row: camping costs money; Ena's car licence (CM14) | V09/0024 | APPLIED | PT-A49 and PT-D18 (linked to CM14). |
| 4f | Missed row: Toba's ise-ebi | V09/0092 | APPLIED | PT-A50. |
| 4g | Missed row: vaseline relay | V09/0099 | APPLIED | PT-C19. |
| 4h | Sheet-only leads | — | APPLIED (listed) | Listed as unchecked in §9; not opened. |
| 5 | §7.3: A37 is money; V09/0024; time arises from wage work | V08/0014 (opened earlier), V09/0024, V14/0137 (opened earlier) | APPLIED | A37 reclassified as money; PT-A49 cited; the money–time link stated; conclusion narrowed. |
| 6 | §7.1: wage sources, Toba as funder, small-cost payers inferred | V02/0089, V09/0023, V09/0092 | APPLIED | All three added. |
| 7a | A12 "online" inferred | V02/0062 (opened earlier) | APPLIED | Marked as inferred. |
| 7b | A30 note produced, not paid | V05/0119 (opened earlier) | APPLIED | Wording changed. |
| 7c | A32 funding PROBABLE wages | V06/0019 | APPLIED | Aoi's message asks what the two will buy 「バイト代で」; Ena answers. |
| 7d | C04 uptake upgrade | V06/0012 (opened earlier) | APPLIED | Uptake now VERIFIED. |
| 7e | C17 Aoi as a speaker of the norm | V14/0137 (opened earlier) | APPLIED | Aoi added. |
| 8 | §9: V09 under-covered | — | APPLIED | Stated, with the rows added. |

Items rejected: none.

Row count after corrections: 100 (A 50, B 13, C 19, D 18).

END OF RECORD: LEDGER PURCHASING_TEACHING
