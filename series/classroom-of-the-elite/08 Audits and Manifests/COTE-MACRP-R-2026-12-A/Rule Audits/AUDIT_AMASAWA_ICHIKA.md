---
title: "Rule audit: AMASAWA_ICHIKA"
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

# Rule audit: AMASAWA_ICHIKA

Verdict: ACCEPT_WITH_FIXES

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS | Y2V01:spine13:0796–0839; Y2V09:spine13:0145–0200; Y3V01:spine15:0290–0326; counter Y3V02:spine19:0058–0070 | Uncited Y2V02:spine14:0234–0240 (tries to slap Nanase to see) also fits. |
| R02 | PASS | Y2V03:spine20:0490–0640; Y2V04:spine13:0236–0264; Y2V04.5:spine16:0676–0681; Y3V05:spine16:0290–0335; counter Y2V01:spine18:0036–0050 | The club is Ayanokōji's inference and is marked so. The Y2V03 motive is her own account to Yagami. |
| R03 | PASS_WITH_BOUND | Y2V04:spine12:0024–0034; Y2V04.5:spine16:0744–0746; Y3V05:spine11:0043–0055; Y3V05:spine16:0230; counters Y2V06:spine14:0915–0935, Y2V07:spine17:0444–0469 | Right about what she declares. In Y2V07:spine15:0446–0473 she does take a side by force, for Yagami's secrecy, with Kushida as hostage. Fix 1. |
| R04 | PASS_WITH_BOUND | Y2V08:spine12:0413–0464; Y2V11:spine18:0265–0285; Y2V12:spine13:0318–0351; Y2V07:spine15:0506, spine17:0444–0457; counter Y2V04:spine12:0030–0032 | The Y2V07 occurrence is only half obedience: told to show herself to nobody, she opens the door. Fix 2. |
| R05 | PASS_WITH_BOUND | Y3V04:spine15:0170–0243; Y3V05:spine11:0043–0050; Y3V05:spine16:0405–0441; Y3V05:spine17:0050 | Only for Nanase's offer, two meetings of one recruitment. The stated relationship scope already says so. |
| R06 | PASS | Y2V02:spine12:0465–0480; Y3V05:spine16:0134–0160, 0470–0480, 0890–0923; counter Y3V04:spine15:0133–0134 | In Y2V02 she uses what she saw at once, to get into the room by threat of exposure. |
| R07 | PASS | Y2V08:spine12:0410–0482; Y3V05:spine12:0640–0696 | |
| R08 | PASS_WITH_BOUND | Y2V11:spine18:0190–0285; Y2V08:spine12:0445–0450 | One episode, marked OBSERVED and BOUNDED_EXTRAPOLATION, as allowed. The threat against Asahina, which brings Nagumo there, is missing. Fix 3. |
| M01 | PASS | Y2V01:spine13:0796–0839; Y3V05:spine11:0051–0055 | |
| M02 | PASS | Y2V04:spine13:0150–0192; Y3V05:spine11:0038–0046; Y3V05:spine12:0691–0693 | |
| M03 | PASS | Y2V04:spine12:0030–0034; Y2V11:spine18:0236–0243; Y3V05:spine11:0026–0030 | |
| M04 | PASS_WITH_BOUND | Y3V05:spine11:0056–0060; Y3V04:spine15:0213–0241; Y2V04:spine12:0019–0023 | The threat is new in Y3V04; the wish is not. Fix 4. |
| V01 | PASS | Y2V09:spine13:0145–0200; Y3V01:spine15:0290–0326 | |
| V02 | PASS | Y2V04.5:spine16:0660–0748; Y2V07:spine17:0444–0459 | |
| V03 | PASS | Y3V05:spine11:0001–0060; Y3V05:spine16:0134–0160 | |

## Uncited sample

1. Y2V04.5:spine13:0251–0300, Sakayanagi's challenge on deck. Amasawa puts off the contest, notices she has been followed, says she would hit a disabled person without scruple, and is sad rather than playful. Mostly right (R07, A02); R01 alone would have predicted immediate play.
2. Y2V07:spine15:0399–0473, behind the pool. She takes Kushida away from her work, stops her mouth, grips her arm till it hurts, threatens to break it and begins to. The model would have led me wrong: R03 expects abstention and D05 speaks only of a threat to reveal the past.
3. Y2V11:spine13:0565–0625, she has talked her way into Nagumo's group and gives two harmless reasons for it. Right: R07 and R03 (tells less than she knows); the true reason comes out only in R08's scene.
4. Y2V02:spine14:0195–0226, Hōsen's offer to team up. Obscene teasing, no fear of being hit, asks what she would be paid. Right: R01.
5. Y3V01:spine15:0365–0382, after Ichinose has gone. She pinches her own cheek, revises her low view of Ichinose and laughs at herself. Right: R01's characteristic error.
6. Y3V05:spine12:0619–0640, meeting Ayanokōji on deck. She warns him lightly about gossip over Shiina and drops it when he does not mind. Right: R05, N03.

## FIX LIST

### Fix 1
The model has no trace of her assault on Kushida at the festival (Y2V07:spine15:0447–0473): hand over the mouth, a painful grip, the threat to break an arm and the start of doing it, to keep Yagami's name from Ayanokōji. It is the clearest case against R03, and D05 calls her hold on Kushida only a threat to reveal her past.

```
old:
- {id: X02, against: "R02",
```

```
new:
- {id: X04, against: "R03", conduct: "At the cultural festival she covers Kushida's mouth, grips her arm until it hurts, threatens to break it and begins to do so, so that Yagami's name is not said to Ayanokōji", resolution: "Cornered, she does take a side by force: Yagami's secrecy over Ayanokōji's request to stop. Kushida is used as a hostage. Only being overpowered ends it", evidence: ["COTE:Y2V07:spine15:para0446 to COTE:Y2V07:spine15:para0473"], span: {valid_from: "Y2V07", valid_until: "Y2V07", closed_by: "Y2V07", evidence_through: "Y2V07"}}
- {id: X02, against: "R02",
```

```
old:
leverage_and_dependence: "Knows her past and uses the threat of it", disclosure: "Plain about her enjoyment", refusal_capacity: "High", modifies: ["R01", "R02"], span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y2V09"}, evidence: [
```

```
new:
leverage_and_dependence: "Knows her past and uses the threat of it; beats her in Y2V03 and hurts and tries to break her arm in Y2V07", disclosure: "Plain about her enjoyment", refusal_capacity: "High", modifies: ["R01", "R02", "R03"], span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y2V09"}, evidence: ["COTE:Y2V07:spine15:para0446 to COTE:Y2V07:spine15:para0473",
```

```
old:
  counterevidence: ["COTE:Y2V06:spine14:para0922 to COTE:Y2V06:spine14:para0926",
```

```
new:
  counterevidence: ["COTE:Y2V07:spine15:para0446 to COTE:Y2V07:spine15:para0473", "COTE:Y2V06:spine14:para0922 to COTE:Y2V06:spine14:para0926",
```

### Fix 2
R04 counts Y2V07 as compliance without a locator. He told her to watch and to show herself to nobody (Y2V07:spine15:0506); she watched, then came in to stop Yagami (Y2V07:spine17:0444–0457).

```
old:
  occurrences: ["Y2V07 goes to watch the council room",
```

```
new:
  occurrences: ["Y2V07 goes to watch the council room, but shows herself although he told her not to",
```

```
old:
  counterevidence: ["COTE:Y2V04:spine12:para0030 to COTE:Y2V04:spine12:para0032"]
```

```
new:
  counterevidence: ["COTE:Y2V04:spine12:para0030 to COTE:Y2V04:spine12:para0032", "COTE:Y2V07:spine15:para0506", "COTE:Y2V07:spine17:para0444 to COTE:Y2V07:spine17:para0457"]
```

### Fix 3
R08 leaves out that she forced the meeting by threatening to beat Asahina, who had no part in Yagami's removal (Y2V11:spine18:0191–0198; the narration confirms that she meant it).

```
old:
  response_family: ["chooses a lesser target connected with the loss",
```

```
new:
  response_family: ["chooses a lesser target connected with the loss", "threatens to beat an uninvolved person (Asahina) to make him come",
```

```
old:
  evidence: ["COTE:Y2V11:spine18:para0209 to COTE:Y2V11:spine18:para0246",
```

```
new:
  evidence: ["COTE:Y2V11:spine18:para0191 to COTE:Y2V11:spine18:para0198", "COTE:Y2V11:spine18:para0209 to COTE:Y2V11:spine18:para0246",
```

### Fix 4
M04 is dated from Y3V04, but in Y2V04 she already says that she wants to live more freely and not be shut up in that world for life (Y2V04:spine12:0022–0023).

```
old:
  span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y3V05:spine11:para0056 to COTE:Y3V05:spine11:para0060",
```

```
new:
  span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y2V04:spine12:para0022 to COTE:Y2V04:spine12:para0023", "COTE:Y3V05:spine11:para0056 to COTE:Y3V05:spine11:para0060",
```

### Fix 5
X03 words a threat softly. The Japanese has her on the side that would "erase" Horikita (Y3V05:spine16:0413, 消す側に回る), not merely keep her quiet.

```
old:
Thinks that she would silence Horikita if his past leaked,
```

```
new:
Thinks that she would have to be the one to get rid of Horikita (消す側に回る) if Horikita leaked his past,
```
