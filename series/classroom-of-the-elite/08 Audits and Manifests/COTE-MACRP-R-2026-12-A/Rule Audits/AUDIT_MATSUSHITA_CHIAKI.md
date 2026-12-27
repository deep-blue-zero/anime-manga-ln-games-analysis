---
title: "Rule audit: MATSUSHITA_CHIAKI"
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

# Rule audit: MATSUSHITA_CHIAKI

Verdict: ACCEPT_WITH_FIXES

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| M01 | PASS | Y1V11.5:16:0020-0053; Y2V12.5:15:0046-0050 | Her own narration and her own words a year later. |
| M02 | PASS | Y1V11.5:16:0045-0050; Y2V09.5:14:0312-0316 | Y2V09.5 is close third person; the wish not to lead the talk is stated (0315). |
| M03 | PASS | Y1V11.5:16:0149-0152; Y2V07:11:0194-0211; Y2V07:14:0042-0055 | Holds. |
| M04 | PASS_WITH_BOUND | Y1V11.5:16:0109-0113, 0125-0129 | One chapter, one spring holiday. There she calls it the main reason for approaching Ayanokoji (0113). No later scene shows it. See Fix 1. |
| R01 | PASS_WITH_BOUND | Y1V11.5:16:0073-0107, 0535-0681; Y2V02:13:0850-0895; Y2V12:13:0466-0525; counter Y1V11.5:16:0178-0185, Y2V04.5:14:0591 | One target only, as `relationship_scope` says. Of the three occurrences, Y2V12 is his approach, not hers. In Y2V02 the reason she admits is her own safety: his group is the likeliest to survive (0884-0890). The model gives only the class. See Fixes 1 and 2. The counter at Y2V04.5:14:0591 is a guess of Ayanokoji. |
| R02 | PASS_WITH_BOUND | Y1V11.5:16:0535-0570, 0609-0623; Y2V02:13:0884-0890; Y2V12:13:0496-0513; counter Y3V01:13:0166-0178 | Both times Ayanokoji names the real reason and she confirms it. "Keeps back one or two facts" is too kind for Y1V11.5:16:0558-0569: she lies about when she began to follow him. See Fix 3. Y2V12 is not a case of being caught. |
| R03 | PASS_WITH_BOUND | Y2V09.5:14:0001-0060, 0125-0190, 0240-0322; Y2V12.5:12:0195-0205; Y1V11.5:16:0163-0167, 0264-0275; Y3V05:13:0165-0182; counter Y2V05:17:0947 | The technique is all there. But the trigger has been shown twice, once in a single line, and both times the talk was turning against Ayanokoji. She also says openly in the same meeting that she would welcome him as leader (0302), which the rule would not lead one to expect. See Fix 4. |
| R04 | PASS | Y2V05:17:0935-0962; Y3V05:13:0211-0245; Y2V12.5:15:0032-0050; counter Y3V01:12:0168-0178 | Two separate class scenes. Y2V12.5 is about a rival class and does not count as an occurrence; the model does not list it as one. The unnamed line at Y3V05:13:0245 is rightly left out. |
| R05 | PASS | Y2V07:11:0228-0255; Y2V07:14:0040-0055, 0136-0186; Y3V01:13:0154-0166; counter Y2V09.5:14:0317-0318 | Four scenes on different days. In Y3V01 the line also covers her own reason for being there, as Ayanokoji says at once (0167). |
| R06 | PASS | Y1V07.5:12:0757-0777; Y2V04.5:15:0214-0284; Y3V05:13:0189-0196; counter Y1V11.5:16:0663-0670 | Two refusals, one stated standard. |
| V01 | PASS | Y2V09.5:14:0136, 0247-0254; Y2V07:11:0231-0250; Y3V05:13:0173-0180, 0236-0241 | Matches. |
| V02 | PASS | Y1V11.5:16:0543-0618; Y2V02:13:0859-0890; Y2V12:13:0470-0523 | Matches. |
| V03 | PASS | Y1V11.5:16:0010-0190 | Matches; one chapter. |


## Uncited sample

| Scene | What happens | Would the model have led you right? |
|---|---|---|
| Y1V01:22:0170-0226 | Early outing: comes along with Karuizawa and Mori, walks behind while the boys crowd round others, answers mildly when Kushida includes her | Yes. S-Y1, P01, V01. |
| Y1V11:18:0406-0439 | Plays the flash arithmetic round to the sixth answer and falls out at the seventh | Yes. A02 and P03 (the model cites the scene from 0428 only). |
| Y2V07:11:0098-0100 | Autumn mid-term of Year 2: she is named in the honours group above Sudo, who is eleventh in the class | No. A02 speaks of low results in Year 1 and an unknown Year 3, so a user would still place her in the middle in Year 2. See Fix 5. |
| Y2V07:11:0129-0160 | Asks Horikita early what she means to do about Hasebe's likely revenge, and keeps glancing at Ayanokoji to draw him out | Yes. D04 (open warnings) and M01; the sidelong appeal to Ayanokoji follows from R01. |
| Y2V10:16:0757-0780 | Is named as a target in the quiz and answers correctly | Yes. A02. |
| Y2V12.5:15:0005-0033 | Joins Wang for a walk, acts surprised at Sakayanagi's withdrawal, and counts it as a good wind for the class | Yes. R04, V01. |

## Boundary question

Four states. The probe is AS_OF Y2V12, before the transfer (see the jsonl file).

## FIX LIST

### Fix 1
R01: thrill is not only a rival reading. Her narration calls it the main reason for the approach. Y1V11.5:16:0110-0113.

```
old:
  alternatives: ["Curiosity and thrill alone", "Personal attraction she denies"]
```

```
new:
  alternatives: ["Curiosity and thrill first, the class second: in Y1V11.5 she herself calls it the main reason (COTE:Y1V11.5:spine16:para0110 to COTE:Y1V11.5:spine16:para0113)", "Personal attraction she denies"]
```

### Fix 2
R01: in Y2V02 the reason she concedes is her own safety in the island exam. Y2V02:13:0884-0890.

```
old:
  competing_priorities: ["M02", "Risk of offending him"]
```

```
new:
  competing_priorities: ["M02", "Risk of offending him", "Her own safety: in Y2V02 she admits that she wants his group because it is the likeliest to stay clear of the penalty (COTE:Y2V02:spine13:para0884 to COTE:Y2V02:spine13:para0890)"]
```

### Fix 3
R02: she does not only keep facts back, she lies about one. She says she followed him only from the middle of his talk with the director. Y1V11.5:16:0558-0569; compare 0296-0315.

```
old:
"states the real reason as an offer", "keeps back one or two facts"]
```

```
new:
"confirms the real reason once he has named it", "keeps back one or two facts, or lies about one (COTE:Y1V11.5:spine16:para0562 to COTE:Y1V11.5:spine16:para0569)"]
```

### Fix 4
R03: in the very meeting that carries the rule she says aloud that she would welcome Ayanokoji as leader. Y2V09.5:14:0302-0303.

```
old:
  counterevidence: ["COTE:Y2V05:spine17:para0947"]
  disconfirmed_by: "In a comparable small meeting she attacks the harmful view head-on from the start"
```

```
new:
  counterevidence: ["COTE:Y2V05:spine17:para0947", "COTE:Y2V09.5:spine14:para0302 to COTE:Y2V09.5:spine14:para0303"]
  disconfirmed_by: "In a comparable small meeting she attacks the harmful view head-on from the start; stating a preference once, late in the talk, as she does for Ayanokōji as leader in Y2V09.5, does not count"
```

### Fix 5
A02: Year 2 is missing. In the autumn mid-term the narrator names her in the honours group above eleventh place. Y2V07:11:0098-0100.

```
old:
willingness: "Deliberately low in Year 1; Year 3 unknown", evidence: [
```

```
new:
willingness: "Deliberately low in Year 1; in the Year 2 autumn mid-term among the ten best of the class; Year 3 unknown", evidence: ["COTE:Y2V07:spine11:para0098 to COTE:Y2V07:spine11:para0100",
```
