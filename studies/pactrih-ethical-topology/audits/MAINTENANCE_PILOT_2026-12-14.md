---
study: PACTRIH_ETHICAL_TOPOLOGY
artifact_type: pilot_report
scope: ASSESSMENT_MAINTENANCE_METHOD_FIRST_RUN
generation: V1.0
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Assessment maintenance pilot, 2026-12-14

**The method worked end to end on four subjects. Nothing here is a published score.** Two profiles have candidate vectors that wait for the owner. One was deferred. One published row needs a fresh look, and its scores have not changed.

Evidence was read at `main` commit `0f5736cedf5751e1e2d4d02f5c7aa2ee474a4447`. The records are in [maintenance](../maintenance/README.md).

## Results

| Subject | Why chosen | Outcome |
| --- | --- | --- |
| Louis Miller, *Silent Witch*, V01–V12 | Well documented and ethically mixed | Eligible with limits. Candidate: P6 A3 C6 T5 R4 I8 H6 |
| Akagi Yuina, *Maebashi Witches*, E01–E12 | Mostly ordinary interpersonal conduct | Eligible with limits. Candidate: P8 A6 C6 T4 R7 I2 H1 |
| Choko's grandmother, *Maebashi Witches* | Little evidence | **Deferred.** No axis is supported, so none was scored |
| Rin Shima, published row | New analysis since import | **Reassessment required.** The published row is unchanged |

The expected outcome of each case was not given to the evaluators.

## What independent review changed

**Screening.** Two evaluators agreed on all three dispositions, but the comparison removed errors from both records:

- The reviewer had cited several noncurrent episode readings. Every finding was checked again on canonical files.
- A deceptive message had been counted as Yuina's. The canonical ledger gives it to Choko.
- An insight credited to Louis belongs to the narration, and a fight described as a duel began as an ambush.

**Scoring.** The two scorers worked from the same packet without seeing each other's values. They matched on all seven axes for Louis and on five for Yuina. Her A and H differed by one point. Each was decided on the evidence, A for the principal and H for the critic. Nothing was averaged.

**Rin Shima.** The evaluators disagreed. The reviewer saw no material effect. The critic, who had written a conclusion first, found that the one net adverse change falls on A, which is recorded at the maximum: a scene that had been called her clearest support for another person's autonomy was reversed by a source audit (ER-041). The critic's conclusion was adopted, because the evidence could reasonably change a judgment. Neither evaluator claims that a score is wrong.

**Calibration.** One evaluator scored Fujita Kotone blind from her bound evidence: 8 7 7 5 6 2 1, against the published 8 8 8 5 7 3 2. No gap exceeds one point, but all five differences are downward. One exercise shows no trend, so this is only marked for monitoring. The evaluator had been told that a recorded profile existed, which is more than the procedure allows.

## Controls tested on these records

| Attempt | Result |
| --- | --- |
| Score the deferred grandmother | Refused |
| Assess Yuina a second time | Refused as a duplicate |
| Mark a candidate as reviewed without the owner's control | Refused |
| Record a score above 10 | Refused |
| Record a state change before the review it cites | Refused; accepted once the review existed |
| Repeat an append, as after an interrupted run | No duplicate written |
| Rebuild the queue afterwards | The deferral and both candidates are suppressed; Rin Shima is first-tier work |

Evidence that changes during a run, rewritten history, ambiguous identity, noncurrent evidence and unauthorized paths are covered by the tool's automated tests with constructed cases, not by this pilot.

## Changes made to the method

The pilot exposed gaps that are now closed in the [protocol](../methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md): what "with limits" means for a gate and an axis; how to treat a ledger that rests on a noncurrent reading; that a proposal stopped by others is not a deed; and how to settle a disagreement about whether changed evidence matters.

These changes were made during the pilot, after the screenings and before or while the assessments ran. The screenings were not repeated under the final wording.
The rule for settling a disagreement was written after the two Rin Shima evaluators had disagreed, so this pilot does not test it independently.

## Limits

- Every evaluator was the same model family. Their agreement shows consistency. It is not human review or cross-provider validation, and shared blind spots are likely.
- The critic was told that another evaluator was scoring the same profiles, though not the values. The recurring prompt is stricter: a critic must not learn that a proposal exists.
- The integrator also designed the method, wrote the evaluators' instructions and reconciled the screenings.
- Both scorers searched long files for the character's name and did not read all of them in full.
- Evaluators read repository analysis only. No source work was opened.
- The four subjects were chosen to exercise the method. The rest of the queue was not reviewed, so the checkpoint was not advanced. Fourteen other published rows have new analysis waiting for an evidence review.
- The accept-and-release path was not exercised, because that needs the owner's decision.

## For the series analysis

The study does not edit series files. One statement needs the Maebashi analysis to correct it: Yuina's character monograph says she never retaliates, citing a ruling that does not say so, while the canonical behavior ledger records that she slaps Azu in E01 (`BEH-E01_0001`).
