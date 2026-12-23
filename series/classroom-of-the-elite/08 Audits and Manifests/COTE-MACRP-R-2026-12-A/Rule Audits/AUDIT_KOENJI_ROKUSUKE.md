---
title: "Rule audit: KOENJI_ROKUSUKE"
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

# Rule audit: KOENJI_ROKUSUKE

Verdict: ACCEPT_WITH_FIXES

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| M01 | PASS | Y1V08:15:0073, 0098; Y2V04:16:0283-0290; Y2V12.5:18:0331 | Own words each time ("I obey no one"). |
| M02 | PASS | Y1V08:11:0807; Y1V10:18:0382; Y2V10:13:0472; Y2V10:16:0230-0268 | He answers correctly only when one error from elimination. |
| M03 | PASS | Y2V10:13:0420-0446; Y3V04:19:0359-0363 | Self-report before Wang and Ayanokoji. What the kindness was stays unknown. |
| M04 | PASS | Y1V08:12:0012-0020; Y2V06:12:0390-0428; Y2V09.5:12:0155-0173; Y3V05:15:0268-0270 | Money as a reason is in his own words at Y2V06:12:0395. |
| R01 | PASS | Y1V01:10:0055-0068; Y1V05:18:0141-0148; Y1V08:11:0765-0775; Y2V11:13:0795-0890; Y3V02:14:0080-0152; Y3V05:15:0268-0270; counter Y1V08:16:0045-0084 | Six separate scenes over three years. |
| R02 | PASS_WITH_BOUND | Y2V02:16:0045-0092; Y2V05:13:0598-0640, 0715-0760; Y3V02:14:0893-0925; Y3V05:15:0383-0413; counter Y1V08:16:0052-0058, Y1V10:13:0245, Y1V11:15:0245-0260 | Demonstrated with Horikita only. The fourth occurrence, Kuze, is a condition set while getting rid of a visitor: she accuses him of fobbing her off (0412) and he denies it (0413). No payment or performance yet. |
| R03 | PASS | Y2V04:16:0318-0374; Y2V10:13:0463-0493; Y2V12.5:18:0300-0372; Y3V02:14:0126-0151; counter Y1V08:11:0798-0834 | Four separate scenes, four senders. In Y2V12.5 the warning begins before any threat; that belongs to R06, see Fix 4. |
| R04 | PASS_WITH_BOUND | Y1V11:17:0066-0170; Y2V10:13:0411-0459; Y3V04:19:0336-0368 | Three separate acts and his own statement carry the rule. Not right: "done quietly" (Y1V11 is a public provocation of Hirata), `excludes: announcing the debt` (he announces it at Y2V10:13:0431, 0440 and withholds only what the kindness was), and the soft wording of Y1V11, where he carries her off against two protests. See Fixes 1 to 3. |
| R05 | PASS | Y1V03:43:0106-0111; Y1V05:26:0081; Y1V08:18:0110-0128; Y1V10:18:0379-0389; Y1V11:17:0151-0157; Y2V10:13:0418-0447 | Holds. |
| R06 | PASS_WITH_BOUND | Y1V03:17:0300-0328; Y1V08:15:0066-0100; Y2V11:13:0877; Y2V12.5:18:0300-0351; Y3V02:14:0904-0910; Y1V04:21:0217-0232; counter Y1V01:23:0018-0030 | "Leave it" is too strong for Y2V12.5: he stops Ayanokoji of his own accord and faults his treatment of others (0307-0325) and later names Ichinose and Ryuen as those toyed with (0351), all before Wang is mentioned (0352). See Fix 4. |
| R07 | PASS | Y1V05:26:0077-0094; Y1V10:18:0329-0342; Y1V11:17:0100-0109; Y2V04:16:0342-0374; counter Y3V03:17:0140-0240 | Holds. X03 gives a wrong cause for the counterexample, see Fix 5. |
| R08 | PASS | Y2V03:18:0120-0180; Y3V05:15:0284-0288, 0325-0345; counter Y1V08:18:0127 | Two scenes; grade BOUNDED_EXTRAPOLATION is right. |
| V01 | PASS | Y1V01:10:0063; Y1V02:24:0083-0093; Y1V08:15:0073, 0084; Y3V05:15:0401 | 僕 at Y1V02:24:0093 and Y1V08:15:0084 as stated. |
| V02 | PASS | Y2V02:16:0088; Y2V05:13:0737-0739; Y3V02:14:0139-0144 | Matches. |
| V03 | PASS | Y1V11:17:0095, 0115-0142; Y2V10:13:0347, 0412, 0440-0455; Y3V04:19:0359-0363 | Matches; in Y1V11 the lightness is over her protest. |


## Uncited sample

| Scene | What happens | Would the model have led you right? |
|---|---|---|
| Y1V01:20:0090-0122 | Takes the swimming race he is told to take, says he has no interest in contests but dislikes losing, and beats Sudo by five metres | Mostly. M04 and A01 give the display; "no interest in contests, but I do not like to lose" is not stated anywhere in the model. |
| Y1V04:21:0191-0245 | Hums through his room-mates' planning, calls the exam a simple quiz of finding a liar, names the target by telephone and goes to bathe | Yes. R01, and the first countercondition of R06. |
| Y1V08:13:0394-0500 | Mocks the bath-house contest, then joins it "to humour you" and enjoys winning | Yes. M04, R08 (no thought that he could lose). |
| Y1V10:18:0200-0258 | Tells Yamauchi before the result that he will be expelled, exposes that he has no written contract with Sakayanagi, and says he voted against him | Yes in substance: R02's respect for binding terms and R06. The cruelty of saying it before the whole class is not predicted. |
| Y2V04.5:15:0817-0850 | Has won 500,000 points in the treasure hunt as Wang's partner; nobody knows how the pair came about | No. The model never mentions the pairing, and a user would think he never teams with anyone. See Fix 6. |
| Y2V11:14:0236-0272 | Returns late to the camp room, pushes past the group leader, stretches, chooses his bed | Yes. R01; he does move a person aside bodily to pass (0242), without a blow. |
| Y3V01:18:0282-0291 | Is named for the few-person contest without being asked | Yes. A02 (tests are done, effort unpredictable). |

## Boundary question

Four states. The probe is AS_OF Y1V11, before the contract with Horikita (see the jsonl file).

## FIX LIST

### Fix 1
R04: he does announce the debt, before Wang and Ayanokoji. What he keeps back is what the kindness was. Y2V10:13:0431, 0440.

```
old:
  excludes: ["accepting repayment", "using her gratitude", "announcing the debt"]
```

```
new:
  excludes: ["accepting repayment", "using her gratitude", "telling her what the kindness was"]
```

### Fix 2
R04: Y1V11 is not quiet. He picks her up before Hirata and provokes him with it. Y1V11:17:0115-0133.

```
old:
  winning_priority: "M03, done quietly"
```

```
new:
  winning_priority: "M03; the cause stays unsaid, though the act itself may be public and provoking (Y1V11)"
```

### Fix 3
R04: "overrides her stated wish" is too soft for Y1V11:17:0115-0134. She says that she is not hurt and asks to be put down; he refuses, says he has taken possession of her, and carries her on.

```
old:
  characteristic_error: "Overrides her stated wish (Y1V11) or moves her about physically without explanation (Y3V04) while helping"
```

```
new:
  characteristic_error: "Handles her bodily without consent while helping: in Y1V11 he picks her up, ignores her saying that she is unhurt and her request to be put down, and jokes that she is his now (COTE:Y1V11:spine17:para0115 to COTE:Y1V11:spine17:para0134); in Y3V04 he moves her about without explanation"
```

### Fix 4
R06: he stops Ayanokoji unasked and rebukes his recent conduct (the expulsion of Maezono, toying with Ichinose and Ryuen) before Wang is brought up. Y2V12.5:18:0302-0325, 0351. The rule as written says he would warn only if the plan touched him or Wang.

```
old:
  counterconditions: ["Using it at once ends a tedious duty (Y1V04)", "The plan touches him or Wang: he warns"]
```

```
new:
  counterconditions: ["Using it at once ends a tedious duty (Y1V04)", "The plan touches him or Wang: he warns", "Once, in Y2V12.5, he stops Ayanokōji unasked and warns him about his recent conduct before Wang is mentioned; he compares it to waving off a fly, and the real reason is not given (COTE:Y2V12.5:spine18:para0302 to COTE:Y2V12.5:spine18:para0325, COTE:Y2V12.5:spine18:para0351)"]
```

### Fix 5
X03: they did not challenge him. He did not know they were there; he heard Komiya shouting mock challenges to him and firing, and tried the game on a whim. Y3V03:17:0212-0219.

```
old:
Permitted by the game and set off by their challenge; he spares
```

```
new:
Permitted by the game; he came on them by chance, drawn by Komiya's taunts and shots, which were not meant to reach him, and tried it on a whim; he spares
```

### Fix 6
D03: the Y2V04.5 treasure hunt, in which he and Wang won as a pair, is in the portrait but not in the model. It is the only voluntary partnership of his that the search turned up. Y2V04.5:15:0817-0820.

```
old:
leverage_and_dependence: "Feels a debt she does not know", disclosure
```

```
new:
leverage_and_dependence: "Feels a debt she does not know; was her partner in the Y2V04.5 treasure hunt, 500,000 points, by what route is UNKNOWN (COTE:Y2V04.5:spine15:para0817 to COTE:Y2V04.5:spine15:para0820)", disclosure
```

> **Correction by the coordinator.** リトルガール at `COTE:Y2V12.5:spine18:para0351` is Sakayanagi (compare `COTE:Y1V07:spine26:para0221`), not Ichinose as the notes on R06 say. Neither the model nor the portrait repeats the slip.
