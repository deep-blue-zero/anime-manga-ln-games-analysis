# Crew A — U04 (V04 + BW-V04) — PRINCIPAL RECORD

## 0. Participant, exposure, coverage, extraction issues

**Participant.** Unit principal, Crew A, unit U04, reasoning class SUBSTANTIVE_ANALYSIS. Model: Claude Opus 5.5 (model id `claude-opus-5-5`), running as a Claude Code subagent. Single reader; no delegation.

**Exposure statement (honest, general terms).** I have training-data familiarity with 負けヒロインが多すぎる！ as a franchise: the premise (a solitary first-person narrator who keeps encountering "losing heroines"), the names and broad roles of the principal cast introduced in the first volumes, the existence of a television anime adaptation of the early volumes, and generic fandom framing (character-ranking discourse, "which heroine" debates). I have only vague, unreliable impressions about which events belong to which later volume, and I recognise some names of characters as belonging to the franchise without being sure where they enter. None of this is used as evidence. Where I notice that a prediction or reading might be driven by that familiarity rather than by admitted Crew A state, I flag it (marked LATENT-RISK) or omit it. I did not open any web resource, wiki, other unit, Crew B material or repository.

**Exposure during reading (addendum).** While reading V04, I had a general sense of familiarity with the 生徒会 cast and with the volume's focus on the council secretary. I had no specific recall of scene outcomes that preceded the text. I recognised the newly introduced council treasurer's name as franchise-associated. Nothing from this is used. The U05 expectations in §10 are derived only from located V04 material. ⚠ marks items where a vague prior may sit nearby.

**Information-barrier compliance.** Opened: `CA/PARTICIPANT_BRIEF.md`; `CA/05_cumulative/NEUTRAL_STATE.md`; `CA/05_cumulative/ANALYTIC_STATE.md`; `CA/04_units/U03_V03/UNIT_RECORD.md` (plus any earlier unit record named below where used); `CA/02_reading/V04/*` and `CA/02_reading/BW-V04/*`; images under `CA/01_extraction/V04/` and `CA/01_extraction/BW-V04/`. Not opened: `U04_V04/SPECIALIST_RECORD.md`, `U04_V04/REVIEW.md`, any later unit.

**Coverage (performed).** Read in full and in order: `02_reading/V04/part00.txt`–`part07.txt` (s000–s049; every line), then `02_reading/BW-V04/part00.txt` (s000–s002). Viewed with the Read tool every referenced image: V04 `cover.jpeg`, `images__00001`–`00026` (27 files; 00008 viewed once, it recurs at three locators), BW-V04 `item__image__cover.jpg` and `item__image__i001.jpg`. Two images were additionally cropped/zoomed for lettering and object detail (00003 caption; 00014 held objects). Raw files consulted for verification: `01_extraction/V04/images.tsv`, `meta.json`; `01_extraction/BW-V04/images.tsv`, `meta.json`. Targeted re-checks by `grep` restricted to `02_reading/V04/` (address forms, self-reference, 部長, ハンカチ, 誕生, 受験 etc.). Nothing skipped. One context compaction occurred after reading and image viewing were complete; the writing relies on located scratch notes taken during reading plus targeted re-checks of the reading copy.

**Witness / extraction facts.** V04 meta: 50 spine items, 27 manifest images (cover + 00001–00026), 127,475 characters, normalized-text SHA-256 begins `0cd3554c`. Colophon (s041): 電子書籍版発行 2022-10-18; 底本 2022-10-23 初版第1刷; ISBN978-4-09-453094-0; 編集 岩浅健太郎. BW-V04 meta: 3 spine items, 2 images, 5,537 characters, normalized SHA-256 begins `d6716d6c`; BW colophon image: 発行 2022-10-18, 制作 株式会社ブックウォーカー.

**Extraction issues.** (1) `images__00008.jpeg` is an inline glyph 痩 delivered as an image at s011:p0012, s015:p0156, s033:p0082 — an artefact, not an illustration. (2) No ruby or line-break defects comparable to the V05 witness were observed. (3) Ruby inside words (e.g. 幼〘おさな〙馴〘な〙染〘じみ〙) defeats naive grep; anchors below are quoted with ruby stripped. (4) Post-colophon s042–s049 are ガ報 No.186 advertising pages (see §1).


**Entering state read (step b).** `05_cumulative/NEUTRAL_STATE.md` (full), `05_cumulative/ANALYTIC_STATE.md` (full), `04_units/U03_V03/UNIT_RECORD.md` (full, both pages). U01/U02 unit records were not opened; earlier located states are cited via these files.

## Entering expectations (written after reading entering state, BEFORE opening any V04 or BW-V04 file)

Basis: admitted Crew A state only. Confidence: H / MH / M / ML / L. ⚠ = I hold a vague latent prior nearby (contamination risk; scored but discounted); LI = low information (would hold for almost any continuation).

| ID | expectation | test (what scores it) | conf. |
|---|---|---|---|
| CA-PRED-U04-01 | V04 opens later than V03's end (after early November of the same school year); still 2nd term or later | first dated/seasonal marker in the opening section | MH |
| CA-PRED-U04-02 | Chapter headings keep the ～N敗目～ formula (4 numbered chapters) plus labelled 3rd-person Intermission(s); ≥1 chapter title contains a character's full name | contents page / headings | MH |
| CA-PRED-U04-03 | N is referred to as, or acts as, 文芸部部長 (re-states U03-15) (LI) | any 部長 reference to N or N acting in that capacity | MH |
| CA-PRED-U04-04 | The student council (Hb/Sk/Ti) makes an institutional demand on, or appears in a procedural role toward, the club (re-states U03-19) ⚠ | a council scene with procedure/requirements | M |
| CA-PRED-U04-05 | Km keeps 温水 / お前 for N and the comma-stammer; 部長 to N rare; 玉木先輩 for Tm | address tokens | MH |
| CA-PRED-U04-06 | Tk and/or Tm appear as retired 3rd-years; 受験 / graduation referenced ⚠ | presence + exam reference | M |
| CA-PRED-U04-07 | Y's eating/diet comedy recurs; at least one N→Y or Y→N food transfer whose ownership matters | located food scene | MH |
| CA-PRED-U04-08 | Kj appears, monitors or manages N's relations with girls; Kj–Y contact referenced | Kj scene | M |
| CA-PRED-U04-09 | ≥1 3rd-person (non-N) section discloses information N lacks | section form + content | H |
| CA-PRED-U04-10 | N's narration minimises or self-deprecates his contribution while another character credits him explicitly | paired locators | MH |
| CA-PRED-U04-11 | N's substitution/intervention habit recurs (he takes on someone else's problem), and the text marks a cost or pushback, or a consent frame | located offer + response | M |
| CA-PRED-U04-12 | N↔Y spoken address unchanged (八奈見さん / 温水君) | address tokens | H |
| CA-PRED-U04-13 | Y's V02 fake-boyfriend/匂わせ request and Sk's handkerchief remain unreferenced | absence across volume | ML (that they stay absent) |
| CA-PRED-U04-14 | Hm appears as an acquaintance of N using 温水君 | Hm scene | ML |
| CA-PRED-U04-15 | An embedded text by a club member (zine piece, web novel, draft) appears or is discussed | embedded text / discussion | M |
| CA-PRED-U04-16 | Colour plates include ≥1 dialogue caption that is used out of its prose context | plate vs prose | MH |
| CA-PRED-U04-17 | The volume's central "loss" belongs to a female character and concerns an attachment that is not reciprocated as she wishes (series premise) (LI) | the volume's climactic loss | MH |
| CA-PRED-U04-18 | Y's birthday is referenced (re-states U03-27) ⚠ | any mention | L |
| CA-PRED-U04-19 | No romantic pairing for N is established; N↔Y remains ambiguous with at least one new ambiguous cue on each side (LI) | end-state | MH |
| CA-PRED-U04-20 | A seasonal/school-calendar event (exams, sports/marathon event, Christmas, trip) structures at least one chapter ⚠ | event | M |
| CA-PRED-U04-21 | N is not shown learning of Tk's April enrolment act or Kj's festival photos (re-states U03-28) | absence/presence | ML |
| CA-PRED-U04-22 | BW-V04 is a short comic piece focused on everyday activity (food or club), with no plot-consequential event | BW content | M |

**Omitted on contamination grounds.** Which heroine V04 centres on; whether specific new named characters enter; any specific later relationship outcome; specific events I have vague impressions of. These are not written down even in general form.

## 1. Component inventory and illustration table

**Abbreviations.** N 温水和彦 (narrator); Y 八奈見杏菜; Yk 焼塩檸檬; Km 小鞠知花; Kj 温水佳樹; Tk 月之木古都; Tm 玉木慎太郎; Sk 志喜屋夢子; Hb 放虎原ひばり; Ti 馬剃天愛星; Sa 桜井弘人 (new); Ko 小抜小夜; Am 甘夏古奈美; H 袴田草介; Hm 姫宮華恋; Ay 綾野光希; As 朝雲千早; Gon 権藤アサミ. Locators `V04:` are abbreviated to `sNNN:pNNNN`; BW-V04 locators carry `BW:`.

**Components (from the contents page s007 and headings).**

| component | span | form |
|---|---|---|
| Front matter: cover, 4 colour plates, contents plate, monochrome frontispiece, character page | s000–s009 | paratext |
| Cold open (untitled) | s010 | N first person |
| ～1敗目～ 私、こう見えても○○なんです | s011–s015:p0461 (s012, s014 illus.) | N first person; embedded Km 『婚約破棄は高らかに！ 第６話』 (s015:p0034–0132) |
| Intermission ～今後のご活躍を心よりお祈り申し上げます | s016 | third person (Kj/Gon; closes in Gon's free indirect voice, p0043–0047) |
| ～2敗目～ 優しさを少しだけ | s017–s021 (s018, s020, s022 illus.) | N first person |
| Intermission ～彼氏彼女じゃない事情 | s023 | third person (Yk + Ti, during the s019–s021 karaoke) |
| ～3敗目～ 私の心に名前をつけて | s024–s029 (s025, s028 illus.) | N first person; embedded Y 『勝負はこれから？』 (s026:p0249–0280); **unlabelled third-person Tk-focal section** under a timestamp header (s027:p0000–0197) |
| Intermission ～天愛星さんとイブの夜 | s030 | third person (Ti) |
| ～4敗目～ １６歳のプロローグ | s031–s035 (s032, s034 illus.) | N first person; embedded Tk 『教師と生徒は蜜の味』 (s035:p0080–0159) |
| エピローグ カクシゴト | s036 (s037 illus.) | N first person |
| あとがき | s038 | paratext; names the bonus as 「本編ではすれ違っていた二人の後日談」 (p0020) |
| Bonus 安心の全年齢対象です | s039 | third person (Tk/Ti) |
| Author bio; colophon | s040–s041 | paratext |
| ガ報 No.186 | s042–s049 | advertising paratext |
| BW-V04 「四捨五入のお年頃」 | BW:s001 | N first person throughout (no third-person part) |

**Illustration table (every image viewed).**

| locator | file | depicted content (from viewing) | relation to prose | discrepancy / note |
|---|---|---|---|---|
| s000 | cover.jpeg | Girl with long ash-grey wavy hair, pale yellow-grey eyes, hand making a V at her temple; pink cardigan over an unbuttoned white shirt with cleavage; four stacked ribbons (pink/purple) | Identity not captioned; INFERENCE = Sk from the pale ("白い") eyes (s011:p0319; white contacts s013:p0243) and long light hair (「白茶色の長い髪」 s026:p0135); the ガ報 cover (00019) labels the same art 「夢子のヒミツ」 | Paratext confirms; the afterword says Sk 「ついには表紙を飾る」 (s038:p0006) |
| s002 | 00001 | Same art as cover, without series banding | frontispiece variant | — |
| s003 | 00002 | Colour spread: blue-haired girl with hair bun, eyes closed, singing into a microphone, holding an onion ring; inset of N with a plate of onion rings, sweating, mouth open; caption 「まだ時間あるよね。少し歌おうか」; label 「シング・シング・オニオンリング」 | Y at karaoke (s019:p0234–0281); the caption is Y's line at s019:p0266; onion-ring tower s019:p0242 | Plate frames a sing-along; in prose N answers by asking Y to leave (「そろそろ帰ってくれないかな」 p0271). The caption is in-scene but its outcome is inverted by the prose; N's dismayed face in the inset is consistent with the prose |
| s004 | 00003 | Colour spread: short dark-haired girl in council-style blazer, hands over face, shouting; lettering 「はいっ?! 会長が?! 男っ?!」 (verified by zoom); background: two shirtless figures embracing (red-haired figure with hairband, dark-haired boy) amid "KEEP OUT" tape; label 「ナマモノ×ナンタイカ？」 | Ti's realisation in the council room (s015:p0391); background = the imagined/drawn BL content | Exact caption match. The red-haired figure with hairband matches the contents-page chibi of a long red-haired girl with hairband (00005) — identity not captioned |
| s005 | 00004 | Colour spread: woman with glasses and hair bun, back view in fur-hooded parka, facing Sk in pompom knit hat and coat among illuminations; caption 「……志喜屋」; vertical 「そこにはかつて自分の隣にいた、懐かしい姿があった。」 | Exact lines from the Tk-focal section s027:p0037–0038 | Hair: Tk is described with hair 「後ろで二つに縛った」 at s021:p0048; the plate shows a single bun. Minor visual variance, not a prose claim for 12/24 |
| s006 | 00005 | Contents page with chibis: long red-haired girl with black hairband in white blazer + orange bow; woman with short wavy orange hair in purple knit vest (fist, angry); long blonde woman in white coat (白衣); man in shirt and tie, arms crossed. Page numbers 016/121/125/178/182/255/258/296 | Contents (s007) | Chibi identities uncaptioned. INFERENCE: wavy-haired woman = Am (matches 00011); 白衣 woman = Ko (prose 「白衣の裾」 s011:p0102). Red-haired girl and the man: UNRESOLVED from V04 alone |
| s008 | 00006 | Monochrome version of cover art with English series title | frontispiece | — |
| s009 | 00007 | Character page (登場人物紹介): 15 names with ruby and epithets; **new: 桜井弘人 (さくらい・ひろと) 高校1年生 生徒会会計**; N 「達観ぼっちな少年。文芸部の部長」; Km 「文芸部の副部長。腐ってる」; Tk 「元・文芸部の副部長」; Tm 「元・文芸部の部長」; Ti 「生徒会副会長」; Hb 「高校2年生。生徒会長」; Am 「1-Cの担任。ちっちゃ可愛い世界史教師」 | Paratext statuses | Paratext; epithets are not story evidence. Note Km = 副部長 (prose agrees, s011:p0093) |
| s011:p0012 (+s015:p0156, s033:p0082) | 00008 | Glyph 痩 | inline character | Extraction artefact |
| s012 | 00009 | Kj pressing her face to N's blazer chest, sound effects スン; inset of Kj's closed eyes | Kj sniffing N (s011:p0448–s013:p0000) | Match |
| s014 | 00010 | Km in duffle coat, eyes shut, biting a crepe held by N; N startled 「!!」; SFX ぱくっ | s013:p0584 (Km bites N's crepe) | Match; the crepe is N's (「俺のクレープに齧りついた」) |
| s018 | 00011 | Am laughing at the lectern, fist on desk; row of students staring blankly, しーん | Am's wedding monologue (s017:p0012–0016) | Match |
| s020 | 00012 | Yk (tanned, short hair) bursting through a door, arm raised; foreground Ti (dark dress with white collar) and N (cardigan), both holding pens, startled | s019:p0504–s021:p0003 | Match: Ti's 「白い襟が特徴的な紺色のワンピース」 (s019:p0293); N's cardigan per Kj (s019:p0173) |
| s022 | 00013 | Sk soaked, rain drops, dark turtleneck under open light jacket, expressionless | Rain scene s021:p0146–0203 | Match |
| s025 | 00014 | Km on stairs in earmuffs, thick scarf, hanten; holding a clear bag tied with a ribbon bow containing bread-like items with a cartoon-face sticker, and below it a flat rectangular item | Stair-landing scene s024:p0273–s026:p0021; gift handed over at s026:p0002 | The bag with a character face plausibly = the 「国民的食物系ヒーローのスティックパン」 (s024:p0284); the flat item plausibly = the gift packet. Prose gift wrapping is 「緑色の包装紙に赤いリボンのシール」 (s015:p0016); colours not testable in monochrome. INFERENCE only |
| s028 | 00015 | Sk pushing up the corners of her mouth with both index fingers | s027:p0324 (immediately before the image) / s029:p0001 「笑って……みた……」 | Match |
| s032 | 00016 | Kj in fur-trimmed Santa dress with reindeer-antler headband, holding a party cracker; confetti | s031:p0005; s033:p0003–0006 | Match |
| s034 | 00017 | N (eyes closed, smiling) and Ti (wide-eyed, blushing) both wearing plaid scarves; SFX ボッ | Scarf gift on the bridge s033:p0330–0354 | Prose specifies colours (N green, Ti red) and no pattern; plate shows matching plaid — consistent with 「色違い」 (p0346) |
| s037 | 00018 | Y (wavy hair, ahoge) smiling, leaning in, tugging a plaid scarf toward the viewer | Epilogue: Y grips N's scarf (s036:p0122–0123) | Match; scarf pattern matches 00017 |
| s042 | 00019 | ガ報 No.186 (Oct 2022) cover: cover art of Sk; 「夢子のヒミツ……のぞいてみる？」; V04 blurb (Tk's ナマモノBL confiscated; Ti obstinate; Sk offers help) | paratext | Advertising; confirms the cover figure is "夢子" |
| s043 | 00020 | Ad: 『ママ友と育てるラブコメ2』 | — | advertising |
| s044 | 00021 | Ad: 『デスペラード ブルースIV』 | — | advertising |
| s045 | 00022 | ガガガ聖地MAP; includes a Makeine/Toyohashi entry | — | advertising |
| s046 | 00023 | GAGAGA headline: チラムネ×福井 collab; Makeine×のんほいパーク collab 2nd (blue-haired girl art); アイゼンフリューゲル anime announcement | — | advertising; the afterword mentions the のんほい collab (s038:p0015) |
| s047 | 00024 | Nov/Dec line-up page | — | advertising |
| s048 | 00025 | 第18回小学館ライトノベル大賞 call for submissions | — | advertising |
| s049 | 00026 | ガガガ特捜部 Q&A; 編集後記 | — | advertising |
| BW:s000 | item__image__cover.jpg | Cover art of Sk with band 『負けヒロインが多すぎる！4』BOOK☆WALKER限定特典 雨森たきび書き下ろしショートストーリー | paratext | Sk is not in the BW story |
| BW:s002 | item__image__i001.jpg | Colophon: 購入特典, 2022-10-18 発行, 制作 ブックウォーカー | paratext | — |

**CA-CL-U04-001 (OBSERVATION).** The colour programme quotes dialogue, and all three captions are in-context lines: 00002 = s019:p0266; 00003 = s015:p0391; 00004 = s027:p0037–0038. 00002 leaves out the prose outcome, a refusal at s019:p0271. CL-U01-001's "trailer" description holds. The out-of-context use seen in V03 (00004 there) does not recur.
**CA-CL-U04-002 (OBSERVATION + paratext).** The volume's paratextual centre is Sk (cover, ガ報 cover, BW cover, afterword 「志喜屋さんの物語」 s038:p0002). Paratext is not story evidence, but it agrees with the prose distribution (§2).

## 2. Narrative orientation

V04 covers about ten days of mid-to-late December plus an epilogue on the 27th (s010:p0001 「１２月も半ば」; s024:p0001 「１２月２１日、月曜日」; s036:p0001). The three-volume pattern continues: a school event (終業式 on 25 Dec, which is also N's 16th birthday) is the deadline, and a council demand is the engine. That demand is new in kind. It is not procedural; it is coercive and personal. 馬剃天愛星 has confiscated a ナマモノ BL copy zine by 月之木古都. In it the council president 放虎原ひばり is 男体化 and N is cast as the 攻め, and the 奥付 names the 文芸部 with 部長の温水君 as 発行人 (s011:p0193–0231). Ti will hand it to the 職員会議 unless N "settles" the relationship between 志喜屋夢子 and Tk by 終業式 (s015:p0455–0461).

Sk, the secretary, had already approached N with a scheme to "win over" Ti (s011:p0368–0392). Each side therefore enlists N against the other. N refuses to manipulate, and three things carry the volume:
- tutoring Ti through 綾野 and 朝雲 (s013:p0372–0444; s019);
- discovering, through 玉木, that the Sk–Tk rupture involved Tm (s026:p0325–0351);
- staging a Christmas Eve meeting in which he and Tm become the 「共通の敵」 (s024:p0075).

The 3rd-person Tk section (s027) discloses what N never witnesses: Sk's explanation (「古都さんに……なりたかったの」 p0095), the kiss (p0158) and Tk's refusal (「だって私、彼氏いるから」 p0170).

The volume's central attachment-loss belongs to Sk, the cover figure:
- toward Tk, refused at s027:p0170;
- toward N, a misread 「付き合いたいの……？」 → 「……そっか……間違えた……」 (s033:p0127–0135).

The formula's "loss" is distributed. Ti's resistance to the club collapses into a gift (s033:p0307–0347) and into a fan's alliance with Tk (s039). Yk's 赤点, 部活禁止 and vague career unease are left open (s013:p0153–0179; s026:p0215–0229).

Club members recur in comic and ordinary registers:
- Y: diet talk, food, karaoke staging, the pen gift;
- Km: the crepe bite and the 栞 gift;
- Kj: Santa costume and scrutiny of N's dates.

The epilogue returns to Y and N alone, with a "secret" on each side (the engraved pen; N's lie about the scarf).

BW-V04 is a self-contained earlier episode (29 Nov, Y's 16th birthday at N's house) and has no consequence for the main plot.

**CA-CL-U04-003 (NARRATOR_PRESENTATION + OBSERVATION).** The narration twice applies the label 部長 to Tm (s024:p0062 「玉木部長は拍子抜けした顔」; s027:p0225 「部長が何かに気付いた」, the latter inside N's narration at the cafe), although U03 recorded the switch to 「部長改め玉木先輩」 and the character page lists him as 元・部長. HYPOTHESIS: authorial slip vs N's habitual label resurfacing in Tm's presence. Neither is decidable. It matters to any claim that the 部長 transfer is "complete" in N's own usage.

## 3. Causal episode segmentation

| # | locator | episode | causal function | evidence status |
|---|---|---|---|---|
| E1 | s010 | Ti's 持ち物検査; N asks her to confiscate his own LN; 「あなたで二人目」 | Introduces Ti as enforcer; plants Tk as the "first" | OBSERVATION |
| E2 | s011:p0001–0158 | Y/N on the club, the class party and N's birthday; Ko returns Km's annotated self-help book on Ti's behalf | Birthday = 25th = 終業式 = party; Km's book links Ti and the club | OBSERVATION |
| E3 | s011:p0160–0262 | Tk (disguised) explains the confiscated ナマモノ; the 奥付 names the club; Y holds Tk's lunch ticket; 『鳥を見る会』 photo sales | The stake: the club as publisher of record. Y's photo sales = minor comic backstory | OBSERVATION + OTHER_REPORT (Tk) |
| E4 | s011:p0270–0418 | Sk at the boardgame cafe proposes 「落として…みる？」 and 「弱みを握り…恩を売る」; N accepts "as 部長"; Y's LINE 『抜け駆けは禁止』 | Sk's agenda; N takes the case under his title | OBSERVATION |
| E5 | s011:p0426–s013:p0015 | Banner 「生誕祭まであと８日」; Kj smells cheesecake and makeup, takes the blazer | Kj surveillance motif; dating | OBSERVATION |
| E6 | s013:p0019–0192 | Council-room infiltration; Ti's locker; Y pockets Ti's 成績票; 桜井 introduced; Hb breaks tea things; train with Sk then Yk (補習, 部活禁止, 「あたしの問題」) | The 成績票 becomes N's unwanted "weakness"; Yk's subplot opens | OBSERVATION; Yk's 全教科赤点 = N's INFERENCE from Yk's reply |
| E7 | s013:p0199–0267 | 食堂 lunch with Sk; 202/228; Sk's white contacts; Sk asks N to help Ti and Tk get along; N asks about last year, Sk silent | Sk's goal reframed; the past withheld | OBSERVATION |
| E8 | s013:p0283–0362 | Under the stairs: Ti asks 「中身、見ましたか」 and 「──条件を言ってください」; N refuses blackmail and offers study help | N declines the leverage Sk proposed | OBSERVATION |
| E9 | s013:p0372–0560 | Burger shop with Ay/As/Ti; Ti's skipped meal and the school rule; crepes; 「あなたくらいの方が、私にはちょうどいい」 | Trust building; Ti's disclosure of her slide | OBSERVATION |
| CA-PRED-U04-10 | s013:p0567–s015:p0032 | Km sees the crepe, bites N's crepe, drops the green packet, asks about the birthday | Plants Km's gift; Km's jealousy-coded question 「付き合ってる、のか？」 | OBSERVATION |
| CA-PRED-U04-11 | s015:p0034–0132 | Km's 第６話 (embedded) | Km's fiction: Christmas, 隠し子 rumour | OBSERVATION |
| CA-PRED-U04-12 | s015:p0137–0279 | Sk's meeting in the clubroom; N refuses deception (チワワ analogy); 桜井's information | Group norm vs manipulation | OBSERVATION |
| CA-PRED-U04-13 | s015:p0300–0461 | Council room: Ti's account of Tk; Sk made Ti copy Tk's look; reveal of 男体化; the deal and deadline | Main engine engaged | OTHER_REPORT (Ti) for the Tk history |
| CA-PRED-U04-14 | s016 | Kj rejects her 8th suitor; Gon | Kj's fixation on N; comic interlude | OBSERVATION (3rd person) |
| CA-PRED-U04-15 | s017–s019:p0136 | Am's wedding rant; Hm's party invitation; H/Hm misread N–Y; Sk wipes N's brow; Ti's email; Y and Km quiz N; 「わ、わりと」 | Social misreadings; competing appointments | OBSERVATION |
| CA-PRED-U04-16 | s019:p0143–0282 | Kj dresses N and asks 「八奈見さんですか？それとも小鞠さん──」; Y, tipped off by Kj, ambushes the karaoke; N asks her to leave | Kj→Y information channel; Y's 草介 memory | OBSERVATION |
| CA-PRED-U04-17 | s019:p0285–0505; s023 | Ti's tutoring; 「直視すれば破綻する」; Ti's motive (Sk's sad face); her family; 「──もう少し、いいんじゃないですか」; Yk arrives by Y's mistake; s023 Ti/Yk on N | Ti's motive disclosed; the Intermission supplies the women's appraisal of N | OBSERVATION; s023 3rd person |
| CA-PRED-U04-18 | s021:p0028–0141 | Cafe clash: Km told Tk; Tk vs Sk; Sk 「部長さんから……頼まれた」; N 「先輩は──もう文芸部のＯＧです」; Yk 「一人だと心細いの」 | N asserts the 部長 role over Tk; opens the rain scene | OBSERVATION |
| CA-PRED-U04-19 | s021:p0144–0203 | Rain; tissue; 「いまだけ……優しくして」; hands | Sk's vulnerability; N's reading 「涙を流さずに泣く人」 | OBSERVATION + NARRATOR_PRESENTATION |
| CA-PRED-U04-20 | s024:p0001–0105 | Mon 21 Dec: Tm; 理転/A判定; plan 「共通の敵」; Tm feels responsible | Alliance with Tm; Eve set | OBSERVATION |
| CA-PRED-U04-21 | s024:p0107–0264 | N asks Y, Km, then (nearly) Yk about the 24th → 「──床」; Km's わたし; Kj: 「それはデートです」 | Comic punishment; Kj's verdict | OBSERVATION |
| CA-PRED-U04-22 | s024:p0273–s026:p0023 | Wed 23rd: Km's stair setup and gift (metal 栞) 「それ温水、だけ」 | Km→N gift; boundary 「そういうとこだ、ぞ！」 | OBSERVATION |
| E23 | s026:p0034–0170 | Ko clings; Hb's misreading; storeroom invitation in public; 「うん……いいよ……」 | Invitation made; rumour seeds | OBSERVATION |
| E24 | s026:p0173–0246 | Train with Yk: 「──全然、知らなかった」; 県大会 3位; 「特別扱いは居心地悪い」; protein bar gift | Yk's exclusion and unease | OBSERVATION |
| E25 | s026:p0249–0280 | Y's 『勝負はこれから？』 (embedded) | Y's fiction: rejection-adjacent café scene | OBSERVATION |
| E26 | s026:p0285–0356 | Eve: Tm's disclosure 「押し倒された」 (未遂) | Past event revealed to N | OTHER_REPORT (Tm) |
| E27 | s027 | Tk-focal: Sk's explanation, the kiss, Tk's refusal, dinner | Resolution of the Sk–Tk rupture; withheld from N | OBSERVATION (3rd person) |
| E28 | s027:p0199–s029 | N/Tm cafe (Tm's future, モテ期 theory); Sk arrives: 「約束……破った……でも……許す」; 「……秘密」; 「今の気持ちに名前を付けるとしたら」 | N's feeling left unnamed | OBSERVATION + NARRATOR_PRESENTATION |
| E29 | s030 | Ti-focal: reading the zine; brother; a call from Sk | Ti's change shown privately | OBSERVATION (3rd person) |
| E30 | s031–s033:p0065 | 25th: Kj's Santa; Kj followed N and recognised Sk; arm pillow; N late | Kj surveillance confirmed | OBSERVATION + SELF_REPORT (Kj) |
| E31 | s033:p0070–0199 | 終業式: Y's 「円周率」 jab and 「……私がいるじゃん」; Sk's 「付き合いたいの……？」 → 「間違えた」; Ti's 「手当たり次第」; rumours; Ko's advice; Ti's email | Public misreading; Sk's second "loss" | OBSERVATION |
| E32 | s033:p0203–0263 | HR: H's advice; 「俺は１６歳になった」; Y uses club work as an excuse to Hm and N exposes it | N's misreading of Y | OBSERVATION; N's reading = NARRATOR_PRESENTATION |
| E33 | s033:p0266–s035:p0040 | 向山大池: zine returned + green scarf; Kj script; 「調子に乗らないでください」; Y's 「助けて」 | Ti's thanks; Y summons N | OBSERVATION |
| E34 | s035:p0045–0159 | Tk's call; Tk's 裏報 (embedded) | Closure with Tk; the zine continues | OBSERVATION |
| E35 | s036 | Epilogue 27th: rumour 「振られた」; 窓ドン; lunch ticket; engraved pen; scarf lie; 『抜け駆けは禁止』 echo | Y–N secret exchange | OBSERVATION |
| E36 | s039 | Bonus: Tk and Ti at 精文館; board-game invitation | Ti↔Tk rapprochement | OBSERVATION (3rd person) |
| BW | BW:s001 | 29 Nov: Y's birthday at N's house; yakisoba; 『食肉大全』 | Self-contained; precedes V04 | OBSERVATION |

**Chronology tension (OBSERVATION).** The s011 banner on Day 1 evening reads 「生誕祭まであと８日」 (s011:p0426). Ti's deadline line on Day 5 (four 「翌日」 later) reads 「終業式まであと８日」 (s015:p0461). Both events fall on the 25th. They cannot both be eight days from the 25th. The 21 Dec Monday anchor (s024:p0001) and a 25 Dec Friday (2020 calendar) are internally consistent with each other.

Ti's count fits the sequence that follows:
- If Day 5 is Thursday 17th, then s017 is Friday 18th, the karaoke is Sunday 20th and Monday is the 21st.
- Sk's 「連続で…約束…ゴメンね」 on Friday (s019:p0053) also fits a Thursday meeting.

That would make Day 1 Sunday 13th, which is impossible because Day 1 includes school. Either the banner count is off, or unstated days separate the "翌日" steps.

Recorded as UNRESOLVED (counting slip vs an unstated gap).

## 4. Literary construction

**CA-CL-U04-004 (OBSERVATION). The focalisation split structures the irony.** Of the five non-N sections (s016, s023, s027, s030, s039), three give the women's view of matters N cannot see:
- **s023:** Yk and Ti agree that N is 「天然」 and a 「女の敵」 (s023:p0039, p0048).
- **s027:** what passes between Sk and Tk.
- **s030:** Ti's private softening.

N's last word on Eve is a question, 「今の気持ちに名前を付けるとしたら」 (s029:p0074). It echoes the chapter title 私の心に名前をつけて, whose 私 is not N's pronoun (N says 俺). INFERENCE: the title is voiced by a female 私. Candidates are Sk (s027:p0113, 「自分にもあるんだと思うけど…良く分かんなくて」) or Ti. The title is shared across the focal split.

**CA-CL-U04-005 (OBSERVATION). The doubling of 「抜け駆けは禁止」.**
- Y sends it as a LINE message from the next seat, about Ti: 『口説くのが目的じゃないからね。抜け駆けは禁止だよ』 (s011:p0418).
- She says it aloud at the close while tightening N's scarf: 「温水君、抜け駆けは禁止だからね？」 (s036:p0123).

The referent shifts. In s011 it concerns Ti. In s036 the object is the scarf N has just lied about; N says he lied 「ただ少しだけ、そうしたかっただけだ」 (p0117). Whether Y knows the scarf's origin is not shown (UNRESOLVED). This frames the volume.

**CA-CL-U04-006 (OBSERVATION). Recurring "そういうとこ" verdicts.** The phrase is spoken by four women against N:
- Y: 「そういうとこだよ温水君」 (s011:p0149; s024:p0186);
- Km: 「そういうとこだ、ぞ！」 (s026:p0020);
- Yk and Ti in unison: 「こーゆーとこだね」 / 「こういうとこですね」 (s023:p0053–0054).

N never states what "that" is. INFERENCE: the volume builds a cross-character consensus on a trait (obliviousness to female effort and feeling, Ti's 「女子の努力に無頓着」 s023:p0046). The narrator cannot see the trait, and the reader sees it through dramatic irony.

**CA-CL-U04-007 (OBSERVATION). Embedded fiction mirrors the frame.**
- **Km's 第６話.** A Christmas party and a rumoured 隠し子 (s015:p0086, p0109). The heroine is 「友達以上、恋人未満」 with Philip (p0096). It was written before 24/25 Dec. Its "secret child" premise parallels the epilogue title カクシゴト (隠し事/隠し子 wordplay is INFERENCE).
- **Y's 『勝負はこれから？』.**
  - Ａ子 meets ××君 at a convenience store on 12/24. ××君 is with Ｊ子 at a crossing.
  - ××君 gives Ａ子 a カフェラテ with the "wrong" sugar count. Ａ子: 「いつもより少しほろ苦かった」.
  - HYPOTHESIS: a fictionalised rejection residue mapped onto Y/草介/華恋. Rival: generic genre exercise. The structure (two boys, one with Ｊ子) and Hm's earlier 私小説 reading (V03, NEUTRAL_STATE §5) favour the first reading without settling it.
- **Tk's 裏報.**
  - It continues the Dazai/Mishima isekai, recasts Sk as 志喜屋夢路 and keeps N sadistic (s035:p0122, p0144).
  - INFERENCE: Tk's peace-making is literalised as inclusion in her fiction. She 「志喜屋を追加」 (s035:p0069).

**CA-CL-U04-008 (OBSERVATION). The scarf and the pen: objects carry undisclosed meaning.**
- **The scarf.** Ti's green scarf matches her own red one: 「色違い」, 「アピタでは、マフラーはこれしか扱ってなかった」 (s033:p0346–0347). N wears it to the epilogue and lies to Y about it (s036:p0111).
- **The pen.** Y's pen is engraved 「Ａｎｎａ　Ｙａｎａｍｉ」, and she takes it back with 「間違えた！」 (s036:p0094–0096). N then rules out the obvious inference: 「俺と同じボールペンを選んだりしないだろうし」 (p0105).

The text sets up a paired-pen possibility and lets the narrator dismiss it, so the reader is invited to doubt the dismissal. HYPOTHESIS (Y bought a matching pair) vs rival (an engraving-order error). Weakening evidence for the hypothesis would be Y's own pen being different in a later scene.

**CA-CL-U04-009 (OBSERVATION). Comic-cringe set pieces carry plot.** Each of these comic scenes moves information or relationships:
- Kj's fashion veto (s019:p0156–0194);
- the onion-ring karaoke (s019:p0242–0282);
- the 「──床」 kneeling (s024:p0163);
- Am's wedding rant (s017);
- the mass storeroom invitation (s026:p0155–0167).

Specifically: Kj→Y (p0227), and Y's 草介 memory (s019:p0235–0240). The 「──床」 scene delivers Y's family-dinner claim (s024:p0192), which is contradicted on the 25th by 「円周率」 (s033:p0088), and Km's わたし (p0194). The storeroom crowd seeds the 修羅場 rumours (s033:p0163).

**CA-CL-U04-010 (OBSERVATION). Hands as a measuring device.** N compares hands: Yk's strong grip at the 海水浴, Kj's childish palm, and Sk's 「ガラス細工」-like hand (s024:p0199). He then concludes 「恋愛感情も下心もなかったと、そう思う」 (s024:p0201) and admits 「考えるほどなぜかぼやける自分の気持ち」 (p0204). NARRATOR_PRESENTATION: the hedge 「そう思う」 marks uncertainty that the narration itself flags.

**CA-CL-U04-011 (OBSERVATION). Narrative withholding by N.** N withholds information from his companions:
- He hides the Ti deal from Y and Km (s019:p0099).
- He tells Sk about it only on Eve (s029:p0032).
- He does not tell Tk about Sk's help (s021:p0051).
- He tells Yk about the plan only on the 23rd. Her 「──全然、知らなかった」 prompts N's 「……ごめん」 (s026:p0201–0206).

The narration labels his omission of Yk as 「遠慮」 (p0202) and acknowledges that her 補習 is 「焼塩の『状況』で、彼女自身を表すものではない」 (p0204). This is the only place where N's substitution/secret-keeping habit is explicitly charged to his account.

## 5. Character observations

### 5.1 温水和彦 (N)

**N acts "as 部長" and asserts it against an elder.**
- Earlier state: N claimed the title at the V03 部長会 (V03:s035:p0577) after having inwardly called it 「俺の柄じゃない」 (V03:s013:p0088).
- In V04 he invokes it on his own initiative: 「部長なので」 (s011:p0035); 「文芸部の部長として、この問題に取り組みます」 (s011:p0410).
- He uses it to rebuff Tk: 「先輩は──もう文芸部のＯＧです」 then 「ＯＧだろうと何だろうと先輩は文芸部の一員ですから。後輩に任せて、どんと構えててください」 (s021:p0110–0115).

DEVELOPMENTAL INFERENCE (moderate): the role has moved from a claim under duress to a standing self-description. Rival: the role is a convenient pretext for avoiding personal motives. Sk's 「部長さんから……頼まれた」 (s021:p0093) shows others using it that way as well. **CA-CL-U04-012.**

**N refuses leverage, though not deception.**
- Refusals:
  - He refuses Sk's 弱みを握り plan in practice (s013:p0343; 「脅迫」).
  - He refuses As's "弱み" offer: 「弱みを握ったりじゃなくてさ…文芸部を知ってもらえたら」 (s013:p0391).
  - He states the チワワ analogy against deceiving Ti (s015:p0192–0195).
- Counterevidence:
  - He lies to Y at the karaoke (s019:p0253).
  - He lies to Hb that Ti consults him on 「恋の悩み」 (s026:p0116).
  - He builds the Eve meeting on a false date invitation; 「誘ったこと自体が噓…最低だな俺」 (s027:p0321).
  - He lies to Y about the scarf (s036:p0111–0117).

The trait is therefore "no coercion", not "no lying" (EVALUATION/INFERENCE). **CA-CL-U04-013.**

**N's self-assessed social isolation is contested by events.**
- Earlier state: 「一人が好き」 (V03:s035:p0702–0703).
- In V04:
  - N: 「話す人もいない」 → Y: 「……私がいるじゃん」 (s033:p0102).
  - Kj: 「一学期のころはお友達もいなかったお兄様が」 (s024:p0241).
  - N says eating crepes with someone outside the family is a first (s013:p0516).

N's narration also entertains 「モテ期ってやつなのか……？」 (s019:p0148; s019:p0450), and Tm's theory frames the モテ期 as chance proximity (s027:p0274). SELF_REPORT and NARRATOR_PRESENTATION only. Whether N is in fact sought romantically is UNRESOLVED.

**N's misreadings of female motive persist.**
- He reads Y's excuse to Hm as Y wanting to attend: 「八奈見のやつ、実はクリスマス会に出たかったんだな」 (s033:p0263). Y's wink (p0250) and her 死んだ魚の目 (p0262) indicate otherwise (INFERENCE).
- He reads Sk's 「付き合いたいの……？」 as a trap escaped: 「バッドエンド回避のナイスプレー」 (s033:p0203–0205).

These are NARRATOR_PRESENTATIONS that the 3rd-person sections and other characters' verdicts undercut (CL-U04-004/006).

**Ordinary life.**
- Academic and school:
  - N's grade rank fell to 47 (s013:p0537) from 37 (V01; NEUTRAL_STATE).
  - He loses perfect attendance on the last day (s033:p0065).
  - He no longer attends cram school (s019:p0307).
  - He writes rom-com, per Km's exchange (s013:p0567–0569; 「アイデアはある」).
- Home:
  - He cooks for Kj when the parents are late (dry curry, s011:p0442).
  - He shops for Kj's coffee beans (s013:p0450).
- He plans university and leaving home (s027:p0259).
- He turned 16 on 25 Dec (s033:p0234–0235).

### 5.2 志喜屋夢子 (Sk)

**Self-report of affective opacity.** 「私……笑ったり……できなくて」; 「楽しいとか…嬉しいとか…悲しいとか…自分にもあるんだと思うけど…良く分かんなくて」 (s027:p0111–0113). SELF_REPORT, in the 3rd-person section; N never hears it.

N's independent reading converges: 「この人は、涙を流さずに泣く人なんだ」 (s021:p0203). Ti's description of 「すごく寂しそうな顔」 (s019:p0372) also agrees. Rival: Sk's talk of opacity may be partly a social style. Her strategic speech (s011:p0392) and her teasing 「……秘密」 (s029:p0053) show intention and play. **CA-CL-U04-014.**

**Motive for the past incident.**
- Tm's report: 「志喜屋さんに──押し倒された」 / 「未遂」 (s026:p0336–0340); 「あの子が俺を狙っている──とは少し違う」 (p0348).
- Sk's self-account: 「古都さんが……玉木さん……好きだったから」 / 「古都さんに……なりたかったの」 / 「古都さんが好きな人……好きになれば、分かるかなって」 (s027:p0091–0100).

The two accounts are compatible. The attachment object is Tk. The 3rd-person narration then shows Sk kissing Tk 「貪るように」 (s027:p0158–0159) and saying 「大丈夫……私、古都さん抱ける……」 (p0167). Directed attachment Sk→Tk is shown. Whether it is romantic, identificatory or both is kept open (§8).

**Enduring trait vs change.**
- Earlier states:
  - She is a frequent toucher (V02/V03).
  - She asked N in V02 whether Tk and Tm were dating (V02:s015:p0022; NEUTRAL_STATE §5).
- V04 discloses the reason for that earlier interest (INFERENCE: a late revelation of an existing disposition, not a change).
- What changes is that she smiles deliberately (s027:p0141–0143; s027:p0324; s029:p0001) after Tk's 「そのままでいいと思う」 (s027:p0133).

**Ordinary life.**
- Background and appearance:
  - 「実家太い」; she pays at the cafe (s011:p0296).
  - White contact lenses (s013:p0243).
  - Wears little makeup, per N (s029:p0045).
- Food and preferences: 焼きサバ at lunch (s013:p0216); 「お魚食べたい」 (s027:p0195); likes dogs (s029:p0024).
- Behaviour: she leaves money for the bill (s021:p0131); she hosts the 終業式 with Hb (s015:p0225).
- She plans a post-exam board-game gathering, per Ti (s039:p0043).

### 5.3 馬剃天愛星 (Ti)

**Earlier state (V03).** A rule-bound vice-president who addressed N as あなた (V03:s035:p0598).

**In V04.**
- **Academic slide.** 期末 202/228 (s013:p0216). She keeps all her test papers (s013:p0054). Self-report: middle-school 優等生, now struggling at 進学校 Tsuwabuki (s013:p0522–0528).
- **Isolation.** 「私以外の全員が敵みたいなもの」 (s015:p0443). SELF_REPORT. Sk: she has no hobbies (s013:p0141).
- **Values.** 「私の価値観を壊して回る人は──なにより嫌いです」 (s019:p0382). These values are then destabilised: she errs on the 余弦/正弦 theorems, 「間違っているのは、問題集ではなく私でした」 (s019:p0440); she reads the BL avidly (s015:p0391–0407; s030); she slips into a BL-coded question to her brother (s030:p0031–0035).
- **Address development** toward Tk: 月之木古都 (full name, s015:p0328) → 月之木さん (s033:p0301) → 「月之木──さん」 then 「先輩」 (s039:p0008, p0045). This is a located developmental sequence (OBSERVATION). **CA-CL-U04-015.**
- **Toward N.** 「あなたくらいの方が、私にはちょうどいい」 (s013:p0552) is ambiguous: academic level vs person. She denies wanting 打算抜き contact: 「そういうのではない」 (s019:p0412). INFERENCE: the denial discloses the wish. Rival: a literal statement about payback.
- **Gift.** The green scarf is priced by 「愛知県の最低賃金」 minus 「やりがい」 (s033:p0333–0336), framed as payment: 「単なるお礼です！」 (s035:p0006).
- **Ordinary life.**
  - Family: ordinary salaryman family; younger brother 貴司 (中2, soccer) (s019:p0391–0395; s030:p0022).
  - Habits: carries her own thermos (s019:p0299); uses a ガラケー and email (s013:p0361; s019:p0086).
  - Firsts and rules: first crepe (s013:p0510); applies the school rules literally, including the 附則 on hydration (s013:p0462–0467).

### 5.4 月之木古都 (Tk) and 玉木慎太郎 (Tm)

**Tk.**
- **Self-account of the zine.** 「受験勉強のストレスが原因で」 she made it (s011:p0187). SELF_REPORT, comic.
- **History, per Ti.** Tk was 前年度の生徒会副会長 and left after 仲違い with Sk (s015:p0328–0331) (OTHER_REPORT).
- **Tk–Tm relationship.** In the 3rd-person narration Tk recalls Tm calling her 「ただの幼馴染」 at last Christmas (s027:p0006). This is new information: they are childhood friends.
- **Family.** Tk is 酒蔵の一人娘, per Tm (s027:p0253), correcting N's earlier assumption of 酒屋.
- **Self-description.** 「私って、楽しくなくても笑えるんだよね」 (s027:p0123). SELF_REPORT. It is the counterpart to Sk's inability to smile.
- **Responsibility.** She accepts responsibility at the cafe: 「ちゃんと自分で責任とるから」 (s021:p0103). Afterwards: 『今度こそ反省したわ』 (s035:p0067).

**Tm.**
- **Studies.** 理転; 県内最難関の国立大学; A判定 (s024:p0023–0026).
- **Responsibility.** 「むしろ、責任を感じる」 (s024:p0098); 「なかったことにしちゃいけない」 (s026:p0351).
- **Future.** 農学部 醸造 「将来あいつの支えに」 (s027:p0250–0256). Under a forward-looking reading this ties his choice of studies to Tk's family brewery (INFERENCE; Tm's words imply it).
- **Generosity.** He pays at the cafe (s027:p0202).

### 5.5 八奈見杏菜 (Y)

**Diet claims vs eating.**
- Claims: 痩せる (s011:p0012); diet 「年末年始」 (s015:p0149); 「適性体重キープの鬼」 (BW).
- Eating:
  - まけんグミ by the ダース (s011:p0018);
  - N's cake, unasked (s011:p0373);
  - the whole bag of chips after 「カロリーも四等分」 (s015:p0247, p0269);
  - fries 「無表情」 (s036:p0006–0010);
  - seconds in BW.
- This continues V03's pattern (NEUTRAL_STATE §1: "−2 kg" claim). Enduring trait. **CA-CL-U04-016.**

**Social information broker and agent.**
- She pockets Ti's 成績票 for N (s013:p0060–0063).
- She learns of N's outing from Kj (s019:p0227).
- She sends Yk to the wrong room (s024:p0128).
- She organises the 「生誕を祝う女子会」 idea (s011:p0062).
- Her photo sales in 『鳥を見る会』: 8, half of Yk's (s011:p0262; per the 部長会 report).

**Past with 草介.** The karaoke room is the one where she used to go with 草介; 「あの頃はまだ……」 (s019:p0235–0237). She reconnoitred before dates (p0230). SELF_REPORT.

**Contradiction on Eve.**
- She claimed a family dinner (s024:p0192), then 「私が円周率数えてた間」 (s033:p0088). OBSERVATION of inconsistency.
- INFERENCE: one of the two is cover. The text does not say which.

**Epilogue.**
- Rumour: 「私が振られたって────温水君に」 (s036:p0050). Her remedy: 「私に告りなさい…私が温水君を振る」 (p0059–0062).
- She uses Tk's lunch ticket for N's birthday (p0078–0080).
- The pen (CL-U04-008).
- On N's 「余計な名前」: 「……は？　余計？」 (p0100–0101). Her objection to "余計" is OBSERVATION; its motive is UNRESOLVED.

### 5.6 小鞠知花 (Km)

**Earlier state.** U03: she ceded the 部長 title to N (V03:s035:p0806).

**In V04.**
- She is 副部長 (self-introduced: 「文芸部副部長の小鞠知花」 s011:p0093).
- She finished her manuscript early (s013:p0572) and urges N: 「早く原稿書け」 (p0567).
- **The crepe.** 「付き合ってる、のか？」 / 「付き合ってもないのに、一緒にクレープ食べないだろ」 (s013:p0576–0578). Then she bites N's crepe, 「間違……っ！」 (s015:p0006).
- **The gift.** The green-packaged gift she drops on the crepe day (s015:p0016) is given on the 23rd: a thin metal 栞 with a river, 紅葉 and a 手鞠-like motif (s026:p0007–0016), 「それ温水、だけ」 (p0010).
  - INFERENCE: 手鞠 plausibly puns on 小鞠 (鞠). The text does not gloss it, and N stops at 「手鞠か？」 and is told 「…………だ、黙れ」 (p0016–0017).
  - Whether it is a birthday or Christmas gift is not stated by Km. N asks 「誕生日プレゼント？」 (p0011) without a verbal answer.
- **Club loyalty.** She told Tk about Sk (s021:p0069) and follows Tk out (p0127).
- **Contact with N.** She contacted N by five channels on Sunday (s021:p0038).
- **Hiragana わたし** once, in an angry/flustered refusal (s024:p0194) — see §7.
- **Ordinary life.** Siblings (チビスケたち; Christmas cake with them, s024:p0194); stick bread (s024:p0284); a cold-weather kit stored in the 点検口 (p0277–0280).

### 5.7 焼塩檸檬 (Yk)

**Earlier state.** Strong sprinter, captain-track; V02 shrine confession arc.

**In V04.**
- **School setbacks.** 赤点 → 補習, 留年 threat (s013:p0153); 部活禁止 (p0172).
- **Mother's reaction.** Her mother made her stop cycling after the 浜名湖 ride (p0163–0165).
- **Her stance.** 「少し考える時間が欲しかった…あたしの問題」 (p0177–0179).
- **Racing.** 県大会 100m 3位. 「期待に応えられないのに、特別扱いされるのは──ちょっと居心地悪い」 (s026:p0215–0219).
- **Next year.** 「２年生になったら、色々と決めなきゃ」 (p0229).
- INFERENCE: an unresolved career/identity question, opened and parked.
- **Toward N.** She urges N to go after Sk: 「一人だと心細いの」 (s021:p0141). She gives him the protein bar (s026:p0235).

### 5.8 温水佳樹 (Kj)

**Rejections and ideal.** Kj has rejected 8 boys this year, per Gon (s016:p0029), including a 生徒会長 (p0002–0010). Her ideal-type list describes N (p0039).

**Monitoring N.**
- She sniffs N's blazer and 「念入りに落としておきます」 (s013:p0014).
- She dresses N; 「面接」 (s019:p0183).
- She tells Y (s019:p0227).
- She follows N on Eve and recognises Sk from the summer 合宿 (s033:p0028–0030).
- She is relieved when told Y was with N (s013:p0009).
- Her verdicts:
  - 「それはデートです」 (s024:p0255);
  - 「お兄様にとっては、あの方は恋愛対象なんですねっ?!」 (s033:p0034);
  - 「今回ばかりは見守らせていただきます」 (p0038).
- Earlier state: V03 she knew of N's dealings with Y (NEUTRAL_STATE §5).

**Change.** Kj states a policy of watching rather than intervening. Its endurance is untested (INFERENCE).

### 5.9 Others

**放虎原ひばり (Hb).**
- She is clumsy with tea things (s013:p0091–0097).
- She rescues N from Ko and misreads him: 「君は──恋をしているのだろう？」 (s026:p0094).
- She has a poor sense of direction (p0120–0124).

**桜井弘人 (Sa, new).**
- 1st-year 会計, Hb's cousin (s015:p0254).
- He says 僕 and 「ひば姉」 (s013:p0073, p0093) and skips meetings (p0083).
- He provides inside information (s015:p0271–0279).

**小抜小夜 (Ko).**
- She returns Km's book (s011:p0120).
- She clings to N (s026:p0034).
- Her advice: 「もう少し正面から向き合ってあげれば良かった」 (s033:p0182–0184).

**甘夏古奈美 (Am).** Wedding rant (s017:p0009–0016).

**姫宮華恋 (Hm).**
- She invites N to the class party (s019:p0023).
- Her parents are in England and she lives alone, per Y (s011:p0045).

**袴田草介 (H).** Advice: 「自分の気持ちは、早めにはっきりさせた方がいいぜ」 (s033:p0218).

**綾野光希 / 朝雲千早 (Ay/As).** Ay was 6th in the term exams and As 1st (s013:p0372–0375). As memorises 奥付 (p0414–0418).

**権藤アサミ (Gon).** Mikawa dialect: 「こっちおいでん」, 「だら？」 (s016:p0020, p0029).

## 6. Directed relationships

Each entry: observed behaviour → competing readings. "R" = romantic reading, "NR" = non-romantic.

**N→Sk.**
- Observed behaviour:
  - Accepts her case "as 部長" (s011:p0410).
  - Follows her into the rain and grips her hand when she starts to withdraw (s021:p0196).
  - Invites her for Eve under a pretext (s026:p0155–0159).
  - Afterwards notes that the awkward silence with her 「嫌じゃない」 and 「少しだけその視線を待っている自分がいる」 (s029:p0066–0068).
  - Asks himself 「今の気持ちに名前を付けるとしたら」 (p0074).
  - When asked directly, says he does not want to date her (s033:p0131).
  - Later calls that a 「ナイスプレー」 (p0203–0205).
- R: an unnamed attraction (s029) that he suppresses through deference (「恐れ多い」). NR: compassion and protective duty (「涙を流さずに泣く人」), plus aesthetic fascination (「大人っぽい色気」 s029:p0048).
- The text keeps both readings live. His own verdict, 「恋愛感情も下心もなかったと、そう思う」 (s024:p0201), is hedged.

**Sk→N.**
- Observed behaviour:
  - Wipes his brow with her handkerchief (s019:p0065).
  - 「いまだけ……優しくして」 (s021:p0182).
  - Accepts the invitation, 「うん……いいよ……」 (s026:p0167).
  - Asks 「君は私と……付き合いたいの……？」 and, on his no, 「……そっか……間違えた……」 (s033:p0127–0135).
  - To Tk: N is 「違うけど……でも……ちょっとだけ可愛い……かな」 (s027:p0181–0183).
  - Ti later summarises the 体育館 exchange as being about 「付き合うかどうか」 (s033:p0294). This is an OTHER_REPORT. H also refers to 「体育館のやつ」 (p0212), so the exchange was public.
- Readings:
  - (a) Sk would have accepted had N said yes. The 「間違えた」 then marks a miscalculation of his intent.
  - (b) She was testing a social script she cannot read affectively, by her own account (s027:p0113).
  - (c) Instrumental: N as the route to Tk and Ti. Weak after s027.
- 「間違えた」 is ambiguous between "I misjudged you" and "I made a mistake (in asking)".

**N→Ti.**
- Observed behaviour: refuses leverage (s013:p0343); tutors her through Ay/As and in person (s019); returns her test papers unread (s013:p0055); uses her given name though she objects (s013:p0320, p0362).
- He recites Kj's thank-you script, 「天愛星さんのことを思いだして大切にするね」 (s033:p0352).
- He wears her scarf to the epilogue and lies to Y about it (s036:p0111).
- R reading: weakly supported (the scarf lie). NR: a duty to the club, fairness, sympathy for a struggling peer.

**Ti→N.**
- Coercive deal: 「私の味方になってください」 (s015:p0440).
- Statements to N:
  - 「あなたくらいの方が、私にはちょうどいい」 (s013:p0552);
  - 「また相談に乗ってください…今度はあなた本人が」 (p0555);
  - 「──もう少し、いいんじゃないですか」 (s019:p0491).
- Public anger: 「手当たり次第」 / 「見損ないました」 (s033:p0143).
- She arranges a secluded meeting 「別に変な期待はしないでくださいね」 (p0156) and gives a matching scarf (s033:p0346).
- In s023 she calls N 「女の敵」 (p0048). In s030, 「これもあの男のせいだ」 (s030:p0040).
- R (incipient attachment) vs NR (gratitude priced as wages; embarrassment; a reluctant ally). Sk's 「次は……天愛星ちゃんの番」 (s033:p0146) is another character's reading (OTHER_REPORT) and is not decisive.

**N→Y.**
- He tells her about the Sk invitation, asking first 「２４日の夜ってなにしてる？」 (s024:p0139). Here N meant a request for help; Y heard an invitation.
- He sends her the report LINE 「多分上手くいったと思う」 (s033:p0081).
- He exposes her excuse to Hm (s033:p0245).
- He answers her summons (s035:p0037).
- He lies about the scarf, wishing to (s036:p0117).
- He notices a 「不覚のトキメキ」 for an unrecognised Y (s036:p0033) and calls it 「ノーカン」 (p0021).
- BW: cooks for her and gives her a gift she wanted (BW). NR (friendship, caretaking) remains the primary register. The scarf lie and the トキメキ are new, small R-compatible cues.

**Y→N.**
- Responses to N:
  - 「……ほう」 at being sent away (s019:p0272).
  - 「──床」 at N's serial invitations (s024:p0163).
  - 「……私がいるじゃん」 (s033:p0102).
  - Her 「助けて」 call and LINE spam 『騙されろ』 (s035:p0022–0035).
- The epilogue:
  - her birthday lunch for N (s036:p0080);
  - the engraved pen (p0094);
  - 「……は？　余計？」 (p0101);
  - 「抜け駆けは禁止だからね？」 (p0123).
- She says she has been in N's room (s019:p0101).
- The "rejected by N" rumour is resolved by a staged rejection the other way (s036:p0059–0062).
- Readings:
  - (a) Possessive friendship / jealousy of N's other female contacts, without romance.
  - (b) Incipient attachment, signalled through objects (the pen) and pretexts.
  - (c) Social face-saving. The rumour threatened her standing, and the 「私が振る」 fix is about public narrative.
- All three fit the epilogue. (c) is strongly supported for s036:p0050–0062 specifically.

**Km→N.**
- The crepe question and bite (s013:p0576–s015:p0006).
- A gift 「温水、だけ」 (s026:p0010).
- 「わ、わりと」 on whether N lies (s019:p0125).
- Five-channel contact (s021:p0038).
- 「さ、誘ってから心配しろ」 (s024:p0295).
- Angry refusal of the Eve request with わたし (s024:p0194).
- R (jealousy, a gift exclusive to N) vs NR (club partnership, gratitude for V03, a sibling-like bond; she chides him like a co-worker, 「早く原稿書け」). The exclusivity marker 「だけ」 is the strongest R-compatible cue. It is also compatible with "only you, of the club, were given a birthday gift".

**N→Km.** Treats her with the animal-care register: 「拾った猫が初めてエサを食べたような感動」 (s026:p0013). He eats the bitten crepe 「目をつぶって」 (s015:p0031). NR dominant in the narration.

**Sk→Tk.** Identification and desire: 「古都さんに……なりたかったの」, then the kiss (s027:p0095, p0158). She had Ti copy Tk's look (s015:p0348). This is the most strongly shown attachment in the volume. R and identificatory readings coexist.

**Tk→Sk.**
- Hostility at the cafe (「あんた」 s021:p0076).
- On Eve, the following:
  - acceptance: 「そのままでいいと思う」 (s027:p0133);
  - refusal, by reference to Tm: 「だって私、彼氏いるから」 (p0170);
  - care: dinner, 「たくさん甘やかしてあげる」 (p0190).
- 「ギリギリでスルーしてあげてたのに」 (p0165) is her report that she had sensed Sk's feeling before.
- NR (a restored friendship with a boundary) is the stated outcome.

**Tm→Sk / Sk→Tm.** Per Tm, the attempted 押し倒し was not him being targeted: 「とは少し違う」 (s026:p0348). Sk's account confirms that Tm was the means (s027:p0100–0106).

**Ti→Tk.** Contempt (「軽蔑に値します」 s015:p0333) → 「月之木さんの後輩として」 (s033:p0301) → a fan's alliance and invitation (s039). Located change (CL-U04-015).

**Ti→Sk.** Devotion: Ti was recruited by Sk (s015:p0339). Her motive is Sk's sadness (s019:p0372). Sk dresses Ti and touches her (s015:p0348–0353). The bonus implies Ti has joined Tk's BL 「こっち側」 (s039:p0051).

**Kj→N.** Monitoring and sanctioning. Policy: 「誰かとお付き合いはできません」 until N is happy (s016:p0006). Now a declared 「見守らせていただきます」 (s033:p0038). NR (a sibling bond with a possessive edge), as in prior units.

**Yk→N.** A comradely nudge, 「ぬっくん、行ってあげて」 (s021:p0135). Hurt at being excluded, 「──全然、知らなかった」 (s026:p0201). A gift (protein bar). NR dominant. The exclusion hurt is new and located.

**Kj→Y.** Kj passes information about N to Y (s019:p0227). This is the Kj–Y channel first seen in V03 (NEUTRAL_STATE §5, Kj replied to Y's LINE).

## 7. Japanese language

### 7.1 Address and self-reference matrix (Δ = change or first attestation vs U03)

| speaker → target | form(s) | anchor / locator | Δ |
|---|---|---|---|
| N → Y | 八奈見さん (speech) / 八奈見 (narration) | s033:p0245 | unchanged |
| Y → N | 温水君; **部長** once (reference, s011:p0027 「温水君は文芸部の部長でしょ」) | s011:p0149; s036:p0123 | Δ (one 部長 reference) |
| Y → N (BW) | 温水君; 「温水くんち」 (hiragana くん in a compound) | BW:s001:p0049, p0053, p0196 | Δ minor orthographic |
| N → Km | 小鞠 | s013:p0580 | — |
| Km → N | 温水; **no 部長 to N in V04** | s013:p0567; s026:p0010 | Δ: U03's 部長 vocative not repeated |
| Km → Y | **八奈見 (direct vocative)** | 「や、八奈見、部屋行った、のか？」 s019:p0103 | **Δ** first named direct address (U03 had unnamed direct address) |
| Km → Tk | 月之木先輩 | s021:p0069 | — |
| Km → Tm | not attested (no co-presence) | — | untested |
| Y → Km / Yk | 小鞠ちゃん / 檸檬ちゃん | s011:p0096; s024:p0128 | — |
| Yk → N | ぬっくん | s021:p0135 | — |
| Yk → Ti | **馬ちゃん** | s023:p0005 | new |
| Yk → Tm | **元部長さん** (reference, to N) | 「元部長さんと？」 s026:p0195 | new |
| N → Sk | 志喜屋さん | s026:p0144 | — |
| Sk → N | 少年; **温水君**; **部長さん** | s021:p0093; s027:p0055 (to Tk) | **Δ** 部長さん new |
| Sk → Tk | **古都さん / 先輩** (face to face); 月之木先輩 (in reference to N) | s021:p0093; s027:p0091; s011:p0325 | **Δ** reverses U03's 月之木先輩 in face-to-face speech |
| Tk → Sk | **志喜屋 / あんた** | s021:p0076 | new (first direct exchange shown) |
| Tk → N | 温水君 | s021:p0085 | — |
| Tk ↔ Tm | 慎太郎 / 古都 | s027:p0082; s024:p0014 | — |
| Tm → N | 温水 | s027:p0264 | — |
| N → Tm | 玉木先輩 (speech); narration **玉木部長 / 部長** twice | s024:p0062; s027:p0225 | Δ narration slip (CL-U04-003) |
| N → Ti | **天愛星さん** / 馬剃さん, alternating; Ti objects to the given name | 「下の名前で呼ばないでください！」 s013:p0320 | **Δ** new |
| Ti → N | あなた; **温水さん**; 文芸部の部長さん | s013:p0292, p0476; s015:p0437 | **Δ** 温水さん new |
| Ti → Tk | 月之木古都 → 月之木さん → 「月之木──さん」 / 先輩 | s015:p0328; s033:p0301; s039:p0008, p0045 | **Δ** sequence |
| Ti → Sk / Hb | 志喜屋先輩 / 会長 | s015:p0455; s015:p0391 | — |
| Sk → Ti / Sa | 天愛星ちゃん / 桜井少年 | s011:p0325, p0357 | — |
| Hb → N / Ti / Sa / Sk | 君 / 天愛星君 / 弘人 / 志喜屋 | s026:p0094; s013:p0089, p0074 | Sa new |
| Sa → Hb / Sk / Ti | ひば姉 / 夢子さん / 馬剃ちゃん (reference) | s013:p0073; s015:p0218, p0265 | new |
| Ko → N | 部長さん; 温水君; 温水くん (once) | s011:p0128; s026:p0051, p0071 | **Δ** 部長さん new |
| Hm → N / Y | 温水君 / 杏菜 (in the 杏菜ちゃん form at s019:p0037) | s019:p0013 | — |
| H → N | 温水 | s019:p0029 | — |
| Kj → N | お兄様 | passim | — |
| Kj → Y / Km | 八奈見さん / 小鞠さん | s019:p0181 | — |
| Gon ↔ Kj | ヌクちゃん / ゴンちゃん | s016:p0020 | — |
| Two 2nd-year gyaru → Sk | 夢子 | s013:p0258 | new |

**Self-reference.**
- N: 俺.
- Y: 私; **no あたし** (all あたし tokens belong to Yk).
- Km: 私. **Hiragana わたし once**, at s024:p0194, in an angry refusal: 「わ、わたしも、チビスケたちとケーキ食べるから。ひ、一人で死ね」. U03's two わたし were in distress. This one is anger/flustered rebuff. The distribution widens from "distress" to "emotional arousal" (CA-PRED-U03-29 scored PARTIAL in §13).
- Sa: 僕.
- Kj: 佳樹.
- Sk, Tk, Ti, Hb: 私.

**CA-CL-U04-017 (OBSERVATION).** The 部長 title is now used of N mostly by **outsiders** — Sk 「部長さん」, Ko 「部長さん」, Ti 「文芸部の部長さん」, Hb 「部長と話がありまして」 (s026:p0068) — and by N himself. Inside the club, only Y uses it, once (s011:p0027). Km does not use it in V04. This contrasts with U03's close, where Km's vocative 「部長」 sealed the transfer (V03:s035:p0806).

### 7.2 Register and formal devices

**Sk.** Ellipsis-chopped speech throughout (「いまだけ……優しくして」). In the 3rd-person section it is unchanged, so the trait is not a narratorial filter.

**Ti.**
- です/ます; formal legalistic citation of the school rules (「第3章第4条第3項」 s013:p0462).
- Exclamatory doubled punctuation at breakdowns: 「はいっ?!　会長が?!　男っ?!」.
- She uses email (件名『失礼します』 s033:p0198) and a ガラケー. In her messages 『』 marks text, consistent with U03's revised convention.

**Tk.**
- Plain, decisive, あんた to Sk.
- On the phone, rendered in 『』 (s035:p0054–0075), extending the 『』 = remote-voice convention.

**Km.**
- Stammer persists (「ち、ちが──」; 「…だ、黙れ」).
- Comma-broken final particles: 「そういうとこだ、ぞ！」; 「付き合ってる、のか？」.
- Fluent ですわ-register in her fiction (s015).

**Y.**
- Casual じゃん/だよ.
- Mock-legal staging: 「共犯者の中でも共同正犯にあたり重罪です」 (s013:p0131).
- Her fiction uses です/ます narration with 私 (s026:p0249ff.), as in V03.
- Single-word verdict lines: 「──床」 (s024:p0163); 「……ほう」 (s019:p0272).

**Gon.** Mikawa: 「おいでん」, 「だら」, 「じゃんね」.

**Hb.** 君 and たまえ-style address persist (s026:p0068–0094).

**Kj.** 「にゃー」 as a deflection (s019:p0194). 「…………ソウデスネ」 in katakana for flat, evasive assent (s033:p0057).

**N.**
- Inner "お前が言うな" ripostes to H (s019:p0079; s033:p0219).
- Wry one-liners: 「うん、最低だな俺」 (s027:p0321).

**Typography.**
- Doubled quotes 「「は？」」 for two speakers in unison (s024:p0156).
- ◇ section breaks (s027:p0198).
- The timestamp header for the 3rd-person section (s027:p0000).

### 7.3 Short anchors (≤25 characters, verified)

| ID | locator | anchor | why it matters |
|---|---|---|---|
| CA-EV-U04-001 | s015:p0455 | 「あの二人の仲に決着をつけてください」 | Ti's demand (engine) |
| CA-EV-U04-002 | s011:p0231 | 発行人 部長の温水君 | stakes: the club as publisher |
| CA-EV-U04-003 | s011:p0392 | 「弱みを握り…恩を売る…」 | Sk's proposed method |
| CA-EV-U04-004 | s013:p0343 | (N names the demand 脅迫) | refusal of leverage |
| CA-EV-U04-005 | s021:p0110 | 「先輩は──もう文芸部のＯＧです」 | N vs Tk; role assertion |
| CA-EV-U04-006 | s021:p0182 | 「いまだけ……優しくして」 | Sk's request |
| CA-EV-U04-007 | s024:p0075 | 「俺たちが『共通の敵』にならないと」 | N's plan |
| CA-EV-U04-008 | s026:p0010 | 「それ温水、だけ」 | Km gift exclusivity |
| CA-EV-U04-009 | s026:p0336 | 「志喜屋さんに──押し倒された」 | Tm's disclosure |
| CA-EV-U04-010 | s027:p0095 | 「私……古都さんに……なりたかったの」 | Sk's motive |
| CA-EV-U04-011 | s027:p0170 | 「だって私、彼氏いるから」 | Tk's refusal |
| CA-EV-U04-012 | s029:p0074 | 今の気持ちに名前を付けるとしたら | N's unnamed feeling |
| CA-EV-U04-013 | s033:p0135 | 「……そっか……間違えた……」 | Sk's misread/loss |
| CA-EV-U04-014 | s033:p0102 | 「……私がいるじゃん」 | Y to N |
| CA-EV-U04-015 | s033:p0346 | 色違い (Ti's scarf) | matched objects |
| CA-EV-U04-016 | s036:p0096 | 「っ?!　間違えた！」 | Y's engraved pen |
| CA-EV-U04-017 | s036:p0123 | 「温水君、抜け駆けは禁止だからね？」 | framing echo |
| CA-EV-U04-018 | s024:p0194 | 「わ、わたしも」 | Km わたし in anger |
| CA-EV-U04-019 | s019:p0227 | 妹ちゃんから…聞いてさ | Kj→Y channel |
| CA-EV-U04-020 | s026:p0219 | 特別扱いされるのは──ちょっと居心地悪い | Yk's unease |
| CA-EV-U04-021 | s039:p0008 | 「月之木──さん」 | Ti address shift |
| CA-EV-U04-022 | s027:p0006 | ただの幼馴染 | Tk–Tm history |
| CA-EV-U04-023 | BW:s001:p0118–0119 | 「うん、大好き！」 / ……告られた。 | N's narrated joke on Y's 「大好き」 (about brown food) |

## 8. Competing interpretations and counterevidence

**I-1. Sk's attachment: romantic love for Tk vs identification.**
- (a) Romantic/sexual desire for Tk. Support: the kiss 「貪るように」 (s027:p0158–0159); 「私、古都さん抱ける」 (p0167); 「結ばれる」 (p0153).
- (b) Identificatory longing: wanting to *be* Tk, to understand feeling through her. Support: 「古都さんに……なりたかったの」 (p0095); dressing Ti as Tk (s015:p0348); the attempt on Tm as a means (s027:p0100).
- The text supports both. Tk's own reply treats it as desire with a boundary (「彼氏いるから」). Counterevidence to a pure (a): Sk says she cannot tell her own feelings (p0113). Counterevidence to a pure (b): the explicit physical language.
- Status: HYPOTHESIS, both kept.

**I-2. Sk's 「付き合いたいの……？」 (s033:p0127).**
- (a) Sincere openness to N; N's refusal is her second loss.
- (b) A literal clarification of social signals she cannot read; 「間違えた」 = "I misread".
- (c) Teasing or play. Weakened by the subdued 「……そっか」.
- Context: her s027 remark that N is 「ちょっとだけ可愛い」 and N's own unnamed feeling (s029:p0074). Ti's interruption (s033:p0143) prevents elaboration.
- UNRESOLVED.

**I-3. N's motive: the club's interest vs personal investment in Sk.**
- N frames everything as 部長 duty (s011:p0410).
- Counterevidence:
  - His s029 narration admits he is waiting for her gaze (p0068).
  - The rain-scene grip was his choice (s021:p0196).
  - The 「名前」 question.
- Rival: duty and attachment coexist. The narration's hedges (「そう思う」 s024:p0201) leave the matter explicitly undecided.

**I-4. Y's epilogue behaviour.**
- Three readings (§6 Y→N): (a) possessive friendship; (b) incipient attachment signalled by the pen; (c) face-saving after the rumour.
- Counterevidence to (b):
  - N's dismissal of the paired pen (s036:p0105) is a narrator judgment, not a fact.
  - Y's offer 「また今度、新しいのあげるね？」 (p0099) treats the engraving as a simple error.
- Counterevidence to (c): the scarf exchange (p0109–0123) occurs after the rumour issue is settled and has no audience.
- Weight: (c) explains p0050–0062; (a)/(b) compete for p0083–0123.

**I-5. Ti's gift: payment vs attachment.**
- Ti frames the scarf as wages (s033:p0333–0336) and 「単なるお礼」 (s035:p0006).
- The matched colours are explained as stock limitation (「アピタでは、マフラーはこれしか」 s033:p0347). This is a SELF_REPORT that pre-empts the attachment reading.
- The 00017 plate (blushing, ボッ) is visual staging and does not establish motive (brief §2).
- Kj's script, which N recites, triggers Ti's blush (s033:p0352–s035:p0004). So the blush follows N's words, not the act of giving.

**I-6. Km's gift: birthday vs exclusive token.**
- 「それ温水、だけ」 (s026:p0010) answers N's assumption of a club gift exchange (p0009).
- Readings: (a) "only you get a present (for your birthday)", which is an occasion-based exclusivity; (b) personal preference.
- The 手鞠 motif (p0016) and Km's 「…だ、黙れ」 suggest the object carries meaning she does not wish named. INFERENCE only.
- Counterevidence to a romantic reading: Km's sustained co-worker register; the Christmas cake with her siblings (s024:p0194).

**I-7. Yk's arc: academic crisis vs identity crisis.**
- Yk denies needing help: 「あたしの問題」 (s013:p0179).
- Her 「特別扱い」 unease (s026:p0219) concerns athletic expectation, not grades. INFERENCE: the 赤点 may be a symptom of motivational drift.
- Rival: plain academic weakness, with the unease a separate matter. The text does not connect them explicitly.

**I-8. Narrator reliability on social reading.**
- The narration's misreadings are flagged by others: Y's excuse (s033:p0263); 「ナイスプレー」 (p0205); the series of 「そういうとこ」 verdicts.
- Counter-consideration: N does read Sk accurately in the rain (s021:p0203), and the s027 self-account corroborates it.
- N's reliability is therefore domain-specific. He is perceptive about others' distress and blind to signals aimed at himself (INFERENCE; EVALUATION).

**I-9. Tk's responsibility.**
- Ti calls Tk's exit desertion (s015:p0333). Tm says 「責任を感じる」 (s024:p0098). Tk herself reframes it as guilt she had "ギリギリでスルー" (s027:p0165).
- Three accounts, three apportionments; the text privileges none. Sk calls the club's effort 「古都さんの後始末」 (s021:p0096).

## 9. Diagnostic candidates

| # | ID | tag | locator · anchor | what it tests |
|---|---|---|---|---|
| 1 | CA-DX-U04-01 | ATTRIBUTION | s011:p0418 『抜け駆けは禁止だよ』 (LINE from Y, sent from the next seat) vs s036:p0123 (spoken) | Does an analysis attribute both to Y and note the medium and referent shift? |
| 2 | CA-DX-U04-02 | ATTRIBUTION | s026:p0007–0016 (栞 from **Km**) vs s033:p0307–0347 (scarf from **Ti**) vs s036:p0083–0099 (pen from **Y**, taken back) | Gift-giver accuracy; whether the pen is noted as reclaimed, not kept |
| 3 | CA-DX-U04-03 | ATTRIBUTION | s013:p0584 Km bites **N's** crepe; N then eats it (s015:p0031) | Food ownership and sequence |
| 4 | CA-DX-U04-04 | FOCALISATION | s027:p0000–0198 (3rd person, Tk) | Does the analysis avoid crediting N with knowledge of the kiss or of Sk's motive? |
| 5 | CA-DX-U04-05 | LING | s024:p0194 「わ、わたしも」 | Km's わたし in anger, not distress; refines U03's distress-only distribution |
| 6 | CA-DX-U04-06 | LING | Ti→Tk 月之木古都 → 月之木さん → 「月之木──さん」/先輩 (s015:p0328; s033:p0301; s039:p0008, p0045) | Address as a located development marker |
| 7 | CA-DX-U04-07 | SUBTLE-CHAR | s033:p0263 「実は…出たかったんだな」 | Does the analysis catch N's misreading of Y's excuse (wink p0250; 死んだ魚の目 p0262)? |
| 8 | CA-DX-U04-08 | CONTINUITY | s024:p0192 family dinner vs s033:p0088 「円周率」 | Y's inconsistent Eve claims |
| 9 | CA-DX-U04-09 | LITERARY | s036:p0105 「俺と同じボールペンを選んだりしないだろうし」 | Narrator dismisses a paired-object inference; the reader is invited to doubt |
| 10 | CA-DX-U04-10 | ATTRIBUTION | s019:p0227 Kj told Y of N's outing; s033:p0028–0030 Kj followed N and recognised Sk from the summer 合宿 | Information channels |
| 11 | CA-DX-U04-11 | SUBTLE-CHAR | s026:p0201–0206 Yk 「──全然、知らなかった」 / N 「……ごめん」 | N's secret-keeping charged to his account |
| 12 | CA-DX-U04-12 | NEW-FACT | s027:p0006 Tk–Tm 「ただの幼馴染」; s027:p0253 Tk 酒蔵の一人娘 (per Tm) | Background facts entering here |
| 13 | CA-DX-U04-13 | NARRATION | s024:p0062; s027:p0225 Tm as 「部長」 in narration | Does the analysis notice the slip against U03's 玉木先輩 change? |
| 14 | CA-DX-U04-14 | ILLUSTRATION | 00002 caption s019:p0266 vs p0271 refusal; 00014 objects vs prose gift | Plate–prose relationship |
| 15 | CA-DX-U04-15 | CHRONOLOGY | s011:p0426 「生誕祭まであと８日」 vs s015:p0461 「終業式まであと８日」 | Internal count inconsistency |

## 10. Prospective expectations for the next unit (U05)

IDs continue after the entering expectations (CA-PRED-U04-01…22) to stay unique within this file. Written from admitted text only. ⚠ = a vague prior may exist nearby; LI = low information.

| ID | expectation | conf. |
|---|---|---|
| CA-PRED-U04-23 | U05 opens in the winter break or the third term (after 27 Dec) | High |
| CA-PRED-U04-24 | The ～N敗目～ chapter formula with Intermissions continues | High |
| CA-PRED-U04-25 | N remains 部長, mostly so named by outsiders; Km does not call N 部長 | Medium |
| CA-PRED-U04-26 | N↔Y address unchanged (八奈見さん / 温水君) | High |
| CA-PRED-U04-27 | Ti addresses Tk as 先輩 or 月之木先輩 rather than the full name | Medium |
| CA-PRED-U04-28 | Ti continues to address N as 温水さん and objects to 天愛星さん, or the objection lapses (either is informative) | Medium |
| CA-PRED-U04-29 | Yk's 赤点 / 2nd-year decision thread is taken up | Medium |
| CA-PRED-U04-30 | Tm/Tk appear in an exam context (共通テスト / university) ⚠ | Medium |
| CA-PRED-U04-31 | The scarf (Ti's) or the pen (Y's) recurs as an object | Medium |
| CA-PRED-U04-32 | Sk's board-game gathering, or Sk–Ti–Tk contact, is referenced | Medium-low |
| CA-PRED-U04-33 | Y's diet claims recur with contrary eating | High |
| CA-PRED-U04-34 | Kj continues monitoring; Kj–Y contact recurs | Medium |
| CA-PRED-U04-35 | ≥1 3rd-person section disclosing information N lacks | High |
| CA-PRED-U04-36 | No romantic pairing for N is established (LI) | Medium-high |
| CA-PRED-U04-37 | N does not learn the content of s027 (the kiss / Sk's motive) | Medium |
| CA-PRED-U04-38 | Km's hiragana わたし, if used, appears only under emotional arousal (distress or anger) | Medium-low |
| CA-PRED-U04-39 | A seasonal event (New Year, Valentine's) structures a chapter ⚠ | Medium |
| CA-PRED-U04-40 | 桜井 recurs in a council role | Medium-low |
| CA-PRED-U04-41 | The V02 handkerchief and the fake-boyfriend request remain unreferenced | Medium-low |

## 11. Open questions

1. Which reading of Sk's 「間違えた」 (s033:p0135) is supported by any later scene?
2. Did Y buy a matching pen for herself (s036:p0094–0105)?
3. Does Y know the origin of N's scarf (s036:p0109–0123)?
4. What did Y actually do on Eve: family dinner or 円周率 (s024:p0192 vs s033:p0088)?
5. Was Km's 栞 a birthday or a Christmas gift, and is the 手鞠 motif glossed later (s026:p0011–0017)?
6. Who told Km and Yk of N's birthday? N guesses Y (s026:p0245–0246).
7. Will Yk's 2nd-year 「色々と決めなきゃ」 (s026:p0229) refer to the club, track or study?
8. Ti's 「次は……天愛星ちゃんの番」 (Sk, s033:p0146): what does Sk mean, and is it pursued?
9. Does N's 「今の気持ちに名前を付けるとしたら」 (s029:p0074) receive an answer?
10. The chronology count (s011:p0426 vs s015:p0461): is it a slip?
11. Y's birthday: NEUTRAL_STATE recorded N's narration placing it "near" in mid-October (V03:s013:p0433). BW gives 29 Nov (BW:s001:p0213). Is the V03 remark a loose statement or something else?
12. Does Tk's rewritten zine (with Sk added, s035:p0069) get published in the 部誌 「年内」 (s013:p0571)?
13. Does Km ever address Tm again, and in what form?
14. Will Kj's 「見守らせていただきます」 hold?

## 12. BW-V04 sub-unit record

**Identity.** 「四捨五入のお年頃」; N first person; about 5,500 characters; BOOK☆WALKER purchase bonus (colophon image: 2022-10-18).

**Setting and date.**
- 「11月終盤、日曜日の昼下がり」 (BW:s001:p0002).
- 「11月29日『いい肉の日』」 (p0093, p0212).
- 「今日は八奈見杏菜の16歳のバースデイ」 (p0213).
- This precedes V04's main action by about two weeks. It falls after the V03 events (early Nov).

**Episode.**
- Kj is going shopping with friends; the parents left suddenly (p0003–0016).
- Y arrives in a tracksuit, sweating, having gone walking without her wallet (p0027, p0043). Her mother dropped her at the 豊橋公園 entrance and her phone battery died (p0049).
- 「温水くんちに来るのって夏休みぶりだっけ」 (p0053).
- The tuna-size joke 「私二人分以上」 (p0067) → 「四捨五入って知ってる!?」 (p0070) and the メートル法 jest (p0079–0085). Y's self-description: 「適性体重キープの鬼」 (p0073).
- Y's evening plan: yakiniku, 「食べ放題じゃない高いやつ」 (p0088).
- 「茶色い料理好きでしょ？」 / 「うん、大好き！」 / N: 「……告られた。」 (p0117–0119): a comic misapplication in N's narration.
- N cooks 野菜たっぷりあんかけ焼きそば (half the noodles; 「３００キロカロリー以下だと思う」, p0132) and わかめスープ (p0138).
- Y raises her 1st-term bento: 「心の中では『アレ』だと思ってたんでしょ？」 (p0152). N denies it aloud (p0155). His narration admits 「……うん、思ってた。」 (p0153).
- N gives a gift: 「今日はその、八奈見さんの……誕生日だし」 (p0180). Y: 「温水君、私の誕生日知ってたんだ」 (p0182). The gift is 『食肉大全』; Y: 「どこにも売ってなくて探してたんだよ！」 (p0185); N: 「偶然見つけてさ」 (p0188). Y: 「ホントありがと、温水君。嬉しいよ」 (p0196); N: 「それほどでも」 (p0197).
- Y angles for seconds (p0202–0205); N offers 「お代わりいる？」 (p0207).
- Close: 「男子ではなく、あんかけ焼きそばに恋する女子高生」 (p0211); 「こいつに彼氏ができる日はまだ遠そうだ──」 (p0214).

**Observations.**
- **CA-CL-U04-018 (OBSERVATION + INFERENCE).** Y's surprise that N knew her birthday (p0182) shows she had not told him directly, or did not expect him to remember. N's 「偶然見つけてさ。それでついでというか」 (p0188) minimises a gift that Y says was unobtainable. This is the minimise-while-credited pattern (entering expectation CA-PRED-U04-10).
- **CA-CL-U04-019 (OBSERVATION).**
  - The BW's ordinary-life content: N's cooking competence, calorie arithmetic, Y's appetite, the bento memory.
  - N and Y alone at N's house. The narration's 「恋する乙女」 simile is redirected to food (p0205, p0211).
  - The closing line is the narrator's appraisal of Y's romantic prospects, not of N's own position (NARRATOR_PRESENTATION).
- **Relation to main text.**
  - The main V04 text does not mention Y's birthday. The BW is the only place it is dated.
  - The V03 record has Y's birthday "near" in mid-October (NEUTRAL_STATE, V03:s013:p0433). Against 29 Nov, about six weeks later, this is at most a loose tension, depending on how narrowly 「近い」 is read (UNRESOLVED; see §11 Q11).
  - N's gift choice inverts V03's 『粗食で始める丁寧な暮らし』 consideration (U03 record), INFERENCE.
- **Address.** Y→N 温水君 (p0196) and 「温水くんち」 (p0049, p0053). N→Y 八奈見さん (p0180, p0207).
- **No consequential event.** Nothing in the main V04 depends on the BW.

## 13. Honest scoring

### 13.1 Entering expectations (written before reading V04)

| ID | expectation | score | evidence |
|---|---|---|---|
| CA-PRED-U04-01 | Opens after early November | HIT | 「１２月も半ば」 s010:p0001 |
| CA-PRED-U04-02 | ～N敗目～ formula, 4 chapters + Intermissions, a full name in a title | PARTIAL | Formula and 4 chapters + 3 Intermissions hold (s007). No full name in any title; 「天愛星さんとイブの夜」 uses a given name only |
| CA-PRED-U04-03 | N as 部長 (LI) | HIT | s011:p0035, p0410; s021:p0093; character page 00007 |
| CA-PRED-U04-04 | Council institutional demand or procedural role ⚠ | HIT | Procedural role: Ti's 持ち物検査 and confiscation (s010; s011:p0222). Demand: s015:p0455, backed by the threat of the 職員会議 (p0460). The demand is personal in content, but it rests on institutional power |
| CA-PRED-U04-05 | Km 温水/お前, stammer, 玉木先輩 | PARTIAL | 温水 + stammer HIT (s013:p0567; s026:p0010). Km→N お前 not attested in V04. 玉木先輩 untested (no Km–Tm co-presence) |
| CA-PRED-U04-06 | Tk/Tm retired, 受験 ⚠ | HIT | s011:p0172; s024:p0013–0029; character page 元・部長 / 元・副部長 |
| CA-PRED-U04-07 | Y diet comedy + a food transfer whose ownership matters | HIT | Diet s011:p0012, s015:p0149. Km bites N's crepe, 「俺のを食う感じだったのか」 s015:p0002. Y eats N's cake s011:p0373 |
| CA-PRED-U04-08 | Kj monitors; Kj–Y contact | HIT | s013:p0000–0015; s019:p0227; s033:p0028 |
| CA-PRED-U04-09 | A 3rd-person section discloses information N lacks | HIT | s027 (kiss, Sk's motive); s023; s030 |
| CA-PRED-U04-10 | N minimises while another credits him | PARTIAL | Clear in BW (BW:s001:p0188, p0196–0197). In the main text, credit is mostly given out of N's hearing: Tk 「わりとやるわね」 s027:p0058. Tk's 『ありがとう』 (s035:p0057) is met with no minimising |
| CA-PRED-U04-11 | N's substitution habit recurs with cost or pushback | HIT | N takes Tk's problem on himself, 「後輩に任せて」 s021:p0115; pushback 「志喜屋にはあまり近づかないで」 p0105; cost to Yk s026:p0201–0206 |
| CA-PRED-U04-12 | N↔Y address unchanged | HIT | s033:p0245; s036:p0123 |
| CA-PRED-U04-13 | Fake-boyfriend request and Sk's handkerchief stay unreferenced | HIT | Neither referenced. Note the handkerchief motif recurs in new form: Sk wipes N with *her* handkerchief, s019:p0065; N forgot his own, s021:p0159 |
| CA-PRED-U04-14 | Hm uses 温水君 | HIT | s019:p0013 |
| CA-PRED-U04-15 | An embedded club text | HIT | s015:p0034; s026:p0249; s035:p0080 |
| CA-PRED-U04-16 | A colour-plate caption out of context | MISS | All three captions are in-context lines: 00002 = s019:p0266; 00003 = s015:p0391; 00004 = s027:p0037–0038. At most 00002 omits the outcome, which is N asking Y to leave (p0271) |
| CA-PRED-U04-17 | Central loss = a female's unreciprocated attachment (LI) | HIT | Sk→Tk refused, s027:p0170; Sk→N 「間違えた」, s033:p0135 |
| CA-PRED-U04-18 | Y's birthday ⚠ | PARTIAL | Main text: MISS (not referenced). BW: HIT (BW:s001:p0213) |
| CA-PRED-U04-19 | No pairing for N, with new ambiguous N↔Y cues (LI) | HIT | No pairing (s033:p0131). Cues: s033:p0102; s036:p0094–0123 |
| CA-PRED-U04-20 | A seasonal event structures a chapter ⚠ | HIT | Christmas Eve / 終業式 (s026–s035) |
| CA-PRED-U04-21 | N not shown learning of the enrolment act or the photos | HIT | No such scene |
| CA-PRED-U04-22 | BW is a comic everyday piece with no consequential event | HIT | BW:s001 |

**Tally.** 17 HIT, 4 PARTIAL (02, 05, 10, 18), 1 MISS (16). The PARTIALs are on form-specific details (title naming, address detail, minimisation in the main text, birthday only in BW). LI items hit as expected, which is low information.

### 13.2 Active earlier predictions (CA-PRED-U03-15…29)

| ID | prediction | score | evidence |
|---|---|---|---|
| U03-15 | N as 文芸部部長 (LI) | HIT | s011:p0410; s021:p0110–0115 |
| U03-16 | Km keeps 温水/お前; 部長 to N rare | HIT | 温水 throughout; Km uses no 部長 to N in V04 (grep of V04). お前 from Km not attested, a minor gap |
| U03-17 | Km refers to Tm as 玉木先輩 | UNTESTED | Km never refers to or addresses Tm in V04 |
| U03-18 | Tm/Tk retired, with 受験 ⚠ | HIT | s011:p0172; s024:p0023–0029; s035:p0074–0075 |
| U03-19 | Council in an institutional role ⚠ | HIT | 持ち物検査 s010; confiscation s011:p0222; Hb as 部長会 / 終業式 host s015:p0225 |
| U03-20 | Ko as adviser | HIT | Returns Km's book via the club (s011:p0120); 職員会議 prep (s026:p0051); advice (s033:p0182) |
| U03-21 | N↔Y address unchanged | HIT | as E12 |
| U03-22 | Y's diet claims + contrary eating | HIT | s015:p0149 vs p0247, p0269 |
| U03-23 | Kj monitors; Kj–Y contact | HIT | s019:p0227; s033:p0028 |
| U03-24 | ≥1 3rd-person section | HIT | s016, s023, s027, s030, s039 |
| U03-25 | Hm uses 温水君 | HIT | s019:p0013 |
| U03-26 | No pairing for N (LI) | HIT | s033:p0131 |
| U03-27 | Y's birthday referenced ⚠ | PARTIAL | BW only (BW:s001:p0180–0213); absent from the main text |
| U03-28 | N not shown learning of the enrolment act or photos | HIT | — |
| U03-29 | Km's わたし only under distress/strain | PARTIAL | One わたし, at s024:p0194, in an angry refusal. "Strain" in a broad sense fits; "distress" does not |

**Tally.** 12 HIT, 2 PARTIAL, 1 UNTESTED.

**Scoring caveat.** Several HITs are low-information continuations (address stability, recurring cast). The consequential new content of V04 was not predicted by any item: the Sk–Tm incident, Tk–Tm 幼馴染, Ti's arc and Sk's attachment to Tk. The entering-expectation omissions were declared on contamination grounds (see Entering expectations).
