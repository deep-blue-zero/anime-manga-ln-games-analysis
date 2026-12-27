---
title: "Rule audit: NISHINO_TAKEKO"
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

# Rule audit: NISHINO_TAKEKO

**ACCEPT_WITH_FIXES**

A narrow model that mostly says how narrow it is. One rule is graded higher than its scenes allow (R07), one coercion scene is described wrongly (X01), and a few facts need correcting.

| Rule | Verdict | Passages opened | Note |
|---|---|---|---|
| R01 | PASS_WITH_BOUND | Y1V06:13:0068-0085; Y2V04.5:15:0398-0424, 0464-0485; Y2V05:15:0136-0140, 0158-0170; Y2V08:15:0283-0285; Y2V12:16:0014 | Scope: Ryūen's orders in class matters. Her disagreement is on record only in the vote; at Y2V05:15:0166-0167 she leaves open whether she obeyed. |
| R02 | PASS | Y1V06:13:0062-0100, 0174-0179 | One scene, graded so. |
| R03 | PASS | Y2V05:15:0026-0032, 0085-0102, 0136-0138, 0161-0168; Y2V02:13:1008-1014 | One vote, graded so. |
| R04 | PASS | Y2V08:14:0534-0580; Y2V05:15:0205-0218 | One scene, graded so. |
| R05 | PASS | Y2V04:16:0533-0541; Y2V05:15:0209-0217; Y3V05:16:0493-0508, 0566-0581, 0674-0702; Y2V02:13:0996-1016 | Three volumes. |
| R06 | PASS_WITH_BOUND | Y2V12:16:0012-0068, 0085-0087 | One exam, graded so. "Unforced" is not right for the second guess: Sanada feigns. Fix 2. |
| R07 | PASS_WITH_BOUND | Y2V08:13:0868-0882, 0928-0936, 1018-1028; 15:0112-0121 | Two moments in one quarrel on one trip, and only the second gives the reason. The same evening she confronts Ryūen unasked. DEMONSTRATED is too high. Fix 1. |
| M01 | PASS | Y1V06:13:0072-0085; Y2V05:15:0100-0101 | |
| M02 | PASS | Y2V05:15:0100-0102, 0212-0216; Y3V05:16:0602-0606 | |
| M03 | PASS | Y2V08:14:0543-0578; Y2V04:16:0533-0539; Y3V05:16:0601-0606 | Marked INFERRED. |
| V01 | PASS_WITH_BOUND | Y2V02:13:0935-0969, 0998; Y2V03:14:0074-0084; Y3V05:16:0493-0508 | She also says 小宮 bare (Y2V02:13:0998). The change from 綾小路くん to 綾小路 is missing. Fix 5. |
| V02 | PASS | Y1V06:13:0072-0077; Y2V05:15:0161-0168; Y2V08:13:0873-0879 | |
| V03 | PASS | Y3V05:16:0570-0573, 0601-0606, 0712-0716 | |

## Uncited sample
Her Year 1 presence is only Y1V06 and Y1V10, both cited, so the sample comes from Years 2 and 3.

| Scene | Would the model have led right? |
|---|---|
| Y2V08:13:0834-0837, declines the girls' gathering because she has no close friends there | Yes, S-Y2 and P03. |
| Y2V08:14:0055-0063, agrees easily to build a snowman, which surprises Ayanokōji | Partly: P03 says that an invitation can move her, but only a persistent one. One small case; no fix. |
| Y2V08:15:0177-0192, wants to know whether they must give in to Ryūen, and smiles when Kushida refuses him | Yes, R01 and R07: she objects once it can do some good. |
| Y2V12:14:0069-0076, before the exam, arms folded, ill at ease and aware that she is out of place | Yes, R06. |
| Y3V03:17:0184-0193, against an unseen shooter shouts that they cannot lose to one man, runs at him and is shot | No. The model says only "eliminated". Fix 4. |

## Boundary question
More than one state; see `validation/boundary/NISHINO_TAKEKO.jsonl`.

## FIX LIST

### Fix 1
Both occurrences belong to one quarrel between Ryūen and Kitō on one school trip. At Y2V08:13:0934 she only signals Amikura to keep out and gives no reason; the reason comes once (15:0119). On the first evening she walks up to Ryūen unasked (13:0873-0876). That does not carry DEMONSTRATED.
```
old:
    relationship_scope: "Ryūen and Kitō"
    mode: ORDINARY_DOMINANT
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
```
```
new:
    relationship_scope: "Ryūen and Kitō, one quarrel on the school trip"
    mode: ORDINARY_DOMINANT
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
```

### Fix 2
Her second wrong guess follows a feint: Sanada pretends to be about to name someone, and the narration says it worked on her (Y2V12:16:0039-0041).
```
old:
    characteristic_error: "Defeats herself by unforced guesses."
```
```
new:
    characteristic_error: "Defeats herself by groundless guesses, the second prompted by her opponent's feint."
```

### Fix 3
The girl she holds up is Nanase. The one she and Ishizaki lead away on Ryūen's nod is Takuri, the partner of Kurachi, so that Kurachi can be questioned (Y2V04.5:15:0474-0486). The model merges them. Her presence also serves to make men surrounding a junior girl look better (15:0411).
```
old:
    conduct: "Holds a junior girl for Ryūen's questioning and helps isolate her"
    resolution: "Class duty can override; no objection is on the page"
    evidence: ["COTE:Y2V04.5:spine15:para0402 to COTE:Y2V04.5:spine15:para0411", "COTE:Y2V04.5:spine15:para0484"]
```
```
new:
    conduct: "Detains a junior girl, Nanase, until Ryūen comes, stays as the female presence that covers the men, and then helps lead away another junior's partner so that he can be questioned alone"
    resolution: "Class duty can override; no objection is on the page"
    evidence: ["COTE:Y2V04.5:spine15:para0402 to COTE:Y2V04.5:spine15:para0411", "COTE:Y2V04.5:spine15:para0474 to COTE:Y2V04.5:spine15:para0486"]
```

### Fix 4
Her only act in this state is left out: she charges toward an unseen shooter and is hit (Y3V03:17:0189-0192).
```
old:
    role: "Rank-and-file participant eliminated in the survival game."
```
```
new:
    role: "Rank-and-file participant in the survival game; says they cannot lose to one man, charges toward the unseen Kōenji and is shot out (COTE:Y3V03:spine17:para0189 to COTE:Y3V03:spine17:para0192)."
```

### Fix 5
To his face and of him she says 綾小路くん in Year 2 (Y2V02:13:0935, 0949, 1013) and plain 綾小路 in Y3V05 (16:0586, 0606). She also uses 小宮 without くん (Y2V02:13:0998).
```
old:
    address: "あんた; 石崎 bare; 小宮くん as an exception"
    register: "Casual, compact, deflating; short refusals and rhetorical questions"
    under_stress: "Speaks more plainly and slowly when a thing matters"
    would_be_wrong: ["gushing", "polite forms with peers", "long self-explanation"]
    voice_coverage: unprofiled
    voice_permission: VOICE_PARAPHRASE_ONLY
    evidence: ["COTE:Y2V02:spine13:para0936 to COTE:Y2V02:spine13:para0956", "COTE:Y2V03:spine14:para0074 to COTE:Y2V03:spine14:para0083", "COTE:Y3V05:spine16:para0493 to COTE:Y3V05:spine16:para0508"]
```
```
new:
    address: "あんた; 石崎 bare; 小宮くん as an exception, though once bare 小宮; 綾小路くん in Y2V02, of him bare 綾小路 in Y3V05"
    register: "Casual, compact, deflating; short refusals and rhetorical questions"
    under_stress: "Speaks more plainly and slowly when a thing matters"
    would_be_wrong: ["gushing", "polite forms with peers", "long self-explanation"]
    voice_coverage: unprofiled
    voice_permission: VOICE_PARAPHRASE_ONLY
    evidence: ["COTE:Y2V02:spine13:para0998", "COTE:Y2V02:spine13:para1013", "COTE:Y3V05:spine16:para0586", "COTE:Y3V05:spine16:para0606", "COTE:Y2V02:spine13:para0936 to COTE:Y2V02:spine13:para0956", "COTE:Y2V03:spine14:para0074 to COTE:Y2V03:spine14:para0083", "COTE:Y3V05:spine16:para0493 to COTE:Y3V05:spine16:para0508"]
```

### Fix 6
She tells of her brother in answer to Ayanokōji's question, with Ishizaki at the table (Y2V08:15:0288-0295). It is not a confidence to Ishizaki.
```
old:
    disclosure: "Tells him of her brother"
    refusal_capacity: "High in words; often ends up beside him anyway"
    modifies: [R05]
    evidence: ["COTE:Y2V02:spine15:para0262 to COTE:Y2V02:spine15:para0267", "COTE:Y2V08:spine15:para0225 to COTE:Y2V08:spine15:para0235", "COTE:Y3V05:spine16:para0689 to COTE:Y3V05:spine16:para0695"]
```
```
new:
    disclosure: "Speaks of her brother in front of him, though in answer to Ayanokōji"
    refusal_capacity: "High in words; often ends up beside him anyway"
    modifies: [R05]
    evidence: ["COTE:Y2V02:spine15:para0262 to COTE:Y2V02:spine15:para0267", "COTE:Y2V08:spine15:para0225 to COTE:Y2V08:spine15:para0235", "COTE:Y2V08:spine15:para0288 to COTE:Y2V08:spine15:para0295", "COTE:Y3V05:spine16:para0689 to COTE:Y3V05:spine16:para0695"]
```
