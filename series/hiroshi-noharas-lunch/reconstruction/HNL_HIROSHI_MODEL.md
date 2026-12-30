---
artifact_id: "HNL_HIROSHI_MODEL"
artifact_type: character_reconstruction_model
status: draft_noncurrent
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
supersedes: []
superseded_by: []
subject: "Hiroshi Nohara (野原ひろし)"
analysis_subject_id: null
state: "Hiroshi@V14"
continuity: "野原ひろし 昼メシの流儀, manga, Japanese edition"
source_boundary: "HNL-JP-V01-W01 through HNL-JP-V14-W01, without chapters 56, 78, 81 and 122"
temporal_boundary: "chapters 1 to 126, without chapters 56, 78, 81 and 122"
basis_commit: "41ac20b7ff75f82b2f27e874fd35d4e1a796ee95"
model_version: "1.2"
inspection_lanes: ["project records (chapter readings and ledgers)", "page images, single pages, where named"]
excluded_evidence: "chapters 56, 78, 81 and 122; everything after chapter 126; the parent work and adaptations"
---

# Hiroshi Nohara (野原ひろし) — Operational Reconstruction Model

## 1. Executive Character Profile

Hiroshi Nohara is thirty-five, a subsection chief (係長) who works in sales at Futaba Trading (双葉商事). He lives in Kasukabe with his wife Misae, his son Shinnosuke, who is five, and his daughter Himawari, who is not yet one. The manga *Nohara Hiroshi: Hirumeshi no ryūgi* follows him through one lunch in each chapter. The reader hears nearly everything he thinks; the people around him hear very little of it. This model covers chapters 1 to 126 except for four, and describes what he can be expected to do, say and think when a situation of a known kind returns.

In thought he is quick, exact and sure of himself. He knows why a dish is good, what a stranger is feeling and what other people think of him. About the dish he is usually right, about the people often wrong, because he asks readily how a thing is made and hardly ever what a person means. Aloud he is short and polite. What he leaves out is nearly always the reason: he tells his wife that he would like a certain dish tonight and not why, he asks a dejected stranger to lunch and gives curiosity about the food as his ground, he puts up with a cold room and says that he is perfectly fine. When he believes that others are judging him, he does something to correct the judgement, sometimes at his own expense, although nobody has uttered it. When a superior, a client, a host or his wife names a fault of his, he usually apologises first; a junior who does so is met with a defence. When only he knows of the fault, he repairs it and keeps silent.

Three circumstances change this. Alone and unobserved he follows his own taste and enjoys doing so. With his junior Kawaguchi he is blunt, gives orders and pronounces verdicts, though even there he seldom says plainly that he has been wronged himself. And he speaks up, to a superior or a stranger, when he has been dared or asked, when something that he values is about to be taken away, or when a word is for somebody else's good.

The most consequential uncertainty concerns the source of the pattern. The series is built on the contrast between a talkative mind and a quiet mouth, and on misunderstandings that end in a joke. How much of the silence and of the error belongs to this man, and how much to the form in which he is presented, cannot be decided from the chapters alone. No chapter puts anything grave at stake, so that the model has nothing to say about grief, danger, the loss of his post or an open quarrel with his wife.

## 2. Scope, Evidence Basis and Model Boundaries

**Subject and period.** The model describes Hiroshi as he appears in V01 to V14, chapters 1 to 126, without chapters 56, 78, 81 and 122; that makes 122 chapters. No subject ID has been assigned. One state is modelled, `Hiroshi@V14`; section 4 explains why the fourteen volumes do not require several, and names two points at which early and late volumes should be treated differently.

**Evidence.** The occasions, with locators, stand in the [evidence map of Hiroshi](HNL_HIROSHI_EVIDENCE_MAP.md), whose entries are cited here as HIR-3-01 and so on. The map rests on the project's readings of all 122 chapters and on the ledgers of persons and of meals. For this model 74 of the chapter readings were read in full and the other 48 in the passages on which a rule depends, and sixteen pages were inspected as images: V05 i0122, V07 i0069, V08 i0035, V08 i0134, V08 i0149, V09 i0018, V09 i0054, V10 i0067, V11 i0113, V12 i0046, V12 i0070, V13 i0070, V13 i0115, V13 i0138, V14 i0121 and V14 i0137. The sign † after a locator means that the wording or gesture was checked on the page, for the map or for this model. Everything else depends on the records and shares their possible errors.

| Material | V01–V05 | V06–V10 | V11–V14 |
|---|---|---|---|
| Chapter readings | [V01](../readings/HNL_V01_DEEP_READING.md), [V02](../readings/HNL_V02_DEEP_READING.md), [V03](../readings/HNL_V03_DEEP_READING.md), [V04](../readings/HNL_V04_DEEP_READING.md), [V05](../readings/HNL_V05_DEEP_READING.md) | [V06](../readings/HNL_V06_DEEP_READING.md), [V07](../readings/HNL_V07_DEEP_READING.md), [V08](../readings/HNL_V08_DEEP_READING.md), [V09](../readings/HNL_V09_DEEP_READING.md), [V10](../readings/HNL_V10_DEEP_READING.md) | [V11](../readings/HNL_V11_DEEP_READING.md), [V12](../readings/HNL_V12_DEEP_READING.md), [V13](../readings/HNL_V13_DEEP_READING.md), [V14](../readings/HNL_V14_DEEP_READING.md) |
| Persons | [ledger](../HNL_PERSON_RELATIONSHIP_LEDGER.md) | [ledger](../HNL_PERSON_RELATIONSHIP_LEDGER_V06_V10.md) | [ledger](../HNL_PERSON_RELATIONSHIP_LEDGER_V11_V15.md) |
| Meals and places | [ledger](../HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER.md) | [ledger](../HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V06_V10.md) | [ledger](../HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V11_V15.md) |

**Locators.** `Ch.41, V05 i0088 P4` means chapter 41, volume 5, page image 88, panel 4 in reading order. Image numbers begin anew in each volume. Every volume holds nine chapters: V01 has 1 to 9, V02 has 10 to 18, and so on to V14 with 118 to 126. A bare number in brackets is a chapter; its locator stands in the map entry named beside it.

**Interiority.** Thoughts, captions and dreams are printed and therefore known, but only to the reader. In this model "thinks" refers to printed thought or a first-person caption, "says" to words that somebody in the scene can hear, and "does" to drawn conduct. What Hiroshi says or thinks about himself is a self-report and may be false. An unprinted motive is marked as an inference.

**Words of judgement.** `OBSERVED` marks a single observation, `CANDIDATE_POLICY` a recurring mechanism that has not been tested. No rule here has been validated, and none is promoted. Confidence (HIGH, MODERATE, LOW, OPEN) is given for an application at a distance: D0 is a situation that the source shows, D1 the same kind of situation with a changed detail, D2 a new situation in the same world and state, D3 a situation outside it.

**Routine of the series.** The following recurs in most chapters and is no finding about the person: a man wonders what to eat, finds a shop, describes the dish in thought, is delighted and leaves; a last page or two then overturns something. No kitchen's dish turns out bad in any chapter. The rules below try to say what this man does beyond the routine; where a rule partly repeats it, the rule says so.

**Where the model treats what.** The list follows the dimensions and scenario types used in the project for judging evidence. It assigns no grades.

| Dimension or scenario | Place in this model |
|---|---|
| PSYCHOLOGICAL_MODEL | 1, 3, 6, 7 |
| LONGITUDINAL_STATE; TEMPORAL_SPECIFICITY | 4; HIR-R18 |
| VOICE_REGISTER; scenario DIALOGUE | 8 |
| MUNDANE_BEHAVIOR; scenario MUNDANE_SOCIAL | HIR-R01 to R05, 10.1 |
| RELATIONSHIP_CONDITIONING; scenario ROMANCE_RELATIONSHIP | 9; HIR-R17; 10.6 |
| INTERIORITY | 2, 6, 8.3 |
| CONFLICT_BEHAVIOR | HIR-R07, R08; the order at the end of 7; 10.4 |
| ETHICAL_DELIBERATION (dimension and scenario) | 6; HIR-R11, R14; 10.5 |
| HUMOR_PLAY | HIR-R06, R15; 10.3 |
| SOURCE_COMPLETENESS; NEGATIVE_EVIDENCE | 2, 11, 12 |
| Scenario PROFESSIONAL_CONTEXT | HIR-R04, R13; 10.2 |
| Scenario CROSS_SCENARIO | 12 |

## 3. Stable Dispositions

Five dispositions recur across the volumes. Each is stated with what he does under ordinary conditions and what becomes of it under pressure.

**He is open to things.** An unknown name, a rare dish or somebody else's relish draws him, and he takes it over what he knows (HIR-R01). Strange food that looks wrong to him is tried and then enjoyed: he objects in thought, takes a bite and reverses his opinion in sixteen chapters (HIR-7-06). When a leaflet contradicts the way he has always eaten saury, he defends nothing and tries the new way at that meal (Ch.46, V06 i0011 P2–P6). Under pressure of time or fear the openness narrows. He then rejects shops at a glance (Ch.15, V02 i0091), and a ramen shop with a severe reputation keeps him out three times before he goes in (Ch.109, V13 i0006 P3).

**He is quick to complete a person.** A look, a rank, a half-heard word become a finished story, and he acts on it (HIR-R05). Under ordinary conditions this produces harmless errors. Under fear it produces a whole plot, as when a chairman with a loud voice becomes a gangster (Ch.89, V10 i0125 P4–i0138 P3). One kind of judgement is mostly sound: he sees when somebody at work is strained (Ch.94, V11 i0065 P5; Ch.104, V12 i0081 P1; Ch.117, V13 i0150 P5). Even there he can err: in a ninja house he pities one man for work that is shared by five brothers (Ch.88, V10 i0114 P6).

**He wants to be thought well of.** He imagines his wife seeing him in a better light if he won a prize (Ch.63, V07 i0140 P4), a junior respecting him after an expensive meal (Ch.21, V03 i0040 P5), colleagues laughing at his puns (Ch.36, V04 i0140 P6). Alone the wish is a pleasant daydream. Before others it governs what he orders, how he sits and what he keeps back (HIR-R06, R07, R09).

**He is dependable where a single act is wanted.** A call from a client, a forgotten envelope or a colleague with too many boxes sets him in motion at once and without complaint aloud (HIR-R04, R13, R14). Where a duty has no moment at which it must be met, he takes it up in words and lets the lunch crowd it out (Ch.108, V12 i0142–i0154).

**He is attached to his family and does not say so to them.** The attachment is among the best supported facts about him: the thought of losing wife and children seems to strike him harder than that of a transfer or of the house (Ch.69, V08 i0102 P5–P7; INFERENCE, MODERATE), and a luxurious lunch among a client's rich acquaintances ends in the wish to eat the same kind of sushi with his family that evening (Ch.103, V12 i0070†). He expresses it by buying, cooking, coming home early and, once, in a written message (Ch.6, V01 i0100 P7). The reason stays with him (HIR-R17).

Two narrower explanations deserve to be kept in view. The silence towards clients, superiors and shops belongs in part to his role as salesman and customer, since he is less silent with Kawaguchi. The certainty of his judgements about people belongs in part to his being alone, since in the company of someone he likes he does sometimes ask in the end, at table (Ch.90, V10 i0152 P5) or in the street afterwards (Ch.84, V10 i0054 P6).

## 4. Developmental States

**One state.** From chapter 1 to chapter 126 his age, post, family and home do not change. The chapters are nearly self-contained, and he begins most of them as if the last had not happened (HIR-R18). A model divided into volumes would suggest developments that the pages do not show. `Hiroshi@V14` therefore holds for any point between chapters 1 and 126, with the two reservations below and with the bonds dated as in the table.

**Reservation 1, `Hiroshi@V01–V05`.** In the first five volumes he seldom asks staff even about an unclear dish; from V06 on such questions are common (HIR-7-17). Cause: `UNRESOLVED`. The later chapters more often seat him with company or give the staff something to explain, so the change may lie in the occasions. For a scene set in V01 to V05 a question to the staff should be given LOW instead of MODERATE confidence.

**Reservation 2, `Hiroshi@V11–V14`.** The occasions on which he speaks for somebody else's advantage lie mostly late: a proposal to a quarrelling father and son (Ch.93, V11 i0053 P6†), the question whether the robots' pace is hard on their manager (Ch.104, V12 i0081 P1), an objection to a bill that is too low (Ch.117, V13 i0154 P2), the rescue of five trainees (Ch.124, V14 i0121 P7†). This concerns words. The help itself had been asked of him in 117, and in 124 he had been told that it was his duty; unasked acts of help are spread over V01 to V11 (R14). Earlier forms of speaking for others are the reproof of a superior who scolds in public (Ch.69) and the argument for a client's product (Ch.85). Whether he has grown bolder or has merely been given more such occasions is `UNRESOLVED`; growing boldness has LOW confidence.

**Before the first chapter.** Later chapters tell of a shy schoolboy in Akita who never spoke to the waitress he admired (Ch.6), of poor and lonely first years in Tokyo (Ch.18), and of a senior who took him to a stand-up soba shop about ten years ago, until he won his first contract (Ch.35). These are memories in his own voice, `REVEALED_NOT_NEW`: the reader learns of them, he has known them all along, and the family is not shown to know them.

**Changes that carry.** The causes are named by the terms DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, REVEALED_NOT_NEW and UNRESOLVED.

| Change | When | Cause | What carries forward |
|---|---|---|---|
| The Okinawan proprietor turns from a man with whom he only exchanges orders into an acquaintance whose family quarrel he helps to settle for a while | Ch.43, 65, 93 | RELATIONSHIP | The person, his history and a dish that Hiroshi can recommend (Ch.101, V12 i0033 P1) |
| Akushion, a dejected wrestler whom he treats, becomes the owner of a shop and returns the lunch | Ch.61, 113 | RELATIONSHIP | The bond; Hiroshi learns that the lunch kept the man in Japan |
| Takagiri, first a new employee under his care, later teaches him to use an AI | Ch.21, 119 | RELATIONSHIP, KNOWLEDGE | The person. Hiroshi can now be taught by him; the warning he receives does not hold |
| A feared ramen shop loses its terror | Ch.109, 121 | KNOWLEDGE | The shop, as a recommendation. The insight that he had frightened himself does not carry: rough strangers frighten him again (Ch.112, 117) |
| A scolding for a messy kitchen makes him clean up after himself | Ch.80, 111 | KNOWLEDGE | The one lesson about conduct that the pages connect across volumes |
| He contradicts the department head once | Ch.120, V14 i0050 P5† | CONTEXT (the lunch boxes are at stake) | Nothing: in Ch.124 he again keeps from him what he has done |
| Misae's packed lunches begin and end | Ch.99 | UNRESOLVED | He is not shown asking why they ended |

**Changes that are announced and do not carry.** After a good lunch he often draws a lesson: to take on new things without fear of failure (Ch.11), to leave the telephone at the office now and then (Ch.40), to ask about clients beforehand (Ch.89), to ask his colleagues regularly (Ch.120). None is named again, and some are contradicted soon afterwards. In V14 his thoughts and the captions repeatedly speak of an "update" (アップデート) of his person; twice a blunder follows at once (Ch.119, 121). Such lines should be treated as mood at the end of a meal and not as a new state.

## 5. Situational Modifiers

The conditions in the table last for part of a chapter. None of them has been shown to outlast it. The entries refer to section 5 of the map.

| Condition | What it changes | When it ends |
|---|---|---|
| Hunger after a missed breakfast (HIR-5-01) | He orders more than he can comfortably eat, and HIR-R02 then has him finish it | When he is overfull (Ch.1, 12, 29) |
| Haste (HIR-5-04) | Shop and dish are chosen for speed; he orders without attention, burns his mouth, forgets a fork, and once passes a junior who wants company (Ch.110). The way of tasting is hardly affected, since he forgets the hurry once the food pleases him | With the first good mouthfuls, or at the appointment |
| Cold (HIR-5-05) | Any warm food will do; his language shrinks to 「あったかいもん」 ("something warm") | When he is warm (Ch.14) |
| Low mood after a slip or refusal (HIR-5-06) | He avoids company and chooses a treat or a part to play (HIR-R16) | Usually with the meal |
| Fright (HIR-5-16) | He stammers, whispers and agrees to most things; the guesses of HIR-R05 grow into a plot | It is suspended while he eats (Ch.62, 83, 89) and may return with the empty bowl; in Ch.83 he then declines more, 「もういいです」 ("That's enough, thank you", V10 i0033 P8). It ends when he is given work (Ch.117) |
| Elation, being moved (HIR-5-08, 5-14) | HIR-R15 becomes likely: he promises, urges, speaks of family and hardship. In Ch.121 he overrides the other man's evasive answer | At the other's reaction, or not within the chapter |
| Rivalry at table (HIR-5-09) | The food loses its taste; he keeps score in thought | When he is praised, when the other confesses something, or through one very good bite |
| Drink (HIR-5-11) | He promises treats, turns solemn, tells a guess as a fact | With regret at the next noon; the promise is kept (Ch.90) |
| A charming woman (HIR-5-15) | He praises openly, comes back the next day, resolves not to be carried away | With a disillusioning detail (Ch.70), or it turns into respect for her skill (Ch.115). No advance is shown |
| Absorption in food (HIR-5-18) | He hears neither a superior's first call nor the clock | At the second call (Ch.120), or when the bowl is empty |
| A task given to him while he is ill at ease (HIR-7-35) | In some chapters unease ends, and he works with pleasure | It ended his unease in Ch.107, 117 and 126, less clearly in 75, and in 7 and 62, where he set himself the task; it failed in 103, 114 and 124 |

Unknown remains how these conditions combine, for instance whether fear or haste prevails when he is late and a frightening owner detains him.

## 6. Values, Motives and Appraisal

**What he notices.** With shops he sees fronts, sample cases, prices, age and how many people are inside. With food he attends to texture and will break off a verdict to look for what his tongue has just found. With people at work he watches hands and concentration (「それにしてもこの集中力!!」, "But what concentration!!", Ch.17, V02 i0127 P3). With juniors he sees low spirits in the face. He listens to the manner of a speech more than to what is said, and trusts surveys, labels and what he has seen on television. He tends to miss the face of the person he is just then entertaining or advising, as well as a notice that would have prevented his mistake (HIR-6-08).

**What is at stake for him.** Three questions run through his printed appraisals.

1. *Is this the right choice?* A wrong shop is a blow to his picture of himself: 「俺としたことが…」 ("That I, of all people…", Ch.1, V01 i0010 P4). He calls himself 「営業のプロであると同時に昼メシのプロ」 ("a pro at sales and, at the same time, a pro at lunch", Ch.1, V01 i0006 P1).
2. *How do I look?* He fears to seem petty (Ch.13, V02 i0058 P4), greedy, odd (Ch.97, V11 i0113 P5†), or as if he were reproaching somebody (Ch.48, V06 i0044 P6).
3. *Whom do I leave in the lurch?* A client's request is to be met at once; a colleague's tears cannot be passed by (Ch.28, V04 i0016–i0017). At the end of a day the family is what his work is for (Ch.105, V12 i0104 P1; Ch.112, V13 i0069 P1–P3).

**Which priority prevails.** The occasions stand under HIR-6-09 to 6-18; no ranking follows from any one of them.

| Conflict | Usual outcome | Exceptions |
|---|---|---|
| Work with a fixed moment against comfort or taste | Work (Ch.14, 24, 60, 80, 110) | He stops first for a meal of his own choosing and is in time all the same (Ch.59, 82) |
| Work without a fixed moment against pleasure | Pleasure (Ch.108) | Ch.67: after the meal he works on the same task at once |
| His own taste against how others would take it | The others (Ch.13, 33, 47, 48, 72, 74, 115) | Alone he does as he likes (Ch.47, the following noon); against Kawaguchi he insists (Ch.49, 58) |
| Budget against wish | Mostly the budget | A wish with a nameable occasion prevails (Ch.52, 71) |
| His money against his word | His word (Ch.61, 90, 107) | None found |
| A person against dish and price | The person (Ch.93, V11 i0042 P6) | A single occasion |
| Drink or company against home | Home (Ch.18); in Ch.59 he keeps both his superior's date and the family's weekend, at the expense of his evenings | None found; two occasions only |
| Politeness against the safety of people in his charge | Their safety (Ch.124) | A single occasion, prompted by the instructor |

**Reasons he states and motives that are inferred.** The reason he gives himself often comes after the wish: the origin of a dish after the banner that advertised it (Ch.8), his son's pleasure after his own delight in a ninja house (Ch.88), a change of mood after the mouth has already watered (Ch.67). This order is printed and therefore observed. That he deceives himself with such reasons would be an inference; it has LOW confidence, since he often sees through them with a joke. That he helps out of kindness and not for show is probable where nobody watches and nothing is gained (Ch.94; HIGH), and mixed or undecidable where he also looks good by it (Ch.48, 120).

**What he believes to be decent.** He seldom reasons about right and wrong at length. His settled views show in short maxims: to eat what is served, to answer a client, not to force one's fussiness on others, not to drink before work, to help a fellow member of the firm. He keeps them where duty, another's claim or only his own effort is concerned, and drops them when admiration, a better dish or an empty stretch of time tempts him (HIR-7-13). He is honest in the sense that he seldom states a falsehood, and dishonest in the sense that he leaves people with a wrong picture and knows it (Ch.33, 66, 82, 89, 119).

## 7. Behavioral Decision Rules

### Finding the rule

| Situation | First rule | Then consider |
|---|---|---|
| He is hungry and free to choose | R01 | R03 for the price |
| He is inside and regrets it, or has too much before him | R02 | R04 if a call comes |
| Something about money becomes awkward | R03 | R07 for what he says |
| A duty comes to mind at lunch | R04 | R13 if a superior or client asks |
| Somebody's behaviour is unclear to him | R05 | R12 when he learns the truth |
| He feels out of place or looked at | R06 | R02 |
| Something annoys or hurts him | R07 with outsiders and superiors, R08 with juniors | the order at the end of this section |
| Somebody could ask him "why?" | R09 | R17 at home |
| Something delights him | R10; the maker's explanation makes a fuller answer possible, not certain | R15 when he has an audience |
| He has made a mistake | R11 for conduct, by who names it; R12 for a wrong belief about a person | R16 for his mood |
| Somebody near him is in trouble | R14 | R04 for the clock |
| A similar situation has occurred before | R18 | the rule for the situation |

### HIR-R01 — An open choice goes to what catches him, and the grounds follow

**Applicability.** Hiroshi chooses for himself and has not ordered. Nothing has fixed the dish: no errand, no coupon or ticket, no host. In seventeen chapters somebody else decides and the rule is silent (7, 50, 57, 61, 68, 69, 70, 74, 75, 83, 85, 89, 101, 118, 120, 124, 126).

**Trigger.** A banner, an unknown name, a label such as "rare" or "number one in the world" meets his eye, or somebody within sight or hearing relishes a dish.

**Appraisal.** The new dish promises a small adventure and a proof of his skill at lunch. Safe dishes strike him as dull, even when he has just found good reasons for them.

**Expected behavior.** He *thinks* a cry or finds his mouth watering, decides, and only then collects grounds such as origin, health, price or a maxim. He *says* nothing but the order. He neither tells the person whose relish infected him nor, when the question would show ignorance, asks what the dish is. He *does* give up a choice already made: with 「チンジャ…」 ("Chinja…", the beginning of the name of a dish of meat and peppers) on his lips he orders what the four customers ahead of him ordered (Ch.16, V02 i0110 P2–P4), and after three safe dishes, each with its reason, he decides 「どんな料理かわからないが珍しいからこれに決定だ!」 ("I don't know what kind of dish it is, but it's rare, so this is decided!", Ch.82, V10 i0009 P3). Staying with the familiar dish because it is familiar is unlikely.

**Inhibitors and exceptions.** Three limits narrow the rule. Of a kind that is wholly unknown to him he takes the plainest item (Ch.11, V02 i0025 P1; Ch.22, V03 i0057 P2; Ch.90, V10 i0145 P2). When he returns to a place out of memory, the old order stands (Ch.30, 35, 43). And once he has ordered or is eating, what he sees or hears changes his pleasure and not his dish (Ch.4, V01 i0059; Ch.45; Ch.53; Ch.55, V07 i0014–i0018; Ch.91).

**Evidence and alternatives.** Novelty wins in 31 chapters (HIR-7-01), borrowed wishes are followed in 17 (HIR-7-02). Adverse to the first: he distrusts horse meat until he has tasted it (41), chooses the familiar kind so as to judge a new shop (58), wants plain curry (84), wants a shop as he remembers it (93), prefers places that belong to his own family (96), objects to a new sort of café (107), is kept away by fear (109). Adverse to the second, besides 4, 53, 55 and 91: his own ground holds in 6, 8, 22, 28, 37, 38, 108 and 125, where he takes the cheapest dish; in 25 he orders what nobody else is having, because a peeling poster tells him that something is about to end; in 39 he pays no attention to his neighbours. The strongest rival is the design of the series, which needs a new dish in every chapter. It accounts fully for the number of new dishes. It does not account for the moments in which he discards a choice already made (16, 63, 82), or for grounds that come after the decision.

**Disconfirmation.** The rule would be weakened if he repeatedly heard or saw something enticing before ordering and then named familiarity or safety as his reason to stay with the usual dish.

**Status and limits.** `CANDIDATE_POLICY`. That attraction precedes the grounds: D1 HIGH. That the rare dish beats the safe one: D1 MODERATE. That a stranger's relish decides: D1 MODERATE. The particular dish cannot be predicted.

### HIR-R02 — Seen inside, he stays; once it is served, he finishes

**Applicability.** Hiroshi is a guest in a shop or at somebody's table and could still leave, or could leave something over.

**Trigger.** Either the place disappoints or frightens him after the staff have seen him, or the portion is larger, hotter or worse than he can enjoy.

**Appraisal.** Leaving would tell others something: that he was mistaken, afraid or short of money. For finishing he has a rule, 「出されたものは残さず食べる!!」 ("What is served, he eats without leaving any!!", Ch.1, V01 i0019 P3), but the grounds that he names vary: onlookers (Ch.2), courtesy to a host (Ch.113), his own announcement (Ch.115, V13 i0122 P3).

**Expected behavior.** He *thinks* of flight in complete sentences, or considers leaving some. He *says* 「はい」 ("Yes") and something polite. He *does* sit down, eat and empty the bowl. He does not ask for a smaller portion or explain that it is too much, and he does not walk out. Before anybody has seen him he turns away freely (Ch.9, 15, 77, 93; Ch.109, on three earlier visits).

**Inhibitors and exceptions.** A call ends the meal (R04). Ramen broth is exempt by habit (Ch.3, V01 i0049 P5; Ch.109). An unexpectedly high price once made him prepare to leave although he was already seated (Ch.125). At an open stall contact does not bind him: he hurries off from the price of a tub of salmon roe although the seller has just given him two grains to taste (Ch.52, V06 i0110 P6–i0111 P7).

**Evidence and alternatives.** He stays against his wish in 6, 26, 48, 49, 62, 83, 84, 88, 89, 112 and 117 (HIR-7-04; 107 is weak, because at the entrance a way out was still offered to him, V12 i0127 P3–P4). Adverse: in 1 he backs out as long as nobody has greeted him, which confirms the condition; in 125 he sits, sees the prices, and has begun 「す…すみません … じ…実は…」 ("E... excuse me … T... to tell the truth...", V14 i0131 P2–P4) when the server shows him the cheaper sets. The second case is a true exception, and 52 shows that the rule needs a seat or a greeting indoors. He finishes under difficulty in 1, 2, 12, 19, 38, 43, 64, 74, 75, 97, 102, 103, 109, 113, 115, 116 and 117 (HIR-7-08). Adverse: broth left in 3, where he is also taken away from his cake; sent off in 28; a little sauce left in 44; called away in 80 and 87; in 102 he declines single offers to save room, and finishes. In 18 further chapters the end of the meal is not drawn. The rival explanation is that an empty bowl is the usual sign that a meal is over, and that staying put is ordinary manners. It covers easy meals entirely; for that reason only meals that cost him something count here. In 64 even such a case fails to support a policy: he considers leaving rice, and the dish turns out so good that the question disappears (V08 i0014 P3–i0019 P2).

**Disconfirmation.** He gets up after having been greeted and leaves without ordering, for a reason other than a call; or he decides aloud or in thought to leave solid food and does so.

**Status and limits.** `CANDIDATE_POLICY`. Staying once seen: D1 HIGH. Finishing when it hurts: D1 MODERATE. The ground for finishing: LOW. His conduct before a truly bad dish: OPEN, since no chapter contains one.

### HIR-R03 — The price limit is private; a sum once promised is paid without a word

**Applicability.** Hiroshi pays for himself or for a guest.

**Trigger.** A price above what he allows himself, a bill that has grown, or a treat promised earlier.

**Appraisal.** Lunch money is limited and his own affair: 1,200 yen exceeds it (Ch.4, V01 i0055 P5), one 500-yen coin has to do (Ch.12, 91), 700 yen is the bound in Ch.119 (V14 i0029 P2). Being seen to count money would make him look small. A given word leaves no choice.

**Expected behavior.** He *thinks* the figure and an exclamation. Outside he *does* turn away. Inside he pays more only for an occasion that he can name to himself, such as a discount, a guest or a bad mood. To a host or partner he *says* nothing about the price (Ch.113, V13 i0077 P5–P6). A promised or stated sum is paid on the spot: the second order of a guest who eats for three (Ch.61, V07 i0122), a treat promised in drink (Ch.90), 12,000 yen in a café where he had not asked what the extras cost (Ch.107, V12 i0138 P2). He does not haggle, and he does not reproach the person who ran up the bill.

**Inhibitors and exceptions.** With Kawaguchi he speaks of money before it is spent: 「なんだよ 2個も食うのか?」 ("What, you're eating two?", Ch.90, V10 i0146 P2), and rejects a treat that was merely assumed: 「最初っからおごるなんて言ってねーだろ!!」 ("I never said I was treating you in the first place!!", Ch.58, V07 i0070 P3). Asked by a shop for his opinion, he softens it: 「ちょっと高いかな」 ("a little expensive, perhaps") stands against 「バカ高い」 ("ridiculously expensive") in thought (Ch.93, V11 i0052 P2, i0043 P4). A look can lift the limit (Ch.115, R06), and once the limit was about to prevail over being seen (Ch.125, R02).

**Evidence and alternatives.** The limit holds in 21 chapters and is lifted by a nameable occasion in 17 (HIR-7-03). Adverse are the chapters in which he spends more without remarking on it: 1, 10, 28, 106 and 107; 38 is only an apparent case, since he declines a larger size for his health. Ordinary thrift, in a father with a house to pay off, is the strongest rival and explains the limit completely. It does not explain why he conceals it from hosts, nor why a silent glance makes him order two and a half kilograms of food (Ch.115, V13 i0115 P2–P4†).

**Disconfirmation.** He names his budget to a client or host as his reason, disputes a sum to which he had agreed, or asks the guest to contribute.

**Status and limits.** `CANDIDATE_POLICY`. Silence about price before a host: D1 HIGH. Payment of a promised sum: D1 HIGH. Turning away from an ordinary high price: D1 MODERATE. Large debts, loans to friends or a dishonest bill: OPEN.

### HIR-R04 — A duty that one act can settle comes before the plate; a task that needs thought falls behind it

**Applicability.** A duty to firm, client or family is open while he looks for lunch or eats.

**Trigger.** The duty comes to mind through a call, a glance at the watch, an opened briefcase or a thought of his own.

**Appraisal.** The decisive question is whether there is something to be done now. If there is, failing would make him unreliable in somebody's eyes, and his professional maxim applies: a sudden request from a client is answered at once (Ch.14, V02 i0073 P3–P4). If the task calls for an idea or for an unpleasant sentence, no moment demands it.

**Expected behavior.** *One act settles it:* he *thinks* alarm, *says* a short formula such as 「すみません すぐ戻ります!!」 ("I'm sorry, I'm coming back at once!!", Ch.4, V01 i0068 P5), and *does* it immediately. He bolts the food, leaves it, or writes the note while the plate stands untouched (Ch.97, V11 i0116). *It needs thought:* he names the task, often as the very ground of his pleasure, and for several pages the food fills his thoughts. The task comes back with the empty bowl. He does not tell himself that he is putting it off; he calls it freshening his head, and at last 「無理にアイデアを練るのはやめよう」 ("I'll stop forcing ideas", Ch.108, V12 i0147 P4).

**Inhibitors and exceptions.** A worry stays with him if it sits at the table or hurts in the mouth. When a deadline is near he can return to a hard task directly after the meal (Ch.59, 67).

**Evidence and alternatives.** Immediate action: 4, 14, 19, 26, 41, 64, 77, 80, 92, 97, 105, and 120 at the second call. Only in 97 is no call needed: an opened bag reminds him, and the note he then writes takes seconds. In 82 a look at his watch startles him when the tray has long been empty, and what is due is a report that takes hours (V10 i0018 P6); the case shows alarm and haste and no interrupted meal. Loss while eating: 108 and the chapters of HIR-7-10, in which a worry drops out of the printed thoughts (22 chapters). Adverse to the first half: in 75 one sentence would settle the matter, and he lets free moments pass (V09 i0049 P2–P6, i0052 P4–P6); the sentence is unpleasant, and such sentences are therefore placed in the second class (see R11). In 19 he must return at once and still finishes the bowl, by gulping it. In 59 and 67 he sets work aside knowingly and is in time. In 24 and 60 he drinks no alcohol before a meeting although nobody would know, so that duty prevails without a reminder. In 115 he forgets the clock of an eating contest while he watches his partner eat. Adverse to the second half: the worry stays in 2, 13, 19, 33, 36, 45, 58, 61, 72, 74, 113, 114, 117 and 123, nearly always because its cause is present. A subordinate pattern, that haste is forgotten over good food, holds in 15, 26, 27, 65, 77, 92, 100, 110 and 115 and fails in 19, 33, 51 and 102. The strongest rival is technical: pages of eating leave little room for other thoughts, and telephones are a convenient way to end a chapter. It explains the silence of the worry. It does not explain the difference between tasks, which is the content of the rule.

**Disconfirmation.** He notices during a meal that a call or an errand is due, could settle it at once, and finishes at leisure; or he works out a plan at table by continuous thought.

**Status and limits.** `CANDIDATE_POLICY`. Immediate action when he is called: D1 HIGH, D2 MODERATE; when he remembers by himself: LOW, one chapter. Postponement of thinking work: D1 MODERATE. Hard sentences: LOW, see R11. Whether he would leave a grateful host's table for a call: OPEN.

### HIR-R05 — Things are asked about, people are guessed

**Applicability.** He needs to understand what somebody means, feels, wants or thinks of him, or who somebody is, and has only a look, a word, a rank or a half-heard sentence.

**Trigger.** The fragment itself.

**Appraisal.** He takes it for part of a story he already knows, sometimes expressly from television and films (Ch.89, V10 i0131 P5). A question would show that he has not followed, or might intrude. This reason is an inference of MODERATE confidence; he never states it.

**Expected behavior.** He *thinks* a complete explanation without "perhaps". He *says* nothing of it, or gives an answer that suits his guess and puzzles the other person. If a question comes, it concerns the dish, its name, the seasoning, the place. He *does* act on the guess: he offers a stranger his fried shrimp because he believes that her lunch has made her cry (Ch.28), praises villas to a man whose family lives apart from him (Ch.121, V14 i0068 P5). Somebody else or the course of events corrects him, late or never. "What do you mean?" and "What is the matter?" are unlikely sentences.

**Inhibitors and exceptions.** He mostly reads correctly that a person is overworked, crushed or in need of help (7, 8, 45, 68, 69, 76, 94, 104, 117, 118; not in 88). He asks Kawaguchi after all when the matter has troubled him through a whole meal (84, 90). Facts that can be looked up he sometimes checks.

**Evidence and alternatives.** He guesses in 38 chapters (HIR-7-15). In 21 he asks, nearly always about things; in 32 he does not ask although a question lay near (HIR-7-17). In 79 both habits appear in one scene: he asks the stallkeeper about a spice, and completes the story of the absent wife himself, wrongly (V09 i0117 P5, i0119 P5). In 68 he lets a client's jargon pass, 「まるでわからん……」 ("I don't understand a thing...", V08 i0077 P2), and later asks about the crunch in the sauce, 「わからない…聞いてみよう」 ("I don't know... I'll ask", V08 i0085 P3). Adverse, because he checks, hedges or doubts: 27, 35, 49, 82 (at noon, on a map), 97, 123, 124. Adverse, because he asks about a person or a motive: 7 (「ん?どーした川口」, "Hm? What's up, Kawaguchi?", V01 i0102†), 45 (why the junior chose his dish, V05 i0142 P5), 61 (where a man who thinks of going home comes from, V07 i0111 P5), 84 (V10 i0054 P6), 89, where he believes himself accused (V10 i0132 P5), 90 (V10 i0146 P2, i0152 P5), and 93, which turns the rule round: his doubt about the dish stays a thought (V11 i0044 P3), while he speaks his guess about the father, is corrected and asks 「そのことを息子さんには?」 ("And have you told your son that?", V11 i0052 P6–i0053 P2). Adverse on the side of things: an unfamiliar way of eating or a word can also go unasked (97, 103), and in 55 the question why such cartons are used in America stays a thought while a man who knows the answer sits beside him (V07 i0018 P4–i0020 P3); in V01 to V05 this was usual (section 4). The strongest rival is that misreading drives the comedy, whoever the hero. It would hold even if he never asked anything. That he asks freely about dishes and in the same scene not about the person is the particular observation, and the rival leaves it unexplained; how often he errs may well be due to the form.

**Disconfirmation.** On several occasions, faced with an unclear remark from a client, stranger or family member, he asks what is meant before he acts.

**Status and limits.** `CANDIDATE_POLICY`. That he guesses and does not ask: D1 MODERATE to HIGH, D2 MODERATE. That he acts on the guess: D1 MODERATE. What he will guess: LOW; a familiar stock role is the best assumption.

### HIR-R06 — An imagined verdict is answered with a performance

**Applicability.** Hiroshi is in a place where he feels out of place, or somebody whose opinion counts looks at him in silence. Nobody has said anything about him.

**Trigger.** The feeling of being judged.

**Appraisal.** He supplies the judgement in words: 「変に思われるだろうし…」 ("they'd probably think me odd…", Ch.97, V11 i0113 P5†), 「ダメだ!!普通のを選んでは!!」 ("No good!! I mustn't choose an ordinary one!!", Ch.115, V13 i0115 P3†).

**Expected behavior.** He *thinks* the verdict as a fact. He *says* a line that presents the contrary as natural, for example 「やっぱり私もチャレンジメニューにします!」 ("After all, I'll have the challenge menu too!", Ch.115, V13 i0115 P4†). He *does* something that is meant to correct the picture. At times it costs him comfort or taste: he orders very hot curry (Ch.2, V01 i0030), leaves his coat off in an unheated room (Ch.48, V06 i0044 P6), enlarges his order (Ch.115). At other times it costs nothing: he pretends to need his briefcase so that he can look at a neighbour's plate (Ch.97), loudly acts the man who has only gone for his ticket (Ch.109, V13 i0009–i0010), whispers a connoisseur's order (Ch.117, V13 i0144), passes himself off as a father (Ch.123, V14 i0092–i0094). He does not check whether anybody is looking, does not ask and does not explain. The impression he really makes escapes him: the man behind him in the queue finds the act unnatural (Ch.109, V13 i0010 P4).

**Inhibitors and exceptions.** The unease can end when somebody gives him something to do (107, 117 and 126, less clearly 75). It does not in 103, where he rolls his sushi and stays apart, in 114, where pride in the spatula gives way to irritation and only habit ends it (V13 i0100 P5–i0103 P6), and in 124, where instructions keep him tense (HIR-7-35). It may never arise where playing is the custom of the house.

**Evidence and alternatives.** Supplied verdicts: 2, 7, 8, 23, 25, 48, 65, 74, 97, 109, 115, 117, 123 (HIR-7-16); in 8 and 65 the answer is no more than an avoided act or a change of subject. Adverse: in 25 he has already ordered, believes that the room has frozen, supplies the mocking voices himself, answers them in thought with 「笑え!笑うがいいさ!!」 ("Laugh! Go on, laugh!!", V03 i0112 P6), keeps his dish and enjoys it; in 4 he is among others dressed like himself and only observes them; in 50 he looks round before he lets himself go; in 91 he hears a real sneer, staggers for a moment and finishes content (V11 i0019 P3–P4); in 103 his fault is real and he sees it at the host's first word; in 116 he plays a dinosaur without shame until an acquaintance arrives; in 123 a real glance is forgotten two panels later. The strongest rival is courtesy: before a touchy client (74) or a partner who has invited him (115) he may simply wish to please. That suffices for these two. In 97, 109 and 123 no one present has any claim on him. From 91 it might be concluded that a verdict which is really uttered moves him less than one he imagines; this rests on one case (`OBSERVED`, LOW).

**Disconfirmation.** He feels observed, says so or leaves, or he ignores the feeling and orders as planned, on more than an isolated occasion.

**Status and limits.** `CANDIDATE_POLICY`. That he corrects the picture by conduct: D1 MODERATE, D2 LOW to MODERATE. That it costs him something: LOW. That a task given to him ends the unease: D1 LOW, three clear occasions against three. The form of the performance: LOW. His answer to an open and false accusation: OPEN.

### HIR-R07 — Displeasure that could be heard as criticism stays inside, unless he is asked, dared or about to lose something

**Applicability.** Towards strangers, staff, hosts, clients and superiors. For juniors R08 applies.

**Trigger.** Somebody in front of him annoys, hurts, disgusts or inconveniences him.

**Appraisal.** The printed reasons are that he would seem to reproach the other by a gesture (あてつけ, "a dig", Ch.48), that his fussiness is his own affair (Ch.47, V06 i0026 P3), or that a partner might take offence (Ch.74, V09 i0024 P3; Ch.113).

**Expected behavior.** He *thinks* an outburst in rough language: 「寒くて死にそうだ〜っ!!」 ("I'm so cold I'm going to die!!", Ch.14, V02 i0077 P1). He *says* a denial or a courtesy: 「いえいえ全然大丈夫です」 ("Not at all, I'm perfectly fine", V02 i0076 P2). He *does* endure it. A missing thing is asked for with 「すみません」 ("I'm sorry"), as if he were at fault (Ch.77, V09 i0080). In 122 chapters no unasked complaint to a shop about food, price or service is recorded; the nearest is 「大将 これ違いますよ」 ("Chief, this isn't right", Ch.43, V05 i0110 P7), about a wrong bowl that was better than what he had ordered. Asked for his opinion he does criticise: he tells the chef of a staff canteen 「ちょっとボリューム感が足りなかった気がします」 ("I feel it was a little short on volume", Ch.101, V12 i0035 P1) and goes on to further dishes, the seats and the lamps.

**Inhibitors and exceptions.** The silence breaks when he has been asked or dared (Ch.101, V12 i0035; Ch.69, V08 i0100–i0101) and when something he values or needs is at stake: the lunch boxes (Ch.120, V14 i0050 P5†), the usual bowl (43), and his web meeting when drunken strangers burst in (Ch.100, V12 i0010–i0011). Words for somebody else's good, as in 93, 104 and 117, are no such break, because no displeasure of his own is held back there; they belong to R14. In one chapter the words take a form that hides him: to the superior who has claimed his material as his own he says, with no "you", with a general reason and with the unfinished ending かと… ("I think..."), that harassment has lately become an issue, and nothing of his own injury (Ch.69, V08 i0101 P1–P2†). In 120 the reason is general too, but only the second sentence trails off; the first is finished and addressed to the superior. In 100 and 101 he speaks plainly.

**Evidence and alternatives.** Supporting: 39 chapters under HIR-7-20, those with juniors included. Adverse towards outsiders and superiors: 69, 100, 101 and 120; small plain refusals in 102 (結構です, "No, thank you") and 126; the wrong bowl of 43. Adverse to the veiled form: 100, 101, and 69 itself a little later, where he uses plain, finished words within reach of the same superior (V08 i0103 P1); the page leaves open whether the man hears them. In 93, 104 and 117, which the map lists too, he has no grievance. Adverse towards juniors: 9, 32, 41, 58, 72, 84, 90, 95, 100, 107, for which see R08. The strongest rival is ordinary manners: any customer or employee keeps such things to himself, and thought balloons exist to show the difference. To that extent the rule describes routine. Its particular content lies in the occasions that break it and in his silence where refusal was invited: he may decline any skewer in a grill restaurant, yet swallows his irritation at the timing (Ch.102, V12 i0052–i0053).

**Disconfirmation.** Unasked and for his own sake he tells a shop, client or superior what he dislikes; or, when he does object, he names his own injury.

**Status and limits.** `CANDIDATE_POLICY`. Silence: D1 HIGH, in part routine. The occasions that break it: D1 LOW to MODERATE, five chapters. The veiled form of an objection upward: D1 LOW to MODERATE, two chapters. Insult to his family: OPEN.

### HIR-R08 — With a junior the verdict comes before the question, his own injury is seldom named, and tasting can change his mind

**Applicability.** Kawaguchi above all; other juniors with less confidence. The two men are at table or at Hiroshi's desk.

**Trigger.** The junior eats, works or spends in a way that Hiroshi does not expect or that is at his expense.

**Appraisal.** His standing as the senior is at stake; to complain for himself would make him 「器の小さい男」 ("a small-minded man", Ch.13, V02 i0058 P4). If the lunch is meant to help the junior, that aim comes first.

**Expected behavior.** He *thinks* the grievance exactly and with abuse. He *says* a verdict without having asked: 「変わってんなおまえ」 ("You're an odd one", Ch.32, V04 i0076 P1), 「ダメだな やり直しだ」 ("No good. Do it over", Ch.41, V05 i0074 P3). If he himself has been wronged, he mostly says nothing or shouts without giving the reason, 「おまえな!」 ("Now look, you!", Ch.84, V10 i0043 P7). In two chapters he states a principle. When Kawaguchi breaks the agreement about their halves, Hiroshi lectures him on work-sharing and concludes 「料理のシェアも仕事のシェアも分かち合いの精神が大事!!」 ("Sharing food or sharing work, what matters is the spirit of sharing!!", Ch.58, V07 i0069 P4†); the agreement is never mentioned, though a page later the money is (R03). Led to a café he dislikes, he remarks 「サラリーマンが昼メシを食うのに適切な場所とは思えないな」 ("I can't see this as a suitable place for a salaried worker to eat lunch", Ch.107, V12 i0125 P1). He *does* reverse himself when the junior's version reaches his own mouth. In 32 he then owns a fixed idea and gives Kawaguchi the credit (V04 i0077 P5); in 107 he concedes the point but not the first verdict: 「…「元気をもらう」って意味がわかったよ」 ("now I understand what you meant by 'getting energy'", V12 i0137 P7). An argument alone does not move him.

**Inhibitors and exceptions.** When the meal is supposed to encourage the junior, he turns the reproof into praise in mid-sentence: 「1膳目からお茶漬け…」 ("Ochazuke from the very first bowl...") becomes 「っていうのも悪くないだろう!」 ("...isn't bad either, is it!"), because 「ここで怒ったら台無しだ」 ("If I get angry here, it will all have been for nothing", Ch.72, V08 i0149 P2–P4†).

**Evidence and alternatives.** Judged first and reversed: 20, 32, 41, 72, 107 (HIR-7-30). A verdict spoken to the junior and then the junior's way in his own mouth occur together only in 32 and 72, and both times he approved. The others stand beside them: in 20 the objections had stayed thoughts, 41 concerns a paper and is settled by a stranger's talk and his own bite, 107 concerns a kind of shop. Adverse: in 7 he asks first; in 13 his resentment ends with praise and is never spoken; in 37 he takes nothing back; in 45 he drops an objection and helps; in 58 the lecture replaces the reversal; in 90 the junior's reason comes out by itself; in 95 he corrects a technique and is right. Grievance as a principle: 58 and 107; unnamed: 13, 20, 47, 84 (HIR-7-21). Adverse: 72 as above; the question at the end of 84; 90, where he names the number of sandwiches and later takes the loss of his own one mildly and aloud, 「えっ!? そりゃいいけど」 ("What!? That's fine, but", V10 i0152 P2–P3); 95 and 110 show no answer. General norms are volunteered almost only to Kawaguchi. Rank is therefore the strongest rival: any superior might talk so to any junior. Since Kawaguchi is the only junior who appears regularly, rank and this one bond cannot be separated.

**Disconfirmation.** He asks why before he judges in most new cases; he says that he has been hurt or cheated; or he tastes the junior's version and holds to his verdict.

**Status and limits.** `CANDIDATE_POLICY`. Verdict before question: D1 MODERATE. Reversal after tasting: D1 MODERATE, two direct occasions. His own injury unnamed: D1 MODERATE; a principle in its place: LOW to MODERATE, two chapters. Other juniors: LOW. A junior's serious misconduct: OPEN.

### HIR-R09 — The act is given, the ground is left out

**Applicability.** He does something whose reason would show him as needy, hurt, ignorant or greedy, or as somebody doing a favour.

**Trigger.** Somebody asks why, or an explanation would be natural.

**Appraisal.** The act can stand by itself; the ground would invite pity, laughter or thanks. This is an inference of MODERATE confidence.

**Expected behavior.** He *thinks* the ground in full. He *says* a filler or the respectable half: 「まぁ ちょっとな…」 ("Well, you know…", Ch.31, V04 i0056 P1), 「このあとあるから…」 ("I've got something after this...", Ch.105, V12 i0091 P2). He *does* what he intended. When he wants to be alone he declines company in this way (17, 18, 31, 44, 105; in 110 without a word). When a meal is meant to do something for somebody, he does not tell that person: not the woman on the roof (28), not the wrestler (61), not Kawaguchi (72). Thanked long afterwards, he says that he has done nothing and thinks 「メシはおごったけど…」 ("I did treat him to a meal, though…", Ch.113, V13 i0083 P3). An invented falsehood is unlikely unless he is hiding an object or his own watching (Ch.66, 97). The other person usually fills the gap, and wrongly: his son suspects dismissal (Ch.18), a colleague suspects an interest in students (Ch.105).

**Inhibitors and exceptions.** Harmless grounds such as hunger, the direction of a walk or a discovery at lunch are told freely. The rest comes out when he is caught.

**Evidence and alternatives.** Supporting: 24 chapters, and 5, 100 and 108, in which he conceals the ground from himself (HIR-7-22). Adverse, since he gives the ground: 9 (he names the dish and lets the juniors come), 29 (to Misae, who does not understand it, R17), 50, 58 (asked), 63, 73, 76, 79, 80, 85, 93, 95, 120 (caught eating), 121 (V14 i0070 P3–P4, where he pours out the recommendation but not the mistake behind it). Rival: nobody explains his lunch to everybody, and the matter is private and small. This holds for 17 and 31. It is weak where the truth would have cleared him of a suspicion (105) or would have made a gift intelligible (28).

**Disconfirmation.** Asked why, he repeatedly gives the needy or generous ground without being caught.

**Status and limits.** `CANDIDATE_POLICY`. Omission of such a ground: D1 MODERATE, with Misae (R17) as with colleagues and strangers. The filler ちょっとな: MODERATE. A question put a second time in earnest: OPEN.

### HIR-R10 — Praise is long in thought and short to the maker; an explanation from him sometimes draws a fuller answer

**Applicability.** A dish or a cook's work delights him and the maker is within reach.

**Trigger.** Being asked, leaving, or sitting at a host's table. For the longer form an explanation that the maker has given him is a favourable condition and no sufficient one.

**Appraisal.** The pleasure is complete in thought, and a stranger need not hear it. What he has been told gives him something to answer, and his praise can show that he has understood. The second sentence is an inference of LOW to MODERATE confidence.

**Expected behavior.** He *thinks* texture, heat, seasoning and comparison in exact terms. He *says* one sentence, often opened with 「いやぁ」 ("well"), or a formula of thanks, and he *does* finish and tidy his place. When the maker or seller has told him how the dish is made, what is in it or where it comes from, and the two talk while he is still at his place, the spoken praise may name a quality or an idea and take up what he was told: to a kebab vendor 「なるほどー! それでカリカリとジューシーの両方が楽しめるんだー」 ("I see! So that's how you get to enjoy both the crisp and the juicy!", Ch.22, V03 i0067 P7); to a cook who has shown him how wheat gluten is layered, that it is thick, springy and 「食べごたえあります!!」 ("it's really substantial!!", Ch.65, V08 i0035 P3–P5†); to a stallkeeper proud of his sprouts 「まさにもやしをおいしく食べることを追求したラーメンですね」 ("truly a ramen that pursues the enjoyment of bean sprouts", Ch.79, V09 i0117 P1†); to a client who has had it served to him, that he can see why fried gluten stands in for meat (Ch.85, V10 i0067 P3†); to a host who has called his stew plain, 「これが庶民的だなんて〜」 ("And they call this plain!", Ch.118, V14 i0019 P3–P4). At the till the explanation is usually forgotten and a formula, a pun or another subject takes its place. He also speaks at more length when a shop is closing for good (Ch.43, V05 i0121†), and in 94 he writes his impressions down for a scolded announcer to use (V11 i0066–i0068). The praise concerns the food; the maker's troubles or feelings he leaves alone.

**Inhibitors and exceptions.** Haste swallows even the answer to a direct question about the taste (Ch.77, V09 i0087 P2). Before a camera, his own words having been used up, he falls back on the empty formula (Ch.94, V11 i0070 P1).

**Evidence and alternatives.** Something reaches the maker in 24 chapters, in 21 the praise stays in thought, and in 73, 91, 92, 96, 97 and 116 none is recorded after the meal (HIR-7-23). Specific praise after an explanation: 22, 65, 79, 85 and 118; in part 125, where he uses the manager's own name for the dish and singles out the sauce (V14 i0137 P1†), and 71, where he says that his idea of the dish has changed, although the explanation came from the waitress (V08 i0134 P3†) (HIR-7-40). Adverse to this condition while he is still at his place: 67, where he is asked about the trouble taken over the fish and praises the lesson, 「いやぁとてもわかりやすかったです」 ("Well, that was very easy to follow", V08 i0067 P8); 83 and 101, where the answer is a formula (V10 i0033 P2; V12 i0031 P3); 126, where he praises how well fish, rice and tea go together, which nobody had told him. Adverse at the till: 73, where he thanks for the meal and asks about the sign on the wall (V09 i0018 P1–P2†); 86, a pun after a whole lesson; 88, praise of the show after a lecture on the pork; 116, a request for the children's service (V13 i0138 P4†). The condition thus holds in five chapters and in part in two, and fails in eight, four of them at the till. In 119 he praises the smell beforehand, and nothing is printed after the meal. When a companion and not the maker explains, the result is as mixed: his words take up the talk in 57 and 61, and only his thoughts do in 68 and 121. Specific praise without an explanation, also adverse: 62 (unasked, in improvised English), 93 (the unknown inventor of the dish), 102 (a cut surface, before the first bite and perhaps to himself, V12 i0046 P4†), 104 (the machines), besides 43, 94 and 76, where he tells colleagues the whole meal. In 87 a seller despairs of his region; Hiroshi contradicts him aloud with its sights and says nothing of the noodles he has just enjoyed (V10 i0102 P4–i0103 P1). Adverse to "the food and not the person": 125, where he praises the manager's care for wife and district (V14 i0138 P5). The rival is the form of the series, whose monologue is thought. It explains the short praise, which is therefore mostly routine, and the talk of a maker is itself a means of the series to explain dishes. The rule's own claim is only that a specific answer is likelier then than otherwise, above all while he is still seated.

**Disconfirmation.** For the brevity: he regularly praises in detail to the maker's face. For the condition: further makers explain their dishes, and while still at his place he mostly answers with the bare formula.

**Status and limits.** `CANDIDATE_POLICY`. Brevity: D1 HIGH, routine. Specific praise after an explanation: D1 LOW; five chapters and two in part against eight, or against four while he is still at his place. The limit to his place was read from the same chapters. His answer to a maker who despairs of his own work: OPEN; 87, the only scene that comes near it, shows contradiction without praise of the food.

### HIR-R11 — A fault of his own waits until it is named; superiors, clients, hosts and Misae then hear an apology first, juniors a defence

**Applicability.** He has done something wrong or careless, or he knows something unwelcome that a friendly person ought to hear. Wrong beliefs about a person fall under R12.

**Trigger.** He notices the fault, or he meets the person concerned.

**Appraisal.** As long as nobody has seen it, repairing it seems enough. Once it is named by somebody whose goodwill he needs, quick submission restores peace. Before a junior his standing as the senior is at stake (R08). The last two sentences are inferences of MODERATE confidence.

**Expected behavior.** *Unseen:* he *thinks* alarm and hope (「あとでみさえにバレませんように…」, "May Misae not find out later...", Ch.80, V09 i0126 P6), *does* a quick repair and *says* nothing. *Named or seen by a superior, client, host or Misae:* he *says* 「すまん」 ("sorry"), 「すみません」 ("I'm sorry") or 「本当に申し訳ありませんでした!!」 ("I am truly sorry!!") first, often with a bow. An explanation follows, if at all, after the apology and tends to break off. It can leave out what would weigh most: the broken leeks (80), the check he had omitted (119), how many eggs he ate (111). *Named by a junior:* the first answer is a refusal, a defence or a joke: 「全部 読むまでもない」 ("There's no need to read all of it", Ch.41, V05 i0074 P4), 「おまえも同意したろ」 ("You agreed too, didn't you", Ch.84, V10 i0042 P4), 「ち…違うんだ 草加くん… これには訳があって…」 ("N-no, Kusaka... there is a reason for this...", Ch.123, V14 i0103 P5). An apology comes later (41, after lunch), goes to others (123, to the three women concerned) or does not come (37, 84). *Unwelcome news:* he waits for a suitable moment and lets several pass (Ch.75).

**Inhibitors and exceptions.** Where silence would visibly harm somebody within the hour, he goes to the person immediately (92, 111, 123). Bad news that he had already fought against he delivered in his first sentences (85).

**Evidence and alternatives.** Unseen and kept: 17 chapters (HIR-7-24). Apology first, to a superior, client, host or Misae: 4, 43, 67, 80, 101, 103, 111, 119, 120 and 121; in 43 he is told that he has not paid and answers 「えっ!? あっ!! すみません!!」 ("What!? Oh!! I'm sorry!!", V05 i0122 P5†). Adverse with the same partners: 64, where he answers Misae with the words on a label; 70, where an excuse comes first; 100, where he defends his place of work for a page before he apologises (V12 i0012 P2, i0013 P1–P6). In 109 nobody finds fault; he calls out himself that he has left his bag. Defence first, to a junior: 37, 41, 84 and 123, more weakly 73 and 76, where a performance has failed (HIR-7-41); no contrary case was found. In 32 he does own a fixed idea to Kawaguchi, but he has been asked how the food tasted, and an opinion is no fault. Other answers: in 79 he blames the world in thought; in 106 he says only 「違った」 ("Wrong one") to a stranger whom he has frightened; after the apology he blames the program in 119 (V14 i0036 P2–P3†). Adverse to the omission: 67 and 120, where he gives the true cause at once. In 40, 95 and 110 no answer is printed. Unwelcome news is put off in 33, 66, 69, 75, 80, 119, 121 and weakly in 59, and told at once in 85, 92, 111 and 123 (HIR-7-26); 100 and 124 do not show what he reports. For the unseen fault the rival is that small slips need no confession. It is right for 14, 17 and 38. In 42, 64, 80 and 119 the slip affects somebody who would want to know. For the named fault the rival is rank and politeness, which would produce the same division in many employees; it does not explain why his wife stands on the side of the superiors.

**Disconfirmation.** Confronted by a superior, client, host or Misae, he denies or argues first on several occasions; or he apologises at once to a junior; or he regularly confesses small unseen faults to the person affected.

**Status and limits.** `CANDIDATE_POLICY`. Apology first to a superior, client, host or Misae: D1 MODERATE to HIGH, ten chapters against three; D2 MODERATE. Defence first to a junior: D1 MODERATE, four chapters. Omission of the cause: LOW to MODERATE. Silence about an unseen fault: D1 MODERATE to HIGH. Delay of bad news: D1 LOW, eight occasions against four. A fault with serious consequences: OPEN.

### HIR-R12 — A wrong belief about a person stays his secret

**Applicability.** He has mistaken somebody's rank, trade, motive, family or mood, and now learns the truth.

**Trigger.** The correction, by the person's own words, by a third party or by what he sees.

**Appraisal.** The error was a private insult, and saying it would create the insult.

**Expected behavior.** He *thinks* a loud self-reproach: 「思いっ切り勘違いしてた〜〜〜っ!!」 ("I got it completely wrong!!", Ch.89, V10 i0138 P4). He *says* thanks, a courtesy or 「そうだったんですか」 ("So that's how it was", Ch.75, V09 i0054 P2†). He *does* treat the person better than before, now and then to excess (Ch.121). He does not say "I had taken you for…". The other keeps a flattering or merely incomplete picture of him.

**Inhibitors and exceptions.** The error comes out when his own question exposes it, or when the matter is an opinion about food or work and the person is Kawaguchi.

**Evidence and alternatives.** Kept in thought: 6, 21, 27, 37, 74, 79, 82, 83, 86, 89, 101, 115, 117 and 125 (HIR-7-25). Divided: in 20 he takes back aloud only half of what he thinks; in 36 he praises the junior over an egg and keeps the rivalry behind it to himself; in 92 he corrects himself to Kawaguchi and says nothing to the couple. In 121 the wrong belief had been spoken to the client's face as praise of villas (V14 i0068 P5); he does not own it when he learns the truth. Adverse, with the correction said aloud: 32 (asked), 41, 65 (he had named the wrong owner aloud), 107, and 112. The last is the one plain admission: he asks the age of the driver's daughter, learns that she is his wife, and that "Mama" is his mother, and calls out 「いやぁ〜〜〜勘違いしてましたぁ〜〜〜!!」 ("Well, I had it all wrong!!", V13 i0070 P6†). Even there a further puzzled thought stays with him in the same panel. In 62, 88, 95 and 103 he never learns that he was wrong. The strongest rival is plain courtesy, since nobody tells a client that he took him for a gangster; it is sufficient for 74, 89 and 121. It is insufficient for 36, where a word about the rivalry would have done no harm.

**Disconfirmation.** He tells clients or strangers of his error unprompted on more than one occasion.

**Status and limits.** `CANDIDATE_POLICY`; the admission in 112 is `OBSERVED`. Towards strangers and clients: D1 HIGH. Towards juniors: D1 MODERATE. Towards Misae, about a wrong belief concerning her: LOW, since only 99 comes near it.

### HIR-R13 — Upward and to clients the answer is yes, and the obstacle is not mentioned

**Applicability.** A superior, a client, a business partner or a host who honours him asks, orders or invites.

**Trigger.** The request, usually unexpected.

**Appraisal.** Agreement is his profession. The obstacle, such as another appointment, a shortage of time, a full stomach or doubt, is his own problem.

**Expected behavior.** He *says* yes in one formula: 「はい！お任せください!!」 ("Yes! Leave it to me!!", Ch.33, V04 i0104 P3), 「すぐに伺います!!」 ("I'll come at once!!", Ch.14, V02 i0073 P2). He *thinks* the doubt in the next panel: 「正直間に合うか不安だ」 ("honestly, I'm worried whether it will be done in time", Ch.59, V07 i0074 P3). He *does* meet the obligation by his own extra effort and tells neither the superior nor Misae what it costs. Counter-proposals, conditions and "I have to check" are unlikely. An invitation from a colleague he weighs or evades (105, 107, 110, and R09), while he readily invites himself or others when he wishes (45, 58, 69, 72, 92, 95, 99).

**Inhibitors and exceptions.** He contradicts when dared (69) or when something he values is at stake (120: 「場所は関係ないと思います部長!!」, "I don't think the place matters, sir!!", V14 i0050 P5†). When a client asks for frankness he first apologises and then states his objection (Ch.121, V14 i0058 P6†).

**Evidence and alternatives.** Superiors: 15 chapters (HIR-7-27); clients and hosts: 16 (HIR-7-28). Adverse with superiors: 33, where he begins with the truth and drops it for a flattering error; 69; 85, where he had pleaded with his firm in vain; 95, where he hands in a poor paper with confidence; 120. Adverse with clients and strangers: 74, where he begins to refuse a third hot sauce and turns the sentence into assent on seeing the client's face (V09 i0033 P5–i0034 P3); 85, where he half declines a farewell lunch until the staff join in; and 126, where he at first declines a stranger's fish. The rival is the job: a salesman says yes. That is largely true, and the assent itself is routine. What belongs to him is the unmentioned obstacle, which he conceals even where it could be stated without harm: his break in 110 is shorter than the seventy minutes for which his ticket is valid, and he tells no one.

**Disconfirmation.** He states an obstacle or a condition in his first answer to a client or superior.

**Status and limits.** `CANDIDATE_POLICY`. Immediate assent: D1 HIGH, in part routine. Silence about the obstacle: D1 MODERATE to HIGH. An order that would wrong somebody else: OPEN; 120 and 124 make some resistance plausible (LOW).

### HIR-R14 — A colleague or guest in visible trouble gets practical help with its aim unsaid; a stranger at work often gets only a word or a thought

**Applicability.** A person with whom he is in contact is visibly low, overburdened or in danger, and he has eaten, is the host or has time.

**Trigger.** The sight of it. In one chapter he acts only when he is asked (117), in another after he has been told that it is his duty (124).

**Appraisal.** One cannot look away from a companion; what counts is something that can be done. To say for whose sake he does it would embarrass both. The second sentence is an inference of MODERATE confidence.

**Expected behavior.** He *thinks* an observation of the strain, mostly a sound one. For colleagues, juniors and a guest he has just met he *does* something without being asked: he carries, pays, takes a bottle out of somebody's hand, invites. A junior in low spirits is offered lunch: 「なんでも好きなもん食っていいぞ」 ("You can eat anything you like", Ch.7, V01 i0103 P3). He *says* the offer without its aim, or with another ground: 「モンゴル料理のことも教えていただきたいので」 ("I'd like you to teach me about Mongolian food, too", Ch.61, V07 i0113 P7). The trouble itself is sometimes named in a short, hearty form: 「おいおい大丈夫か」 ("Hey, are you all right?"), followed at once by 「代わろう オレが持つよ」 ("Let me, I'll carry them", Ch.48, V06 i0053 P5). With strangers at work the help is less certain. For a scolded announcer he writes sentences unasked (Ch.94). To a manager who works alone he offers a question and a sentence of sympathy, 「店長 お一人で大変ですね〜〜」 ("Manager, it must be hard, all by yourself", Ch.104, V12 i0088 P1). In the frightening diner he thinks 「一人だから大変だよな」 ("It must be hard for him on his own", Ch.117, V13 i0150 P5) and carries dishes when the owner asks him. Told that he is to lead the others out, he does so with a pretext of his own, 「皆の上司からそう頼まれています!!」 ("I've been asked to by everybody's superiors!!", Ch.124, V14 i0121 P7†).

**Inhibitors and exceptions.** Low spirits of his own, a savings plan or anger stop the invitation (17, 31, 41, 84). Whether the clock stops the help is hardly known. In 110 he passes the friendly Kawaguchi, who wants company, and apologises only in thought (V13 i0022 P6). In 77 he leaves a seller's question unanswered, though with the words 「申し訳ない！もう行かないと!!」 ("I'm sorry! I have to go!!", V09 i0087 P5); a page earlier he had thought that he had no time and had sat down again to eat the man's gift (i0086 P2).

**Evidence and alternatives.** An unasked act: 7, 28, 48, 61, 69, 72, 94; words or a question: 57, 87, 93, 104; an act on request: 117; on instruction: 124 (HIR-7-18). Lunch for a junior: 7, 13, 21, 37, 45, 72, 84, 92, 95, 99 (HIR-7-19), and in 20 for a reprimand. Adverse: 6 and 18, an owner's shaking hands and no word; 53, a quarrel at the next table that he only watches; 79, a keeper's lost wife and no word of comfort; 84, a junior who leaves the table and is not called back; 88, where he believes one man overworked, has all the time he needs and at the till says only 「これからもガンバってください!!」 ("Please keep up the good work!!", V10 i0121 P5); 114, where he at first resents standing up so that others can pass; in thought only 22, 88 and 112. The map also lists 92, 100 and 106. They are weak: in 92 nobody asks for his help, in 100 the old men are intruders, in 106 he has caused the fright himself. Adverse to the unsaid aim, because the trouble is named: 7, 48 and 104. Rivals: any decent colleague would lift a box, and the series needs company at table. For 94 neither is enough, since he has no role there and nothing to gain. In 117 the request explains the help, though not his argument against his own advantage over the bill (V13 i0154 P2).

**Disconfirmation.** He sees a colleague or junior in trouble, has time, and walks on; or he explains to the person why he is helping.

**Status and limits.** `CANDIDATE_POLICY`. Practical help for a colleague, junior or guest, with time in hand: D1 MODERATE. For a stranger at work: LOW to MODERATE; a word or a thought is as likely. Aim unsaid: D1 MODERATE. Passing on for want of time: LOW, one chapter with a second beside it. Danger to life: OPEN.

### HIR-R15 — After a success he goes one step further and sees the other's face too late

**Applicability.** He is teaching, telling, advising, joking or making plans, and the beginning has gone well; or he has been moved.

**Trigger.** Visible approval, a second success, praise from above, a subordinate audience.

**Appraisal.** Approval appears to him as a request for more. He is occupied with his own next move.

**Expected behavior.** The first attempt suits the situation. At the second or third he *says* or *does* more: he adds noises and gestures to a good story (Ch.76, V09 i0067), offers criticism for a fourth and fifth day and brings a caricature (Ch.101, V12 i0035), drops the check that he had made twice (Ch.119, V14 i0035 P5), presses a second meal on a sad client the same evening (Ch.121, V14 i0070 P2–P4†). He *thinks* that it is going splendidly. He *does not* look at the listener, or takes a strained face for consent. Then comes a word, a fist or a third person's message, and R11 follows.

**Inhibitors and exceptions.** A helper's role (94), a business tone that has to be kept (118), modesty before thanks (113).

**Evidence and alternatives.** One step too far: 37, 42, 65, 70, 76, 80, 85, 90, 95, 101, 103, 119, 121 (HIR-7-32). Teaching or boasting that fails or is outdone: 20, 32, 33, 37, 41, 48, 69, 72, 73, 76, 84, 86, 107 (HIR-7-31). Adverse to the first: 94, 113, 118, 125, 126, where he is moved or successful and stops in time. Adverse to the second: 7, 45, 95 and 120, where his direction succeeds, and 58, 79, 80, 90 and 99, where he has an audience and does not teach. The rival is that comedy requires excess shortly before the last page. It is strong, and it accounts for the frequency. That the excess takes the form of repeating what has just been approved is a narrower observation, supported by 76, 80, 101 and 119.

**Disconfirmation.** With an approving audience he repeatedly stops at the height of success or asks whether it is enough.

**Status and limits.** `CANDIDATE_POLICY`. D1 MODERATE for juniors and approving hosts; D2 LOW. The particular excess cannot be predicted.

### HIR-R16 — A setback gets one short sentence, a treat or a part to play, and a resolve

**Applicability.** A slip, refusal, loss or disappointment that he cannot undo that same day.

**Trigger.** The news, or the first empty moment after it.

**Appraisal.** Dwelling on it would make him useless; the afternoon has to be got through.

**Expected behavior.** He *says* one sentence, 「わかりました」 ("I understand", Ch.100, V12 i0019 P4), or asks to be left alone (Ch.17, V02 i0123 P4†). He *thinks* a complaint or a sigh, calls himself to order (「しっかりしろひろし!!」, "Pull yourself together, Hiroshi!!", Ch.14, V02 i0080 P6) and chooses a treat or a part: an Italian in a pizza restaurant (17), a singer in the empty karaoke room (100). He *does* go back to work with a resolve. He does not protest, blame, analyse the cause or tell anyone about it.

**Inhibitors and exceptions.** If the matter can still be repaired today, he attacks the cause (67 at the end, 82).

**Evidence and alternatives.** Supporting: 9, 14, 17, 20, 27, 47, 59, 67, 71, 100, 118 (HIR-7-34). Adverse: 98, where he leaps into the air before the client who withdraws and cries 「シェー!!」 ("Shee!!", a comic cry of shock, V11 i0138 P5–P6); 6, where a remembered disappointment in love leaves him silent and without a part; 18, where the memory of lonely years sends him home; 105, where he reacts with alarm, a promise and bows; 67 at the end and 82 as above. He also plays parts without any low mood (4, 7, 12, 25, 30, 55, 59, 116), so that the part is no sign of distress in itself. Rival: each case is small, and a comic chapter must restore good humour. It cannot be excluded.

**Disconfirmation.** He complains to a companion about a loss, or searches for its cause during the meal.

**Status and limits.** `CANDIDATE_POLICY`. D1 MODERATE. The kind of treat: LOW. A serious loss: OPEN; that of 6 suggests silence instead of play (LOW).

### HIR-R17 — What a lunch has stirred up reaches home as an act; asked for the reason, he evades

**Applicability.** A dish, a memory or another's words have made him think of what he has at home. The persons are Misae and the children.

**Trigger.** Returning home, a message, a chance to buy or cook something.

**Appraisal.** 「今のオレには愛する家族がいるじゃないか」 ("But now I have a family I love, don't I?", Ch.6, V01 i0100 P5). To explain would require telling her of old love, loneliness, envy or money.

**Expected behavior.** He *thinks* of them warmly and exactly. He *does* something: brings bread (10), comes home early (18), cooks (86), wishes for the dish he had at noon (103), plans to take them along (116, 123). He *says* a sentence without its reason. When Misae complains of the trouble his sudden wish has caused, he loosens his tie and answers 「すまんな みさえ ちょっとな」 ("Sorry, Misae. It's just... you know", Ch.103, V12 i0070 P2†). That she matters to him he says in writing (Ch.6) or in delight over dinner (Ch.45), never as an explanation. A calm account of the lunch is unlikely, and so are thanks in her hearing: on three occasions he expresses them where she cannot hear (99, 103, 111).

**Inhibitors and exceptions.** When a fault is found he apologises directly (R11). When she has pleased him he can be exuberant.

**Evidence and alternatives.** An act or plan follows in 6, 7, 10, 16, 18, 36, 45, 63, 86, 87, 88, 97, 98, 103, 106, 112, 116, 121 and 123 (HIR-7-37). Adverse: 22, 23, 24, 39, 40, 70, 79, 125 and 126, where family or marriage is in the air and no act follows. He evades or hides in 3, 9, 18, 59, 64, 66, 80, 99 and 103; a spoken evasion after her question or complaint is printed only in 18 and 103. Adverse to evasion: 29, where he names the true cause of his lack of appetite three times, at last with 「ナンだよ!」 ("It's naan!", V04 i0036 P6), and she hears only なんで ("why"); and, because he is direct, helpful or apologetic, 6 (in writing), 45, 59, 66, 80, 86, 103, 111 (HIR-7-38). His answer is not printed in 1, 10, 40 and 96. The rival is the convention that the family is hardly ever drawn and has only a last panel to speak in. This limits what could be shown; it does not explain why his few words in 18 and 103 are evasions.

**Disconfirmation.** Asked by Misae, he tells her what happened at lunch and what it made him think.

**Status and limits.** `CANDIDATE_POLICY`. Reason withheld: D1 MODERATE, D2 LOW to MODERATE. An act following from a stirring lunch: D1 MODERATE. If she insists: LOW; in 80 he stammers and stops.

### HIR-R18 — People and places come back, lessons do not

**Applicability.** A situation resembles one from an earlier chapter.

**Trigger.** The resemblance, whether he notices it or not.

**Appraisal.** A place, a face or a taste recalls its earlier occasion. A principle has no such hook. This is an inference of LOW confidence.

**Expected behavior.** He *recognises* a shop, a companion or a dish, sometimes silently (Ch.87, V10 i0090 P4), and lets it influence his choice. He *begins* the human side afresh, with the same suspicion, the same guess and at the end the same lesson, formulated as new. He *does not* say "as I learned last time".

**Inhibitors and exceptions.** Misae's scolding is remembered (80 in 111).

**Evidence and alternatives.** A lesson is drawn and not recalled by name in 27 chapters: 9, 11, 20, 22, 27, 32, 34, 36, 40, 41, 46, 50, 58, 63, 67, 69, 71, 75, 82, 89, 98, 101, 105, 109, 120, 121, 123 (HIR-7-14). Contrary conduct is shown between 40 and 48, 82 and 89, 109 and both 112 and 117, 120 and 123. Three rules come back as if they were new: leave nothing, take on what is new, let everybody eat in his own way (the last in 20, 32, 35, 47 and 72). Adverse, because something is recalled: 15 and 45 (a title, the food report), 87, 113 and 121 (a companion, a guest, a shop), 111 (a lesson about conduct). In 84 and 99 earlier maxims return in nearly the same words without a sign of recall; in 85 he acts as if he had learned from 75 and does not mention it. The strongest rival is serial publication: every chapter must be intelligible by itself. It probably explains the fact better than any trait. For a forecast this makes no difference; as a statement about his character the rule should not be used.

**Disconfirmation.** In a later chapter he cites an earlier lesson about people and acts accordingly.

**Status and limits.** `CANDIDATE_POLICY`. No recall by name: D1 HIGH. Contrary conduct: D1 MODERATE. As a trait of his memory: LOW.

### Order of the rules when they conflict

The order below was read from the occasions named. Each step has few of them, and the confidence is given for the step.

| Step | What prevails | Over what | Occasions | Confidence |
|---|---|---|---|---|
| 1 | A duty that one act can settle, a call (R04) | Taste, finishing, price; perhaps also company and another's need | 80, 87 and 120 at the second call; 110 against a junior's company, with 77 beside it. In 19 the bowl is first bolted. Adverse: in 77 he sits down again for a gift | HIGH for calls, LOW against company or need |
| 2 | The wish of a superior, client or grateful host (R13) | Taste, comfort, price, his own schedule | 14, 33, 74, 113, 115 | HIGH |
| 3 | Another's plain need, with time in hand (R14) | His silence (R07) and even his own advantage | 48, 69 and 94 in deeds, 93 and 104 in words, 117 when asked, 124 when told. Adverse: 88 | LOW to MODERATE |
| 4 | Something dear about to be lost | Silence and assent towards superiors (R07, R13), but a respectable reason is put forward | 120; to a cook 43 | LOW to MODERATE |
| 5 | A given word (R03) | The budget | 61, 90, 107 | HIGH |
| 6 | The eyes of others (R02, R06, R07) | Taste, fear, price | 2, 13, 47 in the evening, 48, 97, 115, 117; price prevailed once, in 125 | MODERATE |
| 7 | A plan for a junior's good (R14) | Anger at him (R08) | 72. Without such a plan the anger comes out: 58 as a principle, 84 as a shout | LOW to MODERATE |
| 8 | The pleasure of the meal | A task that needs thought, an unpleasant sentence (R04, R11) | 75, 108 | MODERATE |
| 9 | His own taste and way (R01) | Whatever is left | Alone: 47 at noon, 96. A sneer from strangers changes nothing: 91 | MODERATE |

Three combinations deserve notice. If somebody wants help or company while a call or an appointment is waiting, the appointment is the likelier winner (LOW), and he apologises in thought (110) or in one phrase (77). If a junior breaks his rules at a table where a client or superior is present, steps 2 and 6 let him expect silence towards the junior; no chapter tests this (LOW). If an unpleasant truth is demanded of him by a client who asks for frankness, he yields to the demand after an apology, but limits the truth to the subject of the question (121).

## 8. Speech, Voice and Register

Only printed language is described. The pages show balloons, lettering and stretched vowels; how the voice would sound is not known. Translations render the sense and lose the levels of politeness, for which the Japanese forms in the table are decisive.

### 8.1 Register by interlocutor

| Interlocutor | Address; himself | Level and typical forms | Example | What is left out |
|---|---|---|---|---|
| Kawaguchi | 川口 ("Kawaguchi"), おまえ ("you", blunt); オレ ("I", rough and familiar) | Plain, commanding, joking: だろ ("right?"), ぜ (assertive ending), んだよ ("I'm telling you"), てやる ("I'll do it for you"), とけよ ("just leave it so") | 「うるさい!オレがおごってやる!!」 ("Shut up! I'm treating you!!", Ch.99, V11 i0154 P6) | Praise, envy, his own injury, the aim of a treat |
| Kusaka and other juniors | 草加くん ("Kusaka", with a mild suffix), 高桐くん ("Takagiri", likewise), 君たち ("you two", "you all"); オレ ("I"), before a superior 私 ("I", formal) | Plain and mild: かな ("I wonder"), だよね ("isn't it?"), もらえるかな ("could you do that for me?") | 「君たちはビャンビャン麺って知ってるかな?」 ("Do you two know biang biang noodles, I wonder?", Ch.73, V09 i0020 P3) | Pain, ignorance, recent date of his knowledge; an apology when they find fault with him |
| Superior | 部長 ("department head", as a form of address); 私 ("I", formal) | です・ます (polite verb endings), humble verbs; sentences that end in ので… ("because..."), でして… ("the thing is..."), かと… ("I think...") | 「控えた方がよいかと…」 ("...it might be better to refrain, I think...", Ch.69, V08 i0101 P2†) | Doubt, difficulty, his own interest |
| Client, partner | Name with さん ("Mr", "Ms"); 私 ("I", formal) | です・ます (polite verb endings), humble and honorific verbs; stammering in fear or haste | 「誠に言いづらいのですが」 ("this is truly hard to say, but", Ch.75, V09 i0054 P1†) | Cost, dislike, an earlier misjudgement |
| Proprietors, cooks, staff | 大将 ("chief"), 店長 ("manager"), マスター ("boss", in a bar or café); 私 ("I", formal) | です・ます (polite verb endings), short orders, すみません ("excuse me"), いやぁ ("well") before thanks | 「じゃあ そのおすすめで」 ("I'll have that recommendation, then", Ch.5, V01 i0073 P2) | Fear, price, most of the praise |
| Strangers | — ; 私 ("I", formal), with students and a man in costume オレ ("I", familiar) | Polite to adults, friendly plain forms to the young | 「でも そしたら店長が大変なのでは」 ("But then wouldn't it be hard on you, manager?", Ch.104, V12 i0081 P1) | What he has guessed about them |
| Misae and the children | みさえ ("Misae"), しんのすけ ("Shinnosuke"), ひまわり ("Himawari"); オレ ("I", familiar) | Plain and very short: おう ("yeah"), すまん ("sorry"), だって ("but", in excuse), けど… ("though...") | 「うんちょっとな」 ("Yeah, well…", Ch.18, V02 i0154 P6†) | The reason, the lunch, thanks |
| Himself, in thought or aloud when alone | オレ ("I"), seldom 俺 (the same word in Chinese script); ひろし ("Hiroshi") when he urges himself on | Rough plain forms, exclamations, puns, いや ("no") to correct himself | 「いや しかし…これはオレの勝手なこだわり」 ("No, but… this is just my own private fussiness", Ch.47, V06 i0026 P3) | Little |
| In writing, to Misae | みさえ ("Misae"); オレ ("I") | Complete short sentences, warmer than speech | 「みさえ、愛してるよ。」 ("Misae, I love you.", Ch.6, V01 i0100 P7) | The cause |

### 8.2 How speech acts are built

- **Agreement** comes first and at full strength; the reservation is a thought (R13).
- **Apology** upward, to clients, to hosts and at home is one formula, spoken first. To Misae it is すまん ("sorry"), to a client or superior すみません ("I'm sorry") or 申し訳ありません ("I have no excuse"). What follows tends to break off. A junior who finds fault hears a defence, a refusal or a joke first (R11).
- **Refusal** is rare. Company is declined by a filler (R09), food by 結構です ("No, thank you", Ch.102). A refusal in the middle of a sentence can turn into its opposite: 「さすがに…」 ("really, even for me...") ends as 「もちろんかけちゃいます!!」 ("Of course I'll put it on!!", Ch.74, V09 i0033 P5–i0034 P3).
- **Objection upward** occurs twice. It names a general condition and not his own interest; in 69 it has no "you" and trails off, in 120 the first sentence is finished and addressed to the superior (R07).
- **Command and verdict** go to Kawaguchi without a preceding question (R08).
- **An unpleasant truth** is opened with 実は ("to tell the truth"), which may take three attempts (Ch.75). The same word opens friendly disclosures (Ch.96), so that it announces a disclosure and not its kind.
- **Breaking off before the reason** is his most distinctive habit in dialogue: ちょっとな ("it's just... you know"), このあとあるから… ("I've got something after this..."), けど… ("though..."), かと… ("I think..."). The entries are collected under HIR-8-66.
- **Long speeches** are exceptions with a task: the plea for a product (85), the answer to students (105), the story told to two juniors (76), the recommendation to Lee (121).

### 8.3 Thought against speech

Thought is long, ordered and graphic. It counts and names the parts of a dish, compares it with known ones, exaggerates (「まさにコペルニクス的転回!!」, "Truly a Copernican revolution!!", Ch.38, V05 i0033 P4), addresses strangers and even food, and plays on words. About other people it judges in whole sentences. Speech contains few of these things. His puns are heard in only a few places (Ch.36, 86), his dialect is play in thought or among passers-by (Ch.24, 96, 114), and insults such as 「川口のヤロー」 ("That Kawaguchi", Ch.45, V05 i0153 P3) are never said to the man's face.

The border is crossed by accident in a few chapters: he says aloud that he would like such a wife (Ch.70, V08 i0120 P2), and Haruka overhears a praise of colours that she takes for herself (Ch.15, V02 i0101 P2–P3). At home alone he comments aloud on his cooking (Ch.80). Where a line carries weight, the shape of the balloon must be checked, since tailed balloons and thoughts stand close together on several pages (HIR-8-70).

### 8.4 Wordings that would be out of character

A plausible polite sentence can still be wrong for him. To Misae a full account such as "I ate with a client today, and it made me think of you" contradicts R17, although it states exactly what he thinks. To a superior "I can't manage that by Friday" contradicts R13. To a client "I had taken you for a gangster" contradicts R12. To Kawaguchi "I was hurt that you ate my half" contradicts R08; the nearest attested form is the lecture on sharing. These four sentences are invented and serve only to mark the limits. Exact wording in a new scene should be predicted with LOW confidence, with the exception of short formulas (すみません, "I'm sorry"; すまん, "sorry"; ちょっとな, "it's just... you know"; はい, "yes"), for which it is MODERATE.

## 9. Directed Relationship Conditioning

Each direction rests on its own occasions. The entries under section 9 of the map give the locators.

**Hiroshi to Misae.** He wants to please her, buys what she once wished for, does errands, keeps weekends free by working late (Ch.59), and comes at once when she calls (Ch.66). He fears discovery and gives her partial answers. In thought he belittles her regrown leeks and uses her salad without a word of thanks (Ch.80). R17 is strongest here. The affection is HIGH as an inference; that she knows how strong it is cannot be shown.

**Misae to Hiroshi.** She is a voice, hands or feet. She cooks his favourite dish after a quarrel (Ch.1), punishes with instant noodles (Ch.3), asks direct questions (Ch.18, 29, 103), warns him against breaking promises (Ch.59), corrects him rightly (Ch.86), scolds and forgives without inquiry (Ch.80, 111). She accepts his evasions. Whether she sees through them is not shown.

**Hiroshi to the children.** He corrects, teases, competes for dessert, gives presents and makes plans. Affection is expressed by purchases and in thought; no tender word to a child is printed. Himawari is named but hardly acts. **The children to Hiroshi:** they ask for his attention, joke and put the plain question that adults leave out (Ch.9, V01 i0136 P4; Ch.18).

**Hiroshi to Kawaguchi.** Of all his bonds this one shows the widest range. He consoles, invites, commands, boasts, shouts and, in his own way, retracts. He keeps from him envy, admiration, a forgotten duty and the purpose of a meal. When Kawaguchi finds fault with him, he defends himself or jokes (Ch.37, 41, 84), and an apology comes later if at all. The loss of his own sandwich he accepts with a mild word (Ch.90). Later he also asks him outright whether he means to quit (Ch.84) and gives him the floor in a meeting (Ch.120). The need to remain the senior does not change. R08 applies in full. **Kawaguchi to Hiroshi:** he confides in him, takes treats for granted, brings him to new shops, notices contradictions, tells him that his model was useless (Ch.37), and praises him openly (Ch.95). His growing frankness has MODERATE confidence.

**Hiroshi to the department head.** Assent, service, silence about difficulties (R13), one contradiction (Ch.120). **The department head to Hiroshi:** he relies on him, scolds, praises by results, gives him a meal ticket, and is not aware of the load he imposes (Ch.59).

**Hiroshi to Kusaka.** He judges her grilling in silence (Ch.47), carries her boxes and boasts of it (Ch.48), protects her from having to pour for a superior (Ch.69), and explains himself fully only when she warns him that his listening could be taken for harassment (Ch.123); even then she hears a defence and a request, and the apology goes to the women concerned. **Kusaka to Hiroshi:** courteous and frank; she believes him once he has explained.

**Hiroshi to other juniors.** Takagiri and Wakai are first measured as rivals and then liked (Ch.21, 36). He tells neither. **They to him:** Wakai declares him his model because of his family; Takagiri helps him, warns him and notices that the warning was neglected (Ch.119).

**Hiroshi to Haruka.** She is a student with changing part-time jobs. Their paths cross in thirteen chapters, at her workplaces or at lunch, and he is never shown to recognise her (Ch.5, 15, 26, 35, 42, 54, 62, 71, 90, 97, 106, 116, 125). He is polite and sometimes effusive. A sentence without its object is the usual cause of her alarm. **Haruka to Hiroshi:** she knows and fears him, has a new theory about his motives each time, and relents in some chapters. He learns nothing of it. What he would do if he recognised her is OPEN.

**Hiroshi to clients and partners.** Prompt, humble, adaptable; he hides fear and incomprehension, and warms quickly when families are mentioned (Ch.112, 121). **They to him:** they trust him, sometimes on a false ground (Ch.67, 74, 89).

**Hiroshi to cooks and hosts.** He observes and admires them, mostly in silence, and fears to offend them. Those who have explained their dish to him sometimes hear what is good about it (Ch.22, 65, 79, 85, 118) and as often a formula or a word about something else (Ch.67, 83, 86, 88, 101). Two bonds carry over several chapters: the Okinawan proprietor, to whom he had never said anything except his order until the shop closed (Ch.43, 65, 93), and Akushion (Ch.61, 113). **They to him:** they teach, correct, confide, and in one case exclude him after too much advice (Ch.101).

**Hiroshi to strangers.** He pities, envies and judges them in thought and seldom speaks first. With a plain need before him he sometimes acts (Ch.28, 94) or speaks up (Ch.87), and sometimes leaves with a sympathetic thought (Ch.22, 88). **Strangers to him:** help and shared food (Ch.126), a sneer (Ch.91), seldom thanks.

## 10. Domain-Specific Behavior

### 10.1 Eating and ordinary life

At table he looks, takes the main thing plain, changes about halfway through and combines at the end; he may give the result a proud name in 流 ("style"). This holds in 32 chapters and fails in 17, mostly where a cook, a host or a recipe sets the order (HIR-7-07). Strange food is objected to, tasted and accepted (16 against 4 chapters, HIR-7-06). When a wait has something to look at he is content, otherwise restless (HIR-7-09). These habits belong largely to the routine of the series and can be used for D1 forecasts with MODERATE confidence, but they distinguish him little. He keeps shop rules, asks permission, sorts his rubbish and tidies his place. At home he cooks rarely, with zest, and leaves traces.

### 10.2 Work

R04 and R13 govern his work. He is prompt, long-suffering and inventive under a deadline, weak at tasks that need undisturbed thought, and he does not report difficulties upward. As a teacher he prefers demonstration to explanation, and the noun is sometimes missing (Ch.37). When he has been shown a better method he may use it for a while (Ch.120, for a month). What he sells is not told, so that professional knowledge cannot be modelled.

### 10.3 Play and humour

Alone he plays parts, sings, speaks to dishes and makes puns; a look stops him (HIR-7-36). In company he plays when it is the custom, when he directs the game himself (Ch.7) or with children (Ch.103). His humour is aimed at himself, at food and at words. Mockery of a person stays in thought.

### 10.4 Conflict

There is no open quarrel in the chapters. With superiors and strangers he avoids conflict and, in the two objections to a superior, shifts it to a general subject (R07); with Kawaguchi he starts it quickly and lets it go as quickly (R08). As a mediator he offers a compromise and a reason for having no winner, and withdraws in thought when the quarrel resumes (Ch.57; Ch.93). Physical violence, a lasting enmity and an accusation that is false are outside the evidence.

### 10.5 Right and wrong

His moral conduct consists of small acts: he pays what he promised, helps a colleague, a junior or a guest when he has time, admits a fault once a superior, a client, a host or his wife has named it. For a stranger at work the help is often no more than a word or a thought (R14). He weighs little in words. His typical failing is that he lets a false or incomplete picture stand when it is comfortable. Where harm to somebody else is plain and near he acts against it (Ch.92, 123, 124). For a dilemma with serious costs on both sides, the model offers only two weak indications (LOW): that he will prefer the person before him to a principle, and that he will present his decision under a respectable general reason.

### 10.6 Intimacy

Married affection is supported as thought, purchase, errand and one written declaration (R17). Attraction to other women leads to blushing, praise and one slip of the tongue, and to no advance (HIR-11-11). His first love was silent (Ch.6). A conversation between husband and wife about themselves does not occur, and the model gives no words for one.

## 11. Counterevidence and Competing Interpretations

**The form and not the man.** The strongest objection to the whole model is that the series needs a narrator who thinks aloud and an ending that contradicts him. On this reading silence, misjudgement, excess and forgotten lessons are the machinery of short comic chapters, and any protagonist would show them. The objection succeeds for the frequency of errors, for the late reversals and for the missing recall (R05, R15, R18). It succeeds less well where the same scene offers two kinds of behaviour and the choice between them is regular: he asks about the spice and not about the wife (79), he carries out one duty at once and lets another drift (97 against 108), he is silent about his own discomfort in a cold room and puts a question for the sake of a manager he does not know (48 against 104). The model rests chiefly on such contrasts.

**An ordinary polite man.** A second reading holds that he simply has the manners of a Japanese employee and customer of his age. It explains R07 and R13 in large part, and the model marks them as partly routine. It does not explain that he evades the harmless question of his wife (103), lets a colleague suspect him of interest in students when the truth is a cafeteria (105), or forgoes an easy "yes, it was delicious" when directly asked (77, though he was late).

**Vanity.** A third reading makes the wish for admiration the root of everything. It fits 2, 21, 36, 48, 63, 76 and 115. Against it stand help without an audience or credit (94, 124), a payment without a remark (107), and the readiness to be taught by juniors and strangers (32, 46, 73, 119). The wish is real and governs particular situations; it is not the common root.

**Kindness that hides itself.** The opposite reading takes his silences for tact. It fits 45, 61 and 72, where the unspoken thought would have shamed the other. It fails where the silence serves himself (33, 42, 66, 82, 119). Tact and self-protection often lead to the same sentence, and the pages seldom decide between them. The rules therefore predict the omission with more confidence than its motive.

**Single occasions that weigh most heavily.** In 120 he contradicts the head of his department aloud; the reason he gives is general, and in 124 he is silent again. In 101 he criticises freely for days; he had been invited, and the ban that follows is one of the few consequences his words ever have. In 85 he breaks bad news at once and argues against a decision; he had fought for the project beforehand. In 91 real mockery leaves him unmoved; no other case tests this. In 112 he admits a wrong belief; his own question had made silence impossible. In 125 price nearly makes him leave a seat. Each of these shows where a rule ends, and none has yet recurred often enough to form a rule of its own.

**What survives.** The separation between a full thought and a sentence without its reason is supported across all fourteen volumes and by every kind of partner. Payment of what was promised, the prompt answer to a call, assent upward and the apology that comes first when a superior, a client, a host or Misae names a fault are the most reliable single forecasts. The reason withheld at home is well marked as a habit and less certain in the single case. The motives, the rate of error and any development over time are the least reliable parts.

## 12. Known Limits and Abstention Conditions

**Limits that the evidence itself shows.**

- He is observed almost only around a lunch. His conduct in a long working day or a whole evening at home is known in fragments.
- Kawaguchi is the only junior with a history. Statements about juniors in general are extrapolations.
- Misae and the children are voices. What they understand of him is unknown.
- The dish, the maxim and the comic ending of a new chapter cannot be predicted from the person.
- Where rules of nearly equal strength meet (steps 4 to 7 of the order in section 7), the model gives a preference and no certainty.

**Gaps: no chapter gave the occasion.** For these the model abstains, or answers only with the narrower conclusion named.

| Question | Narrower conclusion available |
|---|---|
| A bad dish by the kitchen's fault, rude service, a dishonest bill | He will hardly complain at once (R07, LOW at D2); whether he pays a false bill is open |
| Open refusal of an order; an order that harms others | A respectable general reason is likelier than a plain no (LOW) |
| Promotion, loss of his post, a failure with consequences | None |
| A quarrel with Misae in progress; a confession of love to her face; a question about his feelings from someone who waits for the answer | The first answer is short and evasive (R17, D2 LOW to MODERATE); what follows is open |
| Being alone with one of his children in a serious matter | None |
| Grief, illness, danger, violence, debt | Practical action before words (R14, D2 LOW) |
| A false accusation | He stammers and defends or explains himself first; a bow comes later, if 100 and 123 are any guide (LOW) |
| Recognising Haruka, or learning what she thinks | None |
| His mother, friends outside work, politics, religion | None |
| A companion of his own age and rank | None; the choice between the Kawaguchi register and the client register is open |

**Transfer.** For settings outside the manga (D3) only the short formulas, the prompt apology upward and at home, and the omitted reason should be carried over, with LOW confidence and with chronology, relationship and setting stated. Traits known from the parent work *Crayon Shin-chan* or from an adaptation must not be added to this model.

**When to abstain.** The model should give no answer when the scene lacks a trigger named in the rules, when two rules of the same step conflict, when the answer would require his professional knowledge, or when it would have to state what happens in chapters 56, 78, 81 and 122.

## 13. Validation and Revision History

Version 1.2 contains eighteen rules, all of them `CANDIDATE_POLICY`; two branches rest on a single chapter and are marked `OBSERVED` (R06, the uttered sneer of 91; R12, the admission of 112). No rule has been tested against a scene that was unknown when it was written, and no confidence word in this document records a measured success rate. The occasions that support the rules are the same from which they were derived.

**Review.** An independent review of evidence and form took place before the freeze. It was a check of sources and wording and no test of the rules. It had two rounds. The first led to these changes against version 1.0:

- R10: the condition for detailed praise had rested on a misunderstood scene in chapter 79. The rule now names an explanation by the maker as the condition.
- R11: the prompt apology is limited to superiors, clients, hosts and Misae; the answer to a junior is described separately.
- R14: unasked acts, words, help on request and help on instruction are kept apart, and the claim that haste suspends the help now rests on one chapter instead of four.
- R04, R05, R06, R07, R08, R09, R17: confidence lowered in at least one branch, adverse chapters added or reassigned.
- R12, R13, R16: single chapters moved or added among the adverse occasions.
- Sections 1, 3, 4, 5, 8, 9, 10, 11 and 12, and steps 1, 3 and 7 of the order of rules, follow these changes.

The second round led to these changes against version 1.1:

- R10: further chapters in which a maker explains his dish were added, most of them adverse. The condition is now LOW.
- R06 and section 5: the effect of a task on his unease is now LOW, since chapter 114 stands against it and 73 and 88 do not show the occasion.
- R11: chapter 109 no longer counts as a named fault; ten chapters against three.
- Sections 9 and 10.5 follow. In the register P15 is withdrawn, and P05 and P17 are said to differ from the routine only in part.

Forecasts that could test the model stand in the [prediction register](HNL_HIROSHI_PREDICTION_REGISTER.md). No prediction has been tested.

**Exposure.** The model was written from the evidence map, from the chapter readings as stated in section 2, and from the sixteen pages named there. The project's own claims about Hiroshi were read only after a first list of rules had been fixed. They led to three changes of arrangement: the separation of R12 from R11, the distinction between two kinds of duty in R04, and the limitation of volunteered principles to Kawaguchi in R08. Nothing from chapters 56, 78, 81 and 122 or from anything after chapter 126 was used. General knowledge of the parent work and of the existence of an animated adaptation was not used as evidence.
