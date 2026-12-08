---
title: "LOGH MACRP-01 draft reconstruction model — Paul von Oberstein"
artifact_id: "LOGH-MACRP-01-MODEL-OBERSTEIN"
artifact_type: macrp_reconstruction_model_draft
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
model_kind: full
---

# Paul von Oberstein: draft reconstruction model

This is a working draft of the run's integrator (protocol Section 9.2). It derives from the frozen finding records and the frozen release and outranks neither (Section 9.3). Citation conventions are as in the Reinhard draft.

**Interiority warning.** After M01-C05 the source gives almost no represented thought for Oberstein. The few exceptions are brief and cognitive, not emotional: he wanted to know the plan, and withdrew because he had never served a lord who boasted without grounds (M05-C06 §Ⅳ). [0.2: exceptions added (Review B C09)] Most statements about his motives are inferences from conduct, narrated plans and his direct speech. This model labels them, and it abstains where the text does.

## 1. Header

```yaml
subject: "Paul von Oberstein; discovery subject id: not looked up by this run"
state: "Oberstein@M01..M10-C10 (multi-state; death)"
continuity: "Tanaka Yoshiki's novels, Japanese text; M01–M10 and G01–G05"
source_boundary: "M01–M10, G01–G05 (Japanese). G05-INTERVIEW paratext, unused. No adaptation."
temporal_boundary: "M01-C05 / M01-C06 §Ⅱ (first meeting) to M10-C10"
basis: "F-S04, F-S06, F-S11, F-S13 (primary); F-S01 (Westerland); reconciliation rows R-061, R-076, R-079"
model_version: "LOGH-MACRP-01 draft 0.5 (U8 targeted source review fixes; drafts/LOGH_MACRP_01_U8_DISPOSITION_RECORD.md). Before U8: LOGH-MACRP-01 draft 0.4 (U5 targeted source review fixes; drafts/LOGH_MACRP_01_U5_DISPOSITION_RECORD.md). Before U5: LOGH-MACRP-01 draft 0.2 (targeted review fixes; drafts/LOGH_MACRP_01_REVIEW_DISPOSITION_RECORD.md)"
inspection_lanes: [TEXT]
excluded_evidence: "Adaptations; G05-INTERVIEW; concordance. 'Born blind' was not verified (LE-28)."
analyst_exposure: POST_REVEAL
```

## 2. States

The selectors are: his office (staff officer, Minister of Military Affairs); the regime's stability; whether power is concentrating around the sovereign; the presence of his dog.

| State | valid_from | valid_until | Change cause | What is true |
|---|---|---|---|---|
| OB1 entry | M01-C06 §Ⅱ | M02-C09 | ROLE | Stakes his life at the first meeting; shows his artificial eye; declares hatred of Rudolf and the dynasty; demands that Kircheis leave (M01-C06 §Ⅱ). Warns against a number two (M01-C10 §Ⅱ). Advises letting Westerland happen and recording it (A-02). Provokes Reinhard after Kircheis's death (M02-C09 §Ⅲ). |
| OB2 chief of staff | M03 | M05-C10 §Ⅲ | ROLE | 総参謀長 (M03-C02 §Ⅲ L177; M04-C06 §Ⅲ L197; M05-C10 §Ⅲ L261) [0.5: state split; the former single "minister" state began at M03 (U8 G2-F02)]. |
| OB3 minister | M05-C10 §Ⅳ (marshal and 軍務尚書, L453) | M10-C10 | ROLE | Dispersion and placement of concentrated power (OH-2). Hostage plan (M08-C05 §Ⅰ). The Lang instrument (M09). Detention plan, riot, admitted fault (M10-C05). Dies (M10-C10), leaving an order for his dog. |

No developmental change in disposition is attested. His changes are of office and situation only.

## 3. Stable dispositions

| Disposition | Recurrence | Confidence | Adverse |
|---|---|---|---|
| An aggregate-outcome calculus that counts himself among the costs | Westerland (A-02); the Lichtenlade frame-up; the Yang lure; the hostage policy; the Earth Church lure. Self-inclusion: M01-C06; M07-C01; M08-C05; M09-C06; M10-C10 (refuses surgery as waste) | HIGH (CANDIDATE_POLICY, F-S04 MECH-OB-1) | Whether his humanitarian clauses are operative motives or justifications is UNRESOLVED |
| Minimal affect display; no visible anger or hurt at insult. A response is given: an impersonal rebuttal (OH-5) [0.4: "no visible response" bounded (U5 G4-F02)] | M02-C09 (ignores Mittermeyer's disgust, "at least on the surface"); M10-C03; does not laugh (M06-C01). Bound (0.2): a cold sneer is shown once, at a flatterer, shared with Reuenthal (M05-C06 §Ⅴ) (Review B C09) | HIGH (F-S04 MECH-OB-3) | Possibly suppressed amusement (narrator hedge; F-S06 M6) |
| Dry definitional wit | 「私の犬にみえるのか」 (F-S06 O025); M04-C02 §Ⅳ | MODERATE | Against "humourless" (R-076) |
| Care for an old dog to the end | M03-C02; M04-C02 §Ⅳ; M10-C10 §Ⅲ (deathbed order about chicken for the dog) | HIGH (REPEATED_VOLUNTARY_CHOICE) | Buying the chicken himself is hearsay (via Müller, そうな) |

## 4. Values and appraisal

- **Stated rule** (direct speech): fewer total deaths and faster stability justify ugly means. The empire is not the sovereign's property (M02-C06; M10-C03).
- **Suspicion of concentrated power around the sovereign** (F-S04 MECH-OB-2). His targets: Kircheis as number two; Reuenthal and Mittermeyer (no further promotion); Streit; the Mariendorfs; Reuenthal as governor-general. His instrument: dispersion and placement, then elimination when triggered. Mittermeyer himself concedes that Oberstein lacks ambition (a counterweight to "everyone a rebel in reserve").
- **Does not share information** even with top commanders (M10-C05).

## 5. Decision rules

| Rule | Trigger | Behavior | Counterconditions | Errors | Status |
|---|---|---|---|---|---|
| OH-1 aggregate calculus | A policy choice with lives at stake | Chooses the lower total cost, including covert or base means; offers himself as cost: hostage (M08-C05), envoy into the rebel base (M09-C06), removable by the marshals (M07-C01) [0.5: bounded (U8 G2-F04): each self-offer is conditional, not a first choice: the envoy-hostage role only if there is no other candidate (M08-C05 §Ⅰ L151); removal if he is judged unfair (M07-C01 §Ⅰ L99); the envoy mission stated as a possibility, 「かもしれん」 (M09-C06 §Ⅱ L197)] | — | Discounts relational and symbolic costs (hatred, morale; "correct but unmoving", Ferner: "right and therefore hated"); relies on secrecy; misjudges a despised tool (Lang; Mecklinger's attribution) | CANDIDATE_POLICY |
| OH-2 disperse concentrated power | Power concentrating near the sovereign | Warns, disperses, places; eliminates when triggered | — | Feeds the admirals' hatred | CANDIDATE_POLICY |
| OH-3 provocation as a lever | The sovereign paralysed by grief; also a peer who opposes him in council | Provokes him (「こわいのですか、姉君が」, M02-C09 §Ⅲ). Praises him for blaming himself rather than Oberstein. Bound (0.2): the lever is not reserved for the sovereign; he provokes a peer in council (「いまにして良心に痛みをおぼえるか」, to Mittermeyer, M06-C08 §Ⅱ) and in the same scene admits his own carelessness (Review B C09) | — | — | OBSERVED (F-S13 O023: forces Reinhard toward Annerose) |
| OH-4 correction from the sovereign | A rebuke from Reinhard | Accepts it tersely; ignores peers' moral outrage (F-S04 §4.5) | — | — | CANDIDATE_POLICY |
| OH-5 insult versus obstruction | A peer's insult, sarcasm or accusation; or an act that breaches discipline | Insult draws no visible anger and no personal retaliation, but a calm, impersonal and often cutting rebuttal: to Reuenthal's sarcasm, 「卿らがそれをおこなえばよかろう」, then a counter in Reuenthal's own logic (M07-C01 §Ⅰ); to the admirals' accusation, 「噂にもとづいて批判されるとは心外だ」, then 「実績なき者の大言壮語を、戦略の基幹にすえるわけにはいかぬ」 and a tally of their defeats by Yang (M10-C03 §Ⅳ). He accepts being hated but not obstruction (「嫌われるのはかまわぬが、足をひっぱられるのはこまる」) and declines to move against a peer without evidence (M06-C08 §Ⅱ). A breach of discipline draws formal measures under command and law: the offender's confinement, transfer of his fleet's command, refusal of interviews; 「私は勅命と法によって、自他の行動を律するものだ」 (M10-C03 §Ⅳ; M10-C04 §Ⅱ) | — | — | OBSERVED (M07-C01 §Ⅰ; M06-C08 §Ⅱ; M10-C03 §Ⅳ; M10-C04 §Ⅱ) [0.4: added (U5 G4-F02)] |

## 6. Voice model (Japanese)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Reinhard | 私. Most audience lines have no first person and use high keigo (M06-C04 §Ⅰ L87; M09-C04 §Ⅲ L159; M10-C01 §Ⅲ L221). Not invariant: 小官 once to the Kaiser (M07-C01 §Ⅱ L193, attributed by context) and 臣 once in a formal offer (M08-C05 §Ⅰ L151) [0.5 (U8 G2-F03); finding erratum FE-16] | 閣下 (also 宰相閣下) until the coronation (M05-C10 §Ⅳ), 陛下 from then on [0.5: state condition added (U8 G2-F01)] | formal | M01-C06 §Ⅱ; M02-C09 §Ⅲ; M04-C06 §Ⅲ L199; M06-C04 §Ⅰ L87 |
| Reinhard to Oberstein | — | 卿 normally | — | F-S11 O013 |
| Peers | 私 | 卿 | formal, impersonal syntax | F-S11 |

His impersonal syntax has counterexamples: the dog lines and definitional wit (R-076).

**Would sound wrong if:**
- He laughs openly, or shows hurt at an insult.
- He answers a peer's insult with visible anger or personal retaliation. The attested answer is an impersonal rebuttal; formal measures follow a breach of discipline, not an insult (OH-5) [0.4 (U5 G4-F02)].
- He makes an emotional appeal from his own feeling. (He does use another's feeling as an instrumental lever: Kircheis 「天上で情けなく思うことでしょうな」, M02-C09 §Ⅲ.) [0.2: bounded (Review A F10, V31)]
- He justifies a policy by the sovereign's personal glory, against his stated rule.
- He discloses represented feeling. The text gives almost none after M01-C05.

## 7. Directed relationships

| Direction | Conditioning | Evidence |
|---|---|---|
| Oberstein → Reinhard | Serves the regime over the person's comfort; provokes when useful; accepts rebuke. When Reinhard withholds a plan, his represented thought is trust in his lord's competence (M05-C06 §Ⅳ) [0.2: added (Review B, B5)] | OH-1, OH-3, OH-4; M05-C06 §Ⅳ |
| Reinhard → Oberstein | Concedes his logic, resents the speaker; yet obeys a provocation in grief (F-S13 M01) | Reinhard model |
| Oberstein → Kircheis | Warns against him as number two (M01-C10 §Ⅱ) | OH-2 |
| Admirals → Oberstein | Reuenthal: open sarcasm and loss of control. Mittermeyer: dislike without obstruction (R-079). Müller argues with him for a comrade and yields to the mandate (M10-C03) | F-S04; F-S13 |
| Oberstein → Lang | Uses him as a despised tool; narrator and Oberstein share a suppressed humour at Lang's expense (F-S06 O027) | — |
| Oberstein → his dog | Care to the end; the deathbed order | §3 |

## 8. Domains

- **Household:** run by a butler couple (F-S04 §7). He dines in uniform at home (F-S06 §5). Wine with dinner as routine is UNKNOWN (an inference from the butler asking the brand).
- **His own tastes otherwise:** gaps. **Do not supply them.**

## 9. Counter-structure and abstention

- **"A cold schemer without scruple."** Countered by the dog, his self-inclusion among the costs, and the offer of the means to remove him (M07-C01). The rival reading, that these are instrumental performances, cannot be decided from the text.
- **"No feelings."** The narrator calls this a prejudice (M06-C04 §Ⅰ; LE-31).
- **"Humourless."** Narrowed to dry definitional wit plus a refusal to laugh (R-076).
- **"The hand behind every plot."** He constantly conceives and proposes schemes against the Emperor's enemies, but the narrator calls the belief that he was behind the danger to Yang in M08 prejudice or overestimation, and places him elsewhere, absorbed in other work (M08-C05 §Ⅲ L313–317). Judge his authorship event by event, and abstain where the text does not assign it [0.5: added (U8 G2-F05)].
- **Abstain on:** his interior after M01-C05; whether his death was a chosen substitution (the narrator leaves it explicitly open); any reaction to personal loss.

## 10. Known limits

| Limit | Kind | Evidence |
|---|---|---|
| Cannot make correct arguments persuasive | Evidence-backed | Reinhard (M02-C08 §Ⅱ); Ferner (M10-C03) |
| Does not share information | Evidence-backed | M10-C05 |
| Misjudged Lang's danger | SOURCE_ATTRIBUTED (Mecklinger) | F-S04 |
| Humor beyond dry wit; interior | Gap | — |

## 11. Reconciliation with the baseline

| Row | Baseline claim | Disposition |
|---|---|---|
| R-061 | Cost-accounting | NEW_EVIDENCE → REVISE: he counts himself among the costs |
| R-076 | Impersonal syntax; "no feelings" | NEW_COUNTEREXAMPLE → REVISE |
| R-079 | Mittermeyer–Oberstein enmity | NEW_COUNTEREXAMPLE → REVISE |
| LE-28, LE-31, LE-32, LE-35 | Locators (eyes; prejudice; dog, butler and wine; ten million) | Citations corrected |
