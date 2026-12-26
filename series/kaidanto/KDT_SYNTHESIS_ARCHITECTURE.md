---
title: "Kaidanto — synthesis architecture"
series: kaidanto
artifact_id: KDT_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: KDT-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL one-lane prose-novel longitudinal architecture and derived-use contract"
source_boundary: "Japanese prose-novel volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/kaidanto/KDT_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: KDT_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

KDT-G1 is the single project at `series/kaidanto/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](KDT_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is six Japanese prose novels by 河野裕, publisher metadata 新潮社, label 新潮文庫, beginning with いなくなれ、群青. None has been inspected. The intended corpus explains character development and decisions, directed relationships, who knows what and when, who is present or absent, the setting's claimed and demonstrated rules, how the narration discloses and withholds, ordinary life alongside crisis, colour and recurring imagery, and Japanese register and ruby, without importing the film, outside summaries, the general-knowledge identification of the setting or genre expectation.

The titles suggest a story concerned with absence, deception and something unexplained, and general knowledge, not checked here, associates the series label with a named place. This architecture is designed to serve such a premise if the text bears it out and to be revised at the first-volume review if it does not (§8).

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](KDT_SOURCE_INVENTORY.md) owns six witness aliases in one lane, the volume-order control, witness verification, edition questions and source gaps. The six volumes are prospective primary witnesses after authorized admission. Paratext (covers, title pages, tables of contents, epigraphs, any illustrations, afterwords, commentaries, publisher material) stays component-specific. The film, translations, other editions, outside summaries and audio are excluded; a second edition or lane would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](KDT_PERSON_RELATIONSHIP_LEDGER.md), [setting-rule, disclosure and narration ledger](KDT_SETTING_DISCLOSURE_AND_NARRATION_LEDGER.md), [claim ledger](KDT_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](KDT_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity, state, knowledge, presence, directed-edge, expression and qualification schemas. Knowledge and presence carry their own fields because the first title's imperative to be gone, and titles naming a lie and a curse, make who is present or absent, who knows what and who believes what plausible recurring questions. The setting-rule, disclosure and narration ledger exists because, in a prose source, what the setting is claimed or shown to do, how and when the text discloses it, and the narrating voice that carries each disclosure need retrieval together; it also holds colour and motif occurrences, initialized at day one because every title names a colour. If inspection shows no governing setting rules or no question of presence, those schemas stay empty and the decision is recorded; the ledger continues as a disclosure and narration ledger. Neither ledger replaces full prose.

Future `readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, narration, setting and motif arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, Drive-label volume order as a control, paratext classes, excluded film/translation/summary |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](KDT_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, setting-rule/disclosure/narration and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; narration, disclosure/setting-rule, relationship and colour/motif duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → volume/section/spine member/paragraph/character span |
| 5.8 Revision | Claim ledger; open questions, forecasts, earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Person ledger knowledge and presence events, place/time records, narrator time of telling, prospective method and REVEALED_NOT_NEW |
| 5.10 Contradiction | §6; witness, narrator, layer and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, first-volume review, disclosure reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, question, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Narration, focalization and reliability | Narration segments; NARRATION claims | Narrator's account kept apart from world fact; per-act reliability; withholding as disclosure choice | initialized |
| Knowledge, secrets and disclosure | Knowledge events; disclosure records; DISCLOSURE claims | Separate development from reader disclosure; who knows what when | initialized |
| Presence, absence and arrival | Presence events; place/time records | Who is present, absent, missing or believed missing, by whose account | initialized; reviewed after volume 01 |
| Setting rules and phenomena | Setting-rule records; WORLD_RULE claims | Claimed, narrated, demonstrated, inferred and label layers kept apart | initialized; reviewed after volume 01 |
| Open questions, investigations and forecasts | Claim ledger questions and predictions | Prospective freezes and adjudication; clue, testimony, inference and confession separated; no hindsight foresight | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory | initialized |
| Ordinary life and low-stakes conduct | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register and ruby | Source-verified expression samples; ruby and typography records | Written-expression interpretation; no performed voice | initialized |
| Colour and recurring imagery | Colour/motif occurrences; pattern records; MOTIF claims | Occurrences with counter-instances; titles never supply meaning | initialized |
| Communities, institutions and authority figures | INSTITUTION claims; setting-rule records | Specialist only if independent recurring work emerges | deferred to recurrence |
| Violence, death, self-harm and other harm | Material CONTEXT/ETHICS claims | Minimal description; specialist only if independent recurring work emerges | deferred |
| Covers, illustrations and paratext | Paratext records; source inventory | Never override prose; partial modality declared | initialized; inventory at first inspection |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Film, translation and summary claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent narration and disclosure reading

For each future authorized reading of a volume, the principal verifies the locked witness and the inspection route (Japanese TEXT with ruby preserved, plus STILL_IMAGE for covers, any illustrations and any image-rendered text), reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full unit and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential disclosure sequence: a reveal, an answered or reframed question, a scene in which a setting rule is claimed or demonstrated, or a passage in which the narrator withholds or misleads. Reconstruct who tells what, with what knowledge at the time of telling, what each participant knows before and after, what the text demonstrates against what a character or the narrator claims, and which earlier details were prospectively flagged, tying each step to exact passages and a named person's action, knowledge or response. If adequate inspection finds no consequential sequence of that kind, the specialist records that result with the passages inspected and takes another dimension the volume warrants, such as directed relationships, presence and knowledge, narration and reliability, colour and imagery, ordinary conduct or Japanese register; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether the narrator's account has been adopted as world fact, whether a character's or the narrator's statement about the setting is treated as a demonstrated rule, whether a clue is being credited as prospective after a later reveal, whether a later disclosure or another volume's narrator has been read back into an earlier horizon, whether a title's colour or wording has been given meaning the text does not support, whether the film, an outside summary, the general-knowledge identification of the setting or genre expectation has entered the reading, whether a withheld identity has been merged or split too early, whether a ruby reading has been collapsed to one layer, whether harm is described beyond need, and whether Japanese wording or another character's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge and presence states, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, passages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A narration study may be earned if the narrating voice, its reliability or a change of narrator carries sustained argument across volumes. A setting-and-disclosure study may be earned once claimed and demonstrated rules, open questions and their dispositions recur enough to need a sustained argument. A colour or motif study is earned only by recurrence in the text, never by the titles. A group, community or institution may earn its own study if group-level dynamics recur independently of individual edges. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, knowledge, presence and disclosure, the setting's rules as claimed and as shown (unless the first-volume review retires the presence or setting-rule homes with a recorded reason), narration and focalization, ordinary life, colour and recurring imagery, and Japanese register. The narration and disclosure responsibilities are mandatory: in a prose source the narrating voice is the only evidence of what is told, when and by whom. They do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, narrator's account versus depicted event, claim versus demonstration, states attributed to an in-world phenomenon versus a person's own development, ordinary versus crisis context, actual development versus new disclosure, and counterexamples.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal, knowledge and presence state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters and the narrator where the narrator is a person in the story. Record identity and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/KDT_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness, edition and extraction basis before interpreting a discrepancy. Then verify source layer (narration, speech, thought, document, rumour, ruby), the narrator and their time of telling, wording, attribution, chronology and frame. Distinguish a narrator's partial or mistaken account, a different narrator's account, self-presentation, reader disclosure, a speaker's deception, an in-world rule not yet understood, different context and genuine inconsistency. Never "correct" the prose analysis from the film, outside summaries, general knowledge of the work or genre expectation.

Production order: source binding and authorized OPEN run → volume 01 reading with synchronized person, setting/disclosure/narration and claim state → first-volume architecture review → ordered readings of volumes 02–06 → semantic checkpoints after volume 03 and at the end of the supplied volumes → source completion audit → longitudinal reconciliation, including a disclosure audit that rereads earlier knowledge, presence, setting-rule, narration and question states at their own horizons → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness, verified volume order and ordered spine map, adequate Japanese text route with ruby, owner scope and OPEN state |
| Unit completion | Full causal, narrational and counterreading prose, section coverage, required updates and exit freeze |
| First-volume architecture review | Series name and setting identification, genre, narrative mode and narrator, chapter grammar of the locator, ruby handling and paratext classes checked against volume 01; presence and setting-rule homes confirmed, revised or retired with a recorded reason |
| Sequential completion | Actual authorized coverage; volume 06 as the latest supplied volume is not a series-completion claim |
| Disclosure reconciliation | Knowledge, presence, setting-rule, narration and question records and REVEALED_NOT_NEW tags checked against later disclosures without hindsight rewriting; prospective clue credit audited; accounts by different narrators compared as accounts |
| Longitudinal reconciliation | Person, knowledge, presence, edges, expression, narration, colour/motif patterns and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/narration/disclosure/motif claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; open questions resolved or legitimately bounded as unresolved |
| Final validation | Witness, causal/counterreading, film/summary/genre contamination, title-meaning overreach, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: volume/witness/section horizon, narrator and focalizer, situation and stakes, presence, interlocutor, speech, behavior, inner presentation, report, observer role and inference, knowledge state, locator, reading and claim route, Japanese status, counterevidence and limits. First-person narration and interior monologue are observation channels of a particular voice, not direct mind access; a narrator's account of another person's mind is that narrator's inference. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, narrator coverage, exclusions and version. Separate disposition, developmental state, temporary condition and states attributed to an in-world phenomenon, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + current state + knowledge → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, Japanese register and wording. No acoustic voice is modeled; the film's performances are excluded.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. The film, outside summaries, genre convention and the titles cannot supply missing psychology or world rules.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen, or known from the film or outside descriptions, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. A first-volume architecture review is mandatory: after volume 01 is accepted, confirm or revise the premise-dependent homes (presence, setting rules), the narrator and focalization controls, the chapter grammar of the locator, the colour/motif home's scope, the ruby and orthography controls and the specialist default before volume 02 is admitted. Review again whenever a volume changes narrator, narrative mode or story time in a way the homes do not serve, at the midpoint checkpoint, on any new source or edition, at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, open questions, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL one-lane prose-novel architecture; narration and disclosure mandatory; presence and setting-rule homes conditional on first-volume review; colour/motif home initialized from the titles without granting them meaning; film and outside summaries excluded; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, placement assessments, monographs, relationship, narration, setting, disclosure and motif studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified Japanese TEXT access that preserves ruby, plus STILL_IMAGE access for covers, any illustrations and image-rendered text, owns readings and cumulative state. Six volumes do not require the long-series protocol's phase structure, though its handoff and synthesis provisions apply where useful. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source and order horizon, actual inspection state, open questions and debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, setting/disclosure/narration and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
