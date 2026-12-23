---
title: "Rule audit: KIRIYAMA_IKUTO"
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

# Rule audit: KIRIYAMA_IKUTO

Verdict: ACCEPT_WITH_FIXES

Locators are short forms: `Y1V07:41:0068` = `COTE:Y1V07:spine41:para0068`.

## Rules

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS | Y1V07.5:15:0108-0128, Y2V02:14:0645-0722, Y2V04.5:12:0139-0176, Y2V09:17:0269-0301 | Three separate occasions. That the later reason is the true one is the narrator speaking in Y1V07.5; in Y2V02 and Y2V04.5 he admits it himself. The alternatives cover the bias. |
| R02 | PASS | Y1V07.5:15:0131-0139, Y1V09:17:0276-0311, Y2V02:14:0685-0698 | What moves him in Y1V09 is a threat to report him to Manabu, and the model says so. Class BOUNDED_EXTRAPOLATION is right. |
| R03 | PASS_WITH_BOUND | Y1V08:13:0062-0084, Y2V02:14:0761-0794, Y2V02:14:0846-0854, Y2V04.5:12:0100-0121, Y2V04:16:0012 | Y1V08 and Y2V02 fit. On the ship nobody refuses to serve the group: he is fleeing her teasing. His judgement of Kōenji on the island is the better third case. Fix 1. |
| R04 | PASS_WITH_BOUND | Y2V04:16:0026-0058, Y2V04:16:0077, Y2V04:16:0198-0208, Y2V04:16:0258-0292, Y2V04:16:0365-0392 | One operation, marked OBSERVED. He does tell Mikitani that Kōenji had been allowed for; what he keeps back is that failure was part of the plan. As written, the rule comes near its own disconfirming condition. Fix 2. |
| R05 | PASS | Y2V09:12:0298-0332, Y2V09:12:0383-0407, Y2V09:13:0672, Y2V09:17:0138-0165, Y2V09:17:0208-0333 | One episode, marked OBSERVED and closed off against general use. The harm to Tachibana, Yamanaka, Kiryūin and Ichinose is named plainly in H06, D07, X03 and the error line. |
| M01-M04 | PASS | Y1V07.5:15:0042, Y1V09:17:0291-0302, Y2V04.5:12:0155-0176, Y2V02:14:0696-0698, Y2V02:14:0714-0717, Y2V04.5:12:0188-0196, Y2V09:17:0269-0279, Y2V09:17:0299 | All in his own words. M03 is what he tells the narrator under pressure, not the narrator alone. |
| V01-V03 | PASS | Y1V07.5:15:0092, Y1V07.5:15:0110, Y2V02:14:0698-0717, Y2V02:14:0776-0794, Y2V02:14:0850-0854, Y2V09:12:0302-0309, Y2V09:17:0269-0274, Y2V07:13:0181-0183 | Forms of address and the single barbed title for Nagumo are correct. |

## Uncited sample

| Scene | What happens | Would the model have led you right? |
|---|---|---|
| Y2V02:12:0246-0255 | Nagumo asks why he sat in when Horikita joined; he says he was merely curious about Manabu's sister, and his voice cracks | Yes: R01, a harmless reason first, and T-row "questioned about his allegiance". |
| Y2V03:16:0203-0212 | Warns Ayanokōji not to say too much and not to get in his way, as Nagumo is near | Yes: R02 and M03. |
| Y2V07:13:0198-0206 | Nagumo passes on a rumour from his class about a bounty; he says it is news to him and that he does not see the sense of it | Yes: V02 and D02, level and unflattering. |
| Y1V11.5:12:0977, Y1V11.5:15:0050 | At graduation he comes to Manabu among Nagumo's followers; Ayanokōji regrets never having made use of him | Yes: S-Y1, loyal at heart and standing on the other side. |
| Y2V04:18:0244-0249 | (Partly cited in D02; not counted as uncited.) He had kept a place in a contest free for Nagumo; Nagumo says he will side even with a man he hates for Class A | Yes: M02 and D02. |
| Y2V04.5:12:0160 | (Cited, but its content is not used; not counted as uncited.) He says that his will to beat Nagumo was already fading from the middle of his second year, that is, before he met Ayanokōji | No. S-Y1 gives no sign of it. Fix 3. |

## FIX LIST

### Fix 1

The ship scene is flight from teasing, not a judgement on someone who refuses to contribute (Y2V04.5:12:0104-0120). His words about Kōenji on the island are (Y2V04:16:0012).

```
old:
  - Y1V08 classroom
  - Y2V02 mall
  - Y2V04.5 ship
  evidence:

```

```
new:
  - Y1V08 classroom
  - Y2V02 mall
  - Y2V04 judgement of Kōenji on the island
  evidence:
  - COTE:Y2V04:spine16:para0012

```

### Fix 2

He does not leave the failed subordinate wholly in the dark: he says that Kōenji's strength was allowed for (Y2V04:16:0388). He conceals that the failed attempt itself was meant to mislead (Y2V04:16:0390-0392).

```
old:
  - reassures a failed subordinate and leaves out his own calculation

```

```
new:
  - 'reassures a failed subordinate that the opponent''s strength was allowed for, and leaves out that the failure itself served his plan (COTE:Y2V04:spine16:para0388 to COTE:Y2V04:spine16:para0392)'

```

### Fix 3

By his own later account his will to beat Nagumo was fading from the middle of his second year (Y2V04.5:12:0160), so at the first meeting it was no longer whole. S-Y1 reads as if it were.

```
old:
  - Stated concern for juniors against caution for himself

```

```
new:
  - Stated concern for juniors against caution for himself
  - 'Professed wish to bring Nagumo down against a will that, by his own later account, was fading from the middle of his second year (COTE:Y2V04.5:spine12:para0160)'

```

### Fix 4

Follows from Fix 2: the disconfirming condition must name what he really withholds.

```
old:
or tells one that the failure was expected

```

```
new:
or tells one that the failure was part of the plan

```
