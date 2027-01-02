---
title: "Naruse — synthesis architecture"
series: naruse
artifact_id: NRS_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: NRS-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL one-lane prose-novel longitudinal architecture and derived-use contract"
source_boundary: "Japanese prose-novel volumes 01-03 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/naruse/NRS_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: NRS_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

NRS-G1 is the single project at `series/naruse/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](NRS_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is three Japanese books by 宮島未奈, publisher metadata 新潮社: 成瀬は天下を取りにいく, 成瀬は信じた道をいく and 成瀬は都を駆け抜ける, the first two with the paperback label suffix （新潮文庫）. None has been inspected. The intended corpus explains character development and directed relationships around the figure the titles name, how each story's narrator or focal character perceives and interprets that figure, each narrator's own situation and change, declared undertakings and their pursuit, place, community and story time as the text establishes them, narration, humour and Japanese register including any regional speech, without importing adaptations, translations, publicity, reviews or the analyst's knowledge of real places and events.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed. The linked-story structure, rotating narrators and setting are general-knowledge expectations, and the titles' aims and movement are paratext, not pre-established themes.

## 2. Evidence topology and artifact homes

The [source inventory](NRS_SOURCE_INVENTORY.md) owns three witness aliases in one lane, the volume-order control, the edition-class question, witness verification and source gaps. The three volumes are prospective primary witnesses after authorized admission; the owner may divide a volume into story-bounded tranches with frozen horizons. Paratext (covers, title pages, tables of contents, story title pages, any illustrations, afterwords, commentaries, publisher material) stays component-specific, and an edition-specific piece is classified before it joins its volume. Adaptations, translations, other editions, publicity, reviews, tourism material and outside summaries are excluded; a second edition or lane would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](NRS_PERSON_RELATIONSHIP_LEDGER.md), [narration, story and text ledger](NRS_NARRATION_STORY_AND_TEXT_LEDGER.md), [undertaking, place and time ledger](NRS_UNDERTAKING_PLACE_AND_TIME_LEDGER.md), [claim ledger](NRS_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](NRS_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity, state, knowledge, observer-account, directed-edge, address, expression and qualification schemas. Observer accounts have their own record because the expected structure gives the reader the central figure mostly through other people, so what an observer sees, what the observer makes of it and what the figure does must stay apart. The narration, story and text ledger exists because component stories, their narrators and focalizers, their order and overlap, regional speech forms, ruby, typography and embedded texts need retrieval together in a prose source whose narrating voice may change with every story. The undertaking, place and time ledger exists because every title frames its subject as going after something or going somewhere, and because the expected setting names real places and may anchor story time to named events; declared aims, their pursuit and outcome, places and local institutions as the text establishes them, and chronology anchors need one home. If inspection shows no recurring undertakings, or no story time tied to named events, those schemas stay empty and the decision is recorded; the ledger continues as a place and chronology ledger. None of these ledgers replaces full prose. Every record carries a witness, a component-story value (or VOLUME or APPARATUS) and a narrator/focalizer field.

Future `readings/` holds each volume's or tranche's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, observer, undertaking, place and narration arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane of three volumes with optional story-bounded tranches, paratext classes, the edition-class question, excluded adaptation, translation, publicity, review and tourism material |
| 5.3 Sequential output | Method complete-unit contract; full prose plus every cumulative home; required [current-unit story synopsis](NRS_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, narration/story/text, undertaking/place/time and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; observer accounts and the central figure, narrators' own arcs, directed relationships, undertakings, place and community, narration and register, earned homes |
| 5.7 Source route | Claim → reading/study anchor → witness/volume/component story/spine member/paragraph (and ruby or image) |
| 5.8 Revision | Claim ledger; earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Separate publication, volume, story, disclosure, story-time, knowledge and admission orders; per-story chronology anchors and placement records; knowledge events; REVEALED_NOT_NEW |
| 5.10 Contradiction | §6; witness, edition, component, narrator, layer and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization, story placement and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, story placement, first-volume review, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Observer accounts of the central figure | Observer-account records; OBSERVER claims | Conduct, perception, interpretation, reputation and self-report kept apart; cross-narrator patterns tested for independence | initialized |
| Narrators' own situations and change | Person states tagged by story; narration records | Each narrator treated as a person with stakes, not only a lens | initialized |
| Knowledge and disclosure | Knowledge-event fields; disclosure records | Who knows what, when, and what the reader has been told | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory; an observer's view of an edge is not the edge | initialized |
| Undertakings, aims and their pursuit | Undertaking and step records; UNDERTAKING claims | Declared aim, register, pursuit and outcome tied to actions and constraints | initialized; confirmed or narrowed at first-volume review |
| Place, local institutions and community | Place and institution records; PLACE and COMMUNITY claims | Text-established description separated from the analyst's real-world knowledge | initialized |
| Story time and chronology | Chronology anchors and placement records | Per-story anchors; named real events anchor only as the text names them | initialized |
| Component-story structure and overlap | Story records in the narration ledger; PLACEMENT claims | Order, time and retelling mapped from the text before merged states | initialized |
| Narration, focalization and reliability | Narration segments plus full prose | Narrator and focalizer per story and section; reliability per act | initialized |
| Japanese register, regional speech and address | Address fields and expression samples; regional-speech records | Forms as written; dialect labels are the analyst's, with basis | initialized |
| Humour and tone | Expression samples and full prose | Comic presentation kept apart from endorsement, triviality or mockery | initialized |
| Ruby, typography and embedded texts | Narration, story and text ledger | Source forms kept; base and reading separate layers | initialized |
| Ordinary life, routine and low-stakes interaction | Contextual samples | Baseline and counterexample coverage | initialized |
| Paratext and edition-specific pieces | Paratext records | Paratext frames, never overrides; edition-specific pieces classified first | initialized |
| Sensitive matters (illness, ageing, death, family conflict, privacy) | Sensitive-framing records; ETHICS claims | Minimal description; no diagnosis; no moral verdict as thesis | initialized |
| Recurring motifs | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Theme | Claims derived from recurring conflict | Derived, not assigned | deferred to recurrence |
| Real-world and reception context | CONTEXT claims with external basis | May frame questions; never establishes events, dates or motives | deferred |
| Later volumes and series extent | Source inventory only | New witness rows and admission before any claim | N/A at three supplied volumes |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Adaptation, translation, review and publicity claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent story and observer reading

For each future authorized reading of a volume or tranche, the principal verifies the locked witness and the inspection route (Japanese TEXT with ruby preserved, plus STILL_IMAGE for covers, any illustrations and image-rendered text), reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full unit and works in a separate context before seeing the principal's draft. The default specialist assignment is the unit's most consequential sequence in which the story's narrator or focal character watches, joins, resists or is changed by the central figure's conduct, typically around an undertaking: separate what 成瀬 is shown doing and saying from what the observer perceives and concludes, reconstruct the undertaking's declaration, register, steps and outcome, state what changes for the observer and in which direction each relationship moves, and tie each step to exact passages and a named person's action or response. If adequate inspection finds no sequence of that kind, the specialist records that result with the passages inspected and takes another dimension the unit warrants, such as the narrator's own situation, a directed relationship in each direction, place and community, story-time placement, regional speech and register, or humour and tone; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether an observer's interpretation of 成瀬 has been adopted as 成瀬's motive or trait; whether a trait seen in one story has been generalized across stories without independent support, or a cross-narrator pattern accepted without asking whether the narrators echo a shared reputation; whether the titles' hyperbole or aims have been read into the text as thesis; whether the analyst's knowledge of real places, businesses, public figures or dated events has supplied a story fact, date or description; whether reviews, publicity or any adaptation have entered the reading; whether comic presentation has been read as endorsement, triviality or mockery; whether a dialect label has been presented as the text's own; whether an edition-specific piece has been merged without classification; whether a story's time has been assumed from its position in the volume; and whether Japanese wording or another person's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, story placement, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The unit's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, passages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A portrait of the central figure must rest on shown conduct and self-report across several stories and observers, with observer interpretations treated as evidence about the observers unless independently supported; where the books never give the figure's interiority, the portrait says so and bounds its claims. A narrator's portrait covers that person's own situation and change, not only their view of others. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. An undertaking study needs recurring undertakings with checked counter-instances. A place and community study needs located evidence across stories and must keep real-world context labeled. A small case may remain a bounded section.

The mature corpus must account for character and causality, observer accounts and the central figure, narrators' own arcs, directed relationships, undertakings, place, community and story time, narration and component-story structure, humour and tone, and Japanese expression including any regional speech. The observer and narration responsibilities are mandatory because, if the expected structure holds, the central figure is known mainly through other people's stories; they do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, observer interpretation versus shown behavior, reputation versus observation, thought versus speech, a different observer versus development, ordinary versus charged context, actual development versus new disclosure, and counterexamples.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters and each narrator. Record identity, source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/NRS_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness, edition class and extraction basis before interpreting a discrepancy. Then verify component story, narrator and their time of telling, source layer (narration, speech, thought, report, reputation, written or broadcast text, ruby), wording, attribution, story time and frame. Distinguish a narrator's partial or mistaken account, a different narrator's account of the same event, self-presentation, reputation, reader disclosure, development across elapsed time, different context and genuine inconsistency. Never "correct" the prose analysis from reviews, publicity, any adaptation, outside summaries or the analyst's knowledge of real places and events.

Production order: source binding and authorized OPEN run → volume 01 reading, whole or in story-bounded tranches, with synchronized person, narration/story/text, undertaking/place/time and claim state and a placement record for each component story → first-volume architecture review → volume 02 and volume 03 readings in the same way, with a semantic checkpoint after volume 02 → source completion audit → longitudinal reconciliation, including a disclosure audit that rereads earlier knowledge, observer, relationship and chronology states at their own horizons and a cross-story chronology reconciliation → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and edition class, verified volume order and ordered spine and component-story map, adequate Japanese text route with ruby, owner scope and OPEN state |
| Story placement | Accepted record, from the story's own text, giving each component story's position, narrator and focalizer, story time and place, and its relation to earlier stories (continues, overlaps, retells, precedes, stands apart), before its events join cumulative chronology and person states |
| Unit completion | Full causal, observer and counterreading prose, coverage with story and narrator table, required updates and exit freeze |
| First-volume architecture review | Linked-story structure, narrators, setting, story time, undertakings, regional speech, ruby handling, locator grammar and paratext classes checked against volume 01; undertaking and chronology homes confirmed, revised or retired with a recorded reason |
| Sequential completion | Actual authorized coverage; volume 03 as the latest supplied volume is not a series-completion claim |
| Disclosure reconciliation | Knowledge, observer, undertaking and chronology records and REVEALED_NOT_NEW tags checked against later disclosures without hindsight rewriting; accounts by different narrators compared as accounts |
| Longitudinal reconciliation | Person, knowledge, observer accounts, edges, undertakings, places, chronology, address, expression and narration patterns and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context, observer-channel and edition limits stated |
| Specialist convergence | Conflicting person, relationship, observer, undertaking, place and narration claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded |
| Final validation | Witness, causal/counterreading, observer-adoption, real-world and reception contamination, title overreach, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: volume, component story, witness and scene horizon, story time and place, narrator and focalizer, situation and stakes, interlocutor, speech, behavior, narrated interiority, observer perception and interpretation (kept as the observer's), reputation, report, knowledge state, undertaking in progress, locator, reading and claim route, Japanese status, counterevidence and limits. Narrated thought and an observer's reading are observation channels, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps. A subject seen only through others is modeled from conduct, speech and self-report; observer interpretations enter only as data about how others respond.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW and ELAPSED_TIME.

Rules use trigger + perceived stakes + current state + declared aims → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, address term, Japanese register, regional form and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Reviews, publicity, any adaptation, real-world knowledge and character-type stereotypes cannot supply missing psychology.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release; a later component story told by a new observer is a natural diagnostic opportunity. Material already seen, or known from reviews, publicity or any adaptation, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. A first-volume architecture review is mandatory: after volume 01 is accepted, confirm or revise the structure-dependent homes (observer accounts, component-story placement, undertakings, chronology anchors), the narrator controls, the locator grammar, the regional-speech and ruby controls and the specialist default before volume 02 is admitted. Review again whenever a volume changes narrative structure, narrator scheme, place or story time in a way the homes do not serve, at the volume 02 checkpoint, on any new source or edition, at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, placement records, undertaking steps, open questions, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2027-01-02 | INITIAL one-lane prose-novel architecture for three volumes; observer and narration homes mandatory; undertaking and chronology homes initialized from the titles and expectations and subject to first-volume review; story-placement gate; edition-class question recorded; adaptations, publicity, reviews and real-world knowledge excluded as evidence; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, placement assessments, monographs, relationship, observer, undertaking, place and narration studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified Japanese TEXT access that preserves ruby, plus STILL_IMAGE access for covers, any illustrations and image-rendered text, owns readings and cumulative state. Three volumes do not require the [long-series protocol](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md)'s phase structure, though its handoff and synthesis provisions apply where useful. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source and order horizon, actual inspection state, open questions and debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, narration/story/text, undertaking/place/time and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
