---
title: "Rule audit: NANASE_TSUBASA"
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

# Rule audit: NANASE_TSUBASA

**ACCEPT_WITH_FIXES**

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS_WITH_BOUND | Y3V05 17:120-203; Y2V04 13:16-28, 536-561 | One scene, graded as one, and the reasoning about the trap is rendered fairly. What is left out is how she got in: she came back, pretended to see something wrong behind the teacher, and ran when he turned (17:177-186). "Cross the line in person, accept the penalty" reads as open disobedience. Y2V04 13:19-25 (standing in front of him) shows guarding, not a missing person. |
| R02 | PASS_WITH_BOUND | Y2V04 13:36-49; Y2V04.5 15:454-462, 546-552; Y2V04.5 12:275-281; Y3V04 15:150-156; Y3V05 16:318-330 | Only the secret position search in Y2V04.5 answers a refusal by him. In Y2V04 she had simply kept a sighting to herself, and the Year 3 plans were never put to him to be forbidden. The conduct is one pattern, but the trigger as written covers one of the three occurrences. |
| R03 | PASS | Y2V01 18:122-129; Y2V08 12:552-603; Y3V05 14:145-151, 260-266; Y3V02 19:190-196; Y2V04 17:12-24; Y2V01 15:382-435; Y2V04.5 15:492-526 | Non-answers near to truth are her usual way. Two fluent false fronts (the pretended bid to lead her class, the approach to Hōsen) and a flat denial to Horikita are listed against it, so the reader is warned. |
| R04 | PASS | Y2V01 13:397-416; 16:528-544; Y2V04.5 15:420-455; Y2V02 14:212-240; Y2V01 18:111-120; Y2V04.5 15:518-529 | The late intervention and the complicity before it are both stated. In Y2V02 she had just challenged Amasawa to try her, so catching the slap is weak support for "protest". |
| R05 | PASS_WITH_BOUND | Y3V02 18:258-290; Y3V04 15:194-239; Y3V05 14:234-270, 310-316; 16:272-337, 384-428 | The four approaches are real. The error line, that she "does not see" the pressure, is not in the text and is contradicted: she tells Amasawa she will go to Horikita behind her back if stopped (16:331), makes deletion of the secret film wait on being heard (16:333, 426), warns Shiraishi she will turn to her schoolmates, which Shiraishi calls a threat (18:277-278), and links Amasawa's rescue from being sold abroad to cooperation (15:221-233). |
| R06 | PASS_WITH_BOUND | Y2V04 13:205-233; Y2V04.5 15:454-459, 492-552; Y3V04 15:49-76; Y3V05 16:430-436; 17:281-290 | Amasawa and Ishigami fit. With Utomiya she reports the name but insists there is no proof and opposes going after him, and she had two suspects in hand (15:458). "Gather evidence alone" hides that she got the name by frightening Kurachi with Ryūen's and Hōsen's fists. |
| R07 | PASS_WITH_BOUND | Y2V02 13:26-35; Y2V03 21:239-276; Y3V05 16:305-314, 423-429; 17:239-246; Y3V04 15:49-57; Y2V01 18:111-117 | Full apology with an offer to pay is shown to Ayanokōji only. The film is admitted, not apologised for, and its deletion is delayed. The night after the staged stabbing she explains her part with no sign of guilt; that belongs beside the Y3V04 counterexample. |

Counts: PASS 2, PASS_WITH_BOUND 5, NEEDS_TARGETED_SOURCE_REVIEW 0, INSUFFICIENT_EVIDENCE 0.

## Uncited sample

| Scene | Would the model have led you right? |
|---|---|
| Y2V03 18:322-369: third in the open-water swim, struck by Kōenji's speed, then admits she tends to fall asleep before all-night study | Mostly. Diligence fits M04 and A01. The easy, slightly embarrassed small talk is not in the model, and it takes place while she is planning to attack him. |
| Y2V04 16:466-498: comes to his tent at 2:30 at night with the first-years' plan; told to stop helping, she objects once, then agrees and leaves | Yes. S-Y2B, D01 and R02's outward assent. |
| Y2V04.5 14:338-354: turns up beside the private pool and says she only happened to pass | Yes. R02 (secret checks) and R03's plausible excuse. Ayanokōji notices, as R02's error line says. |
| Y2V06 16:464-543: leads her volleyball team without experience in the sport, tires, second place | Yes for ability (A01). Nothing on how she takes a loss. |
| Y2V08 12:367-409: follows Amasawa, on returning to school, to the meeting and refuses to leave | Yes. R06 and the guarding motive. |

## FIX LIST

### Fix 1

R05 says she does not see that her knowledge presses on people. The text shows her using it as pressure (COTE:Y3V05:spine16:para0331 to para0333, para0426; COTE:Y3V02:spine18:para0277 to para0278; COTE:Y3V04:spine15:para0221 to para0233).

```
old:
    characteristic_error: does not see that knowledge of the other's secrets is felt as pressure
```

```
new:
    characteristic_error: 'uses pressure in the name of protection and calls it information; Shiraishi names it a threat, and Horikita agrees to listen while the deletion of the film is held back'
```

### Fix 2

The same for R05's response family.

```
old:
    response_family: [separate the person from company, show precise private knowledge, state her purpose, offer protection or time to decide]
```

```
new:
    response_family: [separate the person from company, show precise private knowledge, state her purpose, offer protection or time to decide, 'attach conditions: help for Amasawa if she joins, the secret film deleted only after she is heard']
```

### Fix 3

Evidence for Fixes 1 and 2 that lies outside the range already cited.

```
old:
COTE:Y3V05:spine14:para0313, COTE:Y3V05:spine16:para0275-para0334]
```

```
new:
COTE:Y3V05:spine14:para0313, COTE:Y3V05:spine16:para0275-para0334, COTE:Y3V05:spine16:para0426]
```

### Fix 4

R01 omits the trick on the teacher (COTE:Y3V05:spine17:para0177 to para0186).

```
old:
    response_family: [exhaust permitted enquiries, reshape the request, weigh the trap openly, cross the line in person, accept the penalty]
```

```
new:
    response_family: [exhaust permitted enquiries, reshape the request, weigh the trap in her own mind, distract the guard with a false alarm, cross the line in person, accept the penalty]
```

### Fix 5

Evidence for Fix 4.

```
old:
COTE:Y3V05:spine17:para0159-para0173, COTE:Y3V05:spine17:para0187-para0200, COTE:Y2V04:spine13:para0019-para0025]
```

```
new:
COTE:Y3V05:spine17:para0159-para0173, COTE:Y3V05:spine17:para0177-para0186, COTE:Y3V05:spine17:para0187-para0200, COTE:Y2V04:spine13:para0019-para0025]
```

### Fix 6

R02's trigger covers only one of its three occurrences (COTE:Y2V04:spine13:para0039 to para0046; COTE:Y3V04:spine15:para0153).

```
old:
    trigger: The person she serves forbids or doubts a protective step
```

```
new:
    trigger: The person she serves forbids or doubts a protective step, or she has found or planned something about his safety that he would question if told
```

### Fix 7

R06 hides that the witness was threatened with violence (COTE:Y2V04.5:spine15:para0498, para0519 to para0526).

```
old:
    response_family: [fix on a culprit, gather evidence alone, warn repeatedly, try to remove the culprit]
```

```
new:
    response_family: [fix on a culprit, 'gather evidence alone, once by threatening a witness with other boys'' violence', warn repeatedly, try to remove the culprit]
```

### Fix 8

With Utomiya she does not fix on the culprit (COTE:Y2V04.5:spine15:para0543 to para0552).

```
old:
    occurrences: ['Y2V04 Amasawa', 'Y2V04.5 Utomiya on Kurachi''s word', 'Y3V04 and Y3V05 Ishigami']
    evidence: [COTE:Y2V04:spine13:para0208-para0230, COTE:Y2V04.5:spine15:para0527-para0543, COTE:Y3V04:spine15:para0065-para0073, COTE:Y3V05:spine16:para0433]
    counterevidence: [COTE:Y3V05:spine17:para0284-para0287]
```

```
new:
    occurrences: ['Y2V04 Amasawa', 'Y3V04 and Y3V05 Ishigami']
    evidence: [COTE:Y2V04:spine13:para0208-para0230, COTE:Y2V04.5:spine15:para0498, COTE:Y2V04.5:spine15:para0519-para0543, COTE:Y3V04:spine15:para0065-para0073, COTE:Y3V05:spine16:para0433]
    counterevidence: [COTE:Y2V04.5:spine15:para0543-para0552, COTE:Y3V05:spine17:para0284-para0287]
```

### Fix 9

R07 lacks the scene where she explains a frame-up she helped with and shows no guilt (COTE:Y2V01:spine18:para0114 to para0115).

```
old:
    counterevidence: [COTE:Y3V04:spine15:para0057]
```

```
new:
    counterevidence: [COTE:Y2V01:spine18:para0114-para0115, COTE:Y3V04:spine15:para0057]
```
