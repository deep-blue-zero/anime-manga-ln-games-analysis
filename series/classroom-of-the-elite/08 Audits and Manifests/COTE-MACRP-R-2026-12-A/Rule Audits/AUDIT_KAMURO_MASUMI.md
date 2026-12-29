---
title: "Rule audit: KAMURO_MASUMI"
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

# Rule audit: KAMURO_MASUMI

**Verdict: ACCEPT_WITH_FIXES**

Reviewer A. Rule verdicts: 4 PASS, 7 PASS_WITH_BOUND. Locators in the table are shortened to volume:spine:paragraph.

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS | all cited | Two independent scenes. In Y1V09 she is the narrator of the first; her countercondition (Y1V07:12:0336-0339) is right. |
| R02 | PASS_WITH_BOUND | all cited, plus Y1V10:17:0593-0619 | Bound: her objections can be long and blunt when the class may lose (Fix 3). |
| R03 | PASS_WITH_BOUND | all cited | One event, correctly OBSERVED. She was undrawn only because going up was a bother (Y2V10:17:0129). Bound: this lottery; Fix 5. |
| R04 | PASS_WITH_BOUND | all cited | Bound: one real fall; grade too high (Fix 4). |
| R05 | PASS_WITH_BOUND | all cited | Both occurrences fall on one day; correctly OBSERVED. |
| R06 | PASS_WITH_BOUND | all cited, plus Y2V09.5:14:0336-0466 and Y2V09.5:17:0171-0216, 0272-0382 | Refusals are well supported. Bound: she does make a joint arrangement with him and keeps his company (Fixes 1, 2). |
| M01 | PASS | all cited | Y2V09.5:14:0401-0403 is narration, not a guess of Hashimoto's. |
| M02 | PASS_WITH_BOUND | all cited | Theory of Sakayanagi and Ayanokoji; she half assents. ATTRIBUTED_BY_OTHER is right. |
| M03 | PASS_WITH_BOUND | all cited | Enacted; she denies liking Sakayanagi and admits only a minimum for the class (Y2V09.5:17:0152). |
| V01 | PASS | all cited |  |
| V02 | PASS | all cited | Flashback only. |

## Uncited sample

- COTE:Y1V05:spine46:para0112–0122: leads Ayanokōji to the special building, asks whether she may go home, and leaves. Right (S-Y1 role, R02).
- COTE:Y1V10:spine17:para0574–0587: asks what countermeasure Ayanokōji could have, and remarks that either boy's expulsion would suit Sakayanagi. Right (R02: questions about odds; no protest on the victim's behalf, as X01 says).
- COTE:Y1V10:spine17:para0592–0619: tells Sakayanagi that she has blundered and names the mistake. Partly right: the model expects objection, but before the act and briefly (Fix 3).
- COTE:Y2V03:spine16:para0393–0407: pulls a sour face at the farther task and goes along. Right (A03).
- COTE:Y2V07:spine11:para0214–0224: stands by while Hashimoto needles Horikita's group, and does not answer his appeal for agreement. Right (R06).
- COTE:Y2V10:spine15:para0448–0452: Sakayanagi has heard of Hashimoto's recording from her; he imagines her saying that she decides what she tells. Right (M01, R06); the quoted reply is his imagination.
- COTE:Y2V10:spine16:para0284–0286: eliminated in the first half. The model would not have led there (Fix 6).
- COTE:Y2V09.5:spine17:para0171–0197: Hashimoto joins and she stays. Would have misled (Fixes 1, 2).

Also read, after her exit, for facts about her: COTE:Y2V11:spine15:para0259–0279, COTE:Y2V11:spine18:para0119–0133, COTE:Y2V12:spine13:para0759–0774, COTE:Y2V12.5:spine17:para0055–0056 and COTE:Y2V12.5:spine17:para0130–0131. They concern Sakayanagi and add nothing the model needs.

## Boundary question

Asked AS_OF Y1V09; see `validation/boundary/KAMURO_MASUMI.jsonl`.

## FIX LIST

### Fix 1
The first exclude is contradicted by a scene the rule cites. She asks to approach Ayanokōji alone (COTE:Y2V09.5:spine14:para0473–0476), but when Hashimoto arrives she stays after he whispers to her and spends the outing beside him; Ayanokōji concludes that the meeting was arranged (COTE:Y2V09.5:spine17:para0184–0191, COTE:Y2V09.5:spine17:para0318–0320). What she does refuse is his recruiting offer (COTE:Y2V09.5:spine17:para0381–0382). She also asks him once how he came to overhear the talk, then drops it (COTE:Y2V09.5:spine14:para0351–0359).

```
old:
  excludes: ["being seen beside him in his scheme", "flirting back", "prying into where he got his information"]
```

```
new:
  excludes: ["backing the offers he makes on his own account", "flirting back", "pressing him on where he got his information (she asks once, then lets it drop)"]
```

### Fix 2
Same scene: the condition she set does not hold, and the rule should say so.

```
old:
  counterconditions: ["company is unavoidable: she vetoes until something harmless remains"]
```

```
new:
  counterconditions: ["company is unavoidable: she vetoes until something harmless remains", "he turns up against her condition of going alone: she is angry, stays after a whispered word, and leaves only when he goes too far"]
```

### Fix 3
In the cited Y2V01 scene she argues for matching Ryūen's money over many turns, and the narration says she will not let go (食い下がる, COTE:Y2V01:spine14:para0639); she gives in only at COTE:Y2V01:spine14:para0673–0679. She also tells Sakayanagi to her face that she has blundered (COTE:Y1V10:spine17:para0608, COTE:Y1V10:spine17:para0619). "Once or twice" and the last exclude would make her too brief.

```
old:
  winning_priority: "Says it once or twice, then does it"
  response_family: ["short objection", "a question about gain or odds", "sigh", "compliance with visible reluctance"]
  excludes: ["flattery", "silent resentment that turns to sabotage", "long argument for a rival plan"]
```

```
new:
  winning_priority: "Says it, usually briefly but at length when the class could lose, then does it"
  response_family: ["short objection", "a question about gain or odds", "sigh", "compliance with visible reluctance"]
  excludes: ["flattery", "silent resentment that turns to sabotage", "acting on a rival plan of her own"]
```

### Fix 4
Only one scene shows bodily difficulty, the fall in COTE:Y2V10:spine18:para0054–0063. In Y1V07.5 she scolds Sakayanagi for leaving the meeting place, and in Y2V06 her "いいの?" is not said to concern the body; Sakayanagi takes it to mean being made a spectacle (COTE:Y2V06:spine15:para0362–0364). That is a sound generalisation, not a demonstrated regularity.

```
old:
  characteristic_error: "Leaves the other person to guess that it is concern"
  relationship_scope: [COTE_CHAR_SAKAYANAGI_ARISU]
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
```

```
new:
  characteristic_error: "Leaves the other person to guess that it is concern"
  relationship_scope: [COTE_CHAR_SAKAYANAGI_ARISU]
  mode: ORDINARY_DOMINANT
  support_class: STRONG_GENERALIZATION
```

### Fix 5
No passage shows the second condition; it reads as a finding.

```
old:
  counterconditions: ["the harm to another does not benefit her: in Y1 she stands by", "the weaker party has wronged her or the class"]
```

```
new:
  counterconditions: ["the harm to another does not benefit her: in Y1 she stands by", "the weaker party has wronged her or the class (conjecture; no scene tests it)"]
```

### Fix 6
The model never says why she was in the lottery. She had been eliminated in the first half of the exam (COTE:Y2V10:spine16:para0286), and after the class came last the five eliminated pupils drew lots (COTE:Y2V10:spine17:para0103–0109).

```
old:
- {id: H05, event: "Refuses the escape offered to her, draws the losing slip, leaves", occurred: Y2V10, disclosed: Y2V10, known_to_character: "From the event", evidence: ["COTE:Y2V10:spine17:para0126–0176", "COTE:Y2V10:spine18:para0017–0086"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}}
```

```
new:
- {id: H05, event: "Eliminated in the first half of the special exam; when the class comes last, is one of the five eliminated pupils who must draw lots; refuses the escape offered to her, draws the losing slip, leaves", occurred: Y2V10, disclosed: Y2V10, known_to_character: "From the event", evidence: ["COTE:Y2V10:spine16:para0286", "COTE:Y2V10:spine17:para0103–0109", "COTE:Y2V10:spine17:para0126–0176", "COTE:Y2V10:spine18:para0017–0086"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}}
```

### Fix 7
Both cited remarks are volunteered: she opens the talk about Amasawa (COTE:Y2V04.5:spine13:para0304–0305) and warns Hashimoto unasked (COTE:Y2V09.5:spine14:para0426–0427).

```
old:
- {id: A04, capacity: "Sensing danger in people", demonstrated: true, limits: "Self-described vague sense, acquired from long company with Sakayanagi", willingness: "Says it when asked", evidence: ["COTE:Y2V04.5:spine13:para0305–0307", "COTE:Y2V09.5:spine14:para0426"], span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}}
```

```
new:
- {id: A04, capacity: "Sensing danger in people", demonstrated: true, limits: "Self-described vague sense, acquired from long company with Sakayanagi", willingness: "Says it unasked, in a sentence", evidence: ["COTE:Y2V04.5:spine13:para0305–0307", "COTE:Y2V09.5:spine14:para0426"], span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}}
```
