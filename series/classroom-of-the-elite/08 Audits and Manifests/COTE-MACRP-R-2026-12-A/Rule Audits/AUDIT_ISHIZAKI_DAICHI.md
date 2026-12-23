---
title: "Rule audit: ISHIZAKI_DAICHI"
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

# Rule audit: ISHIZAKI_DAICHI

**Verdict: ACCEPT_WITH_FIXES**

Reviewer A. Rule verdicts: 11 PASS, 1 PASS_WITH_BOUND. Locators in the table are shortened to volume:spine:paragraph.

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS_WITH_BOUND | all cited, plus Y2V06:16:0196-0303 and Y2V09:14:0378-0409 | Bound: the spoken doubt belongs to orders that hurt a person, seen on one evening (Fixes 1 to 4). |
| R02 | PASS | all cited | The countercondition that he defends Ryūen's plan rests on Y3V05:16:0645-0653, which the model cites elsewhere. |
| R03 | PASS | all cited |  |
| R04 | PASS | all cited | Three locators misfiled as occurrences (Fix 5). |
| R05 | PASS | all cited |  |
| R06 | PASS | all cited | Correctly held at BOUNDED_EXTRAPOLATION. |
| M01 | PASS | all cited |  |
| M02 | PASS | all cited |  |
| M03 | PASS | all cited |  |
| V01 | PASS | all cited |  |
| V02 | PASS | all cited |  |
| V03 | PASS | all cited |  |

## Uncited sample

- COTE:Y1V09:spine16:para0553 to COTE:Y1V09:spine16:para0676: demands an apology and goes for Kitō. Right (the stress entry and R03 lead there).
- COTE:Y2V04:spine16:para0533 to COTE:Y2V04:spine16:para0566: tells Hiyori and Ayanokōji to date and wants him in the class. Right.
- COTE:Y2V06:spine16:para0196 to COTE:Y2V06:spine16:para0303: the feigned injury. Would have misled: R01 predicts a doubt (Fixes 1 to 4).
- COTE:Y2V09:spine14:para0378 to COTE:Y2V09:spine14:para0409: breaks into the karaoke room. Partly right: obedience yes, the doubt no.
- COTE:Y2V12:spine19:para0065 to COTE:Y2V12:spine19:para0084: flustered in the debate. Right.
- COTE:Y3V03:spine19:para0021 to COTE:Y3V03:spine19:para0039 and COTE:Y3V03:spine20:para0231 to COTE:Y3V03:spine20:para0256: defends Komiya, floats a half-thought alliance, grumbles at being sent to guard Ibuki because he wants to protect Ryūen, then goes. Right.

## Boundary question

Asked AS_OF Y1V06; see `validation/boundary/ISHIZAKI_DAICHI.jsonl`.

## FIX LIST

### Fix 1
The protest is generalised from the one evening of the Y1V07 roof. On Ryūen's staging in Y2V06 he bumps into class A's boys, feigns a shoulder injury, calls himself the victim (うす。俺が被害者っす) and then 'forgives' them, with no doubt spoken (COTE:Y2V06:spine16:para0208 to COTE:Y2V06:spine16:para0226, COTE:Y2V06:spine16:para0289 to COTE:Y2V06:spine16:para0291). In Y2V09 he disrupts Ichinose's class on Ryūen's instructions and is only awkward (COTE:Y2V09:spine14:para0378 to COTE:Y2V09:spine14:para0409). A reconstruction would wrongly predict a protest each time.

```
old:
  response_family: ["one spoken doubt", "quick assent", "performance, sometimes half-hearted", "a word of excuse to the victim"]
```

```
new:
  response_family: ["one spoken doubt when someone is to be hurt (Y1V07 only); none for a dirty trick or a nuisance", "quick assent", "performance, sometimes half-hearted", "a word of excuse to the victim"]
```

### Fix 2
Same scenes: they fall under the order but not under "something that troubles him".

```
old:
  counterconditions: ["Ryūen himself is the one endangered: he acts against his wishes", "The victim is a present friend: untested"]
```

```
new:
  counterconditions: ["Ryūen himself is the one endangered: he acts against his wishes", "The victim is a present friend: untested", "An order for ordinary dirty tricks against rivals (faked injury in Y2V06, break-in on Ichinose's class in Y2V09): he plays his part without scruple"]
```

### Fix 3
Adds the two occurrences, and says that the Y2V07 falling-out was staged by the leaders without his knowledge (COTE:Y2V07:spine18:para0131 to COTE:Y2V07:spine18:para0133), which the present occurrence line leaves out.

```
old:
  occurrences: ["Y1V07 roof: water and attack, one evening", "Y2V07 leak against Ayanokōji's class: tense, no protest"]
  evidence: ["COTE:Y1V07:spine28:para0126 to COTE:Y1V07:spine28:para0131", "COTE:Y1V07:spine28:para0320 to COTE:Y1V07:spine28:para0322", "COTE:Y1V07:spine30:para0066 to COTE:Y1V07:spine30:para0071", "COTE:Y1V07:spine36:para0177 to COTE:Y1V07:spine36:para0200", "COTE:Y2V07:spine11:para0462 to COTE:Y2V07:spine11:para0493", "COTE:Y2V07:spine18:para0132 to COTE:Y2V07:spine18:para0133"]
```

```
new:
  occurrences: ["Y1V07 roof: water and attack, one evening", "Y2V07 leak against Ayanokōji's class: tense, no protest; the quarrel was staged and he had not been told", "Y2V06 feigned injury against class A: no doubt voiced", "Y2V09 harassment of Ichinose's class: embarrassed, no doubt voiced"]
  evidence: ["COTE:Y1V07:spine28:para0126 to COTE:Y1V07:spine28:para0131", "COTE:Y1V07:spine28:para0320 to COTE:Y1V07:spine28:para0322", "COTE:Y1V07:spine30:para0066 to COTE:Y1V07:spine30:para0071", "COTE:Y1V07:spine36:para0177 to COTE:Y1V07:spine36:para0200", "COTE:Y2V06:spine16:para0208 to COTE:Y2V06:spine16:para0226", "COTE:Y2V06:spine16:para0289 to COTE:Y2V06:spine16:para0291", "COTE:Y2V09:spine14:para0378 to COTE:Y2V09:spine14:para0409", "COTE:Y2V07:spine11:para0462 to COTE:Y2V07:spine11:para0493", "COTE:Y2V07:spine18:para0131 to COTE:Y2V07:spine18:para0133"]
```

### Fix 4
The introduction repeats the over-generalisation in the line a user reads first (scenes as in Fix 1).

```
old:
with one he protests once and obeys.
```

```
new:
with one he obeys. When a girl was to be hurt (Y1V07) he voiced one doubt first; for tricks against rivals he voices none.
```

### Fix 5
Three locators from one conversation (COTE:Y2V12.5:spine20:para0106 to COTE:Y2V12.5:spine20:para0110) are listed as occurrences, so one scene counts four times.

```
old:
  occurrences: ["Y2V02 group proposal behind Ryūen's back", "Y2V12.5 invitation", "Y3V05 conversation", "COTE:Y2V12.5:spine20:para0106", "COTE:Y2V12.5:spine20:para0109", "COTE:Y2V12.5:spine20:para0110"]
  evidence: ["COTE:Y2V02:spine13:para0645 to COTE:Y2V02:spine13:para0651", "COTE:Y2V12.5:spine20:para0107 to COTE:Y2V12.5:spine20:para0109", "COTE:Y3V05:spine16:para0651 to COTE:Y3V05:spine16:para0677"]
```

```
new:
  occurrences: ["Y2V02 group proposal behind Ryūen's back", "Y2V12.5 invitation", "Y3V05 conversation"]
  evidence: ["COTE:Y2V02:spine13:para0645 to COTE:Y2V02:spine13:para0651", "COTE:Y2V12.5:spine20:para0106 to COTE:Y2V12.5:spine20:para0110", "COTE:Y3V05:spine16:para0651 to COTE:Y3V05:spine16:para0677"]
```

### Fix 6
Misfiled evidence: these five are later flare-ups that belong to the next stress entry, which already covers them by range, and they contradict this entry's `singular: true` and `evidence_through: "Y1V08"` (for example COTE:Y1V09:spine16:para0604).

```
old:
, "COTE:Y1V09:spine16:para0604", "COTE:Y2V01:spine13:para0319", "COTE:Y2V01:spine13:para0326", "COTE:Y2V01:spine13:para0329", "COTE:Y2V05:spine15:para0299"], span: {valid_from: "Y1V07.5"
```

```
new:
], span: {valid_from: "Y1V07.5"
```
