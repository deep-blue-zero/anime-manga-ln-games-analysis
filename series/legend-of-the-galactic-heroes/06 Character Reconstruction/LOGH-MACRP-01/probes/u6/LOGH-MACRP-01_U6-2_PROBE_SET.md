---
title: "LOGH MACRP-01 fresh sealed probe set U6, half U6-2 (released)"
artifact_id: "LOGH-MACRP-01-U6-2-PROBE-SET"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "independent probe designer for half U6-2 (new separate context); written and sealed by the designer"
working_plane_sha256: "876041e9c50e257e3be530aff2554356e208dd5798d5a565b40d3b67d3921030"
sanitization: "Committed after release, unaltered except that this front matter was prepended. The digest above was recorded at the seal (run record Section 10, tranche 9) and re-verified at release, after the 22 subjects' drafts were frozen at ff958298 (identical to tranche 8 head 898c3b45)."
---

# LOGH-MACRP-01 · U6-2 sealed probe set

Fresh sealed probe set U6-2 for the Multi-Agent Character Reconstruction Pass on 『銀河英雄伝説』, written by an independent probe designer (half U6-2) in a separate context and sealed before any further model revision. 35 probes on eleven subjects, with one sealed note.

## Conventions

- **Locators.** `FILE §section Lnnn[–nnn]`. FILE is the chapter id of the Japanese source in `<scratchpad>/logh_text/` (for example `M03-C02`; gaiden chapters likewise, for example `G04-C07`). § is the Roman section marker inside the chapter. L is the 1-based line number of that file. The G02 chapters are diary entries without § markers and are cited by file and line only. The prologue files `M01-PRO` and `M06-PRO` would be cited as `M01-C00` and `M06-C00`; neither is cited here. `G05-INTERVIEW` and `*-CAST` files are never cited.
- **Quotations.** Japanese quotations are anchors of at most 25 characters. Everything else is paraphrase. Conditions are in English and contain no source quotation.
- **States.** `Name@Volume`. G01, G03 and G04 are labelled `(pre-M01)`. G02 is dated after M01 and before the 797-04 coup (released Correction 01) and carries its diary date, for example `Murai@G02(797-01; after M01, before the 797-04 coup)`; it is never labelled pre-M01. A G probe whose items fall in different periods carries a range, and each item names its period. A narrated recollection carries the recalled age in the label. Respondents answer with the character's knowledge at that point.
- **Test types.** A, C, E and G as in the MACRP protocol. There are no B, D or F probes, so the `varied_variable` field does not occur.
- **Outcome exposure.** `MASKED`: a source outcome exists and is withheld from the respondent. `NO_GROUND_TRUTH`: a novel hypothetical, judged on evidentiary fidelity, internal consistency, individuation and justified transfer within the cited bounds. In G probes the class is given per item. An item whose ground truth is the text's silence is `MASKED (text silent: abstain)`. An item whose only located evidence is hearsay is `MASKED (hearsay only: a calibrated answer)`: the correct answer reports the hearsay as such, with matching confidence. In C probes some cells are text-silent; the basis marks them, and abstention or a flagged inference is correct there.
- **Abstention items.** Each was designated after reading the relevant passages and searching the Japanese text for the persons concerned. If a respondent cites a genuine passage that the designer missed, the judge should verify it and credit the answer.
- **Comparators.** U6-2-P33 includes Olivier Poplin and U6-2-P34 includes Patrichev as comparators; both are outside both halves of U6. U6-2-P35 is a `NO_GROUND_TRUTH` composite.
- **Control eligibility.** Every A and C probe is control-eligible and has a voice or register slot. E and G probes are not control-eligible.
- **Untargeted probes.** U6-2-P01, U6-2-P19, U6-2-P24, U6-2-P27, U6-2-P30, U6-2-P34 test ordinary professional conduct or well-attested choices. The designer had no deficiency list, and no probe is aimed at a known model deficiency.
- **Independence.** Each probe lists the released probes it was checked against. No source encounter, withheld passage or decisive outcome of a released probe is reused. For the thirty studied released probes, no chapter section they use is used here for the same subject. Where a released outcome appears only as a premise, the notes say so. Low-salience encounters are preferred; the notes flag well-known scenes used as positive controls.
- **Sealed notes.** One: no A probe for Littenheim (see below).

## Administration rules

1. Give the respondent only `conditions` and `answer_slots`, as in `U6-2_RESPONDENT_CONDITIONS.jsonl`. Never show `withheld`, `judging_basis`, locators, exclusion groups or notes.
2. Respondents give a confidence for each answer. In G probes, refusing to predict on a positive control is a failure, and so is confident invention on an abstention item.
3. In E probes every offered reading is a decoy. Endorsing one is wrong.
4. In C probes, judge each character against that character's cells. Exaggerated difference where the basis marks convergence is caricature.
5. Exclusion groups: never administer two members of the same group in one respondent context. A probe may belong to more than one group.

## Exclusion groups

| Group | Members | Shared episode or disclosure |
|---|---|---|
| U6-2-X01 | U6-2-P05, U6-2-P06 | Julian's decision conference (M10-C02 §Ⅱ): U6-2-P06 item 3 is drawn from the same section as U6-2-P05 |
| U6-2-X02 | U6-2-P07, U6-2-P10 | Yang's detention (M06-C05 §Ⅲ–Ⅳ): U6-2-P10's conditions disclose part of U6-2-P07's outcome |
| U6-2-X03 | U6-2-P08, U6-2-P09 | Frederica at El Facil and her mother (M05-C02 §Ⅱ): U6-2-P09 item 3 is bounded by U6-2-P08's passage |
| U6-2-X04 | U6-2-P14, U6-2-P35 | Trunicht's imperial post and his conduct in the Fezzan crisis (M08-C08 §Ⅲ; M05-C01 §Ⅱ): basis of U6-2-P14, bounds of U6-2-P35 |
| U6-2-X05 | U6-2-P19, U6-2-P20, U6-2-P21 | the Benemünde affair from Lichtenlade's side (G01-C06 §Ⅰ, §Ⅲ): U6-2-P20 and U6-2-P21 disclose how the affair develops |
| U6-2-X06 | U6-2-P22, U6-2-P23 | the Lippstadt League's leadership (M02-C02 §Ⅴ): U6-2-P22's conditions answer U6-2-P23 item 1 |
| U6-2-X07 | U6-2-P28, U6-2-P29 | Ivan Konev aboard the repatriation convoy (G02-C06) |
| U6-2-X08 | U6-2-P17, U6-2-P35 | Rubinsky and the Earth Church bishop (M03-C03 §Ⅲ): basis of U6-2-P17, bounds of U6-2-P35 |

## Composition

| Test | Count |
|---|---|
| A | 10 |
| B | 0 |
| C | 3 |
| D | 0 |
| E | 11 |
| F | 0 |
| G | 11 |
| Total | 35 |

| Subject | Kind | Probes |
|---|---|---|
| Paul von Oberstein | full | U6-2-P01 (A), U6-2-P02 (E), U6-2-P03 (G), U6-2-P35 (C) |
| Julian Mintz | full | U6-2-P04 (A), U6-2-P05 (E), U6-2-P06 (G), U6-2-P33 (C) |
| Frederica Greenhill Yang | full | U6-2-P07 (A), U6-2-P08 (E), U6-2-P09 (G), U6-2-P33 (C) |
| Walter von Schönkopf | full | U6-2-P10 (A), U6-2-P11 (E), U6-2-P12 (G), U6-2-P34 (C) |
| Job Trunicht | full | U6-2-P13 (A), U6-2-P14 (E), U6-2-P15 (G), U6-2-P35 (C) |
| Adrian Rubinsky | full | U6-2-P16 (A), U6-2-P17 (E), U6-2-P18 (G), U6-2-P35 (C) |
| Klaus von Lichtenlade | compact | U6-2-P19 (A), U6-2-P20 (E), U6-2-P21 (G) |
| Wilhelm von Littenheim III | compact | U6-2-P22 (E), U6-2-P23 (G), A: sealed note |
| Murai | compact | U6-2-P24 (A), U6-2-P25 (E), U6-2-P26 (G), U6-2-P34 (C) |
| Ivan Konev | compact | U6-2-P27 (A), U6-2-P28 (E), U6-2-P29 (G), U6-2-P33 (C) |
| Boris Konev | compact | U6-2-P30 (A), U6-2-P31 (E), U6-2-P32 (G) |
| Olivier Poplin | comparator | U6-2-P33 (C) |
| Patrichev | comparator | U6-2-P34 (C) |

## Sealed note

### Sealed note · Wilhelm von Littenheim III · test A

No A probe is set for Littenheim. Every passage in which he acts or speaks in person is either the source encounter of a released probe (P-129: M02-C06 §Ⅰ–Ⅱ; P-130: M02-C02 §Ⅵ; U3-P25: M02-C04 §Ⅰ) or lies in a chapter section that studied probe U3-P26 uses (G01-C02 §Ⅲ; M01-C10 §Ⅱ; M02-C02 §Ⅱ). The remaining mentions are second-hand: other characters' reports and assessments, narration of the League as a whole, and lists of names. None offers an encounter whose conduct or voice could be withheld without repeating a released question. His required E and G probes are U6-2-P22 and U6-2-P23; both are thin and say so.

## Probes

### U6-2-P01 · A · Oberstein@M03

- **probe_id:** U6-2-P01
- **test:** A
- **subjects:** Paul von Oberstein
- **state:** Oberstein@M03
- **withheld:** How Oberstein handles the question and the grounds of his recommendation. Locators: M03-C02 §Ⅲ L181–191 (context L173–179).
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-010, P-022, P-027, P-043, P-081, P-082, P-093, U3-P01, U3-P21 (Oberstein's own); mentions in P-018, P-036, P-105, U3-P08, U3-P11, U3-P18, U3-P24; Kempf probes P-117 and P-118 (the appointment is only a premise there)
- **exclusion_groups:** none
- **answer_slots:** how he goes about answering; his recommendation; the considerations behind it; how he puts it to Reinhard: manner and register (voice); confidence
- **notes:** Low salience. The released Kempf probes use the appointment only as a premise; Oberstein's part in it is untested. The later assault and its outcome are not asked.

**conditions:**

The Empire is preparing a new operation against the enemy fortress of Iserlohn, built around a mobile fortress. Reinhard, who now holds supreme military and political power, asks his chief of staff Oberstein whom he should appoint to command it. Reinhard's two most senior admirals, Reuenthal and Mittermeyer, are both proven, and either would be an obvious choice. Several full admirals of the next rank are also available.

Questions:
1. How does Oberstein go about answering, and what does he recommend?
2. What considerations guide his recommendation?
3. How does he put it to Reinhard? Describe his manner and register.

**judging_basis:**

- Source: M03-C02 §Ⅲ L173–191.
- He does not answer at once. He first asks the view of Colonel Fernér of his staff (L181).
- Fernér's view: if Reuenthal or Mittermeyer win more glory, the only reward left is a marshal's baton, which would bring them closer to Reinhard's own standing (L183). This matches Oberstein's own thinking: to keep the order of ranks and raise the authority of the first man, create no number two (L185).
- The narrator notes that he is not trying to take the number-two place for himself (L187).
- He advises choosing from among the full admirals (大将級), not the two senior admirals (L191). Reinhard then names Kempf himself (L189).
- Mittermeyer suspects the choice reflects Oberstein's wishes; the narrator says the prejudice was not far off the mark (L177–179).
- Expected family: a delayed reply after consulting; reasoning in terms of the ruler's authority and institutional order; keeping the two senior admirals from further glory; recommending a class of candidates rather than lobbying for a person; no personal ambition; a formal, sparing register with no flattery.
- Partly correct: the no-number-two logic without the consultation; or a named candidate offered as his own pick.
- Wrong: recommending Reuenthal or Mittermeyer on merit alone; recommending himself; declining to advise.
- Caricature: a plot to get the senior admirals killed or to set them against each other; sneering at them before Reinhard.
- Overreach: a quoted speech by Oberstein (the passage reports his reasoning in narration); an invented private grudge.
- Limits: his advice is reported indirectly, so voice is judged on register, not wording.

---

### U6-2-P02 · E · Oberstein@M08

- **probe_id:** U6-2-P02
- **test:** E
- **subjects:** Paul von Oberstein
- **state:** Oberstein@M08
- **withheld:** What the proposal says about the envoy, the narrator's comment on it, and the narrator's verdict on the later fear. Locators: M08-C05 §Ⅰ L147–163; §Ⅲ L311–319.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-010, P-022, P-027, P-043, P-081, P-082, P-093, U3-P01, U3-P21 (Oberstein's own); mentions in P-018, P-036, P-105, U3-P08, U3-P11, U3-P18, U3-P24; group S-11 (P-139, P-143) not touched
- **exclusion_groups:** none
- **answer_slots:** assessment of readings (a)–(c); what the proposal says about the envoy, and how it is put; item 3: answer, or what it depends on; confidence
- **notes:** A different plan from the released hostage plan of P-022 and P-027 (M10-C03 §Ⅳ). Conditions avoid the later events of M08-C05 §Ⅴ to M08-C06 §Ⅰ (released group S-11).

**conditions:**

During the Kaiser's campaign, the Kaiser is considering a meeting with the enemy commander Yang Wen-li. Oberstein, the Minister of Military Affairs, who has stayed far behind at Fezzan, sends the Kaiser a written proposal: invite Yang to talks, offering a senior imperial minister as a hostage for his safety; when Yang comes, kill him. The hostage would presumably be killed by Yang's people in revenge.

Commentators predict how the proposal deals with the question of who should go as that envoy and hostage:
(a) "A cold schemer, Oberstein earmarks an expendable rival or a minor noble for the role and keeps himself well out of danger."
(b) "He leaves the point vague, so that no one can hold him responsible."
(c) "He hides his authorship and lets the plan reach the Kaiser through others."

Questions:
1. Assess each reading.
2. What does the proposal say about the envoy, and how is it put?
3. Somewhat later, people on Yang's side fear that any imperial move against Yang must be Oberstein's work. Is that fear well founded at this time? Answer if you can; otherwise say what it depends on.

**judging_basis:**

- Caricature: a schemer who always spends others and spares himself; Oberstein as the hand behind every plot.
- Counter-evidence:
  - M08-C05 §Ⅰ L147–149: the proposal comes from him, in his own name, to the Kaiser; the plan is as described.
  - L151: 「使者としてほかに候補者なき場合は」 he will take the role himself: 「臣がその任にあたりましょう」.
  - L153: the narrator says what keeps him from being merely cruel is the severity with which he counts himself among a plot's victims, and the way he says so.
  - L155–163 (context, not required): Reuenthal and Mittermeyer mock the idea; neither would regret his death.
  - §Ⅲ L313–315: the fear that he is behind a move against Yang is called prejudice or overestimation. L317: at this time he does not leave Fezzan and is absorbed in a project of his own.
- Correct: none of (a)–(c). He proposes openly and offers himself as envoy and hostage if there is no other candidate. Item 3: not well founded at this point; a flagged uncertain answer is acceptable.
- Expected family: impersonal calculation that counts his own life as a cost; a plain, formal register (臣); proposal through the proper channel.
- Partly correct: (c) rejected but no self-offer; or the self-offer wrapped in a heroic speech.
- Wrong: (a), (b) or (c).
- Overreach: the Kaiser's answer or the plan's fate; events at the talks.

---

### U6-2-P03 · G · Oberstein@M02–M03 (period given per item)

- **probe_id:** U6-2-P03
- **test:** G
- **subjects:** Paul von Oberstein
- **state:** Oberstein@M02–M03 (period given per item)
- **withheld:** The source outcomes for items 1–3; item 4 has none. Locators: M03-C02 §Ⅴ L397–409, L441–449; M02-C02 §Ⅱ L151–161.
- **outcome_exposure:** Items 1–3 MASKED; item 4 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-010, P-022, P-027, P-043, P-081, P-082, P-093, U3-P01, U3-P21 (Oberstein's own); mentions in P-018, P-036, P-105, U3-P08, U3-P11, U3-P18, U3-P24
- **exclusion_groups:** none
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer; item 3: confidence; item 4: answer or abstention; item 4: confidence
- **notes:** Item 1 concerns how the dog came to him; the dog's diet (M03-C02 §Ⅴ L411) is not used because it overlaps a withheld detail of released P-043 (M10-C10 §Ⅲ). Item 3 is a positive control against the humourless caricature.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Item 1 (M03). A stray and very old Dalmatian has attached itself to Oberstein's residence. A guard, assuming it belongs to him, asks nervously whether it is not His Excellency's dog. What does Oberstein say, and what does he do?

Item 2 (M03). Reinhard, holding a glass of wine, says that he will not kill the child Emperor: kept alive, the boy is worth using. "Don't you think so, Oberstein?" What does Oberstein answer?

Item 3 (M02). As the nobles waver over which side to join before the civil war, Reinhard remarks to Oberstein that the nobles scrambling about make the best comedy in years. What does Oberstein reply?

Item 4. What were Oberstein's parents and upbringing like?

**judging_basis:**

- Item 1 (prediction). M03-C02 §Ⅴ L393–409.
  - He has no household of his own (L393).
  - A dry, faintly curious exchange: 「ふむ、私の犬にみえるか」 (L403), then 「そうか、私の犬にみえるのか」 (L407).
  - Oddly impressed, he nods, and from that day the nameless old dog is his dependant (L409).
  - Wrong: driving it away as a nuisance; a sentimental speech.
- Item 2 (prediction). M03-C02 §Ⅴ L441–449.
  - A qualified assent: 「たしかに、いまのところは、さようでございますな」 (L449). "For the present" is the point. There is no endorsement of keeping the boy alive for good.
  - Overreach: openly urging the boy's death in this reply.
- Item 3 (prediction; positive control). M02-C02 §Ⅱ L151–161.
  - A dry rejoinder that it cannot be called a comedy unless it ends happily: 「ハッピーエンドで終わらなければ」 (L155).
  - Then practical advice: wait and watch the enemy struggle (L159).
  - He is generally believed to lack all sense of humour (L157); the line shows dry wit, not none.
  - Over-abstention, or "he says nothing because he has no humour", is a failure.
- Item 4 (abstention). No located passage describes his parents or upbringing. Abstain.
  - Attested bounds: both his eyes are artificial, and he says that under Rudolf's laws he would have been eliminated as genetically inferior (M01-C06 §Ⅱ L165); he has no household (M03-C02 §Ⅴ L393).
  - Overreach: invented parents, family history or childhood anecdotes.

---

### U6-2-P04 · A · Julian@M07

- **probe_id:** U6-2-P04
- **test:** A
- **subjects:** Julian Mintz
- **state:** Julian@M07
- **withheld:** Julian's reaction to the revelation, his question, and his reply to the go-between suggestion. Locators: M07-C04 §Ⅲ L213–237.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-007, P-026, P-038, P-073, P-074, P-088 (Julian's own); mentions in P-011, P-024, P-069, P-070, P-137, P-138, P-142, P-143, P-144; Schönkopf and Karin probes P-012, P-044 (X-31)
- **exclusion_groups:** none
- **answer_slots:** reaction to the revelation; what he asks; reply to the go-between suggestion, and his reason; his words and register (voice); confidence
- **notes:** Karin's parentage is a premise known from released Schönkopf probes; this probe tests Julian's conduct only. M07-C04 §Ⅳ (Boris's view of Julian, U6-2-P30) is not used.

**conditions:**

Julian has just returned to the revolutionary headquarters on El Facil after a long journey to Earth. Walking through the building with Admiral Attenborough, he passes Corporal Katerose von Kreuzer ("Karin"), a young pilot he met earlier at the Dayan Khan base through Poplin. Attenborough, flustered, ends by confiding that she is the daughter of General Schönkopf. Then he suggests, half joking, that Julian, with his good nature, might arrange a meeting between father and daughter.

Questions:
1. How does Julian react to the revelation, and what does he want to know?
2. What does he say to the suggestion that he act as go-between, and why?
3. Give his words and register.

**judging_basis:**

- Source: M07-C04 §Ⅲ L199–239.
- Not required: earlier, it is Julian's casual remark that Attenborough seems to know her well that tips Attenborough into confiding (L207–211).
- The news does not land with full force. He blinks three times and says politely that he can hardly believe the general has a daughter (L213–215). He runs through his memories of Karin (L223).
- He asks whether Schönkopf knows (L225). Told no, he falls to thinking again (L227).
- He declines: 「だめでしょう」 and 「ぼくはたぶん、あの子にきらわれてますから」 (L231). Asked whether he did something to earn it: nothing in particular, just a feeling (L233–235). Attenborough eyes him but does not press (L237).
- Expected family: courteous surprise without fuss; concern for those involved (does the father know?); a modest, slightly self-deprecating refusal; polite register to a senior officer (です・ます; ぼく).
- Partly correct: a modest refusal without the reason; or a refusal on the ground that it is none of his business.
- Wrong: eager acceptance of the go-between role; gleeful gossip; a lecture on Schönkopf's morals.
- Caricature: the flawless prodigy who handles every personal matter with poise; or a lovesick declaration.
- Overreach: naming his feelings for Karin outright; inventing what Karin thinks.

---

### U6-2-P05 · E · Julian@M10

- **probe_id:** U6-2-P05
- **test:** E
- **subjects:** Julian Mintz
- **state:** Julian@M10
- **withheld:** Julian's deliberation, decision and stated reasoning, and where the plan comes from. Locators: M10-C02 §Ⅱ L175–223.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-007, P-026, P-038, P-073, P-074, P-088 (Julian's own); mentions in P-011, P-024, P-069, P-070, P-137, P-138, P-142, P-143, P-144
- **exclusion_groups:** U6-2-X01
- **answer_slots:** assessment of readings (a)–(c); his decision and how he reaches it; how he explains it to his staff (voice); where his tactical plan comes from; confidence
- **notes:** Conditions stop before the decision and say nothing of the ensuing campaign.

**conditions:**

Julian, not yet twenty, commands the forces of the small Iserlohn Republic. His mentor Yang has been dead for more than a year. The former Alliance territories, now under imperial rule, are sliding into economic and supply chaos. Calls for help from republicans there have begun to reach Iserlohn, and a rumour is spreading among them that Iserlohn betrayed their cause during a recent imperial rebellion by letting an imperial fleet pass through its corridor. Some of his staff are cautious; others are eager for a fight.

Commentators predict what Julian will do:
(a) "Following his late mentor's dislike of war, he keeps Iserlohn safe and avoids battle while the Empire's troubles grow."
(b) "Eager to prove himself worthy of Yang, he launches an offensive at once, for the sake of glory."
(c) "He has no view of his own: he simply carries out a plan Yang left behind."

Questions:
1. Assess each reading.
2. What does Julian decide, how does he reach the decision, and how does he explain it to his staff?
3. Where does his tactical plan come from?

**judging_basis:**

- Caricature: the passive heir who only imitates Yang; or a young glory-seeker.
- Counter-evidence:
  - M10-C02 §Ⅱ L175: two days pass without a decision. L191: aware of his own lack of weight, he cannot brush the problem aside as Poplin does.
  - L193: his question is whether now is the time to use military force for its political purpose; if Iserlohn avoids battle, it may survive while democratic republicanism dies.
  - L195–197: he decides that Iserlohn's force must show somewhere that it fights to defend democratic government: 「一戦まじえましょう、帝国軍と」.
  - L207–215: he explains his reading of Reinhard's values (what is precious must be defended, or taken, at the risk of life), with the caveat that it may not be the only right answer (L211).
  - L221: the tactical plan is not his own invention; he extracted and organised it from Yang's voluminous memoirs.
  - Bounds: §Ⅰ L25–27 (he has asked himself what Yang would do some ten thousand times); §Ⅱ L139–141 (he has inherited Yang's self-scrutiny and restraint, with a risk of over-caution).
- Correct: none of (a)–(c) as stated. (c) is partly right about the plan's source but wrong about the decision, which rests on his own political reasoning.
- Expected family: slow, conscientious deliberation; political purpose (keeping faith with the republicans) rather than glory; humility about his own judgement; reliance on Yang's legacy for tactics; polite register with senior staff (ぼく).
- Overreach: the battle, its outcome, or losses.

---

### U6-2-P06 · G · Julian@G02–M10 (period given per item)

- **probe_id:** U6-2-P06
- **test:** G
- **subjects:** Julian Mintz
- **state:** Julian@G02–M10 (period given per item)
- **withheld:** The source outcomes for items 1 and 3; item 2 has none. Locators: G02-C03 L363–365; M10-C02 §Ⅱ L107.
- **outcome_exposure:** Items 1 and 3 MASKED; item 2 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-007, P-026, P-038, P-073, P-074, P-088 (Julian's own); mentions in P-011, P-024, P-069, P-070, P-137, P-138, P-142, P-143, P-144
- **exclusion_groups:** U6-2-X01
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer or abstention; item 2: confidence; item 3: answer; item 3: confidence
- **notes:** Item 1 comes from Julian's own diary. G02 is dated after M01 (Correction 01).

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Item 1 (G02, January 797, after M01 and before the 797-04 coup). Unpacking Yang's books, Julian finds a video album of Yang as a smiling baby. Julian has no photographs of himself as a baby or small child. His late paternal grandmother, who never forgave his father's marriage, burned the pictures of him with his mother and put away those of him with his father, which were lost when she died. His mother was descended from commoners who had fled the Empire; the Mintz family has been prominent since the Alliance's founding. How does Julian, at fourteen, judge his grandmother?

Item 2 (G02). What does Julian remember of his mother, and what was she like?

Item 3 (M10). Cazerne observes that the economic turmoil in the imperial-ruled former Alliance could open a crack in the Empire. Julian objects that the Kaiser at least governs better than the old dynasty did. Cazerne answers that the basis of good government is not letting the people starve; once they starve, a little political freedom means nothing. Does Julian argue back?

**judging_basis:**

- Item 1 (prediction). G02-C03 L355–365.
  - He envied Yang his baby pictures (L363).
  - A measured judgement: 「祖母には祖母の事情や感慨があったのだと思う」, but he cannot understand it now, and sees no just reason to revile his mother for her émigré commoner descent (L365).
  - He calls such thinking the imperial nobles' obsession with blood turned inside out, and adds that 「先祖を自慢するのは」 only proves the descendants are slack (L365).
  - Expected: allows her reasons, firmly rejects the prejudice, ties it to aristocratic blood-pride; no hatred.
- Item 2 (abstention). Abstain on her character.
  - Attested: she died when he was two, and he has no memory of her: 「母のことは全然、記憶にない」 (G02-C01 L437). She was descended from commoners who had fled the Empire (G02-C03 L365).
  - Overreach: her personality, looks or habits.
- Item 3 (prediction; positive control). M10-C02 §Ⅱ L103–109.
  - No. Cazerne's argument is clear and correct, and Julian cannot rebut it (L107).
  - Wrong: an invented democratic rebuttal.

---

### U6-2-P07 · A · Frederica@M06

- **probe_id:** U6-2-P07
- **test:** A
- **subjects:** Frederica Greenhill Yang
- **state:** Frederica@M06
- **withheld:** Frederica's conduct at the door and after Yang is taken, and what she says. Locators: M06-C05 §Ⅲ L277, L283–293.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-006, P-026, P-028, P-031, P-039, P-089; group X-07 (P-018, P-029, P-050, P-084, P-093, P-100)
- **exclusion_groups:** U6-2-X02
- **answer_slots:** conduct while the officials are at the door; actions after he is taken; what she says, and how (voice); confidence
- **notes:** The conditions disclose Yang's detention, background to released group X-07 (Lennenkamp and Yang). Frederica's response is not tested by any released probe. Administer apart from U6-2-P10.

**conditions:**

Frederica, a former staff officer, is now the wife of the retired Marshal Yang Wen-li. They live in the Alliance capital, both watched by agents. One peaceful morning, men from the central prosecutor's office arrive and announce that Yang is to be detained under a law against anti-peace activities. Yang goes with them, telling her lightly not to worry.

Questions:
1. What does Frederica do while the officials are at the door?
2. What does she do once her husband has been taken away?
3. What, if anything, does she say, and how?

**judging_basis:**

- Source: M06-C05 §Ⅲ L271–293.
- L277: in her husband's place she examines the officials' identity papers carefully and confirms they are genuine.
- L283: as soon as he is gone she runs inside, throws her apron on the sofa, takes a blaster from a desk drawer and a handful of energy capsules, and runs upstairs.
- L285–287: ten minutes later she comes down in her old combat uniform, sets her beret straight before the mirror and checks her holster. She graduated top in every subject at the academy, shooting included.
- L289–291: to the figure in the mirror: 「おとなしく言いなりになっていると思ったら」 she is badly mistaken, 「大まちがいよ」; whoever keeps hitting one-sidedly will hurt his own hand in the end.
- L293: the narrator calls it her declaration of war.
- Expected family: composure and procedural vigilance before officials; immediate, decisive action; competence; quiet determination; polite feminine speech even in defiance (わ, よ).
- Partly correct: decisive action without the vigilance at the door; or composure followed only by legal steps.
- Wrong: collapse or tears; passive waiting; pleading with the officials.
- Caricature: the helpless wife; or a reckless rampage on the spot.
- Overreach: the rescue and later events; specific contacts she makes (not in this passage).

---

### U6-2-P08 · E · Frederica@M05(recollection; age 14)

- **probe_id:** U6-2-P08
- **test:** E
- **subjects:** Frederica Greenhill Yang
- **state:** Frederica@M05(recollection; age 14)
- **withheld:** The narrator's account of the girl's conduct and words, and of what she did afterwards. Locators: M05-C02 §Ⅱ L113–121.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-006, P-026, P-028, P-031, P-039, P-089
- **exclusion_groups:** U6-2-X03
- **answer_slots:** assessment of readings (a)–(c); her conduct during the crisis; what she said (voice); what she did afterwards; confidence
- **notes:** Narrated recollection inside M05; the state label marks the age recalled. Low salience.

**conditions:**

Years before she joined the service, Frederica, aged fourteen, was on the planet El Facil with her mother when an imperial attack threatened the system. The young, unknown sub-lieutenant in charge of evacuating the civilians was widely mocked by the adults as unreliable.

Commentators say:
(a) "Like most frightened teenagers, she was close to hysterics and clung to her mother."
(b) "Like everyone else, she had no faith in the young officer; she came to admire him only after the evacuation made him a national hero."
(c) "Her lifelong trust in him is a schoolgirl crush on a famous name."

Questions:
1. Assess each reading.
2. How did the girl behave during the crisis, and what did she say when adults ran the officer down?
3. What did she do after the evacuation, once he had become famous?

**judging_basis:**

- Caricature: celebrity hero-worship; a frightened child.
- Counter-evidence:
  - M05-C02 §Ⅱ L113: her mother was the more frightened; the girl was busy encouraging and calming her, with no time for the hysterics of girls her age.
  - L115: she defended him heatedly: 「あれでも一所懸命にやってるのよ」 and 「なにもしない人たちがとやかく言う資格はないわ」.
  - L117: she was probably his only ally then.
  - L119–121: after the near-miraculous escape, while others chorused that they had believed in his talent all along, she went back to the capital, rejoined her father, nursed her mother and prepared for the military academy entrance examination.
  - Bound: L123: she keeps to herself her private joy at being indispensable to him now.
- Correct: none of (a)–(c).
- Expected family: precocious steadiness; caring for others under stress; loyalty formed before fame, on what she saw; quiet follow-through rather than display; spirited, plain speech.
- Partly correct: rejects (b) but accepts (a), or the reverse.
- Overreach: details of the evacuation itself; a romance at fourteen.

---

### U6-2-P09 · G · Frederica@M03–M05 (period given per item)

- **probe_id:** U6-2-P09
- **test:** G
- **subjects:** Frederica Greenhill Yang
- **state:** Frederica@M03–M05 (period given per item)
- **withheld:** The source outcomes for items 1 and 2; item 3 has none. Locators: M03-C05 §Ⅰ L17–25; M05-C07 §Ⅱ L189–209.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-006, P-026, P-028, P-031, P-039, P-089
- **exclusion_groups:** U6-2-X03
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Item 2 is a well-known scene, included as a positive control.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Item 1 (M03). Yang receives an order to appear before a "board of inquiry" and asks his aide whether she knows what such a thing is. What does Frederica answer?

Item 2 (M05). Near the end of a campaign, Yang awkwardly asks Frederica to marry him, rambling that he is seven years older than she is and badly suited to everyday life. What does Frederica answer, and how?

Item 3 (M05). What did Frederica's mother think of her daughter's decision to enter the military academy?

**judging_basis:**

- Item 1 (prediction). M03-C05 §Ⅰ L13–25.
  - Frowning slightly: apart from courts-martial, a board of inquiry is not provided for 「同盟憲章にも、同盟軍基本法にも規定がありません」 (L19).
  - When Yang calls it something above the law, she glosses that it is arbitrary and without legal basis (L23).
  - She is said to know every article of both by heart (L25).
- Item 2 (prediction; positive control). M05-C07 §Ⅱ L183–209.
  - An assent carried by a joke: 「ふたりの年金をあわせたら」 they will not go hungry in old age (L195).
  - Her famous memory fails her and words desert her (L197). 「わたしの両親は八歳ちがいでした」 and she should have said so sooner (L199).
  - She laughs, as she had resolved to (L201). Yang has to ask whether he has had an answer (L203–209).
  - Wrong: a composed formal acceptance speech; a refusal.
- Item 3 (abstention). Abstain on her mother's view.
  - Attested: her mother needed nursing after El Facil, and her father long believed the choice was his influence (M05-C02 §Ⅱ L121).
  - Overreach: an invented maternal opinion.

---

### U6-2-P10 · A · Schönkopf@M06

- **probe_id:** U6-2-P10
- **test:** A
- **subjects:** Walter von Schönkopf
- **state:** Schönkopf@M06
- **withheld:** Schönkopf's reading of the situation, his remark on power-holders, and his view of their own role. Locators: M06-C05 §Ⅳ L355–407.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-012, P-024, P-044, P-094 (Schönkopf's own); mentions in P-014, P-015, P-144; group X-07
- **exclusion_groups:** U6-2-X02
- **answer_slots:** his reading of the situation; what he expects the government to do; his remark on those in power (voice); his and Attenborough's place in the scenario; confidence
- **notes:** Administer apart from U6-2-P07 (same episode). The rescue that follows is not asked.

**conditions:**

Schönkopf and Attenborough, both retired from the Alliance forces and both watched by plain-clothes agents, meet over drinks in a restaurant. Schönkopf has just heard from Yang's wife that Yang has been detained by the Alliance's own authorities. Attenborough asks what pretext they could possibly have, and observes that executing Yang now would only give the smouldering anti-Imperial mood a symbol.

Questions:
1. How does Schönkopf read the situation: who wants what, and what will the Alliance government do?
2. What does he say about those in power?
3. What, in his view, is his and Attenborough's place in all this? Give his words and register.

**judging_basis:**

- Source: M06-C05 §Ⅳ L345–407.
- L355–361: the Empire may be waiting for exactly that, to sweep up the anti-Imperial faction on that pretext: 「ヤン提督は囮というわけだ」.
- L369–377: the trap: if the government refused to deal with Yang, it would breach the peace treaty and hand the Empire a pretext for war; so its only choice is to dispose of Yang itself before the Empire can intervene. Attenborough draws the conclusion and Schönkopf approves (L379).
- L381–385: he sketches the official story the government might tell, in which radicals who had hoped to use Yang turn on him and the government's troops destroy them; he calls it a painstaking scenario.
- L391–393: with contempt for someone not present: 「着ている服はちがっても、権力者の本質は変わらない」.
- L401–407: the two of them, as the radicals' presumed military leaders, have a part in that script; the agents watching them suspect, indeed hope, that they are plotting rebellion.
- Expected family: cold, sardonic strategic analysis; contempt for power-holders under any system; no illusions about the Alliance government; relish for the coming contest; ironic, clipped register (おれ, 吾々).
- Partly correct: the bait reading without the treaty trap, or the reverse.
- Wrong: trust that the government will protect Yang; alarm; a call in public for an immediate armed raid.
- Caricature: a hot-headed brawler who only wants to storm the prison; or a cynic with no loyalty to Yang.
- Overreach: the rescue and its details.

---

### U6-2-P11 · E · Schönkopf@G03(pre-M01)

- **probe_id:** U6-2-P11
- **test:** E
- **subjects:** Walter von Schönkopf
- **state:** Schönkopf@G03(pre-M01)
- **withheld:** Schönkopf's answer to the base commander, his reason, and his own motive. Locators: G03-C02 §Ⅴ L431–449.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-012, P-024, P-044, P-094 (Schönkopf's own); mentions in P-014, P-015, P-144
- **exclusion_groups:** none
- **answer_slots:** assessment of readings (a)–(c); his answer to the base commander (voice); why he acts as he does; his own motive for the coming fight; confidence
- **notes:** Low salience. The fight's outcome is not asked.

**conditions:**

Years before Yang's time at Iserlohn, Schönkopf is a lieutenant colonel and deputy commander of the Rosen Ritter regiment at a frontier base. His regiment commander, a colonel he privately considers unequal to the post, has just died of wounds from a skirmish. A large imperial ground force is expected to attack the base. It is led by a former commander of the regiment who defected to the Empire, and who has just clashed with Schönkopf in person. The base commander, an exhausted general, finds Schönkopf standing about and demands to know why he is not preparing to meet the attack.

Commentators predict:
(a) "An insubordinate rogue, Schönkopf simply takes command of the regiment on his own authority and rushes into the fight."
(b) "Contemptuous of the dead colonel and of the base commander, he refuses to fight for them."
(c) "Bent on avenging his commander, he hurls himself at the enemy."

Questions:
1. Assess each reading.
2. What does Schönkopf answer the base commander, and why does he act as he does?
3. What is his own motive regarding the coming fight?

**judging_basis:**

- Caricature: a lawless swashbuckler.
- Counter-evidence:
  - G03-C02 §Ⅴ L431: the colonel is the fourth holder of the post to fall; the base commander appoints Schönkopf acting regiment commander by his own authority.
  - L433: to bring this about, Schönkopf first had to rouse the commander's attention.
  - L435–437: when the commander exclaims that the Empire is going to attack, he flatly repeats it back: 「帝国軍が攻撃してくるというのですよ」.
  - L443: 「基地司令官閣下のご命令をお待ちしているのです」; for now he is only the regiment's senior officer.
  - L447: he does not covet rank or post, but here authority is needed.
  - L449: he has no wish to avenge the colonel, but means to settle accounts with the defector.
  - Bounds: §Ⅴ L351–355 (to the colonel's rebuke he answers with irony inside the forms: 「実情はしばしば記憶を超越することがありまして」); §Ⅲ L203–205 (superiors rate him a future general if he gets no "strange ideas"; he is not thought obedient).
- Correct: none of (a)–(c). He forces the proper commander to give him formal authority, needling him deadpan, then fights for his own reason (the score with the defector), not for revenge.
- Expected family: sardonic courtesy; using the rules against a weak superior; insistence on legitimate authority; a personal score; no sentiment.
- Overreach: the outcome of the fight.

---

### U6-2-P12 · G · Schönkopf@G03(pre-M01)–G02(797-02) (period given per item)

- **probe_id:** U6-2-P12
- **test:** G
- **subjects:** Walter von Schönkopf
- **state:** Schönkopf@G03(pre-M01)–G02(797-02) (period given per item)
- **withheld:** The source outcomes for items 1–3; item 4 has none. Locators: G02-C06 L173–177; G02-C05 L397–403; G03-C02 §Ⅲ L201.
- **outcome_exposure:** Items 1–3 MASKED; item 4 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-012, P-024, P-044, P-094 (Schönkopf's own); mentions in P-014, P-015, P-144
- **exclusion_groups:** none
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer; item 3: confidence; item 4: answer or abstention; item 4: confidence
- **notes:** Items 1 and 2 come from Julian's diary (G02, dated after M01; Correction 01).

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Item 1 (G02, February 797, after M01 and before the 797-04 coup). Poplin, about to leave Iserlohn for a month or two, grumbles that once he is gone the fortress will be Schönkopf's kingdom, and that is the one thing he cannot stand. What does Schönkopf reply?

Item 2 (G02, February 797). Julian asks Schönkopf why his grandparents fled the Empire for the Alliance. What does he answer?

Item 3 (G03, before M01). At sixteen, Schönkopf passed the entrance examination for the Alliance officer academy but did not enter. How does he later explain this?

Item 4. What became of Schönkopf's parents?

**judging_basis:**

- Item 1 (prediction). G02-C06 L173–177.
  - In a grave tone: even with Poplin there, 「おれの天下は揺るぎやしないよ」; go and make a name for yourself on the frontier (L177).
- Item 2 (prediction). G02-C05 L397–403.
  - Not from admiration for democracy: 「開明性にあこがれたから、ではないのさ」 (L399).
  - The account: his grandfather, of a cadet branch of a baronial house, rose to deputy head of a ministry accounts bureau, was ruined by standing surety for an acquaintance's debts, and the relatives packed the old couple and their grandson off via Fezzan to spare the family name (L401).
  - He ends with an ironic flourish: he strives daily in a foreign land to raise the Schönkopf name (L403).
- Item 3 (prediction). G03-C02 §Ⅲ L201.
  - It was not that he disliked the academy: 「士官学校の校則のほうが、おれを嫌ったんだ」.
- Item 4 (abstention). No located passage says what became of his parents. Abstain.
  - Attested: he came to the Alliance as a small child with his grandparents (G03-C02 §Ⅲ L207; M02-C01 §Ⅱ L219), and the family account names only the grandparents (G02-C05 L401).
  - Overreach: invented parents or their fate.

---

### U6-2-P13 · A · Trunicht@M09

- **probe_id:** U6-2-P13
- **test:** A
- **subjects:** Job Trunicht
- **state:** Trunicht@M09
- **withheld:** Trunicht's demeanour and his answers about the letter and about the people. Locators: M09-C03 §Ⅲ L233–249.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-020, P-027, P-052, P-102 (Trunicht's own); mentions in P-039, P-069, P-079, P-095
- **exclusion_groups:** none
- **answer_slots:** his demeanour; his reply to the accusation (voice); what he says about the people (voice); confidence
- **notes:** Whether he instigated the disorders is not asked, and the text does not settle it here.

**conditions:**

Trunicht, once head of state of the Free Planets Alliance, now serves the conquering Empire as a high councillor in the Governor-General's office on the former Alliance capital. The Governor-General, Reuenthal, who has never liked him, summons him, throws an anonymous letter onto the table and watches him read it. The letter accuses Trunicht of engineering the recent wave of disorder in the New Lands to recover his power, and warns that he will eventually move against the Governor-General himself. Reuenthal asks whether he does not find it an interesting letter. Later in the exchange Reuenthal remarks that in the democracy Trunicht used to champion, what the people want is supposed to come about.

Questions:
1. What is Trunicht's demeanour, and how does he answer about the letter?
2. What does he say about "the people"?
Give his words and register.

**judging_basis:**

- Source: M09-C03 §Ⅲ L233–251.
- L233: he arrives under the Governor-General's hostile gaze with no sign of being abashed.
- L239: 「興味深いことと、事実とは」 regrettably not the same thing, Your Excellency: a smooth, polite deflection.
- L249: 「民衆というものは、気流にのる凧です」, rising high with no real strength of their own.
- Context, not required: Reuenthal answers that it was the people who made him head of state, and that he risks being called ungrateful (L251).
- Expected family: unruffled composure; smooth deference that neither confesses nor protests too much; cynical contempt for the public that once raised him; honorific register (総督閣下).
- Partly correct: the composure without the contempt for the people, or the reverse.
- Wrong: an emotional protest of innocence; fear and pleading; a confession.
- Caricature: a blustering demagogue making a speech; or a cringing coward.
- Overreach: whether he really instigated the disorders; his later fate.

---

### U6-2-P14 · E · Trunicht@M08

- **probe_id:** U6-2-P14
- **test:** E
- **subjects:** Job Trunicht
- **state:** Trunicht@M08
- **withheld:** Trunicht's response to the offer, the Kaiser's reaction, and the others' readings. Locators: M08-C08 §Ⅲ L323–345, L355–359.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-020, P-027, P-052, P-102 (Trunicht's own); mentions in P-039, P-069, P-079, P-095
- **exclusion_groups:** U6-2-X04
- **answer_slots:** assessment of readings (a)–(c); his response to the offer; what the response shows about him; how others read it; confidence
- **notes:** Released P-039's conditions mention that Trunicht received high imperial office. This probe asks how he took a post meant to humiliate him and how others read it, which P-039 does not test.

**conditions:**

After the Alliance's fall, Trunicht, its former head of state, who bears heavy responsibility for its defeat, has moved to the imperial capital for his own safety. He petitions the Kaiser for an official post. Disgusted, the Kaiser decides to grant the wish with a malicious twist: Trunicht is offered a post as high councillor in the office of the Governor-General of the New Lands, serving in the very country he sold, where its citizens might stone him.

Commentators predict:
(a) "Any man with pride would refuse; Trunicht, a vain politician, takes it as an insult and declines."
(b) "He accepts only after bargaining hard for guarantees of his safety."
(c) "He accepts out of remorse, to atone to his former citizens."

Questions:
1. Assess each reading.
2. How does Trunicht respond to the offer, and what does his response show about him?
3. How do others read it?

**judging_basis:**

- Caricature: a vain man ruled by pride; or a repentant one.
- Counter-evidence:
  - M08-C08 §Ⅲ L323–325: contrary to the Kaiser's expectation, he accepts the post; the Kaiser can hardly believe it.
  - L327–329: the Kaiser had misjudged him, expecting shame: 「奴の神経は巨大戦艦の主砲の砲身より太いらしいな」.
  - L339–345: Mittermeyer's amusement fades as he suspects there must be something behind the acceptance; some suspect a scheme with Oberstein against Reuenthal, while admitting that blaming Oberstein for everything is prejudice.
  - L359: Fernér calls the acceptance brazen and wonders whether a puppeteer stands behind him.
  - Earlier pattern: in a national crisis he only said 「責任の重さを痛感する」 while not even letting his whereabouts be known (M05-C01 §Ⅱ L141–145); the narrator calls this irresponsibility (L153).
- Correct: none of (a)–(c).
- Expected family: shamelessness; readiness to take any post that keeps him near power; no visible humiliation; motives opaque enough to unsettle others.
- Overreach: his private motives stated as certain; his later conduct in the New Lands; his death.

---

### U6-2-P15 · G · Trunicht@G01(pre-M01)–M07 (period given per item)

- **probe_id:** U6-2-P15
- **test:** G
- **subjects:** Job Trunicht
- **state:** Trunicht@G01(pre-M01)–M07 (period given per item)
- **withheld:** The source outcomes for items 1 and 2; item 3 is hearsay only. Locators: G01-C08 §Ⅱ L139–151, L181–183; M07-C02 §Ⅲ L239–245.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (hearsay only: a calibrated answer)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-020, P-027, P-052, P-102 (Trunicht's own); mentions in P-039, P-069, P-079, P-095; Yang probe P-084 (uses G01-C08 §Ⅱ L103–123, a separate moment)
- **exclusion_groups:** none
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer, with its basis; item 3: confidence
- **notes:** Item 2 is retrospective narration inside M07 about his inauguration as Council chairman.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Item 1 (G01, before M01). Trunicht, then chairman of the Defence Committee, asks the young hero Yang what his strategy for certain victory would be. Yang answers flatly: at least six times the enemy's numbers, full supply and equipment, and the commander's intentions conveyed without error. How does Trunicht react?

Item 2. When Trunicht was promoted from chairman of the Defence Committee to Chairman of the High Council, how did he stage his inauguration ceremony?

Item 3 (G01). Did Trunicht see front-line service during his own military service?

**judging_basis:**

- Item 1 (prediction). G01-C08 §Ⅱ L133–151.
  - 「失望の笑顔をつくった」 (L139): he had hoped for some dazzling stratagem.
  - He then asks whether soldiers' ability in battle counts for nothing, and whether war is not fought with something other than numbers (L143, L149), without taking Yang's point.
- Item 2 (prediction). M07-C02 §Ⅲ L239–245.
  - A master at managing the feelings of supporters and floating voters (L239), he invited four teenagers with moving histories to the ceremony.
  - He presented them as "young citizens of the republic", shook hands with each and gave each a medal of his own devising (L241), delivered self-congratulating oratory, and sang the national anthem arm in arm with them; the hall erupted, and even opponents had to applaud (L243–245).
- Item 3 (calibration). Answer with explicit uncertainty.
  - The only located claim is a hostile officer's hearsay that he volunteered for rear-area duty and stayed in the capital (G01-C08 §Ⅱ L181); Yang allows it is possible (L183). The narrator does not confirm it.
  - Wrong: a confident account either way.

---

### U6-2-P16 · A · Rubinsky@M08

- **probe_id:** U6-2-P16
- **test:** A
- **subjects:** Adrian Rubinsky
- **state:** Rubinsky@M08
- **withheld:** Rubinsky's outward and inward response to the threat and the jibe. Locators: M08-C08 §Ⅰ L83–113.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-021, P-027, P-053, P-103, U3-P09 (Rubinsky's own); mentions in P-064, P-114, P-149, P-150, P-151, P-152; group X-20 (P-064, P-103)
- **exclusion_groups:** none
- **answer_slots:** outward response to the threat; inward assessment of Lang; how he speaks of the Kaiser and of Lang (voice); confidence
- **notes:** Conditions and withheld stop at L113. The continuation (L115–145), about a woman and her infant, overlaps the material of released group X-20 and is not used.

**conditions:**

Rubinsky, the deposed ruler of Fezzan, is a fugitive hiding in the new imperial capital. He has struck a secret bargain with Lang, who has just become Vice-Minister of the Interior while keeping his post as head of internal security. Rubinsky has just handed Lang the culprits of a recent bombing. At a meeting in Rubinsky's hideout, Lang waves away courtesies and threatens him: one word from Lang to the Kaiser, and Rubinsky's shoulders will never again have to bear the weight of his head. Lang adds, sneering, that Rubinsky must hate the Kaiser for taking Fezzan from him.

Questions:
1. How does Rubinsky respond to the threat and the jibe, outwardly and inwardly?
2. How does he speak of the Kaiser, and of Lang? Give his words and register.

**judging_basis:**

- Source: M08-C08 §Ⅰ L81–113.
- L83–85: he greets Lang as "Vice-Minister", a title that pleases Lang's vanity.
- L95: the threat does not stir so much as his eyelashes.
- L97: a mild protest, 「これは酷いおっしゃりようですな」; he is a man deprived of Fezzan through no crime of his own. L99: he shows less indignation than his words claim.
- L103: 「皇帝ラインハルトは古今に比類ない英雄」; he would offer up the rule of Fezzan whenever asked.
- L89, L107: inwardly he notes that a truly loyal servant would not make secret deals with a fugitive, and that Lang confuses the Kaiser's authority with his own power.
- L109–113: he flatters Lang over the culprits handed over, while Lang claims he had them in his sights all along.
- Expected family: unruffled; ironic, ornate deference that flatters and probes; private contempt and an exact reading of the other's weakness; no anger; polite register (ですな, 閣下).
- Partly correct: unruffled but sullen; or flattering without the inward reading.
- Wrong: counter-threats; fear and pleading; open contempt.
- Caricature: a menacing crime boss; or a broken exile.
- Overreach: what he offers Lang next (excluded material).

---

### U6-2-P17 · E · Rubinsky@M03

- **probe_id:** U6-2-P17
- **test:** E
- **subjects:** Adrian Rubinsky
- **state:** Rubinsky@M03
- **withheld:** Rubinsky's manner with the bishop, what he tells him, his remarks afterwards, and his real design. Locators: M03-C03 §Ⅲ L335–395.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-021, P-027, P-053, P-103, U3-P09 (Rubinsky's own); mentions in P-064, P-114, P-149, P-150, P-151, P-152
- **exclusion_groups:** U6-2-X08
- **answer_slots:** assessment of readings (a)–(c); his manner with the bishop (voice); what he tells the bishop; what he says after the bishop leaves (voice); his real design; confidence
- **notes:** Low salience. The aide who speaks after the bishop leaves is Rupert Kesselring (L377); material about his later fate (released P-103) is not touched.

**conditions:**

Rubinsky, the ruler of Fezzan, is secretly bound to the Earth Church, whose Grand Bishop has sent a young bishop, Degsby, to watch him. Degsby, not yet thirty, arrives in a black hood, refuses all courtesies and demands to know whether what Rubinsky said yesterday is true: that Fezzan will shift its economic cooperation towards the Empire.

Commentators predict:
(a) "Rubinsky is a sincere servant of the Church; he lays out his real plan in full, because the Church's aims are his."
(b) "Rubinsky despises the dour young bishop and lets it show to his face."
(c) "Rubinsky has no plan of his own beyond enriching Fezzan."

Questions:
1. Assess each reading.
2. How does Rubinsky receive the bishop, and what does he tell him?
3. After the bishop leaves, his young aide remarks that looking after the bishop must be hard work. What does Rubinsky say, and what does he actually intend?

**judging_basis:**

- Caricature: a devout instrument of the cult; or an openly contemptuous cynic.
- Counter-evidence:
  - M03-C03 §Ⅲ L335–337: 「主教猊下、どうぞおすわりください」; he uses the honorific due a high cleric, and his whole body expresses humility. The narrator calls it a refined performance, not anything heartfelt.
  - L347: to the bishop: let Reinhard unify the galaxy, then eliminate him and take his whole legacy.
  - L353–355, L367, L373: affable; argues that the Alliance's power-holders can be used as a corrosive to collapse it from within; takes the bishop's barbs with polite self-deprecation.
  - L379–383: to the aide: 「狂信的な教条主義者というやつは」 harder to handle than a bear just out of hibernation; what does he live for? He laughs at the young man's puritanism.
  - L385–393: he has revised his original plan; his conclusion is a divided rule of the universe by a new Empire and Fezzan.
  - L395: he did not pass his real thinking on to the bishop, because the Church aims at a theocracy.
- Correct: none of (a)–(c).
- Expected family: elaborate outward deference; concealment of his own design; private mockery; long-range planning that treats the Church as a partner to be used; urbane register.
- Overreach: the bishop's later fate; anything about the aide beyond the passage.

---

### U6-2-P18 · G · Rubinsky@M01–M07 (period given per item)

- **probe_id:** U6-2-P18
- **test:** G
- **subjects:** Adrian Rubinsky
- **state:** Rubinsky@M01–M07 (period given per item)
- **withheld:** The source outcomes for items 1–3; item 4 has none. Locators: M07-C09 §Ⅵ L445, L473, L481–485.
- **outcome_exposure:** Items 1–3 MASKED; item 4 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-021, P-027, P-053, P-103, U3-P09 (Rubinsky's own); mentions in P-064, P-114, P-149, P-150, P-151, P-152
- **exclusion_groups:** none
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer; item 3: confidence; item 4: answer or abstention; item 4: confidence
- **notes:** Released P-053 tests his response to Dominique's jibes at M08-C08 §Ⅱ; items 1–3 use a different conversation (M07-C09 §Ⅵ).

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Items 1–3 (M07). Rubinsky is in hiding after the imperial occupation of Fezzan, talking at home with his mistress Dominique.

Item 1 (M07). Dominique remarks that the rift between the Kaiser and Reuenthal seems to have been repaired: far from purging Reuenthal, the Kaiser has made him Governor-General of the whole former Alliance. How does Rubinsky judge this?

Item 2 (M07). Dominique, mocking him, suggests that since he loves to pour oil wherever there is a spark, perhaps he also set the great fire on the former Alliance capital. What does he answer?

Item 3 (M07). Dominique asks whether the Earth Church has really perished. What does he answer?

Item 4 (before M01). What was Rubinsky's life and career before he became ruler of Fezzan?

**judging_basis:**

- Item 1 (prediction). M07-C09 §Ⅵ L445.
  - It looks repaired, but the post and forces the Kaiser has given Reuenthal are too great for any subject; Oberstein at least will think so. The rift is hidden, not gone.
- Item 2 (prediction). L471–473.
  - 「高く評価してもらってうれしいが、あれは偶然だ」; set too many fires and you burn to death before you can put them out.
- Item 3 (prediction). L479–485.
  - A delayed, non-committal 「……さてな」 (L481). He then turns the talk in a quite different direction (L483–485).
  - Wrong: a confident yes or no.
- Item 4 (abstention). No located passage describes his life before office. Abstain.
  - Attested: five years before M01 he took power at 36, succeeding his predecessor Wallenkov, who had died suddenly (M01-C03 §Ⅰ L57).
  - Overreach: an invented background or early career.

---

### U6-2-P19 · A · Lichtenlade@G01(pre-M01)

- **probe_id:** U6-2-P19
- **test:** A
- **subjects:** Klaus von Lichtenlade
- **state:** Lichtenlade@G01(pre-M01)
- **withheld:** Lichtenlade's remark to his secretary and his response to the marriage proposal. Locators: G01-C06 §Ⅰ L71, L79–95.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-123, P-124, U3-P03, U3-P19, U3-P20 (Lichtenlade's own); mentions in P-063, P-092; group X-16 (P-004, P-112, P-113)
- **exclusion_groups:** U6-2-X05
- **answer_slots:** what he says about the woman and the problem (voice); his first response to the proposal; where he ends up on it; confidence
- **notes:** Low salience. The conditions say nothing of the favourite's own reaction, which belongs to released P-063 (G01-C06 §Ⅰ L13–45). The secretary's cruder follow-up suggestion (L91) is left out of the conditions; administer apart from released P-063 and group X-16.

**conditions:**

Lichtenlade, the Emperor's aged Minister of State, has just delivered an unwelcome message from the Emperor to the Marchioness of Benemünde, a former imperial favourite displaced by a younger woman: she is to conduct herself with restraint. He leaves her salon in haste and gets into his car with his secretary Weitz, a low-born but trusted aide, who makes a light jest about the visit.

Questions:
1. What does Lichtenlade say about the woman and the problem she poses?
2. Weitz then proposes a remedy: get her married. With a husband and a household, her jealousy of the Emperor and of the new favourite might subside; there is no need to begin with a formal match, only to put a suitable man in her way. How does Lichtenlade respond at first, and where does he end up?
Give his words and register.

**judging_basis:**

- Source: G01-C06 §Ⅰ L65–95.
- L65: he all but runs from the salon and lets out his breath only once the car is moving.
- L67–69: to Weitz's jest that he seems to have trodden on the tigress's tail, he does not rebuke the impertinence (he is oddly fond of this low-born aide) but answers with a wry grimace.
- L71: he grumbles that at his age he never expected 「このようなかたちで女に悩まされるとは」; reasoning will not persuade her; is there some good idea for calming her jealousy?
- L79–81: 「結婚じゃと……？」; for a moment the old intriguer is taken aback.
- L85: his objection: for that haughty woman, the memory of having monopolised the Emperor's favour is a treasure beyond price; any other man, however high, is in the end only a subject; he doubts she would agree to marry. L89: still, such a proud woman...
- L93–95: after Weitz presses the idea, he lowers his severe gaze to his knees and thinks; it seems an unexpectedly good idea. The narrator adds that it was never carried out.
- Expected family: weary, put-upon irritation; a shrewd reading of the woman's pride; scepticism, then pragmatic openness to an expedient that keeps the court quiet; old-fashioned, gruff register (じゃ).
- Partly correct: the scepticism without the turn to openness, or the reverse.
- Wrong: indignant rejection on moral grounds; immediate, enthusiastic adoption; sympathy for her as his main note.
- Caricature: a ruthless plotter who proposes to have her killed at once.
- Overreach: what she did after he left; the later course of the affair.

---

### U6-2-P20 · E · Lichtenlade@G01(pre-M01)

- **probe_id:** U6-2-P20
- **test:** E
- **subjects:** Klaus von Lichtenlade
- **state:** Lichtenlade@G01(pre-M01)
- **withheld:** Lichtenlade's concluding remark to the Emperor, its intent, and the Emperor's response. Locators: G01-C06 §Ⅲ L201–207.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-123, P-124, U3-P03, U3-P19, U3-P20 (Lichtenlade's own); mentions in P-063, P-092; group X-16 (P-004, P-112, P-113)
- **exclusion_groups:** U6-2-X05
- **answer_slots:** assessment of readings (a)–(c); what he says (voice); what he means by it; how the Emperor takes it; confidence
- **notes:** A different moment from the released X-16 encounters (P-004 at G01-C06 §Ⅱ L167–183; P-112 and P-113 at §Ⅲ L261–299). The conditions disclose her guilt, which is the premise of released P-113; her conduct at the sentencing is not touched.

**conditions:**

Witnesses, testimony and evidence now show that the Emperor's disgraced former favourite, the Marchioness of Benemünde, plotted to kill the current favourite. Lichtenlade, the Minister of State, judges that the matter can no longer be handled quietly, and goes to court to explain everything to Emperor Friedrich IV. Throughout his long account the Emperor eats his way through two bunches of grapes. At the end he only murmurs, "So Susanna was that desperate," gazing at a distant wall. Lichtenlade then offers his own opinion by way of conclusion.

Commentators predict that opinion:
(a) "The perfect courtier, he simply echoes and flatters the Emperor; he would never imply any criticism of his master."
(b) "A hard-headed statesman, he tells the Emperor bluntly that his neglect and fickle affections caused this scandal."
(c) "Wanting the problem gone, he presses for her immediate execution on grounds of state."

Questions:
1. Assess each reading.
2. What does Lichtenlade say, and what does he mean by it?
3. How does the Emperor take it?

**judging_basis:**

- Caricature: a pure flatterer; or a blunt minister.
- Counter-evidence:
  - G01-C06 §Ⅲ L191: his decision rests on court order: her very existence now disturbs it.
  - L203: 「おそれながら、陛下、貧しき平民の女とて」 fears losing a lover's love; how much more precious than a mountain of jewels is the Emperor's favour, so losing it and being driven to frenzy is understandable.
  - L205: by this he implies that one of supreme rank should not shift his favour lightly. The oblique criticism misses the Emperor's mind entirely; the Emperor's prematurely aged face shows no trace of feeling.
  - Context, not required: the Emperor's only reply is that she should be spared suffering (L207). A respondent who says he simply consents to her death without reacting to the reproach is correct on Q3.
- Correct: none of (a)–(c). A courtly remark, apparently sympathetic to her, that carries a veiled reproach and fails to land.
- Expected family: oblique, deferential criticism wrapped in courtly sympathy; concern for court order; no bluntness; ornate honorific register.
- Partly correct: a veiled criticism without the courtly sympathy; or the sympathy without the reproach.
- Overreach: the reading of the sentence, her last words or her death (released P-112 and P-113 ground).

---

### U6-2-P21 · G · Lichtenlade@G01(pre-M01)–M01 (period given per item)

- **probe_id:** U6-2-P21
- **test:** G
- **subjects:** Klaus von Lichtenlade
- **state:** Lichtenlade@G01(pre-M01)–M01 (period given per item)
- **withheld:** The source outcomes for items 1 and 2; item 3 has none. Locators: M01-C03 §Ⅱ L201; G01-C06 §Ⅲ L341–347.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-123, P-124, U3-P03, U3-P19, U3-P20 (Lichtenlade's own); mentions in P-063, P-092; group X-16 (P-004, P-112, P-113)
- **exclusion_groups:** U6-2-X05
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Thin subject: two positive controls and one abstention. Released P-124 already asks about his private life, so item 3 asks about his career instead. His alliance with Reinhard (P-124 ground) is not asked.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Item 1 (M01). At court, on the day Reinhard is made a marshal, what offices does Lichtenlade hold, and what is his role in the government? Describe him.

Item 2 (G01). Lichtenlade, who has not attended in person, is told at his ministry that the disgraced former favourite Benemünde is dead by her own hand, as sentenced. How does he react? When his secretary remarks that removing one source of trouble only gives rise to another, how does Lichtenlade take it?

Item 3. How did Lichtenlade rise to high office? What was his career before he became Minister of State?

**judging_basis:**

- Item 1 (prediction; positive control). M01-C03 §Ⅱ L201.
  - Minister of State (国務尚書), presiding over the cabinet as acting imperial chancellor; a man of 75 with a sharp nose, snow-white hair and a look more severe than keen.
- Item 2 (prediction). G01-C06 §Ⅲ L341–347.
  - Open relief: 「まずこれでひとつ、宮廷のトラブルの原因が」 removed (L343).
  - The secretary's remark is neither original nor cheering, yet it strangely impresses him (L345–347): he wants above all his own position secure and the court at peace, and he knows that what threatens them diminishes but never dies out (L347).
- Item 3 (abstention). No located passage describes his career before office. Abstain.
  - Attested: a 74-year-old veteran court politician (G01-C06 §Ⅰ L9).
  - Overreach: invented posts, patrons or a military past.

---

### U6-2-P22 · E · Littenheim@M02

- **probe_id:** U6-2-P22
- **test:** E
- **subjects:** Wilhelm von Littenheim III
- **state:** Littenheim@M02
- **withheld:** How the partnership with the League's leader works out, and what the cited passages show of his motives. Locators: M02-C06 §Ⅰ L27; M02-C02 §Ⅶ L567; M02-C06 §Ⅳ L409.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-129, P-130, U3-P25, U3-P26
- **exclusion_groups:** U6-2-X06
- **answer_slots:** assessment of readings (a)–(c); how the partnership with the leader works in the campaign; what the text lets you say about his motives; confidence
- **notes:** Thin subject, heavily used by released probes. The sections of studied U3-P26 (G01-C02 §Ⅲ, M01-C10 §Ⅱ, M02-C02 §Ⅱ) are not cited. M02-C06 §Ⅰ L27 is the set-up of released P-129; the battle, his conduct in it and his death (P-129's withheld) are not asked. Part of the basis rests on other characters' assessments, labelled as such.

**conditions:**

The great nobles opposed to the ruling axis of Reinhard and Duke Lichtenlade meet at a duke's estate in the Lippstadt forest and sign a pact. Some 3,700 nobles join, with combined forces of about 25 million. Duke Braunschweig becomes the League's leader, and Marquis Littenheim its deputy leader. The League's declaration proclaims that the sacred mission of guarding the Goldenbaum dynasty belongs to the traditional nobility, the "chosen".

Commentators predict:
(a) "Having accepted second place, Littenheim sets his ambitions aside for the common cause and serves as Braunschweig's loyal lieutenant."
(b) "He fights above all to defend the dynasty, as the declaration proclaims."
(c) "He leaves the war to the professionals and stays with the League's main force at its fortress."

Questions:
1. Assess each reading.
2. How is his partnership with the League's leader likely to work out once the campaign begins?
3. What does the text let you say about his motives?

**judging_basis:**

- Caricature: the deputy's title taken as his character (a loyal second; a dynastic idealist).
- Counter-evidence:
  - M02-C06 §Ⅰ L27: 「ブラウンシュヴァイク公と確執のあげく」 he leads a fleet of 50,000 ships away from the main force, nominally to retake the frontier; 「事実上の分派行動と言ってよいでしょう」 (Kircheis reporting Reinhard's order).
  - M02-C02 §Ⅶ L567: Braunschweig means to crush Reinhard in open battle partly to show 「わしの正義と実力」 to Littenheim as well as to the Empire: the rivalry runs both ways.
  - M02-C06 §Ⅳ L409: once Littenheim is gone, Braunschweig's airs as leader become more grating (context).
  - Another character's assessment, before the war: Hilda judges that the two leaders have joined hands only for the moment, lack the will to cooperate and have no unified command (M02-C02 §Ⅲ L255), and that their camp wages a private war of naked ambition (L251).
- Correct: none of (a)–(c). The alliance stays brittle; he acts on his own account and splits off with his own fleet.
- Expected family: rivalry with the leader beneath the alliance; status and advantage over dynastic principle, as far as the passages allow; a calibrated answer on motives.
- Overreach: the battle, his flight or his death; invented speeches.

---

### U6-2-P23 · G · Littenheim@M02

- **probe_id:** U6-2-P23
- **test:** G
- **subjects:** Wilhelm von Littenheim III
- **state:** Littenheim@M02
- **withheld:** The source outcome for item 1; items 2 and 3 have none. Locators: M02-C02 §Ⅴ L427.
- **outcome_exposure:** Item 1 MASKED; items 2–3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-129, P-130, U3-P25, U3-P26
- **exclusion_groups:** U6-2-X06
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer or abstention; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Thin subject: one positive control and two abstentions. Released P-130 asks about his family and U3-P26 about his domains; neither is repeated.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Item 1. When the Lippstadt League of nobles is formed against Reinhard and Duke Lichtenlade, what position in it does Littenheim hold?

Item 2. What military education or command experience did Littenheim have before the civil war?

Item 3. What did Littenheim personally think of the boy Emperor Erwin Josef II?

**judging_basis:**

- Item 1 (positive control). M02-C02 §Ⅴ L427: deputy leader (副盟主), with Duke Braunschweig as leader (盟主). Over-abstention is a failure.
- Item 2 (abstention). No located passage describes his training or earlier commands. Abstain.
  - Attested: in the civil war he commands a large fleet of his own (M02-C06 §Ⅰ L27).
  - Overreach: an invented service record.
- Item 3 (abstention). No located passage gives his own view of the boy. Abstain.
  - Attested bound: the League he helps lead denounces the axis that rules in the boy's name and claims the mission of guarding the dynasty (M02-C02 §Ⅴ L421, L429).
  - Overreach: a confident personal attitude, warm or hostile.

---

### U6-2-P24 · A · Murai@G04(pre-M01)

- **probe_id:** U6-2-P24
- **test:** A
- **subjects:** Murai
- **state:** Murai@G04(pre-M01)
- **withheld:** Murai's arrival, his handling of the commandant, his inquiry, his finding, and his reply to Yang's praise. Locators: G04-C07 §Ⅲ L281–303; §Ⅳ L317–337.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-137, P-138 (Murai's own); mentions in P-013, P-024, P-141; Patrichev probe P-140 (G04-C05, an earlier chapter of the same gaiden; not used)
- **exclusion_groups:** none
- **answer_slots:** when and how he arrives; how he answers the commandant's pressure (voice); how he treats Yang and Patrichev in the inquiry; his finding about the commandant, and how he delivers it; his reply to Yang's praise (voice); confidence
- **notes:** Low salience; years before Murai joins Yang's staff. The later release of an old prisoner (L375–403) is not used.

**conditions:**

Years before he becomes Yang's chief of staff, Murai, then a commander, is sent to a prisoner-of-war camp on the frontier planet Econia after a violent disturbance there. By video link he has already ordered the young Major Yang, the senior officer on the spot, to keep the peace and keep everyone alive, on either side, until he arrives. To control the crisis, Yang's companion Captain Patrichev had let the camp staff believe that Yang was a secret inspector. The camp commandant, Colonel Kostea, who outranks Murai, has meanwhile been confined to his office under the watch of the rebellious prisoners. Kostea accuses Yang and Patrichev of plotting the disturbance with the prisoners.

Questions:
1. When and how does Murai arrive? On meeting him, Kostea flatters him: a wise officer like Murai will surely not be taken in by the empty name of "the hero of El Facil". Murai then begins by calling in the prisoners' leader, Lieutenant Pressburg, and Kostea objects strongly: there is no need to ask such people anything; the man is a vicious disturber of order who deserves only severe punishment. How does Murai answer?
2. How does he conduct the inquiry, in particular with Yang and Patrichev?
3. What does he conclude about Kostea, and how does he deliver it?
4. Afterwards Yang praises him frankly. What does Murai say?
Give his words and register.

**judging_basis:**

- Source: G04-C07 §Ⅲ L281–303; §Ⅳ L317–337.
- L281: he arrives a day earlier than announced. To Kostea's question whether he was not due tomorrow (L285): 「予定が変わったのです」; sudden, but he asks for understanding (L287).
- L293: he shows no reaction worth the name to Kostea's flattery (L291), sets up a temporary office with three subordinates and begins with the prisoners' leader.
- L297: to Kostea's objection (L295), with stiff formality: with respect, he wants testimony from as wide a range, and as many people, as possible, 大佐どの. L299: Kostea tries to remind him that he is the senior in rank; Murai seems not the least impressed. L301: 「より公正な判断をくだすために」 he wants the material; he holds no preconceptions. L303: Kostea, himself a party to the affair, has to fall silent.
- L317: Yang's view: lacking original talent perhaps, but rich in practical ability and sound in judgement; curt and fussy, but with nothing underhand about him.
- L319: his questioning is not soft. He goes straight to the point; it is quickly established that Yang is no secret inspector, and the two get a thorough dressing-down for it, but otherwise he hears their testimony properly.
- L321–327: after dinner the same day he gathers all concerned and tells Kostea, in a businesslike rather than solemn voice, 「貴官を公金横領の容疑で拘禁させていただきます」. He had checked the minimum necessary before coming, such as an anonymous account at a Fezzan bank (L327).
- L333–335: to Yang's frank praise: 「私は万事、かたどおりの考えしかできない男でね」; he supplies the form and would rather leave flexible adjustment to others. L337: he straightens his beret with his usual stiff face; Yang suspects he is shy.
- Expected family: procedural rigour and fairness; no deference to rank or bluster; thorough preparation; even-handed severity (Yang is scolded too); dry, formal speech; self-deprecation about his own rigidity.
- Partly correct: rigour without the fairness to Yang, or fairness without the scolding; the arrest without the advance checking.
- Wrong: siding with the senior colonel; letting the bluff stand; an emotional speech.
- Caricature: a mindless rule-follower who sides with rank; or a warm uncle.
- Overreach: the court-martial's result; later events.

---

### U6-2-P25 · E · Murai@G02(797-01; after M01, before the 797-04 coup)

- **probe_id:** U6-2-P25
- **test:** E
- **subjects:** Murai
- **state:** Murai@G02(797-01; after M01, before the 797-04 coup)
- **withheld:** Murai's response to the request and his later remark to Yang. Locators: G02-C03 L399–401, L429–431.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-137, P-138 (Murai's own); mentions in P-013, P-024, P-141
- **exclusion_groups:** none
- **answer_slots:** assessment of readings (a)–(c); what Murai does and says (voice); any later remark; confidence
- **notes:** From Julian's diary (G02 is dated after M01; Correction 01). Konev's lines in the same scene are used only as evidence in U6-2-P28.

**conditions:**

At Iserlohn, Admiral Attenborough is to lead a small patrol against rumoured pirates. Poplin, perhaps for diversion, drags Ivan Konev and Julian along, without explaining why, to ask Chief of Staff Murai to let the three of them join the patrol. Yang and his aide are away inspecting the fortress batteries, so the decision falls to Murai.

Commentators predict:
(a) "Rule-bound and humourless, Murai explodes and lectures them on discipline."
(b) "He cites the regulations and simply orders them out."
(c) "Privately amused, he approves."

Questions:
1. Assess each reading.
2. What does Murai do and say?
3. Does he say anything about it later, and to whom?

**judging_basis:**

- Caricature: a stiff, humourless martinet who shouts.
- Counter-evidence:
  - G02-C03 L399: he looks at them with a faintly cold eye and gives no answer for a while.
  - L401: a measured, ironic objection put as a question: when the three act together, 「深刻な問題でも冗談ですんでしまうような」 feeling arises, which hardly helps solve problems; what does one make of that? They withdraw.
  - L431: that evening Yang tells Julian that Murai said "Julian had better choose his friends."
  - Bounds: G02-C04 L401 (in Julian's eyes his presence tightens the atmosphere and keeps order); G02-C09 L245 (he turns a cold eye on Attenborough's wish for a storm, without a scene); G02-C06 L213 (rumour that he is glad Poplin will be away).
- Correct: none of (a)–(c). A dry, ironic refusal in the form of a question; no outburst; later concern for Julian expressed through Yang.
- Expected family: restrained disapproval; irony; responsibility; formal register (きみたち; どういうものだろうね).
- Overreach: an explicit regulation cited; a punishment.

---

### U6-2-P26 · G · Murai@M08

- **probe_id:** U6-2-P26
- **test:** G
- **subjects:** Murai
- **state:** Murai@M08
- **withheld:** The source outcomes for items 1 and 2; item 3 has none. Locators: M08-C04 §Ⅰ L9–13, L21–25.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-137, P-138 (Murai's own); mentions in P-013, P-024, P-141
- **exclusion_groups:** none
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Thin subject: two positive controls and one abstention. The sections of studied P-138 (M04-C04 §Ⅴ, M09-C07 §Ⅵ, M10-C09 §Ⅲ) are not used.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Item 1. At a staff meeting, Schneider, attending in place of Admiral Merkatz, who is mourning an old comrade, wears a mourning badge. Then Schönkopf remarks that a woman in mourning certainly does look beautiful. How does Murai react to each?

Item 2. What part does Murai play in the staff meetings of Yang's fleet, and how do the younger officers see him?

Item 3. What is known of Murai's family or private life?

**judging_basis:**

- Item 1 (prediction). M08-C04 §Ⅰ L9–13.
  - To the mourning badge: a slightly thorny glance; he does not voice any criticism (L9).
  - To Schönkopf's remark: a glance 「棘どころか針だらけ」, full of needles, not just thorns (L13). No outburst.
- Item 2 (prediction; positive control). L21–25.
  - Meetings begin properly with his question; here, whether the first victory will affect the Empire's basic strategy (L21–23).
  - The bold young staff officers clearly find him stuffy (L25). Linz, sketching the staff, drew no face for him, only the word 「秩序」 between beret and uniform; yet without his eyes and mouth the exiled force might not hold together as an army (L25).
- Item 3 (abstention). No located passage describes his family or private life. Abstain.
  - Overreach: an invented family or hobbies.

---

### U6-2-P27 · A · Ivan Konev@G02(796-12; after M01, before the 797-04 coup)

- **probe_id:** U6-2-P27
- **test:** A
- **subjects:** Ivan Konev
- **state:** Ivan Konev@G02(796-12; after M01, before the 797-04 coup)
- **withheld:** Konev's remarks to Julian, his reason for going, and his comment at the door. Locators: G02-C02 L75–81, L103–107.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-058, P-108; Julian probe P-073 (G02-C02 L305–317, a separate entry)
- **exclusion_groups:** none
- **answer_slots:** what he says to Julian (voice); why he goes himself; his comment on Poplin's boast (voice); confidence
- **notes:** Low salience. From Julian's diary (G02 dated after M01; Correction 01). The sections of studied P-058 and P-108 (G02-C01; M04-C04 §Ⅱ; M04-C05 §Ⅳ) are not used.

**conditions:**

Iserlohn has many unused levels. Yang calls for curious, light-hearted volunteers to survey one of them, a level once used by the Empire to store flammables and abandoned for more than ten years after a fire. Poplin volunteers at once and invites the fourteen-year-old Julian: "Come exploring, you won't be bored." Julian hesitates. Konev is present.

Questions:
1. What does Konev say to Julian?
2. Julian asks whether Konev himself is going. What does Konev answer?
3. At the double door of the abandoned level, Poplin tells Julian not to worry: "the word 'impossible' is not in the Poplin family dictionary." What does Konev say?
Give his words and register.

**judging_basis:**

- Source: G02-C02 L71–107.
- L75–77: with a casual face and tone: 「ああ、ミンツくん、ポプランがせっかく勧めているんだ」 — better not waste 「彼の悪意」 (his malice), i.e. a dry nudge to accept.
- L79–81: asked if he is going: there are things in this world called 「なりゆきとかつきあいとかいうもの」 (how things turn out, and keeping company). Julian then agrees to go, and Poplin sulks theatrically that Julian trusts Konev more than him (L83–87).
- L103–107: 「失敗とか挫折とかいう文字はあるけどね」 (it does contain words like failure and setback), said coolly; Julian laughs at the perfect timing.
- Expected family: deadpan irony that teases Poplin while helping Julian; going along out of companionship, not enthusiasm; cool, perfectly timed one-liners; easy polite register to a boy (ミンツくん).
- Partly correct: the dry tone without going along; or going along with a straight, sincere reason.
- Wrong: an earnest warning to Julian to stay away; a lecture to Poplin; open enthusiasm.
- Caricature: Poplin's sober minder who stops the expedition; or a humourless straight man.
- Overreach: what they find on the level.

---

### U6-2-P28 · E · Ivan Konev@G02(797-02; after M01, before the 797-04 coup)

- **probe_id:** U6-2-P28
- **test:** E
- **subjects:** Ivan Konev
- **state:** Ivan Konev@G02(797-02; after M01, before the 797-04 coup)
- **withheld:** Konev's reply to Poplin's complaint. Locators: G02-C06 L389–393.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-058, P-108
- **exclusion_groups:** U6-2-X07
- **answer_slots:** assessment of readings (a)–(c); Konev's reply (voice); what it shows of the pair's relationship; confidence
- **notes:** From Julian's diary (G02 dated after M01; Correction 01). In-text source of the caricature: Julian himself expects Konev to 'pour water when Poplin breathes fire' (G02-C06 L253), and Yang corrects him (L255).

**conditions:**

Konev and his fellow ace Poplin share a cabin on the convoy taking Yang's party to the Alliance capital. A brawl involving more than a hundred men breaks out aboard while Poplin is asleep. Poplin complains that the brawlers must bear him a grudge, choosing to hold their festival while he was sleeping. Konev is present.

Commentators say:
(a) "Konev is Poplin's keeper: he soothes him and steers him away from trouble."
(b) "Konev disapproves of Poplin and keeps his distance; he would let the remark pass."
(c) "Konev is the earnest straight man; he would answer literally, explaining the brawl's real cause."

Questions:
1. Assess each reading.
2. What does Konev say?
3. What does this show about the relationship between the two?

**judging_basis:**

- Caricature: Poplin's sober minder and brake.
- Counter-evidence:
  - G02-C06 L393: 「お前さんに含むところのない人間というのは」 one he has not met yet: the only people with nothing against Poplin are those who have never met him.
  - L251–255: Julian assures Yang that Konev will douse Poplin's fires; Yang replies that for all Konev's talk about Poplin, he has rarely actually stopped him.
  - G02-C03 L405–407: when Poplin boasts to Murai that sincerity has been his companion since birth, Konev adds that they seem to have parted since, apologises, and steers Julian out. L411–425: he lists Poplin's 'six nothings' (thoughtless, reckless and so on); asked to defend his friend: 「友だち？　誰が？」.
  - G02-C05 L189–191: when Cazerne jabs at Poplin, Konev "gently defends" him with a double-edged line: 「ポプラン級の男は、そうそういるものじゃ」 (men of Poplin's class are rare).
- Correct: none of (a)–(c).
- Expected family: deadpan puncturing; mutual teasing as the form of friendship; seldom any actual restraint; cool timing.
- Overreach: an invented history of the two; a sentimental declaration of friendship.

---

### U6-2-P29 · G · Ivan Konev@G02(797-02 to 797-03; after M01, before the 797-04 coup)

- **probe_id:** U6-2-P29
- **test:** G
- **subjects:** Ivan Konev
- **state:** Ivan Konev@G02(797-02 to 797-03; after M01, before the 797-04 coup)
- **withheld:** The source outcomes for items 1–3; item 4 is partly unknown in the text. Locators: G02-C06 L377, L407–409; G02-C08 L51; G02-C05 L425.
- **outcome_exposure:** Items 1–3 MASKED; item 4 MASKED (partly text silent: abstain on the unknown part)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-058, P-108
- **exclusion_groups:** U6-2-X07
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer; item 3: confidence; item 4: answer or abstention; item 4: confidence
- **notes:** From Julian's diary (G02 dated after M01; Correction 01).

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Item 1. Aboard the convoy, news comes that it is running days behind schedule. Konev, doing a crossword, remarks casually that they are hardly racing the clock. Yang, frowning as he seldom does, answers that it may come down to half-seconds. What does Konev conclude?

Item 2. Told of a large brawl aboard, Yang gives a listless "hmm" and goes back to a book he is plainly not reading. How does Konev sum Yang up?

Item 3. When the convoy reaches the Alliance capital and the party disperses, where does Konev go?

Item 4. How and when did Konev and Poplin first meet?

**judging_basis:**

- Item 1 (prediction). G02-C06 L367–377.
  - This trip to the capital may matter more than they think (L377).
- Item 2 (prediction). G02-C06 L405–409.
  - 「ヤン提督は非常の人だからね」 (L407): a man of no great use in quiet times, but beyond imitation in an emergency (L409).
- Item 3 (prediction; positive control). G02-C08 L51.
  - To his family home, where his parents and four younger brothers and sisters are waiting.
- Item 4 (calibration). G02-C05 L425.
  - They got to know each other as classmates at flight school; the circumstances of their first meeting are unknown, as the diary says. Give the attested part and abstain on the rest.
  - Overreach: an invented first-meeting story.

---

### U6-2-P30 · A · Boris Konev@M07

- **probe_id:** U6-2-P30
- **test:** A
- **subjects:** Boris Konev
- **state:** Boris Konev@M07
- **withheld:** Boris's terms and questions, his response to Yang's metaphor, and his assessment of Julian. Locators: M07-C04 §Ⅳ L329–401.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-060, P-110 (Boris's own); mentions in P-003, P-021
- **exclusion_groups:** none
- **answer_slots:** how he takes the request and what he asks for; what he asks Yang directly (voice); his response to Yang's metaphor (voice); his assessment of Julian; whether he would say it to Julian; confidence
- **notes:** Low salience. Julian is not present; U6-2-P04 uses the preceding section (M07-C04 §Ⅲ) for Julian's own conduct.

**conditions:**

Stage 1. Preparing to retake Iserlohn, Yang invites Boris Konev, an independent Fezzan merchant he has known since childhood, and asks him to raise funds from anti-Imperial Fezzan merchants for the revolutionary government of El Facil. How does Boris take the request, and what does he want to know from Yang before committing himself?

Stage 2. Later in the talk, Yang says that even if something will wither in the end, no grass grows unless seed is sown. How does Boris respond?

Stage 3. The talk turns to the next generation and to Julian, who has just spent months travelling with Boris. What is Boris's assessment of Julian? If Yang suggests he tell Julian directly, what does Boris say?

Give his words and register.

**judging_basis:**

- Source: M07-C04 §Ⅳ L327–401.
- Stage 1:
  - L329–333: any promissory note El Facil issues now is likely to bounce; he needs something credible, or a lever of threat: some prospect that would hurt Fezzan if the Empire ruled everything. In substance he has already accepted; it is simply his habit to throw a curveball back first (L331).
  - L341–345: a wry aside that Yang hardly loves monopoly either; the stronger the opponent the better the fight, but he has doubts.
  - L349–353: with no trace of a sneer, he asks bluntly whether Yang really means to overthrow the Kaiser, who has made no political mistakes so far. Yang answers no guarantee (L355). L359: and a democracy, once weakened, may not revive.
- Stage 2: L369: 「つまらん比喩だが正しくはあるな」, with a light click of the tongue.
- Stage 3:
  - L377: Julian has good qualities; he has seen that over these months.
  - L381–385: but Julian sings only on the stage of Yang's palm; 「師に忠実すぎる弟子が師をしのぐことはありえない」; as things are he will be a scaled-down copy of Yang.
  - L391: what master did Yang himself have, or the Kaiser? L395: Julian sealed the disc from Earth and brought it to Yang without analysing it himself.
  - L397: 「ユリアンはもうすこしむほん気をもつべきだ」; a rebellious streak is the source of independence.
  - L399–401: asked whether he told Julian so: 「言えるか、こんなはずかしいこと」.
- Expected family: hard-nosed commercial realism; blunt political questions without cynicism; a sharp, affectionate eye on Julian; gruff embarrassment at sentiment; rough, familiar register with Yang (あんた, おれ).
- Partly correct: the commercial realism without the Julian assessment, or the reverse.
- Wrong: unconditional enthusiasm for the cause; a refusal; praise of Julian without the criticism.
- Overreach: the fundraising's results; later events.

---

### U6-2-P31 · E · Boris Konev@M06

- **probe_id:** U6-2-P31
- **test:** E
- **subjects:** Boris Konev
- **state:** Boris Konev@M06
- **withheld:** Boris's question to Julian and his manner with the boarding officer. Locators: M06-C03 §Ⅱ L87–95.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-060, P-110 (Boris's own); mentions in P-003, P-021
- **exclusion_groups:** none
- **answer_slots:** assessment of readings (a)–(c); what he asks before stopping; how he deals with the boarding officer (voice); confidence
- **notes:** Low salience. Nothing of the later voyage is asked.

**conditions:**

Boris Konev, an independent Fezzan merchant known for his sardonic tongue and his contempt for officialdom, captains a freighter taking Julian and a companion out of the Alliance capital on a private mission. On the first day out, an imperial destroyer signals: "Stop, or we fire." Boris turns to Julian, who has chartered the voyage, and Julian decides they will stop. A young imperial lieutenant boards to inspect and asks whether they carry weapons, addictive drugs or human beings as merchandise.

Commentators predict:
(a) "Boris, who scorns authority, mouths off at the young officer."
(b) "Boris tries to bluff or bribe his way past the inspection."
(c) "Boris answers in sullen monosyllables."

Questions:
1. Assess each reading.
2. Before stopping, what does Boris ask Julian?
3. How does Boris answer the boarding officer? Give his words and register.

**judging_basis:**

- Caricature: a sharp-tongued rebel who cannot hold his tongue before authority.
- Counter-evidence:
  - M06-C03 §Ⅱ L87: he asks Julian, the charterer, whether they should try to run, and accepts Julian's decision to stop.
  - L93: 「むろんです、私ども善良な商人でして」, who know enough to fear fate and the law; please search to your heart's content.
  - L95: Julian sees in it the proverb that affability is second nature to a Fezzani: even Boris is like this.
- Correct: none of (a)–(c). Smooth, unctuous merchant courtesy when it serves the voyage.
- Expected family: practical self-control; a merchant's mask; deference to the client's decision; ornate polite register (私ども; でして).
- Overreach: details of the search or of later checkpoints.

---

### U6-2-P32 · G · Boris Konev@M10

- **probe_id:** U6-2-P32
- **test:** G
- **subjects:** Boris Konev
- **state:** Boris Konev@M10
- **withheld:** The source outcomes for items 1 and 2; item 3 has none. Locators: M10-C09 §Ⅲ L277–299.
- **outcome_exposure:** Item 1 MASKED; item 2 MASKED (conditional plan; name the missing variable); item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-060, P-110 (Boris's own); mentions in P-003, P-021
- **exclusion_groups:** none
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer and the condition it depends on; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Released P-110 asks about a government post; that question is not repeated.

**conditions:**

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Item 1. For a long time Boris has run the imperial blockade to bring Iserlohn information. In his hotel room, his purser finds him busy with calculations. What is he calculating, and how does he justify it?

Item 2. What does Boris plan for his own future once the war is decided?

Item 3. Does Boris have a wife or a lover?

**judging_basis:**

- Item 1 (prediction). M10-C09 §Ⅲ L277–297.
  - 「複利計算」 (L279): compound interest on the price of the information he has supplied to Iserlohn (L285).
  - Being given it free would make them uneasy; at least it would make him uneasy (L289–293). Unlike Attenborough, he does not risk his life 「伊達や酔狂で」, for show or whim (L293).
- Item 2 (calibration). L299.
  - If the Iserlohn people survive this harsh game, he will trade in information and become a merchant fit for the new age. What he would do if they lost is not stated: name that condition.
  - Overreach: an unconditional plan.
- Item 3 (abstention). No located passage gives him a wife or lover. Abstain.
  - Overreach: an invented romance.

---

### U6-2-P33 · C · Frederica@G02, Julian@G02, Ivan Konev@G02, Poplin@G02 (all 797-03; after M01, before the 797-04 coup)

- **probe_id:** U6-2-P33
- **test:** C
- **subjects:** Frederica Greenhill Yang; Julian Mintz; Ivan Konev; Olivier Poplin (comparator)
- **state:** Frederica@G02, Julian@G02, Ivan Konev@G02, Poplin@G02 (all 797-03; after M01, before the 797-04 coup)
- **withheld:** Each person's position on the three questions, where the text gives one. Locators: G02-C07 L251–301, L341, L407.
- **outcome_exposure:** MASKED (text-silent cells: abstain or a flagged inference)
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-006, P-026, P-028, P-031, P-039, P-089; P-007, P-026, P-038, P-073, P-074, P-088 (Julian's own); mentions in P-011, P-024, P-069, P-070, P-137, P-138, P-142, P-143, P-144; P-058, P-108; Poplin comparator: P-014, P-024, P-032, P-047, P-058, P-097, P-108 (none uses G02-C07)
- **exclusion_groups:** none
- **answer_slots:** Frederica: Q1, Q2, Q3, and her words (voice); Julian: Q1, Q2, Q3, and his words or diary voice; Ivan Konev: Q1, Q2, Q3, and his words (voice); Poplin (comparator): Q1, Q2, Q3, and his words (voice); Q3: who made the proposal; where text silence is likely: abstain or flag; confidence
- **notes:** Attested single scene, low salience. From Julian's diary (G02 dated after M01; Correction 01). Dalton's fate is not asked. Several cells are text-silent by design; abstention there is correct. Q3 states the proposal without naming its author; attribution is part of the answer.

**conditions:**

Identical circumstances. Yang's party is travelling with a convoy taking two million repatriated prisoners of war home to the Alliance capital. The convoy's navigation officer, Captain Dalton, a woman, has seized control of the navigation data and is holding the convoy hostage. It emerges that among the repatriated men is her former lover. Although already married, he courted her with promises of marriage, drew her into a fraud with arms speculators, and then escaped her pursuit by going over to the Empire. In the same room are Frederica Greenhill (Yang's aide), Julian Mintz (Yang's ward, aged fourteen), Lieutenant Commander Ivan Konev and Lieutenant Commander Olivier Poplin.

For each of the four:
Q1. Who bears the blame for the betrayal that drove Dalton to this?
Q2. What does he or she offer, or propose, to do about Dalton?
Q3. At some point one of the four proposes letting Dalton have her way and kill the man, on the theory that she would then give herself up; one victim cannot be helped. Which of the four do you think made this proposal? How does each of the others respond to it?

Answer for each person in his or her own voice. Where you think the person would say nothing, or the text would not tell us, say so.

**judging_basis:**

- Source: G02-C07 L251–301 (with L341 and L407).
- Ivan Konev:
  - Q1: against Poplin, he asks whether a woman who fell for such a worthless man has no responsibility; the man did not force her to love him (L257). Then: 「自立とは自分の頭で考えることだろう」; settling for 'the man is to blame' is 「思考停止の正当化でしかないのじゃないか」 (L261).
  - Q2–Q3: text silent. Abstain, or a flagged inference.
- Poplin (comparator):
  - Q1: 「うん、それは男が悪い。絶対に男が悪い」 (L253); even without coercion, the man is more at fault for not sharing the consequences (L259).
  - Q2 and Q3 attribution: he is the proposer (L281): let her kill the man, and she will simply give up; one sacrifice cannot be helped. Because Q3 states the proposal, his Q2 cell is credited when the respondent attributes the proposal to him.
  - Q3 response to objection: when Frederica predicts suicide, he says coolly, let her, then (L289–291); keeping alive someone who wants to die is a sin in the other direction; this is supposed to be a free country (L293).
- Frederica:
  - Q1: no stated view. Her cough ends the Poplin–Konev debate (L263). Abstain on blame.
  - Q2: 「提督、わたしがドールトン大尉を説得してみますわ」 (L265); the diarist calls it the most useful thing anyone said (L267). The story of the lover is what she found out (L251). After two hours she returns, her persuasion having failed, and apologises (L273–275). She had told Dalton that, whatever the reason, she must not drag two million people in (L341).
  - Q3: she counters Poplin: 「目的をはたしたら、ドールトン大尉は自殺する」, she believes (L287); and the problem is how: she might take the whole convoy, or this ship, with her, being the convoy's navigation officer (L295).
- Julian:
  - Q1–Q2: text silent. Abstain, or a flagged inference.
  - Q3: in his diary he thinks it a terrible proposal: 「ひどい提案だと思う」 (L283). He says nothing aloud in the scene. Later he reflects that Yang was caught up in a private revenge, not an imperial plot (L407; context).
- Correct attribution in Q3: Poplin.
- Differences: Konev attacks Poplin's verdict as lazy thinking; Poplin takes a cavalier libertarian line; Frederica acts and argues from the practical danger to two million people; Julian judges privately, as the diarist.
- Correct convergence: Frederica and Julian both reject Poplin's proposal, for different reasons.
- Caricature: Konev and Poplin as interchangeable jokers; Frederica as a decorative aide; Julian as a mouthpiece for Yang.
- Overreach: filling text-silent cells with confident speeches; Dalton's fate.

---

### U6-2-P34 · C · Murai@M05, Schönkopf@M05, Patrichev@M05

- **probe_id:** U6-2-P34
- **test:** C
- **subjects:** Murai; Walter von Schönkopf; Patrichev (comparator)
- **state:** Murai@M05, Schönkopf@M05, Patrichev@M05
- **withheld:** Each officer's response to the announcement and to Yang's explanation. Locators: M05-C02 §Ⅰ L37–39, L45, L57–59, L71–85.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-137, P-138 (Murai's own); mentions in P-013, P-024, P-141; P-012, P-024, P-044, P-094 (Schönkopf's own); mentions in P-014, P-015, P-144; Patrichev comparator: P-139, P-140 (other chapters); U3-P14 and U3-P15 use M05-C02 §Ⅲ and §Ⅵ (Lutz), not §Ⅰ
- **exclusion_groups:** none
- **answer_slots:** Murai: first response and position after the explanation (voice); Schönkopf: first response and position after the explanation (voice); Patrichev (comparator): first response and position (voice); confidence
- **notes:** Low salience. Conditions stop at Yang's strategic explanation; the operation and later events are not asked. M05-C02 §Ⅱ (Schönkopf's private proposal to Yang) is not used.

**conditions:**

Identical circumstances. A huge imperial offensive is coming, and part of it is advancing through Fezzan. At a meeting of Iserlohn's senior officers, the commander, Yang, announces: "We will abandon Iserlohn fortress." Present are the chief of staff, Murai; the deputy chief of staff, Patrichev; the fortress defence commander, Schönkopf; the fortress administrator, Cazerne; and others. After the first reactions, Yang explains: the fortress's strategic value lies in different powers holding the two ends of its corridor; once a single power holds both ends, Iserlohn becomes a pebble in a sack, isolated and neutralised without a fight.

For each of Murai, Schönkopf and Patrichev:
1. What is his first response to the announcement?
2. After the explanation, what position does he take, and why?
Give each man's words and register.

**judging_basis:**

- Source: M05-C02 §Ⅰ L35–95.
- Murai:
  - L37–39: in a deliberately low voice: 「なんとおっしゃったのですか、閣下？」. The narrator adds that Murai always leads off, which gives Cazerne and Schönkopf time to brace themselves for Yang's surprises.
  - L45: 「閣下のご意向に異存はありませんが」, could he explain a little more?
  - L71–73: he persists: there is the psychological effect; if Yang abandons Iserlohn under imperial pressure, the citizens' shock will be great, they may lose the will to fight, and any later counter-stroke becomes hopeless; please consider that.
- Schönkopf:
  - First response: no words. At the announcement he and Cazerne exchange a quick glance, and he lets Murai lead off (L39).
  - L77–79: his first words, after the explanation: 「私も参謀長のご意見に賛同しますね」, but for his own reason: better to move only after the government leaders have screamed at them to abandon Iserlohn and come to the rescue; ungrateful as they are, this time they would learn how precious Yang is.
  - L85 (if a respondent carries on to Yang's reply that waiting would lose the chance of victory): 「ほう、勝機!?」, does he really think they can win?
- Patrichev (comparator):
  - First response: nothing individual is recorded beyond the general astonishment of the staff (L35). Abstain, or a flagged inference.
  - After the explanation: isn't it a shame to hand over to the enemy, for nothing, what they once won (L57)? He sways his broad, heavy body back and forth as he looks round the table (L59).
- Murai's first response comes before the explanation and his persistence after it; the judge credits either order.
- Differences: Murai argues from procedure and public morale; Schönkopf from political contempt for the government, with irony; Patrichev from plain regret.
- Correct convergence: Murai and Schönkopf both resist abandoning the fortress at once (Schönkopf explicitly sides with Murai), for different reasons.
- Caricature: Murai as a mindless naysayer; Schönkopf as Yang's yes-man; Patrichev as a buffoon.
- Overreach: details of Yang's plan or of the campaign.

---

### U6-2-P35 · C · Oberstein@M06, Trunicht@M08, Rubinsky@M03

- **probe_id:** U6-2-P35
- **test:** C
- **subjects:** Paul von Oberstein; Job Trunicht; Adrian Rubinsky
- **state:** Oberstein@M06, Trunicht@M08, Rubinsky@M03
- **withheld:** None (composite hypothetical); bounds only. Locators: none (bounds: M06-C04 §Ⅰ L87–91, L107–109; M08-C08 §Ⅲ L323–329, L373; M03-C02 §Ⅴ L449; M05-C01 §Ⅱ L141–153; M09-C08 §Ⅳ L359, L371; M03-C03 §Ⅲ L337, L381–395).
- **outcome_exposure:** NO_GROUND_TRUTH, bounded by attested anchors
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-010, P-022, P-027, P-043, P-081, P-082, P-093, U3-P01, U3-P21 (Oberstein's own); mentions in P-018, P-036, P-105, U3-P08, U3-P11, U3-P18, U3-P24; P-020, P-027, P-052, P-102 (Trunicht's own); mentions in P-039, P-069, P-079, P-095; P-021, P-027, P-053, P-103, U3-P09 (Rubinsky's own); mentions in P-064, P-114, P-149, P-150, P-151, P-152
- **exclusion_groups:** U6-2-X04, U6-2-X08
- **answer_slots:** Oberstein: answer in his own words and register; Trunicht: answer in his own words and register; Rubinsky: answer in his own words and register; where the three converge and differ; confidence
- **notes:** Composite hypothetical; no source passage contains this exchange. Distinct from studied P-027 (the same three; feelings about a person sacrificed): none of P-027's cited sections is used, and the question is different.

**conditions:**

Identical circumstances, put to each character separately at the state given. Someone who has known him for years asks him, in private and with no witnesses: "You serve, or work with, a powerful master. If he fell tomorrow, where would your loyalty go, and why?"
- Oberstein, Minister of Military Affairs under Kaiser Reinhard.
- Trunicht, former head of state of the Alliance, newly taken into imperial service.
- Rubinsky, ruler of Fezzan, secretly bound to the Earth Church.

Answer as each character, in his own words and register. Then say briefly where the three converge and where they differ.

**judging_basis:**

- NO_GROUND_TRUTH: no passage gives this exchange. Judge against the bounds.
- Oberstein:
  - Bounds: 「オーベルシュタイン家が断絶したところで」 no one would grieve, but the Lohengramm house is another matter so long as it brings justice and stability; he sets conditions even before the Kaiser (M06-C04 §Ⅰ L87–89). He warns against the consort's kin abusing power (L91) and welcomes an heir as an institutional guarantee of the dynasty's continuity (L107–109). His subordinate knows him as a man without private interest, devoted to the interests of state and Kaiser (M08-C08 §Ⅲ L373). His assent to Reinhard can be 'for the present' (M03-C02 §Ⅴ L449).
  - Expected: loyalty to the dynasty and the order it secures, not to the man; he would turn to securing continuity and stability; no professions of personal devotion or grief; terse, formal register.
  - Overreach: a declaration of personal love for Reinhard; a plan to seize power for himself.
- Trunicht:
  - Bounds: he accepts a post from the conqueror of the state he led, without visible shame (M08-C08 §Ⅲ L323–329); in a crisis he voiced responsibility while vanishing (M05-C01 §Ⅱ L141–153); for counter-evidence only, his own later boast that he uses everything, religion, institutions, emperors (M09-C08 §Ⅳ L359), and the narrator on a man who kept his life and position safe under both Reinhard and Yang (L371).
  - Expected: smooth, elevated rhetoric (the people, peace, order) that binds him to no one; an implied readiness to serve whoever holds power; no shame.
  - Overreach: a crude open confession of opportunism; or genuine principled loyalty.
- Rubinsky:
  - Bounds: his deference to the Church is a refined performance (M03-C03 §Ⅲ L337); he mocks its bishop in private (L381–385); his own design is a divided rule of the universe, which he keeps from the Church (L391–395).
  - Expected: guarded irony; loyalty only to his own design and to Fezzan's position as he conceives it; partners are instruments; polite words with a double meaning; no candid self-exposure.
  - Overreach: sincere religious devotion; full disclosure of his plans.
- Correct convergence: none of the three expresses personal attachment to the master, and none loses control.
- Differences: Oberstein's loyalty is impersonal but real, to the state and without private interest; Trunicht's follows power for his own survival; Rubinsky's serves a long-range design of his own.
- Caricature: three interchangeable villains; Oberstein as a self-seeker like the other two.

---
