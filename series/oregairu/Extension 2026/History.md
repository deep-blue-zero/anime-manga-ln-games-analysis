---
series: OREGAIRU
artifact_type: audit_history
scope: Phase 8.5, eleven main operational files and the shared everyday ledger
generation: V2-extension-1
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
---

# Which version was actually tested?

The eight-model gate describes a precise version of the first eight files. The seven supporting studies and three further models belong to later changes. The prose of the original audit records repairs and a static exercise. A hash can identify the files that accompany that record. It cannot establish when a reviewer first saw any given change or that the reviewer regenerated every example from the fixed files.

This record reconstructs the lineage independently from repository objects. [Admission](Admission.md) governs the freeze. [Everyday](Everyday.md) and [Choices](Choices.md) contain the new tests of the ordinary-life evidence. The historical judgment, its present evidentiary force and new empirical results have separate owners.

## Historical snapshots

R numbers here are commit keys local to this table. The keys identify observations at selected revisions, without presuming that two successive keys are adjacent commits.

| Key | Git commit | Function |
|---|---|---|
| R0 | `cfddecb9b5b05ce7b5b25060673ed2e77639da6c` | Integrated starting files |
| R1 | `122dc19ebe66d5ea0288eae8cc18ef67bbdb07ed` | Discovery and routing edits |
| R2 | `bcdd9d97b064e836970bd09a32815b796ea897da` | Original suite audit and corrections |
| R3 | `be09809628ea216a56e766b73fb2acedada1a638` | Priority supporting expansion |
| R4 | `548ba5cb92a4374f0f387a95b6d421e6335b7839` | Secondary studies and release preparation |
| R5 | `5d3c740092dc142234d8617b5c2e729e03d6697f` | Main integration of #189 |
| R6 | `8867d1711fdb0856e18a7e1604ebb5762f05e756` | Final descriptor source |
| R7 | `30aa05eecb4860c7f83f95fa8c6d0ce415db7dd7` | Main integration of #195 |
| R8 | `ba3cbceb12dc9b508743416079d48dbbfe46133e` | Starting main for the present project |

Each line below gives the first occurrence of that byte sequence among these observations. Each entry persists until the next line for the same file or the end of the series. The model keys expand to `OREGAIRU_V2_CHAR_{KEY}_RECONSTRUCTION_MODEL.md`. ELP means the everyday-life ledger, suite means the Phase 8.5 reconstruction suite audit and index means completion and expansion status. Counts are physical lines under UTF-8 decoding with splitlines, including blanks. Old and new numbers count lines touched in the transition from the preceding observed version of that file using sequence alignment without the popular-line shortcut. They include metadata and make no claim about how many rules changed. Digests are SHA-256 of Git blob contents. The checked working files at R8 scope also match all 14 final byte sequences.

| File | First | Revision or version | Lines | Old / new | SHA-256 |
|---|---|---|---:|---:|---|
| HACHIMAN | R0 | `1.1_everyday_life_augmentation` | 2074 | — | `358fec2951f27c6b08fa5d24c2b950622791d30d19c1277a4251bbf176cb337b` |
| HACHIMAN | R1 | `1.1_everyday_life_augmentation` | 2076 | 1 / 3 | `3b0a7fecf4751afcb24bda80099cbd2c38a9c38c500ad13ae1f51de9b2d471fd` |
| HACHIMAN | R2 | `1.2_phase8_5_suite_audit_corrections` | 2087 | 6 / 17 | `c3d33b5c8cbe38daab83652dd9c91874f765b96bb18da81f117193a05de45a24` |
| HARUNO | R0 | `1.0_primary_plus_everyday_life` | 1399 | — | `e45f684be0533216db1777273b1281fd720cd69697c56b0fb6a8a7f0a58fa500` |
| HARUNO | R1 | `1.0_primary_plus_everyday_life` | 1401 | 1 / 3 | `f63b8396e1bdd959a089fdf8a1c77c7980c8f381bc8a5a2a5f930138c5366056` |
| HARUNO | R2 | `1.1_phase8_5_audit_corrections` | 1408 | 8 / 15 | `667dad6612c466df928e81693fe9140d2fbef9d8fc96ba00dc929ec68a79d44b` |
| HAYAMA | R0 | `1.0_primary_plus_everyday_life` | 1396 | — | `233ad72a888f98bae25f1afa2c80fec6a832d6659790c7c5246bbd35908717cb` |
| HAYAMA | R1 | `1.0_primary_plus_everyday_life` | 1398 | 0 / 2 | `cbba55b20658147e72247b9ba381018cf6aca957f1edba48070f4daddf14fc4a` |
| HAYAMA | R2 | `1.0_primary_plus_everyday_life` | 1399 | 0 / 1 | `dcad2498d797b6338406d8e8e9b9bc9e265cca5c77bf64a92f06f50fade310a3` |
| HIRATSUKA | R0 | `1.0_primary_plus_everyday_life` | 1274 | — | `336475e3566a9ae45339cf9f50d984ba681509a48ea9fe09ebbbb7f1cedf1318` |
| HIRATSUKA | R1 | `1.0_primary_plus_everyday_life` | 1276 | 1 / 3 | `8e8978bbfa991d26cd9e3f353e84efed8f98d1dd794853723401a25a49576775` |
| HIRATSUKA | R2 | `1.1_phase8_5_audit_corrections` | 1283 | 2 / 9 | `32a6261bd3bbfb1c31b1f82daeab45d89dbdc559efc57568a4a5105950fd1065` |
| IROHA | R0 | `1.0_primary_plus_everyday_life` | 2419 | — | `da29530d742d63b9b4b0a7fa13ffbde9a444c6d37033a8894d543c0eb7217f47` |
| IROHA | R1 | `1.0_primary_plus_everyday_life` | 2421 | 1 / 3 | `aaf5cd9ed72b05c67e9b751270422f15c055f1acf6ddcff59ab5265a75b3f88b` |
| IROHA | R2 | `1.1_phase8_5_suite_audit` | 2445 | 30 / 54 | `1764ed29f9eb97bae9881f40c5c1456e524eb3779dee341bd0d08a77328b23f1` |
| KOMACHI | R0 | `1.0_primary_plus_everyday_life` | 1495 | — | `4733c3b43da56ce0e96c25af0db345f8c07371c6957bb52215567dc922823650` |
| KOMACHI | R1 | `1.0_primary_plus_everyday_life` | 1497 | 1 / 3 | `783c8b399edafc35d0c5625786ea74689b0887bf7f635f632c708d314524a3ff` |
| KOMACHI | R2 | `1.1_phase8_5_audit_corrections` | 1504 | 4 / 11 | `a5cef2f9a4863960ae9d014205aa79508cbd6b11b64d6bc82112f01fe164571a` |
| MIURA | R3 | `1.0` | 251 | — | `043e63ad9d73dd4c6287150134b83db6358b874108fff85b7955f1c6286818e6` |
| TOTSUKA | R3 | `1.0_bounded_mainline` | 317 | — | `777af4ae90beb2aeaa1a410abff98ab12854b16e16723c1778d79ccb15a4b373` |
| YUI | R0 | `1.1_everyday_life_augmentation` | 2231 | — | `93e224e697a71ed3258cadf7478cda38dc16709a6bfa314c74d09409c1208281` |
| YUI | R1 | `1.1_everyday_life_augmentation` | 2233 | 1 / 3 | `ce5b5d4f892c9354716e0dc7a763b7d4536f2f12877e7d415424958c4229e8d5` |
| YUI | R2 | `1.2_phase8_5_suite_audit` | 2252 | 4 / 23 | `01b22d3d98540ace8234549d0d71eed4a8459bfc5c17f9f41b0e6ed5bb8f6394` |
| YUKINO | R0 | `1.1_everyday_life_augmentation` | 2129 | — | `cfef752e48020887b754c82f1a76849935d60bfe01e17b8afa59449e941a46d1` |
| YUKINO | R1 | `1.1_everyday_life_augmentation` | 2131 | 1 / 3 | `3f1c9b0122be521d01995f600911e665643f26d06b99ce563d8371c828703eb8` |
| YUKINO | R2 | `1.2_phase8_5_suite_audit_corrections` | 2143 | 6 / 18 | `4b90d6ae3fba0237c32eeab127aed440ac62722959f332f0fc2342622630322c` |
| ZAIMOKUZA | R3 | `1.0` | 265 | — | `40766b1878206ca6aba0171b604d1ed0e62a7c168a9b128a487905b986a32223` |
| ELP | R0 | — | 1217 | — | `15f36257bbc676a41749ed47839c600c52e275d6cfdc7e010a394268558b6920` |
| ELP | R2 | — | 1223 | 45 / 51 | `dead76eca60db542b608867cd2bb335083cce910f01d3dddbc249081791280d2` |
| ELP | R3 | — | 1358 | 5 / 140 | `2080565f862808ff121e8202e9b588bb4634ee99cf06246f666caa74ff980e70` |
| ELP | R4 | — | 1360 | 0 / 2 | `6ab7c1549bf81dd78f063b291a8c20506fcad923ab1c2abd3d120e0f31cacf64` |
| suite | R2 | — | 543 | — | `32d090a11881f48fdedb004bc568d3acbfa3e4a62bbfc0a45c7a38d7924b8162` |
| index | R1 | — | 68 | — | `9b58e210b50f86b43e572fdbb62c7f02018b83c857acd871158a982f9f53b50f` |
| index | R2 | — | 82 | 4 / 18 | `311c6e5bdb8d413f29c1ff869bbd479103dd4105fdc4848a70b6b0ce05da8043` |
| index | R3 | — | 107 | 3 / 28 | `15c23bc032e3d07f36ced5df881d961e29e82bb339af0d1d7c325def0caa9c54` |
| index | R4 | — | 150 | 3 / 46 | `d45f686a5dabbd349085b2009c2267b8772a97b2dcbec23a972c544ac5fa5c97` |
| index | R5 | — | 150 | 1 / 1 | `48a562f90d2139a29377e1c4ac7fa42e26bc10d0c8f74c75266d2ed42e3019fb` |
| index | R6 | — | 163 | 7 / 20 | `f331548bbc3ba52d3d63803af8446005fadd3720af9614de52f6a450475d6f41` |

All eight R0 model bodies below front matter equal their R1 bodies. The R1 metadata added the supersession lists and updated next-file routes where needed. All eight hashes listed in the suite audit §8 independently match R2. The same eight files persist through R8. The audit file also persists. Its date and explicit scope matter if a later index refers to an expanded suite.

## What the eight amendments changed

The locations refer to the corrected R2 files, from a paired reading of the R1 and R2 differences. These are the historical editors’ decisions. The present review must still challenge them.

| File | R2 locations | Effect and limit |
|---|---|---|
| Hachiman | 94, 1471, 1737, 2011, 2075–87 | Act on completed scenes only. Locate the festival inside late V14. Recover Yui's invitation and the answer across members. Mark the old sequence of work historical. The broad terminal default at 90 persists. |
| Yukino | 101, 200, 1616, 2127–43 | Separate the two V07.5 observations by placement. Narrow the anniversary gift to the absence of an immediate matching demand. Deferred reciprocity remains possible. The old queue survives with an explicit time label. |
| Yui | 73–75, 1411–13, 2231–52 | Gate the V11 proposal, V14 confrontation and answer separately. Restore the early setting of three observations. Distinguish editorial omission from hesitation. The phase instructions at the end concern construction. |
| Iroha | 13, 71, 85–87, 133–52, 205–15, 285, 456–58, 532, 682, 946–60, 1337–39, 1482, 1560–62, 1598–1600, 1634, 1830–44, 1867, 2062, 2115, 2352, 2414–45 | Soccer management precedes election. Split festival and later evidence. Locate the actual briefing error separately from the DVD workaround. Restore the spelling and private channel of the inference limit. Mark the abridgment. Preserve continuing low mood and limits on technical expertise. Story 1–2 placement at 152 still requires the newer [chronology](Late.md). |
| Komachi | 126, 137, 143–48, 1454–57 | Move festival enjoyment and stamina to the period before enrollment. Leave office duties for their own evidence. |
| Haruno | 46, 70, 136, 493–530, 687, 857, 1383–86 | Specific duties and education constrain choices. The amount of her future fixed by family remains open. Distinguish spelling from sound and anchor self-reference. |
| Hiratsuka | 66, 546, 1249–52 | Sustained procedural correction remains compatible with coercion. The Christmas hobby evidence follows V09. No universal claim of adult correctness. |
| Hayama | 11 only | Add the reference to the suite audit. The historical revision string survives unchanged. Corrections to his observation routes live in ELP. |

All eight also acquire the suite pointer. In particular, the R1 header routes already point forward where the old prose still gives construction instructions. The R2 audit's CORE-06 description refers partly to the earlier state. Its discussion of a stale Yukino header has an R0 witness. It would misdescribe R1 as a fresh observation.

## Ledger reconstruction

The comparison keys each ten-cell row by its ELP ID after trimming surrounding table whitespace. It rejects a duplicate key or malformed row. R0 and R1 are identical, with 722 IDs. R2 changes 49 cells across 40 IDs. It creates and removes zero IDs. The dimensions are 30 era, six anchor, five context, three observation, two evidence class, two inference ceiling and one locator. R3 adds exactly 40 Totsuka, 32 Zaimokuza and 22 Miura rows. It does not change any of the 722 comparison rows. R4 adds a historical queue note at lines 1225–26. All 816 rows remain equal through R8.

The table reproduces each changed state cell under the legacy selectors. Member numbers abbreviate the **file name**, never the OPF order. The old position labels are deliberately left lowercase. [References](References.md) explains conversion. The changes need not be the only state repairs warranted.

| ELP suffix | R1 | R2 | Book and recorded member range |
|---|---|---|---|
| HAC-010 | H4 | H3 | V08 member 18 p58 |
| HAC-011 | H4 | H3 | V08 member 21 p2-p4 |
| HAC-025 | H2 | H3 | V07 member 11 p54-p56 |
| HAC-029 | H3 | H2 | V07 member 36 p707 |
| HAC-030 | H4 | H3 | V08 member 12 p30-p35 |
| HAC-044 | H4 | H3 | V08 member 12 p32-p35 |
| HAC-045 | H5 | H4 | V11 member 7 p179-p205 |
| HAC-046 | H5 | H4 | V11 member 7 p205-p218 |
| HAC-047 | H5 | H4 | V11 member 21 p308-p316 |
| HAC-051 | H4 | H3 | V08 member 26 p12-p13 |
| HAC-052 | H6 | H5 | V12 member 15 p302 |
| HAC-054 | H3 | H2 | V07.5 member 22 p27 |
| HAC-062 | H3 | H2 | V07.5 member 10 p22 |
| HAC-072 | H4 | H3 | V08 member 12 p32-p34 |
| HIR-061 | HIR2 | HIR3 | V06.5 member 32 p540 |
| HIR-062 | HIR2 | HIR3 | V06.5 member 32 p574 |
| IRO-048 | IR5 | IR4 | V14.5 member 11 p75 |
| IRO-049 | IR5 | IR4 | V14.5 member 11 p312 |
| IRO-050 | IR5 | IR4 | V14.5 member 11 p190 |
| IRO-051 | IR5 | IR4 | V14.5 member 11 p166 |
| KOM-093 | KOM5 | KOM4 | V14.5 member 11 p57 |
| KOM-094 | KOM5 | KOM4 | V14.5 member 11 p101 |
| KOM-095 | KOM5 | KOM4 | V14.5 member 11 p153 |
| KOM-096 | KOM5 | KOM4 | V14.5 member 11 p180 |
| KOM-097 | KOM5 | KOM4 | V14.5 member 11 p362 |
| YUI-016 | YU3 | YU1 | V07.5 member 28 p172 |
| YUI-023 | YU3 | YU1 | V07.5 member 19 p265 |
| YUI-024 | YU3 | YU1 | V07.5 member 24 p165 |
| YUK-034 | YK3 | YK2 | V07.5 member 12 p20 |
| YUK-070 | YK3 | YK1 | V07.5 member 24 p159 |

| ELP suffix | Other cells changed |
|---|---|
| HAC-034 | context |
| HAR-040 | context |
| HAY-040 | observation, class, locator, anchor, ceiling |
| HAY-093 | anchor |
| HAY-094 | observation, anchor |
| HAY-104 | anchor |
| HAY-109 | anchor |
| IRO-001 | context |
| IRO-002 | context |
| IRO-044 | observation, class, context, ceiling |
| YUI-016 | anchor |

Every cited member resolves under the corresponding local numbered edition. A separate lexical replay concatenated the member's ruby-base paragraphs, applied NFKC and removed whitespace on both sides. It asks only whether the stored anchor can be found somewhere in that member. R1 has five misses among 722, YUI-016 and HAY-093/094/104/109. R2 has zero among 722. R3 and R8 each have zero among 816. A successful search can cross adjacent paragraphs. Even exact recovery within a paragraph is insufficient to determine the speaker, the act or the inference. HAY-040 already passed the R1 lexical check while pointing at the wrong group. R2 instead locates Hayama as the opposing general without certifying eagerness to take that role. The distinction also matters for the suite's statement about two nonunique anchors. See RC10a in [References](References.md).

## Test populations

The original audit L146–162 and 448–462 contains seven paired scenario families, four named columns in each table, 56 populated cells. Lines 304–308 provide a further five comparisons of Yui with Iroha. Counting their ten subject positions as ten additional independent outcomes, or including those positions in the original matrix, would change the design. The prompts for the two four-column tables correspond by situation, though the prose differs. For instance S3 in the second table explicitly reminds the analyst about choice. Both tables are interpretive applications to familiar specifications. The requested independent response and judgment experiment cannot inherit these examples as blind answers. Neither those documents nor the later status record supply a matched eleven-way run of these seven questions.

The three additional models and the companion SC01–03 studies enter together at R3. The later status discussion corrects the Totsuka photography pointer from E13 to E14 and includes E17 for implementation. The same checkpoint adds SC04–07 and the qualification on the Kyoto counterfactual in Document 14. Ebina, Kawasaki and Sagami have literary studies. The circle has a collective study. No fourth supporting operational file entered the expansion. An owner reviewing a historical claim should follow the current qualification and its original source while preserving the earlier wording at its own revision. The status record's successive release descriptions refer separately to the candidates and to the verified main archive.
