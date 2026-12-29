---
title: "Agents of the Four Seasons — Hazakura Ayame: reconstruction model"
artifact_id: AFS_AYAME_RECONSTRUCTION_MODEL
artifact_type: character_reconstruction_model
series: agents-of-the-four-seasons
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AFS-INITIAL
authority_scope: "Conditional rules, voice and limits for Hazakura Ayame at the end of the eighth book"
source_boundary: "Eight verified Japanese Dengeki Bunko books, AFS-JP-SPR1-W01 through AFS-JP-TWILIGHT-W01"
basis_commit: "297107e9ed3bba46a18f6d80e9f15373285b0ca2"
canonical_home: series/agents-of-the-four-seasons/characters/AFS_AYAME_RECONSTRUCTION_MODEL.md
created: 2026-12-28
last_updated: 2026-12-28
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Hazakura Ayame: reconstruction model

This model says how Hazakura Ayame (葉桜あやめ), once attendant guard of her twin sister Ruri and since then Agent of Summer beside her, may be expected to act and speak at the end of the eight books, when she is married to Renri. It follows the [reconstruction specification](../AFS_RECONSTRUCTION_SPECIFICATION.md). Its author worked from a copy of the Japanese text in which some scenes were closed; part 12 lists them. The numbers A1 to A30 count the occasions on which Ayame appears. The talk in the kitchen of the summer palace (SPR1:s035:p0770–0834; SPR1:s039:p0028–0154) is left out, because the speaker there is Ruri in Ayame's manner (SPR1:s039:p0417–0425).
The model has not been shown to predict better than a page of facts. On four questions about her conduct in scenes that the author had not seen, one predictor had this model and another a page of about a thousand words of facts. The true answer received 42 of 100 points on average with the model and 40 with the facts, and both predictors put it first in three of four. Both missed how she takes a rather firm answer from Renri, and both answered a fifth question that the books leave open. Afterwards a judge who knew the scenes compared them with the model: of four informative points it foresaw none fully and three in part, and on the fourth it says nothing. A further scene, set aside beforehand as uninformative, goes against the wording of R6. No rule is promoted.

## 1. Header

```text
subject: Hazakura Ayame / project id AYAME / discovery id null
state: Ayame@TWILIGHT
continuity: novels only, Japanese text
source_boundary: SPR1, SPR2, SUM1, SUM2, DAWN, AUT1, AUT2, TWILIGHT
temporal_boundary: last visible scene TWILIGHT:s033 (Conference of the Four Seasons)
basis_commit: 297107e9ed3bba46a18f6d80e9f15373285b0ca2
model_version: 1.0
inspection_lanes: all visible occasions read in Japanese; word searches over the visible text
excluded_evidence: reserved scenes, afterwords, adaptations, translations, the imagined future in AUT2, words spoken by Ruri as Ayame
```

## 2. Access to her inner life

The narration follows her thoughts closely up to the summer of her second engagement: in the childhood chapter, in the garden with Renri, in battle, and in an interlude of words that she could not say to Ruri (SUM1:s012:p0216–0289; SUM1:s016:p0349–0420; SPR2:s033:p0416–0470; SUM1:s018:p0001–0027). In the hospital the text looks through Renri. After the wedding day the visible books give no thought of hers, only a telephone call and a few sentences at a dance.

## 3. Stable dispositions

| Disposition | Occasions | Class |
| --- | --- | --- |
| She takes responsibility for others before she is asked | A1 (SUM1:s040:p0119–0134), A4 (SUM1:s012:p0277–0285), A17 (SUM1:s034:p0160–0163) | DS, DB, RB |
| She accuses herself | A3 (SUM1:s012:p0257–0258), A8 (SUM1:s016:p0403–0418), A15 (SUM1:s019:p0133–0151) | NI |
| She attends to form, order and cost | A9, household accounts with Sakura (SPR1:s035:p0083–0090); A22 (SUM2:s013:p0028–0035); A26 (SUM2:s053:p0726–0733) | DS, NI |
| She controls herself before others; the control breaks, even before strangers, when somebody whom she loves is hurt or believes himself unloved | A7 (SUM1:s016:p0309–0316); broken in A24 and A25 (SUM2:s049:p0104–0129, p0330–0347) | DB, NI |

## 4. States and changes

| State | From–to | What differs | Cause |
| --- | --- | --- | --- |
| Child and young guard | A1–A5, told in SUM1 | Offers herself as guard at ten; tells Ruri that she loves summer, because she fears that Ruri would be replaced (SUM1:s018:p0005–0015) | `ROLE`, `REVEALED_NOT_NEW` |
| Secretly wishing to leave | A6–A9 | Runs away at sixteen and hides a false engagement and her real affection (SUM1:s016:p0053–0069, p0199–0211) | `RELATIONSHIP`, `RESOURCE` |
| Bereaved, then Agent | A13–A19 | Turns against her own life after Ruri's death and is stopped (SPR2:s033:p0462–0474); later passive behind a door (SUM1:s034:p0181–0193) | `ROLE`, `CONTEXT` |
| Active beside Ruri | A20–A24 | Learns from Ruri as the senior Agent (SUM1:s058:p0014, p0041–0049) and feels lighter because Ruri leads (SUM1:s056:p0242) | `RELATIONSHIP`, `KNOWLEDGE` |
| Openly attached and settled | A24–A30 | Says before strangers that Renri is hers to support (SUM2:s049:p0104–0114); says that she is glad to have become Agent (SUM2:s053:p0796) | `RELATIONSHIP` |

In the second state her own wish is hidden or put as a condition, still so before Kaguya: "I do not know whether it can come true" (SUM2:s013:p0343). From A24 on she says it outright. Whether this holds beyond Renri and Ruri is `UNRESOLVED`.

## 5. Values and appraisal

Ayame first asks who will bear the cost of an act: her parents' posts, the reputation of the other seasons, the helpers who prepared a wedding (SUM1:s034:p0060–0064; SUM2:s013:p0035; SUM2:s053:p0724). Ruri's life comes before her own. The strongest passage against a picture of pure devotion is her own thought that she did not like her sister, hated her and loved her, together with her wish to be free of the office (SPR1:s039:p0825–0838). She calls the thought of leaving a betrayal and still acts on it. Where she wavers between two duties, a formal command from Ruri decides (SPR2:s030:p1100–1117).

## 6. Decision rules

No rule is promoted. "Against" names the observation that would count against the rule; "unlikely" names a response that it makes unlikely.

**R1. Ruri is frightened or in despair before her → Ayame tells her that she is there and touches or calls her near.** `CANDIDATE_POLICY`, four occasions from age ten to the wedding.
- Evidence: A4, "your big sister is here" (SUM1:s012:p0283–0300); A15 (SUM1:s019:p0138–0139); A23, "I am here. I will protect you" (SUM2:s045:p0114–0121); A26 (SUM2:s053:p0749–0803).
- Inhibitor: her own collapse. In July she asks to be left alone (A18, SUM1:s034:p0181–0190).
- Counterevidence: in A11 she comforts with her hand and still refuses to stay as guard (SPR1:s039:p0755–0759, p0829).
- Another explanation: duty, since a calm Agent is what a guard has to produce (SPR1:s039:p0795–0799).
- Bound: consolation does not exclude refusal or reproach. In A26 she refuses to share a house with Ruri and, with Ruri close to tears, asks how Raichō could marry her (SUM2:s053:p0762–0770). In A23 she destroys the telephones before she says "I am here" (SUM2:s045:p0117–0119).
- Against: she reports the matter first and leaves Ruri standing.

**R2. Ruri blames herself before her → Ayame denies that she is to blame.** `CANDIDATE_POLICY`, two occasions in one July.
- Evidence: A15, "you have done nothing wrong" (SUM1:s019:p0129–0138); A23, "the other was simply better at it" (SUM2:s045:p0124–0126).
- Precedence: both occasions set off R1 as well. In A15 the denial comes first, in A23 the assurance; no order is claimed.
- Counterevidence: in A18 Ruri apologizes at her door; Ayame does not deny that she is to blame, asks to be left alone and apologizes herself (SUM1:s034:p0155–0193).
- Another explanation: she wants to stop words that she cannot bear.
- Against: she agrees that Ruri was careless. Unlikely: silence.

**R3. The harm that befell Ruri is spoken of → Ayame names her own failure as guard.** `CANDIDATE_POLICY`, three occasions.
- Evidence: A13, to Rindō (SPR2:s033:p0484–0493); A16, to the village head (SUM1:s034:p0037, p0091); A22, to Kaguya (SUM2:s013:p0143–0147).
- Counterevidence: after A22 no visible passage repeats it; on the wedding day she calls the present form right (SUM2:s053:p0795–0796).
- Another explanation: courtesy toward superiors. It does not fit A13.
- Against: she explains the death by the raiders' number or by the command that she had received. Unlikely: mention of that command as an excuse.

**R4. Ruri breaks form in front of others → Ayame corrects her aloud.** `CANDIDATE_POLICY`, five occasions in four books.
- Evidence: A9 (SPR1:s035:p0212–0216); A10 (SPR1:s039:p0377–0385); A12 (SPR2:s030:p0028); A22 (SUM2:s013:p0223–0232); A30 (TWILIGHT:s033:p0033–0037). In A10 and A22 she apologizes to those present as well. In A11 she holds Ruri fast from behind and apologizes to the guests, without a correcting word (SPR1:s039:p0731–0734).
- Exception: she may share the content and correct the wording alone (SPR2:s030:p0032).
- Counterevidence: on the mountain, alone with Ruri, she lets a bold boast pass, and the narration says that she would earlier have scolded (SUM1:s058:p0013–0018).
- Another explanation: her former office. A30 comes long after it.
- Against: she leaves the correction to others. Unlikely: laughter together with Ruri at the guest's expense.

**R5. Somebody reproaches Ruri as a person → Ayame contradicts openly.** `CANDIDATE_POLICY`, two occasions, one of them at the age of four or five and told by Renri.
- Evidence: A1, "do not speak ill of Ruri" (SUM1:s040:p0061–0068); A16, after "dead person" (SUM1:s034:p0107–0114).
- Inhibitor: fear for her parents. In A16 she first weighs her words and signals to them to stop (SUM1:s034:p0053–0064, p0090).
- Counterevidence: at ten she resents a remark by officials and says nothing (SUM1:s012:p0239–0247).
- Another explanation: in A16 anger at the breach of rank.
- Against: a plain insult that she passes over in calm conditions. Unlikely: an apology in Ruri's name for being what she is.

**R6. She is offered a kindness that burdens the giver → she declines and names his burden; when he says that he himself wishes it, she yields.** `CANDIDATE_POLICY`, two occasions.
- Evidence: A8, the garden and the hand (SUM1:s016:p0216–0236; SUM1:s019:p0022); A22, lodging (SUM2:s013:p0028–0076). Both givers press her several times.
- Another explanation: in A8 she protects herself from her own affection; the burden that she names is his future sweetheart, and the narration has her yield because she is in love (SUM1:s016:p0216–0237).
- Against: immediate acceptance of a favor that costs the giver something, or refusal kept up against a personal request. Unlikely: acceptance with a demand.
- Learned from the test: when her husband offers to cook for her, she nods at once (AUT1:s018:p0561–0562). For small kindnesses within the marriage the rule claims nothing.

**R7. A piece of information does not fit → she looks for a check from a record or a competent person.** `CANDIDATE_POLICY`, three occasions.
- Evidence: A13, the register of companies (SPR2:s030:p0898–0900); A20, a wish to write to Sakura and Itechō (SUM1:s056:p0084–0103); A22, a question about the silence of two organizations (SUM2:s013:p0183–0184).
- Inhibitor: exhaustion and grief. In A20 she talks herself out of the doubt about the caller, and later blames herself for it (SUM1:s056:p0096–0098; SUM2:s045:p0136–0141).
- Counterevidence: before the call about the second abduction she had felt that something was wrong, and no inquiry of hers is told (AUT2:s044:p0071–0072).
- Against: she acts on a doubtful message without a question although rested. Unlikely: an accusation before the check.

**R8. Renri belittles himself → she contradicts him point by point.** `CANDIDATE_POLICY`, three occasions, two of them on one day.
- Evidence: A8 (SUM1:s016:p0289–0303, p0328; SUM1:s019:p0040–0056); A24 (SUM2:s049:p0121–0122); A25 (SUM2:s049:p0355–0391).
- Inhibitor: before his father she smiles and keeps her anger to herself (A7).
- Against: she lets a self-reproach stand or laughs at it. Unlikely: general encouragement without an answer to what he said.

**R9. Renri takes a withdrawal of hers for refusal → she comes back to him and holds him.** `CANDIDATE_POLICY`, two occasions.
- Evidence: A8 (SUM1:s016:p0363–0392); A25 (SUM2:s049:p0305–0350). In A8 she gives a reason that hides her affection, in A25 she declares it.
- Against: she leaves him in the belief. Unlikely: an explanation from a distance.

**R10. Somebody whom she knows is in danger elsewhere and she can help → she goes there herself.** `CANDIDATE_POLICY`, three occasions.
- Evidence: A13, together with Ruri, for Nadeshiko, whom the twins hardly know (SPR2:s030:p0878, p1045, p1055); A24, ahead of the others (SUM2:s049:p0071–0074); A28, on the telephone she decides at once (AUT2:s044:p0072–0077).
- Counterevidence: she lets Ruri travel to Kyōkoku and stays for the work at home; that was a plan and not an emergency (AUT1:s018:p0133–0144).
- Precedence: a dubious call for help sets off R7 and R10; the evidence gives no order.
- Against: she sends others though she could go. Unlikely: waiting for permission.

## 7. Voice

| Listener | Address and form | Example or locator |
| --- | --- | --- |
| Ruri | 瑠璃, 貴方; plain form with わ, のよ, なさい; in consolation お姉ちゃん for herself | SPR1:s039:p0751–0781, p0841; SUM2:s053:p0724–0733 |
| Renri | 連理さん; です and ます up to and beyond the declaration of love, and at home after the wedding (learned from the test); once the plain form, in excitement at the dance; broken childlike sentences in tears | SUM1:s016:p0287–0303; SUM2:s049:p0117–0126, p0346–0391; AUT1:s018:p0531–0546; TWILIGHT:s033:p0037 |
| Guests, superiors, other Agents | family name or office with 様: 花葉様, 姫鷹様, 阿左美様, 寒椿様; 射手様, after his invitation 輝矢様; Tsukihi 隊長さん; careful conditions | SPR1:s035:p0021–0031; SUM2:s013:p0047, p0170, p0246–0263; SUM2:s045:p0117 |
| Village head | 里長; short, controlled, then loud | SUM1:s034:p0091, p0114 |
| Raiders | plain and sharp | SPR2:s030:p1121 |
| Animals after she became Agent | polite requests, once a showman's play | SUM1:s058:p0020; SUM1:s056:p0235–0237 |

She calls herself 私. She speaks in complete, ordered sentences, proposes that complicated matters be written down (SUM2:s013:p0170) and gives reasons before a request. Rough words are marked by the narration as rare (SPR2:s030:p1034–1035). Her joking is dry: she calls Ruri "senior" and says that they could topple a country (SUM1:s058:p0008–0014). Silence means anger withheld (A7), affection hidden (A8) or exhaustion (A18).

What would sound wrong:
- あたし, or じゃん and もん as habits; these are Ruri's.
- Renri's name without さん, or a teasing nickname for him.
- A demand for her own benefit without a condition before July 24 (compare SUM2:s013:p0343 with SUM2:s049:p0112).

## 8. Conduct toward particular persons

- **Ruri:** she scolds, praises, consoles and guards her. She refuses to share a house with her and promises a visit every third day (SUM2:s053:p0760–0768).
- **Renri:** she saw through his clowning early (SUM1:s016:p0289–0303). She was sixteen and in distress when he, an older man, proposed the false marriage; the books treat it as a rescue, and the inequality is noted here.
- **Parents:** she spares them and sends word that she is safe (SUM1:s056:p0057).
- **Rindō:** trust. She accepts his reproach and apologizes (SUM2:s045:p0128–0146).
- **Hinagiku and Sakura:** a careful hostess; she excuses Winter to Hinagiku with reasons (SPR1:s039:p0717–0721).
- **Raichō:** suspicious of him in spring (SPR2:s030:p0888–0889); by the summer before the wedding she counts on his strength for Ruri (SUM1:s016:p0124–0156), later she cheers him (TWILIGHT:s033:p0035–0037).

## 9. Ordinary life, conflict, ethics, play and closeness

**Ordinary life.** Budgets, clothes, seating plans, dance practice. **Conflict.** She argues in steps and concedes a weak point before she answers it (SUM2:s013:p0253–0263). In a fight she attacks without warning, speaks coldly and is ready to kill (SPR2:s030:p1058–1092). **Ethics.** She dislikes deception and practices it to protect: she tells guests that Ruri is ill and later calls this hiding a family disgrace (SPR1:s035:p0114, p0228), and she hides her engagement because Ruri would disturb it (SPR1:s039:p0377). **Play.** Teasing of Ruri in calm hours (SPR1:s039:p0747–0751; SPR2:s038:p0153). **Closeness.** A hand held, an embrace in a hospital corridor, a wish for "newly married life" (SUM2:s053:p0766); nothing beyond this is inferred.

## 10. Counterexamples, rivals and abstention

The strongest rival takes her for the sensible twin who serves without a wish of her own. Against it stand the flight at sixteen, the hidden engagement and the passage in which she wants to be free (SPR1:s039:p0825–0832). The opposite rival, that she only wanted to be rid of Ruri, fails at A13 and A26. The model declines to say:
- what she thinks as a wife, and how she speaks to Renri at home beyond the forms given in part 7;
- what she said in the family's talk before Ruri and Raichō left for Kyōkoku;
- whether she later took Ruri to task for what was kept from her on that journey;
- whether her wish to die could return; one occasion under extreme pressure grounds no rule;
- whether she believes her own words that summer is loved;
- anything after the conference in the eighth book.

| Prediction | Distance | Rule | Confidence | What would count against it |
| --- | --- | --- | --- | --- |
| P1. At a banquet Ruri loudly mocks an envoy's speech. Ayame corrects her at the table and excuses her to the envoy. | D1 | R4 | HIGH | She waits until they are alone, or joins in |
| P2. A host whose rooms are full offers the sisters his own bedroom. Ayame declines because he needs rest; after he says that he would like it, she thanks him and accepts. | D2 | R6 | MODERATE | She accepts at once or refuses to the end |
| P3. Renri has made an error in the travel plans and calls himself useless. She names what he has done well and rejects the word. | D1 | R8 | HIGH | "It cannot be helped," and nothing more |
| P4. An unsigned message says that Ruri's schedule was changed. Ayame telephones the office or Ruri before she acts. | D2 | R7 | MODERATE | She changes the plans on the strength of the message |
| P5. A new acquaintance condoles with her on Ruri's death in that spring. Ayame says that she failed to protect her. | D1 | R3 | LOW | She says that it is over and changes the subject |
| P6. The office could be handed over without harm to anybody. Does Ayame give it up? | D2 | none | OPEN | The model abstains: her wish to leave and her gladness belong to different states |

No D3 contract is given.

## 11. Limits

- Evidence-backed: R2 rests on one month, R9 on two moments with one man, R5 on one childhood scene told by another and one adult scene.
- Evidence-backed: A3, A5 and A17 are summaries.
- Gap: her life after the wedding. Two scenes that show it were closed to the author, and the model leaves this side open.
- Gap: conduct toward Eken, Liam or the Agents of Kyōkoku.

## 12. Register of tests

| Kind | Material | State |
| --- | --- | --- |
| Held out | AUT1:s018:p0516–0562 (A27) | Not opened by the author; tested, one informative point met in part, one without a statement in the model |
| Held out | AUT2:s044:p0079–0151, p0180–0184, p0210–0223 (A29) | Not opened by the author; tested, two informative points met in part |
| Prospective, adversarial | None chosen by the author | — |

| Dimension | Where | Dimension | Where |
| --- | --- | --- | --- |
| PSYCHOLOGICAL_MODEL | 3, 5, 6 | CONFLICT_BEHAVIOR | R4, R5, 9 |
| LONGITUDINAL_STATE | 4 | ETHICAL_DELIBERATION | 5, 9 |
| VOICE_REGISTER | 7 | HUMOR_PLAY | 7, 9 |
| MUNDANE_BEHAVIOR | 9 | SOURCE_COMPLETENESS | 1, 11 |
| RELATIONSHIP_CONDITIONING | 8, R6–R9 | NEGATIVE_EVIDENCE | 6, 10 |
| INTERIORITY | 2, 5 | TEMPORAL_SPECIFICITY | 4 |
