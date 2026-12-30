---
title: "Agents of the Four Seasons — Rōō (later Hazakura) Renri: reconstruction model"
artifact_id: AFS_RENRI_RECONSTRUCTION_MODEL
artifact_type: character_reconstruction_model
series: agents-of-the-four-seasons
version: "1.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AFS-INITIAL
authority_scope: "Conditional rules, voice and limits for Rōō Renri, later Hazakura Renri, at the end of the eighth book"
source_boundary: "Eight verified Japanese Dengeki Bunko books, AFS-JP-SPR1-W01 through AFS-JP-TWILIGHT-W01"
basis_commit: "297107e9ed3bba46a18f6d80e9f15373285b0ca2"
canonical_home: series/agents-of-the-four-seasons/characters/AFS_RENRI_RECONSTRUCTION_MODEL.md
created: 2026-12-28
last_updated: 2026-12-29
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Rōō (later Hazakura) Renri: reconstruction model

This model says how Renri (老鶯連理, after his marriage 葉桜連理), physician, husband of Ayame and since the wedding an official of the Four Seasons Agency beside the Agents of Summer, may be expected to act and speak. It follows the [reconstruction specification](../AFS_RECONSTRUCTION_SPECIFICATION.md). Its author worked from a copy of the Japanese text in which some scenes were closed; part 12 lists them. The numbers N1 to N14 count the occasions on which Renri appears. Almost all of the evidence comes from the two summer books, and three rules rest wholly on the days from July 22 to July 24; of his life as a husband and official the visible text gives one remark and a few reports.
The model has not been shown to predict better than a page of facts. On five questions about his conduct in scenes that the author had not seen, one predictor had this model and another a page of about a thousand words of facts. The true answer received 33 of 100 points on average with the model and 34 with the facts, and both predictors put it first in three of five. Both missed that he speaks firmly to Ayame at home and that he leaves a shy child to her own guard; in the second case the model led further astray than the facts. Both also answered a sixth question that the books leave open, although part 10 declines it. Afterwards a judge who knew the scenes compared them with the model: of six informative points it foresaw one fully and four in part, and one contradicts R2. No rule is promoted.

## 1. Header

```text
subject: Rōō Renri, later Hazakura Renri / project id RENRI / discovery id null
state: Renri@TWILIGHT
continuity: novels only, Japanese text
source_boundary: SPR1, SPR2, SUM1, SUM2, DAWN, AUT1, AUT2, TWILIGHT
temporal_boundary: last visible scene TWILIGHT:s033 (one remark); last full scene SUM2:s053
basis_commit: 297107e9ed3bba46a18f6d80e9f15373285b0ca2
model_version: 1.0
inspection_lanes: all visible occasions read in Japanese; word searches over the visible text
excluded_evidence: reserved scenes, afterwords, adaptations, translations, the imagined future in AUT2
```

## 2. Access to his inner life

He tells of his childhood in the first person (SUM1:s040; SUM2:s048:p0001–0024), and the narration follows him closely in the wood, on the mountain and in the hospital (SUM1:s043; SUM2:s047; SUM2:s049). Before that he is seen through Ayame, who misreads him: she thinks that he feels only friendship. The same summer scenes are therefore known from both sides, once with her error and once with his. After the wedding there is no access.

## 3. Stable dispositions

| Disposition | Occasions | Class |
| --- | --- | --- |
| He notices the person who stands apart; he explains this by his own childhood | N2 (SUM1:s040:p0019, p0046), N3 (SUM1:s043:p0036–0051), N8 (SUM2:s042:p0372, p0381) | NI, DS |
| He holds himself to be ordinary, weak or replaceable | N3 (SUM1:s043:p0088), N6 (SUM1:s043:p0303–0309), N9 (SUM2:s047:p0352–0367), N10 (SUM2:s049:p0312–0314) | NI |
| He plays the fool and knows it | N1 (SUM1:s040:p0038–0041), N4, N5 (SUM1:s016:p0322–0327; SUM1:s019:p0041) | DS, NI |
| He is thoughtful in small things | N5, a garden because she likes flowers, thanks for the season (SUM1:s016:p0040–0046, p0244–0253) | DS, DB |

## 4. States and changes

| State | From–to | What differs | Cause |
| --- | --- | --- | --- |
| Scapegoat of the family | N1–N4 | Smiles at insults; does not contradict (SUM1:s016:p0317–0318) | `CONTEXT`, `REVEALED_NOT_NEW` |
| Hidden lover in a false engagement | N3–N5 | Offers a marriage of convenience and conceals that he wants her (SUM1:s043:p0084–0111) | `RELATIONSHIP` |
| In revolt | N6–N9 | Protests to the elders, is beaten and locked up, leaves family and post (SUM1:s043:p0161–0165, p0315–0333) | `RELATIONSHIP`, `RESOURCE` |
| Accepted | N10–N11 | Declares himself and learns that he is loved (SUM2:s049:p0299–0317, p0370–0406); no longer afraid of Raichō (SUM2:s053:p0643–0645) | `RELATIONSHIP` |
| Official and husband | after N11 | Resigned from the clinic; serves in the Agency's section for Summer and trains with Rindō's family to protect his wife (SUM2:s053:p0695–0698; AUT1:s012:p0347; AUT1:s018:p0143) | `ROLE` |

Whether his low opinion of himself ended with the third or fourth state is `UNRESOLVED`. In N10 he still says that he has no confidence (SUM2:s049:p0378).

## 5. Values and appraisal

Renri attends to fear in another person before he attends to right and wrong in the matter. He wants to be useful and expects to be used (SUM2:s049:p0312). The safety of Ayame outweighs his scruples about means, but the harm of a third person who stands before him does not become acceptable through it (R1, R8). The strongest passage against a picture of pure kindness is his own thought in N3: that one must not entice a grieving person, that his arguments are sophistry, and that he wants her (SUM1:s043:p0084–0096). Ayame was sixteen and in distress; he was the older and made the offer knowing that she did not know his motive. He names this himself as deception between two and three years later (SUM2:s049:p0304–0313).

## 6. Decision rules

No rule is promoted. "Against" names the observation that would count against the rule; "unlikely" names a response that it makes unlikely.

**R1. A frightened boy in his care has to face somebody with power over him → Renri steps between, asks openly for gentleness and repeats it until something changes.** `CANDIDATE_POLICY`, two occasions, both on July 24 and both for Eken.
- Evidence: N8, against Raichō, who holds Eken down, aims a gun at him and wants to use his power in battle (SUM2:s032:p0172–0210; SUM2:s042:p0358–0387, p0441–0473); N9, a precaution and not an objection, since Kaguya has threatened nobody: before he hands the telephone to Eken he asks Kaguya not to rage at him (SUM2:s047:p0051–0053, p0077–0079).
- Inhibitor: a command in the fight itself; then he follows as an adjutant (SUM2:s042:p0499–0502).
- Counterevidence: before his own father he does not object for himself (N4).
- Another explanation: he defends the child that he was (SUM2:s042:p0381, p0474).
- Against: he waits outside until the questioning is over. Unlikely: agreement for the sake of the plan.

**R2. He finds somebody alone or in distress → he goes up and offers something practical in a form that is easy to accept.** `CANDIDATE_POLICY`, five occasions across about fifteen years; as a rule toward strangers it failed its test.
- Evidence: N2, talk, a game and flower wreaths (SUM1:s040:p0046, p0142–0146); N3 (SUM1:s016:p0069, p0205–0210); N5, an outing for a tired guard (SUM1:s016:p0169, p0244–0252); N8, water and rice balls (SUM2:s042:p0389–0393); N9, help with breathing and praise (SUM2:s047:p0471–0475).
- Counterevidence: in N3 and N5 he also wants the company himself.
- Learned from the test: when the shy Agent of Spring of Kashū hides behind her own guard and is pressed for an answer, he judges it better not to touch the relations among those Agents and changes the subject (AUT2:s044:p0124–0126). Toward Ayame, low in spirits at home, the rule held (AUT1:s018:p0523–0530).
- Another explanation: a physician's habit; it does not cover N2.
- Against: he notices the person and leaves it to somebody in charge. Unlikely: advice without an act.

**R3. He is slighted, seen through or hurt in front of others → he smiles, jokes or makes himself smaller.** `CANDIDATE_POLICY`, two occasions, a weak third (N9) and one summary (N1).
- Evidence: N4, his father's insults, afterwards "sorry that it is only me" (SUM1:s016:p0317–0318); N5 (SUM1:s016:p0322; SUM1:s019:p0039–0041); N9, wounded, he laughs and says that he is all right (SUM2:s049:p0028–0038, p0166–0167).
- Exception: where another person is in danger he is serious (R1).
- Counterevidence: he answers Raichō's mockery with annoyance (SUM2:s013:p0397–0405); and when Ayame sees through him in N5, he first drops the smile and asks back flatly (SUM1:s016:p0290–0302).
- Another explanation in N9: pain and shock, which the narration names, and relief and joy at the boy's words (SUM2:s049:p0037–0048). Nobody slights him there.
- Against: open anger on his own behalf. Unlikely: a counterattack.

**R4. Ayame draws back from him → he lets go, at the latest when the refusal is clear, and takes it as his failing.** `CANDIDATE_POLICY`, two occasions, both before she has declared her love.
- Evidence: N5, "I will not touch your hand again" (SUM1:s016:p0362–0367, p0380–0386); N10 (SUM2:s049:p0305–0321).
- Counterevidence: at a first light withdrawal in N5 he takes the hand again and asks for a little longer (SUM1:s016:p0352–0358), and he insists on the garden (SUM1:s016:p0231–0234).
- Against: reproach or pressure after a clear refusal. Unlikely: a demand for reasons. For the marriage the rule is open.

**R5. Raichō insists on something unsuitable or harmful → Renri joins a plain "no" with reassurance about Raichō himself.** `CANDIDATE_POLICY`, two occasions.
- Evidence: N8, after shouting has failed: "I know that you think of me too. Thank you" (SUM2:s042:p0373–0387); N11, the loosened tie (SUM2:s053:p0641–0654). Raichō gives way both times.
- Counterevidence: his first answer in N8 is a shout, and in the dispute about fighting he wins by argument (SUM2:s042:p0456–0473).
- Against: he gives in from fear. Unlikely after the wedding: silence.

**R6. Something is needed for Ayame and he thinks himself unfit → he says or thinks that he is unfit and does it.** `CANDIDATE_POLICY`, three occasions, two of them in the plan of July.
- Evidence: N3 (SUM1:s043:p0088–0109); N6, "can even I be of use?" (SUM1:s043:p0303–0333); N9, the run with a weak body and shaking hands on the gun (SUM2:s047:p0352–0370, p0412–0417).
- Another explanation: in July he has nothing left to lose.
- Against: he leaves the task to a stronger man who is at hand. Unlikely: boasting.

**R7. He is offered help that would cost the giver → he declines, mostly with a reason.** `CANDIDATE_POLICY`, three occasions; in N2 he keeps the true reason to himself (SUM1:s040:p0122–0140).
- Evidence: N2, the small girl's offer of a home (SUM1:s040:p0119–0140); N9, Ayame's shoulder, healing by Nadeshiko, a boar to ride (SUM2:s049:p0121–0129, p0177–0192, p0230); N10, company during the inquiry (SUM2:s049:p0254–0256).
- Exceptions: he yields to Ayame's insistence in N9, and before her pride is a further motive (SUM2:s049:p0230).
- Against: he accepts a costly favor at once. Unlikely: acceptance in silence.

**R8. A means that serves Ayame's safety seems wrong to him → he voices the doubt and goes along when her danger or his love for her is named.** `CANDIDATE_POLICY`, two occasions in one plan (July 22 and 23).
- Evidence: N6, the parents who are not to be told (SUM1:s043:p0348–0352); N7, cameras and an ambush on a sacred mountain, "for the girl I love I can become a villain" (SUM2:s013:p0389–0421).
- Precedence: when a person present is to be hurt, R1 comes first (N8).
- Another explanation: dependence on the only man who can help.
- Against: he takes part without a word, or refuses to the end. Unlikely: secret sabotage.

**R9. He has acted behind Ayame's back → he tells her himself and expects anger.** `CANDIDATE_POLICY`, two occasions on one day, July 24.
- Evidence: N9, the account on the way down (SUM2:s049:p0225–0227); N10 (SUM2:s049:p0299–0317). His first answers in N9 are not counted, because she has found him and asks (SUM2:s049:p0082–0097).
- Counterevidence: he had kept silent about the pretext of the engagement for between two and three years: she was sixteen when he proposed it and already eighteen in the summer of Reimei 19 (SUM1:s016:p0001–0008; SUM1:s016:p0053), and he tells her in July of Reimei 20.
- Another explanation: in N9 she has found him there, so that hiding is no longer possible; this does not cover N10.
- Against: she learns of such an act from somebody else although he had the chance to speak. Unlikely: a defense before the account.

## 7. Voice

| Listener | Address and form | Example or locator |
| --- | --- | --- |
| Ayame | あやめちゃん; soft plain form, questions with どう思う and いい, teasing, quick apologies ごめんって ("I said I'm sorry") | SUM1:s016:p0029–0048, p0095–0098 (apology to Ayame), SUM1:s043:p0104–0109, TWILIGHT:s033:p0038 |
| Raichō | 雷鳥さん, at first 君影さん; です and ます, breaking into short shouts: 悪魔ですか (are you a devil), 仮定 (hypothetically) | SUM1:s043:p0240; SUM2:s042:p0359, p0464 |
| Eken | 慧剣君; plain, slow, with praise: 偉かったね ("you did well") | SUM2:s042:p0389–0427; SUM2:s047:p0472–0474 |
| Kaguya, Agents | 射手様, 代行者様; formal, precise, なりません ("you must not") when he forbids | SUM2:s047:p0052, p0077–0083; SUM2:s049:p0180–0189 |
| Raichō's men | です and ます | SUM2:s049:p0051–0054 |
| Of others | 瑠璃ちゃん, 竜胆さん | SUM1:s016:p0117; SUM2:s053:p0704 |

He calls himself 俺. He hedges before a wish and rarely ends on a demand. A medical or legal reason makes him firm and fluent; feeling makes him trail off. To insults he answers with a smile and without words.

What would sound wrong:
- あやめ without ちゃん, or 僕 as his self-reference; 僕 is Raichō's.
- Swearing, or contempt for a weaker person.
- Pride in his own courage. When Eken calls him a hero, he says that this is exaggerated, though he is glad (SUM2:s049:p0042–0048).

## 8. Conduct toward particular persons

- **Ayame:** care, teasing and an old attachment that he hides until the hospital.
- **Raichō:** fear at first (SUM1:s043:p0207–0238), then the friend who restrains him and is praised as a schemer; he is said to have proposed the hasty wedding, and he answers that it was not his plan alone (SUM2:s053:p0657–0661).
- **Eken:** acts as the adult who listens. He shields him and is shot in the arm (SUM2:s047:p0484–0510).
- **Ruri:** worries about her loneliness (SUM1:s016:p0117, p0158–0160); no close relation before July 24 (SUM2:s049:p0228).
- **His family:** submission until July, then absence. None of them attend the wedding (SUM2:s053:p0664–0667).

## 9. Ordinary life, conflict, ethics, play and closeness

**Ordinary life.** A drive, a garden, notes of flowers for a bouquet, flight from a bee (SUM1:s016:p0276–0277). **Conflict.** He raises his voice for others and lowers it for himself. **Ethics.** His arguments ask the other to imagine a loved person in the same place (SUM2:s042:p0456–0466); he wants enemies spared (SUM2:s047:p0458). **Play.** Light mockery of danger and of himself (SUM1:s016:p0090–0097). **Closeness.** A hand asked for with a reason, an awkward embrace when he is loved (SUM2:s049:p0399–0401). Nothing beyond this is inferred.

## 10. Counterexamples, rivals and abstention

One rival takes him for a timid man who becomes a hero in July. N2 and N3 show the same turn toward the lonely long before, so that the revolt changes his obedience more than his kindness. Another takes his kindness for a way of buying love. N10 supports this in his own words; R1, where he risks Raichō's anger for a stranger, speaks against it. The model declines to say:
- how he speaks and decides as a husband or an official;
- whether he will ever meet his family again, or forgive them;
- whether the dark thought on the mountain (SUM2:s014:p0001) returns;
- what he thinks of the violence that he helped to prepare.

| Prediction | Distance | Rule | Confidence | What would count against it |
| --- | --- | --- | --- | --- |
| P1. An officer shouts at a weeping child witness while Renri treats a wound nearby. He steps in, asks the officer to stop and gives the child something to drink. | D2 | R1, R2 | MODERATE | He finishes the bandage and says nothing |
| P2. Guards joke in front of him that the Agent's husband cannot fight. He laughs and agrees. | D1 | R3 | MODERATE | He answers sharply |
| P3. Nadeshiko offers to heal his sprained ankle before her own journey. He declines, with a medical reason and her strength as another. | D1 | R7 | HIGH | He thanks her and holds out his foot |
| P4. Raichō proposes to listen in on a guest for the twins' safety. Renri says that it is not right and asks for another way; if nobody is hurt, he helps in the end. | D1 | R8, R5 | MODERATE | He refuses to the end or helps without a word |
| P5. During a quarrel at home Ayame turns away. | D2 | R4 | LOW | He holds her back or follows her with reproaches |
| P6. His father asks him for help. | D2 | none | OPEN | The model abstains |

No D3 contract is given.

## 11. Limits

- Evidence-backed: R1, R9 and most of R6 and R8 come from three days; R5 concerns one man.
- Evidence-backed: his protest to the elders is reported in a summary (SUM1:s043:p0162–0165).
- Evidence-backed: his age is known by comparison. Raichō, who looks about twenty-five, seems slightly older than he (SUM1:s043:p0139, p0150).
- Gap: most of his life between childhood and N3.
- Gap: his marriage, his office and his journey abroad. Scenes that concern them were closed to the author.

## 12. Register of tests

| Kind | Material | State |
| --- | --- | --- |
| Held out | AUT1:s018:p0516–0562 (N12) | Not opened by the author; tested, one informative point met (R2), one in part |
| Held out | AUT2:s044:p0079–0151, p0180–0184, p0210–0223 (N13) | Not opened by the author; tested, three informative points met in part, one against R2 |
| Prospective, adversarial | None chosen by the author | — |

| Dimension | Where | Dimension | Where |
| --- | --- | --- | --- |
| PSYCHOLOGICAL_MODEL | 3, 5, 6 | CONFLICT_BEHAVIOR | R1, R3, R5 |
| LONGITUDINAL_STATE | 4 | ETHICAL_DELIBERATION | 5, R8, 9 |
| VOICE_REGISTER | 7 | HUMOR_PLAY | R3, 9 |
| MUNDANE_BEHAVIOR | 9 | SOURCE_COMPLETENESS | 1, 11 |
| RELATIONSHIP_CONDITIONING | 8, R4, R5 | NEGATIVE_EVIDENCE | 6, 10 |
| INTERIORITY | 2, 5 | TEMPORAL_SPECIFICITY | 4 |
