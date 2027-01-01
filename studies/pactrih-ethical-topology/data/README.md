# Data

[Open the hosted Interactive Ethical Atlas](https://deep-blue-zero.github.io/anime-manga-ln-games-analysis/pactrih/) to explore the published dataset visually. The dataset below remains the numerical authority.

[pactrih_scores.csv](pactrih_scores.csv) and [inherited_successors.json](inherited_successors.json) together publish the scores. The [release manifest](../audits/release_manifest.json) pins both files and gives the dataset version and counts. The CSV preserves the entire v12 header and 100 records byte for byte. New scoped profiles follow them.

To read current scores, start with the CSV in order. For each inherited character with a successor, use the **last** matching entry's seven scores and description in place of the original scores and Type. Keep the identity, unit and position. Compute Humane Regard as (P + A) / 2 and Moral Structure as (C + T) / 2. The study's `validate_scores.apply_successors(root, rows)` returns these rows and their history.

The generated history is append-only. Each entry links the original `baseline_id`, immediate `predecessor_id` and reviewed `assessment_id` to the same `csv_character`. An empty list leaves the CSV unchanged. A new entry preserves all prior vectors and descriptions, even when the review confirms every score. Pending reviews have no effect on the published dataset.

The exact schema is `Character,P,A,C,T,R,I,H,Type,Humane Regard,Moral Structure,Unit`. `Type` is the supplied ethical description; `Unit` distinguishes the analysis unit. Every axis is a number from 0 to 10 in steps of 0.5; Humane Regard=(P+A)/2 and Moral Structure=(C+T)/2. Preserve identity, order, descriptions, punctuation, Unicode, and unit labels.

Write a whole score without a decimal point (`5`) and a half point with one digit (`5.5`). The validator refuses `5.0`, `5.25`, blanks and anything outside the scale. A blank is never read as 0. Both derived columns have one decimal, or two when the mean ends in .25 or .75. Every score in dataset v25 is whole, so a reader that parses integers still works on it. Parse numbers instead: half points can appear in any release assessed under [method 1.2](../methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md#whole-and-half-points).

The imported v12 source used a UTF-8 BOM and CRLF. Its unchanged Git prefix removes the BOM and converts CRLF to LF; restoring those encoding bytes reproduces the supplied source SHA-256. Historical sizes and hashes remain in the [source manifest](../audits/source_manifest.json); the successor is recorded in the [release manifest](../audits/release_manifest.json). Validate with `python studies/pactrih-ethical-topology/scripts/validate_scores.py` from the repository root. A numerical change or addition requires the [reviewed update procedure](../scripts/README.md); editing only the CSV leaves the atlas stale.

[series_index.json](series_index.json) groups subjects by series in the atlas. A subject's series comes from its `profile_id` in the maintenance ledgers. `imported` covers only the v12 rows the ledgers leave unbound, matched by name. That is a display label, not an identity link or evidence, and a later ledger binding overrides it. `titles` holds the display names; a series without one shows as the words of its ID. Historical agents have no series.

[atlas_reference.json](atlas_reference.json) retains the v3 IDs, priority flags and PCA coordinates used for continuity and regression checks. It contains no authoritative character scores. Its source HTML hash and Git basis are recorded, and it is independently pinned by the validator.
