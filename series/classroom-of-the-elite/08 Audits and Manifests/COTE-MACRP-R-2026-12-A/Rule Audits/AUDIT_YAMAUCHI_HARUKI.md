---
title: "Rule audit: YAMAUCHI_HARUKI"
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

# Rule audit: YAMAUCHI_HARUKI (model through Y3V05)

Verdict: `ACCEPT_WITH_FIXES`

The central reading, doubt bought off by a prize, is well supported, and the two crisis rules are graded as single events. Corrections: he does once laugh a boast away in front of Ike; the Shinohara scene is sexual humiliation out of revenge, not an approach to an easy target; two acts are named too mildly in R01; and he did find out that Ayanokōji had deceived him about the address. Short locators are volume:spine.paragraph.

## Rules

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | `PASS_WITH_BOUND` | Y1V03:35.0162-0187; Y1V04.5:33.0080-0123; Y1V10:17.0484-0516; Y1V04:21.0042-0093; Y1V04:39.0128 | Three independent scenes. "Mud" and "filming plan" hide who is harmed: a girl who is unwell, and girls filmed while changing, which he himself calls a crime. In Y1V04 the same kind of prize did not carry him past hesitation before time ran out. Fix 1. |
| R02 | `PASS_WITH_BOUND` | Y1V01:22.0195-0198; Y1V02:22.0277-0283; Y1V04.5:17.0394-0406; Y1V10:12.0042-0045 | Three scenes fit. The fourth, uncited, contradicts "excludes" and meets the rule's own test for being wrong: Ike calls his boast a lie and he laughs it off. Fixes 2 and 3. |
| R03 | `PASS` | Y1V10:16.0249-0328; Y1V10:16.0402-0416 | One crisis, OBSERVED and BOUNDED_EXTRAPOLATION. Who invents and who reports is clear: Kushida did carry the request, but at his asking. |
| R04 | `PASS_WITH_BOUND` | Y1V01:18.0057-0067; Y1V03:17.0642-0652; Y1V03:35.0061-0063; Y1V09:16.0356-0379 | The Sakura scenes fit. Shinohara is neither low in standing nor easy to approach; he asks before the class whether she sold herself, demands proof, and calls it revenge. Fix 7. |
| R05 | `PASS` | Y1V04.5:26.0206-0239; Y1V04.5:27.0239-0242 | One scene, correctly graded; the relapse is listed. |
| M01 | `PASS` | Y1V01:12.0192; Y1V01:18.0061; Y1V10:17.0463-0464 | The third passage is narration of his thoughts. |
| M02 | `PASS` | Y1V04.5:24.0043-0046; Y1V04.5:26.0230-0232; Y1V10:17.0431-0432 | Self-report in the first two; the third is narration. |
| M03 | `PASS` | Y1V10:16.0402; Y1V10:17.0486-0488 | Self-report, confirmed by narration. |
| V01 | `PASS` | Y1V01:22.0107-0126; Y1V04.5:33.0101; Y1V07.5:13.0457-0482 | Register as described. |
| V02 | `PASS` | Y1V04.5:26.0188-0195; Y1V10:17.0427-0441; Y1V10:17.0509-0516 | Stammering eagerness and quick surrender confirmed. |
| V03 | `PASS` | Y1V10:16.0249-0328; Y1V10:18.0309-0348 | Confirmed. The scream follows the result, not the accusation. |

## Uncited sample

| Scene | Year | What happens | Would the model have led right? |
|---|---|---|---|
| Y1V02:18.0003-0036, lunch talk about girls | Year 1, spring | Gives up Kushida as out of reach and settles for "not ugly"; grows curious about Horikita at Sudō's words. | Yes. R04, M02. |
| Y1V04:21.0042-0093, the promised address | Year 1, summer | Chokes Ayanokōji from behind, learns that the promise was a lie, rages, then is talked into winning the exam for Sakura's sake. | Partly. R01 leads right for the ending. D03 ("without grasping it", trust "unexamined") would leave out his discovery and anger. Fix 5. |
| Y1V06:11.0041-0048 and 14.0023-0024 | Year 1, autumn | He and Ike stop inviting Ayanokōji once he proves fast; when Sudō calls him useless he glares and says nothing. | Partly. The model treats his trust in Ayanokōji as even through the year; the cooling is missing from it. |
| Y1V08:11.0467-0476, a place in the Class A group | Year 1, winter | After Ike volunteers for the safe place he does the same, and wins it by drawing. | Yes. M03, though the model dates that motive only from Y1V10. |
| Y1V10:12.0040-0045, test results | Year 1, March | Says he studied only the night before; Ike says he crammed daily; he answers "did I?" and laughs. | No. R02 and N01 predict denial. Fixes 2 to 4. |
| Y1V10:16.0701, report by Hirata | Year 1, March | On the eve of the vote he came to Hirata alone and asked him to vote against Ayanokōji. | Yes for conduct (R03); the model calls it an inference. Fix 6. |

## Boundary question

One state only (`@Y1`); he leaves the school in Y1V10. The boundary file records `single_state`.

## FIX LIST

### Fix 1

The victims disappear behind the labels: he rubs mud into the hair of Horikita, who is unwell (COTE:Y1V03:spine35:para0173 to COTE:Y1V03:spine35:para0175), and joins in filming girls while they change, which he has himself called a crime (COTE:Y1V04.5:spine33:para0101).

```
old:
occurrences: [Y1V03 mud, Y1V04.5 filming plan, Y1V10 karaoke room]
```

```
new:
occurrences: ["Y1V03: mud rubbed into the hair of Horikita, who is unwell", "Y1V04.5: secretly filming girls while they change, after calling it a crime", "Y1V10: agrees in the karaoke room to have a classmate expelled"]
```

### Fix 2

Ike contradicts a boast and he laughs it off before the class (COTE:Y1V10:spine12:para0042 to COTE:Y1V10:spine12:para0045).

```
old:
excludes: [admission, laughing at himself, silence]
    counterconditions: [a private talk with someone who has already seen him fail]
```

```
new:
excludes: [a serious admission]
    counterconditions: [a private talk with someone who has already seen him fail, "relief or high spirits with nothing at stake: he laughs the boast off (COTE:Y1V10:spine12:para0042-0045)"]
```

### Fix 3

Continuation of Fix 2: the counter-scene belongs in the evidence, and the present test has already been met by it.

```
old:
counterevidence: ["COTE:Y1V04.5:spine26:para0225-0230"]
    disconfirmed_by: he cheerfully admits a boast in front of Ike
```

```
new:
counterevidence: ["COTE:Y1V04.5:spine26:para0225-0230", "COTE:Y1V10:spine12:para0042-0045"]
    disconfirmed_by: he seriously takes back a boast in front of Ike while it still matters to him
```

### Fix 4

Same scene: the constraint says that he always holds to a boast before the group.

```
old:
unlikely: admitting a boast before the group, basis: REPEATED_CHOICE_AGAINST, scope: first year,
```

```
new:
unlikely: seriously admitting a boast before the group, basis: REPEATED_CHOICE_AGAINST, scope: "first year; once, in high spirits, he laughs one off when Ike contradicts him (COTE:Y1V10:spine12:para0042-0045)",
```

### Fix 5

He learns that the promised address was a lie, chokes Ayanokōji and rages at him, and is then steered again (COTE:Y1V04:spine21:para0044 to COTE:Y1V04:spine21:para0085). By autumn he and Ike no longer invite him (COTE:Y1V06:spine11:para0047).

```
old:
trust: easy and unexamined, leverage_and_dependence: used by him twice without grasping it,
```

```
new:
trust: "easy at first; anger when he learns that the promised address was a lie, soon talked round (COTE:Y1V04:spine21:para0044-0085); cooler from autumn (COTE:Y1V06:spine11:para0047)", leverage_and_dependence: "steered by him repeatedly; grasps the broken promise but not the purpose",
```

### Fix 6

Hirata says outright that Yamauchi came to him and asked for votes against Ayanokōji (COTE:Y1V10:spine16:para0701).

```
old:
recovery: "none; he seeks out Hirata, by inference", singular: true, evidence: ["COTE:Y1V10:spine16:para0249-0534",
```

```
new:
recovery: "none; he goes to Hirata and asks him to vote against Ayanokōji, as Hirata reports", singular: true, evidence: ["COTE:Y1V10:spine16:para0249-0534", "COTE:Y1V10:spine16:para0701",
```

### Fix 7

Shinohara is attacked because a rumour has exposed her and because he wants revenge for her manner (COTE:Y1V09:spine16:para0357 to COTE:Y1V09:spine16:para0377). "Jeering" does not say what he does.

```
old:
trigger: a girl appears low in standing or easy to approach
    appraisal: available, or fair game
    competing_priorities: [desire, showing off to boys, her comfort]
    winning_priority: desire or the audience
    response_family: [crude remarks to boys, staring, staged gallantry, jeering when she is already exposed]
```

```
new:
trigger: "a girl appears low in standing or easy to approach, or a rumour has just exposed one he resents"
    appraisal: available, or fair game
    competing_priorities: [desire, showing off to boys, getting even, her comfort]
    winning_priority: desire, the audience or revenge
    response_family: [crude remarks to boys, staring, staged gallantry, "public sexual humiliation: asks Shinohara before the class whether she sold herself, demands proof, and goes on after Ike tries to stop him (COTE:Y1V09:spine16:para0357-0377)"]
```
