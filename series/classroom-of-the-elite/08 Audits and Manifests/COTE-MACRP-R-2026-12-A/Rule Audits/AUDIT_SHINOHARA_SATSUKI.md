---
title: "Rule audit: SHINOHARA_SATSUKI"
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

# Rule audit: SHINOHARA_SATSUKI

**ACCEPT_WITH_FIXES**

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS_WITH_BOUND | Y1V03 17:50-80; Y1V05 18:38-63; Y1V11 13:264-274; Y2V06 12:338-363; Y3V02 14:20-38; Y1V03 33:8-40, 140-172, 236-262 | Holds for burdens on girls and weak students (toilet, sports festival) and for keeping Kushida. Y3V02 is a complaint about the teacher's cold manner, with no plan and no burden, and does not fit the trigger. Y1V11 is about losing the exam, only loosely about her own group. The model also omits the largest scene of her speaking for the girls, where she is the unfair one: she declares the boys thieves without proof, has three of them body-searched and draws a line they may not cross. |
| R02 | PASS_WITH_BOUND | Y1V03 19:143-152, 185-192; Y1V11.5 13:106-120; Y2V06 14:1033-1044, 1107-1114; Y2V06 13:113-145 | "Apologises back" is shown once, with Ike in Y1V03. In Y1V11.5 she answers admitted weakness with her own. In Y2V06 an apology alone did not work: Karuizawa's earlier attempts failed and she would not speak to them; peace came at a mediated meeting where she protested longest and Ike calmed her. That is told by Horikita, not shown. |
| R03 | PASS_WITH_BOUND | Y1V07.5 12:846-889; Y2V02 13:746-771; Y2V06 12:169-180; Y3V04 13:255-316; Y3V04 17:124-134 | Hiding the hurt is shown twice (Y1V07.5, Y2V02). Y2V06 is open coldness, not concealment. Y3V04 fails the trigger, since the insult comes from Ayanokōji, whose regard she is not shown wanting, and it contradicts the `excludes`: in that scene she tells the group she was badly hurt at being ignored (13:262) and calls his words too cruel (13:286). |
| R04 | PASS | Y2V03 17:503-562; Y2V09 16:34-38 | One scene, graded as one. "Expendable" is her own argument: her leaving lowers Ike's risk. The counterevidence (she does nod, and says she will hang on to the end) is given. |
| R05 | PASS_WITH_BOUND | Y3V04 13:44-108, 627-635; 17:124-190, 257-267; 19:255-330 | Right within the one exam and graded so. Two bounds. In the selection scene she does not yet hold the tokens, and the narrator says she had no thought of cheating then (13:107). "Tests of submission" is too soft for what happens: she makes Kushida prostrate herself for tokens that are already Kushida's, holds her there a further minute, and Ike calls it close to bullying. |
| R06 | PASS | Y2V09 16:26-38; Y2V10 14:96-100; Y3V04 13:255-270, 683-689; 16:82-86; 17:187-192 | Y2V10 is praise of his idea, not steadying, but Y2V09 and two moments of Y3V04 carry the rule. The Kushida exception is correct. |

Counts: PASS 2, PASS_WITH_BOUND 4, NEEDS_TARGETED_SOURCE_REVIEW 0, INSUFFICIENT_EVIDENCE 0.

## Uncited sample

| Scene | Would the model have led you right? |
|---|---|
| Y1V03 33:8-40, 140-172, 236-262: Karuizawa's underwear is missing; she wakes the boys, calls one of them the thief, asks for bag and body searches, then has the camp divided | Half. Speaking up, using Hirata, and standing beside Karuizawa follow from R01 and D05. The accusation without proof and the burden she lays on others do not; the model presents her as the one who is treated unfairly. Fix 1. |
| Y1V11 16:156-174: Ike stumbles through a White Day invitation; she is short with him, then teases that it was only an obligation chocolate | Yes. V01 and D01 give the sharp surface over interest. |
| Y2V04.5 14:380-393: meets Ike's friends at the pool, is called さつき, says "うん" and goes hand in hand | Yes. S-Y2 and D01. |
| Y2V05 13:282-304: represents the Hokkaidō side at rock-paper-scissors and wins loudly | Mostly. Nothing in the model forbids it, though its picture is graver than this scene. |
| Y3V01 12:200-229: says Ayanokōji's leaving is no great loss and is corrected by Kushida | Yes. D07 has "Underrated, then resented as a traitor". |
| Y3V04 13:345-399: demands to know what she did to be distrusted, then refuses outright to carry the class's risk while Kushida offers | Yes. R01 (objects aloud), M03 and the R01 countercondition on arrangements that favour her. It also counts against R03's claim that she conceals such hurts. |

## FIX LIST

### Fix 1

R01 leaves out the scene where her speaking for the girls is itself unjust: accusation without proof, body search of three boys, exclusion from half the camp (COTE:Y1V03:spine33:para0019 to para0027, para0148 to para0157, para0240 to para0248).

```
old:
  characteristic_error: "Turns a sound complaint into a quarrel about persons"
```

```
new:
  characteristic_error: "Turns a sound complaint into a quarrel about persons; when a girl is the victim she can be unfair herself, as in Y1V03, where she called the boys thieves without proof, had three of them body-searched and shut them out of half the camp"
```

### Fix 2

The evidence for Fix 1 has to be listed. Y3V02 comes out because it is a complaint about a teacher's manner with no plan or burden in it (COTE:Y3V02:spine14:para0036).

```
old:
"COTE:Y2V06:spine12:para0340 to COTE:Y2V06:spine12:para0361", "COTE:Y3V02:spine14:para0036"]
  counterevidence: ["COTE:Y1V03:spine17:para0062 to COTE:Y1V03:spine17:para0069"]
```

```
new:
"COTE:Y2V06:spine12:para0340 to COTE:Y2V06:spine12:para0361"]
  counterevidence: ["COTE:Y1V03:spine17:para0062 to COTE:Y1V03:spine17:para0069", "COTE:Y1V03:spine33:para0019 to COTE:Y1V03:spine33:para0027", "COTE:Y1V03:spine33:para0148 to COTE:Y1V03:spine33:para0157", "COTE:Y1V03:spine33:para0240 to COTE:Y1V03:spine33:para0248"]
```

### Fix 3

Occurrence list to match Fix 2.

```
old:
  occurrences: ["Y1V03", "Y1V05", "Y1V11", "Y2V06", "Y3V02"]
```

```
new:
  occurrences: ["Y1V03", "Y1V05", "Y1V11", "Y2V06"]
```

### Fix 4

R03 counts Y3V04 as concealment. There the insult is Ayanokōji's, and she names the hurt before the whole group (COTE:Y3V04:spine13:para0262, para0286). Concealment proper is shown in two scenes, so the grade drops one step.

```
old:
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V07.5", "Y2V02", "Y2V06", "Y3V04"]
```

```
new:
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V07.5", "Y2V02", "Y2V06 (open coldness rather than concealment)"]
```

### Fix 5

Same scene moved from R03's evidence to its counterevidence.

```
old:
"COTE:Y2V06:spine12:para0171 to COTE:Y2V06:spine12:para0178", "COTE:Y3V04:spine13:para0293 to COTE:Y3V04:spine13:para0316"]
  counterevidence: ["COTE:Y3V04:spine17:para0126 to COTE:Y3V04:spine17:para0132"]
```

```
new:
"COTE:Y2V06:spine12:para0171 to COTE:Y2V06:spine12:para0178"]
  counterevidence: ["COTE:Y3V04:spine17:para0126 to COTE:Y3V04:spine17:para0132", "COTE:Y3V04:spine13:para0262", "COTE:Y3V04:spine13:para0286 to COTE:Y3V04:spine13:para0316"]
```

### Fix 6

R03 needs the bound stated where a reader will apply it.

```
old:
  counterconditions: ["Alone with Ike and very frightened or angry: it bursts out", "A mediator arranges a meeting"]
```

```
new:
  counterconditions: ["Alone with Ike and very frightened or angry: it bursts out", "A mediator arranges a meeting", "The insult comes from someone whose regard she does not seek, as Ayanokōji in Y3V04: she says aloud that it hurt and that it is unfair"]
```

### Fix 7

R05 words a forced prostration as a "test" (COTE:Y3V04:spine17:para0162 to para0169, para0186 to para0187; already inside the rule's evidence).

```
old:
"Leading questions with two bad answers", "Tests of submission", "Watches her constantly"]
```

```
new:
"Leading questions with two bad answers", "Degrades her: makes her prostrate herself for tokens that are already hers and keeps her down longer, which Ike says is close to bullying", "Watches her constantly"]
```

### Fix 8

At the selection she does not yet control the tokens, and the narrator denies any intent to cheat at that point (COTE:Y3V04:spine13:para0107).

```
old:
  occurrences: ["Y3V04 selection", "Y3V04 tent", "Y3V04 goal"]
```

```
new:
  occurrences: ["Y3V04 selection (seeks the control; no intent to cheat yet)", "Y3V04 tent", "Y3V04 goal"]
```
