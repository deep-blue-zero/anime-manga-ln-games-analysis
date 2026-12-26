# CA U06 (V06 + BW-V06) — INDEPENDENT CRITICAL REVIEW

## 0. Reviewer identity, exposure, scope

**Reviewer.** Independent critical reviewer for Crew A unit U06 (SUBSTANTIVE_ANALYSIS). Model: Claude Opus 5.5 (`claude-opus-5-5`), running as a Claude Code subagent. I am the same model family as the principal (who self-identifies as Opus 5.5); my independence is procedural (fresh context, adversarial brief, direct re-checking of the Japanese text), not architectural. Shared training priors are a correlated-error risk that I try to offset by checking every adjudicated claim against the full reading-copy line.

**Exposure statement (written before re-reading V06 text for this review).** I have general training-data familiarity with 負けヒロインが多すぎる！ (雨森たきび, ガガガ文庫): the premise, the main early-series cast names and types, the existence of an anime adaptation (2024) and manga, and vague, unreliable impressions of later-series developments (club succession, later-introduced characters, fandom shipping debate). I have no reliable specific memory of Volume 6's scene-level content, of the race outcome, or of the BOOK☆WALKER bonus. Anything I notice that seems to exceed the admitted horizon will be logged in §0.1 and not used.

**Barrier compliance.** Opened only: PARTICIPANT_BRIEF.md; `02_reading/V06/*`, `02_reading/BW-V06/*`; images and raw derivatives under `01_extraction/V06/` and `01_extraction/BW-V06/`; in `04_units/U06_V06/`: PRINCIPAL_RECORD.md, SPECIALIST_RECORD.md, NEUTRAL_STATE_OUT.md; for change/prediction checks: `04_units/U0[1-5]_*/UNIT_RECORD.md`, `05_cumulative/NEUTRAL_STATE.md`, `05_cumulative/ANALYTIC_STATE.md`. Searches restricted to those directories.

### 0.1 Exposure log (during review)


- No specific V06 or BW-V06 event, line, race outcome or embedded text was recognised in advance during review.
- My reading of Ti's 「温×虎」 as pointing to 放虎原 (R-004) comes from the in-text surname and V06:s028:p0193. It does not come from memory.
- I noticed no later-volume characters or events.

**Coverage of this review.**
- Read both records and NEUTRAL_STATE_OUT in full.
- Re-read the following Japanese text directly against full lines (not truncated displays), using awk/sed on the reading copy:
  - V06 s011–s017 (selected): s012:p0148–0192; s014:p0129–0373; s016 whole; s017:p0004–0073.
  - s020:p0098–0130, p0360–0430, p0510–0690, p0795–0870, p0905–0918, p0985–1100.
  - s021 whole.
  - s023:p0213–0252, p0271–0405, p0476–0522, p0540–0865.
  - s025:p0036–0070.
  - s026 whole.
  - s028:p0060–0100, p0185–0200.
  - s030:p0015–0072, p0128–0163.
  - s032:p0015–0072, p0086–0142, p0244–0328.
  - s034 whole.
  - s036:p0066–0238.
  - s037:p0000–0075.
  - s039 whole.
  - BW-V06:s001:p0001–0050.
- Viewed 8 images: 00002, 00008, 00009, 00011, 00012, 00015, 00016 and 00017. I viewed no BW images (the BW cover and colophon are paratext and both records describe them consistently).
- Not re-read: s018, most of s028, s030:p0073–0127, s036 embedded texts beyond their frames, the あとがき, and the remainder of BW.
- Prior-volume claims (for example "お前 to Yk not attested in the U05 baseline") were checked only against NEUTRAL_STATE.md, not against earlier reading copies, which are outside my barrier.

---

## 1. Load-bearing claim audit

Abbreviations: P = principal record; S = specialist record; NSO = NEUTRAL_STATE_OUT.

### 1.1 Adjudication first: the race result (P "N narrowly wins, s034:p0047" vs S-030/S-044 "never narrated")

Full text, checked:
- **The finish, s032:p0327–0328.** 「目の前が白く染まった瞬間──ゴールラインが視界を過ぎ去った。」 / 「ほぼ同時に焼塩が隣を走り抜け、一瞬遅れて風が俺の身体を叩いた──。」 N's own narration places Yk passing beside him *almost simultaneously* with his crossing. Read literally, that has N fractionally ahead, but N does not assert a result.
- **After the finish, s034:p0001–0012.** N is **conscious**: 「…………どっちが勝った？」. Yk is reviewing Km's phone video: 「うわー、ギリギリじゃん。小鞠ちゃん、スローでもう一回見せて」 (p0004). N loses consciousness only when the oxygen can hits him (p0011–0012).
- **The verdict is conveyed, s034:p0045–0053.** Yk says 「──帰宅部、入りそこねたよ」 (p0047) and 「ぬっくんには責任とってもらわないとなー」 (p0050). N's narration then asserts the consequence as fact, 「これで焼塩は陸上部と文芸部を続けることになった」 (p0051), and the result itself in 「勝った後だからこそできる問い」 (p0053), followed by 「もし、俺が負けてたら」 (p0054).
- **Later corroboration.** Tm: 「聞いたぞ温水、焼塩さんに勝ったらしいな」. N: 「ハンデ付きですから。お情けですよ」 (s036:p0123–0124). Yk tells N she is switching to 中距離 (s036:p0014). The epilogue has her back in track (s037:p0005).

**Ruling.**
- **P is CONFIRMED in substance.** Its locator is too narrow: the result should be cited as s034:p0004, p0047–0054 plus s036:p0123. "Narrowly" rests on Yk's 「ギリギリ」 (an OTHER_REPORT of the video) and on p0328.
- **S is REVISED.** The **moment of decision** is indeed not narrated: N is unsure at the line, the video verdict is never described, and no time is given. But the **result is narrated**: N's narration states it outright at p0053 ("after I had won") and it is confirmed by Tm at s036:p0123.
- **S's secondary claim that N "blacks out twice" is REVISED.** p0327 is a white-out of vision, not a loss of consciousness; N speaks at p0001–0011. There is one blackout, caused by the oxygen can.
- **On plate 00016**, S's observation that N's head is drawn ahead is accurate (§3). It agrees with p0328 but is not evidence of the result.

### 1.2 Verdict table

| ID | Record / claim | Locator(s) checked | Verdict | Note |
|---|---|---|---|---|
| R-V01 | P: N wins narrowly | s034:p0004, p0047–0054; s036:p0123 | CONFIRMED (locator widened) | §1.1 |
| R-V02 | S-030/S-044: result "never stated in narration"; "blacks out twice" | s032:p0327–0328; s034:p0001–0012, p0053 | REVISE | The decision moment is unnarrated, but the result is asserted at p0053. Only one blackout |
| R-V03 | P/S: Yk's denial to Km, 「あたし、ぬっくんのことは友達として好きだけど、恋愛感情とかそういうのはないよ」 | s023:p0617 (full line verified) | CONFIRMED | SELF_REPORT in a Yk-focal third-person scene; N absent. Both records omit, or only S cites, the counterweight inside Yk's own focalisation: 「ただのエゴで。自分にすら分からない不確かな感情で。」 (p0561). Her interior concedes a feeling she cannot name, which tempers the "clean denial" |
| R-V04 | P/S: Km's self-report | s023:p0624–0635 | CONFIRMED, with a precision note | Km denies twice: first 「ちっ、違う──からっ！」 (p0627) to 「ぬっくんのことが好きなんでしょ？」; then 「ち、違うし！ 玉木先輩の時とは、ち、違う！」 (p0635). The second denial is **comparative** ("different from Tm"), not a flat negation. p0632 ends on an unfinished clause, 「ムカつくから少しくらい、その──そっ、それだけ、だから！」, whose predicate is suppressed. Yk's 「でも小鞠ちゃん、ぬっくんのこと意識してるよね」 (p0628) is an OTHER_REPORT both records under-cite |
| R-V05 | S-028/S-037: 「澄んだ瞳」 = "narratorial endorsement-by-description" of Yk's denial | s023:p0621 | REVISE | The description is consistent with sincerity, but calling it "endorsement" over-reads one adjective. The same section's p0561 points the other way. Recommend NARRATOR_PRESENTATION ("presented as unguarded"), not endorsement |
| R-V06 | P/S: untitled Tk-focal passage | s020:p0804 ◇ – p0867 ◇ | CONFIRMED | Two additions. (a) Tk approaches Yk explicitly to 「お礼を上乗せ」 for 寺井 (p0827), so her intervention is partly a favour to the track club. (b) 「お姉さんたちはね、意外と大人よ」 (p0861) follows 「焼塩ちゃんが会いたいと思う人たちに顔見せてきなさい」 (p0857). The お姉さんたち are most naturally the graduating track seniors (Tk perhaps included). P §7.1 and S §1a treat it as Tk's self-reference; downgrade that to group reference |
| R-V07 | S-040: the mother knows N's surname | s023:p0757–0803 | CONFIRMED (absence verified); inference UNRESOLVED | N gives only 「同じ学校の文芸部の者」 (p0760). Yk says 「ぬっくん」 at p0796; the mother says 「温水君」 at p0803. Rivals S omits: (i) Yk told her mother whom the STEP-memo date was with (the memo was the mother's, s014:p0040–0045), which would still be "Yk spoke of N at home"; (ii) N is in ジャージ (p0748), and a name on it is possible but **not stated**, so this rival is weak. The inference stays reader-side and plausible |
| R-V08 | S-030: N's own zine manuscript withheld | s020:p0369–0371; s036:p0155 | CONFIRMED | Only 「俺の原稿は完成したぞ」. Tk sees a 目次, unreported. The claim that it is the only contribution not shown is correct as far as the text goes |
| R-V09 | S-030/S-047: the star-sand keychain Yk put back "reappears" as the gift to Km | s014:p0133–0143; s036:p0191–0201 | REVISE (to INFERENCE) | Text: 「焼塩とのデートで買ってきたお土産」 (p0201) and 「星の砂が入ってるからビンを開けるなよ」 (p0194). The purchase is unnarrated (CONFIRMED). That it is the *same item or design* is strong inference, not stated. Missed in both records: N's own narration flags the gift's provenance as a possible faux pas, 「やっぱ誕生日に焼塩とのデートで買ってきたお土産はまずかったか」, before Km redirects to the 退部 bet (p0203–0204). That shows N's awareness, not a motive |
| R-V10 | P CA-EV-U06-040 / NSO: BW has Tk leaving Toyohashi on 31 Mar, conflicting with V06 | BW-V06:s001:p0047; V06:s030:p0041, p0066; s036:p0067–0072 | REVISE (downgrade to parse ambiguity) | 「昨夜、豊橋を去ったばかりの月之木先輩から連絡があったのだ」. 昨夜 followed by a comma most naturally modifies the main predicate 連絡があった ("last night I got a message from Tk, who has just left Toyohashi"). On that parse there is no conflict with the 28 Mar departure. P's parse (left on 31 Mar) is possible but not forced. Record as "ambiguous; no necessary inconsistency" |
| R-V11 | P/NSO: Kj believes N and Yk are a couple, uncorrected | s020:p0547–0570; s023:p0535; s026:p0019–0040 | REVISE | The belief is **not static**. 「ついにお兄様、焼塩さんと結ばれたんですよね？」 (s020:p0547) → 「お付き合いを続けるには」 (s023:p0535) → in s026, 「お兄様がそろそろ心を決めたみたいなの」 and the **conditional** 「お兄様に彼女ができたら次は──」 (p0019, p0023). s026 never names Yk. "Uncorrected" holds. "Believes they are a couple" is accurate for s020/s023 but overstated for s026. Rival (Kj performing): her focal interior at s017:p0049 does not settle it (agree with P) |
| R-V12 | P §5 Yk family / NSO §1: Yk "lives near Km, per Km (s023:p0739)" | s023:p0739, p0747–0751 | **REJECT** | Km says to **N**: 「お菓子、焼塩にも届けてやれ。家、近いんだろ」. N then walks 「家の近所で」 and passes the house with the 『焼塩』 nameplate (p0748–0751). Yk lives near **N**. The error has propagated into the carry-forward state |
| R-V13 | P CL-019: Y "stages 部内恋愛禁止 to sabotage the date" | s017:p0040–0053 | REVISE | Y attributes the sabotage motive to *Kj* (「デートをぶち壊しに来たんだよね！」), states her own aim as 監視 (p0044), and adds 「ぶち壊すまではやりすぎだと思うよ？」 (p0046). Her later conduct (trailing) is surveillance, not sabotage |
| R-V14 | P (Ti): 「最近ようやく温水さんの言うことが分かってきました」 = a change in Ti's view of N | s020:p0643–0653 | REVISE | The context is Ti's discovery that Tk's council paperwork was exemplary, after N's 「でもあの人、いいところもあるからね？」 (p0650). N's narration glosses it: 「あの人を少しは認めてくれているらしい」 (p0653). The change is in Ti's view of **Tk**. Ti→N change is not shown here |
| R-V15 | S-039: Km 「浮気者」 "when he gives her drink to Y" | s023:p0482–0497 | REJECT (detail) | Km herself hands the bottle to Y (p0493) after N confirms daily council coaching (p0482–0483); N gave Y nothing. P's account (outside coaching) is CONFIRMED. S-021's own gloss is right; S-039 contradicts it |
| R-V16 | P CA-EV-U06-011 / S-021: Km's 浮気 at the send-off is explicitly about the 退部 bet | s036:p0200–0229 | CONFIRMED | Sequence verified, including N's misreading of the cause (p0201) |
| R-V17 | P CA-EV-U06-028 / E16 / NSO: "Y was 倉田's informant" (OTHER_REPORT via 倉田) | s023:p0165–0214 | REVISE (status) | 倉田 refuses to name the source (「情報の出所は教えられないな。なにしろ羊羹２本分だからね」). The identification is **N's inference**: 「内通者が判明した。八奈見が食ってた羊羹は多分２竿目だ」 (p0214). Status: NARRATOR_PRESENTATION / INFERENCE; strong, but Y never confirms. NSO should read "per N's inference" |
| R-V18 | P CL-032 / S: Yk's 本気 effort | s034:p0055; s032:p0270 | CONFIRMED + addition | Also pre-race: 「ここまできたら、手は抜かないからね」 (s032:p0270), a second SELF_REPORT. It is still self-report only; UNRESOLVED stands |
| R-V19 | P CA-EV-U06-003/024: "N assumes Kj supplied the father's clothes" | s012:p0188–0190; s017:p0009 | REVISE (wording) | N correctly believes Kj supplied them (borrowed from the father's 箪笥). What he gets wrong is their provenance: he thinks they are the father's own unused purchase, when the father bought them 『お兄様に似合う服』 at Kj's urging. S's wording is correct |
| R-V20 | P §7.1 "Kj: 佳樹, including to As" (no 私) | s017:p0068 | REVISE | 「私より早い電車に乗ったはずなので」 is Kj to Y and the group. S-002 is right. This does not change U05-40, which concerned 私 *to N* |
| R-V21 | S (focal map): s026 Gon-focal; P "Kj/Gon" | s026:p0013, p0017, p0021, p0040 | S CONFIRMED | The interior access is Gon's only |
| R-V22 | P §2/§1.1: the epilogue is "the first school day of April" | s037:p0001 | REVISE | 「４月最初の平日。短い春休みも終盤。」 It is still spring break. NSO's "first weekday" is correct |
| R-V23 | P §5 Sk: criticism of Ti's cooking at s032:p0141 (also NSO §6) | s030:p0141 | REVISE (locator) | The line is in s030, not s032 (part05 carries both spine items with overlapping pNNNN) |
| R-V24 | S-031: ××君 ↔ N supported by "his refusal of shared bites (s025:p0057)" | s025:p0054–0058 | REVISE | N does not refuse. He hands Y the rest of his own half-eaten cake (「残り食べていいよ」). That is **counter**-evidence to the mapping, since ××君 is 「食べかけとか苦手」; P makes the same weakening point correctly. The straw-wiping (s023:p0509–0510) remains mild support |
| R-V25 | P CA-EV-U06-002: the Valentine tally "unreliable as a ledger" | s023:p0519 | CONFIRMED (as NARRATOR_PRESENTATION) | The full line continues 「…部室に持っていかないと八奈見がうるさいよな……」. The context is gifts needing an individual return, which makes P's "excludes club/family" inference more likely |
| R-V26 | P/S: Tk's 「ワンチャン」 voiced and retracted | s030:p0052–0063 | CONFIRMED | Tk's intermediate 「本人も気付いてないってパターンもあるからね？」 (p0054) explicitly voices S's rival (c) before the retraction |

---

## 2. Off-list sampling

I chose four stretches that neither record relies on (each record cites at most one or two lines in them), about 370 lines in all. Each was read line by line.

**A. s021 whole (p0000–0061, 62 lines; third-person, Tk-focal Intermission).**
- Both records use only the Sk–Tk lines. The unused material shows a **Ti↔Tk acquaintance**. Ti came to find Tk on graduation day, nose bleeding (p0012). Ko asks 「馬剃さんといつの間に仲良くなったの？」 and Tk answers 「ええまあ、少し前から。今日も私に会いに来てくれたし」 (p0010–0011). This corroborates Ti's s020:p0910 「月之木さんに挨拶しようと探していて」 (R-008).
- Ko teases Tk as 「前副会長さん」, and Tk replies 「これでも当時のことは反省してるんですよ」 (p0007–0008). This is SELF_REPORT of remorse about her council period, and it supports her 「男女関係」 remark (s020:p0848).
- Tk entrusts the 文芸部 to Ko as adviser (p0015).
- Tk recalls a standing meal promise with Sk (「一緒にご飯行く約束、ちゃんと覚えてるから」, p0045). This makes the Sk–Tk tie partly an ordinary friendship, beside the romantic-coded requests.
- The two Sk "大丈夫" tics are narrated as a joke (p0038).
- Nothing here contradicts either record.

**B. s020:p0573–0690 (118 lines; low-drama: vending machine, Ti's phone, the morning of graduation).**
1. Ti's phone holds a festival photo of N, which she says Sk took 「勝手に」. She throws the phone into a bin to stop N seeing it, then has to chase the cleaner to recover it (p0623–0676). This is unused ordinary-life comedy that bears on Ti→N (R-012).
2. The council karaoke is shown as **video from an earlier outing** (「先日、生徒会でカラオケに行ったんです」, p0602). NSO's "Thu 4 Mar … council karaoke" is therefore misdated. Hb sings 「てんとう虫のサンバ」 for family gatherings (p0606): ordinary life.
3. p0652's 「温水さんの言うことが分かってきました」 concerns Tk, not N (R-V14).
4. The 温×虎 line (p0667) and N's gloss 「温×虎（♂）推しで俺が攻め──じゃなくて左か」 (p0678). Set beside s028:p0193 (「会長との並びは温水さんが左」), this narrows the referent (R-004).

**C. s023:p0271–0405 (135 lines; low-drama: 現代文, Tm's pass, the first training sessions, Ti's visit).**
1. **Km brings the news of Tm's pass to N first, in tears.** She grabs his 上着の裾 and can only say 「ぬっ、ぬく──っ！」 (p0303–0309), then 「た、玉木先輩……大学、う、受かった！」 (p0324) and 「ほ、本当に──よかった」 (p0331). Neither record uses this. It is ordinary-life evidence of Km's continuing investment in Tm, and of N as the person she runs to (R-005).
2. **Yk's withdrawal is registered through LINE.** The club group shows 既読 4 (p0347–0351); N "tried to laugh and couldn't" (p0351).
3. **Y was N's first trainer.** 「週末は八奈見に言われたまま走った」 (p0359). She then bows out: 「最近ちょっと練習つきあうの飽きてきたし」 (p0344) (R-007).
4. The 現代文 teacher knows N by name, in contrast with Am. S uses this; P does not.
5. Tk's left-behind sticky note on 『こころ』 (BL/NTR/WSS) carries a narrator jab at Y (p0278–0284), labelling Y with WSS. That is narrator appraisal, not a fact about Y.

**D. s032:p0015–0072 (58 lines; the bath and sleeping arrangements at Hb's house).**
- 桜井 thanks N because 「最近、ひば姉がなんだか楽しそう」 (p0063).
- Hb 「いつもは料理なんて作らない」 (p0066).
- 桜井 calls N's care for the club something 「僕なら部員のためにここまでできないよ」 (p0069). This is an OTHER_REPORT corroborating S-024 (competence through care).
- N's narration speculates that 桜井 might be a girl (p0040–0041). It is a running narrator joke and must not be taken as a fact claim.

**Sampling verdict.** The off-list text contains no contradictions of either record's headline claims. It does supply omitted ordinary-life evidence (Km–Tm–N in C1, Y as trainer in C3, Ti–Tk, Ti's photo) and corrects two minor dating and attribution errors.

---

## 3. Illustrations (eight viewed by this reviewer)

| File | Placement | What I see | P description | S description | Verdict |
|---|---|---|---|---|---|
| 00002 (colour) | s004 | Yk in a white oversized knit, lemon clip, earring, and a green high-waisted button-front skirt. N inset in a jacket and black turtleneck, blushing. Caption verbatim from s012:p0209. Signage 竹/館 | Accurate | "Pinafore" vs prose タイトなミニスカート | Both acceptable. The garment is button-front and high-waisted, so "tight mini" is a minor style discrepancy at most |
| 00008 | s013, after s012:p0386 | Km with side tails tied with two balls, hoodie with an **octopus graphic**, smiling and blushing at a horizontally held phone. N behind in jacket and turtleneck, with 「？」 and a sweat drop | Accurate (octopus not in prose) | Accurate | CONFIRMED |
| 00009 | s015, after 「これがＳＴＥＰ２」 | Yk on rocks, looking back over her shoulder with a closed-mouth smile and blush. **Her own two hands are together at her chest**, one fingering the other. N's jacket sleeve at lower right. No interlaced hand-hold is drawn | "Interlaced hands not clearly depicted" | "hands at N's" | P CONFIRMED. S **REJECT** (R-V28): her hands are not at N's. The gesture can be read as an after-image of the finger-interlacing, but that is reader inference |
| 00011 | s022 | Sk, wide-eyed, rests her head on Tk's shoulder. Tk has eyes closed and is sweating. Both in blazers with stacked bows | Accurate; adds intimacy not in prose | Accurate | CONFIRMED. P is right that the head-lean is not in s021 |
| 00012 | s024, after s023:p0865 | Y, arms crossed, in a school blazer with stacked bows. Nagi with thick glasses, braids, and a cardigan with an "N" letter patch | Accurate (uniform on a Sunday unexplained) | Accurate | CONFIRMED |
| 00015 | s031, after s030:p0163 | From behind: Ti in apron, bun, skirt and tights; N in a **collared button shirt, belted slacks, slippers**, at the sink. Dishes stacked | "Cooking at Hb's house"; clothing discrepancy with the jersey | "At the sink" | Clothing discrepancy CONFIRMED: prose has N in a jersey at s030:p0137, p0148 and s032:p0090. P's scene label is REVISED (R-V27): the anchored scene is **washing up after dinner** (s030:p0150–0151 「食器を洗っていた」 / Ti 「洗った食器を拭いている」), not cooking |
| 00016 | s033, after s032:p0328 | Both running leftward in profile. N (zip track jacket, eyes shut, mouth open) is on the leading side; his head and torso are slightly ahead of Yk's. Yk wears a crop top, briefs and the lemon clip | "Neck and neck"; "does not adjudicate" | "N's head forward … does not establish the result" | S is the more exact description. P REVISED (R-V29): the plate is consistent with p0328, where N is fractionally ahead. Neither record treats it as proof, which is correct |
| 00017 | s035, after s034:p0101 | Yk in uniform on the infirmary bed edge, fingering hair by her ear, blushing, eyes lowered | Accurate; blush is the plate's addition | Accurate | CONFIRMED |

**Prose–illustration relations.**
- The plates consistently add affect that the prose leaves unstated: blushes on 00009 and 00017, the head-lean on 00011.
- The plates never contradict an attributable event. The exception is the costume error in 00015.
- None bears on private motive.
- S did not view 00022–00025 and said so (honest coverage). P viewed all. Both are paratext.

---

## 4. Other principal–specialist disagreements

| # | Issue | P | S | Adjudication |
|---|---|---|---|---|
| D1 | Race result | Narrated (p0047) | Never narrated | §1.1: result narrated, decision moment not |
| D2 | s026 focaliser | "Kj/Gon" | Gon-focal | **S** (R-V21) |
| D3 | Kj self-reference | 佳樹 only | One 私 (s017:p0068) | **S** (R-V20) |
| D4 | Yk self-reference | あたし | Two speech 私 (s012:p0285, s014:p0290), plus 私 in the poem | **S**. P's self-reference line should add them. Its claim that every V06 あたし is Yk's is CONFIRMED by my grep: all occurrences in parts 00–06 are Yk's |
| D5 | Km's 「浮気者」 target (s023:p0497) | Outside coaching | S-021: council or Hb; S-039: drink given to Y | **P**. The referent is 「あの人たち」 (plural, p0482), i.e. the coaching group. "Hb specifically" is not supported. S-039 is REJECTED (R-V15) |
| D6 | Y's 部内恋愛禁止 | Sabotage | Invented-sounding, said only to Kj | **S**, with R-V13 |
| D7 | 温×虎 | Referent UNRESOLVED; N glosses ♂ | "BL ship" (s028:p0193) | **Neither fully** (R-V30, R-V31). s028:p0193 pairs N positionally (左) with **会長**, and 虎 is the only kanji link to 放虎原. Best inference: 温×虎 = N×Hb, which is not BL. N's 「（♂）」 is N's own assumption. Status: UNRESOLVED, narrowed. Ti's separate BL reading of N–Tm over the button (s020:p0914 「口は堅いですから」; s021:p0014) stands |
| D8 | Mother's 「……ひょっとして、君のことなのかな」 | Open question | Cue for reading A (romance) | **OPEN** (R-V34). It follows 「最近ちょっと気になってたから」 (p0787), the mother's worry about Yk's recent state. So "is it you [behind what's been on her mind]?" has an unstated valence. Basis for S: the date memo plus the surname. Basis for P: no stated referent. Neither is decisive |
| D9 | Plate 00016 | Neck and neck | N ahead | **S** for the description; both are right that the plate is not evidence |
| D10 | Plate 00009 | No hand-hold depicted | Hands at N's | **P** (R-V28) |
| D11 | Star-sand identity | Keychain "bought on the date" | The keychain Yk put back "reappears" | **P's** wording is the safer one (R-V09) |

---

## 5. Overreach and omission

### 5.1 Overreach

- **P CL-011 (R-V32, REVISE).** P reads 「俺がもう少しだけ手を伸ばしたら、その先になにが見えたのだろう」 (s036:p0094) as N "entertain[ing] reciprocal possibility". The immediate frame (p0093) is about knowledge: 「焼塩という人間のほんの一部にしか過ぎなかった」. P does give the rival, but the headline should be HYPOTHESIS, not INFERENCE.
- **S-028 (R-V05).** "Endorsement" by 澄んだ瞳; see the verdict table.
- **S-007.** It calls N's self-critical register "new in degree" with no located earlier-volume comparison. That is an unlocated growth claim; mark it HYPOTHESIS.
- **S-031.** The 亀さん ↔ N mapping is kept as HYPOTHESIS, which is correct. Its support from the turtle-feed scene is thin.
- **Narrator-label-as-fact.** Both records mostly avoid this. Residual cases:
  - P's "Km's movement … siding openly" rests on Km's own words. Fine.
  - "Y as 倉田's informant" is N's inference presented as fact in P and NSO (R-V17).
  - P §5 uses 「小鞠、強くなったな」 (s032:p0260) as growth evidence. That is N's appraisal (NARRATOR_PRESENTATION), not an observation.
- **Romantic weighting.** P §6 and S §7 keep R/NR readings balanced. P's food-sharing "calibrated register of intimacy" (CL-005) is labelled INFERENCE with a rival. Acceptable.

### 5.2 Omissions

- **Trait vs state.** Both records build Yk's self-restricting pattern from three outsider reports plus the stair speech. Neither uses Yk's *own, earlier, unprompted* statement of the same disposition at the shrine: 「あたしの願いが叶ったら、その分誰かの願いが消えちゃう気がして」 / 「だからあたしは──願わない」 (s014:p0276–0278). P files this only as ordinary life. It is the strongest trait-level evidence in the volume and it predates the 帰宅部 reveal (R-001).
- **Missed counter-evidence on Yk→N.** Per Y, Yk asked to be left alone with N in the infirmary: 「檸檬ちゃんに頼まれて二人にしたけどさ」 (s036:p0087). This contradicts Yk's feigned 「さあ、どっかいっちゃった。あたしたちを二人きりにしてくれたんじゃない？」 (s034:p0039). It is an OTHER_REPORT and bears on how deliberate the hair line was (R-002). Neither record has it.
- **Ordinary life.** Omitted items: Km's Tm-pass tears (C1); Y's early coaching and her boredom (C3); Ti's phone and photo; the Ti–Tk acquaintance; Ko's role as adviser and her presence at the race (P notes the race presence only in NSO); the Hb–桜井 cousin household detail is present in S only.
- **Characters.** 寺井's request that set up the Tk–Yk talk (R-011); Nagi's single line 「姉さん、友達来てるよ」 framed as a cold observer (s023:p0860–0862), which both mention only as an address form.

### 5.3 NEUTRAL_STATE_OUT errors and leakage

Errors to correct:
1. Yk "lives near Km". She lives near **N** (R-V12).
2. "Thu 4 Mar … council karaoke". The karaoke was earlier; Thursday has only the video (s020:p0602).
3. §4 graduation 部誌 lists Km 『或る面白い女』 **and** "a Km 太宰 piece (s036:p0156–0157)" (R-V33). 『或る面白い女』 is itself a 太宰–三島 story (s020:p0424, p0510–0518), and Tk's 「また太宰の逆カプ書いてない？」 most economically refers to it. The double entry is unsupported; merge it, marked INFERENCE.
4. "Y was 倉田's informant" should read "per N's inference (s023:p0214)" (R-V17).
5. The BW 31 Mar departure entry should be recast as a parse ambiguity (R-V10).
6. Sk's cooking remark: locator is s030:p0141.
7. "N does not know that the father bought the clothes, not Kj". Recast as: N does not know the clothes were bought **for him** at Kj's urging (R-V19).
8. "Y does not know what N and Yk said in the infirmary". Qualify: Y knows the 中距離 decision from N's phone call (s036:p0083), and per Y the privacy was Yk's request (p0087).

Leakage of interpretation into the "facts only" state:
- Mostly avoided.
- "Kj believes N and Yk are a couple" should carry the s026 qualification (R-V11).
- 「温×虎」 "referent UNRESOLVED" could note the s028:p0193 cue.
- No later-volume material detected.

---

## 6. Predictions: scoring, specificity, contamination

### 6.1 Entering predictions CA-PRED-U06-01…20 (P §13)

P's tally is 17 HIT (4 LI), 2 PARTIAL, 1 UNTESTED. I make two corrections:

- **07 → PARTIAL.** P's own basis text says "the second clause is PARTIAL" but the item is counted as HIT. Km's stammer occurs in logistic speech too (s032:p0256), which P concedes.
- **11 → HIT (weak, by entailment).** The prediction was conditional: if Yk's 進級 is stated, it is promotion. BW-V06:s001:p0050 says 「新２年生だけの文芸部」 while Yk is present as a member (p0073, p0138). s037:p0074 says 「４月から文芸部は２年生だけの部」. Both are explicit statements entailing her promotion. "UNTESTED" is too strict.

Re-checked and agreed:
- 05: 桜井 is non-club, s032:p0043.
- 09: the 美人局 episode, s020:p0339, and the Ay meeting.
- 19 PARTIAL: four principal speakers plus a coda.
- 20.

**Corrected tally: 17 HIT (4 LI, 1 weak-entailment), 3 PARTIAL, 0 UNTESTED, 0 MISS.**

P is candid that these are mostly continuity predictions and that the one risky question (which character V06 centres on) was withheld for contamination reasons. That is honest, but the hit rate carries little evidential weight.

### 6.2 Carried predictions CA-PRED-U05-23…40 (P §13)

P's tally is 11 HIT (3 LI), 1 HIT-with-counter, 1 PARTIAL, 4 MISS. I make three corrections:

- **U05-28 → MISS.** The unit is defined as V06 + BW-V06, and the falsifier was "any vocative 部長". 「あ、開けろ、部長」 (BW-V06:s001:p0139) falsifies it. A "main-text HIT" is not available unless the prediction had been scoped to the main text, and it was not.
- **U05-31 → PARTIAL.** The outcome is entailed but never stated as 進級 or 補習 (see 6.1, item 11). Scoring 11 as satisfied and 31 as a flat MISS would be inconsistent. I treat 11 (a conditional on promotion) as met and 31 (which asked for the 補習/進級 outcome itself) as only partly met.
- **U05-39 → MISS.** No 女子扱い grievance is voiced. Y's 「文芸部の女子力」 cookie line (s023:p0668) is self-mockery, which the narration deflates (「女子力どこいった」). In s025:p0054–0065 the narration marks N *failing* to read Y's bid, which is the opposite of the predicted marking.

**Corrected tally (17 items): 11 HIT (3 LI), 1 PARTIAL, 5 MISS (U05-40 an expected MISS).**

### 6.3 U07 predictions (P §10: CA-PRED-U06-21…37)

**Specificity.**
- 21, 26, 31 and 37 are near-certain continuity items (21 especially, since V06 ends in April). They should be flagged LI so they do not inflate later hit rates.
- 23, 24, 27, 29, 34 and 35 are specific and falsifiable. They are good.

**Scope.** 25 (Km vocative) should state whether a BW-V07 counts, given the U05-28 outcome.

**Planted but unpredicted.** V06 plants **クラス替え** explicitly (s028:p0076–0100: Y's rumour that couples are split, N's 「俺もクラス替えなんだな」). Nothing in §10 tests whether the 2年 class assignment is stated. I note the gap without predicting an outcome.

**Contamination.** I find no prediction that depends on later-volume knowledge.
- P's ⚠ on 22 (新歓) is appropriately cautious; s037 plants it heavily, so the prediction is text-grounded.
- The omission of any new-member prediction is the right call.
- I did not detect any outcome stated with suspicious specificity.

---

## 7. New observations (reviewer)

- **CA-CL-U06-R-001 (SELF_REPORT; trait).** Yk's shrine rationale, s014:p0273–0278, given before any 帰宅部 disclosure: 「あたしの願いが叶ったら、その分誰かの願いが消えちゃう気がして」. It is the same zero-sum self-restriction as the stair reasons (s020:p1015–1017, p1029). It moves CL-003 from OTHER_REPORT ×3 to OTHER_REPORT ×3 plus independent SELF_REPORT, and supports *disposition* over *new development*.
- **CA-CL-U06-R-002 (OTHER_REPORT vs SELF_PRESENTATION).** Y says Yk asked for the infirmary privacy: 「檸檬ちゃんに頼まれて二人にしたけどさ」 (s036:p0087). Yk had implied the others left on their own initiative (s034:p0039). Yk therefore sought the private conversation in which the hair line occurs. This bears on Yk→N without settling it: rival readings are a wish for a private debrief about quitting and the infirmary visit, or a wish to discuss Ay.
- **CA-CL-U06-R-003 (OBSERVATION).** Kj's belief changes across the volume:
  - "結ばれた" (s020:p0547);
  - "続ける" (s023:p0535);
  - "心を決めた … 彼女ができたら" (s026:p0019, p0023), with no name given.

  Her stance moves from an asserted relationship to an anticipated one. Rival: the comic escalation needs a pre-girlfriend step for the "aunt → mama" ladder.
- **CA-CL-U06-R-004 (INFERENCE; UNRESOLVED-narrowed).** 温×虎 most probably pairs N with 放虎原 (会長). Basis: the shared kanji, and Ti's 「会長との並びは温水さんが左」 (s028:p0193) in pairing-order vocabulary, with N's own 「左」 gloss at s020:p0678. N's 「（♂）」 is his assumption. Weakened if: a male 虎-named character were tied to Ti's fandom.
- **CA-CL-U06-R-005 (OBSERVATION).** Km brings the news of Tm's pass to N first, in tears, grabbing his 上着の裾 (s023:p0303–0331). The 裾-grab recurs at s036:p0198 and p0228. It is a non-verbal channel from Km to N that works alongside her stammered speech. Its romantic or non-romantic valence is open; in s023 it is a joy-and-relief gesture about Tm.
- **CA-CL-U06-R-006 (OBSERVATION).** Yk's withdrawal is shown through LINE: 既読 4 of 5 (s023:p0347–0351). It is low-drama, but it is the only on-page measure of her club absence besides narration.
- **CA-CL-U06-R-007 (OBSERVATION).** Y coached N's first weekend runs and then quit out of boredom (s023:p0341–0344, p0359). This adds to the record of Y's mobility (P CL-019) through ordinary help.
- **CA-CL-U06-R-008 (OBSERVATION).** The Ti↔Tk acquaintance (s021:p0010–0012; s020:p0910) and Tk's remorse about her council period (s021:p0008). This adds context to Ti's approach to N about Tk (s020:p0662).
- **CA-CL-U06-R-009 (INFERENCE; calendar).** The weekday anchors fit a 2021 calendar: Sun 28 Feb, Fri 5 Mar, Sun 14 Mar, Sat 27 Mar (s032:p0246). The epilogue's 「４月最初の平日。短い春休みも終盤」 (s037:p0001) is therefore probably Thu 1 Apr, the same day as BW-V06 (BW-V06:s001:p0020 「今日は４月１日」), which is also in the club room. The two are not contradictory: the BW is morning, and the epilogue's time of day is not stated. Weakened if: an explicit date for s037 differs.
- **CA-CL-U06-R-010 (NARRATOR_PRESENTATION).** The finish narration (s032:p0328) has Yk pass him 「ほぼ同時に」, and N later discounts the win to Tm: 「ハンデ付きですから。お情けですよ」 (s036:p0124). N's narration states the win but minimises it publicly. This matters for any "N's growth" claim built on the race.
- **CA-CL-U06-R-011 (OBSERVATION).** Tk's talk with Yk is framed as 「お礼を上乗せ」 to 寺井 for 「うちのお姫様の件」 (s020:p0816–0827). Her advice is partly delivered on the track club's behalf, and its effect is that Yk thanks the track seniors (s020:p0993). This corrects any reading of the Tk–Yk scene as purely about N.
- **CA-CL-U06-R-012 (OBSERVATION).** Ti hides a festival photo of N by binning her own phone (s020:p0623–0676). Ti→N interest is mediated by fandom framing (「現実と区別はついてますので！」). R and NR both stay open; NR is favoured by her own frame.
- **CA-CL-U06-R-013 (SELF_REPORT).** Before the race Yk says 「ここまできたら、手は抜かないからね」 (s032:p0270). This is a second self-report bearing on P CL-032.
- **CA-CL-U06-R-014 (INFERENCE).** 『或る面白い女』 (太宰/三島) is most probably the 「太宰の逆カプ」 Tk detects in the zine (s036:p0156). Km's manuscript 「とっくにできた」 (s020:p0375) is reproduced directly after that line. There is one Km piece, not two (NSO error 3).

---

## 8. Additional verdict rows and counts

| ID | Claim | Verdict |
|---|---|---|
| R-V27 | P plate 00015 scene = "cooking" | REVISE (washing up; clothing discrepancy confirmed) |
| R-V28 | S plate 00009 "hands at N's" | REJECT |
| R-V29 | P plate 00016 "neck and neck" | REVISE (N slightly ahead in the drawing; still not evidence) |
| R-V30 | S: Ti "ships 温×虎 in BL terms (s028:p0193)" | REVISE (p0193 points to 会長) |
| R-V31 | P: 温×虎 referent wholly UNRESOLVED | UNRESOLVED (narrowed: best inference 放虎原; R-004) |
| R-V32 | P CL-011 counterfactual = reciprocal possibility | REVISE (HYPOTHESIS; the frame is about knowledge) |
| R-V33 | NSO: two Km pieces in the zine | REVISE (merge; R-014) |
| R-V34 | Referent of the mother's 「君のことなのかな」 (P open; S romantic cue) | UNRESOLVED |
| R-V35 | P scoring of U05-28 as HIT (main text) | REVISE → MISS |

**Counts (R-V01–R-V35): CONFIRMED 11 · REVISE 19 · REJECT 3 · UNRESOLVED 2.**

**Top corrections, in order of downstream impact:**
1. Yk lives near N, not Km (P and NSO).
2. The race result *is* narrated (S).
3. The BW departure "conflict" is most likely a misparse of 昨夜 (P and NSO).
4. Kj's couple-belief becomes conditional in s026.
5. Ti's p0652 is about Tk.
6. The 浮気者 drink detail (S).
7. The U05-28 and U05-39 scoring, and 07 and 11.
8. The 温×虎 referent narrowed to 放虎原.
9. Omitted: Yk's shrine rationale (R-001) and the infirmary privacy request (R-002).
