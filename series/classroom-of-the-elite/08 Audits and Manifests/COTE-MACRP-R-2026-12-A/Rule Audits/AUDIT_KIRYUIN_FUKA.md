---
title: "Rule audit: KIRYUIN_FUKA"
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

# Rule audit: KIRYUIN_FUKA

**ACCEPT_WITH_FIXES**

The rules are source-true in direction. Her coercion is worded too softly in three places (a boy thrown and trodden on, a junior blackmailed, a rescue later called in as a debt), and one `excludes` is contradicted by a scene the model cites around but not at.

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS | Y2V02:14:0804-0815, 0917-0926; Y2V04.5:12:0085-0088; Y2V11:13:0525-0538, 0739-0744 | Three separate refusals. The uncited lunch scene (Y2V11:13:0287-0299) is a fourth and shows the cost to juniors. |
| R02 | PASS_WITH_BOUND | Y2V02:14:0821, 0872, 0903-0916; Y2V04:18:1154-1156, 1281-1287; Y2V09.5:13:0255-0264, 0337-0341; Y2V11:13:0528-0545; Y2V09:13:0699-0703 | Scope: Ayanokōji. She says she once approached Nagumo and Horikita Manabu too, which is report only. She does pass on her impression of him to bait Nagumo. Fix 2. |
| R03 | PASS_WITH_BOUND | Y2V04:18:1136-1173, 1242-1247; Y2V11:13:0746-0780, 0980-0992; Y2V04.5:12:0085 | Full only for the beach. In the Inogashira case she does nothing herself and admits that she partly wanted to see him fail. She later claims the beach as a loan. Fix 3. |
| R04 | PASS_WITH_BOUND | Y2V09:12:0394-0475; 13:0655-0705; 16:0385-0396; 17:0125-0166, 0283-0284 | One affair, graded so. Violence hidden behind "Corners whoever is at hand". Fix 1. |
| R05 | PASS | Y2V04:18:1222, 1243-1246; Y2V09:17:0253-0284 | She leaves Kiriyama's punishment to Nagumo at once; no revenge of her own. |
| R06 | PASS | Y2V11:13:0546-0549; 15:0225-0229 | One real case plus a tray; graded so. |
| M01 | PASS | Y2V02:14:0806, 0815; Y2V09.5:13:0379-0401 | |
| M02 | PASS | Y2V02:14:0872; Y2V04:18:1154-1156; Y2V11:13:0743, 0985-0986 | |
| M03 | PASS_WITH_BOUND | Y2V04:18:1151; Y2V09:12:0459; Y2V11:13:0547 | Her own statements. "Loosens over means" stands for force and blackmail; covered by Fixes 1 and 4. |
| V01 | PASS | Y2V02:14:0802-0804, 0853, 0872; Y2V04.5:12:0056, 0118; Y2V09:12:0394-0434; Y2V09.5:13:0213-0217 | |
| V02 | PASS | Y2V04:18:1129-1140 | One scene; register only. |
| V03 | PASS | Y2V02:14:0842-0843 | Abstention is right. |

## Uncited sample
She appears only from Y2V02 to Y2V12, so the sample spreads over that span.

| Scene | Would the model have led right? |
|---|---|
| Y2V03:14:0108-0131, start of the island exam: offers him a hint, offers to walk with him, takes the refusal lightly and goes alone | Yes, R02 and N05. |
| Y2V04:15:0323-0345, tells him what she learned of other groups, says she would use force if attacked, guesses his plan and goes to check | Yes, R02, A02 and R03's manner. |
| Y2V11:13:0240, 0286-0299, looks at the mountains, dismisses her group, declines the shared lunch and leaves the juniors to Hashimoto | Yes, R01 and P05, including the characteristic error. |
| Y2V11:16:0434-0460, evening cards in the girls' room, amused at Nagumo; explains why she left Morishita out | Yes, D02 and A02. It also shows that she did choose the players herself. |
| Y2V02:14:0903-0916, tells Nagumo that Ayanokōji is interesting and suggests that he try him | No. R02 excludes spreading what she has seen. Fix 2. |

## Boundary question
The second state is mere absence, so the question uses a change inside the first; see `validation/boundary/KIRYUIN_FUKA.jsonl`.

## FIX LIST

### Fix 1
She threw a boy down, trod on him and demanded that he talk (Y2V09:16:0390-0393, Asahina as eyewitness); he was still frightened later (16:0475). She threatened Yamanaka with everything short of violence or torture (13:0675). "Corners" hides this.
```
old:
  response_family: [Corners whoever is at hand, Goes to the named principal in person, Demands an answer and offers to end it with an apology, Persists for weeks]
  excludes: [Quiet acceptance, Asking for compensation, Running first to teachers]
  counterconditions: ['Uninvolved newcomers would be frightened: she changes route', 'The real culprit owns up: interest in punishment ends']
  alternatives: [Family pride, Irritation at being interrupted]
  characteristic_error: Trusts the visible lead and her low opinion of quiet people; may be steered
  relationship_scope: general
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: [Y2V09 shoplifting affair]
  evidence: ['COTE:Y2V09:spine12:para0413', 'COTE:Y2V09:spine12:para0416', 'COTE:Y2V09:spine12:para0432', 'COTE:Y2V09:spine12:para0459', 'COTE:Y2V09:spine12:para0467', 'COTE:Y2V09:spine13:para0659',
    'COTE:Y2V09:spine13:para0675', 'COTE:Y2V09:spine13:para0686', 'COTE:Y2V09:spine16:para0390', 'COTE:Y2V09:spine16:para0393', 'COTE:Y2V09:spine17:para0165']
```
```
new:
  response_family: ['Uses force and threats on those at hand: throws a boy down and treads on him to make him talk, by an eyewitness account, and threatens the girl who did it', Goes to the named principal in person, Demands an answer and offers to end it with an apology, Persists for weeks]
  excludes: [Quiet acceptance, Asking for compensation, Running first to teachers]
  counterconditions: ['Uninvolved newcomers would be frightened: she changes route', 'The real culprit owns up: interest in punishment ends']
  alternatives: [Family pride, Irritation at being interrupted]
  characteristic_error: Trusts the visible lead and her low opinion of quiet people; may be steered
  relationship_scope: general
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: [Y2V09 shoplifting affair]
  evidence: ['COTE:Y2V09:spine12:para0413', 'COTE:Y2V09:spine12:para0416', 'COTE:Y2V09:spine12:para0432', 'COTE:Y2V09:spine12:para0459', 'COTE:Y2V09:spine12:para0467', 'COTE:Y2V09:spine13:para0659',
    'COTE:Y2V09:spine13:para0675', 'COTE:Y2V09:spine13:para0686', 'COTE:Y2V09:spine16:para0390', 'COTE:Y2V09:spine16:para0393', 'COTE:Y2V09:spine16:para0475', 'COTE:Y2V09:spine17:para0165']
```

### Fix 2
She calls Ayanokōji interesting to Nagumo to provoke him, and says he should try him (Y2V02:14:0903-0916). The exclusion holds for the beach secret, not for her impressions.
```
old:
  excludes: [Interrogation about private origins, Spreading what she has seen, Claiming the person as hers]
  counterconditions: ['The person proves dull: she loses interest', 'She needs help and has leverage: she may use what she saw']
  alternatives: [Loneliness she does not name, Boredom]
  characteristic_error: Enjoys the spectacle without asking what it costs those in it
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: [Y2V02 bench, Y2V04 following him to the beach, Y2V09.5 winter walk, Y2V11 role in the wager]
  evidence: ['COTE:Y2V02:spine14:para0821', 'COTE:Y2V02:spine14:para0872', 'COTE:Y2V04:spine18:para1154', 'COTE:Y2V04:spine18:para1286', 'COTE:Y2V09.5:spine13:para0255', 'COTE:Y2V09.5:spine13:para0339',
    'COTE:Y2V11:spine13:para0530']
  counterevidence: ['COTE:Y2V09:spine13:para0699']
```
```
new:
  excludes: [Interrogation about private origins, 'Telling the beach secret for amusement (she does pass on her impression of him, to bait Nagumo)', Claiming the person as hers]
  counterconditions: ['The person proves dull: she loses interest', 'She needs help and has leverage: she may use what she saw']
  alternatives: [Loneliness she does not name, Boredom]
  characteristic_error: Enjoys the spectacle without asking what it costs those in it
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: [Y2V02 bench, Y2V04 following him to the beach, Y2V09.5 winter walk, Y2V11 role in the wager]
  evidence: ['COTE:Y2V02:spine14:para0821', 'COTE:Y2V02:spine14:para0872', 'COTE:Y2V04:spine18:para1154', 'COTE:Y2V04:spine18:para1286', 'COTE:Y2V09.5:spine13:para0255', 'COTE:Y2V09.5:spine13:para0339',
    'COTE:Y2V11:spine13:para0530']
  counterevidence: ['COTE:Y2V02:spine14:para0903', 'COTE:Y2V02:spine14:para0914', 'COTE:Y2V09:spine13:para0699']
```

### Fix 3
She later calls the beach rescue a loan to him (Y2V09:13:0699), and admits that she sent him to Kōenji partly to see the result (Y2V11:13:0985-0986). Neither is in the rule, and the first contradicts its picture of an unclaimed rescue.
```
old:
  excludes: [Waiting for a reward, Demanding the full story first, Boasting of the rescue]
  counterconditions: [The harm is social or political and spread over time, She judges that others can handle it]
  alternatives: [Thirst for an unusual experience, Attachment to Ayanokoji alone]
  characteristic_error: Watches first, and may leave it late
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  occurrences: [Y2V04 beach, 'Y2V11 urging help for Inogashira, bullied by her group leader']
  evidence: ['COTE:Y2V04:spine18:para1136', 'COTE:Y2V04:spine18:para1151', 'COTE:Y2V04:spine18:para1159', 'COTE:Y2V04:spine18:para1173', 'COTE:Y2V11:spine13:para0774', 'COTE:Y2V11:spine13:para0777',
    'COTE:Y2V11:spine13:para0988']
  counterevidence: ['COTE:Y2V04.5:spine12:para0085']
```
```
new:
  excludes: ['Bargaining for a reward beforehand (months later she does count the rescue as a debt)', Demanding the full story first, Boasting of the rescue]
  counterconditions: [The harm is social or political and spread over time, She judges that others can handle it]
  alternatives: ['Thirst for an unusual experience, half admitted in the case of Inogashira', Attachment to Ayanokoji alone]
  characteristic_error: Watches first, and may leave it late
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  occurrences: [Y2V04 beach, 'Y2V11 urging help for Inogashira, bullied by her group leader']
  evidence: ['COTE:Y2V04:spine18:para1136', 'COTE:Y2V04:spine18:para1151', 'COTE:Y2V04:spine18:para1159', 'COTE:Y2V04:spine18:para1173', 'COTE:Y2V11:spine13:para0774', 'COTE:Y2V11:spine13:para0777',
    'COTE:Y2V11:spine13:para0988']
  counterevidence: ['COTE:Y2V04.5:spine12:para0085', 'COTE:Y2V09:spine13:para0699', 'COTE:Y2V11:spine13:para0986']
```

### Fix 4
He has refused; she blocks his way out, he calls it a threat, and she shows no embarrassment (Y2V09:13:0698-0704).
```
old:
  conduct: Hints that she might report the beach fight unless he investigates
  resolution: She names it as a method she dislikes; shows that secrecy is not unconditional
  evidence: ['COTE:Y2V09:spine13:para0699', 'COTE:Y2V09:spine13:para0702']
```
```
new:
  conduct: Blackmails him into investigating, after he has declined, by saying she may have to bring the beach fight before the student council
  resolution: She says she would rather not use this means, but uses it without embarrassment and it works; secrecy is not unconditional
  evidence: ['COTE:Y2V09:spine13:para0699', 'COTE:Y2V09:spine13:para0700', 'COTE:Y2V09:spine13:para0702', 'COTE:Y2V09:spine13:para0703']
```
