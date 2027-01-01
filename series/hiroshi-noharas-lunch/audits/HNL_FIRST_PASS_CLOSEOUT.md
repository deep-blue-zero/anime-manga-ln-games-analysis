---
title: "Style of Hiroshi Nohara's Lunch — closeout of the first pass"
series: hiroshi-noharas-lunch
artifact_id: HNL_FIRST_PASS_CLOSEOUT
artifact_type: closeout_record
generation: HNL-G1
version: "1.2"
status: canonical
authority_scope: "What the first pass V01 to V15 read, made and accepted, at which commits, with which limits and debts, and how it is frozen; no literary finding of its own, no grade, and no claim that anything has been published"
run_id: HNL-RUN-20261228-V01-V15
source_boundary: "HNL-JP-V01-W01 through HNL-JP-V15-W01, chapters 1 to 135; the end of the supply and not of the work"
basis_commit: "af4bb69e1cf61984ae132a98a33674604b608174"
canonical_home: series/hiroshi-noharas-lunch/audits/HNL_FIRST_PASS_CLOSEOUT.md
created: 2026-12-30
last_updated: 2026-12-30
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Style of Hiroshi Nohara's Lunch — closeout of the first pass

**Result.** The first pass over the fifteen supplied volumes is complete and frozen at commit `af4bb69e1cf61984ae132a98a33674604b608174`. All 2,484 images have been read. Each of the 135 chapters has an accepted reading. Three portraits, one study of a relationship, one analysis of expression and page form and one synthesis are accepted. Three character models were written from part of the volumes and tested on the rest; none of them foretells conduct better than an ordinary expectation, so that no model is ready for use. The pass has been examined only by contexts of the model family that made it. A context is here one separate run of a language model with its own instructions and its own material. A blind second reading, a check of the Japanese by a person and the repository audit are outstanding.

**An independent crew does not open this record before its own blind reading is frozen.** It receives the text of the [neutral baseline](HNL_BLIND_CREW_BASELINE.md), what that page lists for the handover, and nothing else of this project.

## 1. Identity and authority

The run is HNL-RUN-20261228-V01-V15, opened on the owner's instruction of 2026-12-28: a continuous reading of V01 to V15, one volume at a time, without confirmation between volumes, followed by the closeout and a handoff to a second crew. It was opened after an independent [review of the foundation](HNL_FOUNDATION_REVIEW.md), in which all checks passed and two defects of the architecture were repaired.

The frozen commit is `af4bb69e1cf61984ae132a98a33674604b608174`. A record cannot name the commit that contains it. This closeout, the [manifest](HNL_EVIDENCE_MANIFEST.md), the [handoff](HNL_SECOND_CREW_HANDOFF.md) and the [neutral baseline](HNL_BLIND_CREW_BASELINE.md) were therefore committed after it, in the next commit of project work, together with the entries in the [entrypoint](../CURRENT_STATE_AND_CORPUS_MAP.md) and the [source inventory](../HNL_SOURCE_INVENTORY.md) that name them. That commit changes no reading, checkpoint, ledger, portrait, study, synthesis or model.

**Correction after the freeze.** On 2026-12-30 one control value in the [people ledger for V11 to V15](../HNL_PERSON_RELATIONSHIP_LEDGER_V11_V15.md#v15-records) was corrected. It still called the three models untested, although their test had been recorded in this closeout, the acceptance record, the architecture and the entrypoint. No finding, count, verdict or readiness changes. The correction is HNL-PH-024 of that ledger, and the [manifest](HNL_EVIDENCE_MANIFEST.md) gives the new digest beside the frozen one.

**Correction of the handover.** Version 1.0 of the [neutral baseline](HNL_BLIND_CREW_BASELINE.md) told the owner to hand over the whole of `governance/` and `tools/` beside the project files, and allowed the present `AGENTS.md` and `governance/` to be added without the corpus index. That broke the rule of the same page, which closes indexes, registers and assessments to the crew: a hundred files would have gone along, among them the corpus index, nine reports and decisions, a policy with grades of characters of other series and a register of completed projects. None of those outside the project folder names this work. The defect was found in the review of pull request 1277. Version 1.1 lists sixteen files with their digests and has the finished folder compared with that list before the handover. The first crew had handed nothing over by the older version, and nothing in its records shows a second crew. On the same day the [entrypoint](../CURRENT_STATE_AND_CORPUS_MAP.md) received an evaluation hold, which the closing of the run does not release. No reading, ledger, test result or readiness changes.

Sections 2, 12 and 13 describe the state before the push. The owner has since pushed the branch and opened pull request 1277.

This record states what was done and accepted within the project. It does not declare the analysis published, audited or final, open another reading, or grade a model.

## 2. Terminal state

Narrative admission ended with V15 i0154, the last page of chapter 135. V15 is the last volume supplied and not the end of the work: its end matter announces a sixteenth. The three kinds of completion are kept apart.

| Completion | State |
|---|---|
| Source: the fifteen volumes read and checked | Complete on 2026-12-30 ([source completion audit](../checkpoints/HNL_SEMANTIC_CHECKPOINT_V15.md#9-source-completion-audit)) |
| Synthesis: studies, portraits, synthesis, test of the models | Complete on 2026-12-30 ([acceptance record](HNL_ACCEPTANCE_RECORD.md)) |
| Integration into `main` | Not begun; the owner pushes the branch |

The run stays `active` in the entrypoint, because the publication belongs to it and `main` does not yet record it. When it is closed, its `evaluation_readiness` is set to `PENDING_AUDIT`, and the evaluation hold of the entrypoint stays until debt F9 is settled.

## 3. Sources and scope

| Witnesses | Images | Story pages | Read by the principal |
|---|---:|---:|---|
| HNL-JP-V01-W01 to HNL-JP-V06-W01 | 162 each, 972 | 864 | All, at native size |
| HNL-JP-V07-W01 to HNL-JP-V15-W01 | 168 each, 1,512 | 1,296 | All, at native size |
| All | 2,484 | 2,160, sixteen for each chapter | All |

The other 324 images are covers, titles and contents (60), wordless leaves between chapters (84), and end cards, previews, advertisements, cover galleries, colophons and a bonus story of another series (180). They are kept apart from the story as evidence. Witness, order, printing, ISBN and the map of images and chapters stand in the [source inventory](../HNL_SOURCE_INVENTORY.md). The names and digests of the files belong to the private evidence and are not given here.

Volumes were opened one after another, and before each the entering state was frozen. The story pages of a volume were read in the order of the chapters. The end matter, with its preview of the next volume, was opened by separate contexts that took no part in the next volume. That of V07 was looked at once before V07 was read, to explain its larger number of images. In V01 the first assignment placed every chapter one image too late; three contexts found the error, the two missing pages were read and the account of chapter 1 was revised, and the later chapters were read in their right ranges.

Not used: the parent work クレヨンしんちゃん ("Crayon Shin-chan"), its adaptations, any adaptation or translation of this work, its serial version, and outside information on real restaurants, products and dishes. All readers had a general awareness of the parent work and said so. The search for traces of it is recorded in the [checkpoint after V15, section 10](../checkpoints/HNL_SEMANTIC_CHECKPOINT_V15.md); it finds names and facts and cannot find an expectation.

## 4. Sequential record

Each volume was accepted in one commit together with its checkpoint, its ledger rows and the entering state of the next.

| Volume | Chapters | Accepted in commit | Reading and checkpoint | Story pages with a second reader in the volume |
|---|---|---|---|---:|
| V01 | 1–9 | `64aba130a7d72206cf7d351d888e8ea3c2778db7` | [reading](../readings/HNL_V01_DEEP_READING.md), [checkpoint](../checkpoints/HNL_V01_CHECKPOINT.md) | 110 of 144 |
| V02 | 10–18 | `84de63ccd9a168dcbe7d5d6b0dfa394047b2e86d` | [reading](../readings/HNL_V02_DEEP_READING.md), [checkpoint](../checkpoints/HNL_V02_CHECKPOINT.md) | 89 |
| V03 | 19–27 | `b4ff9fca8438fbb047f73d9e7b5a220260a0e21c` | [reading](../readings/HNL_V03_DEEP_READING.md), [checkpoint](../checkpoints/HNL_V03_CHECKPOINT.md) | 109 |
| V04 | 28–36 | `cb85484a2fac99836330b793a097daec89cc7b8b` | [reading](../readings/HNL_V04_DEEP_READING.md), [checkpoint](../checkpoints/HNL_V04_CHECKPOINT.md) | 87 |
| V05 | 37–45 | `57dd1d13f1c175d3a1b490ba7ce0731ef972ef56` | [reading](../readings/HNL_V05_DEEP_READING.md), [checkpoint](../checkpoints/HNL_V05_CHECKPOINT.md) | 96 |
| V06 | 46–54 | `d1fd437ae10585cbce94f0e84775a9d90fe37139` | [reading](../readings/HNL_V06_DEEP_READING.md), [checkpoint](../checkpoints/HNL_V06_CHECKPOINT.md) | 83 |
| V07 | 55–63 | `b82f11dffa87cae92135c4815a46ed2bc6122a1b` | [reading](../readings/HNL_V07_DEEP_READING.md), [checkpoint](../checkpoints/HNL_V07_CHECKPOINT.md) | 105 |
| V08 | 64–72 | `1f8aac5344e472b6322ad810823b845e12818550` | [reading](../readings/HNL_V08_DEEP_READING.md), [checkpoint](../checkpoints/HNL_V08_CHECKPOINT.md) | 103 |
| V09 | 73–81 | `e1f29772cd826c1ecf21f0b96a36c8c976664080` | [reading](../readings/HNL_V09_DEEP_READING.md), [checkpoint](../checkpoints/HNL_V09_CHECKPOINT.md) | 105 |
| V10 | 82–90 | `3e1c6356ece8f9e4da26b9c9a74e7e8d6a221694` | [reading](../readings/HNL_V10_DEEP_READING.md), [checkpoint](../checkpoints/HNL_V10_CHECKPOINT.md) | 111 |
| V11 | 91–99 | `5e66c8e79d9f188b0c0e501c923b57bd3d32272e` | [reading](../readings/HNL_V11_DEEP_READING.md), [checkpoint](../checkpoints/HNL_V11_CHECKPOINT.md) | 109 |
| V12 | 100–108 | `736665a2f8b932da8dd9b170b61eea14e1561b76` | [reading](../readings/HNL_V12_DEEP_READING.md), [checkpoint](../checkpoints/HNL_V12_CHECKPOINT.md) | 104 |
| V13 | 109–117 | `a841b34f9fbc51196e09018baaa946b34e081c9a` | [reading](../readings/HNL_V13_DEEP_READING.md), [checkpoint](../checkpoints/HNL_V13_CHECKPOINT.md) | 104 |
| V14 | 118–126 | `41ac20b7ff75f82b2f27e874fd35d4e1a796ee95` | [reading](../readings/HNL_V14_DEEP_READING.md), [checkpoint](../checkpoints/HNL_V14_CHECKPOINT.md) | 111 |
| V15 | 127–135 | `985da42cfc76dd687e40e667a2caa0300654741d` | [reading](../readings/HNL_V15_DEEP_READING.md), [checkpoint](../checkpoints/HNL_V15_CHECKPOINT.md) | 109 |
| All | 135 | | | 1,535 of 2,160 |

Three semantic checkpoints read the volumes together: after [V05](../checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md) (`c6722070fcc6aa49011359c3399f4f10a2586deb`), after [V10](../checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md) (`717ee41679e3872718ea644a30b8718f90ef408d`) and after [V15](../checkpoints/HNL_SEMANTIC_CHECKPOINT_V15.md) (`c49b264d2e5a24b0bc74a3b8448b897b45710f25`). All three passed with amendments.

Accepted readings were not rewritten. Five carry a dated erratum at the head (V01, V02, V10, V12, V13), as do the semantic checkpoints after V10 and V15. Where a later page corrected an older statement, the last revision row of the ledger holds.

## 5. Forecasts and other freezes

**During the reading.** Forty-three forecasts were frozen in V01 to V05, each before the pages that could decide it were opened, with a reservation for V01: when the first two were frozen the opening page of chapter 2 had been seen, and the later ones followed the contents page with the titles of all nine chapters. Eleven were supported, one partly supported, thirteen contradicted; ten met no occasion, one stayed unresolved, and seven were withdrawn before exposure. Six of those that held forecast an absence and earn little credit, and the sixteen of V01 were judged by the principal who had made them. The register stands in the claim ledgers for [V01 to V05](../HNL_CLAIM_REVISION_LEDGER.md) and [V06 to V10](../HNL_CLAIM_REVISION_LEDGER_V06_V10.md).

**From V06 on** a volume question took the place of forecasts. From V11 to V15 principal and specialist answered it separately, in writing, before either file was opened. Of 45 chapters 26 were answered alike and 10 differently; in 9 the specialist did not decide.

**For the models.** V15 and chapters 56, 78, 81 and 122 were withheld. Evidence maps, models and registers of predictions were frozen at `ab01c3da5239f4e949220ac9f9dc65fe4e419f03`, before the test, and have not been changed since.

The withholding rests on instruction and on a later look at what each context had opened. It is not a technical seal.

## 6. Who read, reviewed and tested

All roles were filled by contexts of one family of language models.

| Role | Work | What it had seen before |
|---|---|---|
| Principal | Opened every image; wrote every chapter reading and the account of each volume. One role, carried by successive contexts of about one chapter each; it does not count as several readers | Its own accepted readings and records up to that page |
| Specialist for each volume | One question for all nine chapters, on a selection of pages; from V07 on it received the page numbers without comment from the page plan of the critical reviewer | No file of the principal for the volume |
| Critical reviewer for each volume | Own observations on a selection of pages first, then a challenge of the draft; closure review by a fresh context from V02 on | Nothing of the draft before its own observations were saved |
| Four contexts for each semantic checkpoint | Claims, people, records, text | No part in any volume |
| Author and reviewer of each study, portrait and the synthesis | [Acceptance record](HNL_ACCEPTANCE_RECORD.md) | No part in the reading; the reviewer first the document alone |
| Reader of the comparison | The five studies and portraits against one another and against the checkpoint after V15; the synthesis was not part of it | None of them |
| Authors and reviewers of the models | Evidence maps, models, registers | V01 to V14 without four chapters |
| Contexts of the test | Situations and key, a check of both, six sets of answers, two judges, an adjudicator, register, counts, a review | Each its own part; the judges did not know which answer came from the model |

The fifteen critical reviews raised 734 challenges, fifteen of them blocking. All fifteen were adopted, three challenges were rejected with a reason from the page, and none is open. The closure reviews added 269 items, none blocking.

**Dimensions with an independent specialist.** Stated principles against conduct in V02, V06 and V11; the sequence of a meal and its purpose in V01, V07 and V14; directed relationships in V04, V08 and V13; Japanese expression in V03, V09 and V15; the working day in V05 and V10, there with money, rank and home; page form in V07 and V12. The working day has had no independent reader after chapter 90 and has the thinnest record. Venues, home and marriage have had none of their own; in V10 home was examined only for what is shown of it before the order. Few places return, so that little can be argued about them.

## 7. Claims, questions, people

| Record | State after V15 |
|---|---|
| Claims | 25: four SUPPORTED, three SUPPORTED AS A TENDENCY, one divided between these two, two HYPOTHESIS, nine DESCRIPTION, six RETIRED. None is new after V10 |
| Revisions | 102 rows |
| Questions | 18, none open. The two that were handed on are answered in the [study of Hiroshi and Kawaguchi](../studies/HNL_HIROSHI_KAWAGUCHI_RELATIONSHIP_STUDY.md) (HNL-Q0016) and in the [synthesis](../studies/HNL_INTEGRATED_SERIES_SYNTHESIS.md) (HNL-Q0015). Points without a number that stay open, among them why he is silent, stand in the [checkpoint after V15](../checkpoints/HNL_SEMANTIC_CHECKPOINT_V15.md#14-what-stays-open) |
| People and relationships | 16 people; 138 states, 109 knowledge records, 171 directed edges, 158 samples of expression and ordinary life |
| Meals and form | 135 meals, each compared by the same questions; 73 stated principles, 30 venues, 40 records of form, 35 depicted foods |

The [final standing of the claims](../checkpoints/HNL_SEMANTIC_CHECKPOINT_V15.md#31-final-standing) names for each its best counterexample. **Order of authority:** where two texts differ the printed page decides; after it come the last revision row, the semantic checkpoint after V15 with its errata, the reading, and last the volume checkpoint.

**Qualification.** The [records](../HNL_PERSON_RELATIONSHIP_LEDGER_V11_V15.md#qualification-records-of-the-closeout) close the assessment of all sixteen people for these volumes.

| Outcome | People |
|---|---|
| COMPLETE_AT_BOUNDARY, with a portrait | Hiroshi Nohara, Kawaguchi, Shisugi Haruka |
| DEFERRED_EVIDENCE, no portrait | Misae, Shinnosuke, the department head, the waitress of Hiroshi's schooldays, Himawari, Yūtarō, Takagiri, Wakai, Kusaka, Akushion, the former owner of the Okinawan soba shop, Yoshio, Sayaka |

The [record of each person](../checkpoints/HNL_SEMANTIC_CHECKPOINT_V15.md#42-final-records) gives the evidence, the gaps and what would reopen it. For the thirteen nothing within the supplied volumes would.

## 8. Products and acceptance

| Product | Written and tested by | Verdict |
|---|---|---|
| Fifteen readings with checkpoints | Principal; specialist, critical reviewer, closure reviewer | Accepted |
| Three semantic checkpoints | Four contexts each | Passed with amendments |
| [Portrait of Hiroshi Nohara](../studies/HNL_HIROSHI_NOHARA_MONOGRAPH.md), with the study of his stated way | One author, one reviewer | Self-containment PASS; fidelity PASS after listed changes |
| [Portrait of Kawaguchi](../studies/HNL_KAWAGUCHI_MONOGRAPH.md) | The same | The same |
| [Portrait of Shisugi Haruka](../studies/HNL_SHISUGI_HARUKA_MONOGRAPH.md) | The same | The same |
| [Study of Hiroshi and Kawaguchi](../studies/HNL_HIROSHI_KAWAGUCHI_RELATIONSHIP_STUDY.md) | The same | Accepted after listed changes |
| [Analysis of Japanese expression and page form](../studies/HNL_JAPANESE_EXPRESSION_AND_PAGE_FORM_ANALYSIS.md) | The same | Accepted after listed changes |
| [Integrated synthesis](../studies/HNL_INTEGRATED_SERIES_SYNTHESIS.md) | The same | Argument, fidelity and self-containment accepted after listed changes |
| Evidence maps, models and registers of predictions for three people | One author and one reviewer each; the evidence for Hiroshi was gathered by further contexts | Frozen before the test; not current |
| Validation records for [Hiroshi](../reconstruction/HNL_HIROSHI_VALIDATION.md), [Kawaguchi](../reconstruction/HNL_KAWAGUCHI_VALIDATION.md), [Haruka](../reconstruction/HNL_HARUKA_VALIDATION.md) | Contexts of the test, one reviewer | Accepted; no model better than a routine expectation |

No product passed its first review. Verdicts, repairs and what no review covered stand in the [acceptance record](HNL_ACCEPTANCE_RECORD.md).

**Duties without a document of their own.** Character and choice, working life, the choice of a lunch, depicted food and places, and home and marriage are sections of the synthesis. Each says there which independent evidence is missing. The study of the code of conduct is a chapter of the portrait of Hiroshi, because no independent reader had coded the return of a principle.

**Convergence.** A reader who had taken no part compared the five studies and portraits with one another and with the semantic checkpoint after V15. No central statement contradicts another. Fifteen contradictions of detail were found, four of them material, and corrected ([record](HNL_ACCEPTANCE_RECORD.md#comparison-of-the-products)). The synthesis was not part of this comparison. Its own reviewer compared it afterwards with the five, with the checkpoint and with the record of the comparison, and found four more contradictions of detail, which were corrected.

## 9. Test of the models

Three authors wrote an evidence map, a model and a register of fifteen predictions each, for Hiroshi, Kawaguchi and Haruka. They had V01 to V14 without chapters 56, 78, 81 and 122. After the freeze sixty-two situations from V15 and these four chapters were described without their outcomes. Each was answered by the author of the model and by a reader who knew one page about the series, and judged by two judges who did not know which answer was which ([record](HNL_ACCEPTANCE_RECORD.md#test-of-the-reconstruction-models)).

| Person | Situations | Able to tell the answers apart | Model better | Routine better | No difference |
|---|---:|---:|---:|---:|---:|
| [Hiroshi Nohara](../reconstruction/HNL_HIROSHI_VALIDATION.md) | 26 | 10 | 1 | 2 | 7 |
| [Kawaguchi](../reconstruction/HNL_KAWAGUCHI_VALIDATION.md) | 23 | 18 | 4 | 6 | 8 |
| [Haruka](../reconstruction/HNL_HARUKA_VALIDATION.md) | 13 | 11 | 3 | 5 | 1 |

For Haruka two of the eleven pairs allow no comparison. None of the forty-five predictions of the registers succeeded where the routine would have failed. The result is negative for all three. The numbers are small, and they show neither an advantage nor a disadvantage of the models. The situations were chosen by a context that knew the outcomes. Chapters 56, 78, 81 and 122 are the weaker evidence, because claims that had been formed with them in view were known to the authors of the models. It is a result about these models and this test and does not say that the people of this comic are without character. The portraits are not refuted by it, since they claim tendencies and reasons and no forecasts, and they are not supported by it either.

**Readiness: NOT_READY** for all three. The frozen models are kept as they are. Each validation record lists what a next version should change; the thirteen test chapters can no longer test such a version, and the supply holds no others. No capability has been graded. That is the task of the designated evaluator.

## 10. Architecture

The architecture was reviewed after V01 and at each semantic checkpoint; this section is the review before the release. The order of the dependent work was reading, checkpoints, studies and portraits, comparison, synthesis. It was kept with one exception: the first version of the synthesis was written before the comparison was finished, and the results of the comparison were entered in its revision. The models do not depend on the portraits, studies or synthesis, and none of these uses a model or a result of the test. No product was found to rest on a retired claim.

Method 1.4 and architecture 1.7 are in force. A volume added later needs its own witness row, a new authorization and, for the models, a decision before it is opened on what is withheld.

## 11. Defects and limits

1. **One family of models.** Readers, reviewers, authors and judges may share the same blind spots. No person has checked the Japanese or the English.
2. **Pages with one reader.** Of the 2,160 story pages 601 have been seen at full size by the principal alone, 28 per cent. The [annex](#annex-story-pages-with-one-reader) names them. The figure 625, or 29 per cent, in the semantic checkpoint counts only second readers within the same volume. In chapter 4 only half of the pages have a second reader. From V07 on the pages of the specialist were taken from the plan of the critical reviewer, so that the two did not choose independently of each other what they looked at. Covers, contents, leaves and end matter rest on the principal almost entirely.
3. **Settled answers are no confirmation.** Where principal and specialist differed in V11 to V15, the settled answer follows the principal in all chapters but one.
4. **Counts by one coder.** The twenty misjudgements of HNL-C0003 were tested on the pages of six chapters. The occasions of the stated principles were coded by the principal except in V06 and V11, and the purposes of lunches in V11 to V13 were coded from the records.
5. **Only one mind is printed.** The comic prints Hiroshi's thoughts and hardly anybody else's. What the products say about his silence cannot be compared with the silence of others.
6. **Late single events.** Several findings turn on chapters 112, 130, 132 and 135. They stand near the end of the supply, so that nothing shows whether they begin something.
7. **The image limit.** The rule of the architecture allows a context about sixteen page images, the length of a chapter; the instructions for the run named about fifteen. A context of the principal opened the sixteen pages of its chapter. In the work on the models two authors came to sixteen. Three reviewers came to seventeen, which is more than either allows. No page was reduced below its native size to stay within the limit.
8. **Two interruptions.** A restart of the machine interrupted V07 after its draft and both reviews, and an expired sign-in V11 before its closure review. Nothing written was lost, and the missing steps were made afterwards.
9. **Small departures from procedure** are named in section 1 of each volume checkpoint: a file read out of order, a status command, a page opened in place of another.
10. **Printings.** The images of V02, V05 to V11 and V13 come from later printings, all of 26 August 2025. What these may have changed is unknown.
11. **Last corrections.** The listed changes after each second look, the entries of the comparison and the four records of the freeze were compared with their sources by the context that put the records together and by script. An independent reader compared this closeout and the handoff with the accepted texts and the working files and found twenty-eight points, nine of them material; all were corrected, and the same reader looked at the corrected text. After the last corrections had been entered, none of the studies, the portraits or the synthesis was read again as a whole.
12. **Private material exists once.** The notes of the readers and reviewers and the material of the test lie only in a private folder on the machine of the run.

## 12. Debts

| No. | What is owed | By whom | When |
|---|---|---|---|
| F1 | Push of the branch, one pull request, the audit of its exact head | Owner | Next |
| F2 | A second copy of the private notes and digests | Owner | Before the machine is cleaned |
| F3 | Blind reading, comparison, final versions | A second crew of the owner's choice; for the reading by the [neutral baseline](HNL_BLIND_CREW_BASELINE.md) alone, for the comparison by the [handoff](HNL_SECOND_CREW_HANDOFF.md) | After its appointment |
| F4 | A check of the Japanese by a person | Owner | Before anything is called final |
| F5 | A second reader for the 601 pages of the annex | Second crew; its own reading of all pages pays this debt | With F3 |
| F6 | A second coding of the twenty misjudgements, of the general rules offered to juniors, and of the working day after chapter 90 | Second crew | With F3 |
| F7 | A new version of the models with chapters that nobody has seen | Whoever is authorized to read a later volume; the forecasts come before it is opened | At a new volume |
| F8 | Reassessment of the thirteen people without a portrait | The next author who has new evidence | At a new volume |
| F9 | Release of the evaluation hold in the entrypoint | Whoever records the final acceptance | When the blind second reading and its comparison with the first (F3) are accepted as the independent audit, its material corrections are made, and the final products and the character evidence that depends on them are accepted and integrated into `main` |

None of these debts is a known false statement left standing.

## 13. Validation, push and audit

Before each commit of project work the whitespace check, the preflight for the route `series/hiroshi-noharas-lunch` and `prepare_commit.py --check` were run on the staged index and passed. They test form, links, identities and the state of the run. They do not test whether an analysis is right.

**Nothing of this pass has been pushed.** The last pushed state of `series/hiroshi-noharas-lunch` is `dd49b530c`, from before the run. It is an ancestor of the frozen commit, so that an ordinary push is possible. The run has opened no pull request, and no `Repository integration audit` has been run, so that there is no result. The frozen commit contains `main` as of `c5174f3ec8a9e00e6c2d9d1eece95210a9414045`.

Not done, and not claimed: publication, a second crew, a check by a person, a grade of any model, entries in the registers of characters or reconstruction, any volume after V15.

## Annex: story pages with one reader

The list gives chapter and image. It counts the pages that no specialist, reviewer or analyst of a semantic checkpoint has opened at full size. Authors and reviewers of the later products have opened some of them since, for single statements; these openings are not counted, because they started from the accepted readings. Every page of chapters 6 and 125 has a second reader.

| Volume | Pages | Chapter: images |
|---|---:|---|
| V01 | 28 | 1: i0005, i0009; 2: i0022, i0024–0025; 3: i0039, i0041, i0046, i0048–0049; 4: i0056–0063; 5: i0072–0073; 7: i0104, i0108; 8: i0118–0119, i0125, i0128–0129; 9: i0133 |
| V02 | 55 | 10: i0005, i0009–0010, i0012–0013, i0016–0017, i0019; 11: i0023, i0026–0028, i0031–0032, i0034; 12: i0040, i0045–0048, i0051–0052; 13: i0059–0060, i0062–0063, i0067, i0069; 14: i0077–0078, i0080, i0084–0087; 15: i0089, i0097–0098, i0102; 16: i0111, i0116–0119; 17: i0126, i0129, i0132, i0134, i0137; 18: i0145–0150 |
| V03 | 35 | 19: i0005, i0012–0015, i0018; 20: i0021, i0026–0027, i0031–0032; 21: i0039, i0046, i0048; 22: i0055, i0060, i0066; 23: i0073, i0078, i0080, i0083, i0086; 24: i0096–0097, i0099; 25: i0107, i0118–0119, i0121; 26: i0130–0132; 27: i0145, i0150–0151 |
| V04 | 55 | 28: i0005–0009, i0013; 29: i0024–0028, i0030–0031; 30: i0039, i0044, i0046–0051; 31: i0055, i0058, i0060–0061, i0063, i0066, i0068; 32: i0073–0075, i0083–0085; 33: i0089–0093, i0096, i0098; 34: i0108, i0111–0117; 35: i0123–0124, i0135–0136; 36: i0142–0143 |
| V05 | 43 | 37: i0010–0013, i0015; 38: i0024, i0026–0029, i0031; 39: i0044–0047, i0050; 40: i0056, i0058–0059, i0062, i0066–0068; 41: i0078–0079, i0082–0085; 42: i0095, i0098, i0100–0101; 43: i0112–0116; 44: i0128–0129; 45: i0142–0143, i0148 |
| V06 | 57 | 46: i0007, i0012–0018; 47: i0023, i0025, i0035; 48: i0040, i0042, i0046–0051; 49: i0056, i0060, i0063, i0065–0068; 50: i0078, i0080–0084, i0086–0087; 51: i0090–0092, i0094, i0097; 52: i0107–0109, i0117, i0121; 53: i0123, i0129, i0131–0134; 54: i0142–0144, i0146–0149 |
| V07 | 39 | 55: i0005, i0007–0008, i0013–0016; 56: i0021–0022, i0025, i0031–0033; 57: i0039, i0049–0050; 58: i0055, i0063; 59: i0079, i0082, i0084–0085, i0087; 60: i0089–0092, i0101; 61: i0108, i0118–0120; 62: i0124, i0126, i0134; 63: i0141, i0143, i0146, i0150 |
| V08 | 40 | 64: i0008–0009, i0013, i0015, i0017; 65: i0021–0022, i0030–0031; 66: i0039, i0047–0051; 67: i0055, i0059–0062; 68: i0075, i0078, i0081–0082; 69: i0090, i0093–0097; 70: i0107, i0110–0111; 71: i0123, i0126, i0131, i0133; 72: i0146–0148 |
| V09 | 39 | 73: i0007, i0010, i0012, i0014–0015; 74: i0021, i0023, i0025–0026, i0030; 75: i0039, i0042, i0045, i0048, i0051; 76: i0056, i0060, i0062–0063; 77: i0074–0075, i0082–0083; 78: i0095–0097, i0099; 79: i0108, i0112–0114, i0116; 80: i0127, i0129; 81: i0143–0147 |
| V10 | 28 | 82: i0006, i0010–0011, i0013–0014; 83: i0023–0025, i0030–0031; 84: i0040–0041; 85: i0057–0058, i0064; 86: i0084; 87: i0091, i0097–0098; 88: i0111, i0116–0117; 89: i0125, i0127–0128, i0130; 90: i0148–0149 |
| V11 | 35 | 91: i0010, i0012–0015; 92: i0024, i0026, i0032, i0034; 93: i0044, i0046–0049; 94: i0057, i0060, i0062; 95: i0074, i0077, i0080–0081; 96: i0096–0097, i0100–0101; 97: i0108, i0117, i0119; 98: i0124–0125, i0128–0129; 99: i0145, i0148, i0150 |
| V12 | 40 | 100: i0006–0008, i0010; 101: i0022–0024, i0026, i0028; 102: i0040, i0044, i0046–0047, i0049; 103: i0060–0061, i0064–0065; 104: i0074–0075, i0079, i0083–0084; 105: i0093, i0095, i0098–0100; 106: i0107–0108, i0110–0111, i0118–0119; 107: i0126, i0128, i0133; 108: i0141, i0143, i0145 |
| V13 | 39 | 109: i0006, i0012–0013, i0016–0017; 110: i0024, i0029–0031, i0033; 111: i0041, i0044, i0046, i0049–0052; 112: i0055, i0062, i0065–0066; 113: i0073–0074, i0084–0085; 114: i0091–0092, i0097–0098; 115: i0118–0119; 116: i0126, i0134–0136; 117: i0139, i0141–0142, i0148 |
| V14 | 33 | 118: i0005, i0010–0013, i0017; 119: i0021, i0029, i0032; 120: i0039, i0042, i0044–0045; 121: i0055, i0065–0067; 122: i0075, i0079, i0083; 123: i0089, i0093, i0095, i0098, i0100; 124: i0113, i0117; 126: i0140, i0142, i0146–0147, i0150–0151 |
| V15 | 35 | 127: i0008, i0010–0011, i0015, i0018; 128: i0021, i0029–0030, i0034; 129: i0039–0040, i0045, i0048, i0052; 130: i0063; 131: i0073, i0075, i0081–0083; 132: i0089, i0092, i0099, i0101; 133: i0107, i0111–0112, i0118; 134: i0123, i0126, i0131–0132, i0134; 135: i0148–0149 |
| All | 601 | |
