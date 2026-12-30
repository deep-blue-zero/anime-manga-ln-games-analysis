---
study: PACTRIH_ETHICAL_TOPOLOGY
artifact_type: study_entrypoint
scope: CSV_V13_AND_ATLAS_V4_CHARACTER_ADDITIONS
generation: V0.3
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# PACTRIH Ethical Topology

**[Open the hosted Interactive Ethical Atlas](https://deep-blue-zero.github.io/anime-manga-ln-games-analysis/pactrih/)** on GitHub Pages. Explore the published profiles in your browser without downloading a file.

## What is PACTRIH?

PACTRIH is a framework for comparing how fictional characters, groups and historical figures make ethical choices. A character’s profile can cover a single season or a particular stretch of a novel. Each letter names one of seven dimensions.

| Axis | What it asks |
| --- | --- |
| **P** — Personhood recognition | Do they recognize that other people matter in their own right? |
| **A** — Autonomy respect | How far do they honor others’ choices, boundaries and refusals? |
| **C** — Normative constraint | How strongly do promises, duties, loyalties or principles bind them when keeping them costs something? |
| **T** — Transpersonal telos | How far do goals beyond immediate desires and close relationships guide their conduct? |
| **R** — Moral reflexivity | Can they recognize their own wrongdoing, weigh competing claims and rethink what they believe is right? |
| **I** — Instrumentality | How readily do they use other people as leverage or as tools to reach a goal? |
| **H** — Harm permissiveness | How much serious harm are they willing to cause or allow in pursuit of a goal? |

Each axis is an estimate from **0 to 10**, in steps of 0.5. Whole numbers are the main calibration anchors, and a half point marks a judgment between two of them. It does not mean more certainty. Through dataset v27 every published score was a whole number; dataset v28 publishes the first half point. Higher means more of that trait, so a higher H means greater willingness to accept harm. There is no overall moral grade.

For example, two organizers might devote years to protecting a neighborhood. One invites volunteers and accepts refusals. The other uses personal debts to pressure neighbors into helping. Both show a sustained commitment to the community (**T**), yet they differ in how they respect others’ choices (**A**) and use people to get things done (**I**).

Read the [full definitions](methodology/SCORING_PROTOCOL.md#constructs) or [compare profiles in the hosted atlas](https://deep-blue-zero.github.io/anime-manga-ln-games-analysis/pactrih/).

This study root holds the PACTRIH ethical-topology framework, canonical machine-readable data, a reproducible interactive atlas, validation tooling, and audit material. The [release manifest](audits/release_manifest.json) gives the current version and counts. All 100 inherited records remain verbatim; every later row is a scoped character assessment.

## Intended layout

- `methodology/` — framework definitions, scoring rubrics, self-report instrument specifications, and methodological notes.
- `data/` — canonical machine-readable datasets and schemas. The numerical dataset should be the source of truth for generated atlas artifacts.
- `interactive/` — generated human-facing interactive deliverables such as the atlas and self-report survey.
- `scripts/` — deterministic generation, validation, and analysis tooling.
- `maintenance/` — eligibility, assessment, currentness and calibration records.
- `audits/` — manifests, validation reports, and reproducibility checks.
- `CHANGELOG.md` — study-level version and milestone history.

## Current release and retained baseline

- [Canonical CSV](data/pactrih_scores.csv) — the 100-row v12 prefix is preserved byte-for-byte and new profiles are appended. The original prefix's encoding conversion remains reversible to the supplied v12 source hash.
- [Inherited successor history](data/inherited_successors.json) — reviewed corrections in publication order. [Reading the dataset](data/README.md) explains how to obtain one current score per profile.
- [Interactive Ethical Atlas v5](interactive/atlas.html) — standalone HTML rebuilt from the CSV and successor history with documented PCA and Ward conventions. This committed file is the canonical atlas. Download it and open the local file in a modern browser; GitHub's source viewer does not execute it. Initial use needs no server or network.
- [Hosted atlas](https://deep-blue-zero.github.io/anime-manga-ln-games-analysis/pactrih/) — serves the same bytes as the committed file and is republished after each accepted release. It is a reading copy with no authority of its own; see [GitHub Pages publication](../../governance/policies/PAGES_PUBLICATION.md).
- [Series index](data/series_index.json) — series titles and the series of imported rows, for the atlas's series menu only.
- [Scoring protocol](methodology/SCORING_PROTOCOL.md) and [addition review](audits/ADDITION_REVIEW.md) — source/era boundaries, per-axis evidence, counterevidence, confidence, independent review and final dispositions.
- [Release manifest](audits/release_manifest.json) and [projection metadata](audits/projection_metadata.json) — current versions, artifact hashes, PCA parameters and cluster continuity.
- [Historical source manifest](audits/source_manifest.json) and [import receipt](audits/IMPORT_RECEIPT.md) — unchanged records of the v12/v3 import. The original artifacts remain recoverable at the recorded Git basis.

Interpretive scores remain provisional. The v13 dossiers and the later [assessment records](maintenance/README.md) each assess one defined profile; they do not independently revalidate the 100 inherited interpretations. A successful build establishes numerical consistency and reproducibility, not the truth of an ethical judgment. Current source boundaries belong to the linked dossiers, not to an unqualified whole-franchise claim.

**Release acceptance:** each release needs a real-browser check of its exact
atlas. The [browser record](audits/BROWSER_ACCEPTANCE.md) says what was and was
not tested, and the validator refuses an atlas it does not name.

## Assessment maintenance

A recurring assessor can look for new candidates, screen their evidence, prepare
assessments and watch published profiles for changed evidence. An assessment
arrives in a PR with its release, and **the owner's merge publishes the scores**.
The assessor never edits a published score or merges its own work.

- [Eligibility and assessment protocol](methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md) and [calibration and drift](methodology/CALIBRATION_AND_DRIFT.md) — the method.
- [Maintenance records](maintenance/README.md) — screenings, deferrals, assessments and evidence reviews. The owner publishes assessments by merging the release.
- [Pilot report](audits/MAINTENANCE_PILOT_2026-12-14.md) — the first run, with its disagreements and limits.

## Validation and future changes

From the repository root, run:

```sh
python studies/pactrih-ethical-topology/scripts/build_atlas.py
python studies/pactrih-ethical-topology/scripts/validate_scores.py
python -m unittest discover -s studies/pactrih-ethical-topology/scripts/tests -p 'test_*.py'
```

Python 3.10+ and Node.js are required; the generator needs no third-party Python packages. The read-only validator checks schema, counts, the score scale, derived coordinates, exact parity between current profiles and atlas identities, order, scores, descriptions and units, JavaScript syntax, independent release pins, exact deterministic rebuild, and reconstruction of the original v12 CSV from the preserved prefix. Tests cover stale data, mutated metadata, numerical identities, tie handling and all original PCA/cluster values. The repository's current global audit does not discover study-local tests; run these commands explicitly before every study update.

The CSV and its inherited successor history together determine P/A/C/T/R/I/H and ethics-map coordinates. Atlas v4 is a **deterministically generated successor**. Its generator reproduces the supplied v3 PCA coordinates at their four-decimal precision and all three legacy Ward partitions on the original 100 rows. This establishes a tested successor implementation, not recovery of the absent original producer. The expanded cohort changes the fitted projection and can change memberships; an explicit maximum-overlap assignment retains legacy cluster IDs/colors where possible. Existing priority flags are preserved, with new rows unprioritized by default. See the [build and update procedure](scripts/README.md).

## Authority and versioning

The stable study path is `studies/pactrih-ethical-topology/`. Individual artifacts should use stable filenames and carry their own internal version metadata where needed; Git history and milestone tags should preserve longitudinal state rather than proliferating version-numbered filenames.

The canonical numerical dataset and the self-report instrument are related but independently versioned. Changes to one do not imply a version change to the other. The PACTRIH-SR questionnaire and respondent data are outside this import.

P/A/C/T/R/I/H are ordinal estimates on 0..10 in steps of 0.5 ([rules](methodology/SCORING_PROTOCOL.md#scale-and-resolution)). High C (normative constraint) and T (transpersonal telos) are morally unsigned; R is moral reflexivity, not goodness. Higher I/H mean greater instrumentality/harm permissiveness. Humane Regard=(P+A)/2 and Moral Structure=(C+T)/2 are visualization aids; there is no aggregate good/evil score. Distances and supplied Ward clusters use raw, equally weighted, unstandardized seven-axis vectors, without reversing I/H. Historical-agent profiles are provisional broad-period agent assessments; faction profiles are group-level assessments. Neither is interchangeable with a fictional individual.
