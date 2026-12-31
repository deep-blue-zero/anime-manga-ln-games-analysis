---
title: "The Eternal Zero — synthesis architecture"
series: the-eternal-zero
artifact_id: ETZ_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: ETZ-G1
version: "1.4"
status: canonical
authority_scope: "One-lane manga longitudinal architecture and derived-use contract, reviewed after volume 01, after volume 03 and after volume 05"
source_boundary: "Japanese manga volumes 01-05 bound; reading state in the entrypoint"
canonical_home: series/the-eternal-zero/ETZ_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: EVOLVING
governing_method: ETZ_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

ETZ-G1 is the single project at `series/the-eternal-zero/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](ETZ_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is the Japanese manga edition of 永遠の0 volumes 1–5, credited 原作 (“original work”) 百田尚樹 and 作画 (“art”) 須本壮一. The entrypoint states which volumes have been read. The intended corpus explains character decisions and development, directed relationships, who knows what and when, rank, role and whereabouts, who survives and who dies and by whose account, the time layers the work uses and the accounts through which the past reaches the reader, the war, units, people and events the pages depict, how the work frames them, ordinary life alongside war, Japanese military and period register, and page form, without importing the novel, the film, general historical knowledge, reception debates or outside summaries.

The design began from an expectation, taken from outside knowledge, of a wartime setting with naval aviation and possibly several time layers. The [first-volume review](audits/ETZ_FIRST_VOLUME_ARCHITECTURE_REVIEW_20261230.md) tested it on the pages of volume 01 and keeps the homes that serve it, with the changes recorded there (§8).

Two boundaries govern every layer. The historical-context boundary: named history on the page is page evidence of what the work depicts, never checked or corrected against the historical record; historical accuracy is out of scope; general historical knowledge is OUTSIDE_CONTEXT and frames questions only. The neutrality boundary: the corpus describes how the work frames war, duty, death, the state and memory, by which channel and with rival readings, and takes no side on them or on the work's politics.

This document is procedure. It states no literary finding and claims no character model and no approval beyond the reviews it links.

## 2. Evidence topology and artifact homes

The [source inventory](ETZ_SOURCE_INVENTORY.md) owns five witness aliases in one lane, witness verification, edition questions and source gaps. Each volume is a primary witness once it is admitted in order. Apparatus (covers, colour inserts, tables of contents, maps, charts and diagrams, character introductions, epigraphs, notes, afterwords, source credits, bonus pages, previews) stays component-specific; a map or diagram is a presentation layer with its own horizon, and a source credit records the work's claimed basis without admitting those sources.

The prose novel and the film of the same title, other adaptations, translations, serialization, outside summaries, reception and general history are excluded. If the owner later supplies the novel, it enters as a separate lane with new witness rows (for example `ETZ-NV-` aliases) and a cross-lane comparison gate that maps manga and novel units, records divergence as adaptation evidence and forbids merged claims until both lanes are admitted at the compared horizon. Until then the novel is the strongest contamination risk, because it can supply scenes, lines, motives or outcomes the manga presents differently or omits.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](ETZ_PERSON_RELATIONSHIP_LEDGER.md), [depicted history, accounts and page-form ledger](ETZ_HISTORY_ACCOUNT_AND_PAGE_FORM_LEDGER.md), [claim ledger](ETZ_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](ETZ_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity and affiliation, state, knowledge, whereabouts and vital-status, directed-edge, expression and qualification schemas. Affiliation records rank, unit and role as the page presents them at each horizon, because in a military setting position constrains choice and changes over time. Whereabouts and vital status carry their own fields because, in a war story, who is alive, missing or dead, and by whose account, can be expected to recur. Identity records whether a person is met directly or only through others' accounts at a given horizon, because a historical work may present some people chiefly through those who remember them.

The depicted history, accounts and page-form ledger exists because four things can be expected to recur in every volume and need retrieval together: what history the pages name and show, and through which channel; which time layer a scene belongs to and who tells it; what accounts of the past characters give, and how they agree or differ; and the page devices, including combat rendering and time-layer markers, that carry each depiction and disclosure. It also holds framing records, so that how the work presents war, death, duty and the state is captured with its channel and rival readings, and outside-context notes, so that any general historical knowledge an analyst used to frame a question is labelled and retrievable. The first-volume review keeps the time-layer and account schemas in full. Neither ledger replaces full prose. From volume 04 the history, account and page-form records of a volume stand in a file of their own, `ledgers/ETZ_HISTORY_ACCOUNT_AND_PAGE_FORM_V04.md` and so on, under the schemas of the history ledger, which keeps the controls, the cumulative indexes and the records of volumes 01 to 03. A new line of a contested event, sitting, pattern or time layer that was opened earlier stands in the file of the volume that brings it, and the cumulative index names every file in which a record goes on. The entrypoint lists each file.

**One fact, one home row.** A fact is recorded once, in the ledger that owns its kind; other tables cite that row and add only the field that is their own. A framing row needs a holder or a page device, a live rival reading and content that no account, state, edge or claim already holds. An action row needs an act with an outcome or a risk. The person ledger carries a current index, rewritten at each acceptance, with one line per principal person and one per contested event.

**Several tellers.** A time layer names the depicted place and time only; the teller is a separate field. When a second version of an event exists, or the deciding fact of a told event is unknown, a contested-event record sets the versions side by side, each with its teller, basis, words and drawing. No record says which version happened. The same kind of record holds a repeated conduct, or a judgement on one person, on which tellers differ in word, ground or place of view. Rows drawn from different tellers are never chained as one development. A drawing inside a telling that holds more than the teller says is marked so and is not a second witness.

`readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, account, framing and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; historical-context and neutrality boundaries; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, apparatus classes including maps, diagrams and source credits; excluded novel, film, adaptation, translation, summary, reception and general history; future novel lane and cross-lane gate defined |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](ETZ_ANALYTICAL_METHOD.md#current-unit-story-synopsis) with time layers and tellers named |
| 5.4 Infrastructure | Person, depicted-history/account/page-form and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7; real persons named on the page studied as the work's portrayals |
| 5.6 Specialists | §4–5; relationship, account, framing, depicted-war and page-form duties, earned homes |
| 5.7 Source route | Claim → reading/study anchor → volume/chapter/image/panel/balloon; outside-context notes routed separately |
| 5.8 Revision | Claim ledger; open questions, forecasts, earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Time-layer records, person ledger knowledge, affiliation, whereabouts and vital-status events, account records, ACCOUNT_ONLY versus direct presence, prospective method and REVEALED_NOT_NEW |
| 5.10 Contradiction | §6; witness, layer, teller and attribution checks precede reconciliation; conflicting accounts preserved; never resolved by the novel or by history |
| 5.11 Dependencies | §6; evidence stabilization, account reconciliation and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, first-volume review, account and disclosure reconciliation, boundary audit, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, question, forecast, account and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Rank, unit, role and orders | Affiliation events; action records; INSTITUTION claims | Position and discretion described as constraint, not as explanation | confirmed after volume 01, with manner of entry added |
| Knowledge, secrets and disclosure | Knowledge events; disclosure records; DISCLOSURE claims | Separate development from reader disclosure; who knows what when | initialized |
| Whereabouts, vital status and loss | Whereabouts and vital-status events | Who is alive, missing or dead, by whose account and at which horizon | initialized |
| Time layers | Time-layer records | Depicted time and telling time kept apart; recalled scenes dated to both | confirmed after volume 01; teller kept apart from layer |
| Accounts of the past | Account records; ACCOUNT claims | Teller, witness basis, motive, omission and agreement or conflict preserved; no harmonizing | confirmed after volume 01; sittings and contested events added |
| Depicted history (war, campaigns, dates, places, units, equipment, real people) | Depicted-history records; DEPICTED_HISTORY claims | What the work depicts and through which channel; never checked against history | initialized |
| Combat, flight and operations | Action records | What the page shows of manoeuvre, risk and outcome; technical claims as depiction | confirmed after volume 01; narrowed to acts with an outcome or a risk |
| Framing of war, death, duty, the state and memory | Framing records; FRAMING and ETHICS claims | Character view, narration and work stance kept apart; rival readings; analyst evaluation labelled | initialized |
| Outside historical knowledge used to frame questions | Outside-context notes | Labelled, retrievable, never evidence | initialized |
| What 0 names | Open question; LABEL_ONLY depicted-history or framing records | Referent established from pages only; outside association never a reading key | initialized as an open question |
| Open questions and forecasts | Claim ledger questions and predictions | Prospective freezes and adjudication; no hindsight or novel-informed foresight | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory; rank and kinship do not establish feeling | initialized |
| Ordinary life and low-stakes conduct | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register, script and ruby | Source-verified expression samples; lettering records | Military and period register across ranks and time layers; no performed voice | initialized |
| Page form, combat rendering, time-layer markers and page turns | Page-form ledger plus full prose | Edition-qualified formal account mandatory | initialized |
| Letters, diaries, orders and photographs within the story | Lettering and account records | Written records as channels with their own authors and limits | initialized |
| Recurring motifs and imagery | Linked exact instances and counterexamples | Patterns justified, not assumed | recurrence established; 51 patterns after volume 05 |
| Families, civilians and generations | Edges; vital-status events; framing records with the consequence and who bears it; INSTITUTION claims | Costs to civilians and families recorded from the first instance; a specialist only if independent recurring work emerges | initialized; recurrence established in all five volumes, so that a study or a bounded section is due |
| Death, violence, coercion and other harm | Material ETHICS claims and framing records | Minimal description; specialist only if independent recurring work emerges | recurrence established in 14 claims on depicted reasoning; a specialist only if the framing study cannot carry it |
| Historical, political and reception context | CONTEXT claims with external basis | May frame questions; never substitutes for page evidence, assesses accuracy or settles the work's stance | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Novel, film, adaptation, translation, summary claims | Excluded | Not applicable without a separate source lane and assignment | N/A |
| Historical accuracy | Out of scope | No finding is made | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent history and page reading

For each future authorized reading of a volume, the principal verifies the locked witness and the Japanese page-inspection route, inspects every image of the unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

**Reading in several contexts.** When a volume exceeds what one context can inspect, a chain of page-reading contexts and the integrating contexts carry the principal role together and are accountable as one principal. Where the notes of a volume exceed one context, each integrating context takes consecutive ranges, and a last one joins their drafts, confirms that the ranges cover every image, and answers for the whole reading. Every context that integrates, adjudicates, records or checks is given a load that stays below about 300,000 tokens and writes each part to its file before it reads the next. A context whose earlier material was cut back to a summary reopens the files for what it writes afterwards, and the transaction record names it. Each page context reads one consecutive range in order. The range ends at a chapter or scene boundary where possible and never divides facing pages. The context enters with the accepted state of earlier volumes and the frozen notes of earlier ranges. It receives no later range, end matter, sealed chapter list, specialist finding or review. Chapter titles on a contents page are recorded as apparatus and are not passed on before the chapters concerned. Its notes list every page opened with its review state, located observations, rival readings, open questions and forecasts, and they are frozen before the next range opens. The integrating context confirms that the ranges cover every image, reopens the pages on which decisive wording, attribution or form claims rest, and writes the reading. A finished range is not a completed unit and does not advance the high-water mark. The chain does not replace the specialist or the reviewer, whose contexts have held no principal role for this volume. The specialist receives a page range and the neutral facts established before it, without interpretation, and inspects the whole assigned sequence and its surrounding pages; a longer sequence is divided between specialist contexts. The reviewer also opens pages of its own choice outside the principal's and the specialist's lists. The principal gives every participant the writing rules of handoff contract §15. The transaction record names the pages each participant opened and the number of pages seen by one participant only. Frozen range notes stay in the evidence plane, and their material findings are carried into the transaction record, which may be a separate `checkpoints/ETZ_VNN_CHECKPOINT.md`.

The independent specialist has access to the same witness and the pages surrounding its assignment, up to its assigned horizon, and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential sequence in which the war is depicted or the past is recounted: a combat or flight sequence, an account of a death or a decision, an order given or refused, or a shift between time layers that reorients the reader. Compare how panel arrangement, aircraft and figure framing, motion rendering, time-layer markers, page turns and lettering produce the sequence against routine pages, separate what is shown from what a teller or document claims, and tie the proposed effect and its strongest rival to exact pages and a named person's action, knowledge or response. **Coverage of the volume by specialists.** Before any specialist starts, the main session draws the assignments from a neutral table of all scenes. An assignment follows whole scenes, with the pages that open and close them, and takes at most 12 pages, so that three images stay free for enlargements. Standing assignments are the most consequential sequence; the pages on which a teller first states a judgement of a person, with every basis given for it; any combat or named person shown without a teller; and ordinary conduct spread over the volume. One specialist closes by comparing the specialists' findings and opening pages none of them has seen. After the specialists and reviewers have finished, no run of more than ten story pages is left to the principal alone, and no claim rated HIGH rests only on pages that a single context has opened; a claim that fails this test is reopened by another context or lowered.

If adequate inspection finds no consequential sequence of that kind, the specialist records that result with the pages inspected and takes another dimension the volume warrants, such as directed relationships, knowledge and vital status, ordinary conduct or Japanese register; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether the novel, the film or an outside summary has supplied a scene, line, motive or outcome; whether general historical knowledge has supplied, corrected or dated anything on the page, or whether any statement about historical accuracy has entered; whether a teller's account is treated as the work's fact or one account is used to override another; whether a character's view or the narration has been promoted to the work's stance; whether the analyst's own moral or political evaluation appears as description, in either direction; whether an evaluative English label has replaced the work's Japanese term; whether detailed mechanical rendering is read as accuracy or endorsement; whether a recalled scene is dated to the wrong layer; whether a clue is credited as prospective after a later reveal or from outside knowledge; and whether Japanese wording, rank register, ruby or another character's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge, affiliation, whereabouts and vital states, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, prior exposure to the novel, the film and the period's history, pages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type, including apparatus such as maps, diagrams or source credits. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A group, unit, family or institution may earn its own study if group-level dynamics recur independently of individual edges. An accounts study may be earned once accounts of the past and their agreements and conflicts carry a sustained argument; a framing study may be earned once the work's presentation of war, death, duty, the state or memory recurs across channels enough to need one, and it states the strongest rival reading of the work's stance alongside its own. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, knowledge and disclosure, rank and role, whereabouts and loss, time layers and accounts, the war as depicted, the work's framing, ordinary life, Japanese register, and page form. The framing, form and account responsibilities are mandatory: how events are told, drawn and framed is exactly where outside history and outside politics most easily replace page evidence. They do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, an account versus what the page shows, a person in a later frame versus the same person in a recalled scene, orders and position versus a person's own choice, states produced by circumstance versus development, ordinary versus wartime context, actual development versus new disclosure, and counterexamples.

A real person named on the page is studied, if at all, as the work's portrayal; the study never assesses the historical person or the portrayal's accuracy.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal, knowledge, affiliation and vital state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters and people known chiefly through others' accounts. Record identity and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/ETZ_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness and edition basis before interpreting a discrepancy. Then verify source layer (speech, thought, caption, account, letter, diary, order or other document, ruby), teller, wording, attribution, time layer and frame. Distinguish heightened rendering, different context, a teller's partial, mistaken or self-serving account, deception, a difference between accounts that the work leaves standing, reader disclosure, self-presentation and genuine inconsistency. Never "correct" manga analysis from the novel, the film, general history, outside summaries or general knowledge of the work, and never resolve a conflict between accounts by appeal to any of them.

Production order: source binding and authorized OPEN run → volume 01 reading with synchronized person, history/account/page-form and claim state → first-volume architecture review → ordered readings of volumes 02–05 → semantic checkpoints after volume 03 and at the end of the supplied volumes → source completion audit → longitudinal reconciliation, including an account and disclosure audit that rereads knowledge, affiliation, vital-status, time-layer, account and question states at their own horizons → boundary audit → role-gap review → freeze of the first reading → second independent reading and its freeze → comparison of the two readings → qualification records and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate image and Japanese route, owner scope and OPEN state |
| Unit completion | Full causal and counterreading prose, page coverage, required updates and exit freeze |
| First-volume architecture review | Setting, time layers, account structure, chapter grammar, credited roles, military register controls and the referent of 0 (if any) checked against volume 01; affiliation, time-layer, account and action homes confirmed, revised or simplified with a recorded reason |
| Sequential completion | Actual authorized coverage; volume 05 as the latest supplied volume is not a completeness claim |
| Account and disclosure reconciliation | Knowledge, affiliation, vital-status, time-layer, account and question records and REVEALED_NOT_NEW tags checked against later disclosures without hindsight rewriting; conflicting accounts preserved; prospective clue credit audited |
| Boundary audit | Every depicted-history, action, framing and context claim checked for imported novel, film, history, reception or summary content, for any accuracy judgment, and for analyst evaluation presented as description; outside-context notes confirmed as labelled and non-evidential |
| Longitudinal reconciliation | Person, knowledge, affiliation, edges, expression, history, account, framing and page-form patterns and claims align to one horizon |
| Comparison of the two readings | Both readings frozen before either is seen by the other; every difference settled from the pages or kept open; both records preserved; prior exposure of each crew stated beside what it could have touched |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated; every ledger row and every sentence about an earlier volume on which a thesis of the study rests compared with its page again |
| Specialist convergence | Conflicting person/relationship/account/framing/formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; open questions resolved or legitimately bounded as unresolved; stance claims carry their rival readings |
| Final validation | Witness, causal/counterreading, novel/film/history/reception contamination, neutrality, edition, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: volume/witness/chapter horizon, time layer, situation and stakes, rank, unit and orders, whereabouts and condition, interlocutor, speech, behavior, inner presentation, account given or received, observer role and inference, knowledge state, locator, reading and claim route, Japanese status, counterevidence and limits. Monologue and heightened rendering are observation channels, not direct mind access. A subject known only through others' accounts is modeled, if at all, as those tellers' portrayals, with each teller's basis and motive. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, edition, exclusions and version. Separate disposition, developmental state, temporary condition and states produced by circumstance, with change-cause tags including REVEALED_NOT_NEW. A person in a later frame and the same person in a recalled scene are modeled as distinct horizons. A real person named on the page is modeled, if at all, only as the work's portrayal.

Rules use trigger + perceived stakes + current state + knowledge + rank and orders → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, Japanese register and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world place or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. The novel, the film, general history, reception and outside summaries cannot supply missing psychology, motives or events.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen, or known from the novel, the film or outside descriptions, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

EVOLVING since the mandatory [first-volume review](audits/ETZ_FIRST_VOLUME_ARCHITECTURE_REVIEW_20261230.md) of 2026-12-30, which confirmed or revised the setting-dependent homes (affiliation, time layer, account, action), the chapter grammar of the locator, the credited roles, the military and period register controls, the 0 question and the specialist default. Changes apply from volume 02; volume 01 rows stay as accepted, and its additions stand in a section of their own. The [semantic checkpoint after volume 03](checkpoints/ETZ_V03_SEMANTIC_CHECKPOINT.md) reviewed the design again; the changes of version 1.3 apply from volume 04. The [semantic checkpoint after volume 05](checkpoints/ETZ_V05_SEMANTIC_CHECKPOINT.md) and the [closeout audit](audits/ETZ_FIRST_CREW_CLOSEOUT_AUDIT.md) reviewed it once more, at the end of the supplied volumes; version 1.4 applies to the work after the first reading. Review again at source-earned structural boundaries, on any new source or edition (including a supplied novel lane), at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, account records, outside-context notes, open questions, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

<a id="two-independent-readings"></a>

**Two independent readings** of volumes 01–05 are planned. The neutral baseline is the foundation as it stands in the change that opens the lock; it contains no page finding. The second crew starts from a copy of that baseline without history. Until its own last volume is frozen it receives no reading, ledger row, checkpoint, claim, forecast, architecture revision, commit message or summary of the first. Any exposure is disclosed and removes independent credit for what it touched. Comparison begins only when both readings are frozen, keeps both records, and settles differences from the pages, not by majority or by which reading came first. The first crew's closeout names the homes and publication route of the second reading.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL one-lane manga architecture; historical-context and neutrality boundaries; affiliation, time-layer, account and action homes conditional on first-volume review; 0 held as an open question; novel, film, general history, reception and outside summaries excluded; future novel lane defined; no narrative claims |
| 1.1 | 2026-12-30 | Repairs from the [independent foundation review](audits/ETZ_FOUNDATION_REVIEW_20261230.md): reading in several contexts, costs to civilians and families, neutral wording on narrative structure, two independent readings; no page finding |
| 1.2 | 2026-12-30 | EVOLVING, from the [first-volume review](audits/ETZ_FIRST_VOLUME_ARCHITECTURE_REVIEW_20261230.md): teller kept apart from time layer, sittings and contested events, manner of entry, term table and list of the title's words, narrowed action and framing rows, one home row per fact with a current index, specialist coverage drawn from a table of all scenes |
| 1.3 | 2026-12-30 | From the [semantic checkpoint after volume 03](checkpoints/ETZ_V03_SEMANTIC_CHECKPOINT.md): integration of a volume divided over several contexts with a limit on the load of each, a history file for each volume from volume 04; no requirement lowered |
| 1.4 | 2026-12-31 | From the [semantic checkpoint after volume 05](checkpoints/ETZ_V05_SEMANTIC_CHECKPOINT.md) and the [closeout audit](audits/ETZ_FIRST_CREW_CLOSEOUT_AUDIT.md): the second reading and the comparison of the two named in the order of production and among the gates, rows on which a study rests compared with their pages again, three lines of the matrix brought up to date; no requirement lowered |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, monographs, relationship, account, framing and formal studies and models use DEEP_SYNTHESIS. The boundary audit, final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified STILL_IMAGE and Japanese TEXT access owns readings and cumulative state. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only; the volumes that the entrypoint names as read were read under the active run.

Transfers carry full artifacts with exact base and hashes, source and edition horizon, actual inspection state, open questions and debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, history/account/page-form and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
