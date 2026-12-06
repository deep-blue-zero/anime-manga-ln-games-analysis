---
title: "S-VOX-NOZOMI — Kasaki Nozomi: voice, conduct, ordinary life and play (source-first dossier)"
artifact_id: "S-VOX-NOZOMI"
artifact_type: macrp_specialist_finding_record
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "independent specialist (Dense configuration)"
subjects: [Kasaki Nozomi]
workstreams: [4 behavioral microanalysis, 5 ordinary life, 6 linguistic behavior, 7 humor and play]
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# S-VOX-NOZOMI — Kasaki Nozomi (傘木希美)

## 1. Receipt

- **Role.** Independent specialist (Dense configuration), participant S-VOX-NOZOMI, run HIBIKE-MACRP-2026-12-A. Workstreams 4, 5, 6 and 7. Subject: Kasaki Nozomi.
- **Context separation.** I worked in an independent subagent context. The principal did not give me its diagnosis. I did not read any other participant's file. I counted the entries in `findings/` once, to check that my own output path was free; I listed no names and opened nothing. I did not open `coordinator/`, `probes_custody/` or `drafts/`. In the working-plane `tools/` folder I did not open the coordinator's scripts (`extract_text.py`, `make_briefs_w1.py`). I did not run git.
- **Packets read.**
  - `packets/COMMON_PACKET.md`
  - `packets/S-VOX-NOZOMI.md`
  - `packets/AMENDMENT_A1.md`, received mid-task. See the bound statement below.
- **Method read first.** `00 Frameworks and Methods/HIBIKE_CHARACTER_MODELING_METHOD.md`.
- **Source inspected.** The working-plane text files `text/HIBIKE-VXX.txt`. I inspected them through my own viewers: `tools/S-VOX-NOZOMI_view.py` prints a paragraph range, and `tools/S-VOX-NOZOMI_windows.py` prints windows of ±2–3 paragraphs around every 希美/傘木 mention. In window mode, narration that does not mention her was cut to 60 characters, and dialogue to 160–220 characters.
- **Ranges actually read (approximate).**
  - **V02:**
    - S01 P0001-0050
    - S02 P0486-0560, P0722-0745, P0820-0850
    - S03 P0086-0232, P0500-0570, P0636-0648, P0684-0688
    - S04 P0008-0016, P0054-0104, P0188-0470, P0586-0612, P0700-0726
  - **V03:**
    - S02 P0354-0359, P0543-0545
    - S03 P0086-0130, P0734-0736
    - S04 P0295-0300, P0535-0538, P0552-0555, P1154-1162
  - **V04:** S10 P0001-0060; S11 P0096-0150.
  - **V07:** S01 P0246-0253, P0515-0526; S02 P0180-0190.
  - **V08:**
    - S01 P0001-0033
    - S02 P0288-0320
    - S03 P0810-0813
    - S04 P0160-0167, P0222-0236, P0333-0336, P0486-0570, P0846-0852
    - S05 P0001-0050
  - **V09:**
    - S01 P0001-0024
    - S02 P0078-0124, P0222-0232, P0365-0368
    - S03 P0038-0046, P0080-0088, P0124-0128, P0172-0245, P0280-0306, P0588-0725
    - S04 P0218-0395, P0420-0490, P0520-0526, P0550-0556, P0594-0630, P0655-0659, P0700-0875, P0995-0999, P1228-1325, P1404-1445
    - S05 P0159-0162, P0195-0198, P0290-0295
  - **V10:**
    - S01 P0001-0097
    - S10 P0001-0136
    - S12 P0630-0790, P0828-0840, P1060-1066
    - S13 P0001-0080
  - **V11:** S03 P0689-0692; S04 P0121-0124.
  - **V12:**
    - S02 P0325-0332, P0655-0740
    - S03 P1167-1170
    - S04 P0714-0730, P1172-1176
  - **V13:**
    - Mention windows over S02 P0001-1052, S03 P0001-0748 and S04 P0001-0828.
    - Full reads of S03 P0642-0691, S05 P0001-0032 and S06 P0001-0075.
    - The S02–S06 openings, P0001-0008.
  - **V14:** S07 P0001-0110.
  - **Not read:** V01, V05 and V06, which have no Nozomi mentions.
- **Amendment A1 bound (truthful statement).** A1 arrived after the source pass was essentially complete. A deterministic audit (`tools/S-VOX-NOZOMI_coverage.py`) counts the paragraphs my viewers displayed in any form, including the truncated window lines:

  | Volume | Share of paragraphs displayed |
  |---|---|
  | V02 | 30.7% |
  | V09 | 30.8% |
  | V10 | 20.9% |
  | V08 | 7.2% |
  | V04 | 5.3% |
  | V14 | 5.1% |
  | V12 | 3.6% |
  | V03 | 2.6% |
  | V07 | 1.9% |
  | V11 | 0.2% |
  | **V13** | **44–51%** |

  - The V13 range depends on whether the window radius is counted as 2 or 3.
  - **V13 exceeds the one-third bound** if displayed paragraphs count. Many of those V13 paragraphs were shown only as 60-character truncations of non-mention narration, so the share actually read in full is lower, but I did not measure it.
  - V02 and V09 sit at the bound.
  - After A1 I did not extend coverage in any volume. Later re-checks used a viewer mode that prints only paragraphs already displayed and suppresses all others. One baseline-cited V13 passage (S03 P0710-0718) therefore stays uninspected. See §6.
- **Mention coverage by window.** Every 希美/傘木 paragraph in V03, V04, V07, V08, V09, V10, V11, V12, V13 and V14 was displayed. In V02, 178 of 192 were displayed; 12 of the missing ones are in S02.
- **Order: source before baseline.** Every decisive source passage was inspected before I opened any baseline ledger or reading. Only the method file came first. After reading the baseline I re-checked specific claims against paragraphs I had already displayed.
- **Baseline material seen (read-only).**
  - `03 Longitudinal Ledgers/HIBIKE_VOICE_REGISTER_LEDGER.md`: front matter and all Nozomi rows and sections.
  - `HIBIKE_BEHAVIOR_GESTURE_LEDGER.md`: front matter and Nozomi rows.
  - `HIBIKE_CHARACTER_STATE_LEDGER.md`: entries NOZOMI@V02, @V08, @V09, @V10 and @V13_RETROSPECTIVE, plus Nozomi lines found by grep.
  - `HIBIKE_V08-V09_CHECKPOINT.md` §§7–8.
  - Grep lines only from `HIBIKE_RELATIONSHIP_STATE_LEDGER.md`, `HIBIKE_V1_CLAIM_REVISION_LEDGER.md`, `HIBIKE_V01-V03_CHECKPOINT.md` and `HIBIKE_MUSIC_PEDAGOGY_PERFORMANCE_LEDGER.md`.
  - `02 Sequential Readings`:
    - V02 reading: Nozomi lines, plus §5.4, §7.4 and the predictions.
    - V09 reading: all Nozomi lines.
    - V13 reading: §16 and §25.4.
    - Grep lines only from the V04, V07, V08, V10, V11 and V14 readings.
  - `04 Character Modeling`: grep counts only. There is no Nozomi monograph.
  - `07` locator indexes: mention counts by grep only.
  - `08 Audits and Manifests/HIBIKE_MACRP_2026-12-A/`: listed, and empty.
- **Draft/probe material.** None seen.
- **Instructions auto-loaded by my runtime.**
  - Workspace `AGENTS.md`: file placement and git boundaries.
  - The user's auto-memory index, on unrelated topics.
  - A system note that my final report goes through a hand-back tool.
  - The coordinator's A1 notice.
  - None of these bear on the analysis.
- **Latent knowledge statement.**
  - I recognized the work (*Sound! Euphonium*). I know that a film adaptation centred on the Mizore/Nozomi arc exists.
  - I did not use recalled details as evidence. Every claim below rests on the locators given.
  - Where my memory suggested a detail the text does not give, I deliberately left it unstated. The clearest case is the flavour of the shaved-ice syrup. The text gives only a clear syrup (V09/S03/P0621-0622).
- **Model/effort.** The runtime exposes the model as [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes] ([model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]). Effort is UNKNOWN.

## 2. Selection method

- **Rule.**
  1. I grepped 希美/傘木 in all volumes.
  2. For volumes with fewer than 60 mentions (V03, V04, V07, V08, V11, V12, V14), I read every mention with its surrounding context.
  3. In V02, V09 and V10, I read in full every scene in which Nozomi speaks or acts, as whole scenes with entry and exit context.
  4. In V13, where she is a principal and Natsuki is focal in S02–S05, I used mention windows across S02–S05. I read S06, which is focalized through Nozomi, in full. I read decisive scenes in full: the wing hypothetical, the churro scene and the banner day.
  5. I then built a heuristic attribution concordance (`tools/S-VOX-NOZOMI_concordance.py`). It produced 356 candidate lines, many of them false positives.
  6. From those candidates I verified a **sample of 150 Nozomi utterance-paragraphs** by context (`tools/S-VOX-NOZOMI_count.py check`). That sample is the base for the counts. Paragraphs that re-present an earlier scene are flagged and excluded.
  7. I also ran one corpus-wide deterministic scan of わたし/私/うち in bracketed speech. I hand-checked the attribution of all 35 V02 paragraphs that contain わたし.
- **Outside baseline citations.** Nearly all ordinary-life material falls outside them: food, clothing, money, family custom and leisure. So do these:
  - V12/S02, which has no Nozomi lines in any baseline reading or ledger.
  - The V13/S04–S05 banner, Reticle-event and after-party scenes.
  - The V02/S03 address sequence.
  - The corpus first-person distribution.
- **What this selection cannot show.**
  - Passages that refer to her only by pronoun or role and lie outside the ±2 windows.
  - V13 narration that was truncated.
  - Lines whose attribution I could not settle. These were left out of the counts.
  - An exhaustive concordance. The counts are sample counts, except the わたし scan.
  - Anything in V01, V05 or V06, which correctly contain no Nozomi.

## 3. Findings

### 3.0 Focalizer and state key (applies to every citation below unless marked)

- **Focalizer by section:**
  - Kumiko: V02/S02–S04; V03; V04/S11; V07/S01; V08/S02–S04; V09/S02–S05; V10/S12; V11; V12.
  - Mizore: V02/S01 (middle school, MS3, Nozomi as new captain); V04/S10; V08/S01; V08/S05.
  - **Nozomi:** V09/S01; V10/S01; **V10/S10**; V13/S06.
  - Natsuki: V13/S02–S05; V14/S07.
- **Nozomi's states:**
  - MS3 = middle-school third year
  - HS1 = high-school first year (V13 retrospective scenes)
  - Y2 = second year (V02–V04)
  - Y3 = third year in active band (V08–V09)
  - Y3ret = retired or graduating third year (V10, V13)
  - Uni1 = university first year (V12/S02, V14/S07)

### 3.1 Linguistic behavior (workstream 6)

#### 3.1.1 First-person reference — a volume-block marker, not a developmental line

| Evidence | Finding | Status |
|---|---|---|
| Corpus scan of bracketed speech. V02: わたし 44, 私 77, うち 102. V03: わたし 2. V04: 1. V07–V12: わたし 0 in every volume. | **Every one of the 44 V02 わたし tokens is Nozomi's**: 35 paragraphs, each attribution checked. The V03 pair (V03/S03/P0095) and the V04 token (V04/S11/P0126) are also hers. Corpus-wide, 50 わたし tokens appear in speech: 47 are original Nozomi lines, 1 is a V13 re-presentation of a V02 Nozomi line (V13/S03/P0294), and 2 occur in sections where she does not appear. | DIRECT [A] (orthographic fact); deterministic |
| Sample counts (150 paragraphs; re-presentations excluded). Y2: わたし 37, わたしら 8, うち 3, うちら 4, 私 1. Y3: うち 31, うちら 4, 私 2, わたし 0. Y3ret: うち 8, うちら 1, 私 1. Uni1: 私 4, うち 1. HS1 (V13): うち 2, うちら 3. MS3 (V02/S01): わたし 1, わたしら 1. | Hiragana わたし is **her V02–V04 signature**, distinct from Kumiko and Mizore (私) and from Yuuko and Natsuki (うち). From V08 on she uses うち. In university, 私 predominates. | DIRECT [A] counts; ANALYTICAL [D] |
| MS3 in V02/S01/P0021 and P0027 (わたし, わたしら; Mizore focal) versus HS1 in V13/S02/P0306, P0349 and P0374 (うち, うちら; Natsuki focal). The same period of her life is voiced differently by different volumes. | The form tracks the **volume block** (publication and focal-volume convention), not story time. Modeling わたし→うち as maturation would be a backport error. | ANALYTICAL [D]; rival reading in §5 |
| 私 within the うち era: V09/S04/P1282 (言い出したのは私), P1306 (私も、みぞれの…), V10/S12/P0707 (「私も」 as she signs her name). | In Y3, 私 appears at **emotionally loaded or formal-commitment points**. The sharpest case is P1306: her preceding turns P1299 and P1303 use うち, and the switch to 私 lands on the asymmetric reply to Mizore's 大好き. | DIRECT [A]; the function is HYPOTHESIS |
| Other exceptions: 私 to Asuka in the V02 plea (V02/S02/P0536, 私、部活に戻りたいんです); うち to Kumiko in a confiding aside (V02/S02/P0828, このことは秘密にしておいてな); うちら to Kumiko (V03/S03/P0101); in Uni1, うち once (V12/S02/P0676). | V02 exceptions are register-conditioned: 私 for the formal petition, うち for the confidential aside. This is a weak, small-n signal. | DIRECT [A]; small n |

#### 3.1.2 Address forms by addressee

| Addressee | Forms (locator) | Notes |
|---|---|---|
| Kumiko, as a stranger and then acquaintance (Y2) | 「ユーフォの子」 when first seeing her (V02/S02/P0823). Second-person **自分** (V02/S03/P0098 自分さ; P0108; P0187). **アンタ** (P0113, P0151). | Within a single conversation (V02/S03) she moves from 自分 and アンタ to **久美子ちゃん** (P0215, 気持ちだけでも…久美子ちゃん). 久美子ちゃん is stable from then on (V03/S03; V04/S11/P0116; V08–V09). |
| Asuka (senior) | あすか先輩 or 先輩, with full です/ます and insistent requests: V02/S02/P0544, P0551 (許可が欲しいんです); P0725 (…やないですか); P0732; P0734. | Polite morphology carries Kansai negation (くれへんやないですか). The politeness is **upward and strategic**: it is a petition register, not distance. |
| Niiyama (adult instructor) | 「窮屈そう、ですか」 (V09/S04/P0375), followed by visible dissent (P0376). | The polite form encloses challenge, and the narration notes she does not hide her antagonism. Taki: no direct address in my sample (gap). |
| Peers (Mizore, Yuuko, Natsuki) | Bare given names throughout. アンタら to the Yuuko–Natsuki pair (V12/S02/P0687). | No honorifics to peers in any state. |
| Group or public | New-member flute introduction: うち plus です/ます (V08/S02/P0297, うちがいま手に持っている楽器). | A public-speaking register that keeps casual うち inside polite morphology. |
| Juniors other than Kumiko | Not established in my sample. | Gap. |

#### 3.1.3 Sentence-final forms, and Kansai versus standard

- **Counts per 1,000 characters of her speech, by state** (`S-VOX-NOZOMI_count.py count`):

  | State | Characters | ねん | へん/ひん | やん | やろ | でしょ | だよ/だし/だね | ほんま | 本当 |
  |---|---|---|---|---|---|---|---|---|---|
  | Y2 | 4,538 | 3.5 | 4.6 | 2.4 | 0.9 | 0.2 | — | — | — |
  | Y3 | 2,161 | 3.7 | 2.3 | 2.3 | 1.4 | 0 | — | 2.8 | — |
  | Y3ret | 964 | 0 | 3.1 | 2.1 | 2.1 | **6.2** | 2.1 | — | — |
  | Uni1 | 187 | — | — | 10.7 | — | — | 5.3 | 5.3 | 10.7 |

  - The Uni1 sample is tiny. Its standard 本当 appears twice (V12/S02/P0663; V14/S07/P0094), against ほんま once.
  - The single Y2 でしょ is inside her reconstruction of an old remark (V02/S03/P0168, 声かける必要ないでしょ).
- **Standard forms cluster in Y3ret reassurance and argument with Natsuki and Yuuko.** Examples:
  - V10/S10/P0127 (でしょ, なんだかんだ大丈夫だよ)
  - P0135 (多分大丈夫だろうなって)
  - P0012 and P0029 (ひねくれすぎでしょ)
  - V10/S12/P0676 (ちゃんと自分で断るでしょ)
  - V13/S02/P1005 (五人でしょ, わけにはいかないって)
  - V10/S10/P0010 and V12/S02/P0669 (explanatory sentence-final の)
  - V10/S10/P0097 (いっぱいいたよ)
- **Status.** DIRECT [A] for the forms. That reassurance shifts her register toward standard is ANALYTICAL [D] and CANDIDATE.
- **Kansai remains the base throughout.** Markers include:
  - ねん, へん, やん, やろ, ちゃう, しゃあない (V02/S02/P0494), めっちゃ, ほんま
  - the honorific はる (V02/S04/P0198, 帰ってはったから)
  - あかん-family negation
- **Caution.** The 本当/ほんま and でしょ/やろ alternations sit side by side within single scenes. This is code-mixing, not a register switch.

#### 3.1.4 Turn shape and rhetorical habits

- **Long, fast monologue when the grievance is her own.** V02/S03/P0130-0200 is the old-club history. It accelerates into rapid questions (P0193, 悔しいって思うのはおかしいことや思う？) and ends in tears (P0192-0196). V09/S04/P0806-0814 is her confession to Kumiko. The narration marks speed (一気に…まくし立て, V02/S02/P0543; V02/S03/P0192).
- **Returning a question when pressed about herself.**
  - V09/S04/P0446 (間に合うと思う?), which the narration labels 質問に質問で返され.
  - V10/S12/P0681 (逆に、優子は思わんの？), again marked 問いに問いを返され.
  - V13/S02 P0676, P0681 and P0713, where she is pressed by Natsuki in the HS1 quitting scene.
- **Requesting a verdict on herself.** 引く？ (V09/S04/P0469); 軽蔑する？ (P0475); わたし、なんかおかしいこと言ってる? (V02/S03/P0200); わたし、やばいことやってへん? (V02/S04/P0378).
- **Self-correction mid-turn.** やっぱ嘘やわ (V09/S04/P0467) takes back the money excuse inside the same turn.
- **Doubled reassurance formulas.** わかったわかった (V02/S02/P0494); いいのいいの (V09/S03/P0625); まあまあ, which can triple to まぁまぁまぁ (V13/S02/P0097).

#### 3.1.5 Speech acts: refusal, request, evasion, apology, thanks

| Act | Pattern | Locators |
|---|---|---|
| **Refusal of offered goods or help** | A gratitude-framed decline formula, 気持ちだけ(で/でも)うれしいわ. Also flat refusal backed by a self-statement. | Kumiko's offer: V02/S03/P0215. Mizore's food offer: V04/S11/P0126 (わたしはこれで充分). Mizore is visibly disappointed (P0128). Yuuko's barrette: V12/S02/P0726-0729 (これがいまの私だしね), where the narration says she pulls her hand back with clear intent. Natsuki's offer to carry her bag: V13/S04/P0151-0155 (いらんいらん). Natsuki's narration says she never hands Natsuki her luggage. |
| **Refusal of a role** | Gives a structural reason, then offers a substitute contribution. | Reticle: 五人でしょ, so she volunteers as staff (V13/S02/P1002-1007). Vocals: declines (V13/S04/P0220). Yuuko's guitar invitations: refused repeatedly, as reported in Natsuki's narration (V13/S02/P0990). |
| **Request** | Direct, casual, with no hedging to peers. Petitionary です/ます upward. | 歌ってよ (V13/S04/P0279). ひと口ちょうだい (V14/S07/P0108). Asuka petition: V02/S02/P0544-0551, P0725-0734. |
| **Evasion** | Turning the question back. Pivoting from person to instrument. Withholding a thought (see 3.1.7). | V09/S04/P0446; V10/S12/P0681. Pivot: V02/S04/P0387 (みぞれのオーボエの音); V09/S04/P1306. |
| **Apology** | Quick, light, often attached to a reframe. Narrated as unequal in heat to the injury (V02/S04/P0375). | ごめん、アホなこと聞いた (V02/S01/P0019). ごめんな、長話に付き合わせて (V02/S03/P0218). ごめんな…勘違いさせちゃって (V02/S04/P0374). ゴメンゴメン with hands rubbed together (V08/S04/P0512). ごめんな。損な役回りさせて (V09/S04/P0837). |
| **Thanks** | Short; Kansai な-tagged with peers. | ありがとな (V02/S02/P0506). ありがとう with eyes closed (V13/S02/P0729). 感謝してるよ (V13/S04/P0237). |
| **Receiving thanks or praise** | **Deflection.** | うちはなんもしてへんって (V09/S04/P1299). 感謝されるようなことしてないよ, むしろ…怒っていい (P1282). Counter-case, a light compliment taken on board: ありがとう、よう言われるわ (V13/S06/P0072, joking). |

#### 3.1.6 Written voice

- **Questionnaire.** V07/S01/P0250, Kumiko focal: her concert questionnaire requests two specific concert-band works (アルメニアンダンス・パート１ and カンタベリー・コラール). Mizore later tells Kumiko she included them because Nozomi wanted to play them (P0520, P0522). The questionnaire reveals preference only, not style.
- **Group chat.** V14/S07/P0025-0042, Natsuki focal:
  - Rapid, exclamation-heavy Kansai messages (旅行ええやん！ 行く行く！).
  - The internet laugh marker 笑 (はいはい笑).
  - A practical budget caveat (金欠…キツイかも, P0032).
  - Concrete destination and food suggestions: Nanki-Shirahama, 海鮮丼, onsen (P0035-0042).
  - She answers almost instantly (P0031).
- **SNS organizer message.** V13/S04/P0113: a terse, notice-style message (…駅前にて集合…). It is a formal written register, unlike her speech. One occurrence.
- **Yearbook self-description**, reported in conversation: ポジティブ器用貧乏 (V13/S04/P0269).

#### 3.1.7 Thought–speech gap (Nozomi-focal scenes only)

- **V09/S01/P0015.** The narration states outright that she does **not** say the thought that her solo matters because it is a flute solo (…とは希美は口に出さない). What she says aloud at P0016 is the warmer うちさ、みぞれと一緒にソロ吹けてうれしい…. DIRECT [A].
- **V09/S01, other paragraphs:**
  - P0004: Mizore's gaze gives her a vague aversion behind a cheerful exterior.
  - P0009: the thought 居場所がある when she sees her own seat and bag.
  - P0012: her certainty that she can support Mizore.
  - P0017: irritated by reflected light, she yanks the curtain. This is an affect-to-object discharge.
- **V10/S01:**
  - P0039: an involuntary inner denial when Natsuki suggests Mizore could go pro.
  - P0058: put out that Yuuko has become Mizore's "guardian".
  - P0084: invents a photo pretext out of guilt.
- **V10/S10/P0035**, a decisive thought paragraph:
  - She recalls Yuuko as an ideal president.
  - She finds 憧れ the wrong word because they are too close.
  - She finds うらやましい something her heart is "too soft" to admit.
  - She notes that bad-mouthing others is easier than facing herself.
  - She wishes not to look away from her own ugly parts.
  - Aloud in the same scene she only teases Natsuki about liking Yuuko (P0031).
- **V13/S06/P0049.** She notices the carousel music has no flute.

#### 3.1.8 Near-miss traps (source-contrasted)

| Plausible-but-wrong generation | Why wrong (contrast) |
|---|---|
| Nozomi says わたし in V08–V13 scenes, or うち as her default in V02 | わたし: 44/44 in V02, 0 in V08–V12. うち: dominant from V08 on, and also in V13's HS1 and MS3 scenes. |
| 「私もみぞれのこと大好き」, or any symmetric verbal tenderness toward Mizore | She pivots to the instrument (V09/S04/P1306; V02/S04/P0387) or bounds the claim (嫌いじゃない。それだけはほんま, V09/S04/P0819). |
| Dense Kansai (ねん/へん stacking) in Y3ret pep talks to Natsuki or Yuuko | Those turns shift to でしょ and だよ (V10/S10/P0127, P0135; V10/S12/P0676). Y3ret ねん rate is 0 in the sample. |
| Keigo to Kumiko, or 黄前さん | 自分 and アンタ, then 久美子ちゃん (V02/S03). Keigo is reserved for Asuka and public settings. |
| Gladly accepting a gift, help or a carried bag | Decline formula, or いらんいらん (3.1.5). **Counter-trap:** she is not a blanket refuser. She asks for a taste of Mizore's drink (V14/S07/P0108) and eats the churro when Natsuki urges her (V13/S03/P0672-0682). |
| Accepting thanks graciously and at length | She deflects (V09/S04/P1282, P1299). |
| Naming the shaved-ice flavour, or saying she loves it | Clear syrup; she chose it because she had never tried it, then judged it too sweet (V09/S03/P0622, P0704). |
| "Loves sweets" in general | Her favourite is a less-sweet cream (甘さ控えめ, V10/S10/P0001). Both excess-sweet reactions are negative (V09/S03/P0704; V10/S10/P0124). |
| Waiting patiently, idling | じーっとここで待ってるの、落ち着かん (V09/S03/P0625). Natsuki: she dislikes boredom and packs schedules (V13/S02/P0186). |
| Picking up guitar or vocals, or joining a friend's band as performer | Refuses each (V13/S02/P0990, P1002-1007; V13/S04/P0220). |
| A stoic, dry-eyed Nozomi | Tearful since middle school (V13/S04/P0490, Natsuki). Cries at V02/S03/P0192-0196, V09/S04/P0733 and P0779, and V13/S02/P0709. |
| Always bright, unreadable mask | A blank face in suppressed anger (V13/S02/P0601). A flat, bland voice (V09/S04/P1309). Failed smiles (V09/S03/P0641; V09/S04/P0448). |
| Romance anecdotes | だって、それどころじゃなかったし (V13/S03/P0055). No romance history is given. |
| University Nozomi always wears her hair down | Hair down at V12/S02/P0665, but she re-ties it from a hair tie on her wrist in the university summer (V14/S07/P0077). |

### 3.2 Humor and play (workstream 7)

- **She is mainly an initiator, and the dominant target is the Natsuki–Yuuko pair.** Distinct occurrences across four states:
  - ほんま好きよな (V10/S10/P0031)
  - アンタら二人が仲いいのはわかった (V12/S02/P0687)
  - In reply to 意地悪言う: ほんまのことやん (P0690)
  - 優子となら空を飛べるタイプやな (V13/S03/P0701)
  - さすが副部長 (P0708)
  - Teasing Yuuko about old-president thoroughness (V14/S07/P0083)
  - The Yuuko–Natsuki team-up quips (V13/S02/P1045)

  OBSERVED. Recovery: only the V14 instance is in the baseline.
- **Pranks and physical play.** Kumiko is the recipient in every case:
  - A cold bottle pressed on Kumiko (V02/S03/P0092).
  - A slap on Kumiko's calf for a mosquito that is not there, used to break her mood (V09/S04/P0437-0440).
  - Steering Kumiko by the back (V09/S03/P0610-0612).
- **Mock politeness and self-mockery.**
  - The parental refusal quoted as ありませーん, then バイト頑張りますよ (V10/S01/P0019-0021).
  - うち、なんかほんまアホみたいやな (V09/S04/P0806). Here self-mockery opens a painful confession; it is not lightness.
- **Embarrassment and repair.**
  - 「うわ、地獄耳」 with a comic hand over her mouth when Natsuki overhears (V08/S04/P0516-0517).
  - 「あは、バレたか」 when Natsuki sees through her recruiting (V13/S02/P0364).
  - 「バレたか」 again in V13/S04/P0210.
  - Repair is fast and comic. No defensiveness is shown.
- **Receiving teasing or affection.**
  - Answers 「希美ってばすぐ意地悪言う」 with a counter-tease (V12/S02/P0689-0690).
  - Laughs カラカラ when Natsuki elbows her (V13/S04/P0803).
  - Answers Natsuki's うちも好きやで, そういう希美 with そんなん、最初から知ってる (V13/S04/P0273-0275), then laughs くふくふ (P0278).
  - Light, peer-level affection is accepted with confident play. Heavy, asymmetric affection is deflected (§4 M1).
- **Misfires.**
  - Reads the Natsuki–Mizore "W" pose as a secret-society code and imitates it (V13/S04/P0811). Natsuki calls the guess トンチンカン.
  - The light framing misreads Mizore's seriousness (V08/S01/P0025 うちらに似てるよね; the baseline already holds this).
- **Bounded jokes.** The bungee offer is retracted as 冗談やん (V13/S03/P0704-0706). The childhood dream of marrying a lion is told to Kumiko as self-deprecating colour (V09/S03/P0669).
- **With Mizore**, play is rare. Exceptions:
  - The "proud" tease after どういたしまして？ (V09/S04/P1291)
  - The tug on Mizore's sleeve and 見て、海！ (V14/S07/P0094-0095)

### 3.3 Ordinary life (workstream 5)

#### 3.3.1 Observations

Each item gives the locator, the speaker or persona, the audience, and whether the choice was voluntary, accommodating or imposed.

- **Food and drink**
  - Drinks from her own plastic bottle while talking (V02/S03/P0155).
  - Café outing with crepes; declines Mizore's offer to share (V04/S11/P0117-0126).
  - Shaved ice: picked because she had never tried it (V09/S03/P0622). Eats the cherry (P0626). Judges it a bit too sweet for her (P0704). Voluntary, novelty-driven.
  - Watermelon eaten down to the green, seeds spat out (V09/S04/P0440, P0456). Manner only.
  - Family Christmas cake from the same shop every year; the less-sweet cream is narrated as her own favourite (V10/S10/P0001). Nozomi focal: an explicit preference.
  - Walnut-vanilla galette with caramel; the melted ice cream is cloying. She finishes it in one bite before answering Natsuki (V10/S10/P0043, P0086, P0124).
  - Skips tea because her pocket money is short (P0046). Imposed by budget.
  - Jumbo parfait eaten from her side (V13/S03/P0019). Chokes on an orange at talk of Mizore having a boyfriend (P0041).
  - Churro: barely touched, then eaten at Natsuki's urging after Mizore declines it (V13/S03/P0650, P0672-0682). Accommodation.
  - Buys green tea without hesitation (P0707). Voluntary, one occurrence.
  - Squashes a hamburger in its wrapper: このほうが食べやすいねん. Self-reported practice, and Yuuko is aghast (V13/S05/P0003).
  - Proposes 海鮮丼 for the trip (V14/S07/P0040). Wants to taste Mizore's jabara drink (P0108). Voluntary, novelty-driven.
- **Clothing and self-presentation**
  - Ponytail as her signature:
    - V02/S02/P0502; V08/S02/P0293.
    - V13/S02/P0061, where Natsuki says it has been unchanged since middle school.
    - Flicks or plays with the ponytail tip (V13/S02/P0276, P0633; V10/S12/P0697).
    - Hair down at Kansai (V02/S04/P0590).
  - Morning mirror routine with a red hair tie and a smile at herself (V09/S01/P0001; V10/S01/P0002). Nozomi focal, two mornings.
  - Hair tie kept on her wrist and re-tied (V09/S04/P0448; V14/S07/P0077).
  - School bag with a big brand logo and a vivid pass case (V02/S02/P0499), in Kumiko's perception.
  - Swimwear, all voluntary:
    - Dark purple swimsuit with pareo (V02/S03/P0148).
    - Deep-pink bikini with a metal bracelet and light-blue toenails (V09/S03/P0592, P0701).
    - Says she might buy a new swimsuit (P0194).
  - Wristwatch (V02/S03/P0216).
  - Always loafers, per Natsuki (V13/S02/P0101). Black sneakers on banner day (V13/S04/P0245).
  - Navy stand-collar coat and graceful walk (V13/S03/P0671). Down jacket and big rucksack (V13/S04/P0150).
  - Matching black bow-tie blouse and high-waist trousers with Mizore at the Reticle event, possibly chosen by 菫 (V13/S04/P0777). Natsuki speculates about the choice, so its source is UNKNOWN.
  - University:
    - Hair down, glossy black dress and pumps. Kumiko perceives a resemblance to Niiyama (V12/S02/P0665-0666, P0721).
    - Declines a barrette (P0726-0729).
- **Instrument**
  - Her own silver flute, bought by her parents because at 南中 serious players needed a personal instrument (V02/S02/P0840).
  - 白銀のフルート (V09/S04/P0657).
  - Yuuko remarks that Nozomi owned her flute (V13/S04/P0328).
  - Flute trivia in the public introduction (V08/S02/P0297).
- **Money**
  - Lives with her parents; told there is no money for lodging; would take a part-time job to live alone (V10/S01/P0019-0021).
  - Pocket money short (V10/S10/P0046). 金欠 (V14/S07/P0032).
  - Private music-college costs raised, then admitted not to be the real reason (V09/S04/P0461-0467).
  - Nevertheless offers to pay for the banner fabric (V13/S03/P0740) and supplies all the materials (V13/S04/P0172).
  - Orchestra club plus a part-time job at university (V14/S07/P0061).
- **Study and future**
  - Cram school, per Shuuichi (V09/S03/P0285-0287).
  - Several open campuses (P0084-0086).
  - April career form left blank (V09/S04/P0812).
  - No private lessons (P0444).
  - University chosen by 学力と通学時間 (V13/S03/P0025).
  - Same university as Natsuki and Yuuko (V10/S12/P0650; V11/S04/P0123).
  - Planned to join an orchestra circle (V10/S10/P0066; V13/S03/P0030) and did (V12/S02/P0676).
  - No driving licence yet (V14/S07/P0061).
- **Leisure and social**
  - Earlier played in an adult community band (社会人楽団; V10/S10/P0096-0097). After the mass quitting she did not follow the others into light-music club, though invited (V02/S03/P0154).
  - Says she likes everyone making a racket together (みんなでワイワイ…好き; V09/S03/P0235).
  - Likes Christmas brightness (V10/S10/P0003, focal).
  - Likes illuminations, said to Natsuki in two distinct scenes (V10/S10/P0027; V13/S06/P0032).
  - Wants to ride a camel (V13/S06/P0044).
  - Plans the amusement park (V13/S03/P0381-0382).
  - Suggests buying music by digital download (V13/S02/P0134).
  - Accepts the reunion-organizer role (V13/S04/P0256).
  - Initiates and organizes banner day (V13/S04/P0113-0178). Knows the paint is water-based (P0165). Paints barefoot (P0178). Cleans up tidily (P0293).
- **Domestic**
  - Her family celebrates on Christmas Eve. She explains the custom to Natsuki with よそはよそ、うちはうち (V10/S10/P0010-0014).
  - Her parents attend graduation (V13/S04/P0473; Natsuki's speculation about their emotions).

#### 3.3.2 Preference table

| Domain | Item | Category | Basis |
|---|---|---|---|
| Food | Less-sweet whipped cream | EXPLICIT_PREFERENCE | V10/S10/P0001 (focal narration: 好物) |
| Food | Excess sweetness | EXPLICIT (aversion) | V09/S03/P0704 (self-report); V10/S10/P0124 (focal perception). 2 occurrences. |
| Food | Trying unfamiliar items | SITUATIONAL_CHOICE ×2 (candidate REPEATED) | Shaved ice "never tried" (V09/S03/P0622); jabara "rare" (V14/S07/P0108) |
| Food | Shaved-ice flavour; favourite dish | UNKNOWN | Opportunity: the flavour is withheld (clear syrup) |
| Drink | Green tea | SITUATIONAL_CHOICE | V13/S03/P0707 (迷いなく; one occurrence) |
| Food | Squashing burgers before eating | SITUATIONAL_CHOICE with self-reported habit | V13/S05/P0003 |
| Food | Churro | ACCOMMODATION | V13/S03/P0672-0682 |
| Self-presentation | Ponytail | REPEATED_VOLUNTARY_CHOICE (MS–Y3) | V02/S02/P0502; V08/S02/P0293; V13/S02/P0061. Changed in university: V12/S02/P0665, P0729. |
| Self-presentation | Red hair tie and mirror smile | REPEATED_VOLUNTARY_CHOICE | V09/S01/P0001; V10/S01/P0002 |
| Clothing | Loafers | SOURCE_ATTRIBUTED habit | V13/S02/P0101 (Natsuki) |
| Clothing | Matching event outfit | UNKNOWN (possibly IMPOSED or ACCOMMODATION) | V13/S04/P0777 |
| Leisure | Group noise and activity | EXPLICIT_PREFERENCE | V09/S03/P0235 |
| Leisure | Illuminations | EXPLICIT_PREFERENCE ×2 | V10/S10/P0027; V13/S06/P0032 |
| Leisure | Christmas atmosphere | EXPLICIT_PREFERENCE | V10/S10/P0003 |
| Leisure | Camel ride | EXPLICIT_PREFERENCE (wish, one) | V13/S06/P0044 |
| Leisure | Idle waiting | EXPLICIT (aversion) | V09/S03/P0625; Natsuki's report at V13/S02/P0186 |
| Social | Widening invitations | REPEATED_VOLUNTARY_CHOICE | V08/S04/P0555-0564; V09/S03/P0190ff; V10/S12/P0670-0673 |
| Social | Organizer or initiator roles | REPEATED_VOLUNTARY_CHOICE | V13/S02/P0360-0374; V13/S04/P0113, P0172, P0256; V10/S12/P0670 |
| Music | Flute (own instrument); orchestra circle at university | REPEATED_VOLUNTARY_CHOICE | V02/S02/P0840; V12/S02/P0676; V14/S07/P0061 |
| Music | Specific band works | EXPLICIT_PREFERENCE (written) | V07/S01/P0250; the *Liz* piece: うち、この曲めっちゃ好き (V09/S01/P0023) |
| Music | Guitar, vocals, joining another band as performer | Evidence-backed refusal (aversion or decline) | V13/S02/P0990, P1002-1007; V13/S04/P0220 |
| Help | Being carried for, gifted, thanked | Repeated decline (evidence-backed limitation) | 3.1.5 |
| Money | Spends on group projects despite a tight personal budget | SITUATIONAL ×2 (candidate) | V13/S03/P0740; V13/S04/P0172 versus V10/S10/P0046 and V14/S07/P0032 |
| Romance | — | UNKNOWN | Opportunity: V13/S03/P0055 deflects |

### 3.4 Behavioral microanalysis (workstream 4)

- **Grip under suppressed affect** (recurrent; see §4 M2):
  - Squeezes her plastic bottle as the grievance rises (V02/S03/P0129, P0190).
  - Drops, then crumples, a rag at the Ririka pool expansion (V09/S03/P0199, P0241).
  - Clutches her own wrist (V09/S04/P1258).
  - Crushes her own bangs (P0476).
  - Grips a paper-bag handle as Natsuki disparages illuminations she likes (V10/S10/P0026).
  - Clenches her fingertips recalling the MS3 contest (V13/S02/P0331, Natsuki focal).
- **Shrugs** are her default response to a social oddity: V02/S02/P0502, P0533; V02/S03/P0135, P0153, P0186; V09/S04/P1295; V12/S02/P0668.
- **Touch** (who initiates, by person):
  - **Kumiko** (Nozomi initiates): shoulder taps (V02/S02/P0499; V08/S04/P0506); hanging on her from behind (V03/S03/P0123); the mosquito slap (V09/S04/P0437-0440); steering her (V09/S03/P0610-0612); grabbing her arm (V09/S04/P0832); patting her head (P0836). When Kumiko grabs *her* arm, she brushes it off and leaves (P0483-0484).
  - **Mizore**, caretaking: head pat (V02/S04/P0596); stroking her back (V13/S03/P0009); sleeve tug (V14/S07/P0095).
  - **Mizore**, boundary: pushing her shoulder back (V09/S04/P0849, P1307).
  - **Mizore's 大好きのハグ**: Mizore opens her arms and names the ritual. Nozomi recalls it as nostalgic (懐かしいな、それ, P1296), leaps into the arms (P1297), stiffens at 大好き (P1305) and ends the hug (P1307).
  - **Natsuki**: elbow on Natsuki's shoulder (V10/S12/P0775); grabs her arm (V13/S02/P1022). She receives Natsuki's elbow nudge (V13/S04/P0803), shoulder slap (V12/S02/P0690) and back pat (V13/S02/P0727).
  - **Yuuko**: gives motion-sick Yuuko her lap as a pillow (V13/S03/P0427).
- **Posture, face and gesture**
  - Sits on desks with her legs swinging (V08/S04/P0506, P0553). Leans over a desk (V13/S02/P0297).
  - Points at people (V13/S02/P0307, P0356).
  - Wink (V03/S03/P0102). Thumbs-up or a mouthed ガンバレ (V08/S02/P0303; V09/S03/P0185; V09/S04/P0657; V13/S02/P0379).
  - Fidgets by folding her oshibori into a boat (V10/S10/P0084, P0101).
  - Walks briskly heel-first (V13/S02/P0293). Strides over (大股, V13/S04/P0798).
  - Slaps both cheeks to reset (V09/S04/P0828).
  - Smile physiology seen from outside: Kumiko notes that showing teeth reads as a smile (V09/S04/P0802, P1255). Natsuki says her melancholy is always momentary before the bright smile returns (V13/S02/P1046-1047).
- **Instrument handling**
  - At a full run of Mizore's new solo, she cannot play (V09/S04/P0733) and leaves the hall (P0756).
  - Promises to support Mizore's sound "perfectly" (P0829; P1303).
- **Phone and messages.** She is an instant responder (V14/S07/P0031) and sends notice-style organizer messages (V13/S04/P0113).
- **Group placement**
  - Runs ahead of Mizore toward practice (V08/S01, opening).
  - Her fixed seat and bag place matter to her (V09/S01/P0009).
  - In mixed groups she is the inserter or mediator: a clap and まあまあ between Yuuko and Natsuki (V13/S02/P0490-0497); まあまあ again at V12/S02/P0686; まぁまぁまぁ at V13/S02/P0097.
  - She is the one who brings out the yearbook (V13/S05/P0013-0014).
- **Movement around conflict**
  - **Toward institutional authority:** confronted the old seniors, by her own account (V02/S03/P0149); petitions Asuka repeatedly (V02/S02); openly resists Niiyama (V09/S04/P0375-0376).
  - **Into peer conflict as mediator:** see above.
  - **In intimate crisis**, by contrast: reaches toward the fleeing Mizore (V02/S04/P0230-0231), then **freezes** (P0233). Yuuko later rebukes her for exactly this (P0416).
  - **Under confrontation by Mizore or Kumiko:** stays, but uses bounded or deflecting speech (V09/S04/P0819, P1306).

| Context | Speech | Body | Locators |
|---|---|---|---|
| Ordinary | Fast Kansai banter, teasing the pair, planning, novelty | Taps, desk-sitting, ponytail play, shrugs, initiating touch | V08/S04/P0506-0566; V13/S03/P0689-0708; V14/S07 |
| Rehearsal or performance | Public-polite (V08/S02/P0297); encouragement gestures | Thumbs-up; can freeze when Mizore's sound outclasses hers | V08/S02/P0303; V09/S04/P0657, P0733 |
| Crisis | Long rapid monologue → tears; questions back; requests for a verdict; bounded truths | Grip/crush; cheek slap; brushing off a hand; pushing Mizore back; freezing | V02/S03/P0190-0200; V09/S04/P0446-0484, P0806-0850; V02/S04/P0233 |

## 4. Mechanisms

**M1 — Weight-conditioned deflection of incoming care or thanks**

- **Trigger:** an offer, thanks or declaration that would put her in someone's debt or at the centre of their feeling. Examples: food or a gift, carrying her bag, gratitude, 大好き.
- **Appraisal:** the offer's weight exceeds what she can, or will, reciprocate. HYPOTHESIS. Direct support is P1282, where she says she deserves anger, not thanks.
- **Competing motives:** keeping the relation light and peer-level, or accountability and honesty, against accepting care. Which wins:
  - Light peer affection is accepted playfully (V13/S04/P0275).
  - Small consumable requests that she initiates are fine (V14/S07/P0108).
  - Heavy or asymmetric offers are declined or redirected.
- **Behavior:** a gratitude-framed decline (気持ちだけ), いらんいらん, credit-deflection (なんもしてへん), or a pivot from person to instrument.
- **Inhibitors:** explicit urging by a peer when another has refused first (the churro, V13/S03/P0672-0682). Physical acceptance can coexist with verbal deflection (the hug, V09/S04/P1297-1307).
- **Validity:** V02 through Uni1, V12. Stable across states.
- **Recipient conditioning:** strongest toward Mizore, where the deflection is marked by a pause and 私 (P1305-1306), and Kumiko. Toward Natsuki it is playful but firm (the bag). Toward Yuuko it is firm (the barrette).
- **Errors:** the offerer's disappointment goes unnoticed. Mizore's at V04/S11/P0128 is unremarked by Nozomi, and the asymmetry passes without a word.
- **Supporting:** V02/S03/P0215; V04/S11/P0126; V09/S04/P1282, P1299, P1306; V12/S02/P0726-0729; V13/S04/P0151-0155.
- **Adverse:** V13/S04/P0275 accepts affection; V13/S06/P0072 jokingly accepts a compliment.
- **Disconfirming:** her accepting a substantial gift or help from Mizore or Yuuko without deflection.
- **Transfer limits:** not an aversion to intimacy as such. She initiates a great deal of touch.
- **Status:** OBSERVED as a pattern. The appraisal is a CANDIDATE_POLICY.

**M2 — Somatic grip leaks before speech under suppressed affect**

- **Trigger:** suppressed grievance, jealousy or disagreement while she keeps social form.
- **Behavior:** squeezing, crumpling or clutching a held object or her own body (3.4). It often comes **before** the verbal disclosure (V02/S03/P0190 → P0193-0200) or **instead of** it (V09/S03/P0241).
- **Competing motives:** keeping the bright surface against expressing the feeling. The surface wins in speech, the leak happens in the hands.
- **Inhibitors:** none observed. When she does speak openly (the V09/S04 confession) the grip continues (P1258).
- **Validity:** V02–V13 (6+ distinct occurrences; focalizers Kumiko, Nozomi and Natsuki).
- **Recipient conditioning:** it appears in front of Kumiko, Natsuki and Mizore alike, so it is not addressee-specific.
- **Errors:** none. It is observational.
- **Disconfirming:** relaxed hands in matched triggers, or grips in neutral contexts.
- **Transfer limits:** a prose convention for several characters (the behavior ledger records grips for Kumiko too). Use it as a Nozomi-frequent marker, not a unique one.
- **Status:** OBSERVED.

**M3 — Rapid restoration of the bright face**

- **Trigger:** a third party arrives, or the moment of melancholy passes.
- **Behavior:**
  - The bright face returns within a paragraph (V09/S04/P0841-0854; V13/S02/P1046-1047).
  - Pre-reset gestures: cheek slap (V09/S04/P0828), towel on her eyes (P0779).
- **Competing motives:** not burdening others and keeping her role, against being seen. The bright face wins whenever an audience changes.
- **Inhibitors or overrides:**
  - A one-to-one confession with a chosen confidant: Kumiko in V09/S04; Natsuki at the Y3 camp, retold in V13/S03/P0340-0346.
  - **Anger:** a blank face, not a smile (V13/S02/P0601).
  - Being overheard: a flat, bland voice (V09/S04/P1309).
- **Validity:** Y2 onward.
- **Recipient conditioning:** most marked when Mizore approaches (V09/S04/P0842).
- **Errors:** visible failures of the smile (V09/S03/P0641; V09/S04/P0448).
- **Disconfirming:** prolonged visible distress maintained in front of Mizore.
- **Status:** OBSERVED.

**M4 — Expansion, organization and restlessness, with a lane boundary**

- **Trigger:** an open plan, an idle interval, or a friend's project.
- **Behavior:**
  - She widens the invitation (V08/S04/P0555-0564; V09/S03/P0190ff).
  - She proposes ensembles (V10/S12/P0670-0673), recruits (V13/S02/P0360-0374), takes organizer roles (V13/S04/P0113, P0256) and fills schedules (V13/S02/P0186; V13/S03/P0381-0382).
- **Competing motives:** inclusion and activity, against respecting a group's authorship or another's preference. Which wins:
  - With an authored group (Reticle), authorship wins: she takes a staff role (V13/S02/P1005).
  - With Mizore's wish for exclusivity, expansion wins and she does not notice the cost (V08/S04/P0550-0566). The baseline holds this.
- **Inhibitors:** a non-flute performer role is refused (V13/S02/P0990; V13/S04/P0220).
- **Errors:** she misses the tightening of the person who wanted exclusivity. She recruits indiscriminately (V13/S02/P0363).
- **Validity:** HS1 (V13 retrospective) through Uni1.
- **Disconfirming:** her declining a group activity in favour of a dyad, unprompted.
- **Status:** OBSERVED. The lane-boundary component is a CANDIDATE_POLICY: the source gives a reason for Reticle but none for guitar or vocals.

**M5 — Register shifting by addressee and state**

- **Trigger:** the addressee's rank, publicness, or a reassuring or arguing stance.
- **Behavior:**
  - Upward petitions: です/ます with Kansai negation (V02/S02).
  - Public settings: うち plus です/ます (V08/S02/P0297).
  - Peers: Kansai base.
  - **Y3ret reassurance or argument with Natsuki and Yuuko:** standard でしょ and だよ (6.2 でしょ per 1,000 characters, against 0–0.2 elsewhere).
  - Uni1: 私 and 本当.
  - Emotional pivot in Y3: 私 (V09/S04/P1306).
- **Competing motives:** evidence cannot tell whether the standard forms are accommodation, emphasis or an authorial-period convention.
- **Validity:** by volume block (§3.1.1).
- **Disconfirming:** dense ねん/へん in V10/V13 reassurance turns, outside my sample.
- **Status:** OBSERVED (counts); interpretation CANDIDATE_POLICY.

**M6 — Pressed about herself, she returns a question or asks for a verdict**

- **Trigger:** a direct question about her own plans, motives or feelings.
- **Behavior:**
  - A counter-question (V09/S04/P0446; V10/S12/P0681; V13/S02/P0676-0713).
  - A verdict request (引く？, 軽蔑する？, おかしいこと言ってる？).
  - In-turn self-correction (V09/S04/P0467).
- **Competing motives:** self-protection against honesty. Honesty usually wins after one deflecting turn (V09/S04/P0467-0475 → P0806-0814).
- **Recipient conditioning:** with Kumiko and Natsuki, honesty follows. With Yuuko (V10/S12/P0681), the counter-question closes the exchange.
- **Disconfirming:** direct first-turn answers to self-directed questions under pressure.
- **Status:** OBSERVED.

**M7 — Comic pairing of others and fast comic repair**

- **Trigger:** a peer exchange with latent affection, especially between Natsuki and Yuuko, or being caught out.
- **Behavior:** labels the pair's closeness, makes a mock-polite aside, or a quick confession-joke (バレたか).
- **Inhibitors:** Mizore is rarely a target. Her teasing does not touch Mizore's attachment.
- **Errors:** misreads an in-group code (V13/S04/P0811).
- **Validity:** V08 through V14.
- **Disconfirming:** her becoming the defensive target of a joke and taking offence.
- **Status:** OBSERVED.

## 5. Adverse evidence, counterexamples and rival readings

- **Unflattering conduct in my domains.**
  - The music-college claim and its cost excuse, retracted within the same turn (V09/S04/P0459-0475). It is later framed as wanting not to lose to Mizore (P0806-0814).
  - Inside her own head (V10/S01/P0039), an involuntary denial that Mizore could go pro.
  - She invents a pretext out of guilt (P0084).
  - Freezing in Mizore's crisis, and Yuuko's rebuke (V02/S04/P0233, P0416).
  - Indiscriminate recruiting (V13/S02/P0363).
  - Not noticing the offerer's disappointment (V04/S11/P0128).
- **Adverse self-reports (psychology and relationships; brief, for the owning specialists).**
  - She was never especially close to Mizore (V09/S03/P0650).
  - 嫌いじゃない (V09/S04/P0819).
  - Jealousy, and becoming "a bad person" in front of Mizore, confessed to Natsuki (V13/S03/P0340-0346).
  - 他人の悪口を言うほうが…楽, set beside a stated ideal of not looking away from her own ugliness (V10/S10/P0035).
  - Her belief, even then, that she could sort things out herself (それでも信じてた, V13/S02/P0710).
- **Rival readings of her awareness.**
  - Kumiko reads her as unaware of Mizore's weight (V02/S04/P0375; V09/S04/P0312).
  - Reina reads unconscious jealousy (V09/S04/P0326).
  - Natsuki cannot believe she is truly unaware and chooses to go along with her pretence (V13/S03/P0298-0299).
  - These are focal readings, not interior fact. In my domains, the stiffening at 大好き (V09/S04/P1305) shows she registers the weight in the moment. That counts against total unawareness. UNRESOLVED [G] for the long term.
- **Rival reading of M1.**
  - (a) Avoidance of weight.
  - (b) Honesty: refusing to claim what she cannot own (the baseline's "bounded").
  - (c) Credit-sharing modesty.
  - P1282 (むしろ…怒っていい) supports an accountability component. The evidence cannot rank these readings.
- **Rival reading of the first-person shift.**
  - (a) An authorial or editorial convention by volume block, my preferred reading: V13's HS1 and MS3 scenes use うち while V02's MS3 uses わたし.
  - (b) Characterization of a change. Reading (b) would need the same story-time period voiced the same way across volumes, and it is not.
- **Counterexample to "Kansai-expansive" as global.** Standard でしょ and だよ cluster in Y3ret reassurance (3.1.3).
- **Counterexample to "lightness."** The casual-history monologue (V02/S03) breaks into rapid grievance and tears (P0190-0200).

## 6. Gaps and limits

- **Evidence gaps (the source never tests these, in my sample):**
  - Her address to Taki, flute juniors other than Kumiko, Reina, and family members.
  - Her family composition beyond her parents.
  - Her university major and the type of part-time job.
  - Music genres beyond the requested band works and *Liz*.
  - A favourite food other than the cream.
  - Any romance.
  - Phone behavior in Y2–Y3.
  - Whether the green-tea choice is a habit.
- **Inspection gaps (bound-imposed or sampling):**
  - V13/S03/P0710-0718, the baseline's "fills schedules / 充実" passage, was not displayed and could not be read under A1.
  - V13 narration was truncated in the windows.
  - 12 V02/S02 mention paragraphs were not displayed.
  - The utterance counts are a 150-paragraph sample, not exhaustive.
- **Evidence-backed limitations (the source tests these and shows she does not or would not):**
  - Does not return Mizore's 大好き in person-directed form (V09/S04/P1306).
  - Does not hand her luggage to Natsuki (V13/S04/P0151-0155, which narrates that she never does).
  - Does not take guitar, vocal or other-band performer roles (V13/S02/P0990, P1002-1007; V13/S04/P0220).
  - Cannot sit and wait idly (V09/S03/P0625).
  - Self-reports that she cannot scold Yuuko, so could not be vice-president (V13/S04/P0233; self-attribution).
  - Cannot play through Mizore's full-sound solo (V09/S04/P0733; situational).
  - Gives no romance history when asked (V13/S03/P0055).

## 7. Baseline comparison summary

| Finding | Disposition | Recovery / integration |
|---|---|---|
| わたし as Nozomi's V02–V04 signature (44/44); うち from V08; 私 in Uni1; first person tracks the volume block | NEW_EVIDENCE + INCREASED_SPECIFICITY | **Recovery.** No ledger or reading records her first person. |
| 私 at the V09 pivot (P1306, after うち in P1299 and P1303) | INCREASED_SPECIFICITY | Integration. The lines are cited for content; the register switch is unrecorded. |
| Standard でしょ and だよ in Y3ret reassurance and argument | NEW_EVIDENCE; qualifies "expansive Kansai" | Recovery |
| Address trajectory with Kumiko (自分 and アンタ → 久美子ちゃん); keigo only upward | NEW_EVIDENCE | Recovery |
| Decline formula and gift or help refusals (V02, V04, V12, V13) | NEW_EVIDENCE; ADDED_CONTEXT to the baseline's "bounded confession" (V09/S04/P0819). Boundedness generalizes beyond Mizore. | Recovery |
| Rag crumple (V09/S03/P0198-0241) | INDEPENDENT_CONFIRMATION, with 5 further grip occurrences as NEW_EVIDENCE | Recovery for the pattern |
| Mask re-donning (V09/S04/P0841-0854) | INDEPENDENT_CONFIRMATION; V13/S02/P1046-1047 NEW_EVIDENCE; blank face in anger (V13/S02/P0601) and the flat voice (V09/S04/P1309) NEW_COUNTEREXAMPLE to a mask model with no exceptions | Recovery |
| **V10/S10 focalizer.** The V10 reading's section table and §13 assign S10 to Natsuki. The source is Nozomi-focalized: P0001, P0003, P0035; P0116, where Natsuki's inner state is only guessed (だろうか); P0135. | **MATERIAL_CORRECTION** | Integration error. Downstream, Natsuki's S10 "emptiness" and "fear" are her spoken self-reports as Nozomi perceives them [B/C], not narrated interior. |
| **"Nozomi can directly say she likes Yuuko"** (V10 reading, highest-value revision 4; claim ledger V1-V10-C057; character-state NOZOMI@V10; the voice-ledger V10 row "can speak positively about Yuuko") | **MATERIAL_CORRECTION.** The spoken praise of Yuuko is Natsuki's (V10/S10/P0030). Nozomi's only words are a tease (P0031). Her stance is focal thought (P0035), which explicitly withholds both 憧れ and an admitted うらやましい. The superseded V1 wording ("cannot name admiration…") is closer to the text than the V2 revision, though both simplify it. | Integration error: the passage is cited, then misattributed |
| V13/S03/P0290-0297, cited as V13-state evidence of the respect explanation (relationship ledger, character-state NOZOMI@V13) | **MATERIAL_CORRECTION** (occurrence count). It is a verbatim re-presentation of V02/S04/P0366-0369 inside Natsuki's memory, and it even preserves V02's わたし. It is not independent V13 support. | — |
| Wing hypothetical (V13/S03/P0689-0696) | INDEPENDENT_CONFIRMATION; ADDED_CONTEXT: the same scene has her pairing tease (P0701) and the bungee joke (P0704-0706) | Integration |
| Group chat (V14/S07/P0024-0043) | INDEPENDENT_CONFIRMATION + INCREASED_SPECIFICITY (笑, 金欠, concrete destinations, instant reply) | Integration |
| Reticle boundary (V13/S02/P1000-1008) | INDEPENDENT_CONFIRMATION; RIVAL_INTERPRETATION: with the guitar and vocal refusals it reads as lane-keeping as well as respect for authorship | Recovery for the refusals |
| Participation drive (V13/S03/P0710-0718) | Not re-inspected (bound). Independent NEW_EVIDENCE: V09/S03/P0625 (self-report); V13/S02/P0186 (Natsuki). | PERSISTENT_LIMITATION on verification |
| V12/S02 university appearance (hair down, Niiyama resemblance, 私, barrette refusal, まあまあ, orchestra circle) | NEW_EVIDENCE; ADDED_CONTEXT: she re-ties her hair at V14/S07/P0077 | **Recovery.** The V12 reading has no Nozomi lines. |
| Teasing the Natsuki–Yuuko pair across V10, V12, V13 and V14 | Partial INDEPENDENT_CONFIRMATION (V14 P0077-0087); the cross-state pattern is NEW_EVIDENCE | Recovery |
| Mizore initiates the 大好きのハグ (V09/S04/P1292-1297) | INDEPENDENT_CONFIRMATION; ADDED_CONTEXT: Nozomi recalls it as nostalgic (P1296) although Mizore says they never did it together (P0298); she leaps in, stiffens and ends it (P1297-1307) | Integration |
| Ordinary-life record (sweetness, novelty choices, money, Christmas Eve custom, swimwear, footwear, community band) | NEW_EVIDENCE | Recovery. Almost none of it is in the baseline. |
| Tearfulness (V13/S04/P0490; V02/S04/P0077; V02/S03; V09/S04; V13/S02/P0709) | NEW_EVIDENCE | Recovery |
| Freezing in intimate crisis versus upward confrontation | ADDED_CONTEXT to "institutionally confrontational" (NOZOMI@V02) | Recovery (P0233, P0416 not cited for Nozomi) |

- **What the baseline captures well:**
  - The public-versus-private register distinction (V09).
  - Bounded confession.
  - Envy converted into support.
  - The asymmetric reply to Mizore.
  - Visceral discomfort under Mizore's gaze.
  - Pragmatic risk style.
  - The differentiated group-chat rhythm.
- **What it misses:**
  - First-person and address morphology.
  - The standard-form shift.
  - Ordinary life almost entirely.
  - Humor patterns.
  - The recurrent grip leak.
  - The decline formula.
  - The whole university appearance in V12.
- **What it overstates or misattributes:**
  - The V10/S10 focalizer and the claim about speaking of Yuuko.
  - V13 counting of a re-presented V02 scene.
  - A uniform "expansive Kansai" voice.

## 8. Open questions / recommended targeted checks

1. Read V13/S03/P0710-0718. The A1 bound blocked it. It is needed to verify the baseline's "充実 / anxiety when not trying" claim.
2. Make an exhaustive attribution pass of Nozomi's V08–V11 lines for 私 versus うち, to test whether 私 is reliably pivot-marked or merely sporadic.
3. Check Nozomi's address to flute juniors and Reina in V08/S02–S04, and her address to Taki anywhere.
4. Recheck V02/S02/P0496: an unbracketed mock line (おっかない先輩やねえ) whose speaker framing I did not settle. It is excluded from the counts.
5. Audit every baseline claim that relies on V10/S10 for Natsuki's interior, given the focalizer correction.
6. Run a cross-character check: is the V02-only わたし a Nozomi device, or does the series give any other character hiragana わたし elsewhere? The 2 non-Nozomi tokens (V01/S05/P0068; V14/S12/P0027) should be attributed.
7. Check whether V13/S06 Nozomi-focal narration shows the grip or mask mechanisms from the inside. I saw none in S06; it is worth confirming against the truncation limits.
8. For the qualification of the decline mechanism (M1): look for any occurrence where she accepts a substantial offer from Mizore or Yuuko without deflection.
