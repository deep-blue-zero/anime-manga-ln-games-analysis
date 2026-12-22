---
study: PACTRIH_ETHICAL_TOPOLOGY
artifact_type: experiment_protocol
scope: HALF_POINT_SCORING_RELIABILITY_AND_VALUE
generation: V1.0
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Half-point calibration experiment

**Status: proposed. Not run, and not authorized.** The owner must approve the
sample, the cost and the storage before any evaluator starts. Nobody who will
score a profile, in this experiment or in ordinary work, should read this file.

Method 1.2 lets evaluators use half points. This experiment asks whether they
help. Results never change a published score.

## Questions

| # | Question | Main evidence |
| --- | --- | --- |
| Q1 | Do independent evaluators reproduce half points? | When one gives a half point, how often another gives the same one, compared with chance |
| Q2 | Do half points separate profiles that whole scores tie? | Separate evaluators order tied profiles the same way |
| Q3 | Are the reasons real? | Judges find located conduct or a definition that rules out both neighbours |
| Q4 | Do they invite compromise or hide doubt? This is a harm | Reasons that describe doubt, and midpoints adopted in integration |
| Q5 | Does the map change more than evaluators already differ? | Movement between conditions against movement within one. Descriptive only |

**A smaller numerical gap is not reproducibility.** Two evaluators at 5 and 6
under whole scores may land on 5.5 and 6 under half points. The gap halves and
nothing has been learned. Overall agreement also hides the question, because it
mostly reflects large differences between profiles. Q1 therefore looks at the half
points themselves.

## Sample

Twenty profiles whose evidence is bound and current at one exact `main` commit,
four from each stratum:

| Stratum | Contents |
| --- | --- |
| Humane, low harm | P and A at 7 or more, I and H at 3 or less |
| Low regard, instrumental | P at 5 or less, I at 7 or more |
| Principled and harmful | C at 7 or more, H at 6 or more |
| Mixed | At least three axes from 4 to 6 |
| Hard | Earlier evaluators differed, or confidence is low, on at least two axes |

At dataset v25 the 38 profiles with bound evidence supply 7, 5, 15, 13 and 13
candidates, with overlap. Before scoring starts:

1. Publish the eligible pool in the private run record. Exclude any profile whose
   evidence cites authority that is not current, and say which.
2. Fill the strata in order of fewest candidates. Take candidates by a hash of the
   profile ID and the commit. A chosen profile leaves the other strata.
3. Skip a candidate that would be the third from one series, or that would leave
   fewer than three source types such as novel, manga and television. If a stratum
   cannot be filled, record the shortfall instead of relaxing it quietly.
4. **Simulate the design first.** Generate evaluators with and without a real sense
   of half steps, at several noise levels, and run the whole analysis. If the
   decision rules below cannot tell the two apart, enlarge the sample or report the
   study as descriptive, with no verdict.

## Conditions

| | Whole | Half |
| --- | --- | --- |
| Scores allowed | Whole numbers from 0 to 10 | 0 to 10 in steps of 0.5 |
| Guidance on evidence, doubt, contradiction, averaging and confidence | Identical | Identical |
| Reasons required | Why the next lower and next higher **whole** scores fail | The same |
| Axis definitions, evidence and packet | Identical | Identical |
| Blind scorers per profile | 3 | 3 |

- Build both texts from the method in force. The whole-score text keeps all
  guidance that is not about resolution. Otherwise the test measures the guidance.
  Have a separate context compare the texts line by line.
- Both conditions require the same reasons, so a judge cannot tell them apart by
  format and neither condition gets extra reflection.
- Every assessment uses a new context. No context scores a profile twice or sees
  both texts. Nobody is told that another text, another evaluator or an
  experiment exists, or what result is hoped for.
- Use the ordinary `blind-packet` output, and withhold everything it lists. Blind
  scorers get no comparison profiles in either condition.
- Use one model family and configuration, and record it. Six contexts of one
  family are not six independent minds. If a second family is available, repeat a
  random five profiles with it and report them apart.
- Randomize the order of profiles and conditions. Record any sign that an
  evaluator recognized a published row.

A pilot of two profiles from outside the sample checks the packets and output
format. Discard its scores.

### Cost to approve

| Part | Contexts |
| --- | ---: |
| Pilot, 2 profiles × 2 conditions × 3 | 12 |
| Blind scoring, 20 × 2 × 3 | 120 |
| Integration, 20 × 2 | 40 |
| Judges, 2, each in batches | about 10 |
| Optional second family, 5 × 2 × 3 | 30 |

## Measures

Report every measure for each axis and for all axes together, with the number of
comparisons. For intervals, resample whole profiles, because the seven scores of
one profile are not independent.

### Q1: Reproducing half points

Take each half point `x.5` that one evaluator gave. Record what each of the other
two gave on the same profile and axis: the same half point, the whole score below
or above it, or something else.

Compare the rate of identical half points with a **reassignment baseline**. Keep
each evaluator's number of half points, but choose at random which of their scores
carry them. Move a score that gains one to a neighbouring half step, and a score
that loses one to a neighbouring whole number. At 0 and 10 only the inward step
exists. Repeat at least 2,000 times. This shows how often half points would coincide if
evaluators used them equally often but without regard to the evidence.

With fewer than 40 half points in total, or fewer than 10 profiles that have one,
Q1 is inconclusive.

### Overall agreement

| Measure | Use |
| --- | --- |
| Krippendorff's ordinal alpha | Main summary. Compare the half condition with the whole condition, and with its own scores mapped to whole numbers, once down and once up |
| Exact, within 0.5 and within 1.0 agreement | Descriptive. A finer grid lowers the first and changes the others by itself |
| Quadratic weighted kappa | Sensitivity check only. Its weights assume equal spacing, which this scale does not claim |

Recording the same judgment on a finer grid changes alpha very little, so do not
expect a gain. Alpha serves as a check for damage.

### Q2: Discrimination

Hold out one whole-condition evaluator and call two profiles tied on an axis if
that evaluator gave them the same score. For each tied pair, record whether two
other evaluators give the same order, opposite orders, or at least one tie. Do this for
the two remaining whole-condition evaluators, which is the baseline, and for each
pair of half-condition evaluators. Repeat for each held-out evaluator.

Count separately the orders that **depend on a half point**: those that become a tie
when half points are mapped down, or when they are mapped up. Only these can credit
half points. Extra distinct values without agreement on order are noise.

### Q3 and Q4: Reasons and habits

Two fresh judges read the reasons why the neighbouring whole scores fail, from both
conditions, shuffled. Replace numbers with "lower" and "higher". Give the judges
the evidence packet, because they cannot otherwise tell whether conduct is located.
They mark each reason:

| Mark | Meaning |
| --- | --- |
| Supported | Located conduct or the axis definition rules out both neighbours |
| Asserted | A claim with no conduct or definition behind it |
| Doubt | It describes uncertainty, not a place |

Report how often the judges agree. A third judge settles a split. If they disagree on
more than a quarter of the reasons, Q3 is inconclusive.

Also report how often each evaluator uses half points, on which axes, and at which
stated confidence, and the mean signed difference between conditions for each axis.
One evaluator using most of them is a habit. A pile-up at low confidence suggests
that they stand in for doubt.

### Q4: Integration

In each condition, give two of each profile's three evaluations, chosen at random,
to a fresh integrator under the ordinary rules. Where the two scores are one whole
point apart in the half condition, report how often the integrator adopts the exact
midpoint, and which kind of disagreement was recorded. The judges then mark those
reasons with one more option, **compromise**. Report these apart from the blind
reasons, where compromise cannot arise.

### Q5: Clusters and map

Work on copies outside the study. Replace the sampled rows with each evaluator's
vector, rebuild with the published method, and measure PCA movement, changes in
the five nearest neighbours, and agreement of Ward clusters with the adjusted Rand
index at k = 8, 10 and 12. Compare **between conditions** with **between evaluators
in one condition**. If the first is no larger than the second, resolution makes no
detectable difference to the map. Ward labels are unstable, so never read one
changed label as a finding.

## Decision rules

Fix these before the run and report the result even if it is unwelcome. Apply the
first row that matches.

| # | Result | Recommendation to the owner |
| --- | --- | --- |
| 1 | **Harm.** Ordinal alpha is lower than in the whole condition by more than 0.05 and the 95% interval of the difference excludes 0. Or the 95% interval for reasons marked doubt lies above 20% of blind half points. Or judges mark over 20% of adopted midpoints as compromise, with at least ten to judge | Return to whole scores for new assessments through a new method version. Existing half points stay as recorded |
| 2 | **Benefit.** All of: the rate of identical half points exceeds the 97.5th percentile of the baseline; among orders that depend on a half point, same orders outnumber opposite ones and the 95% interval excludes equality; at least 80% of half-point reasons are supported | Keep half points, and say what was shown |
| 3 | **Anything else**, including any inconclusive measure | Inconclusive. The owner decides. Do not describe half points as validated |

The thresholds are proposals for the owner to confirm, and practical limits rather
than significance tests of the framework. Results for single axes are descriptive:
seven noisy comparisons will show some winners by chance, and different scales on
different axes would need their own replication.

## Storage and publication

- Keep raw outputs, rule texts, packets and hashes together, so that another
  person can repeat every figure.
- Do not append anything to `maintenance/`. These are not assessments, and they are
  not calibration exercises.
- Do not change the CSV, successor history, atlas or anchor bank.
- Publish a method review in `audits/`. It may report totals and invented or
  masked examples. Publishing scores for named characters needs the owner's
  separate approval.
- If a run suggests that a published score is wrong, open an ordinary evidence
  review. The experiment's number is not evidence and is not shown to that team.

## Limits known in advance

Evaluators may have seen the public scores in training. Contexts of one model
family share blind spots, so high agreement can be shared error. Twenty profiles
are too few to settle rare values such as 0.5 or 9.5. The experiment tests
reproducibility and usefulness. It cannot show that any score is true.
