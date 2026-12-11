---
title: "Bocchi the Rock! — analytical method"
series: bocchi-the-rock
artifact_id: BTR_ANALYTICAL_METHOD
artifact_type: analytical_method
generation: BTR-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL strip-manga method for two source lanes; no narrative findings"
source_boundary: "Japanese main-series volumes 01-08 and spin-off Kikuri Hiroi diary volumes 01-07 metadata verified; no narrative admission or inspection"
canonical_home: series/bocchi-the-rock/BTR_ANALYTICAL_METHOD.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Strip-manga analytical method

## Read the supplied edition

The source is the Japanese collected edition of ぼっち・ざ・ろっく！ volumes 1–8, creator metadata はまじあき, and the spin-off ぼっち・ざ・ろっく！外伝 廣井きくりの深酒日記 volumes 1–7, creator metadata はまじあき/くみちょう. [The source inventory](BTR_SOURCE_INVENTORY.md) separates what is listed from what has been inspected; nothing has been inspected.

This method analyzes the supplied collected volumes. It does not import the anime adaptation, its music, its voice acting, its scene order or its added material. Where an analyst knows the anime, they disclose that exposure before each unit and test their reading against it as a contamination risk, not as evidence.

The [architecture](BTR_SYNTHESIS_ARCHITECTURE.md) defines where findings accumulate. This method adapts the [generic manga method](../../governance/analytical-methods/GENERIC_MANGA_ANALYTICAL_METHOD.md). All narrative sources are unadmitted and the lock is CLOSED. A future reading needs owner-defined units, bound witnesses, verified STILL_IMAGE and Japanese TEXT access and consistent OPEN state.

## Prospective units and source mapping

The default unit is one collected volume, read in order within its lane. Inside a volume, map the actual strips, episodes or chapters the pages present. The main series is expected to be a four-panel strip manga; the first inspection must confirm that, record any full-page, multi-page or colour sequences, and adjust the locator grammar below if the expectation is wrong. Do not derive episode boundaries from the anime or from web listings.

Classify covers, colour inserts, title pages, character profiles, afterwords, bonus strips and previews, keeping their spoiler horizons. Bonus and afterword material is paratext with its own evidence label, not narrative continuity.

Before each unit, disclose prior exposure (including anime exposure) and freeze entering knowledge. Separate what a participant knows inside a strip, what the completed volume establishes, and the project horizon. A later volume cannot resolve an earlier prospective ambiguity or create foreshadowing by hindsight. A newly disclosed fact about the past is REVEALED_NOT_NEW, not development.

The spin-off lane is read on its own terms and its own horizon. A spin-off volume may be read only within a run that names it. Its relationship to main-series continuity is an open question to answer from evidence, never an assumption in either direction.

## Comedy, causality and individual behavior

Short-form comedy compresses cause and effect into a setup, a turn and a payoff. Explain each meaningful sequence in connected prose: the entering situation, named actors' perceived stakes and options, the choice or constraint, the comic turn, and the consequence that persists past the strip, if any. Distinguish a gag that resets from a change that carries forward. A repeated gag is evidence of a stable presentation pattern; it is not by itself evidence of development.

Treat exaggerated rendering, transformation gags, chibi or abstract figures and visual metaphors as graphic presentation. A rendered collapse, melting or explosion is not a literal event unless the pages treat it as one, and it is not direct evidence of a clinical state. Anxiety, shyness or social difficulty that the comedy depicts must be described through the behavior, speech, thought and framing actually shown, without diagnosis.

Use source-established names within the disclosure horizon, and preserve nicknames as nicknames. Keep actor, observer, thinker, speaker and recipient clear. Role labels such as band member or senior can explain position but cannot habitually replace known people.

Evidence labels are OBSERVATION, SELF_REPORT, NARRATOR_PRESENTATION, INFERENCE, HYPOTHESIS, EVALUATION and UNRESOLVED, with HIGH/MODERATE/LOW/UNRESOLVED confidence. Distinguish thought, spoken account and shown behavior. Another person's account of a motive is their belief until supported independently.

Separate stable disposition candidates, developmental state and temporary conditions. Preserve ordinary activity, work, practice and low-stakes interaction alongside performance and conflict. An absent opportunity is a gap, not negative evidence. Relationships are directed and conditional: admiration, reliance, irritation or care in one direction does not establish the reverse.

Where alcohol use, money trouble, workplace pressure or other potentially harmful conduct is material (the spin-off's title makes heavy drinking a likely subject), separate behavior, comic framing, motive, consequence and judgment. Comic presentation does not establish endorsement, and disapproval is not inferred from the analyst's own norms.

## Depicted music and performance

The manga depicts music; it does not supply sound. Record what the pages show (bodies, instruments, setting, lettering, audience), what a participant asserts about the sound or skill, and what the analyst infers, as separate channels. No reading can certify pitch, tempo, timbre, tuning, vocal quality or technical execution from absent audio. A lyric or song title on the page is quoted text with its attribution; remembered lyrics from the anime soundtrack are not evidence and may not be quoted as if on the page.

Audience reaction is evidence of the depicted response, with rival causes considered. Practice, gear, money, venue and band logistics are ordinary context worth recording when they recur.

## Japanese register and strip form

Inspect Japanese speech, thought, narration captions, handwritten asides, diegetic writing, sound and state effects and ruby separately, with attribution confidence. Address terms, self-reference, politeness, sentence endings, stammering and silence need brief source-verified examples, labeled glosses and comparison across interlocutors. Private thought cannot become public speech habit; a translation cannot establish Japanese voice.

For strip form, record panel count and order, the setup/turn/payoff structure, title or caption strips, reaction panels, silent panels, repeated compositions and any break from the strip grid. Describe feature → proposed effect → plausible rival account. Confirm facing pages before claiming a spread or page-turn effect. Colour pages are edition-specific; record where colour actually appears before interpreting it.

## Locators, inspection and claim revision

Use `BTR-JP-V01-W01 / V01 / Ep.<verified label or UNKNOWN> / i0001 / p<visible label or NONE> / strip <n or NONE> / panel <n> / balloon <n>`. The spin-off uses its BTR-KD alias. One-based image occurrence follows the bound EPUB order, including apparatus. Strip and panel numbers follow inspected reading order, with ambiguity stated. Crops retain the full-page parent and coordinates.

L1 exact image/strip/panel/balloon supports disputed wording or form; L2 bounded sequence; L3 volume navigation; L4 pattern with representative L1 support and declared checked scope. Pending locators cannot support mature claims. OCR or search is retrieval, not inspection.

Raw pages, derivatives and private access data stay in the evidence plane. Git carries safe aliases, actual coverage and exclusions, limits and brief quotations only.

Each major thesis records support, inferential warrant, strongest counterreading and falsifier. Revisions use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN, keeping earlier formulations and freezes.

## Complete volume and acceptance

Apply the [standing source-reading configuration](BTR_SYNTHESIS_ARCHITECTURE.md#independent-strip-and-music-reading) at the authorized frontier. Its transaction records the independent findings and the principal's adjudication alongside coverage, claim revisions and remaining gaps.

A future `readings/BTR_VNN_DEEP_READING.md` (or `readings/BTR_KD_VNN_DEEP_READING.md` for the spin-off) carries `artifact_type: deep_reading` only under an authorized run. It contains witness/admission/coverage, exposure and entering state, the current-unit story synopsis, governing and rival theses, connected causal prose for consequential sequences, named character and directed relationship changes, ordinary and Japanese expression, strip form, depicted music, counterreadings, claim and forecast changes, an exact ledger-update manifest and exit uncertainty.

Update source, person/relationship, form/music and claim records and the current state together with acceptance. A justified "no material change" stays in the reading manifest rather than filler rows.

Apply the handoff contract's §15.6 bounded name-and-reference check across the opening, substantive middle, exit synthesis and each major relationship. Repair genericization, ambiguity and wrong attribution with evidence. Passing repository checks is not semantic acceptance.

<a id="current-unit-story-synopsis"></a>

### Current-unit story synopsis (initiation policy §5.3)

Each authorized volume reading opens, after witness/coverage and entering context and before theses and extended interpretation, with a clearly labeled **Current-unit story synopsis**. Identify inherited events briefly as inherited, then recount what newly happens in this volume: the opening situation, participants and stakes, consequential actions and decisions, turning points and disclosures, and the state at the volume's end.

For a strip manga, the synopsis follows the volume's through-line (for example a performance being prepared, a relationship shifting, a job or event) rather than listing every gag. Self-contained gags that change nothing may be summarized as a group. Separate depicted events from speech, thought, testimony and comic exaggeration. Material event claims carry retrievable locators or stable evidence references without turning the prose into a list. The anime, later volumes and the other lane cannot supply missing events.

The synopsis is unit-end, spoiler-bearing orientation. Compose it after the prospective captures are frozen, and keep it from analysts assigned an earlier horizon. It is neither a prospective freeze nor independent evidence, and it does not replace the full causal, formal, Japanese, character and relationship arguments.
