---
study_id: historical-ethical-agents
artifact_id: HEA-OWNER-DECISIONS
artifact_type: decision_requests
scope: OWNER_ONLY_DECISIONS
generation: HEA-V1
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
canonical_home: studies/historical-ethical-agents/governance/OWNER_DECISIONS.md
---

# Decisions for the owner

On 2 January 2027 the owner answered eight of the fourteen questions listed below. Five answers follow the recommendation, one goes further than it (D10), and two questions are put off. The other six are open: whether real people should receive PACTRIH scores at all, and five that matter only if they should. Nobody is scored.

**Answered on 2 January 2027**

| ID | Question | Recommended | Status | What follows |
| --- | --- | --- | --- | --- |
| D1 | Does the study get a folder and a branch of its own? | Yes | `ACCEPTED` | The names stay as they are |
| D4 | May the study be published on GitHub? | Yes | `ACCEPTED` | One draft PR. Corrections are pushed to it when they are finished |
| D5 | Are the character agents told to leave its folder alone? | Yes, before the study is merged | `ACCEPTED` | PR #1298 and PR #1311, both merged on 2 January 2027 ([D5](#d5-character-agents)) |
| D8 | Are the eight inherited rows labelled as having no recorded evidence? | Yes | `DEFERRED` | The rows stay as they are, without a label |
| D2, first part | May people be described in words on the seven questions, without scores? | Yes, two people first | `ACCEPTED` | Hitler and Ashoka are described first |
| D10 | Which copies of works in copyright may support a claim? | Keep the rule then in use | `DECIDED`, otherwise than recommended | Any copy open to everyone may support a claim that cites the work, books on private uploads included. Evidence given up under the older rule is back |
| D11 | May the dossiers be used to test other models, and will someone outside check them? | Yes to both | `DEFERRED` | No dossier may serve as a test case, and nobody outside is asked |
| D12 | Are all claims checked once more now? | No. Those of a person are checked before they are used | `ACCEPTED` | The claims on Hitler and Ashoka came first and have been tested |

**Only for scores**

| ID | Question | Recommended | Status |
| --- | --- | --- | --- |
| First | Should real people receive scores at all? | Decide after the first two readings in words | `OPEN` |
| D6 | Which text says what separates low, middle and high scores? | The shared PACTRIH rubric, once it is adopted | `OPEN` |
| D7 | How is a person scored who treated some groups well and others badly? | Good treatment of some does not make up for the rest | `OPEN` |
| D9 | When do lawful compulsion, harm that was allowed to happen, and a government's use of people count? | As the entry proposes | `OPEN` |
| D2, second part | Is the draft protocol for scores adopted? | Not yet | `OPEN` |
| D3 | May schemas, tools and atlas be changed to hold historical records? | When the scoring trials have passed | `OPEN` |

## Answered on 2 January 2027

The answer stands first in each section. Below it is the question as it was put to the owner.

### D1. Home and slug

**Answer:** yes.

**Recommended:** the folder `studies/historical-ethical-agents/` with a branch of the same name. A yes accepts the proposed registry entry in `.repository/study-registry.json`. Research without scores can then be merged without the rules for score releases. Another name would cost a renamed folder and a new path in the head of every file.

**Alternative:** a folder inside the PACTRIH study. It needs no registry entry. But the scheduled PACTRIH assessor works on that study's branch, and only one of the two could proceed at a time. The folder also could not have its own hold against scoring.

### D4. Publication

**Answer:** yes, for what is finished on the day of the push. Later additions, the readings in words above all, are pushed only when the owner has agreed to them.

**Added later the same day.** Corrections are pushed to the draft PR when they are finished. The readings in words still wait until the owner has read them.

**What a yes does.** The work is pushed to `studies/historical-ethical-agents` and offered as one draft PR, which only the owner can release for merging. The repository is public, so everybody can read the study from the moment of the push. It contains no score.

**For it.** The study exists on one machine only. On GitHub it is safe from loss, outside readers and the comparison of language models (D11) can open it, and the repository's full audit runs only there.

**Against it.** Publication cannot be undone. Real people are described, and no person has compared the dossiers with their sources. In a random test on 1 January 2027, 14 of 69 claims would have misled a reader. Every monograph was then read whole and corrected. In a second test, with other claims, it was still 8 of 69, and the study allows one in ten ([tests of the checks](TESTS_OF_THE_CHECKS.md#5-how-many-faults-are-left)). An owner who wants fewer faults first can say so in [D12](#d12-a-further-round-of-checks). Models trained later may have read the dossiers, which makes them weaker test cases for those models.

**Recommended:** yes. Every dossier says who made it, what the random tests found, and that nobody outside has checked it. An owner who wants a person to read some of it first can wait, and the work stays as it is in local commits. A yes covers what is finished on the day of the push. Later additions, the readings in words above all, are pushed only when the owner has agreed to them.

### D5. Character agents

**Answer:** yes. The line has stood on `main` since 2 January 2027 (PR #1298).

**Correction, 2 January 2027.** The next paragraph says that the hold keeps the PACTRIH assessor away. It keeps it from scoring anybody here. But the assessor also makes a list of files that nobody has assigned to a case yet, and 24 files of this study would have stood on it after the merge. A review of the draft PR found this, and a run of the assessor's own program confirmed it. PR #1311, merged the same day, closed the gap. The programs of all three character agents now leave out [studies of real people](../../../characters/README.md#real-people), and this is at present the only one.

The study's entry page carries a hold that keeps the PACTRIH assessor and the reconstruction evaluator away. It does not bind the character discovery agent, which searches `studies/` for characters. **Recommended:** one line in that agent's policy that excludes this folder, because its subjects are real people. It is a small PR of its own, and it has to be merged before the study. Without it the agent may enter real people in the character registry, and the entries would have to be withdrawn.

### D8. Inherited rows without evidence

**Answer:** put off. The rows stay on display as they are.

Lincoln, Amin, Hitler, Deng, Thatcher, Nasser, Johnson and Castro have scores on public display that record no evidence, period or reasons. **Recommended:** label them in the atlas, for example: "Inherited estimate. No evidence, period or reasons were recorded for these numbers." This decides nothing about future scores. A yes here also authorizes the small change to the atlas, which is part of D3.

A stronger step would leave the eight rows out of comparisons, map and clusters until they are reassessed. Other profiles would then move on the map, so it would need a release of its own.

### D2, first part: readings in words

**Answer:** yes, Hitler and Ashoka first. The owner reads both texts before anything else is described.

A *reading in words* describes a person without scores. Where one period of a life has the best evidence, as with Lincoln's presidency, it covers only that period. For each of the seven questions it says what the person did, to whom and under what pressure, what they had been told, where occasions differ or sources disagree, and what no record shows. It uses no word of level, praise or blame about the person, Hitler included, and ranks the person against nobody. It needs no scale and none of the decisions D3, D6, D7 and D9. The rules are in a short [procedure](../HISTORICAL_READING_PROCEDURE.md).

**What it is good for.** It shows on a few pages what the hundred or so claims of a dossier say on each question. Beside an inherited row it gives the evidence that the row lacks. It cannot show whether a number fits, because no text yet says what a number stands for (D6). Ten of the 23 people cannot receive scores under the draft protocol, because at least one of the seven questions has no evidence. For them a reading in words is the only possible result.

**How far it is tested.** It was [tried on one invented person](READING_DRY_RUN.md). A checker objected to three sentences in ten. The rules were repaired and the text was written again, and a new checker objected to one in ten. No real person has been described.

**Recommended:** yes, with two people first. Hitler has a long record, and the owner has asked about the row. Ashoka stands for those with questions that have no evidence. The owner may name two others. The session that directs this study has been told the values of Hitler's row, so it will prepare nothing for that text. The owner sees both readings before they are published and before any other is written. They stand in the dossiers; a place in the atlas needs a part of D3. The text takes about six model sessions for each person. Its claims are tested first, which takes about twelve more ([D12](#d12-a-further-round-of-checks)). That makes about 36 sessions for two people and about 410 for all 23.

### D10. Works in copyright

**Answer:** a book that a private person has put online may support a claim, as long as the claim cites it. This is the third option below, with the duty to cite added. The rule is in [Section 12 of the method](../HISTORICAL_RESEARCH_METHOD.md#12-source-access-storage-and-rights). Its conditions are the study's own: the copy is open to everyone and does not come from a shadow library (a site that exists to share books without leave); a copy from a library, a publisher or the holder of the rights comes first; a private scan is checked before it is used; and a privately uploaded book is cited with the name of the site and without a link.

**What follows.** The evidence on Nasser, Castro, Deng, Thatcher and Amin that had been moved, narrowed, taken out or left unused under the older rule is back. Each passage was read again first, and a reader who had not written the change tested it. This changed 93 claims, brought two back and added five on Amin. Six grades of certainty rose and none fell, but one of the two claims that returned is now graded weak and had been well supported before (NAS-C085). The record of Nasser had become milder without this evidence, and it no longer is. Books that were left unopened for the same reason may now be read too. That would be new research, and the [expansion plan](EXPANSION_PLAN.md#5-sources-that-would-add-most) lists the most useful ones.

**The question as it was put.** The study reads only what is open to everyone. Some open copies were put online by private people without a sign of permission.

| Option | Rule | Cost |
| --- | --- | --- |
| Stricter | No such copy is used, whether book, article or translation | More testimony would be lost, press articles included |
| **In use until then, recommended** | A book in copyright on a private upload supports no claim. An article is cited from its publisher where that copy is open. Otherwise a copy elsewhere may be cited, and the entry says so | Books and articles are treated differently. Several dossiers lost claims or audit findings, among them testimony from memoirs |
| **Looser, chosen by the owner** | Any public copy may be read, and the entry says what it is | Findings would rest on copies made without leave |

One exception can be reversed by itself. Jules Bloch's *Les inscriptions d'Asoka* (Paris 1950) stays, although the copy is a private upload, because Bloch died in 1953 and the French term has run out. It may still be protected elsewhere, and no claim rests on it alone. The record of changes still holds short quotations from copies that were given up, because it says what was removed. The rule is a working convention and not legal advice.

If the owner prefers the stricter rule, it should be chosen before D4. Afterwards claims would have to be taken out of dossiers that are already public. The [expansion plan](EXPANSION_PLAN.md) lists the books that would restore the most if they were borrowed or bought.

### D11. Later tests and outside readers

**Answer:** put off. Until the owner takes this up again, no dossier serves as a test case, and the files go on saying that no person has checked them.

**As test cases.** A planned study compares how families of language models apply the PACTRIH rubric, and it needs historical cases. **Recommended:** allow it to use the dossiers, always marked as exposed: all 23 people helped to shape the method, so none is a genuine unseen test. The [handoff](../CROSS_MODEL_HANDOFF.md) says what each can still test. Without a yes none may be used.

**Outside readers.** Language models of one family wrote every file and made every check, so they may share blind spots that no check of theirs can show. **Recommended:** let an outside reader whom the owner finds, a specialist or a model of another family, compare twenty central claims from each of the seven [tranches](../CURRENT_STATE_AND_CORPUS_MAP.md#tranches) with their sources, 140 in all. If the owner finds nobody, the files go on saying that no person has checked them.

### D12. A further round of checks

**Answer:** as recommended, the first option below.

In the second random test 8 of 69 claims would still have misled a reader. That is 12 in a hundred, and the study allows ten ([tests of the checks](TESTS_OF_THE_CHECKS.md#5-how-many-faults-are-left)). By the rule fixed beforehand the owner decides what comes next.

| Option | What is done | Cost |
| --- | --- | --- |
| **Check what is used, recommended** | The dossiers stay as they are, and each says what the tests found. Before a person is described in words or scored, two readers open, at its sources, each claim that will be used, and a third compares their notes | Nothing now. Later about twelve model sessions for each person |
| Check one kind of fault now | By a search for words, about 870 entries say that something is not recorded or not known. Each is compared with the sources that it names. Then a third sample is drawn | About 60 sessions, the third sample included. Only three of the eleven faults were of this kind, so the third sample could well fail too |
| Check every claim now | Two readers and a third go through all 2,462 claims in the same way. Then a third sample is drawn | About 290 sessions, the third sample included. The whole study so far took about 380 |
| Read every ledger whole once | One reader opens each claim at its sources, and another judges what is to be changed, as was done with the monographs. Then a third sample is drawn | About 200 sessions, the third sample included. Eight of the nine claims that misled had their fault in the ledger. In the second test one reader alone missed about a quarter of the faulty claims that two together found |

**Why the first.** A full round would spend most of its work on claims that nobody may ever use, and every correction is new wording that can be wrong in its turn. Testing the claims of one person just before they are used puts the work where a fault would do harm. Meanwhile a reader of the published dossiers has to expect that about one claim in nine misleads in some point. An owner who finds that too many for the public should choose the third or the fourth option, and before D4.

**Added on 2 January 2027, after the answer.** The first test before use found more than this page had led the owner to expect. On Hitler 40 of 123 claims would have misled, one in three, and on Ashoka 4 of 74, one in eighteen. One claim in nine is thus an average, and a dossier on a modern ruler may be much worse ([tests of the checks](TESTS_OF_THE_CHECKS.md#6-what-did-the-test-before-use-find)). The test on Hitler also cost more: 24 sessions and not about twelve. Ashoka took 11. The owner may take the answer up again with these numbers.

## Only if real people are to receive scores

**The first question is whether real people should receive scores at all.** The study recommends no answer yet. The question can wait until the owner has read the first two readings in words, and until then the eight inherited rows stay as they are. Their label was put off (D8). The commission asks for scores, and the drafts are written for that. After a no, the five decisions below need no answer, except D3 if readings in words are to stand in the atlas. The eight inherited rows then keep their numbers, with or without the label of D8, unless the owner takes them down.

- **For scores:** the eight rows would get recorded evidence, be replaced, or be withdrawn. People could be compared question by question with each other and, once characters follow the same rule (D7), with characters.
- **Against:** ten of the 23 cannot receive one under the draft. Those who can are mostly rulers with large archives. A number can wrong the dead and their victims as it cannot wrong a character. And each test of the draft rules so far has found serious faults.

**The order after a yes:**

1. decide D6, D7 and D9, after which the wording of D7 and D9 is tried once more;
2. allow *scoring trials*, in which invented people receive numbers. The trials held so far tried only the wording of the rules;
3. if all seven questions pass, adopt the protocol (D2, second part) and authorize the technical changes (D3);
4. then real people are screened and judged, the eight inherited ones first. The owner merges every score.

### D6. Descriptions of the levels

PACTRIH's documents in force, called "the shared method" on this page, say what each question asks. They do not say what separates a 3 from a 6. For characters, a new profile can be compared with published ones afterwards. Here nobody may look at those before the result is sealed, so nothing fills the gap.

**Recommended:** take the descriptions from the rubric that is being developed for all of PACTRIH (draft PR #1280, not in force), once the owner has settled and adopted it. Real and fictional people would then be scored on one scale. This study has not opened that draft.

**Alternative:** write descriptions for historical people here. It would be quicker, and it would create a second scale under the same seven names.

### D7. Divided conduct

Nearly every ruler among the 23 treated some people as mattering and others as not. The shared method does not say how that becomes one score.

**Recommended:** good treatment of one group does not make up for denial, breach or harm toward another. Each question then decides by what it asks:

| Question | What decides |
| --- | --- |
| P, A | How far recognition, or respect for people's own say, reached among all whom the person had power over, acted for or against, or knowingly abandoned. A group that the person shut out limits the score, however small it was or common the practice |
| C | Every duty that the person accepted, toward everyone to whom it was owed |
| T | Whether a purpose reached past the person's own circle. Whom it shut out does not decide |
| R | Whether the person examined their own faults and premises, and the division too if they made it or knew that it was questioned |
| I, H | The gravest use of people, or the gravest harm, that the person chose or accepted |

The [full rule](PROPOSED_SCORING_RULES.md#1-divided-conduct-d7) says which groups count, when an inherited exclusion counts less, and how four neighbouring questions follow.

**What would follow.** Nearly every ruler whose laws set slaves, serfs or women below others would be kept from the upper end of P and A. Those who practised it, or kept it knowing that it was questioned, would be limited further. That is meant, because the two questions ask how far recognition reached. An owner who finds it too severe could say that an inherited exclusion does not count. One result is odd: a small exclusion that somebody practised limits more than a large one that they left in place and that nobody is shown to have raised with them. On H and I the gravest act that counts under D9 decides, even one killing in an otherwise mild rule, and how grave it was sets the level. How far an excluded group lowers P or A is left to the descriptions of the levels (D6).

| Alternative | Weakness |
| --- | --- |
| The best-treated group decides | A tyrant kind to followers reads as humane |
| The group most in the person's power decides | The group nearest at hand may not be the one that was harmed most, and P and T ask about reach |
| No score for a divided question | Most rulers would have no profile. The draft applies this until a rule is chosen |

**What a yes means.** It settles the rule for historical people, and its wording may still be repaired. Each of three trials on invented cases found wording that reversed a result, and only the session that proposed the last repairs has tried them. The text is tried again before anyone is scored, if possible by human readers, and a repair that changes a result comes back to the owner. Whether characters follow the same rule is a separate decision about the shared method. Until it is taken, scores of real and fictional people with divided conduct are not comparable.

### D9. Three questions of meaning

PACTRIH was written for characters who mostly hold no office. For people who govern, three of its questions can be understood in more than one way, and the choice decides the score. Each can be answered by itself. The [full text](PROPOSED_SCORING_RULES.md#2-three-questions-of-meaning-d9) has the exact wording, and a yes means the same as in D7.

**1. Does lawful compulsion count against A?** Taxes, conscription and criminal law override refusal by design.

- **Recommended:** not by itself. It counts when it goes beyond the law, or when the law is against dissent or against what people are or believe, or decides for them how to live. The score also follows how the person met refusal, and whether they opened or closed ways to object, appeal or vote.
- **If all of it counted,** nobody in office could score above the middle. **If none counted,** the strongest use of power would drop out of the question.
- **What would follow.** Enforcing laws that dictate faith, marriage, trade or home, or forbid leaving the country, counts, and most rulers of the past did some of that.

**2. Which harms count for H?** The shared method asks how much serious harm somebody will "inflict, permit or accept for their ends".

- **Recommended:** harm that the person knowingly inflicted, ordered, gravely risked or accepted as the price of an end. Also harm that they let happen once they knew of it and could have stopped or lessened it, for an end that they served or where stopping it was their task. Three kinds of harm do not count by themselves, though their extent or aim can make them count: a sentence under law after a fair hearing; harm to those who fight, done in defence against an attack; and harm left to happen in order to prevent harm at least as great elsewhere.
- **What would follow.** A ruler answers for every grave harm that they knew of and could have lessened, hunger and disease included, and by D7 the gravest can decide the score. A commander who accepts the deaths of bystanders to save a town, and a mayor who hands over one man to save ten, are both judged by those deaths. A denunciation, a wish that others take as direction, and praise or pardon for serious harm count too, if the person is shown to have known that grave harm was likely to follow. The rule on task goes a step beyond the shared method. An owner who finds it too wide could count harm that was allowed to happen only where it served the ruler's own ends.

**3. When does a government use people, for I?**

- **Recommended:** as for characters. A government uses people when it gets a result by managing them, for example through hostages, forced labour, harsher punishment as an example, staged consent, a false pretext, or people's distress used as leverage. Commanding, taxing, shared public duties, employing and open bargaining do not count as such. Destroying people is not by itself using them.
- **The alternative** counts only people who cannot refuse or do not know. It is narrower than the question that characters are asked.
- **What would follow.** Most governments have used some of these means, and each use counts.

**Three borderline cases** go with a yes, and no trial has tested them. A revolt against bondage, and a blow against an attack that is certain and near, are defence; a war that the person provoked is not. An ordinary law against drink, or on who may enter the country, does not count by itself. The usual rule that foreigners cannot vote is no exclusion in the sense of D7.

### D2, second part: scores

**Recommended: not yet.** Two reviews ([first](METHOD_REVIEW_01.md), [second](METHOD_REVIEW_02.md)) and three trials of the wording on invented cases ([first](METHOD_REVIEW_03.md), [second](METHOD_REVIEW_04.md), [third](METHOD_REVIEW_05.md)) each found rules, in the [draft protocol](../HISTORICAL_ASSESSMENT_PROTOCOL.md) or in D7 and D9, that would let a grave act pass, condemn an ordinary one, or give one case two results. The faults were repaired each time, and the next round found more.

Adoption as `PACTRIH-HISTORICAL-1.0` should wait until all seven questions pass the scoring trials. A simulation suggests that this will be rare if two scorers of one text differ on average by clearly more than half a point. If one question fails twice, nobody receives scores, and the draft proposes to withdraw those of all eight inherited rows. Adoption would permit screening and blind judgment. It publishes nothing.

Before adoption the owner should confirm or change four rules of the draft: what replaces an inherited row, what happens if the best evidence covers only one period of a life, when a row is withdrawn (all in [Section 6](../HISTORICAL_ASSESSMENT_PROTOCOL.md#6-reassessing-the-eight-inherited-rows)), and how testimony from one side counts ([Section 2](../HISTORICAL_ASSESSMENT_PROTOCOL.md#2-eligibility)). None needs an answer now.

### D3. Records and release

[Section 9 of the draft](../HISTORICAL_ASSESSMENT_PROTOCOL.md#9-records-and-release) lists six changes to schemas, tools and atlas (A1 to A6). They touch protected paths, so they belong in a PR of their own on `agent/tooling`, with tests and the full gate. **Recommended:** authorize them when the scoring trials have passed. Two parts of A6 can come earlier: the label of D8, and a place in the atlas for readings in words, if the owner wants them there. Without the other changes no inherited row can be corrected or replaced.
