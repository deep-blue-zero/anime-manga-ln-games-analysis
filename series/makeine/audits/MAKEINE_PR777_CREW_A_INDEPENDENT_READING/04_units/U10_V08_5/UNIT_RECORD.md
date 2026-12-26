# U10 (V08.5 + BW-V08_5) — Crew A UNIT RECORD (accepted)

Reasoning class: SUBSTANTIVE_ANALYSIS. Identifiers are Crew-A only.

**Sources integrated.**
- PRINCIPAL_RECORD.md (principal; claims `CA-CL-U10-NNN`).
- SPECIALIST_RECORD.md (`S-NNN`; diagnostics `D1`–`D12`).
- REVIEW.md (rows C01–C26; observations `R-001`–`R-015`).

**How the review was checked.** Each load-bearing REVISE, REJECT and UNRESOLVED item was re-checked against the reading copy:
- V08.5 and BW-V08_5 in full where needed.
- V08 passages named in §13, for continuity checks.
- Earlier UNIT_RECORDs opened by exact path, for cross-unit precedents.

Where this record and PRINCIPAL_RECORD.md differ, this record governs. The principal record is left as written; its superseded statements are listed in §10.

**Status tags.**
- OBS = OBSERVATION
- SR = SELF_REPORT
- NP = NARRATOR_PRESENTATION
- OR = OTHER_REPORT
- INF = INFERENCE
- HYP = HYPOTHESIS
- EVAL = EVALUATION
- UNRES = UNRESOLVED

Frame weight follows the specialist's scale:
- **H**: sober register, continuous with the main line.
- **M**: comic exaggeration of a plausibly stable fact.
- **L**: gag premise.

## 1. Unit identity and source boundary

| Item | Value |
|---|---|
| Unit | U10 = 負けヒロインが多すぎる！ 8.5 (V08.5) + BOOK☆WALKER bonus (BW-V08_5) |
| V08.5 normalised text SHA-256 | `e6d05e09a2d9fa8fbf9a296f619b0f3403511cd0a90dcc8bdde79e9ae787fe46` (121,472 chars; 59 spine items) |
| BW-V08_5 normalised text SHA-256 | `5e12b3bb853af30d3849bbfc6672054ea9ce749ae3205bda2a622b0aad6b9a64` (11,754 chars; 3 spine items; identifier makehiroin0085) |
| Reading copy | `02_reading/V08_5/part00–06.txt` (s000–s058); `02_reading/BW-V08_5/part00.txt` (s000–s002) |
| Locator form | `V08_5:sNNN:pNNNN`, and `sNNN:pNNNN` within V08.5. `BW-V08_5:s001:pNNNN`, short form "BW pNNNN". Illustrations `i-NNNN` |

**Components (V08.5).**

| Sections | Component | Status |
|---|---|---|
| s000–s006 | Cover (i-000a), cover without band (i-0001_01), contents illustration (i-0002_01), colour plates 「パジャマパーティー」 and 「パジャマ、パーティー…？」 | paratext / front-matter art |
| s007–s009 | Contents text (19 titles, s007:p0001–0019), mono frontispiece (i-0009), cast page (i-0010, 18 names, post-V08 roles) | paratext |
| s010–s044 | W1–W19, the TOC works | story |
| s045 | あとがき: 「初の書下ろし短編集」 (p0001); 「恒例の巻末ＳＳ」 (p0009); the cover girl is Gon (p0002) | paratext (author SR) |
| s046–s048 | W20 「ポケットに秘密を詰めこんで」: the post-afterword 巻末SS, absent from the TOC (i-0303 at s047) | story |
| s049–s058 | Author page; colophon (e-book 2026-01-26; 底本 first printing 2026-01-31); advertisements (ガ報 No.225 etc.) | paratext |

**Count.** The collection has **19 TOC works plus one 巻末SS = 20 works**. Ratios below use the 20-work basis. The TOC-only basis is given where it differs.

**BW-V08_5.**
- s000: cover, 「BOOK☆WALKER限定特典 … 書き下ろしショートストーリー」.
- s001: 「清き一票をお待ちします」. Third person, 恋川-focal, in a frame plus 14 headed 「候補者」 segments.
- s002: colophon, 【購入特典】, 2026-01-26.

**Exclusions.**
- No participant opened `01_extraction/` text beyond metadata and images, the web, Crew-B, the `<LOCAL_ANALYSIS_ROOT>` tree, git repositories, or any later unit (V09, BW-V09, ARTWORKS).
- Advertisement pages are paratext. Only the V08.5/ARTWORKS ad (i-zzzb_01) is used, for wording only.
- Illustrations are used only for what they depict, never for motive.

**Calendar (INF).** Anchor: V08's 1 Jun is a Tuesday (U09). On that anchor:
- 6 Jun, 13 Jun and 20 Jun are Sundays.
- The confession is Wed 23 Jun; V08 ends Thu 24 Jun.
- July Saturdays are 3, 10 and 17 Jul.

## 2. Narrative orientation

V08.5 is a planned collection. Its status as newly written rests on:
- **OBS:** no work carries a store or origin label.
- **SR / paratext:** the afterword's 「初の書下ろし短編集」 (s045:p0001) and the ガ報 ad's 「オール書き下ろし短篇集」 (i-zzzb_01).

Text-level reworking of an SSS plot is not excluded, because no collation against SSS text was made.

**Time structure.** Most datable works cluster in the interregnum after V08's confession (23 Jun) and before the 1学期 期末. There are three exceptions:
- W5 is the week of 6 Jun, inside V08's campaign.
- W11 is May of **year 1**, before V01.
- W3 (大みそか) has no year marked.

**Narration.**
- Seven works are N-narrated: W1, W5, W8, W13, W14, W16, W19.
- Thirteen are wholly third person: W2, W3, W4, W6, W7, W9, W10, W11, W12, W15, W17, W18, W20. On the TOC-only basis this is 12 of 19.
- Three N-narrated works embed third-person blocks that N cannot witness: the W1 Yk coda, the W14 Km/Tm block, and the W19 Kj block.

### 2.1 Work-level coverage map (corrected)

Read status: every row was **read in full** by the principal. Placement cues are OBS; placements are INF unless marked otherwise. Corrections made at integration are marked ‡.

| W | Title | Sections | Narration / focaliser | Internal time (cue) | Principal characters |
|---|---|---|---|---|---|
| W1 | ターゲットは小麦色 | s010–012 | N1; 3P Yk coda s012:p0008–0057 | Yr2, after 体育祭, 期末 「来週」 (s010:p0001); Ti 会長 (p0009). Late Jun or early Jul | N, Yk, Y, Km, Ti, As, Am, 倉田 |
| W2 | 八奈見・ラーメン・食べ歩き | s013–015 | 3P Y; 新菜 interior | Yr2 weekend. Invitation 「１か月以上」 old (s013:p0022). Relation to 24 Jun UNRES | Y, 新菜 |
| W3 | 友情は煩悩の数よりも | s016 | 3P Am | 大みそか (s016:p0002); year UNRES | Am, Ko |
| W4 | その節はお世話になりました | s018 | 3P Ti | After the election; Ti 「生徒会長」 (s018:p0004). Council flyer errand (p0006, p0010) | Ti, Km, 陽奈 |
| W5 | 温水佳樹生誕祭２０○○ | s020 | N1; 3P Gon block p0222–0256 | **Week of Sun 6 Jun** (p0018, p0126): ⏪ | N, Kj, Y, Km, Rico, Yk, Yk's mother, ナギ, Gon |
| W6 | 隠しゴトはほどほどに | s021 | 3P As | ‡ Label only: 「元生徒会長」 (s021:p0017), possibly retrospective. "After 24 Jun" is INF, low | As, Hb |
| W7 | 思い出は綺麗なままで | s022 | 3P ナギ → Yk | After W5 (「こないだ家に来た男子」, s022:p0074); hot weather | ナギ, Yk, Sk |
| W8 | 白玉さんちの田中さん | s023 | N1 | After 24 Jun: council of three, Rico 書記 (s023:p0004); a Sunday | N, Rico, みのり, 田中, Am, Ko |
| W9 | 君への距離は何光年 | s024 | 3P Hm | Unmarked; yr2 (Hm and Km share a class), INF | Hm, Km |
| W10 | 芽ばえの季節 | s025–027 | 3P Kj | ‡ Yr2 (Kj and Gon 中3 職場体験, s025:p0003). 「暑くなる前に」 (s027:p0011) is a time-of-day cue. Relation to 24 Jun UNRES | Kj, Gon, Sk |
| W11 | 過ぎ去りし日々に乾杯を | s028–030 | 3P, opens on H, then rotates | **Yr1 May, before V01** (s028:p0005, p0022, p0031): ⏪ | H, Y, 美琴, H's mother |
| W12 | いけない☆華恋先生 | s031 | 3P Hm | Before a 学期試験 (s031:p0065); couple era; year UNRES | Hm, H |
| W13 | ネクタイとフライドポテト | s032 | N1 | After the election and the confession (s032:p0083) | N, Ay, Sa |
| W14 | 移り気な風 | s033–035 | N1; 3P Km/Tm block s033:p0130–0186 | **A Saturday in July yr2**, before 期末 (s033:p0481, p0502) | N, Y, Yk, Km, Tk, Tm |
| W15 | 仲良しシスターズの昼下がり | s036–038 | 3P Kj | ‡ A Sunday (s036:p0021), **on or after Sun 13 Jun**: Kj is 15 (s038:p0009), and the エシレ is recognised from the 6 Jun cake (s036:p0048 → s020:p0217). 「最近暖かく」 (s036:p0003) conflicts. ⏪ only if 13 or 20 Jun | Kj, Rico |
| W16 | 君にこの一杯とお代わりを捧げよう | s039 | N1 | After W2; fulfils the V07-period promise (s039:p0004–0005) | N, Y |
| W17 | お友達になりましょう | s040 | 3P 恋川 → As/Kj | After the paid election issue (s040:p0045) | 恋川, As, Kj |
| W18 | アネモネの眠る街 | s041–043 | 3P Hb (opens on Sa externally) | 「梅雨の合間」 (s041:p0001); Hb 「進学を控えた」 (s043:p0014). Yr2, June or July | Hb, Sa, Hb's mother |
| W19 | 間違いだらけのパジャマパーティー | s044 | N1; 3P Kj block p0298–0358 | Saturday night to Sunday, after the confession (p0406). 「もう少しで一年」 since the 新城 night (p0380). ‡ Order relative to W14 is **UNRES** | N, Kj, Y, Km, Yk, Rico |
| W20 | ポケットに秘密を詰めこんで (巻末SS) | s046–048 | 3P Y | After W14 (s046:p0016); 「定期試験も近付き」 (p0001) | Y, Yk, Km, N |
| BW | 清き一票をお待ちします | BW s001 | 3P 恋川 | After W17 (As 「お友達」, BW p0185). Late Jun or early Jul, INF | 恋川 and 14 candidates |

## 3. Literary observations

**3.1 Braided architecture (links are OBS; design is INF).** The works cross-refer:
- **Ramen promise.** Made in V07, complained of in W2, fulfilled in W16 (s013:p0022 → s039:p0004).
- **Yk's household.** ナギ's suspicion of 「こないだ家に来た男子」 (W5 → W7, s022:p0074).
- **Ko.** Her stabbing becomes stab advice (W3 → W8, s016:p0079 → s023:p0135).
- **Sk–N flower shopping.** W10 → W14 (s027:p0043 → s035:p0020).
- **エシレ butter.** W5 → W15 (s020:p0217 → s036:p0048).
- **小春.** W13 → W18 (s032:p0054 → s041:p0015).
- **Nagoya, toothbrush, 鯱もなか.** W14 → W20 (s048:p0020–0021, p0100–0105).
- **恋川 and 「お友達」.** W17 → BW.
- **Light-and-music motif before Hm's arrival.** W9 → W11 (s030:p0200–0202).
- **「振られちゃいました」.** W1 → W4 (s010:p0030 → s018:p0141). Chronology is not built on this echo (D7).
- **「女の敵」.** W14, W20, the ガ報 band and BW.
- **Marmalade.** From Y's father's samples (W11, s030:p0001) to Y's gift at the W19 breakfast (s044:p0448).

**3.2 Dramatic irony by design (EVAL).** The reader repeatedly learns what N does not:
- Km's Tokyo intention, told to Tm as 「ここだけの話」 (s033:p0177).
- The W19 girls' party, held while N sleeps.
- Hb's withdrawal (W18).
- 恋川's coercion (W17).
- Y's pocketed もなか (W20).

**3.3 Focal withholding (R-011, adopted).** Non-N interior access is distributed widely (§7.2). However:
- **Yk's interior** is accessed only about Ay (s012:p0047–0049) and Sk's perfume (W7).
- **Km's interior** is accessed only about Tm (s033:p0181).
- **No Yk or Km interior about N is given anywhere** in V08.5 or BW.

The high ambiguity of Yk→N is therefore engineered by focal design, not produced by balanced evidence.

- **Rico, Sk and Sa** receive no free indirect discourse (FI) at all (S-015, C14).
- **The only sustained female FI that bears on N** is:
  - Y's, in W20;
  - Ti's 「同じ人を見つめている」 (s018:p0129), which is about Km and herself.

**3.4 Narratorial reliability.**
- **Deferral.** N twice attributes the deferral to Ti: 「相手から先送りにしてきたんだし」 (s010:p0005) and 「先送りを望んだのは天愛星さんだ」 (s032:p0083). This is NP self-exculpation. U09 judged the deferral co-produced, and V08.5 never corrects N on page.
- **Pyjama party.** N's misreadings are corrected inside the works, e.g. 「やっぱり二人は仲良し」 (s044:p0137) against the kitchen duel.
- **もなか.** The over-reading here is **Y's** (s048:p0119), not N's.

**3.5 Titles (INF).** Several titles carry double meaning:
- 「移り気な風」: Tk's 「風が騒がしい」 (s033:p0192) and changeable affections.
- 「間違いだらけの」: the bed misidentification and the 「お嫁さん」 mis-scoring.
- 「ポケットに秘密を」: the もなか.

「アネモネ」 is not glossed in the prose: UNRES.

**3.6 Closures.**

| Close type | Works | Count |
|---|---|---|
| Comic or deflating | W2, W5, W9, W12, W13, W15, W16, W17, W20 | 9 |
| Wry hook | W3, W4, W6, W7, W8 | 5 |
| Earnest or elegiac | W1, W10, W11, W14, W18, W19 | 6 |

The sober-register works carry the most durable-trait weight (S §6 discussion a): W4 (s018), W14 (s033–035) and W18 (s041–043).

**3.7 Retrospective placement (S §6c).** W11's facts are antecedent (yr1). They show dispositions, not development, and are not evidence of yr2 states.

## 4. Character observations

### 4.1 N (温水和彦)

- **CL-001 (rev.; SR/OR).** N's parents want him to leave home after graduation: 「できるだけ遠くに行け」 (s033:p0101, per N). N is **inclined** to go: 「進学して家を出ようかなって」 (s035:p0031). This is tentative, not a plan.
- **CL-002 (NP).** N attributes the deferral to Ti (§3.4; S-005). Status: self-exculpation, not growth (EVAL).
- **CL-003 (rev.; OBS + NP).** N gives the 友達 formula about Ti to two questioners:
  - Ay: 「一応友達っていうか。それだけだよ」 (s032:p0028);
  - Y: 「──馬剃さんは友達だよ」 (s044:p0412).

  Each is followed by a **private** note that an answer is due (s032:p0082; s044:p0414). The formula is N's public-facing answer (R-002). Growth claim, restated: N **privately registers** that the status quo cannot hold. He does not articulate this to anyone.
- **CL-004 (rev.; OBS).** N's concrete attentions to Y:
  - he carries 「八奈見用の常備菓子」 (s010:p0322), although here he hands it to 倉田;
  - he adds やきぶた and rice for her (s039:p0072);
  - he shares a 鯱もなか bought **as a home souvenir** (「家の土産に買ったから」, s048:p0105).

  The claim that he chose it for her is Y's inference (p0119). N's stated reason for the furtive hand-off is 「一個しか持ってきてなかった」 (p0116).
- **N's interior marks:**
  - 「脈打つ心臓」 (s039:p0099), inside a comic frame;
  - 「悪くない…打ち消した」 (s033:p0245);
  - 「ホッとしている自分」 (s044:p0436). This most plausibly reads as relief at Y's return to her usual register (p0424).
- **CL-005 (rev.; OBS).** In BW, N proposes tracing an anonymous voter: 「アクセス元とか調べれば」 (BW p0138). This is protective of Km but intrusive on others. Km rejects it with a kick and 「死ねっ」 (p0142).
- **Self-reported jealousy.** N reports jealousy of boys around Yk (s010:p0280–0282, p0365).
- **Searches.** N searches 男女交際 online, per Kj (OR, s044:p0346).
- **Council.** N declines the council's recruitment: 「俺には文芸部があるし」 (s044:p0418).
- **Spoken address to Ti.** In V08.5 N never says 天愛星さん aloud (OBS). Ti remarks on it: 「最近下の名前で呼んでくれませんね」 (s010:p0032). That N is "avoiding" the name is INF (S-001, modified). In V08 he had used the given name teasingly aloud, so its absence here is a change.

### 4.2 Ti (馬剃天愛星)

- **CL-021 (SR; BW).** Ti is 16 and 163cm, and has no boyfriend (BW p0072–0080).
- **CL-022 (rev.; OBS).** Ti apologises to Km for the 部長会 incident (s018:p0095–0102), introduced as 「去年の部長会で」 (p0028).
  - The incident itself is held: V03:s035:p0577–0598 (U03 record).
  - So W4 is a reconciliation sequel to a held event, not new information (C16, R-004).
- **Interior.** Ti's interior has 「同じ人を見つめている」 (s018:p0129), her inference that Km is a rival.
  - S-009: Ti-focal FI already has SSS precedents, so this is the first Ti–Km scene of the kind, not the first Ti-focal scene.
  - Km's silence at 「温水さん、ですか？」 (p0109) has three readings: tacit yes; refusal to discuss; freezing (D2, OPEN).
- **W4 errand.** Ti is at こども未来館 on **council business**, delivering 読み聞かせ会 flyers (s018:p0006, p0010). This replaces the earlier wording "volunteers".
- **Given name.** Ti publicly teases N for **not** using her given name (s010:p0032). This is a reversal of her V08 rule that he not use it 「人前で」.

### 4.3 Y (八奈見杏菜)

- **CL-006 (OBS; yr1, antecedent).** W11 shows Y in yr1, before V01:
  - she wakes H and eats at the 袴田 table (s028);
  - she resolves to 「一歩踏み出す」 (s030:p0154–0155).

  This is a located baseline for her feeding, waking and managing register. It is not yr2 evidence.
- **CL-007 (OR).** Y's motive for being 推薦人, per Sa, was 「温水君を分からせてやりたい」 (s032:p0022). This is a second motive account (S-011).
- **CL-008 (OBS).** Y asks N directly what Ti is to him (s044:p0393). She frames it as the group's non-interference: 「うちらは邪魔しちゃいけない」 (p0400).
- **Reciprocal custodianship (R-008, adopted).** Y's 「私が面倒見てあげないと」 (s015:p0041) mirrors N's 「八奈見係」 (s039:p0101). Each frames the other as the one being minded. This is the most economical non-romantic reading of both N→Y and Y→N.
- **R-009 (FI).** Y privately recasts her post-V01 appetite loss as dieting: 「それはダイエット中だったんです」 (s015:p0035). Her private account minimises the grief that 新菜 assumes.
- **CL-009 (FI-3P).** In W20 Y says to herself 「私、なにやってんだろ」 (s048:p0031) and then pockets the もなか (p0123–0125). No romantic attribution is stated.
- **Denials.** Y's denials stand: 「そういうんじゃないけどさ」 (s013:p0017; s046:p0043).
- **Self-reference.** 私 throughout, with **0 あたし**.

### 4.4 Km (小鞠知花)

- **CL-013 (rev.; SR to Tm, private).** Km is **considering and researching** going to Tokyo after graduation:
  - 「私立は無理」 (s033:p0175), so scholarships or a dormitory;
  - 「まだハッキリとしてない。ここだけの、話」 (p0177).

  On page she tells only Tm, and N is absent. Off-page family discussion is not excluded (C11).

  Km-focal narration adds that Tm is someone 「かつて好きだった」 (p0181).
- **CL-014 (rev.; OBS).** Km speaks aloud to Hm: 「イヤじゃ、ない」 (s024:p0046).
  - Earlier state, verified in U09 (CA-EV-U09-010): written messages unstuttered, V08:s024:p0139.
  - She mediates covertly for Yk through Ay (s012:p0029, p0042).
  - She refuses Ti's request to visit the club room (s018:p0132).
- **S-013 (SR + OBS).** Household economy:
  - 玉子豆腐 in 「３個パック」 (s024:p0031);
  - 「私立は無理」;
  - cooking for her siblings (s033:p0302–0303).
- **Self-presentation.** New pyjamas and hair care (s044:p0068, p0308).
- **On N, Km offers only:**
  - deflection: 「私は別に……副部長、だし」 (s033:p0164);
  - third-party attributions from Tm and Ti.

  There is no SR or FI about N.

### 4.5 Yk (焼塩檸檬)

- **CL-010 (SR).** Yk reports approaches from 駅伝-strong schools (s035:p0036). She also says 「もうちょっとだけ──子供でいたいな」 (p0049).
- **CL-011 (OBS).** Her stance toward N is given only obliquely:
  - 「────浮気だよ」, said into the phone to Y while she looks at N (s035:p0131–0133);
  - the hidden 恋人の聖地 card (p0072–0084; D1);
  - 「ぬっくん、誘おっかな」 (s046:p0054), then immediate withdrawal: 「行かないけどね」 (s048:p0007);
  - 「あとになって慌てても知らないよ」 (p0009).

  Readings are in §9.2.
- **CL-012 (rev.; SR).** Yk says 「ぬっくんのベッド、たまに使ってるからさ。なんかクセで」 (s044:p0330). **Attested uses are daytime or empty-bed naps only** (s033:p0542–0556; s044:p0263–0274).

  She frames her showers at N's house as borrowed from Kj: 「妹さんに借りてる」 (s033:p0539).
- **S-018 (rev.).** Yk engineering the Nagoya night outing is strong INF:
  - the pretext 「歯ブラシ忘れちゃってさ」 (s033:p0409);
  - no convenience-store stop (s035:p0144–0146);
  - N's suspicion (p0148), which he drops (p0151);
  - the 歯磨きセット left at Tk's flat (s048:p0020–0021).

  Nothing "exposes" the pretext. Weakener: the set may have been acquired later.
- **R-010 (third-party FI, low weight).** ナギ guesses that Yk has 「好きな人」 (s022:p0074). Linking this to N is ナギ's own association.
- **Self-reference.** All 18 あたし tokens are Yk's: 16 in V08.5 and 2 in BW.

### 4.6 Rico (白玉リコ)

- **Role.** Council 書記 (s023:p0004; cast page).
- **CL-019 (SR, strategic audiences):**
  - 「付きあっちゃえば相手のことが好きになるタイプ」 (s036:p0060);
  - 「好きになる順番が違うだけ」 (s036:p0063);
  - 「女子のお友達ってホント少なくて」 and 「おじいちゃんっ子」 (BW p0402, p0418).
- **CL-020 (OR).** Ko says Rico is 「傷つきやすい」 (s023:p0127).
- **R-007 (INF, adopted).** Rico's 「いい子の私でいるのは──少しだけ疲れます」 (s023:p0245) continues the V07 decision recorded in U07: to remain 「よい子の義妹」 while hiding her feeling (V07:s038:p0033). It bears on Rico→田中 at least as much as on Rico→N. Her W19 line 「お姫様抱っこ」 (s044:p0296) echoes V07's carry.
- **Role register.** 和彦さん is used only inside the fake-boyfriend role (S-002).

### 4.7 Kj (温水佳樹)

- **CL-016.** Kj is 副会長 of 市立桃園中学校's council (BW p0324).
- **CL-017 (OR/OBS).** Kj knows N's 検索履歴 and schedule (s020:p0253, Gon-focal; s044:p0346).
- **CL-018 (SR, comic).** 「睡眠周期は把握済み」 (BW p0343). This corroborates a Kj bed-entry habit (§9.1).
- **W1 worry.** N's W1 list includes 「寝ぼけて布団にもぐりこんでくる佳樹」 (s010:p0003).
- **Development.** Gon's FI shows Kj changing; Kj spends her birthday with Gon. Kj's own words: 「バレンタインデーのころのままじゃない」 (s027:p0078).
- **Collusion.** Kj colludes with As to coerce 恋川 (W17).
- **Exclusion.** Kj's 「（約１名除く）」 / 「一人を除いて」 (s044:p0303, p0358) is OPEN (§9.6).

### 4.8 Others

- **Hb.**
  - **CL-023 (rev.).** Hb withdraws when 小春 is due: 「小春が来て、私が家にいるのはよろしくないな」 (s041:p0017).
  - Sa: 「ひば姉──ごめん」 (s041:p0022).
  - At the clearing: 「かつての想いと感情は、ここに置いていく」 (s043:p0015).
  - Her mother's unexplained 「……ごめんね、ひばり」 (s043:p0036).
  - Hb's interior pairs the two apologies (p0039–0041).
  - The referent of 想い is **HYP**: Sa, or a family matter tied to the clearing (C10). Its link to V08's 「とうの昔にすんだ話」 is HYP.
  - Family obligations are dense (R-review §2.7): okra and cucumbers, a 法事 thank-you, 夏祭り planning, cooking lessons.
  - Register split by addressee: archaic-formal self-talk when alone (「過去を懐かしむ歳でもなかろうに」, s043:p0013) against a plain 「母さんこそどうしたの」 to her mother (s043:p0023; S-004).
- **Sa.**
  - Girlfriend 小春 since elementary school, at another school (s032:p0054–0065; SR, with the name supplied by Ay as OR).
  - 「付きあうって、いいことばかりじゃない」 (p0075).
  - N's interior on Hb–Sa: special regard, not romance (s032:p0069–0070).
  - Sa voices the council's recruitment of N: 「ツワブキ祭までにもう一人増えると助かる」 / N 「他で探してくれない？」 (s032:p0040–0041; R-003).
- **Sk.**
  - Family 園芸店 (s025:p0038).
  - 「私のこと……なにか言ってた……？」 (s027:p0048).
  - No FI.
- **As.**
  - 2-E (s021:p0002).
  - Rewires the old-building sound system (W6). Link to N's eavesdropping suspicion (s010:p0164; D10) is INF, low.
  - Protective coercion of 恋川 (W17; BW p0194).
- **恋川ツクシ (new name).**
  - 2-A; sole member of the 新聞部, successor to the suspended 鳥を見る会 (s040:p0026–0043).
  - Author of V08's paid election coverage (SR + strong INF; s040:p0045–0048). She **boasts** of it and frames her speculation as 「脚色の範囲」.
  - That the specific issue is the 7 Jun one is INF.
  - Identity with V08's unnamed 新聞部 girl is INF, near-certain.
  - Mixed motive (R-012): savings for a 再出発 (s040:p0009) and loyalty to the ex-会長 (p0097), alongside mercenary asides in BW.
- **Tk / Tm.**
  - Tk's family 酒蔵; Tm's 「娘婿」 dilemma (s033:p0321–0326).
  - Tm's 「可愛い後輩」 fixes Tm→Km as non-romantic from his side.
  - Tk is in Toyohashi on a weekday in BW (p0370–0389): UNRES.
- **Am / Ko.** Ko is Am's 腐れ縁 since high school and was stabbed at her 成人式 (s016:p0020, p0079). Am is a Tsuwabuki alumna (BW p0293).
- **H / Hm.**
  - H's sister 美琴 (s030:p0017). H's FI: 「都合よく言い分ける自分」 (s030:p0177).
  - **Hm** transferred 「去年の５月」, per 恋川 (BW p0436). Her father went to the UK and she stayed (p0437).
  - Hm's FI shows effortful sociability (s024:p0033).
- **ナギ.** 桃園中 1年, 12 (s022:p0005, p0032). Sibling care runs both ways with Yk (s022:p0049–0063).
- **Gon.**
  - Unconfessed feeling for 橘, kept back by choice (s025:p0007–0010; s027:p0075).
  - Cover figure, per the afterword (s045:p0002).
- **田中 / みのり.**
  - 田中's warm, oblivious welcome includes two cushions (s023:p0183).
  - みのり's switch to 部長さん (p0201) is read by Rico as a probe (p0257).
- **Ay.**
  - Prepared Yk's study materials: 「こんなこともあろうかと用意していた」 (s012:p0042, relayed by Km).
  - Names 小春 (s032:p0059).

### 4.9 Characters newly on page

- 恋川ツクシ (named; V08's unnamed figure).
- 美琴.
- ナギ (fully on page).
- 倉田律子 (full name).
- 呉羽澄 and 根岸加南子 (ごっちん, ネギちゃん).
- Yk's mother on page.
- Hb's mother on page.

陽奈 and 新菜 are not new.

## 5. Ordinary-life evidence

Ordinary-life evidence is first-class here; the collection is dense with it.

- **Food as family style** (s033:p0347–0358):
  - 八奈見家: ギョニソ and ツナマヨ, plus Y's tip of 天かす onto N's 手巻き;
  - 小鞠家: マヨコーン;
  - 焼塩家: クリームチーズ.
- **Kitchen principles.**
  - Kj: 「高い材料をそろえて見栄を張っても、続きませんから」 (s044:p0108).
  - Rico, against this: imported flour and エシレ (s036:p0050–0056).
- **Money.**
  - Km's 3-pack 玉子豆腐 and 「私立は無理」.
  - Y could not afford the もなか (s048:p0103).
  - Y's father's 「イギリスのグルメ」 venture worries the 袴田 family (s030:p0005–0007). INF: a pattern, voiced by neighbours, never by Y.
- **Household care.**
  - Ko's dashi お粥 for Am (s016).
  - Yk's failed 小5 お粥 for ナギ, and her bringing ナギ on the outing (s022).
  - Km's omurice for her siblings.
  - Hb learning to cook while disputing the 「女の子だから」 rationale (s043:p0030–0031).
  - Kj drains and refills the bath before N's turn (s044:p0250–0253).
- **Boundaries.**
  - N refuses an empty house: 「誰もいない家に上がるのはよくない」 (s020:p0070).
  - Yk's shower framing.
  - The N–Kj bath ban since Kj entered middle school (s044:p0217).
  - Yk's empty-bed naps.
- **Recovery after conflict.**
  - Ti and Km (W4).
  - Y's recovery, credited to minding N (s015:p0041).
  - Hb's grove ritual.
- **Work and school.**
  - 職場体験 at Sk's family's shop (W10).
  - Ti's council errand (W4).
  - 恋川's paid newspaper.
  - Library duty (s048:p0019).
- **Hb's family.** A 法事 thank-you, 夏祭り planning, an uncle who reports Hb's movements, new shoes muddied (s041:p0010–0011; s043:p0024, p0044–0047).

## 6. Directed relationships

Readings are kept competing. Weights move only where noted.

| Direction | Key evidence | Non-romantic reading | Romantic reading | Status after U10 |
|---|---|---|---|---|
| N→Y | 常備菓子; やきぶた; もなか as a home souvenir (s048:p0105); heartbeat in a comic frame (s039:p0099); 「打ち消した」 (s033:p0245) | **Reciprocal custodian** (八奈見係, s039:p0101); comic deflation (p0107) | Unacknowledged attachment | OPEN. Density of attentions is up. The もなか motive and 「ホッと」 are **not** counted as attachment evidence (C18; review §5) |
| Y→N | 「私のこと好きなの……？」 (tease, s039:p0087); 「うちらは邪魔しちゃいけない」 (s044:p0400); 「えっ」 (s046:p0055); もなか pocketed | Reciprocal custodian (s015:p0041); group etiquette | Latent interest under 「そういうんじゃない」 | OPEN. 新菜 and Yk read it as romantic (OR). No SR |
| N→Ti | 友達 formula ×2 (public); private 「いつまでも…いられない」 (s044:p0414); fear of being 「振られた」 (s032:p0085) | Grateful friendship; flattery effect | Developing interest | OPEN; no answer |
| Ti→N | 「下の名前で…」 (s010:p0032); 「振られちゃいました」 (p0030) | — | Declared (V08) | Stable |
| Yk→N | 「浮気だよ」; hidden card; 「誘おっかな」 then withdrawal; staged outing (strong INF); empty-bed naps | Safe companion; **catalyst** applying pressure to Y (s035:p0118; s048:p0003, p0009) | Oblique interest, withheld | OPEN; lean catalyst. Ambiguity engineered by focal withholding (R-011) |
| N→Yk | 「たしかになにかの感情がある」 / 「身の程知らずではない」 (s035:p0113–0114) | Friendship | Suppressed attraction | OPEN |
| Km→N | 「女にだらしない」 to Tm (s033:p0160); 「副部長、だし」 (p0164); averted face at 「恋の予感」 (s044:p0349) | Club-partner loyalty; officer disapproval | Unvoiced attachment (Ti's FI and Tm's OR only) | OPEN. Km withholds her Tokyo intention from N |
| Ti→Km / Km→Ti | Apology; 「同じ人」 (Ti FI); Km's civility without intimacy, 「それはやめとく」 (s018:p0132) | Reconciliation | Rival recognition (Ti's reading) | Asymmetric; OBS |
| Rico→N | 和彦さん role; 「お嫁さんになりたいな」 said to Kj (s044:p0122); 「いまのところは」 (s023:p0286) | Performance and control (「主導権」, p0263); **「いい子」 fatigue points to 田中/family** (R-007) | Opportunistic interest | OPEN; Perf weight up |
| Kj↔Rico | Cookie war; W15 contact exchange; kitchen duel; −3 score; Kj FI 「この女を野放しに…」 (s038:p0008) | Sister-slot rivalry under courtesy | — | **Co-present rivalry now on page** (closes the U09 "reported only" gap) |
| Kj→N | 採点ノート; 検索履歴; 睡眠周期; development via Gon | Possessive sibling; curation | — | Stable; UNRES as before |
| Sk→N | 「よく遊ぶ」 (s027:p0036); 「なにか言ってた……？」 (p0048) | Friendship; social anxiety | Interest (Kj's reading) | OPEN; no FI |
| Hb→Sa | Withdrawal; 「馬に蹴られたくはない」 (s041:p0021); 「かつての想い」 | Cousinly tact; family-matter grief | Relinquished feeling | **HYP**, rivals named |
| Sa→Hb | 「ごめん」 (s041:p0022); N's NI 「特別に思っている」 (s032:p0070) | Special regard | Awareness of Hb's feeling | INF |
| Sa↔小春 | Couple since elementary school | — | Couple | OBS/SR |
| Ay→Yk | Study materials prepared 「こんなこともあろうかと」 (s012:p0042) | Residual care | — | OBS (new line) |
| Yk→Ay | 「あたしのことを──好きだった」 (s012:p0049), past tense | Closure | — | FI |
| H→Y / Y→H (yr1) | 「無理すること、ないと思うぜ」 (s030:p0157); H's self-aware FI; Y's 「一歩踏み出す」 | Protective | Y: declared in interior; H: ambivalent | Antecedent OBS |
| Km→Tm | 「かつて好きだった」 (s033:p0181) | Mentor trust | Past feeling | OBS (narration) |
| Gon→Ta | Unconfessed by choice | — | Feeling held back | OBS (Kj FI) |
| As→恋川 | Coerced 「お友達」; 「やめてくださいね？」 (BW p0211) | Control, protective of Yk | — | OBS |

## 7. Linguistic and formal observations

### 7.1 Address matrix (changes against the entering state)

| Pair | Form (locator) | Note |
|---|---|---|
| N→Ti, spoken | 馬剃さん only (s010:p0012; s044:p0412) | **Δ** No spoken 天愛星さん in V08.5 (OBS). Ti invites it (s010:p0032). Narration keeps 天愛星さん. "Avoiding" is INF |
| Km→Ti | 馬剃さん (s018:p0104) | **Δ** Was bare 馬剃 in V08 |
| Y self | 「八奈見ちゃん、ここにいますが」 (s044:p0095) | **Δ** Third-person self-reference |
| Yk→Y | 八奈ちゃん | **Not new**: coined V01:s021:p0193 (U01 record). D9 closed |
| Rico→N | 和彦さん within the fake-boyfriend role (s023) | **Δ** Framed role register (S-002); 部長さん outside it |
| みのり→N | 温水君 → 部長さん (s023:p0201) | **Δ** Read by Rico as a probe |
| Hb→parents | 母さん / 父さん (s043:p0023; BW p0229) | **Δ** Plain family register (S-004) |
| Kj↔As | 朝雲先輩 / 佳樹さん (s040) | **Δ** New pair |
| Gon→Ta; Kj→Ta | 聡; 橘君 | **Δ** |
| Am↔Ko | 小抜ちゃん / 古奈美 | **Δ** New pair |
| Tk→Tm | 慎太郎 (s033:p0363) | **Δ** Given name |
| As→Yk; As→N | 檸檬さん; 温水さん | **Δ** |
| H↔Y (yr1) | 杏菜 / 草介 | Yr1 baseline |
| ナギ→mother | ママ (s022:p0029) | Tension with the SSS younger daughter's お母さん (U08); OPEN |
| Kj→Rico; Rico→Kj | 白玉さん / 佳樹ちゃん; Kj keeps keigo, Rico speaks plain | Asymmetric register (S §1) |
| Km→Tm | 玉木先輩, です/ます | Respect register |
| Km→N | 温水 / お前 | No 部長 vocative |

### 7.2 Other formal features

- **Non-N focalisers in V08.5 and BW (corrected, C15/R-005).**
  - **New in the Crew-A record:** As, ナギ, 恋川, 新菜, H, and Tm (fragments).
  - **Already precedented:**
    - Am: V03:s039;
    - Gon: V03:s034; V06:s026;
    - Ti: SSS #19, #25, #39;
    - Hm: V08:s025;
    - Hb: V08:s035;
    - Kj: V02:s022; V06:s017 (U02, U06 records);
    - Yk: V02:s033–034; V06:s023 (U02, U06 records).
  - Km's precedent status was not checked.
- **Voices of the non-N focalisers.**
  - Ti: clipped evaluative tags (「──即答」).
  - Hb: archaic-formal self-talk (「過去を懐かしむ歳でもなかろうに」, s043:p0013).
  - Kj: narration adopts her lexicon (お兄様; 勢力図; 採点ノート).
  - 恋川: mercenary asides (「ここが攻め時だ」).
  - Y-focal: mock-epic full-name tags (「八奈見杏菜１６歳」, s048:p0087).
  - Gon: dialect in speech only, never in her FI.
- **Age-tag formula.** Kj 15 (s038:p0009); Y 16 (s048:p0087); ナギ 12 (s022:p0032).
- **Y's polite-negation retort (S-003).** Y answers with polite negation as a defence, e.g. 「ここにいますが」 (s044:p0095). This is a stable voice trait.
- **「女の敵」 as a social label (S-006).** Used by Yk (s035:p0016), by Y-focal narration (s048:p0036), and by the ガ報 band and BW. It is a label, not a fact.
- **Km.** Stutter in most spoken turns; phone text unstuttered (s024:p0015–0035). 死ね: ×2 in V08.5, ×1 in BW.
- **Witness defects and variants.**
  - 「天星愛さん」 (s032:p0038) is a typo.
  - i-0047 draws Y's hair tied before the prose tie (s015:p0050).
  - i-0219 shows long sleeves against 「すっかり薄着」 (s033:p0481).
  - i-0073's caption drops the stutter.
  - The ガ報 blurb says 「体育大会」 where the prose has 体育祭 (s010:p0001).
  - i-0257 shows Sa watching Hb, which the Hb-focal prose does not narrate. This is a supplement to the prose, not evidence of motive.

## 8. Evidence locators and anchors

| ID | Locator | Anchor (≤25 chars) | Use |
|---|---|---|---|
| CA-EV-U10-001 | s028:p0022 | 「私まだ高１なんですが」 | W11 is yr1 |
| CA-EV-U10-002 | s020:p0126; p0055 | 「６月６日」; 「白玉さんが生徒会で不在」 | W5 date; Rico council tension (OPEN) |
| CA-EV-U10-003 | s032:p0054 | 「ひば姉じゃなくて、彼女だよ」 | 小春 = girlfriend |
| CA-EV-U10-004 | s033:p0177 | 「まだハッキリとしてない」 | Km's intention is tentative |
| CA-EV-U10-005 | s044:p0330 | 「たまに使ってるからさ」 | Yk's empty-bed habit |
| CA-EV-U10-006 | s044:p0412 | 「──馬剃さんは友達だよ」 | Public 友達 formula |
| CA-EV-U10-007 | s035:p0133 | 「────浮気だよ」 | Directed ambiguity |
| CA-EV-U10-008 | s040:p0048 | 「ちょっとだけ憶測を混ぜた」 | 恋川's V08 coverage |
| CA-EV-U10-009 | s045:p0002 | 「ゴンちゃんが表紙」 | Cover identification |
| CA-EV-U10-010 | s033:p0101; s035:p0031 | 「できるだけ遠くに行け」; 「家を出ようかなって」 | N's 進路 inclination |
| CA-EV-U10-011 | s038:p0006, p0012; V08:s016:p0185 | 「交換してくれないかな」; 「記念すべき和解」 | Rico–Kj continuity tension |
| CA-EV-U10-012 | s035:p0049 | 「子供でいたいな」 | Yk |
| CA-EV-U10-013 | s048:p0105, p0119 | 「家の土産に買ったから」 | もなか motive (N) vs Y's inference |
| CA-EV-U10-014 | BW p0072–0080 | — | Ti 16, 163cm |
| CA-EV-U10-015 | BW s001 | — | BW is 3P 恋川, not N1 |
| CA-EV-U10-016 | V08:s039:p0092–0093 | 「部屋を間違えるとか」 | V08 bed incident: N awake, exchange, excuse |
| CA-EV-U10-017 | s010:p0003; BW p0343 | 「寝ぼけて布団にもぐりこんでくる」; 「睡眠周期は把握済み」 | Kj habit, corroborating |
| CA-EV-U10-018 | s044:p0263 | 「ベッドの中に佳樹がいるぞ」 | Misidentification of a sleeping body (NP) |
| CA-EV-U10-019 | s032:p0040–0041 | 「もう一人増えると助かる」 | Sa voices the council's recruitment |
| CA-EV-U10-020 | s044:p0415 | 「生徒会に勧誘もされてる」 | Inviter unnamed |
| CA-EV-U10-021 | s035:p0019 | 「天愛星さんの告白のことを知ってる」 | N's speculation, not Yk's knowledge |
| CA-EV-U10-022 | s035:p0016 | 「やっぱ本当なんだ。女の敵だね」 | Referent unnamed |
| CA-EV-U10-023 | s015:p0041; s039:p0101 | 「私が面倒見てあげないと」; 「八奈見係として」 | Reciprocal custodians |
| CA-EV-U10-024 | s015:p0035 | 「それはダイエット中だったんです」 | Y's private recast |
| CA-EV-U10-025 | s022:p0074 | 「好きな人でもできたのだろうか」 | ナギ's guess |
| CA-EV-U10-026 | s043:p0015, p0036 | 「かつての想いと感情は」; 「ごめんね、ひばり」 | Hb HYP and its rival |
| CA-EV-U10-027 | s018:p0028 | 「去年の部長会で」 | Sequel to V03:s035 |
| CA-EV-U10-028 | s023:p0245 | 「いい子の私でいるのは」 | Rico, continuity with V07 |
| CA-EV-U10-029 | s046:p0019, p0041, p0047, p0054; s048:p0003, p0009 | 「ぬっくん、誘おっかな」 | Yk→Y sequence |
| CA-EV-U10-030 | s044:p0303, p0358 | 「（約１名除く）」 | Exclusion referent OPEN |
| CA-EV-U10-031 | s033:p0409; s048:p0021 | 「歯ブラシ忘れちゃってさ」; 「忘れてっただろ」 | Toothbrush pretext, strong INF |
| CA-EV-U10-032 | s027:p0011 | 「暑くなる前に」 | Time-of-day cue |
| CA-EV-U10-033 | s040:p0009, p0097 | 「再出発を図るのだ」 | 恋川's mixed motive |

## 9. Competing interpretations and counterevidence

**9.1 The V08 bed incident: N's attribution to Kj stands. Principal §8.1 is withdrawn.**

- **The V08 scene.** In V08:s039:p0092–0093, N was awake. There was a 「ひと悶着」, and the intruder gave an excuse: 「トイレから戻るときに部屋を間違える」.
- **The V08.5 Yk cases.** All are naps in an empty bed:
  - s033:p0542–0556, with only Kj at home;
  - s044:p0263–0274, which is N's misidentification of a sleeping body in the dark.
- **Corroboration of a Kj habit:**
  - s010:p0003 「寝ぼけて布団にもぐりこんでくる佳樹」;
  - BW p0343 「睡眠周期は把握済み」, Kj's comic self-incrimination.

The W19 farce cannot revise a waking encounter in a main volume. Frame weight: W19 M; BW L. Status of the V08 incident: **NP, Kj (N's account, with Kj's excuse), now corroborated**.

**9.2 Yk's 「浮気だよ」 and 「誘おっかな」.**

Readings:
- (a) Teasing play.
- (b) A veiled claim, the rival reading, supported by:
  - the card (p0072–0084);
  - the staging of the outing;
  - 「浮気」 said into the phone to Y while she stares at N.
- (c) A catalyst applying pressure to Y, supported by:
  - 「八奈ちゃんも誘えばいいのに」 (s046:p0041);
  - 「クラス違うから、誘ってもいいのかな」 (p0047);
  - the cut-off of Y's group plan (p0053–0054);
  - Y's own excuse turned back on her (s048:p0003; R-014);
  - 「だからさ。あとになって慌てても知らないよ」 (p0009);
  - Yk's self-exclusion 「ぬっくんには、小鞠ちゃんと八奈ちゃんがいる」 (s035:p0118).

**Y, not Yk, raises the night outing** (s046:p0019).

Status: OPEN, **lean (c)**. (b) cannot be excluded, and Yk's interior is unavailable in both W14 and W20.

**9.3 N→Y.** The caretaking and reciprocal-custodian reading against unacknowledged attachment:
- Each act carries N's own comic-plausible frame.
- The 「ホッと」 relief is nearer to "restored register" than to attachment.
- The heartbeat is followed by deflation (s039:p0107).

The density of attentions is a quantitative observation, not a verdict (EVAL).

**9.4 Y's probe (S-007).** What Y says to N about Ti has three readings:
- (a) group courtesy (the うちら plural);
- (b) self-protective information gathering;
- (c) romantic interest masked as group concern.

Against (c): her explicit denials, her relief and teasing afterwards (s044:p0424–0435), and the absence of any SR. OPEN.

**9.5 Rico.** Strategic performance (「秘密は握ったままのほうが、主導権を握れます」, s023:p0263) against developing interest in N. Two items point at least as plausibly toward 田中 or her family as toward N:
- the 「いい子」 fatigue (V07 continuity);
- 「頼りがいのある年上」 and 「おじいちゃんっ子」 (BW).

OPEN.

**9.6 「（約１名除く）」 / 「一人を除いて」.**

Candidates:
- **Rico:** −3 points; hostile FI (s038:p0008).
- **Kj herself:** one of 「ここにいる女性たち」, for whom the exam is moot.
- **Y:** 「プラマイ０」.

The second phrasing fits a person already decided either way. The 竜虎 plate stages the rivalry but does not identify the referent. **OPEN** (C22).

**9.7 Hb's 「かつての想い」.**
- Sa (INF from the 小春 withdrawal and 「ごめん」).
- A family matter tied to the clearing: the mother's apology, which Hb's interior pairs with Sa's.

**HYP**, unranked.

**9.8 Deferral attribution.** N's 「先送りを望んだのは天愛星さん」 sits against U09's co-production reading. Ti's view is never given; her 「振られちゃいました」 jokes treat the question as open. UNRES.

**9.9 Rico–Kj contacts (C05/D6).**
- **V08.** Rico claims to have exchanged contacts with Kj on 28 May (V08:s016:p0185). N is surprised, and Rico declines to explain (p0188, p0190). N's 23 Jun remark is 「交換したみたい」 / 「和解」 (V08:s036:p0230–0233).
- **V08.5.** W15 stages a first exchange (s038:p0006–0012) on a Sunday on or after 13 Jun.

Classification:
- (i) authorial continuity slip, with W15 written to dramatise V08's 和解;
- (ii) Rico's 28 May claim was a bluff;
- re-exchange is weakest, since W15 gives no sign of prior contact;
- a different medium has no textual basis.

Ranking: (i) ≈ (ii) > re-exchange. OPEN.

**9.10 W14 / W19 order.** s033:p0542 describes a different occasion:
- only Kj was home;
- Yk was in 「下着同然」;
- in W19, five guests were present and Yk wore pyjamas.

The order of W14 and W19 is **UNRES**. W19's Y–N talk never mentions Nagoya, which is weak evidence that W19 comes earlier.

**9.11 Km's silence to Ti (D2).**
- tacit yes;
- refusal to discuss with a former antagonist;
- freezing.

Only Ti's FI favours a tacit yes. OPEN.

## 10. Review DISPOSITION table

**Review rows.**

| Item | Finding | Disposition | Reason / where integrated |
|---|---|---|---|
| C01 | 19 TOC + 1 巻末SS = 20 | ADOPTED | §1; s045:p0009 verified |
| C02 | 7 N-narrated / 13 3P; 12/19 on the TOC basis | ADOPTED | §2 |
| C03 | Placement revisions (W10, W6, W15) | ADOPTED | §2.1 ‡ rows; s027:p0011, s021:p0017, s036:p0021, s038:p0009 verified |
| C04 | No labels = OBS; newly written = SR + paratext | ADOPTED | §2 |
| C05 | Rico–Kj tension; slip ≈ bluff > re-exchange | ADOPTED | §9.9; V08:s016:p0185–0190 and s036:p0230–0233 re-read |
| C06 | Bed downgrade rejected | ADOPTED | §9.1; V08:s039:p0092–0093 re-read; principal §8.1 and NSO §4 withdrawn |
| C07 | Toothbrush only suspected | ADOPTED (with S D3) | §4.5; s035:p0148, p0151; s048:p0020 verified |
| C08 | Y raises the night; add p0047 and s048:p0003 | ADOPTED | §9.2 |
| C09 | 小春 = girlfriend (SR + OR name) | ADOPTED | §4.8 |
| C10 | Hb 想い = HYP; family rival | ADOPTED | §4.8, §9.7; s043:p0036, p0039 verified |
| C11 | Km's plan tentative; family discussion not excluded | ADOPTED | §4.4 |
| C12 | 恋川 authorship SR + strong INF; issue INF; "boasts" | ADOPTED | §4.8; NSO ⏪ entry marked INF |
| C13 | 友達 formula ×2; p0414 is narration only | ADOPTED | CL-003 rev.; s032:p0028 verified |
| C14 | Rico, Sk, Sa: no FI | ADOPTED | §3.3 |
| C15 | "First focal" claims wrong | ADOPTED-MODIFIED | §7.2. Extended: Kj and Yk also precedented (U02, U06). New = As, ナギ, 恋川, 新菜, H, Tm fragments. Km not checked |
| C16 | 部長会 held (V03:s035) | ADOPTED | CL-022 rev.; U03 record verified |
| C17 | Council recruiter on page is Sa | ADOPTED | §4.8; s032:p0040, s044:p0415 verified; PRED-32 reworded |
| C18 | もなか bought as a home souvenir | ADOPTED | CL-004 rev.; s048:p0105, p0116, p0119 verified |
| C19 | NSO Yk-knowledge list is N's speculation | ADOPTED | Deleted from NSO §6; s035:p0016–0020 verified |
| C20 | BW p0436 is Hm, not H | ADOPTED | §4.8; principal §12 superseded |
| C21 | N's proposal protective but intrusive | ADOPTED | CL-005 rev. |
| C22 | 約１名: add Kj herself | OPEN | §9.6 |
| C23 | Rico's fatigue continues V07 | ADOPTED (INF; V07 via U07 record, not V07 text) | §4.6; U07 record lines verified |
| C24 | S locators → s043:p0015, p0036 | ADOPTED | §8 |
| C25 | W10 cue is s027:p0011, time of day | ADOPTED | §2.1 |
| C26 | W19 is not s033:p0542; order UNRES | ADOPTED | §9.10 |

**Reviewer observations.**

| Item | Finding | Disposition | Reason / where integrated |
|---|---|---|---|
| R-001 | Yk empty-bed naps vs V08 waking entry | ADOPTED | §9.1 |
| R-002 | 友達 formula to two questioners | ADOPTED | CL-003 |
| R-003 | Sa voices recruitment | ADOPTED | §4.8 |
| R-004 | W4 is a reconciliation sequel | ADOPTED | §4.2 |
| R-005 | Focal precedents | ADOPTED-MODIFIED | §7.2 (adds Kj, Yk) |
| R-006 | W15 on or after 13 Jun; classification | ADOPTED | §9.9 |
| R-007 | Rico fatigue; princess-carry echo | ADOPTED (INF) | §4.6 |
| R-008 | Reciprocal custodians | ADOPTED | §4.3, §6 |
| R-009 | Y's diet recast | ADOPTED | §4.3 |
| R-010 | ナギ's 好きな人 guess | ADOPTED (low weight) | §4.5 |
| R-011 | No Yk or Km interior about N | ADOPTED | §3.3 |
| R-012 | 恋川's mixed motive | ADOPTED | §4.8 |
| R-013 | Lead-break probably Yk's | ADOPTED (INF, low) | Not load-bearing |
| R-014 | 「ぬっくんも男子なんだっけ」 | ADOPTED | §9.2 |
| R-015 | Time-of-day cue | ADOPTED | §2.1 |

**Review §5: overreach and omission.**

| Item | Finding | Disposition | Reason / where integrated |
|---|---|---|---|
| Rev §5 | 「ホッと」 relief = restored register | ADOPTED | §4.1, §6, §9.3 |
| Rev §5 | W16 heartbeat inside a comic frame | ADOPTED | §9.3 |
| Rev §5 | N "plans" → "inclined" | ADOPTED | CL-001 rev. |
| Rev §5 | Yk 「たまに」 not to be generalised to night entry | ADOPTED | CL-012 rev. |
| Rev §5 | CL-014 locator needs a unit prefix | ADOPTED | V08:s024:p0139 verified in U09 record (EV-U09-010) |
| Rev §5 | Adopt the H/M/L frame weight | ADOPTED | Header, §9.1 |
| Rev §5 | 田中/みのり, Ay, Hb's family, ナギ–Yk care missing | ADOPTED | §4.8, §5, §6 |
| Rev §2.6 | Sa's cost-of-dating line; N's NI on Hb–Sa | ADOPTED | §4.8, §6 |

**Principal–specialist disagreements (review §4).**

| Item | Finding | Disposition | Reason / where integrated |
|---|---|---|---|
| P vs S | Toothbrush | S ADOPTED | §4.5 |
| P vs S | Hb 想い | S ADOPTED (HYP) | §9.7 |
| P vs S | Rico–Kj | S framing ADOPTED-MODIFIED | §9.9 (P's re-exchange demoted) |
| P vs S | 約１名 (both favour Rico) | OPEN | §9.6 |
| P vs S | 誘おっかな (P unranked; S nudge-to-Y) | OPEN, lean S | §9.2 |
| P vs S | 八奈ちゃん new? (S D9) | CLOSED: not new | U01 record (V01:s021:p0193) verified |
| P vs S | あたし 18 vs 16 | Both correct (16 + 2 BW) | §4.5 |
| P vs S | Ad images (S not viewed) | P ADOPTED | §7.2 |

**Specialist claims not reviewed by row.**

| Item | Finding | Disposition | Reason / where integrated |
|---|---|---|---|
| S-001 | N "avoids" the given name | ADOPTED-MODIFIED | Absence is OBS; avoidance is INF (§4.1) |
| S-002 | 和彦さん as a framed role register | ADOPTED | §7.1 |
| S-003 | Y's polite-negation retort | ADOPTED | §7.2 |
| S-004 | Hb's register shift | ADOPTED | §4.8 |
| S-005 | N attributes the deferral to Ti (NP) | ADOPTED | §3.4 |
| S-006 | 女の敵 as a social label | ADOPTED | §7.2 |
| S-007 | Y's probe, readings (a), (b), (c) | ADOPTED | §9.4 |
| S-008 | N misreads Yk's pride; Km mediates | ADOPTED | §4.4 (s012) |
| S-009 | Ti's inference about Km | ADOPTED-MODIFIED | First Ti–Km scene of its kind, not first Ti focal |
| S-010 | N's half-truth; only his relief narrated | ADOPTED | §4.1 |
| S-011 | Second motive account of Y as 推薦人 | ADOPTED | CL-007 |
| S-012, D12 | Hm-arrival irony | ADOPTED-MODIFIED | BW p0436 places Hm's transfer in May yr1, so the W11 prolepsis is consistent (INF) |
| S-013 | Km's money constraint | ADOPTED | §4.4, §5 |
| S-014 | Interiority redistribution | ADOPTED-MODIFIED | "First" claims for Gon and Hb rejected (§7.2) |
| S-015 | Rico, Sk, Sa have no FI | ADOPTED | §3.3 |
| S-016 | Km Tokyo, "most durable-weight new fact" | ADOPTED-MODIFIED | Tentative (§4.4); durability is EVAL |
| S-017 | Hb's grove ritual | ADOPTED | Locator s043:p0015 |
| S-018 | Yk engineers private time | ADOPTED-MODIFIED | Strong INF; motive UNRES |
| S-019 | 小春 closed | ADOPTED | §4.8 |
| D1 | Yk's fence | OPEN | §4.5 |
| D2 | Km's silence | OPEN | §9.11 |
| D5 | 浮気だよ | OPEN | §9.2 |
| D7 | 振られちゃいました order | ADOPTED | No chronology built on it |
| D10 | As's wiring ↔ the s010 app | ADOPTED (INF, low) | §4.8 |
| D11 | Placements | ADOPTED | §2.1 |

**Principal statements superseded at integration.**

| Item | Finding | Disposition | Reason / where integrated |
|---|---|---|---|
| P §2(b) | Seven first focal treatments | REJECTED | Precedents exist (C15) |
| P §3 W14.4 | "Yk catalogues" N's entanglements | REJECTED | The catalogue is N's interior (C19) |
| P §3 W14.7 | Toothbrush "exposed" | REJECTED | Suspected only (C07) |
| P §3 W20 | "Yk needles Y about the Nagoya night" | REJECTED | Y raises it (C08) |
| P §12 | "H transferred" | REJECTED | Hm (C20) |
| P Q12 and §6 | Ti invited N to the council | REJECTED | Inviter unnamed; Sa on page (C17) |
| P EV-002 / Q3 | Rico 「生徒会で不在」 on 6 Jun, before her council entry | OPEN | Not reviewed; s020:p0055 verified |
| P Q4 | ナギ ママ vs SSS お母さん | OPEN | Not reviewed |

**NSO fixes from review §5.**

| Item | Finding | Disposition | Reason / where integrated |
|---|---|---|---|
| NSO fixes 1–10 | Review §5 | ADOPTED | All applied in NEUTRAL_STATE_OUT (§13) |

## 11. Prediction ledger

### 11.1 Entering expectations (CA-PRED-U10-01…20), corrected

Results: **13 HIT, 6 MISS, 1 INDETERMINATE**, unchanged after review.
- DS HITs: 8 (03, 04, 05, 06, 09, 14, 16, 19).
- LI HITs: 5 (07, 08, 15, 17, 18).

| ID | Result | Note |
|---|---|---|
| 01 store labels | MISS | No labels (OBS) |
| 02 all yr2 | MISS | W11 is yr1 |
| 03 no non-N first person | HIT (DS) | — |
| 04 ≥3 wholly 3P; ≥1 new focaliser | HIT (DS) | **Basis corrected**: new focalisers are As, ナギ, 恋川, 新菜, H (not Am, Ti, Gon, Hm, Hb) |
| 05 Rico ≥3 works | HIT (DS) | W5, W8, W15, W19 |
| 06 Ti ≥2 works; confession reference | HIT (DS) | W1, W4; s010:p0039–0045 |
| 07 no answer to Ti | HIT (LI) | — |
| 08 Y eats ≥5 | HIT (LI) | — |
| 09 Kj ≥3, covert knowledge | HIT (DS) | — |
| 10 >50% comic closes | INDETERMINATE | 9/20 strict; the disjunct was not pre-coded |
| 11 ≤3 in-story illustrations | MISS | 10 |
| 12 仮部室 work | MISS | — |
| 13 revised BW bonus | MISS | `[LATENT-RISK]` |
| 14 Yk 全国 post-June | HIT (DS) | — |
| 15 Hb; Tokyo not contradicted | HIT (LI) | — |
| 16 Tk/Tm ≤2 works | HIT (DS) | — |
| 17 Km stutter, 死ね ≥2 | HIT (LI) | — |
| 18 afterword principle | HIT (LI) | — |
| 19 new minor ≤2 works | HIT (DS) | 恋川 (W17 + BW); ナギ (W5, W7) |
| 20 BW single N1 | MISS | 3P 恋川 |

**Calibration.** All four format expectations (01, 02, 13, 20) missed, because the SSS-derived model of a ".5" collection was wrong in kind. The #04 HIT survives only on a basis the principal did not originally give, which is a cross-unit integration failure (the same lesson as U09).

### 11.2 Carried predictions (CA-PRED-U09-23…43)

Results: **17 HIT, 3 MISS, 1 NOT TRIGGERED**, unchanged.
- 5 HITs are LI: 24, 27, 29, 30, 34.
- MISS: 23 (format), 35 (council never co-present), 39 (no 振った側).
- NOT TRIGGERED: 26 (no spoken 天愛星さん).
- **#28 is borderline.** Rico's 「お嫁さんになりたいな」 (s044:p0122) is said to Kj while N eavesdrops, not addressed to N, so the HIT stands.
- 43 HIT also on s044:p0446 (an offer).

U09-23…43 are retired.

### 11.3 Forward predictions (ARTWORKS prose; V09)

Written after V08.5 and before any later unit was opened. Basis: this record. A conditional item scores NOT TRIGGERED if its condition fails.

| ID | Expectation | Falsifier | Class | Conf. |
|---|---|---|---|---|
| CA-PRED-U10-21 | ARTWORKS prose, if any, is commentary or interview, not story-world narrative | A narrative story in ARTWORKS | DS | Medium |
| CA-PRED-U10-22 | ARTWORKS includes a 雨森×いみぎむる dialogue | None | **LI (ad-derived**: i-zzzb_01 「初対談も収録」) | High |
| CA-PRED-U10-23 | V09 opens after the 1学期 期末, in summer of yr2 | Opens before 期末 or after summer | DS | Medium |
| CA-PRED-U10-24 | Yk's インターハイ is narrated or reported in V09 | No reference | DS | Medium |
| CA-PRED-U10-25 | N's answer to Ti is given in V09 | No answer by V09's end | DS | Low-medium `[LATENT-RISK]` |
| CA-PRED-U10-26 | The 花火大会 (s046:p0050) occurs or is referenced in V09 | No reference | DS | Medium |
| CA-PRED-U10-27 | Km's Tokyo intention becomes known to N in V09 (cond.: Km's 進路 discussed **with N present**) | Discussed with N present, and the intention is withheld | DS | Low |
| CA-PRED-U10-28 | 恋川 reappears in V09 | Absent | DS | Low-medium |
| CA-PRED-U10-29 | A 文芸部 summer 合宿 occurs in V09 (cf. s046:p0051) | None | DS | Medium-low |
| CA-PRED-U10-30 | Spoken N→Ti stays 馬剃さん in earnest address in V09 | Spoken 天愛星さん in earnest | DS | Medium |
| CA-PRED-U10-31 | Kj's Tsuwabuki 受験 is referenced in V09 | Absent | LI | Medium-high |
| CA-PRED-U10-32 | (reworded) The council's recruitment of N (Sa on page, s032:p0040) recurs, and N still declines | N joins the council | DS | Medium |
| CA-PRED-U10-33 | Δ The content of Yk's 恋人の聖地 card is not disclosed in V09 | Disclosed | DS | Medium |
| CA-PRED-U10-34 | Δ Rico receives no focalised interiority in V09 | Any Rico-focal FI | DS | Medium-low |
| CA-PRED-U10-35 | Δ N's 進路 (leaving home) is referenced in V09 | Absent | DS | Low-medium |
| CA-PRED-U10-36 | Δ No Yk interior about N is given in V09 (cond.: any Yk-focal passage) | A Yk-focal passage about N | DS | Low `[LATENT-RISK]` |

Omitted on contamination grounds: pairings, new characters, and any specific later-volume event.

## 12. Unit diagnostic register

| ID | Diagnostic | Anchor | Status | Tag |
|---|---|---|---|---|
| CA-DX-U10-01 | One work is set in yr1 May, before V01. Tests the assumption that the collection is all yr2 | 「私まだ高１なんですが」 (s028:p0022) | OBS | LITERARY |
| CA-DX-U10-02 | A farce misidentification (W19) does not revise V08's waking bed encounter | 「部屋を間違えるとか」 (V08:s039:p0093) | OBS + INF | COUNTER-GENERALISATION |
| CA-DX-U10-03 | 「浮気だよ」 is said into the phone to Y while Yk stares at N | 「────浮気だよ」 (s035:p0133) | OPEN | ROMANCE-COMPETING |
| CA-DX-U10-04 | 「誘おっかな」: catalyst vs rival, then withdrawal | 「ぬっくん、誘おっかな」 (s046:p0054) | OPEN, lean catalyst | ROMANCE-COMPETING |
| CA-DX-U10-05 | 友達 as N's public formula to two questioners | 「──馬剃さんは友達だよ」 (s044:p0412) | OBS | LING-AMBIGUITY |
| CA-DX-U10-06 | Km's Tokyo plan is an intention under research, not a plan | 「まだハッキリとしてない」 (s033:p0177) | SR | SUBTLE-CHAR |
| CA-DX-U10-07 | Hb's 想い: Sa vs a family matter | 「ごめんね、ひばり」 (s043:p0036) | HYP | ROMANCE-COMPETING |
| CA-DX-U10-08 | Rico–Kj contact exchange: continuity slip vs bluff | 「記念すべき和解」 (s038:p0012) | OPEN | TEXTUAL-VARIANT |
| CA-DX-U10-09 | Witness and illustration variants: 天星愛 typo; i-0047; i-0219; i-0073; 体育大会 | 「天星愛さん」 (s032:p0038) | OBS | TEXTUAL-VARIANT |
| CA-DX-U10-10 | Reciprocal custodians: each frames the other as the one minded | 「私が面倒見てあげないと」 (s015:p0041) | OBS | ORDINARY-LIFE |
| CA-DX-U10-11 | Y privately recasts grief as dieting | 「それはダイエット中だったんです」 (s015:p0035) | FI | SUBTLE-CHAR |
| CA-DX-U10-12 | No Yk or Km interior about N anywhere; ambiguity produced by focal design | 「あたしのことを──好きだった」 (s012:p0049) | OBS (structural) | LITERARY |
| CA-DX-U10-13 | 「約１名除く」: Rico, Kj herself, or Y | 「（約１名除く）」 (s044:p0303) | OPEN | LING-AMBIGUITY |
| CA-DX-U10-14 | もなか bought as a home souvenir; "for her" is Y's inference | 「家の土産に買ったから」 (s048:p0105) | OBS | COUNTER-GENERALISATION |
| CA-DX-U10-15 | Household economies: Km 「私立は無理」; Y's もなか; Hb's family duties | 「私立は無理」 (s033:p0175) | SR/OBS | ORDINARY-LIFE |
| CA-DX-U10-16 | Y's 「そういうんじゃない」 denial: face-saving or literal | 「そういうんじゃないけどさ」 (s046:p0043) | OPEN | LING-AMBIGUITY |
| CA-DX-U10-17 | Hb's register splits by addressee | 「母さんこそどうしたの」 (s043:p0023) | OBS | SUBTLE-CHAR |
| CA-DX-U10-18 | 恋川: BW framing alone would mislead; restoration motive and loyalty co-present | 「再出発を図るのだ」 (s040:p0009) | OBS | COUNTER-GENERALISATION |
| CA-DX-U10-19 | Rico's 「いい子」 fatigue points to 田中 and family (V07) at least as much as to N | 「いい子の私でいるのは」 (s023:p0245) | INF | ROMANCE-COMPETING |

## 13. Coverage and limitations

**Principal.**
- Read V08.5 s000–s058 and BW-V08_5 s000–s002 in full and in order.
- Viewed all 25 V08.5 images and both BW images.
- Consulted `01_extraction/` metadata only (meta.json, for hashes).

**Specialist.**
- Read the full text.
- Did not view the ad pages or the BW cover.
- Its context was compacted once.
- Its baseline for earlier volumes was the cumulative sheet only, so its "sheet-new" claims are not claims about the record.

**Reviewer.**
- Audited 26 rows and added R-001…R-015.
- Read about 1,400 lines of off-list sampling.
- Viewed 7 images.
- Opened V08 at the passages it names.

**Integration re-checks.**
- **V08.5:** s010:p0003, p0005, p0032; s015:p0035, p0041; s018:p0004–0012, p0028, p0129; s020:p0018, p0055, p0126; s021:p0017; s022:p0074; s023:p0245; s024:p0046; s025:p0003, p0011; s027:p0011; s032:p0028, p0038, p0040–0041, p0054, p0065, p0083; s033:p0101, p0164, p0172–0177, p0409, p0542–0556; s035:p0016–0020, p0029, p0031, p0049, p0118, p0133, p0148, p0151; s036:p0003, p0021, p0048; s038:p0006–0012; s039:p0099, p0101; s040:p0009, p0045–0048, p0097, p0102; s043:p0015, p0023, p0036, p0039; s044:p0006, p0122, p0263, p0296, p0303, p0330, p0346, p0358, p0380, p0393, p0400, p0412–0415, p0436; s045:p0001–0002, p0009; s046:p0016, p0019, p0031, p0041, p0047, p0050–0051, p0054; s048:p0003, p0009, p0020–0021, p0105, p0116, p0119.
- **BW:** p0138, p0343, p0436.
- **V08:** s016:p0185–0190 (part01); s036:p0230–0233 (part05); s039:p0092–0093 (part06).
- **Earlier records, by exact path:**
  - U01 (八奈ちゃん, lines 554 and 620);
  - U02, U03, U06, U08 and U09 (focal precedents; 部長会);
  - U07 (よい子の義妹, s038:p0033);
  - U09 (CA-EV-U09-010).

**Compaction.** The principal's session was compacted once, during integration, after the review checks. This record was written from located notes, the principal record, the review, the specialist record and fresh re-reads.

**Search scope.**
- Grep only inside a scratch concatenation of `02_reading/V08_5/` and `02_reading/BW-V08_5/`, and inside named UNIT_RECORDs.
- No directory root was listed.

**Known limits.**
- The 「アネモネ」 title is unglossed.
- The referents of 約１名, the card and Hb's 想い are withheld by the text.
- There is no collation against SSS text, so text-level reuse is not excluded.
- Km's earlier focal status was not checked.
- C23 depends on the U07 record, not on V07 text.
- LI ratings are judgement calls.

**Exposure.** All participants have general franchise familiarity (titles, core cast, an anime adaptation of the early volumes) and no specific recall of V08.5 or later volumes. Latent knowledge was not used as evidence or as a basis for prediction.

## 14. Participants

| Role | Identity | Output | Access |
|---|---|---|---|
| Unit principal (and integrator) | Claude Opus 5.5 (`claude-opus-5-5`), Claude Code subagent | PRINCIPAL_RECORD.md; NEUTRAL_STATE_OUT.md (corrected at integration); this UNIT_RECORD.md; `05_cumulative` updates | Entering state; V08.5/BW-V08_5 reading copy; own unit directory; SPECIALIST_RECORD and REVIEW only after admission; V08 passages and earlier UNIT_RECORDs by exact path for continuity |
| Specialist (language, pragmatics, character evidence) | Claude Opus 5.5 (`claude-opus-5-5`), Claude Code subagent | SPECIALIST_RECORD.md (S-001…S-019; D1–D12) | NEUTRAL_STATE, V08.5/BW-V08_5 reading copy (per brief) |
| Critical reviewer | Claude Opus 5.5 (`claude-opus-5-5`), Claude Code subagent; role- and context-independent, not model-independent | REVIEW.md (C01–C26; R-001…R-015) | Per brief: P, S and NSO files; reading copies; named V08 passages; earlier records by exact path |
| Coordinator | Crew A coordinator | Assignment and integration messages | — |
