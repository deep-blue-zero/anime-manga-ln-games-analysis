---
title: "Expelled from Paradise — synthesis architecture"
series: expelled-from-paradise
artifact_id: EFP_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: EFP-G1
version: "1.1"
status: canonical
authority_scope: "INITIAL two-lane prose-novel longitudinal architecture and derived-use contract"
source_boundary: "Japanese prose-novel lanes M0 (mission.0) and R2 (2.0): import and Drive propagation metadata verified; no narrative admitted or inspected"
canonical_home: series/expelled-from-paradise/EFP_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: EFP_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

EFP-G1 is the single project at `series/expelled-from-paradise/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](EFP_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is two Japanese prose novels sharing the title element 楽園追放: 楽園追放 mission.0 (lane M0) and 楽園追放2.0 楽園残響―Godspeed You― (lane R2). None has been inspected. The supplied records carry no creator or publisher. Public bibliography (EFP-SRC-E02 in the source inventory) credits the published works to different authors and describes M0 as the official prequel and R2 as the official sequel novel of the 2014 animated film, which is not supplied; the publication relation is M0 → the unsupplied film → R2. The intended corpus explains character decisions and development, directed relationships, who knows what and when, the setting's claimed and demonstrated rules (including any life as data, embodiment and artificial minds the prose establishes), how each novel relates to the other, how the narration discloses and withholds, ordinary life alongside crisis, and Latin-script, katakana and ruby typography and Japanese register, without importing the film, outside summaries or genre expectation, and without letting either novel fill the other's gaps.

The titles and the general-knowledge premise suggest a science-fiction story about a virtual society, embodiment and leaving a paradise. This architecture is designed to serve such a premise if the text bears it out and to be revised at the first-unit review if it does not (§8).

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](EFP_SOURCE_INVENTORY.md) owns two witness aliases in two lanes, the public bibliography and the publication-level lane-order control, witness and edition verification, edition questions and source gaps. Each novel is a prospective primary witness for its own lane after authorized admission. Paratext (covers, title pages, tables of contents, epigraphs, any illustrations, afterwords, commentaries, publisher material) stays component-specific. The film, other adaptations, translations, other editions, outside summaries and audio are excluded; a further edition, lane or medium would need new witness rows and a comparison gate before any merged claim.

The two lanes are separate works, not volumes of one. By publication they stand on either side of the unsupplied film, so they are not two consecutive complete witnesses of one story either. Evidence stays attributed to its lane. A cross-lane claim (that a person, place, term, rule or event in one novel corresponds to one in the other) is a correspondence claim with its own support in both lanes, recorded in the continuity records and tested at the cross-lane continuity gate (§6). Neither lane supplies, corrects or resolves the other's evidence.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](EFP_PERSON_RELATIONSHIP_LEDGER.md), [world, continuity and narration ledger](EFP_WORLD_CONTINUITY_AND_NARRATION_LEDGER.md), [claim ledger](EFP_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](EFP_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity, state, knowledge, embodiment, directed-edge, expression and qualification schemas. Embodiment carries its own fields because the general-knowledge premise makes each person's form (data, manufactured or biological body, machine, artificial mind) and its transitions a plausible recurring question, and because a body's appearance must never stand in for a mind's age or nature. Identity carries a lane field and a cross-lane crosswalk because two authors may use the same names. The world, continuity and narration ledger exists because, in these prose sources, what the setting is claimed or shown to do, what a novel presupposes from outside itself, how each novel corresponds to the other, how and when the text discloses, and the narrating voice that carries each disclosure need retrieval together; it also holds script, ruby, typography and paratext records. If inspection shows no governing setting rules or no question of embodiment, those schemas stay empty and the decision is recorded. Neither ledger replaces full prose.

Future `readings/` holds each novel's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, narration, world and continuity arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; two separately gated lanes, publication-level lane order (M0 → unsupplied film → R2) as a control, edition bound at inspection, paratext classes, excluded film/adaptation/translation/summary |
| 5.3 Sequential output | Method complete-novel contract; full prose plus every cumulative home; required [current-unit story synopsis](EFP_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, world/continuity/narration and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; world-rule/disclosure, narration, embodiment, relationship and cross-lane continuity duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → lane/section/spine member/paragraph/character span |
| 5.8 Revision | Claim ledger; open questions, forecasts, earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Person ledger knowledge and embodiment events, placement and continuity records, narrator time of telling, presupposition records, prospective method and REVEALED_NOT_NEW |
| 5.10 Contradiction | §6; witness, lane, narrator, layer and attribution checks precede reconciliation; cross-lane divergence recorded, not harmonized |
| 5.11 Dependencies | §6; evidence stabilization, cross-lane gate and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, first-unit review, cross-lane continuity, presupposition audit, framing gate, disclosure reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, question, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Narration, focalization and reliability | Narration segments; NARRATION claims | Narrator's account kept apart from world fact; per-act reliability; each lane's voice described on its own terms | initialized |
| Knowledge, secrets and disclosure | Knowledge events; disclosure records; DISCLOSURE claims | Separate development from reader disclosure; who knows what when | initialized |
| Setting rules, technology and institutions | World-rule records; WORLD_RULE and INSTITUTION claims | Claimed, narrated, demonstrated, inferred and label layers kept apart; rules kept to their lane | initialized; reviewed after the first unit |
| Embodiment, identity and artificial minds | Embodiment events; identity corrections; EMBODIMENT claims | Each person's stated form and transitions; copies and instances never silently merged or split; personhood questions left as the text poses them | initialized; reviewed after the first unit |
| Presupposed and off-text material | Presupposition records | Gaps named, never filled from the film, the other novel or memory | initialized |
| Cross-lane continuity | Continuity records; CONTINUITY claims | Correspondence, divergence and silence between the novels, each with support in both lanes | initialized; active from the second admitted unit |
| Open questions, investigations and forecasts | Claim ledger questions and predictions | Prospective freezes and adjudication; clue, testimony, inference and confession separated; no hindsight foresight | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory | initialized |
| Ordinary life and low-stakes conduct | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register, script and ruby | Source-verified expression samples; script, ruby and typography records | Written-expression interpretation; Latin, katakana and kanji choices preserved; no performed voice | initialized |
| Age and sensitive-content framing | Framing flags in readings; ETHICS claims at framing level only | Ages only as stated; framing gate applied; owner flagged | initialized |
| Violence, death, coercion and other harm | Material CONTEXT/ETHICS claims | Minimal description; specialist only if independent recurring work emerges | deferred |
| Covers, illustrations and paratext | Paratext records; source inventory | Never override prose; partial modality declared; framing gate applies | initialized; inventory at first inspection |
| Recurring imagery and motif | Local reading; pattern records only after recurrence | Titles never supply meaning | deferred to recurrence |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Film, adaptation, translation and summary claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent world-rule and disclosure reading

For each future authorized reading of a novel, the principal verifies the locked witness and the inspection route (Japanese TEXT with ruby and script choice preserved, plus STILL_IMAGE for covers, any illustrations and any image-rendered text), reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full unit and works in a separate context before seeing the principal's draft. The default specialist assignment is the novel's most consequential disclosure sequence: a reveal, an answered or reframed question, a scene in which a setting rule or a person's form is claimed or demonstrated, or a passage in which the narrator or a machine report withholds or misleads. Reconstruct who tells what, with what knowledge at the time of telling, what each participant knows before and after, what the text demonstrates against what a character, a machine or the narrator claims, what the novel presupposes rather than states, and which earlier details were prospectively flagged, tying each step to exact passages and a named person's action, knowledge or response. If adequate inspection finds no consequential sequence of that kind, the specialist records that result with the passages inspected and takes another dimension the novel warrants, such as directed relationships, embodiment and identity, narration and reliability, cross-lane correspondence, ordinary conduct or Japanese register and script; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether the narrator's account has been adopted as world fact, whether a character's, a machine's or the narrator's statement about the setting is treated as a demonstrated rule, whether a rule from the other lane has been imported, whether a presupposed item has been filled from the film or memory, whether a clue is being credited as prospective after a later reveal, whether a later disclosure or the other novel has been read back into an earlier horizon, whether the titles' wording or the Genesis allusion has been given meaning the text does not support, whether the film, an outside summary or genre expectation has entered the reading, whether a withheld, copied or transferred identity has been merged or split too early, whether a body's appearance has been taken as a mind's age or nature, whether the framing gate has been observed, whether a ruby or script layer has been collapsed, whether harm is described beyond need, and whether Japanese wording or another character's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge and embodiment states, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The novel's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, passages each participant inspected, located observations, alternatives, review challenges, framing-gate flags and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A narration study may be earned if a narrating voice, its reliability or a change of narrator carries sustained argument. A world-and-disclosure study may be earned once claimed and demonstrated rules, open questions and their dispositions recur enough to need a sustained argument. An embodiment-and-identity study may be earned if persons' forms, transfers, copies or artificial minds carry sustained argument across sections or lanes. A cross-lane continuity study is earned once both lanes are accepted and their correspondences, divergences and silences need a sustained argument; it compares two works and never merges them. An institution study may be earned if a society, organization or authority's dynamics recur independently of individual edges. A motif study is earned only by recurrence in the text, never by the titles. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, knowledge and disclosure, the setting's rules as claimed and as shown, embodiment and identity (unless the first-unit review retires those homes with a recorded reason), presupposed material, the relation between the two novels, narration and focalization, ordinary life, and Japanese register and script. The narration, disclosure and cross-lane responsibilities are mandatory: in a prose source the narrating voice is the only evidence of what is told, when and by whom, and two separately authored tie-in novels cannot be synthesized without an explicit account of how they do and do not fit. They do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, narrator's account versus depicted event, claim versus demonstration, states attributed to a person's form or to a technology versus a person's own development, lane-specific versus cross-lane evidence, ordinary versus crisis context, actual development versus new disclosure, and counterexamples.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal, knowledge and embodiment state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters, artificial minds the text treats as persons, and the narrator where the narrator is a person in the story. Record identity, lane and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A person who appears in both lanes is assessed per lane first, and a cross-lane portrait is written only after the cross-lane gate confirms the correspondence. A qualified subject earns a standalone `studies/EFP_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness, lane, edition and extraction basis before interpreting a discrepancy. Then verify source layer (narration, speech, thought, document, log, rumour, ruby), the narrator and their time of telling, wording, attribution, chronology and frame. Distinguish a narrator's partial or mistaken account, a different narrator's account, self-presentation, reader disclosure, a speaker's or machine's deception, an in-world rule not yet understood, a different instance or form of the same person, a different context, a divergence between the two novels and genuine inconsistency within one. Never "correct" the prose analysis from the film, outside summaries, general knowledge of the franchise, genre expectation or the other novel.

Production order: source binding and authorized OPEN run → M0 reading with synchronized person, world/continuity/narration and claim state → semantic checkpoint and first-unit architecture review → cross-lane continuity gate → R2 reading → semantic checkpoint and cross-lane reconciliation → source completion audit → presupposition audit → longitudinal reconciliation, including a disclosure audit that rereads earlier knowledge, embodiment, world-rule, narration and question states at their own horizons → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze. If the owner reverses the lane order, the same gates apply with the lanes exchanged.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness with its edition bound from the colophon and apparatus, lane order confirmed against the bound editions (publication relation already recorded at EFP-SRC-E02), ordered spine map, adequate Japanese text route with ruby and script preserved, adequate STILL_IMAGE route for covers, any illustrations and any image-rendered text, owner scope and OPEN state |
| Unit completion | Full causal, narrational and counterreading prose, section coverage, presupposition records, required updates, framing-gate flags and exit freeze |
| First-unit architecture review | Premise, genre, setting, narrative mode and narrator, chapter grammar of the locator, script and ruby handling and paratext classes checked against the first accepted novel; world-rule, embodiment and presupposition homes confirmed, revised or retired with a recorded reason |
| Cross-lane continuity | The publication relation is M0 → the unsupplied 2014 film → R2, not two consecutive complete witnesses: the first lane's exit is not the second lane's entering state, the second lane's references to the intervening film are presupposition records, and no gap between the lanes is bridged from the film, its novelization or memory. The publishers' prequel and sequel descriptions establish no story chronology, cross-lane identity or continuity, and no continuity is identified with any later film. Before the second novel is admitted: entering horizon from the first lane recorded as analyst knowledge only; correspondence and divergence schemas confirmed. After it: every cross-lane identity, term, rule and event correspondence supported in both lanes; divergences and silences recorded, not harmonized; no evidence moved between lanes |
| Presupposition audit | Every presupposed item listed with its lane, wording and disposition (established in the same lane, corresponded in the other lane, or UNRESOLVED_AT_BOUNDARY); none filled from the film or memory |
| Age and sensitive-content framing | Ages recorded only as stated; every flagged occurrence recorded at framing level only, reported to the owner and absent from any description, scenario, model or example |
| Sequential completion | Actual authorized coverage of both supplied novels; not a franchise-completion claim |
| Disclosure reconciliation | Knowledge, embodiment, world-rule, narration and question records and REVEALED_NOT_NEW tags checked against later disclosures without hindsight rewriting; prospective clue credit audited; accounts by different narrators and lanes compared as accounts |
| Longitudinal reconciliation | Person, knowledge, embodiment, edges, expression, narration, continuity records and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/narration/world/embodiment/continuity claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; open questions resolved or legitimately bounded as unresolved |
| Final validation | Witness, causal/counterreading, film/summary/genre contamination, cross-lane import, presupposition filling, title-meaning overreach, framing-gate, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: lane/witness/section horizon, narrator and focalizer, situation and stakes, form or embodiment, interlocutor, speech, behavior, inner presentation, report, observer role and inference, knowledge state, locator, reading and claim route, Japanese status, counterevidence and limits. First-person narration and interior monologue are observation channels of a particular voice, not direct mind access; a narrator's account of another person's mind is that narrator's inference, and an artificial mind's report of its own processing is a self-report. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, lane, source and temporal boundary, narrator coverage, exclusions and version. A person who appears in both lanes has a per-lane state set; a cross-lane model states its correspondence basis and keeps lane-specific states apart. Separate disposition, developmental state, temporary condition and states attributed to the person's form or a technology, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + current state + knowledge → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, Japanese register and wording. No acoustic voice is modeled; the film's performances are excluded.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. The film, the other lane, outside summaries, genre convention and the titles cannot supply missing psychology or world rules. The framing gate binds every model, scenario and example: no romantic or sexual scenario, prediction or example is produced for any character who is a minor or whose adult status the text has not established, and the corresponding scenario readiness stays NOT_READY for them.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen, or known from the film or outside descriptions, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. A first-unit architecture review is mandatory: after the first novel is accepted, confirm or revise the premise-dependent homes (world rules, embodiment, presupposition), the narrator and focalization controls, the chapter grammar of the locator, the script, ruby and orthography controls, the specialist default and the cross-lane schemas before the second novel is admitted. Review again at the cross-lane reconciliation, whenever a novel changes narrator, narrative mode or story time in a way the homes do not serve, on any new source, lane or edition, at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, open questions, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2027-01-02 | INITIAL two-lane prose-novel architecture; each novel a separately gated lane with a cross-lane continuity gate; narration, disclosure and cross-lane responsibilities mandatory; world-rule, embodiment and presupposition homes conditional on first-unit review; age and sensitive-content framing gate; film and outside summaries excluded; no narrative claims |
| 1.1 | 2027-01-02 | Lane order rests on public bibliography (EFP-SRC-E02): publication relation M0 → unsupplied 2014 film → R2, not two consecutive complete witnesses; edition bound at admission; cross-lane gate bars bridging the film gap and identifies no continuity with a later film; name evidence routed through handoff §15.2 in the method and person ledger; the admission gate names the STILL_IMAGE route the principal already needs; media NOVEL, lock CLOSED and all other gates unchanged |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, placement and cross-lane assessments, monographs, relationship, narration, world, embodiment and continuity studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified Japanese TEXT access that preserves ruby and script choice, plus STILL_IMAGE access for covers, any illustrations and image-rendered text, owns readings and cumulative state. Two novels do not require the long-series protocol's phase structure, though its handoff and synthesis provisions apply where useful. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, lane, source and order horizon, actual inspection state, open questions and debts, framing-gate flags, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, world/continuity/narration and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
