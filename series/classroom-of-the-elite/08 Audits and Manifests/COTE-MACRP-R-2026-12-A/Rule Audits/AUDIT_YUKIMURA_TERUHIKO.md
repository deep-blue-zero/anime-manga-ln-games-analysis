---
title: "Rule audit: YUKIMURA_TERUHIKO"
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

# Rule audit: YUKIMURA_TERUHIKO

Verdict: ACCEPT_WITH_FIXES

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS_WITH_BOUND | Y1V06:spine14:0216–0233, 0362–0380; Y1V09:spine16:0798–0817; Y2V04.5:spine14:0250–0272; Y2V09:spine17:0001–0005; Y1V06:spine15:0382–0403 | He takes on a number he thinks he can manage. When the anxious Sakura asks to join, his first answer is to send her to Horikita's group. Fix 3. |
| R02 | PASS_WITH_BOUND | Y2V02:spine11:0001–0012, 0030–0040, 0216–0226, 0330–0392; Y3V01:spine12:0190–0200; Y3V01:spine14:0553–0600 | Right for Y2V02. In Y3V01 he asks once and gets no answer; he neither presses nor finds terms. One full case. Fix 1. |
| R03 | PASS | Y1V10:spine15:0092–0110; Y2V05:spine17:0884–0941, 1010–1045 | Single crisis, marked OBSERVED and BOUNDED_EXTRAPOLATION, as allowed. |
| R04 | PASS_WITH_BOUND | Y1V05:spine28:0094–0108; Y1V08:spine15:0155–0192, 0270–0292, 0538–0568; Y1V08:spine16:0010–0060 | Concealing and going on happens only in the camp of Y1V08, and one scene of it is entered twice. In Y1V05 he grumbles about the pairings and hides nothing. Fix 2. |
| R05 | PASS | Y1V11.5:spine12:0107–0128; Y2V05:spine13:0392–0427; Y2V05:spine17:0326–0332; Y3V01:spine16:0199–0201; counter Y1V11:spine16:0636–0663 | |
| R06 | PASS | Y1V07:spine12:0055–0073; Y1V11.5:spine12:0075–0098; Y2V05:spine17:0938–0941; Y2V10:spine16:0166–0180; counter Y1V11:spine16:0958–0966 | The Y2V10 apology is for a wrong answer in a quiz and carries little weight. |
| M01 | PASS | Y1V06:spine14:0372–0376; Y1V09:spine16:0812; Y2V06:spine14:1304–1309 | |
| M02 | PASS | Y1V06:spine14:0378; Y1V06:spine15:0336–0352 | |
| M03 | PASS | Y1V06:spine15:0220; Y2V05:spine17:0898; Y2V06:spine14:1304–1309 | |
| M04 | PASS | Y2V02:spine11:0339, 0355–0372; Y3V01:spine14:0571; Y1V06:spine14:0315–0322 | Y1V06:0319 is a demand for effort, not for openness; the other two carry the motive. |
| V01 | PASS | Y1V06:spine15:0359, 0371; Y2V02:spine11:0355–0372; Y2V05:spine17:1040 | |
| V02 | PASS_WITH_BOUND | Y1V03:spine17:0070–0082, 0182–0202; Y2V05:spine13:0392–0412; Y2V05:spine17:0327–0330; Y3V01:spine16:0200 | 俺 is right from Y1V04 on. In Y1V03 he says 僕 of himself. Fix 4. |
| V03 | PASS | Y1V04:spine33:0011–0018; Y1V11:spine16:0897–0948 | |
| V04 | PASS | Y2V02:spine11:0035–0040, 0339–0372; Y3V01:spine12:0195 | |
| V05 | PASS | Y2V12:spine15:0064–0087 | |

## Uncited sample

1. Y1V04:spine25:0117–0146, in the ship cabin. He is angry at being grouped with Karuizawa and Sotomura and questions Ayanokōji on whether he hides the special role for private gain. Right: @Y1 self-conception, M03.
2. Y1V08:spine12:0125–0230, first day as responsible student. He resents the office, avoids Ishizaki and says that enemies cannot become friends. Right: D06 gives the hostility before the change.
3. Y1V10:spine13:0332–0391, the class vote. He proposes that the five name one another for praise and keep quiet, and advises taking an invitation from another group if one comes. Right: M03 and the honest forecast in R03.
4. Y1V11:spine16:0083–0155, lunch with Ichinose's class. He holds that spying and silent threats are proper if they work, and calls her class too clean; then he ranks its solidarity above all others. Partly right: the arithmetic fits, but the model has no word of his tolerance for pressure on rivals.
5. Y2V04.5:spine14:0376–0405, meeting Ike and Shinohara. He cannot see that they are a couple and denies it on logical grounds. Neutral: the model says little about it and nothing wrong.
6. Y3V03:spine20:0258–0276, he hands Sudō a loaded magazine and is told to hide. Right: S-Y3V04.

## FIX LIST

### Fix 1
R02 claims a STRONG_GENERALIZATION from one full case. In Y3V01:spine14:0571–0597 he only asks once; no demand, agitation or terms follow. T03 itself calls the episode singular.

```
old:
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  occurrences: ['Perfect mathematics score, Y2V02', 'Unannounced transfer, Y3V01 (echo only)']
```

```
new:
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: ['Perfect mathematics score, Y2V02', 'Unannounced transfer, Y3V01 (echo only: he asks once, is refused and does not press)']
```

### Fix 2
R04 enters the cleaning scene (Y1V08:spine15:0276–0288) as a third occurrence although it belongs to the camp episode already listed, and Y1V05:spine28:0098–0104 shows open complaint about the pairings, no concealment. The central response rests on one episode.

```
old:
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  occurrences: ['Sports festival placings, Y1V05', 'Camp run, confession and offer of points, Y1V08 (one episode)', COTE:Y1V08:spine15:para0276 to COTE:Y1V08:spine15:para0288]
  evidence: ['COTE:Y1V05:spine28:para0098-0105',
```

```
new:
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: ['Sports festival placings, Y1V05 (worry for the class only; nothing hidden)', 'Camp run, cleaning, confession and offer of points, Y1V08 (one episode)']
  evidence: ['COTE:Y1V08:spine15:para0276-0288', 'COTE:Y1V05:spine28:para0098-0105',
```

```
old:
  counterevidence: []
  disconfirmed_by: While responsible for others he blames them for his own physical failure.
```

```
new:
  counterevidence: ['COTE:Y1V05:spine28:para0098-0101']
  disconfirmed_by: While responsible for others he blames them for his own physical failure.
```

### Fix 3
R01 omits the case nearest to its trigger that goes the other way: he first turns the willing and weak Sakura away because he cannot teach many (Y1V06:spine15:0390–0393).

```
old:
  counterconditions: [learner will not concentrate, first-year entry period before Y1V06]
```

```
new:
  counterconditions: [learner will not concentrate, 'more learners than he thinks he can teach: he first refers Airi to Horikita''s group, Y1V06', first-year entry period before Y1V06]
```

```
old:
  counterevidence: ['COTE:Y1V06:spine14:para0366-0368']
```

```
new:
  counterevidence: ['COTE:Y1V06:spine14:para0366-0368', 'COTE:Y1V06:spine15:para0390-0393']
```

### Fix 4
V02 says that 僕 occurs only as a plural for the boys. In the same quarrel he says 僕はいつまでもDクラスに居るつもりはない of himself (Y1V03:spine17:0077).

```
old:
  self_reference: 俺; once 僕ら for the boys collectively
```

```
new:
  self_reference: 俺; in the island quarrel of Y1V03 also 僕 for himself and 僕ら for the boys
```

```
old:
  evidence: ['COTE:Y1V03:spine17:para0071', 'COTE:Y2V05:spine13:para0367-0407',
```

```
new:
  evidence: ['COTE:Y1V03:spine17:para0071', 'COTE:Y1V03:spine17:para0077', 'COTE:Y2V05:spine13:para0367-0407',
```
