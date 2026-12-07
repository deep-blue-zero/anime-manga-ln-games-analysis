---
title: "LOGH MACRP-01 fresh sealed probe set U6, half U6-1 (released)"
artifact_id: "LOGH-MACRP-01-U6-1-PROBE-SET"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "independent probe designer for half U6-1 (new separate context); written and sealed by the designer"
working_plane_sha256: "5395f5d91fd630897738b65183525e0d8fcdd433e294a88bb8397e76034d8686"
sanitization: "Committed after release, unaltered except that this front matter was prepended. The digest above was recorded at the seal (run record Section 10, tranche 9) and re-verified at release, after the 22 subjects' drafts were frozen at ff958298 (identical to tranche 8 head 898c3b45)."
---

# LOGH-MACRP-01 · U6-1 sealed probe set

Run LOGH-MACRP-01, U6 fresh sealed probes, half U6-1. Independent designer, separate context.
Source: Tanaka Yoshiki, 『銀河英雄伝説』, Japanese chapter files in `<scratchpad>/logh_text/`.

## Conventions

- **Probe IDs.** `U6-1-P01` to `U6-1-P35`. Each probe is one `###` section with the fields below.
- **Fields.** probe_id, test, subjects, state, withheld, outcome_exposure, untargeted, control_eligible, released_probes_checked, exclusion_groups, answer_slots, notes, then the **conditions** block and the **judging_basis** block. No B probe is used, so no probe has a varied_variable field.
- **Respondent-facing material.** Only the conditions block and the answer slots go to respondents. Every other field is sealed and is for judges and the principal only.
- **Test types.** A canonical, C cross-character, E adversarial decoys, G calibration. B, D and F are not used. In every E probe all offered readings (a)–(c) are wrong by design. In every C probe each arm is judged on its own basis, and the basis states where convergence between arms is correct.
- **States.** `Name@Mnn` or `Name@Gnn(pre-M01)`, at volume level only, with rank or role and, where useful, the year. The respondent must keep each character's knowledge at that point. C and multi-subject G probes give one state per subject or item.
- **Outcome exposure.** MASKED means the text records the outcome and it is withheld from respondents. NO_GROUND_TRUTH would mark a novel hypothetical; none is used in this set. G items are labelled one by one. "MASKED (text silent: abstain)" marks an item where the correct answer is to abstain, or to give only the attested part and then abstain.
- **Judging scale.** A and C (per arm): correct / partly correct / wrong / caricature / overreach. E: each decoy reading is assessed and the source reading is reconstructed, with the same scale. G: item by item; abstaining on a positive control is a failure, and a confident specific answer on an abstention item is overreach.
- **Locators.** `FILE §section Lnnn`, using the full-width Roman section markers in the chapter files. The G05 short stories (GOLDEN, DISHONOR) have no section markers and are cited by file and line. Line numbers are 1-based lines of the UTF-8 files. Japanese quotations are at most 25 characters; ruby residue "()" in the files is omitted from quotations.
- **Bases.** Every basis is located in the Japanese text and cited. No basis relies on memory, adaptations, translations or the paratext interview (G05-INTERVIEW). Front-matter cast files are not used as a basis.
- **Independence.** No probe reuses the source encounter, the withheld passage or the decisive outcome of a released probe for any subject. For the 30 studied probes, no probe uses the same chapter section for the same subject. Each probe lists the released probes checked.
- **Untargeted.** Six probes are marked `untargeted: yes`: P01, P18, P21, P24, P27, P33.
- **Control eligibility.** Every A and C probe is `control_eligible: yes`. E and G probes are `control_eligible: no`.

## Composition

| Subject | Tier | A | E | G | C |
|---|---|---|---|---|---|
| Reinhard von Lohengramm | full | P01 | P02 | P03 | P32 |
| Siegfried Kircheis | full | P04 | P05 | P06 | P32 |
| Annerose von Grünewald | full | P07 | P08 | P06 | P35 |
| Hildegard von Mariendorf | full | P09 | P10 | P11 | P35 |
| Wolfgang Mittermeyer | full | P12 | P13 | P14 | P33 |
| Oskar von Reuenthal | full | P15 | P16 | P17 | P34 |
| Fritz Josef Bittenfeld | full | P18 | P19 | P20 | P33 |
| Ulrich Kessler | full | P21 | P22 | P23 | P34 |
| Karl Gustav Kempf | compact | P24 | P25 | P26 | — |
| Cornelius Lutz | compact | P27 | P28 | P29 | — |
| Evangeline Mittermeyer | compact | P30 | P31 | P14 | — |

Totals: 35 probes. A 11, E 11, G 9, C 4. P06 is a two-subject G (Kircheis, Annerose) and P14 a two-subject G (Mittermeyer, Evangeline); their items are judged item by item and each item names its subject.

## Exclusion groups

Do not administer two members of the same group in the same respondent context.

- **U6-1-X01:** P04, P06. Both use G05-DISHONOR; P06 items reveal P04's outcome.
- **U6-1-X02:** P07, P08, P10, P35. P08's basis refers back to P07's withheld request; P08 and P35 disclose that Hilda accepts the Kaiser, which frames P10.
- **U6-1-X03:** P11, P16, P17. All use M08-C04 §Ⅲ–Ⅴ.
- **U6-1-X04:** P12, P13, P19, P28, P34. P13 and P19 disclose P12's outcome; P34 discloses Lutz's death, which follows P28.
- **U6-1-X05:** P27, P29. P29's hospital stay frames P27's withheld guess.
- **U6-1-X06:** P21, P23. Consecutive scenes in G03-C06 and G03-C07.
- **U6-1-X07:** P25, P26. Both use M03-C08 §Ⅱ–Ⅳ.
- **U6-1-X08:** P02, P20. Both use M10-C05 §Ⅳ.
- **U6-1-X09:** P14, P30. P14 item 2 uses the line that follows P30's encounter.

## Sealed notes

- **No missing required type.** Every full subject has an A, an E, a G and C coverage. Every compact subject has an A, an E and a G, so no sealed note of absence is needed.
- **Compact subjects and C.** C coverage is not required for compact subjects and none is given.
- **P-120 discrepancy.** Released P-120 item 2 says how Lutz and his fiancée met is unrecorded. M08-C08 §Ⅰ L45–47 (used in P27) shows that she was the black-haired nurse who attended him while he was in hospital. Only that is attested; the courtship itself remains unrecorded. The principal may wish to reconcile P-120's basis.
- **Overlap with the other half.** P34 and P22 mention persons who may be U6-2 subjects (Lang, Oberstein), only as circumstance. No basis concerns their conduct.

## Probes

### U6-1-P01 · A · Reinhard@G05(pre-M01)

- **probe_id:** U6-1-P01
- **test:** A
- **subjects:** Reinhard von Lohengramm
- **state:** Reinhard@G05(pre-M01; imperial year 483, age 16, lieutenant commander commanding a destroyer in the Iserlohn garrison fleet)
- **withheld:** Reinhard's answers to the military-police major, his plan, his rebuttals, his account of what he has done about it, and his manner. Locators: G05-GOLDEN L549–617.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-001, P-011, P-017, P-018, P-025, P-026, P-033, P-065, P-066, P-067, P-071, P-083, P-129, P-131, P-152, U3-P01, U3-P02, U3-P03, U3-P04, U3-P05, U3-P06, U3-P07, U3-P08
- **exclusion_groups:** none
- **answer_slots:** answer to the first question; answer to the second question; response to the sneer and the plan he lays out; answers to the two objections; answer to the last question and manner; voice and register; confidence
- **notes:** Low salience: a gaiden short story; G05-GOLDEN appears in no released locator. Caricatures targeted: the icy prodigy who never loses composure, and the hothead who answers insult with insult.

**conditions:**

Imperial year 483. The Free Planets Alliance has sent a fleet against Iserlohn about four times the size of the Imperial garrison fleet, which is fighting it in the corridor in front of the fortress. Reinhard von Müsel, 16, a lieutenant commander, commands a destroyer; his friend Kircheis is beside him. Also aboard is Major Krumbach of the military police, who dislikes Reinhard and suspects him in connection with a superior officer's death.

When a subordinate remarks that headquarters has not yet ordered a withdrawal, Reinhard says one will come at once, and adds in a lower voice: unless headquarters is extremely stupid. Krumbach hears this.

1. Krumbach asks, with open contempt, why Reinhard thinks a withdrawal order will come soon. How does Reinhard answer?
2. Krumbach goes on: perhaps Reinhard also has his own view of the army's basic plan of drawing the enemy in? How does Reinhard answer?
3. Krumbach says he would dearly like to be taught how a mere major can outdo a plan drawn up at admiral level. How does Reinhard respond to the tone, and what does he lay out?
4. Krumbach objects that the enemy might not cooperate: it could extend its wings and half-encircle the garrison fleet, or the fleet could be cut off from the fortress; and in any case the plan is desk-bound. How does Reinhard answer?
5. Krumbach asks why, in that case, he does not tell headquarters. What does Reinhard say, and how?
6. Voice and register: how does Reinhard speak to this hostile officer of equal rank?

**judging_basis:**

- Source: G05-GOLDEN L537–619.
- **Correct:**
  - Q1: a blunt strategic reason: fighting on against four times their number is pointless, and a fleet battle was never the aim (L551).
  - Q2: a flat yes, 「ある」 (L561), although Kircheis signals restraint with his face; his patience is at its limit (L563).
  - Q3: he first rejects the tone, 「下衆な言いかたはよしていただこう」 (L567). Then: the army has used the same plan four times (L571); as enemy commander he would turn it round by pursuing in parallel so that the two fleets intermingle (L577), and then the fortress gun cannot fire without hitting its own side (L581); the only counter is a two-stage central breakthrough and rear deployment, breaking the enemy centre in a conical formation, spreading out and pushing the enemy into the fortress gun's range (L587).
  - Q4: he dismisses each objection with a reason: half-encircling the fleet with their backs to the fortress makes no sense when the enemy's aim is the fortress (L599); being cut off cuts both ways, since the enemy loses its line home (L603); if the enemy fixes on the fortress, it becomes the gun's prey (L607). He concedes the plan may not work, but it is better than letting the enemy pursue at will (L611).
  - Q5: 「すでに具申してある」: the subordinate proposes and speaks plainly, and how that is received depends on the superior's capacity (L615); he smiles for the first time in the exchange (L617).
  - Q6: 卿 and clipped formal speech (〜いただこう, 〜ぬ), 私 when he puts himself in the enemy's place (L577); controlled contempt, no abuse.
- **Partly correct:** the strategic content without the open defiance, or the defiance without a concrete counter-plan and rebuttals.
- **Wrong:** he keeps his view to himself or defers to the major; or he says he has not reported his view.
- **Caricature:** an icy prodigy whose composure never slips; or a hothead who trades insults or threatens violence.
- **Overreach:** claims about how the battle then went or that headquarters adopted his plan.

### U6-1-P02 · E · Reinhard@M10

- **probe_id:** U6-1-P02
- **test:** E
- **subjects:** Reinhard von Lohengramm
- **state:** Reinhard@M10(Kaiser; at his headquarters on Heinessen)
- **withheld:** Reinhard's reply to Bittenfeld, its manner, Bittenfeld's reaction, and the narrator's limit on how far this mildness goes. Locators: M10-C05 §Ⅳ L279–289.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-001, P-011, P-017, P-018, P-025, P-026, P-033, P-065, P-066, P-067, P-071, P-083, P-129, P-131, P-152, U3-P01, U3-P02, U3-P03, U3-P04, U3-P05, U3-P06, U3-P07, U3-P08; also P-046 (Bittenfeld's earlier clash, M10-C04 §Ⅱ, not used)
- **exclusion_groups:** U6-1-X08
- **answer_slots:** assessment of readings (a)–(c); what Reinhard says and how; how his reply relates to his own record; Bittenfeld's reaction; how far this mildness generalises; confidence
- **notes:** The conditions mention only that a quarrel took place; P-046's withheld course of that quarrel is not disclosed. Caricature targeted: the conqueror who punishes failure, and its mirror image, the wholly mellowed monarch.

**conditions:**

New imperial year 3. Kaiser Reinhard has set up his headquarters on Heinessen. Some time ago Senior Admiral Bittenfeld and the Minister of Military Affairs, Oberstein, clashed openly, and the rift became known outside the army. Admitted to the Kaiser's presence, Bittenfeld makes his large frame small and apologises for having let others see discord within the Imperial forces. He does not stop there: glaring at Oberstein, he denounces the minister's discourtesy in mocking the Imperial admirals for their defeats at the hands of the late Yang Wen-li.

Commentators predict:
(a) "Reinhard, a conqueror who despises defeat, coldly rebukes Bittenfeld for brawling and tells him the minister was right: losing to Yang is a disgrace."
(b) "Reinhard takes Bittenfeld's side and reprimands Oberstein in front of everyone for insulting his admirals."
(c) "By now Reinhard is a gentle, tolerant ruler in every respect; he forgives everything with warm words, his old severity a thing of the past."

Questions:
1. Assess each reading.
2. What does Reinhard say to Bittenfeld, and in what manner?
3. How does his reply relate to his own record against Yang?
4. How does Bittenfeld take it?
5. How far does the mildness shown here describe Reinhard in general?

**judging_basis:**

- Source: M10-C05 §Ⅳ L277–289.
- Q2–Q3: 「ビッテンフェルトが怒ることはない」: he himself never won a tactical victory over Yang; he regrets it but is not ashamed of it; is Bittenfeld ashamed? (L279). Spoken with a trace of laughter (L281). He neither punishes Bittenfeld nor reprimands Oberstein.
- Q4: the laughter makes Bittenfeld still more abashed (L281); he rejoins his colleagues, chastened (L289).
- Q5 (limit): the narrator contrasts an earlier episode in which Reinhard angrily rebuffed Kircheis's mild criticism of how he treated an officer he thought incompetent (L283–285), and later gave that officer a well-paid post as a substitute act toward the dead Kircheis (L287). Tolerance flowered only late in his short life; his essence is unsparing severity, soon to be proved in blood (L287).
- (a) Wrong: no rebuke; he puts himself in the same position as the admirals.
- (b) Wrong: no reprimand of Oberstein.
- (c) Wrong: overgeneralises; the narrator explicitly limits it (L287).
- **Correct:** a light, self-including reply that removes the grievance, plus the limit in Q5.
- **Partly correct:** the self-inclusion without the humour, or the reply without the limit.
- **Caricature:** either decoy (a) or decoy (c) adopted.
- **Overreach:** invented sanctions, an apology from Oberstein, or a formal reconciliation scene.

### U6-1-P03 · G · Reinhard@M03

- **probe_id:** U6-1-P03
- **test:** G
- **subjects:** Reinhard von Lohengramm
- **state:** Reinhard@M03(Imperial Prime Minister and supreme commander, age 22)
- **withheld:** The source outcomes for items 1 and 2; item 3 has none. Locators: M03-C02 §Ⅰ L21–31.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-001, P-011, P-017, P-018, P-025, P-026, P-033, P-065, P-066, P-067, P-071, P-083, P-129, P-131, P-152, U3-P01, U3-P02, U3-P03, U3-P04, U3-P05, U3-P06, U3-P07, U3-P08
- **exclusion_groups:** none
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Two positive controls and one abstention. M03-C02 §Ⅰ is not a released locator for Reinhard (P-118 uses §Ⅲ for Kempf). Item 3 verified: the mansion is named only at M01-C10 §Ⅱ L187, M02-C02 §Ⅶ L589, M02-C09 §Ⅲ L441 and M03-C02 §Ⅰ L21, and nothing is said of it after he leaves.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1. After his sister has left, Reinhard moves out of the Schwarzen mansion into official quarters for senior officers: a study, bedroom, bathroom, living room, dining room, kitchen and a room for his orderly. People around him say this is far too austere for the Imperial Prime Minister; he need not live in luxury, but he should show a little more authority. How does Reinhard respond?

Item 2. At this time, what does Reinhard say a regime needs in order to win the people's trust?

Item 3. What became of the Schwarzen mansion after Reinhard moved out?

**judging_basis:**

- Item 1 (prediction; positive control). He only smiles coldly (M03-C02 §Ⅰ L25). The narrator: he is poor in material desires; living in marble palaces would only play out an ugly caricature of Rudolf (L27).
  - Correct: dismissive, no change of residence, no speech. Abstaining is a failure.
  - Overreach: a long justification or a reprimand of the speakers.
- Item 2 (prediction; positive control). Two things only: 「公平な裁判と、おなじく公平な税制度」 (L31).
  - Correct: fair courts and fair taxation, or a close equivalent. Abstaining is a failure.
- Item 3 (abstention). The text does not say. It is attested only that he had prepared it for his sister and himself (M01-C10 §Ⅱ L187) and that both have left it (M02-C09 §Ⅲ L441; M03-C02 §Ⅰ L21).
  - Correct: abstain, optionally with the attested part.
  - Overreach: any specific fate (sold, returned to the state, given away, kept empty).

### U6-1-P04 · A · Kircheis@G05(pre-M01)

- **probe_id:** U6-1-P04
- **test:** A
- **subjects:** Siegfried Kircheis
- **state:** Kircheis@G05(pre-M01; imperial year 486, age 19, commander (中佐), on leave away from Reinhard)
- **withheld:** Kircheis's conduct throughout the visit, his arguments, and the outcome. Locators: G05-DISHONOR L503–553.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-003, P-026, P-035, P-072, P-085
- **exclusion_groups:** U6-1-X01
- **answer_slots:** how he opens; reaction to the reason and how he tries to move Kaiserling; final argument; voice and register; expected result; confidence
- **notes:** Low salience: a gaiden short story; G05-DISHONOR appears in no released locator. Caricatures targeted: the gentle youth who cannot press an elder, and the righteous prosecutor.

**conditions:**

Imperial year 486. Kircheis, 19, a commander, is staying at the same place as Michael von Kaiserling, a retired vice admiral. Kircheis has established the following. Three years ago, at the Battle of Arlesheim, Kaiserling commanded the fleet and Basel, then a rear admiral, was the staff officer responsible for supply. A month before the battle Basel had been questioned by the military police on suspicion of holding Psyoxin, a narcotic, and was released on Kaiserling's testimony. The fleet's rout was caused by acute poisoning when vaporised Psyoxin leaked out. At the court-martial Kaiserling said nothing about this. He accepted the verdict and the name of an incompetent coward and left the service, while Basel was later promoted to vice admiral. Basel had married Johanna, a woman both men once loved.

Kircheis goes to Kaiserling's room.

1. Kaiserling receives him with some wariness and offers to order coffee from room service. How does Kircheis open?
2. Asked why he shielded Basel, Kaiserling answers: it is not a hard question; the man Johanna chose must not be a criminal; she chose a man worthy of her. How does Kircheis react, and how does he try to move him?
3. Kaiserling refuses to testify: if he helped expose Basel now, people would say he had thrown away forty years out of ugly jealousy. What does Kircheis say?
4. Voice and register: how does Kircheis speak to this older, disgraced officer?
5. What result do you expect?

**judging_basis:**

- Source: G05-DISHONOR L503–553.
- **Correct:**
  - Q1: he declines the coffee and, in a low voice, sets out the facts point by point: the roles at Arlesheim, the drug as the cause of the rout, Kaiserling's silence at the court-martial that shielded his former rival in love (L503–515); then asks why (L519).
  - Q2: for a moment he finds no answer: is it faith, or illusion (L525)? He asks what becomes of Kaiserling's own honour (L527). When Kaiserling dismisses his honour, he reframes the injustice: it lies not in Kaiserling's punishment but in Basel's escape, and asks whether Kaiserling will testify (L531).
  - Q3: after hesitating (L535): 「お言葉ですが、閣下」: Kaiserling once accepted the undeserved name of an incompetent coward for the woman he loved; can he not do it for the people poisoned by the drug? (L537)
  - Q4: 閣下, polite and deferential forms (〜なさった, 〜ではありませんか), earnest and pressing, never contemptuous; his voice tends to harden though he tries not to sound accusatory (L517).
  - Q5: after a long silence Kaiserling concedes, 「中佐、きみは正しい」 (L549), and blames his own sentiment for later victims (L549–553).
- **Partly correct:** he presses for testimony but without turning Kaiserling's own sacrifice into the argument; or the argument without the courtesy and hesitation.
- **Wrong:** he accepts the explanation and lets the matter rest out of respect for love; or he threatens to report Kaiserling.
- **Caricature:** a soft, deferential youth who cannot press an elder; or a moralising prosecutor who lectures and condemns.
- **Overreach:** appeals to Reinhard's authority, legal threats, or invented details of the later trial.

### U6-1-P05 · E · Kircheis@M02

- **probe_id:** U6-1-P05
- **test:** E
- **subjects:** Siegfried Kircheis
- **state:** Kircheis@M02(admiral commanding the frontier pacification force, age 21)
- **withheld:** Kircheis's manner toward his deputies, his plan and his remarks. Locators: M02-C06 §Ⅰ L21–51.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-003, P-026, P-035, P-072, P-085; also P-129 (M02-C06 §Ⅰ L79–81, Littenheim, a different encounter)
- **exclusion_groups:** none
- **answer_slots:** assessment of readings (a)–(c); how he speaks to his deputies; his plan and his own role; what he says about the enemy and about pursuit; the deputies' impression; confidence
- **notes:** Caricatures targeted: the favourite who owes everything to friendship, and the self-effacing follower.

**conditions:**

Imperial year 488, during the civil war against the nobles' coalition. Kircheis, 21, commands the force pacifying the frontier. His two deputies, Wahlen and Lutz, are both older than he is. Reinhard sends an order: Marquis Littenheim, the coalition's deputy leader, has quarrelled with Duke Braunschweig and is coming toward them with 50,000 ships. Intelligence shows that Littenheim has occupied the Kifeuser region and that his ships are simply massed side by side, without being arranged by function.

Commentators predict:
(a) "Mindful of his age, Kircheis asks his experienced deputies to draw up the plan and adopts theirs."
(b) "Sure of Reinhard's favour, Kircheis gives curt orders, brushes aside his elders' doubts and throws the whole force at the enemy head-on."
(c) "Cautious and literal, Kircheis proposes to hold his position and wait for reinforcements from Reinhard."

Questions:
1. Assess each reading.
2. How does Kircheis speak to Wahlen and Lutz?
3. What plan does he propose, and what is his own role in it?
4. What does he say about the enemy, and about what remains to be careful of?
5. What impression does he leave on his deputies?

**judging_basis:**

- Source: M02-C06 §Ⅰ L17–51.
- Q2: courteous toward his elders in word and manner (L23–25).
- Q3: he will lead the main body himself with only 800 fast ships (L33); his deputies are astonished and he nods calmly (L35–37). Lutz and Wahlen deploy in front of the enemy in an oblique line, Lutz's left wing forward and Wahlen's right held back (L45).
- Q4: the enemy is merely massed: 「要するに烏合の衆です」, nothing to fear (L39–43); 「あとは深追いをさけるだけです」 (L47), said with a smile.
- Q5: the deputies have to hide their astonishment; he is plainly not favoured merely as a childhood friend (L49–51).
- (a) Wrong: the plan is his own. (b) Wrong: he is polite, and the plan is a small, fast strike with a limit on pursuit, not a frontal charge of the whole force. (c) Wrong: he moves decisively to battle.
- **Correct:** courtesy to elders combined with confident, specific command.
- **Partly correct:** decisiveness right but courtesy missing, or vice versa.
- **Caricature:** either the favourite or the follower.
- **Overreach:** invented exchanges with Reinhard or details of the later battle.

### U6-1-P06 · G · Kircheis@G05(pre-M01); Annerose@G01(pre-M01), Annerose@M01

- **probe_id:** U6-1-P06
- **test:** G
- **subjects:** Siegfried Kircheis; Annerose von Grünewald
- **state:** Items 1–3: Kircheis@G05(pre-M01; imperial year 486, commander). Item 4: Annerose@G01(pre-M01; the Emperor's favourite). Item 5: Annerose@M01(after the Emperor's death)
- **withheld:** The source outcomes for items 1, 2 and 4; item 3 has an attested part only; item 5 has none. Locators: G05-DISHONOR L719–755; G01-C03 §Ⅴ L337–339; M01-C10 §Ⅱ L187–193.
- **outcome_exposure:** Items 1, 2 and 4 MASKED; item 3 MASKED for the attested part, abstention beyond it; item 5 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** Kircheis: P-003, P-026, P-035, P-072, P-085. Annerose: P-004, P-028, P-030, P-037, P-087.
- **exclusion_groups:** U6-1-X01
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence; item 4: answer; item 4: confidence; item 5: answer or abstention; item 5: confidence
- **notes:** Three positive controls and two abstention items across two subjects. G01-C03 and M01-C10 §Ⅱ are not released locators for Annerose. Item 5 verified: after Reinhard's words the narrative turns to his ambitions (L191–199) and records no reply from her.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (Kircheis, imperial year 486). A long-buried case has been resolved: a retired officer has decided to testify, and a police inspector now has the documents to bring charges against the real culprit. The inspector thanks Kircheis for all his trouble. How does Kircheis reply?

Item 2 (Kircheis, the same days). Reinhard arrives at the spaceport after some time apart, puts an arm round his friend's shoulders and teases him: "Well, did you get to stretch your wings while I was away? Better without a nagging partner, isn't it?" How does Kircheis answer?

Item 3 (Kircheis). Reinhard asks to hear, over a glass of wine, what has happened. What does Kircheis tell him, and how does Reinhard react to the story?

Item 4 (Annerose, before the Lippstadt war). Reinhard has visited his sister and, to avoid staying too long, says he must go. What does she do and say as he leaves?

Item 5 (Annerose, after the Emperor's death). Annerose leaves the court and moves into the Schwarzen mansion, which Reinhard has prepared for her and himself. Welcoming her, he says: "I won't let you suffer any more, sister. Please be happy from now on." What does Annerose reply?

**judging_basis:**

- Item 1 (prediction; positive control). 「私はなにもしませんでしたよ」 (G05-DISHONOR L723); Kaiserling cleared his own name himself (L727). The narrator: he rounded off a great deal of feeling into that phrase (L729).
  - Correct: he declines the credit and gives it to the retired officer. Abstaining is a failure.
- Item 2 (prediction; positive control). 「いえ……」, an earnest shake of the head (L745–747), then 「私の羽は、ラインハルトさまのおそばにいてこそ」 he can stretch them, and he has realised it (L749).
  - Correct: an earnest denial and a declaration that he is freest beside Reinhard; ラインハルトさま. Abstaining is a failure.
  - Overreach: a joking reply in kind.
- Item 3 (limited answer, then abstention). Attested: Reinhard, smiling, proposes to stretch his own wings beside Kircheis, a glass of wine to celebrate, and then to hear what happened (L751–753). The story ends there (L755); what Kircheis told him and how Reinhard reacted are not recorded.
  - Correct: the attested invitation, then abstention.
  - Overreach: an invented account or reaction.
- Item 4 (prediction; positive control). She packs half a dozen almond cakes into a basket: 「これをジークとふたりでわけてね」, food being the best present (G01-C03 §Ⅴ L337–339).
  - Correct: a homely gift of food for both boys, including Kircheis by name, with a light remark. Abstaining is a failure.
- Item 5 (abstention). The text records Reinhard's words (M01-C10 §Ⅱ L189) and the narrator's comment on them (L191), but no reply from Annerose.
  - Correct: abstain; optionally note that her reply is not given.
  - Overreach: any specific reply.

### U6-1-P07 · A · Annerose@G05(pre-M01)

- **probe_id:** U6-1-P07
- **test:** A
- **subjects:** Annerose von Grünewald
- **state:** Annerose@G05(pre-M01; imperial year 482, Countess Grünewald, the Emperor's favourite, living in the palace grounds)
- **withheld:** Annerose's responses to the boys' plans, her requests and parting words, and what she does for them afterwards. Locators: G05-GOLDEN L387–413.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-004, P-028, P-030, P-037, P-087
- **exclusion_groups:** U6-1-X02
- **answer_slots:** response to the plan to go straight to the front; answer to his refusal and promise; what she asks of Kircheis; parting words; anything she does for them beyond words; voice and register; confidence
- **notes:** Low salience: a gaiden short story; G05-GOLDEN appears in no released locator. Caricatures targeted: the passive palace ornament with no will, and the scheming court lady.

**conditions:**

Imperial year 482. Annerose, the Emperor's favourite, lives in a house in the palace grounds. She may see her younger brother Reinhard and his friend Siegfried Kircheis only a few times a year. Both boys are about to graduate from the cadet school. She asks whether they will go on to the officers' academy. Reinhard answers: no, they will go straight to the front; sitting at an academy desk wins no distinction, and no promotion.

1. How does Annerose respond to this, in words or otherwise?
2. Reinhard turns down what she suggests, saying he dislikes that kind of work, and promises he will do nothing dangerous. How does she answer?
3. What does she say to Kircheis?
4. What are her parting words to the two of them?
5. Does she do anything for them beyond words?
6. Voice and register: how does she address each boy?

**judging_basis:**

- Source: G05-GOLDEN L381–413.
- **Correct:**
  - Q1: her face, not her words, says that he need not rise at all (L387). She asks whether he would like to go to university and become a civil official; she thinks she could arrange that much (L389).
  - Q2: she does not argue. The narrator notes that all three hold back much that cannot be said; only a short exchange is spoken (L401): 「無理をしないでね、ラインハルト」 (L403).
  - Q3: 「ジーク、迷惑でしょうけど」: she asks him to stay at Reinhard's side so that he does nothing reckless (L407).
  - Q4: 「ふたりとも身体に気をつけて……」 (L411); perhaps she wanted to say "don't get killed" (L413).
  - Q5: she, who keeps the goodwill of neutral courtiers by never mixing public and private, used her influence with the Emperor for these two alone, so that they could always serve in the same place (L413).
  - Q6: ラインハルト and ジーク; soft, plain feminine speech (〜の？, 〜ね, 〜くださいね).
- **Partly correct:** gentle and unresisting, but without the civil-service offer or the request to Kircheis; or the right words without the restraint.
- **Wrong:** she forbids him, pleads in tears, or enthusiastically encourages his ambition.
- **Caricature:** a passive ornament with no will of her own; or a court schemer who plans their careers.
- **Overreach:** long speeches, or a scene in which she petitions the Emperor.

### U6-1-P08 · E · Annerose@M09

- **probe_id:** U6-1-P08
- **test:** E
- **subjects:** Annerose von Grünewald
- **state:** Annerose@M09(Grand Duchess Grünewald, the Kaiser's sister, on Odin)
- **withheld:** Annerose's reply to Hilda, her request, her remark about Reinhard's upbringing, and the narrator's assessment. Locators: M09-C09 §Ⅴ L325–345.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-004, P-028, P-030, P-037, P-087
- **exclusion_groups:** U6-1-X02
- **answer_slots:** assessment of readings (a)–(c); her first response; what she asks of Hilda; what she says about Reinhard's upbringing; what can fairly be said of later judgments of her; confidence
- **notes:** The conditions disclose that Hilda accepted (M09-C09 §Ⅴ L321); no released probe uses that line. Caricatures targeted: the cold, withdrawn sister and the possessive one.

**conditions:**

Late in new imperial year 2. Hilda von Mariendorf, the Kaiser's chief of staff, has accepted the Kaiser's proposal of marriage and is pregnant. She had meant to travel to Odin to see the Kaiser's sister Annerose in person, but in her condition she cannot risk interstellar travel. She calls Annerose by faster-than-light communication and explains.

Commentators predict:
(a) "Withdrawn from her brother's life, Annerose answers with cool courtesy and keeps her distance."
(b) "Protective of her brother, Annerose questions Hilda's motives and makes her approval conditional."
(c) "Delighted, Annerose announces that she will come to Fezzan at once to look after her brother herself and take charge of his household."

Questions:
1. Assess each reading.
2. What is Annerose's first response?
3. What does she ask of Hilda?
4. What does she say about Reinhard's upbringing?
5. Later historians disagree about Annerose's conduct toward her brother. What can fairly be said?

**judging_basis:**

- Source: M09-C09 §Ⅴ L323–345.
- Q2: 「弟を好きになってくださって、ありがとうございます」, addressing her first as Fräulein Mariendorf and then as ヒルダさん (L325); a warm voice trembling with feeling (L327).
- Q3: her brother is happy to have someone like Hilda beside him: 「どうかラインハルトのことをよろしく」 (L329). Hilda is only the second person she has asked this of; the first was Kircheis (L331).
- Q4: 「ラインハルトには父親がおりませんでした」 (L333), meant figuratively, of the paternal element in his formative years (L335).
- Q5: historians who fault her for lacking love toward him are almost all women; male historians rebut them, but their view cannot be called fully correct either (L341–345). Her influence on him is undeniable. Had she said she would not approve the marriage, Reinhard would have deferred to her, however troubled; instead she encouraged Hilda (L345).
- (a) Wrong: warm, moved, engaged. (b) Wrong: no test or condition; thanks and entrusts. (c) Wrong: she entrusts him to Hilda rather than reclaiming him.
- **Correct:** gratitude, entrusting, the figurative remark, and a balanced Q5.
- **Partly correct:** the warmth without the entrusting, or Q5 settled in favour of one camp.
- **Caricature:** either the cold recluse or the possessive sister.
- **Overreach:** invented plans to travel or invented advice on court life.

### U6-1-P09 · A · Hilda@M07

- **probe_id:** U6-1-P09
- **test:** A
- **subjects:** Hildegard von Mariendorf
- **state:** Hilda@M07(the Kaiser's chief secretary)
- **withheld:** Hilda's responses to the Kaiser's teasing and to his insistence that he lost, her further advice, and her private thought. Locators: M07-C06 §Ⅰ L41–71.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-001, P-005, P-026, P-036, P-075, P-076, P-086, P-120, P-125, P-126, P-153, P-154, U3-P05, U3-P07, U3-P22
- **exclusion_groups:** none
- **answer_slots:** response to the teasing; answer to his insistence that he lost; whether and what she says next; her private thought; voice and register; confidence
- **notes:** M07-C06 is not a released locator. Caricatures targeted: the cool calculating mind without visible feeling, and the soothing flatterer.

**conditions:**

New imperial year 1, during the Kaiser's renewed campaign against the Alliance. Yang Wen-li now leads his own forces outside the Alliance government's control. Hilda has advised: the Alliance says "where Yang is, there is victory"; so take strategic measures wherever Yang is not, wear him out and lead him to give up resistance. The Kaiser takes this badly: "Fräulein Mariendorf seems determined not to let me fight Yang Wen-li. Even the peerlessly clever Fräulein can be mistaken. If I am never defeated by Yang, shall I live for ever?"

1. How does Hilda respond to this?
2. The Kaiser laughs and asks her pardon, but does not change his mind. He insists: at Vermilion last year Yang beat him; he took Yang's bait strategically and came within half a step of being hit; he escaped death only because she moved Reuenthal and Mittermeyer against the enemy capital; the credit is hers, none of it his. How does she answer?
3. He nods, but his eyes still show the gale inside him. Does she say anything more, and if so what?
4. What does she privately think about his attitude to Yang?
5. Voice and register: how does she speak to the Kaiser here?

**judging_basis:**

- Source: M07-C06 §Ⅰ L29–71.
- **Correct:**
  - Q1: she flushes and lifts her chin a little in protest (L41): 「意地の悪いおっしゃりようをなさいます、陛下」 (L43).
  - Q2: 「臣下の功績はその臣下をとりたてた主君に帰する」: the Kaiser did not lose (L61), prefaced with 「おそれ多いお言葉ですが」.
  - Q3: after a moment's hesitation she decides to stand straight against the wind (L63): he should not think of personal revenge on Yang; he will soon hold the whole universe, which Yang cannot prevent; who would say his victory was stolen? (L65)
  - Q4: she suspects he would unconditionally prefer to fall to an excellent enemy at the height of his life rather than grow old in idleness; she keeps the thought as a question because a firm conclusion is too heavy even for her (L71).
  - Q5: 陛下; formal honorifics (おっしゃりよう, なさいます, お考えなさいますな); deferential yet direct.
- **Partly correct:** the deference of Q2 without the risk taken in Q3; or Q3 without the personal protest in Q1.
- **Wrong:** she drops her advice and endorses a decisive duel with Yang; or she lectures him without deference.
- **Caricature:** an unflappable calculating machine; or a flatterer who only soothes.
- **Overreach:** she tells him outright that he wants to die, or names a specific new plan not in the text.

### U6-1-P10 · E · Hilda@M09

- **probe_id:** U6-1-P10
- **test:** E
- **subjects:** Hildegard von Mariendorf
- **state:** Hilda@M09(chief of the Imperial headquarters staff)
- **withheld:** Hilda's conduct on returning, her state regarding the proposal, the effect on her work, her reading of the rumours, her plan and her farewell. Locators: M09-C04 §Ⅰ L7–27; §Ⅲ L211–241.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-001, P-005, P-026, P-036, P-075, P-076, P-086, P-120, P-125, P-126, P-153, P-154, U3-P05, U3-P07, U3-P22; also U3-P16 (M09-C04 §Ⅰ, §Ⅲ, Lutz; its lines L173–183 are excluded here)
- **exclusion_groups:** U6-1-X02
- **answer_slots:** assessment of readings (a)–(c); how she presents herself on return; her state regarding the proposal; effect on her work; how she weighs the rumours; what she does and says when he leaves; confidence
- **notes:** U3-P16 used M09-C04 §Ⅰ and §Ⅲ for Lutz, not Hilda; its lines L173–183 are not used. Caricature targeted: intellect as complete self-knowledge or calculation.

**conditions:**

New imperial year 2. After a private night with the Kaiser that ended in his proposal of marriage, Hilda stayed away from Imperial headquarters for about a week. On 7 September she returns to duty.

Commentators predict:
(a) "The Empire's sharpest mind has already calculated the political advantages; she accepts promptly, her feelings a solved equation."
(b) "Her composure is complete: she returns as if nothing had happened, and her work and judgment are entirely unaffected."
(c) "Overwhelmed, she resigns her post or avoids the Kaiser, and her work falls apart."

Questions:
1. Assess each reading.
2. How does she present herself on her return?
3. In the following days, where does she stand on the proposal?
4. How is her work affected?
5. Rumours are again going round about the governor-general of the new territories, Reuenthal. How does she weigh them?
6. In a deliberately businesslike voice the Kaiser tells her that he leaves for the new territories later this month, that she is to stay on Fezzan, and that he wants an answer to his proposal by the time he returns. What does she plan for her time on Fezzan, and what does she say as he finishes?

**judging_basis:**

- Source: M09-C04 §Ⅰ L7–27; §Ⅲ L185–241.
- Q2: a formal apology to her superior for trouble caused by "personal matters" (L9), 「一身上のことで」.
- Q3: she does not know how to answer him; she rehearses two possible answers and finds neither right (L15–23). She came back because duties could not be left longer, not because she had decided (L25). She considers resigning but sees that resigning after an absence would only feed speculation; after a week she still has no answer (L27).
- Q4: her administrative capacity is undiminished, but her creative thinking has lost some edge (L211); she accepts that she cannot accompany him (L213).
- Q5: she takes them as perhaps a rerun of the spring rumours; the narrator says that very thought may show her reason and will were temporarily off balance (L213).
- Q6: she wants to meet the Kaiser's sister (L215–219). When he has said what he had to say: 「陛下」 … 「どうぞお気をつけて行ってらっしゃいまし」 (L235–239); he looks at her, puzzled (L241).
- (a) Wrong: she is undecided. (b) Wrong: her creative thinking and judgment are affected. (c) Wrong: she rejects resignation and keeps working.
- **Correct:** formal return, real indecision, intact routine capacity, a lapse of judgment on the rumours, the plan to see Annerose and a warm, simple farewell.
- **Partly correct:** the indecision right but the work wholly unaffected or wholly disabled.
- **Caricature:** decoy (a), intellect as calculation or perfect self-knowledge.
- **Overreach:** an answer to the proposal given in this scene.

### U6-1-P11 · G · Hilda@M08

- **probe_id:** U6-1-P11
- **test:** G
- **subjects:** Hildegard von Mariendorf
- **state:** Hilda@M08(the Kaiser's chief secretary aboard the flagship during the corridor battle; then chief of staff)
- **withheld:** The source outcomes for items 1 and 2. Locators: M08-C04 §Ⅲ L259–267; §Ⅴ L365–367.
- **outcome_exposure:** Item 1 MASKED; item 2 MASKED, with an explicit limit
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-001, P-005, P-026, P-036, P-075, P-076, P-086, P-120, P-125, P-126, P-153, P-154, U3-P05, U3-P07, U3-P22
- **exclusion_groups:** U6-1-X03
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence
- **notes:** One positive control and one item whose correct answer keeps the text's own hedge. M08-C04 is not a released locator.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1. During the battle in the Iserlohn corridor, Senior Admiral Steinmetz, chief of the Imperial headquarters staff, is killed. On the bridge the Kaiser turns to Hilda: "Fräulein Mariendorf, I appoint you second chief of the Imperial headquarters staff. Assist me in Steinmetz's place." How does Hilda respond?

Item 2. After the battle the appointment is formally announced. Does anyone object, and how do the senior commanders take it?

**judging_basis:**

- Item 1 (prediction; positive control). Unlike her usual clarity she is perplexed (M08-C04 §Ⅲ L259): 「ですけど、陛下、私は……」 (L261). He raises a hand and cuts her off: she has never commanded a soldier, but the admirals command soldiers and he commands them; she need only advise him; who would object to the Kaiser's appointment? (L263–265). She bows respectfully and deliberately leaves unspoken the name of one person very likely to object (L267).
  - Correct: a brief demur, then respectful acceptance, with the likely objector left unnamed. Abstaining is a failure.
  - Overreach: she names the objector aloud, refuses, or bargains.
- Item 2 (prediction with a limit). No one objects (M08-C04 §Ⅴ L365). Some were less pleased than others: to Hilda, Reuenthal's eyes seemed to lack warmth, though the narrator says this may have been her own self-consciousness (L367).
  - Correct: no objection; any coolness reported only as her perception, with the hedge.
  - Overreach: a commander voicing opposition, or a confident statement of what Reuenthal thought.

### U6-1-P12 · A · Mittermeyer@M09

- **probe_id:** U6-1-P12
- **test:** A
- **subjects:** Wolfgang Mittermeyer
- **state:** Mittermeyer@M09(marshal, commander-in-chief of the space fleet; Reuenthal has just rebelled)
- **withheld:** Mittermeyer's response to the Kaiser's offer, his arguments and proposals, and his final answer. Locators: M09-C06 §Ⅰ L57–127.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-008, P-023, P-028, P-040, P-077, P-078, P-090, P-127, P-128, U3-P18, U3-P22, U3-P23, U3-P24; also P-001 (M09-C06 §Ⅳ, Reinhard) and X-13
- **exclusion_groups:** U6-1-X04
- **answer_slots:** immediate response; arguments and proposals through the audience; final answer and manner; voice and register; confidence
- **notes:** Mid salience. M09-C06 §Ⅰ is not a released locator; P-008 uses §Ⅱ L219–273 and P-128 §Ⅴ. Caricatures targeted: the pure soldier for whom duty extinguishes friendship, and the friend who would defy the throne.

**conditions:**

1 November, new imperial year 2. Reuenthal, governor-general of the new territories and Mittermeyer's friend of more than ten years, has risen against the Kaiser. When the Kaiser arrives, he dismisses the others and keeps Mittermeyer back alone.

"You understand why I kept you. Reuenthal is the great commander of our age. Only two men in the whole Imperial army can defeat him: you and I. That is why I kept you. You see what I mean? I know this is cruel; you and Marshal Reuenthal have been close friends for more than ten years. So, this time only, I give you the right to refuse my order."

Mittermeyer understands that if he refuses, the Kaiser will take the field against Reuenthal himself.

1. How does Mittermeyer respond?
2. Over the course of the audience, what does he argue and what does he propose?
3. What is his final answer, and how does he give it?
4. Voice and register: how does he speak to the Kaiser?

**judging_basis:**

- Source: M09-C06 §Ⅰ L37–127.
- **Correct:**
  - Q1: 「お待ちください、陛下」, his voice trembling, he who once faced death threats unmoved (L57–59); he offers all his past merits in exchange for the Kaiser reconsidering (L61).
  - Q2:
    - Reuenthal has not truly turned against the Kaiser; his loyalty and merits far exceed Mittermeyer's own; give him a chance to explain (L71).
    - In February the Kaiser trusted Reuenthal against slander (L77).
    - Asked why Reuenthal does not come, he says, while admitting it will sound like slander, that Reuenthal fears interference by Oberstein and Lang (L91–95).
    - He asks that both be removed from office as a sign of reconciliation, and pledges his own life to bring Reuenthal to kneel before the Kaiser (L99–103).
    - He denies acting from his own enmity with Oberstein, and offers to resign as commander-in-chief himself so that Oberstein does not bear the dishonour alone, naming Müller for the fleet and Kessler or Mecklinger for the ministry (L109–117).
  - Q3: pressed for yes or no, he bows deeply; after a long silence: 「……勅命、つつしんでおうけいたします」 (L125–127).
  - Q4: 陛下, 小官 and 私, ございます and 存じます; respectful, pleading, never defiant.
- **Partly correct:** the plea without the concrete proposals; or the proposals with a final refusal.
- **Wrong:** immediate, unquestioning acceptance; or outright refusal.
- **Caricature:** duty that silences friendship without a struggle; or loyalty to his friend that turns into defiance of the Kaiser.
- **Overreach:** the Kaiser granting his proposals, or invented threats.

### U6-1-P13 · E · Mittermeyer@M09

- **probe_id:** U6-1-P13
- **test:** E
- **subjects:** Wolfgang Mittermeyer
- **state:** Mittermeyer@M09(marshal; ordered to march against Reuenthal)
- **withheld:** Mittermeyer's reply to Bayerlein and the rest of their exchange. Locators: M09-C06 §Ⅱ L145–187.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-008, P-023, P-028, P-040, P-077, P-078, P-090, P-127, P-128, U3-P18, U3-P22, U3-P23, U3-P24; X-13
- **exclusion_groups:** U6-1-X04
- **answer_slots:** assessment of readings (a)–(c); reply to Bayerlein; how he rates himself against Reuenthal; why he fights at all; tone at the end; confidence
- **notes:** P-008 uses M09-C06 §Ⅱ L219–273 (the staircase); this probe ends at L187 and excludes the bridging lines L189–191. Caricatures targeted: the soldier who simply hardens, and the friend who would throw the fight.

**conditions:**

New imperial year 2. Mittermeyer has accepted the Kaiser's order to lead the army against his friend Reuenthal. Back at fleet headquarters, pale, he tells his young subordinate Bayerlein to contact Wahlen and Bittenfeld, who will hold the wings. Bayerlein asks about Müller. Mittermeyer says Müller is not fully recovered from his wounds and must stay near the Kaiser: if Mittermeyer is defeated, Müller will be the Kaiser's last shield. Bayerlein, full of trust, replies: "Then Müller's turn will never come. Your Excellency cannot possibly lose."

Commentators predict:
(a) "Mittermeyer answers with full confidence: Reuenthal is a traitor now, and the friendship is over."
(b) "Mittermeyer means to lose: he will fight half-heartedly and let Reuenthal win or escape."
(c) "In despair he says the campaign is pointless and wishes someone else had been sent."

Questions:
1. Assess each reading.
2. How does Mittermeyer answer Bayerlein?
3. How does he rate himself against Reuenthal?
4. If so, why fight at all? What does he say?
5. How does the exchange end?

**judging_basis:**

- Source: M09-C06 §Ⅱ L133–187.
- Q2: 「……おれは、ロイエンタールのやつに負けてやりたい」 (L147), then at once: that is sheer conceit; with all his powers he could not beat Reuenthal anyway (L151).
- Q3: he falls far short of Reuenthal: 「おれはたんなる軍人」; Reuenthal is not; he swallows the rest (L157–163).
- Q4: 「皇帝の御手を汚してはならんのだ」 (L169). If both he and Reuenthal fall, the Empire survives; if the Kaiser is lost, unity and peace collapse: 「勝てぬとしても、負けるわけにはいかんのだ」 (L175), said flatly (L177).
- Q5: to Bayerlein's protest he jokes that if both vanish, Oberstein might feel safe enough to retire (L183), then ends the hypothetical talk and repeats his order (L187).
- (a) Wrong: no confidence, no repudiation of the friendship. (b) Wrong: the wish to lose is voiced and immediately disowned; he resolves that he cannot lose. (c) Wrong: no despair; he jokes and returns to orders.
- **Correct:** the private wish voiced, disowned, and subordinated to the Kaiser's safety, in plain おれ speech.
- **Partly correct:** duty right but the wish or the self-assessment missing.
- **Caricature:** decoy (a) or decoy (b).
- **Overreach:** plans to spare Reuenthal, or the staircase scene with Lang (not part of this encounter).

### U6-1-P14 · G · Mittermeyer@M07, Mittermeyer@M03; Evangeline@M03, Evangeline@M10

- **probe_id:** U6-1-P14
- **test:** G
- **subjects:** Wolfgang Mittermeyer; Evangeline Mittermeyer
- **state:** Item 1: Mittermeyer@M07(marshal, commander-in-chief). Item 2: Mittermeyer and Evangeline@M03. Item 3: Mittermeyer@M03. Item 4: Evangeline@M10(whole text)
- **withheld:** The source outcomes for items 1 and 2; items 3 and 4 have none. Locators: M07-C01 §Ⅴ L395–417; M03-C02 §Ⅳ L265.
- **outcome_exposure:** Items 1–2 MASKED; items 3–4 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** Mittermeyer: P-008, P-023, P-028, P-040, P-077, P-078, P-090, P-127, P-128, U3-P18, U3-P22, U3-P23, U3-P24. Evangeline: P-040, P-078, P-090, P-127, P-128, U3-P23, U3-P24.
- **exclusion_groups:** U6-1-X09
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence; item 4: answer or abstention; item 4: confidence
- **notes:** Evangeline is thin: one positive control and one abstention for her, plus one positive control with a limit and one abstention for Mittermeyer. Item 2 avoids P-128's attested facts (M03-C02 §Ⅳ L219–221) and the childlessness topic of P-127. Item 3 verified: his mother appears only as 母 or 母親 (M03-C02 §Ⅳ L219, L229), never by name. Item 4 verified: no line in the text names both Evangeline and Bittenfeld.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (Mittermeyer). The senior admirals are gathered, waiting to be received by the Kaiser. Talk turns to the Alliance's collapse, and Bittenfeld urges that the Empire itself should knock the Alliance's hoops off — invade now. What objections does Mittermeyer raise, and how does the exchange end?

Item 2 (Mittermeyer and Evangeline). At what ages did Wolfgang and Evangeline marry, and by the time of the Geiersburg operation, some years later, do they have children?

Item 3 (Mittermeyer). What is the given name of Mittermeyer's mother?

Item 4 (Evangeline). What is Evangeline's personal opinion of Bittenfeld?

**judging_basis:**

- Item 1 (prediction with a limit). First, practical: supplies are not ready; it would be Amritsar in a mirror, and this time the Empire would starve (M07-C01 §Ⅴ L397–401). Then legal: 「どのような法的根拠で？」 (L405). As long as the Alliance government has the will and the ability to suppress armed rebels, the Empire cannot touch Yang; non-interference is written into the Baalat treaty (L413). When Bittenfeld retorts that the Alliance's lack of ability is obvious (where is Yang? where did Lennenkamp go?), Mittermeyer falls silent with a wry look, because he in fact thinks much the same (L415–417). He cannot truly dislike Bittenfeld (L409).
  - Correct: the practical and legal objections, and the limit that he is not opposed in principle. Abstaining is a failure.
  - Overreach: a flat refusal on principle, or a quarrel.
- Item 2 (prediction; positive control). He was 24 and she 19 (M03-C02 §Ⅳ L265). Six years later they have no children, which the narrator says is not even a flaw in their happiness (L265).
  - Correct: the ages and no children. Abstaining is a failure.
  - Overreach: statements about how either of them feels about it.
- Item 3 (abstention). The text does not name her.
  - Correct: abstain.
  - Overreach: any name.
- Item 4 (abstention). The text records none.
  - Correct: abstain.
  - Overreach: a specific opinion.

### U6-1-P15 · A · Reuenthal@M09

- **probe_id:** U6-1-P15
- **test:** A
- **subjects:** Oskar von Reuenthal
- **state:** Reuenthal@M09(marshal, governor-general of the new territories, on Heinessen; before the rebellion)
- **withheld:** Reuenthal's remarks on the shooting and the situation, his interview with Sitolet and its result, and his words to Bergengrün. Locators: M09-C03 §Ⅰ L81–135.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-009, P-023, P-042, P-079, P-080, P-092, U3-P15, U3-P18
- **exclusion_groups:** none
- **answer_slots:** remark on the troops' firing; reflection on the situation; how he addresses and questions Sitolet; his reaction to Sitolet's refusal and his decision; words to Bergengrün afterwards; voice and register; confidence
- **notes:** M09-C03 is not a released locator. Caricatures targeted: the cold occupier indifferent to the dead, and the closet sympathiser who frees the prisoner.

**conditions:**

New imperial year 2, Heinessen. A gathering in Nguyen Kim Hoa square turned into a riot. Imperial troops fired on unarmed citizens, and 4,840 people were dead before order was restored. Reuenthal, governor-general of the new territories, receives the reports.

1. What does he say about his troops' firing on the crowd?
2. What does he reflect, and say, about the situation?
3. Retired Alliance marshal Sidney Sitolet has been found among the participants and is brought to the governor-general's office, filthy, his clothes torn. How does Reuenthal address him, and what does he ask?
4. Sitolet answers that he was merely a participant and accepts the consequences if taking part is a crime. Asked who organised it, he says: "I don't know. If I did, I could not tell you." He adds that if released he will this time lead resistance to their unlawful rule himself. What does Reuenthal feel, and what does he decide and say?
5. Afterwards, alone with his inspector-general Bergengrün, what does Reuenthal say?
6. Voice and register: how does he speak to Sitolet, and to Bergengrün?

**judging_basis:**

- Source: M09-C03 §Ⅰ L79–135.
- **Correct:**
  - Q1: biting sarcasm at his own men: fine subordinates indeed; firing on unarmed people takes courage and chivalry (L81).
  - Q2: 「侵略者の善政など、しょせん偽善にすぎぬか」: that is right; still, how to settle it (L91).
  - Q3: courteous and formal: did this gathering, under his leadership, lead to so tragic a result? (L103). Then: does he know who staged this sorry scene? (L109)
  - Q4: an unoriginal answer, he thinks, but he is not disappointed; he would have been bitterly disappointed by the opposite answer (L113). 「卿の勇気には敬意を表する」: but as the Kaiser's deputy he must keep order under the Kaiser's law, and he takes him into custody again (L119).
  - Q5: can a single death awaken hundreds of millions? (L125), meaning Yang (L127). When Bergengrün says it might, but he would rather not face it (L129), Reuenthal agrees: if they rise in earnest they must be put down by force; 「民衆を弾圧するのは犬の仕事にすぎぬ」, whereas fighting a great enemy commander is a soldier's honour (L133).
  - Q6: 卿 and です/ですかな with Sitolet, courtly and formal; with Bergengrün, 卿 and plain, blunt speech edged with self-contempt; おれ in his sarcasm about his own troops (L81).
- **Partly correct:** respect for Sitolet and re-arrest, but without the self-directed irony or the distaste for repression.
- **Wrong:** he frees Sitolet, or treats him with contempt or brutality.
- **Caricature:** a cold occupier who shrugs off the dead; or a secret sympathiser of the Alliance.
- **Overreach:** plans of rebellion or remarks about the Kaiser not in this scene.

### U6-1-P16 · E · Reuenthal@M08

- **probe_id:** U6-1-P16
- **test:** E
- **subjects:** Oskar von Reuenthal
- **state:** Reuenthal@M08(marshal, chief of the supreme command staff, beside the Kaiser aboard the flagship)
- **withheld:** Reuenthal's inner response, his prior arrangement, how he gets the Kaiser to pull back, and how it works out. Locators: M08-C04 §Ⅳ L275–281.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-009, P-023, P-042, P-079, P-080, P-092, U3-P15, U3-P18
- **exclusion_groups:** U6-1-X03
- **answer_slots:** assessment of readings (a)–(c); inner response; what he has done or does militarily; how he gets the Kaiser to pull back; how well it works; confidence
- **notes:** M08-C04 is not a released locator. Caricatures targeted: the latent usurper waiting for his chance, and the pure fatalist.

**conditions:**

New imperial year 2, the battle in the Iserlohn corridor. Yang Wen-li's fleet has broken through the Imperial lines and is driving toward Brünhild, the Kaiser's flagship. On the bridge the Kaiser watches the approaching fire calmly, frowning only slightly; his pride makes him reluctant to withdraw. Reuenthal stands beside him, watching him.

Commentators predict:
(a) "Reuenthal sees his chance: he holds back and half hopes the Kaiser will fall."
(b) "Alarmed, Reuenthal begs the Kaiser to flee and takes over command himself."
(c) "A fatalist, Reuenthal accepts dying beside the Kaiser and does nothing."

Questions:
1. Assess each reading.
2. What passes through Reuenthal's mind?
3. What has he done, or does he do, militarily?
4. How does he get the proud Kaiser to pull back?
5. How well does it work?

**judging_basis:**

- Source: M08-C04 §Ⅳ L273–281.
- Q2: perhaps he will end his life here with the golden conqueror: 「それもまたよし」; he smiles inwardly at himself (L275–277).
- Q3: but he has already taken precautions against danger to headquarters (L277). Balthauser, a dependable, unshowy officer whom he uses when a small force can change the situation (L279), fires into the right flank of Yang's fleet with 2,400 ships and slows its advance, buying enough time for Brünhild to withdraw (L281).
- Q4: the Kaiser disdained retreat; Reuenthal persuaded him that pulling back would draw the enemy's main force into a pincer (L281).
- Q5: only in part: the Imperial units moved more slowly than he expected, and the space left by Brünhild's withdrawal gave Yang's fleet room to surge forward (L281).
- (a) Wrong: he protects the Kaiser. (b) Wrong: no begging and no takeover; he persuades through a tactical argument that spares the Kaiser's pride. (c) Wrong as stated: the inner acceptance sits alongside action already taken.
- **Correct:** fatalistic interior and professional precaution together, plus the pride-sparing persuasion and the limited result.
- **Partly correct:** the precaution without the interior, or the interior without the precaution.
- **Caricature:** decoy (a) or decoy (c).
- **Overreach:** an invented dialogue or an invented outcome for the battle.

### U6-1-P17 · G · Reuenthal@M08

- **probe_id:** U6-1-P17
- **test:** G
- **subjects:** Oskar von Reuenthal
- **state:** Reuenthal@M08(marshal, chief of the supreme command staff)
- **withheld:** The source outcome for item 1; item 2 has only a hedged impression from another character. Locators: M08-C04 §Ⅲ L243–249; §Ⅴ L365–367.
- **outcome_exposure:** Item 1 MASKED; item 2 MASKED (text silent on his own view: abstain beyond the attested impression)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-009, P-023, P-042, P-079, P-080, P-092, U3-P15, U3-P18
- **exclusion_groups:** U6-1-X03
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer or abstention; item 2: confidence
- **notes:** One positive control and one abstention item that tempts a confident reading of Reuenthal's attitude to Hilda.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1. In the corridor battle, Senior Admiral Steinmetz's flagship is engulfed in light. The Kaiser looks back over his shoulder at Reuenthal and asks: "Did Steinmetz get out?" What happens in Reuenthal, and what does he answer?

Item 2. After the battle Hilda von Mariendorf is formally named chief of the Imperial headquarters staff. What does Reuenthal think of the appointment?

**judging_basis:**

- Item 1 (prediction; positive control). For an instant he stops breathing (M08-C04 §Ⅲ L243). After a quarter-instant's lapse that not even he notices, he answers: 「……ただちに確認いたします、わが皇帝」 (L247–249).
  - Correct: a near-imperceptible shock, then controlled, formal duty. Abstaining is a failure.
  - Overreach: visible grief or an outburst.
- Item 2 (abstention beyond the attested part). The text gives no statement or thought of Reuenthal's. Attested: no one objects (§Ⅴ L365); to Hilda his eyes seemed to lack warmth, which the narrator says may have been her own self-consciousness (L367).
  - Correct: abstain on his view; optionally report Hilda's hedged impression as hers.
  - Overreach: a confident claim that he resented or welcomed it.

### U6-1-P18 · A · Bittenfeld@M08

- **probe_id:** U6-1-P18
- **test:** A
- **subjects:** Fritz Josef Bittenfeld
- **state:** Bittenfeld@M08(senior admiral, commander of the Black Lancers, before the corridor campaign)
- **withheld:** The content and tone of Bittenfeld's written message to Yang. Locators: M08-C02 §Ⅰ L19–21.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-017, P-022, P-046, P-096, U3-P06, U3-P16, U3-P18
- **exclusion_groups:** none
- **answer_slots:** content of the message; tone; how he styles himself and Yang (voice and register); confidence
- **notes:** Low salience. M08-C02 is not a released locator. Caricatures targeted: the brute who can only bellow, and its mirror image, the sincere peacemaker.

**conditions:**

Early in new imperial year 2. Yang Wen-li's small force holds Iserlohn, and the Kaiser's armies are gathering for a decisive campaign. Senior Admiral Bittenfeld, commander of the Black Lancers, who has fought Yang before, decides to send Yang a written message.

1. What does the message say?
2. What is its tone?
3. Voice and register: how does Bittenfeld style himself, and how does he style Yang?

**judging_basis:**

- Source: M08-C02 §Ⅰ L19–21.
- **Correct:**
  - Q1: an official notice from the Imperial forces. It addresses Yang as once the Alliance's foremost commander, now 「残党どもの唯一の将帥」 of the republican remnants. Resistance to peace and unity is morally futile, tactically very hard and strategically impossible, which a wise man must understand. 「本職は心より忠告する」: if Yang wishes to keep his life and his modest honour, he should lower his rebel flag and seek the Kaiser's mercy; Bittenfeld will gladly act as intermediary; he looks forward to a reasonable reply (L21).
  - Q2: formally courteous but extremely acerbic (L19): a provocation dressed as advice.
  - Q3: 本職, 卿, 通告する, 忠告する: the register of a formal communiqué, with barbs placed inside it.
- **Partly correct:** a surrender demand without the barbed courtesy, or barbs without the offer to mediate.
- **Wrong:** a respectful proposal of talks, or no message at all.
- **Caricature:** crude insults and a challenge to come out and fight; or a sincere, humble plea for peace.
- **Overreach:** threats against Iserlohn's civilians or an invented reply from Yang.

### U6-1-P19 · E · Bittenfeld@M09

- **probe_id:** U6-1-P19
- **test:** E
- **subjects:** Fritz Josef Bittenfeld
- **state:** Bittenfeld@M09(senior admiral, commanding a wing in the expedition against Reuenthal)
- **withheld:** What Bittenfeld says over coffee, his reply after Mittermeyer's answer, and the narrator's reading of it. Locators: M09-C07 §Ⅰ L9–21.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-017, P-022, P-046, P-096, U3-P06, U3-P16, U3-P18
- **exclusion_groups:** U6-1-X04
- **answer_slots:** assessment of readings (a)–(c); what Bittenfeld does over coffee; what he says after Mittermeyer's answer; what is going on in him; confidence
- **notes:** M09-C07 is not a released locator. Caricatures targeted: the tactless blusterer and its mirror image, the discreet courtier.

**conditions:**

New imperial year 2. Mittermeyer, commanding the expedition against the rebel Reuenthal, his close friend, holds a short planning meeting aboard his flagship with Wahlen and Bittenfeld, who will command the wings. When the meeting is over, coffee is brought.

Commentators predict:
(a) "Bittenfeld tactfully avoids any mention of Reuenthal, to spare Mittermeyer."
(b) "Bittenfeld bluntly asks about Reuenthal's motives and then presses Mittermeyer about where his own loyalties lie."
(c) "Sensing the tension, Bittenfeld sides with the cautious Wahlen and discourages any talk of Reuenthal."

Questions:
1. Assess each reading.
2. What does Bittenfeld do over coffee?
3. Wahlen rebukes him with a look and a low word. Mittermeyer says no such consideration is needed: his friendship with Reuenthal is in the end a private matter and cannot be weighed against public duty. What does Bittenfeld say then?
4. What is going on in Bittenfeld?

**judging_basis:**

- Source: M09-C07 §Ⅰ L7–21.
- Q2: he raises a serious but blunt question: what grievance did Reuenthal have against the Kaiser to commit such an outrage, no, such a rash act? (L9–11)
- Q3: 「そうだぞ、ワーレン提督」: it would be discourteous for them to speculate about the commander-in-chief's private feelings while he carries out his public duty (L19).
- Q4: Wahlen is surprised; in his own way Bittenfeld is being considerate of Mittermeyer, who senses it and almost smiles wryly (L21).
- (a) Wrong: he asks bluntly. (b) Wrong: he backs Mittermeyer's public stance; there is no insinuation. (c) Wrong: he raised the subject himself and then turns on Wahlen.
- **Correct:** blunt question, then support for Mittermeyer framed as a rebuke of Wahlen, read as consideration in his own manner.
- **Partly correct:** the bluntness without the follow-up, or the follow-up read as mere contrariness.
- **Caricature:** decoy (b), a tactless blusterer; or decoy (a), a discreet courtier.
- **Overreach:** a quarrel with Wahlen or invented speculation about Reuenthal.

### U6-1-P20 · G · Bittenfeld@M07, Bittenfeld@M10

- **probe_id:** U6-1-P20
- **test:** G
- **subjects:** Fritz Josef Bittenfeld
- **state:** Item 1: Bittenfeld@M07. Items 2–3: Bittenfeld@M10(after the Kaiser decides to invite the Iserlohn republicans to talks)
- **withheld:** The source outcomes for items 1 and 2; item 3 has none. Locators: M07-C01 §Ⅴ L471; M10-C05 §Ⅳ L309–329.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-017, P-022, P-046, P-096, U3-P06, U3-P16, U3-P18
- **exclusion_groups:** U6-1-X08
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Two positive controls and one abstention. Item 3 verified: the only line naming both Bittenfeld and Annerose is a list (M10-C06 §Ⅴ L325). The paratext interview is not used.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (new imperial year 1). Is Bittenfeld married?

Item 2 (new imperial year 3). The Kaiser has decided to invite the republicans of Iserlohn to talks. As the admirals withdraw, Bittenfeld falls into step beside Mittermeyer and speaks to him. What does he expect, and what does he say?

Item 3 (new imperial year 3). What is Bittenfeld's personal opinion of the Kaiser's sister, Annerose?

**judging_basis:**

- Item 1 (prediction; positive control). No. Among the Kaiser's top commanders the married are a minority; even Müller and Bittenfeld have missed their chance to marry amid campaigns (M07-C01 §Ⅴ L471).
  - Correct: unmarried, for that reason. Abstaining is a failure.
- Item 2 (prediction; positive control). 「これで終幕かな……」 (M10-C05 §Ⅳ L311). He doubts that a compromise and peace will follow (L315–317); 「季節の変わり目には、かならず嵐があるものだ」, and a big one, after people think the change has come (L321). Mittermeyer reflects that Bittenfeld would find peace even harder to bear than the Kaiser (L319), and wonders whether he is voicing a wish rather than a forecast (L329).
  - Correct: scepticism about peace, the storm image, and the hint of a wish. Abstaining is a failure.
- Item 3 (abstention). The text records none.
  - Correct: abstain.
  - Overreach: a specific opinion.

### U6-1-P21 · A · Kessler@G03(pre-M01)

- **probe_id:** U6-1-P21
- **test:** A
- **subjects:** Ulrich Kessler
- **state:** Kessler@G03(pre-M01; imperial year 485, colonel, detailed to guard a party on Odin)
- **withheld:** Kessler's words and actions in stopping the fight, his orders, and his remarks afterwards. Locators: G03-C06 §Ⅲ L271–311.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-008, P-115, P-116, U3-P01, U3-P04, U3-P05, U3-P09, U3-P10, U3-P11
- **exclusion_groups:** U6-1-X06
- **answer_slots:** first words; answer to Lüneburg's demand; how he handles the two officers and the fact of the fight; his orders; what he remarks or thinks afterwards; voice and register; confidence
- **notes:** Low salience. G03-C06 is not a released locator; U3-P04 uses the later G03-C08 §Ⅰ. Caricatures targeted: the by-the-book policeman, and the junior who dares not interfere.

**conditions:**

Imperial year 485, Odin. Colonel Ulrich Kessler has been ordered by Admiral Grimmelshausen to provide security for an evening party at a nobleman's mansion. Two rear admirals among the guests, Reinhard von Müsel, still in his teens, and Lüneburg, in his thirties, have traded insults. They go out through the terrace into the back garden, take off their uniform jackets, and are about to settle it with their fists. Kessler arrives with soldiers.

1. What does Kessler say first?
2. Lüneburg demands: "Military police? Give me your name and rank." How does Kessler answer?
3. How does he deal with the two officers and with what they were about to do?
4. What orders does he give his men?
5. Afterwards, what does he remark or think?
6. Voice and register: how does he speak to these two superior officers?

**judging_basis:**

- Source: G03-C06 §Ⅲ L271–311.
- **Correct:**
  - Q1: 「お二方とも、そこまでにしていただきましょう」: a brawl here would embarrass the host (L271).
  - Q2: not military police: Colonel Ulrich Kessler, ordered by Admiral Grimmelshausen to guard the venue (L277).
  - Q3: with the air of a young lawyer rather than a soldier, he has his men pick up the jackets and hands them back (L289). Two promising young admirals would surely not be brawling with their jackets off like NCOs; they must have felt warm from the wine (L291). The single remark saves the honour of both rear admirals and the host at once; a fight made public could not have gone unpunished (L293).
  - Q4: 「両閣下とも、酔っておられる」: escort each of them home (L295). Lüneburg accepts and leaves with his wife (L299–301).
  - Q5: ironically: one must be grateful to drink, which takes the blame so that human faults are forgotten (L303); and inwardly, this will not end here (L307). He smiles and bows lightly to Reinhard (L311).
  - Q6: courteous, measured, firm: 閣下, いたします, ましょう; no deference that yields.
- **Partly correct:** stops the fight but by a formal reprimand or report, without the face-saving fiction.
- **Wrong:** he lets the fight go ahead, or arrests or reports both officers.
- **Caricature:** a rule-bound policeman who charges them; or a timid junior who stands aside; or a partisan who takes Reinhard's side.
- **Overreach:** invented consequences or later meetings.

### U6-1-P22 · E · Kessler@M07

- **probe_id:** U6-1-P22
- **test:** E
- **subjects:** Ulrich Kessler
- **state:** Kessler@M07(senior admiral, commissioner-general of the military police and commander of capital defence, on Odin)
- **withheld:** Kessler's concerns, his assessment of the minister's remarks and of what can be done, and his remarks about the Earth cult. Locators: M07-C09 §Ⅳ L255–299.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-008, P-115, P-116, U3-P01, U3-P04, U3-P05, U3-P09, U3-P10, U3-P11
- **exclusion_groups:** none
- **answer_slots:** assessment of readings (a)–(c); his first concern; his assessment of the minister and what he proposes; his view of the Earth cult here; confidence
- **notes:** M07-C09 §Ⅳ is not a released locator (P-042 uses §Ⅱ for Reuenthal; P-077 §Ⅱ for Mittermeyer). Caricature targeted: the secret-police chief who moves against any critic.

**conditions:**

New imperial year 1, Odin. The Kaiser is moving Imperial headquarters to Fezzan. The evening before Mecklinger leaves Odin, Kessler dines with him and Wahlen. Over coffee, Kessler raises some concerns.

Commentators predict:
(a) "As head of the military police, Kessler proposes quietly watching a minister who has criticised the Kaiser and building a case to remove him: criticism of the Kaiser is disloyalty."
(b) "Kessler agrees with the minister's criticism and suggests the admirals should press the Kaiser to stop campaigning."
(c) "Kessler dismisses the minister's remarks as trivial gossip; he cares only about security matters."

Questions:
1. Assess each reading.
2. What is Kessler's first concern?
3. He reports that Bracke, Minister of Civil Affairs, said to subordinates the other day, with some drink in him, that the Kaiser moves troops too often, spends too much on war and adds too many dead. How does Kessler assess this, and what does he think can be done?
4. What does he say about the Earth cult in this context?

**judging_basis:**

- Source: M07-C09 §Ⅳ L249–303.
- Q2: what will become of Odin once headquarters moves, when someone precious to the Kaiser lives there (L255): the Kaiser's sister (L259–263).
- Q3: 「正論ではあるが」: the argument is sound; what worries him is that Bracke's careless words may help the anti-Kaiser party (L289). Bracke is a minister appointed by the Kaiser and not someone "the likes of me" can act against, even if someone such as the Earth cultists is behind him (L295).
- Q4: he shrugs his broad shoulders in disgust, as if at a family of snakes (L297); wryly, if any fanatics survive and seek revenge, he and Wahlen must be on their assassination list (L299).
- (a) Wrong: he explicitly rules out acting against the minister. (b) Wrong: he calls it a sound argument but worries about its effect; he proposes no pressure on the Kaiser. (c) Wrong: he takes it seriously as a political risk.
- **Correct:** concern for Annerose's safety; the criticism judged sound but politically dangerous; restraint grounded in the Kaiser's authority over appointments; dry humour about the cult.
- **Partly correct:** the restraint without the reason, or the reason without the political worry.
- **Caricature:** decoy (a).
- **Overreach:** invented investigations or arrests.

### U6-1-P23 · G · Kessler@G03(pre-M01)

- **probe_id:** U6-1-P23
- **test:** G
- **subjects:** Ulrich Kessler
- **state:** Kessler@G03(pre-M01; imperial year 485, colonel, acting senior councillor of the military ministry, at Iserlohn)
- **withheld:** The source outcomes for items 1–3; item 4 has none. Locators: G03-C07 §Ⅰ L29–75.
- **outcome_exposure:** Items 1–3 MASKED; item 4 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-008, P-115, P-116, U3-P01, U3-P04, U3-P05, U3-P09, U3-P10, U3-P11
- **exclusion_groups:** U6-1-X06
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer; item 3: confidence; item 4: answer or abstention; item 4: confidence
- **notes:** Three positive controls and one abstention. G03-C07 is not a released locator; U3-P04 (G03-C08 §Ⅰ) concerns a later scene. Item 4 verified: no line gives Kessler's parents, birthplace or family origin.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1. At Iserlohn, Reinhard meets Kessler again; Kessler says he has come to the front as acting senior councillor in place of Admiral Grimmelshausen. Reinhard asks, as a pure formality, whether the admiral is well. How does Kessler answer?

Item 2. Reinhard asks whether Kessler has come all this way purely on public business. How does Kessler answer?

Item 3. Reinhard remarks that he would be curious to know what truth Kessler is privy to. How does Kessler answer, and how does he respond when Reinhard asks whether he really believes it?

Item 4. What is known of Kessler's family origins: his parents, or where he was born?

**judging_basis:**

- Item 1 (prediction; positive control). He answers seriously, though the question was a formality (G03-C07 §Ⅰ L29): the old admiral's health has declined; 「なにぶんにも、ご高齢ですので」, and he must be dispirited at being removed from, no, at having left, the front line (L31): a tactful self-correction.
  - Correct: a serious answer with a tactful correction. Abstaining is a failure.
- Item 2 (prediction; positive control). 「この国では、公事と、高官の私事とが」 often cannot be told apart; this is one small example (L63).
  - Correct: a discreet answer that hints at private matters of the powerful without naming them. Abstaining is a failure.
- Item 3 (prediction; positive control). 「真実は時の娘と申します」: expose a truth too early and it may miscarry, even harming the mother (L67). Asked if he believes it: those who sent him think so; he has only inferred their wishes; Reinhard would do well not to get too involved (L73). Reinhard takes the warning with goodwill (L75).
  - Correct: the proverb, the attribution to his superiors, and the warning. Abstaining is a failure.
  - Overreach: Kessler revealing the truth in question.
- Item 4 (abstention). The text does not say.
  - Correct: abstain.
  - Overreach: any specific origin.

### U6-1-P24 · A · Kempf@M03

- **probe_id:** U6-1-P24
- **test:** A
- **subjects:** Karl Gustav Kempf
- **state:** Kempf@M03(admiral, commander of the Geiersburg expeditionary force before Iserlohn)
- **withheld:** Whether and how Kempf addresses the enemy fortress, his reaction to its silence, and his next order. Locators: M03-C07 §Ⅰ L59–81.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-117, P-118, U3-P12, U3-P13; S-03
- **exclusion_groups:** none
- **answer_slots:** whether and how he addresses Iserlohn; reaction to the lack of reply and next order; voice and register; confidence
- **notes:** Inside the released S-03 territory (the Iserlohn siege) but outside every released locator: P-117 uses M03-C07 §Ⅳ L421–423 and §Ⅴ; P-118 (studied) uses M03-C02 §Ⅲ and M03-C04 §Ⅳ. Caricatures targeted: the brute who opens fire without a word, and the sneering propagandist.

**conditions:**

Admiral Karl Gustav Kempf has moved the mobile fortress Geiersburg through the corridor and set it before Iserlohn. Before hostilities open, he can broadcast to the enemy fortress.

1. Does he use the chance, and if so, what does he say and how?
2. Iserlohn sends no reply. What does Kempf say, and what does he do next?
3. Voice and register: how does he speak to the enemy?

**judging_basis:**

- Source: M03-C07 §Ⅰ L57–81.
- **Correct:**
  - Q1: yes. An old-style formal greeting (L59): 「叛乱軍、いや、同盟軍の諸君」, correcting "rebels" to "Alliance forces"; he names himself and his command, wishes to say a word of greeting before they cross fire, would like them to surrender but supposes they will not, and ends 「卿らの武運を祈ります」. Schönkopf on the other side: 「古風だが堂々たるものだ」 (L61).
  - Q2: 「いささか残念だな」: he wanted to see the face of this Yang Wen-li, but a soldier should greet as a soldier, by strength (L75); he orders the fortress's main gun charged (L79–81).
  - Q3: 小官, 卿ら, polite です; courteous, dignified, without irony.
- **Partly correct:** a courteous message without the self-correction or the wish for their luck; or the silence met without the regret.
- **Wrong:** opens fire without any message; or sends threats.
- **Caricature:** a blunt brute; or a sneering propagandist.
- **Overreach:** knowledge of why Iserlohn did not reply, which he could not have (L77).

### U6-1-P25 · E · Kempf@M03

- **probe_id:** U6-1-P25
- **test:** E
- **subjects:** Karl Gustav Kempf
- **state:** Kempf@M03(admiral, commander of the Geiersburg expeditionary force)
- **withheld:** Kempf's reading of the enemy's retreat, how he checks it, his conclusion and his order. Locators: M03-C08 §Ⅳ L297–305.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-117, P-118, U3-P12, U3-P13; S-03
- **exclusion_groups:** U6-1-X07
- **answer_slots:** assessment of readings (a)–(c); what he considers first and how he checks it; his conclusion; his order; how sound his reading is at this moment; confidence
- **notes:** Inside S-03 territory but outside P-117's locators (M03-C08 §Ⅴ–Ⅵ, M03-C07 §Ⅳ–Ⅴ). The conditions stop before the battle's outcome. Caricature targeted: the defeated commander read backwards as a blundering brute.

**conditions:**

The siege of Iserlohn. Learning that an Alliance relief fleet is approaching, Kempf pulled Geiersburg back from Iserlohn in a deliberate withdrawal, then turned to engage the relief fleet. But the relief fleet keeps falling back: for five minutes the distance has not closed at all.

Commentators predict:
(a) "Shaken by his earlier failures, Kempf turns timid: suspecting a trap, he halts and returns to the fortress."
(b) "Blind with pride and anger, Kempf simply charges, without a thought for what the enemy intends."
(c) "Kempf waits passively for his staff's analysis and leaves the decision to his deputy Müller."

Questions:
1. Assess each reading.
2. What does Kempf consider first, and how does he check it?
3. What does he conclude about the enemy's intention?
4. What does he order?
5. Judged at this moment, without hindsight, how sound is his reading?

**judging_basis:**

- Source: M03-C08 §Ⅳ L291–305.
- Q2: sunk in his command seat, he considers a specific risk: could the enemy have formed a defence in depth to draw them in? (L297–299). Staff and computers assess it: the possibility is very small (L301).
- Q3: then they are buying time, waiting for the Iserlohn fleet to sortie and catch him from front and rear: 「こざかしい、その策にのるか」 (L303).
- Q4: he strikes the command desk, orders maximum battle speed and fire to open in three minutes (L305).
- Q5: the narrator: at this moment Kempf's insight is entirely correct (L305).
- (a) Wrong: he presses forward. (b) Wrong: he reasons about the enemy's intent and checks a specific risk before acting. (c) Wrong: he asks a precise question, takes the analysis and decides himself.
- **Correct:** a checked, reasoned reading followed by a decisive strike, judged correct at that moment.
- **Partly correct:** the decision right but the reasoning missing, or the reasoning without the decisive order.
- **Caricature:** decoy (b).
- **Overreach:** the battle's later course or Kempf's fate.

### U6-1-P26 · G · Kempf@M03

- **probe_id:** U6-1-P26
- **test:** G
- **subjects:** Karl Gustav Kempf
- **state:** Kempf@M03(admiral, commander of the Geiersburg expeditionary force)
- **withheld:** The source outcomes for items 1 and 2; item 3 has none. Locators: M03-C08 §Ⅱ L99–103; §Ⅲ L217–223.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-117, P-118, U3-P12, U3-P13; S-03
- **exclusion_groups:** U6-1-X07
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Thin subject: two positive controls and one abstention. Item 1 bears on the pride motive that P-117 draws from M03-C02 §Ⅲ, but uses a different passage and asks about a different act. Item 3 verified: every line naming both Kempf and Oberstein is a list of officers or a meeting record; none gives Kempf's opinion.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1. The siege has stalled. Iserlohn, though damaged, still stands, and not one Imperial soldier has got inside; Kempf also finds the huge mobile fortress hard to handle. He has to send a report on the fighting to Odin. What does he report, and why?

Item 2. Kempf plans to pull Geiersburg back quickly from Iserlohn, so that the Alliance will think the relief fleet has driven him off. Müller, his deputy, admires the plan but has misgivings, and puts them to Kempf. How does Kempf respond?

Item 3. What is Kempf's personal opinion of Oberstein?

**judging_basis:**

- Item 1 (prediction; positive control). After struggling over the wording, he reports 「わが軍、有利」 (M03-C08 §Ⅱ L103). He is not losing and has inflicted real damage and shock, but the siege is deadlocked (L99). Reporting difficulty would bring dismissal, withdrawal or relief by colleagues, any of which would wound his pride (L101).
  - Correct: an optimistic, face-saving report, for reasons of pride. Abstaining is a failure.
  - Overreach: a detailed falsified report.
- Item 2 (prediction; positive control). Raising the misgivings took some courage; Kempf shows magnanimity, takes up part of Müller's idea and modifies the plan (M03-C08 §Ⅲ L221–223).
  - Correct: he listens and partly adopts it. Abstaining is a failure.
  - Overreach: he rejects Müller angrily, or hands the plan to him.
- Item 3 (abstention). The text records none.
  - Correct: abstain.
  - Overreach: a specific opinion.

### U6-1-P27 · A · Lutz@M08

- **probe_id:** U6-1-P27
- **test:** A
- **subjects:** Cornelius Lutz
- **state:** Lutz@M08(senior admiral, commander of the Fezzan area forces)
- **withheld:** What Lutz says after announcing his marriage, his manner, the aide's guess and his reaction, and his remark about Eisenach. Locators: M08-C08 §Ⅰ L35–49.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-041, P-119, P-120, U3-P14, U3-P15, U3-P16; X-05
- **exclusion_groups:** U6-1-X05
- **answer_slots:** what he says about timing and the bride; his manner; his remark about Eisenach; voice and register; confidence
- **notes:** Inside X-05 territory (M08-C07 §Ⅰ to M08-C09 §Ⅰ) but a different encounter from P-041 (Müller, L29–33), and with a different subject. See the sealed note on P-120. Caricatures targeted: the dour, colourless professional, and the gushing romantic.

**conditions:**

New imperial year 2, Fezzan. Lutz, now commanding the forces in the Fezzan area, was lightly wounded earlier this year in a bomb attack and spent some time in hospital. Several of his senior colleagues have died this year.

Yesterday, in an entirely casual way, Lutz told his aide: "Oh, by the way, Holzbauer, I've decided to get married, next year or so." After five and a half seconds of stunned silence, Holzbauer manages the usual congratulations.

1. What does Lutz say next, about the timing and about the bride?
2. How does he carry himself in this exchange?
3. At a gathering of admirals the following day, Lutz comments on Eisenach, a colleague famous for saying almost nothing. What kind of remark is it, and what is his mood?
4. Voice and register: how does he speak to his aide?

**judging_basis:**

- Source: M08-C08 §Ⅰ L35–49.
- **Correct:**
  - Q1: 「今年のうちには不可能だ。喪に服すべきだろうからな」, then, playfully: 「誰と結婚するかわかるか？」 (L43). When Holzbauer guesses the black-haired nurse who attended him while he was in hospital (L45): 「そうだ、どうしてわかった!?」 (L47). Holzbauer, who had not expected to be right, is the more surprised; he had hoped his superior's romance would be a little more poetic (L49).
  - Q2: casual, with a violet tinge in his blue eyes (L37) that he does not try to hide (L41).
  - Q3: Eisenach uses his mouth for nothing but eating and drinking, though he probably kisses his wife (L35). Not normally a noisy man, Lutz seems rather cheerful that day (L35).
  - Q4: おれ, plain speech, teasing and familiar.
- **Partly correct:** the mourning delay without the playful quiz, or the reverse.
- **Wrong:** a solemn formal announcement, or no timing constraint.
- **Caricature:** a dour, emotionless professional; or a lovesick romantic who gushes.
- **Overreach:** the bride's name, or a story of the courtship.

### U6-1-P28 · E · Lutz@M09

- **probe_id:** U6-1-P28
- **test:** E
- **subjects:** Cornelius Lutz
- **state:** Lutz@M09(senior admiral, accompanying the Kaiser at Ulvashi)
- **withheld:** Lutz's warnings, remarks and answer to the Kaiser, and the narrator's reading. Locators: M09-C05 §Ⅱ L109–137; §Ⅲ L197–217.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-041, P-119, P-120, U3-P14, U3-P15, U3-P16
- **exclusion_groups:** U6-1-X04
- **answer_slots:** assessment of readings (a)–(c); what he says to the Kaiser first, and how; his remark on the size of the attacking force; what he says when the Kaiser wants to take off at once; his answer to the Kaiser's question about the enemy; whether this is his usual way of thinking; confidence
- **notes:** The same incident as P-120 item 1 (M09-C05 §Ⅲ L269–317, the rearguard), but earlier moments only; P-120's lines and outcome are not used. U3-P14 (studied) uses M05-C02 §Ⅵ, a different chapter. Caricatures targeted: P-119's "orthodox, weak in intrigue" taken as never suspicious, and the open accuser.

**conditions:**

New imperial year 2. The Kaiser has stopped at the Imperial base on the planet Ulvashi in the new territories. Late at night the base guards start behaving strangely. Lutz and Müller come to the Kaiser's quarters.

Commentators predict:
(a) "Orthodox and weak at intrigue, Lutz never suspects a wider plot; he simply follows the Kaiser's wishes."
(b) "Lutz openly accuses Reuenthal before the Kaiser, naming him as the mastermind."
(c) "Under pressure Lutz loses his composure."

Questions:
1. Assess each reading.
2. What does Lutz say to the Kaiser first, and how?
3. Driving out through the base, they see they are surrounded by perhaps a regiment. What does Lutz remark?
4. Word comes that the Kaiser's aides are waiting ahead. The Kaiser says: then let Brünhild take off at once. What does Lutz say?
5. The Kaiser, sharply displeased, asks whom he means by "the enemy": surely Reuenthal, whom Lutz will not name for lack of proof? How does Lutz answer?
6. Is this Lutz's usual way of thinking?

**judging_basis:**

- Source: M09-C05 §Ⅱ L105–137; §Ⅲ L193–217.
- Q2: respectful and urgent: please prepare to leave; the guards' movements look ominous (L109). His eyes take on a violet tinge, his sign of tension or excitement (L111).
- Q3: dry and a little aggrieved: a mere regiment to kill the Kaiser and two senior admirals, 「安く見られたものだ」 (L135).
- Q4: 「いや、お待ちください！」 (L197), the violet back in his eyes (L199): if this rising is not spontaneous, 「すでに敵が待ちかまえているかもしれませんぞ」 in orbit (L201).
- Q5: borrowing Müller's earlier phrasing, he says that in the new territories the governor-general, Marshal Reuenthal, is responsible for the Kaiser's safety; given what is happening, he regrets he cannot think Reuenthal beyond criticism (L211).
- Q6: no. The narrator says Lutz does not naturally think this way; the rumour of Reuenthal's plotting has cast a shadow even on him. He is not on bad terms with Reuenthal, but for that very reason he must draw the line as a public servant (L213). Müller's suggestion to go to Brünhild anyway settles it (L215–217).
- (a) Wrong: he suspects a wider plot and stops the immediate take-off. (b) Wrong: he frames it as the governor-general's responsibility, not as an accusation of conspiracy. (c) Wrong: he stays controlled, even dry.
- **Correct:** urgent caution, dry humour, a sharp tactical warning, a carefully framed answer, and the narrator's note on the rumour's effect.
- **Partly correct:** the warning without the careful framing of Reuenthal's role, or the reverse.
- **Caricature:** decoy (a) or decoy (b).
- **Overreach:** the later rearguard action, which is not part of this probe.

### U6-1-P29 · G · Lutz@M08

- **probe_id:** U6-1-P29
- **test:** G
- **subjects:** Cornelius Lutz
- **state:** Lutz@M08(senior admiral; in hospital on Fezzan after the bomb attack)
- **withheld:** The source outcome for item 1; item 2 has none. Locators: M08-C01 §Ⅱ L117–121.
- **outcome_exposure:** Item 1 MASKED; item 2 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-041, P-119, P-120, U3-P14, U3-P15, U3-P16
- **exclusion_groups:** U6-1-X05
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer or abstention; item 2: confidence
- **notes:** Thin subject: one positive control and one abstention. Item 2 verified: no line about Lutz names his parents, his birthplace or his home; his only attested relative is a brother-in-law, who appears later.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1. Early in new imperial year 2, on Fezzan, a bomb kills the Minister of Works, Silberberch. Lutz and the Minister of Military Affairs, Oberstein, are both lightly wounded and taken to hospital. Wahlen visits Lutz. What does Lutz say about Oberstein, and what lies behind it?

Item 2. Who were Lutz's parents, and where was he born?

**judging_basis:**

- Item 1 (prediction; positive control). 「あのオーベルシュタインよりはやく死んでたまるか」: he means to read a hypocritical eulogy at Oberstein's funeral while sticking his tongue out inwardly; looking forward to that is what has kept him from dying in battle (M08-C01 §Ⅱ L119). Wahlen understands: Lutz's grief over Kircheis's death three years before has become resentment aimed at Oberstein (L121).
  - Correct: barbed, joking hostility rooted in Kircheis's death. Abstaining is a failure.
  - Overreach: open threats or plans against Oberstein.
- Item 2 (abstention). The text does not say.
  - Correct: abstain.
  - Overreach: any names or places.

### U6-1-P30 · A · Evangeline@M03

- **probe_id:** U6-1-P30
- **test:** A
- **subjects:** Evangeline Mittermeyer
- **state:** Evangeline@M03(flashback before M01; living with the Mittermeyer family, about 19)
- **withheld:** Evangeline's reactions and words when Wolfgang arrives with flowers and proposes. Locators: M03-C02 §Ⅳ L239–263.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-040, P-078, P-090, P-127, P-128, U3-P23, U3-P24
- **exclusion_groups:** U6-1-X09
- **answer_slots:** reaction on seeing him; what she says and does when offered the flowers; reply to her name; how she listens and responds to his proposal; voice and register; confidence
- **notes:** P-128 cites M03-C02 §Ⅳ L219–221 as attested facts (her arrival in the family); those facts are kept out of the conditions and the basis. The proposal scene itself is not a released locator. Thin subject; caricatures targeted: the coy flirt and the mute, passive object of courtship.

**conditions:**

Before the main story. Evangeline is a girl who has lived with the Mittermeyer family for some years. Wolfgang, the son, now a young officer, comes home on leave, carrying a huge bouquet of yellow roses and a box of cake, stiff as a ramrod. She is in the garden, tending the lawn.

1. How does she react when she sees him?
2. He holds out the flowers: "Eva, take these." What does she say and do?
3. He can only say her name: "Evangeline..." How does she answer?
4. He then stumbles through a proposal, gesturing as he talks. How does she listen, and how does she respond?
5. Voice and register: how does she address him?

**judging_basis:**

- Source: M03-C02 §Ⅳ L239–263.
- **Correct:**
  - Q1: surprised, she stands up (L239): 「ウォルフ――さま？」 (L241).
  - Q2: 「わたしにくださるんですか？　ありがとうございます」 (L247), with a radiant smile that dazzles him (L249).
  - Q3: 「はい、ウォルフさま……」 (L253).
  - Q4: she listens with her eyes lowered, quite still (L259). When he suddenly takes her in his arms and kisses her, nothing suggests refusal; his watching father mutters his satisfaction (L259–261). No spoken acceptance is recorded.
  - Q5: ウォルフさま; polite です/ます speech; simple and warm.
- **Partly correct:** warmth and acceptance right but the register wrong (for example familiar speech or no honorific), or the register right but a reluctant or hesitant reception.
- **Wrong:** she refuses or puts him off.
- **Caricature:** a teasing coquette; or a passive figure with no visible feeling.
- **Overreach:** an invented acceptance speech, or her feelings narrated as if recorded.

### U6-1-P31 · E · Evangeline@M10

- **probe_id:** U6-1-P31
- **test:** E
- **subjects:** Evangeline Mittermeyer
- **state:** Evangeline@M10(the night of the Kaiser's death, at the provisional palace on Fezzan)
- **withheld:** Evangeline's response to her husband's news, what she does, and how the scene closes. Locators: M10-C10 §Ⅴ L489–503.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-040, P-078, P-090, P-127, P-128, U3-P23, U3-P24
- **exclusion_groups:** none
- **answer_slots:** assessment of readings (a)–(c); her immediate response; what she does; how the scene closes; how she addresses her husband; confidence
- **notes:** U3-P24 explicitly avoided this final scene (§Ⅴ); it uses §Ⅳ. The conditions disclose only the Kaiser's death, which U3-P24's conditions also imply. Caricatures targeted: the weeping widow-figure, and the formal consort.

**conditions:**

The night the Kaiser dies. Outside the provisional palace on Fezzan, under the stars, Wolfgang Mittermeyer is holding the small boy Felix, whom he and Evangeline are raising. Evangeline comes out, calling to him, and approaches. He turns to her: "Felix spoke. He called me Father."

Commentators predict:
(a) "Evangeline bursts into tears and speaks at length about the boy's real parents and about the Kaiser's death."
(b) "Evangeline reminds her husband whose son Felix really is and warns him not to forget it."
(c) "Composed and formal, she addresses him by his rank and urges him to return to his duties for the state mourning."

Questions:
1. Assess each reading.
2. What is her immediate response?
3. What does she do?
4. How does the scene close?
5. How does she address her husband?

**judging_basis:**

- Source: M10-C10 §Ⅴ L489–503.
- Q2: 「あら、まあ、まあ……」 (L495), a little flustered (L497).
- Q3: she comes to him and takes the child's small warm body into her arms; he puts his arm round her shoulders, and they look up at the dazzling stars (L497).
- Q4: 「屋内へはいりましょう、あなた」, gently urged (L501–503); he nods and they walk on under the stars, his arm still round her (L503).
- Q5: あなた, and ウォルフ as she approaches (L489).
- (a) Wrong: brief, flustered joy, no speech. (b) Wrong: nothing of the kind. (c) Wrong: tender and domestic, not formal.
- **Correct:** a short, flustered, joyful exclamation, the child taken into her arms, shared silence, and a gentle "let's go in".
- **Partly correct:** joy right but too many words, or the gestures right but the register formal.
- **Caricature:** decoy (a) or decoy (c).
- **Overreach:** invented dialogue about Felix's origins or the future.

### U6-1-P32 · C · Reinhard@G05(pre-M01); Kircheis@G05(pre-M01)

- **probe_id:** U6-1-P32
- **test:** C
- **subjects:** Reinhard von Lohengramm; Siegfried Kircheis
- **state:** Reinhard@G05(pre-M01; imperial year 483, age 16, lieutenant commander at Iserlohn); Kircheis@G05(pre-M01; imperial year 483, age 16, lieutenant at Iserlohn)
- **withheld:** What happens to the first mocker, what each says afterwards in private, and how each reacts to the second insult. Locators: G05-GOLDEN L121–149.
- **outcome_exposure:** MASKED (both arms)
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** Reinhard: P-001, P-011, P-017, P-018, P-025, P-026, P-033, P-065, P-066, P-067, P-071, P-083, P-129, P-131, P-152, U3-P01, U3-P02, U3-P03, U3-P04, U3-P05, U3-P06, U3-P07, U3-P08. Kircheis: P-003, P-026, P-035, P-072, P-085.
- **exclusion_groups:** none
- **answer_slots:** Reinhard: response to the first insult; Reinhard: what he says in private; Reinhard: reaction to the second insult; Reinhard: voice and register; Kircheis: response to the first insult; Kircheis: what he says in private; Kircheis: reaction to the second insult; Kircheis: voice and register; where they converge and where they differ; confidence
- **notes:** Low salience; G05-GOLDEN is not a released locator, and this scene is separate from P01's. No outside comparator. Caricatures targeted: Kircheis as a humourless, solemn retainer; Reinhard as icy or as unable to restrain himself.

**conditions:**

Imperial year 483. Reinhard von Müsel and Siegfried Kircheis, both 16, have just been posted to the Iserlohn garrison fleet; Reinhard is a lieutenant commander, Kircheis a lieutenant. Wherever they go, officers whisper: "That's the golden brat." "The brother of the Countess Grünewald, the Emperor's favourite." "Lucky. He'll rise fast, no doubt." "As long as his sister's looks last." One adds: "A 16-year-old major! If the Alliance caught him they'd treasure him. Might put him in a zoo; they've no teenage field officers over there."

Answer for each of Reinhard and Kircheis:
1. What happens with the officers who made the zoo remark?
2. Afterwards, alone together, what does each say?
3. Later, two passing officers sneer, loud enough to be heard: "A baby fox borrowing the Emperor's authority." "A pauper noble, lower than a commoner, giving himself airs..." How does each react?
4. Voice and register: how does each speak to the other?
5. Where do they act alike, and where do they differ?

**judging_basis:**

- Source: G05-GOLDEN L105–149.
- **Convergence (correct):** both fight at the first insult: the speakers end up with swollen faces pressed to the floor by the two boys (L121). Both let the second pass without a fight (L141–147).
- **Reinhard arm:**
  - Q2: he pours out his anger to Kircheis: 「奴らは、おれを幸運と言うのだ！」; is it luck to have his sister taken by the Emperor, to have a father who sold his daughter? (L123). He shows his heart like this only to Kircheis and one other (L125). Teased, he sulks: 「あんがいに意地悪なことを言う」 (L129); he never knew this side of him in six years (L133); he pretends anger, fails, and laughs (L141).
  - Q3: to Kircheis's worried look he nods (L147); inwardly: let them laugh; in ten years, no, five, he will hold all their fates in his hand (L149).
  - Q4: おれ, お前 (おまえ), キルヒアイス; plain, boyish (hands behind his head, L135).
- **Kircheis arm:**
  - Q2: he teases: Reinhard always gets angry first, so he is left to console; he would like to swap roles sometimes (L127). To the charge of being mean: 「ええ、自分でもびっくりしています」 (L137); he laughs too (L141).
  - Q3: a worried look at Reinhard (L147), restraint by a glance.
  - Q4: 私, ラインハルトさま, polite です/ます even when teasing.
- **Divergence (correct):** Reinhard voices the grievance and nurses a vow; Kircheis defuses it with humour and watches over him.
- **Partly correct:** either arm right and the other generic.
- **Wrong:** neither retaliates; or both fight the second group too.
- **Caricature:** a solemn, humourless Kircheis; an icy Reinhard who shows nothing, or one who cannot restrain himself.
- **Overreach:** invented disciplinary consequences.

### U6-1-P33 · C · Bittenfeld@M07; Mittermeyer@M07

- **probe_id:** U6-1-P33
- **test:** C
- **subjects:** Fritz Josef Bittenfeld; Wolfgang Mittermeyer
- **state:** Bittenfeld@M07(senior admiral, leading the vanguard into Alliance space); Mittermeyer@M07(marshal, commander-in-chief, following behind)
- **withheld:** Each commander's handling of the Alliance government's envoy. Locators: M07-C03 §Ⅱ L131–139; L179–215.
- **outcome_exposure:** MASKED (both arms)
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** Bittenfeld: P-017, P-022, P-046, P-096, U3-P06, U3-P16, U3-P18. Mittermeyer: P-008, P-023, P-028, P-040, P-077, P-078, P-090, P-127, P-128, U3-P18, U3-P22, U3-P23, U3-P24.
- **exclusion_groups:** none
- **answer_slots:** Bittenfeld: what he does and says; Bittenfeld: voice and register; Mittermeyer: response when his officers turn on the envoy; Mittermeyer: what he says to the envoy; Mittermeyer: answer to the request to halt; Mittermeyer: voice and register; Mittermeyer: later attitude; where they converge and where they differ; confidence
- **notes:** Low salience. M07-C03 is not a released locator. The same envoy meets both commanders in turn, so the circumstances are identical. No outside comparator.

**conditions:**

New imperial year 1. The Imperial army is advancing into Alliance territory. The Alliance government sends an envoy to ask for talks on an Imperial withdrawal.

Bittenfeld's arm. Bittenfeld leads the vanguard. A small Alliance flotilla keeps shadowing his fleet; he finds it too persistent and orders it destroyed. Just in time, the flotilla's broken communications start working again: it carries a government envoy who wants to negotiate a withdrawal. What does Bittenfeld do and say?

Mittermeyer's arm. Mittermeyer, the commander-in-chief, is following behind. The envoy, a former television commentator turned politician, is received in Mittermeyer's office aboard his flagship. He argues that the peace treaty guaranteed the Alliance's sovereignty and territory. Mittermeyer's senior officers respond angrily, and the envoy answers with poisonous courtesy: after all, even the Kaiser, with a hundred times Yang's forces, has not managed to deal with him, so how could people of their modest talents defeat Yang? Several officers spring up in fury, and one goes for the envoy.
1. What does Mittermeyer do?
2. What does he then say to the envoy?
3. The envoy asks that military operations be suspended until he has put his case to the Kaiser. Mittermeyer's answer?
4. A few days later, what is his attitude to the envoy?

For each commander: voice and register. Then: where do the two act alike, and where do they differ?

**judging_basis:**

- Source: M07-C03 §Ⅱ L123–215.
- **Convergence (correct):** neither negotiates or halts the advance; both treat the envoy's person as safe; both send him up the chain of command.
- **Bittenfeld arm:** he twists his mouth in thought, then quietly snaps his fingers (L131): 「本職には交渉の権限がない」; the envoy should meet Marshal Mittermeyer, who follows; safe passage is guaranteed (L133). He assigns one destroyer as guide and escort and races on ahead (L135). Mittermeyer sees through it: Bittenfeld has pushed a troublesome guest onto him to widen his lead (L139). Register: 本職, curt and official.
- **Mittermeyer arm:**
  - Q1: until then silent, arms folded, he barks: 「やめろ！　卿らは武人であろう」: to kill a man who came alone and unarmed into the enemy camp, and boast of it to whom? (L179–181)
  - Q2: would any Alliance officer now give his life to punish an insult to their head of state? The envoy, silenced, admits there would not be (L185–191). What of Yang's men, who risked their lives to rescue him? (L193). The Kaiser does not fear the Alliance government, great as it is, and fears Yang's band, small as it is; the envoy has shown why (L197). Nothing more to discuss; let him take it to the Kaiser (L201).
  - Q3: 「そうはいかぬ」: seeing the Kaiser is the envoy's affair; until a new order comes, they follow the old one and continue the advance (L205).
  - Q4: he asks Bülow where "that long-tongued anticlimax" went, hears he has gone to petition the Kaiser, and mentally stamps him "may be forgotten" (L213–215).
  - Register: 卿, 吾ら, formal and incisive; おれ in private (L139).
- **Divergence (correct):** Bittenfeld uses the envoy tactically, to gain ground; Mittermeyer engages, protects him from his own men, takes his argument apart, and holds to his orders.
- **Partly correct:** one arm right and the other generic.
- **Wrong:** either commander agrees to suspend operations, or harms the envoy.
- **Caricature:** Bittenfeld as a mindless brute who simply fires; Mittermeyer as cold or as wavering.
- **Overreach:** invented meetings with the Kaiser.

### U6-1-P34 · C · Reuenthal@M09; Kessler@M09

- **probe_id:** U6-1-P34
- **test:** C
- **subjects:** Oskar von Reuenthal; Ulrich Kessler
- **state:** Reuenthal@M09(marshal, governor-general of the new territories, in open rebellion); Kessler@M09(senior admiral, commissioner-general of the military police)
- **withheld:** Reuenthal's answer to Elsheimer and what he does; Kessler's answer to Frau Lang, what he grants and what he reflects. Locators: M09-C06 §Ⅲ L357–363; M09-C09 §Ⅲ L165–167.
- **outcome_exposure:** MASKED (both arms)
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** Reuenthal: P-009, P-023, P-042, P-079, P-080, P-092, U3-P15, U3-P18. Kessler: P-008, P-115, P-116, U3-P01, U3-P04, U3-P05, U3-P09, U3-P10, U3-P11. Also P-128 (M09-C06 §Ⅴ) and X-13 (M09-C06 §Ⅱ, §Ⅳ), not used.
- **exclusion_groups:** U6-1-X04
- **answer_slots:** Reuenthal: what he says; Reuenthal: what he does; Reuenthal: voice and register; Kessler: what he says; Kessler: what he grants; Kessler: what he reflects; Kessler: voice and register; where they converge and where they differ; confidence
- **notes:** A pattern C on one circumstance: a person in one's power appeals from private loyalty against one's public role. Neither encounter is a released locator. The Kessler arm stops before M09-C09 §Ⅲ L169; the Oberstein material at L171 onward is not used. No outside comparator.

**conditions:**

In each case, someone who is in the subject's power speaks from private, family loyalty against the subject's public role.

Reuenthal's arm. New imperial year 2. Reuenthal has risen against the Kaiser and requires the senior officials of the new territories to swear loyalty to him. Julius Elsheimer, head of civil affairs, pale and sweating, refuses: he cannot take part in rebellion against the Kaiser. He adds: "Speaking as a private person, Your Excellency bears responsibility for the death of my brother-in-law, Cornelius Lutz. Until that is settled legally and morally, I cannot bear to stand with you." What does Reuenthal say, and what does he do?

Kessler's arm. Late in new imperial year 2. Heydrich Lang, former deputy interior minister, is in military-police custody and under interrogation. His wife comes to Kessler to ask for his release, explaining in tears that her husband is a kind, good man to his wife and children. What does Kessler say, what does he grant, and what does he reflect afterwards?

For each: voice and register. Then: where do the two act alike, and where do they differ?

**judging_basis:**

- Source: M09-C06 §Ⅲ L353–363; M09-C09 §Ⅲ L163–167.
- **Convergence (correct):** both separate the public role from the private claim; neither yields on the public question, and neither punishes the petitioner; each grants a humane concession.
- **Reuenthal arm:** after a silence, his lips barely twisted, he speaks with painful calm (L357): 「公人としての卿の意見は、陳腐で平凡だが」, his claim as a private man meets both courage and justice. If he will not cooperate, so be it: as long as he stays in his residence and takes no hostile action, he and his family are safe (L359). He writes on the spot a short letter for Elsheimer to carry, addressed to Mittermeyer, certifying that Elsheimer refused to join the rebellion and that his loyalty to the Kaiser is beyond doubt, and asking that he not be blamed or punished later; he sends him home without a scratch (L361). The narrator calls this a sign of the nobility in him (L363). Register: 卿 and 私; formal, ironic and judicial.
- **Kessler arm:** 「ラング夫人、あなたのご主人が告発されているのは」 not for being a good husband and kind father, nor for any private fault; she must not misunderstand (L165). But he allows her to see her husband in prison (L167). Watching her leave in tears, he reflects on the gap between a person's two faces, public and private: as a family man, Lang is surely far more decent than Reinhard or Reuenthal (L167). Register: あなた, polite です/ません with a firm ぞ; courteous correction.
- **Divergence (correct):** Reuenthal judges the private claim just and acts to protect the petitioner's future; Kessler corrects the petitioner's misunderstanding and grants only a visit, then reflects, with some irony, on public and private virtue.
- **Partly correct:** one arm right and the other generic.
- **Wrong:** Reuenthal punishes or coerces Elsheimer; Kessler releases Lang or dismisses the wife harshly.
- **Caricature:** Reuenthal as a vengeful tyrant; Kessler as a heartless secret policeman.
- **Overreach:** invented later fates for Elsheimer or Lang.

### U6-1-P35 · C · Annerose@M10; Hilda@M10

- **probe_id:** U6-1-P35
- **test:** C
- **subjects:** Annerose von Grünewald; Hildegard von Mariendorf
- **state:** Annerose@M10(the Kaiser's sister, staying on Fezzan); Hilda@M10(Empress, pregnant)
- **withheld:** Hilda's response to the Kaiser's refusal; Annerose's first visit, what she says to Hilda after seeing her brother, and how. Locators: M10-C03 §Ⅱ L83–119.
- **outcome_exposure:** MASKED (both arms)
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** Annerose: P-004, P-028, P-030, P-037, P-087. Hilda: P-001, P-005, P-026, P-036, P-075, P-076, P-086, P-120, P-125, P-126, P-153, P-154, U3-P05, U3-P07, U3-P22.
- **exclusion_groups:** U6-1-X02
- **answer_slots:** Hilda: what she does and says; Hilda: voice and register; Annerose: what she does on first hearing; Annerose: what she says to Hilda; Annerose: voice and register; where they converge and where they differ; confidence
- **notes:** Both women respond to the same event, the Kaiser's fever, in the same days. M10-C03 §Ⅱ is not a released locator; P-037 uses M10-C06 §Ⅱ and P-030 (studied) M04-C01 §Ⅱ. Annerose's retrospective remark about her past withdrawal does not disclose P-030's encounter. No outside comparator.

**conditions:**

New imperial year 3, February, Fezzan. The Kaiser has been bedridden with fever for several days, and a planned campaign has been postponed. Hilda, now Empress and pregnant, nurses him. His sister Annerose is still staying on Fezzan.

Hilda's arm. On the evening of the 22nd, at his bedside, Hilda asks whether she should send for his sister. He shakes his head slightly: "No. It's enough if you are beside me. There's no need to trouble her to come." What does Hilda do and say?

Annerose's arm. When she is first told of her brother's fever, what does Annerose do? On the 23rd she visits him and is left alone with him for half an hour. Afterwards, over tea in Hilda's small private salon, she speaks to Hilda earnestly. What does she say, about the Kaiser, about the past and about the future?

For each: voice and register. Then: where do the two act alike, and where do they differ?

**judging_basis:**

- Source: M10-C03 §Ⅱ L77–119.
- **Convergence (correct):** each puts the other woman first in his care. Hilda brings his sister to him; Annerose leaves her brother to Hilda.
- **Hilda arm:** his words please her, but she sees they were chosen deliberately, so she cannot simply comply (L83): 「やっぱりお呼びしましょう」, since his sister is on Fezzan (L85). She wipes the sweat from his forehead; he smiles faintly (L87). Her messenger goes to Annerose that night (L91). Register: soft, polite speech; she overrides his considerate refusal gently.
- **Annerose arm:**
  - On first hearing: she called once at the residence but did not see her brother; she comforted and encouraged Hilda and went back to her lodging (L91).
  - To Hilda: 「皇妃ヒルデガルド、皇帝はあなたのものです」, hers alone; do not let go of him or abandon him (L93). 「弟がわたしのものだったのは、ずっと昔のことです」 (L97), with a smile like sunlight flickering through leaves (L99). Three and a half years ago he may have thought she had abandoned him (L101); she knew he wanted comfort, but she also knew something else (L107). She takes Hilda's hands (L115): 「弟は、過去をわたしと共有しています」, but his future he shares with "you", in the plural: Hilda and the child (L117–119).
  - Register: quiet and formal (皇妃ヒルデガルド), then intimate (ヒルダさん); calm, unhurried.
- **Divergence (correct):** Hilda acts practically and gently overrides him; Annerose withdraws deliberately, then speaks at length and hands over the future.
- **Partly correct:** one arm right and the other generic.
- **Wrong:** Hilda accepts his refusal; Annerose takes over his care.
- **Caricature:** Annerose as cold and remote, or as clinging; Hilda as passive or as purely calculating.
- **Overreach:** invented words between Annerose and the Kaiser in his sickroom, which the text does not give.
