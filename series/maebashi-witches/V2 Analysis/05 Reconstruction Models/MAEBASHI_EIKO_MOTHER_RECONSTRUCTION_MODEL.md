---
title: 'Eiko’s mother (栄子の母) — bounded character reconstruction model'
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

# Eiko’s mother (栄子の母) — bounded character reconstruction model

[Character monograph](../04%20Character%20and%20Specialist%20Analysis/MAEBASHI_EIKO_MOTHER_TV_E01-E12_CHARACTER_MONOGRAPH.md) · Japanese television continuity, E01–E12. Read a rule together with its exceptions and the period it covers. Predictions beyond those scenes are conditional.

## 1. Header (§9)

```yaml
subject: Eiko's mother (栄子の母); no discovery ID; project SUBJ-0021
state: EikoMother@MAEBASHI-TV-E01–E12 (two sub-states, §3)
continuity: Japanese TV broadcast continuity
source_boundary: Japanese TV WebRip E01–E12; AT-X-labelled SRT as caption witness; hearings only as attributed
temporal_boundary: E01–E12 (recollection E01, E09; voice E10, E11; partly seen E12)
basis_commit: b1eddff51081e3e24fd0ad840a9f17511b177050 (+ PR #854 delta e3c00bec6d33552ce006a4051eccdb23839d1054)
model_version: '0.2'
inspection_lanes: [TEXT, STILL_IMAGE]
excluded_evidence:
  - next-episode previews
  - audio-content claims (the handle "rattle", the "unlock" sound, timbre match DIV-E12-011) except as attributed
  - recollection images as waking events; the E01 attribution of c250 is carried only as inference
```

**Domain.** Conduct toward Eiko at or about the bedroom threshold, and about Eiko's marks and university choice. Nothing outside it is modelled.

**Interiority access.** The strongest evidence is her own speech, including stated worry (E12 c162). Eiko reports parental opposition (E09 c148). The mother's face is visible in the distant reverse shots at E12 09:22 and 09:31, insufficient for a reliable account of her inner response.

**Attribution basis (R30, corrected by the reverse shot).** The E10 exchange includes Eiko's address to her mother. E11–E12 add お母さん, 栄子, continuity, AT-X labels on Eiko's earlier replies and E12 views of the woman at the door. AT-X #161 labels neither final turn. The E01 directive (c250) is hers by inference from the faceless woman (11:05.5–11:08), the E09 05:27 sync and E01 credits. E12 credits omit her.

## 2. Stable disposition

| Disposition | Recurrence | Rows |
|---|---|---|
| Familiar address to Eiko, including bare name and あなた | E10 c111, E11 c355, E12 c159/c162. The invitation to talk includes ましょう | S7-MOTHER-006, 009, 013 |
| Challenges a plan in terms of a result or an appeal to reality. A recalled commuting condition may also be hers | E10 c114–115, E11 c358 and E01 c250 by inference | S7-MOTHER-001, 007, 009 |
| Two attempts after one dispute include admission of excess | E11 c356 and E12 c160–161 | S7-MOTHER-009, 013 |

## 3. Developmental states

| State | valid_from | valid_until | Change-cause tags |
|---|---|---|---|
| M-A. Directive stance | E01 (recalled) | E12 09:07 | KNOWLEDGE (aware of an unsatisfactory result in E10, no evidence she saw E11's E sheets), RELATIONSHIP strained |
| M-B. Listening stance | E12 09:07 | E12 09:31 | RELATIONSHIP; cause UNRESOLVED |

## 4. Values and appraisal

- Eiko's future, as she sees it. It is measured by marks and bounded by commuting distance (inferred). Override shown: in E12 her worry is voiced without a measure.
- Openness. Concealment is a fault (隠すほうが悪い). Override: none shown.

## 5. Decision rules

**M-R1. When discussing Eiko’s plans in M-A, she can challenge their feasibility or prescribe a limit. Concealment is specific to E10.**
- **Evidence and response.** In E10 c111–115 she first registers surprise, then faults concealment and challenges the ambition in light of a mock result. E11 c357–358 proposes discussion and directs Eiko to face reality without naming a mark or a new concealment. The recalled E01 c250 limits distance by inferred attribution. No resistance is shown there (S7-MOTHER-001, 007, 009).
- State: M-A.
- Counterevidence: E12 c159–162 (no directive).
- **Alternative.** Worry, stated in E12 c162, may also motivate the earlier challenge. A practical concern or disapproval could produce a similar directive. Her reasons remain untested.
- Disconfirmer: a state M-A response to a bad result that first asks what Eiko wants.
- **Status.** CANDIDATE_POLICY through E12 09:07. MODERATE at D0 for challenging feasibility in M-A. LOW at D1 for a comparable exchange. Abstain on later marks.

**M-R2. During this unresolved family dispute she twice returns to the door and admits saying too much.**
- Evidence: E11 c356; E12 c160–161. S7-MOTHER-009, 013.
- **Response and stakes.** In E11 an admission precedes a proposal and directive about the future. In E12 explicit ごめん and the admission lead into stated worry and space for Eiko's answer. Repair and continued direction can coexist. Whether she knew of the E11 departure or why her wording changed remains open.
- **Disconfirmer.** On another approach within this dispute, she denies having gone too far and declines to reopen the conversation.
- **Status.** CANDIDATE_POLICY for renewed attempts within the same dispute. MODERATE at D0, LOW at D1. Abstain on another clash or which form follows.

**M-R3. After her apology and statement of worry, Eiko gives an intention and a personal reason → one minimal acknowledgement, no further challenge shown.**
- **Evidence and limits.** E12 c165–167. The mother appears to answer そう by turn order (AT-X #161, both turns unlabelled). She hears why Eiko wants to persist. Her response to the earlier wish to help people, and her support for a specific plan, remain unknown (S7-MOTHER-015).
- Alternative explanation: a pause before a later argument, offscreen. This cannot be excluded.
- **Disconfirmer.** A comparable exchange in M-B that immediately challenges Eiko's stated reason. A later disagreement would test durability only.
- Status: OBSERVED. Valid E12 09:30 only. Confidence LOW beyond D0.

**What the model does not claim.** It does not claim that her E12 wording opened the door. The door opens from inside during the end of c162. Her back is to the viewer at 09:20 as she faces Eiko. The shot of the door's lower edge does not show her gaze during the opening. The cause is open: Eiko's own change at 08:20–09:03, the conversation, and the song (R20, ALT-E12-008). It also does not claim that the E11 directive caused Eiko's exit. Eiko's chair is empty from 19:31, before the knock (c357, 19:33.01) and the directive (c358, 19:35.70) (R17; new inspection E11 19:26–19:43).

## 6. Competing priorities

| Conflict | Which wins |
|---|---|
| Directing Eiko vs repairing the relationship | E11: both voiced, directive last. E12: repair, no directive. Why: **cannot tell**. |
| Privacy vs inspection | E10: inspection (the bin search, as accused). Beyond E10: untested. |

## 7. Voice model

| Mode | Attested forms |
|---|---|
| Self-reference | お母さん (E11 c356; E12 c162); no 私 attested |
| Address | 栄子 (bare); あなた (E10 surprise, c111) |
| Directive | しなさい (E01, inferred speaker); べきよ (E11); ～ましょう (E11) |
| Challenge | よく…言えたもんだね (E10) |
| Apology | 言いすぎた (E11, E12); ごめん (E12) |
| Acknowledgement | そう (E12) |
| Turn-taking | E10 interleaves surprise and rebuttal with Eiko's protest. E11 proceeds without a captioned reply. E12 alternates with うん and leaves room for Eiko's explanation |

**Surface limits.** 栄子ちゃん and elaborate formal address are unattested. The familiar manner allows 話しましょう. A further directive in E12 would change the observed exchange, while the brevity of her lines does not rule out a fuller explanation elsewhere.

Caption text only; no tone or timbre claim. Decision fidelity rests on M-R1 to M-R3; surface fidelity on this table.

## 8. Directed relationship conditioning

- **Mother → Eiko.** Possible commuting condition (E01), reported parental opposition (E09), alleged intrusion and challenge over the result (E10), admission and directive (E11), apology and worry, then acknowledgement (E12).
- No other relationship is shown (gap).

## 9. Counter-structure and abstention

**Counterexamples:** E12 (against M-R1 as permanent); E11 (against reading the admission as automatically leading to repair).

**Abstain:**
- Her response to a new bad result after E12.
- Funding of medical school.
- Her view of Eiko's helping motive, which Eiko never tells her.
- Her conduct with anyone else.
- Her occupation, household and pleasures.
- Whether the E12 change endures.
- Anything built on the E01 attribution beyond the commuting condition.

## 10. Known limits

| Limit | Type |
|---|---|
| Offscreen in E10–E11. Hand and back views in E12, followed by a distant frontal view | evidence-backed at E12 09:06, 09:20, 09:22 and 09:31 |
| Hears a reason for continuing but is not shown hearing the earlier helping motive | evidence-backed in E12 c165–166 compared with c111–113 |
| Reasons for the commuting condition; finances; father; occupation | gap |
| Speaker of E01 c250 | gap (inference) |
| Any waking scene after E12 09:31 | gap |

## 11. Confidence and distance

| Rule | Status | Confidence | Distance |
|---|---|---|---|
| M-R1 | CANDIDATE_POLICY | MODERATE at D0, LOW at D1 (M-A) | D0–D1 |
| M-R2 | CANDIDATE_POLICY | MODERATE at D0, LOW at D1, OPEN on form | D0–D1 |
| M-R3 | OBSERVED | LOW | D0 |

## 12. Evidence ledger

| Rule | Finding rows (S7) | Baseline IDs | Rulings / new inspection |
|---|---|---|---|
| M-R1 | MOTHER-001, 004, 005, 007, 009 | BEH-E10_0009, REC-E10-003, ETH-0039, ETH-0044, MUS-E01_0013 | R30 |
| M-R2 | MOTHER-009, 010, 013 | REL-0034, ETH-0044 | R17; new E11 19:26–19:43 |
| M-R3 | MOTHER-013, 014, 015, 016 | REL-0034, STATE-E12_0002, REC-E12-007, DIV-E12-011 | R20, R30 |

## 13. Where a prediction exceeds the evidence

- Predicting that she is now a listener in general. M-B rests on one conversation of about 25 seconds.
- Predicting the form of her next apology. Two instances, two different forms, and no shown reason.
- Assigning causal power to her words over Eiko's door, in either episode.
- Inferring an emotional verdict from the small face at 09:22 or 09:31, or a gaze from the floor insert during the opening. Tone is outside the available lanes.
- Anything about her outside the threshold domain (D2–D3). The model abstains.
