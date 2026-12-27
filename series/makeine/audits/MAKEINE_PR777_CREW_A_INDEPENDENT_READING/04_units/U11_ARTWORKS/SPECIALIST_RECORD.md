# U11 ARTWORKS — Independent source-aware specialist record (Crew A)

Unit: U11 (BW-ARTWORKS prose + REF-ARTWORKS art book). Reasoning class: SUBSTANTIVE_ANALYSIS.
IDs: `CA-CL-U11-S-NNN`. Locators: `BW-ARTWORKS:s001:pNNNN` abbreviated `BWA:pNNNN`; art-book pages `REF-ARTWORKS:sNNN` abbreviated `RA:sNNN` (file `i-XXXX`).
Gloss renderings in English are mine.

## 0. Identity, exposure, coverage

**Model identity.** Claude Opus 5.5 (model ID `claude-opus-5-5`), running as a Claude Code subagent. Independent of the U11 principal. I did not open `CA/04_units/U11_ARTWORKS/PRINCIPAL_RECORD.md`; I saw only its file name when confirming that the output directory existed.

**Exposure statement (honest).**
- I have general training-data familiarity with 負けヒロインが多すぎる！ (novels, the 2024 anime, いみぎむる character designs, fandom discussion). I therefore recognise character designs by sight. Wherever I identify a figure in an image, I state the basis: caption or comment name, design-sheet name label, or fact-sheet appearance. Latent recognition is never the sole basis.
- I have no reliable prior knowledge of this specific art book (colophon: 2026年1月31日 初版) beyond what I viewed.
- Two labels touched material outside the fact sheet. 「檸檬の祖母」 and 「檸檬＆光希 幼少期」 (RA:s115) are design labels for characters or ages the fact sheet does not record. I record them only as label facts. I have vague latent associations with them but do not use them.
- Creator-text exposure:
  - I read many short `IMIGIMURU COMMENT` boxes (illustrator comments) while reading captions.
  - I read the illustrator's message bubble on the colophon page (RA:s125).
  - I read the large headline and pull-quote lines of the Special Talk (RA:s121, s122, s124) that are legible at contact-sheet scale.
  - I did not read the body of the Special Talk.
  - Statements about characters' feelings or meanings are quarantined in §9.

**Files opened (all within the permitted set).**
- Briefing and state files:
  - `CA/PARTICIPANT_BRIEF.md`.
  - `CA/05_cumulative/NEUTRAL_STATE.md`.
- BW-ARTWORKS reading copy:
  - `CA/02_reading/BW-ARTWORKS/INDEX.tsv`.
  - `CA/02_reading/BW-ARTWORKS/part00.txt`, read in full (108 lines; s000 cover, s001 prose p0000–p0102, s002 colophon).
- BW-ARTWORKS extraction:
  - `CA/01_extraction/BW-ARTWORKS/images.tsv`, `meta.json`, `spine.tsv`.
  - `images/item__image__cover.jpg` and `images/item__image__i001.jpg` (colophon), both viewed.
- REF-ARTWORKS metadata:
  - `CA/01_extraction/REF-ARTWORKS/images.tsv`.
  - `meta.json` and `spine.tsv`: technical metadata only (126 spine items, each one image with a 25-character text stub). These two are slightly outside the named REF-ARTWORKS set, though within the brief's raw-file permission for the unit.
- REF-ARTWORKS images:
  - Contact sheets `sheet00.jpg` … `sheet10.jpg`: all 11 viewed, so all 126 pages were seen at thumbnail scale.
  - Full pages opened at full resolution:
    - `item__image__i-0004.jpg` (RA:s009);
    - `item__image__i-0091.jpg` (RA:s096);
    - `item__image__i-0099.jpg` (RA:s104);
    - `item__image__i-0062.jpg` (RA:s067).
  - Partial-page crops, made by a local script in my scratchpad from the permitted page images, to read small captions:
    - top and bottom strips of RA:s010–s017 and s019–s022;
    - auto-detected caption crops of RA:s019–s065, s067–s089 and s091–s098 (detection mostly failed on the monochrome pages);
    - the upper half of RA:s125 (colophon).
  - Crops for RA:s099–s119 were generated but **not viewed**. Their captions were read from the contact sheets (marked † in §6).
- Not opened:
  - `REF-ARTWORKS/text/*`.
  - Special Talk pages at full resolution.
  - No directory roots were listed.

---

## 1. Voice profiles (BW-ARTWORKS)

**Source.** `BW-ARTWORKS:s001:p0000–p0102`: one scene, about 2,750 characters.

**Title line.** p0000 reads 「二人きりなら構いませんよ？」 ("It's fine if it's just the two of us?" — my rendering).

**Cast.**
- Present: N (narrator), Ti, Hb, Sk.
- Mentioned in N's opening list: Y, Km, Yk, Am (p0002).
- Named council members Sa and Rico (p0005); they do not appear.

**CA-CL-U11-S-001 — N (温水和彦).** OBSERVATION.
- **Self-reference.** 俺: 「俺、スマホのカメラしか…」 (p0038); 「俺が撮っていいの？」 (p0026).
- **Register is split by addressee.**
  - To Ti, plain form throughout: 「タイマーとか使えば？」 (p0016); 「なにか変だった？」 (p0070); 「あ、ごめん。嫌だったよね」 (p0100).
  - To Hb and Sk (third-years), です/ます: 「あれ、どうしたんですか二人とも」 (p0011); 「どうでしょう、こんな感じですが」 (p0044).
  - A group instruction is polite: 「みんなそこに並んでください」 (p0041).
- **Address to Ti.**
  - Aloud: 馬剃さん. The only spoken name-use is 「馬剃さんを真ん中に並んでください」 (p0059).
  - Narration: 天愛星さん throughout (p0007, p0014, p0017…), and once 「天愛星生徒会長」 (p0005).
  - This matches fact sheet §5 (no spoken 天愛星さん; narration keeps 天愛星さん).
- **Narration names for the seniors.**
  - Hb: 放虎原前会長 (p0012) and 放虎原先輩 (p0029, p0048, p0051).
  - Sk: mostly 志喜屋さん (p0023, p0029, p0062), but once 志喜屋先輩 (p0024 「志喜屋先輩に補給しながら」). The exception echoes Ti's vocative a few lines earlier. It is minor narrative-address drift (OBSERVATION).

**CA-CL-U11-S-002 — Ti (馬剃天愛星).** OBSERVATION.
- **Self-reference.** 私 (p0091).
- **Politeness.** She speaks politely to everyone, including N: 「温水さん、ちょっと困ってまして」 (p0015).
- **Address forms.**
  - Ti→N: 温水さん (nine instances).
  - Ti→Hb: 放虎原先輩 (p0020).
  - Ti→Sk: 志喜屋先輩 (p0020).
- **Emotional marking is typographic.**
  - Clipped stutter: 「しゃ、写真をっ、ぬっ、温水さんに──っ！」 (p0025).
  - Truncation by dash: 「その、温水さんなら──」 (p0028); 「そういうのは──」 (p0102).
  - Indignant 「?!」 (p0022, p0028, p0033, p0085).
- **Idealist rhetoric.**
  - 「──瞬間なんです」 (p0018); 「問題は気持ちです」 (p0039).
  - The narrator labels this 「精神論…実に天愛星さんらしい」 (p0040). That label is NARRATOR_PRESENTATION.
- **Business register.** 「あら、すいません。確認しますので、こちらにどうぞ」 (p0097): soft feminine 「あら」 plus an office formula.

**CA-CL-U11-S-003 — Hb (放虎原ひばり).** OBSERVATION.
- **First person: 我々.** 「我々３人で記念写真を」 (p0013); 「我々にも記念になる」 (p0052). She uses it for the former council trio, giving it an official, collective flavour.
- **Authoritative plain style.** 「うむ、それがいい」 (p0032); 「なかなかいいではないか」 (p0066); 「いかがなものだろう」 (p0049).
- **New address data.**
  - Hb→Ti: **天愛星君** (p0013).
  - Hb→N: 温水君 (p0049, p0052).
  - Hb→Sk: bare **志喜屋** (「志喜屋、そのくらいにしておけ」 p0030).
  - These are consistent with fact-sheet Hb→恋川 恋川君 (〜君 for juniors of either sex).
- **Narrator-attached hair sound effects.** 「バサリと髪をかき上げる」 (p0012); 「髪をファサッと揺らす」 (p0051). This is a stage-business tag.

**CA-CL-U11-S-004 — Sk (志喜屋夢子).** OBSERVATION.
- **Fragmented speech.** Every line is broken by 「……」:
  - 「久しぶり……補給する……」 (p0021);
  - 「残りは……後で……」 (p0031);
  - 「愛が……感じられない……」 (p0047);
  - 「温水君のアレを……見せて……」 (p0054);
  - 「じゃあ天愛星ちゃんのボタン……外す……？」 (p0057);
  - 「愛……感じる……」 (p0067).
- **Style.** Telegraphic plain form, with few particles.
- **New address data.**
  - Sk→Ti: **天愛星ちゃん** (p0057).
  - Sk→N: **温水君** (p0054).

**CA-CL-U11-S-005 — Address consistency.** OBSERVATION.
- No contradiction with fact sheet §5.
- Additions:
  - Hb→Ti 天愛星君;
  - Hb→Sk 志喜屋;
  - Hb self 我々;
  - Sk→Ti 天愛星ちゃん;
  - Sk→N 温水君;
  - Ti→Hb 放虎原先輩;
  - Ti→Sk 志喜屋先輩.
- The asymmetry of N's plain form to Ti against Ti's polite form to N is not evidence of change. It is the established pattern.

## 2. Narration

**CA-CL-U11-S-006.** NARRATOR_PRESENTATION.
- **Mode.** First-person N, with a retrospective frame opening into present-tense scene narration.
- **Opening.**
  - It casts N's club afternoons as labour: 「部室で八奈見に糖分を与え、小鞠のＢＬ妄想の聞き相手になる」 (p0002).
  - It calls the council room a former refuge: 「癒しであった。……で、あった。そう、過去形だ。」 (p0003–0004).
  - Two causes are given: the council turnover to the Ti/Sa/Rico trio (p0005), and 「天愛星さんとのプライベートな秘密を有しているために、どうにも気を遣うのだ」 (p0007).
- **What the 「プライベートな秘密」 refers to.** INFERENCE: most plausibly the pending confession (fact sheet: Ti confessed; reply deferred).
  - Rival referents: the 「去年の体育倉庫」 incident (fact sheet §6), or Ti's BL notes.
  - These rivals are weakened by N's later 「天愛星さんとは色々と難しい時期なのだ」 (p0058). "Difficult period" indicates a current, unresolved state.

**CA-CL-U11-S-007 — Comic self-incrimination.** NARRATOR_PRESENTATION.
- N reports his leering openly:
  - 「志喜屋さん、相変わらず胸元が緩いな。うん、いい写真になりそうだ。」 (p0062);
  - 「ピントにも好きなものに合う権利がある」 (p0078);
  - 「天愛星さんの胸元は控えめな上に、隙が無いしな……」 (p0083).
- He corrects his spoken denial within the narration: 「いやいや、誤解──」 / 「……ではないな。うん、見てました。」 (p0086–0087).
- Pattern: candid in thought, evasive in speech (「もちろん偶然だ」 p0074). What he conceals from Ti, he discloses to the reader.

**CA-CL-U11-S-008 — Withheld close.**
- The text ends on Ti's whispered line (p0102). N's reply, reaction and the aftermath are all absent.
- No inference about N's feeling can be drawn from the ending.

**CA-CL-U11-S-009 — Narrator's appraisals are not facts.**
- Evaluations by N: 「美人の先輩たち」 (p0003), 「実に天愛星さんらしい」 (p0040), 「散々な言われようだ」 (p0048), 「あいかわらずの志喜屋さんだ」 (p0023).
- Observed physical states that the narrator presents, without revealing motive:
  - Ti's 「顔を上気させながら」 (p0027);
  - 「眉根を寄せて難しい顔」 (p0069);
  - 「ジト目」 (p0079);
  - 「ハッとして胸元を押さえる」 (p0084).

## 3. Pragmatic readings of consequential exchanges

**CA-CL-U11-S-010 — Final exchange (p0096–0102).**

What happens:
1. Ti glances at the two seniors (p0096) and draws N to the desk on business (p0097–0098).
2. She says 「小声で」: 「……温水さん、人前で胸元を見られると、ちょっと」.
3. N apologises: 「あ、ごめん。嫌だったよね」.
4. Ti 「俺にだけ聞こえるように、囁いた」: 「そういうのは──二人の時だけでお願いします」.

The textual hinge is 人前で: her objection is scoped to the public setting.

| Reading | Status | Support | Would weaken it |
|---|---|---|---|
| (a) Teasing counter-move: she regains control by flustering him after being flustered all scene. | HYPOTHESIS | Reversal structure; staged whisper. | Later text showing her mortified by her own remark. |
| (b) Flirtatious permission, consistent with her confessed feelings. | HYPOTHESIS | Title 「二人きりなら構いませんよ？」; earlier 「温水さんなら──」 (p0028). | Not demonstrable without interior access. |
| (c) Boundary statement, softened and deniable: the operative content is "not in public", and 「二人の時」 is a politeness cushion. | HYPOTHESIS | Business pretext; her earlier direct rebuke (p0085). | Less compatible with the title. |
| (d) Mixed: embarrassment plus provocation. | HYPOTHESIS | — | — |

Outcome: UNRESOLVED. The title is chapter-title paratext inside the fiction file. It rephrases her request (お願いします) as permission (構いませんよ？). This is authorial framing, not Ti's utterance, and it should not be read as Ti's motive.

**CA-CL-U11-S-011 — Camera hand-off (p0022–0028).**
- While Sk 「補給」s on her, Ti stammers: 「と、言うわけでっ……しゃ、写真をっ、ぬっ、温水さんに──っ！」.
- She continues: 「あっ、はいっ……その、温水さんなら──って、この場面は撮らないでくださいね?!」.
- Readings:
  - (a) Embarrassment at being groped in front of N (cf. p0022 「温水さんも見てるんですけど?!」).
  - (b) The truncated 「温水さんなら──」 expresses trust or preference; its completion is unknowable.
  - (c) The truncation is self-interruption by panic, with no content withheld.
- OBSERVATION is limited to the cut-off and the blush (p0027). UNRESOLVED.

**CA-CL-U11-S-012 — 「……もう一枚撮ってください」 (p0080).**
- Context: Ti has found that photo 1 is focused on Sk's chest and photo 2 on Hb's face (p0071–0077).
- Readings:
  - (a) She wants to be the focal subject. Under her own doctrine 「被写体に対する気持ちが、写真に現れる」 (p0039), a retake tests N's regard. HYPOTHESIS. It is weakened because she never asks for focus on herself.
  - (b) She wants a usable commemorative trio photo (mundane, plausible).
  - (c) She feels rivalry or irritation at the seniors being preferred.
- N's response: he switches to autofocus, 「どこにピントを合わせるか、カメラに決めてもらえばいいのだ」 (p0089). This is a comic evasion of the very test that (a) posits.
- 「これ私、怒ってるように見えませんか？」 (p0091) receives N's unvoiced 「だって怒ってたし」 (p0092). The anger is N's perception (NARRATOR_PRESENTATION).

**CA-CL-U11-S-013 — Sk's offer and N's refusal (p0057–0058).**
- Sk: 「じゃあ天愛星ちゃんのボタン……外す……？」.
- N: 「大変魅力的な申し出だが、天愛星さんとは色々と難しい時期なのだ。俺は断腸の思いで、首を横に振る。」.
- The refusal is OBSERVATION. Its motive is a narrated SELF_REPORT.
- Readings of the motive:
  - (a) Consideration for Ti during the pending answer.
  - (b) Self-protection against complications.
  - (c) Comic hyperbole (断腸の思い) wrapped around a real refusal.
- This is a counterexample to "N's gaze is unrestrained".

**CA-CL-U11-S-014 — Hb's "follow-up" (p0048–0052).**
- Hb: 「温水君は真面目なのだろう、面白味を求めるのはいかがなものだろう」. N's narrated aside: 「先輩、フォローしてください」.
- Readings:
  - (a) A well-meant defence that misfires.
  - (b) Deadpan teasing.
- Hb's next move, 「次は温水君のセンスで撮ってくれないか。その方が我々にも記念になる」 (p0052), is constructive, which slightly favours (a). HYPOTHESIS.

**CA-CL-U11-S-015 — Business pretext (p0093–0098).**
- Ti 「不意に顔を上げる」 and recalls N's errand.
- She takes the report 「二人の先輩をチラリと見てから」 and calls him to the desk.
- Readings:
  - (a) She deliberately creates privacy for the remark.
  - (b) Routine procedure, with the remark seized as an opportunity.
- The glance (p0096) is the only cue for (a). INFERENCE, low to moderate.

## 4. Humour mechanics

**CA-CL-U11-S-016.** OBSERVATION of technique.
1. **Reversal by tense, timed with ellipsis.** 「癒しであった。……で、あった。そう、過去形だ。」.
2. **Callback that turns a principle.**
   - Ti's 『気持ち』 doctrine (p0039) is recycled as N's licence to leer (p0073 「天愛星さんから学んだ『気持ち』というやつだ」; the 『』 marks the quoted concept).
   - Personification follows: 「ピントにも好きなものに合う権利がある」 (p0078).
3. **Spoken denial against narrated admission.** 「もちろん偶然だ。うん、偶然」 (p0074) → 「……ではないな。うん、見てました。」 (p0087).
4. **Ambiguous pronoun as double entendre.** Sk's 「温水君のアレを……見せて……」 (p0054): アレ = his 「センス」 (p0052–0053), but the ellipsis invites an indecent reading.
5. **Register collision.** Ti's lofty monologue is cut off mid-clause by Sk's groping: 「…瞬間をこの手に──あの、志喜屋先輩、身体をベタベタ触らないでください」 (p0020).
6. **Character tags as running gags.** Sk's 補給; Hb's バサリ／ファサッ; Hb's chop (ペシン, p0029).
7. **Technical naivety.** N inventories the DSLR: 「覗く穴があって……他のボタンはなんなんだろ。あ、フラッシュが飛び出したぞ」 (p0035).
8. **Unvoiced retort.** 「だって怒ってたし。」 (p0092).
9. **Title as pre-echo.** The title anticipates the final line and sharpens it.

## 5. Ordinary-life register

**CA-CL-U11-S-017.** OBSERVATION unless marked.
- **Club administration.** N, as club head, delivers 「今月の活動報告」 to the council room (p0095). This shows a monthly reporting routine.
- **Afternoon routine (per N, p0002).**
  - He gives Y 糖分 (consistent with fact-sheet 「八奈見用の常備菓子」).
  - He listens to Km's BL 妄想.
  - He meets Yk running in the corridor because of rain, and 「なぜか俺が」 is scolded by Am.
  - INFERENCE: the rain is compatible with 梅雨, but the scene cannot be dated by it.
- **Hobby and technology.**
  - Ti brings a DSLR 「棍棒みたいなレンズを付けた」 (p0014). She has preset the image quality and has N focus manually (p0036).
  - N has used only a smartphone camera (p0038). The camera also has autofocus (p0088).
  - Whether Ti owns the camera is not stated (UNRESOLVED). Hb says only 「カメラを持ってきた」.
- **Social continuity.**
  - The retired seniors return for a 記念写真 of the old trio (p0013).
  - Sk's 「久しぶり」 (p0021) implies an interval since the last meeting. The referent is Ti, or Ti and N; she says it while touching Ti.
  - N's narration marks nostalgia: 「相変わらずの３人組を懐かしく思いつつ」 (p0034).
- **Placement.** The council of three (Ti/Sa/Rico, p0005) is in place, so the story falls after V08's end (24 Jun), in the V08.5 interregnum or later. Unplaced within that (INFERENCE).

## 6. Art-book page classification (REF-ARTWORKS, 126 pages)

**Method.**
- **Viewing.** Every page was viewed on a contact sheet. Captions were read from full pages or crops where stated. † marks captions read only at contact-sheet scale, where volume numbers are reliable and panel numbers less so.
- **"Published in novels".** Decided only by visible labels of the form 『負けヒロインが多すぎる！』第N巻 カバー／口絵N／挿絵N／目次SDキャラクター.
- **Character identification.** Based on a caption or comment name, a design-sheet name label (RA:s107–s115), or fact-sheet appearance.
- **Spreads.** The printed page numbers show that colour 口絵 occupy facing pairs (even, odd; e.g. 016–017), and one caption governs the pair. This is INFERENCE from the page numbering and the caption position.

| RA:s | file | class | caption / content basis |
|---|---|---|---|
| 000 | i-000a | COVER | Front cover: 「IMIGI MURU ART WORKS」. Y on a throne, framed portraits. |
| 001 | i-000b | COVER (jacket component?) | Uncaptioned art: Km, N, Kj. Cannot tell whether new. |
| 002 | i-000c | COVER (component?) | Uncaptioned art: Yk with a burger, Y. Cannot tell whether new. |
| 003 | i-000d | COVER (spine/back) | Spine title plus part of the throne art. |
| 004 | i-000e | COVER (component) | Rotated throne art. Exact role UNRESOLVED. |
| 005 | i-000f | BLANK | — |
| 006 | i-0001 | FRONT | Title page: pastel line version of the cover art. |
| 007 | i-0002 | TOC | 1敗目 Novel Color Illustration 003 · 2敗目 Monochrome 061 · 3敗目 Color Illustration 085 · 4敗目 Design Works 101 · 5敗目 Special Talk 115. |
| 008 | i-0003 | SECTION-DIVIDER | 1敗目. N profile, apparently a crop of s041 (INF). |
| 009 | i-0004 | NOVEL-ILLUSTRATION + 差分 inset | 第1巻カバー (full page viewed). Y. Inset 差分 = ribbon-colour variant (per comment). |
| 010 | i-0005 | NOVEL-ILLUSTRATION | 第2巻カバー. Yk. |
| 011 | i-0006 | NOVEL-ILLUSTRATION + 差分 insets | 第3巻 カバー. Km. |
| 012 | i-0007 | NOVEL-ILLUSTRATION | 第4巻 カバー. Sk (design-sheet appearance). |
| 013 | i-0008 | NOVEL-ILLUSTRATION | 第5巻 カバー. Kj (middle-school uniform; design sheet s111). |
| 014 | i-0009 | NOVEL-ILLUSTRATION | 第6巻 カバー. Tk (s112). |
| 015 | i-0010 | NOVEL-ILLUSTRATION | 第7巻 カバー. Rico (named in comment). |
| 016 | i-0011 | NOVEL-ILLUSTRATION + 差分 inset | 第8巻 カバー. Ti (「馬剃さん」 in comment; 会長 armband). The inset 差分 has a nosebleed. |
| 017 | i-0012 | NOVEL-ILLUSTRATION | ＳＳＳ カバー. Y. |
| 018 | i-0013 | NOVEL-ILLUSTRATION | 第1–4巻 目次SDキャラクター†. |
| 019 | i-0014 | NOVEL-ILLUSTRATION | 第1巻 口絵1 (Y, bento) and 口絵2 (Yk). |
| 020 | i-0015 | NOVEL-ILLUSTRATION | 第1巻 口絵3 (Km) and 口絵4 (Kj, 「佳樹たん」 in comment). |
| 021–022 | i-0016/17 | NOVEL-ILLUSTRATION (+差分 inset on 021) | 第1巻 口絵5. Swimsuit spread. |
| 023–024 | i-0018/19 | NOVEL-ILLUSTRATION | 第2巻 口絵1. |
| 025–026 | i-0020/21 | NOVEL-ILLUSTRATION | 第2巻 口絵2. Kj, pancakes. |
| 027–028 | i-0022/23 | **ILLUSTRATION-VARIANT** | 第2巻 口絵3 **湯気なしVer.** Per comment, the published book added steam. |
| 029–030 | i-0024/25 | NOVEL-ILLUSTRATION | 第3巻 口絵1. Costume spread. |
| 031–032 | i-0026/27 | NOVEL-ILLUSTRATION | 第3巻 口絵2. |
| 033–034 | i-0028/29 | NOVEL-ILLUSTRATION | 第3巻 口絵3. |
| 035–036 | i-0030/31 | NOVEL-ILLUSTRATION | 第4巻 口絵1. |
| 037–038 | i-0032/33 | **ILLUSTRATION-VARIANT** | 第4巻 口絵2 **KEEP OUTなしVer.** Per comment, the published version was concealed with KEEP OUT tape. |
| 039–040 | i-0034/35 | NOVEL-ILLUSTRATION | 第4巻 口絵3. |
| 041–042 | i-0036/37 | NOVEL-ILLUSTRATION | 第5巻 口絵1. |
| 043–044 | i-0038/39 | NOVEL-ILLUSTRATION | 第5巻 口絵2. The number is assigned by the spread rule; the caption is truncated in the crop. |
| 045–046 | i-0040/41 | NOVEL-ILLUSTRATION | 第5巻 口絵3. Gon (「ゴンちゃん」). |
| 047–048 | i-0042/43 | NOVEL-ILLUSTRATION | 第6巻 口絵1. |
| 049–050 | i-0044/45 | NOVEL-ILLUSTRATION | 第6巻 口絵2. |
| 051–052 | i-0046/47 | NOVEL-ILLUSTRATION | 第6巻 口絵3. |
| 053–054 | i-0048/49 | NOVEL-ILLUSTRATION | 第7巻 口絵1. |
| 055–056 | i-0050/51 | NOVEL-ILLUSTRATION | 第7巻 口絵2. s056 has illegible blurred lettering inside the picture; it is not prose. |
| 057–058 | i-0052/53 | NOVEL-ILLUSTRATION | 第7巻 口絵3. |
| 059–060 | i-0054/55 | NOVEL-ILLUSTRATION | 第8巻 口絵1. |
| 061–062 | i-0056/57 | NOVEL-ILLUSTRATION | 第8巻 口絵2. |
| 063–064 | i-0058/59 | NOVEL-ILLUSTRATION | 第8巻 口絵3. |
| 065 | i-0060 | NOVEL-ILLUSTRATION | 第5–8巻 目次SDキャラクター. |
| 066 | i-0061 | SECTION-DIVIDER | 2敗目 Monochrome. Y, apparently from V1 挿絵1 (INF). |
| 067 | i-0062 | NOVEL-ILLUSTRATION | 第1巻 挿絵1–3 (full page viewed). |
| 068 | i-0063 | NOVEL-ILLUSTRATION | 第1巻 挿絵4–6†. |
| 069 | i-0064 | NOVEL-ILLUSTRATION | 第1巻 挿絵7–10†. |
| 070 | i-0065 | NOVEL-ILLUSTRATION | 第2巻 挿絵1–3†. |
| 071 | i-0066 | NOVEL-ILLUSTRATION | 第2巻 挿絵4–7†. |
| 072 | i-0067 | NOVEL-ILLUSTRATION | 第2巻 挿絵8–10†. |
| 073 | i-0068 | NOVEL-ILLUSTRATION | 第3巻 挿絵1–4†. |
| 074 | i-0069 | NOVEL-ILLUSTRATION | 第3巻 挿絵5–7†. |
| 075 | i-0070 | NOVEL-ILLUSTRATION | 第3巻 挿絵8–10 (挿絵8 read in a crop). |
| 076 | i-0071 | NOVEL-ILLUSTRATION | 第4巻 挿絵1–4†. |
| 077 | i-0072 | NOVEL-ILLUSTRATION | 第4巻 挿絵5–7†. |
| 078 | i-0073 | NOVEL-ILLUSTRATION | 第4巻 挿絵8–10 (挿絵10 read in a crop). |
| 079 | i-0074 | NOVEL-ILLUSTRATION | 第5巻 挿絵1–4†. |
| 080 | i-0075 | NOVEL-ILLUSTRATION | 第5巻 挿絵5–8†. |
| 081 | i-0076 | NOVEL-ILLUSTRATION | 第5巻 挿絵9–10 and 第6巻 挿絵1–2†. |
| 082 | i-0077 | NOVEL-ILLUSTRATION | 第6巻 挿絵3–6†. |
| 083 | i-0078 | NOVEL-ILLUSTRATION | 第6巻 挿絵7–10†. |
| 084 | i-0079 | NOVEL-ILLUSTRATION | 第7巻 挿絵1–4†. |
| 085 | i-0080 | NOVEL-ILLUSTRATION | 第7巻 挿絵5–7†. |
| 086 | i-0081 | NOVEL-ILLUSTRATION | 第7巻 挿絵8–10†. |
| 087 | i-0082 | NOVEL-ILLUSTRATION | 第8巻 挿絵1–3†. |
| 088 | i-0083 | NOVEL-ILLUSTRATION | 第8巻 挿絵4–7†. |
| 089 | i-0084 | NOVEL-ILLUSTRATION | 第8巻 挿絵8–10†. |
| 090 | i-0085 | SECTION-DIVIDER | 3敗目 Color Illustration. Yk, apparently cropped from s091 (INF). |
| 091 | i-0086 | NEW-ILLUSTRATION (non-novel: 特典) | 第1巻 特典イラスト1 and 2; 第2巻 特典イラスト. |
| 092 | i-0087 | NEW-ILLUSTRATION (特典) | 第3巻 and 第4巻 特典イラスト. |
| 093 | i-0088 | ANIME | アニメ化発表ビジュアル (Y, Yk, Km)†. |
| 094 | i-0089 | ANIME | TVアニメ第1–3話 放送記念イラスト. |
| 095 | i-0090 | ANIME | TVアニメ第4–6話 放送記念イラスト. |
| 096 | i-0091 | ANIME | TVアニメ第7話 and **第8話** 放送記念イラスト (full page viewed). |
| 097 | i-0092 | ANIME | TVアニメ第9話 (1, 2) and 第10話 放送記念イラスト. |
| 098 | i-0093 | ANIME | TVアニメ第11話 and 第12話 放送記念; TVアニメ 台本表紙イラスト. |
| 099 | i-0094 | ANIME | Blu-ray&DVD第1巻 完全生産限定特典; ２期制作決定記念†. |
| 100 | i-0095 | NEW-ILLUSTRATION (promo) | 『このライトノベルがすごい！2025』 第1位お祝い and 記念イラスト1–2†. |
| 101 | i-0096 | NEW-ILLUSTRATION (promo) | 第1, 第2 and 第3巻 発売記念イラスト; 落書き†. |
| 102 | i-0097 | NEW-ILLUSTRATION (promo/collab) | 落書き; のんほいパーク collab; 『この美術部には問題がある！』 collab†. |
| 103 | i-0098 | NEW-ILLUSTRATION (collab) | JR東海 2023年 and 2024年 コラボイラスト†. |
| 104 | i-0099 | NEW-ILLUSTRATION (collab, uncaptioned) | Full page viewed: no caption, one 差分 label. INF: continues s103's JR 2024 set (sashes). |
| 105 | i-0100 | NEW-ILLUSTRATION (collab) | 竹島水族館コラボイラスト†. |
| 106 | i-0101 | SECTION-DIVIDER | 4敗目 Design Works. Km. |
| 107 | i-0102 | DESIGN-SHEET | 温水和彦 (ラフ, 初期案). |
| 108 | i-0103 | DESIGN-SHEET | 八奈見杏菜 (冬服＆校章案, リボン色パターン, 初期案). |
| 109 | i-0104 | DESIGN-SHEET | 焼塩檸檬 (日焼けあとパターン, リボン色パターン, ラフ, 初期案). |
| 110 | i-0105 | DESIGN-SHEET | 小鞠知花 (初期案, 初期案並び, シルエット比較). |
| 111 | i-0106 | DESIGN-SHEET | 温水佳樹; 権藤アサミ. |
| 112 | i-0107 | DESIGN-SHEET | 白玉リコ; 月之木古都; 玉木慎太郎. |
| 113 | i-0108 | DESIGN-SHEET | 志喜屋夢子; 馬剃天愛星; 放虎原ひばり. |
| 114 | i-0109 | DESIGN-SHEET | 桜井弘人; 生徒会並び; 袴田草介＆姫宮華恋. |
| 115 | i-0110 | DESIGN-SHEET | 朝雲千早＆綾野光希 (with 檸檬＆光希 幼少期); 檸檬の祖母; 甘夏古奈美＆小抜小夜. |
| 116 | i-0111 | DESIGN-SHEET (roughs) | 第1, 第2 and 第3巻 カバーラフ†. |
| 117 | i-0112 | DESIGN-SHEET (roughs) | 第4 to 第7巻 カバーラフ†. |
| 118 | i-0113 | DESIGN-SHEET (roughs) | ＳＳＳ and 第8巻 カバーラフ; 第8巻 口絵ラフ; このラノ2025 ラフ†. |
| 119 | i-0114 | DESIGN-SHEET (roughs) + ANIME element | JR東海 2023 and アニメ化発表ビジュアル ラフ; Blu-ray&DVD第1巻 特典 (colour); JR 2024 ラフ†. |
| 120 | i-0115 | SECTION-DIVIDER | 5敗目 Special Talk. Kj-like figure (INF). |
| 121–124 | i-0116–0119 | CREATOR-TALK | 「SPECIAL TALK」: イラスト いみぎむる × 著者 雨森たきび. Interview with inset images. |
| 125 | i-zzza | COLOPHON | 2026年1月31日 初版第1刷発行; 小学館; ISBN978-4-09-199094-5. Illustrator message bubble; throne art. |

**Counts (126 pages).**

| Class | Pages | Notes |
|---|---|---|
| COVER | 5 | — |
| BLANK | 1 | — |
| FRONT | 1 | — |
| TOC | 1 | — |
| SECTION-DIVIDER | 5 | — |
| NOVEL-ILLUSTRATION | 76 | 9 covers, 2 目次SD pages, 42 colour 口絵 pages, 23 monochrome 挿絵 pages. |
| ILLUSTRATION-VARIANT | 4 | Whole pages. A further five 差分 insets appear on s009, s011, s016, s021 and s104. |
| NEW-ILLUSTRATION (non-novel) | 8 | — |
| ANIME | 7 | — |
| DESIGN-SHEET | 13 | — |
| CREATOR-TALK | 4 | — |
| COLOPHON | 1 | — |
| COMMENTARY, PROSE, MANGA (as primary class) | 0 | `IMIGIMURU COMMENT` boxes are secondary elements on many pages. |

**CA-CL-U11-S-018 — Qualifying-prose determination.** OBSERVATION. **No REF-ARTWORKS page contains narrative prose in the fiction's own voice.**
- The book's text consists of captions, illustrator comments, design-sheet labels and notes, TOC and divider titles, a creators' interview, and the colophon.
- The only qualifying companion prose is the separate BW-ARTWORKS short story, which I read in full (§§1–5).
- Residual risk: on pages seen only at thumbnail scale, a very small in-fiction text block cannot be strictly excluded, though none was visible.

**CA-CL-U11-S-019 — Source boundary.** OBSERVATION from captions.
- Novel content in the book spans 第1–8巻 and ＳＳＳ: covers, 口絵, 挿絵 and 目次SD.
- **No V8.5 cover, 口絵 or 挿絵 was found.** The art book adds no captioned novel image beyond the fact-sheet horizon.
- Non-novel art is dated by production events: TV anime episodes 1–12, the season-2 announcement, and このラノ2025.

**CA-CL-U11-S-020 — BW-ARTWORKS cover identity.** OBSERVATION; both images viewed.
- **Same artwork.** The BW-ARTWORKS cover is the same illustration as the lower image on RA:s096, captioned 「TVアニメ第8話　放送記念イラスト」, overlaid with the BOOK☆WALKER bonus title band.
- **Figures and identification basis.**
  - Red hair, black headband and choker: Hb (design sheet s113).
  - Black bun, puffed cheek and mole: Ti (matches the V8 cover, s016).
  - Blonde hair and pink cardigan: Sk (s113).
- **Relation to the prose.**
  - The trio matches the story's cast.
  - The image depicts no scene of the story: no camera, no N, and blazers worn although the prose states no season.
  - It is anime-promotional. Its evidential weight for the story's events is none.
- **BW colophon (s002 image).** 2026年1月26日 発行; 制作 株式会社ドワンゴ; 協力 小学館 ガガガ文庫編集部.

**CA-CL-U11-S-021 — Evidential weight of art-book images.** Method/EVALUATION.
1. **Captioned novel illustrations (76 pp.).** These are secondary witnesses of images already published in the novels, here stripped of their placement in the prose. They add nothing to the novel witnesses.
   - Cite the novel volume's placement instead.
   - Never substitute an art-book reproduction where it differs from the printed version.
2. **Variants: 湯気なし, KEEP OUTなし, 差分.** Per the captions and comments, these are not what the novels printed. Their weight for in-fiction claims is zero.
3. **特典, anime, promo and collab art (15 pp.).** These are out-of-continuity pieces. They carry no characterization weight. At most they record the publisher's marketing pairings, which are paratext.
4. **Design sheets.**
   - They support appearance facts only.
   - 初期案 and ラフ show rejected or preparatory states, with zero weight.
   - The labels 「檸檬の祖母」 and 「檸檬＆光希 幼少期」 show that such designs exist. Their in-fiction role and source medium (novel or anime) are UNRESOLVED.
5. **Motive.** Illustrations never establish private motive.

## 7. Directed-relationship notes and counterexamples (BW-ARTWORKS)

**CA-CL-U11-S-022 — N→Ti.**
- **Guarded and considerate.** 「どうにも気を遣う」 (p0007) and 「色々と難しい時期」 (p0058) are SELF_REPORT.
- **Casual register** toward her.
- **Teasing and deception about intent.** 「偶然」 (p0074, p0077) and the stare (p0084–0087).
- **Prompt plain apology** when she reproaches him privately: 「あ、ごめん。嫌だったよね」 (p0100), with the narration label 「素直に謝る」 (p0101). The apology is OBSERVATION; its sincerity is narrator presentation.
- **Explanations to keep open:**
  - romantic interest;
  - the awkwardness of an unanswered confession;
  - collegial friendship (the fact sheet's 友達 formula);
  - obligation.
- **Counterexample to "N avoids Ti":** he accepts her camera, follows her instructions and takes the extra shot.

**CA-CL-U11-S-023 — Ti→N.**
- **Delegation.** She hands him the camera: 「温水さんなら──」.
- **Assertive correction.** 「どこを見てるんですか?!」 (p0085).
- **Auditing.** She checks the focus of his photos (p0071, p0076) and demands another take (p0080).
- **Engineered privacy** for the closing line (p0096–0101).
- **Two states shown in one scene.** She is both flustered (p0025–0028) and in control at the close.
- **Romantic reading.** Compatible with the fact-sheet confession but not demonstrated here.
- **Rival readings:** a president handling a club head; a friend's retaliatory teasing; irritation phrased politely.

**CA-CL-U11-S-024 — Ti→Hb.**
- Reverent aesthetic admiration: 「放虎原先輩のあふれるオーラは、タイマーなどでは切り取れません」 (p0020), a SELF_REPORT.
- She brought the camera for the trio photo (per Hb, p0013).
- Counterpoint: her verdicts on N's photos are blunt, not deferential (p0046, p0053).

**CA-CL-U11-S-025 — Ti→Sk.**
- She sets explicit boundaries (p0020, p0033), worried partly about N watching (p0022).
- She still tolerates the contact as the scene continues (p0024).
- Assessment: boundary-setting mixed with affectionate tolerance.

**CA-CL-U11-S-026 — Sk→Ti.**
- **Physical affection as 「補給」** after 「久しぶり」 (p0021), with deferral 「残りは……後で……」 (p0031).
- **Mischief toward Ti's modesty** (p0057).
- **Address:** 天愛星ちゃん.
- **Possible explanations (not exclusive):** fondness; habitual teasing; Sk's own need, as the 補給 metaphor suggests.

**CA-CL-U11-S-027 — Hb→Ti, Hb→Sk, Hb→N.**
- **Hb→Ti:** 天愛星君; she sponsors the photo project (p0013).
- **Hb→Sk:** a chop and an order (p0029–0030), then indulgence 「うむ、それがいい」 (p0032).
- **Hb→N:** benevolent. She proposes his "sense" shot (p0052) and praises it (p0066). Her earlier defence is ambiguous (see S-014).

**CA-CL-U11-S-028 — N→Hb/Sk.**
- Admiration and nostalgia (p0003, p0034).
- A sexualised gaze at Sk, by his own report (p0062–0063).
- Counterexample: he refuses Sk's offer concerning Ti (p0058).
- Photo 2 is focused on Hb's face (p0076–0078). This is a narrated choice glossed only as 好きなもの; no further feeling is stated.

## 8. Diagnostic candidates

**CA-CL-U11-S-029.**
1. **D1 — Ti's name aloud vs in narration.** Spoken 馬剃さん (p0059) against narrated 天愛星さん. Watch for the first spoken 天愛星さん.
2. **D2 — Public/private scoping.** 「人前で」 / 「二人の時だけ」 (p0099, p0102). Watch whether later text treats Ti's remark as a joke, as permission, or as a boundary.
3. **D3 — Private acknowledgement of a pending answer.** 「プライベートな秘密」 (p0007) and 「色々と難しい時期」 (p0058) extend the fact-sheet pattern. Compare their frequency with public 友達 framing.
4. **D4 — Ti's idealist rhetoric.** 「瞬間」, 「気持ち」 (p0018, p0039) act as a stable trait marker. Here N co-opts it (p0073).
5. **D5 — Senior address set.** Hb→Ti 天愛星君, Sk→Ti 天愛星ちゃん, Hb self 我々, Hb→Sk 志喜屋. Usable for consistency checks.
6. **D6 — Sk's pattern.** 補給 contact plus 「……」-fragmented speech, with Ti's boundary response as the variable.
7. **D7 — Art-book source boundary.** Novel content ends at V8 and SSS. Variants and 差分 must never be cited as novel illustrations.
8. **D8 — Paratextual pairing.** The anime episode 8 art of Hb/Ti/Sk fronts a story about that trio. This shows publisher curation, not story content.

## 9. Quarantined creator statements — NOT EVIDENCE

The statements below were read incidentally while reading captions. They concern characters' feelings, meanings or evaluations, and they **must not** be used as evidence for characterization.
- 第6巻 cover (s014): 「勝ちヒロインの風格」.
- 第1巻 口絵1 (s019): Y 「はじめての口絵イラストからもう食べていたのかこの子は……」.
- 第1巻 口絵3 and 口絵4 (s020): 「笑顔がたどたどしい小鞠」; 「笑顔がまぶしい佳樹たん」.
- 第2巻 口絵1 (s023): 「温水くんを逃すまいとがっしりホールドしてるのがかわいい」.
- 第3巻 口絵2 (s031): 「馬剃さんに抱きつく志喜屋さん めちゃ可愛い」. The described content was checked against the image: Sk clings to Ti.
- 第5巻 口絵2 (s044): 「この佳樹はちょっと大人っぽく見えて…」.
- 第4巻 挿絵 (s077): 「濡れ志喜屋さん、イイ。『ぼっ』の馬剃さんも実に漫画的で素敵」.
- Monochrome (s067): 「体育倉庫の檸檬の謎のポーズ」.
- Special Talk pull-quotes (s122, s124), read at thumbnail scale only: 「いみぎさんの引き出しの多さに驚きました」; 「漫画のような挿絵にしたかったんです」. These are creators' views of illustration, not of the characters.

**Production and source-boundary facts used (paratext).**
- **First colour work and variants.** V1 cover was the first colour illustration and set the style direction; a ribbon-colour variant exists (s009). The bath 口絵 was printed with added steam (s027). The V4 口絵2 was printed concealed by KEEP OUT (s037).
- **V5 middle-school uniform (s013).** The white-base middle-school uniform was made brown; the illustrator originated the 「冬服は色が逆になる」 setting. This is a design-origin fact and does not establish a fiction fact.
- **Ribbon, swimsuit and tan lines.** Rico's brown/black ribbon colours were long reserved (s015). The commission specified a frilled swimsuit for Y, and the illustrator changed it. Yk's tan-line setting did not yet exist at V1 口絵 time (s021).
- **Schedule.** The SSS cover was produced almost simultaneously with V7 (s017).
- **Reference photographs.** The author photographed background references (s040); the author also prepared 竹島水族館 references (s047). The V5 口絵1 school view came from an editor's manga-reference photos (s041).
- **Commission briefs and drawing details.**
  - The V7 口絵3 commission read 「ドレスが脱げない八奈見」 (s058).
  - The V8 口絵1 rucksack was 「アニメからの逆輸入」 (s059).
  - The V8 口絵2 thigh mole was added at completion and is absent from the rough (s061).
- **SD figures and the V6 obi.** The 目次 SD figures for V5–V8 were drawn in a 「お祝いモード」 because the V6 obi announced the anime (s065).
- **Anime-period work.** Weekly 落書き illustrations were posted on X during broadcast (s095). The script-cover art was used for the final-episode script, and the cast signed it (s098).
- **Colophon (s125).** 「5年分のイラスト」.

## 10. Coverage and limitations

**Coverage.**
- **BW-ARTWORKS:** the whole text was read, and both images were viewed.
- **REF-ARTWORKS:** all 126 pages were classified from the 11 contact sheets. Four pages were viewed in full, and the colophon was viewed in a large crop.
- **Captions:** read from crops for most colour pages (s009–s065, s091–s098). Read only at thumbnail scale (†) for most monochrome pages and for s099–s119.

**Limitations.**
1. **Caption detection.** My caption-detection script failed on the blue-tinted monochrome captions. Monochrome volume attributions are therefore from thumbnails. They are reliable at volume level, and panel numbers are approximate.
2. **Spread pairing.** The 口絵 spread pairing is inferred from printed page numbers. For s043–s044 the caption number was cut off, so 口絵2 is assigned by elimination.
3. **Cover components.** The roles of s001–s004 (jacket front/back, inner cover, flap) are unresolved. For s001 and s002 I cannot tell whether the art is new to the book.
4. **Divider crops.** The sources I name for section-divider crops are visual inferences.
5. **Special Talk.** Not read. Any production facts it contains are uncaptured, by design, to limit exposure.
6. **Out of scope.** No vocal performance, no private motive from images, and no anime analysis.
7. **Independence.** The principal's record was not opened.
