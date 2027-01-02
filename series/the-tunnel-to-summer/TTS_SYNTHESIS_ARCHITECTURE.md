---
title: "The Tunnel to Summer, the Exit of Goodbyes — synthesis architecture"
series: the-tunnel-to-summer
artifact_id: TTS_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: TTS-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL one-lane light-novel longitudinal architecture and derived-use contract"
source_boundary: "Japanese light-novel single volume: Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/the-tunnel-to-summer/TTS_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: TTS_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

TTS-G1 is the single project at `series/the-tunnel-to-summer/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](TTS_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is the Japanese edition of 夏へのトンネル、さよならの出口, one supplied volume. It has not been inspected. The intended corpus explains character development, directed relationships, family and household context, narration, focalization and interiority, chronology and the tunnel as a place (its rumours, tested claims, established rules and any difference in elapsed time), ordinary life, Japanese expression, and the bounded role of illustrations, without importing adaptations, translations, web summaries or the author's other works. Age, consent and sensitive-content framing is handled under the method's [gate](TTS_ANALYTICAL_METHOD.md#age-consent-and-sensitive-content-gate), which binds every artifact class below.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](TTS_SOURCE_INVENTORY.md) owns one witness alias in one lane, witness verification and source gaps. The prose is a prospective primary witness after authorized admission. Illustrations, if present, are a secondary, paratextual channel inside the same witness, inspected in the STILL_IMAGE lane and never allowed to override the prose. Apparatus (cover, colour inserts, character introductions, afterword, award or selection notes, bonus material, previews) stays component-specific. Adaptations (general knowledge, not checked, holds that a film and a manga exist), translations, serialization or web versions and the author's other works are excluded.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](TTS_PERSON_RELATIONSHIP_LEDGER.md), [tunnel, time and chronology ledger](TTS_TUNNEL_TIME_AND_CHRONOLOGY_LEDGER.md), [narration, voice and illustration ledger](TTS_NARRATION_VOICE_AND_ILLUSTRATION_LEDGER.md), [claim ledger](TTS_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](TTS_BOOTSTRAP_REVIEW.md) and routing descriptor.

- The person ledger holds typed identity (with name evidence and horizon-indexed age status), state, knowledge, directed-edge, household bond, expression and qualification schemas.
- The tunnel ledger exists because the title makes a tunnel, a season and a parting plausible recurring responsibilities, and because any claim about what the tunnel does, or about how much time passes for whom, conditions every later state, knowledge and age record. Its chronology, place and memory schemas are needed in any case; its rule, elapsed-time, seeking/recovery and lived-time divergence schemas are conditional and stay empty if the text gives the tunnel no anomalous role.
- The narration ledger exists because narrative mode, focalizer, temporal stance, reliability and illustration placement condition every claim in a prose volume. It also holds content flags and owner flags under the gate.

No ledger replaces full prose.

Future `readings/` holds the volume's full argument, and its tranche readings if the owner authorizes tranches. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, family, tunnel-and-time and narrational arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, one volume, prose and illustration channels, apparatus classes, excluded adaptations/translations/other works |
| 5.3 Sequential output | Method complete-volume and tranche contract; full prose plus every cumulative home; required [current-unit story synopsis](TTS_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, tunnel/time/chronology, narration/illustration and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; tunnel-and-time, narration/focalization, relationship, family and illustration duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → volume/chapter/spine/paragraph or image occurrence |
| 5.8 Revision | Claim ledger; earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Tunnel ledger (discourse, story, lived-time and knowledge orders; memory accounts; conditional elapsed-time and divergence records), person-ledger knowledge events and horizon-indexed age status, prospective method and tranche frontiers |
| 5.10 Contradiction | §6; witness, layer, focalizer, attribution, rumour-versus-rule and temporal-order checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization, chronology and elapsed-time placement and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, owner-flag, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast, chronology-placement, rule-status and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Chronology and memory | Chronology anchors, event placements, memory accounts; discourse, story and knowledge orders | Separate development from reader disclosure; every event placed by record, not by position in the volume | initialized |
| The tunnel and other places | Place records plus full prose | Place as described, kept apart from illustration, film design and analyst picture | initialized |
| Tunnel rumours, claims, tests and rules | Conditional rule-statement records plus full prose | Rumour, character claim, test and established rule kept apart | initialized; closes NOT_APPLICABLE if the text gives the tunnel no anomalous role |
| Elapsed time and divergent lived time | Conditional elapsed-time and divergence records; horizon-indexed age status | Measured spans with instrument and reader; no computed duration treated as fact; no age advanced by computation | initialized; conditional as above |
| Seeking, recovery and cost | Conditional seeking/recovery records plus full prose | What is sought, found, lost or paid, as stated versus as shown | initialized; conditional as above |
| Knowledge | Person-ledger knowledge events indexed to story and lived-time horizons | Who knows what, when, and how | initialized |
| Directed relationships | Independent edge events at each party's horizon | Relational change and asymmetry mandatory; romantic or sexual dimensions only as the gate allows | initialized |
| Family, household and loss | Household bond records, memory accounts and person states | Family context as the text establishes it; accounts kept apart from corroboration | initialized |
| Narration, focalization, temporal stance and reliability | Narration ledger segments plus full prose | Per-act reliability account mandatory | initialized |
| Interiority | Interiority chains plus full prose | Explicit/inferred/not-shown links kept | initialized |
| Ordinary life, school, work, family and place | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese register, names and wording | Source-verified expression, name-evidence and wording records | Written-expression interpretation; no performed voice | initialized |
| Illustrations and paratext | Narration ledger illustration and paratext records | Placement and prose/image relation stated; never overriding prose | initialized |
| Age, consent and sensitive content | Content flags with owner flags; age status in identity records; ETHICS claims at framing level only | Method gate: framing-level records only, owner flag before acceptance, no reproduction or elaboration | initialized (gate); zero flags |
| Season, weather and recurring motifs | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Legend or folklore allusion | Wordplay records and CONTEXT claims where the text makes the allusion | Allusion as the text makes it; outside legend never supplies a rule | deferred to first textual allusion |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Adaptation, translation or other-work claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent prose, tunnel-time and illustration reading

For each future authorized reading of the volume or a tranche, the principal verifies the locked witness and the Japanese TEXT and STILL_IMAGE inspection routes, reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full unit context and works in a separate context before seeing the principal's draft. The default specialist assignment is the unit's tunnel and time structure. The specialist classifies every statement about the tunnel as rumour, character claim, test or established rule, places each consequential event in discourse order, story chronology and each participating person's lived time, records each measured span with its instrument, records who knows what at each point, and ties each placement and its strongest rival to exact paragraphs. Then the specialist takes the unit's most consequential relationship or family sequence and compares what the narration asserts with the conduct and speech the text shows, checking each illustration placed in or before that sequence against the prose. If the text gives the tunnel no anomalous role and adequate inspection finds no ordering question of consequence, the specialist records that result with the passages inspected and takes another dimension the unit warrants, such as narration reliability, ordinary conduct or Japanese expression; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether:

- the narrator's account has been taken on trust;
- represented interiority has been over-read;
- a rumour, a character's theory or a single test has been treated as an established rule;
- a duration has been computed and then treated as stated;
- an event has been placed in time by its position in the volume rather than by evidence;
- an illustration has overridden the prose;
- the film, the title's wording, genre expectation, folklore, the author's other works or outside summaries have entered the reading;
- the age, consent and sensitive-content gate has been applied, with every required owner flag raised, no restricted description written and no age advanced by computation.

Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The unit's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, passages and images each participant inspected, located observations, alternatives, review challenges, raised owner flags and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A tunnel-and-time study may be earned if the tunnel's rules, elapsed time, seeking and cost recur independently of any one relationship. A family study may be earned if household relations and loss shape decisions across the volume rather than in one disclosure. A narrator or focal character may earn a narrational study if reliability, temporal stance or the gap between narration and conduct recurs. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, family context, chronology and the tunnel's role, narration and focalization, interiority, ordinary life, Japanese expression and the role of illustrations. Narration and the tunnel-and-time responsibility are mandatory because in this prose volume every observation arrives through narration, and any claim about how time runs for whom conditions what later states can mean. They do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, narration versus shown behavior, memory account versus depicted event, rumour versus rule, story time versus lived time, ordinary versus heightened context, actual development versus new disclosure, and counterexamples. Interiority attributed to a non-focal person stays an observer's inference unless the text grants direct access. No study, section or monograph contains material the gate restricts beyond a neutral category and locator.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity, source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/TTS_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness and source layer (prose, illustration, paratext) before interpreting a discrepancy. Then verify wording, focalizer, attribution, temporal order, lived-time horizon and rule status. Distinguish narrator misjudgment, a character's self-presentation, a memory account that differs from a depicted event, a rumour or theory that the text later contradicts, a measurement error, different context, reader disclosure, illustration divergence and genuine inconsistency. Never "correct" the prose from an illustration, the film, a manga, a translation or a remembered summary.

Production order: source binding and authorized OPEN run → ordered tranche or volume reading with synchronized person, tunnel/time, narration/illustration and claim state → owner-flag listing → semantic checkpoints → source completion audit → longitudinal reconciliation → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered spine/chapter map, adequate TEXT and STILL_IMAGE route, owner scope and OPEN state |
| Unit or tranche completion | Full causal and counterreading prose, prose and illustration coverage, chronology and elapsed-time placements, rule-status classifications, required updates and exit freeze |
| Owner flag | Every content flag the gate requires is raised and listed in the transaction record's owner-flag section; no restricted description written |
| Sequential completion | Actual authorized coverage; one supplied volume is not a claim about the work's extent |
| Longitudinal reconciliation | Person, knowledge, edges, household bonds, chronology and lived time, rule statuses, narration, expression and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/family/tunnel-and-time/narrational claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded |
| Final validation | Witness, causal/counterreading, chronology, rule-status, contamination, gate, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: witness/chapter horizon, story-time and lived-time position, situation and stakes, interlocutor, speech, behavior, represented thought with its narrational access, report, memory account, belief about the tunnel, observer role and inference, locator, reading and claim route, Japanese status, counterevidence and limits. Narration about a person is an observation channel filtered by its focalizer, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW. A person's state is indexed to the horizon at which it holds; a state at one point in story time or lived time is not projected to another unless the text establishes it.

Rules use trigger + perceived stakes + current state → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, Japanese register and wording. No acoustic voice is modeled, the film's performances supply nothing, and an illustration's rendering of a person does not define their appearance or age beyond what the prose supports.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Outside summaries, adaptations and the author's other characters cannot supply missing psychology. No model, probe or generated output depicts or elaborates material the age, consent and sensitive-content gate restricts, and any person whose age is unknown is treated as covered by it.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen, including through the film, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. Review after the first accepted tranche or volume reading, at source-earned structural boundaries, on any new source or edition, at sequential completion, before specialists and synthesis, and before release. The first review decides whether the conditional schemas of the tunnel ledger stay initialized or close as NOT_APPLICABLE, and confirms or corrects the descriptor's media value against the inspected label.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, chronology placements, rule-status classifications, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2027-01-02 | INITIAL one-lane light-novel architecture with a tunnel, time and chronology ledger (conditional rule, elapsed-time, seeking/recovery and divergence schemas) and the age, consent and sensitive-content gate; adaptations/translations/other works excluded; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings, chronology and elapsed-time placement, rule-status classification and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, monographs, relationship, family, tunnel-and-time and narrational studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified Japanese TEXT and STILL_IMAGE access owns readings and cumulative state. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source horizon, actual inspection state (prose and illustrations separately), open owner flags, open debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, tunnel/time, narration/illustration and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
