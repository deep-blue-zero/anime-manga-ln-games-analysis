# U11 ARTWORKS — Crew A unit-principal record (SUBSTANTIVE_ANALYSIS)

Components: BW-ARTWORKS (BOOKWALKER bonus prose story attached to the illustrator art book) and REF-ARTWORKS (いみぎむる ART WORKS, 126-page image-only EPUB). Publication date of both: 2026-01-31 (same as V08.5). Crew-A identifiers carry no canonical authority.

## 0 Participant, exposure, coverage

- **Participant / model identity:** Claude Opus 5.5 (model ID `claude-opus-5-5`), acting as Crew A unit principal for U11, working alone (no sub-agents).
- **Information barrier:** I read `CA/PARTICIPANT_BRIEF.md` first. I did not open any repository, `<LOCAL_ANALYSIS_ROOT>\...`, Crew B, the web, or any V09 / BW-V09 material, and did not open `U11_ARTWORKS/SPECIALIST_RECORD.md` or `REVIEW.md`. I listed only my own unit directories (`02_reading/BW-ARTWORKS/`, `01_extraction/BW-ARTWORKS/`, `01_extraction/REF-ARTWORKS/`) and my own output directory `04_units/U11_ARTWORKS/` (to confirm it exists; it was empty at the time).
- **Exposure statement (pre-reading, honest):** I have general training-data familiarity with Makeine as a franchise: the main cast names and roles in early volumes, the existence of an anime adaptation (2024) and its general visual style, and that the illustrator is いみぎむる. I have no reliable knowledge of the specific contents of this art book, its bonus story, or the content of V09 onward; any vague sense of later-volume developments is not used. Exposure arising during the reading (creator comments read) is recorded at the end of this section once coverage is complete.

(Coverage statement is appended at the end of the record-writing process; see 0.1 below.)

## Entering expectations (written after reading the entering state, before opening any U11 file)

Basis: `05_cumulative/NEUTRAL_STATE.md`, `ANALYTIC_STATE.md`, U10 `UNIT_RECORD.md` (§1, §11–§14 read; other sections by targeted search for BW / ARTWORKS mentions). DS = derived from the record; LI = latent-knowledge-contaminated or convention-derived (flagged).

| ID | Expectation | Falsifier | Class | Conf. |
|---|---|---|---|---|
| CA-PRED-U11-01 | BW-ARTWORKS is a single short story of similar scale to BW85 (≈8–15k chars, one story section between cover and colophon) | Multiple stories, or <4k / >20k chars | DS (BW85 = 11,754 chars, 3 spine items) | Medium |
| CA-PRED-U11-02 | BW-ARTWORKS is wholly third-person (not N-narrated) | N first-person narration | DS (BW85 3P; 13/20 V08.5 works 3P) | Low-medium |
| CA-PRED-U11-03 | BW-ARTWORKS is set in yr2 after V08's confession (24 Jun) and before 夏休み, or is internally undatable | A cue placing it in yr1, during V08's campaign, or in/after summer | DS | Medium |
| CA-PRED-U11-04 | BW-ARTWORKS gives no answer to Ti and does not advance N–Ti beyond the V08.5 state | An answer or explicit change | DS | High |
| CA-PRED-U11-05 | At least three 文芸部 members (of N, Y, Yk, Km, Rico) appear on page in BW-ARTWORKS | Fewer than three | DS (multi-heroine art-book occasion) | Medium-low |
| CA-PRED-U11-06 | Y eats or talks about food in BW-ARTWORKS (cond.: Y on page) | Y on page without food | DS/LI (trait) | Medium |
| CA-PRED-U11-07 | The art book contains no story-world narrative prose; all text is captions, credits, creator commentary or a creator talk (= U10-21) | Any narrative prose page | DS | Medium-high |
| CA-PRED-U11-08 | The art book contains a 雨森×いみぎむる talk (= U10-22) | None | LI (ad-derived: V08.5 i-zzzb_01 「初対談も収録」) | High |
| CA-PRED-U11-09 | The majority (>50%) of art-book pages reproduce published novel illustrations (covers, colour plates, monochrome) from V01–V08.5 | <50% | DS/LI (genre convention) | Medium-high |
| CA-PRED-U11-10 | The art book includes at least one newly drawn illustration (描き下ろし), e.g. its cover | None identifiable | LI (genre convention) | Medium |
| CA-PRED-U11-11 | The art book includes anime-related material (key visuals or illustrations made for the anime) | None | LI `[LATENT-RISK]` (franchise awareness of an anime) | Low-medium |
| CA-PRED-U11-12 | The art book includes design or rough sheets (character design / 設定画 / cover roughs) | None | LI (genre convention) | Medium |

## 1 BW-ARTWORKS record

Locators `BW-ARTWORKS:s001:pNNNN`, short form "BWA pNNNN". Read in full (s000–s002, 108 lines), both images viewed.

### 1.1 Component inventory

| Section | Content | Status |
|---|---|---|
| s000 | Cover image (`item__image__cover.jpg`): banner 『「負けヒロインが多すぎる！」いみぎむるARTWORKS』 BOOK☆WALKER限定特典 / 雨森たきび 書き下ろしショートストーリー; credit 著:雨森たきび イラスト:いみぎむる 小学館「ガガガ文庫」刊. Art: three girls in Tsuwabuki uniform against pink: left, long red hair, eyes closed, profile; centre, dark hair in a low bun, puffed cheek, mole below the eye; right (cropped large), long blonde hair, collar open | paratext (cover art) |
| s001 | Story 「二人きりなら構いませんよ？」 (p0000 = title), p0001–p0102 | QUALIFYING COMPANION PROSE |
| s002 | Colophon image (`item__image__i001.jpg`): 【購入特典】; 2026年1月26日 発行; 著者 雨森たきび; イラスト いみぎむる; 制作 株式会社ドワンゴ; 協力 小学館 ガガガ文庫編集部 | paratext |

- `meta.json`: identifier `makehiroinart`; normalised text SHA-256 `23878ada…6806d4`; 2,805 chars total; story 2,758 chars in 103 paragraphs (spine.tsv). No illustration inside the story.
- **Cover attribution (revised after §2; OBS via labelled art-book pages, not recall).** First pass (before viewing the art book) I wrote "right = Sk by the open collar; the other two Ti and Hb by elimination". The art book settles it: the labelled design sheet REF-ARTWORKS:s113 shows 放虎原ひばり with long red-brown hair, hairband and choker, and 馬剃天愛星 with dark hair in a bun; the V8 cover (s016) is captioned as the 「馬剃さんカバー」 and shows the dark-haired girl with the bun and the mole. So the BW cover shows, left to right, **Hb, Ti, Sk** — the story's trio.
- **Cover source (OBS; SOURCE-BOUNDARY):** the BW cover art is a cropped reuse of the illustration captioned 「ＴＶアニメ第８話　放送記念イラスト」 (REF-ARTWORKS:s096, lower image; full page opened). So the bonus story's cover is **anime-promotional art**, outside the novel-illustration corpus. It is treated as paratext and is not used as evidence for the story.
- **Date discrepancy (OBS):** e-book colophon 2026-01-26, against the stated publication date 2026-01-31 (same pattern as V08.5: e-book 1-26 vs 底本 1-31).

### 1.2 Narration and focalisation

- **First-person N** throughout (俺, p0002, p0026, p0038 …). Single scene, past-tense narration with present-tense comic asides. No third-person block, no other focaliser.
- Opening summary (p0001–p0004) is iterative narration of N's routine as 部長, then a pivot to the singulative scene (p0008). (OBS)

### 1.3 Time placement

| Cue | Locator | Reading |
|---|---|---|
| 「生徒会は代替わりをして、天愛星生徒会長、桜井副会長、白玉書記の３人体制」 | p0005 | After V08 epilogue (Rico joins the council, Thu 24 Jun) — OBS cue, placement INF |
| Hb and Sk 「引退したはずの」 | p0010 | After the handover |
| 「天愛星さんとのプライベートな秘密」; 「天愛星さんとは色々と難しい時期」 | p0007, p0058 | Confession made, answer still pending (consistent with V08.5 end state) |
| 「雨のため廊下を走る焼塩」 | p0002 | Rainy period; iterative, so weak (INF: 梅雨, late Jun–Jul) |
| Sk 「久しぶり……」 | p0021 | Some interval since Sk last saw Ti |
| 「今月の活動報告」 | p0095 | Monthly club report; month unnamed |

**Placement (INF):** yr2, after 24 Jun, while the answer to Ti is pending; school in session (3年 seniors on site after school). Most likely the V08.5 interregnum (late Jun–Jul, before 夏休み). A post-summer setting is not excluded by any hard cue (rain is weak; 3年 students remain at school all year). UNRES between interregnum (favoured) and later.

### 1.4 Causal summary

N brings the club's monthly activity report to the 生徒会室 (p0095) and finds Ti with the retired Hb and Sk, who want a three-person 記念写真 with Ti's 一眼レフ (p0013–0015). Ti refuses a timer on aesthetic grounds (p0018–0020) and, flustered, asks N to shoot (p0025–0028). His first, formal shot is judged 「証明写真みたい」 (p0053); asked to use his own 「センス」 (p0052), he angles the shot and focuses deliberately on Sk's open collar and Hb's face (p0062–0078), claiming 「偶然」 aloud. Ti notices, asks for one more shot (p0080), catches N looking at her own chest (p0083–0085); N uses autofocus (p0088–0089); Ti says she looks angry in it (p0091). Ti then draws N to the desk on the pretext of checking the report (p0096–0098), says privately that being looked at in front of others is 「ちょっと」 (p0099), N apologises (p0100), and she whispers 「そういうのは──二人の時だけでお願いします」 (p0102). End.

### 1.5 Character observations

**N (温水和彦).**
- CA-CL-U11-001 (NP). N presents his after-school routine as 部長 as service to the others: 「八奈見に糖分を与え」, 「小鞠のＢＬ妄想の聞き相手」, being scolded by 甘夏 because 焼塩 runs in the corridor (p0002). Iterative, comic; consistent with the 常備菓子 fact (V08_5:s010:p0322). Frame weight M.
- CA-CL-U11-002 (NP). N frames the council room with 「美人の先輩たち」 as his former 「癒し」 (p0003), now 「過去形」 (p0004) because the new council includes Ti, with whom he shares 「プライベートな秘密」 that makes him 「気を遣う」 (p0007). The 秘密 is unnamed (INF: the V08 confession, ★s036–s038). N concedes no ill-feeling: 「含むところはない…仲は良好」 (p0006).
- CA-CL-U11-003 (NP + OBS). Speech/intent divergence: aloud 「もちろん偶然だ。うん、偶然」 (p0074), 「それも偶然だな」 (p0077); in narration 「ピントにも好きなものに合う権利がある」 (p0078) and 「……ではないな。うん、見てました」 (p0087). Extends CA-CL-U09-010 into gag register (frame weight L).
- CA-CL-U11-004 (NP). N refuses Sk's offer to unbutton Ti's button with 「天愛星さんとは色々と難しい時期なのだ」 (p0058): the narration itself registers the pending answer as a constraint on conduct. Comparable to the private "answer due" notes (V08_5:s032:p0082; s044:p0414), here in comic form.
- CA-CL-U11-005 (OBS). When Ti says, privately, that public gazing bothers her, N apologises plainly: 「あ、ごめん。嫌だったよね」 (p0100), without excuse — contrast with his public 「偶然」 denials. Supports the consent/autonomy line (CA-CL-U01-022) in a minor key: a direct, private complaint gets direct acknowledgement.
- CA-CL-U11-006 (SR). Camera inexperience: 「俺、スマホのカメラしか使ったこと無いんだけど」 (p0038). Ordinary-life detail.
- Autofocus (p0088–0089): 「どこにピントを合わせるか、カメラに決めてもらえばいいのだ」 — N's solution is to hand the choice to the device (OBS; thematic reading in §1.8).

**Ti (馬剃天愛星).**
- CA-CL-U11-007 (OBS). Brought a 一眼レフ with 「棍棒みたいなレンズ」 (p0014) and had preset image quality (p0036); requires manual focus. INF: some photographic interest or competence; not stated as a hobby.
- CA-CL-U11-008 (SR). Admiration for Hb: 「放虎原先輩のあふれるオーラは、タイマーなどでは切り取れません」 (p0020). 精神論 「問題は気持ちです。被写体に対する気持ちが、写真に現れるんです」 (p0039), which N labels 「実に天愛星さんらしい」 (p0040, NP).
- CA-CL-U11-009 (OBS + NP). Fluster cues around N: protest at Sk's touching because 「温水さんも見てるんですけど?!」 (p0022); stuttered request 「しゃ、写真をっ、ぬっ、温水さんに──っ！」 (p0025); 「顔を上気させながら」 (p0027, NP); truncated 「その、温水さんなら──」 (p0028). The completion of 「温水さんなら」 is withheld (UNRES).
- CA-CL-U11-010 (OBS). Ti audits the focus points of N's shots (p0071, p0076), 「眉根を寄せて」 (p0069), 「ジト目」 (p0079, NP), and requests 「……もう一枚撮ってください」 (p0080). Motive UNRES: HYP (a) she wants a shot not focused on the others' bodies; (b) she wants a shot in which she is the focus (jealousy-type); (c) simple dissatisfaction with the result. Only (a)/(c) are supported directly by her words.
- CA-CL-U11-011 (OBS + INF). Ti stages privacy: glances at the two seniors (p0096), invites N to the desk with business register 「あら、すいません。確認しますので、こちらにどうぞ」 (p0097), then speaks 「小声で」 (p0098) and 「俺にだけ聞こえるように、囁いた」 (p0101). INF: the report check is a pretext for a private exchange (supported by sequence; the report is never discussed).
- CA-CL-U11-012 (SR; motive HYP). Closing line 「そういうのは──二人の時だけでお願いします」 (p0102). See §1.9.

**Hb (放虎原ひばり).**
- CA-CL-U11-013 (OBS). Retired former president present in the council room; proposes the 記念写真 for 「我々３人」 (p0013). Theatrical gestures: 「バサリと髪をかき上げる」 (p0012), 「髪をファサッと揺らす」 (p0051). Authoritative register: 「〜な」, 「うむ、それがいい」 (p0032), 「なかなかいいではないか」 (p0066). Disciplines Sk with a chop and 「志喜屋、そのくらいにしておけ」 (p0029–0030). Her 「フォロー」 of N misfires (p0049–0050, comic).
- Asks N to shoot with his own sense because 「その方が我々にも記念になる」 (p0052) (SR): N is included in the memory-making, cordially.

**Sk (志喜屋夢子).**
- CA-CL-U11-014 (OBS). Ellipsis-heavy speech (「久しぶり……補給する……」 p0021; 「愛が……感じられない……」 p0047; 「愛……感じる……」 p0067). Physical affection toward Ti (「身体をベタベタ触らないでください」, p0020) framed as 「補給」 — continuing (p0024 「志喜屋先輩に補給しながら」, narration). Sexual-tease lines aimed at N: 「温水君のアレを……見せて……」 (p0054), 「天愛星ちゃんのボタン……外す……？」 (p0057). Frame weight L.

**Absent but named.** Y, Km, Yk, 甘夏 (p0002, iterative); 桜井, 白玉 (p0005, structural). None on page. No Kj.

### 1.6 Directed relationships (this text only)

| Pair | Evidence | Reading | Status |
|---|---|---|---|
| Ti→N | Fluster (p0022–0028); focus audit; private whisper (p0102) | Rom overture consistent with her V08 declaration vs teasing retaliation vs boundary statement | HYP; see §1.9 |
| N→Ti | 「気を遣う」 (p0007); 「色々と難しい時期」 (p0058); gaze at her chest (p0083–0084); plain apology (p0100) | Fr + Obl + awkwardness; sexualised gaze in gag frame; romantic stance undetermined | NP/OBS |
| Ti→Hb | 「あふれるオーラ」 (p0020) | Admiration; succession/mentor | SR |
| Hb→Ti | 天愛星君; joint 記念写真 | Mentor-collegial | OBS |
| Sk→Ti | 天愛星ちゃん; 「補給」 touching | Affectionate senior teasing | OBS |
| Hb, Sk→N | 温水君; ask for his 「センス」 (p0052, p0054) | Cordial; Sk teasing | OBS |
| N→Hb/Sk | 「癒し」 (p0003); 「懐かしく」 (p0034) | Fond nostalgia; gaze at Sk (gag) | NP |

### 1.7 Japanese language: address and self-reference against the fact sheet

| Speaker→addressee | Form | Locator | Against sheet |
|---|---|---|---|
| N→Ti (spoken) | 馬剃さん | p0059 (「馬剃さんを真ん中に」) | **Consistent**: spoken 馬剃さん; no spoken 天愛星さん (CA-CL-U07-S-002) |
| N→Ti (narration) | 天愛星さん; 天愛星生徒会長 | p0005, p0007, p0014 … | Consistent (narration keeps 天愛星さん) |
| N→Hb (narration) | 放虎原前会長 (p0012), 放虎原先輩 (p0029 …) | — | — |
| N→Sk (narration) | 志喜屋さん (p0023, p0029, p0062), once 志喜屋先輩 (p0024) | — | Minor variation within one text (OBS) |
| N→Sa/Rico (narration) | 桜井副会長; 白玉書記 | p0005 | Office titles |
| N→Hb+Sk (spoken) | 「二人とも」 | p0011 | No names |
| Ti→N | 温水さん | p0015, p0022, p0025, p0094, p0099 | Consistent |
| Ti→Hb / Sk | 放虎原先輩 / 志喜屋先輩 | p0020, p0071, p0076 | — |
| Ti self | 私 | p0015, p0091 | — |
| Hb→Ti | **天愛星君** | p0013 | New on sheet (Hb's ～君 pattern, cf. Hb→恋川 恋川君) |
| Hb→N | 温水君 | p0049, p0052 | — |
| Hb→Sk | 志喜屋 (bare) | p0030 | — |
| Hb self | 「我々」 (collective) | p0013, p0052 | — |
| Sk→Ti | **天愛星ちゃん** | p0057 | New on sheet |
| Sk→N | 温水君 | p0054 | — |
| N self | 俺 | passim | — |

Other features:
- Ti's register: polite です/ます to all, including the business-register 「あら、すいません」 (p0097). Stutter only under fluster (p0025).
- Sk's ellipsis style (……) carried.
- The title 「二人きりなら構いませんよ？」 (p0000) is a **variant** of the closing line 「二人の時だけでお願いします」 (p0102): the title is more permissive (構いません, "I don't mind") and adds a teasing interrogative 「よ？」; the in-text line is a request (お願いします). OBS; the difference matters for §1.9.
- N's spoken register to Ti is plain (「ええと、タイマーとか使えば？」 p0016; 「なにか変だった？」 p0070), consistent with V08.

### 1.8 Literary construction

- **Photography as figure for attention (INF/EVAL).** Ti's maxim that feeling shows in the photograph (p0039) is turned into a gag: N's 「気持ち」 is where his focus falls (p0073: 「天愛星さんから学んだ『気持ち』というやつだ」). The focus point becomes legible evidence of desire, and Ti reads it (p0071, p0076). Then N hands focus to the machine (autofocus, p0089) to avoid choosing. HYP (thematic, EVAL-adjacent): a comic emblem of N's deferral — he avoids revealing where his attention goes. Rival: pure gag logic with no thematic load. Weight: low; do not build on it.
- **Art-book tie (INF).** A story about making a picture of three girls, attached to an illustrator's art book whose bonus cover shows three girls.
- **Close.** Comic sequence ends on an earnest-flirtatious whispered line (category: wry/romantic tilt, not deflated). This departs from CA-CL-U06-007 (romantic peaks deflated): here the romantic tilt is the last beat and is not deflated (OBS). Counter-weight: the whole piece is gag-framed.
- **Frame weight:** L–M overall (gag premises: chest focus, 「補給」), with the council facts (p0005, p0010) and address forms at H.

### 1.9 Competing readings of the closing line (p0102)

- **R1 Romantic overture (Ti agency).** Ti, having declared feelings in V08, signals that intimacy is welcome in private. Support: privacy staging (p0096–0101), fluster around N throughout, the title's 「構いませんよ？」. Weakens if: later text frames it as a joke Ti regrets, or Ti retracts.
- **R2 Teasing retaliation / face-work.** Ti turns N's embarrassment back on him, regaining the upper hand after being looked at; consistent with V08.5 teasing of N for not using her name (V08_5:s010:p0032). Support: the line follows N's apology, and its effect is to fluster N (but N's reaction is not narrated — the text ends).
- **R3 Literal boundary statement.** The complaint is about 「人前で」 (p0099); the line specifies the condition. Least likely as complete reading, because it inverts a refusal into permission.
- Assessment: R1 and R2 are compatible (playful overture). The text gives no Ti interior (N1 narration), so motive stays HYP. N's response is not shown: no evidence on N→Ti from his reaction.

### 1.10 Evidence register (BW-ARTWORKS)

| ID | Locator | Anchor | Use |
|---|---|---|---|
| CA-EV-U11-001 | BWA p0005 | 「白玉書記の３人体制」 | council composition; time |
| CA-EV-U11-002 | BWA p0010 | 「引退したはずの放虎原ひばり」 | Hb/Sk retired |
| CA-EV-U11-003 | BWA p0007 | 「プライベートな秘密」 | N's frame of the confession |
| CA-EV-U11-004 | BWA p0058 | 「色々と難しい時期なのだ」 | answer pending |
| CA-EV-U11-005 | BWA p0059 | 「馬剃さんを真ん中に」 | spoken address |
| CA-EV-U11-006 | BWA p0078 | 「好きなものに合う権利がある」 | gaze intent (gag) |
| CA-EV-U11-007 | BWA p0100 | 「あ、ごめん。嫌だったよね」 | plain apology |
| CA-EV-U11-008 | BWA p0102 | 「二人の時だけでお願いします」 | closing line |
| CA-EV-U11-009 | BWA p0000 | 「二人きりなら構いませんよ？」 | title variant |
| CA-EV-U11-010 | BWA p0013 | 「天愛星君がカメラを」 | Hb→Ti address |
| CA-EV-U11-011 | BWA p0057 | 「天愛星ちゃんのボタン」 | Sk→Ti address |
| CA-EV-U11-012 | BWA p0095 | 「今月の活動報告」 | institutional routine |
| CA-EV-U11-013 | BWA p0002 | 「八奈見に糖分を与え」 | N's routine |
| CA-EV-U11-014 | BWA p0028 | 「その、温水さんなら──」 | withheld completion |

### 1.11 Prose–illustration relation

The story has no internal illustration. The cover (Hb, Ti, Sk in uniform against pink) matches the cast of the scene, but it is anime-episode promotional art (see §1.1), not drawn for this story. **No discrepancy claim is possible** (no camera, no council room in the art). Not evidence of motive.

## 2 REF-ARTWORKS page classification

**Method.** I viewed all 11 contact sheets (sheet00–sheet10; 126 thumbnails). Captions and comments were read from full-resolution pages in two ways:
- (a) **Full pages opened with Read:** `i-0062` (s067), `i-0091` (s096), `i-0108` (s113), `i-0109` (s114).
- (b) **Native-resolution crops of the full-page JPEGs,** made with a script in my scratchpad (automatic text-band extraction plus manual strips) and then viewed. Crops were made for:
  - s009–s065, all bands;
  - manual strips of s009, s011, s016, s019, s020, s021, s064;
  - s066–s089, all bands;
  - s018 (top and bottom halves), s065, s090–s105;
  - manual strips of s092, s094, s096, s098, s104;
  - parts of s107, s111 and s115;
  - the top of s121 (title, profiles, lead);
  - the top of s125 (colophon).

  "Full page opened = C" in the table means a crop of the full-resolution page was viewed. "Y" means the whole page was viewed.
- **Not read:** the body text of the Special Talk (s121–s124). I read only its title, profiles, lead and headings. I also did not read every design-sheet comment.
- `spine.tsv` (head) and `meta.json` were consulted. The per-page `text/sNNN.txt` files were not opened.

**Page-number key (OBS).** Printed folios run s009 = 004 … s124 = 119, so folio = sNNN − 5.

**Contents page (s007).**

| Section | Title | Folio |
|---|---|---|
| 1敗目 | Novel Color Illustration | 003 |
| 2敗目 | Monochrome Illustration | 061 |
| 3敗目 | Color Illustration | 085 |
| 4敗目 | Design Works | 101 |
| 5敗目 | Special Talk | 115 |

**Pairing rule for colour 口絵 (INF, medium).** Colour 口絵 are laid out as two-page units, with the caption on one page of each pair. The pairs are listed below. Attribution comes from the caption, which is OBS. Which uncaptioned page belongs to which pair is INF, based on visual continuity. Examples:
- the s063 pompom continues into s064;
- the s061 caption comment describes the striped knee-socks and the thigh mole that appear on s062.

| Locator | File | Class | Attribution / content | Conf. | Full | Notes |
|---|---|---|---|---|---|---|
| REF-ARTWORKS:s000 | i-000a | COVER | Art-book cover: Y on a throne, framed portraits of Km, N, Kj, Yk; English title | High | N | Not matched to any captioned work. Probably new; no 描き下ろし label seen |
| s001 | i-000b | FRONT (colour illus.) | N with Km and Kj (Kj in middle-school uniform) | Med | N | Uncaptioned; source UNRES |
| s002 | i-000c | FRONT (colour illus.) | Yk (burger) and Y | Med | N | Uncaptioned; source UNRES |
| s003 | i-000d | COVER (jacket part) | Lower throne detail; vertical English title | Med | N | Jacket spine or flap, INF |
| s004 | i-000e | COVER (jacket part) | Cover composition, rotated, with framed portraits | Med | N | Wrap or back, INF |
| s005 | i-000f | BLANK | Pure white (pixel extrema 255/255) | High | — | — |
| s006 | i-0001 | FRONT (title page) | Line-art/tint version of the cover art; 「IMIGI MURU ART WORKS」 | High | N | Variant of the art-book cover, not of a novel illustration |
| s007 | i-0002 | TOC | 5 sections with SD figures | High | N | See the contents table above |
| s008 | i-0003 | SECTION-DIVIDER | 1敗目 Novel Color Illustration; image = crop of N at the window (= V5 口絵1, s041) | Med | C | — |
| s009 | i-0004 | NOVEL-ILLUSTRATION (V1 cover) + ILLUSTRATION-VARIANT | Inset 「差分」; comment says a ribbon-colour variant exists | High | C | — |
| s010 | i-0005 | NOVEL-ILLUSTRATION (V2 cover) | Yk | High | C | — |
| s011 | i-0006 | NOVEL-ILLUSTRATION (V3 cover) + ILLUSTRATION-VARIANT | Km; two 「差分」 insets | High | C | — |
| s012 | i-0007 | NOVEL-ILLUSTRATION (V4 cover) | Sk | High | C | — |
| s013 | i-0008 | NOVEL-ILLUSTRATION (V5 cover) | Kj in a brown middle-school uniform | High | C | Comment: the winter-uniform colour was the illustrator's choice |
| s014 | i-0009 | NOVEL-ILLUSTRATION (V6 cover) | Tk (glasses) | High | C | Comment: the volume of the anime announcement |
| s015 | i-0010 | NOVEL-ILLUSTRATION (V7 cover) | Rico | High | C | — |
| s016 | i-0011 | NOVEL-ILLUSTRATION (V8 cover) + ILLUSTRATION-VARIANT | Ti, 会長候補 armband; 差分 inset (nosebleed version) | High | C | — |
| s017 | i-0012 | NOVEL-ILLUSTRATION (SSS cover) | Y, broken-heart pose | High | C | Comment: drawn alongside V7 |
| s018 | i-0013 | NOVEL-ILLUSTRATION (目次 SD, V1–V4) | SD cast rows per volume | High | C | Comment mentions a doujin reprint |
| s019 | i-0014 | NOVEL-ILLUSTRATION (V1 口絵1, 口絵2) | Y with bento; Yk | High | C | — |
| s020 | i-0015 | NOVEL-ILLUSTRATION (V1 口絵3, 口絵4) | Km; Kj | High | C | — |
| s021 | i-0016 | NOVEL-ILLUSTRATION (V1 口絵5) + ILLUSTRATION-VARIANT | Beach spread; 差分 inset | High | C | pair page (caption on s022) |
| s022 | i-0017 | NOVEL-ILLUSTRATION (V1 口絵5) + ILLUSTRATION-VARIANT | Beach spread; 差分 inset | High | C | caption on this page; Comment: prose–illustration divergence (§4) |
| s023 | i-0018 | NOVEL-ILLUSTRATION (V2 口絵1) | Y with ice cream holding N; a girl in sunglasses spying | High | C | caption on this page |
| s024 | i-0019 | NOVEL-ILLUSTRATION (V2 口絵1) | Y with ice cream holding N; a girl in sunglasses spying | High | C | pair page (caption on s023) |
| s025 | i-0020 | NOVEL-ILLUSTRATION (V2 口絵2) | Pancake; Kj in overalls | High | C | pair page (caption on s026) |
| s026 | i-0021 | NOVEL-ILLUSTRATION (V2 口絵2) | Pancake; Kj in overalls | High | C | caption on this page |
| s027 | i-0022 | **ILLUSTRATION-VARIANT** (V2 口絵3, 「湯気なしVer.」) | Y and Yk bath scene, without steam | High | C | caption on this page; Comment: the published book added steam |
| s028 | i-0023 | **ILLUSTRATION-VARIANT** (V2 口絵3, 「湯気なしVer.」) | Y and Yk bath scene, without steam | High | C | pair page (caption on s027) |
| s029 | i-0024 | NOVEL-ILLUSTRATION (V3 口絵1) | Costume trio (Yk mummy, pink-haired devil, Y ghost) | High | C | pair page (caption on s030) |
| s030 | i-0025 | NOVEL-ILLUSTRATION (V3 口絵1) | Costume trio (Yk mummy, pink-haired devil, Y ghost) | High | C | caption on this page |
| s031 | i-0026 | NOVEL-ILLUSTRATION (V3 口絵2) | Hb; Ti as maid hugged by Sk as nurse | High | C | caption on this page |
| s032 | i-0027 | NOVEL-ILLUSTRATION (V3 口絵2) | Hb; Ti as maid hugged by Sk as nurse | High | C | pair page (caption on s031) |
| s033 | i-0028 | NOVEL-ILLUSTRATION (V3 口絵3) | Km with party hat; N eating | High | C | pair page (caption on s034) |
| s034 | i-0029 | NOVEL-ILLUSTRATION (V3 口絵3) | Km with party hat; N eating | High | C | caption on this page |
| s035 | i-0030 | NOVEL-ILLUSTRATION (V4 口絵1) | Y singing; N cut-in | High | C | caption on this page; Comment: the first 「温水カットイン」 |
| s036 | i-0031 | NOVEL-ILLUSTRATION (V4 口絵1) | Y singing; N cut-in | High | C | pair page (caption on s035) |
| s037 | i-0032 | **ILLUSTRATION-VARIANT** (V4 口絵2, 「KEEP OUTなしVer.」) | — | High | C | caption on this page; Comment: published with tape covering parts |
| s038 | i-0033 | **ILLUSTRATION-VARIANT** (V4 口絵2, 「KEEP OUTなしVer.」) | — | High | C | pair page (caption on s037) |
| s039 | i-0034 | NOVEL-ILLUSTRATION (V4 口絵3) | Night, winter clothes | High | C | pair page (caption on s040) |
| s040 | i-0035 | NOVEL-ILLUSTRATION (V4 口絵3) | Night, winter clothes | High | C | caption on this page; Background from author's photo (comment) |
| s041 | i-0036 | NOVEL-ILLUSTRATION (V5 口絵1) | N at window; Yk in track top | High | C | caption on this page; Background from editor's photo (comment) |
| s042 | i-0037 | NOVEL-ILLUSTRATION (V5 口絵1) | N at window; Yk in track top | High | C | pair page (caption on s041) |
| s043 | i-0038 | NOVEL-ILLUSTRATION (V5 口絵2) | — | High | C | pair page (caption on s044) |
| s044 | i-0039 | NOVEL-ILLUSTRATION (V5 口絵2) | — | High | C | caption on this page |
| s045 | i-0040 | NOVEL-ILLUSTRATION (V5 口絵3) | Gon with bonsai | High | C | caption on this page |
| s046 | i-0041 | NOVEL-ILLUSTRATION (V5 口絵3) | Gon with bonsai | High | C | pair page (caption on s045) |
| s047 | i-0042 | NOVEL-ILLUSTRATION (V6 口絵1) | Yk at 竹島水族館 | High | C | caption on this page |
| s048 | i-0043 | NOVEL-ILLUSTRATION (V6 口絵1) | Yk at 竹島水族館 | High | C | pair page (caption on s047) |
| s049 | i-0044 | NOVEL-ILLUSTRATION (V6 口絵2) | N; Y | High | C | pair page (caption on s050) |
| s050 | i-0045 | NOVEL-ILLUSTRATION (V6 口絵2) | N; Y | High | C | caption on this page |
| s051 | i-0046 | NOVEL-ILLUSTRATION (V6 口絵3) | — | High | C | pair page (caption on s052) |
| s052 | i-0047 | NOVEL-ILLUSTRATION (V6 口絵3) | — | High | C | caption on this page |
| s053 | i-0048 | NOVEL-ILLUSTRATION (V7 口絵1) | Sk; N in suit | High | C | caption on this page |
| s054 | i-0049 | NOVEL-ILLUSTRATION (V7 口絵1) | Sk; N in suit | High | C | pair page (caption on s053) |
| s055 | i-0050 | NOVEL-ILLUSTRATION (V7 口絵2) | Rico; cat | High | C | caption on this page |
| s056 | i-0051 | NOVEL-ILLUSTRATION (V7 口絵2) | Rico; cat | High | C | pair page (caption on s055) |
| s057 | i-0052 | NOVEL-ILLUSTRATION (V7 口絵3) | N; Y in dress | High | C | pair page (caption on s058) |
| s058 | i-0053 | NOVEL-ILLUSTRATION (V7 口絵3) | N; Y in dress | High | C | caption on this page |
| s059 | i-0054 | NOVEL-ILLUSTRATION (V8 口絵1) | Km and child on a train; N with a child | High (caption) / Med (pair) | C | caption on this page; **Comment: rucksack 「アニメからの逆輸入」** |
| s060 | i-0055 | NOVEL-ILLUSTRATION (V8 口絵1) | Km and child on a train; N with a child | High (caption) / Med (pair) | C | pair page (caption on s059) |
| s061 | i-0056 | NOVEL-ILLUSTRATION (V8 口絵2) | Pointing girl; striped socks | High / Med | C | caption on this page; Comment: thigh mole added at completion, absent in the rough |
| s062 | i-0057 | NOVEL-ILLUSTRATION (V8 口絵2) | Pointing girl; striped socks | High / Med | C | pair page (caption on s061) |
| s063 | i-0058 | NOVEL-ILLUSTRATION (V8 口絵3) | Y in cheer costume; silver-haired girl in cat ears | High / Med | C | caption on this page; s064 itself is uncaptioned |
| s064 | i-0059 | NOVEL-ILLUSTRATION (V8 口絵3) | Y in cheer costume; silver-haired girl in cat ears | High / Med | C | pair page (caption on s063) |
| s065 | i-0060 | NOVEL-ILLUSTRATION (目次 SD, V5–V8) | — | High | C | — |
| s066 | i-0061 | SECTION-DIVIDER | 2敗目 Monochrome; image = crop of V1 挿絵1 (Y with fries) | Med | C | — |
| s067 | i-0062 | NOVEL-ILLUSTRATION (V1 挿絵1–3) | — | High | **Y** | Comment |
| s068 | i-0063 | NOVEL-ILLUSTRATION (V1 挿絵4–6) | — | High | C | — |
| s069 | i-0064 | NOVEL-ILLUSTRATION (V1 挿絵7–10) | — | High | C | — |
| s070 | i-0065 | NOVEL-ILLUSTRATION (V2 挿絵1–3) | — | High | C | — |
| s071 | i-0066 | NOVEL-ILLUSTRATION (V2 挿絵4–7) | — | High | C | — |
| s072 | i-0067 | NOVEL-ILLUSTRATION (V2 挿絵8–10) | — | High | C | — |
| s073 | i-0068 | NOVEL-ILLUSTRATION (V3 挿絵1–4) | — | High | C | — |
| s074 | i-0069 | NOVEL-ILLUSTRATION (V3 挿絵5–7) | — | High | C | — |
| s075 | i-0070 | NOVEL-ILLUSTRATION (V3 挿絵8–10) | — | High | C | — |
| s076 | i-0071 | NOVEL-ILLUSTRATION (V4 挿絵1–4) | — | High | C | — |
| s077 | i-0072 | NOVEL-ILLUSTRATION (V4 挿絵5–7) | — | High | C | — |
| s078 | i-0073 | NOVEL-ILLUSTRATION (V4 挿絵8–10) | — | High | C | — |
| s079 | i-0074 | NOVEL-ILLUSTRATION (V5 挿絵1–4) | — | High | C | — |
| s080 | i-0075 | NOVEL-ILLUSTRATION (V5 挿絵5–8) | — | High | C | — |
| s081 | i-0076 | NOVEL-ILLUSTRATION (V5 挿絵9–10; V6 挿絵1–2) | — | High | C | — |
| s082 | i-0077 | NOVEL-ILLUSTRATION (V6 挿絵3–6) | — | High | C | — |
| s083 | i-0078 | NOVEL-ILLUSTRATION (V6 挿絵7–10) | — | High | C | — |
| s084 | i-0079 | NOVEL-ILLUSTRATION (V7 挿絵1–4) | — | High | C | — |
| s085 | i-0080 | NOVEL-ILLUSTRATION (V7 挿絵5–7) | — | High | C | — |
| s086 | i-0081 | NOVEL-ILLUSTRATION (V7 挿絵8–10) | — | High | C | — |
| s087 | i-0082 | NOVEL-ILLUSTRATION (V8 挿絵1–3) | — | High | C | — |
| s088 | i-0083 | NOVEL-ILLUSTRATION (V8 挿絵4–7) | — | High | C | — |
| s089 | i-0084 | NOVEL-ILLUSTRATION (V8 挿絵8–10) | — | High | C | — |
| s090 | i-0085 | SECTION-DIVIDER | 3敗目 Color Illustration; Yk image, source UNRES | Med | C | — |
| s091 | i-0086 | BONUS-ILLUSTRATION (store 特典) | V1 特典イラスト 1–2; V2 特典イラスト | High | C | Comment: one Y piece had been a V1 cover candidate |
| s092 | i-0087 | BONUS-ILLUSTRATION | V3 and V4 特典イラスト | High | C | — |
| s093 | i-0088 | **ANIME** | 「アニメ化発表ビジュアル」 (Y, Yk, Km) | High | C | Not analysed |
| s094 | i-0089 | **ANIME** | TVアニメ 第1–3話 放送記念イラスト | High | C | Not analysed |
| s095 | i-0090 | **ANIME** | 第4–6話 放送記念イラスト | High | C | Comment: posted weekly on X during the broadcast |
| s096 | i-0091 | **ANIME** | 第7話 and **第8話** 放送記念イラスト | High | **Y** | The 第8話 image = BW-ARTWORKS cover |
| s097 | i-0092 | **ANIME** | 第9話 ×2; 第10話 | High | C | — |
| s098 | i-0093 | **ANIME** | 第11話, 第12話; TVアニメ 台本表紙イラスト | High | C | — |
| s099 | i-0094 | **ANIME** | Blu-ray&DVD 第1巻 特典; TVアニメ２期制作決定記念 | High | C | — |
| s100 | i-0095 | PROMO | 『このライトノベルがすごい！2025』 第1位お祝い; 記念イラスト 1–2 | High | C | Comment: an in-joke about the voice cast (anime-adjacent) |
| s101 | i-0096 | PROMO | V1, V2, V3 発売記念イラスト; 落書き | High | C | — |
| s102 | i-0097 | PROMO | 落書き; のんほいパーク植物園 collab; 『この美術部には問題がある！』 collab | High | C | — |
| s103 | i-0098 | PROMO | JR東海 2023 and 2024 collab | High | C | Comment: Yk's first winter-uniform illustration was the 2023 collab |
| s104 | i-0099 | PROMO | Standing figures with sashes; 差分 marker | Med (INF: continues JR 2024) | C | No caption found |
| s105 | i-0100 | PROMO | 竹島水族館 collab | High | C | — |
| s106 | i-0101 | SECTION-DIVIDER | 4敗目 Design Works; Km image | Med | N | — |
| s107 | i-0102 | DESIGN-SHEET | 温水和彦: design, ラフ, 初期案 | High | C | — |
| s108 | i-0103 | DESIGN-SHEET | 八奈見杏菜: 冬服 and 校章案, ribbon-colour patterns, 初期案 | High | N | Labels read from the sheet thumbnail |
| s109 | i-0104 | DESIGN-SHEET | 焼塩檸檬: tan-line pattern, ribbons, ラフ, 初期案 | High | N | — |
| s110 | i-0105 | DESIGN-SHEET | 小鞠知花: 初期案, 初期案並び, silhouette comparison | High | N | — |
| s111 | i-0106 | DESIGN-SHEET | 温水佳樹; 権藤アサミ | High | C | — |
| s112 | i-0107 | DESIGN-SHEET | 白玉リコ; 月之木古都; 玉木慎太郎 | High | N | — |
| s113 | i-0108 | DESIGN-SHEET | 志喜屋夢子; 馬剃天愛星 (初期案 labelled 副会長A/B); 放虎原ひばり (会長A/B) | High | **Y** | Ruby readings visible |
| s114 | i-0109 | DESIGN-SHEET + **ANIME item** | 桜井弘人 colour design 「アニメ用に描き起こし」; 生徒会並び; 袴田草介 & 姫宮華恋 | High | **Y** | — |
| s115 | i-0110 | DESIGN-SHEET + **ANIME item** | 朝雲千早 & 綾野光希; 檸檬&光希 幼少期; 檸檬の祖母 (「アニメ用にイメージラフ」); 甘夏古奈美 & 小抜小夜 | High | C | Purpose of the 幼少期 sheet UNRES |
| s116 | i-0111 | DESIGN (cover roughs) | V1, V2, V3 カバーラフ | High | N | — |
| s117 | i-0112 | DESIGN (cover roughs) | V4, V5, V6, V7 カバーラフ | High | N | — |
| s118 | i-0113 | DESIGN (roughs) | SSS and V8 カバーラフ; V8 口絵ラフ; このラノ2025 ラフ | High | C | — |
| s119 | i-0114 | DESIGN (roughs) + **ANIME items** | JR東海 2023 and 2024 ラフ; アニメ化発表ビジュアル ラフ; BD 第1巻 特典 ラフ | High | C | — |
| s120 | i-0115 | SECTION-DIVIDER | 5敗目 Special Talk; image = crop of V1 口絵4 (Kj) | Med | N | — |
| s121 | i-0116 | CREATOR-TALK | 「SPECIAL TALK いみぎむる×雨森たきび」: profiles; lead 「記念すべき初対談」 | High | C (top) | Body not read |
| s122 | i-0117 | CREATOR-TALK | Two-speaker dialogue (いみぎ / 雨森 labels) with embedded design and illustration images | High | N | Body not read; headings only |
| s123 | i-0118 | CREATOR-TALK | Two-speaker dialogue (いみぎ / 雨森 labels) with embedded design and illustration images | High | N | Body not read; headings only |
| s124 | i-0119 | CREATOR-TALK | Two-speaker dialogue (いみぎ / 雨森 labels) with embedded design and illustration images | High | N | Body not read; headings only |
| s125 | i-zzza | COLOPHON | 2026年1月31日 初版第1刷発行; 著 いみぎむる, 原作 雨森たきび; ISBN 978-4-09-199094-5; illustrator's closing message; cover art reused | High | C | — |

**Counts per class (126 pages).**

| Class | Pages | Count |
|---|---|---|
| COVER | s000, s003, s004 | 3 |
| FRONT | s001, s002, s006 | 3 |
| BLANK | s005 | 1 |
| TOC | s007 | 1 |
| SECTION-DIVIDER | s008, s066, s090, s106, s120 | 5 |
| NOVEL-ILLUSTRATION, colour | s009–s065 | 57 |
| NOVEL-ILLUSTRATION, mono | s067–s089 | 23 |
| BONUS-ILLUSTRATION (store 特典) | s091, s092 | 2 |
| ANIME | s093–s099 | 7 |
| PROMO (collab, award, release) | s100–s105 | 6 |
| DESIGN-SHEET or rough | s107–s119 | 13 |
| CREATOR-TALK | s121–s124 | 4 |
| COLOPHON | s125 | 1 |
| PROSE | — | 0 |
| MANGA | — | 0 |
| **Total** | | **126** |

Cross-cutting layers:
- **ILLUSTRATION-VARIANT** appears on 8 novel-illustration pages: s009, s011, s016, s021, s027, s028, s037, s038.
- **ANIME items** also appear inside 3 DESIGN pages: s114, s115, s119.
- **COMMENTARY** is not a page class. "IMIGIMURU COMMENT" boxes sit on most illustration pages.

Novel illustrations make up 80 of 126 pages (63%).

## 3 Qualifying-companion-prose determination (art book)

**Determination: REF-ARTWORKS is PARATEXT. It contains no qualifying companion prose.** (CA-CL-U11-015, OBS + INF)

1. **No page is narrative prose.** The page text is of these kinds only:
   - captions (『負けヒロインが多すぎる！』第N巻 カバー / 口絵N / 挿絵N; anime, collab and award labels);
   - IMIGIMURU COMMENT boxes (one to three sentences, illustrator's first-person production remarks);
   - design-sheet labels and handwritten notes;
   - section titles;
   - the colophon, with a short message from the illustrator;
   - the four-page Special Talk.
2. **The Special Talk (s121–s124) is a creator conversation, not prose fiction.** It is laid out as a dialogue between two named real persons (speaker tags いみぎ / 雨森, OBS from the layout and the s121 header). Its lead calls it a 「記念すべき初対談」 (s121). Nothing on its visible headings or layout suggests an embedded story. Caveat: I did not read the body text. A short in-fiction passage hidden inside the talk body cannot be excluded absolutely, but it is very unlikely given the format (UNRES, low).
3. **There is no manga.** Some 口絵 use comic-style panel cuts, such as the 「温水カットイン」 (V4 口絵1, s035–s036) and the split panels on s048–s049 and s057. These are single illustrations without dialogue balloons or narrative sequence. The rough sheets carry no balloons either.
4. **The only companion prose in U11 is BW-ARTWORKS:s001** (§1). It is a separate BOOKWALKER purchase bonus, not part of the art-book EPUB.

## 4 Paratext facts relevant to the source boundary or the corpus map

All items are OBS of captions, labels and colophons unless marked. Creator remarks used here are **production facts only** (what was drawn, when, for what, in what version). They are not claims about characters.

**Corpus map.**
- **P1.** The art book reproduces covers V1–V8 and the SSS cover (s009–s017). It gives colour 口絵 for V1–V8 (s019–s064) and 挿絵1–10 for each of V1–V8 (s067–s089), plus 目次 SD art for V1–V8 (s018, s065).
- **P2. V08.5 is absent.** There is no V08.5 cover (its cover figure is Gon, per the V08.5 afterword), no V08.5 口絵 and no V08.5 挿絵. None of the BW bonus stories' art (BW-V01…BW-V08_5) appears. Gon appears only as a design sheet (s111). The art book was published on the same date as V08.5, 2026-01-31 (s125).
- **P3. Bonus and store illustrations exist outside the novels.** These are 特典イラスト for V1–V4 (s091–s092), 発売記念イラスト for V1–V3, 落書き (s101–s102), collaborations (JR東海 2023 and 2024; のんほいパーク; 竹島水族館; 『この美術部には問題がある！』), and award celebration art (『このライトノベルがすごい！2025』, captioned 「第1位お祝いイラスト」, s100). None of these is novel illustration. **Status: paratext.** Not evidence.

**Variants.**
- **P4. Illustration variants (TEXTUAL-VARIANT / illustration variant):**
  - V1 cover: a ribbon-colour variant exists (comment, s009).
  - V3 cover: 2 差分 (s011).
  - V8 cover: 差分 with a nosebleed (s016).
  - V1 口絵5: 差分 (s021).
  - **V2 口絵3 「湯気なしVer.」**: the published book added steam (s027–s028).
  - **V4 口絵2 「KEEP OUTなしVer.」**: published with "KEEP OUT" tape concealing parts (s037–s038).
  - V8 口絵2: the thigh mole was added at completion and is absent from the rough (s061 comment; s118 has the V8 口絵 rough).

  Rule: published witnesses (V-volume images) govern. These variants add no narrative evidence.

**Anime material and its traces in novel art.**
- **P5. Anime material, identified and not analysed:**
  - s093: the anime-announcement visual;
  - s094–s098: TVアニメ 第1–12話 放送記念イラスト, which the comment says were posted weekly on X during the broadcast;
  - s098: a script-cover illustration;
  - s099: a Blu-ray/DVD vol. 1 bonus, and a 「TVアニメ２期制作決定」 commemorative illustration;
  - s114: an 桜井 colour design 「アニメ用に描き起こし」 (the comment says 桜井 had appeared only in mono illustrations, so no colour setting existed);
  - s115: a 「檸檬の祖母」 image rough made for the anime, because the novel had not illustrated her;
  - s119: roughs for anime items.
- **P6. Anime elements enter a novel illustration.** The V8 口絵1 rucksack is 「アニメからの逆輸入」 (comment, s059). So at least one V08 novel illustration contains a design element that originated in the anime. Consequence: illustration-level details in V08+ can carry anime-originated design. Already-viewed V08 images are not affected as plot evidence (illustrations never establish motive). Record as SOURCE-BOUNDARY.
- **P7. The BW-ARTWORKS cover is anime art** (TV episode 8 broadcast illustration, s096). See §1.1.

**Production facts and paratext readings.**
- **P8. Prose–illustration divergence (production fact).** The illustrator says Y's swimsuit in V1 口絵5 departs from the 原作's description (frilled, more coverage), and that Yk's tan-line setting did not yet exist (comment, s021). Not verified against V1 text in this unit (V1 is out of scope). It is consistent with the brief's rule that illustrations do not override prose.
- **P9. The illustrator originated some visual settings.** The brown winter colour of the middle-school uniform (V5 cover, s013) was the illustrator's choice. Yk's first winter-uniform illustration was the JR東海 2023 collaboration, not a novel image (s103). Visual-only details may therefore lack prose authority.
- **P10. Commissioning.** Background references for V4 口絵3 and V6 口絵1 (竹島水族館) were photos supplied by the author, and a V5 口絵1 view used an editor's photo (comments, s040, s041, s047). The V7 口絵3 brief was 「ドレスが脱げない八奈見」 (s058). These show that the author or editor supplies scene briefs. INF: 口絵 scenes are author-selected, consistent with CA-CL-U01-001 (colour plates as trailer).
- **P11. Readings and roles from design sheets (paratext ruby).**
  - Names: 馬剃天愛星 = ばそり てぃあら; 放虎原ひばり = ほうこばる ひばり; 志喜屋夢子 = しきや ゆめこ; 桜井弘人 = さくらい ひろと; 権藤アサミ = ごんどう あさみ; 朝雲千早 = あさぐも ちはや; 綾野光希 = あやの みつき; 甘夏古奈美 = あまなつ こなみ; 小抜小夜 = こぬき さよ; 袴田草介 = はかまだ そうすけ; 姫宮華恋 = ひめみや かれん.
  - Ti's 初期案 heads are labelled 「副会長A/B」 and Hb's 「会長A/B」 (s113), matching the old council roles.
  - These are paratext readings. They are consistent with the text, as far as the entering state records.
- **P12. Dates and credits.**
  - Art book: 2026年1月31日 初版第1刷発行; 著 いみぎむる, 原作 雨森たきび; 小学館 (s125).
  - BW-ARTWORKS: e-book 2026年1月26日 発行; 制作 ドワンゴ (BWA s002).
  - Author profile (s121): won the ガガガ賞 at the 第15回小学館ライトノベル大賞 in 2020 and debuted with the retitled work; an anime exists and a second season is in production.
  - Illustrator's closing message: the book collects 「５年分のイラスト」 (s125).
- **P13. Front art.** The cover (s000) and two front illustrations (s001, s002) match no captioned work. Whether they are new (描き下ろし) is UNRES; no label was seen. The title page (s006) is a line or tint variant of the cover art.

## 5 Quarantined creator statements — NOT EVIDENCE

Exposure: in reading IMIGIMURU COMMENT boxes (about 45 boxes, through crops) and the talk header, I read illustrator remarks that appraise characters, scenes or designs. I did not read the Special Talk body, so the author's statements there were not read. The items below are **quarantined**. They are not to be used as character, relationship or theme evidence.

- **Q1.** V2 口絵1: the illustrator calls it cute that Y holds N 「逃すまいと」 (s023). This interprets Y's action as intent.
- **Q2.** V6 cover: called 「勝ちヒロインの風格」 for Tk (s014). An evaluative frame label.
- **Q3.** V3 口絵2: 「馬剃さんに抱きつく志喜屋さん」 described as very cute (s031). Appraisal.
- **Q4.** 竹島水族館 collab: Y 「とうもろこしを死守しつつ自分が食べられてる」, 「好き」 (s105). Appraisal of a non-novel image.
- **Q5.** Design intent for N: to move away from the standard light-novel protagonist design (s107). H & Hm were deliberately given the 王道 romcom protagonist and heroine design (s114). Ti 「絶対に太眉キャラにするんだという強い意志」 (s113, design note). Kj and Gon designs 「悩まず」 (s111). These are design meanings, not character evidence.
- **Q6.** このラノ2025 illustration 2: the closeness of Yk and Sk is a 「中の人ネタ」, a joke about the voice cast, and anime-adjacent (s100).
- **Q7.** Assorted 「かわいい」 and 「大人っぽく見えます」 remarks (Gon, s045; Kj, s044; Y, s050). Appraisals.
- **Q8.** Talk lead: the conversation covers 「イラストから雨森さんが感じ取ったもの」 (s121). Content not read.

None of Q1–Q8 is used in §1, §6 or the neutral sheet.

## 6 Diagnostic candidates

| ID | Diagnostic | Anchor | Status | Tag |
|---|---|---|---|---|
| CA-DX-U11-01 | The BW-ARTWORKS cover is the TV-anime episode 8 broadcast illustration. A bonus story's cover can be anime art, so cover art is not novel evidence | REF-ARTWORKS:s096 caption 「ＴＶアニメ第８話　放送記念イラスト」 | OBS | SOURCE-BOUNDARY |
| CA-DX-U11-02 | Title vs closing line: 「二人きりなら構いませんよ？」 (title) vs 「二人の時だけでお願いします」 (p0102). The paratext title is more permissive and teasing than the in-scene request | BWA p0000 / p0102 | OBS | LING-AMBIGUITY |
| CA-DX-U11-03 | Public 「偶然」 vs narrated 「見てました」: speech/intent divergence in gag register. Tests whether CA-CL-U09-010 holds outside earnest contexts; frame weight L | 「……ではないな。うん、見てました」 (p0087) | OBS | COUNTER-GENERALISATION |
| CA-DX-U11-04 | Ti's staged privacy and whispered condition: overture vs teasing retaliation vs boundary. No Ti interior | 「俺にだけ聞こえるように、囁いた」 (p0101) | HYP | ROMANCE-COMPETING |
| CA-DX-U11-05 | The romantic tilt is the final beat and is **not** deflated. A counter-instance to CA-CL-U06-007 (romantic peaks deflated), inside an otherwise gag piece | BWA p0102 (end of text) | OBS | LITERARY |
| CA-DX-U11-06 | A V8 novel illustration contains an anime-originated design element (rucksack) | s059 comment 「アニメからの逆輸入」 | OBS (creator production fact) | SOURCE-BOUNDARY |
| CA-DX-U11-07 | Published vs unpublished illustration states: 湯気なし, KEEP OUTなし, 差分 covers; mole added after the rough | s027–s028; s037–s038; s016; s061 | OBS | TEXTUAL-VARIANT |
| CA-DX-U11-08 | V08.5 is absent from the art book's novel sections. Corpus-map boundary: "complete illustration record" ≠ the art book | s009–s017, s067–s089 (V1–V8 + SSS only) | OBS | CORPUS |
| CA-DX-U11-09 | New address pairs: Hb→Ti 天愛星君, Sk→Ti 天愛星ちゃん; N narration shifts 志喜屋さん / 志喜屋先輩 within one text | BWA p0013, p0057, p0024 | OBS | LING |
| CA-DX-U11-10 | 「温水さんなら──」: a withheld completion while Ti hands N the camera | BWA p0028 | UNRES | LING-AMBIGUITY |

## 7 Prospective expectations for V09

Written before any V09 material was opened. The U10 forward set (CA-PRED-U10-23…36) remains active. New items:

| ID | Expectation | Falsifier | Class | Conf. |
|---|---|---|---|---|
| CA-PRED-U11-13 | Ti makes at least one romantically marked approach to N in a private, unwitnessed setting in V09, distinct from public exchanges | No such private approach, or all Ti–N contact is witnessed | DS (BWA p0096–0102; V08) | Low-medium |
| CA-PRED-U11-14 | Retired Hb and/or Sk appear on page at Tsuwabuki in V09 (cond.: V09 includes school-term days) | Condition met and both absent | DS (BWA p0010) | Medium-low |
| CA-PRED-U11-15 | N's narration about Ti still registers the pending answer as a constraint (an "answer due" / 「難しい時期」-type remark), unless the answer is given | Neither such a remark nor an answer | DS (BWA p0058; V08_5:s032:p0082; s044:p0414) | Medium |
| CA-PRED-U11-16 | BW-V09 (if read) is a single-scene piece under 6,000 characters | Over 6,000 chars or more than one scene | DS (BWA 2,758; BW85 11,754: mixed) | Low |

No prediction is made about pairings, new characters or specific later events (contamination grounds). The anime material identified in §2 is not used.

## 8 Open questions

- **126.** The completion of Ti's 「その、温水さんなら──」 (BWA p0028).
- **127.** Ti's motive for the closing line (R1 overture / R2 teasing / R3 boundary). N's reaction is not shown.
- **128.** Exact placement of BW-ARTWORKS: the V08.5 interregnum (favoured) vs after summer. The rain cue is iterative.
- **129.** Whether the art-book cover (s000) and the front illustrations (s001, s002) are newly drawn. No label was seen; the talk body was not read.
- **130.** The source of the section-divider images s090 (Yk) and s106 (Km).
- **131.** Whether the 「檸檬&光希 幼少期」 sheet (s115) was made for a novel illustration or for the anime.
- **132.** Ti's photographic interest (一眼レフ, manual focus, preset quality): a hobby, or a borrowed device? (BWA p0014, p0036)
- **133.** The 「今月の活動報告」 routine: is it monthly club-to-council reporting as a standing institution? (p0095)

## 9 Scoring

### 9.1 Entering predictions (CA-PRED-U11-01…12)

| ID | Result | Basis |
|---|---|---|
| 01 single story, 8–15k chars | **MISS** | Single story, but 2,758 chars (spine.tsv) |
| 02 wholly 3P | **MISS** | N first person throughout |
| 03 yr2 after 24 Jun, before 夏休み, or undatable | **HIT (DS), weak** | Handover done; Hb and Sk retired; answer pending (p0005, p0010, p0058). The before-summer bound is INF only |
| 04 no answer to Ti; no advance | **HIT (DS)** | No answer. Ti's private overture is new texture, but the N–Ti state is unchanged; N still frames it as 「難しい時期」 |
| 05 ≥3 club members on page | **MISS** | Only N on page. Y, Km and Yk appear only in the iterative summary (p0002) |
| 06 Y eats (cond. Y on page) | **NOT TRIGGERED** | Y is not on page. 「八奈見に糖分を与え」 is iterative mention only |
| 07 no story-world prose in the art book | **HIT (DS)** | §3 |
| 08 雨森×いみぎむる talk | **HIT (LI, ad-derived)** | s121–s124 |
| 09 >50% novel illustrations | **HIT (DS/LI)** | 80 of 126 = 63% |
| 10 ≥1 new illustration | **INDETERMINATE** | Cover and front art uncaptioned and unmatched; no 描き下ろし label seen |
| 11 anime material included | **HIT (LI `[LATENT-RISK]`)** | 7 anime pages plus anime items on 3 design pages |
| 12 design or rough sheets | **HIT (LI)** | s107–s119 |

**Totals: 7 HIT (DS 4: 03, 04, 07, 09; LI 3: 08, 11, 12), 3 MISS, 1 NOT TRIGGERED, 1 INDETERMINATE.**

**Calibration.** Every expectation about the bonus story's format missed (01, 02, 05). This is the same lesson as U10, inverted: BW85's 3P, multi-segment form was taken as a template, and this BW is a short N1 single scene. Format expectations for BW pieces should be held at low confidence. The art-book structure hits were mostly genre-convention (LI) and should not be counted as analytic success.

### 9.2 Carried U10 predictions

| ID | Result | Note |
|---|---|---|
| CA-PRED-U10-21 (ARTWORKS prose is commentary or interview, not story narrative) | **HIT (scope: the art book)** | The art book has no narrative prose (§3). **Scope note:** a story-world narrative *did* accompany ARTWORKS as a BOOKWALKER purchase bonus (BW-ARTWORKS). If "ARTWORKS prose" is read to include purchase bonuses, this is a MISS. U10's wording and falsifier ("A narrative story in ARTWORKS") point to the book itself, so I score HIT and flag the ambiguity |
| CA-PRED-U10-22 (雨森×いみぎむる dialogue) | **HIT (LI)** | s121 「SPECIAL TALK」, 「初対談」 |
| CA-PRED-U10-23…36 | **NOT TRIGGERED** | All V09-scoped |

U10-23…36 remain active. Two of them receive non-scoring supportive data from BW-ARTWORKS:
- U10-25: the answer is still pending (p0058).
- U10-30: spoken N→Ti 馬剃さん (p0059), in a directive, not in earnest address.

## 0.1 Coverage statement (appended at completion)

**BW-ARTWORKS.**
- `02_reading/BW-ARTWORKS/part00.txt` read in full (s000–s002, p0000–p0102).
- Both images viewed: `item__image__cover.jpg` and `item__image__i001.jpg`.
- Also consulted: `INDEX.tsv`, `meta.json`, `spine.tsv`, `images.tsv`.
- Raw `text/` files not opened (not needed; the reading copy matched the spine counts).

**REF-ARTWORKS.**
- All 11 contact sheets viewed, covering all 126 thumbnails.
- Also consulted: `images.tsv`, `meta.json`, and the head of `spine.tsv`.
- Full pages opened whole: s067, s096, s113, s114.
- Native-resolution crops of the full pages were viewed for the pages listed in §2 Method. These crops are in my scratchpad and are not part of the corpus.
- Not read: the Special Talk body (s122–s124 and most of s121), most design-sheet comments other than s107, s111, s113, s114 and s115, and the per-page `text/` files.
- Jacket parts s003 and s004 were judged from thumbnails only.

**Entering state.**
- `05_cumulative/NEUTRAL_STATE.md` and `ANALYTIC_STATE.md` read in full.
- U10 `UNIT_RECORD.md`: §1 and §11–§14 read; other sections by targeted grep for BW and ARTWORKS mentions.
- U09 `UNIT_RECORD.md` not opened.

**Not opened:**
- `U11_ARTWORKS/SPECIALIST_RECORD.md` and `REVIEW.md`;
- any V09 or BW-V09 file;
- any other unit;
- Crew B, the web, repositories.

**Exposure during reading.**
- **Creator statements.** I read about 45 IMIGIMURU COMMENT boxes, the talk header and profiles, and the colophon message. Appraisals are quarantined in §5.
- **Franchise facts.** I learned from paratext that a TV anime of at least 12 episodes aired and that a second season is in production (s098, s099, s121). These facts are outside the source boundary and unused.
- **Latent knowledge.** My pre-existing general familiarity with character designs was *not* used. The Hb/Ti/Sk attribution rests on labelled art-book pages (s113, s016 caption).
- **Recognition.** I recognised nothing about V09 content.

**Tool notes.**
- Crops were made with Python/PIL in the session scratchpad.
- No sub-agents were used.
- There was no context compaction.
