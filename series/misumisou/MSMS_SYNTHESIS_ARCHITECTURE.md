---
title: "Misumisou — synthesis architecture"
series: misumisou
artifact_id: MSMS_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: MSMS-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL one-lane manga longitudinal architecture and derived-use contract"
source_boundary: "Japanese complete-edition (完全版) volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/misumisou/MSMS_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: MSMS_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

MSMS-G1 is the single project at `series/misumisou/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](MSMS_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is the Japanese complete edition (完全版) of ミスミソウ, volumes 1–6, creator metadata 押切蓮介. None has been inspected. The intended corpus explains character decisions and development, directed relationships and who knows what and when; where the pages depict them, acts of harm, their causes and consequences, the responses of peers, families and institutions, and the attributions of blame and justification that follow; ordinary life alongside crisis; Japanese register; and page form, including how harm is shown or withheld. It does so without importing earlier editions, adaptations, outside summaries or real cases, and under the method's [content-handling rules](MSMS_ANALYTICAL_METHOD.md#content-handling-harm-involving-minors).

The commissioning request noted that the work may depict severe violence and bullying involving minors. That unverified note shaped the harm, response and group-affiliation homes and the content rules. The homes are confirmed, revised or retired at the first-volume review (§8); the content rules stay in force regardless.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](MSMS_SOURCE_INVENTORY.md) owns six witness aliases in one lane, witness verification, edition questions and source gaps. The six volumes are prospective primary witnesses after authorized admission. Apparatus (covers, colour inserts, tables of contents, character introductions, author's notes, afterwords, previews, colophons) stays component-specific. Material the edition labels as added for the complete edition is classified at first inspection; story content in it is read in its printed position and carries an EDITION qualification. Earlier editions, adaptations, translations, serialization, outside summaries and audio are excluded; a second edition or lane would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](MSMS_PERSON_RELATIONSHIP_LEDGER.md), [harm, response and page-form ledger](MSMS_HARM_RESPONSE_AND_PAGE_FORM_LEDGER.md), [claim ledger](MSMS_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](MSMS_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity (with age and minor status only as stated), state, knowledge, group-affiliation, directed-edge, expression and qualification schemas. Group affiliation has its own schema because, if the content note holds, conduct within a class, a peer circle, a family or an institution is likely to recur and to shape who acts, who watches and who answers for what. The harm, response and page-form ledger exists because, if the content note holds, acts of harm, the responses to them, the causal links participants and readers draw between them, the judgments made about them and the page devices that show or withhold them can be expected to recur in every volume and need retrieval together under one set of content rules. If inspection shows no such pattern, those schemas hold only what actually occurs, the decision is recorded, and the ledger continues as a place/time and page-form ledger. Neither ledger replaces full prose.

Future `readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, harm-and-response and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, apparatus classes, complete-edition additions, excluded earlier edition/adaptation/translation/summary |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](MSMS_ANALYTICAL_METHOD.md#current-unit-story-synopsis) and content notice |
| 5.4 Infrastructure | Person, harm/response/page-form and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; relationship, harm-and-response and page-form duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → volume/chapter/image/panel/balloon |
| 5.8 Revision | Claim ledger; open questions, forecasts, earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Person ledger knowledge events, harm and response horizons, place/time records, prospective method and REVEALED_NOT_NEW |
| 5.10 Contradiction | §6; witness, layer and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, first-volume review, responsibility reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, question, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Knowledge, secrets and disclosure | Knowledge events; DISCLOSURE claims | Separate development from reader disclosure; who knows what when | initialized |
| Acts of harm | Harm records; HARM claims | Minimal non-graphic description; act, framing, motive, consequence and judgment apart | initialized; reviewed after volume 01 |
| Responses of peers, families and institutions | Response records; INSTITUTION claims | Knowledge and opportunity shown before inaction is claimed | initialized; reviewed after volume 01 |
| Causal links, escalation and retaliation | Causal-link records | Basis (stated, shown, inferred) and rival account recorded | initialized; reviewed after volume 01 |
| Blame, justification and responsibility | Attribution records; RESPONSIBILITY claims | Characters' judgments, narrative framing and analyst EVALUATION apart | initialized |
| Group affiliation and group conduct | Affiliation records; GROUP claims | Group acts traced to named participants; roles per event, not per person | initialized; reviewed after volume 01 |
| Open questions and forecasts | Claim ledger questions and predictions | Prospective freezes and adjudication; no hindsight foresight | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory | initialized |
| Ordinary life and low-stakes conduct | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register | Source-verified expression samples; lettering records | Written-expression interpretation; no performed voice | initialized |
| Page form, depiction mode and rendering register | Harm/response/page-form ledger plus full prose | Edition-qualified formal account mandatory | initialized |
| Place, season and chronology | Place/time records | Who is where when; elapsed time; sequence uncertainty | initialized |
| Content handling | Method rules; reading self-check; reviewer audit | Audited at every unit, checkpoint and release | initialized |
| Recurring motifs and imagery, including any use of the title plant | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Complete-edition additions | Source inventory; EDITION claims | Classified and horizon-placed before use | deferred to first inspection |
| Social and real-world context | CONTEXT claims with external basis | May frame questions; never substitutes for page evidence or supplies an event or judgment | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Earlier edition, adaptation, translation, summary claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

<a id="independent-harm-and-page-reading"></a>

### Independent harm and page reading

For each future authorized reading of a volume, the principal verifies the locked witness and the Japanese page-inspection route, reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full page context and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential sequence of harm or decision: an act of harm, a choice to act, intervene, conceal or stay silent, or a response by a peer, family member or institution. Compare how panel arrangement, page turns, lettering, depiction mode and rendering register present the sequence against routine pages; separate what is shown from what a participant claims; trace who knew what and who chose what; and tie the proposed effect and its strongest rival to exact pages and named people. If adequate inspection finds no consequential sequence of that kind, the specialist records that result with the pages inspected and takes another dimension the volume warrants, such as directed relationships, knowledge and disclosure, group conduct, ordinary life or Japanese register; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether dread or heightened rendering is being read as literal event or direct mind access, whether a participant's justification or accusation has entered the analyst's voice, whether culpability has been assigned from the analyst's norms rather than labeled EVALUATION, whether victim or perpetrator has been fixed as an identity rather than a relation to an act, whether group conduct has hidden which named people acted, whether a later disclosure has been read back into an earlier horizon, whether an outside summary, an adaptation, genre expectation or a real case has entered the reading, and whether Japanese wording or another character's conduct limits the inference. The reviewer also audits the content-handling rules: description beyond the minimum, unstated ages, abusive quotation without purpose, diagnosis, or sexualized description. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge states, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, pages each participant inspected, located observations, alternatives, review challenges, the content-handling audit and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type, including complete-edition additions. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A group, class, family or institution may earn its own study if group-level dynamics recur independently of individual edges. A harm-and-response study may be earned once harm events, responses, causal links and attributions recur enough to need a sustained argument about how the work presents harm, complicity, retaliation and responsibility. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, knowledge and disclosure, harm, response and responsibility (unless the first-volume review retires those homes with a recorded reason), ordinary life, Japanese register and page form. The harm-and-response and form responsibilities are mandatory if the review confirms the content note: how the pages show, withhold or aftermath an act carries much of what the work says about it. They do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, justification versus shown motive, heightened presentation versus persisting state, ordinary versus crisis context, actual development versus new disclosure, the person's acts versus what was done to them, and counterexamples. A person's harmful acts or suffering belong in their portrait without becoming its whole.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal and knowledge state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters and adults. Record identity and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/MSMS_<subject>_MONOGRAPH.md`, written under the content-handling rules. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness, edition and render basis before interpreting a discrepancy. Then verify source layer (speech, thought, caption, document, rumour, ruby), wording, attribution, chronology and frame. Distinguish heightened rendering, different context, reader disclosure, self-presentation, a participant's partial or self-serving account, deception, concealment and genuine inconsistency. Never "correct" manga analysis from an earlier edition, an adaptation, outside summaries, real cases or general knowledge of the work.

Production order: source binding and authorized OPEN run → volume 01 reading with synchronized person, harm/response/page-form and claim state → first-volume architecture review → ordered readings of volumes 02–06 → semantic checkpoints after volume 03 and at the end of the supplied volumes → source completion audit → longitudinal reconciliation, including a responsibility audit that rereads knowledge, harm, response, causal-link and attribution records at their own horizons → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, content rules, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate image/Japanese route, owner scope and OPEN state |
| Unit completion | Full causal and counterreading prose, page coverage, required updates, content-handling audit and exit freeze |
| First-volume architecture review | Content note, genre, chapter grammar and edition apparatus checked against volume 01; harm, response, causal-link, attribution and group-affiliation homes confirmed, revised or retired with a recorded reason |
| Sequential completion | Actual authorized coverage; volume 06 as the latest supplied volume is not by itself a claim that the work ends there |
| Responsibility reconciliation | Knowledge, harm, response, causal-link and attribution records and REVEALED_NOT_NEW tags checked against later disclosures without hindsight rewriting; prospective clue credit audited |
| Longitudinal reconciliation | Person, knowledge, group affiliation, edges, expression, harm/response/page-form patterns and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/harm/formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; open questions resolved or legitimately bounded as unresolved |
| Final validation | Witness, causal/counterreading, contamination (earlier edition, adaptation, summary, real cases), content handling, edition, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: volume/witness/chapter horizon, situation and stakes, interlocutor, group context, speech, behavior, inner presentation, report, observer role and inference, knowledge state, locator, reading and claim route, Japanese status, counterevidence and limits. Monologue and heightened rendering are observation channels, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, edition (including whether complete-edition additions are in scope), exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + current state + knowledge → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, Japanese register and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Outside summaries, real cases and genre convention cannot supply missing psychology or motives.

The content-handling rules bind every model and test. Models of people who harm or are harmed represent appraisal and decision, not the operational detail of harm. No model output, test prompt or validation scenario depicts violence, bullying or abuse involving minors; a test that would require one is redesigned at decision level or marked NO_DIAGNOSTIC_OPPORTUNITY.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen, or known from outside descriptions, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. A first-volume architecture review is mandatory: after volume 01 is accepted, confirm or revise the content-note-dependent homes (harm, response, causal-link, attribution, group affiliation), the chapter grammar of the locator, the classification of complete-edition apparatus and the specialist default before volume 02 is admitted. Review again on the first inspection of edition-added material, at source-earned structural boundaries, on any new source or edition, at sequential completion, before specialists and synthesis, and before release. The content-handling rules are not retired by any review; they may be tightened, and any loosening needs an owner-approved amendment.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, open questions, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL one-lane manga architecture for the complete edition; binding content-handling rules; harm, response and group-affiliation homes conditional on first-volume review; earlier editions, adaptations and outside summaries excluded; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, monographs, relationship, harm-and-response and formal studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified STILL_IMAGE and Japanese TEXT access owns readings and cumulative state. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source and edition horizon, actual inspection state, open questions and debts, the content-handling rules, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, harm/response/page-form and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
