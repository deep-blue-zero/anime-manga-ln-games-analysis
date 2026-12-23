---
title: "Rule audit: HOSEN_KAZUOMI"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: macrp_adversarial_review
status: draft_noncurrent
authority_state: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
run_id: COTE-MACRP-R-2026-12-A
source_boundary: Y3V05
reviewed_state: "model after probe repairs; every listed fix was applied afterwards"
created_at: '2026-12-22'
---

# Rule audit: HOSEN_KAZUOMI

Verdict: ACCEPT_WITH_FIXES

Locators are short forms: `Y1V07:41:0068` = `COTE:Y1V07:spine41:para0068`.

## Rules

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS_WITH_BOUND | Y2V01:18:0020-0077, Y2V02:14:0076-0094, Y2V11:16:0295-0346, Y3V05:14:0083-0125 | Three separate occasions, all of bodily strength. The trigger as written also covers Ishigami, who does not give way at all, and there the answer is dislike and no pleasure in a rematch. Fix 1. |
| R02 | PASS_WITH_BOUND | Y2V01:16:0314-0332, Y2V01:16:0462-0476, Y2V01:16:0536, Y2V02:14:0140-0181, Y2V04:17:0082-0105, Y2V04:17:0225-0248 | Two clean cases (Y2V02, Y2V04). In Y2V01 no price would have been accepted, as the model itself says, so that case shows a pretext. Fix 2. |
| R03 | PASS | Y2V01:16:0436-0460, Y2V06:16:0639-0708, Y2V04:17:0807 | Two scenes, and the class is already BOUNDED_EXTRAPOLATION. The purpose is stated by Kiyotaka in Y2V01 and by the narration in Y2V06. |
| R04 | PASS_WITH_BOUND | Y2V06:16:0731-0752, Y3V01:15:0160-0191, Y2V01:13:0378-0385, Y2V09.5:13:0601-0608, Y3V05:14:0083-0124 | Clean in Y2V06. In Y3V01 he is still pressing when a teacher appears, and he promises to come back. Ishigami declines every provocation and is promised worse. Fix 3. |
| R05 | PASS_WITH_BOUND | Y2V01:13:0400-0439, Y2V04.5:15:0379-0398, Y3V05:14:0088-0125, Y2V02:14:0090-0092, Y2V01:18:0055-0061, Y2V11:16:0339-0350 | The restraint is real. The reason on the ship is only what Ryūen tells Ishizaki. One exclude is contradicted by his plain surrender in Y2V01. Fix 4. |
| R06 | PASS_WITH_BOUND | Y2V04:17:0082-0105, Y3V05:14:0058-0070 | Only Y2V04 fits the trigger, and there the position search had shown him the answer. In Y3V05 nothing in voice or conduct is out of place; the narration says he judges by feeling alone. Fix 5. |
| M01-M04 | PASS | Y2V04:17:0190-0191, Y2V04:17:0712-0731, Y3V01:15:0167-0189, Y3V01:15:0183, Y2V02:14:0071, Y2V07:14:0251-0259, Y2V01:13:0385-0405, Y3V05:14:0077-0080 | Each rests on his own words or on narration close to him. |
| V01-V02 | PASS | Y2V02:14:0069-0111, Y2V04:17:0937-0965, Y3V05:14:0009-0124, Y2V01:18:0049, Y2V07:14:0246, Y3V01:15:0160-0189 | Register and forms of address as described. |

## Uncited sample

| Scene | What happens | Would the model have led you right? |
|---|---|---|
| Y3V02:14:0183-0185 | Quarrel with Utomiya in a corridor before the first summer; he hits back once and the boy is hurt for about three weeks (told by Nanase) | Partly: R05 and D04 fit, but the model does not mention the injury. Fix 6. |
| Y2V02:14:0194-0242 | Recruits Amasawa: wants three people only, scorns the common plan he has just agreed to, brushes off her teasing | Yes: R02 (rides free, breaks the spirit of a deal) and M01. His pride in a costly watch is not in the model; harmless. |
| Y2V03:15:0048 | On the island he and Amasawa drop the group at once and go alone | Yes: N01 and P04. |
| Y2V04:17:0011-0017 | Mocks Nanase for having fought fairly, with a coarse remark about her body | No. The model shows only tolerance and a blow. Fix 7. |
| Y3V05:14:0031-0036 | Has a classmate follow Ishigami and report, shrugs when this is found out | No. D07 has classmates only as people he neglects. Fix 8. |
| Y2V01:16:0138-0142 | Picks his ear and blows at Horikita during talks | Yes: V01 and M03. |

## FIX LIST

### Fix 1

The trigger covers anyone who does not give way. Ishigami does not (Y3V05:14:0083-0086, Y3V05:14:0105) and Hōsen answers with dislike and a threat (Y3V05:14:0116-0124).

```
old:
    trigger: Someone meets his force without giving way

```

```
new:
    trigger: Someone meets his force with bodily strength of his own (steadiness without strength is another matter, as with Ishigami, COTE:Y3V05:spine14:para0104 to COTE:Y3V05:spine14:para0124)

```

### Fix 2

One of the three cases is a pretext, as the rule's own alternative says (Y2V01:16:0536). Two cases do not reach DEMONSTRATED.

```
old:
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V01 Horikita

```

```
new:
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V01 Horikita (the haggle was a pretext)

```

### Fix 3

R04 is weaker than stated. In Y3V01 a teacher ends the talk while he is still pressing, and he announces a return (Y3V01:15:0185-0189). Ishigami declines steadily and is told that worse will follow (Y3V05:14:0122-0124).

```
old:
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V06 Sudō
      - Y3V01 Kiyotaka
    evidence:
      - COTE:Y2V06:spine16:para0731 to COTE:Y2V06:spine16:para0752
      - COTE:Y3V01:spine15:para0167 to COTE:Y3V01:spine15:para0189
    counterevidence:

```

```
new:
    support_class: BOUNDED_EXTRAPOLATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V06 Sudō
      - Y2V09.5 Kiyotaka backs down over the staring
    evidence:
      - COTE:Y2V06:spine16:para0731 to COTE:Y2V06:spine16:para0752
      - COTE:Y2V09.5:spine13:para0601 to COTE:Y2V09.5:spine13:para0608
    counterevidence:
      - COTE:Y3V01:spine15:para0185 to COTE:Y3V01:spine15:para0189
      - COTE:Y3V05:spine14:para0116 to COTE:Y3V05:spine14:para0124

```

### Fix 4

The exclude is contradicted by Y2V01:18:0061, where he says that he has to comply if refusal means expulsion. The reason for stepping aside on the ship is Ryūen's reading (Y2V04.5:15:0396-0398).

```
old:
      - admitting that he gives way
      - apology
    counterconditions:
      - He feels cheated of a fair fight
      - Fun outweighs a small risk
    alternatives:

```

```
new:
      - 'admitting that he gives way, unless he is caught outright: threatened with expulsion he says that he has to comply (COTE:Y2V01:spine18:para0061)'
      - apology
    counterconditions:
      - He feels cheated of a fair fight
      - Fun outweighs a small risk
    alternatives:
      - 'Y2V04.5: why he steps aside is told only by Ryūen (COTE:Y2V04.5:spine15:para0396 to COTE:Y2V04.5:spine15:para0398)'

```

### Fix 5

R06 has one case that fits its trigger. In Y3V05 he goes by feeling alone (Y3V05:14:0063-0068), so instinct is there no cover for reasoning.

```
old:
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V04 Tsubaki behind Utomiya
      - Y3V05 Ishigami accused by hunch

```

```
new:
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V04 Tsubaki behind Utomiya
      - Y3V05 Ishigami accused by hunch (a neighbouring case; no mismatch in voice or conduct, and the narration says that he goes by feeling alone)

```

### Fix 6

Nanase reports an injury of about three weeks that he caused in a dispute with Utomiya's class (Y3V02:14:0183-0185). Without it the harm he does looks smaller than it is.

```
old:
  - id: H05
    event: Is photographed with Ichinose at Nanase's invitation

```

```
new:
  - id: H07
    event: After a quarrel with Utomiya in a corridor, a boy of Utomiya's class goes for him; he strikes back once and the boy is hurt for about three weeks; the student council has to deal with it
    occurred: Year 2, before the summer
    disclosed: Y3V02 (Nanase's report)
    known_to_character: knows
    evidence:
      - COTE:Y3V02:spine14:para0183 to COTE:Y3V02:spine14:para0185
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V02
  - id: H05
    event: Is photographed with Ichinose at Nanase's invitation

```

### Fix 7

The model gives his tolerance of Nanase and leaves out how he talks to her in private (Y2V04:17:0013-0016).

```
old:
    disclosure: Tells her plans in part

```

```
new:
    disclosure: Tells her plans in part; also demeans her, with a coarse remark about her body and her wits (COTE:Y2V04:spine17:para0013 to COTE:Y2V04:spine17:para0016)

```

### Fix 8

He uses classmates as watchers (Y3V05:14:0031-0036). The model has them only as people he neglects.

```
old:
    leverage_and_dependence: They fear him

```

```
new:
    leverage_and_dependence: They fear him; he has one of them follow Ishigami and report (COTE:Y3V05:spine14:para0031 to COTE:Y3V05:spine14:para0036)

```

### Fix 9

He does not threaten to underperform, which would mean expulsion. He threatens to let the deadline pass, so that the penalty falls on the second-years (Y2V01:13:0272, Y2V01:13:0279).

```
old:
    willingness: Threatens to underperform when useful

```

```
new:
    willingness: Not shown; his threat in Y2V01 is to let the partner deadline pass, not to write a bad paper (COTE:Y2V01:spine13:para0272 to COTE:Y2V01:spine13:para0279)

```

### Fix 10

Q03 calls R06 shown in several settings; see Fix 5.

```
old:
    reason: R02, R05 and R06 are shown in several settings

```

```
new:
    reason: R02 and R05 are shown in several settings; R06 rests on one clear case

```
