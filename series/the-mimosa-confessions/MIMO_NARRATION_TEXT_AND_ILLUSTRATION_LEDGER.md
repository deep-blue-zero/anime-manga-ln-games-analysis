---
title: "The Mimosa Confessions — narration, text and illustration"
series: the-mimosa-confessions
artifact_id: MIMO_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER
artifact_type: text_and_visual_form_ledger
generation: MIMO-G1
version: "1.0"
status: canonical
authority_scope: "Focalization, retrospective stance, narration, ruby/gloss, typography, illustration, title-and-motif, sensitive-framing with owner flag and pattern schemas; zero observations"
source_boundary: "Japanese light-novel volumes 01-05 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/the-mimosa-confessions/MIMO_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Narration, text and illustration

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Narrative mode, narrators, focalizers and temporal stance verified | NONE | No section inspected |
| Ruby, emphasis and script handling verified in the inspection route | NONE | Text unverified |
| Image-rendered text verified or excluded | NONE | No image or spine counts in the import record |
| Illustrations inventoried / inspected | 0 / 0 | No illustration findings; illustration credit unverified |
| Title-and-motif records (ミモザ, 告白) | 0 | NO_FINDINGS until the text invokes a cue |
| Inspected form instances | 0 | No formal findings |
| Sensitive-framing records / owner flags raised / reviewed | 0 / 0 / 0 | No findings |
| Adaptation, translation or other-edition comparison | OUT_OF_SCOPE | No adaptation or edition-variant claim |

This ledger preserves narration, focalization, retrospective stance and narrated withholding; ruby, typography and text set apart (messages, letters, documents); illustrations and apparatus; records of any in-text invocation of the title's cues; and every sensitive-framing record with its owner flag. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it. Every record carries a component value (MAIN or APPARATUS).

## Record schemas

| Record / key | Required fields |
|---|---|
| Narration segment `MIMO-N-nnnn` | Witness/spine member/paragraph span; narrative mode (first person, close third, free indirect, frame, letter, message or document, other); narrator and focalizer and how each is marked; temporal stance (immediate, retrospective from a later vantage, recollection of earlier years, anticipation) and how shifts are marked; what the narrating self knows that the experiencing self does not, where shown; what the narration withholds or defers and where it is later disclosed (linked disclosure or claim IDs); reliability notes per act; whether another section narrates the same events from another person; confidence; rival account |
| Script/ruby/gloss `MIMO-RB-nnnn` | Exact locator; base text and its script; reading; relation (standard reading, deliberate gloss, name reading, nickname, emphasis, joke); speaker or narrator layer; whether meaning differs between layers; quote status; minimal gloss of both layers; recurrence links |
| Typography `MIMO-T-nnnn` | Exact locator; device (emphasis marks, bracket type such as 『』, 「」 or 〈〉, size or weight change, repeated or broken characters, line or page layout, scene-break marker, message or letter layout, symbol, blank space, text inside an illustration, image-rendered text); literal description; proposed effect and evidence label; rival account |
| Illustration `MIMO-IL-nnnn` | Witness/spine member/image occurrence; class (cover, colour insert, frontispiece, inline, character page); placement relative to the scene it depicts and spoiler horizon; literal, non-explicit description; agreement or tension with the prose; credit if inspected; never overrides prose and never establishes identity, self-understanding or age; linked sensitive-framing record where the gate applies |
| Title and motif `MIMO-TM-nnnn` | Cue (ミモザ, 告白, or a recurring object or image); exact locator of the in-text invocation; who invokes it and in what layer; sense in context (for 告白: disclosure, admission, declaration of feeling, other, UNRESOLVED); proposed function; strongest non-allusive or alternative reading; external associations labeled CONTEXT; recurrence links |
| Sensitive framing `MIMO-SF-nnnn` | Exact locator only (no excerpt); participants by subject key, each with age as stated or UNVERIFIED; category (age and consent framing, adult-minor power asymmetry, sexual content handling and its framing, harassment or exclusion, violence, self-harm or distress, other); depiction level (depicted, summarized, recalled, reported, implied); framing devices the text uses, named at category level; narrative function; evidence label; owner flag (RAISED, REVIEWED with date and owner record); linked claims |
| Pattern `MIMO-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. Text extraction that drops ruby or normalizes script width, OCR of image-rendered text and remembered outside wording are not exact verification. A sensitive-framing record never carries an excerpt, a detailed paraphrase or any elaboration, and no record in any ledger may quote material that a sensitive-framing record covers; where the gate applies, the record names categories and framing devices only. An owner flag is raised for every instance where the gate applies and is never cleared by unit acceptance. Illustration descriptions are literal and non-explicit; any psychological or symbolic meaning remains inference until recurrence or clear dramatic alignment supports it.

## Channel and update rules

Every claim separates what the text shows, what a narrator, focalizer or speaker asserts and what the analyst infers. A focalized detail is evidence of the focalizer's perception before it is evidence of the world; a retrospective narrator's later knowledge is kept apart from what the experiencing self knew at the scene; narrated withholding is a disclosure choice, not an event. Ruby base and reading are separate layers; neither is silently preferred. Illustrations are a separate visual witness and never override the prose. Patterns start only after recurrence; a familiar light-novel or school-drama convention may be routine design rather than meaning specific to this work.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness, render or extraction route invalidates unverified wording, ruby and form claims until mapped. At each checkpoint, test whether outside synopses, the general-knowledge premise, a title cue or genre expectation has shaped any narration, gloss, title or form claim and downgrade what the source does not support; confirm that every sensitive-framing record stays at framing level and that every owner flag is listed.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| MIMO-FA-001 | No prose section or illustration inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| MIMO-FA-002 | Ruby, emphasis and script preservation in the inspection route unverified | NOT_ASSESSED | Verify before any wording, gloss or typography claim |
| MIMO-FA-003 | Image content and possible image-rendered text unknown | NOT_ASSESSED | Classify spine members; route illustrations and any image-rendered text to STILL_IMAGE inspection |
| MIMO-FA-004 | Narrative mode, narrator identity and temporal stance unknown | NOT_ASSESSED | Narration-segment records from the first inspection; no confessional or retrospective frame assumed from the title |
| MIMO-FA-005 | Sensitive-framing content unassessed | NOT_ASSESSED | Gate applied at every reading; owner flags listed in each manifest |
| MIMO-FA-006 | Adaptations, translations and other editions not supplied | SOURCE_SCOPE_LIMIT | No adaptation or edition-variant claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| MIMO-FH-001 | 2027-01-02 | Initialized narration and temporal-stance, script/ruby/gloss, typography, illustration, title-and-motif, sensitive-framing with owner flag and pattern schemas | No narration, text or form finding |
