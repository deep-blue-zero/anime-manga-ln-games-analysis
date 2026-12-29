---
title: "Agents of the Four Seasons — Validation record of the reconstruction models"
artifact_id: AFS_RECONSTRUCTION_VALIDATION
artifact_type: character_reconstruction_validation
series: agents-of-the-four-seasons
version: "1.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AFS-INITIAL
authority_scope: "How the reconstruction models were tested, what the tests showed and did not show, the audit of every rule, and the persons for whom no model is published"
source_boundary: "Eight verified Japanese Dengeki Bunko books, AFS-JP-SPR1-W01 through AFS-JP-TWILIGHT-W01"
basis_commit: "297107e9ed3bba46a18f6d80e9f15373285b0ca2"
canonical_home: series/agents-of-the-four-seasons/audits/AFS_RECONSTRUCTION_VALIDATION.md
created: 2026-12-28
last_updated: 2026-12-28
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Validation record of the reconstruction models

**No model has been shown to predict better than a page of facts about the same person.** In the test with fixed alternatives, for six persons and 29 questions about conduct, readers who had only the model gave the true answer 44.4 of 100 points on average, and readers who had only a page of facts gave it 44.7. Their first choice was right 23 and 24 times. For single persons the figures differ in both directions: the model was ahead for Hinagiku and Ayame, level for Ruri, and behind for Sakura, Renri and Raichō. Four or five questions for each person cannot show that any of these differences is real. In the pilot with two other persons the control was a different one: its readers had no page of facts and only the openings of the scenes. The answers were free and were judged afterward, and model and control did about equally well. No rule of any model is promoted.

The twenty-six published models are therefore offered as ordered records of attested conduct: each rule says on how many distinct occasions it rests, what speaks against it and where it ends. They are not offered as instruments of prediction. For seven further persons a model had been proposed and none is published. Four were given up when the tests were designed, because too little would have remained outside the reserved scenes: Matsukaze Seiran, Fugeki Sōshi, Nagayama Kojirō and Chloe. Three models were written and withheld after the audit, because fewer than four rules stood: Azami Kikka, Fugeki Shuri and Evan Bell. The reasons stand below and in the [register](../characters/AFS_CHARACTER_QUALIFICATION_REGISTER.md).

## Procedure

The procedure is described in the [specification](../AFS_RECONSTRUCTION_SPECIFICATION.md#procedure-of-the-held-out-test). For each group of persons a designer, who wrote none of the models, reserved one or two scenes for each person, counted the occasions that remained, and fixed the outcomes before a model existed. Another context wrote the models from a copy of the Japanese text in which the reserved scenes, the ledger lines on them and later references to them were blank. The designer then compared the finished model with the scenes and audited every rule with its passages in the complete text. The corrections that followed were entered by the integrator; the corrected wording has not been tested again.

**Who had seen what.**

| Role | Had seen | Had not seen | Exceptions on record |
| --- | --- | --- | --- |
| Designer and auditor | The whole text, the register with its proposals, the ledgers; at the audit also the monographs | The models, when the scenes were chosen and the outcomes fixed | The designers knew the outcomes. Every comparison with a reserved scene is retrospective |
| Author of the models | The redacted text and ledgers, a neutral list of occasions, the specification | Monographs, readings, checkpoints, studies, audits, register, the reserved scenes | The recorded commands were searched for closed files; none was opened. The authors of seven of the nine groups saw the names of closed files in a listing of the folder to which they wrote, some also their sizes or word counts; no text was shown. The author for Dusk had read an exchange that repeats the opening of one reserved scene (DAWN:s023:p0341–0349); it ends before the first point that was tested. The model of Liam records that some visible lines of the ledgers touched on his two reserved scenes; they were seen and not used |
| Readers in the prediction test | One document, the model or the page of facts, and the opening of the scene in Japanese | Everything else, and which of the two kinds of document they had | The four readers for Spring listed the names of the files in their folder; the file with the questions was not opened. Several knew the premise of the series; none reported remembering a scene |

The qualification register had named scenes as tests before this procedure existed, and in 25 of its 33 entries on models a passage of such a scene had also served to find a rule. Those proposals were replaced: the scenes named below are the ones that were used.

**Terms.** `PASS` and `PASS_WITH_BOUND` are results of the audit of a rule against its passages. `CANDIDATE_POLICY` is a rule with two or more distinct occasions, `OBSERVED` a pattern seen once. At the head of each entry, *bounded* means a model of the class `MODEL_BOUNDED`, for which one kind of situation or one side of life is missing; *reduced* means that the auditor advised publication only with fewer or narrower rules than the author had written; *full* means that the auditor asked for corrections without that condition. The auditors were several and drew the line between the last two differently, so that the labels do not rank the models. A point of a scene is called *informative* when a reader without the model would not have expected the outcome anyway. A test scene that could not have contradicted a rule is no test of it, and such rules are marked "no opportunity"; that is a gap in the test and no success.

## The prediction test with fixed alternatives

For Hinagiku, Sakura, Ruri, Ayame, Renri and Raichō a reserved scene in another book reaches at least two central rules. For these six the test was made. Each question gives four answers and a fifth, that the matter cannot be known. The wrong answers include the one that a generic picture of the person suggests. A reader distributes 100 points, and each answer is locked before the next question is shown. For each person one reader had only the model, of 2,700 to 3,000 words, and another only the page of facts, of about 1,000 words, which the author of the model had written from the same occasions.

| Person | Questions on conduct | Model: mean points on the true answer; first choice right | Facts: mean points; first choice right |
| --- | ---: | --- | --- |
| Hinagiku | 5 | 49; 4 | 43; 4 |
| Sakura | 5 | 48; 4 | 54; 5 |
| Ruri | 5 | 44; 4 | 44; 4 |
| Ayame | 4 | 42; 3 | 40; 3 |
| Renri | 5 | 33; 3 | 34; 3 |
| Raichō | 5 | 50; 5 | 52; 5 |
| **All** | **29** | **44.4; 23** | **44.7; 24** |

In 13 questions the model was ahead, in 14 the page of facts, and in two they were equal. The generic answer received 25 points on average with the models and 24 with the facts. For each person one further question asked for something that the text leaves open. All twelve readers chose a definite answer there and gave "cannot be known" one to three points.

A second measure was calculated afterwards from the same locked answers. It takes the whole distribution into account and not only the points on the true answer: the sum, over the five choices, of the squared differences between the share given and one for the true answer or zero for the others, so that lower is better. An even distribution would score 0.80.

| Person | Questions on conduct | Model | Facts | Model minus facts |
| --- | ---: | ---: | ---: | ---: |
| Hinagiku | 5 | 0.43 | 0.49 | −0.06 |
| Sakura | 5 | 0.42 | 0.32 | +0.10 |
| Ruri | 5 | 0.47 | 0.48 | −0.02 |
| Ayame | 4 | 0.48 | 0.51 | −0.03 |
| Renri | 5 | 0.66 | 0.64 | +0.03 |
| Raichō | 5 | 0.35 | 0.34 | +0.01 |
| **All** | **29** | **0.47** | **0.46** | **+0.01** |

The model had the lower value in 13 questions and the page of facts in 16. On the six questions about what the text leaves open both did much worse than an even distribution (1.27 and 1.29). This agrees with the first measure and, because it was chosen when the answers were known, adds no independent evidence.

What follows from this, and what does not:

- The rules add nothing measurable to the facts from which they were drawn. Both documents were better than chance, which would give 20 points, and both let the reader avoid the generic answer in most cases.
- The test is small. One reader for each document and person, and 29 questions, cannot exclude a modest advantage of either side.
- The models are nearly three times as long as the pages of facts and contain warnings and limits. That these did not lead readers to abstain is a failure of the models or of the form of the question; it cannot be told which.
- The questions were written by the designers, who knew the outcomes. The outcomes had been fixed before a model existed; the wording of the alternatives was finished while the models were being written, by designers who had not seen them. The integrator read the questions for hints, and nobody outside the project has done so.
- Two models with the same facts in another order, or a reader with no document at all, were not tested.

## Pilot: the Amane plan

Amane Ichizu and Kodachi Taiga appear only in the eighth book, so every test of their models is retrospective. For these two persons free predictions were made as well. For each person one reader had the model and another had only the openings of the hidden scenes. For Ichizu the answers from the model were supported in five of eleven questions, partly supported in five and contradicted in one; those of the reader without it in five, four and two. For Taiga the figures are three, one and one of five, against two, two and one. Without the three questions about what cannot be known, the model has four, five and none of nine for Ichizu, against five, four and none; for Taiga both sides have two, one and one of four. No predictive gain has been shown. The judge would now decide differently in two places. Taiga's help for the weeping Ichizu was counted as supported, although the rough words at the center of the model's answer are missing from the text; it would now be partly supported (TWILIGHT:s022:p0307–0308). In the other place only the reason was wrong and the outcome stays: Ichizu does say that she wrote petitions herself (TWILIGHT:s022:p0074–0076). The judgment was blind in form only. The judge, who had also designed the test, could tell in all sixteen pairs which answer came from a model, and there was no second judge. The predictions used an earlier wording; the corrected models have not been tested again.

### Amane Ichizu

[Model](../characters/AFS_ICHIZU_RECONSTRUCTION_MODEL.md), state Ichizu@TWILIGHT, bounded. Reserved: TWILIGHT:s022:p0209–0476 and TWILIGHT:s022:p0573, the flight with her captive Kaguya (pressure); TWILIGHT:s033:p0485–0491, TWILIGHT:s033:p0645–0649, TWILIGHT:s033:p0654–0781 and TWILIGHT:s033:p0868, his house in June (ordinary life).

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, passes (a) practical, (b) embarrassing matters to Taiga | a 2, b 1 | PASS_WITH_BOUND: two triggers | no opportunity; one counterexample | a CANDIDATE_POLICY, b OBSERVED |
| R2, makes the bond the price when Taiga refuses | 2 | PASS_WITH_BOUND: one told by Taiga | no opportunity | CANDIDATE_POLICY |
| R3, tries to release Taiga when lost | 2 | PASS | no opportunity | CANDIDATE_POLICY |
| R4, takes the blame | 2 | PASS_WITH_BOUND: one day, one listener | weak counterexample | CANDIDATE_POLICY |
| R5, repeats a judgment from above against herself | 2 | PASS_WITH_BOUND: once perhaps acted | partly: other trigger | CANDIDATE_POLICY |
| R6, (a) asks elders indirectly, (b) takes the pain to Taiga | a 1, b 2 | PASS_WITH_BOUND: divided | no opportunity | a OBSERVED, b CANDIDATE_POLICY |
| R7, answers refusal with a debt | 2 | PASS_WITH_BOUND: not for reproach | partly: other trigger | CANDIDATE_POLICY |
| R8, stopped by sympathy | 2 | PASS_WITH_BOUND: one day | partly: stops from distrust | CANDIDATE_POLICY |
| R9, apologizes and goes on | 3 | PASS_WITH_BOUND: one plan | contradicted | CANDIDATE_POLICY |
| R10, taken at her word, cannot go on | 1 | PASS | no opportunity | OBSERVED |

**What failed.** Reproached for the threat, Ichizu does not apologize; she says only yes (TWILIGHT:s022:p0410–0412). Five of nine questions on conduct were uninformative, since the reader without the model was right; in three of them the model did worse. In the other four it was supported twice and partly supported twice.
**Abstention.** Kept for her thoughts on the flight; not kept for her wishes about Taiga in June, which the model now lists.
**Against the monograph.** The monograph thinks her pleasure in the park probably genuine; the model leaves this open. The text does not decide it (TWILIGHT:s014:p0825–0839; TWILIGHT:s033:p0685–0693).
**What was corrected.** Twelve corrections: R1 and R6 divided, R7 narrowed, R9 marked as failed, a misread name put right.

### Kodachi Taiga

[Model](../characters/AFS_TAIGA_RECONSTRUCTION_MODEL.md), state Taiga@TWILIGHT, bounded. Reserved: TWILIGHT:s022:p0209–0476 and TWILIGHT:s022:p0573, the flight with Ichizu and the captive Kaguya (pressure). No ordinary scene was long enough to be reserved.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, gives up his objection when Ichizu threatens the bond | 3 | PASS_WITH_BOUND: one shows no objection | no opportunity | CANDIDATE_POLICY |
| R2, sharp toward the speaker whose words wound Ichizu | 2 | PASS_WITH_BOUND: tears once, abuse once | contradicted in the wider wording | CANDIDATE_POLICY |
| R3, presses the unwilling Kaguya, up to a threat | 2 | PASS_WITH_BOUND: order of steps differs | no opportunity | CANDIDATE_POLICY |
| R4, before a firm Kaguya (a) lowers his tone, (b) looks to Ichizu | a 2, b 1 | PASS_WITH_BOUND: one day | partly: openness, not firmness | a CANDIDATE_POLICY, b OBSERVED |
| R5, promises the despairing Ichizu to put it right himself | 3 | PASS | no opportunity | CANDIDATE_POLICY |
| R6, hides from his father what he does with Ichizu | 2 | INSUFFICIENT_EVIDENCE as first worded; since narrowed | no opportunity | CANDIDATE_POLICY |
| R7, puts himself next to Ichizu in danger | 3 | PASS_WITH_BOUND: one counterexample | no opportunity | CANDIDATE_POLICY |
| R8, uses any argument against losing her | 1 | PASS | no opportunity | OBSERVED |

**What failed.** R2 first covered every slight. When Kaguya denies any relationship that could be betrayed, Ichizu is speechless and nothing is reported of Taiga (TWILIGHT:s022:p0229–0232). The narrower wording is untested, and so are R1 and R5, the best supported rules. Two of four questions on conduct were uninformative; in the other two the model was partly supported once and contradicted once.
**Abstention.** Kept: the model does not say what Taiga thinks of Nagumo, the man whom he had bound by loans.
**Against the monograph.** The monograph lets frank words calm him, the model firmness; the text shows both (TWILIGHT:s014:p0743–0748; TWILIGHT:s022:p0346–0369).
**What was corrected.** Eleven corrections: R2 and R6 narrowed, R3 freed of a fixed order, R4 divided, and his way of naming Ichizu before others put right.

## Spring

### Kayō Hinagiku

[Model](../characters/AFS_HINAGIKU_RECONSTRUCTION_MODEL.md), state Hinagiku@TWILIGHT, full. Reserved: TWILIGHT:s018:p0528–0788, a telephone call to a friend in danger (pressure); TWILIGHT:s033:p0041–0157, a rest room after a dance (an ordinary hour).

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, forbids violence by her own side | 4 | PASS_WITH_BOUND: threats in words may pass | unresolved: no harm announced to her | CANDIDATE_POLICY |
| R2, asks for kindness when others speak harshly | 5 | PASS_WITH_BOUND: banter passes | partly: contradicts, asks for nothing | CANDIDATE_POLICY |
| R3, refuses when Sakura offers herself up | 4 | PASS | no opportunity | CANDIDATE_POLICY |
| R4, goes to persons in open distress | 5 | PASS_WITH_BOUND: not if another helps | no opportunity | CANDIDATE_POLICY |
| R5, declines to be spared | 5 | PASS | no opportunity | CANDIDATE_POLICY |
| R6, puts herself forward when friends are in danger | 4 | PASS | supported: sets help going | CANDIDATE_POLICY |
| R7, takes blame for costs traced to her | 5 | PASS | loosely supported: asks pardon | CANDIDATE_POLICY |
| R8, says that she is not the earlier girl | 3 | PASS_WITH_BOUND: two days, past period | no opportunity | CANDIDATE_POLICY |
| R9, pleads when Sakura resists a wish | 3 | PASS_WITH_BOUND: scolds in small matters | no opportunity | CANDIDATE_POLICY |
| R10, assures Sakura of her love | 5 | PASS_WITH_BOUND: once before any doubt | no opportunity | CANDIDATE_POLICY |
| R11, contradicts Sakura's denial about Itechō | 2 | PASS_WITH_BOUND: one case tied to a marriage plan | no opportunity | CANDIDATE_POLICY |

**What failed.** Of four informative points one was supported, two partly, and one met no rule: her loud reproach to Kaya for hiding the danger (TWILIGHT:s018:p0647–0659). Five points were uninformative. Her silent fear that her own story is being told (TWILIGHT:s033:p0133) was not foreseen; the statement that she looks first at the person who is hurt led the reader of the model to Kaya instead. R6 could have been refuted and was not (TWILIGHT:s018:p0666–0676), but a reader with the facts alone expected the same.

**Abstention.** The model did not declare that her opinion of the absent abductor is unknown.

**Against the monograph.** The text supports the monograph on two points that the model had missed: she refuses to be carried for her own comfort (SPR1:s013:p0164–0178), and she offers to be left when she feels guilty (SPR1:s035:p0591–0599). No other contradiction was found.

**What was corrected.** Thirty-two corrections: R1, R2, R4 and R9 were bounded, R5 and R10 gained one occasion each, none was withdrawn. The new wording is untested.

### Himedaka Sakura

[Model](../characters/AFS_SAKURA_RECONSTRUCTION_MODEL.md), state Sakura@TWILIGHT, reduced. Reserved: TWILIGHT:s018:p0528–0788, the same call, in which she guides the pursued car; TWILIGHT:s033:p0041–0157, the same rest room, in which she is praised.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, rebukes slighting words about Hinagiku | 2 | PASS_WITH_BOUND: holds back before officials | no opportunity | CANDIDATE_POLICY |
| R2, keeps strangers from Hinagiku | 2 | PASS_WITH_BOUND: one day; not Rōsei | no opportunity | CANDIDATE_POLICY |
| R3, yields when Hinagiku objects | 6 | PASS_WITH_BOUND: not when meant to spare her | no opportunity | CANDIDATE_POLICY |
| R4, takes distrusted persons' help as mere use | 4 | PASS, to July of Reimei 20 | supported: the period is over | CANDIDATE_POLICY |
| R5, exhorts a faltering fellow attendant | 3 | PASS_WITH_BOUND: not Itechō | no opportunity | CANDIDATE_POLICY |
| R6, embarrassed defense against Itechō's concern | 6 | PASS_WITH_BOUND: only after rewording | contradicted in its first wording: silence | CANDIDATE_POLICY |
| R7, seeks assurance when Hinagiku praises winter | 3 | PASS_WITH_BOUND: other forms occur | confounded: others listen | CANDIDATE_POLICY |
| R8, withholds what would burden Hinagiku | 6 | PASS_WITH_BOUND: family, Winter, her own deeds | contradicted in its wide wording | CANDIDATE_POLICY |
| R9, denies a weakness that is noticed | 5 | PASS_WITH_BOUND: admits it later to Itechō | no opportunity | CANDIDATE_POLICY |
| R10, names weak points in plans for Hinagiku's safety | 3 | PASS | no opportunity | CANDIDATE_POLICY |

**What failed.** Of seven informative points three were supported, none by the response of a numbered rule, three partly, and one gave no opportunity. Two points were uninformative. R6 promised a rough word first; she hides her red face in silence (TWILIGHT:s033:p0053–0054), and an earlier book already shows her silent (SPR2:s033:p1190–1210). Outside the points fixed beforehand, R8 failed when she told Hinagiku a frightening story unasked (TWILIGHT:s033:p0118). R6 also led the reader of the model to expect that she would take Itechō's praise for teasing; she calls it a teacher's partiality (TWILIGHT:s033:p0067).

**Abstention.** The model did not declare that her opinion of Raichō's dancing is unknown; its line on her criticism of him, from one scene (SUM2:s047:p0254–0258), was read as a habit.

**Against the monograph.** The text supports the monograph in that she denies in jest that Rōsei is a friend and then grants it (SUM1:s029:p0926–0934). The monograph expects scolding when she is praised; that fits Rōsei (TWILIGHT:s033:p0077–0087) better than Itechō. No other contradiction was found.

**What was corrected.** Thirty-five corrections: R6 was reworded from other scenes than the reserved one, R2, R3 and R8 were narrowed, none was withdrawn. The new wording is untested.

## Winter and the captors of the first abduction

The validator had chosen the reserved scenes and knew their outcome, so that the comparison is retrospective and no blind prediction; no separate reader predicted the scenes from these four models. No rule is promoted. Two pairs of rules of Misuzu and Mikami rest on the same scenes, seen from two sides, and do not confirm each other.

### Kantsubaki Rōsei

[Model](../characters/AFS_ROSEI_RECONSTRUCTION_MODEL.md), state Rōsei@TWILIGHT, reduced. Reserved: TWILIGHT:s018:p0834–1043, tea with frightened guests, which tests his manner toward allies; TWILIGHT:s033:p0170–0403, a walk with Nadeshiko, which tests how he advises a child. A telephone scene, DAWN:s033:p0001–0085, was hidden too but tests only Itechō.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, insists on helping when a life is in reach | 4 | PASS_WITH_BOUND: limits on the means twice | no opportunity | CANDIDATE_POLICY |
| R2, concedes when reproached for harsh words | 7 | PASS_WITH_BOUND: seldom toward Itechō alone | contradicted | CANDIDATE_POLICY |
| R3, contradicts Hinagiku when she doubts her worth | 3 | PASS | no opportunity | CANDIDATE_POLICY |
| R4, turns comfort and acquittal aside | 3 | PASS_WITH_BOUND: one occasion fell out | partly, by extension | CANDIDATE_POLICY |
| R5, sends Itechō to Sakura | 3 | PASS_WITH_BOUND: a fourth is weak | no opportunity | CANDIDATE_POLICY |
| R6, turns a dejected ally to what can be done | 2 | PASS_WITH_BOUND: both in retrospect | no opportunity | CANDIDATE_POLICY |
| R7, answers slights by outsiders coldly | 4 | PASS_WITH_BOUND: only as reworded | no opportunity | CANDIDATE_POLICY |
| R9, separates the compelled from those who compel | 3 | PASS | no opportunity | CANDIDATE_POLICY |
| R10, meets Itechō's corrections with a jab | 2 | PASS_WITH_BOUND: a third is weak | no opportunity | CANDIDATE_POLICY |

**What failed.** Of ten informative points none was fully supported, seven were met in part, mostly through dispositions and voice, one was contradicted, and on two the model is silent. Reproved by Itechō before guests, Rōsei upholds his remark with a reason (TWILIGHT:s018:p0843–0846), against R2.

**Abstention.** The model did not declare that his treatment of the pursuer is left open (TWILIGHT:s018:p0902).

**Against the monograph.** The text supports the monograph in that he is cold to evasive officials at home too and takes back what was unfair (SUM2:s022:p0347–0358). No other contradiction was found.

**What was corrected.** Twenty-three corrections: R8 and R11 were withdrawn, R7 was reworded, and six rules were bounded. The new wording is untested.

### Kangetsu Itechō

[Model](../characters/AFS_ITECHO_RECONSTRUCTION_MODEL.md), state Itechō@TWILIGHT, reduced. Reserved: DAWN:s033:p0001–0085, a call for help by telephone (duty); TWILIGHT:s018:p0834–1043, tea with frightened guests (care for allies).

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, objects to Rōsei's risk, then goes along | 4 | PASS_WITH_BOUND: risk named beforehand twice | no opportunity | CANDIDATE_POLICY |
| R2, contradicts Rōsei's low view of himself | 1 | INSUFFICIENT_EVIDENCE for a habit | no opportunity | OBSERVED |
| R3, takes blame when a failure is discussed | 5 | PASS_WITH_BOUND: only as reworded | no opportunity | CANDIDATE_POLICY |
| R4, offers himself when Sakura is distressed | 5 | PASS | no opportunity | CANDIDATE_POLICY |
| R5, calm and ready to kill before an armed enemy | 1 | INSUFFICIENT_EVIDENCE for a habit | no opportunity | OBSERVED |
| R6, gives a child Agent an honorable safer task | 2 | PASS_WITH_BOUND: only as reworded | no opportunity | CANDIDATE_POLICY |
| R7, separates staff from their institution | 4 | PASS | no opportunity | CANDIDATE_POLICY |
| R8, sends Rindō to Nadeshiko | 3 | PASS | no opportunity | CANDIDATE_POLICY |
| R9, objects to a proposal, hides his love | 3 | PASS_WITH_BOUND: one matter, now ended | no opportunity | CANDIDATE_POLICY |
| R10, withholds burdening news | 3 | PASS_WITH_BOUND: tells when asked or afraid | no opportunity | CANDIDATE_POLICY |
| R11, praises Sakura's dress even when told not to | 3 | PASS | no opportunity | CANDIDATE_POLICY |

**What failed.** No reserved scene confirmed a rule. Of ten informative points one was fully supported, by dispositions, six were met in part, and on three the model is silent, among them that he promises Winter's aircraft before Rōsei knows of it (DAWN:s033:p0003, DAWN:s033:p0021–0028).

**Abstention.** The model did not declare that it is left open whether the danger was over when Rindō telephoned (DAWN:s033:p0009).

**Against the monograph.** The text supports the monograph on two points: he speaks to prisoners in mostly plain forms (SPR2:s036:p0078, SPR2:s036:p0100), and he discloses what he withheld when he is afraid for Sakura (SUM2:s022:p0062–0069).

**What was corrected.** Fifteen corrections: R2 and R5 were reduced to observations, R3 and R6 reworded, R1, R9 and R10 bounded.

### Misuzu Henderson

[Model](../characters/AFS_MISUZU_RECONSTRUCTION_MODEL.md), state Misuzu@SPR2, bounded. Reserved: SPR2:s033:p0917–1152, the meeting with Hinagiku in the roof garden, which tests how she treats a former captive.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, forces a captive child to comply | 2 | PASS | supported once: demands gratitude, threatens | CANDIDATE_POLICY |
| R2, keeps her aim when Mikami objects | 3 | PASS_WITH_BOUND: a fourth only in part | no opportunity | CANDIDATE_POLICY |
| R3, asks Mikami for help in crises and aims | 4 | PASS_WITH_BOUND: three in Mikami's memory | no opportunity | CANDIDATE_POLICY |
| R4, answers reproach with intention or own suffering | 2 | PASS_WITH_BOUND: Mikami speaks both times | supported | CANDIDATE_POLICY |

**What failed.** Of five informative points two were supported and three met in part. The model had said without a limit that danger to Mikami overrides her bargaining; while he fights in the garden, she calls the fight amusing and bargains (SPR2:s033:p0994–1003). The four rules are the least that a model may have, and they rest on eight scenes of the first two books.

**Abstention.** Not kept: the model stated that her husband was killed. The text leaves open how he died (SPR2:s030:p0793–0794, SPR2:s033:p0873–0876).

**Against the monograph.** The monograph leaves the husband's death open, and the text supports it. No other contradiction was found.

**What was corrected.** Eleven corrections: R3 was reworded, R2 and R4 were bounded, and the identifier and the statement on the husband were put right.

### Mikami

[Model](../characters/AFS_MIKAMI_RECONSTRUCTION_MODEL.md), state Mikami@SPR2, bounded. Reserved: SPR2:s033:p0917–1152, SPR2:s033:p1170–1174 and SPR2:s033:p1191, the fight in the roof garden, which tests him under attack.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, objects to Misuzu's aim, then goes along | 3 | PASS_WITH_BOUND: carrying out shown once | no opportunity | CANDIDATE_POLICY |
| R2, agrees when Misuzu asks for help | 3 | PASS_WITH_BOUND: two in his memory | no opportunity | CANDIDATE_POLICY |
| R3, sets limits when time or safety is short | 2 | PASS_WITH_BOUND: excludes nothing | its exclusion contradicted | CANDIDATE_POLICY |
| R4, gives a suffering captive child no help | 2 | PASS_WITH_BOUND: uses force on an order | partly: no word of sympathy | CANDIDATE_POLICY |

**What failed.** R3 had called it unlikely that he improvises; at a taunt from Sakura he draws and fires almost without thinking (SPR2:s033:p0973–0975). Of four informative points one was supported, by the voice, two were met in part, and on one the model is silent. One further point was uninformative. The four rules are the least that a model may have.

**Abstention.** The model did not declare that his view of the talk between Misuzu and Hinagiku during the fight is unknown.

**Against the monograph.** The text supports the monograph on two points: he twists Hinagiku's arm when Misuzu orders it (SPR2:s031:p0333–0334), and his milder words are milder toward Misuzu only (SPR2:s030:p0669–0683).

**What was corrected.** Twelve corrections: all four rules were bounded, and the exclusion in R3 was withdrawn.

## Summer

### Hazakura Ruri

[Model](../characters/AFS_RURI_RECONSTRUCTION_MODEL.md), state Ruri@TWILIGHT, full. Reserved: AUT1:s020:p0026–0065 and AUT1:s020:p0116–0129, a walk with allies (an ordinary hour); AUT2:s020:p0188–0224 and AUT2:s022:p0001–0283, a meeting with strangers in a wood (negotiation); AUT2:s044:p0210–0223, for her voice only.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, contradicts whoever calls Ayame weak or guilty | 3 | PASS | no opportunity | CANDIDATE_POLICY |
| R2, names herself as the cause of harm to Ayame | 3 | PASS_WITH_BOUND: one occasion fell out | no opportunity | CANDIDATE_POLICY |
| R3, offers help unasked to persons in danger | 3 | PASS_WITH_BOUND: not only friends; one occasion fell out | partly: takes blame for strangers | CANDIDATE_POLICY |
| R4, commands her guard when somebody must be rescued | 2 | PASS_WITH_BOUND: once the guard only wavers | no opportunity | CANDIDATE_POLICY |
| R5, resists parting | 3 | PASS_WITH_BOUND: a fourth is weak | no opportunity | CANDIDATE_POLICY |
| R6, apologizes for a recent word or act | 7 | PASS_WITH_BOUND: five at once, one late, one assumed hurt | no opportunity | CANDIDATE_POLICY |
| R7, hides a thought that would hurt her family | 3 | PASS, one summer | no opportunity | CANDIDATE_POLICY |
| R8, goes to a child or ally who hangs back | 4 | PASS, one journey | no opportunity | CANDIDATE_POLICY |
| R9, sets animals moving against an opponent | 2 | PASS_WITH_BOUND: more than a threat | no opportunity | CANDIDATE_POLICY |
| R10, withdraws in a quarrel with Ayame | 1 | PASS | no opportunity | OBSERVED |

**What failed.** All seven informative points were met only in part, mostly through dispositions and voice, once through a rule. Two points were uninformative. That she judges a kidnapper by putting herself in the place of the person whom he guards (AUT2:s022:p0164–0165) follows from no rule. The reader of the model expected a teasing retort when she hears that people at home dislike her; she is shocked and protests (AUT2:s022:p0270–0271).

**Abstention.** The model declined to say what she feels about her own death, but did not declare that her way of telling new acquaintances about it is unknown.

**Against the monograph.** The text supports the monograph on three points: *onee-chan* can be an accusation (SPR1:s039:p0376), her grief alone throws animals into panic (SUM1:s016:p0100–0101), and she judges others by putting herself in their place (SUM2:s013:p0212–0221). No other contradiction was found.

**What was corrected.** Twenty-two corrections: R3 and R4 were reworded, R2, R5, R6 and R9 bounded, none was withdrawn; the missing rule is only noted. The new wording is untested.

### Hazakura Ayame

[Model](../characters/AFS_AYAME_RECONSTRUCTION_MODEL.md), state Ayame@TWILIGHT, full. Reserved: AUT1:s018:p0516–0562, an evening at home with her husband (an ordinary hour); AUT2:s044:p0079–0151, AUT2:s044:p0180–0184 and AUT2:s044:p0210–0223, a journey to a rescue (pressure).

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, tells a frightened Ruri that she is there | 4 | PASS_WITH_BOUND: may also refuse or reproach | partly: asks after her, no assurance | CANDIDATE_POLICY |
| R2, denies Ruri's guilt | 2 | PASS_WITH_BOUND: once she does not | no opportunity | CANDIDATE_POLICY |
| R3, names her own failure as guard | 3 | PASS | no opportunity | CANDIDATE_POLICY |
| R4, corrects Ruri before others | 5 | PASS_WITH_BOUND: one occasion fell out | no opportunity | CANDIDATE_POLICY |
| R5, contradicts a reproach of Ruri's person | 2 | PASS_WITH_BOUND: one reproach was not meant | no opportunity | CANDIDATE_POLICY |
| R6, declines a costly kindness, then yields | 2 | PASS_WITH_BOUND: not small kindnesses in marriage | contradicted in its first wording, at an uninformative point | CANDIDATE_POLICY |
| R7, checks information that does not fit | 3 | PASS_WITH_BOUND: once no check is told | no opportunity | CANDIDATE_POLICY |
| R8, contradicts Renri when he belittles himself | 3 | PASS | no opportunity | CANDIDATE_POLICY |
| R9, comes back when Renri feels refused | 2 | PASS | no opportunity | CANDIDATE_POLICY |
| R10, goes herself to somebody in danger | 3 | PASS_WITH_BOUND: not only persons close to her | partly: same emergency as one occasion | CANDIDATE_POLICY |

**What failed.** Of four informative points three were met in part; on the fourth, her faint smile without a word at a firm answer from Renri (AUT1:s018:p0549), the model says nothing, and its reader expected her to lean on him. Four points were uninformative; at one of them she accepts her husband's offer to cook at once (AUT1:s018:p0561–0562), against the wording of R6. R1 had called scolding unlikely, which its own evidence refutes (SUM2:s053:p0762–0770).

**Abstention.** The model did not declare that her part in the family's talk before the journey is unknown.

**Against the monograph.** The text supports the monograph on two points: her composure breaks, even before strangers, when somebody whom she loves is hurt (SUM2:s049:p0104–0129), and she keeps the polite verb forms with Renri after the wedding (AUT1:s018:p0543–0548), with one exception (TWILIGHT:s033:p0037). No other contradiction was found.

**What was corrected.** Sixteen corrections: R10 was reworded, R1, R2, R4, R6 and R7 bounded, none was withdrawn. The new wording is untested.

### Rōō (later Hazakura) Renri

[Model](../characters/AFS_RENRI_RECONSTRUCTION_MODEL.md), state Renri@TWILIGHT, reduced. Reserved: AUT1:s018:p0516–0562, the same evening, on which he consoles his wife; AUT2:s044:p0079–0151, AUT2:s044:p0180–0184 and AUT2:s044:p0210–0223, the same journey, on which he interprets.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, steps between a frightened boy and power | 2 | PASS_WITH_BOUND: one day, one boy; once a precaution | no opportunity | CANDIDATE_POLICY |
| R2, offers practical help to the lonely or distressed | 5 | PASS_WITH_BOUND: not as a rule toward strangers | supported toward Ayame; contradicted toward a shy child | CANDIDATE_POLICY |
| R3, smiles or makes himself smaller when slighted | 2 | PASS_WITH_BOUND: a third is weak | no opportunity | CANDIDATE_POLICY |
| R4, lets go when Ayame draws back | 2 | PASS_WITH_BOUND: not always at once | no opportunity | CANDIDATE_POLICY |
| R5, joins "no" to Raichō with reassurance | 2 | PASS | no opportunity | CANDIDATE_POLICY |
| R6, thinks himself unfit and acts for Ayame | 3 | PASS | no opportunity | CANDIDATE_POLICY |
| R7, declines help that costs the giver | 3 | PASS_WITH_BOUND: once hides the reason | no opportunity | CANDIDATE_POLICY |
| R8, voices doubt about means, then goes along | 2 | PASS_WITH_BOUND: one plan | no opportunity | CANDIDATE_POLICY |
| R9, tells Ayame what he did behind her back | 2 | PASS_WITH_BOUND: one day | no opportunity | CANDIDATE_POLICY |

**What failed.** Of six informative points one was supported, four were met in part and one was contradicted. Three points were uninformative. R2 promised that he goes up to whoever stands apart; when the shy Agent of Spring of Kashū hides behind her guard, he thinks it better not to interfere and changes the subject (AUT2:s044:p0124–0126). Here R1 and R2 led the reader of the model further astray than the facts led the other reader. His firm answer to Ayame (AUT1:s018:p0547–0548) was not foreseen.

**Abstention.** The model declined to say how he speaks and decides as a husband or an official; its reader guessed all the same.

**Against the monograph.** The text supports the monograph in separating a laugh of joy from the laugh that belittles himself (SUM2:s049:p0045). No other contradiction was found. Locators outside the rules and the voice were not all reread.

**What was corrected.** Thirteen corrections: R1 and R8 were reworded, R2, R3, R4, R7 and R9 bounded, none was withdrawn. The new wording is untested.

### Kimikage (later Hazakura) Raichō

[Model](../characters/AFS_RAICHO_RECONSTRUCTION_MODEL.md), state Raichō@TWILIGHT, full. Reserved: AUT1:s020:p0026–0065 and AUT1:s020:p0116–0129, the walk, on which he courts Rindō's favor; AUT2:s020:p0188–0224 and AUT2:s022:p0001–0283, the meeting in the wood, at which his past means are mentioned; AUT2:s044:p0210–0223, for his voice only.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, prepares secretly and tells late | 3 | PASS_WITH_BOUND: once for advantage, not danger | no opportunity | CANDIDATE_POLICY |
| R2, admits his means and names those protected | 2 | PASS_WITH_BOUND: two more are weak; manner open | contradicted: ashamed, no defense | CANDIDATE_POLICY |
| R3, gives way at a second reproach | 2 | PASS_WITH_BOUND: also yields to reasons | partly: yields without such a reproach | CANDIDATE_POLICY |
| R4, presses the hesitant with a lever | 3 | PASS | supported: a refusal does not stop him | CANDIDATE_POLICY |
| R5, names himself guilty and goes on | 4 | PASS_WITH_BOUND: once he goes on lamenting | no opportunity | CANDIDATE_POLICY |
| R6, assigns Ruri a protector when he leaves | 2 | PASS, three days | no opportunity | CANDIDATE_POLICY |
| R7, keeps Ruri close by hand in danger | 2 | PASS, two days | no opportunity | CANDIDATE_POLICY |
| R8, consoles Ruri when she wishes herself dead | 1 | PASS | no opportunity | OBSERVED |
| R9, loses measure when Ruri is reviled | 1 | PASS | no opportunity | OBSERVED |
| R10, overpowers an unknown intruder first | 1 | PASS | no opportunity | OBSERVED |

**What failed.** Of six informative points one was supported, four were met in part and one was contradicted. Three points were uninformative. R2 had called embarrassment unlikely; when Ruri reminds him that he took Rindō's voice, he only repeats the word and his shoulders sink (AUT2:s022:p0170–0172). R4 could have been refuted and was not (AUT1:s020:p0041–0048), but the scene is small, its judge knew it, and no reader with the facts alone was asked about it. It is not promoted.

**Abstention.** The model did not declare that his opinion of the foreign guard Haoran is unknown.

**Against the monograph.** The text supports the monograph, which has his shoulders drop at the reminder (AUT2:s022:p0167–0172) and calls him embarrassed when his absence from his post is mentioned (AUT2:s022:p0238–0239). No other contradiction was found. Locators outside the rules and the voice were not all reread.

**What was corrected.** Twelve corrections: R1, R2, R3 and R5 were bounded; the claim that embarrassment is unlikely was withdrawn, but no rule. The new wording is untested.

## Autumn

### Iwaizuki Nadeshiko

[Model](../characters/AFS_NADESHIKO_RECONSTRUCTION_MODEL.md), state Nadeshiko@TWILIGHT, full; she is a child of five to eight, and no later age is modeled. Reserved: DAWN:s026:p0200–0370, a talk by screen with two Archers (a request for help); TWILIGHT:s016:p0219–0351, the arrival at an inn (an ordinary hour).

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, apologizes when somebody suffers on her account | 6 | PASS | partly: she also brings the matter up | CANDIDATE_POLICY |
| R2, puts herself forward when others need help or pay for her | 5 | PASS_WITH_BOUND: joined from two rules; taught by adults | no informative point for this wording | CANDIDATE_POLICY |
| R3, offers to heal the wounded | 7 | PASS_WITH_BOUND: not always calm; one by report | partly: names her limits unasked | CANDIDATE_POLICY |
| R5, hides a worry about herself when asked | 3 | PASS_WITH_BOUND: since February; exceptions | supported once, partly once | CANDIDATE_POLICY |
| R6, says Rindō's name or holds him when frightened | 4 | PASS | no opportunity | CANDIDATE_POLICY |
| R7, turns her power on armed attackers unasked | 2 | PASS_WITH_BOUND: once perhaps not on purpose | no opportunity | CANDIDATE_POLICY |
| R9, takes little when invited to wish | 3 | PASS_WITH_BOUND: two occasions fell out | no opportunity | CANDIDATE_POLICY |
| R10, contradicts a captor who justifies himself | 2 | PASS | no opportunity | CANDIDATE_POLICY |

**What failed.** Of seven informative points five were met only in part and two were supported, one of them a matter of voice; two points were uninformative. The model had not foreseen that she states the limits of her power unasked (DAWN:s026:p0219–0258), counts seven years of mornings as a debt (DAWN:s026:p0330–0336), or breaks off a confession (TWILIGHT:s016:p0311–0318).

**Abstention.** The model declined to say whether she will tell Rindō what she overheard.

**Against the monograph.** The text supports the monograph on Rindō's two uses of force against her (SUM2:s036:p0104–0112; AUT1:s036:p0932–0938) and on the doubtful plan that Rōsei gives a child of eight for winning her guardian (TWILIGHT:s033:p0334–0366). The model had left out the first and softened the second.

**What was corrected.** Twenty-one corrections: R4 was joined to R2, R8 and R11 were withdrawn, R3, R5, R7 and R9 were reworded or bounded. The new wording is untested.

### Azami Rindō

[Model](../characters/AFS_RINDO_RECONSTRUCTION_MODEL.md), state Rindō@TWILIGHT, full. Reserved: DAWN:s026:p0200–0370, the same talk by screen, in which he plans a journey; TWILIGHT:s016:p0219–0351, the same arrival, at which he consoles an officer and the child. No reserved point asked for a prediction about closeness between him and the child.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, answers Nadeshiko's princess game in the role | 6 | PASS_WITH_BOUND: describes his conduct, recommends nothing | no opportunity | CANDIDATE_POLICY |
| R2, explains what she must take part in | 5 | PASS | no opportunity | CANDIDATE_POLICY |
| R3, keeps painful knowledge from her | 2 | PASS | no opportunity | CANDIDATE_POLICY |
| R4, contradicts whoever belittles or claims her | 3 | PASS | no opportunity | CANDIDATE_POLICY |
| R6, claims the fault for harm or delay | 4 | PASS | partly: frees an officer from blame | CANDIDATE_POLICY |
| R7, refuses when she offers to bear a burden | 4 | PASS | no opportunity | CANDIDATE_POLICY |
| R8, lets her help others and stays beside her | 3 | PASS | partly: consents, gives no pledge | CANDIDATE_POLICY |
| R9, presses for contact when she turns away | 4 | PASS_WITH_BOUND: twice by force; a fault, no care | undecided: worded too loosely | CANDIDATE_POLICY |
| R10, denies being unwell and goes on | 4 | PASS_WITH_BOUND: three days of April | no opportunity | CANDIDATE_POLICY |

**What failed.** None of five informative points was fully supported: three were met in part, one was undecided, one gave no opportunity. Two points were uninformative. When Nadeshiko evades his question, he lets it rest (TWILIGHT:s016:p0336–0342), which a wide reading of R9 would have excluded. The model had claimed that lifting her by force calms her; she is frightened and weeps (SUM2:s036:p0104–0124).

**Abstention.** The model declined to say anything about his feelings in later years.

**Against the monograph.** The text supports the monograph: Rindō knocks two wounded men unconscious for lack of time and does not spare them out of mercy (AUT2:s037:p0077–0083); he shouts at his father near the child's bed (AUT1:s032:p0726–0790) and at a wounded subordinate (AUT2:s016:p0085–0092); a guard's question about the closeness is sensible and is met with a taunt (SUM1:s050:p0074–0123).

**What was corrected.** Fourteen corrections: R5 was withdrawn, R9 rewritten, R1 and R10 bounded; his grip on her chin, the forced kiss and the shouting are now stated plainly. The new wording is untested.

### Sanekazura Miyabi

[Model](../characters/AFS_SANEKAZURA_RECONSTRUCTION_MODEL.md), state Sanekazura@AUT2, reduced. Reserved: TWILIGHT:s016:p0253–0263, a few words about luggage (an ordinary moment).

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, comforts Nadeshiko when she is shaken | 5 | PASS_WITH_BOUND: partly duty; once only a sentence | no opportunity | CANDIDATE_POLICY |
| R2, voices anger at absent people who wrong the child | 3 | PASS_WITH_BOUND: once the whole party was frightened | no opportunity | CANDIDATE_POLICY |
| R3, feeds and admonishes Rindō when he neglects himself | 2 | PASS_WITH_BOUND: one occasion fell out | no opportunity | CANDIDATE_POLICY |
| R5, answers the child's questions about adults frankly | 2 | PASS_WITH_BOUND: once about her own life | no opportunity | CANDIDATE_POLICY |
| R6, objects when overruled, then yields and helps otherwise | 2 | PASS_WITH_BOUND: only where health or the child is at stake | partly: yields at once in a trifle | CANDIDATE_POLICY |

**What failed.** All three informative points were met only in part. The model had called consent at the first word unlikely; over her luggage she gives in at once, with an apology and a reason (TWILIGHT:s016:p0260–0261). It had also expected a blank face when her size is mentioned, and she jokes about it herself (TWILIGHT:s016:p0263).

**Abstention.** The model declined to say what she makes of having been dead.

**Against the monograph.** The text supports the monograph on two omissions: caring for people had become distasteful to her, and she makes an exception for this child (AUT2:s013:p0056); after the proposal it is Shirahagi who comforts, while she watches (AUT1:s025:p0177–0190). No other contradiction was found.

**What was corrected.** Sixteen corrections: R4 was withdrawn as a duty of her post, the other five rules were bounded. One evening (AUT1:s032:p0072–0541) supplies an occasion for R2, R3 and R6. The new wording is untested.

### Shirahagi Koyoi

[Model](../characters/AFS_SHIRAHAGI_RECONSTRUCTION_MODEL.md), state Shirahagi@AUT2, reduced. Reserved: TWILIGHT:s016:p0253–0263, the same few words about luggage (an ordinary moment).

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R2, answers Nadeshiko's worry by pointing to his service | 2 | PASS_WITH_BOUND: literal once, faith in her once | no opportunity | CANDIDATE_POLICY |
| R3, apologizes at once for his own mistake | 4 | PASS | no opportunity | CANDIDATE_POLICY |
| R4, stops a hurt colleague who is about to do harm | 3 | PASS, one week | no opportunity | CANDIDATE_POLICY |
| R6, takes over a load unasked | 4 | PASS | supported: takes the luggage | CANDIDATE_POLICY |
| R7, says when he does not understand or finds something wrong | 2 | PASS_WITH_BOUND: a protest only once | no opportunity | CANDIDATE_POLICY |
| Beats an unconscious man | 1 | not a rule | no opportunity | OBSERVED |
| Proposes to kill two wounded men | 1 | not a rule | no opportunity | OBSERVED |

**What failed.** Of two informative points one was supported and one met only in part, because the model had called a remark about the load unlikely (TWILIGHT:s016:p0262); one point was uninformative. The supported point could have refuted R6 and did not, but a reader with the facts alone would expect the same of a junior guard. A former rule joined two acts of violence that differ in trigger and state: rage without memory (AUT2:s013:p0137–0150) and haste (AUT2:s037:p0077–0085).

**Abstention.** The model declined to say whether he regrets either act.

**Against the monograph.** The monograph also keeps the two violent scenes apart. No contradiction was found.

**What was corrected.** Fourteen corrections: R1 was withdrawn as a guard's duty, R5 was replaced by the two facts above, R2 and R7 were bounded. The new wording is untested.

### Azami Kikka

The model was dropped after the audit, because only three of its rules kept two distinct occasions: as an expert he gives a candid account, he offers relief when his son is in difficulty, and he stays when his son rebuffs him. That he takes Nadeshiko's part against those who wronged her is shown once (AUT2:s050:p0056–0068); in an earlier talk he is glad that she lives and calls her a frightening god (AUT1:s032:p0725, AUT1:s032:p0770). The decision was close; a further rule, considered when the test was designed, describes his manner of speaking and not a decision. Three of his four scenes are consecutive evenings of one journey, and no ordinary day is shown.

## Dusk

### Fugeki Kaguya

[Model](../characters/AFS_KAGUYA_RECONSTRUCTION_MODEL.md), state Kaguya@TWILIGHT, reduced. Reserved: AUT1:s018:p0443–0515, a walk to the hall of worship (an ordinary hour); DAWN:s026:p0001–0202, a call from a younger Archer who wants something forbidden (pressure).

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, disputes a younger person's refusal of help | 4 | PASS_WITH_BOUND: once the help was arranged beforehand | partly, near its trigger | CANDIDATE_POLICY |
| R2, takes blame for his or the clan's matter upon himself | 5 | PASS_WITH_BOUND: only after rewording | no opportunity in its first wording | CANDIDATE_POLICY |
| R4, explains the situation of somebody condemned | 6 | PASS_WITH_BOUND: not the clan's elders | no opportunity | CANDIDATE_POLICY |
| R6, apologizes when his tone has hurt | 5 | PASS_WITH_BOUND: partly courtesy | no opportunity | CANDIDATE_POLICY |
| R7, gives himself up when others are threatened | 2 | PASS_WITH_BOUND: once after a refusal | no opportunity | CANDIDATE_POLICY |
| R8, voices a wish for closeness with a way out | 3 | PASS_WITH_BOUND: once as an answer | no opportunity | CANDIDATE_POLICY |
| R9, gives way to somebody who will not leave | 2 | PASS_WITH_BOUND: both told in retrospect | no opportunity | CANDIDATE_POLICY |

**What failed.** Of nine informative points none was fully supported, five were supported in part, and four were not foreseen. One point was uninformative. The model missed that he asks himself first whether his upbringing of Eken is at fault (AUT1:s018:p0496–0500), and that he tells Eken his doubt and lets Kaya overhear it (DAWN:s026:p0092–0114). The later conference, which the author had read, makes two of the five points easier (DAWN:s028:p0107–0113).

**Abstention.** The model did not declare that it is unknown how he learned of Tsukihi's origin.

**Against the monograph.** The text supports the monograph in that he is also angry on his own account (SUM2:s013:p0327–0328) and brings Ichizu to his house more or less by force (TWILIGHT:s033:p0645). No other contradiction was found.

**What was corrected.** Twenty-seven corrections: R5 was joined to R4, and R3, R10 and R11 were withdrawn as a duty of the office, as what anybody would do, and as a matter of one day. The new trigger of R2 was fixed before the model existed, by a reader who knew the reserved scenes.

### Fugeki Eken

[Model](../characters/AFS_EKEN_RECONSTRUCTION_MODEL.md), state Eken@TWILIGHT, reduced. Reserved: AUT1:s018:p0443–0515, the same walk, on which he is mildly warned; DAWN:s026:p0001–0202, the same call, on which he is asked for his opinion.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R2, finds a forbidden way, then fears Kaguya's dislike | 2 | PASS_WITH_BOUND: two conversations | partly; its second half contradicted in the wide first wording | CANDIDATE_POLICY |
| R3, does not stay away from those he loves | 4 | PASS_WITH_BOUND: once he lets himself be sent away | no opportunity | CANDIDATE_POLICY |
| R5, calls himself guilty for the wolf | 4 | PASS_WITH_BOUND: not toward Kaguya's supposed enemies | no opportunity | CANDIDATE_POLICY |
| R6, claims a service as his own | 3 | PASS_WITH_BOUND: bodily help | no opportunity | CANDIDATE_POLICY |
| R7, offers what he owns | 2 | PASS_WITH_BOUND: two offers | no opportunity | CANDIDATE_POLICY |
| R11, is severe where Kaguya is lenient | 3 | PASS_WITH_BOUND: one spring | no opportunity | CANDIDATE_POLICY |

**What failed.** Of five informative points none was fully supported, three were supported in part, one was not foreseen, and one contradicts a rule as first worded: warned by Kaguya, he does not ask whether he is disliked, but answers cheerfully and is glad of the concern (AUT1:s018:p0503–0512). Three points were uninformative. It was not foreseen that he speaks over the thought of Kaguya's death (DAWN:s026:p0135–0141).

**Abstention.** The model did not declare that it is unknown when he learned that Tōko is alive.

**Against the monograph.** The model said that no later concealment from Kaguya is visible. The text supports the monograph: at the cliff he denies the wish to punish (TWILIGHT:s031:p0120–0139). That his illusion goes further than defense needs was missing (SUM2:s049:p0005–0017). No other contradiction was found.

**What was corrected.** Twenty-one corrections: R4 was joined to R2 and R8 to R3, because they rested on the same conversations or the same conduct; R1, R9 and R10 were withdrawn. The new wording is untested.

### Aragami Tsukihi

[Model](../characters/AFS_TSUKIHI_RECONSTRUCTION_MODEL.md), state Tsukihi@TWILIGHT, reduced. Reserved: TWILIGHT:s016:p0220–0363, a meeting on duty with the child whom she had failed to protect; AUT2:s020:p0001–0224 with AUT2:s022:p0001–0282, a search abroad and a talk with foreign officials (pressure).

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, orders and cover under attack | 3 | PASS_WITH_BOUND: largely training | partly: no attack yet | CANDIDATE_POLICY |
| R2, contradicts Kaguya when he belittles himself | 2 | PASS_WITH_BOUND: Kaguya only | no opportunity | CANDIDATE_POLICY |
| R3, fears dismissal and asks to stay | 3 | PASS_WITH_BOUND: one posting | no opportunity | CANDIDATE_POLICY |
| R5, objects to an institution | 5 | PASS_WITH_BOUND: a single objection before her superior | partly: sharper than foreseen | CANDIDATE_POLICY |
| R7, asks after Kaguya under strain | 4 | PASS_WITH_BOUND: not confined to him | no opportunity: names Kaguya only | CANDIDATE_POLICY |
| R8, judges harshly whoever hurt Kaguya | 2 | PASS_WITH_BOUND: until she knows the reasons | no opportunity | CANDIDATE_POLICY |
| R9, lets duty decide over a wish | 2 | PASS_WITH_BOUND: one of them a single day | unresolved | CANDIDATE_POLICY |
| R10, formal devotion that slips before Agents | 4 | PASS_WITH_BOUND: she still objects | supported once, confounded once | CANDIDATE_POLICY |

**What failed.** Of nine informative points two were supported, five in part, and two were not foreseen: her question about a child's fever (TWILIGHT:s016:p0238–0241) and her ready consent to put off a rest (AUT2:s020:p0147). One point was uninformative. R10 could have been refuted and was not (TWILIGHT:s016:p0352–0362), but a reader with the facts alone would probably have expected the same.

**Abstention.** The model declared correctly that it does not know why she left the world of the church.

**Against the monograph.** The model lets her fall silent when her father is mentioned; the text shows this before her superior (TWILIGHT:s016:p0055–0063), while before foreigners she corrects the remark and uses the connection (AUT2:s022:p0055–0060), as the monograph says. No other contradiction was found.

**What was corrected.** Twenty-three corrections: R4 was joined to R5 and R6 to R3; R11 was withdrawn, since it covers one day and mostly the duty of her profession. The new wording is untested.

### Nagayama Kojirō

No model was written. The books show him on three occasions on two days, all in the eighth book: a farewell and a supper on one day (TWILIGHT:s014:p0067–0140; TWILIGHT:s014:p0299–0411) and a visit (TWILIGHT:s033:p0408–0442; TWILIGHT:s033:p0626–0636). With any one of these scenes withheld, only two rules would keep two occasions, fewer than the four that the specification requires.

## Dawn

### Fugeki Kaya

[Model](../characters/AFS_KAYA_RECONSTRUCTION_MODEL.md), state Kaya@TWILIGHT, full. Reserved: TWILIGHT:s018:p0062–0140, the school gate after a stranger's call (an ordinary hour with a worry); TWILIGHT:s018:p0289–0492, a parking lot, where she has broken a promise (pressure).

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, names herself as the cause of harm and apologizes | 12, one in summary | PASS | partly: apologizes; one exception was wrong | CANDIDATE_POLICY |
| R2, repeats her claim when told she is not at fault | 7 | PASS | supported: refuses Yuzuru's share | CANDIDATE_POLICY |
| R3, tells Yuzuru that he may go | 6, one told by him | PASS_WITH_BOUND: until April 5 | partly: fears for him, offers no release | CANDIDATE_POLICY |
| R4, asks a silent Yuzuru whether he is angry | 4 | PASS_WITH_BOUND: one listener; one occasion fell out | no opportunity | CANDIDATE_POLICY |
| R5, disbelieves or underrates his attachment | 3 | PASS_WITH_BOUND: once only underrates it | no opportunity | CANDIDATE_POLICY |
| R6, asks what she can do for somebody in danger | 6 | PASS | no opportunity | CANDIDATE_POLICY |
| R7, says that she is all right | 4 | PASS_WITH_BOUND: while the trouble lasts | uninformative point only | CANDIDATE_POLICY |
| R8, objects to the rite, then does it | 2 | PASS_WITH_BOUND: one night | no opportunity | CANDIDATE_POLICY |
| R9, repeats a small wish | 2 | PASS_WITH_BOUND: Reimei 20 | no opportunity | CANDIDATE_POLICY |
| R10, asks to carry the blame alone | 3 | PASS_WITH_BOUND: one plan | no opportunity | CANDIDATE_POLICY |

**What failed.** Of eight informative points one was supported, three were met in part, three found the model silent, and one stayed open; one point was uninformative. R1 excepted trouble that strikes Kaya herself, yet she apologizes for it (TWILIGHT:s018:p0078, TWILIGHT:s018:p0687–0689). Her flight from rude boys and her command to a stranger were not foreseen (TWILIGHT:s018:p0303–0308, TWILIGHT:s018:p0335–0336). R2 could have been refuted and was not (TWILIGHT:s018:p0436–0438), but an attentive reader would have expected the same after a broken promise; no reader with the facts alone was asked.

**Abstention.** The model declined both matters that the scenes leave open, her excuse to her classmates and her thoughts with closed eyes.

**Against the monograph.** The text supports the monograph on two points: Kaya says her affection outright (DAWN:s041:p0032–0037), and on January 1 she understands what it is to come to love somebody (DAWN:s041:p0069–0071). No other contradiction was found.

**What was corrected.** Fifteen corrections: R5 was reworded, R1, R3, R4, R7, R8 and R9 were corrected or bounded, none was withdrawn. The new wording is untested.

### Fugeki Yuzuru

[Model](../characters/AFS_YUZURU_RECONSTRUCTION_MODEL.md), state Yuzuru@TWILIGHT, full. Reserved: TWILIGHT:s018:p0062–0140, the same gate, with a third person present; TWILIGHT:s018:p0289–0492, the same parking lot, where he is frightened and angry.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, refuses to leave Kaya | 4 | PASS | no opportunity | CANDIDATE_POLICY |
| R2, affirms her office when she belittles it | 4 | PASS_WITH_BOUND: three on one day | no opportunity | CANDIDATE_POLICY |
| R3, objects to a small wish, then grants it | 3 | PASS, with one override corrected | no opportunity | CANDIDATE_POLICY |
| R4, insists on his services | 2 | PASS_WITH_BOUND: almost only her hair | no opportunity | CANDIDATE_POLICY |
| R5, does not say that he is hurt | 3 | PASS_WITH_BOUND: one day | contradicted for later times | CANDIDATE_POLICY |
| R6, conceals his injury or fear | 3 | PASS_WITH_BOUND: not shame; one is weak | partly: names other dangers openly | CANDIDATE_POLICY |
| R7, puts himself between her and danger | 2 | PASS_WITH_BOUND: his office demands it | uninformative point only | CANDIDATE_POLICY |
| R8, accepts help and reproaches himself | 4 | PASS_WITH_BOUND: self-reproach on one afternoon | partly: blames himself | CANDIDATE_POLICY |
| R9, corrects careless speech | 4 | PASS_WITH_BOUND: one passage fell out | no opportunity | CANDIDATE_POLICY |
| R10, mediates between her parents | 2 | PASS | no opportunity | CANDIDATE_POLICY |

**What failed.** Of seven informative points none was supported, three were met in part, one was contradicted, and three found the model silent; two points were uninformative. R5 had been carried into the following year, but at the gate a word of Kaya's displeases him and he shows it at once (TWILIGHT:s018:p0110–0111). That fear makes him shout at her (TWILIGHT:s018:p0377–0378) was not foreseen; it is shown only in the reserved scene.

**Abstention.** The model made no statement on what he thinks of the teacher or on what became of the mug, which the scenes leave open.

**Against the monograph.** The text supports the monograph on three points: he lets more be seen after November (AUT1:s018:p0432–0434), his polite endings sometimes fall away (AUT1:s018:p0395), and he is glad when Kaya fears losing him (DAWN:s012:p0381–0386, DAWN:s012:p0403–0413). No other contradiction was found.

**What was corrected.** Twenty corrections: R6 was reworded, R2 to R5 and R9 were bounded or corrected, and the later form of R5 was withdrawn. The new wording is untested.

### Fugeki Eisen

[Model](../characters/AFS_EISEN_RECONSTRUCTION_MODEL.md), state Eisen@DAWN, bounded. Reserved: TWILIGHT:s018:p0807–0832, a telephone call after a pursuit, his only scene in another book; it tests how he meets danger, his wife's protest and his daughter's fear.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, answers danger with concrete instructions | 3 | PASS_WITH_BOUND: November 7 and 8 | supported: orders, an hourly report | CANDIDATE_POLICY |
| R2, takes an exposed or tiring part himself | 3 | PASS_WITH_BOUND: November 7 and 8 | no opportunity | CANDIDATE_POLICY |
| R3, cuts grief short and names the duty | 3 | PASS_WITH_BOUND: one day; not in danger | limited at an uninformative point | CANDIDATE_POLICY |
| R4, corrects Shuri with a barb | 2, one reported by her | PASS_WITH_BOUND: before November 8 | no opportunity | CANDIDATE_POLICY |
| R5, deals himself with calls and envoys of headquarters | 3, one reported | PASS_WITH_BOUND: November 8 and 9 | partly: will approach the elders | CANDIDATE_POLICY |

**What failed.** Of four informative points one was supported, two were met in part and one was contradicted; one point was uninformative. The model had said that he gives practical care instead of consoling words; at the end of the call he asks Kaya gently whether she was afraid and says that he believes in her (TWILIGHT:s018:p0827–0831). In danger he tells her to forget the rite for the time being (TWILIGHT:s018:p0820), the opposite of R3. R1 could have been refuted and was not (TWILIGHT:s018:p0815); a bounded model promotes no rule.

**Abstention.** The model made no statement on what he says to Yuzuru after the call, which is not told.

**Against the monograph.** The text supports the monograph on one point: Eisen leaves it to Kaya to inform headquarters after the accident (DAWN:s021:p0042–0046), which the first wording of R5 excluded. No other contradiction was found.

**What was corrected.** Twelve corrections: R5 was reworded, R2, R3 and R4 were bounded, none was withdrawn. The new wording is untested. R1, R3, R4 and R5 go beyond what any worried father would do, exactly the required number.

### Fugeki Shuri

The model was dropped after the audit. Four rules kept two distinct occasions, but one of them, that Kaya comes before the rite (DAWN:s019:p0480–0488, DAWN:s023:p0171–0183), describes any worried mother and does not count. A fifth fell, because Shuri agrees with Kaya's plan from the start and yields only on who takes the blame (DAWN:s031:p0090–0114). Three patterns do say something about her. She shields Kaya by offering to have given the order herself, by her family's rank or by a played scene (DAWN:s019:p0486, DAWN:s031:p0098–0112, DAWN:s033:p0407–0436). Belittled by Eisen, she turns to Yuzuru (DAWN:s012:p0458–0516, DAWN:s019:p0404–0412). She takes it on herself to face a grieving family and an official (DAWN:s023:p0162–0168, DAWN:s033:p0405–0410). The reserved call (TWILIGHT:s018:p0807–0826) supported no rule. A scene with her own family, a scene in which she is alone, or an ordinary scene with Kaya would reopen the question.

### Fugeki Sōshi

The model was dropped when the test was designed, before anything had been written. His only ordinary scene, a telephone call on December 31 (DAWN:s039:p0021–0090), is also the only possible test, and Kaya is its only listener. With the call set aside, three rules keep two occasions, one fewer than required, and all of these lie within one day (DAWN:s023:p0070–0155, DAWN:s031:p0052–0317). With the call left open, nothing remains to test a model. His work, his marriage and his son are known only by report. A scene with Yuzuru or at headquarters would reopen the question.

## The villages

### Kayō Zansetsu

[Model](../characters/AFS_ZANSETSU_RECONSTRUCTION_MODEL.md), state `Zansetsu@SUM2`, full. Reserved: SUM2:s042:p0247–0313, a telephone call in which an ally finds out his double game; and SUM1:s039:p0059–0066, an apology for his attendant.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, stays away from Hinagiku | 2 | PASS | no opportunity | CANDIDATE_POLICY |
| R2, answers hostility in a quiet voice | 3 | PASS_WITH_BOUND: July 22 to 24 | no opportunity | CANDIDATE_POLICY |
| R3, refuses to answer for his mother's act or a client's decision | 2 | PASS_WITH_BOUND: July 22 to 24 | limited: apologizes for his attendant | CANDIDATE_POLICY |
| R4, explains the other side from its own position | 3 | PASS_WITH_BOUND: July 22 to 24 | no opportunity | CANDIDATE_POLICY |
| R5, offers allies means of his own | 2, one partial | PASS_WITH_BOUND: July 22 to 24, apart from reports | no opportunity | CANDIDATE_POLICY |
| R6, voices one reservation and gives way | 2, one partial | PASS_WITH_BOUND: one refusal only reported | no opportunity | CANDIDATE_POLICY |
| R7, takes no thanks or credit | 2 | PASS_WITH_BOUND: July 22 to 24 | no opportunity | CANDIDATE_POLICY |
| R8, turns back questions about himself | 3 | PASS_WITH_BOUND: a client and Tsubame | unresolved for allies | CANDIDATE_POLICY |
| R9, grants Tsubame's requests within a limit | 2 | PASS | no opportunity | CANDIDATE_POLICY |
| R10 to R13, single reactions | 1 each | Correctly graded | no opportunity | OBSERVED |

**What failed.** No rule was supported. Of three informative points one was partly met, by a disposition; one stayed unresolved, because R8 allowed both an evasion and an account (SUM2:s042:p0271–0300); on one, his question whether isolating the twins weighs on Raichō (SUM2:s042:p0252), the model was silent. One further point was uninformative. The auditor knew the outcome; no separate readers made predictions.

**Abstention.** Kept: the model says that the beginning of his cooperation with this ally is not told.

**Against the monograph.** The model lacked his aim of political reform, which the text supports (SUM1:s039:p0359–0364). The monograph stated as a fact that the last partner on the telephone on July 24 is Raichō; the text leaves him unnamed, and Raichō is a strong inference (SUM2:s019:p0305–0331; SUM2:s042:p0348). Both are corrected.

**What was corrected.** There were 25 corrections: R3, R5 and R8 were narrowed, R2, R4, R6 and R7 bounded, and a third aim was added. No rule was withdrawn.

### Aboshi Tsubame

[Model](../characters/AFS_TSUBAME_RECONSTRUCTION_MODEL.md), state `Tsubame@SUM2`, bounded. Reserved: SUM1:s029:p0937–0989, a message delivered in an amusement park, which tests his manner with Sakura and before a stranger of rank.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, first declines a favor, then accepts | 2 | PASS_WITH_BOUND: July 23 and 24; good manners | no opportunity | CANDIDATE_POLICY |
| R2, has arrangements ready, says what is lacking, names a substitute | 3 | PASS_WITH_BOUND: one journey | no opportunity: outside those days | CANDIDATE_POLICY |
| R4, keeps from those in his care what Zansetsu wants hidden | 2 | PASS_WITH_BOUND: July 23 and 24 | no opportunity | CANDIDATE_POLICY |
| R5, turns the talk to Zansetsu's food and rest | 2 | PASS_WITH_BOUND: Zansetsu is the only listener | no opportunity | CANDIDATE_POLICY |
| R6, speaks for Zansetsu when Zansetsu belittles himself or was refused | 2 | PASS | partly, but the rule did not cover Sakura's doubts | CANDIDATE_POLICY |
| R7, tells or asks Zansetsu when something lies outside his orders | 2 | PASS_WITH_BOUND: Zansetsu is the only listener | no opportunity | CANDIDATE_POLICY |
| R8, R9, single reactions | 1 each | Correctly graded | no opportunity | OBSERVED |

**What failed.** No rule was supported. Of three informative points, one of them weak, two were partly met by dispositions: his joy at Sakura and his defense of Zansetsu (SUM1:s029:p0938–0956). That joy makes him overlook Rōsei was not foreseen. One further point was uninformative. R3 fell, because it rested on the same utterances as R2. R1 and R2 describe any well-trained helper; R4 to R7 say something about this boy, and four such rules are the minimum for a model. The auditor knew the outcome; no separate readers made predictions.

**Abstention.** Kept: the model does not say what he thinks of Rōsei afterward, or how he reports the meeting.

**Against the monograph.** No contradiction in conduct was found. Both leave open what part he had in the delay of the travelers; shown is only his message that it failed (SUM2:s036:p0149). His age, about ten, was missing in the model (SUM1:s029:p0937).

**What was corrected.** There were 19 corrections: R3 was joined to R2, and R4 was reworded, because its old form had only one independent occasion. The auditor had proposed the new wording; a second reader checked it against the text (SUM2:s016:p0028–0052; SUM2:s036:p0145–0149).

### Matsukaze Seiran

No model was written. When the test was designed, no more than three of his possible rules rested on two shown scenes from different days, and all of them describe one man in one crisis, from the hearing of the twins to July 24 (SUM1:s034:p0107–0131; SUM2:s019:p0100–0218; SUM2:s026:p0157–0243). A quiet moment, the call to his wife (SUM2:s026:p0237–0241), could have limited these rules but supported none of them.

## Kyōkoku

The two scenes reserved for Liam and Jude are the same, and both volumes concerned tell one continuous story. The validator had chosen the scenes and knew their outcome, so that the comparison is retrospective and no blind prediction; no separate reader predicted the scenes from the models.

### Liam

[Model](../characters/AFS_LIAM_RECONSTRUCTION_MODEL.md), state Liam@AUT2, reduced. Reserved: AUT1:s036:p0354–0714, the church terrace and garden, which tests his manner with strangers; AUT2:s048:p0129–0188, the reunion before the prison, which tests his insolence and his doubt.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, the insult first, then the hurt | 2 | PASS | no opportunity | CANDIDATE_POLICY |
| R2, refuses the proposal in words, obeys in deed | 2 | PASS_WITH_BOUND: obedience seen once | no opportunity | CANDIDATE_POLICY |
| R3, waits for Jude at first or official meetings | 3 | PASS_WITH_BOUND: until April 5 | contradicted twice | CANDIDATE_POLICY |
| R4, speaks up for those endangered or harmed | 2 | PASS_WITH_BOUND: only as reworded | no opportunity | CANDIDATE_POLICY |
| R5, withdraws when an employee shrinks from him | 1 | INSUFFICIENT_EVIDENCE for a habit | no opportunity | OBSERVED |
| R6, keeps his doubt about Jude to himself | 3 | PASS | no opportunity | CANDIDATE_POLICY |
| R7, declines the material argument | 2 | PASS_WITH_BOUND: once he raises it himself | no opportunity | CANDIDATE_POLICY |
| R8, begs when about to be left | 2 | PASS_WITH_BOUND: one occasion is a sentence of report | no opportunity | CANDIDATE_POLICY |

**What failed.** Of three informative points none was supported, one was partly supported and two were contradicted; one further point was uninformative. Liam apologizes before anybody has prompted him (AUT1:s036:p0363–0367) and asks Rōsei a question of his own (AUT1:s036:p0530). That he claims a share of the fault (AUT1:s036:p0414) was not foreseen. The five points of the reunion lie beyond the end of the model; carried over, R1 and R6 would have failed there (AUT2:s048:p0142–0149, AUT2:s048:p0164–0172).
**Abstention.** Kept: the model claims nothing about what Liam and Jude said to each other before the visit.
**Against the monograph.** The monograph expects shyness for minutes and then free talk, and the terrace supports it against the first wording of R3 (AUT1:s036:p0413–0425). Its exception for the presence of church staff is weak, since staff are watching there too (AUT1:s036:p0355).
**What was corrected.** Thirty corrections: R3 was limited in time, R4 reworded, and R5 reduced to one observation, because Liam calls after Jude repeatedly (AUT2:s033:p0137–0152). The new wording of R4 comes from a reader who knew the reserved scenes.

### Jude

[Model](../characters/AFS_JUDE_RECONSTRUCTION_MODEL.md), state Jude@AUT2, full. Reserved: AUT1:s036:p0354–0714, which tests his manner with critical guests and his care for Liam; AUT2:s048:p0129–0188, which tests whether he accepts Liam's wish to keep him.

| Rule | Distinct occasions | Audit | Reserved scene | Status |
| --- | ---: | --- | --- | --- |
| R1, answers Liam's "why" with "to protect you" | 3 | PASS_WITH_BOUND: half a reason once | no opportunity | CANDIDATE_POLICY |
| R2, names the church's power when Liam resists | 3 | PASS_WITH_BOUND: low voice once | partly, outside its trigger | CANDIDATE_POLICY |
| R3, tender to the hurt Liam; the demand stands | 4 | PASS_WITH_BOUND: cold in the car | no opportunity | CANDIDATE_POLICY |
| R4, play ends before others | 3 | PASS_WITH_BOUND: break seen once | courtesy only, too general | CANDIDATE_POLICY |
| R5, concedes the harm, holds to the plan | 4 | PASS_WITH_BOUND: one plan | its exception contradicted | CANDIDATE_POLICY |
| R6, tends an Agent who is ill | 3 | PASS_WITH_BOUND: one occasion struck | no opportunity | CANDIDATE_POLICY |
| R7, goes although asked to stay | 2 | PASS_WITH_BOUND: one occasion struck | no opportunity | CANDIDATE_POLICY |
| R8, commands in danger, children first | 2 | PASS_WITH_BOUND: care and use mixed | no opportunity | CANDIDATE_POLICY |
| R9, tells Nadeshiko the facts | 1 | PASS | no opportunity | OBSERVED |
| R10, looks away when Liam is attacked | 1 | PASS | no opportunity | OBSERVED |
| R11, steers by sensible proposals | 1 | PASS | partly, outside its trigger | OBSERVED |

**What failed.** Of four informative points none was supported: one was partly supported, his account of the church's power (AUT1:s036:p0497–0506), one stayed unresolved (AUT1:s036:p0604–0610), and for two the model has no rule, namely the question that Jude does not translate (AUT1:s036:p0530–0531) and his watch over Liam (AUT1:s036:p0634–0635, AUT1:s036:p0695–0699). Two further points were uninformative. Three points of the reunion lie beyond the end of the model; carried over, R7 would have failed there (AUT2:s048:p0171–0173).
**Abstention.** Kept: the model claims nothing about Jude's thoughts of Noah at the reunion.
**Against the monograph.** The draft held that Jude gives outsiders no reasons; by the monograph he admits the act when accused and defends the reason, and the terrace supports the monograph (AUT1:s036:p0497–0506). The monograph also saw that calculation breaks off when Liam's life is threatened (AUT2:s011:p0172–0174); the model now says so, beside his use of both children as hostages (AUT2:s011:p0501–0504).
**What was corrected.** Twenty-one corrections. No rule was withdrawn; R1, R6 and R7 each lost one occasion, and the exception to R5 was dropped. In R6 it is Nadeshiko who offers to treat Liam (AUT2:s033:p0057–0058).

### Evan Bell

The model was dropped after the audit, because only three of its rules kept two distinct occasions: he shifts blame, he gives way to Chloe in words only, and he exposes his son to danger. The first two need the same forenoon in the forest (AUT2:s027:p0379–0417), and no ordinary day is shown. Wider wordings, considered when the test was designed, would have given two further rules a second occasion; they were not adopted, since each would have leaned on that forenoon again and came from a reader who knew the reserved scene (AUT1:s036:p0859–0869).

### Chloe

The model was dropped when the test was designed, before anything had been written. With the only possible test scene set aside (AUT2:s044:p0084–0151), three rules kept two occasions each, one fewer than required. All that is shown of her conduct belongs to one night and the following day (AUT2:s022:p0293–0320, AUT2:s027:p0086–0634).

## What the audits show together

The 26 published models hold 219 rules in the wording that the audits left. 201 of them rest on two or more distinct occasions, and 18 record what was seen once. A rule with two halves is counted among the 201 when one half reaches two occasions; this concerns three rules, R1 and R6 of Amane Ichizu and R4 of Kodachi Taiga, for whom the register therefore names seven and six rules that do so in every part.

| Result of the audit | Rules |
| --- | ---: |
| `PASS` | 58 |
| `PASS_WITH_BOUND` | 151 |
| `INSUFFICIENT_EVIDENCE` as a rule of habit; three are kept as single observations, and one, Taiga's R6, was narrowed to what two occasions show | 4 |
| Single reactions that their author had already graded `OBSERVED`, and which the auditor left so: Zansetsu's R10 to R13, Tsubame's R8 and R9 | 6 |
| **All** | **219** |

For 156 rules no reserved scene gave an opportunity. In 13 a reserved scene contradicted the rule or a part of its first wording, and in 11 it supported the rule, one of them (Renri's R2) in both ways; each of the other 40 was met in part, or the scene did not decide. The first version of this record gave the totals as 215, 14 and 152, because the two rows that hold several single reactions had been counted as one rule each; the results of the rules themselves are unchanged. Shirahagi's table also lists two violent acts that are not rules and are not counted. None of the supported outcomes would have surprised a reader who had only the facts, or it was too small or too dependent on its judge to count, so that no rule is promoted.

- **The rules are sound as descriptions and weak as forecasts.** Most were kept with a bound, because an occasion belonged to one day or one plan, had been counted twice, or did not show the trigger. Few could be put to a test at all: a scene that is withheld seldom repeats the very situation from which a rule was drawn.
- **Where models and scenes agreed, the agreement came mostly from the dispositions, the relations and the voice**, which the monographs describe as well, and seldom from the numbered rules.
- **The failures have a pattern.** A rule drawn from conduct in danger was carried into ordinary life; a rule about friends was carried over to strangers; a manner was promised where the text shows several. The corrected wordings name the condition. They were made after the fact and are untested.
- **The models do not know what they do not know.** In several of them a matter that the text leaves open was missing from the list of what the model declines to answer. These gaps were filled when the audits found them; others will remain.

## Receipts

The redacted texts, the reserved scenes with their fixed outcomes, the questions, every distribution of points and every free answer with its time, the judgments and the lists of corrections are kept privately with the owner, because they contain source text. They are 3,499 files. The list of their SHA-256 digests has itself the digest `d0f336b189f3993ecc26570de71cac530ba38382c399baa40c772be388b22104`, so that it can be shown later that nothing was changed.

## Limits of this validation

- Every reserved scene was chosen, and its outcomes were fixed, by somebody who knew the whole text. The same person audited the rules. There was no second judge for any group.
- The authors of the models, the designers and the readers in the prediction test are contexts of one model family. What all of them take for granted would not be noticed.
- The authors of the models had no knowledge of the reserved scenes from this project. Whether the underlying language model had met the books or summaries of them before cannot be excluded.
- Locators were read again for the rules and the voice of every model, and for the other parts as far as each section says.
- A model covers its person in the state named at its head and up to the end of the eighth book. It should not be used for later books, for a dramatization in the person's voice, or for a judgment on what a living person of this kind would do.
