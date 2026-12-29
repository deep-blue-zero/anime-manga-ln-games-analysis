# Crew A — U08 (SSS) INDEPENDENT CRITICAL REVIEW

Crew-A identifiers carry no canonical repository authority. Locators `SSS:sNNN:pNNNN` (reading copy `CA/02_reading/SSS/`).

## 0. Reviewer identity, exposure, scope

**Reviewer.** Independent critical reviewer, Crew A, unit U08 (SUBSTANTIVE_ANALYSIS). Model: Claude Opus 5.5 (`claude-opus-5-5`), Claude Code subagent.

**Exposure statement (written before opening the SSS text).**
- I have general training-data familiarity with the Makeine franchise: the main cast, the 2024 anime adaptation, and general fandom awareness that later volumes exist (including that a junior character appears from V07 on).
- I know generically that an "SSS" short-story collection of retailer bonus stories exists. I hold no specific recollection of individual SSS story contents, titles, order, or the afterword, and I will not use any vague impressions as evidence.
- I hold diffuse, non-specific impressions about later-volume developments; these are inadmissible and are not used for scoring predictions. Where a prediction's scoring could be tempted by such knowledge, I score only on the SSS text and flag it.
- Barrier: I opened PARTICIPANT_BRIEF.md, the U08 PRINCIPAL_RECORD / SPECIALIST_RECORD / NEUTRAL_STATE_OUT, the SSS reading copy and its `01_extraction/SSS/` files and images, the BW-V01..V06 reading copies and `03_concordance/*` (for the variant study only), U01–U07 UNIT_RECORDs and the two cumulative state files. Nothing else.

(Coverage details are in §10.)

## 1. Method in brief

- Read in full: PRINCIPAL_RECORD (791 lines), SPECIALIST_RECORD (494 lines), NEUTRAL_STATE_OUT.
- Verified against the SSS reading copy: every anchor cited below, by targeted reading of whole stories, not just grep hits.
  - Whole stories read: s011, s013, s021, s030, s031, s034, s046, s050, s060, s069, s070, s073, s075, s082, s083, s088, s089, s091.
  - Partial reads: s015, s017, s027, s037, s042, s048, s054, s058, s063, s065–068, s077, s086, s093–094.
- Re-collated the six BW texts against SSS myself: a paragraph-aligned diff of ruby-stripped text, done in the scratchpad.
- Checked continuity claims against the U01–U07 UNIT_RECORDs by grep plus local reading.
- Images: I viewed 14 with the Read tool. §5 lists them.

## 2. Load-bearing claim audit

P = principal; S = specialist; NSO = NEUTRAL_STATE_OUT.

| # | Claim (source) | Locator / anchor checked | Verdict |
|---|---|---|---|
| A01 | 44 titled works (9+7+7+1+5+1+6+8) (P §1.1) | Spine headers s011–s091; s007 TOC; colour contents 00002 | **CONFIRMED** |
| A02 | 54 "pieces" when the のんほい parts are counted (P) | s054 has プロローグ, 小話1–4, 帰り道 (p0001, p0047, p0074, p0104, p0135, p0166); s065–s070 make 6 ▽ parts | **REVISE** — 55 under a consistent rule (see A02 note) |
| A03 | 33/44 chiefly N1; 11 wholly 3p (P); 31 N1 / 12 3P / 2 mixed of 45 (S) | s048 is 59 paragraphs of N1; s049 is 55 paragraphs of 3P | **REVISE** — 30 wholly N1, 11 wholly 3P, 3 mixed. "Chiefly N1" = 32, not 33 |
| A04 | 72 images all viewed; 43 chibi end-pieces (P §1.2) | P's own ranges: 9+7+6+1+4+6+8 | **REVISE** — 41 chibis. Check: 2+3+2+8 dividers+4 profiles+12 ads+41 = 72 |
| A05 | No image depicts a story scene (P; diagnostic U08-051) | Viewed all colour plates (cover-equivalent 00005, 00002–00006) and 8 mono chibi/profile pages | **CONFIRMED**, with qualification (§5) |
| A06 | Rally card misdated: Yk confuses N's birthday with Y's (P EV-037, CL-019, CL-053) | s070:p0044 「で、でも焼塩が今日だって」; p0046 「ぬっくんって誕生日が『いい肉の日』でしょ？ それって今日じゃん」; p0048 「それ、私の誕生日。それに『いい肉の日』って今日じゃないよ」 | **REVISE** — the error has two layers (A06 note). "Y keeps the card" overstates p0055 |
| A07 | Kj's presence in the rally is unexplained; reading (A), covert Kj, is best supported, but is weakened because the papers would have had to be swapped (P CL-040) | s065:p0003 「代わりに置かれた紙」; s069:p0004–0006; s070:p0005 「俺は紙をベンチに置く」; p0077–0080 | **CONFIRMED** as UNRES. The stated weakness is overstated (A07 note) |
| A08 | Y uses あたし at s027:p0074 and s066:p0024, against a 私 baseline (P CL-030; S S-001) | p0074 「……待って、あたしに買いに行かせようとしてない？」; s066:p0024 「…じゃ、あたし先に行ってるね！」. 私 at s027:p0068 and s066:p0017, p0021 | **CONFIRMED** as tokens. **REVISE** the baseline: U02 records a main-text Y あたし at V02:s019:p0228 |
| A09 | Km 「あ、開けろ、部長」 (s088:p0140) pre-dates V07; NS's "new in V07 main text" should be amended to cite BW-V06/SSS (P C17, CL-034; S S-002, D6) | s088:p0004 「春休みも後半戦」; p0021 「今日は４月１日」; p0138–0141 | **REVISE** — the chronology is right, but the lineage is wrong. Km's vocative 部長 is first in **V03 main text**, 「頼むぞ──部長」 (V03:s035:p0806, U03 l.283, 610). U06 had already logged the BW-V06 token (U06 l.517, 847). Neither record nor NSO notes V03 |
| A10 | Tk's coda: 「総受け小説」 is the false layer; the contents are 新歓 know-how (P CL-022, C18) | s088:p0174 「小鞠ちゃんが書いた温水君の総受け小説を、冊子にまとめたの」; p0177 「と、見せかけて、中身は新歓のノウハウ」; p0146 cover 『…～久遠ウサギ』; p0152 | **CONFIRMED** (OTHER = Tk). Provenance caveat: this is BW-V06 text that U06 already held. The SSS adds nothing new on this item |
| A11 | Variant study: house style dominates; content edits シャツ→ブラウス ×3, フレア→プリーツ, 図書館→図書室; no scenes added (S §6) | Re-collation: changed paragraphs V01 20/117, V02 6/95, V03 7 (incl. s049), V04 20/215, V05 20/153, V06 8/181 — all reproduced. BW-V01 p0031/0062/0075 シャツ; p0065 フレア; BW-V02 p0008 図書館 | **CONFIRMED** |
| A12 | Km's ellipses 13→6, only in s025; stutters intact (S S-028, D3) | BW-V01 Km turns: p0082 (2), p0093 (3→2), p0099 (2→0), p0102 (2), p0104 (1→0), p0106 (1→0), p0113 (2→0), p0115 (1); p0086, p0090, p0110 none | **REVISE** — 14→7 (a reduction of 7, correctly stated). "Only in s025" is **CONFIRMED** |
| A13 | The s049 coda is already in BW-V03, not an SSS addition (S S-025, D2) | BW-V03:s001:p0059 「週が明けて月曜日　～部室にて」. Text aligns with s049 at offset 59; only p0092 (tense) and p0093 (?!) differ | **CONFIRMED** |
| A14 | s031: "Kj and Y bond"; "Kj and Y close on 「「はい、秘密の話です」」"; used as H1 evidence of Kj facilitating (P §1.1 row 11, EV-010, CL-025 H1, §6 Kj→Y) | s031:p0031 「佳樹の目が死んでる」; p0038–0041 N and Kj agree about Y; **p0043 「俺と佳樹は声を合わせて答える」** | **REJECT** — the unison line belongs to N and Kj, as a sibling aside about Y. The 「お姉ちゃん」 game is Y's, imposed on a compliant Kj (p0026–0029) |
| A15 | s058 「いつか聞いたようなセリフ」 echoes Kj's あーん (s048:p0046) (P EV-029, CL-003) | s058:p0031–0039. U01 l.425: V01:s029:p0507–0521 has Y's 「はい、あーん」 → 「で、いくらつける？」 | **REJECT** as stated. The sequence replays V01 almost verbatim. S's UNRES ("could be main-volume") is right and resolves towards V01 (INF) |
| A16 | s068: "N narrates that Km is above him 「可愛さでは」" (P EV-035) | s068:p0030 「いまドジョウ見てる」; p0032–0033 「ヒゲがたくさんあって可愛いな。可愛さでは俺より上だと…」 | **REJECT** — the referent is the loach |
| A17 | s086: "Tk's 「一緒に卒業」 joke" (P EV-049) | s086:p0030 Tk 「…いま私をあきらめなかった？」; **p0031 N** 「…いっそのこと俺たちと一緒に卒業するのもいいかもしれませんよ」 | **REJECT** (misattributed). The joke is N's, and it prompts Tk to study (p0033) |
| A18 | s073: how Kj obtained Km's contact is UNRES (P EV-040; NSO unresolved list) | s073:p0017 「佳樹はさりげなく小鞠のスマホを遠ざける」; p0029 「小鞠の手にスマホを握らせる」; p0033, p0036 | **REVISE** → INF (strong). The text stages the opportunity: Kj holds Km's phone while styling her hair |
| A19 | Km's year-1 class 1-A is new and "not carried" (P C9; S D1 "adds a basic roster fact") | s037:p0006. U02 l.339 and l.692 adopted 『１‐Ａ　小鞠』 from BW-V02 | **REVISE** — a re-attestation of BW-V02, already in U02. The condensed NS later dropped it |
| A20 | 「初夏」 + 「ツワブキ高校１年」 with Yk as 兼部 is a chronology tension (P C15) | s054:p0002–0003, p0011 「陸上部と文芸部の兼部部員」 | **CONFIRMED** (INF) |
| A21 | Y is an only child (P EV-010; S D7) | s031:p0022 「私一人っ子だからこんな妹ちゃん欲しいなー」 | **CONFIRMED** (SELF; said in a comic frame) |
| A22 | H has an elder sister (P EV-052) | s091:p0072 「俺は姉貴がいるけど、憎まれ口ばっかりだぜ」 | **CONFIRMED** (SELF) |
| A23 | Km's 死ね is "always triggered by embarrassment" (P CL-020) | s037:p0039 N 「実は子持ちなのかと、ちょっとワクワクしたのに」 → p0040 「し、死ね……！　十回くらい、死ね」; p0029 「視線が、いやらしい」 | **REVISE** — s037 is a rebuke of N's crude remark; S's counterexample stands. Embarrassment fits s042, s054 and s088 |
| A24 | Sk's 「君の手……あったかい……」 shows "warmth-seeking with N" (P CL-026; §6) | s077:p0042 「飲めた……」; p0043 N 「俺が握りしめていたから、ぬるくなったのか」; p0045 | **REVISE** — the literal referent is the shake warmed by N's grip. The affective reading stays a rival (S hedges it correctly) |
| A25 | U07-27 HIT basis: "s089 has four club members and no Rico" (P §13.2) | s089:p0028 「突然名前が出てきた第４の文芸部員──小鞠」 | **REVISE** — 第４ ranks the members present; it does not give the club's size. s089 is undatable, so the HIT rests only on the falsifier not being met |
| A26 | s083: 「ナギ」 about to enter 中学 is "INF from context" (P EV-046) | s083:p0009 「今度中学に上がる下の娘」; p0018–0019 「ナギの服」「小学生の洋服」 | **REVISE** → OBS |
| A27 | s083's 「デート」 = V06's 28 Feb date is an INF match (P C8; S) | s083:p0002 「ある晴れた日曜日」; p0037 「２月だけど今日は暖かい」. U06 l.83 「aquarium date Sun 28 Feb」 | **CONFIRMED**, and strengthened: both weekday and month fit. The partner is still unnamed (UNRES) |
| A28 | s080: N's Tsuwabuki motive and N–Yk 桃園中 classmates are new (S D8, D9 "new within CA?"; NSO ◇) | U05 l.236 (BW-V05 motive already logged); U05 l.537 plate 「桃園中学3-2」 with Yk 「あたしこの席だったよね？」 | **REVISE** — both were already in U05 |
| A29 | The Kj→Km black dress is an intra-collection echo, s073 → s088 勝負服 (P CL-003; S D11 open) | s088:p0030 「こないだ小鞠に着せてた服」; s073:p0013 「いまお貸しできる服はそれしかないんです」. U05 l.410: V05 main text, Kj lends a new gothic dress after the bath, 「新品の服がこれしかなかった」 | **REVISE** — s073 is an interstitial of a V05 main-text scene. The BW-V06 reference points at least as plausibly to V05. This answers S's D11 |
| A30 | s050 story time "Weekend" only (P §1.1) | s050:p0018 「幼馴染に振られたばかりの八奈見」 | **REVISE** — set soon after V01 (INF) but filed in 3巻. Add to C16 / CL-044 as a section ≠ chronology case |

**Tally of the 30 audited claims.**

| Verdict | Count | Items |
|---|---|---|
| CONFIRMED (some with qualifications) | 11 | A01, A05, A07, A10, A11, A13, A20, A21, A22, A27; A08 as tokens only |
| REVISE | 15 | A02, A03, A04, A06, A09, A12, A18, A19, A23, A24, A25, A26, A28, A29, A30 |
| REJECT | 4 | A14, A15, A16, A17 |
| UNRESOLVED | 0 | A07's underlying question stays UNRES in the text |

The CONFIRMED count includes A08's tokens; its baseline claim is REVISE.

**Notes on selected verdicts.**

- **A02.** P counts the のんほい sub-parts, but folds the titled sub-unit s049 (「週が明けて月曜日　～部室にて」, its own heading, no label) into #22.
  - Apply one rule throughout. Either 44 works and 44 units, or 44 works and 55 pieces (s048 and s049 counted separately).
  - S's 45 applies the sub-unit rule to s049 alone. Recommended: 44 labelled works, 45 titled units; "pieces" counted per sub-part = 55.
- **A03.** P's "33 wholly or chiefly N1" counts s048–049 as chiefly N1. By paragraph count it is close to 50/50 (spine.tsv: 59 vs 55).
  - s054 (3P 小話1 ≈ 27 of 209 paragraphs) and s088 (3P coda, 22 of 182) are genuinely chiefly N1.
  - Chiefly N1 = 30 + 2 = **32/44 (72.7%)**. This affects U08-01 (§8).
- **A06.**
  - Yk holds two false beliefs: that N's birthday is 「いい肉の日」, which is Y's (29 Nov, s063:p0093, p0212), and that today is 「いい肉の日」 (p0046).
  - Y corrects both (p0048).
  - Km's p0044 places the source with Yk. N's p0061 adds his own wrong premise: that Kj was part of the plan.
  - p0055 「もったいないし、私もらっとこっか」 is an offer. N's p0056 「お前も、もらってどうすんだ」 answers it. Whether Y keeps the card is not shown.
  - NSO "Y kept it" and P CL-016 "Y keeps the misdated card" should read "Y offers to take it".
- **A07.** The papers were unattended twice:
  - left at the meeting point when N arrived (s065:p0003–0005);
  - laid on the bench by N while he watched the girls at the playground (s070:p0005–0018).
  - By p0080 Kj's riddle and the last-riddle sheet are gone, and Y's memo (p0077–0078) is present.
  - One mechanism fits: Kj replaced Y's 集合 memo with her own riddle plus a "last riddle" pointing to the same 東屋, then retrieved her sheets and restored the memo.
  - This is still INF, but it removes P's objection. The acorn-throwers at s065:p0009 are the three girls (「走って逃げる文芸部の３人の姿」), so they are no evidence for Kj.
  - Reading (B), a prank by the three, is weakened by their visible confusion, as P says. Status: UNRES, (A) favoured.
- **A08.**
  - U02 (l.499, 523) records 「▲あたし once, s019:p0228」 for Y and adopted the INF that it is an emotional slip.
  - Both SSS tokens are low-stakes: an errand complaint and a breezy exit. They do not fit the "emotional slip" function and weaken U02's S-002 reading.
  - Y's あたし history: V02 ×1, SSS ×2, V03–V07 zero (per U03–U07 scoring).
  - P's diagnostic CA-CL-U08-054 (failure mode "Y never uses あたし") stays valid, but the SSS is not the first counterexample.
- **A09.** The correct carry is:
  - Km→N vocative 部長: V03:s035:p0806 (conferral) → BW-V06/s088:p0140 (situational, group) → V07:s024:p0056;
  - N's 「こんな時ばかり／だけ部長扱い」 twice (s088:p0141; V07:s024:p0057).
  - S's D6 and NSO l.140 inherit the NS error.
- **A14.**
  - The story title 「○○さんってなんかアレです」 is cashed out by p0038 (Kj: 「八奈見さんってなんか……」) and N's agreement.
  - The closing unison line excludes Y, who asks 「秘密の話？」.
  - That reverses the direction P reports. Kj is not bonding with Y here; the siblings share a verdict on her.
  - Kj's interest in the scene is elsewhere: p0011 she quizzes N about As, who 「恋人のいらっしゃる」; p0023–0024 she is delighted by Y's tease that N has 「変な気」 towards her. Both fit S's "curation" and P's H3 better than H1.

## 3. Continuity against U01–U07

Checked against the UNIT_RECORDs, not only the condensed NS. The recurring problem is **provenance**: P's ◇ ("SSS-sourced") and S's "new" labels are attached to facts that came from BW stories already read in U01–U06, or that already exist in main text.

| # | SSS item | Main-volume / prior-unit evidence | Finding |
|---|---|---|---|
| K1 | s037 dawn run ending at Km's house (BW-V02) | U02 l.70: 「Km runs with Yk at dawn… (s017:p0059–0086). BW-V02 shows one of those runs」 | **Genuine gap-fill**, but known since U02. Neither record cites it for U08-13 |
| K2 | s063 Y's 16th birthday, N's gift (BW-V04) | U03 l.545: in V03 N notes Y's birthday is "near" and considers a joke book; U04 l.53, 460, 606 logged BW-V04 | **Genuine gap-fill** (V03 plant → payoff); known since U04. NSO ◇ on 「29 Nov…(s063)」 and 「Knows Y's birthday」 misattributes provenance |
| K3 | s073 Kj dresses Km in a black gothic dress after a wash, then 「チョコを作りましょう」 | U05 l.410: V05 main text, the bath, Kj lends 「新品の服がこれしかなかった」 | **Interstitial expansion of a V05 main-text scene.** P and NSO present it as SSS-new ("Valentine preparation: Kj dresses Km") and as an intra-SSS echo. Correct with a cross-reference |
| K4 | s082 Km: 「温水、ちゃんと焼塩のウチまで、お使いするんだぞ」 (p0003), after the White Day お茶会 | U06 l.85: White Day Sun 14 Mar; NS: White Day at Yk's house | Consistent; **a genuine store-SS gap-fill** (the errand that leads to the V06 visit, INF). P misses Km's presence and this link |
| K5 | s083 Yk's 「デート」, February, Sunday | U06 l.83 「aquarium date Sun 28 Feb」. 1 Apr = Thu (U06 l.88), so 28 Feb = Sun | **Consistent**; stronger than P's INF. Partner unnamed (UNRES) |
| K6 | s088 Km vocative 部長 | V03:s035:p0806 (U03) | **Conflicts with NS "new in V07"**; both records miss the V03 precedent (A09) |
| K7 | Y あたし ×2 | V02:s019:p0228 (U02) | Prior main-text token missed (A08) |
| K8 | s080 N–Yk 桃園中 3-2 classmates; N's school motive | U05 l.537 (plate), l.236 (BW-V05) | Already carried (A28) |
| K9 | s058 あーん → 「いくらつける？」 | V01:s029:p0507–0521 (U01 l.425) | A **replay** of a V01 routine, not a new ordinary-life fact (NSO §6 「◇Charges for あーん」) |
| K10 | s037 Km 1-A | U02 l.339 | Already carried (A19) |
| K11 | s054 「初夏」 frame | V01 begins in July; Yk 兼部 later | Tension CONFIRMED (A20) |

**Unsupported "fills gap" claims.**
- P's U08-13 HIT cites s080 (why N chose Tsuwabuki). That is a motive, not "an event referred to but not shown", and it is BW-V05 text from U05.
- P also cites s083. That rests on INF only.
- The HIT survives on better grounds: K1, K2, K4, and K3 as an expansion. The cited basis should be replaced.
- P's CL-003 calls the s025→s049 link (Yk changing) an "internal echo across years of separate publication". Both pieces are BW (V01 and V03), so the link already existed in U03's material.

## 4. Off-list sampling

Seven stories that neither record treats beyond a one-line summary, read in full: s021, s030, s034, s050, s060, s075, s082.

- **s030 (pool).**
  - The track girls, unnamed (OTHER, group), know N as ぬっくん. They ask 『彼氏？』, and Yk answers 「違う違う。ただのぬっくんだよ」 (p0026–0027).
  - Yk's 「あたしの水着見る？」 (p0041) is her literal uptake of the teammates' gossip 『水着見せたら、宿題写させてくれるんだって』 (p0038). It is not a self-initiated tease, as P EV-009 implies.
  - N, who has already done the summer print (p0020), promises to get her a fresh copy and leave it in the club room (p0042). That is small provision, not avoidance alone.
  - Ordinary life: Yk swims by cleaning for the 水泳部 (p0013); she threw her homework away (p0019).
  - Missed by both records: Yk's track-club social world as a second peer group that reads N romantically while Yk does not.
- **s021 (souvenir).**
  - Y's regional prestige contest (豊川 vs 名古屋 vs 大宮) is driven by face. Her stutter appears only when cornered (p0019).
  - N wins silently: 「……実は東京にも矢場とんあるんだけどな」 (p0031). The narration is quietly competitive and mildly cruel (p0008 「朝からご飯をお代わりしてきたのだろう」).
  - N's one-upmanship counters the passive-背景キャラ self-image (NARR).
- **s034 (QUO card).**
  - N proposes resale (「定価プラス、クオカード１枚」 p0012). Km rebukes it: 「さ、最低、だな」 (p0017).
  - N then tries to renege when the card proves usable at 精文館 (p0026–0028), and yields to Km's smile: 「そこまで喜んでいるなら野暮は言うまい」 (p0035).
  - Care through indulgence, explicitly non-romantic, ending on N's loss (p0039).
  - Km's 「安いか、否か」 principle (p0020) is a stated value, not only a joke.
- **s050 (black bag).** Datable to soon after V01 (A30).
  - Y's first visit to a specialist shop (p0007). N's 早口 defensiveness (p0027) over a sister title.
  - 「俺の妹は可愛いけど」 (p0035) precedes the denial 「──シスコンではない」.
- **s060 (make-up primer).**
  - N peeks at Km's book uninvited (p0011–0013). His first guess is 「小説の資料」 (p0010, p0020), and he accepts her cover story.
  - On seeing the title, he retreats: 「見てはいけないものを見た罪悪感」 (p0032).
  - N's boundary-awareness is missing from both records. P's N→Km row lists provision only.
  - N would get the book via Kj (p0012): his dependence on Kj as a purchasing proxy, an ordinary-life detail.
- **s075 (Christmas rose).**
  - Y's stated project of displaying 女子力 (p0013) produces the plucked bed. She diffuses blame: 「私たちが引っこ抜いてきたの？」 → N 「やったのはお前一人だ」 (p0034–0035).
  - N's 手帳 (p0032–0033) records others' activities. P CL-010 notes this.
  - The hug at p0044–0046 is fear (P is right).
- **s082 (cookie tin).**
  - The sentimental close (p0050) is prepared by explicitly instrumental narration. Y: 「私には食べ物あげとけば済むとか思ってない？」 N: 「いや、思ってる」 (p0043–0044); 「八奈見が嬉しそうならそれでいい。楽なので」 (p0048).
  - Y's father's pachinko-prize sweets (p0033–0036): class-textured family memory.
  - P classes s082 simply as "warm/soft". It is mixed, and N's care for Y is narrated here as labour-saving (NARR). This is important counterweight to N→Y care readings.

**What the records under-weight overall.**
- (a) N's agency and competitiveness: s021, s034 and s086's push on Tk.
- (b) N's privacy tact: s060.
- (c) The instrumental framing of N's food-giving: s082.
- (d) Non-club peer groups: the track girls in s030; Y's ごっちん and ネギちゃん in s089.
- (e) Km as a principled economic agent: s019, s034.

All of these are ordinary-life evidence that the brief ranks as first-class.

## 5. Illustrations

**Viewed (14).**
- 00002 contents (colour); 00003 triptych; 00004 captioned lineup; 00005 mono title page; 00006 cast page.
- Profiles: 00034 Km; 00037 Kj.
- Chibis: 00011, 00033, 00036, 00045, 00050, 00054, 00057.

**Findings.**
- **No story-scene illustration — CONFIRMED.** The colour plates are pin-ups that evoke motifs without depicting a prose scene:
  - 00003, centre panel: Yk lying on wet tiles in a swimsuit under an open blouse, which recalls s030/s036;
  - 00005: Y's split hand-heart, which recalls s039's 割れたハート.
  - P's classification stands.
- **Chibi count 41**, not 43 (A04).
- **Identifications.**
  - 00057 (after the s088 coda) matches the colour contents page's orange-tied crew-cut boy in 00002. Tm is INF, strengthened by the placement.
  - 00011 matches the contents page's glasses girl with low twin tails. Tk is INF.
  - 00045 (after s072) is a short-bob girl in a dark sailor uniform; Kj's profile (00037) has long straight hair. So the figure is **Gon** (INF). That still fits P's rule that the chibi shows the story's focal character.
  - 00050 (after s080) wears Tsuwabuki stacked bows and a vest, forehead exposed, finger to lips. It fits As (s080 coda) better than a 桃園中 figure. P's "As candidate" stands.
  - 00054 (after s084): long hair, hairband, blazer. Hb is INF and plausible.
  - 00036 (after s054): N shrugging.
  - 00033: Y winking with a 「祝 アニメ化決定」 sash (paratext).
- **Profile and cast pages.**
  - Kj 「147kg / 40kg」 slip: CONFIRMED (00037).
  - Km 「3月29日」, 148cm/41kg: CONFIRMED (00034).
  - Omitted by NSO: Km マイブーム 「妹と絵本を作る」 and 好きな豊橋グルメ 「うずらの玉子（茹でたやつ）」; Kj マイブーム 「花嫁修業」 and グルメ 「カレーうどん」. NSO records these fields for Y only.
  - Cast page 00006: Km's caption 「文芸部の副部長。腐ってる。」 is the same anachronism P notes for N's 部長. The cast page omits 草介 (H). Paratext only.
- **Variant support.** The captioned lineup 00004 and the 00003 Y panel draw every girl's skirt pleated. That agrees with the SSS s025 harmonisation フレア→プリーツ (A11). It is not a witness to authorial intent.

## 6. Principal–specialist disagreements, adjudicated

| Issue | P | S | Adjudication |
|---|---|---|---|
| Work count | 44 / 54 | 45 (s049 separate) | 44 labelled works. Report 45 titled units / 55 sub-pieces under one rule (A02) |
| Narration tally | 33 chiefly N1 | 31 N1 / 12 3P / 2 mixed (of 45) | 30 / 11 / 3 mixed of 44; chiefly N1 = 32 (A03). S's figures are right for its 45-row basis |
| s058 あーん referent | Kj s048 | UNRES, main volume possible | **S**, resolved towards V01:s029 (A15) |
| Km 死ね function | always embarrassment | embarrassment, but s037 fits irritation | **S** (A23) |
| Sk s077 | warmth-seeking | narrator hedges affect | **S** (A24) |
| Kj's stance | H1 / H2 / H3 open; H1 cites s031 | "curation" favoured | **OPEN**, but H1's s031 evidence is void (A14). Curation and gatekeeping (S, P-H3) are better supported in SSS: s013 grading; s031 sibling alliance; s073 『お願いしますね』; s085 |
| BW identity | Not verified (P §0; NSO) | Verified, house style | **S** with A12's count fix. NSO must drop "not verified" |
| Km 1-A, Yk classmates | new (P C9) | new / "new within CA?" (S D1, D9) | **Both wrong**: carried from U02 / U05 (A19, A28) |
| Km 部長 lineage | BW-V06 precedent | amend NS to BW-V06 | **Both incomplete**: V03 precedent (A09) |
| Club-room wording 旧校舎の奥 (s036:p0007) vs NS 西校舎1階 | not raised | D10 UNRES | **OPEN**; I have no main-volume text to settle it. U01 l.477 mentions a 旧校舎横の非常階段 only |
| Phantom Kj | (A) favoured, with a paper-swap weakness | not argued | (A) favoured; the weakness is removed (A07). Still **UNRES** |

## 7. Overreach, omission, NSO errors

**Romantic over-reading.**
- P §2 and diagnostic CA-CL-U08-064 call N's s088:p0099 「意外とショック」 "jealousy-like".
  - The narration gives envy of status (「先を越された」) and treats the moment as comedy.
  - "Jealousy" imports an object-directed romantic frame. Use "a reported shock, self-attributed to being beaten to it", with romantic, protective and group-loss rivals (P CL-042 already lists them).
- P §6 Sk→N "flirtation (unstated)" leans on A24.
- S X-11's reading of Km's 死ね as "rejecting N's ready acceptance" is marked INF with a rival. Acceptable.

**Generalising from one-offs.**
- P CL-020 ("always") — see A23.
- P CL-017 ("unguardedness as comic constant") rests on s025, s030, s036 and s089. s030's exposure is gossip-driven, not unguarded (§4). The trait claim should be "body-unselfconscious", a trait, not "teasing".
- S's "money is the most pervasive variable" (S-023) is properly hedged.

**Trait vs state.**
- P's s082 "sentimental close" and S's "caretaking friendship" (S-031) should take in s082:p0044/p0048. N's care is narrated as habit and convenience, an enduring stance, not a developing attachment.

**Misattributions (factual).** A14, A16, A17. Also P EV-029 / row 26: "Y reports a July アナ雪事件". N raises it (s058:p0020); Y corrects the cast (p0023); 「７月のアナ雪事件」 is N's narration (p0026).

**Minor P map omissions.**
- Kj is on page in s063 (p0011, N 「お兄ちゃんは平気だから佳樹は楽しんできなさい」). Kj works on page = 13, not 12.
- Km is on page in s082 (p0002–0005).

**NSO corrections required.**
1. Header: replace "Textual identity with the earlier BW extractions is not verified" with: verified by S; house-style plus 5 small content harmonisations; s049 = BW-V03 continuation.
2. ◇ provenance: the BW-derived items were held in U01–U06 and are not SSS-sourced. Mark them "BW-V0n (= SSS sNNN)":
   - s025 (BW-V01);
   - s037 (BW-V02: 1-A, チビスケ);
   - s048–049 (BW-V03);
   - s063 (BW-V04: 29 Nov birthday; N knows Y's birthday);
   - s080 (BW-V05: N's motive; Yk 3-2);
   - s088 (BW-V06: April Fool; booklet; 部長).
3. Address: 「Km→N vocative 部長 in main text (V07…)」 → add V03:s035:p0806 as the first token; BW-V06/s088:p0140 second.
4. Self-reference: 「Y: 私. No あたし in V07; ◇あたし twice in the SSS」 → add V02:s019:p0228.
5. 「Y kept it」 (rally card) → "Y offered to take it" (s070:p0055).
6. 「◇How Kj obtained Km's contact」 → INF: Kj held Km's phone (s073:p0017, p0029).
7. Timeline: 「◇Valentine preparation: Kj dresses Km (s073)」 → "expands the V05 bath / gothic-dress scene".
8. Ordinary life: 「◇Charges for あーん (s058)」 → "repeats V01:s029".
9. Paratext: add the profile fields for Km and Kj (§5). Gon's 「中2 in year 1」 comes from the cast page (◇P); the prose is s054's 「市立桃園中学２年生」 for Kj only.
10. Km: re-add 1-A as carried (U02), not ◇.

## 8. Predictions

**Entering U08-01…20 (P: 16 HIT / 3 PARTIAL / 1 MISS).**

| ID | P | Reviewer | Reason |
|---|---|---|---|
| 01 ≥75% N1 | PARTIAL | **MISS** | Wholly N1 30/44 (68%). Chiefly N1 32/44 (72.7%); s048–049 is about 50/50 (A03). Both counts are below 75% |
| 03 retailer stories within/adjacent; none after V07 | HIT | **MISS** | s039 is labelled 「メロンブックス　ノベル祭り２０２２冬」 — a retailer label. It is a winter-illumination story filed in 2巻 (summer). P's exclusion of "event pieces" is post hoc; the prediction said "retailer-labelled". The second clause holds |
| 13 ≥1 gap filled | HIT | **HIT**, basis replaced | K1, K2, K4 (§3), not s080/s083 |
| 15 story illus ≤10 | HIT | HIT | Falsifier not met; P honestly notes the wrong secondary clause |
| All others | — | **agree** | 02 MISS; 04–11 HIT; 12 PARTIAL; 14 HIT; 16 PARTIAL; 17–20 HIT |

- **Corrected entering tally: 15 HIT / 2 PARTIAL / 3 MISS.**
- U08-07 (food) and U08-20 (comic close) are EVAL counts. Treat them as soft.
- U08-06, -08, -09, -11 and -18 are base-rate items with low informativeness.

**Carried U07-25…33 (P: 9/9 HIT).**
- **Confirmed 9/9**, with one weak item: U07-27, where the basis is revised (A25).
- U07-31 verified: no N→Y vocative other than 八奈見さん in any quotation.
- U07-33 holds on its falsifier. The 久遠ウサギ coda is BW-V06 text that U06 already judged non-settling.
- Combined corrected tally: **24 HIT / 2 PARTIAL / 3 MISS** over 29 items.

**New V08 predictions (U08-21…28).**
- Contamination: none detected. There are no new-character, event or pairing claims.
- Specificity is uneven. U08-24 (Y eats in ≥5 V08 scenes, High) and U08-27 (no declaration) are low-information base rates.
- U08-21 lists the 久遠ウサギ booklet as "SSS-only". It is BW-V06, already carried, so it should be removed or re-scoped.
- U08-26 (Km vocative 部長 in V08) should cite the V03 → BW-V06 → V07 lineage as its base rate.
- I have no admissible knowledge of V08 and made no use of any.

## 9. New reviewer observations

- **CA-CL-U08-R-001** (OBS). s031:p0038–0044. N and Kj form a sibling aside about Y, ending in a unison 「「はい、秘密の話です」」 that excludes Y. Kj's alignment is with N, not Y.
- **CA-CL-U08-R-002** (OBS + INF). s058:p0031–0039 replays V01:s029:p0507–0521 (U01): Y's あーん, then pricing. N's 「いつか聞いたようなセリフ」 is a self-aware callback to the main volume.
- **CA-CL-U08-R-003** (OBS + INF).
  - s073 expands the V05 main-text bath and gothic-dress scene (U05 l.410). Kj's 「いまお貸しできる服はそれしかない」 (p0013) is staged — the narration says 「そんなはずはない」 (p0015).
  - Kj holds Km's phone during the styling (p0017–0029), which explains the unsolicited message (strong INF).
- **CA-CL-U08-R-004** (OBS). s050:p0018 「幼馴染に振られたばかり」 dates the piece near V01, although it is filed in 3巻.
- **CA-CL-U08-R-005** (NARR). s082:p0044 「いや、思ってる」 and p0048 「楽なので」. N narrates feeding Y as labour-saving, immediately before the 「なればいいな」 close.
- **CA-CL-U08-R-006** (OBS/OTHER). s030:p0026–0044. The track club's girls tease N and Yk as a couple; Yk's 「ただのぬっくん」. This is a second peer group's romantic reading, which Yk declines.
- **CA-CL-U08-R-007** (INF). s083's Sunday in February fits V06's Sun 28 Feb date on the NS calendar (1 Apr = Thu).
- **CA-CL-U08-R-008** (OBS + INF).
  - Rally mechanics: the riddle sheets were left unattended (s065:p0003) and laid on a bench (s070:p0005) before Kj's sheet vanished (p0080).
  - This gives opportunity for reading (A) without implicating the three girls, who threw the acorns (s065:p0009).
- **CA-CL-U08-R-009** (OBS). The rally's date error has two layers: Yk's belief about N's birthday, and her belief that today is 29 Nov (s070:p0046–0048).
- **CA-CL-U08-R-010** (OBS/NARR). s060:p0011–0032. N intrudes on Km's reading, accepts her cover story, then withdraws in guilt: privacy tact.
- **CA-CL-U08-R-011** (OBS). Km→N vocative 部長 lineage: V03:s035:p0806 → BW-V06/s088:p0140 → V07:s024:p0056.
- **CA-CL-U08-R-012** (OBS). Y あたし lineage: V02:s019:p0228 (×1) → SSS s027:p0074 and s066:p0024 (×2, casual) → zero in V03–V07. The SSS tokens weaken U02's "emotional slip" function.
- **CA-CL-U08-R-013** (OBS/INF). Chibis number 41. 00045 = Gon (INF, not Kj). 00057 and 00011 match the uncaptioned colour contents-page figures (Tm, Tk; INF).
- **CA-CL-U08-R-014** (NARR). s021:p0031 and s034:p0026–0028. N's quiet one-upmanship and his reneging impulse, as counter-evidence to N's self-styled passivity.
- **CA-CL-U08-R-015** (OBS). s086:p0029–0033. N's mock-defeatist 「一緒に卒業」 is what turns Tk towards the 参考書. The title 「あきらめてダメになりましょう」 is N's reverse psychology (INF).
- **CA-CL-U08-R-016** (OBS). BW-V02 → SSS s037:p0038 keeps Km's stutter 「こ、子供っ?!」. S's table drops 「こ、」 — a transcription slip, not a variant.

## 10. Coverage, limits, exposure after reading

- **Read and verified.** The SSS stories listed in §1; the BW-V01…V06 texts by machine collation, plus local reading of every changed line for V01, V02 and V03.
- **Images: 14 of 72.** Not viewed: the remaining chibis; profiles 00017 (Y) and 00026 (Yk); dividers; ads 00060–00071.
  - Claims about unviewed images (Yk 1 Aug; Y 156cm; the ad copy) are left at P's word and are not verified here.
- **Not done.** I did not re-read the whole SSS end to end: s013–s019, s023, s032, s039, s043–s045, s057, s062, s072, s079, s084 and s085 were checked only at cited lines or not at all.
  - Counts of works per character are my name-occurrence script plus judgement, not an exhaustive presence audit.
- **Barrier.** No out-of-scope files were opened. I listed only `CA/04_units/` directory names (U01–U08) and `03_concordance/` contents.
- **Exposure after reading.**
  - No specific SSS content was recognised from prior knowledge.
  - The franchise familiarity declared in §0 played no role in any verdict. Every verdict rests on locators in CA files.
  - My scoring of V08-facing predictions used none of the vague later-volume impressions declared in §0.
