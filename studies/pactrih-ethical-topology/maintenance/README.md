# PACTRIH maintenance records

[Open the hosted Interactive Ethical Atlas](https://deep-blue-zero.github.io/anime-manga-ln-games-analysis/pactrih/) to view published profiles, rather than pending assessments.

These files hold the working history of the PACTRIH assessor: who was considered, why they were admitted or deferred, how they were assessed, and whether an assessment is still current. A vector recorded here is a proposal until the owner merges its release into the [published dataset](../data/README.md). A reassessment flag leaves the last publication in effect. See [inherited corrections](../methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md#6-correcting-an-inherited-row).

| Path | Holds | Who changes it |
| --- | --- | --- |
| `eligibility/<series>/<subject>.jsonl` | Screenings, including every deferral and its reopening conditions | Assessor, by appending |
| `assessments/<series>/<subject>.jsonl` | Assessments, evidence reviews and state changes | Assessor, by appending; owner merges |
| `calibration/exercises.jsonl` | Blind reassessments | Assessor, by appending |
| [`checkpoint.json`](checkpoint.json) | The last `main` commit whose queue was reviewed | Assessor |
| [`calibration/anchor_bank.json`](calibration/anchor_bank.json) | Profiles used to test evaluators | Owner-reviewed change |
| [`baseline_profiles.jsonl`](baseline_profiles.jsonl) | One identity and evidence record for each of the 117 rows published before this process | Owner-reviewed change |

A published line never changes. A correction is a new line that names the old one.

## Reading the baseline

`EVIDENCE_BOUND` rows (17) have fingerprinted evidence, so a later change to it can be detected. `IDENTITY_ONLY` rows (35) are matched to an analysed subject, which prevents a second assessment, but their evidence was never recorded. `UNBOUND` rows (65) have no such match. The last two groups make no claim about why a score was given.

## Useful commands

```sh
python tools/pactrih_maintenance.py queue --commit origin/main
python tools/pactrih_maintenance.py currentness --commit origin/main
python tools/pactrih_maintenance.py drift
python tools/pactrih_maintenance.py validate
```

The method is in [eligibility and assessment](../methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md) and [calibration and drift](../methodology/CALIBRATION_AND_DRIFT.md). Operating rules are in the repository's PACTRIH maintenance policy and runbook under `governance/policies/`.
