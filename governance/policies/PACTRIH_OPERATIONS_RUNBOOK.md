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
- **Keep it looking but not writing:** set `operating_phase` to `PILOT` and `pilot_acceptance_record` to `null`. Once the assessor has published a score, disable the task instead, because `PILOT` allows no reviewed assessment.
- **Hold one PR:** convert it to a draft or add `nightly-hold`.

## Accept an assessment

Merging the PR publishes its scores. Before you merge, read the score table in the description and the assessment in `maintenance/assessments/`.

To challenge a finding, comment on the PR. Give a fact with its location in the repository's analysis, or a question about the protocol with its passage. Naming a value you would prefer is fine, but it changes nothing by itself. A follow-up turn in the run's session, or the next run, answers each point. Where a fact or protocol answer could change a score, a fresh context that never sees your comment decides that axis again, and the assessment records it under `reopenings`. `coverage` counts reopenings by direction.

If the original packet violated evidence authority or blinding, hold the PR. Require a rebuilt packet, a fresh eligibility decision and a complete independent assessment under [the invalidation procedure](PACTRIH_AGENT_PROMPT.md#check-the-original-packet-first). Check the replacement and regenerated release before merging, even when every score is unchanged. If the team cannot repeat the assessment validly, leave it unpublished.

To decline, do not merge. Close the PR and say why, or ask for the assessment to be removed and the release rebuilt. Nothing in an unmerged PR is published.

## Release

On the study branch, in the PR that adds the assessment:

1. For a new assessment, append it and a `REVIEWED` transition with the control file as its decision record. For a reopening before merge, update the pending assessment in place and retain its transition.
2. Follow the reviewed update procedure in the study's `scripts/README.md`. If review changes a pending score, first fetch and merge current `origin/main`. Use `publish_release.py --rebuild-pending` with the date and a `--type` for every pending review. This replaces the PR's draft releases with one release based on the last published version.
3. Describe PCA and cluster changes as effects of the new cohort, not as ethical change.
4. Check the atlas in a real browser and record exactly what was tested. Headless Chromium through Playwright counts, if someone looks at the screenshots. jsdom does not.
5. Run `check-delta --mode release`, `validate`, the study commands and the author preflight.

Once [GitHub Pages](PAGES_PUBLICATION.md) is active, the merged release also replaces the hosted atlas after `main`'s audit passes. Nothing extra is needed.

### Correct an inherited v12 character

1. Look up the identity in `maintenance/baseline_profiles.jsonl`. Use the last published assessment for that baseline in `data/inherited_successors.json`, or the baseline ID for a first correction. Stop and report an unresolved identity. A different period or continuity needs its own profile.
2. Append the material `EVIDENCE_REVIEW` and the transition to `REASSESSMENT_REQUIRED` citing it, unless already recorded. This can stand alone. The published score stays in force.
3. Follow [protocol §6](../../studies/pactrih-ethical-topology/methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md#6-correcting-an-inherited-row) for the fresh screening and two independent judgments. If eligible, append the reconciled assessment, its `REVIEWED` transition and the predecessor's `SUPERSEDED` transition citing the new assessment, in that order.
4. Run `python studies/pactrih-ethical-topology/scripts/publish_release.py --date YYYY-MM-DD --type "Name=Description"` with the exact CSV name. Check that the v12 prefix and previous corrections stayed intact. Compare the latest seven scores with the review and open the character's atlas history. Repeat for an unchanged vector too.
5. Complete the release checks above, including browser evidence and `publish_release.py --refresh`. Show the previous and proposed vectors in the owner review.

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
2. Prepare a corrected assessment that supersedes it, with its release.
3. Merge that PR. The old vector stays in the ledger and Git history.

If the atlas itself is broken, regenerate it from the last accepted CSV and its matching successor history in a new release.

## Change how it works

To change the scoring or screening rules, edit the study's `methodology/` files in an owner-reviewed study PR and raise the version on the protocol's `Method version:` line. Check the queue on the merged commit. Unchanged, unscored profiles return once as `METHOD_CHANGED_RESCREEN`. Evidence changes take precedence, and an unchanged authority block stays closed. Verify that the superseding screening clears the method trigger. `coverage` counts only the latest screening per profile. Use the append-only ledgers for historical comparisons. Never reset a checkpoint to force a rescreening.

The method, anchors, baseline, schemas, tools and this policy change only through separate owner-reviewed PRs. The agent may propose such a change in its report. If it ever edits one, treat that as a fault and disable the task.
