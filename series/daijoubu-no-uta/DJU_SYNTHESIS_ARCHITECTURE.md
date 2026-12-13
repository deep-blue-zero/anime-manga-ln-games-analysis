---
title: "Daijoubu no Uta — synthesis architecture"
series: daijoubu-no-uta
artifact_id: DJU_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: DJU-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL one-lane manga longitudinal architecture and derived-use contract"
source_boundary: "Japanese main-series volumes 01-04 metadata verified; no narrative admission or inspection"
canonical_home: series/daijoubu-no-uta/DJU_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: DJU_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

DJU-G1 is the single project at `series/daijoubu-no-uta/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](DJU_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is the Japanese edition of 大丈夫の唄 volumes 1–4. None has been inspected. The intended corpus explains character development, directed relationships, ordinary life, Japanese expression and edition-specific page form. Because the genre and subject are unknown at bootstrap, this architecture is deliberately general and names a first-volume review (§6, §8) at which genre-specific homes are added or declined with reasons.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](DJU_SOURCE_INVENTORY.md) owns four witness aliases in one lane, witness verification, edition questions and source gaps. The volumes are prospective primary witnesses after authorized admission. Apparatus (covers, colour inserts, character introductions, afterwords, bonus pages, previews) stays component-specific. Platform chapters, store and platform descriptions, reviews, translations and any adaptation are excluded. Any second witness, such as a print edition, a scroll release or a translation, needs a new lane and an explicit comparison scope.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](DJU_PERSON_RELATIONSHIP_LEDGER.md), [page-form ledger](DJU_PAGE_FORM_LEDGER.md), [claim ledger](DJU_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](DJU_BOOTSTRAP_REVIEW.md) and routing descriptor. The person ledger holds typed identity, state, knowledge, directed-edge, expression and qualification schemas. The page-form ledger exists because the release format and colour are open and every form claim depends on the answer; it also holds lettering, including any verse. Neither replaces full prose.

Future `readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, apparatus classes, open format/colour/title questions, exclusions |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](DJU_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, page-form and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; relationship and formal duties now, genre-specific duties decided at the first-volume review |
| 5.7 Source route | Claim → reading/study anchor → volume/image/chapter/panel or scroll region |
| 5.8 Revision | Claim ledger; earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Person ledger knowledge fields, drawn-versus-story time, prospective method; one linear lane assumed until the pages show otherwise |
| 5.10 Contradiction | §6; witness, format and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; format calibration and evidence stabilization precede specialists and integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, format calibration, reading, review, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Knowledge and chronology | Knowledge-event fields; drawn and story time | Separate development from reader disclosure and memory | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory | initialized |
| Ordinary life and routine | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register | Source-verified expression samples | Written-expression interpretation; no performed voice | initialized |
| Release format, page or scroll form, colour | Page-form ledger plus full prose | Edition-qualified formal account mandatory | initialized |
| Lettering, diegetic writing and any verse | Page-form ledger lettering records | Account of recurring text if the pages establish it | initialized (schema); findings deferred to occurrence |
| Title reading and sense | Source-inventory control, then claim-ledger question | Settled from witness evidence; no thematic premise before reading | deferred to first inspection |
| Recurring motifs | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Genre-specific structures (for example institutions, chronology, illness, work) | First-volume review decides | New home only on recurring independent evidence | deferred to first-volume review |
| Harm, intimacy and other ethics contexts | Material CONTEXT/ETHICS claims | Specialist only if independent recurring work emerges | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Platform chapters, descriptions, translations, adaptations | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent page and expression reading

For each future authorized reading of a volume, the principal verifies the locked witness and the Japanese page-inspection route, reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full image context and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential sequence in which page or scroll form, or colour where present, carries a turn: compare how layout, pacing, framing or withheld reaction produces its effect against routine rendering in the same volume, and tie the proposed effect and its strongest rival to exact locators and a person's action or response. For the first volume the specialist also independently records the release format, colour state and chapter labels, so the format calibration rests on two separate inspections. If adequate inspection finds no consequential formal sequence, the specialist records that result with the images inspected and takes another dimension the volume warrants, such as directed relationships, ordinary conduct or Japanese expression; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether a page-turn or scroll-pacing claim fits the verified format, whether a colour claim fits the verified edition, whether outside descriptions of the story or the title have entered the reading, and whether Japanese wording or another character's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, images each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A family, household, workplace or other group may earn an ensemble study if group-level dynamics recur independently of the individual edges. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, ordinary life, Japanese expression and edition-specific form. The formal responsibility is mandatory because page or scroll form and colour are the work's only visual channel; it does not require an isolated document if substantial integrated sections explain it. Genre-specific specialists are anticipated, not yet mandatory; the first-volume review names them or records why none is needed. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, rendering versus persisting state, ordinary versus heightened context, actual development versus new disclosure, memory versus present action, and counterexamples. No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity, source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/DJU_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness and render basis, and the verified format, before interpreting a discrepancy. Then verify source layer, wording, attribution, chronology and frame. Distinguish rendering convention, different context, memory or flashback, reader disclosure, self-presentation, deception and genuine inconsistency. Never "correct" the manga from an outside description.

Production order: source binding and authorized OPEN run → first-volume reading with format calibration → first-volume architecture review → ordered volume readings with synchronized person, page-form and claim state → semantic checkpoints → source completion audit → longitudinal reconciliation → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate image/Japanese route, owner scope and OPEN state |
| Format calibration | Release format, colour state, chapter labels, title reading and locator grammar recorded from the bound witness by two separate inspections before any form claim |
| Unit completion | Full causal and counterreading prose, image coverage, required updates and exit freeze |
| First-volume architecture review | Genre-specific homes and specialists added or declined with reasons; method amended by targeted edit if the format changes the locator grammar |
| Sequential completion | Actual authorized coverage; latest supplied volume is not series completion |
| Longitudinal reconciliation | Person, knowledge, edges, expression, page-form patterns and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded |
| Final validation | Witness, causal/counterreading, contamination, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: volume/witness/chapter horizon, situation and stakes, interlocutor, speech, behavior, inner presentation, report, observer role and inference, locator, reading and claim route, Japanese status, counterevidence and limits. Rendering is an observation channel, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + current state → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, Japanese register and wording. No acoustic voice or sung performance is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Outside descriptions cannot supply missing psychology.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. Review after the first accepted volume (the first-volume architecture review, which is mandatory here because the genre is unknown), at source-earned structural boundaries, on any new source or edition, at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL one-lane manga architecture; format, colour, title and genre held open for first-volume calibration; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, the first-volume review, checkpoints, monographs, relationship and formal studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified STILL_IMAGE and Japanese TEXT access owns readings and cumulative state. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source horizon, actual inspection state, open debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, page-form and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
