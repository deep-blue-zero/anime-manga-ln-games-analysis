---
title: "Rule audit: KITO_HAYATO"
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

# Rule audit: KITO_HAYATO

Verdict: ACCEPT_WITH_FIXES

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS | Y2V08 s13 p0488-0511, p0915-0935; Y2V08 s15 p0079-0114, p0191-0195 | Three separate disputes, though all on one trip with one opponent; the scope says so. |
| R02 | PASS | Y1V07 s26 p0195-0233; Y2V10 s16 p0590-0610; Y2V11 s15 p0273-0302; Y3V01 s18 p0436 | |
| R03 | PASS_WITH_BOUND | Y2V04 s17 p1047-1098; Y2V08 s13 p1015-1031; Y2V12 s16 p0251-0282; Y2V08 s14 p0580-0589 | Two different triggers with one scene each, graded DEMONSTRATED and "general". It does not hold against Ryuen's side or outsiders. Fix 1. |
| R04 | PASS_WITH_BOUND | Y3V01 s20 p0080-0172; Y3V02 s13 p0239-0243; Y3V03 s15 p0248-0268, p0380-0389 | He tests the leader, yes; but only the first question is private. The force test happened once. Fixes 2 and 3. |
| R05 | PASS | Y2V08 s15 p0638-0668; Y3V02 s13 p0349-0354 | Single setting, graded so. |
| R06 | PASS_WITH_BOUND | Y2V08 s14 p0532-0589; Y3V01 s18 p0430-0436; Y3V01 s20 p0107-0116; Y3V03 s15 p0380-0389 | The trigger assumes he had not accepted Yamamura as a comrade; nothing says so. Fixes 4 and 5. |
| M01 | PASS | Y2V08 s15 p0653-0665; Y3V01 s20 p0088-0090 | |
| M02 | PASS | Y2V12 s16 p0275-0295; Y2V08 s14 p0523 | |
| M03 | PASS | Y2V11 s15 p0273-0299; Y2V10 s16 p0598-0610 | His later account denies attachment; the motive leaves that unsettled. |
| V01 | PASS_WITH_BOUND | Y2V08 s13 p0131, p0504, p0510; Y2V09.5 s17 p0246 | He also says 貴様 to Ayanokoji. Fix 6. |
| V02 | PASS | Y2V08 s13 p0961, p0981; Y2V08 s14 p0023, p0515 | 貴様 dominates; the pillow-fight shout has おまえ. |
| V03 | PASS | Y2V08 s15 p0084, p0663-0665; Y3V01 s20 p0088-0090 | |

## Uncited sample

| Scene | Would the model have led me right? |
|---|---|
| Y1V10 s18 p0177-0188: Katsuragi closes on Sakayanagi after Totsuka's expulsion; Kito and Hashimoto stand in his way, and she does the talking | Yes (R02). |
| Y2V10 s15 p0005-0012: he sends Hashimoto the message that calls the class leaders together | Yes (S-Y2 role, D04). |
| Y2V08 s16 p0006-0013: he watches television intently and does not answer when asked about the snowball fight | Partly. V01 gives the silence; what holds his attention is unknown. |
| Y2V12.5 s15 p0020-0022: Onodera saw him go at Ryuen in the dormitory lobby after the final exam, close to blows | No for R03: the contest was over and he did not let it go. Yes for D02 and M02. Fix 1. |
| Y3V03 s16 p0062-0066: Ryuen says the rear guard held out longer than he expected, and gives up the pursuit | Yes (A02). |

## Boundary question

Three states. One question written to `validation/boundary/KITO_HAYATO.jsonl`, as of Y2V10.

## FIX LIST

### Fix 1
R03 is one scene per trigger, not a general demonstrated rule. Outsiders were beaten until broken and made to kneel (COTE:Y2V08:spine14:para0585-para0587), and he goes at Ryuen again after the exam (COTE:Y2V12.5:spine15:para0020-para0022, reported by Onodera).

```
old:
    relationship_scope: general
    mode: MIXED
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: observed
    occurrences: [Y2V04 transceiver, Y2V08 pillow fight]
    evidence: ["COTE:Y2V04:spine17:para1089-1096", "COTE:Y2V08:spine13:para1021-1027"]
    counterevidence: ["COTE:Y2V12:spine16:para0261-0276", "COTE:Y2V08:spine14:para0587"]
```

```
new:
    relationship_scope: "errands, and shared living where bystanders object; not outsiders who threaten classmates, and not a defeat by Ryūen's class"
    mode: MIXED
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: observed once for each trigger
    occurrences: [Y2V04 transceiver, Y2V08 pillow fight]
    evidence: ["COTE:Y2V04:spine17:para1089-1096", "COTE:Y2V08:spine13:para1021-1027"]
    counterevidence: ["COTE:Y2V12:spine16:para0261-0276", "COTE:Y2V08:spine14:para0585-0587", "COTE:Y2V12.5:spine15:para0020-0022"]
```

### Fix 2
The Y3V02 question is asked at a lunch table of five and the Y3V03 question before the listening class (COTE:Y3V03:spine15:para0252, COTE:Y3V03:spine15:para0267).

```
old:
    response_family: [silence and avoidance first, then a blunt private question, a physical test, a conditional promise kept in action]
```

```
new:
    response_family: [silence and avoidance first, 'then a blunt question to the leader himself, in private or with classmates listening', a physical test (once), a conditional promise kept in action]
```

### Fix 3
Same error in the relationship entry.

```
old:
disclosure: direct and private, refusal_capacity: high, modifies: [R04, R06]
```

```
new:
disclosure: "direct; private in Y3V01, before classmates in Y3V02 and Y3V03", refusal_capacity: high, modifies: [R04, R06]
```

### Fix 4
Nothing in COTE:Y2V08:spine14:para0532-para0587 says he had not accepted Yamamura; Ayanokoji explains the move by her being his classmate (para0579). The doubt about "comrades" belongs to Y3V01 only.

```
old:
    trigger: people he has not accepted as comrades need help from him
```

```
new:
    trigger: a classmate close by is threatened or pushed about
```

### Fix 5
He does not say this. He begins 「俺はおまえを───」 and Ayanokoji cuts in and supplies the reason (COTE:Y3V01:spine20:para0111-para0112).

```
old:
resolution: left open; he says he had not accepted the leader, evidence:
```

```
new:
resolution: "left open; Ayanokōji cuts him off and supplies the reason, that he had not accepted the leader; his own reply only questions the word comrade", evidence:
```

### Fix 6
He says 「貴様が?」 to Ayanokoji (COTE:Y2V08:spine13:para0504), so 貴様 is not kept for Ryuen.

```
old:
address: おまえ or bare surname, register: plain one-line verdicts
```

```
new:
address: "おまえ or bare surname; 貴様 once to Ayanokōji in a dispute (COTE:Y2V08:spine13:para0504)", register: plain one-line verdicts
```

### Fix 7
The history entry leaves out how far the beating went (COTE:Y2V08:spine14:para0585-para0589).

```
old:
event: beats outside boys together with Ryūen, occurred: Y2V08, disclosed: "Y2V08, offstage and inferred from the result", known_to_character: true, evidence: ["COTE:Y2V08:spine14:para0580-0587"]
```

```
new:
event: "with Ryūen, beats five outside boys until their resistance is broken; they are brought back and made to kneel and beg pardon", occurred: Y2V08, disclosed: "Y2V08, offstage and inferred from the result; his own share is not shown", known_to_character: true, evidence: ["COTE:Y2V08:spine14:para0580-0589"]
```
