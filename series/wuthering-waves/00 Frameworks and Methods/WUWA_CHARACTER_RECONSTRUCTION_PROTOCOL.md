---
series: WUWA
artifact_type: character_reconstruction_protocol
scope: CHARACTER_ANALYSIS_AND_SIMULATION
source_boundary: "Versioned semantic, textual, voice, message, and audiovisual evidence routed from the WUWA Drive evidence plane"
generation: V0.4
status: canonical
release_state: mutable_active
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# WUWA character reconstruction protocol

## Goal

Produce a source-grounded character model capable of literary explanation and bounded unfamiliar-situation prediction without collapsing the character into an archetype, a timeless trait card, one relationship, one dub, or one evidentiary modality.

The preferred reconstruction order is deliberately staged. Textual and machine-audio evidence establish the initial model before audiovisual evidence is used to test, extend, qualify, or contradict it. Human perceptual listening is an optional post-reconstruction addendum rather than a prerequisite for a complete integrated reconstruction.

## Current authority before audiovisual completion

An owner-accepted, source-grounded textual and audio reconstruction is current analytical authority for its declared evidence scope even while audiovisual review remains pending. Use `status: active_provisional`, `supersedes: []`, `superseded_by: []`, and `do_not_use_as_current_authority: false` unless an actual supersession relationship applies. Reserve `draft_noncurrent` and veto=true for an unaccepted draft or another independently justified noncurrent state; missing AV alone is not such a reason.

Authority, source coverage, modality completion, and confidence are separate dimensions. Keep exact textual language coverage, usable audio denominators, performed machine analyses, unavailable context, and unresolved questions visible. Current authority does not mean complete audio profiling, direct listening, audiovisual hardening, or perfect fidelity. Do not promote an unperformed pass by changing metadata.

AV-dependent claims about camera, gesture, blocking, design, editing, music, or performed nuance remain OPEN until the appropriate evidence is reviewed. A material AV contradiction may revise an affected claim or dependent state model; it does not retroactively invalidate every independently supported textual finding. There is no default numerical fidelity penalty or confidence score for a missing modality.

Generate substantial accepted pre-AV packets with the complete authority quartet from the outset. A local staging location or `PRE_AV` filename does not itself imply a noncurrent model. The owner-adopted authority takes effect through the governed Git integration; packet collection plans remain plans. Refer to `WUWA_CHARACTER_FOLDER_CONTRACT.md` for artifact roles and publication metadata.

## Phase 0 — authority and scope

1. Read the WUWA current-state map and source boundary.
2. Resolve the character through the Drive evidence bridge and identity crosswalk.
3. Record the pinned source generation, languages, materialized modalities, missing surfaces, and future-version exclusion.
4. Decide whether the operation is a new reconstruction, update, reread, or model-only compilation.
5. Record which audiovisual surfaces are already materialized and which remain references only.
6. Record what the operator has already seen. A packet, its indexes, the title ledgers and the corpus map all contain knowledge up to 3.6.0. Anyone who has read them can do retrospective character work. They cannot supply a prospective account of a story block inside that horizon.

Character work at a stated horizon does not wait for a sequential reading of the whole story. It needs the story sequences that its own claims cover, verified and read in context. An account of development needs every main-story sequence of that person in the horizon; the [folder contract](WUWA_CHARACTER_FOLDER_CONTRACT.md#bounded-character-and-relationship-studies) gives the conditions for any claim that someone changed.

## Phase 1 — identity and occurrence adjudication

Before interpretation:

- enumerate accepted technical IDs and alternate forms;
- preserve compound speakers as compound;
- review hidden/generic candidates at exact locators;
- distinguish speaking, mention/context, message, archive, gameplay-only, and audiovisual-only identities;
- record unresolved occurrences instead of forcing attribution.

A character model built on contaminated attribution is invalid regardless of prose quality.

## Phase 2 — chronological and state reconstruction

Build working state slices from demonstrated changes in memory, role, goals, relationships, institutions, or durable behavior. Type each slice:

- developmental state;
- persona/form;
- operational context;
- relationship state.

Do not use patch order as diegetic chronology without support. Do not promote every costume, mission, combat mode, or temporary mood into a state.

This phase establishes a working chronology. Later audiovisual evidence may revise scene identity, temporal ordering, state boundaries, or contextual distinctions. Such revisions must preserve provenance rather than silently rewriting the earlier basis.

## Phase 3 — complete textual reading

Read source material in bounded sequence, including where available:

- main/companion/event story context;
- favor/archive stories and words;
- profile, materials, skill and item descriptions when narratively relevant;
- WavesLine/messages;
- public retellings, plays, summaries, and institutional descriptions;
- multilingual witnesses for high-value claims.

Treat summaries and public myths as reception evidence unless they are independently confirmed.

## Phase 4 — ordinary-life extraction

Actively search for low-stakes evidence. Record facts and limits concerning:

- food and drink;
- rest, sleep, routine, sensory attention;
- hobbies, leisure, music, dance, art, games, travel, crowds, solitude;
- gifting and shared activity;
- practical skills, deficits, learning, money, shopping;
- humor, embarrassment, praise, boredom, frustration;
- casual social initiative and conflict.

Ask: **What does this person do when nothing important is happening?**

## Phase 5 — speech and interaction

Model speech by state, situation, and relationship:

- public/private/crisis registers;
- directness, hesitation, disclosure, questions, commands;
- reassurance, teasing, disagreement, apology, praise response;
- terms of address and relationship markers;
- recurring rhetorical structures;
- localization-stable features and witness-specific differences.

Separate textual-register findings from performed-voice interpretations. Do not infer emotion or acting intent merely from waveform measurements.

## Phase 6 — comprehensive machine voice analysis

When usable audio exists, process the complete feasible corpus according to `WUWA_MACHINE_VOICE_ANALYSIS_PROTOCOL.md`.

The output should establish reproducible measurements, distributions, variant coverage, outliers, and review cohorts. It must not invent emotion labels or convert acoustic measurements into unmarked claims about personality, motivation, or acting intent.

Machine voice analysis is part of the normal reconstruction workflow when audio is materially available. Human perceptual listening is not required at this stage.

## Phase 7 — provisional modality-local claim construction

After textual/contextual reading and machine voice processing, construct provisional claims that are explicit about their evidentiary basis.

For each material claim record:

- proposition;
- state/situation/relationship scope;
- positive evidence;
- counterevidence;
- rival explanation;
- confidence;
- extrapolation limit;
- modalities reviewed;
- materially relevant modalities not yet reviewed.

Claims produced before audiovisual review may be current, accepted textual/audio findings. They are not yet fully multimodal findings when relevant AV evidence remains unreviewed; record that distinction on the affected claims without vetoing the whole reconstruction.

Prefer claims that constrain predictions and can be falsified.

## Phase 8 — audiovisual evidence hierarchy and nomination

When audiovisual material is materially available or can reasonably be collected, perform an evidence-hierarchy pass before bulk acquisition.

Classify candidate material by source type and analytical responsibility. Relevant categories may include:

- canonical story cutscenes;
- scripted in-engine story or dialogue sequences;
- companion/event sequences;
- character archive/profile imagery;
- official character showcases;
- official trailers and promotional videos;
- character splash art and key art;
- official promotional illustrations;
- marketing composites or other stylized promotional material.

For each category, distinguish at least:

- **diegetic authority** — whether the depicted event or behavior occurs within the story/world;
- **representational authority** — whether the material is an official depiction of appearance, movement, design, or presentation;
- **interpretive authority** — how strongly the artifact can support a claim about personality, behavior, relationships, or state.

Do not treat lower-diegetic promotional material as useless. Route it to the questions it can actually answer.

The output of this phase is a bounded audiovisual collection plan, not an indiscriminate media dump. Prioritize material that can test or materially extend the reconstruction, including:

- high-emotion and low-emotion states;
- ordinary/default conversational states;
- contrasting interlocutors and relationship states;
- deception, hesitation, conflict, intimacy, embarrassment, anger, fear, confidence, or restraint where relevant;
- identity or state-transition scenes;
- recurring gestures, posture, movement, or physical mannerisms;
- costume/design reveals and repeated visual motifs;
- scenes where staging, framing, or animation materially contributes to interpretation;
- showcase or promotional material that exposes relevant movement or visual language not represented in story footage.

## Phase 9 — targeted audiovisual acquisition and analysis

Acquire the material selected in Phase 8 and preserve its source identity, provenance, date/version where relevant, and relationship to the textual/quest evidence.

Analyze only what the material can support. Relevant domains may include:

- facial expression;
- gesture and posture;
- body language and physical mannerisms;
- blocking and interpersonal distance;
- staging and spatial relationships;
- costume and character-design evidence;
- repeated visual motifs and iconography;
- shot composition and framing;
- animation/performance choices;
- combat embodiment where narratively relevant;
- differences between diegetic behavior and promotional presentation.

Do not collapse promotional framing into diegetic behavior. A trailer, splash image, showcase, or marketing illustration may establish official representational framing without establishing that the character habitually behaves that way in-story.

Where practical, use audiovisual evidence as a structured second-pass test of provisional textual and machine-audio claims. Record whether it:

- preserves;
- strengthens;
- qualifies;
- scope-limits;
- contradicts;
- or leaves open

the earlier proposition.

## Phase 10 — integrated claim construction

After all materially available mandatory modalities have been reviewed, convert accepted provisional findings into integrated claims.

For each material integrated claim preserve:

- proposition;
- state/situation/relationship scope;
- textual/contextual support;
- machine-audio support where relevant;
- audiovisual support where relevant;
- counterevidence;
- rival explanation;
- confidence;
- extrapolation limit;
- unresolved modality conflicts.

A strong integrated claim does not require every modality to agree. It requires disagreement to be visible rather than averaged away.

If a relevant modality is unavailable, say so. Lack of materialized evidence is not evidence of absence.

## Phase 11 — integrated monograph and specialist profiles

A substantial text/audio monograph or source-facing deep dive may serve as the current provisional interpretive center as soon as its evidence scope is reviewed and accepted. Later audiovisual integration hardens that current model. Reserve the description of a fully integrated multimodal monograph for work whose relevant available passes have actually been integrated.

Split ordinary-life, relationship/state, speech/voice, design/visual, or other specialist material into standalone homes only when evidence density warrants repeated retrieval.

The monograph must include rival readings rather than merely presenting the most elegant thesis. It must distinguish source-grounded character conclusions from localization-specific or promotional presentation effects.

A character may receive and use a current bounded textual/audio reconstruction while AV is unavailable, uncollected, or awaiting review. State those different limits accurately and retain a claim-driven hardening plan; current authority never implies `audiovisually_hardened`.

**Qualification.** Record each assessed person in the [qualification section of the character index](../07%20Evidence%20and%20Indexes/WUWA_CHARACTER_INDEX.md#qualification-and-currentness), with an outcome from section 5.5.1 of the [project initiation policy](../../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md). List an unassessed person as unassessed.

**The portrait.** The deep dive named by the packet router is this project's established equivalent of a character monograph until an integrated monograph replaces it. Each packet has one current portrait. Adoption as current authority is not `COMPLETE_AT_BOUNDARY`. That outcome needs two separate reviews: whether the portrait can be used on its own, and whether it is faithful to the source. A reviewer other than the author is preferred.

## Phase 12 — operational model

A model may be based on text and audio alone or on fully multimodal analysis; state which. Work that awaits audiovisual review may support a current model within its declared scope. A model needs accepted analysis. It does not need an integrated monograph first.

**12a. Readable model.** State the model for a human reader in `WUWA_<CHARACTER>_RECONSTRUCTIVE_PROFILE_PRE_AV.md`, or in its successor when a later evidence generation renames it. A new model has `artifact_type: character_reconstruction_model`; existing files keep their types. New and generally revised models follow the thirteen headings of the [Character Reconstruction Editorial Standard](../../../governance/analytical-methods/CHARACTER_RECONSTRUCTION_EDITORIAL_STANDARD.md), or its short outline where coverage is limited. Each rule states when it applies, its trigger, how the character appraises the situation, the expected behavior, exceptions, evidence and alternatives, what would disconfirm it, and its status. Accept a new interpretation in the evidence matrix, claim ledger or portrait first. The model follows.

**12b. Compiled package.** Compile the JSON package from the readable model when a consumer needs one. Some earlier packages were compiled directly from the accepted analysis, and three packets have no readable model yet. A package compiled from a readable model keeps its rule IDs. Every package selects a state before predicting and carries the abstentions. A packet without a JSON package is not incomplete for that reason. Compilation remains a separate completed operation.

Do not include generated scenes as evidence.

Do not encode a localization-specific or promotional-only performance feature as a universal character trait without support.

## Phase 13 — checking and testing

Several different activities have been called tests. Keep them apart. Name the class in every result, and record the three exposure facts of the [reconstruction pass protocol, section 10.3](../../../governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md#103-exposure).

| Class | What was done | Outcome exposure | What it can show |
|---|---|---|---|
| `integrity_check` | A script verified IDs, counts, joins and authority fields | Not applicable | The files agree with each other and with the source index |
| `constraint_probe` | A reader checked that the model contains the limit a scenario needs, and recorded a verdict. No answer was generated | `NO_GROUND_TRUTH` | Known risks are covered |
| `generated_answer_probe` | A separate respondent answered from the model alone, and a separate judge assessed the answer | `NO_GROUND_TRUTH` | Usability, individuality, abstention |
| `retrospective_encounter` | The model was compared with a scene its author knew | `SOURCE_KNOWN_RETROSPECTIVE` | Internal consistency |
| `masked_encounter` | The respondent had not seen the outcome, but the model was built with it | `MASKED` | The model can be used to recover known conduct |
| `withheld_encounter` | A whole scene was kept from the model, its authors and the respondent, by a recorded design | `HELD_OUT` | Limited predictive evidence |
| `prospective_prediction` | The answer was frozen before anyone on the run had read the material | `PROSPECTIVE` | Predictive evidence |

Score a comparison with a source scene by the outcomes in [section 14 of the generic character method](../../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md#14-prospective-freeze), and an answered scenario as section 10.4 of the pass protocol directs. Report counts and failures, never a percentage. Correct abstention counts as a success and needless abstention as a failure. A result belongs to the model version that was tested. Changing a rule because of a result makes that result retrospective for the new version. Check every new or generally revised model with at least a constraint probe across the applicable topics in the [folder contract](WUWA_CHARACTER_FOLDER_CONTRACT.md#model-checks-and-tests). Scenarios without a recorded verdict are probes written, not probes run.

**What is possible for the current packets.** Their authors read each character's selected 3.6.0 collection, so those scenes can never be withheld for these packets. Three routes remain, and each needs its own authorization.

| Route | Design | Class it can earn |
|---|---|---|
| Unread scenes in the pinned `flowState` | A custodian who writes no model lists the subject's occurrences in the named source classes; removes everything in the packet's Drive collection, cited in any project document or covered by the Chapter II pass; and seals the remaining whole scenes by digest. A scene is used once and then becomes ordinary evidence | `HELD_OUT` only if the packet's collection manifest shows that the scene was not supplied to the author, and the author or the record confirms that it was not read. If either is unknown, `MASKED` |
| Content after 3.6.0 | Model version, state, situation and expected behavior are frozen before the new release is taken in. Such content may already be public, so latent knowledge is recorded | `PROSPECTIVE` |
| A prospective story run | A packet-only story reader freezes expectations about people before each block. After the reading is accepted, the integrator compares them with packet claims. The reader never sees a packet | `HELD_OUT` for the reader's own expectations, because others on the run have read the block. For a packet it is an independent reading of the same scenes, not new evidence |

**Record of a withheld test.** `WUWA_<CHARACTER>_WITHHELD_TEST_<nn>.md` in the packet's `04 Validation and Readiness/`, with `artifact_type: model_withheld_test`. It holds the design, the digest of the sealed set, the custodian's role, the frozen answers, the control and the adjudication. The sealed scenes stay outside Git. The custodian writes no model and does not judge. Commit the design and the frozen answers before any sealed scene is opened. Until the result is accepted, the file stands beside the packet folders as a draft, like a [bounded study](WUWA_CHARACTER_FOLDER_CONTRACT.md#bounded-character-and-relationship-studies). If the owner has authorized a prospective story reading of the same scenes, the test waits until that reading is frozen.

Each withheld test has a control: the same question answered from a generic sketch or from no model. Without one, success may show only that the respondent already knows the game.

## Phase 14 — integrated revision and hardening

Revise the monograph, specialist profiles, and compiled model in response to fidelity failures, modality conflicts, newly materialized mandatory evidence, or demonstrated state/chronology errors.

Preserve earlier measurements and provenance. Revision should state whether a prior claim was preserved, strengthened, qualified, scope-limited, contradicted, rejected, or left open.

When a story reading and a packet disagree, use the [reconciliation](WUWA_LONGITUDINAL_STORY_ANALYSIS_ARCHITECTURE.md#reconciliation-between-the-missions) in the longitudinal architecture. Neither a packet's authority state nor a reading's recency settles the question.

A reconstruction may be considered fully integrated across the materially available mandatory modalities after this phase even if no human perceptual listening addendum has been performed.

## Register, quotation and translation

Write analytical prose in English, in the register set by [section 15 of the handoff contract](../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md), and run its section 15.6 check before acceptance. Quote the zh-Hans anchor and follow it at once with an English translation in parentheses. Mark the translation as working or official. Quote ja, ko or en only when that witness is the point, and name it. When a claim depends on a choice of wording, give the alternative and say what changes. A difference between official versions is a finding about localization, not a change in the character. Written register is not performed voice. Earlier accepted packets are not converted; apply this to new text and to passages under revision.

## Optional addendum — human listening and performance annotation

Human perceptual review is optional and occurs after the integrated reconstruction unless a specific research question explicitly requires it earlier.

Its purpose is to test the completed reconstruction against human perception of performed voice, especially where text and reproducible acoustic measurements cannot capture qualities such as perceived warmth, guardedness, playfulness, brittleness, intimacy, restraint, formality, embarrassment, or other performance impressions.

Use machine-selected exemplars, outliers, state transitions, major claim lines, counterexamples, and cross-language contrasts rather than requiring exhaustive listening by default.

Keep three levels separate:

1. **low-inference observation** — audible pauses, laughter, sighs, breathiness, clipping, prolongation, pitch/register shifts, tempo changes, tremor, loudness contrasts, and similar directly perceivable features;
2. **interpretive performance judgment** — perceived affection, irritation, embarrassment, teasing, guardedness, formality, vulnerability, detachment, or similar listener judgments;
3. **character-level inference** — broader claims such as defensive humor, relationship-specific softening, or one dub presenting a systematically different persona.

Human perceptual judgments must be labeled as such. They do not become objective measurements merely because they are recorded systematically.

Where multiple languages are reviewed, distinguish performance-specific characterization from localization-stable characterization. A feature found strongly in one dub but weakly or not at all in others should not silently overwrite the underlying character model.

The preferred output is a separate artifact, for example:

`<CHARACTER>_HUMAN_VOICE_PERFORMANCE_ADDENDUM.md`

For each reviewed finding, record whether human listening:

- preserves;
- strengthens;
- adds nuance;
- revises;
- downgrades;
- contradicts;
- rejects;
- or leaves open

the existing interpretation.

Human review may recommend reopening an integrated claim. It must not silently overwrite the canonical monograph or delete reproducible machine measurements.

**Human performance review is not a prerequisite for an integrated character reconstruction.** It is optional perceptual enrichment and audit. The main reconstruction must remain reproducible without undocumented dependence on the project owner's subjective listening impressions.

## Completion states

Core reconstruction states:

- `textually_reconstructed`
- `machine_voice_profiled`
- `audiovisual_hierarchy_completed`
- `audiovisually_hardened`
- `integrated_reconstruction_completed`
- `model_compiled`
- `fidelity_checked`, always with a class from Phase 13, for example `fidelity_checked: constraint_probe`
- `withheld_tested`
- `prospectively_tested`

A packet that recorded `fidelity_checked` without a class before V0.4 of this protocol is read as `constraint_probe` if its file records results, and otherwise as probes written. `withheld_tested` and `prospectively_tested` are separate states, and no current packet holds either.

Optional human-performance enrichment states:

- `human_performance_partially_reviewed`
- `human_performance_hardened`

These are independent dimensions, not a single false "complete" flag. None is a substitute for the separate current-authority quartet. An accepted pre-AV packet may be `active_provisional` and current before `machine_voice_profiled`, `audiovisually_hardened`, or `integrated_reconstruction_completed` is achieved, provided its actual evidence scope and incomplete responsibilities are explicit.

A character can legitimately be `integrated_reconstruction_completed` without either human-performance state. Conversely, human-performance review does not substitute for missing textual, identity, or materially available audiovisual evidence.

## Revision history

- 2026-12-31: V0.4. Added the exposure record in Phase 0, qualification and the portrait in Phase 11, the readable model in Phase 12, named classes of checks and tests in Phase 13, the link to reconciliation in Phase 14, and the section on register and quotation. The former Phase 13 topic list moved to the folder contract with its dub-transfer and promotional-framing items. Phases 1 to 10 are unchanged. No packet was changed.
