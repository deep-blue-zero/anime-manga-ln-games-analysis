---
title: "Wandering Witch — Evidence, Argument and Revision Register"
artifact_id: WW_ARGUMENT_REGISTER
artifact_type: evidence_argument_revision_register
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: WW-INITIAL
authority_scope: "INITIAL bootstrap rules and attributed source metadata only; no literary findings"
source_boundary: "Metadata reconnaissance: Japanese main volumes 01–25 plus separate 2014 Upper and Lower editions; no narrative admitted"
created: 2026-11-07
last_updated: 2026-12-11
---

# Evidence, argument and revision register

## Responsibility

This register connects retrievable evidence to complete local arguments and carefully bounded cross-series propositions. It contains no literary claims, primary quotations or predictions at INITIAL. Metadata discrepancies remain in the source register; they cannot become narrative findings.

## Schemas and vocabulary

| Register / key | Required fields |
|---|---|
| Evidence `WW-E-nnnn` | Witness/version/digest route; human volume/section/local unit; deterministic spine/member/block/anchor; extraction normalization; TEXT/STILL_IMAGE lane; source channel; short observation/quote/paraphrase and status; admitted frontier; source/derived/synthetic class; retrieval test/result; full analytical home; limits |
| Argument `WW-C-nnnn.vN` | Proposition; LOCAL_UNIT / CROSS_UNIT / SUBJECT / RELATIONSHIP / FORM / EDITION_COMPARISON or scoped other; exact corpus/knowledge boundary; warrant class; confidence/reason; support; counterevidence; strongest rival; discriminator; full argument route; current authority; dependencies |
| Revision `WW-R-nnnn` | Former version/formulation/boundary; transition; revised formulation; decisive evidence; competing interpretation disposition; affected atlas/persona/study/model routes; propagation status; reviewer/date |
| Dispute `WW-D-nnnn` | Incompatible claims/routes; possible causes; source/lane and epistemic boundary; live alternatives; evidence needed; resolution authority; retained history |
| Forecast `WW-F-nnnn` | Prospective question/prediction and rival; source boundary known to author; frozen exact input/output identity; target unexposed evidence; exposure declaration; later result/evidence; independent evaluator and diagnostic limitations |

Warrant classes are OBSERVATION, SELF_REPORT, NARRATOR_PRESENTATION, INFERENCE, HYPOTHESIS, CONTRADICTION, EXTERNAL_REFERENCE, EVALUATION and UNRESOLVED. Confidence is high/moderate/low/unresolved with a reason. Quotation states are EXACT_VERIFIED, WORKING_TRANSCRIPTION and PARAPHRASE.

Revision uses PRESERVE, STRENGTHEN, REVISE, DOWNGRADE, REJECT and OPEN. A cross-series argument requires explicit selection and counterinstances, not merely several citations. A local argument can remain valid while a global generalization from it is rejected.

Dispute causes include WITNESS_IDENTITY, AUDIT_METADATA, EDITION_REVISION, CHRONOLOGY_DISCLOSURE, REPORT_RELIABILITY, KNOWLEDGE_ASYMMETRY, PERSONA_AUDIENCE, LOCAL_RULE_SCOPE, INTERPRETIVE_DIFFERENCE, MISSING_EVIDENCE, POSSIBLE_TEXTUAL_INCONSISTENCY and UNRESOLVED. Keep multiple causes live where needed.

## Update and analytical preservation

*Amendment of 2026-12-11.* Under [architecture section 5.2](WW_SYNTHESIS_ARCHITECTURE.md#52-standing-reading-configuration-and-physical-layout), `WW-E` rows and every claim that rests on one unit are written in full in the volume register annex and frozen with the reading. This register keeps in full every claim that rests on more than one unit, the full row of every revised claim version, and all `WW-R`, `WW-D` and `WW-F` rows, with one index line for each annex claim and a route by volume to each annex's evidence table. Where the paragraphs below say to store evidence or claims here, that now means: store unit-local rows in the annex and their routes here.

Develop the full argument in the reading or study before reducing its retrieval route to a row. Store exact evidence and retrieve central anchors in the locked witness. A broken locator remains a debt. A corrected extraction has a documented mapping; it does not silently redefine the source.

New evidence creates or revises claim versions. Preserve old formulations, reasons and full arguments, including rejected and low-confidence readings. Current pointers can change after acceptance; frozen source-facing prose cannot be overwritten. Notify every linked recurrence edge, subject state and specialist/model dependency.

A seemingly consistent pattern must retain alternative groupings and contrary local outcomes. Do not compress an ethically ambiguous unit to a moral proposition or a subject's self-description to a definitive trait. The register's evidence/support cells point to substantive prose rather than replacing it.

Freeze forecasts before opening the test material. If exposure has occurred, mark the exercise RETROSPECTIVE_CONSISTENCY_TEST. Synthetic outputs remain derived test artifacts and never constitute independent support, primary quotations or source facts.

## Initialized administrative obligations

| ID | Boundary fact/gap | State | Required next work |
|---|---|---|---|
| WW-EA-001 | No primary narrative admitted or deterministic literary locators constructed | OPEN, administrative | Actual authorized inspection and verified retrieval before literary claim rows |
| WW-EA-002 | Local-unit versus global-pattern support cannot yet be assessed | NOT_ASSESSED | Preserve full local arguments and explicit selection/counterinstance review |
| WW-EA-003 | Earlier/main edition equivalence unverified | OPEN, linked WW-SG-003 | Separate exact alignment and limited comparative claims |
| WW-EA-004 | No prospective predictions or independent tests exist | NOT_STARTED | Genuine freeze/exposure control or explicit retrospective classification |

| History ID | Date | Operation | Result |
|---|---|---|---|
| WW-EH-001 | 2026-11-07 | Initialized evidence, argument, revision, dispute and forecast schemas | No invented literary thesis, source excerpt or prediction |
| WW-EH-002 | 2026-12-11 | Added the routing amendment for the volume register annex | Physical home of unit-local rows changed; schemas' fields unchanged; still no claim, evidence or forecast row |
