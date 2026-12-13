---
title: 'Mitsumata Yayoi (三俣弥生) — bounded reconstruction model'
series: MAEBASHI
artifact_type: character_reconstruction_model
generation: V2
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
mutable_in_place: true
run_id: MAEBASHI-MACRP-R-2026-12-A
---

# Mitsumata Yayoi — bounded reconstruction model

[Character monograph](../04%20Character%20and%20Specialist%20Analysis/MAEBASHI_YAYOI_TV_E01-E12_CHARACTER_MONOGRAPH.md) · Japanese television continuity, E01–E12. Read a rule together with its exceptions and the period it covers. Predictions beyond those scenes are conditional.

## Header (§9)

```yaml
subject: Mitsumata Yayoi (三俣弥生), individual within SUBJ-0015 (joint entry with Taizo; no discovery ID)
state: Yayoi@MAEBASHI-TV-E01–E12
continuity: Japanese TV broadcast continuity
source_boundary: Japanese TV WebRip E01–E12; AT-X SRT as caption witness
temporal_boundary: E07–E08 (decisions); E10 report-insert cameo
basis_commit: b1eddff51081e3e24fd0ad840a9f17511b177050 (baseline) + PR #854 delta e3c00bec6d33552ce006a4051eccdb23839d1054
model_version: '0.2'
inspection_lanes: [TEXT, STILL_IMAGE]
excluded_evidence: previews, audio-content claims, E08 song imagery as waking events, Taizo's labelled c320 and c338, his self-reference at E08 c381, and uncertain-speaker turns at E07 c367–369 as evidence of Yayoi's speech
```

**Interiority access.** E07 c325, c332, c337 and c364 have 弥生 labels. Self-naming supports c365. The assignment at c366 is probable. Speaker attribution at c367–369 is unresolved. E08 c122 (AT-X #64) identifies her bath call. Dinner, play, bedtime, the door and whisper are shown. Yuina relays the children’s reason (c403–405) and Choko reads their situation (c410). No private monologue.

## Stable disposition (thin)

| ID | Disposition | Recurrence |
|---|---|---|
| SD1 | Frank, playful speech to the sister she believes is present | E07 c325, c332, c337 (one meal) |
| SD2 | Takes the initiative in play and at thresholds | E07 c364–366; E08 15:30–15:32 (opens the door holding Taizo's hand); E08 16:33 (whispers first) |
| SD3 | Enthusiasm for the witches, known through her sister's stories | E07 c365 (`最強にかわいいアズアズ`); E08 c363 (speaker one of the children) |

## Developmental and knowledge states

| State | valid_from | valid_until | Content | Cause |
|---|---|---|---|---|
| YS-A | E07 14:50 | Through dinner and game | Treats Yuina as her sister. The end of the substitution from her perspective is unseen | KNOWLEDGE |
| YS-B | E08 15:32 | E08 19:32 | Learns the stories were true; does not recognize transformed Choko | KNOWLEDGE |
| YS-C | — | — | Whether she ever learns that Choko is a witch; her knowledge of the family's finances | UNRESOLVED |

## Decision rules

### YA-R1 Familiar home + her sister → frank critique and direction of play

- **Rule.** Trigger: a home meal or free time with the sister she believes is present. Stakes: low; ordinary. Likely response: names what is wrong plainly (`でかすぎ`, `入ってな～い`, `下手くそ`) and proposes or casts games, choosing her own favoured part.
- **Evidence.** E07 c325, c332, c337 and c364 (labelled). Self-casting at c365, probable grandmother assignment at c366. At c367–369 she may propose Yuina for Taizo and receive a refusal, or Yayoi may cast all the parts herself. The speakers are uncertain. E08 c122 adds everyday coordination with the real Choko.
- **Counterevidence.** None.
- **Alternative.** One lively evening; no stable trait. The two scenes are one evening.
- **Disconfirmer.** Deference or silence in a comparable home setting.
- **Status, confidence, distance.** OBSERVED for meal criticism and game casting, once each in a single evening. Moderate at D0 for labelled turns, low for D1 recurrence. Abstain on criticism beyond the family.

### YA-R2 Another's visible distress + a wish to spend → confer privately with Taizo, then a benefit for the other

- **Rule.** Offered a wish in the presence of a crying Kyoka, Yayoi whispers to Taizo before the apprentices join. His assent is independent. Their stated target is relief for Kyoka. Pleasing their sister is also part of the reason Yuina relays. The whisper’s wording and the idea’s origin remain open.
- **Evidence.** E08 16:33–16:35 whisper; c381 Taizo's assent; c403–405 Yuina's relay `2人が言ってた`.
- **Counterevidence.** None.
- **Alternatives.** (a) Taizo or both together conceived the wish, and Yayoi only voiced it to him. (b) The motive was mainly to please Choko, with Kyoka as the means (the relay names both).
- **Disconfirmer.** Spending such a chance on herself or the household, or announcing it without conferring.
- **Status, confidence, distance.** OBSERVED (one occurrence). LOW–MODERATE at D1. LOW at D2.

### YA-R3 The witches or her sister's stories come up → recognition and enthusiasm

- **Rule.** Hearing and retelling witch stories can prompt enthusiastic play and a preferred role. At the shop she joins a delighted recognition scene. Identification of characters by name can coexist with missing her sister’s identity.
- **Evidence.** E07 c364–365; E08 c359, c363–364 (one child's lines; the speaker is not always labelled).
- **Disconfirmer.** Indifference or fear on meeting the witches.
- **Status, confidence, distance.** OBSERVED. LOW–MODERATE at D1.

## Competing priorities

- **Frankness vs affection toward her sister.** Both appear in one evening (critique, then play). **Cannot tell** whether criticism would soften if her sister looked hurt. No such moment is shown.
- **Pleasing her sister vs helping the stranger.** In E08 the two coincide, by the relayed reason. **Cannot tell** which would win if they diverged.

## Voice model

| Mode | Attested | Anchors |
|---|---|---|
| Home, to her sister, critique | `ニンジン でかすぎ！`; `お肉は 全然入ってな～い！`; `ねぇね 今日 料理下手くそ～` | E07 c325, c332, c337 |
| Home, proposing play | `お姉ちゃ～ん 魔女ごっこしよう！`; `弥生は 最強にかわいいアズアズね` | E07 c364–365 |

- **Self-reference.** 弥生. **Address.** ねぇね, お姉ちゃん.
- **Voice limits.** タイちゃん as self-name belongs to Taizo. Yayoi’s use of that name for him is a different, open question. Neither 私 nor formal speech is established by this sample.
- **Plausible but unattested.** Speech at school and to her mother. The children ask their grandmother for a book at E08 c126, with individual turns unlabelled.
- **Fidelity.** Strongest for the labelled dinner lines and the sequence of play. Close variants are uncertain. E08 c122 adds a routine report before Taizo echoes her and Choko answers.

## Directed relationship conditioning

- **Yayoi → (perceived) sister.** Critique plus play.
- **Yayoi → Taizo.** May propose a part he refuses, holds his hand at the shop door and whispers to him before others ask. Taizo’s E08 assent shows an independent choice.
- **Yayoi → grandmother.** Includes her (probable line).
- **Yayoi → Kyoka.** A benefit via the shared wish.
- **Taizo is modelled separately.** His assent and his lap request are not Yayoi's. The apparent self-casting and `バカだもん` at E07 c367–369 remain unattributed.

## Counter-structure and abstention

Decline to predict in the following:

- conduct at school;
- with peers her own age;
- extended conflict with Taizo beyond a possible brief disagreement over a part;
- any wish for herself;
- her understanding of the household's hardship or money;
- grief for her father;
- reactions on learning that Choko is a witch;
- anything from the E08 song stage.

## Known limits

| Limit | Type |
|---|---|
| Who conceived the E08 wish | gap |
| Content of the whisper as spoken | gap (withheld until Yuina's relay) |
| Unlabelled lines c326, c366, c367–369, c383 | gap (uncertain attribution) |
| Knowledge of the substitution and of Choko's witch identity | unaware of the substitution during E07 dinner and play; does not recognize transformed Choko in E08; subsequent knowledge unresolved |

## Evidence ledger

| Rule | Finding rows (S4 unless noted) | Baseline IDs |
|---|---|---|
| YA-R1 | YAYOI-002, 003, 004, 005, 008, 009, 010; S1-SUBJ-0001-021 | LOC-E07_0010, LOC-E07_0011 |
| YA-R2 | YAYOI-014, 015, 016, 017; CHOKO-036, 037 | REC-E08-012; ENC-E08_0001; STATE-E08_0007 |
| YA-R3 | YAYOI-008, 009, 012, 013 | LOC-E08_0011 |
| Exclusions | YAYOI-001, 007, 011 (Taizo) | — |

## Where a prediction exceeds the evidence

- Treating her as the author of the E08 wish exceeds the evidence. She whispered first; the content and its origin are not shown.
- Generalizing "frank critic" to people outside the family is D2 and has no support.
- Anything about how she experiences the household's hardship exceeds the evidence. The only statement about it is Choko's judgment (E08 c410).
- D3 uses (school, later childhood) should be declined.
