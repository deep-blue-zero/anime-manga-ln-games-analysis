---
title: "After the Rain — analytical method"
series: after-the-rain
artifact_id: ATR_ANALYTICAL_METHOD
artifact_type: analytical_method
generation: ATR-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL collected-volume manga method for one source lane; no narrative findings"
source_boundary: "Japanese main-series volumes 01-10 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/after-the-rain/ATR_ANALYTICAL_METHOD.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Collected-volume manga analytical method

## Read the supplied edition

The source is the Japanese collected edition of 恋は雨上がりのように volumes 1–10, creator metadata 眉月じゅん, with a 集英社 publisher field in the package metadata. That publisher field conflicts with the general bibliographic expectation and is unverified until the colophon of a supplied volume is inspected. [The source inventory](ATR_SOURCE_INVENTORY.md) separates what is listed from what has been inspected; nothing has been inspected.

This method analyzes the supplied collected volumes. It does not import the anime adaptation, the live-action film, any English or other translation, magazine serialization, retailer or publisher description, or web synopsis. The adaptations are understood to exist from general knowledge; none of these classes was checked for content. The English title "After the Rain" is the project's label and carries no evidential weight. Where an analyst has seen an adaptation or read a translation, they disclose that exposure before each unit and test their reading against it as a contamination risk, not as evidence.

The [architecture](ATR_SYNTHESIS_ARCHITECTURE.md) defines where findings accumulate. This method adapts the [generic manga method](../../governance/analytical-methods/GENERIC_MANGA_ANALYTICAL_METHOD.md). All narrative sources are unadmitted and the lock is CLOSED. A future reading needs owner-defined units, bound witnesses, verified STILL_IMAGE and Japanese TEXT access and consistent OPEN state.

## Title, romance and weather discipline

Nothing about the story's people, setting or events is known at bootstrap. The Japanese title supplies two cues that must stay hypotheses until the pages settle them:

- **"Love" (恋).** The word commonly signals a romance, but the pages must establish whose feeling it is, toward whom, whether it is romantic, admiring, nostalgic or something else, whether it is declared, and how any recipient responds. Do not assume a couple, a reciprocated feeling, a love triangle or a genre outcome before the pages show it.
- **"Like after the rain" (雨上がりのように).** The simile may name a mood, a stage of a feeling, a recurring drawn weather, a chapter-title convention, or nothing the pages ever connect to. Rain, clearing skies, umbrellas and wet streets are first recorded as drawn setting. A symbolic reading enters only where the pages link the weather to a person, a feeling or an event, and then as a located record with a non-symbolic rival.

Before each unit, the analyst records any genre or plot expectation brought from the title, covers, adaptations or outside exposure, and after the unit states which expectations the pages confirmed, revised or left open. A title cue confirmed in a volume becomes evidence only from the locator that confirms it.

## Prospective units and source mapping

The default unit is one collected volume, read in order. Inside it, map the actual chapters the pages present, using their printed labels. Do not derive chapter boundaries or titles from web numbering, serialization listings, adaptation episodes or processing chunks.

The import manifest records no image or spine counts. The package sizes are consistent with image-based comic volumes, but page completeness, reading order, colour pages and apparatus are unverified. Classify covers, colour inserts, title pages, character introductions, afterwords, bonus pages, publisher or retailer notices and previews of later volumes, each with its own spoiler horizon. A preview of a later volume is later-horizon material, quarantined until the run reaches that volume.

Before each unit, disclose prior exposure, including adaptation exposure, and freeze entering knowledge. Separate what a participant knows inside a scene, what the completed volume establishes, and the project horizon. A later volume cannot resolve an earlier prospective ambiguity or create foreshadowing by hindsight. A newly disclosed fact about the past is REVEALED_NOT_NEW, not development. Whether volume 10 concludes the story is settled from the pages or a separately verified bibliographic record, never from memory of an adaptation.

## Causality, directed feeling and individual behavior

Explain each meaningful movement in connected prose: the entering situation, named actors' perceived stakes and options, the choice or constraint, the consequence and the inferential warrant. Distinguish causes from coincidence, misunderstanding, an individual's assertion and an institutional, school, work or family rule as the pages actually present them.

Feelings are directed and conditional. Record who feels what toward whom, through which channel (shown conduct, spoken declaration, private thought, another person's account) and at which horizon. A declaration is a SELF_REPORT about the speaker; the recipient's feeling is a separate edge that needs its own support. A refusal, a deferral, silence and evasion are different responses and stay distinct. Attraction, admiration, gratitude, dependence and care are not interchangeable, and a feeling that changes kind is recorded as a change, not smoothed into one arc.

Use source-established names within the disclosure horizon. Preserve nicknames and forms of address. Keep actor, observer, thinker, speaker and recipient clear. Role labels such as colleague, classmate, senior or relative can explain position but cannot habitually replace known people.

Evidence labels are OBSERVATION, SELF_REPORT, NARRATOR_PRESENTATION, INFERENCE, HYPOTHESIS, EVALUATION and UNRESOLVED, with HIGH/MODERATE/LOW/UNRESOLVED confidence. Distinguish thought, spoken account and shown behavior. Another person's account of a motive is their belief until supported independently.

Separate stable disposition candidates, developmental state and temporary conditions, and record a person's aims and their change where the pages show them. Preserve ordinary activity, work, study, humor and low-stakes interaction alongside charged encounters. An absent opportunity is a gap, not negative evidence.

Where age, authority, institutional hierarchy, intimacy, consent, privacy or harm becomes material, as it can in a romance, separate behavior, framing, motive, consequence and judgment. Record any age, role or power difference the pages establish as a property of the edge, not as a verdict. Use the minimum detail needed, with locators. Sympathetic or lyrical presentation does not establish endorsement or consent, and disapproval is not inferred from the analyst's own norms.

## Japanese register and page form

Inspect Japanese speech, thought, narration captions, handwritten asides, diegetic writing, sound and state effects and ruby separately, with attribution confidence. Address terms, self-reference, politeness, sentence endings, omissions and silence need brief source-verified examples, labeled glosses and comparison across interlocutors. A shift in politeness or address between two people is a candidate relationship signal only with its context and a rival account, such as a change of setting or audience. Private thought cannot become public speech habit; a translation cannot establish Japanese voice.

Read silent pages fully. Analyze panel arrangement, scale, framing, gaze, distance, grouping and isolation, backgrounds, gutters, repeated composition and withheld reaction when consequential. Record drawn weather, light, season and time of day as setting before proposing any mood or symbolic function, and note where the same weather appears without any charged event. Rain sound effects are lettering records with their own channel limits. Describe feature → proposed effect → plausible rival account. A face is not unique inner-state evidence, a symbolic or chibi rendering is not automatically a literal event, and gutters do not show continuous motion. Confirm facing pages before claiming a spread or page-turn effect. Colour pages are edition-specific; record where colour actually appears before interpreting it. No acting, vocal delivery, music or animated motion is admitted.

## Locators, inspection and claim revision

Use `ATR-JP-V01-W01 / V01 / Ch.<verified label or UNKNOWN> / i0001 / p<visible label or NONE> / panel <n> / balloon <n>`. One-based image occurrence follows the bound EPUB order, including apparatus. Panel and balloon numbers follow inspected reading order, with ambiguity stated. Crops retain the full-page parent and coordinates.

L1 exact image/panel/balloon supports disputed wording or form; L2 bounded scene; L3 volume navigation; L4 pattern with representative L1 support and declared checked scope. Pending locators cannot support mature claims. OCR or search is retrieval, not inspection.

Raw pages, derivatives, package identifiers and private paths stay in the evidence plane. Git carries safe aliases, actual coverage and exclusions, limits and brief quotations only.

Each major thesis records support, inferential warrant, strongest counterreading and falsifier. Revisions use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN, keeping earlier formulations and freezes.

## Complete volume and acceptance

Apply the [standing source-reading configuration](ATR_SYNTHESIS_ARCHITECTURE.md#independent-relationship-and-weather-reading) at the authorized frontier. Its transaction records the independent findings and the principal's adjudication alongside coverage, claim revisions and remaining gaps.

A future `readings/ATR_VNN_DEEP_READING.md` carries `artifact_type: deep_reading` only under an authorized run. It contains witness/admission/coverage, exposure and entering state including title-derived and adaptation-derived expectations, the current-unit story synopsis, governing and rival theses, connected causal prose for consequential movements, named character and directed relationship changes including declared and shown feeling, ordinary and Japanese expression, page form, drawn weather and title-phrase findings, counterreadings, claim and forecast changes, an exact ledger-update manifest and exit uncertainty.

Update source, person/relationship, visual-form/weather and claim records and the current state together with acceptance. A justified "no material change" stays in the reading manifest rather than filler rows.

Apply the handoff contract's §15.6 bounded name-and-reference check across the opening, substantive middle, exit synthesis and each major relationship. Repair genericization, ambiguity and wrong attribution with evidence. Passing repository checks is not semantic acceptance.

<a id="current-unit-story-synopsis"></a>

### Current-unit story synopsis (initiation policy §5.3)

Each authorized volume reading opens, after witness/coverage and entering context and before theses and extended interpretation, with a clearly labeled **Current-unit story synopsis**. Identify inherited events briefly as inherited, then recount what newly happens in this volume: the opening situation, participants and stakes, consequential actions and decisions, turning points and disclosures, and the state at the volume's end.

Retain meaningful physical and scene mechanics, named actors and directions of interaction where the pages establish them, including who declares, withholds or answers a feeling. A relationship label, genre term or weather image cannot replace the event. Separate depicted events from speech, thought, testimony, conjecture and comic exaggeration. Material event claims carry retrievable locators or stable evidence references without turning the prose into a list. Later volumes, previews, adaptations, translations, blurbs and web synopses cannot supply missing events.

The synopsis is unit-end, spoiler-bearing orientation. Compose it after the prospective captures are frozen, and keep it from analysts assigned an earlier horizon. It is neither a prospective freeze nor independent evidence, and it does not replace the full causal, formal, Japanese, character and relationship arguments.
