---
title: "An Autumn in Amber, a Zero-Second Journey — synthesis architecture"
series: an-autumn-in-amber
artifact_id: AIA_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: AIA-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL one-lane light-novel longitudinal architecture and derived-use contract"
source_boundary: "Japanese light-novel single volume: Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/an-autumn-in-amber/AIA_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: AIA_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

AIA-G1 is the single project at `series/an-autumn-in-amber/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](AIA_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is the Japanese edition of 琥珀の秋、０秒の旅, one supplied volume. It has not been inspected. The intended corpus explains character development, directed relationships, narration, focalization and interiority, chronology and memory, lived time against the world's clock (including any stopping or suspension of time the text establishes), any journey the text presents, ordinary life, Japanese expression, and the bounded role of illustrations, without importing adaptations, translations, web summaries or the author's other works. Age, consent and sensitive-content framing is handled under the method's [gate](AIA_ANALYTICAL_METHOD.md#age-consent-and-sensitive-content-gate), which binds every artifact class below.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](AIA_SOURCE_INVENTORY.md) owns one witness alias in one lane, witness verification and source gaps. The prose is a prospective primary witness after authorized admission. Illustrations, if present, are a secondary, paratextual channel inside the same witness, inspected in the STILL_IMAGE lane and never allowed to override the prose. Apparatus (cover, colour inserts, maps, character introductions, afterword, bonus material, previews) stays component-specific. Adaptations, translations, serialization or web versions (none checked) and the author's other works are excluded.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](AIA_PERSON_RELATIONSHIP_LEDGER.md), [time, journey and chronology ledger](AIA_TIME_JOURNEY_AND_CHRONOLOGY_LEDGER.md), [narration, voice and illustration ledger](AIA_NARRATION_VOICE_AND_ILLUSTRATION_LEDGER.md), [claim ledger](AIA_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](AIA_BOOTSTRAP_REVIEW.md) and routing descriptor.

- The person ledger holds typed identity (with name evidence and age status), state, knowledge, directed-edge, expression and qualification schemas.
- The time, journey and chronology ledger exists because the title's wording ("zero seconds", "journey") makes a departure from ordinary clock time and a sequence of places plausible recurring responsibilities: discourse, story, lived and knowledge orders, memory accounts, any suspension of time and any route need their own retrieval. Its suspension and route schemas are conditional and stay empty if the text presents time as running ordinarily or presents no journey.
- The narration ledger exists because narrative mode, focalizer, temporal stance, reliability and illustration placement condition every claim in a prose volume. It also holds content flags and owner flags under the gate.

No ledger replaces full prose.

Future `readings/` holds the volume's full argument, and its tranche readings if the owner authorizes tranches. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, chronological, journey and narrational arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, one volume, prose and illustration channels, apparatus classes, excluded adaptations/translations/other works |
| 5.3 Sequential output | Method complete-volume and tranche contract; full prose plus every cumulative home; required [current-unit story synopsis](AIA_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, time/journey/chronology, narration/illustration and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; chronology and lived-time, journey, narration/focalization, relationship and illustration duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → volume/chapter/spine/paragraph or image occurrence |
| 5.8 Revision | Claim ledger; earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Time ledger (discourse, story, lived and knowledge orders; memory accounts; conditional suspension, duration, rule, effect and route records), person-ledger knowledge events, prospective method and tranche frontiers |
| 5.10 Contradiction | §6; witness, layer, focalizer, attribution, temporal-order and clock-versus-lived-time checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization, chronology placement and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, owner-flag, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast, chronology-placement and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Chronology and memory | Chronology anchors, event placements, memory accounts; discourse, story and knowledge orders | Separate development from reader disclosure; every event placed by record, not by position in the volume | initialized |
| Suspension of time, lived duration and effects of action | Conditional suspension, time-state, elapsed-time, temporal-rule and effect records plus full prose | Lived time kept apart from the world's clock; what moves and what is still evidenced, never assumed; rule status kept separate from a character's theory | initialized; suspension schemas close NOT_APPLICABLE if the text presents time as running ordinarily |
| Journey, route and place | Conditional route records; place names in source form | Order of places, means and stated spans from the text; real geography only as CONTEXT | initialized; route schema closes NOT_APPLICABLE if the text presents no journey |
| Knowledge | Person-ledger knowledge events indexed to story and lived horizons | Who knows what, when, and how | initialized |
| Directed relationships | Independent edge events at each party's horizon | Relational change and asymmetry mandatory | initialized |
| Narration, focalization, temporal stance and reliability | Narration ledger segments plus full prose | Per-act reliability account mandatory | initialized |
| Interiority | Interiority chains plus full prose | Explicit/inferred/not-shown links kept | initialized |
| Ordinary life, school, work, family and travel | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese register, names and wording | Source-verified expression, name-evidence and wording records | Written-expression interpretation; no performed voice | initialized |
| Illustrations and paratext | Narration ledger illustration and paratext records | Placement and prose/image relation stated; never overriding prose | initialized |
| Age, consent and sensitive content | Content flags with owner flags; age status in identity records; ETHICS claims at framing level only | Method gate: framing-level records only, owner flag before acceptance, no reproduction or elaboration | initialized (gate); zero flags |
| Season, colour, light and recurring motifs | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Adaptation, translation or other-work claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent prose, time and journey reading

For each future authorized reading of the volume or a tranche, the principal verifies the locked witness and the Japanese TEXT and STILL_IMAGE inspection routes, reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full unit context and works in a separate context before seeing the principal's draft. The default specialist assignment is the unit's chronology and time. The specialist places each consequential event in discourse order, story chronology and each participating person's lived order, records what the text shows moving and still and what it establishes about lived duration against the world's clock, records who knows what at each point, follows any journey leg by leg, and ties each placement and its strongest rival to exact paragraphs. Then the specialist takes the unit's most consequential relationship sequence and compares what the narration asserts with the conduct and speech the text shows. The specialist also checks each illustration placed in or before that sequence against the prose. If the text presents time as running ordinarily, presents no journey, and adequate inspection finds no ordering question of consequence, the specialist records that result with the passages inspected and takes another dimension the unit warrants, such as narration reliability, ordinary conduct or Japanese expression; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether:

- the narrator's account has been taken on trust;
- represented interiority has been over-read;
- a character's stated rule, count of days or memory has been treated as established;
- an event has been placed in time by its position in the volume rather than by evidence;
- lived time and the world's clock have been conflated, or something not mentioned has been assumed to move or to be still;
- a place or route has been fixed from real geography rather than from the text;
- an illustration or map has overridden the prose;
- the title's wording, genre expectation, time-stop or journey conventions, the author's other works or outside summaries have entered the reading;
- the age, consent and sensitive-content gate has been applied, with every required owner flag raised and no restricted description written.

Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The unit's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, passages and images each participant inspected, located observations, alternatives, review challenges, raised owner flags and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. If the text stops time, a chronological study may be earned when lived duration, the effects of action in the stilled world and knowledge of the suspension recur independently of any one relationship. If the text presents a journey, a journey study may be earned when places, encounters and the course of travel recur as their own explanatory question. A narrator or focal character may earn a narrational study if reliability, temporal stance or the gap between narration and conduct recurs. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, chronology, lived time and knowledge order, any journey, narration and focalization, interiority, ordinary life, Japanese expression and the role of illustrations. Narration and chronology are mandatory responsibilities because in this prose volume every observation arrives through narration and its placement in time conditions what it can mean. They do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, narration versus shown behavior, memory account versus depicted event, story time versus lived time, what a person does unseen versus before others, ordinary versus heightened context, actual development versus new disclosure, and counterexamples. Interiority attributed to a non-focal person stays an observer's inference unless the text grants direct access. No study, section or monograph contains material the gate restricts beyond a neutral category and locator.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity, source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/AIA_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness and source layer (prose, illustration, paratext) before interpreting a discrepancy. Then verify wording, focalizer, attribution, temporal order, clock or lived measure, and horizon. Distinguish narrator misjudgment, a character's self-presentation, a memory account that differs from a depicted event, a miscount of lived days, an effect of action the text establishes, different context, reader disclosure, illustration divergence and genuine inconsistency. Never "correct" the prose from an illustration, a map, real geography, an adaptation, a translation or a remembered summary.

Production order: source binding and authorized OPEN run → ordered tranche or volume reading with synchronized person, time/journey/chronology, narration/illustration and claim state → owner-flag listing → semantic checkpoints → source completion audit → longitudinal reconciliation → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered spine/chapter map, adequate TEXT and STILL_IMAGE route, owner scope and OPEN state |
| Unit or tranche completion | Full causal and counterreading prose, prose and illustration coverage, chronology placements, required updates and exit freeze |
| Owner flag | Every content flag the gate requires is raised and listed in the transaction record's owner-flag section; no restricted description written |
| Sequential completion | Actual authorized coverage; one supplied volume is not a claim about the work's extent |
| Longitudinal reconciliation | Person, knowledge, edges, chronology, lived time, route, narration, expression and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/chronological/journey/narrational claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded |
| Final validation | Witness, causal/counterreading, chronology, contamination, gate, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: witness/chapter horizon, story-time and lived-time position, place, situation and stakes, interlocutor, speech, behavior, represented thought with its narrational access, report, memory account, observer role and inference, locator, reading and claim route, Japanese status, counterevidence and limits. Narration about a person is an observation channel filtered by its focalizer, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW. A person's state is indexed to the horizon at which it holds; a state at one point in story time or lived time is not projected to another unless the text establishes it.

Rules use trigger + perceived stakes + current state → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Whether a person is observed by others, or acts where no one else can perceive, is a condition the model states explicitly when the text makes it relevant. Appraisal leads to objective, speech act, relationship filter, Japanese register and wording. No acoustic voice is modeled, and an illustration's rendering of a person does not define their appearance or age beyond what the prose supports.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Outside summaries, adaptations and the author's other characters cannot supply missing psychology. No model, probe or generated output depicts or elaborates material the age, consent and sensitive-content gate restricts, and any person whose age is unknown is treated as covered by it.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. Review after the first accepted tranche or volume reading, at source-earned structural boundaries, on any new source or edition, at sequential completion, before specialists and synthesis, and before release. The first review decides whether the suspension and route schemas of the time ledger stay initialized or close as NOT_APPLICABLE, and confirms or corrects the descriptor's media value against the inspected label.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, chronology placements, route records, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2027-01-02 | INITIAL one-lane light-novel architecture with conditional suspension-of-time and route schemas and the age, consent and sensitive-content gate; adaptations/translations/other works excluded; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings, chronology placement and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, monographs, relationship, chronological, journey and narrational studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified Japanese TEXT and STILL_IMAGE access owns readings and cumulative state. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source horizon, actual inspection state (prose and illustrations separately), open owner flags, open debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, time/journey/chronology, narration/illustration and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
