# Data

[pactrih_scores.csv](pactrih_scores.csv) is the canonical numerical source. The [release manifest](../audits/release_manifest.json) gives its version and counts. The complete original v12 header and 100 records remain a verbatim prefix; explicitly scoped character profiles are appended.

The exact schema is `Character,P,A,C,T,R,I,H,Type,Humane Regard,Moral Structure,Unit`. `Type` is the supplied ethical description; `Unit` distinguishes the analysis unit. Every axis is an integer in 0..10; Humane Regard=(P+A)/2 and Moral Structure=(C+T)/2. Preserve identity, order, descriptions, punctuation, Unicode, and unit labels.

The imported v12 source used a UTF-8 BOM and CRLF. Its unchanged Git prefix removes the BOM and converts CRLF to LF; restoring those encoding bytes reproduces the supplied source SHA-256. Historical sizes and hashes remain in the [source manifest](../audits/source_manifest.json); the successor is recorded in the [release manifest](../audits/release_manifest.json). Validate with `python studies/pactrih-ethical-topology/scripts/validate_scores.py` from the repository root. A numerical change or addition requires the [reviewed update procedure](../scripts/README.md); editing only the CSV leaves the atlas stale.

[atlas_reference.json](atlas_reference.json) retains the v3 IDs, priority flags and PCA coordinates used for continuity and regression checks. It contains no authoritative character scores. Its source HTML hash and Git basis are recorded, and it is independently pinned by the validator.
