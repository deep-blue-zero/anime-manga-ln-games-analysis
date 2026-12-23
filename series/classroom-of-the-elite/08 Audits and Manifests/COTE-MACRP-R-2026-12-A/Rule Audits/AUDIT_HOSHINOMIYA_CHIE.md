---
title: "Rule audit: HOSHINOMIYA_CHIE"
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

# Rule audit: HOSHINOMIYA_CHIE

**Verdict: ACCEPT_WITH_FIXES**

Reviewer A. Rule verdicts: 10 PASS, 4 PASS_WITH_BOUND. Locators in the table are shortened to volume:spine:paragraph.

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS | all cited, plus Y1V11:15:0594-0678 | Narration (Y1V11:12:0102) confirms calculation; Kiyotaka's readings of motive are his. |
| R02 | PASS | all cited | Her misreading of restraint is narrated from her side (Y2V12.5:11:0062-0063). Two states of the friendship are kept apart by X01. |
| R03 | PASS_WITH_BOUND | all cited | One evening; correctly OBSERVED. Bound: Chabashira, before witnesses. |
| R04 | PASS_WITH_BOUND | all cited, plus Y3V02:17:0055-0106 | Bound: the open bribe is one scene in Y2V12; lesser irregular means go on in Y3V02 (Fixes 1 to 4). |
| R05 | PASS | all cited | Two separate years' scenes. In Y2V12.5 she leaves no choice, only in Y2V05. |
| R06 | PASS_WITH_BOUND | all cited | One scene; that Ichinose "needed release" is the model's judgement, not shown. |
| R07 | PASS_WITH_BOUND | all cited | Bound: friends or a remark in passing. Formal accusation gets denial (Fix 6). |
| M01 | PASS | all cited | Own monologue. |
| M02 | PASS | all cited | Y1V02 is Ichinose's report of her habitual remark. |
| M03 | PASS | all cited | Correctly INFERRED. |
| V01 | PASS | all cited |  |
| V02 | PASS | all cited |  |
| V03 | PASS | all cited |  |
| V04 | PASS | all cited |  |

## Uncited sample

- COTE:Y1V03:spine17:para0002 to COTE:Y1V03:spine17:para0011: teases Kiyotaka about love on the beach until Chabashira threatens to report her. R01 leads right; her post as health teacher is stated here and is missing from the model (Fixes 7, 8).
- COTE:Y1V02:spine36:para0037 to COTE:Y1V02:spine36:para0050: slips out to ask whether she may sit in on Sudō's hearing. Right (R01).
- COTE:Y1V11:spine15:para0594 to COTE:Y1V11:spine15:para0678: takes Kiyotaka's hand, talks at length of dormitory couples, then shows that she was sounding him out before the exam. Right (R01).
- COTE:Y1V11:spine20:para0030 to COTE:Y1V11:spine20:para0035: offers the two commanders a break and water. Plain kindness the rules do not lead to; the closing note ("does not license treating all her warmth as false") covers it.
- COTE:Y2V10:spine16:para0868 to COTE:Y2V10:spine16:para0887: Ryūen pushes her off the platform and orders her about; she protests mildly and enters his names. Right (V01), with no rule for it.
- COTE:Y3V01:spine18:para0338 to COTE:Y3V01:spine18:para0360: cannot hide the win from her face. Partly right: the model has her as a controlled front, but M02 and R05's counterevidence point the right way.
- COTE:Y3V02:spine17:para0065 to COTE:Y3V02:spine17:para0077: the lure and the arm. Would have misled for Year 3 (Fixes 1 to 3, 5).

## Boundary question

Asked AS_OF Y2V12; see `validation/boundary/HOSHINOMIYA_CHIE.jsonl`.

## FIX LIST

### Fix 1
In Y3V02, with the alliance made and cheating disowned, she lures Ayanokōji to a corridor by a false message through Ichinose, presses against him and takes his arm unasked where cameras record, which he reads as an attempt to spoil his class's conduct score and she denies (COTE:Y3V02:spine17:para0067 to COTE:Y3V02:spine17:para0084), then asks him to hand her class first place (COTE:Y3V02:spine17:para0086 to COTE:Y3V02:spine17:para0088). The rule cites part of this scene but says that better chances end the irregular means. The narration says she is restrained only up to a point (COTE:Y3V02:spine17:para0082).

```
old:
  counterconditions: ["Chances improve lawfully: she drops cheating", "Colleagues are watching", "The irregular offer comes from him, after the loss: she suspects a trap and refuses"]
```

```
new:
  counterconditions: ["Chances improve lawfully: she says she drops cheating, but in Y3V02 still tries an underhand trick on Ayanokōji (his reading; she denies it) and asks him to rig first place; naming Chabashira stops her for the time", "Colleagues are watching", "The irregular offer comes from him, after the loss: she suspects a trap and refuses"]
```

### Fix 2
Same scene. "Will fight fairly" is a promise to Chabashira (COTE:Y2V12.5:spine22:para0049), not a description of Y3V01 to Y3V03.

```
old:
  self_conception: "Will fight fairly; will still not let Sae graduate a Class A"
```

```
new:
  self_conception: "Has promised to fight fairly, though Y3V02 shows her still trying tricks; will still not let Sae graduate a Class A"
```

### Fix 3
Same scene: the resolution leaves the promise standing as conduct.

```
old:
- {id: X02, against: R04, conduct: "Promises fairness though her class is last", resolution: "Her chances have just improved through a transfer", evidence: ["COTE:Y2V12.5:spine22:para0022 to COTE:Y2V12.5:spine22:para0049"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
```

```
new:
- {id: X02, against: R04, conduct: "Promises fairness though her class is last", resolution: "Her chances have just improved through a transfer; the promise is not fully kept in Y3V02", evidence: ["COTE:Y2V12.5:spine22:para0022 to COTE:Y2V12.5:spine22:para0049", "COTE:Y3V02:spine17:para0065 to COTE:Y3V02:spine17:para0088"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
```

### Fix 4
"Raises the offer when refused" hides what the offer was: a teacher touches a pupil's ear and hints at her body (COTE:Y2V12:spine14:para0435 to COTE:Y2V12:spine14:para0439), which she later names herself (COTE:Y2V12.5:spine15:para0143). H03 says it; the rule a user applies does not.

```
old:
  response_family: ["asks the strongest opponent to give way", "raises the offer when refused", "vague threat on leaving"]
```

```
new:
  response_family: ["asks the strongest opponent to give way", "when refused, raises the offer from exam information to a sexual hint with an uninvited touch, an abuse of her position over a pupil (recorded, not to be extended)", "vague threat on leaving"]
```

### Fix 5
"Blunter with him than is fitting" is too mild for repeated uninvited touching of a pupil: COTE:Y1V01:spine25:para0263 to COTE:Y1V01:spine25:para0265, COTE:Y2V12:spine14:para0436, COTE:Y3V02:spine17:para0070 to COTE:Y3V02:spine17:para0076 (教師としてはあるまじき行為, in his narration).

```
old:
- {id: D03, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "Guarded; bargains with him as a danger that may be hired", leverage_and_dependence: "He can report her and steers her by information", disclosure: "Blunter with him than is fitting", refusal_capacity: "Yields when he names Chabashira", modifies: ["R01", "R04"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V11:spine20:para0382 to COTE:Y1V11:spine20:para0387", "COTE:Y2V12:spine14:para0411 to COTE:Y2V12:spine14:para0449", "COTE:Y3V02:spine17:para0082 to COTE:Y3V02:spine17:para0104", "COTE:Y3V05:spine12:para0980 to COTE:Y3V05:spine12:para0983"]}
```

```
new:
- {id: D03, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "Guarded; bargains with him as a danger that may be hired", leverage_and_dependence: "He can report her and steers her by information", disclosure: "Blunt, and repeatedly touches him uninvited, which he resists, avoids or lets pass and calls improper for a teacher", refusal_capacity: "Yields when he names Chabashira", modifies: ["R01", "R04"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V11:spine20:para0382 to COTE:Y1V11:spine20:para0387", "COTE:Y2V12:spine14:para0411 to COTE:Y2V12:spine14:para0449", "COTE:Y1V01:spine25:para0263 to COTE:Y1V01:spine25:para0265", "COTE:Y3V02:spine17:para0070 to COTE:Y3V02:spine17:para0076", "COTE:Y3V02:spine17:para0082 to COTE:Y3V02:spine17:para0104", "COTE:Y3V05:spine12:para0980 to COTE:Y3V05:spine12:para0983"]}
```

### Fix 6
Her longest response to exposure is missing. Confronted by three colleagues she feigns not to understand, asks for proof, suggests they are framing her, dares them to report her and calls it a joke a child took seriously (COTE:Y2V12.5:spine15:para0342 to COTE:Y2V12.5:spine15:para0365). The passage is filed only as counterevidence.

```
old:
  response_family: ["mirror, joke or drink as excuse", "a silent nod", "calls herself the lowest"]
```

```
new:
  response_family: ["mirror, joke or drink as excuse", "a silent nod", "calls herself the lowest", "accused of a breach by colleagues: denies it, demands proof, dares them to report her and shifts the misunderstanding onto the pupil"]
```

### Fix 7
Her ordinary post is nowhere in the model: she normally works as the school's health teacher, 星之宮先生は普段、保健医をしている, so pupils of other classes seldom meet her in lessons (COTE:Y1V03:spine17:para0004). A scene builder would otherwise put her in front of a lesson.

```
old:
  role: "Popular teacher with a class ahead of Chabashira's"
```

```
new:
  role: "Popular homeroom teacher with a class ahead of Chabashira's; her ordinary duty is school health teacher (保健医)"
```

### Fix 8
Locator for Fix 7.

```
old:
  evidence: ["COTE:Y1V04:spine23:para0026", "COTE:Y1V11:spine12:para0102", "COTE:Y1V11:spine12:para0123 to COTE:Y1V11:spine12:para0140"]
```

```
new:
  evidence: ["COTE:Y1V03:spine17:para0004", "COTE:Y1V04:spine23:para0026", "COTE:Y1V11:spine12:para0102", "COTE:Y1V11:spine12:para0123 to COTE:Y1V11:spine12:para0140"]
```

### Fix 9
"Asks for a shoulder" is softened: she lays her head on Mashima, hugs his arm, asks to go to his room and is pulled off by force after he refuses (COTE:Y2V04.5:spine16:para0358 to COTE:Y2V04.5:spine16:para0372).

```
old:
- {load: "The old exam is announced again", observed_change: "Drinks fast, shouts, pulls a hair, asks for a shoulder", recovery: "Returns to joking the same night; hung over later", singular: true, evidence: ["COTE:Y2V04.5:spine16:para0289 to COTE:Y2V04.5:spine16:para0373", "COTE:Y2V04.5:spine16:para0512 to COTE:Y2V04.5:spine16:para0521"], span: {valid_from: "Y2V04.5", valid_until: "Y2V04.5", closed_by: "Y2V05", evidence_through: "Y2V04.5"}}
```

```
new:
- {load: "The old exam is announced again", observed_change: "Drinks fast, shouts, pulls a hair, presses herself on Mashima until he pulls her off", recovery: "Returns to joking the same night; hung over later", singular: true, evidence: ["COTE:Y2V04.5:spine16:para0289 to COTE:Y2V04.5:spine16:para0373", "COTE:Y2V04.5:spine16:para0512 to COTE:Y2V04.5:spine16:para0521"], span: {valid_from: "Y2V04.5", valid_until: "Y2V04.5", closed_by: "Y2V05", evidence_through: "Y2V04.5"}}
```
