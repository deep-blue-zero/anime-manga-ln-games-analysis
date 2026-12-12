---
title: "Shoegazer no Kanojo — synthesis architecture"
series: shoegazer-no-kanojo
artifact_id: SGNK_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: SGNK-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL one-lane manga longitudinal architecture and derived-use contract"
source_boundary: "Japanese volumes 01-03 metadata verified; no narrative admission or inspection"
canonical_home: series/shoegazer-no-kanojo/SGNK_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: SGNK_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

SGNK-G1 is the single project at `series/shoegazer-no-kanojo/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](SGNK_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is the Japanese edition of シューゲイザーの彼女 volumes 1–3, creator metadata 葉や川いおり, publisher metadata マンガボックス. None has been inspected. The intended corpus explains character development and decisions, directed relationships and how each is framed, who knows what and when, ordinary life alongside performance and conflict, Japanese register, page or scroll form, and any depicted music and music references as page and text evidence. It does not import the title's genre suggestion, real recordings, other band and music works in this corpus, adaptations or outside summaries.

The title suggests a music subject and a central relationship with a girl or woman, possibly a romance. This architecture is designed to serve that suggestion if the pages bear it out and to be revised at the first-volume review if they do not (§8).

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](SGNK_SOURCE_INVENTORY.md) owns three witness aliases in one lane, witness verification, format questions and source gaps. The three volumes are prospective primary witnesses after authorized admission. Apparatus (covers, colour inserts, tables of contents, character introductions, author's notes, afterwords, bonus pages, previews) stays component-specific. Whether the images are conventional pages or a vertical-scroll layout is unverified and governs both the locator grammar and which form devices can exist. Adaptations, translations, serialization or per-episode releases, outside summaries, recordings and other audio are excluded; a second edition or lane would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](SGNK_PERSON_RELATIONSHIP_LEDGER.md), [page-form and music ledger](SGNK_PAGE_FORM_AND_MUSIC_LEDGER.md), [claim ledger](SGNK_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](SGNK_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity, state, knowledge, directed-edge, expression and qualification schemas. Directed edges carry relationship-frame fields because the title makes the nature of one relationship (whether it is romantic, whether it is mutual, how each side names it) a likely recurring question. The page-form and music ledger exists for two reasons. If the work depicts music as its title suggests, performance and listening pages, rendered sound, gear, lyrics and named music references can be expected to recur and to carry meaning that absent sound cannot. Independently, the page-versus-scroll layout must be fixed before any form claim. If inspection shows no depicted music, the music schemas stay empty and the decision is recorded; the ledger continues as a page-form ledger. Neither ledger replaces full prose.

Future `readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, music and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, apparatus classes, unverified page or scroll layout, excluded adaptation/translation/summary/recording |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](SGNK_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, page-form/music and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; relationship, music and page-form duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → volume/chapter/image/panel/balloon |
| 5.8 Revision | Claim ledger; open questions, forecasts, earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Person ledger knowledge events, prospective method, chapter-level frontiers and REVEALED_NOT_NEW; one linear continuity expected |
| 5.10 Contradiction | §6; witness, format, layer and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, first-volume review, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, question, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Knowledge, unspoken feelings and disclosure | Knowledge events; KNOWLEDGE claims | Separate development from reader disclosure; who knows what when | initialized |
| Directed relationships and their frames | Independent edge events with frame fields | Relational change, asymmetry and frame mandatory; no romance assumed from the title | initialized |
| Romantic and intimate signals | Edge frame and signal fields; RELATIONSHIP claims | Only as shown or stated; minors limited to what is depicted | initialized; reviewed after volume 01 |
| Ordinary life, school or work, listening and practice | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register and loanwords | Source-verified expression samples; lettering records | Written-expression interpretation; no performed voice | initialized |
| Page or scroll form, gaze and rendering register | Page-form/music ledger plus full prose | Format-qualified formal account mandatory | initialized |
| Depicted music, rendered sound, performance and listening | Page-form/music ledger plus full prose | Page-based performance account; no heard-sound claim | initialized; reviewed after volume 01 |
| Music references (genres, bands, records, songs, gear) | Music-reference records; MUSIC_REFERENCE claims | In-world function recorded; real-world knowledge only as labeled context | initialized; reviewed after volume 01 |
| Open questions and forecasts | Claim ledger questions and predictions | Prospective freezes and adjudication; no hindsight foresight | initialized |
| Recurring motifs and imagery, including lowered gaze | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Bands, schools, workplaces and other groups | CONTEXT claims; group sections in readings | Specialist only if group-level dynamics recur | deferred to recurrence |
| Self-harm, substance use, coercion or other harm | Material CONTEXT/ETHICS claims | Minimal description; specialist only if independent recurring work emerges | deferred |
| Real-world music history and genre context | CONTEXT claims with external basis | May frame questions; never supplies sound, meaning or events | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Adaptation, translation, summary and recording claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent page and music reading

For each future authorized reading of a volume, the principal verifies the locked witness and the Japanese page-inspection route, reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full page context and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential performance, listening or rendered-sound sequence. If the volume has none, the default is its most consequential relationship sequence carried by page form, such as a confession, an exchange of looks or a withheld reaction. Compare how panel arrangement, page turns or scroll spacing, lettering and rendering register produce the effect against routine pages, separate what is shown from what a participant asserts and what the analyst infers, and tie the proposed effect and its strongest rival to exact pages and a named person's action or response. If adequate inspection finds no consequential sequence of either kind, the specialist records that result with the pages inspected and takes another dimension the volume warrants, such as directed relationships, ordinary conduct or Japanese register; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether textured or abstract rendering is being read as heard sound or literal event, whether a performance claim exceeds what the page shows, whether knowledge of real shoegaze recordings or of other band works in this corpus has entered the reading, whether a relationship has been read as romantic or mutual because of the title, whether lowered gazes have been over-read as thematic, whether a later disclosure has been read back into an earlier horizon, and whether Japanese wording or another character's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge states, character states and relationship frames, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, pages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question; the central relationship the title points to may earn one once both directions are independently evidenced. A band or other group may earn its own study if group-level dynamics recur independently of individual edges. A music-and-form study may be earned once depicted performance, rendered sound and music references recur enough to need a sustained argument. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships and their frames, knowledge and disclosure, ordinary life, Japanese register, page or scroll form, and depicted music and music references (unless the first-volume review retires the music homes with a recorded reason). The form and music responsibilities are mandatory because the page is the work's only evidence of how it renders sound, gaze and feeling. They do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, stated feeling versus shown conduct, a stated taste or identity versus actual practice, rendered presentation versus persisting state, ordinary versus performance context, actual development versus new disclosure, and counterexamples.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal and knowledge state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/SGNK_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness, layout and render basis before interpreting a discrepancy. Then verify source layer (speech, thought, caption, message, lyric, ruby), wording, attribution, chronology and frame. Distinguish rendered sound or mood, different context, reader disclosure, self-presentation, a speaker's partial or mistaken account, deception and genuine inconsistency. Never "correct" manga analysis from real recordings, genre expectation, other works in this corpus, outside summaries or general knowledge of the work.

Production order: source binding and authorized OPEN run → volume 01 reading with synchronized person, page-form/music and claim state → first-volume architecture review → ordered readings of volumes 02–03 → semantic checkpoint at the end of the supplied volumes → source completion audit → longitudinal reconciliation, rereading earlier knowledge, relationship-frame and question states at their own horizons → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze. Three volumes warrant one checkpoint; a structural boundary found in the pages may earn another.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate image/Japanese route, owner scope and OPEN state |
| Unit completion | Full causal and counterreading prose, page coverage, required updates and exit freeze |
| First-volume architecture review | Layout (page or scroll), chapter grammar, music subject, relationship frame and genre checked against volume 01; locator grammar fixed; music and frame homes confirmed, revised or retired with a recorded reason |
| Sequential completion | Actual authorized coverage; volume 03 as the latest supplied volume is not a series-completion claim |
| Longitudinal reconciliation | Person, knowledge, edges and frames, expression, page-form/music patterns and claims align to one horizon; prospective credit audited |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/music/formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; open questions resolved or legitimately bounded as unresolved |
| Final validation | Witness, causal/counterreading, real-recording/genre/corpus/summary contamination, layout, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: volume/witness/chapter horizon, situation and stakes, interlocutor, speech, behavior, inner presentation, report, observer role and inference, knowledge state, relationship frame, locator, reading and claim route, Japanese status, counterevidence and limits. Monologue and rendered presentation are observation channels, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, layout, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + current state + knowledge → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, Japanese register and wording. No acoustic voice, singing or instrumental performance is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Real recordings, genre convention and outside summaries cannot supply missing psychology, taste or relationship state.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen, or known from outside descriptions, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. A first-volume architecture review is mandatory: after volume 01 is accepted, confirm or revise the layout and locator grammar, the music homes, the relationship-frame fields and the specialist default before volume 02 is admitted. Review again at source-earned structural boundaries, on any new source or edition, at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, open questions, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL one-lane manga architecture; music and relationship-frame homes conditional on first-volume review; layout unverified; real recordings, adaptations and outside summaries excluded; no narrative claims |

## 9. Execution and retrieval

Source, edition and layout mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, monographs, relationship, music and formal studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified STILL_IMAGE and Japanese TEXT access owns readings and cumulative state. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source and layout horizon, actual inspection state, open questions and debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, page-form/music and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
