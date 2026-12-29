---
title: "Style of Hiroshi Nohara's Lunch — claims and revisions, V11 to V15"
series: hiroshi-noharas-lunch
artifact_id: HNL_CLAIM_REVISION_LEDGER_V11_V15
artifact_type: claim_revision_ledger
generation: HNL-G1
version: "1.0"
status: canonical
authority_scope: "Claims, revisions and questions for V11 to V15, with the schemas and the state in force at the end of V10"
source_boundary: "HNL-JP-V11-W01 through HNL-JP-V15-W01; admission state is owned by the entrypoint"
canonical_home: series/hiroshi-noharas-lunch/HNL_CLAIM_REVISION_LEDGER_V11_V15.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions, V11 to V15

Rows for V01 to V05 and for V06 to V10 are in [the first ledger](HNL_CLAIM_REVISION_LEDGER.md) and [the second](HNL_CLAIM_REVISION_LEDGER_V06_V10.md). This file begins with the schemas and the state in force after the [semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md). The tables headed "at the end of V10" are not edited after opening. A correction to an earlier row is entered here under that row's ID. Chapter numbers run through (82–90 V10, 91–99 V11, 100–108 V12, 109–117 V13, 118–126 V14, 127–135 V15). The block of V15 stands last. After the commit that closes V14 nothing above it changes except the front matter, and every row, count, correction, history row and addition of V15 is entered below its heading.

| Control | Current value |
|---|---|
| Claims | 25, five of them tested in every volume |
| Questions | 18, three open and three parked |
| Forecasts | 43, closed; none is written in the sequential reading |
| Volumes entered | 3 of 5 |
| Intertext claims accepted | 0 |
| Parent-work, adaptation or outside restaurant claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/chapter/horizon | evidence_label/confidence | warrant_summary | supporting_locators/ledger_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use HNL-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, REGISTER, FORM, FOOD, VENUE, PRINCIPLE, CONTEXT, ETHICS, INTERTEXT. Status applies to the claim's stated horizon and to nothing later: SUPPORTED, when the claim has survived independent review and explains more than its strongest rival; PROVISIONAL, when a live rival explains comparable evidence; OPEN, when the evidence does not decide; CONTRADICTED. CONTESTABLE is retired because it was never distinguished from PROVISIONAL. Confidence is stated separately.

A row is for a proposition that a later volume can test or that later synthesis must cite. An interpretation confined to one chapter stays in the reading. A falsifier names evidence still to come. Identifiers keep their printed form: claims, revisions, questions, predictions and people have no hyphen before the number, and all other records have one. Numbers local to a checkpoint carry the volume when cited here, as in `V01/C-01`. A new row meets the conditions of the [method](HNL_ANALYTICAL_METHOD.md#locators-inspection-and-claim-revision).

An INTERTEXT claim states what a supplied page itself marks as a reference to another work (a printed title, a credit, a visible quotation) and what it does within this work, with its locator. A person who acts in a chapter is a person of this work and needs no INTERTEXT claim; deciding otherwise would require knowledge of the parent work. The parent work itself is not evidence: no INTERTEXT claim asserts consistency or divergence with the parent work, and no parent-work fact enters any other claim, unless a parent-work witness lane is admitted under an owner-defined comparison scope.

A FOOD or VENUE claim rests on page evidence alone. It cannot assert how a real dish tastes, whether a real establishment exists or matches the page, or what anything costs outside the depicted situation.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. An evidence obligation that passes from one volume to a later one is entered here, so that it does not remain only in a frozen checkpoint.

Forecasts HNL-PD0001 to HNL-PD0043 and their schema stand in the earlier ledgers.

## Claims in force at the end of V10

Carried forward from the [semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#3-claims); no row of this section is a new claim. Earlier wordings and the revisions HNL-R0060 to HNL-R0072 are in the [ledger for V06 to V10](HNL_CLAIM_REVISION_LEDGER_V06_V10.md#semantic-checkpoint-records-after-v10).

### Claims tested in every volume

A volume enters a test row for each of these five claims only on the chapters that offer a case. A volume without a case decides nothing.

| Claim | Wording in force | Domain; status; confidence | Rule and warrant | Counterevidence | Strongest alternative | Falsifier |
|---|---|---|---|---|---|---|
| HNL-C0003, with the description of HNL-C0018 | When Hiroshi has taken somebody for something that he or she is not, or has misjudged what that person feels or intends, and finds it out, he does not tell that person that he was mistaken. Through V10 this happens with somebody whom he could tell in thirteen chapters (21, 28, 35, 36, 61, 65, 68, 74, 75, 82, 84, 86, 89; less clearly 31, 73, 79 and 83), and he says so in none. He does admit a fixed idea about food (32), that he had not read a paper to the end (41) and that he had failed to notice something that does the other person credit (61) | CHARACTER; SUPPORTED; OBSERVATION HIGH, MODERATE as a trait | The belief is printed or acted on, the pages show him learning that it is wrong, and he could speak to that person afterwards. Not counted: people whom he never addresses (2, 23, 27) and mistakes that he never discovers (62, 88, 90). [Cases](#cases) | V07 i0111 P7, the nearest: he tells the wrestler that he had not noticed his origin; no belief had been printed. V04 i0077 P5 and V05 i0088 P4 concern a dish and a paper | Politeness, and a comic page that ends on the shock | One page on which he tells a person that a belief about him or her, printed before or acted on, was wrong |
| HNL-C0004 | Of his own accord Hiroshi voices a general norm mostly to juniors at work: in eleven of the eighteen chapters with a junior in extended company (7, 20, 32, 33, 36, 37, 41, 45, 58, 72, 84; not in 13, 21, 47, 69, 76, 78 and 90). In ten of the eleven the junior is Kawaguchi, the exception being Wakai in 36, so that rank and this one bond cannot be separated. In about seventeen chapters he spends a meal or a longer talk with somebody else (22, 47, 57, 61, 65, 68, 69, 70, 74, 75, 77, 79, 83, 85, 86, 87, 89), and he volunteers a norm in one of them, 85, where he excuses himself for his talk. Dared or asked, he states one in 69 and, less clearly, in 68 and 78. To staff, strangers and his family he states none | REGISTER; SUPPORTED; OBSERVATION HIGH, INFERENCE MODERATE as a tendency | A norm is a general statement of what one should do, spoken to somebody. 47 and 69 stand in both lists, since juniors and others are present. The base of seventeen is new and rough at its edges (57, 70, 77, 87) | 85 (V10 i0069 P1), with an apology (P4); 13, where he decides against a lecture (V02 i0058 P3–P4) | Ordinary manners between ranks | A volume in which he volunteers a general norm to other people in as many chapters as to juniors, with at least two such chapters; for the last sentence, one general norm volunteered to staff, a stranger or his family |
| HNL-C0005 | The marriage shows attachment on both sides. Hiroshi lets Misae share what a lunch has woken in him, but not what woke it (6, 18, 45). When she asks what he is doing or what is the matter with him, he is not shown telling her the true reason: he stammers in 3 and 80, evades in 18, is not shown answering in 40, uses a word that she cannot follow in 29 and tells an untruth in 66 | RELATIONSHIP; SUPPORTED; HIGH for attachment, MODERATE for the rest | V01 i0020 P5–P8, i0100 P3–P7; V02 i0154 P2–P6; V04 i0036 P6; V05 i0070 P5, i0154 P5–P6; V08 i0054 P2–P4; V09 i0138 P6. No cases: 59, where she asks about a promise, and 86, where she asks about a dish. The questions of 6 and 45 are half play | 80, where a part of the stammered answer is true; her displeasure in 3, his forgetting her in 40 | Messages and dinners are closing devices | One page on which she asks for the reason of his conduct or mood and he tells her the true one; or indifference or habitual fear between them in ordinary time |
| HNL-C0015, with HNL-C0021 | When Hiroshi gives somebody food, or takes him or her to a meal, in order to change how that person feels or what that person thinks of him, he does not say so to that person: 21, 28, 61, 72 and 78, of which the last two are one situation told twice; less clearly 7, 10, 36 and 69. In 61 he gives another reason. What a meal is for he does say when it is a reward, a reprimand, a lesson, a promise or a dish to be shared (13, 20, 45, 86, 90) | CHARACTER; PROVISIONAL; OBSERVATION MODERATE, LOW as a disposition | A thought, a caption or words not addressed to the person state the effect that the food is to have on him or her. [Cases](#cases). The rule was written after ten volumes by one coder; the writer has tested it on the pages of 7, 21, 28, 72 and 84 | 84: 「まあそう言うなよ ここはオレがおごるから」 ("Come on, don't say that. This one's on me", V10 i0043 P6) offers a treat that is openly meant to appease. No thought states the aim, so that it is no case, but it is what a counterexample would look like. In 69 the superior sees through the flattery | Tact, since a kindness announced is half spoiled; second, the form | One page on which he tells somebody that a meal or a present is meant to cheer, calm, impress or win him or her, before that person has named the matter. If V11 to V15 bring no firm case, the claim enters the synthesis as a hypothesis |
| HNL-C0017 | When something recalls to Hiroshi a person or a duty that has slipped his mind over a lunch or an outing, he turns to it at once and does not first draw out his pleasure (4, 26, 41, 64, 80 and 82; in 19 after emptying his bowl at full speed; 40 ends before any answer is shown). That he forgets, or that he keeps such things in mind, is no rule: both occur | CHARACTER; SUPPORTED as an observation, HIGH; LOW to MODERATE as a trait | A sign on the page shows that the matter had left his mind, and a call, a message, a look at the time or a thought recalls it. 64 is new: a present remembered at the airport and bought at once (V08 i0020 P2–P3) | 19, where he finishes the bowl first (V03 i0017 P6) | The telephone as a stock closing device; it does not cover 64 and 82. Only 19 and 80 set the duty against food that is still before him, which is why the trait stays low | Once reminded, he puts the matter off in order to go on enjoying his meal |

### Cases

Chapters in which he learns that he was wrong about somebody whom he could tell (HNL-C0003).

| Chapter | What he believed | How he learns | What he says or does then |
|---|---|---|---|
| 21 | Takagiri is bored and spoilt by good restaurants | his post, shown by Kawaguchi (V03 i0054 P6) | nothing more is shown; Takagiri is absent at that moment |
| 28 | the woman on the roof is in distress | she shouts at him and explains (V04 i0018 P6–i0019) | asks about the drama; his fear stays unsaid |
| 35 | the owner is keeping an old promise | a notice (V04 i0138 P4) | shame in thought; pays and is silent |
| 36 | Wakai is a rival | his praise (V04 i0153 P2) | 「変な対抗心」 ("silly rivalry", P3), in thought |
| 61 | the wrestler holds a higher rank | he says so (V07 i0110 P3) | drops the title and goes on (P5) |
| 65 | the cook owns the shop | he says so (V08 i0026 P1) | 「あ そーなんですね」 ("Oh, is that so", P2) |
| 68 | Akasaka is a man of the city | his talk of home (V08 i0079 P6); his confession (V08 i0088 P1) | 「それは知りませんでした」 ("I didn't know that") to what he is told; about the man only in thought; later applause |
| 74 | the client is angry | his own words (V09 i0035 P2) | relief in thought; aloud that a new door has opened |
| 75 | the two hosts know nothing of the cancellation | they say so (V09 i0054 P1) | 「そうだったんですか」 ("So that was how it was", P2, probably his) |
| 82 | the client comes from the country Georgia and speaks English | he answers in Japanese (V10 i0020 P6) | dismay in thought |
| 84 | Kawaguchi has risen to make a sales pitch: 「そうか!営業かける気か!!」 ("I see! He's going to pitch to him!!", V10 i0053 P2) | Kawaguchi begs for a post (P3) | dismay in thought (P4); later asks whether he meant it (V10 i0054 P6), not what he had supposed |
| 86 | the owner is deaf or forgetful, Sofia an employee | they say so (V10 i0075, i0076) | goes on with the order |
| 89 | the chairman is a gangster | the cook says so (V10 i0138 P3) | 「思いっ切り勘違いしてた〜〜〜っ!!」 ("I got it completely wrong!!", P4), in thought; aloud thanks (P5) |

Food given in order to change a feeling or an opinion (HNL-C0015).

| Chapter | For whom, what | Effect intended, and its layer | What the person is told | Result |
|---|---|---|---|---|
| 21, firm | Takagiri, udon hotpot | respect; thought (V03 i0040 P5) | that Hiroshi pays (P1) | gladness; no respect is mentioned |
| 28, firm | a colleague on the roof, a fried shrimp | relief through a chat; thought (V04 i0017 P2–P4) | an exchange of side dishes (V04 i0018 P1) | refused |
| 61, firm | the wrestler, a Mongolian lunch | cheer, and perhaps a discount; thought (V07 i0114 P1, P3) | that Hiroshi wants to learn about the food (V07 i0113 P7) | helped by something else |
| 72, firm | Kawaguchi, eel | ease; thought (V08 i0141 P2, i0149 P3) | "we're going to eat"; "this is the place" (V08 i0143 P2, P5) | eased, then carried away |
| 78, firm | Kawaguchi, miso-stewed noodles | ease; spoken in the third person (V09 i0091 P2) | nothing | eased beyond measure |
| 7, less clear | Kawaguchi, pancakes | cheer; thought (V01 i0103 P2, i0109 P3) | that lunch is on Hiroshi (V01 i0103 P3); his trouble had been named before | cheered |
| 10, less clear | Misae, bread | to be loved anew; a thought after the purchase (V02 i0020 P3) | nothing | thanks, and a refusal |
| 36, less clear | Wakai, oden | to win a private contest (V04 i0142 P5); whether this prompts the invitation is not settled | nothing | lost, and admired |
| 69, less clear | the superior Maruuchi, sake | to flatter (V08 i0101 P5) | nothing; he sees through it (V08 i0102 P4) | asleep |

Looked at and not admitted: 13, 20, 45, 86 and 90, where the purpose is said; 37, a treat that is not given; 52, a dish not bought; 64, a present without a printed aim; 68, an aim of business, which is not told either; 75, a meal used to gain a hearing; 84; and 54, 57, 70, 85 and 89, where others give or invite.

### Claims closed to routine testing

A later volume enters a row for one of these claims only when the event of the last column occurs. "Unchanged" means that the wording in force is that of the [first ledger](HNL_CLAIM_REVISION_LEDGER.md), and "as before" that the cell of the [ledger for V06 to V10](HNL_CLAIM_REVISION_LEDGER_V06_V10.md#claims-closed-to-routine-testing) still applies. Of the counts to which the rows of HNL-C0009 and HNL-C0012 refer, that of the last page is continued in the [meal ledger for V11 to V15](HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V11_V15.md#patterns), and that of the blacked-out eyes is closed at chapter 90 in the [one for V06 to V10](HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V06_V10.md#patterns).

| Claim | Standing | Status and confidence | Why closed | What reopens it |
|---|---|---|---|---|
| HNL-C0001 | Reworded: "Through V10, Hiroshi gives reasons for his lunches, but no rule of conduct that he has stated at one lunch is mentioned at a later one as a rule that he already holds. Three rules come back as if they were new: to leave nothing (1, 12, 29), to take on what is new (11, 84), and that everyone may eat in his or her own way (20, 32, 35, 47, 72). The last he reaches three times against his first reaction, each time through Kawaguchi (20, 32, 72). What returns as his own is a title, a trick for eating quickly, tastes, a budget, places and people" | SUPPORTED; HIGH as an observation, MODERATE that no standing rules guide him | The negative half needs only a watch; the specialist of V11 tests the rest | A general rule mentioned as already his which settles a choice or is weighed in one |
| HNL-C0010 | How other people see him: a threat in 1, 3, 7, 8, 13, 19, 23, 25, 44, 48, 65 and 74, a hope in 2, 6, 21, 35, 36, 43 and 63, nineteen of ninety chapters, fifteen of them in V01 to V05. Recognition that a thought asks of a particular person does not come (2, 21, 35, 36, 63); recognition that he did not look for comes in fifteen chapters | Description; OBSERVATION MODERATE | "No constant of a volume" is a sentence that no volume can overturn. The outcome goes into the synthesis | A chapter in which the person in mind gives him what a printed thought asked for |
| HNL-C0013 | Reworded: "Through V10, a lunch of Hiroshi's mostly passes the test that he has named for it before ordering. Of sixty-eight chapters with such a test, seven miss it clearly (2, 19, 36, 38, 65, 68, 75). A sound reading of appetite, money, crowd, clock or place is not claimed as the cause." To this belongs the description of [section 7.3 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#73-what-a-lunch-is-meant-to-do) | SUPPORTED as a description, MODERATE | As before | Over two successive volumes, clear misses in a third or more of the chapters with a named test |
| HNL-C0021 | Merged into HNL-C0015. A printed ground of silence that names another person occurs in 47, 48, for a time in 58, and in 72 | Description of V06, MODERATE | Its conduct belongs to V06, and its reason is one motive among others for the silence of HNL-C0015 | None; HNL-C0015 carries it |
| HNL-C0022 | Mistakes about people mostly end when somebody says the thing itself; wording of HNL-R0058 | Description of V07 to V10, MODERATE | True and thin: the older volumes show the same (13, 21, 28, 31, 32, 35, 36), and a comedy told in dialogue can hardly do otherwise. Worth keeping is that others also know better and are silent (13, 33, 62, 66, 68, 71, 74, 88) | A volume in which most such mistakes end by looking alone |
| HNL-C0023 | Moods seen, purposes missed | Description of V08, LOW to MODERATE | V09 and V10 gave no test that did not turn on single rows | None |
| HNL-C0024 | Absorption that somebody else pays for | Description of V09, MODERATE | Failed at its first test. Hiroshi's own cases belong to HNL-C0017 | None |
| HNL-C0025 | A lunch that makes a difference to somebody's work | Description of V10, MODERATE | Coded over V01 to V09 for this checkpoint, no older volume reaches three firm chapters. Fourteen firm chapters in ninety (11, 20, 33, 41, 54, 61, 63, 67, 72, 82, 83, 84, 85, 87) answer HNL-Q0004 | None |
| HNL-C0002 | V01 description of eleven matters, nine kept and two broken; unchanged | PROVISIONAL | It concerns V01 alone | A page that reverses one of its gradings |
| HNL-C0006 | Haruka's first meeting; unchanged. Her later meetings belong to her person record | SUPPORTED, HIGH | One chapter; the pair continues under HNL-Q0016 | He learns her side, or she names a true cause of his conduct |
| HNL-C0007 | The junior of 9 is Kawaguchi; confirmed on the pages, also for 17, 21, 31, 36 and 44 | SUPPORTED, HIGH | An identity fact, now in the person ledger | A page that names one of these men otherwise |
| HNL-C0008 | Repeated service and silence join the dry curry to a loss in 6; unchanged | PROVISIONAL | One chapter; the shop returns in 18 without the features | A routine service elsewhere with the same set of features |
| HNL-C0009 | V01 description: the last pages of 1 to 4 spoil his lunch, those of 5 to 9 do not; unchanged. The counts for all volumes stand in the pattern table of [section 7 of the checkpoint](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md#7-meals-page-form-and-expression) | SUPPORTED as a description | The split has no sequel; what continues is a count of page form and no proposition about a person | A corrected reading of one of the nine last pages |
| HNL-C0011 | In 8 he lacks a place more than company; unchanged | SUPPORTED, HIGH | One chapter | The noodles or that lunch are recalled with another reason |
| HNL-C0012 | Blacked-out eyes serve grave and trivial events alike and so show disproportion; unchanged. The count stands in the pattern table | SUPPORTED as a description | Every volume confirms it, and its falsifier, a device kept for one degree of event, cannot be met after V01 | Two successive volumes that keep the device for grave events, or a use that is not dismay |
| HNL-C0014 | The coffee shop of 18 is that of 6; unchanged | SUPPORTED, HIGH | An identity fact, now a venue record | Another name, place or owner |
| HNL-C0016 | Credit not told in V03; description stands, no further test | PROVISIONAL as a description | It is the V03 part of one observation. Over five volumes credit is mixed: told in 5, 22, 32, 35 in memory, 36, 43 and 45 | A page on which he tells one of the five people of V03 what he credits them with |
| HNL-C0018 | Parts written for others in V04; description stands, further test under HNL-C0003. HNL-R0023 stays on record: by the falsifier it had set itself, the separate trait failed in V05. That falsifier was unfit, since an empty volume decides nothing, and the trait is not claimed again as a separate one | PROVISIONAL as a description | It is HNL-C0003 with an act added, and it began before V04 (21, probably 2) | A page on which he tells one of the four people of V04 what he had got wrong |
| HNL-C0019 | Recognition from another side in 35 and 36; description stands, no further test | PROVISIONAL as a description | It is HNL-C0010 with the outcome added | The owner, Wakai or the section gives him the recognition named |
| HNL-C0020 | Words prompted by a lunch in V05; description stands, no further test | PROVISIONAL as a description | It is the V05 part of one observation. By its own rule V01 to V04 already have firm cases (5, 6, 15, 20, 35), partial ones (17, 33, 36) and a doubtful one (13), so that it was never peculiar to V05. The "receiver" of HNL-Q0008 is no rival, because it concerns what he takes in and not what he gives out | A later page showing that Kawaguchi or Misae already knew the untold thing |

## Questions in force at the end of V10

Carried forward from the [semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#34-questions-and-forecasts). A disposition is written in a volume only for an open question, or when a page bears on a parked one. Competing answers and earlier dispositions stand in the earlier ledgers. HNL-Q0001, HNL-Q0002, HNL-Q0003, HNL-Q0005, HNL-Q0007 and HNL-Q0012 were [closed after V05](HNL_CLAIM_REVISION_LEDGER_V06_V10.md#closed-questions).

| Question | Disposition | Issue in force, or reason |
|---|---|---|
| HNL-Q0009 | OPEN, main question, reworded | "When a kindness or a mistake of Hiroshi's concerns somebody who is present, does he say so, and what does that person make of it?" |
| HNL-Q0015 | OPEN, kept as a list for the closing synthesis | Do promises and unfinished matters return? Open are the soba shop, the seafood bowl, the family weekend and the slip of V02, a business with Akasaka (68), Shinagawa (74) and Ginga (75), the event of the shopping street (89), five sandwiches and a film (90). Kept: the promise of 90 |
| HNL-Q0016 | OPEN | When a person or a place returns, what has changed on each side, and does the later chapter presuppose the earlier one? |
| HNL-Q0011 | PARKED | Voice of the closing captions; bears on no claim about a person |
| HNL-Q0013 | PARKED | Standards framed by gender; no entry since V05 |
| HNL-Q0018 | PARKED | What makes him say what his family is worth; one near case in five volumes (86) |
| HNL-Q0004 | CLOSED as answered | Work surrounds most lunches; a lunch alters somebody's work firmly in fourteen chapters of ninety |
| HNL-Q0006 | CLOSED as a duplicate | Identical with the reopening event of HNL-C0001, which remains a watch |
| HNL-Q0008 | CLOSED as answered | Another person begins the lunch in sixteen chapters and settles the dish in nineteen ([section 7.2 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#72-who-begins-a-lunch)) |
| HNL-Q0010 | CLOSED as answered | Those who cook or serve hear praise or thanks beyond formula in 5, 22, 42, 43, 45, 62, 65, 67, 70, 71, 79, 81, 83, 85, 86 and 87; in V10 always after a question |
| HNL-Q0014 | CLOSED as answered | Neither lack nor choice as a rule: solitude is welcome in 28 and 47, company is sought when he has something to give |
| HNL-Q0017 | CLOSED as answered in part | He takes in at once how a thing is made (57, 67, 70, 73, 85), late or not at all what concerns a person (21, 62, 79) |

## Safeguards

A form, food or principle inference names the witness and links the ledger records plus the full argument. Comic exaggeration is not direct state or quality evidence, and monologue is self-presentation; keep alternatives. Parent-work, adaptation or outside restaurant knowledge cannot silently enter any claim.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, directionality, stated principles against conduct, and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.

## History

| History ID | Date | Operation | Result |
|---|---|---|---|
| HNL-CH-018 | 2026-12-29 | Opened at the semantic checkpoint after V10 | Schemas and state in force entered from the checkpoint; no record of V11 |
| HNL-CH-019 | 2026-12-29 | V11 reconciliation | Test rows for HNL-C0003, HNL-C0004, HNL-C0015 and HNL-C0017; HNL-R0073 to HNL-R0076; HNL-Q0009, HNL-Q0015 and HNL-Q0016 gain; no new claim. Tested by the closure review, which took 95 out of the occasions of HNL-R0075 (`V11/C-62`) |
| HNL-CH-020 | 2026-12-29 | V12 reconciliation | Test rows for HNL-C0003, HNL-C0004, HNL-C0005 and HNL-C0017; HNL-R0077 to HNL-R0080; HNL-Q0009, HNL-Q0015 and HNL-Q0016 gain; HNL-C0017 receives a limit; no new claim. Tested by the closure review, which corrected the list of admissions in HNL-R0077 and the page description in the test row of HNL-C0017, and added a second line on HNL-Q0013 (`V12/C-72`, `V12/C-73`, `V12/C-82`) |
| HNL-CH-021 | 2026-12-29 | V13 reconciliation | Test rows for HNL-C0003, HNL-C0004, HNL-C0015 and HNL-C0017; HNL-R0081 to HNL-R0084; the falsifier of HNL-C0003 is met by 112 and the claim is restated as a tendency with a new falsifier; the result of chapter 61 in the case table of HNL-C0015 is corrected; HNL-Q0009, HNL-Q0015 and HNL-Q0016 gain; no new claim. Tested by the closure review, which added a sentence to the falsifier in HNL-R0081 and corrected the test row and the case row of 115 (`V13/C-70`, `V13/C-79`) |

## Volume blocks

The block of each volume, headed `## VNN records`, is inserted below when the volume is entered, in the order of the volumes and with its witness stated once.

## V11 records

Witness for bare locators in this section: HNL-JP-V11-W01. Locators of other volumes are written out. Dispositions are in the [V11 checkpoint](checkpoints/HNL_V11_CHECKPOINT.md), arguments in the [V11 deep reading](readings/HNL_V11_DEEP_READING.md). V11 enters no new claim.

### V11 tests

| Claim | For, in V11 | Best counterexample in V11 | Decision |
|---|---|---|---|
| HNL-C0003 | 93, firm: he tells the master what he supposes about him, is corrected and answers 「え?」 ("Eh?", i0052 P6–P8). 92, less clear: two colleagues had no affair (i0036 P5), and he says nothing to them, but he never addresses them in the chapter | 92: he runs to tell Kawaguchi the truth (i0036 P6). That corrects a story and not a person's idea of what he thought | REVISE, count (HNL-R0073). Falsifier not met. Not counted: 91, two strangers never addressed; 95 (i0086 P4–P6), where he does not find out; 97, a question to himself about a woman whom he never addresses (i0120 P3–P4); 98, where his surprise is a question (i0135 P4); 99, where nothing shows him wrong |
| HNL-C0004 | 95: 「そういう風にすくって食べるもんじゃない」 ("it is not something you scoop up and eat like that", i0082 P5), unasked, to Kawaguchi | 99: he recommends packed lunches in general (i0153 P6), but after a question and in order to hide his own | PRESERVE with new totals (HNL-R0074). To others he volunteers none; a longer talk is shown only in 93, where his proposal concerns one shop (i0053 P6). 92 and 99 show juniors too briefly to enter the base |
| HNL-C0015 | none firm | 98: what he wants for the next generation he tells the client openly (i0138 P1–P2); no food is given | PRESERVE (HNL-R0075), the first volume of five without a firm case. Looked at: the drinks of 92, whose occasion he says (i0035 P1); the lesson of 95, which says how to eat and not what the meal is for (i0082 P5; at i0078 P4 he names only the source of his skill); the cards of 94, which are no food; the spoon of 97, a wish that he fulfils without a printed effect on her (i0112 P2); the treat of 99, which stops a question (i0154 P6) |
| HNL-C0017 | 97: the opened briefcase recalls a matter for the department head, and he writes the note with the untouched plate before him (i0116 P1–P3). Weaker, the spoon: he asks as soon as he remembers, before the food comes (i0112 P1–P2) | 96: whether he goes home early after the call is not shown (i0104 P6) | REVISE (HNL-R0076). Falsifier not met |

HNL-C0005 has no case: Misae asks for help and for a favour, never for the reason of his conduct or mood (i0104 P6, i0122 P1). That he does not ask her about the shrinking lunches lies outside the wording of the claim.

Case rows for HNL-C0003, in continuation of the [table above](#cases):

| Chapter | What he believed | How he learns | What he says or does then |
|---|---|---|---|
| 93 | the master is against his son's new dishes | he says so himself (i0052 P6) | 「え?」 ("Eh?", P7); asks whether the son has been told (i0053 P2) |
| 92, less clear | two colleagues have an affair | he overhears what they quarrelled about (i0036 P3–P5) | nothing to them; runs to correct what he told Kawaguchi (P6) |

Of the claims closed to routine testing none is reopened. For HNL-C0001 one sentence comes near: 「ここから楽しむのが野原流!!」 ("enjoying it from here on is the Nohara style!!", i0016 P1) presents a manner as already his. It settles no choice, since he had picked out the knife and fork before (i0016 P6).

### V11 revisions

| Revision | Claim | Date | Predecessor | Old formulation | Transition | New formulation | Horizon | Reason | Affected | Live alternative |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-R0073 | HNL-C0003, with HNL-C0018 | 2026-12-29 | wording in force [above](#claims-tested-in-every-volume) | "Through V10 this happens with somebody whom he could tell in thirteen chapters (21, 28, 35, 36, 61, 65, 68, 74, 75, 82, 84, 86, 89; less clearly 31, 73, 79 and 83), and he says so in none" | REVISE; one chapter added, one less clear | Through V11 this happens with somebody whom he could tell in fourteen chapters (21, 28, 35, 36, 61, 65, 68, 74, 75, 82, 84, 86, 89, 93; less clearly 31, 73, 79, 83 and 92), and he says so in none. The other sentences stand | V01 to V11 | `V11/C-04`, `V11/C-33`: by the precedent of 65 a mistake that was spoken to the person's face counts when he does not own it | HNL-K-0070; HNL-D-0118 | Politeness, and a comic page that ends on the shock; in 93 the talk moves on at once to the son |
| HNL-R0074 | HNL-C0004 | 2026-12-29 | wording in force [above](#claims-tested-in-every-volume) | eleven of eighteen chapters with a junior in extended company, ten of the eleven with Kawaguchi; about seventeen chapters with somebody else | PRESERVE; totals and horizon | Of his own accord Hiroshi voices a general norm mostly to juniors at work: in twelve of the nineteen chapters with a junior in extended company (7, 20, 32, 33, 36, 37, 41, 45, 58, 72, 84, 95; not in 13, 21, 47, 69, 76, 78 and 90). In eleven of the twelve the junior is Kawaguchi. In about eighteen chapters, 93 among them, he spends a meal or a longer talk with somebody else, and he volunteers a norm in one of them, 85. The other sentences stand | V01 to V11 | `V11/C-06`, `V11/C-34`: a rule for eating one kind of dish counts, as it did in 20, 32 and 45 | HNL-D-0112, HNL-SP-0056 | Ordinary manners between ranks |
| HNL-R0075 | HNL-C0015, with HNL-C0021 | 2026-12-29 | wording in force [above](#claims-tested-in-every-volume) | purposes said: a reward, a reprimand, a lesson, a promise or a dish to be shared (13, 20, 45, 86, 90) | PRESERVE; occasions and horizon | The first sentences stand, with no firm case added. What a meal is for he does say when it is a reward, a reprimand, a lesson, a promise, a dish to be shared or a celebration (13, 20, 45, 86, 90, 92) | V01 to V11 | `V11/C-08`, `V11/C-36`, `V11/C-45`, `V11/C-62` | HNL-D-0112, HNL-D-0114 | Tact; the form |
| HNL-R0076 | HNL-C0017 | 2026-12-29 | wording in force [above](#claims-tested-in-every-volume) | "(4, 26, 41, 64, 80 and 82; in 19 after emptying his bowl at full speed; 40 ends before any answer is shown)" | REVISE; one chapter added | "(4, 26, 41, 64, 80, 82 and 97; in 19 after emptying his bowl at full speed; 40 ends before any answer is shown)". Three chapters now set the duty against food that is still before him, 19, 80 and 97 | V01 to V11 | `V11/C-07`; the note of 97 costs a minute, and the lunch had not caused the forgetting, so that the trait stays low | HNL-M-0097 | A pretext that happens to turn into an errand |

Status and confidence of all claims are unchanged. The falsifiers stand as printed.

### V11 questions

| Question | What V11 adds | Disposition |
|---|---|---|
| HNL-Q0009, whether he says that a kindness or a mistake concerns somebody present, and what that person makes of it | Mistake: 92, unknown to the two; 93, spoken to the master and corrected by him, without a word from Hiroshi that he was wrong (i0052 P6–P7). Kindness: 94, understood by the announcer, who bows (i0069 P1–P2); 96, for which he is thanked and which he disclaims (i0103 P4–i0104 P1); 98, thanks for a photograph (i0136 P2); 99, a treat called out as an order, without its reason (i0154 P6) | OPEN. Gains. Where he helps strangers they thank him. Where he was wrong about somebody he does not say so |
| HNL-Q0015, promises and unfinished matters | The soba is missed again (i0045 P2, i0054 P4). New: the false story of 92, the second quarrel of the shop, the document of 95, the two fathers in his house, the spoon, the end of the packed lunches | OPEN. Gains; no older matter is settled |
| HNL-Q0016, what has changed on each side | 93: both refer to earlier visits; the master now confides in him, the shop has got a new look, new prices and the word DINING on its board, and has given them up a month later, and Hiroshi has changed least (i0039 P2–P3, i0042 P4–P6, i0051 P1–P2). 97: Haruka remembers, and he does not. 99 presupposes the convenience store of 92 (i0146 P1) | OPEN. Gains. Against it: Kawaguchi, in three chapters, never refers to 84 or 90, and in 99 not to the story of 92 |

## V12 records

Witness for bare locators in this section: HNL-JP-V12-W01. Locators of other volumes are written out. Dispositions are in the [V12 checkpoint](checkpoints/HNL_V12_CHECKPOINT.md), arguments in the [V12 deep reading](readings/HNL_V12_DEEP_READING.md). V12 enters no new claim.

### V12 tests

| Claim | For, in V12 | Best counterexample in V12 | Decision |
|---|---|---|---|
| HNL-C0003 | 101, firm: he sees himself making the chef happy (i0034 P5), goes on (i0035), learns that he is barred (i0036 P4) and apologises for what he did, not for what he had thought of the man (P5) | 107: 「川口 おまえの言ってた「元気をもらう」って意味がわかったよ」 ("Kawaguchi, now I understand what you meant by 'getting energy'", i0137 P7). He had misjudged a shop and not a person, and the judgement itself he reverses only in thought (i0138 P1) | REVISE, count and one phrase (HNL-R0077). Falsifier not met. Not counted: 103, where his belief that nobody can roll sushi is never corrected (i0061 P6, i0063 P1), and Haruka's error in 106, which is hers |
| HNL-C0004 | 107, less clearly: 「サラリーマンが昼メシを食うのに適切な場所とは思えないな」 ("I can't see this as a suitable place for a salaried worker to eat lunch", i0125 P1), unasked, to Kawaguchi; a judgement on one shop by a general standard | 105: two general sentences to students whom he does not know (i0103 P4, i0104 P1). Both answer questions | REVISE, totals and one verb (HNL-R0078). Falsifier not met. Looked at: the order to eat cucumber as well (i0070 P5), which concerns one meal |
| HNL-C0005 | 103: he asks for the dish of the noon, and when she wants to know why, he says 「すまんなみさえちょっとな」 ("Sorry, Misae. It's just... you know", i0070 P2) | 105 and 107, outside the marriage: a colleague is put off in the same way (i0090 P3–P4), and Kawaguchi, who asks, is told exactly why he weeps (i0136 P2–P3). Evasion does not belong to the marriage alone | REVISE, one chapter added to both halves (HNL-R0079). In 108 she asks nothing (i0139 P2) |
| HNL-C0017 | 108, in part: startled by the hour he stops reading at once and leaves (i0153 P7, i0154 P1) | 108: after waking he takes up manga, which might give him a hint (i0153 P4–P5); in the evening he names the plan and goes to a golf range, where he forgets it (i0154 P1–P4) | REVISE by a limit (HNL-R0080). The best counterexample so far. Falsifier not met: the meal is over, and he does not mean to put the plan off |

HNL-C0015 has no firm case, in the second volume of the five. The menu of 101, the president's party, the melon bread of 106 and the treat of 107, which is a lost wager, were looked at; in none does a printed line give the food an effect on somebody that he keeps from that person. An old man in 100 does the opposite and names his present and its purpose (i0012 P4).

Case row for HNL-C0003, in continuation of the [table above](#cases):

| Chapter | What he believed | How he learns | What he says or does then |
|---|---|---|---|
| 101 | the chef is pleased with every proposal | Tamachi tells him that the chef has barred him (i0036 P3–P4) | 「本当に申し訳ありませんでした!!」 ("I am truly sorry!!", P5), for the advice; nothing about his belief |

Of the claims closed to routine testing none is reopened. For HNL-C0001 one sentence is noted: he states a habit, tempura before soba, and sets it aside in order to compare the soba (i0083 P2), beside the manner that he announced in 91 (V11 i0016 P1). Neither shows a rule deciding a choice.

### V12 revisions

| Revision | Claim | Date | Predecessor | Old formulation | Transition | New formulation | Horizon | Reason | Affected | Live alternative |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-R0077 | HNL-C0003, with HNL-C0018 | 2026-12-29 | HNL-R0073 | fourteen chapters; "He does admit a fixed idea about food (32), that he had not read a paper to the end (41) and that he had failed to notice something that does the other person credit (61)" | REVISE; one chapter added; apologies for his own conduct named beside the admissions | Through V12 this happens with somebody whom he could tell in fifteen chapters (21, 28, 35, 36, 61, 65, 68, 74, 75, 82, 84, 86, 89, 93, 101; less clearly 31, 73, 79, 83 and 92), and he says so in none. He does admit a fixed idea about food (32), that he had not read a paper to the end (41) and that he had failed to notice something that does the other person credit (61), and he apologises for faults in his own conduct, as in 80, 85, 101 and 103. The first sentence stands | V01 to V12 | `V12/C-03`, `V12/C-46`, `V12/C-47`: an apology for an act is not an admission of a belief; 107 joins V07 i0111 P7 as counterevidence. `V12/C-72`: apologies for his own conduct are older than V12 (V09 i0138 P5, V10 i0069 P4) | HNL-K-0079, HNL-K-0083 | Politeness, and a comic page that ends on the shock |
| HNL-R0078 | HNL-C0004 | 2026-12-29 | HNL-R0074 | twelve of nineteen chapters with a junior, eleven of them with Kawaguchi; about eighteen with somebody else; "To staff, strangers and his family he states none" | REVISE; totals, and "states" becomes "volunteers" | Of his own accord Hiroshi voices a general norm mostly to juniors at work: in thirteen of the twenty chapters with a junior in extended company (7, 20, 32, 33, 36, 37, 41, 45, 58, 72, 84, 95; less clearly 107; not in 13, 21, 47, 69, 76, 78 and 90). In twelve of the thirteen the junior is Kawaguchi. In about twenty chapters, 101 and 105 among them, he spends a meal or a longer talk with somebody else, and he volunteers a norm in one of them, 85. Dared or asked, he states one in 69 and 105 and, less clearly, in 68 and 78. To staff, strangers and his family he volunteers none | V01 to V12 | `V12/C-58`: the students are strangers, and he states two norms to them when they ask | HNL-SP-0067, HNL-D-0129 | Ordinary manners between ranks; before the students, the part of a firm's representative |
| HNL-R0079 | HNL-C0005 | 2026-12-29 | wording in force [above](#claims-tested-in-every-volume) | "what a lunch has woken in him, but not what woke it (6, 18, 45)"; "he stammers in 3 and 80, evades in 18" | REVISE; one chapter added to both sentences | The marriage shows attachment on both sides. Hiroshi lets Misae share what a lunch has woken in him, but not what woke it (6, 18, 45, 103). When she asks what he is doing or what is the matter with him, he is not shown telling her the true reason: he stammers in 3 and 80, evades in 18 and 103, is not shown answering in 40, uses a word that she cannot follow in 29 and tells an untruth in 66 | V01 to V12 | `V12/C-14`; the wish for the dish is the lunch come home, and her question asks for its reason | HNL-K-0080, HNL-D-0131 | Consideration, since the truth would set her table beside a president's; a habit that he has with colleagues as well |
| HNL-R0080 | HNL-C0017 | 2026-12-29 | HNL-R0076 | "When something recalls to Hiroshi a person or a duty that has slipped his mind over a lunch or an outing, he turns to it at once and does not first draw out his pleasure" | REVISE; a limit added | When something recalls to Hiroshi a person, or a duty that a single act can settle, that has slipped his mind over a lunch or an outing, he turns to it at once and does not first draw out his pleasure (4, 26, 41, 64, 80, 82 and 97; in 19 after emptying his bowl at full speed; 40 ends before any answer is shown). A task that asks for thought he takes up in word and loses again in the next pastime (108). That he forgets, or that he keeps such things in mind, is no rule: both occur | V01 to V12 | `V12/C-07`, `V12/C-55`: 108 is the first chapter in which the duty cannot be done by one act, and he turns to another pleasure in its name, twice | HNL-E-0118, HNL-M-0108 | He believes that ideas come unforced (i0147 P4), so that manga and golf are honest attempts |

Status and confidence of the four claims are unchanged. The falsifiers of HNL-C0003 and HNL-C0005 stand as printed, as does that of HNL-C0004, whose last clause already asked for a norm that is volunteered. That of HNL-C0017 applies to the matters named in the new wording.

### V12 questions

| Question | What V12 adds | Disposition |
|---|---|---|
| HNL-Q0009, whether he says that a kindness or a mistake concerns somebody present, and what that person makes of it | Mistake: 101, an apology for the advice, accepted with reserve (i0036 P5); 103, a fault named at once before the hosts, whose answer is not shown (i0069 P6); 106, a stranger startled without an apology (i0122 P4). Kindness: 104, sympathy spoken to the manager, who answers with the whole story (i0088 P1–P4). Motives kept back: 103 (i0070 P2), 105 (i0090 P4), 107 (i0127 P2–P4). The song of 100 is praised by men whom he does not hear (i0020 P3) | OPEN. Gains. Where he has done something wrong and it is put to him he says so aloud; what he had thought, or what moved him, he keeps back more often |
| HNL-Q0015, promises and unfinished matters | 104: he keeps the resolve to come again (i0086 P5, i0087 P2). New: the lost project of 100, the ban of 101, the president's opinion, the second bowl of 104, the pass and the ordering mistake of 105, the twelve thousand yen, the plan of 108 | OPEN. Gains. Of the older matters none is settled, among them the two fathers of 96 and the packed lunches of 99 |
| HNL-Q0016, what has changed on each side | 101 presupposes 65, by a printed note (i0033 P1). 104: the manager remembers a guest of the trial days (i0088 P2). 106: Haruka speaks of a man who "always" turns up (i0113 P4), and he knows nothing | OPEN. Gains. Against it: Kawaguchi refers to no earlier lunch in 100 or 107, although the latter resembles 90 |

HNL-Q0013, whether his standards are framed by gender, stays parked and receives two lines. In 104 Hiroshi himself thinks that ribbon and voice make the robot look like a girl (i0079 P3), a remark on appearance and no standard. In 100 an old man says of the song through the wall 「男だね〜」 ("What a man!", i0020 P3). The standard there is the listener's and not Hiroshi's.

## V13 records

Witness for bare locators in this section: HNL-JP-V13-W01. Locators of other volumes are written out. Dispositions are in the [V13 checkpoint](checkpoints/HNL_V13_CHECKPOINT.md), arguments in the [V13 deep reading](readings/HNL_V13_DEEP_READING.md). V13 enters no new claim.

### V13 tests

| Claim | For, in V13 | Best counterexample in V13 | Decision |
|---|---|---|---|
| HNL-C0003 | 115, firm: he thinks Mao's challenge reckless for "so slight a woman" (i0113 P1); she guesses it, does not wait for an answer, and her photograph refutes him (P2–P6); he shows surprise and praises her (i0114 P1–P2). 117, firm: he believes that the owner is watching for an offence (i0146 P3), learns why the man looks (i0154 P3) and gives thanks for the meal (P5) | 112: he takes the driver's wife for a small daughter and his mother for a wife (i0059 P2, P5), asks after the daughter, is corrected twice and says aloud 「いやぁ〜〜〜勘違いしてましたぁ〜〜〜!!」 ("Well, I had it all wrong!!", i0070 P6) | **Falsifier met.** REVISE to a tendency, with a new falsifier (HNL-R0081). Not counted: 109, where his fear of the guests is first called unfounded after he has left (i0020 P3–P4); the four men of 112, whom he never addresses; the driver's face (i0056 P4), on which nothing corrects him; 116, where the error is Haruka's |
| HNL-C0004 | none: Kawaguchi is seen in 110 for one unanswered sentence, too briefly for the base | 112: to ring one's family is 「とてもいいこと」 ("a very good thing", i0060 P2). He praises what the driver does and states no rule | PRESERVE with new totals (HNL-R0082). Falsifier not met. 112, 113 and 115 join the chapters with somebody else; he volunteers no norm in them |
| HNL-C0015 | none firm | 111, looked at: by the caption he humours Misae with the offer to buy eggs (i0054 P6). The thing offered replaces what he has eaten, and he has just said so | PRESERVE (HNL-R0084), the third volume of the five without a firm case. 113 is the sequel of 61: thanked for that lunch, he does not say what it was for (i0083 P3) |
| HNL-C0017 | 115, less clear: the business has slipped his mind; Mao takes it up, he thinks so (i0116 P3–P4), and it is settled in two panels (P5–P6) | the same: no food had come yet, so that he had no pleasure to give up, and it is Mao who keeps to the subject | REVISE, one less clear chapter added (HNL-R0083). Falsifier not met |

HNL-C0005 has no case. In 111 Misae asks nothing, and he names himself as the cause unasked (i0054 P6).

Case rows for HNL-C0003, in continuation of the [table above](#cases):

| Chapter | What he believed | How he learns | What he says or does then |
|---|---|---|---|
| 112 | the driver was talking to a small daughter and a wife (i0059 P2, P5) | Ōgata laughs and names his wife and his mother (i0070 P4, P6) | first 「あ…そうだったんですか」 ("Oh... so that's how it was", P5), then the admission (P6); his dismay at the baby talk stays a thought |
| 115 | the challenge is impossible for Mao (i0113 P1) | she guesses the thought (P2), says at once that it is all right and shows her photograph (P3–P6) | surprise and praise (i0114 P1–P2); not that he had thought it of her |
| 117 | the owner is watching him for some offence (i0146 P3) | he says that he likes to see his guests' happy faces (i0154 P3) | understands in thought (P4); aloud thanks for the meal (P5) |

Correction to the case row of 61 for HNL-C0015 [above](#cases). The result given there, "helped by something else", is too narrow. The wrestler himself says in 113 that meeting Hiroshi let him go on (i0082 P2), and names the discovery about intervals besides (P3). The result now reads: helped, by his own later account through the meeting, and by a discovery about eating that was no part of the plan.

Of the claims closed to routine testing none is reopened. For HNL-C0010 the thanks of 113 were looked at: no printed thought had asked for them. The description of HNL-C0022 holds in all three cases of HNL-C0003, since each time the other person says or shows the thing itself.

### V13 revisions

| Revision | Claim | Date | Predecessor | Old formulation | Transition | New formulation | Horizon | Reason | Affected | Live alternative |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-R0081 | HNL-C0003, with HNL-C0018 | 2026-12-29 | HNL-R0077 | "he does not tell that person that he was mistaken. Through V12 this happens with somebody whom he could tell in fifteen chapters ... and he says so in none". Falsifier: "One page on which he tells a person that a belief about him or her, printed before or acted on, was wrong" | REVISE; the falsifier is met (i0070 P6), and a rule without exception becomes a tendency; three chapters added | When Hiroshi has taken somebody for something that he or she is not, or has misjudged what that person feels or intends, and finds it out, he mostly does not tell that person that he was mistaken. Through V13 this happens with somebody whom he could tell in eighteen chapters (21, 28, 35, 36, 61, 65, 68, 74, 75, 82, 84, 86, 89, 93, 101, 112, 115 and 117; less clearly 31, 73, 79, 83 and 92). He says so in one, 112, about the family of a driver, after the driver has corrected him twice. He does admit a fixed idea about food (32), that he had not read a paper to the end (41) and that he had failed to notice something that does the other person credit (61), and he apologises for faults in his own conduct, as in 80, 85, 101 and 103. New falsifier: a volume in which he tells the person in at least as many such chapters as he does not, with at least two in which he does. One further page on which he tells such a person does not meet this falsifier, but it ends the statement that he does so only in 112, and the count is then restated | V01 to V13 | `V13/C-04`, `V13/C-05`, `V13/C-06`: the supposition was printed and acted on, and he owns it to the man concerned. The restated claim is weaker than the old one and is not the same claim preserved | HNL-E-0120, HNL-K-0086, HNL-K-0088, HNL-K-0090 | Politeness, and a comic page that ends on the shock; for 112, that the driver's laugh had left little to confess |
| HNL-R0082 | HNL-C0004 | 2026-12-29 | HNL-R0078 | "In about twenty chapters, 101 and 105 among them, he spends a meal or a longer talk with somebody else" | PRESERVE; totals and horizon | Of his own accord Hiroshi voices a general norm mostly to juniors at work: in thirteen of the twenty chapters with a junior in extended company (7, 20, 32, 33, 36, 37, 41, 45, 58, 72, 84, 95; less clearly 107; not in 13, 21, 47, 69, 76, 78 and 90). In twelve of the thirteen the junior is Kawaguchi, the exception being Wakai in 36, so that rank and this one bond cannot be separated. In about twenty-three chapters he spends a meal or a longer talk with somebody else (22, 47, 57, 61, 65, 68, 69, 70, 74, 75, 77, 79, 83, 85, 86, 87, 89, 93, 101, 105, 112, 113, 115; 103 stands at the edge), and he volunteers a norm in one of them, 85, where he excuses himself for his talk. Dared or asked, he states one in 69 and 105 and, less clearly, in 68 and 78. To staff, strangers and his family he volunteers none | V01 to V13 | `V13/C-07`; `V13/C-46` | HNL-SP-0067 | Ordinary manners between ranks |
| HNL-R0083 | HNL-C0017 | 2026-12-29 | HNL-R0080 | "(4, 26, 41, 64, 80, 82 and 97; in 19 after emptying his bowl at full speed; 40 ends before any answer is shown)" | REVISE; one less clear chapter added | When something recalls to Hiroshi a person, or a duty that a single act can settle, that has slipped his mind over a lunch or an outing, he turns to it at once and does not first draw out his pleasure (4, 26, 41, 64, 80, 82 and 97; less clearly 115; in 19 after emptying his bowl at full speed; 40 ends before any answer is shown). A task that asks for thought he takes up in word and loses again in the next pastime (108). That he forgets, or that he keeps such things in mind, is no rule: both occur | V01 to V13 | `V13/C-46`: the matter is settled at once, but another person keeps to it and nothing has to be given up | HNL-M-0115 | He follows the partner's lead, as at every step of that lunch |
| HNL-R0084 | HNL-C0015, with HNL-C0021 | 2026-12-29 | HNL-R0075 | case row of 61: "helped by something else" | PRESERVE; the wording of the claim stands; one result corrected | Unchanged. No firm case in V11, V12 or V13 | V01 to V13 | `V13/C-12`: the wrestler's own account, in a chapter whose printed note refers to 61 | HNL-E-0121, HNL-K-0087 | Gratitude enlarges the share of one lunch: 「すべて」 ("all", i0083 P3) |

HNL-C0003 is SUPPORTED as a tendency; the observation is HIGH, the trait MODERATE. Status and confidence of the other claims are unchanged, and their falsifiers stand as printed.

### V13 questions

| Question | What V13 adds | Disposition |
|---|---|---|
| HNL-Q0009, whether he says that a kindness or a mistake concerns somebody present, and what that person makes of it | Mistake: 112, admitted to the driver (i0070 P6), whose answer is not shown; 111, admitted at once and made good (i0054 P6); 115 and 117, passed over. Kindness: 113, thanked for the lunch of 61 he disclaims it (i0083 P3); 110, an apology that is only thought (i0022 P6) | OPEN. Gains. The first misjudgement of a person that he owns to that person. Mao and Akushion draw false or partial conclusions from what he leaves out |
| HNL-Q0015, promises and unfinished matters | 113: the crisis of 61 returns as settled. New: a second lunch with Mao that he did not take in, the weekend visit to the dinosaur restaurant, the Mongolian restaurant not reached, the eggs, two resolves to come again (109, 117) | OPEN. Gains. Of the older matters only that of 61 is settled |
| HNL-Q0016, what has changed on each side | 113 presupposes 61 by a printed note (i0073 P3): the wrestler has a career behind him, a shop and a wife, and Hiroshi has changed least (i0079 P7, i0082–i0083). 116: Haruka knows him at once (i0127 P5), and he does not know her. 111 recalls the scolding of 80 and acts on it (i0053 P5) | OPEN. Gains. Against it: nothing in 110 refers to an earlier lunch with Kawaguchi, and nothing in 116 to Haruka's hope or regret |

HNL-Q0013, whether his standards are framed by gender, stays parked and receives one line. In 115 he finds that Mao 「若いのにしっかりした印象で」 ("gives an impression of steadiness though she is young", i0107 P2), and he measures the challenge by the slightness of a woman (i0113 P1).
