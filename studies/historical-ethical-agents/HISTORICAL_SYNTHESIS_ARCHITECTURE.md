---
study_id: historical-ethical-agents
artifact_id: HEA-ARCHITECTURE
artifact_type: synthesis_architecture
scope: HISTORICAL_CORPUS_ARCHITECTURE
generation: HEA-V1
version: "1.2"
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
canonical_home: studies/historical-ethical-agents/HISTORICAL_SYNTHESIS_ARCHITECTURE.md
---

# Historical corpus architecture

This document says where historical evidence goes, what depends on what, and when a stage is finished. The [research method](HISTORICAL_RESEARCH_METHOD.md) says how sources are read. The [entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md) says where the work stands.

## 1. Purpose and boundary

The corpus exists to support ethical comparison that a historian or philosopher could check. Its dossiers must be worth reading by someone who never looks at a PACTRIH score. The [PACTRIH study](../pactrih-ethical-topology/README.md) keeps the constructs, the published dataset and the atlas. This study keeps the history. Nothing here is a second copy of a score, and a PACTRIH score is never evidence here.

**Why a separate folder.** PACTRIH has a recurring assessor, and months of historical research on the same branch would block that work. Research here carries no score, so it can be merged without the controls for scores.

**In scope:** the 23 people in the [subject registry](registry/subjects.jsonl). **Out of scope:** fictional characters, factions, living persons, and any new subject without the owner's authorization. An authorized person first gets a line in the registry and in the [matrix](RESEARCH_MATRIX.md).

## 2. Layout and responsibilities

| Path | Responsibility | State |
| --- | --- | --- |
| `CURRENT_STATE_AND_CORPUS_MAP.md` | Sole entrypoint: state, routes, next work, checkpoint | Mutable |
| `HISTORICAL_RESEARCH_METHOD.md` | How sources are read and claims are made | Versioned |
| `HISTORICAL_SYNTHESIS_ARCHITECTURE.md` | This document | Versioned |
| `HISTORICAL_ASSESSMENT_PROTOCOL.md` | Eligibility, independent scoring and correction. Draft until adopted | Versioned |
| `HISTORICAL_READING_PROCEDURE.md` | How a person is described on the seven questions without numbers. Allowed for two people first | Versioned |
| `HISTORICAL_COMPARISON.md` | What the dossiers show when they are read together. No scores and no ranking | Written once all dossiers are closed |
| `registry/subjects.jsonl` | One line per person: names, dates, units considered, link to an inherited dataset row, stage reached | Mutable; IDs permanent |
| `governance/OWNER_DECISIONS.md` | Decisions only the owner can make, with consequences | Mutable |
| `governance/PROPOSED_SCORING_RULES.md` | Full wording of two rules for scores that the owner is asked about (D7 and D9). Draft until the owner decides | Versioned |
| `governance/METHOD_QUESTIONS.md` | Construct and method ambiguities the evidence exposes, and who settles each | Append, then resolve in place |
| `governance/METHOD_REVIEW_*.md` | Reviews of the method and the draft protocol by separate contexts, and the responses | Fixed once written |
| `governance/READING_DRY_RUN.md` | The trial of the reading procedure on an invented person, with the text that came out of it | Fixed once written |
| `governance/TESTS_OF_THE_CHECKS.md` | How far the checks can be trusted | Mutable |
| `governance/NAMES.md` | Each person's name compared with a library's list | Mutable |
| `LEGACY_REVIEW_REGISTER.md`, `CANDIDATE_REGISTER.md` | For the eight inherited rows and the 15 new people: what the evidence could support and what is missing | Mutable. The integrator enters a change by hand, from files 06 |
| `CROSS_MODEL_HANDOFF.md` | Which people could serve as test cases elsewhere, and how each has been exposed | Mutable. The integrator enters a change by hand |
| `governance/EXPANSION_PLAN.md` | Later subjects and coverage gaps | Mutable |
| `RESEARCH_MATRIX.md` | Subjects against units, sources, audit and readiness | Mutable |
| `subjects/<slug>/` | One dossier per person | See below |

Each dossier has six files, and a seventh for a reading in words where the owner allows one ([D2](governance/OWNER_DECISIONS.md#d2-first-part-readings-in-words)).

| File | Responsibility | `artifact_type` |
| --- | --- | --- |
| `01_SOURCE_BASIS.md` | Identity and scope, source records and criticism, witness families, access gaps | `historical_source_basis` |
| `02_SOURCE_READINGS.md` | Chronology, readings of texts and records, decision episodes, competing accounts | `historical_source_reading` |
| `03_EVIDENCE_LEDGER.jsonl` | Material claims with locators, contrary evidence and revision history | — |
| `04_INDEPENDENT_AUDIT.md` | In parts, in the order of the work: the auditor's own reading, the findings, their resolution, the closing check, and each later check or reading | `historical_audit` |
| `05_MONOGRAPH.md` | Integrated historical and intellectual argument | `historical_monograph` |
| `06_READINESS.md` | What the evidence can support, by unit and construct, and what would change that | `historical_readiness` |
| `07_READING_IN_WORDS.md` | What the person did on each axis, without numbers or words of level, under the [reading procedure](HISTORICAL_READING_PROCEDURE.md) | `historical_reading_in_words` |

No empty file is created in advance. A dossier appears when its research begins, and takes its layout from a closed one, for example [Ashoka](subjects/ashoka/01_SOURCE_BASIS.md).

## 3. Source model

Sources are texts, inscriptions, recordings and official records in public archives and libraries. They stay outside Git. The dossier's source basis is the inventory, and each entry gives the edition, access grade and witness family. A source has no single "canon" status. Its weight depends on the claim, as the method's Section 2.5 sets out.

**Contradictions** between sources are kept. The readings state both accounts, the ledger records the contrary evidence, and the synthesis says which is better supported or leaves the question open.

## 4. Order of work

```text
source basis ──> readings + ledger ──> independent audit ──> monograph + readiness record
                                                                      │
                                                                      v
                                          closing check ──> readers of what was changed ──> readers of files 06 and 05
                                                                      │
                                                                      v
                                                               closed dossier
                                                                      │
              owner's decisions, trials, adopted protocol ────────────┤
                                                                      v
        two screeners ──> evidence packet ──> packet checker ──> two scorers ──> adjudicator
                                                                      │
                                                                      v
                                                            judgments sealed and published
                                                                      │
                              inherited values opened only here ──────┤
                                                                      v
                                               PACTRIH release PR, merged by the owner
```

- The audit begins before the auditor sees the readings, as the method's Section 9 requires.
- A monograph is written from audited claims. A claim added while it is written is marked `NOT_AUDITED` in the ledger, and with a dagger in the monograph, until a check has opened it.
- A dossier can be published before anyone is scored, and may never lead to a score.
- A reading in words (file 07) can follow a closed dossier where the owner allows it. It does not wait for what numbers need: descriptions of the levels, trials, and changes to the PACTRIH tools.
- Cross-subject comparison waits until the dossiers it uses are closed.

## 5. Reading contract

The working unit is the set of sources on one person. Within it, evidence is ordered by date, and later reports about earlier events are marked as such. The repository's rules for reading a story in order, without knowing its end, do not apply. Its rules that readers work independently do.

The repository lets a project start only when a method, an architecture, an entrypoint and the first records exist. They existed before the first dossier. Its lock on reading stories stays `CLOSED`, because none is read here. The entrypoint records a separate `historical_research` state.

## 6. Execution

| Lane | [Reasoning class](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md#2-stable-reasoning-classes) | Duty | Must not see |
| --- | --- | --- | --- |
| Research | `SUBSTANTIVE_ANALYSIS` | Files 01–03 | Published PACTRIH numbers, atlas descriptions, draft rubrics |
| Audit | `SUBSTANTIVE_ANALYSIS` | File 04 | The same, and files 01–03 until its own observations are written |
| Synthesis | `DEEP_SYNTHESIS` | Files 05–06, ledger corrections | The same |
| Closing check, and each further check | `SUBSTANTIVE_ANALYSIS` | A new part at the end of file 04, with corrections in the other files | The same |
| Sorter of the corrections, two readers of file 06, two editorial readers, readers who test claims before they are used | `SUBSTANTIVE_ANALYSIS` | As Sections 9 and 14 of the method say | The same |
| Source-rights repair | `SUBSTANTIVE_ANALYSIS` | Until 2 January 2027 it took claims off books that private persons had put online. Then it read that evidence again and put it back. A second context tests every changed claim at the page, and a third compares what the second has worded | The same |
| Screeners, packet checker, scorers, adjudicator | `PREMIUM_QUALITY_FIRST` | As the assessment protocol says. None of them has worked on that person or on that protocol before | As that protocol says |
| Integrator | `DEEP_SYNTHESIS` | Method, registry, matrix, cross-subject questions, acceptance | The old numbers of the eight inherited rows, until independent judgments are sealed. It has been told those of row 95, so another context prepares that packet ([register](LEGACY_REVIEW_REGISTER.md)) |

Each lane is a separate execution context. This follows the repository's rule on [reading by several agents](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#41-multi-agent-source-reading). A subject with a large archive or several languages may get a second research or audit context. The audit file records the contexts actually used.

Lanes write only their own dossier files. Shared files are written by the integrator alone.

## 7. Revision

| Change | Route |
| --- | --- |
| Wrong locator, date or quotation | Correct the ledger line, keep the old wording in `revision`, and fix files 02, 05 and 06 in the same change |
| New evidence changes a claim | The same |
| A unit's boundary was wrong | New unit ID. The old one stays in the registry with the reason |
| Evidence already used for a score changes | Evidence review under the assessment protocol. No score moves by itself |
| The method changes | New version, with a note on which dossiers used the old one |

## 8. Completion gates

1. **Researched:** files 01–03 complete.
2. **Audited:** file 04 complete, each finding answered.
3. **Integrated:** files 05–06 complete and checked against Section 13 of the method.
4. **Closed:** the closing check and the further readings in Section 9 of the method are done, no more than one claim in ten carries wording that only its writer has read, and the registry gives each unit one of the statuses listed in the [matrix](RESEARCH_MATRIX.md#units).
5. **Assessed in numbers:** only under the adopted protocol.
6. **Score published:** only by the owner's merge of a PACTRIH release.

None of these six names is used for another.

## 9. Responsibility matrix

Section 2 says where each finding stands. An ambiguity in a construct, noted in file 06, goes on to `governance/METHOD_QUESTIONS.md`, and from there to the protocol or to the shared-rubric project.

## 10. Neighbouring agents

- **PACTRIH assessor.** The entrypoint declares an evaluation hold over the whole study, so its queue leaves these subjects out. Its list of files without a case would still name some of them, until one more line is added ([decision D5](governance/OWNER_DECISIONS.md#d5-character-agents)). Its protocol also excludes historical people. It must not ingest these files.
- **Reconstruction evaluator.** The same hold applies.
- **Character discovery agent.** A hold does not affect discovery, and these people are not characters. Since 2 January 2027 a line in that agent's policy excludes the root ([decision D5](governance/OWNER_DECISIONS.md#d5-character-agents)).
- **Shared-rubric project.** Its drafts are not read or used here. Construct questions go to [method questions](governance/METHOD_QUESTIONS.md), marked with the subjects that exposed them, so those subjects are not later presented as unseen test cases.

## 11. Amendment

Add a file type or ledger only when a kind of finding recurs across several subjects and has no home here. Record the change in the entrypoint.
