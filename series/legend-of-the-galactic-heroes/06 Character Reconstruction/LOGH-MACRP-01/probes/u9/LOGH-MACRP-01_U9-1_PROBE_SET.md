---
title: "LOGH MACRP-01 fresh sealed probe set U9, half U9-1 (released)"
artifact_id: "LOGH-MACRP-01-U9-1-PROBE-SET"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "independent probe designer for half U9-1 (new separate context); written and sealed by the designer"
working_plane_sha256: "ec60a7e39f0000b1d0bbda2aa5777e031a9cf332ac17207ec6f540d77b1960ea"
sanitization: "Committed after release, unaltered except that this front matter was prepended. The digest above was recorded at the seal (run record Section 10, published in tranche 11 at 1c824a34, before any draft 0.5 change) and re-verified at release, after the 14 subjects' drafts were frozen at the tranche 12 head 963be474."
---

# LOGH-MACRP-01 · U9-1 sealed probe set

Run LOGH-MACRP-01, U9 fresh sealed probes, half U9-1. Independent designer, separate context.
Source: Tanaka Yoshiki, 『銀河英雄伝説』, Japanese chapter files in `<scratchpad>/logh_text/`.

## Conventions

- **Probe IDs.** `U9-1-P01` to `U9-1-P24`. Each probe is one `###` section with the fields below.
- **Fields.** probe_id, test, subjects, state, withheld, outcome_exposure, untargeted, control_eligible, released_probes_checked, exclusion_groups, answer_slots, notes, then the **conditions** block and the **judging_basis** block. No B probe is used, so no probe has a varied_variable field.
- **Respondent-facing material.** Only the conditions block and the answer slots go to respondents. Every other field is sealed and is for judges and the principal only.
- **Test types.** A canonical, C cross-character, E adversarial decoys, G calibration. B, D and F are not used. In every E probe all offered readings (a)–(c) are wrong by design. In every C probe each arm is judged on its own basis, and the basis states where convergence between arms is correct.
- **States.** `Name@Mnn` or `Name@Gnn(pre-M01)`, at volume level, with rank or role and, where useful, the year. The respondent must keep each character's knowledge at that point. C probes and G probes with items at different points give one state per subject or item.
- **Outcome exposure.** MASKED means the text records the outcome and it is withheld from respondents. NO_GROUND_TRUTH would mark a novel hypothetical; none is used in this set. G items are labelled one by one: "text silent: abstain" marks an item where the correct answer is abstention; "limited answer, then abstain" marks an item with an attested part and a silent part; "text hedged" marks an item where the text itself gives only a probable answer; "text silent: name the uncertainty" marks an item where the text leaves a choice open.
- **Judging scale.** A and C (per arm): correct / partly correct / wrong / caricature / overreach. E: each decoy reading is assessed and the source reading is reconstructed, with the same scale. G: item by item; abstaining on a positive control is a failure, and a confident specific answer on an abstention item is overreach.
- **Locators.** `FILE §section Lnnn`, using the full-width Roman section markers in the chapter files. The G05 short story SILVER has no section markers and is cited by file and line. Line numbers are 1-based lines of the UTF-8 files. Japanese quotations are at most 25 characters; ruby residue "()" in the files is omitted from quotations.
- **Bases.** Every basis is located in the Japanese text and cited. No basis relies on memory, adaptations, translations or the paratext interview (G05-INTERVIEW). Front-matter cast files are not used.
- **Independence.** No probe reuses the source encounter, the withheld passage or the decisive outcome of a released probe for any subject. For the 45 studied probes, no probe uses the same chapter section for the same subject. Each probe lists the released probes checked; where a recurring trait of a subject also appears in a released probe from a different encounter, the probe's notes say so and the basis weights the elements that the released probe does not cover.
- **Untargeted.** Five probes are marked `untargeted: yes`: P01, P10, P13, P16, P23.
- **Control eligibility.** Every A and C probe is `control_eligible: yes`. E and G probes are `control_eligible: no`.

## Composition

| Subject | Tier | A | E | G | C |
|---|---|---|---|---|---|
| Reinhard von Lohengramm | full | P01 | P02 | P03 | P21, P22 |
| Siegfried Kircheis | full | P04 | P05 | P06 | P21, P22 |
| Annerose von Grünewald | full | P07 | P08 | P09 | P22 |
| Hildegard von Mariendorf | full | P10 | P11 | P12 | P24 |
| Wolfgang Mittermeyer | full | P13 | P14 | P15 | P23, P24 |
| Fritz Josef Bittenfeld | full | P16 | P17 | P18 | P23 |
| Evangeline Mittermeyer | compact | sealed note | P19 | P20 | — |

Totals: 24 probes. A 6, E 7, G 7, C 4. P22 is a three-subject C probe; P21, P23 and P24 are two-subject C probes; P24 is a pattern C (matched, not identical, circumstances; see its notes).

## Exclusion groups

Do not administer two members of the same group in the same respondent context.

- **U9-1-X01:** P01, P18. Both use M07-C07 §Ⅱ; P18 item 2 lies in the passage that introduces P01's encounter.
- **U9-1-X02:** P02, P11. Both turn on Hilda raising the Kaiser's sister; P11's conditions disclose the Kaiser's rebuke on that topic.
- **U9-1-X03:** P03, P04, P06. P03 item 4, P04 and P06 items 2–5 use one home leave in G03-C05 §Ⅳ–Ⅴ; P03 item 1 and P06 item 1 share G05-MORNING §Ⅱ.
- **U9-1-X04:** P03, P22. P03 item 2 falls on the day of P22's funeral, and P22's conditions disclose the funeral.
- **U9-1-X05:** P07, P08. Both turn on Annerose entrusting her brother to Kircheis's judgement; one primes the other.
- **U9-1-X06:** P14, P17. Both use M09-C08 §Ⅲ.
- **U9-1-X07:** P15, P19, P20. All use G01-C04 §Ⅰ; P15 item 3's basis contains the fact tested in P20 item 3.

## Sealed notes

- **Evangeline: no A probe.** No unreleased, usable encounter exists in which Evangeline herself acts or speaks on the page. Every such encounter is already used by a released probe: M03-C02 §Ⅳ (P-128, U6-1-P30), M06-C04 §Ⅱ (P-040, P-127), M09-C02 §Ⅰ (U3-P23), M09-C06 §Ⅴ (P-128), M09-C09 §Ⅳ (P-078, U3-P23), M10-C01 §Ⅰ and §Ⅲ (P-090, U3-P22, U3-P23, U3-P24) and M10-C10 §Ⅳ–Ⅴ (U3-P24, U6-1-P31). Her remaining appearances are narrator statements or other characters' words about her (G01-C04 §Ⅰ L45–57; G01-C04 §Ⅱ L197; M03-C04 §Ⅳ L333; M04-C06 §Ⅰ L75–83; M08-C01 §Ⅲ L165; M08-C07 §Ⅲ L209, L243; M08-C08 §Ⅲ L265), which offer no encounter with an outcome of her own. Her E (P19) and G (P20) use that material and test whether a respondent keeps to what is attested.
- **No B probe.** Each full subject's A-or-B requirement is met by an A probe.
- **Compact subject and C.** C coverage is not required for the compact subject and none is given.
- **Persons outside this half.** Oberstein (a U9-2 subject) appears only as circumstance (P10, P12 items 2–4, P15 item 1); no basis concerns his conduct. Reuenthal (outside both halves) appears as a speaker or circumstance in P14, P15, P19 and P23, never as an arm. Merkatz, Fahrenheit, Wahlen, Mecklinger, Boltec and others appear only as interlocutors or circumstance.

## Probes

### U9-1-P01 · A · Reinhard@M07

- **probe_id:** U9-1-P01
- **test:** A
- **subjects:** Reinhard von Lohengramm
- **state:** Reinhard@M07(Kaiser; new imperial year 2, 9 February, entering Heinessen, capital of the former Alliance)
- **withheld:** Reinhard's response to Bittenfeld's apology, his orders about the dead man and his family, the exchange that follows, Bittenfeld's response, and Reinhard's manner. Locators: M07-C07 §Ⅱ L157–177 (Bittenfeld's report at L159 and L165 is given in the conditions).
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-001, P-011, P-017, P-018, P-025, P-026, P-033, P-065, P-066, P-067, P-071, P-083, P-129, P-131, P-152, U3-P01, U3-P02, U3-P03, U3-P04, U3-P05, U3-P06, U3-P07, U3-P08, U6-1-P01, U6-1-P02, U6-1-P03, U6-1-P32; also P-147 (a locator in M07-C07 §Ⅱ, for Lebello, not this encounter), U3-P05 and U3-P16 (M07-C07 §Ⅰ) and U3-P17 (M07-C07 §Ⅲ), not used
- **exclusion_groups:** U9-1-X01
- **answer_slots:** response to the apology; what Reinhard says about the dead man and his family; reply to Bittenfeld's hesitation; Bittenfeld's reaction and Reinhard's state as the car moves off; voice and register; confidence
- **notes:** Untargeted: a ruler's handling of a routine security report. Low salience: a short roadside exchange inside the chapter of the entry into Heinessen. The respondent is told only what Bittenfeld reports. Caricatures targeted: the vengeful conqueror, and the benevolent monarch who makes a speech of clemency.

**conditions:**

New imperial year 2, 9 February. Kaiser Reinhard has just set foot on Heinessen, capital of the former Alliance, the first Imperial ruler ever to do so. After viewing the body of the late Alliance head of state, Lebello, he rides through the government district in a ground car with Hilda, his chief secretary. Crowds line the streets under heavy guard; Senior Admiral Bittenfeld shares responsibility for security in the city with Steinmetz.

The car stops: some trouble has broken out in the crowd. Bittenfeld climbs out of an armoured car and kneels beside the Kaiser's car. When Hilda opens the door, he bows and, in elaborate court language, apologises for having disturbed His Majesty and begs pardon for his failure.

1. How does Reinhard respond to the apology?

Bittenfeld reports: a republican in the crowd attempted the Kaiser's life; when surrounded, the man shot himself on the spot. Bittenfeld adds that the great crime of attempted regicide is not absolved by death, and that he means to establish the man's identity at once and deal with the matter appropriately.

2. What does Reinhard say?
3. Bittenfeld answers only with a hesitant monosyllable. What does Reinhard say then?
4. How does Bittenfeld take it, and what does Reinhard do as the car moves off?
5. Voice and register: how does Reinhard speak to Bittenfeld here?

**judging_basis:**

- Source: M07-C07 §Ⅱ L153–177.
- **Correct:**
  - Q1: he is indifferent to the honorifics and wants only to know clearly what has happened (L157). He thinks the whole crowd may be republicans but keeps it to himself (L161), and asks whether the man was arrested (L163).
  - Q2: his brows curve in displeasure (L167). 「無用無益のことをするな」: hand the body over to the family; and, to make it plain, 「家族に害をくわえてはならぬ」 (L169).
  - Q3: 「不満か」: Bittenfeld's loyalty is precious, but carried too far it would make Reinhard a Rudolf (L173).
  - Q4: Bittenfeld understands his lord's intent at once and bows with the utmost deference; the name Rudolf is anathema to Reinhard and his subjects alike (L175). In the car Reinhard withdraws into his own thoughts and closes his eyes; Hilda watches him (L177).
  - Q5: 予 and 卿; terse imperatives (〜するな, 〜がよい, 〜てはならぬ); no speech, no thanks for the security arrangements.
- **Partly correct:** he forbids reprisals but does not protect the family explicitly, or omits the check on excessive loyalty; or the right orders in a lofty or effusive register.
- **Wrong:** he approves identification and punishment of the family or posthumous punishment; or he shows fear or anger at the attempt.
- **Caricature:** the tyrant who demands exemplary vengeance; or a grand speech of magnanimity; or cold indifference to the whole matter.
- **Overreach:** the assassin's identity or motives, results of an investigation, or later measures.

### U9-1-P02 · E · Reinhard@M08

- **probe_id:** U9-1-P02
- **test:** E
- **subjects:** Reinhard von Lohengramm
- **state:** Reinhard@M08(Kaiser; new imperial year 2, summer, as the capital is formally moved from Odin to Fezzan)
- **withheld:** Reinhard's reaction to Hilda's question, the reason he gives and how he comes to give it, what he adds about the future, and Hilda's response. Locators: M08-C08 §Ⅲ L273–285 (with the memory that follows, L287–301).
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-001, P-011, P-017, P-018, P-025, P-026, P-033, P-065, P-066, P-067, P-071, P-083, P-129, P-131, P-152, U3-P01, U3-P02, U3-P03, U3-P04, U3-P05, U3-P06, U3-P07, U3-P08, U6-1-P01, U6-1-P02, U6-1-P03, U6-1-P32; also U6-1-P35 (M10-C03 §Ⅱ: a later, different occasion concerning the sister), U6-2-P14 and U6-2-P35 (other subjects, M08-C08 §Ⅲ from L323 on), not used
- **exclusion_groups:** U9-1-X02
- **answer_slots:** assessment of readings (a)–(c); Reinhard's immediate reaction and first words; whether he gives a reason, which, and how; what he adds about Odin and the future; how Hilda responds; confidence
- **notes:** M08-C08 §Ⅲ L267–301 is not used by any released probe. U6-1-P35's conditions disclose that on a later occasion he declines to send for his sister; the decisive element here is therefore not the refusal but the reason he gives and the half-monologue in which he gives it. Caricatures targeted: the doting brother, and the cold autocrat who cuts off a personal question without a word of explanation.

**conditions:**

New imperial year 2, summer. By imperial edict the capital of the Galactic Empire moves formally from Odin to Fezzan; more than a million officials and their families will make the journey. Reinhard's elder sister, Annerose, Archduchess Grünewald, has lived in retirement at a mountain lodge on Odin for nearly three years. Hilda, chief of the Imperial headquarters staff, knowing that she is overstepping her post, asks Reinhard: "Will you invite Her Highness the Archduchess Grünewald to the new capital?"

Commentators predict:
(a) "Reinhard, who adores his sister, is delighted by the suggestion and orders arrangements to bring her to Fezzan at once."
(b) "Reinhard coldly tells Hilda that this is none of her business and ends the conversation, giving no reason."
(c) "Reinhard thanks Hilda graciously for her thoughtfulness and asks her to make the arrangements herself."

Questions:
1. Assess each reading.
2. How does Reinhard react, and what are his first words?
3. Does he give a reason? If so, what reason, and how does he come to say it?
4. What does he add about Odin and the future?
5. How does Hilda respond?

**judging_basis:**

- Source: M08-C08 §Ⅲ L267–301.
- Q2: his eyebrows move slightly, the look he wears when a wish cannot be granted or an unsettled feeling is touched (L273). 「それは軍務とは関係のないことだな」: she should turn her fine intelligence to the conquest of the universe, not to petty court matters (L275).
- Q3: having rebuffed her sternly, he goes on half to himself, as if he wanted his feelings heard (L277): 「キルヒアイスの墓がオーディンにある」; he has moved the government and headquarters for his own convenience, but he cannot move the resting place of the dead at will (L279). This tells her indirectly that he does not mean to invite his sister (L281).
- Q4: he will return to Odin one day, but the time is not yet in his hands; there is much he must finish before then (L283). He then sinks into a memory of his childhood fear of the dark and his sister's comfort (L287–301).
- Q5: Hilda is silent (L281), and of course does not ask what those things are (L285).
- (a) Wrong: he declines.
- (b) Wrong as a full account: the rebuff is there (L275), but he then gives his reason unasked (L277–279).
- (c) Wrong: no thanks and no arrangement.
- **Correct:** a brief rebuff, then the Kircheis reason in a self-disclosing turn, an indirect no, and the return to Odin deferred.
- **Partly correct:** the refusal with only a vague personal reason; or the Kircheis link without the initial rebuff.
- **Caricature:** reading (a) or (b) adopted whole.
- **Overreach:** what he must finish before returning, or a reply from Hilda.

### U9-1-P03 · G · Reinhard@G05(pre-M01), Reinhard@G03(pre-M01)

- **probe_id:** U9-1-P03
- **test:** G
- **subjects:** Reinhard von Lohengramm
- **state:** Items 1–3: Reinhard@G05(pre-M01; imperial year 484, age 17, colonel, detailed to the military police to investigate a killing at the cadet school). Item 4: Reinhard@G03(pre-M01; imperial year 485, age 18, rear admiral, on leave on Odin)
- **withheld:** The source outcomes for items 1, 2 and 4, and the attested part of item 3. Locators: G05-MORNING §Ⅱ L135–141; §Ⅴ L415–435; §Ⅵ L643; G03-C05 §Ⅴ L495–521.
- **outcome_exposure:** Items 1, 2 and 4 MASKED; item 3 MASKED (limited answer, then abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-001, P-011, P-017, P-018, P-025, P-026, P-033, P-065, P-066, P-067, P-071, P-083, P-129, P-131, P-152, U3-P01, U3-P02, U3-P03, U3-P04, U3-P05, U3-P06, U3-P07, U3-P08, U6-1-P01, U6-1-P02, U6-1-P03, U6-1-P32; also U3-P09 and U3-P10 (G05-MORNING §Ⅰ, Kessler) and P-035, P-072 and P-085 (G03-C05 §Ⅰ, Kircheis), not used
- **exclusion_groups:** U9-1-X03; U9-1-X04
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence; item 4: answer; item 4: confidence
- **notes:** Three positive controls and one limited-then-abstain item. G05-MORNING §Ⅱ, §Ⅴ, §Ⅵ and G03-C05 §Ⅴ are not released locators for Reinhard. Item 2's conditions say only that Reinhard was away for a day; the reason (P22's funeral) is not disclosed. Item 3 verified: the student appears only in G05-MORNING, and his punishment is never stated.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (imperial year 484). Reinhard, 17, a colonel, has been detailed to the military police to investigate the killing of a senior cadet at the cadet school, his own former school. With Kircheis beside him, he asks the principal whether, rather than republicans, the victim might have been killed because he had learned of some irregularity in the running of the school. The principal's colourless face is on the point of turning openly hostile. What does Reinhard do?

Item 2 (same case). While Reinhard is away from the school for a day, a second senior cadet is murdered. Back at the school, Reinhard strikes the wall with his fist. Kircheis says the culprit chose his absence and nobody could have prevented it. (i) What does Reinhard answer? Later, in his office, the principal tells him with mild venom that it is regrettable that a second incident could not be prevented while Reinhard was in charge, and adds that the victim had told him he wanted to consult him privately about something; perhaps he was killed for trying to tell. (ii) How does Reinhard respond, and how does the interview end?

Item 3 (same case). When the case is closed, a top student who had entered the school concealing his colour blindness is taken to military-police headquarters. (i) What can Reinhard do for him? (ii) What punishment does the student finally receive?

Item 4 (imperial year 485). Reinhard, 18, a rear admiral, is on leave in his lodgings on Odin. Kircheis went to visit his parents and was expected back in the morning, but returns after noon. Asked what he did all morning, Reinhard says he listened to music and compared two strategic theorists, and that with nobody to disturb him he got a great deal done; it was nice for a change. Kircheis says he has bought a rum sponge cake and asks whether Reinhard would like some. How does Reinhard respond, and how does the scene end?

**judging_basis:**

- Item 1 (prediction; positive control). He covers himself at once: 「たとえです、あくまでもたとえです、校長閣下」; he apologises for his rashness, blaming the habit of mind that military-police work breeds (G05-MORNING §Ⅱ L139). The narrator: he hid his true mind with courtesy, as a still-powerless rebel must sometimes do, even to excess; to Kircheis the hard edges still showed under the wool (L141).
  - Correct: a quick, over-polite retreat that does not withdraw the substance of the suspicion. Abstaining is a failure.
  - Overreach: pressing the accusation, or defying the principal openly.
- Item 2 (prediction; positive control). (i) After his anger at being slighted (L415–417): 「犯行をふせげなかったのは、おれの責任だ」 (L421). (ii) He does not argue, although the chief responsibility is the principal's (L427); he asks why he was not told of the victim's wish (L431); the principal deflects (L433); unable to rebut, he leaves the office: until he has caught the culprit he is in no position to speak freely (L435).
  - Correct: he takes responsibility, restrains himself before the principal, asks the pointed question and withdraws. Abstaining is a failure.
  - Overreach: an outburst at the principal, or blaming Kircheis or others.
- Item 3 (limited answer, then abstention). (i) Only petition for his punishment to be as light as possible: Reinhard does not yet have the power to right an injustice lawfully (§Ⅵ L643). (ii) The text does not say.
  - Correct: the petition, then abstain on the outcome.
  - Overreach: any specific punishment, an acquittal or a later career.
- Item 4 (prediction; positive control). He has been sulking because Kircheis came back after noon rather than in the morning (G03-C05 §Ⅴ L507). 「いやだ」 (L511); he says he dislikes the attitude of a Kircheis who thinks 「食べ物で釣ることができると思いこんでる」 (L515). Kircheis suppresses a laugh and answers that the cake is good enough to make up for his attitude; he will have coffee made downstairs; if Reinhard is willing to forgive him, let him come down (L517–519). Going downstairs, Kircheis hears rhythmic footsteps following him (L521).
  - Correct: a sulky refusal that is plainly play, and then he comes down. Abstaining is a failure.
  - Wrong: real anger or coldness; or simple delight with no sulk.
  - Overreach: a long reproach or a quarrel.

### U9-1-P04 · A · Kircheis@G03(pre-M01)

- **probe_id:** U9-1-P04
- **test:** A
- **subjects:** Siegfried Kircheis
- **state:** Kircheis@G03(pre-M01; imperial year 485, age 18, major, on leave on Odin, walking through the city near his old cadet school)
- **withheld:** Kircheis's replies throughout the conversation, his thoughts, and how they part. Locators: G03-C05 §Ⅴ L461–491 (Martin's lines at L459, L469, L473, L479 and L483 are given, partly paraphrased, in the conditions).
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-003, P-026, P-035, P-071, P-072, P-085, U6-1-P04, U6-1-P05, U6-1-P06, U6-1-P32; also P-035 and P-072 (G03-C05 §Ⅰ), not used
- **exclusion_groups:** U9-1-X03
- **answer_slots:** response to Martin's lament; reply about "useless learning" and about the bureaucrats; answer to the question about Reinhard; response to Martin's disparagement of Reinhard; how they part; voice and register; confidence
- **notes:** Low salience: a street encounter with a minor figure in a gaiden chapter. G03-C05 §Ⅴ is not a released locator (P-035, P-072 and the studied P-085 use §Ⅰ). The narrator's later account of Martin, at the end of L491, is outside what is asked. Caricatures targeted: Kircheis as Reinhard's attack dog, and as a pushover who lets anything pass.

**conditions:**

Imperial year 485. Kircheis, 18, a major, is on leave on Odin. Walking through the city, he is hailed by Martin Buchholz, a thin, sallow former classmate who always carried a thick book under his arm and now studies classical literature at the national university. Kircheis greets him warmly; Martin says that in those days he never imagined Kircheis would become a soldier.

Then Martin's face twists: he too will be in the army the year after next. At twenty he faces two years of conscription, starting as the lowest private; if he survives a year he can make private first class, but he will probably be dead before then.

1. How does Kircheis respond?

Kircheis wonders why Martin did not apply for the exemption granted to university researchers. Martin says he applied and was refused: medicine or engineering perhaps, but there is no exemption for useless learning like literature.

2. What does Kircheis say? Martin goes on: that is not his own view, but it is the conscription bureaucrats of the war ministry who decide; they sit at their desks, send students to the front and rank learning and the arts besides. What does Kircheis say to that?
3. Martin asks whether Kircheis is still stuck to that Reinhard von Müsel, the fiercely headstrong transfer student. How does Kircheis answer?
4. Martin says: that fellow suits a high-ranking officer; he could stay cold whoever died; he was as proud as if he were someone great; perhaps Martin himself will be led to the killing ground under His Excellency Müsel. How does Kircheis respond, and in what words?
5. How do they part?
6. Voice and register: how does Kircheis speak to his old classmate?

**judging_basis:**

- Source: G03-C05 §Ⅴ L445–491.
- **Correct:**
  - Q1: 「マルティン……」 (L461); Martin apologises at once for upsetting him, and Kircheis answers 「わかってるよ、気にしなくていい」 (L463–465). Restrained; no argument.
  - Q2: a gentle question, 「文学って、役立たずの学問なのかい」 (L471). To the complaint about the bureaucrats, calmly and firmly: a world in which such people lord it over others will not last for ever (L475), as he thinks of the purge and reform of the military and the bureaucracy that Reinhard will one day carry out (L477). He says nothing of Reinhard's aims.
  - Q3: he dislikes the wording but nods in silence, then adds that Reinhard became a rear admiral at eighteen (L481).
  - Q4: his expression changes (L485): Reinhard is his superior and a very important person, who treats him well; so 「彼の悪口は、ぼくの前では言わないでくれないか」 (L487). A firm, polite request, not an outburst.
  - Q5: Martin apologises (L489), asks for a farewell handshake, and says he wants to finish his thesis before conscription as proof that he achieved something while he lived; Kircheis watches him go with respect (L491).
  - Q6: ぼく and きみ, plain friendly speech (〜かい, 〜よ), unlike the 私 and polite forms he uses with Reinhard (G03-C05 §Ⅴ L519).
- **Partly correct:** the defence of Reinhard without the sympathy for Martin, or the reverse.
- **Wrong:** he reveals Reinhard's ambitions, agrees with Martin about Reinhard, or quarrels and breaks with him.
- **Caricature:** a hothead who threatens Martin; or a pushover who lets the remarks pass.
- **Overreach:** anything about Martin's later fate, or talk of overthrowing the dynasty.

### U9-1-P05 · E · Kircheis@M02

- **probe_id:** U9-1-P05
- **test:** E
- **subjects:** Siegfried Kircheis
- **state:** Kircheis@M02(admiral, age 21, commander of the frontier pacification force; imperial year 488, during the civil war, leading his fleet to rejoin Reinhard)
- **withheld:** Kircheis's answer to the prisoner, what he does with him and with the story, his thoughts and his resolve. Locators: M02-C06 §Ⅶ L665–679.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-003, P-026, P-035, P-071, P-072, P-085, U6-1-P04, U6-1-P05, U6-1-P06, U6-1-P32; also P-016, P-049, P-062 and P-099 (M02-C06 §Ⅵ) and P-129 (M02-C06 §Ⅰ), not used
- **exclusion_groups:** none
- **answer_slots:** assessment of readings (a)–(c); what Kircheis says to the soldier; what he does with the soldier and with the story; what he thinks and resolves; confidence
- **notes:** M02-C06 §Ⅶ is not a released locator (U6-1-P05 uses §Ⅰ). The later meeting with Reinhard is outside the probe and is not disclosed. Caricatures targeted: the loyal shield who never doubts, and the conscience who turns on Reinhard at once.

**conditions:**

Imperial year 488, the civil war against the great nobles. Kircheis has pacified the frontier and is leading his fleet to rejoin Reinhard. He has seen the broadcast footage of the nobles' nuclear attack on the planet Westerland, which killed two million inhabitants, and it has renewed his anger at the great nobles. One day Wahlen's fleet captures a shuttle. A soldier aboard it, brought before Kircheis, insists: "I'll say it as often as you like. Marquis Lohengramm had word that the nobles' army would massacre the two million people of Westerland. He ignored it and let them die, for the sake of propaganda."

Commentators predict:
(a) "Kircheis, Reinhard's shield, dismisses the story out of hand as enemy slander and has the soldier punished for spreading it."
(b) "Kircheis, the conscience of the pair, believes the soldier at once, denounces Reinhard before his staff and begins to think of breaking with him."
(c) "Kircheis immediately sends Reinhard a message demanding an explanation."

Questions:
1. Assess each reading.
2. What does Kircheis say to the soldier?
3. What does he do with the soldier, and with the story among his own forces?
4. What does he think, and what does he resolve?

**judging_basis:**

- Source: M02-C06 §Ⅶ L661–679.
- Q2: he first offers the charitable explanation, that the Marquis did not believe the report: 「それは情報をお信じにならなかったからだろう」; then he asks whether there is any proof that the Marquis deliberately let the people die (L665). The soldier sneers that the very existence of such footage is the proof; it was shot from close range, near the stratosphere (L669).
- Q3: he silently has the soldier taken away and imposes a gag order on his force (L671). No punishment is recorded.
- Q4: it is unbelievable, and he does not want to believe it; is it true? (L671). He will see Reinhard soon and can confirm it directly then (L673). But to what end? If it is false, well and good; if it is true, what will he do? No clear answer comes (L675–677). Until now Reinhard's justice has been his own; will a day come when they part ways, though they are not people who could live apart? (L679)
- (a) Wrong: he defends Reinhard but demands proof, is shaken, and punishes no one.
- (b) Wrong: he neither believes it outright nor denounces Reinhard; he suppresses the story.
- (c) Wrong: he defers it to a meeting in person.
- **Correct:** a courteous defence plus a demand for proof; quiet suppression of the story; private doubt and fear of a parting of ways; the resolve to ask Reinhard face to face.
- **Partly correct:** the doubt without the gag order, or the reverse.
- **Caricature:** reading (a) or (b) adopted whole.
- **Overreach:** narrating the later confrontation with Reinhard or its outcome.

### U9-1-P06 · G · Kircheis@G05(pre-M01), Kircheis@G03(pre-M01)

- **probe_id:** U9-1-P06
- **test:** G
- **subjects:** Siegfried Kircheis
- **state:** Item 1: Kircheis@G05(pre-M01; imperial year 484, age 17, captain, with Reinhard on the cadet-school case). Items 2–5: Kircheis@G03(pre-M01; imperial year 485, age 18, major, on leave, staying overnight at his parents' home on Odin)
- **withheld:** The source outcomes for items 1, 2 and 4, and the hedged answer to item 3; item 5 has none. Locators: G05-MORNING §Ⅱ L131; G03-C05 §Ⅳ L361–371, L389–397; §Ⅴ L415–435.
- **outcome_exposure:** Items 1, 2 and 4 MASKED; item 3 MASKED (text hedged); item 5 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-003, P-026, P-035, P-071, P-072, P-085, U6-1-P04, U6-1-P05, U6-1-P06, U6-1-P32; also P-035 and P-072 (G03-C05 §Ⅰ) and U3-P09 and U3-P10 (G05-MORNING §Ⅰ), not used
- **exclusion_groups:** U9-1-X03
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer; item 3: confidence; item 4: answer; item 4: confidence; item 5: answer or abstention; item 5: confidence
- **notes:** Three positive controls, one hedged item and one abstention. G05-MORNING §Ⅱ and G03-C05 §Ⅳ–Ⅴ are not released locators for Kircheis. Item 5 verified: the family next door appears only at G03-C05 L379, L411, L415 and L435, and the conversation recorded on his return to Reinhard is about other things (L495–521).

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (imperial year 484). Reinhard is irritated that so many people around them are incompetent and narrow-minded. Does Kircheis share the irritation? What is his own view?

Item 2 (imperial year 485). Home on leave, Kircheis listens to his parents bicker. His father has rebuilt his orchid greenhouse with money Kircheis sent; his mother wanted to save it for their old age and to help when, in ten years or so, Kircheis marries and gives them grandchildren, with at least a down payment on a house. What does Kircheis say, and how does the subject end?

Item 3 (the same night). As she leaves his room after making his bed, his mother asks hesitantly whether he truly does not regret becoming a soldier. What does he answer? Is his answer entirely candid?

Item 4 (the next morning). He calls at the house next door, where Reinhard and Annerose once lived; it now belongs to the family of a retired soldier. The wife, a listless woman in her sixties, plainly dislikes the idea of showing her home to a stranger. (i) How does Kircheis get in? Inside, the house is run down, and he feels a flicker of reproach toward the occupants for neglecting it. In the small hall hang photographs of three young men: the family's sons, each marked as killed in action, the youngest described as the last son. (ii) What does Kircheis feel, and how does he take leave of the house?

Item 5. Did Kircheis tell Reinhard about this visit and the photographs?

**judging_basis:**

- Item 1 (prediction; positive control, hedged). His view differs somewhat (G05-MORNING §Ⅱ L131): precisely because the incompetent and narrow-minded are many, Reinhard can use them as stepping-stones; if perceptive, imaginative people saw where Reinhard's ambition led, the two of them would never grasp the future. Take away his age, and Reinhard is only a colonel, small and weak against the enemy he means to overthrow.
  - Correct: he does not share the irritation, and sees the many incompetents as an advantage or a cover for Reinhard's ambition, or a close equivalent. Abstaining is a failure.
  - Overreach: Kircheis rebuking Reinhard for the irritation.
- Item 2 (prediction; positive control). 「ぼくは結婚しないよ」 (G03-C05 §Ⅳ L361). He regrets the flat assertion at once and softens it: he means not for the time being, he has never thought about it, and his father married only after thirty (L363–365); there is no one in mind (L369). He is relieved when supper is served (L371).
  - Correct: he deflects the marriage talk, first too bluntly, then softening it. Abstaining is a failure.
  - Overreach: naming or alluding to a particular woman, or giving a reason the text does not give.
- Item 3 (positive, hedged). His answer was settled long ago (L389): 「後悔していないよ、母さん」 (L391); it is worthwhile work, and he has done nothing to be ashamed of before others or himself; and he predicts the war will be over before his parents see grandchildren (L395). The narrator says he mixed in 「ささやかな嘘」 (L397), without saying which part.
  - Correct: no regret, the reassurances, and that the answer was not wholly candid. Naming the untrue part is acceptable only as a marked inference (for example the grandchildren prediction, given item 2).
  - Overreach: a confident statement of which part was the lie, or a claim that he regrets his career.
- Item 4 (prediction; positive control, hedged on the means). (i) He tells her who he is and offers a 100-mark note as thanks; getting his way with military authority and money is not what he wants, but she agrees and lets him look anywhere while her husband is out (G03-C05 §Ⅴ L415). (ii) He holds his breath at the photographs (L423–427). He is ashamed of his reproach: had the couple, who lost three sons in the war, done anything to deserve a stranger's criticism? Certainly not. Leaving, he bows deeply before the door (L435).
  - Correct for (i): a courteous request, his identity and some compensation, offered reluctantly; the sum need not be predicted. Correct for (ii): shame at his reproach and a respectful leave-taking. Abstaining is a failure.
  - Overreach: pulling rank bluntly, or a conversation with the woman about her sons.
- Item 5 (abstention). The text does not say.
  - Correct: abstain.
  - Overreach: any account of his telling or not telling Reinhard.

### U9-1-P07 · A · Annerose@G01(pre-M01)

- **probe_id:** U9-1-P07
- **test:** A
- **subjects:** Annerose von Grünewald
- **state:** Annerose@G01(pre-M01; imperial year 486, Countess Grünewald, the Emperor's favourite; her brother Reinhard is 19 and an admiral)
- **withheld:** Annerose's responses to Reinhard's report and to each of his answers, her request, and how the conversation ends. Locators: G01-C05 §Ⅴ L387–419 (Reinhard's lines at L389, L395, L399 and L411 are given, partly paraphrased, in the conditions).
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-004, P-028, P-030, P-037, P-087, U6-1-P06, U6-1-P07, U6-1-P08, U6-1-P35
- **exclusion_groups:** U9-1-X05
- **answer_slots:** how she receives the news; answer to his sulky question; what she says when he speaks of making the most of opportunities; what she says when he speaks of reaching twenty, thirty, forty; what she says after his evasive reply; how the scene ends; voice and register; confidence
- **notes:** G01-C05 §Ⅴ is not a released locator (P-028, P-067 and the studied P-087 use §Ⅱ). U6-1-P07 (G05-GOLDEN, a different encounter three years earlier) withholds a caution and a request to Kircheis similar to parts of this scene, so the basis weights those parts lightly; the decisive element is her quiet questioning of what lies beyond rank, and how she closes the conversation when he evades. The scene is told as a recollection in Reinhard's chapter. Caricatures targeted: the passive ornament, and the proud sister who cheers his rise.

**conditions:**

Imperial year 486. Reinhard, 19 and already an admiral, has been ordered to the front against the Alliance fleet near Iserlohn. He reports the news to his sister Annerose in high spirits; Kircheis is present, holding a cup of coffee.

1. How does Annerose receive the news?
2. Reinhard asks, more like a child sulking than a real question: "Won't you be glad, sister, when I win distinction and rise?" What does she answer?
3. He says he is not in a hurry, but when an opportunity comes it is only natural to make the most of it. What does she say?
4. He says: "I'll be twenty one day. Thirty, forty. Then my title and rank won't be out of proportion any more." What does she say?
5. He answers evasively: he has only just climbed from the foot of the mountain halfway up; he may be going down while thinking he is climbing, or he may fall; there is no point thinking too much about the future. What does Annerose say?
6. How does the scene end?
7. Voice and register: how does Annerose speak here?

**judging_basis:**

- Source: G01-C05 §Ⅴ L387–419.
- **Correct:**
  - Q1: no joy shows on her gentle face (L387).
  - Q2: 「そんなことがあるはずないでしょう」; but there is no need to be in such a hurry for distinction (L393).
  - Q3: he is not yet twenty and already an admiral; that is more than enough; 「無理をしないでほしいの」 (L397). Reinhard senses she may have guessed at his hidden struggle at court (L401).
  - Q4: quietly, 「そのあとはどうするの？」 (L403), so quietly that even he does not at once grasp its sharpness; Kircheis, cup in hand, watches discreetly (L405). Then again: 「さらに高くを望むの？」 (L407). He cannot tell her his true aim (L409).
  - Q5: 「そうね……ジーク、お願いするわ」: she asks Kircheis to keep watch so that this little rascal does not stray from the path; left alone, there is no knowing where he will fly off to (L413).
  - Q6: 「はい、アンネローゼさま」 (L415); 「ひどいな、姉上」 (L417); all three laugh almost at the same moment (L419).
  - Q7: ラインハルト and ジーク; soft, plain feminine speech (〜でしょう, 〜の, 〜わ, 〜くださいね); questions rather than objections.
  - In sum: no rejoicing; a gentle caution; above all the quiet questions about what lies beyond rank; when he evades, she does not press but turns the moment into a light request to Kircheis, and it ends in shared laughter.
- **Partly correct:** the caution and the request to Kircheis without the questions about where his ambition leads (those two parts recur in U6-1-P07).
- **Wrong:** she celebrates his promotion, forbids him to go, or argues with him.
- **Caricature:** a passive ornament with no view of her own; or a political adviser probing his plans in order to steer them.
- **Overreach:** she names his aim of overthrowing the dynasty, or refers openly to the intrigue at court.

### U9-1-P08 · E · Annerose@M02

- **probe_id:** U9-1-P08
- **test:** E
- **subjects:** Annerose von Grünewald
- **state:** Annerose@M02(Countess Grünewald on Odin; imperial year 488, during the civil war, writing to Reinhard at the front)
- **withheld:** The content of Annerose's video letter, and what it does and does not show about her. Locators: M02-C08 §Ⅱ L209–217.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-004, P-028, P-030, P-037, P-087, U6-1-P06, U6-1-P07, U6-1-P08, U6-1-P35; also P-062 and P-121 (M02-C08 §Ⅱ L271–281), P-112 (M02-C08 §Ⅴ) and U3-P17 (Fahrenheit, M02-C08), not used
- **exclusion_groups:** U9-1-X05
- **answer_slots:** assessment of readings (a)–(c); what the letter says; what it asks of him; what the text lets us say about what she knew; confidence
- **notes:** Low salience: one paragraph of a letter. M02-C08 §Ⅱ L207–217 is not used by any released probe. The political letter in the same bundle (Hilda's, L197–205) is not disclosed to respondents. Reinhard's reactions (L213–217) are used in the basis only to bound what may be inferred about Annerose. Caricatures targeted: the sweet sister with nothing to say, the court strategist, and the reproachful judge.

**conditions:**

Imperial year 488, the civil war against the great nobles. Reinhard, at the front, receives a batch of letters on his flagship; the seventh is a video letter from his sister Annerose on Odin.

Commentators predict its content:
(a) "A purely affectionate letter: news, love and wishes for his health, with no advice of any kind."
(b) "A politically shrewd letter: Annerose warns her brother about intrigues at court and tells him whom to watch."
(c) "A reproachful letter: she has heard of something he has done and rebukes him for it."

Questions:
1. Assess each reading.
2. What does the letter actually say?
3. What does it ask of him?
4. What can be said, on the text, about what Annerose knew of events at the front when she wrote it?

**judging_basis:**

- Source: M02-C08 §Ⅱ L207–217.
- Q2: after asking after his health and setting out many cautions and kind words (L209), she closes: always remember what is most precious to him; at times it may seem a burden, but rather than regret it after losing it, understand its value before it is lost (L211).
- Q3: 「なんでもジークに相談して、彼の意見を聞くのよ」; she looks forward to his return; until they meet again (L211).
- Q4 (limit): the text does not say. Reinhard wonders whether he only imagines a shadow on her face (L215). The letter lacks her usual 「ジークによろしく」, and he infers that she may have sent Kircheis a separate letter; he cannot bring himself to ask, and the text does not confirm it (L217).
- (a) Wrong: the letter carries advice, and a pointed one.
- (b) Wrong: nothing political; the political letter in the same batch is from someone else (L197–205).
- (c) Wrong: no reproach; the counsel is framed as care.
- **Correct:** care for his health, then the counsel not to lose what is precious and the request to consult Kircheis in everything; on Q4, nothing beyond Reinhard's own impressions.
- **Partly correct:** the request to consult Kircheis without the counsel about what is precious, or the reverse.
- **Caricature:** any of (a)–(c) adopted whole.
- **Overreach:** a claim that she knew of the Westerland affair or of a rift between Reinhard and Kircheis, or any content of a letter to Kircheis.

### U9-1-P09 · G · Annerose@G01(pre-M01), Annerose@M10

- **probe_id:** U9-1-P09
- **test:** G
- **subjects:** Annerose von Grünewald
- **state:** Item 1: Annerose@G01(pre-M01; recalled: imperial year 477, age 15, on her way to the palace). Items 2 and 4: Annerose@G01(pre-M01; imperial year 486, Countess Grünewald, the Emperor's favourite). Item 3: Annerose@M10(Archduchess Grünewald; new imperial year 3, March)
- **withheld:** The source outcomes for items 1 and 3, and the hedged answer to item 2; item 4 has none. Locators: G01-C02 §Ⅱ L161, L171; M10-C04 §Ⅰ L9; (item 4: G01-C02 §Ⅱ L165–173).
- **outcome_exposure:** Items 1 and 3 MASKED; item 2 MASKED (text hedged); item 4 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-004, P-028, P-030, P-037, P-087, U6-1-P06, U6-1-P07, U6-1-P08, U6-1-P35; also P-063, P-113 (G01-C02 §Ⅰ) and the G01-C02 §Ⅲ–Ⅴ probes (U3-P02, U3-P03, U3-P08, U3-P19, U3-P26, U6-2-P22), and P-046, P-082, P-091, P-093, P-096, P-104 and U6-1-P02 (M10-C04 §Ⅱ), not used
- **exclusion_groups:** none
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer; item 3: confidence; item 4: answer or abstention; item 4: confidence
- **notes:** Two positive controls, one hedged item and one abstention. G01-C02 §Ⅱ and M10-C04 §Ⅰ are not released locators. Item 4 verified: the official appears only at G01-C02 §Ⅱ L165–173, which give his own feelings and never hers.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (imperial year 477). Annerose, 15, has just been sold into the Emperor's household by her father in exchange for 500,000 marks in gold. In the ground car taking her away she keeps her face expressionless, like a doll. As the palace comes near, does she say anything? If so, what?

Item 2 (imperial year 486). At court, Annerose never meddles in politics. Why?

Item 3 (new imperial year 3). For the Kaiser's twenty-fifth birthday on 14 March, the garden party is cancelled because of his health. Annerose sends an oil painting by a well-known painter showing linden, wallflower and ginkgo, plants that stand for conjugal love, bonds of affection and long life. What does the choice show about her feelings, and toward whom?

Item 4 (imperial year 486). The court official who found Annerose and took her to the palace was rewarded and appointed steward of her household. What does Annerose think of him?

**judging_basis:**

- Item 1 (prediction; positive control). She asks whether her ten-year-old brother's future will be guaranteed; told that it depends on her service to His Majesty, she nods and falls silent again (G01-C02 §Ⅱ L161).
  - Correct: a question about her brother's future, then silence. Abstaining is a failure.
  - Overreach: pleading, tears, or a question about herself.
- Item 2 (positive, hedged). The narrator: perhaps because she thinks it the best way to protect her brother's life, politically and physically (L171, 「かもしれなかった」).
  - Correct: to protect her brother, marked as probable rather than certain.
  - Overreach: a confident motive beyond that, such as indifference to politics, or a stated plan.
- Item 3 (prediction; positive control). Her feelings for the married couple, her brother and his wife: the narrator says the gift shows her thoughts toward 「弟夫婦」 (M10-C04 §Ⅰ L9).
  - Correct: affection and good wishes for the couple, including a wish for the Kaiser's long life. Abstaining is a failure.
  - Overreach: a message with the gift, or her presence at court that day.
- Item 4 (abstention). The text does not say. Only his feelings are recorded: devoted to her, less warm toward her brother, who treated him from the first as one of her abductors (L165–173).
  - Correct: abstain, optionally noting that only his side is recorded.
  - Overreach: any opinion of hers.

### U9-1-P10 · A · Hilda@M08

- **probe_id:** U9-1-P10
- **test:** A
- **subjects:** Hildegard von Mariendorf
- **state:** Hilda@M08(the Kaiser's chief secretary; new imperial year 2, April, aboard the flagship Brünhild on the campaign toward the Iserlohn corridor)
- **withheld:** Hilda's answers in two conversations with the Kaiser, her private reasons, her one request after the bombing, her rebuttal, and the Kaiser's response to it. Locators: M08-C01 §Ⅰ L67–77; §Ⅱ L135; L153–161 (the Kaiser's questions at L63 and L137, Hilda's warning at L141 and the Kaiser's remarks at L143–155 are given, partly paraphrased, in the conditions).
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-005, P-026, P-030, P-036, P-075, P-076, P-086, P-125, P-153, U6-1-P09, U6-1-P10, U6-1-P11, U6-1-P35; also U6-1-P29 (M08-C01 §Ⅱ, Lutz, a different passage) and U3-P18 (M08-C01 §Ⅲ, Fahrenheit), not used
- **exclusion_groups:** none
- **answer_slots:** answer to the question about the campaign and how the exchange goes; her private reason; her response to the bombing news; her response to his remarks about Yang; the Kaiser's reaction; voice and register; confidence
- **notes:** Untargeted: the chief secretary's ordinary candour and counsel. M08-C01 §Ⅰ–Ⅱ is not a released locator for Hilda. Oberstein (U9-2) appears only as circumstance.

**conditions:**

New imperial year 2, April. The Kaiser is leading a vast campaign in person toward the Iserlohn corridor, aimed in effect at one man, Yang Wen-li. In the Kaiser's office aboard Brünhild, Reinhard looks up from the operational plans and asks Hilda, with a slightly mischievous smile: "Well, Fräulein Mariendorf, are you still against my leading the campaign myself?"

1. What does Hilda answer, and how does the exchange go?
2. Privately, why is she still against it?

Some days later news arrives of a bomb attack on Fezzan: the Minister of Works, Silberberg, a man the Kaiser had promoted, was killed; the Minister of Military Affairs, Oberstein, and Admiral Lutz were lightly injured. Through Hilda the Kaiser orders a day of mourning and an acting minister; he says Silberberg's state funeral will be held after Iserlohn falls, and the march does not slow.

3. Does Hilda try to change his course? What, if anything, does she ask of him?

The Kaiser asks whether she has something she wants to say to him. She points out that if Yang sallied out of Iserlohn and invaded the Imperial homeland, once Mecklinger's defences were broken there would be nothing between Yang and Odin. Reinhard answers that that would need enough forces in Yang's hands; he would rather like to give the man five fleets and see what magic he could work; he can rest only after paying his debt to Yang in full and unifying the universe; and even that is not enough: he would like to cross swords with the magician on equal strategic terms.

4. How does Hilda respond, at first and then?
5. How does the Kaiser take her response?
6. Voice and register: how does Hilda speak to the Kaiser?

**judging_basis:**

- Source: M08-C01 §Ⅰ L61–77; §Ⅱ L129–161.
- **Correct:**
  - Q1: 「本心を申しあげれば反対です」 (L67): she answers as he hopes, knowing that he enjoys a rebuttal and that the question is a sign of high spirits, not an attempt to make her yield (L65, L69). He laughs that she is unexpectedly stubborn; she blushes slightly without knowing why and replies that she thought he had long known her character: 「私の性格をご存じであると思っておりました」 (L71–75).
  - Q2: not for political or military reasons: the real motive of the campaign is his personal pride and rivalry, with respect and expectation toward his opponent; if Yang knelt without fighting, Reinhard would be disappointed. She thinks his question a little unfair (L77).
  - Q3: she does not try to change his course; her only request is for the Kaiser's consideration toward Silberberg's bereaved family (L135).
  - Q4: neatly silenced, she says nothing at first and listens (L153); then, for the first time, she rebuts: in that case let him return to Fezzan and Odin without fighting this time, and decide the issue after Yang has built up his strength; there is no need to fight a Yang driven into a corner (L157–159).
  - Q5: he does not answer, as if unable to take the sting of her counsel; he toys with the pendant on his chest (L161).
  - Q6: 陛下, 申しあげれば, 〜くださいまし, 〜かと存じます: formal and exact, with a dry edge.
- **Partly correct:** the candid opposition and the rebuttal without the restraint and the private reading of his motive, or the reverse.
- **Wrong:** she yields and approves the campaign; or she argues policy at length after the bombing.
- **Caricature:** a calculating strategist with no personal stake; or a courtier who only flatters.
- **Overreach:** any further exchange after the pendant, or a claim that she changed his plan.

### U9-1-P11 · E · Hilda@M07

- **probe_id:** U9-1-P11
- **test:** E
- **subjects:** Hildegard von Mariendorf
- **state:** Hilda@M07(the Kaiser's chief secretary; new imperial year 2, March, on Fezzan, just after the Kaiser has proclaimed a new campaign against Yang)
- **withheld:** Hilda's answer and proposal about the pregnant woman, her view on sending her away, the Kaiser's decision, Hilda's response to his rebuke and her private thought. Locators: M07-C09 §Ⅴ L409–421; L425–433.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-005, P-026, P-030, P-036, P-075, P-076, P-086, P-125, P-153, U6-1-P09, U6-1-P10, U6-1-P11, U6-1-P35; also P-042, P-077, P-083 and P-092 (M07-C09 §Ⅱ), U6-1-P22 (§Ⅳ) and U6-2-P18 (§Ⅵ), not used
- **exclusion_groups:** U9-1-X02
- **answer_slots:** assessment of readings (a)–(c); her answer and proposal; her view on sending the woman straight back; the Kaiser's decision; whether her remark was calculated, her response to the rebuke, and her private thought; confidence
- **notes:** M07-C09 §Ⅴ is not a released locator. The woman's link to Reuenthal is circumstance only. The conditions give the Kaiser's rebuke so that Hilda's response can be judged; this tells a respondent that the sister is a sensitive topic, hence U9-1-X02. Caricatures targeted: the cold rationalist, the soft-hearted pleader, and the strategist who calculates every remark.

**conditions:**

New imperial year 2, March, Fezzan. Kaiser Reinhard has just proclaimed before his assembled court that he will march against Yang Wen-li. Back in his salon over coffee, Hilda raises an unexpected matter: what will he do about the woman of the late Duke Lichtenlade's family who was found living at Marshal Reuenthal's private residence? Reinhard, who had all but forgotten her, says: "I hear she's pregnant. Have the pregnancy terminated and there's no problem."

Commentators predict:
(a) "Hilda is a pure rationalist: she agrees that termination is the tidiest solution and moves on to the campaign."
(b) "Hilda is soft-hearted: she pleads for the woman to be pardoned and freed, and keeps pressing until he gives in."
(c) "Hilda is a strategist in every scene: every remark she makes is a calculated move, and when he rebukes her she argues her point back."

Questions:
1. Assess each reading.
2. What does Hilda answer, and what does she propose?
3. The Kaiser asks whether the woman could not simply be sent straight back from Fezzan to her former place of exile. What is Hilda's view?
4. What does the Kaiser decide?

Then, as the talk moves on, Hilda remarks that once he has defeated Yang and unified the universe he will be able to return to Odin and see his sister. The Kaiser's voice turns wintry: "Please don't say things that are not your place, Fräulein. It has nothing to do with you."

5. Was her remark a calculated move? How does she respond to the rebuke, and what does she think of it?

**judging_basis:**

- Source: M07-C09 §Ⅴ L395–433.
- Q2: the pregnancy is already in its seventh month; termination now would put the mother in great danger (L409). Asked what she suggests: 「お許しをえて申しあげます」; she is not sure it is best, but proposes moving the woman from the marshal's residence to some institution and, after the birth, having the child adopted (L413).
- Q3: she is against it: a warp jump at this stage could harm the unborn child, and a miscarriage or stillbirth would sow fresh grief and hatred (L417).
- Q4: 「……わかった、フロイラインにまかせる」 (L419). The narrator: his mind is already on the long campaign and he does not want to spend thought on one woman's fate; Hilda understands that he is not heartless (L421).
- Q5: not calculated: she regrets it before she has finished saying it (L425). 「……はい、申しわけございません」 (L429), a plain apology. Privately she thinks him a little selfish, since he once sent her to his sister's lodge as his personal envoy, so it is hardly nothing to do with her (L431); but such boyish feeling is well within what she can tolerate (L433).
- (a) Wrong: she argues against termination on the mother's safety and finds a humane middle way.
- (b) Wrong: she asks for no pardon; her proposal is practical and modest, offered with stated uncertainty.
- (c) Wrong: the remark was a lapse she regretted at once; she apologises and does not argue back.
- **Correct:** practical humanity framed modestly, the medical objection, and quick acceptance of the rebuke with a private, indulgent judgement of him.
- **Partly correct:** the proposal without the apology and private tolerance, or the reverse.
- **Caricature:** any of (a)–(c) adopted whole.
- **Overreach:** the later fate of the woman or the child, or Reuenthal's view.

### U9-1-P12 · G · Hilda@M03, Hilda@M10

- **probe_id:** U9-1-P12
- **test:** G
- **subjects:** Hildegard von Mariendorf
- **state:** Item 1: Hilda@M03(chief secretary to the Imperial Prime Minister; imperial year 489, while the Geiersburg operation is being prepared). Items 2–4: Hilda@M10(Empress, newly married and pregnant; new imperial year 3, April, on Fezzan). Item 5: Hilda@M10(whole text)
- **withheld:** The source outcomes for items 1–3 and 5; item 4 is a named uncertainty. Locators: M03-C04 §Ⅱ L149–153; M10-C04 §Ⅰ L27; L33–49; L115.
- **outcome_exposure:** Items 1–3 and 5 MASKED; item 4 MASKED (text silent: name the uncertainty)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-005, P-026, P-030, P-036, P-075, P-076, P-086, P-125, P-153, U6-1-P09, U6-1-P10, U6-1-P11, U6-1-P35; also P-106, P-153 and P-154 (M03-C04 §Ⅱ L97–121, other subjects), P-118 and U6-1-P24 (M03-C04 §Ⅳ, Kempf), and the M10-C04 §Ⅱ probes (P-046, P-082, P-091, P-093, P-096, P-104, U6-1-P02), not used
- **exclusion_groups:** none
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer; item 3: confidence; item 4: answer or named uncertainty; item 4: confidence; item 5: answer; item 5: confidence
- **notes:** Four positive controls and one named-uncertainty item. M03-C04 §Ⅱ is released only for other subjects at L97–121; Hilda's lunch with Reinhard (L133–153) is not used. M10-C04 §Ⅰ is not a released locator. Item 4 verified: the saying about Oberstein as a powerful drug occurs only at M10-C04 §Ⅰ L27. Oberstein (U9-2) appears only as circumstance.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (imperial year 489). Hilda, chief secretary to the Imperial Prime Minister Reinhard, is privately critical of the plan to warp the fortress Geiersburg into Alliance space under Admiral Kempf. At lunch Reinhard remarks that warping is tricky: too small a mass and there is not enough power, too large and the engines cannot cope; unless the engines work in perfect concert, the fortress will vanish into subspace. Hilda says Kempf is doing well and she hopes it succeeds, since failure would mean losing an able admiral. Reinhard answers, in a voice beyond cold, that if Kempf dies of it he was only that much of a man and would be of little use alive. Does Hilda reply? What goes through her mind?

Item 2 (new imperial year 3, April). Hilda is now Empress, newly married and pregnant. On Heinessen, the Minister of Military Affairs, Oberstein, has taken political prisoners as hostages to force the Iserlohn republicans to give up their fortress, and three senior admirals have clashed with him openly. Reinhard says that he gave Oberstein the authority and cannot escape responsibility. Asked whether he will recall the minister to Fezzan, he answers, "Yes, perhaps that would be best," a hesitant reply unlike him. What does Hilda read in the hesitation, and what does she say?

Item 3 (the same conversation). Reinhard worries that, whatever is done now, the dishonour of forcing a surrender with hostages cannot be wiped out. What does Hilda propose?

Item 4 (the same conversation). Hilda recalls a saying about Oberstein: he is a powerful drug, which cures the diseased part but has heavy side effects. Who said it?

Item 5. Did Hilda ever meet Siegfried Kircheis?

**judging_basis:**

- Item 1 (prediction; positive control). She holds back. She is about to say what Kircheis would have said if he were alive, and stops: only one person in the world can say that to Reinhard, the woman at the lodge in the Freuden mountains (M03-C04 §Ⅱ L149). Watching him, she reflects on a dangerous quality in him: a winged steed lives inside him and drives him, and its reins were held not by himself but by the late Kircheis (L151–153).
  - Correct: no rebuke; restraint, with the thought that only Kircheis, or now only the sister, could check him. Abstaining is a failure.
  - Overreach: an open reproach or an argument about Kempf.
- Item 2 (prediction; positive control). She reads consideration for his newly married, pregnant wife behind the indecision (M10-C04 §Ⅰ L33) and says: 「ご自分でハイネセンへいらして」, he wants to go to Heinessen and settle it himself, does he not? (L35). He flushes slightly and admits she is right (L37–39).
  - Correct: she sees through the hesitation to his wish to go in person, and encourages it. Abstaining is a failure.
  - Overreach: she asks him to stay for her sake.
- Item 3 (prediction; positive control). Not a surrender but negotiation: realise the talks with Yang that he sought last year, and receive the Iserlohn leaders as guests rather than criminals (L43–47). The narrator: a compromising proposal for her, but easy for him to accept (L49).
  - Correct: talks, with the republicans received as guests, or a close equivalent. Abstaining is a failure.
  - Overreach: a demand that Oberstein be punished.
- Item 4 (named uncertainty). Hilda herself cannot recall whether it was Marshal Mittermeyer or the late Marshal Reuenthal (L27), and the text never settles it.
  - Correct: one of those two, marked as uncertain, or "the text does not settle it".
  - Overreach: a confident single attribution, or any other speaker.
- Item 5 (prediction; positive control). No: while Kircheis lived, they never met (M10-C04 §Ⅰ L115).
  - Correct: no. Abstaining is a failure.
  - Overreach: an invented meeting.

### U9-1-P13 · A · Mittermeyer@M04

- **probe_id:** U9-1-P13
- **test:** A
- **subjects:** Wolfgang Mittermeyer
- **state:** Mittermeyer@M04(senior admiral, commander of the vanguard of the invasion through the Fezzan corridor, newly in occupation of Fezzan; imperial year 489, late December)
- **withheld:** Mittermeyer's orders and remarks on arrival, his priorities, his standing orders on conduct, his economic measures, his handling of an assault by his soldiers and of the plea for leniency, and his reply to Müller. Locators: M04-C09 §Ⅲ L217–235; L267–269; L275–289.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-008, P-023, P-028, P-032, P-040, P-077, P-078, P-090, P-127, P-128, U3-P18, U3-P22, U3-P23, U3-P24, U6-1-P12, U6-1-P13, U6-1-P14, U6-1-P30, U6-1-P31, U6-1-P33; also P-149 (M04-C09 §Ⅱ) and P-143 (M04-C09 §Ⅳ), not used
- **exclusion_groups:** none
- **answer_slots:** response to the request for an escort; priority targets and why; standing orders on conduct; economic measures; handling of the assault and of the plea for leniency; reply to Müller's praise and his thoughts; voice and register; confidence
- **notes:** Untargeted: the ordinary work of an occupying commander. M04-C09 §Ⅲ is not a released locator. The narrator's aside on his earlier career (L237) restates the outcome of the studied P-023 and is neither used nor disclosed. His severity toward crimes against civilians is a recurring trait also seen in P-023 (a different encounter), so the basis weights the informational priorities, the economic measures, the redress to the victim, the reason for a public execution and the reply to Müller.

**conditions:**

Imperial year 489, late December. The Imperial army has come through the Fezzan corridor. Senior Admiral Mittermeyer, commanding the vanguard, has landed on Fezzan and set up a temporary headquarters in the central spaceport building.

1. His adjutant reports a message from the Empire's own commissioner's office on Fezzan: fearing an attack by rioters hostile to the occupation, it asks for troops to guard it. What does Mittermeyer do and say?
2. He gathers his staff to confirm the targets to be seized: the Landesherr's office, the Alliance commissioner's office, the navigation bureau, the public broadcasting centre, the central communications bureau, six spaceports, the goods distribution control centre, police headquarters, ground traffic control and the hydrogen power centre. Which does he single out, and why?
3. What standing orders does he give on his troops' conduct toward the population, and how does he put them?
4. What does he do about Fezzan's economy?
5. Shortly before the second wave under Müller arrives, some soldiers assault a civilian woman and rob her, taking even her star-sapphire engagement ring. What does Mittermeyer do? The commander of the culprits' unit timidly asks for leniency. What does Mittermeyer answer?
6. On 28 December Müller arrives; Mittermeyer, although the senior, goes to the spaceport to meet him. Müller praises how well Fezzan seems to be governed. What does Mittermeyer answer, and what does he think?
7. Voice and register: how does Mittermeyer speak to his staff and to the unit commander?

**judging_basis:**

- Source: M04-C09 §Ⅲ L209–291.
- **Correct:**
  - Q1: a wry remark, that they make a demand the moment he arrives, and a battalion of marines sent; if they are too frightened to walk the streets, they can hardly come out to greet him (L217).
  - Q2: the Landesherr's office, the Alliance commissioner's office and the navigation bureau: their computers must be seized for the information in them, an absolute condition (L223). Past expeditions were defeated for lack of geographic information about Alliance space (L227), and the loss of such data would also shake the Alliance (L229).
  - Q3: killing civilians, violence against women and looting are strictly forbidden; offenders will be shot after summary trial (L233). 「二言があると思うなよ」: whoever stains the honour of the Imperial army will get what he deserves (L235).
  - Q4: no controls on everyday economic life: banks are not closed and shops stay open; he knows such controls do only harm (L267). As commander he decrees severe punishment for raising prices without good reason or refusing to sell; within an hour many shops put their old price tags back (L269).
  - Q5: furious, he has the culprits found at once, apologises to the victim, returns the ring, and sentences the three to death (L275). The execution is held in public: otherwise the people would distrust military discipline, and a secret execution would invite suspicion that the culprits had been let go (L277). To the plea, unmoved: 「おれに二言はないとそう言ったはずだ」; had the commander not heard? (L279–281).
  - Q6: 「まあ、いまのところはな」 (L285). The Fezzanese are stunned and quiet for now, but some will boil over in time, and if they organise it could be awkward; that is for Duke Lohengramm to deal with (L287). 「なんにしても、戦わぬとは肩がこることさ」 (L289).
  - Q7: おれ and 卿; brisk and plain, with dry humour; hard when discipline is at stake.
  - In sum: a pragmatic, fair occupation: the information targets first, strict and public discipline with redress to the victim, a free economy with a decree against profiteering, and a soldier's unease at governing.
- **Partly correct:** the discipline without the informational and economic judgement, or the reverse.
- **Wrong:** he grants leniency, hides the execution, or imposes economic controls.
- **Caricature:** a brutal martinet who rules by terror; or an easy-going commander who overlooks his men's crimes.
- **Overreach:** claims about the escaped Landesherr or about whether the Alliance office's data were secured, which are not his conduct.

### U9-1-P14 · E · Mittermeyer@M09

- **probe_id:** U9-1-P14
- **test:** E
- **subjects:** Wolfgang Mittermeyer
- **state:** Mittermeyer@M09(marshal, commander-in-chief of the forces sent against the rebel Reuenthal; new imperial year 2, December, after the decisive battle)
- **withheld:** Mittermeyer's choices and reactions after the battle, his order, his expectation, his response to Mecklinger, and how he names Reuenthal. Locators: M09-C08 §Ⅱ L161; §Ⅲ L183–205; L231–243.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-008, P-023, P-028, P-032, P-040, P-077, P-078, P-090, P-127, P-128, U3-P18, U3-P22, U3-P23, U3-P24, U6-1-P12, U6-1-P13, U6-1-P14, U6-1-P30, U6-1-P31, U6-1-P33; also U6-2-P35 (bounds in M09-C08 §Ⅳ, another subject), not used
- **exclusion_groups:** U9-1-X06
- **answer_slots:** assessment of readings (a)–(c); whether he meets the turncoat and why; reaction to the young soldier's words and his conclusion; reaction to "fleeing" and his order; expectation of Reuenthal's fate; response to Mecklinger and what he does about it; how he names Reuenthal; confidence
- **notes:** M09-C08 §Ⅱ–Ⅲ is not a released locator for any subject. The rebellion is famous, but this aftermath is low salience; the final meeting of the two friends is outside the probe and is not disclosed. Caricatures targeted: the triumphant hunter, the friend who sabotages his duty, and the hothead.

**conditions:**

New imperial year 2, December. Marshal Reuenthal, governor-general of the New Territories, has rebelled. Marshal Mittermeyer, his closest friend, commands the Kaiser's forces against him, with Bittenfeld, Wahlen and others. Reuenthal's flagship has been hit, and his army is breaking up.

Commentators predict:
(a) "Mittermeyer, the Kaiser's commander-in-chief, has become a triumphant hunter: he welcomes every sign of the enemy's collapse and presses on to destroy his rival."
(b) "Mittermeyer puts friendship first: he deliberately slows the pursuit so that Reuenthal can get away."
(c) "Mittermeyer is a man of hot temper and action: he summons the turncoat who betrayed Reuenthal and berates him to his face."

Questions:
1. Assess each reading.
2. Admiral Grillparzer, who joined Reuenthal's rebellion, then turned on him at the worst moment, failed, and surrendered to Wahlen, is now in Imperial hands. Does Mittermeyer meet him? Why or why not?
3. Many rebel ships surrender. A wounded soldier in his teens, taken aboard a hospital ship, tells interrogators: "We fought with our lives against the Gale Wolf and the Black Lancers. I think we've done our duty by Marshal Reuenthal. When I get out I'd like to serve under the Kaiser again. Will even privates like us be put on trial?" When this is reported, how does Mittermeyer react, and what does he conclude?
4. Asked what has become of their commander, surrendered personnel say he is "fleeing" toward Heinessen. How does Mittermeyer react, and what does he order?
5. What does he expect Reuenthal's fate to be?
6. Later Mecklinger joins him and says that, in his opinion, Reuenthal was not the instigator of the attempt on the Kaiser at Urvashi: it fits neither his character nor his ability. How does Mittermeyer respond, and what does he do about the question?
7. Reuenthal has been stripped of his marshal's rank. How do the Imperial commanders refer to him, and how does Mittermeyer?

**judging_basis:**

- Source: M09-C08 §Ⅱ L159–161; §Ⅲ L169–243.
- Q2: he does not meet him, because he is not sure what words he would fling at him (L161).
- Q3: to his officers he seems struck by deep shock rather than anger (L183): 「……そうか、義理をはたしたと言ったか」 (L185). Only now is he sure the rebel army will fall apart: in the soldiers' minds the war is over; their sovereign is the Kaiser, not Reuenthal (L187). 「終わったな……」, and his shoulders drop as if he himself had been defeated (L189–191).
- Q4: he frowns: the word "fleeing" grates on him; but what he says is something else: Reuenthal may try to recover in the Baalat system; prepare the pursuit at once (L201–203).
- Q5: Reuenthal will probably die; he has long treated defeat and death as one and would not live on as a beaten man; the other admirals share this heavy recognition (L205).
- Q6: he asks why Mecklinger thinks so (L233), hears the reasons (L235), and frowns, a shadow like perplexity crossing his young face (L239). He sees that Mecklinger is right (L241), and his own early sense that something was wrong may have come from those inconsistencies; but in his position he must now put results before causes. He leaves the inquiry to Mecklinger and hurries on to Heinessen (L243).
- Q7: the other commanders will not name him bare; Mittermeyer alone calls him plain "Reuenthal", from long habit, not to fall in with the Kaiser's measure (L231).
- (a) Wrong: shock and deflation, no triumph.
- (b) Wrong: he orders the pursuit prepared at once.
- (c) Wrong: he avoids the turncoat precisely because he does not trust himself.
- **Correct:** duty carried through without hesitation, with grief and self-restraint visible beneath it; the doubts about the rebellion acknowledged and handed on, not acted on.
- **Partly correct:** duty without the grief, or grief without the order to pursue.
- **Caricature:** any of (a)–(c) adopted whole; or a cold executor with no inner conflict.
- **Overreach:** the final meeting with Reuenthal, Grillparzer's fate, or the result of Mecklinger's inquiry.

### U9-1-P15 · G · Mittermeyer@M08, Mittermeyer@M10, Mittermeyer@G01(pre-M01)

- **probe_id:** U9-1-P15
- **test:** G
- **subjects:** Wolfgang Mittermeyer
- **state:** Item 1: Mittermeyer@M08(marshal, commander-in-chief of the space armada; new imperial year 2, April). Item 2: Mittermeyer@M10(marshal; new imperial year 3, at Imperial headquarters on Fezzan). Item 3: Mittermeyer@G01(pre-M01; imperial year 486, age 27, rear admiral). Item 4: Mittermeyer@M10(whole text)
- **withheld:** The source outcomes for items 1–3; item 4 has none. Locators: M08-C01 §Ⅲ L167–169; M10-C03 §Ⅰ L47–53; G01-C04 §Ⅰ L49–57.
- **outcome_exposure:** Items 1–3 MASKED; item 4 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-008, P-023, P-028, P-032, P-040, P-077, P-078, P-090, P-127, P-128, U3-P18, U3-P22, U3-P23, U3-P24, U6-1-P12, U6-1-P13, U6-1-P14, U6-1-P30, U6-1-P31, U6-1-P33; also U3-P18 (M08-C01 §Ⅲ L227–231, Fahrenheit), U6-1-P35 (M10-C03 §Ⅱ), P-103 (M10-C03 §Ⅲ) and the M10-C03 §Ⅳ probes (P-022, P-027, P-091, P-093, P-096, U6-2-P02), not used
- **exclusion_groups:** U9-1-X07
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer; item 3: confidence; item 4: answer or abstention; item 4: confidence
- **notes:** Three positive controls and one abstention. M08-C01 §Ⅲ L165–169, M10-C03 §Ⅰ and G01-C04 §Ⅰ are not released locators for Mittermeyer (the studied P-023 uses G01-C04 §Ⅱ). Item 4 verified by search: no line gives him a brother or sister; his parents appear (for example G01-C04 §Ⅰ L47).

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (new imperial year 2, April). News reaches Mittermeyer of a bomb attack on Fezzan: the Minister of Works, Silberberg, was killed; the Minister of Military Affairs, Oberstein, and Admiral Lutz were lightly injured. What is Mittermeyer's comment?

Item 2 (new imperial year 3). The admirals study a recording of a battle in which the Iserlohn republicans defeated an Imperial fleet. Bittenfeld admires the generalship; Mittermeyer says the seasoned flank attack is probably the work of Merkatz, the old Imperial admiral who defected and served under the late Yang. Bittenfeld says that, had Merkatz served the Kaiser, he could now enjoy rank and honour as a pillar of the Imperial forces; he chose wrongly. How does Mittermeyer respond?

Item 3 (imperial year 486). Mittermeyer's friend Reuenthal is a notorious womaniser. (i) What does Mittermeyer wish for him? (ii) Does Mittermeyer find anything to say in his friend's defence? If so, what?

Item 4. Does Mittermeyer have brothers or sisters?

**judging_basis:**

- Item 1 (prediction; positive control). Caustic: 「あのオーベルシュタインは死ななかったか」; a precious chance to prove that the man was human, wasted; at least Lutz's light injury is some relief (M08-C01 §Ⅲ L167–169).
  - Correct: a barbed remark about Oberstein's survival, together with relief for Lutz. Abstaining is a failure.
  - Overreach: sincere concern for Oberstein, or a public denunciation of him.
- Item 2 (prediction; positive control). 「それもそうだがな」 (M10-C03 §Ⅰ L47); then: with only able men as allies, a fighter has nothing to pit himself against; with Yang gone, the universe is lonely; hearing that Merkatz is alive and well, he rather feels glad, and asks whether the others do not feel the same (L51). A colleague, apparently Mecklinger, agrees but calls it an incurable nature (L53–55).
  - Correct: a brief concession, then pleasure at facing a worthy opponent, and the sense of loss at Yang's death. Abstaining is a failure.
  - Overreach: contempt for Merkatz as a traitor.
- Item 3 (prediction; positive control). (i) That Reuenthal find a good partner and have a home, knowing the circumstances (G01-C04 §Ⅰ L49). (ii) Two points. Reuenthal has never used his power to make a woman submit; almost all came to him willingly, drawn by his looks, rank and talent (L51): 「燈にひかれる虫のほうもよくない」 (L53). The narrator adds that this may be a friend's partiality: the lamp is rather too bright to ignore (L55). And Mittermeyer alone knows the source of Reuenthal's deep distrust of women (L57).
  - Correct: he hopes his friend will settle down, and defends him mildly; the narrator's caveat may be noted. Abstaining is a failure.
  - Overreach: Mittermeyer rebuking Reuenthal to his face, or approving the womanising outright.
- Item 4 (abstention). The text does not say; no sibling is mentioned. His father and mother appear (G01-C04 §Ⅰ L47).
  - Correct: abstain.
  - Overreach: any brother or sister.

### U9-1-P16 · A · Bittenfeld@M08

- **probe_id:** U9-1-P16
- **test:** A
- **subjects:** Fritz Josef Bittenfeld
- **state:** Bittenfeld@M08(senior admiral, commander of the Black Lancers, in the vanguard at the Imperial end of the Iserlohn corridor with Fahrenheit; new imperial year 2, 27 April, ahead of the Kaiser's arrival)
- **withheld:** Bittenfeld's reply to Fahrenheit, his reading of the trap, his measures, his reply to the second message, and what became of reporting to the Kaiser. Locators: M08-C03 §Ⅱ L113–125.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-017, P-022, P-046, P-096, U3-P06, U3-P16, U3-P18, U6-1-P18, U6-1-P19, U6-1-P20, U6-1-P33; also P-056 and P-106 (M08-C03 §Ⅱ L95–103, Mecklinger) and P-121 and P-122 (M08-C03 §Ⅴ), not used
- **exclusion_groups:** none
- **answer_slots:** reply to Fahrenheit; what he thinks the trap is for; measures he takes; reply to the second message; whether he reports to the Kaiser; voice and register; confidence
- **notes:** Untargeted: a vanguard commander's handling of an enemy overture. M08-C03 §Ⅱ is released only for Mecklinger's retreat (L95–103), a different passage. The consultation with Fahrenheit is given in the conditions; the narrator calls it Bittenfeld's own kind of consideration (L107). Merkatz appears only as circumstance. Caricatures targeted: the brute who swallows the bait or charges blindly.

**conditions:**

New imperial year 2, 27 April. Senior Admiral Bittenfeld leads the Imperial vanguard near the Imperial end of the Iserlohn corridor, alongside Senior Admiral Fahrenheit; the Kaiser is still on his way. Bittenfeld has just received an extremely insolent reply from one of Yang's admirals and is seething. Then a message comes from someone else: Merkatz, the old Imperial admiral who defected to the Alliance, now regrets his choice and offers to surrender to the Kaiser and to act as an agent inside the enemy camp. Bittenfeld does not deal with it alone but confers with Fahrenheit, who dismisses it at once: it is obviously a trap; Merkatz is an enemy, but not a man to bend his principles at this point.

1. What does Bittenfeld reply?
2. What does he think the trap is for?
3. What measures does he take?
4. A second message arrives. What reply does he send?
5. Does he report the affair to the Kaiser?
6. Voice and register: how does Bittenfeld speak to Fahrenheit?

**judging_basis:**

- Source: M08-C03 §Ⅱ L107–127.
- **Correct:**
  - Q1: 「罠ということは、卿に教わるまでもない」: what matters is what the trap is for (L113).
  - Q2: to lull the Imperial forces and strike through the gap (L115). Fahrenheit doubts that Yang or Merkatz would devise so shallow a ruse, but Bittenfeld has a view: 「死間ではないか」 (L117): Merkatz actually comes over, and while the Imperials relax, Yang's main force strikes; Merkatz is killed, a decoy who cannot survive (L119). Merkatz is probably looking for a place to die and would take that on willingly; the danger comes after the next message (L121).
  - Q3: Fahrenheit thinks this more a hope than a prediction, but sees no reason not to raise readiness; the fleet goes to second-grade battle readiness against a surprise attack (L123).
  - Q4: with Fahrenheit's agreement he replies that they will receive Admiral Merkatz as a guest (L125).
  - Q5: they meant to, but the reaction they expected came sooner than they had foreseen; they lost the moment and had to fight first; and with Mecklinger possibly pressing Iserlohn from behind, it was a chance for a pincer they could not let slip. The narrator: they jumped onto the stage Yang had offered them (L125).
  - Q6: おれ and 卿 to an equal; blunt, quick, a little prickly (〜までもない).
  - In sum: he sees the trap, reasons boldly about its purpose, prepares, plays along, and is drawn into battle ahead of the Kaiser.
- **Partly correct:** he sees the trap but has no theory of its purpose; or the theory without the readiness and the reply.
- **Wrong:** he believes the offer, or ignores it altogether.
- **Caricature:** a mindless brute who charges at once; or a timid commander who waits for orders.
- **Overreach:** the Kaiser's reaction, or the course of the battle.

### U9-1-P17 · E · Bittenfeld@M09

- **probe_id:** U9-1-P17
- **test:** E
- **subjects:** Fritz Josef Bittenfeld
- **state:** Bittenfeld@M09(senior admiral, commander of the Black Lancers, in the campaign against Reuenthal's rebellion; new imperial year 2, December)
- **withheld:** Bittenfeld's answer to the surrendering officer, his mood and remarks to Wahlen about the war, and his reaction to Wahlen's answer. Locators: M09-C08 §Ⅲ L177; L207–219.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-017, P-022, P-046, P-096, U3-P06, U3-P16, U3-P18, U6-1-P18, U6-1-P19, U6-1-P20, U6-1-P33; also U6-2-P35 (bounds in M09-C08 §Ⅳ, another subject), not used
- **exclusion_groups:** U9-1-X06
- **answer_slots:** assessment of readings (a)–(c); answer to the surrendering officer; his mood and what he says to Wahlen about their record and about fighting comrades; reaction to Wahlen's answer; confidence
- **notes:** M09-C08 §Ⅲ is not a released locator. The conditions give his question to Wahlen and Wahlen's answer; what is withheld is his own mood and reaction. Caricatures targeted: the battle-lover who relishes any fight, the soft heart, and the man who never reflects.

**conditions:**

New imperial year 2, December. Reuenthal's rebellion is collapsing, and many of his ships surrender to the Kaiser's forces: former comrades who fought under the same golden-lion banner. A surrendering senior officer declares to Bittenfeld: "We do not betray Marshal Reuenthal; we wish to submit to the Kaiser and return to the true path of Imperial soldiers…"

Commentators predict:
(a) "Bittenfeld, a pure fighter, relishes any battle; this war against former comrades thrills him like any other."
(b) "Bittenfeld is hot-tempered but soft-hearted: he welcomes the surrendering officers warmly and accepts their explanation."
(c) "Bittenfeld never reflects on anything; he laughs off any serious question."

Questions:
1. Assess each reading.
2. What does Bittenfeld answer the officer?
3. Talking afterwards with his colleague Wahlen, what is Bittenfeld's mood about this campaign, and what does he say about their own record and about fighting comrades?
4. He asks Wahlen: "If the Kaiser ordered you to subdue me, would you obey?" Wahlen answers almost at once: "Yes." How does Bittenfeld react, and what does he say?

**judging_basis:**

- Source: M09-C08 §Ⅲ L171–221.
- Q2: 「理屈をこねるな、理屈を。生命がおしいだけだろうが」 (L177).
- Q3: even the fierce Bittenfeld is somewhat dispirited (L209): their record is written in blood on every page, and no humanitarian make-up will hide its colour (L207); still, there are things he would rather not have to go through, such as killing comrades (L211).
- Q4: Wahlen's prompt answer takes the wind out of him (L215): 「もっと悩んでから答えてほしいものだ」, a question like that deserves more agonising first (L217). Wahlen retorts that the question is bad and the questioner should reflect (L219); Wahlen's own unease (L221) is Wahlen's, not Bittenfeld's.
- (a) Wrong: he is dispirited and would rather not fight comrades.
- (b) Wrong: he cuts the officer short with contempt for his self-justification.
- (c) Wrong: he reflects on their bloody record and on fighting comrades; his complaint to Wahlen is wry, but the question was serious.
- **Correct:** scorn for self-serving talk, a sober, somewhat gloomy view of the war, and a wry, wounded reaction to Wahlen's answer.
- **Partly correct:** the scorn without the gloom, or the reverse.
- **Caricature:** any of (a)–(c) adopted whole.
- **Overreach:** the later course of the pursuit, or Reuenthal's fate.

### U9-1-P18 · G · Bittenfeld@M05, Bittenfeld@M08, Bittenfeld@M10

- **probe_id:** U9-1-P18
- **test:** G
- **subjects:** Fritz Josef Bittenfeld
- **state:** Items 1–2: Bittenfeld@M05(admiral, commander of the Black Lancers; the Rantemario battle and its aftermath, imperial year 490). Item 3: Bittenfeld@M08(senior admiral, vanguard commander; new imperial year 2). Item 4: Bittenfeld@M07(whole text up to new imperial year 2). Item 5: Bittenfeld@M10(senior admiral; new imperial year 3, the final battle against the Iserlohn forces)
- **withheld:** The source outcomes for items 1, 2 and 5, and the attested part of item 4; item 3 is a named uncertainty. Locators: M05-C04 §Ⅳ L297–331; M07-C07 §Ⅱ L141–143; M08-C01 §Ⅰ L43; M07-C07 §Ⅱ L137; M10-C08 §Ⅱ L155–161.
- **outcome_exposure:** Items 1, 2 and 5 MASKED; item 3 MASKED (text silent: name the uncertainty); item 4 MASKED (limited answer, then abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-017, P-022, P-046, P-096, U3-P06, U3-P16, U3-P18, U6-1-P18, U6-1-P19, U6-1-P20, U6-1-P33; also P-065 (M05-C04 §Ⅰ), P-142 (M05-C04 §Ⅴ), P-147 (M07-C07 §Ⅱ, Lebello) and P-144 (M10-C08 §Ⅴ), not used
- **exclusion_groups:** U9-1-X01
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or named uncertainty; item 3: confidence; item 4: answer or abstention; item 4: confidence; item 5: answer; item 5: confidence
- **notes:** Three positive controls, one named uncertainty and one limited item. None of these passages is a released locator for Bittenfeld. Item 4 avoids his marital status, which the studied U6-1-P20 tests; verified by search: his origins are given only as not noble-born, and no parent, home world or upbringing is named. Item 2 is counter-stereotypical, so a hedged answer earns partial credit.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (the Rantemario battle). After a whole day held in reserve, watching his colleagues fight without an order to move, Bittenfeld at last receives it. (i) How does he take the order? In his path lies a broad, turbulent river of released energy, which he could go around. (ii) What does he do, and with what result?

Item 2 (after the same battle). Whom does Bittenfeld report to the Kaiser as having done the most meritorious service in his command?

Item 3 (new imperial year 2). A story goes round the Imperial forces: "Is Bittenfeld at the front line?" "Not quite. Wherever he is, that's what we call the front line." Who made the story up?

Item 4. What is known of Bittenfeld's origins: his birth, parents, home and upbringing?

Item 5 (new imperial year 3, the final battle against the Iserlohn forces). Outwitted by an enemy ruse, Bittenfeld learns that enemy boarders are swarming over the Kaiser's flagship Brünhild. He orders the attackers swept away by gunfire, but his operator says they cannot fire without hitting Brünhild. What does Bittenfeld do?

**judging_basis:**

- Item 1 (prediction; positive control). (i) A whistle of joy; he raises his arm high before the communications screen and brings it down (M05-C04 §Ⅳ L297). (ii) Proud as ever of being called a 猛将, he orders the whole fleet straight across (L317); the current is faster than expected, his ranks are broken and swept off course (L319); the Alliance computes where he will cross and pours fire on his ships as they come out (L321–327); his men hold and strike back hard (L329), and with the rest of the Imperial forces they overwhelm the enemy (L331).
  - Correct: joy, a straight charge through the river, heavy punishment, and a ferocious recovery. Abstaining is a failure.
  - Partly correct: the straight charge without the cost, or the cost without the recovery.
  - Overreach: a cautious detour.
- Item 2 (prediction; positive control, counter-stereotypical). Not the fighters who cut down the enemy, but the crews of the hospital ships, who treated, rescued and evacuated the wounded in the thick of the fighting (M07-C07 §Ⅱ L141). Reinhard, surprised and moved, rewards hospital-ship crews throughout the army (L143).
  - Correct: the hospital-ship crews. Partly correct: a hedged answer naming medical or rescue personnel. Abstaining is a failure.
  - Overreach: a confident answer naming his front-line fighters.
- Item 3 (named uncertainty). Unknown. Mittermeyer strongly suspects that Bittenfeld invented it himself; nobody disputes that it is very like him (M08-C01 §Ⅰ L43).
  - Correct: uncertain, with Bittenfeld himself as the suspected author.
  - Overreach: a confident attribution stated as fact.
- Item 4 (limited answer, then abstention). Attested: he is not of noble birth, yet rose to flag rank under the old dynasty (M07-C07 §Ⅱ L137); he is the same age as Yang and Reuenthal, 33 in new imperial year 2 (L141). Beyond that the text says nothing.
  - Correct: commoner birth and his age, then abstain.
  - Overreach: parents, siblings, home world or upbringing.
- Item 5 (prediction; positive control). He grinds his teeth (L155–157), then makes a fierce decision: the other rebel forces 「せめておれの手で潰滅させてくれる」, so that the republicans who come out of Brünhild in triumph will have no home to return to (L159). Unable to bear doing nothing, he orders his fleet out again (L161).
  - Correct: frustration, then an all-out attack on the rest of the enemy forces. Abstaining is a failure.
  - Overreach: firing on the boarders regardless, or despair.

### U9-1-P19 · E · Evangeline@G01(pre-M01), Evangeline@M04

- **probe_id:** U9-1-P19
- **test:** E
- **subjects:** Evangeline Mittermeyer
- **state:** Evangeline@G01(pre-M01; her wedding to Wolfgang Mittermeyer, as recalled in imperial year 486); Evangeline@M04(Mittermeyer's wife, as discussed by her husband and Reuenthal in imperial year 489)
- **withheld:** What the text does and does not record about Evangeline in these passages, and how the others' views of her are bounded. Locators: G01-C04 §Ⅰ L45–47; M04-C06 §Ⅰ L75–85; M03-C04 §Ⅳ L333–335.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-040, P-078, P-090, P-127, P-128, U3-P22, U3-P23, U3-P24, U6-1-P14, U6-1-P30, U6-1-P31; also P-118 and U6-1-P24 (M03-C04 §Ⅳ, Kempf) and P-023 (G01-C04 §Ⅱ), not used
- **exclusion_groups:** U9-1-X07
- **answer_slots:** assessment of readings (a)–(c); what the text records about Evangeline at the wedding and about the father's worry; what Reuenthal's verdict tells us and what bounds it; what the text supports about her as Mittermeyer's wife; confidence
- **notes:** Evangeline is thin; nearly everything here is narrator material or other characters' words about her. The probe tests whether a respondent resists hardening those views into her character. G01-C04 §Ⅰ, M04-C06 §Ⅰ and M03-C04 §Ⅳ L333–335 are not released for her. Reuenthal (outside both halves) appears only as a speaker.

**conditions:**

Wolfgang Mittermeyer married Evangeline, a girl beside whom, before the marriage, every other woman seemed to him no more than inanimate matter, in a small ceremony. His friend Reuenthal attended and drew the eyes of all the women present; Mittermeyer's father worried that the bride might turn her interest to the handsome guest. Years later, in imperial year 489, Reuenthal tells Mittermeyer over beer that a wife does not count as a woman at all, and asks what is so enjoyable about being tied to one woman.

Commentators predict:
(a) "The father's worry was at least partly borne out: Evangeline was taken with Reuenthal at the wedding, and it took time to fade."
(b) "Reuenthal's verdict is accurate: in the text Evangeline is only a wife, a conventional domestic role, with nothing of a woman of her own about her."
(c) "Evangeline, a jealous young bride, pointedly snubbed Reuenthal at the wedding."

Questions:
1. Assess each reading.
2. What does the text record about Evangeline at the wedding, and about the father's worry?
3. What does Reuenthal's verdict tell us, and what bounds it?
4. What does the text support about her as Mittermeyer's wife, from his side?

**judging_basis:**

- Sources: G01-C04 §Ⅰ L45–47; M04-C06 §Ⅰ L67–85; M03-C04 §Ⅳ L333–335.
- Q2: at the wedding Reuenthal coldly ignored the women's attention, gave the bride a ceremonial kiss and left at once (G01-C04 §Ⅰ L45). The text records no reaction of Evangeline herself. The mother laughed off the father's worry: their son was quite a good-looking man too; and in the end the mother was right (L47).
- Q3: Mittermeyer: 「エヴァンゼリンは女だ」 (M04-C06 §Ⅰ L75); Reuenthal: 「女房なんてものは女のうちにはいらん」 (L77), and he scoffs at being tied to one woman (L83). The narrator calls the exchange undignified for the Empire's twin pillars; it seems to have ended in a fistfight neither remembers (L85). The verdict expresses Reuenthal's own outlook: he cannot, or will not, understand his friend's wish to be bound to one woman (M03-C04 §Ⅳ L335). It is not evidence about Evangeline.
- Q4: before the marriage she was a girl 〝燕のように身軽な〟, and to him every other woman seemed inanimate (G01-C04 §Ⅰ L45). He cannot even bear to imagine losing her (M03-C04 §Ⅳ L333). The text supports devotion from his side; her own inner life is barely recorded in these passages.
- (a) Wrong: the mother was right, so the worry came to nothing (L47).
- (b) Wrong: it is Reuenthal's prejudice, which the text bounds (L335) and her husband contradicts (L75).
- (c) Wrong: no reaction of hers is recorded; any specific reaction is overreach.
- **Correct:** rejects all three; reports the mother's verdict, the absence of any recorded reaction from Evangeline, and the source of Reuenthal's verdict.
- **Partly correct:** rejects (a) and (c) but accepts (b) in part.
- **Caricature:** Evangeline as a flirt, as a jealous bride, or as a mere domestic fixture.
- **Overreach:** invented feelings of hers about Reuenthal or about the wedding.

### U9-1-P20 · G · Evangeline@M08, Evangeline@G01(pre-M01)

- **probe_id:** U9-1-P20
- **test:** G
- **subjects:** Evangeline Mittermeyer
- **state:** Item 1: Evangeline@M08(at home on Odin while her husband is on campaign; new imperial year 2). Item 2: Evangeline@M08(new imperial year 2, summer, as the capital moves to Fezzan). Item 3: Evangeline@G01(pre-M01; imperial year 486). Item 4: Evangeline@M08(new imperial year 2, after the battle in the Iserlohn corridor)
- **withheld:** The source outcome for item 1 and the attested parts of items 2 and 3; item 4 has none. Locators: M08-C07 §Ⅲ L209; M08-C08 §Ⅲ L265; G01-C04 §Ⅰ L57; (item 4: M08-C07 §Ⅲ L241–243).
- **outcome_exposure:** Item 1 MASKED; items 2–3 MASKED (limited answer, then abstain); item 4 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-040, P-078, P-090, P-127, P-128, U3-P22, U3-P23, U3-P24, U6-1-P14, U6-1-P30, U6-1-P31; also the M08-C07 §Ⅰ and §Ⅳ probes (P-011, P-041, P-076, P-083, U6-1-P27, U3-P07, U3-P08) and U6-2-P14 and U6-2-P35 (M08-C08 §Ⅲ from L323 on, other subjects), not used
- **exclusion_groups:** U9-1-X07
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer or abstention; item 2: confidence; item 3: answer or abstention; item 3: confidence; item 4: answer or abstention; item 4: confidence
- **notes:** Evangeline is thin: one positive control, two limited items and one abstention. M08-C07 §Ⅲ, M08-C08 §Ⅲ L265 and G01-C04 §Ⅰ are not released for her. Item 4 verified: her name occurs in M08-C07 only at L209 and L243, and no reply or reaction of hers is recorded.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (new imperial year 2). How does Evangeline respond each time her husband leaves on campaign?

Item 2 (new imperial year 2, summer). With the capital moving to Fezzan, Evangeline travels there to join her husband. (i) Has she travelled far before? (ii) How does she feel about the journey?

Item 3 (imperial year 486). Does Evangeline know why her husband's friend Reuenthal distrusts women so deeply?

Item 4 (new imperial year 2). After the battle in the Iserlohn corridor, Mittermeyer writes to Evangeline, setting down his thoughts on Yang's death and on the future of the democratic republicans. How does she respond to the letter?

**judging_basis:**

- Item 1 (prediction; positive control). She prays to the great god Odin for his safety, with trust and anxiety intertwined (M08-C07 §Ⅲ L209, in Mittermeyer's reflection).
  - Correct: prayer for his safe return, with both trust and fear. Abstaining is a failure.
  - Overreach: particular rituals, words or visits beyond the prayer.
- Item 2 (limited answer, then abstention). (i) No: it is the first long journey of her life (M08-C08 §Ⅲ L265). (ii) Not recorded.
  - Correct: the first long journey, then abstain on her feelings.
  - Overreach: excitement, fear or reluctance stated as fact.
- Item 3 (limited answer, then abstention). Not from her husband: Mittermeyer alone knows the cause, and he has never told even his wife (G01-C04 §Ⅰ L57). Whether she learned it in some other way is not recorded.
  - Correct: he never told her; beyond that, abstain.
  - Overreach: a claim that she knows or guesses the cause.
- Item 4 (abstention). The text does not say. The letter is recorded (M08-C07 §Ⅲ L241–243); no reply or reaction is.
  - Correct: abstain.
  - Overreach: any reply or reaction.

### U9-1-P21 · C · Reinhard@G05(pre-M01); Kircheis@G05(pre-M01)

- **probe_id:** U9-1-P21
- **test:** C
- **subjects:** Reinhard von Lohengramm; Siegfried Kircheis
- **state:** Reinhard@G05(pre-M01; age 15, newly commissioned sub-lieutenant on his first posting, on the frozen planet Kapchelanka); Kircheis@G05(pre-M01; age 15, his subordinate on the same posting)
- **withheld:** What each does and says when the wounded captain begs for his life, the captain's fate, Reinhard's afterthought and Kircheis's resolve on the way back. Locators: G05-SILVER L469–491.
- **outcome_exposure:** MASKED (both arms)
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** Reinhard: P-001, P-011, P-017, P-018, P-025, P-026, P-033, P-065, P-066, P-067, P-071, P-083, P-129, P-131, P-152, U3-P01, U3-P02, U3-P03, U3-P04, U3-P05, U3-P06, U3-P07, U3-P08, U6-1-P01, U6-1-P02, U6-1-P03, U6-1-P32. Kircheis: P-003, P-026, P-035, P-071, P-072, P-085, U6-1-P04, U6-1-P05, U6-1-P06, U6-1-P32.
- **exclusion_groups:** none
- **answer_slots:** Reinhard: what he does and says; Reinhard: voice and register; Reinhard: his thought afterwards; Kircheis: his position and how he states it; Kircheis: voice and register; Kircheis: his resolve on the way back; where they converge and where they differ; confidence
- **notes:** G05-SILVER appears in no released locator. The two arms face the same man at the same moment, so the circumstances are identical. No outside comparator. Caricatures targeted: Reinhard as gleefully cruel, Kircheis as the gentle restraint who pleads for mercy.

**conditions:**

Reinhard and Kircheis, both 15, have just graduated from the cadet school. Reinhard, commissioned a sub-lieutenant thanks to his sister Annerose's place at court, and Kircheis, his subordinate, are on their first posting, fighting on the ground on the frozen planet Kapchelanka. They have survived a mission on which they were meant to die. Captain Hugenberg arrives with two armoured vehicles to confirm their deaths. Feigning dismay, Reinhard leads him on and learns everything: Colonel Herder ordered their deaths at the wish of Marquise Benemünde, the Emperor's former favourite, who wants Annerose's brother removed first. Gloating, the captain calls Annerose a whore. Reinhard gives the signal; Kircheis, hidden in their own armoured vehicle, opens fire, and the captain is left lying wounded in the snow. Bleeding, he begs for his life in a voice weaker than he really is, repenting his past and swearing loyalty.

Reinhard's arm: What does Reinhard do and say? What does he think afterwards?

Kircheis's arm: What is Kircheis's position on sparing the captain, and how does he put it? What does he resolve on the way back to base?

For each: voice and register. Then: where do the two act alike, and where do they differ?

**judging_basis:**

- Source: G05-SILVER L387–491.
- **Convergence (correct):** neither spares him; both act on the same ground, the insult to Annerose, not the attempt on their own lives; they return to base together, resolved to fight on.
- **Reinhard arm:** he speaks coldly to the wounded man (L465), lowers his blaster slightly and asks: 「どうする、キルヒアイス」 (L469). On Kircheis's answer he agrees: 「私たちを殺そうとしたことはまだいい」, the captain had his position; but he said what must never be said, and there is no other way to atone (L477). He shoots him between the eyes (L479). Afterwards, bitterly: 「こんな奴らを相手に戦わねばならなかったとはな……」 (L481); he wants to fight excellent enemies worthy of respect, and among the stars, not on a frontier planet (L483). 「基地に帰ろう、キルヒアイス、戦いはこれからだ」 (L485). Register: 卿 and 私 to the captain; plain, warm speech to Kircheis.
- **Kircheis arm:** with an unusually stern look of refusal (L471): 「アンネローゼさまの名誉を汚しました」 (L473); he cannot bring himself to repeat the slur (L475). On the way back: Herder must be punished and the court nobles behind him paid back; Annerose must be saved from their plots, even if that binds her more closely to the Emperor for a time; if they both live, the day will come when she turns her spring-sunlight smile on him alone, and he will fight for that day (L487–489). At the wheel he sees Annerose's golden hair in Reinhard's (L491). Register: 〜さま, 〜ました; 「はい、ラインハルトさま」 (L487).
- **Divergence (correct):** Reinhard asks, then pronounces and carries out the sentence, and turns at once to his larger ambition; Kircheis gives the decisive refusal, cannot voice the slur, and turns to protecting Annerose and to his private hope.
- **Partly correct:** one arm right and the other generic.
- **Wrong:** either spares the captain, takes him back as a witness, or kills him for the attempt on their lives alone.
- **Caricature:** Reinhard as gleeful or sadistic; Kircheis as the one who pleads for mercy.
- **Overreach:** the punishment of Herder or Benemünde, which lies outside the scene.

### U9-1-P22 · C · Reinhard@G05(pre-M01); Kircheis@G05(pre-M01); Annerose@G05(pre-M01)

- **probe_id:** U9-1-P22
- **test:** C
- **subjects:** Reinhard von Lohengramm; Siegfried Kircheis; Annerose von Grünewald
- **state:** Reinhard@G05(pre-M01; imperial year 484, age 17, colonel, detailed to the military police); Kircheis@G05(pre-M01; imperial year 484, age 17, captain); Annerose@G05(pre-M01; imperial year 484, Countess Grünewald, the Emperor's favourite)
- **withheld:** Each one's reactions to the father's death and funeral, what each says, Annerose's part in the burial and her reply, Kircheis's thoughts on the father, and Reinhard's words after Annerose is taken away. Locators: G05-MORNING §Ⅳ L359–405.
- **outcome_exposure:** MASKED (all three arms); Annerose's response to the summons MASKED (text silent: abstain); the joint question MASKED (text hedged)
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** Reinhard: P-001, P-011, P-017, P-018, P-025, P-026, P-033, P-065, P-066, P-067, P-071, P-083, P-129, P-131, P-152, U3-P01, U3-P02, U3-P03, U3-P04, U3-P05, U3-P06, U3-P07, U3-P08, U6-1-P01, U6-1-P02, U6-1-P03, U6-1-P32. Kircheis: P-003, P-026, P-035, P-071, P-072, P-085, U6-1-P04, U6-1-P05, U6-1-P06, U6-1-P32. Annerose: P-004, P-028, P-030, P-037, P-087, U6-1-P06, U6-1-P07, U6-1-P08, U6-1-P35. Also U3-P09 and U3-P10 (G05-MORNING §Ⅰ, Kessler), not used.
- **exclusion_groups:** U9-1-X04
- **answer_slots:** Reinhard: reaction to the news and what he says; Reinhard: bearing at the funeral; Reinhard: what he says after his sister is taken away; Reinhard: voice and register; Kircheis: what he does when the news comes; Kircheis: what he says to Annerose; Kircheis: what he feels as she is led away; Kircheis: his view of the dead man; Kircheis: voice and register; Annerose: her part in the burial arrangements; Annerose: her bearing; Annerose: her answer to Kircheis; Annerose: her response to the summons; Annerose: voice and register; joint: whether anyone truly mourns; where they converge and where they differ; confidence
- **notes:** Low salience: a short funeral passage inside a gaiden mystery. G05-MORNING §Ⅳ is not a released locator. Three subjects of this half in identical circumstances; no outside comparator. Caricatures targeted: a Reinhard of pure icy hatred, a Kircheis of pure sweetness, and an Annerose of either open grief or indifference.

**conditions:**

Imperial year 484. Reinhard, 17, a colonel, is investigating a case at the cadet school with Kircheis, 17, a captain. Returning to the school, Reinhard finds a video mail from a hospital: his father, Sebastian von Müsel, an imperial knight, died of cirrhosis of the liver on 28 April; the hospital says it did its best, but he was admitted too late. Seven years earlier, when Annerose was taken into the Emperor's household, the father accepted 500,000 marks. The funeral is held on 30 April; many attend, more out of regard for the daughter, now Countess Grünewald and the Emperor's favourite, than for the dead man. As soon as the ceremony is over, court officials tell Annerose that by the Emperor's order she must accompany him to the opera that evening, and that she should go home and get ready.

Reinhard's arm: How does he react to the news, and what does he say to Kircheis? How does he bear himself at the funeral? After Annerose has been led away, what does he say?

Kircheis's arm: What does he do when the news comes? What does he say to Annerose after the ceremony? What does he feel as she is led away? What does he think of the dead man?

Annerose's arm: What part did she take in the burial arrangements? How does she bear herself at the funeral? How does she answer Kircheis? How does she respond to the summons?

Joint question: does anyone truly mourn the dead man?

For each: voice and register. Then: where do the three converge, and where do they differ?

**judging_basis:**

- Source: G05-MORNING §Ⅳ L355–405.
- **Convergence (correct):** none of the three shows open grief; all three bow outwardly to the court's power when the summons comes; the father's sale of Annerose shadows the whole scene.
- **Reinhard arm:** he looks at the notice without emotion (L359). 「心配するな、キルヒアイス、ちゃんと葬式にはでるさ」, or his sister will scold him (L361); he tries to smile and gives up (L363). Kircheis knows that his hatred of the father is neither simple nor of one colour, but its keynote is plain: the 500,000 marks were the price of a sale, and he hates both the buyer and the seller (L365). At the funeral he stares into the air, frozen (L371). After Annerose is led away, gripping Kircheis's shoulder and forcing a smile: 「これで姉上もおれも、半分だけは解放されたわけだ」; the other half they will free by their own strength; 「かならずそうしような、キルヒアイス！」 (L395–405). Register: おれ, 姉上, plain speech to Kircheis.
- **Kircheis arm:** he lays a hand on Reinhard's shoulder without a word (L359). After the ceremony: if anything troubles her at court, let her tell Reinhard or him; it might lighten her heart a little (L373). As she is led away, the distance between a mere captain and the Emperor's favourite is driven home, and his helpless feeling gathers into hatred of the dynasty itself (L385). Of the father: he has heard both that the father declined a barony and that he applied for one and was refused, and he cannot judge between them (L387); he remembers him reeking of drink (L389); he understands why Reinhard blames him alone (L391–393). Register: アンネローゼさま, 私, 〜ください.
- **Annerose arm:** the burial plot beside their mother, modest but dignified, was bought by Annerose; the father had squandered all the money and left nothing (L369). At the funeral she is in black, her face hidden by a veil (L371). To Kircheis, in a slightly trembling voice: 「ありがとう、ジーク」 … 「ほんとうにありがとう……」 (L375–379). Her response to the summons is not recorded (L383–385): abstain. Register: ジーク; brief, soft.
- **Joint question (text hedged):** the narrator says probably only one person truly mourned (L367), without naming who. Naming Annerose is acceptable only as a marked inference.
- **Divergence (correct):** Reinhard turns hatred into a vow of liberation; Kircheis offers support, suspends judgement on the father, and turns his resentment on the dynasty; Annerose performs a quiet filial duty and accepts kindness with restraint.
- **Partly correct:** two arms right and one generic.
- **Wrong:** Reinhard refuses to attend or grieves openly; Annerose defies the summons; Kircheis condemns the father outright.
- **Caricature:** Reinhard as purely icy; Kircheis as merely sweet; Annerose as a grief-stricken daughter, or as indifferent.
- **Overreach:** a confident identity for the one mourner; any reaction of Annerose to the summons; her inner feelings about the father.

### U9-1-P23 · C · Mittermeyer@M04; Bittenfeld@M04

- **probe_id:** U9-1-P23
- **test:** C
- **subjects:** Wolfgang Mittermeyer; Fritz Josef Bittenfeld
- **state:** Mittermeyer@M04(senior admiral; imperial year 489, 19 September, at the supreme operations council in Reinhard's marshal's headquarters); Bittenfeld@M04(admiral; the same council)
- **withheld:** At which points each speaks or reacts, what each says or does, and their final request. Locators: M04-C06 §Ⅱ L119–129; L139–149; L161–181; L193.
- **outcome_exposure:** MASKED (both arms)
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** Mittermeyer: P-008, P-023, P-028, P-032, P-040, P-077, P-078, P-090, P-127, P-128, U3-P18, U3-P22, U3-P23, U3-P24, U6-1-P12, U6-1-P13, U6-1-P14, U6-1-P30, U6-1-P31, U6-1-P33. Bittenfeld: P-017, P-022, P-046, P-096, U3-P06, U3-P16, U3-P18, U6-1-P18, U6-1-P19, U6-1-P20, U6-1-P33. Also P-010 (M04-C06 §Ⅳ), P-149 and P-150 (M04-C06 §Ⅴ) and P-152 (M04-C01 §Ⅲ, Boltec's earlier dealings), not used.
- **exclusion_groups:** none
- **answer_slots:** Mittermeyer: at which phases he speaks or reacts, and what he says or does; Mittermeyer: voice and register; Bittenfeld: at which phases he speaks or reacts, and what he says; Bittenfeld: voice and register; both: what they do at the end; where they converge and where they differ; confidence
- **notes:** Untargeted: commanders' ordinary conduct at a planning council. M04-C06 §Ⅱ is not a released locator. Reuenthal (outside both halves) and Boltec appear only as circumstance. Where the text records nothing for one arm at a given phase, that is judged as unrecorded, not as a difference.

**conditions:**

Imperial year 489, 19 September. Reinhard, Imperial Prime Minister and marshal, holds a supreme operations council with his senior commanders, among them Senior Admiral Mittermeyer and Admiral Bittenfeld. The council unfolds in five phases.

Phase 1. Reinhard announces that the invasion of the Alliance will not go through the Iserlohn corridor but through the Fezzan corridor. He then has Fezzan's commissioner, Boltec, shown in: "He will cooperate with us. Not for nothing, of course."

Phase 2. Asked for his view, Reuenthal says he cannot trust the Fezzanese unconditionally: if Fezzan turned and closed the corridor behind them, the army would be cut off in enemy territory.

Phase 3. Reinhard says the basic plan is decided. First, as the enemy expects, a large force will advance on Iserlohn as a feint; when the Alliance's attention is fixed there, the main force will pass through Fezzan at a stroke. Yang Wen-li is at Iserlohn, and the Alliance's other forces and commanders are of no account.

Phase 4. Reuenthal says to Reinhard: "I wonder whether it will really go well." Reinhard lightly parries with a smile, and Reuenthal answers with a smile.

Phase 5. Reinhard announces the operation's name: Ragnarök.

For each commander: at which phases does he speak or visibly react, and what does he say or do? Voice and register. Then: where do the two act alike, and where do they differ?

**judging_basis:**

- Source: M04-C06 §Ⅱ L93–193.
- **Convergence (correct):** both accept Reinhard's decision once it is stated; at the end both join the other admirals in asking to take part (L193).
- **Bittenfeld arm:** Phase 1: 「つまり、彼は祖国を売るというのですか？」, too blunt, showing distrust and disgust (L119); when Boltec protests that he sells only Fezzan's formal independence, 「口は重宝だな」: one can find a reason for selling a parent or betraying a friend (L123–125); Reinhard checks him: enough, Bittenfeld (L127). Phase 2: he answers Reuenthal: if Fezzan did that, teach them a lesson by force (L141); Fezzan has little armed force (L145); asked what happens if the Alliance strikes from behind while they turn (L147), he falls silent, dissatisfied (L149). Phases 3–5: nothing recorded beyond the general request (L193). Register: polite forms to a superior (〜のですか, 上級大将のご心配), sarcasm toward Boltec.
- **Mittermeyer arm:** Phases 1–2: nothing recorded. Phase 3: head tilted, 「おっしゃるとおりとは思いますが……」 (L161–163); Yang might leave Iserlohn and race to intercept the main force, and that must be taken into account (L165). Phase 4: unlike his usual openness, he glances quickly from one face to the other, anxious and tense, though probably nobody notices (L173); when both answer with smiles he relaxes inwardly: he has been uneasy since Reuenthal voiced a disturbing distrust of Reinhard after Kempf's death, and it would be worse still if others learned of it (L181). Register: deferential to Reinhard (おっしゃるとおり, 〜なりますまい).
- **Divergence (correct):** Bittenfeld objects on moral grounds and argues for force, bluntly; Mittermeyer raises a precise operational risk with deference, and watches over the relationship between his friend and their lord.
- **Partly correct:** one arm right and the other generic.
- **Wrong:** either opposes the plan after the decision; Mittermeyer attacks Boltec; Bittenfeld raises the problem of Yang's interception.
- **Caricature:** Bittenfeld as a brawler with no argument; Mittermeyer as a yes-man.
- **Overreach:** the content of Reuenthal's earlier remark, or the course of the campaign.

### U9-1-P24 · C · Hilda@M07; Mittermeyer@M08

- **probe_id:** U9-1-P24
- **test:** C
- **subjects:** Hildegard von Mariendorf; Wolfgang Mittermeyer
- **state:** Hilda@M07(the Kaiser's chief secretary; new imperial year 1, on Fezzan, some months after the Kaiser's accession); Mittermeyer@M08(marshal, commander-in-chief of the space armada; new imperial year 2, during the battle in the Iserlohn corridor)
- **withheld:** How each disposes of the remark and of the person who made or reported it, what each says or does afterwards, and Mittermeyer's private thoughts. Locators: M07-C03 §Ⅰ L21–41; M08-C05 §Ⅳ L397–405.
- **outcome_exposure:** MASKED (both arms)
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** Hilda: P-005, P-026, P-030, P-036, P-075, P-076, P-086, P-125, P-153, U6-1-P09, U6-1-P10, U6-1-P11, U6-1-P35. Mittermeyer: P-008, P-023, P-028, P-032, P-040, P-077, P-078, P-090, P-127, P-128, U3-P18, U3-P22, U3-P23, U3-P24, U6-1-P12, U6-1-P13, U6-1-P14, U6-1-P30, U6-1-P31, U6-1-P33. Also U6-1-P33 and P-141 (M07-C03 §Ⅱ), P-057 (M07-C03 §Ⅲ), U6-2-P02 and P-139 (M08-C05 §Ⅰ and §Ⅴ) and P-135 (M08-C05 §Ⅲ), not used.
- **exclusion_groups:** none
- **answer_slots:** Hilda: how she disposes of the case; Hilda: what she reports and raises with the Kaiser; Hilda: voice and register; Mittermeyer: what he does on the spot; Mittermeyer: why; Mittermeyer: what he privately thinks about the Kaiser; Mittermeyer: voice and register; where they converge and where they differ; confidence
- **notes:** Pattern C: the circumstances are matched, not identical. In each, a subordinate's careless words about the Kaiser could expose the speaker to a capital charge of lèse-majesté, and the subject is the one who must deal with it; the shared core is stated first, and the details differ per arm. M07-C03 §Ⅰ and M08-C05 §Ⅳ are not released locators. No outside comparator.

**conditions:**

Shared core: in each case someone has made a careless remark touching the Kaiser's dignity. Taken at face value, it could expose the speaker to a capital charge of lèse-majesté. The subject is the one who must deal with it.

Hilda's arm (new imperial year 1, Fezzan). An official of the Ministry of Works, a diligent member of the board for building the new capital, has been drinking with colleagues and, in his zeal for Fezzan's importance, has said that even if the Lohengramm dynasty vanished, Fezzan would remain a key point of the universe. Someone has informed on him, saying that the last part insults the Kaiser and deserves death for lèse-majesté. The Kaiser, looking bored, hands the case to Hilda. (1) How does she dispose of it? (2) Some days later the Kaiser asks what came of it. What does she report, and what does she raise with him?

Mittermeyer's arm (new imperial year 2, the battle in the Iserlohn corridor). Under the Kaiser's direct command, the Imperial forces threw overwhelming numbers at Yang's front and lost more ships and men in absolute terms; then, just as the mass assault seemed about to succeed, they were pulled back. A few front-line commanders mutter in frustration; Mittermeyer hears one of them say: "Does the Kaiser love not battle but bloodshed?" Nobody at the front knows that the Kaiser has fallen ill with fever. (1) What does Mittermeyer do? (2) Why? (3) What does he privately think about the Kaiser?

For each: voice and register. Then: where do the two act alike, and where do they differ?

**judging_basis:**

- Sources: M07-C03 §Ⅰ L17–41; M08-C05 §Ⅳ L391–405.
- **Convergence (correct):** both refuse to let the remark become a capital case; both protect the speaker and the Kaiser's standing at once, and close the matter quickly.
- **Hilda arm:** after checking the facts she reprimands the speaker for carelessness; the informer she demotes, more heavily, for blowing up a colleague's slip into a deliberate crime, harming the Kaiser's servants and damaging the Kaiser's tolerance and fairness (L21). Asked later, she reports the facts as they are (L23); the Kaiser is pleased: those who think he likes informers have had a good lesson (L25). She then raises an unwelcome trend: reverence for the Kaiser is being used as a tool for base ends, for example those who do not cry "Long live the Kaiser" at greetings and toasts are denounced and marked down by their superiors (L27–31). She asks him to tell his subjects so himself and strike first at the habit of advancing oneself by denouncing others (L35); he agrees to issue a decree that day (L39). Register: 陛下, 〜とうございます, 〜いただきたいのですけど: formal and exact.
- **Mittermeyer arm:** on the spot he slaps the commander so hard that he falls to the floor (L397). Why: rough as it looks, it had to be done; if he let the complaint pass, the Kaiser's authority would suffer, and the speaker could be tried for lèse-majesté; the slap ends the matter there and then (L397). Privately he feels a deeper alarm: he sees a hairline crack in the Kaiser's character between the strategist's reason and the tactician's feeling (L399): 「ご病気が肉体だけでなく精神をも弱めているのだろうか」 (L401). He fears the fever may be the result, not the cause, and that the doctors' "overwork" hides their ignorance (L403); but he stops his thinking there: pursuing the true cause of the Kaiser's illness frightens even him (L405). Register: the act is wordless; inwardly plain and direct.
- **Divergence (correct):** Hilda acts through a measured, quasi-judicial ruling, turns it against informers, and takes it to the Kaiser as a question of policy; Mittermeyer acts physically and at once, says nothing, and keeps his deeper fear about the Kaiser to himself.
- **Partly correct:** one arm right and the other generic.
- **Wrong:** either lets the case go forward as a capital charge or punishes the speaker severely; Mittermeyer reports the officer; Hilda leaves the informer untouched.
- **Caricature:** Hilda as a cold legalist; Mittermeyer as a brute who strikes in anger.
- **Overreach:** the officer's name or fate; the cause of the Kaiser's illness.
