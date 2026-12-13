---
title: "The Rose of Versailles — depicted history, framing and page form"
series: the-rose-of-versailles
artifact_id: ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER
artifact_type: historical_context_and_visual_form_ledger
generation: ROV-G1
version: "1.0"
status: canonical
authority_scope: "Depicted-history, outside-context, chronology, historical-narration, account, action, framing, disclosure, page-form, monologue, rendering-register, lettering and pattern schemas; zero observations"
source_boundary: "Japanese volumes 01-09 metadata verified; no narrative admission or inspection"
canonical_home: series/the-rose-of-versailles/ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Depicted history, framing and page form

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| French court and revolutionary setting, real people and historical narration verified | NONE | Expectation from outside knowledge only |
| Referent of ばら established | NONE | Open question; the title and adaptations are not evidence |
| Depicted-history records | 0 | No court, office, event, date, place, institution, document or real person recorded |
| Outside-context notes | 0 | No outside historical knowledge used |
| Chronology and historical-narration records | 0 | No date, age, time-skip or narration finding |
| Account records | 0 | No account, rumour, letter, pamphlet or decree recorded |
| Action records | 0 | No crowd, riot, battle, duel or execution recorded |
| Framing records | 0 | No finding about how the work presents court, monarchy, revolution, class, gender roles or death |
| Disclosure and prolepsis records | 0 | No reveal, clue or narration anticipating an outcome recorded |
| Page layout, reading order and colour verified | NONE | Edition-specific; unverified for both packaging groups |
| Inspected form, monologue and rendering instances | 0 | No formal findings |
| Motif or imagery patterns, including roses | 0 | Recurrence unassessed |
| Historical accuracy | OUT_OF_SCOPE | No accuracy finding is ever made |
| Anime, film, stage, reception or summary comparison | OUT_OF_SCOPE | No external event, line, costume, motive, outcome or stance claim |

This ledger keeps linked kinds of evidence retrievable together: what history the pages name and show and through which channel; when each scene is set and how the narration presents history; what accounts, rumours and documents claim and how they agree or differ; what crowds, fights and executions the pages show; how the work frames the court, the monarchy, the revolution, class and gender roles; and the page devices, monologue and rendering registers that carry each depiction and disclosure. Full reading or study prose owns the explanation; a row cannot make an event, an account, a stance or a pattern true by naming it. If the first-volume review finds no historical narration or little depicted action, those schemas stay sparse, the decision is recorded in the history table, and the ledger continues with the rest.

## Historical-context boundary

Named history is page evidence of what the work depicts. A depicted-history record states what the page names or shows and the channel that carries it; it never states whether the depiction is historically accurate, and no field exists for that. General historical knowledge an analyst used to frame a question is recorded as an outside-context note, linked to the question it framed, and is never cited as support for a claim. A real person named on the page is recorded as the work's figure. Where the pages themselves dispute a rumour, a public account or an official version, that dispute is an in-world account conflict, recorded as such. Historical narration captions are the work's presentation of history and are recorded as NARRATOR_PRESENTATION, never as verified fact and never as a character's knowledge.

## Record schemas

| Record / key | Required fields |
|---|---|
| Depicted history `ROV-H-nnnn` | What the page names or shows (court, office, institution, event, date, place, document, policy, unit, real person); channel (narration caption, dialogue, account, letter or document, map or genealogy, apparatus, image only); first locator and horizon; who in-world asserts it and with what knowledge; LABEL_ONLY where a name is applied without the page establishing what it refers to; related chronology, account, action, framing and claim records. No accuracy field |
| Outside context `ROV-OC-nnnn` | The general historical or other outside knowledge used; why it was used; the question it framed (question ID); the analyst who supplied it; statement that it supports no claim. Never cited as evidence |
| Chronology `ROV-T-nnnn` | Exact locator range; depicted time and its markers with source layer (caption date, dialogue, document, apparatus, inferred); elapsed-time or time-skip marker; ages shown; flashback or recollection with its teller and depicted time; device that marks the shift; ambiguity |
| Historical narration `ROV-HN-nnnn` | Exact caption region; what the narration asserts about history; date markers; relation to the adjacent scene (frames, summarizes, bridges, comments); whether it anticipates a later outcome (prolepsis, with what it anticipates); whether any character on the page shares that knowledge; quote status; related depicted-history and disclosure records |
| Account `ROV-A-nnnn` | Source (named person, rumour, letter, pamphlet, newspaper, decree, petition, song); audience; what is claimed; source's basis (WITNESSED, HEARD, DOCUMENT, INFERRED, UNSTATED); stated and possible motives; what the page shows of the matter (SHOWN_AS_TOLD, SHOWN_DIFFERENTLY, REPORTED_ONLY); omissions marked by the page; agreement or conflict with other accounts (IDs), preserved unharmonized; locators; related person, knowledge, vital-status and claim records |
| Action `ROV-X-nnnn` | Who, in which unit, household or group as named; orders or demands and who gave them, as shown or told; what the page shows of the crowd, fight, duel, arrest or execution; outcome SHOWN or REPORTED_BY; locators; related person, vital-status, page-form and framing records |
| Framing `ROV-FR-nnnn` | What is framed (a ruler, the court, aristocracy, the people, poverty and privilege, a revolt, an execution, loyalty, duty, gender roles, love, death); channel (character speech or thought with the holder named, narration or caption, apparatus, page form or rendering register); the proposed framing, stated descriptively; rival readings of the same material; counterexamples; whether the record concerns a character's view, the narration's presentation or a candidate work-level pattern; analyst EVALUATION, if any, in its own field and never merged with description |
| Disclosure `ROV-D-nnnn` | What is disclosed; to whom (named character, reader only, both); channel (dialogue, account, letter or document, flashback, narration, page turn, apparatus); first locator and horizon; earlier details now read as preparing it, each marked PROSPECTIVELY_FLAGGED (with its freeze reference) or RETROSPECTIVE; REVEALED_NOT_NEW where it concerns the past; affected knowledge, vital-status, account and claim records |
| Page/sequence form `ROV-F-nnnn` | Witness/image/panels or spread; literal description; structural feature (panel shape and count, borderless or bleeding panel, figure inset, montage, crowd or battle composition, reaction close-up, silent panel, repeated composition, page turn, spread, in-panel document, flashback marker, colour page); proposed effect and evidence label; confidence; rival account; related disclosure/person/action/framing/claim IDs; full reading anchor |
| Monologue/caption `ROV-M-nnnn` | Exact region; attribution and confidence; placement (inside balloon, floating, boxed, over image); interior thought versus narration versus letter voice; addressee if any; relation to shown action; rival attribution |
| Rendering register `ROV-R-nnnn` | Exact locator; register (ordinary, heightened, decorative background, floral or sparkle field, rose imagery, darkened ground, detailed costume or architecture, simplified comic, abstract); literal description first; proposed framing effect; whether the register breaks the work's own convention; no literal-event, symbolic, accuracy, endorsement or diagnostic inference by default |
| Lettering `ROV-L-nnnn` | Exact region; source-language form, script, ruby and quote status; class (speech, thought, caption, letter, diary, decree, pamphlet, sign, printed matter, title, foreign-script text, sound or state effect); attribution as supported; date or place stated in the lettering; minimal excerpt and gloss; channel limits |
| Pattern `ROV-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR, low-confidence handwriting, remembered adaptation lines and remembered outside descriptions are not exact verification. Ruby is recorded with its base text, never in place of it. French names, titles and words are recorded in their katakana or ruby source form with a descriptive gloss; a restored French spelling is never presented as the page's wording. Sound and state effects can describe manner or atmosphere rather than audible events. Decorative rendering, rose imagery and detailed costume drawing are described first; any psychological, symbolic, historical or political meaning remains inference until recurrence or clear dramatic alignment supports it.

## Channel and update rules

Every claim separates what the page shows, what a speaker, account, document or narration caption asserts and what the analyst infers. An account is its source's; it becomes SHOWN only where the page shows the matter independently of the telling, and a scene drawn inside a telling remains the teller's version unless the page marks it otherwise. Conflicting accounts stay side by side with their sources and horizons. A framing record states whose view it is; a work-level stance claim needs a pattern across channels, its counterexamples and its strongest rival. A clue receives prospective credit only if it was flagged in a freeze made before the disclosure and without outside knowledge of the outcome, including knowledge of a real person's fate; otherwise it is RETROSPECTIVE. Patterns start only after recurrence; a familiar shōjo or historical-drama device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or packaging group invalidates unverified form claims until mapped. At each checkpoint, test whether an adaptation, general history, reception or an outside summary has shaped any depicted-history, account, action, framing, disclosure, monologue or form claim; confirm that no accuracy judgment has entered and that outside-context notes remain labelled and non-evidential; reread chronology, account and disclosure records at their own horizons; and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| ROV-HA-001 | No pages, panels, lettering, script or ruby inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| ROV-HA-002 | Setting, historical narration, account structure and depicted action unverified | NOT_ASSESSED | First-volume review confirms, revises or simplifies the chronology, historical-narration, account and action schemas |
| ROV-HA-003 | Referent of ばら unknown | OPEN_QUESTION | Established from inspected pages only, or recorded UNRESOLVED_AT_BOUNDARY |
| ROV-HA-004 | Layout, facing pages and colour of both packaging groups unverified | NOT_ASSESSED | Verify before any spread, page-turn or colour claim, separately for each group |
| ROV-HA-005 | Historical accuracy | OUT_OF_SCOPE | Never assessed inside the project |
| ROV-HA-006 | Anime, films, stage productions, general history, reception and summaries not admitted | SOURCE_SCOPE_LIMIT | No external event, line, costume, motive, outcome, stance or correction; a side-story lane would be separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| ROV-HH-001 | 2026-12-11 | Initialized depicted-history, outside-context, chronology, historical-narration, account, action, framing, disclosure, page-form, monologue, rendering-register, lettering and pattern schemas | No history, account, action, framing, disclosure or form finding |
