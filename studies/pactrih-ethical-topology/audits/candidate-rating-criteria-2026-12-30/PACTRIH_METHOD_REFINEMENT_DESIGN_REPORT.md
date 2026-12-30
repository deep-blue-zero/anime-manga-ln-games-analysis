---
study: PACTRIH_ETHICAL_TOPOLOGY
artifact_type: method_design_report
scope: SEVEN_AXIS_RATING_CRITERIA
generation: V1.0
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
---

# Method refinement design report

This report explains why the [candidate rating criteria](PACTRIH_CANDIDATE_RATING_CRITERIA.md) were written, how they relate to the rules now in force, and what the owner would have to decide before they could be used. The candidate has no authority. No blind comparison has tested it, and nothing here shows that it gives better scores.

"1.2" means the rules in force, `PACTRIH-ASSESSMENT-1.2`. "Candidate" means the draft criteria.

## 1. Main points

- **1.2 defines the seven questions and leaves the eleven numbers undefined.** It tells evaluators to start from whole numbers and never says what any whole number means. Its only guidance on the ends of the scale is a warning against them.
- **The rarity of 0 and 10 begins with the blind scorers.** In 952 blind judgments, no scorer proposed a 0 on any axis, and a 10 was proposed twice. Reconciliation did not remove them.
- **This does not show that the current assessor is wrong.** Different characters, narrower scopes, stricter evidence rules and generous older scores are all credible partial explanations. The record cannot separate them.
- **The candidate gives each axis one ordering question, eleven described values and a rule for every pair of neighbours.** It holds 0 and 10 to the same standard as the other values and says when each is right. It also asks whether the rejected neighbour was contradicted or only not shown.
- **Twelve choices need the owner's decision** (section 8), and some boundaries are marked as guesses to be tested (section 9).
- **Adoption would need a blind comparison first.** The [calibration handoff](PACTRIH_CROSS_MODEL_CALIBRATION_HANDOFF.md) designs one. It has not been run.

## 2. Basis

The work started from `main` at `0190d9c4474ffa45a2a9d188f9bac4060d59f2c2` (2026-12-30). The dataset was v38: 167 rows, of which 152 are characters, 7 factions and 8 historical agents.

| Document | State | Git blob |
| --- | --- | --- |
| [Scoring protocol](../../methodology/SCORING_PROTOCOL.md) | V1.2 | `9b4a4717da5b` |
| [Eligibility and assessment protocol](../../methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md) | V1.2, declares `PACTRIH-ASSESSMENT-1.2` | `64dde42255bd` |
| [Calibration and drift](../../methodology/CALIBRATION_AND_DRIFT.md) | V1.2 | `6728c71f1638` |
| [Half-point experiment](../../methodology/HALF_POINT_CALIBRATION_EXPERIMENT.md) | V1.0, proposed and never run | `165f7fa72d5b` |
| [Assessment maintenance policy](../../../../governance/policies/PACTRIH_ETHICAL_ASSESSMENT_MAINTENANCE.md) | In force | `7596389c56f3` |
| [Study entrypoint](../../README.md) | In force | `96c333e62a07` |
| [Anchor bank](../../maintenance/calibration/anchor_bank.json) | In force | `ba6581c6f238` |

The changelog, data guide, release manifest, maintenance records, three calibration exercises, 68 assessments and the method reviews of 2026-12-14 and 2026-12-22 were also read.

**Missing reference.** An older methodological document supplied by the owner is recorded in the [source manifest](../source_manifest.json) by its fingerprint, SHA-256 `516a7f5370dd790df2768dbfdf2bbe5ca7cdb412e129eca73a15351c28cf69f4`. The repository does not hold the document. The record describes it as background, not as an adopted rubric. The scoring protocol says that it paraphrases the document's construct definitions and its guidance on evidence. Whether the document described individual numbers is therefore unknown here. Nothing was reconstructed from it, and no rule was inferred from old scores. If the owner still has it, comparing it with the candidate would be worthwhile.

## 3. What prompted the work

**The owner's observation holds for its date.** At v37 the scheduled assessor had added 42 rows. One of their 294 scores was an endpoint, John Paul's H 10. Eight more rows followed in v38, with no endpoint.

| Group | Judgments | Scores | 0 | 10 | Rows with a 0 or 10 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Inherited v12 rows, as first published | 100 | 700 | 22 | 74 | 46 |
| v13 additions | 17 | 119 | 2 | 4 | 3 |
| Scheduled assessor: 50 added rows and 11 inherited rows with a published correction | 61 | 427 | 0 | 1 | 1 |

I 0 has never been published for anyone.

**Where the pattern starts.** Two contexts score each profile blind before a third reconciles them. Across 68 assessments the blind scorers gave 952 scores. They proposed no 0 and two 10s, both on H. They agreed exactly on 379 of 476 axes. The pattern therefore reflects how fresh contexts read the rule text, not how scores are reconciled.

**What the rule text gives them.** 1.2 calls whole numbers "the principal calibration anchors" and tells evaluators to "start from them". It describes none of them, and blind scorers may not see the published profiles that illustrate the scale. Each evaluator has to bring a private scale. The recorded reasons show this. They appeal to descriptions that no file contains, such as "the near-absolute constraint of the 9-10 anchors".

**Two different findings share one place.** H 0 was considered and rejected five times. All five reasons cite minor harms, the caution about quiet genres, or both. H is defined by *serious* harm, so a 1 has come to mean "some small hurts" and "untested" at once. P 9 was rejected nine times. In about half of these the reason was that recognition had not been shown under hostile conditions. In the rest a located failure contradicted it. The first is a statement about the record and the second is a statement about the character.

## 4. Competing explanations

None of these can be excluded, and several may be true together.

| Explanation | What supports it | What limits it |
| --- | --- | --- |
| **Evaluators avoid the ends of an undefined scale** | The pattern appears in blind scores. All explicit guidance on endpoints is cautionary | Caution may be right for these characters. No study has given the same evidence to evaluators with and without described endpoints |
| **The characters changed** | Rows from ordinary-life works have fewer endpoints in every group: 7 of 25 in v12, against 28 of 60 for the other character rows | The scheduled assessor is lower inside both classes: 0 of 35 and 1 of 26. Nines fell too, from 10.9% to 0.4% and from 15.7% to 3.3%. The two classes are rough and were assigned for this report |
| **Scope and sufficiency became stricter** | Scheduled rows are screened, bound to a period and required to state limits. The 100 v12 rows record no evidence or scope | A bounded scope does not by itself argue for a middle value |
| **Older scores used endpoints too freely** | In the 11 inherited rows that were reassessed, P, A, C, T and R had stood at 8–10 in 33 cases. All 33 fell, by 1.97 on average. I and H had stood at 4.5 or below in 13 cases, and 11 rose | These rows were reopened because their evidence had changed, so they are not a fair sample. Some return toward the middle is expected in any second measurement |
| **The questions are read differently** | Recorded reasons contain private definitions, for example a "public mission" for T 9 | The record does not show how often this changed a score |
| **One general impression colours several axes** | The corrections run in a less flattering direction on all seven axes | This is also what better evidence about flattering profiles would produce |
| **The workflow invites moderation** | Each axis must state limits and a credible alternative. All 68 assessments come from separate contexts of a single model family: 66 Claude, 2 GPT | These requirements have good reasons, and their effect has not been tested |

**Calibration exercises.** Three exist. Each used one evaluator of the Claude family on a v13 row, under method 1.0, 1.1 and 1.2 in turn. Of 21 scores, 15 were lower than the published ones, 6 were equal and none was higher. The widest gap was three points, on H. The third exercise covered a narrower scope than the published row. Three exercises with different methods and scopes raise the question. They cannot answer it.

The question for the criteria was therefore not how to obtain more endpoints. It was: *what located conduct would make each whole number, 0 and 10 included, the best description, and how can "not shown" be kept apart from "contradicted"?*

## 5. How the candidate was developed

The order was chosen to keep known scores from shaping the anchors.

| Step | What happened | Record |
| --- | --- | --- |
| 1 | Rules, records and score *distributions* were read. Scripts hid character names and individual scores | Exposure list below |
| 2 | The diagnosis was written | SHA-256 `b6d82d74…` |
| 3 | All 77 anchors were drafted from the construct definitions | v0, `7013e326…` |
| 4 | The draft was checked against itself and against 1.2 | v1, `f10da90f…` |
| 5 | Qualitative evidence on the illustrative characters was opened. Separate contexts had collected it under instructions to report no scores | v2, `d27ae53f…` |
| 6 | Three fresh contexts reviewed the text without seeing any score (section 12). Their findings were worked in and the criteria were frozen | v3, `e8c5286a…`, frozen at 22:10 UTC |
| 7 | Published scores were opened, first for the [casebook](PACTRIH_ILLUSTRATIVE_CASEBOOK.md) and then, for all character rows, to propose a sample. No criterion changed afterwards | Opened at 22:10 UTC, after the freeze |

**The authoring was not blind.** The following was known before the first draft:

- John Paul's H 10 and I 9, and the fact that Hitori Gotoh and Asa Takumi had an inherited H 0. The commissioning brief stated these. It also hinted at the expected shape of several other profiles.
- The H scores of most profiles added by the scheduled assessor, and Rin Shima's change on H from 2 to 1. A fault in the first masking script left them visible in the changelog. It was corrected at once.
- That Rin Shima's inherited A stood at the maximum, and test results for T and I on Rin Shima, Erwin Smith and Fujita Kotone in an earlier method review.
- The recorded reasons for rejecting values near the ends of the scale, with names hidden. John Paul's remained recognizable.

**Some sentences were written with a case in view.** Section 5 of the casebook lists them with the case that prompted each. None of those cases can test its own sentence. Two rules need particular scrutiny because John Paul's record may have shaped them:

- *Sparing the people for whose sake harm is done is not a line on H.* His published reason for rejecting H 9 says nearly the same. The rule follows from the definition of H, and it was written after that reason had been read.
- *A turn at the end counts as a new state only when later choices have tested it.* His change of course in his last hours was known when this was chosen.

## 6. How the candidate relates to 1.2

The seven traits, their names and their directions are unchanged. High C, T and R are still not praise, high I and H still mean more use and more acceptance of harm, and no total is formed. What changes is that each axis now has one question whose answers run from 0 to 10.

| | 1.2 asks | The candidate asks | What orders the scale | Difference in meaning |
| --- | --- | --- | --- | --- |
| **P** | Does this character recognize others as independently significant persons? | Who counts for the character as a person in their own right? | How many kinds of people count, and whether they still count when there is reason to overlook them | 1.2 leaves open whether breadth or depth matters more. The candidate lets breadth decide. Deep regard for one person and none for others stays at 3 |
| **A** | How far does this character honor other people's consent, refusal, boundaries and self-authorship? | What can another person's own say prevail over? | What gives way to it: convenience, a real wish, the conviction of knowing better, power | None intended. The candidate states two things that 1.2 leaves open: what an office covers, and an emergency exception at 10 |
| **C** | How reliably do norms bind the character against immediate advantage? | What can the character's own norms prevail over? | How strong a pull they withstand, then how much of the consequential conduct they reach | "Reliably" can mean frequency. The candidate reads it as strength. It also says that conduct the character could not have withheld is no evidence of commitment |
| **T** | How far is conduct organized around ends beyond immediate personal appetite and local relationships? | How much of what the character lives for lies beyond themself and their own circle? | How much of the life the wider end organizes | "How far" can mean how wide or how central. The candidate uses width only to decide whether an end qualifies |
| **R** | Can the character recognize culpability, contradiction and competing claims, examine their premises, and reconsider them? | How far does the character let a moral question about themself go? | How deep the question goes: the charge, the act, the belief behind it, the belief they live by | "Can" names an ability and "does" names a practice. Someone able to examine themself who never does so scores lower under the candidate |
| **I** | How readily are other people used as assets, leverage, resources or replaceable means? | When using someone would pay, what holds the character back? | Up to 5, what it takes before someone is used. Above 5, what is still exempt | A trivial slip that secured nothing no longer rules out 0. Under 1.2 "small everyday instances count at small magnitude" |
| **H** | How much serious harm will the character inflict, permit or accept for their ends? | When someone's serious harm would serve the character, how far does the harm hold them back? | What the harm is for, then on whom it may fall | The candidate measures the restraint and not the amount. Lesser hurts get a place at 1 and 2. A good purpose no longer offsets grave harm to uninvolved people, apart from three stated exceptions |

**Is any of this a change of construct?** Four of the seven differences could be called one, and each can be accepted or refused by itself: R from ability to practice, T from width to centrality, the place of trivial slips on I, and the precedence of target over purpose on H. Section 8 sets them out. Refusing one would mean rewriting that axis's anchors. The other axes would stand.

**What this means for published scores.** Published values were given without these descriptions. A 7 under the candidate and a 7 under 1.2 are therefore not known to mean the same, even where the question is unchanged. The 1.2 rows are already mixed in this respect: the inherited v12 rows have no recorded method at all.

## 7. What changes and what stays

### Changes

| Change | Reason | Kind |
| --- | --- | --- |
| Every whole number is described, and every pair of neighbours has a rule | 1.2 tells evaluators to start from whole numbers and describes none (section 3) | Addition |
| An anchor's short name is its deciding feature. The sentences after it only illustrate | Long descriptions invite counting how many sentences fit | New rule |
| 0 and 10 are held to the same standard as other values, with three stated conditions | 1.2 warns against inferring them and never says when they are right | New rule |
| A kind of situation that never arises goes in the limits. One that arises and stays unsettled counts for the neighbouring value | The recorded reasons use "untested" against endpoints in both senses | New rule |
| 1 and 9 can be right in two ways: their own description fits, or the pattern always held in tests too alike to support the endpoint | They had become safe places next to an endpoint | New rule |
| An exception is a lapse, a stopping point, a counter-pattern or a forced act | A single exception was treated alike whatever it showed | New rule |
| Cost has four steps, measured by what the loss means to the character | A, C and I compare costs, and the words had no shared meaning | New rule |
| A character who changes is scored on the state that governed most of the consequential choices. The other state is reported | 1.2 asks for one bounded profile and does not say which state counts when both fall inside it | New rule |
| The rejected neighbour is marked "contradicted" or "not shown" | These are different findings, and 1.2 records them in the same words | New record |
| "Test" is defined, and each axis names its own, everyday ones included | Quiet works were discounted for lacking crises | Clarification |
| A record of one relationship can support A, C, R, I and H. P and T need more | A narrow record is common for secondary figures | New rule |
| "Person" covers any being shown to have a standpoint of its own, and people whom the character never meets | Fiction has nonhuman minds, and officials decide about strangers | Clarification |
| A says what an accepted office covers and what violence shows | Command and fighting had no stated place on A | Clarification |
| H defines lesser, serious and grave harm, "uninvolved" and severe compulsion | Readers of the draft drew these lines in different places | Clarification |
| Programmed, possessed, compelled and group conduct counts only as far as it could have been withheld. T alone also counts a built-in purpose | 1.2 is silent on whether such conduct can show C | Extension |
| A short guide says when confidence is `HIGH`, `MODERATE` or `LOW` | 1.2 names the labels and does not explain them | Addition to a rule that the brief asked to preserve. It can be dropped without touching anything else |

### Preserved

| Rule | How |
| --- | --- |
| Steps of 0.5; no definitions for the steps between whole numbers | Unchanged |
| The four conditions for a half point and the list of wrong reasons | Kept nearly word for word. One reason is added: a single sentence of the higher anchor fits |
| No averaging, including averages that happen to be whole numbers | Unchanged |
| Score, alternative, confidence and limits are separate records | Unchanged; the fields are the same |
| `SUFFICIENT`, `SUFFICIENT_WITH_LIMITS`, `INSUFFICIENT`; an unsupported axis is never filled | Unchanged. The definitions are shortened |
| Screening before scoring; all seven axes needed; the two independent reviews | Not touched. The candidate covers scoring only |
| Reading T by orientation or by priority; coverage before a low reading | Kept in substance |
| Reading I: what counts as use, what does not, real openings for a low reading | Kept in substance |
| One bounded period and version; later incapacity is not reform | Kept in substance |
| Reform is evidence for R and not a condition | Unchanged |
| Willingness on H is not sadism, power, death toll or historical scale | Unchanged |

Nothing here removes a rule from 1.2. If the candidate were adopted, the sections of 1.2 on screening, integration, evaluators and lifecycle would stay as they are.

## 8. Decisions for the owner

The candidate had to answer each of these questions one way. Every answer can be reversed, and the last column says what would follow. The four marked † can be read as changing what an axis measures. They should be approved or refused separately from the rest.

| # | Question | The candidate's answer, and why | The other answer | What hangs on it |
| ---: | --- | --- | --- | --- |
| 1 | How much evidence does a 0 or 10 need? | It held in tests, the tests were varied, and no exception was found. A situation that never arises is a limit and not a mark against the endpoint. Otherwise few works could ever support one | Keep 1.2's caution. A record without extreme trials then stops at 1 or 9 | How often endpoints appear, above all in quiet works |
| 2 † | **R:** what characters do, or what they are able to do? | What they do. Ability that is never used on oneself is hard to tell from intelligence | Score the deepest reflection ever shown | Perceptive characters who do not examine themselves |
| 3 † | **T:** does a larger cause score higher? | No. Width decides only whether an end reaches beyond the circle. After that the score follows how much of the life it organizes. Otherwise T would measure the setting | Let scale raise the score | A parish archivist and a statesman can both reach 10 |
| 4 † | **I:** does a trivial slip rule out 0? | No, if it secured nothing of consequence. Otherwise 0 would ask for perfection | Yes, as 1.2 suggests: "small everyday instances count at small magnitude" | Whether I 0 is attainable. It has never been published |
| 5 † | **H:** can a good purpose offset grave harm to uninvolved people? | No. It counts as 7 or above. The exceptions are severe compulsion, stopping a comparable harm under way, and a single act in rage or panic that the character treats as a failing. Otherwise every cause supplies its own discount | Weigh purpose and necessity, and allow 5 or 6 for a tragic choice | Commanders in war stories, including reluctant ones |
| 6 | **H:** does sparing the people for whose sake the harm is done count as a line? | No. Nobody would harm the people they are trying to help | Yes. Someone was in fact spared | The step from 9 to 10 for characters with a cause |
| 7 | **P:** can depth make up for breadth? | No. Full regard for one person and none for others stays at 3 | Deep regard could reach the middle of the scale | Devoted characters with a small circle |
| 8 | **A:** may a 10 include an override? | Yes, in an emergency or toward someone unable to decide. A decision that an accepted office covers is no override. Where people had no choice about the office, as with conscripts, the question is what room the character left them | Every override counts | Parents, medics, officers |
| 9 | **C:** strength or frequency? | Strength of the pull a norm withstands. Conduct that could not have been withheld is not evidence, so programmed obedience is `INSUFFICIENT` | Score how often a norm is followed, whatever the reason | Artificial and possessed characters, and people who keep many small rules |
| 10 | Should records mark the rejected neighbour as "contradicted" or "not shown"? | Yes. The two support different conclusions about the character | Leave it to the rationale | The record format, or at least a drafting convention |
| 11 | Which state is scored when a character changes inside the scope? | The one that governed most of the consequential choices. A late turn counts once later choices have tested it. The other state is reported | The state at the end, or two separate profiles | Characters with a turning point |
| 12 | Should the rules say what each confidence label means? | Yes, as a guide, tied to whether the neighbours were contradicted | Keep the bare labels, as 1.2 does | Comparability of confidence across records |

**Recommendation.** Settle 2 to 5 before a study is commissioned, because each fixes what the study would be testing. The others can be tested as written.

## 9. Boundaries that are still guesses

Each pair below has a rule. The rule follows from the axis question, but nothing yet shows that independent evaluators can apply it the same way. The study design compares these pairs with the rest.

| Axis | Pair | Why it is uncertain |
| --- | --- | --- |
| P | 1, 2 and 3 | They separate characters with very little regard for anyone. Records rarely hold enough to tell a moment from an attachment |
| P | 6 and 7 | Turns on whether the people overlooked have something in common. With two or three failures a pattern is easy to imagine |
| P | 8 and 9 | "One named exception" and "scattered failures" may differ only by how many scenes the work shows |
| A | 5 and 6 | An area in which someone always overrides, and overriding when the stake is high, can look the same when the stakes cluster in one area |
| C | 1 and 2 | Rests on very small costs |
| C | 4 and 5 | Asks what explains the pattern, norm or mood. That is an interpretation, not an observation |
| T | 6, 7 and 8 | "Most of the important turns" and "arranged around it" need a judgment about a whole life |
| R | 3, 4 and 5 | Feeling, admission and understanding often come in one scene |
| R | 6 and 7 | Stories tend to supply a prompt. Whether someone would have asked unprompted may not be visible |
| I | 5 and 6 | The two halves of the scale meet here. Below, the question is what it takes. Above, it is what is exempt |
| I | 7 and 8; 9 and 10 | A line that held must be told from a line that was never tried |
| H | 0 and 1 | "Too few or too alike" has no number, by design |
| H | 3, 4 and 5 | Stopping, protecting and gaining are clear in examples and mixed in war |
| H | 5 and 6 | "Decided each time" and "an accepted means" differ in habit, which short records do not show |
| H | 8, 9 and 10 | Few characters are shown at an occasion where a line would have shown itself |

If the study shows that a pair cannot be told apart, the remedy is a better rule or an honest statement that the difference is weak. The scale itself would keep its eleven values.

## 10. Trade-offs and ways this could fail

| Risk | Why it could happen | What would show it |
| --- | --- | --- |
| **Too many endpoints** | The text says when they are right and drops 1.2's warning | Endpoints whose cited facts do not meet the three conditions |
| **Hunting for exceptions, or hiding at 9** | One exception separates 9 from 10, so a small lapse can become decisive | 9s whose named exception is trivial or not located |
| **Matching phrases** | Anchors have vivid short names. An evaluator may look for the scene that sounds like one | Rationales that quote an anchor and cite no test |
| **Precision the evidence lacks** | Every value has a description, so every value looks available | Confident choices between pairs listed in section 9 |
| **Narrowing the scope until an endpoint fits** | Endpoints depend on the scope | Scopes that leave out a relationship or a period without a reason |
| **Hidden mixtures** | H and I each order more than one thing, for example purpose and target on H. A single ladder hides which of them placed the character | Equal scores with unrelated rationales |
| **Length** | The candidate has about 13,200 words. The parts of 1.2 that a scorer uses have about 3,800. It may be read unevenly or crowd out evidence | Weaker citations, or differences by order of axes |
| **A quiet-life slant** | Examples were chosen from ordinary life, to show that 0 and 10 do not need drama. War and crime may be underdescribed | Larger disagreement in violent works |
| **One author** | A Claude-family session wrote the text, and contexts of the same family reviewed it. Shared blind spots are likely | A gain that appears only for Claude |
| **Broken comparability** | Published values were given without these descriptions | Readers who compare a candidate score with a 1.2 score |

The main trade-off is deliberate. The candidate accepts more text and firmer rules in return for reasons that can be checked. If shorter guidance does as well, the shorter guidance should win. The optional third text in the study design tests this.

## 11. What adoption would require

Nothing in this list has been done. Each item would need its own approval.

| Item | Consequence |
| --- | --- |
| **A blind comparison** | The current policy requires one before the rules change, with a stated reason and a record of disagreements. The [handoff](PACTRIH_CROSS_MODEL_CALIBRATION_HANDOFF.md) designs it. The change to 1.2 on 2026-12-22 was merged under an owner exception to this requirement |
| **Method version** | A new version declared in the [eligibility protocol](../../methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md), with the scoring protocol rewritten and its fingerprint updated in the release files |
| **Open screenings** | A change of method reopens unscored screenings (`METHOD_CHANGED_RESCREEN`). Published scores keep the version under which they were given |
| **Published scores** | No automatic change. Whether any row should be reassessed under new rules is a separate decision. Until then two meanings would stand side by side, and readers would have to be told |
| **Tools and schemas** | The 21 permitted values do not change, so the [scale module](../../../../tools/pactrih_scale.py) stays. A field for "contradicted or not shown" would need a new schema version and a validator change |
| **Assessor instructions** | The scheduled prompt and runbook would have to name the new text |
| **Blind packets** | If the criteria move out of `audits/`, the list of files withheld from evaluators must be checked again. The casebook and this report must stay withheld |
| **Calibration records** | Comparisons are valid only within one method version. The anchor bank's expected patterns would have to be written again, blind |
| **Half-point experiment** | It was designed for the method in force and has not been run. It would need a new baseline |
| **Reader documentation** | The study entrypoint, the data guide and the atlas text describe the method and would need matching changes |

**One observation on the calibration in force.** The anchor bank marks seven profiles as ready for a blind exercise. On 2026-12-30 only three of them could be used: Fujita Kotone, Hawks and Sensei, each of which has been used once. Rudeus and Regulus are on an evaluation hold. Validation would refuse a new record on Ernst Zimmerman or Erwin Smith, because at least one cited file is not classified as current authority. The queue names Ernst, Rudeus and Regulus as the next three. Nothing was changed here. The owner may want the missing metadata added or other anchors bound.

## 12. Documentary review

**What was done.** The text was read against itself and against 1.2. Nobody scored a character. This is a check of wording and logic, and it says nothing about whether independent evaluators would agree.

| Round | Reader | Result |
| --- | --- | --- |
| v0 to v1 | The author | 12 changes. One record could fit two anchors on P and on H; the rule for few tests gave different answers in different places |
| v1 to v2 | The author, with the qualitative evidence | 13 changes, 11 of them prompted by cases. The casebook lists the rules that a case prompted |
| v2 to v3 | Two fresh contexts, one on usability and one on the logic of the scales | 50 findings. Two were errors of order, described below |
| v2 to v3 | The author, in several passes | 18 further changes |
| v3, before the freeze | One more fresh context | 20 findings, most of them contradictions between an anchor and the lines that rule out a range. All were accepted, five in another form than proposed. The same context then checked the corrections: 17 of the 20 cases now came out with one value. The other three and ten new conflicts were corrected before the freeze, and only the author has checked those last corrections |

The three fresh contexts belong to the same model family as the author. They saw the criteria only: no scores, no cases, and none of each other's findings.

**Two errors of order were found and corrected.**

- *C, 7 to 9.* A single lost trial on a central commitment pointed to 7 and to 9 and was excluded at 8. The three values now differ in how usual such a loss is and in what was at stake.
- *T, 5 and 6.* One cell of the boundary table told the reader to take the lower value when the private end gives way, which is a reason for the higher one.

Both had survived the author's own checks at least once. The later contradictions had survived two other readers as well. Others may remain, and a dry run on invented packets is the cheapest way to find them.

**Not accepted, or accepted in another form**

| Suggestion | Decision |
| --- | --- |
| Take "steering someone for their own good" out of I | Refused. 1.2 counts benevolent management |
| Say that seldom needing to use people does not lower I | Refused. It would score a willingness that no conduct shows |
| Always score the state at the end of the scope | Changed. An untested turn in the last hours would decide the profile |
| Rename the record field "limits" | Refused. The field belongs to the record format in force |
| Move protective ownership from P 0 to P 2 | Partly. 2 now needs the other person's pain to matter |
| Place anyone who spares a whole group at I 6, however deeply the others are used | Changed. Someone who treats all outsiders as material and spares only their own kind would have stopped at 6. A 6 now also needs that no one's body, life, closest ties or sense of self is spent |
| Treat any punished offender as involved on H | Changed. It applies only to someone punished for grave harm that they did. Otherwise a ruler who hangs people for trifles would stop at 6 |
| Keep a wider end at T 3 or below when it wins once at a serious cost and takes little effort | Changed. It can reach 5. 1.2 lets the winning end speak for T |

**Overlaps, tested on invented acts.** For each pair of axes that tends to be confused, one case was sought that is high on the first and low on the second, and one that is the reverse. The case counts as separated if the two axes point to different features of the act.

| Pair | High on the first, low on the second | The reverse | What had to change |
| --- | --- | --- | --- |
| P and A | A guardian who knows her adult ward's fears by heart and decides everything for him | A clerk who honours every refusal to the letter and sees only files | Nothing |
| P and I | A commander who mourns each soldier by name and places them as pieces | A recluse who notices nobody and asks nothing of anyone | P 2, I 0 and I 8 had borrowed each other's features |
| A and I | A creditor who names the debt openly, presses with it and takes a no | A father who forbids the match outright and uses no one | One concealment had been counted twice. A asks whose say prevailed, and I asks what was got out of the person |
| C and T | A man who keeps a cruel family oath at any price | An agitator who breaks every promise when the movement needs the hour | C now asks whether falling short would be a breach to the character |
| R and H | A minister who examines his guilt to the end and signs again | A kind neighbour who has never asked herself a moral question | Nothing |
| I and H | An employer who lives on others' affection and would let nobody come to harm | A man who maims a stranger over a parking place | The middle of I was widened for people who neither respect nor manage others |

**Continuity with 1.2.** Every statement in the construct table and the reading guides for T and I was compared with the candidate. Each is kept, apart from the differences listed in section 6.

**Editorial check.** The author read the casebook, this report and the handoff in full, in their assembled form, under section 15.6 of the [handoff contract](../../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md).

- *Names.* About thirty places in the casebook called a person "a friend", "a rival" or "a child" although the files establish the name (`UNNECESSARY_GENERICIZATION`). All were replaced. The Producer in *Gakuen Idolmaster*, Overhaul's old boss and two men who speak to Hayato (p.090, p.111) stay unnamed, because the files read for this work give no name (`SOURCE_REQUIRED_ANONYMITY`).
- *Attribution.* One sentence gave two events around Mumen Rider in the wrong order. One presented a disputed reading of Overhaul's debt as settled. The entry on Hayato did not say that Obata is his lender and the man who warns him about the dose. All three were corrected.
- *Status.* The first draft knew only the holds that projects had declared. Four more cases are on hold because a reading is unfinished, and the entries now say so.
- *Quotations.* Every non-English quotation has its English rendering beside it.

## 13. Acceptance checklist

| Requirement | State | Where |
| --- | --- | --- |
| Source basis, authority limits and method version established | Met. Basis `0190d9c4`, method 1.2, dataset v38 | Section 2 |
| The seven constructs preserved, or any change of meaning isolated | Met, with four differences that can be read as changes. Each is a separate decision | Section 6; decisions 2 to 5 |
| All 77 anchors present, neighbours explained, uncertain boundaries flagged | Met. A script counted 77 anchors and 70 boundary rules | Criteria, section 3; section 9 here |
| 0 and 10 attainable without impossible proof, and never a stand-in for missing evidence | Met in the text. Each axis describes an ordinary life at 0 and at 10. How evaluators will use them is untested | Criteria, sections 2 and 3 |
| Half-point and confidence rules preserved; no averaging, false precision or composite | Half points: met. Confidence: the labels are kept and a guide is added, which can be dropped | Section 7; decision 12 |
| Overlaps of P/A/I, C/T, R/H and I/H tested on concepts | Met | Section 12 |
| Six priority cases treated with honest limits, no invented details, no new scores | Met. The Reapers can only pose a question, and the series of Yang and Hikigaya are on hold | Casebook, section 3 |
| Named examples and old ratings kept out of the evaluator text | Met. A script searched for the names and for version labels, and the text was read for them | Criteria |
| Candidate, rules in force, casebook and study design separate and recoverable | Met. Four new files; 1.2 is unchanged | This folder |
| Nothing live changed: no score, record, anchor, source, study run or merge | Met. The change adds these four files and touches nothing else | The pull request |

**This checklist says that the package is complete. It does not say that the criteria are valid.** That is for the owner's review and a separate study.
