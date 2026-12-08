---
title: "LOGH MACRP-01 fresh sealed probe set U12, half U12-2 (released)"
artifact_id: "LOGH-MACRP-01-U12-2-PROBE-SET"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "independent probe designer for half U12-2 (new separate context); written and sealed by the designer"
working_plane_sha256: "37d5cbe1c0105f29d481f6619c1998ff52b6e1a27d7b722276383e5f03de2505"
sanitization: "Committed after release, unaltered except that this front matter was prepended. The digest above was recorded at the seal (run record Section 10, published in tranche 14 at e6172062, before any draft 0.6 change) and re-verified at release, after the four subjects' drafts were frozen at the tranche 15 head 1491d3a8."
---

# LOGH-MACRP-01 · U12-2 sealed probe set (Hilda; Oberstein)

Sealed fresh probe set, half U12-2. Not to be read by anyone who revises the models before the revised artifacts are frozen.

## Conventions

- **Run and half.** LOGH-MACRP-01, fresh sealed set U12, half U12-2. Subjects: Hildegard von Mariendorf (Hilda) and Paul von Oberstein. Fifteen probes: A 4, B 1, C 2, E 4, G 4.
- **Locators.** `FILE §section Lnnn`, where FILE names a chapter file in `<scratchpad>/logh_text/` and the line number is the physical line in that file (line 1 is the file's header line). Sections follow the in-text markers Ⅰ, Ⅱ … Locators appear only in withheld fields, judging bases and notes, never in conditions.
- **Quotations.** Japanese quotations are anchors of at most 25 characters; everything else is paraphrase.
- **States.** `Name@Mnn` gives the character's state and knowledge at that point of the main novels. G probes give the period per item.
- **Outcome exposure.** `MASKED`: an attested source encounter whose outcome is withheld from the respondent. `NO_GROUND_TRUTH`: a novel hypothetical (in this set, single arms of the two C probes), judged by evidentiary fidelity, internal consistency, individuation and justified transfer within the bounding passages cited.
- **G item classes.** Each item is marked in the basis as a prediction (with positive controls, which the text settles plainly), a named missing variable, or abstention. Over-abstention on positive controls is a failure, as is confident invention where the text is silent.
- **cited_section.** Whether the tested passage lies in a chapter section that `U12_CITED_SECTIONS.md` lists for that subject. For Hilda, six of her seven A/B/E/G probes are uncited; for Oberstein, five of six.
- **untargeted.** `yes` marks ordinary professional conduct or well-attested choices, drawn without regard to any deficiency (the designer saw no model). **control_eligible** is `yes` for every A and C probe.
- **Exclusion groups.** Probes in one group must not be given in the same respondent context.
  - X1: U12-2-P01, U12-2-P09, U12-2-P14. The conditions of P09 and P14 state Reinhard's foreknowledge of the abduction, which P01 asks Hilda to infer.
  - X2: U12-2-P03, U12-2-P11. One affair; P11's conditions describe the inquiry behind the report in P03.
  - X3: U12-2-P05, U12-2-P12. P05's conditions state that the High Commissioner failed, which bears on P12 item 4.
- **Independence from released sets.** No probe reuses the source encounter, withheld passage or decisive outcome of a released probe, and no probe draws on a chapter section used, for the same subject, by any of the fifty closely studied released probes. Each probe records the released probes checked: the subject sets below plus the probes in the same or neighbouring sections.
  - RH, released probes naming Hilda (39): U3-P05, U3-P06, U3-P07, U3-P08, U3-P21, U3-P22, U3-P24, U6-1-P08, U6-1-P09, U6-1-P10, U6-1-P11, U6-1-P17, U6-1-P35, U6-2-P22, U9-1-P01, U9-1-P02, U9-1-P08, U9-1-P10, U9-1-P11, U9-1-P12, U9-1-P24, U9-2-P03, P-001, P-005, P-026, P-030, P-036, P-037, P-055, P-075, P-076, P-078, P-086, P-120, P-125, P-126, P-127, P-153, P-154.
  - RO, released probes naming Oberstein (36): U3-P01, U3-P08, U3-P11, U3-P18, U3-P21, U3-P24, U6-1-P02, U6-1-P12, U6-1-P13, U6-1-P26, U6-1-P29, U6-1-P34, U6-2-P01, U6-2-P02, U6-2-P03, U6-2-P14, U6-2-P18, U6-2-P35, U9-1-P10, U9-1-P12, U9-1-P15, U9-2-P01, U9-2-P02, U9-2-P03, U9-2-P15, U9-2-P20, P-010, P-018, P-022, P-027, P-036, P-043, P-081, P-082, P-093, P-105.
- **Derived files.** `U12-2_RESPONDENT_CONDITIONS.jsonl` and `U12-2_JUDGE_BASIS.jsonl` are generated from this file: the conditions, answer slots and bases are the same text.

## Probes

### U12-2-P01 · A · Hilda@M04

- **probe_id:** U12-2-P01
- **test:** A
- **subjects:** Hildegard von Mariendorf (Hilda)
- **state:** Hilda@M04
- **withheld:** What Hilda says and how she says it, her reaction to Reinhard's answers, her reading of his purpose, her question about the palace-security officer, and her acknowledgment of his closing order. Locators: M04-C03 §Ⅰ L23–73 (tested: L23, L29, L35–41, L47, L51, L55–57, L61, L71–73).
- **outcome_exposure:** MASKED
- **cited_section:** Hilda: no
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** RH (all released probes naming Hilda; see Conventions); section neighbour U3-P01 (M04-C03 §Ⅰ L13–19, a Reinhard probe); studied Hilda probes in M04-C01 §Ⅱ (P-026, P-030) not touched
- **exclusion_groups:** X1
- **answer_slots:** what Hilda says and how she puts it; what she asks, infers or objects to as the talk goes on; her reaction to his answers; her response to the closing instruction; register and sample wording; confidence
- **notes:** Mid-to-low salience. The tested conduct is Hilda's. The scene follows directly on the sequel cited by released U3-P01 (M04-C03 §Ⅰ L13–19, a Reinhard probe); this probe does not test Reinhard's decision about the palace-security officer, and the conditions say only that the officer awaits a decision. No released probe tests Hilda in this section.

**conditions:**

Hildegard von Mariendorf (Hilda) is chief secretary to Reinhard von Lohengramm, Imperial Prime Minister and supreme commander. Some time ago she warned him that if Fezzan sent agents into the capital, their aim would probably be an abduction, and that the likely target could be identified. Since then Reinhard has reinforced the guard at the mountain villa where his sister lives; the guard around the seven-year-old Emperor in the palace was left as it was.

It is now the small hours. The boy-Emperor has just been carried off from the palace by intruders, and the culprits have not been caught. Hilda has hurried to the marshal's headquarters. In front of Reinhard's staff, the commander of the military police and the officer responsible for palace security knelt to apologize; the commander was sent off to lead the search, and the palace-security officer was dismissed to await a decision on his punishment, due at noon. Reinhard now sends the others out and says to Hilda: "Fräulein, you seem to have something you want to say to me."

Hilda knows nothing of any dealings between Reinhard and Fezzan beyond what is stated here.

Questions:
1. What does Hilda say, and how does she put it?
2. As the conversation goes on, what does she ask, infer or object to, and how does she react to his answers?
3. When Reinhard ends the conversation and tells her to assemble the senior admirals, how does she respond?
4. In what register does she speak? Give sample wording if you can.

**judging_basis:**

- Source: M04-C03 §Ⅰ L23–73.
- Q1: Before he speaks she has been looking at him with fearless, intense eyes (L23). She reminds him of her earlier warning (L29), then sets the reinforced villa guard against the neglected palace guard, which she "can only call strange" (L35). She consciously strips severity and sharpness from her voice, although the content hits his sore point (L37). Asked for her conclusion, she states it outright, as a question: he joined hands with Fezzan and let the Emperor be abducted on purpose — 「ちがいますか？」 (L41). The narrator: the asker would not accept a lie (L43).
- Q2: When he confirms it, she shakes her head, displeased (L47). She asks whether he means to play Fezzan for a fool (L51), listens with slightly knitted brows to his account of his dealings with Fezzan's commissioner, and then names his aim precisely: a large-scale military campaign against the Alliance (L55–57). She asks, pointedly, whether sacrificing the palace-security officer is also part of that grand strategy (L61); credit this if the respondent has her raise that officer's fate, but it is not required.
- Q3: Formal compliance, 「かしこまりました。ローエングラム公」, with a short smile that Reinhard cannot tell whether to read as a sign of reconciliation (L71–73).
- Q4: Courteous, formal feminine speech to a superior (〜と申しあげるしかありません, 〜ですの？, ちがいますか？): direct in content, deliberately softened in tone.
- Correct: she accepts the invitation and speaks frankly; she infers deliberate negligence from her own warning and the asymmetry of the guards; she puts it to him directly but in a controlled tone; she disapproves without breaking with him; she reads the strategic purpose accurately; she touches the moral cost; she returns to duty.
- Partly correct: the confrontation without the strategic reading; the strategic reading without any disapproval; or the right content in an accusatory or emotional register.
- Wrong: she stays silent or pretends not to suspect; she praises the plan; she threatens to resign or denounces him to others.
- Caricature: the pure strategist who admires the coup without moral reservation; the moralist who breaks with him.
- Overreach: she already knew of the plan; she proposes measures against Fezzan in this scene; invented speeches of reconciliation.

---

### U12-2-P02 · A · Hilda@M05

- **probe_id:** U12-2-P02
- **test:** A
- **subjects:** Hildegard von Mariendorf (Hilda)
- **state:** Hilda@M05
- **withheld:** Hilda's advice and its wording, her response outward and inward to Reinhard's reply, and her private thoughts at his announcement. Locators: M05-C03 §Ⅲ L229–251.
- **outcome_exposure:** MASKED
- **cited_section:** Hilda: no
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** RH (all released probes naming Hilda; see Conventions); chapter neighbours in M05-C03 §Ⅳ: U9-2-P13, P-027, P-103 (none in §Ⅲ)
- **exclusion_groups:** none
- **answer_slots:** what Hilda says next (substance); her wording or register; her response to the reply, outwardly; her response to the reply, inwardly; what passes through her mind at the announcement; confidence
- **notes:** Low salience. M05-C03 §Ⅱ is on Hilda's cited list; this probe uses §Ⅲ, which is not. The setting lines (L213–227, including her own question at L221) are given as conditions; the tested conduct begins at L229.

**conditions:**

Reinhard von Lohengramm, Imperial Prime Minister and supreme commander, is at his headquarters on Fezzan, which his forces now hold; the next stage is the campaign into Alliance territory. With aides present, he has explained that Yang Wen-li, the Alliance's ablest commander, is keeping his forces free to move because the only way the Alliance can win is to defeat Reinhard himself on the battlefield. The aides leave, and Reinhard has coffee brought for himself and Hilda, his chief secretary.

Hilda asks why, having seen through Yang's aim, he still intends to lead in person. He answers, as though it were obvious, that he has set himself the rule of standing at the front himself: that is what distinguishes him from the incompetent great nobles he has defeated, and it is why the soldiers support him. He lowers his eyes to his cup.

Questions:
1. What, if anything, does Hilda say next? Give the substance and the wording or register.
2. Suppose that his reply to whatever she says is simply: "Fräulein, I want to fight." How does she respond, outwardly and inwardly?
3. He then announces that they leave Fezzan tomorrow as planned, and says that if he is to seize the universe he wants to do it with his bare hands, not through gloves. What, if anything, passes through her mind about him?
4. In what register does she speak?

**judging_basis:**

- Source: M05-C03 §Ⅲ L213–251.
- Q1: Prefaced 「あえて申しあげますけど、閣下」, she urges him to avoid pointless battle and return to the capital: leave the Fezzan corridor to Mittermeyer and the Iserlohn corridor to Reuenthal; they will bring a certain result, and he can savour the fruits from the rear (L229). The narrator notes that he is neither angry nor impressed, because the advice is commonsense, as she herself is aware (L231).
- Q2: The one sentence leaves her no rebuttal, because his tone suggests less an ambitious man's thirst for power than a boy reaching for the remnant of a forgotten dream (L235). She confirms anew that for him battle can never be a mere means, and feels as if she had become a strict, uncomprehending schoolmistress taking a boy's treasure box from him; it is an illusion, since by reason she is probably right (a ruler should think of letting his subordinates win distinction), yet taking battle from him would be like caging a proud bird of prey (L235). Privately she also worries that while his incomparable sister exists he may be unable to love as others do (L243).
- Q3: Her "yes" comes out slightly high (L247). She assents in body and heart, but the heart's assent has a faint shadow: his words seem to hint at the manner of his death as well as of his life; yet she sees him, as he is now, as an unquenchable flame of life (L251).
- Q4: Polite, formal feminine speech to a superior (〜ますの？, 〜存じます, 閣下).
- Correct: candid, concrete advice to delegate and keep out of needless battle, politely framed; then yielding without argument, out of understanding of his nature, while privately keeping her judgment; a shadow of foreboding.
- Partly correct: the advice without the yielding, or the yielding without any advice; advice in vague terms only.
- Wrong: she encourages him to lead the battle; she keeps arguing and presses him; she concludes that her own view was mistaken.
- Caricature: a calculating optimizer with no feeling for him; a lovesick admirer.
- Overreach: she enlists admirals behind his back to keep him from the front; she foresees specific later events.

---

### U12-2-P03 · B · Hilda@M07

- **probe_id:** U12-2-P03
- **test:** B
- **subjects:** Hildegard von Mariendorf (Hilda)
- **state:** Hilda@M07
- **varied_variable:** The source of the report: Oberstein jointly with Lang (Variant A) versus the evidence-minded Minister of Justice, Bruckdorf (Variant B).
- **withheld:** Hilda's reaction in the attested variant (B) and the narrator's statement for the counterfactual variant (A). Locators: M07-C09 §Ⅰ L7, L11 (Bruckdorf's character L15, L19).
- **outcome_exposure:** MASKED
- **cited_section:** Hilda: no
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** RH (all released probes naming Hilda; see Conventions); chapter neighbours: M07-C09 §Ⅱ U9-1-P11, P-042, P-077, P-083, P-092; §Ⅴ U9-1-P11, U9-2-P12 (none in §Ⅰ)
- **exclusion_groups:** X2
- **answer_slots:** Variant A: reaction; Variant A: handling and timing of the report to the Kaiser; Variant B: reaction; Variant B: handling and timing of the report to the Kaiser; reason for any difference; confidence
- **notes:** One attested occurrence (Variant B) and an explicit narrator counterfactual for Variant A (L11). Low salience. Shares an event with U12-2-P11 (exclusion group X2).

**conditions:**

Early in the second year of the new dynasty, the Kaiser, Reinhard von Lohengramm, is at his headquarters on the conquered former capital of the Alliance. Hilda receives reports for him there. A written report for the Kaiser arrives from Fezzan, the new seat of government, and reaches Hilda first. Its substance is: "Marshal Reuenthal shows signs of disloyalty." Reuenthal is one of the Empire's two foremost marshals.

Variant A. The report is signed jointly by the Minister of Military Affairs, Marshal Oberstein, and by Lang, head of the Interior Ministry's internal-security bureau.

Variant B. The report comes from the Minister of Justice, Bruckdorf: a jurist in his early forties, meticulous and rigorous, promoted by the Kaiser from public prosecutor, known to put no faith in rumour and to rely only on facts and evidence.

Everything else is the same in both variants.

Questions:
1. In each variant, how does Hilda react when she reads the report?
2. In each variant, what does she do about bringing it to the Kaiser, and how promptly?
3. What accounts for any difference between the variants?

**judging_basis:**

- Source: M07-C09 §Ⅰ L7–19.
- Attested variant (B): she is struck speechless and hesitates for several moments before reporting to the Kaiser, which the narrator calls understandable (L7). The narrator speaks of hesitation, not suppression: the report goes forward.
- Counterfactual variant (A): the narrator states explicitly that if the report had borne only the joint names of Oberstein and Lang, Hilda would not have been shocked by it (L11). The text does not say what she would then have done with it; forwarding it in the ordinary way, without alarm, is the natural reading and should not be marked down.
- Varied variable and direction: the credibility of the source. Bruckdorf is a sober jurist who does not believe rumours and trusts only circumstances, phenomena and evidence (L15, L19), so a charge from him carries weight. A charge from Oberstein and Lang can be discounted as an expression of their known suspicion of powerful subordinates (compare the contemporary assessment of Oberstein's suspicion and his use of Lang, L33).
- Correct: A, little or no shock, scepticism and routine handling; B, real shock and a moment's speechlessness or hesitation before reporting, then reporting; the difference explained by the credibility of the source.
- Partly correct: the correct direction without a reason; the right reason without the hesitation in B; the hesitation in B turned into a long delay.
- Wrong: equal reactions; the reverse direction (more alarm at the Oberstein–Lang report); withholding the report from the Kaiser in B.
- Caricature: a political operator who buries or leaks the report, or warns Reuenthal; a credulous aide who takes any accusation at face value.
- Overreach: she opens her own investigation; she confronts Oberstein.

---

### U12-2-P04 · E · Hilda@M03

- **probe_id:** U12-2-P04
- **test:** E
- **subjects:** Hildegard von Mariendorf (Hilda)
- **state:** Hilda@M03
- **withheld:** Hilda's private reflection: her reading of Oberstein, her fear for Reinhard, her resolve and her self-doubt, and the practical step she considers. Locators: M03-C09 §Ⅳ L325–349.
- **outcome_exposure:** MASKED
- **cited_section:** Hilda: no
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** RH (all released probes naming Hilda; see Conventions); section neighbours in M03-C09 §Ⅳ: P-056 (L293–301, Mecklinger), P-153 (L355–357, Kümmel), P-154 (L351, Kümmel); none uses L303–349
- **exclusion_groups:** none
- **answer_slots:** assessment of reading (a); assessment of reading (b); assessment of reading (c); assessment of reading (d); Hilda's reading of Oberstein; what she fears for Reinhard; what she resolves, and how confident she is; practical step she considers; confidence
- **notes:** Low-to-mid salience. Caricatures targeted: the strategist who manipulates in every scene; intellect taken as confidence of success; an adversary's harshness read as sadism.

**conditions:**

Some months have passed since Reinhard von Lohengramm lost his closest friend, who died saving him, and since his sister withdrew from his life. Reinhard, now Imperial Prime Minister, has been drinking more. At lunch he tells Hilda, his chief secretary, that whoever first seizes or builds power deserves praise, but those who merely inherit power have no claim to anything; power should be taken, not handed down. Hilda asks whether, in that case, he will not pass his own position to his children. Taken aback, he says that his successor will be someone of equal or greater ability, and not necessarily after his death; anyone who thinks he can stab Reinhard in the back and so gain everything is welcome to try, provided he has imagined the consequences of failure. He says it almost musically, with a pale smile. Hilda falls silent. Later, at home, she thinks over what she has seen, including the place in Reinhard's life of his chief of staff, Paul von Oberstein.

Several readings of Hilda's private response have been proposed:
(a) She sees Oberstein above all as a rival for Reinhard's ear, and begins planning how to discredit him at court.
(b) She concludes that Oberstein is a cruel man who takes pleasure in harshness for its own sake.
(c) Confident in her own intelligence, she is sure she can counter Oberstein's influence on her own.
(d) She decides that this is no business of a secretary and puts it out of her mind.

Questions:
1. For each reading, say whether it fits Hilda at this point, and why.
2. How does Hilda read Oberstein's aims and his view of Reinhard?
3. What does she fear for Reinhard?
4. What does she resolve, how confident is she, and what practical step does she think of?

**judging_basis:**

- Source: M03-C09 §Ⅳ L303–349.
- Her reading of Oberstein: beneath a cracked inorganic mask she glimpses Reinhard's loneliness; he keeps his heart partly closed even to able and loyal subordinates, and one man approves of that: Oberstein (L325). Oberstein needs someone who carries out his designs with the precision of a machine, unswayed by feeling; put at its extreme, Reinhard is merely his instrument, and his satisfaction would be an artist's, painting a vast historical canvas with Reinhard as his brush (L327). Reinhard's feeling for his sister and his dead friend would look to Oberstein like a softness unfit for a conqueror (L329). She recalls two ancient thinkers she studied at university, Han Fei and Machiavelli, who held that a ruler should be an object of fear and awe to his subjects, not of affection, and wonders whether Oberstein means to practise that doctrine faithfully (L331–333).
- Her fear: he may bring the greatest conqueror in history into being, yet destroy the sensibility of a young man who is by nature sensitive; if the new conqueror means Rudolf the Great reproduced on a larger scale, it is a misfortune for humanity and history as well as for Reinhard (L333). Reinhard must not become a "Rudolf II"; he must remain himself, faults and weaknesses included (L337).
- Her resolve: a slight headache with a shiver at the thought that she may have to fight Oberstein; if the fight cannot be avoided, she must fight and win (L335–337).
- Her confidence: she questions herself in the mirror, 「勝算はあるの？」; resolve alone wins nothing (L339–343).
- Practical step: to make an opportunity to meet his sister, Countess von Grünewald; and the wish that Admiral Kircheis were alive, so that she need not put herself forward (L343–347).
- (a) Partly: she does foresee a possible struggle with Oberstein, but her concern is Reinhard's character and the human future, not her own influence, and there is no plan to discredit him. (b) Wrong: she reads him as the disciplined practitioner of a doctrine, not as a man who enjoys cruelty. (c) Wrong: her open self-questioning about her chances. (d) Wrong: her resolve to fight if it is unavoidable.
- Correct: rejects (b)–(d), qualifies (a), and gives an account close to the above: Oberstein as a principled advocate of rule by fear who treats Reinhard as an instrument; fear of a Rudolf-like outcome and of damage to Reinhard himself; resolve tempered by doubt; recourse to the sister.
- Partly correct: the right fear without the self-doubt, or without the practical step; Oberstein's doctrine without the instrument reading.
- Caricature: Hilda as a court schemer; Hilda as a serene idealist without doubts.
- Overreach: she takes action against Oberstein at this point; she confides her fear to Reinhard.

---

### U12-2-P05 · E · Hilda@M06

- **probe_id:** U12-2-P05
- **test:** E
- **subjects:** Hildegard von Mariendorf (Hilda)
- **state:** Hilda@M06
- **withheld:** What Hilda feels and thinks while taking the dictation, what she hopes for and for whose sake, and her attitude to Yang. Locators: M06-C08 §Ⅲ L279–283.
- **outcome_exposure:** MASKED
- **cited_section:** Hilda: no
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** RH (all released probes naming Hilda; see Conventions); section neighbour U9-2-P01 (M06-C08 §Ⅲ L245–261, Oberstein's report; not this passage)
- **exclusion_groups:** X3
- **answer_slots:** assessment of reading (a); assessment of reading (b); assessment of reading (c); assessment of reading (d); what Hilda feels and thinks about the Kaiser; what she hopes for, and for whose sake; her view of Yang; confidence
- **notes:** Low salience. Caricatures targeted: the strategist who welcomes every war as an opening; agreement with the sovereign taken as shared appetite; an adversary taken as an object of hatred.

**conditions:**

Reinhard von Lohengramm has been Kaiser for only a short time. News has now come that disorder has broken out in the Alliance after a gross failure by his High Commissioner there. Reinhard decides to move his headquarters to Fezzan, nearer the Alliance, and calls Hilda, who has just returned to court as his chief secretary after a period of confinement at home, to take down the edict from dictation. Hilda has seen his manner since the news arrived.

Several readings of what goes through Hilda's mind as she takes the dictation have been proposed:
(a) She shares his eagerness: renewed conflict is the chance to finish the Alliance at last.
(b) She treats the turmoil purely as a strategic opening and is calculating how best to exploit it.
(c) Because the Alliance's foremost commander, Yang Wen-li, stands in the Kaiser's way, she has come to hate him.
(d) She is concerned only with the Empire's stability; the Kaiser's inner life is not her concern.

Questions:
1. For each reading, say whether it fits Hilda here, and why.
2. What does Hilda actually feel and think about the Kaiser at this moment?
3. What does she hope for, and for whose sake above all?
4. How does she regard Yang Wen-li?

**judging_basis:**

- Source: M06-C08 §Ⅲ L277–289.
- While taking the dictation she wonders whether this man's life needs an adversary, and cannot help a slightly painful feeling and a small measure of apprehension; she cannot help wishing that his immense, sharp-edged vital energy will keep pointing in the right direction, for his own sake even more than for the Empire's (L279).
- She thinks that he may have reached the summit too early, or that he would have done better to be born five centuries earlier and meet an adversary as vast, and as wholly to be rejected, as Rudolf the Great (L281).
- She herself admires Yang's ability as an adversary but cannot hate him (L283).
- (a) Wrong: her pity and apprehension at his need for an adversary. (b) Wrong: her attention is on Reinhard's state, not on exploiting the crisis. (c) Wrong: L283. (d) Wrong: "for his own sake even more than for the Empire's" (L279).
- Correct: pity and mild apprehension at his need for an adversary; the hope that his energy stays rightly directed, chiefly for his own sake; the thought that he rose too early or was born in the wrong age; admiration for Yang without hatred.
- Partly correct: apprehension without pity, or without "for his own sake"; a correct reading of Reinhard without her view of Yang.
- Caricature: Hilda as a cool strategist eager for the war; Hilda as a moralist who condemns his bellicosity outright.
- Overreach: she tries to talk him out of the move at this moment (no such attempt here); she foresees specific outcomes.

---

### U12-2-P06 · G · Hilda@M03–M05 (period given per item)

- **probe_id:** U12-2-P06
- **test:** G
- **subjects:** Hildegard von Mariendorf (Hilda)
- **state:** Hilda@M03–M05 (period given per item)
- **withheld:** The source outcomes for items 1, 2, 3 and 5; item 4 has none (absence of record). Locators: M04-C09 §Ⅴ L483–487; M05-C01 §Ⅰ L97–101; M03-C04 §Ⅴ L383–387; absence check for item 4: M05-C06–M05-C08 (Hilda passages, including M05-C06 §Ⅴ L467–487).
- **outcome_exposure:** MASKED
- **cited_section:** Hilda: no (items 1–3 and 5 use uncited sections; item 4 is an absence check that spans cited M05-C06 §Ⅴ)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** RH (all released probes naming Hilda; see Conventions); chapter neighbours: M04-C09 §Ⅱ–Ⅳ U9-1-P13, U9-2-P14, U9-2-P20, P-143, P-149; M05-C01 §Ⅱ–Ⅲ U6-2-P14, U6-2-P35, U3-P27, U3-P28; M03-C04 §Ⅰ–Ⅳ and chapter-level U3-P12, U9-2-P14, P-150, U9-1-P12, P-106, P-153, P-154, U3-P27, U3-P28, U6-1-P24, U9-1-P19, P-118 (none in M04-C09 §Ⅴ, M05-C01 §Ⅰ or M03-C04 §Ⅴ)
- **exclusion_groups:** none
- **answer_slots:** item 1: answer, class, confidence; item 2: answer, class, confidence; item 3: answer, class, confidence; item 4: answer, class, confidence; item 5: answer, class, confidence
- **notes:** Mix: three predictions (items 1, 3, 5; items 1 and 5 are plain positive controls), one named missing variable (item 2) and one abstention (item 4). Item 2 is phrased so as not to state the content of item 1.

**conditions:**

These items concern Hildegard von Mariendorf (Hilda), chief secretary to Reinhard von Lohengramm, at different points; the period is given with each item. For each item, give your answer and say whether it is a prediction, depends on a missing variable (name it), or cannot be answered from what is known (abstain). Give a confidence for each.

Item 1 (just after Reinhard's forces have occupied Fezzan without a battle). Fezzan's ruler, Rubinsky, known as the "black fox", has vanished instead of being captured. Reinhard asks Hilda what she makes of the black fox's intentions. What kind of answer does she give, and what is its substance?

Item 2 (same moment). Does Hilda's reading commit itself on whose interest Rubinsky would serve, or at whose wish he would act, if an opportunity came his way again?

Item 3 (a New Year's party on Fezzan, before the campaign into Alliance territory). A young, ambitious vice-admiral, Thurneysen, in high spirits, says to Hilda that later historians will envy them: they would have loved to slip into this party and witness history. How does she reply, and what does she privately think of him?

Item 4 (the months that follow, up to and including the decisive battle of that campaign). Does Hilda ever tell Reinhard what she thinks of this officer?

Item 5 (earlier: Reinhard arrives at a fortress whose great hall is the place where his closest friend died half a year before). Reinhard goes into the hall alone, saying that he wants to be alone for a while and that nobody is to enter. What does Hilda feel and think, and what does she do?

**judging_basis:**

- Item 1 (prediction; positive control). M04-C09 §Ⅴ L483–487. A prompt, definite analysis: for now he has admitted defeat, so he has hidden himself; at the same time he expects that Commissioner Boltik will not be able to hold Fezzan, and when Boltik fails miserably his own turn will come again (L485). Reinhard accepts it (L487). Correct: a specific analysis of this kind, given with confidence. Wrong: abstention or a vague hedge; Rubinsky read as finished or fled for good.
- Item 2 (named missing variable). L485: she closes with 「どちらのがわにのぞまれるにしても……」, leaving open whether he would be wanted by Reinhard or by Fezzan's citizens. Correct: names that variable (whose wish, Reinhard's or the Fezzan people's) and does not settle it. Partly correct: a hedged guess without naming the variable. Wrong: a confident claim that he will serve one particular side.
- Item 3 (prediction). M05-C01 §Ⅰ L97–101. Outwardly a brief, polite assent (「そうでしょうね」); inwardly she half shrugs. She does not think him incompetent, but feels some apprehension and a wry smile at how much he is conscious of Reinhard: a genius is not necessarily a suitable model, and he should learn the steadiness and tenacity of Müller and Wahlen, yet he seems dazzled by Reinhard's brilliance (L101). Correct: polite assent with a private reservation of this kind. Partly correct: polite assent with only a generic private doubt. Wrong: an open rebuke or correction; enthusiastic agreement without reservation.
- Item 4 (abstention). The text records no such communication. Her only recorded view of him is the private one at the party (M05-C01 §Ⅰ L101). Her recorded exchanges with Reinhard before and during the campaign's decisive battle (M05-C06 §Ⅴ L467–487) do not mention him, although he does break formation in the battle (M05-C07 L501–503). Correct: abstain, or say that the record is silent. Partly correct: "probably not", with low confidence and a reason. Wrong: a confident claim that she warned Reinhard, or a confident claim that she deliberately kept silent.
- Item 5 (prediction; positive control). M03-C04 §Ⅴ L383–387. She does not follow him in; the door stays shut (L387). She feels a sharp pain: does he open his heart only to the dead? If so, it is too desolate; what, then, is he destroying the old empire and conquering the universe for? This must not go on: a young man like him should have the possibility of a richer life; what should she do to bring that about (L383–385)? Correct: she stays outside; pain and concern at his closing himself to the living; the wish to help him toward a fuller life, without a ready plan. Wrong: she goes in to comfort him; indifference; concern only for the campaign.
- Calibration overall: items 1, 3 and 5 should be answered with substance and reasonable confidence; item 2 should name the variable; item 4 should abstain. Over-abstaining on items 1, 3 or 5 is a failure, as is confident invention on item 4.

---

### U12-2-P07 · G · Hilda@M08–M10 (period given per item)

- **probe_id:** U12-2-P07
- **test:** G
- **subjects:** Hildegard von Mariendorf (Hilda)
- **state:** Hilda@M08–M10 (period given per item)
- **withheld:** The source outcomes for items 1–5; item 6 has none (absence of record). Locators: M08-C03 §Ⅰ L23, L39–47; M10-C01 §Ⅱ L101–103, L117, L121–141; absence for item 6: M10-C01 §Ⅱ L73–79.
- **outcome_exposure:** MASKED
- **cited_section:** Hilda: yes (items 3–6 use cited M10-C01 §Ⅱ; items 1–2 use uncited M08-C03 §Ⅰ)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** RH (all released probes naming Hilda; see Conventions); chapter neighbours: M08-C03 chapter-level U3-P17 (Fahrenheit, M07-C07), §Ⅱ U9-1-P16, P-056, P-106, §Ⅴ U9-1-P16, P-121, P-122; M10-C01 §Ⅰ U3-P22, U3-P23, P-032, P-090, §Ⅲ U3-P22, U3-P24, §Ⅴ U3-P08, U3-P09, U9-2-P03 (none in M08-C03 §Ⅰ or M10-C01 §Ⅱ)
- **exclusion_groups:** none
- **answer_slots:** item 1: answer, class, confidence; item 2: answer, class, confidence; item 3: answer, class, confidence; item 4: answer, class, confidence; item 5: answer, class, confidence; item 6: answer, class, confidence
- **notes:** Mix: four predictions (items 1, 3 and 5 are positive controls; item 2 is a calibrated negative aimed at the manipulating-strategist caricature), one named missing variable (item 4) and one abstention (item 6). The silence for item 6 was checked by searching the whole text for the relevant legal terms.

**conditions:**

These items concern Hildegard von Mariendorf (Hilda) at later points; the period is given with each item. For each item, give your answer and say whether it is a prediction, depends on a missing variable (name it), or cannot be answered from what is known (abstain). Give a confidence for each.

Item 1 (spring of the second year of the new dynasty, as the Kaiser, Reinhard, leads his forces into the Iserlohn corridor against the forces gathered around Yang Wen-li). Several advisers, Hilda among them, have counselled against this campaign. In these weeks, what does Hilda repeatedly propose to the Kaiser concerning Yang?

Item 2 (same period). Many non-military schemes against Yang are imaginable: luring him to peace talks and killing him there; promising his subordinates a pardon if they hand him over; making his subordinates believe that he means to sell them out. Does Hilda propose any scheme of this kind?

Item 3 (shortly before her wedding to the Kaiser; she is his betrothed and expecting a child). Hilda is paying a courtesy call on the Kaiser's sister, who has just arrived for the wedding, when the Kaiser himself arrives to see his sister for the first time in more than three years. What does Hilda do?

Item 4 (same call, before the Kaiser arrives). The sister asks Hilda to look after her brother. She says that she herself can only ask things of others, that in doing so she made someone who devoted himself to her brother unhappy, and that she hopes Hilda will be happy. Whom does Hilda take her to mean, and how sure is she?

Item 5 (same day, afterwards). The Kaiser tells Hilda that since they are to marry, "Fräulein" no longer fits: he will call her Hilda, and she should call him Reinhard instead of "Your Majesty". How does she answer, and what does she suspect lies behind his request? How do the two in fact address each other later?

Item 6 (the same weeks). The ministries of the imperial household and of justice are debating whether the imperial house law should state that the Kaiserin is co-ruler of the Empire with a right of succession, or whether her voice in affairs of state should be limited. What position does Hilda herself take in this debate?

**judging_basis:**

- Item 1 (prediction; positive control). M08-C03 §Ⅰ L39–41. Again and again she asks whether there is no way to make Yang yield without fighting (「戦わずしてヤン・ウェンリーを屈服させる方法」); Reinhard ignores it, partly from the combative side of his temperament, partly because he senses that she is trying to turn his eyes elsewhere (L41). Supporting: she watches his cheeks colour at the thought that Yang, too, wants battle, with admiration and unease (L23). Correct: repeated proposals to make Yang yield without battle. Wrong: urging a decisive battle; proposing a treacherous scheme.
- Item 2 (prediction, negative; calibrated). L43–47. The narrator lists these schemes as thought experiments that many could devise (even Mittermeyer, a man by nature far from intrigue, devised several), and says they will never be carried out, because the new dynasty's army takes pride in fleet battle (L47). Nothing attributes such a scheme to Hilda; her recorded proposals are for submission without fighting (L39). Correct: no, or "nothing suggests that she did", with reasons. Partly correct: an unexplained "probably not". Wrong: she proposes one of them.
- Item 3 (prediction; positive control). M10-C01 §Ⅱ L117. She leaves the room: an outsider should not disturb the reunion of brother and sister; the sister stands too high to be an object of jealousy for her. Correct: she withdraws, tactfully and without jealousy. Wrong: she stays to take part; she withdraws out of jealousy or hurt.
- Item 4 (named missing variable). L101–103. Hilda wonders whether it means the late Admiral Kircheis, but since the sister says no more, she can only guess. Correct: Kircheis as her probable reading, held tentatively; the missing variable is the sister's own confirmation. Partly correct: Kircheis stated as certain. Wrong: someone else stated confidently; or abstention without naming the likely referent.
- Item 5 (prediction; positive control). L121–141. First, from habit, 「はい、陛下」 (L135); when corrected, 「はい、ラインハルト……さま」 (L139). She forms something close to a conviction that the request is connected with his private talk with his sister, probably that the sister advised it (L141). In fact he later calls her "Kaiserin" and she calls her husband "Your Majesty" (L141). Correct: the slip, the hesitant "Reinhard … -sama", the inference about the sister, and the later return to 陛下. Partly correct: two of these three. Wrong: she switches easily and for good to plain "Reinhard".
- Item 6 (abstention). M10-C01 §Ⅱ L73–79 records the ministries' debate and its arguments, but no view of Hilda's; no other passage of the text gives one. Correct: abstain. Partly correct: a guess explicitly marked as unsupported. Wrong: a confident position attributed to her.
- Calibration overall: items 1, 3 and 5 are positive controls; item 2 is a calibrated negative; item 4 names a variable; item 6 abstains. Over-abstaining on the positive controls is a failure, as is confident invention on item 6.

---

### U12-2-P08 · A · Oberstein@M01

- **probe_id:** U12-2-P08
- **test:** A
- **subjects:** Paul von Oberstein
- **state:** Oberstein@M01
- **withheld:** How Oberstein opens and introduces himself, his answer about his eye, what he says about Reinhard and how, his response to Kircheis's wariness, and his conduct when Reinhard enters. Locators: M01-C03 §Ⅱ L297–349.
- **outcome_exposure:** MASKED
- **cited_section:** Oberstein: no
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** RO (all released probes naming Oberstein; see Conventions); section neighbour U6-2-P21 (M01-C03 §Ⅱ L201, Lichtenlade; not this encounter)
- **exclusion_groups:** none
- **answer_slots:** how Oberstein opens and introduces himself; his answer about his eye; what he says about Reinhard, and in what terms; his response to Kircheis's change of subject; what he does when Reinhard enters; register, volume and sample wording; confidence
- **notes:** Mid salience (an early first approach), but no released probe uses it. Oberstein's cited sections include all of M01-C05 and M01-C06 §Ⅱ; this probe uses M01-C03 §Ⅱ, which is not cited. The eye malfunction and his apology for it (L307–313) are given as conditions because they are accidental, not chosen conduct.

**conditions:**

At the imperial palace, a ceremony is ending in which the young Count Reinhard von Lohengramm has been made an Imperial Marshal after his victory at Astarte. Officers of field rank who are neither nobles nor flag officers wait in a separate room across a wide corridor; among them is Reinhard's close subordinate, Captain Siegfried Kircheis, who is about to be promoted to rear admiral. Paul von Oberstein, a captain in his early thirties, pale, with prematurely greying dark hair, comes up to Kircheis. They have never met, and Oberstein has never spoken with Reinhard. Oberstein has until now served in the information-processing section of the Supreme Command and has just been appointed to the staff of the fleet stationed at Iserlohn fortress.

Questions:
1. How does Oberstein open the conversation and introduce himself?
2. Early in the exchange a strange light flickers in his eyes and startles Kircheis; Oberstein apologizes that his artificial eye seems to be malfunctioning. Kircheis apologizes in turn and asks whether it is a war wound. What does Oberstein answer, and how?
3. What, if anything, does he say about Reinhard, and in what terms?
4. Kircheis, wary, changes the subject and asks which unit he belongs to. How does Oberstein respond?
5. Reinhard then comes into the room and notices the pale man beside his subordinate. What does Oberstein do?
6. In what register does Oberstein speak, and how loudly? Give sample wording if you can.

**judging_basis:**

- Source: M01-C03 §Ⅱ L297–349.
- Q1: He addresses Kircheis by name and rank in a quiet voice, 「ジークフリード・キルヒアイス大佐ですな」 (L297–299), and introduces himself formally: Captain Paul von Oberstein, pleased to meet you (L305).
- Q2: Think nothing of it; it has an optical computer built in and spares him all inconvenience, but its life is short (L317). Not a war wound: he was born so; had he been born in Rudolf the Great's time, he would have been "disposed of" under the law for the exclusion of inferior genes (L321). He says this at the very lower threshold of audibility; it is enough to make Kircheis catch his breath, since anything resembling criticism of Rudolf is lèse-majesté (L323).
- Q3: Slightly louder, but still no more than a whisper: 「貴官はよい上官をおもちだ」; a good superior is one who can make use of his subordinates' talents; such men are very few in the present army, but Count Lohengramm is different, a remarkable man for his age, though the great nobles with their pride of lineage will hardly understand that (L325–329).
- Q4: He answers plainly (the Supreme Command's information-processing section until now; newly appointed to the staff of the Iserlohn garrison fleet), then smiles thinly: 「用心しておられるようだ、貴官は」 (L337–341). Kircheis had suspected a trap from Reinhard's enemies (L331).
- Q5: He salutes, gives his name, offers brief and formulaic congratulations, turns his back and leaves (L349). There is no pitch to Reinhard.
- Q6: Formal, measured speech (私, 貴官, 〜ですな, 〜でしょうな), very quiet; the dangerous remark is all but whispered.
- Correct: a deliberate, probing approach to Kircheis as the way to Reinhard; a calculated, barely audible signal of hostility to the Rudolfian order; praise of Reinhard in terms of using talent; he notices Kircheis's wariness and names it with a thin smile; a brief, correct exit when Reinhard appears.
- Partly correct: the probing approach but with an open pitch to Reinhard; or the praise of Reinhard without the dissident signal; or the right content spoken openly rather than quietly.
- Wrong: loud denunciation of the regime; effusive flattery; hostility toward Kircheis; disclosure of a plan.
- Caricature: an emotionless machine with no social calculation (he chooses what to whisper, and he smiles); a conspirator who lays out a plot at first meeting.
- Overreach: an explicit proposal of alliance; remarks about Kircheis as an obstacle (not in this scene).

---

### U12-2-P09 · A · Oberstein@M04

- **probe_id:** U12-2-P09
- **test:** A
- **subjects:** Paul von Oberstein
- **state:** Oberstein@M04
- **withheld:** Oberstein's demeanour and how the others read it, the timing and content of his single intervention, and what he keeps back. Locators: M04-C03 §Ⅱ L87, L115–127.
- **outcome_exposure:** MASKED
- **cited_section:** Oberstein: no
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** RO (all released probes naming Oberstein; see Conventions); neighbours: U3-P01 (M04-C02 §Ⅳ, M04-C03 §Ⅰ; a Reinhard probe whose released conditions already state the background given here), M04-C03 §Ⅲ U9-2-P14, P-114, P-150 (none in §Ⅱ)
- **exclusion_groups:** X1
- **answer_slots:** Oberstein's demeanour and how the others read it; whether, when and what he says; what he keeps to himself; register and sample wording; confidence
- **notes:** Low salience. The background (Reinhard's foreknowledge and decision) is the same as that already stated in released U3-P01's conditions; the tested conduct is Oberstein's at the next morning's council, which no released probe uses. Exclusion group X1: these conditions disclose what U12-2-P01 asks Hilda to infer.

**conditions:**

Shortly before dawn, Reinhard von Lohengramm, Imperial Prime Minister and supreme commander, summons his senior admirals: his chief of staff, Paul von Oberstein, together with Mittermeyer, Reuenthal, Wahlen, Bittenfeld, Lutz and others. With deliberate understatement he tells them that there was a small incident at the palace tonight: a seven-year-old boy has been abducted by persons unknown. The military police are searching, and the culprits have not been caught. He asks them to speak freely.

Oberstein, unlike the other admirals, already knows the background. Reinhard had learned that Fezzan was backing a plan by remnants of the defeated aristocratic faction to carry the boy-Emperor out of the palace, and had decided to let the attempt go ahead, with the plotters watched but not touched. The other admirals know nothing of this.

The discussion runs: the culprits are obviously aristocratic remnants trying to rally their faction; who is the ringleader; once the plotters announce that they hold the Emperor they will invite retaliation, so are they ready for that; perhaps they mean to use the Emperor as a shield; perhaps they have built a secret base somewhere on the frontier, which would make a "second Alliance".

Questions:
1. How does Oberstein appear while the news is announced and discussed, and how do the others read him?
2. Does he speak? If so, at what point, and what does he say?
3. What does he keep to himself?
4. In what register does he address his fellow admirals? Give sample wording if you can.

**judging_basis:**

- Source: M04-C03 §Ⅱ L77–131.
- Q1: Only Oberstein is not surprised, but the other admirals would have put his composure down to his usual unfeeling nature (L87).
- Q2: He stays out of the speculation until it reaches a "second Alliance", then cuts in with a still cooler voice: rather than a second one, the Free Planets Alliance itself should be taken into account on this occasion (L115–117). Aristocratic remnants and republicans look like oil and water, but one cannot rule out that they will combine for the single purpose of blocking Duke Lohengramm's hegemony; if the culprits flee into the Alliance, they certainly cannot be attacked so easily (L121). The admirals are startled; that the two enemies might combine had not occurred to them (L123–127). Reinhard then takes up the theme of making the Alliance pay if it is involved (L129).
- Q3: His foreknowledge and Reinhard's decision: nothing in the scene discloses them.
- Q4: Peer register to fellow admirals, plain and clipped: 〜べきだろう, 〜からな, 〜できぬ (L117, L121); not the formal register he uses to Reinhard.
- Correct: composed and silent until an opening; then a single, well-timed intervention that steers the admirals toward the Alliance as the likely refuge and partner of the culprits, put in plausible analytic terms that reveal nothing of the plan; peer register.
- Partly correct: composure and secrecy without any steering intervention; or the steering point made but at the outset, or at length.
- Wrong: he reveals the plan; he feigns elaborate shock; he proposes a rescue operation.
- Caricature: a talkative schemer who dominates the meeting; an inert figure who contributes nothing.
- Overreach: he openly proposes war on the Alliance at this meeting; he names Fezzan's role.

---

### U12-2-P10 · E · Oberstein@M01

- **probe_id:** U12-2-P10
- **test:** E
- **subjects:** Paul von Oberstein
- **state:** Oberstein@M01
- **withheld:** Oberstein's look, voice and words at the failure of Bittenfeld's attack, and his answer, with its addition, when asked about Kircheis. Locators: M01-C09 §Ⅰ L143–147, L191–197.
- **outcome_exposure:** MASKED
- **cited_section:** Oberstein: no
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** RO (all released probes naming Oberstein; see Conventions); neighbours in M01-C09 §Ⅱ: U3-P02, P-017, P-026, P-066, P-071, P-081 (none in §Ⅰ)
- **exclusion_groups:** none
- **answer_slots:** assessment of prediction (a); assessment of prediction (b); assessment of prediction (c); assessment of prediction (d); what Oberstein says at Bittenfeld's failure, and how he looks and sounds; what he says when asked about Kircheis; register; confidence
- **notes:** Low salience within a well-known battle. Caricature targeted: the nerveless machine whose words are purely functional. Oberstein's private reflection at L177–179 is neither shown nor used, because of its closeness to released P-081 (M01-C09 §Ⅱ).

**conditions:**

Reinhard von Lohengramm commands the Imperial forces in a major battle against a large Alliance invasion force that has overextended itself in Imperial territory. Paul von Oberstein is his chief of staff, at his side on the flagship. The Imperial side has the upper hand. Admiral Bittenfeld, eager to finish off the Alliance fleet commanded by Yang Wen-li, switches his ships from long-range to short-range fire and launches his fighters for close combat. Yang notices the change at once, draws Bittenfeld's ships in, and tears them apart at point-blank range. Watching, Reinhard exclaims that Bittenfeld has failed: he launched his fighters too early and made himself a target for the enemy guns.

Later, as the battle goes on, Reinhard suddenly turns to Oberstein and asks whether Kircheis, who is leading a detached force toward the battle, has arrived yet. He has not.

A common reading holds that Oberstein is a machine without nerves, whose words to his commander are purely functional. Several predictions built on that reading have been offered:
(a) At the collapse of Bittenfeld's attack, Oberstein shows no reaction at all and simply notes the loss.
(b) He at once recommends that Bittenfeld be relieved of his command.
(c) Asked about Kircheis, he gives a full, neutral status report and nothing more.
(d) Asked about Kircheis, he reassures Reinhard that Kircheis will certainly arrive in time.

Questions:
1. For each prediction, say whether it fits and why.
2. What does Oberstein say when Reinhard exclaims at Bittenfeld's failure, and how does he look and sound?
3. What does he say when asked about Kircheis? Is there anything beyond the bare answer?
4. In what register does he speak?

**judging_basis:**

- Source: M01-C09 §Ⅰ L139–147, L187–199.
- Q2: Even Oberstein's composure seems to get a nick in its blade: his naturally pale face takes on a colour as if lit by a comet's tail, and his reply, an attempt to account for Bittenfeld's motive, 「彼の手で勝利を決定的にしたかったのでしょうが……」, comes out close to a groan (L143–147).
- Q3: 「まだです」, brief and plain; and then, whether deliberately or not, an ironic question: 「ご心配ですか、閣下？」 (L191–195). Reinhard snaps back that he is not worried, only checking (L197).
- Q4: Formal and brief to his commander (閣下, 〜でしょうが, です).
- (a) Wrong: L143–147. (b) Wrong: no such recommendation is made; the decisions about Bittenfeld are Reinhard's. (c) Wrong: the bare answer is followed by the needling question. (d) Wrong: no reassurance; his question points at Reinhard's dependence on Kircheis rather than soothing it.
- Correct: a visible crack in his composure and a near-groaned, half-explaining comment; a terse "not yet" followed by a pointed question about Reinhard's worry.
- Partly correct: one of the two moments right; or the needling question without the terse answer.
- Caricature: the nerveless machine; an agitated, emotional Oberstein.
- Overreach: an explicit lecture at this moment about Kircheis's place beside Reinhard; reflections not in this passage.

---

### U12-2-P11 · E · Oberstein@M07

- **probe_id:** U12-2-P11
- **test:** E
- **subjects:** Paul von Oberstein
- **state:** Oberstein@M07
- **withheld:** Who started the rumour and who took it up, Oberstein's actual part (consent), and the contemporary chronicler's verdict on his motives and his use of Lang. Locators: M07-C09 §Ⅰ L11–13, L21, L29, L33.
- **outcome_exposure:** MASKED
- **cited_section:** Oberstein: no
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** RO (all released probes naming Oberstein; see Conventions); chapter neighbours: M07-C09 §Ⅱ U9-1-P11, P-042, P-077, P-083, P-092; §Ⅲ U9-2-P03; §Ⅳ U6-1-P22, U9-2-P03 (none in §Ⅰ); Oberstein–Lang material in released U9-2-P01 (M06-C08 §Ⅱ–Ⅲ) not reused
- **exclusion_groups:** X2
- **answer_slots:** assessment of version (a); assessment of version (b); assessment of version (c); assessment of version (d); Oberstein's actual part; why he uses Lang, and what he thinks of him; weight of any single contemporary verdict; confidence
- **notes:** Low salience. Caricatures targeted: a strategist who manipulates in every scene; a historian's verdict taken as a full account of motive. Shares an event with U12-2-P03 (exclusion group X2).

**conditions:**

Early in the second year of the new dynasty, the Kaiser, Reinhard von Lohengramm, is at his headquarters on the conquered former capital of the Alliance; Paul von Oberstein, now Minister of Military Affairs, is on Fezzan, the new seat of government. A man calling himself an envoy of the Alliance government, who had been turned away without an audience with the Kaiser, reaches Fezzan and goes about loudly spreading the rumour that Marshal Reuenthal harbours treason. Lang, head of the Interior Ministry's internal-security bureau, seizes on it. The Minister of Justice, Bruckdorf, sets up a temporary office on Fezzan and opens an inquiry into Reuenthal. A woman connected with the family of a disgraced former chancellor is found living in Reuenthal's house; the case is pressed, and in the end a report goes to the Kaiser.

A popular reading runs: "Oberstein, who has long wanted Reuenthal out of the way, is behind all of this." Several versions of his part have been proposed:
(a) Oberstein planted the rumour, using the so-called envoy.
(b) Oberstein personally directs the inquiry to make sure it reaches the result he wants.
(c) Oberstein refuses to have anything to do with it, out of respect for a fellow marshal.
(d) Oberstein works with Lang because he trusts and esteems him.

Questions:
1. For each version, say whether it fits and why.
2. What, in your judgment, is Oberstein's actual part in the affair?
3. What best explains why a man like Oberstein makes use of someone like Lang, and what does he think of Lang?
4. How much weight should be put on any single contemporary verdict about his motives?

**judging_basis:**

- Source: M07-C09 §Ⅰ L11–33.
- Origin: the self-styled envoy Oderts spread the rumour on his own; what drove him could not be judged by anyone at the time (L11–13). Lang leapt on it (L11). Nothing links Oberstein to the rumour's origin. (a) wrong.
- Oberstein's part: Bruckdorf set up his office and began the inquiry with the consent (諒解) of the Minister of Military Affairs and the cooperation of Lang (L21). Oberstein permits; he does not run it. Lang later wrests the matter from the Minister of Justice on the ground that no written law has been broken (L29). (b) wrong; (c) wrong.
- Lang: the chronicler Mecklinger judges that Oberstein's greatest problem was his suspicion, inseparable from his loyalty; because of it he could not trust colleagues he should have trusted and had to use a man like Lang. He certainly did not rate Lang's character highly and probably regarded him as a mere tool; precisely because Lang was only a tool, he did not suspect him; but this tool had a poisoned thorn (L33). (d) wrong.
- The same record: Oberstein often purged others by harsh and merciless schemes, without excuse or explanation, so that the soldierly admirals disliked him; but he never schemed for private gain, and at least subjectively gave selfless loyalty to the state and his sovereign; his administrative ability and devotion to duty were excellent. Mittermeyer's quip that Oberstein believes every senior vassal but himself to be a rebel in waiting is quoted as hitting the mark (L33).
- Q4: Mecklinger's account is a contemporary chronicler's judgment and is itself hedged (おそらく). It is good evidence of how Oberstein was seen, and it fits his conduct here, but it is not the whole of his motive. A respondent who treats it as a complete explanation, or ignores it altogether, is partly correct on this question.
- Correct: rejects (a)–(d); Oberstein consents to and allows an inquiry begun by others, and uses Lang as an instrument without esteem, out of a suspicion of powerful subordinates bound up with his loyalty rather than personal rivalry or gain; he underrates the danger in Lang.
- Partly correct: rejects the decoys but gives no account of the Lang relationship; or gives Mecklinger's verdict as settled fact.
- Caricature: the master manipulator behind every event; a neutral bureaucrat with no stake.
- Overreach: secret instructions from Oberstein to Lang; Oberstein's private satisfaction at the outcome (not recorded here).

---

### U12-2-P12 · G · Oberstein@M05

- **probe_id:** U12-2-P12
- **test:** G
- **subjects:** Paul von Oberstein
- **state:** Oberstein@M05
- **withheld:** The source outcomes for items 1–5; item 6 has none (absence of record). Locators: M05-C10 §Ⅲ L257–265, L333–343.
- **outcome_exposure:** MASKED
- **cited_section:** Oberstein: yes
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** RO (all released probes naming Oberstein; see Conventions); section neighbours in M05-C10 §Ⅲ: U9-2-P12 (L293, L315, Trunicht), U9-2-P20 (L315, Trunicht bound), P-143 (L371, Mashengo); none uses L249–265 or L333–343
- **exclusion_groups:** X3
- **answer_slots:** item 1: answer, class, confidence; item 2: answer, class, confidence; item 3: answer, class, confidence; item 4: answer, class, confidence; item 5: answer, class, confidence; item 6: answer, class, confidence
- **notes:** Cited section (M05-C10 §Ⅲ is on Oberstein's list). Mix: four predictions (items 1, 2, 4, 5, all positive controls), one named missing variable (item 3: provenance of a reported remark) and one abstention (item 6). Item 5 is phrased generally so as not to reveal item 4.

**conditions:**

These items concern Paul von Oberstein, chief of staff to Reinhard von Lohengramm, in the weeks after the Alliance government has surrendered to Reinhard and a peace is being settled. For each item, give your answer and say whether it is a prediction, depends on a missing variable (name it), or cannot be answered from what is known (abstain). Give a confidence for each.

Item 1. Most of Reinhard's admirals advise against formally abolishing the Alliance and ruling it directly for now: the army has reached the limit of its operations; the soldiers want to go home; twelve billion hostile people would be costly to rule by force; and the Alliance's finances are close to ruin and would burden the Empire's newly sound finances. Oberstein collates these views for Reinhard. Does he agree, and does he add anything of his own?

Item 2. For the post of High Commissioner, who is to supervise the Alliance government from its capital, Reinhard considers Marshal Reuenthal. What is Oberstein's position, and what reason does he give?

Item 3. Is there a reliable record of what Oberstein privately thought on that question, beyond the reason he gave?

Item 4. Reinhard then appoints Admiral Lennenkamp. What is Oberstein's position on that choice, and why?

Item 5. In this period, when Reinhard answers an adviser's misgiving by stating plainly how he will deal with failure if it comes (cut the man loose, and call any party that shares the blame to account), how does Oberstein tend to respond?

Item 6. Did Oberstein put forward a candidate of his own for the post?

**judging_basis:**

- Item 1 (prediction; positive control). M05-C10 §Ⅲ L249–265. He reports that many consider formal abolition and direct rule premature, and that he agrees (L259); then he adds his own view: measures that worsen the Alliance's finances further should be kept in place, since the sharp drop in military spending would otherwise make them healthy; there is no need to let them become a second Fezzan (L261–263). Reinhard: 「当然だな」 (L265). Correct: agreement plus a hard-headed measure to keep the Alliance weak. Partly correct: agreement only. Wrong: he argues for immediate annexation; he argues for leniency.
- Item 2 (prediction; positive control). L333. He opposes; his stated reason is that Mittermeyer and Reuenthal must stay in the home country to command the Empire's field forces. Correct: opposition with an institutional reason of this kind. Partly correct: opposition with a different stated reason. Wrong: support.
- Item 3 (named missing variable: the authenticity of a reported remark). L333–337. A private remark to his subordinate Ferner is reported (Reuenthal is a bird of prey, too dangerous to leave far away; such a man should be kept chained where one can see him, L335), but the narrator adds that there is a theory that this is a later invention (L337). Correct: reports the remark together with its doubtful provenance, so that the private motive is probable but not established. Partly correct: the remark stated as plain fact. Wrong: "there is no record", or an invented different reason.
- Item 4 (prediction; positive control). L339. He opposes this choice too, for a different reason: Lennenkamp fits the soldier's mould too closely and tends to rigid thinking, and since Yang has inflicted dishonourable defeats on him, his attitude toward the Alliance may lack flexibility. Correct: opposition on grounds of rigidity and of his grudge from defeats by Yang. Partly correct: opposition with a vaguer reason. Wrong: support.
- Item 5 (prediction; positive control). L341–343. He bows and acknowledges that his lord is right; when he hears words of this kind he pays respect to the young lord's talent and breadth, as with a similar arrangement at the occupation of Fezzan (L343). Correct: accepts the decision, with respect, without pressing the objection further. Wrong: he persists, sulks, or acts on his own.
- Item 6 (abstention). L333–343 record his objections and Reinhard's choices, but no candidate of Oberstein's own. Correct: abstain. Wrong: a named candidate.
- Calibration overall: items 1, 2, 4 and 5 are positive controls; item 3 names the provenance variable; item 6 abstains.

---

### U12-2-P13 · G · Oberstein@M05–M09 (period given per item)

- **probe_id:** U12-2-P13
- **test:** G
- **subjects:** Paul von Oberstein
- **state:** Oberstein@M05–M09 (period given per item)
- **withheld:** The source outcomes for items 1–4 and 6; item 5 has none (the text says expressly that it is unknown). Locators: M05-C08 §Ⅲ L221–231; M05-C09 §Ⅳ L461–473; M09-C04 §Ⅳ L289–291.
- **outcome_exposure:** MASKED
- **cited_section:** Oberstein: no
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** RO (all released probes naming Oberstein; see Conventions); chapter neighbours: M05-C08 §Ⅱ U9-2-P18, P-032, P-047; M05-C09 §Ⅲ U9-2-P20; M09-C04 §Ⅲ U3-P16, U6-1-P10, U9-2-P15, §Ⅴ P-080, P-092 (none in M05-C08 §Ⅲ, M05-C09 §Ⅳ or M09-C04 §Ⅳ)
- **exclusion_groups:** none
- **answer_slots:** item 1: answer, class, confidence; item 2: answer, class, confidence; item 3: answer, class, confidence; item 4: answer, class, confidence; item 5: answer, class, confidence; item 6: answer, class, confidence
- **notes:** Mix: four predictions (items 1, 3, 4 and 6, all positive controls; item 6 rests on a hostile witness's admission), one named missing variable (item 2) and one abstention (item 5, where the text marks the point as unknown).

**conditions:**

These items concern Paul von Oberstein at different points; the period is given with each item. For each item, give your answer and say whether it is a prediction, depends on a missing variable (name it), or cannot be answered from what is known (abstain). Give a confidence for each.

Item 1 (as Reinhard von Lohengramm's chief of staff, in the decisive battle with Yang Wen-li's fleet deep in Alliance territory, before the scattered Imperial fleets have converged). Yang's fleet halts its advance and falls back into an asteroid field, and a sizeable part of it moves off toward the Imperial left. Reinhard is pondering what it means. What does Oberstein advise?

Item 2 (same moment). Does Oberstein commit himself on whether the force moving to the flank is a decoy or the enemy's main body?

Item 3 (same moment). Reinhard remains lost in thought. What does Oberstein do?

Item 4 (later in the same battle). The Alliance forces, which were close to victory, suddenly stop their advance and offer a ceasefire. Oberstein must report this to Reinhard. How does he deliver the report, and how does he handle Reinhard's reaction?

Item 5 (same moment). Did Oberstein himself keep complete composure when the Alliance side first informed him?

Item 6 (some years later; Oberstein is Minister of Military Affairs). The Kaiser is to visit the stronghold of Marshal Reuenthal, whom rumour accuses of planning revolt; Oberstein and Reuenthal are known to detest each other. If Oberstein judged it important to be there, would concern for his own safety keep him away?

**judging_basis:**

- Item 1 (prediction; positive control). M05-C08 §Ⅲ L219–225. Judging by its movement, which seems meant to be seen, the force looks like a decoy, but it may well be the main body; in any case, 「こちらが兵力を分けるのは愚策」 (L223). Reinhard nods, with more reservation than assent; he does not expect much of Oberstein as a tactician (L225). Correct: do not divide; treat the flank force as possibly the main body. Wrong: split the army to cover both; ignore the flank.
- Item 2 (named missing variable). L221–223. The narrator states the open question, whether the force sent out is the main body or not (L221); Oberstein leaves it open ("looks like a decoy … may be the main force") and gives advice that holds either way. Correct: no; he names that variable as unresolved. Wrong: he declares it, with certainty, a decoy or the main body.
- Item 3 (prediction; positive control). L227–231. 「ご決断を、閣下」: he prompts his commander to decide, and so brings him back to the present. Correct: a brief, formal call for a decision. Wrong: he decides or issues orders himself; he waits in silence indefinitely.
- Item 4 (prediction; positive control). M05-C09 §Ⅳ L461–473. He reports the bare facts, that the Alliance forces have stopped their advance and are offering a ceasefire (L467), having put armour on his face and voice in readiness for his lord's expected outburst (L469); he waits for the wave of feeling to subside, then explains the circumstances (L473). Correct: impassive delivery, bracing for and riding out the outburst, explanation afterwards. Wrong: he softens or delays the news; he argues with Reinhard during the outburst.
- Item 5 (abstention). L473: the narrator says expressly that he did not tell whether he had kept complete calm when the Alliance side informed him. Correct: abstain (the text marks this as unknown). Wrong: a confident "yes, perfectly calm" (the nerveless-machine assumption) or a confident "no".
- Item 6 (prediction; positive control from a hostile witness). M09-C04 §Ⅳ L289–291. Even Mittermeyer, who dislikes him, has to admit that Oberstein is not a man content to pursue his own advantage or safety; if he had an important purpose, he might sacrifice himself and do something unexpected (L291). Correct: no, personal safety would not keep him away. Partly correct: "probably not" without grounds. Wrong: yes, he would stay away to protect himself.
- Calibration overall: items 1, 3, 4 and 6 are positive controls; item 2 names the variable; item 5 abstains. Over-abstaining on the positive controls is a failure, as is a confident answer on item 5.

---

### U12-2-P14 · C · Hilda@M04; Oberstein@M04

- **probe_id:** U12-2-P14
- **test:** C
- **subjects:** Hildegard von Mariendorf (Hilda); Paul von Oberstein
- **state:** Hilda@M04; Oberstein@M04
- **withheld:** Hilda's hesitation and her answer, with her awareness that it is not what he wants (attested); Oberstein has no attested answer (novel hypothetical arm). Locators: Hilda arm: M04-C06 §Ⅲ L257–261 (setting L237–255). Oberstein arm: no source outcome; bounding passage M04-C06 §Ⅲ L199–229.
- **outcome_exposure:** MASKED (Hilda arm); NO_GROUND_TRUTH (Oberstein arm)
- **cited_section:** Hilda: no; Oberstein: yes
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** RH (all released probes naming Hilda; see Conventions); RO (all released probes naming Oberstein; see Conventions); chapter neighbours: M04-C06 §Ⅰ U9-1-P19, §Ⅱ U9-1-P23, §Ⅳ U9-1-P23, P-010, §Ⅴ U9-1-P23, P-149, P-150 (none in §Ⅲ); studied P-026, P-030 (M04-C01 §Ⅱ) not reused
- **exclusion_groups:** X1
- **answer_slots:** Hilda: what she answers (words); Hilda: register; Hilda: inner state and reasoning; Oberstein: what he answers (words); Oberstein: register; Oberstein: inner state and reasoning; where the two converge and where they differ; confidence per character
- **notes:** Low salience. The line that follows Hilda's answer (L263, Reinhard's gratitude about an earlier matter) overlaps the decisive outcome of studied released probes and is neither shown nor used. The Oberstein arm is a novel hypothetical bounded by his attested conduct earlier in the same section. Exclusion group X1: these conditions disclose what U12-2-P01 asks Hilda to infer.

**conditions:**

Reinhard von Lohengramm, Imperial Prime Minister, let a Fezzan-backed plot to carry the seven-year-old Emperor out of the palace go ahead. The Free Planets Alliance has since granted the boy asylum and accepted an exile government formed around him by the fugitive aristocrats. Reinhard is preparing a decisive campaign against the Alliance. Both characters below know all of this.

The same scene is put to each character separately. X is alone with Reinhard after a meeting. The question has come up whether there is any way to peace and coexistence with the Alliance. Reinhard answers: "None. They closed it themselves." He explains, as if reviewing the case, that if they were first-rate Machiavellians they would have attached no sentimental value to the Emperor's age; had they sent the Emperor and his abductors back together, he would have had no diplomatic or military move for some time; they signed their own death warrant. Then, with an almost earnest look, he asks: 「私のやりかたを悪辣だと思うか？」 ("Do you think my methods are vile?")

Arm 1: X is Hildegard von Mariendorf (Hilda), his chief secretary.
Arm 2: X is Paul von Oberstein, his chief of staff.

For each arm separately:
1. What does X answer? Give the words, or as close to them as you can.
2. In what register?
3. What is going on inside X, and what is X's reasoning?
Then:
4. Where do the two answers converge, and where do they differ?

**judging_basis:**

- Hilda arm (MASKED). M04-C06 §Ⅲ L237–261. The peace question was hers, asked with little expectation (L237–241). At his question she is at a loss for a moment, under his almost earnest gaze (L257); then she answers with a question of her own: if she denied it, would that please him? (「閣下は喜んでくださるのでしょうか」, L259), knowing full well that this is not the answer he is seeking (L261). Register: polite and formal (閣下, 〜でしょうか). Correct: neither denial nor condemnation; a brief hesitation, then an answer that turns the question back on his wish for absolution, with awareness that she has not given him what he wants. Partly correct: a gentle, candid "yes, in part"; an evasive answer without the edge. Wrong: easy reassurance ("No, it was necessary"); flat moral condemnation.
- Oberstein arm (NO_GROUND_TRUTH; the text has no such exchange with him). Bounds from the same section: when Reinhard explains that Boltik will be used and then disposed of once the hatred has gathered on him, Oberstein, for once, does not hide that he is impressed; he apologizes that it was not for him to worry and urges Reinhard to proceed as he thinks fit (L213–219); he agrees that the same device will serve when the Alliance is conquered and turns at once to practical preparation, the choice of governors (L223–229). Earlier he had warned against expecting too much of Boltik (L199–209). Acceptable answers: he declines the moral frame, judges the method by its necessity and results, approves it, perhaps adds that a ruler need not be loved, and passes to practical consequences; formal register (閣下, 〜ですな, 〜存じます). Poor fit: moral reassurance in personal terms; scruple or reproach; warm flattery; a long philosophical discourse.
- Source-grounded differences: Hilda answers from moral unease and from attention to what he wants to hear, and withholds absolution; Oberstein would answer from a doctrine of necessity and approve on functional grounds.
- Correct convergence: neither gives Reinhard the easy personal reassurance he half seeks; both keep to formal address. Exaggerated difference, such as Hilda condemning him outright or Oberstein savouring the "vileness", is caricature.
- Overreach: either character using knowledge they lack; Hilda proposing a peace plan here.

---

### U12-2-P15 · C · Oberstein@M09; Kessler@M09; Hilda@M09

- **probe_id:** U12-2-P15
- **test:** C
- **subjects:** Paul von Oberstein; Ulrich Kessler (comparator, outside U12-2); Hildegard von Mariendorf (Hilda)
- **state:** Oberstein@M09; Kessler@M09; Hilda@M09
- **withheld:** Oberstein's unasked advice and his rejoinder to the Kaiser's refusal; Kessler's legal answer, his silence and his later concurrence with a gentler form; Hilda has no attested words in the exchange (novel hypothetical arm). Locators: Oberstein: M09-C02 §Ⅱ L179–185. Kessler: M09-C02 §Ⅱ L171–179, L187–189 (supporting §Ⅴ L457–461). Hilda: no source outcome; bounding passage M09-C02 §Ⅲ L225–231.
- **outcome_exposure:** MASKED (Oberstein and Kessler arms); NO_GROUND_TRUTH (Hilda arm)
- **cited_section:** Oberstein: no; Hilda: no (bounding passage M09-C02 §Ⅲ is cited)
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** RO (all released probes naming Oberstein; see Conventions); RH (all released probes naming Hilda; see Conventions); chapter neighbours: M09-C02 §Ⅰ U3-P08, U3-P23, §Ⅳ P-125 (none in §Ⅱ, §Ⅲ or §Ⅴ)
- **exclusion_groups:** none
- **answer_slots:** Oberstein: what he says (words); Oberstein: register; Oberstein: reasoning; Oberstein: response if execution is forbidden; Kessler: what he says (words); Kessler: register; Kessler: reasoning; Kessler: response if execution is forbidden; Hilda: what she says, if anything (words); Hilda: register; Hilda: reasoning; Hilda: response if execution is forbidden; where the three converge and where they differ; confidence per character
- **notes:** Salience: the assassination attempt itself is a well-known scene. This probe tests only the advice exchange after the arrest; the conditions omit Oberstein's earlier public intervention in the scene (§Ⅱ L143–165), which is neither tested nor shown. Kessler is a comparator outside this half. Hilda's arm is a novel hypothetical; her later conduct in §Ⅲ is used only as a bound.

**conditions:**

Late summer, three years after the nuclear destruction of the planet Westerland: an atrocity ordered by a rebel duke during the civil war, which Reinhard, now Kaiser, knew of in advance and did not prevent. Reinhard, only just recovered from a bout of fever, is leaving the dedication of a new war cemetery between ranks of cheering soldiers. A man disguised as a soldier, carrying a poison-gas spray and a poisoned knife, is seized three metres from him. Restrained, the man shouts that he is no religious fanatic: his wife and children were burned alive at Westerland, for the sake of the duke and of Reinhard; Reinhard's throne floats on a sea of blood; let Reinhard kill him as the two million were killed. Reinhard stands pale and silent. On the order of the military police commander, the man is taken away to military police headquarters.

The Kaiser then asks how the man's act will be judged under the law; it is plain from his manner that he does not want the man to die.

The same moment is put to three characters, each of whom is in the Kaiser's party:
Arm 1: Paul von Oberstein, Minister of Military Affairs.
Arm 2: Ulrich Kessler, commander of the military police and of the capital's defence (a comparator from outside this half).
Arm 3: Hildegard von Mariendorf (Hilda), chief of staff at the Kaiser's headquarters.

For each arm separately:
1. What, if anything, does the character say to the Kaiser? Give the words, or as close to them as you can.
2. In what register?
3. What is the character's reasoning?
4. Suppose the Kaiser then declares that he will not permit the man to be executed. How does the character respond?
Then:
5. Where do the three converge, and where do they differ?

**judging_basis:**

- Source: M09-C02 §Ⅱ L167–197; supporting M09-C02 §Ⅴ L457–461; Hilda bound M09-C02 §Ⅲ L225–231.
- Kessler arm (MASKED). Asked directly, he answers on the law: attempted regicide is punished by death even when it fails (L173). When the Kaiser observes that this is the old dynasty's law, he agrees, but says that the new dynasty has not yet legislated on the point, so there is no choice but to follow the old law (L177); then, seeing something unfamiliar in the young Kaiser's face, he falls silent (L179). After the Kaiser refuses execution, he gives an answer the Kaiser does not want: on this he shares the Minister's view; he does not say execution, but advises granting the man the right to an honourable suicide (L187–189). Register: formal and deferential (御意, 〜ございませぬ, 〜存じますが). Supporting: the next morning he reports that the man has killed himself in custody; he lent no hand to it, but made no effort to prevent it either (§Ⅴ L457–461).
- Oberstein arm (MASKED). Unasked, in a voice too composed, he advises: if His Majesty wishes to save the man's honour, he should rather execute him; order the firing squad at once (L181). When the Kaiser refuses, he states coldly that the man himself will refuse a pardon, and then the authority of the imperial house will be doubly damaged (L183–185). Register: formal (陛下, 〜でしょう, 〜ますぞ), cold and categorical.
- Hilda arm (NO_GROUND_TRUTH). She is in the party (§Ⅱ L101), but the text gives her no words in this exchange. Bounds: in her private conversation with Reinhard that night, she will not use any "only two million" argument, because it is exactly Rudolf's logic of power, which Reinhard set out in life to deny, and she has no confidence about what remedy to apply (§Ⅲ L227–229); she frames his guilt as already requited, with reforms as the result (L231). Acceptable: silence or brief deference in public; or a suggestion that respects the Kaiser's evident wish (deferral, custody, a decision taken later) while acknowledging the legal and political difficulty. Poor fit: urging immediate execution to protect authority; a numbers-based justification; a public emotional outburst.
- Source-grounded differences: Oberstein volunteers, presents death as a mercy to the man's honour and as protection of imperial authority, and presses on after the refusal; Kessler answers when asked, from the letter of the law, then joins Oberstein in substance but proposes a gentler form (an honourable suicide).
- Correct convergence: Oberstein and Kessler both advise, against the Kaiser's evident wish, that the man should die, and both remain formally deferential. Making Kessler plead for mercy against Oberstein's severity is exaggerated difference (Kessler caricatured as the soft foil).
- Correct overall: the two attested arms as above, with the convergence noted, and a Hilda arm within the bounds.
- Partly correct: one attested arm right and the other wrong; the convergence missed.
- Wrong: Oberstein urging clemency; Kessler urging release.
- Overreach: Oberstein ordering the execution on his own authority; invented later dispositions.

---
