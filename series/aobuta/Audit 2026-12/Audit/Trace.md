---
title: "AoButa · Routing exceptions and verification history"
artifact_id: AOBUTA_AO27_TRACE
artifact_type: audit_migration_register
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# AoButa · Routing exceptions and verification history

Read with [BASELINE](../BASELINE.md), which identifies the edition and the exact retained bytes. V2 stays authoritative. This noncurrent register distinguishes a mistaken route from a lost reading and a historical digest from a delivery digest.

## Document 20 and Phase 8

All 17 source digests, spine counts and image counts in D20 match. All individual artifact digests at D20 §4 **differ** from the corresponding final files. §9 identifies a staging boundary. Testing that explanation is possible because the supplied archive contains the dated correction registry. For each final UTF-8 object, remove the four Phase 8 header entries, then work backward through only that file's recorded substitutions in reverse order, in memory. Use the recorded old row for V14 line 3835, whose delivered English note was polished after the recorded correction. No Japanese reading, ledger or artifact was restored to disk by this operation.

All 17 resulting SHA-256 values match the staged digests exactly, accounting also for the 209,298 versus 209,651 whitespace-token counts. “Exact” below refers to all 64 digits. Prefixes are for lookup. Numbers in the change column count from one in the archive's Phase 8 applied corrections list. The other four rows in that list govern the early locator files.

| Unit | D20 line | Staged | Words | Release | Words | Changes reversed | Match |
|---|---|---|---|---|---|---|---|
| V01 | 101 | c2b69ef75abc | 4223 | 09b3bd6b4ac7 | 4238 | — | Exact |
| V02 | 135 | 6e272fba47a8 | 3847 | ebc8fc7e09f5 | 3862 | — | Exact |
| V03 | 169 | e8d6d36368b4 | 3622 | cf9351302ce8 | 3637 | — | Exact |
| V04 | 204 | 75a6d132141d | 4036 | eb95ccc96cfc | 4051 | — | Exact |
| V05 | 239 | 6ac56867650a | 3842 | 608e7f2b4bc6 | 3857 | — | Exact |
| V06 | 275 | 58946e781f40 | 4885 | 5d167f7323c7 | 4900 | — | Exact |
| V07 | 311 | 9e7ed81c78a6 | 6339 | 4348713ecadb | 6354 | — | Exact |
| V08 | 347 | cb9fa4cab312 | 14621 | 6185ef16143c | 14660 | 5,6,7 | Exact |
| V09 | 381 | 4372d59dcccb | 16242 | 1fd6f2de8345 | 16270 | 8 | Exact |
| B01 | 416 | 2d00ece7e82b | 10419 | 77c351f62bea | 10437 | 38,39 | Exact |
| B02 | 454 | 5b5a51a171c6 | 12435 | 679cf1e69c61 | 12450 | — | Exact |
| V10 | 492 | a15e7c0ec5a6 | 13866 | dc2541953d57 | 13881 | 9,10 | Exact |
| V11 | 527 | 57edcf3ca9ed | 17892 | a0be57ee28e6 | 17906 | 11,12,13 | Exact |
| V12 | 562 | a06cdb623bc8 | 16874 | cfa29780dd89 | 16889 | 14,15 | Exact |
| V13 | 597 | c40a95bb68f4 | 19458 | e987010ee071 | 19477 | 16 | Exact |
| V14 | 632 | 9081d808c719 | 25461 | 66bc2e3db176 | 25500 | 17,18,19,20 | Exact |
| V15 | 667 | a1252d09ed00 | 31236 | f05e5a07eb16 | 31282 | 21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37 | Exact |

The staging references remain valuable. Use the final manifest for delivery hashing. D20 §4's key ID ranges resolve throughout. §5's chapter and paragraph assurance needs the exceptions in [Backfill](Backfill.md). An early single-file pointer in §4 reaches P0 only. Consult both addenda at lines 703–705. D20 lines 820–824 correctly pair the final exchange with E289–294. D19's CLM-001 ending range instead crosses into the station encounter. Add V01 BF008–009 for the school and restoration. The thematic claim stands. D20 §8 B rightly preserves the bridge and the separate school trajectory. D20 §8 C rightly preserves the mistaken Toko identifications as local readings. See the [native index](Native.md) for V11's image-key exception to a uniform reading of “complete”.

## Migration exceptions

D20 and other migrated objects carry textual warnings. The register groups **64 warning occurrences** by formerly linked object. Forty-three have a verified file counterpart through the migration crosswalk. One names a directory. The other twenty are archive-only occurrences. Read line numbers against the live Git files at the baseline. The two names and the manifest together establish the identity. A directory is no substitute for a member.

| Archive target | Git occurrence | Resolution relative to V2 Analysis |
|---|---|---|
| `08_ADOLESCENCE_SYNDROME_TYPOLOGY_LITERAL_RULES_AND_MECHANICAL_MODELS.md` | D06 1017 · Map 752, 936, 943, 1256, 1506 · Continuous 3158, 5825, 5829, 5830 | `04 Synthesis Documents/08_ADOLESCENCE_SYNDROME_TYPOLOGY_LITERAL_RULES_AND_MECHANICAL_MODELS.md` |
| `13_ETHICS_AUTONOMY_PRIVACY_SELF_SACRIFICE_INTERVENTION_AND_CARE.md` | Map 757, 894, 915, 927, 954, 1452 · Continuous 590, 1644, 3160, 5826, 5828, 5830 | `04 Synthesis Documents/13_ETHICS_AND_CARE.md` |
| `ARTIFACT_CHECKSUMS.sha256` | Map 835, 1669 | Private archive only |
| `CROSS_DOCUMENT_REFINEMENT_AND_DUPLICATION_AUDIT.md` | Map 718, 846, 1093, 1385 | Private archive only |
| `DELIVERY_AUDIT.md` | Map 836, 1672 | Private archive only |
| `PHASE8_CORRECTIONS_AND_NORMALIZATIONS.md` | Map 838 | Private archive only |
| `PHASE8_FINAL_JAPANESE_VERIFICATION_REPORT.md` | Map 837, 1872 | `06 Archive/Phase8_Japanese_Verification_Report.md` |
| `PHASE9_FINAL_ARCHIVAL_LOCK_REPORT.md` | Map 839 | `06 Archive/Phase9_Archival_Lock_Report.md` |
| `SOURCE_CHECKSUMS.sha256` | Map 170, 833, 1668 | Private archive only |
| `ledgers/AOBUTA_RECOGNITION_AND_OBSERVER_LEDGER_FINAL.md` | D09 762 · D10 762 · Map 800, 1362 | `03 Longitudinal Analysis/Recognition_Observer_Ledger.md` |
| `reference/REFERENCE_AOBUTA_ANALYTICAL_METHOD_V2.md` | Map 243 | `00 Frameworks/AOBUTA_ANALYTICAL_METHOD_V2.md` |
| `reference/REFERENCE_AOBUTA_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE.md` | Map 247 | `00 Frameworks/AOBUTA_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE_V1.md` |
| `support/FINAL_DUPLICATION_AUDIT.json` | Map 842 | Private archive only |
| `support/FINAL_LINK_AUDIT.json` | Map 841 | Private archive only |
| `support/FINAL_UTF8_FRONTMATTER_AUDIT.json` | Map 843 | Private archive only |
| `support/LOCATOR_MAP.md` | Map 844, 1383 | Private archive only |
| `support/LONGITUDINAL_THREAD_REGISTRY.md` | Map 845, 1382 | Private archive only |
| `support/PHASE8_FINAL_VERIFICATION_SUMMARY.json` | Map 1380 | Private archive only |
| `volumes` | Map 811 | 02 Volume Deep Readings directory |
| `volumes/AOBUTA_BONUS01_ANIMAL_LAND_DEEP_READING.md` | D20 84, 414 · Map 1404 | `02 Volume Deep Readings/Bonus_01_Deep_Reading.md` |
| `volumes/AOBUTA_BONUS02_SPRING_DAYS_DEEP_READING.md` | D20 85, 452 · Map 1405 | `02 Volume Deep Readings/Bonus_02_Deep_Reading.md` |
| `volumes/AOBUTA_V04_DEEP_READING.md` | D20 78, 202 · Map 1398 | `02 Volume Deep Readings/Volume_04_Deep_Reading.md` |
| `volumes/AOBUTA_V15_DEEP_READING.md` | D20 91, 665 · Map 1411 | `02 Volume Deep Readings/Volume_15_Deep_Reading.md` |

The article and index text of the six transformed members was compared after projecting Markdown links to labels, removing generated warnings and equating hard breaks. The surviving exception is the known authority header and release-status separation in the map. These checks support preservation across migration. They cannot recover an unavailable first-pass chat or turn a reconstructed early reading into its verbatim transcript. No unmatched analytical volume, including V04, needs a fabricated proxy. Do not republish archive-only working files.

## Edition dates and authority

The electronic order, analytical order and narrated time are separate. The second print of V05 appears under first print in map line 302. Its Japanese colophon supplies only the former here. V08's earlier magazine notice at 21.11–13 establishes a credit and supplies no independent access to that earlier text. Preserve V15's special-edition qualifier while excluding audio. B01 and B02 have no verified date of first theatrical distribution in these objects.

| Unit | Electronic | Version | Print date and impression | Inspected colophon blocks |
|---|---|---|---|---|
| V01 | 2014-04-24 | — | 2014-04-10 (first) | 28.4, 28.17 |
| V02 | 2014-08-28 | ver.003 | 2014-08-09 (first) | 27.4–5, 27.9 |
| V03 | 2015-02-26 | ver.004 | 2015-01-10 (first) | 25.4–5, 25.9 |
| V04 | 2015-06-11 | ver.002 | 2015-05-09 (first) | 24.4–5, 24.9 |
| V05 | 2015-10-22 | ver.002 | 2015-10-14 (second) | 27.4–5, 27.9 |
| V06 | 2016-07-08 | — | 2016-06-10 (first) | 25.4, 25.17 |
| V07 | 2016-11-10 | ver.003 | 2016-10-08 (first) | 25.4–5, 25.9 |
| V08 | 2018-04-10 | ver.003 | 2018-04-10 (first) | 22.4–5, 22.9 |
| V09 | 2018-10-10 | ver.003 | 2018-10-10 (first) | 25.4–5, 25.9 |
| B01 | 2023-08-12 | ver.001 | unestablished | 9.4–5 |
| B02 | 2024-02-03 | ver.001 | unestablished | 9.4–5 |
| V10 | 2020-02-07 | ver.003 | 2020-02-07 (first) | 24.4–5, 24.9 |
| V11 | 2020-12-10 | ver.002 | 2020-12-10 (first) | 24.4–5, 24.9 |
| V12 | 2022-12-09 | ver.001 | 2022-12-10 (first) | 26.4–5, 26.9 |
| V13 | 2023-07-07 | ver.001 | 2023-07-10 (first) | 24.4–5, 24.9 |
| V14 | 2024-08-09 | ver.001 | 2024-08-10 (first) | 20.4–5, 20.9 |
| V15 | 2024-10-10 | ver.001 | 2024-10-10 (first) | 24.4–5, 24.9 |

## Historical quality checks

The final retention test located 38 of the 39 corrected strings exactly. At V14 line 3835 the delivered note preserves the distinction between the recognition phrasing in that occurrence and observation elsewhere. D21, the speaker register and working-translation register were checked together. The [Japanese register](Japanese.md) reopens attribution and scope even when spelling is correct.

The archive's 374 Japanese blockquote records yield 196 different strings. Comparison with the corresponding documents and the novel index reproduces 372 literal matches and two schematic examples in D15 and D21. Same-string occurrences can be shared. These totals are no measure of independent propositions. The broad world and phenomenon lists give 18 and 32 anchors respectively. All appear in their assigned volume. All 18 translation-sensitive terms occur in the indexed collection. Lexical recovery does not turn a character's hypothesis into objective mechanics.

## Address and speaker

The eleven labels below correspond in order to D15 lines 1004–1014 and Phase 8's address checks. The JSON attests the terms. Eight context arrays there are empty. Of the other three, the three samples under ADDR-07 belong to the television presenter. A new speaker and recipient check in the Japanese gives positive examples for all eleven pairs. These are occurrence checks. They do not establish a dominant frequency. Same forms can serve different functions.

| ADDR | Pair and form | Direct verification | Countercheck or limit |
|---|---|---|---|
| 01 | Mai to Sakuta, given name | V15 14.45–49 and 14.1020–1024 | Concern on campus and an intimate birthday greeting. The name grants neither common sight nor unrestricted knowledge. |
| 02 | Sakuta to Mai, Mai-san | V15 14.997–1016 and 14.1020–1024 | Intimacy, a career plan and complaint coexist with the suffix. At 14.868 he mentions her to someone else. |
| 03 | Younger Shoko to Sakuta, Sakuta-san | V15 14.694–723 and 16.66–77 | She playfully revises it to given name plus teacher at school. He suggests surname plus teacher. She laughs. Compare V07 15.971–974 before treating a form as state proof. |
| 04 | Sara to Sakuta, clipped teacher form | V12 17.873–892 | After distress at 19.686–704 she uses the full form. V15 16.126–132 keeps it even in teasing. D15 623–625 and 1007 need a range wider than flirtation. |
| 05 | Sakuta to Rio, Futaba | V15 14.628–660 and 16.158–172 | R1 caution and RF teasing. His mention of her to a third party at 14.509 is a different use. |
| 06 | Sakuta to Tomoe, Koga | V15 14.587–623 and 16.105–125 | The contact spans different school paths. She addresses him as senior. Preserve the asymmetry. This test does not establish a separate nickname. |
| 07 | Sakuta to Uzuki, group nickname | V10 18.662–669, 20.17–26 and 20.75–85 | Use these in place of the three host examples at 16.4–5, 11–12 and 24–25. D15 580 and 757 are sound. At 16.51 he asks Miori about her. Members and audience also use it at 18.685–688. Exclusivity fails. |
| 08 | Sakuta to Miori, Mito | V15 14.53–64 and 14.865–874 | A hurried question on campus and a request on the train. The form alone cannot determine distance. |
| 09 | Miori to Sakuta, Azusagawa-kun | V15 14.58–66 and 14.862–870 | A perception test and a travel question. At 16.152 the identical form belongs to the school director. |
| 10 | R1 Kaede to Sakuta, older brother | V15 14.728–746 | An involuntary address comes before a gift denial. Compare Hanakaede in RF at 16.205–213. The shared role cannot identify the biography. |
| 11 | Hanakaede to Sakuta, older brother | B02 6.10–23 | Her use at 6.89 answers Nodoka, 6.93 answers Mai, and 6.121 asks the manager for shared shifts. Only the first of the three supplied examples addresses him. |
