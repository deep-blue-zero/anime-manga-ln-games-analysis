---
title: "LOGH MACRP-01 directed relationship conditioning table (draft)"
artifact_id: "LOGH-MACRP-01-DIRECTED-RELATIONSHIP-TABLE"
artifact_type: macrp_reconstruction_model_draft
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
model_kind: relationship_table
---


# LOGH MACRP-01: directed relationship conditioning table

This is a working draft of the run's integrator (protocol Section 9.2). It gathers, dyad by dyad, the directed relationship rows of the 52 draft models in `models/`, so that each direction of a relationship can be read side by side. **It was assembled mechanically** from the models' relationship sections (section 7 of the full models; the relationship sections of the compact models): it adds no claim the models do not make, and each row keeps its model's own evidence pointer. It outranks neither the models, the frozen finding records nor the frozen release (Section 9.3).

**Revision 0.2 (after review).** Regenerated mechanically, with the same generator as draft 0.1, from the 0.2 models. Five rows differ from 0.1 (Yang → Cazellnu; both Reinhard → Hilda rows; Mittermeyer → Reinhard; Oberstein → Reinhard). The tested version is the table at commit `55e3b532`; see `LOGH_MACRP_01_REVIEW_DISPOSITION_RECORD.md`.

**Revision 0.3 (after the U4 review).** Regenerated mechanically, with the same generator, from the models after the U4 draft 0.3 fixes. Eleven rows differ from 0.2, all from compact models (Mittermeyer → Evangeline; Jessica → Yang; Yang → Jessica; Bagdash ↔ Boris Konev; Julian → Bagdash; Boris ↔ Ivan Konev; Boris → Julian; Boris ↔ Yang; Kesselring → Degsby; Kesselring → Dominique; Poplin → Mashengo, formerly "Poplin, Schönkopf → Mashengo"). Each carries its model's `[0.3: ...]` note. The full models are unchanged since 0.2. See `LOGH_MACRP_01_U4_DISPOSITION_RECORD.md`.

**Revision 0.4 (after the U5 targeted source review).** Regenerated mechanically, with the same generator, from the models after the U5 draft 0.4 fixes. Eight rows differ from 0.3 (Annerose → Reinhard; Reinhard → Annerose, from both the Annerose and the Reinhard model; Reinhard → Hilda; Mittermeyer → Evangeline; Kessler → Mecklinger; Trunicht → Reinhard; Littenheim / Braunschweig), and one row is new (Reinhard → Kessler), which joins the existing Kessler → Reinhard row in a Kessler ↔ Reinhard dyad. Each carries its model's `[0.4: ...]` note. See `LOGH_MACRP_01_U5_DISPOSITION_RECORD.md`.

**Revision 0.5 (after the U8 targeted source review).** Regenerated mechanically, with the same generator, from the models after the U8 draft 0.5 fixes. No row differs from 0.4: none of the 0.5 fixes changes a row the generator draws from. See `LOGH_MACRP_01_U8_DISPOSITION_RECORD.md`.

**Revision 0.6 (after the U11 coverage review).** Regenerated mechanically, with the same generator, from the models after the U11 draft 0.6 fixes. Twelve rows differ from 0.5 (Reinhard → Annerose; Hilda → Reinhard; Reinhard → Hilda; Kircheis → Reinhard; Reinhard → Kircheis, alive and dead; Oberstein → Lang; Oberstein → Reinhard; Reinhard → Oberstein; Kircheis → Oberstein; Reinhard → Yang; Kircheis → enemies). Eight rows are new: a Reinhard → Reuenthal row from the Reinhard model, beside the existing one from the Reuenthal model, and seven rows in new dyads (Oberstein → Annerose; Oberstein → Ferner; Hilda → Kircheis; Hilda → Oberstein; Hilda → Reuenthal; Reinhard → his father; Kircheis → Yang and Julian). No row is removed. Each changed or new row carries its model's `[0.6 ...]` note. See `LOGH_MACRP_01_U11_DISPOSITION_RECORD.md`.

**Tranche 18.** The two Mittermeyer → Evangeline rows follow their models' tranche 18 change (`[T18: ...]`); no other row changes and no row is added (`../tests/LOGH_MACRP_01_T18_CORRECTION_RECORD.md`, Section 5).

**Revision 0.7 (U13).** Mechanically regenerated from the five reviewed drafts and 47 unchanged ones. Only rows drawn from the Yang, Attenborough, Mittermeyer and Poplin drafts change. The separate Evangeline and Hilda drafts retain their earlier wording. See the [U13 source dispositions](LOGH_MACRP_01_U13_DISPOSITION_RECORD.md).

**How to read it.** Each block is one dyad. Rows are directed (A → B is how A behaves toward B; ↔ is a mutual pattern; A / B is a comparison the model draws). "Source" names the model the row comes from. Where two models describe the same direction, both rows are kept: agreement between them is not independent corroboration (both derive from the same frozen findings), and a difference between them is a review item.

**Priority dyads.** Dyads are ordered by how many models describe them, so the most cross-referenced relationships come first. The prioritized dyads of the declared scope (Reinhard ↔ Kircheis, Reinhard ↔ Annerose, Reinhard ↔ Hilda, Reinhard ↔ Yang, Yang ↔ Julian, Yang ↔ Frederica, Mittermeyer ↔ Reuenthal, Schönkopf ↔ Karin) are all present; most appear in the first blocks, and Reinhard ↔ Yang, which only two models describe from each side, appears later.

## Cross-cast relationship mechanisms (F-S13 §4)

These patterns recur across dyads. The relationship specialist (S13) stated them; the status is its own.

| ID | Pattern | Status in F-S13 |
|---|---|---|
| S13-M03 | Withdrawal into formal address as protest: the injured party complies while switching to the formal register (Kircheis, Julian) | cross-cast pattern |
| S13-M04 | Wound disclosure to an outsider (Reinhard to Yang; Reuenthal to Elfriede) | observed |
| S13-M05 | The dead as interlocutors who regulate conduct (Reinhard–Kircheis; Mittermeyer–Reuenthal; Frederica–Yang) | observed |
| S13-M06 | Grief as anger at the lost or the messenger (Reinhard, Poplin); counter: Mittermeyer silent and tender at the death itself | CANDIDATE_POLICY for Reinhard and Poplin |
| S13-M07 | Protective non-involvement (Yang; also Reuenthal, Kircheis) | observed |
| S13-M08 | Yang's deflection of care and praise, and the people who override it (Cazellnu) | observed |
| S13-M12 | Third-party brokerage: direct A → B repair in this cast often needs a broker (Frederica, Hilda, Annerose, Poplin, Mrs Cazellnu, Oberstein) | OBSERVED pattern |

## Dyads


### Karin ↔ Schönkopf

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Schönkopf → Karin | Formal, then teasing, then 「カリン」; deflection escalates conflict; the toast to "the tomboy" in her absence (narrator refuses to decide sincerity) | F-S13 O064 | MODEL_SCHONKOPF |
| Karin → Schönkopf | Formal keigo like a prepared text; third-person naming and あいつ; お父さん only after his death | F-S12 O180 | MODEL_SCHONKOPF |
| Karin → Schönkopf | Relational demand under hostility, not indifference; kinship address only after his death | F-S08 O048; F-S12 O180 | COMPACT_KARIN |
| Schönkopf → Karin | Parries; looks away first; a toast to "the tomboy" in her absence (sincere or pretext: the narrator leaves it open) | F-S13 O064; F-S09 §6 | COMPACT_KARIN |

### Annerose ↔ Kircheis

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Annerose → Kircheis | Delegates; entrusts; her love is UNRESOLVED | Section 4 | MODEL_ANNEROSE |
| Kircheis → Annerose | Non-demanding love; refuses favors that would cost her; she entrusts Reinhard to him (narrator: she said this to only two people, Kircheis and Hilda; M09-C09 §Ⅴ) | G05-DISHONOR; G03-C05 §Ⅰ; M01-C03 §Ⅲ | MODEL_KIRCHEIS |
| Annerose → Kircheis | Delegates the watching and scolding of Reinhard to him (F-S01 MECH-A1; M01-C03 §Ⅲ; F-S13 O008). Whether she loved him is not stated (UNRESOLVED; M04-C01 §Ⅱ) | — | MODEL_KIRCHEIS |

### Annerose ↔ Reinhard

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Annerose → Reinhard | A1: soft question or brief admonition, delegated watching [0.4 (U5 G1-F05)]. A2: distance with terms. A3: hands him to Hilda; nurses him at the end | AN-1 to AN-3; M10-C10 §Ⅱ | MODEL_ANNEROSE |
| Reinhard → Annerose | Accepts a light correction (「はい、わかっています」, G01-C03 §Ⅴ). Where his course is at stake he argues or shifts the point rather than simply accepting (G01-C06 §Ⅱ; G01-C05 §Ⅴ; G05-GOLDEN) [0.4: corrected; the locator was G01-C03 §Ⅱ (U5 G1-F05)]. Honest toward her through evasion rather than falsehood (G01-C05 §Ⅴ). Never visits her himself when he wants something (F-S13 §7) | Reinhard model RH-7 | MODEL_ANNEROSE |
| Reinhard → Annerose | 姉上 and polite forms. He will not lie to her, and evades instead (one exception: Section 3, disposition 3 [0.6 (U11 R1-F06)]). Her request or light admonition is accepted without argument (F-S01 O017); where his course is at stake he argues or shifts the point (G01-C06 §Ⅱ; G01-C05 §Ⅴ) [0.4: bounded for consistency with the Annerose model (U5 G1-F05)]. He does not visit her himself when he wants something from her, and cannot ask what she wrote to Kircheis (M02-C08 §Ⅱ). Her letter urging him to consult Kircheis produced jealousy, not compliance. | — | MODEL_REINHARD |

### Bittenfeld ↔ Müller

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bittenfeld → Müller | Warns him he may be overheard; greets him by asking if he brought a club for Oberstein | F-S06 O031 | MODEL_BITTENFELD |
| Müller → Bittenfeld | Visits him in detention; redirects half-jokingly; ignores the wall-kick; persuades him | F-S06 O042; M10-C04 | MODEL_MULLER |
| Bittenfeld → Müller | Warns him he may be overheard, for his sake | F-S05 O077 | MODEL_MULLER |

### Braunschweig ↔ Littenheim

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Braunschweig ↔ Littenheim | rivalry that drives his choices. | — | COMPACT_BRAUNSCHWEIG |
| Braunschweig / Littenheim | neither is a calculating actor; their errors are of status (Braunschweig) and panic (Littenheim) (F-S10 §4). | — | COMPACT_BRAUNSCHWEIG |
| Littenheim / Braunschweig | both are driven by their rivalry, usually 犬猿の仲 (G01-C02 §Ⅲ). From the enthronement an alliance bound by hatred of the new regime lies over it (M01-C10 §Ⅱ; M02-C02 §Ⅱ), which Hilda judges temporary (M02-C02 §Ⅲ); the narrator later calls him Braunschweig's former competitor (かつての競争者, M02-C08 §Ⅱ) [0.4: alliance added (U5 G4-F06)]. Braunschweig's errors are of status and face; Littenheim's are of panic (F-S10 §4). | — | COMPACT_LITTENHEIM |

### Bucock ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bucock → Yang | Defends him alone; confidant on the coup; meets him in a park over fish and chips and milk tea (grumbling about the hiding place); sends a message not to avenge him | F-S09 O056; F-S13 O060 | MODEL_BUCOCK |
| Yang → Bucock | Does not thank him, knowing he would scoff; shares the coup analysis with him only; keeps him out of the escape on a prediction the narrator calls wholly wrong; scalds his hand at the news of his death | F-S13 O060; F-S02 O030 | MODEL_BUCOCK |
| Yang → Bucock | Confidant (M02-C03 §Ⅰ); kept out of the escape on a wrong prediction (M07-C04 §Ⅲ) | F-S13 O060 | MODEL_YANG |

### Cazellnu ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Cazellnu → Yang | Senior friend; pierces his deflection; recruits Julian as Yang's "taster"; joins him at the cost of his post | CZH-4; F-S13 O056 | MODEL_CAZELLNU |
| Yang → Cazellnu | Counters with shared history ("you saddled me with Julian"); admits he skipped supper too (F-S13 O048); in private he takes a junior's speech toward him (narrator: 後輩としての言葉遣い), です/ます with 先輩, e.g. 「純真な少年をへんに洗脳しないでくださいよ、先輩」 (M03-C03 §Ⅱ). [0.2: corrected; 0.1 said "plain style to him in private", which transposed Cazellnu's own plain register onto Yang (Review B C01)] | M03-C03 §Ⅱ | MODEL_CAZELLNU |
| Yang → Cazellnu | 先輩 with polite forms; Cazellnu refuses the joke (M03-C03 §Ⅱ); brandy and 3D chess after dinner (REPEATED, F-S09) | — | MODEL_YANG |

### Evangeline ↔ Mittermeyer

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Mittermeyer → Evangeline | Devotion; values her cooking (EXPLICIT); assumes her consent to taking in Felix [T18 single episode, 0.6 U13 MM] | F-S06 O005, O011; MH-5 | MODEL_MITTERMEYER |
| Evangeline → Mittermeyer | Restrains, teases and decides (F-S06 §6). Calls his fairness a virtue even for someone outside politics. Leaves aptitude open [0.6 U13 MM] | M10-C01 §Ⅰ L55–63, A-10 as qualified | MODEL_MITTERMEYER |
| Mittermeyer → Evangeline | decisive in battle, hesitant and inarticulate with her when the stakes are intimate: the proposal (M03-C02 §Ⅳ) and bringing Felix home (M09-C09 §Ⅳ); otherwise he speaks to her freely (M10-C01 §Ⅲ) (F-S04 O006) [0.4: condition restored (U5 G3-F07)]. In one attested episode he assumes her consent out of trust [T18: replaces "characteristic error" and the 0.3 note; see the mechanism bound]. She is the one person he consults on a political question (F-S13 O040). | — | COMPACT_EVANGELINE |

### Frederica ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Frederica → Yang | F1: precise support and advocacy. F2: regulator; refuses his apologies (M06-C07 §Ⅳ). F3: duty to his legacy | FR-1 to FR-5 | MODEL_FREDERICA |
| Yang → Frederica | Inarticulate in intimacy; apologies concentrated on her; thinks it would be wrong toward her to die (A-15) | Yang model | MODEL_FREDERICA |
| Yang → Frederica | Inarticulate in intimacy; apologies concentrated on her (refused after marriage, M06-C07 §Ⅳ); keeps her on after her father's coup (A-05) | F-S12 M5, M6 | MODEL_YANG |

### Hilda ↔ Kümmel

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Hilda → Kümmel | Indulgence from pity; reads him exactly during the hostage crisis; at the end can say only "you're a fool" (M06-C01 §Ⅰ–Ⅳ) | F-S13 O046 | MODEL_HILDA |
| Kümmel → Hilda | Did not want her involved; one smile | M06-C01 | COMPACT_KUMMEL |
| Hilda → Kümmel | Kinship and pity suspend her usual judgment; reads him exactly; at the end can say only "you're a fool" | F-S13 O046 | COMPACT_KUMMEL |

### Hilda ↔ Reinhard

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Hilda → Reinhard | H1: strategic binding. H2: calibrated counsel and initiative for his life. H3: uncertain about her feelings, 「わからないわ」; respects him; reads his proposal as duty (M09-C02 §Ⅳ) [0.6 (U11 R4-F04): the narrator gives his motive at the time as responsibility for the night, and refusal to become like the dissolute Goldenbaum emperors (M09-C02 §Ⅴ L451), which supports the duty-and-responsibility half of her reading (M09-C02 §Ⅳ L391); whether he loved her is UNRESOLVED] | HL-1, HL-2 | MODEL_HILDA |
| Reinhard → Hilda | Hears her, often does not comply where his pride or Yang is engaged, acknowledges her later (R-007); adopts her concrete proposals on the Reuenthal child (「……わかった、フロイラインにまかせる」, M07-C09 §Ⅴ) and on negotiation (M10-C04 §Ⅰ) [0.4 (U5 G1-F09)]; but her concrete reasons stop his relief of Lennenkamp (M05-C06 §Ⅲ), and with Reuenthal and Mittermeyer she halts his campaign against Iserlohn, the narrator calling the halt temporary (M07-C07 §Ⅳ) [0.2: Review B C03]. Sarcasm, then apology, without changing course (M07-C06 §Ⅰ); at M07-C07 §Ⅳ barbs and a scornful laugh end instead in a concession with weakened tone (Review B C05). Rebuffs her on Annerose (M07-C09 §Ⅴ). Rounds on her in grief (M08-C07 §Ⅰ). Asks her not to leave him alone (M09-C02 §Ⅲ). Does not notice her reactions (M08-C07 §Ⅰ) | Reinhard model | MODEL_HILDA |
| Reinhard → Hilda | Hears her and often does not comply on Yang or war (M05-C06 §Ⅴ; M07-C06 §Ⅰ), but complies in bounded form when her reasons are concrete or joined by others (M05-C06 §Ⅲ, Lennenkamp's relief stopped; M07-C07 §Ⅳ, the Iserlohn campaign halted with Reuenthal and Mittermeyer, the narrator calling the halt temporary) [0.2: Review B C03] [0.6 (U11 R2-F01): or when her advice keeps his dignity or defers rather than renounces his aim (M07-C06 §Ⅴ L381–385; M07-C07 §Ⅰ L59–71); joint advice not to fight or not to lead in person failed (RH-6)]. Praises her on administration (M07-C03 §Ⅰ). Rebuffs her on Annerose (M07-C09 §Ⅴ). Apologizes to her (M07-C06 §Ⅰ; M10-C01 §Ⅴ). Does not press her for an answer to his proposal, though as an autocrat he could (M09-C04 §Ⅰ, §Ⅲ). Even late he sees her more as an adviser than as "the one woman" (narrator, M09-C09 §Ⅱ). | — | MODEL_REINHARD |

### Julian ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Julian → Yang | Personal loyalty; caretaking (drink less, eat vegetables; F-S13 O049); protective vigilance; one insult, regretted (F-S13 O051) | JH-1 to JH-5 | MODEL_JULIAN |
| Yang → Julian | Parental; shares the anti-authoritarian check aloud only with him; protective withholding; never shouts. Can teach by explaining an adversary's options. After the withdrawal he helped induce, he speaks of the bereaved and turns wry in answer to Julian. On another occasion he concedes an unfair deflection and admits poor odds [0.3 U13 Y] | YH-1, YH-4, YH-5. F-S12 O008. M05-C06 §Ⅱ L141–163, M05-C07 §Ⅰ L91–119 | MODEL_YANG |
| Julian → Yang | Personal loyalty, not institutional ("I obey Yang alone", M05-C09 §Ⅳ); care through dose and vessel of drink (F-S03 M-J1) | Julian model (planned) | MODEL_YANG |

### Kesselring ↔ Rubinsky

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Rubinsky → Kesselring | Paternity acknowledged; surveillance as the narrated reason for his appointment; calibrated disclosure; pre-empts his betrayal; "you resembled my bad points too much" | RUH-3; R-125, R-126 | MODEL_RUBINSKY |
| Kesselring → Rubinsky | Contest appetite and father-directed affect override calculation (MECH-S10-06); draws a blaster | F-S10 | MODEL_RUBINSKY |
| Kesselring → Rubinsky | need for acknowledgement, resentment, contempt; the trigger for the eruption is his given name with paternal お前 (W27). | — | COMPACT_KESSELRING |

### Kircheis ↔ Reinhard

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kircheis → Reinhard | Loyal, candid in private, braking by graded steps [0.6 (U11 R3-F11): he sometimes only offers material for Reinhard's thinking where a firm assertion is not needed (G05-MORNING L291). His agreement is sometimes grounded in his own belief (G03-C07 §Ⅳ L329); elsewhere the text records assent without its ground (G05-MORNING L649–653)]; defers to rank under the new rule; trusts the bond beyond what the structure warrants | KH-1, KH-4, KH-5 | MODEL_KIRCHEIS |
| Reinhard → Kircheis (alive) | **Accepts correction when it is about staff matters** (M01-C09 §Ⅱ: enforces 「閣下はよせ」, takes Kircheis's advice on Bittenfeld). **Fails when it concerns his own complicity**: he admits the fact, asserts rank, and cannot apologize. He knows an apology would suffice (M02-C08 §Ⅰ). The No. 2 question publicly withdraws Kircheis's privilege of carrying a weapon (M02-C08 §Ⅱ; M02-C09 §Ⅰ). [0.6 (U11 R1-F03): small slights from Kircheis in R1–R2 (teasing, being outgrown, an unsatisfying answer) bring a petulant complaint or mock protest, the narrator's わがまま (G03-C05 §Ⅱ L157–159; M01-C01 §Ⅰ L37–39).] | — | MODEL_REINHARD |
| Reinhard → Kircheis (dead) | A regulator. The pendant is fingered at punitive impulses and doubts [0.6 (U11 R2-F11): and also before a protective decision (M06-C04 §Ⅰ L117), while restraining his urge to attack (M07-C01 §Ⅱ L225–229), at the thought of a fine death (M07-C06 §Ⅴ L417) and under a lethal threat (M06-C01 §Ⅲ L289). He will not show or give up the pendant, even at mortal risk and against his officers' pleas (M06-C01 §Ⅳ L349–371)]. He answers Kircheis in the おれ/お前 register (M08-C05 §Ⅰ). His son's name is given in gratitude, not atonement, per the narrator (M10-C06 §Ⅴ). | — | MODEL_REINHARD |

### Lang ↔ Oberstein

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Lang → Oberstein | Servility; seeks his help; refused | LAH-2 | MODEL_LANG |
| Oberstein → Lang | Uses him as a tool he never respected, hence never suspected (Mecklinger, SOURCE_ATTRIBUTED); alone perceives him as Rubinsky's instrument (M09-C04 §Ⅱ); "I doubt you are hated more than I am" (M09-C06 §Ⅱ; narrator: no irony) | F-S04 O036 | MODEL_LANG |
| Oberstein → Lang | Uses him as a despised tool; narrator and Oberstein share a suppressed humour at Lang's expense (F-S06 O027) [0.6 (U11 R5-F11): the humour is a narrator's litotes: it cannot be said that he was not suppressing a poor sense of humour (M04-C06 §Ⅳ L291). He warns Lang against false accusation out of private spite (M07-C09 §Ⅲ L235)] | M04-C06 §Ⅳ; M07-C09 §Ⅲ | MODEL_OBERSTEIN |

### Mittermeyer ↔ Reinhard

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Mittermeyer → Reinhard | Instant uptake of correction; loyalty pledged "whatever the emperor does". Correction and care also run from him to Reinhard: he backs Reuenthal in dissuading the Emperor from leading against Iserlohn, and the narrator says he worries over Reinhard's recurrent fevers (M07-C07 §Ⅳ) [0.2: added (Review B C23)] | MH-3; M09-C09 §Ⅳ; M07-C07 §Ⅳ | MODEL_MITTERMEYER |
| Reinhard → Mittermeyer | Tolerates his protocol breach (M07-C09); late warmth (R-020) | — | MODEL_MITTERMEYER |
| Reinhard → Mittermeyer | Rank-mediated until a late personal warmth: hosting the couple (M09-C02 §Ⅰ), teasing him about Reuenthal's love life (M09-C03 §Ⅱ), and the private order not to die, "only you and I are left" (M09-C09 §Ⅳ). | — | MODEL_REINHARD |

### Mittermeyer ↔ Reuenthal

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Mittermeyer → Reuenthal | Partisan loyalty under a duty ceiling: discretion at his own cost, protocol breach, arguments he would never use for himself (F-S13 O029, O035); blunt rebuke when Reuenthal talks toward disloyalty | MH-2, MH-4 | MODEL_MITTERMEYER |
| Reuenthal → Mittermeyer | Armour off with him alone (narrator, M09-C07 §Ⅱ); refuses to let him pay; entrusts his son; last words | Reuenthal model | MODEL_MITTERMEYER |
| Reuenthal → Mittermeyer | Armour off; refuses to let him pay; entrusts his son; last words | RVH-5; M09-C08 §Ⅴ | MODEL_REUENTHAL |

### Oberstein ↔ Reinhard

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Oberstein → Reinhard | Serves the regime over the person's comfort; provokes when useful; accepts rebuke. When Reinhard withholds a plan, his represented thought is trust in his lord's competence (M05-C06 §Ⅳ) [0.2: added (Review B, B5)]. [0.6 (U11 R5-F04): what he thought of Reinhard as a ruler he never says. Readings, each with its viewpoint: Hilda surmises that Reinhard is his instrument (M03-C09 §Ⅳ L327); the narrator asks whether he and Reuenthal entrust different ideals to Reinhard (ではないか, M08-C01 §Ⅲ L179)] | OH-1, OH-3, OH-4; M05-C06 §Ⅳ | MODEL_OBERSTEIN |
| Reinhard → Oberstein | Concedes his logic, resents the speaker; yet obeys a provocation in grief (F-S13 M01) | Reinhard model | MODEL_OBERSTEIN |
| Reinhard → Oberstein | Concedes his logic and resents the speaker (F-S13 S13-M01). Obeys a provocation in grief (F-S13 O023). [0.6 (U11 R1-F09, R2-F13): one mode among several. He rejects flatly, by appeal to a decision already made, advice touching Kircheis's standing; the narrator says he values Oberstein's schemes but does not count him a friend, and dislikes slander of his 分身 (M01-C10 §Ⅱ L181–185). He overrides him on protecting the innocent (M06-C04 §Ⅰ L113–129) and on his own security (M09-C04 §Ⅲ L147–161), and sets aside his mild objection to leading in person (M10-C07 §Ⅰ L85). He concedes on an appointment (M06-C08 §Ⅲ L263) and shelves Yang's recruitment on his argument (M07-C01 §Ⅱ L179–211); resentment of the speaker is not shown in those windows.] | — | MODEL_REINHARD |

### Reinhard ↔ Reuenthal

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Reinhard → Reuenthal | [0.6: row added (U11 R2-F06)] Trust and defence: he angrily rejects the rumour of Reuenthal's treason and refuses an escort for his visit (M09-C04 §Ⅲ L147–161), and meets a suggestion of betrayal with cold anger before reasoning it through (M09-C05 §Ⅱ L155–167). He is affronted by Reuenthal's charges against his rule (M09-C06 §Ⅳ L419–423). Mercy only if Reuenthal bows: he refuses Müller's plea (M09-C07 §Ⅰ L45–59, L71). The narrator calls his feelings complex, tangled with a sense of betrayal (L65); in soliloquy he doubts that killing him will bring peace (L67–69). Whether he himself wanted to fight Reuenthal the narrator raises and leaves as conjecture (M09-C09 §Ⅱ L73–77). | — | MODEL_REINHARD |
| Reuenthal → Reinhard | Loyalty conditional on brilliance (F-S13 O028); the located seed; a recurring fear of his own opening | RVH-2 | MODEL_REUENTHAL |
| Reinhard → Reuenthal | Leniency in M07-C09: shared history, or strategic need for his top commander? UNRESOLVED (F-S13 §6). Restores his marshal's rank on hearing of his death (M09-C09 §Ⅱ) | — | MODEL_REUENTHAL |

### Reuenthal ↔ Trunicht

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Reuenthal → Trunicht | Kills him (A-18) | — | MODEL_REUENTHAL |
| Trunicht → Reuenthal | Servile then poisonous; jokes; misreads the dying man's intent | O019, O020 | MODEL_TRUNICHT |
| Reuenthal → Trunicht | "A merchant of rare kind"; kills him for smearing the Emperor's dignity, not for offences against democracy (A-18; R-121) | Reuenthal model | MODEL_TRUNICHT |

### Schönkopf ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Schönkopf → Yang | Tested, then chosen; licensed candour in honorific form; covert protection; compliance on the political question | SKH-1, SKH-2 | MODEL_SCHONKOPF |
| Yang → Schönkopf | Protects him from his own seditious talk rather than disciplining him (F-S13 O058); suspects his insolence is a sizing-up device | F-S07 O004 | MODEL_SCHONKOPF |
| Yang → Schönkopf | Protective containment (A-06) | — | MODEL_YANG |

### Trunicht ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Trunicht → Yang | A stage asset to manage; co-optation preferred; "small moves" (Julian's promotion, reported); blames him for the Artemis Necklace | O008, O009, O014 | MODEL_TRUNICHT |
| Yang → Trunicht | Bodily aversion: switches off the TV; blurts "that bastard Trunicht"; a fear he never felt facing fleets; scrubs his hands with disinfectant | F-S13 O062 | MODEL_TRUNICHT |
| Yang → Trunicht | Bodily aversion (disinfectant, M02-C09 §Ⅳ–Ⅴ); silence face to face; his rare verbal lapse | F-S13 O062; F-S12 O023 | MODEL_YANG |

### Annerose ↔ Hilda

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Annerose → Hilda | Reciprocal first-name agreement (M04-C01 §Ⅱ); thanks her for loving her brother (M09-C09 §Ⅴ); "the past with me, the future with you and the child" (M10-C03 §Ⅱ) | F-S11 O023; F-S01 O069 | MODEL_ANNEROSE |
| Hilda → Annerose | Envoy; recipient-specific method (HL-3); first-name agreement; is entrusted with Reinhard | M04-C01 §Ⅱ; M09-C09 §Ⅴ; M10-C03 §Ⅱ | MODEL_HILDA |

### Attenborough ↔ Poplin

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Attenborough → Poplin | Ultimatum; sulks over the "over-30s" slight, as a joke | F-S09 O037, O039 | MODEL_ATTENBOROUGH |
| Attenborough → Poplin | Suspends irony to impose discipline | F-S09 §8 | COMPACT_POPLIN |

### Attenborough ↔ Schönkopf

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Attenborough ↔ Schönkopf | Parallel inference; "but you stirred it up"; keeps Karin's existence secret even from him | F-S07 O013, O016; F-S09 O036 | MODEL_ATTENBOROUGH |
| Schönkopf ↔ Attenborough | Parallel inference in M06 ("well done"); Attenborough: "but you stirred it up" | F-S07 O013, O016 | MODEL_SCHONKOPF |

### Bittenfeld ↔ Fahrenheit

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bittenfeld → Fahrenheit | Consults him | BIH-6 | MODEL_BITTENFELD |
| Bittenfeld → Fahrenheit | consults him; Fahrenheit thinks his ruse theory more hope than prediction. | — | COMPACT_FAHRENHEIT |

### Bittenfeld ↔ Mecklinger

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bittenfeld → Mecklinger | Counterfactual blame; insult (えせ詩人); Mecklinger's authority appeal escalates him | F-S05 §4 | MODEL_BITTENFELD |
| Mecklinger ↔ Bittenfeld | opposite choices under the same decision type; his authority appeal escalates Bittenfeld; Bittenfeld calls him えせ詩人 (F-S05 §4). | — | COMPACT_MECKLINGER |

### Bittenfeld ↔ Wahlen

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bittenfeld → Wahlen | Rebukes his consideration toward Mittermeyer; quarrel at the vigil, ended by Eisenach dousing both | F-S06 O034; F-S05 O094 | MODEL_BITTENFELD |
| Wahlen → Bittenfeld | works to free him; calls his staff "too good for him"; quarrel at the vigil, ended by Eisenach. | — | COMPACT_WAHLEN |

### Cazellnu ↔ Merkatz

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Cazellnu → Merkatz | Asks for weapons, apologizes; lends him command | CZ1 | MODEL_CAZELLNU |
| Merkatz → Cazellnu | Outranks him but defers; executes his holding policy | M03-C07 | MODEL_MERKATZ |

### Cazellnu ↔ Schönkopf

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Cazellnu ↔ Schönkopf | Co-design the succession; differ on exclusion; Schönkopf keeps him home by mock vote | F-S07 O042, O043 | MODEL_CAZELLNU |
| Schönkopf ↔ Cazellnu | Co-designs the succession; procedural disagreement on exclusion; keeps Cazellnu home by mock vote | F-S07 O018, O019 | MODEL_SCHONKOPF |

### Dominique ↔ Rubinsky

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Rubinsky → Dominique | Needles her; tolerates her schemes when they serve him; proposes a child; later suspects her | O038, O039, O041 | MODEL_RUBINSKY |
| Dominique ↔ Rubinsky | Long association from youth; sarcasm; moral criticism; refuses his child; a trace of pity (narrator: かもしれない) | DO1–DO4 | COMPACT_DOMINIQUE |

### Fahrenheit ↔ Merkatz

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Fahrenheit → Merkatz | Contrast at the same order: Fahrenheit refuses openly, Merkatz silently obeys; later judges Merkatz's character correctly | F-S05 §4 | MODEL_MERKATZ |
| Fahrenheit / Merkatz | the same order; Fahrenheit refuses openly, Merkatz silently obeys (grounded also in Merkatz's coerced position) (F-S05 §4). | — | COMPACT_FAHRENHEIT |

### Fischer ↔ Murai

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Fischer / Murai / Patrichev | Fischer decides rarely and decisively; Murai questions, then executes; Patrichev speaks impulsively (F-S08 O031). | — | COMPACT_FISCHER |
| Murai ↔ Fischer, Patrichev | speaks for the three; polices Patrichev's commitment; accepts the elder's decision. Their loss leaves him tired and lonely. | — | COMPACT_MURAI |

### Frederica ↔ Julian

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Frederica → Julian | Reads him; is told of the death by him after Mrs Cazellnu insists (F-S13 O055); co-leader | — | MODEL_FREDERICA |
| Julian → Frederica | Misreads her choice in advance (M08-C06 §Ⅴ); cannot answer her confession; consults her on Mrs Cazellnu's prompting (A-17) | F-S02 O049; F-S13 O055 | MODEL_JULIAN |

### Hilda ↔ Mittermeyer

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Hilda → Mittermeyer | Picks him by intuition (M05-C09 §Ⅱ); brokers between him and Evangeline (F-S13 M12); teases him with わ (M09-C09 §Ⅳ) | — | MODEL_HILDA |
| Mittermeyer → Hilda | A "testing" question that is a mild meanness (M05-C09 §Ⅰ); sincere praise, bowing (A-07) | — | MODEL_MITTERMEYER |

### Jessica ↔ Trunicht

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Trunicht → Jessica | Praise, then procedural removal | O003 | MODEL_TRUNICHT |
| Jessica → Trunicht | public interrogation. | — | COMPACT_JESSICA |

### Julian ↔ Karin

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Julian → Karin | Cannot "take" her provocation; retaliates, then regrets | F-S13 O067; F-S03 O046 | MODEL_JULIAN |
| Karin ↔ Julian | His tact fails with her alone; address shift marks development; she becomes a tonic for him | F-S13 O067 | COMPACT_KARIN |

### Karin ↔ Poplin

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Poplin → Karin | Strict mentor; broker with Schönkopf | F-S13 O065 | COMPACT_KARIN |
| Poplin → Karin | Flight instructor who encourages her (M-04) [0.2 U13 PO]. No flirting in the cited encounters. Broker with Schönkopf | F-S09 §6; F-S13 O065, M12 | COMPACT_POPLIN |

### Kempf ↔ Müller

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Müller → Kempf | Objects with courage, suspects glory-hoarding, obeys; receives Kempf's dying apology | F-S05 O005–O009 | MODEL_MULLER |
| Kempf → Müller | sidelining, disbelief, blame; partial acceptance of his objection; a dying apology (F-S05 O005–O009). | — | COMPACT_KEMPF |

### Kessler ↔ Lang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kessler → Lang | Open contempt before any formal clash (M06-C08 §Ⅱ); a flash of wanting to spit at him (M09-C06); yet legal consistency and humane procedure in custody | F-S05 O044, O046–O048 | MODEL_KESSLER |
| Kessler → Lang | Contempt; legal consistency in custody; reflects that as a family man Lang was saner than Reinhard or Reuenthal | Kessler model | MODEL_LANG |

### Kessler ↔ Lutz

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kessler → Lutz | Receives the Boltec problem Lutz hands him; the report later exposes Lang (M08-C08 §Ⅱ → M09-C06 §Ⅳ) | F-S05 O035 | MODEL_KESSLER |
| Lutz → Kessler | hands him the Boltec problem. | — | COMPACT_LUTZ |

### Kessler ↔ Mecklinger

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kessler → Mecklinger | Teases him as a collector; confides his unease about the capital's security to him as a peer (M07-C09 §Ⅳ) [0.4 (U5 G2-F07)] | F-S11 O042 | MODEL_KESSLER |
| Kessler → Mecklinger | teases him as a collector; he answers earnestly (F-S11 O042). | — | COMPACT_MECKLINGER |

### Kessler ↔ Reinhard

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kessler → Reinhard | Discretion; conceals what he may perceive; understands the "weapon vs wielder" analogy within seconds (M06-C01 §Ⅴ) | KE2 | MODEL_KESSLER |
| Reinhard → Kessler | Interest and goodwill from their first meeting, when Kessler, sent by others, warns him off (G03-C07 §Ⅰ). Appoints him commander of the military police and of the capital's defence (M03-C09 §Ⅲ). The narrator calls him the MP chief 「皇帝の信任あつい」 (M10-C06 §Ⅱ). What Kessler himself perceives of Reinhard's conduct stays unconfirmed (Kessler model, KE2) [0.4: row added (U5 G2-F04)] | — | MODEL_REINHARD |

### Kessler ↔ Trunicht

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kessler → Trunicht | Curt; discards the informer once used (M06-C01 §Ⅳ) | F-S05 O043 | MODEL_KESSLER |
| Kessler → Trunicht | "A political thief"; curt; discards the informer once used | F-S05 O043 | MODEL_TRUNICHT |

### Kircheis ↔ Oberstein

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kircheis → Oberstein | Does not guard against him (M01-C10 §Ⅱ) [0.6 (U11 R3-F06): beyond what is necessary, by deliberate choice: aware of Oberstein's cold gaze, he judges that his ties to Reinhard and Annerose cannot be broken and that he has nothing to hide (M01-C10 §Ⅱ L203). At their first meeting he suspects a trap and calls Oberstein 「どうも得体の知れない人」 (M01-C03 §Ⅱ L331, L367)]; antagonism is not staged as his initiative | F-S01 O032 | MODEL_KIRCHEIS |
| Oberstein → Kircheis | Warns against him as number two (M01-C10 §Ⅱ) | OH-2 | MODEL_OBERSTEIN |

### Lang ↔ Rubinsky

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Lang → Rubinsky | Arrogance, then drawn in by the photograph; steered | LAH-4 | MODEL_LANG |
| Rubinsky → Lang | Performed servility; leverage; "shows him a mirror that makes him larger"; steers him | RUH-4; F-S05 O058 | MODEL_RUBINSKY |

### Lutz ↔ Wahlen

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Lutz / Wahlen | see the Wahlen model. | — | COMPACT_LUTZ |
| Wahlen / Lutz | similar orthodox professionals beaten by being reasonable. Wahlen initiates offensives; Lutz waits for and authenticates orders. Wahlen rebukes and interposes physically; Lutz mediates verbally by hierarchy (F-S05 §4). | — | COMPACT_WAHLEN |

### Mittermeyer ↔ Müller

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Mittermeyer → Müller | Restrains him (M10-C08). The restrainer role is relational, not fixed (R-064) | — | MODEL_MITTERMEYER |
| Mittermeyer → Müller | Refuses hindsight blame (M03-C07); restrains him (M10-C08). The restrainer role is relational (R-064) | — | MODEL_MULLER |

### Poplin ↔ Schönkopf

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Schönkopf ↔ Poplin | Rival banter; Poplin brokers Karin (F-S13 O065); Schönkopf privately judges Poplin's talk "immature" (M10-C05) | — | MODEL_SCHONKOPF |
| Poplin ↔ Schönkopf | Needling; asks him seriously to help Karin | F-S13 O065 | COMPACT_POPLIN |

### Reinhard ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Reinhard → Yang | One private interview, with a one-sided disclosure: his fullest spoken self-accusation about Kircheis, which Yang deliberately leaves unanswered (M05-C10 §Ⅱ). Trusts Yang's word. Refuses Hilda's counsel on Yang. [0.6 (U11 R2-F04): he wants Yang in his service and has not wholly given it up (narrator, M07-C01 §Ⅰ L73; §Ⅱ L179, L209–211). He wants Yang to kneel and suspects he would lose interest if Yang did (narrator, M07-C06 §Ⅴ L443–445), and he needs him as an enemy (M08-C07 §Ⅰ L33–37). **Abstain** on recruit-or-destroy: the narrator leaves it undecided (M07-C06 §Ⅴ L443). After Yang's death he speaks of him with respect (M09-C07 §Ⅰ L83; M10-C07 §Ⅰ L89).] | — | MODEL_REINHARD |
| Yang → Reinhard | Respect; courtesy; guilt at refusing; silence before Reinhard's self-accusation over Kircheis (M05-C10 §Ⅱ; R-021) | F-S12 O020; F-S13 O032 | MODEL_YANG |

### Attenborough ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Attenborough → Yang | Porous politeness; drags him along (narrator, M06-C08); later says the Yangs lack ambition | F-S13 O059 | MODEL_ATTENBOROUGH |
| Yang → Attenborough | Refuses his sortie flatly twice (「だめ」); approves the rephrased plan | F-S13 O054, O059 | MODEL_ATTENBOROUGH |

### Bittenfeld ↔ Reinhard

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bittenfeld → Reinhard | Deference ("a tiger turns into a cat"); contrition after failure | BIH-4 | MODEL_BITTENFELD |
| Reinhard → Bittenfeld | Lifts his punishment after Kircheis's advice and says it himself (F-S13 O002); takes him to classical ballet | — | MODEL_BITTENFELD |

### Jessica ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Jessica → Yang | active, practical friendship, which she frames through Lap (「ジャン・ロベールに怒られるわ」; 「ふたりそろって遊びに来てくれると嬉しいわ」, G04-C04 §Ⅳ); seeks his reassurance; urges his promotion [0.3: "independent of Lap" removed (U4 group 2 review, JS-15)]. | — | COMPACT_JESSICA |
| Yang → Jessica | mixed and changing. He silently disagrees about moral shame and promotion and does not argue (NI, M01-C04 §Ⅱ); but he also silently agrees that someone must 糾弾 the leaders, and reassures her: 「いや、そんなことはないよ」 (M01-C04 §Ⅱ). On news of her death he says not a word about it (M02-C05 §Ⅴ); later he recalls having to measure the time he needed to recover (M02-C07) [0.3: one-sided row corrected (U4 G2-F06)]. | — | COMPACT_JESSICA |

### Kessler ↔ Mittermeyer

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kessler → Mittermeyer | Restrains him by authority and gentleness | KEH-2 | MODEL_KESSLER |
| Mittermeyer → Kessler | Yields and apologizes (F-S04 O011) | — | MODEL_KESSLER |

### Lebello ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Lebello → Yang | personal trust subordinated to "state" morality; fear of a dictatorship. | — | COMPACT_LEBELLO |
| Yang → Lebello | did not want to believe Lebello would have him killed (wishful disbelief, F-S02 §4). | — | COMPACT_LEBELLO |

### Merkatz ↔ Schneider

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Merkatz → Schneider | Private わし; accepts his insistence on defection; releases him at death | ME2, ME4 | MODEL_MERKATZ |
| Schneider → Merkatz | Removes the cartridge; serves only Merkatz; "extended his life" | M02-C08 §Ⅳ; M08-C06 §Ⅵ | MODEL_MERKATZ |

### Merkatz ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Merkatz → Yang | Entrusts himself; wonders whether a son of his would be Yang's age (NI); obligation transferred | F-S13 O061; F-S07 O044, O047 | MODEL_MERKATZ |
| Yang → Merkatz | Stands and salutes; treats him as a guest; ashamed of a thought to accept even a foolish proposal from him; wants to keep him out of battle with the Empire; angry at El Facil's distrust of him | F-S13 O061 | MODEL_MERKATZ |

### Müller ↔ Reinhard

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Müller → Reinhard | Deference; full self-accusation; bodily protection | MUH-1, MUH-3, MUH-5 | MODEL_MULLER |
| Reinhard → Müller | Pardon routed through an imagined Kircheis (M03-C09 §Ⅲ; R-022), not purely merit; sends him as envoy because he had met Yang | F-S13 O007, O033 | MODEL_MULLER |

### Müller ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Müller → Yang / Julian / Frederica | Respect for the enemy; honorific to Julian; apology on Julian's counter-question | F-S13 O063 | MODEL_MULLER |
| Yang → Müller | Wishes (sincerely, NI) Müller had been born on his side | F-S13 O063 | MODEL_MULLER |

### Reinhard ↔ Trunicht

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Trunicht → Reinhard | Asks to serve; accepts humiliation; mocks him before Reuenthal (M09-C08 §Ⅳ) [0.4: "in private" replaced (U5 G4-F01)] | O015, O018, O020 | MODEL_TRUNICHT |
| Reinhard → Trunicht | Refuses to see him; offers a post expecting refusal; misjudges his shame | O015, O018 | MODEL_TRUNICHT |

### Admirals ↔ Oberstein

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Admirals → Oberstein | Reuenthal: open sarcasm and loss of control. Mittermeyer: dislike without obstruction (R-079). Müller argues with him for a comrade and yields to the mandate (M10-C03) | F-S04; F-S13 | MODEL_OBERSTEIN |

### Annerose ↔ Oberstein

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Oberstein → Annerose | [0.6 (U11 R5-F09)] He takes on telling her of Kircheis's death, having proposed the appeal to her (M02-C09 §Ⅱ L243–249) | OB1 | MODEL_OBERSTEIN |

### Annerose ↔ enemies' kin

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Annerose → enemies' kin | Shelters Konrad of the Mohdel house (M04-C01 §Ⅱ) | F-S01 O045 | MODEL_ANNEROSE |

### Ansbach ↔ Braunschweig

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Braunschweig → Ansbach | reliance in emergencies; confines rather than kills him. | — | COMPACT_BRAUNSCHWEIG |

### Attenborough ↔ Bittenfeld

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Attenborough → Bittenfeld | Provocation letter; mocks his new "caution" | F-S07 O025; F-S05 O078 | MODEL_ATTENBOROUGH |

### Attenborough ↔ Frederica

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Attenborough → Frederica | Argues to Julian for her as representative while she has yet to be asked. Her assent is a separate issue [0.2 U13 AT] | M08-C06 §Ⅴ L355–375, A-16 as qualified | MODEL_ATTENBOROUGH |

### Attenborough ↔ Julian

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Attenborough → Julian | Teaches him 「それがどうした」; installs and defends his command | ATH-2 | MODEL_ATTENBOROUGH |

### Attenborough ↔ Merkatz

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Merkatz → Attenborough | Supports his provocation; plans defeat in detail; borrows his idiom at death | M08-C02 §Ⅳ; M10-C08 | MODEL_MERKATZ |

### Attenborough ↔ Murai

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Attenborough → Murai | Joke-wrapped sincerity at departure and return | F-S09 O038 | MODEL_ATTENBOROUGH |

### Attenborough ↔ his father

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Attenborough → his father | Comic quarrel; esteem (narrator) | G04-C09 §Ⅴ | MODEL_ATTENBOROUGH |

### Bagdash ↔ Boris Konev

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bagdash ↔ Boris Konev | an indispensable intelligence pair in narration (M10-C02); Julian reaches Boris through Bagdash (M10-C05 §Ⅲ). No exchange between the two men is represented [0.3: bound (U4 group 2 review, BG-16)]. | — | COMPACT_BAGDASH |

### Bagdash ↔ Julian

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Julian → Bagdash | open distrust at first: 「提督、ぼくはこの男を信用していません」, with a drawn gun (M02-C05 §Ⅴ). Later, quiet disagreement with tasking him (M05-C05) and an override of his advice (M07-C05) [0.3: the relationship changes over time (U4 G2-F11)]. | — | COMPACT_BAGDASH |

### Bagdash ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Yang → Bagdash | incentive-based trust: he calculates and will not betray while Yang keeps winning (F-S02 O011). Yang uses him for a claim he believes true but cannot prove, and feels light self-disgust (F-S02 §8). | — | COMPACT_BAGDASH |

### Bittenfeld ↔ Lutz

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bittenfeld → Lutz | Says Lutz needs sunglasses at poker | F-S06 O030 | MODEL_BITTENFELD |

### Bittenfeld ↔ Mittermeyer

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Mittermeyer → Bittenfeld | "Can't truly hate him" because of an odd guilelessness (Mittermeyer's NI) | F-S06 O032 | MODEL_BITTENFELD |

### Bittenfeld ↔ Oberstein

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bittenfeld → Oberstein | Open contempt; seizes him at the insult to the record; concedes his lack of self-interest | BIH-2 | MODEL_BITTENFELD |

### Boltik ↔ Kesselring

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kesselring → Boltik | a rival he briefs against. | — | COMPACT_KESSELRING |

### Boltik ↔ Rubinsky

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Rubinsky → Boltik | Corrects complacency; "a hard-working man who missed the last step"; framed through Lang as a tool | O030, O036, O040 | MODEL_RUBINSKY |

### Boris ↔ Ivan Konev

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Boris ↔ Ivan Konev | cousins. Julian guesses it (M04-C09 §Ⅳ); the narrator states it, イワン・コーネフの従兄 (M06-C03 §Ⅰ); Ivan mentions a cousin on Fezzan he has never met (M04-C05 §Ⅳ). No interaction found (F-S08 §7) [0.3: kinship stated (U4 G2-F05)]. | — | COMPACT_BORIS_KONEV |

### Boris ↔ Julian

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Boris → Julian | criticizes his over-loyalty, privately (M07-C04 §Ⅳ); the criticism continues after Yang's death (M08-C09 §Ⅱ) [0.3 (U4 G2-F23)]. | — | COMPACT_BORIS_KONEV |

### Boris ↔ Marinesk

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Boris ↔ Marinesk | accepts correction from him. | — | COMPACT_BORIS_KONEV |

### Boris ↔ Poplin

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Boris ↔ Poplin | acid ironies; Poplin asks him about Ivan's family (M09-C05). | — | COMPACT_BORIS_KONEV |

### Boris ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Boris ↔ Yang | a civilian childhood friend (幼なじみ, M06-C03 §Ⅰ); questions him adversarially (M07-C04 §Ⅳ); tells Julian he likes him (M06-C08 §Ⅰ). That the questioning is a form of trust is inference (AI) [0.3: AI mark added (U4 G2-F24)]. | — | COMPACT_BORIS_KONEV |

### Boris Konev ↔ Poplin

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Poplin ↔ Boris Konev | Acid ironies before and after meals; concealed concern for Ivan's family | F-S09 O029 | COMPACT_POPLIN |

### Boris Konev ↔ Rubinsky

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Rubinsky → Boris Konev | Tolerates insolence; drafts him | RUH-2 | MODEL_RUBINSKY |

### Bucock ↔ Chung

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bucock → Chung | Accepts his reframing; yields to his choice to come | BUH-3, BUH-4 | MODEL_BUCOCK |

### Bucock ↔ Fork

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bucock → Fork | Rebuke, challenge to swap places; Fork collapses; later remorse at having provoked him | BUH-1 | MODEL_BUCOCK |

### Bucock ↔ Frederica

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bucock → Frederica | Houses her | M03-C06 | MODEL_BUCOCK |

### Bucock ↔ Greenhill

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bucock → Greenhill | "overrated"; open sarcasm. | — | COMPACT_DWIGHT_GREENHILL |

### Bucock ↔ Hollande

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bucock → Hollande | Cannot stop him; 擬似天才 | G01-C01 | MODEL_BUCOCK |

### Bucock ↔ Lobos

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bucock → Lobos, Greenhill | Open sarcasm; Greenhill "overrated" | M01-C08; M02-C03 | MODEL_BUCOCK |

### Bucock ↔ Reinhard

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bucock → Reinhard | Praise ("would like such a grandson"); refusal to be his subject | M07-C06 §Ⅴ | MODEL_BUCOCK |

### Bucock ↔ his wife

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Bucock → his wife | Leaves her in the house she refused to leave; "a little husbandly duty" thanks to Chung | F-S09 O057; F-S08 O011 | MODEL_BUCOCK |

### Cazellnu ↔ Frederica

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Cazellnu → Frederica | Proposes (credited to Attenborough) her leadership via Julian | A-16; R-096 | MODEL_CAZELLNU |

### Cazellnu ↔ Hortense

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Cazellnu ↔ Hortense | Home deflation loop; she runs the covert pie channel, designs the invitation that avoids a father-daughter collision, would have divorced him had he abandoned his friend | F-S09 M-05, O046, O047, O050 | MODEL_CAZELLNU |

### Cazellnu ↔ Julian

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Cazellnu → Julian | お前さん; instruction; argues Frederica's leadership to him | A-16 | MODEL_CAZELLNU |

### Cazellnu ↔ his daughters

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Cazellnu → his daughters | The younger on his lap; whispers that yielding keeps domestic peace; laments having no son to drink with (Yang's report) | F-S09 O046, O048, O051 | MODEL_CAZELLNU |

### Cazellnus ↔ Frederica

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Frederica → Cazellnus | Mrs Cazellnu advises her on acceptance (A-17) and cautions her against over-systematizing the household (F-S03 M-F1) | — | MODEL_FREDERICA |

### Count Mariendorf ↔ Kessler

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kessler → Count Mariendorf | Sometimes plays chess with him after visiting the Empress | F-S06 O039 | MODEL_KESSLER |

### Degsby ↔ Kesselring

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kesselring → Degsby | blackmail. The appeal to ambition misfires; the blackmail works [0.3: "misjudges his fear" is not shown (U4 G1-F15)]. | — | COMPACT_KESSELRING |

### Dominique ↔ Elfriede and child

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Dominique → Elfriede and child | Care and concealment, even before the military minister | DO3, DO4 (AI) | COMPACT_DOMINIQUE |

### Dominique ↔ Kesselring

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kesselring → Dominique | drinks at her place and speaks to her plainly (M04-C03 §Ⅲ); trusts her. Her part in his death is disclosed by his father in the death scene (「あの売女！」, M04-C09 §Ⅱ); M05-C03 §Ⅳ is her own later account [0.3 (U4 G1-F15; finding erratum FE-12)]. | — | COMPACT_KESSELRING |

### Dominique ↔ Rupert

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Dominique → Rupert | Betrays him while he trusts her | DO2 | COMPACT_DOMINIQUE |

### Earth Church ↔ Kümmel

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Earth Church → Kümmel | Operational involvement shown afterwards (a member in the house); de Villiers dismisses him as useless (M06-C06 §Ⅰ) | F-S10 §8 | COMPACT_KUMMEL |

### Elfriede ↔ Reuenthal

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Reuenthal → Elfriede | Discloses his wound; provocative self-report of coercion ("by force, power and violence", M06-C04), set against G01's partisan, hedged "never coerced women": UNRESOLVED | F-S04 §6 | MODEL_REUENTHAL |

### Emil and the weak ↔ Reinhard

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Reinhard → Emil and the weak | Tender and attentive: teases Emil, notices his past tense about his father, promises to make him his physician (M05-C05 §Ⅳ). Apologizes and restores after snapping at him (M08-C07 §Ⅳ). | — | MODEL_REINHARD |

### Erwin Josef II ↔ Merkatz

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Merkatz → Erwin Josef II | Obligation to the child as a person | M04-C04; M06-C08 | MODEL_MERKATZ |

### Evangeline ↔ Reuenthal

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Reuenthal → Evangeline | Flowers as his fixed gift, always (narrator; REPEATED) | F-S06 | MODEL_REUENTHAL |

### Ferner ↔ Oberstein

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Oberstein → Ferner | [0.6 (U11 R5-F02)] His aide: in a ministry whose officials carry out his orders with little judgment of their own, the narrator calls Ferner the exception (M10-C05 §Ⅳ L257). Answers his questions and challenges briefly, with reasons, unangered (Section 4) | M06-C05 §Ⅱ; M08-C08 §Ⅲ; M09-C09 §Ⅲ | MODEL_OBERSTEIN |

### Franz ↔ Lichtenlade

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Franz / Lichtenlade | see the Lichtenlade model (F-S05 §4). | — | COMPACT_FRANZ_MARIENDORF |

### Frederica ↔ Greenhill

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Greenhill → Frederica | pre-emptive renunciation; his forecast about her is wrong. The Greenhill ↔ Frederica relationship is otherwise not staged (F-S12 §7). **Do not supply it.** | — | COMPACT_DWIGHT_GREENHILL |

### Frederica ↔ Mashengo

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Mashengo → Frederica | protective concealment and indignation on her behalf. | — | COMPACT_MASHENGO |

### Frederica ↔ her father

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Frederica → her father | Faces his coup; he renounces her pre-emptively (his act) | M02-C03 §Ⅴ; M02-C07 §Ⅴ | MODEL_FREDERICA |

### Greenhill ↔ Lynch

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Greenhill → Lynch | patronage since the academy; shielding to restore his honour. | — | COMPACT_DWIGHT_GREENHILL |

### Greenhill ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Greenhill → Yang | values his intellect, does not trust him; disappointment held long and internally. | — | COMPACT_DWIGHT_GREENHILL |

### Hilda ↔ Kircheis

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Hilda → Kircheis | [0.6 (U11 R4-F01)] Never met him while he lived; owes him a debt for her father's life (M04-C01 §Ⅱ L207; M02-C02 §Ⅳ L331). See Section 4 | M04-C01 §Ⅱ L207 | MODEL_HILDA |

### Hilda ↔ Oberstein

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Hilda → Oberstein | [0.6 (U11 R4-F05)] From M03 she sees his influence as a danger to Reinhard's humanity and resolves to oppose it if she must (M03-C09 §Ⅳ L325–337). She discounts a report that comes from Oberstein and Lang alone (M07-C09 §Ⅰ L11). Joint counsel in negotiation: M10-C04 §Ⅰ | M03-C09 §Ⅳ; M07-C09 §Ⅰ | MODEL_HILDA |

### Hilda ↔ Reuenthal

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Hilda → Reuenthal | [0.6 (U11 R4-F08)] Wary of him from Vermilion on. Her parting wish to the two admirals is aimed at him (M05-C09 §Ⅲ L261–263). Asked about him, she avoids a quick answer, unusually for her, from an unease she cannot dispel (M07-C09 §Ⅱ L175–177). Her self-reproach is in HL-2 | M05-C09 §Ⅲ; M07-C09 §Ⅱ | MODEL_HILDA |

### Hilda ↔ her father

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Hilda → her father | Persuaded him to side with Reinhard (M02-C02 §Ⅳ; R-073). Plain, frank register | — | MODEL_HILDA |

### His father ↔ Reinhard

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Reinhard → His father | [0.6: row added (U11 R2-F18)] The narrator: he never forgave his father for selling Annerose, refused reconciliation until the father's sudden death, and attended the funeral only to spare his sister grief (M05-C03 §Ⅱ L111); 「彼の憎悪する父」 (M07-C01 §Ⅱ L173). | — | MODEL_REINHARD |

### Huang ↔ Lebello

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Lebello ↔ Huang | a friend who shares his anguish and regrets his lack of humour. | — | COMPACT_LEBELLO |

### Iserlohn ↔ Merkatz

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Iserlohn → Merkatz | Distance co-produced by deference and the age gap | F-S09 §6 | MODEL_MERKATZ |

### Ivan Konev ↔ Poplin

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Poplin ↔ Ivan Konev | Running gag (each tells the other's "shameful" version); Konev wins with deadpan; grief as accusation | F-S09 O023; F-S12 O081, O082 | COMPACT_POPLIN |

### Julian ↔ Mashengo

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Mashengo → Julian | guardian from liking and Yang's request; redirects rather than forbids. | — | COMPACT_MASHENGO |

### Julian ↔ Murai

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Julian → Murai | reads his departure first as rejection, then grasps the design (F-S02 O050). | — | COMPACT_MURAI |

### Julian ↔ Poplin

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Poplin → Julian | Teaches him directly as well as teasing him (M-04) [0.2 U13 PO]. Outburst then formal reform; reframes him by rank | PO3; F-S13 O051 | COMPACT_POPLIN |

### Julian ↔ Reinhard

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Julian → Reinhard | Ceremonial register; direct personal diplomacy (M10) | F-S12 M7 | MODEL_JULIAN |

### Julian ↔ Schönkopf

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Schönkopf → Julian | Teaches shooting and close combat; coffee; 坊や → ユリアン; accepts his argument and his override; sends him on: "don't mistake what matters" | F-S09 O001–O004; F-S07 O012, O019 | MODEL_SCHONKOPF |

### Julian ↔ Trunicht

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Trunicht → Julian | Knows his name; flatters him (M02-C07) | O007 | MODEL_TRUNICHT |

### Julian ↔ elders

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Julian → elders (Schönkopf, Attenborough, Poplin, Cazellnu, Mashengo) | Accepts regulation; elders regulate his rage | JH-4 | MODEL_JULIAN |

### Kempf ↔ Lennenkamp

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Lennenkamp / Kempf | both rash out of competition with a superior or peer (the narrator links them, M05-C02 §Ⅳ). Kempf's distortion is tactical and situational; he takes correction and apologizes. Lennenkamp's becomes ideological and fixed on one person, moves into governance, rejects correction and ends in suicide over face (F-S05 §4). | — | COMPACT_LENNENKAMP |

### Kempf ↔ Shaft

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kempf → Shaft | suppressed contempt toward someone above him who is present (M03-C02 §Ⅲ). | — | COMPACT_KEMPF |

### Kessler ↔ Marika

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kessler → Marika | Lifts her and dances in uniform on the night the prince is born | F-S06 O039 | MODEL_KESSLER |

### Kessler ↔ Peers

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Peers → Kessler | Call him 提督 though he is not formally one; he is glad of it (OS) | F-S06 O039 | MODEL_KESSLER |

### Kircheis ↔ Yang and Julian

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kircheis → Yang and Julian | [0.6 (U11 R3-F09)] Met at the prisoner exchange, where he represents the Empire: a friendly remark to Yang that formality is needed but absurd, and a handshake that is not perfunctory (M02-C01 §Ⅲ L291–299); a kind word to the boy Julian (G02-C06 L107–117) | M02-C01 §Ⅲ; G02-C06 | MODEL_KIRCHEIS |

### Kircheis ↔ enemies

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kircheis → enemies | Mercy conditional on Annerose (Section 4) [0.6 (U11 R3-F10): as a general condition this is the model's synthesis (AI). Lethal force against armed attackers; not against the unarmed (Section 4)]; easy victories preferred to admirable enemies (M01-C02 §Ⅶ) | — | MODEL_KIRCHEIS |

### Kircheis ↔ subordinates and occupied populations

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kircheis → subordinates and occupied populations | Courtesy to older subordinates; no looting; self-government left to occupied planets (narrator summary, M02-C06) | F-S01 O034 (MODERATE) | MODEL_KIRCHEIS |

### Kümmel ↔ Reinhard

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Kümmel → Reinhard | Envy of his health; demands that he beg | M06-C01 | COMPACT_KUMMEL |

### Lang ↔ Mittermeyer

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Mittermeyer → Lang | The one person he "cannot forgive"; near-murder stopped by Kessler (M09-C06) | Mittermeyer model | MODEL_LANG |

### Lang ↔ Reuenthal

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Lang → Reuenthal | Hatred from the misattributed humiliation; conspiracy; laughs for an hour at his death | LA2, LA3 | MODEL_LANG |

### Lang ↔ his wife and children

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Lang → his wife and children | Kind (her plea; asserted, not depicted) | M09-C09 §Ⅲ | MODEL_LANG |

### Lebello ↔ Lennenkamp

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Lebello → Lennenkamp | did not appeal above him when he could have (the narrator, F-S08 §7). | — | COMPACT_LENNENKAMP |

### Lennenkamp ↔ Oberstein

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Lennenkamp → Oberstein | dislikes him; yields to him. | — | COMPACT_LENNENKAMP |

### Lennenkamp ↔ Wahlen

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Lennenkamp / Wahlen | the narrator: Wahlen judges enemies more flexibly; defeat becomes appraisal, not grievance (M06-C06 §Ⅱ). | — | COMPACT_LENNENKAMP |

### Lutz ↔ Müller

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Lutz → Müller | corrects him at Urvashi; Müller yields and apologizes. | — | COMPACT_LUTZ |

### Lutz ↔ Reinhard

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Lutz → Reinhard | intends to "take the baton alive and share the coming ease". | — | COMPACT_LUTZ |

### Mashengo ↔ Poplin

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Poplin → Mashengo | laments and curses his drinking capacity (M07-C05 §Ⅰ). Schönkopf only takes turns with Poplin refilling Julian's glass [0.3: Schönkopf removed from the teasing (U4 G2-F18)]. | — | COMPACT_MASHENGO |

### Mecklinger ↔ Reinhard

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Mecklinger → Reinhard | appraisal by receptivity to advice (G01); later declines to blame the emperor (望遠鏡/顕微鏡 analogy). | — | COMPACT_MECKLINGER |

### Mecklinger ↔ Reuenthal

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Mecklinger → Reuenthal / Oberstein / Lennenkamp | his written verdicts (SOURCE_ATTRIBUTED). | — | COMPACT_MECKLINGER |

### Mittermeyer ↔ Oberstein

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Mittermeyer → Oberstein | Dislike; sarcasm, not teasing (M07-C01 §Ⅴ); no obstruction; joint scorn with Reuenthal (M08-C05 §Ⅰ) | R-079 | MODEL_MITTERMEYER |

### Murai ↔ Poplin

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Poplin → Murai | Flight from the one authority his humour cannot work on | F-S09 O032 | COMPACT_POPLIN |

### Murai ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Yang → Murai | routes around his objections rather than overruling them; values him as common sense. | — | COMPACT_MURAI |

### Murai ↔ the Poplin

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Murai → the Poplin, Konev and Julian trio | scolds them for making serious problems into jokes (G02-C03). **Poplin flees him** (M09-C07 §Ⅵ). | — | COMPACT_MURAI |

### Müller ↔ Oberstein

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Müller → Oberstein | Argues for a comrade at the limit of control; yields to the mandate | M10-C03 | MODEL_MULLER |

### Oberstein ↔ Reuenthal

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Reuenthal → Oberstein | Open sarcasm; contempt | RVH-6 | MODEL_REUENTHAL |

### Oberstein ↔ Rubinsky

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Oberstein → Rubinsky | Alone perceives Lang as his instrument (M09-C04 §Ⅱ) | Oberstein model | MODEL_RUBINSKY |

### Oberstein ↔ his dog

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Oberstein → his dog | Care to the end; the deathbed order | §3 | MODEL_OBERSTEIN |

### Reinhard ↔ Rubinsky

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Rubinsky → Reinhard / Yang | Instant reading; curiosity; misjudges Reinhard's tempo (R-120) | O030; M04-C01 | MODEL_RUBINSKY |

### Reuenthal ↔ Schönkopf

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Schönkopf → Reuenthal | Duels him; regrets not killing him (M04-C08; M10-C07) | F-S07 O010 | MODEL_SCHONKOPF |

### Rubinsky ↔ the Grand Bishop

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Rubinsky → the Grand Bishop / Degsby | Performed humility; fear; inward defiance | RUH-1 | MODEL_RUBINSKY |

### Schönkopf ↔ superiors he judges weak

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Schönkopf → superiors he judges weak | Upward insolence (Selebrezze, Lebello) | S-M1 | MODEL_SCHONKOPF |

### Trunicht ↔ his followers

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Trunicht → his followers | Contempt; files on their private conduct (Islands's silver dinner service, rebates, women) | O009, O014 | MODEL_TRUNICHT |

### Trunicht ↔ the Earth Cult

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Trunicht → the Earth Cult | Uses them; disowns them; "I used them" | O014, O016, O020 | MODEL_TRUNICHT |

### Wahlen ↔ Yang

| Direction | Conditioning | Evidence | Source |
|---|---|---|---|
| Wahlen → Yang | wry admiration. | — | COMPACT_WAHLEN |

## Limits

- Relationships that no model states are absent here, not disproved.
- Compact models give relationships in bullet form; their wording is carried over unchanged.
- The table does not resolve differences between two models' rows for the same direction. Reviewers A and B check them (tranche 4).
