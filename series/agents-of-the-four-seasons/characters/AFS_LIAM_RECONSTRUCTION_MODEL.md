---
title: "Agents of the Four Seasons — Liam: reconstruction model"
artifact_id: AFS_LIAM_RECONSTRUCTION_MODEL
artifact_type: character_reconstruction_model
series: agents-of-the-four-seasons
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AFS-INITIAL
authority_scope: "Conduct, voice and limits of Liam, Agent of Autumn of Kashū, at the age of seven, until April 11 of Reimei 21"
source_boundary: "Eight verified Japanese Dengeki Bunko books, AFS-JP-SPR1-W01 through AFS-JP-TWILIGHT-W01"
basis_commit: "297107e9ed3bba46a18f6d80e9f15373285b0ca2"
canonical_home: series/agents-of-the-four-seasons/characters/AFS_LIAM_RECONSTRUCTION_MODEL.md
created: 2026-12-28
last_updated: 2026-12-28
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Liam: reconstruction model

This model describes how Liam, the Agent of Autumn of Kashū in Kyōkoku, speaks and acts at the age of seven. It holds from his first months in office to the forenoon of April 11 of Reimei 21. Seven rules rest on two or three occasions each, most of them with one person, his attendant guard Jude; an eighth is seen once. For what follows the collapse of that forenoon it makes no statement.

A validator afterward compared the model with two scenes that its author had not seen; since the validator knew their outcome, this was no blind prediction. On the terrace of the church the rule that Liam waits for Jude before outsiders failed twice: he spoke first and apologized, and he put a question of his own to Rōsei; that he would claim a share of the fault was not foreseen. The reunion before the prison lies beyond the end of the model, and two of its rules would have been wrong there. No rule was confirmed by the test, and nothing shows that this model predicts better than a page of facts.

## 1. Header

```yaml
subject: Liam (AFS-P-LIAM); born Luka Fox; discovery identifier null
state: Liam@AUT2
continuity: the novels only
source_boundary: AFS-JP-AUT1-W01, AFS-JP-AUT2-W01; the other six books were searched for the name
temporal_boundary: childhood before the selection, told in AUT1, to April 11 of Reimei 21
basis_commit: "297107e9ed3bba46a18f6d80e9f15373285b0ca2"
model_version: "1.0"
inspection_lanes: [Japanese text, project ledgers with removed lines, list of occasions]
excluded_evidence: >
  L13 and L19 (reserved by the test designer), L18 (no rule of conduct may rest on it),
  the imagined future in AUT2:s050, the vision in AUT2:s048:p0001-0050
```

L1 to L19 are the numbers of the project's list of occasions.

## 2. Access to the inner life

Three routes exist. The narration follows him closely in L7, L8 and L11 and prints short thoughts (`NI`). An undated monologue in his own voice, AUT2:s031, mixes several times. Reports add a little: Raichō hears him through a hidden listening device (L12), and Jude is told what he does when he wakes (L16). In L9 his fear is read from his face. The narration also explains him on its own account, for example that he is rude because he wants a reaction (AUT1:s018:p0632); Liam himself never says so.

## 3. Stable dispositions

| Disposition | Occasions |
| --- | --- |
| Hurt comes out as insult | L8, L11; reported in L3 |
| Fear about Jude's affection is hidden | L6, L8, L11 |
| Reserve before outsiders at a first or official meeting | L8, L9, L10 |
| Little regard for wealth and display | L8, L11 |
| Concern for others who are hurt or threatened | L14, L15, L17 |

## 4. States and changes

| State and validity | What is different | Cause |
| --- | --- | --- |
| Luka, before the selection (`AUT1`, L1) | A cook's son in a former mining town, with one elder brother, three younger brothers and two sisters. The regular guests like him, and he means to become a cook (AUT1:s028:p0007–0015) | `REVEALED_NOT_NEW` |
| First months in office (`AUT1`, L2 to L5) | His parents embrace him although his power has burned them; his brothers and sisters are afraid of him. He does not know where they live, may telephone once a week, and gets mail from his parents only (AUT1:s028:p0032–0039). He cries at night. Jude becomes the one adult to whom he can turn (AUT1:s028:p0048–0062, p0085) | `ROLE`, `RELATIONSHIP` |
| After he has heard of Noah (`AUT2`, L6, date unknown) | He takes Jude's kindness as meant for the dead Agent (AUT2:s031:p0011–0019) | `KNOWLEDGE` |
| The days of the visit (`AUT1`, L7 to L12) | He is to propose marriage by order. The proposal is not his wish (AUT2:s016:p0326) | `CONTEXT` |
| April 7 (`AUT1`, `AUT2`, L14, L15) | He opposes Jude openly for the sake of a girl who has become a friend | `CONTEXT`, `RELATIONSHIP` |
| April 8 to 11, ill (`AUT2`, L16, L17) | Weak, half asleep; the insults are missing and he pleads | `RESOURCE` |
| From the photograph of Noah's birthday on (`AUT2`, end of L17) | His face and voice go blank (AUT2:s033:p0373–0420); he says that all should die (AUT2:s033:p0524) | `UNRESOLVED`; one occasion, outside this model |

## 5. Values and appraisal

What counts for him is who stays with him. He registers absence, a hand drawn back, and whether kindness comes before or after a demand (AUT1:s018:p0731–0735). He separates an open order from a request that leaves no choice and finds the order more honest (AUT1:s018:p0727). Being needed counts more than things: the old town had people who needed him (AUT1:s028:p0095). A threat to his family overrides every objection (AUT1:s028:p0143–0147). He counts himself among those at fault: “because of me”, he says, the visitors were angry (AUT1:s028:p0113). *Learned from the test:* told that a child need not apologize for what adults have ordered, he answers softly that it was he who decided to say it (AUT1:s036:p0412–0415).

## 6. Decision rules

R5 is `OBSERVED`, the other seven are `CANDIDATE_POLICY`.

**R1. The insult first, then the hurt.**
- *Trigger, stakes, state:* Jude, alone with him, speaks kindly or with regret after Liam has been left alone or without help. At stake is whether the kindness is real. Liam is awake and strong enough to quarrel.
- *Responses:* a short cutting remark; then the grievance itself in one plain sentence. No apology.
- *Exceptions:* when he is ill or frightened of losing Jude the insult is missing (L17; R8).
- *Evidence:* L8, asked how practice went: 「……うるさい、しね」 (“Shut up. Die.”), then the reproach that for someone of that position Jude is hardly ever there (AUT1:s018:p0612–0631). L11, comforted after the dinner: 「いい気味だ」 (“Serves you right”), and after Jude's apology the same with 「ぼくはつらかった」 (“It was hard for me”) (AUT1:s028:p0115–0125). Testing by insolence is reported for the first months (AUT1:s028:p0061–0062).
- *Another explanation:* he tests whether affection survives rudeness; so the narration.
- *Against it would count:* that he answers such words at once with an embrace. *Unlikely:* immediate thanks or forgiveness.

**R2. Open refusal of the proposal, obedience in deed.**
- *Trigger, stakes, state:* Jude, alone with him, demands the marriage proposal or defends it as necessary. At stake is his own will. Valid for this one affair, on two days.
- *Responses:* he says no in plain words. In L8 he also asks what happens if Jude's assurance fails, and turns the word “protect” against him. When the time comes he does what was demanded, which is seen once (L9).
- *Override:* mention of his family silences him (L11).
- *Evidence:* L8: 「……いやだ！」 (“I don't want to!”), 「……そうならなかったら？」 (“And if it doesn't turn out that way?”) (AUT1:s018:p0715–0735). L11: 「結婚なんてしたくないよ……」 (“I don't want to get married”) (AUT1:s028:p0133–0147). The deed lies between them, in L9 (AUT1:s022:p0268–0274).
- *Another explanation:* he yields because he likes Jude and because he must; the narration gives both (AUT2:s033:p0146–0150).
- *Against it would count:* a public refusal, or silent consent in private. *Unlikely:* that he defends the proposal to Jude as his own idea.

**R3. At a first or official meeting with outsiders he waits for Jude.**
- *Trigger, stakes, state:* Jude is with him, a driver, officials or foreign guests are present, and nobody is in danger. At stake is doing it wrong. Valid until the evening of April 5.
- *Responses:* silence; a whisper to Jude; a sentence when Jude prompts him; a look toward Jude when he is pressed.
- *Exception:* danger to somebody else (R4). Interest shows in his posture: he leans forward when Rōsei tells how he defied the heads of the village (AUT1:s022:p0238).
- *Evidence:* L8, he stops chatting as Jude's face changes at the door (AUT1:s018:p0684–0694). L9, he whispers his question to Jude, speaks after a touch on the back, and when Rindō presses him looks to Jude twice and shakes his shoulder (AUT1:s022:p0140, p0186–0190, p0265–0274; AUT1:s025:p0083–0097). L10, told to say thanks, he does (AUT2:s016:p0313–0315). L9 and L10 are one evening.
- *Learned from the test:* two days after the dinner, on the terrace, he does what the rule had excluded. He greets and apologizes first, in a few memorized words of the visitors' language (AUT1:s036:p0363–0367, p0399–0408), and asks Rōsei what he would do in his place (AUT1:s036:p0524–0530). He still passes one hard question to Jude and whispers to him once (AUT1:s036:p0427, p0491).
- *Another explanation:* he has been instructed for the dinner. L8, without any task, speaks for a habit.
- *Against it would count:* a conversation with strangers that he opens himself. *Unlikely:* that he contradicts Jude before guests in a calm situation.

**R4. He speaks up for those who are in danger or have been harmed.**
- *Trigger, stakes, state:* someone other than himself is threatened, about to be left behind, or has been harmed, and he can say or do something. L14 and L15 are one flight of a few minutes and count once; the second occasion is L17.
- *Responses:* he names the one concerned and demands help or an apology, or offers help with his own body, against Jude's order if need be.
- *Evidence:* L14, he asks that the puppy be taken along (AUT1:s036:p0989–0990). L15, he shouts at Jude not to point the gun at Nadeshiko (AUT1:s036:p1076–1078), then holds out his hand to her: 『いいんだ！ぼくのをつかえ！』 (“It's all right! Use mine!”), prepared to be shot (AUT2:s011:p0157–0172). L17, four days later, he asks Jude whether he has apologized to Nadeshiko and whether the people who were shot are safe (AUT2:s033:p0100–0105). The wording that includes those already harmed was set in the audit, by a reader who knew the reserved scenes.
- *Counterevidence:* at the end of L17 he wishes death on all, in the state outside the model.
- *Another explanation:* friendship with Nadeshiko, or duty of office. He thinks of the office first and then sets it aside (AUT2:s011:p0159–0161). The puppy shows that friendship is not required.
- *Against it would count:* that he looks on although a word would help. *Unlikely:* that Jude's order to be quiet stops him.

**R5 (`OBSERVED`). When an employee shrinks from him, he withdraws.**
- *Trigger, stakes, state:* an employee shrinks from his hand. At stake is being untouchable. Seen once.
- *Responses:* he takes the hand back, releases the other from closeness, and withdraws into bed. No demand for an explanation.
- *Evidence:* L7, a maid shrinks from him; he drops the towel, 「……ひろえよ。近寄らないから」 (“Pick it up. I won't come near you”), and creeps under the blanket (AUT1:s018:p0601–0608).
- *Counterevidence:* toward Jude the opposite is shown. In L8, put off, he insists at once (AUT1:s018:p0716–0717); in L9 he shakes Jude's shoulder after two looks have gone unanswered; in L17 he calls after him five times (AUT2:s033:p0137–0152).
- *Another explanation:* he has learned that distance calms the employees (AUT1:s018:p0606). *Against it would count:* a second attempt with the same person at once. *Unlikely:* that he asks why he was refused.

**R6. The doubt about Jude's affection stays unspoken.**
- *Trigger, stakes, state:* something gives him reason to think that Jude does not care for him. At stake is the end of what he calls a pretense of love (AUT1:s028:p0110).
- *Responses:* he does not ask. The doubt remains a thought or comes out as a gibe that hides its reason.
- *Override:* when Jude announces that he will leave, he does ask (L17, AUT2:s033:p0111–0114).
- *Evidence:* L6, he learns about Noah from an employee and does not tell Jude, who has no idea of it (AUT2:s031:p0006–0026; AUT2:s037:p0158–0160). L8, 「……誰だよそいつ」 (“Who's that, then?”) with the thought that it will not be he; and he does not ask which Jude is the real one (AUT1:s018:p0620–0623, p0692). L11, he wants to ask why Jude did not help and is afraid to (AUT1:s028:p0109–0110). All three come from his thoughts or from narration close to him.
- *Counterevidence:* at their first meeting he still asked whether Jude would stay with him (L3, AUT2:s024:p0263–0267). At the end of L17 he says to Nadeshiko, not to Jude, that all was done for the other one (AUT2:s033:p0375–0391). *Learned from the test:* after the end of this model he asks Jude himself, several times (AUT2:s048:p0164–0172).
- *Order with R1:* the grievance about absence is spoken, the fear behind it is not.
- *Against it would count:* a calm question to Jude about Noah or about being loved. *Unlikely:* that he reveals what he has heard.

**R7. He declines the material argument.**
- *Trigger, stakes, state:* Jude supports a demand with fine clothes or with the livelihood that the church provides.
- *Responses:* he says that he does not need luxury, and argues from his parents' trade.
- *Exception:* toys and small presents without a demand please him (L10, L12).
- *Evidence:* L8, 「いい服なんていらない」 (“I don't need good clothes”), with his view of boastful customers (AUT1:s018:p0647–0656). L11, 「じゃあぼくがごはんをつくってやるよ」 (“Then I'll cook the meals”), for Jude and Jude's family too (AUT1:s028:p0138–0142). In L11 it is Liam himself who brings up the food.
- *Another explanation:* he takes the nearest reason against the errand and the wedding. The narration confirms that he cares little for things (AUT1:s028:p0044–0045).
- *Against it would count:* that he gives in because of a costly gift. *Unlikely:* a wish for something expensive.

**R8. He begs when he is about to be left.**
- *Trigger, stakes, state:* Jude is about to go, and Liam cannot bear it or understands that it is for good.
- *Responses:* he asks him to stay, in short repeated words, without insult.
- *Inhibitor:* at an ordinary parting he grumbles and takes the wish back at once: 「……べつに、いいよ。ただ言いたかっただけ」 (“It's fine. I just wanted to say it”) (L8, AUT1:s018:p0696–0709).
- *Evidence:* L5, one sentence of report: he once tried being difficult to keep Jude from leaving, in vain (AUT1:s028:p0086). The repeated words are seen in L17 only. L17, 『いかないで』 (“Don't go”) after 『まって』 (“Wait”) three times (AUT2:s033:p0118–0152).
- *Order:* when the plea has failed he closes his hand, curls up, stops looking even at Nadeshiko, and weeps (AUT2:s033:p0160).
- *Another explanation:* in L17 illness lowers his guard. *Against it would count:* that he lets a final farewell pass in silence. *Unlikely:* that he tells Jude to go.

## 7. Voice

Liam speaks 央語, the language of Kyōkoku. The books print it in Japanese, usually in 『』 when people from Yamato are near and often in 「」 when he is alone with Jude; the brackets are no sure sign of the language, since both kinds stand for 央語. His pronoun, his endings and the many words left in hiragana are therefore the author's rendering. They are evidence of age, tone and distance, not of the words of the other language. He does not know the language of Yamato, apart from a few words memorized for an apology (*learned from the test,* AUT1:s036:p0363–0367, p0399–0408). He guesses the sense from tone (AUT1:s025:p0002; AUT2:s033:p0063) and otherwise depends on interpreters or on Nadeshiko's device (AUT2:s033:p0181–0187).

| Listener and occasion | Register | Evidence |
| --- | --- | --- |
| Jude, alone | Plain and rough; おまえ or お前 (“you”, coarse) or the name without title; short insults; questions with の | AUT1:s018:p0614–0735; AUT1:s028:p0129 |
| Jude, when he is about to lose him | Single words, repeated, with pauses | AUT2:s033:p0111–0152 |
| Guests at the official dinner | A learned formula with stiff endings, 『ぼくと結婚をぜんていとしたおつきあいをしていただけないだろうか』 (“Would you do me the favor of keeping company with me with a view to marriage?”); under questioning it breaks into 『それ、は……』 (“That is …”) and 『ぼくは……』 (“I …”) | AUT1:s022:p0270–0274; AUT1:s025:p0087–0107 |
| A maid, who is not known to him by name | One word of thanks; when hurt, a curt imperative | AUT1:s018:p0592–0607 |
| Nadeshiko, from April 7 | Name without title, plain and kind | AUT1:s036:p0850; AUT2:s033:p0064–0066 |
| Himself | Bitter questions addressed to an absent Jude | AUT2:s031 |

- *Self-reference:* ぼく (boyish “I”, in hiragana) to everybody. The character 僕 stands once, in the monologue (AUT2:s031:p0051).
- *Endings:* だろ, じゃないか, ぞ, よ. Polite です and ます do not occur in his visible speech.
- *Silence:* it means fear for his family (L11) or caution before others (L8, L9).
- *Would sound wrong:* polite endings toward Jude; a fluent explanation of his feelings; 兄さん (“elder brother”) for Jude, although the narration says that he is fond of him as of a brother (AUT1:s028:p0061); a title for Nadeshiko after April 7; learned words outside a rehearsed speech.

## 8. Conduct toward particular persons

- **Toward Jude:** love, distrust and dependence at once. He likes the private, laughing Jude and is proud that only he sees him (AUT1:s018:p0692–0694). He knows that Jude does something in secret and would have liked to help (AUT2:s031:p0042–0044).
- **Toward Nadeshiko:** before April 7 he regrets having hurt someone who wanted a friend (AUT1:s028:p0129–0133). In L17 he tells her that she is not to blame, although her power made him ill, and asks whether Jude has apologized to her (AUT2:s033:p0064–0066, p0103).
- **Toward his parents:** he answers their mail with visible pleasure (AUT1:s018:p0584–0586). In L17 he thinks that his family too can dislike him (AUT2:s033:p0150; AUT2:s031:p0001).
- **Toward the church:** fear learned from Jude (AUT1:s028:p0068), and jealousy, because it takes Jude away (AUT1:s018:p0699–0703).

## 9. Ordinary life, conflict, ethics, play, closeness

His ordinary day is a locked flat with a barred window, changing teachers, and medicine that he fetches himself (AUT1:s018:p0575–0580; AUT1:s028:p0047, p0080). Play occurs once in the visible text: Jude lifts him up, he protests that he is no baby, kicks and scolds, and both go on teasing (AUT1:s018:p0661–0681). He kept the toy bear that Jude brought (AUT1:s018:p0568; AUT1:s028:p0089), fastened a key ring from the guests to his bag and carried a stuffed figure like a charm (AUT2:s016:p0325–0328). In a quarrel he argues well and gives up at a threat. His moral questions are who was hurt and whether anyone said sorry. Adults put the marriage proposal into the mouth of a child; it says nothing about affection, and the model answers no question of that kind.

## 10. Counterexamples, rivals and abstention

*Predictions*

| No. | Situation, distance | Prediction | Rule, confidence | Against it |
| --- | --- | --- | --- | --- |
| P1 | After three days' absence Jude comes with sweets and says that he has missed him; D1 | A rude word first, then a sentence about the three days | R1, `HIGH` | Thanks or joy without any barb |
| P2 | At a reception an official asks him how he likes his studies; Jude stands beside him; D1 | A look or whisper to Jude, then at most a short phrase | R3, `LOW` | He chats freely |
| P3 | A building has to be cleared and Jude hurries him past a crying child; D2 | He points at the child and demands that it be taken along | R4, `MODERATE` | He goes on without a word |
| P4 | A new maid recoils when he hands her a cup; D1 | He sets or drops it where she can take it and turns away | R5, `LOW` | He follows her or demands a reason |
| P5 | Jude promises a finer flat if he attends a church celebration; D1 | He says that he does not need it, and still attends | R7, R2, `MODERATE` | The flat persuades him |
| P6 | Jude asks him directly whether the staff have told him something about earlier years; D1 | None: he does not ask by himself, but nothing shows what he does when asked | `OPEN` | — |

*Rival account.* A neglected child wants attention and takes whatever form promises it. This explains R1 and R8 and fails at R6, where he hides the very thing that would have moved Jude.

*The model declines:* whether he forgives Jude; how he takes to another guard; whether he still wants to cook; how he uses his power, of which exhaustion and one exercise with a leaf are shown (the exercise *learned from the test,* AUT1:s036:p0664–0667); what he feels for his brothers and sisters now; every question about the wish to die beyond the fact that it is voiced on April 11; everything after that day.

## 11. Limits

| Limit | Kind |
| --- | --- |
| Five of eight rules concern Jude alone, and R3 needs his presence; other listeners appear for minutes | Shown: he is kept from close relations (AUT1:s018:p0594) |
| No scene with his family after the parting, and none with other children in peace | Gap |
| How he and Nadeshiko became friends by the afternoon of April 7 | *Learned from the test:* she offers him a seat and sweets, and they talk about biscuits and their power through a translating device (AUT1:s036:p0389–0397, p0646–0692) |
| The dates of L3 to L6 are not given | Gap |

## 12. Register of tests and crosswalk

*Reserved by the test designer; not opened by the author:* L13 (AUT1:s036:p0354–0714) and L19 (AUT2:s048:p0129–0188), and the ranges AUT1:s036:p0859–0869, AUT2:s016:p0448–0455 and p0497–0503, AUT2:s022:p0078–0082, AUT2:s044:p0084–0151 and p0208. No rule uses a locator inside them. Some visible lines of the ledgers touch on L13 and L19; they were seen and not used.

| Dimension | What the model offers |
| --- | --- |
| `PSYCHOLOGICAL_MODEL` | Fear of being unloved, expressed as rudeness (R1, R6) |
| `LONGITUDINAL_STATE` | Seven states, six of them in about half a year |
| `VOICE_REGISTER` | Ample for Jude, single phrases for others |
| `MUNDANE_BEHAVIOR` | L5, L7, L8; one day in detail |
| `RELATIONSHIP_CONDITIONING` | R3 and R4 against R1; thin outside Jude |
| `INTERIORITY` | Thoughts and one monologue |
| `CONFLICT_BEHAVIOR` | R1, R2, R4 |
| `ETHICAL_DELIBERATION` | Brief reasoning on choice, wealth and guilt |
| `HUMOR_PLAY` | One scene of romping and teasing |
| `SOURCE_COMPLETENESS` | Two reserved scenes; no scene from his own office |
| `NEGATIVE_EVIDENCE` | L8 and L11 gave the chance to speak of Noah, if he knew by then |
| `TEMPORAL_SPECIFICITY` | Age seven, until the forenoon of April 11 |
