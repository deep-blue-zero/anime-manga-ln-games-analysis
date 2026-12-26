---
title: "A Certain Scientific Railgun — Governing synthesis architecture"
artifact_id: RG_SYNTHESIS_ARCHITECTURE
artifact_type: project_synthesis_architecture
series: a-certain-scientific-railgun
version: "1.4"
generation: INITIAL_BOOTSTRAP
status: canonical
authority_scope: initial_project_design_only
scope: "Governing synthesis architecture"
source_boundary: "Japanese manga metadata only; supplied volumes 01–20; no narrative pages admitted or inspected; other franchise works excluded"
canonical_home: series/a-certain-scientific-railgun/RG_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# A Certain Scientific Railgun — synthesis architecture

## 1. Purpose and proportion

This is an `INITIAL` architecture for long manga sequence, adapted from the [generic architecture template](../../governance/analytical-methods/GENERIC_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE_TEMPLATE.md). Its organizing burden is **longitudinal causal and knowledge transitions across the twenty-volume acquisition**. It governs bootstrap responsibilities only; no owner run approval, source admission or literary conclusion is asserted.

Twenty observed volumes justify resumable longitudinal infrastructure from the first unit, while no narrative arc, cast state or chronology is yet established. Preserve chapter arguments and volume transactions, with checkpoint freezes at source-earned causal/state boundaries and session handoffs. A sequence of volume synopses is inadequate: later synthesis must be able to recover causal chains, perspective changes and the visual construction of action or ordinary interaction across the supplied span. Existing franchise familiarity is a particular contamination risk because the manga shares a setting with other titled works whose evidence has not been read here.

## 2. Artifact responsibilities

| Home | Governing question / responsibility | Initialization |
|---|---|---|
| `RG_SOURCE_AND_FRANCHISE_MAP.md` | Which exact witnesses/units exist and can be admitted; what franchise edges remain unproven? | Required source/gap rows now |
| `RG_STATE_LEDGER.md` | What changed for whom, in what time/knowledge/relationship/frame? | Required schema; no analytical rows |
| `RG_CLAIMS_AND_FORM.md` | Which claims survive counterevidence, and how do visual/Japanese form instances support them? (Active register + immutable 3-volume archive shards under `ledgers/` per §7 v1.4) | Required schema; no analytical rows |
| `RG_RECONSTRUCTION_CONTRACT.md` | What evidence and independent evaluation would support a bounded derived model? | Required design; no subject/model readiness |
| `readings/RG_Vnn_<unit>_DEEP_READING.md` | Full source-facing causal, psychological, formal and counterreading argument | Authorized actual units only |
| `checkpoints/RG_<boundary>_CHECKPOINT.md` | Frozen prospective state and unresolved questions at a meaningful boundary | Real causal/knowledge/session boundaries; not arbitrary summary quotas |
| `studies/RG_<subject>_<scope>_STUDY.md` | A sustained character, relationship or specialist question distinct from other homes | Evidence-earned only; no empty tree |
| `studies/RG_<CHARACTER_ID>_<BOUNDARY>_CHARACTER_MONOGRAPH.md` | The canonical self-contained portrait of one qualified character at one declared boundary (§4) | Only after a recorded qualification decision; no roster, index or placeholder |
| `synthesis/RG_<locked-scope>_SYNTHESIS.md` | Continuous integration of the explicitly covered manga scope | After coverage and convergence; partial corpus cannot be called whole-series |
| `audits/RG_<boundary>_AUDIT.md` | Role gaps, coverage, convergence, source fidelity, retrieval and release decisions | Real milestones and full-output transfers |

Separate state and claim/form homes are justified by accumulation across the supplied sequence; they route into full readings, not duplicate or replace their arguments. No specialist gets a file merely because a comparable project has one. Every artifact names one primary question and the material it must not duplicate.

## 3. Responsibility matrix

| Dimension | Sequential capture | Cumulative home | Final destination |
|---|---|---|---|
| Causal events and constraints | Coherent account with actors, alternatives and effects | State; claims for disputed connections | Continuous bounded synthesis |
| Character development, habit and ordinary life | Named actions, self-report, inference and contrary cases | State; reconstruction coverage links | Character monograph when qualified (§4) or subject study when earned; otherwise direct synthesis |
| Directed relationships | A→B/B→A and recipient-conditioned change separately | State | Relationship study only for independent sustained question |
| Knowledge, focalization and disclosure | Knower, acquisition route, reader horizon, concealed identities | State + Claims/Form | Psychological/formal integration without future leakage |
| Japanese register, address and lettering | Exact inspected wording and visual attribution | Claims/Form | Character monograph or linguistic synthesis with source anchors |
| Page/panel rhythm, composition and recurring motifs | Inspected local sequence and counterinstance | Claims/Form | Visual/formal argument; never text-only inference |
| Institutional explanations versus demonstrated constraints | Conditional lens, not assumed narrative content | State + Claims/Form | Specialist only on recurring independently accumulating evidence |
| Franchise correspondence and edition conflict | Both sides independently anchored when admitted | Source bridge register; Claims revisions | Explicit comparative operation, never default source replacement |
| Ethical argument and counterreadings | Attributed standards, support, rival and limit | Claims | Reconciled synthesis retaining real disagreement |
| Isolated texture | Full local discussion when useful | `LOCAL_ONLY` in reading | No cumulative artifact until recurrence earns it |

## 4. Character, relationship and specialist synthesis

Character and relationship interpretation remains required whether separate monographs exist or not. A subject study is justified by a sustained question across contexts, temporal development or a reconstruction target, with ordinary-life and contrary evidence represented. A protagonist name or high citation count alone is insufficient. Monographs must integrate behavior, psychology, language, relations, visual form and thematic role, citing claim versions and precise sources rather than broad “see volume” references.

**Self-contained character monographs.** Individual monographs follow the [initiation policy's self-contained character monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard) (§5.5.1). Each qualified character receives one canonical portrait per declared boundary at `studies/RG_<CHARACTER_ID>_<BOUNDARY>_CHARACTER_MONOGRAPH.md`, readable on its own for that person's identity, history, psychology, reasoning, conduct, Japanese speech, directed relationships, ordinary life, capabilities, development, compact conditional profile, uncertainty and locators. Eligibility is assessed with the standard's evidence test and outcome vocabulary at the character/specialist readiness gate (§6), recorded in that gate's audit and carried forward by each later boundary audit, which adds outcomes and monograph paths, and reassessed when admitted evidence materially expands. Supporting characters and antagonists are assessed on the same test as leads. A qualified character's portrait is not left indefinitely to State rows, Claims/Form entries or relationship studies; a character who does not yet qualify keeps that coverage until reassessment.

Railgun portraits rest only on this manga's admitted, inspected pages. Drawn behavior and exact Japanese lettering support written register and visual presentation, not voiced performance or animation. A Certain Magical Index, the other spin-offs, adaptations and analyst familiarity supply no history, motive or trait. A portrait whose evidence ends at the acquired V01–20 horizon states that boundary and never presents it as the character's whole story. Production follows accepted readings and reconciled State and Claims/Form records, returning to decisive pages where a portrait depends on contested history, motive, preference or wording. Monographs synthesize and link State, Claims/Form, readings and studies rather than copying them, and their compact profile claims no reconstruction model, test or capability grade. No roster, qualification result, index or monograph exists at this bootstrap.

The anticipated specialist question is **institutional explanations versus demonstrated constraints**. Institutions, rules and collective constraints, if recurring, need both asserted-rule and demonstrated-consequence records. Do not treat a character's explanation or a diagram as a proven universal rule. A dedicated institutional/power study is conditional on recurring evidence and an independent interpretive burden; ordinary-life, language and relationship evidence retain equal architectural standing. It activates only when direct reading establishes recurrence, independent accumulation, later interpretive consequence, no adequate existing home and retrieval need. Otherwise the continuous synthesis explicitly discharges the dimension, recording why no independent specialist was needed. A shared-franchise study is not created just to route four titles.

Reconstruction follows its separate evidence dossier → state-bounded model → independent evaluation pathway. Evidence capture begins during sequential work; modeling is future derived use and never replaces the source-facing literary layer. Its dossier, model and any monograph are separate responsibilities, and evaluator capability grades remain outside this author's authority.

## 5. States, contradictions and revision

State selectors include work, immutable edition/language, source disclosure frontier, depicted time/uncertainty, continuity/frame, character state, knowledge and relationship direction. The supplied manga is one witness track, not an assertion of linear story time. A new frame or continuity is added when source-established. Shared franchise identity does not erase local horizons.

Retain previous states and claims append-only. Later knowledge is a new retrospective layer, not a correction to what an earlier character knew. Conflicts first receive a source/attribution/knowledge/time/edition/franchise/interpretive classification; unresolved alternatives remain OPEN. Mutable current pointers reference full history; frozen readings/checkpoints retain bytes and receive errata or superseding generations with reciprocal authority metadata. A source change gets a new alias and locator crosswalk before any citation moves.

## 6. Dependency order and distinct gates

Production order is verified source map → explicit source/run admission → complete chapter/causal-unit readings and ledger transactions → volume/boundary reconciliation and checkpoints → longitudinal reconciliation → role-gap/readiness review and monograph qualification → earned studies and qualified-character monographs → convergence → continuous bounded synthesis → final validation → release/freeze. The analyst's retrieval order begins with the current entrypoint, source/state horizon and relevant full artifacts. A public reader guide, if needed, is written last.

| Gate | Concrete exit condition |
|---|---|
| Bootstrap | Method, architecture and required controls initialized, metadata limits explicit, lock closed |
| Source/run admission | Witness/locator/perception verified for exact scope, exposure and owners recorded, bounded authorization recovered |
| Sequential coverage | Every admitted page/chapter/extra has a disposition, full readings and all transactions accepted; gaps cannot hide behind last-page frontier |
| Longitudinal reconciliation | State, claims, form/register, source and reconstruction coverage consistent with full readings and all material revisions |
| Character/specialist readiness | Role-gap review checks peripheral perspectives, ordinary-life contexts, directionality, language and visual-form omissions; independent questions justified; monograph qualification recorded for each assessed character (§4) |
| Specialist convergence | Required studies and qualified-character monographs complete, conflicts resolved or retained explicitly, responsibilities disjoint; explicit evidence-backed no-study decision permitted |
| Integrated-synthesis readiness | Exact input/horizon frozen, every recurring dimension assigned, counterreadings and limits visible, full artifacts available |
| Final validation | Independent return to decisive pages, causal and alternative-interpretation checks, name/reference review, source locator and authority verification |
| Release/freeze | Exact admitted scope and validated files, limitations, authority state, retained immutable history and next operation recorded |
| Reconstruction evaluation | Separate state/coverage/held-out criteria met and evaluator decision recorded; literary release alone never suffices |

V01–20 coverage alone cannot establish a final whole-series endpoint; a future release may be explicitly limited to the acquired horizon. Later acquisition requires intake and scope review rather than automatic continuation.

## 7. Extension, roles and handoff

Amend the architecture only with source-earned need, changed responsibility, dependency impact, full-row/ID crosswalk and backfill/review plan. Lifecycle becomes EVOLVING through actual reviewed use, STABILIZED/FROZEN at real corpus boundaries, never merely because files were published. No empty ledger/folder exists for visual symmetry.

Reasoning classes: metadata/locators BOUNDED_STANDARD; substantive reading and interpretive updates SUBSTANTIVE_ANALYSIS; character/contradiction/reconstruction DEEP_SYNTHESIS; architecture and integrated synthesis PREMIUM_QUALITY_FIRST with independent source/visual/knowledge/compression review. The intended reliability gain is detection of propagating source/attribution errors and omitted interpretive roles. Resolve actual models and tools at dispatch under current routing. Fresh-context substantial synthesis receives the full admitted corpus and returns to sources; summaries are navigation only.

The future run owner controls scope/admission/coordination; readers deliver full units and cumulative transactions; independent reviewers test semantics/compression; housekeeping owns routing outputs; discovery and reconstruction evaluators own their global products. Handoffs include complete files and hashes, target root/branch, source and knowledge boundary, drift assessment, pending defects and next owner. Verify full delivered content before authority promotion; never replace a maintained artifact from a partial preview.

### Team for a source reading

Before each authorized chapter or causal sequence, resolve the [source-reading configuration](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading). The principal inspects the whole admitted unit, authors its full reading and integrates the findings. Give the specialist and a distinct critical reviewer separate contexts, direct STILL_IMAGE access to assigned Japanese pages, and the accepted entering state at this manga's disclosure frontier. Each forms source observations independently of the principal's working account. Freeze prospective findings before later panels or the unit-end synopsis disclose their resolution. Record earlier franchise exposure and withhold affected independent or prospective credit.

**Specialist assignment.** Pair a stated institutional rule or explanation with the depicted sequence that tests its practical effect. Preserve the conditions on that inference, the perspective of a person affected by it, and any ordinary counterexample. When a unit's load-bearing evidence lies chiefly in another dimension, assign the specialist that dimension instead or in addition, selected by evidence density under topology §4.1.2, and record the reason in the transaction.

**Critical review.** Challenge every material finding, including source attribution, locators, temporal boundaries, unsupported inferences, missing counterexamples and character-state errors (topology §4.1.2). Return to the full sequence and intervening pages. Test whether an official explanation fits the observed consequences, whose choices the candidate omitted and whether familiarity with Index or an anime supplied a missing causal step. The reviewer records the source routes, counterevidence and any loss of diagnostic evidence during integration. Where practical, the reviewer inspects decisive pages before seeing the candidate reading.

The principal preserves material observations and counterreadings in the full reading, explains each contested disposition and alone coordinates shared state and claim updates. The [unit transaction](RG_CLAIMS_AND_FORM.md#transaction-freeze-and-amendment) records actual roles, context separation, source coverage and reconciliation. Use SUBSTANTIVE_ANALYSIS for a focused interpretive assignment and escalate conflicting attributions or high-impact revisions under §7. A later specialist study or reconstruction evaluation follows its own gates.

No unit type is designated in advance as eligible for the reduced configuration (initiation §3.7). An unusually bounded unit may combine specialist and review duties in one context independent of the principal when it can both contribute source-grounded findings and challenge the candidate directly. Justify each use in the transaction. Missing independent participation or required page inspection holds acceptance and frontier advancement. Record the capability gap at the current entrypoint.

## 8. Sixteen-duty crosswalk

| Initiation duty | Implementation |
|---|---|
| 5.1 Purpose/scope/authority | §1 and current entrypoint |
| 5.2 Source model | Source/franchise map; method §§1–2 |
| 5.3 Reading contract | Method §6; §6 coverage gate; required [current-unit story synopsis](RG_MANGA_METHOD.md#current-unit-story-synopsis) within the complete plot-bearing reading |
| 5.4 Longitudinal infrastructure | §2, required record schemas/update/history |
| 5.5 Character and relationships | §4, including self-contained monographs under §5.5.1; directed State rows; method [monograph-supporting capture](RG_MANGA_METHOD.md#monograph-supporting-capture) |
| 5.6 Specialists | §4 conditional question/proportionality |
| 5.7 Evidence locators | Method §5; source aliases and claim→reading→page/panel route |
| 5.8 Revision and supersession | §5; append-only Claims |
| 5.9 Time/development/knowledge/continuity | §5; State selectors |
| 5.10 Cross-source contradiction | Method §§2,5; Source bridge and Claims |
| 5.11 Dependencies | §6 production order and convergence |
| 5.12 Extension | §7 amendment/backfill |
| 5.13 Completion | §6 distinct gates |
| 5.14 Reasoning classes | §7 and entrypoint |
| 5.15 Mutable/frozen/archive | §5, §7 full-content transfer |
| 5.16 Entrypoint/retrieval | Single current entrypoint; §2 routes |

## Prospective amendment record

- **2026-11-13 — v1.1:** Added the local-method link for the initiation-policy §5.3 current-unit story synopsis in future eligible readings. Existing full-reading, volume-reconciliation, source/knowledge, INITIAL lifecycle and CLOSED authorization duties remain intact.
- **2026-11-14 — v1.2:** Adopted the initiation-policy §5.5.1 self-contained character monograph standard: §4 sets qualification, its record and the canonical monograph home; §§2–3 and §6 route qualified characters to individual monographs and gates; the method adds prospective monograph-supporting capture. No roster, qualification result, monograph, source admission or authorization is created, and the INITIAL lifecycle and CLOSED lock are unchanged.

- **2026-11-17 — v1.3.** Recorded the standing source-reading team, independent page review and transaction evidence for future authorized units. Specialist work follows each unit's load-bearing evidence, review covers every material finding, and no unit type is pre-designated for the reduced configuration.
- **2026-12-22 — v1.4 (`architecture_lifecycle: EVOLVING`).** Source-earned volume-tranche archive partitioning for longitudinal ledgers (`RG_CLAIMS_AND_FORM.md`, and `RG_STATE_LEDGER.md` once approaching threshold): when an active cumulative ledger nears the repository `1 MiB` (`1,048,576`-byte) review threshold during `RG-RUN-20261220-V01-V20`, completed multi-volume spans are partitioned byte-for-byte into immutable canonical archive shards under `ledgers/` (`ledgers/RG_CLAIMS_AND_FORM_V01_V03.md` covering `RG-C001`–`RG-C171` / `RG-F001`–`RG-F103` / `V01`–`V03` transactions; `ledgers/RG_CLAIMS_AND_FORM_V04_V06.md` covering `RG-C172`–`RG-C395` / `RG-F104`–`RG-F206` / `V04`–`V06` transactions; future `V07_V09`+ shards rolling cleanly at volume reconciliation boundaries). Active root ledgers retain the full schema, an Archive Partition Index table with exact ID crosswalks, stable anchor-forwarding stubs for any frozen reading links (`#unit-transaction-v01_ch002`/`006`/`007`), and all active-tranche appends, with zero altered historical rows, zero broken links, and zero exceptions requested against repository-wide file-size controls.
