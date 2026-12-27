---
title: "The Irregular at Magic High School — narration, text and illustration"
series: mahouka-koukou-no-rettousei
artifact_id: MKR_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER
artifact_type: text_and_visual_form_ledger
generation: MKR-G1
version: "1.0"
status: canonical
authority_scope: "Narration, exposition, focalization, ruby/gloss, typography, invented-term, illustration and sensitive-framing schemas; zero observations"
source_boundary: "Japanese light-novel volumes 01-32, the SS volume and Appendix volumes 1-2 metadata verified; no narrative admission or inspection"
canonical_home: series/mahouka-koukou-no-rettousei/MKR_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Narration, text and illustration

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Narrative mode, exposition and focalizers verified | NONE | No section inspected |
| Ruby, emphasis, bracket and Latin-letter handling verified in the inspection route | NONE | Dense ruby on technical terms expected; unverified in the text |
| Image-rendered text verified or excluded | NONE | Unusually large packages for volumes 27, 28, 31 and 32 unexplained |
| Illustrations and diagrams inventoried / inspected | 0 / 0 | No illustration findings |
| Inspected form instances | 0 | No formal findings |
| Sensitive-framing records | 0 | No findings |
| Adaptation, translation or other-edition comparison | OUT_OF_SCOPE | No adaptation-performance or edition-variant claim |

This ledger preserves narration, focalization, technical exposition and narrated withholding; ruby, typography and invented terms; and illustrations, diagrams and apparatus. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it. Every record carries a strand value (LN, LN-SS or LN-APX).

## Record schemas

| Record / key | Required fields |
|---|---|
| Narration segment `MKR-N-nnnn` | Strand; witness/spine member/paragraph span; narrative mode (external or explanatory third person, close third, free indirect, other focalizer, document, report, interlude, other); focalizer and how marked; what the narration withholds or defers and where it is later disclosed (linked knowledge or claim IDs); reliability notes per act; confidence; rival account |
| Exposition segment `MKR-X-nnnn` | Strand; exact span; topic (magic theory, device, institution, history, politics, other); voice (narrator, focalized character, lecture, document); what it tells the reader that participants in the scene do not know; whether it interrupts action and where; linked rule-statement or world-state records; whether later outcomes support, qualify or contradict it |
| Ruby/gloss `MKR-RB-nnnn` | Exact locator; base text; reading; relation (standard reading, alternative reading, substitution of another word, foreign or Latin-letter word, acronym, invented word, emphasis, joke); speaker or narrator layer; whether meaning differs between layers; quote status; minimal gloss of both layers; recurrence links |
| Typography `MKR-T-nnnn` | Exact locator; device (emphasis marks, bracket type such as 『』 or 「」, size or weight change, Latin letters or acronyms, symbols or formulae, line or page layout, blank space, text inside an illustration or diagram, image-rendered text); literal description; proposed effect and evidence label; rival account |
| Invented term/name `MKR-TERM-nnnn` | Source form with ruby; first locator and disclosure point; who uses it; what the text establishes it denotes; variant forms and readings; translation, adaptation or glossary terms explicitly excluded; linked rule-statement, device, institution or person records |
| Illustration `MKR-IL-nnnn` | Strand; witness/spine member/image occurrence; class (cover, colour insert, frontispiece, inline, diagram, map, character page, bonus); placement relative to the scene it depicts and spoiler horizon; literal description; agreement or tension with the prose; credit if inspected; never overrides prose |
| Sensitive framing `MKR-SF-nnnn` | Strand; exact locator; participants with ages and kinship only as the text states them at that horizon; kind (romantic or sexualized framing, intense familial devotion, violence or killing, mass destruction, discrimination between assessed groups, portrayal of a nation or ethnic group); depiction level; minimal non-explicit description; speaker or narrator attribution; comic, romantic, relational, political and ethical functions kept apart; evidence label; linked ETHICS claims |
| Pattern `MKR-FP-nnnn` | Proposed relation; strand and witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Text extraction that drops ruby, OCR of image-rendered text and remembered adaptation lines are not exact verification. Sensitive material is described at the minimum non-explicit level the claim needs, and explicit images and excerpts stay in the evidence plane.

## Channel and update rules

Every claim separates what the text shows, what a narrator, focalizer or speaker asserts and what the analyst infers. A focalized detail is evidence of the focalizer's perception before it is evidence of the world; narrated withholding is a disclosure choice, not an event; exposition is a narration choice whose authority is assessed per passage. Ruby base and reading are separate layers; neither is silently preferred. Illustrations and diagrams never override the prose. Patterns start only after recurrence; a familiar light-novel convention may be routine design rather than meaning specific to this work.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness, render or extraction route invalidates unverified wording, ruby and form claims until mapped. At each checkpoint, test whether adaptation memory, translation wording, fan glossaries or general genre expectation has shaped any narration, term or form claim and downgrade what the source does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| MKR-FA-001 | No prose section, exposition passage or illustration inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| MKR-FA-002 | Ruby, typography and Latin-letter preservation in the inspection route unverified | NOT_ASSESSED | Verify before any wording, term or typography claim |
| MKR-FA-003 | Possible image-rendered text or unusual resources in larger packages | NOT_ASSESSED | Classify spine members and resources; route any image-rendered prose to STILL_IMAGE inspection |
| MKR-FA-004 | SS and Appendix form relationship to the numbered volumes unassessed | NOT_ASSESSED | Compared only after the strand placement gate |
| MKR-FA-005 | Adaptations, translations and other editions not supplied | SOURCE_SCOPE_LIMIT | No adaptation or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| MKR-FH-001 | 2026-12-11 | Initialized narration, exposition, ruby/gloss, typography, invented-term, illustration, sensitive-framing and pattern schemas | No narration, text or form finding |
