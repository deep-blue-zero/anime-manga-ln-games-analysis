---
title: "Rule audit: TSUBAKI_SAKURAKO"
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

# Rule audit: TSUBAKI_SAKURAKO

Verdict: ACCEPT_WITH_FIXES

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS | Y2V04:spine17:0145–0243, 0385–0399, 1018–1034; Y2V06:spine15:0553–0582 | Two of the three reasons are offered to Hōsen and Satō as means; to Utomiya she admits that there is something more. |
| R02 | PASS | Y2V02:spine14:0601–0617; Y2V04:spine17:0392–0397; Y3V01:spine20:0041–0048; counter Y2V07:spine18:0231–0254 | |
| R03 | PASS | Y2V04:spine17:0211–0231, 0379–0402, 1095–1109; counter Y2V07:spine18:0298–0299 | The Y2V01 case is known only from the account in Y2V04:spine17:0387–0391. X03 already lowers it. |
| R04 | PASS_WITH_BOUND | Y2V03:spine19:0086–0165; Y2V04.5:spine16:0708–0709; Y2V04:spine17:0366–0376, 0404–0411, 1105–1109 | One case, marked OBSERVED, as allowed. "Uses Utomiya's strength to press" hides a chokehold and a threat to a third person. Fix 2. |
| R05 | PASS_WITH_BOUND | Y2V11:spine19:0015–0077; Y3V01:spine20:0010–0066; counter Y2V02:spine14:0601–0612 | Two encounters. She does hide the cause, but says to his face that she regrets losing the right to have him expelled. Fix 3. |
| M01 | PASS | Y2V04:spine17:0385–0397; Y2V11:spine19:0025–0030, 0070 | |
| M02 | PASS_WITH_BOUND | Y2V04:spine17:0389–0399; Y2V07:spine18:0261, 0295–0299 | The wish to leave the class better off is already in the Y2V01 plan. Fix 4. |
| M03 | PASS | Y2V01:spine15:0803; Y2V03:spine19:0119–0125; Y2V04:spine17:0366–0374 | |
| V01 | PASS | Y2V02:spine14:0601–0617; Y2V11:spine19:0015–0077 | |
| V02 | PASS | Y2V04:spine17:0379–0416, 1095–1109; Y3V05:spine14:0139–0157 | |

## Uncited sample

1. Y2V03:spine19:0081–0111, the night meeting on the beach. She has called the leaders together, lets Yagami talk, and warns that once he hears her "interesting story" nothing can be guaranteed. Right: R04, D03.
2. Y2V04:spine17:0088–0146, the first radio talk with Hōsen. She lets Utomiya begin, takes over when it stalls, tells him not to interfere, and asks after Nanase to gather information. Right: D01, R01.
3. Y2V04:spine17:0300–0365, Yagami's gift of a tablet. She asks short questions, sees his method at once and keeps back that she has one already. Right: M03, R04.
4. Y2V02:spine14:0456–0460, she watches Ayanokōji and Yagami from a well-chosen seat in the café. Right: her role in S-Y2; on Ayanokōji's reading only.
5. Y3V01:spine20:0010–0026, passing Ayanokōji on the way home. She makes flat small talk about his transfer and a jab, and says nothing of the unfinished subject. Right: R05, V01.

## FIX LIST

### Fix 1
The model calls the island operation a "pursuit" and nowhere says what it was for: to have Hōsen and other fighters beat Ayanokōji until he had to retire and be expelled, with 500,000 points promised to each helper on success (Y2V04:spine17:0188–0198, 0226–0227, 0379–0380, 0693–0694).

```
old:
event: "Directs an island pursuit of Ayanokōji, which fails and which she abandons", occurred: "Y2V04", disclosed: "Y2V04", known_to_character: "knows the failure, not all its causes", evidence: [
```

```
new:
event: "Plans and directs a violent attack on Ayanokōji on the island: five groups hem him in and draw off his helpers so that Hōsen can beat him until he must retire and is expelled; helpers are promised 500,000 points each if it succeeds. It fails and she abandons it", occurred: "Y2V04", disclosed: "Y2V04", known_to_character: "knows the failure, not all its causes", evidence: ["COTE:Y2V04:spine17:para0188 to COTE:Y2V04:spine17:para0198", "COTE:Y2V04:spine17:para0226 to COTE:Y2V04:spine17:para0227", "COTE:Y2V04:spine17:para0379 to COTE:Y2V04:spine17:para0380", "COTE:Y2V04:spine17:para0693 to COTE:Y2V04:spine17:para0694",
```

### Fix 2
The scene with Yagami is worded as "psychological pressure" and "strength to press". Utomiya pins him and then chokes him, and she threatens harm to "someone important" to him (Y2V03:spine19:0134–0161). The narration itself calls it violence and near-blackmail (0160).

```
old:
"uses Utomiya's strength to press",
```

```
new:
"has Utomiya pin and choke him and threatens someone he cares for (Y2V03)",
```

```
old:
capacity: "Applying psychological pressure", demonstrated: "Yagami at the meeting; Satō over several contacts"
```

```
new:
capacity: "Coercion: threat, and force through others", demonstrated: "Yagami at the meeting, choked by Utomiya while she questions him; Satō threatened over several contacts"
```

### Fix 3
R05 gives only indirect approaches. In Y2V11:spine19:0025–0028 she tells Ayanokōji outright that she laments losing the right to expel him, and hints that he has earned a grudge without knowing it.

```
old:
  response_family: ["indirect questions and hypotheses",
```

```
new:
  response_family: ["says plainly that she regrets losing the right to have him expelled, and only hints at the cause", "indirect questions and hypotheses",
```

```
old:
  excludes: ["a direct accusation",
```

```
new:
  excludes: ["naming what she holds against him",
```

### Fix 4
M02 starts at Y2V02, but in Y2V01 she already meant the bounty for her class (Y2V04:spine17:0389–0391, 0395). Only the wish to avenge Hatano begins in Y2V02.

```
old:
  yields_to: ["Nothing shown inside the class; outsiders yield to it"]
  span: {valid_from: "Y2V02", valid_until: "Y2V07", closed_by: "Y2V07", evidence_through: "Y2V07"}
  evidence: ["COTE:Y2V04:spine17:para0395 to COTE:Y2V04:spine17:para0399",
```

```
new:
  yields_to: ["Nothing shown inside the class; outsiders yield to it"]
  span: {valid_from: "Y2V01", valid_until: "Y2V07", closed_by: "Y2V07", evidence_through: "Y2V07"}
  evidence: ["COTE:Y2V04:spine17:para0389 to COTE:Y2V04:spine17:para0391", "COTE:Y2V04:spine17:para0395 to COTE:Y2V04:spine17:para0399",
```
