---
title: "Style of Hiroshi Nohara's Lunch — people, relationships and expression"
series: hiroshi-noharas-lunch
artifact_id: HNL_PERSON_RELATIONSHIP_LEDGER
artifact_type: character_relationship_ledger
generation: HNL-G1
version: "1.2"
status: canonical
authority_scope: "Typed person, state, knowledge, directed-edge and expression records through V01, with their schemas; no qualification or reconstruction finding"
source_boundary: "HNL-JP-V01-W01 through HNL-JP-V15-W01; admission state is owned by the entrypoint"
canonical_home: series/hiroshi-noharas-lunch/HNL_PERSON_RELATIONSHIP_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# People, relationships and expression

| Control | Present state |
|---|---|
| Admitted / inspected volumes | 1 / 1 (V01) |
| Established people / state / knowledge events | 7 / 11 / 8 |
| Directed edges / Japanese or ordinary samples | 18 / 11 |
| Reconstruction | NOT_READY; no model or test |

Each record links full causal prose and exact witness support. Comic rendering, a monologue's self-description, a running gag, or anything remembered from クレヨンしんちゃん or an adaptation cannot substitute for person-level evidence. A person known from the parent work is recorded only from the supplied pages, with names, relations and circumstances as those pages establish them.

## Typed schemas

The schemas apply from V02 in the form amended by the [first-volume review](audits/HNL_V01_ARCHITECTURE_REVIEW.md); the V01 rows keep the form in which they were written. From V02 each volume's rows form a block headed `## VNN records`, with the witness stated once, and a reference to another volume carries its number, as in `V01 i0012 P3`.

**Identity:** `subject_key | source_name | preferred_name | nicknames/aliases/forms_of_address/disclosure_points | reading_locator | latin_form_basis | first_paratext_locator | first_narrative_locator | confidence`. The reading locator cites the ruby or other source of the kana reading. The basis of the Latin form is PRINTED, OFFICIAL or PROJECT_TRANSLITERATION; the V02 transaction supplies both fields for HNL-P0001 to HNL-P0007. The title names 野原ひろし; that is paratext, and the identity record still needs a narrative locator. Immutable HNL-P0001-style project keys are assigned only after inspection; they are not global discovery IDs.

| Key | Source name (reading) | Preferred name | Forms of address and disclosure | First paratext | First narrative locator | Confidence |
|---|---|---|---|---|---|---|
| HNL-P0001 | 野原ひろし (のはら for the surname; given name in kana) | Hiroshi Nohara | オレ; 俺 at i0010 P4, i0031 P2, i0036 P2. Addressed as あなた by Misae (i0051 P5), 父ちゃん by a child (i0036 P5, i0051 P5), 野原くん by his department head (i0068 P4), センパイ by Kawaguchi (i0102 P3). ヒロタン (Hirotan) is a role name (i0111 P5). States a wife and two children (i0005 P2); the second child is unnamed and has no key | cover and title page | i0005 P2 | HIGH |
| HNL-P0002 | みさえ | Misae | Named by Hiroshi (i0006 P3) and on his phone (i0020 P5, i0100 P3, i0135 P5). Wife: INFERENCE HIGH from address, shared meals and the stated marriage. Never fully drawn | none | i0006 P3 | HIGH (name) |
| HNL-P0003 | しんのすけ | Shinnosuke | Named by Hiroshi (i0044 P3) and by a voice evidently Misae's (i0136 P3). One of Hiroshi's children: INFERENCE HIGH. The child at i0051 P5 to i0052 is very probably he; the voice at i0136 P4 probably; the voice at i0036 P5 is not assigned | none | i0044 P3 | HIGH (name) |
| HNL-P0004 | 川口 (かわぐち) | Kawaguchi | Named by Hiroshi (i0102 P2); グッチー (Gucci) is a role name (i0111 P3). The unnamed junior at i0137 P3–P6 is very probably he: INFERENCE HIGH, HNL-C0007 | none | i0102 P2 | HIGH (name) |
| HNL-P0005 | 部長 (title only) | the department head | Title on the telephone and in Hiroshi's speech; voice only, personal name not given | none | i0068 P3 | HIGH (role) |
| HNL-P0006 | 遥 (はるか) | Haruka | Names herself in thought (i0071 P3); surname not given; Hiroshi never learns her name on the page | none | i0071 P1 | HIGH (name) |
| HNL-P0007 | not named | the waitress of the school-days coffee shop | Seen only in Hiroshi's memory; older than he was; attended a university in Akita City, by his report (i0097 P7); eyes never drawn | none | i0097 P3 | HIGH (distinct person) |

**State:** `event_id | subject | unit/chapter/horizon | event_time | valid_from/until | prior_event | proposition | type | trigger/stakes/constraints (time, money, company, work) | evidence_layer/confidence | comic_presentation_flag | monologue_only_flag | change_cause | supporting_locators | counterevidence/alternative | claims/full_reading_anchor`. Change cause: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED. Type: DISPOSITION, PREFERENCE_OR_HABIT (a stated usual choice, restraint, liking or aversion, with the person who reports it), CIRCUMSTANCE (work, household, origin, means), DEVELOPMENT or TEMPORARY. A mood or need that belongs to one meal stays in the meal row. A disposition receives a new row only when a volume changes its scope, confidence or main exception. The V02 transaction adds the habits, preferences and occupation that V01 states and no row yet holds. The comic-presentation flag marks states shown only through exaggerated rendering; the monologue-only flag marks states asserted only in the subject's own monologue.

| Event | Subject | Horizon; event time | Proposition | Type; change cause | Trigger, stakes, constraints | Evidence and flags | Counterevidence or alternative | Claims; reading |
|---|---|---|---|---|---|---|---|---|
| HNL-E-0001 | HNL-P0001 | V01 ch. 1; that morning and noon | Hungry after a quarrel with Misae and a missed breakfast | TEMPORARY; CONTEXT | quarrel, no breakfast (i0006 P3) | SELF_REPORT HIGH | none seen | HNL-C0005; [ch. 1](readings/HNL_V01_DEEP_READING.md#ch1-第1話-カツ丼の流儀-i0005i0020) |
| HNL-E-0002 | HNL-P0001 | V01 end; recurrent, ch. 1–9 | Enlarges small situations in private, solemn language | candidate DISPOSITION | hunger, waiting, surprise, being seen | OBSERVATION of wording HIGH; INFERENCE MODERATE as a disposition; monologue-only and comic-presentation flags | Haruka's private exhortation has the same form (i0071 P4), so it may be a device of the work | HNL-C0001, HNL-C0003; [section 8](readings/HNL_V01_DEEP_READING.md#8-people-and-directed-relationships) |
| HNL-E-0003 | HNL-P0001 | V01 end; ch. 2, 5, 7, 9 | Takes over wishes, words or decisions from other people | candidate DISPOSITION | overheard talk (i0029, i0134), a recommendation (i0073 P2), a junior's wish (i0104) | INFERENCE MODERATE | keeps his own criterion in ch. 6 and 8 and refuses ramen at i0137 P5 | HNL-C0001; [section 6](readings/HNL_V01_DEEP_READING.md#6-choice-and-conduct) |
| HNL-E-0004 | HNL-P0001 | V01 end; ch. 2, 4, 5, 7, 8, 9 | Resourceful once a meal has gone wrong | candidate DISPOSITION | pain, forgotten rice, a collapsing burger, a long uneasy wait, rain, failed shops, a bone | OBSERVATION of acts HIGH: i0033 P5, i0034 P5, i0066–i0067, i0082 P1, i0111 P1, i0124 P4, i0138 P7, i0146 | no repair in ch. 1, 3 and 6; in ch. 3 the plates are combined before anything goes wrong (i0042 P1); syrup and extra rice are supplied by the shops | HNL-C0001; [section 4](readings/HNL_V01_DEEP_READING.md#4-governing-thesis-and-competing-thesis) |
| HNL-E-0005 | HNL-P0001 | V01 end; ch. 6 and 9 | Recovers quickly after disappointment | candidate DISPOSITION | an errand from home; food (i0100 P5–P6, i0148 P3) | INFERENCE MODERATE | ch. 1–4 end before any recovery is shown | HNL-C0009; [section 8](readings/HNL_V01_DEEP_READING.md#8-people-and-directed-relationships) |
| HNL-E-0006 | HNL-P0001 | V01 ch. 2; student years | Toured curry shops with a notepad and was known for it | REVEALED_NOT_NEW | none stated | SELF_REPORT HIGH (i0022 P5, i0023 P1) | own memory only | HNL-C0010; [ch. 2](readings/HNL_V01_DEEP_READING.md#ch2-第2話-カレーの流儀-i0021i0036) |
| HNL-E-0007 | HNL-P0001 | V01 ch. 6; high-school years | Silently admired an older waitress and watched her leave with a boyfriend | REVEALED_NOT_NEW | shyness; overheard talk (i0098 P1, P7) | drawn memory with SELF_REPORT HIGH (i0096–i0099) | no page says that he later avoided the dish | HNL-C0008; [ch. 6](readings/HNL_V01_DEEP_READING.md#ch6-第6話-ドライカレーの流儀-i0085i0100) |
| HNL-E-0008 | HNL-P0001 | V01 ch. 6 and 8; before the present | Moved to Tokyo; comes from Akita | REVEALED_NOT_NEW | none stated | SELF_REPORT HIGH (i0096 P2, i0120 P3) | no home town, relative or date is given; Yokote is only the home of the dish (i0120 P1) | HNL-C0011; [ch. 8](readings/HNL_V01_DEEP_READING.md#ch8-第8話-焼きそばの流儀-i0117i0132) |
| HNL-E-0009 | HNL-P0001 | V01 ch. 4; one afternoon | Celebrates a large deal, forgets how late his lunch is, and lets an important meeting slip his mind | TEMPORARY; CONTEXT | long negotiation, late lunch (i0053 P3, i0054 P2, i0068 P5–P6) | SELF_REPORT HIGH for the hour; that he had known of the meeting is INFERENCE HIGH (i0068 P5); that elation caused the lapse is INFERENCE MODERATE | he blames only the negotiation | HNL-C0009; [ch. 4](readings/HNL_V01_DEEP_READING.md#ch4-第4話-ステーキの流儀-i0053i0068) |
| HNL-E-0010 | HNL-P0004 | V01 ch. 7; the day after his mistake | Dejected and without confidence although already forgiven; later laughs and praises the food | TEMPORARY; CONTEXT, RELATIONSHIP | an angered client (i0102 P3–P4); treat, role and plates (i0114–i0115) | SELF_REPORT HIGH for the loss; recovery rests on drawing and on Hiroshi's conclusion (i0116 P3) | he says nothing about his confidence afterwards | HNL-C0005; [ch. 7](readings/HNL_V01_DEEP_READING.md#ch7-第7話-パンケーキの流儀-i0101i0116) |
| HNL-E-0011 | HNL-P0006 | V01 ch. 5; one shift | Embarrassed by her uniform; took the job to change herself; keeps serving while afraid | TEMPORARY fear on a stated self-view; UNRESOLVED | male customers' looks (i0071 P2–P4); Hiroshi's behaviour | SELF_REPORT HIGH in thought; comic-presentation flag | calls herself too self-conscious (i0071 P3) | HNL-C0006; [ch. 5](readings/HNL_V01_DEEP_READING.md#ch5-第5話-ハンバーガーの流儀-i0069i0084) |

Dispositions marked "candidate" rest on one volume. HNL-E-0002 to HNL-E-0005 have no prior event; each is open to revision by the next volume.

**Knowledge:** `event_id | subject | proposition | KNOWS/BELIEVES/SUSPECTS/UNAWARE/UNKNOWN | how_acquired | event_time | disclosure_unit | reader_horizon | source_layer/confidence | prior_event | locators/claims`. UNAWARE requires diagnostic evidence; silence is not proof. A row is needed only where a belief outlives its chapter, is never corrected or keeps two people apart; an error corrected within the chapter is counted in the chapter comparison, together with the beliefs that prove right.

| Event | Subject | Proposition | State | How acquired | Time; reader horizon | Layer and confidence | Locators; claims |
|---|---|---|---|---|---|---|---|
| HNL-K-0001 | HNL-P0001 | That his order has been divined; then that the shop lives by delivery | BELIEVES, then KNOWS the first is false; the second is his inference | overhears an order repeated to a telephone | ch. 1; reader learns with him | thought HIGH | i0011 P5–P6, i0012 P1–P4; HNL-C0003 |
| HNL-K-0002 | HNL-P0001 | That three women are watching him eat | BELIEVES, then KNOWS they have stopped | one glance and turning away; later sees them with brochures | ch. 2; reader sees them turn away first | thought HIGH; their glance OBSERVATION HIGH | i0032 P4–P5, i0033 P1, i0036 P1–P2; HNL-C0003, HNL-C0010 |
| HNL-K-0003 | HNL-P0001 | That nobody is watching him eat unorthodox sushi | BELIEVES; true until his family arrives | his own assurance | ch. 3; the reader hears the voices one page before he speaks | thought HIGH | i0047 P4, i0051 P5, i0052 P1; HNL-C0010 |
| HNL-K-0004 | HNL-P0001 | That an important meeting follows his lunch | KNOWS before lunch, by inference; does not think of it while he eats; reminded by the call | how he first learned of it is not shown | ch. 4; the reader learns of it only with the call | speech and SELF_REPORT HIGH for the lapse; earlier knowledge INFERENCE HIGH, since he cries 「あっ!!」 ("Ah!!") and does not ask what is meant | i0068 P5–P6; HNL-C0009 |
| HNL-K-0005 | HNL-P0006 | That Hiroshi is looking at her with desire and is after her | BELIEVES; never corrected | fragments seen in passing | ch. 5; the reader is corrected by labels at once | thought HIGH | i0074 P2–P3, i0076, i0079 P8, i0083 P1–P2, i0084 P5; HNL-C0006 |
| HNL-K-0006 | HNL-P0001 | That Haruka fears him | UNAWARE; one tilt of the head, perhaps at the plate | no disclosure | ch. 5; the reader knows throughout | INFERENCE HIGH: i0077 P6, friendly farewell at i0084 P4; label on the knife i0083 P2 | HNL-C0006, HNL-C0010 |
| HNL-K-0007 | HNL-P0002 | Why he suddenly writes that he loves her | UNAWARE of the memory behind it | his message gives no cause | ch. 6; the reader knows | INFERENCE HIGH from her surprise | i0100 P7; HNL-C0005 |
| HNL-K-0008 | HNL-P0001 | That miso mackerel has vanished from the lunch trade | SUSPECTS, then KNOWS it is false | two failed places; then a menu board | ch. 9; reader learns with him | thought HIGH | i0139 P7, i0140 P3; HNL-C0003 |

**Directed relationship:** `event_id | from | to | unit/chapter/horizon | setting (WORK/MEAL/DOMESTIC/OTHER) | expressed_position | shown_conduct | recipient_response | inferred_state/confidence | knowledge/power/seniority_asymmetry | prior_edge | counterevidence/alternative | claims/reading/locators`. Reverse edges need independent support; no reciprocal state is filled automatically. From V02 a pair that recurs has one row per direction and volume, with that volume's instances inside it and `prior_edge` naming the previous row in the same direction; a separate row is used only when the relationship changes within the volume. A one-chapter encounter with staff or a stranger stays local unless it recurs or changes something.

| Event | From → to | Horizon; setting | Expressed position and shown conduct | Recipient response | Inferred state; confidence | Asymmetry | Counterevidence or alternative | Locators; claims |
|---|---|---|---|---|---|---|---|---|
| HNL-D-0001 | HNL-P0002 → HNL-P0001 | ch. 1; DOMESTIC by message | Apologises first, encourages him at work, promises katsudon | HNL-D-0002 | goodwill after a quarrel; HIGH | no evidence that she knows what he ate | none seen | i0020 P5–P8; HNL-C0005 |
| HNL-D-0002 | HNL-P0001 → HNL-P0002 | ch. 1; DOMESTIC, unsent | Regret begins in thought, 「オレの方こそ…」 ("I'm the one who…"), and breaks off | no reply shown | regret; MODERATE to HIGH | he knows about the coincidence of dishes | the chapter ends here | i0020 P7–P8; HNL-C0005 |
| HNL-D-0003 | HNL-P0002 → HNL-P0001 | ch. 3; MEAL, DOMESTIC | Questions his absence from work; announces cup ramen for him alone | stammer, HNL-D-0004 | displeasure; HIGH. Reason not given | authority over dinner | expense, secrecy or work could each explain it | i0052 P2, P6; HNL-C0005 |
| HNL-D-0004 | HNL-P0001 → HNL-P0002 | ch. 3; MEAL | Stammers and gives no explanation, although an overrun sales call would supply one | she continues to the penalty | embarrassment; HIGH | he knows why he is there | comic convention of being caught | i0052 P1–P6; HNL-C0005 |
| HNL-D-0005 | HNL-P0002 → HNL-P0001 | ch. 6; DOMESTIC by message | Announces hotpot and asks for ponzu; answers his declaration with pleased surprise | HNL-D-0006 | affection; HIGH | unaware of the memory | none seen | i0100 P4, P7; HNL-C0005 |
| HNL-D-0006 | HNL-P0001 → HNL-P0002 | ch. 6; DOMESTIC by message | Accepts the errand and writes 「愛してるよ。」 ("I love you.") | pleased surprise | attachment; HIGH | he does not tell her the cause | the occasion is a remembered loss of someone else | i0100 P5–P7; HNL-C0005 |
| HNL-D-0007 | HNL-P0002 → HNL-P0001 | ch. 9; DOMESTIC | Agrees to mackerel, then serves hamburger steak for the child's sake, with an apology | HNL-D-0008 | goodwill that gives way to the child; HIGH | controls dinner but defers to Shinnosuke | the voice at i0136 P3 is hers by inference | i0135 P5, i0136 P3; HNL-C0005 |
| HNL-D-0008 | HNL-P0001 → HNL-P0002 | ch. 9; DOMESTIC | Assents weakly and does not protest | none shown | suppressed disappointment; MODERATE to HIGH | he does not say how much he wanted it | dinner was already cooked | i0136 P1–P4; HNL-C0004, HNL-C0005 |
| HNL-D-0009 | HNL-P0001 → HNL-P0003 | ch. 3; MEAL, partly remembered | Remembers restraining three plates; later enjoys ordering dearer dessert than the child has had | HNL-D-0010 | fatherly restraint beside rivalry; MODERATE | adult choice and money | comic exaggeration | i0044 P6, i0050 P3–P4; HNL-C0005 |
| HNL-D-0010 | HNL-P0003 → HNL-P0001 | ch. 3 and 9; MEAL, DOMESTIC | Calls the dear cake unfair and wants some; in ch. 9 a child's voice asks why he is low | no answer shown | envy; notice of his mood. MODERATE, because the speaker is inferred | child and father | the ch. 9 voice could be the other child | i0051 P5–i0052 P2, i0136 P4; HNL-C0005 |
| HNL-D-0011 | HNL-P0005 → HNL-P0001 | ch. 4; WORK by telephone | Shouts, asks what he is doing and orders him to a meeting | apology and flight | urgency; HIGH. General attitude UNKNOWN | rank | one call only | i0068 P4–P5; HNL-C0009 |
| HNL-D-0012 | HNL-P0001 → HNL-P0005 | ch. 4; WORK by telephone | Expects to report success; apologises in polite form; never reports the deal | call ends in the order | deference; HIGH | rank | none seen | i0068 P3–P6; HNL-C0004 |
| HNL-D-0013 | HNL-P0001 → HNL-P0004 | ch. 7, ch. 9; WORK, MEAL | Asks, consoles, pays and commands; suspects greed in thought. In ch. 9 refuses the junior's ramen shop but permits company | HNL-D-0014 | concern with impatience; HIGH | seniority | ch. 9 identity INFERENCE HIGH | i0102 P2–i0103 P9, i0111 P1–P3, i0116 P3, i0137 P5–P6; HNL-C0004, HNL-C0007 |
| HNL-D-0014 | HNL-P0004 → HNL-P0001 | ch. 7, ch. 9; WORK, MEAL | Confides, tests the offer, resists by silence, joins, thanks. In ch. 9 invites, then declines to follow | as in HNL-D-0013 | trust with reserve; MODERATE to HIGH | seniority | ch. 9 identity INFERENCE HIGH | i0102 P3–P4, i0103 P4–P8, i0114 P3, i0116 P2, i0137 P3–P6; HNL-C0007 |
| HNL-D-0015 | HNL-P0006 → HNL-P0001 | ch. 5; MEAL, staff and customer | Serves politely, avoids him and fears him inwardly | he does not perceive it | fear; HIGH, never corrected | customer role; she sees only fragments | two brief moments of relief (i0079 P3, i0084 P2) | i0074 P2, i0076–i0077, i0083 P1, i0084 P1–P5; HNL-C0006 |
| HNL-D-0016 | HNL-P0001 → HNL-P0006 | ch. 5; MEAL, staff and customer | Friendly and polite; asks for help; praises the food as he leaves. His desire was directed at her colleague | alarm | goodwill without understanding; HIGH | he does not know her thoughts | first look, i0074 P1, may be drawn as she sees it | i0073 P2, i0079 P1, i0084 P4; HNL-C0006 |
| HNL-D-0017 | HNL-P0001 → HNL-P0007 | ch. 6; remembered MEAL | Admires in silence; displays a book; answers but does not begin a conversation | HNL-D-0018 | admiration; HIGH | age, shyness | own memory | i0097 P6, i0098 P1–P3; HNL-C0008 |
| HNL-D-0018 | HNL-P0007 → HNL-P0001 | ch. 6; remembered MEAL | Friendly; remarks on his reading; knows his usual order | his shy answers | friendly attention; HIGH. Awareness of his feeling: no evidence | staff and customer | seen only through his memory | i0097 P5, i0098 P2–P3; HNL-C0008 |

Full arguments: [V01 reading, section 8](readings/HNL_V01_DEEP_READING.md#8-people-and-directed-relationships). Settings and locators cite V01 only. No edge replaces an earlier edge.

**Ordinary/expression sample:** `sample_id | subject | interlocutor/audience | unit/state/horizon | situation (ORDINARY/WORK/MEAL/DOMESTIC/MIXED) | opportunity | behavior/inaction | layer | attribution_confidence | brief_Japanese_form/labeled_gloss_if_needed | register/pragmatic_feature | baseline/exception | claims/reading/locators`. Layers follow the [method](HNL_ANALYTICAL_METHOD.md#monologue-japanese-register-and-page-form), including WRITTEN_MESSAGE and SPEECH_ALONE. Missing opportunity is GAP. Private thought and monologue are not spoken register.

| Sample | Subject | Audience | Horizon; situation | Layer; attribution | Japanese form and gloss | Register or pragmatic feature | Baseline or exception | Locators; claims |
|---|---|---|---|---|---|---|---|---|
| HNL-X-0001 | HNL-P0001 | self | ch. 1; MEAL | caption, first person; HIGH | 「昼メシのプロ」 ("a pro at lunch") | self-title, hedged by いわば ("so to speak") | baseline of solemn monologue; the word does not return in V01 | i0006 P1; HNL-C0001 |
| HNL-X-0002 | HNL-P0001 | server | ch. 1; MEAL | speech; HIGH | 「はーい」 ("Okay") | brief and agreeable | baseline towards staff | i0015 P3; HNL-C0004 |
| HNL-X-0003 | HNL-P0001 | server | ch. 2; MEAL | speech; HIGH | 「ベリーホットで!!」 ("Very hot, please!!") | monologue emphasis said aloud | exception to HNL-X-0002 | i0030 P1; HNL-C0004 |
| HNL-X-0004 | HNL-P0001 | Misae | ch. 3; DOMESTIC | speech; HIGH | 「いや…これは………」 ("No… this is………") | unfinished, no predicate | with HNL-D-0008, his manner when caught or disappointed at home | i0052 P6; HNL-C0004 |
| HNL-X-0005 | HNL-P0001 | Kawaguchi | ch. 7; WORK, MEAL | speech; HIGH | 「よく聞け」 ("Listen carefully") | plain imperative, おまえ ("you", familiar) | baseline towards a junior | i0110 P4, i0111 P3; HNL-C0004 |
| HNL-X-0006 | HNL-P0001 | juniors | ch. 9; WORK | speech; HIGH | 「断る!!」 ("I refuse!!") | blunt refusal, then conditional permission to follow | stronger than HNL-X-0005 | i0137 P5–P6; HNL-C0004 |
| HNL-X-0007 | HNL-P0001 | Kawaguchi, in role | ch. 7; MEAL | speech; HIGH | 「ヒロタンお腹ペコリーナ♡」 ("Hirotan's tummy is all rumbly♡") | self-reference by pet name, borrowed girlish style | role exception; あたし in thought (i0113 P3) | i0111 P5; [ch. 7](readings/HNL_V01_DEEP_READING.md#ch7-第7話-パンケーキの流儀-i0101i0116) |
| HNL-X-0008 | HNL-P0001 | Misae | ch. 6; DOMESTIC | written message; HIGH | 「みさえ、愛してるよ。」 ("Misae, I love you.") | direct declaration in writing | exception to unfinished speech before her | i0100 P7; HNL-C0005 |
| HNL-X-0009 | HNL-P0002 | Hiroshi | ch. 6; DOMESTIC | written message; HIGH | 「今夜は鍋よ」 ("Tonight it's hotpot") | time expression, dish, よ | same frame at i0020 P8 and i0052 P6 | i0100 P4; HNL-C0005 |
| HNL-X-0010 | HNL-P0004 | Hiroshi | ch. 7; WORK, MEAL | speech; HIGH | 「男1人じゃなかなか無理じゃないっすか」 ("it's pretty much impossible for a man on his own, isn't it?") | clipped polite っす | matches the junior at i0137 P4, P6 | i0105 P2; HNL-C0007 |
| HNL-X-0011 | HNL-P0006 | self | ch. 5; WORK | thought; HIGH | 「やっと帰って頂ける…」 ("At last he'll be so kind as to leave…") | deference kept in private | contrast with Hiroshi's coarse private verdicts on shops | i0084 P2; HNL-C0006 |

GAP after V01: no work conversation in ordinary conditions, no sustained speech between Hiroshi and Misae face to face, and no spoken answer by Hiroshi to a child.

**Qualification:** `subject_key | assessment_boundary | QUALIFIED_PENDING/COMPLETE_AT_BOUNDARY/DEFERRED_EVIDENCE/REASSESS_AFTER_REVISION | source_grounded_rationale | largest_gaps | next_review_trigger | monograph_path_or_NONE | self_containment_review_ref | fidelity_review_ref | prior_record`. A changed outcome appends a new record; the monograph path is added only once a real document exists. The V05 semantic checkpoint makes the first assessment.

The qualification table has no rows, because no person has been assessed after V01. The other tables hold V01 records only; their arguments are in the [V01 deep reading](readings/HNL_V01_DEEP_READING.md).

## Updates, corrections and coverage

Append material records with each accepted volume. Stable IDs and first disclosure horizons survive. Current indexes route latest IDs by subject, direction and horizon without replacing history. Correct through `correction_id | prior_record | date | old/new | source_basis | affected_claims`; interpretive changes enter claim history.

Coverage controls change only with `event_id | date | old/new | unit_scope | evidence_routes | remaining_gap | role`. No-change belongs in the checkpoint manifest unless the absence itself matters. At checkpoints, check ordinary, work, meal and domestic contexts, interlocutor variety across hierarchy, source layers including monologue against conduct, contradictory cases, and whether any record rests on parent-work memory rather than the pages.
