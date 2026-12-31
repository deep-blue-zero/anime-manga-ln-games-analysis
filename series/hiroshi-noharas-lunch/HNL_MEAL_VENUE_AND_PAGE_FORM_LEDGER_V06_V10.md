---
title: "Style of Hiroshi Nohara's Lunch — meals, venues and page form, V06 to V10"
series: hiroshi-noharas-lunch
artifact_id: HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V06_V10
artifact_type: meal_venue_and_visual_form_ledger
generation: HNL-G1
version: "1.7"
status: canonical
authority_scope: "Meal, comparison, venue, principle, page-form and pattern records for V06 to V10, with the schemas in force and the cumulative tables; closed to later volumes"
source_boundary: "HNL-JP-V06-W01 through HNL-JP-V10-W01; admission state is owned by the entrypoint"
canonical_home: series/hiroshi-noharas-lunch/HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V06_V10.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Meals, venues and page form, V06 to V10

The schemas in force from V11 and all later rows are in [the ledger for V11 to V15](HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V11_V15.md). After the records of the [semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md) this file changes no further; a correction to one of its rows is entered there under the row's ID.

Rows for V01 to V05 are in [the earlier ledger](HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER.md). This file begins with the schemas and the state in force after the [semantic checkpoint after V05](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md). The tables headed "at the end of V05" are not edited after opening; a change stands in the block of its volume. A correction to an earlier row is entered here under that row's ID. Chapter numbers run through (1–9 V01, 10–18 V02, 19–27 V03, 28–36 V04, 37–45 V05), so that a cumulative table can be cut at the end of any volume.

| Control | Current state | Limit |
|---|---|---|
| Meal and comparison records | 90 | One per chapter; 1 to 45 in the earlier ledger, 46 to 90 below |
| Stated-principle records | 62 | 33 GENERAL, 22 KIND, 7 for one meal only |
| Venue records | 26 | As named or shown; no real-world verification by rule |
| Form records | 39 | This digital edition only |
| Patterns | 10 | Four of them closed at the semantic checkpoint after V05 |
| Volumes entered | 5 of 5 | V06 to V10; reviewed by the semantic checkpoint after V10; closed |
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

## V06 records

Witness for every bare locator: HNL-JP-V06-W01. Japanese forms are EXACT_VERIFIED unless a row says otherwise; principles and assertions in English are PARAPHRASE. Venues are recorded as drawn. The arguments are in the [V06 deep reading](readings/HNL_V06_DEEP_READING.md). Every restaurant of V06 is new to the ledger and none is seen in a second chapter, so that no venue row is added; names and prices stand together in [section 15](readings/HNL_V06_DEEP_READING.md#15-depicted-venues-prices-and-credit).

### V06 meals

| Meal | Chapter; images | Venue, dishes and prices as printed | Shops and dishes rejected | Eating sequence | Open after the chapter | Links; reading |
|---|---|---|---|---|---|---|
| HNL-M-0046 | 46; i0005–i0020 | 食堂 昔長良 (diner; reading not printed); さんま定食 ("saury set meal"); no price | none | By a leaflet: upper half, liver and bones aside, lower half, spine out (i0011–i0017), then radish and head. Asserted: rich in fat, clean plate | whether he keeps to the method; what the passengers want | HNL-F-0036; [ch. 46](readings/HNL_V06_DEEP_READING.md#ch46-第46話-サンマ定食の流儀-i0005i0020) |
| HNL-M-0047 | 47; i0021–i0036 | 焼肉 十柔苑 (grill restaurant; reading not printed); タン塩 ("salted tongue"), short rib, loin; no price | none | Tongue turned, then leek; rib long on one side; loin last. Asserted: the best. The dinner of the evening before (i0022–i0033) is not the lunch | whether the others learn what he had wanted | HNL-SP-0056, HNL-C0021; [ch. 47](readings/HNL_V06_DEEP_READING.md#ch47-第47話-焼肉の流儀-i0021i0038) |
| HNL-M-0048 | 48; i0039–i0054 | 山梨郷土料理 ほっこり亭 (Hokkori-tei); ほうとう ("flat noodles in a pot"); no price | four other signs seen, not discussed (i0042 P1–P2) | Broth, noodles, squash, other pieces, broth. Shown: warmth. Asserted: immunity (i0051 P4) | whether he stays well; the arm, loaded again | HNL-SP-0057, HNL-C0021; [ch. 48](readings/HNL_V06_DEEP_READING.md#ch48-第48話-ほうとうの流儀-i0039i0054) |
| HNL-M-0049 | 49; i0055–i0070 | 居酒屋 こじんまり (pub, Kojinmari); 皿うどん ("sara udon"), 650 yen | none; doubts after entering (i0059 P5) | Crisp noodles, ten ingredients, then softened ones and both. Asserted: perfect. The end is not drawn | what the two eat in the evening; whether Kawaguchi hears of the noon meal | HNL-K-0038, HNL-F-0036; [ch. 49](readings/HNL_V06_DEEP_READING.md#ch49-第49話-皿うどんの流儀-i0055i0072) |
| HNL-M-0050 | 50; i0073–i0088 | 徳島ラーメン 阿波の国から ("From the Land of Awa"); ramen, 680 yen; rice free at lunchtime, one raw egg free | extra orders, needless with free rice and egg (i0077 P3–P4) | Soup, noodles, pork, rice; egg broken in midway; second rice; the rest as porridge | he will try the other ways (i0088 P3) | [ch. 50](readings/HNL_V06_DEEP_READING.md#ch50-第50話-徳島ラーメンの流儀-i0073i0088) |
| HNL-M-0051 | 51; i0089–i0104 | いろいろ食堂 ("All-Sorts Diner"); 具だくさんとん汁 ("tonjiru, packed with ingredients"), 150 yen before tax, two bowls; large rice, no price | thirteen main dishes named, fried ones for his mood (i0094 P1–i0095 P5) | First bowl with rice, then pepper; the second, cooled, over the rice | none | HNL-Q0008; [ch. 51](readings/HNL_V06_DEEP_READING.md#ch51-第51話-とん汁定食の流儀-i0089i0106) |
| HNL-M-0052 | 52; i0107–i0122 | stall at a 北海道物産展 (Hokkaido fair); roe bowl, 1,500 yen, pour as much as you like; large rice and sea urchin, 100 yen, waived | restaurant floor; roe at 2,980 yen; bowls at 1,890 to 2,160 yen; Sapporo ramen, postponed | Filled to a mound; roe, then hidden sea urchin, then rice, wolfed. Fullness asserted, bowl not shown | the gift; whether he asks next time | HNL-F-0036; [ch. 52](readings/HNL_V06_DEEP_READING.md#ch52-第52話-イクラ丼の流儀-i0107i0122) |
| HNL-M-0053 | 53; i0123–i0138 | 出来館弁当 (takeaway; reading not printed); 幕の内弁当 ("makunouchi box"), 500 yen on the fifth of each month | none | Opened after a quarrel; item by item, salmon, croquette with curry; interrupted (i0134 P5) | whether he finished; whether Masa keeps his word | HNL-F-0036, HNL-C0021; [ch. 53](readings/HNL_V06_DEEP_READING.md#ch53-第53話-幕の内弁当の流儀-i0123i0138) |
| HNL-M-0054 | 54; i0139–i0154 | おむすび屋さん ("The Omusubi Shop"), once a ramen shop; set of two with radish and tea, 570 yen | none | Haruka's meal: salmon, kombu, radish. Hiroshi only arrives; his lunch is not shown | where she will work; whether he saw her | HNL-E-0078, HNL-E-0079, HNL-F-0036; [ch. 54](readings/HNL_V06_DEEP_READING.md#ch54-第54話-おむすびの流儀-i0139i0154) |

### V06 chapter comparison

Coded by the [fields above](#record-schemas). In 47 the lunch is the meal of the second day; the dinner is named where it counts. In 54 Hiroshi's values stand first and Haruka's follow.

| Meal; ch. | First cause | Shop; dish | Price and time | Aim | Company; family | People in his thoughts | What he says to another | Finish | Credit | Close |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-M-0046; 46 | OTHER: a comic tale in a stranger's book (i0006 P7–P8, i0009 P6) | UNSTATED; STATED_GROUND (i0009 P6–P7) | No price. Early (i0005 P3): NO_EFFECT | Saury (i0009 P7): MET | Alone. ABSENT | NONE; watched without a thought of it (i0020 P6) | ACCOUNT: PART, weak (i0019 P5). NORM: none | EMPTY_DRAWN, the fish (i0019 P2) | RECEIVED, for the leaflet (i0019 P5) | INTACT |
| HNL-M-0047; 47 | OTHER: a grievance from last night's dinner (i0021 P3, i0034 P2) | UNSTATED; STATED_GROUND (i0034 P2) | Expense DECLINED as a ground (i0021 P3). Noon | To clear the feeling (i0021 P3): MET (INFERENCE, HIGH) | Alone; dinner with three. ABSENT | BELIEF, at dinner: two UNTESTED (i0022 P5, i0027 P4); one hedged guess about the colleague, wrong (i0030 P5, i0031 P1–P2) | ACCOUNT: NONE (i0036 P3). NORM: none | NOT_SHOWN | NONE; at dinner THOUGHT_ONLY (i0024 P4) | SPOILED_FOR_HIM, mildly (i0036 P3) |
| HNL-M-0048; 48 | OWN_STATE: an ache taken for fever (i0041 P2–P3) | DISPLAY (i0042 P3–P4); STATED_GROUND (i0041 P5, i0047 P2) | No price. Twenty minutes (i0043 P8): NO_EFFECT | Immunity (i0041 P5): NOT_SHOWN. Warmth (i0042 P2): MET | Alone. ABSENT | SEEN: THREAT (i0044 P6, i0045 P3); credit for strength, unsought (i0054 P4) | ACCOUNT: NONE (i0054 P4). NORM: none | EMPTY_DRAWN (i0052 P1) | NONE | SPOILED_FOR_HIM, mildly (i0054 P4) |
| HNL-M-0049; 49 | NOT_SHOWN for the pub lunch (i0055 P2); DISPLAY for the dish (i0056 P5) | STATED_GROUND (i0057 P2–P3), then awkwardness; STATED_GROUND (i0056 P6) | 650 yen: NO_EFFECT. Time NOT_SHOWN | NONE_NAMED | Alone; evening with Kawaguchi. ABSENT | BELIEF: one BORNE_OUT (i0062 P8), two UNTESTED (i0063 P1, i0064 P2), acts on it | ACCOUNT: NONE (i0070 P5–P6). NORM: none | NOT_SHOWN | THOUGHT_ONLY (i0062 P7, i0069 P1) | INTACT |
| HNL-M-0050; 50 | OTHER_PERSON (i0073 P3–i0075 P6) | OTHER_PERSON; OTHER_PERSON | 680 yen: NO_EFFECT; free rice and egg: GROUND for no more (i0077 P3–P4) | NONE_NAMED | Alone; the client excuses himself (i0076 P1). ABSENT | NONE; looks round before he dances (i0088 P4) | NO_CASE | EMPTY_DRAWN (i0088 P1) | NONE | INTACT |
| HNL-M-0051; 51 | OWN_STATE: hunger without an object (i0089 P2) | STATED_GROUND (i0090 P2); DISPLAY (i0098 P4–P5) | 150 yen: NO_EFFECT. Time: LIMIT (i0098 P2) | The best set meal (i0093 P1): MET, by accident (i0104 P1, P3) | Alone. ABSENT | NONE | NO_CASE | EMPTY_DRAWN, first bowl (i0102 P6) | NONE | INTACT |
| HNL-M-0052; 52 | DISPLAY (i0108 P4, i0114 P1) | DISPLAY; STATED_GROUND (i0115 P1–P2) | Budget: LIMIT (i0111 P7, i0112 P3), then DECLINED (i0115 P2) | NONE_NAMED | Alone; a gift for nobody named (i0111 P5). ABSENT | NONE | NO_CASE | NOT_SHOWN; fullness said (i0122 P2) | NONE | SPOILED_FOR_HIM, mildly (i0122 P3) |
| HNL-M-0053; 53 | DISPLAY: a banner (i0123 P4) | DISPLAY; STATED_GROUND, cheapness (i0124 P1) | 500 yen: GROUND. Time NOT_SHOWN | NONE_NAMED; rest before work after buying (i0125 P2) | Alone. ABSENT | BELIEF: hedged guesses about Masa: the song wrong (i0130 P1), the excuse not refuted (i0127 P3) | NO_CASE; thoughts only | NOT_SHOWN; interrupted (i0134 P5) | NONE | INTACT |
| HNL-M-0054; 54 | NOT_SHOWN. Haruka: OCCASION (i0139 P2–P4) | UNSTATED; UNSTATED. Haruka: DISPLAY; DISPLAY (i0140 P1–P2, i0142 P2) | NOT_SHOWN. Haruka: 570 yen, NO_EFFECT | NONE_NAMED | Haruka alone; Hiroshi enters alone. ABSENT | NOT_SHOWN | NO_CASE | NOT_SHOWN. Haruka: EMPTY_DRAWN, the plate (i0154 P3) | NOT_SHOWN. Haruka: THOUGHT_ONLY | SPOILED_FOR_ANOTHER (i0154 P3) |

### V06 stated principles

Judgements of one dish, plain decisions and vows for one meal are left to the meal rows and the reading. This includes the leaflet's four steps (i0011), the sentence that an old shop means seasoned cooks (i0064 P2), which asks for no act, and the jingle on set meals (i0104 P4).

| Principle | As stated; layer | Reach | Commits him to | Conduct on its own occasion | Later occasions | Stance; status | Claims |
|---|---|---|---|---|---|---|---|
| HNL-SP-0056 | His own private fussiness is never something he can force on other people (i0026 P3); thought | GENERAL by its wording; said of grilling | not pressing his preferences | FOLLOWED: he turns the others' slices at their time (i0032 P6–P7) | ch. 49, evening: CONTRADICTED as worded, since he presses his choice of shop (i0070 P5–P6) | SINCERE; CONTESTED | HNL-C0021 |
| HNL-SP-0057 | Prevention at all times: a mask outdoors, hands washed on coming in (i0040 P2–P4); caption, probably his | GENERAL: health in winter | both acts | mask kept outdoors (i0042 P2–P4, i0052 P6); washing NOT_SHOWN; in the shop the mask yields to regard for others (i0045 P3) | none | SINCERE; OPEN | HNL-C0021 |

#### Occasions of principles in V06

| Principle | Chapter and locator | What the situation asked | What he did | What the opposite would have been | Said or not |
|---|---|---|---|---|---|
| HNL-SP-0001 | 47, i0021 P3 | an expensive lunch alone | dismisses the money for the sake of his mood | choosing by the wallet | not said; CONTRADICTED for the wallet |
| HNL-SP-0001 | 48, i0041 P2–i0042 P4 | an ache before lunch | picks a dish for it, on a wrong reading of the ache | eating as on any day | not said; APPLIED_UNSTATED |
| HNL-SP-0001 | 52, i0112 P3, i0115 P2 | a dear bowl beyond his budget | names the budget and overrules it | keeping to the budget | not said; CONTRADICTED for the wallet |
| HNL-SP-0001 | 53, i0124 P1 | a cheap box on offer | buys it because it is cheap | passing it by | not said; APPLIED_UNSTATED |
| HNL-SP-0039 | 46, i0011 P6; 49, i0056 P6–i0057 P3; 50, i0079 P2–P3 | a new way of eating; a dish rare in a pub; an unknown ramen | tries all three, the third in two stages | habit, or a familiar dish | not said; APPLIED_UNSTATED |
| HNL-SP-0041 | 53, i0125 P2; doubtful | a break before the afternoon's work | chooses a quiet place to refresh himself | a lunch without a thought of work | not said; rest is hardly the use that the rule means |
| HNL-SP-0049 | 48, i0044 P1–P7 | twenty minutes until the pot comes | waits, but cries out inwardly and frets over coat and mask | waiting quietly | not said; IGNORED in manner |
| HNL-SP-0049 | 53, i0126 P4 | a quarrel before the first bite | holds the meal back and watches | eating at once | the act is said, its luxury not; APPLIED_UNSTATED |
| HNL-SP-0056 | 49, i0070 P5–P6 | a junior who would rather go elsewhere | decides for both with a slap on the shoulder | letting Kawaguchi choose, or giving a reason | not said; CONTRADICTED as worded |

HNL-SP-0012 may be followed in 50, where he eats the ramen as a side dish because people in Tokushima do (i0074 P5, i0082 P6); since the advice of one man explains it as well, it is not entered. HNL-SP-0022 would meet the occasions of HNL-SP-0039 here and is not entered twice. HNL-SP-0026 agrees with the lunch of 47 and commits to nothing. HNL-SP-0054, Haruka's rule of service, has no occasion in 54, where she serves nobody. The fourth visit that makes a regular (i0151 P6) is the server's measure beside HNL-SP-0055.

### V06 page and sequence form

| Form | Images | Literal description and feature | Proposed effect; label and confidence | Rival account | Related IDs; reading |
|---|---|---|---|---|---|
| HNL-F-0036 | i0006 P6, i0009 P6, i0020 P6; i0057 P3–P4, i0058 P1, i0070 P3–P7; i0115 P6, i0122 P3; i0124 P5, i0135 P5, i0138 P3; i0140 P3–P4, i0151 P1–P3, i0152 P1, i0153 P4–i0154 P1 | in 46, 49, 52, 53 and 54 the last page repeats an arrangement from earlier in the chapter with the company in it changed. OBSERVATION; as one feature MODERATE | the meal ends beside somebody else's appetite, disappointment, bargain, happiness or decision; INFERENCE LOW to MODERATE | economy (52); a second visit (49); comic escalation (54); in 46 the caption makes the comparison itself | HNL-F-0021; [section 13](readings/HNL_V06_DEEP_READING.md#13-page-form-the-last-page-takes-up-an-earlier-picture) |

## V07 records

Witness for every bare locator: HNL-JP-V07-W01. Japanese forms are EXACT_VERIFIED unless a row says otherwise; principles and assertions in English are PARAPHRASE. Venues are recorded as drawn. The arguments are in the [V07 deep reading](readings/HNL_V07_DEEP_READING.md). Every restaurant of V07 is new to the ledger and none is seen in a second chapter, so that no venue row is added; names and prices stand together in [section 15](readings/HNL_V07_DEEP_READING.md#15-depicted-venues-prices-and-credit).

### V07 meals

| Meal | Chapter; images | Venue, dishes and prices as printed | Shops and dishes rejected | Eating sequence | Open after the chapter | Links; reading |
|---|---|---|---|---|---|---|
| HNL-M-0055 | 55; i0005–i0020 | 龍箱 / DRAGON BOX, counter in a food court; two cartons: half フライド・ライス ("fried rice"), half チャオメン ("chow mein"), オレンジチキン ("orange chicken"), beef with broccoli; tea; no price | other rices and dishes on the boards (i0007–i0008) | Chicken, rice, noodles, broccoli, beef, then all together. Contents of the cartons at the end not shown | why such boxes are used; the reader is told (i0020 P4), Hiroshi is not | HNL-F-0037; [ch. 55](readings/HNL_V07_DEEP_READING.md#ch55-第55話-アメリカ風中華料理の流儀-i0005i0020) |
| HNL-M-0056 | 56; i0021–i0036 | OISHI PHỞ; 鶏肉のフォー・セット ("chicken pho set") with fresh spring rolls and drink, 860 yen | ramen rich in fat and dipping noodles, by their signs (i0021 P3–P4) | Soup, noodles, toppings, rolls, soup. Asserted by the server: tapioca makes the noodles firm (i0035 P4). The end is not drawn | whether he ever tries the drink | HNL-C0021; [ch. 56](readings/HNL_V07_DEEP_READING.md#ch56-第56話-フォーの流儀-i0021i0038) |
| HNL-M-0057 | 57; i0039–i0054 | 台湾料理 双龍園 (reading not printed); ルーロー飯 set with wonton soup and almond jelly, 800 yen | none | Minced and braised pork, egg, soup, jelly; bowl empty (i0051 P4). The bowl holds both meats of the quarrel (i0047) | who paid; the journey to Taiwan | HNL-C0022; [ch. 57](readings/HNL_V07_DEEP_READING.md#ch57-第57話-ルーロー飯の流儀-i0039i0054) |
| HNL-M-0058 | 58; i0055–i0070 | スペイン料理 GRAN FUENTE; マリスコス (seafood paella) for Hiroshi, ベルドゥーラ (vegetable paella) for Kawaguchi; no price | the kinds with chicken and with squid ink, read from the menu (i0056 P2–P4). He takes the kind that he knows, in order to compare (i0056 P7) | Scallop, squid, mussel, up to half of his pan; the other pan comes to him with leftovers and shells (i0068 P1). Both pans seen small on arrival (i0059 P5–P6). The end is not drawn | who pays; the recruit | HNL-SP-0058, HNL-F-0037, HNL-D-0063; [ch. 58](readings/HNL_V07_DEEP_READING.md#ch58-第58話-パエリアの流儀-i0055i0072) |
| HNL-M-0059 | 59; i0073–i0088 | モロッコ料理 Casa blanblan; タジン鍋セット ("tagine set") with rice, salad, mint tea; price cut off | bread and canned coffee, as on the days before (i0076 P4–P5) | Vegetables, rice, chicken, a powder, tea. The salad is not seen eaten | where the server comes from | HNL-E-0082; [ch. 59](readings/HNL_V07_DEEP_READING.md#ch59-第59話-タジン鍋の流儀-i0073i0088) |
| HNL-M-0060 | 60; i0089–i0104 | unnamed British stall at a beer festival; fish and chips, ミルクティー ("milk tea"); no price | beer, for work; alcohol-free beer, for morals (i0093 P5, i0096 P3); the foods of other stalls | Chip, fish with tartare sauce, tea, ketchup, then malt vinegar over everything. Carton closed and thrown away (i0104 P1–P2) | none | HNL-SP-0059; [ch. 60](readings/HNL_V07_DEEP_READING.md#ch60-第60話-フィッシュチップスの流儀-i0089i0106) |
| HNL-M-0061 | 61; i0107–i0122 | unnamed, sign モンゴル料理 ("Mongolian cuisine"); 羊肉うどん ("mutton udon") twice, one plate of ボーズ (steamed dumplings) shared; then three bowls and two plates more; 6,600 yen, reduced to 6,000 | none | Soup, noodles, mutton, cucumber, dumplings; bowl and steamer empty (i0121 P4). The second order is not shown eaten | the wrestler's career; the photograph (i0108 P3) | HNL-P0013, HNL-C0022; [ch. 61](readings/HNL_V07_DEEP_READING.md#ch61-第61話-モンゴル料理の流儀-i0107i0122) |
| HNL-M-0062 | 62; i0123–i0138 | SUSHI ROLL BAR; カリフォルニアロールセット ("California roll set"), 860 yen | none; other rolls read about after ordering (i0130 P5–i0131 P2) | California roll plain, shrimp tempura roll, vegetables and soup, California roll with wasabi soy sauce. The end is not drawn | what the chef's pauses mean (i0129 P6, i0137 P4) | HNL-C0022, HNL-K-0041; [ch. 62](readings/HNL_V07_DEEP_READING.md#ch62-第62話-カリフォルニアロールの流儀-i0123i0138) |
| HNL-M-0063 | 63; i0139–i0154 | インドネシア料理 Bali Bali Jan; ルンダン・セット ("rendang set") with rice, soup, pickles; no price | nasi goreng, chosen first (i0142 P1), dropped for the "world's most delicious" dish (i0142 P6–i0143 P4) | Soup, pickles, rendang alone, then with rice; last mouthful i0151 P5–P6. The secret is read on the telephone, not tasted (i0152) | whose voice speaks last (i0154 P6) | HNL-F-0036, HNL-F-0037; [ch. 63](readings/HNL_V07_DEEP_READING.md#ch63-第63話-ルンダンの流儀-i0139i0154) |

### V07 chapter comparison

Coded by the [fields above](#record-schemas).

| Meal; ch. | First cause | Shop; dish | Price and time | Aim | Company; family | People in his thoughts | What he says to another | Finish | Credit | Close |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-M-0055; 55 | DISPLAY: a carton on a sign (i0006 P1–P2) | STATED_GROUND (i0006 P3); DISPLAY (i0008) | NOT_SHOWN | Food from the box of the films (i0006 P5): MET (i0010 P1–P2) | Alone, at a shared table. ABSENT | BELIEF: a streamer, BORNE_OUT (i0019 P2–P3) | NO_CASE | NOT_SHOWN | NONE | SPOILED_FOR_HIM, weak: a question stays open (i0020 P3) |
| HNL-M-0056; 56 | OWN_STATE: a mood for noodles (i0021 P2) | STATED_GROUND, through the dish; STATED_GROUND (i0023 P1) | 860 yen: NO_EFFECT. Time NOT_SHOWN | Light noodles (i0023 P1): MET (i0029 P8) | Alone. FAMILY in thought (i0024 P6) | BELIEF: hedged, cooks court girls' taste (i0027 P5), wrong for this dish (i0035 P4) | ACCOUNT: PART, weak (i0035 P2, i0036 P1). NORM: none | NOT_SHOWN | FORMULA_ONLY (i0035 P1) | INTACT |
| HNL-M-0057; 57 | OTHER_PERSON (i0040 P1, P4) | OTHER_PERSON; OTHER_PERSON | 800 yen: NO_EFFECT. Time NOT_SHOWN | To try the dish (i0041 P3): MET (i0051 P2) | With Chen and Lin, who propose it. ABSENT | NONE tested | ACCOUNT: PART (i0052 P1–P4). NORM: none; an evaluation (i0052 P4) | EMPTY_DRAWN (i0051 P4) | NONE; the hosts are thanked (i0051 P2) | SPOILED_FOR_HIM, weak: his peace, not the meal (i0054 P4) |
| HNL-M-0058; 58 | NOT_SHOWN; Kawaguchi wants advice (i0057 P4) | UNSTATED; STATED_GROUND (i0056 P6–P7) | NOT_SHOWN | To compare with one eaten before (i0056 P7): NOT_SHOWN | With Kawaguchi, who proposes sharing (i0061 P3). ABSENT | BELIEF: hedged, his trouble, BORNE_OUT (i0057 P5–P6); hedged, he will notice the line, REFUTED (i0065 P5–P6), acts on it | ACCOUNT: PART (i0065 P1, i0069 P4–i0070 P1). NORM: i0069 P4 | NOT_SHOWN | NONE | SPOILED_FOR_HIM (i0070 P1–P3) |
| HNL-M-0059; 59 | OWN_STATE: despair over corrections (i0076 P5–i0077 P1) | STATED_GROUND (i0077 P3); DISPLAY (i0079 P3–P4) | Price NOT_SHOWN. Time DECLINED (i0076 P4–P5) | Something he does not usually eat (i0077 P3): MET (i0082) | Alone. FAMILY: voices, hands (i0074 P5, i0088 P5) | BELIEF: a Moroccan runs it, UNTESTED (i0078 P4). DUTY: set aside knowingly, resumed unprompted (i0077 P1, i0088 P3) | ACCOUNT: NONE, weak (i0074 P5). NORM: none | NOT_SHOWN | NONE | INTACT |
| HNL-M-0060; 60 | DISPLAY: banner and sign (i0089 P4, i0093 P1) | STATED_GROUND (i0090 P2); STATED_GROUND (i0094 P1) | Price NOT_SHOWN. Work: LIMIT on the drink (i0093 P5, i0096 P3) | To try fish and chips (i0094 P1): MET (i0104 P1) | Alone. ABSENT | NONE | NO_CASE | NOT_SHOWN; carton thrown away (i0104 P2) | NONE | INTACT |
| HNL-M-0061; 61 | OCCASION: an overdue lunch hour (i0107 P2) | OTHER_PERSON (i0112 P1–i0113 P1); OTHER_PERSON (i0115 P1–P2) | 6,600 yen, 6,000 paid: NO_EFFECT; a discount is hoped for (i0114 P3). Time ample | To cheer the man (i0114 P1): MET, by another cause (i0121 P3) | With Akushion, invited twice (i0113 P5–P7). ABSENT | BELIEF: his rank, REFUTED (i0110 P3), spoken. Thanks unsought (i0121 P4) | NO_CASE. NORM: none | EMPTY_DRAWN (i0121 P4) | NONE; praise to the wrestler (i0120 P6, i0121 P1) | SPOILED_FOR_HIM: the bill (i0122 P3–P5) |
| HNL-M-0062; 62 | DISPLAY: the board (i0126 P1–P3) | STATED_GROUND; STATED_GROUND (i0126 P3–P4) | 860 yen: GROUND (i0126 P4). Time NOT_SHOWN | Something interesting (i0126 P3): MET (i0133 P6) | Alone. ABSENT | BELIEF: the only Japanese person, REFUTED (i0128 P2–P3); hedged, the chef needs English, REFUTED, acts on it (i0129 P4–P5) | ACCOUNT: PART, weak (i0136 P3–i0137 P6). NORM: none | NOT_SHOWN | RECEIVED, by the chef (i0136 P4, i0137 P4, P6) | SPOILED_FOR_ANOTHER: Haruka (i0138 P4) |
| HNL-M-0063; 63 | OCCASION: a free hour (i0141 P3) | STATED_GROUND on a DISPLAY (i0141 P4–i0142 P1); DISPLAY, then STATED_GROUND (i0142 P6–i0143 P4) | Price NOT_SHOWN. One hour: GROUND for thinking (i0141 P3) | A hint for his plan (i0143 P4): MET in his view (i0153 P1). The best plan (i0143 P5): MISSED (i0154 P5) | Alone. FAMILY in thought (i0140 P4) | BELIEF: hedged, the owner's opinion, REFUTED (i0142 P4, P6). SEEN: HOPE, Misae; not fulfilled (i0140 P4) | ACCOUNT: PART (i0154 P4). NORM: none | NOT_SHOWN | NONE | SPOILED_FOR_HIM (i0154 P5–P6) |

### V07 stated principles

Left to the meal rows and the reading are the choice of a known kind in order to compare (58, i0056 P7), the advice to let another person notice for himself, dropped in the same chapter (i0065 P1), and the caption against long simmering, whose voice is open (63, i0154 P6).

| Principle | As stated; layer | Reach | Commits him to | Conduct on its own occasion | Later occasions | Stance; status | Claims |
|---|---|---|---|---|---|---|---|
| HNL-SP-0058 | In sharing food and in sharing work alike, the spirit of sharing is what matters (i0069 P4); spoken to Kawaguchi | GENERAL: meals and work | dividing fairly | FOLLOWED as to the half that he leaves (i0066 P1); grudging as to sharing at all (i0061 P4) | ch. 61 APPLIED_UNSTATED (i0115 P3) | UNRESOLVED: said in irritation and in his own cause; OPEN | HNL-C0004 |
| HNL-SP-0059 | With work to follow, a salaried worker's morals forbid even an alcohol-free beer (i0096 P3); thought, hedged as a feeling | GENERAL: lunch on a working day | no beer of either kind | FOLLOWED: milk tea instead (i0097 P5) | none. Earlier conduct against it: ch. 24 (V03 i0102 P3), with a meeting to come (V03 i0101 P1) | SINCERE; CONTESTED | none |

#### Occasions of principles in V07

HNL-SP-0039 is entered only where newness is itself the printed reason. HNL-SP-0049 is entered only where he words the wait.

| Principle | Chapter and locator | What the situation asked | What he did | What the opposite would have been | Said or not |
|---|---|---|---|---|---|
| HNL-SP-0001 | 62, i0126 P4 | a lunch set seen outside | weighs the price and whether it will fill him | going in without a thought of either | the grounds are said, the rule is not; APPLIED_UNSTATED |
| HNL-SP-0025 | 55, i0008 P3 | dishes to choose, one marked as the most popular | takes that one first | choosing by another ground | not said; APPLIED_UNSTATED |
| HNL-SP-0032 | 60, i0093 P5 | beer all round and food that goes with it | gives it up, for work and not because it is lunch | one glass | not said; APPLIED_UNSTATED |
| HNL-SP-0039 | 59, i0077 P3; 63, i0143 P3–P4 | a wish for something unusual; an unknown dish | takes the unknown dish both times | bread at the desk; nasi goreng | not said; APPLIED_UNSTATED |
| HNL-SP-0039 | 58, i0056 P6–P7 | four kinds of paella, one of them familiar to him | takes the known kind, for comparison | trying a new kind, as Kawaguchi does | the opposite ground is said; IGNORED |
| HNL-SP-0041 | 63, i0141 P3, i0143 P5 | a free hour and a plan not begun | eats in order to find the plan, and calls this his way | a lunch without a thought of work | the resolve is said, the rule is not; APPLIED_UNSTATED, in vain (i0154 P5) |
| HNL-SP-0041 | 59, i0077 P1 | a report due the same day | goes out to forget the work | working at the table or at the desk | the escape is said; CONTRADICTED |
| HNL-SP-0049 | 59, i0086 P2–P3; 62, i0130 P1–P3 | two minutes until the tea; the wait for the food | fills it with an imagined journey; reads the menu against his nerves | waiting quietly | not said; IGNORED |
| HNL-SP-0049 | 63, i0145 P1–P5 | the wait for the food, the telephone at hand | leaves the telephone alone and waits with closed eyes, in order to find the secret by taste | looking the dish up | the act is said, for another reason; APPLIED_UNSTATED |
| HNL-SP-0058 | 61, i0115 P3 | a guest who says that he is full | shares one plate with him | a plate for himself alone | not said; APPLIED_UNSTATED |

HNL-SP-0022 would meet the occasions of HNL-SP-0039 here and is not entered twice.

### V07 page and sequence form

| Form | Images | Literal description and feature | Proposed effect; label and confidence | Rival account | Related IDs; reading |
|---|---|---|---|---|---|
| HNL-F-0037 | i0011 P5, i0028 P2, i0047 P1, i0060 P1, i0082 P1, i0099 P1, i0116 P1, i0132 P1, i0148 P1; put to other use i0068 P1, i0147 P7–i0148 P2 | the served dish of every chapter has a picture across the whole width of the panels, about half of the page or more, with no eater in it; from 57 on it fills the upper half and runs off the upper edge of the paper. OBSERVATION HIGH | it promises a treat; 58 puts leftovers there and 63 a lump that he cannot make out. INFERENCE MODERATE for 58, LOW to MODERATE for 63. It does not set an exceptional meal apart from a routine one: 56 and 61 are alike (MODERATE) | a fixed layout that saves work; it explains the constancy and not the leftovers | HNL-F-0002, HNL-F-0012, HNL-F-0017; [section 14](readings/HNL_V07_DEEP_READING.md#14-page-form-half-a-page-for-every-dish) |

HNL-F-0036, a last page that repeats an earlier picture in changed company, recurs in 63 only (i0140 P5, i0154 P2–P4).

## V08 records

Witness for every bare locator: HNL-JP-V08-W01. Japanese forms are EXACT_VERIFIED unless a row says otherwise; principles and assertions in English are PARAPHRASE. Venues are recorded as drawn. The arguments are in the [V08 deep reading](readings/HNL_V08_DEEP_READING.md). Every restaurant of V08 is new to the ledger and none is seen in a second chapter, so that no venue row is added; names and prices stand together in [section 15](readings/HNL_V08_DEEP_READING.md#15-depicted-venues-prices-and-credit). The shop of 43 (HNL-V-0025) is mentioned in 65 as gone (i0022 P3).

### V08 meals

| Meal | Chapter; images | Venue, dishes and prices as printed | Shops and dishes rejected | Eating sequence | Open after the chapter | Links; reading |
|---|---|---|---|---|---|---|
| HNL-M-0064 | 64; i0005–i0020 | unnamed eatery in Kokura; サバのぬか炊き定食 (mackerel simmered with rice bran), 700 yen | none aloud; ginger pork on the same board (i0011 P4) | Soup, fish, rice; fish and sauce on the rice; radish, pickles. Bowl empty (i0019 P1). The commentary, not Hiroshi, links dish and hangover (i0019 P4) | which of the two is right about the sweet | HNL-D-0077, HNL-SP-0003; [ch. 64](readings/HNL_V08_DEEP_READING.md#ch64-第64話-ぬか炊き定食の流儀-i0005i0020) |
| HNL-M-0065 | 65; i0021–i0038 | 沖縄ハイサイ食堂 (Okinawan); フーチャンプルー定食 (stir-fried wheat gluten) with a side of goya; no price | Okinawa soba and goya chanpuru, both sold out (i0026 P4–i0027 P3) | Fu, vegetables, rice, goya by turns, then all in one bowl with chilli seasoning (i0033 P1). Bowl empty (i0035 P6). His mixing is not drawn | whether he ever eats the soba; the son's soup | HNL-P0014, HNL-D-0081; [ch. 65](readings/HNL_V08_DEEP_READING.md#ch65-第65話-チャンプルー定食の流儀-i0021i0038) |
| HNL-M-0066 | 66; i0039–i0054 | 仙台 牛タン専門店 (beef tongue); six slices 1,600 yen, eight 2,000, ten 2,400, before tax | the larger portions, without a word (i0043 P5–i0044 P3) | Tongue plain, on barley rice, with chilli miso; oxtail and miso kept for later (i0047 P5, i0052 P4). The end is not drawn | whether Misae learns of the cards | HNL-K-0046; [ch. 66](readings/HNL_V08_DEEP_READING.md#ch66-第66話-牛タン定食の流儀-i0039i0054) |
| HNL-M-0067 | 67; i0055–i0070 | unnamed, banner 湘南しらす; 湘南しらす丼定食 (bowl with raw and boiled shirasu), 1,300 yen | bowls with one kind only, 950 and 870 yen (i0059 P1–P2) | Raw and boiled fish by turns; a lesson on boiling with slides (i0066–i0067); the bowl again. The end is not drawn | how a fish came onto the suit | HNL-SP-0060, HNL-F-0038; [ch. 67](readings/HNL_V08_DEEP_READING.md#ch67-第67話-しらす丼定食の流儀-i0055i0072) |
| HNL-M-0068 | 68; i0073–i0088 | 宮崎ふるさと食堂 (Miyazaki); チキン南蛮定食 (chicken nanban) twice; no price | none; he asks for the regular's choice (i0077 P3–P5) | Chicken, rice, soup, spinach, chicken. The crunch in the sauce is pickled radish, said by Akasaka after three wrong guesses (i0085 P1–P4) | the business with Akasaka | HNL-C0023; [ch. 68](readings/HNL_V08_DEEP_READING.md#ch68-第68話-チキン南蛮定食の流儀-i0073i0088) |
| HNL-M-0069 | 69; i0089–i0104 | 居酒屋 新潟の味 (Niigata); へぎそば定食 (soba bound with seaweed) twice, 980 yen each | none; grilled fish on the board | Noodles plain, with spring onion and mustard, tempura, burdock, noodles. Neither drinks; the superior next door does | who informed those above; who paid for the sake | HNL-F-0038, HNL-D-0083; [ch. 69](readings/HNL_V08_DEEP_READING.md#ch69-第69話-へぎそば定食の流儀-i0089i0106) |
| HNL-M-0070 | 70; i0107–i0122 | 京の馳走 みやこや (Kyoto); おばんざい定食 with eight small dishes, 1,000 yen; an evening there before | none; the board names one lunch | Fish, rice, daikon, fern, pumpkin; four more dishes named by her voice alone (i0119 P5–P7). Eaten up in haste; the end is not drawn | where Miyako comes from | HNL-F-0038; [ch. 70](readings/HNL_V08_DEEP_READING.md#ch70-第70話-おばんざい定食の流儀-i0107i0122) |
| HNL-M-0071 | 71; i0123–i0138 | 藁焼き カツオたたき亭 (straw-seared bonito); 塩たたき定食 (with salt), seven slices, 1,300 yen with tax | ten slices, 1,500 yen; the kind with sauce | Bonito with salt, with wasabi, with ponzu, rice, soup. His terms for the taste are those of the waitress (i0128 P4, i0132 P1–P2) | whether he keeps his resolve | HNL-E-0089; [ch. 71](readings/HNL_V08_DEEP_READING.md#ch71-第71話-カツオのたたき定食の流儀-i0123i0138) |
| HNL-M-0072 | 72; i0139–i0154 | unnamed, curtain 鰻 ("eel"); ひつまぶし定食 (grilled eel on rice) twice, two raw eggs; no price | miso cutlet, chicken wings, two noodle dishes of Nagoya, for Kawaguchi's sake (i0142 P1–P3) | Hiroshi: plain, with condiments, with broth, with egg. Kawaguchi: broth at once, mashed tofu, eel without rice, egg. The end is not drawn | what was said at the client's | HNL-E-0092, HNL-D-0073, HNL-K-0050; [ch. 72](readings/HNL_V08_DEEP_READING.md#ch72-第72話-ひつまぶし定食の流儀-i0139i0154) |

### V08 chapter comparison

Coded by the [fields above](#record-schemas).

| Meal; ch. | First cause | Shop; dish | Price and time | Aim | Company; family | People in his thoughts | What he says to another | Finish | Credit | Close |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-M-0064; 64 | OWN_STATE: hangover, no breakfast (i0007 P2–P4) | DISPLAY (i0011 P3); STATED_GROUND (i0011 P4–P5) | 700 yen: NO_EFFECT. 10:32: GROUND for eating on the way | Something gentle on the stomach (i0011 P5): MET (i0015 P5, i0019 P3) | Alone. FAMILY: Misae (i0020 P5–P6) | DUTY: the present, FORGOTTEN; bought at once when he remembers (i0020 P2–P3) | ACCOUNT: PART, weak (i0020 P6). NORM: none | EMPTY_DRAWN, STATED (i0019 P1–P2); PRESSED | NONE | SPOILED_FOR_HIM: the present (i0020 P6) |
| HNL-M-0065; 65 | OCCASION: a meeting is over (i0021 P3) | STATED_GROUND (i0022 P3–P5); CIRCUMSTANCE (i0026 P4–i0028 P3) | Price NOT_SHOWN. Closing time 13:30: LIMIT, just kept | The soba with the old owner's soup (i0026 P4): MISSED | Alone. ABSENT | BELIEF: whose shop, REFUTED, spoken (i0025 P6, i0026 P1). SEEN: THREAT, the stare (i0034 P2) | ACCOUNT: PART, weak (i0034 P5, i0035 P5). NORM: none | EMPTY_DRAWN (i0035 P6) | RECEIVED, for size and bite (i0034 P5, i0035 P5) | INTACT |
| HNL-M-0066; 66 | OTHER: an old wish, released by found money (i0040 P1–P2, i0042 P4) | STATED_GROUND (i0040 P1–P2); STATED_GROUND | 1,600 yen: GROUND for the smallest size, by inference. Time NOT_SHOWN | To eat here at last (i0039 P3): MET. To pay by card: MISSED (i0044 P1) | Alone. FAMILY: Misae, both children (i0040–i0042, i0054) | NONE | ACCOUNT: NONE, a false reason (i0054 P3). NORM: none | NOT_SHOWN | THOUGHT_ONLY, weak | SPOILED_FOR_HIM: the second find is a telephone card (i0054 P7) |
| HNL-M-0067; 67 | OWN_STATE: a heavy heart (i0056 P3–P4) | STATED_GROUND (i0057 P8); STATED_GROUND (i0060 P1) | 1,300 yen: GROUND (i0060 P1). Time NOT_SHOWN | To forget work and recover (i0057 P8): MET | Alone. ABSENT | NONE firm. Praise unsought (i0070 P6) | ACCOUNT: PART (i0067 P8). NORM: none | NOT_SHOWN | RECEIVED for the explanation; THOUGHT_ONLY for the food (i0068 P2) | RESTORED: a client joins (i0070) |
| HNL-M-0068; 68 | OCCASION: a client not understood (i0074 P2–P3) | OTHER_PERSON (i0074 P4); OTHER_PERSON (i0077 P3–P5) | NOT_SHOWN | To settle the business (i0074 P2): MISSED (i0077 P2) | With Akasaka, invited by Hiroshi. ABSENT | BELIEF: a man of the city, REFUTED (i0079 P6, i0088 P1); loves his home, BORNE_OUT (i0079 P6); livelier, BORNE_OUT, spoken (i0086 P6) | ACCOUNT: PART (i0086 P6). NORM: asked for, to a client (i0086 P5) | NOT_SHOWN | THOUGHT_ONLY (i0083–i0085) | INTACT |
| HNL-M-0069; 69 | OTHER_PERSON: Kawaguchi (i0089 P3–i0090 P2) | OTHER_PERSON (i0089 P2); OTHER_PERSON | 980 yen: NO_EFFECT. Time NOT_SHOWN | NONE_NAMED | With Kawaguchi, who proposes it. FAMILY, named in a threat (i0102 P5–P7) | BELIEF: he has heard us, BORNE_OUT (i0100 P5); hedged, Kusaka unwilling, acts on it (i0099 P4, i0101 P4) | ACCOUNT: PART to Maruuchi (i0101 P1–P2), NONE to Kawaguchi (i0104 P3). NORM: to a superior, dared | STATED (i0098 P1) | THOUGHT_ONLY; praise to Kawaguchi (i0098 P1) | RESTORED: the threat lifts (i0104 P3–P5) |
| HNL-M-0070; 70 | OTHER_PERSON: the invitation (i0115 P4–P5) | OTHER_PERSON; CIRCUMSTANCE, one lunch only (i0116 P2) | 1,000 yen: NO_EFFECT. Time NO_EFFECT | NONE_NAMED | Alone; the evening before with the department head. FAMILY, named by others (i0109 P2, i0121 P2) | BELIEF: she wants him gone, acts on it (i0121 P6), UNTESTED | ACCOUNT: PART, an excuse (i0121 P1). NORM: none; one is spoken to him (i0121 P2) | NOT_SHOWN; PRESSED | RECEIVED for variety (i0117 P2) and, as an excuse, for taste (i0121 P1) | SPOILED_FOR_HIM: her voice (i0122 P4–P6) |
| HNL-M-0071; 71 | OWN_STATE: dejection (i0123 P2–P3) | STATED_GROUND (i0124 P3); STATED_GROUND | 1,300 yen: noticed and overruled (i0124 P3), NO_EFFECT. Time NO_EFFECT | New spirits (i0123 P3, i0124 P3): MET (i0138 P2) | Alone. ABSENT | NONE about anybody present | ACCOUNT: PART, his object left out (i0138 P2–P3). NORM: none | STATED (i0138 P2) | RECEIVED, by manager and waitress (i0134 P3, i0138 P2) | SPOILED_FOR_ANOTHER: Haruka (i0138 P4–P5) |
| HNL-M-0072; 72 | OCCASION: lunch before an apology (i0139 P3, i0141 P1–P2) | STATED_GROUND (i0141 P4, i0142 P2–P3); STATED_GROUND (i0143 P1) | No figure; a high price: GROUND in its favour (i0142 P3). One o'clock: NO_EFFECT | To ease Kawaguchi's tension (i0141 P2, i0142 P2): MET (i0154 P2) | With Kawaguchi, whom he invites. ABSENT | BELIEF: the tension has gone, BORNE_OUT (i0154 P2). DUTY: KEPT_IN_MIND (i0142 P2, i0149 P3) | ACCOUNT: PART (i0154 P2). NORM: twice to Kawaguchi (i0145 P4, i0149 P4) | NOT_SHOWN | NONE; praise to Kawaguchi for the egg (i0153 P3) | SPOILED_FOR_HIM: the apology fails (i0154 P4–P5) |

### V08 stated principles

Left to the meal rows and the reading are the vows of 69 and 71, which name a quality and a resolve and no act that could be checked (i0104 P5, i0138 P3); the advice to act just as one is, given when asked (68, i0086 P5); the freedom to eat in any order, which binds no act of his (72, i0149 P4); and the eating of local food when one is there (67, i0060 P3; 72, i0141 P4), which concerns one meal each time.

| Principle | As stated; layer | Reach | Commits him to | Conduct on its own occasion | Later occasions | Stance; status | Claims |
|---|---|---|---|---|---|---|---|
| HNL-SP-0060 | A little extra trouble matters (i0068 P2); thought, after the shopkeeper's words (i0065 P2) | GENERAL: food and, at once, his own work (i0068 P3) | taking that trouble | FOLLOWED the same afternoon with a video and a laugh (i0068 P5–P6); he gives it the credit with "maybe" (i0069 P4) | none; in 68 and 69 trouble taken by cooks passes without the word | SINCERE; OPEN | HNL-Q0004 |

#### Occasions of principles in V08

HNL-SP-0039 is entered only where newness is itself the printed reason, hence not for 64 and 69.

| Principle | Chapter and locator | What the situation asked | What he did | What the opposite would have been | Said or not |
|---|---|---|---|---|---|
| HNL-SP-0001 | 64, i0011 P5; 66, i0040 P2, i0044 P3 | a hangover; a dear restaurant | weighs his stomach; weighs his purse and takes the smallest portion | choosing without a thought of either | the grounds are said or shown, the rule is not; APPLIED_UNSTATED |
| HNL-SP-0001 | 71, i0124 P3 | a price above the usual | notices it and goes in, for the sake of his spirits | a cheaper lunch | said; weighed and overruled |
| HNL-SP-0003 | 64, i0014 P1–P3, i0019 P1–P2 | a giant helping on a weak stomach; he thinks of leaving some | finishes it and notices afterwards | leaving rice | not said; APPLIED_UNSTATED |
| HNL-SP-0039 | 71, i0129 P1 | a first straw-seared bonito | looks forward to it because it is his first | doubt, or the kind he knows | the reason is said to the waitress; APPLIED_UNSTATED |
| HNL-SP-0041 | 67, i0057 P8, then i0068 P3 | calls to come after a bad morning | goes in to forget work; then takes a method from the lunch into it | a lunch without any use for work | the escape is said, later the use; CONTRADICTED, then APPLIED_UNSTATED |
| HNL-SP-0041 | 68, i0074 P2–P3; 72, i0141 P2 | an unclear client; a frightened junior before an apology | makes lunch the means, both times | eating first and working afterwards | the aim is said, the rule is not; APPLIED_UNSTATED, in vain in 68 (i0077 P2), with ill result in 72 (i0154 P5) |
| HNL-SP-0056 | 72, i0144 P5–i0145 P4 | a silent junior before an unknown dish | teaches him the order of eating unasked | letting him begin, or asking | not said; CONTRADICTED |
| HNL-SP-0056 | 72, i0149 P3–P4, i0153 P4 | the junior eats against the order | says that everyone may eat in his own order, first as a pretext; later believes it | finishing the reproof | the same thought in other words; RESTATED |
| HNL-SP-0059 | 69, i0100 P1 | sake at midday beside him, with work to follow | objects to it and drinks none; no cup is offered to him | drinking with his superior | the objection is said, the rule is not; APPLIED_UNSTATED, weak |

HNL-SP-0032 covers the same moment as HNL-SP-0059 in 69 and is not entered twice. HNL-SP-0058 has no occasion of Hiroshi's: the egg of 72 is Kawaguchi's to share.

### V08 page and sequence form

| Form | Images | Literal description and feature | Proposed effect; label and confidence | Rival account | Related IDs; reading |
|---|---|---|---|---|---|
| HNL-F-0038 | i0091 P1, i0091 P4, i0098 P4–P5, i0100 P2–P5, i0101 P2; beside it i0064 P2–P5, i0118–i0120 P3 | 69: words of abuse stand over a panel without people, which shows a lattice and the edge of a ceiling; seven pages later the lattice opens and the man abused is behind it, and he quotes what was said before the meal. OBSERVATION HIGH | the reader has looked at the listener's hiding place without knowing it. INFERENCE MODERATE. In 67 and 70 a hearer or speaker outside the picture returns in person | empty corners with voices are frequent in V08 and save work (for example i0012 P6, i0115 P5); that holds elsewhere and does not explain the lattice | HNL-M-0067, HNL-M-0069, HNL-M-0070; [section 14](readings/HNL_V08_DEEP_READING.md#14-page-form-the-empty-wall) |

HNL-F-0037, the served dish over about half a page without an eater, is kept in all nine chapters (i0013 P1, i0029 P1, i0046 P1, i0061 P1, i0081 P1, i0093 P1, i0117 P1, i0130 P1, i0146 P4). In 65 the guest's own bowl receives the same picture (i0033 P1). HNL-F-0036, a last page that repeats an earlier picture in changed company, recurs in 69 (i0091 P1, i0104 P3). In 72 an earlier picture returns with the same two men in a changed mood (i0140 P4, i0154 P4), which is near and not the form.

## V09 records

Witness for every bare locator: HNL-JP-V09-W01. Japanese forms are EXACT_VERIFIED unless a row says otherwise; principles and assertions in English are PARAPHRASE. Venues are recorded as drawn. The arguments are in the [V09 deep reading](readings/HNL_V09_DEEP_READING.md). Every restaurant of V09 is new to the ledger and none is seen in a second chapter, so that no venue row is added; names and prices stand together in [section 15](readings/HNL_V09_DEEP_READING.md#15-depicted-venues-prices-and-credit). The eel restaurant of 72 is mentioned in 78 as the last lunch in Nagoya (i0091 P3).

### V09 meals

| Meal | Chapter; images | Venue, dishes and prices as printed | Shops and dishes rejected | Eating sequence | Open after the chapter | Links; reading |
|---|---|---|---|---|---|---|
| HNL-M-0073 | 73; i0005–i0020 | unnamed, banner 西安名物 ビャンビャン麺; ヨウポー麺 (biang biang noodles with hot oil), 850 yen | none | Mixing fails, then succeeds little by little with the spoon (i0014–i0015); noodles folded in and bitten off, vegetables, roast pork, the cooking water against the chilli (i0017 P1–P6). The end is not drawn | whether the two learn who taught him | HNL-K-0051; [ch. 73](readings/HNL_V09_DEEP_READING.md#ch73-第73話-ビャンビャン麺の流儀-i0005i0020) |
| HNL-M-0074 | 74; i0021–i0036 | 街のスパゲティ屋; アラビアータスパゲティ twice; no price | none | Plain, with Tabasco, with habanero, with ジョロキア ("jolokia") sauce; praised aloud each time, in thought too hot from the Tabasco on (i0028 P1). Plate empty (i0036 P1) | what the point at issue is; what the last look means | HNL-K-0052, HNL-SP-0041; [ch. 74](readings/HNL_V09_DEEP_READING.md#ch74-第74話-アラビアータの流儀-i0021i0036) |
| HNL-M-0075 | 75; i0039–i0054 | board そば処, Morioka; わんこそば, eaten by three; no price | none | Plain, then with leek, wasabi and seaweed, radish with mushrooms, chicken, yam (i0047 P7–i0048 P10). From sixty-three to seventy bowls against his will (i0053 P5–P6); Ginga fifty-five, Ichiaku forty | why Ginga did not say that he knew; which plan was adopted | HNL-SP-0061, HNL-K-0053; [ch. 75](readings/HNL_V09_DEEP_READING.md#ch75-第75話-わんこそばの流儀-i0039i0054) |
| HNL-M-0076 | 76; i0055–i0070 | in a story, the week before: 郷土料理 武蔵野うどん near Ōmiya; 肉汁うどん (udon with meat broth), medium size; no price. On the day itself カレーうどん (curry udon), known from a caption | the diner at the station (i0060–i0061 P1) | Told over pictures: thick noodles dipped in broth, pork, leek, fried tofu; the telling stops before the end (i0066 P5). The curry udon is not shown | where and with whom he eats the curry udon | HNL-C0024, HNL-F-0036; [ch. 76](readings/HNL_V09_DEEP_READING.md#ch76-第76話-武蔵野うどんの流儀-i0055i0070) |
| HNL-M-0077 | 77; i0073–i0088 | food truck, banner 焼きビーフン; 福建風焼きビーフン (Fujian style), 850 yen; a leaf-wrapped rice parcel as a present | restaurants with queues; a rice ball (i0074 P2–P7); three other kinds, 850 and 950 yen | Noodles alone, with meat and vegetables, from the half on with sauce (i0082 P3–i0084 P6). Container empty after about ten minutes (i0085 P2); one bite of the rice sticks in his throat | why the manager gave the noodles up | HNL-K-0054; [ch. 77](readings/HNL_V09_DEEP_READING.md#ch77-第77話-焼きビーフンの流儀-i0073i0088) |
| HNL-M-0078 | 78; i0089–i0104 | sign きしめん専…, Nagoya; 味噌煮込みきしめん with rice and pickles, twice; no price | hitsumabushi, eaten the last time (i0091 P3); three dishes on the board | Hiroshi: broth, noodles, the ingredients, rice, egg. Kawaguchi: from the lid as a plate, then rice into the broth (i0098 P3, i0101 P1). The end is not drawn | whether Hiroshi is scolded; whether Kawaguchi watched | HNL-E-0093, HNL-D-0085, HNL-K-0055; [ch. 78](readings/HNL_V09_DEEP_READING.md#ch78-第78話-味噌煮込みきしめんの流儀-i0089i0104) |
| HNL-M-0079 | 79; i0107–i0122 | stall, curtain ラーメン; もやしそば (bean-sprout noodles) with salt, 500 yen | the miso flavour, regretted later (i0122 P5) | Soup, sprouts with noodles, sprouts, noodles; the hidden spice named after a hint. Bowl empty (i0120 P3). Asserted by the keeper and confirmed by the guest: crunch from the morning harvest, soup made to cling (i0115 P3, i0116 P1) | whether the keeper misses his wife | HNL-K-0056; [ch. 79](readings/HNL_V09_DEEP_READING.md#ch79-第79話-もやしそばの流儀-i0107i0122) |
| HNL-M-0080 | 80; i0123–i0138 | home; そうめん (sōmen), then four versions named ひろし流 ("Hiroshi style"): Chinese, Korean, "ethnic", Italian | none; the dish is set for him | With sauce, with ginger and myoga (i0130–i0131), then one version to a page (i0133–i0136). Broken off by the telephone (i0137 P1–P2). Noodles are probably left (i0138 P4, MODERATE) | who clears up | HNL-C0024, HNL-D-0093; [ch. 80](readings/HNL_V09_DEEP_READING.md#ch80-第80話-そうめんの流儀-i0123i0138) |
| HNL-M-0081 | 81; i0139–i0154 | 給食が食べられるお店 (school lunch); ソフト麺 with curry soup 480 yen, 揚げパン (fried bread) 300, 冷凍みかん (frozen mandarin) 280, milk with coffee powder 380 | curry and rice, a bread roll, stew, punch, fried whale (i0143–i0144) | The slab of noodles cut crosswise and loosened in the soup, bread, milk stirred with a finger, mandarin (i0146–i0150). All but the mandarin finished at i0150 P1 | why he goes in on this day; whether the voucher is ever used | HNL-E-0096, HNL-K-0058; [ch. 81](readings/HNL_V09_DEEP_READING.md#ch81-第81話-ソフト麺の流儀-i0139i0154) |

### V09 chapter comparison

Coded by the [fields above](#record-schemas).

| Meal; ch. | First cause | Shop; dish | Price and time | Aim | Company; family | People in his thoughts | What he says to another | Finish | Credit | Close |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-M-0073; 73 | OWN_STATE: a mood for Chinese food and noodles (i0005 P2–P3) | STATED_GROUND, after a banner (i0006 P1–P6); the same | 850 yen: NO_EFFECT (i0018 P1). Time NOT_SHOWN | NONE_NAMED | Alone. ABSENT | BELIEF: the two will not know the dish, weak, REFUTED (i0020 P3–P5) | ACCOUNT: NONE (i0020 P6). NORM: none | NOT_SHOWN | THOUGHT_ONLY for the taste; the sound of the beating is praised to the waitress (i0011 P1) | SPOILED_FOR_HIM: the news is none, and the boast fails (i0020 P4–P7) |
| HNL-M-0074; 74 | OTHER_PERSON: Shinagawa's invitation (i0023 P1) | OTHER_PERSON (i0023 P3–P5); OTHER_PERSON (i0024 P3) | Price NOT_SHOWN. Noon: NO_EFFECT | To go along with him (i0024 P3): MET | With Shinagawa, who proposes it. ABSENT | BELIEF: anger, acts on it, REFUTED (i0034 P1–P3, i0035 P2). SEEN: THREAT (i0031 P4, i0032 P4). DUTY: the warning, KEPT_IN_MIND, weak (i0029 P3) | ACCOUNT: NONE (i0028 P1–P2, i0031 P5). NORM: none | EMPTY_DRAWN (i0036 P1); PRESSED | NONE; praise to Shinagawa for his choice (i0027 P2) | SPOILED_FOR_HIM, weak: the look returns (i0036 P5) |
| HNL-M-0075; 75 | OTHER_PERSON: Ginga proposes lunch (i0041 P4) | OTHER_PERSON; OTHER_PERSON (i0042 P3–P4) | NOT_SHOWN | To speak as soon as they are in the shop (i0041 P5): MISSED | With Ginga and Ichiaku. ABSENT | BELIEF: they do not know, acts on it, REFUTED (i0041 P1, i0054 P1). DUTY: NONE; the people concerned are at the table | ACCOUNT: PART (i0049 P2–P4). NORM: none | STATED (i0053 P7); PRESSED | THOUGHT_ONLY for the waitress's skill (i0051 P6); praise of the dish to Ginga, who asks | RESTORED: a plan is adopted (i0054 P5) |
| HNL-M-0076; 76 | The told lunch: OCCASION (i0060). The later one: OTHER_PERSON (i0070 P3–P5) | DISPLAY (i0061 P1); DISPLAY, the most popular (i0062 P1) | Price NOT_SHOWN. Ten minutes in a queue: NO_EFFECT | NONE_NAMED | Alone; the talk has company. ABSENT | BELIEF: the two are drawn in, hedged, BORNE_OUT (i0067 P1–P2). A hope for the effect of his story is not counted as SEEN | NO_CASE by the rule: the ground is first shown in the telling, which is complete (i0059 P2–i0066 P5). NORM: none | NOT_SHOWN | FORMULA_ONLY | SPOILED_FOR_HIM, weak: his success as a teller is lost (i0068 P1–P2, i0070 P5) |
| HNL-M-0077; 77 | OCCASION: forty minutes between two appointments (i0073 P3–P4) | STATED_GROUND (i0075 P7, i0076 P2); OTHER_PERSON (i0077 P2–P3) | 850 yen: NO_EFFECT. Time: GROUND and LIMIT (i0076 P2, i0081 P2) | A quick lunch (i0073 P4): MET (i0087 P6) | Alone. ABSENT | BELIEF: a talkative, scatterbrained man, BORNE_OUT (i0079 P3, i0080 P2–P6). DUTY: KEPT_IN_MIND (i0076 P5, i0081 P2) | ACCOUNT: PART, weak (i0087 P5). NORM: none | EMPTY_DRAWN (i0085 P2); PRESSED | FORMULA_ONLY, although he is asked (i0087 P2) | SPOILED_FOR_HIM, weak, on a later day: the noodles are gone (i0088 P5) |
| HNL-M-0078; 78 | OTHER_PERSON: Kawaguchi's tension (i0091 P2) | OTHER_PERSON; OTHER_PERSON (i0092 P1, P6) | Price NOT_SHOWN. Time: NO_EFFECT | To loosen Kawaguchi (i0091 P2): MET, and overshot (i0101 P3–i0102 P2) | With Kawaguchi, whom he takes along. FAMILY, in words (i0104 P4) | BELIEF: elated too far, acts on it, BORNE_OUT (i0102 P1–P2); why he chose the dish, hedged, UNTESTED (i0093 P5). DUTY: KEPT_IN_MIND (i0093 P5) | ACCOUNT: PART, and the lack is noticed (i0102 P2–i0103 P2). NORM: none unasked; a definition when asked (i0104 P1–P4) | NOT_SHOWN | THOUGHT_ONLY (i0099 P2); praise to Kawaguchi (i0094 P2, i0101 P3) | SPOILED_FOR_HIM: the deal is lost (i0103 P4, i0104 P5) |
| HNL-M-0079; 79 | OTHER_PERSON: Kawaguchi's cup noodles (i0107 P4–i0108 P1) | STATED_GROUND, after a chance meeting (i0108 P4); STATED_GROUND for the flavour (i0110 P3) | 500 yen: NO_EFFECT on the choice; it lowers what he expects (i0109 P6). Half past twelve: NO_EFFECT | To eat ramen (i0107 P3): MET. Something to talk about (i0108 P4): MET (i0122 P2–P4) | Alone. ABSENT | BELIEF: a sad loss, REFUTED (i0119 P5, i0121 P5) | ACCOUNT: PART for the ramen (i0117 P1), NONE for the emotion (i0120 P2–P4). NORM: none | EMPTY_DRAWN (i0120 P3) | RECEIVED, with its reason (i0117 P1) | SPOILED_FOR_HIM: the emotion, then the missed flavour (i0121 P6, i0122 P5) |
| HNL-M-0080; 80 | OTHER_PERSON: Misae's order (i0124 P5) | CIRCUMSTANCE: alone at home (i0124 P4); OTHER_PERSON, later his own ideas (i0132 P5) | Price NOT_SHOWN. One o'clock: LIMIT (i0124 P2, i0137 P2) | Set by another, to eat up all of it: not met as drawn (i0138 P4). Of his own NONE_NAMED | Alone. FAMILY, by voice (i0138) | BELIEF: she will tire of the leeks, UNTESTED (i0125 P6). Fear of discovery is not counted as SEEN (i0126 P6). DUTY: the meeting, FORGOTTEN by inference; he connects at once (i0137 P1–P2) | ACCOUNT: FULL or PART to Kawaguchi (i0137 P5); PART, then NONE to Misae (i0138 P5–P6). NORM: none | INTERRUPTED (i0137 P2) | NONE; Misae's salad is named to nobody (i0136 P2) | SPOILED_FOR_HIM; also for Misae (i0138 P4–P6) |
| HNL-M-0081; 81 | OTHER: a standing longing for the old days (i0139 P2) | STATED_GROUND (i0139 P2, i0140 P1); STATED_GROUND, weak (i0143 P5–P6) | 480, 300, 280 and 380 yen: NO_EFFECT. Time: NO_EFFECT | To be a child again (i0140 P1): MET (i0147 P6, i0151 P3) | Alone; Haruka watches, then plays with him. ABSENT | BELIEF: he will not lose to her, REFUTED (i0152 P2, i0153 P7–P8). Shame without an observer is not counted as SEEN (i0139 P3, i0154 P5) | ACCOUNT: PART, generously FULL (i0151 P3–P4). NORM: none | EMPTY_DRAWN, STATED (i0150 P1) | RECEIVED, weak: for the memory more than for the food (i0151 P3–P4) | SPOILED_FOR_HIM: shame (i0154 P5); also for Haruka (i0154 P4) |

### V09 stated principles

Left to the meal rows and the reading are the definition of a professional, given when asked and naming a quality (78, i0104 P3–P4); the maxims on the black cards of 78, which have no speaker (i0090 P2, i0102 P5, i0103 P5); the pleasure in being undecided, also on a card (i0091 P8); and the teacher's rule of eating in a triangle, which Hiroshi only recalls (81, i0149 P1).

| Principle | As stated; layer | Reach | Commits him to | Conduct on its own occasion | Later occasions | Stance; status | Claims |
|---|---|---|---|---|---|---|---|
| HNL-SP-0061 | The longer the gap, the harder it gets to say (i0041 P5); thought | GENERAL: bad news | saying it early | IGNORED: he keeps silent when nothing stands in the way (i0052 P4–P7) and speaks after seventy bowls | 80, below | SINCERE; OPEN | HNL-Q0004, HNL-Q0015 |

#### Occasions of principles in V09

HNL-SP-0022 covers the same moments as HNL-SP-0039 in 73 and 76 and is not entered twice.

| Principle | Chapter and locator | What the situation asked | What he did | What the opposite would have been | Said or not |
|---|---|---|---|---|---|
| HNL-SP-0003 | 74, i0035 P4, i0036 P1 | a plate that hurts him and that he no longer wants | finishes it | leaving it | not said; APPLIED_UNSTATED, weak, since he also fears to offend |
| HNL-SP-0025 | 76, i0062 P1; 77, i0077 P2–P3 | a menu full of unknown dishes; no time to choose | takes the one marked, or named to him, as the most popular | another one | in 76 the ground is said; APPLIED_UNSTATED, in 77 weak, since haste decides |
| HNL-SP-0039 | 73, i0006 P3–P6, i0017 P6; 76, i0061 P1 | an unknown dish at a shop front | goes in because he does not know it | passing on, or the kind he knows | the ground is thought or told; APPLIED_UNSTATED |
| HNL-SP-0041 | 74, i0024 P3; 78, i0091 P2 | a touchy partner; a downcast junior before an apology | makes the lunch the means, both times | eating as he likes | the aim is said or thought, the rule is not; APPLIED_UNSTATED, with gain in 74 (i0036 P2), aim met and deal lost in 78 (i0103 P4) |
| HNL-SP-0041 | 75, i0041 P5, i0052 P5–P7 | bad news for a client at a lunch that he has not chosen | means to use it at once, then uses a contest | saying nothing until afterwards, or before it | the aim is thought; APPLIED_UNSTATED, late |
| HNL-SP-0056 | 78, i0093 P4–P5, i0101 P2–P3 | a junior who orders a hot, slow dish and tips his rice into the broth | keeps the first objection back and praises the second act | a reproof | not said; APPLIED_UNSTATED; the praise has a purpose as well |
| HNL-SP-0060 | 80, i0129 P5, then i0133–i0136 | a chore at home | spares himself the serving dish, then takes much trouble for pleasure | the reverse each time | not said; IGNORED, then APPLIED_UNSTATED, weak |
| HNL-SP-0061 | 80, i0126 P6, i0138 P6 | damage to Misae's leeks | hides it and does not mention it when she scolds him | telling her | not said; IGNORED; she finds out and scolds him again |

HNL-SP-0003 has no occasion in 75, where the rule of the house requires an empty bowl, nor in 80, where the telephone and the meeting break off the meal. In 79 the trouble taken by a cook is praised in other words than those of HNL-SP-0060.

### V09 page and sequence form

| Form | Images | Literal description and feature | Proposed effect; label and confidence | Rival account | Related IDs; reading |
|---|---|---|---|---|---|
| HNL-F-0039 | 74: i0029 P6, i0034 P1, i0035 P2, i0036 P5. 80: i0130 P1, i0138 P4 | Different events of one chapter are drawn alike, closely in 74 and loosely in 80. 74: Shinagawa's face with eyes and brows as one black bar, four times, with nothing added, then with a vein and a rumbling, then with sweat, then with nothing. 80: the table from a high angle at full width without an eater, first close and in order, then from further off and crowded. OBSERVATION HIGH | the reader compares the events before the text does, or instead of it. INFERENCE MODERATE | economy; black eyes and tables from above are stock drawings of the series | HNL-C0012, HNL-C0024, HNL-M-0074, HNL-M-0080; [section 14](readings/HNL_V09_DEEP_READING.md#14-page-form-different-events-drawn-alike) |

A near case is the pair of 75, whose welcome and whose new plans stand before the same burst lines and receive the same shocked answer (i0040 P3–P4, i0054 P3–P4); the text makes the comparison itself. The two shocks of 79 (i0111 P9, i0121 P6) belong to HNL-C0012. HNL-F-0036, a last page that repeats an earlier picture in changed company, recurs in 73 (i0019 P2, i0020 P7) and 76 (i0067 P2, i0070 P5). HNL-F-0037, the served dish over about half a page without an eater, is kept in all nine chapters (i0013 P1, i0025 P2, i0062 P3, i0081 P5, i0095 P1, i0113 P1, i0130 P1, i0145 P1), in 75 for the condiments only (i0045 P1). HNL-F-0038 is not met; the empty wall of 76 with Hiroshi's noises and the empty corner of 75 with the calls of the servers (i0067 P5, i0053 P2, P6) hide no listener.

## V10 records

Witness for every bare locator: HNL-JP-V10-W01. Japanese forms are EXACT_VERIFIED unless a row says otherwise; principles and assertions in English are PARAPHRASE. Venues are recorded as drawn. The arguments are in the [V10 deep reading](readings/HNL_V10_DEEP_READING.md). Names and prices stand together in [section 15](readings/HNL_V10_DEEP_READING.md#15-depicted-venues-prices-and-credit). One place returns, the coffee shop of 6 and 18. The semantic checkpoint after V10 has reviewed these records; its rows stand [below](#semantic-checkpoint-records-after-v10).

### V10 meals

| Meal | Chapter; images | Venue, dishes and prices as printed | Shops and dishes rejected | Eating sequence | Open after the chapter | Links; reading |
|---|---|---|---|---|---|---|
| HNL-M-0082 | 82; i0005–i0020 | レストラン BOOKS ("Restaurant BOOKS") in a library; シュクメルリ (shkmeruli) with rice and salad, 780 yen | udon with a fritter 680, spaghetti with meat sauce 700, beef curry 700 yen (i0008 P3–P5) | Chicken and garlic sauce first, then with rice; at half the rice the dish is put over the rest (i0013 P2–i0015 P6). All plates empty (i0016 P1) | what the client makes of the greeting | HNL-C0025, HNL-K-0059; [ch. 82](readings/HNL_V10_DEEP_READING.md#ch82-第82話-シュクメルリの流儀-i0005i0020) |
| HNL-M-0083 | 83; i0021–i0036 | やまおく食堂 ("Deep-in-the-Mountains Eatery"), Gunma; もつ煮定食 (offal-stew set), 730 yen; 焼きまんじゅう (grilled buns), free | other set meals and noodles, from 600 yen (i0026 P2, P4) | Offal, konjac, leek, rice, soup, tofu, pickles, chilli powder, at last the rice in the broth (i0030 P2–i0032 P5). Bowl empty (i0033 P1). The buns are not eaten on the page | how the card came into his jacket | HNL-C0022, HNL-K-0060; [ch. 83](readings/HNL_V10_DEEP_READING.md#ch83-第83話-もつ煮定食の流儀-i0021i0036) |
| HNL-M-0084 | 84; i0039–i0054 | ビリビリヤーニー (Biri-Biriyānī); biryani sets, Hiroshi with chicken and iced chai, Kawaguchi with mutton and lassi; no price seen | curry, which is not on the menu (i0042 P1) | Rice alone, chicken, then with the yoghurt sauce; spices one after another (i0050 P2–i0052 P3). The end is not drawn | who pays; whether Kawaguchi was serious | HNL-E-0100, HNL-SP-0022, HNL-SP-0041; [ch. 84](readings/HNL_V10_DEEP_READING.md#ch84-第84話-ビリヤニの流儀-i0039i0054) |
| HNL-M-0085 | 85; i0055–i0070 | staff room of さくふわ製菓 ("Sakufuwa Confectionery"); 油麩丼 (rice bowl with fried gluten in egg), miso soup, pickles; no price | none; the lunch is given | Gluten, its skin, its soft inside, with egg and rice, soup, leaves and red ginger (i0064 P1–i0066 P4). Bowl empty (i0067 P1) | how Sakurai decided; whether the dealings are resumed | HNL-C0025, HNL-E-0104, HNL-K-0063; [ch. 85](readings/HNL_V10_DEEP_READING.md#ch85-第85話-油麩丼の流儀-i0055i0070) |
| HNL-M-0086 | 86; i0073–i0088 | COFFEE サンフラワー ("Coffee Sunflower"); ムサカ (moussaka) with bread and coffee, no price; at home a gratin with bacon and broccoli, announced as moussaka | napolitan and pilaf in the window (i0073 P3) | The two sauces, aubergine, potato, browned cheese, then on bread (i0084 P1–i0086 P4). The end is not drawn. The dinner is praised and not shown being eaten | whether Misae hears the reason | HNL-V-0007, HNL-E-0103, HNL-K-0062, HNL-K-0064; [ch. 86](readings/HNL_V10_DEEP_READING.md#ch86-第86話-ムサカの流儀-i0073i0088) |
| HNL-M-0087 | 87; i0089–i0104 | stall from Yamaguchi at 九州物産展 ("Kyushu Products Fair"); 瓦そば (noodles on a roof tile), 890 yen | ramen and chicken dishes of the other stalls, which all tempt him (i0095 P1) | Noodles with the scorched bits, with beef and egg, lemon and chilli radish, yuzu pepper paste (i0097 P4–i0099 P6). Broken off by the mascot (i0100 P1) | whether he finishes and pays; the lotus root | HNL-C0025, HNL-SP-0025; [ch. 87](readings/HNL_V10_DEEP_READING.md#ch87-第87話-瓦そばの流儀-i0089i0104) |
| HNL-M-0088 | 88; i0107–i0122 | 食の間 ("Food Room") of おもしろからくり忍者屋敷 ("Fun Trick Ninja House"), outskirts of Iga; トンテキ定食 (thick pork steak set), 980 yen; admission 500 yen | a grander ninja house in town (i0108 P5); five other specialities of Mie (i0114 P3) | The joined meat is cut as instructed; a slice touched to the rice, the browned fat, cabbage, rice with sauce, soup, pickles (i0116 P4–i0118 P4). The end is not drawn | whether the brothers descend from ninja | HNL-C0022, HNL-K-0065; [ch. 88](readings/HNL_V10_DEEP_READING.md#ch88-第88話-トンテキの流儀-i0107i0122) |
| HNL-M-0089 | 89; i0123–i0138 | 洋食屋エガオ亭 ("Western-Style Restaurant Smile"); シシリアンライス (Sicilian rice), twice; no price | none; the chairman orders | Beef, onion and rice, then the lettuce, then the tomato (i0136 P2–P6). Nearly empty (i0138 P5) | the terms of the event; who pays | HNL-SP-0062, HNL-K-0066; [ch. 89](readings/HNL_V10_DEEP_READING.md#ch89-第89話-シシリアンライスの流儀-i0123i0138) |
| HNL-M-0090 | 90; i0139–i0154 | food truck in a park; バインミー (bánh mì), 550 yen: ham with liver paste, shrimp with avocado; family set of five, 2,500 yen | beef bowl 1,500 yen, eel bowl 1,800, 1,500 and 1,200 yen (i0142 P1–P2) | Hiroshi: ham and pickled vegetables, then liver paste, coriander and fish sauce (i0148 P4–i0149 P4). Kawaguchi: three, one of them bought for Hiroshi (i0152 P2–P3) | what becomes of the five sandwiches and of the film | HNL-E-0101, HNL-E-0105, HNL-K-0067 to HNL-K-0069; [ch. 90](readings/HNL_V10_DEEP_READING.md#ch90-第90話-バインミーの流儀-i0139i0154) |

### V10 chapter comparison

Coded by the [fields above](#record-schemas).

| Meal; ch. | First cause | Shop; dish | Price and time | Aim | Company; family | People in his thoughts | What he says to another | Finish | Credit | Close |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-M-0082; 82 | OCCASION: noon (i0007 P5); for the dish DISPLAY, a poster (i0008 P6–P8) | CIRCUMSTANCE: attached to the library (i0007 P6); STATED_GROUND: rarity (i0009 P3) | 780 yen: NO_EFFECT. Noon: GROUND for stopping | To try a dish unknown to him (i0009 P3): MET (i0016 P1) | Alone. ABSENT | BELIEF: the client's country, acts on it, REFUTED (i0020 P4–P7). DUTY: the report, FORGOTTEN, weak; acts at once (i0018 P5–i0019 P3) | ACCOUNT: NONE, and the lack is noticed (i0020 P6). NORM: none | EMPTY_DRAWN, STATED (i0016 P1) | NONE; the librarian is praised in thought (i0017 P4, i0019 P5) | SPOILED_FOR_HIM: his role as expert (i0020 P7) |
| HNL-M-0083; 83 | OTHER: a storm (i0024 P3–P4) | CIRCUMSTANCE; OTHER_PERSON: the hostess (i0026 P4, i0028 P1–P4) | 730 yen: NO_EFFECT. The bus missed: GROUND for the walk | Shelter and a rest (i0024 P4): MET | Alone. ABSENT | BELIEF: impressions of fright, admitted with doubt, REFUTED (i0035 P1, P4). DUTY: the client, KEPT_IN_MIND, weak (i0036 P2) | ACCOUNT: NONE; she supplies another ground (i0033 P8–i0034 P1). NORM: none | EMPTY_DRAWN (i0033 P1) | RECEIVED, when asked (i0033 P2) | RESTORED (i0036 P3–P7) |
| HNL-M-0084; 84 | OCCASION: the hour (i0039 P2) | STATED_GROUND: the front (i0040 P1); CIRCUMSTANCE: no curry, already seated (i0042 P1–P3) | Price NOT_SHOWN. Time: NO_EFFECT | Curry (i0039 P3): MISSED. To enjoy the rare dish (i0043 P1): MET | With Kawaguchi; both want it. ABSENT | BELIEF: a sales pitch, REFUTED (i0053 P2–P3). DUTY: the next client, KEPT_IN_MIND, weak (i0046 P3) | ACCOUNT: PART (i0054 P6). NORM: i0043 P3, to Kawaguchi | NOT_SHOWN | THOUGHT_ONLY (i0051 P7) | SPOILED_FOR_HIM, weak: his junior applies elsewhere (i0053 P4) |
| HNL-M-0085; 85 | OTHER_PERSON: Sakurai invites him (i0059 P4) | OTHER_PERSON; OTHER_PERSON (i0060 P5) | Price NOT_SHOWN. Time: NO_EFFECT | NONE_NAMED | With Sakurai and her staff, who propose it. ABSENT | BELIEF: good people, BORNE_OUT (i0060 P3, i0065 P6) | ACCOUNT: PART (i0056 P5, i0068 P3). NORM: i0069 P1, to Sakurai | EMPTY_DRAWN (i0067 P1) | RECEIVED, when asked, then more (i0067 P2–P3) | SPOILED_FOR_HIM, weak, a month later: his firm gains nothing (i0070 P5) |
| HNL-M-0086; 86 | DISPLAY: a card in the window (i0073 P4–i0074 P2) | UNSTATED: known to him; DISPLAY, under a wrong name (i0074 P1–P2) | NOT_SHOWN | NONE_NAMED | Alone at the counter. FAMILY, at dinner (i0088) | BELIEF: deaf or forgetful, acts on it; an employee; REFUTED (i0075 P5–i0076 P3) | ACCOUNT: PART to the cooks (i0087 P2); NONE to Misae, and she notices (i0088 P3–P4). NORM: none | NOT_SHOWN | RECEIVED, when asked (i0087 P2) | SPOILED_FOR_HIM, weak: the name of his dish (i0088 P5) |
| HNL-M-0087; 87 | OCCASION: noon in the building (i0090 P1) | CIRCUMSTANCE; UNSTATED: his face lights up at the tile (i0094 P3–P4) | 890 yen: NO_EFFECT. Noon: GROUND | NONE_NAMED | Alone; the wearer sits down beside him and does not eat. FAMILY, in thought (i0090 P3) | BELIEF: the mascot appeals in earnest, weak, BORNE_OUT (i0091 P1, i0101 P3) | ACCOUNT: PART (i0102 P5–i0103 P1), NONE for the taste (i0100 P2). NORM: none | INTERRUPTED (i0100 P1) | RECEIVED, by the mascot, when asked (i0100 P2) | RESTORED: the stall sells, they say (i0104 P5–P6) |
| HNL-M-0088; 88 | OCCASION: work is done (i0107 P2) | OTHER_PERSON: the attendant fetches him in (i0109 P1–P5); STATED_GROUND: rarity (i0114 P3) | 980 and 500 yen: NO_EFFECT. Time NOT_SHOWN | NONE_NAMED for the meal | Alone. FAMILY: Shinnosuke (i0108 P3, i0121 P2) | BELIEF: one man, speaks on it, REFUTED for the reader (i0110 P4, i0121 P5, i0122 P2–P5) | ACCOUNT: PART (i0121 P5). NORM: none | NOT_SHOWN | THOUGHT_ONLY; the show is praised aloud (i0121 P5) | INTACT |
| HNL-M-0089; 89 | OTHER_PERSON: the chairman (i0133 P1–P2) | OTHER_PERSON; OTHER_PERSON (i0134 P2, P4) | Price NOT_SHOWN. Noon: GROUND, for the chairman | NONE_NAMED | With the chairman, who proposes it. ABSENT | BELIEF: gangsters, acts on it, REFUTED (i0125 P4, i0138 P3). SEEN: none | ACCOUNT: NONE (i0134 P4, i0137 P2). NORM: none | STATED; EMPTY_DRAWN, nearly (i0137 P2, i0138 P5) | NONE to the cook; the host is told (i0137 P2) | RESTORED (i0138 P3–P5) |
| HNL-M-0090; 90 | OTHER_PERSON: Kawaguchi calls in the promise (i0140 P2) | OTHER_PERSON (i0143 P3), with the price as his own ground (P5); DISPLAY: the kind marked standard (i0145 P2) | 550 yen: GROUND. Time NOT_SHOWN | NONE_NAMED | With Kawaguchi, who proposes the place. ABSENT | BELIEF: a connoisseur's pose, REFUTED for the reader (i0145 P7); greed, a question, half (i0152 P5) | ACCOUNT: PART (i0150 P1, P4), NONE for the price (i0143 P5). NORM: none | NOT_SHOWN | NONE from him | SPOILED_FOR_HIM: money, five sandwiches, the film (i0154 P4) |

### V10 stated principles

Left to the meal rows and the reading are the doctrine of the morning in 82, taken back the same afternoon (i0006 P3, i0019 P5); the boast of going forward on any road (83, i0023 P8); the ground that one cannot leave once seated (84, i0042 P3); the statement that every tradition is new at first, which commits him to nothing (85, i0068 P5); and the norm to protect a traditional taste, which is addressed to Sakurai's trade and is entered under HNL-C0004 (i0069 P1).

| Principle | As stated; layer | Reach | Commits him to | Conduct on its own occasion | Later occasions | Stance; status | Claims |
|---|---|---|---|---|---|---|---|
| HNL-SP-0062 | From now on he will ask properly about clients beforehand (i0138 P5); reported in a box that names him | GENERAL: work with clients | asking before a first visit | none; it follows the harm | none | SINCERE; OPEN | HNL-Q0004 |

#### Occasions of principles in V10

HNL-SP-0022 covers the same moments as HNL-SP-0039 in 82, 86 and 88 and is not entered twice.

| Principle | Chapter and locator | What the situation asked | What he did | What the opposite would have been | Said or not |
|---|---|---|---|---|---|
| HNL-SP-0022 | 84, i0042 P5, i0043 P3, i0050 P1 | no curry, an unknown dish, an unwilling junior | first looks for the curry in it, then tells Kawaguchi that new things are important, then keeps to it | leaving, or complaining | said, in nearly the words of 11; RESTATED, without a sign that it is an old rule |
| HNL-SP-0025 | 83, i0026 P4; 87, i0095 P1–P5; 90, i0145 P2 | a dish that everybody orders; a stall that nobody visits; three unknown kinds | takes the first after an explanation; takes the dish nobody orders; takes the kind marked standard | another dish each time | not said; APPLIED_UNSTATED, weak, in 83 and 90; CONTRADICTED in 87 |
| HNL-SP-0039 | 82, i0009 P3; 86, i0074 P2; 88, i0114 P3 | an unknown or new dish beside known ones | takes it because it is rare or new | the udon, the napolitan, a known kind | the ground is thought or said; APPLIED_UNSTATED, in 86 weak, since he takes the dish for a gratin |
| HNL-SP-0041 | 84, i0046 P3–P6 | a wait with a junior before the next client | wants to talk about the client; the owner and Kawaguchi prevent it | leaving work aside | the wish is said, the rule is not; APPLIED_UNSTATED, in vain |
| HNL-SP-0060 | 86, i0087 P7 | a sauce forgotten, a family waiting | adds bacon and broccoli | serving it as it is | not said; APPLIED_UNSTATED, weak |
| HNL-SP-0061 | 85, i0055 P3, i0056 P1 | bad news for a partner | says it in his first words | small talk first | not said; APPLIED_UNSTATED, weak, since how long he has known is not shown |

HNL-SP-0003 has no occasion: where he finishes, nothing stands against it, and in 87 he is called away. In 85 and 89 the lunch serves the partner's work and is not of his making, so that HNL-SP-0041 is not tested.

### V10 page and sequence form

No form row is added. Two facing pairs carry HNL-F-0004, a belief beside what contradicts it, in a narrower shape: the same person is drawn on both pages (i0034 P1, i0035 P3; i0052 P6, i0053 P4). They are argued in [section 14](readings/HNL_V10_DEEP_READING.md#14-page-form-one-person-drawn-twice-across-the-fold). HNL-F-0036, a last page that repeats an earlier picture in changed company, recurs in 88 (i0120 P5, i0122 P3) and 90 (i0147 P2–P3, i0154 P3–P4), less clearly in 87 (i0091 P1, i0104 P6). HNL-F-0037, the served dish over about half a page without an eater, is kept in all nine chapters (i0012 P1, i0029 P3, i0049 P1, i0063 P1, i0083 P1, i0096 P1, i0115 P2, i0135 P1, i0147 P5). HNL-F-0039, different events drawn alike, recurs in 82 (the drawn arms and the handshake, i0015 P6, i0020 P6), 84 (a cook and an executive refusing, i0048 P2, i0053 P5), 86 (lightning behind each man accused of forgetting, i0075 P7, i0088 P5) and 90 (the same lights for the seller and the sandwich, i0143 P1, i0149 P1). HNL-F-0038 is not met.

### V10 venues

| Venue | Name as shown | Type as page-presented | Reference status | Location markers | Recurrence | Meals |
|---|---|---|---|---|---|---|
| HNL-V-0007/V10 | COFFEE サンフラワー ("Coffee Sunflower"), readable to the end for the first time | old coffee shop, now with an open kitchen, run by a couple | PAGE_DEPICTED_MARK (i0073 P2) | none recorded | third visit, after 6 and 18; HNL-C0014 | HNL-M-0086 |

## Cumulative tables

Both tables were carried forward from the semantic checkpoint after V05 ([principles](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md#61-register-of-later-occasions), [patterns](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md#71-patterns)) and are continued by adding chapter numbers, so that every occasion carries its chapter. They now stand at the end of V10 (chapter 90).

### Stated principles

Each statement is listed with the chapters after its first occasion in which its own words covered the situation.

| Principle | First occasion | Later occasions | Could the opposite have happened? | Status |
|---|---|---|---|---|
| HNL-SP-0001, a professional weighs his condition, his wallet and the shop | 1 | Wallet weighed: 4, 19, 23, 31, 37, 53, 62, 66. Condition weighed: 38, 48, 64. Named by its title and applied: 15. Weighed and overruled: 12, 47, 52, 71. Not weighed: 2, 26 | Yes | CONTESTED |
| HNL-SP-0003, leave nothing that is served | 1, finished | Where finishing is hard: 2, 12, 19, 64, 74 (weak) finished; 29 vowed in nearly the words of 1, end not shown (RESTATED). 38: he will not waste the soup that forms. Against: ramen soup, 3. No difficulty: 9, 27, 30, 35, 42, 43 | Yes | SUPPORTED where finishing is hard; ramen soup excepted |
| HNL-SP-0006, hold to one's own preferences | 2, broken | Kept 6, 8, 9, 13, 25, 28; dropped 5, 7, 16, 32, 41 | No: any conduct agrees with this or with HNL-SP-0007 | CONTESTED; coded again only if it is stated again |
| HNL-SP-0007, adapt to circumstances | 2, an excuse | 4, 5, 7, 8, 9, 17, 29, 37, 40 | No | OPEN; coded again only if it is stated again |
| HNL-SP-0010, a warrior never gives up | 4 | 9 (as an order to himself), 12, 36 | Hardly | SUPPORTED by conduct |
| HNL-SP-0012, when in Rome | 7 | 24 | Yes | OPEN |
| HNL-SP-0018, what is good is good | 3, an excuse | For: 32, 41. Against: 33, 45 | Yes | CONTESTED |
| HNL-SP-0022, take on what is new | 11 | For: 16, 22, 34, 84 (RESTATED aloud, after a moment against it). Against: 20 | Yes | CONTESTED |
| HNL-SP-0024, answer a client at once | 14, twice | 26; 33, newly entered: asked to a client's tasting he answers 「はい！お任せください!!」 ("Yes! Leave it to me!!", V04 i0104 P3), though he is tired of the dish | Yes | SUPPORTED |
| HNL-SP-0025, order what is popular | 16 | For: 34, 44, 55, 76, 77, 83, 90 (the last three weak); as reassurance after the order, 26. Against: 25, 41, 87 | Yes | CONTESTED |
| HNL-SP-0026, eating brightens the mood | 17 | 27, 47 | Commits to nothing | OPEN |
| HNL-SP-0028, seven-spice with hot soba | 11, the dish departs from it | 35 | Yes | SUPPORTED on one occasion |
| HNL-SP-0032, no beer at a working lunch | 24, an alcohol-free beer | 60, followed; the ground is work, and even the alcohol-free drink is refused | Yes | SUPPORTED on one occasion |
| HNL-SP-0034, shredded cabbage with fried food | 28 | 41, newly entered: he turns to the cabbage beside a fried cutlet without the maxim (V05 i0081 P4–P5) | Commits to nothing | OPEN |
| HNL-SP-0039, something new makes a meal more enjoyable | 32 | For: 33, 34, 39, 44, 46, 49, 50, 59, 63, 71, 73, 76, 82, 86 (weak), 88. Suspicion first: 41. The known kind preferred: 58 | Yes | SUPPORTED |
| HNL-SP-0041, put lunch to use for work | 33, untrue of the days it explains | 34, in vain; 45, carried out; 53 doubtful, as rest before work; 63, 68, in vain; 72, with ill result; 74, with gain; 75, late; 78, for a colleague and without gain for the business; 84, in vain. Against: 59, an escape from work. Both in one chapter: 67, first an escape, then used | Yes | CONTESTED |
| HNL-SP-0046, explain as a television food report does | 37, fails | 45, named; it works when Kawaguchi does it | Yes | SUPPORTED in one case |
| HNL-SP-0049, simply wait | 40 | 44, before the meal; afterwards he takes up the telephone. 48, he waits but frets. 53, he waits for strangers to finish. 63, he waits, for another reason. Wait filled: 59, 62 | Yes | OPEN |
| HNL-SP-0056, his own fussiness is not to be forced on others | 47, followed | Against, as worded: 49, evening. 72, first against it by a lesson nobody asked for, then restated as a pretext and believed. For: 78, unstated | Yes | CONTESTED |
| HNL-SP-0058, the spirit of sharing in food and work | 58, in irritation | For: 61 | Yes | OPEN |
| HNL-SP-0059, not even an alcohol-free beer before work | 60, followed | For: 69, weak. Against, earlier: 24 | Yes | CONTESTED |
| HNL-SP-0060, a little extra trouble matters | 67, followed the same afternoon | 80, weak, first against it, then for it; 86, weak, for it | Yes | OPEN |
| HNL-SP-0061, the longer the gap, the harder it gets to say | 75, disregarded | Against: 80. For: 85, weak | Yes | OPEN |

Without a later occasion are HNL-SP-0002, HNL-SP-0009, HNL-SP-0013, HNL-SP-0014, HNL-SP-0017, HNL-SP-0019 to HNL-SP-0021, HNL-SP-0023, HNL-SP-0027, HNL-SP-0029 to HNL-SP-0031, HNL-SP-0033, HNL-SP-0035 to HNL-SP-0038, HNL-SP-0040, HNL-SP-0042, HNL-SP-0043, HNL-SP-0045, HNL-SP-0047, HNL-SP-0048, HNL-SP-0050 to HNL-SP-0055, HNL-SP-0057 and HNL-SP-0062. Of these, HNL-SP-0029 was withdrawn (ABANDONED), and HNL-SP-0051 gives very similar advice to the same man. HNL-SP-0017 had occasions of a kind in 16 and 19, but nothing was tested there. Statements about one meal, which no later chapter can test, are HNL-SP-0004, HNL-SP-0005, HNL-SP-0008, HNL-SP-0011, HNL-SP-0015, HNL-SP-0016 and HNL-SP-0044.

### Patterns

Each pattern has one rule.

| Pattern | Rule | Chapters | Count | Doubtful, or changed against the earlier record |
|---|---|---|---|---|
| Frame | Sixteen story pages, title roundel, 「おしまい」 ("The end") | all | 90 of 90 | none |
| HNL-FP-0003, last page spoils the lunch or its result for him | Something on the last page takes away from the lunch or its result, and he notices | 1–4, 10, 20, 25, 28–33, 35, 37, 38, 40, 43, 44, 47, 48, 52, 55, 57, 58, 61, 63, 64, 66, 70, 72, 73, 74, 76–82, 84–86, 90 | 44 | 31 and 37 added. 20 is doubtful, since the lunch had already lost its savour; in 47 and 48 the loss is slight; 55 and 57 are weak, since he loses an answer and a peace and not the meal. In 64, 66, 70 and 72 the food stays good and something bound up with the lunch is lost. 74, 76 and 77 are weak: an ease, a success as teller, a dish on a later day. 80 and 81 also spoil something for Misae and Haruka and are counted here only. 84, 85 and 86 are weak: a junior applies elsewhere, a success brings his firm nothing, the dish has another name. HNL-C0009 |
| The same, for another person or for the reader only | He does not notice | 5, 15, 26, 41, 42, 54, 62, 71 | 8 | 5, 15 and 42 had been coded INTACT, 26 and 41 PUNCTURED. 54 spoils a plan of Haruka's, not her meal; 62 and 71 leave her frightened at work, while he is content |
| Last page restores | Trouble, then repair on the last page | 6, 9, 12, 18, 19, 21, 34, 45, 67, 69, 75, 83, 87, 89 | 14 | 6 and 9 added. In 67 the trouble is older than the lunch, in 69 it follows the meal. In 83 the fear is gone two pages before the end, in 87 the repair is the stall's and not his |
| Last page intact | None of these | 7, 8, 11, 13, 14, 16, 17, 22, 23, 24, 27, 36, 39, 46, 49, 50, 51, 53, 56, 59, 60, 65, 68, 88 | 24 | In 23 he declares a defeat, but not of the meal. In 59 a day is put right and no meal had been spoiled. 65 and 68 miss their aim without regret on the last page. In 88 a narrator corrects him and he does not notice |
| HNL-FP-0007, missed breakfast | A missed breakfast is mentioned; he then wishes to eat heartily | 1, 12, 15, 29 | 4 of 5 | Counter-instance 64: after a missed breakfast he wants something gentle |
| HNL-FP-0010, new: portion too large | The amount shocks him or he is full; he then vows to finish | 1, 12, 29 | 3 of 5 | Counter-instances 7 and 64, where he thinks of leaving some. In 2 he vows because he believes himself watched. In 75 he is full, wants to stop and is served on |
| HNL-FP-0005, overheard talk | Talk not addressed to him, heard that day, changes shop, dish, manner or pleasure | 1, 2, 9, 16, 30, 41, 44, 53, 55, 70, 76 | 11 | 24 doubtful, and 65, where an order called out beside him ends the soba. In 70 the talk comes after the meal and takes the charm from the voice he had enjoyed with it. 55 is weak: the talk alters his pleasure and nothing else. In 53 a quarrel delays the meal and, by his word, adds to it (V06 i0126 P4, V06 i0138 P3); mere noise would also have delayed it. 76 is weak: the story that decides his dish is told at the request of the two others and in his presence. 89 is left out, since the telephone call that he overhears feeds a fear begun by the signboard |
| HNL-FP-0008, says outside that it was good | Spoken after leaving, nobody near | 9, 16, 18, 24, 25, 27, 39–42, 50, 59, 66, 86 | 14 | 6 is a near case in thought (V01 i0100 P2) |
| HNL-FP-0001, これこれ ("This is it") | Said or thought of food present | 1, 2, 4, 6, 8, 9, 13, 14, 18, 24, 25, 40, 43, 48, 55, 60, 66, 78 | 18 | In 42 and 56 of a picture |
| HNL-F-0003, blacked-out eyes | The drawing device | 1–9, 10–13, 17, 19–21, 23, 25, 28, 31, 33, 35, 36, 38, 40, 43, 44, 48, 49, 51, 52, 56, 57, 59–61, 65, 66, 69–82, 86–89 | 57 | 34 and 63 doubtful. In 78 they are Kawaguchi's alone, in 74 both men's. In 83 the hostess and a boy have them as a shadow that the story explains, and the chapter is left out. The counts by volume (9, 5, 5, 5, 4, 4, 5, 6, 9, 5) do not measure dismay, which other means express as well. HNL-C0012 |
| Eats alone | Nobody he knows, and nobody who joins him, shares the meal | all but 7, 13, 20, 21, 22, 32, 33, 36, 45, 54, 57, 58, 61, 68, 69, 72, 74, 75, 78, 84, 85, 89, 90 | 67 | 33 mixed. In 47 and 86 the dinner is shared, the lunch not. In 54 his lunch is not shown. In 65, 67, 70, 71, 73, 77, 79, 81, 83, 86 and 88 those who serve him talk with him and do not eat; in 87 a stranger sits down beside him without food |
| Family | A member appears, writes, speaks or is thought of | 1, 2, 3, 6, 7, 9, 10, 16, 18, 22, 29, 36, 40, 45, 56, 59, 63, 64, 66, 69, 70, 78, 80, 86–88 | 26 | 22 added; 38, where only the house is seen, removed. In 69 and 70 others speak of them, in 78 the reporting voice and he. In 87 and 88 he only thinks of them |
| Lunch of an earlier chapter recalled | He or the page refers to it | 15, 18, 65, 70, 78, 87 | 6 | 41 very possibly recalls 24. In 65 he and a printed note recall 43; in 70 only the note recalls 19. In 78 he recalls 72 three times (V09 i0091 P3, i0101 P4, i0102 P2). In 87 he recalls 68, with a printed note (V10 i0090 P4). 86 returns to the shop of 6 and 18 and names neither lunch |

Closed without new instances are HNL-FP-0002 (Misae announces dinner, 1, 3 and 6) and HNL-FP-0006 (self-praise and later ぴったり, "just right", 15 and 16). HNL-FP-0004 duplicates HNL-C0010, and HNL-FP-0009 is a selection by its own statement. All four rows stay as history.

## Semantic checkpoint records after V10

Reclassification rows, dated 2026-12-29.

| Revision | Prior record | Old → new | Basis | Affected |
|---|---|---|---|---|
| HNL-MR-007 | Comparison row of HNL-M-0078 | First cause OTHER_PERSON → OCCASION, a lunch before an apology | One rule for 13, 20, 21, 72 and 78; V09 i0091 P2 | HNL-Q0008 |
| HNL-MR-008 | HNL-M-0080, meal and comparison rows | "Noodles are probably left (i0138 P4, MODERATE)" → "Noodles and other half-eaten food are left (i0138 P4, P6, HIGH)"; Finish INTERRUPTED → INTERRUPTED and LEFT, without a decision to leave it | V09 i0138 P4, the bowl; P6, Misae: 「いろいろ食べかけだし!!」 ("And all sorts of things are half-eaten!!") | HNL-SP-0003 |
| HNL-MR-009 | HNL-SP-0035 | OPEN, no later occasion → SUPPORTED, MODERATE; 58, 69 (after an evasion), 72 and 78 APPLIED_UNSTATED | V07 i0059 P2; V08 i0092 P1–P3, i0101 P4; V08 i0141 P2; V09 i0091 P2 | HNL-C0001 |
| HNL-MR-010 | HNL-SP-0022, HNL-SP-0039, HNL-SP-0053 | separate lines or none → one line; SUPPORTED as a taste | One occasion meets all three | HNL-C0001 |
| HNL-MR-011 | HNL-SP-0030, HNL-SP-0038, HNL-SP-0043, HNL-SP-0056 | one line, for HNL-SP-0056 only → one line for the four; first occasion 20 | V03 i0036 P1–P3; V04 i0076 P2, i0077 P5; V04 i0134 P2; V06 i0026 P3; V08 i0149 P4, i0153 P4; V09 i0101 P2–P4 | HNL-C0001 |
| HNL-MR-012 | HNL-SP-0032, HNL-SP-0059 | two lines → one; SUPPORTED for alcohol, CONTESTED for alcohol-free beer | V03 i0101 P4, i0102 P3; V07 i0096 P3 | none |
| HNL-MR-013 | HNL-SP-0029, HNL-SP-0051 | no line → one; withdrawn in 20, advised again in similar words in 41 | V03 i0036 P3–P4; V05 i0074 P4 | HNL-C0004 |
| HNL-MR-014 | HNL-SP-0006, HNL-SP-0007, HNL-SP-0026, HNL-SP-0034; HNL-SP-0036, HNL-SP-0050, HNL-SP-0055 | in the register, or listed as waiting for an occasion → row only | No conduct could go against the first four; no occasion can come for the last three | none |
| HNL-MR-015 | HNL-FP-0001, HNL-FP-0007, HNL-FP-0008, HNL-FP-0010; count of HNL-F-0003 | continued → closed at chapter 90 | No claim depends on them | HNL-C0012 |
| HNL-MR-016 | HNL-F-0037 | first seen in V07 → already in 35 | V04 i0134 P1 | none |

The cumulative tables above stand at chapter 90 and are continued in the ledger for V11 to V15.

## Channel and update rules

Every claim separates what the page shows, what a participant asserts and what the analyst infers. No record can certify how a dish tastes, whether it is good value or how it is made. A real establishment or product named on the page is recorded in its exact on-page form; it is not looked up, verified, compared with the real business, reviewed or recommended. A stated principle is that person's account; it becomes a demonstrated pattern only when checked conduct supports it, and exceptions stay attached. Patterns start only after recurrence; a familiar food-manga device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether memory of the parent work, an adaptation or outside restaurant knowledge has shaped any meal, venue, principle or form claim, reread stated principles against conduct at their own horizons, and downgrade what the pages do not support.

The rows HNL-MA-001 to HNL-MA-006 are carried forward in the wording of the earlier ledger. HNL-Q0012, which HNL-MA-002 names, was closed at the semantic checkpoint after V05.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| HNL-MA-001 | No pages, panels, lettering or menu text inspected | V01–V10 INSPECTED; V11–V15 NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| HNL-MA-002 | Episodic format, lunch premise and stated code unverified | CONFIRMED FOR V01 TO V10 as to format and premise; in ch. 54 the lunch told is not Hiroshi's. Whether a code or a competence underlies the statements is HNL-Q0012 | First-volume review confirms, narrows or retires the meal, venue, principle and price/time schemas |
| HNL-MA-003 | Image-count change at volume 07 unexplained | CLASSIFIED FOR V07 TO V10: six colour pages of a cover gallery in each, no story; larger page raster in the same proportions (HNL-SRC-04) | Classify before any volume 07 form record rests on it |
| HNL-MA-004 | Layout, facing pages and colour of the digital edition unverified | VERIFIED FOR V01 TO V10 | Verify before any spread, page-turn or colour claim |
| HNL-MA-005 | Real-world venues, products and dishes not verified externally | SOURCE_SCOPE_LIMIT | Page evidence only; no outside lookup, review or recommendation |
| HNL-MA-006 | Parent work and adaptations not admitted | SOURCE_SCOPE_LIMIT | No external fact or event claim; any expansion separately governed |

## History

| History ID | Date | Operation | Result |
|---|---|---|---|
| HNL-MH-015 | 2026-12-28 | Opened at the semantic checkpoint after V05 | Schemas and state in force entered from the checkpoint; no record of V06 |
| HNL-MH-016 | 2026-12-28 | V06 entered | Meals and comparisons HNL-M-0046 to HNL-M-0054; HNL-SP-0056, HNL-SP-0057; HNL-F-0036; occasions and pattern chapters 46 to 54 added to the cumulative tables. No depicted-food row and no venue row |
| HNL-MH-017 | 2026-12-28 | Image-count check before V07 | HNL-MA-003: NOT_ASSESSED → CLASSIFIED FOR V07; no record of V07 |
| HNL-MH-018 | 2026-12-29 | V07 entered | Meals and comparisons HNL-M-0055 to HNL-M-0063; HNL-SP-0058, HNL-SP-0059; HNL-F-0037; occasions and pattern chapters 55 to 63 added to the cumulative tables, with a first later occasion for HNL-SP-0032. No depicted-food row and no venue row |
| HNL-MH-019 | 2026-12-29 | V08 entered | Meals and comparisons HNL-M-0064 to HNL-M-0072; HNL-SP-0060; HNL-F-0038; occasions and pattern chapters 64 to 72 added to the cumulative tables, with counter-instances for HNL-FP-0007 and HNL-FP-0010 in 64; HNL-MA-003: CLASSIFIED FOR V07 → CLASSIFIED FOR V07 AND V08. No depicted-food row and no venue row |
| HNL-MH-020 | 2026-12-29 | V09 entered | Meals and comparisons HNL-M-0073 to HNL-M-0081; HNL-SP-0061; HNL-F-0039; occasions and pattern chapters 73 to 81 added to the cumulative tables, with a first later occasion for HNL-SP-0060; HNL-MA-003: CLASSIFIED FOR V07 AND V08 → CLASSIFIED FOR V07 TO V09. No depicted-food row and no venue row |
| HNL-MH-021 | 2026-12-29 | V10 entered; the ledger is not closed | Meals and comparisons HNL-M-0082 to HNL-M-0090; HNL-SP-0062; HNL-V-0007/V10, the third visit to one coffee shop; no form row, with recurrences of HNL-F-0004, HNL-F-0036, HNL-F-0037 and HNL-F-0039; occasions and pattern chapters 82 to 90 added to the cumulative tables; HNL-MA-003: CLASSIFIED FOR V07 TO V09 → CLASSIFIED FOR V07 TO V10. No depicted-food row |
| HNL-MH-022 | 2026-12-29 | Semantic checkpoint after V10; ledger closed | HNL-MR-007 to HNL-MR-016 added; no earlier row changed |
