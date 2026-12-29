---
title: "Style of Hiroshi Nohara's Lunch — claims and revisions, V06 to V10"
series: hiroshi-noharas-lunch
artifact_id: HNL_CLAIM_REVISION_LEDGER_V06_V10
artifact_type: claim_revision_ledger
generation: HNL-G1
version: "1.6"
status: canonical
authority_scope: "Claims, revisions, questions and forecasts for V06 to V10, with the schemas and the state in force at the end of V05; closed to later volumes"
source_boundary: "HNL-JP-V06-W01 through HNL-JP-V10-W01; admission state is owned by the entrypoint"
canonical_home: series/hiroshi-noharas-lunch/HNL_CLAIM_REVISION_LEDGER_V06_V10.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions, V06 to V10

The wording in force from V11 and all later rows are in [the ledger for V11 to V15](HNL_CLAIM_REVISION_LEDGER_V11_V15.md). After the records of the [semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md) this file changes no further; a correction to one of its rows is entered there under the row's ID.

Rows for V01 to V05 are in [the earlier ledger](HNL_CLAIM_REVISION_LEDGER.md). This file begins with the schemas and the state in force after the [semantic checkpoint after V05](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md). The tables headed "at the end of V05" are not edited after opening; a change stands in the block of its volume. A correction to an earlier row is entered here under that row's ID. Chapter numbers run through (1–9 V01, 10–18 V02, 19–27 V03, 28–36 V04, 37–45 V05), so that a cumulative table can be cut at the end of any volume.

| Control | Current value |
|---|---|
| Claims | 25, five of them tested in every volume from V11 |
| Questions | 18, three open and three parked from V11 |
| Forecasts | 43, closed |
| Volumes entered | 5 of 5 (V06 to V10); reviewed by the semantic checkpoint after V10; closed |
| Intertext claims accepted | 0 |
| Parent-work, adaptation or outside restaurant claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/chapter/horizon | evidence_label/confidence | warrant_summary | supporting_locators/ledger_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use HNL-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, REGISTER, FORM, FOOD, VENUE, PRINCIPLE, CONTEXT, ETHICS, INTERTEXT. Status applies to the claim's stated horizon and to nothing later: SUPPORTED, when the claim has survived independent review and explains more than its strongest rival; PROVISIONAL, when a live rival explains comparable evidence; OPEN, when the evidence does not decide; CONTRADICTED. CONTESTABLE is retired because it was never distinguished from PROVISIONAL. Confidence is stated separately.

A row is for a proposition that a later volume can test or that later synthesis must cite. An interpretation confined to one chapter stays in the reading. A falsifier names evidence still to come. Identifiers keep their printed form: claims, revisions, questions, predictions and people have no hyphen before the number, and all other records have one. Numbers local to a checkpoint carry the volume when cited here, as in `V01/C-01`.

An INTERTEXT claim states what a supplied page itself marks as a reference to another work (a printed title, a credit, a visible quotation) and what it does within this work, with its locator. A person who acts in a chapter is a person of this work and needs no INTERTEXT claim; deciding otherwise would require knowledge of the parent work. The parent work itself is not evidence: no INTERTEXT claim asserts consistency or divergence with the parent work, and no parent-work fact enters any other claim, unless a parent-work witness lane is admitted under an owner-defined comparison scope.

A FOOD or VENUE claim rests on page evidence alone. It cannot assert how a real dish tastes, whether a real establishment exists or matches the page, or what anything costs outside the depicted situation.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. An evidence obligation that passes from one volume to a later one is entered here, so that it does not remain only in a frozen checkpoint.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. VOID_BEFORE_EXPOSURE is not an adjudication: it marks a forecast withdrawn, with its reason and its text kept, before any story page of the volume it concerns was opened, and it counts neither as success nor as failure. The reviewer adjudicates; where the principal has done so, the record says so. No forecast is frozen as a routine. One is written only when two live explanations of the same evidence predict different things about an event that the coming volume is likely to contain. It names the volume at whose end it lapses and is frozen before any page that could decide it is opened. A volume without a new forecast says so in its exit freeze, with the reason. A forecast made by an analyst who already knows the outcome from the parent work, an adaptation or an outside summary is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

## Claims in force at the end of V05

Carried forward from the [semantic checkpoint after V05](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md#3-claims); no row of this section is a new claim. Earlier wordings and the revisions HNL-R0025 to HNL-R0032 are in the [earlier ledger](HNL_CLAIM_REVISION_LEDGER.md#semantic-checkpoint-records-after-v05).

### Claims tested in every volume

Six claims receive a test row in each volume from V06. The wording is in force for V01 to V05 as printed here.

| Claim | Wording in force | Domain; status; confidence | Rule and warrant | Counterevidence | Strongest alternative | Falsifier |
|---|---|---|---|---|---|---|
| HNL-C0003, with the description of HNL-C0018 | Hiroshi's monologue is dependable about hunger, pain and delight and undependable about other people: their motives, their state, whom they are looking at. About food not yet tasted he is wrong about as often as right. In four chapters he speaks or acts on such a guess about someone present (21, 28, 35, 36; less clearly 2 and 31), and in none of them does he tell the person what he had got wrong | CHARACTER; SUPPORTED; HIGH for other people, LOW for untasted food, MODERATE as a trait | Only firm assertions count; fears, wishes and doubts do not. Others: wrong in 2, 7, 13, 21, 23, 27, 28, 31, 35, 36 and for one panel in 1; right in 4, 13, 17, 21, 27. Food or his own capacity: wrong in 11, 12, 16, 20, 29, 39, 41, 43; right in 14, 23, 24, 30, 35, 42, 44 | 17 and 27, where he reads a stranger correctly, in 27 after correcting himself. In 41 he tells Kawaguchi that he had refused a proposal without reading it (V05 i0088 P4); the mistake concerns the paper and not the person | Pages test a guess mainly in order to refute it, and other people misread as well (Haruka, the department head) | A later volume with at least four firm assertions about others that the pages test, half or more of them right; for the last sentence, a page on which he tells the person that he had misjudged them. A volume without a case decides nothing |
| HNL-C0004 | He voices a general norm only downwards, to juniors at work: in eight of the ten chapters with a junior in extended company (7, 20, 32, 33, 36, 37, 41, 45; not in 13 and 21). To superiors, clients, staff, strangers and his family he states none in forty-five chapters. The boy at home hears blunt replies and reproofs. With staff he is brief and polite | REGISTER; SUPPORTED; OBSERVATION HIGH, INFERENCE MODERATE as a rule | A norm is a general statement of what one should do, spoken to somebody. V01 i0110 P5–P6; V03 i0023 P7–i0024 P1; V04 i0103 P5, i0151 P5; V05 i0007 P1–P3, i0074 P4, i0088 P5 | 13, where he decides against a lecture for fear of seeming small (V02 i0058 P3–P4); the message for the soba owner in 35 is a request, given to Haruka to pass on (V04 i0133 P1) | Ordinary manners between ranks | A general norm spoken to staff, family, a client or a superior |
| HNL-C0005 | The marriage shows attachment on both sides. Hiroshi's affection reaches Misae without what woke it: in writing in 6, by an early return in 18, aloud in 45. When she asks what has moved or delayed him, no answer that she could use is shown (3, 6, 18, 29, 40, 45) | RELATIONSHIP; SUPPORTED; HIGH for attachment, MODERATE for the rest | V01 i0020 P5–P8, i0100 P3–P7; V02 i0154 P2–P6; V04 i0036 P6; V05 i0070 P5, i0154 P5–P6. The older clauses, that she usually announces dinner and that his spoken answers are weaker than his feelings, are given up: the first describes V01, the second fails in 45 | Her displeasure in 3, her impatience in 29, his forgetting her in 40. The questions of 6 and 45 are half play | Messages and dinners are closing devices | Indifference or habitual fear shown in ordinary time together; for the last sentence, a page on which she asks and receives a reason that she can use |
| HNL-C0010, with the description of HNL-C0019 | How other people see him enters Hiroshi's thoughts in fifteen of forty-five chapters, nine times as a threat (1, 3, 7, 8, 13, 19, 23, 25, 44) and six times as a hope (2, 6, 21, 35, 36, 43). It is no constant of a volume: V02 has one case. Where a thought asks recognition of a particular person, that person has not given it by the end of the chapter (2, 21, 35, 36). Recognition that he did not look for comes in 26, 33, 35, 36 and 43, not always to his knowledge | CHARACTER; PROVISIONAL; OBSERVATION MODERATE, LOW as a trait | A printed thought about how he appears or will appear to someone. By volume 6, 1, 4, 2 and 2 | 4 is a near case: glad to report a success, he is scolded (V01 i0068 P3–P5). 10 is doubtful. In most chapters nobody could give the recognition | Comic self-consciousness | A chapter in which the person in mind gives him the recognition that a printed thought asked for. In memory only, the waitress of V01 i0097 P5 did |
| HNL-C0015, with HNL-C0016 and HNL-C0020 | When Hiroshi says something to another person that a printed thought or panel has prepared, he usually gives the upshot, a pleasure, a wish, a decision, praise or an excuse, and seldom the whole of what led him to it. Of twenty-seven such chapters (twenty-three without four weak ones) he gives the whole ground in two or three, part of it in five to eleven and none in fourteen to nineteen. In twelve, at most sixteen, the other person's reply, question or thought shows that something is missing | CHARACTER; PROVISIONAL; MODERATE as a description, LOW as a disposition | See [section 3.3 of the checkpoint](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md#33-how-hnl-c0015-was-recounted) for the rule and every chapter | 32, where a direct question receives the whole answer; 22; 43 | The format, which prints his thoughts and hardly anyone else's; the closing joke, which needs somebody who knows less; ordinary reserve. The first is level with the claim as a disposition | A later volume with at least four admitted chapters in which the ground is given in full in half or more of them; or two successive volumes in which no answer shows that anything is missing |
| HNL-C0017 | While a lunch absorbs Hiroshi, someone elsewhere who counts on him can go out of his mind (4, 19, 26; less clearly 40 and 41). Once a call, a message or a thought of his own recalls that person, he acts at once in 4, 19, 26 and 41; 40 ends before any answer. In 15, 24 and 33, and less clearly in 27, he keeps the person or duty in mind while he eats | CHARACTER; PROVISIONAL; LOW to MODERATE | Someone who is not at the meal waits for him, his work or his answer. The older half, that guilt and debt go only to people in front of him, is given up: they are printed towards someone present in 23, 27 and 36 and towards someone absent in 1, 「みさえ…オレの方こそ…」 ("Misae… I'm the one who…", V01 i0020 P7), and very probably in 41 (V05 i0088 P2) | 24, where he gives up beer for a later meeting | The telephone at the end is a stock closing device | In a later volume with at least three such chapters, he keeps the person in mind in most of them; or, once reminded, he puts the matter off in order to go on enjoying his lunch |

### Claims closed to routine testing

A later volume enters a row for one of these claims only when the event of the last column occurs. "Unchanged" means that the wording in force is that of the earlier ledger.

| Claim | Standing | Status and confidence | Why closed | What reopens it |
|---|---|---|---|---|
| HNL-C0001 | Reworded: "Through V05, Hiroshi gives reasons for his lunches, but no rule of conduct that he has stated at one lunch is mentioned at a later one as a rule that he already holds. Two things come near. His claim to be a professional at lunch, who can tell at once whether a shop is right, returns by name in chapter 15 (V01 i0006 P1; V02 i0091 P1); it claims a skill and binds him to nothing. And when a portion is larger than he can comfortably eat, he vows again, as if for the first time and in nearly the same words, to leave nothing (V01 i0019 P3; V04 i0035 P5; a like vow V02 i0044 P4). Otherwise what returns are tastes, habits, a budget, the wish for a hearty meal after a missed breakfast, places and people" | SUPPORTED; HIGH as an observation, MODERATE that no standing rules guide him | The half about grounds that belong to the day cannot be decided: with nearness and mood it holds in 29 to 35 of 45 chapters, without them in 22 or 23. The negative half needs only a watch | A general rule mentioned as already his which settles a choice or is weighed in one |
| HNL-C0002 | V01 description of eleven matters, nine kept and two broken; unchanged | PROVISIONAL | It concerns V01 alone | A page that reverses one of its gradings |
| HNL-C0006 | Haruka's first meeting; unchanged. Her later meetings belong to her person record | SUPPORTED, HIGH | One chapter; the pair continues under HNL-Q0016 | He learns her side, or she names a true cause of his conduct |
| HNL-C0007 | The junior of 9 is Kawaguchi; confirmed on the pages, also for 17, 21, 31, 36 and 44 | SUPPORTED, HIGH | An identity fact, now in the person ledger | A page that names one of these men otherwise |
| HNL-C0008 | Repeated service and silence join the dry curry to a loss in 6; unchanged | PROVISIONAL | One chapter; the shop returns in 18 without the features | A routine service elsewhere with the same set of features |
| HNL-C0009 | V01 description: the last pages of 1 to 4 spoil his lunch, those of 5 to 9 do not; unchanged. The counts for all volumes stand in the pattern table of [section 7 of the checkpoint](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md#7-meals-page-form-and-expression) | SUPPORTED as a description | The split has no sequel; what continues is a count of page form and no proposition about a person | A corrected reading of one of the nine last pages |
| HNL-C0011 | In 8 he lacks a place more than company; unchanged | SUPPORTED, HIGH | One chapter | The noodles or that lunch are recalled with another reason |
| HNL-C0012 | Blacked-out eyes serve grave and trivial events alike and so show disproportion; unchanged. The count stands in the pattern table | SUPPORTED as a description | Every volume confirms it, and its falsifier, a device kept for one degree of event, cannot be met after V01 | Two successive volumes that keep the device for grave events, or a use that is not dismay |
| HNL-C0013 | Reworded: "Through V05, a lunch of Hiroshi's mostly passes the test that he has named for it before ordering. Of thirty-nine chapters with such a test, four miss it clearly (2, 19, 36, 38) and six more arguably (3, 11, 12, 21, 29, 31), so that the misses lie between four and ten. That this comes from a sound reading of appetite, money, crowd, clock or place is not claimed: good lunches also follow from accidents, false beliefs and orders that he did not hear" | SUPPORTED as a description, MODERATE | The outcome is counted by the comparison row. The cause is contradicted too often to be claimed (1, 10, 11, 16, 20, 25, 26, 40, 41) | Over two successive volumes, clear misses in a third or more of the chapters with a named test |
| HNL-C0014 | The coffee shop of 18 is that of 6; unchanged | SUPPORTED, HIGH | An identity fact, now a venue record | Another name, place or owner |
| HNL-C0016 | Credit not told in V03; description stands, further test under HNL-C0015 | PROVISIONAL as a description | It is the V03 part of one observation. Over five volumes credit is mixed: told in 5, 22, 32, 35 in memory, 36, 43 and 45 | A page on which he tells one of the five people of V03 what he credits them with |
| HNL-C0018 | Parts written for others in V04; description stands, further test under HNL-C0003. HNL-R0023 stays on record: by the falsifier it had set itself, the separate trait failed in V05. That falsifier was unfit, since an empty volume decides nothing, and the trait is not claimed again as a separate one | PROVISIONAL as a description | It is HNL-C0003 with an act added, and it began before V04 (21, probably 2) | A page on which he tells one of the four people of V04 what he had got wrong |
| HNL-C0019 | Recognition from another side in 35 and 36; description stands, further test under HNL-C0010 | PROVISIONAL as a description | It is HNL-C0010 with the outcome added | The owner, Wakai or the section gives him the recognition named |
| HNL-C0020 | Words prompted by a lunch in V05; description stands, further test under HNL-C0015 | PROVISIONAL as a description | It is the V05 part of one observation. By its own rule V01 to V04 already have firm cases (5, 6, 15, 20, 35), partial ones (17, 33, 36) and a doubtful one (13), so that it was never peculiar to V05. The "receiver" of HNL-Q0008 is no rival, because it concerns what he takes in and not what he gives out | A later page showing that Kawaguchi or Misae already knew the untold thing |

### Rule and chapters for HNL-C0015

**Rule of admission.** A chapter is admitted if Hiroshi says, writes or answers something to another person, formulas, orders and plain information apart, and an earlier thought or panel of the chapter has shown the reader what led him to it. FULL means that this ground is given to that person before the chapter ends, PART that some of it is given, NONE that nothing of it is. The next reply, question or printed thought of the other person is recorded beside it: it asks for the ground, supplies another one, misreads the words, or shows no sign of a lack.

FULL: 22, 32 and, generously, 43. PART: firmly 5, 7, 29, 33, 41, and on the coding used here also 15, 35, 37, 42, 45. NONE: 3, 6, 9, 13, 14, 17, 18, 19, 20, 21, 28, 31, 36, 44. Not admitted are 1, 2, 4, 8, 10, 11, 12, 16, 23 to 27, 30, 34 and 38 to 40, mostly because he speaks to nobody beyond ordering. Chapter 4 is the closest of them; he is scolded before he can report his success, and nothing that he then says lacks its ground.

Two kinds should be kept apart by later coders. Sometimes he holds something back knowingly (14, 17, 19, 28, 31, 33, 36, 44); sometimes he does not notice that the other person lacks something (15, 29, 37, 42). Questions about himself are a separate small count: in the eight cases in which the page shows an answer, it is complete once (32), true but incomplete three times (19, 29, 33) and evasive four times (3, 18, 31, 41).

The evidence for every admitted chapter is in [section 3.3 of the checkpoint](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md#33-how-hnl-c0015-was-recounted).

## Questions in force at the end of V05

Carried forward from the [semantic checkpoint after V05](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md#34-questions-and-the-open-forecast). Issue and deciding evidence are those of the earlier ledger, where competing answers and the dispositions of each volume also stand.

### Open questions

| Question | Issue | What would decide it | Disposition |
|---|---|---|---|
| HNL-Q0009 | Can he say at his own table what he says so readily alone? (earlier wording; the one in force is in the last column) | a meal with his family in which he wants something (for the earlier wording). The V06 entering state adds: an answer when he is asked, with rank and advantage noted; what the other person then says or thinks | OPEN as the main question, reworded: "When Hiroshi speaks to someone about what moves him, or is asked, which ground does he give, and what does the other person make of it?" |
| HNL-Q0004 | How much of the working day is shown around the meal? | pages before and after meals | OPEN, unchanged |
| HNL-Q0006 | Does any stated standard return by name in a later lunch? | a citation of an earlier rule, or an occasion that calls for one and lacks it | OPEN, watched only: a title returned in 15 and a vow was restated in 29; no rule has been mentioned as already held |
| HNL-Q0008 | How far is his appetite supplied by other people? | the first cause of each wish | OPEN, no longer as a rival of HNL-C0020. Another person first causes the wish in 7, 9, 30, 41 and 44 and settles the dish in 5, 9, 16, 30, 36 and 43 |
| HNL-Q0010 | Does he ever credit those who cook and serve? | praise or thanks beyond formula, with an addressee | OPEN. Heard by the person at lunch in 5, 22, 42 (read) and 43, at dinner in 45; in thought only in 2, 6, 14, 18, 20, 27, 29 and 35 |
| HNL-Q0011 | Who speaks the closing captions (V01 i0036 P4, i0068 P7, i0132 P4)? | a first-person form, or a caption that continues his thought, gives them to him; knowledge that he lacks gives them to a narrator | OPEN, entered only when a page bears on it |
| HNL-Q0013 | Are his standards framed by gender? | statements that tie a dish or conduct to men or women, with their occasion | OPEN, entered only when a page bears on it |
| HNL-Q0014 | Is eating alone a lack or a choice for him? | his own words about a present lunch alone, or conduct when company is offered | OPEN, unchanged |
| HNL-Q0015 | Do promises and unfinished matters return? | the soba shop (V02 i0036 P2), the work decision (V02 i0036 P3), the seafood bowl (V02 i0070 P6), Haruka's shop (V02 i0104 P5), the family weekend (V02 i0122 P4), the slip (V02 i0123 P2), the dropped evening (V02 i0154 P2) | OPEN, unchanged |
| HNL-Q0016 | When a person or a place returns, what has changed on each side? | what each knows, wants or does on the second occasion, set beside the first | OPEN, unchanged |
| HNL-Q0017 | Does Hiroshi take in what other people tell him? | someone tells him something at or before a lunch, and he later acts on it, forgets it or is surprised by it | OPEN, unchanged |
| HNL-Q0018 | What makes Hiroshi say what his family is worth: something outside it, or the family itself? | a page on which something the family says or does itself leads him to say it, or a further chapter in which only an outsider does | OPEN, unchanged |

### Closed questions

| Question | Disposition from the semantic checkpoint |
|---|---|
| HNL-Q0001, one lunch and a reset | CLOSED as answered: one lunch occasion to a chapter in all forty-five, with a few recalls. Reopened by a chapter without a lunch or a story over two chapters |
| HNL-Q0002, an explicit code | CLOSED as answered: many standards, no code cited. Reopened with HNL-C0001 |
| HNL-Q0003, reliability of the monologue | CLOSED as answered: reliable by subject. The count continues under HNL-C0003 |
| HNL-Q0005, independent recurrence of named people | CLOSED as answered: Kawaguchi, Haruka, Misae and Shinnosuke recur with conduct of their own |
| HNL-Q0007, order of criterion and disturbance | CLOSED as undiagnostic: both orders occur throughout, and the order separates nothing. Reopened only by a claim that depends on it |
| HNL-Q0012, one manner or one competence | CLOSED: it rested on the pair HNL-C0001 and HNL-C0013, which are no rivals |

## Live forecast

Closed with V06; the result stands in the [V06 block](#v06-predictions), and the text below is unchanged. HNL-PD0043 is carried forward in the wording frozen after chapter 42 of V05 ([V06 entering state](checkpoints/HNL_V06_ENTERING_STATE.md#frozen-forecasts)). In that wording F43 is this forecast and Q16 is HNL-Q0016.

**HNL-PD0043, F43**

> (Q16 of the principal's state file; occasion: Haruka (遥) ends ch. 42 convinced that the customer who always turns up where she works knows her name, has long been watching her and has written her a letter, V05 i0104 P2, P5, while Hiroshi means to come again, V05 i0104 P6; earlier in the same chapter nothing on the page had recalled that she was moved at the end of ch. 35, V04 i0138 P5): in the next numbered chapter, in V05 or a later volume, in which Haruka sees Hiroshi, a printed thought or spoken line of hers will refer to something particular to ch. 42, that is, to the questionnaire or "letter", to his knowing her name, to his having watched her, to his filming, or to the blown kiss. Failure: that chapter ends without any such line of hers. A general line that he always turns up where she works, or a new suspicion drawn from the new scene alone, does not count as success. No occasion: Haruka sees Hiroshi in no numbered chapter after ch. 42 that this run reads. Confidence LOW. A success would weigh for the view that on her side experiences with him accumulate; a failure would weigh for the view that her judgement of him starts afresh each time, as his ignorance of her does. Frozen 2026-12-28 after ch. 42. Still unseen: V05 i0107–i0162 and every later volume.

Note of the reviewer of V05, without change of wording: a line about "his filming" or "the blown kiss" must refer to chapter 42 and not to a new incident of the same kind.

The block of each volume, headed `## VNN records`, is inserted here when the volume is entered, with its witness stated once.

## V06 records

Witness for bare locators in this section: HNL-JP-V06-W01. Locators of other volumes are written out. Dispositions are in the [V06 checkpoint](checkpoints/HNL_V06_CHECKPOINT.md), arguments in the [V06 deep reading](readings/HNL_V06_DEEP_READING.md).

### V06 new claim

The draft made the reason printed in 48 the reason of the volume. It was narrowed after the review (`V06/C-01` to `V06/C-07`): two silences with other grounds were added, the cases were counted by a stated rule, and the test of the reason was separated from the test of the conduct. The closure review replaced "nor lets it be seen", which the drawing contradicts, and completed the rules of counting (`V06/R8-01`, `V06/R8-02`, `V06/R8-04`, `V06/R8-05`, `V06/R8-07`, `V06/R8-19`).

| Claim | Proposition | Domain | Unit; horizon | Label; confidence | Warrant and locators | Counterevidence | Strongest alternative | Falsifier | Reading | Status; latest revision |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-C0021 | Where Hiroshi's displeasure or judgement could be felt as criticism by somebody present, he does not voice it, and nobody is shown noticing it; V06 has four such cases (47, 48, 49, 53). In two of them he gives, for the first time in the volumes read, a reason that names the other people: a preference is nothing to force on others (47), and a coat or a mask would look like a reproach (48). He keeps to this at a cost, while in the same volume a plan and a budget for his own lunch give way easily (i0098 P2, i0115 P2) | CHARACTER | V06; volume end | INFERENCE; MODERATE for 47 and 48, LOW for the volume and as a trait | A case is a wish, preference or demand that Hiroshi words on the page and that somebody present could grant or take amiss, ordinary orders of food apart; a dish or extra that he wants counts if the page shows him holding the wish back in front of the person who serves it: nine in seven chapters. Kept back: the grilling (i0026 P3, i0030 P5), coat and mask as one case joined by それも ("that too", i0044 P6, i0045 P3), leaving the pub (i0059 P5–P6), Masa's going home (i0127 P3, i0128 P5). Harmless and voiced: leaflet (i0019 P3), tongs, borderline (i0032 P4), recommendation (i0073 P3), staying (i0070 P5). Harmless and not voiced: the extra (i0115 P5). Doubtful: tissue (i0061 P1–P4), wait (i0044 P1–P3), the meal put off (i0126 P4), the good wish (i0138 P3). His dismay is drawn openly (i0028 P6), so that only another person's reaction counts as noticing | He has criticised a junior's work to his face (V05 i0074 P3–P4). In 49 he presses his own choice on Kawaguchi (i0070 P5–P6). In 51 a coughing man whom he delays gets no thought (i0096 P2–P4). In 52 a harmless wish stays unspoken. Of the three kept-back cases with a printed ground 47 and 48 name the other person, 47 beside his own pettiness, and 49 gives awkwardness, as the meal of 53 would if it counted. How often he gives such a reason is not claimed | Ordinary good manners, which explain all four silences; then shame (i0027 P5); that whatever leads to the wanted meal prevails, resisted by the coat and by i0032 P6–P7; the comic form | Conduct: a later volume with at least two such cases in which he voices the displeasure, or somebody present is shown noticing it, in half or more; reproof of a junior's work counts as voiced. Reason: claimed is that a reason naming the other person stands beside the older grounds, not that it is the usual one. This part fails, and the reason stays a fact of V06 alone, if, counted from V07, the first kept-back cases that have a printed ground, at least two and taken to the end of the volume in which the second falls, contain none that names the other person. The thought names that person if it gives his or her freedom, feelings or intentions as the ground, even beside another ground, as in 47, or says whom the act would hit, as in 48; that others are present is not enough. A harmless wish such as that of 52 is no kept-back case here. Rule of the cases: a volume with at least three harmless wishes of which he keeps back half or more | [section 4](readings/HNL_V06_DEEP_READING.md#4-thesis-a-silence-with-a-reason) | PROVISIONAL |

### V06 tests of the six standing claims

| Claim | For, in V06 | Best counterexample in V06 | Decision |
|---|---|---|---|
| HNL-C0003, dependable about the body, undependable about other people | two hedged surmises prove wrong (the song, i0130 P1 against i0135 P3–P5; the plan for the leek, i0030 P5 against i0031 P1–P2); a third, the dream as an excuse, is not refuted (i0127 P3); none is counted | right that the old man in front never raises his eyes (i0062 P8). On untasted food and his own powers one right (i0043 P5) and one wrong (i0093 P1, i0097 P5) | PRESERVE. One firm assertion about others is tested, so that the condition of failure has no occasion. Untested: i0022 P5, i0027 P4, i0063 P1, i0064 P2. Running lists: others, right also in 49; food or his own capacity, right also in 48, wrong also in 51 |
| HNL-C0004, general norms only to juniors | no norm to superior, client, staff or stranger; the admonition to Masa stays a thought (i0127 P3) | 47, the third chapter with a junior in extended company and no norm, after 13 and 21; the scene at the pub door is too short to count | PRESERVE; eight of eleven (HNL-R0033) |
| HNL-C0005, attachment on both sides of the marriage | none; Misae does not appear | none | No case |
| HNL-C0010, how others see him | 48, a threat (i0044 P6, i0045 P3) | the colleague credits him with the strength that he had shown off (i0054 P4); his thought confesses an old vanity and asks for nothing now (i0054 P3) | PRESERVE; sixteen of fifty-four (HNL-R0034). The looks in 46 (i0020 P6) prompt no thought, and the greeting of 54 (i0153 P5) is the shop's formula, graded by visits for every guest; neither is counted |
| HNL-C0015, the upshot and seldom the whole ground | 47, 48 and 49 NONE (i0036 P3, i0054 P4, i0070 P5–P6); 46 PART, weak (i0019 P5). Another person's lack: plain in 49 (i0070 P6), doubtful in 47 and 48 | none given in full; 50 is not admitted, since nothing was shown before he spoke (i0073 P3) | PRESERVE; thirty-one chapters (HNL-R0035). In 48 his words are contrary to his thought, not merely incomplete |
| HNL-C0017, someone elsewhere who counts on him | none; nobody absent is shown waiting for him, his work or his answer | none | No case |

Chapters added to the rule for HNL-C0015: PART 46, weak; NONE 47, 48 and 49; not admitted 50 to 54. In 50 the reason for his question is given before anything has been shown (i0073 P3), and the remark that his mouth waters repeats to the adviser what the adviser has just described (i0075 P6); if it were admitted, one of five chapters would be FULL, which meets no condition of failure either. Of nine answers to questions about himself, five are now evasive (3, 18, 31, 41, 47). He keeps the ground back knowingly in 47 (INFERENCE, MODERATE, since surprise would look alike), in 48 and in 49.

No reopening event of a closed claim occurs. Chapter 54 tells a lunch of Haruka's and not of Hiroshi's; it has a lunch, so that HNL-Q0001 stays closed as well.

### V06 revisions

Totals and horizon change, the claims do not.

| Revision | Claim | Date | Predecessor | Old formulation | Transition | New formulation | Horizon | Reason | Affected | Live alternative |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-R0033 | HNL-C0004 | 2026-12-28 | HNL-R0031 | the row of HNL-C0004 [above](#claims-tested-in-every-volume) | PRESERVE; totals and horizon | He voices a general norm only downwards, to juniors at work: in eight of the eleven chapters with a junior in extended company (7, 20, 32, 33, 36, 37, 41, 45; not in 13, 21 and 47). To superiors, clients, staff, strangers and his family he states none in fifty-four chapters. The boy at home hears blunt replies and reproofs. With staff he is brief and polite | V01 to V06 | 47: a dinner with two juniors and no norm; no norm to anyone else in V06 | HNL-D-0055, HNL-D-0059 | Ordinary manners between ranks |
| HNL-R0034 | HNL-C0010 | 2026-12-28 | HNL-R0029 | the row of HNL-C0010 [above](#claims-tested-in-every-volume) | PRESERVE; totals and horizon | How other people see him enters Hiroshi's thoughts in sixteen of fifty-four chapters, ten times as a threat (1, 3, 7, 8, 13, 19, 23, 25, 44, 48) and six times as a hope (2, 6, 21, 35, 36, 43). It is no constant of a volume: V02 and V06 have one case each. Where a thought asks recognition of a particular person, that person has not given it by the end of the chapter (2, 21, 35, 36). Recognition that he did not look for comes in 26, 33, 35, 36, 43 and 48, not always to his knowledge | V01 to V06 | 48: coat and mask (i0044 P6, i0045 P3); the colleague's credit (i0054 P4) | HNL-C0021 | Comic self-consciousness |
| HNL-R0035 | HNL-C0015 | 2026-12-28 | HNL-R0027 | the row of HNL-C0015 [above](#claims-tested-in-every-volume) | PRESERVE; totals and horizon | When Hiroshi says something to another person that a printed thought or panel has prepared, he usually gives the upshot, a pleasure, a wish, a decision, praise or an excuse, and seldom the whole of what led him to it. Of thirty-one such chapters (twenty-six without five weak ones) he gives the whole ground in two or three, part of it in six to twelve and none in seventeen to twenty-two. In thirteen, at most nineteen, the other person's reply, question or thought shows that something is missing | V01 to V06 | 46 weak PART; 47, 48 and 49 NONE; a lack plain in 49, doubtful in 47 and 48 (`V06/C-08`, `V06/C-27`) | HNL-Q0009; HNL-K-0035 to HNL-K-0038 | The format; the closing joke; ordinary reserve |

### V06 questions

Only answers that gain or lose are entered. The other open questions stand unchanged.

| Question | What V06 adds | Disposition |
|---|---|---|
| HNL-Q0008, appetite supplied by others | An adviser causes the wish and settles the dish in 50; a tale in a stranger's book causes it in 46, notices in 52 and 53. The outing starts in himself in 47, 48, 49 and 51 | OPEN. Something outside him names the dish more often than it causes the outing. 50 joins both lists of chapters |
| HNL-Q0009, which ground he gives when he speaks or is asked | Asked about his suit, he answers with a question (i0036 P3); told that the load was easy, he agrees (i0054 P4); at the pub door the ground is only thought (i0070 P6–P7) | OPEN. "None" gains; the others take his words at face value or object once |
| HNL-Q0010, credit to those who cook and serve | Highest praise in thought only (i0069 P1); one spoken acknowledgement, for a leaflet (i0019 P5) | OPEN. No chapter of V06 joins the list of heard thanks for food; 49 joins the list of thanks in thought |
| HNL-Q0011, voice of the closing captions | 48: his name in the third person and knowledge of what follows two days later (i0054 P4). 46: a storyteller's patter unlike his own retelling (i0005 P2, i0020 P6) | OPEN. A narrator gains: HIGH for 48, MODERATE for 46 |
| HNL-Q0014, eating alone as lack or choice | 47: grilling alone is best (i0036 P1), the day after he was overjoyed at an invitation (i0022 P5) | OPEN. Choice gains for grilled meat and not as a general preference |
| HNL-Q0015, promises and unfinished matters | None of the listed matters returns. New: other ways of eating Tokushima ramen (i0088 P3); Masa's promise (i0137 P3) | OPEN |
| HNL-Q0016, what has changed on each side | Haruka carries forward how often he comes and her dread, and nothing particular of 42 (i0154 P2–P3). Kawaguchi receives neither confidence nor lesson. The light-haired colleague speaks for the first time (HNL-P0012) | OPEN. A third answer gains for Haruka: neither a fresh start nor a store of events, but a count and a dread (HNL-PD0043) |
| HNL-Q0017, whether he takes in what he is told | 46: he follows a leaflet against his habit and rereads it (i0011 P6, i0020 P3). 50: he takes over an adviser's rule and keeps his list (i0082 P6, i0088 P3) | OPEN. Taking in gains for food. His own discovery of waiting is not recalled in 48 (i0044 P1–P3) |

### V06 predictions

The forecast was judged by the independent reviewer of V06 on its frozen wording, and the principal adopts the judgement. No forecast is open and none is frozen for V07: regard, good manners and shame predict the same silence, and no event likely in the next volume is known on which they, or two answers to another open question, would differ.

| Prediction | Freeze | Forecast | Later grounding | Falsifier | Test scope | Adjudication |
|---|---|---|---|---|---|---|
| HNL-PD0043 | F43, after ch. 42 | full text [above](#live-forecast) | HNL-Q0016 | the chapter ends without a line that refers to something particular to ch. 42 | first chapter after 42 in which Haruka sees Hiroshi: ch. 54 | CONTRADICTED (a miss). After seeing him she thinks that he always comes to where she works, that he is a "demon regular" here and that the job is impossible (i0154 P2–P3). The first line is the general one that the wording excludes, the others belong to the new scene. Weight small: confidence was LOW, and two panels of a closing joke leave little room. It counts against a recall of ch. 42, not against memory of him |

## V07 records

Witness for bare locators in this section: HNL-JP-V07-W01. Locators of other volumes are written out. Dispositions are in the [V07 checkpoint](checkpoints/HNL_V07_CHECKPOINT.md), arguments in the [V07 deep reading](readings/HNL_V07_DEEP_READING.md).

### V07 new claim

The draft held that Hiroshi stops listening where he sees a foreigner before he has spoken to him. That explains 62 and little else. The claim was rebuilt after the review on a wider set of cases, in both directions and with a printed rule (`V07/C-02`); the closure review narrowed its wording to what the cases show (`V07/C-80` to `V07/C-82`).

| Claim | Proposition | Domain | Unit; horizon | Label; confidence | Warrant and locators | Counterevidence | Strongest alternative | Falsifier | Reading | Status; latest revision |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-C0022 | In V07 people misjudge one another while they go by a look, a sign or what they take for granted, and the mistake ends when somebody says the thing itself. Where nobody says it, it lasts to the end of the chapter; the one exception is in 62, where Hiroshi sees for himself that he is not the only Japanese person in the room (i0128 P3). This holds for Hiroshi's mistakes about others, for theirs about him and, in 57, for two others between themselves | KNOWLEDGE, RELATIONSHIP | V07; volume end | INFERENCE; MODERATE for V07, LOW beyond it | the [cases below](#cases-of-hnl-c0022) in 57, 58, 61 and 62; the rule of admission stands under them | A look is right in 55 (i0019 P2) and ends a mistake in 62 (i0128 P3), as twice before (V01 i0036 P2, V03 i0144 P5). In 59 a doubt that nobody hears does no harm (i0074 P2–P5, i0088 P4–P5). In 57 words start the quarrel again (i0054 P1–P4) | He errs because he sees foreigners: first 「客が全員外国人…」 ("The customers are all foreigners...", i0127 P4), then a misheard language, while he orders calmly from a server whom nothing marks as foreign (63, i0144 P2–P5). Also the form of the comedy, which needs errors and somebody to clear them up | From V08: a volume with at least three cases in which half or more of the mistakes that end are ended by looking alone, or in which half or more of those said aloud to the mistaken person go on. A volume with fewer cases decides nothing | [section 4](readings/HNL_V07_DEEP_READING.md#4-thesis-a-look-is-not-enough) | PROVISIONAL |

#### Cases of HNL-C0022

**Rule of admission.** Two kinds count. The first is a belief or expectation about what a person present is, knows, means, wants or will understand, printed as thought or speech or acted on, which the pages show to be wrong by the end of the chapter. The second is a look, gesture or drawing by which somebody means to tell a person present something, or is taken to mean it. Mistakes about things, prices, dishes and dates are no cases.

| Chapter | Mistake or sign | Locators | How it ends |
|---|---|---|---|
| 57 | Chen and Lin praise one dish together, each thinking of another meat | i0041 P1–i0042 P1 | said: each names his meat |
| 58 | Hiroshi draws a line in the rice so that Kawaguchi will notice and stop | i0065 P3–P6 | the sign fails; a reproof strikes him later (i0070 P1–P2), but the broken agreement that the line meant is never named |
| 58, weak | Kawaguchi speaks as if he had been promised a treat | i0070 P3 | said, by Hiroshi's retort; Kawaguchi has offered to pay his share before it, and no reaction is drawn |
| 61 | Hiroshi addresses the wrestler with the title of the upper ranks | i0110 P3 | said, by the wrestler |
| 61, weak | Hiroshi has not noticed that the man comes from abroad; no guess had been printed | i0111 P6–P7 | said, by the wrestler |
| 61, weak | Hiroshi expects food from home to cheer him | i0114 P1, i0121 P2–P3 | said: the trouble and the comfort were others than he supposed |
| 62 | Hiroshi thinks himself the only Japanese person in the room | i0128 P2–P3 | seen, by himself |
| 62 | Hiroshi believes that the chef needs English | i0129 P4, i0137 P5–P6 | lasts; Haruka notices and tells nobody |
| 62 | Haruka takes Hiroshi's glances for a signal to her | i0129 P1–P2, i0131 P6 | lasts; he does not know her |
| 62, weak | Hiroshi supposes that she works there to study English | i0138 P3 | lasts; hedged |

Not admitted: the streamer of 55, recognised rightly (i0019 P2); the tapioca of 56, a thing (i0027 P4, i0035 P2–P4); the closed competition of 63, a date, although it too comes out only through a question and an answer (i0154 P3–P5); the excuse for Kawaguchi in 58, since the pages do not decide whether he is inattentive or sly (i0067 P3, i0068 P3).

**Relation to older claims.** HNL-C0003 counts whether his guesses about others are right; this claim concerns what ends a mistake, on either side. HNL-C0018, that in V04 other people's words take away the parts that he had written for them, is a one-sided predecessor.

### V07 tests of the six standing claims

| Claim | For, in V07 | Best counterexample in V07 | Decision |
|---|---|---|---|
| HNL-C0003, dependable about the body, undependable about other people | wrong about the wrestler's rank (i0110 P3) and, for one panel, about being the only Japanese person (i0128 P2). In 62 he acts on a wrong, hedged guess about the chef and tells nobody (i0129 P4–P5, i0137 P2–P6) | right about the streamer (i0019 P2). He admits to the wrestler that he had not noticed his origin (i0111 P7), an oversight and no misjudgement | PRESERVE; 62 joins the chapters in which he acts on a wrong guess (HNL-R0036). Three firm assertions are tested, four are needed, so that the condition of failure has no occasion. Untested: i0058 P5, i0078 P4, i0127 P4. Untasted food: wrong in 56 (i0027 P4) and 58 (i0067 P5) |
| HNL-C0004, general norms only to juniors | 58, to Kawaguchi (i0069 P4) | 57, to two business partners: it is better that there are all sorts of variations (i0052 P4). Asked for, worded twice as his own opinion, and it prescribes nothing: an evaluation (MODERATE) | PRESERVE; nine of twelve (HNL-R0037) |
| HNL-C0005, attachment on both sides of the marriage | 59, a neighbouring case: asked whether the weekend is safe, he gives an assurance and not his doubt (i0074 P3, P5). She asks about a promise and not about what moved or delayed him | he keeps the promise (i0088 P4–P5) | PRESERVE; no case by the rule |
| HNL-C0010, how others see him | 63, a hope: 「みさえもオレを見直すだろうな」 ("Misae would surely think better of me, too", i0140 P4); it is not fulfilled, since the plan comes too late | thanks that he had not looked for (i0121 P4) | PRESERVE; seventeen of sixty-three (HNL-R0038). Not counted: i0017 P3, said of a stranger; i0096 P3, morals without an observer |
| HNL-C0015, the upshot and seldom the whole ground | 57 (i0052 P1–P4), 58 (i0065 P1, i0069 P4–i0070 P1) and 63 (i0154 P4) PART; 56 (i0035 P2) and 62 (i0136 P3–i0137 P6) PART, weak; 59 (i0074 P5) NONE, weak. Another person's lack: plain in 58 (i0065 P6), doubtful in 59 and 62 | none given in full; asked why he takes the known paella, he gives a complete answer (i0056 P7), but nothing had prepared it | PRESERVE; thirty-seven chapters (HNL-R0039) |
| HNL-C0017, someone elsewhere who counts on him | 59 is near: he names work and family, goes out to escape them and wishes to forget everything (i0077 P1, i0081 P2) | in 59 he returns to both unprompted (i0088 P3) | PRESERVE; no test. The duties are set aside knowingly, so that the chapter joins neither list |

Chapters added to the rule for HNL-C0015: PART 57, 58 and 63, with 56 and 62 weak; NONE 59, weak. Not admitted are 55, where the wish for the box belongs to the order (i0009 P2), 60, and 61, where the invitation comes before the thoughts that explain it (i0113 P5–P7, i0114 P1–P3) and his last sentence is close to a formula (i0121 P4). Of thirteen answers to questions about himself two are complete (32, 58), five incomplete (19, 29, 33, 57, 63) and six evasive (3, 18, 31, 41, 47, 59).

No reopening event of a closed claim occurs. Haruka learns no true cause of his conduct (HNL-C0006), and he tells none of the four people of V04 what he had got wrong (HNL-C0018). The nearest event is in 63, where he calls it 「実にオレらしい仕事のやり方」 ("just my way of working", i0143 P5) to join a lunch and a plan. This names a manner and no rule, and it follows the choice, so that HNL-C0001 stays closed.

### V07 test of HNL-C0021

The printed conditions of the [V06 row](#v06-new-claim) are applied without change (`V07/C-01`).

| Condition | Evidence in V07 | Result |
|---|---|---|
| Conduct: at least two cases, half or more voiced or noticed | 57: his preference, given on request, reaches Chen and Lin as criticism (i0052 P4, i0053 P3–P4). 58: the reproof of Kawaguchi, noticed at once (i0070 P1–P2). Doubtful: the demand of 56, thought with nobody in view (i0027 P1) | MET, two of two, or two of three with 56; INFERENCE, MODERATE. The first case was asked for. Without 57 one clear case would remain, and the condition would have no occasion |
| Reason: the first kept-back cases with a printed ground, at least two | none is kept back to the end of the chapter with a printed ground. In 58 two passing silences have one, and both name the other man: his resentment (i0059 P2; link MODERATE) and his inattention (i0067 P3; HIGH) | NOT DECIDED; the count goes on in V08 |
| Rule of the cases: at least three harmless wishes, half or more kept back | voiced: i0009 P2, i0035 P2, i0061 P4, i0113 P5–P7, i0136 P1–P3. Not voiced: i0019 P5 with i0020 P3, i0108 P3, i0114 P3 | NOT MET |

Judgements without a wish that anybody could grant are no cases by that row: the empty contest (i0043 P4), the newcomer that Kawaguchi was (i0058 P5) and 「ダメだこりゃ…」 ("This is hopeless...", i0054 P4). He keeps all three to himself. If they counted, fewer than half of the cases would be voiced and the condition of conduct would not be met; this is the strongest objection to the result.

### V07 revisions

| Revision | Claim | Date | Predecessor | Old formulation | Transition | New formulation | Horizon | Reason | Affected | Live alternative |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-R0036 | HNL-C0003 | 2026-12-29 | HNL-R0028 | the row of HNL-C0003 [above](#claims-tested-in-every-volume) | PRESERVE; list and horizon | Hiroshi's monologue is dependable about hunger, pain and delight and undependable about other people: their motives, their state, whom they are looking at. About food not yet tasted he is wrong about as often as right. In five chapters he speaks or acts on such a guess about someone present (21, 28, 35, 36, 62; less clearly 2, 31 and 61), and in none of them does he tell the person what he had got wrong | V01 to V07 | 62: English to a chef who speaks Japanese; 61: a title that is not due | HNL-C0022; HNL-K-0041 | Pages test a guess mainly in order to refute it, and other people misread as well |
| HNL-R0037 | HNL-C0004 | 2026-12-29 | HNL-R0033 | the row of HNL-R0033 [above](#v06-revisions) | PRESERVE; totals and horizon | He voices a general norm only downwards, to juniors at work: in nine of the twelve chapters with a junior in extended company (7, 20, 32, 33, 36, 37, 41, 45, 58; not in 13, 21 and 47). To superiors, clients, staff, strangers and his family he states none in sixty-three chapters. The boy at home hears blunt replies and reproofs. With staff he is brief and polite | V01 to V07 | 58: the spirit of sharing; 57: an opinion and no norm | HNL-D-0063 | Ordinary manners between ranks |
| HNL-R0038 | HNL-C0010 | 2026-12-29 | HNL-R0034 | the row of HNL-R0034 [above](#v06-revisions) | PRESERVE; totals and horizon | How other people see him enters Hiroshi's thoughts in seventeen of sixty-three chapters, ten times as a threat (1, 3, 7, 8, 13, 19, 23, 25, 44, 48) and seven times as a hope (2, 6, 21, 35, 36, 43, 63). It is no constant of a volume: V02, V06 and V07 have one case each. Where a thought asks recognition of a particular person, that person has not given it by the end of the chapter (2, 21, 35, 36, 63). Recognition that he did not look for comes in 26, 33, 35, 36, 43, 48 and 61, not always to his knowledge | V01 to V07 | 63: Misae; 61: the wrestler's thanks | HNL-D-0067 | Comic self-consciousness |
| HNL-R0039 | HNL-C0015 | 2026-12-29 | HNL-R0035 | the row of HNL-R0035 [above](#v06-revisions) | PRESERVE; totals and horizon | When Hiroshi says something to another person that a printed thought or panel has prepared, he usually gives the upshot, a pleasure, a wish, a decision, praise or an excuse, and seldom the whole of what led him to it. Of thirty-seven such chapters (twenty-nine without eight weak ones) he gives the whole ground in two or three, part of it in eleven to seventeen and none in eighteen to twenty-three. In fourteen, at most twenty-two, the other person's reply, question or thought shows that something is missing | V01 to V07 | five PART, one NONE; a lack plain in 58, doubtful in 59 and 62 (`V07/C-13`) | HNL-Q0009; HNL-K-0040, HNL-K-0044 | The format; the closing joke; ordinary reserve |
| HNL-R0040 | HNL-C0021 | 2026-12-29 | none; row of V06 | the row of HNL-C0021 [above](#v06-new-claim) | DOWNGRADE to V06; the reason stays open | In V06 Hiroshi does not voice displeasure or a judgement that somebody present could feel as criticism, and nobody is shown noticing it (47, 48, 49, 53). This is conduct of that volume and is not shown to be a habit, since in V07 he twice says something that the people present apply to themselves: a preference that he was asked for (57) and, after a hint and an excuse, a reproof (58). A reason for silence that names the other person stands beside the older grounds in 47 and 48, and for a time in 58; whether it outlasts V06 is not decided | V06 for the conduct; open for the reason | `V07/C-01`: the draft had counted judgements that contain no wish, against the printed rule | HNL-E-0081; [section 11](readings/HNL_V07_DEEP_READING.md#11-what-becomes-of-the-silence-of-v06) | Ordinary good manners, which also explain why the two cases of V07 come late or on request |

Status of HNL-C0021 after HNL-R0040: PROVISIONAL as a description of V06; as a general description of his conduct CONTRADICTED; the part about the reason OPEN. The conduct is not tested further. The reason is counted from V07 as printed in the V06 row.

### V07 questions

Only answers that gain or lose are entered. The other open questions stand unchanged.

| Question | What V07 adds | Disposition |
|---|---|---|
| HNL-Q0004, the working day around the meal | Two tasks are followed to a result, which V06 did for none: the report of 59 is finished the same day (i0088 P4), the plan of 63 comes too late (i0154 P5). Overtime: i0069 P1, i0073 P3, i0075 P2 | OPEN. The pages do not say that the meals caused either result |
| HNL-Q0008, appetite supplied by others | Another person causes the wish and settles shop and dish in 57. In 61 the hour starts the lunch, and a stranger chooses shop and dish. A sign starts 55, 60 and 62, his own mood 56 and 59, a free hour 63 | OPEN. 57 joins both lists of chapters, 61 the second |
| HNL-Q0009, which ground he gives when he speaks or is asked | Asked about himself, he answers completely in 58 (i0056 P7), usably in 57 (i0052 P1–P4), in part in 63 (i0154 P4) and evasively in 59 (i0074 P5). His own question at the till in 56 receives a full answer (i0035 P2–i0036 P2) | OPEN. "Part" gains on "none" |
| HNL-Q0010, credit to those who cook and serve | The chef of 62 hears the praise and answers each time (i0136 P3–i0137 P6). In 57 and 61 thanks or praise go to those who recommended the food (i0051 P2, i0120 P6). Nothing beyond formula in the other chapters | OPEN. 62 joins the list of heard praise |
| HNL-Q0011, voice of the closing captions | 63: 「料理も企画も煮込みすぎちゃダメ」 ("With dishes and with plans alike, you mustn't simmer them too long", i0154 P6): plain spoken form and the terms of his own simile, but no first person and no tail | OPEN. The page gives the voice to neither |
| HNL-Q0014, eating alone as lack or choice | He invites a stranger and shares a plate with him (i0113 P5–P7, i0115 P3). In 62 he lacks not a companion but a compatriot (i0129 P1) | OPEN. Company gains for a person in trouble |
| HNL-Q0015, promises and unfinished matters | None of the listed matters returns. New: the invitation to Taiwan (i0054 P1), the photograph that was not taken (i0108 P3), Akushion's career (i0121 P3) | OPEN |
| HNL-Q0016, what has changed on each side | Haruka has a new workplace and the same dread, without an event of an earlier meeting (i0127 P6, i0138 P4); Hiroshi recognises nothing. Kawaguchi has a recruit under him, is scolded, and brings the decisive news in 63 (i0058 P1, i0070 P1, i0154 P5) | OPEN. For Haruka the answer "a count and a dread" stands |
| HNL-Q0017, whether he takes in what he is told | Things and names at once (i0036 P4, i0042 P5–i0043 P2, i0121 P2–P3). Not the language in which he is addressed (i0129 P3–P5, i0137 P6) | OPEN. Taking in gains where someone explains something to him |

### V07 predictions

No forecast was open in V07 and none is frozen for V08. The two rivals of HNL-C0022, foreign faces and the form of the comedy, differ from it only over kinds of chapter that nobody can expect, and the remaining questions predict nothing about an event that V08 is likely to contain.

## V08 records

Witness for bare locators in this section: HNL-JP-V08-W01. Locators of other volumes are written out. Dispositions are in the [V08 checkpoint](checkpoints/HNL_V08_CHECKPOINT.md), arguments in the [V08 deep reading](readings/HNL_V08_DEEP_READING.md).

### V08 new claim

The draft held that help given over a lunch works and goes its own way. One of its four cases fitted as worded, and its rule of admission contained the result (`V08/C-01`, `V08/C-02`, `V08/C-26`). It is withdrawn without a row. The claim below was reached by the reviewer in two separate sessions and was tested by the principal on the pages of 71, 69 and 72. The closure review found a second purpose read rightly, narrowed the wording and completed the rule of cases (`V08/C-80` to `V08/C-82`).

| Claim | Proposition | Domain | Unit; horizon | Label; confidence | Warrant and locators | Counterevidence | Strongest alternative | Falsifier | Reading | Status; latest revision |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-C0023 | People in V08 see rightly how another person feels, and often go wrong about what he wants or is about. Kindness that rests on what they see reaches the mood and stops there, and in 71 and 72 the good mood ends in something that the helper did not want | KNOWLEDGE, RELATIONSHIP | V08; volume end | INFERENCE; for V08 MODERATE for feelings, LOW to MODERATE for purposes; LOW beyond it | the [cases below](#cases-of-hnl-c0023); both halves on one page in 71 (i0125 P2–P6), then i0138 P3–P5; 72 (i0140 P1–P3, i0152 P5–P6, i0154 P2–P5); 66 (i0054 P2–P6) | 69: Maruuchi sees through the flattery (i0102 P4). 71: Haruka sees that the manager is about to admit his ignorance (i0136 P1–P4). 65: a stare is taken for displeasure, with doubt (i0034 P2–P4). 71: a look is taken for liking (i0127 P5–P7) | The form: a comic draws moods for the other figures as well, and its last page needs a mistaken purpose. Second: a play on one word that changes hands, which explains the endings of 71 and 72 and not 66 | From V09: a volume with at least three cases on each side in which people misread each other's feelings about as often as each other's purposes. A volume with fewer cases decides nothing | [section 4](readings/HNL_V08_DEEP_READING.md#4-thesis-moods-are-seen-purposes-are-not) | PROVISIONAL |

#### Cases of HNL-C0023

**Rule of admission.** Somebody takes a person present to feel something, or to want or intend something. This is printed as thought or speech or is acted on, and the pages let it be judged. A wish or purpose that the person has just put into plain words, and that is taken as said, is no case. If the words were false, the row is entered, marked TOLD and left out of the shares. What a person knows, is or means by a word belongs to HNL-C0022. The kind of case is fixed before its outcome is looked at. "About as often" means that the share of mistakes on the two sides differs by less than a third.

| Chapter | Who about whom | Feeling or purpose | Locators | Result |
|---|---|---|---|---|
| 65 | Hiroshi about the former owner: offended | feeling | i0034 P2, P3 | WRONG; hedged |
| 65 | Hiroshi about the former owner: not angry | feeling | i0034 P3–P4 | RIGHT; hedged |
| 68 | Hiroshi about Akasaka: livelier when he speaks of Miyazaki | feeling | i0086 P6; i0078–i0079 against i0074, i0077 | RIGHT |
| 69 | Hiroshi about Kusaka: there against her will | feeling | i0099 P3–P4, i0101 P4 | RIGHT, probable; worded as half a question |
| 70 | Hiroshi about Miyako: put off | feeling | i0120 P3–P4, i0121 P2 | RIGHT; weak, since he may only have heard himself |
| 71 | Haruka about Hiroshi: low, something has happened | feeling | i0125 P3–P6; i0123 P2 | RIGHT |
| 71 | Haruka about Hiroshi: recovering, recovered | feeling | i0129 P3, i0134 P3; i0138 P2 | RIGHT |
| 71 | Haruka about Hiroshi: likes the man or motto he looks at | feeling | i0127 P5–P7 | WRONG; a question, corrected by his answer |
| 72 | Hiroshi about Kawaguchi: afraid, no thought for Nagoya | feeling | i0140 P1–P3 | RIGHT; the occasion was known to him |
| 72 | Hiroshi about Kawaguchi: relieved | feeling | i0153 P3–P4, i0154 P2 | RIGHT |
| 66 | Misae about Hiroshi: cleaning | purpose | i0054 P2–P6 | WRONG; TOLD, by him |
| 69 | Maruuchi about Hiroshi: pours in order to butter him up | purpose | i0101 P5, i0102 P4 | RIGHT |
| 69 | Kawaguchi about Hiroshi: will never say it | purpose | i0092 P3, i0101 P1–P2 | WRONG; weak, since Hiroshi was dared to speak |
| 71 | Haruka about Hiroshi: has tracked her down | purpose | i0125 P2; i0123 P3, i0124 P3 | WRONG; worded as a question |
| 71 | Haruka about Hiroshi: will make advances | purpose | i0138 P3–P5 | WRONG |
| 71 | Haruka about the manager: is about to admit that he knows nothing of Ryoma | purpose | i0134 P5–i0135 P2, i0136 P1–P4 | RIGHT; acted on twice |
| 72 | Kawaguchi about Hiroshi: answers his stare as if he wanted some egg | purpose | i0152 P5–P6 | WRONG; weak, inferred from an offer in question form; overtaken when Hiroshi likes it (i0153 P1–P3) |

Feelings: eight right, two wrong; without the weak, hedged and questioning rows five right and none wrong. Purposes: two right, five wrong; without the row marked TOLD two right, four wrong; without the weak and the questioning rows as well two right, one wrong. For purposes the contrast therefore rests on the whole list and not on the firm rows. Not judged by the pages: the client's belief in Hiroshi's love of Shonan (67, i0070 P6), what *bubuzuke* was meant to say (70, i0121 P5–P6) and what would please Kawaguchi (72, i0142 P3). 64 has no case.

### V08 tests of the six standing claims

| Claim | For, in V08 | Best counterexample in V08 | Decision |
|---|---|---|---|
| HNL-C0003, dependable about the body, undependable about other people | wrong about whose shop it is (i0025 P6, i0026 P1) and about Akasaka as a man of the city (i0079 P6, i0088 P1; the caption of i0073 P3 says the same without a mark of its speaker) | right about Akasaka's love of home (i0079 P6), his liveliness (i0086 P6), Maruuchi's having heard (i0100 P5), Kawaguchi's relief (i0154 P2) | Condition of failure MET, four of six; REVISE (HNL-R0041). On the strictest count, without Maruuchi and with the praise of Miyako (i0114 P1), three of six; on the widest six of nine |
| HNL-C0004, general norms only to juniors | 72, twice to Kawaguchi (i0145 P4, i0149 P4) | 69, to a superior (i0101 P1–P2); 68, to a client who asked, mumbled (i0086 P5; MODERATE); near, and no norm: an unasked reproach for the midday sake, broken off (i0100 P1) | Condition of failure MET; REVISE (HNL-R0042). Ten of fourteen: 69 is a chapter with a junior and no norm to him |
| HNL-C0005, attachment on both sides of the marriage | 64 and 66: warmth and thanks (i0020 P5, i0042 P6); 69: the threat to his family (i0102 P6–P7) | 66: asked what he is doing, he gives a reason that she believes and that hides the true one (i0054 P2–P6) | PRESERVE. A false reason is none that she can use (`V08/C-09`); the wish of 70 (i0120 P2) shows no indifference in time together |
| HNL-C0010, how others see him | 65, a threat (i0033 P4–i0034 P2) | recognition that he had not looked for: i0034 P3, i0070 P6, i0085 P3 | PRESERVE; eighteen of seventy-two (HNL-R0043). Doubtful and not counted: i0070 P1 looks for the right answer, i0100 P2 asks what has been heard, i0120 P4 judges himself; none says how he looks to the other |
| HNL-C0015, the upshot and seldom the whole ground | PART: 67, 68, 70, 71, 72; 64 and 65 weak. 69 PART to Maruuchi, NONE to Kawaguchi. 66 NONE. A lack plain in 69 (i0092 P2–P3, i0104 P3) and 71 (i0138 P4) | none given in full; 65 comes nearest (i0034 P5, i0035 P5) | PRESERVE; forty-six chapters (HNL-R0044) |
| HNL-C0017, someone elsewhere who counts on him | none. 64 is near: the present is forgotten and bought at once when he remembers (i0020 P2–P3) | 67: work set aside knowingly (i0057 P8). 72: the person sits opposite and is kept in mind | PRESERVE; no test. In 64 nobody is shown waiting |

Chapters added to the rule for HNL-C0015: PART 67 (i0067 P8), 68 (i0086 P6), 70 (i0121 P1), 71 (i0138 P2–P3) and 72 (i0154 P2), with 64 (i0020 P6) and 65 weak; NONE 66 (i0054 P3); 69 both. Three remarks that explain themselves are not admitted, since nothing had prepared them (i0091 P2, i0117 P2, i0129 P1). In 72 the feigned approval gives nothing of its ground (i0149 P4, i0151 P1).

Questions about himself, by chapter, seventeen in all: complete 32 and 58; incomplete 19, 29, 33, 57, 63 and 71 (i0127 P7); evasive 3, 18, 31, 41, 47, 59 and 69 (i0092 P3, i0104 P3); false 66 (i0054 P3); left without an answer 67 (i0069 P5–i0070 P1). Questions about the taste of a dish are not counted.

No reopening event of a closed claim occurs.

### V08 tests of HNL-C0021 and HNL-C0022

| Claim and condition | Evidence in V08 | Result |
|---|---|---|
| HNL-C0021, reason: the first kept-back cases with a printed ground, at least two, name nobody | 72: the reproof for the first bowl breaks off with a ground that names Kawaguchi's tension and Hiroshi's plan (i0149 P2–P3) | NOT MET, and no longer possible, whatever the second case is. The first half of the reproof is shouted. Second reproof: stopped at Kawaguchi's face (i0150 P7–P9). Third: weariness, a judgement without a wish and no case (i0151 P7). Fourth: no ground (i0152 P4) |
| HNL-C0022, first condition: three cases or more, half or more of the ended ones ended by looking alone | five end, none by looking alone; at most the one of 65 | NOT MET |
| HNL-C0022, second condition: half or more of those said to the mistaken person go on | three are said to the mistaken person, and all three end | NOT MET |

Doubtful for HNL-C0021 are the card hidden from Misae (66, i0042 P4–P6), whose printed ground is a claim of right and not a reason for hiding, and the lost dishes of 65, which he had ordered aloud (i0027 P1–P5).

| Chapter | Mistake or sign (HNL-C0022) | Locators | How it ends |
|---|---|---|---|
| 65 | Hiroshi takes the shop for the old owner's | i0025 P6, i0026 P1 | said, by the owner |
| 65 | Hiroshi takes the stare for anger; hedged | i0034 P2–P4 | face, raised hands and tone together; the words are not understood |
| 66 | Misae believes that he is cleaning | i0054 P2–P6 | lasts; made by his words |
| 68 | Hiroshi takes Akasaka for a man of the city | i0077 P4, i0079 P6, i0088 P1 | said, by Akasaka |
| 68 | Akasaka talks on as if Hiroshi followed | i0076 P7–i0077 P2, i0086 P6 | lasts; kept back in thought |
| 70 | Hiroshi takes Miyako for what her dialect sounds like | i0114 P1–P3, i0122 P4–P5 | overheard; not said to him |
| 71 | Haruka takes his look at the frame for liking | i0127 P5–P7 | said, by Hiroshi |
| 71 | Haruka believes that he pursues her | i0125 P2, i0138 P3–P5 | lasts; fed by his words |
| 71 | Hiroshi believes that the manager knows about Ryoma | i0135 P6, i0136 P4, i0137 P3–P4 | lasts; Haruka keeps it up out of regard for his mood |
| 72 | Kawaguchi answers the stare as if it meant appetite | i0152 P5–P6, i0153 P1–P3 | overtaken: it comes true |

Weak or not admitted: the fallen hairpiece of 68 (i0087 P4), since no belief about it is printed; Kawaguchi's doubt of 69 (i0092 P3), a forecast; the feigned praise of 72, since nothing shows whether it is believed.

### V08 revisions

| Revision | Claim | Date | Predecessor | Old formulation | Transition | New formulation | Horizon | Reason | Affected | Live alternative |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-R0041 | HNL-C0003 | 2026-12-29 | HNL-R0036 | the row of HNL-R0036 [above](#v07-revisions) | REVISE; the general sentence about other people is given up | Hiroshi's monologue is dependable about hunger, pain and delight. His firm assertions about other people were mostly wrong in V01 to V07 and right at least as often as wrong in V08, so that no general rule about them is stated. About food not yet tasted he is wrong about as often as right. In six chapters he speaks or acts on a wrong guess about someone present (21, 28, 35, 36, 62, 65; less clearly 2, 31 and 61), and in none of them does he tell the person what he had got wrong | V01 to V08 | `V08/C-05`, `V08/C-86`: four of six right, on the strictest count three of six. A hypothesis only, made from these six: right about a mood or reaction before him, wrong about who somebody is | HNL-C0023; HNL-K-0045 | Pages test a guess mainly in order to refute it, and other people misread as well |
| HNL-R0042 | HNL-C0004 | 2026-12-29 | HNL-R0037 | the row of HNL-R0037 [above](#v07-revisions) | REVISE | Of his own accord Hiroshi voices a general norm only downwards, to juniors at work: in ten of the fourteen chapters with a junior in extended company (7, 20, 32, 33, 36, 37, 41, 45, 58, 72; not in 13, 21, 47 and 69). To others he has stated one only when dared or asked: to a superior in 69 and, less clearly, to a client in 68. To staff, strangers and his family he states none in seventy-two chapters. The boy at home hears blunt replies and reproofs. With staff he is brief and polite | V01 to V08 | `V08/C-06`: the printed condition knows no exception for a dare or a request | HNL-E-0087, HNL-D-0073 | Ordinary manners between ranks |
| HNL-R0043 | HNL-C0010 | 2026-12-29 | HNL-R0038 | the row of HNL-R0038 [above](#v07-revisions) | PRESERVE; totals and horizon | How other people see him enters Hiroshi's thoughts in eighteen of seventy-two chapters, eleven times as a threat (1, 3, 7, 8, 13, 19, 23, 25, 44, 48, 65) and seven times as a hope (2, 6, 21, 35, 36, 43, 63). It is no constant of a volume: V02, V06, V07 and V08 have one case each. Where a thought asks recognition of a particular person, that person has not given it by the end of the chapter (2, 21, 35, 36, 63). Recognition that he did not look for comes in 26, 33, 35, 36, 43, 48, 61, 65, 67 and 68, not always to his knowledge | V01 to V08 | 65: the feared stare; `V08/C-11` | HNL-D-0081 | Comic self-consciousness |
| HNL-R0044 | HNL-C0015 | 2026-12-29 | HNL-R0039 | the row of HNL-R0039 [above](#v07-revisions) | PRESERVE; totals and horizon | When Hiroshi says something to another person that a printed thought or panel has prepared, he usually gives the upshot, a pleasure, a wish, a decision, praise or an excuse, and seldom the whole of what led him to it. Of forty-six such chapters (thirty-six without ten weak ones) he gives the whole ground in two or three, part of it in eighteen to twenty-five and none in nineteen to twenty-five. In sixteen, at most twenty-five, the other person's reply, question or thought shows that something is missing | V01 to V08 | nine chapters; a lack plain in 69 and 71, doubtful in 72 (`V08/C-10`, `V08/C-41`, `V08/C-42`) | HNL-Q0009; HNL-K-0045 to HNL-K-0050 | The format; the closing joke; ordinary reserve |
| HNL-R0045 | HNL-C0021 | 2026-12-29 | HNL-R0040 | the row of HNL-R0040 [above](#v07-revisions) | STRENGTHEN for the reason; the count ends | In V06 Hiroshi does not voice displeasure or a judgement that somebody present could feel as criticism, and nobody is shown noticing it (47, 48, 49, 53); this is conduct of that volume and no habit. A reason for silence that names the other person stands beside the older grounds in 47 and 48, for a time in 58, and again in 72. There it covers the first of four reproofs | V06 for the conduct; V01 to V08 for the reason | `V08/C-07`, `V08/C-43`: the condition of failure can no longer be met | HNL-E-0086 | Ordinary good manners |
| HNL-R0046 | HNL-C0022 | 2026-12-29 | none; row of V07 | the row of HNL-C0022 [above](#v07-new-claim) | STRENGTHEN; horizon | In V07 and V08 people misjudge one another while they go by a look, a sign or what they take for granted, and the mistake mostly ends when somebody says the thing itself. Where nobody says it, it lasts to the end of the chapter, with four exceptions: Hiroshi sees for himself (62), a laughing face, a gesture and a tone free him of a fear (65), he overhears words not meant for him (70), and a stare misread comes true (72) | V07 and V08 | `V08/C-08`, `V08/C-44`: ten cases, five ended, four lasting, one overtaken | HNL-C0023 | The form of the comedy. That he errs because he sees foreigners does not apply to V08 |

Status after V08. HNL-C0003: SUPPORTED for the body and for the last sentence, HIGH; the sentence about other people is description, OBSERVATION HIGH, and its old general form is CONTRADICTED. HNL-C0004: SUPPORTED; OBSERVATION HIGH, INFERENCE MODERATE as a rule. HNL-C0021: PROVISIONAL, closed to routine testing. HNL-C0022: PROVISIONAL; MODERATE for V07 and V08, LOW beyond. The other three keep status and confidence.

Falsifiers from V09. For HNL-C0003: a page on which he tells a person that he had misjudged him or her; for the hypothesis, a volume with at least two firm assertions of each kind in which moods are wrong, or persons right, in half or more. For HNL-C0004: a general norm spoken, unasked and undared, to staff, family, a client or a superior. The others stand as printed.

### V08 questions

Only answers that gain or lose are entered. The other open questions stand unchanged.

| Question | What V08 adds | Disposition |
|---|---|---|
| HNL-Q0004, the working day around the meal | 67 follows two poor and one good presentation around a lunch (i0056 P1, i0069 P2–i0070 P7); 72 a failed apology (i0154 P3–P5); 71 a standstill without result | OPEN. In 67 the lunch supplies the method, and he himself says only "maybe" (i0069 P4) |
| HNL-Q0006, a stated standard that returns by name | 70: his 「秘技」 ("secret technique") of fast eating returns with a printed note to chapter 19 (i0122 P1). It is a skill and not a rule | OPEN. Gains weakly |
| HNL-Q0008, appetite supplied by others | Another person causes the wish in 69 and 70 and settles the dish in 68 and 69. His own state starts 64, 67 and 71, an occasion 65, 68 and 72, found money 66 | OPEN. 69 and 70 join the first list, 68 and 69 the second |
| HNL-Q0009, which ground he gives when he speaks or is asked | one false reason (66) and one question left without an answer (67), both for the first time; twice an evasion in 69 | OPEN. "Part" keeps the lead. The others mostly take up one part of what he says (i0070 P5–P6, i0121 P1–P2, i0154 P2), but answer plain questions and offers to the point |
| HNL-Q0010, credit to those who cook and serve | The old owner hears praise of texture (i0035 P5), the manager and Haruka that the food cheered him (i0134 P3, i0138 P2), Miyako an excuse (i0121 P1). Akasaka hears none | OPEN. 65 and 71 join the list of heard praise |
| HNL-Q0011, voice of the closing captions | 65, 69, 70 and 72 close on 「ひろしであった」 ("such was Hiroshi", i0036 P5, i0104 P5, i0122 P6, i0154 P5); the commentary of 64 names him too (i0019 P4). First person: i0123 P2, i0124 P4, i0140 P4 | OPEN for the unmarked captions. A narrator is HIGH for these five |
| HNL-Q0015, promises and unfinished matters | The former soba owner of 43 returns (i0025 P1–P5). New: the soba not eaten (i0036 P4), Akasaka's business (i0077 P2), the five clients of 67, of whom two are not shown | OPEN |
| HNL-Q0016, what has changed on each side | Haruka acts for the length of a lunch from his mood and not from her dread (i0126 P2–P5, i0138 P5). The old owner is half retired and cooks the soup for his son's shop. Kusaka has a name | OPEN. For Haruka a third element beside count and dread: a pity that does not last |
| HNL-Q0017, whether he takes in what he is told | He uses the shopkeeper's method the same day (i0068 P3–P6), Miyako's account of simmering and a word of her dialect (i0118 P6, i0119 P4). He does not take in that obanzai is plain food (i0111 P5, i0117 P2), nor the Okinawan praise (i0034 P4) | OPEN. Taking in gains for how a thing is made |

### V08 predictions

No forecast was open in V08 and none is frozen for V09. HNL-C0023 and its strongest rival, the form of the comedy, predict the same distribution of mistakes, and no event likely in the next volume is known on which two answers to another open question would differ.

## V09 records

Witness for bare locators in this section: HNL-JP-V09-W01. Locators of other volumes are written out. Dispositions are in the [V09 checkpoint](checkpoints/HNL_V09_CHECKPOINT.md), arguments in the [V09 deep reading](readings/HNL_V09_DEEP_READING.md).

### V09 new claim

The draft held that three demonstrations of Hiroshi's before his juniors fail and that his attention to something other than himself wins them. One of the three failures has no response of a junior, two successes in which he tells of himself were left out, and the sentence on attention is contradicted by the climax of the tale in 76 (`V09/C-01`, `V09/C-02`, `V09/C-23`, `V09/C-40`, `V09/C-41`). It is withdrawn without a row; what is left of it is a list of six occasions, [below](#occasions-before-the-juniors-no-claim). The claim that follows was the draft's competing account. A reviewer found that account better grounded; the closure review then tested it on pages, and it stands with the wording, the rule and the falsifier given there (`V09/C-80` to `V09/C-84`).

| Claim | Proposition | Domain | Unit; horizon | Label; confidence | Warrant and locators | Counterevidence | Strongest alternative | Falsifier | Reading | Status; latest revision |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-C0024 | In V09 a person who is taken up with making or showing something loses sight of another person whom it concerns, and the other one pays for it (76, 77, 80; told and not shown in 79). In 76, 77 and 80 he does not come to himself unaided; a word, a face or a signal from outside has to reach him | CHARACTER, RELATIONSHIP | V09; volume end | INFERENCE; MODERATE for V09, LOW beyond it | the [cases below](#cases-of-hnl-c0024); the manager's own words (i0078 P6); the word こだわり ("particular care", "obsession") for the care of two makers (i0077 P5, i0078 P3; i0110 P1, P5, i0121 P5) | 73: the cook never looks up and nobody goes short, since a waitress attends to the guest (i0009 P2–i0011 P3). 77: before he speaks of his noodles the manager sees by himself that his customer is undecided (i0077 P1), and he brings the present unasked (i0085 P5–i0086 P1). 78: attention to Kawaguchi does not prevent the excess, and here too Hiroshi sees it only at the other man's words (i0102 P1–P2). 79: the lover shares the blame. 80: leeks and stove belong to the haste before the pleasure, and the meeting calls him away from the table (i0137 P8) | Excess: whatever is pushed too far spoils, in the words of the pages (i0068 P2, i0102 P2). It explains 76 as well, 78 in addition, and 77 in part (the long talk, i0087 P5; the tight knots, i0080 P1, i0086 P4), but not the forgotten bill, chopsticks and sauce. Second: comedy, which needs a bungler and a scolding wife | From V10: a volume with at least three cases in which half or more cost nobody else anything, or in which half or more of those who are shown coming to themselves do so with nothing from outside. A volume with fewer cases decides nothing | [section 4](readings/HNL_V09_DEEP_READING.md#4-thesis-devotion-and-who-pays-for-it) | PROVISIONAL |

**Relation to older claims.** HNL-C0017 concerns Hiroshi as an eater and somebody elsewhere who waits for him. HNL-C0024 concerns whoever makes or shows something, and another person whom it concerns, near or absent. HNL-C0022 and HNL-C0023 concern beliefs; here nobody need believe anything wrong.

#### Cases of HNL-C0024

**Rule of admission.** Somebody is making, cooking, telling or showing something that is meant for another person or touches one, and he is taken up with it. This is known by a word for absorption or exacting care, his own or another's, or by eyes and hands held by the work over at least two panels while the other person is near or expected. Whether that person bears a cost plays no part in admission. COST: the pages show or say what a particular other person loses by it, such as time, work done, a pleasure or a bond. NO_COST: they show that person served or untouched. CALLED: a word, a face or a signal from outside ends his absorption or brings the other person back to his mind. BY_HIMSELF: he breaks off, or thinks of the other person again, with nothing from outside. NOT_SHOWN needs no gloss. What he had noticed and put off before he was taken up with the thing is no coming to himself. A person taken up with eating is no case.

| Chapter | Who, with what | Locators | Cost to another person | What brings him to himself |
|---|---|---|---|---|
| 73 | the cook, with beating out the noodles | i0009 P3–i0011 P5 | NO_COST; the waitress explains and serves | NOT_SHOWN |
| 76 | Hiroshi, with acting out the udon | i0067 P2–P5 | COST: the two lose the appetite that his tale had given them (i0067 P1, i0068 P1) | CALLED, by their words and faces (i0068 P1–P2) |
| 77 | the truck manager, with his noodles and his creed | i0077 P5, i0078 P1–P6, i0087 P3 | COST: minutes of a man in a hurry (i0078 P4–i0080 P6, i0086 P2–P8, i0087 P4–P5) | CALLED, each time by the customer (i0078 P5, i0079 P1, i0080 P4, P6, i0087 P5). The present comes unasked, but as an apology for what had gone before (i0085 P5, i0086 P1), after the customer had named the bag, the bill, the chopsticks and the sauce; it is therefore not coded BY_HIMSELF. He soon explains his product again (i0086 P6, i0087 P3) |
| 79 | the stall keeper, with his ramen | i0121 P5 | COST, told and not shown: his wife left; weak, since the lover is named beside it | NOT_SHOWN |
| 80 | Hiroshi, with four inventions | i0131 P3–i0136 P6 | COST: the order of Misae's kitchen (i0138 P4–P6). The inventions fill the table; that it stays uncleared is also due to the meeting (i0137 P8, i0138 P5). The leeks and the stove (i0126 P3, i0128 P4) were harmed before; that he puts them off belongs here, weakly | CALLED, by the telephone and by her voice (i0137 P1–P2, i0138 P4–P5) |

Four of five with a cost; of the three who are shown coming to themselves all are called. Not admitted: Shinagawa with his sauces (74), who asks and warns (i0024 P4, i0033 P1); the servers of 75, who watch the bowl and keep a rule explained beforehand (i0045 P3–P4, i0053 P5), and the explanation of the meal that covers Hiroshi's second attempt to speak (i0043 P2–P7), since it is addressed to the guests and nothing marks absorption; Hiroshi praising Kawaguchi (78), since his attention is on the other person; the game of 81.

#### Occasions before the juniors, no claim

**Rule.** Hiroshi puts a lunch, a skill or a model of his own before one or both juniors; the result is their reply or drawn reaction.

| Chapter | What | Told or performed | Result |
|---|---|---|---|
| 73 | the written character (i0020 P6) | performed | fails (i0020 P7) |
| 76 | the udon of last week (i0059 P5–i0066 P5) | told | holds both (i0067 P1; 「途中まで」 ("up to halfway"), i0068 P1) |
| 76 | the same meal, acted (i0067 P3–P5) | performed | fails (i0068 P1) |
| 78 | the apology as a model (i0102 P4, i0103 P2) | performed | not judged; Kawaguchi is not drawn (i0103 P4) |
| 79 | the lunch at the stall | told; the telling is inferred from Kawaguchi's words, HIGH | holds both (i0122 P2–P4) |
| 80 | the four inventions (i0137 P5) | told | not judged; the department head cuts in (i0137 P6) |

Two of each kind are judged. Against a rule stands V06 i0054 P3–P4, where a show of strength convinces Kusaka.

### V09 tests of the six standing claims

| Claim | For, in V09 | Best counterexample in V09 | Decision |
|---|---|---|---|
| HNL-C0003, dependable about the body; tells nobody that he misjudged him | acts on a wrong guess in 74 (i0034 P1–P3) and 75 (i0041 P1–P5, 「ようだな」, "it seems"); less clearly 73 (i0020 P3) and 79 (i0119 P5). Tells none of them | 「そうだったんですか」 ("So that was how it was", i0054 P2; probably his) comes near an admission. Right about others: 76 (i0067 P2, hedged), 77 (i0079 P3), 78 (i0098 P3, i0102 P2) | REVISE (HNL-R0047). Firm assertions: right 77 and 78, wrong 79; 74 is firm only through i0035 P3. For the side hypothesis moods stand at one wrong in three (74, 76, 78), persons at one right in two (77, 79): half of the persons are right, so that its condition of failure is met |
| HNL-C0004, general norms unasked only to juniors | none | two chapters with juniors and no norm to them (76, 78). i0102 P4 warns of this one case. The definition of a professional answers a question (i0104 P1–P4) | PRESERVE; ten of sixteen (HNL-R0048) |
| HNL-C0005, attachment on both sides of the marriage | 80: asked why, he stammers (i0138 P6) | a true excuse for the stove and an intention for the table, both before her question (i0138 P5–P6, i0128 P4–P6); 78: doing one's best for the family (i0104 P4) | PRESERVE. No indifference; the leeks are kept from her |
| HNL-C0010, how others see him | 74, a threat (i0031 P4, i0032 P4) | the good opinion that he courts in 74 is given (i0036 P2), but no printed thought had asked for it | PRESERVE; nineteen of eighty-one (HNL-R0049). Doubtful and not counted: 76 (i0067 P2, a judgement and a resolve), 80 (i0126 P6, i0137 P8, no word on how he looks), 81 (i0139 P3, no observer; i0154 P5, a caption) |
| HNL-C0015, the upshot and seldom the whole ground | NONE 73 (i0020 P6) and 74 (i0028 P1–P2, contrary to the thought); PART 75 (i0049 P2–P4), 78 (i0102 P2–i0103 P2), 79 (i0117 P1; NONE for the feeling, i0120 P2–P4) and, weakly, 77 (i0087 P5). A lack plain in 78 (i0103 P1), shown by a misreading in 74 and 81 | 80: FULL or PART to Kawaguchi (i0137 P5), PART and then nothing to Misae (i0138 P5–P6). 81: PART, generously FULL (i0151 P3–P4) | PRESERVE; fifty-four chapters (HNL-R0050). At most two of eight in full |
| HNL-C0017, someone elsewhere who counts on him | 80: the meeting (i0124 P2, i0137 P1–P2) | kept in mind: 77 (i0076 P5, i0081 P2, i0085 P3–P4, i0086 P2), 78 (i0093 P5, i0102 P2–P4), less clearly 74 (i0029 P3) | Condition of failure MET, two of three; REVISE (HNL-R0051) |

**HNL-C0015, admission.** 76 is not admitted, since nothing about the udon had been shown before he tells it; earlier volumes refused such cases for the same reason. The errand of 75 is no case for HNL-C0017, because the people whom it concerns sit at the table (i0049 P7–P8).

Questions about himself, by chapter, twenty-two in all: complete 32, 58, 76 (i0059 P2–P6) and 80 (i0137 P4–P5); incomplete 19, 29, 33, 57, 63, 71 and 74 (i0024 P4); evasive 3, 18, 31, 41, 47, 59, 69, 78 (i0103 P1–P2) and, to Misae, 80 (i0138 P6); false 66; left without an answer 67. The question of 77 (i0087 P2) is about the dish and is not counted, nor are the general question of 78 (i0104 P1) and the one about the taste in 81.

No reopening event of a closed claim occurs. HNL-C0012 gains two uses of one shocked face, for a missing word ending and a broken marriage (i0111 P9, i0121 P6).

### V09 tests of HNL-C0022 and HNL-C0023

| Claim and condition | Evidence in V09 | Result |
|---|---|---|
| HNL-C0022, first condition: three cases or more, half or more of the ended ones ended by looking alone | eight end, all by words, one of them by words and face together | NOT MET |
| HNL-C0022, second condition: half or more of those said to the mistaken person go on | eight are said to the mistaken person, and all end; only Haruka's fear outlives his words about childhood | NOT MET |
| HNL-C0023: three cases or more on each side, shares of mistakes less than a third apart | two purposes are judged, or three with the weak one of 77 | NOT TESTED |

| Chapter | Mistake or sign (HNL-C0022) | Locators | How it ends |
|---|---|---|---|
| 73 | Hiroshi takes the dish to be unknown to the two; weak, carried by a question | i0020 P3–P5 | said, by Kusaka |
| 74 | Hiroshi takes Shinagawa's face for anger | i0029 P7, i0034 P1–P2, i0035 P2–P3 | said, by Shinagawa, with a changed face; the sign is doubtful again at i0036 P5 |
| 74 | Shinagawa believes that they share a taste | i0028 P2, i0032 P5, i0036 P2 | lasts; made by Hiroshi's words |
| 75 | Hiroshi believes that the hosts know nothing | i0041 P1, i0054 P1 | said, by Ginga |
| 75 | The closed lid as the sign for "enough" | i0045 P3–P4, i0053 P5–P7 | understood; the word alone was not accepted |
| 76 | The two take him for an old hand; weak | i0057 P6, i0059 P6–P7 | said, by Hiroshi |
| 76 | Hiroshi believes that acting will please them more | i0067 P2, i0068 P1–P2 | said, by both, with their faces |
| 77 | The manager treats him as a willing listener; weak, conduct only | i0086 P6, i0087 P3–P5 | said, by Hiroshi |
| 79 | Two jerks of the chin as hints | i0118 P2–P5, i0121 P1–P3 | understood |
| 79 | Hiroshi believes that the keeper has suffered a sad loss | i0119 P4–P5, i0121 P5 | said, by the keeper; made by an unfinished sentence |
| 80 | Kawaguchi supposes a party; a question | i0137 P4–P5 | said, by Hiroshi |
| 81 | Haruka believes that he is after her | i0140 P3–P5, i0154 P2–P4 | lasts; confirmed for her by his words |
| 81 | Haruka takes his stare for confidence | i0152 P7–i0153 P3, P7–P8 | refuted for the reader; no reaction of hers is shown |

| Chapter | Who about whom (HNL-C0023) | Feeling or purpose | Locators | Result |
|---|---|---|---|---|
| 74 | Hiroshi about Shinagawa: angry | feeling | i0034 P1–P2, i0035 P2–P3 | WRONG |
| 74 | Shinagawa about Hiroshi: enjoys the heat | feeling | i0028 P2, i0031 P5, i0032 P5 | WRONG; TOLD, by him |
| 75 | Hiroshi about the hosts: cheerful | feeling | i0040 P4 | RIGHT |
| 76 | Hiroshi about the two: drawn in | feeling | i0067 P1–P2 | RIGHT; hedged |
| 78 | Hiroshi about Kawaguchi: tense | feeling | i0091 P2 | RIGHT; weak, since the occasion was known to him |
| 78 | Hiroshi about Kawaguchi: elated too far | feeling | i0102 P1–P2 | RIGHT |
| 81 | Haruka about Hiroshi: earnest before the samples | feeling | i0144 P6 | RIGHT |
| 81 | Haruka about Hiroshi: happy as a child | feeling | i0149 P5, i0150 P6 | RIGHT |
| 81 | Haruka about Hiroshi: sure of himself at the tops | feeling | i0153 P2 | WRONG; hedged |
| 81 | Haruka about Hiroshi: has made up his mind to something | purpose | i0140 P1, P4 | RIGHT; hedged |
| 81 | Haruka about Hiroshi: is after her | purpose | i0154 P3–P4 | WRONG |
| 77 | The manager about Hiroshi: glad to listen | purpose | i0086 P6, i0087 P3 | WRONG; weak, inferred from conduct |

Feelings, without TOLD: six right, two wrong. Purposes: one right, one wrong, with the weak row two wrong. Not admitted, fixed before the outcome was looked at: Ginga's knowledge of the cancellation (i0054 P1), since it concerns a fact taken from hints and no wish of a person present; the keeper's sad past (i0119 P5), since it is a fact of his life; Kawaguchi's party (i0137 P4), a question about something done; Hiroshi's guesses why Kawaguchi chose the dish (i0093 P5), since no page judges them; the manager's 「お客様 迷ってらっしゃいますか？」 ("Are you undecided, sir?", i0077 P1), an offer. The verdict turns on these decisions. With the weak row the claim would hold, two wrong of three against two of eight. With Ginga as well its condition of failure would be met, two of four against two of eight. V09 is therefore no support for it.

HNL-C0021 is not counted. New occasions with a ground that names the other person: 74, 「これが品川さんの好み」 ("this is Mr Shinagawa's taste", i0028 P1), beside fear for the business; 78, a possible wish of Kawaguchi's to talk (i0093 P4–P5).

### V09 revisions

| Revision | Claim | Date | Predecessor | Old formulation | Transition | New formulation | Horizon | Reason | Affected | Live alternative |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-R0047 | HNL-C0003 | 2026-12-29 | HNL-R0041 | the row of HNL-R0041 [above](#v08-revisions) | REVISE; two chapters added, the hypothesis dropped | Hiroshi's monologue is dependable about hunger, pain and delight. His firm assertions about other people were mostly wrong in V01 to V07 and right at least as often as wrong in V08 and V09, so that no general rule about them is stated. About food not yet tasted he is wrong about as often as right. In eight chapters he speaks or acts on a wrong guess about someone present (21, 28, 35, 36, 62, 65, 74, 75; less clearly 2, 31, 61, 73 and 79), and in none of them does he tell the person what he had got wrong | V01 to V09 | the test row; `V09/C-14`. That he is right about moods and wrong about who somebody is, a hypothesis of HNL-R0041, is given up | HNL-C0022; HNL-K-0052, HNL-K-0053, HNL-K-0056 | Pages test a guess mainly in order to refute it, and other people misread as well |
| HNL-R0048 | HNL-C0004 | 2026-12-29 | HNL-R0042 | the row of HNL-R0042 [above](#v08-revisions) | PRESERVE; totals and horizon | Of his own accord Hiroshi voices a general norm only downwards, to juniors at work: in ten of the sixteen chapters with a junior in extended company (7, 20, 32, 33, 36, 37, 41, 45, 58, 72; not in 13, 21, 47, 69, 76 and 78). To others he has stated one only when dared or asked: to a superior in 69 and, less clearly, to a client in 68 and an unseen questioner in 78. To staff, strangers and his family he states none in eighty-one chapters. The boy at home hears blunt replies and reproofs. With staff he is brief and polite | V01 to V09 | 76 and 78 without a norm | HNL-D-0085 | Ordinary manners between ranks |
| HNL-R0049 | HNL-C0010 | 2026-12-29 | HNL-R0043 | the row of HNL-R0043 [above](#v08-revisions) | PRESERVE; totals and horizon | How other people see him enters Hiroshi's thoughts in nineteen of eighty-one chapters, twelve times as a threat (1, 3, 7, 8, 13, 19, 23, 25, 44, 48, 65, 74) and seven times as a hope (2, 6, 21, 35, 36, 43, 63). It is no constant of a volume: V02, V06, V07, V08 and V09 have one case each. Where a thought asks recognition of a particular person, that person has not given it by the end of the chapter (2, 21, 35, 36, 63). Recognition that he did not look for comes in 26, 33, 35, 36, 43, 48, 61, 65, 67, 68 and 79, not always to his knowledge | V01 to V09 | one firm case by the practice of V07 and V08; `V09/C-12`, `V09/C-24` | HNL-K-0052 | Comic self-consciousness |
| HNL-R0050 | HNL-C0015 | 2026-12-29 | HNL-R0044 | the row of HNL-R0044 [above](#v08-revisions) | PRESERVE; totals and horizon | When Hiroshi says something to another person that a printed thought or panel has prepared, he usually gives the upshot, a pleasure, a wish, a decision, praise or an excuse, and seldom the whole of what led him to it. Of fifty-four such chapters (forty-three without eleven weak ones) he gives the whole ground in two to five, part of it in twenty-one to thirty-one and none in twenty-one to twenty-eight. In seventeen, at most twenty-eight, the other person's reply, question or thought shows that something is missing | V01 to V09 | eight chapters; `V09/C-11`, `V09/C-25`, `V09/C-49` | HNL-Q0009; HNL-K-0051 to HNL-K-0058 | The format; the closing joke; ordinary reserve |
| HNL-R0051 | HNL-C0017 | 2026-12-29 | none; row in force since V05 | the row of HNL-C0017 [above](#claims-tested-in-every-volume) | REVISE; the claim no longer favours forgetting | While a lunch absorbs Hiroshi, someone elsewhere who counts on him can go out of his mind (4, 19, 26, 80; less clearly 40 and 41). At least as often he keeps the person or duty in mind over the lunch, before, during or after the food (15, 24, 33, 77, 78; less clearly 27 and 74). Once a call, a message or a thought of his own recalls the person, he acts at once in 4, 19, 26, 41 and 80; 40 ends before any answer | V01 to V09 | `V09/C-10`: by the printed rule a client or a meeting that waits is a case, and 24 had been counted so | HNL-C0024 | The telephone is a stock device |
| HNL-R0052 | HNL-C0022 | 2026-12-29 | HNL-R0046 | the row of HNL-R0046 [above](#v08-revisions) | STRENGTHEN; horizon | In V07 to V09 people misjudge one another while they go by a look, a sign or what they take for granted, and the mistake mostly ends when somebody says the thing itself. Where nobody says it, it lasts to the end of the chapter, with four exceptions: Hiroshi sees for himself (62), a laughing face, a gesture and a tone free him of a fear (65), he overhears words not meant for him (70), and a stare misread comes true (72) | V07 to V09 | `V09/C-13`: eight ended, all with words; two lasting | HNL-C0023 | The form of the comedy, which needs errors and somebody to clear them up |

Status after V09. HNL-C0017: PROVISIONAL; LOW to MODERATE. HNL-C0022: PROVISIONAL; MODERATE for V07 to V09, LOW beyond. HNL-C0023: PROVISIONAL, as after V08; V09 decides nothing. HNL-C0024: PROVISIONAL. The other claims keep status and confidence.

Falsifiers from V10. For HNL-C0017: a volume with at least three such chapters in which he forgets the person in most of them; or, once reminded, he puts the matter off in order to go on enjoying his lunch. That Hiroshi knew of the matter, or thought of it, before the food does not make it kept in mind when a later panel gives a sign that it had left him: a word for forgetting (19, V03 i0016 P6), a cry or start at the reminder (4, V01 i0068 P5; 80, i0137 P2, by inference), or words with which he calls himself back to it (26, V03 i0135 P4). Without such a sign, a thought of it before, during or after the food counts as kept in mind. For HNL-C0003 the clause on the dropped hypothesis lapses. The others stand as printed.

### V09 questions

Only answers that gain or lose are entered. The other open questions stand unchanged.

| Question | What V09 adds | Disposition |
|---|---|---|
| HNL-Q0004, the working day around the meal | 77 fits a lunch between two appointments (i0073 P3, i0087 P6); 78 follows a failed apology to the lost deal (i0103 P4, i0104 P5); 75 delivers a cancellation (i0054 P1); 80 is a day of telework with a meeting (i0124 P1–P2, i0137) | OPEN. In none does the meal cause the result; the plans of 75 come after the plain word |
| HNL-Q0006, a stated standard that returns by name | 75: 「秘技 高速食い!!」 ("secret technique, high-speed eating!!", i0053 P1), a skill and not a rule | OPEN. Unchanged |
| HNL-Q0008, appetite supplied by others | Another person causes the lunch in 74, 75, 78, 79 and 80 and settles the dish in 74, 75, 77, 78 and 80. His own mood starts 73 and 81, an occasion 76 and 77 | OPEN. Both lists gain five chapters |
| HNL-Q0009, which ground he gives when he speaks or is asked | complete answers in 76 and 80, both to juniors; a pleasure told freely to Haruka (81); to clients and Misae little or nothing | OPEN. "Part" keeps the lead. The juniors get the fullest answers |
| HNL-Q0010, credit to those who cook and serve | The stall keeper hears exact praise (i0117 P1), Haruka that the meal took him back (i0151 P3). The truck manager asks and is not told (i0087 P2–P5). Misae's salad is named and not thanked for (i0136 P2) | OPEN. 79 and 81 join the list of heard praise |
| HNL-Q0011, voice of the captions | The specialist's verdict: a balloon is nearly always settled by a sign; the plain ruled box is no sign of a narrator, and it is settled only where it contains a word for Hiroshi. オレ ("I"): i0022 P4, i0124 P4. ひろし: i0070 P5, i0087 P6, i0088 P5, i0138 P6, i0154 P5. Nobody: i0036 P5, i0054 P5, i0122 P5. 78 has double frames of their own and a questioner who is answered (i0104 P1–P3) | OPEN for the boxes without a name. Two voices rather than one at two distances: MODERATE. 80 contains both, as 72 did. The voice of 78 is a reporter in the story: HIGH for the question, MODERATE for the rest |
| HNL-Q0014, eating alone | 81 is entered alone and becomes a game for two; 80 is eaten alone at home | OPEN. Unchanged |
| HNL-Q0015, promises and unfinished matters | The errand of 72 returns in 78, with the same client and the same junior (i0090 P4–P5). New: the talks with Shinagawa (i0036 P2), the ideas demanded in 80 (i0137 P7), the scolding of 78 (i0104 P5) | OPEN |
| HNL-Q0016, what has changed on each side | Haruka: the pity of 71 is gone, the dread is back, with a moment of fondness (i0140 P5, i0148 P7). Kawaguchi: Hiroshi takes over the apology and names himself as the cause of the mood. Kusaka: first printed thought and a memory of her own | OPEN |
| HNL-Q0017, whether he takes in what he is told | He uses the waitress's account of the uncut noodles at once (i0014 P6) and tastes what the keeper has claimed (i0116 P1–P2). The song (73) and the wife's absence (79) he does not take in | OPEN. Gains again for how a thing is made |

### V09 predictions

No forecast was open in V09 and none is frozen for V10. HNL-C0024 and its strongest rival, excess, would part over a person who is absorbed without doing anything too much and still costs somebody something; the forgotten things of 77 come near it, beside a talk that is too long by the manager's own word, and nothing known makes such an event likely in the next volume. For the other claims the reason given after V08 stands.

## V10 records

Witness for bare locators in this section: HNL-JP-V10-W01. Locators of other volumes are written out. Dispositions are in the [V10 checkpoint](checkpoints/HNL_V10_CHECKPOINT.md), arguments in the [V10 deep reading](readings/HNL_V10_DEEP_READING.md). The semantic checkpoint after V10 has reviewed every row of this section; its records stand [below](#semantic-checkpoint-records-after-v10).

### V10 new claim

The draft held that what Hiroshi says to other people moves them where it meets something they already had in mind, and that what they then do is their own idea. It fits 87 alone. Kawaguchi is moved in 84 by another man's story, in 90 he does what the promise allows, and in 85 the argument is new to Sakurai (`V10/C-01` to `V10/C-05`, `V10/C-25`). It also repeats, without naming it, the withdrawn draft of V08, that help given over a lunch works and goes its own way ([above](#v08-new-claim)). It is withdrawn without a row. The claim that follows was held in reserve by the draft, and a reviewer found it better grounded. Its rule was written after the nine chapters had been read, so that only a later volume can test it. The closure review tested the wording, the rule, the rows and the falsifier on the pages and narrowed them (`V10/C-80` to `V10/C-86`).

| Claim | Proposition | Domain | Unit; horizon | Label; confidence | Warrant and locators | Counterevidence | Strongest alternative | Falsifier | Reading | Status; latest revision |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-C0025 | In five of the nine chapters of V10 a lunch makes a difference to somebody's work: it delays and then saves a report in 82, shortens the way to a client in 83, sets Kawaguchi applying for another post in 84, leads to a new product in 85 and brings a crowd to a stall in 87. In 82 the dish starts this, in 83 and 84 the person who serves, in 85 and 87 Hiroshi himself, by what he says. In three of the five the work is somebody else's, and none of these lunches was arranged for that | CONTEXT, RELATIONSHIP | V10; volume end | INFERENCE; MODERATE for V10, LOW beyond it | the [cases below](#cases-of-hnl-c0025); Sakurai's own words, 「野原さんのおかげです」 ("it is thanks to you, Nohara-san", i0070 P3) | 86 changes nobody's work. 88, 89 and 90 are weak: the man at the till calls the praise an encouragement (i0121 P6), the chairman wanted the firm's support before the meal (i0131 P2), and Haruka's target is met by the sale of food (i0154 P3). 82: he forgets over a book, and the desk may lie on his way back. 85: she had thought of new flavours before (i0056 P4), and the month is not shown | Form: a closing page needs a result, and work supplies one in an office worker's life. It accounts for 82 and 83, less well for changes in other people's work. Second: people act on their own needs and on the standing of the speaker. It fits 84 and largely 87. Between them the two leave only 85, where i0070 P3 speaks for the lunch | From V11: a volume in which fewer than three chapters show such a change; or in which at least half of the changes shown are brought about by the food or the hour alone; or in which at least half of them fall on Hiroshi's own work only | [section 4](readings/HNL_V10_DEEP_READING.md#4-thesis-what-lunch-does-to-work) | PROVISIONAL |

**Relation to older claims.** HNL-C0024 concerns what another person loses by somebody's absorption, HNL-C0022 and HNL-C0023 concern beliefs, HNL-C0017 concerns the person who waits elsewhere. HNL-C0025 concerns tasks, posts, products and trade. It answers a part of HNL-Q0004.

#### Cases of HNL-C0025

**Rule of admission.** Every chapter of the volume is looked at, so that nothing is selected. CHANGE: after the order a later panel shows or states that a task, a business journey, a post, a product or the trade of a particular person is begun, helped, hindered, altered or put at risk, and the pages show what brings it about, namely something eaten, heard, said, given or arranged at the lunch or by a person met at it. A mere possibility is no change. WEAK: it is stated only in polite words, was settled before the lunch, or consists only in the sale of food. NONE: nothing of the kind is shown. Two further codes are given for a CHANGE. SOURCE: FOOD, when the dish or the hour brings it about, or PERSON. WHOSE: HIROSHI or OTHER.

| Chapter | Code | Whose work, and what changes | What brings it about | Locators | Limit |
|---|---|---|---|---|---|
| 82 | CHANGE | HIROSHI: the report is first forgotten, then finished in time | FOOD: curiosity about the country of the dish leads him to the research desk | i0016 P2–P6, i0018 P6, i0019 P2–P6 | he forgets it over a book, after the meal |
| 83 | CHANGE | HIROSHI: a lift spares him the rest of the way to the client | PERSON: the hostess, who asks a guest | i0036 P2–P4 | small; the visit would have taken place |
| 84 | CHANGE | OTHER: Kawaguchi applies for another post in front of his superior, is refused and stays | PERSON: the owner's story and his list of guests | i0044 P4–P5, i0047 P2–P5, i0052 P5–P6, i0053 P3, i0054 P1–P6 | how far he meant it is open |
| 85 | CHANGE | OTHER: Sakurai's works makes a new sweet | PERSON, with FOOD: the guest's argument and the flavour of the bowl | i0068 P3–i0069 P1, i0070 P1–P3 | the month between is not shown |
| 86 | NONE | the dinner at home is no work of the kind | | i0087 P4–i0088 P5 | |
| 87 | CHANGE | OTHER: the stall draws a crowd and is said to sell | PERSON: Hiroshi's contradiction restores the wearer's spirits | i0103 P1–P3, i0104 P2–P6 | the idea is the wearer's own; the sales are hearsay |
| 88 | WEAK | the man at the till calls the praise an encouragement | Hiroshi's praise of the show | i0121 P5–P6 | a polite formula; behind the leaf one brother would like to close for the day (i0122 P3) |
| 89 | WEAK | the chairman trusts Hiroshi's character as well | the shared meal | i0131 P2, i0138 P5 | the wish for support is older than the lunch |
| 90 | WEAK | Haruka reaches her sales target | the sale of food | i0154 P3 | |

Five of nine CHANGE; one of the five by FOOD, four by PERSON, of which 85 has both; two on Hiroshi's own work, three on that of others. The older volumes have not been coded by this rule. By accepted readings 67 (V08 i0069 P4) and 72 (V08 i0154 P2–P5) are earlier cases and 68 perhaps (V08 i0088 P1, P6); 74 is weak, since the trust is stated in polite words (V09 i0036 P2). The row of V09 on HNL-Q0004 says that in none of its chapters the meal causes the result.

### V10 tests of the six standing claims

| Claim | For, in V10 | Best counterexample in V10 | Decision |
|---|---|---|---|
| HNL-C0003, dependable about the body; tells nobody that he misjudged him | acts on a wrong guess in 82 (i0020 P4–P6), 86 (i0075 P5), 88 (i0121 P5) and 89 (i0132 P5–P7, i0134 P5); less clearly 83 (i0033 P8). Tells none of them | 89: the cook makes it easy (i0138 P3–P5), and he keeps silent. Right about others: 85 (i0060 P3, i0065 P6), 87 (i0101 P2) | REVISE (HNL-R0053). Firm: wrong 82, 84 (i0053 P2), 86, 88, 89, 90 (i0145 P7); right 85, 87. Untasted food: wrong 83, 86, 89, half 84, right 83 and, politely, 89 |
| HNL-C0004, general norms unasked only to juniors | 84, to Kawaguchi (i0043 P3) | 85, to Sakurai, unasked and undared: 「伝統の味を守るのも大事です」 ("It is important to protect a traditional taste, too", i0069 P1). 90: a junior and no norm | Condition of failure MET; REVISE (HNL-R0054) |
| HNL-C0005, attachment on both sides of the marriage | 86: the wish to share, the dinner, the praise (i0087 P4–P5, i0088 P2); weakly 87, a thought without a purchase (i0090 P3) | her question of 86 concerns the dish and not what has moved him (i0088 P3); it is no case for the last clause | PRESERVE; the list of unanswered questions gains nothing |
| HNL-C0010, how others see him | none firm; 84 weak (i0045 P4, 「見せて」 ("showing") may be idiom) | the first volume without a case. Unsought recognition in 82 (i0020 P2), 85 (i0070 P3), 86 (i0088 P2) and 89 (i0138 P5) | PRESERVE; nineteen of ninety (HNL-R0055). The show, not he, is praised in 88 |
| HNL-C0015, the upshot and seldom the whole ground | NONE 82 (i0020 P6), 83 (i0033 P8), 86 (i0088 P4), 89 (i0134 P4, i0137 P2). PART 84, 85, 87, 88, 90. A lack plain in 82 (i0020 P6) and 86 (i0088 P3) | single remarks with their whole ground: 84 (i0042 P3–P4), 87 (i0092 P2), 90 (i0151 P5, i0152 P3, P5) | PRESERVE; sixty-three chapters (HNL-R0056). None firmly in full; 90 perhaps |
| HNL-C0017, someone elsewhere who counts on him | 82, less clearly: the report, over a book after the meal; recalled by his own look at the watch, he acts at once (i0018 P5–i0019 P3) | kept in mind, less clearly: 83 (i0036 P2) and 84 (i0046 P3) | PRESERVE; one of three forgotten (HNL-R0057) |

**HNL-C0015, values.** A chapter takes the value of the item on which its turn or its close rests; single remarks beside it are named and do not set it. 82 is NONE to the client and PART to the librarian (i0016 P6). 83 is NONE on leaving; the hostess answers with a ground of her own (i0034 P1), which is counted as a possible lack. 84 is PART, because 「そうしてくれ」 ("Please do", i0054 P6) tells the wish and not what he admires (P3); that he pardons Kawaguchi is not told (i0045 P4). 85 is PART: he tells his regret and not the weight of the errand (i0056 P1, P5), and the speech says that the dish felt new and not what in it did (i0066 P3, i0068 P3). 86 is NONE to Misae and PART to the cooks (i0087 P2). 87 is PART for Yamaguchi (i0102 P5–i0103 P1) and NONE for the taste (i0100 P2). 88 is PART, since the pity stays unsaid (i0121 P4–P5). 89 is NONE for the refusal and the remark on Italy; the start of the chairman (i0137 P3) is counted as a possible lack. 90 is entered as PART by the answer about the taste (i0150 P1, P4), and is NONE for the price (i0143 P5). By the rule the quarrel over the number, on which the chapter turns, would make it FULL (i0152 P3, P5); the limits in HNL-R0056 allow for both. None of the nine is weak.

Questions about himself, by chapter, twenty-six in all: complete 32, 58, 76, 80 and 83 (i0036 P2); incomplete 19, 29, 33, 57, 63, 71, 74; evasive 3, 18, 31, 41, 47, 59, 69, 78 and, to Misae, 80; false 66; left without an answer 67, 83 twice (i0026 P6, i0036 P5) and 85 (i0058 P7). Not counted, because it asks him to confirm a promise: 90 (i0140 P2, i0152 P6). Not counted, because they are about the food: 85, 86, 87, 89 and 90.

No reopening event of a closed claim occurs. The coffee shop of 86 is that of 6 and 18, and the cup and the memory of HNL-C0014 play no part in it.

### V10 tests of HNL-C0022, HNL-C0023 and HNL-C0024

| Claim and condition | Evidence in V10 | Result |
|---|---|---|
| HNL-C0022, first condition: three cases or more, half or more of the ended ones ended by looking alone | seven end; five by words, one by words, face and light together, one by light alone | NOT MET |
| HNL-C0022, second condition: half or more of those said to the mistaken person go on | five are said to the mistaken person; at most one goes on (90, i0152 P6) | NOT MET |
| HNL-C0023: three cases or more on each side, shares of mistakes less than a third apart | four purposes are firmly judged, all wrong; no feeling is firm | NOT TESTED |
| HNL-C0024, first condition: three cases or more, half or more cost nobody else anything | four of five cost nobody else anything | MET |
| HNL-C0024, second condition: half or more of those shown coming to themselves do so with nothing from outside | one of three, in 85 | NOT MET |

| Chapter | Mistake or sign (HNL-C0022) | Locators | How it ends |
|---|---|---|---|
| 82 | Hiroshi takes the client for a man from the country Georgia and addresses him in English | i0020 P4–P7 | said, by the client |
| 83 | The guests seem eerie; doubtful, since he knows the cause from the start | i0027 P3, i0034 P3–i0035 P1 | light alone; an exception |
| 83 | The hostess seems threatening; doubtful for the same reason | i0026 P1, i0034 P1–P2, i0035 P3–P4 | light, face, tray and words together |
| 84 | Hiroshi believes that Kawaguchi will make a sales pitch | i0053 P2–P3 | words meant for the executive, which he overhears; an exception |
| 86 | Hiroshi takes the owner for deaf, then forgetful; one belief | i0075 P5–P8 | said, by the owner and a voice, very probably Sofia's |
| 86 | Hiroshi takes Sofia for an employee | i0076 P2–P3 | said, by Sofia |
| 89 | Hiroshi takes the chairman and his men for gangsters; the bad mood, the pistol and the burial feed one belief | i0125 P4–i0138 P3 | said, by the cook |
| 88 | Hiroshi believes that one man runs the house | i0110 P4–i0122 P5 | lasts; the brothers say it among themselves (i0122 P2) |
| 90 | Haruka believes that he has traced her | i0144 P5 | lasts |
| 90 | Haruka believes that he has sent Kawaguchi | i0154 P3 | lasts |
| 90 | Hiroshi takes Kawaguchi's order for a connoisseur's pose | i0145 P7 | lasts |
| 90 | Hiroshi suspects greed; half right | i0152 P5–i0153 P2 | denied to him, truly of the greed and falsely of the forcing; what he then believes is not shown |

Not admitted: the wearer of 87 on people in Tokyo (only Hiroshi's reservation touches it, i0103 P1); 「非公認なのかーい！」 ("So it's unofficial!", i0102 P3), since no belief had been printed before; the chairman's 「ここは私の顔を立てて」 ("let me keep face here", i0134 P4), a formula that prints no belief about the ground of the refusal; Haruka, who is told that the food was delicious (i0153 P3); and mistakes about dishes and things.

| Chapter | Who about whom (HNL-C0023) | Feeling or purpose | Locators | Result |
|---|---|---|---|---|
| 84 | Hiroshi about Kawaguchi: satisfied | feeling | i0051 P6 | RIGHT; hedged |
| 87 | Hiroshi about the wearer: in a bad temper | feeling | i0101 P2 | RIGHT; weak, since his words nearly say it (P1) |
| 89 | Hiroshi about the chairman: displeased | feeling | i0137 P4 | WRONG; a question |
| 90 | Hiroshi about Kawaguchi: forces himself to eat | state | i0152 P5, i0153 P2 | RIGHT; a question |
| 84 | Hiroshi about Kawaguchi: motivated for the firm, about to sell; one chain | purpose | i0052 P6–i0053 P3 | WRONG |
| 86 | Hiroshi about Sofia: explains in order to fill the time | purpose | i0082 P5 | not decided by the page |
| 87 | Hiroshi about the mascot: makes its appeal in earnest | purpose | i0091 P1, i0101 P3 | RIGHT; weak |
| 88 | Hiroshi about the man: the announcement covers the changing | purpose | i0119 P5 | not decided by the page |
| 89 | Hiroshi about the chairman: means to have him buried | purpose | i0137 P6 | WRONG |
| 90 | Haruka about Hiroshi: has traced her | purpose | i0144 P5 | WRONG |
| 90 | Haruka about Hiroshi: perhaps nothing strange today | purpose | i0145 P1 | RIGHT; hedged |
| 90 | Hiroshi about Kawaguchi: plays the connoisseur | purpose | i0145 P7 | WRONG; MODERATE |
| 90 | Haruka about Hiroshi: has sent Kawaguchi | purpose | i0154 P3 | WRONG |
| 90 | Hiroshi about Kawaguchi: eats out of greed | purpose | i0152 P5 | WRONG; a question |

Four outcomes are possible. The firm rows alone have no feeling, and nothing is tested. Counted whole, six of eight purposes and one of four feelings are wrong, and the claim would hold. Without the questions about eating, five of seven purposes and one of three feelings are wrong, and it would hold as well. If then the guess of 86 is taken as right, five of eight stand against one of three, and the condition of failure would be met. The outcome turns on single rows, and V10 is no support for the claim (`V10/C-08`, `V10/C-26`, `V10/C-89`).

| Chapter | Who, with what (HNL-C0024) | Locators | Cost to another person | What brings him to himself |
|---|---|---|---|---|
| 84 | Kawaguchi, with his applications; weak | i0052 P4–i0054 P2 | COST: guests are disturbed, Hiroshi is left aghast | CALLED, by the refusals |
| 85 | Hiroshi, with his speech | i0067 P5–i0069 P4 | NO_COST; she thanks him (i0070 P3) | BY_HIMSELF, unless the silent table counts as a signal (i0069 P3) |
| 86 | Sofia and the owner, with the lesson | i0079 P1–i0082 P4 | NO_COST: the dish comes hot (i0083 P2) | NOT_SHOWN; she keeps returning to the guest |
| 86 | Hiroshi, with the dinner | i0087 P7–i0088 P5 | NO_COST: the family praises it (i0088 P2) | CALLED, by Misae's question |
| 87 | The wearer, with his show | i0103 P3–i0104 P6 | NO_COST; that Hiroshi's lunch is broken off belongs to the unzipping before it (i0100 P1–P5) | NOT_SHOWN |

Not admitted: Hiroshi over the book (82), a reader; the hostess with her cards (83), held for one panel; the owner with his tale (84), who asks leave and stops when the food is ready; the drill and the tricks of 88, which are a part played for a paying guest; the chairman (89), who is not shown making anything; Kawaguchi over the sandwiches (90), who takes and does not make.

HNL-C0021 is not counted. The one new printed ground for silence, 「心の広さを見せて許してやろう」 ("I'll show breadth of mind and forgive him", i0045 P4), names his own image and is no support for it.

### V10 revisions

| Revision | Claim | Date | Predecessor | Old formulation | Transition | New formulation | Horizon | Reason | Affected | Live alternative |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-R0053 | HNL-C0003 | 2026-12-29 | HNL-R0047 | the row of HNL-R0047 [above](#v09-revisions) | REVISE; four chapters added, one clause on V10 | Hiroshi's monologue is dependable about hunger, pain and delight. His firm assertions about other people were mostly wrong in V01 to V07, right at least as often as wrong in V08 and V09, and wrong in six of eight cases in V10, so that no general rule about them is stated. About food not yet tasted he is wrong about as often as right. In twelve chapters he speaks or acts on a wrong guess about someone present (21, 28, 35, 36, 62, 65, 74, 75, 82, 86, 88, 89; less clearly 2, 31, 61, 73, 79 and 83), and in none of them does he tell the person what he had got wrong | V01 to V10 | the test row; `V10/C-09` | HNL-C0022; HNL-K-0062, HNL-K-0065, HNL-K-0066 | Pages test a guess mainly in order to refute it, and other people misread as well |
| HNL-R0054 | HNL-C0004 | 2026-12-29 | HNL-R0048 | the row of HNL-R0048 [above](#v09-revisions) | REVISE; "only" becomes "mostly" | Of his own accord Hiroshi voices a general norm mostly downwards, to juniors at work: in eleven of the eighteen chapters with a junior in extended company (7, 20, 32, 33, 36, 37, 41, 45, 58, 72, 84; not in 13, 21, 47, 69, 76, 78 and 90). To others he has volunteered one once, in 85, to the head of another firm whom he treats as a client, and he apologises for his talk. When dared or asked he has stated one to a superior in 69 and, less clearly, to a client in 68 and an unseen questioner in 78. To staff, strangers and his family he states none in ninety chapters. The boy at home hears blunt replies and reproofs. With staff he is brief and polite | V01 to V10 | `V10/C-13`; i0069 P1, P4. "Every tradition is new at first" (i0068 P5) is a statement about traditions and no norm | HNL-K-0063, HNL-E-0104 | Ordinary manners between ranks; the parting guest of 85 has nothing more to lose |
| HNL-R0055 | HNL-C0010 | 2026-12-29 | HNL-R0049 | the row of HNL-R0049 [above](#v09-revisions) | PRESERVE; totals and horizon | How other people see him enters Hiroshi's thoughts in nineteen of ninety chapters, twelve times as a threat (1, 3, 7, 8, 13, 19, 23, 25, 44, 48, 65, 74) and seven times as a hope (2, 6, 21, 35, 36, 43, 63). It is no constant of a volume: V02, V06, V07, V08 and V09 have one case each and V10 has none. Where a thought asks recognition of a particular person, that person has not given it by the end of the chapter (2, 21, 35, 36, 63). Recognition that he did not look for comes in 26, 33, 35, 36, 43, 48, 61, 65, 67, 68, 79, 82, 85, 86 and 89, not always to his knowledge | V01 to V10 | no firm case; 84 refused (i0045 P4) | none | Comic self-consciousness |
| HNL-R0056 | HNL-C0015 | 2026-12-29 | HNL-R0050 | the row of HNL-R0050 [above](#v09-revisions) | PRESERVE; totals and horizon | When Hiroshi says something to another person that a printed thought or panel has prepared, he usually gives the upshot, a pleasure, a wish, a decision, praise or an excuse, and seldom the whole of what led him to it. Of sixty-three such chapters (fifty-two without eleven weak ones) he gives the whole ground in two to six, part of it in twenty-five to thirty-six and none in twenty-five to thirty-two. In nineteen, at most thirty-two, the other person's reply, question or thought shows that something is missing | V01 to V10 | nine chapters, a lack plain in 82 and 86, possible in 83 and 89; `V10/C-10`, `V10/C-28`, `V10/C-61`, `V10/C-90` | HNL-Q0009; HNL-K-0059 to HNL-K-0069 | The format; the closing joke; ordinary reserve |
| HNL-R0057 | HNL-C0017 | 2026-12-29 | HNL-R0051 | the row of HNL-R0051 [above](#v09-revisions) | PRESERVE; chapters and horizon | While a lunch absorbs Hiroshi, someone elsewhere who counts on him can go out of his mind (4, 19, 26, 80; less clearly 40, 41 and 82). At least as often he keeps the person or duty in mind over the lunch, before, during or after the food (15, 24, 33, 77, 78; less clearly 27, 74, 83 and 84). Once a call, a message or a thought of his own recalls the person, he acts at once in 4, 19, 26, 41, 80 and 82; 40 ends before any answer | V01 to V10 | `V10/C-14`: in 82 a book read after the meal absorbs him, and his own look at the watch recalls the report | HNL-C0025 | The telephone is a stock device |
| HNL-R0058 | HNL-C0022 | 2026-12-29 | HNL-R0052 | the row of HNL-R0052 [above](#v09-revisions) | STRENGTHEN; horizon, two exceptions added | In V07 to V10 people misjudge one another while they go by a look, a sign or what they take for granted, and the mistake mostly ends when somebody says the thing itself to the person who is mistaken. Where nobody says it to that person, it lasts to the end of the chapter, with six exceptions: Hiroshi sees for himself (62; less clearly 83, when the light returns), a laughing face, a gesture and a tone free him of a fear (65), he overhears words not meant for him (70, 84), and a stare misread comes true (72) | V07 to V10 | `V10/C-12`, `V10/C-46`: in 88 the thing is said, but not to him; `V10/C-29`, `V10/C-84`: in 90 a denial is partly untrue, and what he then believes is not shown | HNL-C0023 | The form of the comedy, which needs errors and somebody to clear them up |
| HNL-R0059 | HNL-C0024 | 2026-12-29 | none; row in force since V09 | the row of HNL-C0024 [above](#v09-new-claim) | DOWNGRADE; from an expectation for later volumes to a description of V09 | In V09 a person who is taken up with making or showing something loses sight of another person whom it concerns, and the other one pays for it (76, 77, 80; told and not shown in 79). In V10 the same absorption mostly costs nobody else anything (85, 86, 87). The sentence describes V09 and states no regularity | V09 | first condition of failure met at the first test, four of five without a cost; `V10/C-15`, `V10/C-30` | HNL-C0017 | Excess; comedy |

Status after V10. HNL-C0004: SUPPORTED; OBSERVATION HIGH, INFERENCE MODERATE as a tendency. HNL-C0022: PROVISIONAL; MODERATE for V07 to V10, LOW beyond. HNL-C0023: PROVISIONAL, as after V08; V09 and V10 decide nothing. HNL-C0024: PROVISIONAL as a description of V09, MODERATE; nothing is claimed beyond it, and it is not tested again unless the semantic checkpoint decides otherwise. HNL-C0025: PROVISIONAL. The other claims keep status and confidence.

Falsifiers from V11. For HNL-C0004: a volume in which he volunteers a general norm to other people in as many chapters as to juniors, with at least two such chapters; and, for the sentence on staff, strangers and family, one general norm volunteered to any of them. For HNL-C0025: as printed in its row. The others stand as printed. The semantic checkpoint after V10 may reword any of them.

### V10 questions

Only answers that gain or lose are entered. The other open questions stand unchanged.

| Question | What V10 adds | Disposition |
|---|---|---|
| HNL-Q0004, the working day around the meal | Work brings him near eight lunches; 86 mentions none. A business partner causes the meal itself in 85 and 89. The meal acts back on somebody's work in five chapters (HNL-C0025) | OPEN. Gains. 67 and 72 are earlier cases; the older volumes are still to be coded by the rule of HNL-C0025 |
| HNL-Q0006, a stated standard that returns by name | 84: 「新しい物に挑戦することは大切だぞ」 ("It's important to take on new things, you know", i0043 P3) repeats a maxim of 11 (V02 i0036 P4) without saying so | OPEN. The wording is close, and nothing marks it as already held |
| HNL-Q0008, appetite supplied by others | Another person causes the lunch in 85, 89 and 90 and settles the dish in 83, 85 and 89. A sign or a card starts 82 and 86, the hour 84 and 87, the end of work 88, a storm 83 | OPEN. Both lists gain three chapters |
| HNL-Q0009, which ground he gives when he speaks or is asked | He gives the most to Sakurai (i0068 P1–i0069 P3) and gives Kawaguchi single remarks with their ground (i0042 P3–P4, i0152 P3). Misae hears nothing of the forgotten sauce | OPEN. "Part" keeps the lead. In V09 the juniors had the fullest answers; here a business partner has |
| HNL-Q0010, credit to those who cook and serve | Heard, each time after a question: 83 (i0033 P2), 85 (i0067 P2–P3), 86 (i0087 P2) and, by the mascot, 87 (i0100 P2). In thought only in 84 (i0051 P7) and 88. The librarian is not named to the superior (i0020 P2) | OPEN. 83, 85, 86 and 87 join the list of heard praise |
| HNL-Q0011, voice of the captions | オレ ("I"): i0005 P2, i0007 P1, i0022 P4. ひろし: i0070 P5, i0122 P5, i0138 P5; that of 88 knows what Hiroshi does not. The boxes of 84 are the owner's tale | OPEN for the boxes without a name |
| HNL-Q0014, eating alone | In 87 a stranger joins him at the counter and breaks off his lunch without a complaint (i0100 P1–P8); in 86 he takes the pleasure home | OPEN. Unchanged |
| HNL-Q0015, promises and unfinished matters | 90 keeps a promise to Kawaguchi, filmed and dated. In V08 one to speak up for him was evaded (V08 i0092 P1–P3). 87 recalls the lunch with Akasaka, with a printed note (i0090 P4), and says nothing of the business. New: the terms of the event in 89, the sandwiches and the film in 90 | OPEN |
| HNL-Q0016, what has changed on each side | The owner of 6 and 18 has a wife, a new dish and an open kitchen, and Hiroshi guesses at decline (i0075 P5–P7, i0076 P3). Haruka has a new job, a sales target and a theory of how he finds her (i0144 P1–P5, i0154 P3). Kawaguchi tries to leave and stays (84), then wins a contract (90) | OPEN |
| HNL-Q0017, whether he takes in what he is told | He uses the cookery book (i0014 P3), Sakurai's history of the dish (i0068 P2) and the cook's instruction (i0116 P4). He misses the receptionist's sentence on the ninja of each room (i0110 P1) and forgets the sauce that he has repeated (i0087 P4, P7) | OPEN. Gains for how a thing is made |
| HNL-Q0018, what makes him say what his family is worth | 86: the taste of a dish makes him wish to share it, with no outsider's word (i0087 P4). He says nothing of what the family is worth | OPEN. A near case, not a counterexample |

### V10 predictions

No forecast was open in V10 and none is frozen for V11. HNL-C0025 and its strongest rival, the need of a closing page for a result, expect nearly the same chapters, and they part only over a change that falls on somebody else's work and is brought about by a person; nothing known makes such an event likely or unlikely in the next volume. For the other claims the reasons given after V08 and V09 stand.

## Semantic checkpoint records after V10

Wording in force, cases, questions and reasons are in the [semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#3-claims).

| Revision | Claim | Date | Predecessor | Old formulation | Transition | New formulation | Horizon | Reason | Affected | Live alternative |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-R0060 | HNL-C0003 | 2026-12-29 | HNL-R0053 | the row of HNL-R0053 [above](#v10-revisions) | REVISE; reduced to its last clause | When Hiroshi has taken somebody for something that he or she is not, or has misjudged what that person feels or intends, and finds it out, he does not tell that person that he was mistaken. Through V10 this happens with somebody whom he could tell in thirteen chapters (21, 28, 35, 36, 61, 65, 68, 74, 75, 82, 84, 86, 89; less clearly 31, 73, 79 and 83), and he says so in none. He does admit a fixed idea about food (32), that he had not read a paper to the end (41) and that he had failed to notice something that does the other person credit (61) | V01 to V10 | Whether he guesses right about people has no rule in ten volumes, nor has untasted food; both sentences become closed description. 61 is firm (V07 i0110 P3–P5); 68 and 84 are added; 62 and 88 fall out, since he never learns of the mistake | HNL-C0022, HNL-C0023, HNL-Q0009 | Politeness, and a comic page that ends on the shock |
| HNL-R0061 | HNL-C0004 | 2026-12-29 | HNL-R0054 | the row of HNL-R0054 [above](#v10-revisions) | PRESERVE; comparison base and the share of Kawaguchi added | Of his own accord Hiroshi voices a general norm mostly to juniors at work: in eleven of the eighteen chapters with a junior in extended company (7, 20, 32, 33, 36, 37, 41, 45, 58, 72, 84; not in 13, 21, 47, 69, 76, 78 and 90). In ten of the eleven the junior is Kawaguchi, the exception being Wakai in 36, so that rank and this one bond cannot be separated. In about seventeen chapters he spends a meal or a longer talk with somebody else (22, 47, 57, 61, 65, 68, 69, 70, 74, 75, 77, 79, 83, 85, 86, 87, 89), and he volunteers a norm in one of them, 85, where he excuses himself for his talk. Dared or asked, he states one in 69 and, less clearly, in 68 and 78. To staff, strangers and his family he states none | V01 to V10 | Eleven of eighteen against one of about seventeen | HNL-Q0009 | Ordinary manners between ranks |
| HNL-R0062 | HNL-C0005 | 2026-12-29 | HNL-R0032 | the row of HNL-R0032 in the [earlier ledger](HNL_CLAIM_REVISION_LEDGER.md#semantic-checkpoint-records-after-v05) | REVISE; last clause | The marriage shows attachment on both sides. Hiroshi lets Misae share what a lunch has woken in him, but not what woke it (6, 18, 45). When she asks what he is doing or what is the matter with him, he is not shown telling her the true reason: he stammers in 3 and 80, evades in 18, is not shown answering in 40, uses a word that she cannot follow in 29 and tells an untruth in 66 | V01 to V10 | "No answer that she could use" left the test to the reader; 66 and 80 are added | HNL-Q0009 | Messages and dinners are closing devices |
| HNL-R0063 | HNL-C0015 | 2026-12-29 | HNL-R0056 | the row of HNL-R0056 [above](#v10-revisions) | REVISE; limited to the aim of a meal or gift | When Hiroshi gives somebody food, or takes him or her to a meal, in order to change how that person feels or what that person thinks of him, he does not say so to that person: 21, 28, 61, 72 and 78, of which the last two are one situation told twice; less clearly 7, 10, 36 and 69. In 61 he gives another reason. What a meal is for he does say when it is a reward, a reprimand, a lesson, a promise or a dish to be shared (13, 20, 45, 86, 90) | V01 to V10 | The old standard decided the result in advance; five firm cases, three of them tested on the pages by the writer and two by the claims analyst | HNL-C0021, HNL-Q0009 | Tact, since a kindness announced is half spoiled; second, the form |
| HNL-R0064 | HNL-C0017 | 2026-12-29 | HNL-R0057 | the row of HNL-R0057 [above](#v10-revisions) | REVISE; reduced to the half that can fail | When something recalls to Hiroshi a person or a duty that has slipped his mind over a lunch or an outing, he turns to it at once and does not first draw out his pleasure (4, 26, 41, 64, 80 and 82; in 19 after emptying his bowl at full speed; 40 ends before any answer is shown). That he forgets, or that he keeps such things in mind, is no rule: both occur | V01 to V10 | He forgets and he remembers, so that this half says nothing; 64 is added | HNL-C0024 | The telephone as a stock closing device; it does not cover 64 and 82. Only 19 and 80 set the duty against food that is still before him, which is why the trait stays low |
| HNL-R0065 | HNL-C0010 | 2026-12-29 | HNL-R0055 | the row of HNL-R0055 [above](#v10-revisions) | PRESERVE as a description; closed | How other people see him: a threat in 1, 3, 7, 8, 13, 19, 23, 25, 44, 48, 65 and 74, a hope in 2, 6, 21, 35, 36, 43 and 63, nineteen of ninety chapters, fifteen of them in V01 to V05. Recognition that a thought asks of a particular person does not come (2, 21, 35, 36, 63); recognition that he did not look for comes in fifteen chapters | V01 to V10 | See [section 3.3 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#33-claims-closed-to-routine-testing) | none | as in the predecessor |
| HNL-R0066 | HNL-C0021 | 2026-12-29 | HNL-R0045 | the row of HNL-R0045 [above](#v08-revisions) | PRESERVE as a description; merged into HNL-C0015 | Merged into HNL-C0015. A printed ground of silence that names another person occurs in 47, 48, for a time in 58, and in 72 | V06 | See [section 3.3 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#33-claims-closed-to-routine-testing) | HNL-C0015 | as in the predecessor |
| HNL-R0067 | HNL-C0022 | 2026-12-29 | HNL-R0058 | the row of HNL-R0058 [above](#v10-revisions) | PRESERVE as a description; closed | Mistakes about people mostly end when somebody says the thing itself; wording of HNL-R0058 | V07 to V10 | See [section 3.3 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#33-claims-closed-to-routine-testing) | HNL-C0003 | as in the predecessor |
| HNL-R0068 | HNL-C0023 | 2026-12-29 | none; row of V08 | the row of HNL-C0023 [above](#v08-new-claim) | DOWNGRADE to a description of V08; closed | Moods seen, purposes missed | V08 | See [section 3.3 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#33-claims-closed-to-routine-testing) | HNL-C0003 | as in the predecessor |
| HNL-R0069 | HNL-C0024 | 2026-12-29 | HNL-R0059 | the row of HNL-R0059 [above](#v10-revisions) | PRESERVE as a description of V09; closed | Absorption that somebody else pays for | V09 | See [section 3.3 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#33-claims-closed-to-routine-testing) | HNL-C0017 | as in the predecessor |
| HNL-R0070 | HNL-C0025 | 2026-12-29 | none; row of V10 | the row of HNL-C0025 [above](#v10-new-claim) | DOWNGRADE to a description of V10; closed | A lunch that makes a difference to somebody's work | V10 | See [section 3.3 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#33-claims-closed-to-routine-testing) | HNL-Q0004 | as in the predecessor |
| HNL-R0071 | HNL-C0001 | 2026-12-29 | HNL-R0025 | the row of HNL-R0025 in the [earlier ledger](HNL_CLAIM_REVISION_LEDGER.md#semantic-checkpoint-records-after-v05) | REVISE; stays closed | Through V10, Hiroshi gives reasons for his lunches, but no rule of conduct that he has stated at one lunch is mentioned at a later one as a rule that he already holds. Three rules come back as if they were new: to leave nothing (1, 12, 29), to take on what is new (11, 84), and that everyone may eat in his or her own way (20, 32, 35, 47, 72). The last he reaches three times against his first reaction, each time through Kawaguchi (20, 32, 72). What returns as his own is a title, a trick for eating quickly, tastes, a budget, places and people | V01 to V10 | Three rules return as if new; the third had been spread over four rows of the register | HNL-Q0006 | as in the predecessor |
| HNL-R0072 | HNL-C0013 | 2026-12-29 | HNL-R0026 | the row of HNL-R0026 in the [earlier ledger](HNL_CLAIM_REVISION_LEDGER.md#semantic-checkpoint-records-after-v05) | REVISE in horizon; stays closed | Through V10, a lunch of Hiroshi's mostly passes the test that he has named for it before ordering. Of sixty-eight chapters with such a test, seven miss it clearly (2, 19, 36, 38, 65, 68, 75). A sound reading of appetite, money, crowd, clock or place is not claimed as the cause. To this belongs the description of [section 7.3 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#73-what-a-lunch-is-meant-to-do) | V01 to V10 | Sixty-eight chapters with a named test, seven clear misses | HNL-C0025 | as in the predecessor |

| Question | Disposition | Issue in force, or reason |
|---|---|---|
| HNL-Q0009 | OPEN, main question, reworded | "When a kindness or a mistake of Hiroshi's concerns somebody who is present, does he say so, and what does that person make of it?" |
| HNL-Q0015 | OPEN, kept as a list for the closing synthesis | Do promises and unfinished matters return? Open are the soba shop, the seafood bowl, the family weekend and the slip of V02, a business with Akasaka (68), Shinagawa (74) and Ginga (75), the event of the shopping street (89), five sandwiches and a film (90). Kept: the promise of 90 |
| HNL-Q0016 | OPEN | When a person or a place returns, what has changed on each side, and does the later chapter presuppose the earlier one? |
| HNL-Q0011 | PARKED | Voice of the closing captions; bears on no claim about a person |
| HNL-Q0013 | PARKED | Standards framed by gender; no entry since V05 |
| HNL-Q0018 | PARKED | What makes him say what his family is worth; one near case in five volumes (86) |
| HNL-Q0004 | CLOSED as answered | Work surrounds most lunches; a lunch alters somebody's work firmly in fourteen chapters of ninety |
| HNL-Q0006 | CLOSED as a duplicate | Identical with the reopening event of HNL-C0001, which remains a watch |
| HNL-Q0008 | CLOSED as answered | Another person begins the lunch in sixteen chapters and settles the dish in nineteen ([section 7.2 of the semantic checkpoint after V10](checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md#72-who-begins-a-lunch)) |
| HNL-Q0010 | CLOSED as answered | Those who cook or serve hear praise or thanks beyond formula in 5, 22, 42, 43, 45, 62, 65, 67, 70, 71, 79, 81, 83, 85, 86 and 87; in V10 always after a question |
| HNL-Q0014 | CLOSED as answered | Neither lack nor choice as a rule: solitude is welcome in 28 and 47, company is sought when he has something to give |
| HNL-Q0017 | CLOSED as answered in part | He takes in at once how a thing is made (57, 67, 70, 73, 85), late or not at all what concerns a person (21, 62, 79) |

## Safeguards

A form, food or principle inference names the witness and links the ledger records plus the full argument. Comic exaggeration is not direct state or quality evidence, and monologue is self-presentation; keep alternatives. Parent-work, adaptation or outside restaurant knowledge cannot silently enter any claim.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, directionality, stated principles against conduct, and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.

## History

| History ID | Date | Operation | Result |
|---|---|---|---|
| HNL-CH-011 | 2026-12-28 | Opened at the semantic checkpoint after V05 | Schemas and state in force entered from the checkpoint; no record of V06 |
| HNL-CH-012 | 2026-12-28 | V06 entered | HNL-C0021 added (20 to 21 claims); HNL-R0033 to HNL-R0035; six test rows; dispositions of eight questions, still 18 with twelve open; HNL-PD0043 judged, 43 forecasts with none open |
| HNL-CH-013 | 2026-12-29 | V07 entered | HNL-C0022 added (21 to 22 claims); HNL-R0036 to HNL-R0040, of which HNL-R0040 limits the conduct of HNL-C0021 to V06; six test rows and the test of HNL-C0021; dispositions of nine questions, still 18 with twelve open; no forecast judged or frozen |
| HNL-CH-014 | 2026-12-29 | V08 entered | HNL-C0023 added (22 to 23 claims); HNL-R0041 to HNL-R0046, of which HNL-R0041 and HNL-R0042 narrow HNL-C0003 and HNL-C0004 after their conditions of failure were met, and HNL-R0045 ends the count for HNL-C0021; six test rows and the tests of HNL-C0021 and HNL-C0022; dispositions of nine questions, still 18 with twelve open; no forecast judged or frozen |
| HNL-CH-015 | 2026-12-29 | V09 entered | HNL-C0024 added (23 to 24 claims); HNL-R0047 to HNL-R0052, of which HNL-R0051 rewords HNL-C0017 after its condition of failure was met and HNL-R0047 drops a hypothesis of HNL-R0041; six test rows and the tests of HNL-C0022 and HNL-C0023; dispositions of ten questions, still 18 with twelve open; no forecast judged or frozen |
| HNL-CH-016 | 2026-12-29 | V10 entered; the ledger is not closed | HNL-C0025 added (24 to 25 claims), tested by the closure review; HNL-R0053 to HNL-R0059, of which HNL-R0054 rewords HNL-C0004 and HNL-R0059 limits HNL-C0024 to V09 after their conditions of failure were met; six test rows and the tests of HNL-C0022, HNL-C0023 and HNL-C0024; dispositions of eleven questions, still 18 with twelve open; no forecast judged or frozen |
| HNL-CH-017 | 2026-12-29 | Semantic checkpoint after V10; ledger closed | HNL-R0060 to HNL-R0072 added; claims in every volume six → five, closed twenty; questions open twelve → three, parked three; no ID, row or earlier wording removed |
