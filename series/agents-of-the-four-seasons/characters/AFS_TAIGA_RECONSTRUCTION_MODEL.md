---
title: "Agents of the Four Seasons — Kodachi Taiga: bounded reconstruction model"
artifact_id: AFS_TAIGA_RECONSTRUCTION_MODEL
artifact_type: character_reconstruction_model
series: agents-of-the-four-seasons
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AFS-INITIAL
authority_scope: "Bounded conditional model of Kodachi Taiga at the end of the eighth book; no literary finding and no capability grade"
source_boundary: "Eight verified Japanese Dengeki Bunko books, AFS-JP-SPR1-W01 through AFS-JP-TWILIGHT-W01"
basis_commit: "297107e9ed3bba46a18f6d80e9f15373285b0ca2"
canonical_home: series/agents-of-the-four-seasons/characters/AFS_TAIGA_RECONSTRUCTION_MODEL.md
created: 2026-12-28
last_updated: 2026-12-28
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Kodachi Taiga: bounded reconstruction model

Kodachi Taiga (小太刀大河) appears in the eighth book only, and this model is bounded. What the narration shows of him happens on May 31 of Reimei 21, when he and Amane Ichizu abduct the Archer of Dusk, Fugeki Kaguya. Earlier years are known almost entirely from one account of his own, in which he asks to be allowed an excuse. Missing are his daily life, his schooling, his mother, friends other than Ichizu, any talk with his father before the crime, and his dealings with the bookkeeper Nagumo, which are only summarized. The model was tested once, retrospectively, on a whole scene of the same book that had been hidden from its author. It predicted no better than a reader without the model. Of five questions, the model's answers were supported in three, partly supported in one and contradicted in one; the reader's in two, two and one. Without the one question about what cannot be known, both have two, one and one. The model is useful for the rules R1 and R5, which are the best supported but could not be tested, for the change of his tone toward Kaguya (R4), and for what cannot be said about Nagumo. It is not useful for when he intervenes on Ichizu's behalf, or for anything after May 31.

The test used an earlier wording, corrected since. What the hidden scene shows is marked “learned from the test” and supports no rule. The model follows the [reconstruction specification](../AFS_RECONSTRUCTION_SPECIFICATION.md). Taiga is as old as Ichizu and not yet eighteen (TWILIGHT:s029:p0005; TWILIGHT:s033:p0640). The material includes violence against his father and an attempt by the two to die together, which Kaguya's keeper Eken stops; both survive (TWILIGHT:s031:p0071–0104). No prediction is made about the attempt.

## 1. Header

```yaml
subject: "Kodachi Taiga (小太刀大河), AFS-P-TAIGA"
discovery_subject_id: null
state: Taiga@TWILIGHT
continuity: "Light novels, Japanese text"
source_boundary: "Eighth book, AFS-JP-TWILIGHT-W01; he does not occur in the other seven"
temporal_boundary: "From the age of nine, as told, to the night of May 31, Reimei 21; one report from June"
basis_commit: "297107e9ed3bba46a18f6d80e9f15373285b0ca2"
model_version: "1.1"
model_class: MODEL_BOUNDED
inspection_lanes: ["Japanese text"]
excluded_evidence: "Hidden scene T10, opened only after the test; the afterword"
```

## 2. Access to the inner life

Two routes lead to Taiga's inner life. The first is his own account (`DS`, `NI`; TWILIGHT:s029:p0001–0095). It is addressed to a god, asks for an excuse and does not mention Nagumo. The second is the narration at the cliff, which gives his thoughts (TWILIGHT:s029:p0096–0272) and also judges him: he is not a bad person and would rather hurt nobody (TWILIGHT:s029:p0107). During the crime he is seen from outside or through Kaguya, who guesses at his moods.

## 3. Stable dispositions

- Taiga feels responsible for Ichizu, because she can lean on nobody at home (T1, T2, T4; TWILIGHT:s029:p0022–0029, p0067–0068).
- He attends to her before all others. In the hall he looks only at her and does not see his injured father (T9, T12, T13; TWILIGHT:s024:p0442).
- He resents his father's contempt for the Amane (T5, T12; TWILIGHT:s029:p0081; TWILIGHT:s024:p0455–0461).

The occasions keep the numbers of the test. Told by Taiga (`DS`), always with Ichizu: T1, T2 (at nine, at thirteen), T3 (after the Archer's marriage became known), T4 (the time that followed, with his declaration), T5 (after the council, early Reimei 21). Told in summary by the narration: T7 (Nagumo). Shown on May 31: T8 (park, with Kaguya), T9 (car and heliport, with Kaguya and Ichizu), T12 (hall, with both and the two fathers), T13 (cliff, with Ichizu). T1 to T5 are five times and one witness.

## 4. States and changes

- **Secret companion,** from childhood: Taiga meets Ichizu against his father's order, scolds and indulges her (TWILIGHT:s029:p0004–0029). He loves her and takes her for unattainable (TWILIGHT:s029:p0034).
- **Hopeful,** after the news of the Archer's marriage, whose date is not certain: he is glad, and underrates her distress (TWILIGHT:s029:p0031–0045). `CONTEXT`
- **Guarding her,** once he understands that she may take her own life: he stays near her, grants her wishes and declares his love (TWILIGHT:s029:p0066–0070). `KNOWLEDGE`, `RELATIONSHIP`
- **Accomplice,** after the council: he goes along with her wish to make others suffer, and later calls this his error (TWILIGHT:s029:p0086–0091). `RELATIONSHIP`
- **Carrying out the plan,** May 31: he lies, threatens and drags Kaguya along; his father is beaten and bound (TWILIGHT:s022:p0539–0541). `ROLE`
- **Wavering,** visible in the hall: he suspects that the plan cannot succeed with this man, and is shaken by the offer to go out together (TWILIGHT:s029:p0103–0108; TWILIGHT:s027:p0355–0368). `KNOWLEDGE`
- **In custody,** early June: he is held for the violence against his father (TWILIGHT:s033:p0638). Nothing is reported of what he says or thinks. `CONTEXT`

`REVEALED_NOT_NEW`: his love for Ichizu, when it is named in the hall (TWILIGHT:s027:p0171–0177, p0230–0232).

## 5. Values and appraisal

Taiga notices how Ichizu is treated, whether she is unhappy, and whether she is turning away from him. He wants her to live, to stay with him, and to be free of the contempt for her family. When these aims conflict, the fear of losing her affection wins over his own judgment (T5, T13). His reluctance to hurt people gives way when she needs something. As reasons for his love the narration names pity, her beauty and her willfulness toward him alone (TWILIGHT:s029:p0205–0207).

## 6. Decision rules

No rule is promoted. R2 to R4 and R8 rest on May 31 alone, on one plan and mostly on one listener. They claim nothing beyond that day.

### R1. When Ichizu threatens the bond, Taiga gives up his objection

- **When:** Taiga objects to something that Ichizu wants, or knows it to be wrong, and she threatens or offers to part. **Stakes:** that she will dislike or leave him. **State:** any attested.
- **Then:** he drops the objection and looks for a way to do as she wishes. At thirteen he names the risk of being seen; when she says that she will never play with him again, he answers: 「違う！隠れて会えばいいだけで」 (“That's not it! We just have to meet in secret”; TWILIGHT:s029:p0016–0018). At the cliff he refuses at first. When she reproaches him with being unable to die with her, he offers it himself, in tears and against his own wish, so that she will not dislike him (TWILIGHT:s029:p0144–0148, p0168, p0212–0217, p0223, p0241–0243). After the council she offers to part, and he clings to her and lets her wish for harm grow (TWILIGHT:s029:p0086–0091).
- **Unlikely:** that he holds to his objection and accepts her anger.
- **Inhibitor:** he does object first, with practical reasons.
- **Exception:** he does not let go of her person. At the last moment he still holds on to her (TWILIGHT:s029:p0269–0272).
- **Against:** for T5 no objection of his is shown at the time, only a question to her and his later judgment (TWILIGHT:s029:p0087–0091).
- **Another explanation:** pity, or shared anger at the elders. **Would count against it:** she threatens to leave, and he lets her go.
- **Status:** `CANDIDATE_POLICY`; T2 (Taiga), T13 (shown), weaker T5.

### R2. When somebody's words wound Ichizu, Taiga becomes sharp toward the speaker

- **When:** somebody's words wound Ichizu, by open abuse or to the point of tears. **Stakes:** her dignity.
- **Then:** he speaks up for her to the person whom he holds responsible. When she weeps after Kaguya's words, he asks in a menacing voice that Kaguya at least wipe her tears (TWILIGHT:s022:p0161–0176). To his father, who abuses her: 「こいつだって傷つくんだぞ！」 (“She gets hurt too!”; TWILIGHT:s024:p0451–0461).
- **Unlikely:** that he lets it pass or leaves the answer to her.
- **Exceptions:** he is rough with her himself and tells her to stop crying (TWILIGHT:s022:p0178–0180). To prevent the wedding he calls her mad and a descendant of robbers (R8).
- **Against:** the tested wording took every slight as a trigger, and it failed. Learned from the test: Kaguya denies that there is any relationship that could be betrayed, silence follows, and no word of Taiga's is reported (TWILIGHT:s022:p0229–0232). The narrow trigger comes from the audit and is untested.
- **Another explanation:** anger is also a means of pressure. **Would count against it:** she is abused in his presence, and he stays calm and polite.
- **Status:** `CANDIDATE_POLICY`; T9 for tears, T12 for abuse, once each.

### R3. When Kaguya will not come along, Taiga presses him, up to a threat

- **When:** during the plan, Kaguya refuses or postpones a step. **Stakes:** it has to be today (TWILIGHT:s014:p0721).
- **Then:** he insists, and threatens harm to Eken, whom he falsely claims to hold. In the park he asks, gives reasons, asks again and then threatens, with a blade in view (TWILIGHT:s014:p0716–0778). At the heliport he drags Kaguya along by the arm before he threatens (TWILIGHT:s022:p0191–0200). To the reproach that this is unfair he says: 「ずるくて結構」 (“Call it unfair, that is fine”; TWILIGHT:s022:p0202–0203).
- **Unlikely:** that he accepts another date, or strikes Kaguya.
- **Exception:** his father, who did not obey and was beaten (TWILIGHT:s022:p0539).
- **Against:** in the hall, warned of a storming, he does not press further and says that he would not mind it (TWILIGHT:s024:p0400–0406).
- **Another explanation:** the steps were planned beforehand. **Would count against it:** Kaguya refuses, and Taiga drops the step.
- **Status:** `CANDIDATE_POLICY`; T8, T9 (shown). The order of the steps differs.

### R4. When Kaguya stands firm, Taiga lowers his tone; in the hall he looks to Ichizu

- **When:** on May 31, Kaguya is not intimidated and answers as a responsible adult, with a duty toward others or a concrete offer. **Stakes** (inferred): a way out that does not cost him Ichizu.
- **Then:** (a) he becomes quieter and more polite. Rebuked in the park for his contempt of ordinary people, he moderates his manner and asks for consideration for Ichizu (TWILIGHT:s014:p0743–0748). In the hall Kaguya offers mediation, and he asks: 「……それ、本気ですか」 (“Do you mean that?”; TWILIGHT:s027:p0353–0362). (b) He then turns to Ichizu for the decision (TWILIGHT:s027:p0367–0369).
- **Unlikely:** that he accepts on his own.
- **Override:** R1. Ichizu shakes her head, and he is not shown to act against her.
- **Against:** in the park he first retorts sulkily (TWILIGHT:s014:p0741–0742) and later threatens. When the same calm man says that he will marry Ichizu, Taiga becomes louder (R8).
- **Another explanation:** a change of tactics. **Would count against it:** a serious offer that leaves Ichizu with him is answered with scorn.
- **Status:** (a) `CANDIDATE_POLICY`; T8, T12. (b) `OBSERVED`; T12. Learned from the test: his tone also changes when Kaguya explains himself and speaks of his own misfortune (TWILIGHT:s022:p0346–0369).

### R5. When Ichizu despairs, Taiga promises to put it right himself

- **When:** Ichizu says that she cannot bear her situation, and he has no remedy at hand. **Stakes:** losing her. **State:** any attested.
- **Then:** he promises a solution by his own hand. He will change everything once he succeeds his father (TWILIGHT:s029:p0051–0053); he will change the world for her or run away with her (TWILIGHT:s029:p0070); at the cliff he again proposes flight and says 「オレが何とかするよ」 (“I'll do something about it”; TWILIGHT:s029:p0160–0165).
- **Unlikely:** that he says that an adult has to be told. His account mentions none whom he told, though he feared for her life (TWILIGHT:s029:p0066–0067).
- **Against:** when she asks where they could go back to, he has no answer (TWILIGHT:s029:p0130–0132, p0156).
- **Another explanation:** the promise is comfort and no plan. **Would count against it:** she complains of her family, and he goes to a grown-up or tells her that it is beyond him.
- **Status:** `CANDIDATE_POLICY`; T3, T4 (Taiga), T13 (shown).

### R6. Taiga hides from his father what he does with Ichizu

- **When:** before May 31, he wants to be with Ichizu, whom his father has told him to avoid (TWILIGHT:s029:p0004). **Stakes:** discovery and prohibition.
- **Then:** he neither asks nor argues; he hides it. At thirteen he proposes to meet in secret (TWILIGHT:s029:p0016–0018), and later the two are a couple in secret (TWILIGHT:s029:p0073). Both fathers confirm the secrecy (TWILIGHT:s027:p0155; TWILIGHT:s024:p0142).
- **Unlikely:** an open word to his father.
- **Override:** the crime, when he attacks his father in deeds and words.
- **Against:** for the distant future he counts on lawful succession (TWILIGHT:s029:p0051–0053).
- **Another explanation:** a boy's ordinary caution. **Would count against it:** before the crime he asks his father for permission.
- **Status:** `CANDIDATE_POLICY`; T2, and the secret relationship before T5 (Taiga). Two single observations stand outside the rule: he binds Nagumo by loans (T7; TWILIGHT:s033:p0121), and he goes straight to Kaguya, because the clan passes nothing on (T8; TWILIGHT:s014:p0723–0735).

### R7. When Ichizu is in danger, Taiga puts himself next to her

- **When:** Ichizu is threatened or about to come to harm. **Stakes:** her life or her person. **State:** any attested.
- **Then:** he moves to her and stays. He holds her when Eken breaks in with a wolf made of illusion (TWILIGHT:s027:p0534), and runs after her and takes her in his arms (TWILIGHT:s029:p0097–0121). Earlier he kept close to her for fear for her life (TWILIGHT:s029:p0067).
- **Unlikely:** that he first secures himself.
- **Against:** when Kaguya becomes frightening, he steps back and bumps into her (TWILIGHT:s027:p0143–0144). After the wolf she gets away from him (TWILIGHT:s029:p0111).
- **Another explanation:** fear of losing her. **Would count against it:** she is in danger, and he withdraws.
- **Status:** `CANDIDATE_POLICY`; T12, T13 (shown), T4 (Taiga).

### R8. When someone is about to take Ichizu from him, Taiga uses any argument

- **When:** in the hall, Kaguya pretends to accept the marriage that the two demand. **Stakes:** losing her.
- **Then:** he places himself before her (TWILIGHT:s027:p0053–0059), shouts, threatens with a bat, calls her mad and a robber's descendant, and reminds Kaguya of the woman whom he loves (TWILIGHT:s027:p0061–0095). When every argument has been answered, he falls silent (TWILIGHT:s027:p0097–0100).
- **Unlikely:** that he shows satisfaction with the plan's success.
- **Another explanation:** he takes the consent for a trick, as he says (TWILIGHT:s027:p0066). **Would count against it:** another man asks seriously for her hand, and he gives way.
- **Status:** `OBSERVED`; T12.

## 7. Voice

Taiga calls himself オレ before every listener, also in his most formal sentences (TWILIGHT:s014:p0675, p0681).

- **Kaguya, while in control:** 輝矢様, 射手様; です and ます, formal set phrases, with slips such as マジですか ("seriously?"; TWILIGHT:s014:p0666–0687).
- **Kaguya, when angry:** あんた, shouted and plain: 「急に何なんだよあんた！」 (“What is it with you all of a sudden!”; TWILIGHT:s027:p0061); later です again (TWILIGHT:s027:p0357).
- **Ichizu, before others:** お前, 一鶴, plain. In the car he gives blunt commands: 「さっさと泣き止んで立ち直れ」 (“Stop crying and pull yourself together”; TWILIGHT:s022:p0178). Learned from the test: on the next occasion he hands her a tissue and speaks for her without a rough word (TWILIGHT:s022:p0307–0308).
- **Ichizu, alone:** the same address; scolding, promises, and a gentle voice that he uses only then: 「危ないから、帰ろう……な？」 (“It's dangerous, let's go home, all right?”; TWILIGHT:s029:p0128–0129).
- **His father, May 31:** 親父, あんた; commands and accusation (TWILIGHT:s024:p0452–0461).

To third persons he mostly says 一鶴 without a suffix (TWILIGHT:s014:p0748; TWILIGHT:s022:p0175; TWILIGHT:s027:p0080), also オレの幼馴染 (“my childhood friend”; TWILIGHT:s014:p0750), あいつ and こいつ (TWILIGHT:s014:p0716; TWILIGHT:s024:p0455).

What would sound wrong: 僕 or わたし; polite forms or 一鶴さん toward Ichizu; a declaration of love before others, since those attested are made to her alone (TWILIGHT:s029:p0069–0070, p0148).

## 8. Conduct toward particular persons

- **Ichizu:** R1, R5, R7. He is not shown telling her that he regrets having encouraged her.
- **Kodachi Keito, his father:** secrecy for years, then blows and accusation. Asked whether he wants his father's death, he does not answer (TWILIGHT:s027:p0363–0364).
- **Kaguya:** a means to an end, then a man whose kindness hurts him, because it does not fit the plan (TWILIGHT:s029:p0103–0106).
- **Amane Teruyuki, her father:** intimidated by Taiga (TWILIGHT:s022:p0528), and blamed in his account for noticing nothing.
- **Nagumo:** bound by money. A lie was told to him, by report; the sentence does not say by whom (TWILIGHT:s033:p0129).

## 9. Ordinary life, conflict, ethics, play and closeness

**Ordinary life.** At nine he grumbles about her shoelaces and at thirteen about a bicycle trip; whether he then does as asked is not told (TWILIGHT:s029:p0007–0020). He boxes (TWILIGHT:s022:p0534).

**Conflict:** R2, R3 and R8; with his father R6.

**Ethics.** Taiga condemns his father for deciding who may be mistreated (TWILIGHT:s024:p0461). He is not shown weighing the harm to Eken or Nagumo, but blames himself for giving way to Ichizu (TWILIGHT:s029:p0089).

**Play.** In the middle of the siege he offers Kaguya sushi (TWILIGHT:s024:p0377). Whether it is a joke is not said.

**Closeness.** Taiga and Ichizu, both under eighteen, love each other in secret. The bond gives her the only support that she is shown to have. It also harms both, because he let his fear of losing her decide. The adults who forbade the acquaintance or noticed nothing share the responsibility.

## 10. Counterexamples, rivals and abstention

The strongest rival is that Taiga mainly carries out her orders and a prepared plan. This would weaken R3 and R4, but not R1, R5 and R7. A second rival is that he shared the wish for revenge more than he admits, since he had prepared the use of Nagumo long before (TWILIGHT:s033:p0121).

The model declines to answer:

- whether he would endanger his own life again, or what would keep him from it;
- whether he regrets the blows, or what he feels for his father;
- whether he would ever act against Ichizu's wish in order to save her;
- what he wishes after May 31, and whether he stays with her;
- what he told Nagumo or thinks of him;
- whether he would have used the blade or the bat against Kaguya.

## 11. Limits

- **Shown:** he does not refuse Ichizu for long when the bond is at stake (R1), and in the hall does not decide without looking to her (R4).
- **Gap:** daily life, school, mother, friends; conduct without Ichizu, since even the scene in the park serves her; work as heir; custody and everything after it.

## 12. Register of tests and crosswalk

**Hidden scene:** T10 (airplane). R2 was `CONTRADICTED` in its tested, wider wording. R4 was `PARTLY_SUPPORTED`: the change of tone comes, but through Kaguya's openness and not his firmness. For the other rules it gave `NO_DIAGNOSTIC_OPPORTUNITY`.

**Predictions for new situations.** All are untested, and the test does not support them. The opposite conduct would count against each.

- **P1** (R1, R6; D1; `MODERATE`). Before the crime Ichizu wants him to miss a duty at the shrine, and says that otherwise it is over. He objects briefly, then consents and proposes how to hide it.
- **P2** (R2; D1; `LOW`). On May 31 a stranger abuses Ichizu to her face. His speech turns rough, and he confronts the stranger.
- **P3** (R3; D1; `MODERATE`). Kaguya believes that Eken is held, and refuses the next step. Taiga gives a reason or pulls him by the arm, reminds him of Eken, and does not strike.
- **P4** (R5; D1; `MODERATE`). Before the crime Ichizu says that her grandmother has scolded her again. He promises to settle it later, and does not go to the grandmother.
- **P5** (`OPEN`). His father asks him to talk. The model abstains.

Nothing is offered for another setting (D3).

**Crosswalk.** `PSYCHOLOGICAL_MODEL`: sections 5, 6. `LONGITUDINAL_STATE`: 4. `VOICE_REGISTER`: 7. `MUNDANE_BEHAVIOR`: 9, thin. `RELATIONSHIP_CONDITIONING`: 8. `INTERIORITY`: 2. `CONFLICT_BEHAVIOR`: R2, R3, R6, R8. `ETHICAL_DELIBERATION`: 9. `HUMOR_PLAY`: 9, hardly attested. `SOURCE_COMPLETENESS`: first paragraph. `NEGATIVE_EVIDENCE`: 11. `TEMPORAL_SPECIFICITY`: 4 and each trigger.
