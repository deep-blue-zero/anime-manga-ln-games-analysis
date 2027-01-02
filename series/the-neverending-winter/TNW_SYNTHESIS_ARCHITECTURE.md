---
title: "The Neverending Winter, the Land of Broken Dreams — synthesis architecture"
series: the-neverending-winter
artifact_id: TNW_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: TNW-G1
version: "1.1"
status: canonical
authority_scope: "INITIAL one-lane prose-novel longitudinal architecture and derived-use contract"
source_boundary: "Single Japanese prose-novel EPUB metadata verified; no narrative admission or inspection"
canonical_home: series/the-neverending-winter/TNW_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: TNW_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

TNW-G1 is the single project at `series/the-neverending-winter/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](TNW_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is one Japanese prose novel, 終わらない冬、壊れた夢の国, with the author recorded only as a Calibre transliteration and no publisher, label or date in the supplied metadata. Its media is LIGHT_NOVEL from public bibliography: the publisher's catalog lists the published work under ガガガ文庫 (小学館) with author 八目迷 and illustrator くっか (source inventory event TNW-SRC-E02); that does not verify the held copy's edition, colophon or images. It has not been inspected. The intended corpus explains character decisions and development, directed relationships, who knows what and when, aims and wishes and what becomes of them, the setting's claimed and demonstrated rules, time, season and chronology, the status of dreams, memory and waking reality, how the narration discloses and withholds, ordinary life alongside crisis, recurring imagery, and Japanese register and ruby, without importing outside summaries, the author's other books, publisher catalog copy or genre expectation.

The title suggests a story in which an unending winter and a land of broken dreams matter, and general knowledge, not checked here, holds that the author's other novels pair a season with a premise involving time; any publisher grouping with those titles is publication paratext, not shared fictional continuity. This architecture is designed to serve such a premise if the text bears it out and to be revised at the first-unit review if it does not (§8).

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](TNW_SOURCE_INVENTORY.md) owns one witness alias in one lane, the identity controls (author, publisher, label, standalone or series status), witness verification, edition questions and source gaps. The single volume is the prospective primary witness after authorized admission, read in owner-defined units taken from its own section structure. Paratext (cover, title page, table of contents, epigraph, any illustrations, afterword, commentary, publisher material) stays component-specific. Translations, other editions, adaptations, outside summaries, audio and the author's other works are excluded; a second edition, a further volume or a related work would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](TNW_PERSON_RELATIONSHIP_LEDGER.md), [setting, time and narration ledger](TNW_SETTING_TIME_AND_NARRATION_LEDGER.md), [claim ledger](TNW_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](TNW_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity, state, knowledge, aims-and-wishes, directed-edge, expression and qualification schemas. Knowledge carries its own fields because a story built on an unexplained condition is likely to turn on who knows or believes what about it. Aims and wishes carry their own records because 夢 in the title can mean a wish or aspiration as well as a dream in sleep, and what becomes of a person's aims may be a central line of development; if inspection shows otherwise, that schema stays empty and the decision is recorded. Every person record carries a stated-age field that stays UNVERIFIED until the text states an age. The setting, time and narration ledger exists because, in a prose source, what the setting is claimed or shown to do, how time and season behave, whether a scene is waking, dreamed or remembered, and the narrating voice that carries each disclosure need retrieval together; it also holds ruby, typography, paratext and the content-flag records the method's [age and minor-safety gate](TNW_ANALYTICAL_METHOD.md#age-and-minor-safety-gate) requires. If inspection shows no governing setting rules, no abnormal time or no dream frames, those schemas stay empty and the decision is recorded; the ledger continues as a disclosure and narration ledger. Neither ledger replaces full prose.

Future `readings/` holds each unit's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, narration, setting, time and motif arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, one volume in owner-defined section units, identity controls, paratext classes, excluded translations, summaries and the author's other works |
| 5.3 Sequential output | Method complete-unit contract; full prose plus every cumulative home; required [current-unit story synopsis](TNW_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, setting/time/narration and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; narration, setting-rule and disclosure, time and season, reality frame, relationship and aims duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → unit/section/spine member/paragraph/character span (and ruby or image) |
| 5.8 Revision | Claim ledger; open questions, forecasts, earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Person ledger knowledge events, time/season and reality-frame records, placement records, narrator time of telling, prospective method and REVEALED_NOT_NEW |
| 5.10 Contradiction | §6; witness, narrator, frame, layer and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization, placement and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, first-unit review, placement, disclosure reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, question, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Narration, focalization and reliability | Narration segments; NARRATION claims | Narrator's account kept apart from world fact; per-act reliability; withholding as disclosure choice | initialized |
| Knowledge, secrets and disclosure | Knowledge events; disclosure records; DISCLOSURE claims | Separate development from reader disclosure; who knows what when | initialized |
| Setting rules and phenomena | Setting-rule records; WORLD_RULE claims | Claimed, narrated, demonstrated, inferred and label layers kept apart | initialized; reviewed after the first unit |
| Time, season and chronology | Time/season records; placement records; TIME claims | Story time kept apart from order of telling; abnormal time treated as a rule to evidence, never a premise | initialized; reviewed after the first unit |
| Dreams, memory and waking reality | Reality-frame records; FRAME claims | Each scene's frame as the text marks it; undetermined frames kept open; dreamed or remembered events not merged into waking states without a connection in the text | initialized; reviewed after the first unit |
| Aims, wishes and loss | Aims-and-wishes records; person states | Whose aim, how stated, what becomes of it; the sleep and aspiration senses of 夢 kept apart | initialized; reviewed after the first unit |
| Open questions, investigations and forecasts | Claim ledger questions and predictions | Prospective freezes and adjudication; clue, testimony, inference and confession separated; no hindsight foresight | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory, with age, knowledge and power asymmetries on the edge | initialized |
| Ordinary life and low-stakes conduct | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register and ruby | Source-verified expression samples; ruby and typography records | Written-expression interpretation; no performed voice | initialized |
| Recurring imagery | Imagery occurrences; pattern records; MOTIF claims | Occurrences with counter-instances; the title never supplies meaning | initialized |
| Stated ages and minor-safety | Stated-age fields; content-flag records; ETHICS claims | Ages only as stated; material covered by the gate recorded at framing level only and flagged for the owner | initialized |
| Communities, institutions and authority figures | INSTITUTION claims; setting-rule records | Specialist only if independent recurring work emerges | deferred to recurrence |
| Loss, violence, death, self-harm and other harm | Material CONTEXT/ETHICS claims | Minimal description; specialist only if independent recurring work emerges | deferred |
| Cover, illustrations and paratext | Paratext records; source inventory | Never override prose; partial modality declared | initialized; inventory at first inspection |
| Genre, authorship and outside context | CONTEXT claims with external basis | May frame questions; never establishes events, rules, people or authorship | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Translation, adaptation and summary claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent setting, time and narration reading

For each future authorized reading of a unit, the principal verifies the locked witness and the inspection route (Japanese TEXT with ruby preserved, plus STILL_IMAGE for the cover, any illustrations and any image-rendered text), reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full unit and works in a separate context before seeing the principal's draft. The default specialist assignment is the unit's most consequential disclosure or frame sequence: a reveal, an answered or reframed question, a scene in which a setting rule or an abnormality of time or season is claimed or demonstrated, a passage whose frame (waking, dream, memory) is marked, shifted or left open, or a passage in which the narrator withholds or misleads. Reconstruct who tells what, with what knowledge at the time of telling, what each participant knows before and after, what the text demonstrates against what a character or the narrator claims, how the frame is marked, and which earlier details were prospectively flagged, tying each step to exact passages and a named person's action, knowledge or response. If adequate inspection finds no consequential sequence of that kind, the specialist records that result with the passages inspected and takes another dimension the unit warrants, such as directed relationships, aims and wishes, knowledge, narration and reliability, imagery, ordinary conduct or Japanese register; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether the narrator's account has been adopted as world fact, whether a character's or the narrator's statement about the setting or about time is treated as a demonstrated rule, whether a dreamed, remembered or undetermined scene has been merged into waking events, whether a clue is being credited as prospective after a later reveal, whether a later disclosure has been read back into an earlier horizon, whether the title's winter, dreams or land have been given meaning the text does not support, whether an outside summary, the author's other books, publisher catalog copy or genre expectation has entered the reading, whether a withheld identity has been merged or split too early, whether a name reading or spelling has been taken from outside the §15.2 evidence route or beyond the unit's horizon, whether a ruby reading has been collapsed to one layer, whether an age has been inferred rather than taken from the text, whether material covered by the age and minor-safety gate has been described beyond framing level or left unflagged, whether harm is described beyond need, and whether Japanese wording or another character's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge and frame states, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The unit's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, passages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A narration study may be earned if the narrating voice, its reliability or a change of narrator carries sustained argument. A setting, time and frame study may be earned once claimed and demonstrated rules, time markers, frame shifts, open questions and their dispositions recur enough to need a sustained argument. An imagery or motif study is earned only by recurrence in the text, never by the title. A group, household or community may earn its own study if group-level dynamics recur independently of individual edges. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, knowledge and disclosure, aims and wishes, the setting's rules as claimed and as shown, time, season and chronology, the frame of dreamed, remembered and waking scenes (unless the first-unit review retires the setting-rule, time/season, reality-frame or aims homes with a recorded reason), narration and focalization, ordinary life, recurring imagery, and Japanese register. The narration and disclosure responsibilities are mandatory: in a prose source the narrating voice is the only evidence of what is told, when and by whom. They do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, narrator's account versus depicted event, claim versus demonstration, dreamed or remembered versus waking experience, states attributed to an in-world phenomenon versus a person's own development, ordinary versus crisis context, actual development versus new disclosure, and counterexamples.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal, knowledge and frame state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters and the narrator where the narrator is a person in the story. Record identity and source boundary, stated age or UNVERIFIED, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/TNW_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. A portrait of a person who is a minor or of unverified age applies the age and minor-safety gate throughout. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness, edition and extraction basis before interpreting a discrepancy. Then verify source layer (narration, speech, thought, document, rumour, ruby), frame (waking, dream, memory, imagined, undetermined), the narrator and their time of telling, wording, attribution, chronology and story time. Distinguish a narrator's partial or mistaken account, a different narrator's account, a dreamed or remembered version, self-presentation, reader disclosure, a speaker's deception, an in-world rule not yet understood, different context and genuine inconsistency. Never "correct" the prose analysis from outside summaries, the author's other books, general knowledge of the work or genre expectation.

Production order: source binding, identity verification and authorized OPEN run → owner-defined units fixed from the mapped section structure → first unit reading with synchronized person, setting/time/narration and claim state → first-unit architecture review → ordered readings of the remaining units → semantic checkpoints at the owner-set midpoint and at the end of the volume → source completion audit → placement and chronology reconciliation for time-shifted, dreamed and remembered material → longitudinal reconciliation, including a disclosure audit that rereads earlier knowledge, setting-rule, time, frame, narration and question states at their own horizons → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze. Checkpoints may move to source-earned structural boundaries once inspection reveals them, with the change recorded in §8.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness, verified author and edition identity or recorded uncertainty, ordered spine and section map, owner-defined units, adequate Japanese text route with ruby and image route, owner scope and OPEN state |
| Unit completion | Full causal, narrational and counterreading prose, section coverage with narrator and frame table, names recorded with their handoff §15.2 reading and spelling status or deferral at the unit's horizon, required updates, any age-gate flags raised and exit freeze |
| First-unit architecture review | Author and edition identity, standalone or series status, genre, narrative mode and narrator, section grammar of the locator, ruby handling, illustrations and paratext classes checked against the first unit; setting-rule, time/season, reality-frame and aims homes confirmed, revised or retired with a recorded reason; cast ages as stated so far and the age-gate scope recorded |
| Placement and chronology | Accepted records placing time-shifted, dreamed and remembered material, from the text's own marks, before its events join waking, present-time states |
| Sequential completion | Actual authorized coverage of every unit; one supplied volume is not a claim that the work is complete or standalone |
| Disclosure reconciliation | Knowledge, setting-rule, time, frame, narration and question records and REVEALED_NOT_NEW tags checked against later disclosures without hindsight rewriting; prospective clue credit audited; accounts by different narrators compared as accounts |
| Longitudinal reconciliation | Person, knowledge, aims, edges, expression, narration, time, frame, imagery patterns and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/narration/disclosure/time/frame/motif claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; open questions resolved or legitimately bounded as unresolved; every age-gate flag dispositioned by the owner within topology §9.1 permissible scope, with no gate waived and no refusal hold lifted by that disposition |
| Final validation | Witness, causal/counterreading, summary, catalog-copy, other-books and genre contamination, title-meaning overreach, age-gate compliance, referential and §15.2 name-evidence checks, and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: unit/witness/section horizon, story time and season, frame, narrator and focalizer, stated age or UNVERIFIED, situation and stakes, aims in force, interlocutor, speech, behavior, inner presentation, report, observer role and inference, knowledge state, locator, reading and claim route, Japanese status, counterevidence and limits. First-person narration, interior monologue, dreams and memories are observation channels of a particular voice, not direct mind access; a narrator's account of another person's mind is that narrator's inference. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps. Dreamed and remembered states are modeled as states of the dreamer or rememberer, not as waking events.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, narrator and frame coverage, exclusions and version. Separate disposition, developmental state, temporary condition and states attributed to an in-world phenomenon, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + current state + knowledge → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, Japanese register and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Outside summaries, the author's other books, genre convention and the title cannot supply missing psychology or world rules. Models follow the age and minor-safety gate: they never generate romantic or sexual content involving a minor or a person of unverified age, and represent such material only by neutral category names.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen, or known from outside descriptions, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. A first-unit architecture review is mandatory: after the first unit is accepted, confirm or revise the premise-dependent homes (setting rules, time and season, reality frames, aims and wishes), the narrator and focalization controls, the section grammar of the locator, the imagery home's scope, the ruby and orthography controls, the age-gate scope and the specialist default before the second unit is admitted. Review again whenever a unit changes narrator, narrative mode, frame or story time in a way the homes do not serve, at the midpoint checkpoint, on any new source, edition or related volume, at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, open questions, forecasts, content flags and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2027-01-02 | INITIAL one-lane prose-novel architecture for a single supplied volume read in owner-defined section units; narration and disclosure mandatory; setting-rule, time/season, reality-frame and aims homes conditional on first-unit review; age and minor-safety gate initialized with ages unverified; outside summaries and the author's other works excluded; no narrative claims |
| 1.1 | 2027-01-02 | Media recorded as LIGHT_NOVEL from the publisher's catalog (TNW-SRC-E02), kept apart from the package metadata, with the held edition, colophon, images and binding unverified; name readings and official spellings routed through handoff §15.2 within the prospective horizon; owner disposition of age-gate flags bounded to topology §9.1 permissible scope, never a waiver of the gate or of a refusal; lock CLOSED and all other gates unchanged |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, placement and chronology assessments, monographs, relationship, narration, setting, time, frame and motif studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified Japanese TEXT access that preserves ruby, plus STILL_IMAGE access for the cover, any illustrations and image-rendered text, owns readings and cumulative state. One volume does not require the long-series protocol's phase structure, though its handoff and synthesis provisions apply where useful. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source and unit horizon, actual inspection state, open questions, age-gate flags and debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, setting/time/narration and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
