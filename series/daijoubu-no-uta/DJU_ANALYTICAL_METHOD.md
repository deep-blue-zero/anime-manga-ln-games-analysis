---
title: "Daijoubu no Uta — analytical method"
series: daijoubu-no-uta
artifact_id: DJU_ANALYTICAL_METHOD
artifact_type: analytical_method
generation: DJU-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL manga method for one source lane with first-volume format and genre calibration; no narrative findings"
source_boundary: "Japanese main-series volumes 01-04 metadata verified; no narrative admission or inspection"
canonical_home: series/daijoubu-no-uta/DJU_ANALYTICAL_METHOD.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Manga analytical method

## Read the supplied edition

The source is the Japanese edition of 大丈夫の唄 volumes 1–4, creator metadata 日下直子, publisher metadata マンガボックス. [The source inventory](DJU_SOURCE_INVENTORY.md) separates what is listed from what has been inspected; nothing has been inspected.

This method analyzes the supplied volumes only. It does not import platform chapter pages, store or platform descriptions, reviews, translations or any adaptation. Where an analyst has read or heard about the story elsewhere, they disclose that exposure before each unit and test their reading against it as a contamination risk, not as evidence.

The [architecture](DJU_SYNTHESIS_ARCHITECTURE.md) defines where findings accumulate. This method adapts the [generic manga method](../../governance/analytical-methods/GENERIC_MANGA_ANALYTICAL_METHOD.md). All narrative sources are unadmitted and the lock is CLOSED. A future reading needs owner-defined units, bound witnesses, verified STILL_IMAGE and Japanese TEXT access and consistent OPEN state.

## What the bootstrap does not know

The metadata establishes four Japanese image-only EPUB packages from a digital manga publisher. It does not establish the work's genre, subject, cast, setting, period or tone, and this method does not guess them. Three edition questions also remain open:

- **Release format.** The packages may present conventional pages or images derived from a vertical-scroll release. The first inspection records which, and the locator grammar below follows the answer.
- **Colour.** Whether the volumes are monochrome, full colour or mixed is unknown. Colour is analyzed only where the inspected pages show it.
- **Title.** 大丈夫 has more than one conventional reading and sense, and 唄 names a song. The supplied romanization is the import's label. The reading is settled only by ruby, cover or colophon evidence in the witness. Neither the title's sense nor the presence of songs on the page is assumed; the title does not establish a theme before reading.

The first accepted volume closes these questions in the source inventory and triggers the architecture's first-volume review, which adds or declines genre-specific homes with reasons.

## Prospective units and source mapping

The default unit is one collected volume, read in order. Inside a volume, map the actual chapters, episodes or other divisions the pages present, with their printed labels. Do not derive chapter boundaries from platform listings or web numbering, and do not equate processing chunks with scenes.

Classify covers, colour inserts, title pages, character introductions, afterwords, bonus pages and previews, keeping their spoiler horizons. Apparatus has its own evidence label and is not narrative continuity.

Before each unit, disclose prior exposure and freeze entering knowledge. Separate what a participant knows inside a scene, what the completed volume establishes, and the project horizon. A later volume cannot resolve an earlier prospective ambiguity or create foreshadowing by hindsight. A newly disclosed fact about the past is REVEALED_NOT_NEW, not development. Flashback, memory and frame-narration pages keep their own story time; record both when the page is drawn and when the event happened.

## Causality and individual behavior

Explain each meaningful sequence in connected prose: the entering situation, named actors' perceived stakes and options, the choice or constraint, and the consequence that persists. Distinguish causes from coincidence, misunderstanding, an individual's assertion and an institutional or customary rule.

Use source-established names within the disclosure horizon. Preserve deliberate anonymity, nicknames and aliases, and keep actor, observer, thinker, speaker and recipient clear. Role labels can explain social position but cannot habitually replace known people.

Evidence labels are OBSERVATION, SELF_REPORT, NARRATOR_PRESENTATION, INFERENCE, HYPOTHESIS, EVALUATION and UNRESOLVED, with HIGH/MODERATE/LOW/UNRESOLVED confidence. Distinguish thought, spoken account and shown behavior. Another person's account of a motive is their belief until supported independently.

Separate stable disposition candidates, developmental state and temporary conditions. Preserve ordinary activity, routine, humor and low-stakes interaction alongside conflict. An absent opportunity is a gap, not negative evidence. Relationships are directed and conditional: care, trust, pressure or reliance in one direction does not establish the reverse.

Where the pages make harm, illness, loss, intimacy, consent, money or other ethically weighted conduct material, separate behavior, framing, motive, consequence and judgment, using the minimum detail needed with locators. Sympathetic or comic presentation does not establish endorsement, later reconciliation does not establish earlier consent, and the analyst's own norms do not supply the work's judgment. A state the work depicts is described through what is shown, without diagnosis.

## Japanese register, lettering and verse

Inspect Japanese speech, thought, narration captions, handwritten asides, diegetic writing, sound and state effects and ruby separately, with attribution confidence. Address terms, self-reference, politeness, sentence endings, dialect, omissions and silence need brief source-verified examples, labeled glosses and comparison across interlocutors. Private thought cannot become public speech habit; a translation cannot establish Japanese voice.

If the pages present sung, recited or written verse, record it as lettering with its exact region, speaker or source as supported and quote status. The page supplies words and presentation, not melody or performance; no sound, tune or vocal quality is inferred. Whether such text recurs, and what it does, is a finding for the pages to establish.

## Page form and colour

Read silent pages fully. Analyze panel arrangement, scale, framing, gaze, distance, grouping and isolation, backgrounds, gutters, repeated composition and withheld reaction when consequential. Describe feature → proposed effect → plausible rival account. A face is not unique inner-state evidence, a symbolic rendering is not automatically a literal event, and gutters do not show continuous motion.

If the edition is page-based, confirm facing pages before claiming a spread or page-turn effect. If the images are scroll-derived, apply the generic method's vertical-scroll section (§32): vertical spacing, not the page turn, carries pacing, and position in the scroll replaces position on the page. Never transfer page-turn claims to a scroll-derived witness, or the reverse, without a second admitted witness.

Colour, where present, is an edition-specific channel. Record what appears, where and against what local baseline, and test editorial convention and routine rendering before interpreting it. A resemblance across scenes needs representative instances and counterexamples.

## Locators, inspection and claim revision

For a page-based witness use `DJU-JP-V01-W01 / V01 / Ch.<verified label or UNKNOWN> / i0001 / p<visible label or NONE> / panel <n> / balloon <n>`. For a scroll-derived witness replace page and panel with `i0001 / y<top>-<bottom>` and number panels in scroll order. The grammar in use is recorded in the source inventory before any reading cites it. One-based image occurrence follows the bound EPUB order, including apparatus. Panel numbers follow inspected reading order, with ambiguity stated. Crops retain the full-image parent and coordinates.

L1 exact image/panel/balloon supports disputed wording or form; L2 bounded sequence; L3 volume navigation; L4 pattern with representative L1 support and declared checked scope. Pending locators cannot support mature claims. OCR or search is retrieval, not inspection.

Raw pages, derivatives and private access data stay in the evidence plane. Git carries safe aliases, actual coverage and exclusions, limits and brief quotations only.

Each major thesis records support, inferential warrant, strongest counterreading and falsifier. Revisions use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN, keeping earlier formulations and freezes.

## Complete volume and acceptance

Apply the [standing source-reading configuration](DJU_SYNTHESIS_ARCHITECTURE.md#independent-page-and-expression-reading) at the authorized frontier. Its transaction records the independent findings and the principal's adjudication alongside coverage, claim revisions and remaining gaps.

A future `readings/DJU_VNN_DEEP_READING.md` carries `artifact_type: deep_reading` only under an authorized run. It contains witness/admission/coverage, exposure and entering state, the current-unit story synopsis, governing and rival theses, connected causal prose for consequential sequences, named character and directed relationship changes, ordinary and Japanese expression, page form and colour, counterreadings, claim and forecast changes, an exact ledger-update manifest and exit uncertainty. The first volume's reading also records the format, colour, chapter-label and title-reading results.

Update source, person/relationship, page-form and claim records and the current state together with acceptance. A justified "no material change" stays in the reading manifest rather than filler rows.

Apply the handoff contract's §15.6 bounded name-and-reference check across the opening, substantive middle, exit synthesis and each major relationship. Repair genericization, ambiguity and wrong attribution with evidence. Passing repository checks is not semantic acceptance.

<a id="current-unit-story-synopsis"></a>

### Current-unit story synopsis (initiation policy §5.3)

Each authorized volume reading opens, after witness/coverage and entering context and before theses and extended interpretation, with a clearly labeled **Current-unit story synopsis**. Identify inherited events briefly as inherited, then recount what newly happens in this volume: the opening situation, participants and stakes, consequential actions and decisions, turning points and disclosures, and the state at the volume's end.

Follow the volume's actual chapters and causal movements, with concrete scene and physical mechanics where the pages establish them; a thematic label cannot replace the event. Separate depicted events from speech, thought, narration, testimony, memory and conjecture. Newly disclosed past events are not new story-time events. Material event claims carry retrievable locators or stable evidence references without turning the prose into a list. Outside descriptions, later volumes and the title cannot supply missing events.

The synopsis is unit-end, spoiler-bearing orientation. Compose it after the prospective captures are frozen, and keep it from analysts assigned an earlier horizon. It is neither a prospective freeze nor independent evidence, and it does not replace the full causal, formal, Japanese, character and relationship arguments.
