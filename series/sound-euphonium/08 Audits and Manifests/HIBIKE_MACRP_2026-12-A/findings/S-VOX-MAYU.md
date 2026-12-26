---
title: "S-VOX-MAYU — Kuroe Mayu: Japanese voice, play, ordinary life and microbehavior (V11, V12, V14)"
artifact_id: "S-VOX-MAYU"
artifact_type: macrp_specialist_finding_record
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "independent specialist (Dense configuration)"
subjects: [Kuroe Mayu]
workstreams: [4 behavioral microanalysis, 5 ordinary life, 6 linguistic behavior in Japanese, 7 humor and play]
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# S-VOX-MAYU — Kuroe Mayu (黒江真由)

## 1. Receipt

**Packets.** `packets/COMMON_PACKET.md`, `packets/S-VOX-MAYU.md`, `packets/AMENDMENT_A1.md`. A1 reached me partway through the task.

**Source used.** `text/HIBIKE-V11.txt`, `HIBIKE-V12.txt` and `HIBIKE-V14.txt`. I grepped every volume for 真由/黒江:

| Volume | Mention paragraphs | Note |
|---|---|---|
| V11 | 204 | — |
| V12 | 226 | — |
| V14 | 237 | — |
| V06 | 1 | 真由美, a different person; excluded |
| All other volumes | 0 | includes V13 |

**Focalizer key.** Every V11 and V12 scene cited here is focalized by Kumiko. V14 focalizers are:

| V14 section | Focalizer |
|---|---|
| S01 | Kanade |
| S02 | Mirei |
| S03 | Shuuichi |
| S04 | Reina |
| S06 | Kanade |
| S09 | **Mayu** (her only focalized scene: childhood and Seira retrospective) |
| S10 | Kanade |
| S14 | Kumiko |
| S15 | Kanade |

V14 citations carry the focalizer in brackets where it matters, e.g. `[foc. Kanade]`.

**How I read.** I worked from ±2-paragraph windows, limited to the same section, around every mention paragraph. These came from `tools/S-VOX-MAYU_extract.py` and are 2,164 lines in all. I then displayed added ranges with `tools/S-VOX-MAYU_show.py`.

**Ranges read (approximate).** These ranges are in addition to the ±2 windows.
- **V11**
  - S02/P0131–0204, P0343–0347, P0718–0741, P0791–0854, P0935–0963
  - S03/P0190–0264, P0350–0352, P0418–0420, P0474–0567, P0769–0843, P1054–1058, P1108–1176
  - S04/P0040–0135, P0208–0210, P0244–0323, P0431–0453, P0483–0587, P0612–0619, P0696–0777, P0933–1040, P1153–1168
- **V12**
  - S02/P0096–0100, P0149–0156, P0190–0195, P0525–0601
  - S03/P0043–0057, P0128–0243, P0370–0462, P0510–0590, P0617–0638, P0720–0775, P0816–0851, P1032–1065, P1120–1144, P1180–1241
  - S04/P0116–0166, P0236–0268, P0299–0453, P0475–0503, P0710–0716, P0795–0968, P1070–1101, P1167–1217
- **V14**
  - S01/P0001–0021
  - S02/P0002–0016, P0058–0101
  - S03/P0008–0069
  - S04/P0001–0069
  - S06/P0049–0109
  - S09/P0001–0108 (the whole scene)
  - S10/P0001–0087 (the whole scene)
  - S14/P0081–0099, P0231–0278, P0315–0319, P0389–0494, P0582–0614, P0681–0694, P0777–0890
  - S15/P0028–0074

**Coverage audit (A1).** `tools/S-VOX-MAYU_coverage.py` measured the union of the window file and the ranges above:

| Volume | Paragraphs read | Share |
|---|---|---|
| V11 | 1044 / 3495 | 29.9% |
| V12 | 1172 / 3315 | 35.4% |
| V14 | 859 / 2166 | 39.7% |

**Truthful statement on the bound.** I reconstructed the order of events from my transcript. All new source reading happened before A1 arrived, including the full window file and every added range. By then I had already gone past the one-third bound in V12 (slightly) and in V14 (about 40%). V11 stayed under it.

After A1, I opened no new source ranges. I only:
- re-displayed paragraphs already inside the ranges above, to check facts (V11/S02/P0183–0197; V11/S03/P0790–0794; V12/S03/P0408–0410 and P0439–0441; V12/S04/P0826–0837, P0860–0882 and P1090–1093; V14/S04/P0060–0069; V14/S06/P0073–0076; V14/S09/P0011–0013; V14/S10/P0040–0048);
- ran one grep inside V14/S09.

This record is organized by claim, mechanism and state, not section by section (A1 §3).

**Baseline seen (read-only).** All of these are in `series/sound-euphonium/`.
- `00 Frameworks and Methods/HIBIKE_CHARACTER_MODELING_METHOD.md`, the Mayu lines. Seen first, before any source reading. Its one Mayu register claim is quoted in §7.
- `02 Sequential Readings/HIBIKE_V11_DEEP_READING.md`, `..._V12_...` and `..._V14_...`: Mayu lines and claim rows.
- `03 Longitudinal Ledgers/`:
  - `HIBIKE_VOICE_REGISTER_LEDGER.md`, Mayu sections at lines 425–428, 461–464 and 537–541;
  - `HIBIKE_BEHAVIOR_GESTURE_LEDGER.md`;
  - `HIBIKE_CHARACTER_STATE_LEDGER.md`;
  - grep hits only in `HIBIKE_V1_CLAIM_REVISION_LEDGER.md`.
- `07 Evidence and Indexes/HIBIKE_V14_LOCATOR_INDEX.md`: grep hits only, used to check whether V14 items are retained.

I read the decisive passages in the source before I read the baseline's interpretation of them.

**Not read.**
- V11–V12 checkpoint, relationship ledger, V11 and V12 locator indexes, monographs, and the other files in `04`/`08`.
- Anything in `coordinator/`, `probes_custody/`, `findings/` or `drafts/`.
- The web, and anime, manga or other adaptation material.
- The shared scratchpad holds other participants' files. I did not open them.
- I ran no git.

**Tools written (title-local, not committed).** All are in `_pipeline/macrp_20261205/tools/`:
- `S-VOX-MAYU_extract.py`: mention windows.
- `S-VOX-MAYU_show.py`: prints locator ranges.
- `S-VOX-MAYU_concordance.py`: the hand-attributed utterance list with regex feature counts. It writes `mayu_utterances.tsv` to the session scratchpad.
- `S-VOX-MAYU_coverage.py`: the A1 audit.

**Latent knowledge.** I recognized the work. Before reading, I recalled only that Mayu is a transfer euphonium player from Seira. None of that recall is used as evidence.

**Run facts.**
- Model exposed: [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes] ([model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]). Effort setting: UNKNOWN.
- Auto-loaded instructions: the workspace `AGENTS.md` and the user memory index. Neither bears on content.

## 2. Selection method

1. **Locate.** I used deterministic grep for 真由 or 黒江 and excluded 真由美. Each mention paragraph was flagged, and windows of ±2 paragraphs within the same section were merged.
2. **Decisive scenes.** I opened wider windows for these, chosen by rule:
   - the first appearance of each state (V11 arrival, V12 camp, V12 final audition, V14 successor sections, S09 retrospective, S10 Kanade dialogue, S14 Okinawa);
   - each conflict or withdrawal offer, and each repair;
   - each type of ordinary-life scene (food, clothes, photography, leisure, study, domestic);
   - each adverse occurrence;
   - each place where a baseline locator looked wrong.
3. **Utterance attribution.** Attribution was done by hand. The list, with state labels, is inside `S-VOX-MAYU_concordance.py`.
   - Total: 394 attributed turns, 387 distinct strings. Repeated strings are things like a roll-call `はい`.
   - Eight items are UNCERTAIN and are listed but not counted: V11/S04/P0133 (joint speech with Tsubame); V12/S02/P0542; V12/S03/P1203; V14/S02/P0004; V14/S02/P0097–0098 (Mayu or Kumiko); V14/S09/P0095 (joint); V14/S14/P0601; V14/S15/P0044.
4. **Counting.** I counted regex features over those turns. Kansai and polite patterns were refined until they returned no false positives. Removed false positives included:
   - しちゃう / なっちゃう;
   - interjection ええっ;
   - volitional やろう;
   - そこらへん;
   - 二人のうちの;
   - ますます;
   - だけです;
   - reported ください.

   Support for behavioral claims is counted by distinct occurrences, not by paragraphs.
5. **What this sampling cannot show.**
   - Paragraphs that refer to Mayu only by 彼女 or by context more than two paragraphs from a name.
   - Group scenes where she is present but never named.
   - Parts of V14/S14 outside the listed ranges.
   - The V11 and V12 text outside the windows.

   Absence claims ("never", "only") are therefore scoped to the attributed corpus.

**States.** I use these state labels:

| State | Coverage | Turns | Characters |
|---|---|---|---|
| MAYU@V11 | V11 S02–S04 | 134 | 4,037 |
| MAYU@V12 | V12 S02–S04 | 128 | 4,345 |
| MAYU@V14early | V14 S01–S06 | 36 | 963 |
| MAYU@V14S09 | childhood/Seira retrospective, her own focalization | 26 | 586 |
| MAYU@V14S10 | dialogue with Kanade | 20 | 819 |
| MAYU@V14late | V14 S14–S15 | 50 | 1,334 |

## 3. Findings

### F1. Register: standard Japanese is the family register, not an adaptation [A]

- **Family register.** She says her parents speak standard Japanese, and she lists her past places of residence. HIBIKE-V11 / S02 / P0185, cue `両親が標準語で話すから`. A peer has just remarked on her lack of dialect (P0183).
  - The baseline reads her standard Japanese as "socially adaptive" (method doc, l.52). This is a RIVAL_INTERPRETATION with a source correction: the text gives a household explanation, not a social one. Adaptiveness is still possible as a further reading [E], but the source does not state it.
- **Kansai.** There is exactly one Kansai-type token in 394 turns: V11/S03/P0793, cue `最後の年やし`. It answers Hazuki's Kansai question (P0790).
  - It is either convergence or an authorial slip. Status HYPOTHESIS; do not model it as dialect.
  - She uses no あたし or うち. First person 私 occurs 140 times.
- **Hakata-ben.** She performs it once, on request, as play: V11/S02/P0193, cue `あんたんこと、好いとーよ？`. Beforehand she pauses and looks up (P0192). Afterwards she attributes the line to a friend at her former school (P0196). The baseline is right that the performance is not a false self (voice ledger l.427). INDEPENDENT_CONFIRMATION.
- **Polite です/ます.** There are 11 token matches, in 6 turns. Every case is either a self-introduction or speech to an adult outsider:
  - self-introductions: V11/S02/P0135, P0137 and P0734 (`黒江真由です`); childhood introduction at V14/S09/P0012 [foc. Mayu];
  - to the guest instructor Hashimoto: V14/S14/P0778 (`どうされたんですか？`) and P0786 [foc. Kumiko].

  She uses no keigo with juniors, with Kanade, or with peers.
- **Teachers.** She has no direct speech to Taki or Michie beyond roll-call replies.
  - Bare `はい` at V11/S04/P0699, V12/S03/P0409 and V12/S03/P0440.
  - `はい！` at V12/S04/P0866, right after Kumiko's own `はい！` at P0864.
  - The single exclaimed reply may follow the announcement format. Reading it as a change of commitment is HYPOTHESIS only.

### F2. Address system by addressee [A]

| Addressee | Mayu's form (plain register unless noted) | Locators |
|---|---|---|
| Kumiko | `久美子ちゃん` from the first conversation | V11/S02/P0157 → throughout |
| Kanade | `あなた` before learning her name, then `奏ちゃん` | V11/S02/P0812 → V11/S03/P0232 → V14/S10 |
| Reina, Midori, Hazuki, Tsubame | `〜ちゃん` | V12/S02/P0545; V14/S04 [foc. Reina] |
| juniors | `佳穂ちゃん`, `弥生ちゃん`, `すずめちゃん` | V11/S03/P0476, P1167; V12/S02/P0150 |
| boys | `求君`, `塚本君`; in childhood `西村君` | V12/S03/P0218, P0222; V14/S14/P0835; V14/S09/P0057, P0066, P0068 |
| Hashimoto (adult) | polite です/ます | V14/S14/P0778, P0786 |
| Taki | roll-call `はい` only | see F1 |

- The suffix ちゃん appears 137 times in her turns. あなた appears once.
- **Name request refused.** She asks Kanade to use her given name (V11/S03/P0246). Kanade refuses (P0247–0248) and keeps `黒江先輩` until the handshake at V14/S10/P0083–0085 [foc. Kanade]. Kumiko notices the change later (V14/S14/P0270–0275).
- **How others address her.**
  - Reina: `黒江さん` in V11, then `真由ちゃん` by V12/S02/P0192.
  - Hazuki: `真由`.
  - Juniors: `真由先輩`, or jokingly `真由パイセン` (V11/S04/P0497).
  - Shuuichi: `黒江`.
- **Why it matters.** The voice/register ledger has no address-by-addressee entry for Mayu. A model that puts her on surname or さん terms with peers, or on keigo with juniors, is wrong (see F7).

### F3. Sentence-final and turn-shape profile [A, deterministic counts]

**Turn shape.**
- Median turn: 18–32 characters depending on state. Means: V11 30.1, V12 34.8, V14early 26.8, V14S09 23.4, V14S10 41.0, V14late 28.4.
- Long turns of 90 characters or more cluster in four places:
  - self-explanation on arrival (V11/S02/P0137, P0185, P0727, P0731);
  - value statements (V11/S03/P0832; V11/S04/P0091; V12/S04/P0365–0375);
  - the Kanade dialogue (V14/S10/P0037, P0040, P0048);
  - one self-report in S14 (P0687).

**Sentence-final features.** Columns are states. Rows for final forms count sentences ending in that form. The other rows count token matches. Duplicate strings are excluded. Sentences per state: V11 219, V12 237, V14early 59, S09 41, S10 43, V14late 89.

| Feature | V11 | V12 | V14early | S09 | S10 | V14late | All |
|---|---|---|---|---|---|---|---|
| ね | 29 | 39 | 10 | 4 | 1 | 10 | 93 |
| よ | 23 | 31 | 6 | 7 | 7 | 5 | 79 |
| の / なの | 25 | 24 | 8 | 2 | 3 | 11 | 73 |
| んだ(よ/ね) | 19 | 26 | 6 | 0 | 5 | 3 | 59 |
| かな(ぁ) | 19 | 10 | 5 | 5 | 5 | 4 | 48 |
| でしょ(う) | 11 | 6 | 2 | 0 | 2 | 2 | 23 |
| question marks ？ | 42 | 35 | 12 | 7 | 9 | 16 | 121 |
| ellipsis …… | 12 | 5 | 1 | 2 | 0 | 4 | 24 |
| fillers うーん / えっと | 7 | 1 | 0 | 1 | 1 | 1 | 11 |

Smaller totals across all states:

| Feature | All |
|---|---|
| trailing て / から / けど | 95 |
| elongated なぁ etc. | 13 |
| かも | 7 |
| もん | 5 |
| dash ── | 4 |

**Readings.**
- **ね falls in S10.** The Kanade dialogue has 1 ね-final sentence out of 43, against 29 out of 219 in V11. These are her most argumentative and explanatory turns: fewer rapport tags, more んだ and more questions [D].
- **Ellipsis and filler fall after V11.** Their decline across states is consistent with settling in [D]. Status UNRESOLVED: small n, and the sampled scenes differ.
- **Habitual forms.** She often opens with a bare `私、` [A]. Her intensifier is `すっごく`. Her recurring evaluative words, counted over all turns:

  | Word | Count |
  |---|---|
  | 好き | 27 |
  | みんな | 27 |
  | 楽し- | 21 |
  | 仲良- | 17 |
  | うれし- | 15 |
  | 可愛- | 10 |
  | 素敵 | 8 |
  | 本音 / 正直 | 8 |
  | 辞退 | 7 |
  | 大丈夫 | 7 |
  | 思い出 | 5 |

### F4. Speech acts [A unless marked]

**Requests: framed as permission or invitation questions.** Nine distinct occurrences:
- `変更って可能かな` (V11/S03/P0516)
- `一緒に行かない？` (V11/S04/P0259)
- `一緒に吹いていい？` (V11/S04/P0272)
- `教えてくれるとうれしいな` (V12/S03/P0134)
- `私も一緒に行っていい？` (V12/S03/P0530)
- `撮っていいかな` (V12/S02/P0554; also V12/S03/P1234)
- `私も一緒に食べていいかな？` (V14/S04/P0010 [foc. Reina])
- `残って一緒に練習しない？` (V14/S14/P0441)

Bare imperatives occur only in two roles:
- **Task roles with juniors or Kumiko, softened with ね:** `その姿勢のまま立っててね` (V11/S03/P1167); `久美子ちゃんから吹いてね` (V11/S04/P0275); `席、このままでいいからね` (V12/S03/P0453).
- **Photographer role:** `もっと近づいて` (V12/S03/P1208); `もっと近くに寄って` (V12/S04/P0920); `ハイ、チーズ` (V12/S02/P0595).

**Refusals: a stable template.** 私は + いい / 大丈夫 / 遠慮, plus a short reason, often with thanks. Six distinct occurrences:
- own shampoo (V12/S03/P0149);
- `私は遠慮しておくよ`, a photo (V12/S04/P0829);
- `私はいいよ`, a photo, said 少し強い口調 (V14/S04/P0066 [foc. Reina]);
- a snack, with dinner as the reason (V14/S14/P0858), then `いいよ、私は` (P0871);
- `気を遣わないで` about souvenirs (V14/S14/P0490);
- declining a classmate's confession (V14/S09/P0044 [foc. Mayu]).

Two of the six were overridden by insistence (P0066 and P0871).

**When others refuse her.**
- She accepts at once: `先約があるなら仕方ないね` (V11/S04/P0265); `あ……うん` (V12/S03/P0532); `そっか` (V14/S14/P0694).
- Exception: withdrawal offers about the solo persist across scenes (M2).

**Evasion.** Rare.
- Kanade presses about her motive. Mayu answers `聞かなくてもいいんじゃないかなぁ` (V14/S10/P0022), then stays silent with an ambiguous smile (P0027) [foc. Kanade].
- She has one marked deflection of praise: `そんなことないよ`.

**Apologies.** Small-scale, in the form ごめんね + 〜ちゃって.
- Spoken: V11/S02/P0721; V11/S04/P0247, P1019; V12/S04/P0117, P0346; V14/S10/P0032; V14/S14/P0459, P0840.
- Stammered `ご、ごめんね` at the moment of crisis (V12/S03/P0526).
- Mouthed silently after winning the solo (V12/S03/P0441).
- Childhood: V14/S09/P0024, P0068.
- `申し訳ない` once (V11/S04/P0562).

**Thanks.**
- `いろいろとありがとう。助かるよ` (V11/S02/P0181)
- `ありがとー` (V11/S03/P1145)
- `感謝してるんだ` (V12/S02/P0552)
- `どういたしまして` (V12/S03/P0054)
- `応援ありがとう` (V14/S10/P0062)

**Comfort.** Short and concrete: `佳穂ちゃんなら大丈夫だよ` (V11/S03/P0476). Also a silent `おめでとう` mouthed to Kumiko (V12/S04/P0881).

### F5. Signature constructions [A; function readings D]

**Norm-check question after a candid statement.** Five distinct occurrences, all to Kumiko:
- `私、変なこと言ったかな` (V11/S03/P0836)
- `どこかおかしかったかなぁ` (P0838)
- `……おかしいかな` (V11/S04/P0091)
- `私、変なことしたかな` (V11/S04/P1039)
- `私、おかしなこと言ってるかな` (V12/S04/P0135)

In every case the content is kept and only the relationship is checked. There is none in the sampled V14 windows (see M4).

**Right-dislocation, often of 私 or of the topic.** Eight occurrences:
- `可愛いね、一年生たち` (V11/S03/P0191)
- `仲間だね。私たち` (V12/S02/P0570)
- `やりたいな。大好きのハグ` (V12/S03/P1139)
- `いいと思うんだ、私` (V12/S04/P0132)
- `すごく好きだな、この曲` (V12/S04/P0945)
- `テーマ曲にしようよ。北宇治の` (V12/S04/P0959)
- `同窓会に呼ばれたいんだ、私` (V14/S06/P0089 [foc. Kanade])
- `私たち、これでまた仲良し…` (V14/S09/P0088)

**Reported evaluation: grounding a view in someone else's words.** Seven occurrences:
- a friend taught her the dialect line (V11/S02/P0196);
- `これは先輩の受け売り` (V11/S03/P1157);
- `清良でも同じような反応` (V11/S03/P0838);
- a quoted rebuke, `向上心がないの？` (V12/S04/P0365);
- a talk with Midori (P0369);
- `ハッピーエンドが好きすぎる` (V14/S06/P0098);
- `だまされないよう気をつけなさいよ` (V14/S14/P0833).

**`〜って思っちゃう`.** Self-reports of an unintended feeling: V11/S02/P0826; V11/S03/P0242; V14/S10/P0048.

**Plain-worded evaluative bluntness.** Four distinct occurrences:
- `下手な演奏をずっと聞かせられる` + `嫌だなぁ` (V11/S02/P0826)
- `たかが部活なんだし` (V11/S03/P0832)
- `北宇治はあの年、銅賞だったよね` (V12/S02/P0578)
- `リズって欲張り` (V12/S02/P0587)

Kumiko states that the bluntness is not irony: `皮肉でないことは明らか` (V11/S03/P0833). This matches the voice ledger's "softness does not imply conceptual submission" (l.464) and extends it from V12 back to V11.

### F6. Written voice, thought–speech gap, and variation by state

**Written voice: none.** No text authored by Mayu appears anywhere in the corpus I read.
- She writes nothing on Kaho's photo; Kaho is the writer (V12/S04/P1092–1093).
- Ruriha's letter is one she received, not wrote (V14/S09/P0093–0094).
- This is an EVIDENCE GAP. Do not synthesize a Mayu written register.

**Thought–speech gap.** Observable only in S09 [foc. Mayu].
- Narration confirms her spoken refusal was `本心`, sincere (P0027).
- The gaps are selective non-disclosure, not masking:
  - she does not tell her parents, to spare them (P0039);
  - she answers `う、うん` with an ambiguous smile while inwardly noting that the rules conflict (P0102–0106);
  - one thought stays unspoken (P0106).
- Other focalizers converge: Kanade concludes she reveals her intent openly (V14/S10/P0056). The text gives no basis for a calculating inner voice. Status: OBSERVED for S09 only; transfer to other states is CANDIDATE_POLICY.

**Variation by state.**

| State | Profile | Key locators |
|---|---|---|
| Ordinary | warm, plain, many ね-tags; permission questions | F3, F4 |
| Rehearsal / performance | joy and relief; flushed cheeks; ellipsis and filler drop | `ぷはぁ` and `楽しかったね` (V11/S04/P0285–0287); flushed cheeks (V12/S04/P1169) |
| Pre-audition wait | expressionless face that then softens | V11/S04/P0615 |
| Crisis | shrinking shoulders, stammered apology, withdrawal offer | V12/S03/P0525–0526 |
| Argument (S10) | longer turns, ね nearly absent, reasoned self-account; evasion and silence when pressed on motive | V14/S10/P0022–0048 [foc. Kanade] |
| Childhood (S09) | same permission and apology shapes; polite only in introductions | V14/S09 [foc. Mayu] |

### F7. Near-miss traps (each grounded in a source contrast)

| Trap (wrong model) | Source contrast |
|---|---|
| Dense Kansai or Hakata dialect | Standard Japanese throughout. One Hakata line, performed on request (V11/S02/P0193). One stray `やし` (V11/S03/P0793). |
| Keigo to juniors or Kanade | Plain register with ちゃん (F2). Polite only in introductions and to Hashimoto. |
| Surname or さん address to peers | Never in the attributed turns. |
| Irony or sarcastic quips | `皮肉でないことは明らか` (V11/S03/P0833). She takes Kanade's irony literally: `奏ちゃんって大人だね` (V11/S03/P0840); `そんなことないよ、全然` (V11/S04/P0774); `勝ち負けなんてないよ` (V14/S10/P0077). Kanade reads her as unshaken by her jibes (V14/S10/P0043). |
| Competitive trash talk or 闘志 lines | `闘志かぁ、あんまり感じたことない` (V14/S06/P0104). `対抗心は欠片も` (V12/S03/P0383, Kumiko's view). |
| Therapy-speak, long reassurance | Comfort is short and concrete (F4). |
| Loud self-praise | Deflection with `そんなことないよ`. |
| Mush with no opinions | Plain evaluative bluntness (F5). Kumiko: `真由は意外と頑固だ` (V12/S04/P0142). |
| Masked or calculating lines | Narration (S09/P0027) and Kanade (V14/S10/P0056) both find her open. |
| Gushing romance talk | Not interested in romance as a child (V14/S09/P0036, P0045). Adult wish for a partner is mild (V14/S14/P0828). |

### F8. Humor and play [A; function readings D]

**Play she initiates.** Nine distinct occurrences:
- the dialect performance on request (V11/S02/P0193);
- a nickname anecdote (V11/S02/P0954);
- `えへへ、はりきっちゃった` while puffing out her chest (V11/S04/P0508);
- `お得な気分` about two school trips (P0505);
- a musical ad-lib to liven up Hazuki's group (V11/S03/P1110);
- a voiced `パシャリ` with a mimed shutter (V12/S03/P0383, P1209);
- explaining the 愛してるゲーム and inviting Kumiko to play (V14/S14/P0684–0694);
- `あうんの呼吸` offered to Hashimoto (P0786);
- `エスパーみたい` (P0846).

**Laughter.**
- Bursts out `……ふふふっ` mid-exercise, behind her hand (V14/S14/P0798–0799).
- Giggles at `女神のオーラ？`; Kumiko feels she is soothing a child (V12/S03/P0164–0165).
- `あはは、それはよくないね` (V11/S04/P0252).
- Laughs along when others laugh (V11/S02/P0167).
- Suppresses a laugh behind her hand (V11/S04/P0042).
- Laugh tokens in her turns: 6 in total, in V11 and V14late only.

**Self-deprecation.**
- `どっちかっていうとズボラなの`, with えへ and a cheek-scratch (V11/S03/P0196–0197).
- Cannot hold a post like president (V12/S03/P0194).
- `好きな人を見る目がないらしい` (V14/S14/P0833).

**Mild ribbing by labelling a relationship.**
- `久美子ちゃんのことが好きなんだね` to Kanade (V11/S03/P0232).
- `心配なんだね` (V12/S03/P0371).

**Embarrassment.**
- Blushes at the ママ nickname (V14/S04/P0017 [foc. Reina]).
- Blushes at her self-introduction (V11/S02/P0136; Kumiko reads it as nerves).

**Limits.**
- No competitive play or teasing contests: an evidence-backed limitation (V12/S03/P0383; V14/S06/P0104).
- No wordplay, puns or boke/tsukkomi as either partner. Kansai banter happens around her: the Hazuki/Midori exchange (V11/S02/P0186–0190) does not draw her in.

### F9. Ordinary life

**Preference table.**

| Domain | Item | Category | Support (distinct occurrences) | Locators |
|---|---|---|---|---|
| Photography | Taking photos of others, printing copies to share | EXPLICIT_PREFERENCE + REPEATED_VOLUNTARY_CHOICE | 6+ | ~50 festival photos and ~200 school-trip prints, `撮るの好きだから` (V11/S04/P0485–0492); film camera from her father, `デジタルより色が好き`, a room of albums (V12/S02/P0554–0575); V12/S03/P1204–1209, P1234–1239; farewell photos at Tsubame's request, `楽しいもん`, 焼き増し (V12/S04/P0915–0924); with Seira friends (P1080) |
| Photography | Being photographed (aversion) | EXPLICIT_PREFERENCE (negative) | 6 | `ちょっとぞっとしちゃう` (V11/S04/P0517–0520); absent from the pool photo (V12/S02/P0599); stays behind the camera (V12/S03/P1235); declines, then asks conditionally (V12/S04/P0829–0834); awkward in the selfie (P1092); declines and is overridden (V14/S04/P0066–0068 [foc. Reina]) |
| Attention | Dislikes being the centre of attention; transfer greetings are hard | EXPLICIT (narrated, own focalization) | 1 | V14/S09/P0013 |
| Food | Makes her own bento because her mother is no early riser | REPEATED_VOLUNTARY_CHOICE (self-report `いっつも`) | 1 scene | `お母さんは早起きが苦手だから` (V14/S04/P0012–0014 [foc. Reina]) |
| Food | Sweets: brings marshmallows and honey; keeps eating sweet takoyaki | SITUATIONAL_CHOICE; sweet preference is CANDIDATE | 1 occasion | V14/S02/P0059–0060, P0099 [foc. Mirei] |
| Food | Souvenirs are for others; bought none for herself; had never eaten Tokyo Banana | EXPLICIT_PREFERENCE (norm) + ACCOMMODATION | 1 | `人のために買うものでしょ？` (V14/S14/P0475–0490) |
| Food | Sata andagi: wants a fresh one; declines a whole one because of dinner; accepts half | SITUATIONAL_CHOICE → ACCOMMODATION | 1 scene | V14/S14/P0611, P0858, P0871–0874 |
| Food | Lunch with Tsubame | REPEATED_VOLUNTARY_CHOICE | 2 | V12/S02/P0552; V14/S04/P0010 |
| Food | Camp curry | IMPOSED_CONDUCT | 1 | V12/S03/P0130 |
| Food | Juice Kumiko bought her at the pool; drink at the night walk | UNKNOWN | — | V12/S02/P0533; V14/S06/P0070 (Kanade's `多分`) |
| Clothes | New gym clothes for practice: PE plus dislike of extra baggage | SITUATIONAL_CHOICE | 1 | V11/S03/P0192–0196 |
| Clothes | Costume shirt swapped for size L | ACCOMMODATION | 1 | V11/S03/P0515–0520 |
| Clothes | Long skirt, black high socks; band T-shirt; white one-piece over a black bikini | UNKNOWN (described, not chosen on page) | 3 | V11/S02/P0134; V12/S04/P0341, P0118; V12/S02/P0535 |
| Clothes | Wants to shop for clothes in Okinawa; matching muumuu with Kumiko | EXPLICIT_PREFERENCE (wish) + SITUATIONAL_CHOICE | 2 | V14/S14/P0599, P0888 (Kumiko's report) |
| Hair | Ponytail on performance days; loose bunches at night; irons out a slight curl | REPEATED_VOLUNTARY_CHOICE (performance); self-report (iron) | 3 | V12/S03/P1100; V12/S04/P1072; V14/S06/P0057; V14/S04/P0026 (also a rumour at V14/S01/P0010) |
| Hair | Own shampoo and hair products at camp | REPEATED_VOLUNTARY_CHOICE | 2 | V12/S03/P0048, P0149–0150 (see §5 on V14/S06/P0109) |
| Hair | Midori's headband and styling | ACCOMMODATION | 1 | V14/S04/P0044–0056 |
| Music | Prefers seated playing to marching (her arms hurt) | EXPLICIT_PREFERENCE | 1 | V11/S03/P0199 |
| Music | Ensemble playing, playing with someone | EXPLICIT_PREFERENCE | 2 | `合奏が好き` (V11/S02/P0828); V12/S04/P0375 |
| Music | Asuka's piece; proposes it as the part's theme song | EXPLICIT_PREFERENCE | 2 | V11/S04/P1009; V12/S04/P0945, P0959 |
| Music | Listening to poor playing (aversion) | EXPLICIT_PREFERENCE (negative) | 1 | V11/S02/P0826 |
| Social | Watching others get along | EXPLICIT_PREFERENCE | 2 | V12/S03/P0168, P0220–0222 |
| Leisure | Training camps: `楽しいから好き` | EXPLICIT_PREFERENCE | 1 | V12/S03/P0050 |
| Leisure | Agata festival with Tsubame and the low brass | SITUATIONAL_CHOICE (`opportunity`: Kumiko had a prior plan, P0265) | 1 | V11/S04/P0259–0265, P0318 |
| Leisure | Night `お散歩` | SITUATIONAL_CHOICE | 1 | V14/S06/P0065 [foc. Kanade] |
| Leisure | Comedians as a topic (from Tsubame) | UNKNOWN (own favourite never named) | 1 | V14/S14/P0844–0846 |
| Domestic | Carries a sewing kit; sews deftly | REPEATED_VOLUNTARY_CHOICE (kit carried) | 1 | V11/S03/P1164–1170 |
| Domestic | Ribbon on the case handle; hands a dropped score in to lost-and-found | SITUATIONAL_CHOICE | 2 | V11/S03/P1143; V12/S04/P0127 |
| Domestic | Keeps Ruriha's letter in her desk as a treasure | REPEATED_VOLUNTARY_CHOICE | 1 | V14/S09/P0094 |
| Study | Tokyo university, living alone; daily timed past papers; passed her first choice | EXPLICIT_PREFERENCE + REPEATED_VOLUNTARY_CHOICE | 3 | V11/S04/P0127–0131; V14/S14/P0083, P0317, P0391 |
| Romance | Wants a partner at university | EXPLICIT_PREFERENCE (mild) | 1 | V14/S14/P0828 |
| Moving | Does not dislike moving, against her aunt's pity; asked to stay at one school until graduation | EXPLICIT + ACCOMMODATION | 2 | V12/S02/P0565; V11/S02/P0821 |

**Other ordinary facts [A].**
- **Instrument.** Her mother bought the euphonium in middle school (V11/S02/P0731). Reina says it is a Yamaha (V11/S04/P0451).
- **Family.** Only child; affluent; her father works at a major company; her mother is a homemaker (V14/S09/P0002–0004).
- **Preparation.** She researched Kitauji online before transferring (V12/S02/P0581–0583).
- **Stamina.** Unfazed after a 2 km march (V11/S03/P0484) and after walking the island (V14/S15/P0033 [foc. Kanade]).
- **Phone.** Only two uses: New-Year messages (V14/S09/P0006) and looking up the sea-opening date (V14/S14/P0595). This is an EVIDENCE GAP for phone behavior.

### F10. Behavioral microanalysis [A; readings D]

**Touch she initiates: almost all toward Kumiko.** 7 touches, plus a hug proposal and a closing of distance:
- tugs her sleeve (V11/S03/P0515);
- takes her index and middle fingers and holds them through a conversation (V12/S02/P0571–0584);
- brings her face close, and Kumiko pulls back (V12/S03/P0048);
- grabs her arm in the bath, fingertips digging in, gaze steady (V12/S03/P0176–0179);
- tugs her shirt hem (V12/S03/P0450);
- strokes the back of her hand and middle finger while mouthing `かわろうか`, with a deepening smile; Kumiko feels 不快感; afterwards Mayu is 平然 (V12/S03/P0768–0775);
- fingers on her shoulder (V12/S04/P0391);
- proposes a `大好きのハグ` (V12/S03/P1139);
- closes the distance while walking (V14/S14/P0819).

Toward others:
- **Kanade.** A timid handshake (V11/S04/P0568); a strong handshake with a bursting smile (V14/S10/P0083–0084). She sits right beside Kanade, who dislikes being approached (V14/S06/P0063, P0109 [foc. Kanade]).
- **Childhood.** She hugs Ruriha's shoulder (V14/S09/P0086).

**Touch she receives.**
- Kumiko grabs her arm, and her cheek flushes (V12/S04/P0385).
- Kumiko pulls her into the photo (P0830) and pushes her by the shoulder (P0140–0142).
- Ruriha grips her painfully, and she says `痛いよ？` (V14/S09/P0073–0074).
- Midori styles her hair (V14/S04/P0044–0056).

**Gaze.**
- Upward look 上目遣い (V11/S02/P0192; V11/S03/P0796).
- Looks up at Kumiko (V11/S02/P0176; V12/S03/P0158, P0450; V12/S04/P0349).
- Watches Kumiko while playing (V11/S04/P0281).
- Natural eye contact in the staring exercise (V14/S14/P0795).
- Shuuichi's hearsay: her eye contact is misread by boys (V14/S03/P0010–0023 [foc. Shuuichi]).
- Lowered eyes in tense moments (V12/S03/P0169, P1142; V14/S06/P0088; V14/S10/P0039).

**Head tilt 小首を傾げる.** 17 distinct occurrences, across every state with dialogue:
- V11/S02/P0156; V11/S03/P0235, P0563, P0833, P1151; V11/S04/P0246
- V12/S03/P0138; V12/S04/P0136, P0360, P0392, P0833
- V14/S06/P0059, P0088; V14/S10/P0058; V14/S14/P0471, P0598, P0779

It is the most reliable nonverbal accompaniment of her questions.

**Face and hands.**
- **Drooping brows.** 10 distinct occurrences: V11/S02/P0946; V11/S03/P0239, P0515; V11/S04/P0260; V12/S03/P0441; V14/S06/P0104; V14/S09/P0070; V14/S10/P0071; V14/S14/P0460, P0598.
- **Covering her mouth to laugh.** V11/S03/P0487; V11/S04/P0042; V12/S04/P0946; V14/S14/P0799.
- **Hands together before chest or mouth.** V14/S04/P0037; V14/S06/P0080; V14/S15/P0037.
- **Hair.** 7 occurrences: behind the ear (V11/S04/P0126; V14/S14/P0587); bangs (V11/S03/P0239; V12/S02/P0588; V14/S10/P0071); strands removed from her cheek (V11/S04/P1018; V12/S04/P0389).
- **Cheek-scratch** when embarrassed: V11/S02/P0822; V11/S03/P0197.
- **Chin.** On her hand (V11/S02/P0951; V14/S14/P0598); on both hands, pouting (V11/S04/P0096).
- **Under pressure in S10.** Grips her own upper arm, fingertips to her mouth, a toe tap (V14/S10/P0023, P0036, P0039 [foc. Kanade]).
- **Mime.** A picture book (V12/S02/P0584); a camera shutter (V12/S03/P0383).

**Instrument handling.**
- Unlocks the case carefully (V11/S02/P0732).
- Rests the bell on her shoe or foot (V11/S03/P0231; V12/S03/P1128).
- Protects the bell outdoors (V11/S03/P0206).
- Keeps the instrument on her knees while chatting (V11/S03/P0771; V11/S04/P0540; V12/S02/P0151).
- Flicks the pistons while talking (V11/S03/P0792).
- Greases the slides and wipes off the excess (V12/S03/P0045, P0055).
- Silver polish (V12/S04/P1072).
- **Hugs the instrument.** 4 distinct occurrences, including before the free piece: V11/S04/P1155; V12/S03/P1130; V14/S14/P0465, P0812.

**Placement and approach.**
- Sits beside Kumiko (V11/S04/P0935; V12/S03/P0045, P1182).
- Approaches from behind (V11/S04/P0245, which startles Kumiko; P1155; V12/S04/P0940).
- Peeks out from behind Reina (V12/S03/P0623) and over a seat back (V14/S14/P0683).
- **Seeks out people practising alone:**
  - caught listening (V11/S04/P0993);
  - `やっぱりここにいたね` (V12/S04/P0340);
  - finds Kanade (V14/S10/P0020);
  - the night walk (V14/S06/P0065).
- **Small care acts:**
  - pulls out a chair for Kumiko (V11/S03/P0775);
  - tells Hazuki `危ないよ` when he tips his chair (P0777);
  - makes room on the sheet (V12/S02/P0535);
  - suggests that the tired Kumiko bathe early (V12/S03/P0622).

**Conflict movement.**
- She moves toward the people involved and offers de-escalation (M2).
- She does not leave the room, raise her voice, or recruit allies.
- She lets sarcasm pass. Kumiko cannot tell whether this is maturity or not thinking (V12/S03/P0385). Kanade reads her as already braced for it (V14/S10/P0043).

## 4. Mechanisms

### M1. Permission-framed joining

| Field | Content |
|---|---|
| Trigger | Wish to join an activity or to act on another person (eat together, go together, practise, photograph). |
| Appraisal [D] | Joining might impose. |
| Competing motives | Desire for shared activity vs. not imposing. The desire wins in action: she does ask. The non-imposition motive shapes the form. |
| Behavior | 〜ていい(かな)？ or 〜しない？. On refusal she says そっか(ぁ), gives the other a reason, and lets it go. |
| Inhibitors | The other's prior plan (V11/S04/P0265). |
| valid_from / until | V11/S02 → V14late. Childhood shapes are similar (S09). |
| Recipient conditioning | Peers and juniors, in plain register. Hashimoto, polite (`あうんの呼吸とかどうですか？`). No instance toward teachers. |
| Characteristic errors | She does not read the other's unease: Tsubame (V12/S02/P0551); Kanade at the night walk (V14/S06/P0063). |
| Supporting | 9 distinct occurrences (F4). |
| Adverse | Plain imperatives in the photographer role (3) and to juniors in task roles (3). These are role-scoped, not counterexamples. |
| Disconfirming observation | A bare imperative to join, aimed at a peer in an ordinary setting, or pressing on after a refusal to join. |
| Transfer limits | Do not extend to adult authority (no data) or to her childhood peers beyond S09. |
| Status | OBSERVED |

### M2. Self-withdrawal offer with quiet persistence

| Field | Content |
|---|---|
| Trigger | Her holding a contested position (solo, seat) is seen to distress someone she values, mainly Kumiko. |
| Appraisal [B/D] | Shared enjoyment and memories rank above personal distinction. Stated outright at V12/S04/P0365–0375; the baseline already holds this (char-state l.987). |
| Competing motives | Wish to play and enjoy the ensemble vs. preventing distress. She offers, but leaves the decision to the other person. She never withdraws on her own. |
| Behavior | Offers to 辞退 or `かわろうか`. Accepts the refusal in the moment and comes back to it later. |
| Supporting | 7 distinct offers: V11/S04/P0087, P0560; V12/S03/P0170, P0523, P0770 (silent); V12/S04/P0130, P0350. Plus the seat offer (V12/S03/P0453). |
| Inhibitors | Kumiko's explicit refusal, and the institutionally fair audition. After the final member announcement (V12/S04/P0866), no further offer occurs in my windows. |
| valid_from / until | V11/S04/P0087 → V12/S04 (pre-final). Precursor: the childhood self-modification of stopping talking to boys (V14/S09/P0083–0092 [foc. Mayu]). Later echo: the self-change offer `できるだけ直すから` (V14/S06/P0074 [foc. Kanade]). |
| Recipient conditioning | Kumiko in most. The V11/S04/P0560 offer comes in the scene that ends with the handshake with Kanade. Never to Taki. |
| Characteristic errors | The offer itself puts pressure on the recipient: Kanade's 下手に出てる reading (V14/S06/P0075); Kumiko's 不快感 at the hand-stroke version (V12/S03/P0769). She fails to treat Kumiko's refusal as final. Kumiko: `意外と頑固` (V12/S04/P0142). |
| Disconfirming observation | Withdrawing on her own without asking, or arguing to keep the solo. |
| Transfer limits | Scoped to a contested musical position held by someone she likes. Do not generalize to every disagreement; she holds her opinions (F5). |
| Status | OBSERVED (pattern). Transfer to new contested goods is CANDIDATE_POLICY. |

### M3. Behind the camera

| Field | Content |
|---|---|
| Trigger | A group occasion or memory-making moment; being invited into a photo. |
| Appraisal [B] | Photographing is enjoyable. Seeing her own image is `ぞっと` (V11/S04/P0517–0520). She dislikes attention (V14/S09/P0013). Deeper cause: UNRESOLVED, which agrees with the baseline's OPEN. |
| Competing motives | Aversion vs. pleasing someone she values. Aversion is the default. It yields when the other person insists or pulls her in. Once she asks whether her presence would make them happy (V12/S04/P0834). |
| Behavior | 私は遠慮 / いい → overridden → a calm smile (V14/S04/P0068) or an awkward one (V12/S04/P1092). |
| Inhibitors | Physical pull or insistence from Kumiko or Midori. |
| valid_from / until | V11 → V14early. Not tested in V14late windows. |
| Recipient conditioning | Kaho, Kumiko, Midori, Tsubame. Tsubame photographs her often (V12/S04/P0928); her response there is not shown. |
| Characteristic errors | The records end up without her (V12/S02/P0599). |
| Supporting | 6 aversion occurrences, 6+ photographing occurrences (F9). |
| Disconfirming observation | Volunteering to be photographed, or asking to be photographed. |
| Transfer limits | Video, mirrors and recordings are untested. |
| Status | OBSERVED |

### M4. Norm-check after a candid statement

| Field | Content |
|---|---|
| Trigger | Kumiko reacts with surprise, silence or a sharp question to Mayu's plain evaluation or proposal. |
| Appraisal [D] | She may have broken an unknown local norm. |
| Competing motives | Honesty vs. belonging. Honesty keeps the content; belonging adds the check. |
| Behavior | `私、変な/おかしな…かな` with a head tilt. No retraction. |
| Inhibitors | none |
| valid_from / until | V11/S03 → V12/S04. 5 occurrences. None in sampled V14 windows, consistent with reduced novelty there [D]. |
| Recipient conditioning | All to Kumiko. |
| Characteristic errors | The question does not repair the content and can sharpen the friction. |
| Supporting | V11/S03/P0836, P0838; V11/S04/P0091, P1039; V12/S04/P0135. |
| Adverse | The V14/S06/P0074 `嫌なところ…直すから` offer is a stronger relative: it offers change, not a check. |
| Disconfirming observation | Retracting the content after the listener's reaction. |
| Transfer limits | Peers. Toward adults: no data. |
| Status | OBSERVED |

### M5. Non-receipt refusal template

| Field | Content |
|---|---|
| Trigger | Being offered goods or a benefit: shampoo, snack, photo slot, souvenirs. |
| Appraisal [D] | Not wanting to consume others' resources, plus practical reasons (dinner). |
| Competing motives | Courtesy vs. non-imposition. A compromise (half a sata andagi) resolves it. |
| Behavior | 私は + いい / 遠慮 + reason (+ ありがとう). |
| Inhibitors | Insistence. 2 of 6 overridden. |
| valid_from / until | V12/S03 → V14late. Childhood: the confession refusal has the same shape. |
| Recipient conditioning | Kumiko, Midori, juniors, friends. |
| Characteristic errors | The refusal sounds 少し強い (V14/S04/P0066). |
| Supporting | 6 distinct occurrences (F4). |
| Disconfirming observation | Taking an offered good at once, without a refusal turn, in a setting with no stakes. |
| Transfer limits | Gifts she gives are the mirror image (`人のために買う`). Do not extend to music opportunities. |
| Status | OBSERVED; extension to new kinds of offer is CANDIDATE_POLICY. |

### M6. Kumiko-directed approach and touch

| Field | Content |
|---|---|
| Trigger | Proximity to Kumiko in private or semi-private moments, often when Kumiko is distressed or withholding. |
| Appraisal [D] | Closeness is good, and she wants to know Kumiko's real feelings (`本当は嫌じゃなかった？` V12/S04/P0380). |
| Competing motives | Intimacy and understanding vs. Kumiko's boundary. Intimacy usually wins. |
| Behavior | Sits beside her, approaches from behind, sleeve or hem tug, holds her fingers, grabs her arm, looks up. |
| Inhibitors | none observed. Kumiko's visible discomfort does not stop it in the moment (V12/S03/P0048, P0769–0775). |
| valid_from / until | V11/S03 → V14late. |
| Recipient conditioning | Kumiko ≫ Kanade > others. |
| Characteristic errors | She misses discomfort: Kumiko's pull-back and 不快感; Kanade's dislike of being approached. |
| Supporting | 7 initiated touches toward Kumiko, plus a hug proposal and a distance-closing; 3 touches toward others (two handshakes with Kanade; Ruriha in childhood). |
| Disconfirming observation | Initiating touch with Kumiko only after Kumiko invites it. |
| Transfer limits | Do not transfer the intensity to juniors or to boys. Her childhood decision to stop talking to boys argues against it. |
| Status | OBSERVED; intensity calibration is CANDIDATE_POLICY. |

## 5. Adverse evidence, counterexamples, rival readings

**Adverse evidence against the "gentle, harmless" reading.**
- **Tactless remarks.**
  - `奏ちゃんも受かってよかった` followed by a remark about effort going unrewarded (V11/S04/P0770–0772).
  - `たかが部活` and the win-win quitting argument (V11/S03/P0830–0838).
  - The bronze-prize remark (V12/S02/P0578).
- **Probing Kumiko for past pain** (V12/S03/P0186–0194). Kumiko notes `このやり方には覚えがある`.
- **The `かわろうか` stroke**, received with 不快感 (V12/S03/P0769).
- **`久美子ちゃんのためなら` … `なんでもする`** (V12/S03/P0052).
- **Self-erasure in childhood** (V14/S09/P0083–0092).

**Counterexamples to my own patterns.**
- **Refusal template (M5).** At V14/S14/P0871–0874 she accepts half the sata andagi with `美味しいね`. The template yields to a compromise.
- **No polite speech to peers.** I searched for a counterexample and found none, including among the UNCERTAIN items (§2).

**Rival readings.**
1. **Standard Japanese: family register (F1) vs. social adaptiveness (method doc).** Both can hold. The source gives only the family reason. RIVAL_INTERPRETATION.
2. **Withdrawal offers: values vs. a pressure tactic.**
   - Kanade reads 下手に出てる (V14/S06/P0075), 宇宙人 (V12/S04/P0405) and 強欲 (V14/S10/P0068–0070).
   - Kumiko reads 頑固 (V12/S04/P0142).
   - S09 narration confirms sincerity (P0027).
   - I hold "sincere, with pressuring effects". This agrees with the baseline's REVISE of V11-057.
3. **Sarcasm passing over her: obliviousness vs. bracing.** Kumiko is undecided (V12/S03/P0385). Kanade reads bracing (V14/S10/P0043). UNRESOLVED.
4. **Juniors' gossip and Midori's jellyfish image** (V11/S04/P0581–0587; V12/S03/P0636; V11/S03/P0548–0550) are other characters' perceptions. Do not convert them into traits.

**Minor conflict.** Kanade says Mayu's shampoo smelled the same as her own (V14/S06/P0109). Mayu brought her own products at camp in V12 (V12/S03/P0149–0150). Different years and venues. UNRESOLVED and low-stakes.

## 6. Gaps and limits

**Evidence gaps** (the text is silent; do not invent):
- Written voice: messages, notes, letters.
- Phone behavior beyond two uses.
- Direct speech to Taki or Michie beyond roll-call.
- Her own favourite comedian, food, music outside band, or television.
- Mother and father as interlocutors: no family dialogue was sampled.
- Inner voice outside S09.
- Her response when Tsubame photographs her (V12/S04/P0928).
- Anything in V13, where she is absent.

**Evidence-backed limitations** (the text shows the limit):
- She has no competitive play (V12/S03/P0383; V14/S06/P0104).
- She does not take part in Kansai banter (V11/S02/P0186–0193; she performs only when asked).
- Irony is absent from her output (V11/S03/P0833).
- Mayu focalizes only one scene (V14/S09). Every other inner state is inferred through Kumiko, Kanade, Reina, Mirei or Shuuichi.

**Method limits.**
- The ±2 windows and the A1 bound mean that pronoun-only and unnamed presence can be missed.
- Counts are over hand-attributed turns, and 8 uncertain turns were excluded.
- Feature regexes catch forms, not functions.
- I exceeded the A1 bound in V12 and V14 before A1 arrived (§1).

## 7. Baseline comparison summary

**Recovery vs. integration.**
- **Recovery** means unretained source evidence: I found nothing for it in the readings or ledgers I checked.
- **Integration** means the evidence or claim is present in the baseline, and I add, confirm or refine it.
- For V14 items, the V14 locator index lists many paragraphs verbatim (for example S04/P0012–0013 bento and S14/P0475 Tokyo Banana). Such items count as "indexed, not interpreted", and I classify them as integration.
- I did not check the V11 and V12 locator indexes. "Recovery" there is relative to the readings and ledgers only.

| # | Item | Classification | Recovery / integration | Locators |
|---|---|---|---|---|
| 1 | V11 claims V11-063/064/065/068 and the behavior ledger (l.319) cite `S04/P0130-P0210` for photography. The photo passage is V11/S04/P0483–0525; P0130–0210 is career talk and Kaho's tuning. | MATERIAL_CORRECTION | integration (locator) | V11/S04/P0485–0492, P0517–0520 |
| 2 | V11-050/055/057/059–062/068/142/155/156 cite `S03/P0192-P0270` for win-win, only-a-club, self-removal and register. That range is gym clothes, marching and Kanade's name refusal. Win-win and `たかが部活` are at V11/S03/P0829–0841; withdrawal offers at V11/S04/P0083–0099 and P0559–0568. | MATERIAL_CORRECTION | integration (locator) | as stated |
| 3 | V11-069/071/072 cite `S03/P0350-P0420` for the secret song. That range is the Suzume/Tsubame and Kumiko–Reina talk. The secret-song episode is V11/S04/P0991–P1022. | MATERIAL_CORRECTION | integration (locator) | V11/S04/P0993–1022 |
| 4 | "Controlled standard Japanese fits a socially adaptive … character" (method doc l.52) | RIVAL_INTERPRETATION (source gives the family register) | recovery | V11/S02/P0185 |
| 5 | Voice ledger V14: "Standard-Japanese accommodation … S09 confirms". S09 has no dialect or register observation; my grep of S09 for 方言/標準語/弁 returns nothing relevant. S09 confirms behavioral self-modification, not linguistic accommodation. | REJECTED_INFERENCE (for the linguistic half only) | integration | V14/S09/P0083–0092 |
| 6 | Address by addressee: ちゃん to all peers and juniors, 君 to boys, polite only to Hashimoto and in introductions, no keigo to juniors | NEW_EVIDENCE | recovery | F1, F2 |
| 7 | One Kansai token (`やし`) in 394 turns | NEW_EVIDENCE | recovery | V11/S03/P0793 |
| 8 | Soft questions and self-minimization (V11-142; voice ledger) | INDEPENDENT_CONFIRMATION + INCREASED_SPECIFICITY (permission-question template, 9 occurrences; refusal template, 6; norm-check, 5; right-dislocation, 8; reported evaluation, 7) | recovery (templates) | F4, F5 |
| 9 | "Softness does not imply conceptual submission" (voice ledger l.464, V12) | INDEPENDENT_CONFIRMATION + ADDED_CONTEXT (already in V11: `皮肉でない…`, `たかが部活`) | integration | V11/S03/P0832–0833 |
| 10 | Group photo as "visible group inclusion" (behavior ledger l.338; char-state l.992) | INCREASED_SPECIFICITY: inclusion was negotiated (`遠慮`, then a pull, then a conditional question) and the resulting image shows an awkward smile | integration | V12/S04/P0829–0837, P1092 |
| 11 | V12-041/048 ("accepts full participation", cited S04/P0792–0843) | INCREASED_SPECIFICITY (roll-call `はい！` at P0866; silent `おめでとう` at P0881) + ADDED_CONTEXT (V14/S10/P0040–0048: she says she did not hold back but lacked Kumiko's 熱量) | integration | as stated |
| 12 | Photo aversion cause OPEN (V11-065) | PERSISTENT_LIMITATION; ADDED_CONTEXT (dislikes attention, V14/S09/P0013) | integration | — |
| 13 | Touch inventory centred on Kumiko, including the `かわろうか` finger stroke as a touch event | NEW_EVIDENCE | recovery | F10, M6 |
| 14 | Head tilt as the default question gesture (17 occurrences); instrument hugging (4) | NEW_EVIDENCE | recovery | F10 |
| 15 | Ordinary life: gym clothes / ズボラ; seated over marching; ribbon; lost-and-found; `合宿…好き`; bath suggestion; `なんでもする` | NEW_EVIDENCE | recovery | F9 |
| 16 | Bento, hair iron, headband, Tokyo Banana norm, お散歩 | ADDED_CONTEXT | integration (V14 locator index only) | F9 |
| 17 | Photography as archiving; albums; Liz philosophy; reunion and happy endings; S09 genealogy; Kanade arc and `真由先輩`; staring exercise; sata andagi; romance, comedian and clothes talk | INDEPENDENT_CONFIRMATION | integration | — |
| 18 | Written voice | PERSISTENT_LIMITATION (evidence gap) | — | F6 |
| 19 | Voice ledger Mayu entries (3 bullets per volume) omit the sentence-final profile, address system, request and refusal templates, and near-miss traps | NEW_EVIDENCE (coverage) | recovery | F3, F7 |

## 8. Open questions / recommended targeted checks

1. **Locator corrections.** Fix the three corrections in item 1–3 in the V11 claim table, `HIBIKE_V1_CLAIM_REVISION_LEDGER.md` and the behavior ledger. Check the V11-V12 checkpoint, which I did not read, for the same ranges.
2. **Kansai token.** Check whether `やし` at V11/S03/P0793 is unique across Mayu's speech in the full text. Check also whether other non-Kansai characters show similar single tokens.
3. **Tsubame photographing Mayu.** Targeted check at V12/S04/P0920–0935 for her response.
4. **Shampoo smell.** V14/S06/P0109 against V12/S03/P0149: confirm venue and year.
5. **Unread V14/S14.** Check the parts outside my ranges for further playful initiations, which would test the F8 counts.
6. **Locator indexes.** Read the V11 and V12 locator indexes to settle recovery vs. integration for the V11 and V12 items in §7.
7. **Qualification.** On voice and play, Mayu is well enough attested for a Tier A voice model in standard plain Japanese. Two things remain unsupported: written register, and speech to adult authority. Simulators should refuse or flag those requests rather than synthesize them.
