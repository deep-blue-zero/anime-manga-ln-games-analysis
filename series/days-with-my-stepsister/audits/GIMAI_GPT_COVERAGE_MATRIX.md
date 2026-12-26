---
title: "Days with My Stepsister — Cross-model audit coverage"
artifact_id: GIMAI_GPT_COVERAGE_MATRIX
artifact_type: audit
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: GIMAI-INITIAL
authority_scope: "Historical scope, witness verification, source comparisons and per-file retrieval counts for the GPT review of GIMAI-SYN-01"
source_boundary: "Japanese light novels V01–V18 plus another days (AD) in the locked digital editions. The two side stories enter separately after V08 and V13. Creator statements have a separate scope after V18. No adaptation, translation, later book or external commentary"
created: 2026-12-26
last_updated: 2026-12-26
do_not_use_as_literary_evidence: true
---

# Coverage of the independent audit

The [audit](GIMAI_GPT_CROSS_MODEL_AUDIT.md) owns decisions, dependencies and the gate. The [reading comparisons and errata](GIMAI_GPT_READING_ERRATA.md) distinguish interventions from points already covered. The [publication review](GIMAI_GPT_PUBLICATION_REVIEW.md) records direct tests of the later work. Counts on this page refer to the complete series tree at `e7745be9c07ceffdfc7fc6ef7a25d7b8dec6bb68`, including the material already on main. All paths below are relative to that tree. None of the numbers is a measure of interpretive accuracy.

## Primary witnesses

All rows passed. Each uses the full SHA-256 in the corresponding [lock row](../GIMAI_SOURCE_INVENTORY_AND_LOCK.md#locked-witnesses). Recomputed archive digest, CRC check of members, embedded title, package spine in itemref order, paragraphs including blanks, nonspace count with project markers, image reference resolution and reproduction of the earlier locator text. Images counts references. Ruby counts reading elements. Dots counts emphasis elements. The last column counts differing stamped nonblank lines after line-ending normalization, with section headers included and line counts also compared. The structural pass includes apparatus to establish position. No preview supplies literary evidence.

| Witness | Digest prefix | Members | Paragraphs | Characters | Images | Ruby | Dots | Differences |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| AD | `0e8c7dfe6fae` | 49 | 2,322 | 134,010 | 56 | 1,641 | 0 | 0 |
| V01 | `52d888fa784a` | 34 | 3,018 | 110,617 | 31 | 1,640 | 19 | 0 |
| V02 | `2108c21a27e0` | 31 | 2,815 | 106,800 | 25 | 1,441 | 4 | 0 |
| V03 | `166079e9c776` | 30 | 2,747 | 109,901 | 26 | 1,542 | 9 | 0 |
| V04 | `fb75e4ae1543` | 33 | 3,119 | 107,374 | 22 | 1,448 | 2 | 0 |
| V05 | `0dde72da6b53` | 33 | 3,419 | 120,849 | 22 | 1,674 | 6 | 0 |
| V06 | `fed1ad812bd4` | 36 | 3,436 | 123,904 | 20 | 1,984 | 6 | 0 |
| V07 | `58db31d02f01` | 31 | 3,431 | 125,837 | 26 | 1,726 | 4 | 0 |
| V08 | `438c2134c45c` | 31 | 2,981 | 119,872 | 21 | 1,624 | 4 | 0 |
| V09 | `4bbf80f24e71` | 29 | 4,039 | 152,655 | 29 | 2,216 | 3 | 0 |
| V10 | `70c9bc184064` | 33 | 3,484 | 134,705 | 22 | 1,789 | 2 | 0 |
| V11 | `19a8c41d341d` | 30 | 3,592 | 146,253 | 21 | 1,847 | 3 | 0 |
| V12 | `56f31b1b092a` | 32 | 3,172 | 123,565 | 26 | 1,854 | 2 | 0 |
| V13 | `058c0e8d9ec0` | 34 | 2,975 | 121,976 | 23 | 1,826 | 1 | 0 |
| V14 | `912e5804db91` | 47 | 2,826 | 126,300 | 32 | 2,119 | 3 | 0 |
| V15 | `67be6db9e7d7` | 24 | 2,914 | 138,721 | 22 | 1,867 | 4 | 0 |
| V16 | `84f35d87b9df` | 30 | 2,956 | 134,285 | 22 | 2,082 | 1 | 0 |
| V17 | `1d48eb6f0b3b` | 37 | 3,102 | 119,751 | 26 | 1,449 | 3 | 0 |
| V18 | `ca9370e4ad00` | 33 | 3,008 | 127,279 | 27 | 1,773 | 3 | 0 |

The text was regenerated from the container and OPF with an XML traversal. Each paragraph receives its own one-based ordinal before blanks are suppressed. Image-only bodies use an auxiliary zero in the working comparison, never a new prose citation. Ruby bases, readings, surrounding text, emphasis dots and image positions were compared in the marked text. A second representation suppresses pronunciation for text searches. The comparison covers the prior extract as a locator aid. The novels govern.

## Sequential units

First is the commit introducing the reading at this path. It is a history pointer. The comparison is between the accepted evidence snapshot and the audited revision, using both object names in the [editorial register](../GIMAI_TRANSACTION_AND_READINESS_REGISTER.md#editorial-repair-register-of-the-readings). Δ counts nonmatching word spans from a sequence alignment. See the corresponding volume or AD heading in the reading comparisons for direct inspection, particular images, qualifications and frozen corrections. Physical lines there refer to this audit basis. All units are retained. None receives a new prospective score.

| Unit | First | Δ | Direct comparison lane |
|---|---|---:|---|
| [V01](../readings/GIMAI_V01_DEEP_READING.md) | `71ab10376048ae62bb85ec84681812e91fd27fdb` | 36 | Early |
| [V02](../readings/GIMAI_V02_DEEP_READING.md) | `18bedc216620ea27413e6f1df2f196f596417c64` | 30 | Early |
| [V03](../readings/GIMAI_V03_DEEP_READING.md) | `1cbce8f4030968a4f5d7a01d53a8147f4d25997f` | 29 | Early |
| [V04](../readings/GIMAI_V04_DEEP_READING.md) | `87df9b05cea7a562b9fcf2489490f800d97f34fb` | 30 | Early |
| [V05](../readings/GIMAI_V05_DEEP_READING.md) | `7166edfc58210a172982a9bea214916e01547244` | 26 | Early |
| [V06](../readings/GIMAI_V06_DEEP_READING.md) | `2e04f20d38e355267d0210079af0d99ed07a7be8` | 37 | Early |
| [V07](../readings/GIMAI_V07_DEEP_READING.md) | `d0afb5ef39d6b04a76b9da7df70c23cd0f0e7aac` | 49 | Middle |
| [V08](../readings/GIMAI_V08_DEEP_READING.md) | `8dafccdedb09fd52f46c8129312eb7aaf9d9b9fe` | 46 | Middle |
| [AD-S14-SUPPLEMENTAL-READING](../readings/GIMAI_AD_S14_SUPPLEMENTAL_READING.md) | `8dafccdedb09fd52f46c8129312eb7aaf9d9b9fe` | 36 | Middle |
| [V09](../readings/GIMAI_V09_DEEP_READING.md) | `34f017e3311da1d43c55c3836560fed44e38e1bc` | 40 | Middle |
| [V10](../readings/GIMAI_V10_DEEP_READING.md) | `e98a088aa31b49ff076efa8489981a483f230b81` | 46 | Middle |
| [V11](../readings/GIMAI_V11_DEEP_READING.md) | `e493a56eb5798c65549d0b62e50f1e7f143022dd` | 63 | Middle |
| [V12](../readings/GIMAI_V12_DEEP_READING.md) | `4dc63cfd272e6a816ed41e08d06af718f10b4304` | 73 | Middle |
| [V13](../readings/GIMAI_V13_DEEP_READING.md) | `8036681ef400e6df90c5dcbdf0b714c815b3e8b5` | 43 | Late |
| [AD-S16-SUPPLEMENTAL-READING](../readings/GIMAI_AD_S16_SUPPLEMENTAL_READING.md) | `cc28ee806104bd0cd034b053432063ac34ef3e37` | 28 | Late |
| [V14](../readings/GIMAI_V14_DEEP_READING.md) | `af8952ca8bd56f3debf33347e3355328f8bb8889` | 29 | Late |
| [V15](../readings/GIMAI_V15_DEEP_READING.md) | `3fc786294fd95a261592d67c5c9369c005e800bc` | 53 | Late |
| [V16](../readings/GIMAI_V16_DEEP_READING.md) | `a03cd4de60701e73ac612a0ae44929941fd32df2` | 52 | Late |
| [V17](../readings/GIMAI_V17_DEEP_READING.md) | `7c0dc3629e46bc903025c540626ccd87a4f69e15` | 45 | Late |
| [V18](../readings/GIMAI_V18_DEEP_READING.md) | `6b5283f556805a854cb3bb7485d3e4568d3c33a5` | 68 | Late |
| [AD-CREATOR-COMMENTARY](../readings/GIMAI_AD_CREATOR_COMMENTARY.md) | `4f35c6f73e854134c3a6b0e7613de4a9b8e2a722` | 50 | Late |

## File census

The one non-Markdown file, `.repository/series-registry.json`, matches the stable slug and present Git-native entrypoint. It is unchanged. For the 210 Markdown files the columns count physical lines, explicit full paragraph addresses or spans, distinct paragraph addresses reached within that file, Japanese corner-bracket candidates, same-line matches and additional matches within three paragraphs. Short forms without a new member and ordinal are outside this parser. The span expansion guard is 2,001 paragraphs. Quotes are nonempty innermost pairs after removing whitespace and common punctuation. The text compared is the union of the line's cited passages in order. A line can name many speakers. A match may even straddle a passage boundary. These are retrieval checks. They cannot certify a speaker, a translation or an inference.

* **Control** covers entrypoint, method, architecture, lock, readiness and run routing. **Review** covers the recorded findings, corrections, acceptances and limits at the phase in question.
* **Rows** covers continuity, history and directed Japanese checks including forecasts. **Checkpoint** is a frozen handoff. **Record** links each original transaction to the corresponding unit above, with selective inspection of tables, adjudication and corrections. **Notes** are supporting evidence of process. Only citation, path and targeted provenance or discrepancy checks extend into these individual contributions.
* **Reading** routes to the unit above. **Study, portrait, ties, synthesis and model** route to the publication review and integrated findings. Substantive coverage varies by claim, even in one file.

| File | Role | Lines | Addresses | Distinct | Quotes | Same line | Nearby |
|---|---|---:|---:|---:|---:|---:|---:|
| `audits/GIMAI_SYNTHESIS_READINESS_AUDIT.md` | Control | 880 | 793 | 4283 | 109 | 61 | 0 |
| `CURRENT_STATE_AND_CORPUS_MAP.md` | Control | 185 | 0 | 0 | 0 | 0 | 0 |
| `GIMAI_ANALYTICAL_METHOD.md` | Control | 123 | 2 | 7 | 0 | 0 | 0 |
| `GIMAI_CHARACTER_LEDGER_ROW_HISTORY.md` | Rows | 2203 | 4765 | 9748 | 763 | 490 | 38 |
| `GIMAI_CHARACTER_LEDGER_ROW_HISTORY_02.md` | Rows | 352 | 2094 | 6488 | 249 | 200 | 6 |
| `GIMAI_CHARACTER_RELATIONSHIP_AND_VOICE_LEDGER.md` | Rows | 461 | 3508 | 12788 | 485 | 466 | 7 |
| `GIMAI_CHRONOLOGY_AND_KNOWLEDGE_LEDGER.md` | Rows | 338 | 1076 | 9803 | 64 | 59 | 1 |
| `GIMAI_CHRONOLOGY_LEDGER_ROW_HISTORY_01.md` | Rows | 996 | 883 | 4832 | 68 | 38 | 0 |
| `GIMAI_CLAIM_EVIDENCE_AND_FORECAST_REGISTER.md` | Rows | 680 | 1894 | 5295 | 186 | 146 | 3 |
| `GIMAI_CLAIM_REGISTER_ROW_HISTORY_01.md` | Rows | 1390 | 3234 | 5039 | 265 | 155 | 2 |
| `GIMAI_SOURCE_INVENTORY_AND_LOCK.md` | Control | 126 | 2 | 2 | 0 | 0 | 0 |
| `GIMAI_SYNTHESIS_ARCHITECTURE.md` | Control | 172 | 0 | 0 | 0 | 0 | 0 |
| `GIMAI_TRANSACTION_AND_READINESS_REGISTER.md` | Control | 158 | 5 | 11 | 2 | 0 | 0 |
| `monographs/GIMAI_AKIKO_CHARACTER_MONOGRAPH.md` | Portrait | 325 | 472 | 1261 | 54 | 52 | 0 |
| `monographs/GIMAI_FUJINAMI_CHARACTER_MONOGRAPH.md` | Portrait | 169 | 249 | 542 | 51 | 49 | 2 |
| `monographs/GIMAI_KIKUCHI_CHARACTER_MONOGRAPH.md` | Portrait | 179 | 217 | 281 | 38 | 38 | 0 |
| `monographs/GIMAI_KOZONO_CHARACTER_MONOGRAPH.md` | Portrait | 197 | 257 | 650 | 65 | 56 | 0 |
| `monographs/GIMAI_KUDO_CHARACTER_MONOGRAPH.md` | Portrait | 224 | 290 | 1363 | 40 | 40 | 0 |
| `monographs/GIMAI_KYOKA_CHARACTER_MONOGRAPH.md` | Portrait | 143 | 162 | 308 | 38 | 38 | 0 |
| `monographs/GIMAI_MAAYA_CHARACTER_MONOGRAPH.md` | Portrait | 314 | 433 | 1358 | 97 | 90 | 0 |
| `monographs/GIMAI_MARU_CHARACTER_MONOGRAPH.md` | Portrait | 354 | 403 | 1050 | 64 | 62 | 0 |
| `monographs/GIMAI_MAYU_CHARACTER_MONOGRAPH.md` | Portrait | 181 | 205 | 465 | 34 | 34 | 0 |
| `monographs/GIMAI_MELISSA_CHARACTER_MONOGRAPH.md` | Portrait | 192 | 184 | 403 | 22 | 22 | 0 |
| `monographs/GIMAI_NAKAMURA_CHARACTER_MONOGRAPH.md` | Portrait | 157 | 141 | 237 | 34 | 34 | 0 |
| `monographs/GIMAI_RUKA_CHARACTER_MONOGRAPH.md` | Portrait | 204 | 243 | 601 | 32 | 31 | 0 |
| `monographs/GIMAI_SAKI_CHARACTER_MONOGRAPH.md` | Portrait | 494 | 847 | 2255 | 123 | 121 | 0 |
| `monographs/GIMAI_SHIORI_CHARACTER_MONOGRAPH.md` | Portrait | 288 | 438 | 1609 | 66 | 61 | 0 |
| `monographs/GIMAI_TAICHI_CHARACTER_MONOGRAPH.md` | Portrait | 231 | 467 | 857 | 64 | 64 | 0 |
| `monographs/GIMAI_YOSHIDA_CHARACTER_MONOGRAPH.md` | Portrait | 135 | 125 | 322 | 31 | 31 | 0 |
| `monographs/GIMAI_YUTA_CHARACTER_MONOGRAPH.md` | Portrait | 355 | 598 | 2942 | 129 | 117 | 6 |
| `readings/GIMAI_AD_CREATOR_COMMENTARY.md` | Reading | 252 | 234 | 422 | 67 | 64 | 0 |
| `readings/GIMAI_AD_S14_SUPPLEMENTAL_READING.md` | Reading | 255 | 228 | 1476 | 40 | 38 | 1 |
| `readings/GIMAI_AD_S16_SUPPLEMENTAL_READING.md` | Reading | 108 | 69 | 110 | 15 | 13 | 1 |
| `readings/GIMAI_V01_DEEP_READING.md` | Reading | 716 | 596 | 900 | 234 | 176 | 2 |
| `readings/GIMAI_V02_DEEP_READING.md` | Reading | 855 | 576 | 1217 | 168 | 134 | 1 |
| `readings/GIMAI_V03_DEEP_READING.md` | Reading | 845 | 728 | 1207 | 283 | 221 | 10 |
| `readings/GIMAI_V04_DEEP_READING.md` | Reading | 743 | 708 | 1593 | 225 | 170 | 13 |
| `readings/GIMAI_V05_DEEP_READING.md` | Reading | 742 | 621 | 1342 | 245 | 208 | 6 |
| `readings/GIMAI_V06_DEEP_READING.md` | Reading | 762 | 690 | 720 | 254 | 202 | 9 |
| `readings/GIMAI_V07_DEEP_READING.md` | Reading | 443 | 324 | 689 | 72 | 59 | 0 |
| `readings/GIMAI_V08_DEEP_READING.md` | Reading | 403 | 358 | 807 | 64 | 59 | 2 |
| `readings/GIMAI_V09_DEEP_READING.md` | Reading | 367 | 267 | 708 | 66 | 47 | 2 |
| `readings/GIMAI_V10_DEEP_READING.md` | Reading | 344 | 209 | 538 | 40 | 35 | 1 |
| `readings/GIMAI_V11_DEEP_READING.md` | Reading | 297 | 273 | 813 | 36 | 28 | 2 |
| `readings/GIMAI_V12_DEEP_READING.md` | Reading | 309 | 321 | 858 | 91 | 83 | 2 |
| `readings/GIMAI_V13_DEEP_READING.md` | Reading | 297 | 255 | 676 | 53 | 48 | 0 |
| `readings/GIMAI_V14_DEEP_READING.md` | Reading | 317 | 197 | 611 | 64 | 54 | 0 |
| `readings/GIMAI_V15_DEEP_READING.md` | Reading | 277 | 243 | 631 | 51 | 45 | 2 |
| `readings/GIMAI_V16_DEEP_READING.md` | Reading | 302 | 285 | 1776 | 38 | 37 | 0 |
| `readings/GIMAI_V17_DEEP_READING.md` | Reading | 253 | 276 | 949 | 51 | 49 | 0 |
| `readings/GIMAI_V18_DEEP_READING.md` | Reading | 291 | 239 | 1465 | 27 | 26 | 0 |
| `reconstruction/GIMAI_MODEL_AKIKO.md` | Model | 526 | 399 | 1257 | 37 | 35 | 0 |
| `reconstruction/GIMAI_MODEL_SAKI.md` | Model | 765 | 626 | 2706 | 91 | 91 | 0 |
| `reconstruction/GIMAI_MODEL_TAICHI.md` | Model | 473 | 290 | 832 | 25 | 24 | 0 |
| `reconstruction/GIMAI_MODEL_YUTA.md` | Model | 776 | 644 | 2325 | 151 | 100 | 11 |
| `relationships/GIMAI_REL_AKIKO_TAICHI.md` | Ties | 272 | 322 | 758 | 61 | 57 | 1 |
| `relationships/GIMAI_REL_HOUSEHOLD.md` | Ties | 293 | 360 | 1520 | 93 | 87 | 0 |
| `relationships/GIMAI_REL_MAAYA_MARU.md` | Ties | 155 | 192 | 527 | 32 | 32 | 0 |
| `relationships/GIMAI_REL_OTHER_TIES.md` | Ties | 186 | 315 | 1901 | 87 | 87 | 0 |
| `relationships/GIMAI_REL_YUTA_SAKI.md` | Ties | 378 | 584 | 2337 | 78 | 78 | 0 |
| `specialists/GIMAI_SPECIALIST_JAPANESE_VOICE_AND_LINGUISTIC_CHARACTERIZATION.md` | Study | 384 | 562 | 1110 | 175 | 175 | 0 |
| `specialists/GIMAI_SPECIALIST_NARRATION_FOCALIZATION_AND_EPISTEMIC_ASYMMETRY.md` | Study | 223 | 292 | 860 | 70 | 68 | 1 |
| `specialists/GIMAI_SPECIALIST_NEGOTIATION_FAMILY_INTIMACY_AND_CARE.md` | Study | 264 | 374 | 1454 | 78 | 77 | 0 |
| `specialists/GIMAI_SPECIALIST_ORDINARY_LIFE_MATERIAL_CONDITIONS_AND_INSTITUTIONS.md` | Study | 266 | 429 | 1063 | 48 | 48 | 0 |
| `synthesis/GIMAI_SERIES_SYNTHESIS.md` | Synthesis | 269 | 413 | 1536 | 65 | 65 | 0 |
| `transactions/contributions/AD-S14/GIMAI_NOTES_AD_S14_P_A.md` | Notes | 132 | 46 | 48 | 28 | 27 | 0 |
| `transactions/contributions/AD-S14/GIMAI_NOTES_AD_S14_R_A.md` | Notes | 112 | 97 | 297 | 11 | 8 | 0 |
| `transactions/contributions/AD-S14/GIMAI_NOTES_AD_S14_R_B.md` | Notes | 231 | 137 | 252 | 27 | 13 | 2 |
| `transactions/contributions/AD-S14/GIMAI_NOTES_AD_S14_R_C.md` | Notes | 286 | 30 | 119 | 2 | 2 | 0 |
| `transactions/contributions/AD-S14/GIMAI_NOTES_AD_S14_S_CHAR.md` | Notes | 151 | 166 | 293 | 15 | 12 | 1 |
| `transactions/contributions/AD-S14/GIMAI_NOTES_AD_S14_S_NARR.md` | Notes | 195 | 181 | 1478 | 53 | 46 | 1 |
| `transactions/contributions/AD-S16/GIMAI_NOTES_AD_S16_P_A.md` | Notes | 83 | 53 | 68 | 20 | 16 | 2 |
| `transactions/contributions/AD-S16/GIMAI_NOTES_AD_S16_R_A.md` | Notes | 91 | 45 | 76 | 17 | 11 | 0 |
| `transactions/contributions/AD-S16/GIMAI_NOTES_AD_S16_R_B.md` | Notes | 202 | 65 | 64 | 2 | 2 | 0 |
| `transactions/contributions/AD_ESSAYS/GIMAI_NOTES_AD_ESSAYS_P_A.md` | Notes | 240 | 318 | 577 | 66 | 53 | 0 |
| `transactions/contributions/AD_ESSAYS/GIMAI_NOTES_AD_ESSAYS_R_A.md` | Notes | 307 | 178 | 336 | 132 | 125 | 0 |
| `transactions/contributions/AD_ESSAYS/GIMAI_NOTES_AD_ESSAYS_R_B.md` | Notes | 501 | 142 | 173 | 7 | 7 | 0 |
| `transactions/contributions/AD_ESSAYS/GIMAI_NOTES_AD_ESSAYS_R_C.md` | Notes | 301 | 84 | 98 | 13 | 13 | 0 |
| `transactions/contributions/AD_ESSAYS/GIMAI_NOTES_AD_ESSAYS_S_CHAR.md` | Notes | 300 | 503 | 1096 | 101 | 101 | 0 |
| `transactions/contributions/AD_ESSAYS/GIMAI_NOTES_AD_ESSAYS_S_NARR.md` | Notes | 324 | 345 | 629 | 140 | 120 | 0 |
| `transactions/contributions/GIMAI_CONTRIBUTIONS_INDEX.md` | Notes | 82 | 0 | 0 | 0 | 0 | 0 |
| `transactions/contributions/V01/GIMAI_NOTES_V01_P_A.md` | Notes | 210 | 125 | 368 | 86 | 67 | 0 |
| `transactions/contributions/V01/GIMAI_NOTES_V01_R_A.md` | Notes | 115 | 114 | 443 | 82 | 43 | 2 |
| `transactions/contributions/V01/GIMAI_NOTES_V01_R_B.md` | Notes | 255 | 161 | 485 | 158 | 34 | 0 |
| `transactions/contributions/V01/GIMAI_NOTES_V01_S_CHAR.md` | Notes | 180 | 205 | 511 | 57 | 49 | 3 |
| `transactions/contributions/V01/GIMAI_NOTES_V01_S_NARR.md` | Notes | 233 | 243 | 621 | 124 | 105 | 2 |
| `transactions/contributions/V02/GIMAI_NOTES_V02_P_A.md` | Notes | 145 | 109 | 267 | 45 | 32 | 0 |
| `transactions/contributions/V02/GIMAI_NOTES_V02_R_A.md` | Notes | 127 | 91 | 577 | 55 | 17 | 0 |
| `transactions/contributions/V02/GIMAI_NOTES_V02_R_B.md` | Notes | 421 | 166 | 507 | 221 | 18 | 2 |
| `transactions/contributions/V02/GIMAI_NOTES_V02_S_CHAR.md` | Notes | 193 | 194 | 494 | 52 | 40 | 2 |
| `transactions/contributions/V02/GIMAI_NOTES_V02_S_NARR.md` | Notes | 194 | 174 | 279 | 69 | 57 | 1 |
| `transactions/contributions/V03/GIMAI_NOTES_V03_P_A.md` | Notes | 146 | 117 | 295 | 91 | 52 | 2 |
| `transactions/contributions/V03/GIMAI_NOTES_V03_R_A.md` | Notes | 119 | 131 | 1029 | 69 | 43 | 0 |
| `transactions/contributions/V03/GIMAI_NOTES_V03_R_B.md` | Notes | 327 | 144 | 1034 | 33 | 9 | 0 |
| `transactions/contributions/V03/GIMAI_NOTES_V03_S_CHAR.md` | Notes | 238 | 209 | 503 | 40 | 34 | 0 |
| `transactions/contributions/V03/GIMAI_NOTES_V03_S_NARR.md` | Notes | 220 | 243 | 501 | 102 | 71 | 8 |
| `transactions/contributions/V04/GIMAI_NOTES_V04_P_A.md` | Notes | 155 | 144 | 497 | 94 | 51 | 2 |
| `transactions/contributions/V04/GIMAI_NOTES_V04_R_A.md` | Notes | 127 | 121 | 972 | 49 | 23 | 3 |
| `transactions/contributions/V04/GIMAI_NOTES_V04_R_B.md` | Notes | 368 | 260 | 1218 | 87 | 32 | 1 |
| `transactions/contributions/V04/GIMAI_NOTES_V04_S_CHAR.md` | Notes | 178 | 207 | 533 | 35 | 29 | 1 |
| `transactions/contributions/V04/GIMAI_NOTES_V04_S_NARR.md` | Notes | 266 | 189 | 396 | 103 | 78 | 0 |
| `transactions/contributions/V05/GIMAI_NOTES_V05_P_A.md` | Notes | 140 | 121 | 425 | 62 | 33 | 0 |
| `transactions/contributions/V05/GIMAI_NOTES_V05_R_A.md` | Notes | 113 | 156 | 446 | 58 | 33 | 1 |
| `transactions/contributions/V05/GIMAI_NOTES_V05_R_B.md` | Notes | 578 | 332 | 625 | 240 | 52 | 1 |
| `transactions/contributions/V05/GIMAI_NOTES_V05_S_CHAR.md` | Notes | 181 | 205 | 432 | 70 | 40 | 2 |
| `transactions/contributions/V05/GIMAI_NOTES_V05_S_NARR.md` | Notes | 193 | 291 | 583 | 113 | 96 | 5 |
| `transactions/contributions/V06/GIMAI_NOTES_V06_P_A.md` | Notes | 156 | 106 | 330 | 82 | 41 | 0 |
| `transactions/contributions/V06/GIMAI_NOTES_V06_R_A.md` | Notes | 183 | 178 | 951 | 84 | 35 | 0 |
| `transactions/contributions/V06/GIMAI_NOTES_V06_R_B.md` | Notes | 452 | 369 | 1339 | 291 | 44 | 1 |
| `transactions/contributions/V06/GIMAI_NOTES_V06_S_CHAR.md` | Notes | 220 | 225 | 610 | 47 | 39 | 1 |
| `transactions/contributions/V06/GIMAI_NOTES_V06_S_NARR.md` | Notes | 193 | 187 | 384 | 114 | 93 | 4 |
| `transactions/contributions/V07/GIMAI_NOTES_V07_P_A.md` | Notes | 235 | 96 | 2325 | 29 | 21 | 0 |
| `transactions/contributions/V07/GIMAI_NOTES_V07_R_A.md` | Notes | 180 | 171 | 466 | 64 | 53 | 0 |
| `transactions/contributions/V07/GIMAI_NOTES_V07_R_B.md` | Notes | 259 | 204 | 861 | 15 | 14 | 0 |
| `transactions/contributions/V07/GIMAI_NOTES_V07_R_C.md` | Notes | 805 | 62 | 155 | 0 | 0 | 0 |
| `transactions/contributions/V07/GIMAI_NOTES_V07_S_CHAR.md` | Notes | 258 | 262 | 691 | 65 | 49 | 0 |
| `transactions/contributions/V07/GIMAI_NOTES_V07_S_NARR.md` | Notes | 307 | 223 | 377 | 155 | 117 | 5 |
| `transactions/contributions/V08/GIMAI_NOTES_V08_P_A.md` | Notes | 209 | 129 | 289 | 38 | 24 | 3 |
| `transactions/contributions/V08/GIMAI_NOTES_V08_R_A.md` | Notes | 157 | 198 | 445 | 31 | 28 | 1 |
| `transactions/contributions/V08/GIMAI_NOTES_V08_R_B.md` | Notes | 258 | 184 | 597 | 20 | 15 | 0 |
| `transactions/contributions/V08/GIMAI_NOTES_V08_R_C.md` | Notes | 513 | 28 | 66 | 9 | 5 | 1 |
| `transactions/contributions/V08/GIMAI_NOTES_V08_S_CHAR.md` | Notes | 244 | 287 | 913 | 39 | 35 | 0 |
| `transactions/contributions/V08/GIMAI_NOTES_V08_S_NARR.md` | Notes | 316 | 233 | 447 | 172 | 110 | 7 |
| `transactions/contributions/V09/GIMAI_NOTES_V09_P_A.md` | Notes | 190 | 116 | 263 | 32 | 21 | 2 |
| `transactions/contributions/V09/GIMAI_NOTES_V09_R_A.md` | Notes | 203 | 207 | 1704 | 53 | 50 | 1 |
| `transactions/contributions/V09/GIMAI_NOTES_V09_R_B.md` | Notes | 301 | 307 | 901 | 18 | 16 | 0 |
| `transactions/contributions/V09/GIMAI_NOTES_V09_R_C.md` | Notes | 559 | 65 | 101 | 1 | 1 | 0 |
| `transactions/contributions/V09/GIMAI_NOTES_V09_S_CHAR.md` | Notes | 207 | 268 | 740 | 21 | 21 | 0 |
| `transactions/contributions/V09/GIMAI_NOTES_V09_S_NARR.md` | Notes | 308 | 281 | 518 | 80 | 76 | 2 |
| `transactions/contributions/V10/GIMAI_NOTES_V10_P_A.md` | Notes | 185 | 102 | 191 | 29 | 23 | 1 |
| `transactions/contributions/V10/GIMAI_NOTES_V10_R_A.md` | Notes | 144 | 146 | 1203 | 20 | 20 | 0 |
| `transactions/contributions/V10/GIMAI_NOTES_V10_R_B.md` | Notes | 238 | 122 | 1037 | 17 | 14 | 0 |
| `transactions/contributions/V10/GIMAI_NOTES_V10_R_C.md` | Notes | 321 | 37 | 71 | 3 | 1 | 0 |
| `transactions/contributions/V10/GIMAI_NOTES_V10_S_CHAR.md` | Notes | 234 | 285 | 864 | 37 | 37 | 0 |
| `transactions/contributions/V10/GIMAI_NOTES_V10_S_NARR.md` | Notes | 287 | 262 | 762 | 65 | 56 | 1 |
| `transactions/contributions/V11/GIMAI_NOTES_V11_P_A.md` | Notes | 224 | 183 | 544 | 41 | 35 | 0 |
| `transactions/contributions/V11/GIMAI_NOTES_V11_R_A.md` | Notes | 167 | 172 | 721 | 60 | 50 | 0 |
| `transactions/contributions/V11/GIMAI_NOTES_V11_R_B.md` | Notes | 230 | 226 | 981 | 25 | 23 | 0 |
| `transactions/contributions/V11/GIMAI_NOTES_V11_R_C.md` | Notes | 318 | 40 | 79 | 14 | 8 | 1 |
| `transactions/contributions/V11/GIMAI_NOTES_V11_S_CHAR.md` | Notes | 276 | 332 | 894 | 39 | 39 | 0 |
| `transactions/contributions/V11/GIMAI_NOTES_V11_S_NARR.md` | Notes | 326 | 358 | 986 | 60 | 54 | 0 |
| `transactions/contributions/V12/GIMAI_NOTES_V12_P_A.md` | Notes | 271 | 124 | 498 | 47 | 41 | 1 |
| `transactions/contributions/V12/GIMAI_NOTES_V12_R_A.md` | Notes | 175 | 175 | 1529 | 24 | 24 | 0 |
| `transactions/contributions/V12/GIMAI_NOTES_V12_R_B.md` | Notes | 285 | 175 | 937 | 45 | 38 | 2 |
| `transactions/contributions/V12/GIMAI_NOTES_V12_R_C.md` | Notes | 484 | 76 | 180 | 1 | 0 | 0 |
| `transactions/contributions/V12/GIMAI_NOTES_V12_S_CHAR.md` | Notes | 235 | 311 | 839 | 46 | 40 | 1 |
| `transactions/contributions/V12/GIMAI_NOTES_V12_S_NARR.md` | Notes | 246 | 250 | 445 | 36 | 35 | 0 |
| `transactions/contributions/V13/GIMAI_NOTES_V13_P_A.md` | Notes | 241 | 183 | 349 | 49 | 40 | 2 |
| `transactions/contributions/V13/GIMAI_NOTES_V13_R_A.md` | Notes | 163 | 185 | 574 | 21 | 20 | 0 |
| `transactions/contributions/V13/GIMAI_NOTES_V13_R_B.md` | Notes | 745 | 269 | 678 | 16 | 9 | 0 |
| `transactions/contributions/V13/GIMAI_NOTES_V13_R_C.md` | Notes | 392 | 46 | 192 | 9 | 5 | 0 |
| `transactions/contributions/V13/GIMAI_NOTES_V13_S_CHAR.md` | Notes | 231 | 287 | 921 | 19 | 19 | 0 |
| `transactions/contributions/V13/GIMAI_NOTES_V13_S_NARR.md` | Notes | 301 | 316 | 820 | 63 | 60 | 0 |
| `transactions/contributions/V14/GIMAI_NOTES_V14_P_A.md` | Notes | 246 | 174 | 517 | 31 | 30 | 0 |
| `transactions/contributions/V14/GIMAI_NOTES_V14_R_A.md` | Notes | 183 | 163 | 413 | 29 | 29 | 0 |
| `transactions/contributions/V14/GIMAI_NOTES_V14_R_B.md` | Notes | 948 | 254 | 684 | 19 | 15 | 0 |
| `transactions/contributions/V14/GIMAI_NOTES_V14_R_C.md` | Notes | 315 | 156 | 380 | 1 | 1 | 0 |
| `transactions/contributions/V14/GIMAI_NOTES_V14_S_CHAR.md` | Notes | 232 | 273 | 549 | 58 | 53 | 0 |
| `transactions/contributions/V14/GIMAI_NOTES_V14_S_NARR.md` | Notes | 343 | 261 | 585 | 71 | 66 | 0 |
| `transactions/contributions/V15/GIMAI_NOTES_V15_P_A.md` | Notes | 174 | 126 | 370 | 25 | 24 | 0 |
| `transactions/contributions/V15/GIMAI_NOTES_V15_R_A.md` | Notes | 194 | 149 | 982 | 32 | 27 | 0 |
| `transactions/contributions/V15/GIMAI_NOTES_V15_R_B.md` | Notes | 798 | 252 | 632 | 41 | 39 | 0 |
| `transactions/contributions/V15/GIMAI_NOTES_V15_R_C.md` | Notes | 177 | 27 | 71 | 0 | 0 | 0 |
| `transactions/contributions/V15/GIMAI_NOTES_V15_S_CHAR.md` | Notes | 227 | 245 | 662 | 47 | 46 | 0 |
| `transactions/contributions/V15/GIMAI_NOTES_V15_S_NARR.md` | Notes | 236 | 257 | 748 | 83 | 69 | 1 |
| `transactions/contributions/V16/GIMAI_NOTES_V16_P_A.md` | Notes | 188 | 184 | 594 | 21 | 20 | 0 |
| `transactions/contributions/V16/GIMAI_NOTES_V16_R_A.md` | Notes | 190 | 196 | 596 | 47 | 46 | 0 |
| `transactions/contributions/V16/GIMAI_NOTES_V16_R_B.md` | Notes | 658 | 242 | 605 | 21 | 21 | 0 |
| `transactions/contributions/V16/GIMAI_NOTES_V16_R_C.md` | Notes | 554 | 121 | 205 | 7 | 7 | 0 |
| `transactions/contributions/V16/GIMAI_NOTES_V16_S_CHAR.md` | Notes | 229 | 278 | 675 | 65 | 61 | 1 |
| `transactions/contributions/V16/GIMAI_NOTES_V16_S_NARR.md` | Notes | 298 | 298 | 643 | 105 | 100 | 2 |
| `transactions/contributions/V17/GIMAI_NOTES_V17_P_A.md` | Notes | 236 | 258 | 1006 | 30 | 29 | 0 |
| `transactions/contributions/V17/GIMAI_NOTES_V17_R_A.md` | Notes | 224 | 250 | 1555 | 45 | 43 | 0 |
| `transactions/contributions/V17/GIMAI_NOTES_V17_R_B.md` | Notes | 462 | 179 | 717 | 53 | 12 | 0 |
| `transactions/contributions/V17/GIMAI_NOTES_V17_R_C.md` | Notes | 453 | 111 | 229 | 20 | 12 | 0 |
| `transactions/contributions/V17/GIMAI_NOTES_V17_S_CHAR.md` | Notes | 251 | 306 | 1706 | 28 | 28 | 0 |
| `transactions/contributions/V17/GIMAI_NOTES_V17_S_NARR.md` | Notes | 256 | 297 | 582 | 88 | 77 | 2 |
| `transactions/contributions/V18/GIMAI_NOTES_V18_P_A.md` | Notes | 235 | 207 | 616 | 21 | 19 | 0 |
| `transactions/contributions/V18/GIMAI_NOTES_V18_R_A.md` | Notes | 224 | 218 | 1446 | 40 | 39 | 0 |
| `transactions/contributions/V18/GIMAI_NOTES_V18_R_B.md` | Notes | 580 | 233 | 484 | 20 | 19 | 0 |
| `transactions/contributions/V18/GIMAI_NOTES_V18_R_C.md` | Notes | 242 | 39 | 51 | 0 | 0 | 0 |
| `transactions/contributions/V18/GIMAI_NOTES_V18_S_CHAR.md` | Notes | 243 | 289 | 840 | 75 | 75 | 0 |
| `transactions/contributions/V18/GIMAI_NOTES_V18_S_NARR.md` | Notes | 322 | 310 | 2920 | 129 | 112 | 0 |
| `transactions/GIMAI_CHECKPOINT_V12.md` | Checkpoint | 358 | 85 | 415 | 28 | 27 | 0 |
| `transactions/GIMAI_CHECKPOINT_V18.md` | Checkpoint | 326 | 84 | 827 | 15 | 15 | 0 |
| `transactions/GIMAI_SYN_REVIEW_PHASE_I.md` | Review | 98 | 17 | 74 | 0 | 0 | 0 |
| `transactions/GIMAI_SYN_REVIEW_PHASE_II.md` | Review | 112 | 42 | 231 | 1 | 1 | 0 |
| `transactions/GIMAI_SYN_REVIEW_PHASE_III.md` | Review | 167 | 61 | 432 | 1 | 1 | 0 |
| `transactions/GIMAI_SYN_REVIEW_PHASE_IV.md` | Review | 107 | 39 | 120 | 0 | 0 | 0 |
| `transactions/GIMAI_SYN_REVIEW_PHASE_V.md` | Review | 82 | 14 | 193 | 0 | 0 | 0 |
| `transactions/GIMAI_SYN_REVIEW_PHASE_VI.md` | Review | 76 | 19 | 79 | 0 | 0 | 0 |
| `transactions/GIMAI_SYNTHESIS_RUN_01.md` | Control | 84 | 0 | 0 | 0 | 0 | 0 |
| `transactions/GIMAI_TX_V01.md` | Record | 276 | 288 | 774 | 62 | 31 | 0 |
| `transactions/GIMAI_TX_V02.md` | Record | 409 | 372 | 938 | 84 | 15 | 0 |
| `transactions/GIMAI_TX_V03.md` | Record | 429 | 426 | 1334 | 58 | 26 | 4 |
| `transactions/GIMAI_TX_V04.md` | Record | 425 | 348 | 1199 | 102 | 39 | 0 |
| `transactions/GIMAI_TX_V05.md` | Record | 457 | 377 | 781 | 100 | 44 | 0 |
| `transactions/GIMAI_TX_V06.md` | Record | 449 | 374 | 1201 | 111 | 52 | 2 |
| `transactions/GIMAI_TX_V07.md` | Record | 486 | 408 | 1112 | 123 | 9 | 1 |
| `transactions/GIMAI_TX_V08.md` | Record | 828 | 700 | 2590 | 184 | 68 | 4 |
| `transactions/GIMAI_TX_V09.md` | Record | 445 | 334 | 1893 | 16 | 7 | 0 |
| `transactions/GIMAI_TX_V10.md` | Record | 529 | 407 | 1631 | 14 | 2 | 0 |
| `transactions/GIMAI_TX_V11.md` | Record | 555 | 372 | 1419 | 17 | 7 | 1 |
| `transactions/GIMAI_TX_V12.md` | Record | 690 | 511 | 1755 | 83 | 77 | 0 |
| `transactions/GIMAI_TX_V13.md` | Record | 789 | 752 | 1300 | 102 | 58 | 0 |
| `transactions/GIMAI_TX_V14.md` | Record | 601 | 497 | 1190 | 16 | 16 | 0 |
| `transactions/GIMAI_TX_V15.md` | Record | 570 | 464 | 1231 | 33 | 28 | 0 |
| `transactions/GIMAI_TX_V16.md` | Record | 681 | 568 | 2664 | 27 | 23 | 0 |
| `transactions/GIMAI_TX_V17.md` | Record | 645 | 511 | 2164 | 52 | 33 | 0 |
| `transactions/GIMAI_TX_V18.md` | Record | 819 | 649 | 1873 | 83 | 80 | 0 |
| **Total** | 210 | 70417 | 68448 | 217390 | 14087 | 10446 | 231 |

## Forecast continuity

The Git history of the register through the evidence snapshot was walked in order. Below, first and last identify the introduction and the last change of the result cell, respectively. A later refinement can postdate the decision. The final column records changes to the counting conditions and to results already decided, including qualification without reversal. Every ID here and all five substantive cells agree with the takeover head. No proposed but unfrozen number has been supplied. Labels compress the original terms, including weak hits. Credit remains as assessed in the dated record. See the audit for limitations, interpretations and direct checks.

| GF | From | First commit | Last result commit | Recorded | Later changes |
|---|---|---|---|---|---|
| GF-001 | V01 | `71ab10376048ae62bb85ec84681812e91fd27fdb` | `18bedc216620ea27413e6f1df2f196f596417c64` | Hit | — |
| GF-002 | V01 | `71ab10376048ae62bb85ec84681812e91fd27fdb` | `18bedc216620ea27413e6f1df2f196f596417c64` | Hit | — |
| GF-003 | V01 | `71ab10376048ae62bb85ec84681812e91fd27fdb` | `18bedc216620ea27413e6f1df2f196f596417c64` | Hit | — |
| GF-004 | V01 | `71ab10376048ae62bb85ec84681812e91fd27fdb` | `18bedc216620ea27413e6f1df2f196f596417c64` | Hit | — |
| GF-005 | V01 | `71ab10376048ae62bb85ec84681812e91fd27fdb` | `1cbce8f4030968a4f5d7a01d53a8147f4d25997f` | Hit | — |
| GF-006 | V01 | `71ab10376048ae62bb85ec84681812e91fd27fdb` | `1cbce8f4030968a4f5d7a01d53a8147f4d25997f` | Hit | — |
| GF-007 | V01 | `71ab10376048ae62bb85ec84681812e91fd27fdb` | `87df9b05cea7a562b9fcf2489490f800d97f34fb` | Miss | — |
| GF-008 | V01 | `71ab10376048ae62bb85ec84681812e91fd27fdb` | `18bedc216620ea27413e6f1df2f196f596417c64` | Hit | — |
| GF-009 | V02 | `18bedc216620ea27413e6f1df2f196f596417c64` | `1fe2cfa53c94cf2317fd0527f12dcabdaa3aef0c` | Hit | Result `87df9b05ce`, Result `1fe2cfa53c` |
| GF-010 | V02 | `18bedc216620ea27413e6f1df2f196f596417c64` | `1cbce8f4030968a4f5d7a01d53a8147f4d25997f` | Hit | — |
| GF-011 | V02 | `18bedc216620ea27413e6f1df2f196f596417c64` | `1cbce8f4030968a4f5d7a01d53a8147f4d25997f` | Miss | — |
| GF-012 | V02 | `18bedc216620ea27413e6f1df2f196f596417c64` | `87df9b05cea7a562b9fcf2489490f800d97f34fb` | Hit | — |
| GF-013 | V02 | `18bedc216620ea27413e6f1df2f196f596417c64` | `1cbce8f4030968a4f5d7a01d53a8147f4d25997f` | Miss | — |
| GF-014 | V02 | `18bedc216620ea27413e6f1df2f196f596417c64` | `1cbce8f4030968a4f5d7a01d53a8147f4d25997f` | Miss | — |
| GF-015 | V03 | `1cbce8f4030968a4f5d7a01d53a8147f4d25997f` | `87df9b05cea7a562b9fcf2489490f800d97f34fb` | Hit | — |
| GF-016 | V03 | `1cbce8f4030968a4f5d7a01d53a8147f4d25997f` | `87df9b05cea7a562b9fcf2489490f800d97f34fb` | Hit | — |
| GF-017 | V03 | `1cbce8f4030968a4f5d7a01d53a8147f4d25997f` | `87df9b05cea7a562b9fcf2489490f800d97f34fb` | Hit | — |
| GF-018 | V03 | `1cbce8f4030968a4f5d7a01d53a8147f4d25997f` | `7166edfc58210a172982a9bea214916e01547244` | Miss | Result `7166edfc58` |
| GF-019 | V03 | `1cbce8f4030968a4f5d7a01d53a8147f4d25997f` | `87df9b05cea7a562b9fcf2489490f800d97f34fb` | Hit | — |
| GF-020 | V03 | `1cbce8f4030968a4f5d7a01d53a8147f4d25997f` | `7166edfc58210a172982a9bea214916e01547244` | Hit | Result `7166edfc58` |
| GF-021 | V04 | `87df9b05cea7a562b9fcf2489490f800d97f34fb` | `7166edfc58210a172982a9bea214916e01547244` | Hit | — |
| GF-022 | V04 | `87df9b05cea7a562b9fcf2489490f800d97f34fb` | `7166edfc58210a172982a9bea214916e01547244` | Hit | — |
| GF-023 | V04 | `87df9b05cea7a562b9fcf2489490f800d97f34fb` | `7166edfc58210a172982a9bea214916e01547244` | Hit | — |
| GF-024 | V04 | `87df9b05cea7a562b9fcf2489490f800d97f34fb` | `7166edfc58210a172982a9bea214916e01547244` | Unscored | — |
| GF-025 | V04 | `87df9b05cea7a562b9fcf2489490f800d97f34fb` | `7166edfc58210a172982a9bea214916e01547244` | Hit | — |
| GF-026 | V04 | `87df9b05cea7a562b9fcf2489490f800d97f34fb` | `2e04f20d38e355267d0210079af0d99ed07a7be8` | Miss | Result `2e04f20d38` |
| GF-027 | V05 | `7166edfc58210a172982a9bea214916e01547244` | `2e04f20d38e355267d0210079af0d99ed07a7be8` | Unscored | — |
| GF-028 | V05 | `7166edfc58210a172982a9bea214916e01547244` | `2e04f20d38e355267d0210079af0d99ed07a7be8` | Miss | — |
| GF-029 | V05 | `7166edfc58210a172982a9bea214916e01547244` | `2e04f20d38e355267d0210079af0d99ed07a7be8` | Hit | — |
| GF-030 | V05 | `7166edfc58210a172982a9bea214916e01547244` | `2e04f20d38e355267d0210079af0d99ed07a7be8` | Unscored | — |
| GF-031 | V05 | `7166edfc58210a172982a9bea214916e01547244` | `1fe2cfa53c94cf2317fd0527f12dcabdaa3aef0c` | Hit | Result `1fe2cfa53c` |
| GF-032 | V05 | `7166edfc58210a172982a9bea214916e01547244` | `2e04f20d38e355267d0210079af0d99ed07a7be8` | Unscored | — |
| GF-033 | V06 | `2e04f20d38e355267d0210079af0d99ed07a7be8` | `d0afb5ef39d6b04a76b9da7df70c23cd0f0e7aac` | Unscored | — |
| GF-034 | V06 | `2e04f20d38e355267d0210079af0d99ed07a7be8` | `d0afb5ef39d6b04a76b9da7df70c23cd0f0e7aac` | Hit | — |
| GF-035 | V06 | `2e04f20d38e355267d0210079af0d99ed07a7be8` | `d0afb5ef39d6b04a76b9da7df70c23cd0f0e7aac` | Unscored | — |
| GF-036 | V06 | `2e04f20d38e355267d0210079af0d99ed07a7be8` | `d0afb5ef39d6b04a76b9da7df70c23cd0f0e7aac` | Unscored | — |
| GF-037 | V06 | `2e04f20d38e355267d0210079af0d99ed07a7be8` | `d0afb5ef39d6b04a76b9da7df70c23cd0f0e7aac` | Unscored | — |
| GF-038 | V06 | `2e04f20d38e355267d0210079af0d99ed07a7be8` | `d0afb5ef39d6b04a76b9da7df70c23cd0f0e7aac` | Hit | — |
| GF-039 | V07 | `d0afb5ef39d6b04a76b9da7df70c23cd0f0e7aac` | `8dafccdedb09fd52f46c8129312eb7aaf9d9b9fe` | Hit | — |
| GF-040 | V07 | `d0afb5ef39d6b04a76b9da7df70c23cd0f0e7aac` | `82105b2096dfe5c0daabfc9e140af339e2b040d8` | Miss | Result `82105b2096` |
| GF-041 | V07 | `d0afb5ef39d6b04a76b9da7df70c23cd0f0e7aac` | `8dafccdedb09fd52f46c8129312eb7aaf9d9b9fe` | Hit | — |
| GF-042 | V07 | `d0afb5ef39d6b04a76b9da7df70c23cd0f0e7aac` | `8dafccdedb09fd52f46c8129312eb7aaf9d9b9fe` | Unscored | — |
| GF-043 | V08 | `8dafccdedb09fd52f46c8129312eb7aaf9d9b9fe` | `e98a088aa31b49ff076efa8489981a483f230b81` | Unscored | — |
| GF-044 | V08 | `8dafccdedb09fd52f46c8129312eb7aaf9d9b9fe` | `34f017e3311da1d43c55c3836560fed44e38e1bc` | Hit | — |
| GF-045 | V08 | `8dafccdedb09fd52f46c8129312eb7aaf9d9b9fe` | `34f017e3311da1d43c55c3836560fed44e38e1bc` | Hit | — |
| GF-046 | V08 | `8dafccdedb09fd52f46c8129312eb7aaf9d9b9fe` | `e98a088aa31b49ff076efa8489981a483f230b81` | Unscored | — |
| GF-047 | V09 | `34f017e3311da1d43c55c3836560fed44e38e1bc` | `e98a088aa31b49ff076efa8489981a483f230b81` | Unscored | — |
| GF-048 | V09 | `34f017e3311da1d43c55c3836560fed44e38e1bc` | `e98a088aa31b49ff076efa8489981a483f230b81` | Hit | — |
| GF-049 | V10 | `e98a088aa31b49ff076efa8489981a483f230b81` | `4dc63cfd272e6a816ed41e08d06af718f10b4304` | Miss | — |
| GF-050 | V10 | `e98a088aa31b49ff076efa8489981a483f230b81` | `8036681ef400e6df90c5dcbdf0b714c815b3e8b5` | Unscored | Rule `e493a56eb5`, Rule `4dc63cfd27` |
| GF-051 | V10 | `e98a088aa31b49ff076efa8489981a483f230b81` | `4dc63cfd272e6a816ed41e08d06af718f10b4304` | Miss | — |
| GF-052 | V11 | `e493a56eb5798c65549d0b62e50f1e7f143022dd` | `8036681ef400e6df90c5dcbdf0b714c815b3e8b5` | Miss | — |
| GF-053 | V11 | `e493a56eb5798c65549d0b62e50f1e7f143022dd` | `8036681ef400e6df90c5dcbdf0b714c815b3e8b5` | Miss | Rule `4dc63cfd27` |
| GF-054 | V11 | `e493a56eb5798c65549d0b62e50f1e7f143022dd` | `8036681ef400e6df90c5dcbdf0b714c815b3e8b5` | Unscored | — |
| GF-056 | V12 | `4dc63cfd272e6a816ed41e08d06af718f10b4304` | `af8952ca8bd56f3debf33347e3355328f8bb8889` | Miss | — |
| GF-057 | V12 | `4dc63cfd272e6a816ed41e08d06af718f10b4304` | `8036681ef400e6df90c5dcbdf0b714c815b3e8b5` | Hit | — |
| GF-065 | V16 | `a03cd4de60701e73ac612a0ae44929941fd32df2` | `6b5283f556805a854cb3bb7485d3e4568d3c33a5` | Miss | — |
| GF-066 | V17 | `7c0dc3629e46bc903025c540626ccd87a4f69e15` | `6b5283f556805a854cb3bb7485d3e4568d3c33a5` | Hit | — |
