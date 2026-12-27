---
title: "Makeine — Synthesis and corpus architecture"
artifact_id: MAKEINE_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
series: makeine
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-INITIAL
source_boundary: "NONE; bootstrap architecture and metadata reconnaissance only"
canonical_home: series/makeine/framework/MAKEINE_SYNTHESIS_ARCHITECTURE.md
created: 2026-12-01
last_updated: 2026-12-20
recommended_reasoning_class: DEEP_SYNTHESIS
architecture_lifecycle: INITIAL
---

# Makeine — Synthesis and corpus architecture

## 1. Purpose, authority and limits

This architecture governs a source-grounded literary and character study of the Japanese light novels, with separate anime and Drama CD analysis. It must preserve the novels' prose, disclosure and interiority while allowing the anime's performance and audiovisual form to support a separately attributed interpretation. Manga is outside the project. The architecture establishes questions and evidence responsibilities; it makes no character or narrative claims.

The [analytical method](MAKEINE_ANALYTICAL_METHOD.md) governs inspection and interpretation. The [current map](../CURRENT_STATE_AND_CORPUS_MAP.md) is the only current entrypoint. The [initiation policy](../../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive policy](../../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [topology policy](../../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [handoff contract](../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md) control their respective responsibilities. No earlier Makeine architecture is superseded.

The foundation is `INITIAL`, with no admitted narrative. A later gate opening, source run, retrospective assignment or publication must retain its actual authorization and evidence boundary. Neither an available source nor a current-eligible governance document is an analyzed source.

## 2. Source model

The [source register](../source-inventory/MAKEINE_SOURCE_REGISTER.md) distinguishes these objects:

| Object | Identity and permitted use |
| --- | --- |
| Narrative work | A main volume, short story or original audio drama. Link adaptations to the underlying story. |
| Witness | A particular language, edition and component representation of a work |
| Package | An EPUB or other container; may include multiple works, illustrations, advertisements and paratext |
| Admitted unit | The source portion authorized for one reading transaction, with an explicit disclosure boundary |
| Evidence observation | A retrievable observation tied to the actual witness, component and inspection channel |
| Analytical claim | An interpretation or factual proposition with support, counterevidence, limitations and revision history |

A second package of the same story does not add an independent observation of a second event. Different witnesses can support textual-variant analysis; they do not multiply corroboration. Map SSS contents and standalone bonuses at story level before counting coverage. Do not assign a stable story ID solely from a matching filename or a retailer label.

Original Japanese text is the wording authority for the novel lane. In-volume illustration observations retain their image provenance and do not become narrated events or evidence of performed voice. Afterwords, covers, advertisements, future-volume previews, profiles, art-book commentary, embedded stories and other extras are classified separately. The main volume's container is not a blanket admission of every component.

The initial proposed prose set is the held V01–V09, V08.5, SSS and unique narrative content in the held BOOKWALKER packages. `PREPARE_NOVEL_RUN` fixes the exact work-level membership, witness versions and order. V08.5 is not rounded to V08 or collapsed into SSS. Supplemental placement follows verified publication/disclosure requirements, not only story-world chronology. If placement cannot be safely determined, hold that supplement until the core numbered boundary is complete, record its retrospective status and do not rewrite earlier prospective captures.

ARTWORKS remains paratext unless a particular embedded narrative is separately identified and admitted. The Official Anime Guide is held until the anime-native observation freeze. Drama CDs were outside the initial manifest. The 2026-12-20 scope amendment adds them as a separate audio source. The original runs remain closed. Other unacquired works, promotional narratives outside the agreed corpus and future releases remain outside the manifest.

Anime is a separate medium-specific witness and claim stream, with its exact episode inventory and edition verified later. Even an author-associated adaptation addition does not automatically become an event in the novel continuity. Public reviews, earlier chat hypotheses and franchise familiarity cannot fill a missing witness. The manga has no planned lane or comparative role.

## 3. Phase order and admission gates

| Stage | Entry and exit responsibility |
| --- | --- |
| Bootstrap | Establish this pair, register, transaction protocol and five justified ledgers; narrative count stays zero and lock CLOSED |
| Prepare novel run | Lock a finite manifest and Japanese source components, resolve disclosure order, verify the necessary inspection and independent contexts, recover run authorization and then open the architecture gate truthfully |
| Sequential novel pass | Read one admitted unit at a time; independent contributions and critical review close with that unit; commit synchronized evidence, ledgers, predictions and high-water state |
| Novel boundary closeout | Accept the entire agreed prose boundary, reconcile material gaps/claims and freeze a retrievable novel-only checkpoint and evidence snapshot |
| Prepare anime run | Only after that novel closeout: verify the exact anime inventory, edition, Japanese language layer, audiovisual routes and independent observer packets; initialize the anime performance home and record a separately authorized run |
| Anime-native pass | Observe the anime sequentially in fresh bounded contexts; maintain its own episode horizon and freeze its observations before any comparison feedback |
| Drama CDs | Verify the acquired recordings and define the track list before opening a separate run. Attribute findings to `DRAMA_CD`. A dramatization can supply new performance evidence while depicting an event already covered in prose or anime. |
| Adaptation reconciliation | After the declared anime-native pass is frozen, compare it with the retained novel snapshot; classify shared, transformed, omitted, added and unresolved material |
| Synthesis and reconstruction | Undertake scoped specialist/portrait/model assignments when their evidence and authorization gates are met; reconcile material changes before release |

“After the novel” means after acceptance of the finite agreed prose corpus, not after an ongoing series has finished publication. No fixed number of months, current-storefront “latest” label, or completion of every possible specialist essay is substituted for that boundary. The exact snapshot must identify included and explicitly deferred material so that reaching V09 alone cannot falsely imply all supplements were analyzed.

The anime observers' independence is an execution requirement, not a claim about an agent's latent knowledge. The coordinator may know the novels but gives anime observers only neutral governance, verified anime source routes and the admitted anime frontier. Record prior exposure. Do not send novel findings, ship/endgame conclusions or loaded comparison requests into their initial assignments. Keep comparison output away from observers of later episodes until the whole declared anime-native pass is frozen. A compromised exposure is recorded and loses the affected independent/prospective credit.

The novel snapshot remains independently usable. Anime evidence may motivate a separately labeled retrospective comparison or a source-checked novel revision; it never silently edits a novel-only freeze or establishes another character's unexpressed novel interiority.

## 4. Responsibility matrix and cumulative homes

Only recurring responsibilities needed by the initial prose phase are initialized now. Shared ledgers retain explicit `source_stream` and continuity/horizon fields; shared storage never licenses mixed evidence.

| Dimension | Sequential capture | Canonical cumulative home | Mature destination | Initialization |
| --- | --- | --- | --- | --- |
| Source coverage and locators | Witness/component, source and admission order, precise text/image locator, actual inspection, duplicate group | [Evidence locator index](../ledgers/MAKEINE_EVIDENCE_LOCATOR_INDEX.md) | Traceability for every specialist and portrait | Schema initialized; no observations |
| Character cognition and conduct | Decisions, motives/self-reports, skills/limits, contextual behavior, ordinary preferences, speech differences, counterexamples | [Character-state ledger](../ledgers/MAKEINE_CHARACTER_STATE_LEDGER.md) | Self-contained individual portraits and bounded models | Schema initialized; no character findings |
| Directed relationships | A's conduct toward B separately from B toward A; trust, dependence, disclosure, conflict and repair | [Relationship ledger](../ledgers/MAKEINE_RELATIONSHIP_LEDGER.md) | Dyadic or ensemble studies; person-level consequences in portraits | Schema initialized; no relationship findings |
| Prose, language and disclosure | Focalization, wording, narrated/experienced time, comedy and framing, written speech, illustrations | [Narrative and language ledger](../ledgers/MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md) | Literary form, language and disclosure specialist work | Schema initialized; no formal findings |
| Claims, rivals and forecasts | Evidence status, alternatives, boundary-specific predictions, revisions and downstream effects | [Claim and disclosure ledger](../ledgers/MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md) | Evidence stabilization and source-bounded synthesis | Schema initialized; no claims |
| Anime audiovisual form | Expression and motion, framing, voice, silence, sound and score/lyric use with verified channels and timestamps | Planned `ledgers/MAKEINE_ANIME_PERFORMANCE_LEDGER.md` | Anime form/performance specialist | Deferred; required before anime reading |
| Drama CD narrative and performance | Track intervals, speaker attribution, delivery, sound cues and story identity | Evidence locator index and narrative and language ledger under `DRAMA_CD` | Source-specific character and relationship analysis | At admission |
| Adaptation differences | Mapped work/scene and episode interval, changed disclosure/attribution, continuity status, competing explanations | Planned `ledgers/MAKEINE_ADAPTATION_CROSSWALK.md` | Comparative adaptation synthesis | Deferred; required before comparison |

Chronology and character knowledge are fields of these existing homes, not a separate empty world-state database. Institutions, local setting and material constraints are captured where they affect observed choices or form. A separate cumulative home is warranted only if the evidence later gives them a recurring independent analytical responsibility.

## 5. Sequential-reading and review contract

The [transaction protocol](../integration/MAKEINE_READING_TRANSACTION_PROTOCOL.md) owns closeout. A complete plot-bearing reading includes a readable **current-unit story synopsis** near its front, finalized after prospective captures; a source-bounded account of events and causal choices; literary/formal interpretation; meaningful character and relationship deltas; source-language anchors and locators; rival readings; independent specialist/reviewer findings and their disposition; and unresolved obligations. The synopsis is unit-end orientation and may not leak to an earlier-horizon observer.

A full novel volume uses a principal/integrator, at least one independently contributing source-aware specialist and a distinct critical reviewer. Specialist responsibilities are chosen for the unit, normally Japanese narration/register and/or character/relationship/ordinary-life evidence. The reviewer inspects diagnostic primary material directly and samples beyond the principal's issue list. Specialists can retrieve surrounding context; indexing is a retrieval aid, not a completeness filter. Do not parallelize successive novel volumes across their disclosure boundaries.

A very short, low-complexity bonus story may use a principal plus one independent context combining contribution and critical review when the transaction explains why it remains adequate. V08.5 and SSS are not automatically reduced merely because they contain short stories. One context role-playing several analysts does not meet the contract.

Closeout updates all applicable cumulative homes and the source high-water mark together, preserving useful independent evidence rather than retaining only an agreement count. Failed required inspection or review blocks the affected unit's acceptance. No finding is accepted by majority vote or because it matches prior chat expectations.

## 6. Claim, knowledge and continuity discipline

Each consequential proposition identifies whether it is a directly depicted event, narrated assertion, character report, another person's interpretation, analytical inference, hypothesis, prediction or external paratext statement. A focalizer's confident account is not automatically an omniscient account; equally, focalization alone is not proof of unreliability. Distinguish perceptual access, knowledge, self-presentation and evidentiary support.

Track story time, publication/disclosure order, project admission order and the character's knowledge separately. Late disclosure may reveal an earlier stable trait rather than establish new development. Contemporary observations, later retrospection and creator commentary keep different provenance. Written dialogue does not establish breath, accent, pitch, speaking speed or other performed properties.

Romantic interpretations remain competing, testable claims. Food sharing, proximity, teasing, embarrassment or help can have multiple explanations; no single cue is assigned a universal meaning. Record disconfirming behavior, opportunity to display the behavior and limits on access to another person's motives. The architecture prescribes no preferred partner, ending or diagnostic label.

Cross-source discrepancies are classified before reconciliation: a duplicate/variant, translation or extraction problem, disclosure difference, mistaken report, supported narratorial limitation, adaptation change, paratext disagreement or unresolved inconsistency. Retain credible alternatives that the admitted evidence cannot yet distinguish; reject or downgrade alternatives when the evidence warrants it. A later collection's reprint and an adaptation of the same scene are not independent confirmations of novel psychology.

Use `PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT` and `OPEN` for attributable claim transitions. Retain the prior formulation and evidence boundary; name affected downstream artifacts. Correct frozen readings through errata or superseding synthesis under the applicable controls, never by backdating later knowledge into the earlier text.

## 7. Character, relationship and specialist obligations

Person-level literary synthesis is in scope. The character ledger's qualification section records assessments under [initiation §5.5.1](../../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard). Consider every character with differentiated evidence, including supporting characters and adults; a fixed lead roster cannot exclude a qualified person. Assess no later than specialist readiness and again after materially new evidence. No qualification is asserted at bootstrap.

Use `QUALIFIED_PENDING`, `COMPLETE_AT_BOUNDARY`, `DEFERRED_EVIDENCE` and `REASSESS_AFTER_REVISION`, with stable subject identity, source/temporal boundary, rationale, gaps, next trigger and a real path only once a portrait exists. A qualified character creates a production obligation. The character layer cannot be called complete while such obligations remain.

Each portrait is independently readable and covers the fourteen responsibilities of initiation §5.5.1, proportionate to evidence: identity/history, psychology and cognition, contextual conduct, Japanese speech, directed relationships, ordinary life, source-evidenced romantic psychology, capabilities, development, conditional behavior and uncertainty. Unknowns remain unknown. Links support verification rather than carrying the portrait. Acceptance records **self-containment** and **source fidelity** separately; neither establishes a reconstruction grade.

Relationship studies have a separate responsibility when direction, mutual development, power, misunderstanding or ensemble structure needs an argument beyond individual portraits. They do not replace each participant's account of that relationship. The [reconstruction specification](MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md) separately governs conditional models and tests. Global discovery and capability outputs remain with their specialized agents.

Anticipated specialist questions are prose/focalization and disclosure; interpersonal and romantic interpretation with counterreadings; ordinary life and social context; Japanese dialogue and humor; anime form/performance/music; and adaptation transformation. These are responsibilities to evaluate, not mandatory empty essays. At the architecture/role-gap audit, retain, combine, add or retire them on evidence and name every required unresolved responsibility.

## 8. Artifact identity and future homes

| Artifact | Naming/home contract | Creation condition |
| --- | --- | --- |
| Novel reading | `readings/novel/MAKEINE_<UNIT>_DEEP_READING.md` | Actual authorized unit transaction; work and witness IDs in metadata |
| Anime reading | `readings/anime/MAKEINE_<INSTALLMENT>_<EPISODE>_DEEP_READING.md` | Actual subsequent authorized anime transaction |
| Drama CD reading | `readings/drama-cd/MAKEINE_<UNIT>_DEEP_READING.md` | Authorized story with verified disc and track references |
| Unit checkpoint | `checkpoints/MAKEINE_<STREAM>_<BOUNDARY>_CHECKPOINT.md` | Coherent accepted state and durable participation/reconciliation record |
| Novel handoff freeze | `checkpoints/MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md` for the initial boundary | Entire finite agreed prose run accepted and reconciled; a later boundary gets a distinct ID |
| Character portrait | `characters/<subject>/MAKEINE_<SUBJECT>_<STREAM>_<BOUNDARY>_CHARACTER_MONOGRAPH.md` | Real qualified subject and supported bounded portrait |
| Relationship/specialist synthesis | `synthesis/MAKEINE_<SCOPE>_<RESPONSIBILITY>_SYNTHESIS.md` | Evidence-backed independent analytical responsibility |
| Integrated literary synthesis | `synthesis/MAKEINE_<STREAM>_<BOUNDARY>_INTEGRATED_SYNTHESIS.md` | Specialist convergence and completion audit |
| Reconstruction model and validation | `reconstruction/MAKEINE_<SUBJECT>_<BOUNDARY>_<ROLE>.md` | Separate authorized modeling/testing assignment |
| Audit/erratum/handoff | `audits/` or `integration/`, with a unique scope and role | Real verification, correction or transfer responsibility |

These are naming contracts, not existing artifacts or broken live links. Scope-qualified analysis subjects preserve novel and anime incarnations; any later approved composite must declare its construction and evidence limits. One subject at one boundary has one canonical current portrait. Each mature claim resolves through a stable claim/evidence ID to its exact source witness and locator.

## 9. Dependency, handoff and completion

Novel sequential completion leads to cumulative reconciliation, a coverage/architecture audit and a frozen novel evidence boundary. That freeze enables the **later anime preparation** and independently scoped novel synthesis assignments. Novel portrait production may continue against the fixed boundary while the separate anime responsibility operates, if authorized; no observer receives later interpretations as prospective knowledge.

Anime sequential observation and required channel review must close before the anime-native freeze. Only then does the comparison responsibility receive both streams and the separately classified anime guide or other authorized production paratext. The comparison explains consequential choices and uncertainty rather than scoring adaptations by fidelity alone. Its conclusions never erase either source's independent interpretation.

Before specialist synthesis, verify evidence/claim stability, material channel debts, actual qualification decisions and each specialist's scope. Before integrated synthesis, reconcile the required specialists and portraits, expose unresolved competing explanations and complete a role-gap audit. Modeling and validation follow their separate specification; literary completion does not imply scenario readiness. Release/freeze requires source coverage, longitudinal consistency, semantic acceptance, applicable independent review and publication validation to be reported separately.

Follow the [long-series protocol](../../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md): a source-capable sequential owner maintains readings/ledgers; fresh substantive synthesis contexts receive a frozen, retrievable snapshot; an integration owner accepts the full returned artifacts, checks source/knowledge boundaries, hashes and base drift, and reconciles material changes. A summary alone is insufficient. Raw sources and extraction derivatives remain in the evidence plane; public Git retains permitted analytical provenance and original analysis.

## 10. State, extension and execution classes

The map, source register and cumulative state are maintained with targeted edits. Accepted readings, prospective forecasts and boundary checkpoints are preserved under their freeze contracts; corrections retain an attributable chain. Amend architecture when a recurring dimension lacks a sufficient home, when a new source type is authorized or when a material dependency is discovered. Backfill only a demonstrated evidence gap. Do not restructure for cosmetic symmetry or silently expand the source boundary.

Use the [reasoning policy](../../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md) by responsibility: deterministic inventory/hash work `ROUTINE_FAST`; source reconciliation and locator administration `BOUNDED_STANDARD`; ordinary source-aware reading, specialist contribution and review `SUBSTANTIVE_ANALYSIS`; architecture, difficult reconciliation, portraits and models `DEEP_SYNTHESIS`; propagation-sensitive integrated synthesis or exceptional audit `PREMIUM_QUALITY_FIRST` with a reason. Resolve actual model, effort, evidence delivery and context independently, retaining observed rather than imagined execution settings. No provider or model is hard-coded into the analytical ontology.

Review the architecture after the first accepted novel volume, at substantive narrative/disclosure boundaries, at the finite novel closeout, before anime preparation, after the anime pilot, and before specialist convergence or release. A missing mandatory capability stops the affected responsibility; it does not turn an uninspected channel into an optional one.
