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
| Meal and comparison records | 117 | One per chapter; 1 to 45 in the first ledger, 46 to 90 in the second, 91 to 117 here |
| Stated-principle records | 68 | 38 GENERAL, 23 KIND, 7 for one meal only |
| Venue records | 29 | As named or shown; no real-world verification by rule |
| Form records | 40 | This digital edition only |
| Patterns | 10 with a number | Five patterns are continued in the table below |
| Volumes entered | 3 of 5 | V11 to V15 |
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

## Channel and update rules

Every claim separates what the page shows, what a participant asserts and what the analyst infers. No record can certify how a dish tastes, whether it is good value or how it is made. A real establishment or product named on the page is recorded in its exact on-page form; it is not looked up, verified, compared with the real business, reviewed or recommended. A stated principle is that person's account; it becomes a demonstrated pattern only when checked conduct supports it, and exceptions stay attached. Patterns start only after recurrence; a familiar food-manga device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether memory of the parent work, an adaptation or outside restaurant knowledge has shaped any meal, venue, principle or form claim, reread stated principles against conduct at their own horizons, and downgrade what the pages do not support.

The rows HNL-MA-001 to HNL-MA-006 are carried forward in the wording of the ledger for V06 to V10, HNL-MA-002 with a new state.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| HNL-MA-001 | No pages, panels, lettering or menu text inspected | V01–V13 INSPECTED; V14–V15 NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| HNL-MA-002 | Episodic format, lunch premise and stated code unverified | CONFIRMED FOR V01 TO V13 as to format and premise; in ch. 54 the lunch told is not Hiroshi's. Whether the stated rules guide him is watched under HNL-C0001 and answered by the code-of-conduct study after V15 | First-volume review confirms, narrows or retires the meal, venue, principle and price/time schemas |
| HNL-MA-003 | Image-count change at volume 07 unexplained | CLASSIFIED FOR V07 TO V13: six colour pages of a cover gallery in each, no story; larger page raster in the same proportions (HNL-SRC-04) | Classify before any volume 07 form record rests on it |
| HNL-MA-004 | Layout, facing pages and colour of the digital edition unverified | VERIFIED FOR V01 TO V13 | Verify before any spread, page-turn or colour claim |
| HNL-MA-005 | Real-world venues, products and dishes not verified externally | SOURCE_SCOPE_LIMIT | Page evidence only; no outside lookup, review or recommendation |
| HNL-MA-006 | Parent work and adaptations not admitted | SOURCE_SCOPE_LIMIT | No external fact or event claim; any expansion separately governed |

## History

| History ID | Date | Operation | Result |
|---|---|---|---|
| HNL-MH-023 | 2026-12-29 | Opened at the semantic checkpoint after V10 | Schemas and state in force entered from the checkpoint; no record of V11 |
| HNL-MH-024 | 2026-12-29 | V11 entered | Nine meals, nine comparison rows, three principles, two venues, one form and nineteen lines in the continuation table, in the [V11 checkpoint](checkpoints/HNL_V11_CHECKPOINT.md) |
| HNL-MH-025 | 2026-12-29 | V12 entered | Nine meals, nine comparison rows, two principles, no venue, no form and 22 lines in the continuation table, in the [V12 checkpoint](checkpoints/HNL_V12_CHECKPOINT.md). After the closure review three rows of occasions gained a chapter, and five entries were corrected (`V12/C-73`, `V12/C-74`, `V12/C-80`, `V12/C-83`, `V12/C-85`) |
| HNL-MH-026 | 2026-12-29 | V13 entered | Nine meals, nine comparison rows, one principle, one venue, no form and 19 lines in the continuation table, in the [V13 checkpoint](checkpoints/HNL_V13_CHECKPOINT.md). After the closure review one comparison row was corrected (`V13/C-70`) |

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
