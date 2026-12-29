---
title: "Style of Hiroshi Nohara's Lunch — people, relationships and expression, V11 to V15"
series: hiroshi-noharas-lunch
artifact_id: HNL_PERSON_RELATIONSHIP_LEDGER_V11_V15
artifact_type: character_relationship_ledger
generation: HNL-G1
version: "1.0"
status: canonical
authority_scope: "Person, state, knowledge, directed-edge, expression and qualification records for V11 to V15, with the schemas and the state in force at the end of V10; no reconstruction finding"
source_boundary: "HNL-JP-V11-W01 through HNL-JP-V15-W01; admission state is owned by the entrypoint"
canonical_home: series/hiroshi-noharas-lunch/HNL_PERSON_RELATIONSHIP_LEDGER_V11_V15.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression, V11 to V15

Rows for V01 to V05 and for V06 to V10 are in [the first ledger](HNL_PERSON_RELATIONSHIP_LEDGER.md) and [the second](HNL_PERSON_RELATIONSHIP_LEDGER_V06_V10.md). This file begins with the schemas and the state in force after the [semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md). The tables headed "at the end of V10" are not edited after opening. A correction to an earlier row is entered here under that row's ID. Chapter numbers run through (82–90 V10, 91–99 V11, 100–108 V12, 109–117 V13, 118–126 V14, 127–135 V15). The block of V15 stands last. After the commit that closes V14 nothing above it changes except the front matter, and every row, count, correction, history row and addition of V15 is entered below its heading.

| Control | Present state |
|---|---|
| Volumes entered | 0 of 5 |
| Established people / state / knowledge events | 14 / 106 / 69 |
| Directed edges / Japanese or ordinary samples | 111 / 100 |
| Qualification | 3 QUALIFIED_PENDING, 11 DEFERRED_EVIDENCE, reassessed at V10; next after V15 or at a trigger named in a record |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Comic rendering, a monologue's self-description, a running gag, or anything remembered from クレヨンしんちゃん or an adaptation cannot substitute for person-level evidence. A person known from the parent work is recorded only from the supplied pages, with names, relations and circumstances as those pages establish them.

## Typed schemas

The schemas are those of the earlier ledger, in the form amended by the [first-volume review](audits/HNL_V01_ARCHITECTURE_REVIEW.md). Each volume's rows form a block headed `## VNN records`, with the witness stated once, and a reference to another volume carries its number, as in `V01 i0012 P3`.

**Identity:** `subject_key | source_name | preferred_name | nicknames/aliases/forms_of_address/disclosure_points | reading_locator | latin_form_basis | first_paratext_locator | first_narrative_locator | confidence`. The reading locator cites the ruby or other source of the kana reading. The basis of the Latin form is PRINTED, OFFICIAL or PROJECT_TRANSLITERATION; the V02 transaction supplies both fields for HNL-P0001 to HNL-P0007. The title names 野原ひろし; that is paratext, and the identity record still needs a narrative locator. Immutable HNL-P0001-style project keys are assigned only after inspection; they are not global discovery IDs.

**State:** `event_id | subject | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | type | trigger/stakes/constraints (time, money, company, work) | evidence_layer/confidence | comic_presentation_flag | monologue_only_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. Type: DISPOSITION, PREFERENCE_OR_HABIT (a stated usual choice, restraint, liking or aversion, with the person who reports it), CIRCUMSTANCE (work, household, origin, means), DEVELOPMENT or TEMPORARY. A mood or need that belongs to one meal stays in the meal row. A disposition receives a new row only when a volume changes its scope, confidence or main exception. The V02 transaction adds the habits, preferences and occupation that V01 states and no row yet holds. The comic-presentation flag marks states shown only through exaggerated rendering; the monologue-only flag marks states asserted only in the subject's own monologue.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/UNKNOWN | how_acquired | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. A row is needed only where a belief outlives its chapter, is never corrected or keeps two people apart; an error corrected within the chapter is entered in the chapter comparison.

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | setting (WORK/MEAL/DOMESTIC/OTHER) | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | knowledge/power/seniority_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. From V02 a pair that recurs has one row per direction and volume, with that volume's instances inside it and `prior_edge` naming the previous row in the same direction; a separate row is used only when the relationship changes within the volume. A one-chapter encounter with staff or a stranger stays local unless it recurs or changes something.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/WORK/MEAL/DOMESTIC/MIXED) | opportunity | behavior/inaction | layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature | baseline/exception | claims/reading/locators`. Layers follow the [method](HNL_ANALYTICAL_METHOD.md#monologue-japanese-register-and-page-form), including WRITTEN_MESSAGE and SPEECH_ALONE. Missing opportunity is GAP. Private thought and monologue are not spoken register.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists. The second assessment was made at the semantic checkpoint after V10; the next is made after V15 or at a trigger named in a record. In a volume a record is appended only when an outcome changes or a named trigger is met.

## People in force at the end of V10

Carried forward from the [semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#42-people-in-force-at-the-end-of-v10); no key is new. "As after V05" refers to the [people in force at the end of V05](HNL_PERSON_RELATIONSHIP_LEDGER_V06_V10.md#people-in-force-at-the-end-of-v05). The identity records are in the earlier ledgers.

| Key | Person | Established through V10 | Not established | Outcome |
|---|---|---|---|---|
| HNL-P0001 | 野原ひろし (Hiroshi Nohara) | Thirty-five, 係長 ("subsection chief"), salesman in Sales Section 2 of 双葉商事 (Futaba Trading, V09 i0089 P2); from Akita, lives in かすかべ (Kasukabe); wife, two children, a dog シロ (Shiro); a lunch budget. Thinks in enlarged language, changes his conduct sooner than he explains the change, recovers quickly, finishes what he is served where finishing is hard. Results at work of both kinds: a presentation that succeeds (67), a report praised (82), a deal lost for which he takes the blame (78), an order carried out that he had argued against (85) | Amount of the budget, home town, parents and friends; why approval and mistakes stay unsaid; conduct when home or post is really at risk, beyond the threat of V08 i0102 | QUALIFIED_PENDING |
| HNL-P0002 | みさえ (Misae) | His wife; voice, messages, hands and feet, in fifteen chapters. Reconciles first after a quarrel, yields to a child, warns him not to cancel (59), corrects the label of a present (64), breaks off her own trouble to scold two children (66), believes a false reason (66), lists a disorder item by item (80), praises a dish and doubts its name (86) | Face, past, conduct outside the family, whether she suspects what she is not told | DEFERRED_EVIDENCE |
| HNL-P0003 | しんのすけ (Shinnosuke) | Their son, at kindergarten (V09 i0124 P4). Fond of hamburger, teases, notices his father's mood, scribbles with his sister (66), mad about ninja of late by his father's report (88) | Face, age, a scene of his own | DEFERRED_EVIDENCE |
| HNL-P0004 | 川口 (Kawaguchi) | Junior colleague in twenty-nine chapters. Holds to his own taste, likes new and talked-about places, speaks his relish aloud. Blunt about small things and silent about large ones. Has a recruit under him who answers back (58), angers a client in Nagoya twice (72, 78), begs strangers for a post and stays (84), wins two large contracts (13, 90), falls in love with a smile (90). Printed thoughts since V08 i0092 P3 | Given name, age, home; what he said in Nagoya; how seriously he meant to leave | QUALIFIED_PENDING |
| HNL-P0005 | the department head | Acts or speaks in eleven chapters. Asks with an apology, likes to show and to instruct, turns a lunch or a hobby into work, takes Hiroshi to a restaurant that he visits regularly (70), judges a report well done (82). The shouting voice of 4 is his by MODERATE inference only | Name, an aim, any thought, a decision against somebody, what he does when he learns that he was wrong | DEFERRED_EVIDENCE |
| HNL-P0006 | 遥 (Haruka) | Meets Hiroshi in ten chapters (5, 15, 26, 35, 42, 54, 62, 71, 81, 90), nine times at work and once as a guest. Observes exactly and concludes wrongly, dreads him, works on in spite of it on changing grounds, tells nobody. Has a friend, prompts a manager for a guest's sake (71), offers a game and a voucher (81), runs a truck alone after a week (90) | Surname, age, home, studies; why she changes jobs; why no better opinion of him outlives a chapter | QUALIFIED_PENDING |
| HNL-P0007 | the waitress of the school-days coffee shop | One memory of Hiroshi's in 6 | Name; anything outside that memory | DEFERRED_EVIDENCE |
| HNL-P0008 | ひまわり (Himawari) | The second child, a girl; an infant sound in five chapters (18, 36, 45, 66, 80); scribbles with her brother (66), goes out with her mother (80) | Everything else | DEFERRED_EVIDENCE |
| HNL-P0009 | ユウタロウ (Yūtarō), the owner of the coffee shop | Elderly, a trembling hand that is steady at the stove; 6, 18 and 86. Newly married to Sofia from Greece, with an open kitchen and a dish learned from her | Whether he knows his guest; a feeling or reason of his own | DEFERRED_EVIDENCE |
| HNL-P0010 | 高桐 (Takagiri) | As after V05; one chapter, 21 | As after V05 | DEFERRED_EVIDENCE |
| HNL-P0011 | 若井 (Wakai) | As after V05; one chapter, 36 | As after V05 | DEFERRED_EVIDENCE |
| HNL-P0012 | 草加 (Kusaka) | Younger colleague, light hair with thin plaits; speech or act in 47, 48, 63 (shared), 69, 73, 76, 79 and 80. Willing, candid, warm towards Kawaguchi; an uncle in Niigata | Rank, aims, conduct without Hiroshi, what she made of 69 | DEFERRED_EVIDENCE |
| HNL-P0013 | 阿久獅音 (Akushion) | Mongolian wrestler; one chapter, 61: helpful, exact about his rank, frank about failure and homesickness, a teacher at table | Conduct towards anybody else; whether he goes on | DEFERRED_EVIDENCE |
| HNL-P0014 | the former owner of the Okinawa soba shop | 43 and 65: remembers an order over years, explains his craft, trains his son | Name, any thought, conduct towards anybody else | DEFERRED_EVIDENCE |

## Directed bonds in force at the end of V10

Carried forward from the [semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#5-directed-bonds). Each direction is stated separately. The last column names what the first person is not shown to know.

| Direction | State through V10 | Latest record | Confidence | What the first person is not shown to know |
|---|---|---|---|---|
| Hiroshi → Kawaguchi | Care, mostly as food, money and orders. Pays, teaches, tells him his lunches (73, 76, 79), takes his blame (78). Reproof is spoken (58, 78, 84); meant approval in 32, 72 and 78 and as encouragement on the evening of 90, otherwise in thought (20, 37, 45, 84, 90) | HNL-D-0097 | HIGH | That Kawaguchi doubted his promise (V08 i0092 P3); why he bought five sandwiches; how seriously he meant to leave; what he said in Nagoya |
| Kawaguchi → Hiroshi | Trust that now presumes. Leads to the table more often than before, says small unwelcome things freely, keeps back doubt, plan and infatuation | HNL-D-0098 | HIGH | That lunch was twice meant to calm him; that his mood was thought to have been driven too high by Hiroshi; that he was forgiven and admired in 84 and 90 |
| Hiroshi → Haruka | Courtesy to a stranger at ten meetings; openness about what he felt in 81. No sign that he knows her | HNL-D-0099 | HIGH | That she is one woman; her fear; that she cheered him on purpose in 71 |
| Haruka → Hiroshi | Recognition and dread at every meeting; from V08 the belief that he traces her, in V10 with a theory of the means. Pity (71) and fondness (81) last one lunch each | HNL-D-0100 | HIGH | Every true cause of his coming |
| Kawaguchi → Haruka | Infatuation at sight, in 90 only | HNL-D-0101 | HIGH | Her name; that the smile was made for the sales; that she dreads his superior |
| Haruka → Kawaguchi | A customer, then an instrument of the other man, in 90 only | HNL-D-0102 | HIGH | That he came back for her smile |
| Hiroshi → Misae | Attachment that shares pleasures and hides small gains and damage. Works late to keep a promise (59), hides a card and gives a false reason (66), leaves her the disorder (80), cooks for her (86) | HNL-D-0103 | HIGH | – |
| Misae → Hiroshi | Warmth, reliance, exact objection | HNL-D-0104 | HIGH | The doubt of 59, the card of 66, the leeks of 80 until she finds them, the forgotten sauce of 86 |
| Hiroshi → Shinnosuke | Fond in absence, stern in presence | HNL-D-0109 | MODERATE | – |
| Shinnosuke → Hiroshi | Teasing and ease | HNL-D-0111 | MODERATE | – |
| Misae → the children; the children → Misae | Care that yields and corrects; insistence and whoops | HNL-D-0110; HNL-D-0054 | MODERATE; LOW to MODERATE | – |
| Hiroshi → the department head | Assent aloud; doubt, dismay or grievance in thought (V07 i0074 P3, V09 i0070 P5, V10 i0126 P7) | HNL-D-0105 | HIGH | – |
| The department head → Hiroshi | Reliance and goodwill, credit on incomplete grounds (33, 82) | HNL-D-0106 | HIGH for the words | The takoyaki, the doubts of 59, the librarian, the fear of 89 |
| Hiroshi → Kusaka | Goodwill towards half of an audience; one act of protection, turned to flattery in the next panel (69) | HNL-D-0087 | MODERATE | What she made of 69 |
| Kusaka → Hiroshi | Polite and candid | HNL-D-0088 | HIGH | That he kept back his wishes at the grill (47) |
| Kawaguchi → Kusaka; Kusaka → Kawaguchi | Companionship without him, in 76 | HNL-D-0089; HNL-D-0090 | HIGH for the tone, no more | – |
| Hiroshi → Yūtarō | Old concern, then surprise and pleasure | HNL-D-0107 | HIGH | Whether he is known |
| Yūtarō → Hiroshi | A host's courtesy | HNL-D-0108 | HIGH for the words | That he was thought deaf or forgetful |
| Hiroshi → Akushion; Akushion → Hiroshi | Goodwill beside a small calculation; trust and gratitude (61) | HNL-D-0071; HNL-D-0072 | HIGH | What the meal was for, on Akushion's side |
| Hiroshi → the former soba owner; he → Hiroshi | Attachment voiced in part; goodwill towards an old guest (43, 65) | HNL-D-0081; HNL-D-0082 | HIGH | That Hiroshi had not understood him in 65, on the owner's side |
| Hiroshi → Wakai; Wakai → Hiroshi | Rivalry, then remorse and goodwill; respect and liking (36) | HNL-D-0039; HNL-D-0040 | HIGH | The rivalry, on Wakai's side |
| Hiroshi → Takagiri; Takagiri → Hiroshi | Condescension, then liking; courtesy and goodwill (21) | HNL-D-0031; HNL-D-0032 | HIGH; MODERATE | That Hiroshi read the post, on Takagiri's side |

**Kawaguchi and Hiroshi.** Two sentences of the V05 checkpoint no longer hold as stated. That Hiroshi ends by preferring what Kawaguchi chose or did was true of all five shared lunches of V01 to V05. It now reads: "In most of the lunches they share, Hiroshi comes round to something that Kawaguchi chose or did (7, 13, 20, 32, 45, 72, 78; from the start 69 and 90; not 58 and 84)." That their company takes place mostly on Hiroshi's terms has changed. No invitation of Kawaguchi's is declined in V06 to V10, and he sets the occasion, the place or the dish in 49 (an evening), 58, 69, 78 and 90. OBSERVATION HIGH as a list, INFERENCE MODERATE as a change of the bond, since in 58, 72 and 78 Hiroshi gives way because something is wrong with the younger man, and in 90 because he is held to his word.

## Qualification

The fourteen records are carried forward from the [semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#43-qualification); the prior records are in the earlier ledgers. New records of V11 to V14 are appended to the table, those of V15 stand in its block. A term is set only for people who keep appearing; for the others a return with speech is the trigger.

| subject_key | assessment_boundary | Outcome | Source-grounded rationale | Largest gaps | Next review trigger | Monograph path | Self-containment ref | Fidelity ref | Prior record |
|---|---|---|---|---|---|---|---|---|---|
| HNL-P0001 Hiroshi Nohara, fifth record | V01–V10, ch. 1–90 | QUALIFIED_PENDING | The V10 term is reached. Conduct before juniors, superiors, clients, staff, strangers, wife and children is documented in ninety chapters, and later volumes went on correcting the picture: he takes a junior's blame (V09 i0102 P4), volunteers a principle to a business partner and apologises for it (V10 i0069 P1–P4), keeps a promise that shames him (V10 i0154 P4) and leaves his approval unspoken (V10 i0045 P4, i0054 P3, i0141 P5). These exclude the boastful eater as well as the kindly superior | Why approval and mistakes stay unspoken; parents and friends; a long talk with Misae; conduct when home or post is really at risk | Closing synthesis after V15; or a volume in which he explains his silence, or a lasting change of work or home | NONE | NONE | NONE | fourth record |
| HNL-P0002 Misae, second record | V01–V10, ch. 1–90 | DEFERRED_EVIDENCE | The V10 term is reached, and none of the four triggers of the first record is met. Fifteen chapters show convergent evidence, and the manner varies more than it did: warning, delight, correction, trust, itemised reproach, doubt after praise (V07 i0074 P5; V08 i0020 P5–P6, i0041 P1–P2, i0054 P4; V09 i0138 P4–P6; V10 i0088 P2–P3). Almost everything is still one to three lines at the edge of a chapter. What would exclude the sketch of a warm, exact and scolding wife is a stable difference between how she judges things and how she judges him. V08 i0054 P4 shows it, V07 i0074 P5 points the other way. Missing face, missing thought and a small part are no reasons for the outcome | Conduct towards anybody outside the family; an aim or decision of her own beyond the household; whether she suspects what she is not told | One further page on which she takes, or refuses to take, his word about himself; a scene of more than a page that she carries; a meeting with somebody from his work; in any case V15, where the question is closed for or against her | NONE | NONE | NONE | first record |
| HNL-P0003 Shinnosuke, second record | V01–V10, ch. 1–90 | DEFERRED_EVIDENCE | A greeting, two scoldings by name and two reports are added (V09 i0138 P2; V07 i0088 P5; V08 i0041 P1; V09 i0124 P4, V10 i0108 P3). The first record stands | As in the first record | A chapter in which he is present and speaks through several panels | NONE | NONE | NONE | first record |
| HNL-P0004 Kawaguchi, fourth record | V01–V10, ch. 1–90 | QUALIFIED_PENDING | Three triggers are met: printed thoughts, a scene without Hiroshi (V10 i0153 P2–i0154 P2) and a result of his work (V10 i0141 P5). He is seen before his superior, by report before a recruit, before Kusaka, a host, strangers in high posts and a woman who pleases him. Constraints: blunt about small things and silent about large ones (V10 i0042 P4 against i0052 P5; V08 i0092 P3; V10 i0152 P6–i0153 P2); indifferent to an appeal from Hiroshi and carried away by the same appeal from successful men (V10 i0043 P3–P4, i0045 P2); failures with clients (V01 i0102 P3, V08 i0154 P4–P5, V09 i0103 P4) beside two large contracts (V02 i0055 P2–P3, V10 i0141 P5) | Given name, age, home; what he did in Nagoya; how seriously he meant to leave; whether he has learned from the apology that he was told to watch | Closing synthesis after V15; or his leaving the firm, a second meeting with Haruka, or an open talk about 84 | NONE | NONE | NONE | third record |
| HNL-P0005 the department head, third record | V01–V10, ch. 1–90 | DEFERRED_EVIDENCE | The trigger "he judges Hiroshi's work" is met (V10 i0020 P2; V09 i0137 P6–P7). Eleven chapters show him at the telephone, at a tasting, as host, as teller and on a screen; all of it fits a benevolent superior in general. That his credit rests on incomplete knowledge (33, 82) is a fact about what he is told and not about him | Name; an aim; a decision against somebody; any thought; conduct when he learns that he was wrong | He learns the truth about the takoyaki or the librarian; he decides against Hiroshi or Kawaguchi; at the latest V15 | NONE | NONE | NONE | second record |
| HNL-P0006 Haruka, fifth record | V01–V10, ch. 1–90 | QUALIFIED_PENDING | The triggers "a new job" and "a scene without him" are met. The first record limited her to one situation repeated; this no longer holds. She is seen with a friend (V06 ch. 54), with a manager whom she keeps from a mistake (V08 i0135 P6), before another man (V10 i0153 P3–i0154 P1) and alone in charge (V10 i0144 P1–P2). Constraints: pity and dread in one lunch (V08 i0126 P2, i0138 P5), fondness and dread in another (V09 i0148 P7, i0154 P4), exact observation with a wrong conclusion, duty held against fear on three successive grounds (V05 i0093 P2, V08 i0126 P5, V10 i0145 P3) | Surname, age, home, studies; why she changes jobs; why no better opinion of him outlives a chapter; what she would say to him | Closing synthesis after V15; or his recognising her, a talk about him, or a second meeting with Kawaguchi | NONE | NONE | NONE | fourth record |
| HNL-P0007 the waitress of the school-days coffee shop, second record | V01–V10, ch. 1–90 | DEFERRED_EVIDENCE | Does not appear in V06 to V10. The first record stands in full | As in the first record | A return with speech or act; no term is set | NONE | NONE | NONE | first record |
| HNL-P0008 Himawari, second record | V01–V10, ch. 1–90 | DEFERRED_EVIDENCE | Two further infant sounds, one of them after a scolding by name (V08 i0041 P1–P2; V09 i0138 P2) | As in the first record | An act or preference of her own | NONE | NONE | NONE | first record |
| HNL-P0009 Yūtarō, second record | V01–V10, ch. 1–90 | DEFERRED_EVIDENCE | The trigger "a third visit in which he says more than an order requires" is met. Marriage, kitchen and dish are a DEVELOPMENT, and a hand that trembles with the glass is steady at the stove (V10 i0075 P1, i0079 P1). But his wife speaks for him, his lines correct an order or finish her sentence (V10 i0075 P6, i0078 P3), and the change happened between the chapters | Whether he knows his guest; a feeling or reason of his own | A fourth visit in which he speaks for himself | NONE | NONE | NONE | first record |
| HNL-P0010 Takagiri, second record | V01–V10, ch. 1–90 | DEFERRED_EVIDENCE | Does not appear in V06 to V10. The first record stands in full | As in the first record | A return with speech or act; no term is set | NONE | NONE | NONE | first record |
| HNL-P0011 Wakai, second record | V01–V10, ch. 1–90 | DEFERRED_EVIDENCE | Does not appear in V06 to V10. The first record stands in full | As in the first record | A return with speech or act; no term is set | NONE | NONE | NONE | first record |
| HNL-P0012 Kusaka, fourth record | V01–V10, ch. 1–90 | DEFERRED_EVIDENCE | The V10 term is reached without a new page. What is shown converges: willing, candid, warm towards Kawaguchi (47, 48, 73, 76, 79, 80). In 69, the one scene in which she could have wanted something, the wish is Hiroshi's guess (V08 i0099 P3–P4, i0101 P4). Nothing excludes the sketch of a friendly younger colleague | Rank, aims, conduct without Hiroshi, what she made of 69 | A decision or refusal of her own, or a scene without Hiroshi; at the latest V15 | NONE | NONE | NONE | third record |
| HNL-P0013 Akushion, second record | V01–V10, ch. 1–90 | DEFERRED_EVIDENCE | The V10 term is reached; he does not return. His chapter differentiates him more than most single ones, but it is one noon, one listener and mostly his own report | As in the first record | A second chapter with speech, or news of his career; no term is set | NONE | NONE | NONE | first record |
| HNL-P0014 the former soba owner, second record | V01–V10, ch. 1–90 | DEFERRED_EVIDENCE | The V10 term is reached; he does not return. A host towards one guest in both chapters | As in the first record | A third chapter with speech, or the soup passing to the son; no term is set | NONE | NONE | NONE | first record |

### Watch list

These people have no key. A second chapter in which one of them speaks or acts brings a key and a record; the row then says so.

| Person | Why watched | Rank |
|---|---|---|
| Kebab vendor, V03 ch. 22 | Quiz, lesson, pride in his work and a frank word about his children and his custom (V03 i0063–i0069). Partly salesmanship | low |
| The remembered senior, V04 ch. 35 | One generous act with a tactful pretext (V04 i0129 P5–i0130 P6); known only through Hiroshi's memory | low |
| The woman of general affairs, V04 ch. 28 | A purpose of her own and a clear refusal (V04 i0018 P6–i0020); one scene. Not Kusaka: wavy hair to the shoulders, a fringe over the eyes, no plaits; the same vest and ribbon, which are office dress. INFERENCE HIGH | low |
| The man with curled hair and glasses | Beside Kawaguchi and the light-haired woman, now HNL-P0012, at V04 i0140 P4 and V05 i0126 P3; no line is attributed to him in the records. The customer of V10 i0142 P5 is another man | recurrence only |
| Chen (陳) and Lin (林), V07 ch. 57 | Two business partners who quarrel as a form of company, ask Hiroshi for a verdict, are ashamed and invite him to Taiwan (V07 i0042–i0054) | next, if the business or the journey returns |
| The chef of the roll-sushi restaurant, V07 ch. 62 | Employs Haruka; answers Hiroshi's English in Japanese and pauses twice before he does (V07 i0129 P6, V07 i0137 P4) | low, unless Haruka's job continues |
| Akasaka (赤坂), V08 ch. 68 | A client who becomes the host, tells more of himself with each step and entrusts a decision about his life to a man who has not followed him (V08 i0077 P4, i0086 P3, i0087–i0088). A business with him is open. Remembered in V10 with a printed note (V10 i0090 P4), without news of it | next, with Chen and Lin |
| Miyako (京ミヤコ), V08 ch. 70 | Keeps her Kyoto speech in anger, defends an absent wife, talks slang on the telephone (V08 i0121 P2, i0122 P4) | next, if Hiroshi or the department head returns there |
| Maruuchi (丸内), V08 ch. 69 | A superior who takes credit and threatens, and who sees through flattery (V08 i0091 P2, i0102 P4–P7). He is moved to Niigata | low |
| The shopkeeper of the shirasu restaurant, V08 ch. 67 | Answers a muttered preference with a lesson about his work, which Hiroshi uses the same day (V08 i0064–i0068) | low |
| Shinagawa (品川), V09 ch. 74 | Tests people over food, asks and warns before he offers, trusts on the ground of a pretended taste (V09 i0023 P2, i0024 P4, i0033 P1, i0036 P2). The negotiation goes on | next |
| Ginga Tetsurō (銀河鉄郎) and Ichiaku Sunako (一握砂子), V09 ch. 75 | Know the bad news beforehand, say so only when it has been spoken, and bring four plans, of which one is adopted (V09 i0054 P1–P5) | next, if the plan is carried out |
| The manager of the food truck, V09 ch. 77 | Absorbed in his work and forgetful of the customer; asks for a verdict and does not hear it; later sells something else (V09 i0078 P6, i0087 P2–P5, i0088 P5) | low |
| The keeper of the stall, V09 ch. 79 | Tells a guest of his marriage and his lover with a mild smile (V09 i0119 P2–P4, i0121 P5). The stall is not found again | low |
| Sakurai Sakiko (桜井咲子), V10 ch. 85 | Loses a customer, feeds the man who brings the news, listens to him, makes a new product and thanks him (V10 i0056 P2–P4, i0059 P4, i0070 P1–P3) | next, if the dealings are resumed |
| The chairman of the shopkeepers' association and the cook, V10 ch. 89 | A courteous man with a frightening look, and a friend who can say so to his face; the event of the shopping street is still to come (V10 i0131 P2, i0138 P1–P5) | next, if the event takes place |
| Sofia (ソフィア), V10 ch. 86 | Teaches her husband a dish and speaks for both; an open, exact teacher (V10 i0076 P1–i0082 P4) | next, if the coffee shop returns |
| The man inside the mascot, V10 ch. 87 | Wishes to make his home region known, despairs and finds a way of his own (V10 i0101 P3–i0104 P6) | low |
| The five brothers of the ninja house, V10 ch. 88 | Five men alike in face and different in inclination (V10 i0122 P2–P3) | low |
| Indo Kabureo (印土株伶男), V10 ch. 84 | Gave up a post for a dish and tells it to every guest who will listen (V10 i0046 P5–i0048 P5) | low |
| The hostess of the mountain eatery, V10 ch. 83 | Instructs, feeds and helps a guest who fears her (V10 i0034 P1, i0035 P3, i0036 P3) | low |

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the checkpoint manifest unless the absence itself matters. At checkpoints, check ordinary, work, meal and domestic contexts, interlocutor variety across hierarchy, source layers including monologue against conduct, contradictory cases, and whether any record rests on parent-work memory rather than the pages.

| Event | Date | Old → new | Unit scope | Evidence routes | Remaining gap | Role |
|---|---|---|---|---|---|---|
| HNL-PH-017 | 2026-12-29 | Opened at the semantic checkpoint after V10. Schemas and state in force entered from the checkpoint; no record of V11 | V11 to V15, none entered | [semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md) | the gaps named in the qualification records | semantic checkpoint |

## Volume blocks

The block of each volume, headed `## VNN records`, is inserted below when the volume is entered, in the order of the volumes and with its witness stated once.
