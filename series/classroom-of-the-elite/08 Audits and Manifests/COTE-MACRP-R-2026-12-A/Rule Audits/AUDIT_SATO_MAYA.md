---
title: "Rule audit: SATO_MAYA"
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

# Rule audit: SATO_MAYA

**ACCEPT_WITH_FIXES**

Grades are modest and mostly honest. Two harms are worded softly: the slap in R01, and her own proposal to bully Horikita in H01. Her visit to Tsubaki's room is missing from R02.

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS_WITH_BOUND | Y1V07.5:14:0817-0841; Y2V01:15:0903-0989; Y2V09.5:15:0703-0749; Y1V07.5:11:0438-0454; Y1V06:16:0228-0230 | One full scene, graded so. "Names one price, takes it" reverses the event: she strikes first, unannounced, and names it as settlement afterwards. Fix 1. |
| R02 | PASS_WITH_BOUND | Y2V06:15:0415-0419, 0544-0582; Y2V07:11:0191-0206; Y2V07:18:0228-0246; Y2V04.5:14:0726-0731 | One connected episode. The middle of it is known only from Ayanokōji's summary to Tsubaki, including that she went to Tsubaki's room. Fix 2. |
| R03 | PASS | Y2V09:18:0068-0099, 0151-0162; Y2V09.5:15:0212-0217; Y2V10:17:0194-0197; Y2V12.5:19:0013-0018; Y3V05:13:0200-0209 | In private she fears Kei could lose to Ichinose (18:0096-0098); listed as counterevidence. |
| R04 | PASS_WITH_BOUND | Y2V05:11:0148-0236; Y2V07:14:0018-0044; Y2V07:15:0067-0073; Y2V07:18:0141-0143; Y2V05:13:0332-0334 | One project, graded so. The written plan and figures are Mei-Yu's (11:0217-0220). |
| R05 | PASS | Y1V07.5:14:0452-0454, 0514-0517; Y3V03:20:0303-0308; Y2V10:17:0194-0197 | Two thin cases, graded so. |
| R06 | PASS | Y2V09.5:15:0262-0287; Y3V01:18:0010-0012; Y3V05:13:0263-0293 | In Y3V01 the cheer makes Kei worse; the characteristic error covers it. |
| M01 | PASS | Y2V01:15:0938-0943, 0964-0969 | One scene; marked ENACTED. |
| M02 | PASS | Y2V09:18:0086-0090; Y2V09.5:15:0741-0744; Y3V05:13:0205-0208 | |
| M03 | PASS | Y1V07.5:11:0386-0388; Y1V11.5:16:0260-0262; Y2V04.5:14:0729-0731; Y2V06:15:0570-0582 | |
| M04 | PASS | Y2V04.5:15:0569-0598; Y2V05:11:0154-0156 | |
| V01 | PASS_WITH_BOUND | Y2V01:15:0904-0976; Y2V04.5:14:0690-0749; Y2V07:11:0442-0446; Y2V09:18:0017-0089 | The November change is in address to Kei's face. Of Kei she already says 恵ちゃん in the summer (Y2V04.5:15:0140). Fix 4. |
| V02 | PASS_WITH_BOUND | Y1V07.5:14:0859-0920 (sampled); Y1V06:14:0650-0688; Y1V06:15:0539-0560 | "Flustered in Year 1" misses her forwardness before others. Fix 5. |
| V03 | PASS | Y3V05:13:0200-0208, 0263-0293 | |

## Uncited sample

| Scene | Would the model have led right? |
|---|---|
| Y1V06:14:0650-0688, seats Ayanokōji beside her, flatters him, answers Ike's teasing without shame | No. The model gives only a flustered Year 1 manner. Fix 5. |
| Y1V06:15:0539-0560, takes his arm outside the cinema and keeps hold when told to stop, a little red | Partly: "presents as experienced" in S-Y1 fits, V02 does not. Fix 5. |
| Y2V04.5:15:0126-0158, asks him to be her partner, raises Kei's feelings herself, insists there is no other meaning | Yes, R02 countercondition and M03. |
| Y2V08:12:0296-0321, jokes that it is like a double date; follows Hirata's worry about befriending rivals | Yes, V02 (easy, joking) and P04. |
| Y2V12:15:0060-0089, asks Yukimura what to do, sits as near Kei as she can | Yes, A03 and R04's countercondition. |

## Boundary question
More than one state; see `validation/boundary/SATO_MAYA.jsonl`.

## FIX LIST

### Fix 1
She slaps Kei without warning, only then says that this makes it even, and apologises for hitting her (Y2V01:15:0965-0974). The model's order makes it sound like an agreed price.
```
old:
  response_family: ["finds a private place", "hedges, then asks the exact question", "admits her own share first", "names one price, takes it, declares the account closed"]
```
```
new:
  response_family: ["finds a private place", "hedges, then asks the exact question", "admits her own share first", "in the one full case slaps the friend without warning, only then calls it even, and apologises for the blow"]
```

### Fix 2
By Ayanokōji's account she was called to Tsubaki's room and threatened there after not taking up the offer (Y2V07:18:0237-0240). Without this the model reads as if she only bolted.
```
old:
  response_family: ["bolts with a joke", "blames herself", "goes absent-minded and says nothing", "tells one person when she can bear no more"]
  excludes: ["helping to have Kei expelled", "asking Kei to give him up"]
  counterconditions: ["A calm setting and a joking tone: she can admit the feeling outright"]
  alternatives: ["Fear of the person threatening her", "Shock without any real temptation"]
  characteristic_error: "Hides the pressure so long that others decide how it is resolved"
  relationship_scope: "Kei and Ayanokōji"
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V06 to Y2V07, one connected episode"]
  evidence: ["COTE:Y2V06:spine15:para0416 to COTE:Y2V06:spine15:para0418", "COTE:Y2V06:spine15:para0545 to COTE:Y2V06:spine15:para0582", "COTE:Y2V07:spine11:para0192 to COTE:Y2V07:spine11:para0205", "COTE:Y2V07:spine18:para0240 to COTE:Y2V07:spine18:para0244"]
```
```
new:
  response_family: ["bolts with a joke", "blames herself", "goes absent-minded and says nothing", "goes to hear the tempter out, by Ayanokōji's later account, but does not take the offer", "tells one person when she can bear no more"]
  excludes: ["helping to have Kei expelled", "asking Kei to give him up"]
  counterconditions: ["A calm setting and a joking tone: she can admit the feeling outright"]
  alternatives: ["Fear of the person threatening her", "Shock without any real temptation"]
  characteristic_error: "Hides the pressure so long that others decide how it is resolved"
  relationship_scope: "Kei and Ayanokōji"
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V06 to Y2V07, one connected episode"]
  evidence: ["COTE:Y2V06:spine15:para0416 to COTE:Y2V06:spine15:para0418", "COTE:Y2V06:spine15:para0545 to COTE:Y2V06:spine15:para0582", "COTE:Y2V07:spine11:para0192 to COTE:Y2V07:spine11:para0205", "COTE:Y2V07:spine18:para0237 to COTE:Y2V07:spine18:para0244"]
```

### Fix 3
In Y1V07.5:14:0825 she says that she herself proposed bullying Horikita. "Takes part" understates it.
```
old:
- {id: H01, event: "Takes part in a group chat about ignoring or bullying Horikita; nothing is done", occurred: "Y1V01", disclosed: "Y1V01; owned by her in Y1V07.5", known_to_character: "knows, and is ashamed", evidence: ["COTE:Y1V01:spine30:para0059 to COTE:Y1V01:spine30:para0071", "COTE:Y1V07.5:spine14:para0825 to COTE:Y1V07.5:spine14:para0826"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
```
```
new:
- {id: H01, event: "Proposes in a group chat to bully Horikita, by her own later admission; the chat talks of ignoring her, making her cry and hiding her shoes, and which unlabelled lines are hers is inference; nothing is done", occurred: "Y1V01", disclosed: "Y1V01; owned by her in Y1V07.5", known_to_character: "knows, and is ashamed", evidence: ["COTE:Y1V01:spine30:para0059 to COTE:Y1V01:spine30:para0071", "COTE:Y1V07.5:spine14:para0825 to COTE:Y1V07.5:spine14:para0826"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
```

### Fix 4
Y2V04.5:15:0140 and 0147 have 恵ちゃん months before November, when she speaks of Kei to Ayanokōji; 15:0587 has 軽井沢さん.
```
old:
- {id: V01, recipient_or_mode: "Friends, girls", self_reference: "私", address: "軽井沢さん until November of Year 2, then 恵ちゃん; 松下さん, みーちゃん", register: "Quick, casual, youthful; teasing; exclamations", under_stress: "Hedge, false starts, then an exact question; anger is short and without slang", would_be_wrong: "Icy sarcasm, long smooth argument, crude abuse to a friend's face", voice_coverage: C, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y2V01:spine15:para0904 to COTE:Y2V01:spine15:para0976", "COTE:Y2V04.5:spine14:para0690 to COTE:Y2V04.5:spine14:para0749", "COTE:Y2V07:spine11:para0442 to COTE:Y2V07:spine11:para0446", "COTE:Y2V09:spine18:para0017 to COTE:Y2V09:spine18:para0089"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
```
```
new:
- {id: V01, recipient_or_mode: "Friends, girls", self_reference: "私", address: "軽井沢さん to Kei's face until November of Year 2, then 恵ちゃん (of Kei to Ayanokōji, both forms already in Y2V04.5); 松下さん, みーちゃん", register: "Quick, casual, youthful; teasing; exclamations", under_stress: "Hedge, false starts, then an exact question; anger is short and without slang", would_be_wrong: "Icy sarcasm, long smooth argument, crude abuse to a friend's face", voice_coverage: C, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y2V01:spine15:para0904 to COTE:Y2V01:spine15:para0976", "COTE:Y2V04.5:spine14:para0690 to COTE:Y2V04.5:spine14:para0749", "COTE:Y2V04.5:spine15:para0140 to COTE:Y2V04.5:spine15:para0147", "COTE:Y2V04.5:spine15:para0587", "COTE:Y2V07:spine11:para0442 to COTE:Y2V07:spine11:para0446", "COTE:Y2V09:spine18:para0017 to COTE:Y2V09:spine18:para0089"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
```

### Fix 5
In company in Year 1 she pursues him openly (Y1V06:14:0650-0688; 15:0547-0552).
```
old:
- {id: V02, recipient_or_mode: "Ayanokōji", self_reference: "私", address: "綾小路くん", register: "Flustered in Year 1, easy and joking in Year 2", under_stress: "Repeats the opening syllable, laughs, leaves quickly", would_be_wrong: "Seductive poise; using his first name", voice_coverage: C, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V06:spine11:para0078 to COTE:Y1V06:spine11:para0105", "COTE:Y1V07.5:spine14:para0859 to COTE:Y1V07.5:spine14:para0920", "COTE:Y2V10:spine11:para0059 to COTE:Y2V10:spine11:para0061", "COTE:Y2V11:spine16:para0375 to COTE:Y2V11:spine16:para0382"], span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
```
```
new:
- {id: V02, recipient_or_mode: "Ayanokōji", self_reference: "私", address: "綾小路くん", register: "In Year 1 flustered when alone and serious with him, but forward in company: claims the seat beside him, flatters him, takes his arm and keeps hold when told to stop; easy and joking in Year 2", under_stress: "Repeats the opening syllable, laughs, leaves quickly", would_be_wrong: "Seductive poise; using his first name", voice_coverage: C, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V06:spine11:para0078 to COTE:Y1V06:spine11:para0105", "COTE:Y1V06:spine14:para0650 to COTE:Y1V06:spine14:para0688", "COTE:Y1V06:spine15:para0547 to COTE:Y1V06:spine15:para0552", "COTE:Y1V07.5:spine14:para0859 to COTE:Y1V07.5:spine14:para0920", "COTE:Y2V10:spine11:para0059 to COTE:Y2V10:spine11:para0061", "COTE:Y2V11:spine16:para0375 to COTE:Y2V11:spine16:para0382"], span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
```
