---
title: "The Rose of Versailles — synthesis architecture"
series: the-rose-of-versailles
artifact_id: ROV_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: ROV-G1
version: "1.4"
status: canonical
authority_scope: "One-lane historical shōjo-manga longitudinal architecture and derived-use contract"
source_boundary: "Reviewed against accepted Japanese volumes 01-03; the entrypoint records the reading high-water"
canonical_home: series/the-rose-of-versailles/ROV_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: EVOLVING
governing_method: ROV_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

ROV-G1 is the single project at `series/the-rose-of-versailles/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](ROV_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is the Japanese edition of ベルサイユのばら volumes 1–9, creator metadata 池田理代子, publisher metadata フェアベル, in two packaging groups. The [entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md) records which volumes have been read and accepted. The intended corpus explains character decisions and development, directed relationships, who knows what and when, rank, title and court office, gender role and presentation, who survives and who dies and by whose account, the history, people and events the pages depict, how the narration presents history, the accounts, rumours and documents through which events reach characters and readers, how the work frames the court, the monarchy, the revolution, class and gender roles, ordinary and family life alongside court and public crisis, Japanese court, military and period register with French names in katakana, and shōjo page form, without importing the anime, the films, the stage productions, separately published side stories, general historical knowledge, reception or outside summaries.

The design began from outside knowledge only: the French royal court before and during the Revolution, real and fictional people together, historical narration captions and a central concern with gender role. The [first-volume review](audits/ROV_FIRST_VOLUME_ARCHITECTURE_REVIEW_20261228.md) tested the homes that serve those expectations. Volume 01 confirms the court setting, dated historical narration and an assigned gender role; no revolution is shown to V03/i0208, though the narration names one ahead of the story (V02/i0059, V03/i0167). The presentation and chronology homes are confirmed. The position, historical-narration and account homes are kept with revised vocabularies. The action home is limited to armed force, crowds under control, beatings, arrests and deaths.

Two boundaries govern every layer. The historical-context boundary: named history on the page is page evidence of what the work depicts, never checked or corrected against the historical record; historical accuracy is out of scope; general historical knowledge is OUTSIDE_CONTEXT and frames questions only; a real person named on the page is analyzed only as the work's portrayal. The neutrality boundary: the corpus describes how the work frames the monarchy, aristocracy, the people, revolution, violence and gender roles, by which channel and with rival readings, and takes no side on them, on any real person's moral standing or on the work's politics.

`series/dear-brother/` is a related project whose source carries the same creator metadata. No evidence, claim, pattern or model crosses between the two roots in either direction. A creator-level comparison would be a separate study under `studies/` that cites both projects' admitted evidence at their own horizons.

This architecture is procedure. Literary findings are in the readings and ledgers, the owner's run is recorded in the source inventory, and independent reviews are in `audits/`. No character model exists.

## 2. Evidence topology and artifact homes

The [source inventory](ROV_SOURCE_INVENTORY.md) owns nine witness aliases in one lane, witness verification, edition questions and source gaps. The nine volumes are prospective primary witnesses after authorized admission. Volumes 01, 02 and 09 and volumes 03–08 form two packaging groups by title form and byte size; edition identity, page dimensions, colophon and resolution are compared across the groups before volume 03 and volume 09 are admitted, volume-break continuity and apparatus are checked on the pages after the entering freeze of each, and a discontinuity is recorded as an EDITION finding. Apparatus (covers, colour inserts, tables of contents, maps, genealogies, character introductions, epigraphs, notes, afterwords, publisher material, previews) stays component-specific; a map, genealogy or historical note is a presentation layer with its own horizon.

The anime, the films, the stage productions, translations, serialization, other editions, outside summaries, reception and general history are excluded. Side stories or later-produced episode chapters, if first inspection finds any inside the supplied volumes, are mapped as separate `/ side` units with their own horizons and placement relative to the main story, and pass a side-story gate before any merged claim: their production horizon and their in-story time are recorded, retrospective recontextualization is labelled, and main-continuity claims at an earlier horizon are not rewritten. If the owner later supplies a separate side-story or episode collection, it enters as a separate lane with new witness rows (for example `ROV-EP-` aliases) and a cross-lane gate that maps units, records divergence and forbids merged claims until both lanes are admitted at the compared horizon. Until then the adaptations are the strongest contamination risk, because they are widely known and can supply scenes, lines, people, costumes and outcomes the manga presents differently or omits.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](ROV_PERSON_RELATIONSHIP_LEDGER.md), [depicted history, framing and page-form ledger](ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER.md), [claim ledger](ROV_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](ROV_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity and position, state, knowledge, whereabouts and vital-status, presentation, directed-edge, address, expression and qualification schemas. Position records title, office, rank, unit, estate, household and origin as the page presents them at each horizon, because at a court rank and office constrain choice and change over time. Presentation records dress, role, speech forms and others' address and recognition in the pages' own terms, because gender role is expected to be a central and changing dimension that must not be collapsed into a single label. Whereabouts and vital status carry their own fields because, in a revolutionary setting, imprisonment, exile and death, and who reports them, can be expected to recur. Identity records whether a person is named on the page as a historical figure, and whether a person is met directly or only through accounts.

The depicted history, framing and page-form ledger exists because five things can be expected to recur in every volume and need retrieval together: what history the pages name and show and through which channel; when scenes are set, how ages and years pass, and how narration captions present history and anticipate outcomes; what accounts, rumours and documents claim and how they conflict; how the work frames the court, the monarchy, the revolution, class, gender roles and death, with rival readings; and the page devices, floating monologue and rendering registers, including rose imagery and decorative backgrounds, that carry each depiction and disclosure. It also holds outside-context notes, so that any general historical knowledge an analyst used to frame a question is labelled and retrievable. If inspection shows little historical narration or depicted action, those schemas stay sparse and the decision is recorded. Neither ledger replaces full prose.

Future `readings/` holds each volume's full argument. `checkpoints/` holds each volume's entering freeze (`ROV_VNN_ENTERING_FREEZE.md`, committed before its story pages are opened), its transaction record (`ROV_VNN_TRANSACTION.md`, ID `ROV-TX-00NN`: participants, separation, coverage, contributions, challenges, dispositions, ledger-update manifest and editorial check) and the semantic checkpoints that freeze actual tranches; `studies/` holds earned character, relationship, presentation, framing, account and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; historical-context and neutrality boundaries; related project kept separate; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane in two packaging groups, apparatus classes including maps and genealogies; side-story units and gate; excluded anime, films, stage, translation, other editions, summaries, reception and general history; future side-story lane and cross-lane gate defined |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](ROV_ANALYTICAL_METHOD.md#current-unit-story-synopsis) with dates, ages and sources of accounts kept |
| 5.4 Infrastructure | Person, depicted-history/framing/page-form and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7; real persons named on the page studied as the work's portrayals |
| 5.6 Specialists | §4–5; relationship, presentation, framing, account and page-form duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → volume/chapter/image/panel/balloon or caption; outside-context notes routed separately; `Ch.NONE` and image-number frontiers where a volume prints no chapter |
| 5.8 Revision | Claim ledger; open questions, forecasts, earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Chronology and age fields, historical-narration records with prolepsis, person ledger knowledge, position, presentation, whereabouts and vital-status events, account records, side-story horizons, prospective method and REVEALED_NOT_NEW |
| 5.10 Contradiction | §6; witness, packaging group, layer, source and attribution checks precede reconciliation; conflicting accounts preserved; never resolved by an adaptation or by history |
| 5.11 Dependencies | §6; evidence stabilization, account reconciliation and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, edition continuity, reading, first-volume review, side-story gate, account and disclosure reconciliation, boundary audit, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, question, forecast, account and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Rank, title, office, estate and orders | Position events; action records; INSTITUTION claims | Position and obligation described as constraint, not as explanation; standing disclosed, recognition and unproved claims distinguished from changes of position | confirmed with revised vocabulary, 2026-12-28 |
| Gender role and presentation | Presentation records; address and expression samples; PRESENTATION claims | Dress, role, self-report and others' address kept apart, in the pages' terms; assigned, chosen and imposed roles distinguished | confirmed, 2026-12-28 |
| Knowledge, secrets and disclosure | Knowledge events; disclosure records; DISCLOSURE claims | Separate development from reader disclosure; who knows what when | initialized |
| Whereabouts, vital status and loss | Whereabouts and vital-status events | Who is present, imprisoned, exiled or dead, by whose account and at which horizon | initialized |
| Chronology and ages | Chronology records; age fields | Depicted dates and ages kept; flashbacks dated to both depicted time and reading horizon | initialized |
| Historical narration | Historical-narration records; HISTORICAL_NARRATION claims | Narration's presentation of history and its prolepses kept apart from character knowledge; differences between a caption and its scene recorded | confirmed with revised vocabulary, 2026-12-28 |
| Accounts, rumours and documents | Account records; ACCOUNT claims | Source, basis, motive, omission and conflict preserved; no harmonizing | initialized |
| Depicted history (court, institutions, events, dates, places, documents, real people) | Depicted-history records; DEPICTED_HISTORY claims | What the work depicts and through which channel; never checked against history | initialized |
| Crowds, fights and executions | Action records | What the page shows and what it reports; limited to armed force, crowds under control, beatings, arrests and deaths | confirmed and limited, 2026-12-28 |
| Framing of court, monarchy, revolution, class, gender roles and death | Framing records; FRAMING and ETHICS claims | Character view, narration and work stance kept apart; rival readings; analyst evaluation labelled | initialized |
| Outside historical knowledge used to frame questions | Outside-context notes | Labelled, retrievable, never evidence | initialized |
| What ばら names | Open question; LABEL_ONLY or pattern records | Referent established from pages only; title and adaptations never a reading key | initialized as an open question |
| Open questions and forecasts | Claim ledger questions and predictions | Prospective freezes and adjudication; no foresight from adaptations or real people's known fates | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory; rank, kinship and marriage do not establish feeling | initialized |
| Address terms and titles | Address records | Title, rank, kinship, honorific and endearment use and changes tracked by interlocutor | initialized |
| Ordinary, family and low-stakes life | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register, script, ruby and katakana | Source-verified expression samples; lettering records | Court, military and period register across interlocutors and ages; gendered speech forms sampled with audience; no performed voice | initialized |
| Floating monologue and narration captions | Monologue records plus full prose | Attribution and layer kept clear | initialized |
| Page form and rendering register, including rose imagery | Page-form and rendering records plus full prose | Edition-qualified formal account mandatory; decoration not read as symbol without recurrence | initialized |
| Letters, decrees, pamphlets and printed matter within the story | Lettering and account records | Written records as channels with their own authors and limits | initialized |
| Recurring motifs and imagery | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Families, households and factions | Edges and INSTITUTION claims | Specialist only if independent recurring work emerges | deferred to recurrence |
| Violence, imprisonment, illness and other harm | Material ETHICS claims and framing records | Minimal description; specialist only if independent recurring work emerges | deferred |
| Side stories and later episode chapters | `/ side` units and side-story gate | Own horizons; no rewriting of earlier main-continuity claims | conditional on first inspection |
| Historical, political, gender-theory and reception context | CONTEXT claims with external basis | May frame questions; never substitutes for page evidence, assesses accuracy or settles the work's stance | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Anime, film, stage, translation, summary claims | Excluded | Not applicable without a separate source lane and assignment | N/A |
| Related project `series/dear-brother/` | Excluded as evidence | Comparison only in a separate study | N/A |
| Historical accuracy | Out of scope | No finding is made | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent history and page reading

For each future authorized reading of a volume, the principal verifies the locked witness and the Japanese page-inspection route, reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full page context and works in a separate context before seeing the principal's draft. The specialist chooses the sequence from an own pass through the volume, so the principal's thesis does not select it. The default specialist assignment is the volume's most consequential sequence in which a person's position, presentation or loyalty is tested against court, family or public pressure, or in which history is narrated, reported or enacted on the page: compare how panel arrangement, floating monologue, narration captions, rendering register, page turns and lettering produce the sequence against routine pages, separate what is shown from what a speaker, account or caption claims, and tie the proposed effect and its strongest rival to exact pages and a named person's action, knowledge or response. If adequate inspection finds no consequential sequence of that kind, the specialist records that result with the pages inspected and takes another dimension the volume warrants, such as directed relationships, knowledge and vital status, ordinary conduct or Japanese address and register; the transaction records the reason. The specialist also reports one shorter sequence led by people who are not central to the first.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer also selects further pages that support no claim row, and tests at least half of the support pages of every claim marked SUPPORTED in that volume, across each main story line. The reviewer tests whether an adaptation or an outside summary has supplied a scene, line, person, costume, motive or outcome; whether general historical knowledge has supplied, corrected or dated anything on the page, whether a real person's known fate has supplied foreshadowing, or whether any statement about historical accuracy has entered; whether a narration caption, a rumour or an account is treated as a character's knowledge or as the work's fact, or one account is used to override another; whether a character's view or the narration has been promoted to the work's stance; whether the analyst's own moral or political evaluation appears as description, in either direction; whether presentation has been collapsed into an imposed identity label or identity has been inferred from dress or speech style alone; whether decorative rendering or a rose has been read as literal event or automatic symbol; whether a monologue is misattributed or an address term misread; whether a side-story horizon has leaked into main continuity; whether a clue is credited as prospective after a later reveal or from outside knowledge; and whether Japanese wording, ruby, katakana or another character's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge, position, presentation, whereabouts and vital states, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure. The reviewer also opens all support pages of claims marked CONTESTABLE in that volume, and tests a sample of the reading's references to earlier volumes and of its statements about page sides. Before acceptance the reviewer confirms each material repair in the final text. Passages corrected after that confirmation, material or minor, are read in their final wording by a context outside the principal before acceptance; it opens a page only where a passage needs one. Where this has not been done, the transaction names the passages as unconfirmed and says who is to confirm them.

A separate scout classifies the apparatus of a volume before its reading starts. The scout opens only the first and last pages, tells the participants the first and last story image and the classes of the other images, and does not tell them the content. Participants open the story pages first. The principal opens character introductions and other apparatus after the last story page, and a preview of a later volume last of all; its content goes into the next entering freeze.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, prior exposure to the adaptations, the side stories and the period's history, pages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type, including apparatus such as maps, genealogies or historical notes. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A household, faction, court circle or crowd may earn its own study if group-level dynamics recur independently of individual edges. A presentation study may be earned once dress, role, address and self-report carry a sustained argument across volumes; a framing study may be earned once the work's presentation of the court, the monarchy, the revolution, class or gender roles recurs across channels enough to need one, and it states the strongest rival reading of the work's stance alongside its own; an accounts study may be earned once rumours, documents and conflicting reports carry an argument. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, knowledge and disclosure, rank and office, gender role and presentation, whereabouts and loss, chronology and historical narration, accounts, the history as depicted, the work's framing, ordinary and family life, Japanese address and register, and page form. The presentation, framing and form responsibilities are mandatory: in a historical shōjo work the meaning may sit in how roles are worn and addressed, how court and revolution are framed and how the page renders interior states, and these are exactly where outside history, adaptation memory, outside politics and imposed categories most easily replace page evidence. They do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, monologue or letter voice versus spoken voice, presentation versus self-understanding, an account versus what the page shows, a person at one age versus the same person at another, position and obligation versus a person's own choice, states produced by circumstance versus development, decorative presentation versus persisting state, ordinary versus crisis context, actual development versus new disclosure, and counterexamples.

A real person named on the page is studied, if at all, as the work's portrayal; the study never assesses the historical person or the portrayal's accuracy.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal, knowledge, position, presentation and vital state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters, real persons named on the page and people known chiefly through accounts. Record identity and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/ROV_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness, packaging group and edition basis before interpreting a discrepancy. Then verify source layer (speech, thought, caption, narration, account, letter, decree or other document, ruby), source, wording, attribution, chronology and frame. Distinguish decorative rendering, different context, a source's partial, mistaken or self-serving account, rumour, deception, a difference between accounts that the work leaves standing, reader disclosure, self-presentation, side-story retrospection, an edition discontinuity and genuine inconsistency. Never "correct" manga analysis from an adaptation, general history, outside summaries, the related project or general knowledge of the work, and never resolve a conflict between accounts by appeal to any of them.

Production order: source binding and authorized OPEN run → volume 01 reading with synchronized person, history/framing/page-form and claim state → first-volume architecture review → volume 02 → edition-continuity check across packaging groups → volume 03 → semantic checkpoint after volume 03 → volumes 04–06 → semantic checkpoint after volume 06 → volumes 07–08 → edition-continuity check → volume 09, with any side-story units passing the side-story gate → semantic checkpoint at the end of the supplied volumes → source completion audit → longitudinal reconciliation, including an account and disclosure audit that rereads knowledge, position, presentation, vital-status, chronology, narration, account and question states at their own horizons → boundary audit → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate image and Japanese route for its packaging group, owner scope and OPEN state |
| Unit completion | Full causal and counterreading prose, page coverage, required updates and exit freeze |
| First-volume architecture review | Setting, historical narration, presentation and position controls, chapter grammar, apparatus classes, court and period register controls and the ばら question checked against volume 01; position, presentation, chronology, narration, account and action homes confirmed, revised or simplified with a recorded reason |
| Edition continuity | Before volume 03 and volume 09 are admitted: container, page dimensions, colophon and resolution compared across packaging groups. After that volume's entering freeze: volume-break continuity, apparatus, overlap and gaps checked on its pages before claims propagate; any discontinuity recorded as an EDITION finding with its consequence |
| Side-story gate | Any side story or later-produced episode unit mapped with production and in-story horizons; retrospective recontextualization labelled; no rewriting of earlier main-continuity claims |
| Sequential completion | Actual authorized coverage; volume 09 as the latest supplied volume is not by itself a completeness claim |
| Account and disclosure reconciliation | Knowledge, position, presentation, vital-status, chronology, narration, account and question records and REVEALED_NOT_NEW tags checked against later disclosures without hindsight rewriting; conflicting accounts preserved; prospective clue credit audited |
| Boundary audit | Every depicted-history, narration, action, framing, presentation and context claim checked for imported adaptation, history, reception or summary content, for any accuracy judgment, for foresight drawn from real people's fates, for imposed identity categories and for analyst evaluation presented as description; outside-context notes confirmed as labelled and non-evidential |
| Longitudinal reconciliation | Person, knowledge, position, presentation, edges, address, expression, history, narration, account, framing and page-form patterns and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/presentation/account/framing/formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; open questions resolved or legitimately bounded as unresolved; stance claims carry their rival readings |
| Final validation | Witness and edition, causal/counterreading, adaptation/history/reception contamination, neutrality, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: volume/witness/chapter horizon, depicted date and age, situation and stakes, title, office, rank and obligations, presentation, whereabouts and condition, interlocutor or addressee, speech, written voice, behavior, inner presentation, account given or received, observer role and inference, knowledge state, locator, reading and claim route, Japanese status, counterevidence and limits. Monologue, letter text, narration captions and decorative rendering are observation channels, not direct mind access. A subject known only through others' accounts is modeled, if at all, as those sources' portrayals, with each source's basis and motive. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, edition and packaging group, exclusions and version. Separate disposition, developmental state, temporary condition and states produced by circumstance, with change-cause tags including REVEALED_NOT_NEW. A person at different ages is modeled at distinct horizons. A real person named on the page is modeled, if at all, only as the work's portrayal; outside biography never supplies a disposition, motive or reaction.

Rules use trigger + perceived stakes + current state + knowledge + position and obligation → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, address term, Japanese register and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world place or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Adaptations, general history, reception, outside summaries and the related project cannot supply missing psychology, motives or events.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen, or known from an adaptation, outside descriptions or a real person's historical fate, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, letters, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

EVOLVING since the semantic checkpoint after volume 03. A first-volume architecture review is mandatory: after volume 01 is accepted, confirm or revise the setting-dependent homes (position, presentation, chronology, historical narration, account, action), the chapter grammar of the locator, the apparatus classes, the court and period register controls, the ばら question and the specialist default before volume 02 is admitted. Review again at the edition-continuity checks, at the side-story gate, at source-earned structural boundaries, on any new source or edition (including a supplied side-story lane), at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry. In the ledgers one lead row describes an event and other rows give its ID with only what their own schema adds. The records of all three ledgers stand in `ledgers/`, one file for each ledger and volume (`ROV_…_LEDGER_VNN.md`). Schemas, controls, corrections, cumulative tables and the current index stay in the parent files. A row stays in the volume that wrote it, a revision goes into the volume that makes it, and IDs never change.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, account records, outside-context notes, open questions, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL one-lane historical shōjo-manga architecture; historical-context and neutrality boundaries; position, presentation, chronology, narration, account and action homes conditional on first-volume review; edition-continuity checks across two packaging groups; side-story gate and future side-story lane defined; ばら held as an open question; anime, films, stage, general history, reception and outside summaries excluded; related project kept separate; no narrative claims |
| 1.1 | 2026-12-28 | Independent foundation review repairs at run opening: entering-freeze and transaction homes, specialist self-selection, reviewer selection outside cited evidence, and an edition check split so that no unadmitted story page is opened early |
| 1.2 | 2026-12-28 | First-volume architecture review after volume 01: homes confirmed, revised or limited; `Ch.NONE` for volumes without printed chapters; apparatus scout; reviewer coverage by claim support and a check of repairs; one lead row per event; current index in the person ledger; ledger partition by volume when the person ledger passes 150 KB or at the volume 03 checkpoint |
| 1.3 | 2026-12-28 | Ledger records divided by volume at the close of volume 02, when the person ledger passed 150 KB; no record changed |
| 1.4 | 2026-12-28 | Review at the edition check and semantic checkpoint after volume 03: INITIAL to EVOLVING; reviewer coverage extended to contestable claims, back-references and page sides; corrections made after the confirmation are read by a context outside the principal; four closing checks in the method; no home added or removed, no study opened |

## 9. Execution and retrieval

Source and edition mapping, including the edition-continuity checks, uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, monographs, relationship, presentation, framing, account and formal studies and models use DEEP_SYNTHESIS. The boundary audit, final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified STILL_IMAGE and Japanese TEXT access owns readings and cumulative state. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source and edition horizon, actual inspection state, open questions and debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, history/framing/page-form and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
