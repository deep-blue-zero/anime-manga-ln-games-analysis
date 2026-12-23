---
title: "Rule audit: ISHIGAMI_KYO"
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

# Rule audit: ISHIGAMI_KYO

Verdict: ACCEPT_WITH_FIXES

The model keeps his purpose open, as the text does, and names its informants. The faults are grades set too high on two scenes, two limits the text contradicts, and silence about third persons harmed by his method. `s` = spine, `p` = para.

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| M01 | PASS | V00 s56 p73-102, p141-152 | His own words, enacted once in childhood; evidence_through V00 already says so. |
| M02 | PASS | Y2V07 s18 p287-289; Y2V08 s16 p470 | Self-report twice. |
| M03 | PASS | Y2V08 s16 p470-477 | Self-report; concerns removing Kiyotaka only. No order is shown, as stated. |
| M04 | PASS | Y3V04 s15 p126-132 | File on Nanase's telephone, read by Amasawa; attribution correct. |
| M05 | PASS_WITH_BOUND | Y2V06 s17 p268-270; Y2V07 s18 p261-265 | Self-report. Scope: harm to first-years in general; the remedy he chose was the expulsion of another first-year. |
| M06 | PASS_WITH_BOUND | Y3V05 s17 p53-65; s16 p765-912 | He does answer the suspicion: he grants interest and argues that isolation was not needed for it (p62). Fixes 1 and 2. |
| R01 | PASS_WITH_BOUND | V00 s56 p101-102; Y3V05 s14 p58-79, p82-88 | One reported and one shown occasion: too little for DEMONSTRATED. In Y3V05 he had drawn Hōsen there himself (p45), so patience there is also tactics. Fix 3. |
| R02 | PASS_WITH_BOUND | V00 s56 p110-140, p154; Y3V05 s14 p37-115 | Two good occurrences. `No possible witness` as a limit is not supported: in Y3V05 none is in sight (p43, p93) and he does the same. Fix 4. |
| R03 | PASS_WITH_BOUND | Y2V04.5 s16 p439-483; Y3V05 s16 p768-912; Y3V02 s19 p127-134 | Only the Hiyori scene fits the whole trigger; Horikita stopped him, not he her. He presses her twice (p464, p468), against the exclusion. The design in the library is Amasawa's reading. Fixes 5 and 6. |
| R04 | PASS_WITH_BOUND | Y2V07 s18 p230-285; Y3V05 s17 p65-114, p280-289 | Core is right. By Kiyotaka's reading the Y2V07 plan worked through threats and a lie told to Satō by Tsubaki, which the exclusions and wording hide. Fix 7. |
| R05 | PASS | Y2V06 s17 p256-272; Y2V08 s16 p459-479; Y3V05 s14 p91-100; Y3V05 s17 p60-84 | Four occasions, four listeners. |
| R06 | PASS | Y2V09 s13 p399-418 | Single scene, graded so. |
| V01 | PASS | Y2V04.5 s16 p444-483; Y3V02 s19 p134-221; Y3V05 s16 p793-908 | Correct. |
| V02 | PASS | Y2V07 s18 p261-289; Y2V08 s16 p459-479; Y3V05 s14 p15-119 | Correct. |
| V03 | PASS | V00 s56 p73-191 | Correct; one scene. |

## Uncited sample

- **Y2V02 spine14 para0405-0415 (council room, told by Yagami).** Ishigami is one of six first-years told of the reward for expelling Ayanokōji. He never acts on it. M02 and M03 lead right, but the model does not say that he knew. Fix 9.
- **Y2V08 spine16 para0427 (Sakayanagi on his class).** He avoided her and let Takahashi deal with the other year. Led right by R04, R06 and the state S-Y2.
- **Y2V11 spine13 para0075-0076 (exchange camp).** He is on the list of absentees; illness is only Ayanokōji's guess. The model is silent, rightly.
- **Y2V12.5 spine18 para0014 (before the parents' meeting).** Ayanokōji expects an approach because Atsuomi is coming, and none is made. Led right by M03 and D02.
- **Y3V01 spine20 para0312 (Nanase's call).** She supposes curiosity together with a role like hers. Consistent with M04 and with the limitation in S-Y3V04; it is the earliest statement of the watcher's role.
- **Y3V05 spine15 para0512-0525 (Ayanokōji in isolation).** He thinks that his absence may be bait for someone outside. Led right by R04.

## Boundary question

Four states are given. The probe is set at Y2V08, before he works in public.

## FIX LIST

### Fix 1

He neither ignores nor leaves open the suspicion: he argues against it (COTE:Y3V05:spine17:para0062). The entry also cites one passage twice.

```
old:
    motive: Interest in Hiyori, admitted because Kiyotaka put her above victory; that he wanted to find out what kind of person she is comes from his own statement of Nanase's suspicion, which he neither confirms nor denies

```

```
new:
    motive: Interest in Hiyori, admitted because Kiyotaka put her above victory; he puts into words Nanase's suspicion that he isolated Kiyotaka to study her, and answers that isolation was not needed for that

```

### Fix 2

Same item, evidence list: the argument is at COTE:Y3V05:spine17:para0062.

```
old:
      - "COTE:Y3V05:spine17:para0060 to COTE:Y3V05:spine17:para0062"
      - COTE:Y3V05:spine17:para0060

```

```
new:
      - "COTE:Y3V05:spine17:para0060 to COTE:Y3V05:spine17:para0062"

```

### Fix 3

One reported and one shown occasion do not make DEMONSTRATED; in the second he had arranged the meeting (COTE:V00:spine56:para0101; COTE:Y3V05:spine14:para0045).

```
old:
    mode: ORDINARY_DOMINANT
    support_class: DEMONSTRATED

```

```
new:
    mode: ORDINARY_DOMINANT
    support_class: STRONG_GENERALIZATION

```

### Fix 4

No witness or camera is in sight in Y3V05 and he behaves in the same way (COTE:Y3V05:spine14:para0043; COTE:Y3V05:spine14:para0093).

```
old:
      - No possible witness

```

```
new:
      - 'Certainty that nothing is recorded: untested; in Y3V05 no witness or camera is in sight and he leaves open whether one exists'

```

### Fix 5

He presses Horikita after her answer (COTE:Y2V04.5:spine16:para0464 to COTE:Y2V04.5:spine16:para0468) and again in Y3V02 (COTE:Y3V02:spine19:para0181).

```
old:
      - flattery
      - repeated pressing
      - announcing the purpose

```

```
new:
      - flattery
      - pressing before the other has relaxed
      - announcing the purpose

```

### Fix 6

Only the library scene shows the full pattern; in Y2V04.5 Horikita stopped him (COTE:Y2V04.5:spine16:para0439).

```
old:
    mode: MIXED
    support_class: STRONG_GENERALIZATION

```

```
new:
    mode: MIXED
    support_class: BOUNDED_EXTRAPOLATION

```

### Fix 7

The harm to third persons is missing. Ayanokōji tells Tsubaki that Satō was threatened step by step and told falsely that Yagami had ordered it; she does not deny it, and he concludes that the man behind her drew up the plan (COTE:Y2V07:spine18:para0238 to COTE:Y2V07:spine18:para0256). Nanase is led into a breach that nearly has her expelled (COTE:Y3V05:spine17:para0284 to COTE:Y3V05:spine17:para0289).

```
old:
      - shows a true fact at the right moment
    excludes:
      - issuing an order
      - asserting the feared thing as fact

```

```
new:
      - shows a true fact at the right moment
      - 'accepts harm to those used: Satō is threatened and lied to by Tsubaki in a plan that Kiyotaka ascribes to him (COTE:Y2V07:spine18:para0238 to COTE:Y2V07:spine18:para0256), Nanase is brought close to expulsion'
    excludes:
      - ordering the target to act
      - asserting the feared thing as fact in his own words

```

### Fix 8

That he meant to bring Nanase there is her conclusion, not shown from his side (COTE:Y3V05:spine17:para0280 to COTE:Y3V05:spine17:para0286).

```
old:
    event: Has Kiyotaka isolated for two days, talks with Hiyori, brings Nanase to break the isolation

```

```
new:
    event: Has Kiyotaka isolated for two days, talks with Hiyori, and says things to Nanase after which she breaks the isolation; that he intended this is her conclusion

```

### Fix 9

He was told of the reward for expelling Ayanokōji, which bears on every Year 2 scene between them (COTE:Y2V02:spine14:para0405 to COTE:Y2V02:spine14:para0415).

```
old:
      - COTE:Y3V05:spine17:para0231 to COTE:Y3V05:spine17:para0236
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05

```

```
new:
      - COTE:Y3V05:spine17:para0231 to COTE:Y3V05:spine17:para0236
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: K06
    proposition: Six first-years were offered twenty million points for the expulsion of Kiyotaka
    state: knows
    route: Present at the meeting in the council room, according to Yagami
    from: Nagumo Miyabi
    false_belief: false
    evidence:
      - COTE:Y2V02:spine14:para0405 to COTE:Y2V02:spine14:para0415
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y2V02

```
