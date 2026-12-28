---
title: "Style of Hiroshi Nohara's Lunch — people, relationships and expression, V06 to V10"
series: hiroshi-noharas-lunch
artifact_id: HNL_PERSON_RELATIONSHIP_LEDGER_V06_V10
artifact_type: character_relationship_ledger
generation: HNL-G1
version: "1.0"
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
| Volumes entered | 0 of 5 |
| Established people / state / knowledge events | 11 / 76 / 34 |
| Directed edges / Japanese or ordinary samples | 54 / 57 |
| Qualification | 3 QUALIFIED_PENDING, 8 DEFERRED_EVIDENCE |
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

### Watch list

These people have no key. A second chapter in which one of them speaks or acts brings a key and a record.

| Person | Why watched | Rank |
|---|---|---|
| Owner of the Okinawa soba shop, V05 ch. 43 | Remembers an order over years, enlarges the bowl, gives his reason, returns thanks in the guest's words, is embarrassed about the bill (V05 i0109 P2, i0111 P1, i0121 P4, i0122 P4). His shop closes, so a return is unlikely | after Wakai and Takagiri |
| Kebab vendor, V03 ch. 22 | Quiz, lesson, pride in his work and a frank word about his children and his custom (V03 i0063–i0069). Partly salesmanship | next |
| The remembered senior, V04 ch. 35 | One generous act with a tactful pretext (V04 i0129 P5–i0130 P6); known only through Hiroshi's memory | low |
| The woman of general affairs, V04 ch. 28 | A purpose of her own and a clear refusal (V04 i0018 P6–i0020); one scene | low |
| The light-haired woman and the man with curled hair and glasses | The same two people beside Kawaguchi at V04 i0140 P4 and V05 i0126 P3; a light-haired woman also at the tasting (V04 i0101); no line is attributed to either in the records | recurrence only |

The block of each volume, headed `## VNN records`, is inserted here when the volume is entered, with its witness stated once.

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the checkpoint manifest unless the absence itself matters. At checkpoints, check ordinary, work, meal and domestic contexts, interlocutor variety across hierarchy, source layers including monologue against conduct, contradictory cases, and whether any record rests on parent-work memory rather than the pages.

| Event | Date | Old → new | Unit scope | Evidence routes | Remaining gap | Role |
|---|---|---|---|---|---|---|
| HNL-PH-010 | 2026-12-28 | Opened at the semantic checkpoint after V05. Schemas and state in force entered from the checkpoint; no record of V06 | V06 to V10, none entered | semantic checkpoint after V05 | the gaps named in the qualification records | semantic checkpoint |
