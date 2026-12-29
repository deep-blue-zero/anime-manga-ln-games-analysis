# CA U02 (V02 + BW-V02) — PRINCIPAL RECORD

Crew A, unit principal, reasoning class SUBSTANTIVE_ANALYSIS. CA identifiers carry no canonical authority.

## 0. Participant, exposure, coverage, extraction issues

**Participant.** Claude, model Opus 5.5 (`claude-opus-5-5`), acting as Crew A unit principal for U02.
Tools: local file Read/Bash restricted to the files admitted by the assignment; no web, no repositories, no
other unit's files; `SPECIALIST_RECORD.md` / `REVIEW.md` for U02 not opened.

**Exposure statement (honest, general terms only).** I have training-data familiarity with 負けヒロインが多すぎる！
as a franchise: I recognise the title, the author/imprint, the general premise (a background-character narrator
who keeps encountering girls who have "lost" in romance), the names of the principal cast members admitted in
U01, the existence of an anime adaptation, and a vague sense that individual volumes foreground different
heroines. I have weaker, non-specific impressions about later-volume content. None of this is used as
evidence; where a prediction below could be contaminated by that general familiarity, it is flagged or omitted.
Any moment during reading where I notice "recognition" beyond the admitted horizon is noted in §11/§0 addenda.

**Coverage (completed at end of task).**

What was read:
- **V02 reading copy**: `part00`–`part06` (s000–s051) in full, in order.
  - `part04` (= s030 only) hit the tool's read cap. It was read in two windows, p0000–p0542 and p0543–p0666, so s030 is complete.
- **V02 images**: every `[IMG]` placement (32 placements; 31 distinct files: `cover1`, `images__00001`–`00030`) viewed with Read. `00013` occurs twice, both times as a gaiji. `00019` is also a gaiji.
- **BW-V02**: `part00` (s000–s002) in full, and both of its images (`item__image__cover.jpg`, `item__image__i001.jpg`).

What was consulted for verification only:
- `INDEX.tsv` for V02 and BW-V02.
- `01_extraction/V02/images.tsv` and `meta.json` (52 spine items, 31 manifest images, 112,266 characters).
- Targeted `grep` within `02_reading/V02/` after context compaction, to re-verify payment scenes, お前/和彦 address and the self-reference lines quoted below.

What was not opened: `SPECIALIST_RECORD.md`, `REVIEW.md`, and anything outside the admitted list.

**Extraction issues.** None that block the reading.
- Gaiji are inline images, both legible on viewing: 𠮟 (`00013`) at s023:p0044 and s036:p0167; 痩 (`00019`) at s036:p0181.
- Ruby renders cleanly.
- The illustrated contents page (`00005`) carries print page numbers (014/89/092/153/224/230/262). These belong to the print edition and are not locators.
- s041–s051 are publisher advertising after the colophon (§1). They are paratext, not evidence.

**Context compaction.** My context was compacted once, after reading was complete and while the post-colophon images were being viewed. All analysis below rests on located notes taken during reading. Anchors were transcribed at reading time; several were re-verified by grep afterwards.

**Exposure addendum.** During reading I noticed no recognition event beyond the general familiarity declared above. No scene, line or name arrived as "already known" before the text supplied it.
- The vague prior that volumes foreground different heroines matched V02's Lemon-centring. The afterword itself states this (s037:p0003). That prior was excluded from the entering expectations and is not used as evidence.
- The BW-V02 cover shows Komari. That is paratext and is not used to predict anything.

## Entering expectations (written after reading the three entering-state files, BEFORE opening V02)

Basis: only `NEUTRAL_STATE.md`, `ANALYTIC_STATE.md`, `U01_V01/UNIT_RECORD.md`. These are my own predictions;
the active U01 predictions (CA-PRED-U01-01…12) are scored separately in §13.

**Contamination screen.** I hold a vague, general prior (from franchise familiarity, not from U01) about which
heroine later volumes foreground. Any prediction about *which* girl V02 centres on is therefore **omitted**.
I also hold the U01-recorded priors about the student council and the sister (see U01 §11 withdrawals); items
touching those are flagged ⚠ or omitted.

| ID | expectation (from admitted U01 state only) | U01 basis | observable test | conf. |
|---|---|---|---|---|
| CA-PRED-U02-01 | N↔Yanami spoken address stays 八奈見さん / 温水君 for all of V02 | CL-016; s037:p0046–0053 invariant | any spoken 八奈見 (bare) by N or 和彦/ぬっくん by Y = MISS | Medium-high |
| CA-PRED-U02-02 | Yanami still self-reports or is shown carrying feelings for Sōsuke; she declares no new romantic interest | CL-011; s035:p0004 | explicit mention of 草介 as still loved / a sore point; no "I like X" for a new X | Medium |
| CA-PRED-U02-03 | Main chapters stay first-person N; at least one section in third person with a non-N focal character | CL-002, CL-003 | narration form of non-chapter sections | Medium-high |
| CA-PRED-U02-04 | Yanami's appetite is a comic engine in ≥3 separate scenes | U01 §5 food | count of scenes with Y eating/ordering played for comedy | High |
| CA-PRED-U02-05 | N spends his own money on one of the girls at least once (pays, treats, lends) | s011:p0073; s025:p0137; s035:p0109 | an on-page payment or loan by N for another | Medium |
| CA-PRED-U02-06 | N's mild-speech / sardonic-narration split produces at least one *consequential* misunderstanding (not merely a gag) that shapes a later decision | CL-019 chain | a misreading by a character traceable to N's spoken words, with downstream effect | Medium |
| CA-PRED-U02-07 | Komari keeps calling N 温水/お前 and still stutters in speech; she uses her phone/text channel at least once | §7.1; CL-017 | address and channel counts | High |
| CA-PRED-U02-08 | Tamaki and Tsukinoki appear as an established couple, and their coupledom is used for comedy at least once | s031:p0081 | on-page couple behaviour or teasing | Medium |
| CA-PRED-U02-09 | N acts on someone's behalf without consulting them at least once, and the text revisits the U01 consent lesson (explicitly or by structure) | CL-010, CL-022 | a unilateral decision by N for another, followed by objection or reflection | Medium-low |
| CA-PRED-U02-10 | Kaju appears in at least one home scene with N (ordinary routine: food, monitoring his social life) | U01 §5 household | any on-page Kaju–N home scene | Medium-high ⚠ (generic; the withdrawn U01-07 item about her meeting the girls is **not** re-asserted) |
| CA-PRED-U02-11 | The 旧校舎横の非常階段 lunch spot is used or mentioned at least once | s035:p0105–0151 | mention of 非常階段 | Low-medium (summer break lowers it) |
| CA-PRED-U02-12 | No girl calls N by a new nickname or given name (和彦/カズ etc.) beyond Lemon's ぬっくん | §7.1 | first appearance of a new address term for N | Medium |

Omitted on contamination grounds: any statement on which heroine V02 foregrounds; any student-council-plot item;
any Kaju-meets-the-club item.


---

## 1. Component inventory and illustrations

### 1.1 Spine components (V02)

| locator | component | class |
|---|---|---|
| s000 | cover (`cover1`) | front matter, illustration |
| s001 | e-book title page (小学館ｅＢｏｏｋｓ) | front matter |
| s002–s006 | colour plates `00001`–`00005` (s006 = illustrated contents) | front matter, illustration |
| s007 | text contents (目次) | front matter |
| s008–s009 | mono frontispiece `00006`; character page `00007` | front matter, illustration |
| s010 | untitled cold open (「８月後半」 frame; N returning from 精文館) | narrative, 1st person N |
| s011–s018 | ～１敗目～ 八奈見杏菜は匂わせたい (illustrations at s012, s014, s016, s018) | narrative, 1st person N |
| s019–s021 | 1敗目 continued (illustration at s020) | narrative, 1st person N |
| s022 | Intermission 「いざとなると違うんです」 | narrative, **3rd person, Kaju-focal** |
| s023–s027 | ～２敗目～ 朝雲千早は惑わせる (illustrations at s024, s026) | narrative, 1st person N |
| s028–s032 | ～３敗目～ 振られたことのない者だけが負けヒロインに石を投げなさい (illustrations at s029, s031) | narrative, 1st person N |
| s033 | Intermission 「東海旅客鉄道　飯田線本長篠駅」 | narrative, **3rd person, Lemon-focal; p0010–0012 grandmother's perspective** |
| s034–s035 | ～４敗目～ 焼塩檸檬は口を開いた (illustration s035) | **mixed**: 1st person N p0001–0090 and p0275–0378; **3rd person Lemon-focal p0094–0273**; narrator-absent dialogue p0379–0392 |
| s036 | エピローグ ハッピーエンドの向こう側 | narrative, 1st person N |
| s037 | あとがき | paratext (author) |
| s038 | 「俺の妹は正直○○かもしれない」 (bonus, set after the Shinshiro overnight) | narrative, 1st person N |
| s039 | author profile (雨森たきび / Takibi Amamori) | paratext |
| s040 | colophon: e-book 2021-11-18; base text 2021-11-23 初版第１刷; ISBN978-4-09-453041-4; editor 岩浅健太郎 | paratext |
| s041–s051 | `00020`–`00030`: Gagaga advertising (ガ報) | **post-colophon paratext** |

Embedded texts inside the narrative:
- Komari's 『婚約破棄は高らかに！』 (s017:p0013–0050), under the header 「文芸部活動報告　～夏報　小鞠知花」.
- Tsukinoki's 『眠れる森の文士たち』 (s028:p0013–0107).
- Yanami's 『君におはよう』 (s036:p0211–0237).
- Lemon's oral fairy tale (s027:p0255–0263).

### 1.2 Illustration table (all viewed)

| locator | file | depicted content | relation to prose | discrepancy / note |
|---|---|---|---|---|
| s000 | cover1 | Lemon drinking from a bottle, sneakers held aloft, lemon hair clip, four stacked bows | cover; no scene | — |
| s002 | 00001 | Colour version of the cover art, with title | frontispiece | — |
| s003 | 00002 | Colour plate labelled 「浮気調査 / INFIDELITY INVESTIGATION」. A girl in sunglasses, mask and yellow vest (Asagumo's design per the contents chibi). Yanami with a soft-serve, gripping N's arm; N sweating. A boy-and-girl couple seen from behind in the background | Trailer for s019–s025 (tailing) | No single matching scene. Yanami grips N's arm while outside the café at s019:p0280, but there is no ice cream there. Composite |
| s004 | 00003 | Kaju, heart hands, pancake; caption 「お兄様、さあ召し上がれ♪」; label 佳樹のふわふわパンケーキ | s019:p0059–0063 | Caption compresses the prose 「お兄様、甘酸っぱくて美味しいですよ…さあ召し上がれ」 (p0063). The plate shows **apples**; the prose has **白桃のコンポート**. Kaju wears the denim overall skirt from s010:p0012; the prose of the pancake morning has an apron. Composite |
| s005 | 00004 | 「マケインさんは風呂のなか / IN THE BATH」: Lemon in a clawfoot tub, Yanami washing, steam-covered | Bath at the grandmother's house (s030:p0211–0232; told, not shown) | The illustrator stages an off-page scene |
| s006 | 00005 | Illustrated contents with chibis: Yanami (1敗目), Asagumo (2敗目, finger to lips), Shikiya (Intermission), glasses girl with low twin tails (3敗目), Lemon (4敗目) | contents | The 3敗目 chibi is identified as Tsukinoki by `00016` |
| s008 | 00006 | Mono version of the cover art | — | — |
| s009 | 00007 | Character page with epithets: N 達観ぼっちな少年; Y 明るい食いしん坊女子; Km わりと腐りぎみ; Yk 陸上部エースの元気女子; Kj 全てをこなすパーフェクト妹; Tk 副部長; Sk 高校2年生。生徒会役員。歩く屍系ギャル; Tm 部長; Ay 本を愛するインテリ男子; As 高校1年生。綾野のカノジョ | paratext labels | Sōsuke, Karen, Amanatsu and Konuki are absent. The epithets are paratext, not narrator claims |
| s012 | 00008 | Yanami eating pear, cheeks full; Kaju in sailor uniform with clipboard and voice recorder | s011:p0082–0084 | Prose has レポート用紙 and ボイスレコーダー. The clipboard is a visual supplement |
| s014 | 00009 | N pouring water into Shikiya's mouth; N blushing and sweating | s013:p0216 → s015:p0001 | Consistent |
| s016 | 00010 | Komari jumping with phone overhead, smiling; N looking at his phone | s015:p0072–0074 (daily ranking 8th) | Consistent |
| s018 | 00011 | Lemon buttoning her shirt in the club room; N startled at the door | placed after s017:p0117 「やあ、ぬっくんじゃん」; scene s019:p0001–0016 | Consistent |
| s020 | 00012 | Asagumo smiling, sunglasses pushed up on her forehead, mask under chin, holding a black device | s019:p0298–0299 | Prose: 「サングラスとマスクを下にずらす」. Minor discrepancy |
| s023:p0044; s036:p0167 | 00013 | gaiji 𠮟 | inline text | — |
| s024 | 00014 | N (T-shirt with print) and Asagumo in a wide-brimmed hat, cramped in the fitting room | s023:p0209–s025:p0012 | No mirror sunglasses or 冷えピタ shown, though the prose has both (s023:p0052–0053). Minor |
| s026 | 00015 | Yanami (knit top, shirt over shoulders, long skirt) sulking, blushing; N with "?" | s025:p0213–0228 | Consistent in spirit |
| s029 | 00016 | Tsukinoki (glasses) pondering; Komari gesturing at the souvenir shelf; N behind with sweat drop | s028:p0145–0153 | Consistent |
| s031 | 00017 | Two panels. Top: Lemon crying, fists at eyes. Bottom: back view of Lemon and N on a bench among tall trees, with a gap between them | s030:p0583–0666 | Lemon's close-up shows a collared shirt; prose has a T-shirt (s030:p0573). The gap matches 「なんか遠くない?!」 (p0583) |
| s035 | 00018 | Night street. Lemon in a T-shirt, blushing, smiling, holding a hand that reaches in from the viewer's position | after s034:p0392 | Prose has ランニングシャツ (s034:p0020). **The image visually supplements the withheld わがまま** (see CL-U02-002). Contextually the hand is Ayano's, since N left at p0378. INFERENCE only |
| s036:p0181 | 00019 | gaiji 痩 | inline text | — |
| s041 | 00020 | ガ報 No.175 advertisement for V02: tagline 「焼塩檸檬、まさかの"奪い愛"──!?」; blurb on N and Yanami's tailing; 著者コメント | paratext | Publisher framing ("奪い愛") is stronger than anything the narrative enacts |
| s042–s046 | 00021–00025 | Advertisements for other Gagaga titles | paratext | — |
| s047 | 00026 | Makeine advertisement 「おすすめマケイン診断チャート」: flowchart with results A 八奈見, B 焼塩, C 小鞠, D 温水佳樹 | paratext | Marketing copy. It lists Kaju among the "make-in"; not evidence |
| s048 | 00027 | GAGAGA headline: comicalisation advertisements for two other series | paratext | — |
| s049 | 00028 | Gagaga line-up for December/January | paratext | — |
| s050 | 00029 | 第16回小学館ライトノベル大賞 entry count (1419); call for 第17回 | paratext | — |
| s051 | 00030 | ガガガ特捜部 reader Q&A; 編集後記; fan-letter address | paratext | — |

**CA-CL-U02-001 (OBSERVATION).** V02 has only one plate caption. In U01, four captions quoted dialogue (U01 CL-001). Here Kaju's is the only quoted caption (`00003`), and it is lightly altered. The other plates are labelled scenes: 浮気調査 and IN THE BATH. Two plates are composites, not depictions of a single moment (`00002`, `00003`). The bath plate stages a scene the prose only reports. INFERENCE: as in U01, the colour plates work as a trailer and are not documentary. The one consequential mono illustration, `00018`, adds content the prose withholds.

---

## 2. Narrative orientation

V02 runs from late August (「８月後半」, s010) to the first day of the second term (s036:p0001). Its causal spine is Yakishio Lemon's undeclared love for Ayano Mitsuki, who is now dating Asagumo Chihaya.

The volume opens in ordinary life. Yanami turns up at N's house with sōmen, because her father's July pay came as sōmen (s011:p0042). Kaju carries out her promised 面接. The club learns that the student council requires a summer activity report and decides to produce a 部誌 (s013:p0089–0107).

Several small observations prepare what follows:
- Komari says she has been running with Lemon and has seen her with someone (s017:p0059–0086).
- Lemon primps in the club room (s019).
- Yanami and N see Lemon with Ayano from a café (s019:p0238–0258).

Asagumo then appears in disguise with a GPS device. She is convinced the meetings are innocent but wants to "confirm" them, and she declares herself ready to step aside (s021:p0137–0149). Yanami joins "as Lemon's friend", and N follows.

Two days of surveillance follow. N confronts Ayano and learns that Ayano had been asking Lemon for 恋愛相談 about Asagumo. To cover his own part, N improvises a lie: he claims to have a crush in the club. The lie produces a group outing. At the planetarium, Lemon blurts 「あたしの惚れた男なんだから」 and runs. Asagumo begs Ayano not to follow, and N goes after Lemon instead.

After three days of silence, Asagumo comes to N at midnight and offers to break up. N refuses on Lemon's behalf. Tsukinoki then drives the club to Shinshiro, where Lemon is staying with her grandmother. The trip includes:
- detours and Yanami throwing stones (the 3敗目 title);
- an overnight stay;
- Yanami's midnight admission of a wish she will not act on;
- Lemon's confession to N at a shrine that she had hoped the couple would split.

In the last movement:
- Lemon meets Asagumo alone (Intermission 2).
- Lemon meets Ayano at their old elementary school. The scene is told in third person: he silently concedes he loved her, and she releases him.
- N arranges for Ayano to walk her home. Her last "わがまま" is withheld.
- The epilogue restores the daily round, with Lemon and Asagumo now friends.
- Yanami's Instagram 匂わせ has trapped her into producing a boyfriend. N ends with 「……八奈見さん、彼氏作ったら？」.

---

## 3. Causal episode segmentation

| # | locator | episode | cause → consequence |
|---|---|---|---|
| E01 | s010–s013:p0023 | Yanami at N's house; Kaju's interview | Sōmen surplus (s011:p0042–0052) → Yanami delivers to friends → first home visit; Kaju executes U01's 面接 (s011:p0082) |
| E02 | s013:p0024–0188 | Club meeting | Council requires a summer report; Tsukinoki forgot it (p0089–0095) → 部誌 plan; Yanami announces the 同窓会 with Sōsuke and Karen (p0152–0164) |
| E03 | s013:p0206–s015:p0029 | Shikiya at the vending machine | Exhaustion → N buys her drink with her coins and pours it → she asks after Tsukinoki and Tamaki → N keeps her handkerchief (thread to s036:p0136) |
| E04 | s015:p0030–s017:p0108 | Library help | Tsukinoki is 図書委員 → Komari and N sort books. Komari's ranking and her report on Lemon's running set up both BW-V02 and the sighting thread (p0086) |
| E05 | s017:p0109–s019:p0049 | Ayano's bracelet; Lemon primping | Ayano at school + Lemon's hair-clip care → N's 「まさかな」 (s019:p0048–0049) |
| E06 | s019:p0050–0120 | Kaju's pancakes | Kaju probes N's friend; Yanami's LINE invitation; Kaju makes N answer the call (p0120) |
| E07 | s019:p0123–0273 | Café | 同窓会 debrief → 匂わせ photo → sighting of Lemon and Ayano → 「浮気だよ？」 → bill leverage forces N to follow (p0270) |
| E08 | s019:p0283–s021:p0185 | Asagumo; investigation compact | GPS and suspicion → in N's room, 「身を引く覚悟です」 → Yanami joins, then N |
| E09 | s022 | Intermission: Kaju and Gon | N's dismissal 「大人の話」 (s021:p0073) → Kaju misreads a 修羅場 with two women |
| E10 | s023–s025:p0026 | Market surveillance | Yanami's gaffe 「並ぶとお似合い」 → N–Asagumo talk → fitting room → Asagumo pushes N out to speak to Ayano |
| E11 | s025:p0027–0157 | N confronts Ayano | Bluff → 恋愛相談 revealed → **N's improvised lie** → Ayano infers a club crush → group outing planned |
| E12 | s025:p0164–0183 | Phone call with Yanami | Yanami volunteers for the outing (friends all have boyfriends) |
| E13 | s025:p0186–s027:p0150 | 地下資源館 / planetarium | Ayano tries to pair N with Yanami → Lemon refuses Ayano's pairing |
| E14 | s027:p0151–0213 | The slip | 「あたしの惚れた男」 → Lemon runs → Asagumo stops Ayano → N chases |
| E15 | s027:p0215–0276 | Bus stop | Fairy tale; 「ホントに……いいんだよ」 → three days of silence |
| E16 | s027:p0282–0354 | Asagumo at midnight | Silence → offer to break up → N: 「それは違うよ」 / 「任せてくれないか」; GPS surrendered |
| E17 | s027:p0362–0387 | Tsukinoki's call | Track captain's request; Tsukinoki got the story out of Yanami → trip |
| E18 | s028–s030:p0205 | Drive to Shinshiro | Detours; fujoshi code; crab neglect → stones; Lemon pulls Yanami into the river |
| E19 | s030:p0209–0421 | Grandmother's house | Sushi; the stay; the grandmother conflates N with the boy Lemon talked about |
| E20 | s030:p0426–0536 | Midnight with Yanami | Her critique → N stops her → 「取っちゃえばいいんだよ」 → she sends N to the shrine |
| E21 | s030:p0539–s032:p0084 | Shrine | Lemon's account; 「悪い子だ」 → N's "female friend" story → Lemon promises to talk and asks N to come with her |
| E22 | s032:p0088–0143 | Morning | Lemon recovered; grandmother's verdict on N |
| E23 | s033 | Intermission: Lemon and Asagumo | Asagumo throws away the device; 「秘密に」 |
| E24 | s034:p0001–0090 | N escorts Lemon | Bookshop small talk → school gate |
| E25 | s034:p0094–0273 | Lemon and Ayano (3rd person) | Shared history → his silent admission → release |
| E26 | s034:p0275–0392 | N and Ayano become friends | → N arranges the walk home → わがまま (withheld) |
| E27 | s036:p0001–0150 | Epilogue morning | Kaju's 切り火; Asagumo's 悪い子; チハちゃん; Shikiya's 野暮; Komari's BL projection |
| E28 | s036:p0156–0282 | Emergency stairs | Yanami learns the outcome late; 部誌 contents; 匂わせ trap → asks to borrow Ayano |
| E29 | s038; BW-V02 | Codas | Kaju's room search; the dawn run with Komari and Lemon |

---

## 4. Literary construction

**CA-CL-U02-002 (OBSERVATION; change of convention against U01 CL-002/003).** The narration leaves N inside a main chapter for the first time.
- In U01, main chapters "never leave N's perception" (U01 CL-002), and the third-person Intermissions were separate labelled units (CL-003).
- In V02 the two labelled Intermissions continue that pattern (s022 Kaju-focal; s033 Lemon-focal, with a grandmother perspective at p0010–0012: 「まるで笑顔を貼りつけた人形のようだった」 p0011).
- But **4敗目 switches to third person, Lemon-focal, without a label** (s034:p0094–0273). It refers to her as 檸檬 and to him as 光希 (p0209, p0269), not the narrator's 焼塩/綾野.
- It also briefly enters Ayano: 「朝雲千早に対する自分の気持ち。そして檸檬に対する自分の気持ち」 (p0226).
- After N has gone home (p0378), the chapter ends with dialogue no narrator witnesses (p0379–0392). The last line, 「そして焼塩檸檬は口を開いた」 (p0392), turns the chapter title into a closing sentence.

INFERENCE: the volume gives the decisive scene to the "loser heroine" herself and removes the narrator, who calls himself 背景キャラ (s027:p0211), from it. The structure enacts his own claim that he is not the protagonist of this story.

**CA-CL-U02-003 (NARRATOR_PRESENTATION + OBSERVATION).** Withholding is graded by audience.
1. *Withheld from everyone in the text.* Lemon's 「最初で最後のわがまま」 (s034:p0388). The narration gives only 「彼女が欲しいのは二人だけの小さな秘密」 (p0391). Illustration `00018` (hand-holding, viewer's position) supplies a visual hint the prose never confirms.
2. *Withheld from N, given to the reader.*
   - The 3rd-person Lemon–Ayano exchange, including 「光希、あたしのことが好きだったんだね」 / 「沈黙。それが答えだ」 (p0216–0217).
   - Asagumo binning the device and breaking her promise to N (s033:p0055–0061, 「温水さんには秘密に」).
   - In the epilogue N asks whether she tracked Lemon too, and her riddle-answer (s036:p0054–0059) is dramatic irony in the reader's favour. This is the same mechanism as U01 CL-004.
3. *Withheld by N from characters.*
   - Lemon's tears (s032:p0001–0009).
   - That Asagumo already knew (「それを言うのは俺じゃない」 s032:p0060).
   - The outcome, from Yanami (s036:p0159–0162).
4. *Disclosed out of order.* Lemon polishing her hair clip and changing clothes in the club room (s019:p0030–0037) comes ~40,000 characters before she explains it (「可愛く見られたいって、思っちゃったの」 s030:p0643; spare uniform p0647).

**CA-CL-U02-004 (INFERENCE; authorial patterning, extends U01 CL-023).** Every embedded text rhymes with the main plot. None of the authors is shown to intend the rhyme.
- Komari's villainess *wants* the 婚約破棄 and is frustrated by a prince who is too kind (s017:p0013–0050). This mirrors Asagumo's "身を引く覚悟" (s021:p0149), later retracted as 「口だけ」 (s027:p0306), and Ayano's kindness (s023:p0169).
- Lemon's fairy tale tells of a girl who loves running and a reading prince who teaches her 礼儀作法 and ダンス until she reaches the castle, 「めでたしめでたし」 (s027:p0255–0263). The 3rd-person section later gives the literal referent: Ayano drilled her through the 推薦 route into Tsuwabuki (s034:p0159–0178).
- Her 絵日記 shows five people in a car heading for a castle bearing the school crest. N notices that Lemon is not in the car (s036:p0206–0207).
- Yanami's 『君におはよう』 is a girl who fails to greet ○○君 at a crossing and finds the sausage 「少しほろ苦い」 (s036:p0237). HYPOTHESIS: it echoes her lost morning routine with Sōsuke (U01 diag 6, s023:p0194). Rival: pure food comedy, and Yanami frames it as sausage research (「実際に食べた甲斐があった」 p0241).
- Tsukinoki's literati isekai (s028) is the exception: comic BL, a rhyme only with her own appetite for N's reactions.

**CA-CL-U02-005 (INFERENCE).** The 悪い子 motif is distributed across all three women and licensed by the narrator.
- Yanami: 「檸檬ちゃんを私みたいな悪い子にしてこよっか」 (s030:p0534). N's internal reply: 「悪い子はもう間に合っている」 (p0536).
- Lemon: 「あたし……あたし、悪い子だ」 (s030:p0662).
- N tells Lemon about a 「女友達」, who is Yanami, unnamed (s032:p0014–0029). Lemon calls her 「悪い女」, and N silently thanks her: 「ありがとう、悪い女」 (p0032).
- N on the escort: 「こんな夜くらい、誰だって少しだけ悪い子でいいはずだ」 (s034:p0375).
- Asagumo: 「私こう見えて悪い子なんです」 / N: 「……もう知ってる」 (s036:p0067–0068).
- Counter-term: 「いい子の八奈見ちゃん」 / 「お帰り、いい子の八奈見さん」 (s030:p0503–0504).

The label shifts between two meanings: a wish that would harm a friend (Lemon, Yanami), and a small sanctioned transgression (the escort, Asagumo's broken promise). The narrator is the one who licenses the second kind.

**CA-CL-U02-006 (OBSERVATION).** The comic devices of U01 continue, with additions.
- *Split tsukkomi* (U01 CL-019): 「チョロいなこいつ」 (s021); 「卑しい系女子」 (s021:p0128); the café's 「よし、これはデートじゃない」 (s019:p0151).
- *Food:* see §5.2.
- *Fujoshi code:* Tsukinoki's 左=攻め/右=受け, played on souvenir placement. Komari: 「こ、これなら、人前でも、だ、談議が出来る」 (s030:p0014).
- *Number gags:* 「末端価格３０万円分の素麵」 (s011:p0045); 「一年ぶり十五回目のナイスバディ」 (s028:p0127); the diet arithmetic 250g/week → 「１２㎏も痩せちゃう」 → 7,200 kcal → 20 cup noodles (s036:p0176–0191).
- *Innuendo:* Shikiya's 「……いっぱいで……あふれそう」 (s015:p0007); Komari's 「イ、イクラ……は、初めてだから」 (s030:p0327).
- *Bathos at peaks:*
  - Ayano's blush, then N's 「最終巻か」 (s027:p0174).
  - Yanami escaping her spiral by reciting primes, 「よし、越えた！」 (s030:p0477–0480).
  - 「これ、俺は悪くないよな？…証拠映像は撮ってある」 (s030:p0203–0204).

**CA-CL-U02-007 (INFERENCE).** The genre frame is tested on a girl who never confessed. The afterword states this design: 「１巻で唯一、自分の気持ちを伝えられなかった檸檬ちゃんのお話」 (s037:p0003). That is paratext and the author's statement, not evidence of character.
- N's genre literacy again predicts and deflates: 「フラグ…差分画像回収」 (s027:p0308); 「最終巻か」.
- But it is also turned on himself. 「背景キャラの出番じゃない。だけど焼塩には、追いかけてくれる主人公はいないのだ」 (s027:p0211–0213) puts him into the role while denying it.
- The resolution is acknowledgement, not reversal: 「これは気付いた瞬間に終わった恋だ」 (s034:p0234).
- The epilogue title (「ハッピーエンドの向こう側」) answers Lemon's 「物語はね、いつだってめでたしめでたしで終わりなの」 (s027:p0267). The volume continues past the point where her tale stops.

**CA-CL-U02-008 (OBSERVATION).** Pacing and juxtaposition.
- The final days are counted down: 「夏休みもあと四日」 (s027:p0285); 「明日が夏休み最終日」 (s034:p0029); 「始業式」 two days off (s034:p0064). Then 「あの夜から二日後」 (s036:p0001).
- Three days of silence pass in a paragraph (s027:p0282–0285).
- The volume's sharpest juxtaposition is internal and explicit. Yanami's 「取っちゃえばいいんだよ」 (s030:p0514) and Lemon's 「もしこのまま二人が別れたら」 (p0654) are joined by N's recall: 「『取っちゃえばいいんだよ──』」 (p0657).
- The 3rd-person 4敗目 sits between two N-first-person bookends, the school gate (p0090) and N's return (p0275).
- The bonus story is placed *after* the afterword (s038). Its first line places it after the Shinshiro overnight (s038:p0001); the afterword places it after 3敗目 (s037:p0017–0018).

---

## 5. Character observations

Rule applied: any claim of *change* cites the located U01 state. Otherwise the claim is about V02 alone.

### 5.1 温水和彦 (N)

- **CA-CL-U02-009 (INFERENCE; development vs state).**
  - *U01 state:* new willingness to initiate (U01 §4.1: s033:p0243–0257; s035:p0213). He "needs Lemon's prod and Yanami's presence to act"; durability UNRESOLVED (U01 open Q8).
  - *V02:* the initiative recurs across a second volume and grows in scale.
    - 「自然と口が動いた。俺も協力させてもらうよ」 (s021:p0174–0175).
    - He chases Lemon: 「焼塩は俺が追いかけるから！」 (s027:p0207).
    - He refuses Asagumo's breakup (「それは違うよ」 p0323) and takes on Lemon's case without a plan (「あいつのことは俺に任せてくれないか」 p0350; 「もちろん何か考えがあるわけじゃない」 p0351).
    - On the escort: 「考えるより先に動くと決めた」 (s034:p0345).
  - *Counter-evidence: prompts are still external.* Yanami asks 「温水君はどうする？」 before he joins (s021:p0172). Yanami shakes him before the chase (s027:p0199). Tsukinoki organises the trip (s027:p0387). His own retrospect: 「なんで協力するなんて言ったかな……」 (s023:p0008).
  - *Reading:* persistence across two volumes is now OBSERVED. Whether it is self-generated remains HYPOTHESIS.
- **CA-CL-U02-010 (NARRATOR_PRESENTATION; new depth of self-audit).**
  - N exposes his own motive as self-serving: 「その先にハッピーエンドがあるなんて、そんな期待が心の隅に少しだけ……あった」 (s027:p0204–0205); 「全部無視した甘えた妄想だ」 (p0206).
  - At the bus stop he says he half-prayed not to find her, and calls himself 「希望の灯を消しに来た執行人」 (p0230–0234).
  - INFERENCE: this goes beyond U01, where denial-by-assertion revealed his loneliness (U01 CL-025). Here the narrator indicts himself explicitly. He is still the sole authority for that indictment.
- **CA-CL-U02-011 (OBSERVATION; counter-generalisation on discretion).**
  - N guards some confidences: Lemon's tears (s032:p0001–0002); Asagumo's knowledge (s032:p0060); the outcome, from Yanami (s036:p0162, 「他人に無闇に話せないだろ」).
  - He breaks others:
    - He blurts Ayano's private disclosure (s025:p0089) to Lemon: 「え？　あいつら、キスはもう済ませてるんだろ？」 (s030:p0624). He then blames Ayano: 「綾野のやつ、変なところで気を遣ってやがった」 (p0629).
    - He narrates Yanami's private disposition to Lemon as 「俺の女友達の話」 (s032:p0014–0029). Lemon cannot identify her, but the reader can.
  - Discretion is therefore selective, not a trait.
- **Gaze vs conduct (OBSERVATION; continues U01 §4.1).**
  - Narration leers: 「目に優しい光景」 (BW-V02:s001:p0025); Shikiya's 「俺好みな要素」 (s013:p0207); imagining Yanami's 胸回り via Lemon's T-shirt (s032:p0118).
  - Conduct protects: he averts his eyes and leaves (s019:p0016); he picks up Lemon's sock through a handkerchief (s019:p0044).
  - Komari names the gaze: 「視線が、いやらしい」 (BW-V02:s001:p0029); 「先輩にまで、セクハラ」 (s032:p0131).
- **Self-model on romance (SELF_REPORT, mixed).**
  - 「付き合うイメージが全く出来ない」 (s023:p0201).
  - 「最近下手に人付き合いが増えた分、かえって恋愛が縁遠く思えてくる」 (p0203).
  - 「出来ればスマホ画面から出てこないくらいが丁度いい」 (s036:p0106).
  - Against these: 「ラノベで見たような展開に正直ちょっと心惹かれる自分がいる」 (s036:p0266–0268) and 「モテ期とか来てんじゃないか」 (BW-V02:s001:p0076).
- **Friendship epistemics (OBSERVATION; links to U01 s037).**
  - 「意思疎通のプロセスを経てない」 (s034:p0308).
  - Recalling Yanami's "already friends": 「わりと衝撃的な事件だった」 (p0310).
  - Ayano repeats the move (「俺と温水もいつの間にか友達になってただろ」 p0319). N: 「え、俺たち友達なんだ」 / 「ふつつか者ですが」 (p0320–0325).
  - The U01 ending's structure is replayed with a boy, and its comedy is self-aware: 「前回はプロポーズをする側で、今回はされる側だ」 (p0328).
- **Ordinary facts.**
  - Age 15 (s030:p0301).
  - Rides the tram from 精文館 (s010:p0001).
  - His web novel is at ep. 5 with 4 bookmarks (s013:p0119–0120).
  - Twitter: 0 followers (s027:p0111).
  - He commutes by train (s036:p0043).
  - Summer: online games, manga, LNs, anime, token homework (s036:p0005–0006).

### 5.2 八奈見杏菜 (Y)

- **CA-CL-U02-012 (SELF_REPORT vs OBSERVATION; continuing attachment).**
  - *U01 state:* declared continuing love for Sōsuke (CL-011; s035:p0004).
  - *V02 self-reports of recovery:* 「二人は付き合うことによって私を幸せにしてくれたの…感謝しかないかな」 (s013:p0182), backed by a self-help book (p0185); 「当分彼氏とかいいかな」 (s019:p0222).
  - *Observed:*
    - 「……世界なんて滅べばいい」 after the 同窓会 (s019:p0146).
    - The couple's 「シットリ期」 catalogue (p0158–0162).
    - Her frame for a hypothetical outing with Sōsuke: 「浮気だよ？」 (p0258).
    - The Karen-shadow monologue: 「どこかで私の影を感じることもあるはずだし」 (s030:p0466). It includes 「私があげたものとか」 and needs primes to escape (p0471–0480).
  - INFERENCE: the attachment persists, and the self-reports function as performed resolution. Rival: she is honestly in transition, and the "relapses" are prompted by contact (the 同窓会, the Lemon case).
- **CA-CL-U02-013 (OBSERVATION + INFERENCE; moral agency).**
  - She commits on Lemon's behalf before N does (s021:p0161–0166, 「私、檸檬ちゃんの友達だから彼女の味方だよ？」).
  - She states the motive as protection and correction: 「守ってあげられるのも、𠮟ってあげられるのも。私たちだけでしょ？」 (s023:p0044).
  - She restrains herself from talking to Lemon: 「良くないこと言っちゃいそうで」 (s030:p0455).
  - She shows N a face 「今まで俺に見せたことのない顔」 (p0511) while saying 「取っちゃえばいいんだよ」 (p0514). She then concedes the norm: 「納得は出来ないけど、それが正しいのは私にも分かるよ」 (p0516).
  - Her critique of Asagumo is principled, not merely partisan: 「中途半端に二人の仲を試そうとするのは違うと思う。絶対」 (p0464). It is also biased by her own history, which she herself connects to Karen (p0466).
- **Advice that N internalises (OBSERVATION).**
  - Yanami: 「誰かが心配して、気にかけてくれてるってことが分かれば、それで充分なの」 (s023:p0130).
  - N later: 「八奈見の言葉を借りれば…それさえ伝わればいい」 (s030:p0348).
  - The transfer runs from Y to N, the reverse of U01's ledger pedagogy.
- **Appetite and body (OBSERVATION).**
  - Appetite: curry seconds (s011:p0060); 鮎 「骨ごといける」 (s023:p0049); 五平餅 negotiation (s028:p0133–0140); sushi 「完封勝利」 (s030:p0426); three toasts (s032:p0092); おぐらサンド ×2 (s036:p0160, p0188).
  - *New strand: weight and 糖質 anxiety.*
    - 「太ってないですけど!?」 (s019:p0177); 「太ってません」 (s028:p0127).
    - Lemon's 「思ったより重──」 (s030:p0234) and the T-shirt size (p0244; s032:p0110).
    - The diet syllogism (s036:p0176–0191).
  - U01 had appetite without weight talk. This is a NEW topic in V02, not evidence of change in her.
- **Social facts.**
  - Many middle-school boys contacted her after the 同窓会; she fears looking 「チョロそう」 (s019:p0214–0228).
  - 「友達みんな彼氏いるしね」 (s025:p0178).
  - LINE name Yana-Chan (s019:p0102).
  - She did not know N's given name (s021:p0079).
  - Her 匂わせ produced a rumoured boyfriend she must now produce (s036:p0245–0258).

### 5.3 焼塩檸檬 (Yk)

- **CA-CL-U02-014 (SELF_REPORT; trait now self-named).**
  - Her trait: 「ごめん、あたしの悪い癖だよね。テンパるとすぐ逃げ出しちゃってさ」 (s030:p0590).
  - Corroborating behaviour: flight from the planetarium (s027:p0180); the bus home (p0270); unanswered LINE and skipped track (p0282, p0301); her departure to Shinshiro.
  - *U01 state:* coping was "two observations one day apart", not a trait (U01 CL-012). V02 supplies the self-report and repeated behaviour, which upgrades it to a trait under stress. The 2秒で泣ける principle from U01 is not invoked.
- **Self-image vs conduct (OBSERVATION).**
  - She casts herself as a supporter: 「あたしはあの二人の応援団みたいなもんだから」 (s027:p0053); 「……いいの。あたしはこれでいいの」 (p0055).
  - Her conduct shows primping for Ayano (s019:p0030–0037), explained later (s030:p0643–0647).
  - N's narration had credited her with having 「とっくに自分の気持ちに折り合いをつけている」 (s027:p0057). That is narrator inference, falsified within the same chapter (p0161).
- **History (OBSERVATION, s034 3rd-person; OTHER_REPORT where Ayano speaks).**
  - She has known Ayano since 小2 (p0130–0137).
  - He told her book plots, and lied that Harry marries Hermione (p0150–0151).
  - The 推薦 strategy, including researching teachers (p0159–0176).
  - Middle-school track captain on his advice (p0178).
  - A family of scholars and lawyers, and her complex about it (p0190–0191, Ayano recalling her words).
  - Her goal: 「光希と一緒の学校に行きたかったの」 (p0195).
- **Generosity and physical ease.**
  - She moves sea urchin and abalone to Komari's plate (s030:p0332–0336).
  - She gave Komari shoes and carries her when she tires (per Komari, s017:p0074; enacted in BW-V02:s001:p0069–0070).
  - She holds N's arm to read his watch (s034:p0043).
  - 「でもぬっくんだし、大丈夫でしょ？」 (s030:p0247).
- **Closure state (UNRESOLVED).** 「少しだけ休んだら、いつもの元気なあたしに戻るから」 (s034:p0273). In the epilogue she is cheerful and has a new friendship (s036:p0071–0086). She is scolded for running off during warm-up (s036:p0167); that is a minor recurrence of flight, or just Lemon.

### 5.4 小鞠知花 (Km)

- Address 温水 / お前 (「……お、お前、適当に言ってる、だろ」 s017:p0079); stutter throughout; phone text at first (s013:p0039). N: 「好感度がリセット」 (p0042).
- **Competence (OBSERVATION).**
  - Ranked 日間総合8位 under the pen name 久遠ウサギ (s015:p0071–0072).
  - She gives N advice: 「好きなモノ、書くのが一番。ぬ、温水も今のまま、頑張れ」 (s017:p0008). Compare U01, where she rated N's chapter lowest (U01 neutral §4); the relation has shifted from critic to peer-encourager.
- **Perception.**
  - She noticed Lemon with someone and would not say who (s017:p0086).
  - Per N, 「小鞠も多分前から気付いてた」 (s030:p0609; N's report).
- **Fluency by domain.** BL-code talk with Tsukinoki is easy (s030:p0014–0048); jabs remain (「し、死ね……」 s017:p0072; BW p0040).
- **New facts (BW-V02).** A younger brother and sister, 「チビスケ」 (s001:p0038). Gym uniform reads 『１‐Ａ　小鞠』 (p0006).

### 5.5 温水佳樹 (Kj)

- **Execution of the U01 threat.** *U01 state:* 「佳樹が責任持って面接しないと」 (V01:s023:p0055).
  - V02: she interviews Yanami with paper and recorder (s011:p0082–0083), starting with 「お兄様との馴れ初め」 (s013:p0001).
  - She later apologises to Yanami for it (s021:p0058).
- **Concern vs gatekeeping (HYPOTHESIS; both still present, U01 §4.5).**
  - Concern: 「お兄様、少し楽しそうに見えます」 (s036:p0022); 火打石 切り火 (p0031–0033).
  - Gatekeeping and possessiveness:
    - 「友達でもその先を考えておくべきです！」 (s019:p0090);
    - 「お兄様が……遠くに行ってしまう……」 (s022:p0004);
    - she misreads Asagumo as a second romantic interest (p0015–0017).
  - *New intensity (bonus s038):*
    - she is unusually lonely when N stays out;
    - she once tried to follow him on a school trip and was caught at the station (p0004);
    - she searched his room and arranged his imouto LNs on the desk with 付箋 (p0024–0035);
    - then: 「……お兄様、お昼ご飯の準備が出来ましたよ」 (p0040).
  - Readings: comic menace, teasing, or reproach. All are live.
- **Register.** With Gon she partly drops です・ます (「ならんもん」, 「いいよぉ」 s022:p0030–0039). Her nickname for N there is ヌクちゃん. Age 14; 桃園中 2年3組 (s022:p0001, p0041).

### 5.6 Asagumo, Ayano, seniors, others

- **朝雲千早 (As).**
  - She self-reports sincerity and readiness to withdraw (s021:p0137–0149) while running GPS surveillance (s023:p0075–0080).
  - She retracts the first as 「口だけで」 (s027:p0306) and names her fear: 「下手なことを言って嫌われたくない」 (p0314).
  - She breaks her promise to N once, by choice (s033:p0058).
  - She claims near-photographic memory for text (s021:p0081).
  - Career aim: 司書 (s023:p0159).
  - She is witty and self-aware: 「私こう見えて悪い子なんです」 (s036:p0067).
  - Development (INFERENCE): from triangulating through third parties to direct talk. 「二人だけで会うのは初めてですね」 (s033:p0026); 「あなたのことが知りたいんです」 (p0035).
- **綾野光希 (Ay).**
  - *U01 state:* "fond, considerate and oblivious" (U01 §4.6).
  - V02 confirms the fondness and complicates the obliviousness:
    - He sought Lemon's advice on intimacy (s025:p0086–0095) while N labels him 「超絶鈍感キャラ」 (p0097).
    - In s034 he admits, by silence, a past love for Lemon (p0217).
    - He goes without Asagumo's bracelet that night (p0372), and N asks 「どこまでが天然なんだ……？」 (p0373).
  - Competent organiser: LINE group, tickets, transport (s025:p0200–0201; s027:p0118).
  - Aims at 本に関わる仕事 and a Tokyo university (s023:p0149–0154; s034:p0240–0249).
- **月之木古都 (Tk).**
  - Engineer of situations: the four-hour detour (「人生には冗長性が必要よ」 s030:p0087); the overnight stay, planned and kept from N (p0366–0368).
  - Mentor line: 「何でもすぐに解決を急ぐのは君の悪い癖だね」 / 「まずは彼女に寄り添ってあげなさい」 (p0222–0224).
  - New fact (SELF_REPORT): formerly on the student council (p0105).
  - She got the story out of Yanami under pressure (s027:p0381).
- **玉木慎太郎 (Tm).** Off-page mostly. 受験生. Tsukinoki stood him up for a study session (s030:p0138).
- **志喜屋夢子 (Sk).**
  - Dependence comedy (s013:p0209–0216).
  - She asks about Tsukinoki by given name, 「古都さん」, and about Tsukinoki–Tamaki (s015:p0020–0025). This bears on U01 open Q9.
  - She reties N's tie, finds a long black hair (Kaju's) and apologises: 「……ごめん……野暮を……した」 (s036:p0125–0133).
  - The afterword (paratext) says she 「じんわりと温水君の周りに忍び寄って」 (s037:p0006).
- **Lemon's grandmother.**
  - Former university professor (OTHER_REPORT, Yanami, s030:p0287).
  - Perceptive about family silence: 「家族だからこそ聞けないことや言えないこと」 (p0397).
  - She conflates N with the boy of Lemon's stories (p0399–0421).
- **権藤アサミ (Gon).** Kaju's best friend, tall and mature. She speaks Mikawa-dialect forms: 「言ってみりん」, 「じゃんね」, 「鼻が高いら？」 (s022:p0011–0027).
- **Unnamed second-year 図書委員** (s015:p0040–0047).
- **Unnamed 女子陸上部の部長** (OTHER_REPORT, s027:p0381; s030:p0105).

---

## 6. Directed relationships

Each direction is separate. R = romantic reading; NR = non-romantic readings.

- **N→Y.**
  - OBSERVATION:
    - he follows her lead into the case (s021:p0172–0175);
    - he stops her criticism, 「八奈見さんには他の人を悪く言って欲しくないっていうか」 (s030:p0494), with the narrated motive 「理屈の通らない衝動」 (p0486);
    - he cannot look away from her unseen face (p0511–0513);
    - 「八奈見と自分の差を感じる…焦燥に似た感覚」 (p0519–0520).
  - Competing readings:
    - R: an admiration-anxiety that goes beyond friendship.
    - NR (a): protective idealisation of a friend's goodness (「お帰り、いい子の八奈見さん」 p0504).
    - NR (b): peer comparison, measuring his own immaturity.
  - Against R: 「よし、これはデートじゃない」 with relief (s019:p0151); the final 「彼氏作ったら？」 (s036:p0282).
  - **UNRESOLVED.** This is the volume's strongest R-adjacent passage, continuing U01 diag 11.
- **Y→N.**
  - OBSERVATION:
    - she uses N as a confidant and outlet (café; midnight);
    - she seeks his company (LINE invitation s019:p0102, call p0120);
    - she grips his arm (s019:p0280);
    - she polices his reception of her: 「私が口を付けたのそれほど嫌なの？」 (s019:p0166).
  - Against R:
    - she agrees N is a safe exception: 「でもぬっくんだし、大丈夫でしょ？」 / 「まあそうだけど！」 (s030:p0247);
    - she says 男子と関わるのはしばらくいい (s019:p0233);
    - for the fake boyfriend she asks to borrow **Ayano**, not N (s036:p0272).
  - Leaning: NR (close friend / confidant), with instrumental use (the bill leverage s019:p0270; using N's hand for 匂わせ p0191–0198). Confidence medium.
- **N→Yk.** Solidarity and guilt: 「俺だけは彼女の涙を忘れないでいよう」 (s032:p0001–0002).
  - R rival: 「───綺麗だな」 (s030:p0554).
  - Against R: N's own denial to Ayano (s025:p0138) and his "category" musing (s025:p0139–0140).
  - Leaning NR, with an aesthetic and attraction register in narration.
- **Yk→N.** Trust and reliance:
  - 「あたしについて来てくれないかな！」 (s032:p0070);
  - 「ぬっくん、そーゆーとこだなー」 (p0080);
  - 「……ぬっくん、ありがとね」 with a wink (s036:p0080);
  - de-gendered ease (s030:p0247).
  - R unsupported.
- **Yk→Ay.** Love, unspoken until the slip, then released: 「好きな人が、自分のことを好きだって。それだけであたしは充分幸せだよ」 (s034:p0231); 「好きだよ、光希」 (p0381).
- **Ay→Yk.**
  - Past love, conceded by silence (p0217).
  - Present: friendship, gratitude and admiration (「俺にとっては檸檬の方が凄いよ」 p0251).
  - The escort and the わがまま leave the residue UNRESOLVED.
- **As→Ay.** Love and insecurity: 「私といる時、光希さんはあんな顔は」 (s023:p0171); surveillance; 「私、光希さんの彼女です！」 (s027:p0191).
- **Ay→As.** Commitment, framed as shared vocation (s034:p0249). He chooses her at the planetarium (s027:p0195).
- **As→Yk / Yk→As.**
  - From rivalry to friendship: 「私とお話ししてくれませんか？」 (s033:p0035) → チハちゃん / 檸檬さん; arm in arm (s036:p0071–0086).
  - As's GPS hint (s036:p0057) leaves a trace of surveillance.
- **Y→Yk / Yk→Y.**
  - Y→Yk: protective loyalty (s021:p0166; s023:p0044).
  - Yk→Y: affectionate horseplay; the river pull (s030:p0200–0202); mutual poking (s032:p0093–0094).
  - Y's restraint shows awareness that her own view could harm Lemon (s030:p0455).
- **N→Ay / Ay→N.**
  - Ay→N: high regard (「温水にはかなわないな」 s025:p0059); 「お前、いいやつだな」 (s034:p0302); an offer of future help in love (s036:p0103).
  - N→Ay: irritation at the 「八奈見に振られた男」 role (s025:p0196), then acceptance of friendship (s034:p0320–0326).
- **N→As / As→N.**
  - N: firm and protective of Lemon (s027:p0338); uses 君 once (s021:p0154).
  - As: a revised view, 「温水さんって結構優しいんですね。私、誤解してました」 (s023:p0194). This continues U01's 誤解 chain (CL-019): 「俺への誤解、学年中に蔓延している」 (p0195).
- **Kj→N.** Care plus surveillance (§5.5).
- **N→Kj.** Uses her as a mental cold shower (s032:p0120). Head pat (s019:p0098). Says お兄ちゃん aloud (s021:p0073).
- **Km→N.** From critic to peer (§5.4). Gatekeeping of his gaze (BW; s032:p0131). Projects BL pairings onto him (s036:p0144–0148).
- **Tk→N.** Teasing affection (「お姉さん、温水君のリアクションが大好物なの」 s030:p0100). Mentoring (p0222–0224).
- **Sk→N.** Dependence (s013); a guardian gesture (the tie, s036:p0127); the misreading in 野暮.
- **Y→H (Sōsuke).** Continuing attachment (§5.2, CL-U02-012). H does not appear on-page in V02.

---

## 7. Japanese language

### 7.1 Address and self-reference matrix (changes since U01 marked ▲)

| speaker | self | → N | → Y | → Yk | → Km | → Ay / As | others |
|---|---|---|---|---|---|---|---|
| **N** | 俺 | — | 八奈見さん (unchanged; s030:p0494, p0504; s036:p0282) | 焼塩; お前 | 小鞠; お前 | 綾野; お前 (s025:p0053) / 朝雲さん; ▲**君** once (「君だけでやってくれるかな」 s021:p0154) | Kaju: 佳樹; ▲self as **お兄ちゃん** aloud (s021:p0073) |
| **Y** | 私; ▲**あたし** once in agitation (s019:p0228); ▲**八奈見ちゃん** as self-reference (s028:p0127; s030:p0503) | 温水君 (unchanged); 君 in scolding (「君の悪いとこ」 s030:p0091) | — | 檸檬ちゃん | 小鞠ちゃん | 綾野君 (s036:p0272) / 朝雲さん | 華恋ちゃん; 草介 |
| **Yk** | あたし; ▲**私たち** in the command 「私たちは三人で見る！」 (s027:p0154) | ぬっくん (unchanged) | 八奈ちゃん | 小鞠ちゃん | 光希; あんた (s027:p0154) / 朝雲さん → ▲**チハちゃん** (s036:p0071) | お婆ちゃん |
| **Km** | 私 | 温水 (stutter: ぬ、温水); お前 (s017:p0079) | — | 焼塩 (BW s001:p0011) | — | — | 先輩 |
| **Kj** | 佳樹 | お兄様 | 八奈見さん (s019:p0077) | 日焼けした方 (descriptive, p0092) | 小柄な方 | — | ▲ヌクちゃん used with Gon (s022) |
| **As** | 私 | 温水さん; ▲**和彦さん** once, to disambiguate from Kaju (s021:p0064, p0077) | 八奈見さん | 焼塩さん → ▲**檸檬さん** (s036:p0075) | — | 光希さん | です・ます throughout |
| **Ay** | 俺 | 温水; お前 | 八奈見さん (s034:p0298) | 檸檬; お前 (s034:p0141, p0190) | — | 千早 | — |
| **Tk** | 私; お姉さん (s030:p0100) | 温水君 | 八奈見ちゃん | 焼塩ちゃん | 小鞠ちゃん | — | Tamaki: あいつ |
| **Sk** | — | 文芸部の……少年 (s036:p0119) | — | — | — | — | Tsukinoki: 古都さん / 月之木先輩 (s015:p0020) |

**CA-CL-U02-015 (OBSERVATION; address invariant).** N↔Y address does not change across V02 (U01 §7 invariant).
- It holds at maximum intimacy (s030:p0494–0504) and at the close (s036:p0282).
- The narration uses bare 八奈見 throughout, as in U01.
- *New asymmetry:* Yanami did not know N's given name (「よく温水君の下の名前知ってたよね。私、知らなかったのに」 s021:p0079). Asagumo learned it by sight (p0081).

### 7.2 Register and anchors

- **Asagumo's です・ます** is uniform, including at midnight in tears (s027:p0303–0320). Her hyperformal 「完全に理解しました」 (s021:p0185) is comic.
- **Kaju's keigo** relaxes with Gon (s022). Her home register (「にゃー」 s019:p0098) is playful.
- **Gon's 三河弁**: -りん imperative, -ら, じゃんね, で (s022:p0011–0038). This is the first dialect speaker in the CA record.
- **Shikiya's ellipsis-chains**: 「新学期……ネクタイは……ちゃんと……締める……」 (s036:p0127). The tempo is a prose feature, not a vocal inference.
- **Yanami's register shifts:**
  - the mock-formal 「今の私は…鋼の心を持ってるの」 (s019:p0154);
  - the self-ironic 3rd-person 「八奈見ちゃん一年ぶり十五回目のナイスバディです」 (s028:p0127), a sports-tournament formula;
  - 「いい子の八奈見ちゃんです！」 (s030:p0503).
  - INFERENCE: self-reference by name marks a performed persona she steps into and out of.
- **そういうとこ formula** (U01 §7: s017:p0362 etc.) continues.
  - Yanami: 「そういうとこだよ温水君」 (s027:p0009); 「そーゆーとこだよ温水君」 (s030:p0089); 「そういうとこだよ温水君……」 (p0471).
  - Lemon: 「ぬっくん、そーゆーとこだなー」 (s032:p0080), followed by 「教えてやんないし」 (p0084).
  - The formula's referent is never stated. Lemon makes the withholding explicit.
- **Lemon's command register** at the slip: elongated 「みーつーき！」, then the run of 違う: 「違くて……違……違うから……違う……違う……」 (s027:p0176–0178). The repetition is a typographic collapse.
- **N's speech hedge** 「っていうか」 at the key moment: 「他の人を悪く言って欲しくないっていうか」 (s030:p0494). It is followed by narrated self-mockery, 「我ながら少しキモイ」 (p0495). This is the split tsukkomi turned on sincerity.
- **Title formulas.** Each chapter title pairs a girl's full name with a verb, except 3敗目. 3敗目 parodies John 8:7 (「…石を投げなさい」) and is literalised at s030:p0163–0166.
- **Ambiguity anchors.**
  - 「君も急いだ方がいいかもね」 (s030:p0421). Hurry to become Lemon's boyfriend, or hurry in love generally? N never resolves it.
  - 「……野暮を……した」 (s036:p0129). Shikiya's inference from the hair is unstated.
  - 「……浮気かもな」 (s034:p0358). Is Ayano joking or conceding?

---

## 8. Competing interpretations and counterevidence

**8.1 Why does N go after Lemon and take on her case?** (s027:p0207–0213, p0350)
- (a) *Solidarity and friendship.* Club tie; 「俺は焼塩の味方をしたいから」 (s027:p0335).
- (b) *Guilt repair.* He admits he had hoped for an Ayano–Lemon ending at Asagumo's expense (p0204–0206). Taking charge could be penance.
- (c) *Romantic interest in Lemon.* 「───綺麗だな」 (s030:p0554). Against it: his explicit denial (s025:p0138); no jealousy toward Ayano; he engineers Ayano walking her home (s034:p0350).
- (d) *Genre script.* 「追いかけてくれる主人公はいないのだ」 (s027:p0213): he steps into a vacant role.
- Assessment: (a)+(b)+(d) are mutually compatible and best supported. (c) is weak. *What would change this:* a later N self-report of feelings for Lemon.

**8.2 Yanami's 「取っちゃえばいいんだよ」** (s030:p0514)
- (a) *Loyalty taken to its logic.* She is Lemon's friend, and Asagumo offered to withdraw.
- (b) *Projection.* Her own wish about Sōsuke and Karen, sharpened by the Karen-shadow speech minutes earlier (p0466–0482).
- (c) *Testing N.* No evidence for this.
- Counterevidence to reading her as endorsing it: she concedes the norm at once (p0516) and has avoided Lemon to prevent saying it (p0455).
- Assessment: (a) with (b) as undertow. N's narration supports (b) only obliquely, through the "unseen face".

**8.3 Why does N stop Yanami's critique?** (s030:p0483–0496)
- (a) He protects her self-image as good: 「いい子の八奈見さん」.
- (b) He is uncomfortable hearing a friend attacked: 「鈍感だからって、人を不安にさせていいわけじゃない」 (p0489) partly concedes her point.
- (c) Romantic protectiveness: his self-labelled 「理屈の通らない衝動」 (p0486).
- (d) Self-protection, since the critique of an oblivious boyfriend implicates him. Speculative.
- She accepts the intervention cheerfully (p0499). It is not framed as a consent breach; compare U01 CL-022.

**8.4 Is Ayano oblivious?**
- (a) Yes: N's label 「超絶鈍感キャラ」 (s025:p0097); asking Lemon for intimacy advice.
- (b) Selectively: he loved her and moved on, and his obliviousness was to her *present* feeling. Evidence: silence (s034:p0217); 「これ以上は千早に悪い」 (p0352) shows awareness of a boundary.
- (c) Strategic: N's 「どこまでが天然なんだ」 (p0373); the missing bracelet (p0372). UNRESOLVED.

**8.5 Does Lemon's arc close?**
- *For closure:* the release scene; 「気付いた瞬間に終わった恋」 (p0234); friendship with Asagumo (s036); 「……ぬっくん、ありがとね」.
- *Against:* the withheld わがまま; 「少しだけ休んだら」 (p0273); scolded for running off (s036:p0167); the 絵日記 with Lemon absent from the car (p0206–0207).
- Assessment: a closed romantic hope with an open affective aftermath.

**8.6 Is Asagumo antagonist or mirror?**
- Antagonist case: GPS (s023:p0078); 「全部、私の計算通りでしたね」 (s023:p0161); the broken promise (s033:p0058).
- Mirror case:
  - she voices the same insecurity Yanami fears in Karen (s030:p0466);
  - she is self-indicting (s027:p0303–0318);
  - she seeks Lemon directly (s033).
- Yanami's verdict (s030:p0464) is OTHER_REPORT and partisan. N's 「もう知ってる」 (s036:p0068) treats 悪い子 as fond. Neither is the work's stance.

**8.7 Y→N romance (tracking, not asserting).**
- For:
  - the 匂わせ with N's hand (s019:p0191–0198);
  - jealousy-coded policing (p0166);
  - Kaju's and the grandmother's readings (s019:p0089–0092; s030:p0421 — the latter about Lemon);
  - N's 差 passage.
- Against:
  - the fake boyfriend she asks for is Ayano (s036:p0272);
  - 「まあそうだけど！」 (s030:p0247);
  - 「男子と関わるのはしばらくいいかな」 (s019:p0233);
  - her continuing Sōsuke attachment.
- Assessment: no romantic Y→N evidence in V02. A one-way N→Y reading stays UNRESOLVED (§6).

**8.8 Kaju in the bonus.** Possessive menace, or a playful sibling joke, or hurt at being left out of the overnight? All three are textually available (s038:p0004–0040). Her epilogue care (s036:p0018–0033) does not decide between them.

---

## 9. Diagnostic candidates

| # | ID | locator | anchor (≤25 chars) | why diagnostic | type |
|---|---|---|---|---|---|
| 1 | CA-EV-U02-001 | V02:s034:p0094–0273 | 「光希、あたしのことが好きだったんだね」 | An unlabelled 3rd-person section inside a main chapter; breaks the U01 convention | LITERARY |
| 2 | CA-EV-U02-002 | V02:s034:p0388–0392; img `00018` | 「最初で最後のわがまま」 | Content withheld from all; the illustration supplements it | LITERARY / ILLUS |
| 3 | CA-EV-U02-003 | V02:s027:p0204–0206 | 「甘えた妄想だ」 | The narrator indicts his own hope; motive self-audit | SUBTLE-CHAR |
| 4 | CA-EV-U02-004 | V02:s030:p0511–0514 | 「取っちゃえばいいんだよ」 | Yanami's "unseen face"; echoed at p0657 | SUBTLE-CHAR |
| 5 | CA-EV-U02-005 | V02:s030:p0519–0520 | 「八奈見と自分の差を感じる」 | Strongest R-adjacent N passage; also readable as peer comparison | ROMANCE-COMPETING |
| 6 | CA-EV-U02-006 | V02:s021:p0079 | 「私、知らなかったのに」 | Yanami never knew N's given name: the asymmetry of the friendship | ORDINARY-LIFE / LING |
| 7 | CA-EV-U02-007 | V02:s019:p0257–0258 | 「浮気だよ？」 | Yanami frames herself with Sōsuke as 浮気; reversed at s021:p0093 | SUBTLE-CHAR |
| 8 | CA-EV-U02-008 | V02:s030:p0624 | 「キスはもう済ませてるんだろ？」 | N breaches Ayano's confidence; counter to "discreet N" | COUNTER-GENERALISATION |
| 9 | CA-EV-U02-009 | V02:s019:p0030–0037 → s030:p0647 | 「昨日、きれいに磨いたばかり」 | Out-of-order disclosure: the primping is shown ~40k chars before it is explained | LITERARY |
| 10 | CA-EV-U02-010 | V02:s030:p0399–0421 | 「君も急いだ方がいいかもね」 | The grandmother's conflation; ambiguous advice | LING-AMBIGUITY |
| 11 | CA-EV-U02-011 | V02:s030:p0244–0247 | 「でもぬっくんだし、大丈夫でしょ？」 | Both girls agree N is a desexualised exception | ROMANCE-COMPETING |
| 12 | CA-EV-U02-012 | V02:s030:p0348 | 「八奈見の言葉を借りれば」 | N internalises Yanami's ethic (s023:p0130) | SUBTLE-CHAR |
| 13 | CA-EV-U02-013 | V02:s036:p0133 | 長い黒髪 (narration) | Kaju's hair in N's tie; Shikiya's 野暮 is unexplained. Planted or accidental? | LING-AMBIGUITY |
| 14 | CA-EV-U02-014 | V02:s021:p0154 | 「君だけでやってくれるかな」 | N's sole 君 to a girl (Asagumo), in refusal | LING |
| 15 | CA-EV-U02-015 | V02:s036:p0206–0207 | Lemon not in the car (narration) | The 絵日記's self-exclusion; open aftermath | SUBTLE-CHAR |

Further evidence anchors used in the claims:

| ID | locator | anchor | supports |
|---|---|---|---|
| CA-EV-U02-016 | V02:s021:p0149 | 「──身を引く覚悟です」 | §5.6 As; §8.6 |
| CA-EV-U02-017 | V02:s027:p0161 | 「あたしの惚れた男なんだから」 | E14 |
| CA-EV-U02-018 | V02:s027:p0350–0351 | 「あいつのことは俺に任せてくれないか」 | CL-U02-009 |
| CA-EV-U02-019 | V02:s030:p0590 | 「テンパるとすぐ逃げ出しちゃって」 | CL-U02-014 |
| CA-EV-U02-020 | V02:s030:p0662 | 「あたし……あたし、悪い子だ」 | CL-U02-005 |
| CA-EV-U02-021 | V02:s036:p0067–0068 | 「私こう見えて悪い子なんです」 | CL-U02-005 |
| CA-EV-U02-022 | V02:s023:p0044 | 「𠮟ってあげられるのも」 | CL-U02-013 |
| CA-EV-U02-023 | V02:s030:p0163–0166 | 「私ただの馬鹿じゃん！」 | §7.2 title literalisation |
| CA-EV-U02-024 | V02:s034:p0345 | 「考えるより先に動くと決めた」 | CL-U02-009; PRED-09 |
| CA-EV-U02-025 | V02:s038:p0024–0040 | 付箋 on imouto LNs (narration) | §5.5 |
| CA-EV-U02-026 | V02:s036:p0272 | 「綾野君を借りれるように」 | §6 Y→N, §8.7 |
| CA-EV-U02-027 | BW-V02:s001:p0038 | 「お、弟と妹、だ！」 | §5.4; §12 |

---

## 10. Prospective expectations for the next unit

Basis: admitted V01 and V02 text only.

**Contamination screen.**
- I hold vague franchise-level priors about which heroine later volumes foreground, and about the student council. Items about *which girl the next volume centres on* and about student-council plot are **omitted**.
- The afterword's 「次巻」 note (s037:p0014: 2学期; 「少し大人になった温水君」) and its Shikiya line (p0006) are admitted paratext. Items resting on them are marked (para).

| ID | expectation | V01/V02 basis | observable test | conf. |
|---|---|---|---|---|
| CA-PRED-U02-13 | N↔Y spoken address remains 八奈見さん / 温水君 | CL-U02-015 | any change = MISS | Medium-high |
| CA-PRED-U02-14 | Yanami's 匂わせ / fake-boyfriend problem is referred to or resolved early in the next unit | s036:p0245–0282 (volume ends mid-problem) | any on-page mention or resolution | Medium |
| CA-PRED-U02-15 | Shikiya's handkerchief is returned or mentioned, and she has at least one scene with N | s015:p0029; s036:p0136; s037:p0006 (para) | handkerchief mention; Sk–N scene | Medium |
| CA-PRED-U02-16 | Lemon–Asagumo friendship continues (チハちゃん); no renewed Lemon–Ayano romance plot | s036:p0071–0086; s034 | address チハちゃん recurs; no new Lemon→Ay bid | Medium |
| CA-PRED-U02-17 | Main chapters first-person N, with at least one third-person non-N section | CL-U02-002 | narration form | Medium-high |
| CA-PRED-U02-18 | Ayano appears as N's friend at least once (greeting, help, or confidences) | s034:p0319–0326; s036:p0103 | on-page Ay–N exchange | Medium-low |
| CA-PRED-U02-19 | Yanami's weight or 糖質 comedy recurs | §5.2 new strand | on-page weight/diet talk | Medium-high |
| CA-PRED-U02-20 | Kaju is shown monitoring N's social life again (food, questioning, room or phone) | s011; s019; s038 | any such scene | Medium ⚠ (generic; no claim about her role beyond the home) |
| CA-PRED-U02-21 | Komari's web-novel standing or her advice to N is referenced | s015:p0072; s017:p0008 | mention of ranking/story/pen name | Low-medium |
| CA-PRED-U02-22 | N keeps a confidence from one girl that another girl shares with him, and the text marks the withholding | CL-U02-011 | narrated withholding of a confided fact | Medium |
| CA-PRED-U02-23 | The 悪い子 / いい子 vocabulary recurs at least once | CL-U02-005 | lexical recurrence | Low-medium |
| CA-PRED-U02-24 | No romantic pairing for N is established | §6, §8.7 | any declared couple including N = MISS | Medium |

---

## 11. Open questions

1. What was Lemon's わがまま (s034:p0388)? Does `00018` (hand-holding) depict it?
2. Did Asagumo track Lemon as well (s036:p0052–0059)? What did she bin at 本長篠 (s033:p0055)? The text implies the device but does not name it.
3. What was the black rod with the red blinking lamp (s021:p0024)?
4. The long black hair in N's tie (s036:p0133): did Kaju plant it? What did Shikiya conclude (「野暮」)?
5. Who is ○○君 in Yanami's 『君におはよう』 (s036:p0211–0237)?
6. Shikiya's interest in Tsukinoki and Tamaki (s015:p0020–0025). This continues U01 Q9 (「昔ちょっとあってね」).
7. Tsukinoki's 「上手くいったみたいじゃない」 (s032:p0125): how did she know about the shrine night?
8. Did N's kiss disclosure (s030:p0624) have consequences between Lemon and Ayano?
9. What did the grandmother mean by 「君も急いだ方がいいかもね」 (s030:p0421) after N's correction?
10. Does Kaju still believe Asagumo is a rival (s022:p0015–0017)? Nothing in V02 corrects it.
11. U01 Q10 partly answered: Komari's class is 1-A per her gym uniform (BW-V02:s001:p0006). Her lunch location is still open.
12. U01 Q8 (does N's initiative persist?) is answered in part: it persists, still prompted (CL-U02-009).
13. U01 Q6 (does the stairs rumour persist?): no reference in V02. Opportunity was limited (summer break).
14. Asagumo said 「最後に一回だけ…約束を破りました」 (s033:p0058). Does N ever learn this?
15. Does Ayano tell Asagumo about the escort (「千早には絶対言うなよ」 s034:p0360)?

---

## 12. BW-V02 sub-unit record

- **Identity.** 『負けヒロインが多すぎる！２』 BOOK☆WALKER限定特典, 書き下ろしショートストーリー 「褐色娘、夜明けを走る」. Colophon image `i001`: 2021年11月18日発行; 著 雨森たきび; イラスト いみぎむる; 制作 ブックウォーカー; 協力 小学館ガガガ文庫編集部.
- **Spoiler note.** 「※このSSはネタバレを含みますので、本編を読んでからお楽しみください」 (s001:p0001).
- **Illustrations (viewed).**
  - Cover: Komari standing; white short-sleeved shirt, four stacked red and orange bows, skirt, navy socks, loafers; banner text. She is not in running gear, so there is no scene correspondence.
  - `i001`: colophon.
- **Narration.** First-person N.
- **Placement.** Within V02's late August, after the library episode. It explicitly refers back to it: 「図書館での蔵書整理中の世間話。焼塩と一緒に走る羽目になった……と小鞠に聞かされたのを覚えているだろうか」 (s001:p0008), cf. V02:s017:p0059–0076. 「残り僅かな夏休み」 (p0088).
- **Causal line.**
  1. N's careless 「出来ることがあったら何でもするから」 (p0009) leads to the 6 a.m. run.
  2. Komari plans to drop out and leave N with Lemon: 「温水が焼塩の相手、しろ」 (p0011).
  3. The plan fails because Lemon fetches Komari whenever she slips away (おんぶ、お姫様抱っこ、肩車 p0070).
  4. At a park rest point, Komari and N wait for Lemon, whom they locate by rising sparrows (p0084).
- **Observations.**
  - Lemon's 「軽く流す」 (p0045) turns into 「ガンガン行くからね！」 (p0055): enthusiasm overrides accommodation. This fits Komari's report 「強引にグイグイ来られると…断れない」 (V02:s017:p0069).
  - Komari's register:
    - 「ぬ、温水。ね、寝るな」 (p0004);
    - 「視線が、いやらしい」 (p0029);
    - 「し、死ね……！　十回くらい、死ね」 (p0040);
    - 「モ、モテてから言え」 (p0077);
    - 「温水、いけるか」 / 「わ、私もだ」 (p0090–0092), a rare collegial moment.
  - New facts: Komari has a younger brother and sister (「チビスケ」 p0033–0038); goldfish in a 火鉢 at her house (p0026); gym uniform 『１‐Ａ　小鞠』 (p0006).
  - Lemon calls Komari 小鞠ちゃん (p0026) and N ぬっくん (p0045). She trains with track at 7 (p0080).
  - N's narration: the gaze line (p0024–0025); 「ハーレム状態」 / 「モテ期」 (p0073–0076), deflated by Komari and accepted by N (p0078).
  - 「すべて世はこともなし」 (p0088) is a stock phrase that wishes for a quiet end of summer. INFERENCE: it is ironic against the main volume, if the run precedes the slip. The run is on 「初日」 (p0044), but its date relative to s027 is not fixed.
- **Relation to the main volume.** It enacts the Komari–Lemon running mentioned off-page in s017, and shows Komari and N as a reluctant pair. No plot consequence.
- **Coverage.** Read in full; both images viewed.

---

## 13. Honest scoring

### 13.1 Entering expectations (CA-PRED-U02-01…12)

| ID | result | evidence |
|---|---|---|
| 01 N↔Y address unchanged | **HIT** | s030:p0494, p0504; s036:p0282; 温水君 throughout (e.g. s027:p0009) |
| 02 Y still carries Sōsuke; no new interest | **HIT** | s019:p0146, p0258; s030:p0466–0482; 「当分彼氏とかいいかな」 s019:p0222 |
| 03 1st-person main chapters + ≥1 3rd-person non-N section | **HIT**, with a qualification: a main chapter itself contains a 3rd-person section (s034:p0094–0273), so "main chapters stay first-person N" holds only for 1敗目–3敗目 and the epilogue | s022; s033; s034 |
| 04 Appetite comic in ≥3 scenes | **HIT** | s011:p0060; s028:p0133–0140; s030:p0307–0323, p0426; s036:p0188 |
| 05 N spends own money on a girl | **MISS** | Shikiya's drink is bought with her coins (s013:p0210, p0215, 「丁度だったのでお釣りはないですよ」). The café bill is used as leverage, with no on-page payment (s019:p0270–0273). N buys his own 五平餅 (s028:p0134). Opportunities existed |
| 06 Consequential misunderstanding from the mild-speech split | **PARTIAL** | Consequential misunderstandings occur: Ayano's belief in N's club crush leads to the outing and the slip (s025:p0113–0149); the grandmother's conflation (s030:p0399–0421). But the source is N's *deliberate lie*, not the CL-019 split. Split-type misreadings occur without consequence: Lemon's 「ワザと変なこと言ったんでしょ？」 (s034:p0080); Kaju's 修羅場 (s022) after N's 「大人の話」 (s021:p0073) |
| 07 Komari 温水/お前, stutter, phone | **HIT** | s015:p0054; s017:p0079; s013:p0039 |
| 08 Tk–Tm couple used for comedy | **HIT** | 「永久就職」 s013:p0081–0083; 「この人も彼氏には弱い」 s030:p0138–0139 |
| 09 Unilateral act + consent lesson revisited | **PARTIAL** | Unilateral acts occur: the escort (s034:p0345–0365); stopping Yanami (s030:p0483–0496); 「任せてくれないか」 (s027:p0350). No objection follows, and the U01 lesson is not explicitly revisited. Yanami's 「なんで私が顚末を聞かされてなかったの？」 (s036:p0159) is about information, not consent |
| 10 Kaju home scene | **HIT** | s011; s013:p0001–0006; s019:p0050–0120; s021:p0050–0077; s036:p0018–0033; s038 |
| 11 非常階段 used/mentioned | **HIT** | s036:p0156 |
| 12 No new nickname or given-name address for N | **MISS on the stated test**: Asagumo says 和彦さん once (s021:p0064), explicitly to disambiguate from Kaju (p0077). The test named given names. No intimacy-bearing nickname arose, and the spirit of the prediction held | — |

Tally: 8 HIT, 2 PARTIAL, 2 MISS.

### 13.2 Active U01 predictions

| ID | result | evidence |
|---|---|---|
| CA-PRED-U01-01 club stays hub; Y, Yk, Km attend | **HIT** | s013 meeting; s015 library; s028–s032 club trip; Lemon absent from the meeting (s013:p0125) but uses the room (p0126; s019) |
| CA-PRED-U01-02 ～N敗目～ formula and Intermissions | **HIT** | 1敗目–4敗目; two Intermissions (s022, s033) |
| CA-PRED-U01-03 opens in summer break with a club outing/event | **HIT** (qualified) | 「８月後半」 (s010). The first chapter's opening scene is a home visit; the club meeting follows within 1敗目 (s013:p0024 on); outings at s025–s027 and s028 |
| CA-PRED-U01-04 Y's feelings for H unresolved and referred to | **HIT** | s013:p0164–0182; s019:p0146–0162, p0258; s030:p0466–0482 |
| CA-PRED-U01-05 food and money remain the Y–N medium | **PARTIAL** | Food: yes (s011, s019 café, s028 五平餅, s036 おぐらサンド). Money: only the bill leverage (s019:p0270); no ledger, loan or repayment |
| CA-PRED-U01-08 Yk's grief resurfaces; Ay/As shown as a couple | **HIT** (strongly) | Central plot. Ay/As as a couple at s025:p0186–s027:p0195, s036 |
| CA-PRED-U01-09 Km–N rating feud or N's web novel recurs | **PARTIAL** | N's novel at ep.5, 4 bookmarks (s013:p0119–0120); Komari's advice (s017:p0008). No rating feud |
| CA-PRED-U01-10 no romantic pairing for N | **HIT** | Close at s036:p0282 |
| CA-PRED-U01-11 Amanatsu's Obon reunion or Konuki's surveillance | **HIT** (minor) | Amanatsu's 婚活 failed (s036:p0196). Konuki does not appear |
| CA-PRED-U01-12 ledger-like numeric running gag | **PARTIAL** (weak) | Isolated number gags (s011:p0045; s028:p0127; s036:p0176–0191; N's sushi count s030:p0338). No running ledger |

Tally: 6 HIT, 4 PARTIAL, 0 MISS.

**Withdrawn U01 items, recorded as observations only.**
- *PRED-06 (student-council pressure).* A council requirement for summer activity reports drives the 部誌 (s013:p0089–0095). Shikiya appears as an individual (s013; s036). There is no council confrontation.
- *PRED-07 (Kaju meets the girls).* Kaju meets Yanami at home (s011–s013) and Asagumo (s021:p0050–0077). She mentions Lemon and Komari only by description (s019:p0092).

Neither is scored as a hit, because both were withdrawn before testing.
