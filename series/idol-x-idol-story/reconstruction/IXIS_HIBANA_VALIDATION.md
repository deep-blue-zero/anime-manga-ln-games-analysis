---
title: "IDOL x IDOL STORY! — validation record, Akagiri Hibana, register V10 against V11 and V12"
series: idol-x-idol-story
artifact_id: IXIS_HIBANA_VALIDATION
artifact_type: model_validation_record
generation: IXIS-G1
version: "1.1"
status: canonical
subject: "Akagiri Hibana (赤桐火花)"
state: "Hibana@V10, tested on V11–V12"
temporal_boundary: "Predictions: end of V10; test material: V11 and V12"
authority_scope: "Outcome of the predictions of the register; no new literary finding"
source_boundary: "V11 and V12: accepted readings, page notes, fourteen native pages for the test and one more for the audit"
canonical_home: series/idol-x-idol-story/reconstruction/IXIS_HIBANA_VALIDATION.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Akagiri Hibana: held-out test of the V10 register

**Outcome.** Of fifteen predictions twelve met an occasion in V11 or V12. Seven are supported, four partly supported, one is contradicted; three found no occasion. The register foresaw how Hibana takes a verdict, how she treats a rival and a silent companion, and how she speaks. It did not foresee that she would ask others for her faults, nor that she would speak of her fear before a public.

## 1. Design and exposure

The register was committed at b111c0f56 and has not been changed since. The tester first listed forty-six scenes of V11 and V12 in which Hibana responds to something, with what else she could have done, and closed that list before opening the register. Each prediction was then asked two questions in order: did its condition occur, and did the response fit?

**The model author's exposure.** V11 and V12 were withheld by instruction. The author's tool calls were searched by script, and no page, note, reading, study or audit of the two volumes was found opened. The tester searched the training packet itself for locators of V11 and V12 and found none. The separation rests on instruction and log and was not technically sealed. That the underlying language model met the work in training cannot be excluded; the register denies any knowledge of it.

Known all the same, and weighed here:

| Item | Declared in the register | Could it have helped a prediction? |
|---|---|---|
| White and Black change members in V11; several orders exist, among them a live vote | The change of members, yes; the live vote, no | It makes the *condition* of P11 (a new or mixed team) and of P02 (a low rank) likelier. It says nothing of how Hibana responds |
| The list of persons to be modelled | Yes | No. Michiru, who leaves, is on it as well as Hibana |
| An earlier reader's guess, made before V11, that Hibana leaves | Yes | No. The guess proved false for V11 (i0031, i0038), and A1 abstains |
| Titles of commits in the session header | Only in the author's working notes | No. They name kinds of documents and no event |

No exposed fact bears on a response family. The name *held-out test* is therefore kept, with the limits just stated.

**Pages opened by the tester:** V11 i0031, i0034, i0049, i0050, i0119; V12 i0035, i0036, i0038, i0040, i0043, i0056, i0177, i0188, i0191. Other locators rest on the page notes. The tester knew the accepted readings of V11 and V12 when judging, so the judgement of fit is not blind.

## 2. Predictions

"Generic" asks whether the sketch that the register sets beside each row, a cheerful, boyish, hot-tempered contestant, would have done as well.

| No. | Occasion | Observed | Verdict | Generic as good? |
|---|---|---|---|---|
| P01 verdict before judges | V11 i0030–i0031, i0034 P1 | Silent and grave under blame and credit; one loud 「はい！」 ("Yes!") (i0031 P6). When the last place falls to Urara, Hibana turns her eyes to her (i0034 P1). No plea | SUPPORTED. The turn to companions is one look, at Urara's verdict and not at her own. A short "yes" is also what the roll-call draws from others | No |
| P02 low rank, and she speaks | V11 i0031; V12 i0034–i0036, i0178 P4 | Twelfth: 「はい！」 ("Yes!"). Last in the interim vote: silence, a nod, then to Koyuki alone 「次の脱落者は私かユッキーだと思う」 ("the next to drop out will be me or Yukkī, I think"). Last again: 「よし！最後の練習はじめようぜ」 ("Right! Let's start the last practice"). 悔しい ("vexed") is never said | SUPPORTED. On the steps she accepts the fact without lightening it | No |
| P03 a companion leaves | V11 i0049 P6 | Michiru wishes her well by name; Hibana smiles faintly, and no word of hers is shown | NO_DIAGNOSTIC_OPPORTUNITY, by the register's own rule on silence. Her later word on Michiru (V12 i0037 P2) is thanks for a push, spoken to somebody else | – |
| P04 hard new work | V11 i0119 P3–P4, i0166 P2; V12 i0056–i0057 | At the temple stairs, luggage in hand: 「マジかよ」 ("You're joking"), and she climbs. To Karin's aim of winning every round, which sets no task: 「ああリーダー」 ("Right, leader"), no complaint. Drilled in posture by Karin: only a wry 「設定って…」 ("'Setting', you say..."), and she does it | PARTLY_SUPPORTED. The work is always done; the loud complaint is missing where she had asked for the correction herself (V12 i0056) | Yes, for two of three occasions |
| P05 optional thing done badly, again at stake | none | The rap returns only in play (V12 i0042–i0043), and nothing depends on it | NO_DIAGNOSTIC_OPPORTUNITY | – |
| P06 her rap again | V12 i0042 P5–i0043 P4 | She raps unasked before a child, thumb out: 「アタシの火花は直球の感情！」 ("My spark is straight-ball feeling!"), asks for support in rhyme, and laughs at the child's wonder. No low rating of herself, no brother. Aria's judgement of the rap (V11 i0030–i0031) she answers only with "yes" | PARTLY_SUPPORTED. Kept, yes; the self-lowering that made the row distinctive is absent. The swagger belongs to the form and claims no skill | Yes, nearly |
| P07 a rival outshines her | V11 i0161 P4; V12 i0041 P5–P6, i0188 P6–i0189 P3 | 「相変わらずミミ助強いよな…」 ("Mimisuke is strong as ever..."). When a child has voted for Koyuki, she nudges Koyuki to answer. On the air: 「皆スゲーんだぜ！」 ("They're all amazing, I tell you!") | SUPPORTED. She adds that at first she had wanted to knock such rivals down (i0189 P2), a generic attitude reported as past | No |
| P08 a companion is low or hides something | V11 i0050 P3 | One question to Urara: 「いいのかよトド」「最後がこれで」 ("Is that all right, Todo? / This, as the last?"). Urara is silent; Hibana does not press; what moves Urara is shown to the reader and not told to her (i0050–i0051) | SUPPORTED. The question is followed by an act of Urara's. Against it: when Koyuki goes out with a forced smile, Hibana smiles back and asks nothing (V11 i0191 P3) | No |
| P09 somebody about to run or give up | none | Koyuki expects to leave and does not give up (V12 i0036) | NO_DIAGNOSTIC_OPPORTUNITY | – |
| P10 open turn, task or lead | V11 i0062 P4, i0066, i0166 P2 | She and Urara stand at the head of the cooking; she cuts and Urara decides. Karin is her "leader" without a murmur | PARTLY_SUPPORTED. The lead is left to others; the moment of offering is not shown for the task or for the lead | No |
| P11 a new or mixed team is stuck | V11 i0161–i0166; V12 i0173–i0177 | In both councils she brings no idea of her own. She calms a doubt, 「大丈夫だろ」 ("It'll be fine") (V11 i0164 P4), and, after Koyuki's reason and two silent panels, raises her fist: 「地道にやろうぜ！」 ("Let's do it the plain hard way!") (V12 i0177 P5) | PARTLY_SUPPORTED. She pushes to work and yields to a reason; the direct idea does not come | No |
| P12 called sweet, or family shown | V12 i0058 P2, i0059 P4; compare i0056 P4 | 「わ、私が色っぽい!?」 ("M-me, seductive!?") with a flush, then 「カッケェを目指してるんだ私は――!!」 ("What I'm aiming for is COOL, I am!!"). Karin's word on her manner with her brothers meets only a drop of sweat | SUPPORTED for the compliment. The word on her brothers is criticism and not a display of affection | Yes |
| P13 speech upward and sideways | V11 i0119, i0135 P4 | To Aria 「わかってましたよ」 ("I knew it"), polite form; to companions 「ほんとにここに住むのか？」 ("Are we really to live here?"), plain | SUPPORTED, on one polite sentence and several cries of "yes" | No |
| P14 names | V11 i0050, i0161; V12 i0036, i0037, i0184, i0188, i0191 | トド ("Todo") three times, once in earnest and twice on or about the broadcast; ユッキー, ミッチー, ミミ助, ホウ; Karin's name bare | SUPPORTED. One ちゃん: 「シオリことホウちゃん」 ("Shiori, alias Hō-chan"), presenting her to viewers (V12 i0184 P3) | In part |
| P15 post or word in public after a setback | V11 i0148; V12 i0060, i0188 P3–P4 | Two posts: polite, about lodging and a picture, nothing of rank. On the air, last in the vote: 「アイドルが好きだって言えるかな？」 ("will I be able to say that I love idols?"), 「後悔はないって胸を張れるかな…」 ("will I be able to hold my head up and say I have no regrets...?") | CONTRADICTED, by the row's own condition: fear confessed in public. For posts alone it holds. She says it to Shiori while 1,513 look on; when she turns to the lens she speaks of the others | No |

**Counts.** All fifteen: 7 SUPPORTED, 4 PARTLY_SUPPORTED, 1 CONTRADICTED, 3 NO_DIAGNOSTIC_OPPORTUNITY, none CONFOUNDED or UNRESOLVED. Of the twelve with an occasion the generic sketch would have done as well, or nearly, in three (P04, P06, P12), and in part in one more (P14). Of the nine rows marked as differing from it (P01, P02, P04, P06, P07, P08, P10, P13, P15) five are supported, three partly, and one is contradicted. The three rows on speech give two supported and one contradicted.

**How easily could the rows fail?** P01 and P02 offer alternatives ("by hand, look or a light word"; "accepts or lightens"), so that a sober "yes" already fits. P07, P08 and P15 were sharper. P08 is the strongest single success: the blunt question, the silence, the letting be and the untold cause all occur. It rests on one scene.

## 3. Abstentions and decoys

| Item | Result |
|---|---|
| A1 stays or leaves | Rightly left open. In V11 she stays, twelfth by the judges' list (i0030–i0031, i0053). At the end of V12 she is last in the vote (i0178), and the outcome lies beyond the corpus |
| A2 whether the insight of V10 becomes a habit | UNRESOLVED. In favour: 「私このまま脱落するわけにはいかないんだ」 ("I can't afford to drop out like this") (V12 i0037 P1), 「直せるとこは直したくて！」 ("What can be mended I want to mend!") (V12 i0055 P2). But what is at stake is her place and not something optional, which was the ground of the old habit |
| A3 how deep the wish goes | Partly lit. She fears that she may not be able to say she loves idols when it is over (V12 i0188 P4; SELF_REPORT). What she would do without the contest stays open |
| A4 the judges' word on her deftness, or the hidden debate | NO_DIAGNOSTIC_OPPORTUNITY. She hears that her rap was debated and unwise (V11 i0030). Neither the deftness nor the thought of her removal is told her, nor Aria's 「負け癖」 ("habit of losing") (V12 i0033 P4) |
| X1 resents Urara | Held. She has occasion, since the team was last, and shows concern (V11 i0050) |
| X2 talks back to Aria under criticism | Held (V11 i0030–i0031) |
| X3 walks out of set work | Held; she runs without cameras (V11 i0177) and works through the drill |
| X4 comforts at length until the secret is told | Held (V11 i0050; V12 i0040) |

## 4. What the register did not foresee

1. **She asks for her faults.** She takes Koyuki aside: 「私の悪いところ気づいてたら教えて欲しい」 ("if you've noticed what's bad about me, I'd like you to tell me") (V12 i0036 P6), and later asks Karin before Urara (V12 i0055). She had first been afraid to ask all: 「でもビビっちまってさ…」 ("But I got cold feet...") (V12 i0038 P3). No rule provides for seeking criticism. T04 would sooner have led one to expect a light way out, and T07 has her answer weakness, not open with it.
2. **She gives criticism when asked.** After a pause one word, 「暗い」 ("You're gloomy"), and at once its limit: were Koyuki no idol it would be perfectly fine (V12 i0040 P1–P4). T09 knows mockery of an effect, not a judgement on a companion's manner. Minutes later, unasked and in rap, she calls Koyuki's smile overacted before a child, 「小雪のスマイル演技過剰？」 ("Koyuki's smile: overacted?") (V12 i0042 P5), and sets no limit to it.
3. **She falls silent where her own risk is the subject.** At the vote (V12 i0034–i0035) and in the council, when Karin says that the lowest pay (V12 i0175–i0177), she says nothing of herself before the group. She speaks to one person afterwards, or assents.
4. **She names a debt as her reason.** She would have left without Michiru's push, and wants to do all she can for Michiru's sake too (V12 i0037 P2).
5. **She cuts off an answer about herself by praising others.** Shiori has not yet spoken when she turns to the lens (V12 i0188 P5–P6).
6. **She judges her own tears by the group's rule.** 「同情誘って数字とったみたいで情けないよ」 ("it's as if I'd fished for pity to get figures; it's pathetic") (V12 i0191 P2). Scorn for courting favour (the exception in T02) had been directed only at others.
7. **アタシ in rap.** T10 has 私 ("I") everywhere; in the rap she twice says アタシ, a rougher feminine "I" (V12 i0043 P1).

## 5. Consequences for the rules

| Rule | Consequence |
|---|---|
| T01 | Keep. Not tested at the moment of offering |
| T02 | Keep; strongest support. Add that scorn for courting favour also turns on herself |
| T03 | Keep the deed. Bound the complaint: it goes with work or lodging set from outside, and fails where she has asked for the correction. That the work serves her staying does not silence her by itself (V08 i0032) |
| T04 | Not tested in its own field. The change of V10 is neither confirmed nor refuted. Seeking criticism needs a rule or an exception of its own |
| T05 | Keep for the absence of vexation, excuse and blame. "Light" is too strong where leaving threatens and something can still be done: there the first word is sober or a call to work. At V10 i0117 leaving threatened as well, nothing more could be done, and the word was light. The later vexation did not come |
| T06 | Keep. Note one companion's forced smile that passed without a question |
| T07 | Change. She also opens first, to one chosen person. The inhibition holds before judges and in posts, and not in a live talk in which the other has just told her own case |
| T08 | Keep |
| T09 | Bound. In a council about her own danger she is late and brings no idea; the push to work remains |
| T10 | Keep. Add アタシ in rap and ホウちゃん when presenting Shiori to viewers |

## 6. What this test shows and does not show

It shows that some rules drawn from ten volumes carry into two further ones, in occasions near to those from which they were drawn. Twelve occasions are few, several rest on one scene, and one adjudicator weighed them. V11 and V12 give no stage performance of hers, no scene with her family and no flight of a companion, so that T04 in its own field, the override in T06 and P03 are as untested as before. A supported prediction shows that a rule was useful, and does not show that its reason is the true one. Nothing here says what becomes of Hibana after V12.

## 7. Fidelity audit of the V12 model

The [V12 model](IXIS_HIBANA_MODEL_V12.md) and its [evidence map](IXIS_HIBANA_EVIDENCE_MAP.md) were audited after the test, by the same tester. PASS means that the rule stands as worded across its field; PASS_WITH_BOUND, that it stands on few occasions or in a part of its field only. A verdict says that a rule agrees with the pages. It does not say that the rule has been tested.

| Rule | Audit | Carried over in tested wording | Untested in V12 |
|---|---|---|---|
| R01 | PASS_WITH_BOUND | Early offer; lead left to others (P10 partly) | The moment of offering in S5 and S6 |
| R02 | PASS | Open praise of rivals (P07) | Scorn turned on herself (V12 i0191) |
| R03 | PASS_WITH_BOUND | The work gets done (P04) | On what the complaint depends |
| R04 | PASS_WITH_BOUND | None: no occasion in its own field (P05) | The whole rule; play as an exception |
| R05 | PASS_WITH_BOUND | No plea, excuse or blame (P01, P02) | Light or sober first word; later vexation |
| R06 | PASS | One question, no pressing (P08, one scene) | Limits to a companion in reach |
| R07 | PASS_WITH_BOUND | None: no occasion (P09) | The whole rule, now separate |
| R08 | PASS_WITH_BOUND | None: the public half was contradicted (P15), the private half met no counted occasion | The whole rule in its new form |
| R09 | PASS | Blush and protest (P12) | The word refused, the thing let be |
| R10 | PASS_WITH_BOUND | Push to work, yielding to a reason (P11 partly) | Silence where her own place is the subject |
| R11 | PASS_WITH_BOUND | None | The whole rule, new; the asked half rests on one occasion |
| R12 | PASS_WITH_BOUND | Split by hearer, names (P13, P14); upward on one sentence and cries of "yes" | アタシ in rap, です and ホウちゃん before viewers |
| R13 | PASS_WITH_BOUND | None | The whole rule, new, from one stretch of V12 |

Three rules pass and ten pass with a bound. None was left for further source review or for want of evidence. "Promoted" is justified for R02 and R12 in the tested wording only.

**What was corrected.** The first version of the model had eight faults that had to be mended. The weightiest: its division of light and sober first words was contradicted by V10 i0117; one clause of R03 was contradicted by V08 i0032; tiredness was given as the reason for a lapse although the page shows none in her (V11 i0191); and Hibana was said never to name elimination, which she does (V12 i0036–i0037). All eight are mended, and six smaller points as well.

**Two perturbations.** If Urara at V11 i0050 climbed out to go back instead of sitting silent, R06 would end and R07 begin: hand first, then the consequence. V09 i0053 agrees. If the count at V12 i0036 were final, the first version still gave a sober word, against V10 i0117; the mended R05 gives a light or generous one, and R13 falls away for want of time.

**One rule traced.** R08 was followed from its occasions (V03 i0060, V05 i0072–i0073, V12 i0036–i0038, i0188) through P15, the exceptions and the revision table. The contradicted forecast is visible at each step.

**Quotations, form and portrait.** All quotations of model and map were found in the page notes at a cited page. The thirteen headings and the rule labels are complete. The model declares where it departs from the portrait, in separating the hand from the question.

**Limits of this audit.** Several mended sentences follow wording proposed by the auditor; for these the recheck is no independent judgement. A fifteenth native page, V11 i0191, was opened for the audit; other locators were checked against the page notes. During the audit the reason given under P04 and the rows T03 and T05 in section 5 were made more exact, and point 2 in section 4 was completed. No outcome changed.

**After acceptance.** After the last look of the tester six wordings in sections 1 to 3, 10 and 13 of the model were shortened, to keep it within its size. No rule, status or locator was touched. These edits were read by the integrator of the project and not by the tester. No outcome and no verdict of this record is changed.
