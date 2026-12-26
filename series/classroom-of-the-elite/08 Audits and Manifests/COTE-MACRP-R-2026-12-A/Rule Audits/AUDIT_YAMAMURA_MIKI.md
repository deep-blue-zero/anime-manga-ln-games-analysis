---
title: "Rule audit: YAMAMURA_MIKI"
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

# Rule audit: YAMAMURA_MIKI

Verdict: ACCEPT_WITH_FIXES

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS_WITH_BOUND | Y2V08 s14 p0155-0175; Y2V09.5 s15 p0418-0430, p0624-0626; Y2V08 s14 p0532-0589 | One clear refusal, to Ryuen, about her hands. The rule itself is graded low, but the opening prose makes it "the main selector". Before the same Ryuen she freezes and nods in Y2V09.5, and before strangers in a food court she only apologises. Fixes 1 and 2. |
| R02 | PASS_WITH_BOUND | Y2V11 s12 p0447-0466; Y2V11 s16 p0467-0473, p0529-0538; Y2V12.5 s14 p0034-0060; Y3V05 s12 p0231-0326 | Basket and card game carry it. In the insect scene no insistence or refusal is shown. The pool scene must not be read as giving way: she says no and is pulled out by the arm. Fix 3. |
| R03 | PASS | Y2V09.5 s15 p0505-0514, p0627-0657 | Single scene, graded so. |
| R04 | PASS_WITH_BOUND | Y2V11 s18 p0129-0165; Y3V01 s16 p0301-0304; Y3V02 s16 p0014-0057, p0092-0153 | One full scene. The second occurrence is a narrator's impression of glances at Morishita, who is neither in trouble nor out of reach. The grade is too high. Fix 4. |
| R05 | PASS_WITH_BOUND | Y3V03 s17 p0459-0468; Y2V12.5 s17 p0163-0199 | Question, apology, gloom: right. But she does say "yes, of course" to his answer; only her face disagrees. Fix 5. |
| R06 | PASS | Y2V08 s16 p0083-0114; Y2V09.5 s15 p0596-0626, p0659-0660 | Two scenes, one partner; the scope says so. |
| M01 | PASS | Y2V11 s11 p0015; Y2V11 s18 p0129, p0162-0169 | |
| M02 | PASS | Y2V09.5 s15 p0633-0640; Y3V02 s16 p0151-0153; Y3V03 s16 p0133-0145 | |
| M03 | PASS | Y2V11 s18 p0164; Y2V12 s13 p0438-0448 | |
| M04 | PASS | Y3V02 s16 p0146; Y2V08 s14 p0255-0257 | |
| M05 | PASS | Y2V08 s14 p0211-0221; Y2V11 s12 p0448 | |
| V01-V03 | PASS | Y3V02 s16 p0092-0118; Y3V03 s17 p0462-0464; Y2V08 s16 p0084-0114; Y2V09.5 s15 p0598-0625; Y2V11 s11 p0002-0022 | |

She has no scene in Year 1, and is only listed in Y3V04, so the sample is spread over Years 2 and 3.

## Uncited sample

| Scene | Would the model have led me right? |
|---|---|
| Y2V08 s14 p0534-0589: five boys from another school hold her and Nishino over a bump and demand their company; she repeats a small apology while Nishino answers and shields her | No. R01 and the opening prose predict a flat small no to a crude demand. Fixes 1 and 2. |
| Y2V08 s16 p0161-0209: Ayanokoji has entered her in the snowball fight without asking; she protests, then follows to avoid attention, and is sorry to be out | Yes (R02, P03). |
| Y2V11 s19 p0203-0234: she waits for Sakayanagi more than twenty minutes early, half hidden by a tree | Yes (R04, H05). |
| Y2V12.5 s14 p0018-0040: late because of Morishita, she apologises on the phone before he can speak, then bows to him behind Morishita's back | Yes (R02, V01). |
| Y3V03 s21 p0024: one of the last alive, she reports a full magazine because she has not fired, and apologises for it | Yes (A03, M05). |

## Boundary question

Four states. One question written to `validation/boundary/YAMAMURA_MIKI.jsonl`, as of Y2V09.5.

## FIX LIST

### Fix 1
The opening prose states as her main selector what rests on one refusal. COTE:Y2V09.5:spine15:para0420-para0430 and COTE:Y2V08:spine14:para0547-para0550 show the opposite under crude pressure.

```
old:
The main selector is the form of the pressure on her: she can refuse an order, and gives way to insistence that looks like friendship. The second is the state of her tie to Sakayanagi.
```

```
new:
The main selector is the form of the pressure on her: she tends to give way to insistence that looks like friendship, and has once flatly refused a crude order (Y2V08), though under open threat she freezes or apologises. The second is the state of her tie to Sakayanagi.
```

### Fix 2
Counterevidence for R01: hemmed in by strangers who demand company, she only apologises (COTE:Y2V08:spine14:para0547-para0550).

```
old:
  counterconditions: [Physical force follows, The speaker controls her place in the class]
  alternatives: [Reflex of cold and fear rather than judgment, Obedience to Sakayanagi only]
```

```
new:
  counterconditions: [Physical force follows, The speaker controls her place in the class, 'Several hostile people at once, or a threat to her survival: she freezes, nods or repeats an apology (COTE:Y2V08:spine14:para0547 to COTE:Y2V08:spine14:para0548, COTE:Y2V09.5:spine15:para0420 to COTE:Y2V09.5:spine15:para0430)']
  alternatives: [Reflex of cold and fear rather than judgment, Obedience to Sakayanagi only]
```

### Fix 3
In Y3V05 she does not "go along": she says no several times and is brought out by the arm (COTE:Y3V05:spine12:para0241-para0247). As worded, the rule can be read as her yielding.

```
old:
'From Y3V05: spoken objections, although they do not stop it']
```

```
new:
'Y3V05 pool scene is not an instance of yielding: she refuses in words and resists, and is pulled out by the arm (COTE:Y3V05:spine12:para0241 to COTE:Y3V05:spine12:para0247); never write it as consent']
```

### Fix 4
R04 rests on one scene (COTE:Y2V11:spine18:para0137-para0165); the other occurrence is an impression of the narrator (COTE:Y3V01:spine16:para0303).

```
old:
  relationship_scope: Sakayanagi; perhaps Morishita
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y2V11 after the lottery, Y3V01 glances at Morishita]
```

```
new:
  relationship_scope: Sakayanagi; perhaps Morishita
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y2V11 after the lottery, 'Y3V01 glances at Morishita (impression of Ayanokōji; supporting only)']
```

### Fix 5
Asked no further, she says 「……そう、そうですよね……」 and apologises (COTE:Y3V03:spine17:para0467), so verbal acceptance is not excluded; relief is.

```
old:
  excludes: [accusation before others, claiming certainty, pretending to be satisfied]
```

```
new:
  excludes: [accusation before others, claiming certainty, 'real relief at the answer (in words she agrees and apologises, while her face darkens)']
```

### Fix 6
She was a guard, not a VIP: Ryuen and Ayanokoji both count her among the remaining guards (COTE:Y3V03:spine21:para0182, COTE:Y3V03:spine21:para0204), and she carries a weapon she has not fired (para0024). The class total of 102 in para0014 fits one VIP and two guards.

```
old:
  role: Assigned to look into a classmate; VIP in the survival exam
```

```
new:
  role: Assigned to look into a classmate; guard (護衛) in the survival exam, one of the last alive
```
