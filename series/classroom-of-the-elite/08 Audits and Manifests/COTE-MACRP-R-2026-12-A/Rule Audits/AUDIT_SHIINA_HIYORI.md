---
title: "Rule audit: SHIINA_HIYORI"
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

# Rule audit: SHIINA_HIYORI

**ACCEPT_WITH_FIXES**

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS | All evidence and counterevidence, two lines either side | Her own words in Y1V07, Y2V11 and Y3V05; Ichinose is the observer in Y1V08. In Y1V07 Ayanokōji suspects a probe for Ryūen (COTE:Y1V07:spine16:para0039); she denies it and nothing later confirms it, so the disconfirming test is not met. |
| R02 | PASS | All, plus COTE:Y1V09:spine16:para0580-0616 and COTE:Y2V12:spine19:para0252-0300 | Two separate scenes. The attempted restraint in Y1V09 needs Miyake's help (para0613), which the counterconditions cover. |
| R03 | PASS | All, plus COTE:Y1V07:spine28:para0057-0074 | Her claim that advice would be useless is hers; that she wanted Ayanokōji to speak is his reading (Y1V11.5 para0244). The counterevidence states her acceptance of a "necessary evil". |
| R04 | PASS | All | BOUNDED_EXTRAPOLATION is right: that she had listened before Kamuro is only Ayanokōji's judgement (Y2V09.5 para0164). Her disclosure of Tokitō's quarrel to a rival is in the counterevidence. |
| R05 | PASS_WITH_BOUND | All, plus COTE:Y1V11:spine19:para0144-0260 and COTE:Y1V08:spine14:para0004-0030 | Holds for convening by her own act in Y1V11 and Y2V04.5. The Y2V05 item is Katsuragi's reconstruction and has Ryūen giving the instruction. `excludes: Taking the lead for herself` and "Dislike of taking charge" are contradicted by Y1V08. Fixes 1 and 2. |
| R06 | PASS | All, plus COTE:Y3V04:spine20:para0231-0262 | The declaration on the beach is itself wrapped in apology. The @Y3V05 clause is correctly restricted. |
| R07 | PASS_WITH_BOUND | All, plus COTE:Y3V02:spine15:para0012-0036 | Fully shown once (Y3V02). In Y2V07 she states the changed hours and gives no reason; the reason is Ayanokōji's (COTE:Y3V02:spine17:para0319). One full case and one attributed case do not make STRONG_GENERALIZATION. Fix 3. |
| R08 | PASS | All, plus COTE:Y3V05:spine16:para0609-0636 | One scene, graded OBSERVED/BOUNDED. "発案したのは龍園先輩" is Amasawa's narration, and K06 leaves the point open. |
| R09 | PASS | All, plus COTE:Y3V04:spine18:para0156-0222 | One scene, graded correctly. The danger is stated plainly, and willing consent is not presented as clearing Ryūen. |
| R10 | PASS | All | Four occasions, four askers or audiences. |

Counts: PASS 8, PASS_WITH_BOUND 2.

## Uncited sample

| Scene | Would the model have led you right? |
|---|---|
| Y1V08, COTE:Y1V08:spine14:para0024-0025: she raises her hand at once to be the group's responsible student, a post that carries the expulsion risk (cited for A03, but not weighed against R05) | No. R05 excludes taking the lead and gives a dislike of it. Fixes 1 and 2. |
| Y2V01, COTE:Y2V01:spine15:para0019-0027 and para0349-0354: recommends a quiet table, keeps it free next day, leaves without lingering, says only that her class is "moving in various ways" | Yes: R01, M05, and her discretion about class matters. |
| Y2V04, COTE:Y2V04:spine16:para0417-0430 and para0519-0531: sits by Ayanokōji in silence, asks after his health and never about his score, calls herself easily frightened | Yes in conduct (R01, R04). Her self-description as timid is not in the model, though R09 does not make her fearless. |
| Y2V11, COTE:Y2V11:spine15:para0188-0198: calmly calls the noisy first-year boys "cute" against Morishita's "disgusting" | Yes: R10 and V01, a mild disagreement held without heat. |
| Y3V02, COTE:Y3V02:spine15:para0014-0031: greets him softly in the lift lobby, then walks on alone when his classmates arrive | Yes: R07. |

## FIX LIST

### Fix 1
R05 excludes conduct she shows: she volunteers first as the responsible student (COTE:Y1V08:spine14:para0024, COTE:Y1V08:spine14:para0025) and speaks for her side (COTE:Y1V09:spine16:para0584). No cited passage shows a dislike of taking charge.
```
old:
  competing_priorities: [Dislike of taking charge, Class need, Others' reluctance]
```
```
new:
  competing_priorities: [Class need, Others' reluctance, Ryuen's authority]
```

### Fix 2
Same ground; what the text supports is that she does not seek standing.
```
old:
  excludes: [Taking the lead for herself, Threats, Claiming credit]
```
```
new:
  excludes: [Seeking Ryuen's place or standing for herself, Threats, Claiming credit]
```

### Fix 3
R07 rests on one full case and one whose motive only Ayanokōji supplies (COTE:Y2V07:spine14:para0071, COTE:Y3V02:spine17:para0319).
```
old:
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  occurrences: ['Y2V07 changed library hours, for a reason only Ayanokoji supplies'
```
```
new:
  support_class: BOUNDED_EXTRAPOLATION
  maturity: CANDIDATE_POLICY
  occurrences: ['Y2V07 changed library hours, for a reason only Ayanokoji supplies'
```

### Fix 4
The Y2V05 occurrence is Katsuragi's reconstruction, with Ryūen instructing her (COTE:Y2V05:spine15:para0464, COTE:Y2V05:spine15:para0470).
```
old:
  occurrences: [Y1V11 karaoke, Y2V04.5 Katsuragi drawn out, Y2V05 votes gathered]
```
```
new:
  occurrences: [Y1V11 karaoke, Y2V04.5 Katsuragi drawn out, 'Y2V05 votes gathered, on Ryuen''s instruction as Katsuragi reconstructs it']
```

### Fix 5
A03 says "no wish for office" while citing the paragraph in which she volunteers for one.
```
old:
  willingness: High when harm is near; no wish for office
  evidence: ['COTE:Y1V08:spine14:para0024',
```
```
new:
  willingness: High when harm is near; volunteers at once as responsible student for a mixed camp group in Y1V08; no wish for lasting office shown
  evidence: ['COTE:Y1V08:spine14:para0024', 'COTE:Y1V08:spine14:para0025',
```

### Fix 6
An unquoted colon turns this R06 countercondition into a nested mapping instead of text. Meaning unchanged (COTE:Y1V10:spine14:para0270).
```
old:
A pressing danger to a friend: then she asks directly]
```
```
new:
'A pressing danger to a friend: then she asks directly']
```

### Fix 7
The Y1V08 scene in which she volunteers at once (COTE:Y1V08:spine14:para0024, COTE:Y1V08:spine14:para0025) belongs in R05's counterevidence.
```
old:
  counterevidence: ['COTE:Y1V09:spine13:para0247']
```
```
new:
  counterevidence: ['COTE:Y1V09:spine13:para0247', 'COTE:Y1V08:spine14:para0024', 'COTE:Y1V08:spine14:para0025']
```
