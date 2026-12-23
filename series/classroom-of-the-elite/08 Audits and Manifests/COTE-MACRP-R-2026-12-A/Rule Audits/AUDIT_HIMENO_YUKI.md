---
title: "Rule audit: HIMENO_YUKI"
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

# Rule audit: HIMENO_YUKI

Verdict: ACCEPT_WITH_FIXES

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| M01 | PASS | Y2V07:12:0268-0287 | Her own words. |
| M02 | PASS | Y2V07:12:0315-0341, 0378; Y2V09:14:0480; Y2V12.5:20:0667-0670, 0843 | Her own words. Y2V12.5 fits the limit "belief that it cannot be done". |
| M03 | PASS | Y2V09:14:0474-0476, 0645-0663 | Her own words, then an evening spent so. |
| R01 | PASS | Y2V05:14:0147-0170; Y2V07:12:0246-0287; Y2V12.5:12:0309-0357; counter Y2V12.5:20:0667-0670 | Interior narration calls the failure usual for her (Y2V12.5:12:0338), which carries the general wording. Y2V05 shows her on the side of the majority; the withheld doubt comes out in Y2V07. |
| R02 | PASS_WITH_BOUND | Y2V09:14:0104-0156, 0185-0198, 0262, 0436-0484; Y2V12.5:20:0605-0680, 0839-0843; Y2V07:12:0222-0274 | One full scene and one hedged one do not carry STRONG_GENERALIZATION. The Y2V07 talk of three, where she calls her classmates' reasons fine words and Kanzaki's stand a waste of time once he asks her, is a second occurrence, and the model lists it only as counterevidence. See Fixes 1 and 2. |
| R03 | PASS_WITH_BOUND | Y2V04.5:12:0447-0467, 0548-0553; Y2V09:14:0474-0478, 0645-0663 | Two scenes. But one exclusion is contradicted by a passage the rule itself cites: before four classmates and Ayanokoji she says that she does not like going about with friends (Y2V09:14:0474). See Fix 3. |
| R04 | PASS_WITH_BOUND | Y2V04.5:12:0498-0609; Y2V07:12:0295-0382; counter Y2V09:14:0185-0198 | The shout in Y2V04.5 is not an outburst under pressure: Ayanokoji proposes it as relief and she does it on a dare (0559-0587). Her frank words about the class come before it (0548-0553), not after, and no next step follows. Only Y2V07 shows the whole sequence. See Fix 4. |
| V01 | PASS_WITH_BOUND | Y2V07:12:0222-0225, 0268-0287; Y2V09:14:0121, 0149-0151, 0474-0484; Y2V04.5:12:0447-0457 | Matches, except that at the party she is curt and coarse before the girls of her class, to the narrator's surprise. See Fix 6. |
| V02 | PASS_WITH_BOUND | Y2V04.5:12:0498-0609 | Matches the deck. The bound "not with the whole class" holds, but part of this register is heard at the party. See Fix 6. |


## Uncited sample

| Scene | What happens | Would the model have led you right? |
|---|---|---|
| Y2V04.5:12:0403-0410 | At the class party seven girls size Ayanokoji up; she is one of the three who do not | Yes. S-Y2, R03 (says little). |
| Y2V09:14:0086-0099 | Fixes Watanabe with a hard look, as Kanzaki does, while he is asked for his promise of silence | Yes. D01 and the state S-Y2 (member of the group). |
| Y2V09:14:0262-0263 | Suggests calmly that lost love may be what drags Ichinose down | Yes. R02 and A01. |
| Y2V09:14:0713-0717 | Sees Karuizawa waiting for Ayanokoji, reads the situation, says goodbye with a small bow and walks off quickly | Yes. A01, N03. |
| Y2V12:17:0041-0064 | Sits in the first round of the deduction game among players who mostly give nothing away; no word of hers is reported | Yes, as far as it goes: the model claims nothing about it. |
| Y3V02:18:0071-0086 | Ayanokoji thinks of bringing her, Kanzaki and Hamaguchi into the gym as a meeting place; Watanabe finds it odd | Yes. The model holds outward facts only for Year 3; that she joined is not shown. |

She has no scene in Year 1, so the sample cannot reach further back.

## Boundary question

Four states, but the change that can be tested lies inside Year 2. The probe is AS_OF Y2V04.5, before the reform group (see the jsonl file).

## FIX LIST

### Fix 1
R02: Y2V07 is a second small-group scene of blunt speech and is missing from the occurrences; without it the support class is too high. There she needs to be asked twice first. Y2V07:12:0249-0254, 0268-0274.

```
old:
  occurrences: ["Y2V09 karaoke, several turns", "Y2V12.5 café, hedged: partial support only"]
  evidence: ["COTE:Y2V09:spine14:para0121 to COTE:Y2V09:spine14:para0151",
```

```
new:
  occurrences: ["Y2V07 corridor, three persons, after a silence and only when asked again", "Y2V09 karaoke, several turns", "Y2V12.5 café, hedged: partial support only"]
  evidence: ["COTE:Y2V07:spine12:para0252 to COTE:Y2V07:spine12:para0274", "COTE:Y2V09:spine14:para0121 to COTE:Y2V09:spine14:para0151",
```

### Fix 2
R02: the span must start where the added occurrence does. Y2V07:12:0252-0274.

```
old:
  disconfirmed_by: "She repeatedly hides disagreement inside a trusted small group"
  span: {valid_from: "Y2V09",
```

```
new:
  disconfirmed_by: "She repeatedly hides disagreement inside a trusted small group"
  span: {valid_from: "Y2V07",
```

### Fix 3
R03: the exclusion is contradicted by Y2V09:14:0474-0476, where she tells four classmates that she does not care for going about with friends.

```
old:
"announcing to the group that she dislikes such gatherings"
```

```
new:
"announcing at the gathering itself that she dislikes it (asked for her reasons in the small group, she does say so: COTE:Y2V09:spine14:para0474 to COTE:Y2V09:spine14:para0476)"
```

### Fix 4
R04: the shout on the deck is suggested to her and done on a dare, after her frank words about the class; it does not open her up. The full sequence is shown once. Y2V04.5:12:0548-0553, 0559-0587, 0600-0609.

```
old:
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V04.5 deck", "Y2V07 corridor"]
```

```
new:
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V07 corridor: the whole sequence", "Y2V04.5 deck: partial support only; coarse retorts, then frank words on the class, and last a shout that Ayanokōji proposed and dared her to (COTE:Y2V04.5:spine12:para0559 to COTE:Y2V04.5:spine12:para0587)"]
```

### Fix 5
D01: Kanzaki wins her over by saying that he may leave the class, and she calls it a threat. He denies the intent. The entry shows only her dependence. Y2V07:12:0297-0311.

```
old:
  leverage_and_dependence: "Depends on his going first in public"
```

```
new:
  leverage_and_dependence: "Depends on his going first in public. He won her over by telling her that he might leave the class; he denied that it was a threat, she called it one (COTE:Y2V07:spine12:para0297 to COTE:Y2V07:spine12:para0311)"
```

### Fix 6
V01: before the girls of her class she can be curt and coarse when she wants to leave; the narrator is surprised by it. Y2V04.5:12:0449-0457.

```
old:
  under_stress: "Sigh, false start, averted eyes; then a clear run"
```

```
new:
  under_stress: "Sigh, false start, averted eyes; then a clear run. When she wants to get away, curt and coarse even before the girls of her class (COTE:Y2V04.5:spine12:para0449 to COTE:Y2V04.5:spine12:para0455)"
```
