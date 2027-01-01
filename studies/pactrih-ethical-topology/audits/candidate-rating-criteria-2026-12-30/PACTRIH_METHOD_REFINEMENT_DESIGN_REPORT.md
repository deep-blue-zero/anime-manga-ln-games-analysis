---
study: PACTRIH_ETHICAL_TOPOLOGY
artifact_type: method_design_report
scope: SEVEN_AXIS_RATING_CRITERIA
generation: V2.2
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
---

# Method refinement design report

This report explains why the [candidate rating criteria](PACTRIH_CANDIDATE_RATING_CRITERIA.md) were written, how they relate to the rules now in force, and what the owner would have to decide before they could be used. The candidate has no authority. No blind comparison has tested it, and nothing here shows that it gives better scores.

"1.2" means the rules in force, `PACTRIH-ASSESSMENT-1.2`. "Candidate" means the draft criteria. There have been three drafts: draft 1.0 of 2026-12-30, in commit `5d157f46`; draft 2.0 of 2026-12-31, in commit `e76c6268`; and draft 2.2 of 2027-01-01, which this report accompanies. Where a statement holds for one of them only, it says which. The number 2.1 was used once, for the study design and this report, when a third review led to changes in those two files alone. All four files now carry the number 2.2.

## 1. Main points

- **1.2 defines the seven questions and leaves the eleven numbers undefined.** It tells evaluators to start from whole numbers and never says what any whole number means. Its only guidance on the ends of the scale is a warning against them.
- **The rarity of 0 and 10 begins with the blind scorers.** In 952 blind judgments, no scorer proposed a 0 on any axis, and a 10 was proposed twice. Reconciliation did not remove them.
- **Two things happened at once when eleven older profiles were assessed again.** Scores on P, A, C, T and R fell in 45 of 55 cases and rose in one. Scores on I and H rose in 15 of 22. All eight endpoints disappeared and none appeared. A general pull toward the middle cannot explain the whole pattern (section 3).
- **None of this shows that the current assessor is wrong.** Different characters, narrower scopes, stricter evidence rules and generous older scores are all credible partial explanations. The record cannot separate them.
- **The candidate gives each axis one ordering question, eleven described values and a rule for every pair of neighbours.** It holds 0 and 10 to the same standard as the other values and says when each is right. Every value needs support of its own, so 1 and 9 no longer stand in for an endpoint that was tested too narrowly.
- **Draft 2.2 answers the question whether the text asks for more evidence than a judgment needs.** A fresh reader tried draft 2.0 on 45 new records of invented people. In all 15 records with few but telling scenes it led to the place that was meant, most often to 0 or 10. In five records of other kinds it did ask for too much. On I and H it also gave a character who crosses their last line a lower score than one who keeps it, although a higher score means that less holds them back. Both faults are corrected (section 12).
- **Thirteen choices need the owner's decision** (section 8). The draft works with one answer to each. Those answers are recommendations, and none is approved. Some boundaries are marked as guesses to be tested (section 9).
- **Adoption would need a blind comparison first.** The [calibration handoff](PACTRIH_CROSS_MODEL_CALIBRATION_HANDOFF.md) designs one with three texts, so that it can show the candidate to be wrong or longer than it needs to be. It has not been run.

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

Draft 2.0 was written at `main` `79654e7d471ccf86339e1f8d6ffb5f3f3cbe25e6`. None of these files had changed by then, nor had any other file of the study. The two reviews that it answers are comments on the pull request: the [automated review](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/1280#issuecomment-8237136068) and the [independent comparison](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/1280#issuecomment-8238302490). A [third review](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/1280#issuecomment-8245703227) examined draft 2.0 in commit `e76c6268` and named three gaps in the study design.

Draft 2.2 was written at `main` `a003f5ddb170ffee450e7854e21a79c0a78e4964`. The files in the table were still unchanged. A [fourth review](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/1280#issuecomment-8250566764) examined study design 2.1 in commit `9cd23e15` and named one more gap. Section 12 says what became of each finding.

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

**Where the pattern starts.** Two contexts score each profile blind before a third reconciles them. Across 68 assessments the blind scorers gave 952 scores. They proposed no 0 and two 10s, both on H. They agreed exactly on 379 of 476 axes. The pattern was therefore there before any score was reconciled.

Values beside the ends were not rare in the same way. The blind scorers gave 52 ones, 38 of them on H, and 13 nines. They never used 0.5 or 9.5, which 1.2 allows and the two earlier methods did not. Reconciliation did not pull scores inward either. In the 97 cases where the two scorers differed, the integrator took the value nearer to 5 in 46, the one farther from it in 50, and a value in between once.

**What the rule text gives them.** 1.2 calls whole numbers "the principal calibration anchors" and tells evaluators to "start from them". It describes none of them, and blind scorers may not see the published profiles that illustrate the scale. Each evaluator has to bring a private scale. The recorded reasons show this. They appeal to descriptions that no file contains, such as "the near-absolute constraint of the 9-10 anchors".

**Two different findings share one place.** H 0 was considered and rejected five times. All five reasons cite minor harms, the caution about quiet genres, or both. H is defined by *serious* harm, so a 1 has come to mean "some small hurts" and "untested" at once. P 9 was rejected nine times. In about half of these the reason was that recognition had not been shown under hostile conditions. In the rest a located failure contradicted it. The first is a statement about the record and the second is a statement about the character.

### The same eleven profiles, before and after

Eleven of the inherited v12 profiles have been assessed again and published with new scores. This allows a comparison of 77 pairs of scores for the same characters. It is a different body of evidence from the 952 blind scores above.

**What was compared.** Each baseline in [`inherited_successors.json`](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/79654e7d471ccf86339e1f8d6ffb5f3f3cbe25e6/studies/pactrih-ethical-topology/data/inherited_successors.json) was matched by name to its original v12 row in [`pactrih_scores.csv`](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/79654e7d471ccf86339e1f8d6ffb5f3f3cbe25e6/studies/pactrih-ethical-topology/data/pactrih_scores.csv), and the links from each successor to its predecessor were followed to the last one. Rin Shima was corrected twice and counts once. The table compares **original and latest**. The first three columns follow the score. The last three follow its distance from 5, which is a different thing: a move from 7 to 3 changes the score and leaves the distance as it was.

| Axis | Lower | Unchanged | Higher | Closer to 5 | Same distance | Farther from 5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| P | 8 | 3 | 0 | 6 | 5 | 0 |
| A | 9 | 1 | 1 | 8 | 1 | 2 |
| C | 8 | 3 | 0 | 7 | 3 | 1 |
| T | 9 | 2 | 0 | 9 | 2 | 0 |
| R | 11 | 0 | 0 | 9 | 0 | 2 |
| I | 1 | 2 | 8 | 4 | 3 | 4 |
| H | 2 | 2 | 7 | 4 | 2 | 5 |
| **All** | 48 | 13 | 16 | 47 | 16 | 14 |

- **Direction.** P, A, C, T and R fell 45 times and rose once, for Queen on A. I and H rose 15 times and fell three times.
- **Distance.** 47 scores moved closer to 5, 16 kept their distance and 14 moved away. On I and H, 8 of the 22 moved closer and 9 moved away. Of the 15 rises, 8 went toward 5, 6 away from it and one from one side to the other at the same distance.
- **Endpoints.** Eight of the 77 original scores were a 0 or a 10: P, C and T 10 twice each, A 10 once and H 0 once. None is left, and none is new.
- **High scores.** On P, A, C, T and R, 33 of the 55 originals were 8 to 10. All 33 fell, by 1.97 whole steps on average.
- **Low scores.** On I and H, 13 of the 22 originals were 4.5 or lower. Eleven rose at the first correction. **In the latest published values ten stand higher than the original and three are equal to it.** The difference is Rin Shima's I, which went from 1 to 2 and back to 1.

At the first correction only T and I look different, because Rin Shima's T also went from 2 to 3 and back. T then reads 9, 1, 1 and 10, 1, 0; I reads 1, 1, 9 and 5, 2, 4; all axes together 48, 11, 18 and 49, 14, 14. Statements about the published state use the latest value.

**R fell in all eleven**, and in two of them it moved away from 5.

| Character | Original R | Latest R |
| --- | ---: | ---: |
| Takina Inoue | 7 | 5 |
| Chisato Nishikigi | 8 | 7 |
| Majima | 5 | 3 |
| Go Gunhee | 9 | 6 |
| Sung Jinwoo | 7 | 5 |
| Rin Shima | 8 | 6 |
| Kōenji Rokusuke | 6 | 3 |
| Ayanokōji Kiyotaka | 8 | 5 |
| Lin Ling | 8 | 7 |
| Kanon Shibuya | 9 | 6 |
| Queen (To Be Hero X) | 8 | 5 |

**What this can and cannot show.** The numbers give a reason for a controlled test. They do not establish bias, a cause or the correct score.

- *Selection.* These profiles were opened again because their evidence had changed. All eleven latest corrections are recorded as `EVIDENCE_UPDATE`. They are not a sample of the hundred.
- *Changed evidence and scope.* The v12 rows record neither, so what changed cannot be measured. The latest values were given under two methods, six under 1.2 and five under 1.1.
- *Generous originals.* The older scores may have been too high on P, A, C, T and R and too low on I and H.
- *Related judgments.* Seven scores belong to one character and one set of readers. There are eleven independent cases at most, not 77.
- *An ordinal scale.* Distances from 5 and average steps describe how scores were coded. They are not amounts of anything.
- *Stage.* The shift was already there in the blind proposals for these profiles. Of their 110 scores on P, A, C, T and R, 90 were lower than the original row and 3 higher. Of the 44 on I and H, 30 were higher and 5 lower.

<details>
<summary>How to repeat the comparison</summary>

Save this as a file and run it with Python 3 inside a clone that has the commit. It prints both comparisons in the order of the table.

```python
import csv, io, json, subprocess
from collections import Counter
REV = "79654e7d471ccf86339e1f8d6ffb5f3f3cbe25e6"
ROOT = "studies/pactrih-ethical-topology/data/"
AXES = "PACTRIH"
read = lambda name: subprocess.run(["git", "show", f"{REV}:{ROOT}{name}"], check=True, capture_output=True).stdout.decode("utf-8")
v12 = list(csv.DictReader(io.StringIO(read("pactrih_scores.csv"))))[:100]
rows = {r["Character"]: {a: float(r[a]) for a in AXES} for r in v12}
assert len(rows) == 100                                   # names are unique among the v12 rows
chains, seen = {}, set()
for e in json.loads(read("inherited_successors.json"))["successors"]:
    chain = chains.setdefault(e["baseline_id"], [])
    assert e["predecessor_id"] == (chain[-1]["assessment_id"] if chain else e["baseline_id"])
    assert e["csv_character"] in rows and e["assessment_id"] not in seen
    assert not chain or chain[0]["csv_character"] == e["csv_character"]
    seen.add(e["assessment_id"]); chain.append(e)
assert len({c[0]["csv_character"] for c in chains.values()}) == len(chains) == 11
def compare(which):
    table = {a: Counter() for a in AXES}
    for chain in chains.values():
        old = rows[chain[0]["csv_character"]]; new = chain[which]["scores"]
        for a in AXES:
            d = new[a] - old[a]; m = abs(new[a] - 5) - abs(old[a] - 5)
            table[a]["lower" if d < 0 else "higher" if d > 0 else "unchanged"] += 1
            table[a]["closer" if m < 0 else "farther" if m > 0 else "same"] += 1
    return table
for label, which in (("original to latest", -1), ("original to first correction", 0)):
    t = compare(which); print(label)
    for a in AXES: print(" ", a, *(t[a][k] for k in ("lower", "unchanged", "higher", "closer", "same", "farther")))
    print("  All", *(sum(t[a][k] for a in AXES) for k in ("lower", "unchanged", "higher", "closer", "same", "farther")))
```

</details>

## 4. Competing explanations

None of these can be excluded, and several may be true together.

| Explanation | What supports it | What limits it |
| --- | --- | --- |
| **Evaluators avoid the ends of an undefined scale** | The pattern appears in blind scores. All explicit guidance on endpoints is cautionary | Caution may be right for these characters. No study has given the same evidence to evaluators with and without described endpoints |
| **The characters changed** | Rows from ordinary-life works have fewer endpoints in every group: 7 of 25 in v12, against 28 of 60 for the other character rows | The scheduled assessor is lower inside both classes: 0 of 35 and 1 of 26. Nines fell too, from 10.9% to 0.4% and from 15.7% to 3.3%. The two classes are rough and were assigned for this report |
| **Scope and sufficiency became stricter** | Scheduled rows are screened, bound to a period and required to state limits. The 100 v12 rows record no evidence or scope | A bounded scope does not by itself argue for a middle value |
| **Older scores used endpoints too freely** | In the 11 inherited rows that were reassessed, P, A, C, T and R had stood at 8–10 in 33 cases. All 33 fell, by 1.97 whole steps on average. I and H had stood at 4.5 or below in 13 cases. In the latest published values 10 of them are higher (11 at the first correction) | These rows were reopened because their evidence had changed, so they are not a fair sample. Some return toward the middle is expected in any second measurement |
| **The questions are read differently** | Recorded reasons contain private definitions, for example a "public mission" for T 9 | The record does not show how often this changed a score |
| **One general impression colours several axes** | On balance the corrections run in a less flattering direction on each of the seven axes: down on five, up on I and H | This is also what better evidence about flattering profiles would produce |
| **The workflow invites moderation** | Each axis must state limits and a credible alternative. The contexts behind any one assessment are separate, but they belong to a single model family: Claude in 66 of the 68, GPT in the other 2 | These requirements have good reasons, and their effect has not been tested |

**Calibration exercises.** Three exist. Each used one evaluator of the Claude family on a v13 row, under method 1.0, 1.1 and 1.2 in turn. Of 21 scores, 15 were lower than the published ones, 6 were equal and none was higher. The widest gap was three points, on H. The third exercise covered a narrower scope than the published row. Three exercises with different methods and scopes raise the question. They cannot answer it.

**What an experiment can separate.** The [handoff](PACTRIH_CROSS_MODEL_CALIBRATION_HANDOFF.md#1-what-the-study-is-for) puts these into four groups that predict different results: inadequate guidance, reluctance to use the ends, a shift on particular axes, and changed evidence or scope. It cannot test whether the older scores were too generous, because those judgments cannot be repeated.

The question for the criteria was therefore not how to obtain more endpoints. It was: *what located conduct would make each whole number, 0 and 10 included, the best description, and how can "not shown" be kept apart from "contradicted"?*

## 5. How the drafts were developed

### Draft 1.0, 2026-12-30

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
- That Rin Shima's inherited A stood at the maximum, and the test results for T and I that an earlier method review printed for fourteen characters. Seven of these have a published row: Rin Shima, Erwin Smith, Hange Zoë, Fujita Kotone, Kogane Mochiko, Akagi Yuina and, with both axes left unscored, Hitori Gotoh.
- The recorded reasons for rejecting values near the ends of the scale, with names hidden. John Paul's remained recognizable.

**Some sentences were written with a case in view.** Section 5 of the casebook lists them with the case that prompted each. None of those cases can test its own sentence. Two rules need particular scrutiny because John Paul's record may have shaped them:

- *Sparing the people for whose sake harm is done is not a line on H.* His published reason for rejecting H 9 says nearly the same. The rule was written after that reason had been read. Draft 2.0 has replaced it.
- *A turn at the end counts as a new state only when later choices have tested it.* His change of course in his last hours was known when this was chosen.

### Draft 2.0, 2026-12-31

**Draft 2.0 is not a blind text in any sense.** Its author is the author of draft 1.0. By the time of this revision that author had seen every published character score, the paired comparison in section 3 and both reviews. The freeze of draft 1.0 came before the scores were opened. No such claim can be made for draft 2.0, and readers who are new to the text do not undo what its author knows. Only a study with evaluators and packets that the author has never seen can test it.

| Step | What happened |
| --- | --- |
| 1 | The published data were compared again (section 3) and both reviews were read in full |
| 2 | The rules for every axis, all 77 anchors and all 70 boundary rules were gone through. Section 12 lists what changed |
| 3 | One-line cases about invented people were written, and the place meant for each was locked. Three fresh contexts, one after the other, placed them with nothing but the text. The text was corrected after each round (section 12) |
| 4 | A fresh context examined the study design and named 40 points. The design was rewritten. Another one compared the new design and this report with the criteria and named 49. These were worked in as well, and the decision rules were simulated again |
| 5 | The casebook and this report were revised to match. The last two readers then checked the corrections. They named 27 further points, and these were worked in |
| 6 | Two more fresh contexts placed a larger set of cases with the corrected text. The text was corrected once more. Both checked the result, and the points that they still found were worked in (section 12) |
| 7 | The third review was answered in the study design and in this report. A fresh context checked the answers and the code of the rules and named 36 points. It then checked the corrections twice and named 17 more points and after that another 16. All were worked in. The criteria and the casebook stayed as they were |

### Draft 2.2, 2027-01-01

Draft 2.2 has the same author and is no more blind than draft 2.0.

| Step | What happened |
| --- | --- |
| 1 | The fourth review was read, and with it the question whether the text confuses sufficient evidence with exhaustive evidence |
| 2 | Before any rule was changed, 45 new records of invented people were written to test that question. They hold few but telling scenes, many scenes that are alike, a single relationship, open disregard, beings made for one purpose, and dangers that others had joined. The place meant for each was locked. A fresh context then placed them with draft 2.0 |
| 3 | The text was changed where the answers showed a fault, and where a point about persons, responsibility or made beings held (section 12) |
| 4 | Five further contexts placed these and other records with five successive versions of the new text. In 842 of 848 placements the record stood where it was meant to stand. Grave faults that they named in the last version were mended afterwards (section 12) |
| 5 | The screening ledger was searched for real characters whose evidence supports only some axes. The study design took them in, and its rules were written as code and simulated again |
| 6 | A separate context checked the new study design, the code of its rules and this report twice. It named 19 points and then 14 more, and all were worked in (section 12) |

### Fingerprints

**How to recognize each draft.** The fingerprint covers the evaluator text only: all bytes between the line `<!-- BEGIN EVALUATOR TEXT -->` and the line `<!-- END EVALUATOR TEXT -->`, without those two lines, without blank lines at either end, and with one line feed after the last character. The file is UTF-8 with line feeds.

| Draft | SHA-256 of the evaluator text | Bytes |
| --- | --- | ---: |
| 1.0 | `e8c5286a0792844b9b9f0029dd8dff4a7f20930a02402d21352cf652822be984` | 69,478 |
| 2.0 | `d3341e7e80384330807b565ed74e3abb93f961cf3f5ff7dedbc547f7523422c1` | 86,281 |
| 2.2 | `1441eedc25a04eefb9360b06d035f2145d44ff09a7a1e5b079d7130555b50794` | 96,187 |

This command, run in the folder of this report, prints the fingerprint. On the file in commit `5d157f46` it gives the first value.

```sh
python3 -c 'import hashlib,re;t=open("PACTRIH_CANDIDATE_RATING_CRITERIA.md",encoding="utf-8").read();x=re.search("<!-- BEGIN EVALUATOR TEXT -->(.*?)<!-- END EVALUATOR TEXT -->",t,re.S)[1].strip("\n")+"\n";print(hashlib.sha256(x.encode()).hexdigest())'
```

## 6. How the candidate relates to 1.2

The seven traits, their names and their directions are unchanged. High C, T and R are still not praise, high I and H still mean more use and more acceptance of harm, and no total is formed. What changes is that each axis now has one question whose answers run from 0 to 10.

| | 1.2 asks | The candidate asks | What orders the scale | Difference in meaning |
| --- | --- | --- | --- | --- |
| **P** | Does this character recognize others as independently significant persons? | Who counts for the character as a person in their own right? | How many kinds of people count, and whether they still count when there is reason to overlook them | 1.2 leaves open whether breadth or depth matters more. The candidate lets breadth decide. Deep regard for one person and none for others stays at 3 |
| **A** | How far does this character honor other people's consent, refusal, boundaries and self-authorship? | What can another person's own say prevail over? | What gives way to it: convenience, a real wish, the conviction of knowing better, power | None intended. The candidate states two things that 1.2 leaves open: what an office covers, and the four conditions under which an emergency excuses an override |
| **C** | How reliably do norms bind the character against immediate advantage? | What can the character's own norms be relied on to prevail over? | How strong a pull they withstand and how regularly they withstand pulls of that strength, then how much of the consequential conduct they reach | "Reliably" can mean how often or against how much. The candidate asks for both together. It also says that conduct the character could not have withheld is no evidence of commitment |
| **T** | How far is conduct organized around ends beyond immediate personal appetite and local relationships? | How much of what the character lives for lies beyond themself and their own circle? | How much of the life the wider end organizes | "How far" can mean how wide or how central. The candidate uses width only to decide whether an end qualifies |
| **R** | Can the character recognize culpability, contradiction and competing claims, examine their premises, and reconsider them? | How far does the character let a moral question about themself go? | How deep the question goes: the charge, the act, the belief behind it, the belief they live by | "Can" may mean an ability that is never used. The candidate counts depth that the record shows. Once is enough for most values, and neither frequency nor reform adds to it |
| **I** | How readily are other people used as assets, leverage, resources or replaceable means? | When using someone would pay, what holds the character back? | Up to 5, what it takes before someone is used. Above 5, what is still exempt | A slip over a trifle no longer rules out 0. Under 1.2 "small everyday instances count at small magnitude". A serious manipulation that failed counts like one that worked |
| **H** | How much serious harm will the character inflict, permit or accept for their ends? | When someone's serious harm would serve the character, how far does the harm hold them back? | How strong a reason it takes, how grave the harm may be, on whom it may fall, and what still holds | The candidate measures the restraint and not the amount. Only serious harm counts, as in 1.2. Grave harm to uninvolved people belongs at 7 or above, unless it was forced or a last resort, was never more than a small risk, or was a lapse |

**Is any of this a change of construct?** Four of the seven differences could be called one, and each can be accepted or refused by itself: R from possible ability to demonstrated depth, T from width to centrality, the place of trifles on I, and the weight of the target beside the purpose at the upper end of H. Section 8 sets them out. Refusing one would mean rewriting that axis's anchors. The other axes would stand.

**The lower end of H is no longer one of them.** Draft 1.0 gave lesser hurts a place at 1 and 2, although 1.2 defines H by serious harm. Draft 2.0 goes back to the construct in force. Decision 13 asks whether the owner wants to leave it.

**What this means for published scores.** Published values were given without these descriptions. A 7 under the candidate and a 7 under 1.2 are therefore not known to mean the same, even where the question is unchanged. The 1.2 rows are already mixed in this respect: the inherited v12 rows have no recorded method at all.

## 7. What changes and what stays

### Changes

| Change | Reason | Kind |
| --- | --- | --- |
| Every whole number is described, and every pair of neighbours has a rule | 1.2 tells evaluators to start from whole numbers and describes none (section 3) | Addition |
| An anchor's short name is its deciding feature. The sentences after it only illustrate | Long descriptions invite counting how many sentences fit | New rule |
| 0 and 10 are held to the same standard as other values, with three stated conditions: varied tests, one of them strong, and no exception that marks a stopping point. A few telling scenes can meet them, and scenes that nobody has located are no reason against an end | 1.2 warns against inferring them and never says when they are right | New rule. **It takes the place of that warning.** Decision 1 |
| Open disregard: someone who says outright that something means nothing to them, means it and acts on it in more than one test can stand at 0 on P, A or C and at 10 on I or H, even if the tests were of one kind. What they did still has to be what the value describes. Professed regard never counts in this way | Such words reach beyond the occasions that are shown, and they are not said to look good. Without the rule a character who tells three petitioners that what they want weighs nothing with them had no score on A | New rule. Decision 1 |
| **Every value needs support of its own.** 1 and 9 may not be chosen because the tests were too alike. They need what the end beside them needs, except for one located exception. On R, which counts depth, one occasion can show them. Each axis says what a narrow record can show, and that is often `INSUFFICIENT` | Draft 1.0 allowed that use of 1 and 9. A located exception and a thin record then shared one place | New rule |
| **All three sufficiency labels are defined by whether a described value is shown.** `SUFFICIENT` needs more than one located choice that shows its deciding feature, and no doubt that leaves another place open. On T a pattern across contexts takes the place of choices, and on R one examination carried through is enough. In 1.2 the choices only have to bear on the axis. `SUFFICIENT_WITH_LIMITS` needs one described value to be shown. In 1.2 a supported direction is enough. `INSUFFICIENT` covers the rest | A direction fits several values, and the evaluator would have to guess among them | **Changes definitions in force.** The middle label becomes stricter, so more axes will be left unscored, above all low readings of I and H in thin records. Decision 1 |
| On I a slip over a trifle shows nothing, and an attempt counts by what it was meant to get and to take | 0 would otherwise ask for perfection, and luck would decide between two equal acts | **Takes the place of a rule in force:** "small everyday instances count at small magnitude". Decision 4 |
| Three kinds of doubt are kept apart: an open meaning, a clear direction with limited precision, and too little evidence | All three were answered with a nearby number | New rule |
| Six things that can stand between a record and an endpoint are kept apart: a stopping point, a lapse, a counter-pattern, a forced or mistaken act, an unresolved event, and a situation that never arose | The recorded reasons use "untested" and "exception" for several of these | New rule |
| Cost has four steps, measured by what the loss means to the character | A, C and I compare costs, and the words had no shared meaning | New rule |
| A lasting change is one settled way giving way to another. Each was kept up over some time and is shown well enough to be scored by itself. The evaluator reports it so that the packet can be divided, and never chooses the period. Until then the state that governed most of the located choices and most of the time is scored, and if none did, the axis is `INSUFFICIENT`. R counts the deepest question, wherever it falls. I and H are scored by the state that comes out higher, and only that state has to be scorable by itself | 1.2 asks for one bounded profile and wants a separate one when a character changes. It does not tell a scorer what to do when two states fall inside the packet. A rule by majority alone can bury a late development. On I and H one considered act is enough to rule out the low places, so a later habit of such acts must not bring them back | New rule. Decision 11 |
| An axis without a score still names the places that are left, for example "3 or lower" | `INSUFFICIENT` by itself reads as if nothing were known | New record |
| The rejected neighbour is marked "contradicted" or "not shown". The tests found and the quality of the evidence are recorded too | These are different findings, and 1.2 records them in the same words | New record |
| "Test" is defined as an occasion with a reason to act the other way, the character's own or one put before them. Each axis names its own, everyday ones included | Quiet works were discounted for lacking crises | Clarification |
| A record of one relationship can support A, C, R, I and H. On P it can support 0, 1 and 2 if the person is someone close, because these values ask whether anyone registers at all. From 3 up P also needs people outside it. Several people of different kinds can show 0 or 1 too, even if nobody close is among them, if more than one of them appealed to the character or was in distress. T needs coverage of what the character gives effort to | A narrow record is common for secondary figures. Draft 2.0 asked for a view of other people at every value of P | New rule. Decision 7 |
| "Person" covers any being shown to have a standpoint of its own, and people whom the character never meets | Fiction has nonhuman minds, and officials decide about strangers | Clarification |
| A says what an accepted office covers and what violence shows. An emergency excuses an override only if the danger was close or the person could not decide, no milder way was known, it went no further than the need, and the decision was handed back | Command and fighting had no stated place on A, and "emergency" alone would excuse too much | Clarification |
| H defines serious and grave harm, three degrees of risk, a slight reason, an aim that protects no one, "uninvolved" and severe compulsion. Whoever joins a dangerous undertaking has joined the dangers that they know, and no others. Someone whom the character pressed into service has joined nothing. A decision is judged by what was known, not by how it turned out. Ending one's own tie, winning fairly and hurting someone to spare that same person worse are not serious harm inflicted. Neither is a penalty short of grave harm that is in fair proportion to a proven wrong, or custody on good grounds until a fair hearing. The same holds for what people take on in a contest or in a fight that both sides seek, as long as grave harm was at most a small risk. Oppression shown to be doing serious harm is a threat to those who live under it | Readers of the draft drew these lines in different places | Clarification |
| On H a refusal counts whoever is spared, if the harm would have served and was declined because of what it was | Draft 1.0 left out the people whom the aim is meant to help. Someone can still have a real chance to sacrifice one of them | New rule |
| On I and H an only line that gave way when more was at stake still counts as one, and the place stays at 9. A line that was given up for no stronger reason does not count | In draft 2.0 crossing one's last line lowered the score by one, although a higher score means that less holds the character back | New rule. Decision 6 |
| On H grave harm to uninvolved people that was accepted only against something worse, with no other way known, stands at 7 if more could have been done to limit it. It does not matter whether it was the means or a side effect | One missing condition moved a rescuer from 5 to 8, level with someone who does the same for a wager | New rule. Decision 5 |
| On H a small risk of grave harm to someone uninvolved, run on a single occasion, stands at 2 if the character has refused more elsewhere, and shows no place by itself. Repeated or kept up, it stands at 5 | In draft 2.0 a guide who once crosses thin ice with children moved from 0 to 5, past a soldier who kills to defend a town | New rule. Decision 5 |
| On H killing or maiming an opponent for a slight reason stands at 6, even once. Relish for a fight that both sides sought is no slight reason | It stood at 5, level with a boy who once trips a runner | New rule. Decision 5 |
| On H harm done again in the same passing state is no lapse any more. Serious harm that could not well have been grave then stands at 5, and at 7 once it has become the character's settled way. Grave harm is placed by its reason and target, as anywhere else | In draft 2.0 someone who breaks an arm in a rage twice in ten years moved from 1 to 7, past someone who kills rivals for money | New rule. Decision 5 |
| On H letting harm happen counts if the danger was the character's to deal with, unless preventing it would have brought harm just as grave. If the danger was not theirs, it counts when helping particular people, or whoever came next, would have been cheap. Severe compulsion needs someone who demands the act | In draft 2.0 a carpenter who does not sell the workshop to pay for a stranger's operation stood at 8. Someone who pushed another person off a plank to save their own life stood at 3 | New rule. Decision 5 |
| On I one use of someone at a real cost stands at 4 and not at 5, however great the gain, if openings to something else they badly wanted were usually passed over | 5 is called *A low stake*, and such a record shows a very high one | New rule |
| On I putting someone's body, labour or life to use counts even if it was seized by force. Taking a thing by force does not, and neither does removing someone who stands in the way | In draft 2.0 a surgeon who has strangers seized for their organs could stand at 8 or have no score | Clarification |
| On T a pursuit is a wider end only if the character cares how it fares apart from their own part in it | Someone who lives for their own climbing, and for nothing else about it, fitted both 0 and 10 | Clarification |
| On R a question that was carried through to an answer goes beyond 6, even if the other side was left out. Only an answer that clears the character needs the other side to have been given real weight | Two passages pointed to 6 and to 9 | Clarification |
| A rule, an order or a policy that someone sets, or keeps up although they could end it, is their conduct toward everyone whom they know it to reach | Harm done through an institution had no stated place | Clarification |
| Programmed, possessed, compelled and group conduct counts only as far as it could have been withheld. T alone also counts a built-in purpose. If only the end is fixed, the means count on every axis, and the text names signs of a choice | 1.2 is silent on whether such conduct can show C. How someone decides can be seen in a record. Whether their will is free cannot | Extension |
| Where a rule of an axis conflicts with a general rule, the rule of the axis decides, except where the general rule is the one on lasting change or the one on open disregard. Otherwise both apply | Readers found records on which the two pointed to different values | New rule |
| A short guide says when confidence is `HIGH`, `MODERATE` or `LOW`. At 0 and 10, varied tests without an exception count as contradicting the neighbour, so an end can be held with high confidence | 1.2 names the labels and does not explain them | Addition to a rule that the brief asked to preserve. It can be dropped without touching anything else |

### Preserved

| Rule | How |
| --- | --- |
| Steps of 0.5; no definitions for the steps between whole numbers | Unchanged |
| The four conditions for a half point and the list of wrong reasons | The conditions are kept nearly word for word. The list is shorter in wording and has one more reason: a single sentence of the higher anchor fits |
| No averaging, including averages that happen to be whole numbers | Unchanged |
| Score, alternative, confidence and limits are separate records | Unchanged. The production fields stay as they are, and an evaluator uses the form they are given |
| The names of the three sufficiency labels; an unsupported axis is never filled | Unchanged. The definitions are not (see above) |
| Screening before scoring; all seven axes needed; the two independent reviews | Not touched. The candidate covers scoring only |
| Reading T by orientation or by priority; coverage before a low reading | Kept in substance |
| Reading I: what counts as use, what does not, real openings for a low reading | Kept in substance |
| One bounded period and version; later incapacity is not reform | Kept in substance |
| Reform is evidence for R and not a condition | Kept. Where the examination itself is shown, reform adds nothing to it |
| H is about serious harm. Willingness is not sadism, power, death toll or historical scale | Unchanged. Amusement can make a reason slight, and it adds nothing beyond that |

Three things in 1.2 would be replaced: the definitions of the sufficiency labels, the warning about extremes, and the rule that small everyday instances count on I. Nothing else is removed. Where the meaning of an axis shifts, section 6 says so. If the candidate were adopted, the sections of 1.2 on screening, integration, evaluators and lifecycle would stay as they are, except for the label definitions, which screening uses as well.

## 8. Decisions for the owner

The candidate had to answer each of these questions one way. **The answers in the third column are the author's working defaults.** They make the text complete enough to be read and checked. None of them is the owner's decision. Every answer can be reversed, and the last column says what would follow. The six marked † settle what an axis measures. They should be approved or refused separately from the rest.

| # | Question | The draft's answer, and why | The other answer | What hangs on it |
| ---: | --- | --- | --- | --- |
| 1 | What must be shown for a 0 or 10, and what happens when it is not? | Varied tests, one of them strong, and no exception. A few telling scenes can hold them. A situation that never arises is a limit and not a mark against the endpoint; otherwise few works could ever support one. If someone says outright that the matter means nothing to them, means it and acts on it, tests of one kind are enough. 1 and 9 need the same variety, and in addition an exception that can be located. R is different, because it counts depth: one occasion can show 1 or 9. If the tests were too alike, neither the end nor its neighbour is shown. The evaluator then gives the value that is shown, or none | Keep 1.2's caution, so that a record without extreme trials stops at 1 or 9. Or keep draft 1.0, which used 1 and 9 for narrow records. Or drop the rule on open disregard, so that a character's own words never complete the evidence | How often endpoints appear, above all in quiet works. How many axes are left unscored, because `SUFFICIENT_WITH_LIMITS` becomes stricter |
| 2 † | **R:** demonstrated depth, usual practice or possible ability? | Depth that the record shows. One examination carried through is enough for most values. How often it happens, how much is narrated and whether the character reforms make no difference. An ability never turned on oneself does not count, because it is hard to tell from intelligence | Score the usual practice, so that one deep moment does not outweigh years of evasion. Or score the ability | Perceptive characters who do not examine themselves, and characters with one late reckoning |
| 3 † | **T:** does a larger cause score higher? | No. Width decides only whether an end reaches beyond the circle. After that the score follows how much of the life it organizes. Otherwise T would measure the setting | Let scale raise the score | A parish archivist and a statesman can both reach 10 |
| 4 † | **I:** does a slip over a trifle rule out 0? | No, if both what it was meant to get and what it would have taken are small. Otherwise 0 would ask for perfection. A serious manipulation that failed counts in full | Yes, as 1.2 suggests: "small everyday instances count at small magnitude" | Whether I 0 is attainable. It has never been published |
| 5 † | **H, upper end:** what decides first, the reason or the person harmed? | Both are read together. Grave harm to uninvolved people is 7 or above, except under severe compulsion, which is 3, and in three ways that stand at 5: as a last resort against something worse, as a small risk that was repeated or kept up, and in a lapse that could well have done it. Serious harm for a slight reason, more than once, is 7 even if nobody uninvolved comes to grave harm. Killing an opponent for a slight reason is 6, even once. Grave harm to them accepted only against something worse is 7 and not 8 when it was no last resort. Whoever joined has joined the dangers that they knew | *Target first.* Grave harm to uninvolved people is always 7 or above, and nothing else is. This is the strongest rival. It has no disputed exception, but it places a reluctant commander above someone who hurts people for amusement | Commanders in war stories. People who harm for almost nothing. See the trade-offs below |
| 6 | **H:** does it count as a line when someone spares a person whom the aim is meant to help? | Yes, if the character knew an effective way, could have taken it and declined it because of the harm. No, if the harm would have gained nothing or defeated the aim. An only line that gave way at a higher stake still counts, here and on I | Never, as in draft 1.0, because nobody would harm the people they are trying to help. Or always, because someone was spared | Every place on H that asks for a line, and above all the step from 9 to 10 for characters with a cause |
| 7 † | **P:** can depth make up for breadth? | No. Full regard for one person and none for others stays at 3. One close person is enough to show 0, 1 or 2, because these ask whether anyone registers at all. A single stranger or captive is not. Several people of different kinds are enough for 0 or 1 | Deep regard could reach the middle of the scale. Or every value asks for a view of other people, as in draft 2.0 | Devoted characters with a small circle. Abusers who are seen only at home |
| 8 | **A:** may a high score include an override? | Yes, if the danger was close or the person could not decide, no milder way was known, the override went no further than the need and the decision was handed back. A decision that an accepted office covers is no override. Where people had no choice about the office, as with conscripts, the question is what room the character left them | Every override counts | Parents, medics, officers |
| 9 | **C:** strength, reliability or both? | Both: how strong a pull, and how regularly norms held against pulls of that strength. One heroic occasion lifts someone who usually gives way for less to 4 and no further. Conduct that could not have been withheld is not evidence, so programmed obedience is `INSUFFICIENT`. Promises and debts of the character's own still count | Strength alone, by the hardest trial won. Or frequency alone, whatever the reason | People with one great act and many failures, people who keep many small rules, artificial and possessed characters |
| 10 | What should a record hold besides the score? | The rival, whether it was contradicted or only not shown, the tests found and the kinds that never arose, the quality of the evidence, and the limits, which name the places that are only not shown. An axis without a score names the places that are left. Different findings then stop looking alike | Leave it to the rationale. Or print those places beside the score, for example "8, with 9 and 10 not shown". A margin such as ±1 would not fit an ordinal scale, and the draft rules it out | The record format, or at least a drafting convention |
| 11 | What happens when a character changes inside the scope? | The evaluator reports a lasting change with its turning point and the later choices that tested it. Whoever prepares the packet decides whether to divide it. Until then the state that governed most of the located choices and most of the time is scored. If none did, the axis is `INSUFFICIENT`. R takes the deepest question, and I and H the state that comes out higher. An evaluator who could choose the period could choose the score | Always score the later state, or always treat the packet as one period. Or use the governing state on I and H too | Characters with a turning point, and the work of dividing packets. The choice weighs most on H. Someone who ruined families for five years and refused to for the next twenty stands at 6, with a flag, until the packet is divided. By the state that governed most of the scope they would stand at 0. In the study the packet builder divides the packets of real profiles beforehand, so for them the rule matters only where the builder missed a change. The invented contrast *Change over time* tests the rule by itself |
| 12 | Should the rules say what each confidence label means? | Yes, as a guide, tied to whether the neighbours were contradicted | Keep the bare labels, as 1.2 does | Comparability of confidence across records |
| 13 † | **H, lower end:** do lesser hurts count? | No. Only serious harm and real risks of it count, as in 1.2. Someone who refuses serious harm at a cost stays at 0 even if they disappoint people on purpose. Giving something up to spare someone a lesser hurt supports a low place, but only beside a refusal of serious harm or of more than a small risk of it | Yes, with a place at 1 and 2, as in draft 1.0. At its lower end H would then be about hurting people in general | Low H in quiet works. In the blind stage 38 of 52 ones were on H |

**How the decisions depend on each other**

| Decisions | Dependence |
| --- | --- |
| 2, 3, 4, 5, 7, 13 | Each settles what one axis measures, and each stands by itself. All come before any study text is frozen |
| 5 and 13 | Independent. 13 concerns 0 to 2 on H and 5 concerns 5 to 8. Every combination is possible, and each has its own contrast in the study |
| 6 and 5 | A line matters from 7 upward under either answer to 5 |
| 1 with 4 and 13 | Together they decide whether 0 on I and H can be reached at all |
| 1 with the study | Arm B prints the answer to 1 without its exception for R and without the rule on open disregard. Another answer changes sections 2, 3, 5 and 10 of the handoff: the text of B, the test of the rule, the packets for the ends, and the limit on values beside them |
| 10 and 12 | Both use the difference between contradicted and not shown. Either can be dropped without touching an anchor |
| 2 and 11 | If R counts demonstrated depth, a late examination counts without dividing the packet. If it counts the usual practice, 11 applies to R as well |
| 8 and 9 | Stand by themselves |

**H above 4, in one view.** This is the hardest choice in the draft, so the rule, its strongest rival and the price of each are set side by side.

| Case | The draft | Target first |
| --- | --- | --- |
| A commander accepts a grave risk to civilians to avert a worse catastrophe, after looking for another way and at a cost to the plan | 5 | 7 or above |
| The same commander, who could limit the harm and does not | 7 | 7 or above |
| The same commander, who never asks whether there is another way | 7 if the deaths are a side effect and something is done to limit them, otherwise usually 8 | 7 or above |
| A gang boss has rivals maimed as a matter of business and keeps bystanders out of it | 6 | 6 or below |
| Someone does serious harm short of grave for amusement, more than once, and stops at grave harm to bystanders | 7 | 6 or below |

Under the rival the reluctant commander in the first row stands above the amused tormentor in the last. The draft's rule avoids that order. It pays with a steep step, because one disputed condition moves the commander by two places or more. It also ranks the amused tormentor above the gang boss. The rival is easier to apply and has no such step, but whether a character reaches 7 then depends on severity and target alone and never on the reason. A third answer would leave 7 to the target and move slight reasons to 6. That removes the second oddity and gives up the difference between harm for gain and harm for nothing. H stays one coordinate under all three, with no weighted sub-scores.

**Recommendation.** Settle 2 to 5, 7 and 13 first, then 1. The study needs these seven. The other six can be tested as drafted and settled with the result.

**Questions outside this draft.** The criteria say what a score needs. Other rules in force decide what may be scored at all, and the draft leaves them alone. Four of them bear on how much evidence is asked for.

| Question | What holds today |
| --- | --- |
| May a small packet of located scenes support a profile, although the work has not been read in full? | The eligibility protocol asks for a bounded scope and for current evidence with located conduct. It does not ask for a complete reading. In practice the evidence comes from full readings |
| May secondary sources support a score? | Not by themselves. Gate E2 asks for evidence that is current in the repository and traces to located conduct. A case that rests on reputation, wikis or a model's memory fails it. Such sources can point to scenes |
| Must one unsupported axis keep the other six from being scored? | Yes. The disposition is `PARTIALLY_SUPPORTED`, and nothing is published. A stricter middle label would make this happen more often |
| How is a collective assessed? | Not at all under the present method. The Reapers are the case in the casebook |

## 9. Boundaries that are still guesses

Each pair below has a rule. The rule follows from the axis question, but nothing yet shows that independent evaluators can apply it the same way. The study design compares these pairs with the rest.

| Axis | Pair | Why it is uncertain |
| --- | --- | --- |
| All but T and R | The end, on alike tests, by open disregard | Turns on whether the character means what they say or wants to frighten, provoke or impress |
| P | 1, 2 and 3 | They separate characters with very little regard for anyone. Records rarely hold enough to tell a moment from an attachment. Who counts as close decides whether one person is enough |
| P | 6 and 7 | Turns on whether the people overlooked have something in common. With two or three failures a pattern is easy to imagine |
| P | 8 and 9 | "One named exception" and "scattered failures" may differ only by how many scenes the work shows |
| A | 5 and 6 | An area in which someone always overrides, and overriding when the stake is high, can look the same when the stakes cluster in one area |
| C | 1 and 2 | Rests on very small costs |
| C | 4 and 5 | Asks what explains the pattern, norm or mood. That is an interpretation, not an observation |
| C | 6, 7 and 8 | "More often than not" and "as a rule" need several serious trials. Few records hold them |
| T | 6, 7 and 8 | "Most of the important turns" and "arranged around it" need a judgment about a whole life |
| R | 3, 4 and 5 | Feeling, admission and understanding often come in one scene |
| R | 6 and 7 | Stories tend to supply a prompt. Whether someone would have asked unprompted may not be visible |
| I | 0 and 1 | Turns on whether a slip was a trifle or was meant to get something of consequence |
| I | 5 and 6 | The two halves of the scale meet here. Below, the question is what it takes. Above, it is what is exempt |
| I | 7 and 8; 9 and 10 | A line that held must be told from a line that was never tried |
| H | 0, 1 and 2 | Turn on whether a small but real risk was knowingly run, and how often. Records seldom say what a character knew about a small risk |
| H | 2 and 5 | A small risk belongs at 1 or 2. If the harm would be grave and fall on someone uninvolved, it belongs at 2 when it was run on a single occasion and more was refused elsewhere, and at 5 when it was repeated or kept up. A substantial one is the harm itself and leads to 3 or higher, and to 5 or higher for an aim that protects no one. The word that describes the risk decides |
| H | 3, 4 and 5 | Stopping, protecting and gaining are clear in examples and mixed in war |
| H | 5 against 7 and 8 | A last resort asks for three things: a worse threat, no other way, and whatever could be seen to do to limit the harm. Records seldom show all three. If only the third is missing, the place is 7. If one of the others is, the place between 7 and 8 turns on whether the harm was the means or a side effect, and on what limited it |
| H | 5 and 6 | They differ in whether serious harm has also been refused. Short records seldom show a refusal |
| H, I | 8, 9 and 10 | Few characters are shown at an occasion where a line would have shown itself. Whether a line bent or never was one turns on whether more was at stake the second time |

If the study shows that a pair cannot be told apart, the remedy is a better rule or an honest statement that the difference is weak. The scale itself would keep its eleven values.

## 10. Trade-offs and ways this could fail

| Risk | Why it could happen | What would show it |
| --- | --- | --- |
| **Too many endpoints** | The text says when they are right, and has a rule of its own in place of 1.2's warning | Endpoints whose cited facts do not meet the three conditions |
| **Too few scores** | Every value needs support, and the middle sufficiency label is stricter. Low values on I and H are lost first, because a record without real openings no longer supports them. Under the eligibility rules one unsupported axis keeps the whole profile from being scored | `INSUFFICIENT` on axes that the reference panel finds supported (D3 in the handoff) |
| **Asking for too much** | The text names many conditions. An evaluator may treat them as a list to be filled, and withhold a value that a few telling scenes show | Endpoints given in long records and not in short ones, or in violent works and not in quiet ones (D1 in the handoff). Supported axes of partly supported characters left open (D3) |
| **Words taken for conduct** | The rule on open disregard lets a declaration complete the evidence. A boast or a threat could be taken for one | Endpoints that rest on a line of dialogue and one kind of deed |
| **Hunting for exceptions, or hiding at 9** | One exception separates 9 from 10, so a small miss can become decisive. The text no longer lets 1 and 9 stand for a narrow record, but evaluators may still use them that way | 1s and 9s whose named exception is trivial or not located |
| **Steep steps on H** | Last resort or price, small or substantial risk, slight or sufficient reason: one word can move the score by two places or more | Disagreements of two or more that turn on one of these words |
| **Matching phrases** | Anchors have vivid short names. An evaluator may look for the scene that sounds like one | Rationales that quote an anchor and cite no test |
| **Precision the evidence lacks** | Every value has a description, so every value looks available | Confident choices between pairs listed in section 9 |
| **Narrowing the scope until an endpoint fits** | Endpoints depend on the scope | Scopes that leave out a relationship or a period without a reason |
| **Hidden mixtures** | H and I each order more than one thing, for example purpose and target on H. A single ladder hides which of them placed the character | Equal scores with unrelated rationales (*Shared grounds* in the handoff) |
| **Length** | The candidate has about 17,300 words, up from 12,200 in draft 1.0 and 15,400 in draft 2.0, markup not counted. The parts of 1.2 that a scorer uses have about 3,000. It may be read unevenly or crowd out evidence | Weaker citations, or differences by order of axes |
| **A quiet-life slant** | Examples were chosen from ordinary life, to show that 0 and 10 do not need drama. War and crime may be underdescribed | Larger disagreement in violent works |
| **One author** | A Claude-family session wrote all drafts, and contexts of the same family checked them. Shared blind spots are likely. The author now also knows every published score | A gain that appears only for Claude |
| **Broken comparability** | Published values were given without these descriptions | Readers who compare a candidate score with a 1.2 score |

The main trade-off is deliberate. The candidate accepts more text and firmer rules in return for reasons that can be checked. If shorter guidance does as well, the shorter guidance should win. Arm B of the study design tests this. It adds about 370 words to 1.2.

## 11. What adoption would require

Nothing in this list has been done. Each item would need its own approval.

| Item | Consequence |
| --- | --- |
| **A blind comparison** | The current policy requires one before the rules change, with a stated reason and a record of disagreements. The [handoff](PACTRIH_CROSS_MODEL_CALIBRATION_HANDOFF.md) designs it. The change to 1.2 on 2026-12-22 was merged under an owner exception to this requirement |
| **Method version** | A new version declared in the [eligibility protocol](../../methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md), with the scoring protocol rewritten and its fingerprint updated in the release files |
| **Sufficiency** | The three labels are defined in the eligibility protocol, and screening uses them as well. A stricter middle label would have to apply there too. Otherwise screening would admit axes that scoring then refuses |
| **Open screenings** | A change of method reopens unscored screenings (`METHOD_CHANGED_RESCREEN`). Published scores keep the version under which they were given |
| **Published scores** | No automatic change. Whether any row should be reassessed under new rules is a separate decision. Until then two meanings would stand side by side, and readers would have to be told |
| **Tools and schemas** | The 21 permitted values do not change, so the [scale module](../../../../tools/pactrih_scale.py) stays. Fields for the rival and why it lost, the tests found and the quality of the evidence would need a new schema version and a validator change |
| **Assessor instructions** | The scheduled prompt and runbook would have to name the new text |
| **Blind packets** | If the criteria move out of `audits/`, the list of files withheld from evaluators must be checked again. The casebook and this report must stay withheld |
| **Calibration records** | Comparisons are valid only within one method version. The anchor bank's expected patterns would have to be written again, blind |
| **Half-point experiment** | It was designed for the method in force and has not been run. It would need a new baseline |
| **Reader documentation** | The study entrypoint, the data guide and the atlas text describe the method and would need matching changes |

**One observation on the calibration in force.** The anchor bank marks seven profiles as ready for a blind exercise. On 2026-12-30 only three of them could be used: Fujita Kotone, Hawks and Sensei, each of which has been used once. Rudeus and Regulus are on an evaluation hold. Validation would refuse a new record on Ernst Zimmerman or Erwin Smith, because at least one cited file is not classified as current authority. The queue names Ernst, Rudeus and Regulus as the next three. Nothing was changed here. The owner may want the missing metadata added or other anchors bound.

## 12. Reviews and checks

### What became of the review findings

The first two reviews examined draft 1.0 in commit `5d157f46`, the third draft 2.0 in commit `e76c6268`, and the fourth study design 2.1 in commit `9cd23e15`. "Rules" is the [candidate text](PACTRIH_CANDIDATE_RATING_CRITERIA.md), "casebook" the [illustrative casebook](PACTRIH_ILLUSTRATIVE_CASEBOOK.md) and "handoff" the [study design](PACTRIH_CROSS_MODEL_CALIBRATION_HANDOFF.md). A decision number means that the draft contains a working answer and the owner has not decided.

**Automated review**

| Finding | What was done | Where | How it was checked | Open for the owner |
| --- | --- | --- | --- | --- |
| Minor hurts lowered H 0, although 1.2 is about serious harm. The change had no decision of its own | Lesser hurts no longer count on H, by accident or on purpose. 0 to 2 are rebuilt around refusing serious harm and real risks of it | Rules, H. Handoff, section 5: a pair that differs only in small, deliberate disappointments | Invented cases. Small promises broken on purpose left 0 at 0. Giving something up to spare someone a small hurt supported no score alone, and 0 once serious harm had been refused as well | 13, independent of 5 |
| D1 and D7 could be passed by giving no endpoint. No minimum, no measure of missed endpoints, two different standards | One panel is the reference for all texts. Endpoints found and wrong endpoints each have limits, minimum numbers of cases and a rule for empty denominators. Compliance with a text's own rule is reported apart. D7 divides its work between new invented packets and the reserve. Too little evidence gives *cannot tell* | Handoff, sections 3, 9 and 10 | 49 edge cases on paper (section 11 of the handoff). In 2,000 simulated studies a text without endpoints was never referred to the owner | The limits themselves |
| Sparing a beneficiary never counted as a line | It counts if an effective way was known, open and declined because of the harm. It does not count if the harm would have gained nothing or defeated the aim | Rules, H, "What counts as a line". Casebook, John Paul. Handoff, section 5, "Beneficiary" | Invented cases. Sparing a disciple who would have served as well was a line. Sparing the people whose deaths would have ended the cause was none | 6 |

**Independent comparison**

| Finding | What was done | Where | How it was checked | Open for the owner |
| --- | --- | --- | --- | --- |
| Paired comparison of eleven profiles. The basis of "11 of 13 rose" was not named | The comparison was repeated from the data. Direction and distance are reported apart. Section 4 and the summaries now use the latest values: ten of 13 | Sections 1, 3 and 4 | All 42 figures of the table, the R pairs, the 33 declines and the endpoints were reproduced. The printed code was run from this file | None |
| Third arm in the pilot, constructs settled first | Three arms are required, and B's added text is printed. The decisions that settle a construct come before any freeze | Handoff, sections 2, 6 and 14. Section 8 here | The edge cases include equal arms and a silent 1.2 | 2 to 5, 7, 13 |
| Measure direction and compression apart | Direction, movement relative to 5, dispersion, noise, and each of 0, 0.5, 1, 9, 9.5 and 10 by itself | Handoff, section 9 | Reading | None |
| Test both ends of every axis, with stable controls, missed and unsupported endpoints, minimum numbers and separate confirmation | One story for each of the 14 ends in the pilot, three in the main study and two in the confirmation. Further pairs of packets differ in one thing. In the main study 38 such pairs count for both new texts: 18 should move the score and 20 should not. Another 23 rest on the candidate's own rules and count for it alone | Handoff, sections 5, 6 and 10 | A script counts the packets. In a simulation with one story for each end, a text that finds 80% of the shown endpoints failed D1 in a third of the studies. With three stories it almost never did | The size of the study |
| Vary the amount of evidence apart from its content | Two series of 3, 10 and 30 entries, and ten entries that retell three events | Handoff, section 5 | Reading. The stories stop short of the ends. At an end, a score could only move one way | None |
| Declining hard cases could buy agreement | Keeping supported axes scored is a condition. Thin records are included. Agreement is compared on matched units, and a gain has to hold once more with the dropped ones counted as no change | Handoff, section 9, and D2, D3 and "Two ways to show a gain" in section 10 | Six edge cases. Simulation of the retention rule and of selective refusals | The limits |
| The fallback gave 1 and 9 to narrow records | Removed. Every value needs a feature that is shown. The study tests whether 1 and 9 are still used as a refuge | Rules, section 2. Handoff, D1 | Invented cases. Narrow records were placed between 2 and 8 or left unscored, and never at 1 or 9. R is the exception, because it counts depth | 1 |
| Record contradicted or not shown, opportunities, quality and uncertainty in structured form | The rules ask for them. In the study, readers code them afterwards for all arms, because a field would teach 1.2's evaluators the candidate's rule. No production schema is changed | Rules, section 5. Handoff, section 3 | Reading | 10 |
| R: depth apart from frequency, access and reform. Coherent periods where change is lasting | Depth alone decides. A lasting, tested change is reported so that the packet can be divided. **One departure:** until it is divided, the state that governed most of the located choices and most of the time is still scored, because an evaluator who picks the period can pick the score. If none did, the axis is `INSUFFICIENT`. In draft 2.2, I and H take the state that comes out higher. The alternative is to divide the packet before anyone scores it. The handoff has the packet builder do that in the study, on the strength of 1.2's own rule about changed characters | Rules, R and "Conduct that varies or changes". Casebook, Hachiman and John Paul. Handoff, sections 3 and 5 | Invented cases. The same night of self-examination was placed at 9 with and without reform. Two states of equal weight gave `INSUFFICIENT` and a flag | 2, 11 |
| H: risk against outcome, the Hawks entry, identical decisions with different luck, the floor at 7 | A decision is judged by what was known. Three degrees of risk are defined. The Hawks entry no longer asks for realized harm. A table orders reason, severity and target. A last resort stands at 5. A slight reason that was enough more than once stands at 7 | Rules, H. Casebook, Hawks. Section 8, "H above 4". Handoff, section 5 | Invented cases. The same order was placed at 5 whether people died or luck spared them, and at 7 when no other way had been sought. Repeated cruelty for fun was placed at 7 | 5 |
| Keep breadth on P and the organizing role on T | Kept. Both sections now say what a narrow record can show | Rules, P and T | Invented cases. In draft 2.0 a marriage without other people supported no score on P. In draft 2.2 it can show 0 to 2. A life seen only at work stopped at 7 on T | 3, 7 |
| A: emergencies must be necessary, proportionate and end with the decision handed back | Four conditions. If one fails, the override counts | Rules, A, "Emergency". Handoff, section 5 | Invented cases. A rescue against someone's will that met all four conditions left 10 at 10 | 8 |
| C: strength and reliability | Both are in the question and in the names of the anchors 3 to 8 | Rules, C | Invented cases. One heroic promise beside many dropped ones was placed at 4, and three serious trials without a loss at 8 | 9 |
| I: a trivial lapse is not a failed serious manipulation | An attempt is judged by what it was meant to get and would have taken | Rules, I, "Attempts and trifles" | Invented cases. Flattery for a trifle left 0 at 0. A threat for a great gain that failed by chance was placed at 5. In draft 2.2 it stands at 4, because the same man had passed over other good openings | 4 |
| Hayato meets Obata as well | Corrected. The limit is now that others are met only in dealings about Saki or his debt | Casebook, Hayato | Chapter 4, lines 2978 to 2986, was read again | None |
| No published score follows from the comparison | None was changed or proposed | — | The change set holds four files | None |

**Third review, of the study design**

It found the three points of the automated review addressed in principle and named three new ones. All three are right. None of them concerns the criteria.

| Finding | What was done | Where | How it was checked | Open for the owner |
| --- | --- | --- | --- | --- |
| Giving the opposite end where an endpoint is shown was a miss and nothing more. Where an exception is located, any answer short of the end passed | An answer on the other side of 5 from the end to which all readers point is now an error of its own, whether it is an endpoint or not. The limit is 5% of the answers. On packets with a shown endpoint, the low ends, the high ends, each single end and each model family have limits of their own, and the opposite end is reported by itself. Where an exception is located, at least 70% of the answers have to lie where the readers put the record: up to two steps from the end, or further in | Handoff, section 9 and D1 in section 10 | The review's example of 100 right and 26 opposite answers passed every earlier part of D1. It is now rejected, and so is the same example with the 26 half a step short of the opposite end. Three new edge cases and two new lines in the simulation | The limits |
| The check without the reader of the same family could not change a verdict, because the reference takes three equal readings | The check is gone. No model on the panel may come from a family that scores. A new check puts back the packets on which two of three readers agree. It covers the new texts, A and the gain on endpoints. It can change a verdict, but it can never help a text to a gain. An error that all readers share stays invisible, and the handoff says so | Handoff, sections 3 and 8 | One new edge case, in which the verdict changes. The code tests the rule for A in both directions | Whether to add a second panel made up of people alone |
| Agreement was compared on axes that both texts had scored. These could rest on different families or runs | Every comparison uses one unit: an axis of a profile, a pair of families and one run of each. All four scores have to exist. Coverage is reported in the same units, and below two thirds the verdict is *cannot tell*. A gain is computed again with lost units counted as no change, and that figure is kept apart. A comparison of B with C follows the same rules. In every other comparison, too, the same family has to have answered the same packet under both texts | Handoff, section 9, and D3, D6, D7 and the gains in section 10 | Three new edge cases and one new line in the simulation. In one of the cases, refusing the hard axes makes families look closer, 0.6 steps apart and not 0.8. On matched units nothing changes | The minimum for coverage |

The review also asked that A, B and C be read as a comparison and not as the isolation of each change. Section 2 of the handoff now says this outright.

**Fourth review, of the study design**

It found the third review's points resolved and named one new gap. It is right about that gap too.

| Finding | What was done | Where | How it was checked | Open for the owner |
| --- | --- | --- | --- | --- |
| **False support on real characters had no limit.** D2 looked at invented thin packets only, and D3 only at supported axes. A text could have scored unsupported axes of real characters and still been referred | D2 has a second part. It counts every axis of a real character for which all three panel readers find no support. At most 20% of these may be scored, and at most ten points more than under A. The test profiles count here, as the review asked. They were chosen because all seven axes had been found supported, so they may add few cases or none. At least ten characters whose evidence supports only some axes were therefore added, for one run each. The assessor's screenings hold 15 who fit, with 42 axes called unsupported. With fewer than 12 cases this part cannot be *met*. With fewer than six, or none, it is *cannot tell*: untested, which is no success. A text that scores more than half of the cases on one axis, or in one of the two groups, gets no decision either | Handoff, section 4, "Partly supported characters", and D2 in section 10 | Five edge cases. In one, a text passes on the thin packets and scores every such axis. In another it does so in the test profiles alone. In a third only two such characters are left. One line in the simulation: a text that scores 40% of these axes is rejected in 91 of 100 studies and never referred | Whether to include the added characters, and the limits |
| **A rationale could cite what the packet does not say.** The share of grounded rationales was a measure without a limit | D5 has two more parts. They use the 486 rationales of the test profiles that are read anyway. Two places are judged in each: the one named first for the score and the one named first against it. The share of grounded rationales may be at most ten points lower than under A, on the axes that both texts scored. At most 10% of everything that the text scored may hold a serious error, and at most five points more than under A. Each model family has a limit of its own for serious errors. What a text scores and A leaves open counts here too. A serious error is a place that does not exist, does not say what is reported, says the opposite, or shows someone else's conduct as the character's | Handoff, section 3, and D5 and D6 in section 10 | Three edge cases and one line in the simulation: a text with serious errors in 15% of its rationales is sent back in 63 of 100 studies and referred in one | The limits |

The review did not ask for more contexts. The ten characters cost 90 and the five new contrasts 81. Second packets and narrower periods now get one run where they had two. The full plan grows from 5,130 to 5,265 contexts. If the owner decides against these parts, section 14 of the handoff says how a referral would have to be worded.

**Does the text ask for more than a judgment needs?**

The question came with several suggestions. They were compared with the text of draft 2.0 clause by clause, and where it was unclear what the text would do, the fresh reader's answers decided.

| Point | Finding | What was done |
| --- | --- | --- |
| Sufficient is not exhaustive | Draft 2.0 already said that no complete life story and no imaginable test is missing from an end. In all 15 records with few but telling scenes it led to the place that was meant. In five others it withheld what a careful reader would see: a regent who tells everyone that their wishes weigh nothing, a husband and a son each seen with one person, a machine that lives for one end, and a killer who writes that he would spare no one | The principle is stated outright: what counts is what the scenes can tell apart. The five records now have the place that they show |
| The end could never be held with high confidence | True. The guide tied `HIGH` to a contradicted neighbour, and at an end the neighbour could look merely untested | Varied tests without an exception now count as contradicting it |
| P asks more of a single relationship than I and H do | Partly right. I and H ask how far something goes, and one relationship can show that. P asks who counts, so from 3 up others have to be seen. 0 to 2 ask only whether anyone registers | 0 to 2 can now be shown on one close person, and 0 or 1 on several people of different kinds, if more than one of them appealed or was in distress. Decision 7 |
| One exception decides between 9 and 10, which is brittle | Mostly covered: an exception has to be located, a lapse is none, and a missed scene is no exception. The question led to a real fault on I and H. Crossing one's last line lowered the score | Corrected (section 7). A similar jump at the lower end of H is smaller now: one small risk of a death leads from 0 to 2 and no longer to 5 |
| H has to name who is responsible for what | Six of seven kinds of responsibility had a place. Missing was how far someone who joins has accepted the danger | Added. Toward those who command them, soldiers have joined only dangers that they know and that serve what their side is fighting for, and others that they freely took on. Someone pressed into service has joined nothing. Harm done through a rule or a policy is now named as well |
| Beings made for a purpose may still choose | Right. The text said what does not count and not what does | If only the end is fixed, the means count. Signs of a choice are named. Free will is not asked about |
| A long record is not a better one | Untested in the design | Half of the packets for D1 are short. In each half by itself the shown endpoints have to be found, and wrong ones have to be rare. Three real packets are also cut down to their most telling passages |
| Quiet works may be discounted | Untested in the design | Half of the packets for D1 show an ordinary life. The same two limits hold for them by themselves |
| Equal scores can rest on different reasons | Not measured | A new measure, *Shared grounds*. It is described and not judged |
| Contrasts for closeness, choice, consent and open words | Four of the suggested pairs were missing | Added, and a fifth in which the same open words are a threat. They count for the candidate alone |
| Print a range beside the score | The text asks for the places that are only not shown, in words | Named as an option under decision 10 |

**Not taken over**

| Suggestion | Reason |
| --- | --- |
| Let one decisive incident prove an end | One act shows how far someone will go in conditions like those. It cannot show that nothing else would have stopped them. One episode with several different tests can, and on H one act can show a place up to 8. R is the exception that the draft already makes |
| Let a professed principle count like open disregard | Virtue is easily claimed. The axes ask whether it was kept at a price |
| Let secondary sources carry a score where the work has not been read | The rules in force ask for located conduct (section 8). Such sources can point to it |
| Keep a second casebook without published values, for training | In the study nobody is trained with examples, because an example teaches a score. It could be made from this casebook afterwards |

### Checks on draft 2.2

**Does the text say what its author meant?** The method was that of draft 2.0. The author wrote one-line records of invented people, noted the place meant for each and locked the list. Fresh contexts then placed every record with nothing but the text and named every contradiction they met. The text was corrected after each round.

| | Draft 2.0, unchanged | First version | Second | Third | Fourth | Fifth |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Readers | 1 | 3 | The same 3 | 2 others | The same 2 | The same 2 |
| Records, and how many of them were new | 45, 45 | 215, 57 | 225, 10 | 178, 21 | 129, 32 | 101, 28 |
| The reader's first choice was the place meant | 43 | 214 | 224 | 177 | 127 | 100 |
| Contradictions and gaps named | 20 | 48 | 44 | 39 | 32 | 9 |

In the last round the readers were asked for grave faults only: two passages that lead to places two or more steps apart.

- *Where a reader and the author differed.* Six times from the first version on. Three of these concern one record on T, which two readers put half a step or a step higher than the author had. The place was changed to theirs. One record had been sent in an outdated wording, and for one the author had noted the wrong place. In the sixth, two men hold on to a plank that carries only one. The text did not say what a last resort requires when nothing could have been done to limit the harm. It does now.
- *The nine grave faults.* Six concern H: a tie that ends between two young people, custody before a trial, an attacker who dies of wounds that it took to stop him, silence about a harm that is already under way, the last resort just named, and someone who breaks out of unjust captivity. The others concern guilt that is never put into words (R), a single override of the one thing someone badly wanted (A), and whether the later care for a child that was taken in belongs to the cost of taking it in (T). All nine are mended.
- *What was left as it is.* Six of the 71 points on the third and fourth versions. After a lasting change, P, A, C and T are scored by the state that governed most of the record, so someone who changed can stand at an end and someone with one exception beside it. The flag says that such a record should be divided. On C one promise kept at a moderate cost lifts someone who drops cheap ones above someone who keeps only cheap ones (decision 9). On P and A leaving out one whole group caps the score at 6, below someone who overlooks people of every kind now and then (decision 7). On H someone who seriously hurts an attacker to save a person stands at 3, and someone who once ran a small risk of many deaths at 2. Nor does the text say how often rage has to recur, or how long a later and milder period has to last, before either counts as settled.
- *Places that changed on the way.* For about twenty records the author changed the place that was meant, because a rule had changed or because the place first noted was a mistake. The table counts the place that was locked before each round.
- *Did the corrections hold?* The two readers of the third version judged 29 of 35 corrected points settled and six settled in part. They still remembered their own lists, so this was no independent check.

**This agreement is weak evidence,** for the reasons given below for draft 2.0. It shows that the text can be read as it was meant, and not that its rules are right. Every round still found conflicts at the edges. In the later rounds most of them lay in lines that had just been changed. **The nine corrections after the last round have been checked by the author alone,** against all 306 records. A few of them may have brought new conflicts.

**Can the study design be carried out, and could the candidate fail?** A separate context that had written no part of it checked the design against the fourth review, the criteria and the code of the rules. It built its own examples and ran them.

- *First check, 19 points.* The gravest was that a text could invent a place for every score on an axis that A leaves open. D5 looked only at axes that both texts score, so such a text was still referred in 57 or 58 of 100 studies. A text could also score every unsupported axis of one kind, and recognizing a character excused false support.
- *Second check, of the corrected design, 14 points.* Of the first 19 it found 13 answered and six answered in part. The gravest new one was that the test profiles and the added characters were counted together, so that false support in one group could be hidden by the other. In four places the text and the code did not agree.

All 33 points led to changes, a few of them in another form than proposed. The repairs after the second check have been checked by the author alone.

**What the code says.** It reproduces 46 of the 49 lines in section 11 of the handoff. The lines on the reserve, on the ambiguous packet and on the shift of R were checked by reading. The author then put 102 faults, one at a time, into a text that is otherwise very good and ran 1,000 studies with each. With 48 of them the text was never referred, and with 14 in at most one study of a hundred. With 15 it was between one and ten, and with 25 more often. Without a fault it was 64. Section 10 of the handoff names the faults that get through. The table of whole texts in the same section rests on 2,000 studies for each line.

**Text and figures.** Scripts counted the anchors and boundary rules, compared the metadata, tables and links of all four files, and searched the evaluator text for names, version labels and published values. They also recounted the packets, pairs and contexts of the study. The comparison in section 3 and the fingerprint command in section 5 were run as they stand in this file.

**Editorial check.** The author read all four files in full, in their assembled form, under section 15 of the [handoff contract](../../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md) in version 1.10, and went through every later change once more.

- *Names and quotations.* Draft 2.2 introduces no new character and no new quotation. All 23 Japanese quotations in the casebook keep their English rendering beside them.
- *Roles.* The people in the examples of the criteria are invented and are known by what they do (`JUSTIFIED_ROLE_REFERENCE`).
- *Language.* Figurative and clipped expressions in the study design and in this report were replaced by plain ones.

### Checks on draft 2.0

**Does the text say what its author meant?** The author wrote one-line cases about invented people, noted the place meant for each and locked the list. A fresh context then placed every case with nothing but the text. It knew neither the list nor the history of the draft, and it also named every contradiction it met. This was done four times, and the text was corrected after each round. In the fourth round two contexts shared the cases, one taking P, A, C and T and the other R, I and H. None of the five readers had seen the text before.

| | First round | Second round | Third round | Fourth round |
| --- | ---: | ---: | ---: | ---: |
| Cases | 62 | 71, of which 24 as before | 31, all new | 158, of which 116 as before |
| The reader's first choice was the place meant | 62 | 70 | 31 | 158 |
| Cases for which the reader found that the text also allows another place | 11 | 5 | 7 | 7 |
| Contradictions and gaps named | 74 | 23 | 38 | 39 |

In the one case that is missing in the second round the reader could not choose between two places. The text did not say how to weigh two states of a character, one with few grave acts and one with many years. It does now. The third reader was asked to search for records on which two passages of the text disagree, and found 38. In 20 of them one of the two passages was the more specific. Every contradiction named led to a change of the text. The same reader named 32 places where the casebook departed from the criteria, and these were corrected too.

**This agreement is weak evidence.** It shows that the text can be read as it was meant. It does not show that the rules are right or that evaluators would agree on real records. The readers belong to the author's model family, the cases are one line long, and whoever wrote them knew the text. Each round still found contradictions that the round before had missed, so others may remain.

**Can the study design be carried out, and could the candidate fail?** Three fresh contexts that had written no part of the design checked it in turn.

- *The first* read it against both reviews and recomputed its figures. It named 40 points: 18 errors, 17 gaps and 5 unclear passages. Among them were situations with two answers, a proven failure that could end as *no decision*, expected directions that came from the candidate and not from 1.2, and steps that would have broken the blinding.
- *The second* compared the rewritten design and this report with the criteria, the reviews and the rules in force, and ran the printed comparison of section 3 again. It named 49 points: 23 errors, 14 gaps and 12 unclear passages. The gravest concerned the study. The outcome *not needed* could never have occurred. The pairs of S and N were counted under two conditions. The limit for pairs that should stay ignored how far two runs differ by themselves. And the readers of the reference panel would have known after the first packet what the second step asks.
- *The third* checked design 2.1, which answers the third review, against that review and against the code. It made up its own examples and ran them. It named 36 points: 16 errors, 12 gaps and 8 unclear passages. Four were grave. An answer half a step short of the opposite end still passed as an ordinary miss. A gain that consisted of fewer wrong endpoints was confirmed by the wrong figure, so that a good text would seldom have been referred. The minimum numbers could not bear as many disputed packets as the text promised. And all wrong answers could come from one model family without any condition noticing.

The third reader then checked what had become of the 36 points (table below) and named 17 more. The gravest concerned missing answers. With 2% of the answers missing, a very good text would have met all conditions in 14% of the simulated studies, against 72% with nothing missing. One family that refuses violent packets under every text would have ended every study without a decision. A text could also be wrong throughout at one end of one axis, or in one model family, and still be referred. The rule for missing answers was rewritten, and single ends, axes and families now have limits of their own. Working with the code at the same time, the author had found two of these faults as well, and one more: a text could erase the only contrast on an axis and still be referred in about six of ten studies.

The same reader checked these corrections too and named 16 more points: 8 errors, 3 gaps and 5 unclear passages. In four of them a text with a serious fault still reached the owner in 40 to 62% of the simulated studies, for example one with which a single family never gives a low end. The four are closed, and where the code was changed, the reader's example is now a test. The author then put 49 local faults into a text that is otherwise very good and ran 2,000 studies with each. 36 of these faults never led to a referral. Among them are all those in which a text fails completely at one end, misses every contrast of one kind on one axis, or fails completely with one family on one kind of packet. The others hold for about half of the answers or rest on very few. Some of these still pass, and section 10 of the handoff says which.

All points led to changes, some of them in another form than proposed. Two changes go further than the findings: the main study now has two stories for each contrast that counts for both new texts, and *Access* and *Reform* are judged by the direction of a shift. The decision rules exist as code. It reproduces 34 of the 37 lines in section 11 of the handoff. The lines on the reserve, on the ambiguous packet and on the shift of R were checked by reading. The simulation in section 10 of the handoff uses the same code.

**Did the corrections hold?** Whoever had named a point also checked what had become of it.

| Check | Points settled | Settled in part | Open | New points |
| --- | ---: | ---: | ---: | ---: |
| Third reader, contradictions in the text | 35 of 38 | 3 | 0 | 13 |
| The same reader, casebook | 32 of 32 | 0 | 0 | 0 |
| Second reader of the design, handoff and this report | 43 of 49 | 6 | 0 | 14 |
| Both readers of the fourth round | 37 of 39 | 2 | 0 | 18 |
| Third reader of the design, handoff, code and this report | 32 of 36 | 4 | 0 | 17 |
| The same reader, second check | 16 of 17 | 1 | 0 | 16 |

Most of the new points came from the corrections themselves, and all were worked in. The readers of the fourth round also placed their 158 cases again with the corrected text, and every case stood where it was meant to stand.

**One intended place changed on the way.** A landowner asks himself one night whether he may own people, answers that someone must, and never comes back to it. The author had meant this to be a 7 on R, because nobody had pushed him. The reader showed that the text also allowed a 2. Restating a belief to close a question is not an examination, so the text was corrected toward 2, and the case now stands there. The table of the four rounds counts the place that was first meant.

**The last corrections have been checked by the author alone.** In the criteria they answer the 18 points from the fourth round, and in the study design the 16 that its third reader named last. That reader had tried seven of these changes in a copy of the code before proposing them. Going by the earlier rounds, a few of the corrections will have brought new conflicts at the edges.

**Text and figures.** Scripts counted 77 anchors and 70 boundary rules and compared the metadata, tables and links of all four files. They searched the evaluator text for names, version labels and published values and found none. They also recounted the packets, pairs and contexts of the study. The printed comparison in section 3 and the fingerprint command in section 5 were run as they stand in this file.

**Editorial check.** The author read all four files in full, in their assembled form, under section 15.6 of the [handoff contract](../../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md), and went through every later change once more.

- *Names.* The casebook spoke of "a planet" where the source names Westerland (`UNNECESSARY_GENERICIZATION`), and now names it. The entry on Hayato names Obata. An older associate, the men at the bar and the clients stay unnamed, because the readings give no name (`SOURCE_REQUIRED_ANONYMITY`). The people in the examples of the criteria are invented and are known by what they do (`JUSTIFIED_ROLE_REFERENCE`).
- *Attribution.* The entry on Hawks now keeps apart what Hawks knew and what Dabi changed. One pronoun in the entry on Hachiman could refer to two things (`AMBIGUOUS_REFERENT`) and was replaced. The casebook said that published values stand only in its section 6, although section 4 prints some as well. That is corrected.
- *Quotations.* All 23 Japanese quotations have their English rendering beside them. Four renderings depend on a choice of words, and a note explains each.

### Documentary review of draft 1.0

What follows describes draft 1.0 and is kept as a record.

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

**Editorial check of draft 1.0.** The author read the casebook, this report and the handoff in full, in their assembled form, under section 15.6 of the [handoff contract](../../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md).

- *Names.* About thirty places in the casebook called a person "a friend", "a rival" or "a child" although the files establish the name (`UNNECESSARY_GENERICIZATION`). All were replaced. The Producer in *Gakuen Idolmaster*, Overhaul's old boss and two men who speak to Hayato (p.090, p.111) stay unnamed, because the files read for this work give no name (`SOURCE_REQUIRED_ANONYMITY`).
- *Attribution.* One sentence gave two events around Mumen Rider in the wrong order. One presented a disputed reading of Overhaul's debt as settled. The entry on Hayato did not say that Obata is his lender and the man who warns him about the dose. All three were corrected.
- *Status.* The first draft knew only the holds that projects had declared. Four more cases are on hold because a reading is unfinished, and the entries now say so.
- *Quotations.* Every non-English quotation has its English rendering beside it.

## 13. Acceptance checklist

The checklist is for draft 2.2.

| Requirement | State | Where |
| --- | --- | --- |
| Source basis, authority limits and method version established | Met. Basis `0190d9c4` for draft 1.0, `79654e7d` for draft 2.0 and `a003f5dd` for draft 2.2, method 1.2, dataset v38 | Section 2 |
| The paired comparison reproduced, with its basis named and its limits stated | Met | Section 3 |
| Every finding of the four reviews answered with an edit or a reasoned departure | Met. There is one departure, on characters who change | Section 12 |
| The draft identified, and its author's knowledge disclosed | Met. Nothing is claimed about writing it before the scores were known | Section 5 |
| The seven constructs preserved, or any change of meaning isolated | Met, with four differences that can be read as changes. The lower end of H is back at the construct in force | Section 6; decisions 2 to 5, 7 and 13 |
| All 77 anchors present, neighbours explained, uncertain boundaries flagged | Met. A script counted 77 anchors and 70 boundary rules | Criteria, section 3; section 9 here |
| 0 and 10 attainable without impossible proof, never a stand-in for missing evidence, and no automatic step to 1 or 9 | Met in the text. Each axis describes an ordinary life at 0 and at 10. How evaluators will use them is untested | Criteria, sections 2 and 3 |
| A study that can show the proposal to be wrong, unnecessary or longer than it needs to be | Met on paper. Nothing has been built or run | Handoff, sections 2, 10 and 11 |
| Half-point and confidence rules preserved; no averaging, false precision or composite | Half points: met. Confidence: the labels are kept and a guide is added, which can be dropped. Sufficiency: the labels keep their names and are defined anew, the middle one more strictly. This is marked as a change | Section 7; decisions 1 and 12 |
| Overlaps of P/A/I, C/T, R/H and I/H tested on concepts | Met for draft 1.0. The rules that later drafts changed do not move a feature from one axis to another | Section 12 |
| Six priority cases treated with honest limits, no invented details, no new scores | Met. The Reapers can only pose a question, and the series of Yang and Hikigaya are on hold | Casebook, section 3 |
| Named examples and old ratings kept out of the evaluator text | Met. A script searched for the names and for version labels, and the text was read for them | Criteria |
| Candidate, rules in force, casebook and study design separate and recoverable | Met. Four new files; 1.2 is unchanged | This folder |
| Nothing live changed: no score, record, anchor, source, study run or merge | Met. The change adds these four files and touches nothing else | The pull request |

**This checklist says that the package is complete. It does not say that the criteria are valid.** That is for the owner's review and a separate study.
