# CA U07 (V07 + BW-V07) — Independent critical review

Role: independent critical reviewer of Crew A U07 PRINCIPAL_RECORD (P) and SPECIALIST_RECORD (S), plus NEUTRAL_STATE_OUT (NSO). New reviewer observations: CA-CL-U07-R-NNN. Verdicts: CONFIRMED / REVISE / REJECT / UNRESOLVED. Glosses are my rendering.

## 0. Identity, exposure, coverage

**Model.** Claude, Opus 5.5 (model ID `claude-opus-5-5`), Anthropic, running as a Claude Code subagent in the reviewer role.

**Exposure statement (written before opening any V07 source file).** My training data gives me general familiarity with 負けヒロインが多すぎる！: the light-novel series by 雨森たきび, the 2024 TV anime, the premise (a self-styled background-character first-person narrator, 温水和彦, among "losing heroines" 八奈見・焼塩・小鞠 in a literary club), the principal early cast, and fandom-level shipping discourse. I have vague, unreliable impressions that later volumes add club members and school events. I do not hold reliable specific memory of Volume 7's plot. Latent impressions are not used as evidence; any recognition event during reading is recorded below.

**Files opened (barrier-compliant).** PARTICIPANT_BRIEF.md; U07 PRINCIPAL_RECORD, SPECIALIST_RECORD, NEUTRAL_STATE_OUT; reading copies and images of V07 / BW-V07; raw `01_extraction/V07` files for spot checks; for prediction checking `05_cumulative/NEUTRAL_STATE.md`, `05_cumulative/ANALYTIC_STATE.md`, and `04_units/U06_V06/UNIT_RECORD.md` (U01–U05 records only where noted). Nothing outside CA/; no web; no searches outside these unit directories.

**Coverage actually performed.**
- P (707 lines) and S (415 lines) read in full; NSO read in full.
- V07 text read for verification and sampling, not end to end. Stretches read in full: s011; s012:p0000–0374; s014:p0000–0070, p0130–0139; s015; s016:p0000–0175, p0186–0192, p0458–0525; s018:p0000–0200, p0264–0296; s020:p0000–0130; s023; s024:p0040–0095, p0116–0119, p0195–0228, p0240–0350, p0418–0472, p0536–0553, p0770–0800; s026:p0172–0232, p0286–0310, p0340–0352, p0440–0476, p0494–0545; s027; s028:p0090–0130, p0195–0245, p0300–0360; s030:p0000–0060; s032:p0060–0166; s034; s036; s038; s039:p0000–0215; s041. That is roughly 2,050 of about 4,500 V07 lines. BW-V07 was read in full (183 lines).
- Targeted greps over `02_reading/V07` and `02_reading/BW-V07` only: わたし, お義兄, お兄ちゃん, １─Ｅ/１─Ｆ, Ｅ組/Ｆ組, ２８歳, 甘夏, 部長」, あたし, LINE/メッセ, and N's 君 to Rico. A raw check of `01_extraction/V07/text/s012.txt` confirms 「１─Ｅ」.
- Images viewed with the Read tool (7): 00003, 00007, 00009, 00014, 00015, 00016, 00017. Not viewed: cover, 00001–00002, 00004–00006, 00008, 00010–00013, 00018–00029, and both BW images.
- Earlier UNIT_RECORDs U01–U06 were grepped only, to locate the source of Am's age "26". NEUTRAL_STATE and ANALYTIC_STATE §5.3 were read in the relevant parts.

**Recognition events.** None specific. My knowledge of V07's plot comes only from the files above. I recognised nothing about 白玉リコ beyond what the page gives.

## 1. Load-bearing claim audit

Scope: P = PRINCIPAL_RECORD, S = SPECIALIST_RECORD. Every locator below was checked against the reading copy (full line).

| RV | Claim (source) | Locator / anchor checked | Verdict | Note |
|---|---|---|---|---|
| RV-01 | Rico formally joins as the fifth member (P §5.1; NSO) | s039:p0022 「白玉リコは正式に文芸部に入部した」; p0211 「五人目の文芸部員」; 仮入部 s014:p0138 | CONFIRMED | — |
| RV-02 | 「待ちますよ…５年だって１０年だって」 recasts the arc as deferral (P §2, H1; S §3.12) | s034:p0050 「……待ちますよ、私」; p0052 「この先５年だって１０年だって、隠し通してみせます」 | CONFIRMED, with additions | The vow is 隠し通す ("keep hidden"), made in reply to N's provocation (p0031–0039). Neither record cites N's own summary at s038:p0033: 「田中先生への恋心を隠したまま、よい子の義妹でいることを決めた」. That sentence is NARR and puts concealment ahead of waiting. The bouquet drops at p0049, just before the vow (OBS) |
| RV-03 | 「２週間の仮廃部」 is caused by Km's intrusion (P CA-EV-005 and §5.3 "direct cause"; NSO §3) | s039:p0005; p0007–0009 「小鞠のことを忘れていた…多少の騒ぎになったらしい」 | REVISE | The cause is N's attribution, marked as hearsay (らしい). N's own exit is omitted from his account, though the text shows it was public: he carried a bride out past the car park (s036:p0017–0018), she lost a shoe, and staff ran out (p0021–0024, 「この騒ぎ、さすがに無風とはいかない」). The venue accepted a 「サプライズ」 story; the Tsuwabuki teachers present did not (p0009). Status: NARRATOR_PRESENTATION, not fact |
| RV-04 | The bouquet is in みのり's hands, and what she knew is UNRESOLVED (P H3; S §6.3) | s039:p0156–0160 「どこまで？」 | CONFIRMED (status); REVISE (evidence base) | Both records omit s034:p0076–0077: staff find 『このコートとブーケ、誰の？』 and keep them as a 「忘れ物」. That gives a concrete route by which the bouquet reached the bride without any knowing act. The coat is Rico's (p0078), so the family could have identified her from it. Both records also miss s027:p0029: みのり knows of Rico's earlier 「あんな騒ぎ」, the break-in at the venue. Readings (a)–(c) all stay open, but (b)/(c) now have located support |
| RV-05 | Rico's address to 田中 shifts 先生→お兄ちゃん→お義兄さん (P §7.1; S-004) | s018:p0100–0102, p0148, p0150, p0155; s024:p0089; s039:p0146, p0168, p0172 | REVISE | (1) Chronologically, お兄ちゃん comes first: 「お兄ちゃんだったのに田中先生になっちゃって」 (s018:p0148). 先生 was adopted when みのり began saying 雄二さん. (2) Every form is a term of reference, used to N, みのり or others. There is no on-page vocative from Rico to 田中; in the chapel scene he does not even see her (s032:p0006). (3) お義兄さん is first something she dreads, 「じきにお義兄さんって呼ばなくちゃいけなくて」 (s018:p0150), then a goal (s024:p0089), then in use (s039:p0146). At s039:p0168 she applies it retroactively to a childhood memory. (4) お兄ちゃん is her private term for him with N (s020:p0209; s034:p0033), and あの人 appears as well (s018:p0091, p0098, p0144). S's statement of the history is the more accurate of the two |
| RV-06 | Rico's flirting with N is plan-tied; the kiss offer is the exception (S §6.4; P §6) | s016:p0465→p0483–0511; s024:p0258–0267; s036:p0063–0065; s038:p0005–0020 | CONFIRMED, with one REVISE | The mall and bike-park moves serve the staged reveal and the binding of an accomplice. The kiss offer is private and comes after the plan's goal is met. S says the kiss offer is "the one she frames as a test". That should be revised: Rico never frames it as a test. The narration gives her 拍子抜けした表情 (p0009) and 「意気地なし」 (p0020), and it is *N* who relabels it 後輩ジョーク (p0014) and 気まぐれ (p0123). The epilogue lines are not audience-free either: Rico 「そちら[佳樹]にチラリと視線を送ってから」 whispers (s039:p0148). That supports P's NR(d), positioning against Kj |
| RV-07 | Km uses the vocative 部長, a change in main text (P CA-EV-002) | s024:p0056 「は、はやくしろ、部長」; p0057 「こいつら、こんな時だけ部長扱い」 | CONFIRMED | N's comment covers both girls: Y's 部長さん comes in p0055. This is a paired, teasing use, not a register shift |
| RV-08 | 佳樹–朝雲 alliance (P U06-28; S §1) | s024:p0302–0304 「アシスタントの温水佳樹です」; p0779–0780 「最近、とてもよくしてもらってます」 | CONFIRMED | Omitted counterweight: As apologises for involving a middle-schooler (s026:p0175 「中学生の佳樹さんを巻きこむべきではありませんでした」) |
| RV-09 | 佳樹–Rico rivalry over the "younger-sister slot" (P §6 Kj↔Rico; S §6.10) | s039:p0189–0195; s041:p0030–0043 | REVISE | The rivalry is CONFIRMED. The "sister slot" framing fits s039 (「お兄様の妹は佳樹だけ」), but in the SS Kj explicitly rejects Gon's sister/junior distinction: 「ヌクちゃんは妹で、その人は後輩だでね」 → 「そういう話じゃないんだよ。つまりね、あの人でいいなら佳樹でも──」 (p0039–0041). She opens the topic as 「お兄様のパートナーにはふさわしくない」 (p0015). In the SS, the overlap Kj names is partner-eligibility. S §3.6(c) captures this; P §6 and S §6.10 do not |
| RV-10 | 八奈見 denies dating N, s020:p0096–0100 (P §5.3) | p0096 「してないけど？　なんでそう思ったの？　私なんか悪いことした？」; p0100 「文芸部は恋愛禁止だし…クラゲみたいなもの」 | CONFIRMED (wording); REVISE (status, in P) | The denial sits inside Y's written 面談記録, which N then reads on a monitor (p0106). It is SELF in a document whose known reader is N, so it is partly a performance for N. S handles this; P quotes it as plain speech. The false 恋愛禁止 rule (S, against s016:p0111) is verified |
| RV-11 | Y → Rico moves "from suspicion (「泥棒猫」 s020:p0003)" (P §6) | s020:p0003 「泥棒猫に幼馴染をとられるなんて許しちゃダメだよ」 | REJECT | Y is crying *for* Rico, and the 泥棒猫 in her mouth is the sister. N reverses it at p0004 (「むしろ白玉さんが泥棒猫」). Y's suspicion is located instead at s012:p0271 and s014:p0016 |
| RV-12 | s020:p0001–0064 is a "club deliberation" (P E12) | s020:p0002 ちゃぶ台; p0010–0011, p0053–0055 (佳樹 present) | REVISE | This is the continuation of the home interrogation (s018:p0182–0296) at N's house, with Kj present. It is not a club meeting. Also, N's 「俺もそれが言いたかった」 after Km's defence is flagged as a lie (p0039–0041, 「もちろんウソだが」). The initiative is Km's |
| RV-13 | The s023 Intermission shows Rico "guileless" about Y's diet (P §5.1) | s023:p0011, p0035, p0045 | REVISE | The non-N narration marks a persona switch (「表情をいつもの笑顔に切りかえる」 p0011) and hedges her innocence (「無邪気な表情で」 p0035; 「その反応に気付いていないのか」 p0045). The status is UNRESOLVED, not counter-evidence to calculation. BW's narration likewise says 「無邪気を装い」 (BW:p0104) |
| RV-14 | Rico's register collapses into わたし, the only hiragana わたし in V07 (P §7.2; S-003) | s018:p0160 (a full-volume grep returns one hit) | CONFIRMED | The same line also has kanji 私 (「私……私を……」). The regression is mixed, not total |
| RV-15 | Rico's class 1-E vs 1-F (P; S-016) | s012:p0209 「私、１─Ｅの白玉リコです」 (raw identical); 1-F at s014:p0009, p0012, s015:p0002, s039:p0000, p0210 | CONFIRMED as text; see §2 | — |
| RV-16 | Am is 28 here vs 26 in NS (P; NSO) | s027:p0022 「甘夏古奈美、２８歳」 | CONFIRMED as text; see §2 | — |
| RV-17 | N uses 君 to Rico only at the confrontation (S-001) | grep: s034:p0039, p0053 only | CONFIRMED | — |
| RV-18 | Tanaka does not perceive Rico's feeling (S §6.2, NARR, untested; P "鈍感") | s024:p0538–0549 | CONFIRMED as NARR; REVISE (counter-evidence) | Neither record notes 「田中先生は言い聞かせるように呟く」 (p0539) after 「君みたいな子がリコちゃんの彼氏でよかった」. "Saying it as if to persuade himself" is open to a rival reading of partial awareness or relief. N's 「気付いていない」 (p0549) is N's appraisal |
| RV-19 | 甘夏 tells みのり that N 「田中先生に雰囲気が似てる」 (S §3.13); "the adults' view that Rico chose a boy like 雄二" (P §2) | s027:p0041–0043 | REVISE | p0041 has no speaker tag (「苦しまぎれにつけ足したひと言」). Am is the likely speaker by register (あー…かな, cf. p0037), so this is INF. p0043 is みのり restating it. P conflates the two into an "adults' view" |
| RV-20 | Matching pajamas "bought by Kj" (S §5) | s024:p0792 「おそろいのパジャマを買ってもらったんです」 | REVISE (minor) | They were bought *for* her; the buyer is unnamed |
| RV-21 | S locators "s011:pNNNN" for the food-court, sewing, 亀最中 and 旧犬 material | s011 has only p0000–0043 | REVISE (systemic) | 13 S citations (s011:p0082, p0093, p0168, p0174, p0192, p0233, p0238, p0239×2, p0251–0277, p0256, p0260, p0262, p0276) belong to **s012**. The content matches s012 at the same p-numbers. A section-index slip; the quotes themselves are accurate |
| RV-22 | BW-V07: third-person narration "independently endorses" the "calculated" reading of Rico (P §12) | BW:p0054 「いつもの基本モードの笑顔」, p0066 「完璧な笑み」, p0104 「無邪気を装い」 | REVISE (strength) | The BW narration marks *performance* at local moments. It is not independent of N's voice: its gag register imitates his (「そう、罪はない。成人マークも付いてないから…」 p0037; 「理屈ではない肌感覚」 p0118). It supports "performs innocence on occasion", not "すべて計算づく" |
| RV-23 | Km's KOMARI entry is "covert self-insertion" (S §9) / UNRESOLVED (P Q8) | BW:p0103, p0109, p0129–0135 | REVISE | Y herself proposed trying 「私と小鞠ちゃんの名前を順番に」 (p0109; 「私と小鞠ちゃんで１回ずつでしょ？」 p0103). Km carries out Y's plan, pre-empting Y while unobserved. What stays unexplained is the hiding and the phone (p0132–0135), not the choice of name. Romantic-hope readings should be weighted down |
| RV-24 | The SD-card password recalled in BW (P §4) | s018:p0274 「推し声優の誕生日」 vs BW:p0086 「前回も声優の名前だった」 | REVISE (minor) | Birthday vs name: a cross-text variance, or Y misremembering. Not noted |
| RV-25 | Ko's 「パートナー」 is "opaque" (P Q4; NSO carry) | s016:p0031–0038 | REVISE | The partner = みのり is a strong INF (Ko is みのり's friend, s012:p0135–0145; s027). The joke's sting is that the would-be 「同僚」 is Ko herself: N tags her 「田中先生の同僚はクスリと笑う」 (p0034) and she offers the mint. It is over-cautious to carry this as unresolved |

Counts (25 audited): CONFIRMED 8 (RV-01, 07, 08, 14, 15, 16, 17, plus RV-02 confirmed with additions); CONFIRMED-with-REVISE 4 (RV-04, 06, 10, 18); REVISE 12 (RV-03, 05, 09, 12, 13, 19–25); REJECT 1 (RV-11); UNRESOLVED as to underlying fact 2 (RV-15, RV-16; resolved in §2 as far as the barrier allows).

## 2. Flagged discrepancies

**2.1 Rico's class: 1-E vs 1-F.** The text reads 「私、１─Ｅの白玉リコです」 (s012:p0209), and `01_extraction/V07/text/s012.txt` is identical, so this is not an extraction defect or a misreading. Against it stand five 1-F placements:
- 「二人で１─Ｆに話を聞きに行った」 (s014:p0009);
- Km's 「１─Ｆの時間割」 (p0012);
- the non-N Intermission 「１─Ｆの教室では」 (s015:p0002), with Rico's empty seat;
- the epilogue title (s039:p0000);
- 「１年Ｆ組、白玉リコ」 (p0210).

The decisive in-world point, which neither record makes: **Y heard the 1-E self-introduction at the table (s012:p0209–0212) but went straight to 1-F to research her (s014:p0009), and nobody remarks on it.** A deliberate lie by Rico would have been exposed at once and would have no visible motive. At her own return Rico says only 「１年の白玉リコです」 (s014:p0138).

Verdict: **probable source defect (authorial/editorial E/F slip)**, not an in-world inconsistency. It stays formally UNRESOLVED only because no correction appears in the text. (CA-CL-U07-R-001)

**2.2 甘夏's age: 28 vs 26.**
- 「甘夏古奈美、２８歳」 (s027:p0022) is verified. It is a third-person narrator tag in the Intermission, not a self-report.
- The entering NEUTRAL_STATE gives "26" with **no locator**. A grep of U01–U06 UNIT_RECORDs and ANALYTIC_STATE finds no located source for it either (the only age-related Am items are 「３０歳前後」 as a marriage condition, U03, and V05's 「１４歳……あと４年か」 about 橘).

So the comparison is between a located V07 statement and an unlocated carried value. If the 26 came from V01 (autumn of year 1) and both values are accurate, a rise to 28 by May of year 2 would be impossible. That would make it an authorial inconsistency, or an in-world one if the earlier 26 was Am's own (possibly shaved) self-report.

Internal V07 consistency is neutral:
- Ti's dossier calls 田中 「甘夏先生や小抜先生より少し年上」 (s012:p0315), and 田中 turns 30 (s018:p0076). That fits 28, and fits 26 loosely.
- みのり (≈25) is Am's university 後輩 (s012:p0143–0144). That fits either value.

Verdict: **not a V07 misreading. The baseline is the weak point.** UNRESOLVED until the 26 is located in V01–V06; the NS/NSO entry should say "26 (unlocated in NS)". (CA-CL-U07-R-002)

**2.3 BW-V07 narrative form.** CONFIRMED: third person, with N absent.
- The narration names 「温水和彦の私室」 (BW:p0010) and refers to the girls by surname (白玉, 八奈見, 小鞠, 焼塩).
- N appears only as a referent, of the password and of the insults.
- Four girls are present, Yk entering at p0121.

One qualification to both records: the third-person narrator often adopts N-style tsukkomi (「そう、罪はない。成人マークも付いてないから、高校生が読んでも問題はないのだ」 p0037; 「理屈ではない肌感覚」 p0118). The V07 Intermissions behave the same way: s023:p0001 opens with N's honorific 「白玉さんのお勤め明け」 before switching to bare 白玉. "Third person" therefore does not mean a neutral or independent voice, which matters for RV-22. P's scoring of PRED-U07-22 as a MISS is correct. (CA-CL-U07-R-003)

## 3. Off-list sampling

The stretches below were selected after mapping both records' citations. A stretch qualifies only if no citation range of 12 lines or fewer falls within 2 lines of it, and the selection was then adjusted by reading. Total: about 450 lines.

| # | Stretch | Lines | Type | Findings |
|---|---|---|---|---|
| A | s012:p0048–0099 (club room, 亀最中, Ko's summons) | 52 | low-drama | N–Km "陰キャ" solidarity is staged as a shared identity: 「俺と小鞠は顔を見合わせて、ヤレヤレと肩をすくめる」 (p0064); Km's 「アレを出したら、どうだ」 shows she knew of N's hidden sweets (p0068); the joint 「「?!」」 at the 廃部 thought (p0095). This is first-class ordinary-life evidence of N↔Km complicity that neither record uses. Y here is the reasonable one (「八奈見にしては筋が通っている」 p0098) |
| B | s012:p0001–0030 (HR) | 30 | low-drama | N's 「なんとなく物足りなさを感じる」 at being in a different class from Yk (p0027–0028). The same lexeme recurs for Km's new competence (s024:p0440), so N's 物足りなさ tracks loss of a habitual role for both girls. P and S cite only the Km instance. (R-004) |
| C | s015 entire (third person) | 38 | third-person | The 1-F gossip: 「男関係って話でしょ。相手が先生ってウワサもあるって」 (p0008). This is a third candidate source for Ti's 「女子生徒と、なにか問題を起こした」 rumour (s012:p0325), alongside S's みのり-era rumour (s018:p0080) and P's past-文芸部 reading. The rumour could be *current*, about Rico. The non-N narrator also judges the class: 「実際の彼女のことをなにも知らない」 (p0025). (R-005) |
| D | s023 entire (third person) | 61 | third-person | Rico, unprompted: 「ひょっとして八奈見先輩と私、似てるのかなって」 (p0014). This mirrors Y's later 「一年前の私を見てるみたい」 (s026:p0292), so the Y↔Rico identification runs both ways, and Rico voices it first. Neither record notes it. Also see RV-13 on the narration's hedges. (R-006) |
| E | s026:p0172–0232 (plan meeting, rehearsals) | 61 | low-drama | As's apology over Kj (p0175); Hb's 「しっかりお兄様をしている」 (p0179); the body-double chosen by As's photo morphing; Rico's 2kg gain in tears (p0223–0227). Also: 「当日は、チャペルで初めてドレス姿を見るって演出」 (p0222). The groom has not yet seen the bride in her dress, so the stolen photo would beat her to it. That sharpens Rico's "first" motive (s024:p0089) |
| F | s026:p0440–0476 (キリノキ room, hedge hole) | 37 | low-drama | Y's 「名前に私と同じ『菜』の字」 (p0442); scavenging dropped sweets (p0445); As and Rico come back with leaves in their hair after "finding" the hole (p0472). Confirms S's reading of the hole as As's fiction |
| G | s028:p0195–0245 (N cross-dressed) | 51 | low-drama, gendered comedy | Y's skirt fits N loosely, and Y's murderous look (p0221–0227). Sk on the Adam's apple. Y: 「草介と違って、ぜんぜん小さいや」 (p0245), a casual 草介 reference that shows the name is now joke-available. This supports Y's 「後悔なんてしてない」 (s026:p0302) as at least performable |
| H | s032:p0082–0115 (N searching the venue) | 34 | ordinary | **甘夏 and 小抜 are guests at the wedding**: 「のり玉ちゃん可愛かったなぁ」 (p0097–0104), with Am's 「やっぱマンション買っときゃよかった」 echoing s027:p0047. Neither record nor NSO mentions this. It bears directly on 「その場にいたツワブキの先生」 (s039:p0009) and on Ko's 「関係者」 leverage (p0041), and it partly answers P's Open Q12. (R-007) |
| I | s034:p0061–0095 (escape over the balcony) | 35 | action | The staff's 「このコートとブーケ」 (RV-04). Y's stuck-signal clicker logic (p0063–0065) |
| J | s012:p0300–0374 (Ti's dossier) | 75 | partly cited | Ti is in 2-F, which is **田中's own homeroom** (p0295 + p0306; 「うちのクラスでも悪い評判は聞きません」 p0317). N's spoken excuse 「Ｆ組だし」 (p0365) is therefore more than a non sequitur. Not noted by either record. (R-008) |

Sampling verdict: about 450 lines, including two third-person sections and four low-drama stretches. No contradiction of a headline claim was found. Four substantive omissions were found (A/B, C, D, H) and one relevant locator link (J).

## 4. Illustrations (7 viewed)

| Img | My observation | P / S claim | Verdict |
|---|---|---|---|
| 00007 | Character page with 18 entries: Rico 「高校1年生。あざと可愛い後輩」; 甘夏 「2-Cの担任。ちっちゃ可愛い世界史教師」, no age; 袴田草介 absent; sidebar reads "Too Many Loosing Heroins!" | P: 18 entries, misspelling; S: あざと可愛い shared frame | CONFIRMED. Note: no age for Am on the page, so the paratext cannot settle §2.2 |
| 00009 | N in an "N" hoodie, deadpan; Rico clutching his arm, eyes wide and mouth open; white collared blouse with dark pinafore skirt and waist bow | P: "plain pinafore — discrepancy" with 花柄のツートーンワンピ; S: startled tone | REVISE (P). The outfit *is* two-tone. Only the floral print is missing, as in line-art. The colour plate 00003 draws the same outfit, so the illustrator's rendering is consistent. S's tone point is CONFIRMED: prose has her pull him in 「強引に」 (s016:p0510) |
| 00003 | Rico in the same blouse and pinafore, holding a glass with a coffee drink; an orange short-haired tabby on a ledge beside her, not on her lap | P: blouse/pinafore + tabby; S: cat breed and position differ from the サビ猫 on her lap (s018:p0097) | CONFIRMED (S's minor discrepancy) |
| 00014 | Rico in an off-shoulder lace dress with a large rose bouquet; groom cropped at the neck, three-piece suit with a necktie; trees seen through a frame | P: roses vs small white artificial flowers (s026:p0498), long skirt vs thigh-length front (s026:p0347); S: tuxedo (s030:p0012) vs suit | CONFIRMED. The skirt hem is cropped out, but the visible fabric runs past where a thigh-length front would end. All three discrepancies stand as minor |
| 00015 | N in a KIRINOKI-crest blazer giving a thumbs-up, sweating; a long-haired girl with stacked bows glaring, no mask | P: Y without the blue mask (s032:p0122) | CONFIRMED. The plate's moment is s032:p0164 (thumbs-up), after she put the mask on (p0122) |
| 00016 | A short-haired girl with a small top-knot, stacked bows, blazer, arms up, spiral eye, screaming | P: Km's cat outburst | CONFIRMED (identification is INF, from s036:p0000) |
| 00017 | Rico close-up, blush, closed-mouth smile, bead of sweat, butterfly-lace off-shoulder dress, window lattice | P/S: kiss-offer plate; no warrant for motive | CONFIRMED. **Unnoted tone discrepancy**: the prose gives 「予想に反してやけに真面目な顔になる」 (s036:p0063) just before the offer, while the plate shows a soft, coy smile. The illustration supplies the "teasing" reading the prose withholds (R-009) |

## 5. Principal–specialist disagreements

1. **Kiss offer: test or not** (S §3.13/§6.4 vs P §6). Adjudicated, RV-06. Nothing in the text frames it as a test. The joke label is N's.
2. **Rico's calculation.** P leans on N's 計算づく plus BW, and cites s023 as counter-evidence. S lists counterexamples both ways. Adjudicated in S's favour, with RV-13 and RV-22: both non-N narrations mark *performance* locally and leave sincerity open. "すべて計算づく" (s039:p0140) is N's face-saving verdict.
3. **Outfit discrepancy in 00009/00003.** P calls it a discrepancy; S calls it minor. S is right (§4).
4. **Y's s020 denial.** P treats it as plain speech; S as written-genre SELF. S is right (RV-10).
5. **H1 resolution vs deferral.** P: (b)/(c) outweigh (a). S: お義兄さん suggests acceptance (HYP), cut against by 待ちますよ. **OPEN**. Add s038:p0033 (NARR: concealment as a decision) and s039:p0162 「この先、手ごわそうです」. Weighing them, "concealed persistence under a settled public role" fits all four data points better than either "acceptance" or "deferred pursuit".
6. **Kj↔Rico slot.** P: sister slot. S: sister slot in §6.10, partner-eligibility in §3.6(c). Adjudicated for S §3.6 (RV-09).
7. **Km's KOMARI.** P: UNRESOLVED. S: embarrassment-laden hope (HYP). Neither noted that Y proposed the name order (RV-23). This lowers S's HYP; **OPEN** on why she hid.
8. **Sk's eye colour in 00002** (P: discrepancy; S: consistent). **OPEN**: I did not view 00002.

## 6. Overreach and omission

**Overreach.**
- *Narrator-label-as-fact.*
  - P's "cause of the 仮廃部" (RV-03);
  - P's "Tanaka unaware" (RV-18);
  - the BW "independent endorsement" (RV-22);
  - NSO §3's 「because of Km's intrusion」 carries the same error into the neutral state.
- *Romantic over-reading.* Mostly avoided. Two exceptions:
  - S's Km→N list (§6.8) includes BW's KOMARI as a romantic datum, but the entry followed Y's own proposal (RV-23);
  - S §6.6 uses 新菜's 「がんばってねー」 as Rom-adjacent. 新菜's cheer is unanchored, and its object could equally be the diet or the stage role.
- *Trait vs state.* P's "New in V07: open initiative and planning under risk" for N (§5.3) needs a baseline. N's V06 race preparation (NS §3) already shows planned risk-taking. "Extension", as P's CL-008 itself says, is right; "new" is not.
- *Unlocated growth claim.* Km's hair 「新学期当時は逆立っていた」 (s012:p0025) is N's metaphor for adjustment to a new class, which P presents correctly. But the claim that Km "intervenes physically… extends to public, high-risk action" (P CL-010) should also cite s012:p0064–0068 and the library exchange (s024:p0437) as the graded baseline.

**Omissions.**
1. Am and Ko at the wedding (R-007).
2. The staff route of the bouquet and the coat (RV-04).
3. Ti in 田中's homeroom (R-008).
4. Rico→Y 「似てる」 (R-006).
5. N's 物足りなさ about Yk (R-004).
6. The 1-F 「相手が先生」 rumour (R-005).
7. 田中's 言い聞かせるように (RV-18).
8. s038:p0033 (RV-02).
9. 00017's tone (R-009).
10. Ordinary-life N↔Km complicity (sample A).
- Missing characters: none major. Hm is present in class (s012:p0024) but gets no observation, though that is within expectations.

**NEUTRAL_STATE_OUT errors and leakage.**
- (a) §3: 「because of Km's intrusion」 should read "attributed by N, as hearsay, to Km's intrusion".
- (b) §3: 「Y's dress zip is freed with butter」. It is **Rico's wedding dress**, which Y tried on (s038:p0046–0057). As written it misleads.
- (c) Hb's 「受験 this year (p0421)」 is per Rico (OTHER_REPORT).
- (d) Am 26 is carried without a locator (§2.2).
- (e) Omitted:
  - Am and Ko as wedding guests;
  - staff holding Rico's coat and bouquet;
  - みのり's knowledge of the earlier break-in (s027:p0029).
- (f) The Ko 「パートナー」 carry is over-cautious (RV-25).
- (g) 「States she has loved 田中 for 10+ years (s034:p0052)」. The sentence says she has *hidden* it for 10+ years. Love is implied, but the NS wording should follow the text.
- No interpretive leakage of the romantic kind was found. The Kj-infiltration INF is correctly flagged.

## 7. Predictions

**Specificity.**
- Twelve of P's 24 entering expectations restate carried U06 predictions almost verbatim:
  - U07-01≈U06-21, 02=38, 04≈22, 06=24, 07≈23, 08=32, 12=30, 16=37, 18≈26, 19=31, 21=34, 24=33.
  - The two tallies therefore double-count. The 44 scored items amount to about 32 independent tests.
- The discriminating entering hits all rest on planted material, as P itself admits: 02, 03, 04, 05, 08, 15, 20, 24. Nothing anticipated the volume's actual centre.
  - P's contamination screen explains why: it deliberately excluded new-character predictions.
  - That exclusion is commendable, not a defect.

**Contamination check.**
- No prediction encodes post-horizon content.
- U07-20 names "Tsuwabuki" for Kj's intentions. That is grounded in NS (Kj's 『臨時入構証』, the V05 見学会), not latent knowledge.
- P's U08 set (25–42) is likewise grounded. The ⚠ on 生徒会選挙 is properly anchored at s024:p0200.

**Rescoring, entering set (U07-01…24).**

| ID | P | Reviewer | Reason |
|---|---|---|---|
| 07 | HIT | HIT (reclassified LI) | Absence of two graduates is near-certain |
| 09 Kj focal/co-focal | HIT | **PARTIAL** | s015 tracks Kj externally only (p0033–0037, no interiority, identity INF). The SS is Gon-focal: 「これ以上はいけない」 and 「心を落ちつかせる」 are Gon's (s041:p0031, p0043). Kj is never the focaliser |
| 10 council–N paperwork/新歓 procedure | PARTIAL | **MISS** | Sa explaining the 廃部猶予 rule in class chat (s012:p0020) and Ti's informal dossier are not "dealing with N over club paperwork / 新歓 procedure". No such business occurs |
| 21 | HIT | HIT (reclassified LI) | Absence prediction |
| others | — | unchanged | Verified: 02 (s012:p0000), 03 (p0023–0024), 04 (s011), 05 (s012:p0017), 08, 11 (s024:p0200 meeting only), 15 (p0010–0013, p0024), 16 (s014:p0017; s018:p0283; s024:p0118), 17, 20 (s026:p0003), 22 MISS (BW verified), 23, 24. 06 PARTIAL is defensible, since 中距離 is never named and the result is only INF |

**Corrected entering tally: 20 HIT (9 low-information), 2 PARTIAL (06, 09), 2 MISS (10, 22).** P's was 21 / 2 / 1.

**Carried set (U06-21…40).** Every item was re-checked against the text:
- 25 MISS is verified (s024:p0056);
- 27 MISS is fair (the SS only lists Yk among hypothetical partners);
- 29 MISS is verified (V07's メッセ hits are from Ko, Hb and Y only; Ti appears in person);
- 24 PARTIAL is consistent with U07-06.

**Tally confirmed: 16 HIT, 1 PARTIAL, 3 MISS.** One correction: P's table marks only six items LI (21, 26, 31, 35, 37, 40), not seven as its summary says. I count eight low-information hits, adding 23 and 34 (absence predictions). Honest scoring is otherwise good. P correctly flags U06-25 as foreseeable, given BW-V06.

**Combined corrected: 36 HIT (17 low-information), 3 PARTIAL, 5 MISS** across 44 scored items, about 32 independent.

## 8. New reviewer observations

- **CA-CL-U07-R-001 (INFERENCE).** 1-E is most probably a source slip. Y heard 「１─Ｅ」 (s012:p0209) yet went to 1-F without comment (s014:p0009). A deliberate lie would lack both motive and consequence. Rival: an in-world misstatement Y silently corrected offstage. That rival is weakened by the absence of any remark.
- **CA-CL-U07-R-002 (OBSERVATION / UNRESOLVED).** Am's age 28 (s027:p0022) is a third-person narrator tag. The entering value 26 has no locator anywhere in CA cumulative files. The discrepancy is not established until the 26 is located.
- **CA-CL-U07-R-003 (OBSERVATION).** Both BW-V07 and the V07 Intermissions use an N-inflected narrator register (BW:p0037, p0118; s023:p0001 「白玉さん」). "Non-N third person" is a perspective claim, not a voice-independence claim.
- **CA-CL-U07-R-004 (OBSERVATION).** N feels 物足りなさ twice: at being in a different class from Yk (s012:p0028) and at Km managing without him (s024:p0440). Directed N→Yk and N→Km data, keyed to loss of a role, not to romance.
- **CA-CL-U07-R-005 (OTHER_REPORT).** 1-F gossip ties Rico's suspension to a teacher (「相手が先生ってウワサ」 s015:p0008). This is a candidate source for Ti's rumour (s012:p0325) that is current, not historical.
- **CA-CL-U07-R-006 (SELF_REPORT).** Rico: 「八奈見先輩と私、似てるのかな」 (s023:p0014), before Y's 「一年前の私を見てるみたい」 (s026:p0292). The Y↔Rico identification is mutual and begins on Rico's side.
- **CA-CL-U07-R-007 (OBSERVATION).** 甘夏 and 小抜 attend the wedding as guests (s032:p0097–0104). The 「ツワブキの先生」 who did not accept the サプライズ story (s039:p0009) plausibly include them or 田中 (INF). Ko's mitigation (p0041) is by someone who was present.
- **CA-CL-U07-R-008 (OBSERVATION).** Ti is in 田中's homeroom, 2-F (s012:p0295, p0306, p0317). This explains her access to the dossier.
- **CA-CL-U07-R-009 (OBSERVATION, illustration).** 00017's coy smile versus the prose's 「やけに真面目な顔」 (s036:p0063). The plate tilts the kiss offer towards tease, against the prose. Illustrations do not establish motive.
- **CA-CL-U07-R-010 (OBSERVATION).** The bouquet's path is textually: Rico drops it (s034:p0049) → the staff take the 「コートとブーケ」 as lost property (p0076–0077) → it is in みのり's hands (s039:p0158). Only the last step is unexplained. The coat, Rico's, is a second clue available to the family.
- **CA-CL-U07-R-011 (NARRATOR_PRESENTATION).** N's own resolution summary, 「恋心を隠したまま、よい子の義妹でいることを決めた」 (s038:p0033), plus the narrative "deferral" frame (p0107–0116), plus Rico's 「手ごわそう」 (s039:p0162): the best-fit description is concealed persistence within an accepted public kin role.
- **CA-CL-U07-R-012 (OBSERVATION).** 田中's 「君みたいな子がリコちゃんの彼氏でよかった」 is narrated 「言い聞かせるように」 (s024:p0538–0539). This is a textual hook for a rival to N's "he is unaware". UNRESOLVED.

## 9. Summary

- **Claim audit (25):** 8 CONFIRMED, 4 CONFIRMED-with-revision, 12 REVISE, 1 REJECT (RV-11, P's 泥棒猫 misattribution).
- **Systemic issue:** S has 13 locators labelled s011 that belong to s012.
- **Discrepancies:**
  - 1-E is a probable source slip;
  - Am's 28 is verified, but the 26 baseline is unlocated;
  - BW-V07 is confirmed third person with N absent, in an N-inflected voice.
- **Predictions corrected:** entering 20/2/2 (from 21/2/1); carried 16/1/3 confirmed; LI counts adjusted.
- **Top corrections:**
  - the 仮廃部 cause is N's hearsay attribution;
  - the bouquet's staff route and the coat;
  - Rico's 田中 terms are reference, not address, and in a different order;
  - Am and Ko were at the wedding;
  - the Kj–Rico "slot" in the SS is partner-eligibility;
  - Km's KOMARI followed Y's own proposal.
