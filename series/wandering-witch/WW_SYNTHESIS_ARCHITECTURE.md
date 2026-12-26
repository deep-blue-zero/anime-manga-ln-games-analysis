---
title: "Wandering Witch — Synthesis Architecture"
artifact_id: WW_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
version: "1.4"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: WW-INITIAL
authority_scope: "INITIAL architecture rules and attributed source metadata only; no literary findings"
source_boundary: "Design boundary: Japanese main volumes 01–25 plus separate 2014 Upper and Lower editions; this document admits no narrative and records no findings"
created: 2026-11-07
last_updated: 2026-12-11
architecture_lifecycle: INITIAL
recommended_reasoning_class: PREMIUM_QUALITY_FIRST
---

# Wandering Witch synthesis architecture

## 1. Purpose, authority and governing question

The core design problem is **local integrity versus cumulative interpretation**. A future reader must preserve a local narrative's causal, linguistic, relational and ethical argument while testing how the numbered corpus connects, varies or refuses to unify such arguments. This design does not assume that the unread work actually has one stable episodic form or one consistently reliable narrator.

The source planning boundary is Japanese main V01–25 plus two separately cataloged 2014 original editions. Admission, lock and run state are recorded only in the [current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md), which is the single present authority route; the [method](WW_ANALYTICAL_METHOD.md) governs source-facing reading. INITIAL canonical authority covers these rules and attributed metadata only. Owner approval of this architecture, owner acceptance of findings and literary/model readiness remain unclaimed.

The [initiation policy](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [generic architecture](../../governance/analytical-methods/GENERIC_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE_TEMPLATE.md), [reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md), archive policy and long-series/handoff contracts retain their respective authority. No local convention overrides them.

## 2. Distinct source lanes and evidence precedence

The main numbered witnesses form the proposed anchor reading lane. Exact inspected Japanese text, within a locked witness and authorized boundary, supports literary claims; inventory and historical audit metadata support only source/provenance claims.

The 2014 Upper and Lower editions form a separate editorial-history lane, currently unadmitted. Neither title similarity nor an older publication date proves passage correspondence, causal continuity or an authorized prequel reading. Original Lower is not main V01. A future comparative study must establish an actual crosswalk and preserve unmatched/revised material. A comparison never backfills, completes or resolves main-lane state. Its findings are recorded in `EDITION_COMPARATIVE` mode with both witnesses named, and main-lane rows, ambiguities and open endpoints stay exactly as the main lane left them.

Illustrations and paratext have their own component and modality boundaries. An image can disagree with a narrated account without automatically resolving it. Archived alternative copies remain provenance witnesses; the manifest's equivalence findings are historical assertions, not fresh byte/content certification. *(Dated note, 2026-12-11: a member-by-member byte comparison has since been made and is recorded as `WW-ER-0001` to `WW-ER-0005` in the source register. It establishes text identity and one differing image per pair; it inspected no image. The archived copies stay unadmitted.)* Adaptations, later acquisitions and secondary sources have no automatic admission.

The source register ranks an observed present listing for current presence, a locked receipt for byte identity, an actual inspected component for content, and a reviewed full reading for interpretation. A contradiction in the manifest is retained at the layer where it occurs. No convenient summary field can certify all underlying historical notes.

## 3. Artifact responsibilities and topology

The foundation files and the local descriptor exist from initialization. The other homes below are explicit designs that come into being only when real work fills them; none is an empty directory or a claim of completed work.

| Class | Responsibility | Home and creation condition |
|---|---|---|
| Current map | Authority, source/lock state and next permitted operation | Existing current entrypoint |
| Method and architecture | Source inspection and future output acceptance / accumulation and role convergence | Existing governing pair |
| Source/edition register | Identity, version, coverage and metadata discrepancy | Existing [source register](SOURCE_AND_EDITION_REGISTER.md) |
| Story/disclosure/recurrence atlas | Local units, sequence relations, knowledge and cautious cross-unit links | Existing [atlas](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS.md) |
| Persona/relationship/voice ledger | Subjects, self-presentation, directed ties and ordinary controls | Existing [persona ledger](PERSONA_RELATIONSHIP_AND_VOICE_LEDGER.md) |
| Evidence/argument/revision register | Locators, locally bounded theses, cross-series claims and version history | Existing [argument register](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER.md) |
| Boundary/synthesis register | Atomic closeout, freeze, role gaps, handoff and stage decisions | Existing [boundary register](READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md) |
| Full volume readings | Developed local-unit arguments plus cross-unit implications at that boundary | Future `readings/WW_MAIN_Vnn_READING.md`, only after authorized inspection |
| Volume register annex | Unit-local register rows as they stood at the volume boundary, frozen with the reading | `registers/WW_MAIN_Vnn_REGISTER_ANNEX.md`, written by that volume's transaction (§5.2) |
| Transaction dossier | Transaction record, each independent contribution in full, and the reconciliation | `transactions/WW-TX-00nn/`, written by that volume's transaction (§5.2) |
| Checkpoint | Frozen reconciliation at a selected admitted boundary | `checkpoints/WW_CP_nn_CHECKPOINT.md`, at the cadence the run sets |
| Focused local-unit study | A substantial question exceeding a volume reading without duplicating it | Future `studies/local/<unit-id>_<question>.md`, only when earned |
| Recurrence/form/ethical study | Compare selected units with explicit selection, variation and counterinstances | Future `studies/patterns/<question>.md`, commissioned at role review |
| Character/relationship monograph | Sustained diachronic, relational, psychological, linguistic and formal interpretation | Individual portrait: `studies/subjects/WW-SUB-nnn_MONOGRAPH.md`, using the exact subject ID from the persona ledger. Relationship studies have their own home under `studies/relationships/`. |
| Edition comparison | Exact main/original alignment, changed and unmatched material, interpretive effects | Future `studies/editions/WW_2014_COMPARISON.md`, separately authorized |
| Continuous synthesis | Integrate the corpus, including irreducible local variation and competing interpretations | Future `synthesis/WW_CONTINUOUS_SYNTHESIS.md`, after convergence/readiness |
| Reconstruction and evaluation | Conditional time-indexed model and independently tested predictions | Future `reconstruction/<subject-id>/`, separate evidence/model/test roles |
| Historical generation/errata | Preserve displaced reasoning and corrections | Created only when real supersession exists, with explicit current routing |

There is no general obligation to write one character dossier per named person or one specialist file per theme. Distinct responsibility and sufficient evidence justify an artifact. Conversely, a compact tree does not justify compressing many local arguments into a generic series overview.

## 4. Capture-to-synthesis responsibility matrix

| Dimension | Required capture in full reading | Cumulative home | Destination and state |
|---|---|---|---|
| Source/version and component coverage | Locked receipt, actual inspected/excluded extent | Source register | Every derivative boundary; initialized |
| Local causal/formal integrity | Movement sequence, alternatives, conditions and closure/open outcome | Atlas local-unit records + argument register | Full reading first; focused study if warranted |
| Disclosure and chronology | Narrator/subject/reader positions, order constraints and withheld information | Atlas sequence and knowledge records | Form study / continuous synthesis; deferred |
| Local rules and situated ethics | Who states a rule, scope, enforcement, exceptions and evaluative positions | Atlas local-world records + argument register | Comparative domain/ethical study only if recurrence earns it |
| Recurrence and variation | Exact shared feature, identity evidence, differences, counterinstances and competing grouping | Atlas recurrence records | Pattern specialists; deferred, no automatic global rule |
| Persona and character development | Speech, behavior, interiority, reports, ordinary context and change cause | Persona ledger | Character monographs / later models; deferred |
| Directed relationship | A→B and B→A independently, knowledge, obligation, audience and resources | Persona ledger | Relationship study when independently useful; deferred |
| Japanese narrative/written voice | Exact words, speech act, recipient, narrator stance, alternatives and gloss limits | Persona ledger language records | Form/subject studies and written-voice model; deferred |
| Routine and negative opportunity | Mundane controls, actual options, absence versus observed refusal | Persona ledger | All subject/relationship arguments; required |
| Images/paratext | Actual inspection, placement, scope, disagreement and debts | Source coverage + argument evidence | Local reading; optional visual specialist only if justified |
| Earlier edition comparison | Verified aligned/unmatched passages and changed presentation | Source relation schema + argument register | Separate edition study after authorization |
| Competing readings/revisions | Strong rivals, discriminators, old/new formulations and evidence | Argument register | Every specialist and synthesis; mandatory |
| Role gaps, freezes and transfer | Full-output set, dependency review and acceptance conditions | Boundary register | All downstream commissioning and release gates |
| Reconstruction coverage/testing | Contextual evidence and absent scenarios; exposure boundaries | Persona ledger initially | Distinct future model/evaluator; NOT_ASSESSED |

The atlas holds relations between arguments, not replacement summaries. The persona ledger holds evidence routes, not a final personality. Specialists must retrieve complete readings and primary evidence before promoting a cross-series claim.

## 5. Sequential accumulation: local, volume, checkpoint

The prospective reading unit is a verified volume, with finer chapter/section frontiers. The local analytical unit is established from the text rather than presumed from the table of contents. Both identities are stored, so a local question can continue across a boundary without forcing premature closure.

Within an authorized unit, preserve a complete local analysis before using it as evidence of a series pattern. At volume closeout, assess how units are arranged and what the arrangement changes: juxtaposition is evidence of organization, not proof of chronology or a shared moral. Record both recurrence and purposeful variation as hypotheses with counterexamples.

An accepted transaction includes the full reading and synchronized source, atlas, persona, argument and boundary registers. The same commit advances the entrypoint: the committed high-water mark and both next-operation fields. Checkpoint cadence is set in the authorized run before reading and can react to a major recurrence, narrator reclassification or source identity issue. Where the run schedules a review or a checkpoint after a volume, the next volume is not admitted until that review or checkpoint is committed. A checkpoint is written by a separately commissioned analyst from the complete readings, annexes and registers at that boundary, and an independent evaluator tests it before it is committed. It records monograph qualification under section 8 for every subject whose evidence may support a differentiated portrait, and it reviews the method and this architecture against what the readings exposed. A checkpoint freezes the source frontier, earlier prospective states, full arguments and open questions. It does not summarize away local units to save transfer space.

No unit may enter because the previous unit was finished. The run's explicit scope and the current lock govern admission. The current entrypoint is the only authority for them; other files hold receipts of what was decided and done.

### 5.1 Reading the local story before comparing it

For a separately authorized main-volume reading, the principal records the verified edition, admitted parts and disclosure frontier, then freezes incoming expectations before exposing any participant to their resolution. Keep the 2014 Upper and Lower witnesses outside a main-lane assignment. Verify each participant’s Japanese text access and any still-image access its claims require. The principal covers the full admitted volume and maintains the distinction between the end of a local story and the end of a volume.

An independent reader examines a local unit on its own terms before receiving the principal’s draft. Follow the focalizer’s Japanese presentation, the choices available to a supporting person, the actions the text actually depicts and what remains unknown at the ending. Return a located rival to any proposed moral or cross-unit pattern. A distinct reviewer selects revealing and contrary passages directly from the admitted witness, preferably before seeing the candidate. Test whether a similar name, image or role truly supports a recurrence edge, and whether the reading retains the local actor’s reasoning and the limits of the narrator’s knowledge. Record each context’s exposure. A later identification enters through a dated revision.

The principal uses the full local argument and its `WW-TX` record to reconcile each material contribution. Preserve locator, rival, critical finding, reason for adopting, qualifying, rejecting or leaving it open, and any atlas, persona or claim destination. Only the principal writes the shared transaction. Route interpretation from the reading class in section 11 and escalate a difficult chronology or identity dispute for the responsible role. Hold acceptance and frontier advance and record the blocker in the current map when independent source access or review cannot be achieved. Only an unusually bounded authorized unit can combine specialist and reviewer in one separate context, with a reason and source evidence for both functions under [topology section 4.1](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading). W7’s optional commissioning concerns later synthesis studies.

### 5.2 Standing reading configuration and physical layout

*Amendment of 2026-12-11, made before any narrative reading and based on completed source reconnaissance. It names the standing roles of section 5.1 and says where rows physically live. The responsibilities of section 4 and the fields of every record schema are unchanged. What changes is the physical home of unit-local rows, and two record forms are added to the cumulative registers: the index line and the subject state route.*

**Roles.** Roles are named by responsibility, never by provider or model.

| Role | Responsibility in every volume transaction |
|---|---|
| Run coordinator and transaction validator | Admission checks, assignments, mechanical verification of quotations and identifiers, repository validation, commits and the entrypoint. Contributes no interpretation and is not an analytical participant. Makes only mechanical repairs, each recorded in the `WW-TX` record |
| Principal analyst and analytical integrator | A separately commissioned context for each volume. Reads the whole admitted volume and inspects every image; writes the full reading, the volume annex and the cumulative register updates; reconciles every contribution; remains accountable for the canonical output |
| Local-story specialist | The independent reader of section 5.1: each local unit's conditions, causal chain, local rules and institutions, the choices open to supporting persons, ethical positions, open endpoints and a located rival reading |
| Character and relationship specialist | Psychology, agency and decision-making, self-presentation against conduct, directed relationships, ordinary-life evidence and personal preferences, with limits and counterexamples, for every person the volume develops |
| Narration specialist | Narrating position, focalization, disclosure order, withheld information and reliability judged act by act |
| Japanese language specialist | Register, politeness, address, sentence endings, ellipsis, irony cues, ruby and wordplay, for narration and for each speaker |
| Recurrence and continuity specialist | Chronology constraints, arrangement, identity and recurrence candidates against all admitted volumes, with counterinstances and tests of false recurrence; retests existing cross-unit claims against the new volume |
| Source-form specialist | Illustrations by actual still-image inspection, their placement and agreement with the prose, typography and paratext classification |
| Independent critical reviewer | Selects revealing and contrary passages from the witness before seeing the candidate; then tests the candidate's material claims, attributions, locators, knowledge boundaries and anything lost in integration, and tests at least one low-salience unit in full |

Assignments follow what the volume's stories actually need. A targeted specialist is added when a local story needs one. The local-story specialist, the recurrence and continuity specialist and the independent critical reviewer are never dropped for a full volume. Another standing role is dropped only when the volume holds no material for it, and the `WW-TX` record states the evidence for that. No participant produces findings for a dimension the source does not support; a scoped statement that nothing was found is a valid return. A full volume is never eligible for the reduced configuration of [topology section 4.1.2](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading).

The order of work protects independence. First passes by the principal, the specialists and the reviewer's source-first selection are written before any of them sees another's interpretation. The principal then integrates the contributions, the reviewer tests the integrated candidate, and the principal disposes of every review finding. Only the principal writes shared analytical state during a transaction; the coordinator writes the entrypoint and mechanical repairs after the principal has finished.

**Scale.** Reconnaissance measured about 3.2 million characters of main-lane text across the twenty-five volumes, front and back matter included. If every unit-local row lived in the five cumulative registers, those files would outgrow one working context well before the terminal boundary, and every later reading would have to load them whole. Unit-local rows therefore live in a **volume register annex** that is frozen at closeout as the `PROSPECTIVE_AT_BOUNDARY` state. The five cumulative registers remain the canonical homes of section 4. They route to every annex row, hold in full every record that rests on more than one unit, and own all revisions.

Routing is complete by rule. Units, rules, endpoints, directed ties and claims each have their own index line. State, voice and ordinary-opportunity rows are routed through the subject they belong to: every subject with any annex row has an identity row and a route entry for each volume, whether or not the subject ever returns. Coverage, knowledge and evidence rows are routed by volume to their annex table, and individually through the unit, claim and subject rows that cite them.

| Record family | Volume annex, frozen at the boundary | Cumulative register, mutable current view |
|---|---|---|
| `WW-COV` | Full component coverage table | Coverage summary per witness, routed to the annex table |
| `WW-U` | Full local-unit rows | One index line per unit, routed to annex and reading |
| `WW-K` | Full rows for the volume | Route by volume to the annex table |
| `WW-LW` | Full rows for the volume | One index line per rule; routes only |
| `WW-OE` | Open endpoints as they stood at the boundary | One index line per endpoint with its current state (`OPEN`, `PARTLY_ADDRESSED` or `CLOSED_BY_LATER_DISCLOSURE`) and routes to the `WW-R` rows that changed it |
| `WW-T`, `WW-X` | A boundary-state copy of each row that relates units of this volume | Full rows |
| `WW-SUB` | None | Full identity rows, one for every subject with any annex row |
| `WW-PS`, `WW-V`, `WW-OP` | Full rows for the volume | Routed through the subject state route of the subject they belong to |
| `WW-REL` | Full directed-tie rows at the boundary | One index line per directed tie for each volume in which it has rows |
| `WW-E` | Full evidence rows | Route by volume to the annex table, with the identifier range used |
| `WW-C` | Claims that rest on one unit, whatever their scope class | Claims that rest on more than one unit, in full; one index line per annex claim; the full row of every revised version |
| `WW-R`, `WW-D`, `WW-F` | None | Full rows |
| `WW-MC` and monograph qualification rows | None | Full rows, in the persona ledger |
| `WW-WV`, `WW-ER`, `WW-SD` | None | Full rows, in the source register |
| `WW-TX`, `WW-CP`, `WW-DEP`, `WW-RG`, `WW-HO`, `WW-GR` | None | Full rows, in the boundary register |

Cases the table does not settle by itself:

1. A subject, relationship or form claim that rests on one unit lives in the annex and is indexed.
2. An edition-comparison claim, or another scoped claim that is not unit-local, lives in the cumulative register in full.
3. When a claim frozen in an annex is revised, the full row of the new version is written in the cumulative argument register beside its `WW-R` row.
4. Cross-unit scope and later identity disclosure are never free text in an index line. They exist only as a `WW-X` edge, a `WW-C` claim that rests on more than one unit, a `WW-K` row in the later volume's annex, or a `WW-R` row.
5. A `WW-T` or `WW-X` row that relates two units of the same volume is written in full in the cumulative atlas, and its state at the boundary is copied into that volume's annex so that it is frozen with the reading.
6. A local unit that continues across a volume boundary keeps the identifier of the volume where it began. The later annex adds a continuation row that cites it.
7. Rows created at a checkpoint or a later gate live in the cumulative registers; the checkpoint document holds the frozen copy.

A later correction never edits a frozen annex or reading. It is a `WW-R` row that names the annex row it revises, and the cumulative index line then points to the revision.

**Subject state routes.** For each subject the persona ledger keeps a subject state route: an append-only, dated list with one entry for each volume in which the subject has rows. An entry gives the annex row identifiers (`WW-PS`, `WW-V`, `WW-OP`, `WW-REL`), the state boundary they belong to, and the rival causes left open. It contains no trait wording that is not itself a routed row or claim. It is a route, not a portrait; the integrated portrait of a person is the monograph of section 8. Before any participant writes a new state row, tie, identity link, recurrence edge or cross-unit claim about a subject who already has a route, the routed annex rows and reading subsections are opened and read, and the `WW-TX` record says so.

**Acts that create recurrence.** The prohibitions of section 6 are applied at the acts through which a false recurrence would enter the record.

1. Reusing a subject identifier is an identity claim. A `WW-SUB` identifier is written against a person in a new unit only with a recorded identity basis from that unit's own text. Without one, a new provisional identifier is allocated together with a `POSSIBLE_SAME_REFERENT` edge. This holds for the narrating position too: who narrates a unit is established from that unit, not assumed from the title or from neighbouring units.
2. Changing an edge to `SAME_REFERENT_CONFIRMED` or `SAME_EVENT_RETOLD` requires a `WW-R` row, evidence whose quotations are `EXACT_VERIFIED`, a recorded disposition of the rival grouping, and the independent reviewer's disposition. It is never made in a transaction that lacks the recurrence and continuity role.
3. A local rule gains wider scope only as a `WW-X` edge or as a `WW-C` claim that rests on more than one unit, with its selection rule, counterinstances and rival.
4. If two identifiers prove to name one person, or one identifier two, both identifiers remain. The merge or split is a set of `WW-R` rows naming every affected annex row.
5. The same rules bind longitudinal reconciliation at W3 and every later stage. A promotion made outside a volume transaction needs its own independent review.

**Identifier blocks.** Each volume owns a block of 300 numbers in every four-digit record family, so that identifiers can be assigned without loading earlier annexes. Volume *v* uses `v×300+1` through `(v+1)×300`: V01 uses 0301–0600, V02 uses 0601–0900, V25 uses 7501–7800. The formula is the same in every family. Numbers 0001–0300 belong to the foundation. Numbers 7801–8000 are a shared overflow range: a volume that exhausts its block in a family takes the next free overflow number in that family, and each such row names its volume. Numbers 8001–8999 belong to work outside volume transactions: gates W3 to W9, studies, monographs, and an edition comparison if one is ever authorized. Numbers 9001–9999 belong to checkpoints. If the overflow range is exhausted in any family, the run stops and this rule is amended before another row is written. Identifiers are never renumbered or reused.

`WW-SUB` is allocated in sequence from the persona ledger and continues with four digits after 999. `WW-TX-00vv` names the transaction of volume *vv*; a repeated transaction for the same volume takes a letter suffix. `WW-CP`, `WW-GR`, `WW-HO` and `WW-MC` are allocated in sequence and are not volume-blocked. `WW-WV` numbers are allocation identifiers, not volume numbers: 0001–0025 are the first versions of the twenty-five main witnesses, 0026–0899 are reserved for later versions of main witnesses, and every other lane uses 0900 upward. The 2014 editions never receive a volume block or a main witness number.

**Authority metadata of run artifacts.**

| Artifact | `artifact_type` | `status` | Mutability |
|---|---|---|---|
| Volume reading | `deep_reading` | `canonical` | Frozen at closeout |
| Volume register annex | `volume_register_annex` | `canonical` | Frozen at closeout |
| Transaction record | `reading_transaction_record` | `canonical` | Frozen at closeout |
| Preserved contribution | `independent_contribution_record` | `draft_noncurrent`, with `do_not_use_as_current_authority: true` | Preserved as written; never promoted |
| Checkpoint | `checkpoint` | `canonical` | Frozen |
| Character monograph | `character_monograph` | Per section 8 and initiation section 5.5.1 | Revised by successor or erratum |

Only the volume reading carries a sequential-reading type, so the repository's admission gate sees each reading as a reading and nothing else as one. Every committed artifact is free of local file paths, session identifiers, credentials and private source identifiers. Quotation is brief everywhere, in annex rows and contributions as much as in readings: a phrase or a sentence as an anchor, never a passage.

**Transaction dossier.** `transactions/WW-TX-00nn/` holds `WW_TX_00nn_TRANSACTION_RECORD.md` and a `contributions/` directory. The record identifies each context, the files each participant was given, its assignment, exposure and actual inspection, and gives every material finding with its locator, rival, critical finding and the principal's reasoned disposition. It includes a local-unit coverage table: one row per local unit and one column per element of the full local argument in method section 9 (conditions; persons and roles as known; causal chain; narration; language; relationships; strongest rival; unresolved ending), each cell routing into the reading. An empty cell is a visible defect unless the record states why the element is absent from that story. Each independent participant's complete contribution is preserved beside the record as a noncurrent record, so that reasoning dropped or disputed in integration stays recoverable. A contribution is never current authority: the reading and the registers carry what was accepted. The `WW-TX` row in the boundary register routes to the dossier.

## 6. Temporal, epistemic and continuity model

The state key combines `source lane + witness version + admitted frontier + local-unit disclosure position + story/travel-time constraints + narrator/focalizer + subject information + context/role/resources + directed relationship`. Unknowns are explicit. An edition-comparative interpretation has its own mode and paired witnesses.

Keep `PROSPECTIVE_AT_BOUNDARY`, `RETROSPECTIVE_WITHIN_ADMITTED_BOUNDARY`, `EDITION_COMPARATIVE` and `UNRESOLVED` distinct. A later account can identify an earlier figure or reinterpret an ending without granting earlier reader/subject knowledge. Preserve source-required anonymity and the exact point of disclosure.

Recurring names, locations, roles or motifs have separate relation types. “Same name,” “same referent,” “analogous function” and “same event retold” require different evidence. A local convention does not become a universal world rule merely because another setting has a similar feature. A change in self-presentation may be audience-dependent performance, new knowledge or newly disclosed continuity rather than character growth.

Chronology uses relative constraints where dates are unavailable. Preserve multiple feasible orderings when underdetermined. Publication/edition order never substitutes for travel chronology.

## 7. Contradictions and revision

Classify apparent conflict as source identity, stale audit metadata, edition revision, chronology/disclosure, narrator/report reliability, subject ignorance, audience/persona, local-rule scope, analyst disagreement, missing evidence or possible textual inconsistency. Keep multiple explanations live until evidence distinguishes them. The current source audit discrepancy belongs to provenance, not fictional unreliability.

Use `PRESERVE / STRENGTHEN / REVISE / DOWNGRADE / REJECT / OPEN`. Store old and new formulations, source/epistemic boundary, evidence, counterevidence, rival disposition and dependencies. A recurrence thesis revised at Vn does not rewrite the earlier local reading's valid uncertainty.

Dependency review checks the atlas edge, local argument, subject state, language inference, specialist and model separately. A source correction may affect some but not all. Preserve nonaffected interpretation; do not use “revision” as a pretext for wholesale compression.

## 8. Specialist and monograph readiness

A local-unit study is warranted when its causal/formal or evaluative problem needs sustained treatment beyond the source-facing reading. It must contribute an independent question, not a polished duplicate. A recurrence study needs a stated selection rule, diverse instances, counterinstances and plausible alternative groupings; it cannot stand on a few memorable examples.

By W5, assess every person whose admitted evidence supports a differentiated portrait, including a supporting figure in a single local story. The persona ledger's monograph qualification register records the stable `WW-SUB-nnn` identity, lane/witness and assessment boundary, decision, rationale and gaps, reassessment trigger and the §3 portrait path when the document exists. Aliases keep the same path for a confirmed subject. Keep unresolved cross-witness identities separate until the evidence establishes a match. Reassessments append to the register and identify the portrait revision that served that boundary. A qualified person creates a production obligation. Review the portrait for independent usability and fidelity under [initiation section 5.5.1](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard), reassess when material evidence changes, and record any outstanding obligation at W8 and release. The monograph integrates the subject's narration/presentation, actions, language, development and literary role. A relationship study handles directional and systemic issues that cannot be responsibly owned by either monograph alone.

Potential specialists include narrative self-presentation, ordering and local-world variation, if evidence warrants them. They are **anticipated responsibilities**, not findings or mandatory empty directories. The role-gap review decides whether independent specialists are needed and records an evidence-based rationale if full readings and a qualified synthesis can discharge a role without a separate study.

The edition-comparison study is separately scoped because comparing a revised passage is not a sequential main-volume reading. It records omissions and unmatched material as carefully as matches. No official-history or authorial-intent conclusion can rest on title metadata alone.

## 9. Reconstruction as a distinct derived layer

Reconstruction is intended for source-established recurring or sufficiently evidenced subjects, not automatically for every local participant. No model exists and readiness is NOT_ASSESSED. Character discovery and global capability registry outputs belong to designated agents, not this bootstrap.

A future dossier separates evidence/retrieval, operational policy model and independent test record; any monograph remains its own literary artifact. Its identity is `subject@lane/witness-boundary/state`, with known/excluded sources and narrator/subject knowledge limits. Earlier-edition evidence never trains a main-lane model.

Descriptive coverage spans twelve responsibilities: values/goals; appraisal/threat; motives/conflicts; knowledge/errors; attention/reasoning; affect/regulation; disposition/state distinction; directed relations; persona/role/audience; action repertoire/inhibitors; written Japanese voice; development/exceptions. Record evidence density and missing contexts without self-awarded readiness letters.

A policy includes trigger, stakes, current state, response family, inhibitors/overrides, exceptions, support, counterevidence, rivals and falsifier. Each projected response records confidence, distance from observed contexts/relationships/states, and an abstention or multiple-plausible-responses rule where the requested situation lacks adequate support. Separate direct speech, behavior, narrated interiority, reports, role/observer presentation and inference. Use OBSERVED, CANDIDATE_POLICY and PROMOTED_POLICY; repetition alone does not promote a policy if contexts are homogeneous.

Test scenario families, when evidence permits, include ordinary interaction, pressure/conflict, incomplete or false information, changed recipient/relationship, role/audience shift, and a consequential practical or ethical choice. Written voice testing distinguishes decision fidelity from linguistic surface. If a subject lacks adequate scenarios, keep the model restricted or uncommissioned.

Freeze genuinely held-out predictions before source exposure, with author/evaluator roles separated and latent familiarity disclosed. Once exposed, use `RETROSPECTIVE_CONSISTENCY_TEST`; it is useful but not prospective validation. An independent evaluator records SUPPORTED, PARTLY_SUPPORTED, CONTRADICTED, NO_DIAGNOSTIC_OPPORTUNITY, CONFOUNDED or UNRESOLVED. Include diagnostic perturbations, decoys, negative controls and baseline comparisons when meaningful. Denominators and confounds stay visible; no invented accuracy percentage.

Synthetic speech and scenario outputs are labeled derived test objects. They cannot become primary quotations, evidence rows, canonical characterization or independent corroboration. A persuasive monograph does not certify a model's predictive scope; independent assessment does not retroactively turn speculation into canon.

## 10. Distinct gates

| Gate | Separate acceptance responsibility |
|---|---|
| W0 Foundation review | Source discrepancy retained, edition lanes sound, all sixteen duties and initialized operational schemas |
| W1 Admission/run authorization | Selected witnesses/capabilities verified, bounded owner scope and OPEN precondition |
| W2 Sequential completion | Full source-facing readings and component accounting accepted at the selected boundary |
| W3 Longitudinal reconciliation | Local-unit, recurrence, chronology, persona/relationship and voice histories reconciled without erasing local differences |
| W4 Evidence/claim stabilization | Central retrieval tested; rival readings retained; consequential revisions propagated |
| W5 Character/specialist readiness | Role-gap and coverage audit determines adequate inputs, missing work and justified independent study scopes |
| W6 Specialist/monograph completion | Complete developed outputs returned with evidence, limits and conflicts |
| W7 Specialist convergence | Cross-study conflicts and dependencies reconciled or retained; no-specialist choice requires explicit evidence-based rationale and assigned role coverage |
| W8 Integrated synthesis readiness | Full local arguments and specialist inputs available; scope, state and unresolved debts adequate for commissioning |
| W9 Continuous synthesis acceptance | Sustained integrated interpretation explaining connection and variation, not a list of lesson summaries |
| W10 Reconstruction evaluation | Independent held-out assessment for each model/scope, separate from literary readiness |
| W11 Final validation | Actual final files checked for source routes, authority, depth, name/reference clarity and unclosed obligations |
| W12 Release/freeze | Defined immutable corpus and limits, current routing, preserved history and designated integration acceptance |

Source-complete is not synthesis-ready. A partial main-boundary release is not full-work completion; an edition comparison can remain deferred without pretending its questions were answered. Genuinely unresolved interpretation may survive release with explicit limits; absent required evidence cannot masquerade as resolved uncertainty.

## 11. Execution and full-output handoff

Use SUBSTANTIVE_ANALYSIS for future readings and interpretive ledger updates, DEEP_SYNTHESIS for checkpoints/specialists/monographs/models/adjudication, and PREMIUM_QUALITY_FIRST for architecture and continuous integration where false recurrence or edition conflation would propagate widely. Mechanical hashing is ROUTINE_FAST; settled locator mapping is BOUNDED_STANDARD. Follow the live [reasoning policy](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md) without hard-coding a product label as authority.

The [long-series protocol](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) prefers source-capable local sequential work and synchronized registers, fresh adequately supplied synthesis sessions and a designated integrator. This local metadata-only design does not assert primary-source transport, extraction or inspection capability. Verify transport, processing, TEXT/STILL_IMAGE inspection, interpretation and persistence separately under the [capability policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md).

A [handoff](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md) transfers full exact files and digests, base snapshot, authority, witness/admission/knowledge boundary, role assignment and unresolved obligations. Include complete local readings and competing arguments; a synopsis is navigation only. Returned work includes complete outputs and a change/evidence manifest. The integrator checks base/candidate/current drift, retrieves consequential evidence and assesses preserved depth. One mutable owner per shared register applies; parallel specialists can own distinct files against a frozen input.

## 12. Extension, freeze and all sixteen duties

A later main volume extends the inventory, not an authorized run. An earlier-edition or adaptation expansion requires explicit source ranking, continuity and modality decisions. Add infrastructure only when recurring evidence creates a distinct responsibility; migrate schemas with an explicit mapping and backfill the affected admitted evidence proportionately. Do not replay the full corpus merely to populate a new table.

Current cumulative views are mutable, with append-only revision history. Accepted prospective readings and checkpoint snapshots are frozen. Later corrections use linked errata or superseding current artifacts with reciprocal authority metadata. Create a historical container only when genuine prior reasoning exists; preserve complete displaced arguments, not a compressed obituary.

| Initiation duty | Discharge |
|---|---|
| 5.1 Purpose/scope/generation/authority | §1 and current entrypoint |
| 5.2 Source model/ranking | §2 and source/edition register |
| 5.3 Sequential contract | §§5, 5.1 and 5.2 and method §§2,4–9; future plot-bearing reading output includes the [current-unit story synopsis](WW_ANALYTICAL_METHOD.md#current-unit-story-synopsis), respecting actual local-unit sequence, the declared volume/local boundary and independent edition horizons |
| 5.4 Cumulative infrastructure | §§3–4 and five initialized operational registers, with volume annexes under §5.2 |
| 5.5 Character/relationship synthesis | §8 and persona ledger |
| 5.6 Specialist domains | §§4,8, including explicit anticipated/earned distinction |
| 5.7 Deterministic retrieval | Method §3 with its locator grammar, the argument evidence schema, and the annex evidence table of §5.2 |
| 5.8 Revision vocabulary/history | §7 and versioned argument register |
| 5.9 Temporal/epistemic/continuity state | §6 and atlas schemas |
| 5.10 Contradictions | §7, including local-rule and edition alternatives |
| 5.11 Dependencies/integration | §§10–11 and boundary register |
| 5.12 Extension/backfill | §12 |
| 5.13 Distinct completion gates | §10, W0–W12 |
| 5.14 Stable reasoning classes | §11 and current execution profile |
| 5.15 Mutable/frozen/archive behavior | §§7,12, and the authority metadata table of §5.2 |
| 5.16 Entry/retrieval route | §1 and artifact topology in §3 |

Semantic review should test an apparently self-contained unit with an unresolved endpoint, a later recurrence that changes identity knowledge, a local rule mistaken for a universal rule, and an earlier/main edition difference. These are methodological stress cases, not invented events from the work. The design succeeds only if it can retain complete reasoning and uncertainty in each.

## 13. Revision history

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-11-07 | Initial architecture |
| 1.1 | 2026-11-13, metadata synchronized 2026-11-14 | Current-unit story synopsis added to the sequential contract |
| 1.2 to 1.3 | 2026-11-17 to 2026-11-18 | Section 5.1 on independent source reading and review; individual monographs keyed to stable subject identifiers; monograph qualification register |
| 1.4 | 2026-12-11 | Added section 5.2: standing roles, the volume register annex with its record-family mapping, subject state routes, rules for the acts that create recurrence, uniform identifier blocks, authority metadata of run artifacts, and the transaction dossier with its local-unit coverage table. Added the annex, dossier and checkpoint homes to section 3. Section 5 now includes entrypoint advancement in closeout and makes a scheduled checkpoint a condition of the next admission. The edition firewall in sections 2, 6 and 9 was made unconditional. Lock and run statements were moved to the entrypoint. Lifecycle stays INITIAL. The responsibilities of section 4, the record schemas' fields, the gates and the source lanes are unchanged; the physical home of unit-local rows changed and two record forms were added. Replaced sentences are kept verbatim in the project changelog |
