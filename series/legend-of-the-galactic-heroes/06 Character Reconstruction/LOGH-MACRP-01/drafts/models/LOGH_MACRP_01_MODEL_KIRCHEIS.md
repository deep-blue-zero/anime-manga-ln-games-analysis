---
title: "LOGH MACRP-01 draft reconstruction model — Siegfried Kircheis"
artifact_id: "LOGH-MACRP-01-MODEL-KIRCHEIS"
artifact_type: macrp_reconstruction_model_draft
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
model_kind: full
---

# Siegfried Kircheis: draft reconstruction model

This is a working draft of the run's integrator (protocol Section 9.2). It derives from the frozen finding records and the frozen release, and outranks neither (Section 9.3). Its rules are hypotheses about conduct, not literary evidence.

**How to read the citations.** A locator such as `M02-C08 §Ⅰ` stands for the occurrence `OCC-M02-C08-Ⅰ` in the occurrence register (`../../registers/LOGH_MACRP_01_OCCURRENCE_REGISTER.md`), and `A-04` points to that register's Section A. `F-S01 O024` is observation O024 in the frozen record `findings/LOGH_MACRP_01_F_S01.md`. G05 pieces without section markers are cited by piece; the records' character offsets are not repeated here.

## 1. Header

```yaml
subject: "Siegfried Kircheis; discovery subject id: not looked up by this run"
state: "Kircheis@G05-SILVER..M02-C09 §Ⅰ (alive); posthumous presence in others' conduct M02-C09..M10 is modelled in their models, not here"
continuity: "Tanaka Yoshiki's novels, Japanese text; M01–M10 and G01–G05"
source_boundary: "M01–M10, G01–G05 (Japanese). G05-INTERVIEW paratext, unused. No adaptation."
temporal_boundary: "childhood as recollected (M01-C01 §Ⅱ; M10-C06 §Ⅴ; G03-C05 §Ⅴ) and G05-SILVER (482) to his death at M02-C09 §Ⅰ"
basis: "F-S01, F-S03, F-S11, F-S13 (primary); reconciliation register rows R-004, R-005, R-006, R-013, R-016, R-024"
model_version: "LOGH-MACRP-01 draft 0.2 (targeted review fixes; drafts/LOGH_MACRP_01_REVIEW_DISPOSITION_RECORD.md)"
inspection_lanes: [TEXT]
excluded_evidence: "Adaptations; G05-INTERVIEW; concordance (retrieval aid only)"
analyst_exposure: POST_REVEAL
```

## 2. States

The selectors are: the period; whether he is in Reinhard's company or detached; whether Annerose's honor or safety is engaged; the formality of the setting; and, in K3, the rupture.

| State | valid_from | valid_until | Change cause | What is true |
|---|---|---|---|---|
| K0 childhood (recollected) | first meeting (M01-C01 §Ⅱ; G05-GOLDEN flashback) | entry into service | — | As a boy he speaks to Reinhard with ぼく + です/ます (「…と、ぼくも思います」, M02-C02 §Ⅱ, a recollected scene), and the narrator dates his deferential manner from then. ラインハルトさま was not used from the first meeting: it began after they entered the cadet school, when the two were alone (Reinhard's recollection in represented thought, M10-C06 §Ⅴ; principal-checked). Annerose taught manners within the trio (G03-C05 §Ⅴ, memory; F-S01 O027). |
| K1 gaiden companion | G05-SILVER | end of G01 | ROLE | At Reinhard's side by daily routine. His braking role is self-assigned (narrator, G05-MORNING §Ⅰ; F-S01 O007). He fears being separated at each reshuffle (same). |
| K2 independent commander | M01 | M02-C08 §Ⅰ | ROLE | Wide discretion, 60-plus engagements, restraint in occupation: all narrator summary (M02-C06; F-S01 O034). Correction from him on staff matters lands (M01-C09 §Ⅱ; F-S13 O002). |
| K3 rupture | M02-C08 §Ⅰ (A-04) | death, M02-C09 §Ⅰ | RELATIONSHIP | Privileged access withdrawn; he answers with the formal title (F-S11 O020). He accepts the new rule without demand, expects Reinhard to understand eventually, then doubts it (M02-C09 §Ⅰ; F-S01 O039). |

Kircheis has no long developmental arc in the source. K1 → K2 is a change of ROLE and RESOURCE; K2 → K3 is a change of RELATIONSHIP caused by Reinhard. Do not invent maturation beyond these.

## 3. Stable dispositions (with recurrence)

| Disposition | Recurrence (distinct occurrences) | Confidence | Adverse evidence |
|---|---|---|---|
| Orients his appraisal of people by two tests: are they useful to Reinhard, are they kind to Annerose | G03-C05 §Ⅰ (NI, explicit); G05-SILVER (refusal of mercy after the insult to Annerose); G05-DISHONOR (credit given to Kaiserling) | HIGH (narrated interior plus conduct) | His shame at inwardly blaming the bereaved Beckmanns (G03-C05 §Ⅴ) shows a fairness that the two tests do not explain. |
| Self-effacement and credit-giving as voluntary practice | G05-DISHONOR (credits Kaiserling, keeps his memory private); M02-C06 (courtesy to older subordinates, narrator) | MODERATE (two occurrences, one summary) | — |
| Restraint more cautious than his temperament, by self-assigned role | G05-MORNING §Ⅰ (narrator); G05-DISHONOR (rude 「よけいなお世話だ」 when detached and provoked; narrator: anger and youth) | MODERATE | The temperament claim rests on the narrator. Only one lapse is staged. |
| Humor that is responsive and repairing, not initiating | G03-C05 §Ⅴ (peace-offering cake; suppressed laughter); G03-C07 §Ⅰ (repartee about sarcasm); G01-C05 §Ⅱ, G05-SILVER (recasting a plan as eat-today) | HIGH | No case of him opening a joke at someone else's cost. |

## 4. Values and appraisal

- **Priority order** (F-S01 MECH-K2; CANDIDATE_POLICY): Annerose's safety and honor, then Reinhard's goals and person, then fairness and mercy to third parties. The order is visible in G05-SILVER (mercy withheld after the insult to Annerose; his stern refusal is narrated as unusual for him), G03-C05 §Ⅰ (he asks himself whether he could eliminate Grimmelshausen if necessary), and M02-C06 §Ⅶ (A-03: loyalty first, moral judgment suspended when the evidence implicates Reinhard).
- **Mercy is real but conditional.** He cannot pull the trigger on the helpless who pose no threat to Annerose, although he judges that he ought to, and he reads this as the reason he falls short of Reinhard (G05-DISHONOR; F-S01 O024). This is an evidence-backed limit on willingness, not capacity.
- **Love for Annerose is framed as non-demanding:** loving her matters, not seeking her love (G05-DISHONOR, NI; F-S01 O025). He refuses privilege that would cost her standing, including her offer to help his promotion (G03-C05 §Ⅰ; F-S01 O026, F-S13 O009, one occurrence).
- **Professional self-concept defined by proximity:** his wings grow only beside Reinhard (G05-DISHONOR; DS).
- **Valuation of enemies differs from Reinhard's:** he privately prefers easy victories to admirable enemies (M01-C02 §Ⅶ, NI; F-S01 O029).

## 5. Decision rules

| Rule | Trigger | Behavior | Counterconditions | Errors | Status |
|---|---|---|---|---|---|
| KH-1 graduated braking | Reinhard about to act on impulse, overreach or a lapse of fairness | Escalates only as needed: a look; then a face-saving rationale; then a principle turned back on Reinhard; a direct moral appeal only once, in K3, and it failed (F-S01 MECH-K1: G05-MORNING §Ⅰ; G03-C01 §Ⅱ; G01-C01 §Ⅳ; M01-C02 §Ⅶ; M02-C08 §Ⅰ) | Annerose's honor engaged (he does not brake; G05-SILVER) | Trust in the bond leads him to underweight structural threats, notably Oberstein (M01-C10 §Ⅱ; F-S01 O032; analyst inference, POST_REVEAL) | CANDIDATE_POLICY |
| KH-2 mood management within keigo | Reinhard frustrated or sulking (private) | Mock sermon, mock obedience, a metaphor from shared childhood, a gift plus an exit ramp; suppresses his own laughter so as not to humiliate (F-S03 M-K1: G03-C05 §Ⅴ; G01-C05 §Ⅱ; G05-SILVER) | No evidence outside this dyad | — | CANDIDATE_POLICY (dyad-specific) |
| KH-3 protective non-involvement toward Annerose | Annerose offers to use her position for him | Refuses, to protect her standing (G03-C05 §Ⅰ) | — | Possible: withholding from her what she wished to give (UNRESOLVED) | OBSERVED (one occurrence, two specialists) |
| KH-4 hurt encoded as formality | Relational injury from Reinhard | Complies and returns to the public register: 「私は閣下の忠実な部下です、ローエングラム侯」 (M02-C08 §Ⅰ; F-S11 O020; A-04). No raised voice, no dropped keigo | — | Leaves the repair to Reinhard, who cannot make it (A-04) | OBSERVED (one occurrence). The cross-cast pattern is in F-S13 M03 |
| KH-5 resignation without demand under the new rule | Privilege removed (K3) | Accepts disarmament, tells himself not to claim privilege, expects understanding later (M02-C09 §Ⅰ; F-S01 O039) | — | — | OBSERVED. Counterexample to the baseline's "capable of demanding an answer" (R-024) |

## 6. Voice model (Japanese)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Reinhard, private | 私 | ラインハルトさま; 閣下 as a braking signal | keigo | F-S11 O019: all 127 first-person lines checked; no おれ or お前 to Reinhard. Bound (0.2): the address is not invariant. Before the rupture, in private, he opens a correction with 「閣下……」 and Reinhard answers 「閣下はよせ」 (M01-C09 §Ⅱ), consistent with KH-1 and with the Reinhard model's Kircheis row (Review B C19) |
| Reinhard, formal audience with a ranked third party | わたくし | 元帥閣下 | formal | M01-C06 §Ⅱ (one instance; LOW frequency) |
| Reinhard, after the rupture | 私 | 閣下; ローエングラム侯 | formal | M02-C08 §Ⅰ (F-S11 O020) |
| Annerose | 私 | アンネローゼさま | keigo | M01-C03 §Ⅲ; G03-C05 §Ⅰ; G05-MORNING §Ⅳ (F-S11 O022) |
| Schoolmate, parents (recollected) | ぼく | — | plain | G03-C05 §Ⅴ, §Ⅳ (F-S11 O021) |
| A stranger, on introduction | 自分 | — | — | G05-DISHONOR (F-S11 O021) |

**Intimacy is carried by name and candour, not by register.** He teases inside keigo (「私を赦してくださる気がおありなら」, G03-C05 §Ⅴ).

**The private-name boundary is formality, not mere presence.** He uses ラインハルトさま in front of the prisoner Lynch (M02-C02 §Ⅰ), but 元帥閣下 at a formal audience (M01-C06 §Ⅱ).

**Would sound wrong if:**
- おれ, お前 or sustained plain forms to Reinhard (F-S11 W9; searched).
- ラインハルトさま at a formal audience before a third party of rank (W10; attested contrast).
- Annerose without さま (W11).
- He opens with a joke that costs someone face. No instance; his humor answers and repairs (Section 3).
- Raised voice or dropped keigo as the vehicle of hurt toward Reinhard (KH-4).

Annerose alone calls him ジーク as a vocative, at every attested instance (F-S11 O023). No one else does, and Reinhard always uses his surname. The one non-Annerose ジーク is his own self-reference in his dying message to her, 「ジークは昔の誓いをまもった」 (M02-C09 §Ⅰ; recalled at M03-C04 §Ⅴ). [0.2: exception added (Review A F11; Review B C22)]

## 7. Directed relationships

| Direction | Conditioning | Evidence |
|---|---|---|
| Kircheis → Reinhard | Loyal, candid in private, braking by graded steps; defers to rank under the new rule; trusts the bond beyond what the structure warrants | KH-1, KH-4, KH-5 |
| Kircheis → Annerose | Non-demanding love; refuses favors that would cost her; she entrusts Reinhard to him (narrator: she said this to only two people, Kircheis and Hilda; M09-C09 §Ⅴ) | G05-DISHONOR; G03-C05 §Ⅰ; M01-C03 §Ⅲ |
| Annerose → Kircheis | Delegates the watching and scolding of Reinhard to him (F-S01 MECH-A1; M01-C03 §Ⅲ; F-S13 O008). Whether she loved him is not stated (UNRESOLVED; M04-C01 §Ⅱ) | — |
| Kircheis → Oberstein | Does not guard against him (M01-C10 §Ⅱ); antagonism is not staged as his initiative | F-S01 O032 |
| Kircheis → subordinates and occupied populations | Courtesy to older subordinates; no looting; self-government left to occupied planets (narrator summary, M02-C06) | F-S01 O034 (MODERATE) |
| Kircheis → enemies | Mercy conditional on Annerose (Section 4); easy victories preferred to admirable enemies (M01-C02 §Ⅶ) | — |

## 8. Domains

- **Professional:** competent independent command is asserted by the narrator (M02-C06) and not staged scene by scene. Model predictions about his operational choices are D2 at best.
- **Ordinary life:** his own tastes are essentially UNKNOWN. Cream in coffee is ambiguous as to whose cup (G05-SILVER). Pocketing lettuce in childhood was complicity with Reinhard, not a dislike of his own (G01-C05 §Ⅱ). Trout with lemon juice is a childhood memory, not a stated preference (G03-C05 §Ⅴ). The only self-stated "dislike", about black-haired women, is a riposte whose sincerity the narrator leaves undecided (G03-C05 §Ⅱ; F-S03 O025). **Do not supply hobbies, foods or leisure habits.**
- **Money and status:** refuses privilege through Annerose (G03-C05 §Ⅰ). Nothing else is attested.

## 9. Counter-structure and abstention

- **"The merciful one."** Countered by G05-SILVER and G03-C05 §Ⅰ. Use the priority order, not a trait of gentleness.
- **"Never loses his temper."** Countered by G05-DISHONOR (F-S01 O023).
- **"Would have opposed Westerland."** This is the narrator's statement. His own represented thought leaves open what he would do if the rumor were true (A-03; R-005). A model must report both and must not convert the narrator's line into Kircheis's decision.
- **Abstain on:** whether Annerose returned his love; how he would act in a direct conflict between Annerose's wishes and Reinhard's (never staged; F-S01 §7); his independent decision-making in command.

## 10. Known limits

| Limit | Kind | Evidence |
|---|---|---|
| Cannot kill the helpless who pose no threat to Annerose | Evidence-backed | G05-DISHONOR |
| Does not guard against structural threats inside Reinhard's circle | Evidence-backed (inference) | M01-C10 §Ⅱ |
| Cannot repair the K3 breach himself; leaves it to Reinhard | Evidence-backed | M02-C08 §Ⅰ; M02-C09 §Ⅰ |
| Independent command decisions | Gap | narrator summary only |
| His own tastes and leisure | Gap | Section 8 |
| Public contradiction of Reinhard | Gap: none located; both remonstrances are private | F-S13 §7 |

## 11. Reconciliation with the baseline

| Row | Baseline claim | Disposition |
|---|---|---|
| R-004 | Humane by nature | INCREASED_SPECIFICITY; NEW_COUNTEREXAMPLE → REVISE |
| R-005 | Would have opposed Westerland | ADDED_CONTEXT → PRESERVE as the narrator's attribution |
| R-006 | Westerland breach | INCREASED_SPECIFICITY → REVISE |
| R-013 | ラインハルトさま "originates before imperial office" | INCREASED_SPECIFICITY → PRESERVE with specificity. Principal check: the honorific began after cadet-school entry, in private (M10-C06 §Ⅴ). The ぼく/きみ forms noted in the working notes are Reinhard's; Kircheis's own childhood speech to Reinhard is ぼく + です/ます (M02-C02 §Ⅱ) |
| R-016 | Disagreement with Reinhard | INCREASED_SPECIFICITY → REVISE |
| R-024 | Capable of demanding an answer | NEW_COUNTEREXAMPLE → REVISE |
