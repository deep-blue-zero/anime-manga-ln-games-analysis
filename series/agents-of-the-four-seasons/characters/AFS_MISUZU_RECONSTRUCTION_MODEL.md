---
title: "Agents of the Four Seasons — Misuzu Henderson: bounded reconstruction model"
artifact_id: AFS_MISUZU_RECONSTRUCTION_MODEL
artifact_type: character_reconstruction_model
series: agents-of-the-four-seasons
version: "1.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AFS-INITIAL
authority_scope: "Bounded conditional rules, states, voice and limits for Misuzu Henderson in the first two books; no capability grade"
source_boundary: "Eight verified Japanese Dengeki Bunko books, AFS-JP-SPR1-W01 through AFS-JP-TWILIGHT-W01"
basis_commit: "297107e9ed3bba46a18f6d80e9f15373285b0ca2"
canonical_home: series/agents-of-the-four-seasons/characters/AFS_MISUZU_RECONSTRUCTION_MODEL.md
created: 2026-12-28
last_updated: 2026-12-28
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Misuzu Henderson: bounded reconstruction model

Misuzu Henderson (観鈴), head of the raider group Kasai, is modeled here as she is on the day in the tower, at the end of the second book. The model is bounded. No ordinary situation of hers is told, her youth and marriage are known only from Mikami's memory, and one of her scenes was hidden from the author. The [reconstruction specification](../AFS_RECONSTRUCTION_SPECIFICATION.md) applies, and no rule is promoted.
Nothing shows that this model predicts better than a page of facts, because no prediction test with separate readers was made for it. Only a retrospective comparison was made, by a judge who had chosen the hidden scene and knew it, and an audit of every rule. Of five informative points three were met only in part: the model did not foresee that she slights Hinagiku's clothes in one breath with her praise, that she goes on bargaining while Mikami fights, or that a smile unsettles her (SPR2:s033:p0920–0944; SPR2:s033:p0994–1003; SPR2:s033:p1081–1088). Two were met: she demands gratitude, and she answers reproaches with her own childhood (SPR2:s033:p1014–1017; SPR2:s033:p1064–1075). All four rules stand, three of them bounded, which is the least that a model may have; R2 and R3 rest on the same scenes as R1 and R2 of Mikami's model. Where readers predicted from a model, the models as a whole showed no advantage: for Hinagiku, Sakura, Ruri, Ayame, Renri and Raichō the comparison was with a page of facts, for Ichizu and Taiga with readers who had only the openings of the scenes.

## 1. Header

```yaml
subject: "Misuzu Henderson, AFS-P-GOZEN; discovery id: null"
state: "Misuzu@SPR2"
continuity: "the Japanese novels, one continuity"
source_boundary: "AFS-JP-SPR1-W01 and AFS-JP-SPR2-W01, without the reserved scene"
temporal_boundary: "her youth, told in retrospect, to the day in the tower, spring of Reimei 20"
basis_commit: "297107e9ed3bba46a18f6d80e9f15373285b0ca2"
model_version: "1.0"
inspection_lanes: [JAPANESE_TEXT]
excluded_evidence: "one reserved scene; Hinagiku's testimony in a conference; the scene of sexual violence apart from the talk of the adults"
```

## 2. Access to the inner life

In the visible scenes Misuzu's own thoughts are given only in the cafeteria, when she is a prisoner (SPR2:s036:p0007–0023; SPR2:s036:p0086–0088). Elsewhere she is seen by Nadeshiko, Hinagiku or Mikami. The harshest sentences about her, that she is self-centered in everything and knows no understanding of others (SPR2:s030:p0695–0698), stand among Mikami's thoughts.

## 3. Stable dispositions

Misuzu shows three traits on several occasions.

- She calls possession motherhood. She tells the seven-year-old Nadeshiko that she is her mother because she has decided it (SPR2:s029:p0513–0525), and she calls Hinagiku by the name of the child she lost (SPR2:s031:p0221–0222).
- She counts her own suffering as proof that others can bear theirs (SPR2:s031:p0419–0421; SPR2:s033:p0870).
- She relies on Mikami (SPR2:s030:p0790; SPR2:s033:p0882; SPR2:s036:p0021).

## 4. States and changes

Misuzu's states before Reimei 20 are told by Mikami.

| Valid | State | Cause |
| --- | --- | --- |
| Youth, told in `SPR2` | A girl who hates weapons and has several times been assaulted by men; with Mikami's help she kills one of them (SPR2:s030:p0711; SPR2:s030:p0723–0761) | `CONTEXT` |
| Marriage, told in `SPR2` | She marries to escape her parents, is beaten and loses a child; the husband is dead when Mikami clears the house, and the text does not say by whose hand (SPR2:s030:p0774–0794; SPR2:s033:p0873–0876) | `RELATIONSHIP` |
| After it, to Reimei 20 | Head of the group, who wants to change the world by killing Agents (SPR2:s030:p0797; SPR2:s030:p0811–0815) | `ROLE`; her motive is `UNRESOLVED` |
| Captivity of Hinagiku | Mother and tyrant by turns (SPR2:s031:p0198–0205) | `ROLE` |
| Day in the tower | She no longer wants the dead child's name used for Hinagiku (SPR2:s033:p0853–0856) | `RELATIONSHIP` |

## 5. Values and appraisal

Misuzu notices whether she is obeyed, thanked and needed. By her own words she wants a position above the gods, so that nobody can press her down again (SPR2:s033:p0884–0886). In the cafeteria two things are named that could matter to her, the group and Mikami (SPR2:s036:p0021). In the cafeteria his danger overrides her bargaining and defiance (SPR2:s036:p0065–0081; SPR2:s036:p0107). *Learned from the test:* while he only fights, she stands by, calls the fight amusing and goes on bargaining (SPR2:s033:p0994–1003). The suffering of a captive child overrides nothing in the visible scenes.

## 6. Decision rules

The rules for Misuzu cite occasions by number; "occasion 1" is G1 in the list of occasions. Occasions 1 and 2 belong to the taking of Nadeshiko, 8 to 10 to the captivity of Hinagiku, 7 and 12 to one day. Occasions 3 to 6 are Mikami's memory.

**R1. A captive child does not say or do what she demands.** `CANDIDATE_POLICY`; occasions 2 and 10, and the summary 9. *Response:* she forces compliance, by command, threat or blows. *Evidence:* Nadeshiko denies that she is her mother and does not thank her; Misuzu's voice hardens, she demands gratitude and strikes her (SPR2:s029:p0550–0579). Of Hinagiku's years it is said that a wrong answer brought blows and reproach (SPR2:s031:p0201–0205); in the eighth year she threatens to kill those whom Hinagiku protects (SPR2:s031:p0322–0333). *Counterevidence:* at the beginning she is friendly and asks about warmth and hunger (SPR2:s029:p0498–0509), in a manner that Nadeshiko finds theatrical. *Limits:* no fixed order of these forms is shown, and the rule says nothing about the violence of others in occasion 10. *Another explanation:* haste, on occasion 2. *Against it would count:* she lets a refusal stand. *Unlikely:* an apology to the child.

**R2. Mikami objects to one of her aims.** `CANDIDATE_POLICY`; occasions 1, 4, 10, and 7 in part, where he accepts the abduction and objects only to her plan for children, and she falls silent before she turns his words round. The same scenes carry R1 of Mikami's model. *Response:* she reinterprets the objection or overrules it, and keeps the aim. *Evidence:* 「連れていきます」 (we are taking her with us; SPR1:s041:p0208–0212); she marries although he tries to stop her (SPR2:s030:p0775–0776); she turns his protest into the question whether he likes girls such as Hinagiku (SPR2:s030:p0671–0674); 「美上はどうして私のすることに反対するの？」 (why do you oppose what I do, Mikami?; SPR2:s031:p0270). *Exception:* on tactics she follows him, grumbling (SPR2:s033:p0655–0657; SPR2:s033:p0699–0705). *Counterevidence:* later on the same day she wonders whether the plan was a mistake (SPR2:s033:p0867). *Another explanation:* he only advises, and nothing forces her to yield. *Against it would count:* she drops an aim because he objects. *Unlikely:* a dispute settled by his reasons.

**R3. She is in a crisis of her own, or sets herself an aim that she cannot reach alone.** `CANDIDATE_POLICY`; occasions 3, 5, 6, 7, the first three in Mikami's memory. The same scenes carry R2 of Mikami's model: they are one body of evidence, and the two rules do not confirm each other. *Response:* she turns to Mikami and asks him to help, whereas in running a captivity she simply orders him (SPR2:s031:p0333). *Evidence:* 「手伝って」 (help me) or a variant of it at each of these points (SPR2:s030:p0720; SPR2:s030:p0779–0788; SPR2:s030:p0799; SPR2:s030:p0817). *Counterevidence:* to the group she gives orders (SPR1:s041:p0213). *Another explanation:* a habit of speech that Mikami remembers because it binds him. *Against it would count:* she conceals such a wish from him. *Unlikely:* asking a subordinate other than him.

**R4. She is told that she has harmed someone.** `CANDIDATE_POLICY`; occasions 7, 10; both times it is Mikami who tells her. In the hidden scene she answers Hinagiku in the same way (SPR2:s033:p1014–1017; SPR2:s033:p1064–1075). *Response:* she answers with her good intention or with her own suffering. *Evidence:* she had meant well by everyone (SPR2:s030:p0685); 「ふふふ、私と同じじゃない。おそろいね」 (why, she is just like me; we match; SPR2:s030:p0692); others have it harder (SPR2:s031:p0419–0421). *Counterevidence:* she is silent for a moment, as if she felt that he was right (SPR2:s030:p0684, a conjecture of the narration), and she half admits a mistake before she turns to her own marriage (SPR2:s033:p0867–0870). *Another explanation:* she defends herself before her men. *Against it would count:* she names the harm without an excuse. *Unlikely:* remorse in plain words.

`OBSERVED` once each: when Mikami's life is threatened she loses her composure, pleads for him, and gives up the codes (SPR2:s036:p0065–0081; SPR2:s036:p0107); she puts the blame for a massacre on the captive child (SPR2:s031:p0191–0195); the smallness of a captive reminds her of the lost girl and changes a plan to kill into one to take (SPR1:s041:p0202–0211).

**Precedence.** An objection that names harm can set off R2 and R4 together, as on occasions 7 and 10. No order is shown.

## 7. Voice

Misuzu says 私 and keeps feminine endings, わ, のよ and かしら, also in anger.

| Listener | Form |
| --- | --- |
| Nadeshiko | 撫子ちゃん, あなた; she speaks of herself as お母さん (mother); then 「感謝しろって言ってるでしょ」 (I am telling you to be grateful; SPR2:s029:p0571) |
| Hinagiku | the lost child's name, blacked out in the print; 雛菊 before a threat (SPR2:s031:p0322–0326) |
| Mikami | 美上 without title; coaxing questions, laughter, 「お願いよ」 (please; SPR2:s033:p0886) |
| Enemies | scorn, then short cries: 「やめて」 (stop; SPR2:s036:p0013; SPR2:s036:p0074) |

Others call her 御前; Mikami in the past, and once in alarm, says お嬢様 (SPR2:s030:p0792; SPR2:s031:p0422). It would sound wrong if she thanked a captive or spoke politely to Mikami.

## 8. Conduct toward particular persons

Misuzu's conduct toward Mikami is trust and command at once; by her account she withheld him from her plan because he is hers (SPR2:s031:p0248). Toward Hinagiku it is possession, pride in her strength (SPR2:s030:p0667–0668), and caution after the escape (SPR2:s033:p0684). Toward Nadeshiko she repeats the first captivity. The others keep silent before her moods (SPR2:s030:p0659–0661).

## 9. Ordinary life, conflict, ethics, play and closeness

Misuzu's ordinary life is not told; one sentence says that she used to call Mikami for small talk (SPR2:s030:p0777). She makes an ethical claim, that people with power fail those who need help (SPR2:s030:p0811), and her acts contradict it. She planned to have children borne by captive girls (SPR2:s030:p0655–0657). This is planned sexual violence against children, whatever she calls it. That the violence she suffered made her pass it on is Mikami's reflection (SPR2:s030:p0826–0831).

## 10. Counterexamples, rivals and abstention

Misuzu's cry for Mikami is the strongest counterexample to a purely cold reading. The chief rival to four separate rules is one refusal to be powerless, which the evidence allows and does not require.

The model declines to say how and by whose hand her husband died, whether she loves anyone, what she felt for her dead child beyond her tears and words, whether she would have killed Nadeshiko, and anything after the cafeteria.

## 11. Limits

- Shown: her moods vary, and those around her can hardly predict them (SPR2:s030:p0660).
- Gap: daily life, solitude, her parents, the raid of Reimei 10 from her side.
- Shown only in the hidden scene: to an Agent who is no longer in her power she speaks as a mother, then bargains and threatens, and at last shouts that she will not be made a fool of (SPR2:s033:p0920–0944; SPR2:s033:p0999–1007; SPR2:s033:p1081–1088).

## 12. Predictions, register of tests and crosswalk

These predictions concern Misuzu before her arrest, except P5.

| No. | Situation | Prediction | Rule, distance, confidence | Would count against it |
| --- | --- | --- | --- | --- |
| P1 | Nadeshiko refuses a present in the base | Command, threat or blow; no order claimed | R1, D1, `MODERATE` | She lets it pass |
| P2 | Mikami advises releasing a captive for profit | She keeps the aim and reproaches or teases him | R2, D1, `MODERATE` | She agrees |
| P3 | A member of the group reproaches her with a death | She speaks of her intention or of her own pain | R4, D2, `LOW` | A plain admission |
| P4 | She wants a man who has struck her out of the way | She asks Mikami to help | R3, D1, `MODERATE` | She hides it from him |
| P5 | In prison she learns that Mikami has testified against her | The model abstains | `OPEN` | — |

No D3 contract is offered.

**Register of tests.** Occasion 11 (SPR2:s033:p0917–1152) was hidden from the author. A judge who knew it compared it with the model afterwards. Of five informative points two were met, three in part, and none was contradicted. No separate reader made predictions.

**Crosswalk to the generic method.** PSYCHOLOGICAL_MODEL: 5, 6. LONGITUDINAL_STATE and TEMPORAL_SPECIFICITY: 4. VOICE_REGISTER: 7. RELATIONSHIP_CONDITIONING: 8. INTERIORITY: 2, one scene. CONFLICT_BEHAVIOR: R1, R2. ETHICAL_DELIBERATION: R4, 9. NEGATIVE_EVIDENCE: 10. SOURCE_COMPLETENESS: one scene hidden. MUNDANE_BEHAVIOR and HUMOR_PLAY: hardly attested. Plain numbers are sections. For scenario readiness, DIALOGUE with Mikami and with captives has evidence, PROFESSIONAL_CONTEXT little, and MUNDANE_SOCIAL, ROMANCE_RELATIONSHIP and CROSS_SCENARIO none that would carry a prediction.
