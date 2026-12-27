---
title: "Rule audit: ICHINOSE_HONAMI"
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

# Rule audit: ICHINOSE_HONAMI

**Verdict: ACCEPT_WITH_FIXES**

Reviewer A. Rule verdicts: 14 PASS, 5 PASS_WITH_BOUND. Long ranges were read with their middles abridged. Locators in the table are shortened to volume:spine:paragraph.

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS | Y1V10:18:0850; Y2V05:14:0062-0075; Y2V10:16:0908-0937; Y2V12.5:20:0475-0490; Y3V04:12:0357; both counter-passages | Five separate events. Source of the freeze corrected (Fixes 8, 9). |
| R02 | PASS | all cited | Distress hidden from class, shown to him; speaker and knower correct. |
| R03 | PASS_WITH_BOUND | all cited, plus Y1V09:13:0320-0322 | Bound: praise for goodness. Praise for leading is met differently from Y2V09 (Fixes 6, 7). |
| R04 | PASS | all cited |  |
| R05 | PASS | all cited |  |
| R06 | PASS | all cited |  |
| R07 | PASS_WITH_BOUND | all cited, plus Y2V09:18:0268-0278 | The line round her own class holds. "Does not ask for a name" is false (Fixes 1, 2). |
| R08 | PASS_WITH_BOUND | all cited, plus Y3V01:18:0139-0142 | Bound: speech is limited after the fact; touch usually precedes leave (Fix 3). |
| R09 | PASS_WITH_BOUND | all cited, plus Y3V01:18:0095-0103 | Bound: words only, no scheme. Kei and Ichinose sides both narrated in Y3V01; the latter was left out (Fixes 4, 5). |
| R10 | PASS | all cited |  |
| M01 | PASS | all cited |  |
| M02 | PASS_WITH_BOUND | all cited, incl. Y1V06:14:0736-0760 | Bound: classmates and accepted friends, within what she can do; Ryūen is not equally covered. |
| M03 | PASS | all cited |  |
| M04 | PASS | all cited | Correctly marked INFERRED. |
| M05 | PASS | all cited |  |
| V01 | PASS | all cited, plus searches for にゃ and 清隆くん | No にゃ from her after Year 1; she never says 清隆くん. |
| V02 | PASS | all cited |  |
| V03 | PASS | all cited |  |
| V04 | PASS | all cited |  |

## Uncited sample

- COTE:Y1V09:spine13:para0300 to COTE:Y1V09:spine13:para0341: declines Horikita's help and asks her to keep out so that her class is not targeted. R02, R03 and R10 lead right; the bashful reply became Fix 7.
- COTE:Y1V11:spine19:para0005 to COTE:Y1V11:spine19:para0066: the sabotaged final and the forfeited judo match. R01 leads right only through its countercondition, which cited the later report and not the scene (Fix 8).
- COTE:Y1V07.5:spine12:para0120 to COTE:Y1V07.5:spine12:para0167: has told Sakayanagi of the theft under cold reading. The model would have led right on the secret and its weight, with little help on how it got out.
- COTE:Y2V09:spine14:para0102 to COTE:Y2V09:spine14:para0143: her silence about leaving the student council, reported by others. The partial-truth pattern leads right.
- COTE:Y2V11:spine13:para0075 to COTE:Y2V11:spine13:para0090: absent, and Kei is already afraid of her. Consistent with R09; it is Kei's fear, not Ichinose's act.
- COTE:Y3V03:spine18:para0171 to COTE:Y3V03:spine18:para0196: the class put under Ayanokōji's command. Only partly right: D01 speaks of needing his strategy, not of handing over the class (Fix 10).

## Boundary question

Asked AS_OF Y3V01; see `validation/boundary/ICHINOSE_HONAMI.jsonl`.

## FIX LIST

### Fix 1
The model's own cited passage contradicts "does not ask for ... a name": on the radio she is the one who asks 『綾小路くんは誰を退学にする気なのかな』 (COTE:Y3V04:spine19:para0083); what she declines to ask is why it is Ibuki (COTE:Y3V04:spine19:para0094). A reconstruction built on the present wording would have her avoid the name.

```
old:
  response_family: ["accepts without pretending to like it", "does not ask for or offer a name", "offers to help the other side look for a way out", "admits the regret when asked"]
```

```
new:
  response_family: ["accepts without pretending to like it", "asks plainly who is meant, then accepts the choice without asking why; proposes no name herself", "offers to help the other side look for a way out", "admits the regret when asked"]
```

### Fix 2
Uncited counter-scene: threatened by Ryūen, she says of him by name 必要なら龍園くんに退学してもらうだけだね (COTE:Y2V09:spine18:para0273). It is conditional and Ryūen takes it for a bluff (COTE:Y2V09:spine18:para0277), but it bears directly on "proposes no name" and predates the rule's first occurrence.

```
old:
  counterevidence: ["COTE:Y3V05:spine15:para0080"]
```

```
new:
  counterevidence: ["COTE:Y3V05:spine15:para0080", "COTE:Y2V09:spine18:para0269 to COTE:Y2V09:spine18:para0277"]
```

### Fix 3
"asks leave or offers to undo" is softer than the scenes. She asks first once (COTE:Y2V09:spine16:para0641). Elsewhere contact comes first and leave afterwards: the arm and photograph, which he calls 事後承諾 (COTE:Y2V09.5:spine13:para0537 to COTE:Y2V09.5:spine13:para0541); leaning on him and naming it an accident (COTE:Y2V10:spine15:para0245 to COTE:Y2V10:spine15:para0246); the fingers, then an apology (COTE:Y3V02:spine18:para0186 to COTE:Y3V02:spine18:para0189). All these locators are already inside the rule's evidence ranges.

```
old:
  response_family: ["plain declaration without excuse", "asks leave or offers to undo", "engineers a small occasion with a cover", "withdraws a question that is not a friend's to ask"]
```

```
new:
  response_family: ["plain declaration without excuse", "touches him first and then asks leave, apologises or offers to undo it (asked beforehand once, Y2V09)", "engineers a small occasion with a cover", "withdraws a question that is not a friend's to ask"]
```

### Fix 4
The rule presents hostility only as Kei's perception. The narration on Ichinose's own side has her recognise a small black feeling in herself, 自分の中にも、小さくも黒い感情は存在するのだと知る, just before the wounding part of the talk (COTE:Y3V01:spine18:para0098 to COTE:Y3V01:spine18:para0101). The model mentions it nowhere.

```
old:
  alternatives: ["Real good will misread by jealous listeners", "Concealed hostility, as Kei perceives"]
```

```
new:
  alternatives: ["Real good will misread by jealous listeners", "Hostility: Kei perceives it, and narration on Ichinose's side has her recognise a small black feeling in herself once she senses Kei's relief (Y3V01), so it is not only Kei's projection"]
```

### Fix 5
Three locators sit in `occurrences`, so one conversation reads as three further occurrences. They support the small-talk and routine claims and belong in `evidence`; the locator for Fix 4 is added there.

```
old:
  occurrences: ["Y2V09 gym door", "Y3V01 Amasawa", "Y3V01 Kei", "Y3V05 Kei", "COTE:Y3V01:spine18:para0023 to COTE:Y3V01:spine18:para0039", "COTE:Y3V01:spine18:para0047", "COTE:Y3V01:spine18:para0072 to COTE:Y3V01:spine18:para0078"]
  evidence: ["COTE:Y2V09:spine18:para0176 to COTE:Y2V09:spine18:para0191", "COTE:Y3V01:spine15:para0302 to COTE:Y3V01:spine15:para0365", "COTE:Y3V01:spine18:para0104 to COTE:Y3V01:spine18:para0174", "COTE:Y3V05:spine15:para0083 to COTE:Y3V05:spine15:para0144", "COTE:Y3V05:spine15:para0188 to COTE:Y3V05:spine15:para0206"]
```

```
new:
  occurrences: ["Y2V09 gym door", "Y3V01 Amasawa", "Y3V01 Kei", "Y3V05 Kei"]
  evidence: ["COTE:Y2V09:spine18:para0176 to COTE:Y2V09:spine18:para0191", "COTE:Y3V01:spine15:para0302 to COTE:Y3V01:spine15:para0365", "COTE:Y3V01:spine18:para0023 to COTE:Y3V01:spine18:para0039", "COTE:Y3V01:spine18:para0047", "COTE:Y3V01:spine18:para0072 to COTE:Y3V01:spine18:para0078", "COTE:Y3V01:spine18:para0098 to COTE:Y3V01:spine18:para0101", "COTE:Y3V01:spine18:para0104 to COTE:Y3V01:spine18:para0174", "COTE:Y3V05:spine15:para0083 to COTE:Y3V05:spine15:para0144", "COTE:Y3V05:spine15:para0188 to COTE:Y3V05:spine15:para0206"]
```

### Fix 6
COTE:Y3V05:spine12:para0804 to COTE:Y3V05:spine12:para0812 and COTE:Y2V09:spine17:para0420 are about leading and sociability, not goodness, and in the second scene she goes on to accept that she did well as leader (COTE:Y2V09:spine17:para0424). The scope must say so.

```
old:
  counterconditions: ["Praise for a friend or for him, which delights her", "Praise for a small skill, which she jokes about"]
```

```
new:
  counterconditions: ["Praise for a friend or for him, which delights her", "Praise for a small skill, which she jokes about", "From Y2V09, praise for her work as leader: she demurs less and can accept it"]
```

### Fix 7
The rule rests on one listed occurrence, but a second clear one exists: Horikita praises her thought for others and she answers そんな立派なものじゃないけどね, a little bashful (COTE:Y1V09:spine13:para0320 to COTE:Y1V09:spine13:para0322).

```
old:
  occurrences: ["Y1V06 library"]
  evidence: ["COTE:Y1V06:spine14:para0774 to COTE:Y1V06:spine14:para0790", "COTE:Y2V09:spine17:para0420", "COTE:Y3V05:spine12:para0804 to COTE:Y3V05:spine12:para0812"]
```

```
new:
  occurrences: ["Y1V06 library", "Y1V09 to Horikita, while her secret is being used against her"]
  evidence: ["COTE:Y1V06:spine14:para0774 to COTE:Y1V06:spine14:para0790", "COTE:Y1V09:spine13:para0320 to COTE:Y1V09:spine13:para0322", "COTE:Y2V09:spine17:para0420", "COTE:Y3V05:spine12:para0804 to COTE:Y3V05:spine12:para0812"]
```

### Fix 8
The freeze is shown directly, not only reported: with thirty seconds to name an opponent for Albert she can name nobody and the match is forfeited (COTE:Y1V11:spine19:para0057 to COTE:Y1V11:spine19:para0066). What is second-hand is the reason given for it (COTE:Y1V11.5:spine12:para0791 to COTE:Y1V11.5:spine12:para0794).

```
old:
  counterconditions: ["She is frozen because every option sends a friend into danger (Y1V11, as reported)", "M03 is at stake at the same time (Y2V04)"]
```

```
new:
  counterconditions: ["She freezes and names nobody when every choice sends a friend into danger (Y1V11, shown; the reason is reported in Y1V11.5)", "M03 is at stake at the same time (Y2V04)"]
```

### Fix 9
Locator for Fix 8.

```
old:
  counterevidence: ["COTE:Y2V04:spine18:para0092 to COTE:Y2V04:spine18:para0109", "COTE:Y1V11.5:spine12:para0791 to COTE:Y1V11.5:spine12:para0794"]
```

```
new:
  counterevidence: ["COTE:Y2V04:spine18:para0092 to COTE:Y2V04:spine18:para0109", "COTE:Y1V11:spine19:para0057 to COTE:Y1V11:spine19:para0066", "COTE:Y1V11.5:spine12:para0791 to COTE:Y1V11.5:spine12:para0794"]
```

### Fix 10
Her dependence is understated. In Y3V03 she hands him command of her whole class: 一之瀬からは全て綾小路に一任するように言われている, says Kanzaki, adding that nobody left in the class would object (COTE:Y3V03:spine18:para0171 to COTE:Y3V03:spine18:para0173). No item of the model mentions it.

```
old:
  leverage_and_dependence: "Needs his strategy and nearness; he needs her class and her consent; he engineered several of the crises in which he helped"
```

```
new:
  leverage_and_dependence: "Needs his strategy and nearness, to the point of handing him command of her whole class in the Y3V03 exam (as Kanzaki relays it); he needs her class and her consent; he engineered several of the crises in which he helped"
```

### Fix 11
Locator for Fix 10.

```
old:
  evidence: ["COTE:Y1V09:spine17:para0340", "COTE:Y1V11.5:spine14:para1013 to COTE:Y1V11.5:spine14:para1055", "COTE:Y2V12:spine18:para0301 to COTE:Y2V12:spine18:para0317", "COTE:Y2V12.5:spine20:para0483 to COTE:Y2V12.5:spine20:para0549", "COTE:Y3V05:spine15:para0197 to COTE:Y3V05:spine15:para0210"]
```

```
new:
  evidence: ["COTE:Y1V09:spine17:para0340", "COTE:Y1V11.5:spine14:para1013 to COTE:Y1V11.5:spine14:para1055", "COTE:Y2V12:spine18:para0301 to COTE:Y2V12:spine18:para0317", "COTE:Y2V12.5:spine20:para0483 to COTE:Y2V12.5:spine20:para0549", "COTE:Y3V03:spine18:para0171 to COTE:Y3V03:spine18:para0173", "COTE:Y3V05:spine15:para0197 to COTE:Y3V05:spine15:para0210"]
```
