---
title: "Agents of the Four Seasons — Hazakura Ruri: reconstruction model"
artifact_id: AFS_RURI_RECONSTRUCTION_MODEL
artifact_type: character_reconstruction_model
series: agents-of-the-four-seasons
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AFS-INITIAL
authority_scope: "Conditional rules, voice and limits for Hazakura Ruri at the end of the eighth book"
source_boundary: "Eight verified Japanese Dengeki Bunko books, AFS-JP-SPR1-W01 through AFS-JP-TWILIGHT-W01"
basis_commit: "297107e9ed3bba46a18f6d80e9f15373285b0ca2"
canonical_home: series/agents-of-the-four-seasons/characters/AFS_RURI_RECONSTRUCTION_MODEL.md
created: 2026-12-28
last_updated: 2026-12-28
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Hazakura Ruri: reconstruction model

This model says how Hazakura Ruri (葉桜瑠璃), Agent of Summer, may be expected to act and speak at the end of the eight books, when she is married to Raichō and holds her office together with her twin sister Ayame. It follows the [reconstruction specification](../AFS_RECONSTRUCTION_SPECIFICATION.md). Its author worked from a copy of the Japanese text in which some scenes were closed; part 12 lists them. The numbers U1 to U42 count the occasions on which Ruri appears. In the kitchen of the summer palace (U9) the speaker called Ayame is Ruri in her sister's manner, as she later confesses (SPR1:s039:p0417–0425).
The model has not been shown to predict better than a page of facts. On five questions about her conduct in scenes that the author had not seen, one predictor had this model and another a page of about a thousand words of facts. Both gave the true answer 44 of 100 points on average and put it first in four of five. Both missed how she takes the remark that people at home dislike her, and both answered a sixth question that the books leave open. Afterwards a judge who knew the scenes compared them with the model: of seven informative points it foresaw none fully and all seven in part, mostly through the dispositions and the voice and hardly through the rules. No rule is promoted.

## 1. Header

```text
subject: Hazakura Ruri / project id RURI / discovery id null
state: Ruri@TWILIGHT
continuity: novels only, Japanese text
source_boundary: SPR1, SPR2, SUM1, SUM2, DAWN, AUT1, AUT2, TWILIGHT
temporal_boundary: last visible scene TWILIGHT:s033 (Conference of the Four Seasons)
basis_commit: 297107e9ed3bba46a18f6d80e9f15373285b0ca2
model_version: 1.0
inspection_lanes: all visible occasions read in Japanese; word searches over the visible text
excluded_evidence: reserved scenes, afterwords, adaptations, translations, the imagined future in AUT2
```

## 2. Access to her inner life

Her thoughts are given at length twice in the first person (SUM1:s031:p0003–0036; SUM1:s053:p0010–0017) and in the third person while she is dying, on the telephone and on the mountain (SPR2:s033:p0258–0298; SUM1:s034:p0355–0380; SUM1:s056:p0156–0221). Apart from the childhood memory in SUM1:s053 these passages belong to one spring and summer. For the courtship the text looks through Raichō's eyes, and in the two autumn books mostly through Tsukihi, Rōsei, Nadeshiko or the narration. Her thoughts as a wife are therefore known from her words and hardly from within.

## 3. Stable dispositions

| Disposition | Occasions | Class |
| --- | --- | --- |
| She wants closeness and asks for it aloud | U1 (SUM1:s012:p0082), U11 (SPR1:s039:p0733–0746), U26 (SUM2:s053:p0740–0778) | DS, DB |
| She acts before she has finished thinking; the narration calls this inborn | U7 (SUM2:s042:p0157), U19 (SUM1:s034:p0523–0536), U34 (AUT1:s036:p0313–0314) | DB, NI (narrator) |
| She holds herself to be of little worth behind a loud front | U7 "a weak card" (SUM2:s042:p0190–0192), U15 (SUM1:s031:p0017–0032), U35 (AUT1:s036:p0385–0387) | DS, NI |
| She wants friends and counts the few she has | U4 (SUM1:s012:p0315–0320), U11 (SPR1:s039:p0745), U14 (SPR2:s038:p0150) | DS |

## 4. States and changes

| State | From–to | What differs | Cause |
| --- | --- | --- | --- |
| Child chosen as Agent | U1–U5, told in SUM1 | Hides, clings, refuses the shrine; Ayame's offer to be her guard is accepted (SUM1:s012:p0292–0301) | `ROLE`, `REVEALED_NOT_NEW` |
| Strike in the summer palace | SPR1 | Three months behind a door because Ayame will marry and leave (SPR1:s035:p0230–0232) | `RELATIONSHIP` |
| Revived, Ayame also Agent | SPR2 end–SUM1 | Guilt that she lives; this thought is withheld from the family (SUM1:s031:p0028–0036) | `KNOWLEDGE`, `ROLE` |
| Reconciled | SUM1:s056–SUM2 | Ayame says that she likes dancing with her (SUM1:s056:p0192–0222); the wish for a double wedding is spoken aloud (SUM2:s013:p0342) | `RELATIONSHIP` |
| Married | SUM2:s053–TWILIGHT | Parts from Ayame for a journey by joint decision (AUT1:s018:p0137–0138); first command to her new guard (AUT2:s040:p0279–0280) | `RELATIONSHIP`, `CONTEXT` |

Whether the guilt of the third state has ended is `UNRESOLVED`; no later visible passage returns to it.

## 5. Values and appraisal

Ruri says that she does not give summer for the world but because Ayame likes to see summer flowers (SPR1:s039:p0784–0786). The strongest passage against taking this as the whole truth is her own act later in the same spring: she orders Ayame to save Nadeshiko and not her, and dying she thinks that she did what had to be done "as a human being" (SPR2:s030:p1106–1114; SPR2:s033:p0293). What she notices first is whether somebody is wanted, left out or frightened. She judges a proposal by the persons it would hurt and is impatient with rank, forms of office and technical words (AUT1:s036:p0325, p0544–0558). A friend's danger overrides her own safety; exhaustion and the needs of helpers restrain her once somebody names them (AUT2:s020:p0031–0036).

## 6. Decision rules

No rule is promoted. "Against" names the observation that would count against the rule; "unlikely" names a response that it makes unlikely.

**R1. Somebody present calls Ayame weaker or guilty → Ruri contradicts to that person's face.** `CANDIDATE_POLICY`, three occasions.
- State and stakes: any state; the remark strikes the person on whom she relies. Rank does not hold her back.
- Evidence: U6, a suitor who says that he is stronger is told that he is weak and that she hates people who run Ayame down (SUM2:s042:p0029–0052, p0068; seen by Raichō); U17, the village head (SUM1:s034:p0098–0105); U23, Ayame herself, who names her own failure (SUM2:s013:p0146–0148).
- Inhibitor: a blow at her own right to live. After "a dead person should be silent" she trembles and Ayame speaks (SUM1:s034:p0107–0119).
- Counterevidence: in the strike she herself says that she does not need such an attendant (SPR1:s035:p0185). The rule covers the words of others.
- Another explanation: loyalty to the family in general, since in U17 she defends her parents first.
- Against: she lets such a remark stand. Unlikely: polite silence and a complaint afterwards.

**R2. Harm to Ayame goes back to Ruri's office or death → she names herself as the cause and asks pardon.** `CANDIDATE_POLICY`, three occasions.
- Evidence: U5, the calluses on Ayame's hand (SUM1:s012:p0331–0332); U16 (SUM1:s019:p0127–0134); U19, to the voice on the telephone (SUM1:s034:p0378–0380). U18 is not counted: through the closed door she apologizes for not having known what Ayame did for her (SUM1:s034:p0155–0159), and it is the narration that names her return as the cause (SUM1:s034:p0168).
- Inhibitor: Ayame cuts her short (SUM1:s019:p0138).
- Counterevidence: in the strike, "I am the one who suffers more" (SPR1:s035:p0201).
- Another explanation: she asks for reassurance.
- Against: she treats the loss as fate or as Ayame's own choice. Unlikely after her revival: a claim that she has the harder lot.

**R3. Somebody, friend or not, is in danger and Ruri has a means → she offers herself or her animals unasked.** `CANDIDATE_POLICY`, three occasions in three books.
- Evidence: U13, the search for Nadeshiko, whom she hardly knows then (SPR2:s030:p0878, p0891, p0902, p1045); U28, the journey to Kyōkoku (AUT1:s018:p0022–0033, p0133); U41, the buried (AUT2:s040:p0287–0292).
- Inhibitor: shock. After the second abduction she weeps and repeats "why" until Rōsei tells her twice that she can search (U37, AUT2:s020:p0041–0100).
- Counterevidence: she and Ayame first declined the meeting in Kyōkoku; no friend was known to be in danger from it then (AUT1:s012:p1065–1077).
- Another explanation: interest of her own. In U13 it was also safer to go along. Her offer to Kaguya is not counted, because the twins then want a second chance after a failed night (SUM2:s013:p0238–0250).
- Learned from the test: for two frightened strangers she offers to take the blame upon herself (AUT2:s022:p0231, p0250). It belongs to the same journey as U28 and U41 and promotes nothing.
- Against: she sees the means and waits to be asked. Unlikely: reference to another department.

**R4. Somebody has to be rescued and her own guard hesitates to leave her or puts her safety first → she gives a command.** `CANDIDATE_POLICY`, two occasions with two guards.
- Evidence: U13, to Ayame (SPR2:s030:p1100–1114); U41, to Raichō and all present (AUT2:s040:p0275–0281). The word of command is marked as rare in the first case and as the first to him in the second. Both obey. In U13 Ayame wavers between two courses, and Ruri first cries out to her in fear (SPR2:s030:p1093–1105).
- Exceptions: where no rescue hangs on it she lets herself be drawn into the car and led by the hand (AUT2:s020:p0174, p0184–0185).
- Another explanation: in U41 she wants common counsel more than resistance to her guard.
- Against: she lets herself be led off while the friend is in reach. Unlikely: secret disobedience in place of an open order.

**R5. She is about to be parted from a person on whom she leans → she holds on or asks for more time.** `CANDIDATE_POLICY`, three occasions and one weaker one.
- Evidence: U2 (SUM1:s012:p0177–0184); U11, Hinagiku and then Ayame (SPR1:s039:p0730–0746, p0790–0792); U26 (SUM2:s053:p0740–0778); weaker, U32, a protest called after Raichō (AUT2:s016:p0281). U36 is only a stunned question and is not counted (AUT2:s016:p0371).
- Exceptions: she leaves Ayame's closed door after a while (SUM1:s034:p0197–0199), and for Nadeshiko's sake she travels without her (AUT1:s018:p0138, p0147).
- Another explanation: in U32 surprise and fear for him.
- Against: a parting that she did not choose and passes without a word. Unlikely: a composed farewell on the first attempt.

**R6. She learns that a recent word or act of hers has struck somebody → she apologizes, mostly at once and often with what she had meant.** `CANDIDATE_POLICY`, seven occasions: five at once, one after days (U7), one where she only believes that she has hurt Ayame (U22).
- Evidence: U4 (SUM1:s012:p0317–0318, summary); U7 (SUM2:s042:p0149); U10 (SPR1:s039:p0417, p0431–0434); U19 (SUM1:s034:p0455–0461); U22 (SUM1:s056:p0159–0183); U23 (SUM2:s013:p0230–0231); U38 (AUT2:s020:p0035–0038, p0107).
- Bound: in U10 she has been caught. She says that she is sorry, then defends herself without embarrassment and asks to be forgiven because she has now apologized (SPR1:s039:p0417–0434).
- Inhibitor: an apology that is not accepted turns into a quarrel (U4). Within the quarrel with Ayame no apology comes for three months, and she slams the door before Hinagiku without one (SPR1:s035:p0208).
- Precedence: R2 concerns what she is, R6 what she has just done. Where one sentence could set off both, as in U22, the form is that of R6.
- Against: she justifies herself first. Unlikely: denial.

**R7. A thought of hers would hurt her family or those who saved her → she keeps it from them.** `CANDIDATE_POLICY`, three occasions, all in the months between her revival and the end of July.
- Evidence: U15, she says "I am very lucky" in place of what she thinks (SUM1:s031:p0017–0032); U19, she asks the supposed Rindō for secrecy and will not tell the family (SUM1:s034:p0480–0488); U22, the question whether Ayame can love her as her victim remains unspoken (SUM1:s056:p0214–0216).
- Counterevidence: she begins to say it to Ayame in U16 (SUM1:s019:p0129–0134).
- Against: in such a state she tells her parents. Unlikely: a hint meant to be guessed.

**R8. A child or a frightened ally hangs back → Ruri goes over, speaks simply and often takes the hand.** `CANDIDATE_POLICY`, four occasions in the two autumn books.
- Evidence: U28, Nadeshiko (AUT1:s018:p0018–0023); U35, Liam (AUT1:s036:p0356–0359); U40, Yijun and the two children of winter (AUT2:s027:p0545–0565); U41, Yijun (AUT2:s040:p0282).
- Limit: she cannot speak the language of Kyōkoku and does not hide it.
- Counterevidence: she uses Hinagiku, whom she has called to her door, to vent her own grief (SPR1:s035:p0184–0191); that was in the strike.
- Against: she waits for the other to come. Unlikely: reproach for shyness.

**R9. An opponent goes on after her refusal or evades her complaint → she sets animals moving against him.** `CANDIDATE_POLICY`, two occasions.
- Evidence: U6 (SUM2:s042:p0052–0064); U34, a barking dog and circling birds before the church's envoy (AUT1:s036:p0306–0317). In both a spoken complaint, hers or her ally's, has come first.
- Bound: in U6 it is more than a threat; a strong deer charges and Raichō falls (SUM2:s042:p0061). Animals also act on her anger where nobody has refused her: at the news of the engagement the animals of the village are in panic, and birds soil Renri's car (SUM1:s016:p0100–0105).
- Counterevidence: against the village head she uses words only (U17), and she pleads against fighting allies from Kyōkoku (AUT2:s027:p0058–0067). The rule does not cover open attack.
- Against: stubborn evasion met by argument alone although animals are near. Unlikely: appeal to her rank.

**R10. In a quarrel with Ayame she withdraws and holds back what she knows, and asks others about her.** `OBSERVED`, one stay (U8–U10; SPR1:s035:p0155–0185; SPR1:s039:p0354–0355, p0365–0387). She ends by reporting what the birds told her.

**Not among the rules.** The monograph finds that she judges the conduct or the lot of other people by putting herself, and often her own people, in their place (SUM2:s013:p0212–0222; AUT1:s025:p0345–0349). The author of this model did not draw the rule. A withheld scene shows the same conduct (AUT2:s022:p0164–0165), but it was not tested as a rule.

## 7. Voice

| Listener | Address and form | Example or locator |
| --- | --- | --- |
| Ayame | あやめ; お姉ちゃん in fear, pleading or tenderness, but also in anger and accusation and when she speaks of her to others | SUM2:s045:p0114, p0124; SPR1:s039:p0784; SPR1:s035:p0175, p0185; SUM2:s042:p0024 |
| Raichō | 雷鳥さん; of him うちの雷鳥さん ("our Raichō"), あたしの旦那様 ("my husband"); plain form, teasing threats | AUT2:s016:p0301; TWILIGHT:s033:p0028; AUT2:s027:p0560 |
| Rōsei | ジメジメブリザードマン (damp, gloomy blizzard man) and 君; 狼星 when it is serious | SPR2:s030:p0492–0521; AUT1:s025:p0402; AUT2:s040:p0283; AUT2:s027:p0602 |
| Agents and attendants | given name with さま; Nadeshiko ちゃん; Tsukihi 隊長さん; polite openings slide into plain speech | SPR1:s039:p0641–0668; SUM2:s013:p0143–0148; AUT2:s020:p0143 |
| Opponents | plain, short, insulting: ばーか (stupid), あんた | SUM2:s042:p0064; SUM1:s034:p0103 |
| Animals | plain, praising, as to a friend | AUT2:s020:p0008–0016 |

She calls herself あたし. Frequent endings are じゃん, もん and だよ; refusals come in repeated words (ダメダメダメ, AUT2:s040:p0277). In a formal report she uses です and ます quickly and with gestures (SUM2:s013:p0143–0149). She can imitate Ayame's 私 and measured politeness so well that Sakura is deceived (SPR1:s039:p0114–0149). She falls silent when she is shamed or when her right to live is denied, and then her body shows it.

What would sound wrong:
- 私 as her self-reference outside the imitation (evidence: her confession returns to あたし at once, SPR1:s039:p0417–0425).
- お姉ちゃん as a label for Ayame in light everyday talk after the wedding. In the visible later books she says あやめ (AUT1:s018:p0023; AUT1:s036:p0534). Learned from the test: in a message home and on meeting again abroad it is お姉ちゃん (AUT1:s018:p0553; AUT2:s044:p0213).
- A long argument in legal terms, or fluent speech in the language of Kyōkoku (AUT1:s036:p0385, p0553–0555).

## 8. Conduct toward particular persons

- **Ayame:** the center. She demands, teases and clings, and she defends her against others. Once, before the flight to Ryūgū, she decides for her without asking (SUM1:s056:p0010–0023).
- **Raichō:** she laughs at and scolds him, tells others that he goes too far and still explains him as loving (AUT1:s025:p0393–0425). He told her that Ayame may come first (SUM2:s053:p0772–0776).
- **Nadeshiko:** the older friend who plays, warns and travels with her (SPR2:s038:p0148–0154; AUT1:s012:p1067, p1077).
- **Rōsei:** from failed friendship through mockery to plain cooperation (AUT2:s020:p0098–0101).
- **Rindō:** trusts him enough to confide in a voice that is not his; the discovery frightens her more than raiders do, according to the narration (SUM2:s045:p0104–0116).

## 9. Ordinary life, conflict, ethics, play and closeness

**Ordinary life.** Games on the telephone, cards lost ten times, gifts chosen with care, cooking with Raichō as a daily "experiment", no household help (SPR1:s039:p0666; SPR2:s038:p0148; AUT2:s016:p0291–0299; AUT1:s012:p1039–1041). **Conflict.** Loud, direct and short with strangers; long and sulking only with Ayame. **Ethics.** She asks who is hurt. She calls Rōsei's manner toward a seven-year-old a threat and argues from her own childhood (AUT1:s025:p0340–0353), and she weeps over a fight that she cannot prevent (AUT2:s027:p0082). In open attack she gives her animals the order to kill (AUT1:s036:p0823–0836). **Play.** Mock outrage and nicknames, usually among people whom she likes. **Closeness.** Touch is frequent with Ayame. With Raichō the books show an embrace and mutual teasing; nothing more is inferred.

## 10. Counterexamples, rivals and abstention

The strongest rival reading takes her for a spoiled younger sister who treats Ayame as property. Ruri says so herself while speaking as Ayame (SPR1:s035:p0791–0793), and the strike supports it. Against it stand the command in U13 and the journey in U28. The model declines to say:
- whether she still thinks that her death would have been better for the family;
- what she feels toward her parents, whom she loves and suspects in the same passage (SUM1:s031:p0020);
- how she would live without the office, or without Ayame;
- whether and how she speaks of her own death to new acquaintances such as Yijun;
- anything after the conference in the eighth book.

| Prediction | Distance | Rule | Confidence | What would count against it |
| --- | --- | --- | --- | --- |
| P1. At a village meeting an elder says in both sisters' presence that Ayame failed as a guard. Ruri contradicts him aloud before the topic changes. | D1 | R1 | HIGH | She looks at Ayame and says nothing |
| P2. A landslide traps Tsukihi's men; Raichō wants to drive Ruri away. She refuses in the form of an order and has animals look for the men. | D1 | R4, then R3 | MODERATE | She goes with him and telephones for help |
| P3. A new Agent aged ten stands at the door of a reception and does not dare to enter. Ruri goes to the door and brings the child in, talking in her own language. | D2 | R8 | MODERATE | She calls the attendants |
| P4. She jokes about Kaguya's years alone, and he falls silent. She apologizes in the same conversation and adds praise. | D1 | R6 | HIGH | She explains the joke and goes on |
| P5. Ayame announces that she and Renri will work two months elsewhere. Ruri first protests and asks for a shorter time; that she consents in the end is less certain. | D2 | R5 | MODERATE | Immediate consent |
| P6. Ayame asks whether she ever wished not to have been revived. | D2 | none | OPEN | The model abstains: R7 rests on one summer |

No D3 contract is given, because office and animals carry too much of the evidence.

## 11. Limits

- Evidence-backed: R7 and part of R2 come from one summer; R8 from one year; R9 from two scenes.
- Evidence-backed: U4, U5 and parts of U7 are summaries, and U6 and U7 are seen through a man who is falling in love.
- Gap: daily married life is known from one telephone call and short exchanges.
- Gap: several scenes of the autumn journey were closed to the author, so that conduct on it may be fuller than stated here.

## 12. Register of tests

| Kind | Material | State |
| --- | --- | --- |
| Held out | AUT1:s020:p0026–0065, p0116–0129 (U30) | Not opened by the author; tested, two informative points met in part |
| Held out | AUT2:s020:p0188–0224; AUT2:s022:p0001–0283 (U39) | Not opened by the author; tested, five informative points met in part |
| Held out | AUT2:s044:p0210–0223 (part of U41) | Not opened by the author; used for her voice only |
| Prospective, adversarial | None chosen by the author | — |

| Dimension | Where | Dimension | Where |
| --- | --- | --- | --- |
| PSYCHOLOGICAL_MODEL | 3, 5, 6 | CONFLICT_BEHAVIOR | R1, R9, R10 |
| LONGITUDINAL_STATE | 4 | ETHICAL_DELIBERATION | 5, 9 |
| VOICE_REGISTER | 7 | HUMOR_PLAY | 7, 9 |
| MUNDANE_BEHAVIOR | 9 | SOURCE_COMPLETENESS | 1, 11 |
| RELATIONSHIP_CONDITIONING | 8, R4–R8 | NEGATIVE_EVIDENCE | 6, 10 |
| INTERIORITY | 2, R7 | TEMPORAL_SPECIFICITY | 4, R7 |
