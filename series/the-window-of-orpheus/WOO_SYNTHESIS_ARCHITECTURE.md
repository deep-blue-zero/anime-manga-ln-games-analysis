---
title: "The Window of Orpheus — synthesis architecture"
series: the-window-of-orpheus
artifact_id: WOO_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: WOO-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL one-lane long-series shōjo-manga longitudinal architecture and derived-use contract"
source_boundary: "Japanese volumes 01-18 metadata verified; no narrative admission or inspection"
canonical_home: series/the-window-of-orpheus/WOO_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: WOO_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

WOO-G1 is the single project at `series/the-window-of-orpheus/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](WOO_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is the Japanese edition of オルフェウスの窓 volumes 1–18, creator metadata 池田理代子, publisher metadata フェアベル. None has been inspected. The intended corpus explains character decisions and development, directed relationships, who knows what and when, presented and concealed identity, social position, whereabouts and loss and by whose account, the places and periods the pages present and the accounts and tales through which the past reaches the reader, the history and politics the pages depict and how the work frames them, depicted music and its place in people's lives, ordinary life, Japanese address and register, and shōjo page form, without importing outside knowledge of the story, outside summaries, general history, music history, the Orpheus myth or the creator's other works.

The design expects, from outside knowledge only, an early twentieth-century European setting that involves music and political upheaval and may move between countries and across years. Homes that serve those expectations are initialized now and confirmed, revised or retired at the first-volume review (§8).

Three boundaries govern every layer. The historical-context boundary: named history on the page is page evidence of what the work depicts, never checked or corrected against the historical record; historical accuracy is out of scope; general historical knowledge is OUTSIDE_CONTEXT and frames questions only. The music boundary: depicted music is page evidence of what the pages show and what participants assert; no sound is supplied or inferred, named composers and works are never checked against music history, and musical accuracy is out of scope. The neutrality boundary: the corpus describes how the work frames revolution, state power, class, nation, art, love and fate, by which channel and with rival readings, and takes no side on them or on the work's politics.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](WOO_SOURCE_INVENTORY.md) owns eighteen witness aliases in one lane, witness verification, edition questions and source gaps. The eighteen volumes are prospective primary witnesses after authorized admission. Apparatus (covers, colour inserts, tables of contents, character introductions, maps, part title pages, epigraphs, author's notes, afterwords, publisher material, previews) stays component-specific; a map or part title page is a presentation layer with its own horizon.

Adaptations, translations, serialization, other editions, outside summaries, reception, general history, music history and the Orpheus myth are excluded. A second edition or an adaptation would need its own lane, new witness rows and a comparison gate that maps units, records divergence as edition or adaptation evidence and forbids merged claims until both lanes are admitted at the compared horizon.

Related projects by the same creator are `series/dear-brother/` and the sibling bootstrap `series/the-rose-of-versailles/`. No evidence crosses between them: an observation, convention, character pattern or finding in either project supports no claim here, and none from here supports a claim there. A comparison across the creator's works, if the owner ever wants one, belongs in a `studies/` root that cites each project's admitted evidence at its own horizon.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](WOO_PERSON_RELATIONSHIP_LEDGER.md), [depicted history, music and page-form ledger](WOO_HISTORY_MUSIC_AND_PAGE_FORM_LEDGER.md), [claim ledger](WOO_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](WOO_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity and presented identity, position, state, knowledge, whereabouts and vital-status, directed-edge, address, expression and qualification schemas. Presented identity records what each audience in the story is shown of a person and who knows otherwise, because melodrama often withholds identity, parentage and the past and discloses them later. Position records class, family standing, institution and role as the page presents them at each horizon, because in a historical setting position constrains choice and changes over time. Whereabouts and vital status carry their own fields because a long story that may move between countries and through political upheaval can be expected to separate people, and who is alive, missing or dead, by whose account, matters. Address records carry kinship, honorific, title and name use, because Japanese address renders relationships among people the pages may present as Europeans.

The depicted history, music and page-form ledger exists because linked kinds of evidence can be expected to recur in every volume and need retrieval together: what history the pages name and show, and through which channel; where and when a scene is set and which language it is depicted in; what accounts of the past and in-world tales characters give; what music the pages depict, what participants assert about it and how listeners respond; how the work frames politics, art, love and fate; and the page devices, including shōjo monologue and rendering registers, that carry each depiction and disclosure. It also holds outside-context notes, so that any general historical, musical or mythological knowledge an analyst used to frame a question is labelled and retrievable. If inspection shows a single setting, no account or tale structure, or little depicted music, those schemas stay sparse and the decision is recorded. Neither ledger replaces full prose.

Future `readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, account, music, framing and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; historical-context, music and neutrality boundaries; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, apparatus classes including maps and part title pages; excluded adaptations, translations, serialization, other editions, summaries, reception, history, music history and myth; future edition or adaptation lane and comparison gate defined; related same-creator projects named with no evidence crossing |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](WOO_ANALYTICAL_METHOD.md#current-unit-story-synopsis) with places, depicted times and tellers named |
| 5.4 Infrastructure | Person, depicted-history/music/page-form and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7; real persons named on the page studied as the work's portrayals |
| 5.6 Specialists | §4–5; relationship, disclosure and identity, account, music, framing, depicted-history and page-form duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → volume/part/chapter/image/panel/balloon or caption; outside-context notes routed separately |
| 5.8 Revision | Claim ledger; open questions, forecasts, earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Setting and time records, person ledger knowledge, presented identity, position, whereabouts and vital-status events, account and tale records, prospective method and REVEALED_NOT_NEW |
| 5.10 Contradiction | §6; witness, layer, teller and attribution checks precede reconciliation; conflicting accounts preserved; never resolved by outside knowledge of the story, by history or by the creator's other works |
| 5.11 Dependencies | §6; evidence stabilization, account and disclosure reconciliation and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, first-volume review, semantic and structural checkpoints, account and disclosure reconciliation, boundary audit, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, question, forecast, account and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Knowledge, secrets and disclosure | Knowledge events; disclosure records; DISCLOSURE claims | Separate development from reader disclosure; who knows what when | initialized |
| Presented and concealed identity | Presented-identity fields; knowledge events; IDENTITY claims | What each audience is shown versus what is disclosed, with horizons | initialized; reviewed after volume 01 |
| Social position, family and institutions | Position events; INSTITUTION claims | Position described as constraint, not as explanation | initialized; reviewed after volume 01 |
| Whereabouts, vital status and loss | Whereabouts and vital-status events | Who is where, alive, missing or dead, by whose account and at which horizon | initialized |
| Setting, depicted time and depicted language | Setting and time records | Place, date and time jumps with their markers; depicted language kept apart from Japanese rendering | initialized; reviewed after volume 01 |
| Accounts of the past | Account records; ACCOUNT claims | Teller, witness basis, motive, omission and agreement or conflict preserved; no harmonizing | initialized |
| In-world tales, beliefs and prophecies | Tale records; TALE claims | Teller, content, belief status and framing; events never read as fulfilling a tale or the myth by resemblance | initialized; reviewed after volume 01 |
| What the window and Orpheus name | Open question; tale, framing and LABEL_ONLY records | Referents established from pages only; the myth never a reading key | initialized as an open question |
| Depicted history and politics (places, events, institutions, movements, real people) | Depicted-history records; DEPICTED_HISTORY claims | What the work depicts and through which channel; never checked against history | initialized |
| Depicted music (practice, performance, composition, teaching, notation, named works) | Depicted-music, performance-assertion and audience records; MUSIC claims | What the page shows versus what participants assert; no sound certified; named works never checked | initialized |
| Framing of revolution, state, class, nation, art, love and fate | Framing records; FRAMING and ETHICS claims | Character view, narration and work stance kept apart; rival readings; analyst evaluation labelled | initialized |
| Outside historical, musical and mythological knowledge used to frame questions | Outside-context notes | Labelled, retrievable, never evidence | initialized |
| Open questions and forecasts | Claim ledger questions and predictions | Prospective freezes and adjudication; no hindsight or outside-informed foresight | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory; kinship, class or shared cause does not establish feeling | initialized |
| Address terms, names and kinship | Address fields in person ledger | Kinship versus honorific address and name forms established from pages | initialized |
| Ordinary, school, family and practice life | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register, script, ruby and European script on the page | Source-verified expression samples; lettering records | Register as the work's rendering, compared across interlocutors, positions and places; no performed voice | initialized |
| Monologue, letters and documents within the story | Monologue and lettering records; account records | Written and interior channels with their own authors, addressees and limits | initialized |
| Page composition and rendering register | Page-form and rendering records plus full prose | Edition-qualified formal account mandatory | initialized |
| Recurring motifs and decorative imagery | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Political groups, factions and crowds | Edges and INSTITUTION claims | Specialist only if independent recurring work emerges | deferred to recurrence |
| Death, violence, imprisonment, illness and other harm | Material ETHICS claims and framing records | Minimal description; specialist only if independent recurring work emerges | deferred |
| Historical, musical, political and reception context | CONTEXT claims with external basis | May frame questions; never substitutes for page evidence, assesses accuracy or settles the work's stance | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Adaptation, translation, other-edition and same-creator claims | Excluded | Not applicable without a separate source lane or study and assignment | N/A |
| Historical and musical accuracy | Out of scope | No finding is made | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent history, music and page reading

For each future authorized reading of a volume, the principal verifies the locked witness and the Japanese page-inspection route, reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full page context and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential sequence in which music, depicted history or a disclosure carries a person's choice or state: a performance, lesson or musical confrontation; a political event that reaches named people; an account of the past or an in-world tale; or a disclosure of identity or parentage. Compare how panel arrangement, monologue and letter layers, performance and listening layouts, rendering register, page turns and lettering produce the sequence against routine pages, separate what is shown from what a participant, teller, document or caption claims, and tie the proposed effect and its strongest rival to exact pages and a named person's action, knowledge or response. If adequate inspection finds no consequential sequence of that kind, the specialist records that result with the pages inspected and takes another dimension the volume warrants, such as directed relationships, knowledge and vital status, ordinary conduct or Japanese address; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether outside knowledge of the story, an outside summary or the creator's other works has supplied a scene, line, motive, identity or outcome; whether general history has supplied, corrected or dated anything on the page, or whether any statement about historical accuracy has entered; whether music history or remembered recordings have supplied what music sounds like or means, or whether a performance's quality has been certified from absent audio; whether the Orpheus myth or an in-world tale has been used as a reading key; whether a teller's account is treated as the work's fact or one account overrides another; whether a character's view or the narration has been promoted to the work's stance; whether the analyst's own political or moral evaluation appears as description, in either direction; whether an evaluative English label has replaced the work's Japanese term; whether decorative rendering is read as literal event, automatic symbol or diagnosis; whether Japanese register is treated as evidence of what was said in a depicted European language; whether a monologue or letter is misattributed or treated as omniscient; whether a clue is credited as prospective after a later reveal or from outside knowledge; and whether Japanese wording, address terms, ruby or another character's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge, presented identity, position, whereabouts and vital states, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, prior exposure to the story, outside summaries, the period's history, music history, the myth and the creator's other works, pages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type, including apparatus such as maps, part title pages or afterwords. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A family, school, household, political group or crowd may earn its own study if group-level dynamics recur independently of individual edges. A music study may be earned once depicted music carries a sustained argument about people's choices, standing or relationships; an accounts or disclosure study once accounts, tales and concealed identities carry a sustained argument; a framing study once the work's presentation of politics, art, love or fate recurs across channels enough to need one, stating the strongest rival reading of the work's stance alongside its own. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, knowledge, identity and disclosure, position and institutions, whereabouts and loss, setting and time, accounts and tales (unless the first-volume review simplifies them with a recorded reason), the history and politics as depicted, depicted music, the work's framing, ordinary life, Japanese address and register, monologue and page form. The disclosure, music, framing and form responsibilities are mandatory: in a long historical melodrama about music, meaning may sit in who knows what, how performance and listening are drawn, how political events are framed and how the shōjo page carries interior states, and these are exactly where outside knowledge of the story, outside history, outside music and outside politics most easily replace page evidence. They do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, monologue or letter voice versus spoken voice, presented identity versus disclosed identity, an account versus what the page shows, position and political events versus a person's own choice, states produced by circumstance versus development, decorative presentation versus persisting state, ordinary versus crisis context, actual development versus new disclosure, a participant's verdict on music versus what the page shows, and counterexamples.

A real person named on the page is studied, if at all, as the work's portrayal; the study never assesses the historical person or the portrayal's accuracy.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal, knowledge, identity, position and vital state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters and people known chiefly through others' accounts. Record identity and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/WOO_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness and edition basis before interpreting a discrepancy. Then verify source layer (speech, thought, caption, monologue, letter, account, tale, document, notation, ruby), teller, wording, attribution, place, time and frame. Distinguish decorative rendering, different context, a teller's partial, mistaken or self-serving account, deception, presented versus disclosed identity, a difference between accounts that the work leaves standing, reader disclosure, self-presentation and genuine inconsistency. Never "correct" manga analysis from outside knowledge of the story, outside summaries, the creator's other works, general history, music history or the myth, and never resolve a conflict between accounts by appeal to any of them.

Production order: source binding and authorized OPEN run → volume 01 reading with synchronized person, history/music/page-form and claim state → first-volume architecture review → ordered readings of volumes 02–18, each a closed transaction → semantic checkpoints after volumes 03, 06, 09, 12, 15 and 18, and a structural checkpoint wherever the pages open a new part or a principal change of setting → source completion audit → frozen synthesis-input snapshot and readiness assessment → longitudinal reconciliation, including an account, identity and disclosure audit that rereads knowledge, presented-identity, position, vital-status, setting, account, tale and question states at their own horizons → boundary audit → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

A semantic checkpoint freezes the tranche it closes: the high-water mark, the ledgers' counts and latest IDs, the open questions and forecasts, a name-and-reference check across the tranche, a contamination test against outside knowledge of the story, history, music history, the myth and the creator's other works, and a test of whether any architecture home has become thin, misrouted or unnecessary. A structural checkpoint does the same at a boundary the pages mark and additionally confirms the locator grammar, setting markers and depicted-language controls for the new part or setting. A checkpoint that finds a material architecture gap records it and repairs it before the next volume is admitted. Checkpoints are evidence states, not run authorizations, and the fixed points do not move when a structural checkpoint falls near one.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate image and Japanese route, owner scope and OPEN state |
| Unit completion | Full causal and counterreading prose, page coverage, required updates and exit freeze |
| First-volume architecture review | Setting, depicted language, presence of parts, chapter grammar, apparatus, presence and handling of depicted music, account and tale structure, the window and Orpheus questions, presented-identity and position homes checked against volume 01; homes confirmed, revised or simplified with a recorded reason |
| Semantic checkpoint (V03, V06, V09, V12, V15, V18) | Tranche frozen with high-water mark, ledger state, open questions, name-and-reference check, contamination and boundary tests and an architecture-fitness note |
| Structural checkpoint | At a new part or principal change of setting: the semantic-checkpoint record plus locator, setting and depicted-language controls confirmed for what follows |
| Sequential completion | Actual authorized coverage; volume 18 as the latest supplied volume is not by itself a completeness claim |
| Synthesis readiness | Frozen, versioned, retrievable evidence state; named targets; open debts listed |
| Account, identity and disclosure reconciliation | Knowledge, presented-identity, position, vital-status, setting, account, tale and question records and REVEALED_NOT_NEW tags checked against later disclosures without hindsight rewriting; conflicting accounts preserved; prospective clue credit audited |
| Boundary audit | Every depicted-history, music, framing and context claim checked for imported outside story knowledge, summaries, history, music history, myth, reception or same-creator content, for any accuracy judgment, for any sound certified from absent audio, and for analyst evaluation presented as description; outside-context notes confirmed as labelled and non-evidential |
| Longitudinal reconciliation | Person, knowledge, identity, position, edges, address, expression, setting, account, tale, music, framing and page-form patterns and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/account/music/framing/formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; open questions resolved or legitimately bounded as unresolved; stance claims carry their rival readings |
| Final validation | Witness, causal/counterreading, contamination, neutrality, music boundary, edition, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: volume/witness/part/chapter horizon, place and depicted time, situation and stakes, presented identity and who knows otherwise, position, whereabouts and condition, interlocutor or addressee, speech, written voice, behavior, inner presentation, musical activity as shown and as asserted, account given or received, observer role and inference, knowledge state, locator, reading and claim route, Japanese status, counterevidence and limits. Monologue, letter text and decorative rendering are observation channels, not direct mind access. A subject known only through others' accounts is modeled, if at all, as those tellers' portrayals, with each teller's basis and motive. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, edition, exclusions and version. Separate disposition, developmental state, temporary condition and states produced by circumstance, with change-cause tags including REVEALED_NOT_NEW. A person shown at widely separated times or places is modeled with distinct horizons. A real person named on the page is modeled, if at all, only as the work's portrayal.

Rules use trigger + perceived stakes + current state + knowledge + position and political circumstance → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, address term, Japanese register and wording. No acoustic voice or musical sound is modeled; musical ability is represented only as what the pages show and what participants assert.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world place or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Outside knowledge of the story, outside summaries, general history, music history, the myth and the creator's other works cannot supply missing psychology, motives or events.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen, or known from outside knowledge of this well-known story, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, letters, scenes, music descriptions and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. A first-volume architecture review is mandatory: after volume 01 is accepted, confirm or revise the setting-dependent homes (setting and depicted language, position, presented identity, account, tale, depicted music), the part and chapter grammar of the locator, the apparatus classes, the window and Orpheus questions and the specialist default before volume 02 is admitted. Review again at each semantic and structural checkpoint, on any new source or edition, at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, account and tale records, outside-context notes, open questions, forecasts, checkpoint freezes and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL one-lane long-series shōjo-manga architecture; historical-context, music and neutrality boundaries; setting, position, presented-identity, account, tale and music homes conditional on first-volume review; window and Orpheus held as open questions; semantic checkpoints after volumes 03, 06, 09, 12, 15 and 18 plus structural checkpoints; adaptations, other editions, outside summaries, history, music history, myth and the creator's other works excluded; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, monographs, relationship, account, music, framing and formal studies and models use DEEP_SYNTHESIS. The boundary audit, final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified STILL_IMAGE and Japanese TEXT access owns readings, cumulative state and checkpoints. Because the series is long, the preferred arrangement follows the long-series protocol: local sequential readings with synchronized ledgers and checkpoints, a frozen synthesis-input snapshot at sequential completion, fresh grounded synthesis for monographs, specialists and retrospective synthesis, then local evidence completion, reconciliation and integration. A difficult checkpoint adjudication may use a fresh review against the frozen tranche, reconciled locally before the next volume. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source and edition horizon, actual inspection state, the latest checkpoint, open questions and debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → latest checkpoint → person, history/music/page-form and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
