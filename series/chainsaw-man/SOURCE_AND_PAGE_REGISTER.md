---
title: "Chainsaw Man — Source and Page Register"
artifact_id: CM_SOURCE_REGISTER
artifact_type: source_page_register
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: CM-INITIAL
authority_scope: "Byte-verified Japanese main-manga inventory V01–V24, deterministic v1.0 spine maps, and pre-lock apparatus probe; no narrative admitted yet at C1 unlock"
source_boundary: "Byte-verified Japanese main manga V01–V24 (CM-WV-0001 to CM-WV-0024); narrative admission opens sequentially starting at V01 under CM-RUN-20261226-V01-V24"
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
| CM-JP-V01 | CM-WV-0001 | Japanese main V01 (`チェンソーマン 1`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V02 | CM-WV-0002 | Japanese main V02 (`チェンソーマン 2`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V03 | CM-WV-0003 | Japanese main V03 (`チェンソーマン 3`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V04 | CM-WV-0004 | Japanese main V04 (`チェンソーマン 4`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
| CM-JP-V05 | CM-WV-0005 | Japanese main V05 (`チェンソーマン 5`) | PRESENT_BYTES_VERIFIED | VERIFIED | AUTHORIZED_NOT_ADMITTED | NOT_STARTED |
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
| CM-WV-0001 | CM-JP-V01 | チェンソーマン 1 | 41,390,984 | `f2bc9f2da936ec787ec79c64032376417a0e631c036c592f0fa496ee1498ddd8` | 199 | 99 | 764x1200 | v1.0 | Non-narrative apparatus probe verified (`i0001`, `i0194`–`i0196`, `i0198`–`i0199`); narrative `NOT_INSPECTED` at C1 |
| CM-WV-0002 | CM-JP-V02 | チェンソーマン 2 | 39,328,339 | `f303df5223460b80ac75048dae93e5abce50a60cf1de84a1ae82f7982d6e21bb` | 199 | 99 | 764x1200 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0003 | CM-JP-V03 | チェンソーマン 3 | 41,378,051 | `bd67c2181470097104929a4958323754d1d947868f70c7bfe23238289e62fdfd` | 199 | 99 | 764x1200 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0004 | CM-JP-V04 | チェンソーマン 4 | 39,520,099 | `c2c102bdc3ab0b520dd3785ba95085d774b77a0071007c60bc9f84185c955a66` | 199 | 99 | 764x1200 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
| CM-WV-0005 | CM-JP-V05 | チェンソーマン 5 | 40,310,325 | `86c52d2c76879be11756170e7e0562c2c9019bcce3d3b08bd9062a88c5f4c469` | 207 | 103 | 764x1200 | v1.0 | Container verified; narrative `NOT_INSPECTED` |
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
