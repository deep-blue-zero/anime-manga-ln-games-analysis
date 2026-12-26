---
study: PACTRIH_ETHICAL_TOPOLOGY
artifact_type: calibration_protocol
scope: BLIND_CALIBRATION_DRIFT_AND_PROJECTION_INTERPRETATION
generation: V1.2
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Calibration and drift

Calibration asks whether evaluators still use the scale the same way. It does
not test whether a character was judged correctly, and it never changes a score.

## Anchor bank

[anchor_bank.json](../maintenance/calibration/anchor_bank.json) names canonical
rows that show configurations evaluators tend to confuse:

| Configuration | The confusion it tests |
| --- | --- |
| High C with high H | Reading strong principle as humane conduct |
| High R with continued wrongdoing | Reading guilt or insight as reform |
| High interpersonal regard with limited T | Reading a local life as ethically thin |
| Benevolent intent with autonomy or harm breaches | Letting good motives excuse the act |
| High I with recognized personhood | Reading strategy as disregard for persons |
| Both ends of the regard scale | Compression toward the middle |

The bank stores patterns such as `C >= 8`, not copied scores, and validation
checks them against the CSV before applying inherited corrections. The bank
retains its historical reference. Drift compares with the current published
scores, including reviewed corrections. An anchor is `blind_ready` only when its evidence
is bound. Several useful examples are inherited rows without recorded evidence.
They remain reference points and cannot be used for a blind exercise until an
evidence review binds them.

## Blind exercise

1. The queue names due anchors, least recently tested first.
2. `blind-packet` prints scope and evidence only. Withhold the CSV, successor history, atlas,
   dossiers, earlier exercises and the fact that the subject is an anchor.
   Older rows record their scope only in the display name, so their packet has no
   scope text. Do not add any; say in the record how the evaluator read it.
3. Use one evaluator, or two in separate contexts. Use fresh contexts.
4. Append the record with the packet hash. State how its evidence compares with
   the established basis.
5. Run `drift` and write an interpretation.

Blinding has limits here. The CSV is public and may be in a model's training
data, and famous characters carry reputations. Record any sign that an evaluator
recognized the row.

## Half points in calibration

Anchor profiles scored under method 1.0 or 1.1 are whole because their evaluators
had no finer choice. Those scores do not say where within a step the character
would fall, and nobody may infer it. A 6.5 beside a published 6 is therefore not
by itself a disagreement.

- Judge a half point against the two whole scores around it, with the
  [scoring rules](SCORING_PROTOCOL.md#scale-and-resolution). Evaluators in a blind
  exercise see no published scores, so they argue from the axis definition and the
  conduct.
- Do not add definitions for the steps between whole scores. If evaluators cannot
  say what separates 6, 6.5 and 7 for a profile, the half point is unsupported.
- Do not read a gap of 0.5 as drift by itself, and do not split an established
  score to match it.
- Finer scores make exact matches rarer and gaps smaller without anyone judging
  better or worse. Compare exercises only within one method version, or after
  saying how the scale differed.

## Reading the indicators

`drift` reports, per axis: signed deviation from the established score, exact
agreement, agreement within 0.5 and within 1, the widest gap, and spread between
evaluators. It keeps
model family, method version and evidence scope beside every comparison.

It marks an axis for investigation when one gap reaches three points, or when at
least five comparisons exist and 80% lean the same way. A lean of 0.5 counts
here, so read it beside the share within half a point. These are practical
prompts, not significance tests. Scores are ordinal, so the mean of deviations
is only a summary of direction.

Work through explanations in this order:

1. The evidence or period differed.
2. The evidence changed.
3. The evaluator's configuration or the method version changed.
4. The rubric is ambiguous for this case.
5. The established score may be wrong.

Only the fifth opens an evidence review of that profile. Never adjust scores in
bulk, shift an axis, or tune instructions until results match the anchors. A
change to the rubric is a methodology change and needs its own review.

## Testing a change to the rules

Score calibration does not show whether an axis is rightly called supported. Test
that separately before a new method version takes effect:

1. Write the checks first, with what would count as failure.
2. Choose subjects the change should affect and subjects it should not: a full
   record of an ordinary life, a wide commitment, a high reading that is not
   humane, and a record too thin to judge.
3. Verify current authority and exact bytes first. Exclude a noncurrent route
   from every packet and rerun affected comparisons, or leave the check open.
   Keep the packet, period and material counterexamples recoverable. Separate
   comparisons on subsets from formal anchor exercises.
   Give each fresh context one rule text and the same evidence. Do not reveal
   that another text exists, what changed, any score or the result hoped for.
4. Revise only for a defect the results expose, then test the final text with new
   contexts. Record disagreements instead of tuning them away.
5. Compare with published scores last. A match is not the goal.

For T, repeat the reading with explicit conflicts set aside and name the ends
that still organize effort. For I, remove inferred intentions, proposals and
conduct by others in turn. Record when attribution or opportunity determines the
result. Compare the same profiles at the same boundaries across versions. Report
sample selection, the denominator, authority exclusions and untested axes.
Latest-only counts cannot recover earlier deferrals or measure a genre effect.

The [2026-12-14 review](../audits/METHOD_REVIEW_2026-12-14.md) is the first example.

## Map movement is not ethical change

PCA and Ward results depend on everyone in the dataset. Adding characters moves
people whose scores did not change. The v13 release shows how much:

| Measure on the 100 inherited rows | Result |
| --- | ---: |
| Mean movement in PCA position from refitting | 0.41 |
| Largest movement | 0.73 |
| Rows with a different cluster label at k = 8 | 20 |
| Scores changed | 0 |

The full map spans about 22.8 units, so the movement is small. It is still
movement with no ethical cause.

### Recommendation: add a fixed-reference projection

Keep the refitted projection and add a second one that uses the v12 means and
loadings for every release. Then a point moves only if its own scores change.

| Two-axis variance captured | Fixed v12 plane | Refitted plane |
| --- | ---: | ---: |
| All 117 rows | 88.6% | 88.7% |
| 100 inherited rows | 88.9% | — |
| 17 additions | 85.8% | — |

The fixed plane loses almost nothing today. Review it if captured variance for
new rows falls below 75%, or drops five points below the refitted plane. Both
thresholds are proposals.

This is feasible with the current generator: `pca()` already returns the means
and loadings. It needs a pinned reference file, a second coordinate pair, an
atlas toggle and tests. **It is not implemented here.** It changes the published
atlas and its pins, so it should be a separate reviewed release.

Cluster labels stay display aids in either view.
