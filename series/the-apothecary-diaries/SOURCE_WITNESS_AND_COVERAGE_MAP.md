---
title: "The Apothecary Diaries — Source Witness and Coverage Map"
artifact_id: AP_SOURCE_MAP
artifact_type: source_witness_and_coverage_map
version: "1.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AP-INITIAL
authority_scope: "Accepted INITIAL source witness and coverage map; V01 admitted and closed (62/62 spines, 3,767/3,767 blocks, 17/17 illustrations); V02–V16 verified unadmitted"
source_boundary: "Admitted: Japanese V01 (AP-WV-0001, 3,264,945 B, complete); authorized unadmitted: Japanese V02–V16 (AP-WV-0002–0016); separate simplified Chinese V15 (AP-WV-ZH15, 11,003,624 B) strictly NOT_ADMITTED / EXCLUDED"
created: 2026-11-07
last_updated: 2026-12-26
---

# Source witness and coverage map

## Scope of evidence

This map binds **locally verified source witnesses** for the authorized run `AP-RUN-20261226-V01-V16` (`AP-JP-V01` through `AP-JP-V16`, original Japanese main light novels) while keeping `AP-ZH-HANS-V15` strictly `NOT_ADMITTED` and excluded from this run and from any comparison. Campaign metadata reconciliation identified the supplied range on 2026-11-07, and the historical source audit dated 2026-10-24 established baseline provenance. On **2026-12-26**, independent non-narrative container verification (`ap-epub-v1.0`) independently verified exact byte counts, SHA-256 digests (100% match to the 2026-10-24 audit hashes), ZIP CRCs (`0` errors), OPF metadata (`dc:title`, `dc:creator`, `dc:publisher`, `dc:language`, `dc:identifier`), spine XHTML parsability (`873/873` Japanese; `55/55` excluded Chinese V15), Pillow raster image decoding (`336/336` Japanese; `21/21` excluded Chinese V15), and aggregate non-narrative script distribution across all 17 untouched local EPUB archives, without exposing V01–V16 narrative prose or chapter titles.

The authoritative external evidence collection is the governed *Apothecary Diaries* source collection. Private object resolution, local paths, and full raw receipts remain in the governed private evidence plane outside Git. Public keys below bind local witness key → version ID (`AP-WV-nnnn`) → exact immutable SHA-256 digest and byte count. Per-volume spine-component and chapter mapping (`AP-COV-nnnn`) executes strictly prospectively as each volume opens.

## Historical audit, accurately bounded

The audit reports seventeen EPUBs: Japanese V01–16 and simplified Chinese V15. The originally mislabeled V15 contained Chinese prose despite retained Japanese headings/navigation or image wrappers. The audit reports script screening and distributed checks, language-tag correction and a later replacement Japanese V15. Those are the audit's findings, not independent narrative work performed here.

It reports that the Chinese witness's OPF/text-bearing language metadata and packaging were corrected, Japanese navigation/image-only wrappers were preserved, no prose or images changed, and the original was retained outside Git. The Japanese witnesses were unchanged through their audit renaming. No byte-identical archives were found. Japanese V15 and Chinese V15 nevertheless share an embedded UUID; content identity must not be inferred from that field.

The reported historical checks include ZIP CRC, manifest/spine/resource presence, XHTML/reference checks, raster decoding and full extractable-spine script screening, with three distributed text excerpts manually checked. These support the provenance statement at the historical boundary, not present remote-byte verification or exhaustive literary inspection. Japanese V12–16 retain a warning that `mimetype` is not the first ZIP member. The audit is not a full EPUBCheck or Calibre-render certification. Small illustrations and incomplete exhaustive visual QA remain limitations. It also does not certify that every later upload replicated the inspected bytes.

## Witness inventory

All 17 local EPUB containers achieved presence `RECEIVED` and byte identity `VERIFIED` on **2026-12-26** (`ap-epub-v1.0`, matching 2026-10-24 historical audit digests 17/17; `0` ZIP CRC errors; `100%` spine XHTML parse and Pillow image decode). Creator metadata attests 「日向 夏」 / 「日向夏」 (“Natsu Hyūga”; illustrator 「しのとうこ」 / 「しの　とうこ」 “Touko Shino” additionally listed in OPF `dc:creator` on V06, V10, and V12–V16) and publisher 「主婦の友社」 / 「株式会社　主婦の友社」 (“Shufunotomo Co., Ltd.”). Official publication completeness beyond supplied V01–V16 remains `UNKNOWN`.

| Local witness key | Version ID | Supplied unit | Verified bytes | Verified SHA-256 | OPF lang & kana ratio | Spine / imgs | Admission (`AP-RUN-20261226-V01-V16`) | Project inspection | Analytical closure | Material qualifier |
|---|---|---|---:|---|---|---:|---|---|---|---|
| `AP-JP-V01` | `AP-WV-0001` | Japanese V01 | 3,264,945 | `7fb8cdb5bd800f499d8c42cce5924286340477b7fbc785e6dd8091bc0dcc468a` | `ja` (`0.6843`) | 62 / 17 | `ADMITTED` (`AP-TX-0001`) | `COMPLETE_FOR_DECLARED_COMPONENTS` (`62/62` spines, `3,767/3,767` blocks, `17/17` high-res `STILL_IMAGE`) | `ACCEPTED_AT_BOUNDARY` ([V01 deep reading](readings/AP_JP_V01_READING.md)) | `mimetype` first; `0` CRC/image errors; `0` excluded preview/ad spines; paratext (`S06-I01`, `S08-I01`, `S58 P0122`, `S59`–`S61`) segregated |
| `AP-JP-V02` | `AP-WV-0002` | Japanese V02 | 3,138,198 | `c06f18af948476e17d73ed65c9cb691c105c6e124c1c89ec0d1e88218c6c0fa7` | `ja` (`0.6962`) | 55 / 20 | `AUTHORIZED_NOT_ADMITTED` | `NOT_INSPECTED` | `NOT_STARTED` | `mimetype` first; `0` CRC/image errors |
| `AP-JP-V03` | `AP-WV-0003` | Japanese V03 | 3,494,050 | `310b7f4b236d74431f0832ac30baa16cb136aa922a0920083de8e34d2be190b4` | `ja` (`0.6991`) | 53 / 18 | `AUTHORIZED_NOT_ADMITTED` | `NOT_INSPECTED` | `NOT_STARTED` | `mimetype` first; `0` CRC/image errors |
| `AP-JP-V04` | `AP-WV-0004` | Japanese V04 | 3,110,150 | `a8864a0e18232439484dac1732c6148b99fdec31e8dee2407669ee460bb66724` | `ja` (`0.7039`) | 52 / 16 | `AUTHORIZED_NOT_ADMITTED` | `NOT_INSPECTED` | `NOT_STARTED` | `mimetype` first; `0` CRC/image errors |
| `AP-JP-V05` | `AP-WV-0005` | Japanese V05 | 2,288,277 | `244d803134d93caa0ce120d98eb69d6d61c074f051bd5d13036bd79fbdb97fed` | `ja` (`0.7034`) | 52 / 22 | `AUTHORIZED_NOT_ADMITTED` | `NOT_INSPECTED` | `NOT_STARTED` | `mimetype` first; duplicate self-UUID inside own OPF only; `0` errors |
| `AP-JP-V06` | `AP-WV-0006` | Japanese V06 | 11,509,142 | `6c94ff2bf5f74a2f9ff541a20d5e7c80540c57e80a1ad8c77e8ca5c6da684476` | `ja` (`0.7036`) | 42 / 18 | `AUTHORIZED_NOT_ADMITTED` | `NOT_INSPECTED` | `NOT_STARTED` | `mimetype` first; `0` CRC/image errors |
| `AP-JP-V07` | `AP-WV-0007` | Japanese V07 | 3,483,753 | `09959171b1170b3446d83df0a947620d4b71b9cfa544576138b1d60c458dfe4f` | `ja` (`0.6977`) | 52 / 22 | `AUTHORIZED_NOT_ADMITTED` | `NOT_INSPECTED` | `NOT_STARTED` | `mimetype` first; `0` CRC/image errors |
| `AP-JP-V08` | `AP-WV-0008` | Japanese V08 | 2,757,768 | `4ef89433dedeed4b0f8af032c25ef0ffb8774d1fe665b4b401779fb777fc88a1` | `ja` (`0.6846`) | 53 / 17 | `AUTHORIZED_NOT_ADMITTED` | `NOT_INSPECTED` | `NOT_STARTED` | `mimetype` first; `0` CRC/image errors |
| `AP-JP-V09` | `AP-WV-0009` | Japanese V09 | 2,844,993 | `5e66f27097f0d48f7ae3ac23ad1937fd9bbf3cdb1030833a096433c7a4a52f7a` | `ja` (`0.6868`) | 53 / 23 | `AUTHORIZED_NOT_ADMITTED` | `NOT_INSPECTED` | `NOT_STARTED` | `mimetype` first; `0` CRC/image errors |
| `AP-JP-V10` | `AP-WV-0010` | Japanese V10 | 12,502,656 | `803a48709f461799aab7d7270d1f42146df0c6e56712da4771f8621e1d9571bc` | `ja` (`0.6846`) | 56 / 25 | `AUTHORIZED_NOT_ADMITTED` | `NOT_INSPECTED` | `NOT_STARTED` | `mimetype` first; `0` CRC/image errors |
| `AP-JP-V11` | `AP-WV-0011` | Japanese V11 | 2,421,507 | `3a30abb7ed99671c176cea3ad19232dd31406a3b1f32844f18e60131ebefebd3` | `ja` (`0.6735`) | 58 / 21 | `AUTHORIZED_NOT_ADMITTED` | `NOT_INSPECTED` | `NOT_STARTED` | `mimetype` first; `0` CRC/image errors |
| `AP-JP-V12` | `AP-WV-0012` | Japanese V12 | 13,480,610 | `3f8aae0539c20d0ee45ac34960a7baaa1432dae168408536d763b5821f57554c` | `ja` (`0.6892`) | 69 / 32 | `AUTHORIZED_NOT_ADMITTED` | `NOT_INSPECTED` | `NOT_STARTED` | Historical `mimetype`-order warning (`item/standard.opf` first); direct Python ZIP/XHTML/Pillow parse verified (`0` errors, no derivative needed) |
| `AP-JP-V13` | `AP-WV-0013` | Japanese V13 | 11,264,205 | `d1f754850836695ce3d06e14a5a2a578f0b482a30a02a40b7bbd64412360f6fd` | `ja` (`0.6730`) | 48 / 22 | `AUTHORIZED_NOT_ADMITTED` | `NOT_INSPECTED` | `NOT_STARTED` | Historical `mimetype`-order warning (`item/standard.opf` first); direct Python ZIP/XHTML/Pillow parse verified (`0` errors, no derivative needed) |
| `AP-JP-V14` | `AP-WV-0014` | Japanese V14 | 12,062,400 | `c3db78f7ff392554f7f8a4ea00188e62fcc0f7b97d771f4b88340688d0e269bb` | `ja` (`0.6755`) | 58 / 23 | `AUTHORIZED_NOT_ADMITTED` | `NOT_INSPECTED` | `NOT_STARTED` | Historical `mimetype`-order warning (`item/standard.opf` first); direct Python ZIP/XHTML/Pillow parse verified (`0` errors, no derivative needed) |
| `AP-JP-V15` | `AP-WV-0015` | Japanese V15 | 12,275,500 | `908c7491fe4cac6ad933f1268a2c00f77c55f59d0aa46c8014f6a4e819d0f79c` | `ja` (`0.6714`) | 55 / 21 | `AUTHORIZED_NOT_ADMITTED` | `NOT_INSPECTED` | `NOT_STARTED` | Historical `mimetype`-order warning (`item/standard.opf` first); shares OPF UUID `urn:uuid:38b29e0c-035b-4c10-85f2-dda3fd9204ca` with `AP-ZH-HANS-V15`; distinct SHA-256 & Japanese script verified; direct parse `0` errors |
| `AP-JP-V16` | `AP-WV-0016` | Japanese V16 | 13,010,366 | `8dbc61473c8e9da99b03aa44bba9378a29145874c7f94c1465c282d3090370b7` | `ja` (`0.6929`) | 55 / 19 | `AUTHORIZED_NOT_ADMITTED` | `NOT_INSPECTED` | `NOT_STARTED` | Historical `mimetype`-order warning (`item/standard.opf` first); direct Python ZIP/XHTML/Pillow parse verified (`0` errors, no derivative needed) |
| `AP-ZH-HANS-V15` | `AP-WV-ZH15` | Separate Chinese V15 | 11,003,624 | `69d05e83848add1090006279f3f2bc4c485740dd6cdd8db41a786eae1269c09b` | `zh-Hans` (`0.0003`) | 55 / 21 | `NOT_ADMITTED` (`EXCLUDED_FROM_RUN_AND_COMPARISON`) | `NOT_INSPECTED` | `OUT_OF_SCOPE` | Shares OPF UUID `urn:uuid:38b29e0c-035b-4c10-85f2-dda3fd9204ca` with `AP-JP-V15`; distinct SHA-256 & Chinese script verified; strictly excluded from `AP-RUN-20261226-V01-V16` |

## Operational schemas

A witness-version record must contain: local witness key; version ID; title/creator/publisher/edition and language as established, or UNKNOWN; source receipt reference; immutable digest; observed byte count; container identity; spine-map/extraction version; source category; source/derivative relation; metadata-versus-visible-text disagreement; inspection capability; verifier/date; equivalence status and evidence; superseded-version relation. Keep private acquisition details in the governed receipt and publish only eligible references.

A component coverage record must contain: `coverage_id`; witness version; verified spine/member and human section; component type (`NARRATIVE / ILLUSTRATION / FRONT_MATTER / AFTERWORD / BONUS / PREVIEW / UNRESOLVED`); intended ordering; run authorization and frontier; inspection lane; inspected extent; excluded extent and reason; full-reading route; retrieval-test route/result; outstanding debt; closure reviewer.

States are independent: presence `METADATA_REPORTED_PRESENT / RECEIVED / MISSING / UNRESOLVED`; byte identity `NOT_VERIFIED / VERIFIED / CHANGED_UNRESOLVED`; admission `NOT_ADMITTED / AUTHORIZED_NOT_ADMITTED / ADMITTED`; inspection `NOT_INSPECTED / PARTIAL / COMPLETE_FOR_DECLARED_COMPONENTS`; analytical closure `NOT_STARTED / IN_PROGRESS / ACCEPTED_AT_BOUNDARY`. Historical integrity checks never advance a different state automatically.

Reserve `AP-COV-nnnn` for actual verified components. When components become known, retain non-narrative and excluded ones so a complete spine does not disappear behind a narrative-only table.

## Admitted component coverage (`AP-COV`)

### `AP-JP-V01` (`AP-WV-0001`, SHA-256 `7fb8cdb5bd800f499d8c42cce5924286340477b7fbc785e6dd8091bc0dcc468a`, `ap-epub-v1.0`)

All `62/62` spine members (`3,767/3,767` blocks) and `17/17` manifest `STILL_IMAGE` assets were inspected verbatim (`TEXT` + high-resolution `STILL_IMAGE` after prose completion) under run `AP-RUN-20261226-V01-V16` (frontier `V01`; retrieval round-trip verified `100%` against untouched `AP-JP-V01` EPUB on `2026-12-26`; closed under `AP-TX-0001` with Independent Critical Reviewer Pass B clearance).

| Coverage ID | Witness version | Spine range | Component type | Spines / blocks / imgs | Inspection lane & extent | Full reading & retrieval status | Evidentiary boundary, exclusions & debt |
|---|---|---|---|---:|---|---|---|
| `AP-COV-0001` | `AP-WV-0001` (`AP-JP-V01`) | `S00`–`S01` | `FRONT_MATTER` | `2 / 2 / 2` (`S00-I01`, `S01-I01`) | `STILL_IMAGE` high-res (`100%`) | [V01 §1.2, §7.2](readings/AP_JP_V01_READING.md); round-trip `PASS` (`2026-12-26`) | Cover and color title frontispiece (`Kusuriya no Hitorigoto`, `Natsu Hyuuga`, `Touko Shino`, Hero Bunko); paratextual artwork/credits; `0` debt |
| `AP-COV-0002` | `AP-WV-0001` (`AP-JP-V01`) | `S02`–`S05` | `ILLUSTRATION` | `4 / 4 / 4` (`S02-I01`–`S05-I01`) | `STILL_IMAGE` high-res (`100%`, inspected post-prose) | [V01 §1.2, §7.2](readings/AP_JP_V01_READING.md); round-trip `PASS` (`2026-12-26`) | Front color *kuchi-e* scene plates (Ch. 8, Ch. 13, Ch. 3, Final Ch.); captions segregated from prose; art-vs-prose divergences audited; `0` debt |
| `AP-COV-0003` | `AP-WV-0001` (`AP-JP-V01`) | `S06`–`S08` | `FRONT_MATTER` | `3 / 3 / 3` (`S06-I01`–`S08-I01`) | `STILL_IMAGE` high-res (`100%`) | [V01 §1.2, §7.2](readings/AP_JP_V01_READING.md); round-trip `PASS` (`2026-12-26`) | Image-rendered Hero Bunko blurb (`S06-I01`, marketing `ツンデレ`/`中世` strictly segregated as non-diegetic), half-title (`S07-I01`), illustrated TOC (`S08-I01`, variant `毒味役`); `0` debt |
| `AP-COV-0004` | `AP-WV-0001` (`AP-JP-V01`) | `S09`–`S10` | `FRONT_MATTER` | `2 / 40 / 0` | `TEXT` verbatim (`100%`) | [V01 §1.2](readings/AP_JP_V01_READING.md); round-trip `PASS` (`2026-12-26`) | Text TOC (`S09`, 34 blocks, Ch. 1–31 + `終話`) and production credits/fiction disclaimer (`S10`, 6 blocks); non-diegetic paratext; `0` debt |
| `AP-COV-0005` | `AP-WV-0001` (`AP-JP-V01`) | `S11`–`S12`, `S14`–`S22`, `S24`–`S29`, `S31`–`S34`, `S36`–`S37`, `S39`–`S41`, `S43`–`S46`, `S48`–`S50`, `S52`–`S58` | `NARRATIVE` | `40 / 3,689 / 0` | `TEXT` verbatim (`100%`, 7 sequential batches, 4 intra-volume freezes) | [V01 §1–§10](readings/AP_JP_V01_READING.md); round-trip `PASS` (`2026-12-26`) | All 32 narrative chapters (Ch. 1–31 + `終話　宦《かん》官《がん》と妓《ぎ》女《じょ》`); `S58 P0122` continuation tagline segregated as non-diegetic paratext; `0` debt |
| `AP-COV-0006` | `AP-WV-0001` (`AP-JP-V01`) | `S13`, `S23`, `S30`, `S35`, `S38`, `S42`, `S47`, `S51` | `ILLUSTRATION` | `8 / 8 / 8` (`S13-I01`–`S51-I01`) | `STILL_IMAGE` high-res (`100%`) | [V01 §1.2, §7.2](readings/AP_JP_V01_READING.md); round-trip `PASS` (`2026-12-26`) | Eight interior monochrome narrative inserts (Ch. 2, 10, 15, 18, 19, 21, 24, 26); visual-vs-prose divergences audited individually; `0` debt |
| `AP-COV-0007` | `AP-WV-0001` (`AP-JP-V01`) | `S59`–`S61` | `AFTERWORD` / `BACK_MATTER` (no `あとがき` present) | `3 / 21 / 0` | `TEXT` verbatim (`100%`) | [V01 §1.2](readings/AP_JP_V01_READING.md); round-trip `PASS` (`2026-12-26`) | Author/illustrator profiles (`S59`, 6 blocks), colophon (`S60`, 9 blocks, print 2014-09-30 / e-book 2017-08-31), electronic-book notice (`S61`, 6 blocks); no afterword present; `0` debt |
| `AP-COV-0008` | `AP-WV-0001` (`AP-JP-V01`) | *(none)* | `PREVIEW` (`EXCLUDED`) | `0 / 0 / 0` | Verified zero excluded spines (`100%`) | [V01 §1.2](readings/AP_JP_V01_READING.md); round-trip `PASS` (`2026-12-26`) | Zero V02+ sample chapters or external advertisements present in `AP-JP-V01`; `S58 P0122` continuation line logged separately; `0` debt |

## Open source obligations

| Gap ID | Established limitation | Current status (2026-12-26 G1) | Effect & closure route |
|---|---|---|---|
| AP-SG-001 | Immutable current witness receipt and source-unit spine map binding | `RESOLVED_AT_G1_FOR_WITNESS_BINDING`; `OPEN_SCOPED_PER_VOLUME` for prospective chapter/component maps | All 17 local EPUBs bound to exact bytes, SHA-256, OPF language, kana screening, and `AP-WV-nnnn` keys (`ap-epub-v1.0`). Per-volume component maps (`AP-COV-nnnn`) generate strictly one volume at a time as each unit opens to prevent future-volume leakage. |
| AP-SG-002 | Japanese and Chinese V15 share embedded UUID `urn:uuid:38b29e0c-035b-4c10-85f2-dda3fd9204ca`; historical mislabel correction | `MITIGATED_STANDING_GUARDRAIL` (verified 2026-12-26) | Distinct SHA-256 digests (`908c7491...` vs `69d05e83...`), byte counts, OPF language (`ja` vs `zh-Hans`), and kana ratios (`0.6714` vs `0.0003`) independently verified; `AP-ZH-HANS-V15` locked `NOT_ADMITTED` / excluded from `AP-RUN-20261226-V01-V16`. |
| AP-SG-003 | Historical V12–16 ZIP `mimetype`-order warning (`item/standard.opf` first); no full EPUBCheck/Calibre render certification | `RESOLVED_LOCAL_PIPELINE` (quirk retained in provenance) | Untouched original V12–V16 parsed `285/285` spine XHTML and decoded `117/117` raster images via Python `zipfile`/`ElementTree`/Pillow with `0` errors; no repackaged derivative needed. Full EPUBCheck/Calibre certification remains truthfully unclaimed. |
| AP-SG-004 | Historical audit does not certify remote Drive checksums or exhaustive visual QA | `PARTIALLY_RESOLVED_BOUNDED_OPEN` (non-blocking for local run) | Local byte identity (`17/17` match to 2026-10-24 audit), full Pillow image decode (`336/336` JP; `21/21` ZH), and independent `STILL_IMAGE` inspection capability verified at G1. Remote Drive checksums remain unexposed (`ACCEPTED_BOUNDED_LIMITATION`); visual QA of interior illustrations proceeds volume-by-volume upon admission. |
| AP-SG-005 | Supplied V01–16 range is not official publication-completeness evidence; per-volume chapter map prospective | `BOUNDED_FOR_RUN_V01_V16` (publication completion remains `UNKNOWN`) | Authorized run strictly bounded to verified Japanese witnesses `AP-JP-V01`–`V16`; no claim of official series completion; chapter boundaries map prospectively at each unit admission; no implicit extension beyond `V16`. |

## Update and history rules

The source custodian proposes identity/component changes; the active series integrator owns this mutable map. Append new witness versions and retain prior identity evidence. Correct clerical metadata with a dated reason; never erase a language disagreement, packaging warning or earlier failed route. Bind coverage only after the actual inspection, and update analytical closure only with the accepted full-reading transaction. Source admission follows the entrypoint lock and authorized run, not this table.

A changed hash invalidates affected deterministic locators until equivalence and remapping are tested. A repaired ZIP is a derivative, not an invisible overwrite. Check dependency rows in the integration ledger and downgrade unsupported claim routes while unresolved.

| History ID | Date | Operation | Result and remaining limitation |
|---|---|---|---|
| AP-SH-001 | 2026-11-07 | Initialized from campaign metadata and attributed 2026-10-24 audit | Seventeen distinct reported witnesses, five explicit gaps; no narrative admitted and no live-byte verification claimed |
| AP-SH-002 | 2026-12-26 | G1 non-narrative local container verification (`ap-epub-v1.0`) across all 17 EPUBs + V01 non-narrative `S00` cover `STILL_IMAGE` capability probe | Bound `AP-WV-0001`–`0016` (`112,908,520` B, `873` spine items, `336/336` images decoded, `ja`, kana ratios `0.6714–0.7039`) and excluded `AP-WV-ZH15` (`11,003,624` B, `zh-Hans`, kana ratio `0.0003`); verified V15 UUID collision separation and V12–V16 direct untouched parsing; zero narrative prose admitted yet |
| AP-SH-003 | 2026-12-26 | `AP-TX-0001`: Admitted and closed `AP-JP-V01` (`AP-WV-0001`, SHA-256 `7fb8cdb5bd800f499d8c42cce5924286340477b7fbc785e6dd8091bc0dcc468a`) | Recorded `100%` verbatim `TEXT` + high-res `STILL_IMAGE` coverage (`62/62` spines, `3,767/3,767` blocks, `17/17` images, `AP-COV-0001`–`0008`); `0` excluded spines; paratext (`S06-I01`, `S08-I01`, `S58 P0122`, `S59`–`S61`) strictly segregated; V02–V16 remain unadmitted |
