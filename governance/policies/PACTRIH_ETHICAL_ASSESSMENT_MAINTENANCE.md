# PACTRIH ethical assessment maintenance

This policy governs the recurring PACTRIH assessor. The method belongs to the study: [scoring](../../studies/pactrih-ethical-topology/methodology/SCORING_PROTOCOL.md), eligibility and assessment (`studies/pactrih-ethical-topology/methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md`), and calibration (`studies/pactrih-ethical-topology/methodology/CALIBRATION_AND_DRIFT.md`). The agent runs the [recurring prompt](PACTRIH_AGENT_PROMPT.md); operators use the [runbook](PACTRIH_OPERATIONS_RUNBOOK.md).

**Governing principle: a score is earned through evidence. Cohort growth is never a goal. A run that finds nobody ready to score is a success.**

## Responsibility

The assessor finds candidates, screens whether their evidence supports an ethical profile, prepares independent assessments of those that qualify, and watches existing profiles for changed evidence. Three neighbouring jobs stay separate:

| Question | Owner |
| --- | --- |
| Does substantial analysis of this character exist? | Character discovery agent |
| Can this character be modelled from the evidence? | Reconstruction evaluator |
| Does the evidence support an ethical profile, and which one? | PACTRIH assessor |
| What happened, and what does it mean? | The series or study author |

Discovery rows route to candidates. Reconstruction grades may hint at evidence depth. Neither is evidence for an axis, and a PACTRIH score is never evidence about a character anywhere in the repository.

## Write boundary

| Output | Routine run | Merged by |
| --- | --- | --- |
| `maintenance/eligibility/`, `maintenance/calibration/exercises.jsonl`, `maintenance/checkpoint.json` | Append or update | Merge gate |
| `maintenance/assessments/` | Append | Owner |
| CSV, `data/inherited_successors.json`, atlas, release metadata, `scripts/validate_scores.py` pins, study README and changelog | Only in the release that publishes its new assessments | Owner |
| `methodology/`, `maintenance/baseline_profiles.jsonl`, `maintenance/calibration/anchor_bank.json`, generator | Never | Owner, as separate work |
| Anything outside `studies/pactrih-ethical-topology/` | Never | — |

Paths are relative to the study. `pactrih_maintenance.py check-delta` checks the list before each commit. The merge gate independently refuses to merge the owner rows, and the study branch cannot carry a path outside its root. The assessor never merges a PR, changes a control or policy, edits series prose, discovery rows or reconstruction records, or adds a GitHub Actions schedule.

## Records

Ledgers are JSONL, one file per subject, as `<namespace>/<subject>.jsonl`. They are append-only: the repository audit rejects any change to a published line. Current state is derived, so a correction is always a new record.

| Record | Purpose |
| --- | --- |
| `SCREENING` | Gates, axis sufficiency and disposition. It has no score field |
| `BASELINE` | Links each CSV row that predates this process to a subject and, where recorded, its evidence |
| `ASSESSMENT` | Both independent vectors, the adopted vector and the reconciliation |
| `EVIDENCE_REVIEW` | Whether changed evidence matters to an existing profile |
| `TRANSITION` | A lifecycle change and the records that justify it |
| `CALIBRATION` | One blind reassessment of an anchor |

Schemas are `governance/schemas/pactrih-*.schema.json`. Evidence uses the repository's restricted canonical JSON and exact-byte hashing under its own algorithm name, `PACTRIH_EVIDENCE_SET_V1`, keyed by profile. It cannot be mistaken for a reconstruction fingerprint. The [published dataset](../../studies/pactrih-ethical-topology/data/README.md) combines the CSV with its append-only inherited corrections. A vector in `ASSESSMENT` is a proposal until the owner merges its release.

## Choosing work

`queue` derives candidates from an exact `main` commit and the recorded checkpoint. It covers the whole discovery registry and also lists changed analysis that no discovery row cites.

| Tier | Work |
| --- | --- |
| 1 | A scored profile whose cited evidence changed, or which already needs reassessment |
| 2 | Eligible profiles awaiting assessment; deferred profiles whose evidence or trigger changed; unscored profiles screened under an earlier method |
| 3 | New or revised analysis of a subject never screened |
| 4 | A scored profile with substantial new analysis nearby, including inherited rows whose import predates it |
| 5 | Backfill of subjects never screened |

Within a tier, reviewed analysis of choices comes first, then the least-represented franchise, then an order derived from a hash. Mention counts, prominence, reconstruction grade and popularity never set priority. A deferred profile with unchanged evidence is suppressed, and the output says how many were. A new method version lifts that suppression once for each unscored profile, unless its sources are blocked. Never-screened and screened-but-insufficient are different states.

Studies of [real people](../../characters/README.md#real-people) are outside this policy: screen and score none of their subjects and cite none of their files. The queue does not list them. The published rows on historical people stay as they are, and a method for scoring such people would need the owner's separate decision.

A project can ask scoring to wait while it is still writing its evidence ([Evaluation holds](../../characters/README.md#evaluation-holds)). The queue leaves out the held subjects, counts them as `EVALUATION_HOLD`, and lists the reason per project under `evaluation_holds`. Do not screen, score or reassess a held subject. A published profile whose cited evidence changed stays in tier 1 and carries an `evaluation_hold`: record its evidence review, and let any reassessment wait. A hold is a scheduling rule. It is not a finding about eligibility, so it creates no screening record. Source completion with pending `evaluation_readiness` still holds; after accepted closeout is integrated, the normal queue returns without an evidence edit. Report malformed declarations to the project author, not as an eligibility finding.

The evaluator may choose a lower item for a stated analytical reason, such as a contradictory or developing character. `coverage` shows where the dataset is thin. It is context for that choice and never a reason to admit or score anyone. It also counts unsupported axes under each method version. If one axis fails far more often than the rest, report it as a method question.

## Required sequence

1. Screen, with no numbers.
2. Review eligibility in a separate context that forms its own view first.
3. Score only `ELIGIBLE` or `ELIGIBLE_WITH_LIMITS` profiles.
4. Score twice, in separate contexts, the second blind to the first.
5. Reconcile against evidence, never by averaging, and keep both originals.

Validation enforces the order, the separate context IDs, all seven axes, scores from 0 to 10 in steps of 0.5, a stated basis for every half point proposed or adopted, evidence that was screened at the same bytes, and a kind and written resolution wherever the independent scores differ. Records made under methods 1.0 and 1.1 allow whole scores only. Validation cannot judge whether a finding is right, or whether a half point is a disguised compromise.

## Changing the method

The eligibility protocol declares the method version in force, and only the owner's merge changes it. Validation refuses a new judgment made under any other version. This includes evidence reviews and calibration. A new assessment must cite the latest eligible screening of its profile under that same method. Earlier records keep the version they were made under and are never edited.

A method change needs a stated reason, a comparison of old and new rules by evaluators who do not know which is which or what result is expected, and a record of its disagreements. Matching published scores is not a goal. Published scores stay as they are: a method change reopens unscored screenings, not assessments.

The assessor reports method questions and never settles them by changing a rule.

If the runtime cannot create separate contexts, the run may do discovery and currentness checks only. It must not screen or score, and must report the blocker. One context playing several roles is not independence.

## Acceptance and release

**The owner's merge is the acceptance, and it publishes the scores.** Each assessment PR includes the `REVIEWED` transition, the CSV update or inherited successor, the rebuilt atlas and the updated metadata, pins and changelog. There is no separate approval list.

The merge gate refuses every path that can carry a score, so no agent can supply that merge. A comment or approval does not count, because every agent acts through the owner's account.

`governance/repository-controls/pactrih-assessment-policy.json` holds the `operating_phase`. It starts as `PILOT`, in which unattended runs are read-only. `ROUTINE` needs an acceptance record in `governance/reports/`.

Validation requires a new assessment to arrive with its release, each new row to equal its assessment, and every published row to stay unchanged unless a reviewed successor replaces it.

### Review before merge

First establish whether the original evidence packet and blind scoring were valid. A confirmed breach, such as supplying an evaluator with material that already failed E2, invalidates the entire pending assessment. Revised citations cannot establish an independent judgment. Preserve the original work in the PR history, rebuild the evidence from current authority, repeat screening and review, and have fresh independent contexts score all seven axes and reconcile them. Withhold the review, its proposed values and all previous judgments from the replacement team. Withhold publication until a valid replacement and its release pass the required checks. A later change to evidence that was valid when used follows the ordinary evidence review procedure.

The following reopening rules apply only to an otherwise valid assessment.

A comment on the open PR can correct a fact or ask how the protocol applies. It cannot set a value. An axis is re-decided only when a corrected fact or an answered protocol question could change it, and then by a fresh adjudicator that never sees the review, a value it names, or the earlier adopted value. A fact from outside the repository goes to the series analysis first. A question the protocol does not answer is a method question. The assessment records each reopening, and validation requires a separate adjudicator context, the earlier value of every reopened axis and a written resolution. It cannot check what the adjudicator was shown; the record says.

Adjudicators must be fresh across the profile's full history, including superseded screenings and assessments. Record reopenings in chronological order. Each `prior` gives the adopted scores immediately before that decision. `coverage` counts each change separately, so a move from 6 to 5 and then to 7 counts as one lowering and one raise. If reopenings only ever move one way, look at how reviews are handled. That is not evidence that any score is wrong.

A release needs a check in a real browser. jsdom and deterministic builds do not count. If the runtime has no browser, the PR says so and stays a draft.

The first 100 CSV rows and their import pins never change. A material review flags the current profile for reassessment and leaves its published values in force. Follow [the inherited correction procedure](../../studies/pactrih-ethical-topology/methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md#6-correcting-an-inherited-row) for a fresh screening, independent assessment and reciprocal supersession. The release appends the successor even when the numbers agree. Every earlier entry remains visible in the atlas. Only the latest publication counts toward the cohort.

## Publication and failure

- One instance and one continuing branch, `studies/pactrih-ethical-topology`, with at most one open PR. A PR the owner has marked as a draft or with `nightly-hold` takes no more records. A PR that holds `new_assessments_per_pr` new assessments takes no more assessments, but evidence reviews and screenings keep landing in it, without a limit per PR. A PR with no assessment publishes no score, so the CI agent may merge it without the owner.
- The checkpoint advances to a commit only after that commit's queue was reviewed, and counts only once it is on `main`.
- `append` is safe to repeat, and it stops if cited evidence has changed on `main` since the evaluation.
- No commit, PR or comment when nothing changed. No force-push.
- Stop on an ambiguous identity, a failed check, missing access or unexpected branch content, and report it. Never loosen a check to finish a run.

Recurring targets are in the control file: new screenings and assessments per run, new assessments per PR, and the calibration interval. They are ceilings on attention, not quotas. Validation refuses a change that adds more assessments than `new_assessments_per_pr`. The per-run limits rest on the assessor.
