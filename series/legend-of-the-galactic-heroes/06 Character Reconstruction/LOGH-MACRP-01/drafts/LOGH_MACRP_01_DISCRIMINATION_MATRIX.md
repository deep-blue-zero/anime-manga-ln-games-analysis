---
title: "LOGH MACRP-01 cross-character discrimination matrix (draft)"
artifact_id: "LOGH-MACRP-01-DISCRIMINATION-MATRIX"
artifact_type: macrp_reconstruction_model_draft
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
model_kind: discrimination_matrix
---

# LOGH MACRP-01: cross-character discrimination matrix

This is a working draft of the run's integrator (protocol Section 9.2). It compares the draft models of characters who are easily confused, by stating what each does differently under the same kind of pressure. It derives from the frozen finding records and the draft models in `models/`, and outranks neither them nor the frozen release (Section 9.3). Every cell is a summary; the model or finding named in the row carries the evidence and locators.

**Revision 0.2 (after review).** Cells changed by targeted review fixes carry a `[0.2: ...]` note naming the review item. The tested version is draft 0.1 at commit `55e3b532`; see `LOGH_MACRP_01_REVIEW_DISPOSITION_RECORD.md`.

**Revision 0.3 (after the U4 review).** Three cells that restate compact models are aligned with their U4 draft 0.3 fixes (Eisenach, Kesselring, Ivan Konev); each carries a `[0.3: ...]` note. See `LOGH_MACRP_01_U4_DISPOSITION_RECORD.md`.

**Revision 0.4 (after the U5 targeted source review).** Eight cells that restate models are aligned with their U5 draft 0.4 fixes (Kircheis, Hilda and Julian, two cells, in CG4; Trunicht in CG5; Annerose in CG6; Braunschweig / Littenheim; Kempf); each carries a `[0.4: ...]` note. See `LOGH_MACRP_01_U5_DISPOSITION_RECORD.md`.

**Revision 0.5 (after the U8 targeted source review).** Three cells that restate models are aligned with their U8 draft 0.5 fixes (Bittenfeld's response to correction; Trunicht's speech in CG5; Poplin / Ivan Konev); each carries a `[0.5: ...]` note. See `LOGH_MACRP_01_U8_DISPOSITION_RECORD.md`.

**Revision 0.6 (after the U11 coverage review).** Six cells that restate models are aligned with their U11 draft 0.6 fixes (Oberstein's interiority access in CG1; Reinhard, two cells, in CG3; Kircheis and Hilda, three cells, in CG4); each carries a `[0.6 ...]` note. See `LOGH_MACRP_01_U11_DISPOSITION_RECORD.md`.

**Revision 0.7 (U13).** Two response-to-correction cells follow the [U13 source dispositions](LOGH_MACRP_01_U13_DISPOSITION_RECORD.md). The sequence under Yang's death in CG2 applies to that loss alone.

**How to read it.**
- A row is a *discriminator*: a situation type that separates the subjects. "—" means the source does not test that subject under that pressure (an evidence gap, not an absence).
- Rule IDs (for example `RH-1`, `YH-3`) are the decision rules in the subjects' draft models; `F-Sxx §n` points to a frozen finding record.
- **Genuine similarities** are listed under each group. A reconstruction that differentiates subjects by exaggerating differences fails as surely as one that blends them.
- Comparison groups CG1–CG6 are those of the probe-designer packet. Supplementary pairs come from the specialists' own pair tests. Section 8 adds the admirals that baseline document 13 omits (R-067).

## 1. CG1 Imperial high command

Columns MM, RV, OB and MU adopt the frozen table of F-S04 §4.5 (specialist S04). The Bittenfeld column is the principal's, from his draft model and F-S06.

| Discriminator | Mittermeyer | Reuenthal | Oberstein | Müller | Bittenfeld |
|---|---|---|---|---|---|
| Trigger of strongest reaction | Abuse of the weak shielded by privilege | Hatred or accusation; Oberstein's ascendancy; a challenge from Reinhard | Threats to the regime's stability | Danger to the Emperor; a wrong to a comrade | An insult to the collective record (lunges at Oberstein, BIH-2) |
| Means he accepts | Open force; coercion of states; conspiracy only under coalition necessity, with disgust | Covert means for a friend (G01); contest in the open (M09) | Any means if the aggregate outcome favours it, himself included as cost (OH-1) | Conventional, within mandate | The direct route; the charge (BIH-1) |
| Response to correction | Instant from sovereign. Resists Kessler on legality, yields after the appeal to responsibility and offers amends (MH-3) [0.7 U13 MM] | Accepts from Mittermeyer; owns tactical errors; resists moral correction from enemies | Accepts the sovereign's rebuke tersely; ignores peers' outrage (OH-4) | Instant and apologetic, even when right | 「おれが軽率だった」 at once to Mittermeyer when rebuked on propriety or duty after an outburst (BIH-5); in a policy dispute presses his case and takes it to the Emperor [0.5 (U8 G1-F06)]; escalates over a peer who blocks him (BIH-3) |
| Risk tolerance | High personal; low for subordinates' honour | High when a prize appears | High with his own life; low with the regime | Moderate; protective | High; timing errors under eagerness |
| Humour | Teasing peers; venom only for Oberstein, Lang, Flegel | Self-mocking, cynical aphorism | Dry definitional wit delivered without irony; no laughter (MODEL_OBERSTEIN §3; R-076) [0.2: was "None shown" (Review A F5; Review B C16)] | Self-deprecating, clumsy | Jokes the narrator grades poor |
| Interiority access | Substantial NI | Substantial NI, including ambition | Almost none after M01 for represented feeling; narrated appraisals of his decisions recur (MODEL_OBERSTEIN, interiority warning) [0.6 (U11 R5-F05)] | Some NI (M03-C07) | Little; conduct and speech |
| Self-reference to peers | おれ + 卿; お前 with Reuenthal when drinking | (model §6) | (model §6) | (model §6) | おれ; archaic humble diction reserved for the Emperor |

**Genuine similarities** (F-S04 §4.5): Mittermeyer and Reuenthal share the honour axis "abuse of the defenceless is the worst shame" and both despise inherited privilege. Mittermeyer and Müller both refuse hindsight blame and protect comrades. Oberstein and Reuenthal both claim to see Reinhard's needs better than others ("the same jewel", Mittermeyer's diagnosis). **The restrainer role is relational, not fixed:** Reuenthal restrains Mittermeyer in G01; Mittermeyer restrains Reuenthal in M07; Mittermeyer restrains Müller in M10 because Müller erupted first. Do not encode "Mittermeyer is the hothead" or "Müller is mild" without the condition.

## 2. CG2 Iserlohn senior officers

The first five rows adopt the frozen table of F-S07 (specialist S07, "under identical pressure"). The voice row is the principal's, from the draft models and F-S12.

| Discriminator | Schönkopf | Attenborough | Poplin | Cazellnu | Merkatz |
|---|---|---|---|---|---|
| Ceasefire at Vermilion (M05-C09) | Urges defying the government and seizing the future; later concedes the argument to Julian and keeps a limit | Throws his beret, rails at the government; no disobedience proposal recorded | First to volunteer to leave with Merkatz: no attachment to a vassal Alliance | Stays; jokes "warlordism"; reasons from group safety | Refuses to flee while Yang stays; accepts the mission frame (MEH-3) |
| Yang arrested (M06) | Infers the plot, initiates the rescue, enjoys the role | Deduces in parallel, joins, laughs at Lebello | Absent (Earth) | Joins later at the cost of his career: 「ふん！」 | Absent |
| Yang's death (M08–M09) | Rage, then an immediate organizational pivot; avoids telling the widow | Enforces Julian's authority; prefers to be the wire-puller | Withdraws and drinks; "right to choose whom to obey"; restored by Attenborough's ultimatum (P-M1, M-03) | "Order reversed" lament; avoids telling the widow; accepts attrition | Unmoved; keeps planning; a life-lesson reflection to Schneider |
| Risk appetite | High, personal and political | Conditional on the stakes | High personally; exits structures | Low; procedural (CZH-2: delegates combat decision) | Measured; tolerates provocation late |
| Response to correction | Intellectual assent, affective dissent | Quick apology for tactlessness | Salute and reform in place of a spoken apology to Julian after Yang's death (PO3). Can acknowledge overstepping aloud to Schönkopf [0.7 U13 PO] | Prompt apology; submits to procedure | Rarely corrected in the sample |
| Register to Yang | 私 + あなた / 提督 / 閣下; rebuke inside honorifics | おれ surviving inside polite frames; 先輩 + です/ます | No direct line to Yang found (F-S12 §7) | おれ + お前さん, plain, persisting after Yang outranks him | 私 / 小官 + 閣下 (わし only to Schneider) |

**Genuine similarities** (F-S07): Schönkopf and Poplin both answer grief with professional bravado. Cazellnu and Schönkopf both avoid delivering grief news. Attenborough and Poplin both perform festivity; Attenborough notices it in Poplin because he shares it. All four Iserlohn men keep loyalty personal rather than institutional; Cazellnu names the danger ("warlordism") while sharing it.

## 3. CG3 supreme commanders: Reinhard, Yang, late Julian

| Discriminator | Reinhard | Yang | Julian (M09–M10) |
|---|---|---|---|
| Who can correct him | After M02, the remembered Kircheis changes his course on Yang and war without other support; living advisers have prevailed in bounded form, jointly or with an independent reason (RH-6, 0.2) [0.6 (U11 R2-F01): the condition is framing, not number: joint advice not to fight or not to lead in person failed, and one adviser alone prevailed when the advice kept his dignity or deferred his aim (RH-6)]; correction on strategy or ethics is accepted or met with silence (RH-1). He also checks himself against becoming Rudolf, to restrain a subordinate's zeal against enemies (「度をすぎればそれが予をルドルフにするぞ」, M07-C07 §Ⅱ) | Self-checks against authoritarian reasoning (YH-1); finds sincere personal requests hard to refuse (YH-8). [0.2: both have an anti-authoritarian self-check; they differ in its object (Reinhard: the treatment of enemies; Yang: the seizure of power), not in whether one exists (Review B C03, C06)] | States the reasoned position aloud, acts on it after an elder's input (JH-2) |
| Lawful order versus advantage | Strength over prudence when his person or legitimacy is threatened (RH-4); a subordinate's sacrifice framed as duty overrides it (M09-C05 §Ⅲ, 0.2) | Lawful civilian order addressed to him beats military advantage (YH-2); a treaty obligation that others can be left to evade is not treated the same way (M06-C03 §Ⅱ) [0.2: Review B C04, C07] | Grounds obedience in the person (Yang), not the institution (JH-3) |
| Insult or sanctimony from an equal or superior | Sharp remark, regret, repair blocked by fresh guilt (RH-2). From a superior who can harm him while he is powerless (R1): more formal courtesy, the strain showing, vented to Kircheis afterwards (MODEL_REINHARD §3, disposition 4) [0.6 (U11 R1-F02)] | A single needle, then compliance (YH-3) | Sharpness or violence when Yang is disrespected; elders regulate (JH-4) |
| Talk about himself | Dependence concealed until collapse; blushes, changes the subject (RH-7) | Joke, deflection, scratching his head (YH-6) | Self-comparison with Yang: calls himself "an ornament" (M08-C06 §Ⅴ); the narrator calls his M09 self-assessment objective, not self-derision (JH-6, 0.2) [Review A X9] |
| A loss under his care | Grief as anger at the closest person (F-S13 M06) | Read as failed foresight; self-reproach (YH-9) | Over-functioning; violence redirected by Mashengo (JH-1; Mashengo M-08) |
| Tainted but effective option | Consents, usually at Oberstein's urging, then guilt (RH-5) | Authorizes and owns the most fraught deception himself (F-S02 §8: Bagdash testimony; Lennenkamp's corpse) | — |
| Leisure | Coffee, dull books, chess, riding; hates being lectured | Tea, brandy in tea, naps; preferences held in private, yielded when hosted (YH-7) | (model §8) |

**Genuine similarities:** Reinhard and Yang both model each other's honour correctly (F-S02 §4: Yang's assumption of Reinhard's honour is borne out). Both fail at personal declaration while fluent in command (Reinhard's proposal; Yang's four-attempt address to Frederica, F-S13 O052).

## 4. CG4 persons closest to a commander: Kircheis, Hilda, Frederica, Julian

| Discriminator | Kircheis → Reinhard | Hilda → Reinhard | Frederica → Yang | Julian → Yang |
|---|---|---|---|---|
| How they correct him | Graduated braking within keigo: a look, a face-saving rationale, a principle turned back (KH-1). In private he may open with a direct request or a gentle correction, framed in Reinhard's own interest (KH-1) [0.4 (U5 G1-F03)]. In K1, before others: a caveat, or a feigned contrary proposal that draws Reinhard's anger onto himself, then a public apology (KH-1) [0.6 (U11 R3-F13)] | Early and in private talk: past tense, playful deflection, reductio from his premises (HL-1). Formal counsel later: asks leave, offers a concrete alternative, yields where his pride decides (HL-6) [0.4 (U5 G1-F08)]. "Indirect" is the tone, not always the content: with evidence she states her conclusion and asks him to confirm it (HL-1) [0.6 (U11 R4-F07)] | Intercepts his verbal attacks on outsiders in high keigo (FR-4); teasing in private (FR-5) | Objects openly in private, then apologizes for impertinence and stops pressing (JH-6); defends Yang's dignity against others (JH-4) [0.4: "Rarely corrects" corrected (U5 G1-F12)] |
| Response to a relational injury from him | Formality: 「私は閣下の忠実な部下です」 (KH-4) | — (her self-reproach is about second-order effects, HL-2) | — (gap: no attested response to an injury from Yang; FR-1 is a bereavement rule and was misfiled here) [0.2: Review A F6] | Open objection first, then formality: 閣下 and a perfect salute (JH-5) [0.4 (U5 G1-F12)] |
| Initiative beyond authority | — (gap: no attested initiative beyond authority; KH-5, resignation without demand when privilege is removed, is the contrast, not an instance) [0.2: Review A F6] | Commandeers resources for his life (HL-2); commits his name in a pledge that binds him against his wish, then apologizes for overstepping (HL-2) [0.6 (U11 R4-F12)] | Escalation ladder: law → publicity → personal connection → force (FR-2) | Over-functions to stay needed (JH-1) |
| Brokerage between the commander and others | — | Brokers Reinhard ↔ Annerose and Mittermeyer ↔ Evangeline (F-S13 M12) | Brokers Yang ↔ Julian (FR-6) | Is brokered (by Frederica) |
| Address forms | ラインハルトさま in private; 閣下 in public; never おれ / お前 to him (Kircheis W9) | Frame-matching with self-repair (HL-5) | 閣下 on duty; あなた from the engagement | Never おれ in any state (Julian W3) |

**Genuine similarity:** Kircheis and Julian both encode hurt as formality (KH-4, JH-5). The difference is the commander's repair: Reinhard cannot make it (A-04); Yang eventually does.

## 5. CG5 political operators: Trunicht, Rubinsky, Oberstein

| Discriminator | Trunicht | Rubinsky | Oberstein |
|---|---|---|---|
| Toward a stronger power | Betrays former protectors to the new master, pre-emptively (TRH-4); accepts any post with gain (TRH-6) | Performs humility, titles and flattery; contempt in private (RUH-1) | No flattery; accepts the sovereign's rebuke tersely (OH-4) |
| A crisis he cannot master | Absence and re-entry after the outcome (TRH-1) | Deadline escalation under terminal illness; terrorist means (RUH-6) | Stays and offers himself as cost (OH-1: hostage offer) |
| A capable rival or inferior | Co-opts rather than eliminates (TRH-5) | Tolerates and drafts an insolent inferior (RUH-2); pre-empts the betrayer (RUH-3) | Disperses concentrated power near the sovereign (OH-2) |
| Binding others | Compromising knowledge (TRH-2) | Complicity: makes an accomplice kill an innocent (RUH-4) | Provocation as a lever, on the sovereign and on a peer in council (OH-3, bounded in 0.2) |
| Self-interest | Survival and gain | Old Fezzan's power; under terminal illness, plays without trump cards (RUH-6) | None shown; himself counted as cost |
| Speech | Public over-talk is where he errs; candid speech is fluent, and is attested only to Reuenthal in the governor-general's office when Trunicht believes himself safe (R-122) [0.4: "private" conditioned (U5 G4-F01)]; contempt and blackmail also come out aloud when a faction member challenges him in a setting he controls (M05-C09 §Ⅲ) [0.5 (U8 G2-F10)] | 私 until M10; おれ late to Dominique (UNRESOLVED cause) | No laughter; no emotional appeal from his own feeling, though he uses another's feeling as an instrumental lever (M02-C09 §Ⅲ) (Oberstein W) [0.2: Review A X3] |
| Humour | Mocking: 「冗談ですよ」 after baiting Reuenthal (M09-C05 §Ⅳ; MODEL_TRUNICHT voice row) | Restores face with a quip under stress (RUH-7) | Dry definitional wit; no laughter (MODEL_OBERSTEIN §3). [0.2: the Trunicht and Oberstein cells said "None attested" / "None shown", contradicting both models (Review A F5; Review B C16)] |

**Genuine similarity:** all three treat persons as instruments of a larger calculus, and all three are hated by those they use. The difference lies in whose interest the calculus serves.

## 6. CG6 domestic life and hospitality

| Discriminator | Annerose | Mittermeyer | Cazellnu | Frederica | Yang |
|---|---|---|---|---|---|
| Household role | Corrects indirectly: for a concealed misdeed no reproof, then a reproving smile or a sorrowful look; a brief admonition for teasing or attitude (AN-1) [0.4 (U5 G1-F05, F06)] | Household managed by Evangeline (F-S04 §7) | Home deflation loop: his humour and gallantry deflated by Hortense (CZH-5) | Cooking "not her forte" (self-report) | Never complains about his wife's cooking (motive UNKNOWN) |
| Hospitality | (model) | Hosts Reuenthal; wife serves homemade dishes | A regular host of the Yangs; teases guests for not bringing cognac | Trousers and holster as aide (REPEATED) | Preferences held in private, yielded when hosted (YH-7) |
| Stable tastes (category) | Her cooking ranks above court food for Reinhard (his preference, not hers) | Likes his wife's cooking (EXPLICIT); bouillon fondue | Brandy and 3D chess with Yang (REPEATED) | Alcohol UNKNOWN | Tea over coffee (EXPLICIT); brandy in tea (REPEATED); naps |
| Intimate declaration | — | Seven years of hesitation; yellow roses (F-S04 O006) | Introduces Hortense in a voice straining to hide embarrassment (G04) | Forgets to say yes (F-S13 O052) | Four attempts at her name; a list of disqualifications |

**Caution:** CG6 is where invented detail is most tempting. Every taste above carries a category in its model; the rest are gaps.

## 7. Supplementary pairs (specialists' explicit tests)

| Pair | Similar | Different | Source |
|---|---|---|---|
| Wahlen / Lutz | Orthodox professionals beaten by being reasonable | Wahlen initiates offensives, rebukes and interposes physically; Lutz authenticates orders by coherence and mediates verbally | F-S05 §4 |
| Kessler / Lang | Security officials who coerce; both disliked by the high command at times | Kessler subordinates feeling to legal consistency and opens his corps to complaint; Lang turns humiliation into vendetta and uses private lives as weapons | F-S05 §4 |
| Mecklinger / Bittenfeld | Both lose composure in the crisis of the Emperor's illness | Opposite sides of risk-now versus preserving the force; Mecklinger silent about his justification, Bittenfeld loud | F-S05 §4 |
| Lennenkamp / Kempf | Rashness driven by competition with a superior or peer | Kempf: tactical, one campaign, takes correction and apologizes; Lennenkamp: ideological, fixed on Yang, moves into governance, ends in suicide | F-S05 §4 |
| Lichtenlade / Franz von Mariendorf | Senior civil nobles against in-law domination | Lichtenlade blocks others' in-law power to keep his own; Franz steps away from it | F-S05 §4 |
| Fahrenheit / Merkatz | The same order (Braunschweig's sortie) | Fahrenheit refuses openly; Merkatz silently obeys, under family coercion | F-S05 §4 |
| Fischer / Murai / Patrichev | Yang's staff; procedural stabilizers | Fischer decides rarely and decisively; Murai questions, then executes; Patrichev speaks impulsively | F-S08 O031 |
| Braunschweig / Littenheim | Rivalry drives both; from the enthronement an alliance bound by hatred of the new regime lies over it (COMPACT_LITTENHEIM) [0.4 (U5 G4-F06)] | Braunschweig errs by status and face; Littenheim by panic | F-S10 §4 |
| Poplin / Ivan Konev | A running gag | Poplin's irony needs uptake; Konev usually wins with a deadpan barb that turns Poplin's premise back on him, and only occasionally by literalness (M04-C04 §Ⅱ) [0.5: primacy corrected (U8 G3-F04)]. Konev can also be openly barbed (M04-C08 §Ⅴ; M05-C07 §Ⅱ) [0.3: bound (U4 G2-F21)] | F-S12 O081; F-S09 §8 |
| Kesselring / Boltik / Lang | Front-stage / backstage dual register (MECH-S11-8) | Kesselring drops the front stage when he moves openly against his father, before any kinship address; the given name with お前 then triggers rage (M04-C09 §Ⅱ). Kinship raised earlier leaves his keigo intact (M03-C09 §Ⅱ) [0.3: "cannot hold the front stage once kinship is invoked" corrected (U4 G1-F04; finding erratum FE-08)]; Boltik's masks are narrator-marked; Lang's contrast is attested by others | F-S11 §4 |

## 8. Admirals missing from baseline document 13 (R-067)

| Subject | Distinguishing trigger and response | Characteristic error | Voice marker | Model |
|---|---|---|---|---|
| Kessler | Legality applied selectively by target (R-070); draws the public/private line explicitly | Tolerates subordinates' harshness toward fanatics | (model §6) | MODEL_KESSLER |
| Lang | A narrator-marked hinge at M06-C08 (R-072); humiliation becomes vendetta | Invokes the sovereign to silence argument | Front-stage/backstage contrast | MODEL_LANG |
| Mecklinger | Withdraws under responsibility; fact-finding before force | — | Historian's measured blame; aesthetic irony | COMPACT_MECKLINGER |
| Wahlen | Goal discipline; rescue over self-protection | Baited through his objective | 私 + 卿; rare narrator-marked joke | COMPACT_WAHLEN |
| Lutz | Coherence-based authentication; delegates outside his domain | Beaten by deliberate incoherence | おれ to subordinates. (私事ながら to the Emperor, M09-C04 §Ⅲ, is a single instance shared with Mecklinger, G01-C03 §Ⅲ; not a distinguishing marker) [0.2: downgraded (Review B C17)] | COMPACT_LUTZ |
| Eisenach | Speech held in reserve; decisive intervention | — | Gesture code; no direct utterance attested in the windows checked [0.3: "rare full utterance" removed: the vigil rebuke is Mittermeyer's (U4 G1-F01; finding erratum FE-03)] | COMPACT_EISENACH |
| Fahrenheit | Loyalty to the institution; open refusal of an unprofessional order | — | 私 to Reinhard; おれ privately | COMPACT_FAHRENHEIT |
| Kempf | Competition-driven rashness; takes correction | Tactical haste in one campaign | Warm plain speech to his wife [0.4: addressee corrected (U5 G2-F06)]; coarse ミュラーの孺子 under pressure | COMPACT_KEMPF |

## 9. Limits

- The matrix compares models; it does not test them. Test C probes (sealed) test whether a reader can tell the subjects apart.
- Cells marked "(model §6)" or "(model)" were not condensed here to avoid unsupported compression; the model holds the evidence.
- Several dimensions are untested for Oberstein (interiority after M01), Eisenach (speech) and Evangeline (her own tastes). Those are gaps, not traits.
