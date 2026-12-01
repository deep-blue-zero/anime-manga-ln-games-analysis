---
title: "Makeine — Narrative form, language and disclosure"
artifact_id: MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER
artifact_type: narrative_and_language_ledger
series: makeine
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-INITIAL
source_boundary: "NONE; bootstrap architecture and metadata reconnaissance only"
canonical_home: series/makeine/ledgers/MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md
created: 2026-12-01
last_updated: 2026-12-01
recommended_reasoning_class: SUBSTANTIVE_ANALYSIS
---

# Makeine — Narrative form, language and disclosure

## Responsibility and present state

Accumulate prose-form, Japanese-language and disclosure evidence that would be lost in a plot-only account. **Records: 0.** This schema does not assert a narrator's reliability, a character's register, a recurring motif or a chronology.

## Record schema

| Field | Required meaning |
| --- | --- |
| `record_id`, `source_stream`, `unit` | Stable observation group and actual medium/source boundary |
| `speaker`, `addressee`, `focalizer` | Who speaks, hears, perceives or narrates; unresolved attribution stays unresolved |
| `event_time`, `telling_time`, `disclosure_order` | Story occurrence, retrospective telling and first disclosed position |
| `knowledge_access` | What the narrator, participant and bounded reader can each know |
| `text_anchor`, `locator` | Brief diagnostic Japanese wording and exact evidence route; translation identified as an aid |
| `form` | Syntax, diction, framing, pacing, ellipsis, withholding, narrative distance, comic setup/response or other evidenced technique |
| `written_register` | Pronouns, address, honorifics, politeness, idiom, humor and differences by audience or pressure |
| `image_observation` | Separately inspected illustration, its placement and source component; no inferred motion or off-page event |
| `function` | Labeled interpretation of what the formal choice does, with competing readings |
| `state_effect` | Consequence for a character, relationship, claim or reader expectation |
| `evidence_ids`, `claim_ids`, `limits` | Source traceability, current claim state and uninspected/ambiguous evidence |

## Distinctions to retain

Track a narrated fact separately from a narrator's evaluation, a remembered event, a character's quoted claim and a withheld or inferred motive. Restricted viewpoint is not proof of deception or unreliability. A joke's explicit wording, its target, its timing on the page and its possible defensive function are separate propositions.

Preserve lexical ambiguity and untranslatable pragmatic differences with short Japanese anchors and alternatives. Translations, OCR and extraction are derivatives whose defects can resemble interpretive ambiguity. Resolve the source before attributing a strange wording to the author or character.

Written register can support speech-style constraints; it cannot establish actor timbre, accent, breath, pitch or delivery speed. Anime performed evidence goes to the later performance ledger after verified inspection. A coincidentally similar phrase across two media does not give the novel a performed voice.

Illustrations can frame a scene, characterize appearance or create textual tension. Classify promotional covers, later-story color pages and other revealing material before exposure. State what the image depicts and what the prose does or does not establish. The source component's disclosure placement, not its location at the front of an EPUB, controls prospective use.

## Update rule

Capture recurring formal mechanisms and diagnostic exceptions, without turning every line into a separate ledger row. Integrate timing/knowledge issues with the [claim and disclosure ledger](MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md), and retain person-specific speech evidence in the [character ledger](MAKEINE_CHARACTER_STATE_LEDGER.md). Material formal or linguistic disagreements require source-aware review and remain open if the witness does not resolve them.
