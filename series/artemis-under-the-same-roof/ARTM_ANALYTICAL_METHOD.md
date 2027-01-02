---
title: "Artemis Under the Same Roof — analytical method"
series: artemis-under-the-same-roof
artifact_id: ARTM_ANALYTICAL_METHOD
artifact_type: analytical_method
generation: ARTM-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL collected-volume manga method for one source lane; no narrative findings"
source_boundary: "Japanese main-series volume 01 import-audit and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/artemis-under-the-same-roof/ARTM_ANALYTICAL_METHOD.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Collected-volume manga analytical method

## Read the supplied edition

The source is the Japanese collected edition of 屋根の下のアルテミス, of which volume 1 alone is supplied, creator metadata 裏谷なぎ, with a 講談社 (Kodansha) publisher record cited by the import audit. [The source inventory](ARTM_SOURCE_INVENTORY.md) separates what is listed from what has been inspected; nothing has been inspected.

This method analyzes the supplied collected volume. It does not import any adaptation, translation, magazine or app serialization, retailer or publisher description, or web synopsis. None of those was checked for existence or content. Where an analyst has encountered any of them, they disclose that exposure before each unit and test their reading against it as a contamination risk, not as evidence.

The [architecture](ARTM_SYNTHESIS_ARCHITECTURE.md) defines where findings accumulate. This method adapts the [generic manga method](../../governance/analytical-methods/GENERIC_MANGA_ANALYTICAL_METHOD.md). All narrative sources are unadmitted and the lock is CLOSED. A future reading needs owner-defined units, a bound witness, owner confirmation that the copy's recorded access scope permits the use (given on 2026-12-12 for the retained volume 1 copy; ARTM-SRC-03 in the [source inventory](ARTM_SOURCE_INVENTORY.md)), verified STILL_IMAGE and Japanese TEXT access and consistent OPEN state.

## Title, genre and allusion discipline

Nothing about the story's people, setting or genre is known at bootstrap. The title supplies two cues that must stay hypotheses until the pages settle them:

- **"Under the same roof" (屋根の下).** The phrase commonly signals shared living, but the pages must establish who lives where, under what arrangement, since when and by whose decision. Do not assume a cohabitation premise, a romance, a family or a household before the first inspection confirms it.
- **"Artemis" (アルテミス).** The name may denote a character, a nickname, an in-world object or institution, a motif, or nothing the pages ever explain. Its mythological attributes (moon, hunt, wilderness, chastity, a twin) are not evidence about any character. A mythological reading enters only where the pages themselves invoke it, and then as a located allusion record with a rival reading.

Before each unit, the analyst records any genre or plot expectation brought from the title, covers or outside exposure, and after the unit states which expectations the pages confirmed, revised or left open. A title cue confirmed in volume 1 becomes evidence only from the locator that confirms it.

## Prospective units and source mapping

The default unit is the collected volume. Inside it, map the actual chapters or episodes the pages present, using their printed labels. Do not derive chapter boundaries from web numbering, serialization listings or processing chunks.

The audit records 203 spine documents and 203 images, consistent with a fixed-layout comic. Page completeness, reading order, colour pages and apparatus are unverified. Classify covers, colour inserts, title pages, character introductions, afterwords, bonus pages, publisher or retailer notices and previews of later volumes, each with its own spoiler horizon. A preview of a later volume is unadmitted later-horizon material, not volume 1 evidence, and is quarantined until a run names it.

Before each unit, disclose prior exposure and freeze entering knowledge. Separate what a participant knows inside a scene, what the completed volume establishes, and the project horizon. A newly disclosed fact about the past is REVEALED_NOT_NEW, not development. Because only one volume is supplied, every forecast about later events stays untestable until a later witness is separately acquired and admitted.

## Causality, shared space and individual behavior

Explain each meaningful movement in connected prose: the entering situation, named actors' perceived stakes and options, the choice or constraint, the consequence and the inferential warrant. Distinguish causes from coincidence, misunderstanding, an individual's assertion and an institutional, family or customary rule.

Where the pages establish shared living or shared space, treat its arrangement as context to be shown, not assumed: who controls the space, what rules or agreements are stated, which rooms or routines are shared or private, what each person knows about the others, and how the arrangement changes. Domestic routine, chores, meals, money and schedules are ordinary context worth recording when they recur. Proximity is not intimacy, and a convention of the genre is not evidence that the pages follow it.

Use source-established names within the disclosure horizon. Preserve nicknames, aliases and any deliberate concealment of identity. Keep actor, observer, thinker, speaker and recipient clear. Role labels such as roommate, landlord, sibling or classmate can explain position but cannot habitually replace known people.

Evidence labels are OBSERVATION, SELF_REPORT, NARRATOR_PRESENTATION, INFERENCE, HYPOTHESIS, EVALUATION and UNRESOLVED, with HIGH/MODERATE/LOW/UNRESOLVED confidence. Distinguish thought, spoken account and shown behavior. Another person's account of a motive is their belief until supported independently.

Separate stable disposition candidates, developmental state and temporary conditions. Preserve ordinary activity, humor and low-stakes interaction alongside conflict. An absent opportunity is a gap, not negative evidence. Relationships are directed and conditional: attraction, trust, dependence, irritation or care in one direction does not establish the reverse. Explain what changes and what remains asymmetric.

Where intimacy, age, authority, consent, privacy or harm becomes material, as it can in stories of shared living, separate behavior, framing, motive, consequence and judgment. Use the minimum detail needed, with locators. Comic or sympathetic presentation does not establish endorsement or consent, and disapproval is not inferred from the analyst's own norms.

## Japanese register and page form

Inspect Japanese speech, thought, narration captions, handwritten asides, diegetic writing, sound and state effects and ruby separately, with attribution confidence. Address terms, self-reference, politeness, sentence endings, omissions and silence need brief source-verified examples, labeled glosses and comparison across interlocutors. A change in address term between two people is a candidate relationship signal only with its context and a rival account. Private thought cannot become public speech habit; a translation cannot establish Japanese voice.

Read silent pages fully. Analyze panel arrangement, scale, framing, gaze, distance, grouping and isolation, backgrounds, gutters, repeated composition and withheld reaction when consequential. Domestic interiors, doors, walls and shared rooms may carry spatial meaning; record what is drawn before proposing that meaning. Describe feature → proposed effect → plausible rival account. A face is not unique inner-state evidence, a symbolic or chibi rendering is not automatically a literal event, and gutters do not show continuous motion. Confirm facing pages before claiming a spread or page-turn effect. Colour pages are edition-specific; record where colour actually appears before interpreting it. No acting, vocal delivery, music or animated motion is admitted.

## Locators, inspection and claim revision

Use `ARTM-JP-V01-W01 / V01 / Ch.<verified label or UNKNOWN> / i0001 / p<visible label or NONE> / panel <n> / balloon <n>`. One-based image occurrence follows the bound EPUB order, including apparatus. Panel and balloon numbers follow inspected reading order, with ambiguity stated. Crops retain the full-page parent and coordinates.

L1 exact image/panel/balloon supports disputed wording or form; L2 bounded scene; L3 volume navigation; L4 pattern with representative L1 support and declared checked scope. Pending locators cannot support mature claims. OCR or search is retrieval, not inspection.

Raw pages, derivatives, access records and private identifiers stay in the evidence plane. Git carries safe aliases, actual coverage and exclusions, limits and brief quotations only.

Each major thesis records support, inferential warrant, strongest counterreading and falsifier. Revisions use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN, keeping earlier formulations and freezes.

## Complete volume and acceptance

Apply the [standing source-reading configuration](ARTM_SYNTHESIS_ARCHITECTURE.md#independent-page-and-relationship-reading) at the authorized frontier. Its transaction records the independent findings and the principal's adjudication alongside coverage, claim revisions and remaining gaps.

A future `readings/ARTM_VNN_DEEP_READING.md` carries `artifact_type: deep_reading` only under an authorized run. It contains witness/admission/coverage, exposure and entering state including title-derived expectations, the current-unit story synopsis, governing and rival theses, connected causal prose for consequential movements, named character and directed relationship changes, shared-space arrangement where established, ordinary and Japanese expression, page form, title and allusion findings, counterreadings, claim and forecast changes, an exact ledger-update manifest and exit uncertainty.

Update source, person/relationship, visual-form and claim records and the current state together with acceptance. A justified "no material change" stays in the reading manifest rather than filler rows.

Apply the handoff contract's §15.6 bounded name-and-reference check across the opening, substantive middle, exit synthesis and each major relationship. Repair genericization, ambiguity and wrong attribution with evidence. Passing repository checks is not semantic acceptance.

<a id="current-unit-story-synopsis"></a>

### Current-unit story synopsis (initiation policy §5.3)

Each authorized volume reading opens, after witness/coverage and entering context and before theses and extended interpretation, with a clearly labeled **Current-unit story synopsis**. Identify inherited events briefly as inherited, then recount what newly happens in this volume: the opening situation, participants and stakes, consequential actions and decisions, turning points and disclosures, and the state at the volume's end.

Retain meaningful physical and scene mechanics, named actors and directions of interaction where the pages establish them, including how any shared living arrangement begins or changes. A relationship label, genre term or mythological echo cannot replace the event. Separate depicted events from speech, thought, testimony, conjecture and comic exaggeration. Material event claims carry retrievable locators or stable evidence references without turning the prose into a list. Later volumes, previews, adaptations, blurbs and web synopses cannot supply missing events.

The synopsis is unit-end, spoiler-bearing orientation. Compose it after the prospective captures are frozen, and keep it from analysts assigned an earlier horizon. It is neither a prospective freeze nor independent evidence, and it does not replace the full causal, formal, Japanese, character and relationship arguments.
