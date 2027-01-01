---
title: "IDOL x IDOL STORY! — Closeout of the first pass"
series: idol-x-idol-story
artifact_id: IXIS_FIRST_PASS_CLOSEOUT
artifact_type: closeout_record
generation: IXIS-G1
version: "1.1"
status: canonical
authority_scope: "What the first pass V01 to V12 read, made and accepted, at which commits, with which limits and debts, and how it is frozen; no literary finding of its own, no grade, and no claim that anything has been published"
run_id: IXIS-RUN-20261228-V01-V12
source_boundary: "Japanese collected volumes V01 to V12 (IXIS-JP-V01-W01 to IXIS-JP-V12-W01), the assigned corpus; the end of the supply and not of the work"
basis_commit: "e295e56a387847d5f0b8dbf74bd17bb812c31cb0"
canonical_home: series/idol-x-idol-story/audits/IXIS_FIRST_PASS_CLOSEOUT.md
created: 2026-12-29
last_updated: 2026-12-29
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# IDOL x IDOL STORY! — Closeout of the first pass

**Result.** The first pass over the twelve supplied volumes is complete and frozen at commit `e295e56a387847d5f0b8dbf74bd17bb812c31cb0`. Every image has been read, every volume has an accepted reading and checkpoint, and twenty-one portraits, four studies, one synthesis and eighteen tested character models are accepted with limits that are named. The pass has been examined only by contexts of the model family that made it. An independent second reading, a check of the Japanese by a person and the repository audit of this state are outstanding, so that the evaluation readiness is PENDING_AUDIT.

**An independent crew does not open this record before its own blind reading is frozen.** It receives the text of the [neutral baseline](IXIS_BLIND_CREW_BASELINE.md) and nothing else of this project.

## Contents

1. [Identity and authority](#s1)
2. [Terminal state](#s2)
3. [Sources and scope](#s3)
4. [Sequential record](#s4)
5. [Prospective freezes](#s5)
6. [Who read, reviewed and tested](#s6)
7. [Claims and evidence](#s7)
8. [Products and acceptance](#s8)
9. [Final validation](#s9)
10. [Review of architecture and dependencies](#s10)
11. [Readiness of the models](#s11)
12. [Defects and limits](#s12)
13. [Debts](#s13)
14. [Push, pull request and audit](#s14)
15. [What has not been done, and the owner's next step](#s15)

[Annex: the pages with one reader](#annex)

<a id="s1"></a>

## 1. Identity and authority

The run is IXIS-RUN-20261228-V01-V12, opened on the owner's instruction of 2026-12-28: a continuous reading of V01 to V12, one volume at a time, without confirmation between volumes, followed by the closeout and a handoff to a second crew. It was opened after an independent review of the foundation (READY_WITH_LISTED_CHANGES).

The frozen commit is `e295e56a387847d5f0b8dbf74bd17bb812c31cb0`. A record cannot name the commit that contains it. This closeout, the [manifest](IXIS_EVIDENCE_MANIFEST.md), the [handoff](IXIS_SECOND_CREW_HANDOFF.md), the [neutral baseline](IXIS_BLIND_CREW_BASELINE.md) and the completed state of the [entrypoint](../CURRENT_STATE_AND_CORPUS_MAP.md) were therefore committed directly after it, and [§8](#s8) says what else that commit changes.

This record may state what was done and accepted within the project. It may not declare the analysis published, audited or final, open another reading, release characters for evaluation or grade a model.

<a id="s2"></a>

## 2. Terminal state

The narrative was admitted up to V12 i0197, the last page of the story in the supply, and the apparatus that follows it was read as well. V12 is the last volume of the supply. Whether the work has more volumes was not checked, but the story is not at its end: it stops as the festival opens. Nobody has debuted, the fourth assessment has no result, and no document of this pass says what comes next.

<a id="s3"></a>

## 3. Sources and scope

| Witnesses | Images | Story pages | Read by the principal |
| --- | ---: | ---: | --- |
| IXIS-JP-V01-W01 to IXIS-JP-V12-W01 | 2,450 (203 for each volume, 217 for V02) | 2,270 | All 2,450, at native size and in page order; 56 of V02 twice |

The other 180 images are covers, contents, charts, character sheets, afterwords, lists, colophons and fillers. They are kept apart from the story as evidence. Counts for each volume stand in the [source-completion audit, §6](IXIS_SOURCE_COMPLETION_AUDIT.md#s6), and the binding of the files in the [source inventory](../IXIS_SOURCE_INVENTORY.md). The names and digests of the files are held in the private evidence plane and are not repeated here.

Excluded, and not used, are adaptations, recordings, translations, the serial version, other works of the author, other idol series, summaries from the web and later volumes. Whether any of them exists was not checked.

<a id="s4"></a>

## 4. Sequential record

Each volume was accepted in one commit together with its checkpoint, its ledger rows and, up to V11, the forecasts for the next. The reading had version 1.0 in that commit. The checkpoints are still at 1.0, byte for byte.

| Volume | Accepted in commit | Checkpoint | Reading now | Later changes |
| --- | --- | --- | --- | --- |
| V01 | `b0f590fdabbb7b42443b6adb1407e574342eec04` | [V01](../checkpoints/IXIS_V01_CHECKPOINT.md) | 1.1 | b |
| V02 | `2076eb265033f639ea3f3666dc459e1398814296` | [V02](../checkpoints/IXIS_V02_CHECKPOINT.md) | 1.1 | b |
| V03 | `4b9d9eac8dc4a440a13b19a2d34d318823043246` | [V03](../checkpoints/IXIS_V03_CHECKPOINT.md) | 1.1 | b |
| V04 | `ae6ad800e3f81d4559981b4f6a0422b68807c3b6` | [V04](../checkpoints/IXIS_V04_CHECKPOINT.md) | 1.4 | a, b, c, d, e |
| V05 | `d708cc9cb683869bb5e1c314c55855cce33c53fd` | [V05](../checkpoints/IXIS_V05_CHECKPOINT.md) | 1.3 | b, d, e |
| V06 | `352820e84b5788fd93e0446ce5e2be2e8d04f777` | [V06](../checkpoints/IXIS_V06_CHECKPOINT.md) | 1.3 | b, d, e |
| V07 | `6b8936145cac21f76db7e4f3a01d9c80575e351b` | [V07](../checkpoints/IXIS_V07_CHECKPOINT.md) | 1.3 | a, b, d, e |
| V08 | `e453b9fc4b840cdcc689b874cd9c8fa0801aec60` | [V08](../checkpoints/IXIS_V08_CHECKPOINT.md) | 1.5 | a, b, c, d, e, f |
| V09 | `6ab3150816f505032521615cad1723d997184060` | [V09](../checkpoints/IXIS_V09_CHECKPOINT.md) | 1.3 | a, b, d, e |
| V10 | `89ae113815a379723e441ded397aa0e7f5d91451` | [V10](../checkpoints/IXIS_V10_CHECKPOINT.md) | 1.3 | b, d, e |
| V11 | `e316e85123e0952a4a4bc17ab6478bc266465579` | [V11](../checkpoints/IXIS_V11_CHECKPOINT.md) | 1.1 | a, b |
| V12 | `6c9f6994c02820495948ddb3b06b1a9504531892` | [V12](../checkpoints/IXIS_V12_CHECKPOINT.md) | 1.5 | b, c, d, e, f |

The letters give the reasons in the order in which they occurred:

- **a.** While V10, V11 or V12 was being read, pages of this volume were opened again and the text was corrected: V07, V08, V09 and V11 by a further independent reader, V04 by the principal.
- **b.** The check of 252 pages by eighteen independent readers after the sequential reading ([audit, §10](IXIS_SOURCE_COMPLETION_AUDIT.md#s10)).
- **c.** The second round of portraits showed errors in facts: the count of a vote (V04 i0157), Urara's whereabouts (V08), the picture before a question of Monaka's (V12).
- **d.** The comparison of the portraits and studies with one another ([convergence record](IXIS_CONVERGENCE_RECORD.md)).
- **e.** The earlier corrections were made visible as errata in the readings themselves, and the entries of the comparison were checked.
- **f.** The final validation.

The old wordings stand in the [reconciliation, §12](../checkpoints/IXIS_LONGITUDINAL_RECONCILIATION.md#12-corrections-and-debts), in the revision rows of the [claim ledger](../IXIS_CLAIM_REVISION_LEDGER.md) and in the commits above. A checkpoint that disagrees with a later revision row is history, and the row holds.

<a id="s5"></a>

## 5. Prospective freezes

**During the reading.** Before each volume the principal wrote down what it had already seen, the entering state and its forecasts ([entering freezes](../checkpoints/IXIS_ENTERING_FREEZES.md)). Before V01 it connected the title vaguely with an audition and knew the author's *NEW GAME!* by name. Later corrections stand there as dated errata. Two exceptions to a clean start are recorded. Three pages of the opening and one double page of V01 had been seen by the principal or by the reviewer of the foundation, so that the audition was known and not predicted. The first four forecasts were written after the last page of V01, but before its reviews. The digital-only character sheets of V02 were opened only after its story; they show traits that later volumes may bear out, and forecasts that touch these traits earn less credit.

**What became of the forecasts.** 141 were made and 135 could be judged: 31 SUPPORTED, 57 PARTLY_SUPPORTED, 41 CONTRADICTED, 4 NO_DIAGNOSTIC_OPPORTUNITY, 1 CONFOUNDED and 1 UNRESOLVED. IXIS-PR-0136 to IXIS-PR-0141 concern what follows V12 and cannot be judged in this corpus.

**For the models.** Eighteen registers of conditional predictions were written from a packet that ended with V10 and committed at `b111c0f564f3d5158a80ee32f4eb43c2870968c5`, before anybody tested them on V11 and V12. They have not been changed since.

The later volumes were withheld by instruction, and the logs were searched afterwards. This is not a technical seal.

<a id="s6"></a>

## 6. Who read, reviewed and tested

All roles were filled by contexts of one family of language models. The checkpoints and records name the pages that each participant opened.

| Role | Work | What it had seen before |
| --- | --- | --- |
| Principal | Read every page; wrote, adjudicated and closed each volume. One role carried by a relay of contexts, which does not count as several readers | Its own notes and records up to that page |
| Two specialists for each volume | Form and performance; character and register | No page note and no draft of the principal |
| Two critical reviewers for each volume | Own observations on drawn pages first, then the draft | Nothing before their own observations were written |
| Recheck, from V06 on | The repairs of each volume | The repaired reading and the adjudication |
| Further readers at V10, V11 and V12 | Pages of V07, V08, V09 and V11 that had rested on one reader | The pages first, the records afterwards |
| Auditor of the source | Images, order and separation, from the logs and records | All records; no part in the reading |
| Eighteen page readers, three integrators | 252 pages described first, then tested against the records | The numbers of their pages; the records only after their own notes |
| Reviewer of the reconciliation | Sixty-two statements | No dossier and no reading of its own |
| One author and one reviewer for each portrait and study | See the [acceptance record](IXIS_PORTRAIT_AND_STUDY_ACCEPTANCE.md) | The reviewer first the document alone, then the evidence |
| Six readers of the comparison | Portraits and studies against one another | No document of their own among those compared |
| One author and two reviewers of the synthesis | Argument; fidelity to the source | The author had written none of the portraits and studies |
| Eighteen model authors, eighteen testers | Register and model; test and audit of the rules | The authors a packet up to V10; the testers also the accepted readings of V11 and V12 |
| Readers of the corrections | The entries after the first and second rounds, after the comparison, after the tests and with the synthesis | None had made the corrections that it read |
| Three final validators | [Final validation](IXIS_FINAL_VALIDATION.md) | No part in the project before |
| Last reader | What the final validation had changed; the synthesis in full | No part in the project before; the findings of the four were known ([§9](#s9)) |

Raw page notes, reviews and logs stay in the private evidence plane. The tracked records give the pages for each claim, so that it can be tested on the source without them.

<a id="s7"></a>

## 7. Claims and evidence

| Record | State at V12 |
| --- | --- |
| Claims | 147: 55 USE, 82 USE_WITH_LIMIT, 10 HISTORICAL_ONLY; none struck out |
| Revisions | 463 rows |
| Questions | 109: 13 answered during the reading; of the other 96, read together at the end, 28 answered in the main part, 38 in part, 30 a limit of the corpus |
| Forecasts | 141, as in [§5](#s5) |
| People and relationships | 63 rows on persons, 248 on states, 192 on knowledge, 368 on directed relationships; 58 on public roles and 266 samples of speech and ordinary life in [part 2](../IXIS_PERSON_RELATIONSHIP_LEDGER_PART_02.md) |
| Form and performance | 263 rows on page form, 70 on depicted performance, 154 on lettering and lyrics, 104 on what people say of a performance, 56 on the response of an audience, 151 on idol work, 33 patterns |

**Order of authority.** Where two texts differ, the printed page decides. After it come the last revision row, the reconciliation with its list of errata, the reading, and last the checkpoint. The [current index](../IXIS_CLAIM_REVISION_LEDGER.md#current-index) leads from each claim to the row that holds now. Portraits, studies and synthesis cite volume, image and panel, so that a statement can be tested without the ledgers. The models rest on evidence maps that do the same.

Two claims contain a point that stays open: whether Tsubasa favoured Mimi at the final (IXIS-C0110), and whether Karin hears Michiru's words or sees only her raised fist (IXIS-C0111).

<a id="s8"></a>

## 8. Products and acceptance

The [manifest](IXIS_EVIDENCE_MANIFEST.md) gives version, size and digests of every file. Verdicts and limits of each single document stand in the records named here.

| Product | Number | Written and tested by | Verdict | Limits stand in |
| --- | ---: | --- | --- | --- |
| [Readings](../readings/IXIS_V01_DEEP_READING.md) with checkpoints | 12 and 12 | Principal; two specialists, two reviewers, from V06 a recheck | Accepted | Checkpoints; [audit, §§6, 10](IXIS_SOURCE_COMPLETION_AUDIT.md#s6) |
| [Reconciliation](../checkpoints/IXIS_LONGITUDINAL_RECONCILIATION.md) | 1 | Integrators; one reviewer | 62 statements tested: 48 stood, 5 needed a limit, 9 failed and were repaired | Its §14 |
| Portraits | 21 | One author and one reviewer each | Self-containment PASS; fidelity PASS_WITH_LIMITS, for each | [Acceptance record, §2](IXIS_PORTRAIT_AND_STUDY_ACCEPTANCE.md#s2) |
| Studies | 4 | The same | The same | [Acceptance record, §3](IXIS_PORTRAIT_AND_STUDY_ACCEPTANCE.md#s3) |
| [Convergence record](IXIS_CONVERGENCE_RECORD.md) | 1 | Six readers, one integrator, one reader of the entries | No thesis fell; two general sentences narrowed | Its §§2.2 and 8 |
| [Synthesis](../studies/IXIS_SERIES_SYNTHESIS.md) | 1 | One author, two reviewers | Argument and fidelity PASS_WITH_LIMITS; self-containment and editorial standard PASS | [Acceptance record](IXIS_PORTRAIT_AND_STUDY_ACCEPTANCE.md#synthesis); its §13 |
| Registers, evidence maps, models, validation records | 18 of each | One author and one tester for each person | Accepted within the stated states; no grade | [Coverage record](../reconstruction/IXIS_RECONSTRUCTION_COVERAGE.md) |

The synthesis argues that an answer to the question how good somebody is and an answer to the question what she wants do not turn into each other (INFERENCE, MODERATE to HIGH). It is the result of a second attempt; the first thesis failed its own test, and the synthesis says so.

**Drafts that did not pass at once.** The portrait of Tsumugi and the synthesis failed their first review, were repaired and were reviewed again. The last verdict on the portraits of Koyuki and Suzu was FAIL on one statement each. The first was replaced in the reviewer's wording, the second withdrawn, and the pages concerned were seen again at integration.

**What the closing commit changes.** It adds the four records of the freeze. In the entrypoint it records the run as completed. The architecture, the source inventory, the acceptance record and the record of the final validation each say after it that the freeze has been made. No reading, checkpoint, ledger, portrait, study, evidence map, register, model or record of a model's test is changed.

<a id="s9"></a>

## 9. Final validation

The architecture asks for five tests. They were carried out by three independent validators, whose seven verdicts are all PASS_WITH_LIMITS, and a fourth reader, whose verdict on the entries made with the synthesis was the same ([record](IXIS_FINAL_VALIDATION.md)).

| Test | Made on | Result |
| --- | --- | --- |
| Witness | Fourteen drawn pages, one from each volume and two more, each described before its citations were read; all quotations and locators by script | Of 252 passages 246 sound, 6 in need of a limit, none contradicted. 11,752 quotations have a source in the page notes; none of 41,042 locators is malformed |
| Cause and counterreading | The synthesis in full; thesis, change, rivals and limits of portraits, studies and models | No thesis fell; five statements or groups of statements of the synthesis repaired, three steps weaker ([§12](#s12)) |
| Contamination by other works | The same texts | No outside source found; rules of the genre had been stated as facts and are so no longer |
| Reference and records | Synthesis, studies, portraits, models and records against one another; counts repeated; 18 units of the model test and 12 rules judged anew | Counts exact; omissions supplied; all 18 judgements agree |
| Repository | Author preflight, commit check and whitespace check on the staged index, before each of the twelve acceptances and each commit of the closeout | Passed. The audit on GitHub has not run ([§14](#s14)) |

Of the 71 findings and notes of these four readers 59 were adopted, 3 were adopted with a qualification, 9 needed no action and none was rejected.

**The last reader.** One independent reader, who had taken no part in the project, worked on commit `e04f4a3db29f034747e9fa0ba57c089d41c3baa7`. This reader compared what the final validation had changed with the page notes, read the synthesis once in full and opened five pages. Both verdicts, on the entries and on the synthesis as amended, are PASS_WITH_LIMITS. Of thirteen findings and notes twelve were adopted and one with a qualification. The grave one concerned a summary that stood in four documents: Karin does not go back on her wish, as they had said. The three weak steps of the synthesis are the same as before, and two of them are now stated more narrowly ([§12](#s12)). The frozen commit contains these changes, and **nobody has read them independently**.

<a id="s10"></a>

## 10. Review of architecture and dependencies

The architecture was reviewed after V01, at the end of the sequential reading, before the synthesis and before release ([reviews](../IXIS_SYNTHESIS_ARCHITECTURE.md#architecture-reviews-at-the-end-of-the-first-pass)). The review before the synthesis was entered only after the event. The one before release found every duty carried. Three things were thin in the synthesis: lyrics and school, which the studies carry, and appearance, which no study treats as a subject ([§13](#s13), F11).

No document was found to rest on a superseded claim. Two dates have to be known for this:

- The models rest on the evidence as it stood in `b111c0f564f3d5158a80ee32f4eb43c2870968c5`, before the comparison of the portraits had corrected the ledgers. They were written while that comparison was being made. A later search of the models for the wordings that the reconciliation corrects in its §12 found one, in the model of Ritsu, and it is repaired. All changes since the testers' last look stand in the [coverage record, §5](../reconstruction/IXIS_RECONSTRUCTION_COVERAGE.md#5-changes-after-the-testers-last-look).
- The synthesis rests on `2dc5948524bd03ad68c213eedf6c4ca3dc164c92`, before models and tests, and used none of them.

<a id="s11"></a>

## 11. Readiness of the models

Eighteen persons have a tested model: fourteen in full, Shuri, Aria and Kaede for conduct and speech only, Shiori as an outline. Of 262 tested units 62 were SUPPORTED, 67 PARTLY_SUPPORTED, 15 CONTRADICTED, 9 CONFOUNDED and 7 UNRESOLVED, and 102 met no occasion. Of 228 rules 65 passed the audit, 161 passed with a bound and two are divided. A rule that was changed after the test is untested in its present wording, and nothing in the corpus can test it.

Mei, Monaka and Otoboshi Tetsurō have a portrait and no model. Seventeen people have neither. For nobody is there a model of the voice, of singing or dancing, of love or of a life that the pages do not show. The [coverage record, §§7 to 9](../reconstruction/IXIS_RECONSTRUCTION_COVERAGE.md#7-persons-with-a-portrait-and-no-model), gives the reasons and says what evidence would change this.

The models are descriptions with a test, and no capability has been graded. That is the task of the designated evaluator, and the readiness PENDING_AUDIT holds it back for now.

<a id="s12"></a>

## 12. Defects and limits

1. **One family of models.** Reader, reviewers, authors, testers and validators may share the same blind spots. No person has checked the Japanese or the English.
2. **Pages with one reader.** By the strict count 1,299 of the 2,270 story pages rest on one reader: no independent second reader has read them at native size and left a record of what they show. Such a record existed for 675 pages at the end of the reading, for 927 after the page check and for 941 after the final validation; thirty more were seen by a second reader at half size only. Some of the 1,299 were opened by others in order to test a single statement, and those openings are not counted. The figure rests on written records, and the [annex](#annex) names the pages. Two other ways of counting give 937 and 1,134 ([final validation, §6](IXIS_FINAL_VALIDATION.md#s6)).
3. **The image limit was broken at V08 and V09.** A context may take in fifteen pages. Five contexts of drafting, adjudication and recheck counted a sheet of several reduced pages as one image and saw between about twenty and about seventy pages. The page readings, the specialists and the reviewers were not affected. The rule has since counted pages. A fresh context read fourteen of the pages again at native size and tested seventeen corrected passages on them: twelve were confirmed, two corrected once more, and three concerned the text alone ([V10 checkpoint, §1.2](../checkpoints/IXIS_V10_CHECKPOINT.md)). The class check of V02 had made the same mistake ([audit, §7](IXIS_SOURCE_COMPLETION_AUDIT.md#s7)).
4. **The authors of the models knew something of V11 and V12.** Their common instructions said that the two colour groups change members in V11, that four different orders of rank exist and that the supply ends with V12. The author of Yuri's register had also read a working brief with roles and one page number, and seven authors had seen titles of commits. Each validation record says what this could have contributed ([coverage record, §1](../reconstruction/IXIS_RECONSTRUCTION_COVERAGE.md#1-how-the-test-was-made)).
5. **The testers were not blind,** and there was one for each person.
6. **Three steps of the synthesis are weak.** Its answer to the objection that heroines of serials are modest by convention has one clear case among the entrants, Karin (§12.3, LOW). Of six persons examined three fall back behind a wish that they had owned into an older doubt, need or fear and three are not shown to; the others were not examined (§6.4). Of three pairs of friends only two leave unsaid what concerns their rank (§7.4). Its fourth falsifier is met in part, and its falsifiers were written after the count.
7. **Counts by one coder.** The forty-four steps of the synthesis, the 125 statements of the study of relationships and the difficulty of the thirteen who remain were each coded once.
8. **Repairs without a second look.** The wording repaired after the reviews of V01 to V05 had no recheck, except where the later page check reached it. The later rounds of corrections were read again as [§6](#s6) says, with one exception. What was changed in answer to the last reader ([final validation, §5](IXIS_FINAL_VALIDATION.md#s5)) nobody has read independently, and the same is true of the four records of the freeze and of the changes in the closing commit.
9. **Separation was broken once.** At V02 a context that was reading pages for the principal saw, through a search that was too broad, single lines of a specialist's file and of the class check. The context reported it, and the checkpoint records it ([audit, §6](IXIS_SOURCE_COMPLETION_AUDIT.md#s6)).
10. **Accepted readings were corrected in their own text.** The architecture asks for errata and not for rewriting. The corrections are now named in each reading, and the accepted wording survives in the commits of [§4](#s4).
11. **No audit between volumes.** The rule that a published state is audited before the next is published had no object, since nothing was published. All twelve acceptances are local.
12. **Private material exists once.** The raw notes lie only in the private folder of the working machine, and the packet for the model authors in a temporary folder, from which it can be made again by script.
13. **A printed date.** The colophon of V12 gives 15 January 2027, which is later than the day of reading. It is recorded as printed.

<a id="s13"></a>

## 13. Debts

| No. | What is owed | By whom | When |
| --- | --- | --- | --- |
| F1 | Push of the branch, one pull request, the audit of its exact head | Owner | Next |
| F2 | A second copy of the private notes, the binding record and the scripts | Owner | Before the machine is restarted or cleaned |
| F3 | Independent blind reading, comparison, final versions | A second crew of the owner's choice, under the [handoff](IXIS_SECOND_CREW_HANDOFF.md) | After the owner has appointed the crew; the order of opening was settled on 2026-12-29 ([handoff, §8](IXIS_SECOND_CREW_HANDOFF.md#s8)) |
| F4 | A check of the Japanese by a person | Owner | Before anything is called final |
| F5 | Change of the evaluation readiness from PENDING_AUDIT | Author or owner, in the commit that accepts the second crew's audit and its corrections; a green repository audit alone does not suffice | After F3 |
| F6 | A second reader for the 1,299 pages with one ([annex](#annex)) | Second crew; its own reading of all pages pays this debt | With F3 |
| F7 | Four points on pages: the figure with cat's ears at V01 i0149 P2; the speaker of V06 i0127 P1; against whom Karin's "I won't lose!" is meant, V05 i0100; a balloon's tail at V09 i0191 P4 | Second crew | With F3 |
| F8 | 38 questions answered in part, 30 that the corpus does not decide, and the open points of IXIS-C0110, IXIS-C0111 and of the [convergence record, §2.2](IXIS_CONVERGENCE_RECORD.md) | Second crew for what the pages can decide; otherwise whoever reads a new volume | With F3, or at a new volume |
| F9 | Six forecasts, the revised rules of the models and every rule without an occasion | Whoever tests them on a volume after V12, which has first to be withheld from those who write the forecasts | At a new volume, with a new authorization |
| F10 | Seventeen people without a portrait | The next author who has new evidence; the triggers stand in the [person ledger](../IXIS_PERSON_RELATIONSHIP_LEDGER.md) | At that evidence |
| F11 | Appearance and the pressure that it brings have no section of their own | Author of the next revision of the [study of the audition](../studies/IXIS_AUDITION_INSTITUTION_AND_KNOWLEDGE.md) | At that revision |
| F12 | A second coder for the three counts of [§12](#s12), and a reader for what no check of the second round covered: the total of posts in IXIS-PP-0058, about 55 of the 80 samples added in that round, the coding behind IXIS-CR-0458 | Second crew | With F3 |
| F13 | Grading of the capability for reconstruction | The designated evaluator | After F5 |

None of these debts is a known false statement left standing.

<a id="s14"></a>

## 14. Push, pull request and audit

**None has been run for this pass.** The twelve acceptances and all commits of the closeout exist on the local branch only. The last pushed state of `series/idol-x-idol-story` is `18e26f46911038c139619cb17b5a71e5fdc28d78`, from before the acceptance of V01. It is an ancestor of the frozen commit, so that an ordinary push is possible. The last pull request of the branch, number 1180, opened the run and is merged. None is open. The frozen commit contains `main` as of `1d7ad910bb5b052e9de1c269bce7f89070eabfae`.

The author checks were run on the staged index: the preflight for the route `series/idol-x-idol-story`, `prepare_commit.py --check` and the check for whitespace. They passed for the frozen commit, and the closing commit is made only if they pass on its index too. They test form, links, identities and the state of the run. They do not test whether an analysis is right. The `Repository integration audit` of the exact head needs the owner's push. Its result is unknown and is not anticipated here.

<a id="s15"></a>

## 15. What has not been done, and the owner's next step

Not done: publication, repository audit, reading by a second crew, check by a person, grading of models, any volume after V12, any comparison with another work.

The owner's next step is to secure the private material (F2), then to push the branch and open one pull request (F1). The second crew can start before or after the merge, since it works from the neutral commit alone. It has to be appointed before anybody in it has looked at `main`.

<a id="annex"></a>

## Annex: the pages with one reader

The list follows the strict count. It takes the pages that the [V12 checkpoint](../checkpoints/IXIS_V12_CHECKPOINT.md#closeout-list), §11.4, names as unread by any independent participant, and leaves out the 252 pages of the later check and the fourteen of the final validation. Authors and reviewers of portraits, studies and models have opened some of these pages since. The validators and the last reader have done so too. They opened them for single statements and did not describe them first, so that these openings are not counted.

| Volume | One reader | Pages | Second reader at half size only |
| --- | ---: | --- | --- |
| V01 | 113 | i0003–i0005, i0008–i0011, i0014–i0018, i0020–i0023, i0028–i0032, i0034–i0041, i0043, i0046–i0047, i0054–i0055, i0061–i0079, i0083–i0089, i0094–i0096, i0099, i0105, i0107–i0113, i0115–i0116, i0119, i0126–i0134, i0136–i0141, i0143, i0145–i0146, i0150, i0158–i0161, i0175, i0177–i0190 | none |
| V02 | 107 | i0005–i0008, i0010–i0014, i0016–i0017, i0022–i0023, i0032–i0035, i0037–i0040, i0042–i0044, i0048–i0049, i0053–i0056, i0059–i0060, i0062–i0069, i0071, i0074–i0075, i0077, i0082–i0086, i0088–i0090, i0092–i0096, i0098, i0100, i0106–i0107, i0110, i0113–i0116, i0119–i0122, i0124–i0125, i0127, i0129–i0130, i0135–i0136, i0138, i0142–i0146, i0150–i0154, i0161–i0172, i0174–i0175, i0183–i0186, i0191 | none |
| V03 | 117 | i0007, i0014–i0016, i0018–i0020, i0022, i0025–i0037, i0040–i0047, i0052–i0056, i0058–i0067, i0069, i0071–i0072, i0074–i0080, i0086–i0089, i0093–i0096, i0098–i0101, i0104–i0105, i0107–i0116, i0118–i0121, i0125, i0131, i0133, i0136–i0139, i0141–i0145, i0150–i0151, i0154, i0159, i0162, i0164–i0166, i0168–i0170, i0172–i0175, i0178, i0183, i0188–i0189, i0192, i0194, i0196–i0197 | none |
| V04 | 108 | i0007–i0014, i0016, i0018, i0020–i0022, i0026–i0031, i0036–i0037, i0039–i0041, i0043–i0047, i0049–i0050, i0052–i0060, i0065–i0066, i0068–i0073, i0075–i0076, i0083–i0084, i0086, i0091–i0093, i0096–i0103, i0105–i0112, i0114–i0115, i0120, i0124–i0131, i0133–i0135, i0139–i0142, i0144–i0145, i0158, i0160, i0162, i0166–i0167, i0169–i0170, i0176–i0181, i0192–i0194 | none |
| V05 | 116 | i0007–i0008, i0013–i0017, i0019–i0024, i0028–i0029, i0031–i0043, i0048–i0052, i0058–i0069, i0074–i0076, i0079, i0081, i0083–i0087, i0089–i0096, i0101, i0106–i0112, i0114, i0117–i0123, i0125–i0126, i0128–i0130, i0133–i0134, i0139–i0144, i0147–i0149, i0152, i0154, i0161–i0163, i0165–i0166, i0170–i0171, i0173, i0175, i0177–i0182, i0189, i0194–i0196 | none |
| V06 | 109 | i0007, i0010–i0017, i0026–i0029, i0031–i0032, i0037, i0039–i0042, i0046–i0047, i0050, i0052, i0054–i0064, i0066–i0071, i0075–i0083, i0090, i0092–i0093, i0096–i0100, i0102, i0112–i0114, i0116–i0118, i0122–i0126, i0128, i0135, i0139–i0147, i0149–i0150, i0157, i0160–i0168, i0170–i0171, i0174, i0177–i0182, i0184, i0190–i0191, i0193, i0195–i0197 | none |
| V07 | 97 | i0007, i0009–i0012, i0014–i0019, i0021–i0024, i0027–i0030, i0035, i0037–i0039, i0041–i0045, i0048–i0058, i0060–i0061, i0064, i0069, i0078–i0082, i0084–i0085, i0090–i0094, i0097–i0098, i0101–i0106, i0108, i0110–i0114, i0122–i0125, i0127–i0133, i0148–i0150, i0166–i0173, i0186–i0190, i0197 | none |
| V08 | 106 | i0007–i0009, i0011, i0015–i0021, i0023–i0034, i0040–i0044, i0050–i0052, i0055–i0063, i0068–i0071, i0076–i0078, i0080–i0081, i0088, i0092, i0094–i0102, i0109–i0110, i0124–i0126, i0128, i0130, i0133–i0141, i0143–i0152, i0157–i0160, i0162, i0164–i0165, i0170–i0172, i0174–i0176, i0179–i0180, i0185, i0189, i0195–i0197 | i0053–i0054, i0064, i0072–i0073, i0079, i0108, i0111–i0112, i0123, i0155, i0177 |
| V09 | 80 | i0007, i0010–i0011, i0013–i0014, i0018, i0020–i0021, i0028–i0029, i0031, i0033–i0038, i0044–i0045, i0051–i0053, i0056–i0063, i0065–i0070, i0074–i0081, i0083–i0084, i0086, i0092–i0093, i0097–i0101, i0104–i0108, i0111, i0117–i0123, i0131, i0133, i0139, i0142, i0157–i0159, i0166–i0167, i0174, i0179–i0181 | i0022–i0025, i0082, i0088, i0096, i0114, i0124, i0140–i0141, i0143, i0156, i0160, i0162, i0175, i0182–i0183 |
| V10 | 120 | i0008–i0009, i0011, i0013–i0016, i0021, i0023–i0025, i0027, i0030–i0032, i0038–i0045, i0047, i0050–i0065, i0073–i0081, i0083–i0084, i0086–i0088, i0092–i0105, i0112–i0115, i0117–i0122, i0124–i0127, i0137, i0140, i0143–i0146, i0148–i0149, i0151–i0159, i0162, i0164–i0165, i0169, i0171–i0173, i0178–i0182, i0184–i0187, i0189–i0191, i0193, i0196 | none |
| V11 | 106 | i0007–i0011, i0013–i0016, i0019–i0020, i0024–i0025, i0027–i0029, i0033, i0039, i0048, i0050–i0051, i0054, i0059, i0063–i0079, i0085–i0086, i0088–i0101, i0103–i0104, i0106, i0109, i0112–i0115, i0118–i0125, i0130, i0132–i0133, i0135, i0141–i0144, i0148–i0149, i0156–i0161, i0165–i0166, i0168–i0173, i0175–i0176, i0180, i0182, i0185–i0186, i0189–i0190, i0194, i0196 | none |
| V12 | 120 | i0007–i0013, i0015–i0018, i0020–i0023, i0026, i0028, i0030–i0033, i0035–i0040, i0043–i0044, i0046–i0048, i0050–i0065, i0071–i0081, i0083–i0090, i0098–i0100, i0104, i0111–i0112, i0114–i0117, i0122–i0128, i0131–i0140, i0143–i0145, i0148–i0151, i0153, i0156–i0158, i0161–i0167, i0172, i0184–i0185, i0192–i0194, i0196–i0197 | none |
| All | 1,299 | | 30 |
