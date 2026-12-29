---
title: "Style of Hiroshi Nohara's Lunch — people, relationships and expression, V06 to V10"
series: hiroshi-noharas-lunch
artifact_id: HNL_PERSON_RELATIONSHIP_LEDGER_V06_V10
artifact_type: character_relationship_ledger
generation: HNL-G1
version: "1.2"
status: canonical
authority_scope: "Person, state, knowledge, directed-edge, expression and qualification records for V06 to V10, with the schemas and the state in force at the end of V05; no reconstruction finding"
source_boundary: "HNL-JP-V06-W01 through HNL-JP-V10-W01; admission state is owned by the entrypoint"
canonical_home: series/hiroshi-noharas-lunch/HNL_PERSON_RELATIONSHIP_LEDGER_V06_V10.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression, V06 to V10

Rows for V01 to V05 are in [the earlier ledger](HNL_PERSON_RELATIONSHIP_LEDGER.md). This file begins with the schemas and the state in force after the [semantic checkpoint after V05](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md). The tables headed "at the end of V05" are not edited after opening; a change stands in the block of its volume. A correction to an earlier row is entered here under that row's ID. Chapter numbers run through (1–9 V01, 10–18 V02, 19–27 V03, 28–36 V04, 37–45 V05), so that a cumulative table can be cut at the end of any volume.

| Control | Present state |
|---|---|
| Volumes entered | 2 of 5 (V06, V07) |
| Established people / state / knowledge events | 13 / 85 / 44 |
| Directed edges / Japanese or ordinary samples | 72 / 70 |
| Qualification | 3 QUALIFIED_PENDING, 10 DEFERRED_EVIDENCE |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Comic rendering, a monologue's self-description, a running gag, or anything remembered from クレヨンしんちゃん or an adaptation cannot substitute for person-level evidence. A person known from the parent work is recorded only from the supplied pages, with names, relations and circumstances as those pages establish them.

## Typed schemas

The schemas are those of the earlier ledger, in the form amended by the [first-volume review](audits/HNL_V01_ARCHITECTURE_REVIEW.md). Each volume's rows form a block headed `## VNN records`, with the witness stated once, and a reference to another volume carries its number, as in `V01 i0012 P3`.

**Identity:** `subject_key | source_name | preferred_name | nicknames/aliases/forms_of_address/disclosure_points | reading_locator | latin_form_basis | first_paratext_locator | first_narrative_locator | confidence`. The reading locator cites the ruby or other source of the kana reading. The basis of the Latin form is PRINTED, OFFICIAL or PROJECT_TRANSLITERATION; the V02 transaction supplies both fields for HNL-P0001 to HNL-P0007. The title names 野原ひろし; that is paratext, and the identity record still needs a narrative locator. Immutable HNL-P0001-style project keys are assigned only after inspection; they are not global discovery IDs.

**State:** `event_id | subject | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | type | trigger/stakes/constraints (time, money, company, work) | evidence_layer/confidence | comic_presentation_flag | monologue_only_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. Type: DISPOSITION, PREFERENCE_OR_HABIT (a stated usual choice, restraint, liking or aversion, with the person who reports it), CIRCUMSTANCE (work, household, origin, means), DEVELOPMENT or TEMPORARY. A mood or need that belongs to one meal stays in the meal row. A disposition receives a new row only when a volume changes its scope, confidence or main exception. The V02 transaction adds the habits, preferences and occupation that V01 states and no row yet holds. The comic-presentation flag marks states shown only through exaggerated rendering; the monologue-only flag marks states asserted only in the subject's own monologue.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/UNKNOWN | how_acquired | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. A row is needed only where a belief outlives its chapter, is never corrected or keeps two people apart; an error corrected within the chapter is counted in the chapter comparison, together with the beliefs that prove right.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | setting (WORK/MEAL/DOMESTIC/OTHER) | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | knowledge/power/seniority_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. From V02 a pair that recurs has one row per direction and volume, with that volume's instances inside it and `prior_edge` naming the previous row in the same direction; a separate row is used only when the relationship changes within the volume. A one-chapter encounter with staff or a stranger stays local unless it recurs or changes something.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/WORK/MEAL/DOMESTIC/MIXED) | opportunity | behavior/inaction | layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature | baseline/exception | claims/reading/locators`. Layers follow the [method](HNL_ANALYTICAL_METHOD.md#monologue-japanese-register-and-page-form), including WRITTEN_MESSAGE and SPEECH_ALONE. Missing opportunity is GAP. Private thought and monologue are not spoken register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists. The first assessment was made at the semantic checkpoint after V05; the next is made at V10 or at a trigger named in a record.

## People in force at the end of V05

Carried forward from the [semantic checkpoint after V05](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md#42-people-in-force-at-the-end-of-v05); no key is new. The identity records are in the earlier ledger.

| Key | Person | Established through V05 | Not established | Outcome |
|---|---|---|---|---|
| HNL-P0001 | 野原ひろし (Hiroshi Nohara) | Thirty-five, 係長 ("subsection chief"), salesman, employer practically certainly 双葉商事; from Akita, lives in かすかべ (Kasukabe); wife and two children; a lunch budget; slight gain in weight. Thinks in enlarged language, sometimes takes his standards back, recovers quickly, finishes what he is served where finishing is hard | Department, amount of the budget, home town; why he leaves so much unsaid; conduct in serious trouble | QUALIFIED_PENDING |
| HNL-P0002 | みさえ (Misae) | His wife. Messages, voice and hands. Reconciles first after a quarrel, sets a penalty, yields to the boy, asks when he puzzles her, answers praise with pleased mock protest; was on a diet without carbohydrates in V02 | Face, past, conduct outside the house, whether she learns what moves him | DEFERRED_EVIDENCE |
| HNL-P0003 | しんのすけ (Shinnosuke) | Their son; a voice, once a silhouette. Fond of hamburger, teases, notices his father's mood | Face, age, a scene of his own | DEFERRED_EVIDENCE |
| HNL-P0004 | 川口 (Kawaguchi) | Junior colleague in fifteen chapters, named or remembered in two more. Holds to his own taste without quarrel, likes new and talked-about places, speaks his relish aloud with distinctions, watches his senior's face. Two mistakes, one large contract, two presentations and a proposal without shown results | Given name, age, home, any thought; whether his work succeeds; whether he has grown franker | QUALIFIED_PENDING |
| HNL-P0005 | the department head | Shouts under pressure, asks with an apology, credits a subordinate generously and on a false ground | Name, aims, whether he learns the truth about the takoyaki | DEFERRED_EVIDENCE |
| HNL-P0006 | 遥 (Haruka) | Waitress with printed thoughts in 5, 15, 26, 35 and 42, each time in another job. Observes exactly, refers what she sees to herself, doubts, works on under fear, tells nobody | Surname, age, life outside work, why she changes jobs, whether her experience of him accumulates | QUALIFIED_PENDING |
| HNL-P0007 | the waitress of the school-days coffee shop | One memory of Hiroshi's in 6 | Name; anything outside that memory | DEFERRED_EVIDENCE |
| HNL-P0008 | ひまわり (Himawari) | The second child, a girl; one infant sound in three chapters | Everything else | DEFERRED_EVIDENCE |
| HNL-P0009 | the owner of the coffee shop | Elderly, alone at work, a trembling hand; 6 and 18 | Name; whether he knows his guest | DEFERRED_EVIDENCE |
| HNL-P0010 | 高桐 (Takagiri) | New employee of twenty-two; courteous, a photographer of food; one refusal and one warm post in 21 | Whether the post is feeling or manners; whether he knows that Hiroshi read it | DEFERRED_EVIDENCE |
| HNL-P0011 | 若井 (Wakai) | From Osaka; witty, curious, hesitant before a confession; calls Hiroshi his goal in 36 | Conduct among equals; the project; whether he learns of the rivalry | DEFERRED_EVIDENCE |

## Directed bonds in force at the end of V05

Carried forward from the [semantic checkpoint after V05](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md#5-directed-bonds). Each direction is stated separately. The last column names what the first person is not shown to know.

| Direction | State through V05 | Latest record | Confidence | What the first person is not shown to know |
|---|---|---|---|---|
| Hiroshi → Kawaguchi | Care for a junior beside claims to superiority in every volume. Consoles and commands in 7, treats him with hidden resentment in 13, hides a lapse in 19, lectures and gives way in 20, learns in 32, refuses and apologises in 41, coaches in 45. Frankness comes and goes (in 32 and 41, not in 13, 20, 31, 33, 45); no line of growth | HNL-D-0047 | HIGH | What became of the first presentation; what 「けど あれは…」 ("But that one…", V05 i0088 P4) meant |
| Kawaguchi → Hiroshi | Trust and liking throughout; asks his judgement; answers and objects more often from V03 on. The situations that call for an answer have changed for certain, he himself perhaps: LOW to MODERATE | HNL-D-0048 | HIGH for trust | The anger of 13, the forgotten papers of 19, what was better about his pancake in 20, that the "research" of 33 never happened, which dish was acted out in 37, where the saying of 41 comes from |
| Hiroshi → Haruka | Friendly in all five meetings; never notices that they have met before | HNL-D-0049 | HIGH | Her fear, her name, that she is always the same woman |
| Haruka → Hiroshi | Knows him at once from the second meeting on. Carries forward recognition, count and suspicion; no doubt or better opinion of hers is recalled at the next meeting | HNL-D-0050 | HIGH for the fear, MODERATE for the whole | Every true cause of his conduct towards her |
| Hiroshi → Misae | Attachment, careless in words, voiced when he is pleased; an unfinished apology in thought in 1 | HNL-D-0051 | HIGH for attachment | How long he let her wait in 40 |
| Misae → Hiroshi | Care, reliance, directness; asks and is not shown receiving a usable reason | HNL-D-0052 | HIGH | The lunches behind his moods in 6, 18, 29 and 45 |
| Hiroshi → Shinnosuke | Restraint and routine sternness; fond in retrospect | HNL-D-0045 | MODERATE | – |
| Shinnosuke → Hiroshi | Teasing, playful defiance, notice of his mood | HNL-D-0046 | MODERATE | – |
| Misae → Shinnosuke; Shinnosuke → Misae | Care that yields and corrects; confidence that insisting helps | HNL-D-0053; HNL-D-0054, new | MODERATE; LOW to MODERATE | – |
| Hiroshi → the department head | Deference with a wish to please | HNL-D-0037 | MODERATE | – |
| The department head → Hiroshi | Orders under pressure in 4; goodwill and trust on a false ground in 33 | HNL-D-0038 | HIGH for 33 | That there was no research |
| Hiroshi → Wakai | Rivalry, then remorse and goodwill, in 36 | HNL-D-0039 | HIGH | – |
| Wakai → Hiroshi | Respect and liking | HNL-D-0040 | HIGH | The rivalry |
| Hiroshi → Takagiri | Condescension, then liking, in 21 | HNL-D-0031 | HIGH | – |
| Takagiri → Hiroshi | Courtesy and goodwill | HNL-D-0032 | MODERATE | That Hiroshi read the post |
| Hiroshi → the owner of the coffee shop | Silent concern | HNL-D-0027 | MODERATE | Whether the owner knows him |

## Qualification

The eleven records are carried forward from the [semantic checkpoint after V05](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md#43-qualification); new records are appended to the table.

| subject_key | assessment_boundary | Outcome | Source-grounded rationale | Largest gaps | Next review trigger | Monograph path | Self-containment ref | Fidelity ref | Prior record |
|---|---|---|---|---|---|---|---|---|---|
| HNL-P0001 Hiroshi Nohara | V01–V05, ch. 1–45 | QUALIFIED_PENDING | Thought, speech, writing and conduct in all forty-five chapters, before his wife, children, junior, superior, clients, staff, strangers and alone. His account of himself is repeatedly tested by the pages (V01 i0140 P1–P3, V02 i0070 P6, V05 i0036 P5). Counterexamples exclude a sketch of the boastful eater: remorse (V04 i0153 P3), an apology that names the fault (V05 i0088 P4), thanks across years (V05 i0121 P4) | Why he does not tell others what moves him; any work task followed to its result; a long conversation with Misae; parents, siblings and friends; how he acts in serious trouble | V10 checkpoint; or a volume in which he explains his silence, suffers a lasting change of work or home, or a trait held since V01 fails | NONE | NONE | NONE | NONE |
| HNL-P0002 Misae | V01–V05, ch. 1–45 | DEFERRED_EVIDENCE | Convergent evidence exists: in ten chapters her own words show warmth and penalty (V01 i0020 P5–P8, i0052 P6), authority and yielding (V02 i0020 P6, V01 i0136 P3), direct questions (V02 i0154 P6, V04 i0036 P6, V05 i0070 P5) and pleasure under mock protest (V05 i0154 P6). Variation across contexts and interlocutors is small: nearly every line is addressed to Hiroshi, a few to the boy, and nine of the ten chapters show her on food. The pages do not yet supply constraints that exclude the general sketch of a capable wife who runs the dinner table with affection and firmness. The part being small, the missing face and the absence of printed thought are not reasons for this outcome | Conduct towards anyone outside the house; a scene in which she decides something other than food; aims of her own beyond a diet; her past; what she makes of his unexplained moods | A scene of more than a page that she carries; a decision outside meals; a meeting with someone from Hiroshi's work; an answer of hers that contradicts the present sketch; at the latest the V10 checkpoint | NONE | NONE | NONE | NONE |
| HNL-P0003 Shinnosuke | V01–V05, ch. 1–45 | DEFERRED_EVIDENCE | A recognisable voice in seven chapters or reports: appetite and envy (V01 i0044, i0052 P2), notice of his father's mood (V01 i0136 P4), teasing (V02 i0154 P6–P7, V05 i0154 P6), the excuse 「よかれと思って」 ("I meant well", V04 i0154 P4). One or two lines each time, always as a reply to his father or as the cause of a scolding | Face, age, any scene of his own, conduct towards anyone outside the family, what he had "meant well" | A chapter in which he is present at a meal and speaks through several panels | NONE | NONE | NONE | NONE |
| HNL-P0004 Kawaguchi | V01–V05, ch. 1–45 | QUALIFIED_PENDING | Speech and conduct in fifteen chapters, in office, restaurant and on the telephone, in dejection, success, reproof, play and coaching. Convergent: his own taste without quarrel (V02 i0056 P6, V04 i0076 P2), new and talked-about places (V01 i0105 P1–P2, V04 i0056 P2), relish and discrimination aloud (V02 i0068 P3–P4, V05 i0147–i0149). Constraints: deferent and blunt to the same man (V05 i0006 P3, i0020 P3), dutiful assent beside bargaining (V03 i0030 P1–P2, i0033 P7), yielding under insistence (V05 i0145 P1) | No printed thought; hardly seen without Hiroshi; given name, age, home and family; whether his work succeeds; whether his frankness has grown | V10 checkpoint; or a scene without Hiroshi, a printed thought, the result of a presentation, or an unwelcome order that he refuses | NONE | NONE | NONE | NONE |
| HNL-P0005 the department head | V01–V05, ch. 1–45 | DEFERRED_EVIDENCE | Two manners in two situations: a shouted order (V01 i0068 P4–P5), a request with an apology and generous credit (V04 i0100, i0102 P1–P5). Mostly a function in the plot; the identity of voice and drawn man is itself MODERATE | Name, aims, judgement of Hiroshi over time, conduct when he learns that he was wrong | A third scene with speech; discovery of the truth about the takoyaki | NONE | NONE | NONE | NONE |
| HNL-P0006 Haruka | V01–V05, ch. 1–45 | QUALIFIED_PENDING | The only recurring person besides Hiroshi whose thoughts are printed, in five chapters and five workplaces. Convergent: she observes exactly and refers what she sees to herself (V02 i0097–i0101, V05 i0097–i0099); she does her work under fear (V02 i0104 P3, V05 i0093 P2). Constraints exclude the silly waitress: she doubts her own inference (V03 i0136 P6, V05 i0103 P4), reasons from evidence (V05 i0093 P1), is moved (V04 i0133 P3) and scrupulous (V04 i0133 P4). Conduct varies between customer, managers and herself | Surname, age, life outside work, why she changes jobs; whether other guests frighten her; whether her experience of him ever accumulates. All her evidence is one situation repeated, so that the portrait will be short and bounded | Her next meeting with Hiroshi (HNL-PD0043); any scene without him; a conversation about him; V10 checkpoint | NONE | NONE | NONE | NONE |
| HNL-P0007 the waitress of the school-days coffee shop | V01–V05, ch. 1–45 | DEFERRED_EVIDENCE | Seen in one memory only (V01 i0097–i0099): friendly, notices his books and his usual order, has a boyfriend. All of it is what a boy in love recalled | Name, eyes, any act or word outside his memory; whether she noticed his feeling | A second memory or a meeting in the present | NONE | NONE | NONE | NONE |
| HNL-P0008 Himawari | V01–V05, ch. 1–45 | DEFERRED_EVIDENCE | One infant sound, three times (V02 i0154 P7, V04 i0154 P4, V05 i0154 P6), and the inference that she is a girl (V03 i0068 P4) | Everything beyond existence, name and infancy | An act or preference of her own | NONE | NONE | NONE | NONE |
| HNL-P0009 the owner of the coffee shop | V01–V05, ch. 1–45 | DEFERRED_EVIDENCE | Two visits (V01 ch. 6, V02 ch. 18): courteous, alone at work, a trembling hand that Hiroshi thinks has grown worse. A condition and a service, both seen through Hiroshi | Name, thoughts, whether he knows his guest | A third visit in which he says more than an order requires | NONE | NONE | NONE | NONE |
| HNL-P0010 Takagiri | V01–V05, ch. 1–45 | DEFERRED_EVIDENCE | One concentrated chapter (V03 ch. 21): courteous answers without a question of his own (i0043), a gourmet hobby and a habit of photographs (i0044 P3–P4, i0047), small services (i0052), a refusal and a warm post on one evening (i0054 P3, P6). The last pair is real differentiation; the rest is an interview | His thoughts; whether the post is feeling or manners; conduct towards equals; any second situation | Any chapter in which he speaks again, or learns that Hiroshi read the post | NONE | NONE | NONE | NONE |
| HNL-P0011 Wakai | V01–V05, ch. 1–45 | DEFERRED_EVIDENCE | The most differentiated of the one-chapter people (V04 ch. 36): wit on demand (i0146 P8, i0147 P5–P6), curiosity that looks things up (i0145 P4–P6), a joker who falls silent before he performs (i0147 P4), turns to plain speech for what he wants (i0148 P1) and hesitates before a confession (i0152 P2–i0153 P2). One lunch, nearly all of it to a superior | Conduct among equals beyond one group scene; any printed thought; whether his admiration survives; the project | A second chapter with speech; the outcome of the project; news of the rivalry. Reassess at once, without waiting for V10 | NONE | NONE | NONE | NONE |
| HNL-P0001 Hiroshi Nohara, second record | V01–V06, ch. 1–54 | QUALIFIED_PENDING | The trigger "a volume in which he explains his silence" is met in part: twice he gives a reason for keeping back displeasure (V06 i0026 P3, V06 i0044 P6–i0045 P3). It covers two silences of a kind and not why he leaves out what moves him. The outcome is unchanged | As before; also whether regard, manners or shame keeps him quiet | V10 checkpoint; or the other triggers of the first record | NONE | NONE | NONE | first record above |
| HNL-P0006 Haruka, second record | V01–V06, ch. 1–54 | QUALIFIED_PENDING | Both triggers are met: a next meeting and fourteen pages without him. The scene confirms from another situation that she observes exactly, corrects an impression by evidence and keeps her reasons to herself (V06 i0141 P2–P3, V06 i0144 P5–i0146 P5, V06 i0153 P1–P3). The one-situation limit is loosened: she is also seen with a friend and as a guest | Surname, age, home, course of study; whether she still believes in the letter; conduct in a longer conversation | V10 checkpoint; a conversation about him or with him outside service; a new job | NONE | NONE | NONE | first record above |
| HNL-P0012 the light-haired colleague | V01–V06, ch. 1–54 | DEFERRED_EVIDENCE | New key. Two chapters with speech and conduct: initiative and method at the grill, courtesy, reliance, an apology and a question before she adds a box (V06 i0024 P2–P6, V06 i0053 P6–i0054 P4). Nothing yet excludes the general sketch of a willing junior | Name, rank, any thought, conduct without Hiroshi, whether she notices his silences | Watch note: a third chapter with speech, a scene without Hiroshi, or her learning what he had wanted; at the latest V10 | NONE | NONE | NONE | NONE |
| HNL-P0006 Haruka, third record | V01–V07, ch. 1–63 | QUALIFIED_PENDING | The trigger "a new job" is met. For the first time she introduces herself and explains her shop to the reader (V07 i0123 P3–i0125 P4), and she sees a mistake of his that does not concern her (V07 i0137 P6). Dread, exact observation and silence are confirmed; nothing new weakens the outcome | As before; also why she left her last job and what she would say if he spoke to her about it | V10 checkpoint; a conversation about him or with him outside service | NONE | NONE | NONE | second record above |
| HNL-P0005 the department head, second record | V01–V07, ch. 1–63 | DEFERRED_EVIDENCE | The trigger "a third scene with speech" is met by 59 (V07 i0074 P1, V07 i0075 P4) and probably by 63 (V07 i0139 P2–i0140 P1). He sets a deadline, passes on corrections as a request and announces a competition with goodwill. All of it is the conduct of an ordinary superior, and nothing in it is an aim or a judgement of his own | Name, aims, what he thinks of Hiroshi's work; whether he learns the truth about the takoyaki | A scene in which he judges Hiroshi's work or decides against somebody; discovery of the truth about the takoyaki | NONE | NONE | NONE | first record above |
| HNL-P0013 Akushion | V01–V07, ch. 1–63 | DEFERRED_EVIDENCE | New key. One chapter with much of himself in it: helpful before he knows Hiroshi, exact about his rank, frank about failure and homesickness, a teacher at table, grateful (V07 i0109–i0121). One noon and one listener; nearly all of it is his own report | Conduct towards anybody else; whether he goes on; what he makes of Hiroshi's kindness | Watch note: a second chapter with speech, or news of his career; at the latest V10 | NONE | NONE | NONE | NONE |

### Watch list

These people have no key. A second chapter in which one of them speaks or acts brings a key and a record.

| Person | Why watched | Rank |
|---|---|---|
| Owner of the Okinawa soba shop, V05 ch. 43 | Remembers an order over years, enlarges the bowl, gives his reason, returns thanks in the guest's words, is embarrassed about the bill (V05 i0109 P2, i0111 P1, i0121 P4, i0122 P4). His shop closes, so a return is unlikely | after Wakai and Takagiri |
| Kebab vendor, V03 ch. 22 | Quiz, lesson, pride in his work and a frank word about his children and his custom (V03 i0063–i0069). Partly salesmanship | next |
| The remembered senior, V04 ch. 35 | One generous act with a tactful pretext (V04 i0129 P5–i0130 P6); known only through Hiroshi's memory | low |
| The woman of general affairs, V04 ch. 28 | A purpose of her own and a clear refusal (V04 i0018 P6–i0020); one scene | low |
| The light-haired woman and the man with curled hair and glasses | The same two people beside Kawaguchi at V04 i0140 P4 and V05 i0126 P3; a light-haired woman also at the tasting (V04 i0101); no line is attributed to either in the records | recurrence only |
| Chen (陳) and Lin (林), V07 ch. 57 | Two business partners who quarrel as a form of company, ask Hiroshi for a verdict, are ashamed and invite him to Taiwan (V07 i0042–i0054) | next, if the business or the journey returns |
| The chef of the roll-sushi restaurant, V07 ch. 62 | Employs Haruka; answers Hiroshi's English in Japanese and pauses twice before he does (V07 i0129 P6, V07 i0137 P4) | low, unless Haruka's job continues |

The block of each volume, headed `## VNN records`, is inserted here when the volume is entered, with its witness stated once.

## V06 records

Witness for every bare locator: HNL-JP-V06-W01. Arguments are in the [V06 deep reading](readings/HNL_V06_DEEP_READING.md). The passengers and the shop woman of ch. 46, the shop woman and guests of ch. 48, the two cooks and guests of ch. 49, the client of ch. 50, the people in the queue of ch. 51, the sellers and guests of ch. 52, Masa (マサ) and Mayu (マユ) of ch. 53, and the server, the guests and Sayaka (さやか) of ch. 54 stay local to their chapters.

### V06 identity and forms of address

| Key | Name and forms of address | First locator | Basis; confidence |
|---|---|---|---|
| HNL-P0012, new | Unnamed: the light-haired colleague of Hiroshi's section. Calls him 野原係長 ("Subsection Chief Nohara") and says あたし ("I") | first with words i0022 P2; before that without a line V04 i0101 P3, V04 i0140 P4, V05 i0126 P3 | Face, long straight light hair, fringe and thin plaits at the temples in 47 and 48, the same form of address (i0029 P3, i0053 P6): INFERENCE HIGH. With the silent woman of V05 i0126 P3 and V04 i0101 P3 HIGH, of V04 i0140 P4 MODERATE to HIGH. Clothes prove little: vest and ribbon tie at the office, a pullover at the dinner |

She replaces the first half of the last item of the [watch list](#watch-list); the man with curled hair and glasses stays there. Kawaguchi is named with ruby in 47 (i0033 P7) and again in 48, where he telephones (i0039 P2); in 49 he is recognised by face, forelock and tie (i0070 P2, compare i0027 P3): INFERENCE HIGH. The department head has his title (部長, i0022 P2) and the hair, nose and fold beside the mouth of V04 ch. 32 and 33: INFERENCE MODERATE to HIGH. Haruka is named by a friend, with ruby (i0139 P3). Misae and the children do not appear.

### V06 state

| Event | Subject | Horizon; event time | Proposition | Type; change cause | Trigger, stakes, constraints | Evidence and flags | Counterevidence or alternative | Claims; reading |
|---|---|---|---|---|---|---|---|---|
| HNL-E-0077 | HNL-P0001 | V06 end; ch. 47, 48, 49, 53 | Keeps back displeasure that somebody present could feel as criticism; twice gives a reason that names the others. Prior event HNL-E-0067 | candidate DISPOSITION; REVEALED_NOT_NEW | a shared grill, a cold shop, a worn pub, a stranger's quarrel | SELF_REPORT HIGH for the reasons (i0026 P3, i0044 P6, i0045 P3); INFERENCE LOW as a trait; monologue-only flag | ordinary good manners; reproof of a junior's work (V05 i0074 P3–P4) | HNL-C0021; [section 4](readings/HNL_V06_DEEP_READING.md#4-thesis-a-silence-with-a-reason) |
| HNL-E-0078 | HNL-P0001 | V06 ch. 54; standing | Is a frequent guest of one rice-ball shop, known there at sight | PREFERENCE_OR_HABIT; REVEALED_NOT_NEW | the server greets him as 「鬼常連」 ("demon regular") | server's speech HIGH (i0153 P5, with i0151 P6); number of visits not given | comic slang | HNL-Q0010; [section 7](readings/HNL_V06_DEEP_READING.md#7-haruka-as-a-guest-and-hiroshi-from-outside) |
| HNL-E-0079 | HNL-P0006 | V06 ch. 54; end of first-term exams | Is a student with a friend, Sayaka; looks for part-time work, decides to apply and gives it up on seeing Hiroshi. Prior event HNL-E-0072 | CIRCUMSTANCE and TEMPORARY; CONTEXT | a staff notice; a good lunch; his arrival | speech HIGH (i0139 P2–P3); SELF_REPORT HIGH in thought (i0140 P2, i0153 P3, i0154 P3) | what became of Henorega is not said | HNL-Q0016; [section 7](readings/HNL_V06_DEEP_READING.md#7-haruka-as-a-guest-and-hiroshi-from-outside) |
| HNL-E-0080 | HNL-P0012 | V06 ch. 47, 48 | Takes on the grilling for the table by a method of her own; carries boxes at the office and accepts help | CIRCUMSTANCE; CONTEXT | a dinner with superiors; a heavy load | OBSERVATION HIGH (i0024 P2–P6, i0053 P4–i0054 P4) | a stock junior needed by two jokes | HNL-C0021; [section 6](readings/HNL_V06_DEEP_READING.md#6-two-juniors-who-are-not-told) |

### V06 knowledge

| Event | Subject | Proposition | State | How acquired | Time; reader horizon | Layer and confidence | Locators; claims |
|---|---|---|---|---|---|---|---|
| HNL-K-0035 | HNL-P0012 | That Hiroshi disliked her order and timing at the grill and had one slice of his own | UNAWARE | he asks for the tongs without a reason and says nothing else | ch. 47; the reader knows | INFERENCE HIGH from her conduct | i0026 P3, i0028 P6, i0032 P4, i0033 P2–P5; HNL-C0021 |
| HNL-K-0036 | HNL-P0012 | That the first load strained his arm | UNAWARE; BELIEVES that it was easy | his boast of two days before | ch. 48; the reader learns it one panel earlier | speech HIGH | i0054 P3–P4; HNL-C0015 |
| HNL-K-0037 | HNL-P0004 | That the slice was Hiroshi's own, and that he grilled alone the next noon | UNAWARE; blames yesterday's suit for the smell | infers from what he sees and smells | ch. 47; the reader knows both | speech HIGH | i0033 P6, i0036 P3; HNL-C0015 |
| HNL-K-0038 | HNL-P0004 | That Hiroshi ate at the pub at noon and trusts its cooks | UNAWARE; objects | not told | ch. 49; the reader knows | speech HIGH | i0070 P5–P7; HNL-C0015, HNL-Q0009 |
| HNL-K-0039 | HNL-P0006 | That Hiroshi is a regular of this shop too. Prior event HNL-K-0031 | KNOWS from the greeting; whether she still believes in the letter is UNKNOWN | hears the server, sees him | ch. 54; with the reader | thought HIGH | i0153 P5–i0154 P3; HNL-Q0016 |

### V06 directed relationships

One row for each direction of a recurring pair, with the prior edge in the first cell.

| Event | From → to | Horizon; setting | Expressed position and shown conduct | Recipient response | Inferred state; confidence | Asymmetry | Counterevidence or alternative | Locators; claims |
|---|---|---|---|---|---|---|---|---|
| HNL-D-0055; prior HNL-D-0047 | HNL-P0001 → HNL-P0004 | ch. 47–49; WORK, MEAL | Orders rest and a test by telephone; blames him in thought for the slice; evades a question; overrules him at the pub door with a slap on the shoulder | acts on what he sees; objects once | care and command without explanation; no confidence and no lesson, unlike V04 and V05; HIGH for conduct | seniority | tact towards his disappointment is possible (i0070 P2) | i0033 P7, i0036 P3, i0039 P2–P3, i0070 P5–P7; HNL-C0015, HNL-C0021 |
| HNL-D-0056; prior HNL-D-0048 | HNL-P0004 → HNL-P0001 | ch. 47–49; WORK, MEAL | Takes the free side by a polite inference; tells him that he smells; reports sick; leads him to a talked-about pub and objects to going in | evasion; an order; an override | trust with plain speech; HIGH | junior; lacks two pieces of knowledge | none seen | i0033 P6, i0036 P3, i0039 P2, i0069 P3–i0070 P6; HNL-K-0037, HNL-K-0038 |
| HNL-D-0057; prior HNL-D-0049 | HNL-P0001 → HNL-P0006 | ch. 54; MEAL, two guests | Stands in the door with a faint smile; no word, thought or look at her is drawn | she recoils | NOT_SHOWN; whether he notices her is unknown | he does not know what she fears | none | i0154 P1; HNL-Q0016 |
| HNL-D-0058; prior HNL-D-0050 | HNL-P0006 → HNL-P0001 | ch. 54; MEAL, two guests | Knows him at once as the guest who always comes to her workplaces; gives up the job | none | dread carried forward as a count, without an event of ch. 42; HIGH for the dread, MODERATE for the count | she can stay away, being a guest | a workplace includes its guests, so that the refusal may be prudent | i0154 P2–P3; HNL-PD0043, HNL-K-0039 |
| HNL-D-0059; new | HNL-P0001 → HNL-P0012 | ch. 47, 48; MEAL, WORK | Approves of her tongs, objects to the rest in thought only, allows once that she may have something in mind (i0030 P5), asks for one pair without a reason; carries her boxes twice and boasts | she serves him; trusts his strength | goodwill, with a wish to look good (i0054 P3); silent criticism; HIGH | rank | he offers help before he remembers any boast | i0024 P4, i0026 P3, i0032 P4, i0053 P5, i0054 P3–P4; HNL-C0021 |
| HNL-D-0060; new | HNL-P0012 → HNL-P0001 | ch. 47, 48; MEAL, WORK | Serves him after the superior; answers a request at once; apologises for an earlier load; asks before adding a box | silence; a boast | respect and reliance; HIGH | addresses him by rank | politeness of office | i0029 P3, i0032 P4, i0033 P2, i0053 P6–i0054 P4; HNL-K-0035, HNL-K-0036 |
| HNL-D-0061; prior HNL-D-0037 | HNL-P0001 → HNL-P0005 | ch. 47; WORK, MEAL | Accepts the invitation in humble form; is overjoyed at a treat that he only assumes | none beyond the invitation | deference and pleasure; MODERATE | superior | whether his presence restrains Hiroshi is not said | i0022 P3–P5, i0027 P2–P3; HNL-C0021 |
| HNL-D-0062; prior HNL-D-0038 | HNL-P0005 → HNL-P0001 | ch. 47; WORK, MEAL | Invites the staff after hours and asks Hiroshi by name | assent | goodwill; MODERATE | superior | general sociability | i0022 P2–P3, i0031 P3; none |

### V06 ordinary and expression samples

| Sample | Subject | Audience | Horizon; situation | Layer; attribution | Japanese form and gloss | Register or pragmatic feature | Baseline or exception | Locators; claims |
|---|---|---|---|---|---|---|---|---|
| HNL-X-0058 | HNL-P0012 | Hiroshi | ch. 48; WORK | speech; HIGH | 「これもいいですかぁ?」 ("Is this one all right too?") | polite question with a drawn-out, light ending | asks before she loads | i0054 P4; HNL-D-0060 |
| HNL-X-0059 | HNL-P0001 | the colleague | ch. 47; MEAL | speech; HIGH | 「裏返し用のトングをもらえるかな」 ("Could I have the tongs for turning?") | request softened by かな ("I wonder if") | names the tool and not the reason | i0032 P4; HNL-C0021 |
| HNL-X-0060 | HNL-P0001 | Kawaguchi | ch. 47; WORK | speech; HIGH | 「え? そ…そうか〜?」 ("Eh? D-do I?") | question in answer to a question, with a stammer | evasive, like four earlier answers about himself | i0036 P3; HNL-C0015 |
| HNL-X-0061 | HNL-P0004 | Hiroshi | ch. 47; WORK | speech; HIGH | 「焼肉くさいっすよ」 ("You reek of yakiniku") | casual polite form for a blunt remark on his person | with superiors present he says 僕 ("I") and polite forms (i0033 P6) | i0036 P3; HNL-D-0056 |
| HNL-X-0062 | HNL-P0006 | self | ch. 54; ORDINARY | speech alone or thought; HIGH | 「いいお店だったら応募してみようかな」 ("If it's a good shop, maybe I'll apply") | relaxed plan in plain form | the first sample of hers outside work | i0140 P2; HNL-E-0079 |

## V07 records

Witness for every bare locator: HNL-JP-V07-W01. Arguments are in the [V07 deep reading](readings/HNL_V07_DEEP_READING.md). The server, the streamer Pikapika Kong (ピカピカコング) and the other guests of ch. 55, the server of ch. 56, Chen (陳), Lin (林) and the server of ch. 57, the server and the absent recruit of ch. 58, the server of ch. 59, the woman at the stall and the drinkers of ch. 60, the man at the till of ch. 61, the chef and the guests of ch. 62 and the server of ch. 63 stay local to their chapters.

### V07 identity and forms of address

| Key | Name and forms of address | First locator | Basis; confidence |
|---|---|---|---|
| HNL-P0013, new | 阿久獅音 (Akushion), a ring name; no other name is given. Hiroshi calls him first 阿久獅音関, then 阿久獅音さん. He says 自分 ("I") and calls Hiroshi 野原さん | seen i0108 P1, named i0110 P2 | printed with ruby あくしおん: HIGH. Latin form PROJECT_TRANSLITERATION. How he knows Hiroshi's name is not shown (i0121 P4) |

Haruka introduces herself in her own captions, with ruby (i0123 P3). Kawaguchi is named with ruby in 58 (i0057 P4) and 63 (i0154 P3). The department head has his title in 59 (部長, i0074 P2); the superior of 63 has his face and his 「くれたまえ」 ("be so good as to", i0074 P1, i0139 P2, i0140 P1): INFERENCE MODERATE to HIGH. The light-haired colleague (HNL-P0012) stands silent in the group of 63 (i0139 P3, i0140 P2), so that her watch note does not fall due. The voice and hands at home in 59 are Misae's (i0074 P5): INFERENCE HIGH; in the later voices Shinnosuke is scolded by name (i0088 P5).

### V07 state

| Event | Subject | Horizon; event time | Proposition | Type; change cause | Trigger, stakes, constraints | Evidence and flags | Counterevidence or alternative | Claims; reading |
|---|---|---|---|---|---|---|---|---|
| HNL-E-0081 | HNL-P0001 | V07 end; ch. 57, 58 | Voices displeasure or a judgement that those present feel as criticism, once on request, once after a hint and an excuse. The silence of V06 is not shown to be a habit. Prior event HNL-E-0077 | limit of a candidate DISPOSITION; UNRESOLVED | a direct question from business partners; a broken agreement with a junior | OBSERVATION HIGH (i0052 P4, i0053 P3–P4, i0070 P1–P2); INFERENCE MODERATE as a limit | three judgements stay unspoken (i0043 P4, i0054 P4, i0058 P5) | HNL-C0021; [section 11](readings/HNL_V07_DEEP_READING.md#11-what-becomes-of-the-silence-of-v06) |
| HNL-E-0082 | HNL-P0001 | V07 end; ch. 59, 63 | Works late for days to keep a promised weekend and finishes in time; works on a plan for a week and misses the closing date | CIRCUMSTANCE; ROLE | a deadline moved by corrections; a prize; ordinary work | captions and speech HIGH (i0073 P3, i0075 P1–P4, i0088 P4–P5, i0154 P1–P5) | that the lunches helped or harmed is not said | HNL-Q0004; [section 9](readings/HNL_V07_DEEP_READING.md#9-home-and-the-working-day) |
| HNL-E-0083 | HNL-P0004 | V07 ch. 58; standing | Has a recruit under him who answers back; can no longer earn by overtime since the staff was increased | CIRCUMSTANCE; ROLE, RESOURCE | his instructions are not followed; money for his evenings | speech HIGH (i0057 P5–i0058 P5, i0069 P1) | the recruit is known through him alone | HNL-C0022; [section 6](readings/HNL_V07_DEEP_READING.md#6-kawaguchi-and-hiroshi) |
| HNL-E-0084 | HNL-P0006 | V07 ch. 62; since recently | Works part-time in an American roll-sushi restaurant; dreads Hiroshi there as before. Prior event HNL-E-0079 | CIRCUMSTANCE; CONTEXT | he walks in as a guest | captions HIGH (i0123 P3); thought HIGH (i0127 P6, i0131 P6, i0138 P4) | why she left her last job is not said | HNL-Q0016; [section 7](readings/HNL_V07_DEEP_READING.md#7-haruka-and-hiroshi-from-outside) |
| HNL-E-0085 | HNL-P0013 | V07 ch. 61; one noon | Three years in makushita, away from home, thinks of giving up; after the meal he means to go on, since he can eat again after a pause | CIRCUMSTANCE and DEVELOPMENT; KNOWLEDGE | promotion brings pay; a wrestler must eat much, and he is soon full | SELF_REPORT HIGH (i0110 P4–i0111 P6, i0121 P2–P3) | a resolve of one moment | HNL-C0022; [section 8](readings/HNL_V07_DEEP_READING.md#8-three-men-from-abroad) |

### V07 knowledge

| Event | Subject | Proposition | State | How acquired | Time; reader horizon | Layer and confidence | Locators; claims |
|---|---|---|---|---|---|---|---|
| HNL-K-0040 | HNL-P0004 | That Hiroshi holds an agreement broken, had wanted the first bite and takes the shells for a trick | UNAWARE of the particulars; KNOWS the general reproach | told that all he does is self-centred | ch. 58; the reader knows | INFERENCE HIGH from his answer about the bill | i0064 P2, i0067 P1, i0068 P3, i0070 P1–P3; HNL-C0015 |
| HNL-K-0041 | HNL-P0001 | That the chef speaks Japanese and needs no English | UNAWARE; acts as if English were needed | he is answered in Japanese each time and does not take it in | ch. 62; Haruka and the reader know | thought HIGH for the fear of not being understood (i0129 P4) and for the pride (i0137 P5); that he thinks English needed INFERENCE HIGH | i0129 P3–P6, i0137 P5–P6; HNL-C0022, HNL-Q0017 |
| HNL-K-0042 | HNL-P0006 | That Hiroshi's glances sought a compatriot and that he does not know her. Prior event HNL-K-0039 | BELIEVES that he is signalling to her | infers from his looks | ch. 62; the reader knows both thoughts | thought HIGH | i0128 P3–i0129 P2, i0131 P4–P6; HNL-C0022 |
| HNL-K-0043 | HNL-P0013 | That the meal was meant to cheer him, and that a discount was hoped for | UNKNOWN; told only that Hiroshi wants to learn about the food | the invitation | ch. 61; the reader knows | OBSERVATION HIGH that neither is said | i0113 P7, i0114 P1–P3, i0121 P4; HNL-C0022 |
| HNL-K-0044 | HNL-P0002 | That the promised weekend was in doubt | UNKNOWN; told that all is well | his assurance | ch. 59; the reader knows | OBSERVATION HIGH; the order of the scenes on i0074 is open | i0074 P3, P5, i0088 P5; HNL-C0005, HNL-C0015 |

### V07 directed relationships

One row for each direction of a recurring pair, with the prior edge in the first cell.

| Event | From → to | Horizon; setting | Expressed position and shown conduct | Recipient response | Inferred state; confidence | Asymmetry | Counterevidence or alternative | Locators; claims |
|---|---|---|---|---|---|---|---|---|
| HNL-D-0063; prior HNL-D-0055 | HNL-P0001 → HNL-P0004 | ch. 58, 63; MEAL, WORK | Listens, advises, hints, excuses him in thought, then scolds aloud. In 63 he tells him gladly about his plan | takes the advice for the recruit; is struck; jokes about the bill | care with irritation under it; HIGH | seniority | he gives the verdict and not its particulars | i0057 P5, i0059 P2, i0065 P1–P6, i0067 P3, i0069 P2–i0070 P3, i0154 P4; HNL-C0004, HNL-C0021, HNL-C0022 |
| HNL-D-0064; prior HNL-D-0056 | HNL-P0004 → HNL-P0001 | ch. 58, 63; MEAL, WORK | Brings him his trouble, proposes sharing, eats from his pan before the agreed time, offers to split the bill as if he had been promised a treat. In 63 he asks and tells him that the competition has closed | patience, then reproof; dismay | trust and an easy appetite; HIGH | junior; in 63 he is the one who knows | the leftovers may be a trick or an oversight (i0068 P1–P3) | i0061 P3–P5, i0064 P1–P4, i0070 P2–P3, i0154 P3–P5; HNL-C0022 |
| HNL-D-0065; prior HNL-D-0057 | HNL-P0001 → HNL-P0006 | ch. 62; MEAL, guest and server | Glances at her three times with relief, takes her for a student of English, says goodbye in English | hides annoyance and fear | friendly towards a stranger; HIGH | does not know that she knows him | none | i0128 P3–i0129 P1, i0131 P6, i0136 P6, i0138 P3–P4; HNL-C0022 |
| HNL-D-0066; prior HNL-D-0058 | HNL-P0006 → HNL-P0001 | ch. 62; MEAL, guest and server | Knows him at the door, stammers, serves him, is annoyed by his glances, sees his mistake about the chef and tells nobody | none; he notices nothing | dread and irritation, without an event of an earlier meeting; HIGH | she knows him, he does not know her | a waitress's discretion explains her silence as well | i0127 P6–P7, i0129 P2, i0131 P4–P6, i0137 P6, i0138 P4; HNL-Q0016 |
| HNL-D-0067; prior HNL-D-0051 | HNL-P0001 → HNL-P0002 | ch. 56, 59, 63; DOMESTIC, thought | Assures her that the weekend is safe and works late for it; remembers a diet that did not last; hopes that a prize would raise him in her eyes | asks again; a warning | attachment and a wish for her esteem; HIGH for the first, MODERATE for the second | he keeps the doubt to himself | – | i0024 P6, i0074 P3–P5, i0088 P5, i0140 P4; HNL-C0005, HNL-C0010 |
| HNL-D-0068; prior HNL-D-0052 | HNL-P0002 → HNL-P0001 | ch. 59; DOMESTIC | Takes his jacket, asks whether the weekend is safe, warns him not to cancel at the last moment | an assurance | care and reliance; HIGH | is not told that the date is in doubt | no page shows her low opinion of him that he supposes in 63 | i0074 P5; HNL-C0005, HNL-K-0044 |
| HNL-D-0069; prior HNL-D-0061 | HNL-P0001 → HNL-P0005 | ch. 59, 63; WORK | Accepts a deadline and later corrections at once; doubt and dismay stay thought | none | deference; HIGH | superior | the identity in 63 is MODERATE to HIGH | i0074 P1–P3, i0075 P4–P6, i0140 P1–P2; HNL-C0015 |
| HNL-D-0070; prior HNL-D-0062 | HNL-P0005 → HNL-P0001 | ch. 59, 63; WORK | Sets the deadline, passes on corrections as a request, without a word about the load; in 63 invites the whole staff | assent | reliance on his work; MODERATE | superior | he may not know of the other tasks | i0074 P1, i0075 P4, i0139 P2–i0140 P1; HNL-Q0004 |
| HNL-D-0071; new | HNL-P0001 → HNL-P0013 | ch. 61; OTHER, MEAL | Admires him, asks about his home, invites him twice, shares a plate, pays for a second order | correction, instruction, thanks | goodwill beside a small calculation; HIGH | guest and expert; Hiroshi pays | the bill dismays him (i0122 P3–P5) | i0109 P6–i0110 P5, i0113 P5–i0115 P3, i0121 P4; HNL-C0022 |
| HNL-D-0072; new | HNL-P0013 → HNL-P0001 | ch. 61; OTHER, MEAL | Catches his papers, corrects him, tells him his troubles, teaches him the dishes, credits him with his new courage | attention, praise, a treat | trust and gratitude; HIGH | a guest who knows the food | politeness towards a host | i0109 P5, i0110 P3–i0111 P6, i0114 P4–P5, i0121 P2–P4; HNL-C0010 |

### V07 ordinary and expression samples

| Sample | Subject | Audience | Horizon; situation | Layer; attribution | Japanese form and gloss | Register or pragmatic feature | Baseline or exception | Locators; claims |
|---|---|---|---|---|---|---|---|---|
| HNL-X-0063 | HNL-P0001 | Kawaguchi | ch. 58; MEAL | speech; HIGH | 「仕事の愚痴も料理の食べ方も全部独りよがり!!」 ("The way you grumble about work, the way you eat, all of it is self-centred!!") | blunt verdict in plain form | names the fault and not the broken agreement | i0070 P1; HNL-C0021 |
| HNL-X-0064 | HNL-P0001 | Chen and Lin | ch. 57; MEAL | speech; HIGH | 「色んなバリエーションのルーロー飯があった方がいいと私は思います」 ("I think it is better that there are all sorts of variations of rūrōhan") | polite form, 私 ("I"), opinion marked as his own | asked for; near a norm without being one | i0052 P4; HNL-C0004, HNL-C0021 |
| HNL-X-0065 | HNL-P0001 | the chef | ch. 62; MEAL | speech; HIGH | 「ソー カリッカリ デリシャス!!」 ("So *karikkari* delicious!!") | English in katakana with a Japanese sound word | to staff he is otherwise brief and polite in Japanese | i0137 P3; HNL-C0022 |
| HNL-X-0066 | HNL-P0006 | the reader | ch. 62; WORK | first-person caption; HIGH | 「あたしの名前は遥といいます」 ("My name is Haruka") | polite self-introduction with あたし | the first time that she presents herself | i0123 P3; HNL-E-0084 |
| HNL-X-0067 | HNL-P0006 | self | ch. 62; WORK | thought; HIGH | 「何で親方が日本語しか喋ってないのに気付かないのよ〜」 ("Why doesn't he notice that the chef speaks nothing but Japanese?") | plain form with a drawn-out complaint | the fact that would end the mistake, told to nobody | i0137 P6; HNL-C0022 |
| HNL-X-0068 | HNL-P0013 | Hiroshi | ch. 61; ORDINARY | speech; HIGH | 「自分はまだ幕下なので名前の後に「関」は付かないんです」 ("I'm still in makushita, so 'zeki' isn't added to my name") | 自分 ("I") with polite form, an explanation in place of a refusal | corrects a stranger's praise at once | i0110 P3; HNL-C0022 |
| HNL-X-0069 | HNL-P0002 | Hiroshi | ch. 59; DOMESTIC | speech, unseen; INFERENCE HIGH | 「ドタキャンとかやめてよね」 ("No cancelling at the last minute, all right?") | casual request with よね, half a warning | direct, like her questions in 6 and 29 | i0074 P5; HNL-C0005 |
| HNL-X-0070 | HNL-P0005 | Hiroshi | ch. 59; WORK | speech; HIGH | 「先方から修正が入ったので反映させてくれるか?」 ("Corrections have come in from the other party; will you work them in?") | an order in the form of a question | for the deadline he had used 「くれたまえ」 ("be so good as to", i0074 P1) | i0075 P4; HNL-D-0070 |

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the checkpoint manifest unless the absence itself matters. At checkpoints, check ordinary, work, meal and domestic contexts, interlocutor variety across hierarchy, source layers including monologue against conduct, contradictory cases, and whether any record rests on parent-work memory rather than the pages.

| Event | Date | Old → new | Unit scope | Evidence routes | Remaining gap | Role |
|---|---|---|---|---|---|---|
| HNL-PH-010 | 2026-12-28 | Opened at the semantic checkpoint after V05. Schemas and state in force entered from the checkpoint; no record of V06 | V06 to V10, none entered | semantic checkpoint after V05 | the gaps named in the qualification records | semantic checkpoint |
| HNL-PH-011 | 2026-12-28 | V06 entered: people 11 → 12, state events 76 → 80, knowledge 34 → 39, directed edges 54 → 62, samples 57 → 62; three qualification records appended. No earlier row changed | V06, ch. 46–54 | [V06 checkpoint](checkpoints/HNL_V06_CHECKPOINT.md) | names and rank of HNL-P0012; what Hiroshi sees at V06 i0154 | principal, closing session |
| HNL-PH-012 | 2026-12-29 | V07 entered: people 12 → 13, state events 80 → 85, knowledge 39 → 44, directed edges 62 → 72, samples 62 → 70; three qualification records and two entries of the watch list appended. No earlier row changed | V07, ch. 55–63 | [V07 checkpoint](checkpoints/HNL_V07_CHECKPOINT.md) | whether Akushion returns; whether the superior of 63 is the department head | principal, closing session |
