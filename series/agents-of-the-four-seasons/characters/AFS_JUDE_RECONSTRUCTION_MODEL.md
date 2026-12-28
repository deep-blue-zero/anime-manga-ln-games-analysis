---
title: "Agents of the Four Seasons — Jude: reconstruction model"
artifact_id: AFS_JUDE_RECONSTRUCTION_MODEL
artifact_type: character_reconstruction_model
series: agents-of-the-four-seasons
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AFS-INITIAL
authority_scope: "Conduct, voice and limits of Jude, guard of the Agent of Autumn of Kashū, mostly while his plan was being prepared and carried out"
source_boundary: "Eight verified Japanese Dengeki Bunko books, AFS-JP-SPR1-W01 through AFS-JP-TWILIGHT-W01"
basis_commit: "297107e9ed3bba46a18f6d80e9f15373285b0ca2"
canonical_home: series/agents-of-the-four-seasons/characters/AFS_JUDE_RECONSTRUCTION_MODEL.md
created: 2026-12-28
last_updated: 2026-12-28
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Jude: reconstruction model

This model describes how Jude, the seventeen-year-old attendant guard of Liam, speaks and acts from about the autumn of Reimei 20 to April 11 of Reimei 21. Nearly all that is shown of him belongs to the weeks in which he was preparing or carrying out the abduction of two Agents. Eight rules rest on two to four occasions each, three on one. The model does not cover his time in custody and gives no forecast of what he does with his grief.

A validator afterward compared the model with two scenes that its author had not seen; since the validator knew their outcome, this was no blind prediction. For two of the four informative points on the terrace of the church the model has no rule: what Jude does when he is to translate Liam's question, and how he watches over him. A third, his doubt and then his warmth toward Rindō, was not foreseen, and his calm account of the church's power was foreseen in part. The reunion before the prison lies beyond the end of the model, and the rule that he goes when asked to stay would have been wrong there. No rule was confirmed by the test, and nothing shows that this model predicts better than a page of facts.

## 1. Header

```yaml
subject: Jude (AFS-P-JUDE); born Jack Bell; discovery identifier null
state: Jude@AUT2
continuity: the novels only
source_boundary: AFS-JP-AUT1-W01, AFS-JP-AUT2-W01; the other six books were searched for the name
temporal_boundary: childhood, told in AUT2, to the time in custody after April 11 of Reimei 21
basis_commit: "297107e9ed3bba46a18f6d80e9f15373285b0ca2"
model_version: "1.0"
inspection_lanes: [Japanese text, project ledgers with removed lines, list of occasions]
excluded_evidence: >
  J14 and J23 (reserved by the test designer), J21 (no rule of conduct may rest on it),
  the vision in AUT2:s048:p0001-0050, the imagined future in AUT2:s050
```

J1 to J23 are the numbers of the project's list of occasions.

## 2. Access to the inner life

In `AUT1` he is seen by Liam or by Rindō, and both ask which of his faces is the real one (AUT1:s018:p0692; AUT1:s025:p0145). In `AUT2` the narration follows him in J16, J18 to J20 and J22 and tells his memories (J1 to J6), so that his motives are known mostly afterward (`NI`). The narration also judges him: the worst example of a guard, and just in one aspect (AUT2:s018:p0345, p0507). These are not his own thoughts. What he tells Nadeshiko (J17) agrees with the narrated past where both exist.

## 3. Stable dispositions

| Disposition | Occasions |
| --- | --- |
| He gives a purpose and withholds the facts from Liam | J7, J10, J13, J20 |
| He is tender without yielding | J9, J10, J13, J20 |
| He shows each public the face that his post requires | J10, J11, J12; in summary J6 |
| He admits guilt and goes on | J13, J16, J17, J20 |
| He nurses Agents | J10, J16, J17 |

## 4. States and changes

| State and validity | What is different | Cause |
| --- | --- | --- |
| Jack, to the age of ten (`AUT2`, J1) | Lives with his mother; the father acknowledges him only after a test (AUT2:s024:p0085–0096). Loved at moments, unwanted at others (AUT2:s024:p0118–0123; AUT2:s048:p0004–0006) | `REVEALED_NOT_NEW` |
| Guard of Noah, from ten to fifteen (`AUT2`, J2 to J4) | At first jealous and curt; he refuses kindness dryly and then asks how it is done; later devoted, sure of being loved (AUT2:s024:p0097–0170) | `RELATIONSHIP` |
| After Noah's death in January of Reimei 20 (`AUT2`, J5, J6) | Noah's parents blame him. He enters the church of his father as an obedient employee and investigates it (AUT2:s024:p0198–0258) | `KNOWLEDGE`, `CONTEXT` |
| Guard of Liam, probably from the autumn of Reimei 20 (`AUT1`, `AUT2`, J7 to J9) | He sees a chance to make good (AUT2:s024:p0268–0277). He gives more than he hopes to receive (AUT2:s024:p0286–0287) | `ROLE`, `RELATIONSHIP` |
| The plan, from the time of the talks with Yamato (`AUT1`, `AUT2`, J10 to J13) | He plans in secret (AUT2:s024:p0322–0330). Toward Liam no change is visible | `KNOWLEDGE`; disclosed late |
| April 7 to 11 (J15 to J20) | Shooting, abduction, care of the captives, accusation in public | `CONTEXT` |
| Custody (`AUT2`, J22) | He believes Liam dead and wishes for his own end (AUT2:s048:p0068–0128) | `UNRESOLVED`; outside this model |

## 5. Values and appraisal

Liam's survival ranks above Liam's affection: he is prepared to be hated (AUT2:s024:p0279–0281). Noah's death is the measure by which he reads every danger. He believes that Agents rather save than attack, and builds on it (J16, AUT2:s011:p0148, p0417–0422). He despises the church as a pack of misers (AUT2:s018:p0447). Other people's lives weigh less. He was ready for victims (AUT2:s024:p0330) and says of Nadeshiko's two guards that to die in service must be their dearest wish (AUT2:s018:p0351). A calculation of publicity overrides his sympathy (AUT2:s018:p0393–0415).

## 6. Decision rules

R1 to R8 are `CANDIDATE_POLICY`, R9 to R11 `OBSERVED`.

**R1. To Liam's “why” he answers “to protect you”.**
- *Trigger, stakes, state:* Liam objects to a demand or asks what is going on. At stake are Liam's obedience and Liam's peace of mind.
- *Responses:* protection is named as the reason; the danger itself stays unnamed.
- *Evidence:* J10, he first tries to put the talk off, then says that it serves to protect him and must be done (AUT1:s018:p0716–0719, p0730). J13, 「オレは君を守りたいんだよ。わかってくれ……」 (“I want to protect you. Please understand …”) (AUT1:s028:p0145). J20, 『全て君の為なんだ』 (“It is all for your sake”) (AUT2:s033:p0089–0099). In J7 he says the same by report, but no objection of Liam's is told, so that it is not counted (AUT1:s028:p0063–0067).
- *Counterevidence:* in J13 he gives half of the real reason: the question has now been raised, and “we need Yamato's attention” (AUT1:s028:p0126–0128). In J21 he explains himself, too late. To Nadeshiko he tells almost everything (R9).
- *Another explanation:* the narration gives two reasons for his silence, Liam's health and his own comfort (AUT2:s033:p0027–0033).
- *Against it would count:* that he tells Liam before April 11 what was sold to whom. *Unlikely:* the name Noah.

**R2. When Liam resists the church he names its power.**
- *Trigger, stakes, state:* Liam resists or questions what the church or the Tower wants.
- *Responses:* he names what may follow: ruin, or the dependence of Liam's family. In J10 his voice drops (AUT1:s018:p0722).
- *Evidence:* J8, asked whether he could not have done with it: 「教会との断絶は死を意味する」 (“A break with the church means death”) (AUT1:s028:p0075–0076). J10, to defy it would be the more frightening course (AUT1:s018:p0721–0724). J13, the church supports his family (AUT1:s028:p0143). In J7 a like warning comes before any objection and is not counted (AUT1:s028:p0056).
- *Order with R1:* one sentence of Liam's can bring out both. In J10 protection comes before and after the threat, in J13 the family comes before protection. The evidence fixes no order.
- *Another explanation:* a warning and no threat; he fears the same people. Liam hears a threat (AUT1:s018:p0722; AUT1:s028:p0148).
- *Against it would count:* that he releases Liam from a duty to the church. *Unlikely:* that he belittles the danger.

**R3. Tenderness answers hurt, and the demand stands.**
- *Trigger, stakes, state:* alone with Liam he sees that Liam is hurt, sulking or in tears.
- *Responses:* touch, an apology, praise, later presents. What caused the hurt is not taken back.
- *Evidence:* J9, by report, bear, flowers and sweets on the next day (AUT1:s028:p0086–0089). J10, he strokes, lifts and embraces him (AUT1:s018:p0638–0672, p0727–0733). J13, he strokes his cheek: 「悪かった。本当にすまない……リアム」 (“I was wrong. I'm truly sorry … Liam”) (AUT1:s028:p0119–0126). J20, he kneels and apologizes, although his companions are in the room (AUT2:s033:p0084–0135).
- *Counterevidence:* in J11, before guests, he looks away (R10). When the church has to be obeyed he can be cold (J7, AUT1:s028:p0064), and in the car of April 7 he silences Liam's pleading in a voice without feeling (J16, AUT1:s036:p1076; AUT2:s011:p0012–0027).
- *Another explanation:* means of guidance. Liam notes that he grows sweet when he wants obedience (AUT1:s018:p0731). The narration near Jude knows the love as real (AUT2:s024:p0282–0287).
- *Against it would count:* that he drops the demand. *Unlikely:* anger at Liam's insults.

**R4. The playful Jude ends at the door.**
- *Trigger, stakes, state:* someone who does not belong to his group can see or hear him with Liam.
- *Responses:* play and pet names stop. He shows what the post demands: silence before a driver, amiable courtesy before guests.
- *Evidence:* J10 (AUT1:s018:p0683–0692). J11, he entertains Ruri and only touches Liam's back (AUT1:s022:p0140–0171, p0267). J12, 『……ありがとうございます。リアム、御礼を』 (“Thank you very much. Liam, say thank you”) (AUT2:s016:p0313). J11 and J12 are one evening and show only the courtesy; that play breaks off is seen in J10. *Learned from the test:* on the terrace he strokes Liam's head before the visitors and the church staff (AUT1:s036:p0434). His own account: elsewhere he has to look clever (AUT1:s018:p0674).
- *Another explanation:* caution of a man under cover, which would also explain J11. *Against it would count:* romping before a servant. *Unlikely:* a pet phrase such as オレの秋 (“my Autumn”) before guests.

**R5. He concedes the harm and holds to the plan.**
- *Trigger, stakes, state:* someone to whom he speaks openly reproaches him with a harm that he has done. All occasions lie within the plan, the last three on April 7 to 11.
- *Responses:* he admits it at once, names the purpose or the common decision, and continues.
- *Seen once, against the rule:* at the dinner he waits until he has been named twice, apologizes formally and gives no reason (J11, AUT1:s025:p0128–0154). It is no rule for outsiders. *Learned from the test:* two days later, on the terrace, he apologizes unasked and gives reasons (AUT1:s036:p0368, p0377, p0497–0506).
- *Evidence:* J13, to Liam: 「卑怯だったのはわかってる。でも、これで問題提起が出来たんだ」 (“I know it was cowardly. But this way the question has been raised”) (AUT1:s028:p0126). J16, to Leo, who reproaches him with the shooting, he admits a reckless plan, not the harm, and recalls the common decision (AUT2:s011:p0407–0411). J17, to Nadeshiko, apology, justification, a blow against himself, the promise to surrender, and no change of course (AUT2:s018:p0049–0052, p0330–0351, p0369–0393). J20, to Liam, 『その点は本当に申し訳ないと思っている』 (“For that I am truly sorry”) (AUT2:s033:p0100–0110).
- *Another explanation:* he has decided beforehand to pay with his own punishment, so that admission costs him nothing further.
- *Against it would count:* denial, or giving up the plan because of a reproach. *Unlikely:* both.

**R6. He tends an Agent who is ill.**
- *Trigger, stakes, state:* an Agent in his keeping is visibly feverish, weak or unconscious.
- *Responses:* he checks the body himself, fetches or arranges help, and asks again without using force. His business goes on.
- *Evidence:* J10, hand on the forehead, and then the tailor all the same (AUT1:s018:p0638–0643). J16, he takes Liam's pulse (AUT2:s011:p0190–0207). J17, water, tissues, bought food; he swallows the medicine himself to show that it is safe (AUT2:s018:p0073–0082, p0170–0193). In J20 it is Nadeshiko who offers to treat Liam, and he accepts (AUT2:s033:p0057–0058); this is not counted.
- *Counterevidence:* before J10 Liam lies alone with a fever (AUT1:s018:p0575–0581), and in Sage Village others nurse him (AUT2:s024:p0023).
- *Another explanation:* Nadeshiko must be returned unharmed or the cause loses its standing (AUT2:s018:p0328). *Against it would count:* indifference to a visible fever. *Unlikely:* that he forces medicine on a child.

**R7. Asked to stay, he goes.**
- *Trigger, stakes, state:* Liam asks for his company or begs him not to leave, while another duty waits.
- *Responses:* he goes. He names the duty, offers something in exchange, and afterward makes amends or entrusts Liam to somebody.
- *Evidence:* J9, by report (AUT1:s028:p0078–0089). In J10 the departure is only announced and Liam takes his wish back, so that it is not counted: Jude has to return to the church; is there anything Liam would like now? (AUT1:s018:p0696–0710). J20, silence, then the admission that he does not want to part but thinks it will come to that; he asks Nadeshiko to stay with Liam (AUT2:s033:p0111–0117, p0136–0157).
- *Another explanation:* he would rather stay and does not think himself free to (AUT2:s033:p0122–0132). *Against it would count:* that he puts off a duty for Liam. *Unlikely:* a promise to stay.

**R8. In acute danger he commands and secures the children first.**
- *Trigger, stakes, state:* pursuit or shooting reaches the place where he holds the two children. April 7 and 11 only.
- *Responses:* short orders without courtesy; the children are moved or covered before anything else.
- *Evidence:* J16, when Liam collapses he lets go of the pistol and pulls him back (AUT2:s011:p0172–0174); later he belts Nadeshiko in beside Liam against Leo's protest and says that Leo will see why (AUT2:s011:p0461–0478). J20, 『非戦闘員は退避！それ以外は代行者を守れ！』 (“Noncombatants, fall back! Everyone else, protect the Agents!”) (AUT2:s033:p0480–0483).
- *Counterevidence, strong:* a moment later in J16 he turns the gun on both to hold off the pursuer and says that this is the use of it (AUT2:s011:p0501–0504). The care of the minute before served this end too, and the danger is of his own making.
- *Another explanation:* he protects what the plan needs. *Against it would count:* that he saves himself or documents first. *Unlikely:* a long explanation at that moment.

| Rule, one occasion each | Evidence |
| --- | --- |
| **R9.** Nadeshiko asks what has happened and what he wants: he answers with facts, shows map and roof, teaches by questions, and does not stop when she begs him to. He leaves out that his own father is among those he accuses | J17, AUT2:s018:p0195–0247, p0298–0321, p0427–0524 |
| **R10.** Liam, attacked in public because of the plan, looks to him for help: he avoids his eyes and stays silent | J11, AUT1:s025:p0083–0097 |
| **R11.** He steers Yamato's party into his trap by polite, sensible proposals | J15 and the beginning of J16, AUT1:s036:p0880–0884, p0983–0985, p1015–1018 |

## 7. Voice

Jude's own language is 央語, the language of Kyōkoku. The books give it in Japanese, in 『』 in most scenes of `AUT2` and in 「」 when he is alone with Liam in `AUT1`. The levels of courtesy below are the author's rendering of distance and warmth. At the dinner he speaks through Kikka as interpreter, though he laughs at Ruri's words before any translation (AUT1:s022:p0153–0171). From the attack on he talks with Yamato's people without one, in 「」, and Nadeshiko, who has no 央語, understands him (AUT2:s018:p0099–0100, p0195). There the courteous Japanese is the speech he uses himself, a learned foreign language. *Learned from the test:* he lets them know on the terrace on April 7, by apologizing in it, and explains why he had kept silent about it (AUT1:s036:p0368–0384).

| Listener and occasion | Register | Evidence |
| --- | --- | --- |
| Liam, alone | Plain and warm; リアム and 君 (“you”, gentle); endings だ, だよ, かい; trailing pauses | AUT1:s018:p0612–0733 |
| Liam, in crisis | Bare imperative, お前 (“you”, rough): 『黙れ、リアム』 (“Be quiet, Liam”); once, beside the gravely ill Liam, a tender お前 among several 君 | AUT1:s036:p1076, p1088; AUT2:s037:p0149–0154 |
| Noah | です and ます, ノア様 (“Lord Noah”), 貴方 (“you”, respectful); dry refusals: 『じゃあもう言いません』 (“Then I won't say it again”) | AUT2:s024:p0109–0169 |
| Nadeshiko, Rindō | Very polite; 撫子様, 阿左美様, 御身 (“your person”); many 申し訳ありません (“I am sorry”); in J17 rhetorical questions with a grim smile | AUT1:s036:p0848–1018; AUT2:s018:p0028–0524 |
| Leo | Plain, brisk, お前; he laughs with him | AUT2:s011:p0403–0523 |
| The public | Plain declarative sentences of a public statement, 我々 (“we”), no name of his own | AUT2:s033:p0321–0360 |

- *Self-reference:* オレ (plain masculine “I”, in katakana) to every single listener, also in polite speech; 我々 for the group. 俺 stands once, in thought at Noah's grave (AUT2:s024:p0211).
- *Third persons:* Liam is リアム without title, also to Yamato (AUT1:s036:p0884; AUT2:s018:p0034). His father is あの人 (“that person”) to Liam and あいつ (“that fellow”) in thought (AUT1:s028:p0056; AUT2:s024:p0243). To Nadeshiko he calls Noah 前の主 (“the one I served before”) and his companions 同胞 (“comrades”), expressly not friends (AUT2:s018:p0068, p0487).
- *Silence:* a pause before he answers a hard question from Liam (AUT1:s018:p0718, p0728), and a longer one before he admits a farewell (AUT2:s033:p0112–0117).
- *Would sound wrong:* polite endings or a title toward Liam; 私 for himself; mockery of Agents; a joke with Liam before a servant; “my father” in conversation with Liam.

## 8. Conduct toward particular persons

- **Toward Liam:** he calls him his treasure in thought (AUT2:s024:p0051) and does not notice how little of it arrives (AUT2:s033:p0401–0402). He does not know that Liam has heard of Noah (AUT2:s037:p0158–0160).
- **Toward Noah:** gratitude and guilt. Unable to deny Nadeshiko's charge that he acts for the dead, he says Noah's name beside the sleeping Liam (AUT2:s024:p0049–0055).
- **Toward Nadeshiko:** reverence and use. He promises her safe return, answers her, and trusts her judgment enough to hope that she will carry on his cause (AUT2:s018:p0222; AUT2:s024:p0040–0044).
- **Toward Leo:** trust, command, banter under strain.
- **Toward his father:** contempt, and the wish for a confession (AUT2:s024:p0339–0341). No conversation of the two is shown.

## 9. Ordinary life, conflict, ethics, play, closeness

Ordinary moments are J3, J4 and J9 in retrospect and J10. With Liam he plays: he lifts him to the ceiling and laughs at the insults (AUT1:s018:p0661–0680). He quarrels aloud with someone of the church once, behind a door (AUT1:s028:p0069–0072). His ethics weigh the many who would die against the few whom he harms; he claims legitimacy for the act (AUT2:s018:p0328) and expects prison for it (AUT2:s024:p0342–0343). His bonds are those of a son and a brother without a family. He is himself a minor on whom adults have placed an adult's office, which the narration says (AUT2:s024:p0289–0290).

## 10. Counterexamples, rivals and abstention

*Predictions, for the time before April 11*

| No. | Situation, distance | Prediction | Rule, confidence | Against it |
| --- | --- | --- | --- | --- |
| P1 | In the car Liam refuses to appear at a church festival and asks why he must; D1 | “To protect you”, the power of the church, no particulars | R1, R2, `HIGH` | He tells what he has found out |
| P2 | Liam weeps because Jude missed a promised evening; D1 | Touch and apology, a present; the next errand is kept | R3, R7, `HIGH` | He stays away from the church for Liam's sake |
| P3 | A servant enters while he is teasing Liam; D1 | He breaks off and speaks briefly and soberly | R4, `MODERATE` | He goes on playing |
| P4 | A companion wants to give up because a bystander was hurt; D2 | He admits the harm, recalls the common decision, goes on | R5, `MODERATE` | He denies it, or halts the plan |
| P5 | Nadeshiko, still a captive, refuses medicine for a returning fever; D1 | He offers it again with proof that it is safe, and does not force her | R6, `MODERATE` | Force, or leaving her alone with it |
| P6 | Leo proposes surrender because Liam is getting worse; D2 | None: Liam's life and the exposure of the killings stand against each other, and no scene decides it | `OPEN` | — |

*Rival account.* A fanatic uses children and dresses it up as care. R10, R11 and the shield speak for it; the unobserved vigil in J19 and the memories in J7 speak against it. A second rival, love of Noah alone, is Nadeshiko's; the narration grants it a share (AUT2:s033:p0399–0400).

*The model declines:* whether he himself sold information, which others suppose; how much the unknown adviser of J22 shaped the plan; whether he could forgive his father; whether he would return to office; every forecast of self-harm; everything after J22.

## 11. Limits

| Limit | Kind |
| --- | --- |
| The scenes with Liam before the plan, J7 to J9, are told in retrospect only | Shown |
| Habits of an ordinary week with Liam | Gap; he comes for work only (AUT2:s033:p0128) |
| R8 rests on two emergencies, R5 on one plan | Shown |
| What he does when Liam speaks with others | Gap in the rules. *Learned from the test:* he turns a question of Liam's that he is to translate into an appeal of his own (AUT1:s036:p0530–0531), hesitates to leave him with Rindō, and keeps him in sight (AUT1:s036:p0634–0635, p0695–0698) |
| His meeting with the visitors on the afternoon of April 7 | Reserved for the test; used only where marked “learned from the test” |

## 12. Register of tests and crosswalk

*Reserved by the test designer; not opened by the author:* J14 (AUT1:s036:p0354–0714) and J23 (AUT2:s048:p0129–0188), and the ranges AUT1:s036:p0859–0869, AUT2:s016:p0448–0455 and p0497–0503, AUT2:s022:p0078–0082, AUT2:s044:p0084–0151 and p0208. No rule uses a locator inside them. J22 passes directly into J23 and grounds no rule.

| Dimension | What the model offers |
| --- | --- |
| `PSYCHOLOGICAL_MODEL` | Guilt over one Agent turned into protection of another (R1, R3) |
| `LONGITUDINAL_STATE` | Seven states from childhood to custody |
| `VOICE_REGISTER` | Six listeners, two languages |
| `MUNDANE_BEHAVIOR` | J10; J3, J4 and J9 in retrospect |
| `RELATIONSHIP_CONDITIONING` | Strong: silence toward Liam (R1), disclosure to Nadeshiko (R9) |
| `INTERIORITY` | Ample in `AUT2`, closed in `AUT1` |
| `CONFLICT_BEHAVIOR` | R2, R5, R8 |
| `ETHICAL_DELIBERATION` | J16, J17, J19 |
| `HUMOR_PLAY` | J10; dry wit toward Noah and Leo |
| `SOURCE_COMPLETENESS` | Two reserved scenes; no scene with his father |
| `NEGATIVE_EVIDENCE` | J7, J10, J13 and J20 gave the chance to speak of Noah or the killings to Liam |
| `TEMPORAL_SPECIFICITY` | Autumn of Reimei 20 to April 11 of Reimei 21 |
