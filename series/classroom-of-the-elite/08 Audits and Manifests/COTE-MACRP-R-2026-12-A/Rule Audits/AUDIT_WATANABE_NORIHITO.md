---
title: "Rule audit: WATANABE_NORIHITO"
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

# Rule audit: WATANABE_NORIHITO

**ACCEPT_WITH_FIXES**

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS_WITH_BOUND | Y2V08 13:480-494, 910-918; 14:398-404; 15:180-195 | Right for Ryūen on the school trip. All three occurrences come from that one trip and that one boy; "by extension similarly threatening boys" has no scene. Ayanokōji's remark that he lacks the nerve to refuse is his reading, but the acts bear it out. |
| R02 | PASS_WITH_BOUND | Y2V08 13:924-933; 14:16-24; 15:110-121; 15:655-664 | Same limit: one trip, the same two boys. In 14:19 his plea is so quiet that only Ayanokōji, sitting beside him, hears it, so it is an intervention in name only. |
| R03 | PASS_WITH_BOUND | Y2V09 14:128-159, 192-201, 296-307, 421-429; Y2V12.5 20:718-725, 818-842 | Well supported toward Kanzaki and once toward Ayanokōji. The countercondition "a direct wish of Ichinose's that the matter rest" matches nothing in the cited scenes; what stops him in Y2V12.5 is Kanzaki talking over him. |
| R04 | PASS_WITH_BOUND | Y2V10 15:264-400; Y2V12.5 20:807-814; Y2V08 13:578-593 | One scene, graded as one. Two things are missing. He does not come back of himself: Ichinose stops the door, tells him to come in, and it is locked behind him. And his silence is not only conscience: she then offers to help him with Amikura, he accepts eagerly, and Ayanokōji reads this as a deal that puts him under her control. "Equal weight" is the model's own estimate; the text says it was the most he had to give. |
| R05 | PASS | Y2V09 14:534-565; Y3V02 18:23-50; Y3V05 16:24-56; Y2V10 15:364-389 | The shade scene stands both as evidence and as counterevidence. That can be defended (a small service, yet at ease alone with her), so no fix. That he acts so because it is Amikura is Amasawa's guess, and the model leaves it open. |
| R06 | PASS | Y2V08 14:389-397; Y3V02 18:56-69; Y3V05 16:101-128; Y2V08 13:578-593 | Clearest in Y3V02 (Shibata). The slip about Ichinose's feelings is listed against it. |

Counts: PASS 2, PASS_WITH_BOUND 4, NEEDS_TARGETED_SOURCE_REVIEW 0, INSUFFICIENT_EVIDENCE 0.

## Uncited sample

| Scene | Would the model have led you right? |
|---|---|
| Y1V11 19:41-43: one of three who learn karate in a week and lose at once | Yes. The Year 1 state gives only this and warns against more. |
| Y2V08 13:95-141: greets everyone; with Ayanokōji works out the seating so that Ryūen and Kitō are apart, and takes the seat by Kitō | Yes. M02 and D05; he picks the one who will leave him alone if not provoked. |
| Y2V09 14:128-159: tells Himeno she goes too far and Kanzaki that he always doubts; says they have no right to complain about the council | Yes. R03, and loyalty to Ichinose. |
| Y2V10 15:142-144, 187-191: joins Kanzaki "by chance", livens the talk, leaves happy at having spoken with Amikura | Yes. R05 and P02. |
| Y2V12 17:55-62: accused of a role in the discussion game, denies it and is argued over | Not covered. The model says nothing on how he holds up when accused before others. |
| Y3V03 19:223-229: calls Kanzaki to a feverish classmate, then runs to fetch the school's staff | Yes. "Practical helper". |

## FIX LIST

### Fix 1

R04 leaves out that he was called back and shut in, and overrates the secret (COTE:Y2V10:spine15:para0284 to para0297, para0362; already in the rule's evidence except the last).

```
old:
    response_family: ["first tries to flee", "over-formal submission", "takes blame", "offers a secret of equal weight", "keeps silent afterwards"]
```

```
new:
    response_family: ["first tries to flee", "called back and shut in, submits in over-formal speech", "once calmer takes the blame", "offers the most painful secret he has", "keeps silent afterwards, with a reason of his own once Ichinose offers help with Amikura"]
```

### Fix 2

R04's silence has a second motive that the text spells out (COTE:Y2V10:spine15:para0381 to para0397).

```
old:
    counterconditions: ["the parties are not friends", "a third person would be harmed by silence (untested)"]
```

```
new:
    counterconditions: ["the parties are not friends", "a third person would be harmed by silence (untested)", "do not read the silence as pure conscience: Ichinose secures it with an offer he wants, on Ayanokōji's reading"]
```

### Fix 3

Evidence for Fixes 1 and 2.

```
old:
"COTE:Y2V10:spine15:para0324 to COTE:Y2V10:spine15:para0361", "COTE:Y2V12.5:spine20:para0810 to COTE:Y2V12.5:spine20:para0811"]
```

```
new:
"COTE:Y2V10:spine15:para0324 to COTE:Y2V10:spine15:para0363", "COTE:Y2V10:spine15:para0381 to COTE:Y2V10:spine15:para0397", "COTE:Y2V12.5:spine20:para0810 to COTE:Y2V12.5:spine20:para0811"]
```

### Fix 4

D03 calls it an offer of help. By Ayanokōji's account it is a bargain that draws him from Kanzaki's circle to her side (COTE:Y2V10:spine15:para0386, para0399).

```
old:
    leverage_and_dependence: "She holds his secret and offered help; he holds hers"
```

```
new:
    leverage_and_dependence: "He holds hers; she holds his and has tied his hopes of Amikura to her goodwill, which Ayanokōji reads as bringing him under her control and away from Kanzaki's side"
```

### Fix 5

The Ichinose countercondition in R03 has no scene behind it; Kanzaki silences him (COTE:Y2V12.5:spine20:para0839).

```
old:
    counterconditions: ["physical menace", "a direct wish of Ichinose's that the matter rest"]
```

```
new:
    counterconditions: ["physical menace", "a firmer speaker talks over him, as Kanzaki does in Y2V12.5"]
```

### Fix 6

R01 rests on one boy on one trip (COTE:Y2V08:spine13:para0483, para0913; COTE:Y2V08:spine14:para0401).

```
old:
    relationship_scope: "Ryūen; by extension similarly threatening boys"
    mode: ORDINARY_DOMINANT
    support_class: DEMONSTRATED
```

```
new:
    relationship_scope: "Ryūen, on the school trip of Y2V08; other threatening boys untested"
    mode: ORDINARY_DOMINANT
    support_class: STRONG_GENERALIZATION
```

### Fix 7

R02 has the same limit (COTE:Y2V08:spine13:para0927; COTE:Y2V08:spine14:para0019 to para0021; COTE:Y2V08:spine15:para0113).

```
old:
    relationship_scope: "Kitō and Ryūen"
    mode: ACUTE_STRESS
    support_class: DEMONSTRATED
```

```
new:
    relationship_scope: "Kitō and Ryūen, on the school trip of Y2V08; one of the three pleas is too quiet for them to hear"
    mode: ACUTE_STRESS
    support_class: STRONG_GENERALIZATION
```
