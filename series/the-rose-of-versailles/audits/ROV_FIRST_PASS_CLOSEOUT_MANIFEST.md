---
title: "The Rose of Versailles: closeout manifest of the first pass"
series: the-rose-of-versailles
artifact_id: ROV_FIRST_PASS_CLOSEOUT_MANIFEST
artifact_type: first_pass_closeout_manifest
generation: ROV-G1
version: "1.0"
date: 2026-12-30
status: canonical
authority_scope: "Record of the closed first pass: sources, contributors and their separation, departures from the rules of the run, state of every document with its tests, checks with their results, provenance, and the decisions left to the owner. No new finding, no acceptance by the owner and no validation by a second crew"
source_boundary: "Japanese volumes 01-09 as supplied (ROV-JP-V01-W01 to ROV-JP-V09-W01)"
spoiler_boundary: "V09/i0207"
canonical_home: series/the-rose-of-versailles/audits/ROV_FIRST_PASS_CLOSEOUT_MANIFEST.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Closeout manifest of the first pass

This record closes the first pass on ベルサイユのばら (*The Rose of Versailles*). It says what was read and by whom, what came of it, how each document was tested, where the run departed from its own rules, and what the owner has to decide. It adds no finding on the work. Whoever needs an argument about a person or a page goes to the documents linked here. A member of a second, blind crew does not read this record before that crew's last freeze.

## 1. Where the first pass stands

- **Complete within its boundary.** All nine supplied volumes are read and accepted, and all three checkpoints are held. Four studies, eleven monographs and one integrated synthesis are accepted. Seven reconstruction models exist as bounded drafts.
- **Validated from within only.** Seven validators who had written none of the documents examined commit `d125fce60`. They made 70 findings, eight of them material, and all are adopted ([final validation](ROV_FINAL_VALIDATION.md)).
- **No claim of the first pass has been cross-crew validated.** No second crew has read the volumes, no human reader has tested a document, and no model of another provider has taken part.
- **Nothing of the first pass has been pushed.** The published branch of the project and `main` hold only the foundation from before volume 01. No pull request exists for the first pass, and no audit on the server has seen it.
- **The last word is the owner's.** With this closeout `evaluation_readiness` goes from PENDING_ANALYSIS to PENDING_AUDIT and no further. SEQUENTIAL_ANALYSIS_LOCK stays OPEN, with the run completed and no next operation.

“Accepted” in this record always means accepted inside the first pass, by a working context that had not written the text.

## 2. Source coverage, scope and edition

**Coverage.** The source is nine Japanese digital volumes with 池田理代子 (Ikeda Riyoko) as creator and フェアベル (Fairbell) as publisher in their metadata. They hold 1,774 images, and every one was opened in the course of the run.

| Volume | Images | Story range | Story pages | Page size |
|---|---:|---|---:|---|
| V01 | 198 | i0005–i0193 | 189 | 710×1024 |
| V02 | 194 | i0006–i0190 | 185 | 710×1024 |
| V03 | 211 | i0005–i0208 | 204 | 1065×1536 |
| V04 | 199 | i0006–i0195 | 190 | 1065×1536 |
| V05 | 205 | i0004–i0201 | 198 | 1065×1536 |
| V06 | 165 | i0002–i0162 | 161 | 1065×1536 |
| V07 | 193 | i0003–i0190 | 188 | 1065×1536 |
| V08 | 199 | i0003–i0195 | 190 | 1065×1536 |
| V09 | 210 | i0002–i0207 | 206 | 710×1024 |
| Sum | 1,774 | | 1,711 | |

Three images inside the range of volume 08 are no story, two plates and a blank page. Sixty images lie outside the ranges: covers, title images, introductions, plates, blank pages, previews, advertisements and colophons. The [source inventory](../ROV_SOURCE_INVENTORY.md) classifies each.

**Edition.**

- The files form two groups by page size, but their colophons number one publisher's edition. At all eight breaks the volumes join without overlap.
- The edition carries no date that can be trusted for the whole. An advertisement of November 2023 dates at most the end matter of volumes 01, 02 and 09, and the packages themselves name 2013 and 2014. How the files relate to a printed edition is unverified.
- Volume 06 is short. Three grounds speak against a missing page (INFERENCE, MODERATE to HIGH), but no printed copy was compared. A leaf that was already absent from the publisher's files and left no trace could not be seen.
- In volume 03 the pages from i0082 to about i0141 may have been composed for the opposite sides (HYPOTHESIS, LOW to MODERATE). No argument rests on facing pairs there.
- In volume 09 some lettering is too small to be read as drawn, for instance on V09/i0012, on the rings (V09/i0110–i0111, i0158, i0175) and in the shouts at V09/i0206.

**Scope.** The work was read as still images with Japanese text. Side-story collections, other editions, translations, serialization, the animated, filmed and staged versions, general history and reception were not opened. No side story stands in the nine volumes; the publisher's backlist sells them apart (V01/i0196). Whether the work depicts history correctly is judged nowhere.

## 3. How narrative admission ended

The run `ROV-RUN-20261228-V01-V09` was continuous and in order. Before the first page of each volume an entering freeze was committed, which records what was known and expected at that point. The final validation compared the time of each freeze with the first opening of the volume. In all nine cases no image was opened before it except those that the freeze itself declares. Volumes 01 to 05 were admitted on 2026-12-28, volumes 06 to 08 on 2026-12-29 and volume 09 on 2026-12-30.

Admission closed at V09/i0207. That page has the end marks 「FIN.」 (“the end”) and 「ベルサイユのばら★完」 (“The Rose of Versailles, the end”). This is the exact boundary of what was supplied, and no statement that the work is complete beyond it. The [source completion audit](ROV_SOURCE_COMPLETION_AND_LONGITUDINAL_RECONCILIATION.md) has the grounds.

## 4. Who contributed, and how they were kept apart

A context is one working session of a language model. It has its own memory, and nothing passes from one context to another except files. All contexts were Claude models of one provider, and all knew the work, its adaptations and its period in outline. Their independence therefore lies in what each had before it, not in what it had learned earlier.

**The roles in a reading**

| Role | Task | What it did not see |
|---|---|---|
| Scout, from volume 02 | Opens the first and last images and reports where the story begins and ends | Takes no part in the reading |
| Principal | Reads every page in order, writes notes, drafts from the notes, settles all findings | Opened the specialist's contribution and the review only after the draft was finished |
| Independent specialist for historical framing and page form | Reads every page from a neutral packet and argues for one sequence of its own choice | The principal's notes, the draft and the review |
| Independent critical reviewer | Writes down what its pages show, then reads the draft and attacks it; confirms the repairs at the end | The principal's page notes |
| Last reader | Reads the corrections made after the reviewer's last context | The principal's notes |

In volumes 01 to 03 one outside reader read the late corrections at the first checkpoint. From volume 04 on, each volume had a last reader of its own.

**Images opened, volume by volume.** The numbers are those of the transactions, each of which is linked in section 11. Where a transaction prints no total, the number comes from the operational record of opened files and is marked with an asterisk. Each cell gives images, then contexts.

| Volume | Scout | Principal | Specialist | Reviewer | Story pages that the reviewer opened |
|---|---|---|---|---|---|
| V01 | none | 227\*, 21 | 225\*, 15 | 125, 9 | 110 of 189 |
| V02 | 11, 1 | 281, 24 | 255, 17 | 163, 11 | 147 of 185 |
| V03 | 9, 1 | 293, 22 and those for drafting | 255\*, 17 | 179, 12 | 150 of 204 |
| V04 | 11, 1 | 329, 27 | 285, 19 | 193, 13 | 177 of 190 |
| V05 | 9, 1 | 328, 28 | 284, 19 | 194, 13 | 176 of 198 |
| V06 | 6, 1 | 283, 24 | 240, 16 | 194, 13 | 161 of 161 |
| V07 | 7, 1 | 329, 29 | 270, 18 | 403, 27 | 188 of 188 |
| V08 | 8, 1 | 326, 27 | 284, 19 | 448, 30 | 190 of 190, with the two plates and the blank page |
| V09 | 6, 1 | 347, 31 | 300, 20 | 403, 27 | 206 of 206 |

For volumes 02 and 03 these are numbers of files and not of details looked at; section 5 explains why. From volume 07 on the reviewer also opened pages of the earlier volumes for comparisons: 166 in volume 07, 180 in volume 08 and 138 in volume 09. The last readers, and previews opened for an entering freeze, are not in the table.

**The later stages**

| Stage | Independent part | Images |
|---|---|---:|
| Checkpoint after volume 03 | Two reviewers; one outside reader of late corrections | 52 |
| Checkpoint after volume 06 | Two reviewers; the same kind of outside reader | 54 |
| Checkpoint after volume 09 | Three reviewers; one outside reader | 74 |
| Three audits of the finished reading | Three leaders of the boundary audit, two reviewers for all three audits, one last reader | 71 |
| Four studies | Author, two reviewers and an acceptance reviewer for each | 265 |
| Eleven monographs | Author, reviewer, a reader with the monograph alone, a grader; a second reviewer for Oscar, Antoinette and André | 574 |
| Entry into the ledgers, preparation of the comparison | Three comparing analysts and one checker | 45 |
| Convergence and integrated synthesis | One comparing analyst; author, two reviewers and an acceptance reviewer for the synthesis; a second reader of the corrections | 80 |
| Seven models | Author, tester and acceptance reviewer for each | 289 |
| Final validation | Seven validators; the principal for the settlement | 92 |

**The whole run.** A recount of the operational record for this manifest finds 750 contexts up to the settlement of the final validation, together with the two that wrote the closeout documents. Of these, 679 opened at least one image, and together they opened 9,245 image files. The coordinating session opened none. One context passed the limit of fifteen (section 5). This manifest was written without opening an image. The independent check of the closeout documents came afterwards, is not in these numbers and opened none. A reading of the wordings that nobody else had seen followed it; it opened ten images and is not in these numbers either.

## 5. Departures from the rules of the run

These are stated so that nobody has to find them.

**Enlargements pasted into sheets, volumes 02 and 03.** No context was to open more than about fifteen images, so that each is looked at closely, and an enlargement counts. In volume 02, contexts pasted several enlarged details into one sheet and counted the sheet as one image. The [transaction](../checkpoints/ROV_V02_TRANSACTION.md) says that this happened in 34 of 51 contexts, that none opened more than fifteen files, and that the details were not counted separately. In volume 03, by its [transaction](../checkpoints/ROV_V03_TRANSACTION.md), it happened in 16 of the principal's first 18 contexts and in 13 of the specialist's 17; the reviewer and the settling contexts pasted none. “The limit that was kept is a limit on files”, it says. How many details were looked at is unknown, and counted by details these contexts went over the limit. Every page was also opened whole. From volume 04 on, one page or one enlargement from one region counts as one image, and no sheet was made again.

**Sixteen images in one context.** After that rule was tightened, the author of the monograph on Fersen opened fifteen pages and then an enlargement of a panel of V09/i0196, which it did not count. It held 16 images, 7.0 MB in all.

**A wrong subject, and a merge made after a failed check.** The local merge commit `51036ee46` has a subject and a message about the seven models. It only merges `main` and changes nothing in this project. The check before it had failed on one line with trailing white space in a file of another series, which came with `main`, and the merge was made all the same. The next commit, which does hold the models, passed the whole gate. History was not rewritten.

**An omission in the records of volume 03.** Rosalie's answer 「はい オスカルさま」 (“Yes, Lady Oscar”) at V03/i0069 p1 is missing in the page notes and in the ledger of that volume. It contradicts nothing that is written.

**Predictions not committed before they were judged.** The predictions of the seven models were written by one context and judged by another. They were not committed in between, so that only the files attest the order. The tests are retrospective in any case, since the authors knew the volumes.

**Smaller matters**

- The transaction of volume 01 does not mention fifteen enlargements that the specialist opened. The number comes from the record of opened files.
- In volume 07 the run was interrupted on 2026-12-29. Eight images opened in the context that was cut off support no statement.
- In volume 08 the specialist was started twice. The first start was stopped before any image was opened, because the packet had a sentence that led the reader. In volume 09 five inexact statements in the packet were corrected and are listed in the [transaction](../checkpoints/ROV_V09_TRANSACTION.md).
- Some corrections were read by nobody but the context that entered them: those of the last readers, nine additions on translation in the reading of volume 09, 225 corrections at the acceptance of the studies and monographs, and the small corrections of the reader who, after the closeout, read the words that the principal had added in the final validation and those that the check of the closeout documents had changed.

## 6. Findings and uncertainties

**The account of the whole.** The [integrated synthesis](../studies/ROV_INTEGRATED_SERIES_SYNTHESIS.md) asks of a decision who pays for it, and whether that person was told and could refuse. This question separates acts that other accounts leave together (INFERENCE, MODERATE). That it is the common line of the nine volumes is LOW to MODERATE and contestable, and no caption or person states it as a rule. Its strongest rival is that people act for somebody whom they love or answer for. For the turning points of volumes 06 to 09 that rival is the better account (MODERATE). A second rival, that people do something with what they were given, is MODERATE for Oscar and LOW to MODERATE for the whole. None of the three is settled.

**What is firm as a description.** In every volume somebody decides for a person whom he or she loves, protects or rules, or keeps back from that person what concerns him or her, and the reader is told (HIGH).

**What was given up.** The account formed after volume 06, that being brought into a decision changes the course of things, lost more than it gained in volumes 07 and 09 and was rejected by terms fixed beforehand. The convergence audit found that no premise of any study had fallen. It settled 13 conflicts of weight and 15 of grade or order by 112 corrections.

**The records.** There are 165 claims. Of these 115 are live, 103 as SUPPORTED and 12 as CONTESTABLE, and 50 are merged into others. Of 74 questions 26 are answered, 11 are closed and 37 are bounded; 32 of the bounded ones stay unresolved in the nine volumes. 329 revisions keep the older wordings. No forecast counts as a successful prediction, because the participants knew the outline of the work.

**What the nine volumes leave open.** The [checkpoint after volume 09](../checkpoints/ROV_V09_SEMANTIC_CHECKPOINT.md) lists it in five groups:

- reasons that a person never gives, for instance why Oscar shields Bernard Châtelet, why Marie Antoinette leaves Oscar unpunished, and what the Countess de Polignac felt;
- who did a thing, for instance who let Jeanne out of prison;
- what became of people, for instance the nurse, Girodelle and Louis Charles;
- whether a message arrived, for instance Jeanne's last words and the ring for Fersen;
- what the work means by something, above all by the rose of its title.

**What makes the whole less certain than its parts.** All readers share one provider's model and its habits. Most statements were compared with page notes and accepted readings, and only a sample with the pages. The account of the whole was formed after the last page, so that no further volume can test it.

## 7. Studies, monographs and synthesis

All sixteen documents are canonical and accepted. The versions are those after the corrections of the final validation. “Findings” are those of the independent reviews before acceptance. The results of the tests stand in the [acceptance record](ROV_MONOGRAPH_ACCEPTANCE.md).

| Study | Version | Findings, of which material | Result |
|---|---|---|---|
| [Oscar and André](../studies/ROV_OSCAR_AND_ANDRE.md) | 1.3 | 52, 24 | [accepted](ROV_MONOGRAPH_ACCEPTANCE.md#oscar-and-andré) |
| [Rank, office and obligation](../studies/ROV_RANK_OFFICE_AND_OBLIGATION.md) | 1.3 | 46, 26 | [accepted](ROV_MONOGRAPH_ACCEPTANCE.md#rank-office-and-obligation) |
| [Role and presentation](../studies/ROV_ROLE_AND_PRESENTATION.md) | 1.2 | 59, 28 | [accepted](ROV_MONOGRAPH_ACCEPTANCE.md#role-and-presentation) |
| [Framing and narration](../studies/ROV_FRAMING_AND_NARRATION.md) | 1.2 | 45, 20 | [accepted](ROV_MONOGRAPH_ACCEPTANCE.md#framing-and-narration) |

A monograph had to pass two tests. For self-containment a reader who had only the monograph answered questions about the person, and another context graded the answers. For fidelity the statements that carry the argument were compared with their pages and with the claims in force.

| Monograph | Version | Findings, of which material | Self-containment | Fidelity |
|---|---|---|---|---|
| [Oscar](../studies/ROV_OSCAR_MONOGRAPH.md) | 1.3 | 70, 32 | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#self-containment-oscar) | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#fidelity-oscar) |
| [Marie Antoinette](../studies/ROV_ANTOINETTE_MONOGRAPH.md) | 1.3 | 61, 20 | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#self-containment-antoinette) | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#fidelity-antoinette) |
| [André](../studies/ROV_ANDRE_MONOGRAPH.md) | 1.3 | 59, 26 | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#self-containment-andré) | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#fidelity-andré) |
| [Rosalie](../studies/ROV_ROSALIE_MONOGRAPH.md) | 1.2 | 28, 12 | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#self-containment-rosalie) | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#fidelity-rosalie) |
| [Fersen](../studies/ROV_FERSEN_MONOGRAPH.md) | 1.2 | 26, 11 | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#self-containment-fersen) | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#fidelity-fersen) |
| [Louis XVI](../studies/ROV_LOUIS_MONOGRAPH.md) | 1.3 | 21, 7 | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#self-containment-louis) | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#fidelity-louis) |
| [Jeanne](../studies/ROV_JEANNE_MONOGRAPH.md) | 1.2 | 22, 8 | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#self-containment-jeanne) | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#fidelity-jeanne) |
| [The Countess de Polignac](../studies/ROV_COUNTESS_DE_POLIGNAC_MONOGRAPH.md) | 1.2 | 24, 10 | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#self-containment-the-countess-de-polignac) | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#fidelity-the-countess-de-polignac) |
| [Alain](../studies/ROV_ALAIN_MONOGRAPH.md) | 1.2 | 16, 5 | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#self-containment-alain) | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#fidelity-alain) |
| [General Jarjayes](../studies/ROV_GENERAL_JARJAYES_MONOGRAPH.md) | 1.1 | 23, 12 | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#self-containment-general-jarjayes) | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#fidelity-general-jarjayes) |
| [Bernard Châtelet](../studies/ROV_BERNARD_CHATELET_MONOGRAPH.md) | 1.1 | 22, 9 | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#self-containment-bernard-châtelet) | [passed](ROV_MONOGRAPH_ACCEPTANCE.md#fidelity-bernard-châtelet) |

**Integrated synthesis**, version 1.3. Two reviewers made 14 and 24 material findings, and all were repaired. A context that had neither written nor reviewed it accepted it after opening twelve pages. It argues one thesis, gives seven rivals a hearing, and has a section on where the thesis fails.

**Limits of these results**

- The context that graded the answers of a monograph also entered the last corrections and declared the test passed.
- After the tests the [convergence audit](ROV_SPECIALIST_CONVERGENCE.md) changed 110 passages in thirteen of the fifteen studies and monographs, and the final validation changed single passages in fourteen. Neither test was repeated.
- For six monographs, those on Oscar, André, Jeanne, the Countess de Polignac, General Jarjayes and Bernard Châtelet, whoever repaired the text had seen the question about a new situation beforehand. The reader for Fersen had also loaded general instructions of the repository and some working notes.
- All fifteen are longer than the project's guidance.

## 8. Reconstruction models

A reconstruction model states in rules how a person as portrayed decides, speaks and treats others, together with the conditions under which it must abstain. All seven are at version 1.1 and are accepted as bounded drafts, with the state `draft_noncurrent`. They have no authority, and reconstruction is NOT_READY.

| Person | Files | Rules | Predictions | Outcome |
|---|---|---:|---:|---|
| Oscar | [Model](../reconstruction/ROV_OSCAR_MODEL.md), [evidence](../reconstruction/ROV_OSCAR_EVIDENCE_MAP.md), [tests](../reconstruction/ROV_OSCAR_VALIDATION.md) | 10 | 13 | 10 supported, 2 in part, 1 contradicted |
| Marie Antoinette | [Model](../reconstruction/ROV_ANTOINETTE_MODEL.md), [evidence](../reconstruction/ROV_ANTOINETTE_EVIDENCE_MAP.md), [tests](../reconstruction/ROV_ANTOINETTE_VALIDATION.md) | 6 | 15 | 14 supported, 1 in part, 1 contradicted; one prediction has two parts |
| André | [Model](../reconstruction/ROV_ANDRE_MODEL.md), [evidence](../reconstruction/ROV_ANDRE_EVIDENCE_MAP.md), [tests](../reconstruction/ROV_ANDRE_VALIDATION.md) | 8 | 16 | 14 supported, 2 confounded |
| Rosalie | [Model](../reconstruction/ROV_ROSALIE_MODEL.md), [evidence](../reconstruction/ROV_ROSALIE_EVIDENCE_MAP.md), [tests](../reconstruction/ROV_ROSALIE_VALIDATION.md) | 4 | 11 | 9 supported, 1 confounded, 1 without opportunity |
| Fersen | [Model](../reconstruction/ROV_FERSEN_MODEL.md), [evidence](../reconstruction/ROV_FERSEN_EVIDENCE_MAP.md), [tests](../reconstruction/ROV_FERSEN_VALIDATION.md) | 5 | 12 | 7 supported, 3 in part, 1 confounded, 1 without opportunity |
| Louis XVI | [Model](../reconstruction/ROV_LOUIS_MODEL.md), [evidence](../reconstruction/ROV_LOUIS_EVIDENCE_MAP.md), [tests](../reconstruction/ROV_LOUIS_VALIDATION.md) | 5 | 14 | 6 supported, 3 in part, 3 confounded, 1 contradicted, 1 without opportunity |
| Jeanne | [Model](../reconstruction/ROV_JEANNE_MODEL.md), [evidence](../reconstruction/ROV_JEANNE_EVIDENCE_MAP.md), [tests](../reconstruction/ROV_JEANNE_VALIDATION.md) | 5 | 14 | 10 supported, 2 in part, 1 confounded, 1 contradicted |

“Confounded” means that something else explains the outcome as well. “Without opportunity” means that the scene does not put the rule to the test.

Every one of the 95 predictions is a RETROSPECTIVE_CONSISTENCY_TEST. A supported one shows that a rule fits the volumes from which it was drawn, and nothing about unseen scenes. In the audit rule by rule all 43 rules have the result PASS_WITH_BOUND: the evidence carries the rule within a named limit. Seven parts of rules have INSUFFICIENT_EVIDENCE and stand as observations, at LOW or without a forecast. No rule rises above CANDIDATE_POLICY, the mark of a rule that recurs and has not been tested on unseen evidence. The predictions were made for version 1.0, so that the wording of version 1.1 has no prediction of its own.

For the Countess de Polignac, Alain, General Jarjayes and Bernard Châtelet no model was written. There are too few occasions on which a rule about them could fail, and this abstention is a result.

## 9. People still outstanding

**No qualified person is outstanding.** The ledger knows 154 people. For 80 people or groups the evidence was assessed. Eleven qualified, and all have an accepted monograph and the state COMPLETE_AT_BOUNDARY (ROV-QL-0081 to ROV-QL-0091). The other 69 are DEFERRED_EVIDENCE, with a reason in each row. Among them are Louis Joseph, the nurse, Girodelle, Oscar's mother, Charlotte, Madame du Barry and Robespierre. The [role-gap audit](ROV_ARCHITECTURE_ROLE_GAP_AUDIT.md) names the borderline cases. The rest are recorded by identity only. A deferred person can be taken up again if new sources are admitted, and nothing more is owed on the present ones.

## 10. Accepted, rejected and deferred

| State | Outputs |
|---|---|
| Accepted | Nine readings, each with the verdict ACCEPT_WITH_REPAIRS and its repairs made; three checkpoints; the audits; four studies; eleven monographs; the synthesis |
| Accepted as a draft without authority | Seven models with evidence maps and test records |
| Draft until the owner releases it; the independent check for leaks is entered | The [blind input packet](ROV_BLIND_INPUT_PACKET.md) |
| Rejected as a whole | No document. Among the claims, the account formed after volume 06 (section 6). Single proposals of the specialist and the reviewer were rejected with reasons in the transactions, for instance that lettering in volume 03 grades what is said |
| Deliberately not written | Models of four people (section 8). Separate studies of Antoinette with Fersen, Antoinette with Louis, Oscar with Antoinette and Oscar with her father, and of borrowed names, roses, harm and factions; the role-gap audit gives each a section elsewhere or a reason |
| Deferred to other roles of the repository | Entries in the character registry, grades by the reconstruction evaluator, any ethical assessment, and the generated indexes. This run wrote none of them |
| Deferred to a later run | The reading by a second crew and the comparison of both passes |

Of the 372 findings on the monographs 329 were adopted as proposed and 43 with a change; of the 202 on the studies, 189 and 13. The studies and monographs made 36 proposals for corrections in the ledgers and other accepted records, which were settled before the convergence; 26 were adopted as proposed and ten in a changed wording, and none was rejected.

## 11. State map and documents

| Home | Documents | State |
|---|---|---|
| Entry and rules | [Current state](../CURRENT_STATE_AND_CORPUS_MAP.md), [method](../ROV_ANALYTICAL_METHOD.md), [architecture](../ROV_SYNTHESIS_ARCHITECTURE.md), [source inventory](../ROV_SOURCE_INVENTORY.md), [review of the foundation by its producer](../ROV_BOOTSTRAP_REVIEW.md) | Canonical |
| Ledgers | [People and relationships](../ROV_PERSON_RELATIONSHIP_LEDGER.md), [history, framing and page form](../ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER.md), [claims and revisions](../ROV_CLAIM_REVISION_LEDGER.md); 27 files with the [rows by volume](../ledgers/) | Canonical |
| Readings | [V01](../readings/ROV_V01_DEEP_READING.md), [V02](../readings/ROV_V02_DEEP_READING.md), [V03](../readings/ROV_V03_DEEP_READING.md), [V04](../readings/ROV_V04_DEEP_READING.md), [V05](../readings/ROV_V05_DEEP_READING.md), [V06](../readings/ROV_V06_DEEP_READING.md), [V07](../readings/ROV_V07_DEEP_READING.md), [V08](../readings/ROV_V08_DEEP_READING.md), [V09](../readings/ROV_V09_DEEP_READING.md) | Accepted; changed by erratum only |
| Entering freezes | [V01](../checkpoints/ROV_V01_ENTERING_FREEZE.md), [V02](../checkpoints/ROV_V02_ENTERING_FREEZE.md), [V03](../checkpoints/ROV_V03_ENTERING_FREEZE.md), [V04](../checkpoints/ROV_V04_ENTERING_FREEZE.md), [V05](../checkpoints/ROV_V05_ENTERING_FREEZE.md), [V06](../checkpoints/ROV_V06_ENTERING_FREEZE.md), [V07](../checkpoints/ROV_V07_ENTERING_FREEZE.md), [V08](../checkpoints/ROV_V08_ENTERING_FREEZE.md), [V09](../checkpoints/ROV_V09_ENTERING_FREEZE.md) | Historical records |
| Transactions | [V01](../checkpoints/ROV_V01_TRANSACTION.md), [V02](../checkpoints/ROV_V02_TRANSACTION.md), [V03](../checkpoints/ROV_V03_TRANSACTION.md), [V04](../checkpoints/ROV_V04_TRANSACTION.md), [V05](../checkpoints/ROV_V05_TRANSACTION.md), [V06](../checkpoints/ROV_V06_TRANSACTION.md), [V07](../checkpoints/ROV_V07_TRANSACTION.md), [V08](../checkpoints/ROV_V08_TRANSACTION.md), [V09](../checkpoints/ROV_V09_TRANSACTION.md) | Closed |
| Semantic checkpoints | [After V03](../checkpoints/ROV_V03_SEMANTIC_CHECKPOINT.md), [after V06](../checkpoints/ROV_V06_SEMANTIC_CHECKPOINT.md), [after V09](../checkpoints/ROV_V09_SEMANTIC_CHECKPOINT.md) | Held |
| Audits | [Foundation](ROV_FOUNDATION_REVIEW_20261228.md), [first-volume architecture](ROV_FIRST_VOLUME_ARCHITECTURE_REVIEW_20261228.md), [source completion](ROV_SOURCE_COMPLETION_AND_LONGITUDINAL_RECONCILIATION.md), [boundary](ROV_BOUNDARY_AUDIT.md), [role gaps](ROV_ARCHITECTURE_ROLE_GAP_AUDIT.md), [acceptance](ROV_MONOGRAPH_ACCEPTANCE.md), [convergence](ROV_SPECIALIST_CONVERGENCE.md), [final validation](ROV_FINAL_VALIDATION.md) | Closed |
| Studies, monographs, synthesis | Section 7 | Accepted |
| Models | Section 8 | Drafts |
| Transfer | This manifest, the [blind input packet](ROV_BLIND_INPUT_PACKET.md), the handoff (`ROV_FIRST_PASS_HANDOFF.md`, in this folder) | Manifest and handoff canonical, packet a draft |

| Field of the entrypoint | Value at the closeout |
|---|---|
| SEQUENTIAL_ANALYSIS_LOCK | OPEN |
| Run | `ROV-RUN-20261228-V01-V09`, completed |
| Volume reached | V09 |
| Next operation | NONE |
| `evaluation_readiness` | PENDING_AUDIT |

## 12. Checks and their results

| Check | Object | Result |
|---|---|---|
| Gate of three parts: repository validator with the author preflight, pre-commit gate with its six tests, test for white space | Each of the 20 commits of the project, on the staged files | All 20 runs passed, exit 0 in each part. The validator counted 16,706 paths at the first commit and 17,733 at `d125fce60` |
| Agreement of the logs with the commits | The same 20 runs | The tree in each log is the tree of its commit |
| Check before a merge of `main` | 15 runs for 14 merges; one found nothing new to merge | 14 passed. The last failed, exit 1, on one line of another series (section 5) |
| Approved identities | All local commits, against `main` and against the published branch of the project | Passed for both |
| Packages and images | Nine packages, 1,774 images, compared with the recorded digests in the final validation | All equal; no damage in the archives |
| Links, headers, locators | 109 documents of `d125fce60`, in the final validation | 1,184 links resolve, 109 headers are complete, none of 41,965 locators lies outside the images |
| Ledger check | A separate copy with the corrections of the final validation entered | 3,518 record numbers, no fault |
| Links and header of this manifest | The same copy, with the three other files of this stage beside it | All links and anchors resolve; the header can be read |

The validator also printed notices that recorded assessments in other series are out of date. None concerns this project.

**Not done when this manifest was written**

- The repository gate had not been run on the corrected state with the four files of this stage. It has to pass before that state is committed. A file cannot report a check of the commit that contains it, so the result belongs in the handoff, which follows in the next commit.
- Nothing was pushed, no audit of an exact head was run on the server, no pull request was opened, nothing was read back from a published branch, and nothing was merged into `main`.
- Whether `main` or the published branch has moved since they were last fetched was not looked up.

## 13. Provenance and publication

| Item | Value |
|---|---|
| Foundation, before volume 01 | `828980025a73161855402d47b87165e40230dafa`, published on `series/the-rose-of-versailles` and merged into `main` by pull request 1181 |
| Commit examined by the final validation | `d125fce605431e46b03137fc287afe9ccb63d49f` |
| Commits between the two | 34, all local: 20 of the project and 14 merges of `main` |
| Last merged state of `main` | `0190d9c4474ffa45a2a9d188f9bac4060d59f2c2` |
| Changes to the project in these commits | 106 files, 31,090 lines added and 130 removed; nothing outside the project's own folder |
| Frozen candidate | `d125fce60` with the corrections of the final validation and the closeout documents. Its commit is named by the handoff (`ROV_FIRST_PASS_HANDOFF.md`, in this folder), in the commit that follows |
| Publication | None |

The main stages can be found under these commits.

| Stage | Commit |
|---|---|
| Volumes 01 to 03 closed | `b86194504`, `7c73f8237`, `a294f4ec6` |
| Checkpoint after volume 03 | `64f01aa80` |
| Volumes 04 to 06 closed | `4f1403815`, `68a3b2ac4`, `ff0aa0bab` |
| Checkpoint after volume 06 | `aeaaf91f7` |
| Volumes 07 to 09 closed | `2a33becb7`, `978d9ffc9`, `89a69e29b` |
| Checkpoint after volume 09 | `937305e33` |
| Audits of the finished reading | `46a8219d5` |
| Studies and monographs | `62459c51f` |
| Convergence and synthesis, second reading | `6499a3afe`, `9604e3fe3` |
| Models | `d125fce60` |

## 14. What the owner has to decide

Numbers in parentheses are those of the obligations in the handoff.

1. **Publication (ROV-HO-04).** Whether the first pass is pushed to `series/the-rose-of-versailles` and proposed for `main`. It needs a new pull request, because the earlier one is merged. Before the push `main` has to be merged, the local gate and the check of identities have to pass, and the audit of the exact head comes after it. The push is without force. *Recommendation:* one push and one pull request, since the later commits correct the earlier ones.
2. **History.** Whether the wrong subject of `51036ee46` may stay. *Recommendation:* yes. The commit changes nothing in the project, and a rewritten history would give a new number to the commit that was validated.
3. **Evaluation (ROV-HO-05).** Whether and when `evaluation_readiness` becomes ACCEPTED. *Recommendation:* the owner's own judgement, with section 10 of the final validation at hand. One condition for it is met: a reader other than the principal has read the words that the principal added in the final validation (ROV-HO-06). If ACCEPTED is entered while a second reading is going on, the entrypoint on `main` first needs a hold on evaluation.
4. **Second crew (ROV-HO-01 to ROV-HO-03).** Whether it is to read, with what start, end and scope, and who makes the export. It is a run of its own and needs its own instruction. An independent reader has checked the packet for leaks and found no finding on the story, no outcome and nobody's fate in it or in the four baseline files. These files do say what the work was expected to contain. The packet sets out three courses and takes the first, to release the files as they are, under two conditions. The owner confirms this or chooses another course. *A caution on order:* once the first pass is on `main`, a crew that starts from a checkout can see it. The crew must work from the export in either case.
5. **The image counts of volumes 02 and 03.** Whether the disclosed departure is enough, or whether the statements in these two volumes that rest on small details are to be looked at again. *Recommendation:* leave them. Every page was opened whole by principal and specialist, and a second crew would look at them anew.
6. **The two gaps in older records (ROV-HO-09).** Whether Rosalie's answer at V03/i0069 p1 and the specialist's fifteen enlargements in volume 01 are entered now by dated correction or at the next revision. Neither changes a judgement.
7. **The models.** Whether they stay in the repository as drafts, and whether the reconstruction evaluator may grade them. No use of them as a finished model is supported by their tests.
8. **Further sources.** Whether a printed copy is to be compared, above all for the length of volume 06 and the small lettering of volume 09, and whether the side stories are ever admitted. They would be a lane of their own.
9. **Length.** Whether the fifteen studies and monographs may stay longer than the guidance. The [acceptance record](ROV_MONOGRAPH_ACCEPTANCE.md#length) names the places where a later version could be tighter.

**Two suggestions for the general rules**, which this run has no authority to change. The way of counting images that came out of volumes 02 and 03 could be stated for all projects: one page, or one enlargement from one region, is one image. And the general method could say how the order of a forecast and its judgement is to be proved when both are written on one day, for instance by a commit in between.

## 15. Editorial check

Made by the author of this manifest under section 15.6 of the [handoff contract](../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md).

*Sampled:* the whole text. *Compared:* the image counts with the nine transactions and with a recount of the operational record; the results of the gates with their logs; the versions and states with the headers of the corrected files; the results of the tests with the acceptance record and the seven test records. *Names and referents:* every person is named, and “the reader”, “the reviewer” and “the context” are bound to a volume or a document where they occur. *Quotations:* three from the pages, each with its English at once, taken from the records and not compared with the page again, since no image was opened. *Statement traced:* that the first pass is validated from within only, from the list of contexts through the final validation to section 1. Its strongest qualification is that the validators had written none of the documents and did find eight material faults. *Material findings of this check:* none is left open. After it was finished an independent reader compared its counts and states with the files and corrected one false attribution, that of the 36 proposals in section 10, and some wordings.
