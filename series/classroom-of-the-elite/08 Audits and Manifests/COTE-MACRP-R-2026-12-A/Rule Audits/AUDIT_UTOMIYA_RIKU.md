---
title: "Rule audit: UTOMIYA_RIKU"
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

# Rule audit: UTOMIYA_RIKU

Verdict: `ACCEPT_WITH_FIXES`

Every passage cited by M01-M04, R01-R05 and V01-V02 was opened with context. The central conflict of the model holds. What is softened or missing is his own use of force: he puts an arm round Yagami's neck until he talks, and he strikes first at Kitō. The exclusion of a fluent cover story is contradicted by his first scene.

Counts: PASS 2, PASS_WITH_BOUND 9; 8 fixes.

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| M01 | PASS | Y2V02:14:583; Y2V04:17:1104-1116; Y2V07:18:298; Y3V05:14:299-304 | Enacted three times. Yagami and Amasawa supply the wording (Y2V04.5:16:708-709), and the model says so. |
| M02 | PASS_WITH_BOUND | Y2V04:17:80-109; Y2V02:14:93-95; Y2V11:16:319 | Bound: what he says of himself. Hōsen senses that the line about 筋 is not his real mind (17:82), and on the island he objects to a plan of violence only as badly founded (17:219). |
| M03 | PASS_WITH_BOUND | Y3V05:14:271-277 | Said once, in Y3V05, for the representatives as a group. For Year 2 it is a back-projection; there he quarrels with Hōsen in open corridors. |
| M04 | PASS_WITH_BOUND | Y2V02:14:98-102, 580-583; Y2V07:18:295-298 | He admits the grudge and ranks it below preventing more losses. "Friend" goes beyond the text, which has classmate and 仲間. In Y2V07 it is Tsubaki whose revenge is spoken of. |
| R01 | PASS_WITH_BOUND | Y2V02:14:76-112; Y2V11:16:303-349; uncited Y2V04:17:127, Y3V02:14:183-184 | Two separate enacted occasions. Bound: people of his class or group, or present at his meeting. In the reported quarrel of Year 2 he holds back until a classmate is badly hurt. Fix 4. |
| R02 | PASS_WITH_BOUND | Y2V04:17:388-391; Y3V05:14:223-277 | Two occasions, one only reported and reversed by persuasion; there the ground is distaste, not quiet. The counterevidence is recorded. Use for refusals of strangers, not for class or year business, where he takes part. |
| R03 | PASS_WITH_BOUND | Y2V04:17:211-221, 384-411, 1099-1118; Y2V04.5:16:708-709; Y3V05:14:289-310 | Bound: Tsubaki and Kuze. Working around the plan is shown only with Tsubaki, and that it was for her sake is told by others. |
| R04 | PASS_WITH_BOUND | Y2V04:17:407-411, 1103-1108; Y3V05:14:242-260; Y2V01:15:787-861; Y2V02:14:607-625 | Holds for the unprepared question. The exclusion of an invented story is wrong. Fix 3. |
| R05 | PASS_WITH_BOUND | Y2V03:19:143-163; uncited Y2V04:17:1050-1081 | The rule is right in kind but the single scene is told too mildly, one exclusion is contradicted by it, and a second scene was missed. Fix 1. |
| V01 | PASS_WITH_BOUND | Y2V01:15:787-861; Y2V02:14:554-625; Y2V07:18:259, 302; Y2V11:16:303-348; Y3V02:18:92-101 | Slang is ruled out, yet he throws a crude word back at Ryūen in a cited passage. Fix 6. |
| V02 | PASS | Y2V02:14:14-190; Y2V04:17:258-410; Y3V05:14:137-310 |  |

## Uncited sample

- **Y2V04 spine17:1050-1081** (Kitō in the wood). Takes the shoulder of a senior who only wants to pass, says he will not let him through, and throws the first punch. The model leads wrong: A01 calls this blocking, and no rule or locator shows him striking first.
- **Y2V04 spine17:0127-0129, 0166** (radio talk with Hōsen). Threatens to judge Hōsen if he touches the messenger Katagiri; it is also told that his side has given food to first-year groups in need. R01 leads right on the first; nothing in the model leads to the second.
- **Y2V04.5 spine15:0497-0550** (Kurachi questioned). A classmate says that Utomiya offered him money before the island to pretend to attack Kiyotaka. Yagami later says that he himself sent Kurachi (spine16:0679). The model is silent; whether Utomiya was go-between or only named is open. Fix 5.
- **Y2V02 spine14:0053-0061** (corridor, before Hōsen comes). Wants to form the group of three classes at once and crush Class D early. D03 and A02 lead right.
- **Y2V12 spine13:0053** (Kiyotaka on the first-years). Sees no sign that Utomiya or Tsubaki leads the class. P01 leads right.
- **Y3V01 spine20:0010-0019** (meeting on the path). Plainly bored greeting, one blunt remark on the change of class. V01 and D05 lead right.
- **Y3V05 spine15:0285-0286** (Kuze and Kōenji). She thinks of Utomiya's as a body made for fighting alone. A01 leads right.
- He is not named in Y2V05, Y2V06, Y2V08 to Y2V10, Y3V03 or Y3V04.

## FIX LIST

### Fix 1

**R05: choking worded as measured force, and a second scene missed.** Y2V03:19:149-157: he himself says "talk or retire here", tightens the hold when Yagami will not answer, then puts an arm round his neck until he cries out. Y2V04:17:1060-1077: he strikes first at Kitō, who only wants to pass. In Y2V04:17:398-400 he offers to beat Kiyotaka himself.

```
old:
    response_family:
      - apologizes and does it
      - stops when the aim is reached
    excludes:
      - enjoyment
      - more force than needed
    counterconditions:
      - He is asked to harm a friend
    alternatives:
      - Hidden distrust of the target
    characteristic_error: Treats regret as sufficient excuse
    relationship_scope: general
    mode: STRATEGIC_DOMINANT
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V03 Yagami
    evidence:
      - COTE:Y2V03:spine19:para0143 to COTE:Y2V03:spine19:para0163
    counterevidence:
      - COTE:Y2V02:spine14:para0093 to COTE:Y2V02:spine14:para0095
    disconfirmed_by: He refuses Tsubaki such a service
    span:
      valid_from: Y2V03
      valid_until: null
      closed_by: null
      evidence_through: Y2V03
```

```
new:
    response_family:
      - says he is sorry and does it (Yagami)
      - threatens, then tightens the hold until the other gives in (Yagami)
      - bars the way and strikes first (Kitō)
      - stops when the aim is reached
    excludes:
      - enjoyment
    counterconditions:
      - He is asked to harm a friend
    alternatives:
      - Hidden distrust of the target
      - Against Kitō, protection of Tsubaki or of his secret understanding with Yagami
    characteristic_error: Treats regret as sufficient excuse for coercion
    relationship_scope: general
    mode: STRATEGIC_DOMINANT
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V03 Yagami
      - Y2V04 Kitō
    evidence:
      - COTE:Y2V03:spine19:para0143 to COTE:Y2V03:spine19:para0163
      - COTE:Y2V04:spine17:para1060 to COTE:Y2V04:spine17:para1081
      - COTE:Y2V04:spine17:para0398 to COTE:Y2V04:spine17:para0400
    counterevidence:
      - COTE:Y2V02:spine14:para0093 to COTE:Y2V02:spine14:para0095
    disconfirmed_by: He refuses Tsubaki such a service
    span:
      valid_from: Y2V03
      valid_until: null
      closed_by: null
      evidence_through: Y2V04
```

### Fix 2

**H04 names the seizure but not the coercion.** Y2V03:19:149-163: held, choked and threatened with elimination, Yagami tells what he knows of Kushida. (That Yagami may have wanted to be forced does not change what Utomiya did.)

```
old:
    event: Seizes Yagami for Tsubaki

```

```
new:
    event: For Tsubaki, seizes Yagami from behind, chokes him and threatens him with retirement until he tells Kushida's past

```

### Fix 3

**R04 excludes what he does in his first scene.** Y2V01:15:787-835: he carries a prepared story about finding Tsubaki a partner; its real aim was the bounty (Y2V02:14:607-618; Y2V04:17:391). Y2V04:17:1104 gives Tsubaki a full, plausible reason, and only the next question trips him.

```
old:
      - asks where it was heard
    excludes:
      - a fluent invented story
      - anger at the question

```

```
new:
      - asks where it was heard
      - a prepared cover story with practical reasons (COTE:Y2V01:spine15:para0787 to COTE:Y2V01:spine15:para0835, COTE:Y2V04:spine17:para1104)
    excludes:
      - a fluent answer to a question he has not prepared for
      - anger at the question

```

### Fix 4

**R01 lacks a scene that limits it.** Y3V02:14:183-184, told by Nanase: in a face-off between him and Hōsen a classmate loses patience first and is hurt for three weeks; Utomiya had been holding back and only then moves to strike.

```
old:
      - COTE:Y2V11:spine16:para0311 to COTE:Y2V11:spine16:para0331
    counterevidence: []

```

```
new:
      - COTE:Y2V11:spine16:para0311 to COTE:Y2V11:spine16:para0331
    counterevidence:
      - COTE:Y3V02:spine14:para0183 to COTE:Y3V02:spine14:para0184

```

### Fix 5

**An accusation against him is not mentioned.** Y2V04.5:15:503-531: Kurachi names him as the one who offered money for a feigned attack on Kiyotaka. 16:679: Yagami says he sent Kurachi. Without an entry a user would either miss it or state it as fact.

```
old:
  - id: B04
    question: Which of Tsubaki and Kuze would he put first?

```

```
new:
  - id: B05
    question: Did he offer Kurachi money to feign an attack on Kiyotaka before the island exam?
    missing_evidence: Kurachi says so under pressure and Nanase believes him (COTE:Y2V04.5:spine15:para0503 to COTE:Y2V04.5:spine15:para0532); Yagami says that he himself sent Kurachi (COTE:Y2V04.5:spine16:para0679). Whether Utomiya was go-between or was only named is not said
    gate: null
    would_resolve: An account by Utomiya or Yagami of who approached Kurachi
    span:
      valid_from: Y2V04.5
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: B04
    question: Which of Tsubaki and Kuze would he put first?

```

### Fix 6

**V01 rules out slang that a cited passage contains.** Y2V11:16:319: "糞みたいな交流会", thrown back at Ryūen.

```
old:
      - smooth, elegant courtesy
      - slang

```

```
new:
      - smooth, elegant courtesy
      - slang, except a crude word thrown back in anger (COTE:Y2V11:spine16:para0319)

```

### Fix 7

**A01 claims Kitō without a locator and calls a first blow a block.** Y2V04:17:1060-1081.

```
old:
    shown_in: Stops Hōsen's arm, holds Yagami, blocks Kitō; remembered by Hōsen
    limits: Claim that he could beat Kiyotaka is untested
    willingness: For others or on condition
    evidence:

```

```
new:
    shown_in: Stops Hōsen's arm, holds Yagami, strikes at Kitō and evades his grip; remembered by Hōsen
    limits: Claim that he could beat Kiyotaka is untested; the clash with Kitō is not fought out
    willingness: For others, on condition, or first when someone must be kept away
    evidence:
      - COTE:Y2V04:spine17:para1060 to COTE:Y2V04:spine17:para1081

```

### Fix 8

**State S-Y3V04 closes before it ends.** It runs to Y3V05 but is closed by Y3V02, and S-Y3V05 opens at Y3V05.

```
old:
      valid_from: Y3V01
      valid_until: Y3V05
      closed_by: Y3V02

```

```
new:
      valid_from: Y3V01
      valid_until: Y3V04
      closed_by: Y3V05

```
