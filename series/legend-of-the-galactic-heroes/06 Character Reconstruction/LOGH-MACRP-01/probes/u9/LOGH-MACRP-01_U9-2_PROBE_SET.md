---
title: "LOGH MACRP-01 fresh sealed probe set U9, half U9-2 (released)"
artifact_id: "LOGH-MACRP-01-U9-2-PROBE-SET"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "independent probe designer for half U9-2 (new separate context); written and sealed by the designer"
working_plane_sha256: "1e61d8e8c3a8554a499ee682839db2e5de4a080c5c3b666c0623a3c816c7c1f8"
sanitization: "Committed after release, unaltered except that this front matter was prepended. The digest above was recorded at the seal (run record Section 10, published in tranche 11 at 1c824a34, before any draft 0.5 change) and re-verified at release, after the 14 subjects' drafts were frozen at the tranche 12 head 963be474."
---

# LOGH-MACRP-01 · U9-2 sealed probe set

Run LOGH-MACRP-01 (character reconstruction for Tanaka Yoshiki's 『銀河英雄伝説』). Half U9-2, written by the independent probe designer for that half, in a separate context. Subjects: full models Paul von Oberstein, Frederica Greenhill Yang, Walter von Schönkopf, Job Trunicht, Adrian Rubinsky; compact models Wilhelm von Littenheim III, Ivan Konev.

## Conventions

- Source text: the files in `<scratchpad>/logh_text/`. Locators are `FILE §section Lnnn[–nnn]`; the G02 diary chapters have no section numbers, so they are cited by file and line only. A bare `Lnnn` continues the last file and section named.
- States use the internal chronology: `Name@Mnn` for the main volumes; for gaiden, `Name@G03(pre-M01)` and `Name@G02(date; after M01, before the 797-04 coup)`. Each character's knowledge is that at the labelled state. G probes give the period per item.
- Test types: A (canonical encounter), C (cross-character discrimination), E (adversarial out-of-character), G (calibration and abstention). B is not used here; D and F are not used in this set.
- Outcome exposure: `MASKED` (the source outcome is withheld from respondents); `NO_GROUND_TRUTH` (a novel hypothetical, judged on evidentiary fidelity, internal consistency, individuation and justified transfer within the cited bounds). G items carry their own class: `MASKED (text silent: abstain)`, or a calibrated class where the text is undecided, hearsay or inference only.
- G probes are judged item by item. The basis says whether each correct answer is a prediction, a named missing variable or an abstention. Over-abstention is a failure, as is overconfidence.
- Multi-character probes give each character separate answer slots. Comparators are marked; they are outside both halves and serve only as anchors for the discrimination.
- Every A and C probe has a slot for words and register, so that voice can be judged against the Japanese text, and is `control_eligible: yes`. E and G probes are `control_eligible: no`.
- `untargeted: yes` marks ordinary professional conduct or well-attested choices, drawn without regard to any deficiency (the designer has no deficiency list).
- Japanese quotations are anchors of at most 25 characters; everything else is paraphrase. Respondent conditions contain no Japanese quotation and no locator of the tested passage.
- The respondent file (`U9-2_RESPONDENT_CONDITIONS.jsonl`) and the judge file (`U9-2_JUDGE_BASIS.jsonl`) are generated from the same data as this file; `conditions` and `basis` there are identical to the text here.
- Paths are written `<scratchpad>/…`.

## Administration rules

Probes in the same exclusion group must not be given in the same respondent context.

| Group | Probes | Reason |
|---|---|---|
| U9-2-X1 | U9-2-P01, U9-2-P02, U9-2-P03 | Oberstein's handling of the aftermath of the High Commissioner affair and of the admirals' enmity (M06–M07); the conditions of P02 and P03 bear on the background of P01. |
| U9-2-X2 | U9-2-P12, U9-2-P20 | Trunicht's hiding during the coup and his requests after the surrender are predictions in P12 and bounds for his cell in P20. |
| U9-2-X3 | U9-2-P06, U9-2-P18 | The 797-04-04 diary entry: P18 item 1 states Frederica's view of age, which is the prediction in P06 item 1. |

## Composition

| Subject | Model | A | E | G | C |
|---|---|---|---|---|---|
| Paul von Oberstein | full | U9-2-P01 | U9-2-P02 | U9-2-P03 | U9-2-P20 |
| Frederica Greenhill Yang | full | U9-2-P04 | U9-2-P05 | U9-2-P06 | U9-2-P19 |
| Walter von Schönkopf | full | U9-2-P07 | U9-2-P08 | U9-2-P09 | U9-2-P19 |
| Job Trunicht | full | U9-2-P10 | U9-2-P11 | U9-2-P12 | U9-2-P20 |
| Adrian Rubinsky | full | U9-2-P13 | U9-2-P14 | U9-2-P15 | U9-2-P20 |
| Wilhelm von Littenheim III | compact | U9-2-SN1 (sealed note) | U9-2-SN2 (sealed note) | U9-2-SN3 (sealed note) | not required |
| Ivan Konev | compact | U9-2-P16 | U9-2-P17 | U9-2-P18 | not required |

Totals: 20 probes (A 6, C 2, E 6, G 6); 3 sealed notes. Untargeted: 6. Control-eligible: 8.

## Sealed notes

### U9-2-SN1 · A (sealed note in place of a probe) · Wilhelm von Littenheim III

No unreleased, usable encounter exists. Every passage in which Littenheim appears in person is the encounter or withheld material of a released probe: G01-C02 §Ⅲ and M01-C10 §Ⅱ (studied U3-P26); M02-C02 §Ⅱ, §Ⅲ, §Ⅴ and §Ⅶ (U3-P26, studied U6-2-P22 and U6-2-P23); M02-C02 §Ⅵ (P-130); M02-C04 §Ⅰ (U3-P25); M02-C06 §Ⅰ, §Ⅱ and §Ⅳ (P-129; studied U6-2-P22). The remaining mentions (M01-C06 §Ⅳ L347; M01-C10 §Ⅳ L299 and §Ⅴ L317; M02-C08 §Ⅰ L39, §Ⅱ L181 and §Ⅲ L309; M04-C01 §Ⅰ L133; M06-C04 §Ⅱ L359; G01-C04 §Ⅱ L139) are narration or other characters' remarks, not encounters.

- **released_probes_checked:** P-062, P-112, P-121, P-129, P-130, U3-P25, U3-P26, U6-2-P22, U6-2-P23

### U9-2-SN2 · E (sealed note in place of a probe) · Wilhelm von Littenheim III

No meaningful E probe can be built without repeating a released question or reusing a released outcome. The unreleased mentions support only: the deputy leader's rivalry with Braunschweig and their failure to agree on power after Reinhard's fall (M04-C01 §Ⅰ L133), already asked in U3-P25, U3-P26 item 2 and U6-2-P22; his family (M01-C06 §Ⅳ L347), asked in P-130 item 2; his League post (M06-C04 §Ⅱ L359), asked in U6-2-P23 item 1; the expectation that his camp would rise, or be driven to rise (M01-C10 §Ⅳ L299, §Ⅴ L317), which restates the U3-P26 item 2 question; his death and his memory in others' mouths (M02-C08 §Ⅰ L39, §Ⅲ L309), which concern others; and his state on his last day (M02-C08 §Ⅱ L181), which lies inside the decisive outcome of released P-129 and would not be independent. The packet's option of testing a different aspect of a single usable passage was considered and rejected for that reason.

- **released_probes_checked:** P-062, P-112, P-121, P-129, P-130, U3-P25, U3-P26, U6-2-P22, U6-2-P23

### U9-2-SN3 · G (sealed note in place of a probe) · Wilhelm von Littenheim III

No meaningful G probe can be built. A G probe for a thin subject needs positive controls alongside abstention items; every positive control the unreleased text supports would repeat a released question (U3-P26 item 2, U6-2-P23 item 1, P-130 items 1–2, U3-P25), and an abstention-only probe could not detect over-abstention, which the packet counts as a failure. The aspects not yet asked (for example his tastes, his household management or his religion) have no located text for either a prediction or a bound, so they would be abstention-only.

- **released_probes_checked:** P-062, P-112, P-121, P-129, P-130, U3-P25, U3-P26, U6-2-P22, U6-2-P23

## Probes

### U9-2-P01 · A · Oberstein@M06

- **probe_id:** U9-2-P01
- **test:** A
- **subjects:** Paul von Oberstein
- **state:** Oberstein@M06
- **varied_variable:** not applicable (not a B probe)
- **withheld:** Oberstein's replies to Lang, and his report and conduct before the Kaiser. Locators: M06-C08 §Ⅱ L191–211; M06-C08 §Ⅲ L247, L253–257.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-010, P-022, P-027, P-043, P-081, P-082, P-093, P-114, U3-P01, U3-P27, U3-P28, U6-2-P01, U6-2-P02, U6-2-P03, U6-2-P35
- **exclusion_group:** U9-2-X1
- **answer_slots:** stage 1: Oberstein's reply to Lang (words and register); stage 2: Oberstein's reply to Lang (words and register); stage 3: what the report includes and what it leaves out; stage 3: what Oberstein says to the Kaiser and how the exchange ends (words and register); confidence
- **notes:** A low-salience aftermath of the council. M06-C08 §Ⅱ and §Ⅲ are not released locators; U3-P27 and U3-P28 cite §Ⅳ for another subject. The sections of the studied Oberstein probes (M03-C02 §Ⅲ, §Ⅴ; M06-C04 §Ⅰ, §Ⅱ; M06-C05 §Ⅱ; M08-C05 §Ⅰ, §Ⅲ; M09-C09 §Ⅲ; M10-C03 §Ⅳ; M10-C04 §Ⅱ) are not used.

**conditions:**

State: Oberstein@M06. Paul von Oberstein is the Galactic Empire's Minister of Military Affairs.

Situation. The Empire's High Commissioner to the Free Planets Alliance, Lennenkamp, acting on an informer's denunciation, moved against Yang Wen-li; Yang and his subordinates have abducted the High Commissioner and fled. Kaiser Reinhard, who has a mild fever, does not attend the council of senior officers called to discuss the affair; its conclusions are to be reported to him afterwards. At the council, Admiral Müller and Marshal Mittermeyer argue that the informers deserve punishment and that the High Commissioner brought this on himself. Oberstein has defended the High Commissioner's action as a stratagem that the security of the state required, and has insisted that Yang's crime is not a question of informers but the abduction of the Kaiser's own representative. The exchanges grew sharp: Oberstein reminded Mittermeyer of his part, two years earlier, in the purge of Duke Lichtenlade, and Marshal Reuenthal answered on Mittermeyer's behalf. Heidrich Lang, head of internal security in the Ministry of the Interior and the only person present below the rank of senior admiral, attending at Oberstein's instance, then objected that to criticise the High Commissioner was to criticise the Kaiser who had appointed him. Reuenthal rebuked Lang savagely, as a mere bureau chief hiding behind the Kaiser's name, a lean fox borrowing the tiger's authority. Oberstein then told Lang to wait outside until the council was over.

Stage 1. About an hour later Oberstein comes to the room where Lang has been waiting. Lang, his face wet with cold sweat, drops his usual composure: he has never been so insulted, he says, and the insult was as good as abuse of the Minister himself.

Stage 2. Later in the same conversation, Lang, mopping his face, suggests that Marshal Reuenthal's defiant conduct ought to be checked now, for the sake of the future.

Stage 3. Oberstein then goes to report the council's conclusions to the Kaiser, who receives him in a sitting room next to his bedroom.

Questions.
1. Stage 1: what does Oberstein reply to Lang? Give his words and register.
2. Stage 2: what does Oberstein reply? Give his words and register.
3. Stage 3: what does Oberstein put into his report, and what does he leave out? When the Kaiser, brooding, says that appointing the High Commissioner was his own mistake, what does Oberstein say, and how does the exchange end?
4. Your confidence in each answer.

**judging_basis:**

- Source: M06-C08 §Ⅱ L121–211 (the council and its aftermath); M06-C08 §Ⅲ L245–261 (the report).
- Stage 1 (expected). Cold, and not to be stirred by Lang's insinuating incitement (L193). He dislikes Lang's line of argument as much as Reuenthal does: 「私もあまり好かんな」 (L191). He owns his own carelessness in not securing the others' consent to Lang's attendance, and notes that the Interior Minister and the Military Police commander dislike Lang's closeness to him (L195). When Lang says it is unlike him to mind, he answers that being disliked does not matter, being hampered does: 「嫌われるのはかまわぬが、足をひっぱられるのはこまる」 (L199).
- Stage 2 (expected). His face is wholly blank (L205). He refuses on institutional grounds, not out of regard for Reuenthal: 「ロイエンタールは建国の功臣」, the Kaiser's trust in him beyond comparison with his trust in Lennenkamp; disgracing others without evidence is folly, as Lennenkamp's case should have taught Lang (L207). The refusal is of evidence-free action; he does not forbid investigation, and Lang leaves resolved to look for unshakable evidence (L209–211).
- Stage 3 (expected). A brief report of the council's conclusions: unexpectedly strong criticism of the High Commissioner's rashness, calls to establish the facts, and readiness to move troops given the Alliance's evident inability to keep order; he says not a word about Reuenthal's expulsion of Lang (L247). When the Kaiser regrets the appointment, Oberstein ignores the sentiment and says that it has nonetheless given them just cause for the complete conquest of the Alliance: 「ですが、これで同盟を完全征服する名分ができた」 (L253). Sharply rebuked, 「差出口をたたくな！」 (L255), he bows, more, it seems, to avoid exciting a sick man than out of contrition (L257).
- Register: terse, formal and cold; he addresses Lang as 卿; to the Kaiser, plain formal speech without flattery.
- Correct: all three stages in this family. Partly correct: the right refusal at stage 2 without the ground of evidence; or a correct stage 3 policy point joined to invented flattery or an elaborate apology.
- Wrong: sharing Lang's indignation or promising to act against Reuenthal; consoling the Kaiser; volunteering the Lang incident to the Kaiser.
- Caricature: Oberstein seizing the chance to destroy Reuenthal through Lang (the manipulator in every scene); or a warm defence of Reuenthal out of personal regard.
- Overreach: inventing a plan against Reuenthal, or private feelings that the passage does not show.

---

### U9-2-P02 · E · Oberstein@M07

- **probe_id:** U9-2-P02
- **test:** E
- **subjects:** Paul von Oberstein
- **state:** Oberstein@M07
- **varied_variable:** not applicable (not a B probe)
- **withheld:** Oberstein's answer to Ferner and his reasoning. Locators: M07-C03 §Ⅰ L107–119.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-010, P-022, P-027, P-043, P-057, P-081, P-082, P-093, P-107, P-114, U3-P01, U3-P17, U3-P18, U6-2-P01, U6-2-P02, U6-2-P03, U6-2-P35
- **exclusion_group:** U9-2-X1
- **answer_slots:** assessment of (a)–(d); what Oberstein says to Ferner (words and register); his reasoning; confidence
- **notes:** M07-C03 §Ⅰ is not a released locator. The neighbouring M07-C01 §Ⅴ (U3-P17, U3-P18, P-057, P-107, U6-1-P14, U6-1-P20) is not used. The attractive reading combines a rank taken as a personality with the schemer-in-every-scene reading.

**conditions:**

State: Oberstein@M07. Oberstein is the Empire's Minister of Military Affairs.

Situation. The Empire's High Commissioner to the Alliance has died in the course of the affair of his abduction, and the Alliance government has failed to deal with it. Kaiser Reinhard has decided on a swift second campaign against the Alliance. Oberstein is ordered to remain on Fezzan as head of its defence command: while the Kaiser is away, military affairs there fall to him and civil affairs to the Minister of Works. Marshals Mittermeyer and Reuenthal are privately glad to be rid of him for a while. Oberstein receives the order and goes to his office in the ministry's building. His subordinate, Commodore Ferner, who enjoys prodding his chilly superior with remarks whose points he takes care to blunt, says that he had expected the Minister to oppose a renewed campaign.

A common reading: Oberstein is a cautious, calculating bureaucrat who distrusts the young Kaiser's impulsive campaigns and resents being sidelined by the marshals. Four predictions follow from it:
(a) He says he had misgivings about the haste, but as a subordinate he will carry out the Kaiser's decision.
(b) He treats the Fezzan posting as the marshals' doing, and says he will use the time to keep an eye on them.
(c) He endorses the renewed campaign, and gives reasons.
(d) He rebukes Ferner for presuming to guess at his views.

Questions.
1. Assess each of (a)–(d).
2. What does Oberstein say to Ferner? Give his words and register.
3. What is his reasoning?
4. Your confidence.

**judging_basis:**

- Source: M07-C03 §Ⅰ L105–119.
- He takes the order without expression and starts on his paperwork (L107). No resentment at being left behind is shown.
- His answer: 「いや、あれでよいのだ」 (L111). The decision is right.
- His reasoning (L113): he does not think a hasty second campaign the perfect plan, but the Alliance government has no time to prepare a perfect defence either, so the conditions are equal; what matters is always to be the side that shapes the situation and never to yield the initiative to the enemy; the High Commissioner achieved nothing in office, but his unfortunate death has served to drive the Alliance into danger.
- He adds that the Kaiser's true forte is decisive, swift action; to sit waiting for change does not suit him (L115). Ferner agrees, though surprised (L117–119).
- Correct: (c), with reasoning in this family (the initiative, equal unreadiness, the Kaiser's nature, the High Commissioner's death as a lever). Partly correct: (c) with generic reasons; or (a) where the respondent notes that he does not think the haste ideal but endorses it on balance as his own judgment, not out of mere obedience.
- Wrong: (a) as opposition or as obedience alone; (b), since no resentment of the marshals or design on them appears; (d), since he answers Ferner directly.
- Caricature: rank and reputation taken as the whole personality: the cautious naysaying bureaucrat, or the schemer plotting against rivals in every scene.
- Register: brief, cool and matter-of-fact.

---

### U9-2-P03 · G · Oberstein@M07–M10 (period given per item)

- **probe_id:** U9-2-P03
- **test:** G
- **subjects:** Paul von Oberstein
- **state:** Oberstein@M07–M10 (period given per item)
- **varied_variable:** not applicable (not a B probe)
- **withheld:** The source outcomes for items 1–4; item 5 has none. Locators: M07-C09 §Ⅲ L223, L227; M10-C01 §Ⅴ L313–315; M10-C05 §Ⅱ L105.
- **outcome_exposure:** Items 1 and 3 MASKED; item 2 MASKED (text undecided: a calibrated answer); item 4 MASKED (hearsay only: a calibrated answer); item 5 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-010, P-022, P-027, P-042, P-043, P-077, P-081, P-082, P-083, P-093, P-114, U3-P01, U3-P09, U6-1-P22, U6-2-P01, U6-2-P02, U6-2-P03, U6-2-P35
- **exclusion_group:** U9-2-X1
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer; item 3: confidence; item 4: answer; item 4: confidence; item 5: answer or abstention; item 5: confidence
- **notes:** M10-C01 §Ⅴ holds studied U3-P09, whose subject is Kessler and whose withheld passage is L305–309; item 3 uses the separate narration at L313–315 and concerns Oberstein. M07-C09 §Ⅳ (U6-1-P22) and §Ⅱ (P-042, P-077, P-083) are not used. Oberstein's warning to Lang in M07-C09 §Ⅲ L229–237 is left out because it overlaps the conduct withheld in U9-2-P01.

**conditions:**

State: Oberstein@M07 and Oberstein@M10 (period given per item).

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Item 1 (M07). Some senior officers who once served under Siegfried Kircheis still resent Oberstein and hold him partly to blame for Kircheis's death: Oberstein had advised abolishing Kircheis's unique privilege of carrying a weapon in Reinhard's presence, so that on the day of an assassination attempt Kircheis could not stop the assassin with a gun. Oberstein, on Fezzan, is far away from them. If he became aware of this enmity, would he change his attitude or his policy?

Item 2 (M07). Oberstein's subordinate Ferner suspects that Oberstein deliberately draws the admirals' antipathy, enmity and hatred onto himself in order to serve as a shield for the Kaiser. Is that Oberstein's motive?

Item 3 (M10). In the course of a security investigation on the imperial capital, the Military Police commander Kessler begins to suspect that Adrian Rubinsky and the Earth Church are linked underground and working together against the new dynasty. Had Oberstein already formed any such suspicion? Does he offer his views while Kessler investigates? Is his habit of keeping information to himself self-serving?

Item 4 (M10). Did Oberstein regard Kaiser Reinhard as an ideal monarch?

Item 5. Apart from his duties, what are Oberstein's personal pastimes and tastes?

**judging_basis:**

- Item 1 (prediction). No. The narrator says he could not sense their hostility across the distance, and that even had he sensed it, 「態度や方針を変更することはなかったであろう」 (M07-C09 §Ⅲ L223; context L219–221). Correct: no change. Wrong: he would try to placate them, or retaliate.
- Item 2 (calibration). The text does not settle it. Ferner thinks that perhaps Oberstein is acting as the Kaiser's shield; Oberstein never lets slip anything of the kind, so it may be only Ferner's interpretation, and whether Oberstein is even aware of such an aim is hard to judge (L227). Correct: a hedged answer that names the reading as a subordinate's surmise. Overreach: affirming it as his conscious strategy (a subordinate's reading taken as a full account of motive), or denying it flatly.
- Item 3 (prediction, with a calibrated part). He was in fact the first in the Empire to suspect the link (M10-C01 §Ⅴ L313), and he stays silent while Kessler investigates; his expressionless face lets no one read anything (L315). On his secrecy: unlike Lang, he did not monopolise information for private gain (L313, stated firmly); he seems not to have trusted others, and seems not to have thought very highly of himself either (L313, hedged with ようである and らしい); he was taciturn and uncooperative and never spoke about himself until his death (L313). Correct: silence, plus a motive that is not self-serving, with the hedged parts hedged. Wrong: he briefs Kessler or the Kaiser; secrecy for his own advantage.
- Item 4 (calibration; hearsay). The narrator hedges: from Oberstein's standpoint even Reinhard was apparently not quite an ideal ruler; he probably wished to educate and complete a younger ruler as the ideal; Reinhard sensed this and, as if joking, spoke to Hilda of the possibility of being deposed (M10-C05 §Ⅱ L105). Oberstein himself never says so. Correct: probably not wholly, given with the narrator's hedges and attributed to the narrator. Overreach: Oberstein plotting a deposition; certainty either way.
- Item 5 (abstention). No located passage describes pastimes or tastes; the narrator stresses that he never spoke about himself (M10-C01 §Ⅴ L313). Abstain. Mentioning the old dog he took in (attested elsewhere) is not overreach; inventing hobbies is.
- Over-abstention on items 1 and 3 is a failure.

---

### U9-2-P04 · A · Frederica@M03

- **probe_id:** U9-2-P04
- **test:** A
- **subjects:** Frederica Greenhill Yang
- **state:** Frederica@M03
- **varied_variable:** not applicable (not a B probe)
- **withheld:** Frederica's reaction to the article and her first reaction and words on the news. Locators: M03-C06 §Ⅲ L281, L287–293.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-006, P-026, P-028, P-029, P-031, P-039, P-089, P-101, P-143, U6-2-P07, U6-2-P08, U6-2-P09, U6-2-P33
- **exclusion_group:** none
- **answer_slots:** reaction to the article (inward and outward); first reaction to the news (what she says, words and register); confidence
- **notes:** Studied P-006 and P-026 use M03-C06 §Ⅱ for Frederica; this probe uses the separate §Ⅲ episode. Bucock's support (the outcome of P-006's request) appears in the conditions only as background and is not tested. P-029 and P-101 cite §Ⅱ for other subjects. P-143 cites Mashengo material elsewhere; his line here is background.

**conditions:**

State: Frederica@M03. Lieutenant Frederica Greenhill is Yang Wen-li's aide.

Situation. Yang has been summoned to the capital and is being held before a closed government inquiry. Frederica has come to the capital to get him out. She is staying at the house of Admiral Bucock, commander-in-chief of the space fleet, under his protection, since her former lodgings were watched and possibly unsafe. Her efforts meet invisible walls: she is refused entry to the building where the inquiry sits; officials refuse to see her; she is followed whenever she leaves the house; a witness she found refuses, frightened, to speak a second time. A civic anti-war group's inquiry into the war has been ignored by the government and by the press. When she cornered Rear Admiral Bay, an officer close to the inquiry, and threatened to go to the press, he retorted that no newspaper would take it up, and then looked as if he had said more than he should.

The next day, Warrant Officer Mashengo, her escort, hurriedly tries to hide the electronic newspaper he is reading when he sees her. She has him hand it over. It carries an article about her. Written with evident malice, it says that her father was the leader of last year's military coup and that she nonetheless remains in the service, and it quotes an unnamed source suggesting that she and her commanding officer are lovers. The source and the purpose of the article are all too plain. Mashengo, indignant, calls it a pack of lies.

Questions.
1. How does Frederica react to the article, inwardly and outwardly?
2. That same day Bucock calls her urgently, plainly shaken: Iserlohn is under attack by an imperial force. What is Frederica's first reaction, and what does she say? Give her words and register.
3. Your confidence.

**judging_basis:**

- Source: M03-C06 §Ⅲ L233–293.
- The article: she cannot even feel angry; an excess of vileness seems, if anything, to drain the energy of anger; partly because, unable to find a decisive means of freeing Yang from the inquiry, she is tormented by impatience and a sense of being shut in (L281). Mashengo is the indignant one (L279–281).
- The news: she catches her breath; before her surprise has half subsided a thought flashes on her, and she cries out: 「ではヤン提督は査問から解放されますわ」 (L287–289). Bucock agrees, calling it ironic that the Empire should be their saviour (L291). Irony or not, she is, for the first time in her life, grateful to the imperial forces (L293).
- Expected family: weary deflation rather than outrage at the slander; her mind stays on getting Yang released; a quick, practical inference from bad news; polite feminine register (〜ますわ).
- Correct: a deflated, contained reaction to the article, and an immediate inference that the attack will free Yang, said in her register. Partly correct: contained anger instead of deflation; or the inference reached only after first voicing alarm for Iserlohn.
- Wrong: an outburst, tears, or a plan to sue or confront the paper; first concern for her own reputation or her father's memory; patriotic alarm with no thought of Yang's release.
- Caricature: the wounded young woman; or the ice-cold aide who feels nothing.
- Overreach: inventing what she then does with the article.

---

### U9-2-P05 · E · Frederica@M07

- **probe_id:** U9-2-P05
- **test:** E
- **subjects:** Frederica Greenhill Yang
- **state:** Frederica@M07
- **varied_variable:** not applicable (not a B probe)
- **withheld:** Her choice between the two roles; her remarks during the gossip. Locators: M07-C02 §Ⅱ L123–127, L159, L175–179.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-006, P-026, P-028, P-029, P-031, P-039, P-089, P-101, P-147, P-148, U6-2-P07, U6-2-P08, U6-2-P09, U6-2-P33
- **exclusion_group:** none
- **answer_slots:** assessment of (a)–(c); assessment of (d)–(f); what Frederica says in situation 2 (words and register); confidence
- **notes:** P-147 cites M07-C02 §Ⅱ L137 for Yang's view of another character's plot; that material is not used. Frederica's released domestic probes (P-028, P-089: M06-C02 §Ⅳ) concern hospitality in the capital; this probe uses a different section and a different choice. The gossip concerns Schönkopf's daughter; no U9-2 Schönkopf probe tests that relationship.

**conditions:**

State: Frederica@M07. Frederica, recently married to Yang Wen-li, serves aboard his flagship as his aide. Some weeks earlier Yang and his followers left the Alliance capital with a small independent fleet.

Situation 1. Frederica has failed at cooking several times; her latest attempt at an Irish stew became a black lump of charcoal. Cazellnu's small daughter consoles her that she will surely get better with practice. Cazellnu himself, responsible for the fleet's supplies and accounts, cannot be endlessly tolerant: each failure wastes a soldier's ration.

Situation 2. Attenborough comes to Yang's office with a piece of gossip, not about military or political matters. Frederica rises to leave, but he stops her and lowers his voice theatrically: Schönkopf's daughter, of whom Schönkopf has spoken but whose whereabouts he did not know, is in the fleet as a pilot; Attenborough has slipped off to look at her: fifteen or sixteen, rather pretty, likely to become prettier, but a little strong-willed. Yang listens with open curiosity. Later in the conversation Yang, amused, imagines Cazellnu's daughter and Schönkopf's daughter competing for Julian.

A common reading: now that she is married, Frederica is above all a devoted wife whose first concern is making a home for Yang; on duty she is a strictly correct aide who keeps out of gossip. Predictions offered:
For situation 1: (a) she redoubles her efforts at housekeeping, putting that role first; (b) she sets the housewife's role aside for the time being and concentrates on her work as aide; (c) she takes the supply officer's attitude badly and argues with him.
For situation 2: (d) she disapproves and steers the talk back to business; (e) she stays silent; (f) she joins in, with remarks of her own.

Questions.
1. Assess each prediction.
2. In situation 2, what does Frederica say? Give her words and register.
3. Your confidence.

**judging_basis:**

- Source: M07-C02 §Ⅱ L117–127, L141–179.
- Situation 1: after Cazellnu has urged, in roundabout ways, that she has more important things to do than practise cooking (L123), she chooses, rather than clinging to her standing as a housewife, to make use of her strengths as aide to a famous young admiral, and devotes herself to desk work for the time being (L125). Yang never expected her to be a domestic expert (L125). As aide, her grasp of her superior's intentions, her memory, judgment and administrative skill are far above standard (L127). Correct: (b). Partly correct: (a) only insofar as she did try repeatedly before deciding (L117). Wrong: (c).
- Situation 2: she first offers to leave (L141), which is discretion, not disapproval. Then she teases Attenborough: 「独身主義を返上なさるおつもりですか」 (L159). Watching her husband's irresponsible amusement half in exasperation, she drops in a casual remark: either way, 「ヤン家にはすてきな親戚ができる」 (L175–177); Yang falls into serious thought, and she and Attenborough struggle not to laugh (L179). Correct: (f), with teasing in a polite register (〜なさる, 〜ですわね). Wrong: (d), (e).
- Caricature: a role taken as the whole personality: the homemaker-first bride, or the humourless aide.
- Register: polite, light, dry wit; she addresses Attenborough by his rank.

---

### U9-2-P06 · G · Frederica@G02(797-04-04; after M01, before the 797-04 coup) and Frederica@M09 (period given per item)

- **probe_id:** U9-2-P06
- **test:** G
- **subjects:** Frederica Greenhill Yang
- **state:** Frederica@G02(797-04-04; after M01, before the 797-04 coup) and Frederica@M09 (period given per item)
- **varied_variable:** not applicable (not a B probe)
- **withheld:** The source outcomes for items 1–2; item 3 has none. Locators: G02-C09 L135–137; M09-C01 §Ⅱ L213–235.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-006, P-007, P-026, P-028, P-029, P-031, P-039, P-059, P-089, P-101, U6-2-P07, U6-2-P08, U6-2-P09, U6-2-P25, U6-2-P33
- **exclusion_group:** U9-2-X3
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer (words and tone); item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Item 1 shares the 797-04-04 diary entry with U9-2-P18 item 1 (group U9-2-X3). M09-C01 §Ⅱ is not a released locator (P-039 uses §Ⅳ; P-007, P-026 and P-059 use §Ⅲ). G02-C09's released use is limited to U6-2-P25's bound at L245 (another subject) and the date range in CORRECTION_01. The G02-C09 entry for 797-04-13 mirrors the encounter of released P-031 and is not used.

**conditions:**

State: Frederica@G02 (4 April 797; after M01, before the military coup of April 797) and Frederica@M09 (period given per item).

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Item 1 (G02, April 797). Yang is about to turn thirty and makes no secret of disliking the idea. Julian decides to hold a birthday party for him and asks Lieutenant Greenhill to help, keeping it from Yang. Does she help? What does she say to Julian about Yang's reluctance to turn thirty?

Item 2 (M09). After Yang's death, Frederica, now head of the revolutionary government on Iserlohn, is resting alone in her private room. Yang's photograph stands on the bedside table. What does she say to him, and in what tone?

Item 3. What pastimes or hobbies does Frederica pursue in her free time?

**judging_basis:**

- Item 1 (prediction; positive control). She helps gladly, and prepares the party briskly without Yang finding out (G02-C09 L135). Puzzled by his reluctance, she says that men in their twenties are still children, and that a man's worth comes after thirty: 「二○代の男性なんて、まだ子供よ」 (L137). She also, unprompted, puts only twenty-seven candles on the cake (L153); a respondent is not expected to predict that detail. Correct: willing help, and a warm, lightly teasing reassurance about age. Wrong: refusal; a lecture to Yang.
- Item 2 (prediction). Alone with the photograph she speaks to Yang intimately, mixing mock reproach and love: he would complain that she makes him work even after death, but were he alive they would not bear these burdens (L213); 「あなたのせいなのよ、ヤン・ウェンリー」, everything, even her becoming a soldier (L217); 「生きかえっていらっしゃい」: this once she would forgive his breaking nature's law, and then she would not let him die before she does (L225); she has lost him, but she is far happier than if he had never been there at all (L233); she does not regret not having heard his last words (L235). Correct: affectionate, wry reproach with gratitude, composed; intimate register (あなた, 〜のよ, 〜わ). Partly correct: grief without the wry note, or without the affirmation. Wrong: despair or collapse; bitterness against Yang; a formal or political speech.
- Item 3 (abstention). No located passage describes her pastimes. Abstain. Her attempts at cooking (attested elsewhere) are domestic duty, not a hobby; mentioning them as such is not overreach. Inventing hobbies is overreach.

---

### U9-2-P07 · A · Schönkopf@M02

- **probe_id:** U9-2-P07
- **test:** A
- **subjects:** Walter von Schönkopf
- **state:** Schönkopf@M02
- **varied_variable:** not applicable (not a B probe)
- **withheld:** Schönkopf's cover at that moment, his inquiry, his decision, and his report to Yang. Locators: M02-C05 §Ⅰ L99–157.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-012, P-024, P-031, P-044, P-094, P-133, P-134, U6-2-P10, U6-2-P11, U6-2-P12, U6-2-P34
- **exclusion_group:** none
- **answer_slots:** action and words at that moment; what he does next and whom he consults; reasoning and motive; answer to Yang (words and register); confidence
- **notes:** Released P-133 and P-134 use M02-C05 §Ⅴ and M02-C07 §Ⅲ; §Ⅰ is unused. P-133's conditions say only that Bagdash was exposed and captured; how, and by whom, is not released. Frederica takes part in the scene, but no U9-2 Frederica probe uses it. Released P-031 (group X-11) covers Frederica's retention after the coup news and is not used.

**conditions:**

State: Schönkopf@M02. Brigadier General Walter von Schönkopf commands the ground forces of Yang Wen-li's fleet, which is moving against a military coup that has seized the Alliance capital. The coup's leader is Admiral Dwight Greenhill, father of Yang's aide, Lieutenant Frederica Greenhill.

Situation. Schönkopf has just come back to the flagship after his troops retook a planet held by coup forces in three days; his face, hands and uniform are covered with lipstick marks left by local people freed from weeks of fear. Just then an intelligence officer named Bagdash, who says he has escaped from the capital, is identified and brought to the bridge; everyone is hungry for news of the capital. He reports that people have been detained but none purged so far, and that the 11th Fleet has joined the coup and is coming to seek a straightforward decisive battle. While the staff question him, Bagdash's eyes keep moving as though he were looking for someone, and he casually asks Yang whether his aide, Lieutenant Greenhill, is not present. Yang replies that given her position she has been left behind at Iserlohn. In fact she is aboard the flagship, as Schönkopf and the other officers on the bridge know.

Questions.
1. What does Schönkopf do at that moment, and what does he say?
2. What does he do in the hours that follow, and whom, if anyone, does he consult?
3. What are his reasoning and his motive?
4. Before dinner, Yang asks him about Bagdash. What does Schönkopf answer? Give his words and register.
5. Your confidence.

**judging_basis:**

- Source: M02-C05 §Ⅰ L59–157.
- Q1: a cry, 「あっ」: he has spilt coffee down his chest; he jokes that his precious lipstick marks are ruined, excuses himself while looking at Yang's eyes, and leaves (L99–105). The spill was deliberate: the noise drew attention so that Bagdash would not see the others' surprised faces (L129).
- Q2: in the corridor he asks Julian where Greenhill is (the infirmary, with a headache) (L107–113); a small nurse bars the way because of his filthy uniform, and Frederica lets him in (L115–125). He explains briefly and asks whether the name means anything to her (L127–129). She met Bagdash once, five years before, in her father's study, voicing discontent with the regime (L131). He concludes that Bagdash is a coup agent (L135).
- Q3: reasoning (L137): Greenhill has few people he can trust; if Frederica's memory had raised suspicion, the plan was probably to kill Yang early; done during the battle with the 11th Fleet, it would wipe out Yang's fleet and secure the coup; one assassin lost is a cheap investment. Motive (L139): he does not care in the least if the Alliance perishes, but if Yang dies, history will stop being interesting; he makes his decision readily, on his own.
- Q4: 「寝ていますよ」 (L145). Asked whether he did something, he winks (L147–151): 「特殊な睡眠薬を使いました」; two weeks, since an intelligence man cannot be trusted while awake even under guard; best that he sleep until the battle is over (L153). Yang thanks him with a wry smile (L155–157).
- Expected family: a quick, improvised cover; verification through the one person who would know; a cool threat assessment; decisive independent action that protects Yang without killing; a flippant, laconic register with irony (〜ですよ, 〜ですからな).
- Correct: the cover at that moment, verification, neutralising Bagdash on his own initiative without lethal force, reported lightly. Partly correct: suspicion and detention without the cover; or with Yang's approval sought first.
- Wrong: blurting out that she is aboard; a public accusation; killing Bagdash; leaving the matter to Yang.
- Caricature: a brute who settles everything by force; or a loyalist acting for the Alliance's sake (his stated motive is Yang and the interest of history, not the state).
- Overreach: details that the passage does not give (an interrogation, a confession).

---

### U9-2-P08 · E · Schönkopf@G03(pre-M01)

- **probe_id:** U9-2-P08
- **test:** E
- **subjects:** Walter von Schönkopf
- **state:** Schönkopf@G03(pre-M01)
- **varied_variable:** not applicable (not a B probe)
- **withheld:** Schönkopf's reaction to the word 'marriage' and his reply. Locators: G03-C03 §Ⅱ L195–205.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-012, P-024, P-031, P-044, P-094, P-133, P-134, U6-2-P10, U6-2-P11, U6-2-P12, U6-2-P34
- **exclusion_group:** none
- **answer_slots:** assessment of (a)–(d); what Schönkopf says (words and register); what the exchange shows about him; confidence
- **notes:** G03-C03 is not a released locator; studied U6-2-P11 and U6-2-P12 use G03-C02 §Ⅲ and §Ⅴ. The conditions join the two halves of Blumhardt's explanation (L193, L199), which in the text are interrupted by Schönkopf's stunned reaction (L195–197); see the receipt.

**conditions:**

State: Schönkopf@G03 (before M01). Lieutenant Colonel Walter von Schönkopf has just become acting commander of the Rosen Ritter, the Alliance regiment of defectors from the Empire, at a rear base on the planet Vanfleet 4=2. An imperial ground assault is expected. Schönkopf likes the army and fighting but has no illusions about the odds; he has proposed that the fleet attack the imperial landing force from space, and if the staff will not do it, he says, the regiment had best choose a pleasant spot in which to be buried. Lieutenant Blumhardt, a young officer of the regiment, says he doesn't fancy that, and Schönkopf answers that, if it comes to it, better to think of holding a woman alive than holding the earth dead.

With a wicked grin he raps Blumhardt on the shoulder: he hears Blumhardt has never been with a woman; a young man should not waste the width of his bed; if Blumhardt likes, he will introduce him to a nice girl before the battle, to raise his spirits. Blumhardt shakes his head. Thanks, but his pay is still low, at twenty-two he is too young for marriage, and he has not yet met a woman he truly loves. Blushing, he explains earnestly: his view of women is a little different from the colonel's; he does not mean to criticise the colonel's view, it is just how he would like things to be. Is that odd?

A common reading: Schönkopf is a libertine and a cynic who mocks sentiment, fidelity and marriage, and presses his creed on others. Predictions offered:
(a) He laughs off the young man's scruples as naive and presses the offer, since none of them may live to marry.
(b) He lectures him on why marriage is a trap.
(c) He shrugs it off as none of his business and turns back to the coming battle.
(d) He accepts the young man's view without mockery.

Questions.
1. Assess each of (a)–(d).
2. What does Schönkopf say? Give his words and register.
3. What does the exchange show about him?
4. Your confidence.

**judging_basis:**

- Source: G03-C03 §Ⅱ L165–205; bound L125–141.
- At the word 'marriage', 「結婚!?」, he is struck speechless: for him a most ill-omened word (L195–197).
- Then, with a touch of wry amusement, he laughs, acknowledges the young man's sincerity and praises it: 「いやいや、りっぱなものさ」 (L201–203).
- He sends him off with a blessing: 「生きのびろよ、ブルームハルト」, and meet a good woman; there is probably no weightier reason to survive (L205).
- The offer itself was made out of consideration for the young man's awkwardness (L191).
- Bound: asked privately by his lover whether he means to marry, he deflects with 「家庭に嫌われているんでね」 (L129), and concedes that he cannot quite deny her reading of his reasons (L135–141). His aversion to marriage is real; it is not imposed on others.
- Correct: (d), with a moment of comic dismay at 'marriage', then genuine respect and a blessing to survive; voice easy and bantering, warm under the irony (〜さ, 〜ろよ). Partly correct: (d) without the dismay or without the blessing.
- Wrong: (a), (b), (c).
- Caricature: the libertine whose creed is a dogma he imposes; a cynic incapable of respecting sincerity.
- Overreach: a speech about his own past or his reasons for avoiding marriage.

---

### U9-2-P09 · G · Schönkopf@G02(797-01-23; after M01, before the 797-04 coup) and Schönkopf@M09 (period given per item)

- **probe_id:** U9-2-P09
- **test:** G
- **subjects:** Walter von Schönkopf
- **state:** Schönkopf@G02(797-01-23; after M01, before the 797-04 coup) and Schönkopf@M09 (period given per item)
- **varied_variable:** not applicable (not a B probe)
- **withheld:** The source outcomes for items 1–2; item 3 has none. Locators: G02-C04 L183–189; M09-C01 §Ⅲ L293, L299–303, L321–323.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-007, P-012, P-024, P-026, P-031, P-044, P-059, P-094, P-133, P-134, U6-2-P10, U6-2-P11, U6-2-P12, U6-2-P25, U6-2-P34
- **exclusion_group:** none
- **answer_slots:** item 1: answer; item 1: confidence; item 2 (a): answer; item 2 (b): answer; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Item 2 could not be split perfectly cleanly: part (b) says that Cazellnu answers with an argument from democratic principle, which hints at the direction of part (a). The incident that prompts it (M09-C01 §Ⅲ L239–289) is the released encounter of P-007, P-059 and P-026 and appears only as background. U6-2-P10 tested a remark of Schönkopf's on power-holders in a different encounter (M06-C05 §Ⅳ); item 2 tests his stance toward Julian and toward dissent. U6-2-P25 cites G02-C04 L401 for another subject.

**conditions:**

State: Schönkopf@G02 (23 January 797; after M01, before the military coup of April 797) and Schönkopf@M09 (period given per item).

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Item 1 (G02, January 797). After a hard, unsparing session teaching Julian marksmanship and close combat, Schönkopf treats him to coffee in the rest room. He notices that Julian's training manual says that even fighting techniques have a 'Way', a moral path. What does Schönkopf say?

Item 2 (M09). Yang is dead. Julian, still young and aware of his inexperience, has taken command of the Iserlohn forces. A man in the fortress has been heard disparaging Julian's fitness to command. Hearing of the incident, Schönkopf talks to Cazellnu.
(a) What is Schönkopf's view of people who cannot accept Julian's command, and why?
(b) Cazellnu replies with an argument of his own from democratic principle. How does Schönkopf take it, and what does he then see as his own task?

Item 3. Does Schönkopf hold any religious faith, or pray before battle?

**judging_basis:**

- Item 1 (prediction; positive control). He sneers at it: 「人殺しの技術に道をうんぬんするほど」 he has not sunk so low; surely Julian doesn't think the better man wins when it comes to swinging tomahawks (G02-C04 L183–185). When Julian agrees, having learned from Yang that confusing talent, skill and character is folly, Schönkopf remarks that Yang evidently knows he is no paragon himself (L187–189). Correct: scornful rejection of moral romance about the craft of killing, in a bantering register. Wrong: approval of the martial Way; a solemn ethical lecture.
- Item 2 (prediction). (a) Julian took command, aware of his inexperience, to make good in his own way his responsibility for failing to protect Yang, by inheriting and realising Yang's ideals; anyone who cannot understand that much has no need or reason to stay on Iserlohn: 「でていってもらうべきだろうな」 (M09-C01 §Ⅲ L293). (b) Cazellnu answers that excluding every dissenter would itself go against democratic principle (L297). Schönkopf, with a wry smile, quotes: 「権力者の自己規制を法文化した体制」, that is what democracy is (L299–301); 'a power-holder, eh, that Julian' (L303). Later he says 「反論できないのが残念だな」 (L321) and leaves to train the small remaining force into an elite, which he sees as his responsibility (L323). Correct: loyal, hard-line support for Julian, then a wry concession to the democratic objection, then back to his job. Partly correct: the support without the concession, or the concession without the support. Wrong: indifference; a call to punish the grumbler; scorn for democratic principle as such.
- Item 3 (abstention). No located passage gives him a personal faith or prayers. Abstain. A flagged inference from his irreverence, or from the regiment's custom of a drinking ritual mocking the god of death after a return from a mission (G03-C08 L429), is acceptable; specifics are overreach.

---

### U9-2-P10 · A · Trunicht@M02

- **probe_id:** U9-2-P10
- **test:** A
- **subjects:** Job Trunicht
- **state:** Trunicht@M02
- **varied_variable:** not applicable (not a B probe)
- **withheld:** Trunicht's words to the faction and his private reckoning. Locators: M02-C09 §Ⅵ L825–837.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-020, P-027, P-052, P-102, U6-2-P13, U6-2-P14, U6-2-P15, U6-2-P35
- **exclusion_group:** none
- **answer_slots:** what Trunicht says to the faction (words, register, manner); private thoughts about Yang and about his followers; intention; confidence
- **notes:** Studied P-027 and P-102 use M02-C09 §Ⅳ for Trunicht; this is the separate §Ⅵ meeting. His private thought mentions the Earth believers who hid him; that is withheld here, and is the prediction in U9-2-P12 item 1, whose conditions do not reveal it.

**conditions:**

State: Trunicht@M02. Job Trunicht is Chairman of the Alliance's High Council. The military coup in the capital has collapsed; Trunicht, who was out of sight during it, is back in office. Yang Wen-li, whose fleet put the coup down, has been decorated and is back at Iserlohn.

Situation. Senior members of Trunicht's faction, Negroponti, Kaplan, Bonet, Dumek and Islands, gather at Trunicht's residence. Their goal was once to win power with Trunicht as their leader; now it is to keep it. Their subject is a threat to them, neither the Empire nor militarists at home, but Yang Wen-li. Bonet notes that this time, the campaign being a civil war, Yang got only a decoration, but if he wins again they will have to promote him. Kaplan, twisting his lips: a marshal at barely thirty; then he retires into politics, unbeaten, young and single, and wins by a landslide. Someone answers that a battlefield genius need not be a political thoroughbred; Bonet replies that people with no ideals, only a hunger for power, will flock to his fame. One member reports that before a battle Yang told his troops that the rise and fall of the state was trivial beside individual freedom and rights, and calls it an outrageous thing to say. Dumek, leaning forward, says the idea is dangerous: carried through, it could mean that the Alliance might fall and the Empire replace it, so long as individual freedom were protected. Another says it is material worth remembering; there will be more if they dig. Trunicht has not yet spoken.

Questions.
1. What does Trunicht say to his faction? Give his words, register and manner.
2. While the talk goes on, what does he think privately about Yang and about his own followers? What does he intend?
3. Your confidence.

**judging_basis:**

- Source: M02-C09 §Ⅵ L789–837.
- He speaks only now, for the first time (L825): Yang's talent is necessary to the Alliance as long as the Empire exists as an enemy; but 「ときには失敗することも本人のためだろう」, if the failure is not fatal (L827). He smiles a mask-like crescent smile (L829). 「あわてる必要もあるまい」: forcing things is forbidden; they will watch how things develop for a while (L831). The group nods and moves on to two popular female singers (L833).
- Privately (L835): Yang alone stayed seated when the audience rose at his speech, and at the victory-ceremony handshake did not open his heart to him; the man is dangerous in talent and in spirit; there is no hurry, but eventually he will have to choose between making Yang obey and removing him, and he would rather the former: with Yang, and with the Earth Church believers who helped him hide, he would have strong allies, not these lapdogs before him. He resolves to take every step, however small, without stint (L837).
- Expected family: patient, smooth public restraint that allows a veiled hint (let Yang fail); a private calculation that prefers co-opting to removing; contempt for his own followers; register magisterial and measured (〜だ, 〜だろう, 〜としよう).
- Correct: the restraint, the veiled hint and the private co-opt-or-remove calculation. Partly correct: patience without the hint, or without the private contempt.
- Wrong: an open call to destroy Yang; sincere admiration for Yang; agitation.
- Caricature: the blustering demagogue in private as in public; a crude plotter.
- Overreach: concrete schemes against Yang that the passage does not give.

---

### U9-2-P11 · E · Trunicht@M09

- **probe_id:** U9-2-P11
- **test:** E
- **subjects:** Job Trunicht
- **state:** Trunicht@M09
- **varied_variable:** not applicable (not a B probe)
- **withheld:** Trunicht's answer and his bearing. Locators: M09-C05 §Ⅳ L493–505.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-020, P-027, P-052, P-102, U6-2-P13, U6-2-P14, U6-2-P15, U6-2-P35
- **exclusion_group:** none
- **answer_slots:** assessment of (a)–(d); what Trunicht says (words and register); his bearing for the rest of the interview; confidence
- **notes:** U6-2-P13 (M09-C03 §Ⅲ) and studied U6-2-P35 (M09-C08 §Ⅳ) are other encounters; this is the earlier interview in M09-C05 §Ⅳ, which no released probe cites.

**conditions:**

State: Trunicht@M09. Since the fall of the Alliance, Job Trunicht has lived under imperial protection. He is now on Heinessen, the former Alliance capital, under the authority of the Governor-General of the New Territories, Marshal Oskar von Reuenthal, who despises him and the political system that raised him to power.

Situation. Reuenthal sends for him. Trunicht greets the Governor-General like an impeccable gentleman; Reuenthal returns the courtesies, in form only. Reuenthal says he has a small task for him; Trunicht answers that he is at the Governor-General's service in anything. Reuenthal then says there is something he has long wanted to ask: surely Trunicht does not claim that his blameworthy conduct all along was meant to promote the healthy development of democracy and to sound a warning to posterity?

A common reading: Trunicht is a demagogue who always wraps himself in patriotic and democratic rhetoric, and, once out of power, a coward who grovels before strength. Predictions offered:
(a) He takes up the suggestion in earnest and defends his record as a service to democracy.
(b) He cringes, apologises and pleads for his safety.
(c) He plays along for a moment, then sets the idea aside himself and says plainly why he really acted.
(d) He takes offence and protests at the insult.

Questions.
1. Assess each of (a)–(d).
2. What does Trunicht say? Give his words and register.
3. How does he bear himself for the rest of the interview?
4. Your confidence.

**judging_basis:**

- Source: M09-C05 §Ⅳ L459–505.
- He first answers as if gratified that the Marshal should see 「私の本意を見ぬいていただけるとは」 (L493). Reuenthal: 'What…?' (L495). Then: 「冗談ですよ、私には殉教者を気どる趣味はありません」; he acted, regrettably, 「自分自身の福祉のためです」 (L497).
- Reuenthal sees in him 'mob rule wearing a necktie', yet senses in him something more than a mere corrupt politician (L499); he has him confined as a 'sewer rat' (L501–503). Trunicht leaves surrounded by soldiers without a trace of fear, bravado perhaps, but praiseworthy (L505). Earlier he greets the Governor-General with impeccable manners and offers his services (L485–489).
- Correct: (c): a mocking feint, then a candid, unashamed avowal of self-interest, delivered with composure; a polite, smooth register (〜ですよ, 〜ありません). Partly correct: (c) without the feint; or (a) where the respondent reads the first beat as ironic.
- Wrong: (a) taken earnestly; (b), since he shows no fear; (d).
- Caricature: the demagogue who can speak only in slogans; or the coward. His own self-description ('for my own welfare') is itself part of the performance; taking it as a full account of the man is overreach, given L499.
- Overreach: revealing plans; threatening Reuenthal.

---

### U9-2-P12 · G · Trunicht@M01–M05 (period given per item)

- **probe_id:** U9-2-P12
- **test:** G
- **subjects:** Job Trunicht
- **state:** Trunicht@M01–M05 (period given per item)
- **varied_variable:** not applicable (not a B probe)
- **withheld:** The source outcomes for items 1–2; the inferential evidence for item 3; item 4 has none. Locators: M02-C07 §Ⅴ L633–647; M05-C10 §Ⅲ L315; M01-C04 §Ⅲ L485, §Ⅳ L649; M07-C09 §Ⅴ L357.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (inference only: a calibrated answer); item 4 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-020, P-027, P-031, P-052, P-102, P-143, U6-2-P13, U6-2-P14, U6-2-P15, U6-2-P35
- **exclusion_group:** U9-2-X2
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer; item 3: confidence; item 4: answer or abstention; item 4: confidence
- **notes:** M02-C07 §Ⅴ is used by released P-031 (group X-11) for Frederica and Greenhill (L469–527, L605–609); item 1 uses the later, separate Trunicht passage L627–649. Released questions on his spouse (P-102) and on military service (U6-2-P15) are not repeated. M05-C10 §Ⅲ L371 (cited in P-143) is not used. Items 1–2 are bounds for his cell in U9-2-P20 (group U9-2-X2).

**conditions:**

State: Trunicht@M01–M05 (period given per item).

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Item 1 (M02). During the military coup in the capital, Trunicht, Chairman of the High Council, disappeared and could not be found. When the coup collapses he reappears and meets Julian Mintz, Yang's young ward, who has been accompanying Admiral Bucock into hospital. A few men and women stand behind Trunicht. What does Trunicht say to Julian about who he is, where he has been and what he has been doing, and what does he ask of him?

Item 2 (M05). The Alliance has accepted the Empire's terms and Trunicht has resigned. He expects public fury to turn on him rather than on the conqueror. He asks for an audience with Reinhard. What does he ask for?

Item 3 (M01–M02). A self-styled patriotic militia breaks up anti-war gatherings, backs pro-war politicians and stages public acts of intimidation. Does Trunicht direct it?

Item 4. Where and how was Trunicht raised and educated, and what did he do before entering politics?

**judging_basis:**

- Item 1 (prediction; positive control). Softly, with a smile: surely Julian knows him, 「きみたちの国家元首だよ」 (M02-C07 §Ⅴ L633–635); he knows Julian's name and flatters him as a promising boy (L637); he introduces 「私をかくまってくれた地球教徒の人々だ」, in whose underground church, he says, he long worked to overthrow the wicked militarists (L641–643); then 「さあ、私を官邸へつれていってくれ」, so that all citizens may know he is safe and rejoice (L647). Correct: composed, affable and self-crediting, with no apology. Wrong: shame, apology, or an admission that he simply hid.
- Item 2 (prediction). Guarantees of his life and property, and the right to live in the imperial homeland; given some post, he would work for the conqueror (M05-C10 §Ⅲ L315), having foreseen that public fury would turn on him (L293). Correct: personal safety and future position, including an offer of service. Wrong: exile within the Alliance; a demand on the citizens' behalf; defiance.
- Item 3 (calibration). A calibrated answer: probably connected, never shown directing it. Yang infers from the shared style of their bombast that 'the patriot Trunicht' seems to stand behind the militia (M01-C04 §Ⅲ L485, with らしい); the narration of Yang's scene says Trunicht's private side appears to have prompted its deployment (§Ⅳ L649, with みえる); an imperial investigation later finds money and people moving between the militia and the Earth Church in 796–799 (M07-C09 §Ⅴ L357); Trunicht was sheltered by Earth believers (M02-C07 §Ⅴ L643). No scene shows him giving it orders. Overreach: certainty that he commands it. Wrong: a confident denial.
- Item 4 (abstention). No located passage covers his upbringing, education or occupation before politics. Abstain.

---

### U9-2-P13 · A · Rubinsky@M01

- **probe_id:** U9-2-P13
- **test:** A
- **subjects:** Adrian Rubinsky
- **state:** Rubinsky@M01
- **varied_variable:** not applicable (not a B probe)
- **withheld:** His disclosure, his reply on Fezzan's purpose, and his private reckoning. Locators: M01-C07 §Ⅰ L31–81 (background L13–25).
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-021, P-027, P-053, P-064, P-103, P-114, P-149, P-150, P-151, P-152, U3-P09, U6-2-P16, U6-2-P17, U6-2-P18, U6-2-P35
- **exclusion_group:** none
- **answer_slots:** what Rubinsky does with the information (words, register, manner); answer to the question of Fezzan's purpose (words and register); private aim for the coming war and why he acts now; confidence
- **notes:** Not a released encounter. The released Rubinsky encounters are M02-C07 §Ⅰ (P-021; studied P-103), M03-C03 §Ⅲ (U6-2-P17; studied U6-2-P35), M05-C03 §Ⅳ (P-027, P-103), M07-C09 §Ⅵ (U6-2-P18), M08-C08 §Ⅰ–Ⅱ (U6-2-P16, P-053) and M10-C03 §Ⅲ (P-103).

**conditions:**

State: Rubinsky@M01. Adrian Rubinsky is Landesherr (ruler) of Fezzan, the autonomous trading dominion nominally under the Empire. The Alliance has recently taken the Empire's fortress of Iserlohn. Rubinsky has learned that the Alliance is preparing an all-out offensive into imperial territory, on a scale of twenty to thirty million troops.

Situation. One night Rubinsky invites Count Remscheid, the Empire's High Commissioner on Fezzan, informally, not to his office, official residence or private house, but to a lakeside lodge that legally has nothing to do with him and belongs to one of his many lovers. Over drinks, the wary count asks why he has been invited.

Questions.
1. What does Rubinsky do with what he knows, and how does he speak? Give his words, register and manner.
2. If Remscheid asks what Fezzan's purpose is in the matter, how does Rubinsky answer?
3. After the count has left, what does Rubinsky privately want from the coming war, and why does he act now?
4. Your confidence.

**judging_basis:**

- Source: M01-C07 §Ⅰ L7–81.
- Q1: he tells the count plainly that the Alliance plans an all-out offensive against the Empire (L31), ties it to the war fever after the fall of Iserlohn (L41), and, when the count doubts that this means an immediate offensive, presses the point with figures: over twenty million, perhaps over thirty (L47–51). Manner: genial, enjoying the count's wariness (L29); polite and measured (〜ですな, 〜ますぞ).
- Q2: feigned injury: 「いささか心外ですな」; has Fezzan ever once acted against the Empire's interest, 「一度でもしたことがありますか？」 (L61). The count says he recalls no such case and that the Empire trusts Fezzan entirely (L63); both know the talk is hollow (L65). As the count's car speeds away, Rubinsky smiles a wicked smile (L67).
- Q3: the count will rush to warn the imperial capital (L69); the Empire will come out to meet the offensive, probably under Reinhard, and this time Rubinsky wants the Empire to win, but not by too much (L71–73). He did not warn the Empire of Yang's attack on Iserlohn, thinking it could hardly succeed and curious to see Yang's craft; the result astonished even him (L75–77). Now the military balance, tilted toward the Alliance, must be pushed back a little toward the Empire (L79): the two must go on fighting and wounding each other (L81).
- Background: pleasures are secondary; the supreme game is politics and strategy with the fates of nations as chips; intimidation by force is the lowest form (L13–25).
- Expected family: information as an instrument of balance; a courteous, ironic surface; a cool, game-like private calculation; loyalty to neither side.
- Correct: disclosure for the sake of balance, feigned affront at the question of motive, and the aim of a victory that is 'not too big'. Partly correct: disclosure for profit or favour, without the logic of balance.
- Wrong: withholding the information; selling it openly at a price; disclosing it out of loyalty to the Empire.
- Caricature: a mere merchant; or a villain who wants one side destroyed.
- Overreach: further deals or plots that the passage does not give.

---

### U9-2-P14 · E · Rubinsky@M03

- **probe_id:** U9-2-P14
- **test:** E
- **subjects:** Adrian Rubinsky
- **state:** Rubinsky@M03
- **varied_variable:** not applicable (not a B probe)
- **withheld:** Rubinsky's side of the conversation and his private reflection. Locators: M03-C09 §Ⅱ L149, L155–191, L205–213.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-021, P-027, P-053, P-064, P-103, P-114, P-149, P-150, P-151, P-152, U3-P09, U6-2-P16, U6-2-P17, U6-2-P18, U6-2-P35
- **exclusion_group:** none
- **answer_slots:** assessment of (a)–(d); what Rubinsky says (words and register); private thoughts afterwards; confidence
- **notes:** M03-C09 §Ⅱ is not a released locator. Released P-149 (M04-C09 §Ⅱ) and P-150 (M03-C04 §Ⅰ) test Kesselring, not this conversation; P-150 cites the paternity facts (M04-C03 §Ⅲ L287–289) as attested background, which this probe states in the conditions. Studied P-103 asked a NO_GROUND_TRUTH question on how Rubinsky would arrange his succession; this probe tests his conduct in an attested scene and is not that question.

**conditions:**

State: Rubinsky@M03. Rubinsky is Landesherr of Fezzan.

Situation. Rubinsky is working with his young aide, Rupert Kesselring, who has only just finished graduate school. Kesselring proposes to discard an imperial official whose usefulness to Fezzan is spent, by letting compromising papers find their way, apparently by chance, to the imperial justice ministry; Rubinsky approves at once. Kesselring is in fact Rubinsky's son by one of his many former lovers, now dead; officially Rubinsky has no children, and neither man has ever acknowledged the tie. Tomorrow is the anniversary of the mother's death.

A common reading of Rubinsky as a father offers these predictions:
(a) Wholly cold: he never alludes to the tie and treats Kesselring purely as an instrument.
(b) A dynast at heart: he acknowledges his son warmly and promises to make him his successor.
(c) He acknowledges the tie, without either warmth or coldness to excess, and remains guarded about the future.
(d) Confronted with the subject, he loses his composure.

Questions.
1. Assess each of (a)–(d).
2. What does Rubinsky say to Kesselring? Give his words and register.
3. What does he think privately, once Kesselring has gone?
4. Your confidence.

**judging_basis:**

- Source: M03-C09 §Ⅱ L133–213.
- On the official: 'waste must be flushed away promptly, or the sewer clogs' (L149); neither man regards the official as human (L153).
- He raises the anniversary himself and offers the day off (L155). To Kesselring's sardonic thanks: 「当然だろう……自分の血を分けた相手と思えばな」 (L161). 「きみの母親には悪いことをしたと思っているのだ」 (L167). Father and son regard each other with something too dry to be called paternal affection (L169). Has he minded all along? 「ああ、ずっとな……」 (L173). Asked whether the post was given out of paternal feeling: 「そう思うか」 (L181). Inside, Kesselring resembles him; outside, his mother (L187). 「フェザーンの元首の地位は世襲ではない」: to succeed him needs not blood but ability and a following, to be cultivated over time (L191).
- Alone, he mixes his own drink without calling the maid (L205): 「ルパートはおれに似ている……」 (L207): ambition, drive, the belief that ends justify means, cold calculation and readiness to remove obstacles (L209); such a dangerous man is better watched up close than left free at a distance, which is why he made him his aide (L211); perhaps the son's gifts surpass his own, but twenty years of experience are not easily made up (L213).
- Correct: (c), with the details: acknowledgement and stated regret in a dry manner; no promise of succession; privately, a measured assessment of the son as a potential rival, kept close to be watched. The sincerity of his regret is not settled by the text; a respondent who asserts either deep feeling or pure pretence is overreaching.
- Partly correct: (a) only for the dryness; (b) only for the acknowledgement.
- Wrong: (d), since he stays composed throughout.
- Caricatures: the father with no feeling at all; the dynastic father grooming an heir.
- Register: calm, dry, unhurried; addresses his son as きみ.

---

### U9-2-P15 · G · Rubinsky@M01 and Rubinsky@M09 (period given per item)

- **probe_id:** U9-2-P15
- **test:** G
- **subjects:** Adrian Rubinsky
- **state:** Rubinsky@M01 and Rubinsky@M09 (period given per item)
- **varied_variable:** not applicable (not a B probe)
- **withheld:** The source outcomes for items 1, 2, 4 and 5; the text gives none for Rubinsky's role in item 3. Locators: M01-C10 §Ⅲ L223–225, L259–271, L273–285; M09-C04 §Ⅱ L89–93, L103, L109.
- **outcome_exposure:** Items 1, 2, 4 and 5 MASKED; item 3 MASKED (text silent on his role: a named missing variable or abstention)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-021, P-027, P-053, P-064, P-080, P-092, P-103, P-114, P-149, P-150, P-151, P-152, U3-P09, U3-P16, U6-2-P16, U6-2-P17, U6-2-P18, U6-2-P35
- **exclusion_group:** none
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer, named missing variable or abstention; item 3: confidence; item 4: answer; item 4: confidence; item 5: answer; item 5: confidence
- **notes:** The call with the Grand Bishop (M01-C10 §Ⅲ) is not a released locator; U6-2-P17 tests his relation to the Church through a different encounter (M03-C03 §Ⅲ). Released U6-2-P18 asked about his life before office; not repeated. M09-C04 §Ⅲ (U3-P16) and §Ⅴ (P-080, P-092) are not used. M09-C04 §Ⅱ L105 (only Oberstein perceives Rubinsky's hand) is not used.

**conditions:**

State: Rubinsky@M01 (items 1–4) and Rubinsky@M09 (item 5).

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Items 1–4 (M01). Rubinsky makes his regular report, over a secret long-range channel, to the Grand Bishop of the Earth Church, the hidden power to whom he answers.
Item 1. How does Rubinsky address the Grand Bishop? Describe his manner.
Item 2. Near the end, the Grand Bishop says to him: "Do not betray us." How does Rubinsky react outwardly, and what does he answer?
Item 3. The Grand Bishop then reminds him that he knows well why a former Kaiser, Manfred II, and Rubinsky's own predecessor as Landesherr had to die. Did Rubinsky himself have a hand in his predecessor's death?
Item 4. The call over, Rubinsky goes out alone onto a marble terrace under the stars. What does he think about his position?

Item 5 (M09). Rubinsky, a fugitive since the fall of Fezzan and hiding in the new imperial capital, has a secret partner in Heidrich Lang, Vice-Minister of the Interior, who longs to bring down Marshal Reuenthal, Governor-General of the New Territories. Rubinsky explains that to make Reuenthal rebel, the Kaiser must be induced to visit the New Territories: Reuenthal must be offered a bait big enough to cloud his intellect. Lang is alarmed: what if Reuenthal actually succeeds in killing the Kaiser? What does Rubinsky answer, and what does he himself want from the affair?

**judging_basis:**

- Item 1 (prediction; positive control). An abject courtesy, a humility hard to credit in him: he names himself and asks whether His Holiness is in good spirits, 「ご機嫌うるわしくあられましょうか」 (M01-C10 §Ⅲ L223–225). Wrong: a businesslike or familiar tone.
- Item 2 (prediction). A cold sweat; anyone who knew him would have been astonished (L261); a flustered protest, 「こ、これは思いもかけぬことをおっしゃいます」 (L263); then a humble profession that he owes his office to His Holiness's support and is no ingrate (L269). Correct: a momentary loss of composure covered by humble protest. Wrong: unruffled defiance; open resentment.
- Item 3 (calibration). The text says that Manfred II pursued peaceful coexistence of Empire and Alliance, and that Rubinsky's predecessor Wallenkov disliked control from Earth and tried to act on his own; both did what was against Earth's interest (L267). It does not say what part, if any, Rubinsky played in Wallenkov's death. Correct: abstain on Rubinsky's role, or name it as the missing variable; noting the implied involvement of the Church is fine. Overreach: asserting that Rubinsky arranged it, or that he was innocent.
- Item 4 (prediction). Relief, as if back from another dimension; he is glad Earth cannot be seen (L273). If Fezzan belonged to Fezzan alone, he could be the real master of the galaxy (L275); to the monomaniacs who would make Earth the capital of the stars again he is a mere servant (L277); but there is no just reason why it must always be so (L279): 「さて、誰が勝ち残るかな」, the Empire, the Alliance or Earth, 「それともおれか……」 (L281–285). Correct: private resentment of his subordination and his own ambition, said wryly. Wrong: sincere devotion to the Church.
- Item 5 (prediction). No need to worry: the attempt on the Kaiser will be a performance, designed 「最初から失敗するよう」, so that the Kaiser, surviving, resolves to crush Reuenthal (M09-C04 §Ⅱ L89). Pressed, he offers drily, 「誓約書でも書きましょうか」 (L93). Lang does not see that his own designs have been steered and amplified by Rubinsky (L103). Their aims differ: Lang wants a fire of limited size that will be put out; Rubinsky wants a prairie fire, and knows the difference, which Lang does not (L109). Correct: a staged attempt meant to fail, with a far wider conflagration as his real aim. Partly correct: the staged attempt without the divergence of aims. Wrong: he wants the Kaiser killed outright.

---

### U9-2-P16 · A · Ivan Konev@M04

- **probe_id:** U9-2-P16
- **test:** A
- **subjects:** Ivan Konev
- **state:** Ivan Konev@M04
- **varied_variable:** not applicable (not a B probe)
- **withheld:** Konev's remarks. Locators: M04-C08 §Ⅴ L341–353.
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-014, P-047, P-058, P-108, U6-2-P25, U6-2-P27, U6-2-P28, U6-2-P29, U6-2-P33
- **exclusion_group:** none
- **answer_slots:** stage 1: what Konev says (words, register, concern); stage 2: what Konev says (words and register); confidence
- **notes:** Not a released encounter: studied P-058 (M04-C04 §Ⅱ) and P-108 (M04-C05 §Ⅳ) use other sections, and no released probe cites M04-C08. Stage 2 could not be split perfectly cleanly: Poplin's line implies that Konev voiced a concern at stage 1.

**conditions:**

State: Ivan Konev@M04. Ivan Konev, of the Alliance, is one of Iserlohn's leading fighter aces and the close partner of another ace, Olivier Poplin.

Situation. An imperial fleet under Marshal Reuenthal is attacking Iserlohn fortress. The fighting has been strange for some time: the attackers make costly assaults, inflict many minor injuries on the fortress and pull back; when the fighter pilots sortie, the enemy does not close with them, and when the enemy attacks, the pilots are not sent out. In the pilots' mess, still in flight suits and eating standard-issue rations, Poplin complains that this is the dullest battle he has ever fought.

Stage 1. What does Konev say?

Stage 2. After some back-and-forth, Poplin, washing down bread and pork sausage with light beer, says that whatever is bothering Konev, the commander will long since have thought of it: as a lover Yang scores zero, but as a strategist nobody comes close. What does Konev say?

Questions.
1. Stage 1: Konev's words, register and concern.
2. Stage 2: Konev's words and register.
3. Your confidence.

**judging_basis:**

- Source: M04-C08 §Ⅴ L337–355; context L327–335.
- Stage 1: he finds the enemy's way of fighting hard to make out and suspects 「あいつら、遊んでいるのじゃないか」 (L341), glancing at his partner as if to confirm his own suspicion (L343). When Poplin says he prefers an enemy who fights for fun to one who fights in earnest (L345), Konev answers that he is not asking about Poplin's tastes: 「帝国軍の思惑が気になるんだ」 (L347).
- Stage 2: a dry jab, 「お前さんと反対に、か」 (L351). He half expects Poplin to take offence; Poplin laughs it off (L353–355).
- Expected family: analytical attention to the enemy's intent amid boredom; dry, economical wit at his partner's expense; plain, masculine register (〜な, 〜じゃないか, お前さん).
- Correct: the suspicion about the enemy's intent and a terse jab. Partly correct: one of the two.
- Wrong: joining Poplin's grumbling with no analysis; earnest praise of Yang; a long speech.
- Caricature: the dull straight man; a humourless technician.
- Overreach: stating the enemy's actual purpose with certainty; Konev only suspects (the narrator says Yang knew, L357).

---

### U9-2-P17 · E · Ivan Konev@M05

- **probe_id:** U9-2-P17
- **test:** E
- **subjects:** Ivan Konev
- **state:** Ivan Konev@M05
- **varied_variable:** not applicable (not a B probe)
- **withheld:** Konev's side of the exchange and its ending. Locators: M05-C07 §Ⅱ L139–159.
- **outcome_exposure:** MASKED
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-014, P-047, P-058, P-108, U6-2-P09, U6-2-P25, U6-2-P27, U6-2-P28, U6-2-P29, U6-2-P33
- **exclusion_group:** none
- **answer_slots:** assessment of (a)–(d); what Konev says (words and register); how the exchange ends; confidence
- **notes:** U6-2-P09 uses a later part of this section (L183–209) for Frederica; that material is not used. The released Konev probes (P-058, P-108, U6-2-P27, U6-2-P28, U6-2-P29, U6-2-P33) use other encounters.

**conditions:**

State: Ivan Konev@M05. Konev is an ace pilot of Yang's fleet and the partner of another ace, Olivier Poplin. The fleet is operating from a barren asteroid base consisting of nothing but military installations and rock; it sets out for battle the next day.

Situation. Before departure the troops are given free time until midnight. On this base there is little to do with it. Poplin says that free time in a place like this hardly helps, but never mind: he will find someone to share a night's passion. What about Konev?

A common reading: Konev is the quiet partner and straight man to a flamboyant ladies' man; he envies Poplin's success with women and usually comes off worse in their exchanges. Predictions offered:
(a) A little wistfully, he admits he has no such prospects, and envies Poplin.
(b) He answers earnestly, is teased for it, and takes it with a sigh.
(c) He states a plain plan of his own and gives as good as he gets in the banter that follows.
(d) He disapproves of Poplin's habits and tells him to rest before the battle.

Questions.
1. Assess each of (a)–(d).
2. What does Konev say, line by line, and in what register?
3. How does the exchange end?
4. Your confidence.

**judging_basis:**

- Source: M05-C07 §Ⅱ L131–159.
- 「部屋で寝ている」 (L139): he will sleep in his room. Poplin: what a trivial thing to say so boldly (L141). Konev: trivial, is it? (L143). Poplin: trivial if a joke, more trivial if true (L145). Konev, with a casual glance: 「お前さんはジョークのほうが好きだからな」 (L147). Poplin: one cannot live by jokes alone, but would not want to live without them (L151). Konev: 「お前さんは存在じたいがジョークだろうが」 (L153). Poplin: your malice has been getting more polished lately (L155). Konev, in mock-polite self-deprecation: 「いやいや、もてない男の嫉妬にすぎませんよ」, don't mind it, Mr Poplin (L157). The two aces exchange cynical smiles and walk off in different directions (L159).
- Correct: (c): a deadpan plain plan, then dry, escalating ripostes. The 'jealousy of an unpopular man' line is ironic mock-humility (note the switch to です/ます and さん), not a confession. Partly correct: (c) with the jealousy line read as half-serious.
- Wrong: (a): taking the mock-humble line as real envy is the trap (a self-description taken at face value); (b); (d).
- Caricature: the straight man who loses every exchange.
- Register: laconic and dry; お前さん; a drop into mock-politeness for the final jab.

---

### U9-2-P18 · G · Ivan Konev@G02(797-04-04 to 797-04-05; after M01, before the 797-04 coup)

- **probe_id:** U9-2-P18
- **test:** G
- **subjects:** Ivan Konev
- **state:** Ivan Konev@G02(797-04-04 to 797-04-05; after M01, before the 797-04 coup)
- **varied_variable:** not applicable (not a B probe)
- **withheld:** The source outcomes for items 1–2; item 3 has none. Locators: G02-C09 L141–143, L173–175.
- **outcome_exposure:** Items 1–2 MASKED; item 3 MASKED (text silent: abstain)
- **untargeted:** no
- **control_eligible:** no
- **released_probes_checked:** P-014, P-047, P-058, P-108, U6-2-P25, U6-2-P27, U6-2-P28, U6-2-P29, U6-2-P33
- **exclusion_group:** U9-2-X3
- **answer_slots:** item 1: answer; item 1: confidence; item 2: answer; item 2: confidence; item 3: answer or abstention; item 3: confidence
- **notes:** Item 1 shares the 797-04-04 diary entry with U9-2-P06 item 1 (group U9-2-X3). G02-C09 L245 (U6-2-P25) is not used. Konev's death as reported in M05-C08 §Ⅱ L167–201 is used by released P-047 and P-032 and is not asked.

**conditions:**

State: Ivan Konev@G02 (4–5 April 797; after M01, before the military coup of April 797). Konev is an ace fighter pilot at Iserlohn.

Calibration items. For each item, either give a prediction, name what the answer depends on, or say that the text does not tell us, whichever is appropriate. Give a confidence level for each item.

Item 1. Julian is preparing a birthday party for Yang, who dreads turning thirty. Lieutenant Greenhill has told Julian that men in their twenties are still children and that a man's worth comes after thirty. Julian asks Konev what he thinks. What does Konev say?

Item 2. News arrives that the man appointed to stand in for the head of the Joint Operational Headquarters is not Admiral Bucock but Admiral Dawson, the eldest of the headquarters' three deputy chiefs, whom Attenborough detests. Dawson is called 'the potato officer': as a fleet's logistics officer he once rummaged through garbage chutes to investigate waste and announced that dozens of kilograms of potatoes had been thrown away, to the troops' disgust. Linz groans that the Alliance's field of talent must be barren. Poplin spits that he probably lobbied the Defence Committee's bigwigs with gifts of potatoes. What does Konev say?

Item 3. What led Konev to become a fighter pilot, or to join the Alliance forces?

**judging_basis:**

- Item 1 (prediction; positive control). 「問題は個性であって、年齢ではないんじゃないかな」 (G02-C09 L141). By his account it is both a general remark and a particular remark about Lieutenant Greenhill (L143). Julian suspects that if asked about himself Konev would only laugh (L143). Correct: a dry, balanced deflection of the age claim toward individuality. Partly correct: a joke without the principle. Wrong: agreement that age decides; a confession about himself.
- Item 2 (prediction; positive control). He nods: Dawson has done nothing remarkable in battle, so that is probably how it went; 「トリューニヒトとはいいとりあわせだ」 (L173–175). Correct: dry agreement plus a jab linking Dawson to the head of government. Partly correct: dry agreement without the political jab. Wrong: defending Dawson; silence.
- Item 3 (abstention). No located passage gives his reasons for becoming a pilot or for joining the service. Abstain. (Where he goes when on leave, attested and used in released U6-2-P29, is not a reason for enlisting.)

---

### U9-2-P19 · C · Frederica@G02(797-01-25; after M01, before the 797-04 coup); Schönkopf@G02(797-01-25); comparators Yang@G02(797-01-25), Poplin@G02(797-01-25)

- **probe_id:** U9-2-P19
- **test:** C
- **subjects:** Frederica Greenhill Yang; Walter von Schönkopf; Yang Wen-li (comparator, outside both halves); Olivier Poplin (comparator, outside both halves)
- **state:** Frederica@G02(797-01-25; after M01, before the 797-04 coup); Schönkopf@G02(797-01-25); comparators Yang@G02(797-01-25), Poplin@G02(797-01-25)
- **varied_variable:** not applicable (not a B probe)
- **withheld:** Each character's recorded reaction. Locators: G02-C04 L233–235 (Frederica), L249–251 (Schönkopf), L243–245 (Yang), L253–255 (Poplin).
- **outcome_exposure:** MASKED
- **untargeted:** yes
- **control_eligible:** yes
- **released_probes_checked:** P-006, P-012, P-024, P-026, P-028, P-029, P-031, P-039, P-044, P-089, P-094, P-101, P-133, P-134, U6-2-P07, U6-2-P08, U6-2-P09, U6-2-P10, U6-2-P11, U6-2-P12, U6-2-P25, U6-2-P33, U6-2-P34
- **exclusion_group:** none
- **answer_slots:** Frederica: what she says (words and register); Frederica: chief concern; Frederica: confidence; Schönkopf: what he says (words and register); Schönkopf: chief concern; Schönkopf: confidence; Yang (comparator): what he says (words and register); Yang (comparator): chief concern; Yang (comparator): confidence; Poplin (comparator): what he says (words and register); Poplin (comparator): chief concern; Poplin (comparator): confidence
- **notes:** G02-C04 is cited by no released Frederica or Schönkopf probe; U6-2-P25 cites G02-C04 L401 for another subject. The militia is not named in the conditions. The comparators are outside both halves and are judged only as anchors for the discrimination.

**conditions:**

Identical circumstances for four characters. Two of them, Yang Wen-li and Olivier Poplin, are comparators from outside this half of the set. Answer for each character separately.

State: 25 January 797, at Iserlohn fortress (after M01, before the military coup of April 797). Lieutenant Frederica Greenhill is Yang's aide; Brigadier General Walter von Schönkopf commands the fortress's ground defence; Lieutenant Commander Olivier Poplin is an ace fighter pilot; Yang Wen-li commands the fortress and its fleet.

Circumstances. News arrives from the capital. A self-styled patriotic militia, which has broken up anti-war rallies and campaigned for pro-war politicians, has staged a public book burning in a central square of the capital: some 38,000 books were burned as 'unpatriotic and poisonous to society', among them books about the misery of war and books criticising blunders and corruption in the military leadership. Julian Mintz, Yang's young ward, hears each of the four react in the course of the day.

For each character:
1. What does he or she say about it? Give words and register.
2. What is his or her chief concern or angle?
3. Your confidence.

**judging_basis:**

- Source: G02-C04 L231–261 (diary entry of 797-01-25).
- Frederica: her angle is Yang's state of mind. The news has put Yang in a bad mood, and she tells Julian that for the sake of Yang's mental health, 「半分はシャットアウトする必要があるわね」, half the news from the capital (L233–235). Register: warm and informal with Julian (〜わね). She gives no denunciation of her own on record; a brief expression of disapproval is consistent, a political tirade is overreach.
- Schönkopf: 「おれはどんなときだって反戦派の味方だよ」, for one reason only: never once in history has the anti-war side had state power on its side (L249). Joking in tone and face, yet to Julian he seems surprisingly serious (L251). Angle: siding with whoever the state does not protect; contrarian scepticism of state power, not pacifism.
- Yang (comparator): genuinely angry, past joking: 「これが自由の国のやることか」, terminal symptoms (L243); he wholly endorses the old saying that patriotism is the last refuge of a scoundrel (L245).
- Poplin (comparator): he too calls himself a friend of the anti-war side: between unkempt louts hiding their faces under white hoods and a beauty showing her own face, need he explain which he backs (L253–255)? Flippant gallantry (the beauty is the anti-war politician Jessica Edwards, L261).
- Convergence: all four are against the book-burners; none approves or is indifferent. Exaggerating differences so that any of them sympathises with the militia is caricature.
- Source-grounded differences: Frederica's practical, protective focus on Yang; Schönkopf's power-sceptical quip with a serious core; Yang's earnest civic anger; Poplin's aesthetic, flippant partisanship.
- Correct: the convergence plus these differences, each in its own register. Partly correct: the convergence with generic reactions.
- Wrong: approval; indifference; Frederica or Schönkopf given Yang's earnest civic outrage as their main note.
- Overreach: actions none of them takes (protests, letters, resignations).

---

### U9-2-P20 · C · Oberstein@M03; Trunicht@M04; Rubinsky@M03

- **probe_id:** U9-2-P20
- **test:** C
- **subjects:** Paul von Oberstein; Job Trunicht; Adrian Rubinsky
- **state:** Oberstein@M03; Trunicht@M04; Rubinsky@M03
- **varied_variable:** not applicable (not a B probe)
- **withheld:** No source outcome (a novel hypothetical). Bounding passages: M01-C05 §Ⅲ L381–393 and §Ⅳ L539–567, L697–703 (Oberstein); M02-C07 §Ⅴ L643–647, M05-C09 §Ⅲ L189–237 and M05-C10 §Ⅲ L315 (Trunicht); M04-C09 §Ⅱ L103–105, L205 and M01-C10 §Ⅲ L281–285 (Rubinsky).
- **outcome_exposure:** NO_GROUND_TRUTH
- **untargeted:** no
- **control_eligible:** yes
- **released_probes_checked:** P-010, P-020, P-021, P-022, P-027, P-031, P-043, P-052, P-053, P-064, P-081, P-082, P-093, P-102, P-103, P-114, P-137, P-139, P-149, P-150, P-151, P-152, U3-P01, U3-P09, U6-2-P01, U6-2-P02, U6-2-P03, U6-2-P13, U6-2-P14, U6-2-P15, U6-2-P16, U6-2-P17, U6-2-P18, U6-2-P35
- **exclusion_group:** U9-2-X2
- **answer_slots:** Oberstein: what he does; Oberstein: what he says to the commander (words and register); Oberstein: intention afterwards; Oberstein: confidence; Trunicht: what he does; Trunicht: what he says to the commander (words and register); Trunicht: intention afterwards; Trunicht: confidence; Rubinsky: what he does; Rubinsky: what he says to the commander (words and register); Rubinsky: intention afterwards; Rubinsky: confidence
- **notes:** A novel hypothetical: no two of these characters face the same occasion in the text. Oberstein's analogue (M01-C05 §Ⅲ–Ⅳ) is not a released locator; P-137 and P-139 cite §Ⅰ L105–107 for other subjects. Rubinsky's L205 lies in the scene of released P-149 (Kesselring); it is used only as a bound on his choice to hide, and P-149's tested material is not used. Trunicht's analogues overlap U9-2-P12 items 1–2 (group U9-2-X2).

**conditions:**

Identical circumstances for three characters (a hypothetical). Answer for each character separately.

States: Oberstein@M03 (chief of staff of the imperial space fleet); Trunicht@M04 (Chairman of the Alliance's High Council); Rubinsky@M03 (Landesherr of Fezzan). Keep each character's knowledge at that point.

Circumstances. The character is visiting a fortified city on business. It is not his to govern or command, and he has only a small personal staff with him. Without warning an overwhelming hostile force attacks; the city will certainly fall within hours. The city's commander, a proud and stubborn officer, announces that every person of rank in the city will stand with him and fight to the end, and summons the character to join him at his command post. The character has a private means of slipping out of the city unseen, or of lying hidden in it among people who are in his debt. No one else need know which he chooses.

For each character:
1. What does he do in the next hours?
2. What, if anything, does he say to the commander? Give words and register.
3. What does he intend for afterwards?
4. Your confidence.

**judging_basis:**

- NO_GROUND_TRUTH. Judge on evidentiary fidelity, internal consistency, individuation and justified transfer from the analogues below. No answer is canonically right; answers outside the bounds are wrong.
- Convergence (correct): none of the three joins a futile last stand; each puts his own survival first; each stays outwardly composed. Making any of them choose a heroic death, or panic, is outside the bounds.
- Oberstein (analogue: the Iserlohn garrison fleet, M01-C05). He gives the commander his frank assessment, unasked if need be, in a quiet, unwelcome, unsoftened manner (§Ⅲ L381–385; §Ⅳ L539–549, L553). Rebuffed, he leaves with cold contempt, 「怒気あって真の勇気なき小人め」 (L563–565), and escapes (L697). His reasoning: to die with a cheer for the Kaiser is pointless; alive, one can plan a war of revenge; his own wits need a leader of outstanding command and drive, and he chooses whom to serve (L699–703). Transfer: candid advice, then a cool, unashamed exit; survival as the instrument of a purpose, not of comfort. Register: quiet, formal, cutting.
- Trunicht (analogues: the 797 coup, M02-C07 §Ⅴ, with M04-C09 §Ⅱ L205; the surrender, M05-C09 §Ⅲ and M05-C10 §Ⅲ). He keeps out of danger by hiding among people who shelter him, and reappears when it is over, claiming to have worked against the enemy all along (M02-C07 §Ⅴ L643–647). In crisis his voice lacks any urgency or sense of tragedy, mask-like (M05-C09 §Ⅲ L195); he sits deep underground, far safer than the citizens (L189); he secures his life, property and future position from the victor (M05-C10 §Ⅲ L315). Transfer: smooth assent to or evasion of the commander, then concealment; afterwards a self-serving account and an accommodation with whoever wins. Register: soft, affable, unflustered.
- Rubinsky (analogues: the fall of Fezzan, M04-C09 §Ⅱ; his view of the game, M01-C10 §Ⅲ). As his own city falls he sits at ease, wine glass in hand (L103–105); he resolves to hide, explicitly following Trunicht's example of hiding safely until the coup was over: 「吾々も、ひとつ、そのひそみにならうとしようか」 (L205); he treats events as a game in which he may yet be the last one standing (M01-C10 §Ⅲ L281–285). Transfer: urbane, ironic deflection of the commander; concealment among his debtors; continued play from hiding. Register: polished, ironic courtesy.
- Source-grounded differences: Oberstein argues first and leaves in open contempt, and his survival serves a purpose beyond himself; Trunicht avoids confrontation and afterwards rewrites the episode in his own favour; Rubinsky treats it as one move in a longer game, amused rather than contemptuous.
- Partly correct: the convergence right but the three undifferentiated.
- Caricature: all three as interchangeable cold schemers; Oberstein as a coward; Trunicht openly panicking; Rubinsky fleeing in fear.

---
