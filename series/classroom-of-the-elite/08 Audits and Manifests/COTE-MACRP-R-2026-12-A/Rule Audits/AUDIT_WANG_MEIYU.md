---
title: "Rule audit: WANG_MEIYU"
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

# Rule audit: WANG_MEIYU

Verdict: ACCEPT_WITH_FIXES

Locators are short forms: `Y1V07:41:0068` = `COTE:Y1V07:spine41:para0068`.

## Rules

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS_WITH_BOUND | Y1V11:15:0312-0315, Y1V11:15:0319-0325, Y1V11:15:0388-0392, Y1V11:15:0435-0449, Y1V11:17:0032-0100, Y2V05:17:0263-0269, Y3V04:17:0252 | Right for Hirata, whom she loves. Outside him there is one short scene, a hand on the weeping Kushida's back. The model says the general scope is unproven, so a user is not misled. |
| R02 | PASS_WITH_BOUND | Y2V06:14:0771-0775, Y2V10:13:0034-0072, Y2V10:13:0224-0257, Y2V10:13:0322-0335, Y2V10:13:0442-0454, Y3V04:19:0360-0365 | The conduct is exact, but it is one debt followed over two volumes plus one sentence of offered thanks to Ayanokōji (0257). That is not three independent cases, so DEMONSTRATED is too high. The Ayanokōji line is also not in the evidence list. Fix 1. |
| R03 | PASS | Y3V04:13:0046-0059, Y3V04:16:0024-0058, Y3V04:17:0079-0092, Y3V04:17:0249-0252, Y3V05:13:0255-0257, Y3V04:19:0214-0220 | One exam, graded accordingly. Her own later words give the appraisal (fear of becoming the target). The dropped objection is at 0052. |
| R04 | PASS_WITH_BOUND | Y3V04:16:0053, Y3V05:13:0249-0278, Y3V05:13:0326-0329, Y3V04:16:0042, Y1V11:17:0093 | She declines to judge persons. She does judge the act: the attempt to expel Kushida had to be stopped (Y3V05:13:0255). The exclusion of any clean condemnation hides that. Fix 2. |
| R05 | PASS | Y2V05:17:0715-0720, Y2V06:14:0632-0658, Y2V06:14:0766, Y2V06:14:0790-0841 | One episode, graded accordingly. Guilt over the vote as a second cause is kept as an alternative, which her own narration supports (0656-0658). |
| R06 | PASS | Y3V05:13:0333-0350, Y3V05:13:0355-0391, Y1V11:15:0440-0449 | One conversation, graded accordingly. The Year 1 contrast is given. |
| M01-M06 | PASS | Y1V11:15:0444-0448, Y1V09:13:0110-0134, Y2V06:14:0643-0648, Y2V10:13:0226, Y2V10:13:0335, Y3V04:16:0053, Y3V05:13:0257, Y3V05:13:0341-0350 | All from her own mouth or narration. |
| V01-V04 | PASS | Y1V09:13:0113-0143, Y2V06:14:0631-0658, Y3V04:13:0048-0052, Y3V05:13:0249-0278 | The shift from casual to polite speech and from 桔梗ちゃん to 櫛田さん is in the text. |

## Uncited sample

| Scene | What happens | Would the model have led you right? |
|---|---|---|
| Y1V08:14:0006-0024 | In a mixed girls' group at the camp she hangs back, wanting to join and unable to; Shiina draws her in | Yes: M05, N04 and the shyness of V01. |
| Y1V10:18:0366-0370 | She speaks to the dazed Hirata the moment Yamauchi has gone, and gets a glance | Yes: R01. |
| Y2V07:14:0138-0141 | Nerves at the maid café: she drops a glass and freezes until Matsushita helps | Yes: A02 gives performance nerves. |
| Y2V12.5:12:0138-0142 | She raises her hand, shyly, as one of three who knew that Maezono was dating Hashimoto | No. The model says nothing about the leak or about what she knew of it. Fix 3. |
| Y3V03:20:0201-0203, Y3V03:20:0264 | As a protected VIP in the paint-gun exam she is sent away with a guard and later put out | Neutral: nothing in the model speaks against it, and no choice of hers is shown. |
| Y3V04:14:0072-0073 | Takes first place in a written task | Yes: A01. |

## FIX LIST

### Fix 1

One debt and one offered thank-you do not make three independent cases (Y2V10:13:0034-0072, Y2V10:13:0255-0257). Grade lowered, missing locator added.

```
old:
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y2V06 to Y2V10 one debt to Kōenji, Y2V10 offer of separate thanks to Ayanokōji (para0255 to para0257)]
  evidence: ['COTE:Y2V06:spine14:para0771 to COTE:Y2V06:spine14:para0775',
```

```
new:
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y2V06 to Y2V10 one debt to Kōenji, Y2V10 offer of separate thanks to Ayanokōji (para0255 to para0257)]
  evidence: ['COTE:Y2V06:spine14:para0771 to COTE:Y2V06:spine14:para0775', 'COTE:Y2V10:spine13:para0255 to COTE:Y2V10:spine13:para0257',
```

### Fix 2

R04 reads as if she would not call anything wrong. She says Shinohara's attempt had to be stopped, and regrets not stopping it (Y3V05:13:0255).

```
old:
  excludes: [a clean condemnation, cold neutrality, defending herself]
```

```
new:
  excludes: ['condemning a person outright (the act is another matter: she says the attempt to expel Kushida had to be stopped, COTE:Y3V05:spine13:para0255)', cold neutrality, defending herself]
```

### Fix 3

H05 gives only the exam as the reason for Maezono's expulsion. The class is also told that Maezono leaked its plan to Hashimoto (Y2V12.5:12:0127-0132, Y2V12.5:12:0144), and Wang is one of three who knew the two were dating (Y2V12.5:12:0138-0142).

```
old:
  event: Her friend Maezono is expelled by Ayanokōji's choice, which he explains as the way to win an exam

```

```
new:
  event: Her friend Maezono is expelled by Ayanokōji's choice, which he explains as the way to win an exam and by her leak of the class plan to Hashimoto; Wang shyly admits she knew the two were dating (COTE:Y2V12.5:spine12:para0127 to COTE:Y2V12.5:spine12:para0144)

```
