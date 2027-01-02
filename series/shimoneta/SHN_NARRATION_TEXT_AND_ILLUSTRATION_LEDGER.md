---
title: "Shimoneta — narration, text and illustration"
series: shimoneta
artifact_id: SHN_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER
artifact_type: text_and_visual_form_ledger
generation: SHN-G1
version: "1.0"
status: canonical
authority_scope: "Focalization, narration, ruby/gloss, typography and masking, coined-term, wordplay, illustration, comic-register and sensitive-framing schemas; zero observations"
source_boundary: "Japanese light-novel volumes 01-11 (volume 09 in two packages) and the EX volume metadata verified; no narrative admission or inspection"
canonical_home: series/shimoneta/SHN_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Narration, text and illustration

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Narrative mode and focalizers verified | NONE | No section inspected; whether sections alternate focalizers is unverified |
| Ruby, masking characters, emphasis and bracket handling verified in the inspection route | NONE | No gloss pattern observed; package titles carry no ruby; the EX title's ○ is unclassified |
| Image-rendered text verified or excluded | NONE | Volumes 04–06 report far higher image counts; unverified |
| Illustrations inventoried / inspected | 0 / 0 | No illustration findings; volume 1 carries a fully illustrated edition designation |
| Inspected form instances / wordplay records | 0 / 0 | No formal findings |
| Sensitive-framing records / minor-protection flags | 0 / 0 | Gate in force |
| Adaptation, translation or other-edition comparison | OUT_OF_SCOPE | No adaptation-performance or edition-variant claim |

This ledger preserves narration, focalization and narrated withholding; ruby, masking characters, typography, coined and substitute terms; wordplay and comic register; illustrations and apparatus; and sensitive framing. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it. Every record carries a lane value (LN or LN-EX) and, where the [minor-protection gate](SHN_ANALYTICAL_METHOD.md#minor-protection-gate) applies, a raised `minor_protection_flag` and category-only content.

## Record schemas

| Record / key | Required fields |
|---|---|
| Narration segment `SHN-N-nnnn` | Lane; witness/spine member/paragraph span; narrative mode (first person, close third, free indirect, frame, document, broadcast, other); focalizer and how marked; change of focalizer from the previous segment; what the narration withholds or defers and where it is later disclosed (linked disclosure or claim IDs); focal character's knowledge limits shaped by the story's rules; reliability notes per act; confidence; rival account |
| Ruby/gloss `SHN-RB-nnnn` | Exact locator; base text; reading; relation (standard reading, alternative reading, euphemism read as another term or the reverse, coined term over an ordinary one, foreign or technical reading, substitution, emphasis, joke); speaker or narrator layer; whether meaning differs between layers; quote status; minimal gloss of both layers, or category only where the gate applies; recurrence links; minor_protection_flag |
| Typography and masking `SHN-T-nnnn` | Exact locator; device (masking character such as ○, × or ■, censored or bleeped rendering, emphasis marks, bracket type such as 『』 or 「」, size or weight change, repeated or broken characters, line or page layout, symbol, blank space, text inside an illustration, image-rendered text, document or broadcast formatting); literal description of the device; what is masked, by category only and never reconstructed where the gate applies; who masks it (narrator, character, in-world censor, typesetting); proposed effect and evidence label; rival account |
| Coined or substitute term `SHN-TERM-nnnn` | Source form with ruby, or category only where the gate applies; first locator and disclosure point; who uses and who coins it, if shown; what the text establishes it denotes, by category; whether it belongs to official language, resistance language, slang or narration; translation or anime terms explicitly excluded; linked rule, resistance or institution IDs; minor_protection_flag |
| Wordplay or comic device `SHN-W-nnnn` | Exact locator; device (pun, euphemism, double meaning, misunderstanding from suppressed knowledge, running gag, parody, other); speaker and audience; function (comic, satirical, political, relational, characterizing); how the scene responds; quote status, with no quotation where the gate applies; minor_protection_flag; linked claims |
| Illustration `SHN-IL-nnnn` | Lane; witness/spine member/image occurrence; class (cover, colour insert, frontispiece, inline, comic page, character page, bonus); placement relative to the scene it depicts and spoiler horizon; literal description, or class, placement and category only where the gate applies; agreement or tension with the prose; credit if inspected; never overrides prose; minor_protection_flag |
| Comic register `SHN-CR-nnnn` | Exact locator (prose passage or illustration); register (ordinary, heightened, slapstick, deadpan, mock-heroic, parodic, other); literal description first; proposed framing effect; no literal-event or diagnostic inference by default |
| Sensitive framing `SHN-SF-nnnn` | Lane; exact locator; participants by key with ages only as the text states them and minor status (STATED_MINOR/STATED_ADULT/UNVERIFIED); category (sexual content handling and its framing, age and consent framing, adult-minor power asymmetry, possession or distribution of prohibited material, coercion, surveillance harm, humiliation, violence, detention, other); framing channel (narration, character account, rule, illustration); comic, satirical, political, relational and ethical functions kept apart; consequence; minimal non-explicit description only where every participant is a stated adult, otherwise none; evidence label; minor_protection_flag; linked ETHICS claims |
| Pattern `SHN-FP-nnnn` | Proposed relation; lane and witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Text extraction that drops ruby or masking characters, OCR of image-rendered text, and remembered anime lines are not exact verification. Heightened or comic rendering is described first; any psychological or symbolic meaning remains inference until recurrence or clear dramatic alignment supports it. Where the minor-protection gate applies, no quotation, paraphrase, description or example of the material is made in any state; the record names the device, the category and the locator, and the material stays in the evidence plane.

## Channel and update rules

Every claim separates what the text shows, what a narrator, focalizer or speaker asserts and what the analyst infers. A focalized detail is evidence of the focalizer's perception before it is evidence of the world; narrated withholding is a disclosure choice, not an event. Ruby base and reading are separate layers; neither is silently preferred. A masking character is a form record: who masks, where, with what effect; the masked content is never restored where the gate applies. Illustrations never override the prose. Patterns start only after recurrence; a familiar light-novel or comedy convention may be routine design rather than meaning specific to this work.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description unless it breached the gate, in which case the breach is redacted by targeted revision with history and flagged to the owner. A changed witness, render or extraction route invalidates unverified wording, ruby, masking and form claims until mapped. At each checkpoint, test whether anime memory, translation wording or general genre expectation has shaped any narration, gloss or form claim, downgrade what the source does not support, and audit every record against the minor-protection gate.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| SHN-FA-001 | No prose section, illustration or image inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| SHN-FA-002 | Ruby, masking-character and typography preservation in the inspection route unverified | NOT_ASSESSED | Verify before any wording, gloss, masking or typography claim |
| SHN-FA-003 | High image counts in volumes 04–06; image-rendered text unverified | NOT_ASSESSED | Classify spine members; route any image-rendered narrative to STILL_IMAGE inspection |
| SHN-FA-004 | Volume 1's fully illustrated edition designation unverified against contents | NOT_ASSESSED | Inventory its illustrations; record the designation as a witness fact |
| SHN-FA-005 | EX form and the ○ in its title unclassified | NOT_ASSESSED | Component classification and EX placement gate; typographic record for the title mark |
| SHN-FA-006 | Sensitive framing may involve minors or persons of UNVERIFIED age | GATE_IN_FORCE | Category, participants, function, consequence and locator only; flag raised and reported to the owner |
| SHN-FA-007 | Anime, translations and other editions not supplied | SOURCE_SCOPE_LIMIT | No adaptation or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| SHN-FH-001 | 2027-01-02 | Initialized narration, ruby/gloss, typography and masking, coined-term, wordplay, illustration, comic-register, sensitive-framing and pattern schemas | No narration, text or form finding |
