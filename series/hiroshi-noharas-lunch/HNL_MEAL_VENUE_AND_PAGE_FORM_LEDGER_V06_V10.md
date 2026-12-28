---
title: "Style of Hiroshi Nohara's Lunch — meals, venues and page form, V06 to V10"
series: hiroshi-noharas-lunch
artifact_id: HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V06_V10
artifact_type: meal_venue_and_visual_form_ledger
generation: HNL-G1
version: "1.0"
status: canonical
authority_scope: "Meal, comparison, venue, principle, page-form and pattern records for V06 to V10, with the schemas in force and the cumulative tables"
source_boundary: "HNL-JP-V06-W01 through HNL-JP-V10-W01; admission state is owned by the entrypoint"
canonical_home: series/hiroshi-noharas-lunch/HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V06_V10.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Meals, venues and page form, V06 to V10

Rows for V01 to V05 are in [the earlier ledger](HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER.md). This file begins with the schemas and the state in force after the [semantic checkpoint after V05](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md). The tables headed "at the end of V05" are not edited after opening; a change stands in the block of its volume. A correction to an earlier row is entered here under that row's ID. Chapter numbers run through (1–9 V01, 10–18 V02, 19–27 V03, 28–36 V04, 37–45 V05), so that a cumulative table can be cut at the end of any volume.

| Control | Current state | Limit |
|---|---|---|
| Meal and comparison records | 45 | V01 to V05, one per chapter, in the earlier ledger |
| Stated-principle records | 55 | 26 GENERAL, 22 KIND, 7 for one meal only |
| Venue records | 26 | As named or shown; no real-world verification by rule |
| Form records | 35 | This digital edition only |
| Patterns | 10 | Four of them closed at the semantic checkpoint after V05 |
| Volumes entered | 0 of 5 | V06 to V10 |
| Parent-work, adaptation or outside restaurant comparison | OUT_OF_SCOPE | No external fact, taste or venue claim |

## Record schemas

Retired for new rows are the depicted-food record (HNL-DF), whose thirty-five rows are cited once outside their own ledger and whose substance moves to the meal row, and three comparison columns: "Order of criterion and disturbance" and "Repair", which served questions now closed, and "Earlier principles", which the register replaces. Existing rows stay.

| Record | Exact rule |
|---|---|
| Meal row `HNL-M-nnnn` | Columns: Meal; Chapter and images; Venue, dishes and prices as printed; Shops and dishes rejected; Eating sequence (what is shown, what is asserted by whom and in which layer, where the two disagree); Open after the chapter; Links and reading. One row per chapter; a chapter without a lunch is marked NO_LUNCH. Situation, causes, grounds and close stand in the comparison row and are not repeated. No taste, value or preparation is certified |
| Venue row `HNL-V-nnnn` | Only for a place seen or cited in a second chapter, or the scene of a memory. A promised return is entered under HNL-Q0015. Other fields as before |
| Principle row `HNL-SP-nnnn` | Only if the wording commits its speaker to an act or forbids one, and either its reach is GENERAL or it concerns a kind of dish, shop or company that an earlier chapter has shown. Any other statement of a kind stays in the meal row with wording and locator and is raised if its subject returns. Fields as before |
| Occasion of a principle | Columns in the volume block: Principle; Chapter and locator; What the situation asked; What he did; What the opposite would have been; Said or not. The chapter number is added to the register. Entered only if the opposite conduct was possible and would have counted against the principle. An emptied dish is an occasion of HNL-SP-0003 only if something stood against finishing. Values: RECALLED, he mentions the rule as one that he holds or has stated; RESTATED, he states the rule or makes the resolve that applies it, in the same or nearly the same words, without referring to the earlier occasion; APPLIED_UNSTATED; IGNORED; CONTRADICTED |
| Form row `HNL-F-nnnn` | Only for a form that the reading argues; the reading cites the row and the row links the passage. Fields as before |
| Pattern | One cumulative table, one row per pattern: rule, chapters, count, doubtful chapters. The volume adds chapter numbers. A pattern without a new instance in two successive volumes that gave it an occasion is closed at the next semantic checkpoint |

Chapter comparison, one row per chapter with a value in every field:

| Field | Values | Serves |
|---|---|---|
| First cause of the wish | OWN_STATE (hunger, habit, memory of a dish or shop), DISPLAY, OTHER_PERSON, OCCASION, OTHER with its cause, NOT_SHOWN | HNL-Q0008 |
| What settles the shop; what settles the dish | STATED_GROUND (before the decision), OTHER_PERSON, CIRCUMSTANCE, DISPLAY, UNSTATED; one value each | HNL-Q0008 |
| Price and time | As printed, with layer; GROUND, LIMIT, DECLINED, NO_EFFECT, NOT_SHOWN. Must agree with the field before it | HNL-SP-0001 |
| Aim named before ordering | The aim in his words with locator, then MET, MISSED or NOT_SHOWN; or NONE_NAMED. An aim named after the order does not count | HNL-C0013 |
| Company and family | Who shares the meal, who proposed it, who declined; FAMILY (appears, writes, speaks or is thought of), HOUSE_ONLY or ABSENT | HNL-Q0014, HNL-C0005 |
| People in his thoughts | BELIEF: each firm assertion about another person, BORNE_OUT, REFUTED or UNTESTED, and whether he speaks or acts on it. SEEN: a thought of how he appears, THREAT or HOPE, and whether the recognition comes. DUTY: someone elsewhere who counts on him, KEPT_IN_MIND or FORGOTTEN, and what he does when reminded. NONE | HNL-C0003, HNL-C0010, HNL-C0017 |
| What he says to another person | ACCOUNT: his words, to whom, the ground shown to the reader, FULL, PART or NONE, and the other's next reply or thought, by the rule of [section 3.3 of the checkpoint](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md#33-how-hnl-c0015-was-recounted). NORM: a general norm spoken aloud, with its addressee. NO_CASE | HNL-C0015, HNL-C0004, HNL-Q0009 |
| Finish | EMPTY_DRAWN, STATED, LEFT, INTERRUPTED, NOT_SHOWN; with PRESSED if pain, watchers, fullness, amount or time stood against finishing | HNL-SP-0003 |
| Credit | Praise or thanks beyond formula to whoever made or served the food: RECEIVED, THOUGHT_ONLY, FORMULA_ONLY, NONE. Praise of others goes to the relationship record | HNL-Q0010 |
| Close | SPOILED_FOR_HIM, SPOILED_FOR_ANOTHER, RESTORED, INTACT, by the rules of the [pattern table](#patterns) | HNL-FP-0003 |

"Fields as before" refers to the [schemas of the earlier ledger](HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER.md#record-schemas). Three of its rules continue unchanged.

- Every chapter receives a value in every field, so that chapters which show nothing are counted with the rest. Locators support each value that is not an absence. Full reading or study prose owns the explanation; a row cannot make a pattern, a principle or a taste true by naming it.
- Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR, low-confidence handwriting and remembered menus or outside descriptions are not exact verification. Ruby is recorded with its base text, never in place of it. Eating and sound effects can describe manner rather than audible events. Exaggerated rendering of food or of a reaction is described first; any claim about quality or psychological state remains inference.
- The records of each volume form one block headed `## VNN records`, with the witness stated once. A bare locator such as `i0012 P3` belongs to the block's own volume; any other reference carries its volume, as in `V01 i0012 P3`.

The block of each volume, headed `## VNN records`, is inserted here when the volume is entered, with its witness stated once.

## Cumulative tables

Both tables are carried forward from the semantic checkpoint after V05 ([principles](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md#61-register-of-later-occasions), [patterns](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md#71-patterns)) and are continued by adding chapter numbers, so that every occasion carries its chapter.

### Stated principles

Each statement is listed with the chapters after its first occasion in which its own words covered the situation.

| Principle | First occasion | Later occasions | Could the opposite have happened? | Status |
|---|---|---|---|---|
| HNL-SP-0001, a professional weighs his condition, his wallet and the shop | 1 | Wallet weighed: 4, 19, 23, 31, 37. Condition weighed: 38. Named by its title and applied: 15. Weighed and overruled: 12. Not weighed: 2, 26 | Yes | CONTESTED |
| HNL-SP-0003, leave nothing that is served | 1, finished | Where finishing is hard: 2, 12, 19 finished; 29 vowed in nearly the words of 1, end not shown (RESTATED). 38: he will not waste the soup that forms. Against: ramen soup, 3. No difficulty: 9, 27, 30, 35, 42, 43 | Yes | SUPPORTED where finishing is hard; ramen soup excepted |
| HNL-SP-0006, hold to one's own preferences | 2, broken | Kept 6, 8, 9, 13, 25, 28; dropped 5, 7, 16, 32, 41 | No: any conduct agrees with this or with HNL-SP-0007 | CONTESTED; coded again only if it is stated again |
| HNL-SP-0007, adapt to circumstances | 2, an excuse | 4, 5, 7, 8, 9, 17, 29, 37, 40 | No | OPEN; coded again only if it is stated again |
| HNL-SP-0010, a warrior never gives up | 4 | 9 (as an order to himself), 12, 36 | Hardly | SUPPORTED by conduct |
| HNL-SP-0012, when in Rome | 7 | 24 | Yes | OPEN |
| HNL-SP-0018, what is good is good | 3, an excuse | For: 32, 41. Against: 33, 45 | Yes | CONTESTED |
| HNL-SP-0022, take on what is new | 11 | For: 16, 22, 34. Against: 20 | Yes | CONTESTED |
| HNL-SP-0024, answer a client at once | 14, twice | 26; 33, newly entered: asked to a client's tasting he answers 「はい！お任せください!!」 ("Yes! Leave it to me!!", V04 i0104 P3), though he is tired of the dish | Yes | SUPPORTED |
| HNL-SP-0025, order what is popular | 16 | For: 34, 44; as reassurance after the order, 26. Against: 25, 41 | Yes | CONTESTED |
| HNL-SP-0026, eating brightens the mood | 17 | 27 | Commits to nothing | OPEN |
| HNL-SP-0028, seven-spice with hot soba | 11, the dish departs from it | 35 | Yes | SUPPORTED on one occasion |
| HNL-SP-0034, shredded cabbage with fried food | 28 | 41, newly entered: he turns to the cabbage beside a fried cutlet without the maxim (V05 i0081 P4–P5) | Commits to nothing | OPEN |
| HNL-SP-0039, something new makes a meal more enjoyable | 32 | For: 33, 34, 39, 44. Suspicion first: 41 | Yes | SUPPORTED |
| HNL-SP-0041, put lunch to use for work | 33, untrue of the days it explains | 34, in vain; 45, carried out | Yes | CONTESTED |
| HNL-SP-0046, explain as a television food report does | 37, fails | 45, named; it works when Kawaguchi does it | Yes | SUPPORTED in one case |
| HNL-SP-0049, simply wait | 40 | 44, before the meal; afterwards he takes up the telephone | Yes | OPEN |

Without a later occasion are HNL-SP-0002, HNL-SP-0009, HNL-SP-0013, HNL-SP-0014, HNL-SP-0017, HNL-SP-0019 to HNL-SP-0021, HNL-SP-0023, HNL-SP-0027, HNL-SP-0029 to HNL-SP-0033, HNL-SP-0035 to HNL-SP-0038, HNL-SP-0040, HNL-SP-0042, HNL-SP-0043, HNL-SP-0045, HNL-SP-0047, HNL-SP-0048 and HNL-SP-0050 to HNL-SP-0055. Of these, HNL-SP-0029 was withdrawn (ABANDONED), and HNL-SP-0051 gives very similar advice to the same man. HNL-SP-0017 had occasions of a kind in 16 and 19, but nothing was tested there. Statements about one meal, which no later chapter can test, are HNL-SP-0004, HNL-SP-0005, HNL-SP-0008, HNL-SP-0011, HNL-SP-0015, HNL-SP-0016 and HNL-SP-0044.

### Patterns

Each pattern has one rule.

| Pattern | Rule | Chapters | Count | Doubtful, or changed against the earlier record |
|---|---|---|---|---|
| Frame | Sixteen story pages, title roundel, 「おしまい」 ("The end") | all | 45 of 45 | none |
| HNL-FP-0003, last page spoils the lunch or its result for him | Something on the last page takes away from the lunch or its result, and he notices | 1–4, 10, 20, 25, 28–33, 35, 37, 38, 40, 43, 44 | 19 | 31 and 37 added. 20 is doubtful, since the lunch had already lost its savour. HNL-C0009 |
| The same, for another person or for the reader only | He does not notice | 5, 15, 26, 41, 42 | 5 | 5, 15 and 42 had been coded INTACT, 26 and 41 PUNCTURED |
| Last page restores | Trouble, then repair on the last page | 6, 9, 12, 18, 19, 21, 34, 45 | 8 | 6 and 9 added |
| Last page intact | None of these | 7, 8, 11, 13, 14, 16, 17, 22, 23, 24, 27, 36, 39 | 13 | In 23 he declares a defeat, but not of the meal |
| HNL-FP-0007, missed breakfast | A missed breakfast is mentioned; he then wishes to eat heartily | 1, 12, 15, 29 | 4 of 4 | none |
| HNL-FP-0010, new: portion too large | The amount shocks him or he is full; he then vows to finish | 1, 12, 29 | 3 of 4 | Counter-instance 7. In 2 he vows because he believes himself watched |
| HNL-FP-0005, overheard talk | Talk not addressed to him, heard that day, changes shop, dish, manner or pleasure | 1, 2, 9, 16, 30, 41, 44 | 7 | 24 doubtful |
| HNL-FP-0008, says outside that it was good | Spoken after leaving, nobody near | 9, 16, 18, 24, 25, 27, 39–42 | 10 | 6 is a near case in thought (V01 i0100 P2) |
| HNL-FP-0001, これこれ ("This is it") | Said or thought of food present | 1, 2, 4, 6, 8, 9, 13, 14, 18, 24, 25, 40, 43 | 13 | In 42 of a picture |
| HNL-F-0003, blacked-out eyes | The drawing device | 1–9, 10–13, 17, 19–21, 23, 25, 28, 31, 33, 35, 36, 38, 40, 43, 44 | 28 | 34 doubtful. The falling count (9, 5, 5, 5, 4) is no fall in dismay, which other means express as well. HNL-C0012 |
| Eats alone | Nobody he knows, and nobody who joins him, shares the meal | all but 7, 13, 20, 21, 22, 32, 33, 36, 45 | 36 | 33 mixed |
| Family | A member appears, writes, speaks or is thought of | 1, 2, 3, 6, 7, 9, 10, 16, 18, 22, 29, 36, 40, 45 | 14 | 22 added; 38, where only the house is seen, removed |
| Lunch of an earlier chapter recalled | He or the page refers to it | 15, 18 | 2 | 41 very possibly recalls 24 |

Closed without new instances are HNL-FP-0002 (Misae announces dinner, 1, 3 and 6) and HNL-FP-0006 (self-praise and later ぴったり, "just right", 15 and 16). HNL-FP-0004 duplicates HNL-C0010, and HNL-FP-0009 is a selection by its own statement. All four rows stay as history.

## Channel and update rules

Every claim separates what the page shows, what a participant asserts and what the analyst infers. No record can certify how a dish tastes, whether it is good value or how it is made. A real establishment or product named on the page is recorded in its exact on-page form; it is not looked up, verified, compared with the real business, reviewed or recommended. A stated principle is that person's account; it becomes a demonstrated pattern only when checked conduct supports it, and exceptions stay attached. Patterns start only after recurrence; a familiar food-manga device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether memory of the parent work, an adaptation or outside restaurant knowledge has shaped any meal, venue, principle or form claim, reread stated principles against conduct at their own horizons, and downgrade what the pages do not support.

The rows HNL-MA-001 to HNL-MA-006 are carried forward in the wording of the earlier ledger. HNL-Q0012, which HNL-MA-002 names, was closed at the semantic checkpoint after V05.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| HNL-MA-001 | No pages, panels, lettering or menu text inspected | V01–V05 INSPECTED; V06–V15 NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| HNL-MA-002 | Episodic format, lunch premise and stated code unverified | CONFIRMED FOR V01 TO V05 as to format and premise; whether a code or a competence underlies the statements is HNL-Q0012 | First-volume review confirms, narrows or retires the meal, venue, principle and price/time schemas |
| HNL-MA-003 | Image-count change at volume 07 unexplained | NOT_ASSESSED | Classify before any volume 07 form record rests on it |
| HNL-MA-004 | Layout, facing pages and colour of the digital edition unverified | VERIFIED FOR V01 TO V05 | Verify before any spread, page-turn or colour claim |
| HNL-MA-005 | Real-world venues, products and dishes not verified externally | SOURCE_SCOPE_LIMIT | Page evidence only; no outside lookup, review or recommendation |
| HNL-MA-006 | Parent work and adaptations not admitted | SOURCE_SCOPE_LIMIT | No external fact or event claim; any expansion separately governed |

## History

| History ID | Date | Operation | Result |
|---|---|---|---|
| HNL-MH-015 | 2026-12-28 | Opened at the semantic checkpoint after V05 | Schemas and state in force entered from the checkpoint; no record of V06 |
