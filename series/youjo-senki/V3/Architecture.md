---
series: YOUJO_SENKI
artifact_type: synthesis_architecture
scope: "Sequential evidence, inherited-claim audit and convergence"
generation: YS_V3
version: "1.0"
source_boundary: "Japanese light novels V01–V14, locked EPUB witnesses"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
---

# How the volume readings accumulate

## Responsibility and authority

The [series map](../CURRENT_STATE_AND_CORPUS_MAP.md) is the sole entrypoint. V3 answers one question that the existing thematic publications and targeted model diagnostics cannot answer alone. What interpretation survives a complete, independently challenged reading at each successive Japanese volume boundary? The [method](Method.md) governs the reading. The [foundation record](Foundation.md) explains the material restart and recovery of the earlier framework. This version adds an evidence history and a review of the inherited arguments. It grants no automatic supersession of the mature V2 interpretation, the character packages or their tests. The recovered framework remains historical. Its thematic hypotheses are reserved for comparison after the first account is fixed.

Only the locked Japanese prose controls narrative, wording and chronology. Source text and original images remain private. The [witness register](Witnesses.md) distinguishes what is available from what each participant inspected. Still images support claims within their own channel. Afterwords, design, diagrams and editorial matter can frame a reading without becoming evidence of what an actor knows. Publisher matter, adaptations, outside history and later volumes cannot resolve it. The historical English comparison is a separate lexical check, bounded by V13.

This project applies the repository initiation policy §§3–10, sequential continuation §§2–9, topology §4.1, reasoning policy §§12–15, generic novel method, inspection policy §§2–4, archive authority, long-series protocol and handoff contract, particularly §§11 and 15. The inherited division among Documents 00–12 and CMR remains in force. No global register, evaluation, new reconstruction pass or source admission beyond V14 follows from this run.

## Where to look

The [register](Register.md) defines a partitioned ledger. Read an identified unit through its directory, for example `V01/Reading.md`. For longitudinal questions concatenate the same table from accepted directories in volume order, following claim IDs through revisions. Empty intervals and unassessed people have no implied negative finding. An isolated detail can remain in the reading when no later argument depends on it.

| Question | Evidence retained at each close | Subsequent analytical home | Initial state |
| --- | --- | --- | --- |
| Which passage, when and through whom? | Members.tsv, Coverage.tsv and the time, form and history rows of Evidence.tsv | V2 01, 09, 11 audit and chronology | Locked denominator, no inspections credited at setup |
| What has changed for a person or pair? | Names.tsv, actor and directed relation rows of Evidence.tsv, including ordinary choices and negative opportunities | 02–04, qualification and CMR review | IDs inherited where established, no new assessment assumed |
| What can the wording support? | Voice and thought rows of Evidence.tsv with recipient, role, ruby and pragmatic limit | 09, 12 and speech-rule audit | Japanese authoritative, comparison limited |
| Who could order what, at whose expense? | Decisions.tsv and the office, ethics and time rows | 03–07 and causal reconciliation | Independent levels and explicit unknowns |
| What is observed, claimed or conjectured about a system? | World and embodiment rows of Evidence.tsv | 08, dependent character and ethics findings | No universal rule presumed |
| Which inference changes? | Claims.tsv, Legacy.md and the resulting impact tables | 01–12, CMR and successor proposals | Old authority retained |
| What is frozen and what remains open? | Reading.md, Transaction.md and the cumulative register | Evidence intake, checkpoints and integrated review | No V3 high-water mark |

These files are partitions of one longitudinal structure. Its live state and schema exist from initialization. The first observations create the first partitions. Names are stable across volumes. Give a newly evidenced person an ID even if readiness remains unresolved. Newly established aliases append to the same identity with their disclosure point. A later correction links both readings. Never repurpose an ID.

## Ownership and order of work

The local Codex arrangement keeps the verified private EPUBs accessible and permits independent native contexts. The publication coordinator handles the historical baseline, mechanical preparation, source access, governance checks and Git. A separately initialized principal for the active unit owns complete ordered Japanese inspection, source-facing argument, evidence, revisions, specialist reconciliation and final analytical acceptance. Only that principal integrates the shared analytical deltas. The coordinator verifies and publishes the reconciled result. No participant gets earlier-horizon credit for answers obtained from the inherited synthesis.

Before exposure, assign an independent Japanese specialist for ordinary and exceptional speech, directed relations and the autonomy of actors outside the central viewpoint. Include institutional and world-state challenges as warranted. Assign a distinct critical reader to inspect decisive and independently chosen off-list passages before reviewing the entire candidate and its actual evidence. Both can widen their inspection. The legacy reviewer receives the frozen account after its creation, checks old routes against the current Japanese passages, and separates contemporary support from later hindsight. No reduced configurations. Use detached packet-only source contexts under routing §6. The coordinator supplies the verified entering state, method, architecture, ledger rules, full handoff §15, prior accepted readings as needed and direct access to the assigned Japanese unit. Do not send the inherited map, old interpretive frameworks, models or later answers. Send only horizon-safe comparisons to the principal after the freeze. Each Reading.md must declare `artifact_type: deep_reading` in its authority front matter. Preserve actual assignments, coverage, original findings and alternatives, disagreements, remedies, subsequent checks and principal decisions in the unit record. A disagreement is settled by evidence or left bounded. A missed mandatory observation blocks advancement.

An atomic acceptance includes the reading, coverage, evidence and claims, legacy findings, corrections, source retrieval, narrative and editorial review, checkpoint and map. Prepare these together from the previous verified commit. Verify the resulting commit before opening the next volume. The high-water mark starts at `NONE`. Reconcile after every volume, with an explicit architecture, identity and cross-volume review no later than V03, V06, V09, V12 and V14, and sooner on contradiction, unusual density or a material source defect. These are maximum intervals, independent of plot divisions. Each checkpoint binds its entering commit, new files and the cumulative corpus by inheritance. It records outstanding evidence and the next operation. In a recovery check the latest commit, live map, all subsequent and pending paths and any remote advances before using private drafts. A merged branch and a passed local check are distinct events.

## From local judgments to a series audit

At V14 close the finite operation, leaving the architecture available with no new admission. Verify that all witnesses, sections, readings, review decisions, revisions and counterexamples remain retrievable. Reassess the architecture, identify gaps, stabilize consequential claims and name unresolved dependencies. Only then freeze the accepted inputs for retrospective specialist work. Prefer a fresh synthesis context with access to complete arguments, exact witness routes, base and target hashes, not just a digest. Local integration checks the returned text and all material changes against that snapshot and the actual target. Reopen affected reasoning if source review alters a premise.

The mandatory comparison has two tracks. Review every V2 publication, including the guide, comparative and translation ledgers, against the new chronology and thematic evidence. Then reconcile the diagnostic families, model claims, directional episodes and inherited QA qualifications with the evidence. Give independent treatment to narration, professional conduct and ordinary life, opposing interests, political and command causation, consent and world mechanics, translation and history. Chronology constrains the portraits. Portraits and independently witnessed relationships constrain institutional interpretation. That comparison informs ethics, historiography and the synthesis of what the novels make knowable about responsibility. Treat disagreement over form, access or chronology as a reason to reopen affected claims. Produce an integrated successor where justified, retaining topical homes and making any proposed promotion explicit. Model proposals remain diagnostic. No new score or test result is implied.

Assess differentiated people in `Review/People.tsv` at architecture checkpoints and again before specialist synthesis. Record ID, horizon, decision, evidence, gaps, next trigger and a path only when real. Convergence, meaningful variation across settings or interlocutors, and counterexamples that rule out a generic sketch warrant `QUALIFIED_PENDING` regardless of prominence. Otherwise use `DEFERRED_EVIDENCE` with reasons. New contradictory evidence can trigger `REASSESS_AFTER_REVISION`. Unassessed is unknown. A qualified subject owes a standalone portrait under `Portraits/<ID>.md`, or the verified adequate existing home. Follow initiation §5.5.1 in full, including ordinary preferences, limited intimacy evidence, conditional conduct, language and change. Require separate document-only and source-fidelity checks for `COMPLETE_AT_BOUNDARY`. This bounded audit can leave named production obligations. Never call that character layer complete. Distinct relationship studies require a change or asymmetry that cannot be explained within either portrait.

Reserve `Review/Publications.md`, `Review/Diagnostics.tsv`, `Review/Models.tsv`, `Review/Impact.md` and `Review/Synthesis.md` for the publication audit, diagnostic crosswalk, claim matrix, reconstruction handoff and reconciled argument respectively. Use a distinct, noncurrent proposal for a correction to a locked release. Before release verify convergence, every unresolved obligation, source-free scope, attribution, names, quotations and paths. Preserve all accepted readings, forecasts, tests and receipts. The register and entrypoint remain maintained surfaces. New responsibilities require recurring material evidence or independent retrieval needs, a recorded revision and narrow backfill where necessary. A source change requires authorization.

Mechanical checking uses deterministic tools. Evidence routing is BOUNDED_STANDARD. Reading and independent challenge start at SUBSTANTIVE_ANALYSIS, escalating for difficult attribution or chronology. Architecture, claim reconciliation and checkpoints use DEEP_SYNTHESIS. The cross-model audit and final convergence use PREMIUM_QUALITY_FIRST because one mistaken attribution can propagate to many packages. Check that risk by retrieving decisive passages and testing a contrary reading rather than counting participants. Stage completion, semantic acceptance, authority promotion and publication remain separate.
