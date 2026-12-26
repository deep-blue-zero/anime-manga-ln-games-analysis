# CA U03 (V03 + BW-V03) — Independent critical review

Reviewer for Crew A unit U03 (SUBSTANTIVE_ANALYSIS). Subjects of review: `PRINCIPAL_RECORD.md` (P), `SPECIALIST_RECORD.md` (S), `NEUTRAL_STATE_OUT.md` (NSO). New observations are numbered `CA-CL-U03-R-NNN`. Verdicts: CONFIRMED / REVISE / REJECT / UNRESOLVED.

## 0. Identity, exposure, barrier, coverage

**Model identity.** Claude Opus 5.5 (model ID `claude-opus-5-5`), running as a Claude Code subagent in the role of independent critical reviewer. Working date 2026-12-04. I am the same model family as the principal and the specialist. Shared blind spots are therefore possible, and my agreement with them is weaker evidence than agreement from an unrelated reader would be.

**Exposure statement (honest, general terms; written before opening any V03 text).** I probably have training-data familiarity with 負けヒロインが多すぎる！ at the level of franchise reception:
- the premise;
- the main cast's names and types;
- the existence of an anime and a manga;
- that volumes rotate their focal heroine.

For V03 specifically, I have a low-confidence association that it is the Komari volume and concerns literature-club succession around a school festival. I also have a faint, unreliable impression of how the club's leadership is arranged in later volumes, including which first-year holds which club post. Because that impression touches a contested point in this unit (who is 部長 at the end), I set it aside entirely. Every verdict below on the 部長 question rests on located V03 text only. I also have vague impressions that the student-council characters introduced here recur later. I did not use them. Nothing below is presented as a prediction on the basis of recall.

**Information barrier.** Opened:
- `PARTICIPANT_BRIEF.md`;
- `04_units/U03_V03/{PRINCIPAL_RECORD, SPECIALIST_RECORD, NEUTRAL_STATE_OUT}.md`;
- `02_reading/V03/*` and `02_reading/BW-V03/*`;
- images under `01_extraction/V03/images/` and `01_extraction/BW-V03/images/`;
- `01_extraction/V03/images.tsv`;
- for prediction and change checks: `05_cumulative/NEUTRAL_STATE.md` and `05_cumulative/ANALYTIC_STATE.md`, plus targeted reads of the U01/U02 UNIT_RECORDs.

No other unit's material, no repository, and no web were used. All searches were restricted to `02_reading/V03`, `02_reading/BW-V03` and the U03 unit files.

**Coverage.** Recorded in §7 at the end of the review, once the work was complete.

## 1. Load-bearing claim audit

Method. For each claim, the locator was opened in `02_reading/V03` or `BW-V03` and the anchor was checked against the line. The attribution (speaker, thinker or narrator, and the sender of each LINE message) was checked, then the status and the nearby context for counterevidence. P = principal, S = specialist, NSO = neutral state out.

### 1.1 Verdict table

| ID | claim (source) | verdict | basis (located) |
|---|---|---|---|
| RV-01 | 部長 / 部長会 sequence: Km practises a self-introduction as 部長; N blurts 「文芸部部長の温水和彦です」; Ti cites the 名簿; Hb waives; Km throws papers and a bottle; N reports; Km's 「頼むぞ──部長」 (P E25–E28, CL-015; S §3.11, S-008) | **CONFIRMED**, with additions | Every anchor verified at s035:p0148, p0538–0601, p0577, p0580, p0583, p0590–0594, p0600 and p0806. Both records miss two 部長 tokens. Y calls Km 「新部長」 at the start of the chapter (p0042). Km herself calls N 「新部長」 to Y (p0795) before her vocative 「部長」 at p0806. Yk follows: 「ぬっくんは部長なんだから」 (p0796). N then asks 「俺でいいのか？」 (p0799). S is right that formal registration is never shown (S-008: UNRESOLVED). P's §2 and NSO §4 state 「N (部長)」 without that caveat (§5.3 N5) |
| RV-02 | Three N interventions form a graded series: s023:p0109, then s035:p0175, then s035:p0577 (P §4.5) | **REVISE** | The p0175 offer begins 「……**やっぱり**、活動報告は俺がするよ」. It is the latest of a run of earlier offers in the same chapter: 「俺が代わりに出席してもいい」 (p0018), 「活動報告だけでも俺がする」 (p0025), 「今回だけ代理を立てても」 (p0029). Y's first 「そういうとこだよ、温水君」 (p0040) is aimed at exactly that proposal (p0039). Before the collapse N says 「何度も手伝うって言ったんですけど」 (s021:p0119). The record shows a recurrent substitution habit, not a three-step escalation. P's "graded series" over-structures it |
| RV-03 | The LINE exchange (Km's messages, then N's reply, withheld until Y reads it) turns out to be in the club group chat (P §2, §4.2; S §3.12–3.13, S-007) | **CONFIRMED** | Km starts it. A message 「小鞠からのメッセ」 arrives on N's phone (p0679), and the narration stresses 「目の前の小鞠から送られた」 (p0680). N replies in the same room (p0706–0708), and its text is withheld until p0786. Yk reveals the venue: 「ずっと文芸部のグループトークで話してるよ」 (p0750). Neither sender knew: N 「ひょっとして…知ってるのか？」 (p0748); Km 「ふぇっ?!」 and 「あたふたとスマホをいじる」 (p0751–0753). Y had read Km's side as well: 「トーク読んだけどさ」 (p0776). NSO's who-knows list omits that (§5) |
| RV-04 | Km's stammer disappears on LINE, so the medium, not the content, governs it (P CL-004 and CL-016; S-006) | **CONFIRMED** | The messages at p0681–0696 show no stammer. The spoken coda at p0699 is stammered (「ど、どうせ…こ、これ以上」). S adds that her spoken outbursts move to feminine endings (p0188, p0194, p0200); verified. P's rival reading (the unstammered 「私は、大丈夫」 at s033:p0127 as an emphasis marker) is fair. Note that p0125 just before it, 「あ、ありがと温水。で、でも」, is stammered |
| RV-05 | Third-person sections increase in V03 and supply what N does not know (P CL-002; S §2) | **REVISE** (count); disclosure claim CONFIRMED | V03 has three labelled Intermissions (s016, s028, s034), the same as V01 (three) and close to V02 (two labelled plus one unlabelled 3rd-person stretch, per the U01/U02 records). The increase exists only if the epilogue (s037) and the post-afterword piece (s039) are counted. P counts them, but the record should say the *Intermission* count is stable and that the growth lies in non-Intermission 3rd-person pieces. The disclosures were verified: Tk's proxy watching (hypothesis), Km's 悔しかった (s028:p0005–0006), Kj's photos and rival list (s034), Tk's April enrolment of N (s037:p0022–0024), Konuki's view of N (s039:p0031–0033) |
| RV-06 | The s016 「眼鏡さん」 is probably Tk and 「あの子」 is Km (P CL-003; S-010) | **CONFIRMED as HYPOTHESIS** | Both records keep it at hypothesis status. Added support (R-010): the one change the informant reports, 「昼休みは…なにか少し楽しそう」 (s016:p0019), matches the stair-landing lunches Km began to join (s035:p0655–0656). The informant's classroom report, 「教室で誰かと話しているのを見たことはなく」 (s016:p0013), matches Km's own 「クラス、友達いない」 (s019:p0245). Rival readings stand |
| RV-07 | Tk enrolled N in April as a nominal member and had Km approach him; this reframes s033:p0032–0033 (P CL-020; NSO) | **CONFIRMED** | The anchors 「上手いこと言って入部届に名前を書かせて、形だけの部員として登録をした」 and 「小鞠に声をかけさせた」 (s037:p0023–0024) are in free indirect discourse in a Tk-focal 3rd-person section. The status is NARRATOR_PRESENTATION of Tk's memory, which is adequate |
| RV-08 | N→Km romance signals include the 「学園祭デート──」 line (P §6 N→Km "R") | **REVISE** | The narration gives N's motive for that line: Km is 「ある意味では妹枠だし、余計な誤解は避けたい」 (s029:p0363–0364). He proposes 「お兄ちゃん」 to *pre-empt* a date reading (p0367, p0374–0376). Afterwards he concludes 「うどんでむせる女子を見て、デート中と思うやつはいない」 (p0381). As evidence, the line is NR (sibling framing). It belongs in §4.4 genre deflation, not in the R column. The R items that remain are the breath-stop (s033:p0103), 「目を奪われた」 (p0094) and 「なんでこんなこと聞いたんだ」 (p0022) |
| RV-09 | 「で、でも、私、邪魔じゃないか？」 is evidence for Km→N romance (P §8.4 "For") | **REVISE** | In context (s013:p0369–0375), Km asks whether she is intruding on a supposed N–Y couple. S's reading (a), a third-wheel check, is the one the text supports. Her 「ぬあっ?!」 at 「お前といる時間の方が長い」 (p0379) is compatible with embarrassment at any pairing. It should be removed from the "For" list or tagged HYPOTHESIS (contingent on later material) |
| RV-10 | Y's 「学園祭マジックにはまだ早いって！ 明日！」 is a deferral, not a refusal (P CL-022; S-013) | **CONFIRMED** | Verified at s027:p0013. The afterstate 「別人のように大人しい」 (p0028) and 「温水君のせいじゃん！」 (p0032) are also verified. Both records omit N's explicit disclaimer of access: 「相変わらず何を考えてるか分からない八奈見」 (p0038). The narration disclaims any interpretation, which strengthens UNRESOLVED |
| RV-11 | Y's food gifts to N mark a change: the 生クリームパン (s025:p0070), then 「ラス１は温水君にあげる」 and the half financier (s035:p0609–0618) (P CL-013 and CL-024; S-002; NSO §6) | **REVISE** | The bread is a genuine first gift. P's anchor 「つまり俺に食べ物をくれるってこと?!」 (p0072) is correct, but Y later eats N's own half: 「それ、俺のパン……」 (p0144–0146). The financier is **N's own 菓子折り**, bought as an apology to Km (s035:p0475–0479). Y appropriated it, ate it down to one (p0509–0511, p0526–0528, p0610), then broke the last in half. "Y gives N food" here is a comic return of N's property. It is not a gift in Y's food economy and should not count toward a change in Y→N. NSO §6 「financier, s035:p0614」 needs the provenance |
| RV-12 | Km corrects N's jealousy assumption at the library (S-005: 「N's narration had first assumed jealousy」) | **REVISE** | N's narrated assumption is humiliation at being seen: 「ひどくみじめなこと」 and 「俺と一緒にいる自分の姿を見せたくない」 (s019:p0167–0171). It is not jealousy. Km's correction, 「二人が一緒だったから隠れたわけじゃ、ない」 (p0232), is SELF_REPORT, so it is not proof. It follows 「き、気にしてない…手を繫いだりは普通」 (p0217) and is itself followed by the 告白 counterfactual (p0255). S §3.2 states this correctly ("rival: both true at once"); S-005's summary wording does not |
| RV-13 | 「N's password is his birthday, and Kj shares his cloud storage」 (P §5.6; NSO Kj row 「Has access to N's phone (password = his birthday)」) | **REJECT** | s013:p0203 is spoken by Kj about *her own* phone: 「佳樹なら構いませんよ？ いいえ、むしろ見てください。パスワードはお兄様の誕生日ですし、クラウドストレージもお兄様と共有済」. Kj's phone password is N's birthday. How Kj read N's phone is not stated (p0192 「佳樹が最初に見ましたから」). S §5 has it right |
| RV-14 | Tm accepts the 「元カレ目線」 framing, so the Tm→Km explanation is paternal or mentor care (P §6 Tm→Km; S §7) | **REVISE** | 「あいつなら俺の小鞠を預けられる、みたいな」 is Tk's parody (s037:p0037). Tm's 「ま、そんな感覚もあるよな」 (p0038) is marked by the narration as teasing: 「玉木がからかうように言うと」 (p0039). It is a joke to provoke Tk (and it leads to 「手を出してないでしょうね」), not a sincere self-report. Tm's sincere endorsement is p0017 and p0032–0034 |
| RV-15 | N's growth is located between two states, s019:p0259 「俺がいる、と言えるほどの仲でもない」 and s035:p0721/p0786 (P CL-011, CL-018) | **REVISE** | There are intermediate states. At s033:p0124, N already says 「でも**俺たち**もいるから、あんまり無理するな」, which offers plural presence. At s029:p0581, his motive shifts: 「小鞠に手を貸すつもりで始めたが、最後は自分がしたくてやっていた」. At s029:p0617, N tells Tk that only Tk and 「もう一人」 can reach Km, a self-exclusion that persists until s035. The change runs from 俺 (absent), to 俺たち (generic), to 俺 (committed, and over-literal). The two-point contrast is accurate but too clean |
| RV-16 | Km's change of stance toward the loss, located from 「告白しなかったら」 (s019:p0255) to 「好きになってよかった」 (s033:p0102) (P §5.1) | **REVISE** | The regret counterfactual recurs inside the closing scene, 「わ、私が告白しなければ、別の未来もあったの、かな」 (s033:p0092), ten lines before p0102. The turn happens within one conversation (p0092 → p0098–0102). It is not a cross-volume drift. Also, 「好きになってよかった」 is followed at once by 「私、温水になに言ってるんだろ」 (p0108), which bears on its confidant status |
| RV-17 | BW part 2 shows all three girls eating the sweets (P §4.2, CL-030) | **REVISE** | Only Y (p0066–0070, p0079) and Yk (p0080–0081) are shown eating. Km objects twice (p0076, p0083), and whether she ate is not stated. 「三人は揃って茶をすする」 (p0101) is tea. S §9 is correct |
| RV-18 | 「He weeps with his back turned (narration, s029:p0574–0576)」 (P §5.5) | **REVISE** | No tears are narrated. Tk: 「慎太郎、どうしたのよ背中向けて」; Tm: 「別に……なんでもないって」. Weeping is INFERENCE |
| RV-19 | Kj drops to plain style with Gon (S §1.1); Δ in plain form (P §7.1) | **REVISE** (S); P CONFIRMED as located | In s034 Kj speaks です/ます to Gon in most turns (p0008, p0016, p0020, p0024, p0026, p0028). Plain forms come only at p0034 and p0038. The entering claim "keigo persists with Gon" largely holds. P's narrow Δ is accurate; S overgeneralises |
| RV-20 | Km's 「a near-fall against N's back from 寝不足」 (P §5.1 self-presentation vs conduct) | **REVISE** | 寝不足 is Km's self-report (s019:p0285). N's narration disputes it: 「寝不足でフラついた。確かに小鞠はそう言った。でもあれは」, followed by the Kj comparison (p0291–0293). P lists the posture echo correctly in §4.5, but here it adopts Km's account as fact |
| RV-21 | Km→N 部長 「Δ once, closing」 (P §7.1) | **REVISE** | Add 「ざ、残念ながら、し、新部長はそういう男だ」 (s035:p0795): a reference to Y before the vocative at p0806 |
| RV-22 | 『』 is used for LINE and N's written reply; 「」 for speech (P §7.2) | **REVISE** | 『』 also marks mediated or overheard speech: Ti's voice through the door (s035:p0530) and Y's voice from below in the epilogue (s037:p0055). Better rule: 『』 = text or remote voice |
| RV-23 | 00010 letters 「only partly legible…INFERENCE 4K/8K」 (P §1.2) | **REVISE** | On viewing, the grey letters read 「12K」, cropped at the left edge. This matches the next prose line, 「１２Ｋコンビ」 (s019:p0000), as S records |
| RV-24 | 00017: 「minor discrepancy: …no exhibit is visible」 (P §1.2) | **REVISE** | On viewing, Km faces the window wall and the exhibit wall is outside the frame. This is an omission of an element, not a contradiction. S's "no discrepancy" is the better verdict |
| RV-25 | Yk turns a 100 m date wager into a 1500 m race; refusal vs play is UNRESOLVED; N narrates a romance ending (P §5.4; S §3.6, S-012) | **CONFIRMED** | Verified at s029:p0473–0494. S's link to 「中学んときやらかしてさ」 about middle- and long-distance running (s013:p0677–0678) is accurate and properly marked as inference |
| RV-26 | Tk disclaims romance when she delegates Km to N: 「恋愛的な意味じゃなくてさ」 (P CL-021; S §3.7) | **CONFIRMED** | Verified at s029:p0609. Both omit p0613: 「だから私も君に副部長になって欲しかったの。私の代わりに小鞠ちゃんを支えてもらえたらなって」. Tk was behind N's vice-captaincy too, which strengthens the "Tk as architect" line beside s037 |
| RV-27 | Kj's surveillance is possessive: replying as N is the discriminator "comic vs controlling" (P CL-025, §6 Kj→N; S §6.3) | **REVISE** | Kj states her purpose: 「お兄様、八奈見さんにいつもツレないんですもの。佳樹が妹として、ちゃんと進捗を管理しないと」 (s013:p0195), then 「これで進捗、ありそうですね」 (p0208). The impersonation *promotes* N–Y contact. Possessiveness alone does not explain it. A "manager or matchmaker" reading must be added as a rival, alongside s034's 「解釈違い」 policing. Kj's stance toward N's female acquaintances is not uniform |
| RV-28 | Km cycles to school (s013:p0306); NSO Y 「Cycles to school (V03:s013:p0306)」 | **REJECT** (locator, and the Y fact) | s013:p0306 says only that N walked from 豊橋駅. Km's cycling is supported elsewhere (s019:p0087, p0115, p0272; s035:p0634). Nothing in V03 says Y cycles (verification grep for 自転車). Delete the NSO Y item |
| RV-29 | Km's domestic duties co-occur with her collapse; the narration attributes it only to festival work (S-011) | **CONFIRMED** | Konuki asks 「寝不足な原因、温水君は知っているの？」 and N answers 「ツワブキ祭の準備で」 (s021:p0184–0185). Domestic load: s021:p0204–0213. The INFERENCE tag is appropriate |
| RV-30 | Tk deliberately left Tm and Km alone (P E22; S §3.7) | **CONFIRMED** as INFERENCE | N asks 「だからわざと二人の時間を作ってあげたんですか？」 (s031:p0011) with no direct answer. Tk's 「ものには限度ってものがあるでしょ」 (p0022), in reply to 「それも承知の上じゃないんですか」 (p0021), implies acceptance |
| RV-31 | In BW, Y's alarm at Yk's changing remark is 「the only sign that a Y-side stake exists… possessive or merely gossip-surprised」 (P CL-029) | **REVISE** | The 3rd-person narration reports Y's internal state: 「驚いていた八奈見は、焼塩の態度にホッと息をついた」 (BW:p0096). That is narrated *relief*, a stronger datum than surprise, and it has extradiegetic status. S §9 records it correctly. It is still not proof of romance; rivals are protectiveness and club-gossip stakes |
| RV-32 | Y's story's ××君 is modelled on N (P §4.5 HYPOTHESIS) | **UNRESOLVED** | The identification comes from Hm, an OTHER_REPORT: 「小説に出てきたクラスメイトだよ。杏菜の小説って私小説ってやつだよね」 (s035:p0271). N denies it (p0272). P should attribute the hypothesis's origin to Hm, not only to placement |

**Tally: CONFIRMED 10 · REVISE 19 · REJECT 2 · UNRESOLVED 1 (32 items; principal 25, specialist 12, several shared).**

### 1.2 Notes on the headline findings

- **部長 / 部長会.** The core sequence is well evidenced. P misses the first 部長 token, Y's ironic 「新部長が一生懸命頑張っているのに」 (s035:p0042). Both records miss that N had *expected* to be asked to be 部長 when Tm first raised the succession: 「部長なんて俺の柄じゃない。ないが、どうしてもというのなら──」, then 「え」 when Km is named (s013:p0088–0091; R-001). This matters for every reading of p0577: N's false claim realises a role he had privately half-claimed in chapter 1. Neither record can then present 「頼むぞ──部長」 as a title simply conferred from outside.
- **LINE.** Attribution is correct in both records. One gap: Km's messages are typed *because her voice fails* (p0677). The narration adds a value judgement, 「口から出る言葉よりもっと純粋で、小鞠そのもの」 (p0688). That is NARRATOR_PRESENTATION, which P §4.1 treats as an observation about the medium. The "medium governs stammer" inference stands; the "purer truth" claim is N's.
- **Romance signals, both directions.** Both records keep R and NR explanations open, which is good. The concrete over-reads are RV-08, RV-09 and RV-11 (financier). The under-read is RV-31.
- **Komari's correction.** See RV-12.

## 2. Off-list sampling

I tallied every locator cited in P, S and NSO into 25-line bins and chose stretches that sit in low-citation bins. I read them in full: 5 stretches, 433 lines.

| # | stretch | lines | type | what the records missed |
|---|---|---|---|---|
| A | V03:s021:p0024–0160 | 137 | low drama: print room, Tk's embedded story, anime banter, collapse news | see R-004, R-015 |
| B | V03:s013:p0209–0305 | 97 | low drama: stair-landing lunch | see R-008 |
| C | V03:s013:p0494–0600 | 107 | ordinary life: コンサル ploy, 家庭科室 cookies | small additions only |
| D | V03:s029:p0380–0454 | 75 | festival filler: As's 1-F 縁日, shooting gallery | see R-006, R-007 |
| E | V03:s039:p0000–0061 (with s038 afterword) | 62 (+21) | 3rd person, Amanatsu-focal | see R-014 |

The two Intermissions s016 (29 lines) and s028 (28 lines) were also read in full for verification. They are cited by both records, so they are not counted as off-list.

**Findings by stretch.**

- **A.** The stretch holds three things neither record uses.
  - It contains N's statement that he had repeatedly offered help before the collapse: 「何度も手伝うって言ったんですけど、明日までには完成させるから心配するなって」 (s021:p0119). This weakens both N's later self-indictment, 「俺がしたのは心配だけ」 (s023:p0016), and 「何もできなかった」 (s035:p0170), as accounts of his conduct. They are narratorial self-appraisal (R-004).
  - Tk's 『沈黙の蟹』 (p0035–0107) is an isekai 太宰/三島 piece with an explicit homoerotic close: 「太宰は三島の軍服の金ボタンを外しながら」 (p0106). N had cautioned 「濡れ場はないですよ」 (p0030) and later asks 「……本当にそう思います？」 (p0111). P reads it only as being about 本心 and lies (§4.5). That reading is defensible, but it omits the genre (Tk's BL signature). It should be held as a weaker prefiguration claim (R-015).
  - The 天ドチ banter (p0125–0140) is correctly logged by P as Tm ordinary life.
- **B.** Y's grievance is the 1-C 採寸 incident, which ends with 草介's 「ごめん。つい、いつもの癖で」 (s013:p0253). It produces 「重い沈黙」 (p0254). N then **offers his bento as consolation**: 「八奈見さん、なにか欲しいのあったら食べる？」 (p0256). P logs this as Y "eats most of Kj's bento" (§5.3, PRED-06 evidence). The text shows N using food to comfort Y after a reminder of her loss. The food channel runs N→Y as comfort here (R-008), which matters for any Y–N food-economy claim (RV-11).
- **C.** The records capture this stretch adequately. One small addition: the plan uses a shared document from 情報処理 class (p0494), and N lies by omission to sideline Y: 「面倒なので八奈見抜きで進めたのだ」 (p0496). S's コンサル arc covers it.
- **D.**
  - As praises Km's exhibit text for 「男性同士の人間関係をたくみに性愛に結び付ける手法」 and concludes 「つまり小鞠さんって、腐女子なんですね！」 (s029:p0399). The paratext epithet is 「わりと腐ってる」 (00007). Neither record weighs this against the competing readings of the 5万字 exhibit: Y's 「ラブレター」 and N's 「思い出とか感謝とか」 (s025:p0087, p0096). The exhibit is also a BL-inflected study of Sōseki's circle, which Km debates with Tk (s029:p0550). The romantic "love letter" reading is one of at least three (R-007).
  - N's own cough over the udon 一味 (s029:p0382) is the shot Kj gloats over in s034 (「うどんを食べながら咳きこんでますよ！ レアリティＳＳＲです！」, s034:p0008). Kj was present at the bench scene where N proposed 「お兄ちゃん」 and said 「学園祭デート──」. Her 「小鞠さんが猛烈な追い込み」 (s034:p0024) therefore rests on observed festival conduct. Neither record makes this cross-section link (R-006).
- **E.** s039 is Amanatsu-focal: 「古奈美は話題を変える」 (p0027) and 「甘夏は顔には出さずに驚きながら」 (p0035). P is accurate on this.
  - Konuki's key line is fuller than either record quotes: 「保健室が必要な生徒のことは少しは分かる…ちがう意味で支えが必要な子のことは、なかなか分からないのよ」 (p0031), followed by 「温水君の周りはわりと問題児ぞろい」 (p0033). This is an adult OTHER_REPORT framing N as support for 「問題児」. It parallels Tm's 「温水がいてくれるなら安心だ」 (s037:p0017) and should be cited in P CL-005's list of counter-appraisals (R-014).
  - The izakaya material (合コン, 成人式の事件, ちくわ) is pure adult comedy. S §4.6 captures it.

**Further omissions found during verification (outside the sample).** These are listed in §5.2 as R-001, R-002, R-003, R-005, R-009, R-011, R-012 and R-013.

## 3. Illustrations

**Viewed by me (11 images):** cover; colour plates 00002, 00003, 00004; character page 00007; inline 00010, 00012, 00014, 00017, 00019; BW cover.

| image | P / S description | my check |
|---|---|---|
| cover | Km; side-tail with two red bobbles; four bows; knuckle at eye; pink phone (P) | Matches. The obi copy 「話題の負け確ラブコメ！」 is publisher framing, like the 00020 blurb P cites. The BW cover reuses the same Km knuckle-at-eye pose; it is retail paratext and depicts no scene |
| 00002 | Hm as devil, Y as ghost (天冠, blue wisps, something in mouth), Yk as mummy (both) | Matches. Y's two blue wisps and 天冠 match s019:p0324 and p0343 |
| 00003 | Hibari in uniform, not costume; Sk as pink nurse; Ti in cat-ear maid costume (P) | Matches. P's use of s029:p0171 (「そんな予定はないが」) to explain Hibari's uniform is a sound prose–image reconciliation |
| 00004 | N and Km eating udon on the bench, with the caption quoting s029:p0376 (both) | Matches. **Relation:** the plate captions with N's anti-date line. Pulled from its context (p0363–0367), the caption *inverts* the prose function, presenting a deflation as a romantic tease. This is a paratextual framing to note, beside P's 00020 「恋の華」 observation |
| 00007 | epithets quoted (P) | Verified, including 「歩く屍系ギャル」 for Sk. That epithet re-uses N's narration label 「生徒会の歩く屍系ガール」 (s011:p0012): the paratext adopts narrator labels. Tm is still captioned 文芸部の部長 and Tk 副部長 (pre-retirement status) |
| 00010 | letters partly legible (P) / "12K" (S) | Reads 12K (RV-23) |
| 00012 | Km in star pyjamas at the sliding door; an object in hand (P) | Matches s021:p0322–0323. A small dark object is held at her face and another in her lowered hand. The prose names no objects, so there is no discrepancy |
| 00014 | Y with a round bun and ♪; N blushing and looking away (both) | Matches the 西川 tease (s025:p0151–0158). The bun Y holds is plausibly N's 生クリームパン, which she had appropriated by p0146. That supports RV-11's provenance point |
| 00017 | Km alone in an empty classroom (both) | See RV-24 |
| 00019 | Km's closed-eye grin with a hand at her cheek, dark bars behind (both) | Matches its placement after p0806. The bars are consistent with the 非常階段. The image does not establish motive (P correctly says so) |
| BW cover | Yk drinking and holding a sneaker, Km, Y winking, a 佳 icon (both) | Matches. It is not a scene |

Both records' placement claims are correct (checked against `images.tsv`). S's note that 00015 is listed in `images.tsv` as if it were an illustration is verified.

## 4. Principal–specialist disagreements and incompatible emphases

| # | issue | P | S | adjudication |
|---|---|---|---|---|
| D1 | Whose password is N's birthday | N's | Kj's | **S**, on source (RV-13) |
| D2 | Did all three girls eat the BW sweets? | yes | Km not stated | **S** (RV-17) |
| D3 | 00010 lettering | partly legible, 4K/8K | 12K | **S** (RV-23) |
| D4 | 00017 | minor discrepancy | none | **S** (RV-24) |
| D5 | Kj's register with Gon | plain at two lines | "drops to plain style" | **P** (RV-19) |
| D6 | Km's 「邪魔じゃないか？」 | for R | third-wheel check | **S** (RV-09) |
| D7 | The 「学園祭デート──」 line | R signal | genre parody that forestalls a misreading | **S** (RV-08) |
| D8 | BW Y relief | alarm only; possessive or gossip | narrated relief | **S** (RV-31) |
| D9 | What turns Ch4: the act or the talk | OPEN: the LINE talk did the work, per Y's 会話 advice (P §8.2) | turn = N abandons the "animal-handling" register; 「普通の子…ただの女の子」 (S §4.3, EVALUATION) | **OPEN.** Compatible rather than opposed. P's basis is p0359 → p0681–0721. S's basis is s035:p0704–0705. Neither is refuted; S's is an evaluation and should be marked as such (it is) |
| D10 | What 部長 means | succession and N's error | the address term as grief-marker (S-001) | **Compatible.** S's affective reading rests directly on Km's SELF_REPORT at p0196, so it is better than "OBSERVATION + INFERENCE". S rightly lists the procedural rival. R-001 (N's prior half-wish for the post) should be added to both |
| D11 | Hb's motive | rule-holder, flexible (P §5.7) | lever = patronage via Sk/Tk; motive UNRESOLVED (S §3.14) | **S's** "志喜屋の手前" reading is anchored (s015:p0034). The "via Tk" link is inference from Sk's own 「月之木先輩…可愛がってる…から」 (s013:p0037), which is acceptable. P's "flexibly waives" is also accurate |

No principal–specialist conflict remains OPEN on a matter of fact. D9 is a difference of interpretive emphasis.

## 5. Overreach, omission and NEUTRAL_STATE_OUT

### 5.1 Overreach patterns

- **Romantic over-reading.** These are few, and both records mostly keep R and NR rivals open.
  - The concrete over-reads are RV-08 (「学園祭デート──」 counted as R), RV-09 (「邪魔」) and RV-11 (the financier as Y's gift).
  - S's 3.13(c), 「責任とれ」 as a covert romantic claim, is properly marked HYPOTHESIS.
  - P's §6 N→Y list includes 「明日からもう少し八奈見に優しくしよう」 (s029:p0264) and the birthday book (s013:p0432–0433) without context. Both are comic: the book is 『粗食で始める丁寧な暮らし』. S makes this point; P should too.
- **Narrator label taken as fact.**
  - RV-20 (寝不足 adopted from Km's self-report against N's doubt).
  - RV-18 (Tm "weeps").
  - P §4.1's 「口から出る言葉よりもっと純粋」 is N's value claim about LINE, not an observation.
  - P §5.2's "self-blame pattern … trait-like" rests on N's self-appraisals. s021:p0119 is located counterevidence about his *conduct* (R-004). The trait is self-blame, not inaction.
- **Trait vs state.**
  - P's handling of Km (stammer as trait, exhaustion as state) is good.
  - S's "Km cannot speak to strangers → counterexample: children" is good.
  - P §5.2's claim that N's 「俺は一人でも大丈夫で、むしろそれが好き」 is a trait self-report misses one thing. It is introduced as part of a *retracted belief* about Km (「勘違いをしていた」, s035:p0701–0703). The self-description is not retracted, but its function in the passage is to mark N's error about Km.
- **Growth claims lacking a located earlier state.**
  - P CL-013 (Y's food economy) leans on the entering-state V01 ledger, which is acceptable. RV-11 removes half its V03 evidence.
  - P CL-011 needs the intermediate states (RV-15).
  - P's 「Km–Y relations warm」 is well located (s013:p0576 → s035:p0046).
- **Missing ordinary-life evidence or characters.** Both registers are rich. Missing items:
  - N's 友達 self-label to Km's siblings (R-003);
  - N's bento consolation (R-008);
  - Km's dawn exit concealed from her family (R-011);
  - 西川 is under-described in both. The only V03 data are his interruption (s019:p0349–0353), Y's 「最近ちょっと話すようになった」 (s025:p0143) and the skit (s029:p0498–0503). Both records rightly refuse to over-read him.

### 5.2 New observations (CA-CL-U03-R-NNN)

- **CA-CL-U03-R-001 (OBSERVATION + NARRATOR_PRESENTATION).** When Tm opens the succession talk, N assumes the offer is for him and half-accepts it inwardly: 「部長なんて俺の柄じゃない。ないが、どうしてもというのなら──」. He then starts at Km's name: 「え」 / 「思わず腰を浮かせかけた」 (s013:p0088–0091). This is the located earlier state for N's p0577 claim and the p0799 「俺でいいのか？」. It complicates "N becomes 部長 by accident or by Km's grant".
- **CA-CL-U03-R-002 (OTHER_REPORT ×2).** Tm passes over Y for vice-captain because 「あの子、彼氏とかできたら幽霊部員にならないか？」. N agrees: 「……なりますね、間違いなく」 (s013:p0098–0099). The seniors and N share Km's later fear that others 「他にも居場所がある」 (s035:p0687), and they apply it to Y in chapter 1. This is relevant to the club order and to any Y–N reading.
- **CA-CL-U03-R-003 (OBSERVATION).** Questioned by Km's brother 進, N denies being her boyfriend (「お兄さんは、ねーちゃんの彼氏なんですか？」 「え、いや、違うけど」). He moves from 「同じ部活なだけで」 to 「……あ、はい。友達です」 (s021:p0292–0297), and then introduces himself to 陽奈 as 「お姉さんの友達の温水です」 (p0310). This is N's first explicit 友達 label for Km in V03, extracted by a child. It belongs in P's N→Km entry and §7.1, and it is a good NR datum.
- **CA-CL-U03-R-004 (OBSERVATION).** N's substitution offers recur: before the collapse (s021:p0119), on the night of the collapse (s023:p0019–0024), three times in the club room (s035:p0018, p0025, p0029), then at p0175–0185. This revises the "graded series" (RV-02) and grounds Y's 「そういうとこ」 (p0040).
- **CA-CL-U03-R-005 (NARRATOR_PRESENTATION).** 「小鞠に手を貸すつもりで始めたが、最後は自分がしたくてやっていた。そんな気がする」 (s029:p0581). N's own located motive shift, hedged.
- **CA-CL-U03-R-006 (OBSERVATION + INFERENCE).** Kj's festival photo of N coughing over udon (s034:p0008) corresponds to s029:p0382. Kj therefore observed the Km–N bench scene, and her 「猛烈な追い込み」 assessment is grounded in what she saw.
- **CA-CL-U03-R-007 (OTHER_REPORT).** As reads Km's exhibit as BL-inflected (s029:p0399–0402). This is a third reading of the exhibit beside Y's (love letter) and N's (memories and resolve).
- **CA-CL-U03-R-008 (OBSERVATION).** After Y's account of 草介's 「いつもの癖で」 (s013:p0251–0254), N offers his bento (p0256). Food used as consolation N→Y. It is the mirror of the s035 financier scene.
- **CA-CL-U03-R-009 (SELF_REPORT).** Kj's stated purpose in replying as N is 「進捗を管理」 of N–Y (s013:p0195, p0208). Kj acts as matchmaker here and as gatekeeper in s034 (「解釈違い」). Her stance varies by target.
- **CA-CL-U03-R-010 (OBSERVATION + INFERENCE).** The s016 informant's single change, 「昼休み…なにか少し楽しそう」 (p0019), corresponds to Km's joining the stair-landing lunches (s035:p0655–0656). This is supporting detail for the Km identification of 「あの子」.
- **CA-CL-U03-R-011 (NARRATOR_PRESENTATION, Km-focal).** On festival morning Km leaves before dawn, checking that 「誰にもバレずに家を出られた」 (s028:p0009–0010). This is another solo act concealed from carers. Tk had anticipated it (「なーんか企んでそうだった」, p0015).
- **CA-CL-U03-R-012 (OBSERVATION).** N's own 7 a.m. 『抜け駆け』 to look good (s023:p0143) is answered by the group: Yk (「ぬっくんまで無理することないよ」, p0158) and Tm (「温水一人にいい格好はさせられない」, p0204). S notes the 抜け駆け. The point to add is that N is treated by the others as a "一人で" case alongside Km and the seniors (cf. S §6.4, s023:p0107–0108). Y's LINE group is made because 「小鞠ちゃんや温水君が一人で全部抱えちゃうから」 (p0267).
- **CA-CL-U03-R-013 (SELF_REPORT).** To Tk, N says that only 「月之木先輩ともう一人だけ」 can reach Km (s029:p0617). His self-exclusion before Ch4 is the baseline for RV-15.
- **CA-CL-U03-R-014 (OTHER_REPORT).** Konuki: 「ちがう意味で支えが必要な子」 and 「温水君の周りはわりと問題児ぞろい」 (s039:p0031–0033). An adult appraisal of N's support role.
- **CA-CL-U03-R-015 (OBSERVATION).** 『沈黙の蟹』 ends homoerotically (s021:p0106). This qualifies P's "本心" prefiguration (§4.5).

### 5.3 NEUTRAL_STATE_OUT: errors, leakage, gaps

| # | NSO item | problem | fix |
|---|---|---|---|
| N1 | Kj: 「Has access to N's phone (password = his birthday)」 | **Error** (RV-13) | "Kj's own phone password is N's birthday, and she shares cloud storage with N, per Kj (s013:p0203). She read and answered Y's LINE on N's phone (p0192–0197)" |
| N2 | Y: 「Cycles to school (V03:s013:p0306)」 | **Unsupported** | Delete |
| N3 | Km: 「Cycles to school (s013:p0306)」 | Wrong locator | s019:p0087, p0115; s035:p0634 |
| N4 | Kaju 「photographed N, Y, Komari and Tiara」 | Tiara is not stated as photographed; Kj only *mentions* Ti (s034:p0026). Y appears only in a shot of N with the 団子 串 (p0015) | "photographed N (incl. with Y), and Komari; discussed Tiara" |
| N5 | Club: 「Members: N (部長)…」 | Status stated without caveat | "N claimed the post at the 部長会 (s035:p0577), the president waived procedure (p0583), and Km, Yk and Y treat him as 部長 (p0795–0806). Formal registration is not shown" |
| N6 | §6 Y: 「First shared food with N … financier, s035:p0614」 | Provenance | "financier from N's own 菓子折り, eaten by Y; half returned" |
| N7 | §5 Y knows | Gap | Add: Y read Km's LINE messages (s035:p0776) |
| N8 | §5 Tamaki knows | Gap | He was with Tk on the 4F landing while she read the group LINE and they heard the juniors (s037:p0002–0009). His access to the chat content is likely but not shown directly. Tk's is shown |
| N9 | §5 N knows | Gap | Add: N knows Tk wanted him as 副部長 to support Km (s029:p0613) |
| N10 | §1 N row: 「Declared himself…; Komari then confirmed him」 | Acceptable | Add the 新部長 at p0795 |
| N11 | §1 Sk | The entering 'secretary' role is dropped silently | Retain or flag |

No interpretive leakage was found beyond N5 and N6. NSO otherwise keeps to facts with locators, and its who-knows-what lists are sound on Tk's enrolment act, the s016 conversation and the Kj photos.

## 6. Predictions

**Entering predictions (P, U03-01…14).**
- *Plausibly pre-reading?* Yes, in content. None names a V03-specific item (no ツワブキ祭, 部長会, zoo, 姫宮 chapter or council member). P records omitting heroine-centre and council items on contamination grounds. The three ⚠ items (09 Tm as 受験生 affecting club life; 10 school event; 13 not Y's or Yk's loss) are exactly the ones my own latent impression would also generate. P's discounting of them is correct. Timing cannot be verified from file evidence (a single file, written incrementally), so this rests on P's statement.
- *Honest scoring?* Mostly. I would rescore two:
  - **04 → PARTIAL.** The 部長会 act, the clearest unilateral intervention, is *not* minimised. The cited "minimisation" lines refer to other matters (summer, festival credit). s023:p0109 is a request to the seniors, not a unilateral act.
  - **U02-22 → MISS** (P: PARTIAL). Y's complaint concerns N's reticence about Km's collapse, not a confided fact, and the narration does not mark a withholding.
  - The other scores hold. U02-23's MISS is verified by grep. U02-25 UNTESTED is verified: N uses no 君 to As in s013:p0476–0484 or s029:p0387–0433.
- **Revised tally.** Entering: 11 HIT / 3 PARTIAL. Carried: 8 HIT / 1 PARTIAL / 3 MISS / 1 UNTESTED.

**New predictions (P, U03-15…28).** These are grounded in located V03 text.
- PRED-15/16 (N as 部長; Km's 部長 to N rare). These coincide with my own latent impression of the series. They are fully text-derivable (s035:p0795–0806), so I do not judge them contaminated, but they are low-information.
- PRED-19 (council recurs in an institutional role). This is unflagged. S's exposure note admits faint impressions that Ti and Hb "matter later". Although the text basis is adequate (the 仮廃部 threat; Hb's 「次からは」), I recommend adding ⚠ for symmetry with P's own convention.
- PRED-26 and U02-24 ("no romantic pairing") are near-certain within a unit. They should be marked "low information" so that HITs are not counted as calibration.
- S makes no predictions; that is acceptable for a specialist.

## 7. Coverage, limits, exposure check

**Read in full.**
- P (764 lines), S (612 lines) and NSO.
- V03 source read in full for: s010; s016; s025:p0055–0158; s027; s028; s031; s033; s034; s035:p0000–0806 (the whole chapter); s037; s038; s039.
- Off-list stretches as in §2.
- Targeted line checks across s013, s015, s019, s021, s023, s029.
- BW-V03:s001:p0040–0112.

**Not read, or spot-checked only.**
- s011–s013 outside p0030–0105, p0183–0305, p0362–0436, p0474–0600 and p0664–0680;
- s017;
- s019 outside p0094–0112 and p0160–0295;
- s023 outside p0000–0012, p0139–0210, p0258–0272 and p0378–0392;
- s029 outside p0145–0175, p0290–0510, p0528–0582 and p0590–0635. For those I relied on the records' anchors, and I verified only where a claim was load-bearing.

**Images viewed.** 11 (listed in §3). Not viewed: 00001, 00005, 00006, 00008, 00009, 00011, 00013, 00015, 00016, 00018, 00020–00031, BW i001. P's descriptions of these are therefore unverified by me.

**Entering-state files.** ANALYTIC_STATE and NEUTRAL_STATE were grepped (Intermission counts; Gon register; prediction list). The U01/U02 records were grepped only for Intermission counts.

**Tools.** Bash/awk/grep confined to `02_reading/V03`, `02_reading/BW-V03` and the U03 unit directory.

**Exposure check (post-review).** My latent impression about later club roles (§0) neither conflicts with nor was used for any verdict. All 部長-related verdicts rest on s013:p0088–0104 and s035:p0577–0806. I recognised nothing further beyond the admitted horizon.
