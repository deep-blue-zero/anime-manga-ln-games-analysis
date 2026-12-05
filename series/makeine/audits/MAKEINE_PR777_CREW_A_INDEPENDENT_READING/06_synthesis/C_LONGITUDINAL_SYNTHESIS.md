# Crew A — Deliverable C: Longitudinal synthesis of the admitted corpus (U01–U12)

Identifiers (CA-SYN-NNN, and the unit IDs cited) are Crew-A only and carry no canonical authority. Locators are `<KEY>:sNNN:pNNNN` against `CA/02_reading/<KEY>/part*.txt`; V05 locators are line-level (degraded witness, §1.3). Status tags: OBS = OBSERVATION · SR = SELF_REPORT · NP = NARRATOR_PRESENTATION · OR = OTHER_REPORT · INF = INFERENCE · HYP = HYPOTHESIS · EVAL = EVALUATION · UNRES = UNRESOLVED. Abbreviations follow the unit records: N 温水和彦; Y 八奈見杏菜; Yk 焼塩檸檬; Km 小鞠知花; Kj 温水佳樹; Ti 馬剃天愛星; Sk 志喜屋夢子; Hb 放虎原ひばり; Sa 桜井弘人; Tk 月之木古都; Tm 玉木慎太郎; As 朝雲千早; Ay 綾野光希; H 袴田草介; Hm 姫宮華恋; Rico 白玉リコ; Gon 権藤アサミ; Am 甘夏古奈美; Ko 小抜小夜; BWA = BW-ARTWORKS.

## 0. Author identity, exposure and coverage

**CA-SYN-001 — Author.**
- Author: Claude Opus 5.5 (`claude-opus-5-5`), a Claude Code subagent acting as DEEP_SYNTHESIS author for deliverable C.
- Context: a fresh context launched by the Crew-A coordinator. It was compacted once, after U06 and part of U07. Work continued from located working notes kept at the end of this file. Those notes are retained as the appendix.
- Revision: rev. 1 follows the independent review `06_synthesis/SYNTHESIS_REVIEW.md`. Changes are marked "rev. 1" in place; see "Review disposition" and "Revision log" before the appendix.

**CA-SYN-002 — Exposure.**
- I have general training familiarity with the franchise: its premise, the principal names and roles, and the existence of an anime adaptation of the early volumes.
- While reading the records I recognised no specific content of V07–V09, V08.5 or the bonus pieces.
- Nothing latent is used as evidence. Every claim below rests on a unit record, the cumulative state files, or a reading-copy line I re-opened.
- Barrier event (recorded, not used): the harness injected into my context the project instruction file of `<LOCAL_ANALYSIS_ROOT>\`. It contains AV-tooling routing text only, with no Makeine content. I did not open anything under that tree, any git repository, Crew-B, the web or PR #777.
- Same-model caveat: every unit participant and this author belong to one model family. Agreement between unit principals, specialists, reviewers and me is therefore weaker corroboration than cross-family agreement would be.

**CA-SYN-003 — Coverage.**

Read in full:
- `PARTICIPANT_BRIEF.md`, `tools/SYNTHESIS_PROMPTS.md`, `A_SOURCE_AND_EXECUTION_MANIFEST.md` and `03_concordance/CONCORDANCE.md`;
- `05_cumulative/NEUTRAL_STATE.md` and `ANALYTIC_STATE.md`;
- the UNIT_RECORDs of U01–U10 and U12, end to end.

Read with one omission:
- U11's UNIT_RECORD. The per-page rows of the REF-ARTWORKS classification table (record lines 421–485, art-book pages s062–s125) were not read. Its reconciled counts, prose determination, paratext facts and dispositions were read.

Consulted for verification:
- reading copies under `02_reading/<KEY>/`, opened by exact path for anchor re-verification (§0 method below).

Not consulted:
- PRINCIPAL, SPECIALIST and REVIEW files. I relied on the dispositions as integrated in each UNIT_RECORD.
- `01_extraction/`.
- Any image. Every statement about illustrations is therefore the unit records' report of their own viewing (OR-of-record), and none carries motive.

**CA-SYN-004 — Method and limits.**
- This is a secondary synthesis. I did not re-read the primary texts in full.
- Verification of quoted anchors:
  - every Japanese anchor quoted with a locator was checked mechanically against the reading-copy line (substring match after ruby stripping and width normalisation);
  - failures were corrected by hand, or the anchor was dropped;
  - quoted anchors without a locator were searched across all reading copies and found; the exceptions are four image-only texts (two plate labels, a ガ報 blurb, a colophon year), which are marked as per-record and not re-viewed;
  - claims carried from unit records without a quoted anchor inherit those records' verification.
- Counts and frequencies (address tallies, 死ね tokens, comic-close ratios) are inherited from the records and are single-coder where the records say so.
- Where a record's REVIEW disposition corrected a principal claim, I use only the corrected form. Examples:
  - 「心は半分取られた」 (V01:s035:p0125) concerns 草介, not N (U01 RV-13);
  - the financier is N's 菓子折り (U03 RV-11);
  - N declined As's GPS (U02);
  - the 泥棒猫 in V07 is Rico's sister (U07 RV-11);
  - Y's V09 outburst is disclaimed, not retracted (U12 row 1).

## 1. Corpus frame

**CA-SYN-005 — Units in reading (publication) order.** The dates are each witness's 底本 date (manifest §2). Story time is INF from the unit records.

| Unit | Witnesses | Published | Story time | Note |
|---|---|---|---|---|
| U01 | V01 + BW-V01 | 2021-07-26 | Yr1, about 13 days before the summer break (July) | 1-C; the founding rejection |
| U02 | V02 + BW-V02 | 2021-11-23 | Late August → first day of term 2 | Yk's loss to As |
| U03 | V03 + BW-V03 | 2022-04-24 | 14 Oct → early Nov | Club succession; Km 部長 |
| U04 | V04 + BW-V04 | 2022-10-23 | Mid-Dec → 27 Dec (N turns 16 on 25 Dec); BW-V04 is Y's birthday, 29 Nov | Tk–Sk; Ti enters |
| U05 | V05 + BW-V05 | 2023-03-22 | About 3 Feb → 15 Feb | Kj's Valentine; **degraded witness** |
| U06 | V06 + BW-V06 | 2023-12-23 | Late Feb → 1 Apr | Seniors leave; Yk's race |
| U07 | V07 + BW-V07 | 2024-07-23 | Apr → about 13 May, yr2 | Rico; wedding caper |
| U08 | SSS | 2024-07-23 | **Retrospective:** every datable piece lies in yr1 (V01 camp → 1 Apr) | 44 works; BW-V01…06 collected in revised form |
| U09 | V08 + BW-V08 | 2025-05-24 | 25 May → 24 Jun, yr2 | Election; Ti's confession (23 Jun) |
| U10 | V08.5 + BW-V08_5 | 2026-01-31 | Mostly late Jun–Jul yr2. **Retrospective pieces:** W5 (week of 6 Jun), W11 (yr1 May, before V01), W3 (大みそか, year unknown); W15 possibly 13/20 Jun | 20 works |
| U11 | BW-ARTWORKS (+ REF-ARTWORKS paratext) | 2026-01-26 (BWA) / 2026-01-31 (art book) | Yr2 after 24 Jun, answer pending | The only qualifying prose is BWA s001 |
| U12 | V09 + BW-V09 | 2026-07-22 | Summer yr2, after the 1学期 期末 | Sa–Hb–小春 trio; corpus end |

**CA-SYN-006 — Retrospective placements matter for every developmental claim (OBS + INF).**
- The SSS (U08) is published after V07 but set wholly in year 1. Its facts are interstitial texture, not year-2 states (U08 §3). Its afterword frames the SS as 「特別ではない普通の日々」 against the main line's 「特別な事件」 (SSS:s093:p0006; paratext).
- V08.5's W11 is antecedent: Y and H before V01 (「私まだ高１なんですが」 V08_5:s028:p0022). Its facts are dispositions, not development (U10 §3.7).
- Section bands in the SSS (1巻…6巻) are publication groupings, not story time (U08 §10).
- BW pieces and post-afterword stories also displace time:
  - V08's s041 is an analepsis to 体育祭 day (U09 row 17);
  - V09's s041 「追憶」 jumps back to Sa's and 小春's 中1 spring (U12 §8.3).

**CA-SYN-007 — Witness defects that bear on interpretation.**
1. **V05 is a converted, print-derived witness** (manifest §5):
   - line-level locators;
   - ruby readings detached onto separate lines;
   - emphasis dots as detached runs;
   - dropped 叱 glyphs;
   - a spine of s000–s003 only.

   V05 locators such as `V05:s002:p0719` are line indices. Anchors from V05 are shorter and less stable than elsewhere.
2. **BW vs SSS.** BW-V01…06 and their SSS states are one witness, not two. Agreement between them is not corroboration.
   - 81 of 874 paragraphs differ, almost all in house style.
   - Km's ellipses are trimmed from 14 to 7 in SSS s025 only. No characterisation claim may rest on this (U08 §9).
   - BW-V07 is text-identical to its BW-SSS witness.
   - BW-V05-ALT duplicates BW-V05 (manifest).
3. **Ruby normalises small kana** in the reading copy. Ti's name is rubied 天愛星〘ていあら〙, but the non-ruby witnesses settle it as **てぃあら**:
   - the cast page;
   - the 7W3 label;
   - the diegetic patch 『２年Ｆ組ばそりてぃあら』 (BW-V09:s001:p0107; U12 §7.2).
4. **The art book (REF-ARTWORKS) is image-only paratext.** It contains no qualifying prose. Its unpublished plate states (湯気なし, KEEP OUTなし) and 差分 must never be cited as novel illustrations (U11 §10).
5. **Typos and slips** that a careless reader could weaponise:
   - 天星愛 (V08_5:s032:p0038; BW-V09:s001:p0008);
   - なぜが for なぜか (V09:s028:p0475);
   - the BW-V01 colophon year 2020, an image-only colophon reported by U01 and not re-viewed by me (UNRES);
   - continuity variants (§8).

## 2. Literary construction across the corpus

### 2.1 Perspective and interiority access

**CA-SYN-010 — From a fenced first person to a distributed narration (OBS; trajectory INF).**

*Phase 1: N holds the main line; others get fenced intermissions (V01).*
- In V01 the numbered chapters never leave N's perception (U01 CL-002).
- Other minds are fenced into three labelled third-person Intermissions: Y-focal s018, Ko-focal s026 and Sk-focal s032.
- Y's interior appears once, with bite: 「あの男の反応はどうにも気に入らない」 (V01:s018:p0007).

*Phase 2: third person breaks into the chapters (V02–V06).*
- V02 places an unlabelled Yk-focal passage inside 4敗目 (V02:s034).
- It ends on an N-absent line that turns the chapter title into the last sentence: 「そして焼塩檸檬は口を開いた」 (V02:s034:p0392).
- From then on the non-N share grows:
  - V03: a Tk-focal epilogue, plus Gon- and Am-focal pieces;
  - V04: five non-N sections, including the Tk-focal night of Sk's kiss;
  - V05: six non-N sections;
  - V06: the Tk-focal insert and Yk's dawn insert.
- These are the passages that hold the corpus's weightiest reader-only disclosures (U04 §2; U06 notes).

*Phase 3: the device becomes routine and hands entire plot lines to other focalisers (V07–V09).*
- V07 has four non-N sections (U07-002).
- The SSS has eleven wholly third-person works out of 44 (U08 §2).
- V08 has four third-person sections. All four concern the council or class 2-C, and none is Kj-focal (U09 §3).
- V08.5 has thirteen third-person works out of 20 (U10 §2).
- V09 tells its central subplot (Sa, Hb and 小春 as children) through Intermissions and long third-person blocks. It closes on a Sa-focal coda placed after the afterword (U12 §3).

**CA-SYN-011 — There is never a non-N first-person narrator (OBS).**
- Across 12 units, every first-person **narrator** is N. The other perspectives are always third person (U08 D-01; U10 pred 03).
- Embedded first-person documents by others do exist, but they are texts N reads or that are quoted, not narration. Examples:
  - Y's written 面談報告 in her own first person, (V07:s020:p0089–0103), which N then reports having 「読み終えた」 (V07:s020:p0106);
  - Kj's fiction (per deliverable E DX-121; not re-verified here) (rev. 1, CA-SR-014).
- The third-person narration is also not a neutral voice:
  - it borrows N's tsukkomi register (U07 R-003);
  - it applies the series label 「負けヒロインたちは湯気に心を濡らしつつ」 (SSS:s015:p0045);
  - it moralises (U08 S-006).
- Its naming is not governed by the focal agent's habits.
  - The U12 principal's rule that "3P narration tracks the focal agent's naming habits" was withdrawn at review (U12 §3 item 6; R #17).
  - In V09:s023, surnames hold through Hb's and Sa's focal stretches alike.
  - The one explicit naming beat is metanarrative: 「ひば姉ではなく放虎原ひばりが」 (V09:s036:p0248).
  - This should not be re-derived as a rule. It is distinct from U01's CL-002 about main chapters (rev. 1, CA-SR-O-04).

  "Non-N section" is therefore a claim about perspective, not about independence.

**CA-SYN-012 — The interiority economy is rationed where it matters most (OBS, structural; EVAL of design).** *(Revised, rev. 1.)*
- Distribution widens over the corpus. Yet **no interior passage states what any of the three club heroines feels toward N**.
- Interiors *about* N do exist. They are scarce, unevenly distributed, and comic or undecided in kind. "Withheld" in this synthesis means "not stated in any interior", not "no interior about N exists".

*Yk (one located interior bearing on N, in V06).*
- The V06 dawn insert is Yk-focal (V06:s023:p0542–0639; U06). Inside it, three things bear on N:
  1. Her free indirect interior names the motive for her contest with N only as 「ただのエゴで。自分にすら分からない不確かな感情で」 (V06:s023:p0561). FI. The feeling's object is **unnamed**. That it bears on N is INF from context: Km's 「温水と勝負、するんだな」 (p0564) and 「なんで温水、なんだ」 (p0576).
  2. Her **spoken** answer 「あたしにも──分かんない。なんでぬっくんなのか」 (V06:s023:p0578). SR, not interior.
  3. Her **spoken** denial to Km, 「ぬっくんのことは友達として好きだけど、恋愛感情とかそういうのはないよ」 (V06:s023:p0617). SR.
- U06 (D01, l.307) reads the interior as conceding an unnameable feeling that tempers a clean denial. I adopt that reading; the narrower rival (egoism about the club and the race only) stays live.
- After V06, no Yk interior **about N** appears. V08.5's Yk-focal interior concerns Ay (「あたしのことを──好きだった」, V08_5:s012:p0049) and Sk's perfume (U10 R-011, which is V08.5-scoped). V09 has no Yk-focal passage (U12 §4.5).
- My own check found no Yk-focal interior about N before V06 either. V02's Yk-focal passage (V02:s034) and V04's Yk/Ti Intermission (V04:s023) render her toward N in speech and from outside only. This check was a scan of narration lines naming both of them, not a full read.

*Km (none located).*
- Km's focal interior is given about Tm: 「かつて好きだった」 (V08_5:s033:p0181).
- In V03, the line about Tm's kindness wounding her (V03:s033:p0090) belongs to N's first-person narration. It is NP, not Km-focal.
- No Km interior about N was located:
  - U10 R-011 covers V08.5;
  - my scan of narration lines naming both Km and N covered V03–V09, SSS and the BW pieces of V07–V09;
  - Km's statements about N in V06 are **speech** inside Yk's focal section: 「気になって」 within a denial (V06:s023:p0632, p0635).

*Y (several interiors about N, none declarative).*
- V01, Y-focal Intermission. 「あの男の反応はどうにも気に入らない」 (V01:s018:p0007) and 「これであいつも私の料理を認めざるをえまい」 (p0011): pique and rivalry over her bento.
- V07, first-person written report (an embedded document, so SR rather than narrator-granted interior): 「温水君を素敵だとか、よほど切羽詰まっているとしか思えません」 (V07:s020:p0089).
- V08.5 W20 is Y-focal and is the corpus's densest Y interior about N:
  - she reads him: 「こういうときの温水はなにかを隠しているのだ」 (V08_5:s048:p0068);
  - she is relieved without a stated reason after concluding that nothing happened with Yk: 「八奈見はなぜか安堵しつつ」 (p0075);
  - she misreads a hand-touch as an approaching 「イベント」 (p0082, p0087);
  - she infers that N chose and kept the もなか for her alone (p0119). U10 records this as **Y's** over-reading, since N bought it 「家の土産に」 (p0105; U10 C18).
- The same piece has Y mutter 「私、なにやってんだろ」 (V08_5:s048:p0031) after leaving Yk and Km. U10 CL-009 notes that no romantic attribution is stated.
- None of these interiors names a feeling toward N. The closest, 「なぜか安堵」, marks its cause as unknown inside the very sentence that reports it, and the scene is played as comedy. Y's interior elsewhere deflects onto food and dieting (「それはダイエット中だったんです」, V08_5:s015:p0035).

**Conclusion (EVAL).**
- The ambiguity of Yk→N, Km→N and Y→N at corpus end is **at least partly produced by focal design, not by balanced evidence** (U10 §3.3, adopted, here extended beyond V08.5 with the scoping above).
- The design is a pattern of access:
  - interior is granted around N (Y's comic reading of him; Yk's unnamed feeling);
  - interior is granted about other objects (Km and Tm; Yk and Ay);
  - but it is never granted at the point of declaration.
- Any interpretation of those directions must name this as a limit, not treat silence as a finding.

**CA-SYN-012a — N's narrating position is retrospective, but this is stated only once (OBS).**
- N's first person usually reads as near-contemporaneous.
- One bonus story states its retrospective standpoint outright: 「──この１か月後、俺は天愛星さんに告白されることになる。」 (BW-V08:s001:p0149).
- No main volume makes the narrating time explicit.
- So N's narration in V08 is written from after the confession, at least in that bonus story's frame. This is compatible with his withholding of the 人影 until the next day's retrospection (CA-SYN-013).
- Whether a retrospective N "knows more than he says" elsewhere is UNRES. Nothing beyond this one prolepsis licenses reading foreknowledge into his narration.

### 2.2 Disclosure and withholding

**CA-SYN-013 — A graded system that becomes more elaborate (OBS).** U02 named four grades. Each recurs and later units add forms.
1. **Withheld from everyone.**
   - Yk's わがまま to Ay: 「二人だけの小さな秘密」 (V02:s034:p0388–0391).
   - The present night of Sa and Hb, cut at ◇ (V09:s038:p0032).
2. **Withheld from N but given to the reader.**
   - Tk enrolled N in April (V03:s037:p0023).
   - Kj chose to let N go on misreading: 「お兄様に、このまま誤解していてもらおうと」 (V05:s002:p0946).
   - Km's Tokyo intention, given to Tm only: 「ここだけの、話」 (V08_5:s033:p0177).
   - The bed party held while N sleeps (V08.5 W19).
3. **Withheld by N from characters.**
   - From Yk in V04: 「──全然、知らなかった」 (V04:s026:p0201).
   - Rico's secret in V07, given to the girls only under the SD-card threat (U07 §4.3).
   - In V09, an explicit lie to Kj: 「桜井君だよ」 (V09:s024:p0034).
4. **Withheld by N from the reader.**
   - Air-hockey scores, 「あえてここには記さない」 (V08:s024:p0004).
   - 「詳細は省くが」 (V07:s024:p0475).
   - The 人影.

**Forms added later.**
- *Two-layer withholding.* The V08 confession scene mentions no figure. Only next-day retrospection supplies 「目の前をチラついた人影」 (V08:s039:p0281), and adds 「まだなにも分からない」 (p0282) (U09 R-001).
  - The word is one of three 人影 loci in V08 (U09 R-002), and all three bear on any adjudication of the unnamed one:
    1. Y in the bookshop, 「見慣れた人影」 (V08:s016:p0132), identified at once by her greeting (p0133);
    2. the figure outside N's house (V08:s030:p0007), which N's narration takes to be Sk (p0008, INF);
    3. the unnamed one (s039:p0281).
  - Citing only one of the earlier two would tilt the item. It stays unranked (rev. 1, CA-SR-O-02).
- *Threshold withholding* of two nights in V09. The rainy night cuts at 「ゆっくりと手を重ねた」 (V09:s034:p0207–0208). Its only "accounts" are the fathers' interested and opposed reports inside an inheritance quarrel (U12 §3).
- *Cut-offs.* 小春's report is broken off at 「ヒロくんとひばりのことだけど──」 (V09:s029:p0022).

**CA-SYN-014 — Dramatic irony against the narrator escalates (INF, strong).**
- In V01, irony is local, and N is the butt of small factual reversals. Example: Y's 「誤差みたいなもの」 about an expired can (V01:s018:p0012–0015) turns into N's 「旨っ！」 (U01).
- From V05 on, the irony is structural. Decisive facts about the people nearest N are disclosed to the reader and never to him:
  - Kj's exploitation of his misreading;
  - Km's Tokyo plan;
  - the fact that Yk's only interior bearing on him (V06:s023:p0561) is undecided and names no object;
  - Ti's in-scene jealousy of Sk just before her confession (「ここにいる私より、先輩のこと考えているんですね」, V08:s036:p0475);
  - the Sa/Hb history that N summarises only as 「一組の男女が別れ、一人の女性が心を痛めた」 (V09:s039:p0078).
- This is the basis of interpretation I1 (§9).

### 2.3 Comedy

**CA-SYN-015 — Stable mechanics (OBS).**
- *Split tsukkomi.* N's spoken compliance is set against a narrated retort: 「もちろん噓です」 (V01:s015:p0007). It survives into BWA, where 「もちろん偶然だ。うん、偶然」 (BW-ARTWORKS:s001:p0074) is answered by the unspoken 「うん、見てました」 (BW-ARTWORKS:s001:p0087).
- *Misreading as engine.* The V01 rumour is built from N's own voiced lines (U01 CL-006). V05 runs on N's misreading of Kj. In V07 each misreading enlarges the conspiracy (U07-005).
- *The choral diagnosis 「そういうとこ」.* It begins as Y's 「そーゆーところじゃないかな」 (V01:s017:p0362) and spreads to at least five speakers by V08 (U09 §7.2). In V09 it becomes a duet: 「「そういうとこだよ温水君！」」 (V09:s028:p0699).
- *Closing bathos.* Pieces end on a revealed food, money or vanity motive (U08 S-021).

**CA-SYN-016 — The deflation rule is real but is progressively qualified (OBS + EVAL).**
- Through V06, every romantic peak is comically deflated (U06-007, EVAL).
- From V07 on, bathos stops cancelling sincerity. Rico's break-in confession sits inside a tearful love story (U07 §3).
- V08.5 ends six of its 20 works on an earnest or elegiac note (U10 §3.6).
- BWA ends on Ti's undeflated whisper 「二人の時だけでお願いします」 (BW-ARTWORKS:s001:p0102).
- In V09, comedy works as **deniability** around erotic expectation (U12 §3 item 7) and then gives way to family drama: land, lineage, a 婿 plan. The afterword calls this 「いままでと少し違うテイスト」 (V09:s040:p0008; paratext only).

### 2.4 Embedded texts, titles, labels

**CA-SYN-017 — Embedded texts rhyme with the frame; none is a key (OBS; mappings HYP).**

The texts:
- Km's stories;
- Y's serial 『君におはよう』. Its title dates from V02, its Ａ子 / ××君 roles from V03, and it is still running in V08 (V08:s039:p0050–0088). In V08, ××君 is someone only 「私だけ」 can put up with (V08:s039:p0080);
- Yk's poem (V06);
- Kj's 『出来の悪い邦画』-style fiction (V05);
- Rico's 時代小説 with its name echoes (V07:s039:p0054–0130).

What they do:
- Each invites a mapping onto the frame.
- Each mapping stays HYP, because no character states it and N declines to comment (U07-003).
- The newspaper's Ａ子 in V08 echoes Y's alias, not the reverse (U09 row 23).

**CA-SYN-018 — The 敗目 frame outlives the premise (OBS + INF).**
- Every main volume keeps its 敗目 chapter headings, including V08, whose climax is a confession that is neither won nor lost.
- The word 負けヒロイン does not occur in V08's narrative (U09 pred 17 MISS).
- In V09 the 敗目 heading 「残響」 covers a breakup and a mutual declaration.
- The label survives as a structural signature after its literal content has gone. See §3.

## 3. Thematic and genre development

### 3.1 The 負けヒロイン premise: from label to ethic to residue

**CA-SYN-020 — Stage 1: genre literacy as N's tool (V01; OBS + NP).**
- N enters as a reader of romcoms. He says 「伊達に幾多のラブコメを読んできた」 (V01:s013:p0007) and pins the label on Y as soon as she loses.
- The losses come before the story. N is a witness who appraises them in genre terms. He even labels Yk before her loss (U01 notes).
- The first counter-move already contests his authority to decide. Y says 「そんなん私が決めることだし！」 (V01:s035:p0022).

**CA-SYN-021 — Stage 2: loss acknowledged, not reversed (V02–V03; OBS + INF).**
- V02 resolves Yk's arc by acknowledgement. Yk says 「好きだよ、光希」 (V02:s034:p0381) to a boy who stays with As.
- N's narration names the genre gap he steps into: 「背景キャラの出番じゃない。だけど焼塩には、追いかけてくれる主人公はいないのだ」 (V02:s027:p0212–0213).
- The ethic N draws from this is permissive, not corrective: 「誰だって少しだけ悪い子でいいはずだ」 (V02:s034:p0375).
- V03 extends "losing" from romance to *place*. Km's grief is located by the text in losing her role, not in losing Tm: 「私がそこにいなくなったのが……寂しい」 (V03:s019:p0236). This corrects N's humiliation reading (U03).

**CA-SYN-022 — Stage 3: the type generalised into a moral portrait (V06–V07; NP).**
- Yk turns losing into a principle of effort: 「あたしたちはね、どこかで負けるために走るんだよ」 (V06:s020:p1081).
- In V07 N widens the label into a character type: 「自分より相手の幸せを考える。そんな女たちを」 (V07:s034:p0027–0028). He applies it to a new girl whose vow is to *hide*, not to give up: 「隠し通してみせます」 (V07:s034:p0052).
- This is NP. Rico's own self-presentation (「私、こんな女なんです」) resists the flattering version (U07 §4.1).

**CA-SYN-023 — Stage 4: inversion (V08–V09; OBS).**
- Ti's 「温水さん、好きです」 (V08:s036:p0515), confirmed as 「もちろん恋愛的な意味です」 (V08:s038:p0004), is the first on-page declaration of romantic love addressed to N **in the Crew-A record** (U09 §1, §6).
  - That is the unit's scope at the U09 horizon. I did not sweep SSS or V08.5 W11, which are published later but set earlier, so I do not widen the claim to the whole corpus.
  - Excluded rivals are named, not hidden:
    - Yk's 「友達として好き」, which is spoken to Km, not to N (V06:s023:p0617; U09's only precedent);
    - Kj's comic 「うー、でもお兄様と結婚式挙げたいです……」 (V07:s024:p0404), addressed to N within her sibling framing (Kj → N stays UNRES, §10) (rev. 1, CA-SR-001).
  - N's own 「こんなこと言ってもらえたの初めてだから」 (V08:s038:p0021) is his SR that this is a first for him. It corroborates the claim inside the story, but it is not a corpus check.
- Y's "standing account" that *she* turned N down is restated in V08 as 「むしろ私が振った側だよね」 (V08:s025:p0038), repeating V06 (U09 §4.3).
- The school's gossip sheet names a 「女の敵」. Several characters, including Y, pin it on N (U09-006).
- N audits his own conduct retrospectively, taking Ti's love as a premise: 「天愛星さんは俺のことが好き」 (V08:s039:p0105), then 「わりと俺、ろくでもないことしてないか……？」 (p0106).
  - The audit itself is OBS, since it is narrated self-assessment.
  - Its novelty is **INF, moderate**. It is "new in kind" against his V07 handling of Rico's fake-boyfriend claim (U09 §4), not a checked corpus-wide first.
  - Reading it as an audit of himself as a maker of 負けヒロイン is my INF (rev. 1, CA-SR-002).
- V09 moves the loser-structure to another trio (Sa, 小春, Hb) and largely out of comedy.

**CA-SYN-024 — Summary (EVAL).** The premise does not disappear. It changes function:
1. a label that N applies;
2. an ethic of acknowledging loss;
3. a residual frame, the 敗目 headings, around situations in which losing is deferred, not suffered (§3.2).

Predictions resting on genre convention failed in exactly this direction: the "負けヒロイン set-piece" expected in V08 did not occur (U09 pred 17).

**CA-SYN-024a — Volume-level genre frames (OBS of dominant plot; frame labels EVAL).**

| Unit | Dominant frame | Who "loses", and how | Resolution mode |
|---|---|---|---|
| V01 | Romcom aftermath; consultancy | Y (pre-story) | Acknowledgement; friendship formula |
| V02 | Summer romance tragedy | Yk, to the As–Ay couple | Declaration without pursuit (「好きだよ、光希」) |
| V03 | Institutional / club-survival drama | Km (place); Tm retires | Role assumed; group chat repair |
| V04 | Coercive-mystery comedy | Sk and Tk (a seniors' triangle) | Self-cancelling disclosure; 「間違えた」 |
| V05 | Domestic misreading comedy | N's feared loss of Kj, which does not happen; 橘, declined by Am | Kj's confession of exploitation; sibling vow |
| V06 | Sports and departure drama | Yk (handicapped race); the seniors leave | 「全力でわがままになるよ」; both clubs |
| V07 | Caper | Rico, to her sister's wedding | Vow to hide; fifth member |
| SSS | Interstitial vignettes (year 1) | — | Deflating close |
| V08 | Election and confession | Nobody yet: Ti's confession deferred | 「まずは友達から」 |
| V08.5 | Braided interregnum vignettes | — | Mixed; six earnest closes |
| V09 | Family melodrama inside a romcom frame | 小春 (breakup); Hb (departure); Sa (two loves) | Deferral with a return clause; unheard coda |

The series repeatedly lends its frame to a different genre and returns to the club at the epilogue. Only V08 and V09 put losing itself in suspense (EVAL).

### 3.2 Thematic lines

**CA-SYN-025 — Autonomy and consent: "decide for yourself" (OBS; line INF).** This is the corpus's most consistent moral vocabulary. Adults and seniors voice it:
- Tm: 「お前が決めることじゃない」 (V01:s029:p0591);
- Tk: 「好きにしていいのよ。決めるのも、責任とるのも自分なんだから」 (V06:s020:p0855);
- Tk: 「後悔しないように好きにやんなさい！」 (V06:s036:p0177);
- N to Kj: 「周りが勝手に決めつけちゃいけないよ」 (V05:s002:p1077).

V03 states the conversational form of the principle, against imposing: Y's 「自分の気持ちを伝えるだけじゃ、会話じゃない」 (V03:s035:p0359).

**Counter-instances** keep this from being a flattering generalisation about N:
- he surveils Kj in V05 and never corrects himself (U05);
- he proposes tracing an anonymous voter: 「アクセス元とか調べれば」 (BW-V08_5:s001:p0138);
- in BWA his apology presumes Ti's feeling (「あ、ごめん。嫌だったよね」, BW-ARTWORKS:s001:p0100), and she re-scopes it (U11 A17).

**CA-SYN-026 — Deferral as the corpus's governing temporal form (OBS + INF).**

Unresolved feelings are repeatedly put on hold, not answered:
- Rico: 「……待ちますよ、私」 (V07:s034:p0050);
- N's 先送り credo: 「俺は今の自分を信じない」 (V07:s038:p0112);
- the co-produced 「まずは友達から始めませんか？」 (V08:s038:p0038), after N's own 「友達だと思ってたから」 (V08:s038:p0015);
- Hb's deposit: 「その時まで、預かってくれないか──私の気持ちを」 (V09:s038:p0023).

The epilogue's season line does the same with time: 「夏はまだ始まったばかりだ。」 (V09:s039:p0126).

N later reassigns the deferral to Ti: 「先送りを望んだのは天愛星さんだ」 (V08_5:s032:p0083). That is NP self-exculpation, and the text never corrects it on page (U10 §3.4).

**CA-SYN-027 — Belonging, place and succession (OBS).**
- The club's survival is a recurring institutional plot:
  - Tm's handover and Km as 部長 (V03);
  - the seniors' departure: 「温水部長、文芸部のことは頼んだよ」 (V06:s036:p0163);
  - the five-member rule and Rico as fifth member (V07);
  - the council's recruitment of N, which he declines: 「俺には文芸部があるし」 (V08_5:s044:p0418).
- Most ordinary-life obligations attach to these institutional roles. So do N's two V07 admissions of 物足りなさ, which concern the loss of a habitual role, not romance (U07 R-004).

**CA-SYN-028 — Performance, lies and their repair (OBS).**

The 悪い子 motif (V02) licenses small dishonesty:
- Kj's single lie and her exploitation of N's misreading (V05);
- Rico's habitual performance over sincere attachment (V07, U07-U-002);
- 小春's false alibi 「あの日、私も一緒にいて」 (V09:s036:p0115);
- N's own lies:
  - V04, to Y about the muffler;
  - V09, to Kj.

Repair is usually ordinary, not dramatic: food, tea, a promise (§6).

**CA-SYN-029 — Family and siblings as a parallel romance grammar (OBS + INF).**

Siblings and quasi-siblings are where the corpus tests attachment that cannot be named as romance:
- Kj and N: 「言えるわけないじゃん！　佳樹、妹だよ?!」 (V05:s002:p0719);
- Rico, 田中 and みのり (V07);
- Yk and ナギ;
- Km and her siblings;
- the cousins Sa and Hb. Hb asks 「明日の朝まで──私をひば姉と呼ばないで」 (V09:s038:p0027).

Kin terms are used to manage what cannot be said (§7).

## 4. Character developments

Convention: **trait** = stable across units; **state** = local condition; **change** = a located before/after.

### 4.1 温水和彦 (N)

**CA-SYN-030 — Trait: the self-image lags behind the conduct (OBS + NP).**
- N narrates himself as a friendless background figure. In the SSS he still says 「友達いなかったんで」 (SSS:s086:p0015).
- From V01 on, his conduct is provision, mediation and initiative (U01; U08 CL-010).
- The gap is the most stable fact about him. Others repeatedly correct his self-account:
  - Ko: 「彼の存在が…意外と大きい」 (V03:s039:p0031–0033, U03);
  - H: 「一学期のころに比べたら全然違う」 (V05:s001:p0321).

**CA-SYN-031 — Change: initiative moves from impulse to a stated stake (OBS; graded INF).** Located steps:
1. 「考えるより先に動くと決めた」 (V02:s034:p0345);
2. the substitution habit and the false 部長会 claim (V03, U03);
3. a first-person stake in Yk's running: 「ただの俺のワガママだ」 (V06:s020:p1059), which he judges in narration as 「卑怯な言葉」 (V06:s016:p0023);
4. planned risk in V07, which the U07 review classes as an extension, not a novelty;
5. public commitment with a register break: narrated 「俺は、俺だけは彼女を推す」 (V08:s032:p0098), then spoken 俺 at p0099.

Even in that last step, N records 「俺も当事者でなければ桜井君に投票していただろう」 (V08:s032:p0094). It is chosen loyalty, not conviction (U09 S-016).

**CA-SYN-032 — Trait: withholding and lying, with self-indictment (OBS).** The trait runs from V01 to V09:
- V01: the write-off motive given only to the reader;
- V04: lies to Y and Sk, followed by 「最低だな俺」;
- V07: secrets yielded only under threat;
- V09: explicit lies to Kj backed by 口裏合わせ (U12 row 22).

What changes is self-assessment, not conduct. V08 adds 「同情と自己弁護にも似た、よくない感情」 (V08:s020:p0068) and the audit at V08:s039:p0106 (§3.1).

**CA-SYN-033 — Trait with a domain: selective obtuseness (INF, moderate).**
- From V04 on, the records converge on one formula: N is a reliable reporter but an unreliable interpreter of signals aimed at himself (U04 S-020).
- He is not uniformly obtuse:
  - he registers, then discounts, a date-like reading of Km's summons (U09 row 30);
  - he infers 小春's knowledge before she states it (V09:s028:p0639–0641).
- In V09 his misreadings concentrate on Y-directed signals (U12 S-024).
- A located self-opacity memory gives the trait a history: N recalls not knowing his own feelings as a child (V08:s022:p0313–0314).

**CA-SYN-034 — Change at corpus end: from private registration to an unaddressed utterance (OBS + INF).**
- V08: N intends to say yes to Ti (narrated, V08:s038:p0012), yet says 「友達だと思ってたから」.
- V08.5: he gives the 友達 formula publicly twice (V08_5:s032:p0028; 「──馬剃さんは友達だよ」, V08_5:s044:p0412). Each time a private note follows that an answer is due (U10 CL-003).
- V09: he speaks, half-consciously and beside Km, 「このままじゃいけないよな……」 (V09:s039:p0124).

The trajectory is real: private, then public formula, then spoken resolve. Its object is only INF moderate (§10).

### 4.2 八奈見杏菜 (Y)

**CA-SYN-035 — Grief: state to standing account (OBS + SR).** Located steps:
1. 「全然ふっきれてなんてない！」 (V01:s033:p0428);
2. the V02 resolution collapses (「……世界なんて滅べばいい」, V02:s019:p0146);
3. V07 retrospect: 「私は納得してるし、後悔なんてしてないから」 (V07:s026:p0302); H's name has become joke-available;
4. V08: 「むしろ私が振った側だよね」, a standing account with a V06 precedent and a V01 ground (U09 row 14).

The SSS's year-1 pieces show present-tense attachment: 「好きな人に可愛くないとこ見せたくないし」 (SSS:s015:p0038). They are retrospective and do not reverse the trend (U08 CL-014).

**CA-SYN-036 — Change: from consumer to provider and custodian (OBS).**
- V01 food runs on N's ledger (《貸付金残高：０円》 written off unilaterally, U01).
- The first real food gift comes in V03: 「１個あげるし、一緒に食べようよ」 (V03:s025:p0070).
- V08 shows a caretaker's imperative: 「はい、これお食べ」 (V08:s030:p0139).
- V08 shows prepayment: 500円 for an errand (V08:s036:p0094–0097).
- V08.5 makes custodianship explicit and reciprocal. Y: 「私が面倒見てあげないと」 (V08_5:s015:p0041). N calls himself 「八奈見係」 (V08_5:s039:p0101).
- The growth is gradual across units, not a V08 event (U09 row 24).

**CA-SYN-037 — Change: moral agency and mentorship (OBS).**
- V02: 「檸檬ちゃんを守ってあげられるのも」 … 「私たちだけでしょ？」 (V02:s023:p0044; the intervening 𠮟 is an image glyph in the witness).
- V03: organiser of the rescue group chat.
- V07: suspicion of Rico turns into identification and sacrifice: 「一年前の私を見てるみたい」 (V07:s026:p0292). The identification began on Rico's side (U07 R-006).

**CA-SYN-038 — Trait: face management through register (OBS).** Y defends face with sarcastic polite negation:
- 「太ってません」;
- 「つきあっていませんが？」 (V08:s025:p0047);
- the joint 「「違いますが」」 (V09:s012:p0090).

Her self-reference is 私. あたし occurs once in V02 and twice in the SSS, all casual, and never after V02 in the main line (U08 CL-030).

**CA-SYN-039 — State at corpus end: an outburst disclaimed, not withdrawn (OBS).** See §5 and I3.

### 4.3 焼塩檸檬 (Yk)

**CA-SYN-040 — Trait: running as answer; discomfort at special treatment (OBS).**
- 「特別扱いされるのは──ちょっと居心地悪い」 (V04:s026:p0219).
- 「特別扱いされる側もちょっとだけ疲れるの」 (V06:s016:p0007).

**Change across V02–V06** (located): an undeclared love acknowledged → 「あたしがいなくなれば──みんなが上手くいくんだよ」 (V06:s020:p1029) → 「全力でわがままになるよ」 (V06:s036:p0017) and the 全国 aim.

Later, without interior about N (her V08.5 interior concerns Ay, V08_5:s012:p0049):
- V08: the 東海 1500m win (U09);
- V08.5: 「もうちょっとだけ──子供でいたいな」 (V08_5:s035:p0049);
- V09: インターハイ ahead (V09:s039:p0088).

Her conduct around N is body-unselfconscious, not "teasing" (U08 CL-017): showers, empty-bed naps, 「──一緒の匂いだね」 (V09:s039:p0029). Its meaning is rationed by focal design, at least in part (CA-SYN-012).

### 4.4 小鞠知花 (Km)

**CA-SYN-041 — Trait: the medium governs fluency (OBS).** Km's speech carries an initial-syllable stutter. Her writing is fluent from V01 to V09:
- 『私には文芸部しかないの！』 (V03:s035:p0689);
- 「いますぐ２年教室の廊下にこい」 (V08:s024:p0139).

Spoken exceptions exist and cannot be generalised (U09 row 28; V09 「もう一本、いくぞ」, V09:s039:p0108).

**CA-SYN-042 — Change: public capacity grows in steps (OBS; graded INF).**
1. V03: collapse under the 部長 role.
2. V05: 部誌 work; detects N's lies.
3. V07: club-room complicity → covert venue fieldwork → a public diversion (U07 CL-010, graded baseline).
4. V08: 「信用してないけど、信じてる」 (V08:s024:p0037).
5. V08.5: a private intention to go to Tokyo, 「まだハッキリとしてない」 (V08_5:s033:p0177), withheld from N.
6. V09: N's narration 「一番変わったのはひょっとしてこいつなのかもしれない」 (V09:s039:p0103) and the NP 「──前回の合宿で、小鞠の恋は終わった」 (V09:s039:p0102), with the object unnamed.

### 4.5 温水佳樹 (Kj)

**CA-SYN-043 — Trait: covert knowledge and curation; change: self-directed autonomy (OBS + INF).**

*Trait.*
- From V01's 面接 to V09, Kj knows N's searches, schedules and sleep:
  - 「お兄様のことならなんでも知ってます」 (V08:s028:p0493);
  - 「睡眠周期は把握済み」 (BW-V08_5:s001:p0343).
- She grades and recruits the women near him (U08 CL-025, curation favoured).

*The V05 hinge.* Kj's exploitation of N's misreading, and the grove exchange that N hears only in part, frame her attachment in sibling terms (「佳樹、妹だよ?!」) while the argument tilts toward the romantic type (U05; UNRES).

*Change.*
- V07: she announces 「佳樹はツワブキ高校を受験します」, reframed as her own wish (V07:s026:p0003).
- V08.5: Gon's focal narration records her saying 「バレンタインデーのころのままじゃない」 (V08_5:s027:p0078).

*At corpus end.*
- The 受験 thread is not mentioned in V09 (U12 pred 11 MISS).
- Kj's V09 line 「お兄様に恋をするんです！」 is a prediction about 小春, not a self-declaration (U12 §9.6). It is a misattribution trap.

### 4.6 馬剃天愛星 (Ti) and 白玉リコ (Rico)

**CA-SYN-044 — Ti: rule-keeper → candidate → confessor; rule → play → privilege (OBS).**

*Arc.*
- V04: Ti objects to her given name six times (U04).
- V05: she tutors, and 「最近、私を避けていませんか？」.
- V08: she becomes a candidate, admits her 色仕掛け, and confesses.

*Address scoping* develops in parallel (§7):
- 「人前で」 (V08:s034:p0004);
- 「温水さんなら構いませんよ」 (V08:s039:p0207);
- 「最近下の名前で呼んでくれませんね」 (V08_5:s010:p0032);
- BWA: 「二人の時だけでお願いします」.

V09 adds private self-reports: 「……少し妬いちゃいました」 (V09:s016:p0056) and 「温水さんと会いたかったんです」 (V09:s016:p0066). It also shows a rivalry with Y that runs without N (U12 S-025).

**CA-SYN-045 — Rico: habitual performance over sincere attachment (INF; U07-U-002).**
- V07: the vow to hide.
- V08: the council post; 「……部長さんにだけ、ですよ？」 (V08:s036:p0125), duplicated to 田中.
- V08.5: 「いい子の私でいるのは──少しだけ疲れます」 (V08_5:s023:p0245). This continues the V07 decision and bears on 田中 and her family at least as much as on N (U10 R-007).
- Rico never receives free indirect discourse in V08.5 (U10 §3.3).

### 4.7 Supporting cast and adults (brief)

**CA-SYN-046.**
- **Sk.**
  - V04's public question to N and 「……そっか……間違えた……」 (V04:s033:p0135) remain UNRES.
  - V08 shows independence practice under 「少しずつ」.
  - V09's 「私……誘われて……ない……」 (V09:s034:p0042) and N's unspoken 「──もう少しだけ。」 (V09:s034:p0059) keep Sk→N and N→Sk open.
- **Hb.** Development runs from imperious officer (V03 waivers) to a person whose persona was demanded of her: 「いつから彼女は、放虎原ひばりであることを求められてきたのだろうか」 (V09:s034:p0280).
  - V08: 「とうの昔にすんだ話だ」.
  - V08.5: 「かつての想いと感情は、ここに置いていく」 (V08_5:s043:p0015).
  - V09: declaration and departure with a return clause (§5.4).
- **Sa.**
  - V04: introduced as Hb's cousin, shy in public.
  - V08: interior, 「彼女のいない生徒会には興味はない」 (V08:s019:p0020).
  - V09: shown as not passive (U12 S-026). He has two sincere loves at once (U12 §9.4).
- **Tk / Tm.** Senior mentors whose maxims supply the consent vocabulary (CA-SYN-025). They leave in V06 and reappear as adults-in-training (酒蔵, 娘婿; V08.5).
- **As / Ay.** A control couple, an established pair whose friction (GPS, 「ダメです」) is shown and never threatened. As's interior gives the only located third-party reading of Yk→N: 「焼塩の気持ちが定まるまでは心地よいぬるま湯に」 (V09:s024:p0157–0159; OR, As's inference).
- **H / Hm.**
  - H is the absent centre of Y's V01 loss. V08.5 W11 shows him in year 1.
  - Hm's unwitnessed care for Y (SSS s043) counter-evidences N's 「親友という設定だが、俺はまだ信じていない」 (SSS:s091:p0059).
- **小春 (V09).** A child's agency both causes and repairs: the cut report at 小6, then the false alibi. She ends the relationship: 「別れよう！」 (V09:s034:p0381).
- **Adults.**
  - Am:
    - her age 28 is located: 「甘夏古奈美、２８歳」 (V07:s027:p0022); the carried 26 is unlocated (§8);
    - she is the object of 橘's confession in V05.
  - Ko: the school nurse who refers Rico (V07).
  - 田中 and みのり: V07 asks whether 田中 knows and whether みのり knows (UNRES).
  - N's parents want him to leave home: 「できるだけ遠くに行け」 (V08_5:s033:p0101).
  - The fathers in V09 are interested reporters.
  - Adults appear as gatekeepers of institutions and as unreliable witnesses, rarely as interiors (exceptions: Am-focal and Ko-focal sections in V01, V03 and V08.5).

## 5. Directed relationship trajectories

Labels as in the unit records: Rom = romantic, Fr = friendship, Obl = obligation or role, Riv = rivalry, Adm = admiration, Dep = dependence, Perf = performance, Mix = mixed. Each direction is assessed separately. The best-supported reading is listed first and its rivals are kept.

### 5.1 N → Y

**CA-SYN-050 — Trajectory (OBS + NP): rising density of attention, with every affective peak given a non-romantic or comic frame.**

*V01–V04: affect is named but deflected.*
- V01: 「八奈見と並んでこうしていられる時間が好きだ」 (V01:s037:p0052), then the formula 「頼むぜ、振られ仲間」 (V01:s037:p0058).
- V02: a maturity comparison felt as 「焦燥に似た感覚」 (V02:s030:p0519–0520).
- V03: 「なぜだか泣きそうになった」 (V03:s035:p0229) set against 「ラッコに恋はしないだろ」 (V03:s013:p0385).
- V04: a lie to protect a gift, 「前から冷える日にはたまにしてたよ」 (V04:s036:p0111).

*SSS (retrospective, year 1).*
- 「一瞬八奈見に見惚れていた」 (SSS:s023:p0024), against narrated convenience: 「楽なので」 (SSS:s082:p0048).

*V08–V09: provisioning objects and named affect without a named object.*
- V08: N re-labels a jealousy accusation as 疎外感 (U09 §4.3).
- V08.5:
  - 「八奈見用の常備菓子」 (V08_5:s010:p0322);
  - the もなか, bought 「家の土産に買ったから」 (V08_5:s048:p0105). That it was bought for her is Y's inference (U10 C18).
- V09:
  - 角砂糖 kept 「八奈見用」 when she is absent (V09:s036:p0015; p0014 is N's offer of them to Sa);
  - affect that names no object: 「一瞬目を奪われた」 (V09:s020:p0527); 「胸が詰まって」 (V09:s028:p0475);
  - and a self-admitted lacuna: 「あいつを構成するのは食べ物と、叶わなかった長い恋」 (V09:s028:p0011).

**Readings.**
- (a) Reciprocal caretaking friendship by habit (U08 S-031; U10 R-008). Supported by the narrated convenience and by comic deflation of each peak.
- (b) Attachment that exceeds N's own account (U12 §6). Supported by the density of attentions and by unnamed-object affect concentrated on Y.

**Status:** UNRES. The density of attentions is a quantitative fact, not a verdict (U10 §9.3).

### 5.2 Y → N

**CA-SYN-051 — Trajectory (OBS + SR): from pre-emptive refusal to a possessive claim she disclaims.**

*V01–V05: refusal, then claims on his attention.*
- V01: 「断るけど」; 「だって温水君だし」 (V01:s035:p0139).
- V04:
  - 「……私がいるじゃん」 (V04:s033:p0102);
  - the staged reverse rejection;
  - the misspelt pen, 「っ?!　間違えた！」 (V04:s036:p0096; error reading slightly favoured, OPEN);
  - 「温水君、抜け駆けは禁止だからね？」 (V04:s036:p0123), referent OPEN.
- V05: a stake in N's affairs, 「私だって、君が巻きこんだ関係者なんだからね」 (V05:s002:p0433), and acceptance of a non-answer, 「全然私の欲しかった答えじゃないけど」 (V05:s002:p0514).

*V06–V08.5: standing denials alongside tracking conduct.*
- V06: 「むしろ私が温水君を振ったほうだよね」 (V06:s018:p0089); 「私そういうんじゃないからね？」 (V06:s025:p0065).
- V07: a written denial that cites a rule which does not exist (U07 D9).
- V08: she tracks N–Ti and first thematises their asymmetric address: 「私のことはいつも名字に『さん』付けなのに」 (V08:s039:p0217). Then 「女の敵だね」 (V08:s039:p0291).
- V08.5: she probes N about Ti as a group courtesy, 「うちらは邪魔しちゃいけない」 (V08_5:s044:p0400).
- V08.5 W20 is Y-focal and gives the reader Y's interior about N (rev. 1):
  - she reads him as hiding something (V08_5:s048:p0068);
  - she is relieved 「なぜか」 that nothing happened with Yk (p0075);
  - she expects an 「イベント」 (p0087);
  - she infers the もなか was meant for her (p0119), which U10 records as her over-reading (C18).
  - This is FI with no named feeling. It is the strongest interior datum for (a) and is still not a declaration.

*V09: the outburst.*
- 「温水君は私のなんですけどっ?!」 (V09:s028:p0672).
- Then the disclaimers: 「いや待って。違うの。そういう意味じゃなくて」 (V09:s028:p0676); 「よくないけど、そういうんじゃないからね？」 (V09:s028:p0692).
- She never explains the line, and N supplies the club reading himself (U12 R-012).
- A prior test: 「私に会うなって言われたらどうする？」 (V09:s028:p0469).

**Readings.**
- (a) Unacknowledged romantic attachment under category denials.
- (b) Caretaker-friend or club possessiveness, triggered by 小春's instrumental use of N.
- (c) Competitive pride, sharpened by rivalry with Ti, which runs even without N (BW-V09).

**Against (a):** the denials, which are reactive and categorical (U12 DX-17), and Y's feeding of everyone.

**Against (b):** 「よくないよ?!」 concedes non-indifference, and the famires complaint is aimed at N.

**Status:** UNRES. The 7W2 plate caption 「八奈見杏菜の錯乱」 (image; per U12, not re-viewed by me) is paratext and supports only deniability.

### 5.3 Ti → N and N → Ti

**CA-SYN-052 — Ti → N: instrumental interest → admiration → declared love → scoped privilege (OBS + SR).**
1. V04: 「あなたくらいの方が、私にはちょうどいいのかなって」 (V04:s013:p0552).
   - The context is academic: she has just asked whether his posted grades are real (p0550).
   - She at once self-glosses the line as a request for consultation: 「つまり、また相談に乗ってくださいということです」 (p0555; U04 R-V23).
   - This is the instrumental stage. It is **not** a romantic earlier state.
2. V08: 「あなたが欲しいんですっ！」 (V08:s011:p0068), for the 推薦人 role.
3. 「私だけを推してくれませんか」 (V08:s028:p0286).
4. She adopts coffee: 「温水さんが好きなら」 (V08:s028:p0295).
5. 「温水さん、好きです」 (V08:s036:p0515).
6. 「もちろん恋愛的な意味です」 (V08:s038:p0004).
7. 「早いうちに、私を好きになったほうがいいですよ？」 (V08:s038:p0059).
8. BWA's private re-scoping (U11 §9.1).
9. V09: 「……少し妬いちゃいました」 (V09:s016:p0056).

Rom is self-declared from V08. Its onset and admixture (Adm, Dep: 「私に足りないものが、あなたの中にある」) stay UNRES (U09 §6).

**CA-SYN-053 — N → Ti: obligation and admiration with an intended yes that was not said (NP + OBS).**
- At the confession N intends yes (V08:s038:p0012) but says 「馬剃さんのこと友達だと思ってたから」 (V08:s038:p0015).
- 友達 is his word first. Ti converts it into 「友達から」, so the deferral is co-produced (U09 row 3).
- Afterwards:
  - he wishes she had pushed harder (U09);
  - BWA: 「天愛星さんとは色々と難しい時期なのだ」 (BW-ARTWORKS:s001:p0058);
  - V09: he grades his feeling as 「人間的な好意と親しみ」 (V09:s016:p0019).

**Readings.**
- (a) Fr + Obl + Adm, with Rom latent.
- (b) Self-opacity and passivity (U09 §9.2).
- (c) Prior attachment elsewhere, the 人影 (unranked).

**Status:** no answer at corpus end. Ti's withdrawal is foreclosed **within the corpus** by her escalating conduct (U12 §11.3).

### 5.4 Yk → N and N → Yk

**CA-SYN-054 — Yk → N: companionship expressed as play, with one spoken denial beside an undecided interior (V06) and no Yk interior about N after it (OBS).**

*Located steps.*
1. ぬっくん, coined in delirium (V01).
2. 「一人だと心細いの」 (V04:s021:p0141).
3. The declared date: 「──じゃあ、ぬっくん。あたしとデートしよっか」 (V06:s012:p0131).
4. In the Yk-focal V06 insert:
   - the denial to Km is **spoken** (SR, V06:s023:p0617);
   - beside it, her FI 「自分にすら分からない不確かな感情」 has no named object (p0561);
   - she also says 「なんでぬっくんなのか」 (p0578, SR) (rev. 1).
5. 「あたしから目を離すなって」 (V06:s036:p0029).
6. SSS (year 1): 「ただのぬっくんだよ」 (SSS:s030:p0027).
7. V07: an awkward period, 「理由は分からない」 (V07:s028:p0115).
8. 「全国獲ったらハグしてもらおっかな」 (V08:s039:p0129).
9. V08.5: 「────浮気だよ」, said into the phone to Y while looking at N (V08_5:s035:p0133); self-exclusion, 「ぬっくんには、小鞠ちゃんと八奈ちゃんがいる」 (V08_5:s035:p0118); 「ぬっくん、誘おっかな」, then withdrawn (V08_5:s046:p0054).

**Readings.**
- (a) Safe companion, and **catalyst** pressing Y (V08.5 lean).
- (b) Oblique interest that she withholds.
- (c) Teasing play.

**Status:** UNRES, and structurally so (CA-SYN-012).

**CA-SYN-055 — N → Yk: admiration and suppressed possibility (NP).**
- 「１０回や２０回くらいドキッとした」 (V06:s020:p0121), with a disavowal.
- 「俺がもう少しだけ手を伸ばしたら、その先になにが見えたのだろう」 (V06:s036:p0094).
- 「たしかになにかの感情がある」 (V08_5:s035:p0113), followed by 「身の程知らずではない」.

**Status:** Adm + Fr. Rom undetermined.

### 5.5 Km → N and N → Km

**CA-SYN-056 — Km → N: dependence, loyalty and an unnamed love whose ending is narrated (OBS + NP).**

*Located steps.*
1. 「どうせいなくなるくせに……これ以上、優しくしないで」 (V03:s035:p0699).
2. The promise 『俺、ずっと一緒にいるから』 (V03:s035:p0786), glossed 「辞めないから」.
3. 「それ温水、だけ」 (V04:s026:p0010).
4. The single red heart (V05; OPEN).
5. Km's **speech** inside Yk's focal section: 「気になって」 within her denial (V06:s023:p0632), then 「玉木先輩の時とは、ち、違う！」 (V06:s023:p0635). SR, not Km interior.
6. 「信用してないけど、信じてる」 on the ground 「一緒にいてくれるって言った、から」 (V08:s024:p0039).
7. 「お前は──恋をしたことあるか？」 (V08:s039:p0019).
8. V08.5: to Tm she offers only 「私は別に……副部長、だし」 (V08_5:s033:p0164); she withholds Tokyo.
9. V09: the NP that 「小鞠の恋は終わった」 on the last 合宿, object unnamed.

**Readings.**
- (a) Club-partner loyalty. Favoured by the 「辞めないから」 gloss and by N's Km-prompted VP refusal (U09 R-009).
- (b) Unvoiced romantic attachment. Evidence is Ti's focal reading 「同じ人を見つめている」 (V08_5:s018:p0129) and Tm's report only.

**Status:** UNRES. The V09 NP does not name its object. Reading it as N would import evidence the text withholds.

**N → Km:** a quasi-sibling care (妹枠; head pats; 「頼むぞ──文芸部副部長」) and comradeship. The non-romantic reading is favoured throughout.

### 5.6 Kj → N; Rico; Sk

**CA-SYN-057 — Kj → N.**
- The sibling frame is held by Kj herself: 「佳樹、妹だよ?!」.
- Argument-level tilts toward the romantic type appear in V05's grove (U05). Joke-framed partner claims appear in the SSS and V07: 「お兄様と結婚式挙げたいです」 (V07:s024:p0404); 「あの人でいいなら佳樹でも──」, cut off (V07:s041:p0041).
- V05 ends 「これからもずーっと一緒ですよ──お兄様」 (V05:s002:p1537).

**Status:** romantic-type versus familial-exclusive, UNRES (carried CA-CL-U05-016). Curation of others is the best-supported *stance* (U08).

**CA-SYN-058 — Rico.**
- Rico → 田中: Rom best supported (V07).
- Rico → N: Mix, mostly performed for an audience or a plan. Examples: the kiss offer, declined with 「あ、はい……しないです」 (V07:s038:p0007); 「お兄ちゃんになってくれたら」 (V07:s039:p0174); 和彦さん used only inside the fake-boyfriend role.
- The 「いい子」 fatigue points to her family at least as much as to N (U10 R-007).
- Kj ↔ Rico rivalry over the sister slot is confirmed (V07 s039) and staged face to face in V08.5.

**CA-SYN-059 — Sk ↔ N.**
- V04: 「君は私と……付き合いたいの……？」 → 「……そっか……間違えた……」.
- The V05 outing is never mentioned again.
- V09: 「私……誘われて……ない……」.

**Status:** UNRES in both directions.

### 5.7 Pairs without N (brief)

**CA-SYN-060.**
- **Sa ↔ Hb.**
  - Explicit in both directions: Hb's 「弘人のことが好きって言えなかった」 (V09:s036:p0251) and Sa's NP 「──ずっと好きだった、ひばり。」 (V09:s038:p0031).
  - Deferred, not ended: 「それを選ばなかったことを」 (V09:s038:p0010); a return clause (V09:s038:p0021).
- **Sa ↔ 小春.**
  - Origins: a public declaration with a false alibi, an unagreed pretence (「フリをするという同意すらなく」, V09:s041:p0014), and a private agreement, 「偽物でも、私にはそれでいいの」 (V09:s041:p0026).
  - Ended in V09.
- **Other pairs:**
  - Yk → Ay: acknowledged and past (V02);
  - Sk → Tk: 「私……古都さんに……なりたかったの」 (V04:s027:p0095);
  - As ↔ Ay: the control couple;
  - Ti ↔ Y: rivalry that runs without N (U12 S-025).

## 6. Ordinary life as evidence

**CA-SYN-065 — The food economy carries the N–Y relationship (OBS; INF on function).**

*V01: debt.*
- The relationship begins as debt: 《本日の貸付金残高》 (V01:s017:p0004).
- N writes the debt off unilaterally: 《貸付金残高：０円》 (V01:s033:p0203). His outlay exceeds what she owes (U01).

*Later volumes: from debt to everyday provisioning.*
- Y begins giving food (V03).
- V07 shows her real diet behind the comedy: bananas, エアうどん, and 「食べるってなんだろ……」 (V07:s026:p0245).
- N promises her ramen in V07. She complains about it in V08.5 W2, and it is fulfilled in W16 (V08_5:s039:p0004–0005). The cross-collection braid is OBS (U10 §3.1).
- V08.5 records family food styles at a shared 手巻き table (V08_5:s033:p0347–0358).
- In V09, Y's marmalade sits in N's breakfast (V09:s028:p0075).

*Function.* The relationship's continuity is more visible in these transfers than in any declaration. That is OBS. Whether they express romance is §5.

**CA-SYN-066 — Money is the most pervasive ordinary-life variable (INF, hedged; U08 S-023).**
- Allowances, lunch money and prize-seeking recur throughout.
- Km's frugality is a principle, not a gag: 「安いか、否か──そ、それだけだ」 (SSS:s034:p0020). It becomes a constraint on her future: 「私立は無理」 (V08_5:s033:p0175).
- Y cannot afford the もなか (V08_5:s048:p0103).
- V09 adds a favour-and-money economy around the trio plot (U12 §5; rev. 1, review §5.4):
  - Y borrows from N: 「ジュース買うから、お金貸して」 (V09:s020:p0935);
  - the inn is 「小春さんのおごり」 (V09:s020:p0947);
  - Hb pays N's share as 「迷惑料」 (V09:s030:p0063);
  - Sa shares 大根の煮物 from his own bento (V09:s016:p0238).
  - Debts, treats and compensations mark who owes whom in a plot about obligation. That is INF. The transfers themselves are OBS.
- N funds books by cutting lunch money (SSS).

**CA-SYN-067 — Homes and boundaries register intimacy without declaring it (OBS).**
- N's house becomes a 仮部室 in V07.
- Yk showers there by habit: 「よくうちでシャワー浴びてく」 (V08:s012:p0289). She frames it as borrowing from Kj: 「妹さんに借りてる」 (V08_5:s033:p0539).
- She naps in N's empty bed (V08.5). That habit does not revise V08's waking bed incident, which is attributed to Kj (U10 §9.1).
- N keeps boundaries: 「誰もいない家に上がるのはよくない」 (V08_5:s020:p0070).
- V09 makes the category problem explicit with objects:
  - the sugar cubes and the marmalade;
  - Yk's shampoo, which N calls 「ノイズ」;
  - N's own question, 「男女の間の肩書きに、どれだけの意味があるのだろう」 (V09:s038:p0070–0071).

**CA-SYN-068 — Institutions supply the scene engines (OBS).**
- 部誌 deadlines, 部長会, the 活動報告 errand (BW-ARTWORKS:s001:p0095), 補習, 体育祭 and the 合宿 provide most of the occasions on which relationships move.
- Repair after conflict is routinely ordinary rather than dramatic: tea and senbei after the V07 interrogation, a date promise, a shared bento (U07 §5).

**CA-SYN-069 — Why this is first-class evidence (EVAL).**
- Across the whole corpus, predictions about ordinary life, address and structure hit, while predictions about resolution and format missed (U12 §11.4).
- The texts are most predictable, and so most stably characterised, at the level of habit.
- Interpretations of relationships that ignore provisioning, homes and routines lose the corpus's densest evidence.

## 7. Language trajectories: address and self-reference

**CA-SYN-070 — N ↔ Y: invariance as the signal (OBS).**
- 八奈見さん / 温水君 hold as the base forms in speech from first contact (V01:s011:p0056) to corpus end. No renegotiation occurs.
- There is one located exception on Y's side: her mock title 「部長さん、早く選びなよ」 (V07:s024:p0055).
  - It is a teasing borrowing of Rico's form, paired at once with Km's 「は、はやくしろ、部長」 (p0056; U07 D6).
  - It does not shift the base form (rev. 1, CA-SR-013).
- Y did not know N's given name in V02: 「私、知らなかったのに」 (V02:s021:p0079).
- In V08 she thematises the asymmetry: 「私のことはいつも名字に『さん』付けなのに」 (V08:s039:p0217).
- V09 still shows no change in speech. Narration uses referential 八奈見さん three times and once an internal vocative (U12 §7.1).

Against a corpus in which almost every other close pair shifts form, this pair's fixed address is itself the most stable datum about it. It is consistent with I3 (§9).

**CA-SYN-071 — Pairs that shift, and what each shift marks (OBS).**
- **Yk.** 焼塩さん → 焼塩 on her licence 「タメじゃん」 (V01:s029:p0123). ぬっくん is stable from V01 on. Her 八奈ちゃん for Y was coined in V01 (V01:s021:p0193).
- **Km.**
  - N: 小鞠さん → 小鞠, with 「よ、呼び、捨てっ!?」 (V01:s021:p0448).
  - Km → N: 温水君 → 温水 → お前.
  - Km's vocative 部長 runs V03 → BW-V06/SSS → V07: 「頼むぞ──部長」 (V03:s035:p0806); 「あ、開けろ、部長」 (SSS:s088:p0140); 「は、はやくしろ、部長」 (V07:s024:p0056). It is absent from V08 and V08.5.
  - Km renames Tm 玉木先輩 as a grief marker (V03).
- **Ti.** Given name objected to six times in V04 → a two-form system in V08, where spoken 馬剃さん is unmarked and the given name is a marked tease (U09 row 5) → permission 「温水さんなら構いませんよ」 (V08:s039:p0207) → no spoken 天愛星さん anywhere in V08.5, BWA or V09, although Ti invites it (V08_5:s010:p0032). Narration keeps 天愛星さん throughout. Whether N is "avoiding" the name is INF (U10 S-001).
- **Rico.** 部長さん to N without exception. 和彦さん occurs only inside the fake-boyfriend role, and the switch is announced. Her terms for 田中 move お兄ちゃん → 先生 → お義兄さん, all reference and never vocative (U07 RV-05).
- **Sa / Hb / 小春.**
  - Sa → Hb: ひば姉 → ひばり. Sa initiates the shift, reverts, and then Hb asks for it (U12 DX-05).
  - 小春 → Sa: ヒロくん → 弘人 at moments of seriousness (V09:s034:p0385).

**CA-SYN-072 — Self-reference (OBS).**
- **N.** 俺 throughout. Public 私 → 俺 marks sincerity in his V08 speech. Self-designation as お兄ちゃん occurs only toward Kj and, in V08, toward a small child.
- **Y.** 私. あたし ×3 in total, never after the SSS. Third-person 「八奈見ちゃん」 persona (V02; V08.5).
- **Yk.** あたし.
- **Km.** 私, with hiragana わたし at strain (V03; V04).
- **Kj.** 佳樹, with one 私 in a set phrase.
- **Hb.** Collective 我々 in office. Her register splits by addressee and collapses when she asks not to be treated as a sister (U10; U12).

**CA-SYN-073 — Register as defence (OBS).**
- N's keigo flight: 「思わず敬語になる」, and Sk's policing of it in role (V07).
- Y's ironic teineigo.
- Ti's あら at points of leverage.
- Km's steady delivery when she objects on principle.

Each is a voice trait, not a state (U09 §7.2).

## 8. Source discrepancies

**CA-SYN-075 — Continuity variants (UNRES unless stated; do not harmonise).**
1. **Rico's class.**
   - Both of Rico's own statements say 1-E: 「私、１─Ｅの白玉リコです」 (V07:s012:p0209) and V08:s036:p0120.
   - Headings, other speakers, and V07/V09 narration say 1-F: V07 ×6; V09:s016:p0076, p0079, p0096.
   - V08 narration says 1-E: 「１‐Ｅの応援がよく見える位置」 (V08:s036:p0205), corroborated at p0207. Narration is therefore split, not uniformly 1-F (U12 §8.2; rev. 1, CA-SR-006).
   - This is a probable slip, formally UNRES since U07 (U12 §8.2).
2. **Am's age.** 「甘夏古奈美、２８歳」 is located (V07:s027:p0022). The carried "26" has no locator in any record (U07 §10.2).
3. **Rico–Kj contacts.** Rico claims to have exchanged contacts on 28 May (V08:s016:p0185). V08.5 W15 stages a first exchange on or after 13 Jun. Slip ≈ bluff (U10 §9.9).
4. **Club-room location.** 「部室があるのは旧校舎の奥」 (SSS:s036:p0007) vs the held wording 西校舎1階. OPEN (U08 D10).
5. **SSS 「初夏」 with Yk as a 兼部 member** (SSS s054): a tension with the main-line chronology (U08 K11).
6. **V04 internal day-count** (8 days given twice from different anchors): not used as evidence (U04).
7. **Yk's V05 memory insert vs BW-V05 order:** OPEN (U05).
8. **ナギ's ママ (V08.5) vs the younger daughter's お母さん (SSS):** OPEN (U10).
9. **Minor.**
   - Rico → Yk 焼塩さん vs 焼塩先輩.
   - The SD password as a birthday vs a 声優's name (V07 vs BW-V07).
   - 正常性 vs 正常化バイアス.

**CA-SYN-076 — Witness and transmission variants (OBS).**
- BW → SSS revision: house style plus 5 factual harmonisations. Example: シャツ → ブラウス, fixing BW-V01's internal inconsistency (U08 §9).
- Ruby small-kana normalisation (てぃあら).
- Typos: 天星愛; なぜが; けと; いあやの; ホワイドボード; 「天星愛さん」 (V08_5:s032:p0038).
- BW-V08 『れ』 called ナ変, likely ラ変 (OPEN).
- BW-V01 colophon year 2020 (image; per U01).

**CA-SYN-077 — Plate–prose discrepancies; paratext (OBS; never motive evidence).**
- V06 plate 00015: shirt vs jersey.
- V07 plate 00017: a coy smile vs prose 「やけに真面目な顔」 (V07:s036:p0063).
- V08 i-0215 labels N 「↑ごま塩くん」 while the speaker feigns ignorance (image label; per U09, not re-viewed by me).
- Art-book unpublished states and anime-originated design (U11 F4–F6).
- Publisher copy:
  - 「まさかの兄以外!?」 (V05 ガ報 image; per U05);
  - 「体育大会」 for the prose's 体育祭 (V08.5 ガ報 blurb; per U10);
  - "Loosing Heroins!" on cast pages.

These are paratext, and none is story evidence.

## 9. The strongest independently developed interpretations

These are my syntheses across units. No single unit record states them in this form. Each is INF or HYP as marked. Ranking is by breadth and stability of the evidentiary chain, not by attractiveness.

### I1 — The narrator is progressively displaced from the knowledge that decides his story (INF, strong) — CA-SYN-080

**Claim.** The corpus widens the reader's knowledge beyond N's in a sustained and growing way. By corpus end, the facts that bear most on his relationships sit in places he cannot reach:
- reader-only third-person sections;
- other characters' private disclosures;
- withholding that excludes the reader too.

His first-person authority survives formally: there is never another first-person narrator. Epistemically, it shrinks to one perspective among several.

**Evidentiary chain.**
1. V01 fences other minds into labelled Intermissions (CA-SYN-010).
2. V02 breaks the fence inside a chapter and ends a chapter without N (V02:s034:p0392).
3. V05 gives the reader Kj's choice to exploit his error (V05:s002:p0946). N hears only the end of the grove exchange.
4. V06 gives the reader Tk's 「温水君を選ぶとは、いい趣味してるじゃない」 (V06:s020:p0842, inside the Tk-focal block p0805–0866) and Yk's undecided interior (V06:s023:p0561).
5. V08 adds:
   - Sa's motive (「彼女のいない生徒会には興味はない」, V08:s019:p0020);
   - Ay's false premise about N (V08:s041:p0018);
   - a 人影 that N withholds from the reader as well (V08:s039:p0281).
6. V08.5 gives the reader Km's Tokyo intention (V08_5:s033:p0177).
   - It shows no Yk or Km interior about N (U10 R-011, V08.5-scoped).
   - Its one heroine interior about N is Y's comic W20 (V08_5:s048:p0068–0119). Even there the relief is 「なぜか」, unexplained to Y herself, and the もなか inference is her over-reading (CA-SYN-012).
7. V09 runs its central history through third-person blocks. N summarises it as 「一組の男女が別れ、一人の女性が心を痛めた」 (V09:s039:p0078). The corpus's last story line is about an utterance that reached no one: 「その独り言は、揺れるレンゲの囁きにまぎれてだれにも届かなかった。」 (V09:s041:p0049).

**Rivals.**
- (a) Convention and commission. Heroine-side scenes are a genre and store expectation. The SSS's girls-only pieces fit a commercial rival (U08 CL-001).
- (b) Cast growth. More focalisers are a practical consequence of more characters, not a design about N.

**What weakens it.**
- Third-person narration borrows N's register (U07 R-003), so the "other" perspective is less other than it looks.
- Many third-person pieces are comic and redundant rather than disclosive (SSS).
- BWA, a late piece, is pure N first person.
- Rivals (a) and (b) can explain the *amount* of third person, but not its *placement*. Two placements need explaining:
  - why the decisive data about Km, Yk and Kj are withheld from N;
  - why what the heroines feel toward N is stated in no interior and so withheld from everyone, reader included.
- The second point must not be overstated (rev. 1).
  - Heroine interiors *about* N do exist: Y's in V01 and V08.5 W20, and Yk's undecided 「不確かな感情」 in V06 (V06:s023:p0561).
  - The reader therefore learns more than N. In V06 the reader learns that Yk's own account of her motive is unsettled, while N hears none of it.
  - What is withheld from everyone is a declaration of feeling, not interior access as such.
  - This narrows the I1 claim but does not reverse it. The one Yk interior that bears on N is placed exactly where the reader, not N, receives it (CA-SYN-012).

### I2 — The 負けヒロイン premise becomes an ethic of acknowledged loss, consent and deferral (INF, moderate–strong) — CA-SYN-081

**Claim.** Across nine volumes, losing is not reversed. It is acknowledged:
- Yk to Ay;
- Y's standing account;
- Rico's vow to hide.

The moral vocabulary that grows around losing is the other person's right to decide: 「そんなん私が決めることだし！」 (V01:s035:p0022) through 「決めるのも、責任とるのも自分なんだから」 (V06:s020:p0855).

Late volumes convert loss into **deferral**:
- Rico to N, about her concealed love for 田中: 「……待ちますよ、私」 (V07:s034:p0050), with 「隠し通してみせます」 (p0052);
- Ti to N: 「──まずは友達から始めませんか？」 (V08:s038:p0038), co-produced with N's 「友達だと思ってたから」 (V08:s038:p0015);
- 「その時まで、預かってくれないか」 (V09:s038:p0023);
- the season line 「夏はまだ始まったばかりだ。」 (V09:s039:p0126).

**Evidentiary chain.** CA-SYN-020…026. Predictions that expected genre resolution or a 負けヒロイン set-piece missed (U09 pred 17; U12 §11.4).

**Rivals.**
- (a) Serial-publication logic. A continuing series must keep pairings open, and the V09 afterword announces a tenth volume. That is paratext, but it is a plausible cause.
- (b) Harem-romcom stall as genre habit, with no ethical content.

**What weakens it.**
- N's conduct breaches the consent principle: surveillance of Kj; the voter-tracing proposal; the apology that presumes Ti's feeling (BW-ARTWORKS:s001:p0100).
- N's narration reassigns his own deferral to Ti (V08_5:s032:p0083).
- V09 contains a decisive non-deferral: 小春's 「別れよう！」 (V09:s034:p0381).
- Y's only located ethical counsel inside the V09 trio plot points the same way. She tells N 「だって子供のころから、ずっと好きなんでしょ？」 (V09:s020:p0530), then 「──楽にしてあげなよ」 (p0532).
  - This is counsel to *end* a held position, not to defer it.
  - Its object is OPEN at corpus end: 小春, Sa or both (U12 S-007, = principal Q136).
  - It fits "acknowledged loss" better than "deferral", so it complicates the deferral half of the claim (rev. 1, CA-SR-O-01).

The ethic is therefore voiced and dramatised more than it is embodied by N. I hold it as a thematic design, not a claim about N's virtue.

### I3 — N ↔ Y is maintained by habit: provisioning and invariant address carry it, and romance is neither shown nor excluded (INF, moderate–strong) — CA-SYN-082

**Claim.** The continuous relationship of the corpus is carried by:
- reciprocal provisioning (CA-SYN-065);
- custodianship that each assigns to the other (V08_5:s015:p0041; V08_5:s039:p0101);
- an address pair that is never renegotiated, although Y names it as asymmetric (V08:s039:p0217).

Its romantic status is withheld from both interiors. Neither interior states a romantic feeling toward the other.
- N's affect toward Y names no object (V09:s028:p0475).
- Y's interior *about* N is given, but only in comic or inferential registers (rev. 1; corrects the earlier "never given"; CA-SYN-012):
  - pique over her bento (V01:s018:p0007);
  - reading him in V08.5 W20 (V08_5:s048:p0068);
  - unexplained relief, 「なぜか安堵」 (p0075);
  - an expected 「イベント」 that turns out to be a もなか (p0087, p0119).
- W20 is the strongest interior datum on the Y → N side. It supports rival (a) more than any other interior passage. Even so, it names no feeling, and its one inference is an over-reading (U10 C18).

**Evidentiary chain.**
1. Ledger → write-off (V01).
2. Gift (V03:s025:p0070).
3. 「はい、これお食べ」 (V08:s030:p0139).
4. もなか (V08.5).
5. 角砂糖 「八奈見用」 (V09:s036:p0015) and the marmalade at N's breakfast (V09:s028:p0075).
6. The V09 outburst, disclaimed but not withdrawn (V09:s028:p0672, p0676).
7. Joint and separate denials (V09:s012:p0090).

**Rivals.**
- (a) Latent romance on both sides. Supported by density of attention, the outburst, the 抜け駆け line (V04:s036:p0123) and the misspelt pen.
- (b) Comic double-act function only. The address is invariant because the pair is the series' default comic unit.

**What weakens it.**
- Any later SR would decide the question, but the corpus has none.
- The address invariance is also consistent with (b).
- My claim that habit "carries" the relationship is EVAL about salience, not a fact about the characters' feelings.

### I4 — N's development is in self-audit, not insight: a reliable reporter whose unreliability is concentrated on signals aimed at himself (INF, moderate) — CA-SYN-083

**Evidentiary chain.**
- The pattern: self-image vs conduct (CA-SYN-030), and the reporter/interpreter split (U04 S-020).
- Self-audit arrives: 「わりと俺、ろくでもないことしてないか……？」 (V08:s039:p0106).
- Then a private registration (V08.5).
- Then a spoken resolve 「このままじゃいけないよな……」 (V09:s039:p0124), uttered 「無意識に」 and unanswered.

**Rivals.**
- (a) The dense-protagonist convention.
- (b) Chosen obtuseness as self-protection. V08 contrasts it with Sa's deliberate tact (U09 DX-17).

**What weakens it.**
- Clear acuity in the same domain: the intended yes to Ti (V08:s038:p0012); s022:p0144.
- The locus of his misreadings shifts by unit (Rico, Ti, Y), which may reflect plot needs rather than character.

### Interpretations considered and held lower

**CA-SYN-084.**
- "Address shifts mark seriousness" (Ti, Sa/Hb, 小春). This is well supported within pairs (§7), but it is a device-level regularity, not an interpretation of the corpus.
- "Km is the convergent romantic answer." This is not supportable. The V09 NP names no object, and no Km interior about N is located (CA-SYN-012 states the scope of that check; Km's V06 statements about N are speech, inside Yk's focal section).
- "Kj's attachment is romantic." It stays UNRES on Kj's own sibling framing.

## 10. Principal unresolved questions; what V09's end leaves open and forecloses

**CA-SYN-090 — Open at corpus end (UNRES).** Ordered by consequence for an analytical corpus.
1. **N's answer to Ti.**
   - The confession is pending and not withdrawn.
   - N's spoken 「このままじゃいけないよな……」 (V09:s039:p0124) has a referent that is only INF moderate. Candidates:
     - Ti, cued by 「天愛星さんの姿が、脳裏に浮かぶ」 (V09:s039:p0123);
     - a general refusal to stand still (p0121–0122);
     - Y, who is on page.
   - It is neither interior nor final (U12 R-007).
2. **What Y meant by 「温水君は私のなんですけどっ?!」 and what N feels toward Y** (§5.1–5.2).
3. **Yk → N.** No Yk interior **about N** exists after V06; her later interior concerns Ay (V08_5:s012:p0049). The V06 interior (V06:s023:p0561) names no object, and her spoken 「なんでぬっくんなのか」 (p0578) leaves the question open against her denial (p0617). The 恋人の聖地 card's content is undisclosed (V08.5).
4. **Km.**
   - Her Tokyo intention is unknown to N.
   - The object of the love that 「終わった」 is unnamed (V09).
   - Her V05 red heart, 「一つだけ赤みの強いハート形」 (V05:s001:p0165–0166; line-split witness), is OPEN.
5. **The 人影 at V08:s039:p0281.** Candidates are Y, Sk, Km, Yk, or no one; never addressed.
6. **Kj → N.** Romantic-type vs familial-exclusive (since U05).
7. **Sk.**
   - 「……そっか……間違えた……」 (V04:s033:p0135).
   - The V05 outing, never mentioned again.
   - V09's 「誘われて……ない」 and the lipstick's source.
8. **Rico.**
   - Concealed persistence vs transfer to N (U07 H1).
   - みのり's knowledge of the bouquet (H3).
   - 田中's awareness (H8).
   - Her class (§8).
9. **The V09 trio.**
   - The two withheld nights.
   - Hb and Sa after 「預かって」.
   - 小春's cut 小6 report.
   - 「ここにはいないだれかの声」 (V09:s028:p0775).
   - The object of Y's 「──楽にしてあげなよ」 (V09:s020:p0532): 小春, Sa or both (U12 S-007, = principal Q136; open at corpus end).
10. **Smaller carried items.**
    - Y's 縁切り object 「…………さあ？」 (V05:s000:p0891).
    - The 抜け駆け referent (V04).
    - The pen (V04).
    - 温×虎 (V06).
    - The 久遠ウサギ booklet (BW-V06).
    - The phantom Kj in the のんほい rally (SSS).
    - 「（約１名除く）」 (V08_5:s044:p0303).
    - BW-V09 placement.
    - タカコ叔母さん.
    - Sa's 「知り合い」.

**CA-SYN-091 — Foreclosed at V09's end, as far as the text goes (OBS + INF).**
1. **The Sa–小春 couple, as of corpus end.** 「別れよう！」 (V09:s034:p0381); 「残念ながら二人は別れた」 (V09:s039:p0012).
2. **Hb staying in Toyohashi**, by her stated intent. A return is left open (V09:s038:p0021).
3. **Sa and Hb as a public couple before she leaves** (V09:s038:p0010).
4. **N answering Ti before the epilogue.** Ti's withdrawing the confession is also foreclosed **within the corpus**: her conduct escalates (V09:s016:p0056). Nothing here forecasts V10 (CA-SYN-092).
5. **A secret N–Y relationship.** Joint and separate denials, and narration inconsistent with one (V09:s012:p0090).
6. **The name spelling question**, settled as てぃあら.
7. **A resolution of any N-directed romance within the corpus.** Three unranked pressures stand unresolved (U12 §11.3).

**CA-SYN-092 — Corpus end is not story end (paratext; no evidential use).** The V09 afterword announces a tenth volume. The author page points readers to 「彼らの恋の行方」. Nothing above treats an open item as a forecast. No retrospective prediction is manufactured here: the whole-corpus ledger (267 HIT / 37 PARTIAL / 57 MISS / 6 NT / 4 UNTESTED / 2 IND) is taken as recorded. Those totals are not independent tests (U12 §11.4).

## 11. Disagreements preserved from the unit reviews

These dispositions remain OPEN in the accepted records. I do not resolve them. The reason each remains open follows in brackets.

**CA-SYN-095 — Open on interpretation (rival readings both fit the text).**
- **U01.**
  - Y's あなた at first contact and at the climax (D-4) [no SR; register reading only].
  - The 「そっちかー」 tone [no tonal marker in the prose].
  - The three readings of N's ledger write-off (CL-008).
- **U02.**
  - The rhyme in Tk's embedded story (RV-27) [mapping HYP].
  - Km → Y address (D-12).
- **U03.**
  - ××君 in Y's story = N (RV-32) [rests on Hm's OR].
  - Y's 「いかん」 as dialect.
  - Act vs talk (D9).
- **U04.**
  - The 抜け駆け referent.
  - The pen (error slightly favoured).
  - Whom Kj saw on Eve.
  - The voice of the chapter title 「私の心に名前をつけて」.
  - The residual 玉木部長 in narration.
- **U05.**
  - Km's red heart (gift / leftover / reconciliation).
  - Y's 縁切り object.
  - The grove's tilt [scene-level argument vs Kj's sibling self-description].
  - The order of Yk's memory insert vs BW-V05.
- **U06.**
  - 温×虎 [referent never made explicit].
  - Yk's mother's 「……ひょっとして、君のことなのかな」.
  - Kj's added embrace.
  - Whether the race was engineered.
  - The hair line.
- **U07.**
  - H1 (Rico's decision; concealed persistence favoured, transfer live).
  - H2 (the unlocked room).
  - H3 (みのり's knowledge).
  - H4 (Km's motive).
  - H5 (Kj's opposition).
  - H6 (Y's jealousy cues).
  - H7 (N's 先送り: maturity vs avoidance).
  - H8 (田中's awareness).
  - H9 (the kiss offer: tease vs sincere; the plate tilts, illustrations cannot decide).
- **U08.**
  - The phantom Kj (A favoured).
  - N's 「意外とショック」 (rivalry / protectiveness / attraction).
  - Kj's stance (curation favoured; romantic vs familial UNRES).
  - Sk's 「あったかい」 (literal referent; affective rival).
- **U09.**
  - The 人影 (unranked).
  - Why N could not say yes (a–d).
  - Y's motive for backing 桜井.
  - Km's promise (club favoured).
  - Ti's anime disclaimer (PERF vs CHG, S-051).
  - Sk's 「女の敵」 [hearing caveat].
  - Whether speech or costume won.
  - 桜井's reversal.
- **U10.**
  - 「浮気だよ」 / 「誘おっかな」 (catalyst leaned, not decided).
  - Y's probe (a/b/c).
  - 「約１名」 (Rico / Kj herself / Y; principal and specialist both favoured Rico, the review added Kj).
  - Hb's 想い (Sa vs a family matter, HYP).
  - Km's silence to Ti.
  - Yk's fence (D1).
- **U11.**
  - p0102 (privilege ≥ teasing > boundary; motive UNRES).
  - p0028 (formula head vs panic).
  - Sk's 「久しぶり」 referent.
- **U12.**
  - The rainy night [P ranked a sexual reading, S declined any; both rejected, so the night is unranked].
  - The p0124 referent.
  - The 7W2 reflective faces.

**CA-SYN-096 — Open on witness or method (no admitted text can settle them).**
- The Sk eye-colour plate (U07 Disagreement 8: principal vs specialist; the reviewer did not view).
- Authorial vs editorial origin of the BW → SSS edits (U08 S-030).
- 旧校舎 vs 西校舎 (U08 D10).
- The SSS 「初夏」 tension (K11).
- BW-V08 『れ』 (U09 row 35).
- Rico 「生徒会で不在」 on 6 Jun, before her council entry (U10, unreviewed).
- ナギ's ママ (U10).
- Art-book plates lacking dialogue captions as non-equivalent witnesses (U11 R-009).
- Rico's class (U07 → U12).
- Am's "26".

**CA-SYN-097 — Where this synthesis leans, and why I do not close the item.**
- I lean toward I1 and I3 against the commercial and comic rivals, because those rivals explain quantity but not placement (I1) or invariance under thematisation (I3).
- On Km → N, Yk → N and Y → N, I decline to lean. What is absent is a *declarative* interior: interiors about N exist for Y (comic, inferential) and once for Yk (undecided), and none states a feeling. That absence is at least partly designed (CA-SYN-012), and silence cannot be scored as a finding. Y's V08.5 W20 is the one interior passage that tilts toward latent interest; I record it and do not score it (U10 C18).
- On Kj → N, I follow the records' carried UNRES. Kj's own sibling framing is the strongest single SR and cannot be overridden by Gon's argument-level challenge.

## Review disposition (rev. 1)

Against `06_synthesis/SYNTHESIS_REVIEW.md`. The table covers every row addressed to C, plus the cross-document (X) and omission (O) rows that bear on C. Every changed item was re-opened in `02_reading/` before editing. "Confirmed" rows required no change; I re-checked their sources only where the row touched a revised passage.

| Review row | Disposition | Action / reason |
|---|---|---|
| CA-SR-001 | ADOPTED-MODIFIED | CA-SYN-023 rescoped to "in the Crew-A record (U09 §1, §6)"; SSS / V08.5 W11 not swept, so no corpus-wide claim. Kj's 結婚式 line (V07:s024:p0404, verified) and Yk's 友達として好き named as excluded rivals; N's 「初めてだから」 (V08:s038:p0021) added as in-story corroboration, not a check |
| CA-SR-002 | ADOPTED | "First time" removed; audit = OBS, novelty = INF moderate, "new in kind" (U09 §4); "maker of losers" marked as my INF. Premise line p0105 added (verified) |
| CA-SR-003 | ADOPTED (confirmed) | No change |
| CA-SR-004 | ADOPTED (confirmed) | No change |
| CA-SR-005 | ADOPTED (confirmed) | No change |
| CA-SR-006 | ADOPTED | CA-SYN-075.1: narration split; V08:s036:p0205 and p0207 say 1-E (verified). Appendix U12 note annotated. UNRES kept |
| CA-SR-007 | ADOPTED (confirmed) | No change to candidates; see O-02 |
| CA-SR-008 | ADOPTED (confirmed) | No change |
| CA-SR-009 | ADOPTED | "Within the corpus" added to CA-SYN-091.4 and CA-SYN-053 status |
| CA-SR-010 | ADOPTED-MODIFIED | Scoping kept, but CA-SYN-012 corrected beyond the review: p0617 and p0578 are **speech** (SR), not interior; only p0561 is FI and its object is unnamed (INF that it bears on N). See revision log item 1 |
| CA-SR-011 | ADOPTED (confirmed) | No change |
| CA-SR-012 | ADOPTED (confirmed) | No change |
| CA-SR-013 | ADOPTED | CA-SYN-070: Y's mock 「部長さん、早く選びなよ」 (V07:s024:p0055, verified) recorded as a located exception; base forms unrenegotiated |
| CA-SR-014 | ADOPTED-MODIFIED | CA-SYN-011 → "first-person narrator". Y's embedded 面談報告 located and verified (V07:s020:p0089–0106; the review's "message" is a written report). Kj's fiction cited to E, not re-verified |
| CA-SR-015 | ADOPTED | I2: Rico → N 「……待ちますよ、私」 (V07:s034:p0050) and Ti → N 「──まずは友達から始めませんか？」 (V08:s038:p0038), speakers and locators verified |
| CA-SR-016 | ADOPTED (confirmed) | No change |
| CA-SR-017 | ADOPTED | CA-SYN-090.3 → "no Yk interior about N after V06"; Yk/Ay interior (V08_5:s012:p0049) cited. Same scoping applied in §4.3 |
| CA-SR-018 | ADOPTED | Appendix coffee locator → V08:s028:p0218 (verified: p0218 N's line, p0219 Ti, p0220 N's explanation) |
| CA-SR-019 | ADOPTED (confirmed) | No change |
| A43 (§3.1) / §4 row 7 | ADOPTED | 角砂糖 「八奈見用」 → V09:s036:p0015 in §5.1 and I3; p0014 is N's offer of sugar to **Sa**, now stated |
| CA-SR-X-02 | ADOPTED-MODIFIED | C was marked correct, but my re-check found a related overstatement the review did not test: "Y's interior about N is never given" (I3) and "interiors about N almost never shown" (012). Y-focal interiors about N exist (V01:s018:p0007, p0011; V08_5:s048:p0068–0119). Corrected in CA-SYN-012, 051, 080, 082, 097 |
| CA-SR-X-03 | ADOPTED | U06's reading (interior concedes an unnameable feeling) adopted with the narrower rival kept live; p0578 labelled SR |
| CA-SR-X-04 | ADOPTED | = CA-SR-006 |
| CA-SR-X-10 | ADOPTED | = CA-SR-013 |
| CA-SR-O-01 | ADOPTED | 「──楽にしてあげなよ」 (V09:s020:p0532, verified with p0530) added to CA-SYN-090.9 and to I2 "What weakens it". It is counsel to end, not to defer. Q136 is the U12 principal's question (U12 S-007), not an ANALYTIC_STATE ID as the review says |
| CA-SR-O-02 | ADOPTED | All three V08 人影 loci added to §2.2 (s016:p0132 Y; s030:p0007 figure N takes for Sk; s039:p0281 unnamed), verified |
| CA-SR-O-04 | ADOPTED | CA-SYN-011: the withdrawn U12 focal-naming rule and the metanarrative beat at V09:s036:p0248 (verified) |
| CA-SR-O-06 | ADOPTED-MODIFIED | A method note is folded into CA-SYN-012 ("U10 R-011 is V08.5-scoped"; my own scan states its scope) rather than a separate section |
| §5.4 (money / favour economy) | ADOPTED | CA-SYN-066: four V09 transfers added (s020:p0935, p0947; s030:p0063; s016:p0238), all verified |
| CA-SR-020 (D row; C cited as correct) | ADOPTED (cross-check) | C's CA-SYN-052 step 1 made explicit: p0550 context, p0555 self-gloss, "not a romantic earlier state" |

No review row addressed to C is REJECTED.

## Revision log (rev. 1)

1. **Heroine interior about N (coordinator item 2).**
   - Re-read V06:s023:p0555–0639, V01:s018, V02:s034 (lines naming N), V04:s023, V05 Y/Km Intermission (s000:p2702–2799), V08_5:s015 and V08_5:s048.
   - Scanned narration lines in which Km or Yk co-occur with N across V02–V09, SSS and the BW pieces. This was a heuristic scan, not a full read.
   - Findings:
     - Yk: one FI bearing on N (V06:s023:p0561), with the object unnamed. Her denial (p0617) and 「なんでぬっくんなのか」 (p0578) are speech. Nothing after V06; nothing found before it.
     - Km: no interior about N located. V03:s033:p0090 is N's NP, not Km-focal.
     - Y: interiors about N exist in V01 and V08.5 W20, comic and inferential, none naming a feeling. "Never given" (I3) was wrong.
   - Revised: CA-SYN-012 (rewritten), 014, 040 (§4.3), 051, 054, 056, 080 (I1 items 6 and "What weakens it"), 082 (I3), 084, 090.3, 097.
   - I1 is narrowed, not reversed. What is withheld from everyone is a *declaration* of feeling, not interior access as such.
2. Rescoping and status fixes: CA-SYN-011, 023 (two items), 052, 053, 066, 070, 075, 090.9, 091; §2.2 人影 loci.
3. `verify_anchors.py` re-run after the edits: 269 located anchors (body, disposition and log), 0 failures. Unlocated anchors were searched across the reading copies and found, except the four image-only texts already marked per-record.
4. **Unit-record and cumulative-file issues** (frozen files not edited; record for the final manifest):
   - U09 CA-EV-U09-005 and §4 l.74: coffee line is V08:s028:p0218, not p0220.
   - U12 §12 row 14 and §6, and ANALYTIC_STATE §1.1: 角砂糖 「八奈見用」 is at V09:s036:p0015. p0014 is N's offer to Sa.
   - U06 l.307 groups 「なんでぬっくんなのか」 (V06:s023:p0578) with "her own interior". It is speech (SR). D01's SELF_REPORT label is correct.
   - U10 §3.3 / R-011 and CA-DX-U10-12: "anywhere" must be read as V08.5/BW-scoped.
   - U10 records W20 (V08_5:s048) as Y FI-3P (CL-009) but does not register p0075 「なぜか安堵」 or p0087 among the Y → N interior data. This is an omission, not an error.
   - The review's "ANALYTIC Q136" is U12's principal-question ID (U12 S-007). No Q136 occurs in ANALYTIC_STATE.md (searched).

---

## Appendix: working notes

These are raw reading notes, made unit by unit and preserved across one context compaction. They are **not part of the synthesis**. Where they differ from §§0–11, the sections govern. Anchors here were taken from the unit records and were not all re-verified. Abbreviated locators (`sNNN:pNNNN`) refer to the unit's main volume.

- Started: read SYNTHESIS_PROMPTS, PARTICIPANT_BRIEF, MANIFEST, CONCORDANCE, NEUTRAL_STATE, ANALYTIC_STATE.
- Reading order: U01 → U12 UNIT_RECORDs.
- Barrier note: AGENTS.md of <LOCAL_ANALYSIS_ROOT> was injected into my context by the harness (AV-tooling routing text only; no Makeine content). Not opened by me; record in §0.

### U01 (V01 + BW-V01) — read in full (996 lines)
- Frame: ~13 days pre-summer yr1; 1-C. Chapters ～N敗目～ + 3 Intermissions (3P: s018 Y-focal; s026 Konuki-focal; s032 Sk-focal; BW "Intermission" is 1P N). Main chapters never leave N's perception (CL-002).
- Irony vs narrator: expired can omurice s018:p0012–0015 「誤差みたいなもの」 → N 「旨っ！」 500yen s021:p0147–0150; red-rice onigiri by Kj s032:p0028–0030 (挨拶用に) echoes s023:p0046.
- Split tsukkomi (CL-019): spoken compliance / narrated retort (s015:p0006–0007 「もちろん噓です」); 誤解 chain s011:p0080, s013:p0254, s019:p0048–0049; girls read N's unspoken thought (Y s017:p0401–0424; Km s029:p0902–0905) CL-020.
- Ledger 《本日の貸付金残高》 3,617 (s017:p0004) … sandwich 「……２，８６７円」 s033:p0099 → 《貸付金残高：０円》 p0203 = unilateral write-off; outlay exceeds debt s025:p0123.
- Rumour built from N's own voiced lines (s033:p0328 ← s017:p0019 結婚してくれ, 二人きり p0331/0336/0350) CL-006.
- Ch4 title 「負けヒロインを覗く時…」 s033:p0000 echoes s017:p0070; whose loss: N (s037:p0021–0024 振られ人), Y's public loss, reader-address — three live.
- Genre literacy as tool: 「伊達に幾多のラブコメを読んできた」 s013:p0007; label fixed on Y s013:p0029; Yk labelled pre-loss s021:p0250; Tk 候補 s029:p0629 (musing). マケイン leak s025:p0102–0111.
- N model error: 「通り雨に翼を休める鳥」 s031:p0006 falsified (CL-021).
- Consent principle (CL-022): Y 「そんなん私が決めることだし！」 s035:p0022; 「コンセンサスを取ってください！」 s035:p0014; N narr s035:p0025–0026; Tm 「打算」 s029:p0309–0313.
- Km's story omurice rhyme s029:p0252–0263 (CL-023).
- Withholding: N's write-off motive to reader only s033:p0137 vs speech 「俺が……嫌なんだ」 p0138 (ambiguous; Y takes "linked" sense); 「今はいいや」 s035:p0168.
- Self-image vs conduct: 心細さ s023:p0027 → denial p0038; Y noticed him s017:p0054; mediation mixes liability-avoidance s029:p0782–0790.
- Y: interior once s018:p0007 「あの男の反応はどうにも気に入らない」; grief 「身体が分かってなかった」 s017:p0414; 「全然ふっきれてなんてない！」 s033:p0428; s035:p0004; co-produced rejection s011:p0024–0037 「謝らないでよ。馬鹿」 → 「謝んな！」 s033:p0430; あなた at climax OPEN (D-4). Money: pocket-money short (SR), household strain weak (RV-17). Mother s017:p0028–0030 still scripts Y+草介. Lost morning pick-up s023:p0194.
- N→Y: stages; 「八奈見と並んでこうしていられる時間が好きだ」 s037:p0052; 「八奈見と正面から向かい合えたんだろうか」 s033:p0417 (R-adjacent); REMOVED 「心は半分取られた」 s035:p0125 (=Sōsuke context, RV-13); 胸が締め付けられる s033:p0072 = distress (RV-14). Friend request s037:p0004; Y 「君のことは友達だと──」; 「……そっちかー」 s037:p0014; 「頼むぜ、振られ仲間」 s037:p0058. Y→N: 「断るけど」 s029:p0844; 「だって温水君だし」 s035:p0139; pique four readings (CL-014). Concealment protocol 不文律 s033:p0027; Y seeks acknowledgement s033:p0069.
- Yk: ぬっくん coined in delirium s019:p0110; 「甘えたい時もある」 s029:p0131 (3 readings); privacy principle s029:p0088; joins club as exit line s025:p0020; 女同士 s019:p0124; reads N's gaze s033:p0215.
- Km: 3 channels (stutter/text/imperatives); confession to Tm, 「ちゃんと見てくれて」 s029:p0568, 「勝った」 p0911; 泣く、から s031:p0000; 「先輩いないと、寂しい」 s031:p0061; 温水君→温水 (spare key s017:p0238)→お前.
- Kj: 中2 桃園 council 庶務; curry plating s032:p0011; 「再来年、一緒に通えたら」 s032:p0021; gatekeeping 面接 s023:p0055.
- Tk/Tm: Christmas line uptake s029:p0767–0770; 「悪い虫」 p0815; Tm 「お前が決めることじゃない」 p0591; 「百年分、惚れ直させてやる」 p0824. Tk insecurity p0738–0741. Burger date p0757.
- Address: N→Y 八奈見さん invariant (s011:p0056→s037:p0053), narration 八奈見/こいつ; Y→N 温水君 (あなた first contact); Yk 焼塩さん→焼塩 at licence 「タメじゃん」 s029:p0123; Km 小鞠さん→小鞠 「よ、呼び、捨てっ!?」 s021:p0448. そういうとこ refrain begins s017:p0362.
- Plates: four captions quote dialogue; Y plate idealised bento (R-017). img00011 not evidence of N's view.
- Ordinary life: N famires solitary; pays from 虎の子 s013:p0287; bento sequence; Km butter rolls + milk, 1-/10-yen repayment s035:p0109–0118 「特濃……１０円、高いやつ」; N left out of class LINE s023:p0228.
- OPEN: RV-19 peek; D-4 あなた; CL-008 three readings; 「そっちかー」 tone.
- BW-V01 colophon 「2020年」 likely typo (UNRES).

### U02 (V02 + BW-V02) — read in full (836 lines)
- Frame: 8月後半 → first day of term yr1. Yk's undeclared love for Ay (dating As). Chapter titles: girl full name + verb (1,2,4); 3敗目 parodies John 8:7, literalised by Y's stones s030:p0163.
- FORM BREAK (CL-002): unlabelled 3P Yk-focal section INSIDE 4敗目 (◇ p0093/p0274; 「檸檬の記憶」 s034:p0094); names 檸檬/光希; does not clearly enter Ay (p0269 guesses). N-absent extradiegetic close p0379–0392 ending 「そして焼塩檸檬は口を開いた」 (title becomes last line). Decisive scene removes the self-styled 背景キャラ narrator (s027:p0212). Extradiegetic interiors (s033:p0012 祖母の贔屓目; s034:p0232 suppressed 「──たとえ、あなたの傍にいられなくても」; p0234 「これは気付いた瞬間に終わった恋だ」) differ in status from N's labels.
- Graded withholding (CL-003): わがまま withheld from all (s034:p0388–0391 「二人だけの小さな秘密」; img00018 hand-lead = HYPOTHESIS); withheld from N given to reader (As's last tracking s033:p0055–0061; battery riddle s036:p0054–0059); N withholds from characters (Yk tears s032:p0001–0009; 「それを言うのは俺じゃない」 s032:p0060); out-of-order disclosure (primping s019:p0030 → s030:p0643–0647 「可愛く見られたいって」).
- Embedded texts rhyme (CL-004): Km 『婚約破棄は高らかに！』 vs As 身を引く覚悟 s021:p0149 / 「口だけ」 s027:p0306; Yk's fairy tale s027:p0255–0263 = Ay's 推薦 coaching (s034:p0159–0178); 絵日記 「車に乗った５人の男女」 s036:p0206 includes Yk who wasn't in the car (R-001); Y's 『君におはよう』 (H echo HYP); Tk's story OPEN (RV-27).
- 悪い子 motif (CL-005): Y s030:p0534; Yk 「あたし……あたし、悪い子だ」 p0662; N 「ありがとう、悪い女」 s032:p0032; N 「誰だって少しだけ悪い子でいいはずだ」 s034:p0375; As 「私こう見えて悪い子なんです」 s036:p0067 / 「……もう知ってる」.
- Genre roles assigned by N (S-008): 正統派負けヒロイン s011:p0009; 勝ちヒロイン s023:p0202; 鈍感主人公 s027:p0171; 「背景キャラの出番じゃない。だけど焼塩には、追いかけてくれる主人公はいないのだ」 s027:p0212–0213. Resolution = acknowledgement not reversal. Epilogue title 「ハッピーエンドの向こう側」 answers 「めでたしめでたしで終わりなの」 s027:p0267. Game metaphors drop out at peaks (S-009). Humour beat after each climax (S-028).
- N: initiative self-generated (HYP favoured): 「自然と口が動いた」 s021:p0174; chases; 「もう少しだけ責任を取らなくちゃいけない」 s027:p0331; walks out before Y names shrine (s030:p0524 vs p0527, RV-17); 「考えるより先に動くと決めた」 s034:p0345. Minimises: 「俺たちは最後まで外野の立場だ」 s036:p0169. Self-indictment 「甘えた妄想だ」 s027:p0204–0206; 「希望の灯を消しに来た執行人」 p0230–0234; misreading → apology (R-009 「結構大人だよな」 p0063 falsified at p0161). Careless breach of Ay's kiss s030:p0624–0629. 自分 to strangers/adults. Ethic from Tk 「何でもすぐに解決を急ぐのは君の悪い癖」 s030:p0222 + Y 「八奈見の言葉を借りれば」 p0348.
- Y: resolution SR (「一学期の私じゃない」 s013:p0174) collapses; 「……世界なんて滅べばいい」 s019:p0146; 「浮気だよ？」 p0258; Karen-shadow s030:p0466–0480. Moral agency: 「私、檸檬ちゃんの友達だから彼女の味方だよ？」 s021:p0166; 「守ってあげられるのも、𠮟ってあげられるのも。私たちだけでしょ？」 s023:p0044; midnight 「取っちゃえばいいんだよ」 s030:p0514 + concession p0516. Didn't know N's given name 「私、知らなかったのに」 s021:p0079. Weight strand begins (太ってないですけど!? s019:p0177). Epilogue 匂わせ trap → asks to borrow **Ay** as fake boyfriend s036:p0272; N 「……八奈見さん、彼氏作ったら？」 s036:p0282. 八奈見ちゃん persona self-ref s028:p0127; あたし once s019:p0228.
- N stops Y's critique of As s030:p0491–0494 「他の人を悪く言って欲しくないっていうか」 + 「我ながら少しキモイ」 p0495; polices speaker not argument; endorses her p0505.
- N→Y strongest yet: 「八奈見と自分の差を感じる…焦燥に似た感覚」 s030:p0519–0520 (maturity comparison; R-adjacent UNRES). Y→N NR better supported (S-031).
- Yk: 「テンパるとすぐ逃げ出しちゃって」 s030:p0590 + counter-pattern 見張り役 s032:p0068; 「あたしの惚れた男なんだから」 s027:p0161 slip; Ay past love conceded by silence s034:p0216 「光希、あたしのことが好きだったんだね」 (past tense); 「好きだよ、光希」 p0381. Back to ぬっくん 「そーゆーとこだなー」 s032:p0080. Yk→As 檸檬さん/チハちゃん s036:p0071–0075 (most measurable change). Gm = ex-professor; adult care network (Tk + track captain met Yk's mother s030:p0105).
- N→Yk: 「───綺麗だな」 s030:p0554; 「俺だけは彼女の涙を忘れないでいよう」 s032:p0001–0002; cedes escort to Ay s034:p0350 (counts against R).
- N↔Ay friendship replays V01 「いつの間にか友達」 s034:p0319–0328 「前回はプロポーズをする側で、今回はされる側」. Ay obliviousness domain-specific.
- As: GPS, 「口だけ」, keeps device; N declines it 「……いや、遠慮しとく」 s027:p0354; N uses standing 君 to As (5x). As 和彦さん once (functional, s021:p0064).
- Km: critic→peer 「好きなモノ、書くのが一番」 s017:p0008; 久遠ウサギ 日間総合8位 s015:p0071; class 1-A (BW s001:p0006); siblings. 死ね token.
- Kj: interview carried out s011:p0082; bonus s038 imouto LNs with 付箋 → 「お昼ご飯の準備が出来ましたよ」 p0040 (menace/tease/hurt live). Gon (Mikawa dialect) calls Kj ヌクちゃん s022:p0007.
- Sk: 古都さん→月之木先輩 repair s015:p0020; tie + long black hair 「……ごめん……野暮を……した」 s036:p0129.
- Plates: only Kj caption quoted; plates composite/trailer (00002 uniforms vs disguises).
- Ordinary life: sōmen salary s011:p0042; no ledger in V02; 回し飲み boundary s019:p0165; N refuses to share 五平餅 then loses appetite; Y's size secret.
- OPEN: RV-27 Tk story rhyme; D-12 Km→Y address; img00017.

### U03 (V03 + BW-V03) — read in full (1105 lines)
- Frame: 14 Oct (s010:p0004) → early Nov yr1. Spine = institutional succession: Tm retires after ツワブキ祭; N's inward half-claim 「部長なんて俺の柄じゃない。ないが、どうしてもというのなら──」 s013:p0088 → Tm names Km p0089; N 副部長 p0095; Tk wanted N as 副部長 s029:p0613. Km 「一人で、しないと」 s019:p0265; collapse 過労と寝不足 s021:p0179; 「最後まで、わ、私に書かせて」 s023:p0028. 117 visitors s029:p0578.
- Form: labelled Intermissions stable (3); growth in non-Intermission 3P (epilogue s037 Tk-focal; bonus s039 Am-focal; BW part 2). s016 watchers = Tk/Km HYP; s034 Gon-focal (Kj's photos; Ti 「解釈違い」 p0028; Km 「猛烈な追い込み」 p0024). Tk's April enrolment of N s037:p0023 (FID; unknown to N).
- Km stammer vs fluent LINE (CL-004): 『私には文芸部しかないの！』 s035:p0689; medium governs disfluency. わたし hiragana at strain (s023:p0014; s035:p0191).
- N background self-image vs others' credit (Tm s037:p0017; Ko s039:p0031–0033 「彼の存在が…意外と大きい」). Self-blame not passivity (「何度も手伝うって言った」 s021:p0119). Substitution habit (s035:p0018/0025/0029, p0175 「やっぱり、活動報告は俺がする」); Km 「部長なんて、やりたくなかったよ！」 p0194; 部長会 false claim 「文芸部部長の温水和彦です」 s035:p0577; Hb waiver 「手続きの有無は些事にすぎない」 p0583; registration not shown. 「──悪いが小鞠、間違うのは俺だ」 p0570 (narration). Reconciliation in club group chat (p0681–0750); 『俺、ずっと一緒にいるから』 p0786 glossed 「辞めないから」 p0788. 「頼むぞ──部長」 p0806; 「俺でいいのか？」 p0799. N four-state change s019:p0259 → s029:p0617 → s033:p0124 → s035:p0721/p0786. Corrected projection 「同じ側の人間だと思っていた」 s035:p0701; 「俺は一人でも大丈夫で、むしろそれが好き」 p0702. 「最後は自分がしたくてやっていた」 s029:p0581.
- Ethic imposing vs drawing out (S-004): Tk s037:p0014; Kj 「決して自分の考えを押し付けたりはしませんでした」 s035:p0428 → N 「ただのエゴ」 p0447–0449; Y 「自分の気持ちを伝えるだけじゃ、会話じゃない」 p0359; 「𠮟られて楽になろうなんてさ、それはいかんよ」 p0346. 「文芸部のために小鞠がいるんじゃない」 p0760.
- Genre deflation: 「学園祭デート──」 s029:p0376 is N FORESTALLING (妹枠 p0363–0364); plate 00004 captions it out of context (paratext inverts). Y 「学園祭マジックにはまだ早いって！」 s027:p0013 (misreading; deferral). Kj 「月が綺麗ですね」 s035:p0459.
- Institutional plot; lateral favours rule-bending (Tk truck, Kj rota, Hb waiver). 結果責任 title. Comic chains (burial; コンサル 「来期は解約」→「契約更新」→「任務完了」; そういうとこ last line s037:p0055).
- Km: loss = loss of place 「私がそこにいなくなったのが……寂しい」 s019:p0236 (corrects N's humiliation reading p0167–0171); counterfactual s033:p0092 → 「──部長のこと、好きになってよかった」 p0102. Renames Tm 玉木先輩, reason SR s035:p0196 (address as grief-marker). Domestic load (siblings 進/陽奈; nursery pickup s021:p0204). Fine with small children s029:p0125. Km→Y first direct address s035:p0044.
- Y: organiser/consultant (LINE group 「一人で全部抱えちゃうから」 s023:p0267); first real food gift 「１個あげるし、一緒に食べようよ」 s025:p0070 / 「つまり俺に食べ物をくれるってこと?!」 p0072; financier = N's 菓子折り (RV-11). Consolation N→Y bento s013:p0256. Y's 『あきらめません、言うまでは』 (××君 = N? Hm's OR s035:p0271; OPEN). Hm calls Y 親友 s035:p0264. Tm: Y would ghost if boyfriend s013:p0098. No あたし in V03. 抜け駆け pact s027:p0000.
- N→Y: 「なんとなくモヤモヤ」 s019:p0357 (西川); 「なぜか苛立ち」 s029:p0506; 「なぜだか泣きそうになった」 s035:p0229; vs 「ラッコに恋はしないだろ」 s013:p0385. UNRES. Y→N: BW narrated relief 「八奈見は、焼塩の態度にホッと息をついた」 BW:p0096 (extradiegetic).
- N→Km: 妹枠; 「目を奪われた」 s033:p0094; 「一瞬息がとまった」 p0103; 「……あ、はい。友達です」 s021:p0297 (drawn by child). Km→N: hem grip; 「どうせいなくなるくせに……これ以上、優しくしないで」 s035:p0699. R not established.
- Kj: read Y's LINE and replied in N's name s013:p0197; 「進捗を管理しないと」 p0195; password = Kj's own phone (RV-13); 「笑っているお兄様の隣にいるのが、佳樹の願い」 s035:p0438; Gon 「ブラコン…いや、それ以上に見えなくもないが」 s034:p0011.
- Yk: タカ坊 wager switched to 1500m s029:p0473–0492; 「ぬっくんはあたしをもっと頼りなさい！」 s023:p0172.
- Tk self-indictments 「余裕ぶったクソ女」 s029:p0633; 「踏み台に」 s031:p0010. Tm's 元カレ目線 teasing (RV-14).
- Hb first substantive: 「志喜屋の手前…」 s015:p0034; 仮廃部 s029:p0155; Ti rule-keeper, imposed にゃ; Ti→N あなた 「あなた……大丈夫ですか？」 s035:p0598. Hb→Ti 天愛星君; Sk→Ti 天愛星ちゃん.
- 『』 = text/remote voice (RV-22).
- OPEN: D9 act vs talk; RV-32 ××君; Y 「いかん」 dialect; 責任とれ covert claim HYP.

### U04 (V04 + BW-V04) — read in full (764 lines)
- Frame: mid-Dec → 終業式 Fri 25 Dec yr1 = N's 16th birthday; epilogue 27th. BW-V04 = Y's 16th birthday Sun 29 Nov (N cooks, 『食肉大全』; Y 「私の誕生日知ってたんだ」 BW:p0182; N 「偶然見つけてさ」). Chronology inconsistency (8 days twice s011:p0426 vs s015:p0461) not evidence.
- Engine coercive: Ti confiscates Tk's ナマモノ BL zine (N 攻め; 発行人 部長の温水君 s011:p0231); 「あの二人の仲に決着をつけてください」 s015:p0455. Sk's leverage 「弱みを握り…恩を売る…」 s011:p0392. N refuses blackmail 「…交渉ではない。脅迫だ」 s013:p0343 (braking cue Ti biting lip p0342); fairness move sets conditions s015:p0452; 正攻法; 『共通の敵』 s024:p0075. But N lies (karaoke Y s019:p0253; Hb 「恋の悩み」 s026:p0116; Sk false invitation 「誘ったこと自体が噓…最低だな俺」 s027:p0321; muffler to Y s036:p0111).
- Form: five non-N sections (s016 Kj/Gon; s023 Ti+Yk — Ti's 「結婚サギ師」 theory 「どちらにも採れる言動で相手を誘導しつつ、責任を回避する」 p0031, Yk 「天然」 p0039; s027 Tk-focal unlabelled under timestamp header; s030 Ti; s039). s027: Sk 「私……古都さんに……なりたかったの」 p0095; kiss p0158; Tk restraint 「これ以上はいけない」 p0104, 「そっとしておこう」 p0184; 「だって私、彼氏いるから──って、なんの話よ」 p0170 self-cancelled joke. N: 「俺に知るすべはないが」 s029:p0039.
- Sk: affective opacity SR s027:p0111–0113 vs N 「先輩って、結構よく笑ってませんか？」 s029:p0015; imitation method HYP (S-056). Public question 「君は私と……付き合いたいの……？」 s033:p0127; N no 「恐れ多い」 p0131; 「……そっか……間違えた……」 p0135; 「次は……天愛星ちゃんの番」 p0146. Trigger 「私を……よく見てるんだね……」 p0124. UNRES (4 readings).
- N→Sk: hand comparison 「恋愛感情も下心もなかったと、そう思う」 s024:p0201; 「今の気持ちに名前を付けるとしたら」 s029:p0074; 「少しだけその視線を待っている自分がいる」 p0068. Hedged.
- Muffler: plant daydream 「天愛星（妹）は誕生日に手編みのマフラーまでくれた」 s011:p0414 → Ti's green muffler s033:p0330, アピタ shop-bought, 色違い p0346, priced as wages p0333–0336 → N lies to Y 「前から冷える日にはたまにしてたよ」 s036:p0111; 「ただ少しだけ、そうしたかっただけだ」 p0117. Ti first blush at spontaneous praise p0331–0332.
- 抜け駆け bracket: LINE s011:p0418 → 「温水君、抜け駆けは禁止だからね？」 s036:p0123 (referent unstated; OPEN).
- Pen: 「Ａｎｎａ　Ｙａｎａｍｉ」 「っ?!　間違えた！」 s036:p0094–0096; 「じゃあ名前だけ直してもらうから！」 p0103 (error slightly favoured; OPEN).
- Y: face management; 「──床」 s024:p0163 substitutability 「私の後、すぐに小鞠ちゃんにいって」 p0178; 「……私がいるじゃん」 s033:p0102; staged reverse rejection 「私に告りなさい…私が温水君を振る」 s036:p0059–0062; Eve with family + 円周率 (compatible); karaoke room with 草介 「あの頃はまだ……」 s019:p0235. Y's story 『勝負はこれから？』 ××君 latte seat-gap (HYP N echo). 「不覚のトキメキ」→「ノーカン」 s036:p0021–0033 (N).
- N misreads female motive (Y's exit = 「実は…出たかったんだな」 s033:p0263); reliable reporter / unreliable interpreter of signals aimed at himself (S-020). Real absence at gate s010:p0052.
- N 部長 standing self-description 「文芸部の部長として、この問題に取り組みます」 s011:p0410; OG garden-path s021:p0110–0115. 部長 for N comes from outsiders (Sk, Ko, Ti, Hb); Km zero.
- Withholding charged: Yk 「──全然、知らなかった」 s026:p0201; N 「……ごめん」; 遠慮 p0202.
- Km: crepe 「付き合ってもないのに、一緒にクレープ食べないだろ」 s013:p0578 → bites; metal 栞 「それ温水、だけ」 s026:p0010; 「手鞠か？」→「…………だ、黙れ」 (HYP self-signature); BL 「温水が攻めなのは、か、解釈違い！」 s013:p0127; わたし in anger s024:p0194; first named direct address to Y s019:p0103; tells Tk where Sk was s021:p0069.
- Ti: motives shift; 202/228; 塾 consultation, 普通のサラリーマン家庭 s019:p0391; 「あなたくらいの方が、私にはちょうどいいのかなって」 s013:p0552 self-glossed; objects 「下の名前で呼ばないでください」 x6; N uses 天愛星さん mostly; Ti marks own name unusual s030:p0023 (HYP). Ti→Tk 月之木古都→月之木さん→「月之木──さん」/先輩 s039. Ti 「──もう少し、いいんじゃないですか」 s019:p0491. Ti→N あなた→文芸部の部長さん→温水さん.
- Yk: 補習, club ban, 「特別扱いされるのは──ちょっと居心地悪い」 s026:p0215; 「２年生になったら、色々と決めなきゃ」 p0229; 「一人だと心細いの」 s021:p0141 (licensing N's care).
- Kj: ideal-partner list = N (s016:p0039, futon implied); rejected 8 boys (Gon); follows N on Eve; whom she saw OPEN (Sk vs Tm comic); 「お兄様には佳樹がいますよ」 s024:p0261; 腕枕 night s033.
- Tk/Tm: 幼馴染 (Tk-focal narration); Tk 前年度副会長; Tm 理転 A判定; 醸造 plan 「将来あいつの支えに」 s027:p0250; 「なかったことにしちゃいけない」 s026:p0351. Sk pushed Tm down 去年11月.
- Sa first: Hb's cousin s015:p0254; 僕; ひば姉; 「人前が苦手」; narr 「八奈見よりよっぽど女らしい」 s013:p0068.
- Hb misreads 「君は──恋をしているのだろう？」 s026:p0094. Ko 「もう少し正面から向き合ってあげれば良かった」 s033:p0182. H 「自分の気持ちは、早めにはっきりさせた方がいいぜ」 s033:p0218.
- Narration residual 玉木部長 s024:p0062 (OPEN). Plates all in-context.
- Chapter title 「私の心に名前をつけて」 voice OPEN (Sk/Ti).

### U05 (V05 + BW-V05) — read in full (972 lines). DEGRADED WITNESS: line-level locators; s000–s002 only.
- Frame: ~3 Feb → Mon 15 Feb yr1; Sun 14 Feb = Valentine + 学校見学会. Engine = N's misreading of Kj: 「チョコをあげたい人」 s000:p0106 (referent unstated); call 「── 橘 君」 p0180 with fair-play clue 「ゴンちゃんは────うん、あの子は関係ないよね」 p0171–0172; calendar 『橘君と豊川稲荷にお出かけ♡』→『お友達と勉強会』 p0607/p0632. Investigations (豊川 with Y; 桃園中 infiltration Yk-instigated s000:p1529; As bugs).
- Resolution layered: 橘's secrecy 「秘密にする約束だったのに」 s001:p1596; Kj honest withholding 「ひ・み・つ、です」 s000:p0211; one lie 「──お友達と勉強会をしてました」 s000:p1295; exploitation 「悪いことを考えたんです。お兄様に、このまま誤解していてもらおうと」 s002:p0945–0946; motive 「もう少しだけ──お兄様に佳樹のことを見て欲しかった」 p0998. 橘→甘夏 「ずっと憧れてました！　ずっと好きでした！」 s002:p0220; 「君の気持ちは嬉しいが私は教師だ」 p0238; 「１４歳……あと４年か……」 p0258.
- Grove scene (3P Gon-focal unlabelled ◇, s002:p0611–0735; N hears only end p0739): Gon 「自分の物にしたいんだら?!」 p0713; 「ヌクちゃんだってお兄様のこと大好きじゃん！」 p0717; Kj 「言えるわけないじゃん！　佳樹、妹だよ?!」 p0719; 「兄妹なんていつかは離れ離れになるんだよ！」 p0721; 「お兄様がいて、それだけで佳樹はいいの！」 p0725; Gon 「そんなの分かんないじゃん！」 p0730; Kj 「お兄様が好きな人は──男の人なんだもん！」 p0733–0735. Adjudication: slight tilt toward romantic-type construal at the scene's argument level; Kj's self-description stays in sibling frame (B). UNRES.
- Home: Eve café カップルストロー with male senior (= V04 Tm café scene) s002:p0865–0870; 「積み重ね」 speech p1062–1077; 「正しいからって正解とは限らない」 p1084; 「本命の妹チョコです！」 p1137; 「……ちょっとだけ違うかもです」 p1167; cheek kiss p1171; 「お母さんには内緒ですね」 p1179; 「お兄ちゃんは降参する他ないのだ」 p1182. Closing 「これからもずーっと一緒ですよ──お兄様」 p1537 echoes Kj's fiction 「──ずっと一緒だよ。兄さん。」 s001:p1355 (『出来の悪い邦画みたい』, implied pregnancy INF strong; Km 「……じ、自首しろ」).
- Form: 6 non-N sections (council Intermission ending on 桜井 「４人目の存在」; Y/Km Intermission — Y 「……なにそれ。私、知らないんだけど」 s000:p2746 re N's Yk outing; Gon/Kj; grove; Monday greenhouse; bonus SS Hm→Y). Section-specific naming close to focal character's usage.
- N: protective interventionism 「やはりここは兄として、しっかりと介入を──」 s000:p0508; 「お兄ちゃんそういうのは認めないんだけど！」 p2286; reconstructed 2nd-birthday memory 「──自分はお兄ちゃんなんだ」 p2482 flagged 「混ざり合ってできた思い出」 p2448; acceptance 「きっと幸運なことだと、そう思う」 s002:p0326; loneliness 「寂しさを感じてないと言ったら噓になる」 p1051. Tells Kj 「周りが勝手に決めつけちゃいけないよ」 p1076 but no self-correction re surveillance. BW-V05: he aimed for Tsuwabuki so Kj wouldn't give it up to follow him (s001:p0146–0147, then 「うぬぼれ」).
- N 部長 conduct (自己紹介シート; 部誌作成体験; 「部長として、ＪＫの歯形つきチョコを他人に食わせるわけにはいかん」 s001:p1032). 「知り合い以上、友達未満」 (Sk) s002:p0000. H 「一学期のころに比べたら全然違う」 s001:p0321; Y 「温水君、成長したね」 p0591. Km detects lies 「お前は噓をつくとき、いつも死んでる目が、キ、キラキラする」 s001:p1509.
- Chocolate tally narrated category: 「バレンタインデーとは家族にチョコをもらう日だ」 s000:p0036; 「文芸部の連中からはもらえなかった」 s002:p1338 — yet Km's bag 「し、試食しろ」 s001:p0157 and Y's truffle 「はい、温水君にも１個あげる」 s002:p0403.
- Km red heart 「一つだけ赤みの強いハート形」 s001:p0165; 「あ、あれ、１個だけ！　その、材料が足りなく、て！」 p0822; N's uptake 「文芸部への不義理が許された」 p0214. OPEN (A gift / B leftover with Kj cassis / C reconciliation). Km bath at N's house; N 「同級生の女子が入ってる…モヤモヤ」 s000:p3333; 「可愛──」 p3391. Km 「部長、役立たず」 to Y s000:p2737 (referential). 「そ、そういうとこだぞ！」 s001:p1549 (proximity). Km proposes N's house s000:p2991.
- Y: 縁切り power spot 「すごく楽しみにしてた」 s000:p0875 → 縁切り, object 「…………さあ？」 p0891 UNRES; self-theory of loss 「相手の一番は変わっても、自分の一番がすぐに変わるわけじゃない」 s000:p1163; 「先に言うことないかな」 s002:p0490 → hand-feeding refusal 「正解だ」 p0498 → 「全然私の欲しかった答えじゃないけど…伝わったよ」 p0514; stake 「私だって、君が巻きこんだ関係者なんだからね」 p0433; SS 「最近どうも自分を女子扱いしないヤツが一人いる」 p1705. Truffles self-bought.
- Yk: 補習/進級 at stake; memory insert 「温水」 / 「あいつ、俺の名前知ってたんだな」 s000:p1868–1870 vs BW 「同じクラスの人だっけ」 (OPEN order). Counsel 「もう少し信用してあげなって」 p2589.
- Ti: 「温水さん。最近、私を避けていませんか？」 s000:p0235; tutoring 取引; 「来年は生徒会長の選挙に出馬するつもり」 s002:p0578; nosebleeds (BL). N spoken 天愛星さん x2 (s002:p0541 objection, p0760).
- Sk: selfie gift; 「じゃあ今度──二人で行きますか」→「うん……」 s002:p0020–0027; Kj 「君に……似てる」.
- Kj council 副会長; 臨時入構証 s002:p1440. Gon dialect; 好き never self-applied.
- Ordinary: 温水 household meals (Kj larger share INF); 八丁味噌 curry; mother; album; 家内安全. Y's mother 市役所.
- Plates: verbatim/near-verbatim; ガ報 misdirection 「まさかの兄以外!?」 (paratext). Witness: emphasis dots (INF), 叱 drops.

### U06 (V06 + BW-V06) — read in full (956 lines)
- Frame: late Feb → ~1 Apr yr1 (2021 calendar INF). Seniors depart: Tk passes 名愛学院 last attempt s012:p0061; Tm passes national s023:p0324 (Km runs to N in tears 「ぬっ、ぬく──っ！」 s023:p0306, 裾-grab); graduation s020; surprise 部誌 s036:p0147; 「２年生だけの部」 s037:p0074. Tk 「温水部長、文芸部のことは頼んだよ」 s036:p0163; Tm 「温水、みんなのこと頼んだぞ」 p0134.
- Yk arc: declared date 「──じゃあ、ぬっくん。あたしとデートしよっか」 s012:p0131 (whispered after checking); STEP memo (mother); STEP2 finger-interlacing s014:p0373; shrine 「あたしの願いが叶ったら、その分誰かの願いが消えちゃう気がして」/「だからあたしは──願わない」 s014:p0276–0278 (trait evidence before disclosure); 「二人だけの帰宅部」 s016:p0016; stairs: 「特別扱いされる側もちょっとだけ疲れるの」 s016:p0007; 「あたしがいなくなれば──みんなが上手くいくんだよ」 s020:p1029; 「一人じゃ怖いの」 p1037. N 「俺は陸上部のお前を個人的に応援してるから」/「ただの俺のワガママだ」 s020:p1057–1059 (first-person stake, お前); self-judged 「これは卑怯な言葉だ」 s016:p0023. Yk 「あたしたちはね、どこかで負けるために走るんだよ」 s020:p1081 → handicapped 100m. Training (Y then Hb). Race: whiteout s032:p0327; 「……で、どっちが勝ったんだ」 s034:p0042; 「うわー、ギリギリじゃん」; 「──帰宅部、入りそこねたよ」 p0047; 「勝った後だからこそ」 p0053; N discounts 「ハンデ付きですから。お情けですよ」 s036:p0124. Outcome: both clubs, 中距離 (rhymes 倉田, Hb's 1500m memory); 「全力でわがままになるよ」 s036:p0017; 「部活以外の青春はいらない。欲しくない」 p0019; 「全国を獲るんだよ」 p0026; 「あたしから目を離すなって」 p0029.
- Yk→N: denial to Km (Yk-focal insert) 「ぬっくんのことは友達として好きだけど、恋愛感情とかそういうのはないよ」/「ガツガツこないから、つい安心して甘えちゃって」 s023:p0617–0622, but interior 「自分にすら分からない不確かな感情」 p0561, 「なんでぬっくんなのか」 p0578; to Tk 「そういうのとは、少し違うんですけど」 s020:p0843; Ay 「あいつより好きになれる人ができるまで──彼氏とかいいかなって」 s034:p0095; hair line 「２年もあれば、あたしの髪も伸びるかな」 p0101 (after reading N's long-hair preference s014:p0322) → 「そんな未来もあったかなって、こと」 s036:p0009. Requested infirmary privacy (Y: 「檸檬ちゃんに頼まれて二人にしたけどさ」 s036:p0087). Cake bite 「バレンタインのお返しだね」 s023:p0849. Mother 「……ひょっとして、君のことなのかな」 s023:p0791 (OPEN). Yk lives near N s023:p0739.
- N→Yk: 「１０回や２０回くらいドキッとした」 s020:p0121 + disavowal; 「誰も手が届かないくらい、魅力的で」 s020:p1067; 「あいつが俺のことを好き──だとは思えない」 p0949; 「俺の知らない誰か」 s034:p0062; counterfactual 「俺がもう少しだけ手を伸ばしたら、その先になにが見えたのだろう」 s036:p0094 (HYP) framed by 「焼塩檸檬という女を、俺はまだ全然知らない──」 p0095 (main narrative's last line of ch.4). Role answers to emotional questions: to Sk 「俺は焼塩の友人で、文芸部の部長ですから」 s032:p0220; 倉田 「ただの友人です」. Register as defence (認知のゆがみ; 「思わず敬語になる」).
- Form: titled Intermissions comic/corroborating; untitled inserts carry weightiest reader-only disclosures (s020:p0805–0866 Tk-focal: 「温水君を選ぶとは、いい趣味してるじゃない」, 「彼は誰のものでもないんだし」, Tk left council over 「男女関係」, 「…多分」; s023:p0542–0639 Yk-focal dawn). Leak-back imperfect (Kj adds embrace s020:p0550). Withholding from reader: N's own manuscript; star-sand purchase; race time.
- Km: initiative 「わ、私に、手伽わせろ」 s023:p0586 / 「手伝う、だろ！友達、だから！」 p0593; care 「お前のことは──私に心配、させろ」 s020:p0414; denials (Yk-focal) 「ちっ、違う──からっ！」 s023:p0627 / suppressed predicate p0630–0632 / 「玉木先輩の時とは、ち、違う！」 p0635 (comparative); Yk 「でも小鞠ちゃん、ぬっくんのこと意識してるよね」 p0628. 浮気 x2 (coaching 「あの人たち」; 「浮気は今回だけ、だぞ」 s036:p0208 = 退部 bet). BW vocative 「あ、開けろ、部長」 BW:p0139. N birthday keychain for Km.
- Y: 「むしろ私が温水君を振ったほうだよね」 s018:p0089; 「泣くときは私の胸、貸したげよっか」 s020:p0710; 「私そういうんじゃないからね？」 s025:p0065; デレデレ/「……毎日？」 (Hb); year-end 「最初はちょっとつらかったけどさ。友達みんな優しくて、温水君も──」/「……ま、そんなに悪くなかったよ」 s028:p0065–0069; 「あの二人、むしろ今が一番いい感じだし」 p0097 (against pining). 監視 not sabotage at 蒲郡 s017:p0046. 部内恋愛禁止 invented to Kj. N inference Y was 倉田's informant (unconfirmed). N hands Y his half-eaten cake s025:p0057.
- Kj: belief N–Yk couple 「ついにお兄様、焼塩さんと結ばれたんですよね？」 s020:p0547 → anticipated 「お兄様に彼女ができたら次は──」 s026:p0023 (Gon-focal); clothes bought by father at Kj's urging s017:p0009; SS Kj–As alliance 「私たちお友達になれると思いませんか？」 s039:p0074; bug №3; Kj's 「うたた寝」 in club room.
- Tk advice 「好きにしていいのよ。決めるのも、責任とるのも自分なんだから」 s020:p0855 (favour to 寺井); ワンチャン retracted s030:p0052–0063; 「後悔しないように好きにやんなさい！」 s036:p0177. Tm 第2ボタン.
- Sk→Tk: interlacing, 「一緒の布団」, 「……いけず」 s021; Sk→N 2am 「誰にでも……優しいんだね」 s032:p0222; 「……だっこ」→ piggyback; 「私の時も……頑張ってくれた……から……」 p0225.
- Ti: LINE exchange; 温×虎 推し 「現実と区別はついてますので！」 s020:p0667 (= N×Hb INF); 「会長との並びは温水さんが左の方が自然」 s028:p0193; bins phone photo of N. Hb coaching 「私が好きでやっていることだ」 s028:p0135; 「興味がないと言ったらウソになる」 p0164; secretly paced N.
- Yk's mother; ナギ 小6 「姉さん、友達来てるよ」. 倉田 「あの子の一番のファンは私だからね」.
- Embedded: Km 『或る面白い女』; Y 『君に決めた』 (××君 「食べかけとか苦手」 — N's cake counts against mapping); Yk poem 『トコトコトコ』 「怖いけど 君が泣いてるから走るんだ」/「みんながずっと 私の背中を押してくれてた」.
- Comic deflation of every romantic peak (EVAL). Titles redeemed off-sense (潮風の告白 = fatigue).
- Plate 00015 contradicts prose (shirt vs jersey). BW: Kj April-Fool 「血が繋がっていない」; Tk coda 「嘘がホントになってもいい」 BW:p0179; N 「意外とショックを受けている」 at Km's fake boyfriend BW:p0098.
- OPEN: 温×虎; mother's 「君のこと」; Kj embrace; race engineered?; hair line.

### U07 (V07 + BW-V07) — read in full (784 lines)
- Frame: 2年 start; club needs 1年 (「五人いないと廃部」 s012:p0017); Ko proposes Rico (suspended 1年). Arc = Rico's 10+yr hidden love for 田中雄二 (Tsuwabuki 国語, engaged to sister みのり). Caper: staged boyfriend (s016:p0511) → cat-café confession + break-in (s018) → N 「一緒にいるから」 misread as complicity (s020:p0261–0267) → leak-driven conspiracy (Ay/Sa→Hb,Ti; As/Kj advisors; Sk fake fiancée s024) → wedding op, photo achieved (s028–s032) → confrontation next to groom's room (s034). Vow 「……待ちますよ、私」 s034:p0050 / 「隠し通してみせます」 p0052 (provoked by N; bouquet drops p0049). N summary 「よい子の義妹でいることを決めた」 s038:p0033 (NARR). Kiss offer s036:p0065, declined 「あ、はい……しないです」 s038:p0007; 「意気地なし、ですね」 p0020 (echo s034:p0020). Rico attends ceremony 「制服に着替えて姉の結婚式に」 s038:p0025. Epilogue: 5th member s039:p0022/p0211; 「──２週間の仮廃部。」 s039:p0005; bouquet in bride's hands p0158 (みのり's knowledge OPEN; staff lost property 『このコートとブーケ、誰の？』 s034:p0076); 「お姉ちゃんには勝てませんね。この先、手ごわそうです」 s039:p0162; 「お兄ちゃんになってくれたら」 p0174 → Kj standoff 「お兄様の妹は佳樹だけ」 p0189–0195.
- H1 best fit: concealed persistence within accepted kin role (R-011), (c) transfer to N live supplement. H2 unlocked room UNRES; H3 みのり OPEN; H8 田中 「言い聞かせるように」 s024:p0539 UNRES; H9 kiss tease/sincere UNRES (prose 「やけに真面目な顔」 s036:p0063 vs plate 00017 smile).
- Non-N sections: s015 (Kj 1-F infiltration, identity INF), s023 (cause of Y/Km collapse; Rico 「八奈見先輩と私、似てるのかな」 s023:p0014), s027 (adults' dinner; みのり 「準備は──終わっています」 p0025; knows 「あんな騒ぎ」 p0029; Am 「２８歳」 p0022), s041 SS Gon-focal (Kj 「ふさわしくない」「かぶってる」; 「あの人でいいなら佳樹でも──」 p0041 cut off; Gon 「これ以上はいけない」). BW-V07 third person, N absent (Y,Km,Rico in N's room, Yk enters); KOMARI password follows Y's proposed order (BW:p0103,p0109; RV-23). R-003: non-N narrators borrow N's tsukkomi register → perspective claim, not independent voice (RV-22: BW narration not independent of N's voice).
- Rico: performance markers in non-N narration (「表情をいつもの笑顔に切りかえる」 s023:p0011; BW 「無邪気を装い」 p0104) vs collapse/tears s018:p0148–0162 (わたし once p0160; キライ). Terms for 田中 all reference, never vocative: お兄ちゃん→田中先生→お義兄さん (s018:p0100–0102,p0148,p0150; s039:p0146). Rico→N always 部長さん. 「初めて」 lexeme (s016:p0167; s024:p0089; s039:p0138). N's label 「この女はすべて計算づくなのだ」 s039:p0140 (face-saving after 転がされた). N's genre generalisation 「自分より相手の幸せを考える。そんな女たちを」 s034:p0025–0028. N tags 「絶対にバレてはいけない負けヒロイン」 s018:p0179. Embedded 時代小説 『夕暮れ長屋の始末人』 s039:p0054 (name echoes; dead sister analogue; INF).
- N: 2-C; withholding trait (s014:p0005–0006; tells girls under SD-card threat s018:p0245–0281; Y only 「今じゃないって、気付いてもらえたのかな」 s038:p0106; reader 「詳細は省くが」 s024:p0475); initiative extension (lectern, change of clothes 「覚悟していた」 s032:p0074); 「俺は今の自分を信じない」 s038:p0112; 物足りなさ re Yk s012:p0028 & Km s024:p0440 (role loss); V01 memory 「八奈見を拒絶して──傷つけた記憶」 s026:p0522–0524; 君 to Rico only s034:p0039,p0053; spoken 馬剃さん vs narration 天愛星さん s012:p0330.
- Y: 「八奈見杏菜１６歳」 s032:p0146; suspicion→crying for Rico (泥棒猫 = sister s020:p0003; RV-11 P claim rejected) → 「一年前の私を見てるみたい」 s026:p0292; diet (−3kg), エアうどん, 「食べるってなんだろ……」 s026:p0245; drops disguise voice s034:p0107; on 草介 「後悔なんてしてないから」 s026:p0302, 「踏みこめなかった」 p0300; written 面談記録 denial citing invented 恋愛禁止 (s020:p0094–0100; s016:p0111); blazer over sleeping N s038:p0027; zip 「みんなには知られたくない」 s038:p0046–0060 (Rico's dress); 「手を出したの？」 p0124; As/Hb 「ごちそうさまです」/「違うから！」 p0131–0133. Ramen promise s026:p0306–0309. Mouthed 「そ・う・い・う・と・こ・だ・よ」 s026:p0393 (N's lip reading).
- Km: 2-C; club-room complicity s012:p0064–0068; vocative 部長 once paired with Y's s024:p0055–0057 (「は、はやくしろ、部長」 p0056); head-pat 「ば、馬鹿……」 s024:p0468; defends Rico s020:p0034–0038 (N's 「俺もそれが言いたかった」 = lie p0039–0041); covert venue logging s028:p0040–0054; public diversion s034:p0137/s036:p0000–0012; 仮廃部 cause attributed to her by N hearsay 「小鞠のことを忘れていた」 s039:p0007 (N's own public exit s036:p0017–0024; RV-03).
- Yk: different class; 県予選→東海 s028:p0106; N 「微妙にぎこちない時期があった。理由は分からない」 s028:p0114–0115 (UNRES); 「幼すぎて」 p0126.
- Kj: 中3; 「佳樹はツワブキ高校を受験します」 s026:p0003; 「おはようから、おやすみまで」 s026:p0171; 「お兄様と結婚式挙げたいです」 s024:p0404; V06 「結ばれた」 belief not referenced (U06-27 MISS); N brushes Kj's hair, matching pajamas s024:p0776–0795.
- Hb 「かなわぬ恋に身を焦がしたことくらいある」 s024:p0423; 「一人の乙女だ」 s026:p0336. Ti in 田中's homeroom 2-F; 「秘密を共有するのも──悪くない」 s012:p0374; 「温水さんも水臭いです」 s028:p0332; 「会長が男で、温水さんが女で」 s028:p0349. Sk fake fiancée, polices register 「敬語……ダメ……」 s024:p0590; N 「夢──子は」 p0592; chapel kiss question p0729. As 「ダメです」 to Ay; apology re Kj s026:p0175. Ko & Am wedding guests s032:p0097–0104; Ko's 家庭訪問 proposal s039:p0044. 新菜 「へえ、君なんだー」 s026:p0429. Sa makes Hb's bento s024:p0011.
- Discrepancies: Rico 1-E (s012:p0209) vs 1-F (s014:p0009 etc.) probable slip, formally UNRES; Am 28 located vs carried 26 unlocated; Rico→Yk 焼塩さん vs 焼塩先輩 (BW:p0110); SD password birthday vs 声優名; 正常性/正常化; typos; plates 00002 (Sk eye colour OPEN), 00014, 00017.
- OPEN: H1 (Rico decision; transfer), H2, H3 みのり, H4 Km motive, H5 Kj opposition (b)+(c), H6 Y jealousy, H7 N 先送り, H8, H9; Sk eye colour plate.
- Preds: U07 36 HIT/3 PARTIAL/5 MISS of 44 (~32 independent); nothing anticipated the volume's centre (new character). BW form MISS (third person, N absent).

### U08 (SSS) — read in full (879 lines). RETROSPECTIVE: published 2024-07-23 but every datable piece lies in year 1 (V01 camp → 1 Apr); no year-2 marker.
- 44 labelled works / 45 titled / 55 sub-pieces; 30 N1, 11 3P, 3 mixed; no non-N first-person narrator. Rc 0 on page. 0 scene illustrations (41 chibis). Section band ≠ chronology (s050 near V01 in band 3; s039 winter in band 2; s089 undatable).
- BW-V01..06 = SSS s025, s037, s048+s049, s063, s080, s088: one witness, not two. 81/874 paragraphs changed: house style (O 47, Pu 13), 5 F continuity (シャツ→ブラウス etc.), Km ellipses 14→7 in s025 only (no re-voicing claim); no event/relationship change (S-029). Authorial vs editorial OPEN (S-030).
- Afterword: main volumes cut 「特別な事件」; SS spotlight 「特別ではない普通の日々」 s093:p0006 (paratext). 3P = disclosure device (bath talk s015/s017/s032; girls' verdict s049; Kj surveillance s013/s054/s072/s073; council s044/s057/s084; Yk home s083; Tk coda s088 corrects N's guess 「小鞠と月之木先輩が組んでサプライズ」 p0154). 3P not neutral: 「負けヒロインたちは湯気に心を濡らしつつ」 s015:p0045.
- Closures deflate: money/food/vanity motive (s023, s034, s039, s054, s060, s089); s082 「なればいいな」 framed by 「楽なので」 s082:p0048 / 「いや、思ってる」 p0044. Invented LN titles mirror series (s025:p0006; s039:p0006; s077:p0006). N genre-labels people (「メインヒロイン系女子」 s091:p0055–0058; 「親友という設定だが、俺はまだ信じていない」 p0059) vs unwitnessed s043 Y↔Hm reciprocal care. Place as commission (bookshop branches; 「今回のお店」 footer).
- N: self-image friendless (「友達いなかったんで」 s086:p0015) vs provision (daifuku, bread, cooking); counter-gentle: 「実は東京にも矢場とんあるんだけどな」 s021:p0031; resale scheme 「さ、最低、だな」 s034:p0017; crude 「実は子持ちなのか…ワクワク」 s037:p0039 → Km 死ね rebuke; N pushes Tk 「俺たちと一緒に卒業するのも」 s086:p0031 → 「参考書も売ってたかしら」 p0033. Privacy tact 「見てはいけないものを見た罪悪感」 s060:p0032. Admissions: 「一瞬八奈見に見惚れていた」 s023:p0024; 「……そりゃフラれるよな」 s054:p0165; 「意外とショックを受けている…先を越されたせいに違いない」 s088:p0099 (BW-V06; not "jealousy"; rivals a/b/c OPEN). 「友達に誕生日を祝ってもらうなんて初めてだ」 s070:p0039 (wrong date). お兄ちゃん self only to Kj; 「──シスコンではない」 s050:p0040.
- Y: food central ~15/22; 「私一人っ子だから」 s031:p0022; mother drives; father's jam/pachinko sweets; 草介 present-tense 「振られたってさ。好きな人に可愛くないとこ見せたくないし」 s015:p0038; 「私とは１２年間、なにもなかったのに?!」 s027:p0036; ranking scheme s045:p0028; あたし ×2 (s027:p0074; s066:p0024) casual (lineage V02:s019:p0228); sarcastic です/ます under face threat (「汗でにじんで読めないだけです！」 s066:p0021); 「清い私は男子といちゃついたりしません」 s089:p0016; offers to take misdated card 「私もらっとこっか」 s070:p0055.
- Yk: body-unselfconscious (not teasing; s030:p0041 literal uptake of gossip p0038); track girls 『彼氏？』 → 「ただのぬっくんだよ」 s030:p0026–0027; mother 夕子 (3P s083), ナギ entering 中学 s083:p0009; Feb 「デート」 with 「ただの友達」 partner unnamed s083:p0026; runs everywhere.
- Km: 死ね 5 tokens/4 works (s037 rebuke); frugality 「安いか、否か──そ、それだけだ」 s034:p0020; typed message unstuttered (s073:p0011); dispatches N 「ちゃんと焼塩のウチまで、お使いするんだぞ」 s082:p0003 (errand → V06 White Day visit INF); 部長 lineage V03:s035:p0806 → s088:p0140 → V07:s024:p0056.
- Kj: covert presence (s013 grading; perfume tracking s054:p0059; knows N's searches s085:p0050; holds Km's phone s073); binding talk 「お兄様もこんなふうに縛れればいいのにね」→「冗談だよ」→「冗談なのに」 s072:p0022–0032; 「暫定彼女」 s091:p0062; curation/gatekeeping favoured (『これからもお兄様のこと、お願いしますね』 s073; 「お兄様なしではいられない身体」 s085:p0039); celebrates N's first female friend 「ようやくお友達が」 s013:p0004. Phantom Kj in rally (s069–070) (A) favoured UNRES.
- Sk 「君の手……あったかい……」 s077:p0045 literal referent shake, narrator hedges 「ような気がした」. Ti asks not to be called by given name s079:p0018 → N says 馬剃さん aloud, narration keeps 天愛星さん. Hb misreads Sk–Ti 「そういう仲」 (misread pairings motif). H has elder sister s091:p0072.
- Tensions: K11 s054 「初夏」 with 兼部 Yk (p0002–0011); D10 「部室があるのは旧校舎の奥」 s036:p0007 vs 西校舎1階 — OPEN.
- Money as most pervasive ordinary-life variable (S-023, INF). Relationship directions unchanged; no declaration, no pairing.
- Exposure: EXP-01 (S ls showed BW-V07..V09 names), EXP-P01 (P ls listed BW-V07..V09 dirs). Preds: 24 HIT/2 PARTIAL/3 MISS over 29; MISS on N1 dominance, retailer adjacency (genre expectation too strong).

### U09 (V08 + BW-V08) — read in full (503 lines)
- 生徒会選挙 volume; calendar Tue 25 May → Thu 24 Jun (INF). Ti asks N to be 推薦人 「あなたが欲しいんですっ！」 s011:p0068; club vote deadlock on Rico's 白票 s012:p0146; Yk habitual showers at N's 「よくうちでシャワー浴びてく」 s012:p0289; Yk 「ふーん」 s014:p0004. N refuses 推薦人 s016:p0035; half-agrees from 「同情と自己弁護にも似た、よくない感情」 s020:p0068. Y is Sa's 推薦人 (power, system kitchen s020:p0159–0161). Km errand with 進/陽奈 (not new; V03:s021): 「信用してないけど、信じてる」 s024:p0037 on ground 「一緒にいてくれるって言った、から」 p0039 (referent INF V03:s035:p0786 『俺、ずっと一緒にいるから』, club reading favoured; personal not excluded); 進 「とーへんぼく！」 s024:p0081. Newspaper 女の敵 (distributed: Y s025:p0041, Ti s028:p0312, Sk whisper s030:p0124, Yk s039:p0136, Y 「女の敵だね」 s039:p0291). Café: 「私だけを推してくれませんか」 s028:p0286; costume condition; 「ＮＯと言える男」 p0489 = VP post, honoured s036:p0482 (prompted by recalling Km p0487–0488). Vote: N 「俺も当事者でなければ桜井君に投票していただろう」 s032:p0094; 私→俺 「俺は、俺だけは彼女を推す」 (narr p0098, spoken p0099); Sk podium; Ti discloses grades 「赤点を回避するのでやっと」 s032:p0222. 体育祭: 借り物 お題 「好きな人」 s036:p0510; 「温水さん、好きです」 s036:p0515; 「もちろん恋愛的な意味です」 s038:p0004. N intent yes narrated s038:p0012 then 「馬剃さんのこと友達だと思ってたから」 p0015; Ti 「まずは友達から始めませんか？」 p0038 (co-produced deferral; 友達 N's word first); 「早いうちに、私を好きになったほうがいいですよ？」 p0059. N 「初めてだから」 s038:p0021. Epilogue: Rico joins council; Ti permits given name 「温水さんなら構いませんよ」 s039:p0207 after N's non-use; Y 「私のことはいつも名字に『さん』付けなのに」 p0217 (first thematisation of N↔Y address); Y 「不純」 p0222; Y accuses N 「妬いてる」 re 桜井 p0233 → N re-labels 疎外感 p0254–0256; 人影 「目の前をチラついた人影」 s039:p0281 (narrated next day, Y at window face hidden p0277; s038 mentions no figure; 「まだなにも分からない」 p0282) — readings Y/Sk/Km/Yk/none UNRANKED. N 「わりと俺、ろくでもないことしてないか……？」 s039:p0106 (moral reassessment; Ti's 「思わせぶり」 s024:p0168, Km nods). Km 「お前は──恋をしたことあるか？」→「しっ、死ね！　いま、ここで！」 s039:p0019–0022. Yk 「全国獲ったらハグしてもらおっかな」 s039:p0129; wins 東海 1500m s028:p0069; class 2-E.
- 3P sections s019 (Sa 「彼女のいない生徒会には興味はない」 p0020; 小春 call adjacent HYP), s025 (Hm-focal: Y 「むしろ私が振った側だよね」 p0038 standing account = V06:s018:p0089, ground V01:s037; Y's phone shakes; 「気にしてなんかないよ……？」 p0067 article-linked), s035 (Hb 「とうの昔にすんだ話だ」 p0029; Sk 「少しずつ」; Sk asks cheek kiss p0072), s041 (post-afterword analepsis, Sa-focal: Ay 「温水に他に好きな相手がいる」 p0018 premise-derived; Sa chooses tact p0052). None Kj-focal. BW-V08 prolepsis 「この１か月後…告白されることになる」 BW s001:p0149 (only explicit retrospective-narration statement).
- N: selective acuity (Ti dislikes coffee s028:p0218 [rev. 1: was p0220, inherited unit error]; Ti adopts coffee 「温水さんが好きなら」 p0295 unparsed); not uniformly obtuse (s022:p0144). Self-opacity childhood memory s022:p0313–0314; 「なぜかモンヤリ」 s030:p0156. Self-serving 「弟妹連れということは、俺も強くは𠮟られまい」 s022:p0180. Genre script 「ラブコメだとこれは勘違いイベント」 s038:p0003 → 「これは告白だ」 p0005. 負けヒロイン term absent from V08 narrative; 敗目 headings persist.
- Address: 馬剃さん = N's unmarked spoken form; given name marked/teasing; ban 「人前で」 s034:p0004 situational; permission p0207 (rule→play→privilege). Ti あなた in high-stakes appeals; 道重さん vs おばちゃん face-work. N self お兄ちゃん to 陽奈; 「知花お姉ちゃん」 s022:p0308. 進 温水にーちゃん / ぬくみず. Km no 部長. Y 私 throughout. Y お食べ s030:p0139 (maternal register); unpriced feeding has precedents V03:s025:p0070, V05:s002:p0403. Y prepays 500円 s036:p0094–0097. Choral 「そういうとこ」 ≥5 speakers.
- Rico: every vocative 部長さん; 「……部長さんにだけ、ですよ？」 s036:p0125 duplicated to 田中 p0240; class 1-E (s036:p0113, p0120, p0205) — so V08 also says 1-E (vs V07 1-F).
- Embedded 『君におはよう』 s039:p0050–0088 Y's continuing serial (V02 title; V03 Ａ子/××君); ××君 only 「私だけ」 can put up with (p0080), HYP displaced self-presentation.
- OPEN: 人影; why N could not say yes (a–d); Y's motive for backing 桜井; Km promise referent; Ti PERF vs CHG; Sk 女の敵; Sa reversal; BW 『れ』 ナ変/ラ変.
- Preds: U08-27 MISS (consequential: declaration occurred); U08-30 MISS (cross-unit integration failure). 負けヒロイン set-piece MISS (term absent).

### U10 (V08.5 + BW-V08_5) — read in full (889 lines). Mostly interregnum after 23 Jun confession; RETROSPECTIVE: W5 (week of 6 Jun, inside V08 campaign), W11 (yr1 May, before V01: 「私まだ高１なんですが」 s028:p0022), W3 (大みそか, year UNRES), W15 possibly 13/20 Jun.
- 19 TOC + 1 巻末SS = 20 works; 7 N1 / 13 3P; "書き下ろし" = SR + paratext (s045:p0001). Braided architecture: ramen promise V07 → W2 complaint → W16 fulfilled (s039:p0004–0005); ナギ W5→W7; エシレ; 小春 W13→W18; Nagoya toothbrush W14→W20; marmalade.
- Dramatic irony by design: Km's Tokyo intention told to Tm only 「まだハッキリとしてない。ここだけの、話」 s033:p0177 (「私立は無理」 p0175; Km-focal: Tm someone 「かつて好きだった」 p0181); W19 girls' party while N sleeps; Hb's withdrawal; 恋川's coercion; Y's pocketed もなか.
- FOCAL WITHHOLDING (R-011): Yk interior only about Ay (「あたしのことを──好きだった」 s012:p0049) and Sk's perfume; Km interior only about Tm; NO Yk or Km interior about N anywhere [rev. 1: in V08.5/BW only; see CA-SYN-012 for V06 and Y]. Rico, Sk, Sa no FI. Ambiguity of Yk→N engineered by focal design.
- N: deferral attributed to Ti 「相手から先送りにしてきたんだし」 s010:p0005; 「先送りを望んだのは天愛星さんだ」 s032:p0083 (NP self-exculpation vs U09 co-production; uncorrected). 友達 formula public ×2: Ay 「一応友達っていうか。それだけだよ」 s032:p0028; Y 「──馬剃さんは友達だよ」 s044:p0412; each followed by private note an answer is due (s032:p0082; s044:p0414 「いつまでも…いられない」). Parents 「できるだけ遠くに行け」 s033:p0101; N inclined 「進学して家を出ようかなって」 s035:p0031. Never says 天愛星さん aloud in V08.5; Ti 「最近下の名前で呼んでくれませんね」 s010:p0032 (reversal of V08 「人前で」 rule). Attentions to Y: 「八奈見用の常備菓子」 s010:p0322; やきぶた s039:p0072; もなか 「家の土産に買ったから」 s048:p0105 (Y infers for her p0119); 「八奈見係」 s039:p0101; heartbeat s039:p0099 in comic frame, deflation p0107; 「悪くない…打ち消した」 s033:p0245; 「ホッとしている自分」 s044:p0436 (restored register). N→Yk 「たしかになにかの感情がある」/「身の程知らずではない」 s035:p0113–0114. Declines council 「俺には文芸部があるし」 s044:p0418. BW: proposes tracing voter 「アクセス元とか調べれば」 → Km kick 「死ねっ」. N refuses empty house 「誰もいない家に上がるのはよくない」 s020:p0070.
- Y: W11 yr1 baseline (wakes H, eats at 袴田 table; 「一歩踏み出す」 s030:p0154–0155); motive per Sa 「温水君を分からせてやりたい」 s032:p0022; asks N what Ti is (s044:p0393), 「うちらは邪魔しちゃいけない」 p0400; reciprocal custodianship 「私が面倒見てあげないと」 s015:p0041 ↔ N's 「八奈見係」; diet recast 「それはダイエット中だったんです」 s015:p0035 (FI); 「私、なにやってんだろ」 s048:p0031; pockets もなか p0123–0125; denials 「そういうんじゃないけどさ」 s013:p0017, s046:p0043; 0 あたし; 「八奈見ちゃん、ここにいますが」 s044:p0095 (3rd-person self-ref new); 「私のこと好きなの……？」 tease s039:p0087. Food family styles s033:p0347–0358; marmalade gift s044:p0448.
- Yk: 駅伝-school approaches; 「もうちょっとだけ──子供でいたいな」 s035:p0049; 「────浮気だよ」 into phone to Y while looking at N s035:p0133; hidden 恋人の聖地 card (p0072–0084); 「ぬっくんには、小鞠ちゃんと八奈ちゃんがいる」 s035:p0118; 「ぬっくん、誘おっかな」 s046:p0054 → 「行かないけどね」 s048:p0007; 「あとになって慌てても知らないよ」 p0009 — lean catalyst (pressure on Y), OPEN. Toothbrush pretext 「歯ブラシ忘れちゃってさ」 s033:p0409 strong INF. 「ぬっくんのベッド、たまに使ってるからさ」 s044:p0330 (daytime/empty-bed naps only); showers 「妹さんに借りてる」 s033:p0539. ナギ guesses 「好きな人」 s022:p0074. All 18 あたし tokens Yk's.
- Km: 「イヤじゃ、ない」 to Hm s024:p0046; mediates for Yk via Ay; refuses Ti's club-room visit 「それはやめとく」 s018:p0132; on N only 「私は別に……副部長、だし」 s033:p0164, 「女にだらしない」 to Tm p0160; Ti FI 「同じ人を見つめている」 s018:p0129; Km silence at 「温水さん、ですか？」 p0109 OPEN. Ti apology re 部長会 (V03:s035 sequel) s018:p0095–0102. Km→Ti 馬剃さん.
- Rico: 書記; 「付きあっちゃえば相手のことが好きになるタイプ」 s036:p0060; 「いい子の私でいるのは──少しだけ疲れます」 s023:p0245 (V07 continuity; points to 田中/family); 和彦さん only inside fake-boyfriend role (W8 白玉さんちの田中さん); みのり 部長さん switch read as probe s023:p0201/p0257; 「秘密は握ったままのほうが、主導権を握れます」 s023:p0263; 「お嫁さんになりたいな」 to Kj s044:p0122. Kj↔Rico rivalry on page (Kj FI 「この女を野放しに…」 s038:p0008). Rico–Kj contact exchange V08:s016:p0185 vs W15 s038:p0006–0012: slip ≈ bluff OPEN.
- Kj: 桃園中 council 副会長 (BW); knows 検索履歴 (s044:p0346: N searches 男女交際); 「睡眠周期は把握済み」 BW p0343; V08 bed incident = Kj (corroborated); 「バレンタインデーのころのままじゃない」 s027:p0078 (Gon FI); 「（約１名除く）」 s044:p0303 OPEN.
- Hb: withdraws for 小春 「小春が来て、私が家にいるのはよろしくないな」 s041:p0017; Sa 「ひば姉──ごめん」 p0022; 「かつての想いと感情は、ここに置いていく」 s043:p0015; mother 「……ごめんね、ひばり」 p0036 (HYP Sa vs family). Sa: 小春 girlfriend since elementary (s032:p0054); 「付きあうって、いいことばかりじゃない」 p0075. 恋川ツクシ new (V08's newspaper author, 「ちょっとだけ憶測を混ぜた」 s040:p0048). Gon unconfessed feeling for 橘 by choice. Tk family 酒蔵, Tm 娘婿 dilemma; Tk→Tm 慎太郎. Ko stabbed at 成人式 (comic). Hm transferred May yr1.
- New focalisers: As, ナギ, 恋川, 新菜, H, Tm fragments. Typos 天星愛; ガ報 体育大会.
- Preds: format expectations all MISS (".5" model wrong in kind); U09-28 HIT borderline; U10 forward 21–36.

### U11 (BW-ARTWORKS + REF-ARTWORKS) — read in full except table rows 421–485 (per-page classification of RA s062–s125; skimmed via counts §10.2b and headings)
- BWA issued 2026-01-26 (RA 2026-01-31). BWA s001 「二人きりなら構いませんよ？」: N1, historical present; 2,758 chars. Placement INF yr2 after 24 Jun, answer pending (interregnum favoured; post-summer not excluded). Council 「天愛星生徒会長、桜井副会長、白玉書記の３人体制」 BWA p0005; Hb/Sk 「引退したはずの」 p0010. N 「プライベートな秘密」 p0007, 「天愛星さんとは色々と難しい時期なのだ」 p0058 (refuses Sk's button offer). N's round: 「八奈見に糖分を与え」, 「小鞠のＢＬ妄想の聞き相手」, 「なぜか俺が甘夏先生に怒られる」 p0002. Spoken 「もちろん偶然だ。うん、偶然」 p0074 vs narrated 「……ではないな。うん、見てました」 p0087 (deliberate comic lie; analogy to U09-010 slip). Ti 「その、温水さんなら──」 p0028 truncated (formula head HYP vs panic). Ti 「……温水さん、人前で胸元を見られると、ちょっと」 p0099; N 「あ、ごめん。嫌だったよね」 p0100 (presumes her feeling; mild counter to U01-022 consent principle); 「そういうのは──二人の時だけでお願いします」 p0102 (scopes setting not act; corrects N's attribution; readings privilege ≥ teasing > boundary; N's reaction absent → no N→Ti evidence). Rule→privilege pattern recurs (V08:s034:p0004 「人前で、私を下の名前で呼ばないでくださいっ！」 addressed to Sk; V08:s039:p0207). Title = paratext. Undeflated close (adds to U06-007 qualification). N never names Ti in direct address in BWA; public reference 「馬剃さんを真ん中に」 p0059. Hb 天愛星君 continued; Sk 天愛星ちゃん. Camera has autofocus (p0088) vs N's manual belief. Monthly 活動報告 routine p0095.
- REF-ARTWORKS = PARATEXT, no qualifying prose; 126 pages, 76 published novel illustrations (60.3%); no captioned V08.5 art; BWA cover = 「ＴＶアニメ第８話　放送記念イラスト」 (RA s096); unpublished states 湯気なし/KEEP OUTなし; 差分; V8 口絵1 rucksack 「アニメからの逆輸入」 (OR); design sheet reading 「ばそり てぃあら」 (RA s113) vs reading copy 天愛星〘ていあら〙 (V08:s039:p0004) — small-kana untested here (later settled per NEUTRAL_STATE). Special Talk body quarantined (reviewer read s124 in part; not used). Exposure: anime 12+ eps and second season disclosed by paratext; unused.
- Preds: every content prediction about BWA missed (scale, voice, cast); lesson: check nearest BW precedent.

### U12 (V09 + BW-V09) — read in full (629 lines). Corpus end.
- 小春 (アヤメ 2年) asks N to help create 既成事実 with Sa (s012:p0152); Hb privately asks N to grant it, she leaves after graduation 「その先も戻ってこない」 s016:p0342. Takayama ruse strands N+Y at inn (s020–s022); 小春 runs away to N's (s028); お好み焼き ultimatum; love-hotel street: Y 「温水君は私のなんですけどっ?!」 s028:p0672 → 「いや待って。違うの。そういう意味じゃなくて。ねえ、分かるよね？」 p0676; 「よくないよ?!　よくないけど、そういうんじゃないからね？」 p0692; 「うちらそういうんじゃないからね？」 p0726 — DISCLAIMED NOT WITHDRAWN; N supplies club reading (p0680–0682). 7W2 caption 「八奈見杏菜の錯乱」 (paratext). Breakup 「別れよう！」 s034:p0381; 「……ゴメンね、弘人」 p0385. Trio past (3P): hut (s023, alternating Hb/Sa), 小春 小6 report cut 「ヒロくんとひばりのことだけど──」 s029:p0022; rainy night cut at 「ゆっくりと手を重ねた」 s034:p0207–0208 (UNRES unranked); fathers' interested ORs 傷物 s036:p0075 / 「手を出す」 p0093; 小春 false alibi 「あの日、私も一緒にいて」 s036:p0115. Hb SR 「弘人のことが好きって言えなかった」 s036:p0251; Sa NP 「──ずっと好きだった、ひばり。」 s038:p0031; 「それを選ばなかったことを」 s038:p0010; 「いつかは笑って戻ってこれる日が来るかもしれない」 p0021; 「その時まで、預かってくれないか──私の気持ちを」 p0023; 「明日の朝まで──私をひば姉と呼ばないで」 p0027. Present night withheld at ◇ (s038:p0032). s041 追憶 (after afterword, outside contents; Sa-focal): 「フリをするという同意すらなく」 p0014; 小春 「偽物でも、私にはそれでいいの」 p0026; Sa FI 「始まりがウソだって、本当になればそれでいい」 p0047; 「……これでいいんだよね、ひば姉」 p0048; 「その独り言は、揺れるレンゲの囁きにまぎれてだれにも届かなかった。」 p0049 = LAST STORY LINE.
- Epilogue: 「一組の男女が別れ、一人の女性が心を痛めた」 s039:p0078; Km 「──前回の合宿で、小鞠の恋は終わった」/「一番変わったのはひょっとしてこいつなのかもしれない」 s039:p0102–0103 (NP; object unnamed); Km unstuttered 「もう一本、いくぞ」 p0108; 「海か山」 夏合宿 p0117; p0121–0122 trio futures/「いつまでもその場に留まってはいられない」; p0123 「天愛星さんの姿が、脳裏に浮かぶ」; N spoken 「このままじゃいけないよな……」 p0124 (「無意識に呟いた」 p0125; beside Km at 線香花火); 「線香花火の玉がポトリと落ちた」 p0125; 「夏はまだ始まったばかりだ。」 p0126.
- N: lies explicitly to Kj 「桜井君だよ」 s024:p0034 + 口裏合わせ p0043; selective obtuseness concentrated on Y (s028:p0680–0689, p0713–0721) vs acuity on 小春 (p0639–0641); 「八奈見と進路の話はしたことがない」, 「あいつを構成するのは食べ物と、叶わなかった長い恋」 s028:p0010–0011; Ti pending registered s014:p0208, s016:p0017–0030 (「人間的な好意と親しみ」 p0019), s034:p0243; pushes Sa 「ちゃんとしてこいよ」 s036:p0055; BW 「天愛星さん、結構肉付きよかったよな……」 BW9:p0282. N→Y affect 「胸が詰まって」 s028:p0475 (なぜが typo), 「一瞬目を奪われた」 s020:p0527; 角砂糖 「八奈見用」 s036:p0014–0015; Y marmalade in N's breakfast s028:p0075; Yk shampoo 「ノイズ」 s038:p0066; 「男女の間の肩書きに、どれだけの意味があるのだろう」 s038:p0070–0071. Joint denial 「「違いますが」」 s012:p0089–0090; chorus 「「そういうとこだよ温水君！」」 s028:p0699. Y test 「私に会うなって言われたらどうする？」 s028:p0469; Y's dream / 「ちっちゃい電気」 s022:p0046–0066; Y kicks (only one after Ti praise); Y intercepts Ti's spoon 「バクリ」 s034:p0080; BW Y 「温水君も男の子だねー」 BW9:p0263.
- Ti: 「……少し妬いちゃいました」 s016:p0056; 「温水さんと会いたかったんです」 p0066; yukata invite misheard s030:p0083–0090; spoon gesture s034:p0076–0077; Ti–Y rivalry without N (BW9:p0034 「……八奈見さんの、次」; leave together s034:p0011–0013). No spoken 天愛星さん in V09/BW. Name てぃあら settled (7W6; 7W3 TIARA BASORI; BW9:p0107–0109 『２年Ｆ組ばそりてぃあら』; ruby normalises small kana).
- Sk 「私……誘われて……ない……」 s034:p0042; N unspoken 「──もう少しだけ。」 p0059; lipstick s038:p0049–0052 source INF. Yk 「──一緒の匂いだね」 s039:p0029 (shampoo); インターハイ upcoming p0088; no Yk-focal passage; As FI 「焼塩の気持ちが定まるまでは心地よいぬるま湯に」 s024:p0157–0159. Rico 「私と同じ匂いになっちゃえ」 s039:p0046; 和彦さん role s016:p0089–0091. Kj 「お兄様に恋をするんです！」 s028:p0071–0075 = prediction about 小春 (trap).
- Genre shift: family drama (land, lineage, 婿 plan s036:p0084); afterword 「いままでと少し違うテイスト」 s040:p0008 (paratext); vol 10 announced (paratext; corpus end ≠ story end).
- Rico class: both Rico SRs say 1-E (V07:s012:p0209; V08:s036:p0120); 1-F in headings/others/narration (V07 ×6, V09 s016:p0076, p0079, p0096) [rev. 1: V08 narration says 1-E, s036:p0205; see U09 note above and CA-SYN-075]. UNRES; do not harmonise.
- Forecloses: Sa–小春 couple (as of corpus end); Hb staying; Sa–Hb public couple before she leaves; N answering Ti before the epilogue / Ti withdrawing; Y–N secretly dating; name spelling. Open list: Ti answer; Y/N meaning; Yk→N; Km Tokyo; two nights; Hb/Sa after 預かって; lipstick; 「ここにはいないだれかの声」 s028:p0775; 小春 s029 report; strap; 人影; Rico class; Kj–Rico contacts; Yk card; 合宿/インターハイ; タカコ; Sa 「知り合い」; BW-V09 placement.
- Preds whole corpus 267/37/57/6/4/2; format and resolution predictions missed throughout.
