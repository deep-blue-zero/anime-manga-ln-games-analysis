---
study: PACTRIH_ETHICAL_TOPOLOGY
artifact_type: technical_review
scope: CSV_V13_ATLAS_V4_IMPLEMENTATION
generation: V1.0
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Independent technical review: PACTRIH CSV and atlas successor

**Reviewer:** Re:Zero/Mushoku evaluator
**Date:** 2026-12-10
**Scope:** Read-only review of `build_atlas.py`, `validate_scores.py`, `test_build_atlas.py`, `test_validate_scores.py`, and the associated template/reference surfaces.
**Disposition:** **PASS for the reviewed implementation after two generator fixes.** Final release-pin/manifest validation and browser interaction acceptance remain separate pending integration tasks. This report does not mark them complete.

## Findings requiring correction

Two reproducible generator defects were reported to the integrating author and corrected there. This reviewer made no repository edits.

### 1. Text could close its enclosing script — corrected and verified

Previously, `generate()` inserted ordinary `json.dumps(..., ensure_ascii=False)` output into an HTML script element. A CSV Type equal to `literal </script> marker` round-tripped through JSON but terminated the HTML script element early. Extracted JavaScript then failed Node's syntax check. This is an HTML embedding boundary problem, even when the string is valid JavaScript data.

The integrating author now escapes `<` as the literal JSON escape `\u003c`, and also escapes U+2028/U+2029. JSON decoding recovers the exact input text while the HTML parser cannot recognize a data-contained script end tag. The new round-trip test successfully parses the recovered Type and runs Node syntax checking. The existing tooltip/name DOM paths also use `escapeHtml` or `textContent`, rather than injecting unescaped subject text into markup.

### 2. Template expansion could rewrite data — corrected and verified

Previously, token replacements ran sequentially on the already modified template. A Type equal to `literal @@COUNT@@ placeholder` silently became `literal 117 placeholder` after insertion of the raw JSON. JavaScript remained syntactically valid. CSV/HTML parity would reject this later, but generation itself had altered user data.

The integrating author now checks the placeholder set on the original template and performs a single regex substitution callback on that original text. Tokens that occur inside inserted data are not re-expanded. The rendered text is no longer globally scanned for `@@`. New tests preserve `@@COUNT@@` and `@@OTHER@@` literally and verify Node syntax. All three new adversarial-text cases passed in this review.

These fixes leave current ordinary subject strings and numerical projections unchanged.

## Numerical correctness

### PCA

The implementation performs the declared operation: seven raw, equally weighted axes; column centering; sample covariance with denominator `n−1`; symmetric maximum-pivot Jacobi rotations; descending eigenvalue order; a deterministic loading-sign convention; then projection onto the first two components. The rotation updates, eigenvector updates and component orientation are consistent. Six-decimal coordinates and twelve-decimal metadata are explicitly different output precisions. Zero total variance receives zero ratios, and the existing test covers this case.

An independent NumPy comparison on the **current 117 rows** found:

| Check | Observed result |
|---|---:|
| Largest eigenvalue discrepancy | `4.294897770762418e-13` |
| Largest coordinate discrepancy before accounting for six-decimal output rounding | `4.995462621337765e-07` |
| CSV/embedded identity, axes, Type and unit parity | PASS |
| Generated JavaScript syntax | PASS |
| Generated HTML and metadata equal saved current files | PASS |

The coordinate discrepancy is within the expected half-unit at six decimal places. The metadata tests independently check covariance eigenvector equations, orthogonality, unit length, trace and variance-ratio sum. These are mathematical invariants, not merely copies of the generator's return values.

### Ward clustering

For cluster sizes `na`, `nb` and integer axis-sum vectors `sa`, `sb`, the code computes

`sum((nb * sa[j] - na * sb[j]) ** 2) / (na * nb * (na + nb))`.

This is exactly `na*nb/(na+nb) * ||meanA−meanB||²`, the increase in within-cluster sum of squared error. `Fraction` avoids floating ambiguity in the cost comparison. Heap entries involving inactive nodes are discarded correctly; newly created node IDs are never reused. Cluster identity tuples provide the declared tie rule independently of CSV order. Cuts are recorded at exactly 12, 10 and 8 active clusters.

**The current 117-row cuts are not identical to SciPy's cuts. This is an expected tie-policy difference, not a demonstrated numerical defect.** The original 100-row regression still reproduces every inherited membership at all three cuts. On the expanded set:

- The first merge selected by this implementation and the first selected by SciPy each have exact SSE cost `1/2`, but choose different pairs.
- Every one of SciPy's 109 merges through k=8 was independently checked against the exact minimum rational Ward cost in its then-current active partition. There were **zero non-minimal merges**.
- Forty-six of those stages had more than one exact minimum.
- The resulting expanded cuts differ in 41, 31 and 31 unordered co-membership pairs at k=8, 10 and 12 respectively.

Both histories satisfy Ward's objective; their deterministic tie policies choose different valid histories. Retain the documented exact-rational/lexicographic rule. Do not describe the 117-row result as reproducing SciPy's partition. The existing statement about the 100-row baseline remains accurate.

### Display label alignment and priority flags

The dynamic program solves a one-to-one maximum-overlap assignment of current clusters to the legacy labels, with the stated lexicographically smallest assignment on tied optima. It does not assign each cluster independently or permit two groups to claim the same display ID. An independent synthetic case in which a greedy assignment loses returned the global optimum: group labels `[2,2,2,1,1]`, with three retained reference matches rather than the greedy two.

The complete `atlas_reference.json` was compared with the actual original HTML retrieved through `git show c687af41a421cd91de8c62032ebd0387fab97a9a:studies/pactrih-ethical-topology/interactive/atlas.html`. All **100 identities, k8/k10/k12 labels, priority flags and historical PCA coordinates** match exactly. It is not merely a comparison with the editable reference file's own asserted hash.

Current subject data are constructed in CSV order. All seven scores, Type, unit and identity come from the CSV. Legacy priority flags are attached by exact identity; new subjects default to zero. The supplied data have no unexplained identity-to-label shift.

## Validation and preservation

The validator's important protections are independent and complementary:

- CSV parsing checks exact header order, nonempty complete rows, distinct exact identities, integer scores in 0–10, admitted unit types/counts and finite exact Decimal-derived coordinates.
- Pair validation checks every subject's order, identity, seven scores, description and unit against the embedded data. It rejects boolean masquerading as integer fields, nonfinite PCA coordinates and invalid cluster/priority domains.
- The original 100-row prefix is pinned byte-for-byte. Reconstructing its BOM/CRLF source form must also reproduce the independent original source hash. A changed existing score is therefore rejected even if the expanded CSV and HTML agree with each other.
- Complete deterministic rebuilding checks fitted coordinates, memberships, label alignment, priority flags, template and projection metadata. Pairwise parity alone would not detect a valid-looking altered PCA coordinate; the full rebuild does.
- Current-release pins are independent of the editable release manifest. The manifest also checks artifact paths remain inside the study root.
- Node's `--check` parses the generated script without treating parsing as an interaction test.

`PINS` and the final release manifest were intentionally incomplete during this review. That known integration state is not classified as a code defect. Integration must run the complete validator and full test suite after populating the reviewed artifacts and pins.

`ResourceCheck` and its inline-pattern checks are useful guards against ordinary external dependencies. They are not a browser network monitor or a general proof against arbitrarily obfuscated script behavior. The exact reviewed template and release fingerprints carry the stronger integrity guarantee for this static release. No browser request or visual-interaction result is inferred from those checks.

## Tests actually executed

**Eight projection/generator tests passed**, including all 100 baseline coordinates, all three baseline memberships, covariance/eigenvector identities, translation and zero variance, exact Ward cost and input-order tie behavior, label-assignment tie behavior, current byte reproducibility, and the newly added script-tag/template-token round trips.

**Eleven validator tests passed**, covering schema/integer ranges, duplicate/extra subjects, formulas and counts, identity/order/unit/missing embedded entries, stale score and Unicode descriptions, invalid projection/cluster/priority domains, imported-prefix preservation and source-byte reconstruction, external/inline dependencies, encoding corruption, missing Node and invalid JavaScript.

Two integration-dependent tests were deliberately deferred while pins/manifest were pending:

- `test_baseline_pins_parity_and_manifest`
- `test_valid_but_changed_pca_is_rejected_even_if_manifest_is_repinned`

Their logic was read. The latter is a meaningful adversarial test because it updates the editable manifest with the altered HTML fingerprint and still expects the independent rebuild to reject the change.

The review also executed the independent NumPy/SciPy checks and in-memory input probes described above. It did not modify the canonical CSV, template, generator, tests or manifests, and did not install a browser.

## Nonblocking maintenance improvements

These are useful future guards, not blockers for the checked release:

1. Add the non-greedy maximum-overlap example to the permanent alignment tests. The current tie test with an empty reference establishes tie ordering but does not by itself protect the optimization objective against a future greedy rewrite.
2. Consider explicit reference-schema validation before `generate()`: exactly 100 unique legacy subjects, expected tuple lengths, valid cluster/priority types and IDs, and identity agreement with the preserved prefix. The current release is independently verified and pinned; explicit schema checks would make future extraction mistakes fail earlier and more clearly.

No further numerical or identity-alignment defect was found within the reviewed scope.

## Review snapshot and remaining acceptance boundary

The scored CSV inspected here has 117 rows and SHA-256 `0f4d1d401fd4fe57af83813506451a295020206cca7506883b953a38ed22d34a`.

| Reviewed surface after fixes | SHA-256 |
|---|---|
| `scripts/build_atlas.py` | `237a1188a978f8c50fa0ea21491b6faf049fc14c1d4ab23c0784061dfc2a806e` |
| `scripts/validate_scores.py` | `018b5c0536aad7698f7923cd53e19d46e2f75d54f4e2de45ee1a4fdc951b2968` |
| `scripts/tests/test_build_atlas.py` | `b4b3f4a13fd900cbb255253f00a0eb143755c9bbfb414b8984141e405432903b` |
| `scripts/tests/test_validate_scores.py` | `f6ffd25b96751ad5487d925899828d2461df15cea7b8bf4c50a9bd47a8f67ffa` |
| `scripts/atlas_template.html` | `e7ac482e54bebd7a9252d36b3b79b0818a41ec5cabf33c4fb9d5ba76906d8b54` |
| `data/atlas_reference.json` | `f408ee7eb38a4b4660963b4bf762a46f3c6ea5b08c2318cd454aab85a3b5e7f7` |

Later pin/manifest integration will intentionally change the validator's snapshot. That administrative change still needs its final full test run and artifact readback. Browser rendering and real browser interaction testing were unavailable; this review makes no claim that they passed. A future DOM-only test, if separately performed, should remain labeled as such rather than replacing the missing browser observation.

## Integration note

The independently tested non-greedy assignment example was added as a permanent
regression test after this review. Final release checks are recorded separately
in [VALIDATION_REPORT.md](VALIDATION_REPORT.md); the hashes above identify the
review snapshot, not the later administrative pin/manifest update.
