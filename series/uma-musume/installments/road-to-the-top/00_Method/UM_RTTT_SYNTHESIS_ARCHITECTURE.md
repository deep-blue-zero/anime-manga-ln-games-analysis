---
title: "Road to the Top — Synthesis and corpus architecture"
artifact_id: UM_RTTT_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
series: uma-musume
installment: road-to-the-top
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: UM-RTTT-INITIAL
source_boundary: "Supplied Blu-ray theatrical film only; independent noncurrent team contributions precede separately authorized cross-model acceptance"
canonical_home: series/uma-musume/installments/road-to-the-top/00_Method/UM_RTTT_SYNTHESIS_ARCHITECTURE.md
created: 2026-11-22
last_updated: 2026-12-04
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Road to the Top — Synthesis and corpus architecture

This architecture defines how complete-film work will become cumulative, revisable analysis of **Road to the Top**. Version 1.1 is a bounded revision of the existing V1 foundation. Its companion [analytical method](UM_RTTT_ANALYTICAL_METHOD.md) governs observation and interpretation; the [independent-team contract](UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md) defines common schemas, noncolliding evidence identities and frozen handoff requirements. Neither document asserts that the film has been read. The only canonical franchise first-read surface is [CURRENT_STATE_AND_CORPUS_MAP.md](../../../CURRENT_STATE_AND_CORPUS_MAP.md); the [installment README](../README.md) supplies local navigation. The revision retains **a CLOSED lock, blocked preparation and zero accepted narrative records** until the integrated architecture and actual source/capability readiness permit activation. The current entrypoint and [readiness audit](../05_Run_State/UM_RTTT_READINESS_AUDIT.md) own the live state.

## 1. Purpose, authority and source topology

The project has one franchise root, `series/uma-musume/`, and an initial installment root, `installments/road-to-the-top/`. This V1 architecture is canonical for that bounded responsibility, with no earlier project architecture superseded. Repository authority, the [initiation policy](../../../../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [routing](../../../../../governance/AGENT_ROUTING.md), [archive policy](../../../../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md) and publication controls remain governing. Canonical procedure is not narrative proof, source admission or analysis authorization.

The sole intended primary narrative source is the supplied Japanese-language Blu-ray theatrical film, `UM-RTTT-2024-FILM-BD-W01`. The complete film is one substantive source unit, `RTTT_FILM_BD`, with sequence-level chronological checkpoints and one continuous edition-specific clock. The 2023 four-episode source records are historical provenance; they imply neither present availability nor admission and are not completion prerequisites. Comparative edition analysis is optional future work and is not authorized here. Other franchise media remain separate/unadmitted; real racing history is external context. The [source inventory](../01_Sources/UM_RTTT_SOURCE_INVENTORY.md), [machine-readable source manifest](../01_Sources/UM_RTTT_SOURCE_MANIFEST.json) and [production metadata](../01_Sources/UM_RTTT_PRODUCTION_METADATA.md) bind actual availability, source IDs and edition uncertainty. A source ID may change admission status without changing its byte identity. New encode/edition bytes receive a separate identity; derive a documented mapping rather than recycling the previous clock.

Git contains methods, brief evidence references, analytical arguments, cumulative state and sanitized provenance. Full subtitles, primary video, extracted audio, frame collections, private acquisition receipts and runtime caches remain in the source/working planes identified by the inventory and [AV workflow](../01_Sources/UM_RTTT_AV_WORKFLOW.md). A screenshot collection is a partial derivative unless it meets the [episode-bundle semantic contract](../../../../../governance/source-policies/MANGA_ANIME_EPISODE_BUNDLE_SPECIFICATION.md). Sufficient evidence for a bounded question does not make a partial object a complete bundle.

## 2. Capture, cumulative homes and destinations

Each recurring responsibility retains one canonical cumulative home, as listed below. During independent reading, each team instead owns a separate complete five-ledger working set under `07_Pre_Reconciliation/codex/` or `07_Pre_Reconciliation/gemini/`, using the common schemas and its own evidence namespace. These are noncurrent working artifacts, never shared mutable ledgers or parallel canonical architecture. The canonical homes remain unpopulated by team findings until cross-model acceptance. Film prose explains and links evidence IDs without duplicating mutable rows. The following day-one structures remain required because character change, rivalry and the audiovisual construction of competition are explicit research priorities. A home is initialized when its schema, ID rules, ownership and truthful zero-record state exist; initialization does not imply evidence has been entered.

| Dimension | Film capture | Canonical cumulative home | Eventual destination | Bootstrap state |
| --- | --- | --- | --- | --- |
| Chronology, scenes, source locations and short Japanese evidence | Scene intervals and `SC`/`OBS` IDs | [Scene/evidence ledger](../03_Ledgers/UM_RTTT_SCENE_EVIDENCE_LEDGER.md) | All analytical claims and retrieval | Required day-one home; zero accepted observations |
| Emotional, cognitive, motivational and behavioral state | `CS` IDs with explicit/stated/inferred distinctions | [Character/relationship ledger](../03_Ledgers/UM_RTTT_CHARACTER_AND_RELATIONSHIP_STATE_LEDGER.md) | Character trajectories and every evidence-qualified individual monograph | Required day-one home; metadata identity only |
| Directed relationships, recognition and ordinary interaction | `RS` IDs; A→B distinct from B→A | Character/relationship ledger | Rivalry/recognition specialist or integrated relationship argument | Required day-one home; no accepted relationship claims |
| Claims, alternatives, adverse evidence and revisions | Stable edition/team-prefixed claim references under the common contract | [Claim/interpretation ledger](../03_Ledgers/UM_RTTT_CLAIM_INTERPRETATION_LEDGER.md) | Specialist and installment synthesis | Required day-one home; no established narrative claims |
| Depicted race structure and emotional stakes | `RACE` ID; before/during/after evidence | [Race/competition ledger](../03_Ledgers/UM_RTTT_RACE_COMPETITION_LEDGER.md) | Racing form and adaptation arguments | Required day-one home; no depicted race presumed |
| Visual motifs, music, vocal performance, rhythm and inspection queues | Evidence ID, channel, clock and actual route | [AV/motif/performance ledger](../03_Ledgers/UM_RTTT_AV_MOTIF_PERFORMANCE_LEDGER.md) | Audiovisual specialist and integrated reading | Required day-one home; no viewed/listened claims |
| Prospective questions and disconfirming tests | Entering/exiting `RTTT-HYP...` status | [Research register](../04_Research/UM_RTTT_RESEARCH_QUESTIONS.md) | Tested, revised or unresolved arguments | Questions initialized; no conclusions |
| Historical racing context | `RTTT-CTX...` plus an independent source | Context section of race/competition ledger, linked from claim ledger | Carefully bounded adaptation specialist | Schema required; research acquisition may be deferred |
| Source admission, evidence coverage and readiness | Witness/stream/derivative status | Source inventory and readiness audit | Reproducible source boundary | Technical status separately recorded by inventory |
| Participation, review and atomic completion | Film/sequence transaction and contribution/disposition tables | Team film reading, checkpoint and freeze manifest; one project execution record | Auditable independence, later acceptance and resumability | Transaction templates only; no completed reading |

The two team-local five-ledger sets preserve scene/evidence, character/directed relationship, claim/interpretation, race/competition and AV/motif/performance responsibilities. The existing research-question register is retained; each team records its own tested questions and unresolved hypotheses without importing the other team's answers. Neutral source provenance, technical clock information and shared schemas may be common. Observations, interpretations, review findings and acceptance judgments may not be common before the relevant freezes and reconciliation gate. Later mappings retain original team IDs and point to accepted IDs with an explicit disposition; they never silently merge independent observations.

Minor observations that have no recurring responsibility may remain local to the film reading, but mature claims still need stable evidence locators. Add an institution, trainer-specific or broader ensemble ledger only if recurring independent evidence cannot be served adequately by these homes. Empty symmetry folders are unnecessary.

## 3. Sequential film completion contract

The [navigation index](../02_Episodes/UM_RTTT_EPISODE_ANALYSIS_INDEX.md) routes to the [film template](../02_Episodes/UM_RTTT_FILM_ANALYSIS_TEMPLATE.md). Historical E01–E04 templates remain provenance, not current primary-source obligations. Each principal's required coverage is the whole film, not a selection of dramatic scenes. Sequence checkpoints record continuous-clock intervals, entering/exiting knowledge, actual channel coverage, frozen questions, ledger state and a precise resumption point; they do not create separate substantive units or accepted high-water marks. Independent-team completion requires all of these to be recoverable:

1. Correct admitted source/version/stream, calibrated citation clock, entering knowledge frontier and actual inspection coverage.
2. A front-of-reading film synopsis, completed only after full-unit inspection, and a source-facing scene chronology rather than a plot-only account; feature-length dramatic, editorial, visual and musical construction addressed within actual evidence capability.
3. Source-located formal, character, linguistic and competition observations with interpretations and alternatives kept distinct.
4. Genuine independent specialist contribution and critical review, the decisive material each participant inspected, and integrator dispositions of significant findings.
5. Updated team-local evidence, character/directed relationship, claim, race, AV and hypothesis homes wherever the film changed them; explicit no-change results where appropriate.
6. Closure of required evidence for the declared responsibility, or an accurate incomplete/pending status identifying what remains.
7. Exit state, source/clock provenance, evidence-channel coverage, unresolved verification queue, checkpoint and analytical freeze manifest consistent with the source frontier, authorization endpoint and unresolved questions.

Drafted prose, extraction success and a passing structural validator do not individually satisfy this contract. A completed team package includes the integrated independent film reading, five populated working ledgers, research/open hypotheses, specialist contributions, critical review/internal reconciliation, coverage/verification queue, provenance/clock records, checkpoint/freeze manifest and cross-model handoff package. All analytical contributions retain `status: draft_noncurrent`, empty `supersedes`/`superseded_by` and `do_not_use_as_current_authority: true`; the substantive sequential reading uses an accurate `deep_reading` artifact type. Required unresolved evidence blocks the corresponding completeness claim; preserve valid bounded work and exact limitations.

Team completion, internal reconciliation, publication and canonical analytical acceptance are different events. The present phase stops after the Codex package is frozen and published, or a material evidence/publication blocker is documented. Cross-model reconciliation needs a later separate authorization; it must examine both frozen packages, their source coverage, rival interpretations, adverse evidence and significant disagreements before any canonical ledger population, accepted high-water advance or substantive synthesis. No team freeze by itself completes the one canonical film operation.

## 4. Character and relationship synthesis responsibility

The initial longitudinal responsibility is for **Narita Top Road, Admire Vega and T.M. Opera O as individually identified characters in this edition**, with other people added when source evidence warrants it. Track ordinary-life choices, preferences, speech, cognition, obligations, self-report versus conduct, support, competitive behavior and counterexamples. Do not let a proposed theme replace a person, and do not infer a stable trait from a single conspicuous moment.

The mature responsibility includes an integrated account of the three trajectories and individual portraits for every character whose admitted evidence qualifies under the initiation policy's [self-contained character monograph standard](../../../../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard). Qualification depends on convergent, differentiated evidence with contextual or interpersonal variation and meaningful constraints or counterexamples; a role label, one memorable moment, popularity or appearance count is insufficient. Eligibility is not restricted to the three leads: supporting characters, trainers, adults and any other evidenced person must be considered. Absence from a dedicated ledger is not disqualification.

Record future canonical qualification decisions in the mutable character-monograph qualification section of [UM_RTTT_READINESS_AUDIT.md](../05_Run_State/UM_RTTT_READINESS_AUDIT.md), no later than specialist-synthesis readiness and again whenever a material revision changes relevant history, behavior, relations or speech evidence. Each actual assessment records stable character identity, film/edition boundary, outcome, source-grounded rationale and largest gaps, next review trigger, and monograph path once a real portrait exists. Bootstrap has no qualification outcomes; independent team notes remain noncurrent and do not populate this canonical decision state. Use exactly these outcomes:

| Outcome | Meaning and action |
| --- | --- |
| `QUALIFIED_PENDING` | A differentiated portrait is supported; producing the monograph is an outstanding obligation |
| `COMPLETE_AT_BOUNDARY` | A real monograph meets the standard at its stated boundary and both acceptance properties have passed |
| `DEFERRED_EVIDENCE` | Current evidence is insufficient; record the specific deficiency and reassessment trigger, preserving existing analysis |
| `REASSESS_AFTER_REVISION` | Material new evidence challenges eligibility or the current portrait; preserve the earlier assessment while reviewing it |

The eventual canonical portrait naming is `06_Synthesis/Characters/UM_RTTT_<KEY>_CHARACTER_MONOGRAPH.md`, relative to the installment root, where `<KEY>` is a stable documented character key, with `artifact_type: character_monograph` and complete authority metadata. This is a naming rule, not a link to or request for a placeholder. Create the real document when evidence qualifies it and its later production is authorized; there is one current portrait per character subject/continuity at a declared boundary. The film observations, `CS`/`RS` histories, Japanese language evidence, AV observations, claims and counterexamples supply its evidence. They verify and deepen the portrait but do not carry information omitted from it. The independent-reading phase collects differentiated evidence for future portraits and does not produce final monographs.

Before a monograph is accepted, promoted, integrated as current or recorded `COMPLETE_AT_BOUNDARY`, record **self-containment** and **fidelity** as separate results in the acceptance/integration record and reference them from the qualification decision. Self-containment tests whether the monograph alone answers representative questions about personality, motives, cognition, typical and exceptional decisions, speech, directed relationships, ordinary preferences, development, conditional reactions and uncertainty. Fidelity independently checks load-bearing interpretations against source locators and current claims. Unknown dimensions are explicitly bounded, not invented to complete a form. The portrait must address the standard's full coverage responsibilities and remain readable without retrieving neighboring files merely to reconstruct the person. A claim grid alone is insufficient.

`QUALIFIED_PENDING` creates a production obligation. A bounded task may leave it pending, but specialist/full-installment readiness and release audits must list every outstanding portrait, and none may call the character layer complete while any remains. Unassessed means neither qualified nor rejected. Qualification is an evidenced judgment, not an additional approval request. This task does not initiate behavioral simulation or reconstruction-capability grading.

For relationships, retain directed state, context, ambiguity and asymmetry. A dyadic study earns a distinct home only when it has a substantial evidence-based argument beyond the three-character account. Rivalry, empathy, friendship, admiration, intimacy and possible romantic subtext are alternatives to assess, not a fixed ladder. Do not promote a franchise-wide relationship from one version's evidence.

## 5. Specialist responsibilities and dependency order

These are anticipated analytical responsibilities, not conclusions or a demand for one file per topic:

| Responsibility | Inputs and readiness | Scope |
| --- | --- | --- |
| Three protagonists and meanings of excellence | Complete-film state histories, adverse cases, wording and relevant performance evidence; cross-model acceptance before canonical synthesis | Compare goals, public/private identities, duty and response to outcomes without fixed archetypes |
| Rivalry and interpersonal recognition | Directed relation history, gestures/dialogue and counterexamples | Test empathy, growth, intimacy and alternative social readings |
| Racing as audiovisual narrative | Accepted race/AV records, resolved load-bearing motion/edit/audio questions | Explain viewer experience using spatial, temporal and sound evidence |
| Visual/musical dramaturgy and film form | Continuous-film recurrence index including titles, credits/vocal placement, transitions, differences and negative cases | Test feature-length dramatic and formal patterns and their narrative function |
| Historical adaptation, if later authorized | Independently cited racing records plus film observations, kept separate | Preserve/rearrange/personify/transform hypotheses; no inferred authorial intention from resemblance |

Specialist contribution may begin as bounded source reading during the complete-film operation, but it must name its actual frontier and remain nonfinal. The integration order is: verified film source and integrated architecture → independent team observations and freezes → team critical review/internal reconciliation → noncurrent team package freeze/publication → separately authorized cross-model reconciliation and required evidence completion → canonical source-reading acceptance and synchronized longitudinal/claim state → later authorized specialists/character accounts → architecture/role-gap check → full installment synthesis → source/claim/link/readiness audit → optional release/freeze. Reconstruction, if ever separately authorized, follows its own standards after adequate literary integration.

The full installment synthesis requires the complete film's responsibilities and accepted cumulative state to converge. It must explain and test an argument rather than compile sequence summaries. Lack of an optional episodic comparison or historical enrichment does not invalidate adequate film analysis; an edition-comparison or historical-adaptation claim itself cannot be complete without the relevant separately authorized source record. Sequential or independent-team completion does not automatically authorize definitive specialist or full-series synthesis.

## 6. Time, knowledge, contradiction and revision

Retain three distinct orders: presentation/disclosure order, inferred fictional chronology and external historical chronology. Record a character's knowledge at the scene, each participant's checkpoint/whole-film knowledge and the project's admitted frontier independently. Later evidence may revise an earlier interpretation without rewriting the earlier prospective freeze. Whole-film retrospective commentary must name its later boundary. Keep the continuous film clock distinct from fictional chronology and any retained historical episode locators.

Apparent conflicts are first classified: source/version difference; translation or timing issue; character ignorance/deception; subjective presentation; editorial ambiguity; external-history difference; or possible actual inconsistency. Do not harmonize them by guessing. Route source identity and offsets to the inventory; wording to Japanese verification; temporal/performance questions to the AV queue; interpretation to the claim ledger; franchise/edition divergence to the franchise integration register.

The claim ledger retains original formulation, supporting/adverse IDs, alternative explanation, epistemic status and confidence, revision date/frontier and downstream effects. Use `PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT` or `OPEN`. A rejected claim keeps its ID and evidence trail. Internal revisions cascade to affected team state and film interpretation; later accepted revisions cascade to appropriate canonical state and synthesis. Frozen bytes receive an attributable erratum or successor. Agreement among models is not evidence promotion.

## 7. AV method family and evidence dependencies

The governing method's [AV companion and reconciliation profile](UM_RTTT_ANALYTICAL_METHOD.md#6-av-companion-racing-performance-and-musical-form) are part of this architecture. Text wording and exact frames have their own evidentiary routes; continuous movement, voice, music and timing need verified channels. Their cumulative home during independent reading is each team's AV ledger, joined to its race/character/claim IDs; the canonical AV home receives only later accepted findings. Raw derivatives stay outside Git.

For each film sequence, the team verification queue states neutral questions, source/continuous-clock interval, actual requirement and escalation state. The reviewer freezes independent observation before receiving the proposed claim. The integrator applies the corpus reconciliation protocol within the team, adopts adequately anchored findings into noncurrent working ledgers, records scope and limitations, and preserves unsettled load-bearing items as provisional. Preferred principal `CONTINUOUS_AV` depends on verified synchronized perception; `BUNDLE_MEDIATED`, Japanese `TEXT`, `STILL_IMAGE`, verified audio-only and deterministic routes keep their own claim permissions. The owner's authorization for the existing OpenAI audio harness does not establish continuous-AV perception: preserve actual model/request/response/usage provenance, qualify auditory capability, anchor findings and retain Japanese wording checks. No arbitrary spending cap or repeated permission step is introduced. An actual missing capability is recorded as a concrete unresolved requirement, not solved by sampling claims beyond what stills show.

## 8. Owners, stage routing and handoff

Use the simplest adequate `LOCAL_ONLY` arrangement for source access, extraction, film work and Git integration in this bounded project; a separately authorized audio harness is an evidence route within that arrangement, not proof of a different perceptual lane. Each independent team has a principal/integrator, independently contributing source-aware specialists and a distinct critical reviewer. Allocate Japanese dialogue/performed characterization, psychology/directed relationships, visual direction/editing, music/voice/sound and racing responsibilities where capability and evidence density justify them; add a verified AV specialist for required temporal/performed evidence when available. The complete film is not preapproved for reduced participation. The principal sees the full film; others inspect scope appropriate to their assignments. Fresh independent contexts must not inherit the principal's working conclusions, and specialists freeze their own observations before that exposure.

One active writer owns each mutable artifact. Specialists return contributions; each team integrator serializes only its team's five-ledger and checkpoint updates. The film transaction preserves assignment, context separation, independence/exposure, actual source coverage, observation freezes, significant observations, counterreadings, critical-review findings, corrections and integrator disposition. Team ledgers are separate working sets, not permanent per-agent character ledgers. Before independent observation/interpretation freeze, no Codex analyst inspects Gemini analytical files, messages, summaries, review findings or PR conclusions; equivalent within-team controls apply. Record accidental exposure and distinguish unaffected from subsequently informed findings. If independence or required source perception is unavailable, preserve valid work and leave the affected completion/accepted high-water pending under the exact blocker.

There is exactly one project-level execution declaration at the canonical entrypoint. Its unit is `RTTT_FILM_BD`; authorized start and terminal use that token, and when active both next-operation fields use the same token. In the present blocked preparation state both next-operation fields use `NONE_PENDING_FILM_READINESS`. It covers the authorized independent film operation and records that eventual canonical acceptance is withheld pending separately authorized cross-model reconciliation. While preparation is outstanding it truthfully remains blocked with a CLOSED lock. After architecture integration and actual prerequisite verification, a final Phase A preparation transaction records the satisfied requirements and opens/activates that same declaration before reading; no team creates another canonical run or opens the lock by assertion. Each team records local progress and freeze status without a `sequential_execution` declaration. Completing the Codex package does not mark the project run completed or advance its accepted high-water.

| Operation | Reasoning class | Accountable owner |
| --- | --- | --- |
| Checksums, manifest copying and explicit-path checks | ROUTINE_FAST | Source/integration operator |
| Edition/readiness reconciliation and locator verification | BOUNDED_STANDARD; escalate ambiguous identity | Source operator and integrator |
| Film reading and interpretive state updates | SUBSTANTIVE_ANALYSIS | Each team's principal plus independent specialists/reviewer |
| Character/relationship and audiovisual specialist argument | DEEP_SYNTHESIS | Assigned specialist, with independent review |
| Architecture amendment or final integrated synthesis | DEEP_SYNTHESIS; quality-first where propagation risk warrants | Integrator/assigned synthesis author |

Reasoning classes do not certify perception or grant source authority. Record actual configuration only when observed. For a substantial cross-session handoff, use the [handoff contract](../../../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md): exact integrated architecture basis and source frontier, full named artifacts and hashes, required coverage, open claims, target paths, permitted edits and receiver acceptance. Record the exact integrated architecture commit in the neutral team basis/freeze records, not as stale entrypoint prose. Check base drift before replacement and preserve supported detail and historical freezes. An abstract alone cannot transfer substantive analysis.

After independent freeze, publish only the team's designated paths on the continuing `series/uma-musume` branch and reuse its applicable open PR. Use an isolated workspace, exact-path staging, current main/remote-head reconciliation, non-force pushes and the required exact-head audit, preserving intervening author and housekeeping commits. A non-analytical publication worker may synchronize the repository without relaying the other team's conclusions. The teams do not modify shared analytical state after Phase A or overwrite each other's contributions. Repository integration does not promote noncurrent analysis; an unrepresentable publication remains a documented blocker with the frozen package preserved, never a reason to retype a reading or weaken controls.

## 9. Franchise reconciliation boundary

The root README and franchise integration register remain the franchise-level discovery and comparison surfaces; this installment is their only initial analytical responsibility. A recurring character name does not prove continuous identity, knowledge or relationship state across games, manga, television and films. Admit another installment only under its own scope, witness inventory and method fit. Cross-installment claims require local evidence from each side and explicit continuity/version labels. Historical similarities belong to context until argued, never to shared fictional canon by default.

A future comparison with the original episodic release requires both actual versions, separate source IDs/clocks, a source-to-source correspondence table, and a separately authorized bounded question about additions, omissions, order, sound or staging. Retained historical records do not establish current possession or admission of the web episodes. Their absence does not block completion of the theatrical-film responsibility.

## 10. Completion, freeze and amendments

| Boundary | What must be true |
| --- | --- |
| Bootstrap complete, historical | Navigation, paired foundations, usable ledgers/templates, real source reconnaissance and explicit remaining gates exist; no episode analysis claimed |
| Film reading eligible | Revised architecture integrated into main; applicable initialization conditions met and final Phase A readiness activation opens the one project lock; actual film hash/edition/completeness/clock/Japanese route and evidence capabilities verified; independent roles and recoverable owner scope recorded |
| Independent team contribution complete | Section 3 team contract satisfied; no concealed required-channel gap; internal reconciliation, noncurrent five-ledger set, handoff and freeze manifest complete |
| Current authorized phase stopped | Codex package frozen before Gemini exposure and published with exact-head audit, or a precise material evidence/publication blocker documented; no canonical acceptance or synthesis claimed |
| Sequential corpus canonically complete, later gate | Complete film accepted only after separately authorized cross-model reconciliation and required evidence resolution, with accurate frontiers; episodic release not required |
| Longitudinal state reconciled | Evidence and state/claim histories consistent, meaningful contradictions preserved |
| Specialist-ready | Required inputs and formal/character/historical evidence fit the declared responsibility; every character with differentiated evidence has a recorded qualification assessment |
| Installment synthesis-ready | Required specialist responsibilities resolved or legitimately scoped; architecture/role-gap check completed; outstanding qualified portraits listed and character layer not called complete while any remain; explicit synthesis authority recovered |
| Audited/released | Scope, quotations, evidence links, epistemic states, names/references and applicable repository checks pass; all outstanding portrait obligations listed with no false character-layer completion; any freeze and its limits explicitly recorded |

The historical bootstrap does not request a run closure or terminal byte seal: no sequential reading existed to seal. Preserve its checkpoint, manifest and original episode-template provenance. Independent package freezes are team analytical freezes with hashes, not a competing canonical run closure or a terminal source seal. Shared current-state and canonical ledgers are changed only by the proper Phase A preparation or later authorized acceptance transaction; team-local state remains mutable until its freeze, then corrections use attributable errata or successors. Accepted prospective freezes and any later explicit byte seals remain protected. Publication and `main` integration are separate repository controls; no architecture state substitutes for an exact-head audit.

Amend this architecture when a recurring independently accumulating dimension affects later synthesis and cannot be served by an existing home. Record version, evidence for need, changed responsibilities, affected current-state routes and bounded backfill, if material. Do not create new roots because a session or model changes. Optional questions may stay unresolved; do not invent an unrelated governance barrier or require an episodic or full-franchise corpus before the film can be studied.

| Version | Change |
| --- | --- |
| 1.0 | Initial four-episode architecture and explicit synthesis responsibilities; zero accepted narrative records |
| 1.1 | Existing V1 revised to the sole Blu-ray film unit, continuous-clock checkpoints, independent noncurrent five-ledger team sets, one project execution declaration and a later cross-model canonical-acceptance gate |
