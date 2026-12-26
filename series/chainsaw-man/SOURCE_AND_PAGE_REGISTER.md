---
title: "Chainsaw Man — Source and Page Register"
artifact_id: CM_SOURCE_REGISTER
artifact_type: source_page_register
version: "1.8"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: CM-INITIAL
authority_scope: "Byte-verified Japanese main-manga inventory V01–V24, deterministic v1.0 spine maps, and V01–V05 admitted page/component closure (V01–V04 reconciled at CM_CP01)"
source_boundary: "Byte-verified Japanese main manga V01–V24 (CM-WV-0001 to CM-WV-0024); V01–V05 admitted and closed (993/993 admitted occurrences inspected, 877 main-narrative occurrences / 876 story pages; i0192–i0193 excluded in V01–V04, i0200–i0201 excluded in V05); V06–V24 authorized, unadmitted"
created: 2026-11-07
last_updated: 2026-12-26
---

# Source and page register

## Administrative evidence and inventory

The 2026-11-04 import metadata, reconciled in the campaign on 2026-11-07, reported 24 Japanese main EPUBs, V01–24, creator 藤本タツキ and publisher 集英社. On 2026-12-26, under bounded owner authorization for run `CM-RUN-20261226-V01-V24` (`continuous_sequential`, `V01`–`V24`), fresh read-only container reconnaissance independently verified all 24 live EPUB witnesses (`1,549,479,064` bytes total, `100%` clean ZIP CRC, `dc:language=ja`, `dc:creator=藤本タツキ`, `dc:publisher=集英社`, `page-progression-direction=rtl`, `4,714` spine image occurrences, `0` non-spine manifest images) and built deterministic `v1.0` spine-to-image occurrence maps (`i0001` standalone cover plus `(i_even=page-spread-right, i_odd=page-spread-left)` RTL facing pairs). No numeric gaps exist in the supplied V01–V24 range. No official collection-completeness, story-part division, ending, or continuation claim follows from volume numbering or the `764x1200` (`V01`–`V12`) to `1304x2048` (`V13`–`V24`) pixel-dimension shift.

At C1 gate unlock (before V01 narrative reading begins), all 24 witnesses carry current-byte identity `VERIFIED` and admission `AUTHORIZED_NOT_ADMITTED`; narrative page inspection remains `NOT_INSPECTED` and analytical closure `NOT_STARTED`. Only `CM-WV-0001` non-narrative bibliographic apparatus (`i0001`, `i0194`–`i0196`, `i0198`–`i0199`; `i0197` jacket flap held under quarantine) was inspected during the pre-lock `STILL_IMAGE` visual capability verification across four separate `Gemini Neon (XHigh)` subagent contexts. Narrative admission, chapter/component mapping, and page-by-page inspection advance strictly one volume at a time from `V01` through `V24`.

The governed *Chainsaw Man* evidence collection/custodian resolves public local keys to private receipts. No private source ID or acquisition path belongs here.

| Local key | Witness ID | Reported source unit | Presence | Identity | Admission | Closure |
|---|---|---|---|---|---|---|
| CM-JP-V01 | CM-WV-0001 | Japanese main V01 (`チェンソーマン 1`) | PRESENT_BYTES_VERIFIED | VERIFIED | ADMITTED | ACCEPTED_AT_BOUNDARY |
| CM-JP-V02 | CM-WV-0002 | Japanese main V02 (`チェンソーマン 2`) | PRESENT_BYTES_VERIFIED | VERIFIED | ADMITTED | ACCEPTED_AT_BOUNDARY |
| CM-JP-V03 | CM-WV-0003 | Japanese main V03 (`チェンソーマン 3`) | PRESENT_BYTES_VERIFIED | VERIFIED | ADMITTED | ACCEPTED_AT_BOUNDARY |
| CM-JP-V04 | CM-WV-0004 | Japanese main V04 (`チェンソーマン 4`) | PRESENT_BYTES_VERIFIED | VERIFIED | ADMITTED | ACCEPTED_AT_BOUNDARY |
| CM-JP-V05 | CM-WV-0005 | Japanese main V05 (`チェンソーマン 5`) | PRESENT_BYTES_VERIFIED | VERIFIED | ADMITTED | ACCEPTED_AT_BOUNDARY |
| CM-JP-V06 | CM-WV-0006 | Japanese main V06 (`チェンソーマン 6`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V07 | CM-WV-0007 | Japanese main V07 (`チェンソーマン 7`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V08 | CM-WV-0008 | Japanese main V08 (`チェンソーマン 8`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V09 | CM-WV-0009 | Japanese main V09 (`チェンソーマン 9`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V10 | CM-WV-0010 | Japanese main V10 (`チェンソーマン 10`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V11 | CM-WV-0011 | Japanese main V11 (`チェンソーマン 11`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V12 | CM-WV-0012 | Japanese main V12 (`チェンソーマン 12`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V13 | CM-WV-0013 | Japanese main V13 (`チェンソーマン 13`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V14 | CM-WV-0014 | Japanese main V14 (`チェンソーマン 14`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V15 | CM-WV-0015 | Japanese main V15 (`チェンソーマン 15`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V16 | CM-WV-0016 | Japanese main V16 (`チェンソーマン 16`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V17 | CM-WV-0017 | Japanese main V17 (`チェンソーマン 17`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V18 | CM-WV-0018 | Japanese main V18 (`チェンソーマン 18`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V19 | CM-WV-0019 | Japanese main V19 (`チェンソーマン 19`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V20 | CM-WV-0020 | Japanese main V20 (`チェンソーマン 20`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V21 | CM-WV-0021 | Japanese main V21 (`チェンソーマン 21`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V22 | CM-WV-0022 | Japanese main V22 (`チェンソーマン 22`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V23 | CM-WV-0023 | Japanese main V23 (`チェンソーマン 23`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V24 | CM-WV-0024 | Japanese main V24 (`チェンソーマン 24`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |

## Byte-verified witness versions (`CM-WV-0001`–`CM-WV-0024`)

All 24 witnesses were hashed and ZIP-CRC/OPF verified on 2026-12-26 against the live local Japanese Shueisha Jump Comics Digital EPUBs (`dc:creator=藤本タツキ`, `dc:publisher=集英社`, `dc:language=ja`, `page-progression-direction=rtl`, spine media type `image/jpeg`, `0` non-spine manifest images, spine-to-image map `v1.0`). Derivative staging uses bit-exact ZIP stream extraction for single pages (zero generation loss), chroma-4:4:4 RGB composites for RTL facing spreads (`[i_odd LEFT | i_even RIGHT]`), and `2x` Lanczos lossless PNG diagnostic crops linked to original `(x0, y0, x1, y1)` page coordinates for small lettering and furigana inspection (especially on `764x1200` volumes `V01`–`V12`).

| Witness ID | Key | Embedded Japanese title | Verified bytes | Verified SHA-256 | Spine imgs | RTL spreads | Single-page px | Map ver. | Limits / inspection state |
|---|---|---|---:|---|---:|---:|---|---|---|
| CM-WV-0001 | CM-JP-V01 | チェンソーマン 1 | 41,390,984 | `f2bc9f2da936ec787ec79c64032376417a0e631c036c592f0fa496ee1498ddd8` | 199 | 99 | 764x1200 | v1.0 | **ADMITTED & CLOSED (`V01`)**: `197/197` admitted occurrences inspected (`62` distinct `2x` crops across `52` pages; `p.visible = iNNNN`); `i0192`–`i0193` ads excluded |
| CM-WV-0002 | CM-JP-V02 | チェンソーマン 2 | 39,328,339 | `f303df5223460b80ac75048dae93e5abce50a60cf1de84a1ae82f7982d6e21bb` | 199 | 99 | 764x1200 | v1.0 | **ADMITTED & CLOSED (`V02`)**: `197/197` admitted occurrences inspected (`48` `2x` crops + `15` Turn 2 reinspections; `p.visible = iNNNN`); `i0192`–`i0193` ads excluded |
| CM-WV-0003 | CM-JP-V03 | チェンソーマン 3 | 41,378,051 | `bd67c2181470097104929a4958323754d1d947868f70c7bfe23238289e62fdfd` | 199 | 99 | 764x1200 | v1.0 | **ADMITTED & CLOSED (`V03`)**: `197/197` admitted occurrences inspected (`31` Turn 1 `2x` crops + `22` Turn 2 reinspections; `p.visible = iNNNN`); `i0192`–`i0193` ads excluded |
| CM-WV-0004 | CM-JP-V04 | チェンソーマン 4 | 39,520,099 | `c2c102bdc3ab0b520dd3785ba95085d774b77a0071007c60bc9f84185c955a66` | 199 | 99 | 764x1200 | v1.0 | **ADMITTED & CLOSED (`V04`)**: `197/197` admitted occurrences inspected (`41` distinct `2x` crops across `33` pages incl. `22` Turn 2 reinspections; `p.visible = iNNNN`); `i0192`–`i0193` ads excluded |
| CM-WV-0005 | CM-JP-V05 | チェンソーマン 5 | 40,310,325 | `86c52d2c76879be11756170e7e0562c2c9019bcce3d3b08bd9062a88c5f4c469` | 207 | 103 | 764x1200 | v1.0 | **ADMITTED & CLOSED (`V05`)**: `205/207` admitted occurrences inspected (`47` distinct `2x` crops across `39` pages; `p.visible = iNNNN` across `32` printed folios); `i0200`–`i0201` Jan 2020 ads excluded |
| CM-WV-0006 | CM-JP-V06 | チェンソーマン 6 | 44,452,525 | `9d8a367404672315d8309106e075afcfdf5d5daaaf09cf2f5422dc65d902be9a` | 199 | 99 | 764x1200 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0007 | CM-JP-V07 | チェンソーマン 7 | 40,335,688 | `59c35c83f717c3d9e402d20a86d48f7ca4dd369e9041dca805373cd6b17136ee` | 207 | 103 | 764x1200 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0008 | CM-JP-V08 | チェンソーマン 8 | 45,352,958 | `7d080383eb95442152d28648d423997a9d4dc34e1117cd9d66b8ffe89b43c53b` | 199 | 99 | 764x1200 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0009 | CM-JP-V09 | チェンソーマン 9 | 38,991,004 | `15da46163a68743fad5d74c849e49750b719eaa38c479354e106529ab26474e9` | 199 | 99 | 764x1200 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0010 | CM-JP-V10 | チェンソーマン 10 | 42,383,082 | `931f3c28ef1ca05aa5399adb0f9995387fe83fb1838753451d51517edff21cf8` | 201 | 100 | 764x1200 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0011 | CM-JP-V11 | チェンソーマン 11 | 44,224,363 | `d6b674e2f83df5fdfd77b61b16503686373a0e22894f0fde4f815df17fd75a80` | 201 | 100 | 764x1200 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0012 | CM-JP-V12 | チェンソーマン 12 | 48,518,881 | `7f0ade6533c5cc946c2abdb530e742c6d860e9222de45d7a3f80982f96fdd92a` | 199 | 99 | 764x1200 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0013 | CM-JP-V13 | チェンソーマン 13 | 80,382,841 | `a6ba0ef42b56f0d7cec188efae4d46c9c7815fa5535b2e8097bfaba317751155` | 189 | 94 | 1304x2048 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0014 | CM-JP-V14 | チェンソーマン 14 | 74,307,691 | `ea0e0cae9f3a0883a6b0bf1ba2df0d003ca6f93ed2ad066ff9a4e2d0e8589a2a` | 191 | 95 | 1304x2048 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0015 | CM-JP-V15 | チェンソーマン 15 | 102,725,604 | `dd55384e290ea61dc6531a40b38db4245d49313ff05effb40c5b49ebc3ce98b2` | 205 | 102 | 1304x2048 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0016 | CM-JP-V16 | チェンソーマン 16 | 69,790,200 | `41253991d8c0df58364d3730c5013104619125be30d112bba697730ba226c3db` | 189 | 94 | 1304x2048 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0017 | CM-JP-V17 | チェンソーマン 17 | 90,138,925 | `b71646421f0bcd7f525b120e516caf3b06eceb197ea0978face6a7ca84e20d6e` | 189 | 94 | 1304x2048 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0018 | CM-JP-V18 | チェンソーマン 18 | 75,045,468 | `16da413da1c74b3752d2f879047e430412e894bc4b02b59630387dbf2b4c6d8f` | 191 | 95 | 1304x2048 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0019 | CM-JP-V19 | チェンソーマン 19 | 79,981,302 | `284bd083c920bc06563c8eb851e9c6ea2d94faf4d11ee936f87de1594894fa27` | 189 | 94 | 1304x2048 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0020 | CM-JP-V20 | チェンソーマン 20 | 89,090,659 | `d1cf99c61fea283338d6b5f7181312543e3c65fa8ee9e98a9a451ee9682b2e5d` | 197 | 98 | 1304x2048 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0021 | CM-JP-V21 | チェンソーマン 21 | 85,849,042 | `e57ebf762be7585992b352069f9970382068932d776659271831eddeefe763ad` | 197 | 98 | 1304x2048 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0022 | CM-JP-V22 | チェンソーマン 22 | 100,539,918 | `d61b313f208cdd2e7d8926b1ec56f1df2bcbd4d908cf354fffbf8c945ede64b6` | 197 | 98 | 1304x2048 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0023 | CM-JP-V23 | チェンソーマン 23 | 100,029,018 | `d11cde53098f61686d7e716e42ded4342a10c599e0930644872356d8ca7665e7` | 191 | 95 | 1304x2048 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0024 | CM-JP-V24 | チェンソーマン 24 | 95,412,097 | `25066c577b9cc853b4ac4b4ffee7b09eba09c1acc9a1b7862a15cc99a0acd419` | 181 | 90 | 1304x2048 | v1.0 | Container verified; narrative `NOT_INSPECTED` |

The `RTL spreads` column counts facing layout pairs from the spine order (`2,345` in total). It does not count verified double-page artwork, which is confirmed only when a volume is read. V01 has four such spreads (`CM-COMP-0002`).

### Pre-lock apparatus verification (`CM-WV-0001` non-narrative leaves)

Direct `STILL_IMAGE` verification across four isolated `Gemini Neon (XHigh)` subagent contexts (`cm_source_custodian`, `cm_principal_reader`, `cm_specialist_analyst`, `cm_critical_reviewer`) on `CM-WV-0001` non-narrative apparatus (`i0001`, `i0194`–`i0196`, `i0198`–`i0199`) established:
- Front cover (`i0001`): `チェンソーマン` (`Chain saw man`), `1`, `犬とチェンソー`, `藤本タツキ` (`Tatsuki Fujimoto`), `JUMP COMICS`.
- Pre-colophon (`i0194`): `■編集協力／尚企画`, `■カバー、表紙デザイン／岡下陽平(Inazuma Onsen)`.
- Digital colophon (`i0195`): `JC DIGITAL / SHUEISHA JUMP COMICS`, `チェンソーマン 1巻`, `藤本タツキ`, verbatim copyright string `© 藤本タツキ 2019, 2019` (duplicated year verified at 2x), `初版発行 2019年`, `デジタル版発行 2019年`, `発行所 集英社`, `http://www.shueisha.co.jp`, digital re-editing notice, and legal warning (dense kanji such as `改竄` crisp at native `764x1200` and `2x` PNG crops).
- Imprint spacer (`i0196`) and `EXTRA PAGES` inner-cover spread (`i0198` `本体・裏表紙` right + `i0199` `本体・表紙` left): the split pale-green watermark `Chain s` (`i0199` left) + `[s]aw man` (`i0198` right) physically confirms OPF RTL facing-spread pairing `(i_even = right, i_odd = left)`. `i0197` (`背表紙・カバー折り返し`, containing a jacket-flap author statement) was flagged by the custodian and held out of the pre-lock capability probe pending V01 component admission.

## Operational schemas

| Record | Required fields |
|---|---|
| Witness version `CM-WV-nnnn` | Key/version; edition/language/publisher/creator or UNKNOWN; immutable digest/byte count; governed receipt; original/derivative relation; spine/image-map version; verifier/date; equivalence and limits |
| Page occurrence `CM-PG-nnnn` | Witness/version; one-based reading-order image including covers; spine/member identity; verified chapter; visible printed label if any; spread/facing relation and basis; component type; readability; authorized frontier; review state; full reading/evidence |
| Component boundary `CM-COMP-nnnn` | Narrative/cover/front matter/bonus/author note/preview/other/unresolved type; exact mapped extent; admission/exclusion reason; spoiler boundary; inspection lane; outstanding debt |
| Source discrepancy `CM-SD-nnnn` | Conflicting metadata/page/edition statements; evidence and scope; provisional route; needed verification; affected locators; preserved resolution history |

Identity: NOT_VERIFIED / VERIFIED / CHANGED_UNRESOLVED. Admission: NOT_ADMITTED / AUTHORIZED_NOT_ADMITTED / ADMITTED. Page review: REVIEWED_MATERIAL / NO_MATERIAL_ADDITION / DUPLICATE / EXCLUDED / UNRESOLVED_READABILITY. Closure: NOT_STARTED / IN_PROGRESS / ACCEPTED_AT_BOUNDARY. These dimensions do not advance each other automatically.

Deterministic locators bind exact bytes, mapping version and image/member/panel/balloon coordinates. No pages or chapters are invented now. A verified container does not prove readable or complete narrative pages.

## Source gaps

| ID | Limitation | Status | Effect | Closure evidence |
|---|---|---|---|---|
| CM-SG-001 | Current immutable bytes and spine/image map unbound | **RESOLVED_AT_C1 (2026-12-26)** | All 24 witnesses (`CM-WV-0001`–`CM-WV-0024`) are SHA-256, byte-length, ZIP-CRC, OPF, and `v1.0` spine-occurrence locked (`4,714` images, `0` non-spine images) | Verified SHA-256 digests and deterministic `v1.0` spine-to-image maps recorded above |
| CM-SG-002 | Chapters, spread pairing, components, readability/completeness uninspected | **PROGRESSIVE_AT_FRONTIER** | OPF RTL facing flags (`i_even=right`, `i_odd=left`) and `CM-WV-0001` apparatus `STILL_IMAGE` legibility are verified; chapter/movement boundaries, visual double-page art spreads, in-volume bonus/omake classification, and page-by-page readability remain unverified per volume until inspected at that unit's frontier | Actual mapped `STILL_IMAGE` inspection of each admitted volume `V01`–`V24` in sequence |
| CM-SG-003 | Publication/order/edition relation and supplied-range completeness unverified | **BOUNDED_FOR_AUTHORIZED_RUN** | Numeric order `V01`–`V24` (`チェンソーマン 1`–`24`, Shueisha Jump Comics Digital) is verified from OPF metadata; colophon dates are logged per volume at frontier; supplied `V01`–`V24` boundary is strictly an inventory boundary with no assumption of arc/part division or full-series completion | Per-volume colophon receipts within `V01`–`V24`; separate verification required for any broader future scope |
| CM-SG-004 | No adaptation/other-edition equivalence or actual all-component language check | **RETAINED_SCOPE_BOUNDARY** | Excluded source lanes (anime, films, translations, serialization variants, spin-offs, other Fujimoto works) cannot supply evidence; in-volume component language is verified page by page at each frontier | Explicit separate admission and comparison only if later authorized |

Reconnaissance notes a publisher grouping of V01–11; it is bibliographic context only, not verified Japanese chapter/arc segmentation and not a reading boundary. Do not elevate it into narrative evidence.

The source custodian proposes corrections and one integrator updates this register. Append witness versions and preserve former routes; changed bytes trigger locator/equivalence and dependency review. Advance page/closure state only after actual inspection and accepted full-reading transaction. A repair derivative retains its provenance.

| History ID | Date | Operation | Result |
|---|---|---|---|
| CM-SH-001 | 2026-11-07 | Initialized supplied inventory, page schemas and gaps | 24 reported witnesses, no source admission or page inspection |
| CM-SH-002 | 2026-12-26 | Independent byte/CRC/OPF/spine verification (`CM-WV-0001`–`CM-WV-0024`) and `CM-WV-0001` non-narrative `STILL_IMAGE` probe | `CM-SG-001` resolved (`1,549,479,064` bytes, `4,714` spine occurrences locked); `CM-SG-002`–`004` bounded; all 24 witnesses `AUTHORIZED_NOT_ADMITTED` pending sequential admission starting at `V01` |
| CM-SH-003 | 2026-12-26 | Closed `CM-JP-V01` (`CM-WV-0001`) full visual inspection (`CM-COMP-0001`–`0006`, `CM-PG-0001`–`0016`, `CM-SD-0001`) | `197/197` admitted occurrences visually inspected (`62` distinct `2x` crops across `52` pages [reconciled from V01 errata]; `p.visible = iNNNN`, `offset = 0`); `i0192`–`i0193` publisher ads physically quarantined as `EXCLUDED`; `V01` advanced to `ADMITTED` / `ACCEPTED_AT_BOUNDARY` |
| CM-SH-004 | 2026-12-26 | Closed `CM-JP-V02` (`CM-WV-0002`) full visual inspection (`CM-COMP-0007`–`0012`, `CM-PG-0017`–`0035`, `CM-SD-0002`–`0004`) | `197/197` admitted occurrences visually inspected (`48` `2x` crops + `15` Turn 2 pixel reinspections; `p.visible = iNNNN`, `offset = 0`); `i0192`–`i0193` May 2019 publisher ads physically quarantined as `EXCLUDED`; `i0188`–`i0191` & `i0197` inspected strictly post-`CM-FREEZE-V02-EXIT`; `V02` advanced to `ADMITTED` / `ACCEPTED_AT_BOUNDARY` |
| CM-SH-005 | 2026-12-26 | Closed `CM-JP-V03` (`CM-WV-0003`) full visual inspection (`CM-COMP-0013`–`0018`, `CM-PG-0036`–`0054`, `CM-SD-0005`–`0007`) | `197/197` admitted occurrences visually inspected (`31` Turn 1 `2x` crops + `22` Turn 2 pixel reinspections; `p.visible = iNNNN`, `offset = 0`); `i0192`–`i0193` August 2019 publisher ads physically quarantined as `EXCLUDED`; `i0186`–`i0191` & `i0197` inspected strictly post-`CM-FREEZE-V03-EXIT`; `V03` advanced to `ADMITTED` / `ACCEPTED_AT_BOUNDARY` under `CM-TX-0003` |
| CM-SH-006 | 2026-12-26 | Closed `CM-JP-V04` (`CM-WV-0004`) full visual inspection (`CM-COMP-0019`–`0024`, `CM-PG-0055`–`0072`, `CM-SD-0008`–`0013`) | `197/197` admitted occurrences visually inspected (`41` distinct `2x` crops across `33` pages incl. Turn 2 pixel reinspection of `22` contested pages; `p.visible = iNNNN`, `offset = 0`, `15` printed folios, `3` running headers); `i0192`–`i0193` October 2019 publisher ads physically quarantined as `EXCLUDED` (`0` reads across all 5 literary lanes); `i0190`, `i0191`, `i0197` inspected strictly post-`CM-FREEZE-V04-EXIT`; `V04` advanced to `ADMITTED` / `ACCEPTED_AT_BOUNDARY` under `CM-TX-0004` |
| CM-SH-007 | 2026-12-26 | Applied `CM_CP01` (`V01`–`V04`) source/denominator audit ([checkpoints/CM_CP01.md](checkpoints/CM_CP01.md)) | Confirmed `788/788` admitted occurrences inspected and `8/8` ads (`i0192`–`i0193`) excluded across `CM-WV-0001`–`0004` (`0` witness or page-map discrepancies); reconciled `697` cumulative main-narrative occurrences (`CM-COMP-0002, 0008, 0014, 0020`–`0022`) vs. `696` narrative story pages (distinguishing `V01 / i0008` in `CM-COMP-0002` from `V04 / i0150` in `CM-COMP-0023`) |
| CM-SH-008 | 2026-12-26 | Closed `CM-JP-V05` (`CM-WV-0005`) full visual inspection (`CM-COMP-0025`–`0030`, `CM-PG-0073`–`0092`, `CM-SD-0014`–`0018`) | `205/207` admitted occurrences visually inspected (`47` distinct `2x` crops across `39` pages by Principal Reader; `p.visible = iNNNN`, `offset = 0`, `32` printed folios, `6` running headers); `i0200`–`i0201` January 2020 publisher ads physically quarantined as `EXCLUDED` (`0` reads across all 5 literary lanes); `i0196`–`i0199` & `i0205` inspected strictly post-`CM-FREEZE-V05-EXIT`; cumulative main-narrative denominator advanced to `877` occurrences / `876` story pages (`V05` `180` story pp., `i0176` classified as `BLANK_SPACER`); `V05` advanced to `ADMITTED` / `ACCEPTED_AT_BOUNDARY` under `CM-TX-0005` |

## Admitted volume component, page-range, and discrepancy records

### `CM-JP-V01` (`CM-WV-0001`) — `CM-COMP-0001`–`CM-COMP-0006`

| Comp ID | Witness ID | Spine Range | Count | Structural Class | Composition Description & Coverage Receipt |
|---|---|---|---:|---|---|
| `CM-COMP-0001` | `CM-WV-0001` | `i0001`–`i0004` | 4 | `COVER` / `FRONT_MATTER` | Front color cover (`i0001`), digital fiction notice (`i0002`), inner monochrome title plate (`i0003`), and `CONTENTS` (`i0004`). `4/4` inspected (`MediaResolution: "high"` + `2x` crops `i0003`, `i0004`). |
| `CM-COMP-0002` | `CM-WV-0001` | `i0005`–`i0189` (excl. inter-chapter spacers) | 179 | `MAIN_NARRATIVE` | Chapters 1–7 (`178` story pages + `1` intra-chapter decorative spacer `i0008`), containing four true double-page art spreads (`i0006`–`i0007`, `i0048`–`i0049`, `i0052`–`i0053`, `i0188`–`i0189`). `179/179` inspected sequentially RTL with 4 prospective freezes. |
| `CM-COMP-0003` | `CM-WV-0001` | `i0060`, `i0086`, `i0110`, `i0130`, `i0150`, `i0170`, `i0190` | 7 | `BLANK_SPACER` | Seven inter-chapter decorative Pochita vignette spacers with scattered `Chain saw man` lettering (`NO_MATERIAL_ADDITION`). `7/7` inspected. |
| `CM-COMP-0004` | `CM-WV-0001` | `i0191`, `i0197` | 2 | `BONUS_OMAKE` / `AUTHOR_STATEMENT` + `COVER` | Segregated in-volume extras inspected strictly post-`CM-FREEZE-V01-EXIT`: 8-panel domestic gag strip (`i0191`) and spine/jacket flaps with author comment 「チェンソー大好き！」 (“I love chainsaws!”) (`i0197`). `2/2` inspected (+ `2x` crops). |
| `CM-COMP-0005` | `CM-WV-0001` | `i0192`–`i0193` | 2 | `ADVERTISEMENT` (`EXCLUDED`) | Unrelated March 2019 Jump Comics publisher advertisements physically quarantined out of `active_frontier/V01`. `0/2` inspected (`EXCLUDED`). |
| `CM-COMP-0006` | `CM-WV-0001` | `i0194`–`i0196`, `i0198`–`i0199` | 5 | `COLOPHON` / `BLANK_SPACER` / `COVER` | Editorial/design credits (`i0194`), JC DIGITAL colophon (`i0195`), JC DIGITAL endplate (`i0196`), and pastel neon-green inner cover board wraparound (`i0198`–`i0199`). `5/5` inspected. |

### `CM-JP-V01` Mapped Page-Range Receipts (`CM-PG-0001`–`CM-PG-0016`)

| Page-Range ID | Witness | Spine Span | Visible Folio Formula | Chapter / Unit | Admitted Status | Material Disposition | Full Reading |
|---|---|---|---|---|---|---|---|
| `CM-PG-0001` | `CM-WV-0001` | `i0001` | unnumbered | Front Cover | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V01 reading](readings/CM_JP_V01_READING.md) |
| `CM-PG-0002` | `CM-WV-0001` | `i0002` | unnumbered | Digital Notice | `ADMITTED_INSPECTED` | `NO_MATERIAL_ADDITION` | [V01 reading](readings/CM_JP_V01_READING.md) |
| `CM-PG-0003` | `CM-WV-0001` | `i0003`–`i0004` | unnumbered | Inner Title Plate & `CONTENTS` | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V01 reading](readings/CM_JP_V01_READING.md) |
| `CM-PG-0004` | `CM-WV-0001` | `i0005`–`i0059` | `p.visible = iNNNN` (`i0008` decorative spacer) | Ch. 1 「犬とチェンソー」 (“Dog and Chainsaw”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (`i0008` `NO_MATERIAL_ADDITION`) | [V01 reading](readings/CM_JP_V01_READING.md) |
| `CM-PG-0005` | `CM-WV-0001` | `i0060` | unnumbered | Ch. 1–2 Spacer | `ADMITTED_INSPECTED` | `NO_MATERIAL_ADDITION` | [V01 reading](readings/CM_JP_V01_READING.md) |
| `CM-PG-0006` | `CM-WV-0001` | `i0061`–`i0085` | `p.visible = iNNNN` | Ch. 2 「ポチタの行方」 (“Pochita's Whereabouts”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V01 reading](readings/CM_JP_V01_READING.md) |
| `CM-PG-0007` | `CM-WV-0001` | `i0086` | unnumbered | Ch. 2–3 Spacer | `ADMITTED_INSPECTED` | `NO_MATERIAL_ADDITION` | [V01 reading](readings/CM_JP_V01_READING.md) |
| `CM-PG-0008` | `CM-WV-0001` | `i0087`–`i0109` | `p.visible = iNNNN` | Ch. 3 「東京到着」 (“Arrival in Tokyo”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V01 reading](readings/CM_JP_V01_READING.md) |
| `CM-PG-0009` | `CM-WV-0001` | `i0110` | unnumbered | Ch. 3–4 Spacer | `ADMITTED_INSPECTED` | `NO_MATERIAL_ADDITION` | [V01 reading](readings/CM_JP_V01_READING.md) |
| `CM-PG-0010` | `CM-WV-0001` | `i0111`–`i0129` | `p.visible = iNNNN` | Ch. 4 「力(パワー)」 (“Power”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V01 reading](readings/CM_JP_V01_READING.md) |
| `CM-PG-0011` | `CM-WV-0001` | `i0130` | unnumbered | Ch. 4–5 Spacer | `ADMITTED_INSPECTED` | `NO_MATERIAL_ADDITION` | [V01 reading](readings/CM_JP_V01_READING.md) |
| `CM-PG-0012` | `CM-WV-0001` | `i0131`–`i0149` | `p.visible = iNNNN` | Ch. 5 「胸を揉む方法」 (“A Way to Grope Breasts”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V01 reading](readings/CM_JP_V01_READING.md) |
| `CM-PG-0013` | `CM-WV-0001` | `i0150` | unnumbered | Ch. 5–6 Spacer | `ADMITTED_INSPECTED` | `NO_MATERIAL_ADDITION` | [V01 reading](readings/CM_JP_V01_READING.md) |
| `CM-PG-0014` | `CM-WV-0001` | `i0151`–`i0169` | `p.visible = iNNNN` | Ch. 6 「使役」 (“Servitude”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V01 reading](readings/CM_JP_V01_READING.md) |
| `CM-PG-0015` | `CM-WV-0001` | `i0170`–`i0190` | `p.visible = iNNNN` (`i0170`, `i0190` spacers) | Ch. 6–7 Spacer, Ch. 7 「ニャーコの行方」 (“Nyāko's Whereabouts”), Ch. 7 End Spacer | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (`i0170`, `i0190` `NO_MATERIAL_ADDITION`) | [V01 reading](readings/CM_JP_V01_READING.md) |
| `CM-PG-0016` | `CM-WV-0001` | `i0191`, `i0194`–`i0199` (`i0192`–`i0193` `EXCLUDED`) | unnumbered | Bonus Omake, Colophon, Jacket Flaps & Inner Boards | `ADMITTED_INSPECTED` (post-freeze) / `EXCLUDED` (`i0192`–`i0193`) | `REVIEWED_MATERIAL` (`i0191`, `i0194`–`i0195`, `i0197`); `NO_MATERIAL_ADDITION` (`i0196`, `i0198`–`i0199`); `EXCLUDED` (`i0192`–`i0193`) | [V01 reading](readings/CM_JP_V01_READING.md) |

### Source Discrepancies (`CM-SD`)

| Discrepancy ID | Locator | Classification | Verified Detail & Resolution |
|---|---|---|---|
| `CM-SD-0001` | `CM-JP-V01 / Ch.6 / i0151` & `i0153` | `BIBLIOGRAPHIC_EDITORIAL_ARTIFACT` | Chapter title slug 「[第(だい)6話(わ)] 使役(しえき)」 (“[Episode 6] Servitude”) is printed twice—inside `i0151 / panel 3` and again in the upper-left margin of `i0153`. Logged neutrally as a print/tankōbon layout artifact with zero narrative divergence. |
| `CM-SD-0002` | `CM-JP-V02 / Ch.15 / i0147` | `DIGITAL_TONAL_CONVERSION` | Ch. 15 opens on a 21-page chapter structure (`+2` pp. over standard 19) due to full-page grayscale-converted reproduction of an originally color magazine splash (「喫茶鎖鋸」 (“Café Chainsaw”)); non-diegetic paratextual art, fully legible. |
| `CM-SD-0003` | `CM-JP-V02 / Ch.9 / i0037` & `Ch.16 / i0169` | `LAYOUT_VARIANT` | Running header 「チェンソーマン [2]」 (“Chainsaw Man [2]”) is visible solely on `i0037` top-left (suppressed by panel bleeds elsewhere); Ch. 16 places its chapter title slug in the bottom margin beside folio `169`. Zero narrative impact. |
| `CM-SD-0004` | `CM-JP-V02 / i0195` & `Ch.13–14 / i0124, i0127` | `COLOPHON_OMISSION_AND_ORTHOGRAPHIC_DELTA` | Digital colophon (`i0195`) omits ISBN and print month/day (printing 「2019年」 (“2019”) only and duplicating copyright `2019, 2019`); rooftop Latin hotel sign reads five-letter `HOTEL MORIN` while spoken Japanese reads 「森野(もりの)ホテル」 (“Morino Hotel”). Logged neutrally. |
| `CM-SD-0005` | `CM-JP-V03 / Ch.24 / i0151` & `i0069`–`i0191` | `LAYOUT_VARIANT` | Running header 「チェンソーマン [3]」 (“Chainsaw Man [3]”) appears solely on `i0151` top-left; `14` outer-bottom folios appear across `i0069`–`i0191` confirming `p.visible = iNNNN` (`offset = 0`). Zero narrative divergence. |
| `CM-SD-0006` | `CM-JP-V03 / Ch.22 / i0006, i0107, i0110, i0113` | `ORTHOGRAPHIC_VARIANT` | Official trademark spelling 「チュッパチャプス」 (“Chupa Chups”) is used in TOC (`i0006`) and Ch. 22 heading (`i0107`), whereas spoken dialogue by Himeno (`i0110`) and Makima (`i0113`) uses colloquial geminate 「チュッパチャップス」 (“Chupa Chups”). Preserved verbatim. |
| `CM-SD-0007` | `CM-JP-V03 / i0195` & `i0192`–`i0193` | `COLOPHON_OMISSION_AND_EXCLUSION` | Digital colophon (`i0195`) omits ISBN and print month/day (「2019年」 (“2019”) only, duplicating copyright `2019, 2019`); `i0192`–`i0193` unrelated August 2019 Jump Comics ads physically excluded. |
| `CM-SD-0008` | `CM-JP-V04 / Ch.33 / i0150` | `INTRA_CHAPTER_PARITY_SPACER` | White Pochita spacer `i0150` (collapsed belly-down Zombie Pochita Part 2) is inserted *between* Ch. 33 p. 1 (`i0149`, painterly Aki splash) and Ch. 33 p. 2 (`i0151`) to preserve RTL spread parity for closing DPS #3 (`i0188`–`i0189`), extending `CM-V-0014.v2` positionally. |
| `CM-SD-0009` | `CM-JP-V04 / Ch.34 / i0171` & `i0172` | `BIBLIOGRAPHIC_EDITORIAL_ARTIFACT` | Chapter heading 「[第(だい)34話(わ)] 全(ぜん)員(いん)集(しゅう)合(ごう)」 (“[Episode 34] All Together”) is printed twice across `i0171` and `i0172`; logged neutrally with zero narrative divergence. |
| `CM-SD-0010` | `CM-JP-V04 / Ch.34 / i0188` | `VOLUME_END_MARKER` | Closing volume marker 「■4銃は強し(完)」 (“■4 The Gun Is Mightier (End)”) sits in the bottom-left margin of `i0188` across closing DPS #3 (`i0188`–`i0189`). |
| `CM-SD-0011` | `CM-JP-V04 / i0195` & `i0192`–`i0193` | `COLOPHON_OMISSION_AND_EXCLUSION` | Digital colophon (`i0195`) prints year-only 「2019年」 (“2019”), duplicates copyright `© 藤本タツキ 2019, 2019`, and omits ISBN; `i0192`–`i0193` unrelated October 2019 Jump Comics ads physically excluded (`0` reads by literary lanes). |
| `CM-SD-0012` | `CM-JP-V04 / i0016`–`i0145` & `i0023, i0039, i0071` | `FOLIO_AND_RUNNING_HEADER_RECEIPT` | `15` printed folios (`i0016, i0019, i0048, i0059, i0061, i0078, i0081, i0097, i0101, i0105, i0109, i0111, i0119, i0133, i0145`) verify `p.visible = iNNNN` (`offset = 0`); `3` signature running headers 「チェンソーマン■4」 (“Chainsaw Man ■4”) appear in top-left white margins (`i0023, i0039, i0071`). |
| `CM-SD-0013` | `CM-JP-V04 / i0048`–`i0049` & `i0122`–`i0124` | `MARGIN_TRANSITION_STRUCTURE` | Documents two V04 black-margin analepsis geometries under `CM-V-0002.v4`: dual-boundary partial black-margin bracket (`i0048` feathered dry-brush entry → `i0049` hard diagonal exit wedge) vs. full-spread black-margin sequence (`i0122`–`i0123`) resetting to white outer margins on `i0124` P1. |
| `CM-SD-0014` | `CM-JP-V05 / Ch.38–39 / i0092` | `NON_POCHITA_ACT_BREAK_SPACER` | First non-Pochita full-bleed solid-black inter-chapter title card bearing only white 「チェンソーマン」 (“Chainsaw Man”), partitioning extended 25-page Ch. 38 from Ch. 39 and revising `CM-V-0014.v3` to `33/34` (`97.1%`) in-narrative / `37/38` (`97.4%`) total. |
| `CM-SD-0015` | `CM-JP-V05 / Ch.43 / i0173`–`i0176` | `DUPLICATE_HEADING_AND_INTRA_CHAPTER_PARITY_SPACER` | Monochrome-converted horizontal top-vs.-bottom pin-up spread `(i0174, i0175)` carries duplicate Ch. 43 heading (`i0173` + `i0174` LR) and inserts dialogue-responsive intra-chapter Pochita parity spacer `i0176` (`CM-V-0014.v3`), alongside four other true narrative DPS `(i0042, i0043)`, `(i0052, i0053)`, `(i0058, i0059)`, `(i0064, i0065)`, non-crossing cross-spreads `(i0076, i0077)` & `(i0184, i0185)`, and packaging spread `(i0206, i0207)`. |
| `CM-SD-0016` | `CM-JP-V05 / Ch.43 / i0185`–`i0187` | `FOREIGN_SCRIPT_PRINT_TYPO` | Verbatim horizontal sans-serif Cyrillic lullaby omits standard `ё` dots/commas, prints truncated `увиде` (missing final `-м` of `увидим`) on `i0186 / panel 2`, and omits `?` on interrogative `Итак, что мы сделали утром` (`i0186 / panel 4`). Preserved verbatim (`CM-VD-0042`). |
| `CM-SD-0017` | `CM-JP-V05 / Ch.38 / i0078` & `i0025`–`i0199` | `JURISDICTIONAL_BADGE_AND_FOLIO_RECEIPT` | Arresting patrol cruisers at `i0078 / panel 4` bear 「警視庁」 (“Tokyo Metropolitan Police Department”) / `POLICE` vs. `V04 / i0171` Kanagawa Prefectural Police (`神奈川県警`) (`CM-VD-0040`); `32` printed folios (`i0025`–`i0199`) confirm `p.visible = iNNNN` (`offset = 0`), with `6` running headers 「チェンソーマン■5」 (“Chainsaw Man ■5”) and volume-end marker 「■5未成年（完）」 (“■5 Minor (End)”) on `i0195`. |
| `CM-SD-0018` | `CM-JP-V05 / i0203` & `i0200`–`i0201` | `COLOPHON_OMISSION_AND_EXCLUSION` | Digital colophon (`i0203`) prints year-only 「2020年」 (“2020”), duplicates copyright `© 藤本タツキ 2020, 2020`, and omits ISBN; `i0200`–`i0201` unrelated January 2020 Jump Comics ads physically quarantined as `EXCLUDED` (`0` reads by all 5 literary lanes). |

### `CM-JP-V02` (`CM-WV-0002`) — `CM-COMP-0007`–`CM-COMP-0012`

| Comp ID | Witness ID | Spine Range | Count | Structural Class | Composition Description & Coverage Receipt |
|---|---|---|---:|---|---|
| `CM-COMP-0007` | `CM-WV-0002` | `i0001`–`i0006` | 6 | `COVER` / `FRONT_MATTER` / `TOC` | Front color Power cover (`i0001`), digital fiction notice (`i0002`), monochrome diner inner title plate (`i0003`), facing editorial `CHARACTERS`/`STORY` recap (`i0004`–`i0005`), and black-ground `CONTENTS` (`i0006`). `6/6` inspected (`MediaResolution: "high"` + `2x` crops `i0004`–`i0006`). |
| `CM-COMP-0008` | `CM-WV-0002` | `i0007`–`i0187` (excl. inter-chapter spacers) | 173 | `MAIN_NARRATIVE` | Chapters 8–16 (`19` pp. each except 21-page Ch. 15 opening with grayscale splash `i0147`), containing five verified true double-page art spreads (`i0010`–`i0011`, `i0024`–`i0025`, `i0104`–`i0105`, `i0116`–`i0117`, `i0136`–`i0137`). `173/173` inspected sequentially RTL with 4 prospective freezes. |
| `CM-COMP-0009` | `CM-WV-0002` | `i0026`, `i0046`, `i0066`, `i0086`, `i0106`, `i0126`, `i0146`, `i0168` | 8 | `INTER_CHAPTER_ART` | Eight white inter-chapter Pochita vignette spacers forming a consistent paratextual motif-postscript grammar echoing each immediately preceding chapter (`REVIEWED_MATERIAL`). `8/8` inspected. |
| `CM-COMP-0010` | `CM-WV-0002` | `i0188`–`i0191`, `i0197` | 5 | `BONUS_OMAKE` / `AUTHOR_STATEMENT` + `SPINE_WRAP` (`POST_FREEZE_PARATEXT`) | Segregated in-volume extras inspected strictly post-`CM-FREEZE-V02-EXIT`: Himeno-wig Pochita spacer (`i0188`), Year-End Extra strip 「デンジとポチタの定番料理(ていばんりょうり)」 (“Denji and Pochita's Staple Dish”) (`i0189`), walking Pochita spacer (`i0190`), untitled 4-tier café strip (`i0191`), and spine/jacket flaps with author comment 「悪魔のいけにえ大好き！」 (“I love *The Texas Chain Saw Massacre*!” [lit. “I love *Devil's Sacrifice*!”]) (`i0197`). `5/5` inspected (+ `2x` crops). |
| `CM-COMP-0011` | `CM-WV-0002` | `i0192`–`i0193` | 2 | `ADVERTISEMENT` (`EXCLUDED`) | Unrelated May 2019 Jump Comics publisher advertisements physically quarantined outside the active frontier. `0/2` inspected (`EXCLUDED`). |
| `CM-COMP-0012` | `CM-WV-0002` | `i0194`–`i0196`, `i0198`–`i0199` | 5 | `CREDITS` / `COLOPHON` / `BACK_COVER` / `SPINE_WRAP` | Editorial/design credits (`i0194`), JC DIGITAL colophon (`i0195`), JC DIGITAL endplate (`i0196`), and bare pink-and-neon-green inner board wraparound spread (`i0198`–`i0199`). `5/5` inspected. |

### `CM-JP-V02` Mapped Page-Range Receipts (`CM-PG-0017`–`CM-PG-0035`)

| Page-Range ID | Witness | Spine Span | Visible Folio Formula | Chapter / Unit | Admitted Status | Material Disposition | Full Reading |
|---|---|---|---|---|---|---|---|
| `CM-PG-0017` | `CM-WV-0002` | `i0001`–`i0006` | unnumbered | Front Cover, Notice, Inner Title Plate, `CHARACTERS`/`STORY` & `CONTENTS` | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (`i0002` `NO_MATERIAL_ADDITION`) | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0018` | `CM-WV-0002` | `i0007`–`i0025` | `p.visible = iNNNN` | Ch. 8 「チェンソー VS コウモリ」 (“Chainsaw VS Bat”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0019` | `CM-WV-0002` | `i0026` | unnumbered | Ch. 8–9 Pochita Spacer (Car) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0020` | `CM-WV-0002` | `i0027`–`i0045` | `p.visible = iNNNN` (`i0037` running header) | Ch. 9 「救出(きゅうしゅつ)」 (“Rescue”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0021` | `CM-WV-0002` | `i0046` | unnumbered | Ch. 9–10 Pochita Spacer (Severed Forepaw) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0022` | `CM-WV-0002` | `i0047`–`i0065` | `p.visible = iNNNN` | Ch. 10 「コン」 (“Kon”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0023` | `CM-WV-0002` | `i0066` | unnumbered | Ch. 10–11 Pochita Spacer (Waving Restored Paw) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0024` | `CM-WV-0002` | `i0067`–`i0085` | `p.visible = iNNNN` | Ch. 11 「妥協(だきょう)」 (“Compromise”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0025` | `CM-WV-0002` | `i0086` | unnumbered | Ch. 11–12 Pochita Spacer (Apple Slice) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0026` | `CM-WV-0002` | `i0087`–`i0105` | `p.visible = iNNNN` | Ch. 12 「揉(も)む」 (“Grope”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0027` | `CM-WV-0002` | `i0106` | unnumbered | Ch. 12–13 Pochita Spacer (Blushing) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0028` | `CM-WV-0002` | `i0107`–`i0125` | `p.visible = iNNNN` | Ch. 13 「銃(じゅう)の悪魔(あくま)」 (“Gun Devil”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0029` | `CM-WV-0002` | `i0126` | unnumbered | Ch. 13–14 Pochita Spacer (Strung Pendulum) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0030` | `CM-WV-0002` | `i0127`–`i0145` | `p.visible = iNNNN` | Ch. 14 「エロキス」 (“Erotic Kiss”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0031` | `CM-WV-0002` | `i0146` | unnumbered | Ch. 14–15 Pochita Spacer (Tongue Out) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0032` | `CM-WV-0002` | `i0147`–`i0167` | `p.visible = iNNNN` (`i0147` grayscale splash) | Ch. 15 「エンドレス8階(かい)」 (“Endless 8th Floor”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0033` | `CM-WV-0002` | `i0168` | unnumbered | Ch. 15–16 Pochita Spacer (Curled Asleep) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0034` | `CM-WV-0002` | `i0169`–`i0187` | `p.visible = iNNNN` (`i0169` bottom header) | Ch. 16 「はじめての味(あじ)」 (“First Taste”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V02 reading](readings/CM_JP_V02_READING.md) |
| `CM-PG-0035` | `CM-WV-0002` | `i0188`–`i0191`, `i0194`–`i0199` (`i0192`–`i0193` `EXCLUDED`) | unnumbered | Post-Freeze Bonus Strips, Credits, Colophon, Jacket Flaps & Inner Boards | `ADMITTED_INSPECTED` (post-freeze) / `EXCLUDED` (`i0192`–`i0193`) | `REVIEWED_MATERIAL` (`i0188`–`i0191`, `i0194`–`i0195`, `i0197`); `NO_MATERIAL_ADDITION` (`i0196`, `i0198`–`i0199`); `EXCLUDED` (`i0192`–`i0193`) | [V02 reading](readings/CM_JP_V02_READING.md) |

### `CM-JP-V03` (`CM-WV-0003`) — `CM-COMP-0013`–`CM-COMP-0018`

| Comp ID | Witness ID | Spine Range | Count | Structural Class | Composition Description & Coverage Receipt |
|---|---|---|---:|---|---|
| `CM-COMP-0013` | `CM-WV-0003` | `i0001`–`i0006` | 6 | `COVER` / `FRONT_MATTER` / `TOC` | Front color Himeno cover (`i0001`), digital fiction notice (`i0002`), monochrome alley inner title plate (`i0003`), facing editorial `CHARACTERS`/`STORY` recap (`i0004`–`i0005`), and solid-black `CONTENTS` (`i0006`). `6/6` inspected (`MediaResolution: "high"`). |
| `CM-COMP-0014` | `CM-WV-0003` | `i0007`–`i0185` (excl. inter-chapter spacers) | 171 | `MAIN_NARRATIVE` | Chapters 17–25 (`9 × 19` pp. uniform), containing four verified true double-page art spreads (`i0020`–`i0021`, `i0060`–`i0061`, `i0074`–`i0075`, `i0164`–`i0165`), three black-margin analepsis zones (`i0050`–`i0057`, `i0097`, `i0110`–`i0113`), and five margin-breaking non-crossing pages (`i0150, i0152, i0163, i0177, i0183`). `171/171` inspected sequentially RTL with 3 prospective freezes. |
| `CM-COMP-0015` | `CM-WV-0003` | `i0026`, `i0046`, `i0066`, `i0086`, `i0106`, `i0126`, `i0146`, `i0166` | 8 | `INTER_CHAPTER_ART` | Eight white inter-chapter Pochita vignette spacers sustaining `CM-V-0014`'s paratextual motif-postscript grammar (`REVIEWED_MATERIAL`). `8/8` inspected. |
| `CM-COMP-0016` | `CM-WV-0003` | `i0186`–`i0191`, `i0197` | 7 | `BONUS_OMAKE` / `AUTHOR_STATEMENT` + `SPINE_WRAP` (`POST_FREEZE_PARATEXT`) | Segregated in-volume extras inspected strictly post-`CM-FREEZE-V03-EXIT`: leaping Pochita spacer (`i0186`), 5-page omake 「パワーの事(こと)を知(し)ろう！」 (“Let's Get to Know Power!”) (`i0187`–`i0191`, strips `①`–`⑧`), and spine/jacket flaps with author comment 「ヘレディタリー大好き！」 (“I love *Hereditary*!”) and Himeno daisy rear fold-over (`i0197`). `7/7` inspected. |
| `CM-COMP-0017` | `CM-WV-0003` | `i0192`–`i0193` | 2 | `ADVERTISEMENT` (`EXCLUDED`) | Unrelated August 2019 Jump Comics publisher advertisements physically quarantined outside the active frontier. `0/2` inspected (`EXCLUDED`). |
| `CM-COMP-0018` | `CM-WV-0003` | `i0194`–`i0196`, `i0198`–`i0199` | 5 | `CREDITS` / `COLOPHON` / `BACK_COVER` / `SPINE_WRAP` | Editorial/design credits (`i0194`), JC DIGITAL colophon (`i0195`), JC DIGITAL endplate (`i0196`), and bare yellow-and-lavender inner board wraparound spread (`i0198`–`i0199`). `5/5` inspected. |

### `CM-JP-V03` Mapped Page-Range Receipts (`CM-PG-0036`–`CM-PG-0054`)

| Page-Range ID | Witness | Spine Span | Visible Folio Formula | Chapter / Unit | Admitted Status | Material Disposition | Full Reading |
|---|---|---|---|---|---|---|---|
| `CM-PG-0036` | `CM-WV-0003` | `i0001`–`i0006` | unnumbered | Front Cover, Notice, Inner Title Plate, `CHARACTERS`/`STORY` & `CONTENTS` | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (`i0002` `NO_MATERIAL_ADDITION`) | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0037` | `CM-WV-0003` | `i0007`–`i0025` | `p.visible = iNNNN` | Ch. 17 「デンジを殺(ころ)せ」 (“Kill Denji”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0038` | `CM-WV-0003` | `i0026` | unnumbered | Ch. 17–18 Pochita Spacer (Tilted Slide) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0039` | `CM-WV-0003` | `i0027`–`i0045` | `p.visible = iNNNN` | Ch. 18 「チェンソー VS(バーサス) 永(えい)遠(えん)」 (“Chainsaw VS Eternity”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0040` | `CM-WV-0003` | `i0046` | unnumbered | Ch. 18–19 Pochita Spacer (Pit Eruption) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0041` | `CM-WV-0003` | `i0047`–`i0065` | `p.visible = iNNNN` | Ch. 19 「ノーベル賞(しょう)」 (“Nobel Prize”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0042` | `CM-WV-0003` | `i0066` | unnumbered | Ch. 19–20 Pochita Spacer (Revving Saw) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0043` | `CM-WV-0003` | `i0067`–`i0085` | `p.visible = iNNNN` (`69`, `73` printed) | Ch. 20 「飲(の)み」 (“Drinking”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0044` | `CM-WV-0003` | `i0086` | unnumbered | Ch. 20–21 Pochita Spacer (Banquet Plate) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0045` | `CM-WV-0003` | `i0087`–`i0105` | `p.visible = iNNNN` (`91` printed) | Ch. 21 「キスのお味(あじ)」 (“The Taste of a Kiss”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0046` | `CM-WV-0003` | `i0106` | unnumbered | Ch. 21–22 Pochita Spacer (Vomit Cheeks) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0047` | `CM-WV-0003` | `i0107`–`i0125` | `p.visible = iNNNN` | Ch. 22 「チュッパチャプス コーラ味(あじ)」 (“Chupa Chups Cola Flavor”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0048` | `CM-WV-0003` | `i0126` | unnumbered | Ch. 22–23 Pochita Spacer (Cola Lollipop) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0049` | `CM-WV-0003` | `i0127`–`i0145` | `p.visible = iNNNN` (`132`, `145` printed) | Ch. 23 「銃(じゅう)声(せい)」 (“Gunshots”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0050` | `CM-WV-0003` | `i0146` | unnumbered | Ch. 23–24 Pochita Spacer (Forehead Bullet Impact) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0051` | `CM-WV-0003` | `i0147`–`i0165` | `p.visible = iNNNN` (`150, 152, 153, 155, 159, 162`; `i0151` header) | Ch. 24 「呪(のろ)い」 (“Curse”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0052` | `CM-WV-0003` | `i0166` | unnumbered | Ch. 24–25 Pochita Spacer (Curse Nail Skewer) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0053` | `CM-WV-0003` | `i0167`–`i0185` | `p.visible = iNNNN` | Ch. 25 「ゴースト・ヘビ・チェンソー」 (“Ghost, Snake, Chainsaw”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V03 reading](readings/CM_JP_V03_READING.md) |
| `CM-PG-0054` | `CM-WV-0003` | `i0186`–`i0191`, `i0194`–`i0199` (`i0192`–`i0193` `EXCLUDED`) | `187, 190, 191` printed on omake | Post-Freeze Bonus Omake, Credits, Colophon, Jacket Flaps & Inner Boards | `ADMITTED_INSPECTED` (post-freeze) / `EXCLUDED` (`i0192`–`i0193`) | `REVIEWED_MATERIAL` (`i0186`–`i0191`, `i0194`–`i0195`, `i0197`); `NO_MATERIAL_ADDITION` (`i0196`, `i0198`–`i0199`); `EXCLUDED` (`i0192`–`i0193`) | [V03 reading](readings/CM_JP_V03_READING.md) |

### `CM-JP-V04` (`CM-WV-0004`) — `CM-COMP-0019`–`CM-COMP-0024`

| Comp ID | Witness ID | Spine Range | Count | Structural Class | Composition Description & Coverage Receipt |
|---|---|---|---:|---|---|
| `CM-COMP-0019` | `CM-WV-0004` | `i0001`–`i0006` | 6 | `COVER` / `FRONT_MATTER` / `TOC` | Front color Aki target cover (`i0001`), digital fiction notice (`i0002`), monochrome Makima worm's-eye inner title plate (`i0003`), facing editorial `CHARACTERS`/`STORY` recap (`i0004`–`i0005`, segregated from diegetic naming), and solid-black `CONTENTS` (`i0006`). `6/6` inspected (`MediaResolution: "high"` + `2x` crops). |
| `CM-COMP-0020` | `CM-WV-0004` | `i0007`–`i0025`, `i0027`–`i0045`, `i0047`–`i0065` | 57 | `MAIN_NARRATIVE` (Movement 1: Ch. 26–28) | Three `19`-page chapters containing slanted-inset Kyoto shrine wordless DPS #1 (`i0036`–`i0037`) and partial black-margin analepsis bracket (`i0048`–`i0049`); prospective freeze `CM-FREEZE-V04-CH28` (`CONTAMINATED_PROSPECTIVE_QUARANTINED`) at `i0065`–`i0066`. `57/57` inspected sequentially RTL. |
| `CM-COMP-0021` | `CM-WV-0004` | `i0067`–`i0087`, `i0089`–`i0107`, `i0109`–`i0127` | 59 | `MAIN_NARRATIVE` (Movement 2: Ch. 29–31) | `21`-page Ch. 29 (opening with painterly Power splash `i0067`) + two `19`-page chapters containing full black-margin Himeno letters spread (`i0122`–`i0123`) + white-margin carryover (`i0124` P1); prospective freeze `CM-FREEZE-V04-CH31` (`CONTAMINATED_PROSPECTIVE_QUARANTINED`) at `i0127`–`i0128`. `59/59` inspected sequentially RTL. |
| `CM-COMP-0022` | `CM-WV-0004` | `i0129`–`i0147`, `i0149`, `i0151`–`i0169`, `i0171`–`i0189` | 58 | `MAIN_NARRATIVE` (Movement 3: Ch. 32–34) | `19`-page Ch. 32, `20`-page Ch. 33 (opening with painterly Aki splash `i0149`, split by intra-chapter parity spacer `i0150`), and `19`-page Ch. 34 (five-beat recto splash relay `i0174`–`i0182`), containing slanted-inset DPS #2 (`i0146`–`i0147`), wordless transition spread (`i0142`–`i0143`), and bilateral closing DPS #3 (`i0188`–`i0189`); prospective freeze `CM-FREEZE-V04-EXIT` at `i0189`. `58/58` inspected sequentially RTL. |
| `CM-COMP-0023` | `CM-WV-0004` | `i0026`, `i0046`, `i0066`, `i0088`, `i0108`, `i0128`, `i0148`, `i0150`, `i0170` | 9 | `INTER_CHAPTER_ART` | Nine interior white Pochita motif-postscript spacers (`8` inter-chapter + `1` intra-chapter Ch. 33 parity spacer `i0150` [`CM-SD-0008`], refining `CM-V-0014.v2`). `9/9` inspected (`REVIEWED_MATERIAL`). |
| `CM-COMP-0024` | `CM-WV-0004` | `i0190`–`i0191`, `i0194`–`i0199` (`i0192`–`i0193` `EXCLUDED`) | 10 (`8` admitted / `2` excluded) | `BONUS_OMAKE` / `AUTHOR_STATEMENT` / `CREDITS` / `COLOPHON` / `SPINE_WRAP` (`POST_FREEZE_PARATEXT`) & `ADVERTISEMENT` (`EXCLUDED`) | Segregated post-freeze bonus/paratext inspected strictly post-`CM-FREEZE-V04-EXIT`: Violence-Spider Pochita end-spacer (`i0190`), Chainsaw-Denji skull-cleave pinup (`i0191`), spine/jacket flaps with 「貞子 vs 伽椰子大好き!」 (“I love *Sadako vs. Kayako*!”) (`i0197`), credits/colophon/endplate (`i0194`–`i0196`), and mint-cyan inner-board wrap (`i0198`–`i0199`). `i0192`–`i0193` October 2019 Jump Comics ads physically quarantined as `EXCLUDED` (`0/2` reads across all 5 literary lanes). |

### `CM-JP-V04` Mapped Page-Range Receipts (`CM-PG-0055`–`CM-PG-0072`)

| Page-Range ID | Witness | Spine Span | Visible Folio Formula | Chapter / Unit | Admitted Status | Material Disposition | Full Reading |
|---|---|---|---|---|---|---|---|
| `CM-PG-0055` | `CM-WV-0004` | `i0001`–`i0006` | unnumbered | Front Cover (`i0001`), Notice, Inner Title Plate, Editorial `CHARACTERS`/`STORY` & `CONTENTS` | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (`i0002` `NO_MATERIAL_ADDITION`) | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0056` | `CM-WV-0004` | `i0007`–`i0025` | `p.visible = iNNNN` (`16, 19`; `i0023` header) | Ch. 26 「銃(じゅう)は強(つよ)し」 (“The Gun Is Mightier”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0057` | `CM-WV-0004` | `i0026` | unnumbered | Ch. 26–27 Pochita Spacer (Bisected Pochita) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0058` | `CM-WV-0004` | `i0027`–`i0045` | `p.visible = iNNNN` (`i0039` header) | Ch. 27 「京(きょう)都(と)より」 (“From Kyoto”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0059` | `CM-WV-0004` | `i0046` | unnumbered | Ch. 27–28 Pochita Spacer (Stacked-Paws Pochita) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0060` | `CM-WV-0004` | `i0047`–`i0065` | `p.visible = iNNNN` (`48, 59, 61` printed) | Ch. 28 「秘(ひ)密(みつ)と嘘(うそ)」 (“Secrets and Lies”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0061` | `CM-WV-0004` | `i0066` | unnumbered | Ch. 28–29 Pochita Spacer (Sprinting Pochita) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0062` | `CM-WV-0004` | `i0067`–`i0087` | `p.visible = iNNNN` (`78, 81`; `i0071` header) | Ch. 29 「100点(てん)満(まん)点(てん)」 (“100 Out of 100 Points”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0063` | `CM-WV-0004` | `i0088` | unnumbered | Ch. 29–30 Pochita Spacer (Twisted-Neck Pochita) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0064` | `CM-WV-0004` | `i0089`–`i0107` | `p.visible = iNNNN` (`97, 101, 105` printed) | Ch. 30 「もっとボロボロ」 (“More Battered”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0065` | `CM-WV-0004` | `i0108` | unnumbered | Ch. 30–31 Pochita Spacer (Battered Smug Pochita) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0066` | `CM-WV-0004` | `i0109`–`i0127` | `p.visible = iNNNN` (`109, 111, 119` printed) | Ch. 31 「未(み)来(らい)最(さい)高(こう)」 (“The Future Rules”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0067` | `CM-WV-0004` | `i0128` | unnumbered | Ch. 31–32 Pochita Spacer (Glasses Pochita) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0068` | `CM-WV-0004` | `i0129`–`i0147` | `p.visible = iNNNN` (`133, 145` printed) | Ch. 32 「繰(く)り返(かえ)し繰(く)り返(かえ)し」 (“Over and Over Again”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0069` | `CM-WV-0004` | `i0148`, `i0150` | unnumbered | Ch. 32–33 & Intra-Ch. 33 Parity Pochita Spacers (Zombie Pochita Parts 1 & 2, `CM-SD-0008`) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscripts) | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0070` | `CM-WV-0004` | `i0149`, `i0151`–`i0169`, `i0170` | `p.visible = iNNNN` (`i0149` painterly splash; `i0170` spacer) | Ch. 33 「作(さく)戦(せん)開(かい)始(し)」 (“Operation Start”) & Ch. 33–34 One-Eyed Pochita Spacer (`i0170`) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0071` | `CM-WV-0004` | `i0171`–`i0189` | `p.visible = iNNNN` (duplicate heading `i0171`/`i0172`; end marker `i0188` BL) | Ch. 34 「全(ぜん)員(いん)集(しゅう)合(ごう)」 (“All Together”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V04 reading](readings/CM_JP_V04_READING.md) |
| `CM-PG-0072` | `CM-WV-0004` | `i0190`–`i0191`, `i0194`–`i0199` (`i0192`–`i0193` `EXCLUDED`) | unnumbered | Post-Freeze Bonus End-Spacer & Pinup, Credits, Colophon, Jacket Flaps & Inner Boards | `ADMITTED_INSPECTED` (post-freeze) / `EXCLUDED` (`i0192`–`i0193`) | `REVIEWED_MATERIAL` (`i0190`–`i0191`, `i0194`–`i0195`, `i0197`); `NO_MATERIAL_ADDITION` (`i0196`, `i0198`–`i0199`); `EXCLUDED` (`i0192`–`i0193`) | [V04 reading](readings/CM_JP_V04_READING.md) |

### `CM-JP-V05` (`CM-WV-0005`) — `CM-COMP-0025`–`CM-COMP-0030`

| Comp ID | Witness ID | Spine Range | Count | Structural Class | Composition Description & Coverage Receipt |
|---|---|---|---:|---|---|
| `CM-COMP-0025` | `CM-WV-0005` | `i0001`–`i0006` | 6 | `COVER` / `FRONT_MATTER` / `TOC` | Front color Samurai Sword cover (`i0001`), digital fiction notice (`i0002`), monochrome Angel Devil inner title plate (`i0003`), facing editorial `CHARACTERS`/`STORY` recap (`i0004`–`i0005`, segregated from diegetic naming), and full-black `CONTENTS` (`i0006`). `6/6` inspected (`MediaResolution: "high"` + `2x` crops). |
| `CM-COMP-0026` | `CM-WV-0005` | `i0007`–`i0025`, `i0027`–`i0045`, `i0047`–`i0065` (`i0026, i0046, i0066` spacers) | 60 (`57` story + `3` spacers) | `MAIN_NARRATIVE` + `INTER_CHAPTER_ART` (Movement 1: Ch. 35–37) | Three `19`-page chapters closing the Kanagawa raid, containing four true gutter-crossing DPS `(i0042, i0043)`, `(i0052, i0053)`, `(i0058, i0059)`, `(i0064, i0065)`, slanted black-wedge diner analepsis (`i0012`–`i0014`), white cognitive-bridge exit (`i0015` P1), and three white Pochita spacers (`i0026, i0046, i0066`); `CM-FREEZE-V05-CH37` (`CONTAMINATED_PROSPECTIVE_QUARANTINED`) at `i0066`. `60/60` inspected sequentially RTL. |
| `CM-COMP-0027` | `CM-WV-0005` | `i0067`–`i0091`, `i0093`–`i0111`, `i0113`–`i0131` (`i0092, i0112, i0132` spacers) | 66 (`63` story + `3` spacers) | `MAIN_NARRATIVE` + `INTER_CHAPTER_ART` (Movement 2: Ch. 38–40) | Extended `25`-page Ch. 38 + two `19`-page chapters containing non-crossing white-void mirror pair `(i0076, i0077)`, on-panel Sawatari decapitation analepsis (`i0084`), oneiric black-margin door dream (`i0086`–`i0088`, revising `CM-V-0002.v5`), first non-Pochita solid-black title card `i0092` (`CM-V-0014.v3`), Makima cinema tear (`i0108`), Reze debut (`i0118`–`i0131`), and two white Pochita spacers (`i0112, i0132`); `CM-FREEZE-V05-CH40` at `i0132`. `66/66` inspected sequentially RTL. |
| `CM-COMP-0028` | `CM-WV-0005` | `i0133`–`i0151`, `i0153`–`i0171`, `i0173`–`i0175`, `i0177`–`i0195` (`i0152, i0172, i0176` spacers) | 63 (`60` story + `3` spacers) | `MAIN_NARRATIVE` + `INTER_CHAPTER_ART` (Movement 3: Ch. 41–43) | Two `19`-page chapters + `22`-page Ch. 43 containing black-margin Angel briefing (`i0136`–`i0137`), night-school pool & Aesop rainstorm (`i0153`–`i0167`), monochrome-converted pin-up DPS `(i0174, i0175)`, dialogue-responsive intra-chapter parity spacer `i0176` (`BLANK_SPACER`), non-crossing sonic rain bridge `(i0184, i0185)`, verbatim horizontal Cyrillic lullaby (`i0185`–`i0187`), Typhoon subjugation (`i0188`), and volume-end marker `■5未成年（完）` / `CM-FREEZE-V05-EXIT` at `i0195`. `63/63` inspected sequentially RTL. |
| `CM-COMP-0029` | `CM-WV-0005` | `i0196`–`i0199`, `i0202`–`i0207` | 10 (`5` post-freeze extras + `5` tail apparatus) | `BONUS_OMAKE` / `AUTHOR_STATEMENT` / `CREDITS` / `COLOPHON` / `SPINE_WRAP` (`POST_FREEZE_PARATEXT`) | Segregated extras inspected strictly post-`CM-FREEZE-V05-EXIT`: post-Ch. 43 Pochita spacer (`i0196`), black L-logo divider (`i0197`), 2-p. Himeno/Aki bonus strip (`i0198`–`i0199`), dust-jacket spine/flaps & author statement (`i0205`), plus tail apparatus: credits (`i0202`), duplicated-year colophon without ISBN (`i0203`), endplate (`i0204`), and lavender inner boards `(i0206, i0207)`. `10/10` inspected (+ `2x` crops). |
| `CM-COMP-0030` | `CM-WV-0005` | `i0200`–`i0201` | 2 | `ADVERTISEMENT` (`EXCLUDED`) | Unrelated Shueisha January 2020 (`2020年1月`) Jump Comics catalog advertisements (and their `2x` crops) physically quarantined outside the active frontier. `0/2` inspected across all 5 literary lanes (`EXCLUDED`). |

### `CM-JP-V05` Mapped Page-Range Receipts (`CM-PG-0073`–`CM-PG-0092`)

| Page-Range ID | Witness | Spine Span | Visible Folio Formula | Chapter / Unit | Admitted Status | Material Disposition | Full Reading |
|---|---|---|---|---|---|---|---|
| `CM-PG-0073` | `CM-WV-0005` | `i0001`–`i0006` | unnumbered | Front Cover (`i0001`), Notice, Angel Inner Title Plate, Editorial `CHARACTERS`/`STORY` & `CONTENTS` | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (`i0002` `NO_MATERIAL_ADDITION`) | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0074` | `CM-WV-0005` | `i0007`–`i0025` | `p.visible = iNNNN` (`i0025` printed) | Ch. 35 「未(み)成(せい)年(ねん)」 (“Minor”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0075` | `CM-WV-0005` | `i0026` | unnumbered | Ch. 35–36 Pochita Spacer (Sniffing `Easy revenge!` Cigarette) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0076` | `CM-WV-0005` | `i0027`–`i0045` | `p.visible = iNNNN` | Ch. 36 「日(に)本(ほん)刀(とう) VS(バーサス) チェンソー」 (“Katana vs. Chainsaw”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0077` | `CM-WV-0005` | `i0046` | unnumbered | Ch. 36–37 Pochita Spacer (Mid-Air Tumble) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0078` | `CM-WV-0005` | `i0047`–`i0065` | `p.visible = iNNNN` | Ch. 37 「電(でん)車(しゃ)・頭(あたま)・チェンソー」 (“Train, Head, Chainsaw”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0079` | `CM-WV-0005` | `i0066` | unnumbered | Ch. 37–38 Pochita Spacer (Blade-Free Elongated Hind-Leg Kick) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0080` | `CM-WV-0005` | `i0067`–`i0091` | `p.visible = iNNNN` (extended 25 pp.) | Ch. 38 「気(き)楽(らく)に復(ふく)讐(しゅう)を！」 (“Easy Revenge!”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0081` | `CM-WV-0005` | `i0092` | unnumbered | Ch. 38–39 Non-Pochita Solid-Black Title-Card Spacer (`CM-SD-0014`) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (act-break curtain) | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0082` | `CM-WV-0005` | `i0093`–`i0111` | `p.visible = iNNNN` | Ch. 39 「きっと泣(な)く」 (“Surely I Will Cry”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0083` | `CM-WV-0005` | `i0112` | unnumbered | Ch. 39–40 Pochita Spacer (Cinema Tears) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0084` | `CM-WV-0005` | `i0113`–`i0131` | `p.visible = iNNNN` | Ch. 40 「恋(こい)・花(はな)・チェンソー」 (“Love, Flower, Chainsaw”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0085` | `CM-WV-0005` | `i0132` | unnumbered | Ch. 40–41 Pochita Spacer (Chewing Charity Daisy) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0086` | `CM-WV-0005` | `i0133`–`i0151` | `p.visible = iNNNN` | Ch. 41 「嵐(あらし)の前(まえ)」 (“Before the Storm”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0087` | `CM-WV-0005` | `i0152` | unnumbered | Ch. 41–42 Pochita Spacer (Open `金玉` Notebook) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscript) | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0088` | `CM-WV-0005` | `i0153`–`i0171` | `p.visible = iNNNN` | Ch. 42 「泳(およ)ぎ方(かた)を教(おし)えて」 (“Teach Me How to Swim”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0089` | `CM-WV-0005` | `i0172`, `i0176` | unnumbered | Ch. 42–43 Kickboard Pochita Spacer & Intra-Ch. 43 Dialogue-Responsive Sweating-Indecision Parity Spacer (`CM-SD-0015`) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` (motif postscripts; `BLANK_SPACER`) | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0090` | `CM-WV-0005` | `i0173`–`i0175`, `i0177`–`i0195` | `p.visible = iNNNN` (dup. heading `i0174`; end marker `i0195`) | Ch. 43 「ジェーンは教(きょう)会(かい)で眠(ねむ)った」 (“Jane Slept in the Church”) | `ADMITTED_INSPECTED` | `REVIEWED_MATERIAL` | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0091` | `CM-WV-0005` | `i0196`–`i0199`, `i0205` | `198, 199` printed on omake | Segregated Post-Freeze Extras: Closing Pochita Spacer, Black L-Divider, Himeno/Aki Bonus Strip & Dust-Jacket Flaps | `ADMITTED_INSPECTED` (post-freeze) | `REVIEWED_MATERIAL` (`i0196`, `i0198`–`i0199`, `i0205`); `NO_MATERIAL_ADDITION` (`i0197`) | [V05 reading](readings/CM_JP_V05_READING.md) |
| `CM-PG-0092` | `CM-WV-0005` | `i0202`–`i0204`, `i0206`–`i0207` (`i0200`–`i0201` `EXCLUDED`) | unnumbered | Tail Bibliographic Apparatus (Credits, Colophon, Endplate, Lavender Inner Boards) & Excluded Jan 2020 Ads | `ADMITTED_INSPECTED` / `EXCLUDED` (`i0200`–`i0201`) | `REVIEWED_MATERIAL` (`i0202`–`i0203`); `NO_MATERIAL_ADDITION` (`i0204`, `i0206`–`i0207`); `EXCLUDED` (`i0200`–`i0201`) | [V05 reading](readings/CM_JP_V05_READING.md) |
