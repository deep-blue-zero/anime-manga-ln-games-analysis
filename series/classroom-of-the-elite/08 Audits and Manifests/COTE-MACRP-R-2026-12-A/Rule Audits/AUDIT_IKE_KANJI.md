---
title: "Rule audit: IKE_KANJI"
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

# Rule audit: IKE_KANJI

Verdict: ACCEPT_WITH_FIXES

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS_WITH_BOUND | Y1V08 s11 p0034-0038; Y2V01 s12 p0195-0202; Y2V05 s12 p0005-0011; Y2V07 s11 p0055-0063; Y1V11 s13 p0016-0020; Y1V02 s22 p0050-0058 | The habit is solid. The trigger "no personal stake" is contradicted by two of the four occurrences: in Y2V01 he has just seen that he is ranked last, in Y2V05 the narrator names his own risk. Fix 1. |
| R02 | PASS | Y1V03 s19 p0095-0151; Y2V03 s16 p0546-0566; Y1V03 s17 p0522-0538; Y1V03 s19 p0195-0201 | The sulk in s17 is correctly held as counterevidence. |
| R03 | PASS | Y1V04.5 s15 p0073-0111; Y1V07.5 s12 p0868-0881; Y1V11.5 s13 p0123-0165; Y2V02 s13 p0728-0740; Y2V03 s17 p0515-0562; Y2V04.5 s11 p0350-0378 | Six separate scenes. The successful confession is known only from his own report (Y2V04.5 s11 p0272, p0283). |
| R04 | PASS_WITH_BOUND | Y1V07.5 s12 p0838-0867; Y1V09 s16 p0368-0383; Y2V03 s17 p0438-0454; Y3V04 s16 p0295-0333; Y1V10 s16 p0377-0387; Y1V02 s16 p0029-0031, p0072-0073 | Holds for Shinohara. Not for "a close friend": all four occurrences are Shinohara, one attacker is Yamauchi (no outsider), and when Sudo was accused by another class Ike was the first to complain about him. Fixes 2 and 3. |
| R05 | PASS_WITH_BOUND | Y3V04 s17 p0110-0216, p0266-0291; Y3V04 s16 p0286, p0307, p0325, p0333; Y3V04 s19 p0250-0278; Y2V06 s14 p1109-1113 | Single episode, graded so. Missing: he publicly defends the withholding, and he has received his own tokens. "Goes along" is too soft without that. Fix 4. |
| R06 | PASS | Y1V02 s16 p0068-0073; Y1V04.5 s17 p0050-0061; Y1V10 s16 p0308-0315; Y3V04 s13 p0093-0103; Y3V04 s14 p0172-0194; Y3V04 s17 p0271-0291 | |
| R07 | PASS | Y1V03 s19 p0145-0151; Y2V10 s14 p0105-0140; Y3V04 s13 p0257-0275; Y1V01 s28 p0212-0219 | |
| M01 | PASS | Y2V03 s15 p0371-0407; Y2V03 s17 p0553; Y2V04.5 s11 p0283 | |
| M02 | PASS | Y1V01 s17 p0004-0008; Y1V01 s26 p0123-0129; Y2V09.5 s14 p0020-0029 | |
| M03 | PASS | Y1V11.5 s13 p0091-0111; Y2V09.5 s14 p0289-0293 | |
| M04 | PASS | Y1V03 s13 p0065-0073; Y3V04 s14 p0172-0194; Y3V04 s17 p0282-0291 | |
| V01-V03 | PASS | Y2V03 s17 p0520-0553; Y3V04 s13 p0095; Y2V01 s12 p0199; Y2V03 s17 p0441-0453; Y3V05 s12 p0128 | V03 rightly abstains. |

## Uncited sample

| Scene | Would the model have led me right? |
|---|---|
| Y1V02 s16 p0029-0031: Sudo is accused by three students of another class; Ike is first to call it the worst and to worry about points | No. R04 predicts immediate denial on a close friend's behalf. Fixes 2 and 3. |
| Y1V04.5 s17 p0402-0425: pities Katsuragi for having no one to give him a present and organises one | Mostly (M02, A02); the pity toward a supposed enemy is not in the model but does not contradict it. |
| Y2V05 s17 p0452-0466: first to protest when Ayanokoji names Kushida | Yes (R06). |
| Y2V12.5 s21 p0052-0062: before the class he speaks soberly of Maezono's expulsion and of never having thought about his future | Partly: M03 yes, R01 would predict a joke, which is also what Horikita expects. |
| Y3V01 s14 p0527-0536: jokes that the breakup explains Ayanokoji's transfer while the others are shaken | Yes (R01). |
| Y3V04 s12 p0216-0252: he goes first to Ayanokoji with a truce, is snubbed, then shouts | No. D05 and the state entry know only hostility and refusal. Fix 5. |

## Boundary question

Four states. One question written to `validation/boundary/IKE_KANJI.jsonl`, as of Y2V02.

## FIX LIST

### Fix 1
Two of the four occurrences have a direct personal stake (COTE:Y2V01:spine12:para0196, para0200; COTE:Y2V05:spine12:para0008-para0011). What matters is that no one can refuse or laugh at him personally, not that nothing touches him.

```
old:
  trigger: "A new rule, a teacher's announcement or an awkward group silence with no personal stake"
```

```
new:
  trigger: "A new rule, a teacher's announcement or an awkward group silence, including one that threatens his own place, as long as he need not admit a feeling or ask a favour of one person"
```

### Fix 2
All four occurrences concern Shinohara, and in Y1V09 the attacker is his own friend. When Sudo, accused by another class, needed defending, Ike complained first and changed sides only at Kushida's request (COTE:Y1V02:spine16:para0029-para0031, para0073).

```
old:
  trigger: "Someone he loves or a close friend is accused or attacked by an outsider"
```

```
new:
  trigger: "Shinohara is accused, mocked or threatened by anyone, his own friends included"
```

### Fix 3
Scope and counterevidence for Fix 2.

```
old:
  relationship_scope: "Shinohara above all; also Sudō and Yamauchi until proof turns him"
```

```
new:
  relationship_scope: "Shinohara. Not shown for male friends: he is first to complain about Sudō when another class accuses him (COTE:Y1V02:spine16:para0029 to COTE:Y1V02:spine16:para0031) and helps only after Kushida asks (COTE:Y1V02:spine16:para0073)"
```

### Fix 4
He tells the other classes that the withholding is a sound plan (COTE:Y3V04:spine16:para0325) and drives them off (para0333), while he has his own tokens (para0286). The victim is then told there is nothing to worry about (COTE:Y3V04:spine17:para0275).

```
old:
  response_family: ["Soft hedged objection", "Hand on her shoulder", "Goes along and covers for her", "Private promise to the victim"]
```

```
new:
  response_family: ["Soft hedged objection", "Hand on her shoulder", "Goes along, denies it to witnesses and defends the withholding of tokens to other classes while keeping his own share (COTE:Y3V04:spine16:para0286, COTE:Y3V04:spine16:para0325, COTE:Y3V04:spine17:para0200)", "Private promise to the victim that he does not keep"]
```

### Fix 5
D05 leaves out that in Y3V04 he offers a truce first and later apologises, and is rebuffed both times (COTE:Y3V04:spine12:para0216-para0218, para0242-para0252; COTE:Y3V04:spine13:para0270, para0275).

```
old:
refusal_capacity: "Openly refuses his company in Y3", modifies: [R04], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V04"}, evidence: [
```

```
new:
refusal_capacity: "Openly refuses his company in Y3V02; in Y3V04 offers a truce and then an apology, and turns hostile again when each is rebuffed", modifies: [R07], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V04"}, evidence: ["COTE:Y3V04:spine12:para0216 to COTE:Y3V04:spine12:para0218", "COTE:Y3V04:spine12:para0242 to COTE:Y3V04:spine12:para0252", "COTE:Y3V04:spine13:para0270 to COTE:Y3V04:spine13:para0275",
```
