---
title: "Shimoneta — synthesis architecture"
series: shimoneta
artifact_id: SHN_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
generation: SHN-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL two-lane light-novel longitudinal architecture and derived-use contract under a binding minor-protection gate"
source_boundary: "Japanese light-novel volumes 01-11 (volume 09 in two packages) and the EX volume metadata verified; no narrative admission or inspection"
canonical_home: series/shimoneta/SHN_SYNTHESIS_ARCHITECTURE.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
architecture_lifecycle: INITIAL
governing_method: SHN_ANALYTICAL_METHOD.md
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Synthesis architecture

## 1. Purpose and authority

SHN-G1 is the single project at `series/shimoneta/`, routed by [the current entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md). It pairs [the analytical method](SHN_ANALYTICAL_METHOD.md) with this architecture; no earlier architecture exists or is superseded.

The governing source is the Japanese light novel 下ネタという概念が存在しない退屈な世界, numbered volumes 1–11 (volume 9 in two packages with identical reading-order text per the import audit), creator metadata 赤城大空, with the EX volume 下ネタという概念が存在しない退屈な世界○EX as a second, separately placed lane. None has been inspected. The intended corpus explains character development, directed relationships, alliances and factions, the regulation of expression and public morals as the text establishes it, enforcement, surveillance and organized resistance, information control and concealed identities, comedy, satire and wordplay, narration and focalization, ruby, masking characters and typography, and Japanese register and address, without importing the anime or any other adaptation.

The [minor-protection gate](SHN_ANALYTICAL_METHOD.md#minor-protection-gate) binds every artifact this architecture routes. Nothing below loosens it.

Canonical authority is INITIAL procedure only. No literary finding, character model, owner run or independent review approval is claimed.

## 2. Evidence topology and artifact homes

The [source inventory](SHN_SOURCE_INVENTORY.md) owns thirteen witness aliases, witness verification, edition questions and source gaps. The numbered lane (LN) is the governing evidence for the work. Its volumes 01–11 are prospective primary witnesses after authorized admission; volume 09's working witness is `SHN-JP-V09-W01`, and `SHN-JP-V09-W02` is a comparison witness that is not read as a second unit. The EX lane (LN-EX) holds one volume with its own horizon, an unverified form and an unassessed placement. Apparatus (covers, colour inserts, illustrations, any comic pages, character pages, afterwords, bonus material, publisher material) stays component-specific. The anime, its performances, any manga or other adaptation, translations, web material and fan reference material are excluded; a further edition or lane would need new witness rows and a comparison gate before any merged claim.

Day-one homes: method, architecture, source inventory, [person/relationship ledger](SHN_PERSON_RELATIONSHIP_LEDGER.md), [regulation and resistance ledger](SHN_REGULATION_AND_RESISTANCE_LEDGER.md), [narration, text and illustration ledger](SHN_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER.md), [claim ledger](SHN_CLAIM_REVISION_LEDGER.md), entrypoint, [producer review](SHN_BOOTSTRAP_REVIEW.md) and routing descriptor.

The person ledger holds typed identity (with stated age and minor status), state, knowledge, directed-edge, bond, address, expression and qualification schemas. Bond records exist because alliances, organization membership, school offices and kinship are expected to recur and carry formal as well as personal meaning. The regulation and resistance ledger exists because the title names a world without the concept of crude or sexual humour and general knowledge describes a law against such expression and a group that resists it; it keeps text-established rules apart from doctrine, institutional practice and character accounts, treats each enforcement act and each act of resistance as a sequence, records surveillance apparatus from what the text establishes, and records information control as knowledge states that need evidence. If inspection retires that premise, the unused record types stay empty, the decision is recorded in the history table and the ledger continues for whatever institutions the text does establish. The narration, text and illustration ledger exists because focalization, comic register, wordplay, coined substitute terms, ruby glosses, masking characters and typography are expected to carry meaning in a work about suppressed expression, and because volumes 01 and 04–06 report unusual illustration or image counts. None of these ledgers replaces full prose. Every record carries a lane value (LN or LN-EX); EX records stay unmerged until the EX placement gate passes.

Every record that the minor-protection gate governs carries a `minor_protection_flag` field, and the current count is kept at the entrypoint. Such a record holds a neutral category, participants by key, function, framing channel, consequence and locator only.

Future `readings/` holds each volume's full argument. `checkpoints/` freezes actual tranches; `studies/` holds earned character, relationship, regulation, resistance, satire and formal arguments; `reconstruction/` holds evidence maps, models and tests; `audits/` holds real reviews. Create each folder with its first artifact.

## 3. Sixteen-duty contract

| Duty | Implementation |
|---|---|
| 5.1 Scope/authority | §1 and entrypoint; no narrative or run authority inferred; minor-protection gate binding |
| 5.2 Source model | §2 and source inventory; numbered lane, EX lane, volume 09 comparison witness, apparatus classes, edition questions, excluded anime/adaptation/translation/fan material |
| 5.3 Sequential output | Method complete-volume contract; full prose plus every cumulative home; required [current-unit story synopsis](SHN_ANALYTICAL_METHOD.md#current-unit-story-synopsis); content notice and flag list |
| 5.4 Infrastructure | Person, regulation/resistance, narration/text/illustration and claim ledgers with typed schemas and history |
| 5.5 Character/relationships | §5 and reconstruction §7 |
| 5.6 Specialists | §4–5; regulation and doctrine, enforcement and surveillance, resistance, information control and concealed identity, comedy and satire, narration and text form, earned homes |
| 5.7 Source route | Claim → reading/study anchor → lane/volume/spine member/paragraph (and ruby or illustration) |
| 5.8 Revision | Claim ledger; earlier arguments, freezes and dependent work retained |
| 5.9 Time/knowledge/continuity | Separate publication, disclosure, story-time, knowledge and admission orders; knowledge events including disclosure of concealed identities; per-lane horizons; REVEALED_NOT_NEW; placement records for other-time material and the EX volume |
| 5.10 Contradiction | §6; lane, witness, layer, ruby, masking and attribution checks precede reconciliation |
| 5.11 Dependencies | §6; evidence stabilization, placement, minor-protection audit and specialists precede full integration |
| 5.12 Extension | §8; recurring independent evidence earns a new home |
| 5.13 Gates | §6; admission, reading, placement, witness comparison, minor protection, reconciliation, readiness, validation and freeze distinct |
| 5.14 Reasoning | §9 roles and classes |
| 5.15 Mutable/frozen state | §8; source, forecast and model history preserved |
| 5.16 Retrieval | Sole entrypoint and exact evidence chain, §9 |

## 4. Responsibility matrix

| Dimension | Capture / cumulative home | Mature duty | Initialization |
|---|---|---|---|
| Decisions and development | Full causal reading; person states | Named-person interpretation mandatory | initialized |
| Knowledge, secrets and concealed identities | Knowledge-event fields; KNOWLEDGE and IDENTITY claims | Who knows, conceals or misrepresents what, and when; a person kept distinct from any assumed identity | initialized |
| Directed relationships | Independent edge events | Relational change and asymmetry mandatory | initialized |
| Alliances, factions and offices | Bond records; ALLIANCE claims | Joint action and each person's own contribution kept apart; formal and personal sides evidenced | initialized |
| Affection and romance as framed | Edge category fields per direction; AFFECTION claims | Adults only at minimum non-explicit level; any pair with a minor or UNVERIFIED age recorded by category and flagged | initialized |
| Law, doctrine and public morals | Rule records; LAW and DOCTRINE claims | Text-established rule separated from doctrine, practice and account | initialized |
| Enforcement and surveillance | Enforcement and apparatus records; ENFORCEMENT and SURVEILLANCE claims | Agent, authority, means, target, witnesses and consequence evidenced | initialized |
| Resistance and transgression | Resistance records; RESISTANCE claims | Aim, method category, concealment and consequence evidenced; prohibited material never described where the gate applies | initialized |
| Institutions | Institution records; INSTITUTION claims | Formal authority separated from claim, custom and rumour | initialized |
| Information control and suppressed knowledge | Information-control records; INFORMATION_CONTROL claims | Ignorance and knowledge as evidenced states; category level where the gate applies | initialized |
| Comedy, satire and wordplay | Wordplay and comic-register records; COMEDY and SATIRE claims | Functions kept apart; satire tested as a thesis, not assumed | initialized |
| Story chronology and placement | Placement and chronology records in the claim ledger | Other-time material and the EX volume placed by accepted records, not by disclosure position | initialized |
| Narration, focalization and reliability | Narration/text/illustration ledger plus full prose | Focalizer per section; reliability per act | initialized |
| Ruby, masking characters, typography and coined terms | Narration/text/illustration ledger | Base text and reading kept as separate layers; masking analyzed as form; masked content never reconstructed where the gate applies | initialized |
| Address, titles and naming | Address fields in person ledger | Names, readings, titles, honorifics, assumed names and their changes from text | initialized |
| Ordinary, low-stakes life | Contextual samples | Baseline and counterexample coverage | initialized |
| Japanese speech/thought/register | Source-verified expression samples | Written-expression interpretation; no performed voice; no quotation the gate bars | initialized |
| Illustrations and apparatus | Illustration records | Paratext corroborates or frames; never overrides prose | initialized |
| Minor protection, sexual content handling and stated ages | Identity age fields; sensitive-framing records with flags; ETHICS claims | Framing level only; ages only as stated; every flag reported to the owner | initialized |
| Other sensitive framing | Sensitive-framing records | Minimal non-explicit description; compulsion kept distinct from consent | initialized |
| Recurring motifs | Linked exact instances and counterexamples | Patterns justified, not assumed | deferred to recurrence |
| Theme | Claims derived from recurring conflict | Derived, not assigned | deferred to recurrence |
| Real-world legal, political or genre context | CONTEXT/EVALUATION claims with external basis | May frame questions; never establishes events, rules or knowledge | deferred |
| Reconstruction | Prospective coverage plus §7 | Derived models only when evidence is adequate | NOT_READY |
| Anime, adaptation, translation and fan-reference claims | Excluded | Not applicable without a separate source and assignment | N/A |
| Incidental detail | Local reading only | No persistent class without retrieval need | local-only |

### Independent regulation, resistance and relationship reading

For each future authorized reading of a volume in either lane, the principal verifies the locked witness and the inspection route (Japanese TEXT with ruby and masking characters preserved plus STILL_IMAGE for illustrations and any image-rendered text), reads the full unit and owns its single source-facing interpretation. The principal also acts as analytical integrator and keeps the unit's minor-protection flag list.

The independent specialist receives the same witness and full unit and works in a separate context before seeing the principal's draft. The default specialist assignment is the volume's most consequential sequence of regulation, enforcement or resistance: reconstruct who acted and under what claimed authority or aim, the rule or doctrine invoked, each participant's part, what each participant knew (including any concealed identity), the means used, the witnesses, how people and institutions responded and what it changed, tying each step to exact passages and a named person's decision, knowledge or response. If adequate inspection finds no consequential sequence of that kind, the specialist records that result with the passages inspected and takes another dimension the volume warrants, such as a directed relationship, an alliance's formation or break, a concealed identity's disclosure, comedy and satire, narration and focalization, address and register shifts or ordinary conduct; the transaction records the reason. The specialist works under the minor-protection gate and raises its own flags.

A separate critical reviewer reopens the marked sequence and a diagnostic comparison. The reviewer tests, first, whether any artifact breaches the minor-protection gate (description, quotation, paraphrase, example or speculation beyond category; an age assumed rather than stated; a missing flag); then whether doctrine, institutional practice or a character's account has been adopted as the rule, whether a comic device has been read as the text's verdict, whether satire has been assumed rather than shown, whether the analyst's own legal or political judgment has been presented as the text's, whether a late disclosure has been treated as present-time development or as foreshadowing found by hindsight, whether a person and an assumed identity have been merged or split against the text, whether one direction of a relationship has filled the other, whether a ruby gloss or masking character has been collapsed to one layer, whether an illustration has overridden the prose, whether anime, translation or fan-reference names, terminology or events have entered the reading, whether EX material has leaked into numbered-lane claims, whether volume 09's comparison witness has been read as a second unit, whether sensitive framing is described beyond need, and whether Japanese wording or another person's conduct limits the inference. Beyond that sequence, the reviewer challenges representative material claims across the reading: attribution, locators, horizons, knowledge states, story-time placement, character, bond and institutional states, missing counterexamples and substance lost during integration. Where practicable the reviewer inspects the evidence before seeing either account. Record prior exposure, freeze predictions before revealing outcomes and identify findings that lose independent or prospective credit after exposure.

The volume's ledger-update manifest is the transaction record. It lists participants, assignments, the actual separation of their contexts, access and horizon, passages each participant inspected, located observations, alternatives, review challenges, the minor-protection flags and each participant's open obligations. The principal records whether each material finding is adopted, qualified, rejected or left open, reconciles the shared records once and reports the flags to the owner before acceptance.

A reduced configuration is not pre-approved for any unit type. Interpretive roles start at `SUBSTANTIVE_ANALYSIS` and escalate individually for difficult or propagation-sensitive judgments. If the required access or independence is unavailable, record a capability blocker at the entrypoint and hold acceptance and frontier advance. [Source-reading policy](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)

## 5. Substantive studies

Assess individual portraits at the qualification gate below. A directed relationship study needs independent evidence for each side, consequential change and an explanatory question. An organization, faction or institution may earn its own study when group-level dynamics recur independently of the individual edges. A regulation, enforcement, resistance or satire study needs recurring patterns across several sequences with checked counter-instances. A small case may remain a bounded section.

The mature corpus must account for character and causality, directed relationships, alliances and offices, the regulation of expression and its doctrine, enforcement and surveillance, resistance and its methods, information control and concealed identities, comedy, satire and wordplay, narration and text form, and Japanese expression and address, with the EX volume as a bounded separate account until its placement is accepted. The regulation, resistance, information-control and narration responsibilities are mandatory because the premise, concealment and focalized narration are expected to carry much of the causal and interior evidence; they do not require isolated documents if substantial integrated sections explain them. A role-gap review records the carrying sections and a reason when separate specialists are unnecessary. Every study obeys the minor-protection gate; a study whose argument could not be made without breaching it is bounded to what the gate allows and records that limit.

The character argument retains self-report and epithet versus conduct, an enforcer's or resister's account versus the text's evidence, doctrine versus established rule, a person versus an assumed identity, thought versus speech, joint action versus individual contribution, public act versus private decision, comic presentation versus persisting state, ordinary versus enforcement, resistance or crisis context, actual development versus new disclosure, and counterexamples. EX evidence about a person enters character synthesis only under an accepted placement record.

No universal word cap applies. Depth is judged by preserved causal mechanisms, warrants, significant evidence, competing explanations, names, directionality, temporal and knowledge state and limits. Ledgers are retrieval apparatus, not miniature substitutes for prose.

At character and specialist readiness, record each assessed person as a Qualification record in the person/relationship ledger, including supporting characters and adults. Record identity, lane and source boundary, outcome, rationale, gaps, next review trigger and the portrait path once it exists. A qualified subject earns a standalone `studies/SHN_<subject>_MONOGRAPH.md`. For a minor or a person whose age is UNVERIFIED, the monograph's romantic and intimate dimension is limited to a neutral statement of category and locators under the minor-protection gate, with no description. Carry outstanding portraits through synthesis and release reviews, and reassess on material evidence changes. Check the portrait alone for a usable account of the person, then test fidelity separately against diagnostic source evidence, and reference both results from the qualification record. [Individual monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)

## 6. Reconciliation and completion gates

Check lane, witness and render basis before interpreting a discrepancy. Then verify source layer (narration, speech, thought, rule text, doctrine statement, broadcast, document, illustration, caption), ruby and masking layer, wording, attribution, story time, disclosure order and frame. Distinguish narrated withholding, a later reveal, a character's error, belief, deception or cover identity, comic exaggeration, EX divergence, witness difference and genuine inconsistency. Never "correct" the novel from remembered anime content or fan reference material.

Production order: source binding and authorized OPEN run → volume 09 witness comparison confirming W01 as working witness → ordered volumes 01–11 with synchronized person, regulation/resistance, narration/text/illustration and claim state → semantic checkpoints after volume 01, after volume 04, after volume 08 and at completion of the numbered sequence → numbered-sequence source completion audit → EX component classification and reading at its own horizon → EX placement assessment → longitudinal reconciliation, including a disclosure audit that rereads earlier knowledge, identity, rule and institutional states at their own horizons and a chronology reconciliation → corpus-wide minor-protection audit → role-gap and specialist readiness → studies → convergence → declared-scope synthesis → validation → freeze. The owner may authorize the EX volume earlier; it is then read under quarantine at its own horizon and its placement gate still precedes any merged claim. Checkpoints may move to source-earned structural boundaries once inspection reveals them, with the change recorded in §8.

| Gate | Acceptance condition |
|---|---|
| Bootstrap | Source-specific pair, controls and schemas; minor-protection gate in force; CLOSED, no run |
| Admission | Exact witness and ordered map, adequate text, ruby, masking and image route, owner scope and OPEN state |
| Minor protection (every unit) | Reviewer finds no breach of the gate; every flag listed and reported to the owner before acceptance |
| Unit completion | Full causal, regulation, resistance and counterreading prose, coverage with focalizer table, required updates and exit freeze |
| Sequential completion | Actual authorized coverage per lane; eleven supplied numbered volumes are not by themselves a completeness claim |
| Volume 09 witness comparison | Accepted record that W01 is the working witness and W02's differences are witness facts only |
| Other-time placement | Accepted record, from the unit's own text, placing any section set at another time before its events join present-time states |
| EX placement | Accepted record, from the EX volume's own text and apparatus, classifying its components and stating how each narrative piece relates to the numbered sequence before any merged claim |
| Disclosure reconciliation | Knowledge events, identity disclosures, institutional revelations, REVEALED_NOT_NEW tags and earlier claims checked against later disclosures without hindsight rewriting |
| Longitudinal reconciliation | Person, knowledge, edges, bonds, rules, enforcement, resistance, institutions, address, expression and form patterns and claims align to one horizon per lane |
| Corpus-wide minor-protection audit | Every artifact rechecked against the gate before specialists; breaches repaired with history and flagged |
| Specialist readiness | Role-gap and evidence audit; ordinary-context and channel limits stated |
| Specialist convergence | Conflicting person, relationship, regulation, resistance and formal claims compared; absent specialists explained |
| Integrated-synthesis readiness | Required arguments complete; debts resolved or legitimately bounded |
| Final validation | Witness, causal/counterreading, minor-protection, fan-reference and translation contamination, cross-lane leakage, explicitness, referential and repository checks |
| Release/freeze | Accepted exact scope and immutable history through the proper integration route |
| Model acceptance | Separate bounded model and independent testing; evaluator alone grades |

## 7. Reconstruction pathway and evaluation

The [generic reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§9–12 and 14–18 are adopted for model structure, dimension crosswalk and validation. Local constraints below are additional and the minor-protection gate overrides any adopted provision. The present state is NOT_READY; no subject or model exists.

Capture per subject and state: lane, volume/witness/scene horizon, story time, situation and stakes, office, membership and bonds in force, the rules and surveillance the subject is under as stated or shown, any concealed identity the subject holds and who knows it, interlocutor and audience, speech, behavior, narrated interiority and focalizer, report, observer role and inference, knowledge state, stated age and minor status, locator, reading and claim route, Japanese status, counterevidence and limits. Narrated thought and comic rendering are observation channels, not direct mind access. Ordinary contexts, negative-evidence opportunity and directional conditioning are represented or identified as gaps. EX states are modeled separately until the placement gate passes.

Keep evidence map, operational model and validation artifacts separate; monographs remain literary interpretation. Bind exact evidence-base commit, lane, source and temporal boundary, exclusions and version. Separate disposition, developmental state and temporary condition, with change-cause tags including REVEALED_NOT_NEW.

Rules use trigger + perceived stakes + institutional position + surveillance in force + current state + knowledge → response family, with inhibitors, overrides, exceptions, rival explanations and falsifiers. Appraisal leads to objective, speech act, relationship filter, address term, Japanese register and wording. No acoustic voice is modeled.

Confidence is HIGH/MODERATE/LOW/OPEN; distance D0 attested, D1 near variant, D2 new in-world or state, D3 cross-scenario with explicit assumptions. Abstain where evidence cannot constrain the response. Adaptation knowledge, fan analysis and genre stereotypes cannot supply missing psychology. Models never generate sexual content, and never romantic content involving a minor or a person whose age is UNVERIFIED; sexual content handling enters a model only as a bounded category label, and a model abstains wherever a response would require more.

Genuine held-out evaluation requires evidence withheld from the model author before fitting, with prior exposure disclosed. Freeze predictions before test release; a decision, an enforcement outcome or a disclosure withheld from the model author is a natural diagnostic opportunity. No forecast concerns sexual or romantic developments involving a minor or a person whose age is UNVERIFIED. Material already seen, or known from the anime, translations or fan sources, is a RETROSPECTIVE_CONSISTENCY_TEST. An independent reviewer records diagnostic opportunity, observed evidence and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED with reasoning.

Generated dialogue, scenes and predictions remain synthetic outputs, never source observations or world rules. No simulation is authorized. Discovery and capability registries remain the designated agents' responsibilities.

## 8. Lifecycle and preserved history

INITIAL. Review after the first accepted volume in each lane, after the volume 09 witness comparison, at source-earned structural boundaries, on any new source or edition, at numbered-sequence completion, after the EX placement decision, before specialists and synthesis, and before release. Any proposed change to the minor-protection gate needs owner review; it may be tightened by targeted edit but not loosened by an analysis session.

Role-gap results use SATISFIED/PARTIALLY_SATISFIED/MISSING/MISROUTED/TOO_THIN/NOT_APPLICABLE with exact home, evidence, impact and repair owner. Extend only for independent recurring evidence or retrieval need; backfill material gaps, not cosmetic symmetry.

The entrypoint, method, architecture and current indexes change by targeted edits with history. Witness bindings, observation events, enforcement and resistance records, forecasts and prospective freezes are append-preserving. Frozen readings receive errata and revisions, not rewrites. No fictitious run closure is created.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2027-01-02 | INITIAL light-novel architecture with numbered and EX lanes, volume 09 comparison witness and minor-protection gate; anime and other adaptations excluded; no narrative claims |

## 9. Execution and retrieval

Source and edition mapping uses BOUNDED_STANDARD. Readings and interpretive state use SUBSTANTIVE_ANALYSIS. Architecture, checkpoints, placement and witness-comparison assessments, minor-protection audits, monographs, relationship, regulation, resistance, satire and formal studies and models use DEEP_SYNTHESIS. Final propagation-sensitive convergence or adversarial review may use PREMIUM_QUALITY_FIRST with a stated rationale.

Eleven numbered volumes and an EX volume make this a long run under the [long-series protocol](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md). A local executor with verified Japanese TEXT access that preserves ruby and masking characters, plus STILL_IMAGE access for illustrations and image-rendered text, owns readings, checkpoints and cumulative state. Fresh grounded synthesis is preferred for major retrospective work from a frozen evidence snapshot, and the local integrator verifies source completion and preserves full arguments. Housekeeping, discovery and evaluator agents keep their separate authority. The bootstrap used metadata access only.

Transfers carry full artifacts with exact base and hashes, lane and source horizon, actual inspection state, open debts, the minor-protection flag list, canonical paths and preservation instructions, under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). Semantic acceptance, tests, publication and integration remain distinct.

Resume at entrypoint → method, architecture and source inventory → person, regulation/resistance, narration/text/illustration and claim records → full reading → exact source. Apply [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [archive](../../governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md), [reasoning](../../governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and [long-series](../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) governance.
