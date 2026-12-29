---
title: "Rule audit: MASHIMA_TOMOYA"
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

# Rule audit: MASHIMA_TOMOYA

Verdict: ACCEPT_WITH_FIXES

Locators are short forms: `Y1V07:41:0068` = `COTE:Y1V07:spine41:para0068`.

## Rules

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS | Y1V11:19:0065-0067, Y1V11.5:12:0690-0707, Y1V11.5:12:0783-0804, Y2V07:17:0437-0443, Y2V07:17:0470-0474, Y2V03:13:0275-0291 | Three separate occasions, and he states the principle himself (Y1V11.5:12:0801). The scene where he whispers an objection and gives way is recorded as X04. |
| R02 | PASS | Y1V11:12:0023-0058, Y1V10:18:0099-0162, Y2V11:20:0290-0313, Y3V04:12:0053-0056, Y3V05:12:0946-1006, Y3V05:15:0432-0448 | The order protest, execution, small kindness is in the text for Y1V11/Y1V10 and Y3V05. The model admits that Y3V04 shows no objection. |
| R03 | PASS | Y1V04:23:0032, Y1V11:12:0109-0131, Y2V12.5:15:0283-0292, Y2V12.5:15:0430-0434, Y2V12.5:15:0343-0348 | Three occasions years apart. The narrator leaves open whether friendship or office moves him at Y2V12.5:15:0288; the alternatives cover it. |
| R04 | PASS_WITH_BOUND | Y2V07:12:0076-0082, Y3V05:15:0462-0467, Y3V05:15:0480-0484, Y3V03:14:0347, Y3V05:18:0031-0032 | The slip and the retraction are exact. Two of the three cases come from one visit on one evening, so there are two occasions, not three. Fix 1. |
| R05 | PASS | Y1V03:15:0061-0065, Y2V07:12:0047-0073, Y3V03:14:0343-0353, Y3V02:13:0036-0048 | Three separate years. The Y3V02 notice, where he gives almost nothing and leaves, is properly listed as contrary. |
| R06 | PASS_WITH_BOUND | Y2V09.5:12:0245-0300, Y2V12.5:15:0241-0252, Y2V12.5:15:0447, Y1V04:23:0011 | Holds for Akiyama. It must not be read as general inexperience with women: Hoshinomiya says in Y1V04 that he was seen on a date, asks if this is a new girlfriend and calls him fickle, and he does not answer. The model does not mention it. Fix 2. |
| M01-M05 | PASS | Y1V11.5:12:0783, Y1V11.5:12:0801, Y1V11.5:12:0892, Y2V07:12:0051, Y2V12.5:15:0241, Y1V04:23:0032, Y2V12.5:15:0287, Y2V09.5:12:0263-0268 | His own words except M03, which is marked ENACTED. |
| V01-V04 | PASS | Y1V11:12:0028-0045, Y2V07:12:0047-0082, Y3V03:14:0344-0347, Y2V12.5:15:0430-0434, Y2V09.5:12:0245-0289 | The shift to polite speech with old friends is named by the narrator (Y2V12.5:15:0432). |

## Uncited sample

| Scene | What happens | Would the model have led you right? |
|---|---|---|
| Y1V10:17:0331-0350 | He explains the class vote to his class and hands it over. When 37 hands go up against Katsuragi he quietly looks away | Yes: R02 and R05. The averted eyes fit the suppressed feeling of the result scene. |
| Y2V08:13:0006-0007, Y2V08:13:0080 | Opens the school trip with relief that everyone is well, then takes charge of five groups | Yes: V01, and the care for safety in M01. |
| Y2V12:14:0130-0132 | Explains the final exam at once because time is short, though the wager he witnessed hangs on it | Yes: R02 predicts exact execution without comment. |
| Y3V03:14:0339-0340 | Confirms that students may say what they like, true or false, about who would be expelled | Yes: R05, he states what the rule allows. |
| Y2V03:21:0085 | An enemy adult reports that Mashima is especially on his guard against Tsukishiro | Yes: H04 and A03. |
| Y1V04:23:0011 | Hoshinomiya teases him about a date and a new girlfriend | No. The model would suggest a man without such a history. Fix 2. |

## FIX LIST

### Fix 1

R04 counts one visit twice (Y3V05:15:0462-0467 and Y3V05:15:0480-0484 are minutes apart). Two occasions do not reach DEMONSTRATED.

```
old:
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Y2V07 question about Chabashira
  - Y3V05 disagreement
  - Y3V05 class deputy

```

```
new:
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Y2V07 question about Chabashira
  - Y3V05 one evening visit, two slips (a disagreement; the class deputy)

```

### Fix 2

The model omits the one earlier sign of a love life: Hoshinomiya's remark about a date and a new girlfriend, which he does not answer (Y1V04:23:0011-0012). Without it R06 reads as general inexperience.

```
old:
  alternatives:
  - Comic exaggeration by the narrator

```

```
new:
  alternatives:
  - Comic exaggeration by the narrator
  - 'Special to Akiyama, not inexperience in general: in Y1V04 Hoshinomiya says he was seen on a date, asks about a new girlfriend and calls him fickle; he gives no answer (COTE:Y1V04:spine23:para0011)'

```
