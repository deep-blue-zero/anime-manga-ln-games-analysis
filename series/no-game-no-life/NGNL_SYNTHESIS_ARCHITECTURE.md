---
title: "No Game No Life — synthesis architecture"
series: no-game-no-life
artifact_id: NGNL_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: NGNL-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL two-lane light-novel and manga-adaptation longitudinal architecture and derived-use contract"
source_boundary: "Japanese novel volumes 01-13, the Practical War Game side story and manga volume 02 metadata verified; no narrative admission or inspection"
canonical_home: series/no-game-no-life/NGNL_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: NGNL_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

NGNL-G1 is the single project at `series/no-game-no-life/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](NGNL_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The governing source is the Japanese light novel ノーゲーム・ノーライフ, numbered volumes 1–13, creator metadata 榎宮　祐, with the side story ノーゲーム・ノーライフ　プラクティカルウォーゲーム as a separately placed strand of the novel lane. A second lane holds volume 2 of a manga adaptation, creator metadata 柊ましろ＆榎宮祐. None has been inspected. The intended corpus explains character development, the sibling pair and other directed relationships, sides and alliances, games, wagers and rules as the prose establishes them, deception and strategic disclosure, world rules and institutions, narration and focalization, ruby, typography and invented terms, Japanese register and, for the manga lane, page form and adaptation choices, without importing the anime or film adaptations.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](NGNL_SOURCE_INVENTORY.md) owns fifteen witness aliases, witness verification, edition questions and source gaps. The novel lane is the governing evidence for the work. Its numbered volumes 01–13 are prospective primary witnesses after authorized admission. The side story is a novel-lane strand with its own horizon, an unverified form and an unassessed placement. The manga lane is a separate adaptation witness with its own horizon; it is subordinate to the novel lane and never overrides it. Apparatus (covers, colour inserts, illustrations, maps, character pages, afterwords, digital bonus material, publisher material) stays component-specific. The anime, the film, their performances, translations, serialization, other spin-offs and fan reference material are excluded; a further edition or lane would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](NGNL_PERSON_RELATIONSHIP_LEDGER.md), [game and world-rule ledger](NGNL_GAME_AND_WORLD_RULE_LEDGER.md), [narration, text and page-form ledger](NGNL_NARRATION_TEXT_AND_PAGE_FORM_LEDGER.md), [claim ledger](NGNL_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](NGNL_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity, state, knowledge, directed-edge, side/alliance, address, expression and qualification schemas. Side and alliance records exist because a jointly acting pair and shifting sides are expected to recur and are not reducible to one-way edges. The game and world-rule ledger exists because the titles and general knowledge both point to games under binding rules as the recurring engine of events; it keeps rules as stated apart from rules established, records moves in event order and in disclosure order, and holds world rules, kinds of beings and polities with their sources. If inspection shows that games are not recurrent, its game records stay empty and the ledger continues as a world-rule ledger. The narration, text and page-form ledger exists because focalization, narrated withholding, ruby glosses and typography are expected to carry meaning in the prose, and because the manga lane needs page-form records. None of these ledgers replaces full prose. Every record carries a lane value (LN, LN-PWG or MG); side-story and manga records stay unmerged until their gates pass.

Future `readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, game and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; novel lane with side-story strand, manga adaptation lane, apparatus classes, edition questions, excluded anime/film/translation/fan material |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](NGNL_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, game/world-rule, narration/text/page-form and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; games and strategy, knowledge and deception, sibling pair and sides, narration and text form, world rules, earned homes |
| 5.7 Source route | Claim → reading/study anchor → lane/volume/spine member/paragraph (and ruby or illustration) or manga image/panel/balloon |
| 5.8 Revision | Claim ledger; earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Separate publication, disclosure, story-time, knowledge and admission orders; knowledge events; per-lane horizons; REVEALED_NOT_NEW; placement records for other-time volumes and the side story |
| 5.10 Contradiction | §6; lane, witness, layer, ruby and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization, placement, adaptation correspondence and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, placement, adaptation correspondence, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Knowledge, deception and discovery | Knowledge-event fields; KNOWLEDGE claims | Who knows, conceals or misrepresents what, and when | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory | initialized |
| Sibling pair, sides and alliances | Side/alliance records; SIDE claims | Joint action and each member's own contribution kept apart; allegiance changes evidenced | initialized |
| Games, rules, stakes and adjudication | Game ledger; GAME and RULE claims | Rules as stated separated from rules established; outcome and consequence evidenced | initialized |
| Strategic disclosure and narrated withholding | Strategy-disclosure records; DISCLOSURE claims | Event order and disclosure order kept apart; reveals tagged REVEALED_NOT_NEW without hindsight rewriting | initialized |
| World rules, kinds of beings and polities | World-rule records; WORLD claims | Text-established rule separated from belief, custom and account | initialized |
| Story chronology and placement | Placement and chronology records in the claim ledger | Other-time volumes and the side story placed by accepted records, not by volume number | initialized |
| Narration, focalization and reliability | Narration/text/page-form ledger plus full prose | Focalizer per section; reliability per act | initialized |
| Ruby, glosses, typography and invented terms | Narration/text/page-form ledger | Base text and reading kept as separate layers; meaning-bearing glosses recorded | initialized |
| Address and naming | Address fields in person ledger | Names, readings, titles, shared or assumed names and address terms from text | initialized |
| Ordinary, low-stakes life | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register | Source-verified expression samples | Written-expression interpretation; no performed voice | initialized |
| Illustrations and apparatus | Illustration records | Paratext corroborates or frames; never overrides prose | initialized |
| Manga page form and adaptation correspondence | Page-form records; ADAPTATION claims; correspondence records | Manga claims about the manga only; accepted correspondence before any comparison | initialized |
| Sensitive framing and stated ages | Sensitive-framing records; ETHICS claims | Minimal non-explicit description; ages only as stated; no moral verdict as thesis | initialized |
| Recurring motifs and game vocabulary | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Theme | Claims derived from recurring conflict | Derived, not assigned | deferred to recurrence |
| Game-theoretic, mathematical or historical context | CONTEXT/EVALUATION claims with external basis | May frame questions; never establishes events or knowledge | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Anime, film, translation and fan-reference claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent game and narration reading

For each future authorized reading of a volume in either lane, the principal verifies the locked witness and the inspection route (Japanese TEXT with ruby preserved plus STILL_IMAGE for the novel lane; STILL_IMAGE plus Japanese TEXT for the manga lane), reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full unit and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential game or contest: reconstruct its terms and rules as stated and by whom, the stakes and binding, each side's information, the moves in event order and in the order the narration discloses them, the outcome and its adjudication, and test whether the narrated solution follows from what the text had established before the reveal, tying each step to exact passages and a named person's decision, knowledge or response. If adequate inspection finds no consequential game, the specialist records that result with the passages inspected and takes another dimension the volume warrants, such as narration and focalization, a meaning-bearing gloss pattern, directed relationships within the sibling pair or a side, world-rule disclosure, ordinary conduct or Japanese register; the transaction records the reason.

A separate critical reviewer reopens the marked game or sequence and a diagnostic comparison. The reviewer tests whether a character's statement of a rule has been adopted as world fact, whether a reveal has been treated as present-time development or as foreshadowing found by hindsight, whether the analyst's own game judgment has been presented as the text's verdict, whether a ruby gloss has been collapsed to one layer, whether an illustration has overridden the prose, whether anime, film or fan-reference terminology, rule summaries or outcomes have entered the reading, whether manga or side-story material has leaked into numbered-volume claims, whether a jointly acting pair has been merged where the text distinguishes its members (or split where it does not), whether sensitive framing is described beyond need, and whether Japanese wording or another person's conduct limits the inference. Beyond that game, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge states, story-time placement, character and side states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, passages and pages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A jointly acting pair or a side may earn its own study when pair-level or side-level dynamics recur independently of the individual edges. A game study needs recurring strategic patterns across several games with checked counter-instances. A small case may remain a bounded section.

The mature corpus must account for character and causality, the sibling pair and other directed relationships, sides and alliances, games and strategic disclosure, world rules, narration and text form, and Japanese expression, with the manga lane's adaptation choices as a bounded separate account. The game, disclosure and narration responsibilities are mandatory because contests, withheld plans and focalized narration are expected to carry much of the causal and interior evidence; they do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report and boast versus conduct, a winner's account versus the text's evidence, thought versus speech, joint identity versus individual contribution, heightened or comic presentation versus persisting state, ordinary versus contest context, actual development versus new disclosure, present-time people versus people of another story time, and counterexamples. Manga evidence about a person enters character synthesis only as an ADAPTATION claim under an accepted correspondence record; side-story evidence enters only under an accepted placement record.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal and knowledge state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity, lane and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/NGNL_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check lane, strand, witness and render basis before interpreting a discrepancy. Then verify source layer (narration, speech, thought, rule statement, document, illustration, caption), ruby layer, wording, attribution, story time, disclosure order and frame. Distinguish narrated withholding, a later reveal, a character's misstatement or deception, a different story time, comic exaggeration, side-story divergence, adaptation divergence and genuine inconsistency. Never "correct" novel analysis from the manga, from remembered anime or film content, or from fan reference material.

Production order: source binding and authorized OPEN run → ordered novel volumes 01–13 with synchronized person, game/world-rule, narration/text/page-form and claim state → semantic checkpoints after volume 01, after volume 05, after volume 06 with its story-time placement record, after volume 10 and at completion of the numbered sequence → numbered-sequence source completion audit → side-story component classification and reading at its own horizon → side-story placement assessment → manga volume 02 reading at its own horizon → adaptation-correspondence assessment → longitudinal reconciliation, including a disclosure audit that rereads earlier knowledge, game and rule states at their own horizons and a chronology reconciliation → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze. The owner may authorize the side story or the manga volume earlier; it is then read under quarantine at its own horizon and its gate still precedes any merged claim.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate text, ruby and image route (or page and Japanese route for the manga), owner scope and OPEN state |
| Unit completion | Full causal, game and counterreading prose, coverage with focalizer table, required updates and exit freeze |
| Sequential completion | Actual authorized coverage per lane and strand; thirteen supplied numbered volumes are not by themselves a completeness claim |
| Story-time placement | Accepted record, from the unit's own text, placing any volume set at another time in story chronology before its events join present-time states |
| Side-story placement | Accepted record, from the side story's own text and apparatus, classifying its components and stating how any narrative part relates to the numbered sequence before any merged claim |
| Adaptation correspondence | Accepted record mapping manga chapters to novel passages from both sources' own text before any comparison; the manga lane never supplies, corrects or overrides novel-lane evidence |
| Disclosure reconciliation | Knowledge events, strategy reveals, REVEALED_NOT_NEW tags and earlier claims checked against later disclosures without hindsight rewriting |
| Longitudinal reconciliation | Person, knowledge, edges, sides, games, rules, world state, address, expression and form patterns and claims align to one horizon per lane and strand |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person, relationship, game and formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded |
| Final validation | Witness, causal/counterreading, adaptation, fan-reference and translation contamination, cross-lane leakage, explicitness, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: lane, strand, volume/witness/scene horizon, story time, situation and stakes, game state and the subject's information in it, interlocutor or opponent, speech, behavior, narrated interiority and focalizer, report, observer role and inference, knowledge state, side membership, locator, reading and claim route, Japanese status, counterevidence and limits. Narrated thought, a boast and comic rendering are observation channels, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps. Side-story and manga states are modeled separately until their gates pass, and people of another story time are modeled as distinct states unless the text links them.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, lane, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + game state + current state + knowledge → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. For strategic play, the model represents the subject's appraisal of the game, the information the subject actually had at that horizon and the subject's evidenced patterns of bluff, concealment and risk, not the analyst's optimal play. Appraisal leads to objective, speech act, relationship filter, address term, Japanese register and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Adaptation knowledge, fan analysis and genre stereotypes cannot supply missing psychology or strategy. Models do not generate sexual content, and sensitive framing enters a model only as a bounded, non-explicit state or response family.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release; a game whose outcome and solution are withheld from the model author is a natural diagnostic opportunity. Material already seen, or known from the anime, the film or fan sources, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, games, strategies, scenes and predictions remain synthetic outputs, never source observations or world rules. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. Review after the first accepted volume in each lane, after the first volume set at another story time, at source-earned structural boundaries, on any new source or edition, at numbered-sequence completion, after the side-story placement and adaptation-correspondence decisions, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, game records, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL light-novel architecture with side-story strand and manga-adaptation lane; anime and film excluded; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, placement and adaptation-correspondence assessments, monographs, relationship, game and formal studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

Thirteen numbered volumes, a side story and a manga volume make this a long prose run under the [long-series protocol](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md). A local executor with verified Japanese TEXT access that preserves ruby, plus STILL_IMAGE access for illustrations, image-rendered text and the manga lane, owns readings, checkpoints and cumulative state. Fresh grounded synthesis is preferred for major retrospective work from a frozen evidence snapshot, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, lane, strand and source horizon, actual inspection state, open debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, game/world-rule, narration/text/page-form and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
