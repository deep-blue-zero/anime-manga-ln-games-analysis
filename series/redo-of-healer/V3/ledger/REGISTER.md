---
series: redo-of-healer
artifact_id: RH3_REGISTER
artifact_type: evidence_register
version: "1.0"
authority_generation: V3
scope: "Opening state and append-only longitudinal register semantics"
source_boundary: "Japanese light novels V01–V10, V10 promotional sample excluded"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Longitudinal register

## Opening state

At the V3 pre-start sentinel NONE the project possesses a verified set of ten witnesses. No person, event, relationship, institutional rule, metaphor or claim has yet been established by this reading. Every branch and knowledge set starts unassigned. The earlier corpus has its own evidentiary history. Its claims enter only through the retrospective comparison. No machine-discovered occurrence, prior interpretation or apparatus item supplies the initial character state.

The following are questions for capture, not conclusions. Q1 asks how actions, memory and public identity travel between moments. Q2 asks when a person's options actually change. Q3 tests a proposed disposition against a low-pressure counterexample. Q4 asks what a speaker can say to this audience and what a different listener learns. Q5 separates a demonstrated power from an explanation of it. Q6 asks who makes decisions, who benefits and who can challenge them. Q7 tests whether the volume's arrangement or repeated vocabulary changes the force of an earlier statement. Q8 asks which inherited claims change after comparison. Each question admits an unresolved or no-change result.

## One sequence, several ways to query it

Read each accepted VNN pair in numerical order through the live map's frontier. The TSV is the occurrence register, the Markdown file the state and revision register. Both inherit the volume reading's noncurrent authority and boundary. The TSV uses UTF-8, LF, one header, no embedded tabs or newlines. A later row supersedes no historical observation. The Markdown state records cite rows, and the corresponding audit files map them to earlier publications. A claim may encompass several observations. A repeated citation does not multiply evidence.

| Column | Meaning |
|---|---|
| id | E followed by two-digit volume, dot and a unique event number. Local E-numbers in prose inherit the volume unless prefixed. |
| route | One or more comma-separated `member.first-last` ranges within this volume, inclusive, with a single number for one ¶. See [lock](../source/LOCK.md). |
| time | Depicted strand, reported or remembered time, or explicit alternative. Disclosure is always at the cited location. |
| type | Warrant of the proposition, defined below. |
| confidence | HIGH, MODERATE, LOW or UNRESOLVED applies to the proposition as worded. |
| domains | Comma-separated retrieval facets below. |
| subjects | Stable actor keys or identified groups, direction with > where relevant. A statement from A to B records no reciprocal admission. |
| proposition | Bounded English observation or inference. Identify access, role or audience where material. |
| limit | Rival, uncertainty, condition, omitted test or consequence for interpretation. |
| claim | One or more comma-separated dependencies in the volume's claim history. |

Facets are TIME (chronology and branch), KNOW (disclosure and witness), ID (person, state and role), REL (directed relation), ACT (choice and responsibility), LIFE (ordinary behavior), JP (language and attribution), FORM (narration, motif and genre), SYS (rules and demonstrations), POL (institutions and resources), PARA (creator paratext). Each occurrence has one record even if many facets apply.

The row's warrant is OBSERVATION for a presented action or utterance, NARRATOR_PRESENTATION for a narrating perspective, SELF_REPORT for a person's account of self, REPORT for attributed testimony about others or institutions, INFERENCE for convergent interpretation, HYPOTHESIS for a live possibility, CONTRADICTION for incompatible signals, EVALUATION for analytical judgment or UNRESOLVED for a material gap. Wording is paraphrase unless explicitly quoted and verified. High confidence in a report authenticates the report only. An old TF may concern the telling, the reported event or a rule. Test these separately. SI maps to inference after testing convergence, SP to hypothesis or an open issue, VJ to evaluation. Preserve historical labels as historical labels.

Use A for the first depicted course of events, B for a later course if established, and distinguish R (recollection or represented earlier experience), T (testimony), H (hypothetical) and P (paratext), qualifying the referenced strand when needed. Further distinct states require explicit naming on disclosure. Labels are sorting keys, with no assumption of parallel worlds or continuous personhood. Use local stable person keys anchored at the first reliable source occurrence. Preserve attested script, kana, project form, alias and unresolved reading in the identity register. Keep individuals separate from offices. For each material change record past state, new state, who can know it, evidence and limits. Provide independent arrows where both directions are supported. Record scope of ordinary and negative tests, capacities as distinct from willingness, the conditions and exceptions attached to powers, and whose interests a collective represents. Do not invent rows when the source is silent.

Assign C followed by volume and local key to each new claim. A revision cites the old ID, historical scope and basis, observed pressure, transition, current formulation and affected downstream use. Preserve distinct findings when they bear on different propositions even at one location. Follow PRESERVE, STRENGTHEN, REVISE, DOWNGRADE, REJECT or OPEN as appropriate. No new evidence means the previous state carries over with its original limits. Acknowledged absence of material change requires a review basis. The transaction records forecasts and revisions separately. Never reinterpret a later recollection as evidence of an earlier observer's access without support.

## Retrospective findings

Use stable F keys qualified by volume or publication. Recover the actual old document, line or section, authority, claim, new evidence, contrary reading, confidence, novelty, severity, disposition, correction and dependent products. Verified, rejected, unresolved and out-of-scope describe challenges, separately from claim transitions. A critical finding overturns a governing conclusion or admission. A major one changes a significant argument or recurrent rule. Minor findings have bounded interpretive or retrieval effects. Editorial findings change expression only. Supported claims need no invented error severity.

Distinguish reading error, coverage, locator, attribution, overreach, missing qualification, universalization, absent register capture, omitted synthesis or model propagation, migration difference, horizon contamination and legitimate rival interpretation. Use an explicit population and search rule for pattern claims. Ground speculation about causes separately. All historical positions remain recoverable.
