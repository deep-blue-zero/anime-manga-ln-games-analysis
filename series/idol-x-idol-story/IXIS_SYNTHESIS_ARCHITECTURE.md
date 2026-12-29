---
title: "IDOL x IDOL STORY! — synthesis architecture"
series: idol-x-idol-story
artifact_id: IXIS_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: IXIS-G1
version: "1.11"
status: canonical
authority_scope: "One-lane idol-manga longitudinal architecture and derived-use contract, stabilized at sequential completion"
source_boundary: "Run IXIS-RUN-20261228-V01-V12: Japanese collected volumes V01-V12; each volume admitted at its own frontier; see the entrypoint for the committed high-water mark"
canonical_home: series/idol-x-idol-story/IXIS_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: STABILIZED
governing_method: IXIS_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

IXIS-G1 is the single project at `series/idol-x-idol-story/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](IXIS_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded. The corpus's other idol projects keep their own roots and architectures; this project neither inherits from them nor feeds them, and comparison belongs in a separate study.

The source is the Japanese collected edition of ＩＤＯＬ×ＩＤＯＬ ＳＴＯＲＹ！ volumes 1–12, creator metadata 得能正太郎; the [entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md) records what has been admitted. The intended corpus explains character development, directed relationships within and around idol work, stage persona and offstage conduct, ordinary, school and working life, Japanese expression, page composition and narrative pacing, and depicted performance and idol work, without importing any adaptation, recording or other idol franchise.

This document is procedural authority; literary findings live in the readings, ledgers and studies it routes.

## 2. Evidence topology and artifact homes

The [source inventory](IXIS_SOURCE_INVENTORY.md) owns twelve witness aliases in one lane, witness verification and source gaps. The twelve volumes are primary witnesses, each from its own admission. Apparatus (covers, colour inserts, character or unit profiles, afterwords, bonus strips, guest pages, previews) stays component-specific. Adaptations, recordings, voice dramas, translations, serialization and the creator's other works are excluded; a second edition or lane would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](IXIS_PERSON_RELATIONSHIP_LEDGER.md) (with its [part 2](IXIS_PERSON_RELATIONSHIP_LEDGER_PART_02.md), persona records and samples), [strip-form and performance ledger](IXIS_STRIP_FORM_AND_PERFORMANCE_LEDGER.md), [claim ledger](IXIS_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](IXIS_BOOTSTRAP_REVIEW.md) and routing descriptor. The person ledger holds typed identity, state, knowledge, directed-edge, persona, expression and qualification schemas; persona records exist because the title makes idol work the declared subject and a public role distinct from private conduct is expected to recur. The form/performance ledger tracks page composition, depicted performance and idol-work events where present. If inspection shows no strip format, the ledger continues as a page-form ledger. Neither ledger replaces full prose.

`readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches and holds the [longitudinal reconciliation](checkpoints/IXIS_LONGITUDINAL_RECONCILIATION.md) at V12, whose §12 lists the errata to readings and checkpoints. `studies/` holds the earned studies of §5, one `IXIS_<subject>_MONOGRAPH.md` for each qualified person and, last, the [integrated synthesis](studies/IXIS_SERIES_SYNTHESIS.md). `reconstruction/` holds evidence maps, models and tests. `audits/` holds real reviews: the [source-completion audit](audits/IXIS_SOURCE_COMPLETION_AUDIT.md), the [readiness audit](audits/IXIS_SPECIALIST_READINESS_AUDIT.md), the [acceptance record](audits/IXIS_PORTRAIT_AND_STUDY_ACCEPTANCE.md) of portraits, studies and synthesis, the [convergence record](audits/IXIS_CONVERGENCE_RECORD.md), the record of the [final validation](audits/IXIS_FINAL_VALIDATION.md), and the four records of the freeze: [closeout](audits/IXIS_FIRST_PASS_CLOSEOUT.md), [manifest](audits/IXIS_EVIDENCE_MANIFEST.md), [handoff](audits/IXIS_SECOND_CREW_HANDOFF.md) and [neutral baseline](audits/IXIS_BLIND_CREW_BASELINE.md). Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, apparatus classes, excluded adaptations/recordings/translations and other idol works |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](IXIS_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, form/performance and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; relationship/unit, persona, page form (including any comic timing) and depicted-performance/idol-work duties; the four earned studies and what they carry are named in §5 |
| 5.7 Source route | Claim → reading/study anchor → volume/image/optional strip/panel/balloon |
| 5.8 Revision | Claim ledger; earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Person ledger knowledge and persona-awareness fields, prospective method and REVEALED_NOT_NEW |
| 5.10 Contradiction | §6; witness, layer, persona and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization and specialists precede full integration; the order of portraits, studies and convergence |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Knowledge and chronology | Knowledge-event fields | Separate development from reader disclosure | initialized |
| Directed relationships, units and rivalries | Independent edge events | Relational change and asymmetry mandatory | initialized |
| Stage persona and offstage conduct | Persona records plus expression samples | Public role versus private conduct, and who knows the gap | initialized |
| Ordinary, school and working life | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register | Source-verified expression samples | Written-expression interpretation, stage and offstage; no performed voice | initialized |
| Page composition and pacing, with strip form and comic timing where evidenced | Form/performance ledger plus full prose | Edition-qualified formal account mandatory | initialized |
| Depicted performance, lyrics and audience | Form/performance ledger plus full prose | Page-based performance account; no heard-sound or continuous-movement claim | initialized |
| Idol work: lessons, auditions, jobs, units, fans, rankings | Idol-work event records plus INSTITUTION claims | Account of the story's idol institutions from its pages | initialized |
| Running gags and motifs | Linked exact instances and counterexamples | Patterns justified, not assumed; Study 3 | active, recurrence established at V12 |
| Workload, appearance pressure, contracts, money, fan conduct and other ethics contexts | Material CONTEXT/ETHICS claims | Minimal description; a section of Study 2, no separate specialist | assigned at V12 |
| Real-world idol industry and genre context | CONTEXT claims with external basis | May frame questions; never substitutes for page evidence | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | opened as NOT_READY; eighteen tested models at V12, capability ungraded |
| Adaptation, recording, translation and other-franchise claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

The column "Initialization" records the opening of the project and what has changed since. The state of each dimension at sequential completion, with evidence, impact and repair owner, stands in the [readiness audit, §3](audits/IXIS_SPECIALIST_READINESS_AUDIT.md#s3). The samples of Japanese and of ordinary life, which that audit found thin after V03, have since been filled for V04 to V12, and Study 3 (§5) accounts for comic timing. Ordinary life stays thin for school before V05, for a whole day in the household and for the staff off duty.

### Independent strip and performance reading

For each future authorized reading of a volume, the principal verifies the locked witness and the Japanese page-inspection route, reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full page context and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential page-form, depicted-performance or stage-persona sequence: compare how the panel sequence, performance pages, reaction panels or the shift between stage and offstage presentation produce their effect against routine rendering, and tie the proposed effect and its strongest rival to exact pages and a named person's action, knowledge or response. If adequate inspection finds no consequential sequence of that kind, the specialist records that result with the pages inspected and takes another dimension the volume warrants, such as directed relationships, idol work, ordinary conduct or Japanese expression; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether comic exaggeration is being read as literal state, whether a depicted performance claim exceeds what the page shows, whether a persona is being read as private disposition or the reverse, whether another idol franchise, real-world industry knowledge or any adaptation has entered the reading, and whether Japanese wording or another character's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge states, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

Every participant's assignment carries the handoff contract's §15.2 name-evidence and §15.7–15.9 language, quotation and register requirements, without disclosing another participant's conclusions.

The volume's ledger-update manifest is the transaction record. Where it would overload the reading, it is a separate `checkpoints/IXIS_VNN_CHECKPOINT.md`. It lists participants, assignments, the actual separation of their contexts, access and horizon, pages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. An idol unit or group may earn its own study if group-level dynamics recur independently of the individual edges. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, stage persona and offstage conduct, ordinary, school and working life, Japanese expression, page form (including verified strips), and depicted performance and idol work. The form, performance and persona responsibilities are mandatory because the supplied comic is the only evidence of performance and the title makes idol work its subject; they do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

**Earned at V12.** The [readiness audit, §6](audits/IXIS_SPECIALIST_READINESS_AUDIT.md#s6) applies the tests above and earns four consolidated studies beside the portraits:

| Study | Carries |
|---|---|
| 1. [`studies/IXIS_DIRECTED_RELATIONSHIPS.md`](studies/IXIS_DIRECTED_RELATIONSHIPS.md), accepted | Directed relationships and rivalries, in chapters for the pairs that pass the test |
| 2. [`studies/IXIS_AUDITION_INSTITUTION_AND_KNOWLEDGE.md`](studies/IXIS_AUDITION_INSTITUTION_AND_KNOWLEDGE.md), accepted | Idol work and its rules, orders, colours and teams, money and contracts as shown, contexts of ethics, knowledge and chronology |
| 3. [`studies/IXIS_PAGE_FORM_AND_DEPICTED_PERFORMANCE.md`](studies/IXIS_PAGE_FORM_AND_DEPICTED_PERFORMANCE.md), accepted | Page composition and pacing, comic timing, gags and motifs, depicted songs, lettering, lyrics and audience |
| 4. [`studies/IXIS_EXPRESSION_PERSONA_AND_ORDINARY_LIFE.md`](studies/IXIS_EXPRESSION_PERSONA_AND_ORDINARY_LIFE.md), accepted | Japanese register across people, public role and private conduct, ordinary, school and working life |

No group or unit study, no study of a single pair and no separate study of ethics, chronology or the industry is earned. Decisions and development belong to the portraits. Each portrait brings its own Japanese and ordinary-life samples from V04 to V12, and Study 3 owes the account of comic timing. An addition to this list needs a review under §8.

The character argument retains self-report versus conduct, stage presentation versus private conduct, comic presentation versus persisting state, ordinary versus performance context, actual development versus new disclosure, and counterexamples.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal and knowledge state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At V12 thirty-eight people are assessed: twenty-one were found QUALIFIED_PENDING and seventeen DEFERRED_EVIDENCE ([list](audits/IXIS_SPECIALIST_READINESS_AUDIT.md#s5)). Each of the twenty-one has an accepted portrait and is COMPLETE_AT_BOUNDARY: [Mimi](studies/IXIS_MIMI_MONOGRAPH.md), [Ibuki](studies/IXIS_IBUKI_MONOGRAPH.md), [Aria](studies/IXIS_ARIA_MONOGRAPH.md), [Karin](studies/IXIS_KARIN_MONOGRAPH.md), [Kaede](studies/IXIS_KAEDE_MONOGRAPH.md), [Michiru](studies/IXIS_MICHIRU_MONOGRAPH.md), [Tsubasa](studies/IXIS_TSUBASA_MONOGRAPH.md), [Tsumugi](studies/IXIS_TSUMUGI_MONOGRAPH.md), [Yuri](studies/IXIS_YURI_MONOGRAPH.md), [Anon](studies/IXIS_ANON_MONOGRAPH.md), [Urara](studies/IXIS_URARA_MONOGRAPH.md), [Hibana](studies/IXIS_HIBANA_MONOGRAPH.md), [Koyuki](studies/IXIS_KOYUKI_MONOGRAPH.md), [Suzu](studies/IXIS_SUZU_MONOGRAPH.md), [Shuri](studies/IXIS_SHURI_MONOGRAPH.md), [Hitoe](studies/IXIS_HITOE_MONOGRAPH.md), [Ritsu](studies/IXIS_RITSU_MONOGRAPH.md), [Shiori](studies/IXIS_SHIORI_MONOGRAPH.md), [Monaka](studies/IXIS_MONAKA_MONOGRAPH.md), [Mei](studies/IXIS_MEI_MONOGRAPH.md) and [Otoboshi Tetsurō](studies/IXIS_TETSURO_MONOGRAPH.md). The portraits of Monaka and Mei are bounded by the pages on which they act. The character layer is complete at V12 ([acceptance record](audits/IXIS_PORTRAIT_AND_STUDY_ACCEPTANCE.md)); the seventeen deferred people stay deferred.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/IXIS_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness and render basis before interpreting a discrepancy. Then verify source layer (speech, thought, caption, lyric, stage presentation, profile), wording, attribution, chronology and frame. Distinguish comic exaggeration, different context, stage persona, reader disclosure, self-presentation, a fan's or rival's belief and genuine inconsistency. Never "correct" manga analysis from remembered adaptations, recordings, other idol franchises or real-world industry practice.

Production order: source binding and authorized OPEN run → ordered volume readings with synchronized person, form/performance and claim state → semantic checkpoints after volume 01, at source-earned structural boundaries (for example the close of a performance or unit arc) and at completion → source completion audit → longitudinal reconciliation → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze.

Within the stage of studies the order is this. Missing rows are entered before a text that rests on them is accepted. Portraits and Studies 2 and 3 depend on nothing further and may run side by side. Studies 1 and 4 may be drafted beside the portraits and are accepted only after comparison with the portraits of the people they treat. Convergence needs all four studies and all portraits, or a recorded reason for each that is missing; synthesis needs convergence; a reconstruction needs the accepted portrait of its person and stands outside the literary synthesis.

At V12 the gates up to and including specialist readiness are passed: [sequential completion](audits/IXIS_SOURCE_COMPLETION_AUDIT.md), [reconciliation](checkpoints/IXIS_LONGITUDINAL_RECONCILIATION.md), [readiness](audits/IXIS_SPECIALIST_READINESS_AUDIT.md). The stage of studies is complete: twenty-one portraits and Studies 1 to 4 are accepted, Studies 1 and 4 after comparison with the portraits. The gate of convergence is passed as well: the [convergence record](audits/IXIS_CONVERGENCE_RECORD.md) says what was compared, which conflicts were settled and how, which stay open, and what a synthesis may argue. The [integrated synthesis](studies/IXIS_SERIES_SYNTHESIS.md) was written after it and is accepted, with limits that the [acceptance record](audits/IXIS_PORTRAIT_AND_STUDY_ACCEPTANCE.md#synthesis) names; the reviews that §8 asks for before synthesis and before release stand [there](#architecture-reviews-at-the-end-of-the-first-pass). The final validation is passed with limits: the [record](audits/IXIS_FINAL_VALIDATION.md) gives the seven verdicts, what each leaves open, and what nobody has read independently. The freeze has been made: the [closeout](audits/IXIS_FIRST_PASS_CLOSEOUT.md) names the frozen state, its limits and its debts, and the [manifest](audits/IXIS_EVIDENCE_MANIFEST.md) every document in it. The other half of the last gate, integration by the proper route, is not recorded here.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate image/Japanese route, owner scope and OPEN state |
| Unit completion | Full causal and counterreading prose, page coverage, required updates and exit freeze |
| Sequential completion | Actual authorized coverage; latest supplied volume is not series completion |
| Longitudinal reconciliation | Person, knowledge, edges, persona, expression, form/performance and idol-work patterns and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person/relationship/formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded |
| Final validation | Witness, causal/counterreading, other-franchise and adaptation contamination, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. Eighteen persons have a [prediction register](reconstruction/IXIS_MIMI_PREDICTION_REGISTER_V10.md) at the horizon of V10, written from a packet without V11 and V12 and committed before the test. Each of these persons now has an evidence map, a bounded model at V12 and a validation record, which holds the outcome of that test and an audit of every rule. Rules changed after the test are untested in their present wording. The [coverage record](reconstruction/IXIS_RECONSTRUCTION_COVERAGE.md) brings the eighteen results together, names the limits of the test and the changes made after it, and says for whom and for what no model exists: three persons with a portrait, seventeen with a deferred qualification, and sound, song, dance, romance and unshown life for everybody. No capability is graded here.

Capture per subject and state: volume/witness/scene or strip horizon, situation and stakes, interlocutor or audience, stage or offstage context, speech, behavior, inner presentation, report, observer role and inference, knowledge state, locator, reading and claim route, Japanese status, counterevidence and limits. Comic rendering and stage presentation are observation channels, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + current state + context (stage or offstage) → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, persona, Japanese register and wording. No acoustic voice, singing or dance performance is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Other idol franchises, real-world idol stereotypes and any adaptation cannot supply missing psychology.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release. Material already seen is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, lyrics, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

STABILIZED since version 1.4, at sequential completion: the mature responsibilities are known, and a material change needs an explicit review because portraits and studies depend on them. INITIAL until then. At the first-volume checkpoint, before admitting volume 02, record how the observed layout and pacing affect locators, ledger fields and specialist assignments. Recheck at source-earned structural boundaries, on any new source or edition, at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL one-lane short-form idol-manga architecture; adaptations, recordings and other idol works excluded; no narrative claims |
| 1.1 | 2026-12-12 | Made strip and comedy analysis conditional on page evidence; clarified the first-volume format review. No source admission. |
| 1.2 | 2026-12-28 | Opening transaction after an independent foundation review (READY_WITH_LISTED_CHANGES): run state moved to the entrypoint; name-evidence fields, mandatory quotation translation, a spread locator and contributor writing requirements added; checkpoint home named. No duty changed. |
| 1.3 | 2026-12-28 | First-volume gate passed ([V01 checkpoint](checkpoints/IXIS_V01_CHECKPOINT.md#first-volume-gate)). Volume 01 is continuous-page manga: strip fields stay empty and the form ledger continues as a page-form ledger; locators and schemas need no change. For the rest of the run, two specialists (form/performance; character/register) and two critical reviewers work on each volume, participants return no findings by message, and quoted arguments are checked balloon by balloon on the cited page and the pages beside it. No duty changed. |
| 1.4 | 2026-12-29 | Review at sequential completion ([readiness audit](audits/IXIS_SPECIALIST_READINESS_AUDIT.md)). Lifecycle INITIAL to STABILIZED. All sixteen duties and the dimensions of §4 assessed; none MISROUTED. Four consolidated studies earned and named, twenty-one portraits due, homes and file names fixed, order of portraits, studies and convergence added to §6. Gags and motifs activated; contexts of ethics assigned to Study 2. Thin homes named with their repair owners. No duty removed and no ledger added. |
| 1.5 | 2026-12-29 | State of production only: ten portraits and Studies 2 and 3 accepted and linked, the acceptance record placed under `audits/`. No duty, dimension, study or gate changed. |
| 1.6 | 2026-12-29 | State of production only: the eleven other portraits and Studies 1 and 4 accepted and linked, the gate of studies passed. The person ledger divided into two files for its size; no row was lost, and wording changed only where the table of corrections (IXIS-PCR) says so. No duty, dimension, study or gate changed. |
| 1.7 | 2026-12-29 | State of production only: the portraits and studies compared with one another, with the reconciliation and with the entries of the ledgers; gate of convergence passed ([record](audits/IXIS_CONVERGENCE_RECORD.md)). The sentence of §4 on thin homes brought up to date. No duty, dimension, study or gate changed. |
| 1.8 | 2026-12-29 | State of production only: §7 names the eighteen tested models and links the [coverage record](reconstruction/IXIS_RECONSTRUCTION_COVERAGE.md). Synthesis stays the next gate. No duty, dimension, study or gate changed. |
| 1.9 | 2026-12-29 | State of production: the integrated synthesis accepted and linked, the gate of synthesis passed. The reviews before synthesis and before release entered below. The row on reconstruction in §4 names the tested models. No duty, dimension, study or gate changed. |
| 1.10 | 2026-12-29 | State of production: the final validation carried out and its [record](audits/IXIS_FINAL_VALIDATION.md) linked; three results of the review before release lowered or limited. No duty, dimension, study or gate changed. |
| 1.11 | 2026-12-29 | State of production: the first pass frozen; [closeout](audits/IXIS_FIRST_PASS_CLOSEOUT.md), manifest, handoff and neutral baseline linked. No duty, dimension, study or gate changed. |

### Architecture reviews at the end of the first pass

**Before the synthesis.** The review was made as part of the convergence, by duties, dimensions, conditional themes and absent specialists ([convergence record, §6](audits/IXIS_CONVERGENCE_RECORD.md#s6)). It had not been entered here, and is entered after the event. Its result was that no home was missing or misrouted, that the duty of the gates was satisfied in part because later gates were open, and that no further study was earned.

**Before release.** This review was made once the synthesis had been accepted. It asks three things.

*Does the synthesis carry the duties of §3?* The sections are those of the synthesis.

| Duties | Carried in | Result |
|---|---|---|
| 5.1 scope, 5.2 source model | §1, front matter | SATISFIED |
| 5.3 sequential output | §2 for the story, §14 for what was read; the volume arguments stay in `readings/` | SATISFIED |
| 5.4 infrastructure, 5.16 retrieval | §§1 and 14, links to the studies and records | SATISFIED |
| 5.5 character and relationships | §§5, 6 and 7 | SATISFIED |
| 5.6 specialists | Study 1 in §7, Study 2 in §§4 and 10, Study 3 in §9, Study 4 in §§8 and 11 | SATISFIED |
| 5.7 source route | Locators throughout; in the table of §5.1 they stand alone | SATISFIED |
| 5.8 revision | §§5.1 and 14, on the thesis that was given up | SATISFIED |
| 5.9 time, knowledge, continuity | End of §2, §§6.1 and 10.3; the calendar is left to Study 2 | SATISFIED |
| 5.10 contradiction | §1 for the order of authority, §12 for the rivals | SATISFIED |
| 5.11 dependencies, 5.14 reasoning, 5.15 states | §§1 and 14, front matter | SATISFIED |
| 5.12 extension, 5.13 gates | This document and the entrypoint. No extension is due; the freeze was open when this review was made (§6) | 5.12 SATISFIED, 5.13 PARTIALLY_SATISFIED |

*Does it carry the dimensions of §4?*

| Dimension | Carried in | Result |
|---|---|---|
| Decisions and development | §§5 and 6 | SATISFIED |
| Knowledge and chronology | §§2 and 10.3 | SATISFIED for knowledge; dates in Study 2 |
| Directed relationships, units and rivalries | §7, the group in §§7.5 and 8.4 | SATISFIED |
| Stage persona and offstage conduct | §8 | SATISFIED |
| Ordinary, school and working life | §11 | SATISFIED for ordinary life; school TOO_THIN here, as on the pages before V05, and carried by Study 4 and the portraits |
| Japanese speech and register | §§5.4 (本当は, "in truth") and 8.3 (大丈夫, "I'm all right"); speech towards different hearers and forms of address left to Study 4, as §13 says | PARTIALLY_SATISFIED here, SATISFIED with Study 4 |
| Page composition, comic timing, gags | §9 | SATISFIED |
| Depicted performance, lyrics, audience | §§9.1 and 9.3; lyrics only in passing (§§4.2, 5.1, 7.5) and carried by Study 3 | SATISFIED for performance and audience; lyrics TOO_THIN here |
| Idol work and its institutions | §§4.1, 8.4 and 10 | SATISFIED |
| Contexts of ethics, money, pressure | §§8.2, 8.4, 10.3 and 11.4 | SATISFIED for money, consent and pressure; the contract has one clause (§11.4); workload is not treated here and stands in Study 2, §12, hostile posts in the portraits of Urara and Karin; appearance TOO_THIN. It has no paragraph here or in Study 2, and what there is of it stands in Study 4 and in single portraits, among them those of Ibuki, Karin and Suzu. No argument rests on it; the repair belongs to the next revision of Study 2 |
| Real-world industry and genre, adaptations | Excluded | NOT_APPLICABLE |
| Reconstruction | Separate, §7 of this document; the synthesis used no model | NOT_APPLICABLE |

*Does any document rest on a superseded claim?* None was found. No claim is superseded as a whole. Of the 147 claims ten are HISTORICAL_ONLY at V12. The synthesis and the models name no claim by its number, and of the portraits and studies only the portrait of Ritsu names one of the ten: it cites IXIS-C0079, on her relief in V05, for V05, which its row in the claim ledger allows. The [reconciliation](checkpoints/IXIS_LONGITUDINAL_RECONCILIATION.md) names IXIS-C0089 beside later evidence and lists the theses on single volumes as such. A search of portraits, studies, synthesis and models for the wordings that its §12 corrects found one still in use, in the model of Ritsu, on the object of "muted"; it is repaired. The accepted readings that were corrected in place say so; the others keep their wording and are to be used with that list.

This review was made by the integrator who entered the synthesis. An independent reader has since checked it against the synthesis; three results in the second table were lowered or limited and one survivor was found.

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, monographs, relationship and formal studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified STILL_IMAGE and Japanese TEXT access owns readings and cumulative state. Fresh grounded synthesis is preferred for major retrospective work, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source horizon, actual inspection state, open debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, form/performance and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
