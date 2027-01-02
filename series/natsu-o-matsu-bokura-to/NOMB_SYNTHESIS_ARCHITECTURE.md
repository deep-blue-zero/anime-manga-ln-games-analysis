---
title: "Natsu o Matsu Bokura to, Uchuuhikoushi no Hakkotsu Shitai — synthesis architecture"
series: natsu-o-matsu-bokura-to
artifact_id: NOMB_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: NOMB-G1
version: "1.1"
status: canonical
authority_scope: "INITIAL one-lane single-volume prose-novel longitudinal architecture and derived-use contract"
source_boundary: "Japanese single-volume prose novel (V01) metadata verified from the 2026-12-26 Calibre import and Drive propagation manifests; no narrative admission or inspection"
canonical_home: series/natsu-o-matsu-bokura-to/NOMB_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: NOMB_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

NOMB-G1 is the single project at `series/natsu-o-matsu-bokura-to/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](NOMB_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is one Japanese prose novel, 夏を待つぼくらと、宇宙飛行士の白骨死体; author, publisher and label are unrecorded in the manifests. It has not been inspected. The intended corpus explains character development and decisions, directed relationships within and around any group the text presents, who knows what and when, how the narration discloses and withholds, any investigative reasoning and its open questions, chronology and the relation of present and past, the handling of death and remains, ordinary life alongside crisis, and Japanese register and ruby, without importing adaptations, outside summaries or genre expectation.

The title suggests concerns with time and waiting, a group speaking as "we", an astronaut and skeletal remains. This architecture is designed to serve such a premise if the text bears it out and to be revised at the first-unit review if it does not (§8). Because the cast's ages are unknown, the method's [age, consent and sensitive-content gate](NOMB_ANALYTICAL_METHOD.md#age-consent-and-sensitive-content-gate) binds every home and role defined here.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](NOMB_SOURCE_INVENTORY.md) owns one witness alias in one lane, the unit-mapping control, witness verification, edition questions and source gaps. The single volume is the prospective primary witness after authorized admission, admitted unit by unit. Paratext (cover, title page, table of contents, epigraph, any illustrations, afterword, commentary, publisher material) stays component-specific. Adaptations, translations, other editions, outside summaries and audio are excluded; a second edition or lane would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](NOMB_PERSON_RELATIONSHIP_LEDGER.md), [disclosure, chronology and narration ledger](NOMB_DISCLOSURE_CHRONOLOGY_AND_NARRATION_LEDGER.md), [claim ledger](NOMB_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](NOMB_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity (with a verified or unverified age status), state, knowledge, presence, directed-edge, expression and qualification schemas. Knowledge and presence carry their own fields because a discovery of remains, and a title that pairs a group with a death, make who knows what, who is present, missing or dead, and by whose account, plausible recurring questions. The disclosure, chronology and narration ledger exists because, in a prose source, what the text discloses to whom and when, the time at which each event sits, and the narrating voice that carries each disclosure need retrieval together; it also holds world-state, remains-handling, ruby, typography and paratext records. If inspection shows no investigation, no non-realist element or no material remains, those schemas stay empty and the decision is recorded; the ledger continues as a disclosure, chronology and narration ledger. The claim ledger also holds owner flags for the sensitive-content gate. Neither ledger replaces full prose.

Future `readings/` holds each unit's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, narration, investigation and chronology arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, one volume, owner-defined sub-volume units, paratext classes, excluded adaptation/translation/summary |
| 5.3 Sequential output | Method complete-unit contract; full prose plus every cumulative home; required [current-unit story synopsis](NOMB_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, disclosure/chronology/narration and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7; group members recorded individually |
| 5.6 Specialists | §4–5; narration, disclosure/investigation, chronology and relationship duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → unit/section/spine member/paragraph/character span |
| 5.8 Revision | Claim ledger; open questions, forecasts, owner flags, earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Person ledger knowledge and presence events, place/time records, narrator time of telling, prospective method and REVEALED_NOT_NEW |
| 5.10 Contradiction | §6; witness, narrator, layer and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; unit mapping, admission, reading, first-unit review, disclosure reconciliation, readiness, validation and freeze distinct; sensitive-content gate binding throughout |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, question, forecast, flag and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Narration, focalization and reliability | Narration segments; NARRATION claims | Narrator's account kept apart from world fact; per-act reliability; a narrated "we" resolved into its members; withholding as disclosure choice | initialized |
| Knowledge, secrets and disclosure | Knowledge events; disclosure records; DISCLOSURE claims | Separate development from reader disclosure; who knows what when | initialized |
| Open questions, investigation and forecasts | Claim ledger questions and predictions; disclosure records | Prospective freezes and adjudication; clue, testimony, document, inference and confession separated; no hindsight foresight | initialized; reviewed after unit 01 |
| Chronology, time and waiting | Place/time records; CHRONOLOGY claims | Story time, time of telling and disclosure order kept apart; anticipated events attributed | initialized |
| Presence, absence and death | Presence events; place/time records | Who is present, absent, missing, dead or believed so, by whose account | initialized |
| Death, remains and harm | Remains-handling records; CONTEXT/ETHICS claims | Minimal description; identity and time established only as the text establishes them | initialized; reviewed after unit 01 |
| World state and the unexplained | World-state records; WORLD_RULE claims | Claimed, narrated, demonstrated, inferred and label layers kept apart | initialized conditionally; retired at the first-unit review if the story is wholly realist |
| Directed relationships and group dynamics | Independent edge events | Relational change and asymmetry mandatory; a group never treated as one subject | initialized |
| Ordinary life and low-stakes conduct | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register and ruby | Source-verified expression samples; ruby and typography records | Written-expression interpretation; no performed voice | initialized |
| Age, consent and sensitive content | Identity age status; owner flags in the claim ledger | Category-level framing only; never reproduced or elaborated; flagged to the owner | initialized; binding from the first unit |
| Recurring imagery and motifs | Pattern records; MOTIF claims | Occurrences with counter-instances; the title never supplies meaning | deferred to recurrence |
| Communities, families, schools and institutions | INSTITUTION claims | Specialist only if independent recurring work emerges | deferred to recurrence |
| Cover, illustrations and paratext | Paratext records; source inventory | Never override prose or establish age; partial modality declared | initialized; inventory at first inspection |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Adaptation, translation and summary claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent disclosure and narration reading

For each future authorized reading of a unit, the principal verifies the locked witness, the owner-defined unit boundary and the inspection route (Japanese TEXT with ruby preserved, plus STILL_IMAGE for the cover, any illustrations and any image-rendered text), reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full unit and works in a separate context before seeing the principal's draft. The default specialist assignment is the unit's most consequential disclosure sequence: a discovery, a reveal, an answered or reframed question, a shift between present and past, or a passage in which the narrator withholds or misleads. Reconstruct who tells what, with what knowledge at the time of telling, what each participant knows before and after, what the text demonstrates against what a character or the narrator claims, where the sequence sits in story time, and which earlier details were prospectively flagged, tying each step to exact passages and a named person's action, knowledge or response. If adequate inspection finds no consequential sequence of that kind, the specialist records that result with the passages inspected and takes another dimension the unit warrants, such as directed relationships and group dynamics, presence and knowledge, chronology, narration and reliability, ordinary conduct or Japanese register; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether the narrator's account, or a narrated "we", has been adopted as world fact or as every member's view, whether a character's statement is treated as demonstrated, whether a clue is being credited as prospective after a later reveal, whether a later disclosure has been read back into an earlier horizon, whether story time and order of telling have been conflated, whether the title's wording has been given meaning the text does not support, whether an outside summary, an adaptation or genre expectation has entered the reading, whether a withheld identity (including that of remains) has been merged or split too early, whether a ruby reading has been collapsed to one layer, whether death, remains or harm are described beyond need, whether any person's age has been assumed rather than read, whether material under the sensitive-content gate has been recorded beyond category-level framing or left unflagged, and whether Japanese wording or another character's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge and presence states, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The unit's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, passages each participant inspected, located observations, alternatives, review challenges, owner flags raised and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A group named by the text may earn its own study if group-level dynamics recur independently of the individual edges. A narration study may be earned if the narrating voice, its reliability or a change of narrator carries sustained argument. An investigation-and-disclosure study may be earned once questions, clues and their dispositions recur enough to need a sustained argument. A chronology study may be earned if the relation of present and past carries the work's structure. A motif study is earned only by recurrence in the text, never by the title. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, knowledge, presence and disclosure, chronology, narration and focalization, the handling of death and remains (unless the first-unit review finds them immaterial and records why), any world-state propositions the text raises, ordinary life and Japanese register. The narration and disclosure responsibilities are mandatory: in a prose source the narrating voice is the only evidence of what is told, when and by whom. They do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, narrator's account versus depicted event, claim versus demonstration, a member's view versus a narrated group view, ordinary versus crisis context, actual development versus new disclosure, and counterexamples. Age is stated only as the text states it. Studies, monographs and syntheses apply the sensitive-content gate exactly as readings do: category-level framing only, never reproduction or elaboration.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal, knowledge and presence state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters and the narrator where the narrator is a person in the story. Record identity, age status and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/NOMB_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness, edition and extraction basis before interpreting a discrepancy. Then verify source layer (narration, speech, thought, document, rumour, ruby), the narrator and their time of telling, wording, attribution, chronology and frame. Distinguish a narrator's partial or mistaken account, a different narrator's account, a group view that a member does not share, self-presentation, reader disclosure, a speaker's deception, a proposition not yet understood, different context and genuine inconsistency. Never "correct" the prose analysis from an adaptation, outside summaries, general knowledge of the work or genre expectation.

Production order: unit mapping and owner unit decision → source binding and authorized OPEN run → unit 01 reading with synchronized person, disclosure/chronology/narration and claim state → first-unit architecture review → ordered readings of the remaining units → a semantic checkpoint at the unit nearest the volume's midpoint and at the end of the volume → source completion audit → longitudinal reconciliation, including a disclosure audit that rereads earlier knowledge, presence, chronology, world-state, narration and question states at their own horizons → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Unit mapping | Spine and printed part/chapter map verified; proposed unit boundaries recorded; owner unit decision before admission |
| Admission | Exact witness and ordered spine map, owner-defined unit, adequate Japanese text route with ruby, adequate STILL_IMAGE route for the cover, any illustrations and any image-rendered text, owner scope and OPEN state |
| Unit completion | Full causal, narrational and counterreading prose, section coverage, required updates, owner flags raised where the sensitive-content gate applies, and exit freeze |
| First-unit architecture review | Author and label from apparatus, genre, narrative mode and narrator, chapter grammar of the locator, ruby handling and paratext classes checked against unit 01; investigation, world-state and remains-handling homes confirmed, revised or retired with a recorded reason; unit boundaries for the remainder confirmed |
| Sequential completion | Actual authorized coverage of every owner-defined unit; the single supplied volume is not a claim about sequels or related works |
| Disclosure reconciliation | Knowledge, presence, chronology, world-state, narration and question records and REVEALED_NOT_NEW tags checked against later disclosures without hindsight rewriting; prospective clue credit audited; accounts by different narrators compared as accounts |
| Longitudinal reconciliation | Person, knowledge, presence, edges, expression, chronology, narration and claims align to one horizon; owner flags reconciled |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/narration/disclosure/chronology claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; open questions resolved or legitimately bounded as unresolved |
| Final validation | Witness, causal/counterreading, adaptation/summary/genre contamination, title-meaning overreach, age-assumption and sensitive-content-gate compliance, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: unit/witness/section horizon, narrator and focalizer, situation and stakes, presence, interlocutor, speech, behavior, inner presentation, report, observer role and inference, knowledge state, age status as the text states it, locator, reading and claim route, Japanese status, counterevidence and limits. First-person narration, including a narrated "we", and interior monologue are observation channels of a particular voice, not direct mind access; a narrator's account of another person's mind is that narrator's inference. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, narrator coverage, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + current state + knowledge → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, Japanese register and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Outside summaries, genre convention and the title cannot supply missing psychology, identity or world rules.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen, or known from outside descriptions, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. No model, test prompt, generated scene or dialogue may depict romantic or sexual content involving a minor or a person whose age is unverified; the sensitive-content gate applies to every derived output. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. A first-unit architecture review is mandatory: after unit 01 is accepted, confirm or revise the premise-dependent homes (investigation, world state, remains handling), the narrator and focalization controls, the chapter grammar of the locator, the unit boundaries for the remainder of the volume, the ruby and orthography controls and the specialist default before unit 02 is admitted. Review again whenever a unit changes narrator, narrative mode or story time in a way the homes do not serve, at the midpoint checkpoint, on any new source or edition, at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry. The architecture is kept proportional to a single volume: no long-series phase structure or additional ledger is created without recurring independent evidence.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, unit decisions, observation events, open questions, forecasts, owner flags and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2027-01-02 | INITIAL one-lane single-volume prose-novel architecture; owner-defined sub-volume units; narration and disclosure mandatory; investigation, world-state and remains-handling homes conditional on first-unit review; age, consent and sensitive-content gate binding on every role; adaptations and outside summaries excluded; no narrative claims |
| 1.1 | 2027-01-02 | Admission gate names the STILL_IMAGE route beside Japanese TEXT with ruby, matching the principal's inspection route; media recorded as LIGHT_NOVEL from the publisher's catalog (NOMB-SRC-E02); lock CLOSED and all other gates unchanged |

## 9. Execution and retrieval

Source and edition mapping, including the unit map, uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, placement assessments, monographs, relationship, narration, investigation and chronology studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified Japanese TEXT access that preserves ruby, plus STILL_IMAGE access for the cover, any illustrations and image-rendered text, owns readings and cumulative state. A single volume does not require the long-series protocol's phase structure, though its handoff and synthesis provisions apply where useful. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source and unit horizon, actual inspection state, open questions, owner flags and debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, disclosure/chronology/narration and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
