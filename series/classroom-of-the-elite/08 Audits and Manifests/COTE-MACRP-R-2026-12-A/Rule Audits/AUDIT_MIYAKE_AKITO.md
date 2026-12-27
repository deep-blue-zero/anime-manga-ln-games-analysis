---
title: "Rule audit: MIYAKE_AKITO"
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

# Rule audit: MIYAKE_AKITO

Verdict: ACCEPT_WITH_FIXES

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| M01 | PASS | Y1V06:15:0081-0092; Y1V09:12:0280-0291; Y1V09:16:0612-0629; Y2V04.5:14:0406-0425 | Four scenes. The basis is rightly given as enacted. |
| M02 | PASS | Y2V06:11:0020-0045; Y2V07:16:0132-0134 | His own monologue, then his act. |
| M03 | PASS | Y1V06:15:0396-0399; Y2V04.5:14:0066; Y2V06:11:0014-0017; Y3V01:14:0609 | Holds. The parting line in Y3V01 is his own. |
| M04 | PASS | Y2V01:13:0541-0548; Y2V06:11:0010-0012 | Holds. |
| R01 | PASS | Y1V06:15:0081-0092; Y1V09:12:0280-0345; Y1V09:16:0570-0574, 0612-0629, 0702-0713; Y2V07:16:0168-0173; counter Y2V01:13:0551, Y2V04.5:14:0411-0421 | Separate scenes. In the third one he did not find the quarrel himself: Ayanokoji had alerted him (0573-0574). In Y2V07 no blow threatened; he steps between Haruka and a friend who had only spoken. |
| R02 | PASS_WITH_BOUND | Y1V08:11:0586-0594; Y1V08:15:0204-0211; counter Y1V05:42:0038-0040, Y1V08:11:0514 | One scene, graded so. That the reward was a cover is a guess of Ayanokoji (0591); the rule states it as fact. See Fix 4. |
| R03 | PASS | Y1V06:15:0357-0361; Y1V10:16:0651-0660; Y1V11:16:0181-0186; Y2V06:14:0950-0961, 1145; counter Y2V04.5:14:0054 | Four scenes. In Y1V10 part of the reason is the vote next day: Hirata must not be stirred up (0659). |
| R04 | PASS_WITH_BOUND | Y2V06:11:0031-0045; Y2V06:14:1080-1084, 1302; Y2V06:18:0004-0029; Y2V07:16:0100-0134; Y2V07:18:0025-0031 | One sequence, graded so. But he does more than keep her company: he carries his own withdrawal form as part of a revenge that would have cost the class its place, and tells nobody. See Fixes 1 and 2. |
| R05 | PASS | Y2V07:16:0229-0241, 0356-0358 | One scene, graded so, with the right counterconditions. |
| R06 | PASS_WITH_BOUND | Y2V05:13:0698-0717; counter Y2V05:17:1020 | One scene, graded so. The rule excludes demanding a scapegoat; in the small group he had agreed to Koenji as the name to write down (Y1V10:13:0453-0463). It holds for the assembled class only. See Fix 5. |
| R07 | PASS_WITH_BOUND | Y2V06:14:0950-0961, 1080-1084; Y3V01:12:0195-0197; Y3V01:14:0537-0545, 0595-0610; counter Y3V04:16:0162-0167 | The trigger and the "stated hurt" fit Y3V01 only. In Y2V06 the break is explained, he states no hurt of his own, and what he sends is a request and encouragement. One scene cannot carry STRONG_GENERALIZATION. See Fix 3. The counterevidence is a guess of Ayanokoji to Haruka, with Miyake absent. |
| V01 | PASS | Y2V01:12:0015-0021; Y2V01:13:0528-0551; Y2V04.5:14:0054-0066; Y2V07:16:0229-0241 | Matches, the single 綾小路 included (Y2V04.5:14:0054). |
| V02 | PASS | Y1V06:14:0166-0179, 0204-0207 | Matches. |
| V03 | PASS | Y1V06:15:0082-0085; Y1V09:16:0618, 0682, 0706 | Matches. |
| V04 | PASS | Y2V06:14:0950-0961 | Matches; one exchange. |
| V05 | PASS | Y2V06:11:0002-0045 | Matches; one passage. |


## Uncited sample

| Scene | What happens | Would the model have led you right? |
|---|---|---|
| Y1V07:16:0179-0234 | Talk about being followed: he is angry on the others' behalf, asks Yukimura whether he is all right, works out that Komiya keeps turning up, stops Haruka from staring back, and dismisses the idea of a hidden strategist | Yes for the first four (M01, A03, R01). The dismissal is wrong in fact; the model says that he misses watchers but not that he waves a true rumour away. No fix needed. |
| Y1V10:13:0440-0464 | Class vote: raises Koenji's remark with Yukimura; the group settles on Koenji for its critical votes, and he goes along though he does not dislike him | No. R06 excludes demanding a scapegoat and gives no hint of this. See Fix 5. |
| Y1V11:15:0072-0084 | Proposes games of chance as a way to beat Class A; Yukimura works out that it fails | Yes. The permission table says that he proposes a plan once. |
| Y2V04.5:11:0076-0117 | Rests in the cabin, calls the island trio hard work, then offers Ayanokoji help against Ishizaki and warns that Ryuen may be behind him | Yes. P04 (cites 0078-0084), D05 and M01. |
| Y2V04.5:14:0245-0284 | Beats Haruka at pool volleyball, tells her that her remark about Airi was unkind, and joins Airi's side for the rematch | Yes. V01, D01 (candid in banter), D03. |

## Boundary question

Four states. The probe is AS_OF Y2V04.5, before the unanimous vote (see the jsonl file).

## FIX LIST

### Fix 1
R04: the error is worded too softly. He had his own withdrawal form with him, told the class later that he had meant to go with her, knew that the revenge would hurt friends and classmates, and warned nobody. Y2V06:11:0036-0045; Y2V07:16:0133-0134; Y2V07:18:0028-0031.

```
old:
  characteristic_error: Company can look like consent.
```

```
new:
  characteristic_error: His company becomes participation. He prepares his own withdrawal as part of a revenge that would have cost the class its hope of Class A, and warns nobody.
```

### Fix 2
R04: evidence for Fix 1. Y2V07:18:0028-0031.

```
old:
'COTE:Y2V06:spine18:para0013-0029', 'COTE:Y2V07:spine16:para0109-0134']
```

```
new:
'COTE:Y2V06:spine18:para0013-0029', 'COTE:Y2V07:spine16:para0109-0134', 'COTE:Y2V07:spine18:para0028-0031']
```

### Fix 3
R07: only Y3V01 shows an unexplained break and a stated hurt. The Y2V06 messages follow an expulsion whose reasons were known; there he asks for quiet, encourages, and says that he cannot take his side. One full occurrence allows at most BOUNDED_EXTRAPOLATION. Y2V06:14:0954-0960, 1082; Y3V01:14:0537-0544, 0609.

```
old:
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  occurrences: ['Messages after the vote, Y2V06', 'Transfer talk, Y3V01']
```

```
new:
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: ['Transfer talk, Y3V01', 'Messages after the vote, Y2V06: partial support only (the break was explained, and he states no hurt of his own)']
```

### Fix 4
R02: that the reward is a cover is a guess of Ayanokoji, not a fact. Y1V08:11:0591.

```
old:
  characteristic_error: His cover reason invites suspicion.
```

```
new:
  characteristic_error: His stated reason, a larger share of the reward, invites suspicion; that it is only a cover is Kiyotaka's guess (COTE:Y1V08:spine11:para0591).
```

### Fix 5
R06: in the small group he had accepted a named target for the critical votes. Y1V10:13:0453-0463.

```
old:
  counterevidence: ['COTE:Y2V05:spine17:para1020']
```

```
new:
  counterevidence: ['COTE:Y2V05:spine17:para1020', 'COTE:Y1V10:spine13:para0453-0463 (among his friends he accepts Koenji as the name for the critical votes, though he does not dislike him)']
```
