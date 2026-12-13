---
title: "Confessions (manga) — synthesis architecture"
series: confessions-manga
artifact_id: CONF_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: CONF-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL single-book confessional-manga longitudinal architecture and derived-use contract"
source_boundary: "Japanese standalone manga adaptation 告白, one EPUB, metadata verified; no narrative admission or inspection"
canonical_home: series/confessions-manga/CONF_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: CONF_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

CONF-G1 is the single project at `series/confessions-manga/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](CONF_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is one Japanese EPUB of the standalone manga adaptation 告白, combined creator metadata 木村まるみ/湊かなえ. It has not been inspected. The intended corpus explains how the book's accounts present events and people, what can be established about story-time events across competing accounts, character knowledge, concealment, decisions and responsibility, directed relationships, Japanese expression and the page rendering of narrated accounts, without importing the source novel or the film.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](CONF_SOURCE_INVENTORY.md) owns one witness alias, witness verification and source gaps. The book is the sole prospective primary witness after authorized admission, read chapter by chapter. Apparatus (cover, colour pages, title pages, credits, afterword, any original-author commentary, advertisements, previews) stays component-specific. The source novel, the film, translations and serialization are excluded; there is no second lane.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](CONF_PERSON_RELATIONSHIP_LEDGER.md), [narration and testimony ledger](CONF_NARRATION_TESTIMONY_LEDGER.md), [claim ledger](CONF_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](CONF_BOOTSTRAP_REVIEW.md) and routing descriptor. The person ledger holds typed identity, state, knowledge, concealment, directed-edge, expression and qualification schemas. The narration and testimony ledger exists because who tells what, to whom, and how the pages render it, recurs in every chapter and cannot be kept straight inside isolated readings; it also holds the story-time event and disclosure records that reconcile accounts, and the page-form records. Neither replaces full prose.

A separate visual-form ledger is not initialized: in a single book, page form is expected to matter chiefly as the rendering of accounts, so it lives in the narration ledger's form records until recurrence shows it needs independent retrieval (§8).

Future `readings/` holds each chapter's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, testimony and responsibility arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one book, chapter units, apparatus classes, excluded novel/film/translation |
| 5.3 Sequential output | Method complete-chapter contract; full prose plus every cumulative home; required [current-unit story synopsis](CONF_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, narration/testimony and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; testimony/narration, responsibility and page-rendering duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → account/frame → chapter/image/panel/text |
| 5.8 Revision | Claim ledger; earlier arguments, chapter freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Person knowledge records, event and disclosure records, prospective chapter freezes; one continuity |
| 5.10 Contradiction | §6; witness, frame and attribution checks precede reconciliation; contested accounts stay contested |
| 5.11 Dependencies | §6; testimony reconciliation and evidence stabilization precede specialists and integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, testimony reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast, chapter freezes and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Accounts: teller, audience, purpose, knowledge limit | Narration ledger account records plus full prose | Testimony and narration account mandatory | initialized |
| Frame of panels (unframed, visualized account, recollection, imagined, document) | Narration ledger rendering records | Every material event claim names its frame | initialized |
| Story-time events and disclosure order | Narration ledger event and disclosure records | Reconciled chronology with account basis; contested events stay contested | initialized |
| Decisions, development and responsibility | Full causal reading; person states | Named-person interpretation mandatory; blame attribution separated from analyst judgment | initialized |
| Knowledge, belief, deception and concealment | Person knowledge and concealment records | Separate character knowledge, reader disclosure and teller's claims | initialized |
| Directed relationships | Independent edge events, with account source | Relational change and asymmetry mandatory | initialized |
| Ordinary, domestic and institutional life | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/narration/register | Source-verified expression samples | Narrating versus in-scene register; no performed voice | initialized |
| Page form beyond narration rendering | Narration ledger form records plus full prose | Edition-qualified formal account where consequential | initialized |
| Diegetic documents (letters, notes, screens, posts) | Narration ledger document records | Authorship and quote status verified | initialized |
| Recurring motifs and images | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Violence, death, revenge, illness, minors, ethics | Material CONTEXT/ETHICS claims | Responsibility specialist if independent recurring work emerges | deferred |
| Institutions (school, family, media, law) | CONTEXT claims | Institutional study only if it recurs independently | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Novel, film, translation and adaptation-divergence claims | Excluded | Not applicable without a separate witness, lane and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent account and page reading

For each future authorized chapter reading, the principal verifies the locked witness and the Japanese page-inspection route, reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full page context and works in a separate context before seeing the principal's draft. The default specialist assignment is the chapter's most consequential testimony question: identify the chapter's accounts and the frame of its key panel sequences, set what the teller asserts against what unframed pages show and against accounts admitted in earlier chapters, and tie the proposed reading and its strongest rival to exact pages, wording and a person's action or response. If adequate inspection finds no consequential testimony question, the specialist records that result with the pages inspected and takes another dimension the chapter warrants, such as directed relationships, knowledge and concealment, page form or Japanese expression; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether a teller's claim has been promoted to fact, whether a visualized account has been read as unframed depiction, whether a later chapter's disclosure or remembered novel or film content has entered the reading, and whether Japanese wording or another person's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The chapter's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, pages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A testimony and narration study is a mandatory responsibility: the mature corpus must explain how the book's accounts relate to one another and to unframed depiction, what each teller can and cannot know, and which story-time events remain contested. A responsibility and ethics study may be earned if questions of culpability, revenge or justice recur independently of individual portraits. A small case may remain a bounded section.

The mature corpus must account for testimony and narration, story-time causality, character knowledge and responsibility, directed relationships, ordinary and institutional context, Japanese expression and the page rendering of accounts. The testimony and rendering responsibilities do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, a person's own account versus others' accounts of them, account-bound versus unframed evidence, actual development versus new disclosure, and counterexamples. A person who is principally seen through others' accounts supports interiority only as labeled inference.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, account bases, significant evidence, competing explanations, names, directionality, temporal state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters and adults. Record identity, source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/CONF_<subject>_MONOGRAPH.md`. For minors, romantic and intimate dimensions are limited to what the pages depict. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness and render basis before interpreting a discrepancy. Then verify the frame, the teller, wording, attribution, chronology and the teller's access to the event. Distinguish deception, error, limited knowledge, self-justification, different viewpoint, reader disclosure and genuine inconsistency. Never "correct" manga analysis from the novel or the film, and never resolve a contested event by picking the account that fits the analyst's expectation.

Production order: source binding and authorized OPEN run → ordered chapter readings with synchronized person, narration/testimony and claim state → semantic checkpoints → source completion audit → testimony reconciliation → longitudinal reconciliation → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered chapter map, adequate image/Japanese route, owner scope and OPEN state |
| Unit completion | Full causal, testimonial and counterreading prose, page coverage, required updates and exit freeze |
| Sequential completion | Actual authorized coverage of the book; book completeness separately verified |
| Testimony reconciliation | Every material event has its account basis, frame and status; contradictions routed, not harmonized |
| Longitudinal reconciliation | Person, knowledge, concealment, edges, expression, form patterns and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; account-bound evidence and channel limits stated |
| Specialist convergence | Conflicting person/relationship/testimony claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded |
| Final validation | Witness, causal/counterreading, account attribution, contamination, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: chapter/witness horizon, account and frame, situation and stakes, interlocutor or audience, speech, behavior, inner presentation, report, observer or teller role and inference, locator, reading and claim route, Japanese status, counterevidence and limits. A person's own confession is an observation of what they say about themselves to a particular audience, not direct mind access; another teller's account of them is that teller's view. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + current state → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, audience and concealment filter, Japanese register and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. The novel and film cannot supply missing psychology.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen, including outcomes known from the novel or film, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. Review after the first accepted chapter, after the first chapter that revises an earlier account, at source-earned structural boundaries, on any new source or edition, at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need, for example a separate visual-form ledger if page form recurs independently of narration; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, account, event and disclosure records, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL single-book confessional-manga architecture; novel/film excluded; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, testimony reconciliation, monographs, relationship and responsibility studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified STILL_IMAGE and Japanese TEXT access owns readings and cumulative state. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source horizon, actual inspection state, open debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, narration/testimony and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
