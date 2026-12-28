---
title: "Style of Hiroshi Nohara's Lunch — meals, venues and page form"
series: hiroshi-noharas-lunch
artifact_id: HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER
artifact_type: meal_venue_and_visual_form_ledger
generation: HNL-G1
version: "1.0"
status: canonical
authority_scope: "Meal-episode, depicted-food, taste-assertion, venue, stated-principle, price/time, page-form, lettering and pattern schemas; zero observations"
source_boundary: "HNL-JP-V01-W01 through HNL-JP-V15-W01; admission state is owned by the entrypoint"
canonical_home: series/hiroshi-noharas-lunch/HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Meals, venues and page form

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Episodic format and lunch premise verified | NONE | Expectation from the title and bibliographic knowledge only |
| Meal-episode records | 0 | No choice or outcome recorded |
| Depicted-food and taste-assertion records | 0 | No food or taste finding |
| Venue records | 0 | No venue recorded; no real-world verification by rule |
| Stated-principle records | 0 | Whether the work states a code is unassessed |
| Price/time records | 0 | No amount or constraint recorded |
| Page layout, reading order and colour verified | NONE | Edition-specific; unverified |
| Inspected form instances | 0 | No formal findings |
| Running-gag or motif patterns | 0 | Recurrence unassessed |
| Parent-work, adaptation or outside restaurant comparison | OUT_OF_SCOPE | No external fact, taste or venue claim |

This ledger keeps the expected recurring structure of each chapter retrievable: the choice and the meal, what the page shows of the food and what is asserted about it, where it happens, any stated principle the chapter tests, the time and money around it, and the page devices that carry it. Full reading or study prose owns the explanation; a row cannot make a pattern, a principle or a taste true by naming it. If the first-volume review finds the work is not built around meals, or states no code, the affected schemas are narrowed or left empty, the decision is recorded in the history table, and the ledger continues for the dimensions that recur.

## Record schemas

| Record / key | Required fields |
|---|---|
| Meal episode `HNL-M-nnnn` | Witness/chapter/image span; entering situation (time, place, workload, mood, company) as shown; participants; options considered and stated reasons; deciding factor and constraint; venue record; dishes as named and shown; ordering and eating sequence; outcome; consequence persisting past the chapter or RESETS; evidence labels; related person/principle/claim IDs; full reading anchor |
| Depicted food `HNL-DF-nnnn` | Exact locator; dish as named on the page (exact form, quote status) and as rendered; rendering features (reveal panel, close-up, steam or sheen lines, cross-section, portion, colour if present, exaggeration); how it is eaten; what the page shows versus what is asserted; no taste, value or preparation certification |
| Taste/eating assertion `HNL-TA-nnnn` | Speaker or thinker; layer (monologue, speech, caption, narration); exact claim about taste, texture, value or satisfaction; reliability and comic framing; corroborating or contrary page evidence (reactions, leftovers, return visits, outcome); distinction from analyst evaluation |
| Venue `HNL-V-nnnn` | Venue as named or shown; type as page-presented (chain, independent restaurant, stall, convenience store, workplace cafeteria, home, other); reference status (PAGE_NAMED, PAGE_DEPICTED_MARK, GENERIC, UNNAMED); outside verification NOT_PERFORMED by rule; location markers as shown; recurrence links; related meal records |
| Stated principle `HNL-SP-nnnn` | Principle as stated (exact locator, layer, quote status); speaker; scope and conditions; consistent and inconsistent conduct links; exceptions; framing (SINCERE, IRONIC, DEFLATED, UNRESOLVED); status (OPEN, SUPPORTED, CONTESTED, ABANDONED); related claims |
| Price/time `HNL-PT-nnnn` | Amount, budget, time limit or queue as shown or asserted; source layer and asserter; effect on choice; no real-world price comparison or adjustment |
| Page/sequence form `HNL-F-nnnn` | Witness/image/panels or spread; literal description; structural feature (arrival or reveal of the dish, close-up, reaction panel, silent eating panel, monologue caption placement, before/after composition, repeated chapter layout, fantasy or metaphor panel, page turn, spread, colour page); proposed effect and evidence label; confidence; rival account; related meal/person/claim IDs; full reading anchor |
| Lettering `HNL-L-nnnn` | Exact region; source-language form, ruby and quote status; class (speech, thought, monologue caption, narration, menu, sign, price tag, product label, title, sound or eating effect); attribution as supported; minimal excerpt and gloss; channel limits |
| Pattern `HNL-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR, low-confidence handwriting and remembered menus or outside descriptions are not exact verification. Ruby is recorded with its base text, never in place of it. Eating and sound effects can describe manner rather than audible events. Exaggerated rendering of food or of a reaction is described first; any claim about quality or psychological state remains inference.

## Channel and update rules

Every claim separates what the page shows, what a participant asserts and what the analyst infers. No record can certify how a dish tastes, whether it is good value or how it is made. A real establishment or product named on the page is recorded in its exact on-page form; it is not looked up, verified, compared with the real business, reviewed or recommended. A stated principle is that person's account; it becomes a demonstrated pattern only when checked conduct supports it, and exceptions stay attached. Patterns start only after recurrence; a familiar food-manga device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether memory of the parent work, an adaptation or outside restaurant knowledge has shaped any meal, venue, principle or form claim, reread stated principles against conduct at their own horizons, and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| HNL-MA-001 | No pages, panels, lettering or menu text inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| HNL-MA-002 | Episodic format, lunch premise and stated code unverified | NOT_ASSESSED | First-volume review confirms, narrows or retires the meal, venue, principle and price/time schemas |
| HNL-MA-003 | Image-count change at volume 07 unexplained | NOT_ASSESSED | Classify before any volume 07 form record rests on it |
| HNL-MA-004 | Layout, facing pages and colour of the digital edition unverified | NOT_ASSESSED | Verify before any spread, page-turn or colour claim |
| HNL-MA-005 | Real-world venues, products and dishes not verified externally | SOURCE_SCOPE_LIMIT | Page evidence only; no outside lookup, review or recommendation |
| HNL-MA-006 | Parent work and adaptations not admitted | SOURCE_SCOPE_LIMIT | No external fact or event claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| HNL-MH-001 | 2026-12-11 | Initialized meal, food, taste, venue, principle, price/time, form, lettering and pattern schemas | No meal, food, venue, principle or form finding |
