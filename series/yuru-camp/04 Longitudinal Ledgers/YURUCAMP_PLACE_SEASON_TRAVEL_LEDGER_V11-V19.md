---
title: "Yuru Camp Place, Season and Travel Ledger, V11–V19, with the V18–V19 Calendar Decision"
artifact_id: YURUCAMP_PLACE_SEASON_TRAVEL_LEDGER_V11_V19
artifact_type: ledger
series: YURUCAMP
status: active_provisional
source_boundary: Japanese main manga V11–V19 only
source_basis_commit: 7b2b7ef7dc22bf8d90beb8f66d9b3f4bc71b13cb
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
created: '2026-12-21'
updated: '2026-12-21'
---

# Place, season and travel ledger: V11–V19 (PLACE_B)

> **Provenance (2026-12-21).** One principal reader built this ledger from full-size page reading. A separate independent reviewer, who swept all V18 and V19 contact sheets before reading the draft and opened 32 original pages, returned **ACCEPT_WITH_CORRECTIONS** (32 of 40 rows correct; the calendar sequence confirmed but lowered to PROBABLE). The principal answered the review in §8, reopening each page before applying a change. Both roles ran on `claude-opus-5-5` at effort `high` where recorded. Integrated on 2026-12-21 as `active_provisional`; the review response was not itself re-reviewed.

## 1. Purpose and scope

This ledger is the place, season and travel record that Document 08 needs. It also gives the decision on the V18–V19 calendar. It covers the Japanese main manga, Volumes 11–19 only.

Everything here is MANGA_INTERNAL. Geography means geography as the pages show or state it. No real map, calendar, guidebook or distance table was consulted. Where a page names a real place, the name is recorded as printed. That is not a claim about the real place.

The work was done by one principal reader (L-PLACE-B). The reader opened 127 distinct page images at full size, plus one crop of V18/s018: 115 in the first pass and 12 more while checking the review. One contact sheet was viewed as a finding aid only. The page list is kept with the working records outside this repository. The reader's working notes are kept with the working records outside this repository.

Coverage is uneven, by design:
- **Dense:** the V18–V19 Rin/Ayano tour, about 80 pages.
- **Sampled:** V11–V17, about 35 pages, chosen from the project records and contact sheets for place, season and journey content.

§7 states the limits.

## 2. Row conventions

- **Locator.**
  - V11–V15 use the raw CBZ member number, e.g. `V13/0106`.
  - V16–V19 use the EPUB spine position, e.g. `V18/s018`; the printed page number is spine minus 2.
  - Every locator in a row was opened at full size by this reader. A range such as `s132–s135` means the endpoints and any listed pages were opened. Pages between them that are not listed in `opened_pages.txt` were not.
- **Mode.** This says what kind of statement a row records:
  - `SHOWN`: drawn in the panel, including signage drawn in the scene.
  - `SAID`: a character's dialogue or written message about the present.
  - `REPORT`: a character reports something they did not witness on the page, or recalls the past.
  - `CAPTION`: narrator or caption box.
  - `PARA`: paratext, such as a chapter title, author margin note or afterword. Paratext is not a diegetic event. A chapter title is recorded as an editorial label.
  - `INF`: this ledger's own inference.
- **Grade.** The grade applies to who is present or speaking, and to the place or indicator as identified on the page.
  - VERIFIED: settled by the page, through a name, portrait or label.
  - PROBABLE: settled by panel adjacency, costume or context, but not by a name.
  - UNCERTAIN: two or more readings remain.
- **Quotations.** Japanese is quoted only as brief anchors.
- **Counting.** Each event is counted once. Later retellings and revisits are linked in the "revisit of" column, or by row cross-reference.
- **Excluded.** Dreams and imagined images are not counted as events. Examples: the V18/s008 coin-laundry image is imagined, and the dreams named in §7 are excluded.
- **Day numbers.** In V18–V19, D1–D4 refer to the calendar laid out in §5.7.

## 3. Ledger tables

### Table A. Places

| row | locator | place as named on page | type | who is present | activity | how identified (mode) | grade | revisit of |
|---|---|---|---|---|---|---|---|---|
| A01 | V11/0005 | 千頭駅 | other (station) | Nadeshiko | buys a large pork skewer at the station; snow banks | caption line naming the station (CAPTION) | VERIFIED | — |
| A02 | V11/0051 | unnamed suspension bridge and trailhead; signs 「クマ出没注意!」, 「ここから先は登山道」 | road (trail) | Rin, Ayano | cross the bridge, then turn back | signage (SHOWN) | VERIFIED | — |
| A03 | V11/0124 | 夢想吊橋 (caption gives 全長144m, 高さ83m) | other (bridge) | Rin, Ayano | view the bridge; Ayano remarks on its decay | label caption (CAPTION); author margin note (PARA) | VERIFIED | see D01 |
| A04 | V12/0013 | unnamed riverbank firewood distribution point; sign 「ご自由にお持ち帰り下さい」 | other | Chiaki (speaks) and club | free riverside wood | narrator explainer box (CAPTION) and signage | PROBABLE (who is present) | — |
| A05 | V12/0090, V12/0152 | 瑞牆 campsite, in retelling | campsite | Chiaki, Aoi, Ena, in flashback | spring camp; race for the last bus | dialogue 「瑞牆で…」 (SAID/REPORT) | VERIFIED | retold; Aoi calls the framing tale 「デタラメ大盛り」 (0152) |
| A06 | V13/0005 | unnamed road with cherry blossom | road | Rin | spring ride on the moped | drawn (SHOWN) | VERIFIED | — |
| A07 | V13/0068 | 甲府盆地 loop. Seven roads are named, e.g. ウェスタンライン, フルーツライン, みやさか道 | road | Rin | rides a loop around the basin | map and Rin's route list (SHOWN/SAID) | VERIFIED | Rin: 「この道 前にも通った気が」; see A11 |
| A08 | V13/0089 | 富士川公園 | other (park) | Ena with Chikuwa; Chiaki by chat | dog walk | chat messages (SAID) | VERIFIED | — |
| A09 | V13/0106 | 井出駅 → 南部井出キャンプ場 | other (station) → campsite | Chiaki | starts first solo camp on foot | station sign and phone map (SHOWN) | VERIFIED | — |
| A10 | V13/0149 | 身延駅 area (banner みのぶまんじゅう) | town | Aoi | end of a road-bike ride | dialogue 「身延駅まで来てもうた」 and banner (SAID/SHOWN) | VERIFIED | — |
| A11 | V14/0018 | unnamed night viewpoint above the lights of 甲府 | other (viewpoint) | Rin and Nadeshiko speak; a third person is drawn but not identified | night view; Rin's childhood memory | dialogue (SAID/REPORT) | VERIFIED (Rin, Nade); UNCERTAIN (third person) | revisit of Rin's childhood family outings (REPORT). Nade: 「リンちゃんの思い出の風景」 |
| A12 | V14/0140 | ほったらかし温泉キャンプ場 (planned, full) and 雁坂 campsite (the only one free) | campsite | Aoi, Mei and club members in discussion | trip planning | dialogue and booking map marked 満/休/空 (SAID/SHOWN) | VERIFIED (Aoi, Mei); PROBABLE (other speakers) | — |
| A13 | V14/0158 | unnamed roadside start point (shop sign CRESSON 酒 たばこ) | other | Aoi, Mei; Chiaki sees them off | Aoi and Mei cycle off | drawn (SHOWN) | VERIFIED | — |
| A14 | V15/0121 | 雁坂トンネル有料道路 toll gate | road | Rin; Aoi and Mei | chance meeting: 「あおいこんな所で何やってるの?」 | signage (SHOWN) | VERIFIED | intersects C08 |
| A15 | V15/0159 | unnamed fenced overlook with snow on the hills | other | Ena with dog; 瑞浪 (Ema) | conversation about camping and part-time work | drawn; Ema named 「瑞浪さん」 (SAID) | PROBABLE | — |
| A16 | V16/s018 | road sign 富士吉田 / 国道52号 / 本栖 / 下部 | road | Rin, phoning Takeda | establishing shot of Rin's home area | signage (SHOWN) | PROBABLE (that the shot is Rin's home area) | — |
| A17 | V16/s020 | 道の駅伊良湖; 渥美半島 | other (roadside station) | Ayano, by message | reports last week's camp | photo signage in message; Ayano's report (REPORT) | VERIFIED (as report) | — |
| A18 | V16/s021 | 秩父 | town | Rin, by message | reports a trip, with a shrine photo | message (REPORT) | VERIFIED (as report) | — |
| A19 | V16/s052 | 甲府駅 (signage partly visible) | other (station) | Nadeshiko and companions | Gunma trip departs | caption 「5月2日 6時20分」 and signage (CAPTION/SHOWN) | PROBABLE (signage is partial) | — |
| A20 | V16/s057 | 軽井沢駅 (Nade wrongly says 小淵沢) | other (station) | Nadeshiko, Ema (and Ena) | arrival at 10:00 | station sign and dialogue 「いえ軽井沢です」 (SHOWN/SAID) | VERIFIED | — |
| A21 | V16/s083 | unnamed café; the owner recalls 小山町 circuit and a bypass to 河口湖 | shop | owner, Ena, Ema | owner's motoring anecdote | dialogue (REPORT) | PROBABLE (listeners) | — |
| A22 | V17/s005 | 横川 → 高崎駅 → 群馬総社駅 | other (stations) | the three (Nadeshiko, Ena, Ema) | change trains; head for a bus to camp | captions and station signs (CAPTION/SHOWN) | VERIFIED | — |
| A23 | V17/s085 | unnamed hot-spring town street (signs 温泉まんじゅう) | town | Nadeshiko, Ena, Ema | day-2 sightseeing | chapter title 「群馬二日目ぶらり旅」 and shop signs (PARA/SHOWN) | VERIFIED (chapter title); town not named on page | — |
| A24 | V17/s110 | 野反湖 | lake | Nadeshiko, Ena, Ema | final destination of the Gunma trip | caption 「群馬旅行の最終目的地 野反湖に到着」 (CAPTION) | VERIFIED | — |
| A25 | V18/s007 | 佐久間天竜川キャンプ場, 佐久間ダム; sign 月 Tsuki 3km | campsite (planned) | Rin, Ayano, in a 「数日前」 planning flashback | choose the first-night site | map (SHOWN) | VERIFIED | stayed at A27 |
| A26 | V18/s015 | dam/weir on the route; 浜北 (Ayano's position) | road | Rin; Ayano by message | D1 ride | message 「私はまだ浜北の辺り」 (SAID) | VERIFIED | — |
| A27 | V18/s018–s019 | 佐久間天竜川キャンプ場 (受付 sign; permit) | campsite | Rin, Ayano | night 1 (D1). Ayano checks in alone: the booking (「土岐」) and the permit are hers (corrected after review) | signage and permit (SHOWN) | VERIFIED | A25 |
| A28 | V18/s045–s046 | 東栄温泉 (sign); bakery ahead; お爺ちゃんの家; 明日泊まるキャンプ場 | shop / home / campsite (on map) | Rin, Ayano | planning D2 | map labels and signage (SHOWN/SAID) | VERIFIED | — |
| A29 | V18/s052 | tunnel sign 愛知県 / 豊根村; dam lake | road | Rin, Ayano | D2 ride | signage (SHOWN) | VERIFIED | — |
| A30 | V18/s053 | パンのタンバリン | shop | Rin, Ayano | buy bread | shop sign (SHOWN) | VERIFIED | — |
| A31 | V18/s057 (with s012, s141) | **Rin's** grandfather's house, in 愛知 (s012). Corrected after review; the draft said Ayano's | home | Rin, Ayano, grandfather | visit. Rin: 「お爺ちゃん来たよー」, gives a Yamanashi souvenir; Ayano introduces herself as 「リンちゃんのバイク友達」 | dialogue (SAID) | VERIFIED | planned at A56 |
| A32 | V18/s060–s061 | 稲武展望台 (標高1195m signpost) | mountain (viewpoint) | grandfather, in recollection | closed some years ago | signpost in recollection; grandfather's account (REPORT) | VERIFIED (as his account) | linked by Rin at V19/s084 (D18) |
| A33 | V18/s090–s094 | 茶臼山 (chairlift, lookout tower with live camera) | mountain | Rin, Ayano | lift ride and view | signage リフト券売場; dialogue 「へぇ茶臼山」 (SHOWN/SAID) | VERIFIED | grandfather's substitute for A32 (s094) |
| A34 | V18/s101–s103 | small bath building (name not legible on the opened pages) | other (bath) | Rin, Ayano | bath; argue about tomorrow's road (151 or 152) | drawn (SHOWN) | VERIFIED (persons); place unnamed | — |
| A35 | V18/s104, s114, s115, s116; V19/s057 | 売木 campsite on a dam lake (s059 「今日は売木まで」); named 「売木ダムキャンプ場」 by a camper in retrospect (V19/s057) | campsite | Rin, Ayano, other campers | night 2 (D2) | reception dialogue; Rin 「ダム湖なんだ」 (SAID); name in later dialogue (REPORT) | VERIFIED | — |
| A36 | V18/s121 | 道の駅信州阿南 | other (roadside station) | Rin, Ayano | not yet open | caption (CAPTION) | VERIFIED | — |
| A37 | V18/s122 | 道の駅南信濃 | other (roadside station) | Rin, Ayano | not yet open; posing with statues | caption (CAPTION) | VERIFIED | — |
| A38 | V18/s123–s125 | 下栗の里 (sign 信州遠山郷かみむら); おおぎびら展望台 (徒歩約20分) | town / mountain viewpoint | Rin, Ayano | walk to the viewpoint | caption and signage (CAPTION/SHOWN) | VERIFIED | — |
| A39 | V18/s132–s135 | 地蔵峠 (市道上村4号線) | road | Rin, Ayano | blocked | signage (SHOWN) | VERIFIED | D10 |
| A40 | V18/s139 | 矢筈トンネル; map 県道251 / 赤石峠 / 至飯田 | road | Rin, Ayano | barred to ≤125cc | signage (SHOWN) | VERIFIED | D11 |
| A41 | V18/s140 | 赤石トンネル road | road | Rin, Ayano | closed | signage (SHOWN) | VERIFIED | D12 |
| A42 | V18/s143–s144 | 飯田市街 | town | Rin, Ayano | lunch search; coin laundry | road sign and dialogue (SHOWN/SAID) | VERIFIED | — |
| A43 | V18/s150 | 道の駅下伊那マルシェ | other (roadside station) | Rin, Ayano; a dog named くぬぎ | buy souvenirs | caption (CAPTION) | VERIFIED | — |
| A44 | V18/s152–s158; V19/s005–s008 | 天空の池 (target); 大鹿牧場 (reached) | lake (target) / other (former pasture) | Rin, Ayano | forest-road attempt; rest at the gate | map 「天空の池 62分 16km」; caption 「大鹿牧場に到着」 (SHOWN/CAPTION) | VERIFIED | 天空の池 not reached (C17) |
| A45 | V19/s021 | 陣馬形山 (recalled) | mountain | Rin, in recollection | memory of last year's trip | dialogue (REPORT) | VERIFIED | revisit (by memory) of a trip before V11; outside this ledger's span |
| A46 | V19/s022 | 道の駅長谷 | other (roadside station) | Rin, Ayano | croissants sold out (D3) | caption (CAPTION) | VERIFIED | revisited at A50 |
| A47 | V19/s026–s053, s088 | 萱野高原 / 萱野高原自然の家 (former lodge, now the office); entrance sign 「信州 みのわ 萱野高原」 (s035, s088) | campsite | Rin, Ayano, staff, other campers | night 3 (D3); Ayano: 「GWなのに誰もいないじゃん」 (s035) | map label, signage and chapter title 「萱野高原と手抜きメシ」 (SHOWN/PARA) | VERIFIED | see Disagreement X1 |
| A48 | V19/s079–s085 | lookout at 萱野 before dawn (lights below) | other (viewpoint) | Rin, Ayano | night talk; recall 奥浜名湖 tower | drawn; dialogue (SHOWN/SAID) | VERIFIED | revisit by memory of an earlier 3-person visit to the 奥浜名湖 lookout (REPORT) |
| A49 | V19/s100 | 杖突峠; first view of 諏訪湖 | road (pass) | Rin, Ayano | D4 ride | signage; Ayano 「ようやく諏訪湖見えた」 (SHOWN/SAID) | VERIFIED | — |
| A50 | V19/s090–s094 | 道の駅長谷 | other (roadside station) | Rin, Ayano, two campers from 萱野 (four in all) | buy croissants before opening, then sold out again | caption 「道の駅 長谷」 (CAPTION) | VERIFIED (place); PROBABLE (which camper is which) | A46 |
| A51 | V19/s104 | 諏訪 lakeside (a roadside pyramid and sphinx) | lake | Rin, Ayano | D4 ride | caption with distance (CAPTION) | VERIFIED | — |
| A52 | V19/s111 | road from the station to Nadeshiko's home | road | Nadeshiko, Sakura | Sakura drives Nade home | dialogue (SAID) | VERIFIED | — |
| A53 | V19/s113–s119 | なでしこの家 | home | Nadeshiko, her mother, Sakura, Rin, Ayano | riders arrive (D4) | dialogue 「なでしこの家まであと少し」, 「ただいまー」 (SAID) | VERIFIED | goal of C18 |
| A54 | V19/s115 | 丸寿 (a shop) | shop | grandmother, by phone | closing at month end | dialogue (REPORT) | VERIFIED (as report) | D20 |
| A55 | V19/s143 | 道の駅古関; map shows 本栖湖, 甲州いろは坂, route 300 | other (roadside station) | Aoi, Mei | end of a day's stage | signage (SHOWN) | VERIFIED | — |
| A56 | V18/s012 | 「愛知のお爺ちゃん」 (planned visit, in the 「数日前」 planning chat) | home (planned) | Rin, Ayano (chat) | Rin asks to stop and greet her grandfather; Ayano asks if he is the bike rider Rin mentioned; they agree to ask him for detour spots | dialogue (SAID) | VERIFIED | visited at A31 |
| A57 | V18/s050 | road signs 「静岡県 / 浜松市」 and 県道1 「飯田富山佐久間線 佐久間町中部」 | road | Rin (scooter), Ayano (motorbike) | D2 ride out from the 佐久間 area | signage (SHOWN) | VERIFIED | — |

### Table B. Season, date and weather

| row | locator | indicator (brief) | type | who states it | grade |
|---|---|---|---|---|---|
| B01 | V11/0005 | snow banks; winter clothing at 千頭駅 | weather (shown) | drawn | VERIFIED |
| B02 | V11/0124 | snow-capped peaks behind 夢想吊橋 | season (shown) | drawn | VERIFIED |
| B03 | V12/0179 | in-story Mizugaki trip 「3月末」 | date | author afterword (PARA, not diegetic) | VERIFIED (as paratext) |
| B04 | V13/0004 | Ch70 title 「3月31日」 | date | chapter title (PARA) | VERIFIED |
| B05 | V13/0005 | 「最高気温は19度」; 「長い冬が終わってようやく春が来た」 | temperature / felt | caption; Rin's voice | VERIFIED (caption); PROBABLE (Rin's voice) |
| B06 | V13/0089 | 「桜満開」; dog still cold; 「暖かくなってきた」 | season / felt | Chiaki and Ena, by chat | VERIFIED |
| B07 | V13/0135 | 「1週間前」 | day count (flashback opener) | caption | VERIFIED |
| B08 | V13/0146 | snow on the hills while Aoi rides | weather (shown) | drawn | VERIFIED |
| B09 | V14/0018 | 「毎年春になると家族で花見」 | season (recurrent) | Rin (REPORT) | VERIFIED |
| B10 | V14/0140–0141 | 「今週末からGW」; TV 「最大16連休」; campsites full | holiday | club members citing TV | PROBABLE (individual speakers) |
| B11 | V15/0159 | snow on hills; school uniforms | season (shown) | drawn | VERIFIED (as drawn); date not given |
| B12 | V16/s018 | shop closed 「2日から6日まで」 | holiday / date | Takeda | VERIFIED |
| B13 | V16/s019 | 「30日と1日はお店開く」; Rin agrees to work both days | date | Takeda; Rin 「分かりました」 | VERIFIED |
| B14 | V16/s022–s023 | Ayano proposes 「5日に3人で」; Rin 「分かった5日ね」 | date (superseded by B15) | Ayano, Rin, by message | VERIFIED |
| B15 | V16/s051 | 「4日の夜には二人ともうちに着く」 | date | Nadeshiko; Rin 「頑張って間に合うように走る」 | VERIFIED |
| B16 | V16/s052 | 「5月2日 6時20分」 | date / time | caption | VERIFIED |
| B17 | V16/s057 | 「10時00分」 | time | caption | VERIFIED |
| B18 | V17/s085 | 「群馬二日目」 | day count | chapter title (PARA) | VERIFIED |
| B19 | V17/s110 | 「現在気温13度」; 「5月なのに…雪残ってる」; 「ここだけ冬みたいな気温」 | temperature / felt | caption; Ena; Ema | VERIFIED (caption); PROBABLE (speakers) |
| B20 | V18/s007 | 「数日前」 | day count (flashback) | caption | VERIFIED |
| B21 | V18/s008 | 「3泊する」; 「汗ばむ季節」 | day count / felt | Rin; Ayano | VERIFIED |
| B22 | V18/s015 | message time stamps 15:03–15:04 | time | phone screen | VERIFIED |
| B23 | V18/s018 | permit 「5月2日」 (digits handwritten; no label for the date's role) | date | camp permit (document) | VERIFIED (reading); role UNCERTAIN |
| B24 | V18/s019 | message time stamps 16:44–16:48 | time | phone screen | VERIFIED |
| B25 | V18/s024 | 「しばらく予報は晴れ」; 「最近暖かい」 | weather | Rin or Ayano | PROBABLE |
| B26 | V18/s045 | 「温泉は明日の夜にしよう」; map 「明日泊まるキャンプ場」 | day count | Ayano (by icon; corrected after review); Rin asks the question and answers 「分かった」; map label | PROBABLE (Ayano) |
| B27 | V18/s059 | 「今日は売木まで」; 「明日152で諏訪」 | day count | Rin and Ayano | PROBABLE (split between speakers) |
| B28 | V18/s096 | live-camera overlay 「?05/02 14:05:11」 (leading character under a thumb) | date / time | phone screen | VERIFIED (05/02 legible) |
| B29 | V18/s097 | 「明後日3人で集まった時」 | day count. It sits inside a reported pre-departure agreement (quoted with 「って」; cf. V16/s052 「土産話はその時だな」) | Rin | VERIFIED |
| B30 | V18/s104 | 「明日まで一泊」 | day count | Ayano | VERIFIED |
| B31 | V18/s116 | snow-capped peak; 「山梨暑いし」 | felt | Rin | VERIFIED |
| B32 | V18/s121 | 「AM 6:00」; 「ライダーの朝は早い」 | time | caption | VERIFIED |
| B33 | V18/s135 | 「去年の台風」; email arrived 「昨日の夕方」 | day count / past season | Rin, reading a notice and her email | VERIFIED |
| B34 | V18/s144 | 「もう昼だし」 | time | Rin | VERIFIED |
| B35 | V18/s157 | 「今日みたいに晴れてる日は心配ない」 | weather | Rin (her own reasoning) | VERIFIED |
| B36 | V19/s011 | caption 「1時間後」; 「もう4時じゃん」 | time | caption; Ayano | VERIFIED |
| B37 | V19/s013 | 「森の中に入ると一気に涼しくなる」 | felt | Rin | VERIFIED |
| B38 | V19/s021 | 「去年まで無料…今年から有料」 | year count | Rin (REPORT) | VERIFIED |
| B39 | V19/s022 | 「明日食べに来る」 | day count | caption | VERIFIED |
| B40 | V19/s046 | 今日250km / 昨日70km / 一昨日190km | day count / distance | phone screen held by Ayano | VERIFIED (text); owner of the log UNCERTAIN |
| B41 | V19/s073 | 「4:15」, 「5月4日(月)」, 「9℃」 | date / time / temperature | phone lock screen | VERIFIED |
| B42 | V19/s090 | 「開店前に来た」; 「今日は買えた」 | time / day count | Rin or Ayano | PROBABLE |
| B43 | V19/s094 | 「次の焼き上がりは10時頃」 | time | shop sign | VERIFIED |
| B44 | V19/s113 | 「浜松を出発して三日…」 | day count | Rin (thought, striped helmet) | VERIFIED |
| B45 | V19/s119 | 「今日は伊那の方からずっと走りっぱなし」 | day count | Rin | VERIFIED |
| B46 | V19/s137 | Ch110 title 「GWも営業中!」 | holiday | chapter title (PARA) | VERIFIED |
| B47 | V19/s143 | 「毎日走ってても筋肉痛」 | day count (multi-day) | Mei | VERIFIED |
| B48 | V18/s098 | live-camera stamp 「05/02 14:12:58」, unoccluded; Ayano's messages at 14:12 | date / time | phone screen | VERIFIED |
| B49 | V18/s057 | 「一泊したし」 | day count (one night spent before D2's visit) | Rin | VERIFIED |
| B50 | V18/s137 | grandfather's email: 「明日はまず飯田へ」; Ayano: 「二日連続で肉焼いたし」 | day count | grandfather (email, read on D3); Ayano | VERIFIED (email); PROBABLE (Ayano) |
| B51 | V18/s027 | 「今日結構暑かった」 | felt (D1) | Rin | PROBABLE |
| B52 | V18/s028 | caption 「30分後」; 「涼しくなってきた夕方」 | time / felt (D1) | caption; Ayano | VERIFIED (caption); PROBABLE (Ayano) |
| B53 | V18/s076 | 「売木は標高も高くて夜は冷える」 | temperature (forecast by local knowledge) | grandfather | VERIFIED |
| B54 | V18/s099 | 芝桜 「5月中旬くらいに見頃らしい」 (not yet in bloom on D2) | season | Rin (REPORT, hearsay 「らしい」) | PROBABLE |
| B55 | V18/s115 | 「佐久間より涼しい」; Rin: summer is hot even at higher 本栖湖 | felt | Ayano; Rin | PROBABLE |
| B56 | V19/s035 | 「GWなのに誰もいないじゃん」 | holiday | Ayano (by icon) | PROBABLE |
| B57 | V19/s088 | caption 「午前7時」; 「今日は山梨まで走るんで」 | time / day plan (D4) | caption; Ayano | VERIFIED (caption); PROBABLE (Ayano) |

### Table C. Journeys

| row | locators | who | start → stops → end | mode | distance or time stated | outcome | grade |
|---|---|---|---|---|---|---|---|
| C01 | V11/0051 | Rin, Ayano | suspension bridge → trailhead → back | foot | — | turned back at the bear sign (「すぐ戻ろう」) | VERIFIED |
| C02 | V11/0100 | Ayano | the day's ride (route not given on this page) | motorbike (Ayano's) | 「180キロぐらい」 (her own calculation) | completed (REPORT) | VERIFIED |
| C03 | V11/0100 → V19/s113–s119 | Ayano | private wish: ride to Nade's home in Yamanashi someday → arrives at A53 | motorbike (Ayano's) | — | wish left open in V11; fulfilled in V19 | VERIFIED (wish is Ayano's inner voice); the link between the two is INF |
| C04 | V12/0090 | Chiaki, Aoi, Ena (flashback) | Mizugaki campsite → last bus | bus | 「3分後に最後のバス」 | left open on the opened page | VERIFIED |
| C05 | V13/0068 | Rin | loop of the 甲府盆地 by the named roads | moped (Rin's) | — | completed by her account; she likens it to お鉢めぐり | PROBABLE |
| C06 | V13/0106 | Chiaki | 井出駅 → 南部井出キャンプ場 | train to the station, then foot | 「47分 (3.8km)」 (phone route) | start shown; arrival not on an opened page | VERIFIED |
| C07 | V13/0146–0149 | Aoi | (start not shown) → 身延駅 | bicycle (road bike from her aunt, 0135) | speed readout 41.5 | reached Minobu, on the same day as Chiaki's camp (0149) | VERIFIED |
| C08 | V14/0140–0141, 0158; V15/0121 | Aoi, Mei | start point (0158) → 雁坂 campsite | bicycle (road bikes) | 「片道70キロ」 (original plan 「片道40キロ」, but the site was full) | departure shown; on standby: the teacher's car with bikes for trouble, and Aoi's father's car for the return (0141) | VERIFIED |
| C09 | V15/0121 | Rin | ride passing the 雁坂 toll gate; meets C08 | moped (Rin's) | — | chance meeting | VERIFIED |
| C10 | V16/s052, s057; V17/s005, s085, s110; V19/s111 | Nadeshiko, Ena, Ema | 甲府駅 (5月2日 6:20) → 軽井沢 (10:00) → 横川 → 高崎 → 群馬総社 → bus to camp → day-2 town → 野反湖 (final) → home | train, bus; home from the station in Sakura's car | 「約20分」 (高崎 to 群馬総社) | completed | VERIFIED |
| C11 | V16/s020 | Ayano | 渥美半島 camp, 「先週」 | not stated | — | completed (REPORT) | VERIFIED |
| C12 | V16/s021 | Rin | 秩父 trip | not stated | — | completed (REPORT) | VERIFIED |
| C13 | V18/s015–s018 | Rin | 身延 → via 「国一」 → 佐久間 campsite (D1) | moped (Rin's) | not stated on the ride pages | completed; Rin: 「身延からぶっ通し」 | VERIFIED |
| C14 | V18/s015–s018 | Ayano | 浜北 area (15:03) → 佐久間 campsite (D1) | motorbike (Ayano's) | not stated | completed | VERIFIED |
| C15 | V18/s045–s104 | Rin, Ayano | 佐久間 → bakery → grandfather's house → 茶臼山 → bath → 売木 campsite (D2) | moped (Rin's) and motorbike (Ayano's) | 「昨日70km」 (V19/s046) | completed | VERIFIED (route); PROBABLE (that the 70 km belongs to this day's route) |
| C16 | V18/s121–V19/s031 | Rin, Ayano | 売木 → 阿南 → 南信濃 → 下栗 (on foot to おおぎびら, 往復40分) → 地蔵峠 (closed) → 矢筈 (barred) → 赤石 (closed) → back about 60 km via 418/151 → 飯田 (noon) → 下伊那マルシェ → 天空の池 attempt (C17) → 152 north → 長谷 → 萱野 (D3) | moped (Rin's) and motorbike (Ayano's) | 「今日の走行距離250km」 (V19/s046); backtrack map 60km (s141); 「キャンプ場まであと53キロ」 (V19/s012) | completed, with forced detours | VERIFIED |
| C17 | V18/s152–V19/s011 | Rin, Ayano | 天空の池 forest road → 大鹿牧場 gate → back | moped (Rin's) and motorbike (Ayano's) | map 「62分 16km」; caption 「約50分」 to the pasture | turned back below the goal: 「上まで行くのは時間的に無理」 (V19/s008) | VERIFIED |
| C18 | V19/s090–s119 | Rin, Ayano | 萱野 → 長谷 (croissants, with two campers) → 杖突峠 → 諏訪 → なでしこの家 (D4) | moped (Rin's) and motorbike (Ayano's) | planned leg 「153km」 to Nade's home (V19/s047 map); caption at 諏訪 「浜松から走ること約400キロ」 (s104) | completed | VERIFIED |
| C19 | V19/s111 | Nadeshiko, Sakura | station → home | car (Sakura's) | — | completed; Sakura: 「電車だと…間に合わない」 | VERIFIED |
| C20 | V19/s139–s143 | Aoi, Mei | ride in daily stages, resuming where they stopped → stage ends at 道の駅古関; 本栖湖 a provisional goal | bicycle | — | left open (「行けるとこまで」) | VERIFIED |
| C21 | V14/0018 | Rin's family (REPORT) | yearly spring trip: 花見, dinner in 甲府, then the viewpoint | car (family's; Rin did not drive) | — | recurrent, past | VERIFIED (as Rin's report) |

### Table D. Closures and changes

| row | locator | what changed or closed | evidence mode | what each person says | grade |
|---|---|---|---|---|---|
| D01 | V11/0124 | 夢想吊橋 decaying | SAID; PARA | Ayano: 「いつ橋が落ちても」. A margin note says the bridge has since almost collapsed and cannot be crossed. That is paratext, not an in-story event. | VERIFIED |
| D02 | V11/0051 | bear warning ends the walk | SHOWN | both: 「戻ろっか」 / 「すぐ戻ろう」 | VERIFIED |
| D03 | V12/0013 | riverbank trees cut each year for flood safety; wood given away | CAPTION | narrator explains; Chiaki: 「プロ向け」 | VERIFIED (narrator); PROBABLE (Chiaki) |
| D04 | V14/0140–0141 | GW bookings full; the 40 km plan replaced by a 70 km one | SAID | Aoi: 「今週を逃したら…」; Mei: 「片道70キロ絶対ムリ」 | VERIFIED |
| D05 | V16/s018–s019 | Rin's shop closes 2–6 May; open on 30 April and 1 May | SAID | Takeda asks Rin to work those two days. Rin agrees. Her thought: she had meant to work all of GW. | VERIFIED |
| D06 | V18/s046 | nearer campsite on 152 could not be booked | SAID | Ayano: booked too late; Rin: 「GWだし直前じゃ難しい」 | VERIFIED |
| D07 | V18/s060–s061 | 稲武展望台 closed some years ago: 「道の老朽化で崩落」 | REPORT | grandfather: 「寂しいものだ」; Ayano compares it to discontinued sweets | VERIFIED |
| D08 | V18/s062 | new dam under construction; the area is 「色々と変わっている最中」; a road that will be submerged | SAID | grandfather (by icon; corrected after review): 「今しか走れない道」, and he recommends that road toward 売木; Rin: 「じゃあそうするよ」 | VERIFIED |
| D09 | V18/s084 | road works in many places | SAID | Rin: 「色んな所で工事してる」 | VERIFIED |
| D10 | V18/s132–s135 | 地蔵峠 closed after last year's typhoon landslide | SHOWN; SAID | signs; Rin reads the notice and says the closure email came 「昨日の夕方」; Ayano: grandfather said nothing yesterday | VERIFIED |
| D11 | V18/s139 | 矢筈トンネル barred to 125cc and under | SHOWN | both bikes fall under the limit | VERIFIED |
| D12 | V18/s140 | road beyond 赤石トンネル closed after a typhoon collapse | SHOWN; SAID | Rin reads it; Ayano: 「山道あるある連発やめて」 | VERIFIED |
| D13 | V18/s158; V19/s005 | 大鹿牧場 gate closed: 「この先崩落のため」 | SHOWN; SAID | Rin: 「今日こんなのばっかじゃん」; Ayano asks whether the typhoon did it, and says she had seen recent SNS photos from the top | VERIFIED |
| D14 | V18/s121–s123 | roadside stations not yet open | CAPTION | caption: 「早すぎてどこもやっていない」 | VERIFIED |
| D15 | V19/s021 | 陣馬形山 campsite now charges | REPORT | Rin: free until last year, now famous, so it charges this year | VERIFIED (as Rin's report) |
| D16 | V19/s022 | 長谷 croissants sold out (D3) | SAID; CAPTION | staff say so. A margin note with the grandfather icon advises reserving or going early (PARA). | VERIFIED |
| D17 | V19/s094 | croissants sold out again after the D4 purchase | SHOWN | sign 「次の焼き上がりは10時頃」; a camper shares hers | VERIFIED |
| D18 | V19/s052–s053 | 萱野 lodge closed through age; the town is discussing repair or demolition; demolition said to cost 「3億」 | REPORT (hearsay) | man with glasses: he would like it kept; woman camper relays the manager's figure; Ayano (corrected after review): carrying the debris down would be hard; Rin: 「めちゃくちゃ大変そう」 (PROBABLE) | VERIFIED (that they say it); the content is second-hand |
| D19 | V19/s079–s085 | 奥浜名湖 lookout tower removed | REPORT; SAID | Ayano, from local news: removed because of age. Rin: 「稲武に奥浜名湖…この前まであった場所が…無くなってる」 and 「普通によくあること」 | VERIFIED (Ayano); PROBABLE (Rin's linking line, by panel adjacency) |
| D20 | V19/s130 | the same tower to be rebuilt in the same shape, sturdier | REPORT | Nadeshiko, from her grandmother; Rin: 「なんだなくならないじゃん」 | VERIFIED; partly reverses D19 |
| D21 | V19/s115 | 丸寿 closing at the end of the month | REPORT | grandmother, from a neighbour: 「最後だから大事に食べてね」 | VERIFIED (as report) |
| D22 | V18/s137 | 152 partly closed; the grandfather forgot to mention it | REPORT (email) | grandfather: apologises and gives a bypass, 「明日はまず飯田へ」 then rejoin 152 near 松川町; Ayano: 「もうここまで来ちゃったよ…」; Rin replies that they reached the closure without noticing the email, but 下栗 was beautiful | VERIFIED |
| D23 | V18/s115 | top of the 売木 dam off limits (立入禁止) | SAID | Ayano asks if they can walk on it; Rin saw on arrival that it is closed; Ayano: 「残念」 | PROBABLE (speakers) |
| D24 | V19/s057, s088 | expected crowding if a quiet campsite becomes known | SAID | glasses man: word spreads fast on SNS; Ayano: it would get very crowded; at s088 Rin wonders what will become of the lodge; Ayano wants it kept, but not the site too popular (「ジレンマ」) | PROBABLE (speakers) |

## 4. Analytical summaries

Each level below is labelled. The levels are not merged.

**4.1 Geography as the manga shows it (SHOWN/CAPTION/map).**
- The V18–V19 tour runs north from the 浜松 side to 佐久間, then through mountain country: 東栄/豊根, 茶臼山, 売木, 阿南, 南信濃, 下栗, 飯田, then the 152 corridor via 長谷 to 萱野. It ends via 杖突峠 and 諏訪 at Nadeshiko's home in Yamanashi.
- The manga's own maps give the shape:
  - 151 and 152 are alternatives, with 152 called 「酷道」 (V18/s059, s103);
  - closures force a backtrack of about 60 km to 飯田 (s141);
  - the final leg is about 153 km (V19/s047);
  - a 「静岡県 / 浜松市」 road sign stands on the D2 ride out of the 佐久間 area (V18/s050);
  - Rin's grandfather lives in 愛知 (V18/s012). His email gives a bypass of the partly closed 152 via 飯田 and 松川町 (V18/s137).
- Other journeys stay local or regional:
  - Kofu basin roads (V13/0068);
  - stations and campsites on the 富士川 side (V13/0106, 0149);
  - 雁坂 (V14–V15);
  - a rail trip to Gunma via 軽井沢, 横川, 高崎 and 群馬総社 (V16–V17).

  This is geography as drawn and captioned. Nothing here is checked against real maps.

**4.2 Local specificity (SHOWN/CAPTION).** The pages name places at a fine grain: individual roadside stations, a named bakery, a pass with its road number, a lookout with its height, and tunnel and toll-road signage. The narrator often gives the name and a fact together, such as 夢想吊橋 with its length and height (V11/0124). This is a stylistic regularity of the pages, recorded as an observation.

**4.3 Scenic pleasure (SAID).**
- Characters voice pleasure in views:
  - 「めっちゃいい景色」 at 茶臼山 (V18/s093; speaker not settled in this reading);
  - Rin: 「いいキャンプ場じゃんここ」 (s104);
  - Ayano: 「ここもなかなか他じゃ見ない景色」 (s152);
  - 「すごい景色だねぇ」 at 野反湖 (V17/s110; Nadeshiko, PROBABLE).
- Rin ties a view to her memory at the 甲府 night viewpoint (V14/0018).
- Pleasure in the riding itself is also voiced, e.g. 「山道めっちゃ楽しかった」 (V18/s090).

**4.4 Environmental pacing (SHOWN/SAID; supported INF).**
- The V18–V19 tour is paced by things outside the riders' control:
  - opening hours (D14, D16, D17);
  - closures (D10–D13);
  - daylight: Rin judges the 天空の池 round trip 「ギリギリ」 (s152), and they are back down by 4 pm;
  - campsite availability (D04, D06).
- **INF (supported):** each obstacle visibly changes the plan, by backtrack, rest stop, next-day return or rebooking, rather than ending the trip. The pages give a concrete example: the croissants are sold out on D3, the riders return on D4 and buy them, and the stock sells out again (A46 → A50).
- Weather is mostly benign and is named as such: Rin says 「今日みたいに晴れてる日は心配ない」 (s157). Past bad weather, last year's typhoon, is the stated cause of the closures.

**4.5 Possible motif: closed, changed or vanished places. Support: CHARACTER-VOICED.**
- Closures and changes recur through V18–V19 (D05–D24).
- The link between them is made inside the story. Rin herself joins two of them:
  - 稲武 (D07) and 奥浜名湖 (D19): 「この前まであった場所が…無くなってる」 (V19/s084, speaker PROBABLE Rin);
  - then generalises: 「普通によくあること」 (s085).
- The story then partly reverses one case: the tower will be rebuilt (D20). Rin's 「なくならないじゃん」 answers her own earlier line.
- Rin's grandfather's 「寂しい」 (D07), his 「今しか走れない道」 (D08), and the 萱野 campers' wish to keep the lodge (D18) add other characters' feelings about loss.
- On D4 the riders turn the same theme toward the future. Rin wonders what will become of the lodge. Ayano names a 「ジレンマ」: keep the place, but don't let it get too popular (D24; speakers PROBABLE).
- Bounded statement: a closure/change motif is supported **at the level of what characters say** in V18–V19. Its spread across V11–V17 rests only on D01 and D03 in this sample. Those cases are not linked by any character, and no frequency claim is made.

**4.6 Supported symbolism. Support: NONE found.** No page in this sample states or clearly signals that a place, road, closure or season stands for something beyond itself, such as growing up, friendship or time passing. Readings of that kind would be extrapolation. They are not recorded as findings.
- Rin's s084–s085 remarks are a character's reflection on change. They are not authorial symbolism.
- The V11/0124 margin note is factual paratext.

## 5. Calendar decision, V18–V19

### 5.1 Question

The permit at V18/s018 reads 「5月2日」. Other anchors put the tour's nights on 1, 2 and 3 May and the arrival at Nadeshiko's home on 4 May. Every dated or day-counting page found in V18–V19 was opened at full size. They are listed in Table B (B20–B45, B48–B50, B57) and §5.7. The review pass added V18/s098, s057 and s137, and V19/s088.

### 5.2 Anchors

| anchor | locator | reading | type |
|---|---|---|---|
| α permit | V18/s018 (crop) | 「5月2日」 handwritten on a form headed 許可証, issued by 佐久間天竜川キャンプ場. The form also prints 「アウト12時(正午)」. The date has no label for its role. | document, shown on D1 at check-in |
| β live camera | V18/s096; V18/s098 | 「?05/02 14:05:11」 (s096; leading character under a thumb) and 「05/02 14:12:58」 (s098, fully legible; Ayano's messages stamped 14:12) | screen, shown twice on D2 |
| γ day count | V18/s097 | Rin: stories wait until 「明後日3人で集まった時」 | dialogue on D2 |
| δ plan | V16/s051 | Nadeshiko: 「4日の夜には二人ともうちに着く」 | dialogue before the tour |
| ε nights | V18/s008 | Rin: 「3泊する」 | dialogue in planning |
| ζ lock screen | V19/s073 | 「4:15 5月4日(月) 9℃」 | screen, shown on the morning of D4 |
| η distance log | V19/s046 | 今日250 / 昨日70 / 一昨日190 km | screen on D3 |
| θ Rin's count | V19/s113 | 「浜松を出発して三日…」 | Rin's thought on D4 |
| ι Nade's trip | V16/s052; V17/s085; V19/s111–s113 | departs 「5月2日 6時20分」; 「群馬二日目」; home on the riders' arrival day | captions, title, dialogue |
| κ shift | V16/s018–s019 | Rin agrees to work in the shop on 「30日と1日」; the shop is closed 「2日から6日まで」 | dialogue before the tour |
| λ first plan | V16/s022–s023 | Ayano proposes meeting 「5日に3人で」; Rin agrees (later replaced by δ) | messages before the tour |

### 5.3 Night count

There are three nights, and each was opened:
- night 1 at 佐久間 (s018–s019);
- night 2 at 売木, 「明日まで一泊」 (s104);
- night 3 at 萱野 (V19/s031–s053).

The next morning, the lock screen reads 5月4日 (ζ). So D4 = 4 May, D3 = 3 May, D2 = 2 May and D1 = 1 May.

### 5.4 Weighing the anchors (revised after review)

The anchors fall into two groups: those that place D1 on a specific date, and those that fit either date.

**Anchors that place D1 on a date.**
- **For D1 = 1 May:**
  - β: two D2 screen stamps reading 05/02 (s096, s098);
  - ζ: the D4 lock screen reading 5月4日(月);
  - δ: the revised plan to arrive on the night of the 4th.

  β and ζ are diegetic date displays on two different days. They agree with each other and with δ.
- **For D1 = 2 May:**
  - α: the permit date. The reservation is Ayano's (A27).
  - κ: Rin's agreed shop shift on 30 April and 1 May. The shop closes from 2 May, so a 2 May start would fit.
  - λ: the first plan to meet on the 5th fits a 2 May start too, but δ replaced it.

**Anchors that fit either date.**
- ε (three nights);
- η (three logged days);
- θ (「三日」);
- γ (「明後日」, which lands on the 5th under a 2 May start, as in the first plan);
- ι (the dates of Nadeshiko's trip after 2 May are not shown);
- B49 「一泊したし」.

These anchors fix the length of the tour, not its dates.

**Conflict.** If 「5月2日」 were the date of the night at 佐久間, D2 would be 3 May, against β (two stamps). The arrival would fall on 5 May, against ζ and δ.

The draft said α was "the only anchor that disagrees" and that "five independent anchors agree". Both statements are withdrawn.

### 5.5 Decision: RESOLVED (sequence), graded PROBABLE, with two OPEN sub-questions

- **Sequence.** The nights are 1, 2 and 3 May; Nadeshiko's home is reached on Monday 4 May. Grade: **PROBABLE** (lowered after review from PROBABLE-strong).
  - For it: two diegetic date displays on two different days (β, three stamps in all counting s096; ζ), plus the revised plan δ.
  - Against it: α and κ (and the superseded plan λ).
- **The anchor in error is α, the permit.** Its handwritten date does not fit as the date of the night it was issued for.
  - The pages cannot show whether this is a writing slip in the story or the art, or a date with a different role. The form prints check-out terms, so the date could be a check-out date (INF; nothing on the form labels it).
  - Either way, α cannot stand as the D1 date. The only other support for a 2 May start is κ, a plan agreed days before the tour that no page shows being kept.
  - If the date is the check-out day of a one-night stay starting 1 May, it gives exactly 2 May (INF).
  - The decision rests on two printed screen dates that agree with each other. They outweigh an unlabelled handwritten date and a work arrangement nobody is shown keeping.
- **OPEN (a): Rin's 1 May shift (κ). This is a contrary anchor, not only a gap.**
  - On V16/s019 Rin agrees to work on 30 April and 1 May.
  - On D1 = 1 May she rides from 身延, and by 15:03 she is far along the route (V18/s015).
  - Taken at face value, κ points to a 2 May start, as α does.
  - No opened page shows the shift being worked, cancelled or moved. The pages cannot settle whether the arrangement changed.
- **OPEN (b): owner of the distance log, and the 「約400キロ」 caption (rewritten after review).**
  - η appears on a phone that Ayano is holding. Ayano reads it: 「今日250キロも走ってたんだ」. The pages do not say whose log it is. Grade UNCERTAIN.
  - Suppose 「浜松から」 (V19/s104) counts from leaving the 佐久間 area on D2. A 「浜松市」 sign stands on the D2 ride out (V18/s050). Then the caption covers D2 + D3 = 70 + 250 = 320 km, plus an unstated D4 leg to 諏訪. About 400 km is then consistent, whoever owns the log (INF).
  - There is a tension only if the caption also counts D1 and the log is Ayano's: 190 + 70 + 250 = 510 km before D4.
  - The D4 distance to 諏訪 is not stated. The caption's starting point is not defined.
  - θ (「浜松を出発して三日」) also reads naturally as D2–D4 counted inclusively from leaving 浜松市 on D2. It fits either calendar, so it decides nothing.

### 5.6 What would change the decision

The sequence would reopen if either of these turned up:
- an opened page in V18–V19, not yet seen, that labels the permit date as the stay date;
- a second dated mark that puts D1 on 2 May;
- a page showing Rin working on 1 May, or the shift being kept.

None was found among the dated or day-counting pages opened (§5.7). Pages not opened are listed in §7.

### 5.7 Day-by-day sequence

| day | date | Rin | Ayano | together | night | key locators |
|---|---|---|---|---|---|---|
| D1 | 1 May (Fri, INF from ζ) | 身延 → 国一 → 佐久間 (「ぶっ通し」) | 浜北 area at 15:03 → 佐久間 | messages 16:44–16:48; check-in; permit α | 佐久間天竜川キャンプ場 | V18/s015, s018, s019, s024 |
| D2 | 2 May | — | — | 浜松市 sign, bakery, Rin's grandfather's house (「一泊したし」), 茶臼山 (β 05/02 14:05 and 14:12), bath, 売木 | 売木 campsite | V18/s045–s116; s050, s057, s096, s097, s098, s104 |
| D3 | 3 May | — | — | 6:00 start, closed roadside stations, 下栗, three closures, the grandfather's email (「明日はまず飯田へ」, sent D2), backtrack, 飯田 at noon, 天空の池 turned back, 4 pm, 53 km left, 長谷 sold out, 萱野 | 萱野高原 | V18/s121–s158; V19/s005–s053 |
| D4 | 4 May (Mon, ζ) | — | — | 4:15 lookout talk, camp struck by 午前7時, 長谷 croissants (with two campers), 杖突峠, 諏訪 (~400 km caption), arrival at Nade's | Nadeshiko's home (night not shown on opened pages) | V19/s073–s119 |

On the same calendar, Nadeshiko's trip with Ena and Ema runs from 2 May (6:20 from 甲府) to the riders' arrival day (C10). Nadeshiko returns first. Sakura collects her by car (V19/s111), and she is home when the riders arrive (s113).

## 6. Disagreements with project records

| id | record | record says | page says | resolution |
|---|---|---|---|---|
| X1 | `03 Volume Deep Readings/YURUCAMP_V19_DEEP_READING.md` l.66 and l.91; `02 Source Lock and Inventory/YURUCAMP_CURRENT_SOURCE_MANIFEST.json` l.4655; `…/YURUCAMP_CURRENT_SOURCE_QUALITY_AND_LOCATOR_NOTES.md` l.169 | 「菅野高原」 | 萱野: map label on V19/s026, chapter title on s033, dialogue on s052 | follow the page. Note: `09 Audits and Reviews/YURUCAMP_BLIND_AUDIT_RECONCILIATION.md` l.383 (CMP-B7-06) already records this error. The current-use records above still carry it. |
| X2 | CR ledger l.427; `YURUCAMP_V16-V18_CHECKPOINT.md` l.70; `YURUCAMP_V18_DEEP_READING.md` l.274 | the relation between permit 018 and camera 096 is "unresolved", "not a proven contradiction"; the permit "might refer to departure" | full anchor set in §5 | this ledger goes further than these records. It resolves the sequence (1–3 May nights, 4 May arrival), graded PROBABLE, and names the permit as the anchor in error as a D1 date. Rin's shift is kept as a second contrary anchor. It agrees with them that the permit's date role is not shown. It agrees with Reconciliation l.358, which states the same calendar and keeps the permit and Rin's 1 May shift as caveats. Reconciliation l.1174 lists three questions: (i) the anchor is answered; (ii) the shift and (iii) the 400 km remain OPEN. |
| X3 | `YURUCAMP_V19_DEEP_READING.md` l.103 | reads the phone totals as the riders' figures, without naming whose log it is | the log is on a phone Ayano holds; ownership is not stated | qualification, not a contradiction: the owner is UNCERTAIN (§5.5 b) |
| X4 | V13 deep reading, Aoi's chapter "begins one week earlier" | — | V13/0135 caption 「1週間前」 opens a flashback | checked; the record and the page agree. Not a disagreement. |

No page contradicted an errata entry (ER-007–ER-062) that this ledger relies on. This ledger did not systematically re-check the errata list.

## 7. Coverage limits

- **Sample size.** V11–V19 hold well over a thousand page images. This ledger opened 127 at full size.
  - V18–V19 tour chapters: dense.
  - V11: 5 pages. V12: 5. V13: 8. V14: 4. V15: 2. V16: 8. V17: 3. Places and journeys in V11–V17 that were not sampled are absent from the tables. Their absence is not evidence that they are absent from the manga.
- **Thin or unopened stretches.**
  - V15 is almost untouched; only the 雁坂 meeting and one overlook were opened.
  - In V16–V17, the Gunma trip has 5 pages: its campsites, the bungalow and the dog episodes are not tabulated.
  - In V19, the D4 middle (s086–s099 apart from s088, s090, s094 and s100), the Ch110 workplace scenes (s137 onward, apart from s137, s139 and s143), and Aoi and Mei's multi-day ride before s139 were not opened.
- **Occlusion.** On V18/s096 a thumb covers the leading character of the camera stamp. 05/02 is legible.
- **Dreams and imagined images** are excluded from all tables:
  - two dreams in V17 (Reconciliation l.130; e.g. the second awakening, V17 s151–s154);
  - Ayano's dream in V19;
  - imagined inserts such as the V18/s008 coin laundry.
- **Paratext** (afterwords, margin notes, chapter titles) is marked PARA and is never treated as a story event.
- **No outside sources.** Nothing real-world was used: no real distances, calendars, opening hours or road status. Weekday labels come only from V19/s073.
- **Attribution limits.** Speaker identification in group scenes (V14/0140–0141, V18/s024, s059, s062, V19/s090) is PROBABLE or UNCERTAIN, as graded.
- **Review.** One independent review (ACCEPT_WITH_CORRECTIONS; kept with the working records outside this repository) has been answered in §8. The coordinator accepted the corrected ledger on 2026-12-21, and it was integrated as `active_provisional`.
- **Sheet-only items not confirmed.** The reviewer listed these from contact sheets only. They were not opened at full size and are not tabulated:
  - V18/s035 SAKUMA STORE;
  - V19/s015–s024 (152 road works, 青崩峠, 分杭峠, 美和湖, 高遠);
  - V19/s060 富士宮 booking limit;
  - V19/s121 うつぶな温泉 / 内船駅;
  - V19/s132, s136, s145–s147 (Aoi and Mei's relative day counts).

## 8. Review response

This answers the independent review (verdict ACCEPT_WITH_CORRECTIONS), kept with the working records outside this repository. Before each change was made, the page was reopened at full size.

| # | review item | action | page evidence (opened in this pass) | where applied |
|---|---|---|---|---|
| R1 | A31: the grandfather is Rin's | APPLIED | V18/s012: Rin's icon on 「愛知のお爺ちゃんに少し挨拶」. V18/s057: Rin 「お爺ちゃん来たよー」; Ayano introduces herself as 「リンちゃんのバイク友達」. (V18/s141 「リン達は」 was opened in the first pass.) | A31, new A56, §4.1, §4.5, §5.7 |
| R2 | B26: the speaker of 「温泉は明日の夜」 is Ayano | APPLIED | V18/s045: long-hair icon on that bubble; Rin's icon on the question and on 「分かった」 | B26 |
| R3 | D08: the speaker is the grandfather | APPLIED | V18/s062: grandfather icon on 「今しか走れない道」 | D08 |
| R4 | D18: the debris line is Ayano's | APPLIED | V19/s053: the tail runs to the long-haired figure with her back turned; 「めちゃくちゃ大変そう」 kept as PROBABLE Rin | D18 |
| R5 | C15–C18 mode | APPLIED | V18/s050: Rin on a scooter, Ayano on a motorbike (V18/s139, 125cc limit, was opened in the first pass) | C15, C16, C17, C18 |
| R6 | §5.2: add the s098 stamp | APPLIED | V18/s098: 「05/02 14:12:58」 is fully legible | §5.2 β, B48, §5.7 |
| R7 | §5.4–5.5: κ (and B14) as contrary anchors; remove "only dissenter" and "five independent anchors"; separate the anchors that place D1 from those that don't; regrade to PROBABLE | APPLIED | V16/s018–s019 (first pass): shift on 30th and 1st, shop closed 2nd–6th; V16/s022–s023: the 5日 plan | §5.2 κ and new λ, §5.4 rewritten, §5.5, §5.6, X2 |
| R8 | θ and OPEN (b) rewritten | APPLIED | V18/s050: 「静岡県 / 浜松市」 sign on the D2 ride out (now confirmed at full size, not sheet only); V19/s104, s113 (first pass) | §5.5 OPEN (b) |
| R9 | B29 caveat | APPLIED | V18/s097 (first pass): 「…にしようって」, a quoted earlier agreement | B29 |
| R10 | A27: check-in and permit are Ayano's | APPLIED | V18/s018 (first pass): the booking name 「土岐」. Accepted as the reviewer read it; the check-in panel was not reopened. | A27 |
| R11-M1 | V18/s098 stamp | APPLIED | as R6 | B48 |
| R11-M2 | V18/s012 planned visit | APPLIED | V18/s012 | A56 |
| R11-M3 | V18/s057 「一泊したし」 | APPLIED | V18/s057 | B49, A31 |
| R11-M4 | V18/s137 email about the partly closed 152 | APPLIED | V18/s137 | D22, B50 |
| R11-M5 | V18/s141 「リン達は」 | APPLIED (as a citation) | V18/s141 (first pass) | A31 |
| R11-sheet | s050 浜松市 sign | APPLIED | V18/s050 | A57, §4.1, §5.5 |
| R11-sheet | V19/s057 「売木ダムキャンプ場」 | APPLIED | V19/s057 | A35, D24 |
| R11-sheet | V18/s025–s028 heat and cool evening | APPLIED (s027, s028) | V18/s027, s028. The contact sheet was used only to find them. | B51, B52 |
| R11-sheet | V18/s076 「夜は冷える」 | APPLIED | V18/s076 (grandfather) | B53 |
| R11-sheet | V18/s099 芝桜 「5月中旬」 | APPLIED | V18/s099 | B54 |
| R11-sheet | V18/s115 「佐久間より涼しい」 | APPLIED; added the dam-top 立入禁止 | V18/s115 | B55, D23 |
| R11-sheet | V19/s035 「GWなのに誰もいない」 | APPLIED | V19/s035 | B56, A47 |
| R11-sheet | V19/s088 「午前7時」 | APPLIED; added the lodge 「ジレンマ」 | V19/s088 | B57, D24, A47, §5.7 |
| R11-sheet | V18/s035; V19/s015–s024, s060, s121, s132, s136, s145–s147 | NOT APPLIED (pages not opened at full size in this pass) | — | listed in §7 |
| R-X2 | the reviewer did not re-verify X2 | no change; the record lines were grepped in the first pass (CR l.427, Reconciliation l.358 and l.1174) | — | §6 |

The review rejected nothing in the ledger. Row totals after this pass: A 57, B 57, C 21, D 24 = 159.

END OF RECORD: LEDGER PLACE_B
