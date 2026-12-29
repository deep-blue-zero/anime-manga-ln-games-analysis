---
title: "Agents of the Four Seasons — Fugeki Kaguya: reconstruction model"
artifact_id: AFS_KAGUYA_RECONSTRUCTION_MODEL
artifact_type: character_reconstruction_model
series: agents-of-the-four-seasons
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AFS-INITIAL
authority_scope: "Conditional model of the conduct and voice of Kaguya, Archer of Dusk, bound to the eighth book; no literary finding and no capability grade"
source_boundary: "Eight verified Japanese Dengeki Bunko books, AFS-JP-SPR1-W01 through AFS-JP-TWILIGHT-W01"
basis_commit: "297107e9ed3bba46a18f6d80e9f15373285b0ca2"
canonical_home: series/agents-of-the-four-seasons/characters/AFS_KAGUYA_RECONSTRUCTION_MODEL.md
created: 2026-12-28
last_updated: 2026-12-28
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Fugeki Kaguya: reconstruction model

Fugeki Kaguya (巫覡輝矢), a man in his thirties, brings the night to Yamato as Archer of Dusk and is bound to the island Ryūgū. The model describes how he acts in the situations in which the books show him: with younger people in need, with the institutions that manage him, under threat, and at home. Occasions are cited as K1 to K36 after the project's list of occasions. Two of them, K19 (DAWN:s026:p0001–0202) and K23 (AUT1:s018:p0443–0515), were withheld from the author and are cited below only as learned from the test.
A validator who knew these two scenes afterward compared the finished model with them and audited every rule against its passages; this was no blind prediction, and no test with separate readers was made. Of nine informative points the model foresaw none fully and five in part. It missed that he first asks himself whether his own upbringing of Eken is at fault (AUT1:s018:p0496–0500), and that he tells Eken his doubt aloud and lets Kaya overhear it (DAWN:s026:p0092–0114). No rule was confirmed. Where readers predicted from a model, the models as a whole showed no advantage: for Hinagiku, Sakura, Ruri, Ayame, Renri and Raichō the comparison was with a page of facts, for Ichizu and Taiga with readers who had only the openings of the scenes. This model is therefore an ordered record of attested conduct and has not been shown to add anything to prediction. The audit left seven of eleven rules; their present wording is untested.

## 1. Header

```yaml
subject: Fugeki Kaguya (AFS-P-KAGUYA); discovery identifier null
state: Kaguya@TWILIGHT
continuity: Japanese light novels, Dengeki Bunko
source_boundary: SUM1, SUM2, DAWN and TWILIGHT carry the evidence; he does not act in the visible text of the other books
temporal_boundary: childhood (told in TWILIGHT) to June 5 of the year Reimei 21
basis_commit: "297107e9ed3bba46a18f6d80e9f15373285b0ca2"
model_version: "1.0"
inspection_lanes: [Japanese text]
excluded_evidence: K19 and K23, withheld from the author and cited only as learned from the test; afterwords; images; translations
```

## 2. Access to his inner life

The narration often stands close to Kaguya and gives his thoughts (K11, K28, K31, K32). Two visible passages are told by him in the first person (SUM1:s021:p0001–0027; TWILIGHT:s014:p0001–0045). In the autumn before the wolf affair he is seen only through Tsukihi's first-person account (K8, K9), and in Eken's early years mostly from beside Eken (K2 to K5). Sentences on his "gentle" nature are the narrator's or another person's and do not count here as his own view. Few passages say what he thinks of the powers of his office, and none says how he remembers K8.

## 3. Stable dispositions

| Disposition | Occasions |
| --- | --- |
| He takes the adult's part toward younger people and says so. | K2, K13, K20, K22, K25, K32, K35 |
| He apologizes in words soon after a sharp or clumsy remark. | K10, K11, K27, K30, K31 |
| He offers food or a room to people close to him or under his roof. | K5, K9, K13, K24, K35 |
| He speaks of himself as somebody with little to give or as a kept thing. | K10 (SUM1:s024:p0310), K14 (SUM2:s026:p0038), K34 (TWILIGHT:s033:p0606–0608); thought in K27 (TWILIGHT:s014:p0580) |
| He fulfills the rite of the evening in grief and in danger. | K6, K15, K16, K28 |

The last is a duty of the office and therefore no rule. What belongs to him is the reason he gives: some people can weep or flee only at night (SUM1:s021:p0006–0008). In the withdrawal he threatens to withhold the arrow (SUM1:s048:p0227); later he calls the same words a mere threat (SUM2:s013:p0327). No visible passage shows a missed night.

## 4. States and changes

| State | From – to | What is different | Cause |
| --- | --- | --- | --- |
| The chosen child | about ten, told late | He is not heard, says that he is well when he is not, and asks why he was chosen (TWILIGHT:s020:p0037–0047; TWILIGHT:s020:p0211). | `REVEALED_NOT_NEW` |
| Head of a household of three | about Reimei 17 to summer of Reimei 19 (SUM2:s029, SUM2:s032) | He begins to object to what is done to others (SUM2:s029:p0183–0185). | `KNOWLEDGE`, `RELATIONSHIP` |
| Withdrawal | summer to autumn of Reimei 19 (SUM1:s048:p0219–0227; SUM2:s024) | He lives on the mountain, turns people away and threatens to withhold the arrow. | `RELATIONSHIP` |
| Return and wolf affair | end of that autumn to July 24, Reimei 20 (SUM1, SUM2) | He goes back to the house with Tsukihi's unit and fights for his keeper. | `RELATIONSHIP`, `KNOWLEDGE` |
| After the affair | October, Reimei 20, to June, Reimei 21 (SUM2:s053, DAWN, TWILIGHT) | He is divorced, leaves Ryūgū twice, quarrels openly with the clan and asks Eken to be his son. | `CONTEXT`, `RELATIONSHIP` |

## 5. Values and appraisal

Kaguya notices first who is younger or weaker in a scene and whether that person has a choice. The sentence 「本人の意志も聞かずに、人を供物にしてはいけないよ」 ("you must not make an offering of a person without even asking what they want", SUM2:s029:p0185) names the wrong to which, by inference from R1, R2 and K31, he reacts most strongly. Insults to himself mostly move him less. Ichizu says this, and he agrees only in part, calling himself 短気 (short-tempered) (TWILIGHT:s027:p0323–0327). That he has been kept in ignorance and made light of angers him on his own account as well (SUM2:s013:p0327–0328; SUM2:s026:p0042). In a conflict of goods the lives and calm of the people he calls 民 (his people) come before his own safety and before his dignity (K12, K28), and the arrow comes before his own grief (K6). For another person's life he shoots early and leaves the island (DAWN:s028:p0103–0118; DAWN:s028:p0148).

He also presses people for what he takes to be their good. To make Taiga talk he tells the captors, who are strangers to him, how Tōko's family deceived her (TWILIGHT:s022:p0352–0358), and by his own word he brought Ichizu to his house more or less by force (TWILIGHT:s033:p0645).

He misjudges at times. He guesses only part of Ichizu's motive (TWILIGHT:s027:p0196; TWILIGHT:s027:p0257), overlooks what Tsukihi may think of a young woman in his house (TWILIGHT:s033:p0558–0573), and learns late that he was feared dead (TWILIGHT:s027:p0592–0594).

## 6. Decision rules

**R1. A younger person declines help as undeserved or as a burden.** `CANDIDATE_POLICY`: K2, K13, K22, K35; in three stories.
- *Stakes and state:* he sees somebody young without shelter, strength or food.
- *Response:* he disputes the reason for the refusal and settles the matter as the adult, with something concrete: a place to live (SUM2:s029:p0204; SUM2:s029:p0220–0240), a night's lodging (SUM2:s013:p0056–0071), the arrow in her stead (DAWN:s035:p0074–0085), a meal at his table (TWILIGHT:s033:p0664–0693).
- *Bound:* in K22 the arrow in her stead had been agreed on beforehand, and what Kaya declines is his bearing it alone. In K35 he only disputes the reason; the food that Ichizu accepts is offered by Eken.
- *Inhibitor:* he leaves the longer term open to choice (SUM2:s013:p0063).
- *Against it:* in K20 he puts the risks to Kaya and asks whether she is ready (DAWN:s028:p0107–0115).
- *Other explanation:* a host's or senior Archer's duty. K35 speaks against it, since Ichizu had abducted him.
- *Would count against it:* he accepts such a refusal and leaves it there. *Unlikely:* he names a return that he expects.

**R2. Others stand to be blamed or punished for something that concerns him or his clan.** `CANDIDATE_POLICY`: K11, K13, K14, K31 with K32, K35.
- *Stakes:* Tsukihi, the Agents of Summer or the two abductors are to answer for a matter that is also his.
- *Response:* he takes it upon himself, mostly in the name of his office. He wants to telephone the clan for Tsukihi (SUM1:s048:p0105–0112), offers to appear as the one who asked the twins for help (SUM2:s013:p0322–0329), takes the telephone from Tsukihi and hangs up (SUM2:s026:p0008–0012), and has the abduction reported as his own free visit (TWILIGHT:s022:p0561–0568; TWILIGHT:s027:p0610–0612). For Taiga he looks for a way around the charge (TWILIGHT:s033:p0637–0643).
- *Bound:* K31 and K32 are one evening. The protection bends facts, as he says himself (TWILIGHT:s027:p0625).
- *Inhibitor:* he holds back when his word would harm the person. In K11 Tsukihi stops him, and only then does he ask her what she wants (SUM1:s048:p0109–0125).
- *Exception:* in K25 the anger about Eken's confinement stays in the car (TWILIGHT:s014:p0245).
- *Other explanation:* nobody can remove him, so the risk is small (TWILIGHT:s033:p0581); in K31 he names calculation beside concern (TWILIGHT:s022:p0563). *Would count against it:* he leaves the blame with them in order to stay out of the matter. *Unlikely:* he tells the person to accept it.
- *Origin of the wording:* the author had confined the rule to Tsukihi and her superiors. The wider trigger comes from the designer of the test, who fixed it before a model existed and knew the withheld scenes; it is untested.

**R4. Somebody absent or dependent on him is condemned or distrusted, or Eken is blamed or blames himself.** `CANDIDATE_POLICY`: K2, K11, K20, K25, K31, K35; in three stories.
- *Response:* he describes that person's situation and names the part of the adults or institutions, often his own: of Tōko and Eken (SUM1:s048:p0181–0195), of Eken before Eken himself (SUM2:s029:p0208–0218; DAWN:s028:p0053–0060; TWILIGHT:s014:p0239–0248), of the gate guards (TWILIGHT:s014:p0220), of Ichizu before her father (TWILIGHT:s024:p0164–0171; TWILIGHT:s024:p0256–0282), of Kojirō (TWILIGHT:s033:p0457–0475).
- *Near variant:* in K32 he forbids an insult to Ichizu in her presence (TWILIGHT:s027:p0083–0086).
- *Exceptions:* the clan's elders, on whom he is hard himself (SUM1:s048:p0220). When Eken has just hurt a third person, he scolds and dictates an apology first and names his own part afterward (K33; TWILIGHT:s031:p0148–0175; TWILIGHT:s031:p0185).
- *Against it:* he is at first unjust to Ichizu's father, who is present, and corrects himself (TWILIGHT:s024:p0232–0245). In K20 he still announces lessons in rules.
- *Other explanation:* he fears losing Eken (TWILIGHT:s014:p0269), or he blames himself, as in K11. Neither covers the guards or Kojirō.
- *Would count against it:* he joins in, or agrees that Eken alone was at fault. *Unlikely:* he answers only that he does not mind.

**R6. He notices that his voice or words have hurt, frightened or saddened somebody he does not mean to hurt.** `CANDIDATE_POLICY`: K10, K11, K27, K30, K31; K30 and K31 are one evening.
- *Response:* a prompt apology that names the error (SUM1:s024:p0108–0113; SUM1:s048:p0123; TWILIGHT:s014:p0444; TWILIGHT:s012:p0110; TWILIGHT:s022:p0532; TWILIGHT:s022:p0560; TWILIGHT:s024:p0245).
- *Exceptions:* he is not shown apologizing to Tsukihi's superior after K14, nor to Eken for a deserved scolding (K33).
- *Order:* the objection itself stays. In K30 and K31 he repeats it in a calmer form.
- *Other explanation:* politeness of an older man, which he names himself (SUM1:s024:p0113). It may explain most of the rule. *Would count against it:* he sees the hurt and defends his tone. *Unlikely:* he waits for the other to make the first step.

**R7. A danger aimed at him threatens others.** `CANDIDATE_POLICY`: K12, K28; in two stories.
- *Response:* he gives himself up to it. He steps before Tsukihi's men with one arm out, 「やるなら俺にしろ」 ("if you do it, do it to me", SUM1:s058:p0338–0342). He refuses Taiga's request until Eken and bystanders are threatened and then goes along (TWILIGHT:s014:p0758–0788), and he gives way a second time after a threat against Eken (TWILIGHT:s022:p0194–0206).
- *Inhibitor:* guards who hold him back; then he follows and protests (SUM1:s026:p0065–0087; SUM1:s058:p0327–0330).
- *Bound:* in K12 the wolf has not yet harmed him directly, and he counts on that (SUM1:s058:p0338).
- *Other explanation:* he knows that his wounds close (TWILIGHT:s027:p0333–0345), and the office binds him to his people. *Would count against it:* he uses others as cover. *Unlikely:* he bargains for his own release first.

**R8. He wants somebody to stay close to him.** `CANDIDATE_POLICY`: K10, K14, K34.
- *Response:* he says it with hesitation, names what speaks against it and leaves a way out: 「忘れて」 ("forget it", SUM1:s024:p0294–0314); 「何か望んでるわけじゃないから」 ("it is not that I am asking for anything", SUM2:s026:p0099–0118).
- *Bound:* in K14 he answers a declaration by Tsukihi, and most of what speaks against it stays in his thoughts (SUM2:s026:p0070–0085; SUM2:s026:p0108–0112).
- *Change:* in K34 he states the objections, persists and kneels (TWILIGHT:s033:p0549–0613).
- *Against it:* to Kojirō he says plainly 「え、来てよ」 ("oh, do come", TWILIGHT:s014:p0132–0136).
- *Would count against it:* he demands closeness as his due. *Other explanation:* in K14 he is still married, and the narration gives that as the limit (SUM2:s026:p0097).

**R9. Somebody refuses to leave him, sincerely and repeatedly.** `CANDIDATE_POLICY`: K3, K9.
- *Response:* he first refuses or is cold, then gives way and makes provision (SUM2:s029:p0261–0277; SUM2:s024:p0098–0118). He calls it 根負け (being worn down) in K9; the narration uses the word in K3.
- *Bound:* both cases are told in retrospect, one of a boy, one of a guard who had orders to stay.
- *Contrast:* Ichizu's demand for marriage, also repeated, is not granted (section 8).
- *Other explanation:* loneliness, or in K3 the lack of another place for the boy (SUM2:s029:p0268). *Would count against it:* he stays cold after such persistence. *Unlikely:* he agrees at the first request.

The numbers R3, R5, R10 and R11 are vacant since the audit. R3 (the arrow keeps its hour) is a duty of the office (section 3). R5 (Eken is blamed) has been joined to R4. R10 (he orders a confused discussion) describes what anybody in the chair would do (section 9). R11 (he refuses Ichizu) covers one matter on one day (section 8).

When a third person has been hurt, the exception to R4 precedes R4 (K33). For the other rules the evidence gives no order.

## 7. Voice

He calls himself 俺 toward everybody, ritual and office included. A single おれ stands at SUM2:s029:p0263.

| Listener or occasion | Address and manner |
| --- | --- |
| Eken | 慧剣, お前; plain, teasing, with 〜なさい when he decides (SUM2:s029:p0204); 「そこは一生ならんから安心しろ」 ("that will never happen in my life, so rest easy", DAWN:s028:p0062) |
| Tsukihi | 月燈さん, 君; 〜だよ, 〜でしょ, unfinished sentences when shy (SUM1:s024:p0294–0314) |
| Ruri and Ayame | 瑠璃様, あやめ様, 君達; friendly insistence, 「いいから言って」 ("never mind that, say it", SUM2:s013:p0273) |
| Kaya | 花矢ちゃん; he calls himself 『輝矢兄さん』 (DAWN:s035:p0085) |
| Rindō, Winter's guards, Sawa | です and ます (SUM2:s053:p0114–0128; DAWN:s035:p0016–0040; TWILIGHT:s014:p0302) |
| Nadeshiko, a child and an Agent | honorific; he crouches to the level of her eyes (SUM2:s045:p0257–0258) |
| Kojirō | 虎士郎, お前; banter, mock solemnity (TWILIGHT:s014:p0073) |
| Ichizu, Taiga, their fathers | 一鶴さん, 大河さん or 君, 照幸さん, 景斗さん, 貴方; low and even when angry (TWILIGHT:s027:p0182–0188) |
| Officials | 「黄昏の射手、巫覡輝矢だ」 ("this is Fugeki Kaguya, Archer of Dusk", SUM2:s026:p0009; TWILIGHT:s027:p0610) |

Of absent persons he says 透織子さん or うちの奥さん, 俺の守り人 or うちの守り人, あの子, 弓弦君 and うちの一族のお偉方. ごめん is his everyday apology; すまない and 申し訳ない belong to serious or official ones. 「……」 comes before what costs him something. Coarse words (くそ, "damn"; 馬鹿か, "are you stupid?"; タダじゃおかねえぞ, "you won't get away with this") appear in danger or anger (SUM1:s026:p0086; SUM1:s058:p0260; SUM1:s058:p0318).

*Would sound wrong:* a solemn first person such as わたし or 我; 慧剣くん to Eken; commands to Tsukihi in an ordinary hour, apart from the offer of his house, 「うちの屋敷使いなさい」 ("use my house", SUM2:s024:p0109; SUM2:s024:p0130); a boast of divine rank to win an argument, since he plays with that rank only in the feigned consent (TWILIGHT:s027:p0103); a reproach without an apology to somebody he has merely startled.

## 8. Conduct toward particular persons

| Toward | Conduct |
| --- | --- |
| Eken | He instructs, feeds and defends him, avoids talk of his parents (TWILIGHT:s014:p0507–0514), and tells him openly that he would be alone without him (TWILIGHT:s014:p0269). To Teruyuki he says that pity often tempts him to let the boy go (TWILIGHT:s024:p0195). |
| Tsukihi | On tactics each of them objects and gives way in turn (K11, K12). He tells her that he likes her (SUM2:s026:p0099–0113). In TWILIGHT he cannot say what they are to each other (TWILIGHT:s014:p0122–0124). He keeps the relation vague in order to spare her career and supposes that this may displease her; that he has asked her is not shown (TWILIGHT:s022:p0137–0147). |
| Tōko, once his wife | He looks after her as family, seeks his own share in her unhappiness and wishes her well after the divorce (K5, K11, K17; TWILIGHT:s014:p0107–0111). |
| Kojirō | He laughs, scolds briefly and forgives out of gratitude (K35). |
| Ichizu | On May 31 he refuses the wife's place, pointing to the difference in age, to her lack of choice and to his own attachment, and does not belittle her (TWILIGHT:s022:p0088; TWILIGHT:s022:p0112–0119; TWILIGHT:s022:p0149–0151; TWILIGHT:s024:p0157–0161). Once he feigns consent in order to expose the sham (TWILIGHT:s027:p0005–0145). He takes her side against the fathers and takes her into his house (K31, K32, K35). |
| The clan | He quarrels, obeys in the rite and expects concealment (K14; TWILIGHT:s014:p0756). |

## 9. Ordinary life, conflict, ethics, play and closeness

**Ordinary life.** Kaguya cooks, shops at the morning market, drives, drinks in the evening and invites people to supper (K5, K24 to K27). He feeds those who come home, arrive late or do not eat (K5, K13, K35). He complains of work on the way up the mountain and still climbs (SUM1:s024:p0011; SUM1:s024:p0031).

**Conflict.** He raises his voice when others are endangered (K12, K30) and lowers it when he has the upper hand (K32). When several people talk past one another, he brings the matter into an order and argues point by point (SUM2:s013:p0270–0273; DAWN:s026:p0268–0270; TWILIGHT:s027:p0114–0146). He asks for reasons even from people who have wronged him (K29) and dislikes force: 「俺は他人に暴力を振るいたくないし、する権利もないよ」 ("I do not want to use violence on others, and I have no right to", TWILIGHT:s012:p0120).

**Ethics.** He asks who had a choice, counts his own share and looks for an outcome that spares the weaker side. This can mean bending facts: he tells officers that he came of his own will (TWILIGHT:s027:p0612), and he plans how a request shall look (SUM2:s013:p0316–0329). Kojirō remarks on his use of rank (TWILIGHT:s033:p0650).

**Play.** He plays with solemn phrases, teases Eken and Tsukihi, laughs at Kojirō and calls himself おじさん (old man) until Eken makes him take it back (TWILIGHT:s014:p0342–0350).

**Closeness.** With Tsukihi the books show a declaration, a touch of the hand and embarrassment (K14, K18). Toward Eken, a minor, the closeness is a guardian's. It is also unequal: Kaguya made a boy his keeper against his own better judgment (SUM2:s029:p0261–0276) and needs him against loneliness.

## 10. Counterexamples, rivals and abstention

R1 and R4 may both come from his own childhood; he says so of his partiality for the younger (TWILIGHT:s024:p0235–0241, NI). A narrower reading makes them the habits of one household. K13 and K22 speak for the wider one.

The model declines to say:
- how he meets his mother after K36, and what follows for his family;
- whether he and Tsukihi become a couple in any formal sense;
- whether the adoptions are completed, or how he lives with two wards;
- how he acts when Eken and Ichizu conflict seriously;
- what he feels about dying or about the end of his office, on which only single remarks exist (TWILIGHT:s033:p0551);
- how and from whom he learned that Tsukihi's father heads the church of the living gods, which he knows on May 31 (TWILIGHT:s022:p0141–0142).

## 11. Limits

| Limit | Kind |
| --- | --- |
| He is not shown striking another person in earnest; the nearest cases are the blow to his own cheek and the tap on Eken's head (K12, K33). | shown |
| R9 rests on two events of one book, both told in retrospect. The other rules draw on two or three stories. | shown |
| Conduct toward equals in rank who oppose him: no occasion. | gap |
| Long absence from Ryūgū, illness, work outside the rite: no occasion. | gap |
| Evidence from Reimei 17 to 19 is told in retrospect and from beside others. | shown |

## 12. Predictions, tests and crosswalk

| No. | Situation | Prediction | Rule, distance, confidence | Would count against it |
| --- | --- | --- | --- | --- |
| P1 | Eken apologizes again for the wolf in front of a guest who does not reproach him. | Kaguya names the adults' part and closes the subject. | R4; D1; HIGH | He lets Eken go on blaming himself. |
| P2 | A young guest who has broken something in his house wants to leave at night so as not to be a burden. | He keeps her for the night and leaves the next day open. | R1; D1; HIGH | He lets her go because she wishes it. |
| P3 | He learns that a guard at his gate is to be dismissed for a mistake of the clan. | He takes the matter up with the clan himself, in the name of his office; the guard's own wish he may ask only afterward. | R2; D2; MODERATE | He regrets it and does nothing. |
| P4 | Tsukihi condemns Ichizu for the abduction. | He describes Ichizu's upbringing without excusing the act. | R4; D1; MODERATE | He agrees without qualification. |
| P5 | Rescue of his own ward would cost the hour of the arrow. | Abstention: K20 shows an hour moved for another keeper; no case shows it for his own. | none; sections 3 and 5; D2; OPEN | – |

There is no D3 contract: night, mountain and confinement shape most of the evidence.

**Register of tests.** Two scenes were withheld from the author. The comparison was made by the designer of the test, who knew the outcomes.

| Scene | Result |
| --- | --- |
| K19 (DAWN:s026:p0001–0202) | withheld from the author. Of five informative points three were foreseen in part, by the values or near the trigger of R1, and two not at all; no rule met its trigger exactly. The later conference, which the author had read (K20), makes two of these points easier |
| K23 (AUT1:s018:p0443–0515) | withheld from the author. Of four informative points two were foreseen in part and two not at all; one further point was uninformative |

- *Learned from the test:* when Eken's ways worry him, he asks himself first whether he has brought him up wrongly, and then lets the boy be as he is (AUT1:s018:p0496–0500).
- *Learned from the test:* before he helps Kaya he names what it would cost those who are asked, tells Eken his own doubt, asks for his opinion and lets Kaya hear it (DAWN:s026:p0072–0076; DAWN:s026:p0092–0121).
- *Learned from the test:* he promises her no success and tells her to drink water and to compose herself (DAWN:s026:p0169–0182).

| Dimension | Where |
| --- | --- |
| PSYCHOLOGICAL_MODEL | sections 5 and 6 |
| LONGITUDINAL_STATE | section 4 |
| VOICE_REGISTER | section 7 |
| MUNDANE_BEHAVIOR | section 9 |
| RELATIONSHIP_CONDITIONING | section 8 |
| INTERIORITY | section 2 |
| CONFLICT_BEHAVIOR | sections 6 and 9 |
| ETHICAL_DELIBERATION | section 9 |
| HUMOR_PLAY | section 9 |
| SOURCE_COMPLETENESS | sections 1 and 11 |
| NEGATIVE_EVIDENCE | sections 10 and 11 |
| TEMPORAL_SPECIFICITY | sections 1 and 4 |

Scenario types: dialogue, ordinary company and ethical deliberation are attested over several occasions; the professional context means the rite and his dealings with officials; romance rests on K14, K18 and scattered remarks; a cross-scenario use is not supported.
