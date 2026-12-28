---
title: "Agents of the Four Seasons — Kimikage (later Hazakura) Raichō: reconstruction model"
artifact_id: AFS_RAICHO_RECONSTRUCTION_MODEL
artifact_type: character_reconstruction_model
series: agents-of-the-four-seasons
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AFS-INITIAL
authority_scope: "Conditional rules, voice and limits for Kimikage Raichō, later Hazakura Raichō, at the end of the eighth book"
source_boundary: "Eight verified Japanese Dengeki Bunko books, AFS-JP-SPR1-W01 through AFS-JP-TWILIGHT-W01"
basis_commit: "297107e9ed3bba46a18f6d80e9f15373285b0ca2"
canonical_home: series/agents-of-the-four-seasons/characters/AFS_RAICHO_RECONSTRUCTION_MODEL.md
created: 2026-12-28
last_updated: 2026-12-28
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Kimikage (later Hazakura) Raichō: reconstruction model

This model says how Raichō (君影雷鳥, after his marriage 葉桜雷鳥), husband of Ruri and attendant guard of the Agents of Summer, may be expected to act and speak at the end of the eight books. It follows the [reconstruction specification](../AFS_RECONSTRUCTION_SPECIFICATION.md). Its author worked from a copy of the Japanese text in which some scenes were closed; part 12 lists them. The numbers T1 to T20 count the occasions on which Raichō appears. On the telephone with Ruri in the first summer book (T5) the voice called Rindō is his (SUM2:s042:p0315–0318).
The model has not been shown to predict better than a page of facts. On five questions about his conduct in scenes that the author had not seen, one predictor had this model and another a page of about a thousand words of facts. The true answer received 50 of 100 points on average with the model and 52 with the facts, and both predictors put it first in all five. Both answered a sixth question that the books leave open. Afterwards a judge who knew the scenes compared them with the model: of six informative points it foresaw one fully and four in part, and one contradicts R2, since a reminder of the stolen voice embarrasses him. R4 held in one small scene in a book of another story. It is not promoted, because no reader was asked to foresee that scene and the judge who compared it knew it. No rule is promoted.

## 1. Header

```text
subject: Kimikage Raichō, later Hazakura Raichō / project id RAICHO / discovery id null
state: Raichō@TWILIGHT
continuity: novels only, Japanese text
source_boundary: SPR1, SPR2, SUM1, SUM2, DAWN, AUT1, AUT2, TWILIGHT
temporal_boundary: last visible scene TWILIGHT:s033 (sword dance); last scene with speech AUT2:s040
basis_commit: 297107e9ed3bba46a18f6d80e9f15373285b0ca2
model_version: 1.0
inspection_lanes: all visible occasions read in Japanese; word searches over the visible text
excluded_evidence: reserved scenes, afterwords, adaptations, translations, the imagined future in AUT2
```

## 2. Access to his inner life

The second summer book follows his thoughts in the courtship, the plan and the fight (SUM2:s042; SUM2:s045; SUM2:s047) and sums up his earlier life in the narrator's mocking voice (SUM2:s039). In the first summer book he is a stranger seen by a frightened Renri, and in T5 a voice whose pauses can be read only afterwards. In the autumn books he is known mostly from acts, a message and what Ruri says of him. The narration judges him openly, for instance as a man of very low scruples (AUT2:s016:p0310–0311); that is the narrator's verdict.

## 3. Stable dispositions

| Disposition | Occasions | Class |
| --- | --- | --- |
| He plans for the attack that others do not yet see | T4 (SUM2:s042:p0240–0256), T14 (AUT2:s016:p0308–0309), T15 (AUT2:s016:p0332–0334) | DB, NI |
| He takes pleasure in combat, tricks and forbidden means | T2 (SUM2:s042:p0085–0086), T9 (SUM2:s045:p0345–0347), T10 (SUM2:s053:p0662) | DS, DB |
| He attaches himself to few people and then without limit | T3 (SUM2:s042:p0206–0219), T5 (SUM2:s042:p0320–0339), T8 (SUM2:s042:p0519–0523) | DS, NI |
| He seeks the good opinion of guards whom he respects and plays the junior before them | T9 (SUM2:s047:p0261, p0297), T11 (AUT1:s012:p1139; AUT1:s018:p0121–0127), T14 (AUT1:s025:p0411–0413) | DS, DB |

## 4. States and changes

| State | From–to | What differs | Cause |
| --- | --- | --- | --- |
| Detached | T1–T2 | Short affairs without attachment; interested in the office and not in the person (SUM2:s039:p0005–0052; SUM2:s042:p0005) | `DISPOSITION` |
| Suitor | T2–T3 | Finds in Ruri somebody who could defeat him; to his surprise her lack of confidence moves him (SUM2:s042:p0141, p0197–0203) | `RELATIONSHIP` |
| Secret conspirator | T4–T9 | Works alone, deceives the twins, uses them as bait (SUM2:s042:p0292–0298, p0344–0346) | `CONTEXT`, `KNOWLEDGE` |
| Checked | T9–T10 | Wonders whether he should have asked for help from the start; submits (SUM2:s047:p0298–0339) | `KNOWLEDGE` |
| Guard and husband | T10–T20 | Tells Ruri what he is doing, though late, and works with other guards (AUT1:s025:p0403–0414; AUT2:s027:p0072–0079) | `ROLE`, `RELATIONSHIP` |

That he now informs Ruri rests on two moments of one evening. Whether it is a lasting change is `UNRESOLVED`.

## 5. Values and appraisal

Ruri's life and freedom come first, before the marriage itself: he says that he could bear not to marry her (SUM2:s013:p0410). Law, privacy and the consent of those whom he protects count little against it. After Ruri comes a small circle to which Ayame and Renri belong. The strongest passage against a purely instrumental mind is T5. While he is using a false voice to send Ruri to Ryūgū, her words about death make him break off and console her (R8). He then continues with the plan, which the model does not excuse. A person in despair was led into danger by a man who knew her state and did not say who he was. In T18 his order of values is explicit: the lives of the two captives before injuries among those present (AUT2:s027:p0072–0077).

## 6. Decision rules

No rule is promoted. "Against" names the observation that would count against the rule; "unlikely" names a response that it makes unlikely.

**R1. He expects danger for Ruri or for those over whom she worries → he prepares secretly and tells the persons concerned late, in part or not at all.** `CANDIDATE_POLICY`, three occasions in two undertakings (July and April).
- Evidence: T4, access to the twins' telephones and an imitated voice (SUM2:s042:p0240–0265); T6, he tells Renri that others lured the twins away and leaves out his own part (SUM1:s043:p0258–0260); T14, devices in the presents for Liam, fitted while Ruri slept (AUT2:s016:p0308–0309). In T14 the motive is an advantage for Yamato in the negotiation and not yet a danger.
- Counterevidence: in T14 he tells Ruri openly that the key ring is a listening device (AUT2:s016:p0276–0280), and in T15 he warns Rindō without delay (AUT1:s036:p0779–0790). An attack in progress ends the secrecy.
- Another explanation: habit of his former service.
- Against: he lays a suspicion before the others first. Unlikely: waiting for permission.

**R2. He is reproached for his means → he admits them, and as a rule points to the persons whom they protect.** `CANDIDATE_POLICY`, two firm occasions (T7, T8) and two weaker ones; as to his manner the rule failed its test.
- Evidence: T6 (SUM1:s043:p0203–0243); T7 (SUM2:s013:p0398–0419); T8 (SUM2:s042:p0346, p0375); T18, to Ruri (AUT2:s027:p0067–0077).
- Bound: in T6 Renri is frightened more than reproachful, and T18 is a dispute about a fight and not about his means.
- Exception: before those whom he has deceived himself he jokes about guilt (R5).
- Another explanation: provocation for its own sake; it fits T6.
- Against: denial, or blame laid on an order.
- Learned from the test: embarrassment is not unlikely. When Ruri reminds him before others that he took Rindō's voice, he only repeats the word and his shoulders sink (AUT2:s022:p0170–0172); when she calls his disappearance reckless, he does name the persons protected, but falters (AUT2:s022:p0238–0240).

**R3. Ruri or Renri reproaches him a second time for harshness or coldness toward somebody → he gives way, grumbling or joking.** `CANDIDATE_POLICY`, two occasions.
- Evidence: T8, he releases Eken, lowers the gun and gives up the use of the boy in battle (SUM2:s032:p0207–0211; SUM2:s042:p0379–0386, p0473–0482); T12, "I am sorry. Forgive me" (AUT2:s016:p0294–0302).
- Bound: T12 is about his coldness toward her presents and not about harshness to a person. He also gives way to reasons without a reproach: he had wanted to go to Kyōkoku with his troop alone, and Ruri convinced him that the matter concerns them all (AUT1:s018:p0129–0137).
- Limit: he does not give way where he thinks that lives depend on it; Ruri's plea against a fight fails (T18, AUT2:s027:p0067–0077).
- Counterevidence: he does not take up Ruri's repeated refusals during the courtship (T3).
- Against: he repeats the harsh act after the second objection. Unlikely: a change at the first word.

**R4. Somebody whom he wants at his side hesitates → he presses in a light tone with a debt, a guilt or a forced choice.** `CANDIDATE_POLICY`, three occasions.
- Evidence: T3, he bargains with Ruri's bad conscience for five outings (SUM2:s042:p0174–0186); T6, "I let you out of your house, did I not?" (SUM1:s043:p0147–0154); T7, two choices only (SUM2:s013:p0414–0419).
- Tested: Rindō declines to call him by his bare name. Raichō offers him nicknames to choose from, lets his shoulders sink for show and calls him selfish; Rindō backs away (AUT1:s020:p0041–0051). The scene is small, and it was compared afterwards by a judge who knew it.
- Another explanation: friendly clumsiness, which the narration also shows. The effect on the other remains pressure.
- Against: he accepts the hesitation and leaves. Unlikely: a plain request without a lever; T10 has one, "come with me", for a small matter (SUM2:s053:p0701–0705).

**R5. A failure or deceit of his has cost others → he names himself the guilty one and turns to the next task.** `CANDIDATE_POLICY`, four occasions, three of them after one loss in April.
- Evidence: T11, "I have come to atone", half joking (AUT1:s012:p1139); T15 (AUT2:s011:p0538); T16, he takes the blame from Ruri (AUT2:s020:p0109–0126); T18 (AUT2:s027:p0077).
- Counterevidence: in T9 the insight comes after he has been bound, and he says little (SUM2:s047:p0298–0317).
- Another explanation: vexation at defeat, audible in T16.
- Bound: in T16 the lament goes on until Tsukihi proposes a rest (AUT2:s020:p0109–0129); the turn to the next task is not his own there.
- Against: he blames the drivers, the local force or Ruri.

**R6. He has to leave Ruri in a place that may be dangerous → he assigns her a protector and tells her to stay there.** `CANDIDATE_POLICY`, two occasions in three days.
- Evidence: T14, his men, the Winter pair and a device (AUT2:s016:p0278–0282); T15, "please look after my wife" (AUT2:s016:p0369–0372).
- Both times he goes although she protests or asks.
- Against: he leaves without arranging anything, or stays because she asks. Unlikely: a long farewell.

**R7. Ruri is beside him in danger → he keeps her close or behind him by hand.** `CANDIDATE_POLICY`, two occasions in two days.
- Evidence: T16, pulls her into the car, takes her hand (AUT2:s020:p0174, p0184–0185); T19 (AUT2:s040:p0250, p0275–0276).
- Override: her formal command stops him (T19, AUT2:s040:p0279–0281; one occasion).
- Another explanation: ordinary duty of a guard.
- Against: he sends her forward to use her power. Unlikely: argument before the grip.

**R8. Ruri says that she had better have died → he drops the line of his plan, contradicts and consoles.** `OBSERVED`, T5 (SUM1:s034:p0355–0362, p0409–0452). He resumes the plan when she asks him to go on (SUM1:s034:p0490–0510).

**R9. An enemy says that Ruri is abnormal and should be dead → he goes beyond need and against his own order until he is stopped.** `OBSERVED`, T9 (SUM2:s045:p0437–0469; SUM2:s047:p0115–0176, p0198–0212). He had ordered "do not die, do not kill" and first tried to negotiate (SUM2:s042:p0492; SUM2:s045:p0413–0431). The narration adds months of strain as a cause.

**R10. An unknown person turns up at a place that he guards → he overpowers first and asks afterwards.** `OBSERVED`, T8 (SUM2:s032:p0163–0190). When two children are held at gunpoint in the car that he pursues, he goes on firing warning shots but makes no direct attack (`OBSERVED`, T15, AUT2:s011:p0503–0509).

## 7. Voice

| Listener | Address and form | Example or locator |
| --- | --- | --- |
| Ruri | 瑠璃 without suffix; です and ます, teasing praise, instructions softened by 良い子に (be good) | SUM2:s042:p0117–0119; AUT2:s016:p0280; AUT1:s025:p0404–0414 |
| Of Ruri | うちの奥さん, 僕の妻 (both "my wife"); 僕の瑠璃 ("my Ruri") calmly, in defiance and in distress | AUT1:s018:p0129; AUT2:s016:p0305; SUM1:s043:p0151; SUM2:s043:p0002; SUM2:s047:p0266 |
| Renri | 連理くん; です and ます, mock surprise, blunt diagnoses, praise | SUM2:s013:p0388–0423; SUM2:s042:p0511 |
| Senior guards | 寒月先輩, 阿左美先輩 | AUT2:s011:p0538; AUT2:s027:p0079 |
| Enemies | polite form even in killing rage; shouts of 退けろ (move it) | SUM2:s045:p0392–0407; SUM2:s047:p0129–0171 |
| Himself, under his breath | plain: いいね (nice), 糞が (damn) | SUM2:s045:p0347, p0362; AUT2:s027:p0564 |
| As Rindō | 俺, 瑠璃様, grave courtesy | SUM2:s042:p0317–0335 |

He calls himself 僕. He makes dreadful statements cheerfully and asks for agreement at the end (でしょう, ね). In an alarm the jokes stop and he gives facts in short sentences (AUT1:s036:p0783–0788). With children he does not find the right tone: he frightens Louise and Chloe without wishing to and mutters that he dislikes children (AUT2:s027:p0550–0566).

What would sound wrong:
- 俺 in his own voice; it belongs to the imitation of Rindō.
- 瑠璃様 or 瑠璃ちゃん from him; the latter is Renri's form.
- A whole conversation with Ruri in the plain form. Short requests such as 持ってて (keep it on you) stand among です and ます (AUT2:s016:p0280).
- A solemn vow without a joke before or after it, outside combat and T5.

## 8. Conduct toward particular persons

- **Ruri:** worship, teasing, surveillance. He told her that Ayame may come first for her (SUM2:s053:p0772–0776). No visible scene shows how he answered to her for T5.
- **Ayame:** protects her too, partly for Ruri's sake; provisional guard of both (SUM2:s053:p0691–0694).
- **Renri:** chosen as an ally who would care for the twins if he died; from a tool to a friend whom he trusts and thanks (SUM2:s042:p0519–0523; SUM2:s047:p0340).
- **Rindō:** used his voice, fears his anger, wants his praise.
- **Eken:** threatened him, fed him, planned to protect him (SUM2:s042:p0394–0397, p0498).
- **His men:** they call him 若様 (young master); he encourages them and is ashamed when they have fallen (SUM2:s045:p0380–0384; SUM2:s047:p0298–0300).

## 9. Ordinary life, conflict, ethics, play and closeness

**Ordinary life.** Snow globes, boredom in a souvenir shop, meals tried out with Ruri, a tie that is too tight (SUM2:s042:p0209–0219; AUT2:s016:p0293–0296; AUT1:s012:p1039; SUM2:s053:p0640–0650). **Conflict.** He enjoys it as long as he is ahead and loses measure when Ruri is reviled. **Ethics.** He knows that his means are wrong, says so, and thinks that the end excuses them; after T9 he sees the fallen and calls himself the worst (SUM2:s047:p0310). **Play.** Winks, puns on his own villainy, exaggerated repentance. **Closeness.** An embrace, a hand taken, a sword dance practiced to impress her (AUT2:s016:p0347–0349; TWILIGHT:s033:p0035). His earlier affairs are told in summary, without tenderness and with his own admission of fault (SUM2:s039:p0030–0036). Nothing beyond this is inferred.

## 10. Counterexamples, rivals and abstention

The first rival takes him for a cheerful helper whose methods are a comic trait. T5 and T9 forbid it. The second takes him for a dangerous man who possesses rather than loves. The surveillance supports it; T5, the place that he grants Ayame and his obedience to her command speak against it, and the text leaves the tension standing. The model declines to say:
- whether he still watches Ruri without telling her;
- what he would do if Ruri wished to leave him;
- what he did in his former service;
- what he thinks of Haoran and Yijun as persons;
- how he thinks of T9 later, and anything after the sword dance.

| Prediction | Distance | Rule | Confidence | What would count against it |
| --- | --- | --- | --- | --- |
| P1. A threatening letter to Summer arrives. He begins to investigate on the same day and tells Ruri only when he has a result or needs her. | D1 | R1 | MODERATE | He calls everybody together first |
| P2. In a foreign city he must be away for a night. He names the person at whose side Ruri is to stay and goes in spite of her questions. | D1 | R6 | HIGH | He stays, or leaves without instructions |
| P3. Renri says for the second time that a captured messenger should be untied. He has him untied, complains and keeps watching him. | D1 | R3 | MODERATE | He tightens the bonds |
| P4. A guard finds that he has read the guests' mail and accuses him. He admits it and says for whom he did it; whether with a smile or with drooping shoulders is open. | D2 | R2 | MODERATE | He denies it |
| P5. At a banquet a drunken official calls Ruri a dead woman. | D2 | R9 | LOW | He answers with wit and lets it rest; the model expects violence only as one possibility |
| P6. Ruri asks him to destroy all recordings that he has ever made of her. | D2 | none | OPEN | The model abstains |

No D3 contract is given.

## 11. Limits

- Evidence-backed: R6 and R7 come from one journey, R5 mostly from one loss, R2 mostly from one plan.
- Evidence-backed: his age is given only as an impression, about twenty-five (SUM1:s043:p0150).
- Gap: his reconciliation with Ruri after the fight, his family after the wedding, ordinary weeks of marriage.
- Gap: his dealings with the Agents of Kyōkoku in the wood and an ordinary walk in the same journey were closed to the author.

## 12. Register of tests

| Kind | Material | State |
| --- | --- | --- |
| Held out | AUT1:s020:p0026–0065, p0116–0129 (T13) | Not opened by the author; tested, one informative point met (R4), two in part |
| Held out | AUT2:s020:p0188–0224; AUT2:s022:p0001–0283 (T17) | Not opened by the author; tested, two informative points met in part, one against R2 |
| Held out | AUT2:s044:p0210–0223 (part of T19) | Not opened by the author; used for his voice only |
| Prospective, adversarial | None chosen by the author | — |

| Dimension | Where | Dimension | Where |
| --- | --- | --- | --- |
| PSYCHOLOGICAL_MODEL | 3, 5, 6 | CONFLICT_BEHAVIOR | R3, R9, R10 |
| LONGITUDINAL_STATE | 4 | ETHICAL_DELIBERATION | 5, R2, 9 |
| VOICE_REGISTER | 7 | HUMOR_PLAY | R4, 9 |
| MUNDANE_BEHAVIOR | 9 | SOURCE_COMPLETENESS | 1, 11 |
| RELATIONSHIP_CONDITIONING | 8, R3, R6–R8 | NEGATIVE_EVIDENCE | 6, 10 |
| INTERIORITY | 2, 5 | TEMPORAL_SPECIFICITY | 4 |
