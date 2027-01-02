---
title: "Shitto Tantei no Hebiya-san — synthesis architecture"
series: shitto-tantei-no-hebiya-san
artifact_id: STH_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: STH-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL one-lane light-novel longitudinal architecture and derived-use contract"
source_boundary: "Japanese light-novel volumes 01-03 import and Drive propagation metadata verified; no narrative admitted or inspected"
canonical_home: series/shitto-tantei-no-hebiya-san/STH_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: STH_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

STH-G1 is the single project at `series/shitto-tantei-no-hebiya-san/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](STH_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is the Japanese light-novel edition of 嫉妬探偵の蛇谷さん volumes 1–3. None has been inspected, and the light-novel classification itself is provisional. The intended corpus explains character development, directed relationships, narration, focalization and interiority, any investigative structure and clue disclosure the text establishes, attributed jealousy as a directed appraisal, ordinary life, Japanese expression and wordplay, and the bounded role of illustrations, without importing adaptations, translations, web summaries or the creators' other works.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](STH_SOURCE_INVENTORY.md) owns three witness aliases in one lane, witness verification and source gaps. The prose of each volume is a prospective primary witness after authorized admission. Illustrations are a secondary, paratextual channel inside the same witness, inspected in the STILL_IMAGE lane and never allowed to override the prose. Apparatus (cover, colour inserts, character introductions, afterword, bonus stories, previews) stays component-specific. Adaptations, translations, serialization or web versions (none checked) and the creators' other works are excluded.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](STH_PERSON_RELATIONSHIP_LEDGER.md), [narration, investigation and illustration ledger](STH_NARRATION_INVESTIGATION_AND_ILLUSTRATION_LEDGER.md), [claim ledger](STH_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](STH_BOOTSTRAP_REVIEW.md) and routing descriptor. The person ledger holds typed identity (with age status), state, knowledge, directed-edge, appraisal, expression and qualification schemas. The narration ledger exists because narrative mode, focalizer and reliability condition every claim in a prose volume, and in a work that may turn on investigation they also govern what the reader is told and when; it therefore carries the conditional case, clue and inference schemas beside illustration, paratext and content-flag records. Neither replaces full prose.

Future `readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, narrational and investigative arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, prose and illustration channels, apparatus classes, excluded adaptations/translations/other works |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](STH_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, narration/investigation/illustration and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; relationship/appraisal, narration/focalization, investigation/disclosure and illustration duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → volume/chapter/spine/paragraph or image occurrence |
| 5.8 Revision | Claim ledger; earlier arguments, freezes, solution forecasts and dependent work retained |
| 5.9 Time/knowledge/continuity | Person ledger knowledge events, clue disclosure order, prospective method, chapter frontiers and separated orders |
| 5.10 Contradiction | §6; witness, layer, focalizer, investigator-versus-text and attribution checks precede reconciliation |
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
| Knowledge and chronology | Knowledge-event fields; publication, disclosure and story orders | Separate development from reader disclosure | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory | initialized |
| Attributed jealousy and envy | Appraisal records linked to edges plus full prose | Attribution source, valued relation, rival and uptake per party | initialized; closes NOT_APPLICABLE if the text gives such appraisals no recurring role |
| Investigation: cases, clues, inference and disclosure | Case, clue and inference records plus full prose | Investigator's conclusion versus textual confirmation; disclosure order stated | initialized; closes NOT_APPLICABLE if the text gives investigation no recurring role |
| Narration, focalization and reliability | Narration ledger segments plus full prose | Per-act reliability account mandatory | initialized |
| Interiority | Interiority chains plus full prose | Explicit/inferred/not-shown links kept | initialized |
| Ordinary life, school and work | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese register and wordplay | Source-verified expression and wordplay records, including name play | Written-expression interpretation; no performed voice | initialized |
| Illustrations and paratext | Narration ledger illustration and paratext records | Placement and prose/image relation stated; never overriding prose or establishing age | initialized |
| Ages, and sensitive content involving minors or unknown ages | Identity age-status fields; content flags with owner flag | Neutral framing categories only; owner direction before further work on a flagged sequence | initialized (gate); specialist only if recurring work emerges and the owner directs it |
| Other sensitive content (coercion, violence, surveillance and privacy intrusion) | Content flags plus material ETHICS claims | Minimum-description rule | deferred to occurrence |
| Running jokes and motifs | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Adaptation, translation or other-work claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent prose and investigation reading

For each future authorized reading of a volume, the principal verifies the locked witness and the Japanese TEXT and STILL_IMAGE inspection routes, reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full unit context and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential sequence in which narration, investigation or an attributed appraisal bears on a relationship: compare what the narration and any investigator assert about a person with the conduct and speech the text shows, trace the disclosure order of any clues the sequence relies on, and tie the proposed reading and its strongest rival to exact paragraphs and a named person's action or response. The specialist also checks each illustration placed in or before that sequence against the prose. If adequate inspection finds no consequential sequence of that kind, the specialist records that result with the passages inspected and takes another dimension the volume warrants, such as ordinary conduct, Japanese expression or knowledge asymmetry; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether the narrator's or an investigator's account has been taken on trust, whether represented interiority has been over-read, whether an emotion label has been accepted from one party's attribution or from the title, whether an illustration has overridden the prose or been used to infer age, and whether the title's wording, genre expectation, the creators' other works or outside summaries have entered the reading. The reviewer also confirms that every sequence under the sensitive-content gate is recorded by neutral category, locator and owner flag only. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions (including solution forecasts) before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, passages and images each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A narrator or focal character may earn a narrational study if reliability, self-presentation or the gap between narration and conduct recurs independently of individual relationships. If cases recur, an investigative study may examine how inquiry, disclosure and the participants' appraisals shape one another; it is earned by recurrence, not by the title. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, narration and focalization, interiority, ordinary life, Japanese expression and the role of illustrations, and for investigation and attributed jealousy to the extent the text gives them a role. Narration and focalization are mandatory responsibilities because in a prose volume every observation arrives through them; they do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, narration versus shown behavior, an investigator's conclusion versus what the text confirms, one party's emotion attribution versus the subject's own account, ordinary versus heightened context, actual development versus new disclosure, and counterexamples. Interiority attributed to a non-focal person stays an observer's inference unless the text grants direct access.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity, source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/STH_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. A monograph, like every other artifact, follows the method's sensitive-content and age gate. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness and source layer (prose, illustration, paratext) before interpreting a discrepancy. Then verify wording, focalizer, attribution, chronology and disclosure order. Distinguish narrator misjudgment, an investigator's error or deliberate misdirection within the story, a character's self-presentation, comic exaggeration, different context, reader disclosure, illustration divergence and genuine inconsistency. Never "correct" the prose from an illustration, an adaptation, a translation or a remembered summary.

Production order: source binding and authorized OPEN run → ordered volume readings with synchronized person, narration/investigation/illustration and claim state → semantic checkpoints → source completion audit → longitudinal reconciliation → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls, schemas and sensitive-content gate; CLOSED, no run |
| Admission | Exact witness and ordered spine/chapter map, package integrity at binding, adequate TEXT and STILL_IMAGE route, owner scope and OPEN state |
| Unit completion | Full causal and counterreading prose, prose and illustration coverage, frozen and adjudicated forecasts, required updates, content flags raised and exit freeze |
| Sequential completion | Actual authorized coverage; latest supplied volume is not series completion |
| Longitudinal reconciliation | Person, age status, knowledge, edges, appraisals, cases, narration, expression and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated; conditional dimensions kept or closed NOT_APPLICABLE |
| Specialist convergence | Conflicting person/relationship/narrational/investigative claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded; owner flags resolved or carried as stated limits |
| Final validation | Witness, causal/counterreading, contamination, referential, sensitive-content and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: volume/witness/chapter horizon, age status as the text establishes it, situation and stakes, interlocutor, speech, behavior, represented thought with its narrational access, report, observer role and inference, attributed appraisal and its source where present, investigative role and knowledge where present, locator, reading and claim route, Japanese status, counterevidence and limits. Narration about a person is an observation channel filtered by its focalizer, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + current state → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, Japanese register and wording. No acoustic voice is modeled, and an illustration's rendering of a person does not define their appearance or age beyond what the prose supports. A model's scope excludes romantic or sexual conduct involving any person whose adulthood the text has not established, beyond stating at summary level how that person's boundaries and choices have been shown.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Outside summaries, adaptations and the creators' other characters cannot supply missing psychology.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized, and none may generate romantic or sexual content involving any person whose adulthood the text has not established. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. Review after the first accepted volume, at source-earned structural boundaries, on any new source or edition, at sequential completion, before specialists and synthesis, and before release. The first review confirms or revises the light-novel classification and decides whether the investigation and attributed-jealousy dimensions stay initialized or close as NOT_APPLICABLE.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2027-01-02 | INITIAL one-lane light-novel architecture; conditional investigation and attributed-jealousy dimensions; sensitive-content and age gate; adaptations/translations/other works excluded; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, monographs, relationship, narrational and investigative studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified Japanese TEXT and STILL_IMAGE access owns readings and cumulative state. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source horizon, actual inspection state (prose and illustrations separately), open debts including owner flags, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, narration/investigation/illustration and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
