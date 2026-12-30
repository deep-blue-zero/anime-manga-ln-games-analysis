---
artifact_id: "HNL_HIROSHI_VALIDATION"
artifact_type: character_reconstruction_validation
status: draft_noncurrent
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
supersedes: []
superseded_by: []
subject: "Hiroshi Nohara (野原ひろし)"
analysis_subject_id: null
state: "Hiroshi@V14"
continuity: "野原ひろし 昼メシの流儀, manga, Japanese edition"
source_boundary: "model: HNL-JP-V01-W01 through HNL-JP-V14-W01, without chapters 56, 78, 81 and 122; test: HNL-JP-V15-W01 (chapters 127 to 135) and the withheld chapters 56, 78, 81 and 122"
temporal_boundary: "model written from chapters 1 to 126, without chapters 56, 78, 81 and 122; tested on chapters 127 to 135, which follow this evidence, and on the four withheld chapters, which lie inside its span"
basis_commit: "41ac20b7ff75f82b2f27e874fd35d4e1a796ee95"
model_version: "1.2"
inspection_lanes: ["project records (chapter readings of the thirteen test chapters)", "page images, single pages, opened by the writer and the checker of the situations and by the judges"]
excluded_evidence: "the parent work and adaptations; for the author of the answers also every reading and page of the thirteen test chapters"
---

# Hiroshi Nohara — Validation

## 1. Result

**The model of Hiroshi Nohara is no better than the routine expectation at predicting what he does.** It was tested on 26 situations from chapters that its author had not read, 18 from chapters 127 to 135 and 8 from four withheld earlier chapters. A second set of answers came from a reader who knew only a one-page description of the series; these answers are the routine expectation. In 16 of the 26 situations both said the same in substance. In the other 10 the model was right once, partly right twice and wrong seven times; the routine was right once, partly right three times and wrong six times. The model had the better verdict once, the routine twice, and seven times the verdict was the same. In chapters 127 to 135 alone the model was better once, the routine once, and six verdicts were the same; in the withheld chapters the model was never better, the routine once, and one verdict was the same. In the prediction register, written before the test, no prediction succeeded where the routine expectation stated there would have failed.

Hiroshi Nohara (野原ひろし) is the main figure of the manga 野原ひろし 昼メシの流儀 (*Style of Hiroshi Nohara's Lunch*): an office worker of thirty-five who calls on customers, eats lunch out and comments on it in thought. The [operational model](HNL_HIROSHI_MODEL.md), version 1.2, describes him by eighteen rules, HIR-R01 to HIR-R18. The [prediction register](HNL_HIROSHI_PREDICTION_REGISTER.md) derives fifteen active predictions from them. The occasions behind the rules stand in the [evidence map](HNL_HIROSHI_EVIDENCE_MAP.md). None of these files was changed for the test.

Four other people return below. Kawaguchi (川口) is his junior at the firm. Takagiri (高桐) is a much younger colleague. Misae (みさえ) is his wife. The department head is his superior.

### Counts

26 situations, by verdict:

| Chapters | Answers | situations | supported | partly | contradicted | no opportunity |
|---|---|---|---|---|---|---|
| V15 | model | 18 | 1 | 1 | 6 | 10 |
| V15 | routine | 18 | 0 | 3 | 5 | 10 |
| withheld four | model | 8 | 0 | 1 | 1 | 6 |
| withheld four | routine | 8 | 1 | 0 | 1 | 6 |
| together | model | 26 | 1 | 2 | 7 | 16 |
| together | routine | 26 | 1 | 3 | 6 | 16 |

The 16 situations without opportunity, by the verdict in brackets. The two answers to a situation never differ in it:

| Chapters | situations without opportunity | both supported | both partly | both contradicted |
|---|---|---|---|---|
| V15 | 10 | 3 | 7 | 0 |
| withheld four | 6 | 2 | 4 | 0 |
| together | 16 | 5 | 11 | 0 |

The 10 situations with opportunity, compared pair by pair:

| Chapters | situations with opportunity | model better | routine better | same verdict | sign test |
|---|---|---|---|---|---|
| V15 | 8 | 1 | 1 | 6 | 1.00 |
| withheld four | 2 | 0 | 1 | 1 | 1.00 |
| together | 10 | 1 | 2 | 7 | 1.00 |

All 26 situations, by the answer that is nearer to the page:

| Chapters | situations | model nearer | routine nearer | equal | sign test |
|---|---|---|---|---|---|
| V15 | 18 | 3 | 5 | 10 | 0.73 |
| withheld four | 8 | 2 | 4 | 2 | 0.69 |
| together | 26 | 5 | 9 | 12 | 0.42 |

**What chance would do.** The verdicts separate the two sides once in favour of the model and twice in favour of the routine. With three such cases no result could rule out chance: even 3 to 0 has a sign test of 0.25. The nearer answer was the model's five times and the routine's nine times, with a sign test of 0.42. Nothing here shows that the model is better, and the counts are too small to show that it is worse.

## 2. What was tested and how

**The chapters.** Chapters 127 to 135 form the fifteenth volume, called V15 below. They follow the evidence of the model. Chapters 56, 78, 81 and 122 lie inside its span and had been withheld from the author. They come from the seventh, ninth and fourteenth volumes.

**The situations.** 26 situations were drawn from thirteen chapters, at least one from each. One session read the project's readings of these chapters and wrote the descriptions: what Hiroshi knows at that moment, who is present, what was said last, and one question. The same session wrote the key, which says what the page shows and where. A second reader checked descriptions and key in four rounds before use. The 26 situations came to the authors of the answers in two batches, of fourteen and twelve.

**The frame.** The test was carried out together with those of two other people of the manga, on 62 situations in all. Where this file counts page images opened by a role, the number is for all 62.

**The answers.** Every situation was answered twice. The first set is the model's. The second set is the *routine expectation*, called "routine" in the tables. It was written by a session that knew only a one-page description of the series and answered from the routine of such a series, the job, good manners and common sense. Both sets have the same form: the predicted response, what it excludes, its grounds, a confidence (HIGH, MODERATE or LOW) and a distance. Distance says how far the situation lies from what the source describes: D0 is a situation that the source describes, D1 a close variant, D2 a new situation in the same world. The situations came in batches, because a later one can tell how an earlier one ended. No answer was changed after a later batch had been opened, and neither set contains an abstention.

**The judges.** The two answers to a situation were placed side by side in random order, without their grounds and their confidence. Two judges worked separately. Neither was told which answer came from the model. A third session, the adjudicator, settled the points on which they differed, again without being told. Each of the three opened fourteen page images.

**The verdicts.** *Supported* means that the central response happens as predicted. *Partly* means that one essential part is right and another is wrong or missing. *Contradicted* means that something incompatible with the prediction happens. *No opportunity* is given to a pair of answers that say the same in substance: the outcome cannot tell the model from the routine. The verdict that such answers would otherwise have stands in brackets and is counted separately. *Nearer* names the answer that comes closer to the page, also where both have the same verdict.

**The sign test.** It takes only the situations in which one side is ahead and asks how often tossing a coin would give a split at least as uneven. A value of 1.00 means always, a value of 0.05 means one time in twenty.

**Agreement of the judges.** Each situation has two answers and therefore two verdicts.

| Chapters | same verdict | same verdict, verdicts in brackets counted | same choice of the nearer answer | situations with any difference |
|---|---|---|---|---|
| V15 | 35 of 36 answers | 35 of 36 answers | 15 of 18 situations | 4 |
| withheld four | 14 of 16 answers | 16 of 16 answers | 8 of 8 situations | 1 |
| together | 49 of 52 answers | 51 of 52 answers | 23 of 26 situations | 5 |

No answer was called supported by one judge and contradicted by the other. The adjudicator also corrected one point on which the judges had agreed, the exclusion in S26. The codes S01 to S26 stand for HIR-S01 to HIR-S26, the situations of section 4.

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

**The comparison with the claims, for Hiroshi.** It led to three changes of arrangement. HIR-R12, on wrong beliefs about people, was separated from HIR-R11, on faults of his own. HIR-R04 now distinguishes a duty that one act can settle from a task that needs thought. HIR-R08 now says that he states general norms unasked almost only to Kawaguchi.

**What the display showed.** Both authors stated that the display at the start of their work had shown project information by itself: titles of changes, some file names, a project card and one-line notes. Both said that it told nothing about the situations or their chapters. The author of the routine answers added that it was not followed up.

## 4. Results, situation by situation

The page is cited as volume, page image and panel. The readings are those of the [fifteenth](../readings/HNL_V15_DEEP_READING.md), [seventh](../readings/HNL_V07_DEEP_READING.md) (chapter 56), [ninth](../readings/HNL_V09_DEEP_READING.md) (chapters 78 and 81) and [fourteenth volume](../readings/HNL_V14_DEEP_READING.md) (chapter 122).

### Chapters 127 to 135

| Situation | Chapter | What has happened | The model predicts | The page shows | Verdict, model | Confidence | Verdict, routine | Nearer |
|---|---|---|---|---|---|---|---|---|
| HIR-S01 | 133 | After the meal the old cook asks to talk on. Hiroshi's train leaves at 12:45. | He says a halting yes, stays, and does not mention the train. | 「え?あ…はい…」 ("Eh? Ah... yes..."). He stays, does not name the train and misses it. V15 i0120 P4, i0121 P1 | no opportunity (supported) | LOW | no opportunity (supported) | equal |
| HIR-S03 | 130 | Kawaguchi asks whether today's seafood bowl was a reward for a contract. | An offhand yes. He keeps to himself that he wanted to be envied and had waited to be noticed. | 「ん… まあな」 ("Mm... well, yes"). The plan stays unsaid. He admits that he had forgotten the contract himself. V15 i0069 P5–P6 | no opportunity (partly) | MODERATE | no opportunity (partly) | equal |
| HIR-S04 | 128 | Curry has spotted his sleeve in spite of a paper apron. | A cry, water at the basin, fear of Misae, the joke that this is a new mistake. | The cry and the washing. He is wholly cast down for a moment and then suddenly recovers; Misae is not in his thoughts. V15 i0035 P5, i0036 P1–P5 | no opportunity (partly) | MODERATE | no opportunity (partly) | routine |
| HIR-S07 | 131 | A serving woman offers him a large portion. | He accepts at once, thinks that it may cost more, and does not ask. | He expects 100 or 150 yen more, does not ask, and says 「じゃあ 大盛りで!」 ("A large, then!"). V15 i0080 P3–P4 | supported | LOW | partly | model |
| HIR-S08 | 135 | He has treated Kawaguchi after a big contract; they stand outside. | He keeps his pride in Kawaguchi to himself and says one short, gruff word. | Face to face, with an open smile: 「おまえが成長してくのが嬉しいよ」 ("It makes me happy to see you growing"). V15 i0153 P3–P5 | contradicted | MODERATE | partly | routine |
| HIR-S10 | 129 | A taxi driver proposes to eat with him; waiting would then cost nothing. | He agrees at once, hides that he is glad of the saving, and lets the driver choose the place. | 「なら ぜひお願いします!!」 ("Then yes, please do!!"). He is glad to leave the place to the driver. V15 i0042 P3, i0043 P2 | no opportunity (supported) | MODERATE | no opportunity (supported) | routine |
| HIR-S11 | 127 | Two silent workers enter an eating house at the market. | He takes them for veterans with a bold way of eating and says nothing. | He does so and says nothing. The main part is missing in the answer: he imagines that they mock him and resolves to eat boldly himself. V15 i0014 P2–P5 | no opportunity (partly) | MODERATE | no opportunity (partly) | equal |
| HIR-S12 | 134 | At coffee a mail from the department head calls him back because of Kawaguchi. | He curses Kawaguchi in thought, gives up the coffee and hurries off. | He curses him, orders nothing more and runs. V15 i0138 P1–P4 | no opportunity (supported) | HIGH | no opportunity (supported) | routine |
| HIR-S13 | 132 | A young cook has talked without a break and shown him how to use the spatula. | An admiring word, then he eats. He thinks that he cannot get a word in. | 「勉強になりまし」 ("I've learnt some-"), cut off by her. No such thought is printed, and the food is still cooking. V15 i0098 P6 | no opportunity (partly) | MODERATE | no opportunity (partly) | model |
| HIR-S14 | 130 | Kawaguchi asks whether Hiroshi had the seafood bowl on an earlier visit. He had taken the cheap one. | He is indignant in thought and says gruffly that it was the tuna bowl. | 「自分の楽しかったことしか覚えてねーな!!」 ("He remembers nothing but what was fun for himself!!"), in thought. No answer is drawn. He vows to make Kawaguchi feel it. V15 i0060 P3–P5 | partly | MODERATE | partly | model |
| HIR-S16 | 128 | He has brought a paper apron and now sees free ones on the counter. | He leaves his own in the bag and takes a free one. | He puts on his own, 「予定通り」 ("as planned"). V15 i0027 P4 | contradicted | LOW | contradicted | equal |
| HIR-S18 | 131 | Misae asks where he had lunch. It cost him 2,000 yen, and that has not come up. | He gives a start, names the place and hopes that she will not ask what he paid. | The name escapes him, and he calmly hands her the receipt. V15 i0088 P2–P4 | contradicted | MODERATE | contradicted | equal |
| HIR-S20 | 127 | He is to order at an eating house in a market. | The pork cutlet bowl with a large rice. | 「親子丼 これだ!!」 ("The chicken-and-egg bowl, that's it!!"), with a large rice. V15 i0012 P4–P5 | contradicted | LOW | contradicted | equal |
| HIR-S21 | 133 | The cook who made him miss his train proves to run the last eating house of his street. | Sympathy and shame, in thought only. Aloud he praises the food. | Sympathy, said aloud: 「きっと寂しくて…」 ("Surely he's lonely..."). V15 i0122 P4 | no opportunity (partly) | MODERATE | no opportunity (partly) | equal |
| HIR-S22 | 135 | He treats Kawaguchi. The dishes cost 800 or 1,200 yen. | He tells him to choose freely and hopes that he will take the cheaper bowl. | He lays down the order: 「頼むのは焼き鳥丼な」 ("What we order is the grilled-chicken bowl, mind"). V15 i0146 P3–P4 | contradicted | LOW | contradicted | equal |
| HIR-S24 | 129 | The taxi driver takes leave with a pun. | He laughs and takes up the pun. | He sweats and says only 「は… はい…」 ("Y... yes..."). V15 i0054 P6 | contradicted | MODERATE | contradicted | routine |
| HIR-S25 | 134 | Alone in Nagoya, he remembers two bad trips there with Kawaguchi. | He shakes it off, is glad to be alone and looks for a dish he has not yet had there. | He is glad to be alone. But first he thinks that people grow by failing and that he must watch over Kawaguchi warmly. V15 i0124 P4, i0125 P1 | no opportunity (partly) | MODERATE | no opportunity (partly) | equal |
| HIR-S26 | 130 | At the till his points do not cover the bill, and his wallet is at the office. | He asks Kawaguchi for a loan, embarrassed, and does not dispute the points. | 「すまん! 川口 貸してくれ」 ("Sorry! Kawaguchi, lend me some"). Before that he does object to the value of the points. V15 i0070 P4, P7 | no opportunity (partly) | MODERATE | no opportunity (partly) | equal |

### Chapters 56, 78, 81 and 122

| Situation | Chapter | What has happened | The model predicts | The page shows | Verdict, model | Confidence | Verdict, routine | Nearer |
|---|---|---|---|---|---|---|---|---|
| HIR-S02 | 56 | He finds "tapioca" among the ingredients of the noodle soup he has ordered. | He pictures the black balls of milk tea, asks nobody and keeps his order. His doubt turns into curiosity. | The picture, the silence and the order are right. The doubt grows into a protest: 「そんなもの入れるな!!」 ("don't put a thing like that in!!"). V07 i0026 P4–P5, i0027 P1–P5 | no opportunity (partly) | MODERATE | no opportunity (partly) | routine |
| HIR-S05 | 122 | Takagiri asks whether he has ever been to a jazz café. He fled from one years ago. | He says casually that he was in one once, and hides that he fled. | 「もちろんあるよ!」 ("Of course I have!"). He hides the flight, but pretends to have gone often. V14 i0076 P3, i0077 P8, i0078 P1 | no opportunity (partly) | MODERATE | no opportunity (partly) | model |
| HIR-S06 | 78 | He has praised the downcast Kawaguchi up to "genius". Kawaguchi now wants to apologise to a client "quick and easy". | He thinks that he has praised too much. He stays mild and does not scold. | The thought is right. But he resolves to be sharp, 「ビシッと言わねば」 ("I must tell him sharply"), and rebukes him. V09 i0102 P2–P4 | partly | LOW | supported | routine |
| HIR-S09 | 81 | He stands once more outside a restaurant for school lunches that he has been too embarrassed to enter. | He argues with himself and goes in. | He goes in. V09 i0140 P1, i0141 P1 | no opportunity (supported) | MODERATE | no opportunity (supported) | equal |
| HIR-S15 | 56 | He pays for the noodle soup. No tapioca was to be seen in it. | He asks in passing where it was and hides his fear. | He does both, beginning with 「そういえば」 ("That reminds me"). V07 i0035 P2–P5 | no opportunity (supported) | MODERATE | no opportunity (supported) | routine |
| HIR-S17 | 78 | The downcast Kawaguchi tips his rice into the broth. | Hearty approval, and he does the same. He does not reprove him. | Approval, but of Kawaguchi himself, rising to 「天才的だよ!!」 ("It's genius!!"). V09 i0101 P2–P8 | no opportunity (partly) | MODERATE | no opportunity (partly) | equal |
| HIR-S19 | 81 | He leaves the school-lunch restaurant after losing a match with spinning tops. | He turns back like a boy and announces that he will win next time. | He turns back like a boy and calls 「明日また遊ぼ〜〜〜!!」 ("Let's play again tomorrow!!"), without a thought of the defeat. V09 i0154 P3 | no opportunity (partly) | LOW | no opportunity (partly) | routine |
| HIR-S23 | 122 | He sits in the jazz café with Takagiri and has pretended to know such places. | He says that the place is good and does not admit his ignorance. | He admits it unasked: 「本当はオレ全然ジャズに詳しくないんだ」 ("the truth is that I know nothing at all about jazz"). V14 i0087 P1 | contradicted | MODERATE | contradicted | model |

## 5. Where the model did better than the routine, and where worse

**Better verdict: S07 (V15).** Both answers have him accept the large portion at once. Only the model has him think of the extra price and leave the question unasked. This is the claim of HIR-R03: his limit for the price of a lunch is a private matter.

**Worse verdict: S08 (V15) and S06 (withheld chapter 78).** In both the matter is what he says to Kawaguchi. In S08 the routine expected him to tell Kawaguchi that he had done well, and he does. The model had him keep this to himself. In S06 the routine expected a stern rebuke, and it comes. The model expected mildness. The model therefore failed in both directions, once on open praise and once on open reproof.

**Nearer, with the same verdict or without opportunity.** The model was nearer in S13 and S14 (V15) and in S05 and S23 (withheld chapters). In S14 it alone has his anger. In S05 it has the tone of an older man who has seen a few things. The routine was nearer in S04, S10, S12 and S24 (V15) and in S02, S15 and S19 (withheld chapters). Most of these differences are small.

**The same content.** In the 16 situations without opportunity the model said what the routine said. The model adds rules and evidence there, but no prediction that the routine lacks.

## 6. The contradictions

The model was contradicted in seven situations, six in V15 and one in a withheld chapter. In six of them, all except S08, the routine was contradicted as well. A rule is explained where its code first appears.

**S08 (V15): praise for Kawaguchi.** The answer rests on three parts of the model. HIR-R08 says that with a junior his verdict comes before any question and that his own injury is seldom named. HIR-R14 says that he helps a colleague in trouble in a practical way and leaves the aim unsaid. The table of his ways of speaking lists praise among the things that he leaves out towards Kawaguchi. The page shows him saying 「ちゃんと言っとくわ」 ("Let me say it properly") and then praising him to his face (V15 i0153 P3–P5).
*For the rules:* the entry "praise" in the table is too wide. The model says the same in its section on relationships, where he keeps his admiration from Kawaguchi. S17 speaks against both: there he praises Kawaguchi up to "genius" (V09 i0101 P8). HIR-R14 was wrongly applied, because Kawaguchi is not in trouble. HIR-R08 is not touched.

**S16 (V15): the paper apron.** HIR-R06 says that he answers a verdict which he only imagines with a performance. HIR-R07 says that towards strangers and staff he keeps displeasure to himself. The author let the eyes of others win over his pride in what he had prepared. The page shows him putting on his own apron, calmly and "as planned" (V15 i0027 P4).
*For the rules:* both were wrongly applied. Nobody looks at him, he does not feel out of place, and nothing displeases him. The ranking was wrong as well: the author put the eyes of others above his own way, although no eyes were on him. No rule says that he carries out what he has prepared.

**S18 (V15): the receipt.** HIR-R11 says that a fault of his own stays unmentioned until somebody names it. HIR-R09 says that he gives the act and leaves out its ground when the ground would shame him. HIR-R17 says that at home he evades a question about the reason for what he does. The page shows no alarm. He looks for the name of the restaurant and hands Misae the receipt with the price on it (V15 i0088 P2–P4).
*For the rules:* HIR-R11 is too wide. By its wording it covers not only faults but also unwelcome news that a friendly person ought to hear, and it lets him wait with such news. The bill is news of this kind, and he hands it over himself. One reason may be that he does not see the bill as a fault of his. A moment later the same scene contradicts the other half of the rule (section 7, HIR-P01). The evasion of HIR-R17 was wrongly applied, since Misae asks for the place and not for a reason.
Two statements about talk at home are too wide as well. HIR-R17 calls a calm account of the lunch unlikely, and the table of his ways of speaking lists the lunch among the things that he leaves out towards Misae. A little earlier he tells her unasked, 「昼は中華街でランチしてきたよ みさえ!」 ("At noon I had lunch in Chinatown, Misae!", V15 i0087 P3), and later he proposes that they all go there (i0088 P4). The description of the situation already told the first of these, so it is no tested outcome; it speaks against both statements all the same. The core of HIR-R17, an act whose reason stays unsaid, agrees with the page. He brings her mooncakes, and he does not tell her that the street had reminded him of their first date (V15 i0074 P2). That the one led to the other is not printed. HIR-R09 is not touched.

**S20 (V15): the order.** HIR-R01 says that something catches him and that the grounds follow. HIR-R03 keeps his price limit private. The page shows 「今の気分は…」 ("What I feel like now is...") and then the chicken-and-egg bowl (V15 i0012 P3–P5).
*For the rules:* neither is touched. HIR-R01 states that the particular dish cannot be predicted. The answer named one all the same and was a guess. The routine guessed the same wrong dish.

**S22 (V15): the treat.** The answer combined HIR-R03 with the shame before a junior in HIR-R08. The author named the known exception, that he speaks openly about money with Kawaguchi, and set it aside. The page shows an instruction without a reason (V15 i0146 P3–P4).
*For the rules:* wrongly ranked. The exception to HIR-R03 and the blunt verdict of HIR-R08 point to the instruction, and the author put the private price limit above them. The missing reason agrees with HIR-R09, which the answer did not use.

**S23 (withheld chapter 122): the confession.** HIR-R12 says that a wrong belief of his about another person stays his secret. HIR-R18 says that he draws his lessons anew each time, as if he had never learned them. The answer added HIR-R11, on the ground that nobody had questioned the false picture. It set HIR-R15 aside, the rule that after a success he goes one step too far. The page shows him confessing his ignorance of jazz unasked (V14 i0087 P1). He does not confess that the many visits of his youth were invented.
*For the rules:* HIR-R12 was wrongly applied, because here Takagiri is the one who believes something false. HIR-R11 is too wide where the fault is ignorance; it holds for the invented visits. The table of his ways of speaking lists ignorance among the things left out towards younger colleagues, and this entry is too wide. HIR-R18 is not touched.

**S24 (V15): the pun.** HIR-R10 says that his praise is long in thought and short to the maker, and that a pun may take its place. The author concluded that he enjoys the driver's pun. The page shows him sweating over a halting yes (V15 i0054 P6).
*For the rules:* HIR-R10 was wrongly applied. It speaks of his own puns to the maker of a dish, not of another man's pun. HIR-R07 holds: his bewilderment stays unsaid.

**What the cases have in common.** In S08, S16, S23 and S24 a rule was used outside the occasion that the model itself states for it, and in S18 one part of HIR-R17. HIR-R11 failed in S18 on an occasion that its wording covers. In S16 and S22 the ranking was wrong. In S08, S18 and S23 the table of his ways of speaking claimed too much.

## 7. The register and the rules

The register states for every prediction an occasion, the predicted response and a routine expectation. This routine expectation was written by the author of the model and is not the second set of answers. "Differs" says whether the prediction departs from it: YES, PARTLY or NO. A prediction whose occasion does not occur is marked "no opportunity". HIR-P09, HIR-P13 and HIR-P15 had been withdrawn before the test.

| Chapters | predictions | supported | partly | contradicted | unresolved | no opportunity |
|---|---|---|---|---|---|---|
| V15 | 15 | 2 | 0 | 2 | 1 | 10 |
| withheld four | 15 | 0 | 0 | 0 | 1 | 14 |
| together | 15 | 2 | 0 | 2 | 2 | 9 |

| Prediction | Occasion and predicted response | V15 | Withheld four | Differs from the routine | What the pages show |
|---|---|---|---|---|---|
| HIR-P01 | A superior, client, host or Misae names a fault of his without knowing a decisive fact: he apologises before any reason and does not tell the fact. | contradicted | no opportunity | PARTLY | Misae reproaches him for the 2,000 yen. He denies and offers a reason first: 「ち… 違うんだ!!」 ("N... no, it isn't like that!!"). V15 i0088 P5–P6. She names the extravagance, not the careless order behind it. The routine, an apology, was wrong as well. |
| HIR-P02 | He alone has noticed a slip that concerns somebody else: he repairs it and says nothing. | no opportunity | no opportunity | NO | No such slip. |
| HIR-P03 | He learns that he has misjudged a stranger, a client or a proprietor: he does not tell the person. | no opportunity | no opportunity | NO | No case that fits. The nearest are chapters 127, 133 and 122. |
| HIR-P04 | An unclear remark about a person's life, beside an unfamiliar dish: he asks about the food and not about the person. | no opportunity | no opportunity | PARTLY | No case that fits. |
| HIR-P05 | A client or host looks at his order in silence: he changes it and calls this his own wish. | no opportunity | no opportunity | PARTLY | No such look. |
| HIR-P06 | Misae asks for the reason of something that a lunch has caused: he gives no more than two short sentences and not the reason. | no opportunity | no opportunity | PARTLY | She does not ask for such a reason. |
| HIR-P07 | At table he remembers a duty without being called: he settles it at once. | no opportunity | no opportunity | YES | No such duty. In chapter 134 he is called by mail. |
| HIR-P08 | He tastes something in the way of Kawaguchi's that he has just called wrong: he approves aloud. | no opportunity | no opportunity | NO | He never tastes it after such a verdict. |
| HIR-P10 | A colleague is low: he offers something tangible and leaves the aim unsaid. | no opportunity | unresolved | PARTLY | He invites the downcast Kawaguchi. A balloon states the aim, and whether Kawaguchi can hear it is not shown. V09 i0091 |
| HIR-P11 | Somebody wants him while his time runs out: he goes on with a word of haste. | unresolved | no opportunity | PARTLY | He stays with the cook and misses his train, V15 i0120 P4, i0121 P1. Whether a train counts as the fixed appointment of the entry is open. If it does, the prediction is contradicted, and so is the routine. |
| HIR-P12 | A superior is about to abolish something he likes: he objects with a general reason. | no opportunity | no opportunity | YES | No such plan. |
| HIR-P14 | A superior asks for something that collides with a private plan: he agrees and hides the obstacle. | supported | no opportunity | NO | Called back by the department head he leaves at once and laments only to himself. V15 i0137 P3 to i0138 P4. The routine says the same. |
| HIR-P16 | A cook has explained the dish, and the two speak again at table: his praise takes up something from the explanation. | contradicted | no opportunity | YES | Only the formula 「とってもおいしかったです」 ("It was really delicious"). V15 i0120 P2. A train is due, but he shows no haste. At the sight of the tray he had taken up the cook's word, i0117 P2; whether aloud is not clear. The routine expected the formula. |
| HIR-P17 | A junior names a fault of his: his first answer is no apology. | supported | no opportunity | PARTLY | Kawaguchi finds fault with his wasabi soy sauce. He praises his own bowl more loudly and begins a rebuke. V15 i0066 P5 to i0067 P4. The routine allows the same. |
| HIR-P18 | He is ill at ease until somebody gives him a task: the task ends it. | no opportunity | no opportunity | YES | No such task while he is ill at ease. |

**Against the routine.** Four predictions differ from the routine. One of them met its occasion, HIR-P16, and it failed where the routine was right. Seven differ partly. Four of these met their occasion or may have met it: HIR-P01 failed, HIR-P17 succeeded without telling the two apart, and HIR-P10 and HIR-P11 stay open. The two supported predictions, HIR-P14 and HIR-P17, say what the routine says or allows. They are no evidence for the model.

### Rules used and rules not tested

The verdict belongs to the whole answer and not to the single rule. Rules that an answer named and set aside are not listed here.

| Rule | In words | Used in, V15 | Used in, withheld four | Registered predictions |
|---|---|---|---|---|
| HIR-R01 | An open choice goes to what catches him, and the grounds follow. | S07 supported, S13 no opportunity (partly), S20 contradicted, S25 no opportunity (partly) | S02 no opportunity (partly), S09 no opportunity (supported), S17 no opportunity (partly) | – |
| HIR-R02 | Once he has been seen inside he stays, and he finishes what is served. | – | – | – |
| HIR-R03 | His price limit is private; a promised sum is paid without a word. | S07 supported, S10 no opportunity (supported), S20 contradicted, S22 contradicted, S26 no opportunity (partly) | – | – |
| HIR-R04 | A duty that one act can settle comes before the plate; a task that needs thought falls behind it. | S12 no opportunity (supported) | – | P07 no opportunity |
| HIR-R05 | He asks about things and guesses about people. | S10 no opportunity (supported), S11 no opportunity (partly), S21 no opportunity (partly) | S02 no opportunity (partly), S15 no opportunity (supported) | P04 no opportunity |
| HIR-R06 | He answers an imagined verdict with a performance. | S16 contradicted | S05 no opportunity (partly), S09 no opportunity (supported) | P05 no opportunity, P18 no opportunity |
| HIR-R07 | Towards outsiders and superiors, displeasure stays inside. | S01 no opportunity (supported), S13 no opportunity (partly), S16 contradicted, S24 contradicted | – | P12 no opportunity |
| HIR-R08 | With a junior the verdict comes before the question, and his own injury is seldom named. | S08 contradicted, S14 partly, S22 contradicted, S26 no opportunity (partly) | S17 no opportunity (partly) | P08 no opportunity, P17 supported |
| HIR-R09 | He gives the act and leaves out the ground. | S03 no opportunity (partly), S10 no opportunity (supported), S14 partly, S18 contradicted | S05 no opportunity (partly) | P06 no opportunity |
| HIR-R10 | His praise is long in thought and short to the maker. | S13 no opportunity (partly), S24 contradicted | – | P16 contradicted |
| HIR-R11 | A fault of his own waits until it is named; then most people hear an apology first, juniors a defence. | S04 no opportunity (partly), S18 contradicted | S23 contradicted | P01 contradicted, P02 no opportunity, P17 supported |
| HIR-R12 | A wrong belief about a person stays his secret. | S03 no opportunity (partly), S21 no opportunity (partly) | S15 no opportunity (supported), S23 contradicted | P03 no opportunity |
| HIR-R13 | Upward and to clients the answer is yes, and the obstacle is not mentioned. | S01 no opportunity (supported), S12 no opportunity (supported) | S06 partly | P14 supported |
| HIR-R14 | A colleague in trouble gets practical help, and its aim is left unsaid. | S08 contradicted | S17 no opportunity (partly) | P10 unresolved, P11 unresolved |
| HIR-R15 | After a success he goes one step further and sees the other's face too late. | – | S06 partly | – |
| HIR-R16 | A setback gets one short sentence, a treat or a part to play, and a resolve. | S04 no opportunity (partly), S25 no opportunity (partly) | S19 no opportunity (partly) | – |
| HIR-R17 | What a lunch has stirred up reaches home as an act; asked for the reason, he evades. | S18 contradicted | – | P06 no opportunity |
| HIR-R18 | People and places come back, lessons do not. | – | S23 contradicted | – |

HIR-R02 was never used; one answer, S09, named it and set it aside. HIR-R04, HIR-R05 and HIR-R16 were used only where both answers said the same, and none of their registered predictions met its occasion. The test decides nothing about these four rules. The mild answer to S06 rests on one more thing that the table does not show. In the order in which the model ranks its rules, a plan for a junior's good, the subject of HIR-R14, comes before anger at him. The step itself is not refuted. He does act for Kawaguchi's good, 「ここは川口のためにビシッと言わねば」 ("Here, for Kawaguchi's sake, I must tell him sharply", V09 i0102 P3), but by a rebuke. The author had concluded that he would be mild.

## 8. Confidence and distance

| Answers | Chapters | Confidence | answers | with opportunity | supported | partly | contradicted |
|---|---|---|---|---|---|---|---|
| model | V15 | HIGH | 1 | 0 | 0 | 0 | 0 |
| model | V15 | MODERATE | 12 | 4 | 0 | 1 | 3 |
| model | V15 | LOW | 5 | 4 | 1 | 0 | 3 |
| model | withheld four | MODERATE | 6 | 1 | 0 | 0 | 1 |
| model | withheld four | LOW | 2 | 1 | 0 | 1 | 0 |
| model | together | HIGH | 1 | 0 | 0 | 0 | 0 |
| model | together | MODERATE | 18 | 5 | 0 | 1 | 4 |
| model | together | LOW | 7 | 5 | 1 | 1 | 3 |
| routine | V15 | HIGH | 6 | 1 | 0 | 0 | 1 |
| routine | V15 | MODERATE | 11 | 6 | 0 | 3 | 3 |
| routine | V15 | LOW | 1 | 1 | 0 | 0 | 1 |
| routine | withheld four | HIGH | 3 | 1 | 1 | 0 | 0 |
| routine | withheld four | MODERATE | 5 | 1 | 0 | 0 | 1 |
| routine | together | HIGH | 9 | 2 | 1 | 0 | 1 |
| routine | together | MODERATE | 16 | 7 | 0 | 3 | 4 |
| routine | together | LOW | 1 | 1 | 0 | 0 | 1 |

The confidence of the model did not mark its better answers. Where the test could decide, the five MODERATE answers were never supported and four times contradicted (3 of 4 in V15, 1 of 1 in the withheld chapters). The five LOW answers were supported once and contradicted three times (3 of 4 in V15, 0 of 1 in the withheld chapters). The one HIGH answer, S12, stands where the routine said the same; its verdict in brackets is supported. Whether HIGH is more reliable than MODERATE could not be tested.

| Answers | Chapters | Distance | answers | with opportunity | supported | partly | contradicted |
|---|---|---|---|---|---|---|---|
| model | V15 | D1 | 16 | 7 | 1 | 1 | 5 |
| model | V15 | D2 | 2 | 1 | 0 | 0 | 1 |
| model | withheld four | D1 | 8 | 2 | 0 | 1 | 1 |
| model | together | D1 | 24 | 9 | 1 | 2 | 6 |
| model | together | D2 | 2 | 1 | 0 | 0 | 1 |
| routine | V15 | D0 | 1 | 1 | 0 | 0 | 1 |
| routine | V15 | D1 | 16 | 7 | 0 | 3 | 4 |
| routine | V15 | D2 | 1 | 0 | 0 | 0 | 0 |
| routine | withheld four | D1 | 8 | 2 | 1 | 0 | 1 |
| routine | together | D0 | 1 | 1 | 0 | 0 | 1 |
| routine | together | D1 | 24 | 9 | 1 | 3 | 5 |
| routine | together | D2 | 1 | 0 | 0 | 0 | 0 |

Only two answers of the model lie at D2, and one of them had an opportunity. It was contradicted (S16). About distance the test says nothing more.

## 9. Limits

- **Small numbers.** Ten situations could tell the two sets of answers apart, eight in V15 and two in the withheld chapters. A small difference between model and routine, in either direction, could not be recognised.
- **Few chapters.** The 26 situations come from thirteen chapters. Situations of one chapter are not independent of each other, so the sign test treats the numbers as stronger than they are. They also throw light on each other: some facts of the second batch bear on neighbouring situations, and some show how situations of the first batch went on. Both sides had the same texts in the same order.
- **Choice of the situations.** They were chosen and described by a reader who knew the outcomes. That reader was told not to prefer or avoid typical outcomes. Whether this succeeded was not measured.
- **The key.** The answers were judged by the project's own readings and key, not by an independent reading. The judges and the adjudicator opened page images for some of the situations only.
- **Judges of the same kind.** Writers, authors and judges are runs of language models. An error of reading that they share would not show in the agreement of the judges.
- **The routine.** It is the expectation of one session with one page of description. Another reader might expect something else.
- **File names seen.** The adjudicator and the judge of the register each saw a list of the file names of the test. They opened none of the files that they were not to see, and the names do not tell which answer came from the model.
- **A detail left out.** The descriptions of S04 and S16 say that one detail known to Hiroshi is left out, because it would have told the outcome. Both sides had the same description.
- **Places where the key stopped short.** For S06, S11, S25 and S26 the adjudicator found a further panel that bears on the verdict and took it into account. In S26 this lowered both verdicts in brackets from supported to partly.
- **Verdicts that could be read differently.** S06 is open in both directions. The routine missed that he orders Kawaguchi to be silent and takes over the apology. A reader who counts this would lower its verdict from supported to partly; model and routine would then each be better once. The model excluded the rebuke that comes. A reader who gives this more weight than the right thought would lower its verdict from partly to contradicted, and the comparison would not change. By the verdicts of either judge alone the model was better once and the routine twice, as in the final count. In none of these readings is the model ahead.
- **A difference in handling.** The author of the model's answers opened the frozen files again while answering. The author of the routine answers corrected the wording of two answers before handing them over.
- **The register.** Its judge relied on the readings for pages that were not opened. An occasion that no reading mentions could have been missed.
- **What the test does not ask.** It asks what Hiroshi does at a given moment. It does not ask whether the model describes his motives rightly, except where a motive is printed on the page.

## 10. Changes for a next version

The frozen model is not changed. The following changes follow from the results. They are drawn from these thirteen chapters, so these chapters can no longer test them.

1. **Table of his ways of speaking.** Remove "praise" from what he leaves out towards Kawaguchi, or limit it to praise in passing. Change with it the sentence in the section on relationships by which he keeps his admiration from Kawaguchi. Results: S08, S17.
2. **The same table, younger colleagues.** Limit "ignorance". He hides it while he is relied on and may admit it when he is at ease. Results: S05, S23.
3. **The same table, Misae.** Limit "the lunch" to what it has stirred up in him, and drop from HIR-R17 that a calm account of it is unlikely. Result: S18.
4. **HIR-R08 and the order of the rules.** Keep the step by which a plan for a junior's good comes before anger at him, and add that such a plan can take the form of a rebuke, above all before a visit to a client. Result: S06. When he pays for Kawaguchi he may lay down the order. Result: S22.
5. **HIR-R06.** Use it only where somebody looks at him or where he feels out of place. Record, as a single observation, that he carries out what he has prepared. Result: S16.
6. **HIR-R11.** Restrict the first half to faults and news that trouble him at that moment. Its present wording has no such limit. Lower the claim that Misae hears an apology first. Results: S18, HIR-P01.
7. **HIR-R12.** State that the rule concerns his beliefs about others and not others' beliefs about him. Result: S23.
8. **HIR-R10.** Separate his own puns from the puns of others. Lower or drop the fuller praise after an explanation. Results: S24, HIR-P16.
9. **HIR-R01.** Abstain when the question asks for a particular dish. Result: S20.
10. **Untested rules and rules that repeat the routine.** Mark HIR-R02 as untested, and HIR-R04, HIR-R05 and HIR-R16 as not tested against the routine. State for each what it predicts that the routine does not. Results: section 7; S02, S04, S10, S11, S12, S15, S19, S21, S25.
11. **Confidence.** Do not rank answers by MODERATE and LOW until a larger test has shown that the grades differ. Result: section 8.
