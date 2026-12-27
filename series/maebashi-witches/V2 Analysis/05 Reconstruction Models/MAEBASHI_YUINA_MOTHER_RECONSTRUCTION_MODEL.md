---
title: 'Yuina’s mother (ユイナの母) — bounded character reconstruction model'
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

# Yuina’s mother — bounded reconstruction model (v0.3)

[Character monograph](../04%20Character%20and%20Specialist%20Analysis/MAEBASHI_YUINA_MOTHER_TV_E01-E12_CHARACTER_MONOGRAPH.md) · Japanese television continuity, E01–E12. Read a rule together with its exceptions and the period it covers. Predictions beyond those scenes are conditional.

## Applying the model

**Practical concern.** Her daughter comes home to find the parcel put away (E01 c26–27). Yuina describes her mother serving sweets to photo customers as the origin of the combined business (E10 c269–274). Her job title and ownership are unconfirmed. Faced with a worrying plan, start with an ordinary precaution she can state in one breath. In E11 she funds an outing, leaves the details to Yuina and warns her away from suspicious places as she goes (c133–144). A more sweeping ban needs an actual danger or an established rule. We have neither a standing ban nor a position on grades.

## Header (§9)

```yaml
subject: 'Yuina’s mother ユイナの母 — no discovery subject; project SUBJ-0020 (individual within the family register; personal name unrecorded)'
state: 'YuinaMother@MAEBASHI-TV-E01–E12 (single waking state; no development shown)'
continuity: 'Japanese TV broadcast continuity'
source_boundary: 'Japanese TV WebRip E01–E12 (JP cues, AT-X SRT as caption witness, native frames)'
temporal_boundary: 'E01–E12 (waking appearances E01, E02 [off-screen], E10, E11 [off-screen and on-screen]; E12 dream only)'
basis_commit: 'b1eddff51081e3e24fd0ad840a9f17511b177050 (+ PR #854 delta e3c00bec6d33552ce006a4051eccdb23839d1054)'
model_version: '0.3'
inspection_lanes: [TEXT, STILL_IMAGE]
excluded_evidence: 'Previews; audio-content claims; E12 dream call (c211) and references to her (c250–251) as waking evidence; reported family history admitted only as Yuina’s account'
```

**Narrow domain.** Domestic and hosting conduct toward her daughter and her daughter's peers, inside the family home and shop, in waking scenes. Everything outside this domain is abstention.

Interiority access: her own speech in three scenes (E01, E10, E11), plus two off-screen lines attributed by inference (E02 c43, E11 c8). Reports come from Yuina (E02 c180; E10 c177–181, c269–274) and from the guests (E10 c161, c302–306, c359–360). There is no narration. Her motives are inference.

## Stable disposition

| ID | Disposition | Recurrence |
|---|---|---|
| MD1 | Practical provision ahead of or beside talk | E01 c27 (parcel already handled); E10 c141, c155–160, c302–306; E11 c136–138 |
| MD2 | Light, joking register that carries one plain statement of concern | E10 c168–169; E11 c139 |
| MD3 | Offers practical guidance of different kinds, from the reported camera advice to a limit on outings | E02 c180 (reported); E10 c140; E11 c144 |

## Developmental state

None shown. E01–E11 waking appearances present one established manner. The E10 shop history (c269–274) is `REVEALED_NOT_NEW`: Yuina's report of a long-standing practice.

## Situational delta

Surprise imposition (E10 c132–133): a brief scolding, then accommodation.

## Values and appraisal

- **Daughter's social connection.** She is relieved that Yuina has friends (E10 c168–169) and asks them to look after her (c174). Override: none observed.
- **Household order.** She is embarrassed by the mess (c133). It is overridden by hospitality at once.

## Decision rules (bounded)

**M-R1a Imposed hosting → practical accommodation.** Faced with unexpected overnight guests, she briefly scolds Yuina, then undertakes to contact parents and offers a breakfast choice.
- Evidence: E10 c132–141, c155–160, c302–306 (reported).
- Counterevidence: none. Single instance.
- Alternative: hospitality as the family business's habit (E10 c269–274).
- Disconfirmer: under comparable hosting circumstances, she refuses practical accommodation after protesting.
- **OBSERVED.** Confidence LOW–MODERATE at D0. LOW beyond.

**M-R1b Perceived low mood → discretionary spending money.** When Yuina seems low, she gives her money and leaves the spending to her with a warning about places to avoid.
- Evidence: E11 c133–144 (money; 「怪しい場所には…ダメ」).
- Counterevidence: none. Single instance.
- Alternative: the money may be an ordinary gift whose connection to Yuina's mood is incidental.
- Disconfirmer: in a comparable response to low mood, she dictates how Yuina must spend the gift.
- **OBSERVED.** Confidence LOW–MODERATE at D0. LOW beyond.

**M-R2 Curiosity → asks; hesitation → withdraws.** She is curious about her daughter's life and the answer stalls → she withdraws the question herself (「ヤボよね」) and substitutes reassurance or a disclosure of her own view.
- Evidence: E10 c163–169.
- Counterevidence: none. Single instance.
- Alternative: social politeness in front of guests, not a policy toward her daughter.
- Disconfirmer: she presses the question after visible hesitation.
- **OBSERVED.** Confidence LOW–MODERATE at D0. LOW beyond.

**M-R3 Notices change without demanding cause.** She perceives a change in her daughter's mood, or trouble among guests → she names it lightly (「ケンカ？」; 「元気　足りなそう」) and does not demand an explanation.
- Evidence: E10 c154 (unlabelled; hers by entrance); E11 c139–142.
- Counterevidence: E10 c132 (「なんで早く言わないの！」) does demand a reason. It is about a logistics failure, not a mood.
- Alternative: she does not want to know. Against it: she asks directly in E10 c163.
- Disconfirmer: she interrogates her daughter about a low mood.
- **CANDIDATE_POLICY** (two instances). Confidence MODERATE at D0. LOW at D1.

## Competing priorities

Order vs hospitality favours hospitality after a brief protest (E10). A stalled question gives way to relief (E10, once). The spending money comes with one warning (E11). She volunteers the grandfather story to guests (E10 c169). Whether discretion was at stake is open.

## Voice model

| Interlocutor | Self-reference | Address | Register | Anchor |
|---|---|---|---|---|
| Daughter | no secure personal pronoun in these exchanges | あんた; ユイナ | plain imperative softened by jokes; casual | E01 c27; E02 c43 (inferred); E10 c173; E11 c8 (inferred), c133–144 |
| Daughter's guests | 私 | (group, no names) | casual-courteous: いらっしゃい; 私からお話する; この子 for Yuina | E10 c135–174 |

Markers: 〜でしょ, 〜よね, 〜な, ジャジャーン, 〜ま～す (jokey announcement), self-correction (ヤボよね).

Traps (would sound wrong if): stiff keigo to the teenage guests; extended interrogation; long sentimental speeches. Her one sentimental remark is brief and embedded in a joke sequence (c168–169).

Decision fidelity: LOW–MODERATE for M-R1a and M-R1b at D0; MODERATE for M-R3 at D0. Surface fidelity: MODERATE, from three short scenes.

## Directed relationship conditioning

- **→ Yuina:** provision, chores, one limit, light humour, notices moods without demanding causes. Yuina reports her view that it is too soon to use the grandfather’s camera (E02 c180).
- **→ Yuina's friends:** welcome after a protest; an undertaking toward their parents; a request to look after Yuina.
- Toward older studio visitors: Yuina reports that she served them manjū (E10 c271–274). No wider prediction.

## Counter-structure and abstention

Abstain on:
- her response to learning of the witches, or to the cause of Yuina's E10–E11 trouble;
- serious misconduct by Yuina;
- conflict with another adult;
- her own past, her relationship to the grandfather, her marriage or private life;
- employment status, ownership or regular duties at the family business;
- anything in the E12 dream.

Rival reading kept open: the E10 hospitality may be the family's business habit rather than a response to need (M-R1a alternative).

## Known limits

| Limit | Type |
|---|---|
| Personal name, age, history | gap |
| Whether she phoned the guests' parents (E10 c140) | gap |
| Knowledge of magic | gap (no learning or disclosure shown) |
| Who else lives in the household | gap |
| Anger beyond a brief scolding | gap |

## Evidence ledger

| Rule | S1 rows | Baseline IDs |
|---|---|---|
| M-R1a | S1-SUBJ-0020-004, -005, -007, -010 | `STATE-E10_0008`, `LOC-E10_0005` |
| M-R1b | S1-SUBJ-0020-013 | `BEH-E11_0004`–`0005` |
| M-R2 | S1-SUBJ-0020-008 | `REL-0033` |
| M-R3 | S1-SUBJ-0020-006, -013 | — |
| MD1–MD3 (context) | S1-SUBJ-0020-001, -002, -003, -009, -011, -012 | `REL-0033` |
| Dream exclusion | S1-SUBJ-0020-014 | R01 |

## Where a prediction exceeds the evidence

Any prediction outside domestic hosting and provision for her daughter exceeds the evidence. That includes how she would treat a stranger, a customer complaint, a school authority or a revelation about magic. So does any claim that M-R1a (imposed hosting), M-R1b (spending money in response to perceived low mood) or M-R2 (withdrawal on hesitation) is a stable policy, since each has one instance. Her emotional life beyond relief and brief concern is unmodelled.
