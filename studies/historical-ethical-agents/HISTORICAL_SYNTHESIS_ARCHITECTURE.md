---
study_id: historical-ethical-agents
artifact_id: HEA-ARCHITECTURE
artifact_type: synthesis_architecture
scope: HISTORICAL_CORPUS_ARCHITECTURE
generation: HEA-V1
version: "1.1"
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

**Why a separate root.** Three practical reasons favour one over a folder inside PACTRIH. The recurring PACTRIH assessor shares its branch with any other work on that study, and the two may not proceed at once, so months of historical research would block it. A project-wide evaluation hold is declared per registered root, and this study needs one. Research here carries no score, so it can be reviewed and merged without passing through the paths reserved for score releases.

**In scope:** the 23 people in the [subject registry](registry/subjects.jsonl). **Out of scope:** fictional characters, factions, living persons, the proposed New Testament project, and any new subject without the owner's authorization.

## 2. Layout and responsibilities

| Path | Responsibility | State |
| --- | --- | --- |
| `CURRENT_STATE_AND_CORPUS_MAP.md` | Sole entrypoint: state, routes, next work, checkpoint | Mutable |
| `HISTORICAL_RESEARCH_METHOD.md` | How sources are read and claims are made | Versioned |
| `HISTORICAL_SYNTHESIS_ARCHITECTURE.md` | This document | Versioned |
| `HISTORICAL_ASSESSMENT_PROTOCOL.md` | Eligibility, independent scoring and correction. Draft until adopted | Versioned |
| `registry/subjects.jsonl` | One line per person: names, dates, units considered, link to an inherited dataset row, stage reached | Mutable; IDs permanent |
| `governance/OWNER_DECISIONS.md` | Decisions only the owner can make, with consequences | Mutable |
| `governance/METHOD_QUESTIONS.md` | Construct and method ambiguities the evidence exposes | Append, then resolve in place |
| `governance/EXPANSION_PLAN.md` | Later subjects and coverage gaps | Mutable |
| `RESEARCH_MATRIX.md` | Subjects against units, sources, audit and readiness | Mutable |
| `subjects/<slug>/` | One dossier per person | See below |

Each dossier has six files.

| File | Responsibility | `artifact_type` |
| --- | --- | --- |
| `01_SOURCE_BASIS.md` | Identity and scope, source records and criticism, witness families, access gaps | `historical_source_basis` |
| `02_SOURCE_READINGS.md` | Chronology, readings of texts and records, decision episodes, competing accounts | `historical_source_reading` |
| `03_EVIDENCE_LEDGER.jsonl` | Material claims with locators, contrary evidence and revision history | — |
| `04_INDEPENDENT_AUDIT.md` | The auditor's own observations, findings and their resolution | `historical_audit` |
| `05_MONOGRAPH.md` | Integrated historical and intellectual argument | `historical_monograph` |
| `06_READINESS.md` | What the evidence can support, by unit and construct, and what would change that | `historical_readiness` |

No empty file is created in advance. A dossier appears when its research begins.

## 3. Source model

Sources are texts, inscriptions, recordings and official records in public archives and libraries. They stay outside Git. The dossier's source basis is the inventory, and each entry gives the edition, access grade and witness family. A source has no single "canon" status. Its weight depends on the claim, as the method's Section 2.5 sets out.

**Contradictions** between sources are kept. The readings state both accounts, the ledger records the contrary evidence, and the synthesis says which is better supported or leaves the question open.

## 4. Order of work

```text
source basis ──> readings + ledger ──> independent audit ──> monograph ──> readiness record
                                                                              │
                                      adopted assessment protocol ────────────┤
                                                                              v
                               eligibility screening ──> two blind scorers ──> integrator
                                                                              │
                              legacy vectors opened only here ────────────────┤
                                                                              v
                                                       PACTRIH release PR, merged by the owner
```

- The audit begins before the auditor sees the readings, as the method's Section 9 requires.
- A monograph is written only from audited claims. An unaudited claim is labelled.
- A dossier can be published before anyone is scored, and may never lead to a score.
- Cross-subject comparison waits until the dossiers it uses are audited.

## 5. Reading contract

This is not a serial narrative with units that must be admitted in order. The working unit is one person's bounded source corpus. Within it, evidence is ordered by date, and later reports about earlier events are marked as such. The repository's prospective-prediction rules do not apply, because there is no unread ending to protect. The independence rules do.

The initiation gate still applies in substance: a method, this architecture, an entrypoint and the day-one records exist before the first dossier. The narrative lock stays `CLOSED`, because no narrative source is admitted. The entrypoint records a separate `historical_research` state.

## 6. Execution

| Lane | Reasoning class | Duty | Must not see |
| --- | --- | --- | --- |
| Research | `SUBSTANTIVE_ANALYSIS` | Files 01–03 | Legacy vectors, atlas descriptions, draft rubrics |
| Audit | `SUBSTANTIVE_ANALYSIS` | File 04 | The same, and files 01–03 until its own observations are written |
| Synthesis | `DEEP_SYNTHESIS` | Files 05–06, ledger corrections | The same |
| Closing check | `SUBSTANTIVE_ANALYSIS` | Part D of file 04 | The same |
| Eligibility, scoring, adjudication | `PREMIUM_QUALITY_FIRST` | As the adopted assessment protocol says | As that protocol says |
| Integrator | `DEEP_SYNTHESIS` | Method, registry, matrix, cross-subject questions, acceptance | Legacy vectors, until independent judgments are sealed |

Each lane is a separate execution context. This arrangement serves [topology Section 4.1](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#41-multi-agent-source-reading): the research lane is the principal, and the audit lane combines source-grounded contribution with critical review. A subject with a large archive or several languages may get a second research or audit context. The audit file records the contexts actually used.

Lanes write only their own dossier files. Shared files are written by the integrator alone.

## 7. Revision

| Change | Route |
| --- | --- |
| Wrong locator, date or quotation | Correct the ledger line, keep the old wording in `revision`, and fix the monograph in the same change |
| New evidence changes a claim | The same, using `PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT` or `OPEN` |
| A unit's boundary was wrong | New unit ID. The old one stays in the registry with the reason |
| Evidence already used for a score changes | Evidence review under the assessment protocol. No score moves by itself |
| The method changes | New version, with a note on which dossiers used the old one |

## 8. Completion gates

1. **Researched:** files 01–03 complete.
2. **Audited:** file 04 complete, each finding answered.
3. **Integrated:** files 05–06 complete and checked against Section 13 of the method.
4. **Closed:** the closing check in Section 9 of the method is done, its corrections are made, and the registry states which units the evidence supports.
5. **Assessed:** only under the adopted protocol.
6. **Published:** a score is published only by the owner's merge of a PACTRIH release.

"Research complete", "eligible", "assessed" and "published" are different states and are never used for one another.

## 9. Responsibility matrix

| Dimension | Captured in | Cumulative home | Final destination |
| --- | --- | --- | --- |
| Source authority and transmission | 01 | 01 | Monograph, on evidence |
| Chronology and decisions | 02 | 03 | Monograph |
| Articulated thought | 02 | 03 (`AT` units) | Monograph |
| Conduct toward others | 02 | 03 (`HA` and `HP` units) | Monograph and readiness |
| Affected people's evidence | 01, 02 | 03 | Monograph |
| Scholarly disagreement | 01, 02 | 03 (`contrary`) | Monograph |
| Construct ambiguity | 06 | `governance/METHOD_QUESTIONS.md` | Protocol revision or the shared-rubric project |
| Cross-subject comparison | — | Opened after Milestone 2 | Comparative synthesis |

## 10. Neighbouring agents

- **PACTRIH assessor.** The entrypoint declares an evaluation hold over the whole study, so its queue leaves these subjects out. Its protocol also excludes historical people. It must not ingest these files.
- **Reconstruction evaluator.** The same hold applies.
- **Character discovery agent.** A hold does not affect discovery, and these people are not characters. The owner is asked to exclude the root ([decision D5](governance/OWNER_DECISIONS.md#d5-keep-character-agents-out)).
- **Shared-rubric project.** Its drafts are not read or used here. Construct questions go to [method questions](governance/METHOD_QUESTIONS.md), marked with the subjects that exposed them, so those subjects are not later presented as unseen test cases.

## 11. Amendment

Add a file type or ledger only when a dimension recurs across several subjects and has no home here. Record the change in the entrypoint.
