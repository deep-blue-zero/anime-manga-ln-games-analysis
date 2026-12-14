# PACTRIH Study Changelog

## Unreleased

- Add the eligibility, assessment, currentness and calibration method, with append-only maintenance records and a pilot run. No published score, row, projection or cluster changes.
- Record the real-browser check of atlas v4, which had been open since the v13/v4 release.

## 2026-12-10 — CSV v13 / Interactive Atlas v4 character additions

- Append 17 evidence-bounded character profiles from the owner's two candidate batches; defer all three Psycho-Pass candidates. Preserve the complete 100-row v12 prefix, including names, scores, descriptions and order.
- Add a public scoring protocol and per-axis assessment dossiers with temporal boundaries, counterevidence, confidence and cross-review dispositions. Retain original import provenance unchanged.
- Establish a deterministic standard-library PCA/Ward generator, verified against all original supplied coordinates and cluster memberships. Recompute the full expanded projection and document cluster-ID continuity and exact tie handling.
- Generate the standalone v4 atlas from a maintained template; retain existing views and interactions and wrap long scoped names in the radar legend. Add successor pins, release/projection metadata and regression/mutation tests.

## 2026-10-24 — CSV v12 / Interactive Atlas v3 import

- Import the canonical 100-subject matrix (reversible UTF-8 BOM/CRLF to UTF-8/LF encoding conversion only) and standalone atlas (byte-for-byte) under stable `data/pactrih_scores.csv` and `interactive/atlas.html` paths.
- Verify all seven axes, descriptions, identities/order, derived ethics-map coordinates and analysis units (85 Character, 7 Faction, 8 Historical Agent). Preserve supplied PCA, Ward k=8/10/12 IDs, labels and interaction code.
- Add source/embedding hashes, a scoped import receipt, a read-only stale/frozen-atlas guard and mutation tests; document the missing exact PCA/Ward producer and required reviewed successor procedure.
- Verify the existing current-eligible entrypoint and declare study routing for housekeeping; retain provisional analytical status. PACTRIH-SR remains independently versioned and outside the import.

## Initial scaffold (merged 2026-09-03, PR #5)

- Establish the `studies/pactrih-ethical-topology/` project topology.
- Reserve methodology, data, interactive, scripts, and audits subtrees.
- Do not yet materialize CSV datasets or HTML interactive artifacts.
