---
series: redo-of-healer
artifact_id: RH3_ORIGINS
artifact_type: provenance_inventory
version: "1.0"
authority_generation: V3
scope: "Custody, archive inventory and version concordance for V1 and V2"
source_boundary: "Japanese light novels V01–V10, V10 promotional sample excluded"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Redo of Healer · Legacy publication inventory for Japanese light novels 01–10

**Scope.** This inventory identifies the surviving historical analyses and the versions needed for later comparison. The original comparison covers 24 series files at Git commit `b865496c145ba2cf513299324df78ea26c6e7736` and 63 file members in five supplied archives. Those 87 occurrences represent **52 distinct byte sequences**. The supplement after Appendix C accounts separately for seven more checkpoints, including the recovered earlier study 02 and a conflicting document 10 checksum. Together the 12 archives and 24 Git files yield 213 occurrences of 81 distinct file versions. No novel was opened or read during this inventory. Its checks establish document identity and coverage only. No literary conclusion, source admission, character grade or forecast follows from them.

The **Git record at the audit base** governs the migrated analysis. The **historical release** supplies the packaged text for comparison. The release ZIP preserves the exact frozen V2 set dated 2026-08-13. Only 11 of the release’s 20 files have exact byte matches in the current series tree. Four numbered V2 texts are absent as standalone Git documents, two have wording or locator changes, and one includes a Git header. For any later comparison, identify the version by the archive or Git location and digest. The release files cannot be substituted silently for the Git versions.

**Credit and scope of rights.** The original repository analysis is credited to `deep-blue-zero`, maintainer of [anime-manga-ln-games-analysis](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis). The selected-branch conversation export separately records user and ChatGPT contributions. A separate reconciliation reviewer compared the archived bytes and Git history for this inventory. The repository’s `LICENSE.md` and `THIRD_PARTY_NOTICES.md` limit CC BY-NC 4.0 to eligible original repository content. They confer no license on referenced archive contents, source novels, illustrations or third-party quotations. The archives and transcript remain external. No source text or analytical passage is reproduced here.

## 1. Recovery map for the original five archives

The custody record supplied with these files reported one visible Drive revision per archive, with the following original names, sizes and modification times. The review independently measured each supplied file and computed its SHA-256. A modification timestamp records storage activity. The release date comes from the frozen manifest. Every ZIP passed member CRC checks, had unique member paths and contained only Markdown and plain-text files apart from directories.

| Key | Archive as retained | Modified in UTC | Bytes | Files | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| V | `Redo_of_Healer_V1_Definitive_Multi_Document_Synthesis_Volumes_1-10.zip` | 2026-08-13T18:42:23.887Z | 128,945 | 16 | `1d22de587fe5cc6f85d6f25a4bf86dd8a4f6873bb2f633bee7eee49bd5fd51e1` |
| F | `Redo_of_Healer_Frameworks_Bundle.zip` | 2026-08-13T18:42:07.078Z | 33,481 | 3 | `fe51dfafd8824178a7683dba1c72288c7903f0ee4847564591525a96d70aa9f1` |
| P | `Redo_of_Healer_V2_Provenance_Evidence_Bundle.zip` | 2026-08-13T18:42:16.085Z | 266,545 | 4 | `2059d91d8957c547a57ba37edbbbf06d5b95ebcef9a9b48f048ecc342c71cb2b` |
| C | `Redo_of_Healer_V2_Checkpoint_After_Phase6_Audit.zip` | 2026-08-14T00:55:42.911Z | 281,535 | 20 | `09f57fe675605a0fa817c6bbe5fa093cebdd7fd487fd0901f843b5d6a8d18348` |
| R | `Redo_of_Healer_V2_Definitive_Multi_Document_Synthesis_Volumes_1-10.zip` | 2026-08-14T01:09:16.822Z | 248,463 | 20 | `d7062bdf0dbc0e12a9efcce3f9e2215780d205a4bbaf1a695313e5cb981cde39` |

Each archive key below denotes the exact internal directory shown here. Append the stated member path without adding a leading slash.

| Key | Internal directory | Evidence available |
| --- | --- | --- |
| V | `Redo_of_Healer_Full_Series_Synthesis_Vol1-10/` | V1 historical synthesis, 11 numbered texts and five supporting files. |
| F | ZIP root | Two original frameworks and the V2 expansion protocol. |
| P | ZIP root | Selected conversation export, V1 manifest, Phase 1 audit and the first Phase 2 ledger. |
| C | `Redo_of_Healer_V2_Phase6_Checkpoint/` | Audited checkpoint with two subdirectories and a root checksum file. |
| R | `Redo_of_Healer_V2_Definitive_Multi_Document_Synthesis_Volumes_1-10/` | Frozen Phase 7 release with 11 numbered texts and nine supporting files. |

The external V2 ZIP digest agrees with the Git sidecar and final progress record. The C, V, P and F container checksums are measurements of the supplied copies. No separate pre-existing outer checksum for those four was identified in this material. Internal receipts establish the cross-checks below.

- **V1.** All 11 rows in `V/CORPUS_MANIFEST.md` match member size, word count and SHA-256. P contains the same manifest under a different name. Both reference documents match the two framework digests in the V1 source list. The delivery manifest identifies every other file.
- **Phase 6.** All 19 paths in `C/CHECKSUMS.txt` match. The separate 11-entry list in `C/Provenance/Redo_of_Healer_V2_Phase6_SHA256SUMS.txt` binds the numbered files under `Canonical_Analysis/`. Its bytes match the standalone Git copy.
- **Phase 7.** All 19 entries of `R/ARTIFACT_SHA256SUMS.txt` match the other 19 files. All 17 rows in `R/CORPUS_MANIFEST.md` match measured sizes, counts and hashes. The delivery manifest identifies all 19 other files. The 11 rows in the revision notes reconcile to both releases and the reported increase. The release intentionally leaves out working ledgers, transcript, V1 and source novels.

## 2. What survives from each phase

The workflow in `R/V2_SYNTHESIS_EXPANSION_PROTOCOL.md` §XI identifies the intended sequence. The following table separates the surviving outputs from what the protocol planned. A late copy documents the text at that checkpoint. It cannot establish every intermediate edit or prove the original order of writing.

| Stage | Surviving record | Limit or discrepancy |
| --- | --- | --- |
| Earlier discussions | P holds one dated conversation export. V contains the 11-document baseline. F holds the two reference frameworks also embedded in V and R. | No separately packaged archive of individual prior readings or attachments appears in these five ZIPs. |
| 1 · V1 audit | P holds the 8,553-word audit. Its §§VI and VIII organize document review and a ten-volume re-entry queue. | The V1 manifest in P matches V. The audit itself has no standalone Git copy in this series. |
| 2 · Targeted re-entry | The two ledgers, cumulative claim table and completion handoff in C match all four Git copies. P duplicates the first ledger. | This was targeted re-entry. The 70 claim rows in §§II–VIII, 12 numbered items in §IX and 11 routing rows in §X are different kinds of record. |
| 3 · Specialists | Documents 02–08 survive in C and R. A Git status notice preserves an earlier digest for 02. | The supplement recovers Phase 3 in K1–K4. The progress files in C and Git describe later stages. |
| 4 · Reconciliation | Documents 01, 10 and 09 survive identically in C, R and Git. | K5 records the rebuild of 01. K6 adds 09 and 10. The conflicting 10 sidecar is detailed in the supplement. |
| 5 · Guide | The guide survives in C, in R and with additional Git routing metadata. | K7 supplies the earlier Phase 5 guide. The guide in C still anticipates the audit. |
| 6 · Audit | The audit in C matches the renamed audit in R. The checkpoint and both checksum lists survive. | The audit reports 201 XHTML references and 74 distinct volume/file targets. The present check verifies the report’s identity only. |
| 7 · Release | R, its external sidecar, manifests, revision notes and the Git final progress record agree on the frozen package. | The Git series tree alone cannot reconstruct the full package. The release is a historical comparator. |

The conversation header dates its export to 2026-08-10T03:07:32.550Z. Its 63 role headings comprise 25 user and 38 assistant entries across 49 unique turn numbers. The numbering runs from 1 to 50, omits 28 and repeats 12 numbers. The header records a selected branch, unembedded attachments and an unconfirmed first message. The numbering alone cannot establish that messages were duplicated or lost. For a later reference, identify the member digest, role, turn number, occurrence and line range. The export’s raw count includes metadata and conversation. It is excluded from both synthesis totals.

## 3. Numbered texts and revision history

Words are counted by splitting the entire decoded UTF-8 document on Unicode whitespace, including Markdown headings and tables. Bytes and SHA-256 always refer to the unmodified file. Each filename below occurs under V, R and `C/Canonical_Analysis/`. The last column identifies the standalone Git state at the audit base. Appendix A gives the corresponding content digests.

| Common filename | V1 words | Phase 6 words | V2 words | V2 minus V1 | Git |
| --- | --- | --- | --- | --- | --- |
| `00_README.md` | 2,119 | 2,748 | 2,797 | +678 | Frozen body with seven extra Git lines |
| `01_SERIES_ARCHITECTURE_AND_VOLUME_PROGRESSION.md` | 4,645 | 7,003 | 7,003 | +2,358 | Exact |
| `02_KEYARU_KEYARGA_CHARACTER_DEEP_DIVE.md` | 5,745 | 8,136 | 8,136 | +2,391 | Status notice only |
| `03_PERSONHOOD_HOUSEHOLD_AND_RELATIONSHIPS.md` | 4,716 | 9,671 | 9,671 | +4,955 | Absent |
| `04_BULLET_ANTAGONISTS_AND_DARK_MIRRORS.md` | 2,608 | 5,892 | 5,892 | +3,284 | Different, seven changed lines |
| `05_POLITICS_INSTITUTIONS_AND_STATECRAFT.md` | 2,909 | 6,778 | 6,778 | +3,869 | Different, four changed lines |
| `06_HEALING_POWER_METAPHYSICS_AND_WORLD_SYSTEM.md` | 2,779 | 8,051 | 8,051 | +5,272 | Exact |
| `07_ETHICS_REVENGE_AUTONOMY_AND_LOVE.md` | 2,712 | 8,392 | 8,392 | +5,680 | Absent |
| `08_NARRATION_LANGUAGE_GENRE_AND_MOTIFS.md` | 2,255 | 4,935 | 4,935 | +2,680 | Absent |
| `09_COMPARATIVE_REFERENCE_AND_OPEN_QUESTIONS.md` | 3,630 | 5,244 | 5,244 | +1,614 | Exact |
| `10_VOLUME_BY_VOLUME_EVIDENCE_LEDGER.md` | 3,512 | 7,331 | 7,331 | +3,819 | Exact |
| **00–10** | **37,630** | **74,181** | **74,230** | **+36,600** | Four exact, one with header, two different, four absent as texts |

V1 totals 256,692 bytes, C totals 517,828 and R totals 518,251 across the 11 numbered files. V2’s increase is 97.3% relative to the V1 baseline. Documents 01–10 alone total 71,433 words in both C and R. The reported counts of 71,433 and 74,230 therefore differ by the 2,797-word release guide.

**Two checkpoint counts need care.** The checkpoint’s `Canonical_Analysis/PHASE3_PROGRESS.md` records 74,201 under its own `wc -w` convention. Its rows sum to that figure and its digests match. The common count used here gives 74,181 on those same bytes. The checkpoint guide retains the earlier K6 progress total of 71,316 for 01–10. That reported figure is 117 below the common count for those members in C. The supplement separates the count difference from the text changes. The frozen guide updates that subtotal. The 49-word difference between C and R is confined to guide lines 8, 10, 12 and 354. All ten remaining numbered members match byte for byte.

**Release guide and historical guide.** The Git V2 guide has a seven-line, 99-byte header added after activation. Removing that prefix for comparison yields the frozen R guide exactly. Git’s `90 Legacy and Superseded/V1_00_README.md` has 11,383 bytes and 1,536 words. The packaged V1 guide has 15,440 bytes and 2,119 words. Their bodies differ. Only the packaged guide satisfies the V1 manifest.

**Document 02.** The Git status file identifies an earlier 8,134-word object by SHA-256 `6de7dc27b9ccd40f3ffac3b21214e1ed94103b557bf94a78d293460a0324aac9`. All seven additional checkpoints hold the exact 8,134-word study identified by that digest. C and R hold the same later 8,136-word text. The sole changed line is 556. The supplement identifies the two versions and the change in evidentiary force.

**Documents 04 and 05.** The Phase 6 audit’s §10 change log is consistent with the observed edits. In 04, wording changes occur at lines 337, 384 and 458. In 05, lines 335, 736 and 1145 change wording or terminology. The other five changed lines revise locator ranges. The line references below are one-based in both corresponding Markdown files. These are recorded claims about locations. Their validity against the novels remains untested here.

| Document and line | Volume and XHTML | Standalone Git range | C and R range |
| --- | --- | --- | --- |
| 04 · 428 | V08 · p-024.xhtml | ¶162–175 | ¶165–172 |
| 04 · 661 | V06 · p-014.xhtml | ¶169–179 | ¶161–176 |
| 04 · 695 | V05 · p-020.xhtml | ¶134–149 | ¶129–144 |
| 04 · 739 | V10 · p-003.xhtml | ¶45–53 | ¶41–50 |
| 05 · 1051 | V10 · p-013.xhtml | ¶51–62 | ¶55–59 |

**Historical source fingerprint.** The 10 volume-specific hashes agree across `V/SOURCE_CHECKSUMS.txt`, the first Phase 2 ledger at lines 50–59 and `R/SOURCE_CHECKSUMS.txt`. The Git V2 list matches R exactly. The V1 list also identifies the two reference frameworks and orders the volume names differently. The frozen manifest places the V10 boundary at `OEBPS/Text/p-001.xhtml` through `p-023.xhtml`, excluding the appended sample from `p-024.xhtml`. The V1 packaged guide describes the V10 witness as a Kindle-derived conversion. The V2 guide distinguishes narrative, afterword and other paratext, and defines locators by normalized nonempty paragraphs. Agreement among lists does not verify the underlying EPUBs or confirm that every locator used the same normalization.

## 4. Migration and character evidence

The registered route at the audit base is `series/redo-of-healer/V2 Analysis/05 Final Synthesis and Release/00_README.md`. The `series/registry.json` row marks it `PRESENT_VERIFIED` and the migrated project `GIT_PRIMARY`. The V2 release guide and `90 Legacy and Superseded/00_LEGACY_AND_SUPERSESSION_NOTICE.md` distinguish V1 as historical. The registered media list includes anime, but the two release manifests concern the Japanese novels.

1. Commit `9957068cc942bdfbfb4f3fbd39c0c6aca13ed2ea` imported the 24 files. All 24 match authority epoch 1 commit `01561d0c9398917c1329501b798733041ab17e98`.
2. Commit `e9cdbd8f068f903cd7679a6003c9760f80f81e29` added the V2 guide header. All 24 files there match the audit base. The other 23 still match their import bytes.
3. The archived `governance/archive/migration/AUTHORITY_EPOCH_1.json` binds `AUTHORITY_SCOPE.json`, which binds the three full crosswalk ledgers. Their exact row counts and SHA-256 digests match the recorded scope, and their contents agree with the activation commit. The epoch acceptance record dates owner acceptance to 2026-10-15.

The 24 records in `crosswalk/drive-to-git.jsonl` at lines 2010–2033 correspond to lines 2019–2042 in both `crosswalk/path-plan.jsonl` and `crosswalk/materialization-results.jsonl`. All 24 joins agree on representation, source identity and revision, source and destination paths, byte counts and hashes. The transformation is `COPY_EXACT_V1` throughout. The materialization records report `MATERIALIZED_AND_HASH_VERIFIED` in run `g5-final-aggregate-20260901T190000Z`. This verifies the migration of the standalone files. It does not imply those files were all the final ZIP versions.

**Character material.** Both packaged editions have the protagonist study (02), relationship study (03), antagonist study (04), reference tables (09) and chronological ledger (10). For inventory purposes the first three claim-table sections, II–IV, contain 9, 12 and 7 rows respectively. These are revision prompts and historical analytical evidence. No distinct set of individually routed character reconstructions or capability grades was located in the series or the five packages.

The earlier `governance/reports/CHARACTER_REGISTRY_COMPREHENSIVE_AUDIT_2026-09-04.md` records at lines 56 and 92 that Git carried a status notice for 02. The supplement locates the corresponding study in K1–K7. A check of `characters/` at the audit base found no matching title, slug or protagonist entry. The separate `studies/pactrih-ethical-topology/maintenance/baseline_profiles.jsonl` line 35 records the imported v12 protagonist row as `UNBOUND`, with no analysis subject or attached evidence. The study row supplies no reconstruction evidence. No assessment was attempted.

**Use in subsequent review.** Preserve the historical and current references separately. A later claim comparison can pair a frozen document, exact section or line and revision record with an independently established Japanese locator. Record disagreements between versions before adjudication. No file in this inventory opens a sequential reading or resolves an evidentiary disagreement.

## Appendix A. Content fingerprints for the original five archives and Git

Each row identifies one distinct file by exact bytes. A repeated identifier means byte equality. The ZIP keys in §1 expand to their full internal paths, so `C/Canonical_Analysis/` denotes the named checkpoint directory followed by that subdirectory. A G number denotes the Git file mapped in Appendix B. Word counts for checksums, manifests, status notices and the transcript are mechanical counts of the entire file. They form no part of the release word totals.

### Frozen V2 and exact matches

| ID | Occurrences | Bytes | Words | SHA-256 |
| --- | --- | --- | --- | --- |
| B01 | `R/00_README.md` | 20,348 | 2,797 | `746336e8d59c4d6f10974a2577c7c93e2e99b574b712fad8755dbc6c2c0ee074` |
| B02 | `R/01_SERIES_ARCHITECTURE_AND_VOLUME_PROGRESSION.md`<br>`C/Canonical_Analysis/01_SERIES_ARCHITECTURE_AND_VOLUME_PROGRESSION.md`<br>`G2013` | 49,682 | 7,003 | `34ed358eba75f90de84c47bd7a523309b1ec0e13c49b539eb26199957b30f90d` |
| B03 | `R/02_KEYARU_KEYARGA_CHARACTER_DEEP_DIVE.md`<br>`C/Canonical_Analysis/02_KEYARU_KEYARGA_CHARACTER_DEEP_DIVE.md` | 54,256 | 8,136 | `b2ac78d6d2284e545e153787e48e936b7f69dcd76e5480ca911fbe087cefed84` |
| B04 | `R/03_PERSONHOOD_HOUSEHOLD_AND_RELATIONSHIPS.md`<br>`C/Canonical_Analysis/03_PERSONHOOD_HOUSEHOLD_AND_RELATIONSHIPS.md` | 65,641 | 9,671 | `14680ea46351c27c767c475c3944044ee31a0c839b6c09335a5fd4af9082d572` |
| B05 | `R/04_BULLET_ANTAGONISTS_AND_DARK_MIRRORS.md`<br>`C/Canonical_Analysis/04_BULLET_ANTAGONISTS_AND_DARK_MIRRORS.md` | 41,792 | 5,892 | `66758a41971b36ff85a625af619a4caec67278c18053430cff98cac872e5b515` |
| B06 | `R/05_POLITICS_INSTITUTIONS_AND_STATECRAFT.md`<br>`C/Canonical_Analysis/05_POLITICS_INSTITUTIONS_AND_STATECRAFT.md` | 48,692 | 6,778 | `de246e2d086dabc473a3b7c00c4f7e68336d812cec5255c8a85044920c9bd7af` |
| B07 | `R/06_HEALING_POWER_METAPHYSICS_AND_WORLD_SYSTEM.md`<br>`C/Canonical_Analysis/06_HEALING_POWER_METAPHYSICS_AND_WORLD_SYSTEM.md`<br>`G2017` | 56,642 | 8,051 | `bbd1458268e233fcd5ce0a7dee86619c0e49ef8d1d398450fe551f25dfc699cf` |
| B08 | `R/07_ETHICS_REVENGE_AUTONOMY_AND_LOVE.md`<br>`C/Canonical_Analysis/07_ETHICS_REVENGE_AUTONOMY_AND_LOVE.md` | 57,782 | 8,392 | `c263ce9d68b74d202a8224d18935e8b47c8e077879a3ebcd42d0d1923ad783ee` |
| B09 | `R/08_NARRATION_LANGUAGE_GENRE_AND_MOTIFS.md`<br>`C/Canonical_Analysis/08_NARRATION_LANGUAGE_GENRE_AND_MOTIFS.md` | 34,694 | 4,935 | `4120423b4dface5b7aae4b9bca05bb33ceff4b00d8687001156b795f59ab6d3c` |
| B10 | `R/09_COMPARATIVE_REFERENCE_AND_OPEN_QUESTIONS.md`<br>`C/Canonical_Analysis/09_COMPARATIVE_REFERENCE_AND_OPEN_QUESTIONS.md`<br>`G2018` | 36,395 | 5,244 | `c92cfe90cd0b13d7eab84086755d73e1320528e59c75ca328562f6ad089fd15c` |
| B11 | `R/10_VOLUME_BY_VOLUME_EVIDENCE_LEDGER.md`<br>`C/Canonical_Analysis/10_VOLUME_BY_VOLUME_EVIDENCE_LEDGER.md`<br>`G2020` | 52,327 | 7,331 | `9bf72ffb0eeafba9e0a52aaf167f97d1dd2ba42fe5dcb804bd0995561aa82e9e` |
| B12 | `R/ARTIFACT_SHA256SUMS.txt`<br>`G2028` | 2,077 | 60 | `3d952caf09549262b9caef302d05ce084962dd9d5b2ba336475acc885e614cfd` |
| B13 | `R/CORPUS_MANIFEST.md`<br>`G2029` | 4,274 | 433 | `23e1de342e03c90bfd45d1095c17c91ffa9f3901bf2f0562ba2fb4006ae83fd1` |
| B14 | `R/DELIVERY_MANIFEST.md`<br>`G2030` | 1,481 | 129 | `a47b82e71d03ab8e37baefa9f62cf35372ab35a934c729eacc6add7558eda184` |
| B15 | `R/PHASE6_CORPUS_WIDE_AUDIT.md`<br>`C/Provenance/Redo_of_Healer_V2_Phase6_Corpus_Wide_Audit.md` | 18,732 | 2,362 | `460aa8e7806bb89579a3dba3e113b6d180154e768e7ac035abf9dbc77e4a3903` |
| B16 | `R/REFERENCE_ANALYTICAL_METHOD.md`<br>`V/REFERENCE_ANALYTICAL_METHOD.md`<br>`F/Redo_of_Healer_Full_Series_Analytical_Method_v1.md`<br>`G2010` | 23,897 | 3,487 | `957a63378cb8b462b76a1794fc3982d13cad292ad182bc41d5d60eea3391c3c1` |
| B17 | `R/REFERENCE_ARCHITECTURE.md`<br>`V/REFERENCE_ARCHITECTURE.md`<br>`F/Redo_of_Healer_Multi_Document_Synthesis_Architecture_v1.md`<br>`G2011` | 22,366 | 3,236 | `e0e81909b5bfea843b67ff211b4e07d53bd8ac48d04181cd83a1e3b12cc0b94e` |
| B18 | `R/SOURCE_CHECKSUMS.txt`<br>`G2031` | 1,548 | 74 | `cfdb61697cd77538ee383ed2f0bc7f984158923b3474d53eac29d722389b7a3b` |
| B19 | `R/V1_TO_V2_REVISION_NOTES.md`<br>`G2027` | 10,778 | 1,392 | `de4c4011f5e61a8080353ac7e09558d543c7dd4cdba5eb94d3141c6703526212` |
| B20 | `R/V2_SYNTHESIS_EXPANSION_PROTOCOL.md`<br>`C/Provenance/Redo_of_Healer_V2_Synthesis_Expansion_Protocol.md`<br>`F/Redo_of_Healer_V2_Synthesis_Expansion_Protocol.md` | 38,609 | 5,297 | `cce744fd4d459511dc118679352e77dd00a4eb9791ed17c0ea68fa8b9db83792` |

### Additional V1 versions

| ID | Occurrences | Bytes | Words | SHA-256 |
| --- | --- | --- | --- | --- |
| B21 | `V/00_README.md` | 15,440 | 2,119 | `74e3a1def9a4444addb706f0a5ec706507671e6c9c4a23fdf14491129f708d94` |
| B22 | `V/01_SERIES_ARCHITECTURE_AND_VOLUME_PROGRESSION.md` | 31,576 | 4,645 | `28c796590419129675b64941fa87cf144509279a87f46ba70a0d3b6ed3a46760` |
| B23 | `V/02_KEYARU_KEYARGA_CHARACTER_DEEP_DIVE.md` | 38,322 | 5,745 | `81d5262d980662802e8ed8deb0f676c5d4fecf20a4696c6bbecfa2969c16834d` |
| B24 | `V/03_PERSONHOOD_HOUSEHOLD_AND_RELATIONSHIPS.md` | 31,148 | 4,716 | `e186edea39bc7b919f4a584611960d09e5f64ddda7ca0b4fc6877b44527d2934` |
| B25 | `V/04_BULLET_ANTAGONISTS_AND_DARK_MIRRORS.md` | 17,764 | 2,608 | `b57cb0ed362ef3b0d25aab8b146eecce6f281cdec4224121c3855807c71f16f0` |
| B26 | `V/05_POLITICS_INSTITUTIONS_AND_STATECRAFT.md` | 20,614 | 2,909 | `5266fbc7f7f956237dc3b671b5c5fb4e877e741733071e35548246eaa3268de1` |
| B27 | `V/06_HEALING_POWER_METAPHYSICS_AND_WORLD_SYSTEM.md` | 18,982 | 2,779 | `3a4d88d4cdb397f8b4c375ba1169c028ea90f683cb54ba34ccfd93121a1957c1` |
| B28 | `V/07_ETHICS_REVENGE_AUTONOMY_AND_LOVE.md` | 18,491 | 2,712 | `27efb6c6a8388f2ebb196f632c821c079d47951700909bcb6b4e3bb61b9b78f5` |
| B29 | `V/08_NARRATION_LANGUAGE_GENRE_AND_MOTIFS.md` | 15,416 | 2,255 | `fe866d0b75dbe794ed0f76300381595e0f019ae465c876dab520065f1a9ab1db` |
| B30 | `V/09_COMPARATIVE_REFERENCE_AND_OPEN_QUESTIONS.md` | 24,630 | 3,630 | `04de210348495bdf9050028c04d6c6f13589820a95359ebdd953ecdd4d18845f` |
| B31 | `V/10_VOLUME_BY_VOLUME_EVIDENCE_LEDGER.md` | 24,309 | 3,512 | `0eae9c7fe2143c3c80d5c84989c61230749e38b852705d13c44f9317fbdc8523` |
| B32 | `V/CORPUS_MANIFEST.md`<br>`P/RedoOfHealer_CORPUS_MANIFEST.md` | 2,628 | 258 | `4804c27aa13fac6c7c8e7f0354f1ec45a94c4e00c29c9dc69ca09544ed8ea933` |
| B33 | `V/DELIVERY_MANIFEST.md` | 883 | 69 | `88d47f9a90159f82bd35c5d081f9324b56aa31027acce911cd37a221b02677f4` |
| B34 | `V/SOURCE_CHECKSUMS.txt` | 1,373 | 34 | `444c23c2711345dfb72307c4721d1a30d2c14208a92a628f999b62920a987293` |

### Additional Phase 6 versions

| ID | Occurrences | Bytes | Words | SHA-256 |
| --- | --- | --- | --- | --- |
| B35 | `C/CHECKSUMS.txt` | 2,414 | 38 | `77167a9a39c02045a8ccd4206dd3faa75ed0cb8003c7174bdc0547fd745872fb` |
| B36 | `C/Canonical_Analysis/00_README.md` | 19,925 | 2,748 | `0c1a4a888aa65f15cb08de9116b44649d9ad3d0f923e795ace53c874217a6cf1` |
| B37 | `C/Canonical_Analysis/PHASE3_PROGRESS.md` | 3,491 | 336 | `4b47e669d47f11d8beac9c96912d5865858efd1a920713f9c9460ceb0e48b088` |
| B38 | `C/Provenance/Redo_of_Healer_V2_Phase2_Completion_and_Phase3_Handoff.md`<br>`G2021` | 5,412 | 668 | `c2b5836f44b8003c35e56a2bacba20a489b5a8251692dabb8f99021593d093cd` |
| B39 | `C/Provenance/Redo_of_Healer_V2_Phase2_Cumulative_Claim_Status_Ledger.md`<br>`G2012` | 19,724 | 2,997 | `2aca39dade13fcf1ac8c1558caf5e7d2fbfe9fafeaf5ee2fab5fd2271d8bdfab` |
| B40 | `C/Provenance/Redo_of_Healer_V2_Phase2_Primary_Source_Reentry_Ledger_Tranche1.md`<br>`P/Redo_of_Healer_V2_Phase2_Primary_Source_Reentry_Ledger_Tranche1.md`<br>`G2022` | 65,094 | 8,982 | `d333890ddaf3a993efb1741ab46f6018dbe0911bd89232614728406f2be7f968` |
| B41 | `C/Provenance/Redo_of_Healer_V2_Phase2_Primary_Source_Reentry_Ledger_Tranche2.md`<br>`G2023` | 58,188 | 7,791 | `6836ff2a34abdf167e2b568635e5c201f203d24d81ea3019c70b4e40a4959d07` |
| B42 | `C/Provenance/Redo_of_Healer_V2_Phase6_SHA256SUMS.txt`<br>`G2024` | 1,175 | 22 | `dfa8e420590426a0693fe7678f286e222e7e26362f1cebc1ff9d61d8f7373619` |

### Additional provenance versions

| ID | Occurrences | Bytes | Words | SHA-256 |
| --- | --- | --- | --- | --- |
| B43 | `P/Manga and anime discussions - Redo of Healer Analysis - Full Transcript(2).md` | 644,136 | 95,279 | `fcc282a38c0c55ad36dc23d05661779c31a553a0b93ed8b8a244c97a2ae5ac68` |
| B44 | `P/Redo_of_Healer_V2_Phase1_V1_Audit.md` | 61,254 | 8,553 | `7ee75bb82a6180766b06ba542600f2cd7c598eac52f9f12afb50f82bc72822b5` |

### Additional standalone Git versions

| ID | Occurrences | Bytes | Words | SHA-256 |
| --- | --- | --- | --- | --- |
| B45 | `G2014` | 922 | 101 | `5e8a3e02ff5d97fd75ec9d5485e7e14e4a84059759c6f4d0ac2d2d3e8eaa16bd` |
| B46 | `G2015` | 41,790 | 5,892 | `dcecfcb1fe7960df9d3ce22ca9585ced18ac83f2c7b5f3d50fd695417db084b7` |
| B47 | `G2016` | 48,654 | 6,774 | `26d301237f202bc9d1a27ab59a2c9b8baa5163827acd07e10d07a0ccade3f2c0` |
| B48 | `G2019` | 2,967 | 255 | `34bb22ced40c3688f07b811e3149ebc65eb02a80a05aa3d9d7278f9a8a3bd352` |
| B49 | `G2025` | 20,447 | 2,807 | `9cfe31ec24508115029b1333a1c2cb4cd2f39d14cc079237a4064d70fa3edefa` |
| B50 | `G2026` | 137 | 2 | `921c911a21274e604cfcd1283f27cd1f3052ac4922d88b39999a94f30613bbf4` |
| B51 | `G2032` | 949 | 120 | `6b9500b109da2588d385259de8423345524afca24b17fb81fd4a7786699e2e7c` |
| B52 | `G2033` | 11,383 | 1,536 | `c30bcdb75ff627c2a6b874ef05df728ba9a6d0ff8d26f6de76d10f05690ccf02` |

## Appendix B. Standalone file revisions

Each G number is the one-based row in `crosswalk/drive-to-git.jsonl`. Add nine for the paired planning and result rows. The revision number comes from the original standalone record and has no bearing on the ZIP revision. Prepend `series/redo-of-healer/V2 Analysis/` to the listed Git path, or `Redo of Healer/V2 Analysis/` for the historical source path. The content IDs in both columns resolve to the complete digests in Appendix A.

| Git row | Source revision | Relative path | Import and activation | Audit base |
| --- | --- | --- | --- | --- |
| G2010 | 5 | `00 Frameworks/ANALYTICAL_METHOD_V1.md` | B16 | B16 |
| G2011 | 5 | `00 Frameworks/SYNTHESIS_ARCHITECTURE_V1.md` | B17 | B17 |
| G2012 | 5 | `02 Cumulative Tracking/Redo_of_Healer_V2_Phase2_Cumulative_Claim_Status_Ledger.md` | B39 | B39 |
| G2013 | 7 | `03 Specialist Synthesis/01_SERIES_ARCHITECTURE_AND_VOLUME_PROGRESSION.md` | B02 | B02 |
| G2014 | 5 | `03 Specialist Synthesis/02_KEYARU_KEYARGA_CHARACTER_DEEP_DIVE_DRIVE_STATUS.md` | B45 | B45 |
| G2015 | 5 | `03 Specialist Synthesis/04_BULLET_ANTAGONISTS_AND_DARK_MIRRORS.md` | B46 | B46 |
| G2016 | 5 | `03 Specialist Synthesis/05_POLITICS_INSTITUTIONS_AND_STATECRAFT.md` | B47 | B47 |
| G2017 | 7 | `03 Specialist Synthesis/06_HEALING_POWER_METAPHYSICS_AND_WORLD_SYSTEM.md` | B07 | B07 |
| G2018 | 7 | `03 Specialist Synthesis/09_COMPARATIVE_REFERENCE_AND_OPEN_QUESTIONS.md` | B10 | B10 |
| G2019 | 31 | `03 Specialist Synthesis/PHASE3_PROGRESS.md` | B48 | B48 |
| G2020 | 7 | `04 Evidence and Indexes/10_VOLUME_BY_VOLUME_EVIDENCE_LEDGER.md` | B11 | B11 |
| G2021 | 5 | `04 Evidence and Indexes/Redo_of_Healer_V2_Phase2_Completion_and_Phase3_Handoff.md` | B38 | B38 |
| G2022 | 5 | `04 Evidence and Indexes/Redo_of_Healer_V2_Phase2_Primary_Source_Reentry_Ledger_Tranche1.md` | B40 | B40 |
| G2023 | 5 | `04 Evidence and Indexes/Redo_of_Healer_V2_Phase2_Primary_Source_Reentry_Ledger_Tranche2.md` | B41 | B41 |
| G2024 | 6 | `04 Evidence and Indexes/Redo_of_Healer_V2_Phase6_SHA256SUMS.txt` | B42 | B42 |
| G2025 | 7 | `05 Final Synthesis and Release/00_README.md` | B01 | B49 |
| G2026 | 6 | `05 Final Synthesis and Release/Redo_of_Healer_V2_Definitive_Multi_Document_Synthesis_Volumes_1-10.zip.sha256` | B50 | B50 |
| G2027 | 5 | `05 Final Synthesis and Release/V1_TO_V2_REVISION_NOTES.md` | B19 | B19 |
| G2028 | 6 | `05 Final Synthesis and Release/V2_ARTIFACT_SHA256SUMS.txt` | B12 | B12 |
| G2029 | 5 | `05 Final Synthesis and Release/V2_CORPUS_MANIFEST.md` | B13 | B13 |
| G2030 | 5 | `05 Final Synthesis and Release/V2_DELIVERY_MANIFEST.md` | B14 | B14 |
| G2031 | 6 | `05 Final Synthesis and Release/V2_SOURCE_CHECKSUMS.txt` | B18 | B18 |
| G2032 | 5 | `90 Legacy and Superseded/00_LEGACY_AND_SUPERSESSION_NOTICE.md` | B51 | B51 |
| G2033 | 6 | `90 Legacy and Superseded/V1_00_README.md` | B52 | B52 |

The files labeled `PHASE3_PROGRESS.md` warrant separate citations. C records the Phase 6 audit, while G2019 records Phase 7 completion and the frozen ZIP hash. The Git marker for document 02, G2014, authenticates a historical status notice only. The supplement verifies that original study against the status notice and traces the intervening checkpoints.

## Appendix C. Historical Japanese source digests

These values are transcribed from the matching historical lists identified in §3. They provide comparison keys for a separately authorized source check. The listed file bytes were outside the inventory.

| Volume | SHA-256 recorded in V1, Phase 2 and V2 |
| --- | --- |
| V01 | `07a504a927a4355c2c5ccd50118cee8bb7a8b88c680190d1ae074ac7995f9199` |
| V02 | `1ede56845c10d83b264dc354fa50d3799e935842e38b68e5de8791ae46d68a7b` |
| V03 | `0a6088b699e9dad0bfa1083b1b3da95e4d91fc42c4e1eba2187f14e6d40d36b7` |
| V04 | `622ee687d210048bdcee8300c0ac0eff62e4623e6816865666f03936aa8d38d1` |
| V05 | `6a77044c4deb9bfcb7c9b82e19c9735f26d844455cdc6d580981dc147dd463d9` |
| V06 | `8a02424f617efab9288b530c30b21141358de6dfafe3a8d6b3441d8f27dc8856` |
| V07 | `e955902938682119296a4156b58c927d3fdc49d186e8b136a3fb440995ff0bc1` |
| V08 | `f16e4a0192309d4762e1213d7ff8dd67171a0f5f33a42a73acdf760cb85a2c17` |
| V09 | `ad927e61c1de36d9c200f6b06e66500a5210ba6dc87dea0f3d31eaa212ded81c` |
| V10 | `dfd97c3f79c2250e07130c006bac3770297fec1f3d7d82762fd2bdf989f9fa95` |

## Supplement. Seven working checkpoints before the Phase 6 audit

**Recovery result.** All seven archives preserve the same earlier document 02, including the exact digest in Git’s G2014 status notice. The first four packages record the growing specialist set. The final three preserve the chronology rebuild, the comparative and chronological documents, and the guide. These packages also locate the exact Git versions of 04 and 05 before the changes documented in the Phase 6 audit.

The seven checkpoints add **126 file occurrences** containing 38 distinct byte sequences. Nine match versions already recorded in Appendix A. The other 29 are additional versions. K1–K7 follow the documented production sequence and the numbered texts present in each package. Their order makes no assertion about upload time. The archive names come from the supplied inventory. The outer SHA-256 values below were measured on the supplied files. All seven ZIPs passed CRC testing and had unique member paths. Agreement with a separate historical outer checksum was outside the available evidence.

| Key | Archive | Bytes | Files | Numbered texts | Measured words | Archive SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| K1 | `Redo_of_Healer_V2_Checkpoint_After_Doc05.zip` | 138,612 | 9 | 02–05 | 30,467 | `81656d772e4786c16f7384264eaf680291a2478bdfcd2469678bf9a1ba776f37` |
| K2 | `Redo_of_Healer_V2_Checkpoint_After_Doc06.zip` | 117,480 | 14 | 02–06 | 38,512 | `b3324205ab5fc2cd0a68a14c921b73e39f02efabfead4af3f3504e8d618e8e5a` |
| K3 | `Redo_of_Healer_V2_Checkpoint_After_Doc07.zip` | 137,033 | 13 | 02–07 | 46,904 | `5e56ed131a5b249d5c660ecf19b8e5767a11a3bd152c252bfbb5a06bb18e1271` |
| K4 | `Redo_of_Healer_V2_Checkpoint_After_Doc08.zip` | 152,343 | 16 | 02–08 | 51,850 | `a87f0f67a3396dbeb7d86bff517b36f0e3a71341f00610722ceb976d24dd888f` |
| K5 | `Redo_of_Healer_V2_Checkpoint_After_Doc01_Rebuild.zip` | 172,150 | 19 | 01–08 | 58,845 | `4c54bfd3fdb929dd2dec91e1f0309a1f74040cb6d3b16a27d35fe9143d64d99e` |
| K6 | `Redo_of_Healer_V2_Checkpoint_After_Doc09.zip` | 288,827 | 27 | 01–10 | 71,297 | `68758e672219fc12a5f214e516ce47db3de4994cdb0f950ab8d94e46ccd9631d` |
| K7 | `Redo_of_Healer_V2_Checkpoint_After_README.zip` | 275,685 | 28 | 00–10 | 73,942 | `996430eeea6442934b2d8a0808bb81c2e98a60c5154e4cbddfc161a710194f86` |

### 1. Which receipts agree

Each checkpoint contains one version of `Redo_of_Healer_V2_Specialist_Synthesis/PHASE3_PROGRESS.md`. Across the seven packages, the progress records contain 50 hashes for 51 numbered-text occurrences. All 50 hashes match their package members. In K4 the completed-file list ends at 07, although 08 is present and has its own matching checksum. K5 also records the same 08 digest. The 19 status notices all match their associated studies by SHA-256. Their reported word counts sometimes differ from the common count in §3.

Of 26 checksum sidecars, 24 agree with their targets. The two disagreements are copies of the same document 10 sidecar. Each check compared the checksum with its paired archive member, using the member’s basename when a historical checksum included a storage path.

**Recovered document 02.** The member `Redo_of_Healer_V2_Specialist_Synthesis/02_KEYARU_KEYARGA_CHARACTER_DEEP_DIVE.md` is 54,230 bytes and 8,134 words in K1–K7. SHA-256 `6de7dc27b9ccd40f3ffac3b21214e1ed94103b557bf94a78d293460a0324aac9` matches G2014, all seven progress records and K2’s dedicated sidecar. K2–K7 also preserve the Git status notice itself. The later study in C and R is B03, 54,256 bytes and 8,136 words. At line 556 the later wording recasts an assertion of proof as a strongly supported inference. No other line differs.

**Document 10 checksum conflict.** In K6 and K7, `Redo_of_Healer_V2_Specialist_Synthesis/10_VOLUME_BY_VOLUME_EVIDENCE_LEDGER.md.sha256` names SHA-256 `8ee851d2d756984147300785bc6cb27d800d185ad9dee9dbceec23d18d4df597`. The Markdown file beside it in both packages is 51,402 bytes, 7,210 measured words and SHA-256 `b721be097b0794cf744753072e03aab0eb304f1139c2eafb0ab353cc3c179536`. Both progress records confirm the actual member at K6 line 16 and K7 line 17. The audited and frozen 52,327-byte version is B11, also present in Git as G2020. No file among the 213 occurrences has the sidecar’s claimed digest. The archive inventory supplied for this review had no separate document 10 checkpoint. Whether the unmatched digest represents a previous revision or a recording error remains unresolved.

**Counts across stages.** The K6 progress table reports 71,316 words for 01–10. Those exact files measure 71,297 with the common rule, a difference of 19. K7 retains all ten and adds a 2,645-word guide, giving 73,942 measured words against the progress table’s 73,962. From K7 to C, the measured total increases by 239 words. The guide adds 103 and 01–10 together add 136. From C to R, the guide adds a further 49. Counts alone conceal changes in 04 and 07, which retain equal totals across the audit.

### 2. Where the texts changed

The table compares K7 against C. Every earlier occurrence of each numbered study in K1–K6 matches its K7 version exactly. The numbers below are one-based Markdown lines. An arrow gives the pre-audit position followed by the audited position. R retains the audited text of 01–10. Section 3 above identifies the later release edits to 00. The descriptions concern the form and location of edits, without determining which interpretation the novels support.

| Text | K7 words | C words | Changed lines | Type of change |
| --- | --- | --- | --- | --- |
| 00 | 2,645 | 2,748 | inserted 170–176 | Terminology conventions added to the guide. |
| 01 | 6,995 | 7,003 | 23, 168, 339 | Causal qualification and changes to the strength of two formulations. |
| 02 | 8,134 | 8,136 | 556 | An assertion of proof becomes a strong inference. |
| 03 | 9,667 | 9,671 | 177, 417, 612, 1680 | Four changes to evidentiary language. |
| 04 | 5,892 | 5,892 | 337, 384, 428, 458, 661, 695, 739 | Three changes to evidentiary language and four paragraph ranges. |
| 05 | 6,774 | 6,778 | 335, 736, 1051, 1145 | Two qualifications, one terminology change and one paragraph range. |
| 06 | 8,045 | 8,051 | 167, 226, 279, 368, 374, 490, 498, 774, 785, 940, 1227 | Terminology and the strength of evidentiary verbs. |
| 07 | 8,392 | 8,392 | 389, 393, 395, 474 | A revised inference and two paragraph ranges. |
| 08 | 4,946 | 4,935 | 104, 110, 121, 127, 220–221, 249, 269, 347, 361, 488 | Five changed paragraph ranges and six removals of approximation language. |
| 09 | 5,242 | 5,244 | 252, 483 | Two qualifications in the comparative text. |
| 10 | 7,210 | 7,331 | 63, 85, 115, 118, 243, 269, 271, 275, 309, 311, 315, 359, 363–364 → 363, 435 → 434, 438–439 → 437–438, 484 → 483, 522 → 521, 564 → 563, 607 → 606, 638 → 637, 644 → 643, 660 → 659, 676–677 → 675–676, 679 → 678, 763 → 762, 765–766 → 764–765, 886 → 885, 892 → 891, 896 → 895 | Distinctions between retrospective and contemporary knowledge, fact and inference, and revised paragraph locations. |

The comparison identified 20 lines with changed numeric paragraph references. Five are already listed for 04 and 05 in §3. The 15 remaining lines are below. Lines 363–364 in the earlier document 10 become line 363 in C, shifting subsequent locations by one. No underlying Japanese passage was consulted during these checks.

| Text | Line in K7 → C | Volume and XHTML | K7 paragraph | C and R paragraph |
| --- | --- | --- | --- | --- |
| 07 | 389 | V04 · p-003.xhtml | ¶122–128 | ¶115–121 |
| 07 | 474 | V10 · p-011.xhtml | ¶150–198 | ¶150–197 |
| 08 | 104 | V09 · p-017.xhtml | ¶34–37 | ¶31–34 |
| 08 | 110 | V09 · p-018.xhtml | ¶4–15 | ¶1–19 |
| 08 | 121 | V10 · p-003.xhtml | ¶57–65 | ¶54–61 |
| 08 | 127 | V10 · p-017.xhtml | ¶135–145 | ¶129–143 |
| 08 | 347 | V10 · p-022.xhtml | ¶206–208 | ¶191–205 |
| 10 | 115 | V01 · p-001.xhtml | ¶168–226 | ¶171–224 |
| 10 | 269 | V03 · p-003.xhtml | No paragraph | ¶115–116 |
| 10 | 359 | V04 · p-014.xhtml | ¶90 | ¶90–92 |
| 10 | 435 → 434 | V05 · p-007.xhtml | ¶43–45 | ¶38–40 |
| 10 | 439 → 438 | V05 · p-020.xhtml | ¶146–149 | ¶136–144, ¶143 |
| 10 | 679 → 678 | V08 · p-024.xhtml | ¶162–175 | ¶165–172 |
| 10 | 886 → 885 | V10 · p-015.xhtml | ¶131 | ¶129–134 |
| 10 | 896 → 895 | V10 · p-022.xhtml | ¶191–208 | ¶191–205 |

### 3. Member paths and versions

The following inventory accounts for every member occurrence. Replace `S/` with `Redo_of_Healer_V2_Specialist_Synthesis/`. All other member paths start at the ZIP root. An inclusive K range denotes identical bytes throughout the indicated packages. Repeated paths on separate rows distinguish successive versions. A B number in the final column points to an identical file in Appendix A.

| Member path | Present in | Bytes | Words | Member SHA-256 | Prior match |
| --- | --- | --- | --- | --- | --- |
| `Redo_of_Healer_V2_Phase1_V1_Audit.md` | K6 | 61,254 | 8,553 | `7ee75bb82a6180766b06ba542600f2cd7c598eac52f9f12afb50f82bc72822b5` | B44 |
| `Redo_of_Healer_V2_Phase2_Completion_and_Phase3_Handoff.md` | K1–K7 | 5,412 | 668 | `c2b5836f44b8003c35e56a2bacba20a489b5a8251692dabb8f99021593d093cd` | B38 |
| `Redo_of_Healer_V2_Phase2_Cumulative_Claim_Status_Ledger.md` | K1–K7 | 19,724 | 2,997 | `2aca39dade13fcf1ac8c1558caf5e7d2fbfe9fafeaf5ee2fab5fd2271d8bdfab` | B39 |
| `Redo_of_Healer_V2_Phase2_Primary_Source_Reentry_Ledger_Tranche1.md` | K1, K6, K7 | 65,094 | 8,982 | `d333890ddaf3a993efb1741ab46f6018dbe0911bd89232614728406f2be7f968` | B40 |
| `Redo_of_Healer_V2_Phase2_Primary_Source_Reentry_Ledger_Tranche2.md` | K1, K6, K7 | 58,188 | 7,791 | `6836ff2a34abdf167e2b568635e5c201f203d24d81ea3019c70b4e40a4959d07` | B41 |
| `S/00_README.md` | K7 | 19,182 | 2,645 | `29475f1a0b400b60b25c4067a7d3d967f5454e160970cd0bcaccbfd6262d9abb` | — |
| `S/00_README.md.sha256` | K7 | 79 | 2 | `b1449d2362ac805b33e7434944650c6016897a5f5a2ca522859fd7dab24976ef` | — |
| `S/01_SERIES_ARCHITECTURE_AND_VOLUME_PROGRESSION.md` | K5–K7 | 49,618 | 6,995 | `03f782f0e95227c6a605d67e05e6dceff22567c939bb5233c62812f67c9044d7` | — |
| `S/01_SERIES_ARCHITECTURE_AND_VOLUME_PROGRESSION.md.sha256` | K5–K7 | 115 | 2 | `525eb5cdee5c46a585cdca6b91b79cec2a4d3d6b95208b20d4dfcfeaf4687924` | — |
| `S/02_KEYARU_KEYARGA_CHARACTER_DEEP_DIVE.md` | K1–K7 | 54,230 | 8,134 | `6de7dc27b9ccd40f3ffac3b21214e1ed94103b557bf94a78d293460a0324aac9` | — |
| `S/02_KEYARU_KEYARGA_CHARACTER_DEEP_DIVE.md.sha256` | K2 | 156 | 2 | `ceb42a2d3c4f5da197dfb7e059dd74f72adf9219fed7346d958dd11fb42e277c` | — |
| `S/02_KEYARU_KEYARGA_CHARACTER_DEEP_DIVE_DRIVE_STATUS.md` | K2–K7 | 922 | 101 | `5e8a3e02ff5d97fd75ec9d5485e7e14e4a84059759c6f4d0ac2d2d3e8eaa16bd` | B45 |
| `S/03_PERSONHOOD_HOUSEHOLD_AND_RELATIONSHIPS.md` | K1–K7 | 65,608 | 9,667 | `a62826beab3daf62a234cc86a9a47afa50d31942626b46b6e6659487c616314a` | — |
| `S/03_PERSONHOOD_HOUSEHOLD_AND_RELATIONSHIPS.md.sha256` | K2 | 160 | 2 | `b76f4215d3a5293de25f51c795e1c172b791eca446a4593f304ef50f56ed3d42` | — |
| `S/03_PERSONHOOD_HOUSEHOLD_AND_RELATIONSHIPS_DRIVE_STATUS.md` | K2–K7 | 844 | 87 | `d23d771f3465b728cab1c600ab0992ea527eec3324aace185ac8b3bcfe6acdbc` | — |
| `S/04_BULLET_ANTAGONISTS_AND_DARK_MIRRORS.md` | K1–K7 | 41,790 | 5,892 | `dcecfcb1fe7960df9d3ce22ca9585ced18ac83f2c7b5f3d50fd695417db084b7` | B46 |
| `S/04_BULLET_ANTAGONISTS_AND_DARK_MIRRORS.md.sha256` | K2 | 157 | 2 | `bd535c59562b58a952f98decf4b626d6f4fab55a3113e211c2e044916119fdaa` | — |
| `S/05_POLITICS_INSTITUTIONS_AND_STATECRAFT.md` | K1–K7 | 48,654 | 6,774 | `26d301237f202bc9d1a27ab59a2c9b8baa5163827acd07e10d07a0ccade3f2c0` | B47 |
| `S/06_HEALING_POWER_METAPHYSICS_AND_WORLD_SYSTEM.md` | K2–K7 | 56,604 | 8,045 | `823db1b94f439a44779c089bea30a535621269f90b6113a8c80a9f915f6889e1` | — |
| `S/06_HEALING_POWER_METAPHYSICS_AND_WORLD_SYSTEM.md.sha256` | K2–K7 | 115 | 2 | `5be42372417458fc8cef5d3f52a98ffa6fbf5b085e7212885be54e7b57ca6115` | — |
| `S/07_ETHICS_REVENGE_AUTONOMY_AND_LOVE.md` | K3–K7 | 57,778 | 8,392 | `93fe234e9b2344842b1774face06342dd7b2767cd5f15202fbd6d3ebf47cebd9` | — |
| `S/07_ETHICS_REVENGE_AUTONOMY_AND_LOVE.md.sha256` | K3–K7 | 154 | 2 | `6ec60feea8c26779d2a3d41b990d6b46d598d834437b524613f044d3ce16f034` | — |
| `S/07_ETHICS_REVENGE_AUTONOMY_AND_LOVE_DRIVE_STATUS.md` | K4–K7 | 829 | 85 | `70c499ee15f8d4155f6120313bc37c1cf80d40e52bb231bf9895e7e3c62122de` | — |
| `S/08_NARRATION_LANGUAGE_GENRE_AND_MOTIFS.md` | K4–K7 | 34,848 | 4,946 | `1f67d5276cc72f62427c2e99bd994301f82a2d8e9ea4553f52173a631a506945` | — |
| `S/08_NARRATION_LANGUAGE_GENRE_AND_MOTIFS.md.sha256` | K4–K7 | 108 | 2 | `5fb96d090eff50fad5c85360fa5a3b418450cb34f0b6970a2e1fae612db0e9ba` | — |
| `S/08_NARRATION_LANGUAGE_GENRE_AND_MOTIFS_DRIVE_STATUS.md` | K5–K7 | 738 | 86 | `e8214dd685d50468a606aba0b788e1f1e20a8a6fa99a7bb54dc2d160112095c4` | — |
| `S/09_COMPARATIVE_REFERENCE_AND_OPEN_QUESTIONS.md` | K6–K7 | 36,380 | 5,242 | `5ab7cd9ff4a8dd252607e28f5ec8a334507f7fd2863bca207ff8b658f787d981` | — |
| `S/09_COMPARATIVE_REFERENCE_AND_OPEN_QUESTIONS.md.sha256` | K6–K7 | 113 | 2 | `6c21195cb61e9bef02beafbda81e875f985853a02ba5ff991e947fe285628589` | — |
| `S/10_VOLUME_BY_VOLUME_EVIDENCE_LEDGER.md` | K6–K7 | 51,402 | 7,210 | `b721be097b0794cf744753072e03aab0eb304f1139c2eafb0ab353cc3c179536` | — |
| `S/10_VOLUME_BY_VOLUME_EVIDENCE_LEDGER.md.sha256` | K6–K7 | 105 | 2 | `19b32373205b76168f11e1779d8f07b776a039633957e318d459826d9b3e3f23` | — |
| `S/PHASE3_PROGRESS.md` | K1 | 3,489 | 422 | `5b93827a4dbd94df445821011caf59550131e252fce0a85beb239edeff1b5720` | — |
| `S/PHASE3_PROGRESS.md` | K2 | 4,977 | 586 | `72ec5b7c46a340e717f94f7c0c04f1a6a49e0c924ff9344d74e10a5ed8c9e04d` | — |
| `S/PHASE3_PROGRESS.md` | K3 | 3,723 | 433 | `c938f88a57f1b474b9f44f852041e54c8b0621f6973861cc052043b3b4daa95c` | — |
| `S/PHASE3_PROGRESS.md` | K4 | 3,801 | 422 | `5bf9efae330c6a9799a413ce11fd9b86aff11b5c18118a30a9672e366ee0ea1d` | — |
| `S/PHASE3_PROGRESS.md` | K5 | 4,219 | 475 | `9c10d8284e666e1f8092fbde1d55b59843ed311ad33c01efef5c09ba6f253bf9` | — |
| `S/PHASE3_PROGRESS.md` | K6 | 4,272 | 440 | `ca05125f26ec4631610637756b428d1eec87d51287bd55cd61c3dcfcdc78333e` | — |
| `S/PHASE3_PROGRESS.md` | K7 | 4,391 | 453 | `a274d9fb1a2ffb1f4a9857fb1b50c0fb37daabd57289f045062001a2c26d3559` | — |
| `Redo_of_Healer_V2_Synthesis_Expansion_Protocol.md` | K6–K7 | 38,609 | 5,297 | `cce744fd4d459511dc118679352e77dd00a4eb9791ed17c0ea68fa8b9db83792` | B20 |

**Verification boundary.** The archives establish the two surviving V2 versions of document 10 and the inconsistent sidecar. The earlier document 02 is recovered in full. This review leaves the frozen and standalone files unchanged and supplies no new source reading.
