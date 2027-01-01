---
artifact_id: "HNL_KAWAGUCHI_VALIDATION"
artifact_type: character_reconstruction_validation
status: draft_noncurrent
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
supersedes: []
superseded_by: []
subject: "Kawaguchi (川口)"
analysis_subject_id: null
state: "Kawaguchi@V14"
continuity: "野原ひろし 昼メシの流儀, manga, Japanese edition"
source_boundary: "model: HNL-JP-V01-W01 through HNL-JP-V14-W01, without chapters 56, 78, 81 and 122; test: HNL-JP-V15-W01 (chapters 127 to 135) and the withheld chapters 56, 78, 81 and 122"
temporal_boundary: "model written from chapters 1 to 126, without chapters 56, 78, 81 and 122; tested on chapters 127 to 135, which follow this evidence, and on the four withheld chapters, which lie inside its span"
basis_commit: "41ac20b7ff75f82b2f27e874fd35d4e1a796ee95"
model_version: "1.0"
register_version: "1.0"
inspection_lanes: ["project records (chapter readings of the thirteen test chapters)", "page images, single pages, opened by the writer and the checker of the situations and by the judges"]
excluded_evidence: "the parent work and adaptations; for the author of the answers also every reading and page of the thirteen test chapters"
---

# Kawaguchi — Validation

## 1. Result

**The model of Kawaguchi is no better than the routine expectation at predicting what he does.** It was tested on 23 situations from chapters that its author had not read, 17 from chapters 127 to 135 and 6 from four withheld earlier chapters. A second set of answers came from a reader who knew only a one-page description of the series, with one sentence about Kawaguchi; these answers are the routine expectation. In 5 of the 23 situations both said the same in substance. In the other 18 the model was right three times, partly right nine times and wrong six times; the routine was right five times, partly right eight times and wrong five times. The model had the better verdict four times, the routine six times, and eight times the verdict was the same. In chapters 127 to 135 alone the model was better twice, the routine five times, and six verdicts were the same; in the withheld chapters the model was better twice, the routine once, and two verdicts were the same. The routine was also nearer to the page more often: 14 times, against six times for the model. In the prediction register, written before the test, no prediction succeeded where the routine expectation stated there would have failed.

Kawaguchi (川口) is a young salesman in the manga 野原ひろし 昼メシの流儀 (*Style of Hiroshi Nohara's Lunch*). Hiroshi Nohara (野原ひろし), the main figure, is his superior, whom he calls Senpai, and often takes him out to lunch. The [operational model](HNL_KAWAGUCHI_MODEL.md), version 1.0, describes him by sixteen rules, KAW-R01 to KAW-R16. The [prediction register](HNL_KAWAGUCHI_PREDICTION_REGISTER.md) derives fifteen predictions from them. The occasions behind the rules stand in the [evidence map](HNL_KAWAGUCHI_EVIDENCE_MAP.md). None of these files was changed for the test.

Two other people return below. Takagiri (高桐) is a colleague of both. The department head is the superior of all three.

### Counts

23 situations, by verdict:

| Chapters | Answers | situations | supported | partly | contradicted | no opportunity |
|---|---|---|---|---|---|---|
| V15 | model | 17 | 2 | 6 | 5 | 4 |
| V15 | routine | 17 | 4 | 7 | 2 | 4 |
| withheld four | model | 6 | 1 | 3 | 1 | 1 |
| withheld four | routine | 6 | 1 | 1 | 3 | 1 |
| together | model | 23 | 3 | 9 | 6 | 5 |
| together | routine | 23 | 5 | 8 | 5 | 5 |

The 5 situations without opportunity, by the verdict in brackets. The two answers to a situation never differ in it:

| Chapters | situations without opportunity | both supported | both partly | both contradicted |
|---|---|---|---|---|
| V15 | 4 | 2 | 2 | 0 |
| withheld four | 1 | 1 | 0 | 0 |
| together | 5 | 3 | 2 | 0 |

The 18 situations with opportunity, compared pair by pair:

| Chapters | situations with opportunity | model better | routine better | same verdict | sign test |
|---|---|---|---|---|---|
| V15 | 13 | 2 | 5 | 6 | 0.45 |
| withheld four | 5 | 2 | 1 | 2 | 1.00 |
| together | 18 | 4 | 6 | 8 | 0.75 |

All 23 situations, by the answer that is nearer to the page:

| Chapters | situations | model nearer | routine nearer | equal | sign test |
|---|---|---|---|---|---|
| V15 | 17 | 4 | 12 | 1 | 0.08 |
| withheld four | 6 | 2 | 2 | 2 | 1.00 |
| together | 23 | 6 | 14 | 3 | 0.12 |

**What chance would do.** The verdicts separate the two sides four times in favour of the model and six times in favour of the routine. A coin gives a split at least as uneven in 0.75 of all series of this length. A sign test below 0.05 would have needed a split of 9 to 1. The nearer answer was the routine's 14 times and the model's six times, with a sign test of 0.12; in V15 alone it was 12 to 4, with 0.08. This leans towards the routine and is not enough to show that the model is worse. Nothing here shows that it is better.

## 2. What was tested and how

**The chapters.** Chapters 127 to 135 form the fifteenth volume, called V15 below. They follow the evidence of the model. Chapters 56, 78, 81 and 122 lie inside its span and had been withheld from the author. Kawaguchi has choices of his own in chapters 130 and 135 of V15 and in chapters 78 and 122 of the withheld four.

**The situations.** One session read the project's readings of these chapters and wrote a situation for every point at which Kawaguchi had a real choice: what he knows at that moment, who is present, what was said last, and one question. The same session wrote the key, which says what the page shows and where. A second reader checked descriptions and key in four rounds before use and proposed one more situation, which was added. The 23 situations came to the authors of the answers in four batches, of four, ten, six and three.

**The frame.** The test was carried out together with those of two other people of the manga, on 62 situations in all. Where this file counts page images opened by a role, the number is for all 62.

**The answers.** Every situation was answered twice. The first set is the model's. The second set is the *routine expectation*, called "routine" in the tables. It was written by a session that knew only a one-page description of the series and answered from the routine of such a series, the job, good manners and common sense. Both sets have the same form: the predicted response, what it excludes, its grounds, a confidence (HIGH, MODERATE or LOW) and a distance. Distance says how far the situation lies from what the source describes: D0 is a situation that the source describes, D1 a close variant, D2 a new situation in the same world. The situations came in batches, because a later one can tell how an earlier one ended. No answer was changed after a later batch had been opened, and neither set contains an abstention.

**The judges.** The two answers to a situation were placed side by side in random order, without their grounds and their confidence. Two judges worked separately. Neither was told which answer came from the model. A third session, the adjudicator, settled the points on which they differed, again without being told. Each of the three opened fourteen page images.

**The verdicts.** *Supported* means that the central response happens as predicted. *Partly* means that one essential part is right and another is wrong or missing. *Contradicted* means that something incompatible with the prediction happens. *No opportunity* is given to a pair of answers that say the same in substance: the outcome cannot tell the model from the routine. The verdict that such answers would otherwise have stands in brackets and is counted separately. *Nearer* names the answer that comes closer to the page, also where both have the same verdict.

**The sign test.** It takes only the situations in which one side is ahead and asks how often tossing a coin would give a split at least as uneven. A value of 1.00 means always, a value of 0.05 means one time in twenty.

**Agreement of the judges.** Each situation has two answers and therefore two verdicts.

| Chapters | same verdict | same verdict, verdicts in brackets counted | same choice of the nearer answer | situations with any difference |
|---|---|---|---|---|
| V15 | 28 of 34 answers | 31 of 34 answers | 16 of 17 situations | 5 |
| withheld four | 11 of 12 answers | 11 of 12 answers | 5 of 6 situations | 2 |
| together | 39 of 46 answers | 42 of 46 answers | 21 of 23 situations | 7 |

No answer was called supported by one judge and contradicted by the other. The codes S01 to S23 stand for KAW-S01 to KAW-S23, the situations of section 4.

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

**The comparison with the claims, for Kawaguchi.** The summary holds no claim about him that was being tested, only descriptions of him. The author of the model states that they agree with KAW-R03, KAW-R08 and KAW-R13.

**What the display showed.** The author of the routine answers stated that the display at the start of the work had shown project information by itself: a project card, titles of changes, names of changed files and titles of notes. It told nothing about the situations and was not followed up. The author of the model's answers mentioned nothing of the kind.

## 4. Results, situation by situation

The page is cited as volume, page image and panel. The readings are those of the [fifteenth](../readings/HNL_V15_DEEP_READING.md), [ninth](../readings/HNL_V09_DEEP_READING.md) (chapter 78) and [fourteenth volume](../readings/HNL_V14_DEEP_READING.md) (chapter 122).

Chapter 130: Kawaguchi meets Hiroshi by chance in a restaurant for tuna and seafood bowls. Chapter 135: Hiroshi treats him in a grilled-chicken restaurant after a big contract. Chapter 78: the two eat in Nagoya before they apologise to a client whom Kawaguchi has angered twice. Chapter 122: he sees Hiroshi and Takagiri after their lunch in a jazz café.

### Chapters 127 to 135

| Situation | Chapter | What has happened | The model predicts | The page shows | Verdict, model | Confidence | Verdict, routine | Nearer |
|---|---|---|---|---|---|---|---|---|
| KAW-S01 | 135 | He walks behind Hiroshi to the lunch that will celebrate his contract and does not know where they are going. | He looks forward to it and asks aloud where they are going. | He looks forward to it, but only in thought. He means to go on being treated and to learn from it, and salutes behind Hiroshi's back. V15 i0142 P2–P6 | no opportunity (partly) | MODERATE | no opportunity (partly) | routine |
| KAW-S02 | 130 | He has ordered. Hiroshi looks at him with lowered brows. | He asks what is wrong and guesses at hunger or heat. He does not connect the look with himself or the bill. | He connects it with the bill: 「自分で払いますから」 ("I'll pay for myself"). V15 i0059 P2 | contradicted | LOW | supported | routine |
| KAW-S03 | 135 | Hiroshi, who pays, lays down that both will take the grilled-chicken bowl. | One small objection, then he gives in, a little disappointed. | A plain 「はい」 ("Yes"). In thought he guesses at an old grudge and finds Hiroshi small-minded. V15 i0146 P4–P6 | partly | MODERATE | partly | routine |
| KAW-S04 | 130 | At the till Hiroshi asks him for a loan. | A short, blunt remark. He pays and lays claim to the money. | 「何やってんすか〜〜〜」 ("What are you doing~"). The caption implies that he lends the money. V15 i0070 P7 | supported | LOW | partly | model |
| KAW-S05 | 135 | Hiroshi congratulates him properly and says that it makes him happy to see him growing. | He beams, gives thanks and promises to go on doing his best. He does not weep and does not say how much he looks up to Hiroshi. | His eye fills. He hides his admiration, salutes behind Hiroshi's back and hopes for more treats. V15 i0153 P6, i0154 P1–P4 | partly | LOW | partly | routine |
| KAW-S07 | 135 | Hiroshi has praised him in one sentence and typed on. Kawaguchi stands behind his chair. | He stays and asks aloud to be taken to lunch. | He stays without a word and hopes for lunch in thought. V15 i0140 P2–P4 | partly | MODERATE | partly | routine |
| KAW-S08 | 130 | He and Hiroshi have been praising their bowls at each other. Takagiri sits near by before the dearest meal of the house. | He is impressed and says that he would like to eat that some time. He is not envious. | He says that he is ashamed and apologises to Hiroshi for having competed with him. V15 i0069 P1 | contradicted | LOW | partly | routine |
| KAW-S09 | 135 | Outside, after the meal, Hiroshi turns to him with a serious face and announces that he wants to say something properly. | He asks what it is, expects nothing bad and does not search his conscience. | He says nothing and sweats: 「なんか怒らせるようなことしたかなぁ…」 ("Did I do something to make him angry, I wonder..."). V15 i0153 P4 | contradicted | LOW | supported | routine |
| KAW-S10 | 130 | He has just sat down at Hiroshi's table. What does he order? | The tuna bowl, at once, because he likes the tuna best here. | The tuna bowl, at once. He later gives the good tuna of the last visit as his reason. V15 i0058 P6, i0060 P1–P3 | supported | LOW | supported | model |
| KAW-S11 | 135 | On the way to the treat Hiroshi stops before the restaurant for tuna bowls and begins to speak. | He is content, praises the place and makes for the door. | He would rather go elsewhere, keeps this to himself and talks Hiroshi past it with a cheerful reminder. V15 i0143 P4–P7 | contradicted | LOW | contradicted | routine |
| KAW-S13 | 135 | Hiroshi asks whether he has just saluted behind his back. | He brushes it aside in a light sentence and hides his admiration. | 「してないっすよ」 ("I'm not doing anything of the sort"). He is too embarrassed to say what he thinks. V15 i0143 P1–P2 | no opportunity (supported) | MODERATE | no opportunity (supported) | equal |
| KAW-S15 | 135 | Hiroshi tells him to say what he wants, and be quick about it. | He says with a smile that he had hoped to be taken to lunch. | He hides the wish, puts on 「かわいい後輩の顔」 ("the face of a sweet junior") and thanks Hiroshi for his guidance. V15 i0140 P7, i0141 P1 | contradicted | MODERATE | partly | routine |
| KAW-S17 | 130 | Hiroshi praises his sweet prawn loudly in his direction. | He agrees cheerfully in a few words, feels no envy and goes on eating. | No envy. After a silence he says flatly 「知ってますよ」 ("I know") and that he has had it before. V15 i0064 P4–P5 | partly | LOW | contradicted | model |
| KAW-S18 | 135 | Hiroshi scolds him for putting pieces of chicken on the lid. | He explains lightly why he does it and leaves them there. | He says only 「はあ…」 ("Uh-huh..."), leaves them there and eats them. He objects in thought. V15 i0150 P3–P5, i0151 P1–P2 | no opportunity (partly) | LOW | no opportunity (partly) | routine |
| KAW-S19 | 130 | He enters the restaurant and sees Hiroshi alone at a table. | He goes up to him, speaks first and asks whether he may sit down. | He does so: 「ここいいっすか?」 ("Is this seat all right?"). V15 i0058 P1–P5 | no opportunity (supported) | MODERATE | no opportunity (supported) | model |
| KAW-S21 | 130 | They wait for the food. Hiroshi is silent, with lowered brows. | He fills the pause, asks what Hiroshi has ordered and passes over the brows. | He fills the pause with the memory of the earlier treat and asks whether Hiroshi had the seafood bowl then as well. V15 i0059 P4, i0060 P1–P2 | partly | LOW | supported | routine |
| KAW-S23 | 130 | Hiroshi praises his seafood bowl once more and glances across. | He is unimpressed, praises his tuna with a condiment and offers a taste. | He is irritated, praises his tuna with the next condiment, offers nothing and ends with a dig. V15 i0066 P2–P5 | partly | LOW | partly | routine |

### Chapters 56, 78, 81 and 122

| Situation | Chapter | What has happened | The model predicts | The page shows | Verdict, model | Confidence | Verdict, routine | Nearer |
|---|---|---|---|---|---|---|---|---|
| KAW-S06 | 78 | Broth and rice are left at the end of the noodles. | He tips the rice into the broth, unasked and without explaining it. | He does so without a word. V09 i0100 P6 | no opportunity (supported) | MODERATE | no opportunity (supported) | equal |
| KAW-S12 | 78 | Downcast before the apology, he is asked what he will eat. | He is silent and then takes the same as Hiroshi. | He is silent, but points at a dish of his own choice. V09 i0092 P5–P7 | partly | LOW | contradicted | model |
| KAW-S14 | 78 | Hiroshi has praised his way of eating up to "genius". | He believes it, applies the word to himself and does not come to speak of the client. | He claims 「生まれながらのセンス」 ("inborn flair"), and proposes an apology that is just as quick. V09 i0102 P1 | partly | MODERATE | partly | equal |
| KAW-S16 | 78 | Hiroshi turns stern and orders him to be silent at the client's. | His spirits collapse, and he answers with a subdued yes. | He asks 「いきなりどうしたんすか?」 ("What's got into you all of a sudden?"). V09 i0103 P1 | contradicted | MODERATE | contradicted | routine |
| KAW-S20 | 78 | Hiroshi receives him at the table with loud praise for his choice of dish. | The praise does not reach him. He stays gloomy and almost silent. | His closed face and his silence do not change. V09 i0094 P2–P3 | supported | MODERATE | contradicted | model |
| KAW-S22 | 122 | Takagiri has declined to go drinking with Hiroshi. Kawaguchi hears it from behind, unnoticed. | He calls out, hurries after them and offers himself cheerfully. | He stands still with a sulky face: 「僕なら今夜飲めますよ〜〜〜」 ("I could drink tonight~"). V14 i0088 P5 | partly | LOW | supported | routine |

## 5. Where the model did better than the routine, and where worse

**Better verdict: four situations.**

- **S04 (V15).** Only the model has the blunt remark at the till. The routine had him reassure Hiroshi and make him a present of the meal. The remark is the claim of KAW-R03: he says a small fact to Hiroshi's face.
- **S17 (V15).** Only the model foresees that Hiroshi's display leaves him cold. The routine expected envy.
- **S12 (withheld chapter 78).** Only the model has the silence before the menu. The routine had him speak and apologise.
- **S20 (withheld chapter 78).** Only the model has the gloom that praise does not lift. The routine expected thanks and relief.

S12 and S20 rest on what the model says about fear before an apology: it makes him mute, and encouragement alone does not end it.

**Worse verdict: six situations.**

- **S02 (V15).** The routine expected him to take the look for worry about the bill. The model excluded this.
- **S08 (V15).** The routine expected shame, at least in thought. The model expected admiration for the dear meal.
- **S09 (V15).** The routine expected a bad conscience. The model excluded it.
- **S15 (V15).** The routine expected him to leave his wish unspoken. The model had him say it.
- **S21 (V15).** The routine expected the memory of the earlier treat. The model expected a question about today's order.
- **S22 (withheld chapter 122).** The routine left him standing, sulky and unheard. The model had him run after the others in good spirits.

**Nearer, with the same verdict or without opportunity.** The model was nearer in S10 and S19 (V15). The routine was nearer in S01, S03, S05, S07, S11, S18 and S23 (V15) and in S16 (withheld chapter 78).

**What these cases have in common.** In S07, S15 and S22 the routine had him keep a wish to himself, and the model had him say it. In S08 and S09 the routine had him ashamed or uneasy; the model did not think of it in S08 and excluded it in S09. In S03 only the routine had an unspoken judgement of Hiroshi. In these six situations the routine's ordinary junior, who is sometimes embarrassed, was nearer to the page. S05 is different. The model rightly kept his admiration unspoken and wrongly excluded the tears. The routine had the tears and wrongly had him bow and promise aloud.

## 6. The contradictions

The model was contradicted in six situations, five in V15 and one in a withheld chapter. In S11 and S16 the routine was contradicted as well. A rule is explained where its code first appears.

**S02 (V15): the look across the table.** KAW-R02 says that he asks at once about something visibly odd and supplies an everyday cause, which he does not relate to himself. KAW-R08 says that he presses for what was promised and drops what he only asked for. The page shows him answering a worry about the bill that Hiroshi has not voiced (V15 i0059 P2).
*For the rules:* KAW-R02 was wrongly applied. The rule itself excepts an annoyance with Kawaguchi that Hiroshi is hiding. Its clause that he does not relate the sign to himself is also too wide. KAW-R08 is not touched.

**S08 (V15): shame before the boat of sashimi.** KAW-R11 says that he goes after what is talked about. The answer adds that what he would like he asks for outright. The page shows shame and an apology to Hiroshi (V15 i0069 P1).
*For the rules:* KAW-R11 was wrongly applied. It concerns shops and dishes with a reputation, not a colleague's meal. The model has no rule for shame and lists an apology among the things that it does not forecast.

**S09 (V15): the serious face.** The answer rests on KAW-R02. The author set KAW-R04 aside, the rule that he takes a judgement of his work without giving an account of himself. The page shows him searching his conscience (V15 i0153 P4).
*For the rules:* the clause of KAW-R02 that he does not relate the sign to himself is wrong here. The rule names a scene in which he asks whether he has done something wrong as evidence against it; here he asks himself. KAW-R04 is not touched, because no judgement of his work has been spoken.

**S11 (V15): past the restaurant.** The answer rests on KAW-R11, by which his own good experience decides in a place that he knows, and on KAW-R09, by which he follows his own wish when somebody else pays. The author set KAW-R03 aside. The page shows that he wants another place, does not say so and steers Hiroshi away (V15 i0143 P4–P7).
*For the rules:* KAW-R11 was wrongly applied, because good experience does not mean that he wants the same again so soon. KAW-R09 holds in its core, since his own wish decides, but the author gave the wish the wrong content. The hiding belongs to KAW-R13, which was not used. The description said that one detail had been left out; it was this wish.

**S15 (V15): "say it".** KAW-R01 says that he makes the first move towards lunch. KAW-R13 says that he brings his difficulties and keeps back fault, fear and plan. The author set KAW-R13 aside, because he had been asked directly. The page shows him hiding the wish behind flattery (V15 i0140 P7, i0141 P1).
*For the rules:* wrongly ranked. KAW-R13 should have prevailed over KAW-R01. The statement that he asks outright for what he would like is too wide. S07 points the same way: he stands behind the chair and says nothing. KAW-R01 names exactly this, waiting near Hiroshi at noon with a plan of his own, as evidence against itself.

**S16 (withheld chapter 78): the reproof.** The answer rests on KAW-R04. The author set KAW-R03 aside, which might have led to a remark on the sudden change. The page shows him asking what has got into Hiroshi (V09 i0103 P1).
*For the rules:* KAW-R04 was wrongly applied. It speaks of work that he has done, and what is criticised here is his mood. Its exclusions hold: he neither excuses himself nor blames anybody. KAW-R02 would have given the question; the author did not consider it.

**What the cases have in common.** In S02, S08, S11 and S16 a rule was used outside the occasion that the model states for it. In S02 and S09 the same clause of KAW-R02 failed. In S15 the ranking was wrong. In S16 the fitting rule was overlooked.

## 7. The register and the rules

The register states for every prediction an occasion, the predicted response and a routine expectation. This routine expectation was written by the author of the model and is not the second set of answers. "Differs" says whether the prediction departs from it: YES, PARTLY or NO. A prediction whose occasion does not occur is marked "no opportunity".

| Chapters | predictions | supported | partly | contradicted | unresolved | no opportunity |
|---|---|---|---|---|---|---|
| V15 | 15 | 1 | 1 | 1 | 1 | 11 |
| withheld four | 15 | 0 | 0 | 0 | 1 | 14 |
| together | 15 | 1 | 1 | 1 | 2 | 10 |

| Prediction | Occasion and predicted response | V15 | Withheld four | Differs from the routine | What the pages show |
|---|---|---|---|---|---|
| KAW-P01 | Hiroshi leaves an invitation unanswered: he goes off and supposes a harmless cause. | no opportunity | no opportunity | NO | He invites nobody aloud. |
| KAW-P02 | Hiroshi pays, and he chooses freely: he orders another dish that is at least as dear. | no opportunity | no opportunity | YES | He never chooses freely. In chapter 135 Hiroshi lays down the order. |
| KAW-P03 | Something about Hiroshi is unusual: he asks about it in his first two lines or guesses a harmless cause. | partly | no opportunity | NO | He guesses that the seafood bowl is a reward, but only at the end of the meal. V15 i0064 P5, i0069 P5. The remark at the end is the routine; that it comes at once failed. The bowl may not have been unusual for him, since he supposes that Hiroshi had it on the last visit too, i0060 P2. |
| KAW-P04 | He sees a blemish or an error of Hiroshi's: he says so to his face in a short sentence. | supported | no opportunity | NO | 「何やってんすか〜〜〜」 ("What are you doing~"). V15 i0070 P7. The case is weak, since Hiroshi has just named the error himself. The routine expects the same. |
| KAW-P05 | His work is criticised: he gives no finished reason, excuse or blame. | no opportunity | unresolved | NO | Hiroshi rebukes his mood before the apology. V09 i0102 P4, i0103 P1. Whether this is criticism of his work is open. If it is, the prediction is supported, like the routine. |
| KAW-P06 | Somebody teaches him a rule for a dish: he departs from it without announcing it. | unresolved | no opportunity | PARTLY | Hiroshi scolds him for the pieces on the lid, and he leaves them there. V15 i0150 P3–P5, i0151 P1–P2. Whether a scolding is teaching is open. If it is, the prediction is supported, but with this companion the routine expects much the same. |
| KAW-P07 | Somebody utters a phrase that suits his wish: he makes that very word his ground and exceeds it. | contradicted | no opportunity | YES | Told to say what he wants, he does not take up the words. He hides the wish and flatters. V15 i0140 P3–P7, i0141 P1. The case is not a clear one, since the words are an impatient invitation to speak and not a maxim. |
| KAW-P08 | A promise to him is not kept: he raises it himself. | no opportunity | no opportunity | YES | No broken promise. |
| KAW-P09 | He gains at Hiroshi's cost: he calls it fair or a favour. | no opportunity | no opportunity | YES | He takes nothing beyond the treat. |
| KAW-P10 | The dish for which he came is not to be had: he laments and wants to go elsewhere. | no opportunity | no opportunity | YES | He has named no dish or shop. |
| KAW-P11 | He has made a mistake of which Hiroshi does not know: he does not begin to speak of it. | no opportunity | no opportunity | YES | Hiroshi knows of the mistake or learns it from others. |
| KAW-P12 | Before a superior, everybody is asked for an opinion: he offers none, except on food. | no opportunity | no opportunity | NO | No such meeting. |
| KAW-P13 | Hiroshi tries what he has recommended: he asks whether it is good or is glad that it is. | no opportunity | no opportunity | PARTLY | In chapter 78 he has chosen the place, but he is downcast, and the register then does not count the scene. |
| KAW-P14 | A stranger dazzles him: he goes up to the person before he tells Hiroshi why. | no opportunity | no opportunity | YES | No such stranger. |
| KAW-P15 | He proposes a shop or dish that he has not tried: his first ground is that people talk about it. | no opportunity | no opportunity | NO | He gives no ground for a new place. |

**Against the routine.** Seven predictions differ from the routine, KAW-P11 only in its first half. One of them met its occasion, KAW-P07, and it failed; in the point of difference the routine was right. Two differ partly. One of these may have met its occasion, KAW-P06, and it stays open. The one supported prediction, KAW-P04, says what the routine says. It is no evidence for the model.

### Rules used and rules not tested

The verdict belongs to the whole answer and not to the single rule. Rules that an answer named and set aside are not listed here.

| Rule | In words | Used in, V15 | Used in, withheld four | Registered predictions |
|---|---|---|---|---|
| KAW-R01 | He makes the first move towards lunch and does not press a missing answer. | S07 partly, S15 contradicted, S19 no opportunity (supported) | S22 partly | P01 no opportunity |
| KAW-R02 | He asks at once about a visible oddity and supplies an everyday cause. | S01 no opportunity (partly), S02 contradicted, S09 contradicted, S17 partly, S21 partly, S23 partly | S06 no opportunity (supported) | P03 partly |
| KAW-R03 | He says the small fact to Hiroshi's face. | S04 supported | – | P04 supported |
| KAW-R04 | He takes a judgement of his work without giving an account of himself. | – | S16 contradicted | P05 unresolved, P11 no opportunity |
| KAW-R05 | He keeps his own way at table. | S17 partly, S18 no opportunity (partly), S23 partly | S06 no opportunity (supported), S12 partly | P06 unresolved |
| KAW-R06 | What he has introduced to the table he wants to see enjoyed. | – | – | P13 no opportunity |
| KAW-R07 | He takes up another's phrase in its own words and carries it further. | S05 partly | S14 partly | P07 contradicted |
| KAW-R08 | He presses what he has been promised and drops what he has only asked. | S02 contradicted, S04 supported | – | P08 no opportunity |
| KAW-R09 | When somebody else pays, he orders by his own wish. | S01 no opportunity (partly), S10 supported, S11 contradicted, S19 no opportunity (supported) | – | P02 no opportunity |
| KAW-R10 | He words his gain as fairness or as a favour. | S04 supported | – | P09 no opportunity |
| KAW-R11 | He goes after what is talked about and judges for himself once he has tasted. | S08 contradicted, S10 supported, S11 contradicted | – | P15 no opportunity |
| KAW-R12 | A fixed wish for a dish does not yield to reasons. | – | – | P10 no opportunity |
| KAW-R13 | He brings his difficulty and his grievance and keeps back fault, fear and plan. | S05 partly, S07 partly, S13 no opportunity (supported) | S06 no opportunity (supported), S12 partly | P11 no opportunity, P14 no opportunity |
| KAW-R14 | Whoever dazzles him from outside the firm he approaches at once. | – | – | P14 no opportunity |
| KAW-R15 | Before the superiors of his own firm he volunteers no opinion, except on food. | – | – | P12 no opportunity |
| KAW-R16 | To equals he passes on what he has, in plain speech. | – | – | – |

Five rules have not been tested at all: KAW-R06, KAW-R12, KAW-R14, KAW-R15 and KAW-R16. No answer rests on them, and none of their registered predictions met its occasion. KAW-R14 was named once, in S08, and set aside. Two answers rest on no numbered rule. S03 follows the order of his priorities, by which an order for one act prevails over his wish. S20 follows what the model says about fear.

## 8. Confidence and distance

| Answers | Chapters | Confidence | answers | with opportunity | supported | partly | contradicted |
|---|---|---|---|---|---|---|---|
| model | V15 | MODERATE | 6 | 3 | 0 | 2 | 1 |
| model | V15 | LOW | 11 | 10 | 2 | 4 | 4 |
| model | withheld four | MODERATE | 4 | 3 | 1 | 1 | 1 |
| model | withheld four | LOW | 2 | 2 | 0 | 2 | 0 |
| model | together | MODERATE | 10 | 6 | 1 | 3 | 2 |
| model | together | LOW | 13 | 12 | 2 | 6 | 4 |
| routine | V15 | HIGH | 1 | 0 | 0 | 0 | 0 |
| routine | V15 | MODERATE | 13 | 10 | 3 | 7 | 0 |
| routine | V15 | LOW | 3 | 3 | 1 | 0 | 2 |
| routine | withheld four | HIGH | 1 | 0 | 0 | 0 | 0 |
| routine | withheld four | MODERATE | 4 | 4 | 1 | 1 | 2 |
| routine | withheld four | LOW | 1 | 1 | 0 | 0 | 1 |
| routine | together | HIGH | 2 | 0 | 0 | 0 | 0 |
| routine | together | MODERATE | 17 | 14 | 4 | 8 | 2 |
| routine | together | LOW | 4 | 4 | 1 | 0 | 3 |

The model gave no HIGH answer to these situations. Where the test could decide, its MODERATE and LOW answers did equally well. The six MODERATE answers were supported once and contradicted twice. The twelve LOW answers were supported twice and contradicted four times, which is the same share. In V15 the MODERATE answers were contradicted in 1 of 3 cases and the LOW answers in 4 of 10; in the withheld chapters in 1 of 3 and 0 of 2. The grades did not mark the better answers.

| Answers | Chapters | Distance | answers | with opportunity | supported | partly | contradicted |
|---|---|---|---|---|---|---|---|
| model | V15 | D1 | 15 | 11 | 1 | 6 | 4 |
| model | V15 | D2 | 2 | 2 | 1 | 0 | 1 |
| model | withheld four | D1 | 5 | 4 | 1 | 2 | 1 |
| model | withheld four | D2 | 1 | 1 | 0 | 1 | 0 |
| model | together | D1 | 20 | 15 | 2 | 8 | 5 |
| model | together | D2 | 3 | 3 | 1 | 1 | 1 |
| routine | V15 | D1 | 5 | 3 | 2 | 1 | 0 |
| routine | V15 | D2 | 12 | 10 | 2 | 6 | 2 |
| routine | withheld four | D1 | 2 | 1 | 0 | 0 | 1 |
| routine | withheld four | D2 | 4 | 4 | 1 | 1 | 2 |
| routine | together | D1 | 7 | 4 | 2 | 1 | 1 |
| routine | together | D2 | 16 | 14 | 3 | 7 | 4 |

At D2 the model has three answers with opportunity: one supported (S04), one partly (S22) and one contradicted (S09). That is too few to compare with D1.

## 9. Limits

- **Small numbers.** 18 situations could tell the two sets of answers apart, 13 in V15 and five in the withheld chapters. A moderate difference between model and routine, in either direction, could not be recognised.
- **Few lunches.** The 17 situations of V15 come from two lunches, in chapters 130 and 135. Five of the six others come from one, in chapter 78. Situations of one lunch are not independent of each other: a mood that is misjudged once can fail several times. The sign test therefore treats the numbers as stronger than they are. They also throw light on each other. Both sides had the same texts in the same order.
- **Choice of the situations.** They were chosen and described by a reader who knew the outcomes. That reader was told not to prefer or avoid typical outcomes. Whether this succeeded was not measured.
- **The key.** The answers were judged by the project's own readings and key, not by an independent reading. The judges and the adjudicator opened page images for some of the situations only.
- **Judges of the same kind.** Writers, authors and judges are runs of language models. An error of reading that they share would not show in the agreement of the judges.
- **The routine.** It is the expectation of one session with one page of description. Another reader might expect something else.
- **File names seen.** The adjudicator and the judge of the register each saw a list of the file names of the test. They opened none of the files that they were not to see, and the names do not tell which answer came from the model.
- **A hint inside a batch.** The description of S17 tells that Hiroshi has a seafood bowl. S10, in the same batch, asks what Kawaguchi orders without knowing what Hiroshi has. Both authors noticed this and said so. The author of the routine used the hint as a ground for the answer. The author of the model's answers derived the answer from the model and declared that the hint had been seen. S10, where both were supported, is therefore weak evidence for either side.
- **A detail left out.** The descriptions of S10, S11, S12, S17 and S23 say that one detail known to Kawaguchi is left out, because it would have told the outcome. Both sides had the same description.
- **Places where the key stopped short.** For S17 the key gives only his words. The adjudicator also took the silent panel before them into account (V15 i0064 P4). The verdicts are those of the two judges.
- **A difference in handling.** The author of the model's answers did not open the frozen files again. The answers rest on the model as its author still had it in working memory. One of them, S06, was shortened in form before its batch was handed over.
- **The register.** Its judge relied on the readings for pages that were not opened. An occasion that no reading mentions could have been missed.
- **What the test does not ask.** It asks what Kawaguchi does at a given moment towards Hiroshi. His conduct towards clients, equals and strangers does not occur in these chapters and stays untested.

### Verdicts that could be read differently

The counts above use the final verdicts. Two situations are open to another reading.

| Situation | Reading | Verdict that would change | Effect on the comparison |
|---|---|---|---|
| S22 | He says the words aloud. The page does not show whether he does. | routine, from supported to partly | the same verdict; now the routine is better |
| S22 | He only thinks them. Then he lets the two go without making himself known, which the model excluded. | model, from partly to contradicted, its seventh | none; the routine stays better |
| S10 | The reason given for the order counts, and the routine's reason was wrong. | routine, from supported to partly | the model better; now the verdict is the same |

With the two changes that help the model, each side would be better five times. With the one that hurts it, the balance stays at 4 to 6.

**The two judges.** Taken alone, they come to different balances. By the verdicts of the first judge the model was better five times and the routine six times. By those of the second the model was better four times and the routine nine times, with a sign test of 0.27. In none of these readings is the model ahead.

## 10. Changes for a next version

The frozen model is not changed. The following changes follow from the results. They are drawn from these chapters, so these chapters can no longer test them.

1. **KAW-R02.** Drop the clause that he does not relate an oddity to himself. When Hiroshi looks serious or displeased, let him first think of the bill or of a fault of his own. Results: S02, S09.
2. **KAW-R01.** Limit the first move to invitations by which he asks for company. When he hopes to be treated, let him wait near Hiroshi without a word. Results: S07, S15.
3. **Asking outright.** Remove the general statement that he asks outright for what he would like. State that he hides a wish concerning a treat and works towards it by charm. Results: S11, S15.
4. **KAW-R13.** Rank it above KAW-R01, also when he is asked directly. Extend it to admiration and to wishes. Results: S01, S05, S11, S13, S15.
5. **Shame and emotion.** Add that he can be ashamed, moved, sulky and irritated, and that he mostly shows this only in his face or thought; in S08 he says it aloud. Remove the apology from the list of things that the model cannot forecast. Results: S05, S08, S22, S23.
6. **Judgements of Hiroshi.** Add that he judges Hiroshi in thought and answers with a short yes. Results: S03, S18.
7. **KAW-R04.** Limit it to finished work. A sudden change in Hiroshi's tone calls for KAW-R02. Result: S16.
8. **KAW-R07.** Lower it. A phrase that would have suited his wish was not taken up, although the case is not a clear one. Result: KAW-P07. S14 supports the milder claim that he applies praise to himself.
9. **KAW-R11.** Limit it to places and dishes with a reputation that he has not tried. A good meal in the past does not mean that he wants the same place again. Results: S08, S11.
10. **Fear before an apology.** Keep it, and give it a number of its own. It carried one supported and one partly supported answer in which the routine was wrong. Both come from the weaker group of chapters. Results: S12, S20.
11. **Untested rules.** Mark KAW-R06, KAW-R12, KAW-R14, KAW-R15 and KAW-R16 as untested. Result: section 7.
