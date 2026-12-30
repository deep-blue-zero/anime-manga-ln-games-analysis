# Scripts

[Open the hosted Interactive Ethical Atlas](https://deep-blue-zero.github.io/anime-manga-ln-games-analysis/pactrih/) to view the deployed reading copy from audited main; the scripts below reproduce the canonical local file.

[build_atlas.py](build_atlas.py) generates the standalone v5 atlas and projection metadata from the [CSV and inherited successor history](../data/README.md), the maintained [HTML template](atlas_template.html), the [series index](../data/series_index.json), and the pinned [v3 reference](../data/atlas_reference.json). Without `--write` it checks byte-for-byte reproducibility. It never changes scores or acceptance pins. [validate_scores.py](validate_scores.py) independently checks the release and the preserved import lineage. Python 3.10+ and Node.js on PATH are required; no third-party Python package is needed. Run from the repository root:

```sh
python studies/pactrih-ethical-topology/scripts/build_atlas.py
python studies/pactrih-ethical-topology/scripts/validate_scores.py
python -m unittest discover -s studies/pactrih-ethical-topology/scripts/tests -p 'test_*.py'
```

Validation checks independent current-release hashes, the verbatim 100-row prefix and its original v12 source hash, exact embedding parity, formulas, the complete deterministic PCA/Ward/template rebuild, standalone resources, and JavaScript syntax. Tests corrupt scores, descriptions, row order/counts, units, formulas, PCA metadata, encoding and JavaScript. They also test covariance/eigenvector identities, original-coordinate regression, every original cluster membership, exact Ward costs, tie behavior and byte reproducibility. Half-point tests build [a disposable copy of the study](tests/half_point_fixture.py) with two synthetic profiles and publish it through the real release path. No canonical file is touched. These are explicit study preflight obligations; the global audit currently discovers only `tools/tests`.

## Deterministic projection specification

The CSV fixes input order and identity. Apply the latest reviewed inherited
successor where present before fitting the seven axes. Distances use raw, equally weighted, unstandardized P/A/C/T/R/I/H without
inverting I/H. No fitting occurs separately by analysis unit or UI filter.

**PCA.** Subtract each column mean and form the sample covariance matrix using
denominator `n-1`. A seven-by-seven maximum-pivot Jacobi eigensolver selects the
largest absolute off-diagonal element; ties use the earlier axis pair. It stops
at absolute off-diagonal magnitude `1e-14` or fails after 10,000 rotations.
Components are ordered by descending eigenvalue, with solver column order for
exact eigenvalue ties. Each component's largest absolute loading is positive;
axis order breaks equal loading magnitudes. Project all centered vectors onto
the first two components and round coordinates to six decimal places. Metadata
is rounded to twelve places, UI explained variance to one percent decimal.
The fitted means, loadings, eigenvalues and explained-variance ratios are in
[projection_metadata.json](../audits/projection_metadata.json).

**Ward.** Agglomerate the pair with the smallest increase in within-cluster
sum of squared errors, `nA*nB/(nA+nB) * ||meanA-meanB||²`. Axis sums are kept as whole numbers
of half points, so they and the member counts produce exact rational costs. For
whole scores the costs equal those of earlier releases. Equal costs are resolved by the
lexicographic pair of sorted Unicode subject-name tuples. This rule does not
depend on the incidental CSV order. Cuts stop at exactly 8, 10 or 12 active
clusters; exact rational costs and node membership counts are retained in the
projection metadata. Ward height, if needed for comparison with a distance
implementation, is `sqrt(2 * SSE increment)`.

**Stable display IDs.** For each k, sort final groups by their sorted identity
tuples and choose the one-to-one assignment to legacy IDs 1..k that maximizes
the number of unchanged v3 member labels among the original 100 subjects. A
dynamic-programming assignment uses the lexicographically smallest label tuple
when optima tie. Keep the existing palette indexed by that ID. Membership changes
remain visible in the metadata; an ID is a display-continuity convention, not a
permanent ethical class or a moral rank. The original priority-label flags are
retained by exact identity; all later rows default to ordinary labels.

**Compatibility and dependencies.** On the original 100-row prefix, this
implementation reproduces every supplied PCA coordinate at v3's four-decimal
precision and every supplied Ward membership at all three k values. An
independent check with NumPy 2.3.5 and SciPy 1.17.0 found maximum PCA eigenvalue
discrepancy below `4e-13` and identical Ward co-membership for that baseline.
These packages were verification tools only. The runtime uses the Python
standard library; the release was built with Python 3.12.16 and checked with
Node.js v24.22.3. This is a tested successor implementation, not a claim to have
recovered the absent original producer or its dependency versions.

## Optional offline DOM verification

[test_atlas_dom.js](test_atlas_dom.js) runs the unchanged inline application
with jsdom and emits a detailed JSON result to standard output. It checks the
actual handlers, SVG attributes and canonical values without editing files.
Install the optional, pinned test dependency outside the checkout:

```sh
pactrih_dom_deps=$(mktemp -d)
npm install --prefix "$pactrih_dom_deps" --ignore-scripts jsdom@31.1.0
NODE_PATH="$pactrih_dom_deps/node_modules" node studies/pactrih-ethical-topology/scripts/test_atlas_dom.js
```

The recorded run used Node.js v24.22.3. jsdom needs no browser download and has
no rendering engine. This optional test does not replace the real-browser smoke
check below; its exact coverage and limits are in
[DOM_VERIFICATION.md](../audits/DOM_VERIFICATION.md). Current acceptance status is
in [VALIDATION_REPORT.md](../audits/VALIDATION_REPORT.md).

## Reviewed update procedure

Scores come only from a `REVIEWED` assessment in `maintenance/assessments/`. Never edit the CSV, the inherited successor history, the atlas, a pin or a hash by hand. Work on the continuing `studies/pactrih-ethical-topology` branch, from current main.

1. Supply a one-line ethical description for each unpublished review. Use the exact CSV name for an inherited correction.

   ```sh
   python studies/pactrih-ethical-topology/scripts/publish_release.py --date YYYY-MM-DD --type "Name=Description"
   ```

   [publish_release.py](publish_release.py) appends new profiles and replaces superseded post-v12 rows in place. For [an inherited correction](../methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md#6-correcting-an-inherited-row), it appends the review to `data/inherited_successors.json` and preserves the import. It advances the dataset version even for an unchanged vector, rebuilds the atlas and updates counts, pins, manifest and changelog together.

   If review changes a score already included in the open PR, amend the pending assessment under its existing ID. Fetch and merge current `origin/main`, then rebuild with one `--type` per pending review across **all** runs in the PR.

   ```sh
   python studies/pactrih-ethical-topology/scripts/publish_release.py --rebuild-pending --date YYYY-MM-DD --type "Name=Description"
   ```

   The rebuild starts from the fetched release, checks that published ledger records are intact and replaces the draft releases with a single version following `main`. It regenerates the CSV, inherited corrections, atlas, pins, manifest and changelog together. Repeat steps 2–6. Use the ordinary command again when adding new assessments in a later run.
2. Read the diff. Compare each new row or inherited successor with its assessment, and review the changed projection and clusters against the specification above.
3. Check the atlas in a real browser, offline. This needs Node.js 22+ and Chrome or Chromium, and no packages:

   ```sh
   CHROME_PATH=/path/to/chrome node studies/pactrih-ethical-topology/scripts/check_atlas_browser.js OUTPUT_DIR
   ```

   [check_atlas_browser.js](check_atlas_browser.js) covers the opening view, every series, the group buttons, marker shapes, a phone layout, search, selection, radar, every scoped name, neighbors, labels, tooltip and clear, and fails on a page error or an outside request. To see half points in the atlas, run `python studies/pactrih-ethical-topology/scripts/tests/half_point_fixture.py EMPTY_DIR`, then the same check on the copy it builds. Look at the screenshots it saves and inspect the v12 and subsequent values for any corrected character.
4. Rewrite [BROWSER_ACCEPTANCE.md](../audits/BROWSER_ACCEPTANCE.md) with the atlas SHA-256, the environment and what you saw.
5. Run `publish_release.py --refresh` to update the manifest's file fingerprints. Repeat it after any later edit to a listed file.
6. Run the three commands at the top of this page, then the repository's author preflight. The validator refuses an atlas whose hash the browser record does not name.

Keep the original-prefix pins and the historical source manifest unchanged. Never repin a file to silence a failure you have not explained. A change to the projection algorithm, the template or the series index is separate work and needs its own evidence and tests. Raise `ATLAS_VERSION` for a visible change, run `publish_release.py --atlas-only --date YYYY-MM-DD`, describe it in the changelog, then do steps 3–6. That command publishes no score and keeps the dataset version. A successful build does not certify an assessment; the owner's merge accepts and publishes it.
