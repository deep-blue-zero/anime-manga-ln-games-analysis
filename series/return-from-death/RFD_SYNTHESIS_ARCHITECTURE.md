---
title: "Return from Death — synthesis architecture"
series: return-from-death
artifact_id: RFD_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: RFD-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL two-lane light-novel and manga-adaptation longitudinal architecture and derived-use contract"
source_boundary: "Japanese novel volumes 01-03 and manga-adaptation volumes 01-07 metadata verified; no narrative admission or inspection"
canonical_home: series/return-from-death/RFD_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: RFD_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

RFD-G1 is the single project at `series/return-from-death/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](RFD_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The governing source is the Japanese light novel 死に戻りの魔法学校生活を、元恋人とプロローグから（※ただし好感度はゼロ）, volumes 1–3, creator metadata 六つ花えいこ and 秋鹿ユギリ, each volume with a bonus short story announced in its title. A second lane holds volumes 1–7 of a manga adaptation with the same Japanese title, creator metadata 白川　蟻ん, 六つ花　えいこ and 秋鹿　ユギリ. None has been inspected. The intended corpus explains character development and directed relationships across an earlier course and a re-lived course, deaths and returns as the text establishes them, memory asymmetry, foreknowledge and divergence, magic-school world and institutions, narration, focalization and temporal stance, ruby, typography and invented terms, Japanese register and, for the manga lane, page form and adaptation choices, without importing other adaptations, translations or fan reference material.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](RFD_SOURCE_INVENTORY.md) owns ten witness aliases, witness verification, edition questions and source gaps. The novel lane is the governing evidence for the work. Its volumes 01–03 are prospective primary witnesses after authorized admission; each volume's bonus short story is a component of that witness with its own horizon and an unassessed placement. The manga lane is a separate adaptation witness with its own horizon; it is subordinate to the novel lane and never overrides it. Because it has seven supplied volumes against three supplied novel volumes, part of it may have no supplied novel counterpart; such material stays a manga-only account and never extends the novel lane. Apparatus (covers, colour inserts, illustrations, character pages, afterwords, bonus material, publisher material) stays component-specific. Any other adaptation, translations, serialization, other editions and fan reference material are excluded; a further edition, novel volume or lane would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](RFD_PERSON_RELATIONSHIP_LEDGER.md), [course, return and world ledger](RFD_COURSE_RETURN_AND_WORLD_LEDGER.md), [narration, text and page-form ledger](RFD_NARRATION_TEXT_AND_PAGE_FORM_LEDGER.md), [claim ledger](RFD_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](RFD_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity, course-tagged state, knowledge and memory, directed-edge, address, expression and qualification schemas. Course tags exist because the title's premise puts the same people into more than one course of events with unequal memory, so a person's earlier-course state, a memory account of it and the re-lived-course state must stay apart. The course, return and world ledger exists because deaths, returns, memory accounts, divergences and the use of foreknowledge are expected to drive events, and because a re-lived school life needs its world and institutional rules recorded per course; it keeps rules about returning as stated apart from rules established. If inspection shows the premise works otherwise, unused record types stay empty and the decision is recorded there. The narration, text and page-form ledger exists because focalization, temporal stance (present course, recollection, anticipation), narrated withholding, ruby and typography are expected to carry meaning in the prose, and because the manga lane needs page-form records, including how it marks an earlier course. None of these ledgers replaces full prose. Every record carries a lane value (LN or MG), a component value (MAIN, BONUS or APPARATUS) and a course field; bonus and manga records stay unmerged until their gates pass.

Future `readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, course-structure and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; novel lane with bonus components, manga adaptation lane with a possible span beyond the supplied novel, apparatus classes, edition questions, excluded adaptation/translation/fan material |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](RFD_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, course/return/world, narration/text/page-form and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; course structure and divergence, memory and knowledge asymmetry, directed relationships across courses, narration and text form, world and institutions, earned homes |
| 5.7 Source route | Claim → reading/study anchor → lane/volume/spine member/paragraph (and ruby, illustration or bonus) or manga image/panel/balloon |
| 5.8 Revision | Claim ledger; earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Separate publication, disclosure, per-course story time, the returner's lived order, knowledge and admission orders; memory accounts; knowledge events; per-lane horizons; REVEALED_NOT_NEW; course-placement and bonus-placement records |
| 5.10 Contradiction | §6; lane, witness, layer, ruby, course and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization, course placement, bonus placement, adaptation correspondence and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, course placement, bonus placement, adaptation correspondence, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; course-tagged person states | Named-person interpretation mandatory | initialized |
| Knowledge, memory and discovery | Knowledge-event fields; KNOWLEDGE and MEMORY claims | Who knows, remembers, conceals or misrepresents what, in which course, and when | initialized |
| Directed relationships across courses | Independent course-tagged edge events | Relational change and asymmetry mandatory; earlier-course edges never fill re-lived-course edges | initialized |
| Deaths, returns and return rules | Course and return records; RETURN_RULE claims | Rules as stated separated from rules established; what persists across a return evidenced | initialized |
| Memory accounts and disclosure of earlier courses | Memory-account records; DISCLOSURE claims | Account kept apart from established event; reveals tagged REVEALED_NOT_NEW without hindsight rewriting | initialized |
| Divergence and foreknowledge | Divergence and foreknowledge-use records; DIVERGENCE claims | Proposed cause stated with rival; foreknowledge not treated as certain after divergence | initialized |
| Magic, school, world and institutions | World/institution records; WORLD claims | Text-established rule separated from belief, custom and account, per course | initialized |
| Course placement and chronology | Placement and chronology records in the claim ledger | Events placed in a course by accepted records, not by position in the volume | initialized |
| Narration, focalization, temporal stance and reliability | Narration/text/page-form ledger plus full prose | Focalizer and temporal stance per section; reliability per act | initialized |
| Ruby, glosses, typography and invented terms | Narration/text/page-form ledger | Base text and reading kept as separate layers; meaning-bearing glosses and game-like vocabulary recorded as text | initialized |
| Address and naming | Address fields in person ledger | Names, readings, titles and address terms from text, with changes between courses | initialized |
| Ordinary, low-stakes school life | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register | Source-verified expression samples | Written-expression interpretation; no performed voice | initialized |
| Illustrations and apparatus | Illustration records | Paratext corroborates or frames; never overrides prose | initialized |
| Bonus short stories and bonus material | Component classification; bonus-placement records | Own horizon; joined to main-sequence states only under an accepted record | initialized |
| Manga page form and adaptation correspondence | Page-form records; ADAPTATION claims; correspondence records | Manga claims about the manga only; accepted correspondence before any comparison; manga-only span labeled | initialized |
| Sensitive framing, death and stated ages | Sensitive-framing records; ETHICS claims | Minimal non-explicit description; ages only as stated; no moral verdict as thesis | initialized |
| Recurring motifs | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Theme | Claims derived from recurring conflict | Derived, not assigned | deferred to recurrence |
| Time-loop or regression genre context | CONTEXT/EVALUATION claims with external basis | May frame questions; never establishes events, memory or rules | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Other adaptation, translation and fan-reference claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent course and memory reading

For each future authorized reading of a volume in either lane, the principal verifies the locked witness and the inspection route (Japanese TEXT with ruby preserved plus STILL_IMAGE for the novel lane; STILL_IMAGE plus Japanese TEXT for the manga lane), reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full unit and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential divergence, death and return, or disclosure about an earlier course: reconstruct which memory accounts of the earlier course bear on it and who gives them, what the re-lived course depicts, what differs and the proposed cause with its rival, who knows or remembers what, how foreknowledge was used and whether it held, and whether the text establishes the earlier-course events or only a character's account of them, tying each step to exact passages and a named person's decision, knowledge or response. If adequate inspection finds no such event, the specialist records that result with the passages inspected and takes another dimension the volume warrants, such as the directed relationship between the returning character and the former lover in each direction, narration and temporal stance, world and institutional rules, ordinary school life or Japanese register; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether a memory account has been adopted as established earlier-course fact, whether earlier-course feelings or conduct have been read into a person's re-lived-course state (or the reverse), whether foreknowledge has been treated as certain after a divergence or as the analyst's own prediction, whether a disclosure about an earlier course has been treated as present development or as foreshadowing found by hindsight, whether a character's statement of a return rule has been adopted as world fact, whether 好感度 or other game-like vocabulary has been read as a literal system without textual support, whether a ruby gloss has been collapsed to one layer, whether an illustration has overridden the prose, whether bonus or manga material has leaked into novel main-sequence claims, whether the manga has been used to continue the novel past its supplied volumes, whether fan-reference terminology or premise summaries have entered the reading, whether gender has been taken from an English routing label, whether sensitive framing or death is described beyond need, and whether Japanese wording or another person's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, course placement, knowledge and memory states, character states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, passages and pages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question; for a relationship that spans courses, it also needs evidence for each course kept apart. A course-structure study needs recurring divergence or return patterns across several units with checked counter-instances. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships across courses, deaths, returns and divergence, memory and foreknowledge, the magic school and its institutions, narration and text form, and Japanese expression, with the manga lane's adaptation choices, and any manga-only span past the supplied novel, as bounded separate accounts. The course, memory and narration responsibilities are mandatory because recollection, foreknowledge and focalized narration are expected to carry much of the causal and interior evidence; they do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, memory account versus established event, thought versus speech, earlier-course versus re-lived-course state, foreknowledge versus outcome, heightened or comic presentation versus persisting state, ordinary versus crisis context, actual development versus new disclosure, and counterexamples. Manga evidence about a person enters character synthesis only as an ADAPTATION claim under an accepted correspondence record; bonus-story evidence enters only under an accepted bonus-placement record.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, course, temporal and knowledge state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity, lane and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/RFD_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check lane, component, witness and render basis before interpreting a discrepancy. Then verify course, source layer (narration, speech, thought, recollection, rule statement, document, illustration, caption), ruby layer, wording, attribution, story time, disclosure order and frame. Distinguish narrated withholding, a later disclosure about an earlier course, a mistaken or partial memory account, a genuine divergence between courses, a character's misstatement or deception, comic exaggeration, bonus-story divergence, adaptation divergence and genuine inconsistency. Never "correct" novel analysis from the manga, from remembered adaptation content, or from fan reference material.

Production order: source binding and authorized OPEN run → ordered novel volumes 01–03, each with its bonus story classified and held at its own horizon, with synchronized person, course/return/world, narration/text/page-form and claim state → semantic checkpoint after volume 01, including the first course-placement records → semantic checkpoint at completion of volume 03 → novel source completion audit → bonus-placement assessments → manga volumes 01–07 read at their own horizon, with a semantic checkpoint after manga volume 01 and at completion of volume 07 → adaptation-correspondence assessment, including identification of any manga span with no supplied novel counterpart → longitudinal reconciliation, including a disclosure audit that rereads earlier knowledge, memory and relationship states at their own horizons and a course-chronology reconciliation → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze. The owner may authorize manga volumes earlier; they are then read under quarantine at their own horizon and the correspondence gate still precedes any merged claim.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate text, ruby and image route (or page and Japanese route for the manga), owner scope and OPEN state |
| Unit completion | Full causal, course and counterreading prose, coverage with focalizer and temporal-stance table, required updates and exit freeze |
| Sequential completion | Actual authorized coverage per lane; three supplied novel volumes and seven manga volumes are not by themselves a completeness claim |
| Course placement | Accepted record, from the unit's own text, placing each consequential event in a course and story time, and stating whether the reader meets it as depicted event or memory account, before it joins course-tagged states |
| Bonus placement | Accepted record, from the bonus story's own text and apparatus, classifying it and stating how it relates to the main sequence and to which course before any merged claim |
| Adaptation correspondence | Accepted record mapping manga chapters to novel passages from both sources' own text, and marking manga chapters with no supplied novel counterpart, before any comparison; the manga lane never supplies, corrects, overrides or extends novel-lane evidence |
| Disclosure reconciliation | Knowledge and memory events, earlier-course disclosures, REVEALED_NOT_NEW tags and earlier claims checked against later disclosures without hindsight rewriting |
| Longitudinal reconciliation | Person, knowledge, memory, edges, return rules, divergences, world state, address, expression and form patterns and claims align to one horizon per lane and per course |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person, relationship, course and formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded |
| Final validation | Witness, causal/counterreading, adaptation, fan-reference and translation contamination, cross-lane leakage, memory-account adoption, explicitness, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: lane, component, course, volume/witness/scene horizon, story time, situation and stakes, interlocutor, speech, behavior, narrated interiority, focalizer and temporal stance, report, recollection, observer role and inference, knowledge and memory state, foreknowledge held, locator, reading and claim route, Japanese status, counterevidence and limits. Narrated thought, recollection and comic rendering are observation channels, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps. Bonus-story and manga states are modeled separately until their gates pass. A person's earlier-course and re-lived-course states are modeled as distinct states linked by an accepted identity record; earlier-course history shapes a model of a person who remembers it only through what that person is shown to remember.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, lane, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW and DIVERGENCE.

Rules use trigger + perceived stakes + current state + knowledge and memory → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. For a person acting on foreknowledge, the model represents what that person remembers and believes will recur at that horizon, not what the analyst knows happened. Appraisal leads to objective, speech act, relationship filter, address term, Japanese register and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Adaptation knowledge, fan analysis and genre stereotypes cannot supply missing psychology or memory. Models do not generate sexual content, and sensitive framing enters a model only as a bounded, non-explicit state or response family.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release; a divergence or disclosure about an earlier course withheld from the model author is a natural diagnostic opportunity. Material already seen, or known from another adaptation or fan sources, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes, alternative courses and predictions remain synthetic outputs, never source observations or world rules. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. Review after the first accepted volume in each lane, after the first accepted course-placement record, at source-earned structural boundaries, on any new source, volume or edition, at novel-lane completion, after the bonus-placement and adaptation-correspondence decisions, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, course, return and memory-account records, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL light-novel architecture with bonus components and a manga-adaptation lane; other adaptations excluded; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, course-placement, bonus-placement and adaptation-correspondence assessments, monographs, relationship, course-structure and formal studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

Three novel volumes and seven manga volumes in two lanes make this a multi-volume run; the [long-series protocol](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governs its phases. A local executor with verified Japanese TEXT access that preserves ruby, plus STILL_IMAGE access for illustrations, image-rendered text and the manga lane, owns readings, checkpoints and cumulative state. Fresh grounded synthesis is preferred for major retrospective work from a frozen evidence snapshot, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, lane, component, course and source horizon, actual inspection state, open debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, course/return/world, narration/text/page-form and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
