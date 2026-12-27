---
title: "Rule audit: NAGUMO_MIYABI"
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

# Rule audit: NAGUMO_MIYABI

Verdict: ACCEPT_WITH_FIXES

Two acts that bear directly on R03, R05 and R06 are missing from the model: he promised Ichinose secrecy and then gave her secret to Sakayanagi with leave to weaken her (Y1V09), and fifteen third-years were expelled in Y2V04 when the rescue planned under his system was not carried out. Without them he reads as more reliable and less harmful than the text allows.

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS | Y1V08 s11 p0670-0722; Y1V08 s18 p0311-0336; Y2V04 s18 p0286-0332; Y2V04.5 s14 p1084-1096; Y2V06 s12 p0470-0497; Y2V11 s13 p0484-0508; Y2V07 s11 p0985-1024 | Conduct and speech both support it. Y2V07 p0989 shows the threat to those near the target in his own words. |
| R02 | PASS | Y2V04 s18 p0234-0285; Y2V11 s13 p0484-0522; Y1V08 s18 p0375-0391; Y2V07 s11 p0878-0883 | Y1V08 p0383 is Ayanokoji's inference; the other two occurrences are Nagumo's own words. The marked cards of Y1V08 s12 p0508 (uncited) fit too. |
| R03 | PASS_WITH_BOUND | Y2V09 s17 p0308-0327; Y2V11 s17 p0378-0430; Y1V08 s13 p0598-0603; Y1V08 s15 p0476-0481; Y1V08 s18 p0320-0332; Y1V09 s10 p0096-0103; Y1V09 s11 p0039-0078 | True of public terms and lost wagers. Not "general" and not "one exception": he broke a private promise of secrecy to Ichinose. Fixes 2 and 3. |
| R04 | PASS | Y2V09 s17 p0268-0330; Y2V11 s13 p0546-0547 | Single scene, graded so. The same scene also supports R03, R06 and N04; it is one event. |
| R05 | PASS_WITH_BOUND | Y1V09 s10 p0039-0103; Y1V10 s17 p0236-0299; Y2V02 s12 p0165-0175; Y1V09 s11 p0039-0078; Y1V09 s17 p0417; Y1V09 s18 p0060-0074 | "Finds out a weakness and keeps it" is contradicted: he passed it on as a weapon. The lie about Manabu and the content of the condition (dating him, for money that saves a classmate) are not named in the rule. Fix 1. |
| R06 | PASS_WITH_BOUND | Y2V09 s12 p0225-0241; Y2V09 s16 p0318-0325; Y2V09 s17 p0268-0306; Y2V04 s19 p0053-0066; Y2V04.5 s12 p0188-0201 | Direction right. That he had not noticed Suchi's expulsion is Asahina's guess (p0323). In Y2V09 s12 he brings up the three expulsions himself, as a trade. The largest case, Y2V04, is absent. Fixes 4 to 6. |
| R07 | PASS_WITH_BOUND | Y2V11 s18 p0186-0285 | The candour is real (p0263), but the trigger is wrong: Amasawa forced the meeting by a threat to Asahina and has just announced that she will injure him. Fixes 7 and 8. |
| M01 | PASS | Y2V09 s11 p0014-0035; Y1V08 s11 p0693; Y1V11.5 s12 p1057-1064 | |
| M02 | PASS | Y1V07.5 s14 p0495; Y2V06 s16 p0117-0128; Y2V11 s13 p0491 | |
| M03 | PASS | Y2V09 s13 p0614-0619; Y2V09 s16 p0317-0350 | |
| M04 | PASS | Y1V09 s10 p0049-0051, p0079; Y1V09 s11 p0051; Y2V09 s12 p0510-0518 | |
| V01-V04 | PASS | Y2V11 s17 p0381-0435; Y1V08 s11 p0670-0722; Y1V11.5 s12 p0982-0992; Y2V09 s11 p0001-0035 | |

## Uncited sample

| Scene | Would the model have led me right? |
|---|---|
| Y1V08 s12 p0404-0533: card game with the lower years on a marked deck; he shows off "predictions" and lets a loss go with a shrug | Yes (R02, P01). |
| Y1V09 s11 p0039-0078: Sakayanagi reports to him before attacking Ichinose; he confirms the information he gave her, allows weakening but not expulsion, then agrees to look away | No. The model says he keeps the weakness he finds and that his word is broken once, toward Manabu. Fixes 1 to 4, 9 and 10. |
| Y1V11.5 s12 p1017-1048: he praises Manabu warmly to Suzune minutes after the farewell | Yes (D01, H05). |
| Y2V04 s19 p0053-0066 and Y2V04.5 s12 p0188-0201: fifteen third-years expelled, the planned rescue not carried out | No. R03 predicts performance of the bargain and nothing records this. Fixes 3 to 6. |
| Y2V07 s17 p0185-0356: he plays his part in the exposure of Yagami coolly and without explaining himself to Suzune | Yes (R02, A01). |
| Y2V09 s12 p0541-0592: after the election falls through he appoints Suzune, sets tasks, and drags Ayanokoji in out of pique | Yes (stress entry). |

## Boundary question

Three states. One question written to `validation/boundary/NAGUMO_MIYABI.jsonl`, as of Y1V11.5.

## FIX LIST

### Fix 1
R05 says he keeps a weakness he finds. He swears secrecy to Ichinose (COTE:Y1V09:spine10:para0097), gives the matter to Sakayanagi and licenses her to weaken Ichinose (COTE:Y1V09:spine11:para0050-para0051, para0069-para0071); Ichinose recognises the leak (COTE:Y1V09:spine17:para0417). The lie and the coercive condition are also left unnamed.

```
old:
  response_family: [Offers real help quickly, Attaches a personal condition, Finds out a weakness and keeps it, Allows time while expecting the person to return]
  excludes: [Help given with no mark of ownership, Open humiliation of the person who asked]
```

```
new:
  response_family: [Offers real help quickly, 'Lies to make himself the only door (Y1V09, about Manabu)', 'Uses the need as pressure: in Y1V10 the loan that would save a classmate is conditional on her dating him', 'Draws out a weakness under promise of secrecy, then uses it: he passed the secret of Ichinose to Sakayanagi and licensed her to weaken Ichinose', Allows time while expecting the person to return]
  excludes: [Help given with no mark of ownership, 'Humiliating the person openly by his own hand; he lets another do it']
```

### Fix 2
R03 is given general scope with a single exception. The breach toward Ichinose is a second, private and undeclared one, so the rule covers public terms only.

```
old:
  characteristic_error: Assumes that trust, once spent for effect, was his alone to spend
  relationship_scope: general
```

```
new:
  characteristic_error: Assumes that trust, once spent for effect, was his alone to spend
  relationship_scope: 'Publicly set terms, wagers and rulings; does not cover private assurances to people he means to possess (promise of secrecy to Ichinose, broken in Y1V09)'
```

### Fix 3
Same point in the counterevidence of R03.

```
old:
  counterevidence: ['COTE:Y1V08:spine18:para0329']
```

```
new:
  counterevidence: ['COTE:Y1V08:spine18:para0329', 'COTE:Y1V09:spine10:para0097', 'COTE:Y1V09:spine11:para0050', 'COTE:Y1V09:spine11:para0051', 'COTE:Y1V09:spine11:para0069', 'COTE:Y1V09:spine11:para0070', 'COTE:Y2V04.5:spine12:para0192', 'COTE:Y2V04.5:spine12:para0193']
```

### Fix 4
Both omitted events belong in the history. Their sources: COTE:Y1V09:spine11:para0039-para0071 and COTE:Y2V04:spine19:para0055-para0066 with COTE:Y2V04.5:spine12:para0190-para0196.

```
old:
motives:
- id: M01
  motive: Obtain a verdict on whether his ability is genuine from someone he ranks at or above himself
```

```
new:
- id: H10
  event: Gives Sakayanagi the secret Ichinose had confessed to him under promise of secrecy, allows her to weaken Ichinose short of expulsion, then agrees to look away
  occurred: Y1V09 and shortly before
  disclosed: Y1V09
  known_to_character: He did it; Ichinose infers the leak and still thanks him
  evidence: ['COTE:Y1V09:spine10:para0097', 'COTE:Y1V09:spine11:para0050', 'COTE:Y1V09:spine11:para0051', 'COTE:Y1V09:spine11:para0069', 'COTE:Y1V09:spine11:para0070', 'COTE:Y1V09:spine11:para0071', 'COTE:Y1V09:spine17:para0417', 'COTE:Y1V09:spine18:para0068', 'COTE:Y1V09:spine18:para0072']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V09}
- id: H11
  event: Fifteen third-years in low groups that served his plan are expelled when the rescue planned for them is not carried out; Kiriyama blames an unreasonable act by Nagumo, and his own reason is not shown
  occurred: Y2V04
  disclosed: Y2V04 and Y2V04.5
  known_to_character: From the event; his face shows no change
  evidence: ['COTE:Y2V04:spine19:para0055', 'COTE:Y2V04:spine19:para0061', 'COTE:Y2V04:spine19:para0066', 'COTE:Y2V04.5:spine12:para0190', 'COTE:Y2V04.5:spine12:para0192', 'COTE:Y2V04.5:spine12:para0193', 'COTE:Y2V04.5:spine12:para0194', 'COTE:Y2V04.5:spine12:para0196']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
motives:
- id: M01
  motive: Obtain a verdict on whether his ability is genuine from someone he ranks at or above himself
```

### Fix 5
R06 omits the largest case, and says he explains such losses only when asked; in COTE:Y2V09:spine12:para0236-para0238 he raises the three expulsions himself.

```
old:
  response_family: [Does not mention it, Explains it as a trade when asked]
```

```
new:
  response_family: [Shows nothing and does not mention it, 'Speaks of it as a trade of losses against points, even unprompted, without regret']
```

### Fix 6
Occurrences and evidence for Fix 5.

```
old:
  occurrences: [Y2V09 account of last year and its three expulsions, Y2V09 surprise at the grievance of Kiriyama]
  evidence: ['COTE:Y2V09:spine12:para0236',
```

```
new:
  occurrences: [Y2V04 fifteen expulsions after the planned rescue is not carried out, Y2V09 account of last year and its three expulsions, Y2V09 surprise at the grievance of Kiriyama]
  evidence: ['COTE:Y2V04:spine19:para0055', 'COTE:Y2V04:spine19:para0066', 'COTE:Y2V04.5:spine12:para0193', 'COTE:Y2V04.5:spine12:para0196', 'COTE:Y2V09:spine12:para0236',
```

### Fix 7
R07 describes a scene under threat as one with "nothing to win". Amasawa summoned him by threatening Asahina (COTE:Y2V11:spine18:para0196) and has announced that she will injure him (para0209, para0221-para0229).

```
old:
  trigger: He is alone with someone outside his rivalries and there is nothing to win
  appraisal: No verdict can be lost here
```

```
new:
  trigger: 'Alone, after his last contest is over, with someone outside his rivalries whom he cannot talk out of attacking him (COTE:Y2V11:spine18:para0196, COTE:Y2V11:spine18:para0209, COTE:Y2V11:spine18:para0228)'
  appraisal: No verdict can be lost here, and what she says of him strikes him as deserved
```

### Fix 8
Mode of the same rule: a single confrontation under threat is not ordinary dominant conduct.

```
old:
  characteristic_error: UNKNOWN
  relationship_scope: general
  mode: ORDINARY_DOMINANT
```

```
new:
  characteristic_error: UNKNOWN
  relationship_scope: general
  mode: MIXED
```

### Fix 9
X01 calls the breach toward Manabu a one-time expenditure; see Fix 1.

```
old:
  resolution: A deliberate one-time expenditure of credit; keeps the rule at STRONG_GENERALIZATION
```

```
new:
  resolution: A deliberate, declared expenditure of credit. It is not the only breach, since he also broke his promise of secrecy to Ichinose (COTE:Y1V09:spine11:para0069); the rule therefore covers public terms only
```

### Fix 10
D03 records that he holds her secret but not that he gave it away.

```
old:
  disclosure: Withholds his own reason while taking hers
  refusal_capacity: Lets her delay and resign
  modifies: [R05]
  evidence: ['COTE:Y1V09:spine10:para0051',
```

```
new:
  disclosure: Withholds his own reason while taking hers, promises secrecy, and passes her secret to Sakayanagi
  refusal_capacity: Lets her delay and resign
  modifies: [R03, R05]
  evidence: ['COTE:Y1V09:spine10:para0097', 'COTE:Y1V09:spine11:para0051', 'COTE:Y1V09:spine11:para0069', 'COTE:Y1V09:spine10:para0051',
```
