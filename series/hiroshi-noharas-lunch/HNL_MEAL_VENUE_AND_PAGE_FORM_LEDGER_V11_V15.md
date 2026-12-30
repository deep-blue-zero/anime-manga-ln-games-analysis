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
| Meal and comparison records | 126 | One per chapter; 1 to 45 in the first ledger, 46 to 90 in the second, 91 to 126 here |
| Stated-principle records | 72 | 42 GENERAL, 23 KIND, 7 for one meal only |
| Venue records | 30 | As named or shown; no real-world verification by rule |
| Form records | 40 | This digital edition only |
| Patterns | 10 with a number | Five patterns are continued in the table below |
| Volumes entered | 4 of 5 | V11 to V15 |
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
| V11 | HNL-SP-0001 | Wallet weighed: 91, where one coin leaves no choice; 99; 93, weak. Condition weighed: 92 | CONTESTED, unchanged |
| V11 | HNL-SP-0003 | 97, finished against heat and spice. No difficulty: 91, 94, 99. 96: ramen soup is last seen in the bowl, and whether he goes on is not shown | SUPPORTED where finishing is hard; no decision to leave food is shown in ninety-nine chapters |
| V11 | HNL-SP-0022, with HNL-SP-0039 and HNL-SP-0053 | For: 97. Against: 93 | SUPPORTED as a taste |
| V11 | HNL-SP-0025 | For: 94; 95, weak | CONTESTED, unchanged |
| V11 | HNL-SP-0035 | Against: 92, weak | SUPPORTED, MODERATE |
| V11 | HNL-SP-0041 | For: 92; 95, in vain | CONTESTED, unchanged |
| V11 | HNL-SP-0046 | 94, met with words that he writes for somebody else, missed in his own answer | SUPPORTED where another person speaks (45, 94), missed in his own mouth (37, 94) |
| V11 | HNL-SP-0056, with HNL-SP-0030, HNL-SP-0038 and HNL-SP-0043 | Against: 95, weak, since he teaches a technique | CONTESTED, unchanged |
| V11 | HNL-SP-0060 | For: 99, said; 91, weak | SUPPORTED for his own dishes (80, 86, 91, 99), LOW |
| V11 | HNL-SP-0061 | For: 92, weak | OPEN |
| V11 | HNL-SP-0063, HNL-SP-0064, HNL-SP-0065 | new; first occasions 91, 91 and 98 | OPEN |
| V11 | HNL-FP-0003, last page spoils for him | 91, 98 and 99, plain; 92, 93, 94, 95 and 96, weak | 52 |
| V11 | The same, for another person or for the reader only | none | 8 |
| V11 | Last page restores | none | 14 |
| V11 | Last page intact | 97, doubtful: he is embarrassed by an errand, and the lunch is untouched | 25 |
| V11 | Eats alone | 91, 92, 93, 94, 96, 97, 98, 99. In 92 the evening is shared and the lunch not; in 99 the treat of the next day is not shown; in 93 the master talks with him and does not eat | 75; 95 is shared |
| V11 | Family | 96, 97, 98, 99. In 98 he only thinks of them, in 99 Misae is present through the box | 30 |
| V11 | HNL-FP-0005, overheard talk | 97, an order at the next table; 98, a gift noticed by strangers; 91, weak, a whisper that ends the pleasure of being admired. 92 is left out: the talk concerns no meal of his | 14 |
| V11 | Lunch of an earlier chapter recalled | 93, with a printed note to 43 and 65 (i0039) | 7 |
| V12 | HNL-SP-0001 | Wallet weighed: 102. Not weighed: 107 | CONTESTED, unchanged |
| V12 | HNL-SP-0003 | Finishing is hard: 102, weak, plates emptied near fullness, the end of the last order not drawn; 103, weak, he urges himself on and stops when he is full, at a spread meant for all. No difficulty: 100, 101, 105, 107 | SUPPORTED where finishing is hard; no decision to leave what was served to him is shown in one hundred and eight chapters |
| V12 | HNL-SP-0010 | 108, in words only, weak | SUPPORTED by conduct in the earlier chapters |
| V12 | HNL-SP-0012 | For: 107 | SUPPORTED for the customs of a shop (7, 24, 107), LOW |
| V12 | HNL-SP-0022, with HNL-SP-0039 and HNL-SP-0053 | For: 102; 104; 100, weak. Against: 107, at first | SUPPORTED as a taste |
| V12 | HNL-SP-0024 | For: 103; 105, weak, the caller not identified | SUPPORTED |
| V12 | HNL-SP-0025 | For: 108; 100, weak. Against: 107, weak | CONTESTED, unchanged |
| V12 | HNL-SP-0028 | Against: 104, weak, he is not drawn adding any | SUPPORTED on one occasion (35), against on one (104, weak) |
| V12 | HNL-SP-0032, with HNL-SP-0059 | For: 100, weak, oolong tea | as before |
| V12 | HNL-SP-0041 | For: 100, in part; 108, in vain. Against: 103, dropped at table; 105, where work serves the lunch | CONTESTED, unchanged |
| V12 | HNL-SP-0047 | For: 101, for the taste and not for his health; its first later occasion | OPEN |
| V12 | HNL-SP-0049 | For: 100. Against: 102, weak | OPEN |
| V12 | HNL-SP-0063 | For: 104, 105, 108; 100, weak. Against: 107, for the extras; 106, weak | CONTESTED: he reads what is on offer in most cases and misses a price in 107 |
| V12 | HNL-SP-0066, HNL-SP-0067 | new; first occasions 101 and 105 | OPEN |
| V12 | HNL-FP-0003, last page spoils for him | 101 and 107, plain; 100 and 105, weak | 56 |
| V12 | The same, for another person or for the reader only | none | 8 |
| V12 | Last page restores | 102, 103. In 103 the repair is a second meal and not the hosts' answer | 16 |
| V12 | Last page intact | 104, 106, 108. 106 is doubtful, as 97 was: the car cannot be found, and the lunch is untouched. In 104 the second lunch is open. In 108 the plan, not the meal, comes to nothing | 28 |
| V12 | Eats alone | 100, 102, 103, 104, 105, 106, 108. In 103 he eats by himself among the household and its guests, and the dinner is shared; in 105 students join him after the meal | 82; 101 and 107 are shared |
| V12 | Family | 103; 105, spoken of; 106, through a present; 108 | 34 |
| V12 | HNL-FP-0005, overheard talk | none | 14 |
| V12 | Lunch of an earlier chapter recalled | 101, with a printed note to 65 (i0033 P1). The tile soba and the wheat gluten of the same chapter recall 87 and 85 without a note (i0034 P1–P2) | 8 |
| V13 | HNL-SP-0001 | Condition weighed: 109. Wallet weighed: 116, lifted by a ticket. Weighed and overruled: 113, by courtesy; 115, by a look | CONTESTED, unchanged |
| V13 | HNL-SP-0003 | Finishing is hard: 113, 115, 116, 117, finished; 109, finished except for the broth, which ramen has excused since 3. No difficulty: 111. Not shown: 110, 112, 114 | SUPPORTED where finishing is hard; no decision to leave what was served to him is shown in one hundred and seventeen chapters |
| V13 | HNL-SP-0012 | For: 109, the manners of the regulars; 114, rising for others, and the word *teko* | SUPPORTED for the customs of a shop (7, 24, 107, 109, 114), LOW to MODERATE |
| V13 | HNL-SP-0022, with HNL-SP-0039 and HNL-SP-0053 | For: 114; 117; 109 and 111, weak | SUPPORTED as a taste |
| V13 | HNL-SP-0024 | For: 115, weak, since the invitation also pleases him | SUPPORTED |
| V13 | HNL-SP-0025 | For: 112, weak, since the driver names the dish | CONTESTED, unchanged |
| V13 | HNL-SP-0041 | For: 115, weak, on the partner's initiative; it slips his mind and is settled before the meal | CONTESTED, unchanged |
| V13 | HNL-SP-0049 | For: 114, weak. Against: 110, weak, he orders more while he waits | OPEN |
| V13 | HNL-SP-0061 | For: 111, said at once | OPEN: against in 75 and 80, for in 85 and 92, weak, and in 111 |
| V13 | HNL-SP-0063 | For: 110, 112, 117; 115, in form and without effect; 116, in part, the amount overlooked. Against: 113, the shop accepted before the price is known; 114, weak | CONTESTED, unchanged |
| V13 | HNL-SP-0068 | new; first occasion 110 | OPEN |
| V13 | HNL-FP-0003, last page spoils for him | 110, plain; 115, weak, the meal finished with pain and the business done | 58 |
| V13 | The same, for another person or for the reader only | none. In 111 Misae's plan is spoiled and repaired on the same page; in 116 Haruka has a visit to dodge, and no meal is concerned | 8 |
| V13 | Last page restores | 109, 111, 117. In 117 weak: what is repaired is his ease and not the food | 19 |
| V13 | Last page intact | 112, 113, 114, 116. In 112 an effort remains; in 113 price and fullness threaten the lunch, and treat and sweet lift both | 32 |
| V13 | Eats alone | 109, 110, 111, 113, 114, 116, 117. In 113 the host comes and goes and does not eat | 89; 112 and 115 are shared |
| V13 | Family | 111, as voices; 112, spoken of; 116, in thought | 37 |
| V13 | HNL-FP-0005, overheard talk | none. In 109 he learns the custom by watching, in 112 the telephone call changes no meal | 14 |
| V13 | Lunch of an earlier chapter recalled | 111, the somen of 80, without a note (i0053 P5; V09 i0138 P4–P6); 113, the lunch of 61, with a printed note (i0073 P3) | 10 |
| V14 | HNL-SP-0001 | Wallet weighed: 119; 125; 122, weak, the fear of a dear place is lifted before he decides | CONTESTED, unchanged |
| V14 | HNL-SP-0003 | No difficulty: 121, 125. Not shown: 118, 119, 120, 122, 123, 124 but for the first dish, 126 | SUPPORTED where finishing is hard; no decision to leave what was served to him is shown in one hundred and twenty-six chapters |
| V14 | HNL-SP-0012 | For: 121, 124, both weak, since he is instructed | SUPPORTED for the customs of a shop (7, 24, 107, 109, 114), LOW to MODERATE |
| V14 | HNL-SP-0022, with HNL-SP-0039 and HNL-SP-0053 | For: 119, 121, 122, 123; 118, weak | SUPPORTED as a taste |
| V14 | HNL-SP-0024 | For: 118, 121 | SUPPORTED |
| V14 | HNL-SP-0025 | For: 123; 125, weak, since the price decides as well | CONTESTED, unchanged |
| V14 | HNL-SP-0032, with HNL-SP-0059 | For: 124, weak, ginger ale at a training | as before |
| V14 | HNL-SP-0035 | For: 124, weak, prompted by the instructor and himself concerned | SUPPORTED, MODERATE |
| V14 | HNL-SP-0041 | For: 123, with gain after the lunch; 124, weak, by order. Against at table and for afterwards: 120 | CONTESTED, unchanged |
| V14 | HNL-SP-0061 | For: 123. Against: 119 and 121, both weak | OPEN |
| V14 | HNL-SP-0063 | For: 119, 122; 123, weak. Against and then for: 125, the boards at the door passed over, the card read | CONTESTED, unchanged |
| V14 | HNL-SP-0069, HNL-SP-0070, HNL-SP-0071, HNL-SP-0072 | new; first occasions 120, 121, 122 and 123. HNL-SP-0069 against: 123 | OPEN |
| V14 | HNL-FP-0003, last page spoils for him | 118 and 119, both weak: a wish given up, a scolding that leaves the lunch untouched | 60 |
| V14 | The same, for another person or for the reader only | 121, weak: his invitation embarrasses Lee, and he does not notice | 9 |
| V14 | Last page restores | 123, 124 | 21 |
| V14 | Last page intact | 120, 122, 125, 126. In 122 a drink is declined and a thought taken back; in 126 a loan stands against the thought of retirement | 36 |
| V14 | Eats alone | 119, 123, 125. In 125 the manager and Haruka talk with him and do not eat | 92; 118, 120, 121, 122, 124 and 126 are shared |
| V14 | Family | 121, spoken of; 123, in thought | 39 |
| V14 | HNL-FP-0005, overheard talk | 123: the talk of women of the office decides shop and dish | 15 |
| V14 | Lunch of an earlier chapter recalled | 119, with a printed note to 21 (i0023 P5); 123, with one to 44 (i0093 P2); 124, with one to 118 (i0108 P2). 122 is left out: the steak that he recalls was Takagiri's (i0074 P6) | 13 |

## Channel and update rules

Every claim separates what the page shows, what a participant asserts and what the analyst infers. No record can certify how a dish tastes, whether it is good value or how it is made. A real establishment or product named on the page is recorded in its exact on-page form; it is not looked up, verified, compared with the real business, reviewed or recommended. A stated principle is that person's account; it becomes a demonstrated pattern only when checked conduct supports it, and exceptions stay attached. Patterns start only after recurrence; a familiar food-manga device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether memory of the parent work, an adaptation or outside restaurant knowledge has shaped any meal, venue, principle or form claim, reread stated principles against conduct at their own horizons, and downgrade what the pages do not support.

The rows HNL-MA-001 to HNL-MA-006 are carried forward in the wording of the ledger for V06 to V10, HNL-MA-002 with a new state.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| HNL-MA-001 | No pages, panels, lettering or menu text inspected | V01–V14 INSPECTED; V15 NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| HNL-MA-002 | Episodic format, lunch premise and stated code unverified | CONFIRMED FOR V01 TO V14 as to format and premise; in ch. 54 the lunch told is not Hiroshi's. Whether the stated rules guide him is watched under HNL-C0001 and answered by the code-of-conduct study after V15 | First-volume review confirms, narrows or retires the meal, venue, principle and price/time schemas |
| HNL-MA-003 | Image-count change at volume 07 unexplained | CLASSIFIED FOR V07 TO V14: six colour pages of a cover gallery in each, no story; larger page raster in the same proportions (HNL-SRC-04) | Classify before any volume 07 form record rests on it |
| HNL-MA-004 | Layout, facing pages and colour of the digital edition unverified | VERIFIED FOR V01 TO V14 | Verify before any spread, page-turn or colour claim |
| HNL-MA-005 | Real-world venues, products and dishes not verified externally | SOURCE_SCOPE_LIMIT | Page evidence only; no outside lookup, review or recommendation |
| HNL-MA-006 | Parent work and adaptations not admitted | SOURCE_SCOPE_LIMIT | No external fact or event claim; any expansion separately governed |

## History

| History ID | Date | Operation | Result |
|---|---|---|---|
| HNL-MH-023 | 2026-12-29 | Opened at the semantic checkpoint after V10 | Schemas and state in force entered from the checkpoint; no record of V11 |
| HNL-MH-024 | 2026-12-29 | V11 entered | Nine meals, nine comparison rows, three principles, two venues, one form and nineteen lines in the continuation table, in the [V11 checkpoint](checkpoints/HNL_V11_CHECKPOINT.md) |
| HNL-MH-025 | 2026-12-29 | V12 entered | Nine meals, nine comparison rows, two principles, no venue, no form and 22 lines in the continuation table, in the [V12 checkpoint](checkpoints/HNL_V12_CHECKPOINT.md). After the closure review three rows of occasions gained a chapter, and five entries were corrected (`V12/C-73`, `V12/C-74`, `V12/C-80`, `V12/C-83`, `V12/C-85`) |
| HNL-MH-026 | 2026-12-29 | V13 entered | Nine meals, nine comparison rows, one principle, one venue, no form and 19 lines in the continuation table, in the [V13 checkpoint](checkpoints/HNL_V13_CHECKPOINT.md). After the closure review one comparison row was corrected (`V13/C-70`) |
| HNL-MH-027 | 2026-12-30 | V14 entered | Nine meals, nine comparison rows, four principles, one venue, no form and 20 lines in the continuation table, in the [V14 checkpoint](checkpoints/HNL_V14_CHECKPOINT.md). After the closure review one comparison row and the paragraph on statements without a row were corrected (`V14/C-75`, `V14/C-81`) |

## Volume blocks

The block of each volume, headed `## VNN records`, is inserted below when the volume is entered, in the order of the volumes and with its witness stated once.

## V11 records

Witness for every bare locator: HNL-JP-V11-W01. Japanese forms are EXACT_VERIFIED unless a row says otherwise; principles and assertions in English are PARAPHRASE. Venues are recorded as drawn. The arguments are in the [V11 deep reading](readings/HNL_V11_DEEP_READING.md), the dispositions in the [V11 checkpoint](checkpoints/HNL_V11_CHECKPOINT.md).

### V11 meals

| Meal | Chapter; images | Venue, dishes and prices as printed | Shops and dishes rejected | Eating sequence | Open after the chapter | Links; reading |
|---|---|---|---|---|---|---|
| HNL-M-0091 | 91; i0005–i0020 | curtain 御食事処 ("Eating house"), no name; ハムカツ定食 (ham-cutlet set), 500 yen with tax, free refills of rice | fried chicken, croquette and ginger-pork sets, all 500 yen (i0006 P1). Pork-cutlet set, today 500 instead of 700 yen, seen too late (i0020 P4) | Four cutlets: plain; with cabbage and Worcester sauce; on rice; cut up with pickle under hot tea (i0011 P6–i0018). Dishes empty (i0019 P5) | why there is only one coin | HNL-SP-0063, HNL-SP-0064; [ch. 91](readings/HNL_V11_DEEP_READING.md#ch91-第91話-ハムカツ定食の流儀-i0005i0020) |
| HNL-M-0092 | 92; i0021–i0036 | convenience store; 和風きのこスパゲティ (Japanese-style mushroom spaghetti) in a tray, 258 yen, 278.64 with tax; フランクフルト (frankfurter), 158 yen, 170.64 with tax; eaten in the break room | the boxed kind, 426 yen, taken by a woman; fried chicken, pork-bone ramen, cutlet curry (i0023 P3–i0024 P5) | Spaghetti, mushrooms and bacon one by one, sausage plain, then ketchup and mustard on the spaghetti and chilli on the sausage (i0032 P2–i0034 P5). The end is not drawn | whether Kawaguchi hears the truth in time | HNL-K-0070, HNL-K-0071; [ch. 92](readings/HNL_V11_DEEP_READING.md#ch92-第92話-和風きのこスパゲティの流儀-i0021i0036) |
| HNL-M-0093 | 93; i0039–i0054 | 沖縄ハイサイ食堂 ("Okinawa Haisai Eating House"), on this day with ハイサイ 沖なわ DINING on its board; タコライス (taco rice) with tortilla chips and red sauce, no price | two lunches of the new menu, 1,800 and 2,000 yen (i0040 P4–i0041 P3); Okinawa soba, sold out (i0045 P2) | Rice with meat, with vegetables and cheese, with the red sauce; the chips with sauce, then broken over the rice (i0046 P2–i0049 P2). End stated (i0050 P1) | whether he gets his soba; what the second quarrel is about | HNL-E-0112, HNL-E-0113, HNL-V-0027; [ch. 93](readings/HNL_V11_DEEP_READING.md#ch93-第93話-タコライスの流儀-i0039i0054) |
| HNL-M-0094 | 94; i0055–i0070 | 中華料理 舐舐 (Chinese restaurant Shīshī); レバニラ炒め定食 (stir-fried liver and garlic chives set), 670 yen | none | Liver, vegetables, rice, pickle, soup (i0061 P3–i0062 P9). Plate empty (i0063 P2) | what became of Kitakaze's report | HNL-SP-0025, HNL-SP-0046; [ch. 94](readings/HNL_V11_DEEP_READING.md#ch94-第94話-レバニラ炒め定食の流儀-i0055i0070) |
| HNL-M-0095 | 95; i0073–i0088 | monjayaki shop on もんじゃストリート ("Monja Street"), Tsukishima; 明太子もちチーズ (cod roe, rice cake and cheese), two portions in one; no price | none; seafood and cream is recommended beside it (i0076 P3) | Hiroshi grills both portions, teaches how to press and pull; stock, roe, rice cake, scorched cheese (i0078 P5–i0085 P1). The rest becomes a map and is last seen so (i0087 P4) | the site; what follows from the rebuke | HNL-E-0110, HNL-K-0073, HNL-SP-0041; [ch. 95](readings/HNL_V11_DEEP_READING.md#ch95-第95話-もんじゃ焼きの流儀-i0073i0088) |
| HNL-M-0096 | 96; i0089–i0104 | three stalls of 全国ご当地B級グルメ・フェス ("Nationwide Local B-class Gourmet Fest"), Odaiba; 熊本ラーメン (Kumamoto ramen), いぶりがっこ (smoked pickles), 深谷ねぎのいかだ焼き (grilled leeks); no price | the stalls of places without a tie (i0090–i0091 P4) | Soup, noodles, toppings; then pickles and leeks alone, then both in the ramen as 野原家三都市ラーメン ("Nohara Family Three-City Ramen", i0096 P3–i0101 P4). Soup left at the last view | how he finds the two fathers | HNL-E-0107, HNL-E-0109; [ch. 96](readings/HNL_V11_DEEP_READING.md#ch96-第96話-熊本ラーメンの流儀-i0089i0104) |
| HNL-M-0097 | 97; i0107–i0122 | 韓国料理 アンヨハ ジョーズ (Korean restaurant), Shin-Ōkubo; ラッポッキ (rabokki, rice cakes with ramen in hot sauce), price not shown | bibimbap, 800 yen, and sundubu, as known (i0109 P3) | Noodles, rice cake, carrot, leek, egg, fish cake, on with sweat (i0117 P2–i0120 P1). Bowl empty (i0120 P2) | whether he buys the spoon; what Haruka will think next | HNL-C0017, HNL-E-0111, HNL-K-0074; [ch. 97](readings/HNL_V11_DEEP_READING.md#ch97-第97話-ラッポッキの流儀-i0107i0122) |
| HNL-M-0098 | 98; i0123–i0138 | bento counter in Tokyo Station; 昭和弁当 ("Shōwa bento") with a toy, price not shown; eaten on a bench in the station square | nori bento, 1,100 yen; chicken rice, steak, persimmon-leaf sushi (i0124 P2–i0125 P3) | Omelette rice, hamburger, fried prawn, spaghetti, wieners, then the toy (i0131–i0134). The end is not drawn | none of the lunch; the client's firm leaves | HNL-E-0108, HNL-SP-0065; [ch. 98](readings/HNL_V11_DEEP_READING.md#ch98-第98話-昭和弁当の流儀-i0123i0138) |
| HNL-M-0099 | 99; i0139–i0154 | Misae's lunch in a container, rice below and dishes above; then a bowl of his own from a convenience store: 牛肉コロッケ (beef croquette), 唐揚げ棒 (fried chicken), アメリカンドッグ (corn dog), 411 yen in all | Japanese-style hamburger steak and chicken stew, 707 yen with tax (i0144 P3–i0145 P2) | First lunch: meat, rice (i0140 P3–i0141 P3). Bowl: croquette, chicken, corn dog, sauce on rice, the batter on the stick (i0149 P5–i0152 P6). Container empty (i0152 P2) | why the lunches shrink and end | HNL-K-0075, HNL-K-0076, HNL-V-0028; [ch. 99](readings/HNL_V11_DEEP_READING.md#ch99-第99話-ホットスナック丼の流儀-i0139i0154) |

### V11 chapter comparison

Coded by the [fields above](#record-schemas).

| Meal; ch. | First cause | Shop; dish | Price and time | Aim | Company; family | People in his thoughts | What he says to another | Finish | Credit | Close |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-M-0091; 91 | OWN_STATE: one coin and the wish to eat his fill (i0005 P2–P3) | STATED_GROUND: price and free rice (i0006 P1–P2); STATED_GROUND: the look of the shop (i0006 P6) | 500 yen: LIMIT and GROUND. Time NOT_SHOWN | To eat his fill with pleasure (i0005 P3): MET (i0020 P1), MEAL. A B-grade taste (i0006 P6): MET, MEAL | Alone, opposite two strangers. ABSENT | BELIEF: the two admire him (i0019 P2), learned at once (P3–P4). DUTY: none | TOLD: no, two strangers never addressed. NORM: none | EMPTY_DRAWN, STATED (i0019 P5) | NONE | SPOILED_FOR_HIM, plain: a dearer dish for the same coin (i0020 P4–P5) |
| HNL-M-0092; 92 | OWN_STATE: tired of light lunches (i0022 P4–P6) | CIRCUMSTANCE: haste (i0021 P2–P3); DISPLAY (i0023 P3), kept against the hearty dishes (i0024 P5) | 278.64 and 170.64 yen: NO_EFFECT on the choice, part of his satisfaction (i0034 P6). Deadline: LIMIT | A hearty meal to drive himself on (i0022 P5): MET (i0034 P6), MEAL and BUSINESS | Alone; drinks in the evening with Kawaguchi, whom he invites (i0035 P1). ABSENT | BELIEF: the pair have an affair (i0030 P3), learned at i0036 P3–P5. DUTY: none | TOLD: no, to the pair; to Kawaguchi intended (i0036 P6). NORM: none | NOT_SHOWN | NONE | SPOILED_FOR_HIM, weak: his false story spreads (i0036 P5–P6) |
| HNL-M-0093; 93 | OWN_STATE: a wish for Okinawa soba (i0039 P2) | OTHER_PERSON: the master offers to cook (i0042 P5–P6); OTHER_PERSON: left to him (i0043 P3–P4), the soba being sold out | 1,800 and 2,000 yen: GROUND against the shop, beside its change, which is the reason that he words (i0041 P3). Price of the meal NOT_SHOWN. Late lunch: NO_EFFECT | Okinawa soba (i0039 P2): MISSED, MEAL; the substitute pleases him | Alone at the counter. ABSENT | BELIEF: the master is against the new dishes (i0052 P6), learned at once. DUTY: none | TOLD: spoken to him, not owned as a mistake (P7). NORM: none; a proposal for this shop (i0053 P6) | STATED (i0050 P1) | RECEIVED, unasked (i0050 P1) | SPOILED_FOR_HIM, weak: whether he gets the soba is open; father and son quarrel again (i0054 P5) |
| HNL-M-0094; 94 | OWN_STATE: a shop remembered after business (i0056 P3–P4) | STATED_GROUND: remembered, near, old-fashioned (i0056 P4–P6); STATED_GROUND: the most popular dish (i0059 P1) | 670 yen: NO_EFFECT, approved later (i0063 P5). 1 p.m.: NO_EFFECT | NONE_NAMED | Alone. ABSENT | NONE | NO_CASE. NORM: none | EMPTY_DRAWN, STATED (i0063 P2) | RECEIVED, after a question and before a camera, not by the shop (i0070 P1) | SPOILED_FOR_HIM, weak: his words fail and are not broadcast (i0070 P1–P3) |
| HNL-M-0095; 95 | OTHER: the place and what it is known for (i0074 P3–P4) | UNSTATED (i0075 P5); OTHER_PERSON: Kawaguchi, from television (i0076 P1), with a label on the menu | NOT_SHOWN | NONE_NAMED | With Kawaguchi, whom Hiroshi invites. ABSENT | BELIEF: the new words are a challenge (i0086 P6), partly wrong, NEVER_LEARNED. DUTY: none | TOLD: NO_CASE. NORM: i0082 P5, to Kawaguchi | NOT_SHOWN | He is the cook and is praised (i0083 P9); to the waitress thanks for advice (i0078 P2) | SPOILED_FOR_HIM, weak: the document of the lunch is empty (i0088 P4) |
| HNL-M-0096; 96 | DISPLAY: the banner of the fest (i0089 P3–i0090 P2) | DISPLAY; STATED_GROUND: a tie through Misae and a bowl once not savoured (i0091 P5–i0092 P2) | NOT_SHOWN | To savour it properly (i0092 P2): MET, MEAL. To enjoy the fest to the full (i0092 P4): MET, MEAL | Alone; three stallkeepers come to his table. FAMILY, by telephone and in thought | NONE | NO_CASE. NORM: none | NOT_SHOWN; soup left at the last view | NONE after eating; the products praised beforehand (i0094 P2, P6) | SPOILED_FOR_HIM, weak: his praise of family (i0104 P5–P6) |
| HNL-M-0097; 97 | OTHER: the quarter and its food (i0107 P2–P3) | UNSTATED; OTHER_PERSON: an order overheard at the next table (i0110 P3–i0111 P1), with novelty as his ground (i0110 P5) | Price NOT_SHOWN. Noon: NO_EFFECT | A new dish (i0109 P3): MET (i0119 P8), MEAL | Alone. FAMILY, in talk and by message | BELIEF: weak, the neighbour left some (i0120 P3), learned at once. DUTY: a report, noted before the first bite (i0116 P1–P3) | TOLD: NO_CASE, a stranger. NORM: none | EMPTY_DRAWN, STATED (i0120 P2), PRESSED by heat and spice | NONE | INTACT, doubtful: an embarrassing errand follows (i0122 P5) |
| HNL-M-0098; 98 | OCCASION: noon in the station (i0123 P2–P3) | DISPLAY and fine weather (i0124 P2–P4); DISPLAY (i0125 P5–i0126 P5), hastened by the talk of three women (i0127) | Price NOT_SHOWN. Noon: NO_EFFECT | A station lunch under the blue sky (i0124 P3–P4): MET, MEAL | Alone. FAMILY, in thought and memory (i0131 P4, i0133 P6, i0137 P1) | NONE; a surprise about two women in costume is a question (i0135 P4–P5) | NO_CASE. NORM: none aloud | NOT_SHOWN | THOUGHT_ONLY, for the idea of the box (i0126 P5) | SPOILED_FOR_HIM, plain: the project and his resolve (i0138 P3–P6) |
| HNL-M-0099; 99 | OTHER: a box with nothing but rice (i0143 P1–P3) | UNSTATED; STATED_GROUND: cheap, filling and tasty (i0145 P3) | 707 yen: DECLINED. 411 yen: GROUND. Time NO_EFFECT | Something with calories (i0143 P3), cheap, filling, tasty (i0145 P3): MET, MEAL | Alone at his desk; the next day he takes Kawaguchi out. FAMILY, through the box | NONE shown wrong. DUTY: none | NO_CASE; the purpose of the treat is not printed. NORM: none volunteered (i0153 P6) | EMPTY_DRAWN, STATED (i0152 P2) | THOUGHT_ONLY, to Misae (i0141 P5) | SPOILED_FOR_HIM, plain: a banana, and the end of the lunches (i0154 P4–P6) |

### V11 stated principles

Left to the meal rows and the reading are the conclusions from a place to its food (i0074 P4, i0107 P3), which concern one visit; the remark that the eye goes to what one has a tie with (i0091 P4), which describes and does not bind; the praise of packed lunches (i0141 P4); the need of a working man for calories (i0143 P3), said while he is already on his way; and the director's demand that a report say how food tastes (i0065 P2), which is not Hiroshi's and is met under HNL-SP-0046.

| Principle | As stated; layer | Reach | Commits him to | Conduct on its own occasion | Later occasions | Stance; status | Claims |
|---|---|---|---|---|---|---|---|
| HNL-SP-0063 | Checking the menu thoroughly is an absolute condition of the way of lunch (i0020 P5); a box, voice unresolved | GENERAL: any lunch | reading what is on offer before he orders | none; it follows the oversight | none | SINCERE, in mock solemnity; OPEN | HNL-Q0011 |
| HNL-SP-0064 | Even with rice and one cutlet left, to enjoy it from there on is the Nohara style (i0016 P1); thought or speech alone | GENERAL: the last part of any meal | making something of what is left | FOLLOWED (i0016 P6–i0018), by a plan older than the sentence | none in V11 | SINCERE; OPEN | HNL-C0001 |
| HNL-SP-0065 | His generation must hold out so that the next can live without worry, and look forward, not back (i0136 P4, i0137 P1–P2); thought | GENERAL: conduct at work and before the young | acting so in his own work | FOLLOWED in the aim he gives a client (i0138 P1–P2) | none | SINCERE; OPEN | HNL-Q0004 |

#### Occasions of principles in V11

| Principle | Chapter and locator | What the situation asked | What he did | What the opposite would have been | Said or not |
|---|---|---|---|---|---|
| HNL-SP-0001 | 91, i0005 P2–i0006 P2; 93, i0040 P6–i0043 P4; 99, i0145 P1–i0147 P1 | one coin; dear dishes; a sum of 707 yen | takes the shop that the coin allows; gives the shop up, for its look as well; puts both back and pays 411 | borrowing or going without; ordering; buying | the sums are said, the rule is not; APPLIED_UNSTATED, in 93 weak |
| HNL-SP-0001 | 92, i0022 P4–P6 | days of light lunches and a hard afternoon | wants something hearty | another light lunch | the condition is said; APPLIED_UNSTATED |
| HNL-SP-0003 | 97, i0118 P4–i0120 P2 | a dish that makes him pant and sweat | eats it up and is proud of it | leaving some, as he supposes that his neighbour did | the result is said; APPLIED_UNSTATED |
| HNL-SP-0022 | 93, i0040 P5–i0041 P3; 97, i0109 P3–i0110 P5 | a menu of new dishes; known dishes beside an unknown one | gives the shop up; orders the unknown one | trying one; taking bibimbap | not said in 93, CONTRADICTED; the ground is thought in 97, APPLIED_UNSTATED |
| HNL-SP-0025 | 94, i0059 P1; 95, i0076 P3 | a dish that he takes for the most popular; a label that says so | orders it both times | another dish | in 94 the ground is thought; APPLIED_UNSTATED, in 95 weak, since Kawaguchi has chosen |
| HNL-SP-0035 | 92, i0027 P4–i0028 | two colleagues in a quarrel | goes down a floor and heats his meal there | asking, or waiting | not said; IGNORED, weak, since the quarrel looks private |
| HNL-SP-0041 | 92, i0022 P5; 95, i0085 P2–i0088 P3 | a deadline; a junior and a project | eats to drive himself on; draws the project on the plate | eating for pleasure only; leaving work aside | the purpose is said in 92; APPLIED_UNSTATED, in 95 in vain |
| HNL-SP-0046 | 94, i0066–i0068, i0070 P1 | an announcer without words; a microphone before his own mouth | writes down texture, sauce and rice for her; says that it was delicious and had a nice taste | leaving her alone; his own exact words | not said; APPLIED_UNSTATED for her, CONTRADICTED by his own answer |
| HNL-SP-0056 | 95, i0082 P5–i0083 P3 | a junior who scoops where he would press | corrects him | letting him scoop | not said; CONTRADICTED, weak: a technique, and Kawaguchi enjoys it |
| HNL-SP-0060 | 91, i0016–i0017; 99, i0148–i0149 P2 | a last cutlet; fried food in paper | makes a new dish of it; slices and arranges, 「ちょっとひと手間かけたから」 ("as I took a little extra trouble") | eating it as it is | not said in 91, weak; RESTATED in 99, in the word of 67, without reference to it |
| HNL-SP-0061 | 92, i0036 P6 | a false story told the evening before | runs to correct it at once | waiting | not said; APPLIED_UNSTATED, weak: whether he comes in time is not shown |

HNL-SP-0062 has no occasion that can be judged in 98: whether he had asked about the client beforehand is not said, and the withdrawal was decided a week earlier.

### V11 page and sequence form

| Form | Images | Literal description and feature | Proposed effect; label and confidence | Rival account | Related IDs; reading |
|---|---|---|---|---|---|
| HNL-F-0040 | 91: i0008 P2, i0020 P4. 98: i0126 P1, i0127 P3. 93, narrower: i0051 P5, i0053 P3 | What a later page will turn on is drawn beforehand in the same picture as Hiroshi and passes without remark: a sheet beside his face, a label on the box in his hands, a listener behind the door. OBSERVATION HIGH | The attentive reader is ahead of him, and what he could have noticed is kept apart from what he could not. INFERENCE MODERATE | ordinary set-up and pay-off, which any joke with a delayed point needs; it does not explain why the sheet is legible only in part | HNL-F-0038, HNL-M-0091, HNL-M-0098; [section 13](readings/HNL_V11_DEEP_READING.md#13-shown-before-he-notices) |

HNL-F-0036, a last page that repeats an earlier picture in changed company, is not met; in 99 the box returns in the same view with other contents (i0142, i0143 P2, i0154 P4), which is near and not the form. HNL-F-0037, the served dish over about half a page without an eater, is kept in all nine chapters (i0010 P1, i0031 P4, i0044 P2, i0060 P4, i0077 P2, i0096 P1, i0117 P1, i0130 P1, i0140 P1). HNL-F-0038, a panel without people that hides a listener, is not met: in 93 the reader has seen the son at the door before the empty room is shown (i0051 P5, i0053 P2). HNL-F-0039, different events drawn alike, recurs in 92 (lightning behind his shock at the quarrel and at his own mistake, i0027 P6, i0036 P5), 93 (the opening door, i0041 P4, i0053 P3) and 97 (the same ground behind Haruka's alarm and his at the plate, i0111 P4, i0113 P1).

### V11 venues

| Venue | Name as shown | Type as page-presented | Reference status | Location markers | Recurrence | Meals |
|---|---|---|---|---|---|---|
| HNL-V-0027 | 沖縄ハイサイ食堂 ("Okinawa Haisai Eating House"); in the first part of ch. 93 ハイサイ 沖なわ DINING | Okinawan eating house kept by Yoshio, with his father, once the owner of HNL-V-0025, in the kitchen | PAGE_NAMED (V08 i0022 P2; i0040 P2, i0054 P5) | none recorded | 65, 93 twice; HNL-Q0016 | HNL-M-0065, HNL-M-0093 |
| HNL-V-0028 | コンビニエンス・ストア ("Convenience Store"), a sign without a company's name | convenience store near the office, with self-service snacks and a self-checkout | PAGE_DEPICTED_MARK (i0023 P1, i0144 P1) | within a short walk of Futaba Trading (i0026 P5–i0027 P1, i0147 P2–P3) | 92 and 99, the same front; he has bought at the case before (i0146 P1). One drawing HIGH, one shop MODERATE | HNL-M-0092, HNL-M-0099 |

## V12 records

Witness for every bare locator: HNL-JP-V12-W01. Japanese forms are EXACT_VERIFIED unless a row says otherwise; principles and assertions in English are PARAPHRASE. Venues are recorded as drawn. The arguments are in the [V12 deep reading](readings/HNL_V12_DEEP_READING.md), the dispositions in the [V12 checkpoint](checkpoints/HNL_V12_CHECKPOINT.md).

### V12 meals

| Meal | Chapter; images | Venue, dishes and prices as printed | Shops and dishes rejected | Eating sequence | Open after the chapter | Links; reading |
|---|---|---|---|---|---|---|
| HNL-M-0100 | 100; i0005–i0020 | カラオケBOXグレート ("Karaoke BOX Great"), room 107, 500 yen an hour (i0006 P1, P6); グレートはちみつトースト ("Great Honey Toast"), chocolate banana, french fries, oolong tea; no price of the food | pasta, snacks, noodles (i0014 P6) | A scored corner block in one bite, then toast and fries by turns (i0017–i0018). Plate empty (i0019 P1); the fries are not drawn finished | whether anybody at work hears of the lost project | HNL-SP-0041, HNL-E-0114, HNL-K-0077; [ch. 100](readings/HNL_V12_DEEP_READING.md#ch100-第100話-カラオケメシの流儀-i0005i0020) |
| HNL-M-0101 | 101; i0021–i0036 | canteen of Ｎ社 ("N Company"); 日替わり健康定食 ("healthy set meal of the day"), 680 yen, 489 kcal, 2.9 g of salt | noodles 520 yen, bowl 620, curry 620 (i0026 P1) | Tofu hamburger, brown rice, onion miso soup, side dishes (i0028 P3–i0029 P6). All vessels empty (i0030 P3). Later lunches only by caption (i0032 P1); elsewhere a heaped bowl without a name (i0036 P6) | whether the ban is lifted | HNL-C0003, HNL-K-0079, HNL-SP-0066; [ch. 101](readings/HNL_V12_DEEP_READING.md#ch101-第101話-社員食堂の流儀-i0021i0036) |
| HNL-M-0102 | 102; i0039–i0054 | リオ・デ・タベ〜ロ ("Rio de Tabēro"), named in speech (i0040 P6); churrasco, all he can eat, 3,600 yen, on that day 1,800 for forty minutes (i0041 P1) | grilled meat, steak, shabu-shabu (i0040 P1–P4). At table chicken and grilled cheese are declined | Salad; three slices each of picanha, alcatra and fraldinha; cheese bread, feijoada, sausage, grilled pineapple; as last order two slices of picanha (i0045–i0054 P3) | none | HNL-SP-0001, HNL-SP-0022; [ch. 102](readings/HNL_V12_DEEP_READING.md#ch102-第102話-ブラジル料理の流儀-i0039i0054) |
| HNL-M-0103 | 103; i0055–i0070 | flat of President 白金 (Shirogane): platter for rolling, with ōtoro, salmon roe, sea urchin, crab, black-haired beef; no price. At home sashimi in two trays marked 「特売品」 ("special offer"), figure illegible (i0070 P3) | none | Ōtoro with cucumber and egg, roe with sea urchin, beef, crab with avocado, then four kinds in one roll without rice (i0063 P6–i0067 P4). Full, stated (i0068 P1). In the evening one roll (i0070 P4) | what the parents make of the dance; the business | HNL-C0005, HNL-K-0080; [ch. 103](readings/HNL_V12_DEEP_READING.md#ch103-第103話-手巻き寿司の流儀-i0055i0070) |
| HNL-M-0104 | 104; i0073–i0088 | ロボット駅そば ("Robot station soba") on a platform, name of the station not shown; 紅しょうが天そば ("red-ginger tempura soba"), 540 yen | croquette 540 yen, chikuwa tempura 540, fried tofu 420 (i0076 P1) | Soba first, against his habit, then tempura and broth (i0083 P2–i0085 P4). The emptying is not drawn. On a second visit chikuwa tempura soba is wanted (i0087 P2), and the counter stays bare (i0088) | whether he gets the second bowl | HNL-SP-0063, HNL-Q0015; [ch. 104](readings/HNL_V12_DEEP_READING.md#ch104-第104話-ロボット駅そばの流儀-i0073i0088) |
| HNL-M-0105 | 105; i0089–i0104 | main cafeteria of a university without a name, stall 石焼き料理 ("Stone-bowl dishes"); 石焼きビーフシチュー定食 ("stone-bowl beef stew set"), 580 yen (i0096 P3) | Indian curry 550 yen, pizza 500, omelette rice, sushi 580, other stone-bowl dishes 500 to 550 (i0095–i0096 P2) | A large piece burns his mouth (i0099 P1–P4); then small pieces, blown on; vegetables, stew on rice, side dishes (i0099 P5–i0101 P6). Vessels empty (i0102 P1) | the pass, the ordering mistake, Miura's suspicion | HNL-SP-0067, HNL-K-0081; [ch. 105](readings/HNL_V12_DEEP_READING.md#ch105-第105話-学生食堂の流儀-i0089i0104) |
| HNL-M-0106 | 106; i0107–i0122 | アジフライ食堂 ("Fried Horse Mackerel Diner"), motorway service area; ジャンボアジフライ丼 ("jumbo fried horse mackerel bowl"), two pieces, 1,180 yen with tax; one piece 980 (i0111 P4) | fried noodles and octopus balls, ramen, soba, hamburgers, rice balls, cutlet bowl (i0108 P4, i0110 P2–P7). Melon bread bought for home (i0110 P1) | First fillet plain, with tartar sauce, soup, lemon, cabbage and rice; the second with sauce and mustard (i0118 P2–i0121 P1). The emptying is not drawn | what Haruka will believe next | HNL-E-0116, HNL-K-0082; [ch. 106](readings/HNL_V12_DEEP_READING.md#ch106-第106話-サービスエリアの流儀-i0107i0122) |
| HNL-M-0107 | 107; i0123–i0138 | ポンポン チアカフェ ("PonPon Cheer Cafe"), second floor; 情熱！熱血！アツ盛ハンバーグ定食 ("Passion! Hot blood! Piled-high hamburger set"), 780 yen; for Kawaguchi やればできるオムライス ("You-can-do-it omelette rice"), 750, both with a drink (i0130 P5–P6). Extras without a printed price; 12,000 yen in all (i0138 P2) | none; of the two dishes shown, the one marked as most popular goes to Kawaguchi (i0130 P5) | Hamburger without, then with the onion sauce (i0134). Plate empty (i0135 P1) | whether the sum is told at home | HNL-C0003, HNL-E-0117, HNL-K-0083; [ch. 107](readings/HNL_V12_DEEP_READING.md#ch107-第107話-コンカフェの流儀-i0123i0138) |
| HNL-M-0108 | 108; i0139–i0154 | dining room of かすかべ スパ＆サウナランド ("Kasukabe Spa & Sauna Land"); 豚キムチ定食 ("pork and kimchi set meal"), 680 yen, 「イチオシ」 ("top pick", i0149 P3) | curry, ramen (i0149 P2) | Pork with cabbage, sprouts and chives in the juice, rice, soup, pickles and hijiki (i0151 P1–i0152 P6). The end is not drawn; tray returned (i0153 P1) | the plan due the next day | HNL-C0017, HNL-E-0118; [ch. 108](readings/HNL_V12_DEEP_READING.md#ch108-第108話-サウナメシの流儀-i0139i0154) |

### V12 chapter comparison

Coded by the [fields above](#record-schemas).

| Meal; ch. | First cause | Shop; dish | Price and time | Aim | Company; family | People in his thoughts | What he says to another | Finish | Credit | Close |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-M-0100; 100 | OTHER: little time, and he is already in the room (i0014 P5) | CIRCUMSTANCE (i0014 P5); DISPLAY (i0014 P7), then grounds (i0015 P1–P2) | 500 yen an hour: GROUND for the room. Short time: GROUND for eating there | To be filled (i0015 P1): MEAL. Sugar for three meetings (P2): BUSINESS, MET in part, since the first is cancelled (i0019 P4) | Alone. ABSENT | NONE | NO_CASE. NORM: none | EMPTY_DRAWN, STATED (i0019 P1) | NONE | SPOILED_FOR_HIM, weak: a project is lost, the meal stays good, and he sings (i0019 P4–i0020 P4) |
| HNL-M-0101; 101 | OTHER_PERSON: Tamachi (i0022 P1) | OTHER_PERSON; OTHER_PERSON (i0026 P2) | 680 yen: NO_EFFECT. Time NOT_SHOWN | NONE_NAMED | With Tamachi, who proposes. ABSENT | BELIEF: his advice makes the chef happy (i0034 P5), learned at i0036 P4. DUTY: none | TOLD: no; he apologises for what he did (i0036 P5). NORM: none | EMPTY_DRAWN (i0030 P3) | RECEIVED, after a question (i0030 P1, i0031 P3) | SPOILED_FOR_HIM, plain: barred on the day of the success (i0036 P2–P5) |
| HNL-M-0102; 102 | OWN_STATE: a wish for meat (i0039 P2) | STATED_GROUND: half price, novelty (i0041 P4–P6), pressed by the staff; OTHER_PERSON: the servers bring what is ready | 3,600 yen: LIMIT; 1,800: GROUND. Forty minutes: LIMIT | To feel that he has eaten meat (i0039 P2): MET (i0051 P1), MEAL. Something new with punch (i0040 P4): MET, MEAL | Alone. ABSENT | NONE | NO_CASE; the wish for two cuts is told to nobody (i0052 P5). NORM: none | EMPTY_DRAWN for the plates, end of the last order NOT_SHOWN; PRESSED by fullness and time | RECEIVED, weak (i0046 P4, i0054 P5) | RESTORED: the missed cut comes with the last order (i0053 P5, i0054 P1–P3) |
| HNL-M-0103; 103 | OCCASION: a child's first errand (i0058 P2–P3) | OTHER_PERSON (i0056 P1–P2); OTHER_PERSON (i0059 P5) | NOT_SHOWN; special offer in the evening: NO_EFFECT | The president's goodwill (i0056 P2): NOT_SHOWN, BUSINESS. To concentrate on eating (i0063 P2): MET, MEAL | At table by himself among household and guests, invited by the president. FAMILY in the evening | BELIEF: weak, that nobody there can roll (i0061 P6), NEVER_LEARNED. DUTY: none | NO_CASE; Misae asks for the reason and gets none (i0070 P2). NORM: none | STATED (i0068 P1), PRESSED by amount | RECEIVED, after a question (i0068 P2) | RESTORED: ashamed before the hosts, at ease over the second meal (i0069 P6, i0070 P4) |
| HNL-M-0104; 104 | DISPLAY: the sign (i0074 P1–P2) | DISPLAY, with a ground (i0075 P4); UNSTATED (i0076 P2–P3) | 540 yen: NO_EFFECT. Noon: NO_EFFECT | A rare experience, and to watch (i0075 P4, i0076 P6): MET, MEAL; second visit NOT_SHOWN | Alone; the manager talks with him. ABSENT | NONE | NO_CASE. NORM: none | LEFT with thanks, broth drunk (i0085 P4–i0086 P1); empty NOT_SHOWN | RECEIVED by the manager for his robots, before tasting (i0080 P5); to the robots THOUGHT_ONLY (i0082 P4) | INTACT, plain: the first lunch stands; the second is open (i0088) |
| HNL-M-0105; 105 | OTHER: an old wish and the fame of the place (i0092 P2–P3) | STATED_GROUND: the main one (i0093 P2–P3); UNSTATED (i0096 P2) | 580 yen: NO_EFFECT; the low prices please him (i0095 P7). Time NOT_SHOWN | The student cafeteria (i0092 P1): MET (i0101 P7), MEAL | Alone; lunch with Miura and professors declined (i0091 P2). FAMILY, in his answer (i0104 P1) | NONE | NO_CASE; Miura gets a pretext (i0090 P4). NORM: two, when asked (i0103 P4, i0104 P1) | EMPTY_DRAWN (i0102 P1) | NONE; the place is praised to a student (i0102 P5) | SPOILED_FOR_HIM, weak: a call from work before the students (i0104 P3–P5) |
| HNL-M-0106; 106 | DISPLAY: a road sign (i0108 P1) | STATED_GROUND: variety (i0108 P2); STATED_GROUND: something local (i0111 P2) | 1,180 yen: NO_EFFECT. Time: NO_EFFECT on the meal | Something local (i0111 P2): MET (i0119 P3), MEAL | Alone. FAMILY, through melon bread for home (i0110 P1) | NONE | NO_CASE. NORM: none | NOT_SHOWN | THOUGHT_ONLY (i0116 P3, i0121 P1) | INTACT, doubtful: the car is hard to find, the time runs short (i0122 P2, P6) |
| HNL-M-0107; 107 | OTHER_PERSON: Kawaguchi (i0123 P2) | OTHER_PERSON; UNSTATED (i0131 P4) | 780 yen: NO_EFFECT. 12,000 yen in all: NOT_SHOWN before the till | NONE_NAMED; that one must eat somewhere is a pretext (i0127 P4) | With Kawaguchi, who proposes. ABSENT | NONE about a person; of the shop he thought ill (i0125 P1) | TOLD: that he now understands a phrase (i0137 P7), not what he had thought. NORM: i0125 P1, to Kawaguchi, less clear | EMPTY_DRAWN, STATED (i0135 P1) | THOUGHT_ONLY (i0138 P1) | SPOILED_FOR_HIM, plain: the bill (i0138 P2–P4) |
| HNL-M-0108; 108 | OWN_STATE: hunger (i0148 P5–P6) | CIRCUMSTANCE; DISPLAY, with a ground (i0149 P3) | 680 yen: NO_EFFECT. Entrance fee NOT_SHOWN | Food first (i0148 P6): MET (i0153 P2), MEAL. The plan is the aim of the day: MISSED (i0154 P1, P4), BUSINESS | Alone. FAMILY, as voices and in memory (i0139 P2, i0142 P5) | BELIEF: none. DUTY: the plan, put behind the meal knowingly; it drops out over the manga (i0153 P5–P7) and is named again in the evening (i0154 P1, P4) | NO_CASE. NORM: none | NOT_SHOWN | NONE | INTACT, plain: the meal is not touched by the failure of the plan (i0154) |

### V12 stated principles

Left to the meal rows and the reading are the remark that eating in a place other than the usual is a good thing (i0018 P8), which approves and does not bind; the judgement on a suitable place for a salaried worker's lunch (i0125 P1), which stands under HNL-C0004; what a trading company owes to society (i0103 P4), which concerns no lunch and no act of his; the rule for food from a stone bowl (i0098 P2), obeyed after he has burnt his mouth; manners before the cold bath (i0145 P2); and the trust that an idea comes unforced (i0147 P4), which the day does not reward.

| Principle | As stated; layer | Reach | Commits him to | Conduct on its own occasion | Later occasions | Stance; status | Claims |
|---|---|---|---|---|---|---|---|
| HNL-SP-0066 | Even well-meant advice leads to serious trouble when it goes beyond measure (i0036 P5); a box that reports his reflection, voice unresolved | GENERAL: advice to others | holding back with advice | none; it follows the ban | none | SINCERE; OPEN | HNL-C0003 |
| HNL-SP-0067 | Whoever puts a whole heart into any work can grow and feel happiness (i0104 P1); speech to a student, after a question | GENERAL: work | putting his whole heart into work | MIXED: that morning just sitting was enough (i0091 P1); after the call he promises to return at once (i0104 P4) | none | SINCERE, before an audience; OPEN | HNL-C0004 |

#### Occasions of principles in V12

| Principle | Chapter and locator | What the situation asked | What he did | What the opposite would have been | Said or not |
|---|---|---|---|---|---|
| HNL-SP-0001 | 102, i0041 P1–P6; 107, i0135 P5, i0137 P1 | a high price, halved for a day; extras offered without a price | goes in for the half price; accepts both without asking | going elsewhere; asking first | the sum is thought in 102, APPLIED_UNSTATED; nothing is asked in 107, IGNORED |
| HNL-SP-0003 | 102, i0052 P5–i0054 P3; 103, i0066 P4–i0068 P1 | near fullness; a spread for all that he finds a waste to leave | eats on for the cuts he likes; eats on, then declares himself full | stopping sooner | said in part; APPLIED_UNSTATED, weak in both |
| HNL-SP-0010 | 108, i0154 P1–P4 | an evening without a plan | announces that he will not give up, and plays golf | going home | RESTATED without the warrior; the caption refutes the deed, weak |
| HNL-SP-0012 | 107, i0131 P7, i0133 P4 | a shop in which guests call and pose as well | joins in, blushing | sitting still | not said; APPLIED_UNSTATED |
| HNL-SP-0022 | 102, i0040 P4; 104, i0075 P4; 107, i0125 P1; 100, i0015 P2 | known kinds of meat; soba made by robots; a cafe of a new kind; a dish that he thinks is to be had only here | looks for something new; must eat there; objects; orders it | the usual; walking on; going in at once; a usual meal | thought in 102 and 104, APPLIED_UNSTATED; CONTRADICTED at first in 107; thought aloud in 100, APPLIED_UNSTATED, weak |
| HNL-SP-0024 | 103, i0056 P1–P2; 105, i0104 P4 | a president's sudden invitation; a call about a mistake | accepts at once; promises to come back at once | excusing himself | not said; APPLIED_UNSTATED, in 105 weak |
| HNL-SP-0025 | 108, i0149 P3; 107, i0130 P5–i0131 P4; 100, i0014 P7 | a dish marked as top pick; another; "very popular" | takes it; takes a different one; takes it for three other reasons | another dish; the marked one; another dish | said in 108, APPLIED_UNSTATED; CONTRADICTED, weak, in 107; weak in 100 |
| HNL-SP-0028 | 104, i0082–i0085 | a bowl of hot soba | he is not drawn adding any; a small shaker, its contents not legible, stands on the counter on the second visit (i0088 P1, P4) | adding it | not said; CONTRADICTED, weak |
| HNL-SP-0032 | 100, i0009 P4–P6 | a drink bar, suspected of alcohol by Kawaguchi | takes oolong tea | a beer | the denial is said, not the rule; APPLIED_UNSTATED, weak |
| HNL-SP-0041 | 100, i0015 P2; 103, i0056 P2, i0063 P2; 108, i0139 P3, i0149 P3; 105, i0090 P2–P4, i0091 P4 | meetings to come; a client's party; a plan to be made; a session for students at a university | takes sugar for them; comes for the business and decides to concentrate on eating; eats for stamina; uses it to reach the canteen | eating for pleasure only; talking business; eating for the sake of the work | said in 100, 103 and 108; APPLIED_UNSTATED in 100 and, in vain, 108; CONTRADICTED in 103; kept back from Miura in 105, CONTRADICTED, weak |
| HNL-SP-0047 | 101, i0028 P8 | a soft hamburger of tofu | chews well, to taste it | bolting it | the act is said, for another reason; APPLIED_UNSTATED |
| HNL-SP-0049 | 100, i0015 P4–P8; 102, i0052 P10–i0053 P2 | the wait for the order; the wait for two cuts | sits and listens; leaves his seat, and they pass | taking up work; staying | said in 100, APPLIED_UNSTATED; IGNORED, weak, in 102 |
| HNL-SP-0063 | 104, i0076 P1; 105, i0094 P7–i0096 P2; 108, i0149 P1–P3; 107, i0135 P3, i0137 P1; 106, i0109 P1–P2, i0112 P4; 100, i0014 P5–P7 | a menu; a hall of counters; a menu; extras; a list of shops and eight photographs; a menu on the table | reads all four; walks along the counters; opens it; does not ask; passes over both; looks through it before he orders | ordering at once; asking the price | not said; APPLIED_UNSTATED in 104, 105 and 108; IGNORED in 107, weak in 106; APPLIED_UNSTATED, weak, in 100 |

HNL-SP-0064, to enjoy the last part of a meal, and HNL-SP-0065, to hold out for the next generation, have no occasion. What he says to the students of 105 is spoken to the young and names no such duty.

### V12 page and sequence form

No form row is added. HNL-F-0037, the served dish over about half a page without an eater, is kept in all nine chapters (i0016 P1, i0027 P3, i0046 P4, i0062 P1, i0082 P1, i0097 P4, i0115 P4, i0132 P1, i0150 P1), in 102 with doubt, since the first plate of meat is small and a server stands beside it. In 101, 105 and 106 the picture fills the foot of a left-hand page, elsewhere the head of a page; its size does not foretell how the chapter ends. HNL-F-0004, a belief beside what contradicts it on the facing page, is firm in 101 (i0034 P5, i0035 P1–P7) and looser in 106 (i0112, i0113). HNL-F-0039, different events drawn alike, recurs in the grey tone of his hair, which marks a mouthful in eight chapters and something else in three panels (i0034 P5, i0138 P1, i0147 P4), apart from i0122 P4, where it is the glass of a car window; in 105 in the pager and the telephone that call him (i0097 P3, i0104 P3); and in 101 in the views that open and close the chapter (i0021 P2–P3, i0036 P1–P2). HNL-F-0036, a last page that repeats an earlier picture in changed company, recurs in 103, where he lifts a roll at home as he had lifted one at the president's table (i0067 P3, i0070 P4); 101 is near, with the same company. HNL-F-0040, what a later page will turn on drawn beside him without remark, is less clear than in V11 (the name tag that the students read, i0101 P7, i0102 P4). The last pages are argued in [section 12](readings/HNL_V12_DEEP_READING.md#12-page-form-what-the-last-page-brings).

### V12 venues

No venue row is added. No place of V12 is known from an earlier chapter. An earlier visit of the family to the spa is told (i0142 P5, i0149 P5) and is in no chapter read so far.

## V13 records

Witness for every bare locator: HNL-JP-V13-W01. Japanese forms are EXACT_VERIFIED unless a row says otherwise; principles and assertions in English are PARAPHRASE. Venues are recorded as drawn. The arguments are in the [V13 deep reading](readings/HNL_V13_DEEP_READING.md), the dispositions in the [V13 checkpoint](checkpoints/HNL_V13_CHECKPOINT.md).

### V13 meals

| Meal | Chapter; images | Venue, dishes and prices as printed | Shops and dishes rejected | Eating sequence | Open after the chapter | Links; reading |
|---|---|---|---|---|---|---|
| HNL-M-0109 | 109; i0005–i0020 | ラーメン五郎 ("Ramen Gorō"; reading not printed); small ramen, 600 yen (i0010 P6), vegetables extra, no garlic (i0015 P1) | none; a large portion and garlic are declined | Vegetables at the edge, thick noodles, soup, roast pork, some turning over (i0016–i0018). Bowl empty but for the broth (i0018 P4) | whether he comes back, as he resolves | HNL-SP-0012; [ch. 109](readings/HNL_V13_DEEP_READING.md#ch109-第109話-デカ盛りラーメンの流儀-i0005i0020) |
| HNL-M-0110 | 110; i0021–i0036 | しゃぶしゃぶの森 ("Shabu-shabu no Mori"; reading not printed); weekday all-you-can-eat pork lunch, seventy minutes, by ticket (i0021 P3); no price | four of six broths, two of three kinds of meat (i0026 P3, P6) | Salad, four slices in four ways, curry, udon, a waffle with pork, three more plates in haste (i0030–i0035). Full before the end; the end is not drawn | whether Kawaguchi learns that he was heard | HNL-SP-0068, HNL-K-0084; [ch. 110](readings/HNL_V13_DEEP_READING.md#ch110-第110話-しゃぶしゃぶの流儀-i0021i0036) |
| HNL-M-0111 | 111; i0039–i0054 | his own kitchen; three bowls from a video channel: 究極の卵かけご飯 ("ultimate egg over rice"), its second part with nori, sesame oil and green onions, 究極のハムエッグ丼 ("ultimate ham-and-egg rice bowl"); no price | none | Three bowls in turn, each emptied (i0047 P1, i0050 P5, i0053 P4) | whether the eggs are bought | HNL-D-0141, HNL-K-0085; [ch. 111](readings/HNL_V13_DEEP_READING.md#ch111-第111話-卵かけご飯の流儀-i0039i0054) |
| HNL-M-0112 | 112; i0055–i0070 | ドライブイン ジョー ("Drive-in Joe", i0062 P1); メガ盛り天丼 ("mega-portion tempura bowl"), price not shown; set meals 650 yen (i0063 P5) | the other mega portions, without a word | Tempura piece by piece, with rice (i0065–i0067). Half finished and filling up (i0067 P5); the end is not drawn | how he takes the driver's baby talk | HNL-C0003, HNL-K-0086; [ch. 112](readings/HNL_V13_DEEP_READING.md#ch112-第112話-メガ盛り天丼の流儀-i0055i0070) |
| HNL-M-0113 | 113; i0073–i0088 | ちゃんこ アクシオン ("Chanko Akushion", i0077 P1); lunch course with three side dishes, pot, noodles and rice, 2,500 yen (i0077 P4), not charged (i0088 P5) | the Mongolian restaurant of 61, for which he had set out (i0073 P3) | Side dishes, pot, a heaped second bowl of rice, noodles, one piece of a Mongolian sweet (i0079–i0088 P4). Pot all but empty (i0087 P4) | whether he reaches the Mongolian restaurant | HNL-V-0029, HNL-E-0121, HNL-K-0087; [ch. 113](readings/HNL_V13_DEEP_READING.md#ch113-第113話-ちゃんこ鍋の流儀-i0073i0088) |
| HNL-M-0114 | 114; i0089–i0104 | お好み焼 こなもん ("Okonomiyaki Konamon"), Kobe; そばめし ("sobameshi"), 750 yen (i0094 P2, i0095 P5) | none; the set meal on the wall is only admired (i0096 P5) | From the iron plate with a spatula, interrupted twice by the need to stand up (i0100–i0103). Full (i0104 P3); the emptying is not drawn | whether Ikuta hears of it | HNL-SP-0012; [ch. 114](readings/HNL_V13_DEEP_READING.md#ch114-第114話-そばめしの流儀-i0089i0104) |
| HNL-M-0115 | 115; i0107–i0122 | 金沢カレー百万ゴクリ ("Kanazawa Curry Hyakuman Gokuri", i0110 P1; only ひゃくまん has a reading); ギガ盛り百万ゴクリカレー ("giga-portion Hyakuman Gokuri curry"), 2.5 kg, free within thirty minutes, otherwise 2,500 yen (i0112 P4) | the regular portion and the standard cutlet curry, both announced by himself (i0114 P2, P8) | Curry with rice, cutlet, sausage, hamburger, fried chicken, cabbage (i0117–i0119). Time up with food left (i0122 P1–P3), then the plate empty (P4) | who pays; the second lunch | HNL-C0003, HNL-C0017, HNL-K-0088, HNL-K-0091; [ch. 115](readings/HNL_V13_DEEP_READING.md#ch115-第115話-ギガ盛りカレーの流儀-i0107i0122) |
| HNL-M-0116 | 116; i0123–i0138 | 恐竜いっぱいレストラン ("Restaurant Full of Dinosaurs", i0125 P1), shopping mall in Saitama; T-bone steak, 650 g, ¥4,800, as a set ¥5,300 (i0131 P2), by ticket | Chinese food, pork cutlets, the food court (i0126 P3–P6) | Fillet and sirloin, each plain and then with salt and pepper; rice and side dishes; two sauces; the bone (i0134–i0138 P1). Finished by his word; plates not drawn | whether he meets Haruka there again | HNL-E-0122, HNL-K-0089; [ch. 116](readings/HNL_V13_DEEP_READING.md#ch116-第116話-tボーンステーキの流儀-i0123i0138) |
| HNL-M-0117 | 117; i0139–i0154 | 無頼館 ("Buraikan", i0141 P5); 天津飯 ("tenshinhan"), 700 yen (i0154 P1); seven dishes that he has not ordered, free | curry, rice bowls, ramen, gyoza (i0144 P3) | Pickled mustard stem, crab with cucumber, tenshinhan; then six small portions, between errands (i0145–i0153). All empty (i0153 P2) | whether he comes again | HNL-C0003, HNL-K-0090; [ch. 117](readings/HNL_V13_DEEP_READING.md#ch117-第117話-天津飯の流儀-i0139i0154) |

### V13 chapter comparison

Coded by the [fields above](#record-schemas).

| Meal; ch. | First cause | Shop; dish | Price and time | Aim | Company; family | People in his thoughts | What he says to another | Finish | Credit | Close |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-M-0109; 109 | OWN_STATE: hunger, on a day without a pretext (i0005 P3); the wish itself is older | STATED_GROUND: its fame, and no more running away (i0007 P4); STATED_GROUND (i0010 P6, i0014 P2) | 600 yen: NO_EFFECT. A free afternoon: GROUND | To go in this time (i0006 P1, i0007 P4): MET, MEAL | Alone. ABSENT | BELIEF: that guests would look coldly on a mistake, a fear about strangers (i0007 P3), given up at i0020 P4 | TOLD: no; first thought in the street. NORM: none | EMPTY_DRAWN but for the broth (i0018 P4), PRESSED by amount | FORMULA_ONLY; the full thanks are for the bag (i0020 P1) | RESTORED, plain: the bag is found (i0019 P5–i0020 P1) |
| HNL-M-0110; 110 | OTHER_PERSON: the head's ticket (i0021 P2–P3) | OTHER_PERSON; OTHER_PERSON | Free by ticket: GROUND. Thirty-five minutes: LIMIT (i0023 P3) | Much meat in all sorts of arrangements (i0023 P5): MET, MEAL | Alone; Kawaguchi's invitation unanswered (i0022 P3–P6). ABSENT | NONE | NO_CASE. NORM: none | NOT_SHOWN, PRESSED by fullness and time (i0034 P6, i0035 P2) | FORMULA_ONLY | SPOILED_FOR_HIM, plain: asleep in the meeting and scolded (i0036 P3) |
| HNL-M-0111; 111 | OTHER: the hour (i0039 P2) | CIRCUMSTANCE: alone at home; OTHER_PERSON, through a recording, with a ground of his own (i0039 P3) | NOT_SHOWN | To try the dish (i0039 P3): MET (i0047 P2), MEAL | Alone. FAMILY, as voices (i0054) | NONE about a person | TOLD: that he ate the eggs, no belief (i0054 P6). NORM: none | EMPTY_DRAWN, three times | NONE; thanks to a screen and to an empty room (i0044 P9, i0048 P3) | RESTORED, plain: Misae's dinner plan is upset, and he offers to buy eggs (i0054 P4–P6) |
| HNL-M-0112; 112 | OTHER_PERSON: Ōgata (i0061 P5); the plan of the trip foresaw a lunch (i0056 P1) | OTHER_PERSON; OTHER_PERSON (i0063 P6–P7) | Price of the bowl NOT_SHOWN; 650 yen for set meals: NO_EFFECT | NONE_NAMED | With Ōgata, who proposes. FAMILY, spoken of (i0060 P3) | BELIEF: a daughter and a wife at the other end (i0059 P2, P5), learned at i0070 P4, P6 | TOLD: yes (i0070 P6). NORM: none | NOT_SHOWN, PRESSED by amount (i0067 P5) | THOUGHT_ONLY (i0069 P2) | INTACT, weak: he has to persuade himself (i0070 P6) |
| HNL-M-0113; 113 | OTHER: a remembered lunch, the hour late (i0073 P3) | OTHER_PERSON (i0076 P4–P5); OTHER_PERSON (i0077 P3) | 2,500 yen: felt as too high, NO_EFFECT. Past one o'clock: NO_EFFECT | The Mongolian restaurant (i0073 P3): MISSED, given up willingly, MEAL | Alone; the host comes and goes. ABSENT | NONE | TOLD: not what the lunch of 61 was meant to do (i0083 P3). NORM: none | STATED (i0087 P4), PRESSED by amount | RECEIVED, after a question (i0086 P2) | INTACT, weak: price and fullness are lifted by treat and sweet (i0088) |
| HNL-M-0114; 114 | OCCASION: noon after a meeting (i0089 P3) | OTHER_PERSON: Ikuta (i0090 P3–P4); OTHER_PERSON | 750 yen: NO_EFFECT | NONE_NAMED | Alone among strangers. ABSENT | NONE | NO_CASE; his irritation is not said (i0102 P4). NORM: none | NOT_SHOWN | THOUGHT_ONLY (i0101 P3, i0103 P8) | INTACT, plain (i0104) |
| HNL-M-0115; 115 | OTHER_PERSON: Mao (i0107 P3, i0108 P1) | OTHER_PERSON (i0110 P1); OTHER_PERSON, by a look, against his own order (i0114 P2, i0115 P2–P4) | 2,500 yen on failure: dreaded, NO_EFFECT. Thirty minutes: LIMIT on success | NONE_NAMED; the business is Mao's (i0108 P1) | With Mao, who proposes. ABSENT | BELIEF: the challenge is impossible for her (i0113 P1), learned at P5–P6. DUTY: the business, recalled by Mao and settled (i0116 P3–P6) | TOLD: no; she names the thought and goes on without waiting (i0113 P2–P3, i0114 P1–P2). NORM: none | EMPTY_DRAWN after the time (i0122 P4), PRESSED | RECEIVED by Mao, for the shop (i0122 P3) | SPOILED_FOR_HIM, weak: pain, a bill, words that do not reach him (i0122) |
| HNL-M-0116; 116 | OTHER: half past eleven, before the crowd (i0126 P1–P2) | STATED_GROUND: fun, and his son would like it (i0127 P1–P2); DISPLAY, then a ground (i0131 P2–P3) | ¥5,300: LIMIT on other days, lifted by a ticket from Ōtana (i0124 P2) | To see the service for his children (i0128 P5): MET (i0130), no label fits. For the meal NONE_NAMED | Alone. FAMILY, in thought | NONE of his; the error is Haruka's | NO_CASE; his reason stays a thought (i0138 P4). NORM: none | STATED (i0138 P1), PRESSED by fullness | RECEIVED by Haruka, for the service (i0130 P1) | INTACT, plain; for Haruka a visit to dodge (i0138 P4) |
| HNL-M-0117; 117 | DISPLAY: a website (i0140 P1, P6) | STATED_GROUND: unordered dishes (i0140 P7); STATED_GROUND (i0144 P3, P5) | 700 yen: NO_EFFECT. Opening hour 11:30: NO_EFFECT | The custom of the shop (i0140 P7): MET, MEAL, after fear had driven it from his mind (i0145 P7) | Alone. ABSENT | BELIEF: the owner watches for an offence (i0146 P3), learned at i0154 P3 | TOLD: no (i0154 P5). NORM: none | EMPTY_DRAWN (i0153 P2), PRESSED by fullness | THOUGHT_ONLY; whether i0153 P3 is heard is open | RESTORED, weak: his ease returns (i0154 P4–P5) |

### V13 stated principles

Left to the meal rows and the reading are the three printed articles of the regulars (i0007 P2) and the sentence that such rules are manners (i0020 P3), which hold for one shop; Akushion's rules that training and chanko are what matters and that eating is training (i0082 P4, i0087 P5), which are a wrestler's; the saying about a separate stomach for sweet things (i0088 P3); that on a first visit one keeps to the kind of food the shop is for (i0144 P3), a ground for one order; and the judgement that the best cheap dishes are eaten on the spot, which describes and does not bind.

| Principle | As stated; layer | Reach | Commits him to | Conduct on its own occasion | Later occasions | Stance; status | Claims |
|---|---|---|---|---|---|---|---|
| HNL-SP-0068 | To enjoy an all-you-can-eat meal in so little time, one must narrow one's target (i0023 P4); thought | KIND: all-you-can-eat under a time limit, a kind shown in 102 | keeping to the chosen food | FOLLOWED at first (i0029 P3), CONTRADICTED by curry and udon (i0032 P5–i0033 P1); the narrator takes the side of the rule (i0036 P3) | none | SINCERE; OPEN | none |

#### Occasions of principles in V13

| Principle | Chapter and locator | What the situation asked | What he did | What the opposite would have been | Said or not |
|---|---|---|---|---|---|
| HNL-SP-0001 | 109, i0005 P3; 116, i0131 P3; 113, i0077 P5–P6; 115, i0112 P5, i0115 P3 | a huge portion; a dear steak; a dear course; a penalty of 2,500 yen | checks hunger, stomach and time; orders because of the ticket; accepts out of courtesy; accepts under a look | going in without a thought; ordering without one; declining; keeping his own order | thought in all four; APPLIED_UNSTATED in 109 and 116, overruled in 113 and 115 |
| HNL-SP-0003 | 113, i0087 P1–P4; 115, i0122 P3–P4; 116, i0136 P7–i0138 P1; 117, i0152 P3–i0153 P2; 109, i0017 P5–i0018 P4 | fullness, a lost challenge, a limit named by himself, unordered dishes, a double portion | finishes in all five, in 109 without the broth | leaving some | said to Mao in 115; APPLIED_UNSTATED elsewhere |
| HNL-SP-0012 | 109, i0015 P1, i0018 P5–P6; 114, i0100 P5, i0101 P6–i0103 P6 | a code of regulars; a local word and a rule of the room | uses the call, wipes his place; eats with the spatula, stands up for others | asking for an exception; a spoon | thought in both; APPLIED_UNSTATED, in 114 at first with a bad grace |
| HNL-SP-0022 | 114, i0090 P4; 117, i0140 P7; 109, i0006 P1; 111, i0039 P3 | an unknown dish; an unusual custom; a feared shop; a recipe on a screen | goes for each | the usual lunch | thought or said; APPLIED_UNSTATED, weak in 109 and 111 |
| HNL-SP-0024 | 115, i0108 P1–P2 | a partner's invitation | accepts at once | excusing himself | APPLIED_UNSTATED, weak |
| HNL-SP-0025 | 112, i0063 P6–P7 | a dish named as the most popular | takes it | another | not said; APPLIED_UNSTATED, weak |
| HNL-SP-0041 | 115, i0116 P2–P6 | a lunch meant for talking business | forgets it, then settles it when Mao begins | eating only | recalled in thought; APPLIED_UNSTATED, weak |
| HNL-SP-0049 | 110, i0032 P1–P3; 114, i0093 P2, i0097 | plates that are late; a queue and a dish in the making | orders two more; watches | waiting; taking up the telephone | not said; IGNORED, weak, in 110; APPLIED_UNSTATED, weak, in 114 |
| HNL-SP-0061 | 111, i0054 P4–P6 | eggs missed by Misae | says at once that he ate them | waiting until she asks | not said; APPLIED_UNSTATED |
| HNL-SP-0063 | 110, i0026 P3–i0027 P4; 112, i0063 P5; 117, i0144 P1–P3; 115, i0114 P2–P8; 116, i0131 P2, i0133 P1; 113, i0076 P5; 114, i0095 P4, i0096 | screens and counters; a menu; a menu; a menu and a stare; a menu with the amount; a shop without a price; a wall of posters | reads all; reads it; reads it; reads it and drops the result; reads the price and misses the amount; accepts before he knows the price; orders and then reads | ordering at once; asking first | not said; APPLIED_UNSTATED in 110, 112 and 117; without effect in 115; in part in 116; IGNORED in 113 and, weak, in 114 |

HNL-SP-0064, HNL-SP-0065 and HNL-SP-0066 have no occasion. For HNL-SP-0067 the sleep in the meeting of 110 and the business forgotten in 115 were looked at. Neither tests what comes to a man who puts his whole heart into work.

### V13 page and sequence form

No form row is added. HNL-F-0037, the served dish over about half a page without an eater, is kept in all nine chapters (i0016 P5, i0029 P1, i0045 P1, i0064 P1, i0084 P1, i0099 P4, i0117 P1, i0132 P1, i0147 P1). HNL-F-0036, a last page that repeats an earlier picture in changed company, is near in 117, where the owner's look returns inside a thought and in the same pose (i0149 P4, i0154 P4). Looks across an opening (i0062 P5, i0063 P1; i0114 P6, i0115 P2), the half of a telephone call that keeps the reader as ignorant as the passenger (i0059), and four last pages that speak of a return (i0104, i0122, i0138, i0154) are argued in [section 13](readings/HNL_V13_DEEP_READING.md#13-words-and-pages) and claim no more than their own places.

### V13 venues

| Venue | Name as shown | Type as page-presented | Reference status | Location markers | Recurrence | Meals |
|---|---|---|---|---|---|---|
| HNL-V-0029 | no name; the sign says モンゴル料理 ("Mongolian cuisine", V07) | Mongolian restaurant that the wrestler of 61 recommended | PAGE_DEPICTED_MARK in 61; only spoken of in 113 (i0073 P3, i0076 P3) | Ryōgoku | 61, and in 113 as the aim of a walk that ends elsewhere; HNL-Q0016 | HNL-M-0061, HNL-M-0113 |

## V14 records

Witness for every bare locator: HNL-JP-V14-W01. Japanese forms are EXACT_VERIFIED unless a row says otherwise; principles and assertions in English are PARAPHRASE. Venues are recorded as drawn. The arguments are in the [V14 deep reading](readings/HNL_V14_DEEP_READING.md), the dispositions in the [V14 checkpoint](checkpoints/HNL_V14_CHECKPOINT.md).

### V14 meals

| Meal | Chapter; images | Venue, dishes and prices as printed | Shops and dishes rejected | Eating sequence | Open after the chapter | Links; reading |
|---|---|---|---|---|---|---|
| HNL-M-0118 | 118; i0005–i0020 | first day: "Monsieur Balabala" (Latin letters, i0006 P3), staff canteen in the building of "GoGo Golly"; lunch course with chocolate tart and coffee. Second day: Takanawa's farmhouse in Tochigi; salad in the style of Nice, 「ラタトゥイユ」 ("ratatouille"), French bread. No price | none | First: three plates in passing, nobody drawn eating (i0006 P7–P9). Second: micro cucumber and tomato, one spoon of the stew, bread, the stew on bread (i0016 P5–i0019 P2). The end is not drawn | whether the cooperation comes about | HNL-E-0126, HNL-K-0092; [ch. 118](readings/HNL_V14_DEEP_READING.md#ch118-第118話-ラタトゥイユの流儀-i0005i0020) |
| HNL-M-0119 | 119; i0021–i0036 | 焼きうどん どん太 (fried-udon shop; reading of the name not printed), lunch only, in the premises of a grilled-chicken shop; こだわり焼きうどん(醤油味) ("special fried udon, soy sauce"), 700 yen, the only dish (i0031 P2) | ramen of a sushi shop, sold out; creative tacos, closed (i0030 P2, P4); before that two lists of shops (i0029 P3–P5) | Noodles with bonito, with meat and vegetables, ginger (i0033 P5–i0034 P4). The end is not drawn | whether the head hears how the first summary was made | HNL-E-0125, HNL-K-0093; [ch. 119](readings/HNL_V14_DEEP_READING.md#ch119-第119話-aiグルメの流儀-i0021i0036) |
| HNL-M-0120 | 120; i0039–i0054 | meeting room of the section; box of べんべん屋 ("Benben-ya"), 550 yen by a colleague's word (i0049 P1), paid by the firm: redfish in soy glaze, curry croquette with shredded cabbage, meat and potatoes, spinach, kelp, butterbur, chestnut rice. A month later hamburger steak, fried chicken and aubergine (i0053 P4) | none | Redfish, rice, chestnut, cabbage, croquette, meat and potatoes, then the head's call (i0046 P1–i0047 P7). He is not shown eating on; the second box is eaten in one panel (i0054 P7) | how long the lunch meetings go on | HNL-C0017, HNL-K-0094; [ch. 120](readings/HNL_V14_DEEP_READING.md#ch120-第120話-宅配弁当の流儀-i0039i0054) |
| HNL-M-0121 | 121; i0055–i0070 | シンガポール料理 LAKU-LAKSA (Singapore restaurant, i0060 P1); 「ラクサ」 ("laksa") of the Katong kind, ordered for both by Lee; price not shown | none | Soup, noodles, bean sprouts, fish cake, fried tofu, egg, shrimp, then a dark lump stirred in (i0064 P3–i0067 P4). Finished, stated (i0068 P1–P2) | whether Lee goes to the ramen shop | HNL-C0003, HNL-K-0095, HNL-V-0030; [ch. 121](readings/HNL_V14_DEEP_READING.md#ch121-第121話-ラクサの流儀-i0055i0070) |
| HNL-M-0122 | 122; i0073–i0088 | ジャズ喫茶 四美糸 (read フォービート, "four-beat"), jazz café; 納豆ピザ ("natto pizza"), 720 yen with tax (i0080 P3); coffee; for Takagiri cream soda | pasta (i0080 P2) | A slice plain, then with soy sauce and mustard; coffee (i0084 P2–P7). One slice is left at the last view (i0087 P5) | whether albums are recommended | HNL-C0003, HNL-E-0128, HNL-K-0096; [ch. 122](readings/HNL_V14_DEEP_READING.md#ch122-第122話-ジャズ喫茶の流儀-i0073i0088) |
| HNL-M-0123 | 123; i0089–i0104 | 美美美亭 (malatang shop, i0089 P2; reading not printed); マーラータン ("malatang") by weight, 3.1 yen a gram, extras 150 yen each (i0095 P4–P5): chicken dumpling, dumpling with cartilage, pak choi, chives, wood ear, quail egg, フータマ (fried balls "like wheat gluten"), first grade of heat | other soups, noodles and grades of heat (i0095 P6, i0097 P7) | Soup, glass noodles, the toppings one after another (i0099 P4–i0102 P2). Half finished at the last view (i0102 P2) | whether he takes Misae there | HNL-D-0153, HNL-K-0097; [ch. 123](readings/HNL_V14_DEEP_READING.md#ch123-第123話-マーラータンの流儀-i0089i0104) |
| HNL-M-0124 | 124; i0107–i0122 | "Restaurant Jour" on the 37th floor of "HOTEL TAKAIYO" (i0108 P3–P4), private room; fixed course: tartare of tuna and avocado, asparagus with smoked salmon and caviar, bread, fish soup with meringue, roast lamb with croustillant; no price of the lunch | wine and champagne, in thought (i0113 P3), for ginger ale | Tartare, emptied (i0116 P1–P3), salmon and asparagus, soup, lamb (i0117 P4–i0120 P1). The end is not drawn | whether the five learn the reason | HNL-K-0100, HNL-SP-0035; [ch. 124](readings/HNL_V14_DEEP_READING.md#ch124-第124話-フードガストロノミーの流儀-i0107i0122) |
| HNL-M-0125 | 125; i0123–i0138 | イタリア料理 ボンボンジョルジョル (Italian restaurant "Bonbongiorgioru", i0126 P4); ボリートミスト ("bollito misto") as a set, ¥870 with tax (i0132 P3) | courses at ¥10,450, 8,800 and 4,800 (i0130 P3–P7); pasta set ¥1,000, pizza set (i0131 P7) | Sauce alone, meats, vegetables one by one, bread with sauce (i0135–i0136 P10). Finished, by his word (i0138 P5) | whether he comes again | HNL-C0003, HNL-E-0130, HNL-K-0099; [ch. 125](readings/HNL_V14_DEEP_READING.md#ch125-第125話-ボリートミストの流儀-i0123i0138) |
| HNL-M-0126 | 126; i0139–i0154 | the stony bank of a river without a name; ayu grilled with salt, meat and vegetables from the grill, plain salted rice balls, cold tea; as Kawamura's guest | the station (i0139 P2–P3) | Ayu, rice ball, tea, meat and vegetables, the head, ayu again (i0150 P3–i0152 P4). Over at i0153 P1; the end is not drawn | none | HNL-E-0127; [ch. 126](readings/HNL_V14_DEEP_READING.md#ch126-第126話-鮎の塩焼きの流儀-i0139i0154) |

### V14 chapter comparison

Coded by the [fields above](#record-schemas).

| Meal; ch. | First cause | Shop; dish | Price and time | Aim | Company; family | People in his thoughts | What he says to another | Finish | Credit | Close |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-M-0118; 118 | OTHER_PERSON: Takanawa, twice (i0006 P1, i0007 P5) | OTHER_PERSON; OTHER_PERSON (i0006 P6, i0015 P5) | NOT_SHOWN. The hour is named by the host: NO_EFFECT | To try plain French dishes once (i0007 P4): MET (i0018 P4, i0019 P2–P3), MEAL. The visit serves business beside it (i0009 P3–P5) | With Takanawa, who proposes, cooks and eats with him. ABSENT | NONE | NO_CASE. NORM: none | EMPTY_DRAWN for the dessert of the first day (i0009 P2); NOT_SHOWN for the second meal | RECEIVED, unasked for the salad (i0016 P5–P6), after a question for the ratatouille (i0019 P3) | SPOILED_FOR_HIM, weak: the wish for a second job goes under in new work (i0020 P4) |
| HNL-M-0119; 119 | OWN_STATE: tired of the usual places (i0021 P3) | STATED_GROUND: price, distance, something fresh (i0029 P2, P5–P6), then what is left open (i0030); CIRCUMSTANCE: one dish only (i0031 P2) | 700 yen and ten minutes: LIMIT, both kept | Something new (i0022 P1): MET (i0034 P4), MEAL. A new place near the office (i0022 P6): MET (i0034 P5), MEAL | Alone. ABSENT | NONE | NO_CASE; the head hears of the AI only when it has failed (i0036 P2). NORM: none; two are given to him by Takagiri (i0026 P3) | NOT_SHOWN | RECEIVED for the smell, before tasting (i0031 P7); the taste THOUGHT_ONLY | SPOILED_FOR_HIM, weak: he is scolded for another use of the AI, and the lunch is untouched (i0036) |
| HNL-M-0120; 120 | OCCASION: a monthly meeting (i0041 P2) | UNSTATED, a decision of the section (i0041 P3); CIRCUMSTANCE: one menu for all | 550 yen, paid by the firm: NO_EFFECT | To taste the lunch he has heard of (i0040 P7): MET (i0046–i0047), MEAL. The firm's purpose, to hear opinions, is missed at this lunch and met at the second (i0054 P2–P6) | With the section, nine people. ABSENT | DUTY: the meeting, recalled by the head and taken up at once (i0047 P7–P9), less clear | NO_CASE. NORM: to the head, who had asked (i0050 P5) | NOT_SHOWN, INTERRUPTED by the call | RECEIVED by the salesman, after a question (i0052 P1) | INTACT, plain: the lunches are saved (i0054 P7) |
| HNL-M-0121; 121 | OTHER_PERSON: Lee (i0059 P2) | OTHER_PERSON; OTHER_PERSON (i0059 P3, i0060 P3) | NOT_SHOWN; he is treated (i0070 P3) | To get to know the dish that Lee wants him to eat (i0059 P5–P6): MET (i0066 P5, i0067 P5), MEAL | With Lee, who proposes. FAMILY, spoken of (i0070 P2) | BELIEF: Lee lives in a villa (i0068 P5), learned at i0068 P6–i0069 P1 | TOLD: no (i0069 P2, i0070 P1–P2). NORM: none | STATED (i0068 P1) | RECEIVED by the host, who did not cook, unasked and after a question (i0064 P6, i0068 P2) | SPOILED_FOR_ANOTHER, weak: Lee is pressed to a second meal (i0070 P4) |
| HNL-M-0122; 122 | OTHER_PERSON: Takagiri (i0073 P3, i0074 P1) | OTHER_PERSON; OTHER_PERSON: he orders what Takagiri orders (i0080 P4–P5) | A dear place feared, then lifted (i0074 P6–i0075 P5): LIMIT. 720 yen: NO_EFFECT | To try the pizza (i0080 P5): MET (i0084 P3, i0085 P1), MEAL. To keep Takagiri company (i0074 P2) and to pass for one who knows (i0077 P8) have no label here; the first is met, the second given up (i0087 P1) | With Takagiri, who proposes. ABSENT | BELIEF: records are a curiosity to Takagiri, and he may not know the album (i0081 P3, i0082 P5), learned at i0082 P6 | TOLD: his own ignorance (i0087 P1), not what he had thought of Takagiri. NORM: none | NOT_SHOWN | NONE to the shop; the food is praised to Takagiri (i0085 P1) | INTACT, weak: a drink declined (i0088 P3–P5) |
| HNL-M-0123; 123 | OTHER: a task at work, trends among young women (i0090 P4) | OTHER_PERSON: talk overheard at the office (i0091); STATED_GROUND: a balanced bowl (i0096 P2) and first grade of heat (i0097 P8) | 3.1 yen a gram, extras 150 yen: NO_EFFECT | To learn what young women like (i0090 P4): MET in part, BUSINESS (i0103 P2, i0104 P3). To taste it himself (i0091 P6) and to choose with balance (i0096 P2): MET (i0100 P1, i0102 P2), MEAL | Alone. FAMILY, in thought (i0102 P4) | NONE of a particular person; that the women might not say what they think is hedged (i0090 P5) | NO_CASE; an apology for conduct (i0104 P2). NORM: none | NOT_SHOWN | THOUGHT_ONLY | RESTORED, plain: the charge is cleared up and the women talk with him (i0104 P2–P3) |
| HNL-M-0124; 124 | OCCASION: a course ordered by the firm (i0107 P2–P3) | OTHER_PERSON; OTHER_PERSON: fixed course | NOT_SHOWN | To learn French manners (i0110 P5): MET with reservation (i0112–i0120, i0122 P5), BUSINESS | With five younger employees, sent like him. ABSENT | NONE | NO_CASE; a false reason to the sellers (i0121 P7). NORM: none; one is given to him by the instructor (i0121 P2) | EMPTY_DRAWN for the first dish (i0116 P3); NOT_SHOWN for the rest | NONE | RESTORED, plain: he leads the group away from the sale (i0121 P7–i0122) |
| HNL-M-0125; 125 | OTHER: the hour after a business talk (i0126 P2) | STATED_GROUND: he may never come again, and it cannot be dear (i0127 P4–P5), after DISPLAY (i0126 P4); OTHER_PERSON: the manager, with the lowest price as his own ground (i0132 P1–P6) | ¥10,450, 8,800, 4,800: DECLINED. ¥870: GROUND | A cheap meal (i0132 P6): MET (i0132 P3), MEAL. To try what the manager wants him to try (i0132 P5–P6): MET (i0137 P1), MEAL | Alone. ABSENT | BELIEF: the manager is a playboy (i0129 P4), learned to be less than the truth at i0137 P3 | TOLD: no. NORM: none | STATED (i0137 P1, i0138 P5) | RECEIVED, after a question (i0137 P1) | INTACT, plain; for Haruka a small vexation (i0138 P5) |
| HNL-M-0126; 126 | OCCASION: noon after a finished talk (i0139 P2) | OTHER_PERSON: Kawamura on the river bank (i0143 P1–P5); OTHER_PERSON: the catch | NOT_SHOWN; he is treated. Noon: NO_EFFECT | NONE_NAMED | With Kawamura, who proposes. ABSENT | NONE | NO_CASE. NORM: none | NOT_SHOWN | RECEIVED, after a question (i0150 P4) and unasked (i0148 P3, i0151 P7, i0153 P1) | INTACT, weak: a loan of thirty-two years (i0154 P5) |

**Who begins a lunch.** By the rule of [section 7.2 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#72-who-begins-a-lunch) another person begins it in three chapters of V14: 118, 121 and 122. The lunches of 120 and 124 belong to arrangements of the firm, and in 126 Hiroshi has already asked himself where to eat. V11 to V14 have none, two (101, 107), three (110, 112, 115) and three, eight in thirty-six chapters.

### V14 stated principles

Left to the meal rows and the reading are the rule that whatever an AI has written must be checked (i0026 P3), which is Takagiri's and concerns no lunch; that a meeting needs everybody face to face (i0050 P5), which stands under HNL-C0004; that shredded cabbage belongs to fried food (i0047 P5); Lee's sentences on diversity and on the size of a house (i0062 P1, i0069 P4); the duty of the senior in a group (i0121 P2), which is the instructor's and is carried out within the page; the manager's local vegetables (i0137 P2); and what Kawamura says of himself, that he would give up what no longer lets him breathe easy (i0154 P3).

| Principle | As stated; layer | Reach | Commits him to | Conduct on its own occasion | Later occasions | Stance; status | Claims |
|---|---|---|---|---|---|---|---|
| HNL-SP-0069 | From now on to ask everybody regularly about all sorts of things, so that they find it easy to speak when they have an opinion (i0052 P5, i0053 P1); thought, after a rule of the caterer's president | GENERAL: colleagues | asking openly and often | FOLLOWED, by the result a month later (i0054 P2–P3) | 123, against: he rules out asking and listens in secret (i0090 P5, i0091) | SINCERE; OPEN | HNL-C0001 |
| HNL-SP-0070 | To understand each other, people must tell each other their opinions clearly (i0062 P4); thought, drawn from Lee's request (i0058 P5) | GENERAL: dealings between people | saying to the other what he thinks | CONTRADICTED: what he had thought of Lee he does not say (i0070 P1–P2). Before the meal he had met Lee's request (i0058 P6) | none | SINCERE; OPEN | HNL-C0003 |
| HNL-SP-0071 | Not to settle things in advance, neither by age nor as to what goes together (i0087 P4–P5, i0088 P1); thought, after a word of Takagiri's | GENERAL: people and food | leaving a judgement open | CONTRADICTED by the thought about Generation Z (i0088 P4), then RECALLED and followed (P5) | none | SINCERE; OPEN | HNL-C0003, HNL-C0001 |
| HNL-SP-0072 | Never, at any time, to behave in front of women so as to be misunderstood (i0104 P3); narrator's caption, as what he has learned | GENERAL: conduct before women | open conduct | none; it follows the apology | none | SINCERE, by the caption; OPEN | HNL-Q0013 |

#### Occasions of principles in V14

| Principle | Chapter and locator | What the situation asked | What he did | What the opposite would have been | Said or not |
|---|---|---|---|---|---|
| HNL-SP-0001 | 119, i0029 P2; 125, i0130 P2–i0132 P6; 122, i0074 P6–i0075 P5 | a search for a shop; courses from 4,800 yen; an invitation to a place with a "high threshold" | sets 700 yen; wants to leave, then takes the cheapest dish; asks what it costs | searching without a limit; ordering a course; going along in silence | said in 119; thought in 125; asked in 122; APPLIED_UNSTATED, in 122 weak |
| HNL-SP-0012 | 121, i0063 P4–i0064 P2; 124, i0112–i0116 | a dish of another country; French manners | takes the paper bib and the spoon, as Lee advises; does what he is told | asking for his own way | not said; APPLIED_UNSTATED, weak in both |
| HNL-SP-0022 | 119, i0022 P1, i0029 P5; 121, i0059 P4–P6; 122, i0080 P3–P5; 123, i0091 P6, i0097 P3–P5; 118, i0007 P4 | a round of known shops; an unknown dish; natto on pizza; an unknown soup and topping; plain French dishes | looks for something new; accepts; orders it in spite of doubt; tastes it, asks what the topping is and takes it; wishes to try them | the usual; declining; pasta; leaving it; the course again | said in 119 and 118, thought in 123; APPLIED_UNSTATED, in 118 weak |
| HNL-SP-0024 | 118, i0006 P1–P2, i0009 P3–P4; 121, i0059 P2–P6 | a client's invitation, twice; another client's | accepts at once; asks his superior and goes the next day; accepts | excusing himself | not said; APPLIED_UNSTATED |
| HNL-SP-0025 | 123, i0091 P6; 125, i0132 P1–P6 | a dish of which others talk; a dish that the manager recommends | queues for it; takes it | another dish | said in 123, as research; in 125 the price is the ground, weak; APPLIED_UNSTATED |
| HNL-SP-0032 | 124, i0113 P3–i0114 P1 | a menu of drinks at a training | takes ginger ale | wine | the ground is thought; APPLIED_UNSTATED, weak, since he also fears a scolding (i0114 P3) |
| HNL-SP-0035 | 124, i0121 P2–P7 | five younger colleagues before a dubious offer | leads them away | leaving by himself | not said; APPLIED_UNSTATED, weak |
| HNL-SP-0041 | 120, i0041 P2–i0047 P9, i0051–i0054; 123, i0090 P4–i0103 P2; 124, i0110 P5 | a lunch meant for opinions; a project about trends; a course at table | is absorbed in the box, afterwards finds a remedy; eats for research; means to learn | offering an opinion; asking at the office; eating only | said in 123 and 124; in 120 CONTRADICTED at table, APPLIED_UNSTATED afterwards; APPLIED_UNSTATED in 123, weak in 124 |
| HNL-SP-0061 | 123, i0103 P6–i0104 P2; 119, i0028 P2–P8; 121, i0070 P1–P2 | women who misread his conduct; a question whether the quick work is sound; a guess about a client's life | explains and apologises on the spot; is silent; keeps his shame to himself | putting it off; naming the AI; saying so | not said; APPLIED_UNSTATED in 123; IGNORED, weak, in 119 and 121 |
| HNL-SP-0063 | 119, i0031 P2; 122, i0080 P2–P3; 123, i0093 P1, i0095–i0097; 125, i0127 P4–P5, i0130, i0132 P2–P3 | a board; a menu; an ordering system; boards at the door and a card | reads it; reads it; has read up on the dish and listens to the explanation; passes over the boards, then reads front and back | going in without a look; ordering at once | not said in 119, 122 and 123, APPLIED_UNSTATED, in 123 weak; in 125 IGNORED at the door, which he regrets in handwriting (i0130 P7), then APPLIED_UNSTATED |
| HNL-SP-0069 | 123, i0090 P5–i0091 | he wants to know what the women of the office like | listens in secret for days | asking them, as in 120 | not said; CONTRADICTED |

HNL-SP-0064, HNL-SP-0065, HNL-SP-0066 and HNL-SP-0068 have no occasion. For HNL-SP-0067 the unchecked profile of 119 was looked at: he spares himself a few minutes of care, which shows how he works and does not test what comes to a man who puts his whole heart into it.

### V14 page and sequence form

No form row is added. HNL-F-0037, the served dish over about half a page without an eater, is kept in all nine chapters (i0017 P1, i0032 P5, i0044 P4, i0063 P2, i0083 P1, i0098 P3, i0119 P3, i0133 P1, i0147 P4). HNL-F-0004, a belief beside what contradicts it on the facing page, is firm in 121, where the imagined villa faces the tower block (i0068 P5, i0069 P1). HNL-F-0040, what a later page will turn on drawn beside him without remark, is met in 119, where the right sign hangs in the panel in which he declares the shop the wrong one (i0030 P6, i0031 P1), and is near in 125 with the boards at the door (i0127 P4). Pictures that change their value on a later page are argued in [section 12](readings/HNL_V14_DEEP_READING.md#12-words-and-pages) and claim no more than their own places.

### V14 venues

| Venue | Name as shown | Type as page-presented | Reference status | Location markers | Recurrence | Meals |
|---|---|---|---|---|---|---|
| HNL-V-0030 | ラーメン五郎 ("Ramen Gorō"; reading not printed) | ramen shop with a code of regulars | PAGE_NAMED in 109; in 121 only named (i0070 P3) | none recorded | 109, and in 121 as the place to which he wants to take Lee; HNL-Q0015, HNL-Q0016 | HNL-M-0109, HNL-M-0121 |

## V15 records

Witness for every bare locator: HNL-JP-V15-W01. Japanese forms are EXACT_VERIFIED unless a row says otherwise; principles and assertions in English are PARAPHRASE. Venues are recorded as drawn. The arguments are in the [V15 deep reading](readings/HNL_V15_DEEP_READING.md), the dispositions in the [V15 checkpoint](checkpoints/HNL_V15_CHECKPOINT.md). This section holds everything that V15 brings, with the control values, the additions to the cumulative tables, the administrative states and the history row; where a sentence above it says otherwise, the value here is the current one.

| Control | State after V15 | Limit |
|---|---|---|
| Meal and comparison records | 135 | One per chapter; 127 to 135 below |
| Stated-principle records | 73 | 43 GENERAL, 23 KIND, 7 for one meal only |
| Venue records | 30 | No new row; HNL-V-0017 receives a new state |
| Form records | 40 | No new row |
| Patterns | 10 with a number | Five patterns are continued in the [table below](#v15-continuation-of-the-cumulative-tables) |
| Volumes entered | 5 of 5 | V11 to V15 |
| Next free IDs | HNL-M-0136, HNL-SP-0074, HNL-V-0031, HNL-F-0041, HNL-FP-0011, HNL-MR-017, HNL-MH-031 | none used beyond V15 |

### V15 meals

| Meal | Chapter; images | Venue, dishes and prices as printed | Shops and dishes rejected | Eating sequence | Open after the chapter | Links; reading |
|---|---|---|---|---|---|---|
| HNL-M-0127 | 127; i0005–i0020 | 満福食堂 (eating house in a wholesale market, i0010 P6; reading not printed); 親子丼 ("chicken-and-egg bowl"), 850 yen, large rice free, with chicken soup, cold tofu and simmered hijiki (i0012 P4, i0015) | a sushi shop and a soba shop, passed (i0010 P4–P5) | Top of the bowl, about two thirds; white rice with the side dishes and pickles; the rest mixed, soup poured over, eaten at one go (i0016–i0019 P1). Finished, stated (i0019 P2) | the vegetable juice and its supply (i0009 P2) | HNL-SP-0064; [ch. 127](readings/HNL_V15_DEEP_READING.md#ch127-第127話-親子丼の流儀-i0005i0020) |
| HNL-M-0128 | 128; i0021–i0036 | 金叙乃カレー (curry shop; reading not printed); カレーラーメン ("curry ramen"), ¥950 with half rice (i0026 P2); coriander and tandoori chicken as extras at ¥100 and ¥200; chapati ¥160 (i0033 P4) | half rice at ¥170, naan at ¥360 (i0033 P4) | Soup, noodles, toppings, rice; spices of his own into the soup, soup over the rice, chapati in the last soup (i0028–i0034). The end is not drawn | whether the stain comes out | HNL-SP-0003, HNL-SP-0060; [ch. 128](readings/HNL_V15_DEEP_READING.md#ch128-第128話-カレーラーメンの流儀-i0021i0036) |
| HNL-M-0129 | 129; i0039–i0054 | 見井戸食堂 (diner of the butcher's shop 見井戸精肉店; ミート is set below the first three characters, i0044 P1, i0054 P1); 「豚メンチ+牛メンチカツ定食」 ("pork and beef menchi-katsu set", i0048 P1), with pork soup, rice and pickle; no price shown | the station front, without shops (i0039 P3–i0040 P3); the loin cutlet of his first choice (i0045 P4–P5) | In the driver's order: pork plain, cabbage with sauce, pork with ponzu, beef plain, beef with demi-glace, then both in turn (i0049–i0053). The end is not drawn | who paid; the talk at one | HNL-SP-0025; [ch. 129](readings/HNL_V15_DEEP_READING.md#ch129-第129話-メンチカツ定食の流儀-i0039i0054) |
| HNL-M-0130 | 130; i0055–i0070 | マグロ漁場 ("Tuna Fishing Ground", HNL-V-0017); 海鮮丼 ("seafood bowl"), 1,100 yen (i0057 P4). Kawaguchi: マグロ丼 ("tuna bowl"), 750 yen (P3). Takagiri: a boat of raw fish at 3,200 yen (i0068 P5) | none; the tuna bowl was his dish in 13 | Wasabi soy poured over all; prawn, bonito with roe, halfbeak with ginger, squid with sea urchin, each announced aloud against Kawaguchi's bites (i0062–i0067); then in quiet (i0069). The end is not drawn | the loan (i0070 P7) | HNL-C0003, HNL-E-0132, HNL-K-0101; [ch. 130](readings/HNL_V15_DEEP_READING.md#ch130-第130話-海鮮丼の流儀-i0055i0070) |
| HNL-M-0131 | 131; i0073–i0088 | 茶井菜山 (read チャイナサン, i0088 P3), an eating house in an alley of Yokohama's Chinatown; 回鍋肉定食 ("twice-cooked pork set"), 1,200 yen, with spring rolls and almond jelly (i0079 P3); raw eggs free; bill 2,000 yen for large portions of everything (i0086 P3–P6) | large restaurants of the main street (i0075 P2); noodles with the egg (i0079 P1) | Pork and rice, spring roll, pepper, Sichuan pepper and chilli oil on the pork, raw egg over pork and rice (i0082–i0085). The end is not drawn | the visit with everybody (i0088 P4) | HNL-C0005, HNL-K-0108, HNL-D-0168; [ch. 131](readings/HNL_V15_DEEP_READING.md#ch131-第131話-回鍋肉定食の流儀-i0073i0088) |
| HNL-M-0132 | 132; i0089–i0104 | すきやけね (okonomiyaki shop with a counter only); 肉玉そば ("meat, egg and soba"), 900 yen with tax (i0092 P6), named 広島お好み焼き ("Hiroshima okonomiyaki") throughout | ramen, curry, set meals (i0089 P2–P3); more noodles, for a charge, and toppings (i0093 P2, i0094 P5) | From the edge with the spatula, layer by layer, then with mayonnaise (i0100–i0103). Plate with traces (i0103 P4) | what the manager's anger does | HNL-C0001, HNL-SP-0012, HNL-K-0107; [ch. 132](readings/HNL_V15_DEEP_READING.md#ch132-第132話-広島お好み焼きの流儀-i0089i0104) |
| HNL-M-0133 | 133; i0107–i0122 | がんこ こだわり屋 ("The Stubborn Stickler's"), across from a railway station; 生姜焼き定食 ("ginger pork set"), 850 yen (i0113 P4) | none; lunch had been planned for the interchange station (i0110 P1) | Meat, rice, meat, cabbage with mayonnaise, soup, pickle, meat with rice (i0117–i0119). Empty dishes drawn (i0120 P1) | none | HNL-K-0109; [ch. 133](readings/HNL_V15_DEEP_READING.md#ch133-第133話-生姜焼き定食の流儀-i0107i0122) |
| HNL-M-0134 | 134; i0123–i0138 | スパゲのアン, Nagoya; 「ミラカン」 ("Mirakan", spaghetti in thick sauce with meat and vegetables, the most popular item, i0128 P5) with fried prawn 180 yen and fried egg 110 yen (P6); price of the dish not shown | the dishes of the two last trips, remembered (i0124 P1); after the meal bread and coffee, given up (i0137 P2, i0138 P4) | Prawn plain, prawn with sauce, noodles, vegetables, bacon and ham, wiener, mushroom, the egg last (i0130–i0135). Plate empty, stated (i0136 P1) | bread and coffee on the next trip; the trouble with the food company | HNL-E-0133, HNL-SP-0073; [ch. 134](readings/HNL_V15_DEEP_READING.md#ch134-第134話-あんかけスパゲッティの流儀-i0123i0138) |
| HNL-M-0135 | 135; i0139–i0154 | 炭火焼き鳥 じゅーじゅーじゅーしー ("Charcoal-Grilled Chicken, Sizzling and Juicy", i0145 P7); 焼き鳥丼 ("grilled-chicken bowl") with soup and pickles, 800 yen, for both (i0146 P1, P4) | the tuna restaurant of 13 and 130, after a hint; ramen, for the queue; hamburger steak, closed (i0143 P4–i0145 P5); set meals at 1,200 yen (i0146 P1) | Kawaguchi's order alone is shown: chicken, some laid on the lid, liver, pepper, soup, pickles, leek (i0149–i0152). The end is not drawn | none; the salute is denied twice | HNL-E-0134, HNL-E-0135, HNL-D-0162; [ch. 135](readings/HNL_V15_DEEP_READING.md#ch135-第135話-焼き鳥丼の流儀-i0139i0154) |

### V15 chapter comparison

Coded by the [fields above](#record-schemas).

| Meal; ch. | First cause | Shop; dish | Price and time | Aim | Company; family | People in his thoughts | What he says to another | Finish | Credit | Close |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-M-0127; 127 | OTHER_PERSON: Hatakeyama, unasked, at half past ten (i0009 P3) | OTHER_PERSON for the quarter, the shop UNSTATED (i0010 P6); UNSTATED, a mood (i0012 P3–P4) | 850 yen: NO_EFFECT | NONE_NAMED. "I'll eat boldly, too" follows the order (i0014 P5) | Alone; Hatakeyama is sorry not to come (i0009 P5). ABSENT | BELIEF: two newcomers will eat boldly and mock him (i0014 P2–P4), learned at i0020 P1 | NO_CASE: strangers, never addressed. NORM: none | STATED (i0019 P2) | THOUGHT_ONLY | SPOILED_FOR_HIM, weak: his pride in eating like the men falls, the meal stays good (i0020 P1–P2) |
| HNL-M-0128; 128 | DISPLAY: a video (i0022 P4), beside heat and lost strength (i0022 P1–P3) | CIRCUMSTANCE: near a sales call (i0023 P4); OTHER_PERSON, through a recording, as in 111 (i0022 P4) | ¥950: NO_EFFECT; naan DECLINED for its size (i0033 P4) | To win back his strength (i0022 P3): MET by his own word (i0032 P7, i0034 P3), MOOD | Alone. ABSENT | NONE | NO_CASE. NORM: none; the rules are the presenter's | NOT_SHOWN | THOUGHT_ONLY; one word aloud where nobody hears it (i0035 P2) | RESTORED, plain: a stained sleeve, then a rule against despair (i0035 P5–i0036 P3) |
| HNL-M-0129; 129 | OTHER: a plan, lunch before a talk at one (i0040 P2) | OTHER_PERSON: the driver (i0043 P1); OTHER_PERSON (i0045 P5, i0046 P7) | Waiting charge of about 2,000 yen: NO_EFFECT. One o'clock: LIMIT, kept | NONE_NAMED | With the driver, who proposes. ABSENT | NONE | NO_CASE. NORM: none; the rules are the driver's | NOT_SHOWN | NONE; praise goes to the driver (i0050 P1, i0054 P2) | INTACT, weak: puzzled by a pun (i0054 P6) |
| HNL-M-0130; 130 | OCCASION: his own contract (i0055 P2, i0056 P1) | STATED_GROUND: points, and an old annoyance (i0056 P2–P5); STATED_GROUND: the same (i0056 P6) | 1,100 yen: GROUND, by points of which only 235 can be used (i0070 P3). The dearest meal: NO_EFFECT | A reward, in luxury and alone (i0056 P1): MET in the luxury (i0066 P1), MISSED in the solitude (i0058 P3), MOOD. To clear away the old annoyance (i0056 P6): NOT_SHOWN, MOOD | Kawaguchi joins unasked, each to pay for himself (i0058 P3, i0059 P2); Takagiri at another table. ABSENT | BELIEF: Kawaguchi will be galled (i0060 P5, i0062 P3), learned at i0064 P5–i0065 P1 | TOLD: no; an apology for conduct (i0069 P2). NORM: none | NOT_SHOWN | RECEIVED, weak: a cry within the waiter's hearing (i0061 P2) | RESTORED, weak: the quarrel is made up; then the bill (i0069, i0070 P7) |
| HNL-M-0131; 131 | OTHER: the place of the morning's work (i0073 P3) | STATED_GROUND: homely, known from visits with Misae, fair in price (i0075 P2–P5); STATED_GROUND: the free egg, a dish not had there (i0079 P1–P2) | 1,200 yen: NO_EFFECT after a second thought (i0079 P4). Large portion: guessed at 100 to 150 yen, GROUND (i0080 P3) | To eat in Chinatown (i0073 P3): MET, MEAL | Alone. FAMILY: Misae speaks (i0087 P3–i0088 P6) | NONE; the mistake concerns an order | NO_CASE. NORM: none | NOT_SHOWN | RECEIVED, unasked, short (i0086 P2) | SPOILED_FOR_HIM, plain: the bill, then Misae's anger (i0086 P5–i0087 P1, i0088 P5–P6) |
| HNL-M-0132; 132 | OWN_STATE: tired of the usual (i0089 P2–P3) | DISPLAY, for something different (i0089 P3–i0090 P1); STATED_GROUND: the standard dish (i0093 P1) | 900 yen: NO_EFFECT; more noodles, for a charge: DECLINED (i0093 P2, i0094 P5) | Something different (i0089 P3): MET (i0100 P2, i0103 P4), MEAL | Alone. ABSENT | NONE | NO_CASE. NORM: none; a rule said to himself (i0100 P5) | NOT_SHOWN | RECEIVED, unasked, short (i0104 P4) | SPOILED_FOR_ANOTHER, plain: Haruka's relief brings on the manager's rage (i0104 P4) |
| HNL-M-0133; 133 | DISPLAY: a shop and its name (i0110 P2–P5), where lunch had been planned for later | STATED_GROUND: the front, the name, the timetable (i0110 P4–i0111 P2); STATED_GROUND: the most standard dish (i0113 P3) | 850 yen: NO_EFFECT. A train: LIMIT, missed (i0111 P2, i0121 P1) | To eat in that shop, for an old taste (i0110 P5, i0111 P1): MET (i0119 P5, i0120 P3), MEAL | Alone; the owner talks. ABSENT | NONE that he could correct with the person: the owner's talk comes from loneliness (i0122 P4), learned at P5 | TOLD: no; the owner is absent. NORM: none | EMPTY_DRAWN (i0120 P1) | RECEIVED, unasked, answered (i0120 P2) | INTACT, weak: the missed train is made good, a guess fails (i0121 P4–P5, i0122 P5–P6) |
| HNL-M-0134; 134 | OCCASION: a trip to Nagoya (i0125 P1–P2) | UNSTATED (i0126 P1); STATED_GROUND: a favourite of some years (i0125 P2–P5) | Price of the dish NOT_SHOWN. 12:32: GROUND for staying (i0136 P2); the head's order ends it (i0137 P4) | For the dish NONE_NAMED; for coffee to take his ease (i0136 P3): MISSED (i0138 P2), MOOD | Alone. ABSENT | NONE | NO_CASE. NORM: none aloud | EMPTY_DRAWN, STATED (i0136 P1) | THOUGHT_ONLY | SPOILED_FOR_HIM, weak: called back before the coffee, the meal eaten (i0137 P3–i0138 P4) |
| HNL-M-0135; 135 | OCCASION: Kawaguchi's contract (i0140 P1–P2, i0141 P5) | DISPLAY: smell and sign, after three shops fall away (i0143 P4–i0145 P7); DISPLAY: the board (i0146 P1), for Kawaguchi his order (P4) | 800 yen: no ground stated; 1,200 yen: not mentioned (i0146 P1). A queue: LIMIT (i0144 P5) | To celebrate (i0141 P5): MET (i0153 P5–P6), MOOD | With Kawaguchi, whom he treats. ABSENT | NONE printed; every thought is Kawaguchi's | TOLD: what the treat is for (i0141 P5), not why the same dish (i0146 P4). NORM: none | NOT_SHOWN | NONE | INTACT, plain |

**Who begins a lunch.** By the rule of [section 7.2 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#72-who-begins-a-lunch) another person begins it in one chapter of V15, 127. The ruling was written before the notes of the specialist and the reviewers were opened. The occasions of 130, 134 and 135 are no persons, the video of 128 addresses an audience, and in 129 Hiroshi has asked for a stop before the driver offers company. V11 to V15 have none, two, three, three and one: nine in forty-five chapters, and with the sixteen of V01 to V10 twenty-five in all. Without 127 it would be eight, with 128 ten. The semantic checkpoint after V15 has applied the threshold; the result is open (see the totals below).

### V15 stated principles

Left to the meal rows and the reading are the three rules of the presenter in 128 (i0023 P2, i0027 P5, i0036 P4–P5), which come from a screen; the driver's order of eating (129); the hearsay that taxi drivers know good places (i0043 P2); the owner's account of what is ordinary (i0115 P4–i0116 P4); that a tuna bowl and a seafood bowl are both a feast for ordinary folk (i0069 P3), which prescribes nothing beyond the invitation to savour this meal; and Kawaguchi's thought that knowing places to eat is a strength in a salesman (i0142 P4), which touches HNL-SP-0041 from outside. The rule of 132 receives no row of its own, since it is HNL-SP-0012 in other words.

| Principle | As stated; layer | Reach | Commits him to | Conduct on its own occasion | Later occasions | Stance; status | Claims |
|---|---|---|---|---|---|---|---|
| HNL-SP-0073 | People grow by failing again and again, and a superior has to watch over his junior warmly (i0124 P4); thought | GENERAL: people at work | patience with a junior's failures | MIXED: at the next failure he curses Kawaguchi, and leaves at once to help, by order (i0138 P1–P4) | none; in 135 there is no failure | SINCERE; OPEN | HNL-C0004 |

#### Occasions of principles in V15

| Principle | Chapter and locator | What the situation asked | What he did | What the opposite would have been | Said or not |
|---|---|---|---|---|---|
| HNL-SP-0001 | 128, i0022 P2–P3; 130, i0056 P2, i0070 P3; 131, i0080 P2–P4; 132, i0093 P2, i0094 P5 | a body worn out by heat; a dear dish; a large portion offered without a price; more noodles for a charge | chooses a dish to restore himself; counts his points beforehand; guesses the price and agrees; notes the charge and takes the normal amount | eating as usual; going without a count; asking, or declining; taking more | thought in all; APPLIED_UNSTATED, in 131 and 132 weak; the sums of 130 and 131 prove wrong |
| HNL-SP-0003 | 128, i0033 P3–i0034 P2 | the soup of a ramen left when the rice is used up | orders bread for it, since leaving it would be a waste | leaving the soup, as in 3 and 109 | the ground is thought; APPLIED_UNSTATED; the end is not drawn |
| HNL-SP-0012 | 132, i0100 P4–i0101 P2 | a spatula in place of chopsticks | eats with it and calls it his own point to eat as the local people do | asking for chopsticks | said to himself; RECALLED, the first time that he presents it as already his (HNL-R0093) |
| HNL-SP-0022 | 128, i0033 P5; 131, i0079 P2; 132, i0089 P3; 134, i0137 P1 | bread that he may never have eaten; a dish not had in that shop; lunches of the usual kind; a roll that he knows by hearsay | orders it; orders it; looks for something different; means to order it and is called away | rice; a known dish; the usual; coffee alone | said in 132; APPLIED_UNSTATED in the others, in 134 weak |
| HNL-SP-0023 | 135, i0146 P1–P5 | a guest before set meals that cost more than his host's bowl | has him order the same bowl | leaving him the choice, as in 13 | the rule is not stated, and no ground is given; APPLIED_UNSTATED, by an order; its first later occasion |
| HNL-SP-0025 | 134, i0128 P5; 132, i0093 P1; 133, i0113 P3; 129, i0045 P5 | the most popular dish; a standard dish; the same; a speciality that the driver recommends | takes it | another dish | the ground is thought in 132 to 134; APPLIED_UNSTATED, weak in 129, 132 and 133 |
| HNL-SP-0056 | 135, i0150 P3–P4 | a junior who lays chicken on the lid | reproves him, since it will go cold | letting him | said; CONTRADICTED, weak: a consequence is named, and Kawaguchi goes on to enjoy it |
| HNL-SP-0060 | 128, i0032; 131, i0084 P4–i0085 P4; 130, i0062 P5–P6 | a finished soup; a finished dish and free eggs; a dressed bowl | seasons it with spices from the table; adds pepper, Sichuan pepper, chilli oil and the egg; mixes wasabi and soy and pours | eating it as served | not said as a rule; APPLIED_UNSTATED, weak in 130 |
| HNL-SP-0063 | 132, i0092 P6–i0093 P2; 131, i0080 P2–P4; 128, i0026 P1, i0033 P4; 130, i0057 P2; 134, i0127 P1, i0136 P3–P4 | a card; an unclear offer; a card, twice; a card and the terms of the points; a card with a new item | reads it to the end; agrees without asking; finds the chapati on the second reading; reads the card and not the terms; finds the new item after the meal | ordering at once; asking; reading once | not said; APPLIED_UNSTATED in 132, IGNORED in 131, in part in 128, 130 and 134 |
| HNL-SP-0064 | 127, i0018; 128, i0033 P1–i0034 P2 | the remains of three dishes; the remains of soup and rice | mixes them into a last bowl; makes two more courses of them | eating them as they are | not said; APPLIED_UNSTATED; its first later occasions |
| HNL-SP-0070 | 130, i0060 P2, i0067 P4, i0069 P2; 135, i0140 P6, i0146 P4, i0153 P5 | a question about the old lunch, and an apology; a junior who hints, a condition for the order, a congratulation | leaves the question unanswered and keeps the grievance; tells him to say what he wants, gives no reason for the same dish, says what his growth means to him | naming the grievance; giving the reason | IGNORED in 130; in 135 demanded of the other, followed once and once not |
| HNL-SP-0071 | 133, i0112 P5, i0115 P1–i0116 P1 | a name that promises exacting care, and an owner who praises the ordinary | doubts, listens and gives up his idea of the word | keeping to the first idea | thought; APPLIED_UNSTATED, weak |

HNL-SP-0065 to HNL-SP-0069 and HNL-SP-0072 have no occasion. For HNL-SP-0035, that a colleague's trouble once noticed cannot be ignored, 134 was looked at: the head's order leaves him no choice (i0137 P4). For HNL-SP-0071 the guess about two eaters in 127 was looked at; it goes by build and dress and not by age (i0014 P2).

### V15 continuation of the cumulative tables

One line for each principle or pattern concerned, in continuation of the [table above](#continuation-of-the-cumulative-tables).

| Volume | Principle or pattern | Chapters added, with the value of each | Status or count after the volume |
|---|---|---|---|
| V15 | HNL-SP-0001 | Condition weighed: 128. Wallet weighed: 130, by points; 131 and 132, weak | CONTESTED, unchanged |
| V15 | HNL-SP-0003 | For: 128, the soup of a ramen, end not drawn. No difficulty: 127, 133, 134. Not shown: 129, 130, 131, 132, 135 | SUPPORTED where finishing is hard; ramen soup excepted in 3 and 109, not in 128; no decision to leave what was served to him is shown in one hundred and thirty-five chapters |
| V15 | HNL-SP-0012 | For: 132, called his own | SUPPORTED for the customs of a shop (7, 24, 107, 109, 114, 132), LOW to MODERATE |
| V15 | HNL-SP-0022, with HNL-SP-0039 and HNL-SP-0053 | For: 128, 131, 132; 134, weak | SUPPORTED as a taste |
| V15 | HNL-SP-0023 | For: 135, enforced by an order and not stated | OPEN; its first later occasion |
| V15 | HNL-SP-0025 | For: 134; 129, 132 and 133, weak | CONTESTED, unchanged |
| V15 | HNL-SP-0056, with HNL-SP-0030, HNL-SP-0038 and HNL-SP-0043 | Against: 135, weak | CONTESTED, unchanged |
| V15 | HNL-SP-0060 | For: 128, 131; 130, weak | SUPPORTED for his own dishes (80, 86, 91, 99) and for finishing touches to dishes served to him (128, 131), LOW |
| V15 | HNL-SP-0063 | For: 132. In part: 128, 130, 134. Against: 131 | CONTESTED, unchanged |
| V15 | HNL-SP-0064 | For: 127, 128 | OPEN; followed twice without its words |
| V15 | HNL-SP-0070 | Against: 130. Both: 135 | OPEN |
| V15 | HNL-SP-0071 | For: 133, weak | OPEN |
| V15 | HNL-SP-0073 | new; first occasion 134 | OPEN |
| V15 | HNL-FP-0003, last page spoils for him | 131, plain; 127 and 134, weak | 63 |
| V15 | The same, for another person or for the reader only | 132, plain: Haruka; whether the rage reaches his own pleasure is not shown | 10 |
| V15 | Last page restores | 128, plain; 130, weak | 23 |
| V15 | Last page intact | 135, plain; 129 and 133, weak | 39 |
| V15 | Eats alone | 127, 128, 131, 132, 133, 134. In 133 the owner talks with him and does not eat | 98; 129, 130 and 135 are shared |
| V15 | Family | 131, Misae speaks; the children are named | 40 |
| V15 | HNL-FP-0005, overheard talk | 127, weak: two strangers' words end his pride in eating like the men, as in 91. 131 is left out: the praise of other guests confirms his expectation and changes nothing (i0076 P4, i0077 P1) | 16 |
| V15 | Lunch of an earlier chapter recalled | 130 and 135, with printed notes to 13 (i0056 P4, i0143 P5); 135 also recalls 130 (i0143 P6); 132, with one to 114 (i0100 P6); 134, with one to 72 and 78 (i0124 P1) | 17 |

The four values of the last page cover all 135 chapters once: 63, 10, 23 and 39.

### V15 page and sequence form

No form row is added. HNL-F-0037, the served dish over about half a page without an eater, is kept in all nine chapters (i0015 P1, i0028 P1, i0048 P1, i0061 P1, i0081 P1, i0099 P6, i0117 P1, i0129 P1, i0148 P1). HNL-F-0004, a belief beside what contradicts it on the facing page, is firm in 131, where the guess about a large portion of rice faces a tray on which everything has grown (i0080 P3, i0081 P1). It is looser in 128, triumph beside a stained sleeve (i0034 P3, i0035 P5), and in 133, his yes to more talk beside the missed train (i0120 P4, i0121 P1). HNL-F-0040, what a later page will turn on drawn beside him without remark, is near in 131, where a sign for mooncakes hangs in the alley twelve pages before he brings some home (i0075 P3, i0087 P4). That 135 gives Kawaguchi's thoughts alone, and that Haruka's balloons cover his in 132, is argued in [section 13](readings/HNL_V15_DEEP_READING.md#13-words-and-pages) and claims no more than its own chapter.

### V15 venues

No place without a row returns. The state of one row of the [first ledger](HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER.md) changes. Home (HNL-V-0015) is seen in 131 and the firm's building (HNL-V-0024) in 130 and 135.

| Venue | Name as shown | Type as page-presented | Reference status | Location markers | Recurrence | Meals |
|---|---|---|---|---|---|---|
| HNL-V-0017 | マグロ漁場 ("Tuna Fishing Ground"; reading not printed) | restaurant for bowls of raw fish, with tables, a waiter and a till that takes points | PAGE_NAMED (V02; i0056 P1, i0143 P5) | side boards name fishing ports (i0056 P1, i0143 P5) | 13 and 130; in 135 they stop before it and go on. The seafood bowl that he meant to order next time (V02 i0070 P6) is eaten in 130. Prices in 13: 500 and 1,000 yen; in 130: 750 and 1,100; HNL-Q0015, HNL-Q0016 | HNL-M-0013, HNL-M-0130 |

### V15 administrative states and corrections

The rows HNL-MA-005 and HNL-MA-006 are unchanged.

| Administrative ID | State after V15 |
|---|---|
| HNL-MA-001 | V01–V15 INSPECTED |
| HNL-MA-002 | CONFIRMED FOR V01 TO V15 as to format and premise; in ch. 54 the lunch told is not Hiroshi's. Whether the stated rules guide him is answered by HNL-C0001 in the wording of HNL-R0093 and by the chapter on the code in the portrait of Hiroshi; the semantic checkpoint after V15 orders no separate study |
| HNL-MA-003 | CLASSIFIED FOR V07 TO V15: six colour pages of a cover gallery in each, no story (HNL-SRC-04) |
| HNL-MA-004 | VERIFIED FOR V01 TO V15 |

| Corrected record | Old | New, with its ground |
|---|---|---|
| HNL-M-0013 | "will take the seafood bowl next time (i0070 P6); not mentioned in later chapters" | mentioned and carried out in 130, recalled in 135 (i0056 P3–P6, i0059 P4, i0143 P5–P6, i0146 P5) |
| HNL-SP-0023 | without a later occasion | first later occasion 135; the wording in force is that of the first ledger, "a guest does not order something dearer than his senior host" |
| HNL-SP-0060 in 99 (V11 rows) | RESTATED in 99, in the word of 67 | APPLIED_UNSTATED. V11 i0149 P2 says why this bowl looks good and states no rule; only the word ひと手間 ("a little extra trouble") returns from V08 i0068 P2. The wording of HNL-C0001 is not affected |
| HNL-SP-0003, the use in 128 and the test row of V15 | the soup of a ramen left "in 3 and 109" | left in 109. In 3 he says that he usually leaves it because of the salt, and that day he drinks it (V01 i0049 P5). The exception for ramen soup rests on his own word in 3 and on the lunch of 109. Found in the review of the portrait of Hiroshi |

**Totals closed by the semantic checkpoint after V15.** Another person begins the lunch in 25 of 135 chapters, nine of them in V11 to V15 (101, 107, 110, 112, 115, 118, 121, 122, 127). By the threshold fixed after V10 this leaves open whether the increase of V06 to V10 lasted, and the question is closed as not answerable. 114 is not counted: Hiroshi thinks of lunch by himself and then recalls a recommendation (V13 i0089 P3, i0090 P3–P5). Another person settles the restaurant in 2, 13 and 17 chapters of the three blocks of five volumes. This describes how the chapters are built and is no claim about Hiroshi. The purposes of V11 to V13, coded by one analyst from the records, are in [section 7.2](checkpoints/HNL_SEMANTIC_CHECKPOINT_V15.md#72-purposes-and-outcomes). Those who cook or serve hear praise beyond a formula in 27 of 135 chapters. The settled answers to the volume questions of V11 to V15 follow the principal in 44 of 45 chapters and count as no independent confirmation ([section 8.2](checkpoints/HNL_SEMANTIC_CHECKPOINT_V15.md#82-specialists-and-principals)).

### V15 history

| History ID | Date | Operation | Result |
|---|---|---|---|
| HNL-MH-028 | 2026-12-30 | V15 entered | Nine meals, nine comparison rows, one principle, no new venue and one new venue state, no form, 21 lines in the continuation table, four administrative states and two corrections to earlier rows, in the [V15 checkpoint](checkpoints/HNL_V15_CHECKPOINT.md). After the closure review the comparison row of 131 and the paragraph on sayings without a row were completed (`V15/C-76`, `V15/C-80`) |
| HNL-MH-029 | 2026-12-30 | Semantic checkpoint after V15 | One correction (HNL-SP-0060 in 99), HNL-MA-002 brought up to date, totals closed at chapter 135. No other row changes |
| HNL-MH-030 | 2026-12-30 | Closeout | One correction (HNL-SP-0003, the soup of 3). No count changes |
