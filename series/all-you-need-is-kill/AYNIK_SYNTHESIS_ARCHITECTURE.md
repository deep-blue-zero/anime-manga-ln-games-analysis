---
title: "All You Need Is Kill — synthesis architecture"
series: all-you-need-is-kill
artifact_id: AYNIK_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: AYNIK-G1
version: "1.2"
status: canonical
authority_scope: "INITIAL two-lane light-novel and manga-adaptation longitudinal architecture and derived-use contract"
source_boundary: "Japanese novel W01 and MG 01-02 mapped for bounded independent readings"
canonical_home: series/all-you-need-is-kill/AYNIK_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: AYNIK_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

AYNIK-G1 is the single project at `series/all-you-need-is-kill/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](AYNIK_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The governing source is the Japanese light novel "All You Need Is Kill", one unnumbered volume, creator metadata 桜坂　洋, publisher metadata 株式会社 集英社. A second lane holds volumes 1–2 of a manga adaptation with the same Latin-script title, creator metadata 桜坂洋, 竹内良輔, 安倍吉俊 and 小畑健, publisher metadata 集英社. The intended corpus explains character development and directed relationships, any repetition of events through death and reset as the text establishes it, memory, foreknowledge and skill carried across iterations, divergence, battle, war and military institutions, narration, focalization and temporal stance, Latin script, loanwords, military terms and typography, Japanese register and, for the manga lane, page form, battle choreography and adaptation choices, without importing the live-action film or any other adaptation, translations or fan reference material.

Canonical authority is INITIAL procedure only. The entrypoint owns run state. No literary finding or character model is claimed here.

## 2. Evidence topology and artifact homes

The [source inventory](AYNIK_SOURCE_INVENTORY.md) owns three witness aliases, witness verification, edition questions and source gaps. The novel lane is the governing evidence for the work. Its single volume is the prospective primary witness after authorized admission; the owner may divide it into chapter-bounded tranches with frozen horizons. The manga lane is a separate adaptation witness with its own horizon; it is subordinate to the novel lane and never overrides it. Whether its two volumes cover the novel's whole span, part of it or added material is unassessed; material with no novel counterpart stays a manga-only account. Apparatus (covers, colour inserts, illustrations, character pages, afterwords, publisher material) stays component-specific. The 2014 live-action film, any other adaptation, translations, serialization, other editions and fan reference material are excluded; a further edition, volume or lane would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](AYNIK_PERSON_RELATIONSHIP_LEDGER.md), [loop, battle and world ledger](AYNIK_LOOP_BATTLE_AND_WORLD_LEDGER.md), [narration, text and page-form ledger](AYNIK_NARRATION_TEXT_AND_PAGE_FORM_LEDGER.md), [claim ledger](AYNIK_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](AYNIK_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity, iteration-tagged state, knowledge and memory, directed-edge, address, expression and qualification schemas. Iteration tags exist because the expected premise puts the same people through the same span of time more than once with unequal memory, so the repeating character's accumulated state, each other person's state within one iteration, and memory accounts of earlier iterations must stay apart. The loop, battle and world ledger exists because deaths, resets, iteration blocks, divergences, foreknowledge and practised skill are expected to drive events; because battles are expected to recur across iterations with changed outcomes; and because the war and its military institutions need their rules recorded as the text establishes them. It keeps rules about repetition as stated apart from rules established. If inspection shows the premise works otherwise, unused record types stay empty and the decision is recorded there. The narration, text and page-form ledger exists because focalization, temporal stance (present iteration, recollection, summary of iterations, anticipation, backstory), stated counts, narrated withholding, Latin script, loanwords, military terms and typography are expected to carry meaning in the prose, and because the manga lane needs page-form records, including how it marks a reset and how it renders battle. None of these ledgers replaces full prose. Every record carries a lane value (LN or MG), a component value (MAIN or APPARATUS) and an iteration field; manga records stay unmerged until their gate passes.

Future `readings/` holds each unit's or tranche's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, iteration-structure and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; single-volume novel lane with optional chapter-bounded tranches, two-volume manga adaptation lane with an unassessed span, apparatus classes, edition questions, excluded film, adaptation, translation and fan material |
| 5.3 Sequential output | Method complete-unit contract; full prose plus every cumulative home; required [current-unit story synopsis](AYNIK_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, loop/battle/world, narration/text/page-form and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; iteration structure and divergence, memory, knowledge and skill asymmetry, directed relationships across iterations, battle and military institutions, narration and text form, earned homes |
| 5.7 Source route | Claim → reading/study anchor → lane/unit/spine member/paragraph (and ruby or illustration) or manga image/panel/balloon |
| 5.8 Revision | Claim ledger; earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Separate publication, disclosure, per-iteration story time, the repeating character's lived order, backstory, knowledge and admission orders; memory accounts; stated counts; knowledge events; per-lane and per-tranche horizons; REVEALED_NOT_NEW; iteration-placement records |
| 5.10 Contradiction | §6; lane, witness, layer, ruby, iteration and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization, iteration placement, adaptation correspondence and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, iteration placement, adaptation correspondence, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; iteration-tagged person states | Named-person interpretation mandatory | initialized |
| Knowledge, memory and discovery | Knowledge-event fields; KNOWLEDGE and MEMORY claims | Who knows, remembers, conceals or misrepresents what, in which iteration, and when | initialized |
| Directed relationships across iterations | Independent iteration-tagged edge events | Relational change and asymmetry mandatory; the repeating character's accumulated edge never fills another person's per-iteration edge | initialized |
| Deaths, resets and repetition rules | Iteration and reset records; LOOP_RULE claims | Rules as stated separated from rules established; what persists across a reset evidenced | initialized |
| Iteration blocks and stated counts | Iteration-block records; ITERATION claims | Summarized iterations and stated counts kept apart from depicted iterations | initialized |
| Memory accounts and disclosure of earlier iterations and backstory | Memory-account records; DISCLOSURE claims | Account kept apart from depicted event; reveals tagged REVEALED_NOT_NEW without hindsight rewriting | initialized |
| Divergence, foreknowledge and practised skill | Divergence and foreknowledge/practice records; DIVERGENCE and SKILL claims | Proposed cause stated with rival; foreknowledge not treated as certain after divergence; competence not read as disposition | initialized |
| Battles and engagements | Battle records per iteration; BATTLE claims | Participants, objective, events and outcome per iteration; change across iterations tied to cause | initialized |
| War, enemy and military institutions | World/institution records; WORLD claims | Text-established rule separated from orders, belief, rumour, custom and account | initialized |
| Iteration placement and chronology | Placement and chronology records in the claim ledger | Accepted records distinguish iterations, blocks and BACKSTORY by textual evidence, not position in the volume; unsupported placements stay OPEN | initialized |
| Narration, focalization, temporal stance and reliability | Narration/text/page-form ledger plus full prose | Focalizer and temporal stance per section; reliability per act; any second narrator a separate layer | initialized |
| Latin script, loanwords, military terms, ruby and typography | Narration/text/page-form ledger | Source forms kept without back-translation; base text and reading kept as separate layers | initialized |
| Address, rank and naming | Address fields in person ledger | Names, readings, ranks, call signs and address terms from text, with changes | initialized |
| Ordinary barracks, training and off-duty life | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register | Source-verified expression samples | Written-expression interpretation, including military registers; no performed voice | initialized |
| Illustrations and apparatus | Illustration records | Paratext corroborates or frames; never overrides prose | initialized |
| Manga page form, battle choreography and adaptation correspondence | Page-form records; ADAPTATION claims; correspondence records | Manga claims about the manga only; accepted correspondence before any comparison; manga-only material labeled | initialized |
| Sensitive framing, death, violence and stated ages | Sensitive-framing records; ETHICS claims | Minimal non-explicit description; ages only as stated; no moral verdict as thesis | initialized |
| Recurring motifs | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Theme | Claims derived from recurring conflict | Derived, not assigned | deferred to recurrence |
| Time-loop and military science-fiction genre context | CONTEXT/EVALUATION claims with external basis | May frame questions; never establishes events, memory or rules | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Film, other adaptation, translation and fan-reference claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent loop and battle reading

For each future authorized reading of a unit or tranche in either lane, the principal verifies the locked witness and the inspection route (Japanese TEXT with ruby preserved plus STILL_IMAGE for any illustrations and image-rendered text in the novel lane; STILL_IMAGE plus Japanese TEXT for the manga lane), reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full unit and works in a separate context before seeing the principal's draft. The default specialist assignment is the unit's most consequential death and reset, divergence, or disclosure about an earlier iteration or about the repetition itself: reconstruct which iterations bear on it and whether each is depicted, summarized or recalled, what differs and the proposed cause with its rival, what the repeating character carries across the reset and what the text establishes about that, who knows or remembers what, how foreknowledge or practised skill was used and whether it held, and whether any rule is text-established or only a character's account, tying each step to exact passages and a named person's decision, knowledge or response. If adequate inspection finds no such event, the specialist records that result with the passages inspected and takes another dimension the unit warrants, such as a directed relationship in each direction across iterations, a battle and its tactical logic, narration and temporal stance, military institutions, ordinary barracks life or Japanese register; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether a memory account or a narrator's summary has been adopted as a set of depicted events, whether a stated count of iterations has been treated as verified, whether one iteration's state of a person has been carried into another without evidence, whether the repeating character's accumulated feelings or knowledge have been attributed to another person, whether foreknowledge has been treated as certain after a divergence or as the analyst's own prediction, whether gained competence has been read as changed disposition (or the reverse), whether a disclosure about an earlier iteration or backstory has been treated as present development or as foreshadowing found by hindsight, whether a character's statement of a rule has been adopted as world fact, whether a ruby gloss or a Latin-script or loanword form has been collapsed or back-translated, whether an illustration has overridden the prose, whether manga material has leaked into novel claims, whether names, terms, events, designs or the ending of the live-action film or another adaptation have entered the reading, whether fan-reference loop counts or terminology have entered it, whether gender, nationality or age has been taken from adaptation casting, whether death and violence are described beyond need, and whether Japanese wording or another person's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, iteration placement, knowledge and memory states, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The unit's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, passages and pages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question; for a relationship that spans iterations, it also needs evidence for each iteration or block kept apart and an account of which side carries memory. An iteration-structure study needs recurring divergence, reset or practice patterns across several iterations with checked counter-instances. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships across iterations, deaths, resets and divergence, memory, foreknowledge and practised skill, battle, war and military institutions, narration and text form, and Japanese expression, with the manga lane's adaptation choices and any manga-only material as bounded separate accounts. The iteration, memory and narration responsibilities are mandatory because repetition, foreknowledge and focalized narration are expected to carry much of the causal and interior evidence; they do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, memory account or narrated summary versus depicted event, thought versus speech, accumulated state versus per-iteration state, foreknowledge versus outcome, competence versus disposition, heightened presentation versus persisting state, ordinary versus battle context, actual development versus new disclosure, and counterexamples. Manga evidence about a person enters character synthesis only as an ADAPTATION claim under an accepted correspondence record.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, iteration, temporal and knowledge state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity, lane and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/AYNIK_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

### Independent novel stage

The owner authorized two independent readings of the same single LN witness. The [common map](AYNIK_SOURCE_INVENTORY.md#tranches) fixes the order for both. Use one pinned setup revision and identical private mechanical receipts. Each campaign verifies its own model, effort, spending controls, separate contexts and Japanese text and image capabilities before admission. A failed prerequisite holds that campaign. A material source or framework defect holds both for a common correction without sharing literary claims.

The shared entrypoint records the next unit awaiting **canonical** acceptance. Each isolated worktree keeps its own progress under `independent/<RUN_ID>/` in a run manifest, source projection, four typed ledgers, readings and checkpoints. Use run-qualified IDs and `draft_noncurrent` authority with empty supersession lists and the current-authority veto. No campaign advances the other or edits shared state. For each tranche the principal applies the complete-unit contract, the specialist reads the full release independently and the separate reviewer checks primary evidence, including a diagnostic comparison and evidence outside the initial claims. Record the dispositions and coverage in the transaction. Commit the synchronized exit before releasing the next tranche.

Review after LN-T01, at first accepted placement, at chapter exits (T04, T07, T10, T14), on other structural discoveries and at T15. Preserve the T14 narrative exit before opening held material. At T15 reconcile disclosure, iteration placement, people and directed edges within the run; audit the whole package, record an interpretive overview and obtain fresh independent closing review. Preserve disputed alternatives and freeze each evidence set separately. Neither runner consults the other branch or its output. Only a separately authorized reconciliation session may compare both frozen heads, verify them against the source and advance canonical findings. The correspondence gate and canonical MG admission remain deferred, as do definitive studies, integration, modeling and release.

### Independent manga stage

The full project sequence lets the owner authorize manga volumes before the novel is complete, under quarantine and at their own horizon. The owner gave one such authorization on 2026-12-21, for the manga alone. This stage uses the [manga map](AYNIK_SOURCE_INVENTORY.md#manga-map-aynik-mg-map-1) and the [standing configuration](#independent-loop-and-battle-reading) in the manga lane. An open stage is a precondition and never by itself an authorization to read: each campaign needs a bounded owner instruction.

A manga campaign keeps its progress and outputs in its own `independent/<RUN_ID>/` namespace, with run-qualified IDs, `draft_noncurrent` authority, empty supersession lists and the current-authority veto. It uses only the two bound manga witnesses. It does not open the novel, a novel campaign's output or another manga campaign's output while reading, and it discloses any earlier exposure to them. It advances no field of the shared entrypoint and edits no shared ledger.

Published manga outputs follow the layout set by the first published campaign. `HANDOFF.md`, `RUN_MANIFEST.md` and the campaign's `AYNIK_`-prefixed ledgers sit at the namespace root. Readings go in `readings/` as `AYNIK_MG_Tnn_DEEP_READING.md`, reviews in `audits/` and checkpoints in `checkpoints/`. A run frozen under a different layout keeps its frozen source unchanged and records the path mapping in its published handoff.

Quarantine runs in both directions. Participants in a novel campaign do not open manga pages or manga outputs before their own narrative freeze. No manga finding supplies, corrects or settles anything in the novel lane, and no novel finding does so for the manga. Review after MG-T01, at the volume exits MG-T04 and MG-T08, and on any structural discovery. Obtain a closing review from readers in fresh contexts and freeze the campaign's evidence set. Canonical MG acceptance waits for the novel source completion audit, and any comparison waits for the adaptation-correspondence gate. Each needs separate owner authorization.

`AYNIK-MG-OPUS56-HIGH` finished before this stage was recorded. It is an already completed, independently frozen, noncurrent generation, not a run to be admitted here. The entrypoint's active novel run must not be used to pass its readings, although the structured fields alone would not prevent it. Its route to `main` is an exact owner-merged binding under the [initiation policy](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), §3.9.5. That binding currently requires the identity of a comparison commit, and this run made no comparison. The owner must settle that before a binding is proposed; no value may be invented to fill the field.

### Full project sequence

Check lane, component, witness and render basis before interpreting a discrepancy. Then verify iteration, source layer (narration, speech, thought, recollection, summary, stated count, rule statement, report or document, illustration, caption), ruby layer, wording, attribution, story time, disclosure order and frame. Distinguish narrated withholding, a summarized iteration block, a later disclosure about an earlier iteration or backstory, a mistaken or partial memory account, a genuine divergence between iterations, a character's misstatement or deception, a second narrator's differing account, adaptation divergence and genuine inconsistency. Never "correct" novel analysis from the manga, from the film or another adaptation, or from fan reference material.

Production order: source binding, chapter map and authorized OPEN run → the novel, read as one unit or in owner-authorized chapter-bounded tranches, with synchronized person, loop/battle/world, narration/text/page-form and claim state → semantic checkpoint after the first tranche (or at the end of a single-unit reading), including the first iteration-placement records → semantic checkpoint at novel completion → novel source completion audit → manga volumes 01–02 read at their own horizon, with a semantic checkpoint after manga volume 01 and at completion of volume 02 → adaptation-correspondence assessment, including identification of any manga material with no novel counterpart → longitudinal reconciliation, including a disclosure audit that rereads earlier knowledge, memory and relationship states at their own horizons and an iteration-chronology reconciliation → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze. The owner may authorize manga volumes earlier; they are then read under quarantine at their own horizon and the correspondence gate still precedes any merged claim.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, chapter map, adequate text, ruby and image route (or page and Japanese route for the manga), owner scope and OPEN state |
| Unit completion | Full causal, iteration and counterreading prose, coverage with chapter map and focalizer and temporal-stance table, required updates and exit freeze |
| Sequential completion | Actual authorized coverage per lane; one supplied novel volume and two manga volumes are not by themselves a completeness claim |
| Iteration placement | Record story time and presentation (depicted event, narrated summary, stated count or memory account) separately. Accept an iteration, iteration block or BACKSTORY placement only on evidence from the unit's own text. Leave unsupported placements OPEN. Only events with an accepted iteration or block placement may enter iteration-tagged states; BACKSTORY and OPEN placements cannot |
| Adaptation correspondence | Accepted record mapping manga chapters to novel passages from both sources' own text, and marking manga chapters with no novel counterpart, before any comparison; the manga lane never supplies, corrects or overrides novel-lane evidence |
| Disclosure reconciliation | Knowledge and memory events, disclosures about earlier iterations and backstory, REVEALED_NOT_NEW tags and earlier claims checked against later disclosures without hindsight rewriting |
| Longitudinal reconciliation | Person, knowledge, memory, edges, repetition rules, divergences, battles, world state, address, expression and form patterns and claims align to one horizon per lane and per iteration |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person, relationship, iteration and formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded |
| Final validation | Witness, causal/counterreading, film and other adaptation contamination, fan-reference and translation contamination, cross-lane leakage, memory-account and summary adoption, explicitness, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: lane, component, iteration or block, unit/tranche/witness/scene horizon, story time, situation and stakes, interlocutor, speech, behavior, narrated interiority, focalizer and temporal stance, report, recollection, observer role and inference, knowledge and memory state, foreknowledge and practised skill held, locator, reading and claim route, Japanese status, counterevidence and limits. Narrated thought, recollection and stylized rendering are observation channels, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps. Manga states are modeled separately until their gate passes. A person who does not carry memory across a reset is modeled from that iteration's evidence, linked to other iterations by identity but not by accumulated state; the repeating character is modeled with an explicit accumulated history whose contents are only what the text shows that person to remember or to have learned.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, lane, source and temporal boundary, exclusions and version. Separate disposition, developmental state, practised competence and temporary condition, with change-cause tags including REVEALED_NOT_NEW, RESET and DIVERGENCE.

Rules use trigger + perceived stakes + current state + knowledge, memory and skill → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. For a person acting on foreknowledge, the model represents what that person remembers and believes will recur at that horizon, not what the analyst knows happened. Appraisal leads to objective, speech act, relationship filter, address term, Japanese register and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Adaptation knowledge, including the film, fan analysis and genre stereotypes cannot supply missing psychology, memory or skill. Models do not generate sexual content or graphic violence, and sensitive framing enters a model only as a bounded, non-explicit state or response family.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release; a divergence, a disclosure about an earlier iteration, or a later tranche withheld from the model author is a natural diagnostic opportunity. Material already seen, or known from the film, another adaptation or fan sources, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes, alternative iterations and predictions remain synthetic outputs, never source observations or world rules. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. Review after the first accepted tranche or unit in each lane, after the first accepted iteration-placement record, at source-earned structural boundaries, on any new source, volume or edition, at novel-lane completion, after the adaptation-correspondence decision, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, iteration, reset, battle and memory-account records, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL single-volume light-novel architecture with optional chapter-bounded tranches and a two-volume manga-adaptation lane; live-action film and other adaptations excluded; no narrative claims |
| 1.1 | 2026-12-21 | Bounded independent novel stage, common map and separate progress records; preserved full-project gates |
| 1.2 | 2026-12-22 | Bounded independent manga stage under quarantine, with a manga map; novel stage, correspondence gate and canonical sequence unchanged |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, iteration-placement and adaptation-correspondence assessments, monographs, relationship, iteration-structure and formal studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

One novel volume and two manga volumes make a short run; the [long-series protocol](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) applies only where its phases are proportionate. A local executor with verified Japanese TEXT access that preserves ruby, plus STILL_IMAGE access for any illustrations and image-rendered text and for the manga lane, owns readings, checkpoints and cumulative state. Fresh grounded synthesis is preferred for major retrospective work from a frozen evidence snapshot, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, lane, component, iteration and source horizon, actual inspection state, open debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, loop/battle/world, narration/text/page-form and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
