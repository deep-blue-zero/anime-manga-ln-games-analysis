---
title: "Misumisou — analytical method"
series: misumisou
artifact_id: MSMS_ANALYTICAL_METHOD
artifact_type: analytical_method
generation: MSMS-G1
version: "1.0"
status: canonical
authority_scope: "INITIAL manga method for one source lane with binding content-handling rules; no narrative findings"
source_boundary: "Japanese complete-edition (完全版) volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/misumisou/MSMS_ANALYTICAL_METHOD.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Manga analytical method

## Read the supplied edition

The source is the Japanese digital edition of ミスミソウ 完全版 (Misumisou, Complete Edition) volumes 1–6, creator metadata 押切蓮介. The supplied package metadata records no publisher, imprint or publication date; those are read from each volume's colophon at first inspection. [The source inventory](MSMS_SOURCE_INVENTORY.md) separates what is listed from what has been inspected; nothing has been inspected.

This method analyzes the supplied complete edition. It does not import any earlier edition, adaptation, translation, magazine serialization, outside synopsis, review, wiki, interview or account of real events. Whether an earlier edition or an adaptation exists was not checked. Where an analyst has met the work or descriptions of it elsewhere, they disclose that exposure before each unit and test their reading against it as a contamination risk, not as evidence.

The [architecture](MSMS_SYNTHESIS_ARCHITECTURE.md) defines where findings accumulate. This method adapts the [generic manga method](../../governance/analytical-methods/GENERIC_MANGA_ANALYTICAL_METHOD.md). All narrative sources are unadmitted and the lock is CLOSED. A future reading needs owner-defined units, bound witnesses, verified STILL_IMAGE and Japanese TEXT access and consistent OPEN state.

## What the title, edition label and content note establish

The title is written in katakana. As an ordinary Japanese word, ミスミソウ names a spring-flowering plant (三角草, a hepatica). Whether the work uses the plant literally, as an emblem or a name, or only as a title is an open question for the pages; the plant's ordinary associations are outside knowledge and never supply a theme.

Each embedded title carries 完全版, a complete-edition label. The label suggests a collected presentation of the whole work, possibly with material added or revised relative to an earlier edition, but it establishes neither. What, if anything, the complete edition adds, revises or re-divides, and whether volume 6 ends the work, are unverified. No other edition is supplied, so no edition comparison is possible and no claim may rest on an assumed difference between editions.

The commissioning request for this bootstrap noted that the work may depict severe violence and bullying involving minors. That note comes from outside the source and is unverified. It is used only to put content-handling rules in place before any page is read. It does not predict events, define the genre, assign roles to anyone or supply a premise. Genre (horror, school drama, psychological suspense or something else), setting, who the people are and what happens remain open until the pages establish them.

<a id="content-handling-harm-involving-minors"></a>

## Content handling: harm involving minors

These rules bind every reading, ledger row, study, synopsis, model and review in this project, whether or not the first-volume review confirms the content note.

- **Minimum sufficient description.** Describe an act of harm only as far as the claim it supports requires: a category (for example verbal abuse, exclusion, damage to property, threat, physical assault, coercion, sexual violence, killing, self-harm), the participants and a locator. Do not describe injuries, bodily detail, methods or the mechanics of violence beyond what an interpretive argument strictly needs; the locator carries the rest. Never reproduce violent images or describe them in detail, and keep raw page images out of Git.
- **Act, framing, motive, consequence and judgment apart.** Record what is done, how the pages frame it, the motive a participant states or the pages show, what follows, and who judges it. A character's justification is that character's claim, attributed to them; it never becomes the analyst's voice. Analyst moral judgment is labeled EVALUATION and never substitutes for evidence.
- **Depiction is not endorsement.** Horror, spectacle, sympathy for a character or a satisfying outcome does not establish that the work endorses an act, and condemnation is not inferred from the analyst's own norms. Whether the work frames retaliation, punishment or complicity as warranted, tragic, ambiguous or condemned is an interpretive claim with evidence and rival readings.
- **Ages and minors.** Record a person's age, school year or minor status only as the source states or plainly shows it, with a locator; otherwise UNSTATED. Wherever a minor is involved, the romantic and intimate dimension is limited to what the source depicts, and nothing is described in sexualized terms. If sexual violence is depicted, record only that it occurs, the participants and a locator, at the least detail the claim needs.
- **Abusive speech.** Quote slurs, threats or abusive dialogue only briefly and only where register itself is the point, with a gloss; otherwise describe the pattern with one representative locator.
- **No diagnosis.** Fear, shock, grief, numbness or dissociation that the pages depict is described through behavior, speech, thought and framing. Do not assign clinical labels; a term the source itself uses is recorded as that speaker's term.
- **Outside events stay outside.** Real cases of school bullying or violence, news events and real places are outside knowledge. They may frame a question in a labeled CONTEXT note; they never supply an event, motive or judgment in the work.
- **Synthetic outputs.** No generated dialogue, scene, continuation or simulation depicts violence, bullying or abuse involving minors. Models of people who harm or are harmed stay at the level of appraisal and decision, and abstain where a response would require operational detail of harm.
- **Reader notice.** Each future reading, study and synthesis opens with a one-line content notice naming the categories of harm it discusses.

The critical reviewer audits these rules at every unit; checkpoints and final validation repeat the audit. A breach is repaired by targeted revision with history.

## Prospective units and source mapping

The default unit is one volume of the complete edition, read in order. Inside a volume, map the actual chapters the pages present, using their printed labels; do not derive chapter boundaries from outside listings or from any earlier edition's division. Keep chapter-level disclosure frontiers inside the volume: a reveal at the end of a volume does not explain an earlier chapter's scene in the prospective reading of that scene.

Classify covers, colour inserts, title pages, tables of contents, character introductions, author's notes, afterwords, bonus pages, previews and colophons, keeping their spoiler horizons. Material the edition itself labels as added for the complete edition (for example a new afterword, an extra chapter or redrawn pages) is classified at first inspection as apparatus or story content. Story content is read in its printed position unless a run names another order, and claims resting on it carry an EDITION qualification. Without an edition label, nothing is presumed added or revised.

Before each unit, disclose prior exposure and freeze entering knowledge, open questions and forecasts. Separate what a participant knows inside a scene, what the completed volume establishes, and the project horizon. A later volume cannot resolve an earlier prospective ambiguity or create foreshadowing by hindsight. A newly disclosed fact about the past is REVEALED_NOT_NEW, not development. A flashback is dated to its depicted time and to the horizon at which the reader receives it.

## Causality, harm and response

Explain each consequential sequence in connected prose: the entering situation, named actors' perceived stakes, knowledge and options, the choice or constraint, and the consequence. Keep three things apart throughout: what has happened, what a character knows or believes has happened, and what the reader has been shown.

Where people harm one another, record each act as a harm event in the [harm, response and page-form ledger](MSMS_HARM_RESPONSE_AND_PAGE_FORM_LEDGER.md) under the content-handling rules: who acts, who is targeted, who is present, who learns of it later and by what channel, and what follows. Trace group conduct to named participants where the pages allow; a crowd, a class or "everyone" is a descriptive handle with its stated membership and uncertainty, not a single agent. Roles such as initiator, participant, bystander, target or intervener are recorded per event and never fixed to a person for the whole work; one person may hold different roles in different events.

Record responses as their own events: what a peer, family member, teacher, school, police officer or other community member knows, what they do or fail to do, the reason they give and what follows. Inaction is claimed only where the pages show both knowledge and opportunity. Trace proposed causal links between events (provocation, retaliation, escalation, concealment, cover-up) with their basis: stated by a participant, shown on the page or inferred by the analyst, keeping the strongest rival account. A participant's account of why something happened is their claim until supported.

Record attributions of blame, guilt, justification or forgiveness as directed propositions: who holds whom responsible for what, through which channel, at which horizon. Keep them apart from the narrative's own framing and from analyst EVALUATION. Victim and perpetrator are relations to particular acts, not permanent identities; a person harmed in one event may harm in another without either fact cancelling the other.

Track open questions explicitly: the question, the horizon at which it opened, the competing answers live at that horizon, what evidence would discriminate between them, and later dispositions. Clues are identified prospectively and frozen; a detail recognized as a clue only after a later reveal is recorded as retrospective, not as prospective foresight.

Use source-established names within the disclosure horizon. Where a person's name, identity or role is withheld, use a stable descriptive handle and record the disclosure point when the name arrives. Keep actor, observer, thinker, speaker and recipient clear. Role labels can explain position but cannot habitually replace known people.

Evidence labels are OBSERVATION, SELF_REPORT, NARRATOR_PRESENTATION, INFERENCE, HYPOTHESIS, EVALUATION and UNRESOLVED, with HIGH/MODERATE/LOW/UNRESOLVED confidence. Distinguish thought, spoken account, written document and shown behavior. Another person's account of a motive, of an event they did not witness or of a culpability they did not establish is their belief until supported independently. Deception and unreliable report are possible on every channel, including a narrator or a monologue.

Separate stable disposition candidates, developmental state and temporary conditions such as acute fear, rage or grief. Preserve ordinary activity and low-stakes interaction alongside crisis; a portrait built only from crisis scenes is incomplete. An absent opportunity is a gap, not negative evidence. Relationships are directed and conditional: trust, fear, dependence, loyalty or hostility in one direction does not establish the reverse.

## Japanese register and page form

Inspect Japanese speech, thought, narration captions, handwritten text, documents, notes and signs within the story, sound and state effects, and ruby separately, with attribution confidence. Address terms, self-reference, politeness, sentence endings, regional dialect, insults and silence need brief source-verified examples, labeled glosses and comparison across interlocutors; whether any dialect appears is unverified. Private thought cannot become public speech habit; a translation cannot establish Japanese voice.

For page form, record panel shape, count and order, page turns, spreads, silent panels, close-ups on reaction, cut-aways, darkened or abstract grounds, landscape and establishing panels, and breaks from the work's own conventions. Record how each act of harm is depicted: SHOWN, PARTLY_SHOWN, ELIDED (cut away), AFTERMATH_ONLY, REPORTED or HEIGHTENED (distorted, abstract or dread rendering). Describe feature → proposed effect → plausible rival account, at the minimal level the content-handling rules allow. Confirm facing pages in the edition read before claiming a spread or page-turn reveal. Treat heightened or dread rendering as a framing register first: it is neither a literal event nor direct access to a mind unless the pages treat it as one. Colour pages are edition-specific; record where colour actually appears before interpreting it.

## Locators, inspection and claim revision

Use `MSMS-JP-V01-W01 / V01 / Ch.<verified label or UNKNOWN> / i0001 / p<visible label or NONE> / panel <n> / balloon <n>`. One-based image occurrence follows the bound EPUB order, including apparatus. Panel numbers follow inspected reading order, with ambiguity stated. Material the edition labels as added for the complete edition carries the suffix `/ edition-added` after its image occurrence. Crops retain the full-page parent and coordinates and stay in the evidence plane.

L1 exact image/panel/balloon supports disputed wording or form; L2 bounded sequence; L3 volume navigation; L4 pattern with representative L1 support and declared checked scope. Pending locators cannot support mature claims. OCR or search is retrieval, not inspection.

Raw pages, derivatives and private access data stay in the evidence plane. Git carries safe aliases, actual coverage and exclusions, limits and brief quotations only.

Each major thesis records support, inferential warrant, strongest counterreading and falsifier. Revisions use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN, keeping earlier formulations and freezes.

## Complete volume and acceptance

Apply the [standing source-reading configuration](MSMS_SYNTHESIS_ARCHITECTURE.md#independent-harm-and-page-reading) at the authorized frontier. Its transaction records the independent findings and the principal's adjudication alongside coverage, claim revisions, the content-handling audit and remaining gaps.

A future `readings/MSMS_VNN_DEEP_READING.md` carries `artifact_type: deep_reading` only under an authorized run. It contains the content notice, witness/admission/coverage, exposure and entering state, the current-unit story synopsis, governing and rival theses, connected causal prose for consequential sequences, named character and directed relationship changes, knowledge changes, harm, response, causal-link and attribution records, open questions and their state, ordinary and Japanese expression, page form, counterreadings, claim and forecast changes, a content-handling self-check, an exact ledger-update manifest and exit uncertainty.

Update source, person/relationship, harm/response/page-form and claim records and the current state together with acceptance. A justified "no material change" stays in the reading manifest rather than filler rows.

Apply the handoff contract's §15.6 bounded name-and-reference check across the opening, substantive middle, exit synthesis and each major relationship. Repair genericization, ambiguity and wrong attribution with evidence; a group handle that hides which named people acted is a referential defect. Passing repository checks is not semantic acceptance.

<a id="current-unit-story-synopsis"></a>

### Current-unit story synopsis (initiation policy §5.3)

Each authorized volume reading opens, after the content notice, witness/coverage and entering context and before theses and extended interpretation, with a clearly labeled **Current-unit story synopsis**. Identify inherited events briefly as inherited, then recount what newly happens in this volume: the opening situation, participants and stakes, consequential actions and decisions, turning points and disclosures, and the state at the volume's end, including what remains unexplained or unresolved.

Recount acts of harm at the level the content-handling rules allow: that an act occurred, who was involved, how others responded and what followed, without graphic detail. Separate depicted events from speech, thought, testimony, rumour, documents and heightened rendering. A disclosure is recounted at the point the volume makes it, not moved earlier to tidy the chronology; where the depicted time and the order of telling differ, say so. Material event claims carry retrievable locators or stable evidence references without turning the prose into a list. Later volumes, outside summaries, any adaptation, genre expectation and real cases cannot supply missing events, motives or judgments.

The synopsis is unit-end, spoiler-bearing orientation. Compose it after the prospective captures are frozen, and keep it from analysts assigned an earlier horizon. It is neither a prospective freeze nor independent evidence, and it does not replace the full causal, formal, Japanese, character and relationship arguments.
