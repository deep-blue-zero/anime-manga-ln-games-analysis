---
title: "Rule audit: SAKURA_AIRI"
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

# Rule audit: SAKURA_AIRI

**Verdict: ACCEPT_WITH_FIXES**

Reviewer A. Rule verdicts: 12 PASS, 4 PASS_WITH_BOUND. Locators in the table are shortened to volume:spine:paragraph.

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS | all cited, incl. counter-passages | Four different settings. Kushida, Karuizawa and Ichinose scenes read separately; Kiyotaka's guess that she hides something is kept as his. |
| R02 | PASS | all cited | Kiyotaka's part in Y1V04.5 and Y1V06 is given among the alternatives. Span corrected (Fix 6). |
| R03 | PASS_WITH_BOUND | all cited | One event, correctly OBSERVED. Bound: the stalker case; the countercondition about a direct question naming the danger is untested. |
| R04 | PASS_WITH_BOUND | all cited, plus Y2V05:17:0860-1022 and Y2V05:18:0093-0106 | Bound: self-disparagement is general; volunteering to go is one coerced scene (Fixes 1 to 4). |
| R05 | PASS_WITH_BOUND | all cited, plus Y1V10:15:0091-0105 | Bound: Haruka, and once Kiyotaka. The Y1V03 occurrence is an accusation, not a sacrifice for her. |
| R06 | PASS_WITH_BOUND | all cited, plus Y2V04.5:14:0020-0060, 0095-0130, 0185-0240 | Bound: one afternoon, among friends only; plain compliance on another occasion (Fix 5). |
| M01 | PASS | all cited |  |
| M02 | PASS | all cited |  |
| M03 | PASS | all cited |  |
| M04 | PASS | all cited | Undeclared throughout; correctly ENACTED. |
| M05 | PASS | all cited | Public posts, marked as such. |
| V01 | PASS | all cited |  |
| V02 | PASS | all cited |  |
| V03 | PASS | all cited |  |
| V04 | PASS | all cited |  |
| V05 | PASS | all cited |  |

## Uncited sample

- COTE:Y1V02:spine32:para0020 to COTE:Y1V02:spine32:para0079: repeats her testimony to Chabashira, who doubts it to her face; she shrinks but stays, and apologises for not speaking sooner. R02 leads right, and R01's countercondition (already decided on the disclosure) covers the shrinking.
- COTE:Y1V03:spine17:para0619 to COTE:Y1V03:spine17:para0670: offers to gather wood with Kiyotaka, hides behind him from Yamauchi and politely turns down his help. Right (R01, M04).
- COTE:Y1V04.5:spine24:para0102 to COTE:Y1V04.5:spine24:para0140: arrives half an hour early, afraid she has angered Kushida, and is relieved to find Kiyotaka. Right (D01, D03).
- COTE:Y1V09:spine12:para0203 to COTE:Y1V09:spine12:para0228: thinks Yamauchi's romance may be real and sounds Kiyotaka out about Karuizawa. Partly right: M04 has the attachment and its silence, but not that she fishes sideways for his view. Too small to need a fix.
- COTE:Y1V11:spine15:para0100 to COTE:Y1V11:spine15:para0111: worries over Kiyotaka as commander and says she would use up a protection point at once for fear of resentment. Right (M02, R04).
- COTE:Y2V03:spine14:para0154 to COTE:Y2V03:spine14:para0174: quietly sorry not to share his route. Right (M04).

## Boundary question

Asked AS_OF Y1V04; see `validation/boundary/SAKURA_AIRI.jsonl`.

## FIX LIST

### Fix 1
The surrender happened once and under pressure the rule does not state: Kiyotaka names her as last (COTE:Y2V05:spine17:para0871), calls a show of hands that gives her three (COTE:Y2V05:spine17:para0884 to COTE:Y2V05:spine17:para0887), a classmate says out loud that cutting the least useful is not so bad (COTE:Y2V05:spine17:para0947), Haruka has offered her own expulsion (COTE:Y2V05:spine17:para0910), he says no other choice exists (COTE:Y2V05:spine17:para0950), and the clock runs out. In Y1V10, unpressed, she only fears the votes (COTE:Y1V10:spine13:para0401). As worded, any ranking makes her volunteer.

```
old:
  response_family: ["say aloud that she is of no use", "defend a stronger but disliked candidate", "accept the verdict and thank people"]
```

```
new:
  response_family: ["say aloud that she is of no use", "defend a stronger but disliked candidate", "accept the verdict and thank people, shown only at the Y2V05 vote, after she had been publicly singled out and her friend had offered to go in her place"]
```

### Fix 2
Coercion is a rival reading of the consent and must stand among the alternatives. Kiyotaka says afterwards that he counted on her finding it hard to plead for herself and gave the last push himself (COTE:Y2V05:spine18:para0104 to COTE:Y2V05:spine18:para0106); that is his account, not hers.

```
old:
  alternatives: ["Fear of being resented, not agreement", "Kiyotaka's voice in particular makes the verdict final"]
```

```
new:
  alternatives: ["Fear of being resented, not agreement", "Kiyotaka's voice in particular makes the verdict final", "Consent extracted: public ranking, a show of hands, a deadline and a friend held hostage to the outcome left no answer she could bear"]
```

### Fix 3
Two occurrences, of which only one shows acceptance. DEMONSTRATED overstates that; the same grade as R05 fits.

```
old:
  characteristic_error: "Takes a present score for a truth about the person."
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
```

```
new:
  characteristic_error: "Takes a present score for a truth about the person."
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
```

### Fix 4
Locators for Fixes 1 and 2.

```
old:
  occurrences: ["fears criticism votes and defends Koenji, Y1V10", "asks to be voted out, Y2V05"]
  evidence: ["COTE:Y1V03:spine27:para0025", "COTE:Y1V10:spine13:para0401", "COTE:Y1V10:spine13:para0447-0449", "COTE:Y2V05:spine17:para0960-0965", "COTE:Y2V05:spine17:para0987"]
```

```
new:
  occurrences: ["fears criticism votes and defends Koenji, Y1V10", "asks to be voted out, Y2V05"]
  evidence: ["COTE:Y1V03:spine27:para0025", "COTE:Y1V10:spine13:para0401", "COTE:Y1V10:spine13:para0447-0449", "COTE:Y2V05:spine17:para0871-0887", "COTE:Y2V05:spine17:para0910", "COTE:Y2V05:spine17:para0947-0950", "COTE:Y2V05:spine17:para0960-0965", "COTE:Y2V05:spine17:para0987", "COTE:Y2V05:spine18:para0104-0106"]
```

### Fix 5
Uncited counter-scene inside the rule's own span: on the morning of the vote Haruka pushes her forward to ask Kiyotaka for time (ほら愛里。ちゃんと言うって決めたんでしょ?); she does it at once, flustered, with no protest and no condition (COTE:Y2V05:spine13:para0124 to COTE:Y2V05:spine13:para0131).

```
old:
  counterevidence: ["COTE:Y1V07:spine16:para0161"]
```

```
new:
  counterevidence: ["COTE:Y1V07:spine16:para0161", "COTE:Y2V05:spine13:para0124-0131"]
```

### Fix 6
`evidence_through: Y2V05` is not borne out: the latest passage R02 cites is Y1V06. The Year 2 use is an extension of the rule, not evidence for it.

```
old:
  disconfirmed_by: "A comparable decision in which she knowingly lets a proxy speak for her and is content."
  span: {valid_from: Y1V02, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}
```

```
new:
  disconfirmed_by: "A comparable decision in which she knowingly lets a proxy speak for her and is content."
  span: {valid_from: Y1V02, valid_until: Y2V05, closed_by: null, evidence_through: Y1V06}
```
