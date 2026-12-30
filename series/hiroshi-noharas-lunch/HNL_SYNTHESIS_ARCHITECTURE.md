---
title: "Style of Hiroshi Nohara's Lunch — synthesis architecture"
series: hiroshi-noharas-lunch
artifact_id: HNL_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: HNL-G1
version: "1.7"
status: canonical
authority_scope: "One-lane episodic food-manga longitudinal architecture and derived-use contract, amended after the first-volume review and the semantic checkpoints after V05, V10 and V15"
source_boundary: "HNL-JP-V01-W01 through HNL-JP-V15-W01; admission state is owned by the entrypoint"
canonical_home: series/hiroshi-noharas-lunch/HNL_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: EVOLVING
governing_method: HNL_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

HNL-G1 is the single project at `series/hiroshi-noharas-lunch/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](HNL_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is the Japanese collected edition of 野原ひろし 昼メシの流儀 volumes 1–15; the entrypoint states which are admitted. The intended corpus explains character and choice, ordinary working life, directed relationships, any stated code of eating out against actual conduct, Japanese expression and monologue, depicted food and venues, and episodic page form, without importing the parent work クレヨンしんちゃん, its adaptations, any adaptation of this work, or outside information about real restaurants and foods.

Canonical authority is procedural only. Run authorization and review state are recorded at the entrypoint; this document makes no literary finding.

## 2. Evidence topology and artifact homes

The [source inventory](HNL_SOURCE_INVENTORY.md) owns fifteen witness aliases in one lane, witness verification and source gaps. Volumes are prospective primary witnesses after authorized admission. Apparatus (covers, colour inserts, tables of contents, character introductions, printed menus or maps, author's notes, afterwords, bonus pages, previews) stays component-specific. The parent work, its anime and films, other spin-offs, any adaptation of this work, translations, serialization and outside restaurant information are excluded.

The parent work is a boundary, not a second lane. This repository holds no クレヨンしんちゃん root; one created later would be related context only. People who act in the supplied chapters are recorded as people of this work, whatever else is known about their names. An INTERTEXT claim is reserved for a reference that the pages themselves mark, such as a printed title, a credit or a visible quotation, and it never imports the parent work's facts beyond the page. A comparison with the parent work would need a new witness lane, an owner-defined comparison scope and the parent-work boundary gate below.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](HNL_PERSON_RELATIONSHIP_LEDGER.md), [meal, venue and page-form ledger](HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER.md), [claim ledger](HNL_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](HNL_BOOTSTRAP_REVIEW.md) and routing descriptor. The person ledger holds typed identity, state, knowledge, directed-edge, expression and qualification schemas. The meal/venue/page-form ledger exists because every V01 chapter carries a choice, a venue, a dish, assertions about taste and food-centred page devices. Its centre is one meal row and one comparison row per chapter; principles, venues, forms and patterns have separate rows only where they reach beyond a single meal. Neither ledger replaces full prose. From V02 onward each volume's records form their own block. Each ledger is held in files of five volumes. A new file opens in the transaction of the semantic checkpoint before its first volume and begins with the schemas and the state in force; the earlier file then closes, and a later correction to one of its rows is entered in the new file under the row's ID. Cumulative tables name chapters, so that they can be cut at the end of any volume.

`readings/` holds each volume's full argument. `checkpoints/` holds each volume's transaction record and the V05, V10 and V15 semantic checkpoints; `studies/` holds earned character, relationship and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, apparatus classes, parent-work boundary, excluded adaptations, translations and outside restaurant data |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](HNL_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, meal/venue/page-form and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; character and working-life, code-of-conduct, food/venue and page-form duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → volume/chapter/image/panel |
| 5.8 Revision | Claim ledger; earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Person ledger, prospective method and volume horizons; parent-work facts never fill knowledge or chronology |
| 5.10 Contradiction | §6; witness, layer and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, first-volume review, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation of choices, constraints and change mandatory | initialized |
| Habits, preferences and circumstances | Person states of these types, with the person who reports them | Portrait and reconstruction need stable tastes, restraints, work and means apart from single choices | initialized at first-volume review |
| Knowledge and chronology | Knowledge-event fields | Separate development from reader disclosure; no parent-work fill | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory, including workplace hierarchy | initialized |
| Ordinary working life, time and money | Contextual samples; circumstances in person states; price and time in the chapter comparison | Baseline and counterexample coverage of the working day around each meal | initialized; separate price/time records retired at first-volume review |
| Stated code versus conduct | Stated-principle records for statements that reach beyond one meal; decisions about one meal in its meal row; full prose; register of occasions in which the opposite conduct was possible | Demonstrated, bent and broken principles tested across chapters that offer an occasion | initialized; narrowed at first-volume review |
| Meal episodes and choice process | Meal rows and chapter comparison plus full prose | Account of how choices are made and what follows, with every chapter counted, including those that show nothing | initialized; comparison added at first-volume review |
| Depicted food and taste assertions | Meal rows, with what is shown and what is asserted kept apart | Page-based account; no certification of real taste or value | initialized; the two record types joined at first-volume review; separate depicted-food record retired at the semantic checkpoint after V05 |
| Venues and real-world references | Meal rows with page-presented reference status; venue records for places seen or cited in a second chapter or belonging to a memory; a promised return is a question | Page-based account; no outside verification, review or recommendation | initialized; narrowed at first-volume review |
| Japanese speech, monologue and register | Source-verified expression samples | Written-expression interpretation; monologue tested against conduct; no performed voice | initialized |
| Episode structure and page form | Page-form and lettering records plus full prose | Edition-qualified formal account mandatory | initialized |
| Running gags and motifs | Cumulative pattern table with rule, chapters, counterexamples and doubtful chapters | Patterns justified, not assumed | initialized at V01 |
| Eating, alcohol, health, money, gender norms and workplace ethics | Material CONTEXT/ETHICS claims | Specialist only if independent recurring work emerges; no advice or diagnosis | no specialist; standards framed by gender were followed under HNL-Q0013, which is closed, and receive one paragraph in the integrated synthesis |
| Parent-work intertext | Claim ledger INTERTEXT claims | Account of references that the pages mark; comparison only under a new lane | deferred to the first marked reference in a chapter |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY; three drafts tested, none better than a routine expectation |
| Parent work, adaptations, translations, outside restaurant data | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent meal and page reading

For each future authorized reading of a volume, the principal verifies the locked witness and the Japanese page-inspection route, reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full page context and works in a separate context before seeing the principal's draft. The specialist's dimension is chosen for each volume from the live questions and from what earlier specialists have not covered, and the transaction records the reason. Five dimensions rotate: stated principles against conduct, the most consequential meal sequence, a directed relationship, the working day, and Japanese expression. Each has had at least one independent reading by the V05 checkpoint. For a meal sequence, compare how the choice, the arrival of the dish, the monologue and the reaction panels produce their effect against the volume's routine rendering, and tie the proposed effect and its strongest rival to exact pages and a named person's choice or response.

V01 took the meal sequence. V02 takes stated principles against conduct. Its specialist codes the chapter comparison for every chapter from the pages where the shop and dish are settled, where the plan is disturbed and where the chapter closes, before seeing the principal's account, because the governing thesis rests on that order.

The first rotation ended with V05. The second is planned as follows: V06 stated principles against conduct; V07 the meal sequence together with page form; V08 directed relationships; V09 Japanese expression, including the voice of captions; V10 the working day with money, rank and home. Each transaction records the reason for its choice, and the order may change only on evidence from closed volumes. Each specialist also answers, for every chapter, one question that can be answered with no, before seeing any claim or count. The semantic checkpoint after V10 compares these answers with the principal's.

The third rotation is planned as follows: V11 stated principles against conduct; V12 page form, with the last page held back until the outcome is coded; V13 directed relationships with those who serve, invite or share; V14 the meal sequence and its purpose; V15 Japanese expression at table and at home. Page form takes the place of the working day, which V10 has examined. The questions, the reasons and the division of work among principal, specialist and reviewer are in [section 8.5 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#85-the-volume-transaction-from-v11).

A separate critical reviewer reopens the specialist's decisive pages and a diagnostic comparison. The reviewer tests whether comic exaggeration is being read as literal state or as proof of the food's quality, whether a taste or value claim exceeds what the page shows, whether memory of the parent work or an adaptation has entered the reading, whether outside knowledge of a real restaurant, product or dish has entered it, and whether Japanese wording, the monologue's reliability or another character's conduct limits the inference. Beyond the specialist's material, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. The independent participants together open at least half of every chapter's pages at full size, unless the checkpoint gives a reason. A claim rebuilt to answer a BLOCKING challenge returns to an independent context, which tests the new wording on the pages before acceptance. The reviewer judges the falsifiers of the claims in force. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's checkpoint, `checkpoints/HNL_VNN_CHECKPOINT.md`, is the transaction record and contains the exact ledger-update manifest; the pre-exposure freeze is `checkpoints/HNL_VNN_ENTERING_STATE.md`. From V07 it may link to the tables of people, bonds, questions, principles and patterns at the last semantic checkpoint and list only the changes since then; the claims under test stand in it in full wording, and whatever it does not list as changed is frozen as in the linked table. The entering state of V15 prints these tables in full. The checkpoint lists participants, assignments, the actual separation of their contexts, access and horizon, pages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once. Each BLOCKING or MATERIAL challenge and each material specialist finding has its own row; MINOR corrections are grouped by chapter, and simple agreement needs no row. Simple agreement is a finding that only confirms what the principal had already recorded; such findings are named together by number and chapter. A finding that supplied a fact, a locator, a counterexample, a correction or a rival keeps its own row. An obligation that passes to a later volume is entered as a question in the claim ledger. Numbers local to a checkpoint carry the volume when cited elsewhere, as in `V01/C-01`.

**Successive sessions within one role.** Page images accumulate in an execution context and cannot be released, so each context opens at most about sixteen page images, crops and overview sheets included. A V01 chapter fits one session. The principal therefore reads a volume over successive sessions, in disclosure order, each covering a contiguous range that together include every image occurrence. Each session writes its page record and its close reading of the chapters it inspected to durable notes, and the next session receives those notes. A final principal session reopens decisive pages, reconciles the independent findings and completes the reading. Specialist and reviewer work may likewise span sessions, but no session serves two roles, and no specialist or first-stage reviewer session receives principal notes. The checkpoint records the page range of every session. This bounds images per context; it does not reduce required inspection.

**Mapping and spoiler control.** Before the first chapter session, a mapping session in the principal role opens the front matter through the first story page and passes on the image range of each chapter, not the chapter titles. After the exit freeze a separate session opens the end matter. A volume may print a preview of the next, so that session takes no part in reading the next volume. Overview sheets prepared for the specialist or the reviewer cover story pages only.

A reduced configuration is not pre-approved for any unit type, including chapters that appear routine. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. The title character is the evident subject on the title's evidence alone; that is a reason to assess that character first, not a qualification. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. The stated code may earn its own study if principles recur and conduct tests them across volumes. A small case may remain a bounded section. The semantic checkpoint after V10 names one relationship study, Hiroshi and Kawaguchi (`studies/HNL_HIROSHI_KAWAGUCHI_RELATIONSHIP_STUDY.md`), to be written after V15. Its question, restated by the semantic checkpoint after V15, is what each of the two keeps back from the other and whether it matters later. The [semantic checkpoint after V15](checkpoints/HNL_SEMANTIC_CHECKPOINT_V15.md#12-role-gaps-and-readiness-of-the-later-products) adds one analysis of Japanese expression and page form (`studies/HNL_JAPANESE_EXPRESSION_AND_PAGE_FORM_ANALYSIS.md`) and gives the question, the decisive chapters, the rival and the limits of every later product. The stated code earns no study of its own, because V11 to V15 brought no independently coded return of a stated rule; it is a chapter of the portrait of Hiroshi. Working life, the choice of lunch and the venues are sections of the integrated synthesis. A venue study is not planned.

The mature corpus must account for character and choice, directed relationships, ordinary working life, any stated code against conduct, Japanese expression and monologue, depicted food and venues, and episodic page form. The food, venue and page-form responsibilities are mandatory because the supplied comic is the only evidence of the meals; they do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains monologue versus conduct, comic presentation versus persisting state, stated principle versus practice, meal versus working context, actual development versus new disclosure, and counterexamples. Nothing known about a character from the parent work enters synthesis unless the supplied pages establish it.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity, source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/HNL_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness, edition and render basis before interpreting a discrepancy. Then verify source layer (speech, thought, monologue caption, narration, menu or sign text), wording, attribution, chronology and frame. Distinguish comic exaggeration, different context, reader disclosure, self-presentation in monologue, a stated principle bent by circumstance, and genuine inconsistency. Never "correct" manga analysis from the parent work, an adaptation, or outside knowledge of a restaurant, product or dish.

Production order: source binding and authorized OPEN run → volume 01 reading with synchronized person, meal/venue/page-form and claim state → first-volume architecture review (done) → ordered readings of volumes 02–15, with the volume 07 image-count check before volume 07 is admitted → semantic checkpoints after volumes 05 and 10 and at the end of the supplied volumes, those after volumes 05 and 10 each opening the ledger files of the next five volumes → source completion audit → longitudinal reconciliation, including a code-of-conduct audit that rereads stated principles against all checked conduct at their own horizons → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate image/Japanese route, owner scope and OPEN state |
| Unit completion | Full causal and counterreading prose, page coverage, required updates and exit freeze |
| First-volume architecture review | Episodic format, chapter grammar, monologue weight and the lunch premise checked against volume 01; stated-principle, venue and price/time homes confirmed, narrowed or retired with a recorded reason. PASSED WITH AMENDMENTS, 2026-12-28 ([review](audits/HNL_V01_ARCHITECTURE_REVIEW.md)) |
| Semantic checkpoints after V05, V10 and V15 | An independent context recomputes claims, confidence and pattern counts over all volumes read, checks specialist rotation, assesses recurring people for qualification, judges ledger size and repeats the policy's review questions; recorded as `checkpoints/HNL_SEMANTIC_CHECKPOINT_VNN.md`. V05: PASSED WITH AMENDMENTS, 2026-12-28 ([record](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md)). V10: PASSED WITH AMENDMENTS, 2026-12-29 ([record](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md)). V15: PASSED WITH AMENDMENTS, 2026-12-30 ([record](checkpoints/HNL_SEMANTIC_CHECKPOINT_V15.md)) |
| Sequential completion | Actual authorized coverage; volume 15 as the latest supplied volume is not a series-completion claim |
| Parent-work boundary | No parent-work fact in any accepted record; intertext limited to what the pages show; any comparison only under an admitted parent-work lane and owner-defined scope |
| Code-of-conduct reconciliation | Stated principles reread against all checked conduct and exceptions at their own horizons; patterns supported, contested or abandoned explicitly; written as a chapter of the portrait of Hiroshi on what returns when rules do not, since V11 to V15 added no independently coded return ([decision](checkpoints/HNL_SEMANTIC_CHECKPOINT_V15.md#6-principles-against-conduct)) |
| Longitudinal reconciliation | Person, knowledge, edges, expression, meal/venue/page-form patterns and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; working-life context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/code/formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded |
| Final validation | Witness, causal/counterreading, parent-work and outside-restaurant contamination, edition, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY: three noncurrent drafts exist and have been [tested](reconstruction/HNL_HIROSHI_VALIDATION.md), and none of them predicts better than a routine expectation. The evidence that was withheld for the test is used up. A new version needs a volume that its author has not seen.

Capture per subject and state: volume/witness/chapter horizon, situation and stakes (including time, money and company), interlocutor, speech, behavior, monologue, report, observer role and inference, locator, reading and claim route, Japanese status, counterevidence and limits. Comic rendering is an observation channel, not direct mind access, and monologue is self-presentation to be tested against conduct. Ordinary working contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + current state → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Stated principles enter a model only as tested patterns with their exceptions. Appraisal leads to objective, speech act, relationship filter, Japanese register and wording. No acoustic voice is modeled; an anime voice performance is excluded.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. The parent work and any adaptation cannot supply missing psychology, history or relationships.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Withheld are V15 as a whole and, as single scenes, chapters 56, 78, 81 and, chosen when V14 closed, 122. The author of a model works in a context that has never seen V15, anything written after the commit that closes V14, or the preview in the end matter of V14, and receives the evidence as [section 8.6 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#86-what-is-withheld-for-the-tests-of-a-model) lays down. Portraits, studies and synthesis are written from all volumes and are closed to that author. Freeze predictions before test release. Material already seen, or known from the parent work or an adaptation, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

EVOLVING since the first-volume architecture review. The semantic checkpoint after V15 has reviewed it. Review next at source-earned structural boundaries, on any new source or edition, at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL one-lane episodic food-manga architecture; parent work, adaptations and outside restaurant data excluded; no narrative claims |
| 1.1 | 2026-12-28 | Receiver foundation review accepted the design; owner run opened; admission state routed to the entrypoint; unit transaction records homed in `checkpoints/`; successive sessions within one role defined |
| 1.2 | 2026-12-28 | First-volume review passed with amendments; lifecycle EVOLVING. Principle, venue and depicted-food homes narrowed; price/time, taste-assertion and lettering records retired as separate types; chapter comparison and habit, preference and circumstance states added; specialist dimensions rotate; review coverage, rebuilt claims, mapping, spoilers and checkpoint length regulated. Method and the three ledgers move to 1.2 with it; V01 records stay as written |
| 1.3 | 2026-12-28 | Semantic checkpoint after V05 passed. Ledgers held in files of five volumes; depicted-food record and three comparison columns retired; comparison fields for named aims, beliefs about people and words to other people; second specialist rotation with one coding question; no routine forecasts; entering state may link to the tables at the end of V05. Method moves to 1.3 with it |
| 1.4 | 2026-12-29 | Semantic checkpoint after V10 passed. Third specialist rotation; one first-stage question for the reviewer; no forecasts; volume blocks last in the ledgers for V11 to V15; V15 and three chapters withheld from the author of a model; one relationship study and one bounded code-of-conduct study named, venue study dropped. Method moves to 1.4 with it |
| 1.5 | 2026-12-30 | V14 closed. Chapter 122 added to the scenes withheld from the author of a model, by the rule of section 8.6 of the semantic checkpoint after V10; no other rule changes, and the method stays at 1.4 |
| 1.6 | 2026-12-30 | Semantic checkpoint after V15 passed. Study of the code of conduct replaced by a chapter of the portrait of Hiroshi; one analysis of Japanese expression and page form named; question of the study of Hiroshi and Kawaguchi restated; readiness of every later product recorded; ledgers closed except for corrections, qualification records and errata. The method stays at 1.4 |
| 1.7 | 2026-12-30 | Reconstruction drafts tested on V15 and the four withheld chapters; none better than a routine expectation, so that the state remains NOT_READY and the withheld evidence is used up. `readings/` no longer described as future. No rule changes |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, monographs, relationship and formal studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified STILL_IMAGE and Japanese TEXT access owns readings and cumulative state. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source horizon, actual inspection state, open debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, meal/venue/page-form and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
