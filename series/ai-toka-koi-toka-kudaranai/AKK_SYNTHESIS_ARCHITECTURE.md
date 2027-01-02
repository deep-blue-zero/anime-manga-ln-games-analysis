---
title: "Ai toka Koi toka, Kudaranai — synthesis architecture"
series: ai-toka-koi-toka-kudaranai
artifact_id: AKK_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: AKK-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL one-lane light-novel longitudinal architecture and derived-use contract"
source_boundary: "Japanese light-novel volumes 01-03 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/ai-toka-koi-toka-kudaranai/AKK_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: AKK_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

AKK-G1 is the single project at `series/ai-toka-koi-toka-kudaranai/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](AKK_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The source is the Japanese light novel 愛とか恋とか、くだらない。, volumes 1–3. The import records carry no creator, illustrator or publisher metadata. None has been inspected. The intended corpus explains character development and directed relationships, the stance toward 愛 and 恋 that the title voices and how the text attributes, tests or revises it, affection and its refusal as shown in each direction, the social world around the people, narration and focalization, naming, address and Japanese register, ruby and typography and illustrations, without importing any adaptation, translation or outside synopsis, and under the method's age, consent and sensitive-framing gate.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](AKK_SOURCE_INVENTORY.md) owns three witness aliases in one lane, witness verification, edition questions and source gaps. The numbered volumes 01–03 are prospective primary witnesses after authorized admission. Apparatus (covers, colour inserts, illustrations, character pages, afterwords, bonus pieces, publisher material, previews) stays component-specific. Any adaptation, translation, web or serialized precursor, outside synopsis and fan reference material is excluded; a further edition or lane would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](AKK_PERSON_RELATIONSHIP_LEDGER.md), [narration, text and illustration ledger](AKK_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER.md), [claim ledger](AKK_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](AKK_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity, state, knowledge, directed-edge, address, expression and qualification schemas; its identity records carry an age field that reads UNVERIFIED until the text states an age, and its edge records keep affection, attraction and rejection per direction. The narration, text and illustration ledger exists because a first-person or close-third romance narration is likely to filter other people's feelings through one perceiver, because the title makes a stance toward love and the words 愛 and 恋 its subject, and because illustrations, ruby and typography need their own retrieval. It holds the stance and love-vocabulary records and the sensitive-framing records with their owner flags. If inspection shows that the title's stance is not taken up in the text, the stance records stay empty, the decision is recorded in the history table and the ledger continues for narration, text form and illustration. None of these ledgers replaces full prose.

Future `readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, stance and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred |
| 5.2 Source model | §2 and source inventory; one lane, apparatus classes, edition questions, excluded adaptation/translation/outside-synopsis material |
| 5.3 Sequential output | Method complete-unit contract; full prose plus every cumulative home; required [current-unit story synopsis](AKK_ANALYTICAL_METHOD.md#current-unit-story-synopsis) |
| 5.4 Infrastructure | Person, narration/text/illustration and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; stance and love vocabulary, directed relationships and affection per direction, social world, narration and text form, earned homes |
| 5.7 Source route | Claim → reading/study anchor → volume/spine member/paragraph (and ruby or illustration) |
| 5.8 Revision | Claim ledger; earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Separate publication, disclosure, story-time, knowledge and admission orders; knowledge events; narrating versus experiencing self; REVEALED_NOT_NEW; placement records for bonus pieces and other-time material |
| 5.10 Contradiction | §6; witness, layer, ruby and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization, premise records and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, title premise, sensitive framing, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Knowledge, secrets and disclosure | Knowledge-event fields; disclosure records; KNOWLEDGE and DISCLOSURE claims | Who knows, conceals or misreads what, and when | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory | initialized |
| Affection, attraction and refusal | Edge fields per direction; ROMANCE claims | Each direction evidenced separately; labels only as the text uses them | initialized |
| Stance toward love and love vocabulary | Stance and love-vocabulary records; STANCE claims | Each stance attributed to its holder; stated stance separated from conduct; change evidenced at its horizon | initialized |
| Title and premise cues | Premise records in the claim ledger | Title cues confirmed, revised or retired from located passages; genre arc tested, not assumed | initialized |
| Social world (school, work, family, peers) | Causal prose; CONTEXT claims | Formal rule separated from custom, rumour and assumption; group response attributed to identified people | initialized |
| Narration, focalization and reliability | Narration/text/illustration ledger plus full prose | Focalizer and temporal stance per section; reliability per act | initialized |
| Naming, address and self-reference | Address fields in person ledger | Names, readings, honorifics, self-reference and their changes from text | initialized |
| Ruby, glosses and typography | Narration/text/illustration ledger | Base text and reading kept as separate layers; meaning-bearing glosses recorded | initialized |
| Ordinary, low-stakes life | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register | Source-verified expression samples | Written-expression interpretation; no performed voice | initialized |
| Illustrations and apparatus | Illustration records | Paratext corroborates or frames; never overrides prose | initialized |
| Age, consent and sensitive framing | Sensitive-framing records with owner flags; ETHICS claims | Framing level only; ages only as stated, UNVERIFIED treated as a minor; every instance flagged for the owner | initialized |
| Recurring motifs | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Theme | Claims derived from recurring conflict | Derived, not assigned | deferred to recurrence |
| Genre, lexical or bibliographic context | CONTEXT/EVALUATION claims with external basis | May frame questions; never establishes events, feelings or knowledge | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Adaptation, translation and outside-synopsis claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent stance and relationship reading

For each future authorized reading of a volume, the principal verifies the locked witness and the inspection route (Japanese TEXT with ruby preserved plus STILL_IMAGE for illustrations and any image-rendered text), reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator.

The independent specialist receives the same witness and full unit and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential relational sequence: a voiced stance toward love and what happens around it, a declaration, refusal, misunderstanding or disclosure between people, or a change in how two people treat each other. The specialist reconstructs who says and does what, what each participant knows and believes, what the narration presents and from whose perspective, how each person responds, and what persists afterwards, tying each step to exact passages and a named person's decision, knowledge or response, and keeping each direction of the relationship separate. If adequate inspection finds no consequential sequence of that kind, the specialist records that result with the passages inspected and takes another dimension the volume warrants, such as narration and focalization, address and register shifts, the social world or ordinary conduct; the transaction records the reason.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests whether a stated stance has been taken as the text's verdict or as the holder's settled state, whether the narrator's reading of another person's feelings has been adopted as that person's feelings, whether one direction of a relationship has filled the other, whether a romance-genre arc or an outside synopsis has supplied events, motives or outcomes, whether a late disclosure has been treated as present-time development or as foreshadowing found by hindsight, whether a ruby gloss has been collapsed to one layer, whether an illustration has overridden the prose, whether an age has been inferred rather than stated, whether material under the age, consent and sensitive-framing gate has been described beyond framing level or left without an owner flag, and whether Japanese wording or another person's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge states, story-time placement, character and relationship states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, passages each participant inspected, located observations, alternatives, review challenges, every sensitive-framing record with its owner flag, and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open and reconciles the shared records once.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. A pair, a friend group or a household may earn its own study when group-level dynamics recur independently of the individual edges. A stance study needs the stance's holder, its recurrence across situations, checked counter-instances and the conduct that fits or strains it. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships including affection and refusal in each direction, the stance toward love and its vocabulary, the social world, narration and text form, and Japanese expression and address. The stance and narration responsibilities are mandatory because the title makes a stance toward love its subject and a focalized romance narration is expected to carry much of the interior evidence; they do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary.

The character argument retains stated stance versus conduct, self-report and epithet versus shown behavior, the narrator's reading of a person versus that person's own account, thought versus speech, comic presentation versus persisting state, ordinary versus romantic or conflict context, actual development versus new disclosure, and counterexamples. Material under the age, consent and sensitive-framing gate enters studies only at framing level, with its owner flag cited.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal and knowledge state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters. Record identity, source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/AKK_<subject>_MONOGRAPH.md`. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check witness and render basis before interpreting a discrepancy. Then verify source layer (narration, speech, thought, message, document, illustration, caption), ruby layer, wording, attribution, story time, disclosure order and frame. Distinguish narrated withholding, a later reveal, a character's error, belief or pretence, a stance voiced for effect, comic exaggeration and genuine inconsistency. Never "correct" the text from an outside synopsis, an adaptation or genre expectation.

Production order: source binding and authorized OPEN run → ordered volumes 01–03 with synchronized person, narration/text/illustration and claim state → semantic checkpoints after volume 01 and at completion of volume 03 → source completion audit → longitudinal reconciliation, including a disclosure audit that rereads earlier knowledge, stance and relationship states at their own horizons → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze. Checkpoints may move to source-earned structural boundaries once inspection reveals them, with the change recorded in §8.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate text, ruby and image route, owner scope and OPEN state |
| Unit completion | Full causal, relational and counterreading prose, coverage with focalizer table, required updates and exit freeze |
| Title premise | Each title cue (愛 and 恋, くだらない and its holder, the genre expectation) recorded as confirmed, revised, retired or open from located passages at each volume's exit |
| Age, consent and sensitive framing | Every age recorded only as stated or UNVERIFIED; every instance touching the gate recorded at framing level with an owner flag raised and listed in the manifest; no quotation or elaboration of such material in any artifact |
| Bonus and other-time placement | Accepted record, from the unit's own text and apparatus, placing any bonus piece or section set at another time before its events join main-sequence states |
| Sequential completion | Actual authorized coverage; three supplied volumes are not by themselves a completeness claim |
| Disclosure reconciliation | Knowledge events, stance changes, REVEALED_NOT_NEW tags and earlier claims checked against later disclosures without hindsight rewriting |
| Longitudinal reconciliation | Person, knowledge, edges, stance, address, expression and form patterns and claims align to one horizon |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person, relationship, stance and formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded; owner flags listed with their review state |
| Final validation | Witness, causal/counterreading, outside-synopsis and genre contamination, framing-level compliance, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: volume/witness/scene horizon, story time, age as stated or UNVERIFIED, situation and stakes, stance toward love as stated and as enacted, interlocutor and audience, speech, behavior, narrated interiority and focalizer, report, observer role and inference, knowledge state, locator, reading and claim route, Japanese status, counterevidence and limits. Narrated thought, a narrator's reading of another person and comic rendering are observation channels, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + current state + knowledge → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. A stated stance is modeled as one input among others, not as a rule that fixes conduct. Appraisal leads to objective, speech act, relationship filter, address term, Japanese register and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Outside synopses, fan analysis and romance-genre stereotypes cannot supply missing psychology. Models never generate sexual or romantic content involving any person whose age is stated as a minor or is UNVERIFIED; affection and sensitive framing enter a model only as bounded, non-explicit states or response families, and material under the age, consent and sensitive-framing gate is not modeled beyond framing level.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release; a decision or a relational outcome withheld from the model author is a natural diagnostic opportunity. Material already seen, or known from outside sources, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. Review after the first accepted volume, at the first title-premise decision, at source-earned structural boundaries, on any new source or edition, at sequential completion, before specialists and synthesis, and before release.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, stance records, sensitive-framing records and their owner flags, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2027-01-02 | INITIAL one-lane light-novel architecture with title-premise and age, consent and sensitive-framing gates; adaptation and outside synopses excluded; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, placement records, monographs, relationship, stance and formal studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

A local executor with verified Japanese TEXT access that preserves ruby, plus STILL_IMAGE access for illustrations and image-rendered text, owns readings and cumulative state. Fresh grounded synthesis is preferred for major retrospective work from a frozen evidence snapshot, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, source horizon, actual inspection state, open debts and owner flags, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, narration/text/illustration and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
