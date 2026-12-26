# U12 (V09 + BW-V09) — Independent critical review (Crew A)

Reviewer IDs: `CA-CL-U12-R-NNN`. Locators `V09:sNNN:pNNNN` (bare `sNNN:pNNNN` = V09); `BW9:pNNNN` = `BW-V09:s001:pNNNN`. P = principal record; S = specialist record; NSO = NEUTRAL_STATE_OUT.

## 0. Reviewer identity, exposure, access

**Model.** Claude Opus 5.5 (`claude-opus-5-5`), Claude Code subagent, acting as the independent critical reviewer for U12. Same model family as the principal and the specialist (and, by their own statements, all earlier Crew-A participants). This review is therefore role- and context-independent, not model-independent; shared blind spots of the model family cannot be excluded.

**Exposure (honest).** I have general training-data familiarity with the franchise: title, premise, core cast names, broad early-volume characterisation, and the existence of the anime. I have no reliable specific recall of V09 or BW-V09 events. Before opening the text I had already read P, S and NSO in full (required by the task), so my reading of V09 was primed by their claims; I mitigated this by checking every audited claim against the full reading-copy line and by sampling stretches neither record foregrounds. Where I felt any "recognition" during reading it is noted in §9.

**Files opened.** `CA/PARTICIPANT_BRIEF.md`; `CA/04_units/U12_V09/PRINCIPAL_RECORD.md`, `SPECIALIST_RECORD.md`, `NEUTRAL_STATE_OUT.md`; `CA/02_reading/V09/*` and `CA/02_reading/BW-V09/*`; listing of the four permitted unit directories (`02_reading/V09`, `02_reading/BW-V09`, `01_extraction/V09`, `01_extraction/BW-V09`) and the U12 unit directory; images and `images.tsv` under `01_extraction/V09/`; earlier UNIT_RECORDs and cumulative files only as listed in §9. No directory roots listed; no web; no repositories; no Crew B. I saw the filename `PRE_REVIEW_DRAFTS.sha256` in the U12 directory listing and did not open it.

**Coverage of this review.**
- Targeted full-line checks of every audited locator (listed in §1), reading the surrounding passage, not just the line.
- Off-list sampling (§2): five stretches, ~670 lines.
- Images viewed with the Read tool (16): all ten end-matter images neither record had viewed in full context for this question (7WK, 7WM, 7WN, 7WP, 7WR, 7WS, 7WT, 7WU, 7WV, 7WW), plus 7WX, 7WJ, 7W6, 7W2, 7W3, 7WE. Not re-viewed: cover, 7W0, 7W1, 7W4, 7W5, 7W7–7WD, 7WF, 7WG, BW-V09 images.
- Earlier records, read only for the checks below: `U07_V07/UNIT_RECORD.md` (§3 opening, §10.1, D-table), `U09_V08/UNIT_RECORD.md` (§4.6), `U10_V08_5/UNIT_RECORD.md` (prediction table rows U10-23…36), `U11_ARTWORKS/UNIT_RECORD.md` (prediction rows U11-13…18); a grep of all eleven earlier UNIT_RECORDs and of `05_cumulative/NEUTRAL_STATE.md` / `ANALYTIC_STATE.md` for Rico's class.
- Continuity passages opened: `V07` s012:p0209, s014:p0002/p0009/p0012, s015:p0002; `V08` s036:p0113, p0120, p0205 (located through the U07 and U09 records).
- Not done: no full re-read of V09; prediction contamination cannot be audited beyond the records' own flags.

## 1. Load-bearing claim audit

### 1.1 Verdict table

| # | Claim (source) | Locator / anchor | Verdict |
|---|---|---|---|
| 1 | Y's 「温水君は私のなんですけどっ?!」, said to 小春, "immediately retracted" (P CL-022, EV-013; NSO Y row) | s028:p0672, p0676 | **REVISE** |
| 2 | Same line: echo of s011:p0054; Y's denial is of category while conceding non-indifference (S-002, S-011, §6.3a) | s028:p0647, p0663, p0692 | CONFIRMED |
| 3 | 「付きあってませんが！」; "both deny in front of a third party" (P §10 (2)) | s028:p0663 | CONFIRMED, but the first joint denial (s012:p0090) is unlocated in both records |
| 4 | Hb's confession to Sa (P CL-028, EV-019; S-013) | s036:p0249–0253 | CONFIRMED |
| 5 | 「──ずっと好きだった、ひばり」 as Sa→Hb "OBS/FI", "speech" (P EV-020, §6.1) | s038:p0029–0031 | **REVISE** (status NP) |
| 6 | Hb leaves in spring, 「戻ってこない」 (P CL-027; NSO Hb row; P §10) | s016:p0342; s038:p0019 | **REVISE** (omits s038:p0021) |
| 7 | Both nights withheld at the threshold; the adults' accusations are interested OR (P CL-007, DX-07; S-019) | s034:p0207; s038:p0031–0032; s036:p0075, p0093 | CONFIRMED (strengthened) |
| 8 | Rainy night: (a) sexual contact ranked above (b) (P §8.5; "implied adolescent sexual incident", §2, §4.5) vs "do not infer sexual content from 傷物" (S §6.3c) | s034:p0187–0207; s036:p0075 | **UNRESOLVED** (both partly wrong; §4) |
| 9 | 小春 caused the quarrel she defused; her declaration is "a lie by her own later account (s041:p0013)" (P DX-06, CL-006) | s029:p0022; s041:p0013 | **REVISE** (misattribution + constraint) |
| 10 | s041 「追憶」: post-afterword, outside the contents; shows the Sa–小春 relationship began as pretence; "agreed, if 「偽物」" (P §2, §10; S §6.3d) | s041:p0000–0049; s008 | CONFIRMED (facts); **REVISE** (偽物 is 小春's word; time placement) |
| 11 | 「このままじゃいけないよな……」 is N's "last interior line", "SR (FI)", closing the volume; referent = the pending answer (P CL-015, EV-023, §10; S §6.3b) | s039:p0121–0126 | **REVISE** |
| 12 | N's case for Ti (P CL-015; S-005) | s016:p0017–0021 | CONFIRMED (P elides p0019); S's 「八奈見はともかく」 exemption reading **REVISE** |
| 13 | Rico 1-F in V09 vs 1-E in V08; a "new open item" (P DX-01, §11 Q133; NSO) | s016:p0076, p0096 | **REVISE** (V07 omitted; not new) |
| 14 | てぃあら (small ぃ) on the cast page and a diegetic patch answers U11; ruby normalisation INF medium (P CL-035, DX-02) | 7W6; BW9:p0107 | CONFIRMED (upgrade to strong) |
| 15 | 「お兄様に恋をするんです！」 is Kj's prediction about 小春 (P CL-031, DX-04; NSO) | s028:p0071–0075 | CONFIRMED |
| 16 | "Y kicks N repeatedly when Ti is praised" (P §5.2) | s032:p0043, p0051 | **REVISE** |
| 17 | 3P narration tracks the focal agent's naming habits (P CL-002) | s023 passim; s020:p0335–0370; s034:p0120, p0259 | **REJECT** as a generalisation (the p0248 instance stands) |
| 18 | Naming leaks: 温水 in N1; 天愛星さん / 桜井君 in BW 3P (P CL-003) | s028:p0765; BW9:p0028, p0211 | CONFIRMED |
| 19 | Narration 八奈見さん ×3 (P) vs "not a one-off" incl. s014:p0102 (S) | s020:p0969; s022:p0099; s028:p0690; s014:p0102 | P CONFIRMED; S's p0102 is an internal vocative, not a referential leak |
| 20 | Km's growth claim located (P CL-029) | s026:p0044–0046; s039:p0102–0103 | CONFIRMED (as NP) |
| 21 | One strap, given to 小春, later in Sa's pocket (P CL-011, DX-15) | s020:p0345–0349; s036:p0062–0065; s041:p0034–0038 | **REVISE** (identity is INF) |
| 22 | N lies to Kj about the overnight "(implied)" (P CL-008) | s024:p0039–0043 | **REVISE** (explicit) |
| 23 | Ti's "two feeding gestures" (P CL-023) | s034:p0076–0080 | **REVISE** (Y intercepts the spoon) |
| 24 | N's 「もう一人いてくれるといい」 misheard by Ti as an invitation (P DX-09) | s030:p0083–0090, p0108–0109; s032:p0029–0034 | CONFIRMED |
| 25 | Sa's ひば姉 → ひばり shift follows Hb's request (S §1.1) vs precedes it (P DX-10) | s036:p0227; s038:p0027 | S **REJECT**; P CONFIRMED |
| 26 | Hb's 「想い」 referent is Sa; "the U10 HYP is closed" (P CL-034, §10) | s036:p0251; V08_5:s043:p0015 | **REVISE** (INF strong, not closed) |
| 27 | s023 is Sa-focal (P §1.1, CL-001) | s023:p0050, p0055 | **REVISE** (alternating Hb/Sa) |
| 28 | Post-colophon s044–s056 is the 『ガ報』 catalogue; no story weight (P §1.3) | 7WH–7WX | CONFIRMED (all 13 now viewed across the records) |
| 29 | 7W3: "Sk in a dark yukata"; 7WE: Ti's hair drawn back, prose says 下ろしている (P §1.2; S §10) | 7W3; 7WE; s032:p0037; s034:p0025 | P **REVISE**; S **REJECT** |
| 30 | 7WJ blurb is "in an N-like first person" (P §1.3) | 7WJ | **REVISE** |

Counts (30 rows; split rows counted once per verdict): CONFIRMED 13 (incl. the confirmed halves of #12, #19, #25); REVISE 16 (#10 counted as REVISE); REJECT 3 (#17 as a generalisation, S's #25, S's half of #29); UNRESOLVED 1.

### 1.2 Notes on the audited claims (required items first)

**#1–3: Y's 「温水君は私のなんですけどっ?!」 (s028:p0640–0775).** Sequence verified line by line:
- 小春 asks 「確認だけど、八奈見さんは温水君と付きあってないんだよね？」 (p0662); Y answers 「付きあってませんが！」 (p0663).
- 小春: 「じゃあ、私と温水君がホテルに入っても問題ないよね」 (p0665), then 「じゃ、入ろうか」 (p0669).
- Y pries 小春's hand off and says p0672. The listener is 小春; the referent is N.

Attribution and anchor are correct in P, S and NSO. The defect is P's and NSO's "immediately retracted". At p0676 Y says 「いや待って。違うの。そういう意味じゃなくて。ねえ、分かるよね？」. She disclaims *a* meaning, never says which meaning she did intend, and never withdraws 私の. Later she says 「よくないよ?!　よくないけど、そういうんじゃないからね？」 (p0692) and 「うちらそういうんじゃないからね？」 (p0726).

The correct status is SR (disclaimer of category) attached to an unwithdrawn possessive. Write "disclaimed", not "retracted". S's reading — category denied, indifference not claimed — fits the full sequence best.

N's response is split between channels:
- spoken: 「ああ、うん。分かってるって八奈見さん」 (p0680), followed by the club/仮廃部 gloss (p0682);
- narrated: 「俺は八奈見の所有物ではないし、もちろんそんな関係ではない」 (p0681);
- spoken again: 「俺は八奈見さんの自主性に任せてるから……」 (p0729).

小春's 「私、こんなの信じられないんだけど?!」 (p0691) reacts to N's obtuseness, not to Y. Neither record states this.

On P §10 (2), "both deny in front of a third party": correct, but the pattern is older in this very volume. At their first meeting with 小春, N and Y say a joint 「「違いますが」」 (s012:p0089–0090), and neither record locates it.

The denials also differ in kind (INF, moderate):
- Y's are reactive and about status/category (s028:p0663, p0692, p0726).
- N's are proactive and about events or choices:
  - 「ただの友達だって」 to Sa (s020:p0605);
  - 「なにも選んでないのだが」 to Ay (s024:p0078);
  - 「なにもなかったから！」 to Hm (s024:p0122);
  - the narrated 「……なにも起こんなかったな」 (s024:p0004).

**#4–7: the Sa–Hb declarations, Hb's departure, the withheld nights, the adults.**

*Confession.* The Hb→Sa confession (s036:p0249–0253) is confirmed.

*「ずっと好きだった、ひばり」.* This line (s038:p0031) is unquoted and stands inside Sa-focal narration: 「墓まで持っていこうと思っていた言葉…それは二人だけの秘密になった」 (p0029–0030). Its status is **NP**. That it was spoken aloud is INF (strong); P's "OBS/FI … speech" collapses the two.

*Departure.* P and NSO record 「私は春になればここを離れる…二度と会わないかもしれない」 (s038:p0019). Both omit the next beat: 「だが、いつかは笑って戻ってこれる日が来るかもしれない」 (p0021). "Never returns" is therefore Hb's own stated *expectation*, which she qualifies at once. It is not a fixed fact. The s016:p0342 version (「その先も戻ってこない」) is an earlier SR to N, made before the night.

*The nights.* Both are withheld at the threshold, confirmed: s034:p0207 (「ゆっくりと手を重ねた」, then a cut) and s038:p0032 (◇). The present night's frame is also explicit:
- 「──今夜は帰ってこない」 (p0015);
- 「明日の朝まで──私をひば姉と呼ばないで」 (p0027).

*The adults.* Their accusations are strengthened as interested OR. Both fathers make their charges inside an inheritance quarrel:
- Sa's father: 「弘人をだきこんで、義父さんの財産を…独り占め」 (s036:p0083);
- Hb's father: 「親父を抱きこんで財産をくすねよう」 (p0097) and 「婿のあんたに口を出す権利はない」 (p0099).
- Sa's father's 「義兄さんがひばりちゃんに弘人を誘惑させた」 (p0078) is plainly strategic.

P also misses one fact. 小春's intervention is a false alibi as well as a declaration: 「あの日、私も一緒にいて、でもバレるとお母さんに怒られるから黙ってたんです」 (p0115) and 「ヒロくんとひばりはなんでもなくて」 (p0117). This matters: the "pretence" s041 later describes began as a cover story covering the night, not just a romantic claim.

**#8: what the rainy night was. UNRESOLVED; both records adjusted.** The scene details are strongly suggestive (s034:p0187–0207):
- it is autumn; Hb, a 中学生, undresses and puts on Sa's shirt; her underwear is visible (p0199);
- 「……独りだと、寒い」 (p0203);
- her hand trembles 「未知への怖れに」 (p0205);
- 「ゆっくりと手を重ねた」 (p0207), then the cut.

Hb's later FI names 「弘人の信頼と、小春を裏切った罰」 (s036:p0103–0104). Hb's father's 「傷物」 (p0075) carries a conventional sexual connotation. S's instruction "do not infer sexual content from 傷物" under-reads the word.

But P ranks (a) "sexual contact" above (b) "a compromising but non-sexual night" and calls it an "implied adolescent sexual incident". That outruns the evidence. The text cuts at hand contact, and both adult accounts are interested. Hb's "betrayal" is satisfied by the secret night itself, and by the feelings, whatever happened.

Recommended state: OBS on the wording (suggestive; withheld); **UNRESOLVED** on the act. Name (a) and (b) as rivals without ranking them.

**#9–10: 小春, the quarrel, and s041.**

*Attribution error.* P DX-06 says 小春's declaration was "a lie by her own later account (s041:p0013)". But s041 is Sa-focal 3P, and p0012–0014 is narration: 「二人の間ではなにも約束を交わしていない…恋人を装っているだけだ。フリをするという同意すらなく、ただの成り行き」. That is **NP through Sa's focalisation**, not 小春's account. Her own account comes at p0020 (「あの日、私たちが付きあってるって言ったこと」), p0024 (「ヒロくんのことが好きなのは本当だよ」) and p0026 (「偽物でも、私にはそれでいいの」).

*Who says 偽物.* 偽物 is *小春's* concession. Sa answers differently: 「いまのまま、僕と恋人同士でいてくれるかな」 (p0038). His FI is 「始まりがウソだって、本当になればそれでいい」 (p0047), and then comes the unheard 「……これでいいんだよね、ひば姉」 (p0048). S's "agreed, if 偽物" flattens the asymmetry: 小春 accepts a fake; Sa intends it to become real. The directed reading is 小春→Sa love SR (p0024), and Sa→小春 commitment SR (p0038) with an uncertain motive (p0048).

*Placement.* s041 is set in レンゲ season, with 小春 in her ササユリ中 uniform, 「中学生になって」, and 「傷が癒えるにはまだ早く」. That places it in **spring of Sa/小春's 中1**, about half a year after the autumn night and quarrel. P's and NSO's "middle-school years" is too vague. The *public* declaration fell at 小6 (s036); the *private* agreement fell in early 中1 (s041).

*Causation constraint (new).* P has 小春's report contribute to the confrontation. The text constrains this. Child Sa tells 小春 「こないだの夜、ひば姉と遅くまで一緒にいた」 (s034:p0341). Only at the confrontation does 小春 grasp 「つまりその晩、ひばりと弘人は一緒にいた」 (s034:p0344–0347). So her earlier, cut-off report 「ヒロくんとひばりのことだけど──」 (s029) cannot have been about *that night*. It concerned secret meetings she had noticed (s029:p0006).

That her words had consequences is NP (s029:p0019–0025: 「それを悪意というのは、あまりに酷で…自分の言葉がなにを引き起こすのか…分かってはいなかった」). That they "contributed to the confrontation" is INF (moderate). Hb's 罰 is weak support for 小春's role, because Hb's FI names her own betrayal.

**#11: 「このままじゃいけないよな……」 (s039:p0124).** Three errors in P CL-015/EV-023 and §10:
1. *Spoken, not interior.* The line is spoken: 「無意識に呟いた」 (p0125). N says it aloud while sitting beside Km at the 線香花火. It is SR (spoken), not FI.
2. *Not the last line.* p0125 and 「夏はまだ始まったばかりだ。」 (p0126) follow it in the epilogue, and the s041 story text follows the afterword. "Last interior line" and "closing the volume" are false.
3. *Referent.* The immediate frame is 「桜井君たち３人の幼馴染が歩む、それぞれの未来。いつまでもその場に留まってはいられない。」 (p0121–0122), and then the image of Ti's blue tongue (p0123, callback to s034:p0072–0077). The referent "the pending answer to Ti" is plausible (cf. s016:p0030), but it is INF (moderate). A more general "cannot stay where I am" is an equally text-anchored rival, and so is "my state with Y" (the scene of s028).

Km's adjacent self-report sharpens the frame: 「前回の合宿で、小鞠の恋は終わった」 / 「一番変わった」 (s039:p0102–0103).

**#12: N's case for Ti (s016:p0008–0068).** Confirmed, with two notes.
- P quotes p0017–0021 but drops 「人間的な好意と親しみ」. N's own wording grades his feeling as human warmth, not romance, while calling her attractive 「異性としても」. The elision tilts the claim.
- The reasoning is interrupted by Y's LINE message (p0023).

S-005 reads 「八奈見はともかく…答えも出さずに必要以上にイチャイチャするのは避けるべき」 (p0030) as N exempting Y from the rule. The plainer reading is a dismissive "leaving Y aside", i.e. a digression set aside. S's version is a HYP at best; **REVISE**.

**#13: Rico's class.** P DX-01 and NSO present 1-F (s016:p0076 Ｆ組; p0096 １‐Ｆ) vs V08's 1-E as a *new* open item. It is not new. U07 had already opened it (U07 §10.1/D14) and carried Rico as 1-F. The full tri-volume count, verified against the passages:
- **V07:** 1-E ×1 (Rico's self-introduction 「私、１─Ｅの白玉リコです」, s012:p0209) vs 1-F at s014:p0009, p0012 and s015:p0002 (verified), plus s039:p0000 and p0210 (per U07; not re-opened).
- **V08:** 1-E at s036:p0120 (Rico: 「１‐Ｅの応援合戦」) and p0205 (narration). U09's third locus, p0113, carries no class label.
- **V09:** 1-F ×2. The cast page gives no class (「高校1年生。文芸部兼、生徒会書記」).

Totals: **1-F ≥ 7 vs 1-E 3**. NSO should carry it as "open since U07; majority 1-F".

**#14: てぃあら.**
- The cast page 7W6 (viewed) prints 「ばそり・てぃあら」 with a small ぃ, and 「ぬくみず・かじゅ」 with a small ゅ.
- Prose ruby normalises small kana throughout: 佳〘か〙樹〘じゆ〙, 形〘ぎよう〙相, 餃子〘ギヨウザ〙.
- 佳樹〘かじゆ〙 vs かじゅ is decisive, because the canonical small ゅ in Kj's name is not in dispute.
- 7W3's romanisation is "TIARA BASORI".
- In BW9:p0107 the patch 「２年Ｆ組ばそりてぃあら」 is diegetic. 恋川 prepared it, Ti objects only to its being there, and N's narration answers 「たしかにそうだ」 (p0108–0109).

Upgrade the ruby-normalisation inference to **INF strong**; the U11 query is answered.

**#15: Kj (s028:p0066–0075).** The sequence is:
1. 「……当てつけ、ですね」;
2. 「利用しているんです！　そしてこの次にくる展開は──」;
3. 「お兄様に恋をするんです！」.

The subject is 小春, and N replies 「いや、それはない」. This is Kj's speculative OR; it is not evidence about 小春's state. Confirmed.

**#16, #21–23, #26–27: smaller corrections.**
- *#16, the kicks.* Y's kicks fall at s032:p0027, p0043 (after N praises Ti's yukata), p0051 (after N's backhanded "praise" of Y's eating) and p0090. Only one follows praise of Ti. Ti's 「温水さんって、悪い人ですね」 (p0026) is a reproach for having invited Y too.
- *#21, the strap.* At s036:p0064 a 「古びたラバーストラップ…SDキャラ」 falls from Sa's pocket. That it is the strap given to 小春 (s020:p0345–0349; s041:p0034–0038) is INF (moderate). The text never says so, and the character goods are mass-produced.
- *#22, the lies to Kj.* Both lies are explicit, not implied: 「桜井君だよ」 (s024:p0034), and 「そうだよ」 followed by the 口裏合わせ (p0040–0043).
- *#23, the spoon.* Y intercepts Ti's spoon (s034:p0080), so the second "feeding gesture" did not complete.
- *#26, Hb's 想い.* The referent is INF strong, not "closed": Hb's confession establishes Sa as an object of her 好き, and the U10 HYP's rival (小春) is never formally eliminated. Hb even says 「私も、弘人と同じで小春のことが好きなんだ」 (s038:p0001).
- *#27, s023.* The section alternates Hb- and Sa-focal passages, with Hb interiority at p0050 and p0055. Its winter uniform places it in Hb's 中1 spring term, before the autumn night. NSO's timeline omits s023.

**#17: the naming generalisation.** P CL-002 holds that 3P narration "tracks the focal agent's naming habits". It fails as a generalisation:
- the Hb-focal bench scene (s020:p0335–0370) uses 放虎原/桜井 throughout;
- s023 uses the surnames throughout, even in Hb-focal stretches;
- s034's Hb-focal stretch mixes 桜井 (p0120) and 弘人;
- s036 mixes them as well;
- the breakup narration names 「温水たち」 (s034:p0328).

The one defensible instance is s036:p0248, 「ひば姉ではなく放虎原ひばりが」, where the narration *states* its naming function. Keep that as NP and drop the rule.

## 2. Off-list sampling

Five stretches, about 670 lines, chosen to include non-N narration and low-drama material.

**S1. s024, whole section (192 lines; N1 plus an As-focal 3P coda; low drama).**
- The morning after the inn: 「……なにも起こんなかったな」 (p0004).
- Domestic comedy with Kj: N lies explicitly (#22).
- Ay's interrogation: 「なにも選んでないのだが」 (p0078).
- Hm: 「なにもなかったから！」 (p0122).
- The As-focal coda (p0148–0159) explains how Ay and Hm knew. 恋川's source is 「二人の一番仲がいい友達」 (p0148), and she disclosed the weekend. As's FI reads: 「あの二人がここまで急接近するとは想定外…焼塩の気持ちが定まるまでは心地よいぬるま湯に…」.

Neither record uses this As FI. It is the volume's only access to As's strategy about Hm and Ay, and it is a non-N focal stretch. New observation R-009.

**S2. s026, whole section (129 lines; low drama, club life).**
- Km's place has shifted: she now spends time with Y and Hm (p0044–0046), which grounds Km's s039 self-report.
- 死ね ×3 (p0063, p0110, p0124) confirms P's V09 count of five (with s012:p0004, p0011), plus BW9:p0266.
- No romantic content. Ordinary life is well represented here, and P's §5 under-uses it.

**S3. s023, whole section (96 lines; 3P, Hb/Sa alternating).** This is the basis of #17 and #27. The surnames hold throughout. The section shows Hb's role as a protective elder before the autumn night.

**S4. BW-V09, p0001–0121 (3P Ti/恋川 focal).** Text defects:
- 天星愛 for 天愛星 at p0008 and p0019 (typos in the source or extraction; not authorial play);
- 。。 at p0035;
- 3P leaks 天愛星さん (p0028).

Content: 「先日の会長選挙」 (p0011) dates the BW after the election. The patch scene (p0107–0109) is covered at #14.

**S5. BW-V09, p0183–0283 (N1).**
- The photo is taken (p0209–0210, p0238) and recovered (p0279–0280). N's narration: 「結構肉付きよかったよな」 (p0282).
- Y: 「温水君も男の子だねー」 (p0263). Km: 「あの男は昔からそうだ」 (p0271).
- 3P leak 桜井君 at p0211.

The stretch is light comedy. N's narrated appraisal at p0282 is a trait-level datum (the narrator's self-presentation as ordinary-adolescent), and neither record logs it.

Sampling verdict: the records' coverage of plot-bearing scenes is good. Their use of low-drama material (S2) and non-N focalisation (S1 coda, S3) is thin, and two located errors (#17, #27) surfaced only through sampling.

## 3. Illustrations (viewed: 16)

All observations below come from viewing the files with the Read tool.

- **7WK, 7WM, 7WN, 7WP, 7WR, 7WS, 7WT, 7WU, 7WV, 7WW** (end matter; S had not viewed them). All ten are other series or publisher notices:
  - 7WK 変人のサラダボウル10;
  - 7WM 距離にして10℃以下;
  - 7WN 白き帝国7;
  - 7WP されど罪人は竜と踊る0.9;
  - 7WR 獄門撫子此処二在り5;
  - 7WS 冷酷無慈悲な夫と… 2 (ガガガブックスf);
  - 7WT the GAGAGA headline page (media-mix news);
  - 7WU 君と花火と約束と (novel/film guide);
  - 7WV the 8月刊 lineup;
  - 7WW the 第21回小学館ライトノベル大賞 call.

  P's "catalogue, no story weight" is confirmed for every page. No Makeine diegetic content appears.
- **7WX.** The top half is a GAGAGA SHOP ONLINE 「マケイン」×「お散歩ちゃん」 goods ad (描き下ろし全13種, 7/17, six unlabelled line-art figures). The bottom half is the 編集後記 plus the fan-letter address. P described only the ad; S labelled it "GAGAGA SHOP / 編集後記 ad". Each is partial; combined, they are correct.
- **7WJ.** The V09 ad page. The blurb writes 「桜井くん」 in hiragana, whereas N writes 桜井君 throughout. That is evidence *against* P's "N-like first person": it is publisher copy in an approximated voice. The art reuses the cover figure.
- **7W6.** The cast page, discussed at #14.
- **7W2.** Y in an adidas T-shirt with fists raised and pigtails; two faces appear in a reflective panel. Identifying them as 小春 and N is INF (low), suggested by the sweat drop ≈ N's 冷や汗 (s028:p0661). Neither record attempts the identification.
- **7W3.** Ti and Sk together. Sk's visible garment is compatible with the prose 「紫色の甚平」 (s034:p0025); P's "dark yukata" should be revised. In the prose, Ti and Sk **never co-appear**: Sk arrives while Ti and Y are away (s034:p0012–0060). The pairing is non-diegetic, a pin-up composition, and must not be used as scene evidence (R-008).
- **7WE.** Ti is on the left (burst-pattern yukata, laughing behind her hand); Y is on the right (goldfish pattern, strained smile). S sees a discrepancy with 「いつもと違って髪を下ろしている」 (s032:p0037). But the left figure's hair is tucked behind the ear and falls loose behind, which is consistent with 下ろしている; 7W3 draws it the same way. S's discrepancy is **not established** (REJECT).

## 4. Principal–specialist disagreements (adjudicated)

| Item | P | S | Adjudication |
|---|---|---|---|
| 7WX content | GAGAGA SHOP ad | "GAGAGA SHOP / 編集後記 ad" | Both partial: top half ad, bottom half 編集後記 |
| 7WE hair | no discrepancy | discrepancy | P correct; S REJECT |
| Order ひば姉 → ひばり | ひばり first at s036:p0227, before the request | shift follows the s038:p0027 request | P correct. Sa says 「話すのはひばりが初めてだよ」 (s036:p0227), then reverts to ひば姉 (p0243, p0246; s038:p0014, p0026) before the request |
| 傷物 / the night | (a) sexual > (b) | do not infer sexual content | Neither. Suggestive wording is OBS; the act is UNRESOLVED; no ranking (#8) |
| Narration 八奈見さん | ×3 referential | "not a one-off", includes s014:p0102 | P's three loci verified (s020:p0969; s022:p0099; s028:p0690). S's p0102 (「八奈見さん、そんなに俺を見ないでください」) is an internal vocative, a different category. No real disagreement once categories are separated |
| 「八奈見はともかく」 (s016:p0030) | digression | Y exempt from the rule | P's plainer reading preferred; S's is HYP at most |
| Hb→小春 好き (s038:p0001) | weak, affectionate | weak | Agree. SR; romantic reading unsupported |
| p0124 status | SR(FI), last interior line | closing beat, pending answer | Both wrong on status/position (#11). S's referent is as plausible as P's and equally INF |
| 偽物 | 小春's lie (her account) | agreed pretence | Neither: NP via Sa (p0013); 偽物 is 小春's concession (p0026); Sa wants it real (p0047) |

None remain OPEN except the substantive UNRESOLVED (#8), which is a textual indeterminacy, not a P–S disagreement.

## 5. Overreach, omission, NSO and §10

### 5.1 Overreach (P)
- The ranking of the rainy-night readings (#8).
- "The U10 HYP is closed" (#26).
- "Last interior line" (#11).
- The CL-002 naming rule (#17).
- "Immediately retracted" (#1).
- "A lie by her own later account" (#9).

In every case the direction is the same: P turns a strong reading into a closed fact. None of these is a fabrication; each has a locatable anchor that is over-promoted in status.

### 5.2 Omissions (P and/or S)
- 小春's false alibi (s036:p0115, p0117).
- Hb's return clause (s038:p0021).
- s038:p0010 (「自分たちはそれを選ばなかったことを、二人はよく分かっている」), the best anchor for P's own claim that a public couple is foreclosed.
- The first joint denial (s012:p0090).
- Y's spoon interception (s034:p0080).
- As's FI (s024:p0157–0159).
- The V07 evidence on Rico.
- The s034:p0341–0347 timing constraint.
- 小春's 「小春でいいよ」 to Y (s012:p0131), after which Y uses 小春ちゃん (p0133). This address form is relevant to the s028 confrontation's register.

### 5.3 NSO corrections
1. Rico: "new open item" → "open since U07; 1-F ≥ 7 loci vs 1-E 3 (V07 ×1, V08 ×2)".
2. Hb: add 「いつかは笑って戻ってこれる日が来るかもしれない」 (s038:p0021) next to 「戻ってこない」.
3. Y's s028 line: "at once retracted" → "disclaimed (「そういう意味じゃなくて」), not withdrawn".
4. 小春: "girlfriend from the middle-school years" → "public declaration at 小6 (s036, with a false alibi); private agreement in spring of 中1 (s041)".
5. Timeline: add s023 (Hb's 中1 spring); move s041 to the spring after the autumn night.
6. s038:p0031 status: NP (spoken = INF strong).
7. Hb's 想い referent: INF strong, not closed.
8. Ti/Sk: drop any use of 7W3 as co-presence evidence (if carried).

### 5.4 The §10 corpus-end note
P's §10 is a reasonable synthesis, but it has three problems.
1. It is built partly on #11. The corpus does not "close" on 「このままじゃいけないよな……」. Its last story text is Sa's 「……これでいいんだよね、ひば姉」 (s041:p0048), which is a better closing image for the Sa–Hb–小春 arc, and the epilogue's last line is 「夏はまだ始まったばかりだ。」.
2. It states Hb's departure as permanent (#6).
3. It presents N's direction toward Ti as more settled than s016 allows. N's own grading there is 「人間的な好意と親しみ」, interrupted by Y, and s028 leaves Y's possessive unwithdrawn.

A corpus-end note should state, neutrally, that **no N-directed romantic resolution exists at corpus end**. Three pressures are documented: Ti's confession pending, Y's s028 outburst, and N's spoken 「このままじゃいけない」 beside Km. There is no textual ranking among them.

## 6. Prediction scoring

### 6.1 Entering predictions CA-PRED-U12-01…20 (P: 12 HIT / 3 PARTIAL / 5 MISS)

Changes:
- **08 PARTIAL → HIT (contestable).** The prediction asks for a "question about status, address or meetings". Y's 「……温水君、これってどういうこと？」 (s032:p0025) is put directly to N about Ti's unexpected presence, which is a question about a meeting. The aborted probe (s014:p0149–0152) adds weight. A strict reader could hold that p0025 asks about the situation, not about Ti, so it is marked contestable.
- **11 PARTIAL → MISS.** The falsifier is "no mention" of Kj's 受験 or Tsuwabuki ambition. A search of V09 for 受験 finds no instance concerning Kj; 「勉強」 (s014:p0170) is not 受験. By its own falsifier this is a MISS.
- **17 HIT (weak) → PARTIAL.** None of the enumerated activities (部誌, writing, 合宿, club trip) occurs on page. The 夏合宿 is only planned (s039:p0099–0118), and the 「文芸部の花火大会」 (s039:p0008) is a social outing under the club's name. Since "beyond meeting" is met loosely, PARTIAL rather than MISS.
- **Confirmed unchanged:** 06 MISS (no spoken 天愛星さん anywhere in V09 or BW; verified). 15 HIT: spoken N↔Y address is unchanged; the narration leaks (#19) are not address forms. 18 PARTIAL.

**Corrected: 12 HIT / 2 PARTIAL / 6 MISS.**

Calibration-eligible HITs: 02, 03, 08, 09, 14, 19, 20 = **7** (17 out, 08 in). 08 is contestable, and 20 is an absence-based HIT of modest information. A conservative eligible count is **5 firm + 2 soft**.

### 6.2 Carried predictions (P: 10 HIT / 3 PARTIAL / 6 MISS / 1 NT)

Definitions were checked against the U10 and U11 records:
- **U10-24 MISS → PARTIAL.** インターハイ is referenced (s039:p0088), so the stated falsifier ("no reference") is not met. The specific outcome is not shown.
- **U10-27 MISS → NOT TRIGGERED.** Km's 進路 is never discussed on page with N present. P's basis, "not known to N (s028:p0007)", is an absence without opportunity.
- **U10-29 PARTIAL → MISS.** The 夏合宿 is planned, not held (s039:p0099–0118). The prediction required it to occur, and its falsifier field gives no partial-credit route.
- **U10-31 PARTIAL → MISS.** Kj's 受験 is absent (as in PRED-11). Study alone does not meet the prediction.
- **U10-36 HIT → NOT TRIGGERED.** There is no Yk-focal passage at all, so the condition never arises. A non-occurrence of the trigger cannot score a HIT. It was already [LATENT-RISK]-excluded.
- **U10-32 stays MISS.** Note that its falsifier is ill-formed (it does not specify an observable).
- **Confirmed:** U11-14 HIT (Hb on page at Tsuwabuki's perimeter, s020:p0013–0019); U11-16 MISS; U11-17 MISS; U11-18 NT.

**Corrected carried tally: 9 HIT / 2 PARTIAL / 6 MISS / 3 NT** (20).
- HIT: U10-23, 26, 28, 30, 33, 34; U11-13, 14, 15.
- PARTIAL: U10-24, 35.
- MISS: U10-25, 29, 31, 32; U11-16, 17.
- NT: U10-27, 36; U11-18.

Low-information or excluded among the HITs: U10-30, U10-33, U11-13.

P's carried-prediction lesson stands: format and resolution predictions missed throughout. Add a second lesson: absence-based predictions ("X is not addressed") need an explicit opportunity condition, or they inflate HIT counts (U10-27, U10-36).

## 7. New observations

- **CA-CL-U12-R-001 (OBS; continuity).** Rico's class in the three volumes: 1-F ≥ 7 loci vs 1-E 3 loci.
  - V07: 1-E at s012:p0209 (self-introduction); 1-F at s014:p0009, p0012, s015:p0002, s039:p0000, p0210.
  - V08: 1-E at s036:p0120, p0205.
  - V09: 1-F at s016:p0076, p0096.

  The question has been open since U07. U09's locus s036:p0113 is unlabelled. Status: UNRES (authorial inconsistency); majority 1-F.
- **CA-CL-U12-R-002 (INF strong).** Prose ruby normalises small kana. Evidence: 佳樹〘かじゆ〙 against the cast page's かじゅ; also 形〘ぎよう〙, 餃子〘ギヨウザ〙. So the prose cannot settle てぃあら vs ていあら. The cast page (7W6) and the diegetic patch (BW9:p0107) settle it as てぃあら.
- **CA-CL-U12-R-003 (OBS/NP).** s041 is placed in the spring of Sa/小春's 中1: レンゲ, the ササユリ中 uniform, 「中学生になって」. The private agreement post-dates the 小6 public declaration by about half a year.
- **CA-CL-U12-R-004 (INF moderate).** Timing constraint: 小春's s029 report cannot have concerned the rainy night, because she learns of that night only at s034:p0344–0347.
- **CA-CL-U12-R-005 (OBS).** 小春's s036 intervention includes a false alibi (p0115) and a denial on Hb's behalf (p0117). The "pretence" began as a cover for the night.
- **CA-CL-U12-R-006 (SR).** Hb qualifies her non-return at once: 「いつかは笑って戻ってこれる日が来るかもしれない」 (s038:p0021).
- **CA-CL-U12-R-007 (OBS).** 「このままじゃいけないよな……」 (s039:p0124) is spoken aloud (「無意識に呟いた」) beside Km. It is followed by p0125–0126 and by s041. It is neither interior nor final.
- **CA-CL-U12-R-008 (OBS).** 7W3 pairs Ti and Sk, who never co-appear in the prose (s034:p0012–0060). The pairing is a non-diegetic composition.
- **CA-CL-U12-R-009 (NP/FI, As-focal).** As's FI (s024:p0157–0159) gives her stance on the Hm–Ay situation: she would keep the comfortable ぬるま湯 until 焼塩's feelings settle. The leak chain runs through 恋川 (p0148). This is the only non-N interior on the Ay/Hm line in V09.
- **CA-CL-U12-R-010 (OBS).** The 7WJ ad blurb writes 「桜井くん」 in hiragana, unlike N's invariant 桜井君. It is publisher copy, not N's voice.
- **CA-CL-U12-R-011 (OBS).** Sa's single 「ひばり」 at s036:p0227 precedes Hb's request (s038:p0027) by two scene-beats. Sa reverts to ひば姉 at s036:p0243, p0246 and s038:p0014, p0026. The address shift is initiated by Sa first and then requested by Hb.
- **CA-CL-U12-R-012 (OBS).** Y's possessive at s028:p0672 is disclaimed, not withdrawn (p0676, p0692, p0726). Y never states the intended meaning, and N supplies the club reading himself (p0682).
- **CA-CL-U12-R-013 (INF moderate).** Asymmetry of denials. Y denies reactively, about category (s028:p0663, p0692, p0726). N denies proactively, about events and choices (s020:p0605; s024:p0004, p0078, p0122). Both deny jointly at s012:p0090.
- **CA-CL-U12-R-014 (OBS).** The 3P naming practice is not governed by focal habit (s023 passim; s020:p0335–0370; s034:p0120 vs p0259; s034:p0328 「温水たち」). The one explicit metanarrative naming beat is s036:p0248.
- **CA-CL-U12-R-015 (OBS).** 7WX combines a goods ad with the 編集後記. All 13 post-colophon images (7WH–7WX) are now viewed across P, S and this review. None carries Makeine diegetic content except the 7WJ ad and the 7WX goods art.

## 8. Coverage statement

What I did is stated in §0. In addition:
- The V09 reading copy was checked at every locator cited in §§1–7, with surrounding context.
- Five off-list stretches were read in full (§2).
- The BW-V09 reading copy was read at p0001–0121 and p0183–0283, plus targeted lines (p0107–0109, p0266).
- Sixteen images were viewed.

I did not re-read V09 end to end. Some locators come from earlier units and were taken from their records without re-opening: V07 s039:p0000 and p0210 (from U07). I did not open any other unit's reading copy beyond the V07/V08 passages named in §0. Search over the reading copies used grep restricted to `02_reading/V09` and `02_reading/BW-V09`.

## 9. Exposure notes

No specific recognition of V09 or BW-V09 events occurred during reading. Nothing in this review rests on recall. Every claim above is located in the text or images.

Two caveats:
1. My priming came from P, S and NSO. I read them first, as the task required, and this may have shaped which passages I opened. The off-list sampling (§2) was the mitigation, and it surfaced two independent corrections (#17, #27).
2. The model family is shared with P and S. Agreement between us is weaker evidence than agreement across model families.

Earlier-record access was limited to: `04_units/U07_V07/UNIT_RECORD.md`, `U09_V08/UNIT_RECORD.md`, `U10_V08_5/UNIT_RECORD.md` and `U11_ARTWORKS/UNIT_RECORD.md` (sections as listed in §0); a Rico-class grep of the eleven permitted UNIT_RECORD paths; and `05_cumulative/NEUTRAL_STATE.md` / `ANALYTIC_STATE.md`.
