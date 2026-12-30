---
artifact_id: "HNL_HARUKA_VALIDATION"
artifact_type: character_reconstruction_validation
status: draft_noncurrent
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
supersedes: []
superseded_by: []
subject: "Haruka Shisugi (四杉 遥)"
analysis_subject_id: null
state: "Haruka@V14"
continuity: "野原ひろし 昼メシの流儀, manga, Japanese edition"
source_boundary: "model: HNL-JP-V01-W01 through HNL-JP-V14-W01, without chapters 56, 78, 81 and 122; test: HNL-JP-V15-W01 (chapters 127 to 135) and the withheld chapters 56, 78, 81 and 122"
temporal_boundary: "model written from chapters 1 to 126, without chapters 56, 78, 81 and 122, for her state after chapter 125; tested on chapters 127 to 135, which follow this evidence, and on the four withheld chapters, which lie inside its span and before that state"
basis_commit: "41ac20b7ff75f82b2f27e874fd35d4e1a796ee95"
model_version: "1.0"
inspection_lanes: ["project records (chapter readings of the thirteen test chapters)", "page images, single pages, opened by the writer and the checker of the situations and by the judges"]
excluded_evidence: "the parent work and adaptations; for the author of the answers also every reading and page of the thirteen test chapters"
---

# Haruka — Validation

## 1. Result

**The model of Haruka is no better than the routine expectation at predicting what she does.** It was tested on 13 situations from chapters that its author had not read, 6 from chapters 127 to 135 and 7 from four withheld earlier chapters. A second set of answers came from a reader who knew only a one-page description of the series, with one sentence about Haruka; these answers are the routine expectation. In 2 of the 13 situations both said the same in substance. In the other 11 the model was right three times, partly right twice and wrong five times; the routine was right three times, partly right five times and wrong once. The remaining verdicts are explained below. The model had the better verdict three times, the routine five times, and once the verdict was the same. In chapters 127 to 135 alone the model was better once, the routine twice, and one verdict was the same; in the withheld chapters the model was better twice, the routine three times. In the prediction register, written before the test, no prediction succeeded where the routine expectation stated there would have failed.

Haruka Shisugi (四杉 遥) is a student who works part-time in restaurants in the manga 野原ひろし 昼メシの流儀 (*Style of Hiroshi Nohara's Lunch*). Hiroshi Nohara (野原ひろし), an office worker and the main figure, comes by chance into almost every place where she works. She believes that he comes because of her; he never recognises her. "He" without a name is Hiroshi below. The [operational model](HNL_HARUKA_MODEL.md), version 1.0, describes her by eleven rules, HAR-R01 to HAR-R11. The [prediction register](HNL_HARUKA_PREDICTION_REGISTER.md) derives fifteen predictions from them. The occasions behind the rules stand in the [evidence map](HNL_HARUKA_EVIDENCE_MAP.md). None of these files was changed for the test.

### Counts

13 situations, by verdict:

| Chapters | Answers | situations | supported | partly | contradicted | confounded | unresolved | no opportunity |
|---|---|---|---|---|---|---|---|---|
| V15 | model | 6 | 1 | 1 | 3 | 0 | 0 | 1 |
| V15 | routine | 6 | 1 | 2 | 1 | 0 | 1 | 1 |
| withheld four | model | 7 | 2 | 1 | 2 | 1 | 0 | 1 |
| withheld four | routine | 7 | 2 | 3 | 0 | 1 | 0 | 1 |
| together | model | 13 | 3 | 2 | 5 | 1 | 0 | 2 |
| together | routine | 13 | 3 | 5 | 1 | 1 | 1 | 2 |

*Confounded* means that the description spoiled the test for both answers; this is situation HAR-S11 of section 4. *Unresolved* means that the page does not settle the point; this is the answer of the routine to HAR-S06. Neither pair can be compared by its verdicts.

The 2 situations without opportunity, by the verdict in brackets. The two answers to a situation never differ in it:

| Chapters | situations without opportunity | both supported | both partly | both contradicted |
|---|---|---|---|---|
| V15 | 1 | 1 | 0 | 0 |
| withheld four | 1 | 1 | 0 | 0 |
| together | 2 | 2 | 0 | 0 |

The 11 situations with opportunity, compared pair by pair:

| Chapters | situations with opportunity | model better | routine better | same verdict | not comparable | sign test |
|---|---|---|---|---|---|---|
| V15 | 5 | 1 | 2 | 1 | 1 | 1.00 |
| withheld four | 6 | 2 | 3 | 0 | 1 | 1.00 |
| together | 11 | 3 | 5 | 1 | 2 | 0.73 |

All 13 situations, by the answer that is nearer to the page:

| Chapters | situations | model nearer | routine nearer | equal | sign test |
|---|---|---|---|---|---|
| V15 | 6 | 3 | 3 | 0 | 1.00 |
| withheld four | 7 | 3 | 3 | 1 | 1.00 |
| together | 13 | 6 | 6 | 1 | 1.00 |

**What chance would do.** The verdicts separate the two sides three times in favour of the model and five times in favour of the routine. A coin gives a split at least as uneven in 0.73 of all series of this length. A sign test below 0.05 would have needed a split of 8 to 0. The nearer answer was the model's as often as the routine's. Nothing here shows that the model is better, and the counts are too small to show that it is worse.

## 2. What was tested and how

**The chapters.** Chapters 127 to 135 form the fifteenth volume, called V15 below. They follow the evidence of the model. Chapters 56, 78, 81 and 122 lie inside its span and had been withheld from the author. Haruka appears in one chapter of each group: in chapter 132 of V15 and in chapter 81, from the ninth volume.

**The situations.** One session read the project's readings of these chapters and wrote a situation for every point at which Haruka had a real choice: what she knows at that moment, who is present, what was said last, and one question. The same session wrote the key, which says what the page shows and where. A second reader checked descriptions and key in four rounds before use. The 13 situations came to the authors of the answers in three batches, of four, five and four.

**The frame.** The test was carried out together with those of two other people of the manga, on 62 situations in all. Where this file counts page images opened by a role, the number is for all 62.

**The answers.** Every situation was answered twice. The first set is the model's. The second set is the *routine expectation*, called "routine" in the tables. It was written by a session that knew only a one-page description of the series and answered from the routine of such a series, the job, good manners and common sense. Both sets have the same form: the predicted response, what it excludes, its grounds, a confidence (HIGH, MODERATE or LOW) and a distance. Distance says how far the situation lies from what the source describes: D0 is a situation that the source describes, D1 a close variant, D2 a new situation in the same world. The situations came in batches, because a later one can tell how an earlier one ended. No answer was changed after a later batch had been opened, and neither set contains an abstention.

**The judges.** The two answers to a situation were placed side by side in random order, without their grounds and their confidence. Two judges worked separately. Neither was told which answer came from the model. A third session, the adjudicator, settled the points on which they differed, again without being told. Each of the three opened fourteen page images.

**The verdicts.** *Supported* means that the central response happens as predicted. *Partly* means that one essential part is right and another is wrong or missing. *Contradicted* means that something incompatible with the prediction happens. *No opportunity* is given to a pair of answers that say the same in substance: the outcome cannot tell the model from the routine. The verdict that such answers would otherwise have stands in brackets and is counted separately. *Nearer* names the answer that comes closer to the page, also where both have the same verdict.

**The sign test.** It takes only the situations in which one side is ahead and asks how often tossing a coin would give a split at least as uneven. A value of 1.00 means always, a value of 0.05 means one time in twenty.

**Agreement of the judges.** Each situation has two answers and therefore two verdicts.

| Chapters | same verdict | same verdict, verdicts in brackets counted | same choice of the nearer answer | situations with any difference |
|---|---|---|---|---|
| V15 | 10 of 12 answers | 10 of 12 answers | 5 of 6 situations | 1 |
| withheld four | 14 of 14 answers | 14 of 14 answers | 7 of 7 situations | 0 |
| together | 24 of 26 answers | 24 of 26 answers | 12 of 13 situations | 1 |

The judges differed on one situation, S04: one called both answers contradicted, the other held that the outcome could not separate them. No answer was called supported by one judge and contradicted by the other. The adjudicator also corrected one point on which the judges had agreed: S11 was marked as confounded. The codes S01 to S13 stand for HAR-S01 to HAR-S13, the situations of section 4.

## 3. Exposure and separations

All steps were carried out by sessions, that is, separate runs of a language model with their own instructions and their own reading. No human reader judged the answers.

| Role | Had seen | Had not seen |
|---|---|---|
| Writer of the situations and of the key | the project's readings of the thirteen chapters, fourteen page images | the models, the registers, any answer |
| Second reader, who checked both | the same readings, twelve page images | the models, the registers, any answer |
| Author of the model's answers | the evidence of the model, the frozen model, the situations | the readings and pages of the thirteen chapters, the key, the routine answers |
| Author of the routine answers | the one-page description of the series, the same situations | the model, every reading and page, the key |
| Two judges | the situations, the key, the paired answers, readings and pages of the thirteen chapters | the models, the registers, the origin of an answer |
| Adjudicator | the same, and the verdicts of both judges | the models, the registers, the origin of an answer |
| Judge of the register | the registers, single rules of the models, the descriptions of the situations, the key, readings and pages of the thirteen chapters | both sets of answers and the verdicts on them |

**The authors.** The model's answers were written by the same session that had written the model. The routine answers for each person came from a session of their own, with the same files of situations as the author of the model. Both kinds of session disclosed general knowledge of the parent work, クレヨンしんちゃん ("Crayon Shin-chan"), and stated that they had not used it.

**What the authors of the models were given.** They worked from a copy of the project records in their state after chapter 126, before chapters 127 to 135 had been read. It held the readings of the single chapters without the four withheld ones, tables of people and of meals, and the project's claims as they stood after chapter 126. A search of all files of this copy found nothing on chapters 127 to 135. The evidence maps link to the project's own files. These have been continued since and now cover the later chapters as well. After a first list of rules had been written, each model was compared with the project's summary of its claims.

**The two groups of chapters.** They do not weigh the same. The claims in that copy had been formed with chapters 56, 78, 81 and 122 in view. Knowledge of these four chapters may therefore have reached the model indirectly. For chapters 127 to 135 no such way is known. The four chapters are the weaker evidence, and every count below keeps the two groups apart.

**The comparison with the claims, for Haruka.** The rules were drawn from the chapters of the evidence in which she appears and then compared with the project's claims about her. The model names no change that followed from it.

**What the display showed.** The author of the routine answers stated that the display at the start of the work had shown project information by itself: a project card, titles of changes, names of changed files and one-line notes. It told nothing about the scenes and was not followed up. The author of the model's answers mentioned nothing of the kind.

## 4. Results, situation by situation

The page is cited as volume, page image and panel. The readings are those of the [fifteenth](../readings/HNL_V15_DEEP_READING.md) (chapter 132) and the [ninth volume](../readings/HNL_V09_DEEP_READING.md) (chapter 81).

Chapter 132: Haruka works in a shop for Hiroshima okonomiyaki, a layered pancake with noodles. Its manager flies into a rage when anybody uses a wrong name for the dish. Chapter 81: she works in a restaurant that is furnished like a classroom and serves the school lunches of former days.

### Chapters 127 to 135

| Situation | Chapter | What has happened | The model predicts | The page shows | Verdict, model | Confidence | Verdict, routine | Nearer |
|---|---|---|---|---|---|---|---|---|
| HAR-S02 | 132 | He holds the menu for a long time and thinks hard. | She believes that the thinking concerns her and grows uneasy. She does not warn him about the name of the dish. | She fears that he will say the wrong name: 「言ってしまいそうな気がする!!」 ("I have a feeling he's going to say it!!"). She resolves to talk without a break. V15 i0093 P3–P5 | contradicted | LOW | partly | routine |
| HAR-S04 | 132 | She means to keep him from saying the wrong name. He begins: "Come to think of it, Hiroshima..." | She cuts in and goes on with the right name or with what lies on the iron plate. She does not say why. | She cuts in, but announces how the dish is eaten and a show in dialect: 「広島弁を勉強したので披露しまぁーす!」 ("I've studied the dialect, so I'll show you!"). V15 i0097 P5–P6 | contradicted | MODERATE | contradicted | model |
| HAR-S06 | 132 | Her sigh of relief falls into his sentence and turns it into the wrong name. The manager shouts at him. | She steps in at once, says that the sigh was hers and apologises. | Only a caption: she had 「ぶち苦労した」 ("an awfully hard time") calming the manager. Whether she knows that the sigh was hers is not shown. V15 i0104 P4 | partly | LOW | unresolved | model |
| HAR-S08 | 132 | Another guest begins a sentence with what sounds like the wrong name, before the manager's eyes. | She interrupts and calls the manager away. | She waits anxiously and does not step in. The guest meant something else. V15 i0090 P5, i0091 P2–P3 | contradicted | LOW | supported | routine |
| HAR-S10 | 132 | He pays. The wrong name has not been said. | She is relieved, and he seems less alarming to her. She tells nobody. | Both: 「もうあたしのことは狙ってないのかな?」 ("Maybe he isn't after me any more?"). V15 i0104 P3–P4 | supported | MODERATE | partly | model |
| HAR-S12 | 132 | He stands in the doorway of her new workplace. | She recognises him, believes that he comes because of her, serves him politely and says nothing. | She does so, but as a question: 「あたしやっぱり狙われてるの?」 ("Am I being targeted after all?"). V15 i0091 P5–P7 | no opportunity (supported) | MODERATE | no opportunity (supported) | routine |

### Chapters 56, 78, 81 and 122

| Situation | Chapter | What has happened | The model predicts | The page shows | Verdict, model | Confidence | Verdict, routine | Nearer |
|---|---|---|---|---|---|---|---|---|
| HAR-S01 | 81 | She has seen him coming and has to receive him. | Alarm in thought, an order to herself to serve him properly, a polite welcome. | 「接客はちゃんとやらなきゃ!」 ("I must serve the customers properly!"), and a cheerful welcome. V09 i0141 P2–P3 | no opportunity (supported) | MODERATE | no opportunity (supported) | model |
| HAR-S03 | 81 | He licks sugar from his fingers. | She is repelled and takes the gesture as meant for her. | 「なんだか微笑ましい」 ("it's somehow heart-warming"). V09 i0148 P7 | contradicted | LOW | partly | routine |
| HAR-S05 | 81 | At the door he calls that they should play again tomorrow. | She takes fright: he is after her. She gives a polite farewell and decides to be away tomorrow. | 「やっぱり狙われてる〜〜〜っ!!」 ("He really is after me!!"). No farewell and no plan are shown. V09 i0154 P4 | supported | MODERATE | partly | model |
| HAR-S07 | 81 | He holds a frozen mandarin to his cheek. | She is baffled and suspects a sign meant for her. She says nothing. | 「何やってんだか…」 ("What on earth is he doing..."), and silence. She does not refer it to herself. V09 i0150 P4 | partly | MODERATE | supported | routine |
| HAR-S09 | 81 | Before a match with spinning tops he stares at her without a word. | She takes the stare as aimed at her and half regrets the challenge. | She takes it for the confidence of a good player: 「私も負けない!!」 ("I won't lose either!!"). V09 i0153 P1–P2 | contradicted | LOW | supported | routine |
| HAR-S11 | 81 | He tells her that the lunch has made him a child again. | She thinks that she may have been wrong about him, thanks him and clears the tray. | She invites him to the corner with old toys and offers a voucher if he wins against her. V09 i0151 P5–P6 | confounded | LOW | confounded | equal |
| HAR-S13 | 81 | He thanks her at the door and is about to go. | She thanks him with a smile and is relieved that nothing has happened. | She does both: 「よかった!」 ("Thank goodness!"), 「結局 何もなくって」 ("In the end nothing happened"). V09 i0154 P1–P2 | supported | MODERATE | partly | model |

## 5. Where the model did better than the routine, and where worse

**Better verdict: three situations.**

- **S10 (V15).** Both answers have her relief about the forbidden name. Only the model has him seem less alarming to her.
- **S13 (withheld chapter 81).** Only the model has the relief that nothing has happened. The routine expected a better opinion of him.
- **S05 (withheld chapter 81).** Only the model has her conclude that he is after her. The routine expected her to see his innocence.

All three show her as he leaves. They follow HAR-R05, HAR-R06 and HAR-R02. HAR-R05 says, in one of its two parts, that she thinks better of him when he goes without having done what she feared. HAR-R06 says that the better opinion is lost at the next sign that she cannot explain. HAR-R02 says that she explains what he leaves unexplained by somebody he wants, mostly herself. S05 also contains a failure: the plan to be away, which the model added, is not on the page (section 7, HAR-P13).

**Worse verdict: five situations.**

- **S02 (V15).** The routine expected her to fear the wrong name. The model expected her to refer his thinking to herself.
- **S08 (V15).** The routine expected her to wait in fear. The model expected her to step in.
- **S03 (withheld chapter 81).** The routine expected a childlike impression and a shaken fear. The model expected disgust.
- **S07 (withheld chapter 81).** The routine expected bafflement and silence, without a reference to herself. The model added the suspicion.
- **S09 (withheld chapter 81).** The routine expected her to take him for an expert and to want to win. The model expected alarm.

**Nearer, with the same verdict, without opportunity or not comparable.** The model was nearer in S04 and S06 (V15) and in S01 (withheld chapter 81). The routine was nearer in S12 (V15).

**What the losses have in common.** In S02, S03, S07 and S09 the model had her refer to herself something that she could explain by a thing before her eyes: a menu, sugar, a piece of fruit, a game.

## 6. The contradictions

The model was contradicted in five situations, three in V15 and two in a withheld chapter. In S04 the routine was contradicted as well. A rule is explained where its code first appears.

**S02 (V15): the menu.** The answer rests on HAR-R02 and on HAR-R03, which says that she serves him in full and adds nothing for him. The page shows her thinking of the forbidden name (V15 i0093 P3–P5).
*For the rules:* HAR-R02 was wrongly ranked. On the page she names the object herself: 「メニューをじっくり見て考え込んでいる」 ("He is looking closely at the menu and is deep in thought", V15 i0093 P3). The model says that this rule stops as soon as she sees an object, and it records that his reading of a menu once brought only a smile. The author named this and still let the rule win, on the ground that what he is weighing stays hidden from her. The author also named the fear of the manager's rage as a rival that the model does not cover. This gap is real. HAR-R03 holds: she does not warn him.

**S03 (withheld chapter 81): the sugar.** The answer rests on HAR-R02. The author set HAR-R05 aside, because eating had never been seen to raise her opinion of him. The page shows her touched by the sight (V09 i0148 P7).
*For the rules:* HAR-R02 was wrongly ranked against its own limit, since the sugar was there to be seen. HAR-R05 is too narrow: eating can raise her opinion, at least when it looks childlike. HAR-R03 and HAR-R04, which says that she keeps him to herself, are not touched.

**S04 (V15): the interruption.** The answer rests on HAR-R10, HAR-R07 and HAR-R04. HAR-R10 says that a guest's good mood comes before her manager's frankness. HAR-R07 says that she goes beyond the service for a sad guest. The description itself hinted that she would interrupt. Only the words with which she fills the gap were judged, and these were wrong (V15 i0097 P5–P6).
*For the rules:* HAR-R10 and HAR-R04 are not touched, because no rule says what she talks about. HAR-R07 was wrongly applied, since this guest is not sad.

**S08 (V15): another guest.** The answer rests on HAR-R10. The author set HAR-R03 and HAR-R04 aside, because they concern the guest whom she fears. The page shows her waiting (V15 i0090 P5, i0091 P3).
*For the rules:* HAR-R10 is too wide. It rests on one occasion, on which she protected a sad guest. Here a guest is in danger of an outburst, and she does nothing. HAR-R03 and HAR-R04 are not touched.

**S09 (withheld chapter 81): the stare.** The answer rests on HAR-R02. The author named the visible object, the game, and let the rule win narrowly, on the ground that the stare is on her face. The page shows her thinking of the game and of winning (V09 i0153 P1–P2).
*For the rules:* HAR-R02 was wrongly ranked against its own limit, as in S02 and S03, if the game counts as an object that she sees. The other reading is given below. That she can enter a contest with spirit is not in the model.

**What the cases have in common.** In S02 and S03 HAR-R02 was placed above the limit that the model itself states for it. The same holds for S09, if the game counts as an object that she sees. The partly supported S07 is a weaker case: the fruit is in her view, but not what he means by it, and she ends without any explanation.

**A less favourable reading of HAR-R02.** The author held that in S02 and S09 the object was hidden from her. The model names what would speak against the rule: two further occasions on which the object stays hidden and her first explanation is "a thing, a task or a relative of his". In S02 she explains his long thinking by the dish, 「きっと広島お好み焼きは初めてなんだわ」 ("This must be his first Hiroshima okonomiyaki", V15 i0093 P3). In S09 she explains the stare by his confidence with the tops (V09 i0153 P2). For S09 this reading is open. For S02 the page speaks against it, since her thought begins with the menu. At most one of the two occasions is therefore given: the rule is weakened, but its own condition for giving it up is not met. Even so, the limit of the rule was not clear enough to be applied before the outcome was known. S05 speaks for the rule: there a sentence of his leads her at once to the thought that he is after her.

## 7. The register and the rules

The register states for every prediction an occasion, the predicted response and a routine expectation. This routine expectation was written by the author of the model and is not the second set of answers. "Differs" says whether the prediction departs from it: YES, PARTLY or NO. A prediction whose occasion does not occur is marked "no opportunity".

| Chapters | predictions | supported | partly | contradicted | unresolved | no opportunity |
|---|---|---|---|---|---|---|
| V15 | 15 | 2 | 0 | 0 | 0 | 13 |
| withheld four | 15 | 1 | 0 | 2 | 0 | 12 |
| together | 15 | 1 | 1 | 1 | 0 | 12 |

HAR-P14 succeeded in V15 and failed in the withheld chapters. In the row "together" it counts as partly.

| Prediction | Occasion and predicted response | V15 | Withheld four | Differs from the routine | What the pages show |
|---|---|---|---|---|---|
| HAR-P01 | He appears at a new workplace: her first thought counts his visits or takes his coming as a pursuit. | supported | supported | NO | 「あたしのバイト先にいつも現われる」 ("The one who always turns up where I work"). V15 i0091 P5–P7. The same in chapter 81, V09 i0140 P3. The routine expects the same. |
| HAR-P02 | He returns to the Italian restaurant of chapter 125: she explains it by the manager there. | no opportunity | no opportunity | PARTLY | The restaurant does not occur. |
| HAR-P03 | His attention goes to somebody else: she concludes that he is taken with that person. | no opportunity | no opportunity | PARTLY | It goes to nobody else. |
| HAR-P04 | Another man is taken with her: she does not notice it and is not afraid. | no opportunity | no opportunity | YES | No such man. |
| HAR-P05 | He says aloud why he has come: it does not calm her. | no opportunity | no opportunity | NO | He does not say it. |
| HAR-P06 | She notices an error or a flaw of his: she tells nobody. | no opportunity | no opportunity | NO | He makes none. She only fears one. |
| HAR-P07 | Somebody asks her what is wrong: she does not name him or her fear. | no opportunity | no opportunity | NO | Nobody asks. |
| HAR-P08 | A guest is plainly dejected: she tries on her own account to cheer him up. | no opportunity | no opportunity | YES | No guest of whom she thinks this. |
| HAR-P09 | A mistake of hers costs the shop something: she reports it unasked. | no opportunity | no opportunity | PARTLY | No such loss. |
| HAR-P10 | He leaves something behind or pays too much: somebody else brings it to him. | no opportunity | no opportunity | PARTLY | Neither happens. |
| HAR-P11 | She learns that he is there with his family: her next thought is milder. | no opportunity | no opportunity | YES | He comes alone. |
| HAR-P12 | He turns up at her own meal: she stays and finishes it. | no opportunity | no opportunity | NO | She is on duty in both chapters. |
| HAR-P13 | She learns when or where he will be: she plans to be away and is polite aloud. | no opportunity | contradicted | YES | He names the next day. She only takes fright and makes no plan. V09 i0154 P3–P4. She is not seen afterwards, so a later decision cannot be excluded. The routine, a last fright, was right. |
| HAR-P14 | She thinks well of him: the sentence is hedged with かも ("maybe") or an equivalent. | supported | contradicted | NO | In V15 it is hedged, のかな ("I wonder if"), i0104 P3. In chapter 81 it is not: 「なんだか微笑ましい」 ("it's somehow heart-warming"), V09 i0148 P7. That sentence may judge the sight more than the man. The routine expects nothing about the wording. |
| HAR-P15 | She watches a man absorbed in work: she thinks better of him while he is still there. | no opportunity | no opportunity | PARTLY | He is absorbed only in eating, which the register excludes, and in a game against her. |

**Against the routine.** Four predictions differ from the routine. One of them met its occasion, HAR-P13, and it failed where the routine was right. Five differ partly, and none of them met its occasion. The only prediction supported wherever its occasion came, HAR-P01, says what the routine says. HAR-P14 was supported in V15 on a point about which the routine expects nothing, and it failed in chapter 81. Neither is evidence for the model.

### Rules used and rules not tested

The verdict belongs to the whole answer and not to the single rule. Rules that an answer named and set aside are not listed here.

| Rule | In words | Used in, V15 | Used in, withheld four | Registered predictions |
|---|---|---|---|---|
| HAR-R01 | She takes his arrival as aimed at her. | S12 no opportunity (supported) | S01 no opportunity (supported) | P01 supported |
| HAR-R02 | What he leaves unexplained she explains by somebody he wants. | S02 contradicted | S01 no opportunity (supported), S03 contradicted, S05 supported, S07 partly, S09 contradicted | P02 no opportunity, P03 no opportunity, P04 no opportunity, P11 no opportunity |
| HAR-R03 | She serves in full and adds nothing for him. | S02 contradicted, S06 partly, S10 supported, S12 no opportunity (supported) | S01 no opportunity (supported), S03 contradicted, S05 supported, S07 partly, S09 contradicted, S11 confounded, S13 supported | P06 no opportunity, P09 no opportunity, P10 no opportunity, P13 contradicted |
| HAR-R04 | She keeps him to herself. | S04 contradicted, S10 supported, S12 no opportunity (supported) | S01 no opportunity (supported), S03 contradicted, S07 partly, S09 contradicted, S11 confounded, S13 supported | P06 no opportunity, P07 no opportunity, P12 no opportunity |
| HAR-R05 | She thinks better of a man absorbed in work, and of Hiroshi when nothing happens. | S10 supported | S11 confounded, S13 supported | P05 no opportunity, P15 no opportunity |
| HAR-R06 | The better opinion of him is lost at the next sign that she cannot explain, and she does not bring it to the next meeting. | S12 no opportunity (supported) | S05 supported | P01 supported |
| HAR-R07 | For a guest who is plainly sad she goes beyond the service. | S04 contradicted | – | P08 no opportunity |
| HAR-R08 | She plans her way around him and stays where she is already bound. | – | S05 supported | P12 no opportunity, P13 contradicted |
| HAR-R09 | An interest that turns elsewhere, or becomes flattering, is missed. | – | – | – |
| HAR-R10 | The guest's mood comes before her manager's frankness, her manager's order before her own comfort. | S04 contradicted, S06 partly, S08 contradicted | – | P09 no opportunity, P10 no opportunity |
| HAR-R11 | A kind judgement of him is worded with かも ("maybe"). | – | S11 confounded, S13 supported | P14 partly |

HAR-R09 has not been tested at all: no answer rests on it, and no prediction of the register belongs to it. HAR-R01 was used only where both answers said the same, and its one judged prediction, HAR-P01, equals the routine. HAR-R07 was used once, on an occasion that does not fit it. Its own prediction, HAR-P08, met no case. The part of HAR-R05 that concerns a man absorbed in work was not tested either.

## 8. Confidence and distance

| Answers | Chapters | Confidence | answers | with opportunity | supported | partly | contradicted | confounded | unresolved |
|---|---|---|---|---|---|---|---|---|---|
| model | V15 | MODERATE | 3 | 2 | 1 | 0 | 1 | 0 | 0 |
| model | V15 | LOW | 3 | 3 | 0 | 1 | 2 | 0 | 0 |
| model | withheld four | MODERATE | 4 | 3 | 2 | 1 | 0 | 0 | 0 |
| model | withheld four | LOW | 3 | 3 | 0 | 0 | 2 | 1 | 0 |
| model | together | MODERATE | 7 | 5 | 3 | 1 | 1 | 0 | 0 |
| model | together | LOW | 6 | 6 | 0 | 1 | 4 | 1 | 0 |
| routine | V15 | HIGH | 3 | 2 | 1 | 0 | 1 | 0 | 0 |
| routine | V15 | MODERATE | 3 | 3 | 0 | 2 | 0 | 0 | 1 |
| routine | withheld four | HIGH | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| routine | withheld four | MODERATE | 6 | 6 | 2 | 3 | 0 | 1 | 0 |
| routine | together | HIGH | 4 | 2 | 1 | 0 | 1 | 0 | 0 |
| routine | together | MODERATE | 9 | 9 | 2 | 5 | 0 | 1 | 1 |

The model gave no HIGH answer. Its MODERATE answers did better than its LOW ones. Of the five MODERATE answers with opportunity three were supported, one partly and one contradicted. Of the six LOW answers none was supported, one was partly supported, four were contradicted and one was confounded. In V15 the MODERATE answers were supported once and contradicted once, the LOW answers partly supported once and contradicted twice. In chapter 81 the MODERATE answers were supported twice and partly supported once, the LOW answers contradicted twice and confounded once. The author's doubt was thus in the right place in these two chapters. Eleven answers from two chapters do not show that it would be so elsewhere.

| Answers | Chapters | Distance | answers | with opportunity | supported | partly | contradicted | confounded | unresolved |
|---|---|---|---|---|---|---|---|---|---|
| model | V15 | D1 | 5 | 4 | 1 | 0 | 3 | 0 | 0 |
| model | V15 | D2 | 1 | 1 | 0 | 1 | 0 | 0 | 0 |
| model | withheld four | D1 | 7 | 6 | 2 | 1 | 2 | 1 | 0 |
| model | together | D1 | 12 | 10 | 3 | 1 | 5 | 1 | 0 |
| model | together | D2 | 1 | 1 | 0 | 1 | 0 | 0 | 0 |
| routine | V15 | D1 | 5 | 4 | 1 | 2 | 1 | 0 | 0 |
| routine | V15 | D2 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |
| routine | withheld four | D1 | 7 | 6 | 2 | 3 | 0 | 1 | 0 |
| routine | together | D1 | 12 | 10 | 3 | 5 | 1 | 1 | 0 |
| routine | together | D2 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |

One answer of the model lies at D2, S06, and it was partly supported. Nothing follows from this about distance.

## 9. Limits

- **Small numbers.** Eleven situations could separate the two sets of answers or were meant to, five in V15 and six in the withheld chapters. Three and five better verdicts are too few to rank the two.
- **Two lunches.** All 13 situations come from two chapters, one in each group. Situations of one lunch are not independent of each other: her suspicion, once misjudged, can fail several times. The sign test therefore treats the numbers as stronger than they are. They also throw light on each other. The situations of the second batch were known when the third was answered: S11 before S05, S09 and S13, and S10 before S06. Two of the model's three better verdicts, S05 and S13, lie in the third batch. Both sides had the same texts in the same order.
- **Choice of the situations.** They were chosen and described by a reader who knew the outcomes. That reader was told not to prefer or avoid typical outcomes. Whether this succeeded was not measured.
- **The key.** The answers were judged by the project's own readings and key, not by an independent reading. The judges and the adjudicator opened page images for some of the situations only.
- **Judges of the same kind.** Writers, authors and judges are runs of language models. An error of reading that they share would not show in the agreement of the judges.
- **The routine.** It is the expectation of one session with one page of description. Another reader might expect something else.
- **File names seen.** The adjudicator and the judge of the register each saw a list of the file names of the test. They opened none of the files that they were not to see, and the names do not tell which answer came from the model.
- **An earlier state.** The model describes her after chapter 125. Chapter 81 lies long before that. Seven of the 13 situations thus test the rules on an earlier state, for which the model does not claim the same certainty.
- **Hints.** The description of S04 made clear that she would interrupt, so only her words were judged. S10, in the same batch, tells that the wrong name was never said. S12 leaves out her old suspicion and says that a detail is missing, while S01, in the same batch, names it. The hints were the same for both sides.
- **A detail left out.** The descriptions of S04, S11 and S12 say that one detail known to Haruka is left out. In S11 this was the corner with toys, on which the whole outcome depends. The situation was therefore marked as confounded for both answers. Without this mark both would be contradicted, and the comparison would not change.
- **A thin page.** In S06 the outcome rests on one caption. What she does at the moment itself is not shown. The two answers were treated unequally there. The model was called partly right and the routine unresolved on the same caption, although the model's main point, that she steps in at once and owns up to the sigh, is not shown either. The pair counts as not comparable, so no comparison by verdicts depends on it.
- **Places where the key stopped short.** For S05 and S13 the adjudicator took further words and panels into account: in S05 the first half of her cry (V09 i0154 P4), in S13 the thanks with a smile (V09 i0154 P1), which is the main thing that the routine had right. The verdicts are those of the two judges.
- **A difference in handling.** The author of the model's answers did not open the frozen files again. The answers rest on the model as its author still had it in working memory.
- **The register.** Its judge relied on the readings for pages that were not opened. An occasion that no reading mentions could have been missed.
- **What the test does not ask.** Haruka off duty, with friends, or facing another man who is interested in her does not occur in these chapters.

### Verdicts that could be read differently

The counts above use the final verdicts. Four of them, all in the withheld chapter 81, depend on how strictly an answer is judged for something that is not on the page, or not yet at this moment.

| Situation | What a strict reader would count | Verdict that would change | Effect on the comparison |
|---|---|---|---|
| S03 | The routine has her half repelled; she finds the sight heart-warming. | routine, from partly to contradicted | the same verdict; now the routine is better |
| S07 | The routine's phrase "just like a child" comes two panels too early. | routine, from supported to partly | the same verdict; now the routine is better |
| S05 | The model adds a plan to be away tomorrow. | model, from supported to partly | the same verdict; now the model is better |
| S13 | The model adds the thought that she may have been wrong about him; she is only relieved. | model, from supported to partly | the same verdict; now the model is better |

With the two changes that help the model, each side would be better three times. With the two that hurt it, the model would be better once and the routine five times. With all four, the model would be better once, the routine three times, and five verdicts would be the same. Taken alone, each of the two judges comes to the balance of the final count, 3 to 5. In none of these readings is the model ahead.

## 10. Changes for a next version

The frozen model is not changed. The following changes follow from the results. They are drawn from these two chapters, so these chapters can no longer test them.

1. **HAR-R02.** Give its limit precedence. When the object lies before her eyes, she explains what he does by the object, even if his face is odd. State what counts as an object that she sees; a menu in his hands does. Results: S02, S03. Lower the confidence of the rule for looks and gestures whose meaning is hidden from her. Results: S07, S09. Keep it for sentences without an object. Result: S05. The condition that the model names for giving up the rule is not met.
2. **HAR-R05.** Add that his childlike pleasure in food can touch her. Result: S03.
3. **HAR-R10.** Lower it to the single occasion on which it rests. Toward a guest who is not sad she waits, unless she has made a plan beforehand. Results: S04, S08.
4. **A second fear.** Add that the fear of a manager's outburst can displace her suspicion for the length of a meal. Results: S02, S08, S10.
5. **HAR-R08.** Do not expect a plan to be away whenever he names a day. A fright alone is at least as likely. Results: S05, HAR-P13.
6. **HAR-R11.** Limit the hedge to judgements of his motives. What she sees in him at the moment can be put plainly. Results: S03, HAR-P14.
7. **The farewell.** Keep the relief and the return of suspicion when he leaves (HAR-R05, HAR-R06). All three better verdicts belong here, one from V15 and two from the weaker group. Results: S05, S10, S13.
8. **HAR-R03.** Clarify whether an invitation to play belongs to the service of the house. If it does not, she adds something for him while she still suspects him. Result: S11.
9. **A contest.** Record, as a single observation, that she takes up a game with spirit. Result: S09.
10. **Untested parts.** Mark HAR-R09 and the first part of HAR-R05 as untested, and HAR-R01 as not tested against the routine. Result: section 7.
