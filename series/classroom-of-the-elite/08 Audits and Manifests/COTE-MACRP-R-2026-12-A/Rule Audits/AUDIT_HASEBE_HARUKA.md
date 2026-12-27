---
title: "Rule audit: HASEBE_HARUKA"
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

# Rule audit: HASEBE_HARUKA

**ACCEPT_WITH_FIXES**

The tie-based reading holds. R04 is worded too gently: her own monologue calls the plan revenge, she presses Kiyotaka to quit with her, and one `excludes` item is contradicted by the plan itself. Her naming of Ike as a substitute victim is missing.

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS | Y1V06:15:0287-0303, 0405-0467; Y1V07.5:12:0946-0950; Y3V04:16:0158-0168; Y2V05:17:0721-0725 | Admission has one demand, the naming rule (15:0412), kept in H03. The counterevidence at 15:0455 is a fair tension with "anyone may refuse". |
| R02 | PASS | Y1V06:14:0267-0271; Y1V07:34:0094-0098; Y2V04.5:14:0143-0159; Y2V07:16:0303-0309; Y1V06:15:0248-0252 | The first passage is only "I have my reasons", weak alone. |
| R03 | PASS | Y1V07.5:12:0921-0950; Y2V02:11:0332-0389, 0395-0405; Y2V04.5:14:0288-0317; Y2V05:12:0271-0275, 0325-0346 | In Y2V02 it is Airi who proposes the handshake; Haruka enforces it. |
| R04 | PASS_WITH_BOUND | Y1V10:16:0585-0597; Y2V05:17:0868-0923, 0952-1020; Y2V06:14:1190-1279; Y2V06:18:0012-0027; Y2V07:10:0019-0029; Y2V07:16:0128-0216 | Three of the four occurrences are stages of one loss, Airi's. Scope: Airi, with one earlier vow for the group. The coercive and vengeful part is under-worded: Fixes 1 and 2. |
| R05 | PASS | Y1V06:15:0347-0358; Y2V07:16:0217-0242, 0325-0332, 0358-0380; Y2V07:18:0015-0045; Y3V02:16:0298-0309 | Y3V02 is a question whether she was at fault, not a recognised fault; the other two carry the rule. |
| R06 | PASS | Y2V12:13:0282-0303; Y3V02:16:0298-0343; Y3V04:16:0138-0169 | His motive for listening (Y3V02:16:0326-0329) is rightly kept from her in K05. |
| M01 | PASS | Y1V06:15:0230-0234, 0289-0301; Y1V07.5:12:0948; Y1V08:15:0211-0215; Y2V07:10:0011-0021 | |
| M02 | PASS | Y1V06:14:0499-0503; Y1V10:16:0587; Y2V05:17:0910-0921; Y3V04:16:0156 | |
| M03 | PASS | Y2V04.5:14:0195; Y2V07:16:0179-0183, 0301-0318 | Correctly attributed to Kiyotaka and Kushida; she half concedes at 16:0310. |
| M04 | PASS | Y2V04.5:14:0116-0130, 0143-0157; Y2V05:12:0327 | |
| M05 | PASS | Y2V07:18:0040; Y3V02:16:0313 | Kiyotaka supplies the thought first (Y2V07:16:0372); she then makes it her own. |
| V01 | PASS | Y2V07:10:0002-0029 | |
| V02 | PASS | Y1V06:15:0232, 0289; Y2V04.5:14:0118-0126, 0300; Y2V05:12:0273, 0327 | |
| V03 | PASS | Y2V06:14:1191-1253; Y2V07:16:0142-0171 | |
| V04 | PASS | Y2V07:16:0452-0476; Y2V07:18:0017-0052 | |
| V05 | PASS | Y2V12:13:0288; Y3V02:16:0300-0342; Y3V04:16:0160-0166 | |

## Uncited sample

| Scene | Would the model have led right? |
|---|---|
| Y1V01:18:0103-0120, sits out the first swimming class and mutters disgust at the staring boys | Yes, M04 and N02. |
| Y1V07:16:0166-0174, teases Keisei with worldly talk of early romance | Mostly. The tone is R01; that she talks freely about her primary-school classmates while hiding her own past fits R02, but nothing in the model predicts the topic. |
| Y1V09:12:0290-0333, says a quarrel in other classes is none of their business, then goes to look for Akito and jokes that Kiyotaka will protect Airi | Yes, M02 and R01. |
| Y1V11:15:0028-0060, proposes spying on class A in return; backs off in a fluster when Kiyotaka takes a remark as blame | Yes for the retreat (R05, light form). The tit-for-tat idea is a small early trace of the retaliation the model places only after Y2V05. |
| Y2V07:11:0130-0161, attends festival planning in silence; Matsushita expects revenge | Only with Fix 1. As written, the rule excludes "secret intrigue". |

## Boundary question
More than one state; see `validation/boundary/HASEBE_HARUKA.jsonl`.

## FIX LIST

### Fix 1
She resolves on revenge in her own monologue (Y2V07:10:0029), hides the plan while attending the planning meetings (Y2V07:11:0139-0149), tells Akito of a single act of revenge (Y2V06:18:0014-0025), and it would cost the class about 600 points by Kiyotaka's estimate (Y2V07:16:0062). "Secret intrigue" is therefore not excluded.
```
old:
"withdraw her labour and presence", "plan her own departure as the penalty"]
  excludes: ["accepting compensation in class points", "secret intrigue or blackmail", "a polite show of consent"]
```
```
new:
"withdraw her labour and presence", "resolve on revenge and prepare it quietly: leave after the festival so that the whole class pays in points", "press the one she blames to quit the school with her"]
  excludes: ["accepting compensation in class points", "blackmail or trading in secrets", "a polite show of consent"]
```

### Fix 2
Evidence for the wording added in Fix 1, including the demand that Kiyotaka "die", that is resign, together with her (Y2V07:16:0158-0162).
```
old:
"COTE:Y2V06:spine14:para1212-1253", "COTE:Y2V07:spine16:para0130-0160"]
```
```
new:
"COTE:Y2V06:spine14:para1212-1253", "COTE:Y2V06:spine18:para0014-0025", "COTE:Y2V07:spine10:para0022-0029", "COTE:Y2V07:spine16:para0130-0164", "COTE:Y2V07:spine18:para0023-0025"]
```

### Fix 3
Challenged to say whom she would expel instead, she names Ike (Y2V05:17:0878-0881), and later says there were other incompetents (Y2V06:14:1232). X01 records only Yamauchi, so a reader would think she never offered up an innocent classmate.
```
old:
conduct: "Presses for all the group's votes to go to Yamauchi, and later says he deserved it."
```
```
new:
conduct: "Presses for all the group's votes to go to Yamauchi, and later says he deserved it. Challenged to name someone in Airi's place, blurts out Ike, who had done nothing (COTE:Y2V05:spine17:para0878-0881), and later says there were other incompetents to cut (COTE:Y2V06:spine14:para1232)."
```
