# U11 (BW-ARTWORKS + REF-ARTWORKS) — Crew A UNIT RECORD (accepted)

Reasoning class: SUBSTANTIVE_ANALYSIS. Identifiers are Crew-A only.

## Sources and conventions

**Sources integrated.**
- PRINCIPAL_RECORD.md: claims `CA-CL-U11-NNN`, evidence `CA-EV-U11-NNN`, diagnostics `CA-DX-U11-NN`.
- SPECIALIST_RECORD.md: claims `S-NNN`.
- REVIEW.md:
  - claim audit A1–A24;
  - classification disagreements D1–D15;
  - targeted claims §2.4;
  - overreach and omissions §3.1–§3.4;
  - prediction audit §4;
  - observations `R-001`–`R-009`.

**How the review was checked.** Every load-bearing REVISE, REJECT and UNRESOLVED item was re-checked by the integrator against:
- the BW-ARTWORKS reading copy;
- REF-ARTWORKS pages and crops;
- V08 passages by U09 locator (V08:s034:p0004; s039:p0004, p0205–0208);
- earlier UNIT_RECORDs by exact path (U01, U03, U04, U05, U06, U09; targeted grep).

This record governs where it differs from PRINCIPAL_RECORD.md. The principal record is left as written; superseded statements are listed in §11.

**Status tags.**
- OBS = OBSERVATION
- SR = SELF_REPORT
- NP = NARRATOR_PRESENTATION
- OR = OTHER_REPORT
- INF = INFERENCE
- HYP = HYPOTHESIS
- EVAL = EVALUATION
- UNRES = UNRESOLVED

**Frame weight** (U10 scale):
- H = sober register, continuous with the main line.
- M = comic exaggeration of a plausibly stable fact.
- L = gag premise.

## 1. Unit identity and source boundary

| Item | Value |
|---|---|
| Unit | U11 = BOOK☆WALKER bonus story for the art book (BW-ARTWORKS) + 『負けヒロインが多すぎる！ いみぎむる ART WORKS』 (REF-ARTWORKS) |
| BW-ARTWORKS | identifier `makehiroinart`; normalised text SHA-256 `23878ada…6806d4`; 2,805 chars; 3 spine items; story 2,758 chars in 103 paragraphs |
| BW-ARTWORKS issue date | **2026年1月26日 発行** (BWA s002 colophon); 制作 株式会社ドワンゴ; 協力 小学館 ガガガ文庫編集部 |
| REF-ARTWORKS | 126 spine items, one image each (`meta.json`: 126 image items; text SHA `4c896ded…db249`); 小学館; 著 いみぎむる, 原作 雨森たきび; ISBN 978-4-09-199094-5 |
| REF-ARTWORKS issue date | **2026年1月31日 初版第1刷発行** (RA s125), the same date as V08.5's 底本 |
| Locators | `BW-ARTWORKS:s001:pNNNN`, short "BWA pNNNN"; `REF-ARTWORKS:sNNN`, short "RA sNNN" (file `i-NNNN` = s+5 from s006 onward) |

The principal header's "publication date of both: 2026-01-31" is corrected: the two documents carry different dates. This is not a "discrepancy" (review A21).

**Components.**

| Section | Component | Status |
|---|---|---|
| BWA s000 | Cover image with the banner 「BOOK☆WALKER限定特典 雨森たきび 書き下ろしショートストーリー」. The art reuses the illustration captioned 「ＴＶアニメ第８話　放送記念イラスト」 (RA s096) | paratext (non-novel art) |
| BWA s001 | Story 「二人きりなら構いませんよ？」 (title p0000; text p0001–p0102) | **QUALIFYING COMPANION PROSE** |
| BWA s002 | Colophon image, 【購入特典】 | paratext |
| RA s000–s125 | Art book | **PARATEXT**; no qualifying prose (§10.3) |

**Exclusions.**
- No participant opened V09, BW-V09, any other unit's reading copy (apart from the V08 passages named above, opened at integration), Crew B, the web, repositories, or the `<LOCAL_ANALYSIS_ROOT>` tree.
- Anime material is identified and not analysed.
- Creator statements about characters are quarantined (§10.5).
- The Special Talk body is not used for anything.

## 2. Narrative orientation (BW-ARTWORKS)

- **Narration.** First person, N (俺), throughout. There is no other focaliser and no third-person block (OBS; review A1).
- **Tense.** A retrospective opening frame (p0001–p0007) leads into a scene told mostly in the non-past (historical present): かき上げる p0012, 首を横に振る p0017, 差し出してくる p0024, シャッターを切る p0042, 押す p0088, 受け取る p0096, 言う p0098. The た-forms are exceptions (撮れた p0063, 囁いた p0101). (OBS; S-006; review A2, which corrects the principal's "past-tense narration".)

**Placement.**

| Cue | Locator | Status |
|---|---|---|
| Council of three: 「天愛星生徒会長、桜井副会長、白玉書記の３人体制」 | p0005 | OBS → after V08's end (Thu 24 Jun yr2) |
| Hb and Sk 「引退したはずの」 | p0010 | NP (はず hedges) |
| 「天愛星さんとのプライベートな秘密」; 「色々と難しい時期」 | p0007, p0058 | NP → answer still pending |
| 「雨のため廊下を走る焼塩」 | p0002 | **Iterative or singulative (ambiguous)** (review A3). Weak in either case |
| Hb's 「我々３人で記念写真」 | p0013 | Soft cue: most natural soon after the handover (review A4) |
| Sk 「久しぶり……」 | p0021 | An interval since Sk last met Ti (S-017 adds: or Ti and N) |

**Placement (INF).** Yr2, after 24 Jun, while the answer to Ti is pending. The V08.5 interregnum is favoured; a post-summer setting is not excluded (UNRES).

**Causal summary.**
1. N brings the club's 「今月の活動報告」 to the 生徒会室 (p0095). He finds Ti with the retired Hb and Sk, who want a three-person 記念写真 (p0013).
2. Ti rejects a self-timer for aesthetic reasons (p0018–0020). Flustered, she hands the camera to N (p0025–0028).
3. His first shot is judged 「証明写真みたい」 (p0053). Asked to use his 「センス」 (p0052), he focuses on Sk's open collar and on Hb's face (p0062–0078), and says 「偶然」 aloud.
4. Ti audits the focus points (p0071, p0076) and asks for one more shot (p0080). She catches him looking at her chest (p0083–0085). He shoots on autofocus (p0088–0089).
5. Ti draws N to the desk (p0096–0098) and says, quietly, that being looked at 「人前で」 is 「ちょっと」 (p0099). N apologises: 「嫌だったよね」 (p0100). She whispers 「そういうのは──二人の時だけでお願いします」 (p0102). End; N's reaction is not shown.

## 3. Literary observations (BW-ARTWORKS)

- **3.1 Humour mechanics** (S-016; OBS of technique):
  - the tense reversal 「癒しであった。……で、あった。そう、過去形だ。」 (p0003–0004);
  - Ti's 『気持ち』 doctrine (p0039) turned into N's licence (p0073), then personified: 「ピントにも好きなものに合う権利がある」 (p0078);
  - spoken denial against narrated admission (p0074 → p0087);
  - Sk's ambiguous 「アレ」 (p0054);
  - register collision (p0020);
  - character running gags (補給; バサリ／ファサッ; the chop);
  - technical naivety (p0035);
  - the unvoiced retort 「だって怒ってたし」 (p0092).
- **3.2 Photography figure** (INF/EVAL, low weight). The focus point becomes legible evidence of attention, and Ti reads it. N then hands the choice of focus to the machine: 「どこにピントを合わせるか、カメラに決めてもらえばいいのだ」 (p0089).
  - HYP: a comic emblem of deferral.
  - Rival: pure gag logic.
  - Nothing is built on it.
- **3.3 Close** (OBS). The piece ends on Ti's whispered line, undeflated. This adds one instance to the qualification of CA-CL-U06-007 (romantic peaks deflated) that was already recorded at U09 and U10 (U10 counted 5 wry-hook and 6 earnest closes among 20 works). It is not a novel counter-instance (review A20).
- **3.4 Title** (OBS). The title 「二人きりなら構いませんよ？」 is authorial chapter-title paratext. It recasts the in-scene request (「二人の時だけでお願いします」) as permission (構いません) with a teasing 「よ？」. It is not Ti's utterance and is not evidence of her motive (S-010; review A22). Its frame 「Xなら構いませんよ」 echoes Ti's V08 formula (§9.1).
- **3.5 Frame weight.**
  - L–M: the chest-focus and 補給 gags.
  - H: the council composition (p0005), retirement (p0010), the 活動報告 errand (p0095) and the address forms.
  - Rule (U10): L material does not revise main-line facts alone.
- **3.6 Formal roll-call** (OBS; review O5). The narration introduces all three girls by full name, 「馬剃天愛星、そして引退したはずの放虎原ひばり、志喜屋夢子」 (p0010), in a formal register.

## 4. Character observations (BW-ARTWORKS)

### 4.1 N (温水和彦)

- **CL-001 (NP; revised).** N presents his afternoon as 部長 as a set of services: 「八奈見に糖分を与え」, 「小鞠のＢＬ妄想の聞き相手」. Then, after meeting Yk running in the corridor, 「なぜか俺が甘夏先生に怒られる」 (p0002).
  - The なぜか marks the causal link as inexplicable; the text does not state it (review A6).
  - Consistent with the 常備菓子 fact (V08_5:s010:p0322).
  - Frame weight M.
- **CL-002 (NP + INF).** 「プライベートな秘密」 makes him 「気を遣う」 in the council room (p0007).
  - Referent INF: the V08 confession, supported by 「難しい時期」 (p0058).
  - Rivals (S-006): the 体育倉庫 incident; Ti's BL notes. Both are weakened by "difficult *period*" (a current state).
- **CL-003 (NP + OBS).** Aloud: 「もちろん偶然だ。うん、偶然」 (p0074); 「それも偶然だな」 (p0077); 「いやいや、誤解──」 (p0086). In narration: 「……ではないな。うん、見てました」 (p0087), never said aloud.
  - A deliberate comic lie. **Analogy** to CA-CL-U09-010, not an extension of it, since U09-010 concerns unintended slips (review A16).
  - Frame weight L.
- **CL-004 (NP / SR).** N refuses Sk's offer 「天愛星ちゃんのボタン……外す……？」 because 「天愛星さんとは色々と難しい時期なのだ」 (p0057–0058).
  - Motive readings are kept together: consideration for Ti; self-protection; comic hyperbole (断腸の思い) around a real refusal (S-013; review A24).
  - Counterexample to "N's gaze is unrestrained".
- **CL-005 (OBS; revised).** Reproached privately, N apologises at once: 「あ、ごめん。嫌だったよね」 (p0100). The narration labels it 「素直に謝る」 (p0101, NP).
  - The apology *attributes* 嫌 to Ti, and her reply re-scopes it (§9.1).
  - So this is **not** support for CA-CL-U01-022 (the consent principle against deciding another's feelings for them). If anything it is a mild counter-instance: N presumes her feeling and she corrects it (review A17).
- **CL-006 (SR).** 「俺、スマホのカメラしか使ったこと無いんだけど」 (p0038). He believes the camera must be focused manually (p0037) and later uses its autofocus (p0088).
- **Register** (S-001; OBS):
  - plain to Ti (p0016, p0070, p0100);
  - です/ます to the seniors (p0011, p0044);
  - polite in the group directive (p0041, p0059).
- **Leering by own report** (S-007, S-028; NP):
  - at Sk (p0062–0063);
  - at Ti (p0083);
  - photo 2 focused on Hb's face, glossed only as 「好きなもの」 (p0076–0078).

### 4.2 Ti (馬剃天愛星)

- **CL-007 (revised).** That Ti brought the camera is known **only per Hb**: 「天愛星君がカメラを持ってきたのだが──」 (p0013, OR). Ownership is unstated (UNRES).
  - Ti says image quality is preset and instructs manual focus: 「レンズのここを回してフォーカスを合わせてください」 (p0036).
  - The camera **has autofocus**: 「今度はオートフォーカスでシャッターを押す」 (p0088).
  - The principal's "requires manual focus" misread N's belief at p0037 (review A7, R-007).
- **CL-008 (SR + NP).**
  - Admiration of Hb: 「放虎原先輩のあふれるオーラは、タイマーなどでは切り取れません」 (p0020).
  - Idealist maxims: 「──瞬間なんです」 (p0018); 「問題は気持ちです。被写体に対する気持ちが、写真に現れるんです」 (p0039).
  - N labels the maxims 「実に天愛星さんらしい」 (p0040, NP). They are a stable trait marker (S-029 D4).
- **CL-009 (OBS + NP).** Fluster around N:
  - 「温水さんも見てるんですけど?!」 (p0022);
  - stutter 「しゃ、写真をっ、ぬっ、温水さんに──っ！」 (p0025);
  - 「顔を上気させながら」 (p0027, NP);
  - truncation 「その、温水さんなら──」 (p0028).

  For the completion of p0028, see §9.2.
- **CL-010 (OBS; motive HYP).** She audits focus (p0071, p0076), with 「眉根を寄せて」 (p0069) and 「ジト目」 (p0079, NP), and asks 「……もう一枚撮ってください」 (p0080). Motives:
  - (a) she wants to be the focal subject, a test under her own doctrine (S-012a); weakened because she never asks for focus on herself;
  - (b) she wants a usable trio photo;
  - (c) irritation at the seniors being preferred.

  UNRES. Her 「これ私、怒ってるように見えませんか？」 (p0091) gets N's unvoiced 「だって怒ってたし」. The anger is N's perception (NP).
- **CL-011 (OBS + INF, low–moderate; revised).** The privacy is possibly staged. She glances at the two seniors (p0096) and calls N to the desk in business register: 「あら、すいません。確認しますので、こちらにどうぞ」 (p0097).
  - The glance is the only cue for staging (S-015; review A18).
  - Rival: routine procedure used as an opportunity.
  - The report's not being discussed is no evidence, because the text ends.
- **CL-012.** The closing line (p0102): see §9.1.
- **Address.**
  - Ti→N: 温水さん, ×7 (p0015, p0022, p0025, p0028, p0085, p0094, p0099). Verified at integration; S's "nine" is corrected (review A12).
  - Self: 私 (p0015, p0091).

### 4.3 Hb (放虎原ひばり)

- **CL-013 (OBS).** Retired ("supposedly", p0010). She proposes the 記念写真 of 「我々３人」 (p0013).
  - Self-reference: collective 我々 (p0013, p0052).
  - Authoritative plain style: 「うむ、それがいい」 (p0032); 「なかなかいいではないか」 (p0066).
  - Gestures: 「バサリと髪をかき上げる」 (p0012); 「髪をファサッと揺らす」 (p0051).
  - Disciplines Sk with a chop and 「志喜屋、そのくらいにしておけ」 (p0029–0030), then indulges her (p0032).
- **Her 「フォロー」** (p0049): a well-meant defence that misfires, or deadpan teasing.
  - Her next move, 「その方が我々にも記念になる」 (p0052), is constructive and slightly favours the former (S-014, HYP).
- **R-005 (OBS, record).** She still calls Ti 天愛星君 (p0013), as in V03–V06. Ti objected to the form in V06 (U06 address table). Ti's reaction here is not shown.

### 4.4 Sk (志喜屋夢子)

- **CL-014 (OBS).** Ellipsis-fragmented speech in every line (p0021, p0031, p0047, p0054, p0057, p0067).
- Physical affection toward Ti framed as 「補給」 after 「久しぶり」 (p0021), deferred with 「残りは……後で……」 (p0031).
- Double-entendre and modesty teases aimed at N or Ti (p0054, p0057).
- Readings: fondness; habitual teasing; her own need (補給) (S-026). Not exclusive.
- Frame weight L.
- **Ti→Sk** (S-025): boundary-setting (p0020, p0033), with concern about N watching (p0022), mixed with tolerance (p0024).

### 4.5 Absent but named

- Y, Km, Yk and Am appear in N's p0002 summary.
- Sa and Rico are named in the council line (p0005).
- None is on page. There is no Kj.

## 5. Ordinary-life evidence

- **Club administration** (OBS + INF). N, as 部長, delivers 「今月の活動報告」 to the council (p0095). INF: a monthly reporting routine; only one instance is shown.
- **N's afternoon round** (NP, p0002): Y's sugar supply, Km's BL talk, Yk in the corridor, Am's scolding. Iterative or singulative.
- **Technology and hobby.**
  - The DSLR has a 「棍棒みたいなレンズ」 (p0014), a pop-up flash (p0035) and autofocus (p0088).
  - N has used only a smartphone camera (p0038).
  - Whether Ti has a photography interest is UNRES.
- **Social continuity.**
  - The retired seniors return for a commemorative photo (p0013).
  - N feels nostalgia: 「相変わらずの３人組を懐かしく思いつつ」 (p0034).
  - N calls the council room his former 「癒し」 (p0003).

## 6. Directed relationships (BW-ARTWORKS only)

| Pair | Evidence | Readings | Status |
|---|---|---|---|
| Ti→N | Fluster (p0022–0028); focus audit; retake; staged privacy; scoped request (p0102) | Scoped privilege (V08 pattern) ≥ teasing counter-move > bare boundary. Also: president handling a club head; irritation phrased politely | HYP; motive UNRES |
| N→Ti | 「気を遣う」 (p0007); 「色々と難しい時期」 (p0058); compliance with her instructions; leering at her chest; prompt apology presuming her dislike (p0100) | Fr + Obl + the awkwardness of an unanswered confession; latent Rom undetermined. Counterexample to "N avoids Ti": he takes the camera and the extra shot | NP/OBS |
| Ti→Hb | 「あふれるオーラ」 (p0020) | Admiration; succession. Counterpoint: blunt verdicts on N's photos (p0046, p0053) | SR |
| Hb→Ti | 天愛星君 (in speech to N, p0013); sponsors the photo | Mentor-collegial | OBS |
| Sk→Ti | 天愛星ちゃん (in speech to N, p0057); 補給 | Affection and teasing | OBS |
| Ti→Sk | 「身体をベタベタ触らないでください」 (p0020); 「よくありませんがっ?!」 (p0033) | Boundary plus tolerance | OBS |
| Hb, Sk→N | 「温水君のセンスで」 (p0052); 「温水君のアレを」 (p0054) | Cordial; Sk teasing | OBS |
| N→Hb, Sk | 「美人の先輩たち」, 「癒し」 (p0003); nostalgia (p0034); gaze (p0062, p0076) | Fond admiration; sexualised gaze in a gag frame | NP |

## 7. Linguistic and formal observations

### 7.1 Address and reference

Address and reference are kept distinct (review A14).
- **"Address"** means a vocative, or the name used as second person.
- **"Reference"** means a third-person mention.

| Pair | Form | Type | Locator | Against the record |
|---|---|---|---|---|
| N→Ti | 馬剃さん | **Reference**, in a group directive to all three, in front of Hb and Sk | p0059 | N never names Ti in direct address in BWA (p0016, p0026, p0038, p0070, p0090, p0095, p0100 are nameless) (R-006). Compatible with N's avoidance (U07-S-002, INF) **and** with Ti's public-scope rule (V08:s034:p0004); BWA cannot separate the two (review A11) |
| N (narration)→Ti | 天愛星さん; 天愛星生徒会長; full name at p0010 | Narration | passim | Continued |
| Ti→N | 温水さん ×7 | Address | as §4.2 | Continued |
| Ti→Sk | 志喜屋先輩 | Vocative | p0020 | — |
| Ti→Hb | 放虎原先輩 | Reference only | p0020, p0076 | Status-driven change from V04 →Hb 会長 (OBS; review O3; intermediate forms not checked exhaustively) |
| Hb→Ti | 天愛星君 | Reference, in speech to N | p0013 | **Continued** since U03 (V03:s015; U04; U06, objected to). Not new (review A13) |
| Sk→Ti | 天愛星ちゃん | Reference, in speech to N | p0057 | **Continued** since U03 (U03–U06). Not new |
| Hb→Sk | 志喜屋 | Vocative | p0030 | Continued (U03–U04) |
| Hb→N | 温水君 | Second person p0052; reference p0049 | — | Continued (U04, U06) |
| Sk→N | 温水君 | Second person | p0054 | Continued (U04–U09) |
| Hb self | 我々 | Collective | p0013, p0052 | — |
| N (narration)→Sk | 志喜屋さん; once 志喜屋先輩 | Narration | p0023, p0029, p0062; p0024 | Spoken form (U05 志喜屋先輩) leaking into narration (review A15); S's "echoes Ti's vocative" is compatible |

**Integration note (OBS).** Ti's V08 rule 「人前で、私を下の名前で呼ばないでくださいっ！」 was addressed to **志喜屋先輩** (V08:s034:p0004, verified). In BWA, Sk uses 天愛星ちゃん in front of N and Hb (p0057), and Ti's response is not shown. This is a continuity datum like R-005. It does not show that the rule has lapsed, because the scene is semi-private (council room, two seniors, N).

### 7.2 Other formal features

- **Ti's register.** です/ます to everyone; office formula plus 「あら」 (p0097). Emotion is marked typographically: stutter, dashes, 「?!」 (S-002).
- **Sk's 「……」 style** continues (S-004).
- **Title vs line.** 構いませんよ？ vs お願いします (§3.4).
- **Ruby variant** (OBS; integration). The V08 reading copy rubies 天愛星〘ていあら〙 (V08:s039:p0004). The design-sheet label reads 「ばそり てぃあら」 (RA s113, full page viewed), with a small ぃ. This is paratext orthography and low weight. Whether the reading-copy extraction normalises small kana was not tested.

## 8. Evidence locators and anchors

| ID | Locator | Anchor | Use |
|---|---|---|---|
| CA-EV-U11-001 | BWA p0005 | 「白玉書記の３人体制」 | Council of three; time |
| CA-EV-U11-002 | BWA p0010 | 「引退したはずの放虎原ひばり」 | Hb and Sk retired |
| CA-EV-U11-003 | BWA p0007 | 「プライベートな秘密」 | N's frame |
| CA-EV-U11-004 | BWA p0058 | 「色々と難しい時期なのだ」 | Answer pending |
| CA-EV-U11-005 | BWA p0059 | 「馬剃さんを真ん中に」 | Public reference |
| CA-EV-U11-006 | BWA p0078 | 「好きなものに合う権利がある」 | Gaze, gag |
| CA-EV-U11-007 | BWA p0100 | 「あ、ごめん。嫌だったよね」 | Apology presuming dislike |
| CA-EV-U11-008 | BWA p0102 | 「二人の時だけでお願いします」 | Closing request |
| CA-EV-U11-009 | BWA p0000 | 「二人きりなら構いませんよ？」 | Title (paratext) |
| CA-EV-U11-010 | BWA p0013 | 「天愛星君がカメラを」 | Hb reference; camera per Hb |
| CA-EV-U11-011 | BWA p0057 | 「天愛星ちゃんのボタン」 | Sk reference |
| CA-EV-U11-012 | BWA p0095 | 「今月の活動報告」 | Routine |
| CA-EV-U11-013 | BWA p0002 | 「なぜか俺が甘夏先生に」 | Round; なぜか |
| CA-EV-U11-014 | BWA p0028 | 「その、温水さんなら──」 | Truncation |
| CA-EV-U11-015 | BWA p0099 | 「人前で胸元を見られると、ちょっと」 | Scope hinge |
| CA-EV-U11-016 | BWA p0088 | 「オートフォーカスでシャッターを押す」 | Camera has autofocus |
| CA-EV-U11-017 | V08:s039:p0207 | 「温水さんなら構いませんよ、下の名前で呼んでも」 | V08 privilege formula (verified) |
| CA-EV-U11-018 | V08:s034:p0004 | 「人前で、私を下の名前で呼ばないでくださいっ！」 | V08 public rule, addressed to Sk (verified) |
| CA-EV-U11-019 | RA s096 | 「ＴＶアニメ第８話　放送記念イラスト」 | BWA cover source |
| CA-EV-U11-020 | RA s016 | Comment 「個人的に待望の馬剃さんカバー」 | Ti identification (comment as production label) |

## 9. Competing interpretations and counterevidence

### 9.1 The closing line (p0102)

**Sequence.**
- p0096–0098: business pretext; she speaks 小声で.
- p0099: 「……温水さん、人前で胸元を見られると、ちょっと」.
- p0100: 「あ、ごめん。嫌だったよね」.
- p0101: 「俺にだけ聞こえるように、囁いた」.
- p0102: 「そういうのは──二人の時だけでお願いします」.

**Speaker.** Ti, explicitly.

**Referent.** そういうの is anaphoric to 胸元を見られる (p0099), possibly extended to the photo-session leering. It is **not** "looks" in general and not intimacy. The principal's gloss "intimacy is welcome in private" (P §1.9 R1) overreaches and is withdrawn (review §1.2).

**What is limited.** The setting, not the act: 人前で → 二人の時だけ (S-010 hinge; review A9).

**R-001 (OBS + INF).** The line does not accept N's attribution of 嫌. It re-scopes the complaint from act to audience and so works as a correction of his over-reading. The literal force is a request (お願いします); permission is an implicature.

**R-002 (INF, record continuity; verified at integration).** Ti's V08 "rule → play → privilege" pattern recurs:
- the public restriction: 「人前で…呼ばないで」 (V08:s034:p0004, addressed to Sk);
- the N-specific exemption: 「温水さんなら構いませんよ、下の名前で呼んでも」 (V08:s039:p0207);
- in BWA: the public restriction 「人前で…ちょっと」 (p0099), then the private exemption 「二人の時だけ」 (p0102). The exemption is framed by the title 「…なら構いませんよ？」 and possibly by the truncated 「温水さんなら──」 (p0028).

**Readings (all HYP; there is no Ti interior).**

| Reading | Support | Weakened by | Rank |
|---|---|---|---|
| Scoped privilege (P R1 narrowed; S b) | V08 pattern; whisper; title (paratext) | No interior; title is not Ti | 1= |
| Teasing counter-move (P R2; S a) | Reversal after a scene of fluster; U10 teasing precedent (V08_5:s010:p0032) | No narrated smile or tone at p0101 (囁いた is neutral) | 1= / 2 |
| Bare boundary (P R3; S c) | 人前で; business pretext | The だけ-clause is the content of the request, not a "politeness cushion" (S c's cushion gloss is rejected) | 3 |
| Mixed: embarrassment plus provocation (S d) | Compatible with all | — | — |

**Verdict.** Motive UNRES; ranking privilege ≥ teasing > boundary. N's reaction is absent, so p0102 yields **no N→Ti evidence**.

### 9.2 「その、温水さんなら──」 (p0028)

- (a) The head of the V08 formula 「温水さんなら構いませんよ」 (R-002; HYP).
- (b) A trust or preference statement left open (S-011b).
- (c) Panic self-interruption with nothing withheld (S-011c).

UNRES. (a) gains plausibility from the title's frame, but the title is paratext.

### 9.3 Counter-generalisation checks

- **"N's gaze is unrestrained."** Countered by his refusal (p0058) and his apology (p0100).
- **"N avoids Ti."** Countered by his co-operation (p0026–0090). His nameless direct address is compatible with avoidance *or* with Ti's public rule.
- **"Bonus pieces are farce only."** Mostly true here (L), but council facts (H) are embedded.

## 10. REF-ARTWORKS: classification, prose determination, paratext facts

### 10.1 Method and participants' views

- **Principal.** All 11 contact sheets. Full pages s067, s096, s113, s114. Native-resolution crops of most captioned pages.
- **Specialist.** All 11 sheets. Full pages s009, s067, s096, s104. Crops of colour pages and colophon; s099–s119 read at thumbnail scale (†).
- **Reviewer.** All 11 sheets. Full pages s001, s016, s027, s037, s059, s096, s115, s119, s124. One crop of s016.
- **Integrator** (re-checks):
  - a downscaled side-by-side composite of s002|s001 (full images);
  - a crop of s016;
  - re-use of the principal's s021/s022 crops.

**Folios.** s009 = 004 … s124 = 119.

**Pairing.** Colour 口絵 occupy facing pairs with one caption (INF from folios and caption position). Character identifications rest on captions, illustrator comments (as production labels), or name-labelled design sheets (s107–s115). They do not rest on recognition by sight.

### 10.2 Reconciled page-classification table

"Opened" = participants who viewed the whole page at full resolution: P (principal), S (specialist), R (reviewer), I (integrator composite). "c" = crop only.

| Locator | File | Class | Attribution / content | Conf. | Opened | Notes |
|---|---|---|---|---|---|---|
| RA s000 | i-000a | COVER | Art-book cover: Y on a throne, framed portraits of Km, N, Kj, Yk; English title | High | — | No 描き下ろし label seen; new vs reused UNRES |
| RA s001 | i-000b | COVER-COMPONENT | Right half of one continuous illustration with s002 (Km, N, Kj) | High (continuity) | R, I | Jacket inside / obi / flap: role UNRES; new vs reused UNRES (D1, R-003) |
| RA s002 | i-000c | COVER-COMPONENT | Left half of the same illustration (Yk with burger, Y) | High (continuity) | I | As s001 |
| RA s003 | i-000d | COVER-COMPONENT | Lower throne detail; vertical English title | Med | — | Spine or flap, INF |
| RA s004 | i-000e | COVER-COMPONENT | Cover composition, rotated, with framed portraits | Med | — | Wrap or back, INF |
| RA s005 | i-000f | BLANK | Pure white (pixel extrema 255/255) | High | — | — |
| RA s006 | i-0001 | FRONT (title page) | Line-art/tint version of the cover art; 「IMIGI MURU ART WORKS」 | High | — | Variant of the art-book cover, not of a novel illustration |
| RA s007 | i-0002 | TOC | 5 sections with SD figures | High | — | See §10.2a |
| RA s008 | i-0003 | SECTION-DIVIDER | 1敗目 Novel Color Illustration; image = crop of N at the window (= V5 口絵1, s041) | Med | — | — |
| RA s009 | i-0004 | NOVEL-ILLUSTRATION (V1 cover) + 差分 inset | Inset 「差分」; comment says a ribbon-colour variant exists | High | S | — |
| RA s010 | i-0005 | NOVEL-ILLUSTRATION (V2 cover) | Yk | High | — | — |
| RA s011 | i-0006 | NOVEL-ILLUSTRATION (V3 cover) + 差分 inset | Km; two 「差分」 insets | High | — | — |
| RA s012 | i-0007 | NOVEL-ILLUSTRATION (V4 cover) | Sk | High | — | — |
| RA s013 | i-0008 | NOVEL-ILLUSTRATION (V5 cover) | Kj in a brown middle-school uniform | High | — | Comment: the winter-uniform colour was the illustrator's choice |
| RA s014 | i-0009 | NOVEL-ILLUSTRATION (V6 cover) | Tk (glasses) | High | — | Comment: the volume of the anime announcement |
| RA s015 | i-0010 | NOVEL-ILLUSTRATION (V7 cover) | Rico | High | — | — |
| RA s016 | i-0011 | NOVEL-ILLUSTRATION (V8 cover) + 差分 inset | Ti (identified via illustrator comment 「個人的に待望の馬剃さんカバー」 + s113 sheet); armband 「会長候…」 partly visible; mole on neck/jaw | High | R (+I c) | 差分 inset (nosebleed). Caption itself says only 「第8巻 カバー」 |
| RA s017 | i-0012 | NOVEL-ILLUSTRATION (SSS cover) | Y, broken-heart pose | High | — | Comment: drawn alongside V7 |
| RA s018 | i-0013 | NOVEL-ILLUSTRATION (目次 SD, V1–V4) | SD cast rows per volume | High | — | Comment mentions a doujin reprint |
| RA s019 | i-0014 | NOVEL-ILLUSTRATION (V1 口絵1, 口絵2) | Y with bento; Yk | High | — | — |
| RA s020 | i-0015 | NOVEL-ILLUSTRATION (V1 口絵3, 口絵4) | Km; Kj | High | — | — |
| RA s021 | i-0016 | NOVEL-ILLUSTRATION (V1 口絵5) + 差分 inset | Y (bikini, shaved ice) | High | — | 差分 inset and illustrator comment (prose divergence, per illustrator) are on this page (D3) |
| RA s022 | i-0017 | NOVEL-ILLUSTRATION (V1 口絵5) | Beach group | High | — | Caption 「第1巻 口絵5」 only |
| RA s023 | i-0018 | NOVEL-ILLUSTRATION (V2 口絵1) | Y with ice cream holding N | High | — | caption on this page |
| RA s024 | i-0019 | NOVEL-ILLUSTRATION (V2 口絵1) | Girl in sunglasses watching a couple | High | — | pair page (caption on s023) |
| RA s025 | i-0020 | NOVEL-ILLUSTRATION (V2 口絵2) | Pancake | High | — | pair page (caption on s026) |
| RA s026 | i-0021 | NOVEL-ILLUSTRATION (V2 口絵2) | Long-haired girl in overalls (Kj per design-sheet appearance, s111) | High | — | caption on this page |
| RA s027 | i-0022 | ILLUSTRATION-VARIANT, unpublished state (V2 口絵3 湯気なしVer.) | Y in bath | High | R | Caption on this page; published-state difference per comment only (R-004) |
| RA s028 | i-0023 | ILLUSTRATION-VARIANT, unpublished state (V2 口絵3 湯気なしVer.) | Yk in bath | High | — | Pair page |
| RA s029 | i-0024 | NOVEL-ILLUSTRATION (V3 口絵1) | Yk as mummy | High | — | pair page (caption on s030) |
| RA s030 | i-0025 | NOVEL-ILLUSTRATION (V3 口絵1) | Pink-haired devil; Y as ghost | High | — | caption on this page |
| RA s031 | i-0026 | NOVEL-ILLUSTRATION (V3 口絵2) | Hb (red hair, hairband, choker; s113) | High | — | caption on this page |
| RA s032 | i-0027 | NOVEL-ILLUSTRATION (V3 口絵2) | Ti as maid, Sk as nurse (illustrator comment + s113) | High | — | pair page (caption on s031) |
| RA s033 | i-0028 | NOVEL-ILLUSTRATION (V3 口絵3) | Km with party hat | High | — | pair page (caption on s034) |
| RA s034 | i-0029 | NOVEL-ILLUSTRATION (V3 口絵3) | N eating | High | — | caption on this page |
| RA s035 | i-0030 | NOVEL-ILLUSTRATION (V4 口絵1) | Y singing | High | — | caption on this page; Comment: the first 「温水カットイン」 |
| RA s036 | i-0031 | NOVEL-ILLUSTRATION (V4 口絵1) | N cut-in | High | — | pair page (caption on s035) |
| RA s037 | i-0032 | ILLUSTRATION-VARIANT, unpublished state (V4 口絵2 KEEP OUTなしVer.) | — | High | R | Caption on this page; KEEP OUT tape outside the frame is book decoration; published concealment per comment only (R-004) |
| RA s038 | i-0033 | ILLUSTRATION-VARIANT, unpublished state (V4 口絵2 KEEP OUTなしVer.) | — | High | — | Pair page |
| RA s039 | i-0034 | NOVEL-ILLUSTRATION (V4 口絵3) | Night, winter clothes | High | — | pair page (caption on s040) |
| RA s040 | i-0035 | NOVEL-ILLUSTRATION (V4 口絵3) | Night, winter clothes | High | — | caption on this page; Background from author's photo (comment) |
| RA s041 | i-0036 | NOVEL-ILLUSTRATION (V5 口絵1) | N at window | High | — | caption on this page; Background from editor's photo (comment) |
| RA s042 | i-0037 | NOVEL-ILLUSTRATION (V5 口絵1) | Yk in track top | High | — | pair page (caption on s041) |
| RA s043 | i-0038 | NOVEL-ILLUSTRATION (V5 口絵2) | — | High | — | pair page (caption on s044) |
| RA s044 | i-0039 | NOVEL-ILLUSTRATION (V5 口絵2) | — | High | — | caption on this page |
| RA s045 | i-0040 | NOVEL-ILLUSTRATION (V5 口絵3) | Gon with bonsai | High | — | caption on this page |
| RA s046 | i-0041 | NOVEL-ILLUSTRATION (V5 口絵3) | Gon with bonsai | High | — | pair page (caption on s045) |
| RA s047 | i-0042 | NOVEL-ILLUSTRATION (V6 口絵1) | Yk at 竹島水族館 | High | — | caption on this page |
| RA s048 | i-0043 | NOVEL-ILLUSTRATION (V6 口絵1) | N in split panels | High | — | Pair page (caption on s047) (D14) |
| RA s049 | i-0044 | NOVEL-ILLUSTRATION (V6 口絵2) | N | High | — | pair page (caption on s050) |
| RA s050 | i-0045 | NOVEL-ILLUSTRATION (V6 口絵2) | Y | High | — | caption on this page |
| RA s051 | i-0046 | NOVEL-ILLUSTRATION (V6 口絵3) | — | High | — | pair page (caption on s052) |
| RA s052 | i-0047 | NOVEL-ILLUSTRATION (V6 口絵3) | — | High | — | caption on this page |
| RA s053 | i-0048 | NOVEL-ILLUSTRATION (V7 口絵1) | Sk | High | — | caption on this page |
| RA s054 | i-0049 | NOVEL-ILLUSTRATION (V7 口絵1) | N in suit | High | — | pair page (caption on s053) |
| RA s055 | i-0050 | NOVEL-ILLUSTRATION (V7 口絵2) | Rico | High | — | caption on this page |
| RA s056 | i-0051 | NOVEL-ILLUSTRATION (V7 口絵2) | Cat; blurred in-image lettering (not prose) | High | — | pair page (caption on s055) |
| RA s057 | i-0052 | NOVEL-ILLUSTRATION (V7 口絵3) | N | High | — | pair page (caption on s058) |
| RA s058 | i-0053 | NOVEL-ILLUSTRATION (V7 口絵3) | Y in dress | High | — | caption on this page |
| RA s059 | i-0054 | NOVEL-ILLUSTRATION (V8 口絵1) | Red-haired girl with sleeping child (Km per s110 appearance; U09 record: Km with 陽奈/進) | High (caption) / Med (pair) | R | Caption on this page; comment 「このリュックはアニメからの逆輸入」 = OR (creator report) (D15) |
| RA s060 | i-0055 | NOVEL-ILLUSTRATION (V8 口絵1) | N with a child | High (caption) / Med (pair) | — | pair page (caption on s059) |
| RA s061 | i-0056 | NOVEL-ILLUSTRATION (V8 口絵2) | Dark-haired girl pointing | High / Med | — | caption on this page; Comment: thigh mole added at completion, absent in the rough |
| RA s062 | i-0057 | NOVEL-ILLUSTRATION (V8 口絵2) | Striped knee-socks; thigh mole | High / Med | — | pair page (caption on s061) |
| RA s063 | i-0058 | NOVEL-ILLUSTRATION (V8 口絵3) | Y in cheer costume | High / Med | — | caption on this page; s064 itself is uncaptioned |
| RA s064 | i-0059 | NOVEL-ILLUSTRATION (V8 口絵3) | Silver-haired girl in cat ears | High / Med | — | pair page (caption on s063) |
| RA s065 | i-0060 | NOVEL-ILLUSTRATION (目次 SD, V5–V8) | — | High | — | — |
| RA s066 | i-0061 | SECTION-DIVIDER | 2敗目 Monochrome; image = crop of V1 挿絵1 (Y with fries) | Med | — | — |
| RA s067 | i-0062 | NOVEL-ILLUSTRATION (V1 挿絵1–3) | — | High | P, S | Comment |
| RA s068 | i-0063 | NOVEL-ILLUSTRATION (V1 挿絵4–6) | — | High | — | — |
| RA s069 | i-0064 | NOVEL-ILLUSTRATION (V1 挿絵7–10) | — | High | — | — |
| RA s070 | i-0065 | NOVEL-ILLUSTRATION (V2 挿絵1–3) | — | High | — | — |
| RA s071 | i-0066 | NOVEL-ILLUSTRATION (V2 挿絵4–7) | — | High | — | — |
| RA s072 | i-0067 | NOVEL-ILLUSTRATION (V2 挿絵8–10) | — | High | — | — |
| RA s073 | i-0068 | NOVEL-ILLUSTRATION (V3 挿絵1–4) | — | High | — | — |
| RA s074 | i-0069 | NOVEL-ILLUSTRATION (V3 挿絵5–7) | — | High | — | — |
| RA s075 | i-0070 | NOVEL-ILLUSTRATION (V3 挿絵8–10) | — | High | — | — |
| RA s076 | i-0071 | NOVEL-ILLUSTRATION (V4 挿絵1–4) | — | High | — | — |
| RA s077 | i-0072 | NOVEL-ILLUSTRATION (V4 挿絵5–7) | — | High | — | — |
| RA s078 | i-0073 | NOVEL-ILLUSTRATION (V4 挿絵8–10) | — | High | — | — |
| RA s079 | i-0074 | NOVEL-ILLUSTRATION (V5 挿絵1–4) | — | High | — | — |
| RA s080 | i-0075 | NOVEL-ILLUSTRATION (V5 挿絵5–8) | — | High | — | — |
| RA s081 | i-0076 | NOVEL-ILLUSTRATION (V5 挿絵9–10; V6 挿絵1–2) | — | High | — | — |
| RA s082 | i-0077 | NOVEL-ILLUSTRATION (V6 挿絵3–6) | — | High | — | — |
| RA s083 | i-0078 | NOVEL-ILLUSTRATION (V6 挿絵7–10) | — | High | — | — |
| RA s084 | i-0079 | NOVEL-ILLUSTRATION (V7 挿絵1–4) | — | High | — | — |
| RA s085 | i-0080 | NOVEL-ILLUSTRATION (V7 挿絵5–7) | — | High | — | — |
| RA s086 | i-0081 | NOVEL-ILLUSTRATION (V7 挿絵8–10) | — | High | — | — |
| RA s087 | i-0082 | NOVEL-ILLUSTRATION (V8 挿絵1–3) | — | High | — | — |
| RA s088 | i-0083 | NOVEL-ILLUSTRATION (V8 挿絵4–7) | — | High | — | — |
| RA s089 | i-0084 | NOVEL-ILLUSTRATION (V8 挿絵8–10) | — | High | — | — |
| RA s090 | i-0085 | SECTION-DIVIDER | 3敗目 Color Illustration; Yk, crop of s091 lower (第2巻 特典イラスト) | Med | — | D7 |
| RA s091 | i-0086 | BONUS-ILLUSTRATION (store 特典; non-novel) | V1 特典イラスト 1–2; V2 特典イラスト | High | — | Comment: one Y piece had been a V1 cover candidate |
| RA s092 | i-0087 | BONUS-ILLUSTRATION (store 特典; non-novel) | V3 and V4 特典イラスト | High | — | — |
| RA s093 | i-0088 | **ANIME** | 「アニメ化発表ビジュアル」 (Y, Yk, Km) | High | — | Not analysed |
| RA s094 | i-0089 | **ANIME** | TVアニメ 第1–3話 放送記念イラスト | High | — | Not analysed |
| RA s095 | i-0090 | **ANIME** | 第4–6話 放送記念イラスト | High | — | Comment: posted weekly on X during the broadcast |
| RA s096 | i-0091 | **ANIME** | 第7話 and **第8話** 放送記念イラスト | High | P, S, R | The 第8話 image = BWA cover. A いみぎむる broadcast-commemorative illustration, not anime production art |
| RA s097 | i-0092 | **ANIME** | 第9話 ×2; 第10話 | High | — | — |
| RA s098 | i-0093 | **ANIME** | 第11話, 第12話; TVアニメ 台本表紙イラスト | High | — | — |
| RA s099 | i-0094 | **ANIME** | Blu-ray&DVD 第1巻 特典; TVアニメ２期制作決定記念 | High | — | — |
| RA s100 | i-0095 | PROMO / COLLAB (non-novel) | 『このライトノベルがすごい！2025』 第1位お祝い; 記念イラスト 1–2 | High | — | Comment: an in-joke about the voice cast (anime-adjacent) |
| RA s101 | i-0096 | PROMO / COLLAB (non-novel) | V1, V2, V3 発売記念イラスト; 落書き | High | — | — |
| RA s102 | i-0097 | PROMO / COLLAB (non-novel) | 落書き; のんほいパーク植物園 collab; 『この美術部には問題がある！』 collab | High | — | — |
| RA s103 | i-0098 | PROMO / COLLAB (non-novel) | JR東海 2023 and 2024 collab | High | — | Comment: Yk's first winter-uniform illustration was the 2023 collab |
| RA s104 | i-0099 | PROMO / COLLAB (non-novel) | Standing figures with sashes; 差分 marker | Med-high | S | Part of the JR東海 2024 set: s119 rough shows six sashed figures (s103 lower + s104) (D6, R-008); 差分 inset |
| RA s105 | i-0100 | PROMO / COLLAB (non-novel) | 竹島水族館 collab | High | — | — |
| RA s106 | i-0101 | SECTION-DIVIDER | 4敗目 Design Works; Km image | Med | — | — |
| RA s107 | i-0102 | DESIGN-SHEET | 温水和彦: design, ラフ, 初期案 | High | — | — |
| RA s108 | i-0103 | DESIGN-SHEET | 八奈見杏菜: 冬服 and 校章案, ribbon-colour patterns, 初期案 | High | — | Labels read from the sheet thumbnail |
| RA s109 | i-0104 | DESIGN-SHEET | 焼塩檸檬: tan-line pattern, ribbons, ラフ, 初期案 | High | — | — |
| RA s110 | i-0105 | DESIGN-SHEET | 小鞠知花: 初期案, 初期案並び, silhouette comparison | High | — | — |
| RA s111 | i-0106 | DESIGN-SHEET | 温水佳樹; 権藤アサミ | High | — | — |
| RA s112 | i-0107 | DESIGN-SHEET | 白玉リコ; 月之木古都; 玉木慎太郎 | High | — | — |
| RA s113 | i-0108 | DESIGN-SHEET | 志喜屋夢子; 馬剃天愛星 (初期案 labelled 副会長A/B); 放虎原ひばり (会長A/B) | High | P | Ruby readings visible |
| RA s114 | i-0109 | DESIGN-SHEET + **ANIME item** | 桜井弘人 colour design 「アニメ用に描き起こし」; 生徒会並び; 袴田草介 & 姫宮華恋 | High | P | — |
| RA s115 | i-0110 | DESIGN-SHEET + **ANIME item** | 朝雲千早 & 綾野光希; 檸檬&光希 幼少期; 檸檬の祖母 (「アニメ用にイメージラフ」); 甘夏古奈美 & 小抜小夜 | High | R | Purpose of the 幼少期 sheet UNRES |
| RA s116 | i-0111 | DESIGN (cover roughs) | V1, V2, V3 カバーラフ | High | — | — |
| RA s117 | i-0112 | DESIGN (cover roughs) | V4, V5, V6, V7 カバーラフ | High | — | — |
| RA s118 | i-0113 | DESIGN (roughs) | SSS and V8 カバーラフ; V8 口絵ラフ; このラノ2025 ラフ | High | — | — |
| RA s119 | i-0114 | DESIGN (roughs) + **ANIME items** | JR東海 2023 and 2024 ラフ; アニメ化発表ビジュアル ラフ; 「Blu-ray&DVD第１巻 完全生産限定特典イラストラフ」 (a rough rendered in colour) | High | R | Anime items (D10) |
| RA s120 | i-0115 | SECTION-DIVIDER | 5敗目 Special Talk; image = crop of V1 口絵4 (Kj) | Med | — | Image = crop of V1 口絵4 (Kj) (D11) |
| RA s121 | i-0116 | CREATOR-TALK | 「SPECIAL TALK いみぎむる×雨森たきび」: profiles; lead 「記念すべき初対談」 | High | c | Body not read |
| RA s122 | i-0117 | CREATOR-TALK | Two-speaker dialogue (いみぎ / 雨森 labels) with embedded design and illustration images | High | — | Body not read; headings only |
| RA s123 | i-0118 | CREATOR-TALK | Two-speaker dialogue (いみぎ / 雨森 labels) with embedded design and illustration images | High | — | Body not read; headings only |
| RA s124 | i-0119 | CREATOR-TALK | Two-speaker dialogue (いみぎ / 雨森 labels) with embedded design and illustration images | High | R | Interview layout confirmed (speaker tags, embedded V4 images); body text quarantined (not used) |
| RA s125 | i-zzza | COLOPHON | 2026年1月31日 初版第1刷発行; 著 いみぎむる, 原作 雨森たきび; ISBN 978-4-09-199094-5; illustrator's closing message; cover art reused | High | c | — |

#### 10.2a Contents page (RA s007)

| Section | Title | Folio |
|---|---|---|
| 1敗目 | Novel Color Illustration | 003 |
| 2敗目 | Monochrome Illustration | 061 |
| 3敗目 | Color Illustration | 085 |
| 4敗目 | Design Works | 101 |
| 5敗目 | Special Talk | 115 |

#### 10.2b Reconciled counts (126 pages)

| Class | Pages | n |
|---|---|---|
| COVER / COVER-COMPONENT | s000–s004 | 5 |
| BLANK | s005 | 1 |
| FRONT (title page) | s006 | 1 |
| TOC | s007 | 1 |
| SECTION-DIVIDER | s008, s066, s090, s106, s120 | 5 |
| NOVEL-ILLUSTRATION, published (see breakdown) | s009–s065 excluding the 4 variant pages; s067–s089 | **76** |
| ILLUSTRATION-VARIANT, unpublished state | s027, s028, s037, s038 | 4 |
| BONUS-ILLUSTRATION (store 特典) | s091, s092 | 2 |
| ANIME | s093–s099 | 7 |
| PROMO / COLLAB / 落書き | s100–s105 | 6 |
| DESIGN-SHEET / ROUGH | s107–s119 | 13 |
| CREATOR-TALK | s121–s124 | 4 |
| COLOPHON | s125 | 1 |
| PROSE / MANGA | — | 0 |
| **Total** | | **126** |

Breakdown of the 76 published novel-illustration pages:
- 9 covers (s009–s017: V1–V8 and SSS);
- 2 目次SD pages (s018, s065);
- 42 colour 口絵 pages (s019–s064, less the 4 variant pages);
- 23 monochrome 挿絵 pages (s067–s089: V1–V8, 挿絵1–10 each).

Published novel illustrations make up **76 / 126 = 60.3%** of the book. The principal's 80 / 126 = 63% is withdrawn (D2).

**Cross-cutting layers.**
- **差分 insets** on 5 pages: s009, s011, s016, s021, s104.
- **Anime items** inside 3 DESIGN pages: s114 (桜井 colour design 「アニメ用に描き起こし」), s115 (檸檬の祖母 「アニメ用にイメージラフ」), s119 (anime-visual and BD roughs).
- **Anime-referring production comments** elsewhere: s059 (rucksack), s100 (voice-cast in-joke).
- **IMIGIMURU COMMENT boxes** on most illustration pages. These are commentary, not a page class.

### 10.3 Qualifying-prose determination

**REF-ARTWORKS is PARATEXT. It contains no qualifying companion prose** (CL-015; S-018; review §2.4 CONFIRMED).

**What the text consists of.**
- Captions; illustrator comments; design labels and handwritten notes; TOC and divider titles; the colophon with an illustrator message.
- A four-page creator interview (s121–s124). The reviewer opened s124 in full and confirmed the interview layout: speaker tags 雨森 / いみぎ, interviewer prompts, and embedded reproductions of V4 images.
- In-image lettering, which is not prose: s056, s089, s097, s099, s102.
- No manga: split-panel plates (s035–s036, s048–s049, s057) and SFX (s076) are single illustrations, without balloons or a panel sequence.

**Residual risk.** s122–s123 were seen at thumbnail scale only. Their layout matches s124 (UNRES, very low).

**The only qualifying companion prose in U11 is BWA s001.** It is a separate BOOK☆WALKER purchase bonus.

### 10.4 Paratext facts relevant to the source boundary or the corpus map

All items are OBS of captions, labels or colophons unless marked. Creator production remarks are recorded as **OR (creator report)** and used only for source-boundary purposes.

**Corpus map and dating.**
- **F1. Novel content spans V1–V8 and SSS:** covers, colour 口絵, 挿絵 1–10 per volume, and 目次SD.
  - **No captioned V08.5 art** appears. The cover run ends V8 and SSS; the 口絵 run ends 第8巻 口絵3; the mono run ends 第8巻 挿絵10; the roughs stop at V8 and SSS; the TOC has no V08.5 slot.
  - Uncaptioned pages cannot be dated, so this is stated as "no captioned V08.5 art" (review §2.4).
  - The NSO claim "as is all BW art" is **REJECTED**: BWA's own cover image appears (s096), and other BW covers were not tested.
- **F2. BWA cover = RA s096 lower**, 「ＴＶアニメ第８話　放送記念イラスト」.
  - Wording: a いみぎむる illustration made to commemorate the broadcast of TV episode 8. It is not anime production art.
  - "BWA reuses s096" is INF (high), because the broadcast precedes the 2026 bonus.
  - Figures, left to right: Hb (s113 label), Ti (s016 + s113), Sk (s113 label + V4 cover s012).
  - No evidential weight for the story.
- **F3. Non-novel art** (paratext, never evidence):
  - store 特典 (s091–s092);
  - anime (s093–s099);
  - promo, collab, award and 落書き (s100–s105).

**Variants and published states.**
- **F4. Unpublished states.** V2 口絵3 「湯気なしVer.」 (s027–s028) and V4 口絵2 「KEEP OUTなしVer.」 (s037–s038).
  - That the published books added steam or tape is known **only from illustrator comments** (OR). The U02 and U04 records do not mention it, so it is not cross-checked (R-004).
- **F5. 差分.**
  - V1 cover: ribbon-colour variant.
  - V3 cover: ×2.
  - V8 cover: nosebleed.
  - V1 口絵5.
  - JR collab (s104).
  - V8 口絵2: the thigh mole was added after the rough (OR, s061; the rough is on s118).
  - Rule: published witnesses govern; variants carry zero in-fiction weight (S-021).

**Anime traces.**
- **F6. Anime element in a novel plate.** The V8 口絵1 rucksack is 「アニメからの逆輸入」 per the illustrator comment (OR, not OBS; review §2.4). SOURCE-BOUNDARY caution: V08-era illustration details may carry anime-originated design.
- **F7. Anime-made designs:** the 桜井 colour design (s114) and 檸檬の祖母 (s115, labelled 「焼塩おばあちゃん」). The purpose of 「檸檬＆光希 幼少期」 (s115) is UNRES.

**Production facts (OR, paratext only).**
- **F8.** V1 口絵5: the illustrator reports changing Y's swimsuit from the brief. This is distinct from, and must not be merged with, U01's own finding (V01:s027:p0050 「シンプルなビキニ」 vs a patterned suit). Yk's tan-line setting did not yet exist (s021).
- **F9.** The brown winter middle-school uniform originated with the illustrator (s013). Yk's first winter-uniform image was the JR東海 2023 collab (s103).
- **F10.** Background reference photos came from the author (s040, s047) and from the editor (s041). The V7 口絵3 brief was 「ドレスが脱げない八奈見」 (s058).
  - The principal's link of these facts to CA-CL-U01-001 is **struck** (review §3.1): production paratext must not support analytic claims.
- **F11. Design-sheet readings and roles.**
  - Readings: ばそり てぃあら; ほうこばる ひばり; しきや ゆめこ; さくらい ひろと; ごんどう あさみ; あさぐも ちはや; あやの みつき; あまなつ こなみ; こぬき さよ; はかまだ そうすけ; ひめみや かれん.
  - Ti's 初期案 heads are labelled 副会長A/B and Hb's 会長A/B (s113).
  - On ていあら / てぃあら, see §7.2.
- **F12.** Author profile (s121, header only): 2020 第15回小学館ライトノベル大賞 ガガガ賞; anime; second season. Illustrator's message: 「５年分のイラスト」 (s125).
- **F13.** Cover and front art (s000–s002) match no captioned work. New vs reused is UNRES.
- **R-009 (INF, low; OPEN).** Art-book reproductions of colour plates carry no in-image dialogue captions, whereas the published plates quote dialogue (U01, U04). The art-book plates are therefore not equivalent witnesses.

### 10.5 Quarantined creator statements — NOT EVIDENCE (exposure only)

- **Principal.** Read about 45 IMIGIMURU COMMENT boxes (in crops), the talk header and profiles, and the colophon message. Appraisals are quarantined in P §5 (Q1–Q8).
- **Specialist.** Read comment boxes, the colophon message, and talk headlines at thumbnail scale. Quarantined in S §9.
- **Reviewer.** Read comment boxes on the pages it opened. It also read **substantial parts of the Special Talk body on s124**. All of that is quarantined. Its content is not reproduced in this record and is used nowhere.
- **Integrator.** Read the review's exposure note only, not s124.
- **Rule.** No quarantined statement is used in §§2–9 or in the neutral or analytic state. Creator production remarks used in §10.4 are tagged OR and serve source-boundary purposes only.

## 11. Review DISPOSITION table

Abbreviations:
- **AD** = ADOPTED
- **AM** = ADOPTED-MODIFIED
- **RJ** = REJECTED (with reason)
- **OP** = OPEN

### 11.1 BW-ARTWORKS audit rows (A1–A24)

| Row | Item | Disposition | Note |
|---|---|---|---|
| A1 | First-person N throughout | AD | — |
| A2 | Tense is historical present, not past | AD | §2. P §1.2 superseded |
| A3 | Rain cue iterative or singulative | AD | §2. P §1.3 and NSO "iterative" superseded |
| A4 | Placement after 24 Jun; interregnum favoured; 記念写真 soft cue | AD | — |
| A5 | 秘密 = confession (INF), with rivals | AD | CL-002 |
| A6 | なぜか: causal link not stated | AD | CL-001 revised |
| A7 | Camera has autofocus | AD | Verified p0088. CL-007 revised; P CL-007 and NSO superseded |
| A8 | Camera brought "per Hb" | AD | — |
| A9 | p0102 referent and scope; P's "intimacy" gloss overreaches | AD | §9.1 |
| A10 | p0028 rival completion = V08 formula | AD | V08:s039:p0207 verified. §9.2 |
| A11 | p0059 is a group reference; Ti's public-scope rule | AD | V08:s034:p0004 verified (addressed to Sk). §7.1 |
| A12 | Ti→N 温水さん ×7 | AD | Grep-verified. S "nine" superseded |
| A13 | "New" address pairs | AD (RJ of "new") | U03 l.731–732, U04 l.382/390, U05 l.490, U06 l.531/533, U09 l.191 verified |
| A14 | Address vs reference | AD | §7.1 |
| A15 | 志喜屋先輩 in narration = spoken-form leak | AD | — |
| A16 | 偶然/見てました: analogy, not extension, to U09-010 | AD | CL-003 |
| A17 | Apology is not U01-022 support; mild counter-instance | AD | U01-022 text verified ("decided Yanami's feelings on her behalf"). CL-005 |
| A18 | Staging cue low–moderate | AD | CL-011 |
| A19 | R2 teasing precedent valid | AD | — |
| A20 | Undeflated close not new vs U06-007 | AD | §3.3; P DX-05 reworded |
| A21 | BWA date 2026-01-26 | AD | §1 |
| A22 | Title is paratext | AD | §3.4 |
| A23 | Fluster; audit motives HYP | AD | — |
| A24 | Refusal: rival motives carried | AD | CL-004 |

### 11.2 Classification disagreements (D1–D15) and targeted claims

| Row | Item | Disposition | Note |
|---|---|---|---|
| D1 | s001–s002 one continuous jacket image | AD | Integrator composite confirms continuity; class COVER-COMPONENT |
| D2 | Variant pages separate; 76 not 80 | AD | — |
| D3 | s021 carries the 差分 inset and comment | AD | Confirmed from P's own crops |
| D4 | 特典 = BONUS, not NEW | AD | — |
| D5 | Promo = PROMO/COLLAB, not NEW | AD | — |
| D6 | s104 = JR 2024 set (medium-high) | AD | — |
| D7 | s090 = crop of s091 | AM | Medium; visual comparison only |
| D8 | s114 anime item | AD (P) | P opened s114: 「この桜井くんのイラストはアニメ用に描き起こしました」 |
| D9 | s115 anime item; 幼少期 UNRES | AD | — |
| D10 | s119 colour BD rough | AD | — |
| D11 | s120 = V1 口絵4 crop | AM | Medium |
| D12 | s044 caption 口絵2 | AD | — |
| D13 | Variant layer: 4 pages + 5 insets | AD | — |
| D14 | s048 shows N, not Yk | AD | — |
| D15 | s059 identification basis | AD | Basis: s110 appearance + U09 record |
| §2.4a | "No V08.5 art" → "no captioned V08.5 art" | AD | F1 |
| §2.4b | "All BW art absent" | AD (claim REJECTED) | BWA cover is in the book |
| §2.4c | BWA cover wording; reuse direction INF; Ti basis = comment; mole on neck/jaw | AD | Integrator crop of s016 shows the mole on the neck, and the armband reads 「会長候…」 |
| §2.4d | Rucksack = OR, not OBS | AD | F6; P DX-06 retagged |
| §2.4e | Published-state differences unverified | AD | R-004 |
| §2.4f | No qualifying prose | AD | §10.3 |

### 11.3 Overreach, omissions, NSO and prediction audit

| Row | Item | Disposition | Note |
|---|---|---|---|
| §3.1-1 | Strike the P10 → U01-001 link | AD | F10 |
| §3.1-2 | Ti identification is a comment, not a caption | AD | — |
| §3.1-3 | Rucksack OR | AD | — |
| §3.1-4 | Keep the illustrator's swimsuit claim separate from U01's finding | AD | F8 |
| §3.1-5 | Author-activity claims are paratext only | AD | F10 |
| §3.1-6 | Quarantine held | AD | — |
| §3.2 | No motive from illustrations | AD | — |
| O1 | V08 人前で rule and 構いませんよ formula | AD | §9.1 |
| O2 | Address history; Ti objected to Hb's 天愛星君 in V06 | AD | R-005 |
| O3 | Ti→Hb 放虎原先輩 vs V04 会長 | AD | Status-driven change; intermediate forms unchecked |
| O4 | s001/s002, s090, s104 continuities | AD | — |
| O5 | Full-name roll-call at p0010 | AD | §3.6 |
| §3.4 | 13 NSO corrections | AD (all) | Applied in NEUTRAL_STATE_OUT |
| §4.1 #03 | Non-diagnostic HIT | AD | — |
| §4.1 #08, #11 | Exclude from calibration | AD | — |
| §4.1 U10-21 | PARTIAL / UNRES by scope | AD | Replaces P's HIT-with-flag |
| §4.1 #13 | Basis includes the V08 pattern | AD | — |
| R-001 – R-008 | Reviewer observations | AD | — |
| R-009 | Plates lack dialogue captions | OP | — |

### 11.4 Principal–specialist conflicts not covered above

| # | Conflict | Disposition | Note |
|---|---|---|---|
| X1 | P R1 "intimacy" vs S hinge | S AD; P RJ (overreach) | — |
| X2 | S (c) "politeness cushion" | RJ | The だけ-clause is the content of the request |
| X3 | Sk 「久しぶり」 referent: P "since Sk saw Ti" vs S "Ti, or Ti and N" | AM | Ti, or Ti and N; UNRES |
| X4 | V8 armband: P 「会長候補」 vs S 「会長」 | AM | Visible as 「会長候…」 (integrator crop); reading 会長候補 INF |
| X5 | P "mole below the eye" | RJ | The mole is on the neck/jaw (s016 crop) |
| X6 | P DX-09 "new address pairs" | RJ | Replaced by the A13/A14 framing |
| X7 | S D8 "publisher curation" of the BWA cover | AD as INF | — |
| X8 | P §1.8 photography figure | AD | Low weight |
| X9 | S-021 weighting rules for art-book images | AD | — |

## 12. Prediction ledger

### 12.1 Entering expectations (CA-PRED-U11-01…12), corrected

**Formal outcomes: 7 HIT / 3 MISS / 1 NOT TRIGGERED / 1 INDETERMINATE** (unchanged after review).

| ID | Result | Note |
|---|---|---|
| 01 single story, 8–15k chars | MISS | 2,758 chars |
| 02 wholly 3P | MISS | N1. Nearer precedent ignored: BW-V08 is N1 |
| 03 after 24 Jun / undatable | HIT, **non-diagnostic** | The disjunct made it nearly unfalsifiable |
| 04 no answer to Ti | HIT (DS) | Low information |
| 05 ≥3 club members on page | MISS | Only N |
| 06 Y eats | NOT TRIGGERED | Y not on page |
| 07 no story prose in the art book | HIT (DS) | — |
| 08 creator talk | HIT; **excluded** (paratext-derived, ad) | — |
| 09 >50% novel illustrations | HIT (DS/LI) | **76/126 = 60.3%** |
| 10 ≥1 new illustration | INDETERMINATE | — |
| 11 anime material | HIT; **excluded** (LI `[LATENT-RISK]`) | — |
| 12 design sheets | HIT (LI, genre) | — |

**Calibration-eligible: 5 HIT / 3 MISS / 1 NT / 1 IND.**
- The 5 HITs are 03 (non-diagnostic), 04, 07, 09 and 12.
- Only 07 and 09 are both specific and independent of genre convention.
- Every content prediction about the bonus story (01, 02, 05) missed.

**Lesson.** BW pieces vary in voice and scale (BW85: 3P, 11.7k chars; BWA: N1, 2.8k chars). Hold BW format expectations at low confidence, and check the nearest BW precedent (BW-V08), not only the latest.

### 12.2 Carried U10 predictions

| ID | Result | Note |
|---|---|---|
| CA-PRED-U10-21 (ARTWORKS prose is commentary or interview, not story) | **PARTIAL (UNRES by scope)** | The art book: no story (holds). A story-world narrative did accompany ARTWORKS as a purchase bonus |
| CA-PRED-U10-22 (creator dialogue) | HIT; excluded from calibration (ad-derived) | — |
| CA-PRED-U10-23…36 | NOT TRIGGERED | All V09-scoped. They remain active |

Non-scoring data from BWA:
- U10-25: answer still pending (p0058).
- U10-30: BWA gives no earnest spoken address at all. Its only spoken use of the name is a public reference, 馬剃さん (p0059).

### 12.3 New forward predictions (for V09; written before any V09 material was opened)

| ID | Expectation | Falsifier | Class | Conf. |
|---|---|---|---|---|
| CA-PRED-U11-13 | Ti makes at least one romantically marked approach to N in a private, unwitnessed setting | No such private approach | DS (BWA p0096–0102; V08 privilege pattern R-002) `[LATENT-RISK]` | Low-medium |
| CA-PRED-U11-14 | Retired Hb and/or Sk appear on page at Tsuwabuki (cond.: V09 includes term days) | Condition met and both absent | DS | Medium-low |
| CA-PRED-U11-15 | N's narration registers the pending answer as a constraint, unless the answer is given | Neither | DS | Medium |
| CA-PRED-U11-16 | BW-V09, if read, is a single scene under 6,000 chars | >6,000 chars or more than one scene | DS (weak: BW precedents diverge) | Low |
| CA-PRED-U11-17 | A public/private scoping by Ti recurs (a usage or act restricted 人前で, exempted for N or in private) | No such scoping | DS (V08:s034:p0004, s039:p0207; BWA p0099–0102) | Low-medium |
| CA-PRED-U11-18 | Hb continues 天愛星君 if she refers to Ti | A different form without comment | DS (U03–U11) | Medium |

Omitted on contamination grounds: pairings, new characters, specific later events. Anime material is not used.

## 13. Unit diagnostic register

| ID | Diagnostic | Anchor | Status | Tag |
|---|---|---|---|---|
| CA-DX-U11-01 | The BWA cover is a TV-episode-8 commemorative illustration. Cover art of a bonus is not story evidence | RA s096 「ＴＶアニメ第８話　放送記念イラスト」 | OBS + INF (direction) | TEXTUAL-VARIANT |
| CA-DX-U11-02 | Title vs line: permission (構いませんよ？) vs request (お願いします) | 「二人きりなら構いませんよ？」 (p0000) | OBS | LING-AMBIGUITY |
| CA-DX-U11-03 | p0102 scopes the setting, not the act, and corrects N's 「嫌だったよね」 | 「人前で胸元を見られると、ちょっと」 (p0099) | OBS + INF | ROMANCE-COMPETING |
| CA-DX-U11-04 | Ti's V08 rule → privilege structure recurs | 「温水さんなら構いませんよ」 (V08:s039:p0207) | INF | SUBTLE-CHAR |
| CA-DX-U11-05 | 「温水さんなら──」: formula head vs panic truncation | p0028 | UNRES | LING-AMBIGUITY |
| CA-DX-U11-06 | Public 馬剃さん is a group reference; N never names Ti in direct address. Avoidance and rule-compliance are not separable | 「馬剃さんを真ん中に」 (p0059) | OBS | COUNTER-GENERALISATION |
| CA-DX-U11-07 | "New" address pairs were record-attested since U03. Condensed sheets mislead "first" claims | Hb 「天愛星君」 (p0013) | OBS | COUNTER-GENERALISATION |
| CA-DX-U11-08 | Apology presumes the other's feeling; a mild counter-instance to U01-022 | 「嫌だったよね」 (p0100) | OBS + INF | SUBTLE-CHAR |
| CA-DX-U11-09 | Camera detail: the narrator's belief (manual) vs the device (autofocus). Misreading a narrator belief as fact | 「オートフォーカスで」 (p0088) | OBS | ORDINARY-LIFE |
| CA-DX-U11-10 | Monthly 活動報告 errand: institutional routine as a scene engine | 「今月の活動報告」 (p0095) | OBS + INF | ORDINARY-LIFE |
| CA-DX-U11-11 | Unpublished plate states (湯気なし, KEEP OUTなし) and 差分 must never be cited as novel illustrations; published-state difference per OR only | RA s027, s037 captions | OBS + OR | TEXTUAL-VARIANT |
| CA-DX-U11-12 | Anime-originated design inside a V8 novel plate (per illustrator) | 「アニメからの逆輸入」 (RA s059) | OR | TEXTUAL-VARIANT |
| CA-DX-U11-13 | The art book is not a complete illustration record: no captioned V08.5 art; plates lack dialogue captions | RA s063 / s089 run ends | OBS | COUNTER-GENERALISATION |
| CA-DX-U11-14 | Undeflated romantic close inside a gag piece; adds to the U06-007 qualification | p0102 (text end) | OBS | LITERARY |

## 14. Coverage and limitations

**Principal.**
- BWA read in full; both images viewed.
- All 11 contact sheets viewed.
- Full pages opened: s067, s096, s113, s114.
- Crops of most captioned pages: s009–s105, the s107/s111/s115 parts, and the tops of s121 and s125.
- Entering state read; U10 record partly.

**Specialist.**
- BWA read in full; both images viewed.
- All 11 sheets viewed.
- Full pages opened: s009, s067, s096, s104.
- Crops: s010–s022, s019–s065, s067–s098, s125.
- Monochrome and s099–s119 captions read at thumbnail scale.
- The principal record was not opened.

**Reviewer.**
- BWA read in full; both images viewed.
- All 11 sheets viewed.
- Full pages opened: s001, s016, s027, s037, s059, s096, s115, s119, s124; one s016 crop.
- Earlier UNIT_RECORDs by targeted grep.

**Integrator (principal).**
- Read SPECIALIST_RECORD and REVIEW in full.
- Re-checked:
  - BWA p0002, p0013, p0028, p0036–0037, p0057–0059, p0088, p0099–0102, and the 温水さん count;
  - V08:s034:p0003–0005 and V08:s039:p0003–0005, p0205–0208 (part04 and part06, by locator);
  - address tables in U03, U04, U05, U06 and U09, and U01's CL-022 (exact paths, grep);
  - REF-ARTWORKS s001 and s002 (composite) and an s016 crop.
- Not opened: s122–s124 at full resolution.

**Quarantine.**
- The Special Talk body was read in part by the reviewer only (s124). It is quarantined and not reproduced here.
- No participant read s122–s123 at full resolution.

**Not opened by anyone:** V09, BW-V09, Crew B, the web, repositories, REF-ARTWORKS `text/*`.

**Known limits.**
- Spread pairing is INF.
- Cover-component roles are UNRES.
- New-vs-reused status of s000–s002 is UNRES.
- Published-state steam and tape differences are not cross-checked.
- Ti→Hb intermediate forms (V05–V10) were not checked exhaustively.
- The small-kana question (ていあら / てぃあら) is untested.

**Exposure.**
- All participants have general franchise familiarity, including recognition of character designs by sight. No identification rests on it; each cites a caption, comment or design label.
- Paratext disclosed that an anime of 12+ episodes and a second season exist. This is outside the boundary and unused.
- No V09 content was recognised.

**Compaction.** None in the principal or integrator session.

## 15. Participants

| Role | Identity | Output | Access |
|---|---|---|---|
| Unit principal and integrator | Claude Opus 5.5 (`claude-opus-5-5`), Claude Code subagent | PRINCIPAL_RECORD.md; NEUTRAL_STATE_OUT.md (corrected at integration); this UNIT_RECORD.md; `05_cumulative` updates | Entering state; BWA and REF-ARTWORKS files; S and R only after admission; V08 passages and earlier records by exact path |
| Specialist (language, pragmatics, page classification) | Claude Opus 5.5 (`claude-opus-5-5`), Claude Code subagent | SPECIALIST_RECORD.md (S-001…S-029; D1–D8) | NEUTRAL_STATE; BWA; REF-ARTWORKS (per brief) |
| Critical reviewer | Claude Opus 5.5 (`claude-opus-5-5`), Claude Code subagent; role- and context-independent, not model-independent | REVIEW.md (A1–A24; D1–D15; R-001…R-009) | P, S, NSO; BWA; REF-ARTWORKS; earlier records by grep |
| Coordinator | Crew A coordinator | Assignment and integration messages | — |
