---
title: "Rule audit: TSUKISHIRO"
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

# Rule audit: TSUKISHIRO

Verdict: ACCEPT_WITH_FIXES

The model is careful about what cannot be known of his purpose. Its fault is that the violence and coercion of his method are often given in his own polite terms, and that his chief method in office has no rule. `s` = spine, `p` = para.

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| M01 | PASS | Y2V01 s19 p121-128; Y2V04 s18 p1250-1262 | Self-report, twice; labelled so. Whether it is the whole truth is left to abstention. |
| M02 | PASS_WITH_BOUND | Y1V11.5 s16 p398-402, p455-472 | One statement to an opponent, in a talk that Ayanokōji judges to be staged; asked which of his statements is true he says `さあどっちでしょう` (p472). Fix 7. |
| M03 | PASS | V00 s12 p409-423; V00 s19 p148-153; V00 s54 p29-37 | Enacted; the point about dropping a client is Atsuomi's and is marked. |
| M04 | PASS_WITH_BOUND | V00 s68 p37-43; Y2V12.5 s18 p211; Y3V04 s15 p105-111 | First passage gives Atsuomi's aim, accepted by Tsukishiro as work; the others are Ayanokōji's and Nanase's readings. Use only as attributed, never as his own wish. |
| R01 | PASS_WITH_BOUND | Y1V11.5 s16 p373-410, p484-506; Y2V04 s18 p959-988; Y2V04.5 s16 p849-880 | Three offers, right. Each comes with a threat, which the response list omits. Fix 2. |
| R02 | PASS_WITH_BOUND | V00 s19 p71-161; Y3V02 s11 p3-42; Y2V02 s16 p117-136 | Two clients, both shown. With Nanase the lever is grief and a wish for revenge at a sickbed; the rule calls this giving something. Fix 3. |
| R03 | PASS_WITH_BOUND | Y2V03 s21 p130-187; Y2V04 s18 p92-113, p1237-1240 | One scene, graded so. The violence he names against Ichinose herself is missing. Fix 4. |
| R04 | PASS | Y2V04 s18 p955-1124, p1182-1223 | One scene, graded so; `商品` (p981) supports the exclusion of weapons that would damage him. |
| R05 | PASS | Y2V01 s19 p103-128; V00 s29 p51-61; Y2V04 s18 p1212-1278; Y2V04.5 s16 p833-835 | Holds in four settings. |
| R06 | PASS_WITH_BOUND | Y1V11 s20 p481-532; Y1V11.5 s16 p349-379; Y1V11 s12 p51-61; Y2V03 s13 p278-285 | Right in the main. `Extended gloating` as an exclusion is contradicted: the chess scene is long, with applause and a dare. Fix 5. |
| R07 | PASS | V00 s19 p40-46; Y1V11.5 s16 p455-472; Y2V04 s18 p1258-1262; Y2V04.5 s16 p888-906 | Knower correct: the doubts are those of the listeners. |
| V01 | PASS | Y1V11.5 s16 p349-517; Y2V04 s18 p961-1278 | Correct. |
| V02 | PASS | Y1V10 s18 p947-992 | Correct, one scene; the register shifts to です・ます within it. |
| V03 | PASS | V00 s19 p8-161; V00 s54 p8-37; Y2V12.5 s18 p557-582 | Correct. |

## Uncited sample

- **Y1V11.5 spine12 para0693-0783 (teachers and pupils on the interference).** The teachers see that he uses examinations to remove one pupil and that opposing him endangers their posts. The model names the capacity (A03) but has no rule for it. Fix 1.
- **Y2V02 spine14 para0405-0446 (the reward for an expulsion, told by Yagami).** He stands by as witness while Nagumo offers six first-years twenty million points, and his presence makes it look official. The model does not mention it and would not have led there. Fix 1.
- **Y2V03 spine18 para0300-0316 (Mashima's report on the island).** Nothing visible, only a second boat ordered as a precaution. Led right by R04 (reserve ready) and A03.
- **Y2V05 spine12 para0521-0525 (Chairman Sakayanagi's call).** Both think that he had not used his full strength, and an arrangement he made outlives his office. Consistent with the first abstention and with R05.
- **Y2V11 spine13 para0606-0610 (Amasawa at the camp).** He had given his agents the year's schedule beforehand. Led right by A01, though the model leaves the reader to infer it.
- **V00 spine18 para0022-0066 (Atsuomi's first call).** He answers at once and names the reason for the call. Led right by R02 and R07.

## Boundary question

Six states are given. The probe is set at Y2V03, while he holds office.

## FIX LIST

### Fix 1

The main method of his school months has no rule: he bends examinations and offers made to all in order to reach one pupil, and accepts that others are expelled (COTE:Y1V11:spine12:para0023 to COTE:Y1V11:spine12:para0061; COTE:Y1V11:spine20:para0502 to COTE:Y1V11:spine20:para0531; COTE:Y2V02:spine14:para0405 to COTE:Y2V02:spine14:para0446; COTE:Y2V02:spine16:para0126 to COTE:Y2V02:spine16:para0131).

```
old:
  disconfirmed_by: "A sustained, independently verified disclosure to an opponent"
  span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
  tests: []

```

```
new:
  disconfirmed_by: "A sustained, independently verified disclosure to an opponent"
  span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
  tests: []
- id: R08
  revises: null
  trigger: "He holds the office and the target must be reached inside the rules of the school"
  appraisal: "Whoever makes the rules can supply the reason"
  competing_priorities: ["The commission", "Pupils and staff who have no part in it"]
  winning_priority: "The commission"
  response_family: ["Changes an examination for everyone and defends it as reform", "Falsifies a result or a record", "Lends official standing to a reward for expelling the target", "Lets pupils or agents do the act", "Overrules or disciplines objecting staff"]
  excludes: ["Changing course because uninvolved pupils may be expelled"]
  counterconditions: ["An irregularity that anyone could see", "Outside witnesses with authority", "No office"]
  alternatives: ["Orders from above that he only passes on, as he tells the staff"]
  characteristic_error: "Underrates teachers who quietly work against him"
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Class vote with a forced expulsion, defended before the staff", "Altered chess move", "Witness to the twenty-million reward, according to Yagami", "Island examination forced through"]
  evidence: [COTE:Y1V11:spine12:para0023–0061, COTE:Y1V11:spine20:para0502–0531, COTE:Y2V02:spine14:para0405–0446, COTE:Y2V02:spine16:para0126–0131]
  counterevidence: [COTE:Y2V04.5:spine16:para0874–0876]
  disconfirmed_by: "He gives up a workable plan in order to spare uninvolved pupils"
  span: {valid_from: Y1V10, valid_until: Y2V04.5, closed_by: "Dismissal", evidence_through: Y2V04.5}
  tests: []

```

### Fix 2

Every one of the three offers carries a threat (COTE:Y1V11.5:spine16:para0378; COTE:Y1V11.5:spine16:para0409; COTE:Y2V04:spine18:para0981; COTE:Y2V04.5:spine16:para0853 to COTE:Y2V04.5:spine16:para0868).

```
old:
["Polite proposal framed as the adult choice", "Small display of what he knows",
```

```
new:
["Polite proposal framed as the adult choice", "Threat inside the courtesy: his office, force standing ready, or a charge against Chabashira for meeting a pupil at night", "Small display of what he knows",
```

### Fix 3

The rule leaves out that he works on grief and hatred and teaches the agent to deceive (COTE:Y3V02:spine11:para0010 to COTE:Y3V02:spine11:para0042).

```
old:
"Gives something first", "States the exchange openly"]
```

```
new:
"Gives something first, and afterwards calls it a debt", "States the exchange openly but not all he knows", "With Nanase: turns grief at a sickbed into a wish for revenge and teaches her to hide lies among truths (COTE:Y3V02:spine11:para0010–0042)"]
```

### Fix 4

He speaks of hurting Ichinose until she loses her memory and lets Shiba put on gloves in front of her before he releases her (COTE:Y2V03:spine21:para0151 to COTE:Y2V03:spine21:para0167).

```
old:
"Speaks gently at eye level", "Threatens a third party the witness loves",
```

```
new:
"Speaks gently at eye level", "Names violence against the witness, then says that he may not say so", "Threatens a third party the witness loves",
```

### Fix 5

The exclusion is contradicted by the chess scene, with applause, repeated taunts and a dare (COTE:Y1V11:spine20:para0481 to COTE:Y1V11:spine20:para0531).

```
old:
excludes: ["Shouting", "Extended gloating", "Taunting that endangers the commission"]
```

```
new:
excludes: ["Shouting", "Dropping the courteous tone", "Taunting that endangers the commission"]
```

### Fix 6

`Removal` hides what is proposed. The word is 処分, and Atsuomi answers about her dropping out of sight and a life vanishing for nothing (COTE:V00:spine29:para0051 to COTE:V00:spine29:para0055).

```
old:
conduct: "Suggests considering the removal of Kiyotaka's mother as a precaution"
```

```
new:
conduct: "Suggests considering that Kiyotaka's mother be disposed of (処分) as a precaution; the word leaves open how, and Atsuomi answers as if her disappearance were meant"
```

### Fix 7

Said once to an opponent, who thinks the frankness staged (COTE:Y1V11.5:spine16:para0458 to COTE:Y1V11.5:spine16:para0472).

```
old:
  motive: "Remain able to work and rise in a world where Atsuomi is dangerous"

```

```
new:
  motive: "Remain able to work and rise in a world where Atsuomi is dangerous; said once to Kiyotaka, who doubts the frankness of that talk, and Tsukishiro will not say which of his statements is true (COTE:Y1V11.5:spine16:para0458–0472)"

```
