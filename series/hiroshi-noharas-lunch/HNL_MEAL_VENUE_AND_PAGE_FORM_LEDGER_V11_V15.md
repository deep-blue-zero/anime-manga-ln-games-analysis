---
title: "Style of Hiroshi Nohara's Lunch — meals, venues and page form, V11 to V15"
series: hiroshi-noharas-lunch
artifact_id: HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V11_V15
artifact_type: meal_venue_and_visual_form_ledger
generation: HNL-G1
version: "1.0"
status: canonical
authority_scope: "Meal, comparison, venue, principle, page-form and pattern records for V11 to V15, with the schemas in force and the cumulative tables"
source_boundary: "HNL-JP-V11-W01 through HNL-JP-V15-W01; admission state is owned by the entrypoint"
canonical_home: series/hiroshi-noharas-lunch/HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V11_V15.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Meals, venues and page form, V11 to V15

Rows for V01 to V05 and for V06 to V10 are in [the first ledger](HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER.md) and [the second](HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V06_V10.md). This file begins with the schemas and the state in force after the [semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md). The tables headed "at the end of V10" are not edited after opening. A correction to an earlier row is entered here under that row's ID. Chapter numbers run through (82–90 V10, 91–99 V11, 100–108 V12, 109–117 V13, 118–126 V14, 127–135 V15). The block of V15 stands last. After the commit that closes V14 nothing above it changes except the front matter, and every row, count, correction, history row and addition of V15 is entered below its heading.

| Control | Current state | Limit |
|---|---|---|
| Meal and comparison records | 90 | One per chapter; 1 to 45 in the first ledger, 46 to 90 in the second |
| Stated-principle records | 62 | 33 GENERAL, 22 KIND, 7 for one meal only |
| Venue records | 26 | As named or shown; no real-world verification by rule |
| Form records | 39 | This digital edition only |
| Patterns | 10 with a number | Five patterns are continued in the table below |
| Volumes entered | 0 of 5 | V11 to V15 |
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
| First cause of the wish | OWN_STATE (hunger, habit, memory of a dish or shop), DISPLAY, OTHER_PERSON, OCCASION, OTHER with its cause, NOT_SHOWN. A lunch arranged because of an apology, a success or a reprimand is OCCASION, whoever the other person is | [section 7.2 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#72-who-begins-a-lunch) |
| What settles the shop; what settles the dish | STATED_GROUND (before the decision), OTHER_PERSON, CIRCUMSTANCE, DISPLAY, UNSTATED; one value each | [section 7.2 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#72-who-begins-a-lunch) |
| Price and time | As printed, with layer; GROUND, LIMIT, DECLINED, NO_EFFECT, NOT_SHOWN. Must agree with the field before it | HNL-SP-0001 |
| Aim named before ordering | The aim in his words with locator, then MET, MISSED or NOT_SHOWN; or NONE_NAMED. Beside MET or MISSED stands MOOD, BUSINESS or MEAL. An aim named after the order does not count | HNL-C0013 |
| Company and family | Who shares the meal, who proposed it, who declined; FAMILY (appears, writes, speaks or is thought of), HOUSE_ONLY or ABSENT | HNL-Q0014, HNL-C0005 |
| People in his thoughts | BELIEF: only a belief about a person that the pages show to be wrong, with the page on which he learns it, or NEVER_LEARNED. DUTY: only when something had slipped his mind and is recalled, and what he does then. NONE | HNL-C0003, HNL-C0017 |
| What he says to another person | TOLD: for each such belief, and for each meal or present with a printed aim for somebody, whether he tells that person, with locator. NORM: a general norm spoken aloud, with its addressee. NO_CASE | HNL-C0003, HNL-C0015, HNL-C0004, HNL-Q0009 |
| Finish | EMPTY_DRAWN, STATED, LEFT, INTERRUPTED, NOT_SHOWN; with PRESSED if pain, watchers, fullness, amount or time stood against finishing | HNL-SP-0003 |
| Credit | Praise or thanks beyond formula to whoever made or served the food: RECEIVED, THOUGHT_ONLY, FORMULA_ONLY, NONE; "after a question" is added where it applies. Praise of others goes to the relationship record | HNL-Q0010 |
| Close | SPOILED_FOR_HIM, SPOILED_FOR_ANOTHER, RESTORED, INTACT, with "plain" or "weak" beside the close, by the rules of the [pattern table](#patterns) | HNL-FP-0003 |

"Fields as before" refers to the [schemas of the earlier ledger](HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER.md#record-schemas). Three of its rules continue unchanged.

- Every chapter receives a value in every field, so that chapters which show nothing are counted with the rest. Locators support each value that is not an absence. Full reading or study prose owns the explanation; a row cannot make a pattern, a principle or a taste true by naming it.
- Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR, low-confidence handwriting and remembered menus or outside descriptions are not exact verification. Ruby is recorded with its base text, never in place of it. Eating and sound effects can describe manner rather than audible events. Exaggerated rendering of food or of a reaction is described first; any claim about quality or psychological state remains inference.
- The records of each volume form one block headed `## VNN records`, with the witness stated once. A bare locator such as `i0012 P3` belongs to the block's own volume; any other reference carries its volume, as in `V01 i0012 P3`.

## Cumulative tables at the end of V10

Both tables stand at chapter 90 and are carried forward from the [semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#6-principles-against-conduct) and the [ledger for V06 to V10](HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V06_V10.md#cumulative-tables). Every occasion carries its chapter.

### Stated principles

Each statement is listed with the chapters after its first occasion in which its own words covered the situation. Statements with one norm or one occasion in common share a line.

| Principle | First occasion | Later occasions | Could the opposite have happened? | Status |
|---|---|---|---|---|
| HNL-SP-0001, a professional weighs his condition, his wallet and the shop | 1 | Wallet weighed: 4, 19, 23, 31, 37, 53, 62, 66. Condition weighed: 38, 48, 64. Named by its title and applied: 15. Weighed and overruled: 12, 47, 52, 71. Not weighed: 2, 26 | Yes | CONTESTED |
| HNL-SP-0003, leave nothing that is served | 1, finished | Where finishing is hard: 2, 12, 19, 64, 74 (weak) finished; 29 vowed in nearly the words of 1, end not shown (RESTATED). 38: he will not waste the soup that forms. Against: ramen soup, 3. No difficulty: 9, 27, 30, 35, 42, 43. Left without a decision: a little sauce, 44; noodles and other dishes, 80, interrupted by a call | Yes | SUPPORTED where finishing is hard; ramen soup excepted. No decision to leave food is shown in ninety chapters |
| HNL-SP-0010, a warrior never gives up | 4 | 9 (as an order to himself), 12, 36 | Hardly | SUPPORTED by conduct |
| HNL-SP-0012, when in Rome | 7 | 24 | Yes | OPEN |
| HNL-SP-0018, what is good is good | 3, an excuse | For: 32, 41. Against: 33, 45 | Yes | CONTESTED |
| HNL-SP-0022, with HNL-SP-0039 and HNL-SP-0053: take on what is new | 11 | For: 16, 22, 33, 34, 39, 44, 46, 49, 50, 59, 63, 71, 73, 76, 82, 84 (RESTATED aloud), 86 (weak), 88. Against: 20; 41, at first; 58, the known kind preferred | Yes, at little cost | SUPPORTED as a taste |
| HNL-SP-0024, answer a client at once | 14, twice | 26; 33, newly entered: asked to a client's tasting he answers 「はい！お任せください!!」 ("Yes! Leave it to me!!", V04 i0104 P3), though he is tired of the dish | Yes | SUPPORTED |
| HNL-SP-0025, order what is popular | 16 | For: 34, 44, 55, 76, 77, 83, 90 (the last three weak); as reassurance after the order, 26. Against: 25, 41, 87 | Yes | CONTESTED |
| HNL-SP-0028, seven-spice with hot soba | 11, the dish departs from it | 35 | Yes | SUPPORTED on one occasion |
| HNL-SP-0029, with HNL-SP-0051: at work keep to the set way | 20, withdrawn aloud | 41, similar advice to the same man, overtaken by a guest's words | Yes | ABANDONED, and advised again |
| HNL-SP-0032, with HNL-SP-0059: no drink when work follows | 24, an alcohol-free beer | 60, not even that; 69, weak | Yes | SUPPORTED for alcohol, CONTESTED for alcohol-free beer |
| HNL-SP-0035, a colleague's trouble once noticed cannot be ignored | 28, on a false premise | 58, 69 (after an evasion), 72, 78. Asked for help: 45 | Yes | SUPPORTED, MODERATE |
| HNL-SP-0041, put lunch to use for work | 33, untrue of the days it explains | 34, in vain; 45, carried out; 53 doubtful, as rest before work; 63, 68, in vain; 72, with ill result; 74, with gain; 75, late; 78, for a colleague and without gain for the business; 84, in vain. Against: 59, an escape from work. Both in one chapter: 67, first an escape, then used | Yes | CONTESTED |
| HNL-SP-0046, explain as a television food report does | 37, fails | 45, named; it works when Kawaguchi does it | Yes | SUPPORTED in one case |
| HNL-SP-0049, simply wait | 40 | 44, before the meal; afterwards he takes up the telephone. 48, he waits but frets. 53, he waits for strangers to finish. 63, he waits, for another reason. Wait filled: 59, 62 | Yes | OPEN |
| HNL-SP-0056, with HNL-SP-0030, HNL-SP-0038 and HNL-SP-0043: each may eat in his or her own way | 20, against his first view | 32, against his first view, after Kawaguchi has stated it; 35, said alone; 47, followed; 72, against his first view, RESTATED in the word of 35, a pretext and then believed; 78, unstated. Against, as worded: 49, evening | Yes | CONTESTED: he begins from one right way in 20, 32 and 72 and is brought round each time |
| HNL-SP-0058, the spirit of sharing in food and work | 58, in irritation | For: 61 | Yes | OPEN |
| HNL-SP-0060, a little extra trouble matters | 67, followed the same afternoon | 80, weak, first against it, then for it; 86, weak, for it | Yes | OPEN |
| HNL-SP-0061, the longer the gap, the harder it gets to say | 75, disregarded | Against: 80. For: 85, weak | Yes | OPEN |

Out of the register, with their rows kept, go HNL-SP-0006, HNL-SP-0007, HNL-SP-0026 and HNL-SP-0034, because no conduct could go against them. HNL-SP-0036, HNL-SP-0050 and HNL-SP-0055 no longer wait for an occasion, since none can come. Without a later occasion are HNL-SP-0002, HNL-SP-0009, HNL-SP-0013, HNL-SP-0014, HNL-SP-0017, HNL-SP-0019 to HNL-SP-0021, HNL-SP-0023, HNL-SP-0027, HNL-SP-0031, HNL-SP-0033, HNL-SP-0037, HNL-SP-0040, HNL-SP-0042, HNL-SP-0045, HNL-SP-0047, HNL-SP-0048, HNL-SP-0052, HNL-SP-0054, HNL-SP-0057 and HNL-SP-0062. Statements about one meal, which no later chapter can test, are HNL-SP-0004, HNL-SP-0005, HNL-SP-0008, HNL-SP-0011, HNL-SP-0015, HNL-SP-0016 and HNL-SP-0044.

### Patterns

Each pattern has one rule. Patterns that are not listed stand closed in the [ledger for V06 to V10](HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V06_V10.md#patterns).

| Pattern | Rule | Chapters | Count | Doubtful, or changed against the earlier record |
|---|---|---|---|---|
| HNL-FP-0003, last page spoils the lunch or its result for him | Something on the last page takes away from the lunch or its result, and he notices. A new chapter is entered with "plain" or "weak". Weak means that the meal itself stays good and that what is lost is small, uncertain or belongs to another day. From V06 on fifteen are plain (52, 58, 61, 63, 64, 66, 70, 72, 73, 78, 79, 80, 81, 82, 90) and ten weak (47, 48, 55, 57, 74, 76, 77, 84, 85, 86) | 1–4, 10, 20, 25, 28–33, 35, 37, 38, 40, 43, 44, 47, 48, 52, 55, 57, 58, 61, 63, 64, 66, 70, 72–74, 76–82, 84–86, 90 | 44 | 31 and 37 added. 20 is doubtful, since the lunch had already lost its savour; in 47 and 48 the loss is slight; 55 and 57 are weak, since he loses an answer and a peace and not the meal. In 64, 66, 70 and 72 the food stays good and something bound up with the lunch is lost. 74, 76 and 77 are weak: an ease, a success as teller, a dish on a later day. 80 and 81 also spoil something for Misae and Haruka and are counted here only. 84, 85 and 86 are weak: a junior applies elsewhere, a success brings his firm nothing, the dish has another name. HNL-C0009 |
| The same, for another person or for the reader only | He does not notice | 5, 15, 26, 41, 42, 54, 62, 71 | 8 | 5, 15 and 42 had been coded INTACT, 26 and 41 PUNCTURED. 54 spoils a plan of Haruka's, not her meal; 62 and 71 leave her frightened at work, while he is content |
| Last page restores | Trouble, then repair on the last page | 6, 9, 12, 18, 19, 21, 34, 45, 67, 69, 75, 83, 87, 89 | 14 | 6 and 9 added. In 67 the trouble is older than the lunch, in 69 it follows the meal. In 83 the fear is gone two pages before the end, in 87 the repair is the stall's and not his |
| Last page intact | None of these | 7, 8, 11, 13, 14, 16, 17, 22–24, 27, 36, 39, 46, 49–51, 53, 56, 59, 60, 65, 68, 88 | 24 | In 23 he declares a defeat, but not of the meal. In 59 a day is put right and no meal had been spoiled. 65 and 68 miss their aim without regret on the last page. In 88 a narrator corrects him and he does not notice |
| Eats alone | Nobody he knows, and nobody who joins him, shares the meal | all but 7, 13, 20–22, 32, 33, 36, 45, 54, 57, 58, 61, 68, 69, 72, 74, 75, 78, 84, 85, 89, 90 | 67 | 33 mixed. In 47 and 86 the dinner is shared, the lunch not. In 54 his lunch is not shown. In 65, 67, 70, 71, 73, 77, 79, 81, 83, 86 and 88 those who serve him talk with him and do not eat; in 87 a stranger sits down beside him without food |
| Family | A member appears, writes, speaks or is thought of | 1–3, 6, 7, 9, 10, 16, 18, 22, 29, 36, 40, 45, 56, 59, 63, 64, 66, 69, 70, 78, 80, 86–88 | 26 | 22 added; 38, where only the house is seen, removed. In 69 and 70 others speak of them, in 78 the reporting voice and he. In 87 and 88 he only thinks of them |
| HNL-FP-0005, overheard talk | Talk not addressed to him, heard that day, changes shop, dish, manner or pleasure | 1, 2, 9, 16, 30, 41, 44, 53, 55, 70, 76 | 11 | 24 doubtful, and 65, where an order called out beside him ends the soba. In 70 the talk comes after the meal and takes the charm from the voice he had enjoyed with it. 55 is weak: the talk alters his pleasure and nothing else. In 53 a quarrel delays the meal and, by his word, adds to it (V06 i0126 P4, V06 i0138 P3); mere noise would also have delayed it. 76 is weak: the story that decides his dish is told at the request of the two others and in his presence. 89 is left out, since the telephone call that he overhears feeds a fear begun by the signboard |
| Lunch of an earlier chapter recalled | He or the page refers to it | 15, 18, 65, 70, 78, 87 | 6 | 41 very possibly recalls 24. In 65 he and a printed note recall 43; in 70 only the note recalls 19. In 78 he recalls 72 three times (V09 i0091 P3, i0101 P4, i0102 P2). In 87 he recalls 68, with a printed note (V10 i0090 P4). 86 returns to the shop of 6 and 18 and names neither lunch |

Closed at chapter 90 are the frame of sixteen pages (exceptions only are noted), HNL-FP-0001, HNL-FP-0007, HNL-FP-0008, HNL-FP-0010 and the count of HNL-F-0003.

## Continuation of the cumulative tables

The volume adds its chapter numbers here, one line for each principle or pattern concerned, for V11 to V14 only; V15 has the same table inside its block. What the schemas call adding a chapter number to the register or to the pattern table is done in this table.

| Volume | Principle or pattern | Chapters added, with the value of each | Status or count after the volume |
|---|---|---|---|

## Channel and update rules

Every claim separates what the page shows, what a participant asserts and what the analyst infers. No record can certify how a dish tastes, whether it is good value or how it is made. A real establishment or product named on the page is recorded in its exact on-page form; it is not looked up, verified, compared with the real business, reviewed or recommended. A stated principle is that person's account; it becomes a demonstrated pattern only when checked conduct supports it, and exceptions stay attached. Patterns start only after recurrence; a familiar food-manga device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether memory of the parent work, an adaptation or outside restaurant knowledge has shaped any meal, venue, principle or form claim, reread stated principles against conduct at their own horizons, and downgrade what the pages do not support.

The rows HNL-MA-001 to HNL-MA-006 are carried forward in the wording of the ledger for V06 to V10, HNL-MA-002 with a new state.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| HNL-MA-001 | No pages, panels, lettering or menu text inspected | V01–V10 INSPECTED; V11–V15 NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| HNL-MA-002 | Episodic format, lunch premise and stated code unverified | CONFIRMED FOR V01 TO V10 as to format and premise; in ch. 54 the lunch told is not Hiroshi's. Whether the stated rules guide him is watched under HNL-C0001 and answered by the code-of-conduct study after V15 | First-volume review confirms, narrows or retires the meal, venue, principle and price/time schemas |
| HNL-MA-003 | Image-count change at volume 07 unexplained | CLASSIFIED FOR V07 TO V10: six colour pages of a cover gallery in each, no story; larger page raster in the same proportions (HNL-SRC-04) | Classify before any volume 07 form record rests on it |
| HNL-MA-004 | Layout, facing pages and colour of the digital edition unverified | VERIFIED FOR V01 TO V10 | Verify before any spread, page-turn or colour claim |
| HNL-MA-005 | Real-world venues, products and dishes not verified externally | SOURCE_SCOPE_LIMIT | Page evidence only; no outside lookup, review or recommendation |
| HNL-MA-006 | Parent work and adaptations not admitted | SOURCE_SCOPE_LIMIT | No external fact or event claim; any expansion separately governed |

## History

| History ID | Date | Operation | Result |
|---|---|---|---|
| HNL-MH-023 | 2026-12-29 | Opened at the semantic checkpoint after V10 | Schemas and state in force entered from the checkpoint; no record of V11 |

## Volume blocks

The block of each volume, headed `## VNN records`, is inserted below when the volume is entered, in the order of the volumes and with its witness stated once.
