---
title: "Dear Brother — synthesis architecture"
series: dear-brother
artifact_id: DRBR_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: DRBR-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL one-lane shōjo-manga longitudinal architecture and derived-use contract"
source_boundary: "Japanese volumes 01-03 metadata verified; no narrative admission or inspection"
canonical_home: series/dear-brother/DRBR_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: DRBR_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

DRBR-G1 is the single project at `series/dear-brother/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](DRBR_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is the Japanese edition of おにいさまへ… volumes 1–3, creator metadata 池田理代子. None has been inspected. The intended corpus explains character development, directed relationships, who knows what and when, ordinary and family life, Japanese address and register, addressed narration and monologue, and shōjo page form, without importing the anime adaptation.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](DRBR_SOURCE_INVENTORY.md) owns three witness aliases in one lane, witness verification, edition questions and source gaps. The three volumes are prospective primary witnesses after authorized admission. Apparatus (covers, colour inserts, tables of contents, author's notes, afterwords, publisher material) stays component-specific. The anime, its audio, translations, serialization and other editions are excluded; a second edition or lane would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](DRBR_PERSON_RELATIONSHIP_LEDGER.md), [letter and page-form ledger](DRBR_LETTER_AND_PAGE_FORM_LEDGER.md), [claim ledger](DRBR_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](DRBR_BOOTSTRAP_REVIEW.md) and routing descriptor. The person ledger holds typed identity, state, knowledge, directed-edge, address, expression and qualification schemas; knowledge events carry their own fields because withheld and disclosed information is expected to matter. The letter and page-form ledger exists because addressed narration, floating monologue and shōjo page composition are expected to recur in every volume and need their own retrieval; if inspection shows no addressed frame, its letter records stay empty and the ledger continues as a page-form ledger. Neither ledger replaces full prose.

Future `readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, apparatus classes, edition questions, excluded anime/audio/translation |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](DRBR_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, letter/page-form and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; relationship, disclosure/knowledge and addressed-narration/page-form duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → volume/image/panel/balloon or caption |
| 5.8 Revision | Claim ledger; earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Person ledger knowledge events, prospective method and REVEALED_NOT_NEW |
| 5.10 Contradiction | §6; witness, layer and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Knowledge, secrets and disclosure | Knowledge-event fields; DISCLOSURE claims | Separate development from reader disclosure; who knows what when | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory | initialized |
| Address terms and kinship | Address fields in person ledger | Kinship versus honorific address established from pages | initialized |
| Ordinary, school and family life | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register | Source-verified expression samples | Written-expression interpretation; no performed voice | initialized |
| Addressed narration, letters and monologue | Letter/page-form ledger plus full prose | Writer/addressee/knowledge account if the frame exists | initialized |
| Page composition and rendering register | Letter/page-form ledger plus full prose | Edition-qualified formal account mandatory | initialized |
| Recurring motifs and decorative imagery | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Institutions, groups and social hierarchy | INSTITUTION claims | Specialist only if independent recurring work emerges | deferred to recurrence |
| Illness, death, self-harm, substance use and other ethics contexts | Material CONTEXT/ETHICS claims | Minimal description; specialist only if independent recurring work emerges | deferred |
| Period and genre context | CONTEXT claims with external basis | May frame questions; never substitutes for page evidence | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Anime, audio, translation claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent page and letter reading

For each future authorized reading of a volume, the principal verifies the locked witness and the Japanese page-inspection route, reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full page context and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential sequence in which addressed narration, floating monologue or page composition carries an interior state or a disclosure: compare how the letter or monologue layer, the panel arrangement and the rendering register produce their effect against routine pages, and tie the proposed effect and its strongest rival to exact pages and a named person's action, knowledge or response. If adequate inspection finds no consequential sequence of that kind, the specialist records that result with the pages inspected and takes another dimension the volume warrants, such as directed relationships, knowledge and disclosure, ordinary conduct or Japanese address; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether decorative rendering is being read as literal event or automatic symbol, whether a letter or monologue is being treated as omniscient fact, whether monologue is misattributed, whether an address term is misread as kinship or honorific, whether period or genre knowledge or anime memory has entered the reading, and whether Japanese wording or another character's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge states, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, pages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A group or social hierarchy may earn its own study if group-level dynamics recur independently of individual edges. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, knowledge and disclosure, ordinary, school and family life, Japanese address and expression, addressed narration and page form. The disclosure and form responsibilities are mandatory because withheld information and the shōjo page are expected to carry much of the interior evidence; they do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, letter or monologue voice versus spoken voice, decorative presentation versus persisting state, ordinary versus crisis context, actual development versus new disclosure, and counterexamples.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal and knowledge state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/DRBR_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness and render basis before interpreting a discrepancy. Then verify source layer (speech, thought, letter, caption, rumour), wording, attribution, chronology and frame. Distinguish decorative rendering, different context, reader disclosure, self-presentation, a writer's partial account, deception and genuine inconsistency. Never "correct" manga analysis from remembered anime content or from general knowledge of the work.

Production order: source binding and authorized OPEN run → ordered volume readings with synchronized person, letter/page-form and claim state → semantic checkpoint after volume 01 and at completion → source completion audit → longitudinal reconciliation, including a disclosure audit that rereads earlier knowledge states at their own horizons → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate image/Japanese route, owner scope and OPEN state |
| Unit completion | Full causal and counterreading prose, page coverage, required updates and exit freeze |
| Sequential completion | Actual authorized coverage; three supplied volumes are not by themselves a completeness claim |
| Disclosure reconciliation | Knowledge events, REVEALED_NOT_NEW tags and earlier claims checked against later disclosures without hindsight rewriting |
| Longitudinal reconciliation | Person, knowledge, edges, address, expression, letter/page-form patterns and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded |
| Final validation | Witness, causal/counterreading, anime and period-context contamination, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: volume/witness/scene horizon, situation and stakes, interlocutor or addressee, speech, written voice, behavior, inner presentation, report, observer role and inference, knowledge state, locator, reading and claim route, Japanese status, counterevidence and limits. Monologue, letter text and decorative rendering are observation channels, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + current state + knowledge → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, address term, Japanese register and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Anime knowledge and period stereotypes cannot supply missing psychology.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen, or known from the anime, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, letters, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. Review after the first accepted volume, at source-earned structural boundaries, on any new source or edition, at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL one-lane shōjo-manga architecture; anime/audio excluded; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, monographs, relationship and formal studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified STILL_IMAGE and Japanese TEXT access owns readings and cumulative state. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source horizon, actual inspection state, open debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, letter/page-form and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
