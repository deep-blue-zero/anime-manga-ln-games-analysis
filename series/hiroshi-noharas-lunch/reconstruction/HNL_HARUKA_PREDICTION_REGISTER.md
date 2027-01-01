---
artifact_id: "HNL_HARUKA_PREDICTION_REGISTER"
artifact_type: character_prediction_register
status: draft_noncurrent
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
supersedes: []
superseded_by: []
subject: "Haruka Shisugi (四杉 遥)"
analysis_subject_id: null
state: "Haruka@V14"
continuity: "野原ひろし 昼メシの流儀, manga, Japanese edition"
source_boundary: "HNL-JP-V01-W01 through HNL-JP-V14-W01, without chapters 56, 78, 81 and 122"
temporal_boundary: "written from chapters 1 to 126, for occasions outside that evidence"
basis_commit: "41ac20b7ff75f82b2f27e874fd35d4e1a796ee95"
model_version: "1.0"
inspection_lanes: ["project records (chapter readings and ledgers)", "page images, single pages, where named in the model"]
excluded_evidence: "chapters 56, 78, 81 and 122; everything after chapter 126; the parent work and adaptations"
---

# Haruka — Prediction Register

## Purpose and terms

Haruka Shisugi (四杉 遥) is a student who works part-time in restaurants in the manga 野原ひろし 昼メシの流儀 (*Style of Hiroshi Nohara's Lunch*). An office worker, Hiroshi Nohara (野原ひろし), comes by chance into almost every place where she works. She knows him again from the second meeting on and mostly believes that he comes for her; he never knows her. The fifteen predictions below follow from the [operational model](HNL_HARUKA_MODEL.md), version 1.0, whose rules are cited as HAR-R01 to HAR-R11. The occasions behind the rules stand in the [evidence map](HNL_HARUKA_EVIDENCE_MAP.md). "He" without a name is Hiroshi Nohara.

No prediction says that something will happen. Each says what she does if a certain occasion comes. A thought counts only if it is printed.

**Routine expectation** means what a reader without the model would expect on this very occasion. One rule holds for all fifteen. The reader knows three things: how her chapters usually run (he comes in, she is alarmed, she serves him politely, she takes several of his acts as meant for herself, words do not end the mistake, there may be relief when he leaves, a last fright follows, and nothing is remembered); what her job asks of anybody; and what her latest chapter, 125, has left behind, namely the thought that he is taken with her manager.

**Differs** is YES if this reader would expect something else and the difference can be seen on the page; PARTLY if one of the three already leads to the predicted response, or if only a part of the response differs; NO if the two are the same. Only YES is counted as different.

**Confidence** is HIGH, MODERATE or LOW and belongs to the predicted response given the occasion. **Distance** is D0 for an attested situation, D1 for a close variant, D2 for a new situation in the same world. **Outcomes** for a later judge are SUPPORTED, PARTLY_SUPPORTED, CONTRADICTED, NO_DIAGNOSTIC_OPPORTUNITY, CONFOUNDED and UNRESOLVED. "No case" below corresponds to NO_DIAGNOSTIC_OPPORTUNITY.

## Predictions

### HAR-P01 — He appears at a new workplace

- **Occasion.** He is seen by her at a workplace in which no earlier chapter has shown her, and a thought of hers about him is printed before he has ordered. Arrivals at which she recognises him only later, as in 26 and 97, are left out on purpose, since other acts of his then come first.
- **Predicted response.** The first such thought counts his visits ("again", "always", "every time") or takes his coming as a pursuit. It mentions neither the manager of the Italian restaurant of chapter 125 nor her earlier view that he was taken with that manager. It excludes chance as her first idea.
- **Routine expectation.** The same.
- **Differs.** NO. It contradicts only the closing caption of 125, by which her view had been "updated".
- **Confidence.** MODERATE, D1.
- **Rule.** HAR-R01, HAR-R06.
- **Confirmed** if the thought has one of the two forms and does not refer to 125. **Partly** if it is bare recognition with alarm, as in 62 and 116. **Contradicted** if she first supposes chance or a harmless reason, or refers to the manager of 125 or to having been mistaken. **No case** if no thought is printed before the order, if she does not recognise him, or if the place is the Italian restaurant.

### HAR-P02 — He comes back to the Italian restaurant

- **Occasion.** He comes a second time to the restaurant of chapter 125 while she is on duty there and the same manager is present.
- **Predicted response.** Within her first two thoughts about his coming she names the manager, or his charm, as what has drawn him. It excludes that she explains the visit by herself alone.
- **Routine expectation.** Divided. The usual run of her chapters gives alarm: he has come for her again. The last page of 125 gives the manager.
- **Differs.** PARTLY. The model decides for the last page, against the usual run.
- **Confidence.** LOW, D1. She has never met him twice in the same place, and HAR-R06 points the other way.
- **Rule.** HAR-R02, with the state `Haruka@V14`.
- **Confirmed** if one of the two thoughts connects his return with the manager. **Contradicted** if both take it as aimed at her. **No case** if no thought is printed or the manager is absent.

### HAR-P03 — His unexplained attention visibly goes to somebody else

- **Occasion.** In her sight he smiles at, stares at, compliments or photographs another person who is present, she does not learn why, and her thought about it is printed.
- **Predicted response.** She concludes that he is taken with that person. It excludes that she takes the act as meant for herself, and that her first explanation is the food, his work or his family.
- **Routine expectation.** Divided. The usual run has her take the act as meant for herself; in 125 she referred his admiration to the manager.
- **Differs.** PARTLY, because of what 125 has left behind.
- **Confidence.** MODERATE, D1, on two comparable scenes, 97 and 125, which both went this way.
- **Rule.** HAR-R02.
- **Confirmed** if she ascribes liking, courtship or infatuation toward that person to him. **Contradicted** if she refers the act to herself or names the harmless reason at once. **No case** if the reason is said in her hearing, or if his attention goes to a dish or an object.

### HAR-P04 — Another man is taken with her

- **Occasion.** A man who is neither Hiroshi nor her employer of 125 is shown to be taken with her (a blush, hearts, repeated purchases for her sake, a long look), pays her no compliment to her face, and her thoughts in the scene are printed.
- **Predicted response.** None of her thoughts names an interest in her. She explains his conduct by the food, by business or by some other person, and is not afraid. It excludes alarm at a suitor.
- **Routine expectation.** A further fright: now this man is after her, too.
- **Differs.** YES. She misses the only interest that is real. The first compliment of her employer (125) would lead the reader to expect alarm.
- **Confidence.** LOW, D1, on one occasion (90).
- **Rule.** HAR-R02, in its limit to Hiroshi.
- **Confirmed** if her printed thoughts explain him otherwise, or treat him as an ordinary guest. **Contradicted** if she notices or fears his interest. **No case** if her thoughts are not printed or he speaks of his liking.

### HAR-P05 — He says aloud why he has come

- **Occasion.** While she is afraid of him or suspicious, he says in plain words, to her or clearly within her hearing, why he has come, and the reason is true.
- **Predicted response.** Her next thought about him passes over the reason or turns it against him; the suspicion stands until something that she sees changes it. It excludes that the sentence calms her.
- **Routine expectation.** The same. In the series at large a plain word mostly ends a mistake about a person, but in her chapters it never has.
- **Differs.** NO.
- **Confidence.** LOW, D1. Only 42 is an exact precedent; in 116 the sentence was open to another meaning, and in 97 she may not have heard it.
- **Rule.** HAR-R05.
- **Confirmed** if her next thought about him is still suspicious or ignores the reason. **Contradicted** if she accepts the reason in the same scene before anything else has happened. **No case** if the sentence lacks its object, if it concerns something other than his coming (praise, a request, a vow), or if the page suggests that she does not hear it.

### HAR-P06 — She notices his error or a flaw in his appearance

- **Occasion.** The page shows that she notices that he is mistaken about the shop, or that something is wrong with his face or clothes. The matter does not belong to the serving of the dish and costs him no money, and he does not look dejected.
- **Predicted response.** She remarks on it in thought, as a complaint or with alarm, and tells neither him nor a colleague. It excludes a friendly hint.
- **Routine expectation.** The same: people who know better are mostly silent.
- **Differs.** NO.
- **Confidence.** MODERATE, D1.
- **Rule.** HAR-R03, HAR-R04.
- **Confirmed** if he leaves or goes on without having heard it from her. **Contradicted** if she tells him or has him told. **No case** if somebody else tells him first, or if the point is how to eat the dish, which she would explain.

### HAR-P07 — Somebody asks her what is wrong

- **Occasion.** After a visible alarm a manager, colleague or friend asks her directly what is the matter, or whether she knows the man.
- **Predicted response.** She does not name him or her fear. She gives no answer, says that it is nothing, or turns to the work. It excludes "that customer follows me".
- **Routine expectation.** The same, since silence keeps the misunderstanding alive.
- **Differs.** NO.
- **Confidence.** MODERATE, D1.
- **Rule.** HAR-R04.
- **Confirmed** if the scene ends without the asker having learned of him or of her fear. **Contradicted** if she tells either. **No case** if the question concerns an order or a task only.

### HAR-P08 — A guest is plainly dejected

- **Occasion.** She is on duty, a guest looks dejected, and a thought of hers says that he or she is sad or that something has happened.
- **Predicted response.** She does at least one thing that the service does not ask for: a smile given on purpose, or a remark or question about something in the shop. An explanation of the dish counts only if a thought of hers says that it is to raise the guest's mood. She does not ask what is wrong and does not say that she has noticed. If the first attempt visibly fails, she makes another.
- **Routine expectation.** Polite service; if the guest is Hiroshi, alarm throughout.
- **Differs.** YES, in the initiative and in its silence about the reason.
- **Confidence.** LOW, D1, for Hiroshi, on one occasion (71). LOW, D2, for another guest.
- **Rule.** HAR-R07.
- **Confirmed** if an act of this kind is shown, she neither asks about the trouble nor says that she has noticed it, and a visible failure is followed by a second attempt. **Partly** if she acts, but asks, or says that she has noticed, or gives up after the first failure. **Contradicted** if she has noted the sadness and only serves. **No case** if she does not note it. If the first attempt succeeds, the clause on the second falls away.

### HAR-P09 — A mistake of hers costs the shop something

- **Occasion.** On duty she breaks something, spoils a dish so that it must be thrown away, or gives out too much money, and the page shows that she knows it. A wrong dish or bill that is put right without loss does not count.
- **Predicted response.** She apologises to the guest at once in the polite form of the trade, if a guest is concerned, and tells her manager without being asked. If the guest is Hiroshi, she may blame his presence in thought and does not do so aloud. It excludes hiding the loss and excusing it by another person.
- **Routine expectation.** A comic fright and an apology.
- **Differs.** PARTLY. The apology is what the job asks of anybody, and a conscientious waitress may be expected to report. New is only that the report comes unasked and that nothing is said about him.
- **Confidence.** LOW, D2. No mistake of hers is shown in the evidence.
- **Rule.** HAR-R03, HAR-R10.
- **Confirmed** if she reports the loss before anybody asks. **Partly** if she admits it only when asked. **Contradicted** if she conceals it until it is found or blames somebody aloud. **No case** if the manager has seen it happen, or if the chapter does not show what follows.

### HAR-P10 — He leaves something behind or pays too much, and is still in the shop

- **Occasion.** She notices that he has left an object at her counter or table or has paid more than he owed. He has turned away from her and is still in the shop, and a manager or colleague is present.
- **Predicted response.** She treats it as a matter to be put right at once and gives it to the manager or colleague, or tells him or her of it, so that somebody else brings it to him. It excludes that she keeps silent, and that she calls to him or takes it to him herself.
- **Routine expectation.** The job asks that she hand it back, and with a guest a few steps away that would be done in person. Her fear may lead a reader to expect that somebody else is sent.
- **Differs.** PARTLY, in the way that the thing goes back.
- **Confidence.** LOW, D1, on one occasion (35). There the owner brings the coin; that she had told him is inferred and not drawn.
- **Rule.** HAR-R03, HAR-R10.
- **Confirmed** if the return or the report goes through somebody else. **Contradicted** if she returns it herself or tells nobody. **No case** if she is alone in charge, if he is still standing before her, or if he has left the shop.

### HAR-P11 — She learns that he is there with his wife or children

- **Occasion.** She learns, by seeing or hearing it, that the people with him are his wife or his children. Her first thought about his coming, if there is one, lies before this moment, and a later thought of hers about him is printed.
- **Predicted response.** The next thought about him after she has learned it is milder than the one before, or gives the family as the reason for what he does. She says nothing of it aloud. It excludes that this thought makes the family a part of the pursuit.
- **Routine expectation.** The misunderstanding takes a new turn and goes on.
- **Differs.** YES. The first effect of the knowledge is a milder view. A later act without a visible reason may still undo it.
- **Confidence.** LOW, D2. The presence of a wife did not calm her about her employer (V14 i0125 P3).
- **Rule.** HAR-R02, in an extension: the reason for his conduct becomes visible. No case of it is recorded. What she thinks before she learns it falls under HAR-P01.
- **Confirmed** if that next thought weakens the belief that he comes for her, or explains him by his family. **Contradicted** if it keeps the belief unchanged or strengthens it. **No case** if she does not learn who they are, if no later thought is printed, or if he looks at her or speaks to her in between.

### HAR-P12 — He turns up at her own meal

- **Occasion.** She is off duty as a guest, has ordered or is eating, and recognises him in the same place.
- **Predicted response.** She stays and finishes what she has ordered. If she has company, she does not say that she knows him. It excludes leaving with food on the plate and asking for another table.
- **Routine expectation.** A fright, and the meal goes on.
- **Differs.** NO.
- **Confidence.** LOW, D1, on one meal, taken with two friends (97). Company and an ordered dish explain the staying as well.
- **Rule.** HAR-R04, HAR-R08.
- **Confirmed** if she finishes, or is still eating at the end of the scene, and has told nobody. **Contradicted** if she leaves, moves or tells. **No case** if she has not yet ordered.

### HAR-P13 — She learns when or where he will be

- **Occasion.** He, or somebody else in her hearing, names a day, a time or a fixed habit of his at a place where she works or thinks of working, and her thought or her next act is shown.
- **Predicted response.** Aloud she gives the invitation or the thanks that the trade expects. In thought she decides to be away then, or gives up the plan, often in decided words such as 絶対 ("absolutely"), which are not required, since in 116 they may echo his own. It excludes that she objects aloud and that the thought contains a fright alone.
- **Routine expectation.** A last fright.
- **Differs.** YES. The fright becomes a plan, and the plan stands beside a friendly sentence.
- **Confidence.** MODERATE, D1. 54 and 116 are the precedents.
- **Rule.** HAR-R08, HAR-R03.
- **Confirmed** if a thought or act of avoidance refers to the named time or place. If she is off duty, the spoken part is not required. **Contradicted** if she only takes fright, or is content. **No case** if he promises to come again without a time.

### HAR-P14 — She thinks well of him: the wording

- **Occasion.** A printed thought of hers judges Hiroshi's character, motives or looks favourably.
- **Predicted response.** The sentence itself contains かも ("maybe") or a full equivalent, かもしれない or のかな. It excludes a flat assertion that he is a good or harmless man.
- **Routine expectation.** None as to wording.
- **Differs.** NO, since the routine expects nothing here.
- **Confidence.** MODERATE, D1.
- **Rule.** HAR-R11.
- **Confirmed** if every such sentence in the chapter has the hedge. **Partly** if at least half have it. **Contradicted** if most of them, or the only one, are plain. ちょっと ("a bit") and みたい ("it seems") do not count as the hedge. **No case** if she only states what she sees, such as a serious face, a mood or that he is impressed, or judges his taste.

### HAR-P15 — She watches a man absorbed in work or in another's words

- **Occasion.** A man of whom she has thought badly in the same chapter is absorbed in work, or in listening to somebody else, in at least two panels. She sees it and can tell what it is, he is not turned to her, and a thought of hers about him is printed before he gets up to leave. Eating, reading the menu, a telephone and a notebook do not count.
- **Predicted response.** She thinks better of him, or milder, while he is still there, and the thought refers to what he is doing or to how he does it. It excludes that the improvement comes only from his leaving.
- **Routine expectation.** Alarm continues, with relief at most when he leaves; but 125 has shown that it can be gone while he is still listening.
- **Differs.** PARTLY. That the alarm ends while he is there is known from 125. New are the favourable judgement and its ground.
- **Confidence.** LOW, D1, for Hiroshi, on one full occasion (26); in 125 the alarm is gone, but no judgement of him is printed. LOW, D1, for another man, on one (54).
- **Rule.** HAR-R05, its first condition.
- **Confirmed** if a favourable or milder thought refers to the occupation or to how he does it. **Partly** if she only states calmly and without suspicion what he does or how he feels, as in 125. **Contradicted** if she sees the occupation and remains as suspicious, or takes it as a signal to her. **No case** if she is not shown watching, or if she cannot tell what occupies him.

## Table

| ID | Occasion | Differs from the routine | Confidence, distance | Rule |
|---|---|---|---|---|
| HAR-P01 | He appears at a new workplace | NO | MODERATE, D1 | HAR-R01, HAR-R06 |
| HAR-P02 | He returns to the Italian restaurant | PARTLY | LOW, D1 | HAR-R02 |
| HAR-P03 | His unexplained attention goes to somebody else | PARTLY | MODERATE, D1 | HAR-R02 |
| HAR-P04 | Another man is taken with her | YES | LOW, D1 | HAR-R02 |
| HAR-P05 | He says aloud why he has come | NO | LOW, D1 | HAR-R05 |
| HAR-P06 | She notices his error or a flaw in his appearance | NO | MODERATE, D1 | HAR-R03, HAR-R04 |
| HAR-P07 | Somebody asks her what is wrong | NO | MODERATE, D1 | HAR-R04 |
| HAR-P08 | A guest is plainly dejected | YES | LOW, D1, for him; LOW, D2, for others | HAR-R07 |
| HAR-P09 | A mistake of hers costs the shop something | PARTLY | LOW, D2 | HAR-R03, HAR-R10 |
| HAR-P10 | He leaves something behind or pays too much, still in the shop | PARTLY | LOW, D1 | HAR-R03, HAR-R10 |
| HAR-P11 | She learns that he is there with wife or children | YES | LOW, D2 | HAR-R02, extended |
| HAR-P12 | He turns up at her own meal | NO | LOW, D1 | HAR-R04, HAR-R08 |
| HAR-P13 | She learns when or where he will be | YES | MODERATE, D1 | HAR-R08, HAR-R03 |
| HAR-P14 | Wording of a favourable thought about him | NO | MODERATE, D1 | HAR-R11 |
| HAR-P15 | She watches a man absorbed in work or in another's words | PARTLY | LOW, D1, for him and for others | HAR-R05 |

Four of fifteen differ clearly from the routine expectation (HAR-P04, HAR-P08, HAR-P11, HAR-P13), five in part and six not at all. This is fewer than a third. The reason lies in the evidence: thirteen chapters repeat one situation, most rules describe what recurs in it, and a reader of the chapters knows the recurrence without a model. A success of the six that do not differ says little for the model, and a failure would say much against it. Of the four, only HAR-P13 rests on more than one occasion. HAR-P04 and HAR-P08 rest on one each, and HAR-P11 on none.

HAR-R09, that an interest which has turned elsewhere is missed, has no prediction of its own: its two occasions are too unlike to say what would count as a third. If the occasion of HAR-P02 or HAR-P03 comes, a judge may record whether a regret is printed.

## Status

All predictions are unadjudicated. They were written from chapters 1 to 126 without 56, 78, 81 and 122 and without knowledge of any later occasion. Once a later chapter has been read against them, this register is not to be edited; the judgement belongs in a separate record.
