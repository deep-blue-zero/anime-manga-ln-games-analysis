---
title: "Kamikakushi no Eden — synthesis architecture"
series: kamikakushi-no-eden
artifact_id: KKSE_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: KKSE-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL one-lane manga longitudinal architecture and derived-use contract"
source_boundary: "Japanese volumes 01-10 (volume 02 a digital-bonus edition) metadata verified; no narrative admission or inspection"
canonical_home: series/kamikakushi-no-eden/KKSE_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: KKSE_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

KKSE-G1 is the single project at `series/kamikakushi-no-eden/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](KKSE_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is the Japanese edition of 神隠しの楽園 volumes 1–10, creator metadata 佐原玄清; volume 2 is a digital-bonus edition. None has been inspected. The intended corpus explains character development and decisions, directed relationships, who knows what and when, who is where, the setting's claimed and demonstrated rules, how the work discloses and withholds, ordinary life alongside crisis, Japanese register and ruby, and page form, without importing folklore, genre expectation, adaptations or outside summaries.

The title suggests a premise built on a disappearance and a place presented as a paradise; this architecture is designed to serve that premise if the pages bear it out and to be revised at the first-volume review if they do not (§8).

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](KKSE_SOURCE_INVENTORY.md) owns ten witness aliases in one lane, witness verification, edition questions and source gaps. The ten volumes are prospective primary witnesses after authorized admission. Apparatus (covers, colour inserts, tables of contents, character introductions, author's notes, afterwords, previews) stays component-specific. Volume 2's digital bonus is edition-specific apparatus until inspection classifies it; story content in it is read only under a run that names it and carries an edition qualification. Adaptations, translations, serialization, outside summaries and audio are excluded; a second edition or lane would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](KKSE_PERSON_RELATIONSHIP_LEDGER.md), [disclosure, setting-rule and page-form ledger](KKSE_DISCLOSURE_RULE_AND_PAGE_FORM_LEDGER.md), [claim ledger](KKSE_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](KKSE_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity, state, knowledge, whereabouts, directed-edge, expression and qualification schemas. Knowledge and whereabouts carry their own fields because a premise built on a disappearance makes who is missing, who knows it and who believes what recurring questions. The disclosure, setting-rule and page-form ledger exists because, if the work is organized around the unexplained disappearance its title suggests, what the setting is claimed or shown to do, how and when the pages disclose it, and the page devices that carry each reveal can be expected to recur in every volume and need retrieval together. If inspection shows no such premise, the setting-rule and whereabouts schemas stay empty and the decision is recorded; the ledger continues as a disclosure and page-form ledger. Neither ledger replaces full prose.

Future `readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, disclosure and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, apparatus classes, volume 2 digital bonus, excluded adaptation/translation/summary |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](KKSE_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, disclosure/setting-rule/page-form and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; relationship, disclosure/setting-rule and page-form duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → volume/chapter/image/panel/balloon |
| 5.8 Revision | Claim ledger; open questions, forecasts, earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Person ledger knowledge and whereabouts events, place/time records, prospective method and REVEALED_NOT_NEW |
| 5.10 Contradiction | §6; witness, layer and attribution checks precede reconciliation |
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
| Knowledge, secrets and disclosure | Knowledge events; disclosure records; DISCLOSURE claims | Separate development from reader disclosure; who knows what when | initialized |
| Whereabouts and disappearance | Whereabouts events; place/time records | Who is where, missing or believed missing, by whose account | initialized; reviewed after volume 01 |
| Setting rules and phenomena | Setting-rule records; WORLD_RULE claims | Claimed, demonstrated, inferred and folk-label layers kept apart | initialized; reviewed after volume 01 |
| Open questions and forecasts | Claim ledger questions and predictions | Prospective freezes and adjudication; no hindsight foresight | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory | initialized |
| Ordinary life and low-stakes conduct | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register and ruby | Source-verified expression samples; lettering records | Written-expression interpretation; no performed voice | initialized |
| Page form, page-turn reveals and rendering register | Disclosure/page-form ledger plus full prose | Edition-qualified formal account mandatory | initialized |
| Recurring motifs and imagery | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Communities, institutions and groups | INSTITUTION claims | Specialist only if independent recurring work emerges | deferred to recurrence |
| Abduction, captivity, violence, death and other harm | Material CONTEXT/ETHICS claims | Minimal description; specialist only if independent recurring work emerges | deferred |
| Folklore, religion and genre context | CONTEXT claims with external basis | May frame questions; never substitutes for page evidence or supplies a rule | deferred |
| Volume 2 digital bonus | Source inventory; EDITION claims | Classified and horizon-placed before use | deferred to first volume 02 inspection |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Adaptation, translation, summary claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent disclosure and page reading

For each future authorized reading of a volume, the principal verifies the locked witness and the Japanese page-inspection route, reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full page context and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential disclosure sequence: a reveal, a withheld or partly shown figure, a page-turn turn, or a scene in which a setting rule is claimed or demonstrated. Compare how panel arrangement, page turns, lettering and rendering register produce the disclosure against routine pages, separate what is shown from what a character claims, and tie the proposed effect and its strongest rival to exact pages and a named person's action, knowledge or response. If adequate inspection finds no consequential sequence of that kind, the specialist records that result with the pages inspected and takes another dimension the volume warrants, such as directed relationships, whereabouts and knowledge, ordinary conduct or Japanese register; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether dread or abstract rendering is being read as literal event or demonstrated rule, whether a character's claim about the setting is treated as fact, whether a clue is being credited as prospective after a later reveal, whether a later disclosure has been read back into an earlier horizon, whether folklore, genre expectation or an outside summary has entered the reading, and whether Japanese wording, ruby or another character's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge and whereabouts states, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, pages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type, including volume 2's bonus material. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A group, community or institution may earn its own study if group-level dynamics recur independently of individual edges. A setting-and-disclosure study may be earned once claimed and demonstrated rules, open questions and their dispositions recur enough to need a sustained argument. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, knowledge, whereabouts and disclosure, the setting's rules as claimed and as shown (unless the first-volume review retires the whereabouts or setting-rule homes with a recorded reason), ordinary life, Japanese register and page form. The disclosure and form responsibilities are mandatory: the page is the work's only evidence of what it shows, when and how, and a premise built on something unexplained would carry much of its meaning there. They do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, claim versus demonstration, heightened presentation versus persisting state, states produced by an in-world phenomenon versus a person's own development, ordinary versus crisis context, actual development versus new disclosure, and counterexamples.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal, knowledge and whereabouts state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/KKSE_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness, edition and render basis before interpreting a discrepancy. Then verify source layer (speech, thought, caption, document, rumour, ruby), wording, attribution, chronology and frame. Distinguish heightened rendering, different context, reader disclosure, self-presentation, a speaker's partial or mistaken account, deception, an in-world rule not yet understood and genuine inconsistency. Never "correct" manga analysis from folklore, genre expectation, outside summaries or general knowledge of the work.

Production order: source binding and authorized OPEN run → volume 01 reading with synchronized person, disclosure/page-form and claim state → first-volume architecture review → ordered readings of volumes 02–10 → semantic checkpoints after volume 05 and at the end of the supplied volumes → source completion audit → longitudinal reconciliation, including a disclosure audit that rereads earlier knowledge, whereabouts, setting-rule and question states at their own horizons → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate image/Japanese route, owner scope and OPEN state |
| Unit completion | Full causal and counterreading prose, page coverage, required updates and exit freeze |
| First-volume architecture review | Premise, genre, chapter grammar, ruby and title reading checked against volume 01; setting-rule and whereabouts homes confirmed, revised or retired with a recorded reason |
| Sequential completion | Actual authorized coverage; volume 10 as the latest supplied volume is not a series-completion claim |
| Disclosure reconciliation | Knowledge, whereabouts, setting-rule and question records and REVEALED_NOT_NEW tags checked against later disclosures without hindsight rewriting; prospective clue credit audited |
| Longitudinal reconciliation | Person, knowledge, whereabouts, edges, expression, disclosure/page-form patterns and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/disclosure/formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; open questions resolved or legitimately bounded as unresolved |
| Final validation | Witness, causal/counterreading, folklore/genre/summary contamination, edition, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: volume/witness/chapter horizon, situation and stakes, whereabouts, interlocutor, speech, behavior, inner presentation, report, observer role and inference, knowledge state, locator, reading and claim route, Japanese status, counterevidence and limits. Monologue and heightened rendering are observation channels, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, edition (including whether volume 2 bonus material is in scope), exclusions and version. Separate disposition, developmental state, temporary condition and states produced by an in-world phenomenon, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + current state + knowledge → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, Japanese register and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Folklore, genre convention and outside summaries cannot supply missing psychology or world rules.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen, or known from outside descriptions, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. A first-volume architecture review is mandatory: after volume 01 is accepted, confirm or revise the premise-dependent homes (whereabouts, setting rules), the chapter grammar of the locator, the ruby and title-reading controls and the specialist default before volume 02 is admitted. Review again on the first inspection of volume 2's digital bonus, at source-earned structural boundaries, on any new source or edition, at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, open questions, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL one-lane manga architecture; disclosure, setting-rule and whereabouts homes conditional on first-volume review; adaptations and outside summaries excluded; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, monographs, relationship, disclosure and formal studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified STILL_IMAGE and Japanese TEXT access owns readings and cumulative state. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source and edition horizon, actual inspection state, open questions and debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, disclosure/page-form and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
