---
title: "The Mimosa Confessions — synthesis architecture"
series: the-mimosa-confessions
artifact_id: MIMO_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: MIMO-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL one-lane multi-volume light-novel longitudinal architecture and derived-use contract"
source_boundary: "Japanese light-novel volumes 01-05 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/the-mimosa-confessions/MIMO_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: MIMO_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

MIMO-G1 is the single project at `series/the-mimosa-confessions/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](MIMO_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is the Japanese light novel ミモザの告白, volumes 1–5, with no creator or publisher metadata in the import record. None has been inspected. The intended corpus explains character development and directed relationships, self-presentation, naming, self-reference and address, disclosure and the responses of peers, families and school as the text establishes them, narration, focalization and retrospective stance, Japanese register, ruby and typography, and illustrations as paratext, without importing adaptations, translations, outside synopses or genre expectations the text does not bear out.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed. The general-knowledge premise and the title's ミモザ and 告白 cues are hypotheses, not pre-established themes. The people's ages are UNVERIFIED, and the [age, consent and sensitive-framing gate](MIMO_ANALYTICAL_METHOD.md#age-consent-and-sensitive-framing-gate) binds every artifact.

## 2. Evidence topology and artifact homes

The [source inventory](MIMO_SOURCE_INVENTORY.md) owns five witness aliases in one lane, witness verification, edition questions and source gaps. Each volume is a prospective primary witness after authorized admission; the owner may divide a volume into chapter-bounded tranches with frozen horizons. Apparatus (covers, colour inserts, frontispieces, illustrations, character pages, afterwords, publisher material and previews) stays component-specific; a preview of a later volume is quarantined later-horizon material. Adaptations, translations, serialization, blurbs, reviews, interviews and web synopses are excluded; a further volume, edition or lane would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](MIMO_PERSON_RELATIONSHIP_LEDGER.md), [disclosure and social-response ledger](MIMO_DISCLOSURE_AND_SOCIAL_RESPONSE_LEDGER.md), [narration, text and illustration ledger](MIMO_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER.md), [claim ledger](MIMO_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](MIMO_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity, state, knowledge, directed-edge, address and self-reference, expression and qualification schemas, with identity fields that keep a person's self-account, the narrator's perception and other people's usage apart, and an age field that reads UNVERIFIED until the text states an age. The disclosure and social-response ledger exists because the expected premise makes self-presentation changes, disclosures (by the person concerned or by others), rumour, and the responses of peers, families and school recur as events that are neither a single person's state nor a single directed edge; it keeps institutional rules as stated apart from rules established. If inspection shows the premise works otherwise, unused record types stay empty and the decision is recorded there. The narration, text and illustration ledger exists because focalization, retrospective stance, narrated withholding, self-reference forms, ruby, typography and illustrations are expected to carry meaning in the prose, and because the title's cues and all sensitive-framing records with their owner flags need one place. None of these ledgers replaces full prose. Every record carries a component value (MAIN or APPARATUS).

Future `readings/` holds each volume's or tranche's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, social-world and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; five-volume light-novel lane with optional chapter-bounded tranches, apparatus classes, quarantined previews, edition questions, excluded adaptation, translation, serialization and synopsis |
| 5.3 Sequential output | Method complete-unit contract; full prose plus every cumulative home; required [current-unit story synopsis](MIMO_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, disclosure/social-response, narration/text/illustration and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; identity, naming and address, disclosure and social response, directed relationships, narration and retrospective stance, text form, earned homes |
| 5.7 Source route | Claim → reading/study anchor → witness/volume/spine member/paragraph (and ruby or illustration) |
| 5.8 Revision | Claim ledger; earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Separate publication, disclosure, story, knowledge and backstory orders; narrating versus experiencing self; knowledge events; per-volume and per-tranche horizons; REVEALED_NOT_NEW; names and self-reference at their own horizons |
| 5.10 Contradiction | §6; witness, component, layer, ruby and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization, premise confirmation, disclosure reconciliation and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, premise confirmation, sensitive framing, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast, flag and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Knowledge and discovery | Knowledge-event fields; KNOWLEDGE claims | Who knows, conceals, suspects or misrepresents what, and when | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory | initialized |
| Self-presentation, self-reference and naming | Identity and address fields; presentation records; IDENTITY claims | Self-account, narrator's perception, others' usage and institutional record kept apart at each horizon | initialized; premise confirmed, revised or retired at first reading |
| Disclosure, rumour and outing | Disclosure records; DISCLOSURE claims | Who told whom what, by whose choice and with what consequence | initialized |
| Peers, family, school and institutional rules | Social-response and institution records; SOCIAL claims | Named conduct separated from generalization; rule as stated separated from rule established | initialized |
| Narration, focalization and retrospective stance | Narration/text/illustration ledger plus full prose | Focalizer and temporal stance per section; narrating self's later knowledge separated; reliability per act | initialized |
| Japanese speech/thought/register | Source-verified expression samples | Written-expression interpretation; no performed voice | initialized |
| Ruby and typography | Narration/text/illustration ledger | Base text and reading kept as separate layers | initialized |
| Ordinary school and home life | Contextual samples | Baseline and counterexample coverage | initialized |
| Illustrations and apparatus | Illustration records | Paratext corroborates or frames; never overrides prose; never establishes identity or age | initialized |
| Title cues ミモザ and 告白 | Title-and-motif records | Located invocation and rival reading before any title claim | initialized; NO_FINDINGS until the text invokes them |
| Age, consent and sensitive framing | Sensitive-framing records with owner flags; ETHICS claims | Framing level only; ages UNVERIFIED unless stated; every instance flagged for the owner | initialized |
| Recurring motifs | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Theme | Claims derived from recurring conflict | Derived, not assigned | deferred to recurrence |
| School youth-drama genre context | CONTEXT/EVALUATION claims with external basis | May frame questions; never establishes events or motives | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Adaptation, translation, synopsis claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent disclosure and relationship reading

For each future authorized reading of a volume or tranche, the principal verifies the locked witness and the inspection route (Japanese TEXT with ruby preserved plus STILL_IMAGE for illustrations and image-rendered text), reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full unit and works in a separate context before seeing the principal's draft. The default specialist assignment is the unit's most consequential disclosure, change of self-presentation, self-reference or name, or social response to one: reconstruct who knew what before and after, who disclosed it, by whose choice and through what channel, how the narrator frames it against what the person concerned says and does, how address and reference terms change, how named peers, family members or school staff respond and under which stated rules, and the strongest rival reading, tying each step to exact passages and a named person's decision, knowledge or response. If adequate inspection finds no such sequence, the specialist records that result with the passages inspected and takes another dimension the unit warrants, such as a directed relationship in each direction, narration and retrospective stance, ordinary school or home life, or Japanese register; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether the narrator's perception of a person has been adopted as that person's self-account, whether analytical or outside vocabulary has replaced the text's own words for identity, names or relationships, whether an English pronoun or name choice asserts more than the text establishes at that horizon, whether a group response has been generalized beyond the conduct the text shows, whether a character's statement of a school or family rule has been adopted as established fact, whether a later disclosure has been treated as present development or as foreshadowing found by hindsight, whether the general-knowledge premise, a title cue or a genre convention has filled a gap the text left open, whether an illustration has overridden the prose or been read as establishing identity or age, whether a ruby gloss has been collapsed, whether any age has been assumed rather than stated, whether any material under the age, consent and sensitive-framing gate has been described beyond framing level or left without an owner flag, whether outside synopses or adaptations have entered the reading, whether the analyst's own norms have produced a verdict, and whether Japanese wording or another person's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge states, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The unit's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, passages and illustrations each participant inspected, located observations, alternatives, review challenges, every sensitive-framing record with its owner flag, and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A social-world study (a class, a family, a school as an institution) may earn its own home if group-level dynamics and rules recur independently of the individual edges. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, self-presentation, naming and address, disclosure and social response, narration and retrospective stance, and Japanese expression, with illustrations as bounded paratext. The identity, disclosure and narration responsibilities are mandatory if the first readings confirm that they carry the causal and interior evidence, as the expected premise suggests; they do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, self-account versus the narrator's perception versus others' usage, narrating self versus experiencing self, thought versus speech, ordinary versus charged context, actual development versus new disclosure, and counterexamples. Every study and portrait applies the age, consent and sensitive-framing gate.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal and knowledge state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity, source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/MIMO_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check component, witness and render basis before interpreting a discrepancy. Then verify source layer (narration, speech, thought, message or document, rumour, recollection, illustration, caption), ruby layer, wording, attribution, story time, disclosure order and frame. Distinguish narrated withholding, a later disclosure about the past, a narrator's misperception, a character's misstatement, concealment or deception, a second narrator's differing account, changed usage over time and genuine inconsistency. Never "correct" novel analysis from the general-knowledge premise, a title cue, an outside synopsis or a remembered adaptation.

Production order: source binding, chapter maps and authorized OPEN run → volumes 01–05 in order, each read as one unit or in owner-authorized chapter-bounded tranches, with synchronized person, disclosure/social-response, narration/text/illustration and claim state → semantic checkpoint after volume 01, including the premise and title-cue confirmation records → semantic checkpoints after volume 03 and at volume 05 → source completion audit → disclosure reconciliation that rereads earlier knowledge, naming and relationship states at their own horizons → longitudinal reconciliation → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, chapter map, adequate text, ruby and image route, owner scope and OPEN state |
| Unit completion | Full causal and counterreading prose, coverage with chapter map and focalizer and temporal-stance table, required updates, English pronoun and naming choices recorded, and exit freeze |
| Age and sensitive framing | Every relevant record at framing level only, ages UNVERIFIED unless stated, every instance carrying an owner flag and listed in the manifest; a breach holds acceptance until repaired |
| Premise confirmation | Accepted record from the first reading stating which parts of the general-knowledge premise and the title cues the text confirmed, revised or retired, with locators, before premise-dependent record types are used as established |
| Sequential completion | Actual authorized coverage; five supplied volumes are not by themselves a completeness claim |
| Disclosure reconciliation | Knowledge events, disclosures, REVEALED_NOT_NEW tags, name and self-reference histories and earlier claims checked against later disclosures without hindsight rewriting |
| Longitudinal reconciliation | Person, knowledge, edges, address, presentation, disclosure, social-response, form patterns and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person, relationship, social and formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded; outstanding owner flags listed |
| Final validation | Witness, causal/counterreading, premise and title contamination, outside-synopsis and adaptation contamination, self-account versus perception, sensitive-framing and explicitness, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: component, volume/tranche/witness/scene horizon, story time, situation and stakes, interlocutor, speech, behavior, narrated interiority, focalizer and temporal stance, self-reference and the names and address terms used by and for the subject at that horizon, report, observer role and inference, knowledge state, locator, reading and claim route, Japanese status, counterevidence and limits. Narrated thought and a narrator's perception of another person are observation channels, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW. A person's self-understanding is modeled from that person's own words and conduct; others' perceptions are modeled as those others' states.

Rules use trigger + perceived stakes + current state + knowledge → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, address term, self-reference, Japanese register and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Genre conventions, the general-knowledge premise, outside synopses and stereotypes cannot supply missing psychology or identity. Models never generate romantic or sexual content involving a minor or a person whose age is unverified, and material under the age, consent and sensitive-framing gate enters a model only as a bounded, framing-level state or response family.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release; a later volume withheld from the model author is a natural diagnostic opportunity. Material already seen, or known from outside sources, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. Review after the first accepted volume, after the premise-confirmation record, at source-earned structural boundaries, on any new source, volume or edition, at sequential completion, before specialists and synthesis, and before release. The first accepted reading confirms or retires the premise-dependent record types and the title-cue records' relevance.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, disclosure records, owner flags, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2027-01-02 | INITIAL one-lane five-volume light-novel architecture with optional chapter-bounded tranches; premise and title cues held as hypotheses; age, consent and sensitive-framing gate with owner flags; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, premise-confirmation and disclosure-reconciliation assessments, monographs, relationship, social-world and formal studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

Five volumes make a short run; the [long-series protocol](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) applies only where its phases are proportionate. A local executor with verified Japanese TEXT access that preserves ruby, plus STILL_IMAGE access for illustrations and image-rendered text, owns readings, checkpoints and cumulative state. Fresh grounded synthesis is preferred for major retrospective work from a frozen evidence snapshot, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source horizon, actual inspection state, open debts and owner flags, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, disclosure/social-response, narration/text/illustration and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
