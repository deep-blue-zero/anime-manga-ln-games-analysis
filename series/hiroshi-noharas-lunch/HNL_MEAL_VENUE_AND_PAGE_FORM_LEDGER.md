---
title: "Style of Hiroshi Nohara's Lunch — meals, venues and page form"
series: hiroshi-noharas-lunch
artifact_id: HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER
artifact_type: meal_venue_and_visual_form_ledger
generation: HNL-G1
version: "1.2"
status: canonical
authority_scope: "Meal-episode, depicted-food, taste-assertion, venue, stated-principle, price/time, page-form, lettering and pattern records through V01, with their schemas"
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
| Episodic format and lunch premise verified | V01 | Nine chapters, one lunch away from home in each; later volumes unread |
| Meal-episode records | 9 | V01, one per chapter |
| Depicted-food and taste-assertion records | 12 / 11 | Depiction and assertion only; no flavour is certified |
| Venue records | 15 | As named or shown; no real-world verification by rule |
| Stated-principle records | 18 | V01 states many occasional standards and no code cited from chapter to chapter |
| Price/time records | 9 | As printed or asserted |
| Page layout, reading order and colour verified | V01 | This digital edition: right to left, facing pairs, only the cover in colour |
| Inspected form instances | 11 form, 5 lettering | V01 |
| Running-gag or motif patterns | 5 | Recurrence within V01 only |
| Parent-work, adaptation or outside restaurant comparison | OUT_OF_SCOPE | No external fact, taste or venue claim |

This ledger keeps the expected recurring structure of each chapter retrievable: the choice and the meal, what the page shows of the food and what is asserted about it, where it happens, any stated principle the chapter tests, the time and money around it, and the page devices that carry it. Full reading or study prose owns the explanation; a row cannot make a pattern, a principle or a taste true by naming it. The [first-volume review](audits/HNL_V01_ARCHITECTURE_REVIEW.md) confirmed the meal row as the centre of this ledger and narrowed the rest. The schemas below apply from V02. The V01 records were written under the first schemas and keep their form.

## Record schemas

| Record / key | Required fields |
|---|---|
| Meal episode `HNL-M-nnnn` | One row per chapter. Chapter and image span; entering situation (time, place, workload, mood, company) as shown; shops and dishes considered, with rejected places named; stated reasons; any decision about this meal alone, with its conduct grade; deciding factor and constraint; venue as named, with type and reference status; dishes as named and shown; eating sequence with the main assertion about taste or satisfaction; outcome; consequence persisting past the chapter or RESETS; evidence labels; related IDs; full reading anchor. A chapter without a lunch keeps its row, marked NO_LUNCH |
| Chapter comparison, keyed by the meal ID | One row per chapter, with the fields listed under [chapter comparison](#chapter-comparison) |
| Depicted food `HNL-DF-nnnn` | Only where the depiction carries more than the meal row can: a dish repeated or contrasted, or an assertion that is contradicted, unsupported, borrowed from someone or said to someone. Speaker and layer of the assertion stand beside the depiction. Exact locator; dish as named on the page (exact form, quote status) and as rendered; rendering features (reveal panel, close-up, steam or sheen lines, cross-section, portion, colour if present, exaggeration); how it is eaten; what the page shows versus what is asserted; no taste, value or preparation certification |
| Taste/eating assertion `HNL-TA-nnnn` | RETIRED for new rows; assertions go to the meal or depicted-food row. V01 rows give: speaker or thinker; layer (monologue, speech, caption, narration); exact claim about taste, texture, value or satisfaction; reliability and comic framing; corroborating or contrary page evidence (reactions, leftovers, return visits, outcome); distinction from analyst evaluation |
| Venue `HNL-V-nnnn` | Only for a place shown or cited in a second chapter, the scene of a memory, or one to which a return is promised; other places stay in the meal row. Venue as named or shown; type as page-presented (chain, independent restaurant, stall, convenience store, workplace cafeteria, home, other); reference status (PAGE_NAMED, PAGE_DEPICTED_MARK, GENERIC, UNNAMED); outside verification NOT_PERFORMED by rule; location markers as shown; recurrence links; related meal records |
| Stated principle `HNL-SP-nnnn` | Only for a statement that reaches beyond one meal. Principle as stated (exact locator, layer, quote status); speaker; reach (GENERAL, or KIND with the dish, shop or company it covers); the act it commits the speaker to, or NONE; conduct at each occasion (FOLLOWED, FOLLOWED_AFTER_LAPSE_OR_WITH_HELP, BROKEN); later occasions (RECALLED, APPLIED_UNSTATED, IGNORED, CONTRADICTED), each with its volume and locator; stance of the speaker (SINCERE, IRONIC, UNRESOLVED); status; related claims. Status is OPEN until a later occasion tests the principle, then SUPPORTED or CONTESTED; ABANDONED means that the speaker renounces it, not that he once breaks it |
| Price/time `HNL-PT-nnnn` | RETIRED for new rows; price and time are a field of the chapter comparison. V01 rows give: amount, budget, time limit or queue as shown or asserted; source layer and asserter; effect on choice; no real-world price comparison or adjustment |
| Page/sequence form `HNL-F-nnnn` | Only for a device new to the work, a departure from the V01 grammar (HNL-F-0001 to HNL-F-0005) or a form on which an argument rests; lettering that matters is described here. Witness/image/panels or spread; literal description; structural feature (arrival or reveal of the dish, close-up, reaction panel, silent eating panel, monologue caption placement, before/after composition, repeated chapter layout, fantasy or metaphor panel, page turn, spread, colour page); proposed effect and evidence label; confidence; rival account; related meal/person/claim IDs; full reading anchor |
| Lettering `HNL-L-nnnn` | RETIRED for new rows; lettering goes to the form row it belongs to, wording to an expression sample. V01 rows give: exact region; source-language form, ruby and quote status; class (speech, thought, monologue caption, narration, menu, sign, price tag, product label, title, sound or eating effect); attribution as supported; minimal excerpt and gloss; channel limits |
| Pattern `HNL-FP-nnnn` | One row per pattern. Each later volume appends a line `HNL-FP-nnnn/VNN` with occurrences, counter-instances and chapters that gave no occasion. Counts already visible in the chapter comparison are not repeated. Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR, low-confidence handwriting and remembered menus or outside descriptions are not exact verification. Ruby is recorded with its base text, never in place of it. Eating and sound effects can describe manner rather than audible events. Exaggerated rendering of food or of a reaction is described first; any claim about quality or psychological state remains inference.

### Chapter comparison

Every chapter receives a value in every field, so that chapters which show nothing are counted with the rest. Locators support each value that is not an absence.

| Field | Values | Serves |
|---|---|---|
| First cause of the wish | The earliest cause shown: OWN_STATE (hunger, habit, memory), DISPLAY (a sign, menu or food seen), OTHER_PERSON (talk, eating or choice), OCCASION, or OTHER with the cause stated | HNL-Q0008 |
| What settles the shop; what settles the dish | STATED_GROUND (given before the decision), UNSTATED, OTHER_PERSON or CIRCUMSTANCE, one value for each | HNL-C0001, HNL-Q0008 |
| Order of criterion and disturbance | CRITERION_FIRST, DISTURBANCE_FIRST, BOTH or NEITHER, with statement, disturbance and outcome located; a standard stated after a disturbance counts even when it permits instead of commanding | HNL-Q0007 |
| Earlier principles | RECALLED, APPLIED_UNSTATED, IGNORED or CONTRADICTED, with the principle ID; NO_OCCASION where the words of none cover the situation | HNL-Q0006 |
| Price and time | Amount or limit as printed or asserted, with its layer; DECIDES, LIMITS, NO_EFFECT or NOT_SHOWN | HNL-SP-0001 |
| Company; home or family | Who eats with him; PRESENT by message, voice, visit, memory or thought, or ABSENT | HNL-Q0009 |
| Checked beliefs | Firm assertions about other people or the situation: confirmed, refuted or unsupported. Fears, guesses and wishes are left out | HNL-C0003 |
| Repair | The act that rescues a meal already in trouble, or NONE. A change of mind or an arrangement made beforehand is not a repair | HNL-C0001, HNL-E-0004 |
| Finish | EMPTY_DRAWN, STATED, LEFT, INTERRUPTED or NOT_SHOWN | HNL-SP-0003 |
| Credit | Praise or thanks beyond formula, with its addressee; FORMULA_ONLY or NONE | HNL-Q0010 |
| Close | PUNCTURED, INTACT or RESTORED, and by whom or what | HNL-C0009 |

### Volume blocks and V01 backfill

The records of each volume form one block headed `## VNN records`, with the witness stated once. A bare locator such as `i0012 P3` belongs to the block's own volume; any other reference carries its volume, as in `V01 i0012 P3`.

The V02 transaction adds two sets of records for V01: comparison rows for HNL-M-0001 to HNL-M-0009, taken from the accepted reading and checked on the page only where the reading is silent, and a reclassification record that gives the reach of HNL-SP-0001 to HNL-SP-0017 and their status under the amended definitions. The V01 rows themselves stay as written.

## V01 records

Witness for every row: HNL-JP-V01-W01. Japanese forms are EXACT_VERIFIED unless a row says otherwise; principles and assertions in English are PARAPHRASE. Outside verification of venues is NOT_PERFORMED by rule. The arguments are in the [V01 deep reading](readings/HNL_V01_DEEP_READING.md).

### Meal episodes

| Meal | Chapter; images | Entering situation | Options and stated reasons | Deciding factor and constraint | Venue; dishes as named | Eating sequence and outcome | Persists or RESETS | Related IDs; reading |
|---|---|---|---|---|---|---|---|---|
| HNL-M-0001 | 1; i0005–i0020 | about noon, unfamiliar place, alone, hungry after a quarrel | known chain かつだ。 or old soba shop; katsudon properly means a soba shop, and he may never return (i0008) | an attraction to the shop front, then the stated principle; nearly leaves, stopped by an order he mistakes for his own | HNL-V-0002; カツ丼 ("katsudon"), ミニざる ("mini zaru", cold soba) | cutlet, egg and rice, then an unexpectedly large soba; everything eaten, 「大満足だ」 ("Completely satisfied") | that evening: Misae promises the same dish; not mentioned in later chapters | HNL-SP-0001 to HNL-SP-0003; HNL-PT-0001; [ch. 1](readings/HNL_V01_DEEP_READING.md#ch1-第1話-カツ丼の流儀-i0005i0020) |
| HNL-M-0002 | 2; i0021–i0036 | lunchtime, alone, prompted by a sign and student memory | seven curries, four heats; mutton for low risk and authenticity; semi-hot to keep the flavour (i0025, i0027) | heat changed to very hot after three women's talk; motive not stated | HNL-V-0003; マトンカレー ("mutton curry"), アイスミルクティー ("iced milk tea") | pleasure, then pain; tea taken early, syrup in water; plate cleared | pain next morning; not mentioned in later chapters | HNL-SP-0004 to HNL-SP-0008; HNL-C0010; [ch. 2](readings/HNL_V01_DEEP_READING.md#ch2-第2話-カレーの流儀-i0021i0036) |
| HNL-M-0003 | 3; i0037–i0052 | 2 p.m., alone, after an overrun sales call near home | no second shop considered; enters because it is empty (i0038 P4) | sushi order by stated code, then boredom and a remembered habit of Shinnosuke | HNL-V-0004; たい ("sea bream"), 大トロ ("premium fatty tuna"), ハンバーグ ("hamburger steak"), ラーメン ("ramen"), ティラミス ("tiramisu") and others | three servings in order, then "unrefined" toppings, ramen, dessert; interrupted by his family with the cake half eaten | that evening: cup ramen for him; not mentioned in later chapters | HNL-SP-0009, HNL-SP-0018; HNL-PT-0002, HNL-PT-0003; [ch. 3](readings/HNL_V01_DEEP_READING.md#ch3-第3話-回転寿司の流儀-i0037i0052) |
| HNL-M-0004 | 4; i0053–i0068 | late lunch, alone, elated by a large deal | three prices; self-celebration, long curiosity, fuel for tomorrow (i0054–i0055) | lowest legible price settles the dish; over budget but recoverable later | HNL-V-0005; 豪快ステーキ ("Hearty Steak") lunch set | meat alone, rice forgotten, fried on a reheated plate; says he can eat it all | called back at once to a meeting that had slipped his mind; not mentioned in later chapters | HNL-SP-0010; HNL-PT-0004, HNL-PT-0005; [ch. 4](readings/HNL_V01_DEEP_READING.md#ch4-第4話-ステーキの流儀-i0053i0068) |
| HNL-M-0005 | 5; i0069–i0084 | no plan, alone, no time or budget given | none weighed (i0069 P3) | a waitress's uniform decides the shop; staff recommendation decides the dish | HNL-V-0006; アボカドフライバーガー ("fried avocado burger"), coffee | hands, collapse, knife and fork; 「味も量も大満足」 ("fully satisfied with taste and quantity") | RESETS; Haruka's fear is left uncorrected | HNL-C0006; [ch. 5](readings/HNL_V01_DEEP_READING.md#ch5-第5話-ハンバーガーの流儀-i0069i0084) |
| HNL-M-0006 | 6; i0085–i0100 | working day, very hungry, residential streets, alone | Napolitan 890, pilaf 850, dry curry 850 yen; the last is seldom seen (i0089 P5) | scarcity decides the shop, stated rarity the dish | HNL-V-0007; ドライカレー ("dry curry"), blend coffee | appearance approved, taste recognised, ingredients praised, memory; finishing not shown | an errand for ponzu; shop not mentioned again | HNL-SP-0011; HNL-F-0006; HNL-C0008; [ch. 6](readings/HNL_V01_DEEP_READING.md#ch6-第6話-ドライカレーの流儀-i0085i0100) |
| HNL-M-0007 | 7; i0101–i0116 | noon, office, a dejected junior; Hiroshi treats | choice handed to Kawaguchi, who saw the shop on television (i0105 P1) | Kawaguchi's wish; Hiroshi takes the item marked popular | HNL-V-0009; strawberry and banana pancakes | 35 minutes' wait, role, mutual feeding; Hiroshi reports being full | a wish to bring the family (i0116 P5) | HNL-SP-0012, HNL-SP-0017; HNL-PT-0007; [ch. 7](readings/HNL_V01_DEEP_READING.md#ch7-第7話-パンケーキの流儀-i0101i0116) |
| HNL-M-0008 | 8; i0117–i0132 | office district away from his own office, alone | five trucks passed; contest record, fame, origin, stall custom (i0120) | recognition of a banner before any reason; then no place to eat in the rain | HNL-V-0010, HNL-V-0011; 横手やきそば ("Yokote yakisoba"), bottled tea | carried through rain, eaten under a skylight; still eating at the end | RESETS; his origin is new biography | HNL-SP-0013, HNL-SP-0014; HNL-C0011; [ch. 8](readings/HNL_V01_DEEP_READING.md#ch8-第8話-焼きそばの流儀-i0117i0132) |
| HNL-M-0009 | 9; i0133–i0148 | noon after a disappointing dinner; declines his juniors' plan | ramen refused; first restaurant has only grilled mackerel; pub has hamburger week | the preparation is fixed by vow before any shop | HNL-V-0012 (大窓屋, no reading printed) and HNL-V-0013, both rejected; HNL-V-0014; サバの味噌煮定食 ("set meal of mackerel simmered in miso") | fish, rice, a bone, rice gone, free refill; every dish empty | RESETS | HNL-SP-0015, HNL-SP-0016; HNL-PT-0008; [ch. 9](readings/HNL_V01_DEEP_READING.md#ch9-第9話-サバ味噌の流儀-i0133i0148) |

### Depicted food

| Food | Exact locator | Dish as named | Rendering | How it is eaten | Shown versus asserted |
|---|---|---|---|---|---|
| HNL-DF-0001 | i0005 P1, i0015 P1, i0020 P1 | カツ丼 ("katsudon"; EXACT_VERIFIED) | large left-hand panel, steam, scattered peas | cutlet, then egg, onion and rice together | shown: bowl emptied; asserted: smell of soy, half-set egg, delicious |
| HNL-DF-0002 | i0018 P1, i0019 P1, i0020 P1 | ミニざる ("mini zaru"; EXACT_VERIFIED) | towering mound after a page turn | after the katsudon, to the end | shown: far larger than "mini"; reason for the size not given |
| HNL-DF-0003 | i0031, i0035 P2 | マトンカレー ("mutton curry"), very hot | large left-hand panel | spoon, tea, syrup | shown: pain and cleared dishes; asserted: hot and delicious at first |
| HNL-DF-0004 | i0041–i0050, i0052 P4 | たい ("sea bream"), 大トロ ("premium fatty tuna"), ハンバーグ ("hamburger steak"), 豚カルビ ("pork rib"), エビフライ ("fried prawn"), コーン ("corn"), 唐揚げ ("fried chicken"), ラーメン ("ramen"), ティラミス ("tiramisu") | plates in series; three plates glow from above (i0042 P1); tuna arrives with a boom | fish reassembled with wasabi; soup drunk; cake half eaten | shown: tuna arrives and is not seen eaten |
| HNL-DF-0005 | i0061–i0067 | 豪快ステーキ ("Hearty Steak") with rice | iron plate, sizzling sound, slanted frames | large pieces; rice fried with sauce | shown: rice untouched at three pieces of meat; asserted: tender, now he can eat it all |
| HNL-DF-0006 | i0078 P1, i0080 P5, i0081 | アボカドフライバーガー ("fried avocado burger") | tall, right-hand page after a turn | hands, then knife and fork | shown: filling slides out; he praises meat, lettuce and bun and never mentions avocado |
| HNL-DF-0007 | i0092 P3, i0093–i0095 | ドライカレー ("dry curry"), present | large panel after a turn; one page for one spoonful; one panel per ingredient | loosened, scooped, ingredient by ingredient | shown: approved by eye, recognised by taste; finishing not shown |
| HNL-DF-0008 | i0098 P5, i0099 P8 | ドライカレー ("dry curry"), remembered | small middle-tier panel, no flourish | last mouthfuls forced down with coffee | asserted: no taste at all; same dish and same usual set |
| HNL-DF-0009 | i0112 P1, i0114–i0115 | strawberry pancakes; banana pancakes with chocolate sauce and vanilla ice cream | tower of cream with a boom | cut, shared, fed to each other | shown: shock at the amount of cream; praise only in role |
| HNL-DF-0010 | i0130 P2, i0131, i0132 P1 | 横手やきそば ("Yokote yakisoba"), large portion | right-hand page after a turn; egg, pickles, sauce named | noodles alone, then with yolk | shown: slurping over an empty view; asserted: so good |
| HNL-DF-0011 | i0142 P1, i0143, i0148 P1 | サバの味噌煮定食 ("set meal of mackerel simmered in miso") | large panel after a turn; eleven-panel page of eating | fish, rice, both fast; rice against a bone | shown: every dish empty; asserted: flaky, well soaked |
| HNL-DF-0012 | i0136 P1 | ハンバーグ ("hamburger steak") at home | same scale and position as the later mackerel, with a crash | not shown being eaten | shown: dismay at the wrong dish, not poor food |

### Taste and eating assertions

| Assertion | Speaker; layer | Claim | Reliability and framing | Corroborating or contrary page evidence |
|---|---|---|---|---|
| HNL-TA-0001 | Hiroshi; thought | the taste is already guaranteed (i0012 P4) | inferred from order volume before eating; comic certainty | later pleased; order volume is not evidence of flavour |
| HNL-TA-0002 | Hiroshi; thought | katsudon delicious (i0016 P7) | sincere | clean bowl, 「大満足だ」 ("Completely satisfied") (i0020 P1–P2) |
| HNL-TA-0003 | Hiroshi; thought | curry hot and delicious, then only pain (i0031 P4, i0032 P1) | sincere; drawn exaggeration | no taste remark after i0032; syrup needed |
| HNL-TA-0004 | Hiroshi; thought | hamburger sushi soft, juicy and good after all (i0046 P5, i0047 P1) | sincere, with bravado | orders more; enjoys its impropriety too |
| HNL-TA-0005 | Hiroshi; thought | steak tender; fat and searing well matched (i0063 P4–P5) | sincere, inside the warrior role | absorption (i0064 P6) |
| HNL-TA-0006 | Hiroshi; thought, then speech | burger juicy, crisp, rich; 「おいしかった」 ("It was delicious") to Haruka (i0080 P5, i0084 P4) | sincere; the only spoken praise of the food to a server | full satisfaction claimed at i0084 P3; empty plate not drawn |
| HNL-TA-0007 | Hiroshi; thought | dry curry tastes as it did long ago (i0094 P1, i0095 P8) | sincere; rests on memory | his own report that the last remembered plate had no taste |
| HNL-TA-0008 | Hiroshi; caption | the remembered dry curry had no taste (i0099 P8) | retrospective SELF_REPORT; describes a state of mind | boy eats and swallows with coffee |
| HNL-TA-0009 | Hiroshi as Hirotan; speech | pancake fluffy, cream and strawberry good together (i0114 P9) | spoken in role | out of role he mentions only fullness (i0116 P4) |
| HNL-TA-0010 | Hiroshi; cry | yakisoba so good (i0132 P1) | sincere; nobody present | bliss (i0132 P4); box not shown empty |
| HNL-TA-0011 | train passenger, then Hiroshi; speech, thought | mackerel flaky and well soaked in flavour (i0134 P4, i0142 P4, i0143 P2) | Hiroshi repeats the stranger's two qualities in the same order | every dish empty (i0148 P1) |

### Venues

| Venue | Name as shown | Type as page-presented | Reference status | Location markers | Recurrence | Meals |
|---|---|---|---|---|---|---|
| HNL-V-0001 | かつだ。 | tonkatsu chain | PAGE_NAMED | street sign, unfamiliar district | a chain where he has eaten before; not entered | HNL-M-0001 (rejected) |
| HNL-V-0002 | そば処 旨杉屋 (うますぎや; "Umasugiya soba shop") | independent soba shop with deliveries | PAGE_NAMED | unfamiliar district (i0008, i0013 P2) | none | HNL-M-0001 |
| HNL-V-0003 | probably CURRY AMANO; lettering stylised and cropped | curry restaurant, counter seats | PAGE_DEPICTED_MARK, name MODERATE | found by telephone | none | HNL-M-0002 |
| HNL-V-0004 | 回転寿司 くるりん寿司 ("Kururin Sushi") | conveyor-belt sushi restaurant | PAGE_NAMED | near his home (i0037 P2) | used by the family before (i0038 P2) | HNL-M-0003 |
| HNL-V-0005 | 立ち食いステーキ 厚切りキング ("Standing Steak Atsugiri King") | standing steak restaurant | PAGE_NAMED | reached after he leaves a tall office building (i0054) | known to him, not visited before | HNL-M-0004 |
| HNL-V-0006 | American Hamburger (window) | hamburger restaurant with table service | PAGE_DEPICTED_MARK; name or description not settled | street | he says he will come again; not seen again in V01 | HNL-M-0005 |
| HNL-V-0007 | COFFEE サンフラ… ("Coffee Sanfura…") | old coffee shop | PAGE_DEPICTED_MARK, name incomplete (i0086, i0100 P1) | residential streets | none | HNL-M-0006 |
| HNL-V-0008 | no name shown | coffee shop of his high-school years | UNNAMED | remembered; probably within reach of Akita City (i0097 P7), MODERATE | remembered only | HNL-M-0006 (memory) |
| HNL-V-0009 | Pancake Sweet Magic | pancake shop | PAGE_NAMED | queue on the street | wishes to return with the family (i0116 P5) | HNL-M-0007 |
| HNL-V-0010 | truck with a banner for 横手やきそば ("Yokote yakisoba") | food truck | GENERIC | row of trucks in an office district | none | HNL-M-0008 |
| HNL-V-0011 | no name shown | underground recess with table, chairs and skylight; not a restaurant | UNNAMED | below the office district | none | HNL-M-0008 (place of eating) |
| HNL-V-0012 | 大窓屋 (no reading printed) | eating place, ごはん処 ("rice-meal restaurant") | PAGE_NAMED | reached on foot from the office | remembered from before; left without eating (i0138) | HNL-M-0009 (rejected) |
| HNL-V-0013 | no full name | pub with a hamburger-lunch week | UNNAMED | near HNL-V-0012 (i0139 P2) | none | HNL-M-0009 (rejected) |
| HNL-V-0014 | …小料理 ("small dishes"; curtain partly hidden) | small restaurant run or served by an older woman | PAGE_DEPICTED_MARK, name incomplete | near the others (i0140 P2) | none | HNL-M-0009 |
| HNL-V-0015 | 野原家 ("Nohara household") in a caption | home | PAGE_NAMED | house front (i0036 P5, i0135 P8), interior (i0136) | i0036, i0100 P7, i0135, i0136 | dinner of HNL-DF-0012 |

### Stated principles

Thirteen of these rows commit him to something about his lunch and are graded in [the V01 reading](readings/HNL_V01_DEEP_READING.md#6-choice-and-conduct): HNL-SP-0002 to HNL-SP-0006, HNL-SP-0008 to HNL-SP-0011 and HNL-SP-0013 to HNL-SP-0016. Nine are followed, four of them after nearly lapsing or with help, and four are broken. They are a selection by the rule stated in the reading, so the figures are not rates. In rows of the first schema, "SUPPORTED for this meal" means only that the statement was followed on its one occasion, and ABANDONED that it was broken, whether or not he renounces it.

| Principle | As stated; layer | Scope | Consistent and inconsistent conduct | Framing | Status | Claims |
|---|---|---|---|---|---|---|
| HNL-SP-0001 | A pro at lunch consults the day's condition and his wallet, judges quickly and finds a shop in unfamiliar territory (i0006 P1); caption | a task and a claim to situational judgement | largely met in ch. 1; wallet clause applied in ch. 4 (i0055 P5–P7); little cited elsewhere | UNRESOLVED: earnest, hedged by いわば ("so to speak") | CONTESTED | HNL-C0001 |
| HNL-SP-0002 | Katsudon properly means a soba shop (i0008 P6); thought | choice of shop; KIND: katsudon | FOLLOWED_AFTER_LAPSE_OR_WITH_HELP: nearly leaves, stopped by an overheard order (i0011); no second occasion in V01 | SINCERE | OPEN | HNL-C0002 |
| HNL-SP-0003 | What is served, he eats without leaving any (i0019 P3); thought | food served to him | followed that day; usually leaves ramen soup (i0049 P5); not cited again | SINCERE | CONTESTED as a habit | HNL-C0002 |
| HNL-SP-0004 | Semi-hot, because greater heat hides the flavour (i0027 P2, P5); thought | this order | broken (i0030 P1) | DEFLATED | ABANDONED | HNL-C0002 |
| HNL-SP-0005 | Not one part of the order can be changed (i0027 P6); thought | this order | broken twice (i0030 P1, i0033 P5) | DEFLATED | ABANDONED | HNL-C0002 |
| HNL-SP-0006 | A man holds to his own exacting preferences (i0028 P5–P6); thought | eating curry; men | broken two pages later (i0030 P1) | DEFLATED | ABANDONED | HNL-C0002 |
| HNL-SP-0007 | For a man, adapting to circumstances matters too (i0030 P3); thought | excuse for a change already made; GENERAL; commits him to NONE | adaptation is practised in six chapters (2, 4, 5, 7, 8, 9) without being named | IRONIC in placing | OPEN | HNL-C0001 |
| HNL-SP-0008 | He must finish because he is watched (i0033 P1); thought | this meal | followed after considering defeat, with syrup (i0034 P3–P6) | DEFLATED: nobody is watching | SUPPORTED for this meal | HNL-C0002, HNL-C0010 |
| HNL-SP-0009 | The classic order of sushi; sushi is a traditional food (i0039 P6, i0040 P1); thought | order of dishes | followed for the first servings, broken i0045 P4, renounced i0050 P2 | DEFLATED | ABANDONED | HNL-C0002 |
| HNL-SP-0010 | A true warrior never gives up (i0065 P6); thought | hardship; the warrior role | followed with the shop's reheating service; wording returns without the role in ch. 9 | IRONIC in scale | SUPPORTED for this meal | HNL-C0002 |
| HNL-SP-0011 | Choose the dish now seldom seen (i0089 P5–P6); thought | this menu | followed (i0090 P5) | SINCERE | SUPPORTED for this meal | HNL-C0002 |
| HNL-SP-0012 | When in Rome, do as the Romans do (i0110 P1); thought, a proverb | behaviour in the pancake shop | adopted, lapses at i0112, resumed, dropped after the meal | IRONIC in extension | SUPPORTED for this meal | HNL-C0001 |
| HNL-SP-0013 | Someone from Akita can hardly not eat it (i0120 P3); spoken with nobody addressed | this banner | followed (i0120 P5) | SINCERE | SUPPORTED for this meal | HNL-C0002 |
| HNL-SP-0014 | Tea goes with yakisoba (i0121 P6); spoken with nobody addressed | drink | followed after nearly forgetting (i0132 P2) | SINCERE | SUPPORTED for this meal | HNL-C0002 |
| HNL-SP-0015 | Miso mackerel today, no matter what (i0137 P1–P2); thought, then told to juniors as a destination (i0137 P6) | this lunch | followed: refuses ramen and grilled mackerel | SINCERE, enlarged | SUPPORTED for this meal | HNL-C0002 |
| HNL-SP-0016 | He must not give up over the bone (i0145 P7); thought | this task | followed (i0146 P4) | IRONIC in scale | SUPPORTED for this meal | HNL-C0002 |
| HNL-SP-0017 | Not enjoying a popular shop is wasteful and rude to it (i0110 P5–P6); spoken to Kawaguchi | a visit to a popular shop | leads to the role; the only norm about eating out stated to a companion | UNRESOLVED | OPEN | HNL-C0004 |
| HNL-SP-0018 | 「うまいものはうまい!!」 ("What's good is good!!") (i0047 P1); thought | excuse for a lapse already made; GENERAL; commits him to NONE | orders more dishes that he calls unrefined and drops the tradition (i0050 P2); not cited again in V01 | SINCERE; its placing is ironic | OPEN | HNL-C0001 |

### Prices and times

| Record | Amount or limit | Source layer; asserter | Effect on choice |
|---|---|---|---|
| HNL-PT-0001 | katsudon 700 yen, mini zaru 100 yen (i0008 P1, i0013) | sample tag, menu | the small addition persuades him; no price shown for the chain |
| HNL-PT-0002 | two o'clock after an overrun call (i0037 P2–P3) | caption, thought; Hiroshi | the shop is empty, so he enters |
| HNL-PT-0003 | fatty tuna and tiramisu 200 yen each (i0043, i0050) | screen, thought | measures indulgence and rivalry with a child |
| HNL-PT-0004 | steak 1,200, 1,800 and 2,400 yen; over an unstated lunch budget (i0055 P1–P6) | price board; Hiroshi | settles on the lowest legible price; to be balanced later |
| HNL-PT-0005 | important meeting about to begin (i0068 P5) | speech; department head | ends the celebration |
| HNL-PT-0006 | Napolitan 890, pilaf 850, dry curry 850 yen, each with a drink (i0089 P1) | menu | no remark; price does not decide |
| HNL-PT-0007 | 20 minutes in the queue, 15 more at the table (i0106 P1, i0108 P6, i0109 P1) | caption, speech, thought | lunch time is consumed by waiting |
| HNL-PT-0008 | rice refill free (i0147 P6) | speech; the woman of the shop | removes the crisis over rice |
| HNL-PT-0009 | grilled mackerel set 850 yen (i0138 P6) | sign | rejected for its preparation, not its price |

### Page and sequence form

| Form | Images | Literal description and feature | Proposed effect; label and confidence | Rival account | Related IDs; reading |
|---|---|---|---|---|---|
| HNL-F-0001 | i0005–i0148 | nine chapters of sixteen pages; roundel, portrait and dish on a left-hand opening page; 「おしまい」 ("The end") on a right-hand closing page | each closing turn occupies the same position; INFERENCE MODERATE | serial page allotment | HNL-C0009; [section 10](readings/HNL_V01_DEEP_READING.md#10-page-form) |
| HNL-F-0002 | i0015, i0031, i0061; i0078, i0092, i0112, i0130, i0142 | served dish in a large panel: facing left page in ch. 1, 2, 4; overleaf on a right page in ch. 5–9; ch. 3 spreads several displays | teaches a slot that ch. 9 fills with the wrong dish (i0136 P1); INFERENCE MODERATE | convention that needs no teaching | HNL-DF-0012; [section 10](readings/HNL_V01_DEEP_READING.md#10-page-form) |
| HNL-F-0003 | at least 23 panels in all nine chapters, e.g. i0010, i0017 P8, i0045 P6, i0099 P7 | eyes blacked out, mouth open or grim | makes unequal events briefly absolute to him; INFERENCE MODERATE | stock shorthand for shock | HNL-C0012; [section 10](readings/HNL_V01_DEEP_READING.md#10-page-form) |
| HNL-F-0004 | i0028/i0029, i0032/i0033, i0054/i0055, i0136/i0137 | facing pages set a belief beside what contradicts it | the reader sees the contradiction with the belief; INFERENCE MODERATE | ordinary scene layout | HNL-C0003; [section 10](readings/HNL_V01_DEEP_READING.md#10-page-form) |
| HNL-F-0005 | i0128/i0129, i0146/i0147 | the same object drawn plainly, then exalted | the object stays while its presentation enlarges; INFERENCE MODERATE | convention for joy | HNL-C0001; [section 10](readings/HNL_V01_DEEP_READING.md#10-page-form) |
| HNL-F-0006 | i0090–i0094, i0097–i0099 | the same order served twice, by a trembling and a steady hand; frontal eating pose repeated (i0093 P1, i0099 P8) | joins the present pleasure to the remembered loss; OBSERVATION HIGH, design INFERENCE LOW to MODERATE | ordinary café drawing; a glass alone also at i0111 P6, a drink set down as he orders at i0141 P2 | HNL-C0008; [ch. 6](readings/HNL_V01_DEEP_READING.md#ch6-第6話-ドライカレーの流儀-i0085i0100) |
| HNL-F-0007 | i0099 P2–P7 | six panels without a word from him | trouble that gives him nothing to manage; INFERENCE MODERATE | love scenes are conventionally silent; one wordless dismay at i0020 P8 | HNL-C0008; [ch. 6](readings/HNL_V01_DEEP_READING.md#ch6-第6話-ドライカレーの流儀-i0085i0100) |
| HNL-F-0008 | i0071–i0084 | a second person's thoughts and view; labels with arrows (i0074 P3, i0083 P2) | reader alone holds both halves of a misunderstanding; INFERENCE HIGH | farce of errors | HNL-C0006; [ch. 5](readings/HNL_V01_DEEP_READING.md#ch5-第5話-ハンバーガーの流儀-i0069i0084) |
| HNL-F-0009 | i0111 P4–i0115 P7 | voices, then faces, hair and lettering redrawn in girlish style | imitation becomes absorption; INFERENCE MODERATE | comic escalation; stubble kept | HNL-M-0007; [ch. 7](readings/HNL_V01_DEEP_READING.md#ch7-第7話-パンケーキの流儀-i0101i0116) |
| HNL-F-0010 | i0059 P2–i0061 P3 | prehistoric hunt; the kill omitted; spit answered by iron plate | a fantasy that exists for the feast; INFERENCE MODERATE | page economy | HNL-SP-0010; [ch. 4](readings/HNL_V01_DEEP_READING.md#ch4-第4話-ステーキの流儀-i0053i0068) |
| HNL-F-0011 | i0143 | eleven panels, slanted gutters | haste seen before he admits it; INFERENCE MODERATE | relish | HNL-M-0009; [ch. 9](readings/HNL_V01_DEEP_READING.md#ch9-第9話-サバ味噌の流儀-i0133i0148) |

### Lettering

| Lettering | Region | Form and gloss | Class; attribution | Limit |
|---|---|---|---|---|
| HNL-L-0001 | every chapter opening and end | roundel "Style of Hiroshi Nohara LUNCH" with chapter title; 「おしまい」 ("The end") | title apparatus | no narrative voice |
| HNL-L-0002 | i0010 P4, i0031 P2, i0036 P2 against all other uses | 俺 for usual オレ ("I", casual masculine) | thought; Hiroshi | too few to interpret |
| HNL-L-0003 | i0019 P3, i0023 P2, i0028 P6, i0137 P2 | ゴゴゴ (a rumble of menace) | effect beside resolutions about food | conventional effect; comic scale |
| HNL-L-0004 | i0074 P3, i0083 P2 | 「ひろしの目線」 ("Hiroshi's line of sight"); boxed notes on the dropped knife | third-person labels | only ch. 5; clears him over the knife alone |
| HNL-L-0005 | i0097 P3, P5, P6; i0098 | lighter type for speech in the memory | remembered speech | marks time, not reliability |

### Patterns

| Pattern | Proposed relation | Occurrences | Counter-instances checked | Variation | Competing account | Effect | Claims |
|---|---|---|---|---|---|---|---|
| HNL-FP-0001 | これこれ ("This is it") or a variant marks a match between food and an idea of it | ch. 1, 4, 8, 9 before eating (i0015 P2, i0062 P5, i0130 P2, i0142 P2); ch. 2, 6 while eating (i0031 P4, i0095 P7) | absent in ch. 3, 5, 7, and for the expected sea bream of ch. 3 | sight or taste | common phrase | OPEN | none |
| HNL-FP-0002 | Misae announces dinner in one fixed form | i0020 P8, i0052 P6, i0100 P4 | ch. 9: he asks, she agrees, then serves another dish | reconciliation, penalty, routine | economical way to close a food story | supported for ch. 1, 3, 6 | HNL-C0005 |
| HNL-FP-0003 | The last page punctures his satisfaction | i0020, i0036, i0052, i0068 | ch. 5–9 leave it intact or restore it | home three times, work once | ordinary punch line | supported for ch. 1–4 only | HNL-C0009 |
| HNL-FP-0004 | Being seen affects how he eats or behaves | threat i0011 P6, i0047 P4, i0105 P6, i0127 P4; hope i0098 P1; both ch. 2 (i0033 P1, i0035 P5) | ch. 4: no such thought; ch. 5: he does not understand a real watcher's alarm | threat, hope | comic self-consciousness | supported | HNL-C0010 |
| HNL-FP-0005 | Overheard talk changes a lunch | i0011 P5 (keeps him), i0029 (heat), i0098 P7 (removes taste), i0134 (gives appetite) | ch. 3, 4, 7, 8 | four different directions | plot convenience | OPEN | HNL-C0001 |

## Channel and update rules

Every claim separates what the page shows, what a participant asserts and what the analyst infers. No record can certify how a dish tastes, whether it is good value or how it is made. A real establishment or product named on the page is recorded in its exact on-page form; it is not looked up, verified, compared with the real business, reviewed or recommended. A stated principle is that person's account; it becomes a demonstrated pattern only when checked conduct supports it, and exceptions stay attached. Patterns start only after recurrence; a familiar food-manga device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether memory of the parent work, an adaptation or outside restaurant knowledge has shaped any meal, venue, principle or form claim, reread stated principles against conduct at their own horizons, and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| HNL-MA-001 | No pages, panels, lettering or menu text inspected | V01 INSPECTED; V02–V15 NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| HNL-MA-002 | Episodic format, lunch premise and stated code unverified | CONFIRMED FOR V01; the code is occasional | First-volume review confirms, narrows or retires the meal, venue, principle and price/time schemas |
| HNL-MA-003 | Image-count change at volume 07 unexplained | NOT_ASSESSED | Classify before any volume 07 form record rests on it |
| HNL-MA-004 | Layout, facing pages and colour of the digital edition unverified | VERIFIED FOR V01 | Verify before any spread, page-turn or colour claim |
| HNL-MA-005 | Real-world venues, products and dishes not verified externally | SOURCE_SCOPE_LIMIT | Page evidence only; no outside lookup, review or recommendation |
| HNL-MA-006 | Parent work and adaptations not admitted | SOURCE_SCOPE_LIMIT | No external fact or event claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| HNL-MH-001 | 2026-12-11 | Initialized meal, food, taste, venue, principle, price/time, form, lettering and pattern schemas | No meal, food, venue, principle or form finding |
| HNL-MH-002 | 2026-12-28 | Added V01 records in all nine record types | 9 meals, 12 foods, 11 assertions, 15 venues, 17 principles, 9 price or time records, 11 forms, 5 lettering records, 5 patterns; no schema retired |
| HNL-MH-003 | 2026-12-28 | [First-volume architecture review](audits/HNL_V01_ARCHITECTURE_REVIEW.md): schemas amended from V02 | Chapter comparison added; principle, venue, depicted-food and form records narrowed; taste-assertion, price/time and lettering records retired for new rows; no V01 row changed |
| HNL-MH-004 | 2026-12-28 | Corrections to V01 rows from the closure review, made after HNL-MH-002 and before acceptance | HNL-SP-0018 added, so that V01 has 18 principles; HNL-SP-0002, HNL-SP-0007, HNL-F-0006 and HNL-FP-0004 corrected; English added to dish and venue names. HNL-SP-0002, HNL-SP-0007 and HNL-SP-0018 use the amended words for reach, conduct and status; every other V01 row keeps the first schema until the V02 reclassification |
