---
title: "Immoral — synthesis architecture"
series: immoral
artifact_id: IMRL_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: IMRL-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL one-lane long-series manga architecture, content-handling routes and derived-use contract"
source_boundary: "Japanese volumes 01-28 metadata verified; no narrative admission or inspection"
canonical_home: series/immoral/IMRL_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: IMRL_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

IMRL-G1 is the single project at `series/immoral/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](IMRL_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is the Japanese edition of Immoral volumes 1–28, creator metadata 稲垣あゆみ and 梨里緒, with アオイセイ added from volume 21. None has been inspected. The intended corpus explains character development, directed relationships, who knows and conceals what and when, boundaries, consent and power, the norms the story-world presents and how characters and narrative judge them, ordinary, work and family life, Japanese address and register, and page form, under the method's content-handling rules and without importing outside synopses or genre expectations.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](IMRL_SOURCE_INVENTORY.md) owns twenty-eight witness aliases in one lane, witness verification, the credit-change and edition questions and source gaps. The twenty-eight volumes are prospective primary witnesses after authorized admission. Apparatus (covers, colour pages, tables of contents, credits pages, author's notes, afterwords, publisher material) stays component-specific; credits pages are the only basis for creator roles. Adaptations, translations, serialization instalments, other editions, store and catalog descriptions and outside synopses are excluded; a second edition or lane would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](IMRL_PERSON_RELATIONSHIP_LEDGER.md), [page-form and content-handling ledger](IMRL_PAGE_FORM_AND_CONTENT_HANDLING_LEDGER.md), [claim ledger](IMRL_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](IMRL_BOOTSTRAP_REVIEW.md) and routing descriptor. The person ledger holds typed identity, state, knowledge, directed-edge, boundary-and-consent, address, expression and qualification schemas; knowledge events carry their own fields because concealment and disclosure are expected to matter, and boundary-and-consent events carry their own fields so that desire, consent, pressure and later interpretation are never merged. The page-form and content-handling ledger exists because page form, rendering register and sensitive content need their own retrieval in every volume: content flags let later work find a sequence without describing it again, and credit-boundary records hold the volume 21 comparison. Neither ledger replaces full prose.

Future `readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, norm and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane of 28 volumes, apparatus classes, credit and edition questions, excluded adaptations, translations and outside descriptions |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](IMRL_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, page-form/content and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; relationship, secrecy/disclosure, boundary/consent/power, in-story norm and page-form duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → volume/image/panel/balloon or caption; explicit pages by locator only |
| 5.8 Revision | Claim ledger; earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Person ledger knowledge events, prospective method, REVEALED_NOT_NEW and checkpoint hindsight tests |
| 5.10 Contradiction | §6; witness, layer and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, checkpoint, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Knowledge, secrecy and disclosure | Knowledge-event fields; DISCLOSURE claims | Separate development from reader disclosure; who knows and conceals what when | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory | initialized |
| Boundaries, consent and power | Boundary-and-consent events; CONSENT claims | Variables kept separate at the time of action; later interpretation preserved apart | initialized |
| In-story norms and evaluation | NORM claims; judgment fields on edges | Story-world norm, character judgment, narrative framing and analyst evaluation kept apart | initialized |
| Address terms and register shifts | Address fields in person ledger | Changes in address read with context, not as automatic intimacy | initialized |
| Ordinary, work and family life | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register | Source-verified expression samples | Written-expression interpretation; no performed voice | initialized |
| Page composition and rendering register | Page-form ledger plus full prose | Edition-qualified formal account mandatory | initialized |
| Sensitive and explicit content | Content-flag records | Routing without repetition; minimum description; age-concern stop | initialized |
| Credit boundary at volume 21 | Credit-boundary records | Form comparison against volume 20; no story inference from credits | initialized |
| Recurring motifs and imagery | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Institutions, workplaces and social groups | INSTITUTION claims | Specialist only if independent recurring work emerges | deferred to recurrence |
| Violence, self-harm, abuse and other ethics contexts | Material ETHICS claims plus content flags | Minimal description; specialist only if independent recurring work emerges | deferred |
| Genre and publishing context | CONTEXT claims with external basis | May frame questions; never substitutes for page evidence | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate; no intimate simulation | NOT_READY |
| Adaptation, translation, catalog claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent boundary and page reading

For each future authorized reading of a volume, the principal verifies the locked witness and the Japanese page-inspection route, reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full page context and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential sequence in which a relationship boundary, a concealment or disclosure, or intimate conduct changes a directed relationship: code knowledge, consent, pressure and power at the time of action, compare how panel arrangement, rendering register and lettering present the sequence against routine pages, and tie the proposed effect and its strongest rival to exact pages and a named person's action, knowledge or response, under the content-handling rules. If adequate inspection finds no sequence of that kind, the specialist records that result with the pages inspected and takes another dimension the volume warrants, such as in-story norms, ordinary conduct or Japanese address; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether desire, acquiescence or a later reaction is being read as consent, whether rendering (blush, soft focus, censoring) is being read as a literal event or as consent, whether the title or an assumed genre has supplied a moral judgment or a plot expectation, whether a character's judgment is being presented as the work's stance, whether description exceeds what the claim needs, whether an age concern has been missed, whether outside synopsis knowledge has entered the reading, and whether Japanese wording or another character's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge states, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, pages each participant inspected, located observations, alternatives, review challenges, content flags raised and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A group, household or workplace may earn its own study if group-level dynamics recur independently of individual edges. A norm study (what the story-world treats as transgression, and how characters and narrative respond) is earned only by recurring page evidence, not by the title. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, secrecy and disclosure, boundaries, consent and power, in-story norms and evaluation, ordinary, work and family life, Japanese address and expression, and page form. The secrecy, consent and norm responsibilities are mandatory because the title frames transgression and the work may depict intimacy; they do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, private thought versus spoken voice, heightened presentation versus persisting state, ordinary versus crisis context, actual development versus new disclosure, a character's self-judgment versus the narrative's framing, and counterexamples.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal and knowledge state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose. All studies follow the method's content-handling rules.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/IMRL_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness and render basis before interpreting a discrepancy. Then verify source layer (speech, thought, caption, rumour, diegetic writing), wording, attribution, chronology and frame. Distinguish heightened rendering, different context, reader disclosure, self-presentation, deception and genuine inconsistency. Never "correct" manga analysis from an outside synopsis, a catalog description or a genre expectation.

Production order: source binding and authorized OPEN run → ordered volume readings with synchronized person, page-form/content and claim state → semantic checkpoints after volumes 01, 07, 14, 20 and 28, with a credit-boundary form check at volume 21 against volume 20 → source completion audit → longitudinal reconciliation, including a disclosure audit that rereads earlier knowledge states at their own horizons and a consent audit that confirms no later reaction has rewritten an earlier boundary assessment → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls, content-handling rules and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate image/Japanese route, owner scope and OPEN state |
| Unit completion | Full causal and counterreading prose, page coverage, content-handling check, required updates and exit freeze |
| Checkpoint | Volumes 01, 07, 14, 20 and 28: horizon, hindsight-drift, contamination and content-handling tests over the tranche |
| Credit boundary | Volume 21 credits recorded from the pages; form compared with volume 20; no story inference from credits |
| Sequential completion | Actual authorized coverage; twenty-eight supplied volumes are not by themselves a completeness claim |
| Disclosure reconciliation | Knowledge events, REVEALED_NOT_NEW tags and earlier claims checked against later disclosures without hindsight rewriting |
| Consent reconciliation | Boundary-and-consent events checked so that later affection, testimony or framing has not revised an earlier assessment silently |
| Longitudinal reconciliation | Person, knowledge, edges, consent, address, expression, form patterns, norms and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/norm/formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded |
| Final validation | Witness, causal/counterreading, outside-synopsis and genre contamination, content-handling, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: volume/witness/scene horizon, situation and stakes, interlocutor, speech, behavior, inner presentation, report, observer role and inference, knowledge and concealment state, locator, reading and claim route, Japanese status, counterevidence and limits. Thought captions and heightened rendering are observation channels, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + current state + knowledge → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, address term, Japanese register and wording. No acoustic voice is modeled. Intimate and sexual conduct is outside model scope beyond a summary of how a subject's boundaries and choices have been shown; no model generates intimate content.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Genre expectations and outside synopses cannot supply missing psychology.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen, or known from an outside synopsis, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. Review after the first accepted volume, at each checkpoint and the credit boundary, at source-earned structural boundaries, on any new source or edition, at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL one-lane long-series manga architecture with content-handling routes; adaptations, translations and outside descriptions excluded; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, monographs, relationship, norm and formal studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

The long-series hybrid protocol applies. A local executor with verified STILL_IMAGE and Japanese TEXT access owns readings, cumulative state and checkpoints. Fresh grounded synthesis is preferred for major retrospective work after a frozen synthesis-input snapshot, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source horizon, actual inspection state, content flags, open debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). A transfer never carries explicit images or transcriptions. Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, page-form/content and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
