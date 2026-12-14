# PACTRIH assessor: pilot acceptance

**Decision:** on 2026-12-14 the repository owner approved the [assessment maintenance pilot](../../studies/pactrih-ethical-topology/audits/MAINTENANCE_PILOT_2026-12-14.md) in a maintenance session: "I approve the pilot." The owner then decided two more things in the same session: "Also publish the scores for Yuina and Louis, and every time an assessment run gets merged it should publish said scores."

An agent drafted this record. The owner's merge is what makes it count.

## What this allows

- The [PACTRIH assessor](../policies/PACTRIH_ETHICAL_ASSESSMENT_MAINTENANCE.md) may run in the `ROUTINE` phase, every eight hours. The limits stay at five new screenings and two new assessments per run.
- The Louis Miller and Akagi Yuina assessments may be published at their recorded values, in a separate study PR.
- From now on, each PR that adds an assessment also publishes it when the owner merges it. This replaces the separate list of accepted assessments and the weekly release interval.

## What stays the same

- Only the owner can merge a PR that carries a score. The merge gate refuses those paths.
- The assessor cannot merge, or change its own rules.
- No published row changes. Rin Shima stays marked for reassessment.

## Known limits at acceptance

- All pilot evaluators came from one model family. Their agreement is not human or cross-provider validation.
- The first scheduled run was read-only and exposed faults in the prompt, corrected in #946. No cloud run had used the corrected prompt when this record was written.
- Pushing and opening a PR from the cloud environment had not been tested for this role, and neither had publishing a release from it.

To withdraw this decision, follow "Pause" in the [runbook](../policies/PACTRIH_OPERATIONS_RUNBOOK.md#pause).
