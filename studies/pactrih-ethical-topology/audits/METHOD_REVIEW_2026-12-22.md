---
study: PACTRIH_ETHICAL_TOPOLOGY
artifact_type: method_review
scope: ASSESSMENT_METHOD_1_1_TO_1_2_HALF_POINT_RESOLUTION
generation: V1.0
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Half-point resolution review, 2026-12-22

**Method 1.2 lets evaluators score each axis from 0 to 10 in steps of 0.5.** It is
a methodological extension. The seven axes keep their definitions, directions and
limits. No published score, confidence, date or record changes, and nobody was
reassessed.

**Open exception for the owner.** The
[policy](../../../governance/policies/PACTRIH_ETHICAL_ASSESSMENT_MAINTENANCE.md#changing-the-method)
asks for a blind comparison of old and new rules before a method change. **That
comparison has not been run.** The request behind this change asked for its
[protocol](../methodology/HALF_POINT_CALIBRATION_EXPERIMENT.md) only, and excluded a
large reassessment. The policy text is unchanged. Merging this change accepts the
exception. The alternative is to run the experiment first.

## Why

Some conduct sits recognizably between two whole scores. A whole-number scale
forces such a judgment up or down, and the record then has to explain a rounding
instead of the character. A half point can say it directly.

The same half point can also hide a compromise. Most of the new text is therefore
about when not to use one.

## What changed

| Area | Change |
| --- | --- |
| [Scoring protocol](../methodology/SCORING_PROTOCOL.md#scale-and-resolution) | When a half point is right or wrong, what the numbers mean, how a score differs from confidence, and invented examples of both kinds |
| [Assessment protocol](../methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md#whole-and-half-points) | Method version 1.2. Either scorer may propose a half point. Each disagreement gets a kind: evidentiary, interpretive, calibration or resolution limit |
| [Calibration](../methodology/CALIBRATION_AND_DRIFT.md#half-points-in-calibration) | Anchor profiles stay as scored. No definitions are added for the steps between whole scores |
| Agent prompt and maintenance policy | The same rules for the recurring assessor |
| Records | Two optional fields. `intermediate_basis` says why neither whole neighbour fits. `reconciliation.disagreements` holds the kinds |
| Validator | Accepts exactly 21 values. Refuses a proposed or adopted half point without a basis, a half point in a 1.0 or 1.1 record, an unclassified disagreement, a half point, or any score between positions a point apart, that settles a dispute only about evidence or meaning, and a `RESOLUTION_LIMIT` across more than one point or mixed with another kind |
| Statistics and atlas | Same methods. Fractions pass through unrounded |

Eligibility rules are the same as in 1.1.

A validator can check that a reason is present, not that it is good. A compromise
labelled `CALIBRATION` with a plausible sentence would pass. So would a 5 adopted
between a 4 and a 6, or a half point that neither scorer
proposed, if a basis and a resolution are written. The integrator, the
reviewers and the owner have to catch that.

## Four recent disagreements

These come from [PR 1035](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/1035),
read at commit `835f0eea8` and published since then in dataset v25. They illustrate the rules.
**They propose no value and change no assessment.** This file is withheld from
scorers, so the names appear here and not in the protocols.

| Case | Scores, then adopted | Would a half point help? |
| --- | --- | --- |
| Laios, T | 6 and 5, then 5, low confidence | **Possibly, but not for the reason that first suggests itself.** Part of the split is an unresolved motive: one reading supports about 6 and the other 5 or less. A half point would only hedge between them. It would need wider conduct that supports a place above 5 and below 6 whichever motive is true |
| Laios, H | 5 and 4, then 4, low confidence | **No.** The question is mainly what he knew. The cited evidence does not show him aware of the penalty at the time. That is a fact to settle, and 4.5 would average it |
| Marcille, H | 3 and 4, then 3, low confidence | **Not on this record.** Some grounds for 4 failed when checked against the files. What remains is how much weight to give conduct already flagged as limited. That is a question of meaning, so the split alone does not support 3.5 |
| Marcille, R | 7 and 8, then 8, moderate confidence | **No.** The integrator found support for 8 and kept 7 as the close alternative. Nothing in the record argues for a place between |

These are four chosen cases, scored when half points were unavailable, so they
prove nothing about how often one is right. They illustrate the rule: that two
scores are adjacent says nothing about why they differ.

## Impact assessment

Integer assumptions were found in these places. Each now uses one shared
definition, `tools/pactrih_scale.py`, or no longer depends on the type.

| Place | Assumption | Now |
| --- | --- | --- |
| Assessment and calibration schemas | `type: integer` | `type: number` with the 21 values listed |
| Maintenance tool: vectors, anchors, drift, coverage | `int(...)`, and bands `4-6`, `7-10` with gaps between them | Exact parsing. Bands meet: up to 3, above 3 to 6, above 6 |
| Score validator and release script | Integer parsing and comparison | Exact parsing. `5.0` is refused as a second spelling |
| Successor reader | Integer check, means | Shared check, exact means |
| Ward clustering | Whole-number sums | Sums count half points, so costs remain exact fractions |
| Atlas tooltip and detail panel | Means shown to one decimal | `.25` and `.75` shown in full |
| Browser and DOM checks | Whole numbers in tooltips, one-decimal means | Both forms |
| Study and policy text | "integer" | Rewritten |

No change was needed for the record `schema_version`. The new fields are optional,
and earlier records remain valid unchanged, as when `reopenings` was added. The
discovery registry, reconstruction records and series analysis do not read
PACTRIH scores.

The atlas has no filter, sort, histogram or export by score, so there was nothing
to extend there. The change adds none.

## Compatibility

- Earlier records keep their method version and are read under its rules. An
  earlier 5 is a whole score, not a rounded 4.5 or 5.5.
- `5` stays `5` in every file. Nothing was rewritten as `5.0`.
- Published scores stay as they are. Five screenings made under 1.1 return once
  for rescreening: Miura Shiomi, Choco's grandmother, Kagamihara Nadeshiko, Luo Li
  and Queen. Queen had passed and was waiting for a reassessment, so that needs a
  fresh screening first. The rest of the queue is the same. This was measured by
  running `queue` with each protocol at the same base, `9f1fd1ce9`.
- An assessment made under 1.1 cannot be appended after this merges. Any other open
  study PR with new records should merge first, as PR 1035 did, or be repeated
  under 1.2.
- A program that parses scores with an integer parser works on today's data and
  will fail on the first published half point. The
  [data guide](../data/README.md) says so.

## Regression results

Compared with `main` at `9f1fd1ce9`, dataset v25. An earlier comparison with
dataset v24 gave the same result:

| Check | Result |
| --- | --- |
| `pactrih_scores.csv` and `inherited_successors.json` | Byte-identical |
| PCA means, loadings, variance, all coordinates, Ward merges and cluster labels in `projection_metadata.json` | Byte-identical |
| Records embedded in the atlas for all 132 profiles | Identical. Only the template's script and note changed |
| `drift` report | Identical, plus one new column, `within_half_point` |
| `coverage` report | Identical counts. Only the band label changed |

Fractional behaviour was tested on a
[disposable copy](../scripts/tests/half_point_fixture.py) with one synthetic new
profile and one synthetic correction, published through the real release script.
A separate calculation with NumPy 2.5.5 reproduced every PCA coordinate in both the
real and the synthetic atlas to the published six decimals. A separate brute-force
Ward calculation with the documented tie rule gave the same clusters at k = 8, 10
and 12 in both. SciPy's own Ward gives different clusters in both, including the
real data with whole scores only: about 40% of merges are exact ties, and SciPy
breaks ties by its own order. That is not an effect of half points.
The [browser record](BROWSER_ACCEPTANCE.md) reports what was seen in the real atlas
and in that copy.

## Independent review

Two separate contexts reviewed the draft, one for method and one for code. Both
are the same model family as the author, so this is not human or cross-provider
validation. The method review led to these changes:

- The experiment's first statistical test could not tell real half points from
  noise. A simulation by the reviewer showed it. The protocol now measures
  agreement on half points directly and has complete decision rules.
- Blind scorers were told to compare with profiles they cannot see. The integrator
  now makes that comparison.
- One invented example broke the rules it illustrated, and two resembled a real
  pending case. All three were replaced.
- `RESOLUTION_LIMIT` now stands alone and covers at most one point.
- Blind packets now list the experiment protocol and changelog as withheld.

The code review found no case where a valid score was changed, rounded or
misplaced. It led to these changes:

- Tests that would have passed with the feature broken now check the exact refusal
  and every score and mean the atlas shows.
- Ledgers refuse a decimal that parsing would silently round, such as
  `5.4999999999999999999`.
- Screening text may not hint at a score written as `7½` or `.5` either.
- `tools/pactrih_scale.py` joined the files only the owner merges, because it now
  defines the permitted scores.

## Limits

- **No empirical calibration.** Nobody has shown that evaluators can reproduce
  half points, or that these separate profiles better. Treat the resolution as
  provisional until the experiment is run.
- **Mixed resolution.** All 132 current profiles have whole scores. A future half
  point beside them reflects a finer rule as well as a different character.
- **Distances assume even spacing.** PCA, Ward and nearest neighbours already
  treated ordinal scores as evenly spaced. Half points do not make that truer.
- **Display thresholds.** Colour bands and coverage bands have whole-number edges,
  so a half point just above an edge falls in the higher band.
