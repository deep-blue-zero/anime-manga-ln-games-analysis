---
title: "The Irregular at Magic High School — synthesis architecture"
series: mahouka-koukou-no-rettousei
artifact_id: MKR_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: MKR-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL single-lane light-novel longitudinal architecture with SS and Appendix strands and a cross-project boundary, and derived-use contract"
source_boundary: "Japanese light-novel volumes 01-32, the SS volume and Appendix volumes 1-2 metadata verified; no narrative admission or inspection"
canonical_home: series/mahouka-koukou-no-rettousei/MKR_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: MKR_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

MKR-G1 is the single project at `series/mahouka-koukou-no-rettousei/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](MKR_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The governing source is the Japanese light novel 魔法科高校の劣等生, numbered volumes 1–32, author metadata 佐島勤, with 魔法科高校の劣等生SS and 魔法科高校の劣等生 Appendix(1)–(2) as separately placed strands of the same lane. None has been inspected. The intended corpus explains character development, the central pair and other directed relationships, kinship and affiliation as the text states them, institutional assessment against reported and demonstrated ability, concealment and disclosure, magic as rule statement versus demonstrated effect, institutions, factions and operations, expository narration and focalization, ruby on technical and invented terms, and Japanese register, without importing the anime, the manga or other adaptations, and without drawing on the separate spin-off roots.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](MKR_SOURCE_INVENTORY.md) owns thirty-five witness aliases, witness verification, edition questions, related-root boundaries and source gaps. The main strand's numbered volumes 01–32 are prospective primary witnesses after authorized admission and are the governing evidence for the work. The SS strand and the Appendix strand each have their own horizon, an unverified form and an unassessed placement. Apparatus (covers, colour inserts, illustrations, diagrams, maps, character pages, term notes, afterwords, bonus and publisher material) stays component-specific. The anime, the film, manga adaptations and comic spin-offs, games, translations, the web-serialized text, the sequel and other spin-off novel series and fan reference material are excluded; a further edition, strand or lane would need new witness rows and a comparison gate before any merged claim.

Related roots are outside this topology. [Yoru no Tobari](../mahouka-yoru-no-tobari/CURRENT_STATE_AND_CORPUS_MAP.md) is an existing separate project, and `series/mahouka-maidens-of-cygnus` is being bootstrapped as another. Each governs its own sources and claims. This root neither reads their readings as evidence nor supplies evidence to them except through an accepted cross-project boundary record (§6).

Day-one homes: method, architecture, source inventory, [person/relationship ledger](MKR_PERSON_RELATIONSHIP_LEDGER.md), [magic, institution and operation ledger](MKR_MAGIC_INSTITUTION_AND_OPERATION_LEDGER.md), [narration, text and illustration ledger](MKR_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER.md), [claim ledger](MKR_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](MKR_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity, kinship-as-stated, state, knowledge and concealment, directed-edge, affiliation, standing, address, expression and qualification schemas. Knowledge and concealment are central because the title's assessed inferiority and general expectations of hidden status make who knows what about whom a recurring causal driver; kinship-as-stated records exist because kinship and legal relationships may be revised by later disclosure and must keep their horizons. The magic, institution and operation ledger exists because rule statements, demonstrated effects, assessment systems, factions and operations are expected to recur across all thirty-two volumes; it keeps a stated rule apart from a demonstrated effect and an institutional rating apart from demonstrated ability. The narration, text and illustration ledger exists because expository narration, shifting focalizers, ruby on technical terms and illustrations are expected to carry meaning. None of these ledgers replaces full prose. Every record carries a strand value (LN, LN-SS or LN-APX); SS and Appendix records stay unmerged until their gates pass.

Future `readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, institutional, technical and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; main strand, SS and Appendix strands, apparatus classes, edition questions, related roots outside the topology, excluded adaptation, translation, web, sequel and fan material |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](MKR_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, magic/institution/operation, narration/text/illustration and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; assessment and concealment, magic and technique, institutions and operations, central pair and kinship, narration and text form, earned homes |
| 5.7 Source route | Claim → reading/study anchor → strand/volume/spine member/paragraph (and ruby or illustration) |
| 5.8 Revision | Claim ledger; earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Separate publication, disclosure, story-time, knowledge and admission orders; knowledge and concealment events; per-strand horizons; arc parts keep their own horizons; REVEALED_NOT_NEW; placement records for volume 8, volume 5 and 32 components, and the SS and Appendix strands |
| 5.10 Contradiction | §6; strand, witness, layer, ruby and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization, placement and specialists precede full integration; cross-project gate precedes any use of a related root |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, story-time placement, strand placement, cross-project boundary, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Knowledge, concealment and disclosure | Knowledge-event fields; KNOWLEDGE and DISCLOSURE claims | Who knows, hides or misrepresents what, and when; reveals tagged REVEALED_NOT_NEW without hindsight rewriting | initialized |
| Assessment versus demonstrated ability | Assessment and capability records; ASSESSMENT claims | Institutional rating, reported capability and demonstrated effect kept apart, each with its own evidence | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory | initialized |
| Central pair, kinship and household | Kinship-as-stated records; edges; KINSHIP claims | Each member's own contribution kept apart; kinship only as stated at each horizon; revisions appended | initialized |
| Affiliation and standing | Affiliation and standing records | Memberships, ranks, code names and cover identities with disclosure points | initialized |
| Magic as rule statement and demonstrated effect | Rule-statement, capability and device records; MAGIC claims | Stated rule separated from demonstrated effect and unresolved mechanism | initialized |
| Institutions, factions and world state | Institution, faction and world-state records; INSTITUTION and WORLD claims | Formal rule separated from belief, custom and account | initialized |
| Operations, competitions and conflicts | Operation records; OPERATION claims | Authorization, intelligence, decision, action, result and attribution in separate lanes | initialized |
| Story chronology and placement | Placement and chronology records in the claim ledger | Volume 8, multi-component volumes and the SS and Appendix strands placed by accepted records, not by number | initialized |
| Narration, exposition, focalization and reliability | Narration/text/illustration ledger plus full prose | Focalizer per section; reliability per act; exposition recorded as a narration choice | initialized |
| Ruby, technical and invented terms, typography | Narration/text/illustration ledger | Base text and reading kept as separate layers; meaning-bearing readings recorded | initialized |
| Address and naming | Address fields in person ledger | Names, readings, titles, kinship address, code names and assumed identities from text | initialized |
| Ordinary, low-stakes life | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register | Source-verified expression samples | Written-expression interpretation; no performed voice | initialized |
| Illustrations and apparatus | Illustration records | Paratext corroborates or frames; never overrides prose | initialized |
| Sensitive framing, violence and group portrayal | Sensitive-framing records; ETHICS claims | Minimal non-explicit description; ages and kinship only as stated; portrayals attributed; no moral or real-world verdict as thesis | initialized |
| Related spin-off roots | Cross-project boundary records in the claim ledger | No crossing without an accepted record | initialized |
| Recurring motifs and term patterns | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Theme | Claims derived from recurring conflict | Derived, not assigned | deferred to recurrence |
| Scientific, technical, historical or geopolitical context | CONTEXT/EVALUATION claims with external basis | May frame questions; never establishes events, rules or knowledge | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Anime, film, manga, game, translation, web, sequel and fan-reference claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent magic and operation reading

For each future authorized reading of a volume in any strand, the principal verifies the locked witness and the inspection route (Japanese TEXT with ruby preserved plus STILL_IMAGE for illustrations, diagrams and any image-rendered text), reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full unit and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential magical, competitive or operational sequence: reconstruct who explains the magic or technique involved and with what authority, which parts the text establishes and which are a character's statement, the demonstrated effect and its conditions, each participant's intelligence and knowledge, the decisions, the result and its attribution, and test whether the narration's explanation is supported by what the text depicts, tying each step to exact passages and a named person's decision, knowledge or response. If adequate inspection finds no such sequence, the specialist records that result with the passages inspected and takes another dimension the volume warrants, such as assessment against demonstrated ability, concealment and disclosure, directed relationships within the central pair or a family, institutional or factional change, narration and focalization, a ruby or term pattern, ordinary conduct or Japanese register; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether narrator exposition or a character's statement of a rule has been adopted as world fact, whether a narrator's or institution's verdict on someone's ability has been treated as a measurement, whether a later disclosure of status, affiliation or kinship has been applied backward to an earlier horizon, whether volume 8 or another other-time component has been treated as present-time development, whether SS or Appendix material has leaked into main-strand claims before placement, whether anything from the Yoru no Tobari or Maidens of Cygnus roots, the sequel series, the anime, the film, a manga, a game or a fan glossary (terms, rankings, chronology, outcomes) has entered the reading, whether a ruby reading has been collapsed to one layer, whether an illustration has overridden the prose, whether a pair or family has been merged where the text distinguishes its members, whether a code name has been treated as a separate person or merged too early, whether a portrayal of a nation or group has become the analyst's verdict, whether sensitive framing is described beyond need, and whether Japanese wording or another person's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge states, story-time placement, character, kinship and affiliation states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, passages each participant inspected, located observations, alternatives, review challenges and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. The central pair, a family or a faction may earn its own study when pair-, family- or faction-level dynamics recur independently of the individual edges. A magic-system study needs recurring rule statements and demonstrated effects across several volumes with checked counter-instances. An institutional study needs recurring institutional decisions and their consequences. A small case may remain a bounded section.

The mature corpus must account for character and causality, the central pair and other directed relationships, kinship and affiliation, assessment against demonstrated ability, concealment and disclosure, magic and technique, institutions, factions and operations, narration and text form, and Japanese expression. The assessment, concealment, magic and narration responsibilities are mandatory because the title's framing and the expected technical exposition are likely to carry much of the causal and interior evidence; they do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains self-report versus conduct, the narrator's presentation versus demonstrated outcome, an institution's verdict versus ability shown, thought versus speech, joint action versus individual contribution, ordinary versus operational context, actual development versus new disclosure, present-time people versus the same people at another story time, a person versus a code name or cover identity, and counterexamples. SS and Appendix evidence about a person enters character synthesis only under an accepted placement record. Evidence from a related root enters only under an accepted cross-project boundary record.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal and knowledge state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity, strand and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/MKR_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check strand, witness and render basis before interpreting a discrepancy. Then verify source layer (narration, exposition, speech, thought, document, report, illustration), ruby layer, wording, attribution, story time, disclosure order and frame. Distinguish narrated withholding, a later disclosure, a character's misstatement, deception or cover story, a different story time, faulty in-story intelligence, SS or Appendix divergence and genuine inconsistency. Never "correct" main-strand analysis from remembered anime, film or manga content, from fan reference material, from the sequel series or from a related root.

Production order: source binding and authorized OPEN run → ordered main-strand volumes 01–32 with synchronized person, magic/institution/operation, narration/text/illustration and claim state → semantic checkpoints after volume 02, after volume 08 with its story-time placement record, after volumes 11, 16, 19, 22, 25 and 29, and at completion of the numbered sequence → numbered-sequence source completion audit → SS component classification and reading at its own horizon → SS placement assessment → Appendix component classification and reading at their own horizons → Appendix placement assessment → longitudinal reconciliation, including a disclosure audit that rereads earlier knowledge, assessment, kinship and affiliation states at their own horizons and a chronology reconciliation → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze. The owner may authorize the SS or Appendix strand earlier; it is then read under quarantine at its own horizon and its gate still precedes any merged claim.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate text, ruby and image route, owner scope and OPEN state |
| Unit completion | Full causal, technical, operational and counterreading prose, coverage with focalizer table, required updates and exit freeze |
| Sequential completion | Actual authorized coverage per strand; thirty-two supplied numbered volumes are not by themselves a completeness claim |
| Story-time placement | Accepted record, from the unit's own text, placing volume 8 and any other-time component (including components of volumes 5 and 32) in story chronology before its events join present-time states |
| Strand placement | Accepted record, from the SS or Appendix volume's own text and apparatus, classifying its components and stating how any narrative part relates to the numbered sequence before any merged claim |
| Cross-project boundary | Accepted record naming the exact related root, its accepted artifact at an exact commit, the specific proposition or identity link, both texts' own support and the direction of use, reviewed before any evidence, claim, identity or chronology crosses between this root and Yoru no Tobari, Maidens of Cygnus or any other related root; the related root's own gates are its own |
| Disclosure reconciliation | Knowledge events, concealment and status reveals, kinship revisions, REVEALED_NOT_NEW tags and earlier claims checked against later disclosures without hindsight rewriting |
| Longitudinal reconciliation | Person, knowledge, assessment, edges, kinship, affiliation, magic, institutions, operations, world state, address, expression and form patterns and claims align to one horizon per strand |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person, relationship, technical, institutional and formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded |
| Final validation | Witness, causal/counterreading, adaptation, fan-reference, sequel, related-root and translation contamination, cross-strand leakage, explicitness, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: strand, volume/witness/scene horizon, story time, situation and stakes, institutional standing and assessment in force, the subject's information and what the subject conceals, interlocutor or opponent, speech, behavior, narrated interiority and focalizer, report, observer role and inference, knowledge state, kinship and affiliation as stated, locator, reading and claim route, Japanese status, counterevidence and limits. Narrated interiority, a narrator's verdict and an institution's rating are observation channels, not direct measurements of mind or ability. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps. SS and Appendix states are modeled separately until their gates pass, people at another story time are modeled as distinct states unless the text links them, and nothing from a related root enters a model without an accepted boundary record.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, strand, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + institutional and operational situation + current state + knowledge and concealment → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. For a subject who conceals ability or status, the model represents what the subject actually knew and chose to show at that horizon and the subject's evidenced patterns of disclosure and restraint, not the analyst's estimate of the subject's full capability. Appraisal leads to objective, speech act, relationship filter, address term, Japanese register and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Adaptation knowledge, fan analysis, spin-off or sequel material and genre stereotypes cannot supply missing psychology, capability or history. Models do not generate sexual content, and sensitive framing enters a model only as a bounded, non-explicit state or response family.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release; a disclosure of status or a decision withheld from the model author is a natural diagnostic opportunity. Material already seen, or known from the anime, the film, a manga, the spin-off or sequel series or fan sources, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, magic, operations, scenes and predictions remain synthetic outputs, never source observations or world rules. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. Review after the first accepted volume, after volume 8 and its placement record, at source-earned structural boundaries such as the close of a multi-volume arc the text confirms, on any new source or edition, at numbered-sequence completion, after the SS and Appendix placement decisions, after any cross-project boundary decision, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, rule-statement, capability and operation records, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-11 | INITIAL light-novel architecture with SS and Appendix strands and a cross-project boundary to the spin-off roots; adaptations excluded; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, placement and cross-project boundary assessments, monographs, relationship, institutional, technical and formal studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

Thirty-two numbered volumes, an SS volume and two Appendix volumes make this a long prose run under the [long-series protocol](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md). A local executor with verified Japanese TEXT access that preserves ruby, plus STILL_IMAGE access for illustrations, diagrams and image-rendered text, owns readings, checkpoints and cumulative state. Fresh grounded synthesis is preferred for major retrospective work from a frozen evidence snapshot, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, strand and source horizon, actual inspection state, open debts, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, magic/institution/operation, narration/text/illustration and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
