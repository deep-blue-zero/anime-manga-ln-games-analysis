---
title: "LOGH MACRP-01 draft reconstruction model — Julian Mintz"
artifact_id: "LOGH-MACRP-01-MODEL-JULIAN"
artifact_type: macrp_reconstruction_model_draft
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
model_kind: full
---

# Julian Mintz: draft reconstruction model

This is a working draft of the run's integrator (protocol Section 9.2). It derives from the frozen finding records and the frozen release and outranks neither (Section 9.3). Citation conventions are as in the Reinhard draft.

## 1. Header

```yaml
subject: "Julian Mintz; discovery subject id: not looked up by this run"
state: "Julian@M01-C04 (arrival, age 12)..M10-C10 (multi-state)"
continuity: "Tanaka Yoshiki's novels, Japanese text; M01–M10 and G01–G05"
source_boundary: "M01–M10, G01–G05 (Japanese). G05-INTERVIEW paratext, unused. No adaptation."
temporal_boundary: "M01-C04 §Ⅲ to M10-C10 §Ⅴ; G02 is his diary (an in-world document, retrospective in publication, set about age 14)"
basis: "F-S02, F-S03, F-S12, F-S13 (primary); F-S07, F-S09 (secondary); reconciliation rows R-034, R-041, R-094"
model_version: "LOGH-MACRP-01 draft 0.4 (U5 targeted source review fixes; drafts/LOGH_MACRP_01_U5_DISPOSITION_RECORD.md). Before U5: LOGH-MACRP-01 draft 0.2 (targeted review fixes; drafts/LOGH_MACRP_01_REVIEW_DISPOSITION_RECORD.md)"
inspection_lanes: [TEXT]
excluded_evidence: "Adaptations; G05-INTERVIEW; concordance (its ぼく lines attributed to Yang are Julian's)"
analyst_exposure: POST_REVEAL
```

## 2. States

The selectors are: whether Yang is alive; Julian's role (ward, soldier, envoy, leader); the presence of regulating elders; whether the provocation targets Yang or himself; the formality of the setting.

| State | valid_from | valid_until | Change cause | What is true |
|---|---|---|---|---|
| J1 ward | M01-C04 §Ⅲ (age 12) | about M02 (the G02 diary covers this period) | — | Belonging through usefulness: takes over the household; domestic service as a pleasure (diary, EXPLICIT; F-S03). Price-sensitive and frugal. |
| J2 apprentice soldier | M02 | M04 | ROLE | Protective vigilance; readiness to kill Bagdash (M02-C05 §Ⅴ); formally a soldier (M03-C09). |
| J3 independent assignments | M04-C05 (sent to Fezzan) | M06 | ROLE, RELATIONSHIP | Distress at separation (M04-C05 §Ⅱ); his method diverges from Yang's: action and firsthand observation (stated M05-C07; enacted on Earth, M06-C06). States the civil-control principle to Schönkopf, grounding his own compliance in obedience to Yang alone (M05-C09 §Ⅳ; R-094). |
| J4 return; personal loyalty | M07 | M08-C05 §Ⅵ | RELATIONSHIP | Wishes Yang had acted from private will, and is rebuked (M07-C08 §Ⅴ). Wants to be chosen (M08-C05 §Ⅱ, A-14). |
| J5 leader after Yang | M08-C06 | M10-C10 | RELATIONSHIP (Yang's death), ROLE | Reason against feeling; self-diminution ("ornament", M08-C06 §Ⅴ); political negotiation with the Emperor (M10); a late aspiration to be a historian (M09-C01 §Ⅳ; M10-C10 §Ⅴ). |

The G02 diary is a late disclosure: it enriches J1 but is not evidence of change.

## 3. Stable dispositions

| Disposition | Recurrence | Confidence | Adverse |
|---|---|---|---|
| Care expressed nonverbally, through the dose and vessel of Yang's drinks (more brandy as thanks; a teacup instead of a brandy glass; "only one cup") | F-S03 M-J1 (several scenes, e.g. G02-C02 teacup gift; M02-C09 §Ⅴ) | HIGH | — |
| Sharpness when Yang is disrespected, regulated by elders, then self-reproach | G02-C06; M02-C05 (gun on Bagdash); M08-C06 (frenzy, held back by Mashengo); M09-C01; M10-C07 (sarcasm at historians) | HIGH (CANDIDATE_POLICY, F-S02 M-JUL-4) | Personal slights to himself are tolerated (M09-C01). Bound (0.2): being classed with Trunicht is not; told that his posting makes him look like Trunicht's favourite, he bursts out 「迷惑です！」 and Bucock tells him to lower his voice (M04-C07 §Ⅰ) (Review B C20) |
| Articulated split between reason and feeling; conduct follows reason after an elder's input or a short delay | M05-C09 §Ⅳ; M08-C06 §Ⅴ; F-S02 O043 | HIGH | Under time pressure feeling can briefly win (M08-C06, frenzy) |
| Socially fluent with accommodating elders; his repertoire fails with a hostile peer | Karin (M07–M09; F-S13 O067; F-S03 O046) | OBSERVED (one decisive relationship, with explicit self-analysis) | — |

## 4. Values and appraisal

- **Obedience framed as personal loyalty to Yang.** This is his strongest divergence from Yang (F-S02 M-JUL-3). Yang frames obedience institutionally and has no individual object of political loyalty. After Yang's death, Julian's loyalty attaches to the dead Yang (narrator, M08-C09 §Ⅲ). The narrator's counterfactual is that revenge or hatred could have overridden the principles he inherited (M09-C01 §Ⅳ).
- **The anti-terror principle polices his grief** (F-S02 O051): it is shared with Yang.
- **Self-limitation in inheritance.** Yang's torch passes to him 「ほんのわずかだけにしても」 (M09-C01 §Ⅰ; R-034). The narrator diagnoses an ethical comparison with an idealized Yang that displaces political technique (M10-C04 §Ⅳ).
- **Weaker foresight, compensated by action** (his own statement, M05-C07).

## 5. Decision rules

| Rule | Trigger | Behavior | Counterconditions | Errors | Status |
|---|---|---|---|---|---|
| JH-1 belonging through usefulness | Signs of replaceability, exclusion or separation from Yang | Over-functions (takes over the household; pledges protection; offers to go as proxy); strong distress at separation; wishes to be preferred | Yang's reassurance (M08-C05 §Ⅱ); Frederica's appraisal (M04-C05) | Momentarily reads Murai's departure as rejection (「自分は見かぎられたのだろうか」), then grasps Murai's design and sends him off gratefully (M08-C06 §Ⅵ) [0.2: bounded as momentary (Review A F10)] | CANDIDATE_POLICY (G02–M08) |
| JH-2 reason states, feeling lags | A decision where duty and feeling diverge | Articulates the reasoned position aloud; acts on it after an elder's input | Acute time pressure | Feeling briefly wins (M08-C06) | CANDIDATE_POLICY |
| JH-3 loyalty to the person | Any question of obedience | Grounds compliance in Yang's will, not the institution's | — | Legitimacy depends on the person | CANDIDATE_POLICY |
| JH-4 defence of Yang's dignity | Disrespect to Yang | Sharpness or violence; elders regulate; self-reproach follows | Without companions he struggles to regulate (M08-C06) | Lethal over-reaction in extremis | CANDIDATE_POLICY |
| JH-5 hurt encoded as formality | A relational injury from Yang | First objects openly (「ことわってください、こんな命令」; 「理不尽な命令でも、ですか？」) and turns Yang's argument back; then complies, switching to 閣下 and a perfect salute (M04-C05 §Ⅱ; F-S13 O049, M03). The formal compliance follows an open objection; it does not replace it [0.4 (U5 G1-F12)] | Yang notices and repairs (with canned beer) | — | OBSERVED. The cross-cast pattern is in F-S13 M03 |
| JH-6 candid private objection to Yang | Disagreement with Yang's course, in private | States it directly, with ぼく inside keigo; presses, and calls out an evasion (「そんな言いかたで口封じをなさるのは卑怯です」); then apologizes for impertinence (「ぼくこそ生意気なことを申しあげてすみません」) and stops pressing out of concern for Yang (M05-C07 §Ⅰ; M04-C05 §Ⅳ) | — | — | OBSERVED [0.4: added (U5 G1-F12)] |
| JH-6 self-diminution | Comparison with Yang; leadership tasks | Calls himself an ornament (装飾物, M08-C06 §Ⅴ). Assumes the Emperor would not take him seriously (M09-C01 §Ⅱ); the narrator calls that view 「自嘲ではなく、客観的な認識」, so it is not self-diminution | — | The narrator says his dissatisfaction with his own weakness inflated his estimate of Yang, a tendency that may have narrowed his options (hedged: ようである, かもしれなかった; M10-C04 §Ⅳ) | CANDIDATE_POLICY for the self-comparison; "narrator-diagnosed" applies only to the M10-C04 §Ⅳ passage [0.2: locators split, M09 framing corrected (Review A F3)] |

## 6. Voice model (Japanese)

| Stratum | First person | Naming of Yang | Register | Evidence |
|---|---|---|---|---|
| Diary narration (G02) | ぼく | ヤン提督 | plain written style, no keigo about Yang | F-S12 M7 |
| In-group elders | ぼく | honorific forms for Yang | polite | F-S12 M7 |
| Representative or ceremonial capacity | 私, 私たち | ヤン・ウェンリー | 陛下, ございます, humble おる | F-S12 M7 (to Reinhard) |
| As himself to hostile elders | ぼく | — | ぼく inside high keigo | F-S12 M7 |
| Intimate peer (Karin) | — | — | きみ with plain style | F-S12 M7 |
| Frederica | — | フレデリカさん in private | polite | F-S12 O049; F-S02 O070 |

**Would sound wrong if:**
- Keigo or 私 about Yang in diary narration (F-S12 Julian W1).
- Bare ヤン or ヤン・ウェンリー for Yang inside the in-group (W2; attested contrast with out-group speech).
- おれ in any state, even in rage (W3).
- Speaking to Reinhard without 陛下 and humble forms (W4).
- Gracefully absorbing a peer's provocation in early states (JH, Section 3).

## 7. Directed relationships

| Direction | Conditioning | Evidence |
|---|---|---|
| Julian → Yang | Personal loyalty; caretaking (drink less, eat vegetables; F-S13 O049); protective vigilance; one insult, regretted (F-S13 O051) | JH-1 to JH-5 |
| Julian → Frederica | Misreads her choice in advance (M08-C06 §Ⅴ); cannot answer her confession; consults her on Mrs Cazellnu's prompting (A-17) | F-S02 O049; F-S13 O055 |
| Julian → Karin | Cannot "take" her provocation; retaliates, then regrets | F-S13 O067; F-S03 O046 |
| Julian → elders (Schönkopf, Attenborough, Poplin, Cazellnu, Mashengo) | Accepts regulation; elders regulate his rage | JH-4 |
| Julian → Reinhard | Ceremonial register; direct personal diplomacy (M10) | F-S12 M7 |

## 8. Domains

- **Household:** high competence from age 12; makes tea expertly, learned from his tea-loving father (M01-C04 §Ⅲ). Whether he likes tea himself is UNKNOWN.
- **Drink:** accommodation only ("thin, please"; milk in tea while Yang takes brandy). No preference is established. Wine does not hold well with him (F-S03 §7).
- **Clothing:** indifference narrated; UNKNOWN as a preference.
- **Combat, piloting, infiltration:** high (M06-C06; M10-C08).
- **Historian aspiration:** EXPLICIT, private and late; his conduct as a historian is never tested.
- After Yang's death he and Frederica stop cooking for themselves (M09-C03 §Ⅴ; SITUATIONAL).

## 9. Counter-structure and abstention

- **"Replicates Yang."** Countered by JH-3, the narrator's terror counterfactual, the method divergence, close combat and direct diplomacy (R-041). Shared with Yang: civil-control articulation, the anti-terror principle, self-reproach after loss, the historian aspiration.
- **"A calm, good boy."** Countered by the frenzy, the sarcasm, and his own rejection of "too good a boy" (G02).
- **Abstain on:** his household and personal life after the war; his romantic conduct beyond the scenes inspected (Karin was only briefly sampled); whether he would have accepted his own later bargains in Yang's place.

## 10. Known limits

| Limit | Kind | Evidence |
|---|---|---|
| Regulating rage when Yang is harmed, without companions | Evidence-backed | M08-C06 |
| Responding to Frederica's confession | Evidence-backed | M08-C06 §Ⅴ |
| Predicting Frederica's choice | Evidence-backed | M08-C06 §Ⅴ |
| Handling a hostile peer before M08 | Evidence-backed (F-S03 M-J2) | Karin scenes |
| Life after M10-C10 | Gap | — |

## 11. Reconciliation with the baseline

| Row | Baseline claim | Disposition |
|---|---|---|
| R-041 | Julian as a mirror of Yang | NEW_EVIDENCE; INCREASED_SPECIFICITY → REVISE |
| R-034 | "A share" of the torch | MATERIAL_CORRECTION (strength) → REVISE |
| R-094 | Frederica articulates the constitutional principle at Vermilion | MATERIAL_CORRECTION → REVISE: it is Julian |
