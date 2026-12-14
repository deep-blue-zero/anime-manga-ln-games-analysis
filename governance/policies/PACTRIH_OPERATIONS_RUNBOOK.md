# PACTRIH assessor runbook

For the owner and anyone operating the [PACTRIH assessor](PACTRIH_ETHICAL_ASSESSMENT_MAINTENANCE.md).

## Activate

Do these in order. Until the last step, the task cannot write.

1. Merge the governance PR that adds this runbook, then the study PR with the pilot records.
2. Review the pilot: the screenings, the assessments, the deferral and the reviewers' disagreements.
3. Confirm the scheduled environment can start separate subagents. Run the task once while the phase is `PILOT`. It stays read-only, reports the queue, and says whether two subagents started separately.
4. Confirm the atlas browser check is recorded in the study's validation report.
5. In one governance PR, add an acceptance record under `governance/reports/`, set `operating_phase` to `ROUTINE`, and set `pilot_acceptance_record` to that file. Merge it yourself.
6. Enable the scheduled task.

The task runs every eight hours in the existing cloud environment used by the reconstruction evaluator. Its tool list must include the subagent tool, `Agent`.

The repository tools need Python 3.12, because they require Unicode 15.0.0 data. The environment's default `python` was 3.13 on 2026-12-14, so the task makes its own 3.12 virtual environment at the start of each run.

A read-only check on 2026-12-14 found that this environment starts separate subagent contexts, fetches full history, reads PRs through `gh api`, runs the study commands, and opens the atlas in headless Chromium. Pushing and opening a PR were not tested from it.

## Pause

- **Right now:** disable the scheduled task.
- **Keep it looking but not writing:** set `operating_phase` to `PILOT` and `pilot_acceptance_record` to `null`. If any assessment is already accepted, disable the task instead, because `PILOT` accepts none.
- **Hold one PR:** convert it to a draft or add `nightly-hold`.

## Accept an assessment

1. Read the assessment in `maintenance/assessments/` and merge its PR. It is now a recorded `CANDIDATE`, not a published score.
2. Add its ID to `accepted_assessments` in a governance PR that you merge.
3. The next due release adds it to the CSV and atlas.

To decline, leave the ID out. The assessor can record `WITHDRAWN` with your reason.

## Release

In one PR on the study branch:

1. Append the accepted rows to `data/pactrih_scores.csv`. Leave every existing byte unchanged.
2. Append a `REVIEWED` transition for each, with the control file as its decision record.
3. Run `build_atlas.py --write`, then follow the reviewed update procedure in the study's `scripts/README.md` for pins, metadata, manifest and changelog.
4. Describe PCA and cluster changes as effects of the new cohort, not as ethical change.
5. Check the atlas in a real browser and record exactly what was tested. Headless Chromium through Playwright counts, if someone looks at the screenshots. jsdom does not.
6. Run `check-delta --mode release`, `validate`, the study commands and the author preflight.

## Recover

| Situation | What to do |
| --- | --- |
| A tool says it requires Unicode 15.0.0 | Run it with Python 3.12. Do not change the required version |
| Run stopped partway | Start again. `append` ignores records already present, and the queue suppresses finished work |
| `append` says evidence changed | Re-evaluate at current `main`. Never edit the fingerprint |
| `validate` says published history changed | Restore the file from `origin/main`, then append a new record |
| Merge conflict in a ledger | Keep every published line in order and put the branch's new lines after them |
| Branch has unfamiliar commits | Stop. Find their author before adding anything |
| Checkpoint is not an ancestor of `main` | Stop. Correct it in a reviewed change; do not guess an older commit |
| Audit fails | Fix the cause with a new commit. Do not loosen the check |

## Undo a published score

Roll forward; never rewrite history.

1. Open an evidence review that explains the error, then record `REASSESSMENT_REQUIRED`.
2. Prepare and accept a corrected assessment that supersedes it.
3. Publish a new release. The old vector stays in the ledger and Git history.

If the atlas itself is broken, regenerate it from the last good CSV in a new release.

## Change how it works

The method, anchors, baseline, schemas, tools and this policy change only through separate owner-reviewed PRs. The agent may propose such a change in its report. If it ever edits one, treat that as a fault and disable the task.
