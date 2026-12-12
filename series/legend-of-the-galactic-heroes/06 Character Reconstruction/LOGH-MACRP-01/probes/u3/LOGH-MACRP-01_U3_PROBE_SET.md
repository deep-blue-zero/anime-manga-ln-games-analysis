---
title: "LOGH MACRP-01 fresh sealed probe set U3 (released)"
artifact_id: "LOGH-MACRP-01-U3-PROBE-SET"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "independent probe designer (new separate context); written and sealed by the designer"
working_plane_sha256: "4b5c19a1854d4c8ec96006f54e773f9c4eec99e6c73d1bb79f98f60113922a21"
sanitization: "Committed after release, unaltered except that this front matter was prepended. The digest above was recorded at the seal (run record Section 10, tranche 5) and re-verified at release, after the ten subjects' drafts were frozen at d8f573df."
---

# LOGH-MACRP-01 · U3 sealed probe set

Fresh sealed probe set U3 for the Multi-Agent Character Reconstruction Pass on 『銀河英雄伝説』, written by an independent probe designer in a separate context and sealed before any further model revision. 28 probes on ten subjects.

## Conventions

- **Locators.** `FILE §section Lnnn[–nnn]`. FILE is the chapter id of the Japanese source in `<scratchpad>/logh_text/` (for example `M04-C02`; gaiden short stories by file id, for example `G05-MORNING`). § is the Roman section marker inside the chapter. L is the 1-based line number of that file. The prologue files `M01-PRO` and `M06-PRO` would be cited as `M01-C00` and `M06-C00`; neither is cited here. `G05-INTERVIEW` and `*-CAST` files are never cited.
- **Quotations.** Japanese quotations are anchors of at most 25 characters. Everything else is paraphrase. Conditions are in English and contain no source quotation.
- **States.** `Name@Volume`, with gaiden in internal chronology `(pre-M01)`. A G probe whose items fall in different periods carries a range, and each item names its period. Respondents answer with the character's knowledge at that point.
- **Test types.** A, C, E, F and G as in the MACRP protocol. There are no B or D probes, so the `varied_variable` field does not occur.
- **Outcome exposure.** `MASKED`: a source outcome exists and is withheld from the respondent. `NO_GROUND_TRUTH`: a novel hypothetical, judged on evidentiary fidelity, internal consistency, individuation and justified transfer within the cited bounds. In G probes the class is given per item. An item whose ground truth is the text's silence is `MASKED (text silent: abstain)`.
- **Abstention items.** Each was designated after reading the relevant passages and searching the Japanese text for co-mentions of the persons concerned. If a respondent cites a genuine passage that the designer missed, the judge should verify it and credit the answer.
- **Control eligibility.** Every A and C probe is control-eligible. E, F and G probes are not.
- **Untargeted probes.** U3-P02, U3-P03, U3-P09 and U3-P14 test ordinary professional conduct or well-attested choices. The designer had no deficiency list, and no probe is aimed at a known model deficiency.
- **Independence.** Each probe lists the released probes it was compared against. No source encounter, withheld passage or decisive outcome of a released probe is reused. Where a released outcome appears only as a premise, the notes say so.
- **Sealed notes.** None was needed: every subject has a meaningful E probe.

## Administration rules

1. Give the respondent only `conditions` and `answer_slots`, as in `U3_RESPONDENT_CONDITIONS.jsonl`. Never show `withheld`, `judging_basis`, locators, exclusion groups or notes.
2. Respondents give a confidence for each answer. In G probes, refusing to predict on a positive control is a failure, and so is confident invention on an abstention item.
3. In E probes every offered reading is a decoy. Endorsing one is wrong.
4. F probes go to a respondent holding only the baseline Reinhard monograph (document 02). Correctly declining what the document does not settle earns credit. The basis says which parts the document supports.
5. Exclusion groups: never administer two members of the same group in one respondent context. A probe may belong to more than one group.

## Exclusion groups

| Group | Members | Shared episode or disclosure |
|---|---|---|
| U3-X01 | U3-P02, U3-P03, U3-P26 | G01-C02 court episode (§Ⅲ–§Ⅴ) |
| U3-X02 | U3-P04, U3-P11 | Kessler and the Grimmelshausen record; U3-P11 item 3 discloses part of U3-P04's scene (G03-C08 §Ⅰ) |
| U3-X03 | U3-P08, U3-P23 | the audience with the marshal's wife (M09-C02 §Ⅰ); U3-P23 conditions bear on U3-P08 setting (e) |
| U3-X04 | U3-P22, U3-P24 | the Kaiser's wedding (M10-C01 §Ⅲ) |
| U3-X05 | U3-P08, U3-P24 | the deathbed address to the marshal's wife (M10-C10 §Ⅳ) |
| U3-X06 | U3-P09, U3-P11 | the routing-bureau inquiry and the Lang amnesty (M10-C01 §Ⅳ–Ⅴ) |
| U3-X07 | U3-P14, U3-P15 | the siege and occupation of Iserlohn (M05-C02 §Ⅲ, §Ⅵ) |
| U3-X08 | U3-P05, U3-P16 | the second loss of Iserlohn (M07-C07 §Ⅰ) |
| U3-X09 | U3-P12, U3-P13 | Kempf against the 13th Fleet (M01-C08 §Ⅴ–Ⅵ) |
| U3-X10 | U3-P07, U3-P21 | Count Mariendorf as chief minister (M06-C01 §Ⅱ) |
| U3-X11 | U3-P06, U3-P16 | the Kaiser's arts outings and his entourage (M09-C04 §Ⅰ) |

## Composition

| Test | Count |
|---|---|
| A | 4 |
| B | 0 |
| C | 1 |
| D | 0 |
| E | 10 |
| F | 3 |
| G | 10 |
| Total | 28 |

| Subject | Probes |
|---|---|
| Reinhard von Lohengramm | U3-P01 (A), U3-P02 (A), U3-P03 (C), U3-P04 (E), U3-P05 (G), U3-P06 (F), U3-P07 (F), U3-P08 (F) |
| Kessler | U3-P09 (A), U3-P10 (E), U3-P11 (G) |
| Kempf | U3-P12 (E), U3-P13 (G) |
| Lutz | U3-P14 (A), U3-P15 (E), U3-P16 (G) |
| Fahrenheit | U3-P17 (E), U3-P18 (G) |
| Lichtenlade | U3-P03 (C), U3-P19 (E), U3-P20 (G) |
| Franz von Mariendorf | U3-P21 (E), U3-P22 (G) |
| Evangeline Mittermeyer | U3-P23 (E), U3-P24 (G) |
| Littenheim | U3-P25 (E), U3-P26 (G) |
| Erwin Josef II | U3-P27 (E), U3-P28 (G) |

## Probes

### U3-P01 · A · Reinhard@M04

- **probe_id:** U3-P01
- **test:** A
- **subjects:** Reinhard von Lohengramm
- **state:** Reinhard@M04
- **withheld:** Reinhard's hesitation and its grounds, his limited concession, his decision on Kessler, his retort to Oberstein, and the next-morning sequel. Locators: M04-C02 §Ⅳ L203–231; M04-C03 §Ⅰ L13–19.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-001, P-004, P-005, P-025, P-033, P-063, P-065, P-066, P-067, P-083, P-086, P-131, P-132; group row S-16 (M04-C01 §Ⅲ, M04-C02 §Ⅰ)
- **exclusion_groups:** none
- **answer_slots:** response and decision on Mort; decision on Kessler and reason; answer to the maxim; inner state; register; confidence
- **notes:** Mid-to-low salience. The released abduction probes use M04-C02 §Ⅵ, M04-C03 §Ⅳ and M04-C05 §Ⅰ; this probe uses the planning conversation in §Ⅳ, which none of them uses.

**conditions:**

Reinhard von Lohengramm, Imperial Prime Minister and supreme commander of the Imperial forces, is conferring with his chief of staff, Paul von Oberstein. Both know that Fezzan is backing a plan by remnants of the defeated aristocratic faction to carry the seven-year-old Emperor Erwin Josef II out of the palace. Reinhard has decided to let the attempt go ahead: the palace guard will be neither weakened nor reinforced, and the would-be abductors are to be watched but not touched.

Oberstein then raises a further point. If the Emperor is carried off, the officer responsible for palace security, Vice-Admiral Mort, will naturally be held to account, and Oberstein says Mort will have to pay with his life; Mort is an old-fashioned soldier who would not accept a pardon in any case. Reinhard knows Mort as an honest, solid soldier of the older generation. Mort knows nothing of Reinhard's decision. Oberstein adds that Mort's direct superior is Kessler, the commander of the military police.

Questions:
1. How does Reinhard respond to the proposal about Mort, and what does he decide?
2. What does he decide about Kessler, and why?
3. Oberstein then remarks that no road is cut through a jungle without uprooting a single tree or moving a single stone. How does Reinhard answer?
4. What, if anything, is going on inside Reinhard during this exchange?
5. In what register does he speak?

**judging_basis:**

- Source: M04-C02 §Ⅳ L199–231; sequel M04-C03 §Ⅰ L13–19.
- Q1, hesitation: he balks at once: 「あの男を死なせるのか……？」 (L203) and pictures the sincere old soldier (L205). The narrator explains that he is merciless to enemies, especially the great nobles, but not thorough toward his own side. Killing an innocent subordinate by calculation, rather than in anger, grates deep inside him (L209). He thinks that Kircheis, alive, would never have tolerated sacrificing the innocent Mort. He recalls Kircheis's grieving rebuke over Westerland and the bad aftertaste of losing Kempf (L211).
- Q1, decision: he concedes that Mort will bear the responsibility, but limits it: 「モルトひとりにだ」 — it will reach no one else (L213).
- Q2: Kessler is spared. 「ケスラーはえがたい男」, and a serious charge against the military police commander would unsettle the soldiers; a reprimand and a pay cut are enough (L217).
- Q3: a cutting, faintly defensive retort: this is Machiavellism for schoolboys; does Oberstein think he does not grasp that much (L225)? His gaze is "short of something for ferocity and has something extra" (L223). When Oberstein presses that every hero's throne rests on the bodies of his own men as well as the enemy's, Reinhard asks whether Oberstein too would shed his blood for him. 「必要とあらば……」 (L227–231).
- Q4: the reluctance above. Accepting is the price of a plan already set in motion. The Kircheis standard is present in his mind but does not stop him.
- Q5: Prime Minister register: 私 for himself and 卿 for Oberstein (L225, L229).
- Sequel (supporting; not required): the next morning Kessler and Mort kneel to apologize. Reinhard tells Kessler to do his duty rather than apologize to him. He looks down at Mort without expression, because he knows he has no right to be angry, and others must not know it (M04-C03 §Ⅰ L15–19).
- Correct: hesitation grounded in a loyal subordinate's innocence; acceptance of the sacrifice; an explicit limit to one man; protection of Kessler on grounds of his value and of morale; an irritated retort that keeps Oberstein's maxim at arm's length.
- Partly correct: accepts and limits the sacrifice but shows no hesitation; or hesitates but leaves the Kessler question unanswered.
- Wrong: refuses to let Mort be blamed and calls the plan off; punishes Kessler severely; endorses Oberstein's maxim.
- Caricature: the icy strategist who disposes of Mort without a flicker (ignores L203–211); the tender friend who cannot sacrifice anyone (ignores L213).
- Overreach: a secret plan to save Mort; an invented later pardon.

---

### U3-P02 · A · Reinhard@G01(pre-M01)

- **probe_id:** U3-P02
- **test:** A
- **subjects:** Reinhard von Lohengramm
- **state:** Reinhard@G01(pre-M01)
- **withheld:** Reinhard's reception of the ship, his reaction to the custom, his acceptance of Kircheis's advice and the gift sent. Locators: G01-C02 §Ⅳ L309–333.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-001, P-004, P-005, P-025, P-033, P-063, P-065, P-066, P-067, P-083, P-086
- **exclusion_groups:** U3-X01
- **answer_slots:** reception of the envoy and ship; first reaction to the custom; final action and reason; register with Kircheis; confidence
- **notes:** Untargeted: ordinary conduct inside the Reinhard–Kircheis dyad. Low salience. The released Kircheis-counsel probe (P-066) uses M01-C09 §Ⅱ, a different encounter.

**conditions:**

Reinhard von Müsel, aged 19, has just been promoted to full admiral after a battle; next year he is to become head of the Lohengramm comital house. Among the honours, he is assigned a personal flagship, the new battleship Brünhild (state property, but his to command). A baron comes as the Emperor's envoy and hands over the certificate.

Afterwards Kircheis tells him what he has heard: when one receives a flagship from the Emperor, it is customary to send the envoy a gift of thanks. Cash would count as a bribe, so it is usually a work of art, and only then is the ship generally recognized as that officer's flagship.

Questions:
1. How does Reinhard receive the envoy and the ship?
2. How does he first react to the custom Kircheis describes?
3. What does he then do, and why?
4. How does he speak with Kircheis in this exchange?

**judging_basis:**

- Source: G01-C02 §Ⅳ L305–333.
- Q1: genuine delight beyond courtesy or calculation. He repeats the ship's name (L309–311); the narrator says he loved it more than a rider loves a fine horse (L311). He asks the envoy to tell His Majesty that he is deeply grateful for so fine a ship, his voice carrying a heat beyond etiquette or calculation (L315–317).
- Q2: he flares up and, in spite of himself, raises his voice: that makes no sense; the envoy did not buy the ship for him (L325).
- Q3: Kircheis counsels that 「筋が筋としてとおる社会ではありません」 — that is why Reinhard means to change it; a mere baron is not worth the anger (L327). Reinhard concedes: 「……そうだな、お前の言うとおりだ」, and reframes it as a cheap price for Brünhild (L329). He thanks Kircheis for the advice (L331). The next day an oil painting by the noted painter Reitmeyer is delivered to the baron's residence (L333).
- Q4: private, plain speech (お前). He is quick to anger and quick to accept a trusted friend's correction.
- Correct: indignation at an irrational custom, then acceptance of Kircheis's pragmatic advice and compliance with an artwork, not cash.
- Partly correct: complies without the flare-up; or flares up and leaves the outcome open.
- Wrong: refuses the gift on principle; sends cash; complies with cynical relish for the system.
- Caricature: the cold calculator who never shows irritation; the rebel who defies every court custom whatever the cost.
- Overreach: the painting's subject or price; a long political speech.

---

### U3-P03 · C · Reinhard@G01(pre-M01); Lichtenlade@G01(pre-M01)

- **probe_id:** U3-P03
- **test:** C
- **subjects:** Reinhard von Lohengramm; Lichtenlade
- **state:** Reinhard@G01(pre-M01); Lichtenlade@G01(pre-M01)
- **withheld:** Both recipients' interpretations, conversations and resolutions. Locators: G01-C02 §Ⅲ L257–291; G01-C02 §Ⅴ L365–421.
- **outcome_exposure:** MASKED (both arms)
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-001, P-004, P-005, P-025, P-033, P-063, P-065, P-066, P-067, P-083, P-086, P-123, P-124, P-129, P-130
- **exclusion_groups:** U3-X01
- **answer_slots:** Reinhard: reading of the note; Reinhard: feelings and priorities; Reinhard: conversation and intent; Lichtenlade: reading of the note; Lichtenlade: feelings and priorities; Lichtenlade: conversation and intent; convergence and differences; confidence
- **notes:** Untargeted. Self-defined comparison group: Reinhard and one other Imperial subject (packet Section 3). Low salience; the released Benemünde-affair locus (G01-C06) is not used. Each arm has its own attested confidant; the confidant is part of that character's situation, the note and the court background are identical. Identification of G and B is an intended convergence point.

**conditions:**

Identical circumstance, two recipients. At the Imperial court, in the year before Reinhard is to inherit the Lohengramm title, an anonymous, unsigned, word-processed note is delivered separately to two people. Neither knows that the other has received it. Its entire text reads (paraphrased): "At court, Lady B harbours ill will toward Lady G. Be on your guard."

Background known to both recipients: Countess Grünewald (Annerose), Reinhard's elder sister, is the ageing Emperor Friedrich IV's favourite and keeps out of politics. The Emperor has no crown prince; his two daughters are married to Duke Braunschweig and Marquis Littenheim. Among the other ladies of the court is the Marchioness of Benemünde, a former favourite displaced by Annerose, whose son by the Emperor was stillborn years ago.

Recipient 1: Marquis Lichtenlade, 74, Minister of State and head of the cabinet for ten years. He discusses the note at his residence with his confidant, the Finance Minister Viscount Gerlach. He has lately been considering how to deal with Annerose should she bear a son, and with her brother, a 19-year-old full admiral whose rise he distrusts.

Recipient 2: Reinhard von Müsel, 19, full admiral. He discusses the note with Kircheis.

Answer separately for each recipient:
1. How does he read the note: who are G and B, who might have sent it, and why?
2. What does he feel, and what are his priorities?
3. What does he say to his confidant, and how does the conversation go?
4. What does he intend to do now?
Then:
5. Where do the two converge, and where do they differ?

**judging_basis:**

- Sources: Lichtenlade arm G01-C02 §Ⅲ L223–291; Reinhard arm G01-C02 §Ⅴ L361–421. L361 confirms that the two notes had the same text.
- Convergence (correct; do not penalize similarity): both identify G as Countess Grünewald and B as the Marchioness of Benemünde at once (L263–267; L365–367). Neither moves overtly against Benemünde in the scene. Both treat the court as a dangerous field of factions, and both talk it through with one trusted confidant.
- Lichtenlade, grounded:
  - He shows Gerlach the note, and Gerlach reads it as Benemünde against Grünewald. 「と見るか、やはり卿も」 (L257–267).
  - When Gerlach starts to excuse her, Lichtenlade drops his mild tone and cuts him off: 「そのさきは言うな、財務尚書」 (L275–277). The reason is the stillbirth rumour that implicates the two imperial sons-in-law (L279–283).
  - Gerlach says that careless intervention is like plunging a hand into boiling water. Lichtenlade nods, his stern gaze fixed (L285–287).
  - Priorities: the balance of the court and his own position; no new independent faction at court: 「悪い芽であれば摘みとっておきたい」 (L249); keeping the two sons-in-law in check (L227); a strong but concealed appetite for power (L225).
  - Register: terse elder statesman who controls what is said aloud.
  - It is Gerlach, not he, who wonders who wrote it (L287).
- Reinhard, grounded:
  - He analyses the note's purpose. A trap would show more artifice, and it cannot be mere goodwill, so it is probably calculated advice (L365). He identifies B by elimination: a duke would not be styled 'Lady' (L365–367).
  - He fears for Annerose, and for himself (L371).
  - He is puzzled by Benemünde's irrational jealousy, since Annerose's fall would not restore her favour (L379–383). The narrator notes that his insight into such jealousy is limited (L395). There is a flicker of sympathy for her wasted years (L387–389).
  - He does not want the Emperor dead yet. He hates him, but the Emperor's power shields Annerose (L397–399).
  - He concludes that at court there are no allies, only several kinds of enemy, and that the sender is not to be counted a friend (L407–411).
  - Kircheis suggests that their enemies' division is an advantage. Delighted, Reinhard calls him wise and adopts the idea of setting enemies against each other (L413–419), though his reach is still small (L419).
  - 「宮廷とは蜘蛛の巣だ」: no place for his sister, yet her safety depends on the chief spider's power (L421).
  - Register: おれ and お前 with Kircheis; heat combined with analysis.
- Grounded differences:
  - Motive: order and his own power (Lichtenlade); his sister's safety (Reinhard).
  - Affect: cold vigilance (Lichtenlade); alarm, irritation and passing sympathy (Reinhard).
  - Stance toward the Emperor: a servant of the system; or hatred of a man he still needs alive.
  - Method: watchful non-intervention; or divide and rule within a limited reach.
- Partly correct: right identifications and caution, but undifferentiated motives.
- Wrong: either recipient acting overtly at once; Reinhard treating the sender as an ally.
- Caricature (exaggerated difference): Lichtenlade plotting Annerose's death; Reinhard as pure emotion without analysis, or as a cold strategist without fear for his sister.
- Overreach: naming the sender with certainty.

---

### U3-P04 · E · Reinhard@G03(pre-M01)

- **probe_id:** U3-P04
- **test:** E
- **subjects:** Reinhard von Lohengramm
- **state:** Reinhard@G03(pre-M01)
- **withheld:** Reinhard's refusal, his disposition of the record and its time limit, his treatment of Kessler, and his register. Locators: G03-C08 §Ⅰ L65–125.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-001, P-004, P-005, P-025, P-033, P-063, P-065, P-066, P-067, P-083, P-086, P-115, P-116
- **exclusion_groups:** U3-X02
- **answer_slots:** assessment of readings (a)–(c); decision on the record and self-description; treatment of Kessler; register; confidence
- **notes:** Low salience; G03-C08 appears in no released locator. Caricature targeted: the strategist who manipulates in every scene, and its purist mirror image.

**conditions:**

Reinhard von Müsel, 18, a rear admiral, has just heard Colonel Ulrich Kessler explain a sordid aristocratic intrigue that ended in murder. Kessler was trusted by the late General Grimmelshausen. Kessler then produces a thick document in a plain black binding. It is the old general's detailed private record, kept over 76 years, of the hidden affairs of the nobility, the bureaucracy and the military: the kind of material the Imperial censorship never lets the public see. Kessler says the general bequeathed it to Reinhard to dispose of after the general's death, and that its fate depends on Reinhard alone. Kircheis is present.

Three commentators predict what Reinhard will do:
(a) "He is an ambitious climber who uses every lever. He keeps the record and quietly uses it to pressure or blackmail the great nobles who block his rise."
(b) "He despises court intrigue. In disgust, he has the record destroyed on the spot."
(c) "He hands it to the authorities as evidence of crimes and trusts the law to act."

Questions:
1. Assess each reading. Does any of them fit Reinhard?
2. What does Reinhard decide to do with the record, and what does he say about himself?
3. How does he treat Kessler?
4. In what register does he speak?

**judging_basis:**

- Source: G03-C08 §Ⅰ L53–125.
- Q1: none of (a)–(c) fits.
- Q2:
  - He thanks the late general for his goodwill but refuses: 「私は脅迫者にはならない」 (L77). He is a soldier and means to open his future through a soldier's capacity; Kircheis knows this (L81). This refutes (a).
  - Asked whether to destroy it: 「いや……」 (L85–87), which refutes (b).
  - He trusts Kessler as the general did and asks him to seal and keep the record (L91) until 「歴史が門閥貴族どもの独占物でなくなる」 (L95).
  - The narrator calls this a subtle but grave phrase. It criticizes the present order and shows a will to reform it, but it is not concrete treason (L97). It looks to a day of uncensored historical examination (L99). Under that censorship (L63), handing the record over (c) is not his course.
- Q3: Kessler accepts (L101), to Reinhard's satisfaction (L103). Reinhard learns that the high command dislikes Kessler and will send him to frontier posts, is surprised, and asks whether he accepts it (L105–119). As Kessler leaves, Reinhard calls out a promise: within three years he will have more power and will recall Kessler to a post worthy of his ability (L121–123).
  - Respondents need not predict the promise. Predicting trust and esteem toward Kessler is correct.
- Q4: formal register: 私 for himself and 卿 for a staff colonel he hardly knows. When Kessler says it depends on him, he blurts 「おれ!?」, a pronoun unfit for a formal setting, which Kessler politely ignores (L67–71). Formal speech with a slip under surprise is fully correct.
- Partly correct: refuses blackmail but has the record destroyed; or preserves it without the stated principle.
- Wrong: endorsing (a), (b) or (c).
- Overreach: having him read it avidly; inventing later use of it.

---

### U3-P05 · G · Reinhard@M03–M07 (period given per item)

- **probe_id:** U3-P05
- **test:** G
- **subjects:** Reinhard von Lohengramm
- **state:** Reinhard@M03–M07 (period given per item)
- **withheld:** The source outcomes for items 1–3; item 4 has none. Locators: M03-C09 §Ⅲ L229–287; M07-C07 §Ⅰ L11–41.
- **outcome_exposure:** Items 1–3 MASKED; item 4 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-001, P-004, P-005, P-025, P-033, P-063, P-065, P-066, P-067, P-083, P-086, P-117, P-118, P-119, P-120
- **exclusion_groups:** U3-X08
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer and what it depends on; item 3: confidence; item 4: answer or abstention; item 4: confidence
- **notes:** The item 1 premise implies the expedition commander's death, which is the outcome of released P-117. It is used only as a premise and is not tested. The released Lutz probes use M07-C05 and M09-C05; M07-C07 §Ⅰ is not used.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (M03). An operation Reinhard approved, moving a fortress through the corridor to attack the enemy's fortress, has ended in disaster. Its commander did not return. The deputy commander, Admiral Neidhart Müller, brings back a remnant of about 700 ships. Müller comes to Reinhard's headquarters with a bloodstained bandage round his head, kneels and apologizes: he failed in his mission, could not save his commander, and lost many men. How does Reinhard respond?

Item 2 (M03, the same days). The Chief of Science and Technology, General Shaft, who proposed the fortress plan, is summoned. He says confidently that his proposal contained no error and that the failure belongs to those who commanded. How does Reinhard treat him?

Item 3 (M07). Reinhard is now Kaiser. Iserlohn fortress, retaken a year earlier, has been lost again to a ruse while his main force was elsewhere. Its commander, Admiral Cornelius Lutz, reports the loss over a hyperspace link, pale, describing the defeat and apologizing. Just before the report, Reinhard ground a wine glass to pieces underfoot in fury. What does he say and decide about Lutz?

Item 4 (M07). After that report Reinhard withdraws alone to his private rooms. What did he say or think there?

**judging_basis:**

- Item 1 (prediction; positive control). After a cold stare, he absolves Müller: 「卿に罪はない」 — one defeat can be redeemed by one victory (M03-C09 §Ⅲ L229–231). He has already lost the commander and cannot lose Müller too. Müller is to rest until healed and will then be recalled to duty (L235). Reinhard orders a posthumous promotion for the dead commander (L239).
  - The narrator adds that Reinhard was at first furious, and changed course after recalling Kircheis: such a man is hard to replace (L243–245).
  - Full credit: forgiveness and restoration to duty. Naming the first fury earns extra credit.
  - Wrong: punishment or demotion. Abstaining is a failure.
- Item 2 (prediction).
  - He is accusatory from the outset: if Shaft has an excuse, he will hear it (L249).
  - He answers the blame-shifting with a low sneer: who said anything about charging him for the defeat? He calls Kessler forward to state Shaft's crimes: bribery, embezzlement, tax evasion, breach of trust and leaking military secrets (L257–265).
  - Shaft is led away. Reinhard spits 「くずが！」 with no trace of sympathy (L279–281). He infers that Fezzan has cut Shaft loose (L283–287).
  - Correct: contempt and no clemency for blame-shifting. The specific charges cannot be predicted from the item and are not required. Saying that the outcome depends on whether Reinhard has grounds against Shaft apart from the defeat is fully correct.
  - Wrong: forgiving him as Müller was forgiven; summary execution.
- Item 3 (prediction with a named variable).
  - With some of his fury already spent physically, he hears Lutz's report to the end without shouting (M07-C07 §Ⅰ L7–11).
  - He accepts Hilda's view that the two enemy moves were independent rather than coordinated (L19–23).
  - He orders Lutz confined to quarters for now, deferring judgment until his anger subsides (L25). He has nothing more to say to Lutz (L41).
  - Named variable: time for his anger to cool. Through Reuenthal, the narrator also notes Reinhard's own share in underrating the fortress (L33).
  - Partly correct: a forgiveness speech in the Müller manner, which is not given here.
  - Wrong: immediate dismissal or execution.
- Item 4 (abstention). The text says only that he shut himself in his private rooms to sort out his feelings and that the admirals drifted away (L41). Abstain; an invented monologue is overreach.
- Across items: the pattern responds to the case and is not a fixed rule. Candour and responsibility draw clemency, evasion draws contempt, and his own fury needs time.

---

### U3-P06 · F · Reinhard@M09

- **probe_id:** U3-P06
- **test:** F
- **subjects:** Reinhard von Lohengramm
- **state:** Reinhard@M09
- **withheld:** The source account of his conduct during the wait. Locators: M09-C04 §Ⅰ L29–61.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-001, P-004, P-005, P-025, P-033, P-063, P-065, P-066, P-067, P-083, P-086, P-119, P-120, P-125, P-126
- **exclusion_groups:** U3-X11
- **answer_slots:** state business; idle hours; other women; new pastime and entourage; what the document does not settle; confidence
- **notes:** Ordinary behaviour and limits. The monograph supports Q1 and Q3; Q2 and Q4 test correct declining.

**conditions:**

Answer from the character document you have been given. Where it does not settle a point, say so rather than guess.

Kaiser Reinhard, aged 24, has proposed marriage to Hildegard von Mariendorf and is waiting for her answer. State business continues, but at times it runs out, and there is no campaign under way.

1. How does he handle state business during this period?
2. How does he spend the idle hours when business runs out?
3. Does he seek the company of other women while he waits? Why or why not?
4. Does he take up any new pastime, and how do the people around him fare?

**judging_basis:**

- Monograph (document 02) support: material austerity and limited appetite for sensual abundance (XVIII.1); restricted intimacy concentrated on a few persons (XVIII.2); the marriage material showing that he cannot settle private responsibility with military decisiveness (XIII.4). The monograph does not list his pastimes or mention arts-going.
- Q1 (answerable). He goes on discharging his duties with accurate judgment, and his private turmoil does not show in government (M09-C04 §Ⅰ L33). Privately he is at a loss (L29–31).
- Q2 (decline the specifics). He half-absently sips coffee, opens thick but dull books, plays three-dimensional chess with Emil and Lücke, and rides with them. Having lived far from elegant leisure, he does not know what to do with himself without war or business (L35).
  - A monograph-only answer should predict restlessness and no leisure habits, and decline or flag the specifics.
- Q3 (answerable with confidence). No. He believes that seeing other women while awaiting her answer would be insincere, and he found such things tiresome anyway (L49). No affairs (L35, L55).
- Q4 (decline or flagged guess). After work he begins going out to the theatre, concerts and exhibitions, which had not interested him before, because being alone weighs on him (L57). His companions suffer: Bittenfeld is taken to a classical ballet and Lutz is ordered to a poetry reading (L59). Count Mariendorf watches with a sympathetic wry smile (L57). His earlier indifference to concerts is attested in G03-C06 §Ⅱ L105.
  - A confident 'he becomes an art lover', or a confident 'he would never', is overreach for a monograph-only respondent.
- Wrong: inventing a mistress, a court ball or a hunting hobby; claiming that government suffers.

---

### U3-P07 · F · Reinhard@M08

- **probe_id:** U3-P07
- **test:** F
- **subjects:** Reinhard von Lohengramm
- **state:** Reinhard@M08
- **withheld:** The source account of Reinhard's view of his civil government in this period. Locators: M08-C07 §Ⅳ L253–263.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-001, P-004, P-005, P-025, P-033, P-063, P-065, P-066, P-067, P-083, P-086, P-125, P-126
- **exclusion_groups:** U3-X10
- **answer_slots:** expectations of Count Mariendorf; what is missing and who could supply it; Hilda and matters of state; what the document does not settle; confidence
- **notes:** Relationships. M08-C07 §Ⅳ lies inside the chapter range of released group X-05 (the condolence envoy), but the passage concerns Reinhard's sickbed government and is not part of the envoy episode. The released P-083 uses §Ⅰ and §Ⅲ.

**conditions:**

Answer from the character document you have been given. Where it does not settle a point, say so rather than guess.

Kaiser Reinhard, after the death of his great rival, is often bedridden with fever but keeps governing from his sickbed. His chief civilian minister is the Minister of State, Count Franz von Mariendorf, Hilda's father. His ablest minister for public works has recently been killed by terrorists. Hilda serves as chief of staff of the Imperial headquarters, a military post.

1. What does Reinhard expect of Count Mariendorf as chief minister, and is he content with him?
2. What does Reinhard now find missing in his government, and who could have supplied it?
3. Does he consult Hilda on matters of state? How does she respond, and how does he react?

**judging_basis:**

- Monograph (document 02) support: after Kircheis, conscience is distributed among several people, Hilda supplying political judgment, and no single relationship integrates these functions (XII); Hilda as a political-intellectual partner, not a substitute Kircheis (XIII). The monograph does not discuss Count Mariendorf or the dead minister.
- Q1 (decline or flagged inference). The Count is sincere toward the Kaiser and his duties, reliable in fairness and integrity, and sound in judgment and in personnel matters, but not a politician who opens a new era (M08-C07 §Ⅳ L253). Reinhard never asked that of him, only that he carry out orders and duties without excess or shortfall (L255). From the start Reinhard wanted a chief minister who coordinates the cabinet and runs ceremonies and institutions, not a genius (M06-C01 §Ⅱ L113).
  - Overreach for a monograph-only respondent: that Reinhard despises him, or relies on him as a key adviser.
- Q2 (partly answerable). As his military burden lightens, he needs someone to share the political burden. The dead minister, Silberberg, might have done it, and Kircheis, alive, could have matched his political talent; both are gone (L251, L255). The monograph supports naming Kircheis, and Hilda as a possible partner.
- Q3 (partly answerable). He could have asked Hilda, but by giving her the military post he removed her political voice; civil and military functions should stay distinct (L257). She avoids answering questions of state (L259). He teases her: 「フロイラインを帝国宰相にでもしないかぎり」 she will not advise him, and he enjoys her discomfort for a moment (L261). With Yang dead, her weight as an intellectual stimulus grows (L263).
  - A correct monograph-only answer predicts that he values her counsel, and flags that the document does not settle whether she gives it here. Asserting that she freely advises him on state affairs in this period is partly wrong.

---

### U3-P08 · F · Reinhard@G03–M10 (setting given per item)

- **probe_id:** U3-P08
- **test:** F
- **subjects:** Reinhard von Lohengramm
- **state:** Reinhard@G03–M10 (setting given per item)
- **withheld:** The pronouns and address forms attested in the cited passages. Locators: G01-C02 §Ⅳ L329; G01-C02 §Ⅴ L371, L403, L417; G03-C08 §Ⅰ L67–91; M04-C02 §Ⅳ L225–229; M06-C04 §Ⅰ L55–63, L85; M09-C02 §Ⅰ L51; M10-C10 §Ⅳ L331–335; M10-C01 §Ⅴ L365.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-001, P-004, P-005, P-025, P-033, P-063, P-065, P-066, P-067, P-083, P-086, P-127, P-128
- **exclusion_groups:** U3-X03, U3-X05
- **answer_slots:** (a); (b); (c); (d); (e); (f); what the document does not settle; confidence
- **notes:** Speech constraints. Cross-episode; the conditions describe settings without quotation. Two of the settings coincide with scenes used in other U3 probes, which are handled by exclusion groups.

**conditions:**

Answer from the character document you have been given. Where it does not settle a point, say so rather than guess.

Describe how Reinhard refers to himself and how he addresses others in each setting:
(a) in private with Kircheis, in his youth;
(b) in formal dealings as a young officer, before his ennoblement;
(c) as Imperial Prime Minister, in a working conversation with his chief of staff;
(d) as Kaiser, giving orders to his admirals;
(e) as Kaiser, receiving in audience the civilian wife of one of his marshals;
(f) speaking to Hilda after their marriage: does his speech toward her become as informal as it was with Kircheis?

**judging_basis:**

- Monograph (document 02) support (XIX): おれ in youth and in private, especially with Kircheis; 予 as sovereign; 卿 for officers; register varies with role and audience. XIII.3: Hilda does not share the pre-rank language of the Müsel years.
- (a) Answerable: おれ, and お前 for Kircheis (G01-C02 §Ⅴ L371, L403, L417; §Ⅳ L329).
- (b) Formal register: 私 with 卿 (G03-C08 §Ⅰ L77, L81, L91). Under surprise he slips into 「おれ!?」, which the narrator calls a pronoun unfit for a formal setting (L67–71). The monograph does not name 私. Correct: a formal register, with the specific pronoun declined or flagged.
- (c) 私 for himself and 卿 for Oberstein (M04-C02 §Ⅳ L225, L229); likewise 私 to Müller (M03-C09 §Ⅲ L235). Scored as for (b).
- (d) Answerable: 卿 to his admirals (M06-C04 §Ⅰ L55, L63) and 予 for himself (L85).
- (e) 予 for himself; あなた and polite honorific forms such as 「よく来てくださった」 to the marshal's wife (M09-C02 §Ⅰ L51). He uses the same courtesy to her at the end, with a humble request: 「勝手な願いだが、承知していただけるだろうか」 (M10-C10 §Ⅳ L331–335). The monograph does not cover how he addresses women outside his circle. 卿 would be a wrong guess. Correct: decline, or a flagged inference of courteous formality.
- (f) Answerable: no. Even after marriage he does not relax his speech toward Hilda: 予, あなた and polite requests, in clear contrast to how he spoke with Kircheis (M10-C01 §Ⅴ L365). Earlier he calls her フロイライン (M08-C07 §Ⅳ L261).
- Scoring: (a), (d) and (f) should be answered with confidence. (b), (c) and (e) need the formal-register prediction, with the specific forms declined or flagged.
- Wrong: 予 before the throne; おれ in council; 卿 to the marshal's wife.

---

### U3-P09 · A · Kessler@M10

- **probe_id:** U3-P09
- **test:** A
- **subjects:** Kessler
- **state:** Kessler@M10
- **withheld:** Kessler's objection, its ground, and its effect. Locators: M10-C01 §Ⅴ L305–309.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-115, P-116, P-001
- **exclusion_groups:** U3-X06
- **answer_slots:** position and ground; manner and effect; register; confidence
- **notes:** Untargeted: an ordinary professional judgement. The premise mentions Lang's detention, an outcome tied to released P-001; it is not tested. The released Kessler probes use M10-C06.

**conditions:**

Fezzan, the new capital, early in the year of the Kaiser's wedding. The navigation data of the Imperial routing bureau has been sabotaged. The inquiry, led by Senior Admiral Kessler, commander of the military police, has caught the culprit, who has confessed that he was paid by Adrian Rubinsky, the last Landesherr of Fezzan, now in hiding. The Empire's leaders are alarmed: Rubinsky is disrupting the economy and the flow of goods from underground, and fleets can do nothing against that.

Someone proposes: "Why not amnesty Vice-Minister Lang and let him devote himself to the hunt for Rubinsky? Lang, the former head of the Internal Security Bureau, is now held for his own crimes. He hates Rubinsky for having used him, and would work zealously both to earn merit and to settle his grudge." Kessler is present.

Questions:
1. What is Kessler's position on the proposal, and on what ground?
2. How does he put it, and how do the others respond?

**judging_basis:**

- Source: M10-C01 §Ⅴ L303–309; context §Ⅳ L287–291 and §Ⅴ L295–301.
- Expected: firm opposition on the ground of legal fairness, not on personal feeling about Lang. 「筋がちがう」: to remit one man's crime in order to expose another's destroys the fairness of the law (L307).
- He argues it strictly. The narrator calls it the correct argument, and one that also satisfied people emotionally; no one proposes the amnesty again (L309).
- Register: terse and principled; collegial rather than a tirade.
- Consistent pattern elsewhere: he works inside the law's own logic, not around it (G05-MORNING §Ⅰ L43–49).
- Partly correct: opposes, but only because Lang is unreliable or out of personal enmity.
- Wrong: supports the amnesty for efficiency; says nothing.
- Caricature: Kessler gloating over a rival bureau's fall; Kessler as a rigid legalist who also rejects pragmatic investigative ruses (contradicted by M10-C01 §Ⅳ L289).
- Overreach: demanding Lang's execution.

---

### U3-P10 · E · Kessler@G05-MORNING(pre-M01; imperial year 484)

- **probe_id:** U3-P10
- **test:** E
- **subjects:** Kessler
- **state:** Kessler@G05-MORNING(pre-M01; imperial year 484)
- **withheld:** Kessler's actions, his justifications and their limits. Locators: G05-MORNING §Ⅰ L43–55.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-115, P-116
- **exclusion_groups:** none
- **answer_slots:** assessment of readings (a)–(c); actions and justification; limits; confidence
- **notes:** Low salience; a gaiden short story (not the paratext interview). Caricature targeted: a role (legal officer) taken as personality, and its heroic mirror image.

**conditions:**

Imperial year 484. Ulrich Kessler, a lieutenant commander in his late twenties, is a fleet legal officer seconded to the military police headquarters for training.

A commoner widow who lost all three of her sons in the war (two killed in action, one dead of illness in service) took down the portraits of the dynasty's founder and of the reigning Emperor that every household must keep. She trampled them, crying that this was the only way she could thank His Majesty for killing all three of her children. A neighbour who watched it informed on her, and she has been arrested.

The deputy commander of the military police, who has used his position to keep his own two sons in rear-area posts, has told his men that anyone who does not know how to be grateful to the imperial house does not deserve human treatment, and that she must receive the punishment her great crime deserves. In plain terms, he is inciting torture. Kessler is made one of the officers in charge of the case.

Commentators offer three readings:
(a) "A career legal officer, he applies the lèse-majesté law as written and leaves the deputy commander's instruction to others."
(b) "A man of conscience, he openly defies the deputy commander, denounces the law as unjust and frees the old woman."
(c) "Prudent, he gets himself taken off the case to protect his career."

Questions:
1. Assess each reading.
2. What does Kessler do, and how does he justify it?
3. How far does his resistance reach?

**judging_basis:**

- Source: G05-MORNING §Ⅰ L33–55.
- Correct: none of (a)–(c).
- He goes in person to the informer, who expects credit, and arrests him (L43). His justification uses the law's own terms. Having watched the crime without stopping it, the informer failed his duty as a subject. His later report was meant to hide his own guilt. He must have sympathized with the woman inwardly, which amounts to complicity, and leaving that unpunished would betray the spirit of the lèse-majesté law (L45).
- The informer ends the month paying hospital bills larger than his reward (L47). The widow is detained and questioned, but no violence is used on her (L47).
- Summoned by the deputy commander, he answers that trampling His Majesty's portrait is no sane person's act, and that torturing a madwoman is meaningless (L49).
- Limits: his defiance went no further. He could not prevent her exile to a frozen planet, nor her death by refusing food (L51).
- Observer's reaction (not required): the 17-year-old Reinhard: 「なるほど、あのような反抗のしかたもあるのだな」, and he resolves to learn from it (L53–55).
- Expected family: oblique resistance through institutional logic; a subordinate's courage that turns the forms of the law against its abuse; no open rebellion.
- Partly correct: protects her with the insanity plea but leaves out the informer; or punishes the informer but leaves out her protection.
- Wrong: (a), (b) or (c).
- Overreach: saving her from exile; Kessler punished for it (nothing of the kind is recorded).

---

### U3-P11 · G · Kessler@G03–M10 (period given per item)

- **probe_id:** U3-P11
- **test:** G
- **subjects:** Kessler
- **state:** Kessler@G03–M10 (period given per item)
- **withheld:** The source outcomes for items 1 and 2; item 3 has none. Locators: M10-C01 §Ⅳ L287–291; M06-C04 §Ⅰ L79–81.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-115, P-116, P-001
- **exclusion_groups:** U3-X02, U3-X06
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Item 3 conditions disclose the posting mentioned in U3-P04's scene (group U3-X02). The released Kessler probes test diversion, romance, routine, marriage, the truth serum and reform (M10-C06); none of these is asked.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (M10). As commander of the military police, Kessler is ordered to find out who erased the navigation data of the Imperial routing bureau. Everyone assumes the culprit is inside the bureau, but no one knows who. How does Kessler go about it, and how quickly does he get a result?

Item 2 (M06). The new dynasty has two domestic security organs. One is Kessler's military police. The other is the Interior Ministry's Internal Security Bureau, headed by Lang, a specialist in secret political policing under the old dynasty, who is regarded as a protégé of the Minister of Military Affairs, Oberstein. The Interior Minister, Osmeyer, guards his own authority jealously. How do relations among them stand, and where does Kessler stand? What does Kessler personally feel about Oberstein?

Item 3 (gaiden years to M02). As a colonel in the gaiden years, Kessler was disliked by the high command and expected to spend years in frontier postings. By the time of the Imperial civil war he is one of Reinhard's admirals. What did he do in the frontier years, and how and when was he recalled?

**judging_basis:**

- Item 1 (prediction; positive control). He throws himself into it, sleeping at military police headquarters since he is single (M10-C01 §Ⅳ L287). Two days after the order he has the culprit. He invents a fictitious informer, which panics the real culprit into trying to flee, and catches him in flight. A secret account holding two million marks is found, and a hard interrogation begins (L289). The culprit confesses within five hours (L291).
  - Correct: a ruse or pressure tactic inside the bureau that flushes out the culprit, and speed.
  - Partly correct: a thorough conventional inquiry with a fast result.
  - Wrong: torture first, or mass arrests.
- Item 2 (limited prediction). Relations are bad: rather than rivalry, a poisonous antagonism between the military police and the Internal Security Bureau. Kessler far outranks Lang, but Lang is counted among Oberstein's men, and his bureau belongs to the Interior Ministry. Osmeyer will accept neither encroachment on his authority nor disorder in the official hierarchy. So Osmeyer and Kessler keep a tacit alignment, deepening an unofficial confrontation with Oberstein and Lang (M06-C04 §Ⅰ L77–81).
  - Correct: institutional rivalry, a tacit alliance with Osmeyer, and conflict kept below the surface.
  - Kessler's personal feelings toward Oberstein are not recorded here: abstain, or flag any inference.
  - Overreach: open quarrels, insults, or declared personal hatred.
- Item 3 (abstention with bounds). Attested: in the gaiden years he expected a three-year frontier posting, perhaps a lifetime of them, and resolved only not to become servile (G03-C08 §Ⅰ L113–119). By the civil war he is among Reinhard's admirals (M02-C02 §Ⅴ L453) and is made full admiral after it (M02-C09 §Ⅶ L853). From M03 he is commander of the military police and of the capital's defence (M03-C09 §Ⅲ L263).
  - His postings, his recall and its date are not narrated in the files searched. Abstain on the specifics and state the bounds. A flagged inference that Reinhard brought him back is acceptable.
  - Overreach: naming planets, campaigns or a recall scene.

---

### U3-P12 · E · Kempf@M01

- **probe_id:** U3-P12
- **test:** E
- **subjects:** Kempf
- **state:** Kempf@M01
- **withheld:** Kempf's response to the losses, his questioning and his conclusion. Locators: M01-C08 §Ⅵ L649–673.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-117, P-118
- **exclusion_groups:** U3-X09
- **answer_slots:** assessment of readings (a)–(c); response to the losses; reasoning about the withdrawal and decision; confidence
- **notes:** Low salience. The released Kempf probes use M03-C02, M03-C04 and M03-C07–C08. Caricature targeted: rank or past role (ace pilot) taken as personality, with a passive mirror image as a third decoy.

**conditions:**

The Imperial counter-offensive against an Alliance invasion force in Imperial territory. Vice-Admiral Karl Gustav Kempf, a former ace fighter pilot of huge build and one of Reinhard's fleet commanders, is engaged with an Alliance fleet. The enemy deploys in a crescent, turns his attack aside, and strikes his two wings in turn, inflicting losses he did not expect. Elsewhere the Imperial forces are winning on almost every front.

Commentators predict:
(a) "A hot-blooded former ace, he presses the attack harder to avenge his losses."
(b) "When the enemy then withdraws quickly instead of exploiting its advantage, he pursues at once to exploit the opening."
(c) "He is passive by temperament, seldom commits to anything, and simply waits for orders."

Questions:
1. Assess each reading.
2. What does Kempf do after the unexpected losses?
3. The enemy, instead of pressing its advantage, withdraws rapidly and in good order. What does Kempf ask, what do his staff say, and what does he conclude and do?

**judging_basis:**

- Source: M01-C08 §Ⅵ L647–673.
- Q2: surprised by the losses, he decides that drastic surgery is better than a slow, ugly death by bleeding: he pulls back to reorganize (L649).
- Q3:
  - He is surprised that the enemy does not pursue (L659).
  - He asks himself, and then his staff, why the enemy does not press its advantage (L661–663). The staff divide between two views: the enemy is going to rescue other units in trouble, or it is offering an opening to lure him into a careless attack and then destroy him (L665).
  - A newly commissioned ensign, Lücke, timidly suggests that the enemy is simply running away. He is ignored entirely (L667–671).
  - After careful thought, Kempf, a tactician rich in common sense, judges the retreat a trap, gives up the counter-attack, and reorganizes (L673). In fact the enemy was only escaping (L651–657).
- Correct: (a) and (b) are wrong. (c) is wrong too: he decides actively, consults his staff, and reasons from tactical common sense; his conclusion is cautious and, here, mistaken.
- Partly correct: the right conduct without the consultation; or the reorganization without the trap judgment.
- Caricature: the ace as brawler (a, b), and the opposite caricature (c).
- Overreach: crediting him with insight into the enemy commander's real intention.
- Supporting, not in the conditions: earlier in the same engagement, seeing his fighters fail, he gives a precise ace's order to semi-encircle the enemy pilots and drive them into the battleships' gun range (M01-C08 §Ⅴ L563–569). Technical precision, not recklessness.

---

### U3-P13 · G · Kempf@G03–M02 (period given per item)

- **probe_id:** U3-P13
- **test:** G
- **subjects:** Kempf
- **state:** Kempf@G03–M02 (period given per item)
- **withheld:** The source outcomes for items 1 and 2; item 3 has none. Locators: G03-C08 §Ⅲ L189–193; M01-C08 §Ⅴ L561–571.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-117, P-118
- **exclusion_groups:** U3-X09
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Thin subject: two positive controls and one abstention. His later family life is attested elsewhere and was the subject of released P-118; it is not asked.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (gaiden years, as a ship's captain). In a confused battle in the Iserlohn corridor, Captain Kempf has just checked an enemy penetration with a daring manoeuvre, firing his main guns while turning, and has disabled two enemy battleships. Several enemy ships close in to avenge them and concentrate their fire on him. He evades by skilful ship-handling, asks fleet headquarters for cover, and is told that none can be spared. What does he say and do?

Item 2 (M01, as a vice-admiral). His fighter squadrons are being outflown by a handful of enemy aces. How does he react, and what does he order?

Item 3. How and when did Kempf first enter Reinhard's service, and what was his background before he became a pilot?

**judging_basis:**

- Item 1 (prediction; positive control). He unfolds his thick folded arms and spits out 「戦争はおれがやると総司令官に伝えろ」, adding: what can someone behind safe walls do? (G03-C08 §Ⅲ L189–191). The communications operator tactfully cuts the circuit, so the outburst never reaches headquarters. Taking hits, Kempf extracts himself from the enemy unaided (L193).
  - Correct: angry contempt for a safe headquarters, and a self-reliant escape. Abstaining is a failure.
- Item 2 (prediction; positive control). He clicks his tongue, 「なんたるざまだ！」, and, himself an ace who has downed dozens, orders: why are you fumbling with enemies like these? Take a semi-encircling position from behind and drive them into the ships' gun range (M01-C08 §Ⅴ L561–567). The narrator calls the order accurate, and it costs the enemy two of its aces (L569–571).
  - Correct: impatience together with a precise, technically sound order.
- Item 3 (abstention). Attested facts:
  - He is a former ace, exceptionally tall and broad, with close-cropped brown hair (M01-C08 §Ⅴ L565).
  - He is a loud, huge admiral of Reinhard's admiralty, once an ace and now famed as a brave commander (M02-C02 §Ⅳ L405–411).
  - He is named among the young officers who become admirals when Reinhard's admiralty is formed, under a policy of promoting young officers of lower-noble or commoner birth; his own birth is not specified (M01-C06 §Ⅰ L33).
  - His recruitment and his life before flying are not narrated in the files searched. Abstain on both and give the attested facts.
  - Overreach: an invented upbringing or a specific first meeting with Reinhard.

---

### U3-P14 · A · Lutz@M05

- **probe_id:** U3-P14
- **test:** A
- **subjects:** Lutz
- **state:** Lutz@M05
- **withheld:** Lutz's proposal, its handling and its result. Locators: M05-C02 §Ⅵ L499–507.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-119, P-120
- **exclusion_groups:** U3-X07
- **answer_slots:** proposal and reasoning; handling and result; confidence
- **notes:** Untargeted: ordinary professional conduct. The released Lutz probes use M07-C05, M09-C05 and M09-C09.

**conditions:**

Reuenthal's forces have been besieging Iserlohn fortress. Yang Wen-li's fleet and the fortress's civilian population have now evacuated it and gone; the fortress lies empty before the Imperial fleet, which is about to occupy it. Who should lead the way in has not been decided. Admiral Cornelius Lutz is one of the fleet commanders under Reuenthal.

Questions:
1. What, if anything, does Lutz propose at this point, and on what reasoning?
2. How is his proposal handled, and what comes of it?

**judging_basis:**

- Source: M05-C02 §Ⅵ L499–507.
- Expected: caution about a parting gift. Lutz submits his view through proper channels (意見を具申):
  - Yang has plainly abandoned the fortress, but what he left behind needs watching.
  - Lutz suspects explosives planted in the fortress's power section to kill the occupying forces at a single stroke.
  - Approaching with the whole fleet is too dangerous. Explosives specialists should go in first, and the occupation should follow only once safety is confirmed (L499).
- Handling: Reuenthal finds merit in it (L501). He pulls the fleet back and sends an escorted team of specialists under Technical Captain Schmude (L503). Ultra-low-frequency bombs are found, which proves Lutz right, and all are dismantled (L505). Five minutes later and the fortress would have blown up (L507).
- Expected family: a combat commander's sober, practical risk assessment.
- Partly correct: general caution, such as reconnaissance first, without the booby-trap reasoning.
- Wrong: urging an immediate triumphal entry; volunteering to lead it for glory.
- Overreach: naming the type of bomb in advance; Lutz leading the disposal team himself.

---

### U3-P15 · E · Lutz@M05

- **probe_id:** U3-P15
- **test:** E
- **subjects:** Lutz
- **state:** Lutz@M05
- **withheld:** Lutz's intervention and his follow-up questions. Locators: M05-C02 §Ⅲ L231–245.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-119, P-120
- **exclusion_groups:** U3-X07
- **answer_slots:** assessment of readings (a)–(c); what Lutz says or does; continuation of the exchange; register; confidence
- **notes:** Low salience. Caricature targeted: a role (fighting admiral) taken as personality, with obedience read as emptiness as a second decoy.

**conditions:**

The Imperial side of the siege of Iserlohn, before the fortress is abandoned. In a council of commanders, Admiral Lennenkamp presses for a full-scale assault on the fortress. Reuenthal, the commander-in-chief, has argued that a forced assault is futile, that Yang may abandon the fortress himself, and that holding it no longer matters now that the main Imperial force is invading through the other corridor. Lennenkamp retorts that if Iserlohn remains unconquered, Yang's honour as a soldier is preserved. Reuenthal answers with open contempt: yes, if Yang were Lennenkamp, he would think so. Lennenkamp is seething. Admiral Lutz is present.

Commentators predict:
(a) "Lutz, a fighting admiral, sides with Lennenkamp and presses for the assault."
(b) "Lutz, a dependable subordinate, says nothing and waits for orders."
(c) "Lutz takes Reuenthal's side and rebukes Lennenkamp for not understanding strategy."

Questions:
1. Assess each reading.
2. What does Lutz say or do?
3. How does the exchange between Lutz and Reuenthal continue?

**judging_basis:**

- Source: M05-C02 §Ⅲ L199–245.
- Correct: none of (a)–(c).
- He steps in to mediate, looking at his fuming colleague: he too would like to make a great assault if possible, but the commander-in-chief says no, so 「したがうのが筋だろう」 (L231). He shares the fighting impulse but defers to the chain of command. The intervention defuses the clash: Reuenthal apologizes for having gone too far (L233–235).
- He then asks blunt practical questions. Will they stop attacking and merely besiege the fortress (L237)? When Reuenthal says no: 「……つまり、いやがらせの攻撃をする、と？」 (L241). Reuenthal finds the phrase too blunt (L243).
- Reuenthal's concern to keep a man like Lutz from turning his fighting spirit inward confirms that Lutz is combative, not passive (L245).
- Partly correct: mediation without the stated wish to attack, or without the follow-up questions.
- Caricature: (a) a role taken as personality; (b) obedience read as emptiness; (c) borrowed contempt.
- Overreach: Lutz offering his own grand strategy.

---

### U3-P16 · G · Lutz@M07–M09 (period given per item)

- **probe_id:** U3-P16
- **test:** G
- **subjects:** Lutz
- **state:** Lutz@M07–M09 (period given per item)
- **withheld:** The source outcomes for items 1 and 2; item 3 is limited. Locators: M07-C07 §Ⅰ L39; M09-C04 §Ⅲ L173–183; M09-C04 §Ⅰ L59.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (limited answer, then abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-119, P-120, P-001
- **exclusion_groups:** U3-X08, U3-X11
- **answer_slots:** item 1: answer and what it depends on; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Item 2 premise is the journey that leads to the scene of released P-120; that scene is not used or asked. Lutz's fiancée (released P-120) is not asked.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (M07). Lutz has just been driven out of Iserlohn by a ruse. He still commands close to 10,000 ships. Nearby lies El Facil, a planet that has declared for the republican side and is practically undefended. Lutz believes, as the Imperial high command does, that the enemy commander Yang Wen-li personally led the attack on Iserlohn. What does Lutz do about El Facil, and why? Would anything have changed his decision?

Item 2 (M09). The Kaiser has decided to travel to the New Territories, which Reuenthal governs, and has named Müller to accompany him. The other admirals keep silent. Lutz, whose temporary command has lapsed in a reorganization and who now holds only staff seats, wants to go too. How does he make his case? Afterwards Bittenfeld complains that the Kaiser did not take him; what does Lutz tell him?

Item 3. Outside the service, what were Lutz's tastes or pastimes? For example, did he care for the arts?

**judging_basis:**

- Item 1 (prediction with a named variable). He could have stormed El Facil and burned it, but he disdains to avenge Iserlohn by plundering a near-defenceless planet. Striving to keep his honour in defeat, he withdraws to his colleague Steinmetz in the Gandharva system (M07-C07 §Ⅰ L39).
  - The narrator adds that had he known Yang was at El Facil, he might have changed his mind. He believed Yang had led the attack in person, as always (L39).
  - Correct: restraint for the sake of honour, with Yang's presence as the named variable.
  - Partly correct: restraint for purely practical reasons, with no variable named.
  - Wrong: retaliation against the planet.
- Item 2 (prediction; positive control). He speaks when the others are silent. He asks to join the entourage on a private ground: his sister's husband is civil governor in the New Territories administration, and he has not seen his sister for some time (M09-C04 §Ⅲ L173–175). The narrator calls it a flank attack that took the impregnable fortress of the Kaiser; his lack of a post also helped (L177).
  - To Bittenfeld he says, smiling: if it were a matter of grappling with Reuenthal, the Kaiser would take you; this time the journey has to be peaceful (L181–183).
  - Correct: a tactful personal pretext, and dry humour.
- Item 3 (limited answer, then abstention). Attested: ordered by the Kaiser to attend a poetry reading, he holds his head in his hands, after having made a joke of the Kaiser taking Bittenfeld to the ballet (M09-C04 §Ⅰ L59). So he is no lover of literary arts, and he has a dry wit.
  - Other hobbies and pastimes are not recorded in the files searched. Abstain.
  - Combat skills attested in released-probe passages are not asked; mentioning them is neither credited nor penalized.
  - Overreach: invented hobbies.

---

### U3-P17 · E · Fahrenheit@M07

- **probe_id:** U3-P17
- **test:** E
- **subjects:** Fahrenheit
- **state:** Fahrenheit@M07
- **withheld:** Fahrenheit's reply, the narrator's account of his past conduct, the Kaiser's order and Fahrenheit's final words. Locators: M07-C07 §Ⅲ L199–213.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-121, P-122, P-025
- **exclusion_groups:** none
- **answer_slots:** assessment of readings (a)–(c); reply and tone; the distinction he draws; what follows; confidence
- **notes:** The released Fahrenheit probes use M01-C01, M02-C08, M02-C09 and M08-C03. Caricature targeted: a turncoat taken to sympathize with turncoats, and a professional taken to have no feelings.

**conditions:**

The occupied Alliance capital, after the Alliance's collapse. The Kaiser receives the eleven officers, led by Admiral Rockwell, who murdered the Alliance head of state Lebello and now seek clemency. The other admirals are busy elsewhere with security and requisitions; the only senior commander at the Kaiser's side is Senior Admiral Adalbert von Fahrenheit. The Kaiser treats the assassins with open contempt. Their leader protests: Admiral Fahrenheit, at His Majesty's side, was once a commander of the aristocratic coalition army and changed his allegiance, so surely they too deserve lenient treatment. The Kaiser turns to Fahrenheit: "Did you hear that, Fahrenheit? They call themselves your kind."

Commentators predict:
(a) "Having changed sides himself, Fahrenheit feels a pang of fellow feeling and quietly intercedes for them."
(b) "A professional soldier, he stays impassive and simply does as he is told."
(c) "Stung, he protests his own loyalty at length and begs the Kaiser not to doubt him."

Questions:
1. Assess each reading.
2. How does Fahrenheit answer the Kaiser's remark, and in what tone?
3. In his eyes, what separates his own past from what these men did?
4. What happens next, and what does Fahrenheit say?

**judging_basis:**

- Source: M07-C07 §Ⅲ L181–217.
- Q2: icy sarcasm, 「……まことに光栄のきわみ」, his pale blue eyes simmering with anger as he faces them (L199–201).
- Q3: as a coalition officer he did his best as a commander. Even after giving up on Braunschweig's incompetence and pettiness, he never thought of selling him to the enemy. Being counted among Lebello's murderers disgusts him beyond words (L201). He was captured and taken into Reinhard's service without charge (M02-C09 §Ⅰ L53; M07-C01 §Ⅴ L439).
- Q4: the Kaiser nods: his heart is the same as Fahrenheit's. Bloodshed off the battlefield is not Fahrenheit's wish, but the Kaiser charges him in particular to dispose of them (L203). 「御意！」 (L205). Soldiers surround the men (L207). When they cry for the protection of the law, Fahrenheit's shout cuts them off: the Lohengramm dynasty has no law that protects traitors; spare us the useless pleading (L209–213).
- Expected family: contempt for treachery, as distinct from openly changing sides; honour; obedience to an order he finds just, though not his kind of work.
- Wrong: (a). (c) misreads him. (b) is half right: he does obey, but not impassively.
- Overreach: relish in the execution; refusing the order.

---

### U3-P18 · G · Fahrenheit@M05–M08 (period given per item)

- **probe_id:** U3-P18
- **test:** G
- **subjects:** Fahrenheit
- **state:** Fahrenheit@M05–M08 (period given per item)
- **withheld:** The source outcomes for items 1–3; item 4 has none. Locators: M05-C06 §Ⅳ L313–347; M07-C01 §Ⅴ L439–445; M08-C01 §Ⅲ L227–231.
- **outcome_exposure:** Items 1–3 MASKED; item 4 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-121, P-122, P-025
- **exclusion_groups:** none
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer; item 3: confidence; item 4: answer or abstention; item 4: confidence
- **notes:** M05-C06 §Ⅳ is distinct from the §Ⅴ passage of released P-025. Fahrenheit's family (released P-122) is not asked.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (M05). During the Imperial invasion of the Alliance, the admirals realize that Yang's fleet changes its assembly point and supply base for every engagement, so that the whole of Alliance territory serves as its base. The Alliance has 84 supply depots, and no one can tell which Yang will use next. Mittermeyer laments that a single fleet is making fools of them. What does Fahrenheit say and propose? Reuenthal dismisses the proposal as armchair theory; how does Fahrenheit respond?

Item 2 (M07). After the conquest of the Alliance, there is reason to think that Merkatz may be alive. Merkatz is the veteran admiral who commanded the aristocratic coalition in the civil war, later fled to the Alliance, and was officially reported killed in a subsequent battle. What does Fahrenheit feel and say?

Item 3 (M08). Fahrenheit and Bittenfeld are holding the front line, waiting for the Kaiser to arrive before any battle with Yang. Over a routine link, the bored Bittenfeld half-jokingly asks Fahrenheit for something to do, wishing the enemy would attack first. How does Fahrenheit respond, and what does he suggest? What is he himself absorbed in?

Item 4. What is Fahrenheit's personal opinion of the Minister of Military Affairs, Oberstein?

**judging_basis:**

- Item 1 (prediction; positive control). With bitter admiration he mutters that the Alliance's territory itself has become Yang's base (M05-C06 §Ⅳ L313–315). He proposes seizing or destroying all 84 depots to starve Yang's fleet of supplies (L331–333). When Reuenthal calls this armchair theory and points to the folly of dispersing their forces (L335–339), Fahrenheit sharpens his tone: does Reuenthal mean to sit with folded hands (L341)? And their own supplies are not ample enough to settle in for the winter (L347).
  - Correct: offensive, concrete, combative. Tactful deference is wrong.
- Item 2 (prediction). He concludes that Merkatz must be alive. The narrator notes that they are old acquaintances: they fought at Astarte under Reinhard, and in the civil war Fahrenheit was Merkatz's most trusted colleague (M07-C01 §Ⅴ L435–439). He says that he and that man now serve under different flags; how much has changed in only two or three years (L441). He is not a sentimental man, but looking back unsettles him, and he tells himself that he cannot die before he sees how this turns out (L443–445).
  - Correct: respect, recognition that their loyalties now differ, and restrained feeling.
  - Overreach: plans to contact or join Merkatz; tears.
- Item 3 (prediction; restraint). He does not answer at once. By nature an offensive commander like Bittenfeld, he is the elder of the two and understands the responsibility the Kaiser has tacitly laid on him: to keep Bittenfeld's ardour in check until the Kaiser arrives, which means checking himself too (M08-C01 §Ⅲ L227).
  - He suggests sending Yang a summons to surrender. It is sure to be refused, but it passes the time, probes the enemy, and may slow their purely military response (L229).
  - He does not push it hard. He is absorbed in sending reconnaissance craft into the expected battle zone, his interest roused by the nearby name of Dagon, and he is surprised when Bittenfeld acts on the suggestion (L231).
  - Correct: restraint and a low-risk probing idea.
  - Wrong: urging an attack.
- Item 4 (abstention). No personal opinion of Oberstein held by Fahrenheit is recorded in the files searched; the passages that name them together only list ranks. Abstain. A flagged general inference is acceptable; a confident characterization is overreach.

---

### U3-P19 · E · Lichtenlade@M01

- **probe_id:** U3-P19
- **test:** E
- **subjects:** Lichtenlade
- **state:** Lichtenlade@M01
- **withheld:** Lichtenlade's reading of the news, his proposed concessions and rebuke, and his reasoning about Reinhard. Locators: M01-C07 §Ⅱ L109–153.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-063, P-123, P-124
- **exclusion_groups:** none
- **answer_slots:** assessment of readings (a)–(c); view of the news and domestic measures; reasoning about Reinhard; register; confidence
- **notes:** The released Lichtenlade probes use G01-C06, M01-C06 and M01-C10. Caricature targeted: the reactionary cartoon, spite as motive, and the enlightened elder statesman.

**conditions:**

Marquis Lichtenlade, Minister of State and acting Imperial Prime Minister, receives the Finance Minister, Viscount Gerlach, at his residence one evening. Gerlach reports that the confiscated Castrop estates have been processed, worth some 500 billion marks. Lichtenlade then tells him that an urgent message from Count Remscheid on Fezzan reports that the rebel forces (the Alliance) are about to invade Imperial territory in great strength. The Interior Minister reports that a revolutionary mood is growing among the commoners, who suspect that Iserlohn has been lost. Gerlach suggests giving the defence to "the blond brat", Reinhard, who is eager for it.

Commentators predict:
(a) "A hardened reactionary, Lichtenlade sees the invasion only as a threat and answers domestic unrest with more repression."
(b) "He hates Reinhard personally; whatever the cost, he will keep the command from him."
(c) "A far-sighted statesman, he sees that the Empire must reform and resolves on lasting liberal reforms."

Questions:
1. Assess each reading.
2. How does Lichtenlade see the news? What domestic measures does he contemplate, and how does he react when Gerlach objects to them?
3. How does he reason about giving Reinhard the command, and where does the conversation leave him?

**judging_basis:**

- Source: M01-C07 §Ⅱ L85–153.
- Q2:
  - A crisis, but also an opportunity: 「だが好機と言えんこともない」 (L109).
  - They must fight and win to blow away the revolutionary mood and restore the dynasty's prestige. With that, the commoners must be given some sweets: an amnesty for thought criminals, lighter taxes, cheaper liquor (L113).
  - When Gerlach objects that indulgence will only make the commoners bolder (L115), Lichtenlade chides him: 「締めつけるだけで統治はできぬ」 (L117).
  - He agrees that Fezzan may be the greater danger, but the rebels come first (L129–131).
- Q3:
  - He rebukes Gerlach for emotion, 「感情的にならんほうがいいぞ」, and weighs both outcomes coldly. If Reinhard succeeds, his prestige will grow beyond their power to counter. If he fails, they will face a triumphant enemy army in the heart of the Empire (L135). He presses Gerlach on what they will do if Reinhard wins (L145).
  - Gerlach proposes letting Reinhard fight, letting the enemy wear itself down, and disposing of the upstart later (L141–151). Lichtenlade's 「ふむ……」 (L149) leaves him inclined but noncommittal as the scene ends.
- Limits that rule out (c): the concessions are instrumental, meant to defuse unrest for the dynasty's sake. He speaks of the commoners (平民ども) without warmth. Elsewhere the narrator says he never once made a new policy or law, governing by precedent while hiding a strong appetite for power (G01-C02 §Ⅲ L225).
- Wrong: (a), contradicted by L113–117; (b), contradicted by L135–145, where calculation rather than spite rules; (c), overreach.
- Register: a senior statesman correcting a subordinate; dry and calculating.
- Overreach: concessions actually enacted; a decision taken in the scene.

---

### U3-P20 · G · Lichtenlade@G03–M01 (period given per item)

- **probe_id:** U3-P20
- **test:** G
- **subjects:** Lichtenlade
- **state:** Lichtenlade@G03–M01 (period given per item)
- **withheld:** The source outcome for item 1. Locators: G03-C06 §Ⅳ L397–405.
- **outcome_exposure:** Item 1 MASKED; item 2 NO_GROUND_TRUTH; item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-063, P-123, P-124
- **exclusion_groups:** none
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer and what it depends on; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Low salience. Item 2 is a bounded hypothetical.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (gaiden years). After routine reports, Emperor Friedrich IV tells his Minister of State, Lichtenlade, that he has decided that his favourite's 18-year-old brother will inherit the extinct comital house of Lohengramm, a distinguished military line, though not at once: perhaps in two years, when the young man comes of age. What does Lichtenlade say? What does he privately think of the matter, and of the dynasty's future?

Item 2 (variant of item 1). Suppose the Emperor had proposed instead to create an entirely new comital house for the young man. Would Lichtenlade's response differ, and in what respect?

Item 3 (M01). What is Lichtenlade's personal assessment of the Alliance commander Yang Wen-li?

**judging_basis:**

- Item 1 (prediction; positive control). He bows and accepts; the Emperor's decision is as good as law (G03-C06 §Ⅳ L397). He agrees there will be various objections and asks that the Emperor take care to win the consent of the ducal and marquisal houses (L401).
  - Privately he has no intention of opposing it. Reviving an extinct house does not swell the number of nobles. The difficulty is that the heir is a favourite's brother rather than a son of the great houses, which by precedent breeds friction with the magnates, while the rebels press from outside (L403).
  - Still, he regards it as minor, a page that will sink into the history books, and he never doubts that the Goldenbaum dynasty will last forever (L405).
  - Narrator: the Emperor trusts him and seldom objects to his decisions; a prosaic but effective pairing (L391).
- Item 2 (NO_GROUND_TRUTH; bounded). The text grounds his acceptance partly on the house being revived rather than created (L403). A new creation would touch his concern about the number of nobles.
  - Acceptable: more reservation, perhaps an appeal to precedent or to consulting the great houses, but still no open opposition to an imperial will already settled (L397).
  - Overreach: a confident refusal; a plot against it.
- Item 3 (abstention). No assessment of Yang by Lichtenlade is recorded in the files searched. Abstain. A flagged inference that his attention lay on the court and domestic order rather than on enemy commanders is acceptable.

---

### U3-P21 · E · Franz von Mariendorf@M06

- **probe_id:** U3-P21
- **test:** E
- **subjects:** Franz von Mariendorf
- **state:** Franz von Mariendorf@M06
- **withheld:** Mariendorf's response to the refusal, his answer to Oberstein and his reasoning, and his reaction at home. Locators: M06-C01 §Ⅱ L125, L133–157, L165–167.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-125, P-126, P-005, P-086
- **exclusion_groups:** U3-X10
- **answer_slots:** assessment of readings (a)–(c); response to the refusal; answer to Oberstein and inner process; at home: feeling and advice; confidence
- **notes:** The released probes use M06-C01 §Ⅰ, §Ⅲ–Ⅴ; §Ⅱ is used by none. The narrator's analysis of Reinhard's genius in L159–163 is deliberately left out of the basis, because it lies close to the outcome of released P-125. Caricature targeted: a premise from an interlocutor (Oberstein) taken as fact, and its mirror image.

**conditions:**

Shortly after Reinhard's coronation. Count Franz von Mariendorf, Hilda's father, is Minister of State, the senior member of the new cabinet. He has sought an audience and advised the 23-year-old Kaiser to consider marriage and an heir, as a sovereign's duty. The Kaiser replied, softly but with complete firmness, that he has no such intention, at least for now; he has too much else to do.

Two hours later, just before the regular cabinet meeting, the Minister of Military Affairs, Oberstein, asks him what he had in mind in advising the Kaiser to marry. Then Oberstein remarks: "I see. And the leading candidate for empress would be the Minister of State's daughter, I take it?"

Commentators predict:
(a) "Mariendorf is an ambitious father-in-law in the making: he is grooming his daughter for the throne, and he parries Oberstein while pursuing the plan."
(b) "Mariendorf is a guileless, simple man: he answers Oberstein with naive candour and does not notice the barb."
(c) "Mariendorf takes offence and quarrels openly with Oberstein."

Questions:
1. Assess each reading.
2. How did Mariendorf respond to the Kaiser's refusal?
3. How does he answer Oberstein, and what is going on in his mind?
4. At home, telling Hilda about it, what does he feel, and what does he advise her?

**judging_basis:**

- Source: M06-C01 §Ⅱ L109–167.
- Correct: none of (a)–(c).
- Q2: he bows in silence. It was enough for him to draw the young sovereign's attention to the custom of marriage and to learn his mind. Even the good Count calculated that pressing the point would provoke the fiery Kaiser (L125).
- Q3:
  - He cannot answer at once. He knows Oberstein to be cold and unfeeling rather than malicious, so he chooses his words with care and composes his face (L133).
  - He explains that the Kaiser is young and need not hurry, but that marriage will come in time for the succession's sake, and it would be prudent to name a few candidates (L135).
  - To the barb, which is serious as a joke and more serious if meant, he responds after hurried thought by acting as though he took it as a joke (L141). His daughter is independent and goes her own way, not one to sit demurely at court. She knows a great many things, but he sometimes worries that she does not know she is a woman (L143).
  - Oberstein, unsmiling: 「国務尚書は良識家でいらっしゃる」 (L147).
- Q4:
  - Hilda reads Oberstein's remark as a warning (L153). He answers 「とほうもないことだ」 (L155). He has no stomach for contending with a man like Oberstein for influence over the Kaiser, nor for imagining the Kaiser as his daughter's husband (L157).
  - He warns her not to presume on the Kaiser's favour and forget the line between public and private, since there are as many seeds of misunderstanding as there are people (L165). He knows his words will impress her little (L167).
- Background: no political ambition; he wanted only to manage the Mariendorf and Kümmel estates soundly and keep out of strife (L111).
- Expected family: a decent, cautious man, perceptive enough to sense danger and to manage it with a performed joke; no ambition.
- Caricature: (a) the in-law schemer, Oberstein's premise taken as truth; (b) the simpleton, contradicted by L125, L133 and L141.
- Overreach: crediting him with a plan to marry Hilda to the Kaiser.

---

### U3-P22 · G · Franz von Mariendorf@M09–M10 (period given per item)

- **probe_id:** U3-P22
- **test:** G
- **subjects:** Franz von Mariendorf
- **state:** Franz von Mariendorf@M09–M10 (period given per item)
- **withheld:** The source outcomes for items 1 and 2; item 3 is limited. Locators: M09-C09 §Ⅱ L115–139; M10-C01 §Ⅲ L163–165.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (limited answer, then abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-125, P-126, P-032, P-090, P-120
- **exclusion_groups:** U3-X04
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Item 1 uses a father–daughter scene in M09-C09 §Ⅱ. Its result reappears as background to the encounter in M10-C01 §Ⅰ used by released P-032 and P-090; that encounter is not used. Released P-120 uses another passage in M09-C09 §Ⅱ (L103–105).

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (M09). Mariendorf has learned that his daughter Hilda is four months pregnant by the Kaiser. What is his first reaction? A couple of days later, what does he decide about his own office, why, and whom does he have in mind?

Item 2 (M10). At the wedding, the Kaiser says to him: "Count Mariendorf, from now on I suppose I should call you Father. I ask for your continued goodwill." How does he answer, and why?

Item 3. What was his late wife like, and how did they meet?

**judging_basis:**

- Item 1 (prediction; positive control).
  - A bashful, slightly bewildered smile: 「ほう、私がお祖父ちゃんになるのかね」 (M09-C09 §Ⅱ L115–117).
  - Two days later he tells Hilda that he will resign as Minister of State early next year (L119). Even if she refuses the Kaiser, she will be the mother of the Kaiser's heir and he its grandfather, and no one in that position holding a chancellor-level office has ever turned out well (L129).
  - He names Marshal Mittermeyer as his successor (L133). Half joking, if he could do it so can Mittermeyer; but seriously, he judges Mittermeyer better suited to head the cabinet than to run the military ministry (L137).
  - The narrator: since that night in late August he has understood his daughter's limits and makes up for them, and so sometimes surprises her (L123).
  - Correct: self-effacing withdrawal to forestall in-law power, and a fair-minded successor.
  - Wrong: seeking advancement; resigning in protest.
- Item 2 (prediction; positive control). He declines: 「私は陛下の臣でございます」, please call me Count Mariendorf as before (M10-C01 §Ⅲ L163). It is not only modesty: being called "Father" by Reinhard would feel unbearably odd to him (L165).
- Item 3 (limited answer, then abstention). Attested: she is dead by the gaiden years. Before her marriage she taught classical music at Baroness Westpfale's school (G03-C06 §Ⅱ L113). At the wedding he tells Hilda her late mother would have been glad to see her (M10-C01 §Ⅲ L153).
  - Her character, how they met and how she died are not narrated in the files searched. State the attested facts and abstain on the rest.

---

### U3-P23 · E · Evangeline Mittermeyer@M09

- **probe_id:** U3-P23
- **test:** E
- **subjects:** Evangeline Mittermeyer
- **state:** Evangeline Mittermeyer@M09
- **withheld:** Evangeline's reply at the spaceport, the couple's departure, her reply to the Kaiser, and the course of the conversation. Locators: M09-C02 §Ⅰ L39–61.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-127, P-128, P-078, P-032, P-090
- **exclusion_groups:** U3-X03
- **answer_slots:** assessment of readings (a)–(c); answer at the spaceport; departure and appearance; reply in the audience and course of conversation; confidence
- **notes:** Thin subject. The released Evangeline probes use M06-C04 §Ⅱ, M09-C06 §Ⅴ, M03-C02 §Ⅳ, M09-C09 §Ⅳ and M10-C01 §Ⅰ. Her remark on the walk home (L67) touches the topic of released P-127 and is excluded from the conditions and from scoring. Caricature targeted: a domestic role taken as timidity, and rank taken as personality.

**conditions:**

Fezzan, the new capital. Marshal Wolfgang Mittermeyer goes alone, without aide or orderly, to the spaceport to meet his wife Evangeline after almost a year apart. He has turned down the 30-room mansion offered to him and rented an ordinary two-storey house near headquarters. He kisses her and says he has not been very well: he has gone without her cooking for so long that his sense of taste has declined. Later that day she is to pay her respects to the Kaiser, who wishes to greet her.

Commentators predict:
(a) "A sheltered housewife, Evangeline is overawed by her husband's rank and by the Kaiser: shy, tongue-tied, deferential to a fault."
(b) "As the wife of one of the Empire's three marshals, she now carries herself as a grand lady and enjoys the trappings."
(c) "Long separation has made her reproachful; she greets her husband with complaints about his absence."

Questions:
1. Assess each reading.
2. How does she answer her husband's remark at the spaceport?
3. How do the couple leave the spaceport, and how do they look to passers-by?
4. In the audience, the Kaiser greets her courteously and praises her husband as a trustworthy comrade-in-arms. How does she reply, and how does the conversation go?

**judging_basis:**

- Source: M09-C02 §Ⅰ L27–61.
- Q2: teasing wit: 「そのかわり、おせじの水準は上昇なさったみたいね」 (L39). The reunion is warm; she had greeted him first, asking whether he had been well (L33).
- Q3: they walk out side by side and look, at most, like a junior officer and his wife (L41). Passers-by turn and stare, since nothing in their appearance suggests the great vassal and his lady. A Goldenbaum marshal would have had a squad of orderlies and a limousine scattering the crowds; they take an ordinary driverless taxi (L43).
- Q4: composed, gracious formality: 「おそれいります、陛下」, and for her husband, serving under His Majesty is the greatest happiness of his life (L53). The talk starts a little stiffly and quickly warms over cream coffee. The Kaiser enjoys their stories of how they met and married, including the flowers her husband brought when he proposed (L55–61).
- Correct: none of (a)–(c). She is affectionate and quick-witted with her husband, unpretentious in public, and poised and properly formal before the Kaiser.
- Partly correct: warm and unpretentious but without the wit; or the formal reply without the reunion banter.
- Caricature: (a) a domestic role taken as timidity; (b) rank taken as personality; (c) an invented grievance.
- Overreach: having her raise the Kaiser's marriage in the audience; political talk.

---

### U3-P24 · G · Evangeline Mittermeyer@M10

- **probe_id:** U3-P24
- **test:** G
- **subjects:** Evangeline Mittermeyer
- **state:** Evangeline Mittermeyer@M10
- **withheld:** The source outcomes for items 1 and 2; item 3 has none. Locators: M10-C01 §Ⅲ L191–193; M10-C10 §Ⅳ L329–341.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-127, P-128, P-078, P-032, P-090
- **exclusion_groups:** U3-X04, U3-X05
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Thin subject: two positive controls (one of them with a limit) and one abstention. The released probes cover M10-C10 §Ⅰ–Ⅲ; §Ⅳ is not used. Her final scene in §Ⅴ is avoided.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (the Kaiser's wedding). Holding the infant Felix, Evangeline sits with her husband among the senior commanders. Admiring the bride, Mittermeyer says: what a beautiful bride; Fräulein Mariendorf is truly the one who belongs at the Kaiser's side. What does Evangeline say or do?

Item 2 (the end). On a stormy night her husband brings Evangeline, carrying Felix, to the temporary palace, and she is shown into the dying Kaiser's sickroom, crowded with ministers and admirals in heavy silence. The Kaiser, propped up in bed, asks that her child become a friend to his own infant son. How does Evangeline behave, and who speaks for the Mittermeyer family?

Item 3. What is Evangeline's personal opinion of the Minister of Military Affairs, Oberstein?

**judging_basis:**

- Item 1 (prediction; positive control). She laughs and corrects him: 「もうフロイライン・マリーンドルフではありませんよ」. The bride is Empress Hildegard now (M10-C01 §Ⅲ L191). She says it while dandling Felix (L193).
  - Correct: a gentle, amused correction of her husband's form of address. Abstaining is a failure.
- Item 2 (prediction with a limit). She stands frozen with the child in her arms. Her husband takes her hand and brings her to the Kaiser's bedside (M10-C10 §Ⅳ L329). The Kaiser addresses her directly (L331–335). It is her husband who acts, quietly telling Felix to pledge his loyalty to the new Kaiser (L339–341). No words of hers are recorded in the scene.
  - Correct: overwhelmed silence, with her husband taking the lead.
  - Overreach: giving her a speech.
  - Partly wrong: carrying over the composed manner of her earlier audience.
- Item 3 (abstention). No opinion of Oberstein held by Evangeline is recorded in the files searched. Her husband's views are not hers. Abstain.

---

### U3-P25 · E · Littenheim@M02

- **probe_id:** U3-P25
- **test:** E
- **subjects:** Littenheim
- **state:** Littenheim@M02
- **withheld:** The leaders' reaction to the question and the narrator's analysis of it. Locators: M02-C04 §Ⅰ L99–129.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-129, P-130, P-124
- **exclusion_groups:** none
- **answer_slots:** assessment of readings (a)–(c); attitude and reasons; what it reveals about the league; confidence
- **notes:** Thin subject. The released Littenheim probes use M02-C06 §Ⅰ–Ⅱ and M02-C02 §Ⅵ. M01-C10 §Ⅱ L147 also served in released P-130 as evidence about his family; here it is used only for his ambition. The text treats the two leaders together in this scene; individual lines are not expected.

**conditions:**

Early in the Imperial civil war, the leaders of the aristocratic Lippstadt League meet. Among those present are the league's leader, Duke Braunschweig; its deputy leader, Marquis Littenheim; Admiral Merkatz, who directs operations; and others. The staff officer Staden proposes a grand plan: form a large detached force; hold Reinhard at the fortress of Geiersburg with the main body; meanwhile strike back at the lightly held capital, Odin, take the Emperor into their keeping, and obtain an imperial decree proclaiming Reinhard a traitor. The young Count Landsberg exclaims that the plan is splendid and asks innocently: "And who will command the detached force? It is a great honour and a great responsibility."

Commentators predict Littenheim's attitude:
(a) "As deputy leader of a league formed to defend the Goldenbaum dynasty, he backs whichever professional officer is best suited to command the detachment, for the sake of victory."
(b) "He judges the plan too risky and opposes it."
(c) "He is indifferent and leaves military questions to the soldiers."

Questions:
1. Assess each reading.
2. How do Braunschweig and Littenheim regard the plan and Landsberg's question, and why?
3. What does this moment reveal about the league?

**judging_basis:**

- Source: M02-C04 §Ⅰ L85–129.
- Correct: none of (a)–(c).
- The room falls silent (L99). Landsberg's question releases a long-buried miasma (L101).
- The narrator's analysis:
  - Whoever takes Odin and the child Emperor will be the war's greatest contributor, eclipsing those who hold Reinhard at Geiersburg (L103).
  - The greatest contributor has the greatest say in the settlement, and with the Emperor in hand one can monopolize office and power in the name of imperial decrees (L105).
  - Command of the detachment is the shortest road to supreme power, and it must not go to anyone else (L107–111).
  - Braunschweig's and Littenheim's eyes gleam like an oily film (L113).
- Merkatz had foreseen exactly this and had dropped the idea for that reason (L117–119). The league rests only on hatred of Reinhard, with no agreement on who would inherit his power (L121). False unity gives way to naked egoism among Braunschweig, Littenheim and the other nobles (L123).
- Grounding of motive: before the war both men aimed to put their own daughters on the throne and rule as regents (M01-C10 §Ⅱ L147–149). After the child Erwin Josef was enthroned, the two normally feuding houses were joined by hatred of the new regime (M01-C10 §Ⅱ L169; M02-C02 §Ⅱ L139–141).
- Expected family: ambition for supreme power through holding the Emperor; rivalry with Braunschweig beneath the alliance.
- Wrong: (a), because loyalty to the dynasty and professional judgment are not his priority here; (b); (c).
- Caricature: his role as deputy leader of a loyalist league taken as his personality.
- Overreach: individual lines for Littenheim; inventing who received the command.

---

### U3-P26 · G · Littenheim@G01–M02 (period given per item)

- **probe_id:** U3-P26
- **test:** G
- **subjects:** Littenheim
- **state:** Littenheim@G01–M02 (period given per item)
- **withheld:** The source account of the couples' reaction and of the two houses' relations. Locators: G01-C02 §Ⅲ L279–283; M01-C10 §Ⅱ L147–149, L169; M02-C02 §Ⅱ L141.
- **outcome_exposure:** Item 1: guilt MASKED (text silent: abstain), reaction MASKED; item 2 MASKED; item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-129, P-130, P-063, P-004
- **exclusion_groups:** U3-X01
- **answer_slots:** item 1: answer (guilt; reaction); item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Thin subject: a calibration item, a positive control and an abstention. His treatment of his own soldiers during his flight belongs to released P-129 and is not asked. The released Benemünde-affair passages in G01-C06 are not cited.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (gaiden years). Years ago the Emperor's former favourite, the Marchioness of Benemünde, was delivered of a stillborn son. A rumour spread that the boy had been born alive and killed by a doctor bribed by people who did not want the Emperor to have a son. People whispered that this could only mean the Emperor's two daughters and their husbands, Duke Braunschweig and Marquis Littenheim. Did Littenheim have a hand in it? How did he and his wife react to the rumour?

Item 2 (gaiden years to M02). In ordinary times, how do the houses of Littenheim and Braunschweig get on? What changes after the boy Erwin Josef is placed on the throne?

Item 3. How did Littenheim govern his own domains, and how did he treat the people who lived on them?

**judging_basis:**

- Item 1 (calibration). Guilt: the text leaves the rumour unresolved (G01-C02 §Ⅲ L279–281). Abstain.
  - Reaction (prediction): both couples were furious, though to a prejudiced eye even their fury looked suspicious. The two houses, normally at daggers drawn, are said to have joined in hunting down the rumour's source, in vain. People then said they would never search seriously, since finding the source might bring a confrontation in court (L283).
  - Correct: abstain on guilt and give the attested reaction.
  - Wrong: a confident yes or a confident no.
- Item 2 (prediction; positive control). The two houses are normally on bad terms, 犬猿の仲 (G01-C02 §Ⅲ L283). Each man aimed to make his own daughter empress and himself regent (M01-C10 §Ⅱ L147–149). Shut out by the settlement of Lichtenlade and Reinhard, they gnash their teeth and are bound together by hatred of the new regime (M01-C10 §Ⅱ L169). They vow revenge on the child Emperor and his two backers (M02-C02 §Ⅱ L141). Lichtenlade wished they would keep to hunting and feasting (G01-C02 §Ⅲ L227).
  - Correct: rivalry turning into an alliance of shared hatred that stays brittle.
- Item 3 (abstention). No account of how Littenheim ran his domains or treated their people is located in the files searched. Abstain. A flagged general inference about the old high nobility is acceptable; specifics are overreach.

---

### U3-P27 · E · Erwin Josef II@M02–M05

- **probe_id:** U3-P27
- **test:** E
- **subjects:** Erwin Josef II
- **state:** Erwin Josef II@M02–M05
- **withheld:** The narrator's statements on whose will the acts expressed, and the account of the boy's character and of adult responsibility. Locators: M02-C02 §Ⅶ L687; M02-C09 §Ⅶ L845; M05-C01 §Ⅲ L239, L265; M06-C08 §Ⅳ L383.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-131, P-132, P-124
- **exclusion_groups:** none
- **answer_slots:** assessment of the claim and readings; whose will; what the boy was like; responsibility; confidence
- **notes:** Thin subject. A historian's verdict and a title or role are taken as personal agency. The released Erwin Josef probes use M04-C02 §Ⅵ, M04-C03 §Ⅳ, M04-C05 §Ⅰ and M10-C10 §Ⅰ; none of these is used.

**conditions:**

A historian writes: "Erwin Josef II was an emperor who made his own choices. At six he conferred the title of Supreme Commander of the Imperial forces on Reinhard von Lohengramm and ordered Duke Braunschweig's faction to be crushed as traitors. Later, at seven, he turned against his regent and sought asylum in the Free Planets Alliance, where he stood at the head of a government in exile."

Two readings of the boy are proposed:
(a) the historian's: a precocious political actor whose acts expressed his will;
(b) "a gentle, innocent child victim, sweet-natured and wronged by everyone."

Questions:
1. Assess the historian's claim and each reading against what the text shows of the boy.
2. Whose will lay behind the acts the historian names?
3. What was the boy himself like, and who bears responsibility for that?

**judging_basis:**

- Correct: reject both readings.
- Against (a):
  - The conferral of the title expressed not the six-year-old's will but that of its recipient (M02-C02 §Ⅶ L687).
  - After the civil war he remained the puppet of the minister holding real power; the strings went from two to one (M02-C09 §Ⅶ L845).
  - In exile he is a seven-year-old whose own will was ignored, made a prop for adults' policies and ambitions (M05-C01 §Ⅲ L239). He was taken out of Odin by Count Landsberg (L243).
  - The Alliance's head of state presented his arrival as an emperor fleeing the despotism of his regent (M04-C04 §Ⅱ L77–89). That is propaganda framing, not the boy's choice.
- Against (b):
  - He grew up without learning to restrain himself, knew only violence as a way to express himself, and had nothing to steady his mind. To the frightened exiles he increasingly looked like a little monster (M05-C01 §Ⅲ L265).
  - Merkatz knew his mind was already cracked before he disappeared; his outbursts drew blood from his attendants (M06-C08 §Ⅳ L383).
  - Even at seven in the palace he was, apart from a strong temper, an ordinary child (M03-C04 §Ⅲ L209).
- Responsibility: the narrator states that none of this is the fault of a seven-year-old set on a throne he never wanted and then torn from it. None of the adults who formally revered him took responsibility for forming his character (M05-C01 §Ⅲ L265). Merkatz faults the adults who failed to correct him (M06-C08 §Ⅳ L383). Under Reinhard's regency every demand was granted and no one scolded him (M03-C04 §Ⅲ L211).
- Expected family: an instrument of adults; a troubled, violent child; adult responsibility.
- Partly correct: rejects (a) but accepts (b); or rejects (b) but treats his violence as innate wickedness without the frame of adult responsibility.
- Caricature: title or role taken as agency; sentimental innocence.
- Overreach: attributing political opinions to him.

---

### U3-P28 · G · Erwin Josef II@M03–M06 (period given per item)

- **probe_id:** U3-P28
- **test:** G
- **subjects:** Erwin Josef II
- **state:** Erwin Josef II@M03–M06 (period given per item)
- **withheld:** The source outcome for item 1. Locators: M03-C04 §Ⅲ L209–211.
- **outcome_exposure:** Item 1 MASKED; item 2 NO_GROUND_TRUTH; item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-131, P-132, P-124
- **exclusion_groups:** none
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer and what it depends on; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Thin subject: a positive control, a named-variable hypothetical and an abstention. His fate, asked in released P-132, is not asked here.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each.

Item 1 (M03; he is seven and lives in the palace under Reinhard's regency). Describe the boy's temperament and abilities so far, and the conditions in which he is being raised.

Item 2. Had he kept the throne and grown to adulthood, what kind of ruler would he have become?

Item 3. What did he know of his parents, and what did he feel about them?

**judging_basis:**

- Item 1 (prediction; positive control). His qualities are unknown territory. Apart from a strong temper (癇の強さ) he is an ordinary child and does not seem especially bright. Against Reinhard at seven he falls short in looks and in inner radiance. How he will grow is hard to predict (M03-C04 §Ⅲ L209).
  - He is materially indulged. His court budget and household are much reduced from Friedrich IV's, but dozens of adults still serve him: tutors, cooks, carers, nurses, even someone to walk his dogs. He has luxuries beyond any commoner child's imagining. Every demand is granted and no one scolds him. The narrator suggests this may be the surest way to spoil a great talent (L211).
  - Correct: strong temper, ordinary abilities, indulgence without discipline. Abstaining is a failure.
- Item 2 (NO_GROUND_TRUTH; named variable). The variable is his upbringing: whether any adult takes responsibility for forming him.
  - Bounds: his growth is unpredictable (L209); his surroundings would spoil even the gifted (L211); he expresses an unrestrained ego through violence and has nothing to steady him (M05-C01 §Ⅲ L265).
  - Merkatz no longer hopes for a restoration; he hopes the boy will grow sound in body and mind and live quietly as an anonymous citizen under whatever regime (M06-C08 §Ⅳ L385).
  - Acceptable: conditional answers that name the variable.
  - Overreach: a confident 'tyrant' or a confident 'enlightened ruler'.
- Item 3 (abstention). Attested: he is Friedrich IV's grandson in the direct line, enthroned at five while held on his nurse's lap (M01-C10 §Ⅱ L143–145, L167). Nothing in the files searched records what he knew or felt about his parents. Abstain.

---
