# Scripts

[build_atlas.py](build_atlas.py) generates the standalone v4 atlas and projection metadata from the canonical CSV, the maintained [HTML template](atlas_template.html), and the pinned [v3 reference](../data/atlas_reference.json). Without `--write` it checks byte-for-byte reproducibility. It never changes scores or acceptance pins. [validate_scores.py](validate_scores.py) independently checks the release and the preserved import lineage. Python 3.10+ and Node.js on PATH are required; no third-party Python package is needed. Run from the repository root:

```sh
python studies/pactrih-ethical-topology/scripts/build_atlas.py
python studies/pactrih-ethical-topology/scripts/validate_scores.py
python -m unittest discover -s studies/pactrih-ethical-topology/scripts/tests -p 'test_*.py'
```

Validation checks independent current-release hashes, the verbatim 100-row prefix and its original v12 source hash, exact embedding parity, formulas, the complete deterministic PCA/Ward/template rebuild, standalone resources, and JavaScript syntax. Tests corrupt scores, descriptions, row order/counts, units, formulas, PCA metadata, encoding and JavaScript. They also test covariance/eigenvector identities, original-coordinate regression, every original cluster membership, exact Ward costs, tie behavior and byte reproducibility. These are explicit study preflight obligations; the global audit currently discovers only `tools/tests`.

## Deterministic projection specification

The input order is CSV order; identity and all seven axes come solely from that
file. Distances use raw, equally weighted, unstandardized P/A/C/T/R/I/H without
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
sum of squared errors, `nA*nB/(nA+nB) * ||meanA-meanB||²`. Integer axis sums and
member counts produce exact rational costs. Equal costs are resolved by the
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
retained by exact identity; all 17 new rows default to ordinary labels.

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

1. Start from current main and the continuing `studies/pactrih-ethical-topology` branch under the live repository checklist. Preserve the adopted baseline in Git history. Obtain authorized evidence-backed additions or corrections; retain unaffected records verbatim. Never reconstruct scores from the methodological handoff.
2. Update the CSV as the numerical source and recompute only the documented ethics-map formulas. The validator deliberately rejects a changed count, byte hash, or stale embedding. Do not suppress that failure or simply repin a changed file.
3. Rebuild with `python studies/pactrih-ethical-topology/scripts/build_atlas.py --write`. Review the PCA and Ward outputs against the specification above, including changed fitted coordinates, memberships, ID alignment and priority labels. A future algorithm change requires its own evidence and tests; copying numerical rows alone is insufficient.
4. Compare every identity, axis, description and unit with the CSV; review all derived metadata and changes. Only then update current-release pins/counts, the successor manifest, mutation tests, version records and receipt together in the study PR. Preserve the independent original-prefix pins and historical source manifest. Never represent old v12/v3 hashes as new data, or repin a change merely to suppress a failure.
5. Run both commands above, then smoke-test the local HTML offline: ethics/PCA, each k=8/10/12 cluster view, every unit filter and marker, search/selection, four-profile radar, nearest-neighbor selection, labels and clear. Confirm no page errors or external requests. Run the live repository author preflight and required commit preparation, publish without force, and await housekeeping and the final-head integration audit. The CI agent/owner handles integration.

The v13/v4 successor satisfies the generator requirement formerly left open by
the frozen import. Every later release still needs evidence review, synchronized
metadata, tests and the repository's exact-head audit. A successful generator
run alone does not authorize or certify a new assessment.
