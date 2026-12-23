---
title: "Rule audit: HASHIMOTO_MASAYOSHI"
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

# Rule audit: HASHIMOTO_MASAYOSHI

**ACCEPT_WITH_FIXES**

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS | All evidence and counterevidence | Three groups in three separate situations. Ayanokōji adds a protective motive in Y2V11 (COTE:Y2V11:spine16:para0597), which the alternatives cover in substance. |
| R02 | PASS_WITH_BOUND | All, plus COTE:Y2V09:spine16:para0138-0204, COTE:Y2V11:spine20:para0150-0172, COTE:Y1V11.5:spine14:para0668-0759 | Right for the Y2V09-Y2V10 escalation. The trigger requires refused advice, but his Year 1 dealings with Ryūen have none, although Y1V08 is in the evidence and the span starts there. Fixes 1 to 3. |
| R03 | PASS | All, plus COTE:Y3V02:spine17:para0455-0464 and COTE:Y3V02:spine16:para0384-0396 | Four occasions. The error is supported: Ayanokōji says "信じていい" and narrates that he has no intention of stopping. The Y3V03 case is doubt about the alliance rather than the class being put second, and it takes the same form. |
| R04 | PASS | All | Two offers, two speakers. His partial concession to Ichinose is in the response family. |
| R05 | PASS | All, plus the counterevidence | Sakayanagi, Morishita and Ayanokōji each accuse him in a different scene; the anger is correctly tied to his past and not to the charge. |
| R06 | PASS | All | Physical in Y1V07 and Y3V01, offered in Y3V03. His hesitation in Y3V01 is Ayanokōji's reading (para0448), and it is described as conduct. |
| R07 | PASS_WITH_BOUND | All, plus COTE:Y3V03:spine20:para0353-0439 | The pattern holds. The Karuizawa case is physical: he drives her to a wall and pens her in with his arms until she shoves him off. "Charm and quick intimacy" does not say so. Fix 4. |

Counts: PASS 5, PASS_WITH_BOUND 2.

## Uncited sample

| Scene | Would the model have led you right? |
|---|---|
| Y1V11, COTE:Y1V11:spine20:para0106-0143: talks through the chess game, praises Horikita, then asks whether Ayanokōji is the hidden hand | Yes: R07, A02. |
| Y1V11.5, COTE:Y1V11.5:spine14:para0672-0757: calls Ryūen to a lavatory, drops Ayanokōji's name as bait, introduces Kanzaki in return for a link to his class, and says he will seed every class | No, not from R02 as triggered: Class A is secure and no advice has been refused. Fixes 1 to 3. |
| Y2V07, COTE:Y2V07:spine11:para0214-0255: hints to Horikita's group that Ryūen will stab them in the back, leaving Maezono uneasy | Yes: R07. |
| Y2V11, COTE:Y2V11:spine14:para0007-0036: by the first evening the first-years laugh and confide in him | Yes: R01. |
| Y3V01, COTE:Y3V01:spine16:para0206-0236: presses the class to hand the exam to Ayanokōji and argues with Shimazaki in the open | Yes: S-Y3V04 role and M04. |

## FIX LIST

### Fix 1
In Year 1 he hedges while Class A is stable and nobody has refused his advice (COTE:Y1V08:spine16:para0277 to COTE:Y1V08:spine16:para0289, COTE:Y1V11.5:spine14:para0702 to COTE:Y1V11.5:spine14:para0704).
```
old:
  trigger: "He thinks the leader will not secure Class A, his advice is refused, and he still has other options"
```
```
new:
  trigger: "He thinks Class A may not hold under the present leader and he still has other options; refused advice turns the standing hedge into an actual leak"
```

### Fix 2
Adds the Year 1 occurrences that the evidence and span already presuppose, and separates insurance from betrayal.
```
old:
  occurrences: ["Y2V09 advice refused at lunch, then exchange with Kaneda", "Y2V10 advice refused by telephone, then the leak"]
  evidence: ["COTE:Y1V08:spine16:para0277 to COTE:Y1V08:spine16:para0289",
```
```
new:
  occurrences: ["Y1V08 offer to Ryūen, hedge only", "Y1V11.5 lavatory meeting that links Ryūen and Kanzaki, hedge only", "Y2V09 advice refused at lunch, then exchange with Kaneda", "Y2V10 advice refused by telephone, then the leak"]
  evidence: ["COTE:Y1V08:spine16:para0277 to COTE:Y1V08:spine16:para0289", "COTE:Y1V11.5:spine14:para0702 to COTE:Y1V11.5:spine14:para0706", "COTE:Y1V11.5:spine14:para0743 to COTE:Y1V11.5:spine14:para0757",
```

### Fix 3
The appraisal describes Year 2 only; in Y1V11.5 he judges Class A solid but liable to waver with Sakayanagi's moods.
```
old:
  appraisal: "The ship is sinking and nobody at the helm cares"
```
```
new:
  appraisal: "Year 1: solid for now, but it could sway with her whims, so keep a hand in every class; Year 2: the ship is sinking and nobody at the helm cares"
```

### Fix 4
Bodily intimidation of Karuizawa is left out of R07 (COTE:Y1V09:spine16:para0207, COTE:Y1V09:spine16:para0217). That it was meant to draw a reaction from Ayanokōji is Ayanokōji's guess (COTE:Y1V09:spine16:para0214).
```
old:
  response_family: ["charm and quick intimacy", "keeps an unwanted admirer hopeful", "dates for access", "presses on a sore point"]
```
```
new:
  response_family: ["charm and quick intimacy", "keeps an unwanted admirer hopeful", "dates for access", "presses on a sore point", "once, corners a girl bodily against a wall with an unwanted proposal until she shoves him off (Y1V09)"]
```
