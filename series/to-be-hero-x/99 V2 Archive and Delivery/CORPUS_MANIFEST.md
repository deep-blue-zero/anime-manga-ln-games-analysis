---
series: TBHX
project: To Be Hero X V2
artifact_type: manifest
artifact_role: release_inventory
generation: V2
status: canonical
phase: 9
version: '1.0'
scope: Season 1 · exact paths, authority fields, file roles, byte counts, whitespace words and SHA-256
source_boundary: Bilibili WEB Season 1 E01–24 in Mandarin with Simplified Chinese hardsubs. Retrospective use of the admitted evidence at cited addresses. E24 credits coda treated as paratext only.
source_scope: S01E01-S01E24
spoiler_boundary: End of Season 1
prospective_freeze: false
retrospective_hindsight: full-series
canonical_home: 99 V2 Archive and Delivery
basis_commit: 502de3de1d4269fe5f2ad1e08f6a65c4d445a77e
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
created: 2026-12-29
last_updated: 2026-12-29
revision: ARCHIVE-2026-12-29U
---

# Season 1 · Corpus manifest

The [current map](../00%20V2%20Frameworks/TBHX_CURRENT_STATE_AND_CORPUS_MAP.md#reading-order) gives the reading order and the status of the project. This inventory identifies the bytes of the analysis, the records behind it and the earlier material retained with it. The [delivery audit](DELIVERY_AUDIT.md) explains what was examined. The [source inventory](../04%20V2%20Evidence%20and%20Revision/21_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER.md#source-identities) identifies the original episode and image files separately. Those files stay outside the release.

## How to verify a copy

Keep the directory structure. First compare the ZIP and the extracted checksum file with the SHA-256 values in the separately supplied receipt. From the directory `series/to-be-hero-x` check [SHA256SUMS.txt](SHA256SUMS.txt) with the command below or a SHA-256 utility that reads the two-space format. Check the extracted bytes before opening the files in any program that rewrites line endings.

```sh
sha256sum --check "99 V2 Archive and Delivery/SHA256SUMS.txt"
```

The directory tables cover 316 files. The last table lists four release records separately. The subtotal excludes those four. Their word counts use the entire UTF-8 file, including headings, front matter, link markup and tables, split on runs of whitespace. A token in a checksum list, a CSV field or a row of data counts on exactly the same basis. This is a file measure. It cannot tell a reader how much original argument is present.

## By directory

| Directory | Files | Bytes | Words |
| --- | --- | --- | --- |
| [00 V2 Frameworks](#directory-1) | 8 | 419,423 | 50,346 |
| [01 V2 Episode Deep Readings](#directory-2) | 66 | 1,912,522 | 275,111 |
| [02 V2 Longitudinal Ledgers](#directory-3) | 11 | 1,286,910 | 182,878 |
| [03 V2 Specialist Syntheses](#directory-4) | 47 | 3,140,076 | 473,851 |
| [04 V2 Evidence and Revision](#directory-5) | 49 | 3,665,597 | 503,068 |
| [05 V2 Full Series Synthesis](#directory-6) | 1 | 283,383 | 28,484 |
| [90 V1 Historical Analysis](#directory-7) | 1 | 29,286 | 4,750 |
| [99 V2 Archive and Delivery](#directory-8) | 129 | 895,720 | 100,406 |
| [Anime bundle metadata](#directory-9) | 4 | 49,536 | 3,000 |
| Subtotal | 316 | 11,682,453 | 1,621,894 |

## How to read a row

Scope each status to the file. **C** records `canonical`, **P** records `active_provisional`, **S** records `superseded` and **H** records `historical_legacy`. **Early** means that the earlier metadata lack the full authority fields. **Plain** means that the file has no such header. The role column describes the use of the file. For example, the status of a receipt applies to its record of that delivery. A finding from a provisional evidence file still needs the decision in [Part I](../02%20V2%20Longitudinal%20Ledgers/CLAIM_REVISION_AND_CONFIDENCE_LEDGER.md).

File names are relative to the directory at the head of each table. Each link points to the named file. The [authority check](DELIVERY_AUDIT.md#authority-and-identity) distinguishes earlier terminology, receipts, revisions and current analytical uses.

<a id="directory-1"></a>

### 00 V2 Frameworks

| State | Role | File | Bytes | Words | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| C | Map | [`TBHX_CURRENT_STATE_AND_CORPUS_MAP.md`](../00%20V2%20Frameworks/TBHX_CURRENT_STATE_AND_CORPUS_MAP.md) | 231,447 | 24,651 | `1cc9ccf20c1099403690dc791bdc5ff10da5265b14186c1f9efac3a2c0fcf28c` |
| Early | Method | [`TBHX_V2_ANALYTICAL_METHOD.md`](../00%20V2%20Frameworks/TBHX_V2_ANALYTICAL_METHOD.md) | 19,959 | 2,769 | `d098a7347f95346b619f97a989024b52e9411ea942714e88fd3e7b556ebecae0` |
| C | Method | [`TBHX_V2_CHARACTER_RECONSTRUCTION_METHOD.md`](../00%20V2%20Frameworks/TBHX_V2_CHARACTER_RECONSTRUCTION_METHOD.md) | 43,919 | 6,205 | `2aba671c1b6b61aa88d1d3ab217e7f70a188fc81e580be58463d769455c2c578` |
| Early | Intake | [`TBHX_V2_CORPUS_AUDIT_AND_SOURCE_PROFILE.md`](../00%20V2%20Frameworks/TBHX_V2_CORPUS_AUDIT_AND_SOURCE_PROFILE.md) | 12,782 | 2,104 | `34e3b34ddefdede06ed07e0f9c894c50bf6f80b6b5f17a6620525bc3a21bed28` |
| Early | Intake | [`TBHX_V2_LIBRARY_BUNDLE_CATALOG.md`](../00%20V2%20Frameworks/TBHX_V2_LIBRARY_BUNDLE_CATALOG.md) | 23,868 | 3,012 | `e6a81789fb7dd0f91c4de0872a6d95f57fe0f20c21bf61a8e2832333a5a9e7bb` |
| Early | Method | [`TBHX_V2_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE.md`](../00%20V2%20Frameworks/TBHX_V2_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE.md) | 70,232 | 9,132 | `529d9a647ff8bcf3547a98890f1b4b85242d8034da8b66c194184e22c1a24b1c` |
| Early | Intake | [`TBHX_V2_PHASE_0_SOURCE_LOCK_AND_LOCATOR_CONTROL.md`](../00%20V2%20Frameworks/TBHX_V2_PHASE_0_SOURCE_LOCK_AND_LOCATOR_CONTROL.md) | 14,101 | 2,087 | `bf914a282e074bbf9b0dd8a55b3bfb7e3d357712aa594fefe9a6e40d784a821e` |
| Early | Intake | [`TBHX_V2_PHASE_0_STATUS_AND_HANDOFF.md`](../00%20V2%20Frameworks/TBHX_V2_PHASE_0_STATUS_AND_HANDOFF.md) | 3,115 | 386 | `be411c4cca21c600bfc366db0b6ad582977243bebb3a61852f4f156c523a2a94` |

<a id="directory-2"></a>

### 01 V2 Episode Deep Readings

| State | Role | File | Bytes | Words | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| Early | Earlier record | [`PHASE1_E01_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E01_DELIVERY_MANIFEST.md) | 2,042 | 180 | `468797bff2e0ca5986830ad5b6f2d1950f99fce513bb16581a945b1b9162bbba` |
| Early | Earlier record | [`PHASE1_E02_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E02_DELIVERY_MANIFEST.md) | 2,368 | 204 | `d1fd1c8f4ef2ead67de42858066b81392ccdd7d41af11a654648697f2d0664e0` |
| Early | Earlier record | [`PHASE1_E03_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E03_DELIVERY_MANIFEST.md) | 1,867 | 207 | `f5cd33bee1635ce35607630d9da1047b3f27f612173ada7cabce0e25aa0b6bbc` |
| Early | Earlier record | [`PHASE1_E04_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E04_DELIVERY_MANIFEST.md) | 2,753 | 306 | `dbde48fc2b608dfe0828764e819ba834a475105bdcee987aa186cd7dfb3fbd93` |
| Early | Earlier record | [`PHASE1_E05_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E05_DELIVERY_MANIFEST.md) | 1,868 | 189 | `faed20504f3ab2c0ac259635adc3cbacfdf834a4548fe676af16fa53ecd5f001` |
| Early | Earlier record | [`PHASE1_E06_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E06_DELIVERY_MANIFEST.md) | 1,569 | 154 | `83ca73aa0f7dfa9119d5277e572cd6b14649c2dd64008a37b93ec9ceb8cd9966` |
| C | Earlier record | [`PHASE1_E07_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E07_DELIVERY_MANIFEST.md) | 2,002 | 200 | `c58b11500db299d4a0b2a9159ae22d876a2888111e7ba0a34fbbb5374eef9221` |
| Early | Earlier record | [`PHASE1_E08_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E08_DELIVERY_MANIFEST.md) | 2,676 | 293 | `2c8a2e12c0d7f915dce57097ce68f24e22eeb61c1f61f4388932a85d93098e29` |
| Early | Earlier record | [`PHASE1_E09_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E09_DELIVERY_MANIFEST.md) | 2,805 | 298 | `6926ffc16a6f35697c399e0cf6f346b3bbef4874b2fce30779dcbca9cfa1ae35` |
| C | Earlier record | [`PHASE1_E10_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E10_DELIVERY_MANIFEST.md) | 2,839 | 316 | `e2de49ea9441a18cc2870009f52e6217cbe6fbaf729b4aca2bd3c7fccab5a844` |
| S | Earlier record | [`PHASE1_E11_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E11_DELIVERY_MANIFEST.md) | 3,063 | 344 | `98de61f19498debf2658b73405b022d92abc0ad952d0dd8f86c029ce16729aba` |
| S | Earlier record | [`PHASE1_E12_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E12_DELIVERY_MANIFEST.md) | 3,745 | 428 | `47c16319ad7ed11e524cc13cb7162764f0c18ba969f3ce61610d39e13079eb1f` |
| C | Earlier record | [`PHASE1_E13_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E13_DELIVERY_MANIFEST.md) | 4,887 | 565 | `f098f3bf4dae5ffcb5ddd47b34b124c5f43c9c40bba9d52eb1ebee46a5c9de45` |
| C | Earlier record | [`PHASE1_E14_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E14_DELIVERY_MANIFEST.md) | 3,800 | 431 | `3887bfabf96b07225994da2f27afffe74a912073cefa2068e5242a0861061d5e` |
| C | Earlier record | [`PHASE1_E15_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E15_DELIVERY_MANIFEST.md) | 4,684 | 590 | `def0a40fd763ee344313fb65017c884b8bb8f83e7c02bf4d8da23feff57fa7da` |
| Early | Earlier record | [`PHASE1_E16_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E16_DELIVERY_MANIFEST.md) | 2,037 | 221 | `843e8e94b323704c062b689b702bc52294808c2090caa05e636f0e1526e06398` |
| C | Earlier record | [`PHASE1_E17_DELIVERY_MANIFEST.md`](../01%20V2%20Episode%20Deep%20Readings/PHASE1_E17_DELIVERY_MANIFEST.md) | 4,365 | 522 | `cfbcb3dc736af1a1cfc700dcad9692d12cde7221ffdc6d3dd6905925f9d13de4` |
| Early | Reading | [`TBHX_V2_E01_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E01_DEEP_READING.md) | 77,776 | 10,669 | `4ceac0238fa009fb9b617b6a39e340917cfa61c35fdc4fa725053be6384bcfb8` |
| Early | Reading | [`TBHX_V2_E02_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E02_DEEP_READING.md) | 93,431 | 13,075 | `5587d8927ddb079b01995b5d28071a6275a2612a16096b6c66de94e4ebe59a4a` |
| Early | Reading | [`TBHX_V2_E03_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E03_DEEP_READING.md) | 72,172 | 10,751 | `c9a956c948f085916c27d32cfd4de4bd07a0c425a896cb7c6f883c33835f1c5d` |
| Early | Reading | [`TBHX_V2_E04_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E04_DEEP_READING.md) | 74,847 | 11,291 | `7e55838001625709ed2f576f8b978650b43b3100cdc6ec629cc1219c83f4ec66` |
| Plain | Earlier record | [`TBHX_V2_E04_SOURCE_GATE_AND_PROSPECTIVE_PREP.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E04_SOURCE_GATE_AND_PROSPECTIVE_PREP.md) | 10,737 | 1,515 | `e9fbba2e3f9ba6299194d5da3f3d1bdbd1a8ff3efba2656defecc585e382fca3` |
| Early | Reading | [`TBHX_V2_E05_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E05_DEEP_READING.md) | 82,278 | 12,208 | `bd6daccfdbf9789152b2ba49b7bf53e4e7d227ca4aedcf102c9f4f1abe1b3fc7` |
| Early | Reading | [`TBHX_V2_E06_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E06_DEEP_READING.md) | 53,999 | 8,086 | `00e376084a5aac6bb1e34ec1b4a43a2addd2bfb93ab9620eead6199528c6ee25` |
| C | Reading | [`TBHX_V2_E07_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E07_DEEP_READING.md) | 66,926 | 9,676 | `d83d7dbb88a2cce46fe7c04b9d25d014d5b237abf01fdae33b5192af07554031` |
| C | Reading | [`TBHX_V2_E08_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E08_DEEP_READING.md) | 68,413 | 9,947 | `5d63149c33e71aa14771b84693573e294e7c80e703722a1db42e1468b37f592c` |
| C | Reading | [`TBHX_V2_E09_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E09_DEEP_READING.md) | 65,434 | 9,587 | `c60eec4bd3a1efbf4f0c5bff2cffcd0b4a67510d8a55e77e4e5414e56a25013f` |
| C | Reading | [`TBHX_V2_E10_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E10_DEEP_READING.md) | 82,274 | 12,040 | `61791a9fe2f35a40654b09c9727892970d9bc9f3f06168ef1d5f4c5f6eb6bfea` |
| C | Reading | [`TBHX_V2_E11_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E11_DEEP_READING.md) | 73,971 | 10,496 | `214bf592e9dc231804b3f86fcb89d0e82eef292e1e77b9bf6a05239d4d16396b` |
| C | Reading | [`TBHX_V2_E12_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E12_DEEP_READING.md) | 64,647 | 9,043 | `07255d1b345b9ad98767661e7626d67573f618a5a8cbaffa4e0e38e7f54d651b` |
| C | Reading | [`TBHX_V2_E13_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E13_DEEP_READING.md) | 58,100 | 8,421 | `b8bc689a959ee47d3ac39ed7fb227cd434b843705607cf9be61072eaad53db8e` |
| C | Reading | [`TBHX_V2_E14_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E14_DEEP_READING.md) | 53,301 | 7,637 | `a2dbffd10d6b84f31748c706bcd92d25b56085a093af63c287bb40ac8e8978a7` |
| C | Reading | [`TBHX_V2_E15_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E15_DEEP_READING.md) | 59,998 | 8,609 | `9cf951eea05f8bf2ef0f28f9500c2f5145f7c604e253b5dca4e4b0291b91c4fb` |
| C | Reading | [`TBHX_V2_E16_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E16_DEEP_READING.md) | 56,686 | 8,155 | `1eae1b5aef02c758348266b4274f63a513dfec143539a8a17a619ee47cdd052f` |
| C | Reading | [`TBHX_V2_E17_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E17_DEEP_READING.md) | 53,795 | 7,554 | `98cee7ba8365570f78f444e31be8cb4e12814e19c63b36e8ccd0e8a362c41a9a` |
| C | Reading | [`TBHX_V2_E18_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E18_DEEP_READING.md) | 70,061 | 10,187 | `ced3312a09eb1d82a307484d053feaf6bc65ce6435e82eeef8934df1631de1e1` |
| C | Reading | [`TBHX_V2_E19_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E19_DEEP_READING.md) | 67,107 | 9,955 | `9220ca104f3d64de312a18e6f9fb009afd9f1d48a15fa1a5511184a9be8434c1` |
| C | Reading | [`TBHX_V2_E20_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E20_DEEP_READING.md) | 72,746 | 10,536 | `75b767a2898ba9d702ca9c4cf130eb17b9805bff9d5eb70df165b0846d5c5400` |
| C | Reading | [`TBHX_V2_E21_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E21_DEEP_READING.md) | 65,253 | 9,679 | `d844302ea06be1edcf26a2c7e02b911b380dbec8220293cd715f7cc0318d0e10` |
| C | Reading | [`TBHX_V2_E22_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E22_DEEP_READING.md) | 64,226 | 9,519 | `84aa168f51ce7f6a3d0494cbc1c1e92935b24bc586b70921bab8f110f24fce2b` |
| C | Reading | [`TBHX_V2_E23_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E23_DEEP_READING.md) | 68,173 | 10,056 | `c08b8b09de1beb79f7ed70e7dc5ec1ff6c658ab83c1056e0ebce562d516a1ba1` |
| C | Reading | [`TBHX_V2_E24_DEEP_READING.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_E24_DEEP_READING.md) | 99,534 | 14,346 | `9eb0f8e44d2f5cdd019c29958c07126e5b645485b770420043c7f0f086ffde9c` |
| Early | Earlier record | [`TBHX_V2_PHASE1_E01_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E01_HANDOFF.md) | 2,077 | 284 | `4832bfd25c8e9a024fa929a356a6237fe00f38ebe81664bee67798522255285e` |
| Early | Earlier record | [`TBHX_V2_PHASE1_E02_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E02_HANDOFF.md) | 2,913 | 402 | `8086b31321fd7a065cae85eb60b4540c1fe45ee6d84523b098555804007ace0f` |
| Early | Earlier record | [`TBHX_V2_PHASE1_E03_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E03_HANDOFF.md) | 3,680 | 528 | `048195767d18832e0a23cc33bf51d53788d20f141b09f88f5943a1e2c691eea4` |
| Early | Earlier record | [`TBHX_V2_PHASE1_E04_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E04_HANDOFF.md) | 6,177 | 894 | `06a09ff313688a25d5822de8b9703601137d59fc6792cb95107724da887c8997` |
| Early | Earlier record | [`TBHX_V2_PHASE1_E05_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E05_HANDOFF.md) | 4,988 | 722 | `cee2f6a135e193c2165b1b001054a6dba63f1248afc60abbdb6ed74cdb9424cf` |
| Early | Earlier record | [`TBHX_V2_PHASE1_E06_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E06_HANDOFF.md) | 4,815 | 677 | `981b984574ae1eeb333e8527df446de2ec8c8c205b924d08d193b93c1e4bc5d5` |
| C | Earlier record | [`TBHX_V2_PHASE1_E07_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E07_HANDOFF.md) | 6,604 | 939 | `1cc3c5fd3190889df21c9495e210f7e94280ed9c61737ede046445a59523a7e3` |
| C | Earlier record | [`TBHX_V2_PHASE1_E08_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E08_HANDOFF.md) | 8,775 | 1,226 | `278873e9e44242717a736a16c904b29f51441baa209f706be8d0acea31a73537` |
| Early | Earlier record | [`TBHX_V2_PHASE1_E09_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E09_HANDOFF.md) | 8,797 | 1,280 | `7ee55b07eeb51d6867ff28ebc084cf25242d20975083444bdad2a1a60e44de55` |
| P | Earlier record | [`TBHX_V2_PHASE1_E10_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E10_HANDOFF.md) | 5,232 | 730 | `74bcb023eb24550bf2796b7b0d668287a8c5820195df53cc463ce77b1e37e689` |
| S | Earlier record | [`TBHX_V2_PHASE1_E11_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E11_HANDOFF.md) | 9,914 | 1,353 | `89f334fd3f50c7ec11fe0f070fa8fb91763a82e4c9bbb696ac29fcd765a7375c` |
| S | Earlier record | [`TBHX_V2_PHASE1_E12_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E12_HANDOFF.md) | 9,579 | 1,314 | `323e77516ba6e841add0ca871b2a52d83166d0464c566c5935522de3ba1aecde` |
| S | Earlier record | [`TBHX_V2_PHASE1_E13_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E13_HANDOFF.md) | 11,330 | 1,607 | `e82a8c83cc2288863d445fcec4725674dc29f840b8c448effdab8ab3f1e3d79c` |
| S | Earlier record | [`TBHX_V2_PHASE1_E14_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E14_HANDOFF.md) | 8,007 | 1,108 | `eea20198fb36b322819049cc045d15da1349470053ebc82c21e09c04e29d0b63` |
| P | Earlier record | [`TBHX_V2_PHASE1_E15_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E15_HANDOFF.md) | 18,054 | 2,610 | `0978b8c118726c527556f26e16b0a7db112f0e7a11d642c18dfef20ebb7dfc20` |
| P | Earlier record | [`TBHX_V2_PHASE1_E16_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E16_HANDOFF.md) | 9,225 | 1,299 | `fbe09c3176a497ccf8d993e88fa75eb380f00e8e65bdd47a970440e5029c02a3` |
| C | Earlier record | [`TBHX_V2_PHASE1_E17_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E17_HANDOFF.md) | 9,847 | 1,402 | `cd1383f60fc38f13f6c4f48d0af1c6cbd10acbd7a212975afd2422e45ac7c058` |
| C | Earlier record | [`TBHX_V2_PHASE1_E18_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E18_HANDOFF.md) | 15,271 | 2,241 | `cb700dfa63e19c652f7b1c31614f2b21e07f843d0344b221df3101d23950958d` |
| C | Earlier record | [`TBHX_V2_PHASE1_E19_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E19_HANDOFF.md) | 12,248 | 1,771 | `985c867731b6aef94a714b767d43047148652932ed81f09b7b49e3212dfe0c7c` |
| C | Earlier record | [`TBHX_V2_PHASE1_E20_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E20_HANDOFF.md) | 3,783 | 561 | `749d4e2b97c8956d798473085f617d4e73b7ca83f919a15685bd9192cb3cce80` |
| C | Earlier record | [`TBHX_V2_PHASE1_E21_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E21_HANDOFF.md) | 12,359 | 1,811 | `2b654cea972fcac67e56ab79c89752fa7f28eefa55ad1ba3f7fe1bba985aaa41` |
| C | Earlier record | [`TBHX_V2_PHASE1_E22_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E22_HANDOFF.md) | 3,462 | 503 | `8b2e7c47ac8d84e85357541c2c0129f04eb9b5815d215678eb01f3c82be46739` |
| S | Earlier record | [`TBHX_V2_PHASE1_E23_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E23_HANDOFF.md) | 5,294 | 744 | `f3fd3a94e4a0997b049879976cbff72962a060cfcf08e010257eaaf449dbfa6b` |
| C | Earlier record | [`TBHX_V2_PHASE1_E24_HANDOFF.md`](../01%20V2%20Episode%20Deep%20Readings/TBHX_V2_PHASE1_E24_HANDOFF.md) | 4,836 | 619 | `21de9e081705bbed5bcd01130d5a93485c7f51a258815e488db91bf6868d80f4` |

<a id="directory-3"></a>

### 02 V2 Longitudinal Ledgers

| State | Role | File | Bytes | Words | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| Early | Ledger | [`BROADCAST_ORDER_AND_DIEGETIC_CHRONOLOGY_LEDGER.md`](../02%20V2%20Longitudinal%20Ledgers/BROADCAST_ORDER_AND_DIEGETIC_CHRONOLOGY_LEDGER.md) | 97,636 | 14,235 | `43847ff0be06f0d25a93c5f868a1a32eb77d140df0c171dae4fb0a2f4cb64f1e` |
| Early | Ledger | [`CHARACTER_RELATIONSHIP_AND_RECOGNITION_LEDGER.md`](../02%20V2%20Longitudinal%20Ledgers/CHARACTER_RELATIONSHIP_AND_RECOGNITION_LEDGER.md) | 109,262 | 16,052 | `0a816b5403f320d3481875975cf7fa71b73360e5fbd74a44e651eb0f4c5ee67c` |
| C | Ledger | [`CHINESE_LANGUAGE_VOICE_AND_NAMING_LEDGER.md`](../02%20V2%20Longitudinal%20Ledgers/CHINESE_LANGUAGE_VOICE_AND_NAMING_LEDGER.md) | 122,710 | 16,288 | `53d63f4d4669fbcaf9b4895323cf07fbf1cd45ca1434365cb258904f5f99c613` |
| C | Register | [`CLAIM_REVISION_AND_CONFIDENCE_LEDGER.md`](../02%20V2%20Longitudinal%20Ledgers/CLAIM_REVISION_AND_CONFIDENCE_LEDGER.md) | 217,187 | 31,405 | `144a247dd5fad9a7630df2ecb5d2d17cb933ae1d4a8209bcff600192ea84a5b3` |
| Early | Ledger | [`HERO_IMAGE_PERSONHOOD_AND_IDENTITY_LEDGER.md`](../02%20V2%20Longitudinal%20Ledgers/HERO_IMAGE_PERSONHOOD_AND_IDENTITY_LEDGER.md) | 90,144 | 13,062 | `7263bcf23f28d07e9bd84e5d4e48e932ed3f0c0bae94ae2e5b0783b5c4720049` |
| Early | Ledger | [`INSTITUTIONS_MEDIA_RANKINGS_AND_POLITICAL_ECONOMY_LEDGER.md`](../02%20V2%20Longitudinal%20Ledgers/INSTITUTIONS_MEDIA_RANKINGS_AND_POLITICAL_ECONOMY_LEDGER.md) | 108,929 | 15,087 | `6b1608a340d60856ba2274bfdcf5247cc3f52ee899b259669c218856802973c5` |
| Early | Ledger | [`PUBLIC_NARRATIVE_PRIVATE_EVENT_LEDGER.md`](../02%20V2%20Longitudinal%20Ledgers/PUBLIC_NARRATIVE_PRIVATE_EVENT_LEDGER.md) | 97,583 | 14,289 | `0eeafa1978fc3df28c9badf6885c6cd9d346437d52a0b0d15bfa836b1212d650` |
| P | Ledger | [`TBHX_X_REPRESENTATIONAL_SOVEREIGNTY_LEDGER.md`](../02%20V2%20Longitudinal%20Ledgers/TBHX_X_REPRESENTATIONAL_SOVEREIGNTY_LEDGER.md) | 27,334 | 3,939 | `d17b33d2d25211644156fdc36a965bf0a0fb8fe014692b3bc55be2774f476ddf` |
| Early | Ledger | [`TRUST_FEAR_AND_POWER_MECHANICS_LEDGER.md`](../02%20V2%20Longitudinal%20Ledgers/TRUST_FEAR_AND_POWER_MECHANICS_LEDGER.md) | 119,380 | 16,853 | `1cfae4f15f4187ff9d49c2887c5e3ab954006826c2111ba67b6e5a401a80e933` |
| C | Revision | [`V1_TO_V2_REVISION_LEDGER.md`](../02%20V2%20Longitudinal%20Ledgers/V1_TO_V2_REVISION_LEDGER.md) | 140,051 | 18,995 | `5acfd723cf89ef8d33e8b9bd3ca694d4cda8a84cbf5613c4c90de386ebae2ed0` |
| C | Ledger | [`VISUAL_AUDIO_MOTIF_AND_FORM_LEDGER.md`](../02%20V2%20Longitudinal%20Ledgers/VISUAL_AUDIO_MOTIF_AND_FORM_LEDGER.md) | 156,694 | 22,673 | `6e44bb98188c93d25e46d1c82629e0d3196a0bfbc6358950e34ede318accc9bc` |

<a id="directory-4"></a>

### 03 V2 Specialist Syntheses

| State | Role | File | Bytes | Words | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| C | Study | [`01 Characters and Relationships/06_LIN_LING_NICE_MOON_AND_THE_REPLACEMENT_HERO.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/06_LIN_LING_NICE_MOON_AND_THE_REPLACEMENT_HERO.md) | 147,218 | 22,332 | `1c5439cf3d9d846ebc34dd08d97301dc46095f3c8e324b376baa17825dcc5ca9` |
| C | Study | [`01 Characters and Relationships/07_YANG_CHENG_ESOUL_POMELO_AND_INHERITED_HEROISM.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/07_YANG_CHENG_ESOUL_POMELO_AND_INHERITED_HEROISM.md) | 78,483 | 11,818 | `7550f3f998ac7f393b2d3bb0201fbae559000edb9de7daeea804532ebb0bd3cb` |
| C | Study | [`01 Characters and Relationships/08_LUCKY_CYAN_HOPE_SURVIVORHOOD_AND_PUBLIC_NEED.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/08_LUCKY_CYAN_HOPE_SURVIVORHOOD_AND_PUBLIC_NEED.md) | 81,582 | 12,304 | `f11e697e36b00ddf518cedcbdf96f5502bc02b6bff9016201fcc7cc7b6731812` |
| C | Study | [`01 Characters and Relationships/09_QUEEN_ORDER_GOVERNANCE_SOLITUDE_AND_REFORM.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/09_QUEEN_ORDER_GOVERNANCE_SOLITUDE_AND_REFORM.md) | 87,445 | 13,041 | `1f13565230d84e691b99a95fa4df9bfc78ea916522a583e6a2cca7a11e9f220e` |
| C | Study | [`01 Characters and Relationships/10_LUO_LI_CUTENESS_TECHNOLOGY_GRIEF_AND_SELF_AUTHORSHIP.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/10_LUO_LI_CUTENESS_TECHNOLOGY_GRIEF_AND_SELF_AUTHORSHIP.md) | 101,901 | 15,488 | `9c82dd2f834959af95289d5a0f90c7382cf6cfdd52a017a7d3cfc3252345a7fa` |
| C | Study | [`01 Characters and Relationships/11_GHOSTBLADE_SILENCE_VIOLENCE_FATHERHOOD_AND_REFUSAL.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/11_GHOSTBLADE_SILENCE_VIOLENCE_FATHERHOOD_AND_REFUSAL.md) | 87,941 | 13,685 | `62042abf502f1cfc0e4f18f386778689d674f345d5a70c04aa1486acf24e2035` |
| C | Study | [`01 Characters and Relationships/12_LITTLE_JOHNNY_BIG_JOHNNY_FAMILY_MONSTERHOOD_AND_RECOGNITION.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/12_LITTLE_JOHNNY_BIG_JOHNNY_FAMILY_MONSTERHOOD_AND_RECOGNITION.md) | 71,690 | 10,617 | `036b83911161bc3cd6ac559994a4e253eb93b34da629c2b394da0e7fcbfe106c` |
| C | Study | [`01 Characters and Relationships/13_DRAGON_BOY_SMILE_PAIN_FEAR_AND_PUNITIVE_HEROISM.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/13_DRAGON_BOY_SMILE_PAIN_FEAR_AND_PUNITIVE_HEROISM.md) | 98,209 | 14,917 | `c301e03fc97aeab193e551d37bd57a6dae0d3800d0e23fd2705f259e4aa3785a` |
| C | Study | [`01 Characters and Relationships/14_AHU_LOCAL_HEROISM_BELIEF_MYTH_AND_MISRECOGNITION.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/14_AHU_LOCAL_HEROISM_BELIEF_MYTH_AND_MISRECOGNITION.md) | 91,030 | 13,734 | `2717040e38d141cbd011e22dfcc906b55bdd18563b0b9a79cdb1e28b6e5f86bc` |
| C | Study | [`01 Characters and Relationships/15_X_ZERO_GODHOOD_FATE_AND_THE_LIMIT_OF_PUBLIC_WILL.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/15_X_ZERO_GODHOOD_FATE_AND_THE_LIMIT_OF_PUBLIC_WILL.md) | 102,260 | 15,547 | `be4ec67101876b025aaaab79d49a43f29aafb9b93989a6d4384b51a3554fb6ab` |
| C | Study | [`01 Characters and Relationships/16_CROSS_ARC_RELATIONSHIPS_ALLIANCES_MENTORSHIP_AND_RECOGNITION.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/16_CROSS_ARC_RELATIONSHIPS_ALLIANCES_MENTORSHIP_AND_RECOGNITION.md) | 95,670 | 13,847 | `4336a3f3e5b04bc38de5de4940d13cf594ae8b98972b73065ce6fe11262af6fb` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_A_SHENG_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_A_SHENG_CHARACTER_MONOGRAPH.md) | 28,783 | 4,600 | `f3121cc07149bdea8a0d6b819e2b48810d54dbffe760d2ac4e59cb321ea2e9ba` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_BOSS_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_BOSS_CHARACTER_MONOGRAPH.md) | 12,188 | 1,739 | `aae35c273e303842ba9b4b36ad59e318773309a3e80d8abc3c3285a393740408` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_DA_HU_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_DA_HU_CHARACTER_MONOGRAPH.md) | 12,473 | 1,899 | `95cf4ce6793cf00598762ed15bf998c93470646ed9db12908db6db6513157853` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_DA_XIONG_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_DA_XIONG_CHARACTER_MONOGRAPH.md) | 17,466 | 2,633 | `f8a5ef74a617ec34298c3973221219b172e16238297536d34dde8f92621e0dbf` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_DJ_SHINDIG_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_DJ_SHINDIG_CHARACTER_MONOGRAPH.md) | 28,796 | 4,373 | `9fc8034574c34c6476b21d1e6852d315009f751501f1d80779375bdf844ac51d` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_FIRM_MAN_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_FIRM_MAN_CHARACTER_MONOGRAPH.md) | 12,425 | 1,832 | `5e543d49a979e794cc4e5b4412110091f4a349c89291b833bedd74926b48ea72` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_GLIMMER_LAB_SUPERVISOR_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_GLIMMER_LAB_SUPERVISOR_CHARACTER_MONOGRAPH.md) | 13,620 | 1,990 | `0a368b0d292d8be6321b6a518c2ac4baec8fbcaca5cb44631c06f04155495e0f` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_GRANNY_WANG_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_GRANNY_WANG_CHARACTER_MONOGRAPH.md) | 18,367 | 2,775 | `14db2012cb06d7fad0624255c0f2fe4ac6353fce3fc12f132c9bfe792c5ec22d` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_JUAN_JIE_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_JUAN_JIE_CHARACTER_MONOGRAPH.md) | 17,616 | 2,699 | `277adf1c43ee610378ea00b667034fbddd1d22409c9f030613a8e13cde7e9a39` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_KEN_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_KEN_CHARACTER_MONOGRAPH.md) | 17,594 | 2,591 | `8a061e8ef9e119ea7a620dbca9ff7509d82f296ad824d399fe98304bba176193` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_LIU_ZHEN_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_LIU_ZHEN_CHARACTER_MONOGRAPH.md) | 28,229 | 4,394 | `131d39ee11a1b5b2f58a27fd221691028531faf9c27a93a67c99955e809666ce` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_MICKY_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_MICKY_CHARACTER_MONOGRAPH.md) | 31,131 | 4,770 | `c155aabfd6731dd554a40a0abd3ed279af508270587935cdc911f65f2c9e7021` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_ORPHANAGE_DIRECTOR_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_ORPHANAGE_DIRECTOR_CHARACTER_MONOGRAPH.md) | 21,252 | 3,407 | `d1dbabf1b7b1ce25d67ffc1eba7e06c0c0482d6398d3357fd09f915e424d3950` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_QISHI_AND_GOD_EYE_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_QISHI_AND_GOD_EYE_CHARACTER_MONOGRAPH.md) | 16,774 | 2,472 | `8f8c9ddefe08dda3d6fcde43444451bdd261e02630de83bb4461d4174bb79c19` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_SHANG_DE_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_SHANG_DE_CHARACTER_MONOGRAPH.md) | 24,833 | 3,802 | `c9191b43e1e6ed5d423808c977b79cec69471d86ff338432860e370805a0ecf9` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_SUPERVISOR_ZHAO_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_SUPERVISOR_ZHAO_CHARACTER_MONOGRAPH.md) | 16,199 | 2,465 | `589eaf7fcf1e94800c933d076f5bd0bd11395d1049c1047a5e9a749a2795b961` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_VETERAN_E_SOULS_REPRESENTATIVE_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_VETERAN_E_SOULS_REPRESENTATIVE_CHARACTER_MONOGRAPH.md) | 14,900 | 2,199 | `714e7d008f21aef76e2c4ccfead4063eb38fa5cdc88fa574e743d63a724fe9d6` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_VORTEX_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_VORTEX_CHARACTER_MONOGRAPH.md) | 26,793 | 4,114 | `d95084abfad9de63e4a6b1b3158e8bee6382606aeb4bd2389f871ea902bd2172` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_WANG_NUONUO_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_WANG_NUONUO_CHARACTER_MONOGRAPH.md) | 31,274 | 4,889 | `4016d77da4582e7984a6088b8de0bcbcfdd73045460110cbfb14db2d257365c5` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_WOLF_GIRL_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_WOLF_GIRL_CHARACTER_MONOGRAPH.md) | 10,916 | 1,615 | `4a06df6670e1f4ab7f4377f8efc871696c6ecd8324a50787d491421265d1d609` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_WOMAN_ABOVE_THE_ICE_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_WOMAN_ABOVE_THE_ICE_CHARACTER_MONOGRAPH.md) | 14,554 | 2,225 | `d95e0f77c9e637547b7b3fec4962cde4c5b154b058b48f39b97674ba33e5e2cc` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_WOMAN_WITH_THE_TABLET_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_WOMAN_WITH_THE_TABLET_CHARACTER_MONOGRAPH.md) | 12,395 | 1,896 | `3e86c23fa0cf567df1d7038330d785b4f050ea560746fe0ee736e5dd3d1ce586` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_WRECK_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_WRECK_CHARACTER_MONOGRAPH.md) | 12,644 | 1,843 | `f017dee716cce236461cfad1a8276a6da9ec5ade762fa28329471678fe141a0b` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_XIAO_QIANGS_MOTHER_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_XIAO_QIANGS_MOTHER_CHARACTER_MONOGRAPH.md) | 15,618 | 2,381 | `5a04b2267b94858281afe8304edd8057d41f27e230a5ef6b372dc59017c09169` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_XINYA_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_XINYA_CHARACTER_MONOGRAPH.md) | 34,001 | 5,516 | `f8cb3e55dc737ffa070b3f7330ec5ab9958048fda8ecadeaf131fcd389001dff` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_YAN_MO_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_YAN_MO_CHARACTER_MONOGRAPH.md) | 31,166 | 4,941 | `5410c052172f384c3c8af48c7d9103954f434027e1ba716ce4471892c4e78bc0` |
| C | Portrait | [`01 Characters and Relationships/TBHX_V2_ZAC_CHARACTER_MONOGRAPH.md`](../03%20V2%20Specialist%20Syntheses/01%20Characters%20and%20Relationships/TBHX_V2_ZAC_CHARACTER_MONOGRAPH.md) | 24,231 | 3,604 | `a9470a68e9cdb27fdc347af959fb5203aa26e5da706a7fdad2b5a6b2a788a4d7` |
| C | Study | [`02 Systems Institutions and Themes/01_NARRATIVE_ARCHITECTURE_CHRONOLOGY_PERSPECTIVE_AND_RECONTEXTUALIZATION.md`](../03%20V2%20Specialist%20Syntheses/02%20Systems%20Institutions%20and%20Themes/01_NARRATIVE_ARCHITECTURE_CHRONOLOGY_PERSPECTIVE_AND_RECONTEXTUALIZATION.md) | 90,041 | 13,158 | `d11675974f379fc2857657b560a2bc6904694100d58585ff1d659f4259a63a26` |
| C | Study | [`02 Systems Institutions and Themes/02_TRUST_FEAR_POWER_AND_SOCIAL_ONTOLOGY.md`](../03%20V2%20Specialist%20Syntheses/02%20Systems%20Institutions%20and%20Themes/02_TRUST_FEAR_POWER_AND_SOCIAL_ONTOLOGY.md) | 95,586 | 13,804 | `76752f64dcfcb5af0567e86ab8daecf64b9b5dedf4df1013a9dbdb218bee09c3` |
| C | Study | [`02 Systems Institutions and Themes/03_HEROISM_POWER_LEGITIMACY_DIGNITY_AND_COERCION.md`](../03%20V2%20Specialist%20Syntheses/02%20Systems%20Institutions%20and%20Themes/03_HEROISM_POWER_LEGITIMACY_DIGNITY_AND_COERCION.md) | 86,767 | 12,383 | `56174352fb7c8fb61d57e751ce21383af2b190b1362d4266dd7094a25dd72db5` |
| C | Study | [`02 Systems Institutions and Themes/04_AGENCIES_COMMISSION_RANKINGS_MEDIA_RESEARCH_AND_POLITICAL_ECONOMY.md`](../03%20V2%20Specialist%20Syntheses/02%20Systems%20Institutions%20and%20Themes/04_AGENCIES_COMMISSION_RANKINGS_MEDIA_RESEARCH_AND_POLITICAL_ECONOMY.md) | 98,505 | 13,757 | `761d87eb5d1d6f31ac7e814525a000f4bb51acdfd3d922a52f342e19fd088fa7` |
| C | Study | [`02 Systems Institutions and Themes/05_PUBLIC_NARRATIVE_BRANDING_CELEBRITY_MYTH_AND_COLLECTIVE_BELIEF.md`](../03%20V2%20Specialist%20Syntheses/02%20Systems%20Institutions%20and%20Themes/05_PUBLIC_NARRATIVE_BRANDING_CELEBRITY_MYTH_AND_COLLECTIVE_BELIEF.md) | 77,904 | 11,198 | `44b229333f239b573210bcfb8d460e4d40a582b61f3658dbd0e68acc6a3a425b` |
| C | Study | [`03 Language Audio and Visual Form/17_MANDARIN_DIALOGUE_VOICE_NAMING_REGISTER_AND_JAPANESE_REFERENCE_AUDIT.md`](../03%20V2%20Specialist%20Syntheses/03%20Language%20Audio%20and%20Visual%20Form/17_MANDARIN_DIALOGUE_VOICE_NAMING_REGISTER_AND_JAPANESE_REFERENCE_AUDIT.md) | 128,918 | 18,388 | `dc4625dfe1ba7de2a67f2368830bd3d39ed8ae1ff5a167859bd98b2cd9d13931` |
| C | Study | [`03 Language Audio and Visual Form/18_VISUAL_FORM_ANIMATION_MODES_COLOR_EDITING_SCREENS_AND_SPECTACLE.md`](../03%20V2%20Specialist%20Syntheses/03%20Language%20Audio%20and%20Visual%20Form/18_VISUAL_FORM_ANIMATION_MODES_COLOR_EDITING_SCREENS_AND_SPECTACLE.md) | 108,246 | 17,726 | `5263b6967c590b0e158586e84335350d6e6ec1f5eb28404f7389c670fbdb51d9` |
| C | Study | [`03 Language Audio and Visual Form/19_MUSIC_SOUND_SILENCE_PERFORMANCE_AND_THE_PUBLIC_VOICE.md`](../03%20V2%20Specialist%20Syntheses/03%20Language%20Audio%20and%20Visual%20Form/19_MUSIC_SOUND_SILENCE_PERFORMANCE_AND_THE_PUBLIC_VOICE.md) | 138,333 | 22,675 | `656cbd1acbe6e54ec7248e094a65badc55c8f7d61e5a36f162600a4bb39d78e2` |
| C | Study | [`03 Language Audio and Visual Form/20_CHARACTER_BEHAVIOR_PERSONALITY_SPEECH_AND_SITUATIONAL_MODELING_REFERENCE.md`](../03%20V2%20Specialist%20Syntheses/03%20Language%20Audio%20and%20Visual%20Form/20_CHARACTER_BEHAVIOR_PERSONALITY_SPEECH_AND_SITUATIONAL_MODELING_REFERENCE.md) | 726,109 | 109,768 | `625b269ad95f0fda059e17e9719e93fbc58a93c6768da3c860998e4d126f4baf` |

<a id="directory-5"></a>

### 04 V2 Evidence and Revision

| State | Role | File | Bytes | Words | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| C | Locator | [`21_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/21_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER.md) | 586,682 | 47,876 | `0215af516c4f3b898ce331e4ffb3b170678ef3c81bd2919c241067dc3516e878` |
| C | Revision | [`22_V1_TO_V2_REVISION_AND_CONFIDENCE_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/22_V1_TO_V2_REVISION_AND_CONFIDENCE_AUDIT.md) | 105,559 | 8,117 | `3d0ec20c3fc33c8338042453709011ef907241367db1c4317243a381a8e26d0b` |
| C | Validation | [`Character Reconstruction Validation/TBHX_V2_DOCUMENT_20_SEASON_1_RETROSPECTIVE_VALIDATION.md`](../04%20V2%20Evidence%20and%20Revision/Character%20Reconstruction%20Validation/TBHX_V2_DOCUMENT_20_SEASON_1_RETROSPECTIVE_VALIDATION.md) | 234,272 | 30,939 | `275f6e38695e007ce3121ac047a76c1813562619c74f03650e7c138d44bb9e9f` |
| C | Comparison | [`TBHX_COMPARATIVE_REFERENCE_MATRICES_AND_OPEN_QUESTIONS.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_COMPARATIVE_REFERENCE_MATRICES_AND_OPEN_QUESTIONS.md) | 88,254 | 6,483 | `ef59eee6e6c8d6f9fb411fe781e6ff6257f4d0803bc758b4ed9ab5269114362d` |
| C | Names | [`TBHX_NAME_LOCALIZATION_CROSSWALK.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_NAME_LOCALIZATION_CROSSWALK.md) | 127,886 | 16,730 | `e1f057d4715be1c7fc5fe9b04dd5dfea5532648980da05eadecb4c457e580ed0` |
| C | Evidence | [`TBHX_V2_CHARACTER_RECONSTRUCTION_EVIDENCE_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_CHARACTER_RECONSTRUCTION_EVIDENCE_LEDGER.md) | 458,235 | 81,585 | `2a554f0615a69550760090ce3f16c088c8bcc0e97713c32ffa59b5e713f174b3` |
| P | Stage record | [`TBHX_V2_E18-E19_CLAIM_REVISION_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E18-E19_CLAIM_REVISION_LEDGER.md) | 8,987 | 1,320 | `889d6d166388669a2e81351c67cbdb27ed04c169cce6046cf1ba1125c7e3f6cf` |
| S | Stage record | [`TBHX_V2_E18-E20_CLAIM_REVISION_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E18-E20_CLAIM_REVISION_LEDGER.md) | 25,101 | 3,701 | `1fbdae01933412370b159917c446bd9e6841c5e9f460805bd37474ebfe0d391f` |
| S | Stage record | [`TBHX_V2_E18-E21_CLAIM_REVISION_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E18-E21_CLAIM_REVISION_LEDGER.md) | 38,467 | 5,680 | `7b871ed5b6f570d68fa3f92f05b5af2cd8c416e534dda8b310ee479a5891e29f` |
| S | Stage record | [`TBHX_V2_E18-E22_CLAIM_REVISION_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E18-E22_CLAIM_REVISION_LEDGER.md) | 10,622 | 1,567 | `f6d94b3bbfab8ca344d4105e0da9fd79354446e1be1fd0a6f626c8d451abbdf2` |
| S | Stage record | [`TBHX_V2_E18-E23_CLAIM_REVISION_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E18-E23_CLAIM_REVISION_LEDGER.md) | 8,013 | 1,158 | `ae815cd8d28c0cf546cd1364b37d9a9134e8e233cb56a1a5d6db8568d0920f52` |
| C | Stage record | [`TBHX_V2_E18-E24_CLAIM_REVISION_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E18-E24_CLAIM_REVISION_LEDGER.md) | 13,315 | 1,944 | `cd62cf62eb53aea8891b7c2cd2524346413e82d022d18adf1bb26caf642daa25` |
| C | Audit | [`TBHX_V2_E19_NICE_IDENTITY_CHRONOLOGY_REVISION.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E19_NICE_IDENTITY_CHRONOLOGY_REVISION.md) | 3,662 | 525 | `99f4d6dafafcacfdcffa21ba70ec2ad76601378f8f3a4c4e5c39fc0db61217bb` |
| P | Audit | [`TBHX_V2_E19_VIDEO_EVIDENCE_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E19_VIDEO_EVIDENCE_AUDIT.md) | 43,960 | 6,322 | `df9e04087bce77387e368176835df7576d5968dfb4576f4a506081d488df2b3c` |
| C | Ledger | [`TBHX_V2_E19_VISUAL_MICROSEQUENCE_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E19_VISUAL_MICROSEQUENCE_LEDGER.md) | 16,085 | 1,989 | `e9bcc0cf26568c3184600c5c5dd53e5dab36f427e9c5a7666b87dbabdba02170` |
| C | Ledger | [`TBHX_V2_E20_CREDITS_EPILOGUE_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E20_CREDITS_EPILOGUE_LEDGER.md) | 21,655 | 2,949 | `51f080ad9bae810afa8bf3e738dd1a055e8d1d81f10c44cff681a95ff5de889d` |
| Early | Audit | [`TBHX_V2_E20_VIDEO_EVIDENCE_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E20_VIDEO_EVIDENCE_AUDIT.md) | 23,797 | 3,247 | `ececfb22473a547dde368131e6665f7ec2d2a3058d243e15d58f84604ed862ad` |
| C | Ledger | [`TBHX_V2_E20_VISUAL_MICROSEQUENCE_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E20_VISUAL_MICROSEQUENCE_LEDGER.md) | 28,463 | 3,772 | `896ad09244b40973395057eb5aa710685fa529c19814ffb92a0c6b77bdfe13d3` |
| C | Audit | [`TBHX_V2_E21_RETROSPECTIVE_MOTION_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E21_RETROSPECTIVE_MOTION_AUDIT.md) | 7,441 | 1,066 | `f90cde6e941dd94da01f41f3f5a1c9cc2735c1ca2dbb4362c2d8c2f18837dbc4` |
| C | Ledger | [`TBHX_V2_E21_VISUAL_MICROSEQUENCE_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E21_VISUAL_MICROSEQUENCE_LEDGER.md) | 12,122 | 1,716 | `7adf5e2d4d1fffb3cfaad41c5cfc66ea05c5d3bb682989163c3e217b8a84a656` |
| Early | Stage record | [`TBHX_V2_E22_VIDEO_AUDIT_PLAN.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E22_VIDEO_AUDIT_PLAN.md) | 2,716 | 370 | `9768d798aae4164424565249b0c8786a5b7b3f897d4cea69e0c97652caf11a5d` |
| C | Audit | [`TBHX_V2_E22_VIDEO_EVIDENCE_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E22_VIDEO_EVIDENCE_AUDIT.md) | 21,450 | 2,996 | `6a1372c3baef29d37d51c128a78f9b3189adf69907b4c09845f7f478bd93a183` |
| C | Ledger | [`TBHX_V2_E22_VISUAL_MICROSEQUENCE_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E22_VISUAL_MICROSEQUENCE_LEDGER.md) | 9,513 | 1,255 | `4f3bb7d68cfe883f0bd770095aecdb87213cf61bd12653e7e2661b4a4b72f662` |
| Early | Stage record | [`TBHX_V2_E22_WORKING_MANIFEST.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E22_WORKING_MANIFEST.md) | 2,279 | 269 | `7c6874c089ba9e0067ece2c6d07b28a0c7c33d8c8c1667487d81b78f32571052` |
| Early | Stage record | [`TBHX_V2_E23_VIDEO_AUDIT_PLAN.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E23_VIDEO_AUDIT_PLAN.md) | 2,863 | 384 | `6e0148ccb0ac6e2a3b60b6122085b9c16db333442a9a01ccf4974ef95f5f4788` |
| C | Audit | [`TBHX_V2_E23_VIDEO_EVIDENCE_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E23_VIDEO_EVIDENCE_AUDIT.md) | 7,131 | 961 | `088685247a89ca59e287b7c7632b40cb39d582750ddd43fa61808712dc25828b` |
| C | Ledger | [`TBHX_V2_E23_VISUAL_MICROSEQUENCE_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E23_VISUAL_MICROSEQUENCE_LEDGER.md) | 10,004 | 1,342 | `0f3e7e66066524fbdede7b2ee36bd66aec84890adef9dd943cb2843ee2c4f5fb` |
| Early | Stage record | [`TBHX_V2_E23_WORKING_MANIFEST.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E23_WORKING_MANIFEST.md) | 2,867 | 308 | `4907161397d9b513d5323237e500bb2c6cfe0a518a4bee21c636a378f55ac9a0` |
| C | Paratext | [`TBHX_V2_E24_CREDITS_CODA_MOTION_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E24_CREDITS_CODA_MOTION_AUDIT.md) | 11,024 | 1,530 | `ecaae7085d866d3171876e9206bdb87727d692fffd04965f16b60d8a706190f1` |
| S | Stage record | [`TBHX_V2_E24_VIDEO_AUDIT_PLAN.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E24_VIDEO_AUDIT_PLAN.md) | 5,054 | 646 | `6131406299df18f11bb36a9ac8574b9502b3f097550406edbb1c65be22ef6c61` |
| C | Audit | [`TBHX_V2_E24_VIDEO_EVIDENCE_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E24_VIDEO_EVIDENCE_AUDIT.md) | 17,476 | 2,478 | `733045bdd6cea6b4d702d6f602b7916e91c19b6252b3f91fec37d204420b2fff` |
| C | Ledger | [`TBHX_V2_E24_VISUAL_MICROSEQUENCE_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E24_VISUAL_MICROSEQUENCE_LEDGER.md) | 18,263 | 2,536 | `a14860916b10378f983a0e2053c54f8460c4046a2c7de62b0554095f9df8d859` |
| H | Stage record | [`TBHX_V2_E24_WORKING_MANIFEST.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_E24_WORKING_MANIFEST.md) | 6,113 | 684 | `cf46c40c21c78509fb3882abeca52d4b2b09df3463d9ac4edce692c4f0f8ec08` |
| P | Packet index | [`TBHX_V2_TARGETED_AV_EVIDENCE_LEDGER.md`](../04%20V2%20Evidence%20and%20Revision/TBHX_V2_TARGETED_AV_EVIDENCE_LEDGER.md) | 71,733 | 9,902 | `54dec4056a3921c1714b429bccfdd29b131ed550fc770db667d3b7c6d3d6eccf` |
| Early | Intake | [`Targeted AV Evidence/TBHX_E11_QUEEN_X_AFTERMATH/TBHX_E11_QUEEN_X_AFTERMATH_MEDIA_MANIFEST.md`](../04%20V2%20Evidence%20and%20Revision/Targeted%20AV%20Evidence/TBHX_E11_QUEEN_X_AFTERMATH/TBHX_E11_QUEEN_X_AFTERMATH_MEDIA_MANIFEST.md) | 2,497 | 258 | `d1b1d900f0b7b43a612798710acb2817104be56937514d2ce2ec2e7bd4f22c0d` |
| C | Audit | [`Targeted AV Evidence/TBHX_V2_E01-E04_GEMINI_AV_HANDOFF_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/Targeted%20AV%20Evidence/TBHX_V2_E01-E04_GEMINI_AV_HANDOFF_AUDIT.md) | 119,501 | 17,555 | `7e0e30a4eb00a6ec3cd692d5a84ec25ec83efc1ee8a20200c421eddd9152001d` |
| Early | Ledger | [`Targeted AV Evidence/TBHX_V2_E05-E07_AV_FORM_MICROSEQUENCE_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/Targeted%20AV%20Evidence/TBHX_V2_E05-E07_AV_FORM_MICROSEQUENCE_AUDIT.md) | 196,926 | 29,344 | `60d4eef17de95a94aab44713a58146cadb65b8352a9e7832255c61193e24d315` |
| Early | Audit | [`Targeted AV Evidence/TBHX_V2_E05-E07_YAN_MO_RETROSPECTIVE_AV_EVIDENCE_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/Targeted%20AV%20Evidence/TBHX_V2_E05-E07_YAN_MO_RETROSPECTIVE_AV_EVIDENCE_AUDIT.md) | 22,492 | 3,234 | `4205f945184cdaf5ae4bb5e7993ae8d0ab3047f6e744a132ae17a88226d0d583` |
| C | Audit | [`Targeted AV Evidence/TBHX_V2_E08-E10_GEMINI_AV_HANDOFF_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/Targeted%20AV%20Evidence/TBHX_V2_E08-E10_GEMINI_AV_HANDOFF_AUDIT.md) | 110,480 | 16,458 | `37271d8edef97d1487bc815c11eef9860987527444ea193e5aae3bc09f3ecef5` |
| C | Audit | [`Targeted AV Evidence/TBHX_V2_E09-E24_COIN_DONOR_PAIRED_SOURCE_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/Targeted%20AV%20Evidence/TBHX_V2_E09-E24_COIN_DONOR_PAIRED_SOURCE_AUDIT.md) | 21,133 | 3,133 | `8b57c7a08f6ab67b85eddd076f74b3ed2172559bc4460e7637cc493595fa33a2` |
| C | Audit | [`Targeted AV Evidence/TBHX_V2_E11-E12_GEMINI_AV_HANDOFF_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/Targeted%20AV%20Evidence/TBHX_V2_E11-E12_GEMINI_AV_HANDOFF_AUDIT.md) | 90,597 | 12,917 | `d12002f8d46c2a9971d4cbe7b6e30f1eadacfc9f5b64e587e143dbbf263701a2` |
| C | Audit | [`Targeted AV Evidence/TBHX_V2_E13-E14_GEMINI_AV_HANDOFF_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/Targeted%20AV%20Evidence/TBHX_V2_E13-E14_GEMINI_AV_HANDOFF_AUDIT.md) | 138,227 | 21,440 | `cee0d1cb8768ce1d5e6e0b185decb16a85539aa70a0da17c37a0ff4951f50781` |
| C | Audit | [`Targeted AV Evidence/TBHX_V2_E15-E16_GEMINI_AV_HANDOFF_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/Targeted%20AV%20Evidence/TBHX_V2_E15-E16_GEMINI_AV_HANDOFF_AUDIT.md) | 84,729 | 12,564 | `5bdfc8e5d184a8eeffee3b49d16ee5db578e2d6b5cab93cc9e039b7d8661a219` |
| C | Audit | [`Targeted AV Evidence/TBHX_V2_E17-E18_GEMINI_AV_HANDOFF_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/Targeted%20AV%20Evidence/TBHX_V2_E17-E18_GEMINI_AV_HANDOFF_AUDIT.md) | 114,313 | 17,092 | `b6646534e34a1ecc003a78108d72dd24353ea1a1b56328a5735484acb3a53e3b` |
| C | Audit | [`Targeted AV Evidence/TBHX_V2_E19-E20_GEMINI_AV_HANDOFF_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/Targeted%20AV%20Evidence/TBHX_V2_E19-E20_GEMINI_AV_HANDOFF_AUDIT.md) | 91,048 | 13,874 | `d54c1ecc18e388f93f4c0a65d0a158ccb0e50f415b923db0987fb94b2fc7ba79` |
| C | Audit | [`Targeted AV Evidence/TBHX_V2_E21-E22_GEMINI_AV_HANDOFF_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/Targeted%20AV%20Evidence/TBHX_V2_E21-E22_GEMINI_AV_HANDOFF_AUDIT.md) | 169,970 | 27,045 | `4b58bb5b879840c4a012923d793bb84038cad42613a5a51d6906b163667141a7` |
| C | Audit | [`Targeted AV Evidence/TBHX_V2_E23_GEMINI_AV_HANDOFF_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/Targeted%20AV%20Evidence/TBHX_V2_E23_GEMINI_AV_HANDOFF_AUDIT.md) | 142,218 | 23,074 | `7018c06f17e20cd3afaf31bd026a4d13d1719d9466a2a038b7815a2a9fa5a24c` |
| C | Audit | [`Targeted AV Evidence/TBHX_V2_E24_GEMINI_AV_HANDOFF_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/Targeted%20AV%20Evidence/TBHX_V2_E24_GEMINI_AV_HANDOFF_AUDIT.md) | 297,451 | 49,150 | `6f1556d54d7a8317cac4dd88f3c325ec1d0333fadc0757a72330c73467a1ab39` |
| C | Audit | [`Targeted AV Evidence/TBHX_V2_GEMINI_SUBSTRATE_FOLLOWUP_AUDIT.md`](../04%20V2%20Evidence%20and%20Revision/Targeted%20AV%20Evidence/TBHX_V2_GEMINI_SUBSTRATE_FOLLOWUP_AUDIT.md) | 12,951 | 1,583 | `d95b69fd1bea629973806c13b71eef7f436ce432ad6aa008461cba441dfed0b3` |

<a id="directory-6"></a>

### 05 V2 Full Series Synthesis

| State | Role | File | Bytes | Words | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| C | Argument | [`TBHX_FULL_SERIES_SYNTHESIS.md`](../05%20V2%20Full%20Series%20Synthesis/TBHX_FULL_SERIES_SYNTHESIS.md) | 283,383 | 28,484 | `70f90bc8066222d26ada460de3d583d90f9e29607a24023cf0a23fcc253da592` |

<a id="directory-7"></a>

### 90 V1 Historical Analysis

| State | Role | File | Bytes | Words | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| Plain | V1 | [`To Be Hero X Understanding.txt`](../90%20V1%20Historical%20Analysis/To%20Be%20Hero%20X%20Understanding.txt) | 29,286 | 4,750 | `ab35123ddeab7a222d561c438441f56fa07ea845e0c91f93ca7efcf9fc8e527a` |

<a id="directory-8"></a>

### 99 V2 Archive and Delivery

| State | Role | File | Bytes | Words | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| C | Receipt | [`PHASE1_E18_DELIVERY_MANIFEST.md`](PHASE1_E18_DELIVERY_MANIFEST.md) | 8,698 | 1,165 | `0b9c19989762afa14492fa22187de3a79a3337cd7be763d22fae26ceb959fb35` |
| C | Receipt | [`PHASE1_E19_DELIVERY_MANIFEST.md`](PHASE1_E19_DELIVERY_MANIFEST.md) | 6,396 | 825 | `da00ad03034f2550d4d524a12ed2c395816dd8b9506e1bdf472bde65dabd2016` |
| C | Receipt | [`PHASE1_E20_DELIVERY_MANIFEST.md`](PHASE1_E20_DELIVERY_MANIFEST.md) | 1,905 | 141 | `c455145965513f672c13af9225ed317d6b949543c47ce67ea3de41bf4a06c201` |
| C | Receipt | [`PHASE1_E21_DELIVERY_MANIFEST.md`](PHASE1_E21_DELIVERY_MANIFEST.md) | 3,402 | 398 | `868c2d6fe8ce9f39a3a78078052f6e9a7f741c1dc07faacdaa791a8a09b4c826` |
| Early | Receipt | [`PHASE1_E22_DELIVERY_MANIFEST.md`](PHASE1_E22_DELIVERY_MANIFEST.md) | 1,839 | 201 | `24f4a125cdacdf5abb7aa9476eac52a6114019d3e4457bd8f2978ef35cdb7d31` |
| C | Receipt | [`PHASE1_E23_DELIVERY_MANIFEST.md`](PHASE1_E23_DELIVERY_MANIFEST.md) | 2,339 | 257 | `dd99ab698095be485c04448c636005edf0bc92af4d6f7347cea7f3295c246799` |
| Early | Receipt | [`PHASE1_E24_DELIVERY_MANIFEST.md`](PHASE1_E24_DELIVERY_MANIFEST.md) | 2,208 | 226 | `fdce8e86fe5e6e2fc0d59909b45e754e8afa63c968b90901f16824f7595b7d18` |
| Plain | Earlier hashes | [`PHASE1_E24_SHA256SUMS.txt`](PHASE1_E24_SHA256SUMS.txt) | 1,464 | 28 | `53f7dbd91342e36802f691da8f07ceda6830a0ef07c709456b621a58de2d1b2d` |
| C | Receipt | [`TBHX_V2_ARCHITECTURE_V1_5_AND_E09_COIN_RECONCILIATION_CHECKPOINT.md`](TBHX_V2_ARCHITECTURE_V1_5_AND_E09_COIN_RECONCILIATION_CHECKPOINT.md) | 9,118 | 1,089 | `368174aca6fe0302b891e794bc0fed61d710edca5f157af3409ff2463451cc66` |
| C | Receipt | [`TBHX_V2_CH_E24_01_CORRECTION_CHECKPOINT.md`](TBHX_V2_CH_E24_01_CORRECTION_CHECKPOINT.md) | 3,834 | 399 | `dd3daeaf0cb7be19e59d3aa5b41d1be4631c61fa8a0512af899d11e01ab70a08` |
| C | Receipt | [`TBHX_V2_E01-E04_DIRECT_AV_CHECKPOINT.md`](TBHX_V2_E01-E04_DIRECT_AV_CHECKPOINT.md) | 13,652 | 1,479 | `eebb0f5c7fe6988692c4566e32cce06ad58950b2f95b284a15d08e08e2f9324c` |
| C | Receipt | [`TBHX_V2_E05-E07_DIRECT_AV_CHECKPOINT.md`](TBHX_V2_E05-E07_DIRECT_AV_CHECKPOINT.md) | 14,091 | 1,409 | `78f387ed1d2426133437e814677ccb423f77221037904e8b5379026cdb612b23` |
| C | Receipt | [`TBHX_V2_E05-E07_DIRECT_AV_REVIEW_CHECKPOINT.md`](TBHX_V2_E05-E07_DIRECT_AV_REVIEW_CHECKPOINT.md) | 8,812 | 1,047 | `cc44ce840233c15e1ae35bd9a0696dd4f5b21b10e0676cb00b2be88df23d6a3b` |
| Early | Receipt | [`TBHX_V2_E05-E07_GEMINI_AV_INTEGRATION_CHECKPOINT.md`](TBHX_V2_E05-E07_GEMINI_AV_INTEGRATION_CHECKPOINT.md) | 10,997 | 1,086 | `0e7562c484e53397ba8151e3dca19f76ab892dc32cab95a1e38413d723677580` |
| C | Receipt | [`TBHX_V2_E08-E10_DIRECT_AV_CHECKPOINT.md`](TBHX_V2_E08-E10_DIRECT_AV_CHECKPOINT.md) | 12,362 | 1,366 | `4780becee141103d0fba5689a37a4292673ddad403adf7e01c181f806f9f7fd9` |
| C | Receipt | [`TBHX_V2_E11-E12_DIRECT_AV_CHECKPOINT.md`](TBHX_V2_E11-E12_DIRECT_AV_CHECKPOINT.md) | 14,599 | 1,500 | `04d8a0497af735f1a270fe5bacea86c66c002b9322f7647a3ef15b108d59368a` |
| C | Receipt | [`TBHX_V2_E13-E14_DIRECT_AV_CHECKPOINT.md`](TBHX_V2_E13-E14_DIRECT_AV_CHECKPOINT.md) | 16,239 | 1,622 | `fe0c2cf24355407b2ef534ece46b76f0d0a6e918eb29cc50c29770f1486018a3` |
| C | Receipt | [`TBHX_V2_E15-E18_DIRECT_AV_CHECKPOINT.md`](TBHX_V2_E15-E18_DIRECT_AV_CHECKPOINT.md) | 20,681 | 2,191 | `15004c4f59d6fd6f0d04f56c3761619bcaea018c2ba71d41c2a8c1b74b18c1c2` |
| C | Receipt | [`TBHX_V2_E19-E20_DIRECT_AV_CHECKPOINT.md`](TBHX_V2_E19-E20_DIRECT_AV_CHECKPOINT.md) | 21,798 | 2,341 | `dc60fbf8f8c5100583b67e916fdda205f9a3ba6c3b09e896561a293c351e83f2` |
| Plain | Earlier hashes | [`TBHX_V2_E19_CHECKPOINT.zip.sha256`](TBHX_V2_E19_CHECKPOINT.zip.sha256) | 93 | 2 | `d158605f8a79fcd163c1257275bbf77acdf76f77e07ba3024de60c63c87f99b1` |
| Plain | Earlier hashes | [`TBHX_V2_E20_CHECKPOINT.zip.sha256`](TBHX_V2_E20_CHECKPOINT.zip.sha256) | 93 | 2 | `bca2de1e50add3eef8c2f8d96ddf74ecbf39aa640ae775d2f584fe2e460e9c6e` |
| C | Receipt | [`TBHX_V2_E21-E22_DIRECT_AV_CHECKPOINT.md`](TBHX_V2_E21-E22_DIRECT_AV_CHECKPOINT.md) | 20,884 | 2,301 | `1a7a729dff46c42692e5142014fe0406c8e0f20e04e77f6898e493610167cb7a` |
| Plain | Earlier hashes | [`TBHX_V2_E21_CHECKPOINT.zip.sha256`](TBHX_V2_E21_CHECKPOINT.zip.sha256) | 93 | 2 | `556101105cf9541303931c395b009ec126a71a5e450e095d7567555cdd2f44a2` |
| Plain | Earlier hashes | [`TBHX_V2_E22_CHECKPOINT.zip.sha256`](TBHX_V2_E22_CHECKPOINT.zip.sha256) | 93 | 2 | `c9b586f4f2d16350c9da5d490bb50612c7273b5dca28a32af32ed611a2adefc8` |
| C | Receipt | [`TBHX_V2_E23-E24_DIRECT_AV_CHECKPOINT.md`](TBHX_V2_E23-E24_DIRECT_AV_CHECKPOINT.md) | 29,111 | 3,005 | `77b21baf82d0360591c235526e23e3a79fec1779e7a32a9d6adb23e0ca98ff70` |
| Plain | Earlier hashes | [`TBHX_V2_E23_CHECKPOINT.zip.sha256`](TBHX_V2_E23_CHECKPOINT.zip.sha256) | 93 | 2 | `a6c1dd8e4775ec7cd96e75f3c773c82b5556f955c250e9fe1fa22b34bb713732` |
| Plain | Earlier hashes | [`TBHX_V2_E24_CHECKPOINT.zip.sha256`](TBHX_V2_E24_CHECKPOINT.zip.sha256) | 93 | 2 | `a039325482652e03cec7c8058f904c61f90b461aa6e758a832a5d982cfca8926` |
| Plain | Earlier hashes | [`TBHX_V2_E24_WORKING_SET.zip.sha256`](TBHX_V2_E24_WORKING_SET.zip.sha256) | 94 | 2 | `b5c629a5b5414d9a4f72841efe5ffea161c08aaa5f2a1172ce2c367bc4b6f8a6` |
| C | Receipt | [`TBHX_V2_GEMINI_SUBSTRATE_FOLLOWUP_CHECKPOINT.md`](TBHX_V2_GEMINI_SUBSTRATE_FOLLOWUP_CHECKPOINT.md) | 4,857 | 544 | `94692b19d10d294626a8d3cd16dcc5b9f7028f61eef628ed4621d03b72d7efe5` |
| C | Receipt | [`TBHX_V2_PHASE2_CLAIM_REVISION_CONFIDENCE_CHECKPOINT.md`](TBHX_V2_PHASE2_CLAIM_REVISION_CONFIDENCE_CHECKPOINT.md) | 11,865 | 1,641 | `a1ae4f9d2f39b16769998bfc53f317f03329ec68ff2a8878929e4339e4ac68e2` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE2_CLAIM_REVISION_CONFIDENCE_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE2_CLAIM_REVISION_CONFIDENCE_CHECKPOINT.zip.sha256) | 132 | 2 | `7a7065e204fb0562a2aad3146474dee9420b170c9cb1894a16b518c1ca98f9c4` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE2_CLAIM_REVISION_CONFIDENCE_SHA256SUMS.txt`](TBHX_V2_PHASE2_CLAIM_REVISION_CONFIDENCE_SHA256SUMS.txt) | 435 | 8 | `d2d426e3be0b59db089f7190c59da6b8625dd0357747d847ce0b79aefde3ceee` |
| C | Receipt | [`TBHX_V2_PHASE2_CLOSURE_CHECKPOINT.md`](TBHX_V2_PHASE2_CLOSURE_CHECKPOINT.md) | 13,205 | 1,621 | `dce3abb1de2c36f404ee43840ab460e0093bf0adc6b16adf1e5f6437b00c85b8` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE2_CLOSURE_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE2_CLOSURE_CHECKPOINT.zip.sha256) | 104 | 2 | `fbf09e20d157216149f2f8462452c8a0b6d8155b63fc9af203bd5b0efd0f512c` |
| Plain | Checks | [`TBHX_V2_PHASE2_CLOSURE_QC.json`](TBHX_V2_PHASE2_CLOSURE_QC.json) | 1,423 | 80 | `694924f469846f98ab8dc92d5fe1ae0e6ce513e2461b0a0e1130f39f486adfca` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE2_CLOSURE_SHA256SUMS.txt`](TBHX_V2_PHASE2_CLOSURE_SHA256SUMS.txt) | 818 | 20 | `c78fdd588be9753a74268da90ec4fd7775d30451556dbc56b11078d2d0b6d4d2` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE2_T01_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE2_T01_CHECKPOINT.zip.sha256) | 100 | 2 | `b37c596b8999707b5fe2a49988bdf8856da7535a000db55d827b3c6668832e25` |
| C | Receipt | [`TBHX_V2_PHASE2_T01_MECHANICS_CHRONOLOGY_CHECKPOINT.md`](TBHX_V2_PHASE2_T01_MECHANICS_CHRONOLOGY_CHECKPOINT.md) | 3,963 | 507 | `c35f462bbea7075409e9142c938b5de8dde9299fc0777a5f0625f25c28687dd9` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE2_T02A_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE2_T02A_CHECKPOINT.zip.sha256) | 101 | 2 | `5fef33f3fb96ec08aa5f23e68c951bd7f00b3fcf20791b2fb79e8a32b6c2ea6a` |
| C | Receipt | [`TBHX_V2_PHASE2_T02A_PERSONHOOD_PUBLIC_NARRATIVE_CHECKPOINT.md`](TBHX_V2_PHASE2_T02A_PERSONHOOD_PUBLIC_NARRATIVE_CHECKPOINT.md) | 2,985 | 380 | `60c06b2321e6f79f9fa791da6ae9945dd1bc96d9799e550cfbc9b39758b8a6fb` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE2_T02A_SHA256SUMS.txt`](TBHX_V2_PHASE2_T02A_SHA256SUMS.txt) | 542 | 10 | `1a345f154b89bde96f19319d0761130e1a6c1babed9bfa7050537b9860219c18` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE2_T02B_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE2_T02B_CHECKPOINT.zip.sha256) | 101 | 2 | `c898f5b279a95ce918f5dba8888f65c99236b182bbb9ef8f312f27830654d8fa` |
| C | Receipt | [`TBHX_V2_PHASE2_T02B_INSTITUTIONS_RELATIONSHIPS_CHECKPOINT.md`](TBHX_V2_PHASE2_T02B_INSTITUTIONS_RELATIONSHIPS_CHECKPOINT.md) | 5,290 | 672 | `eee05fd98f18b7944b774c6c27b434bd0cd1b5bc76de1df7db6b97122bb9103c` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE2_T02B_SHA256SUMS.txt`](TBHX_V2_PHASE2_T02B_SHA256SUMS.txt) | 665 | 12 | `6f66788895d10940bbd8be2d26ad728686827b00459e1020610276f0450254be` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE2_T03A_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE2_T03A_CHECKPOINT.zip.sha256) | 101 | 2 | `7fa6febaf2be7a1ef6e83c2eaa768d01721ccdc1d5070f5cd4b8dc5f2da177a6` |
| C | Receipt | [`TBHX_V2_PHASE2_T03A_LANGUAGE_NAMING_CHECKPOINT.md`](TBHX_V2_PHASE2_T03A_LANGUAGE_NAMING_CHECKPOINT.md) | 4,870 | 632 | `3867fc38f1eb5f2bfdd3c7a45d53ca49801dbb241efbba4cbcd259dfdf62bb56` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE2_T03A_SHA256SUMS.txt`](TBHX_V2_PHASE2_T03A_SHA256SUMS.txt) | 431 | 8 | `69ab01f2c9d0b63377e710f97721376fbb172853fc281a288e2e80723731540c` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE2_T03B_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE2_T03B_CHECKPOINT.zip.sha256) | 101 | 2 | `d1e7a8bc5bf672cb2ce86d3990b3d22866eff5d26215a18780e5e9a749f28bdc` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE2_T03B_SHA256SUMS.txt`](TBHX_V2_PHASE2_T03B_SHA256SUMS.txt) | 325 | 6 | `1ba4b99c356fba907a23d8004621b178404df0f4247b134cc7b8717b48367aba` |
| C | Receipt | [`TBHX_V2_PHASE2_T03B_VISUAL_AUDIO_FORM_CHECKPOINT.md`](TBHX_V2_PHASE2_T03B_VISUAL_AUDIO_FORM_CHECKPOINT.md) | 11,951 | 1,582 | `273f7df274beffcea0f8b6557024bc4de45e4b5504534d4a21cba62f282c464f` |
| C | Receipt | [`TBHX_V2_PHASE2_V1_TO_V2_REVISION_CHECKPOINT.md`](TBHX_V2_PHASE2_V1_TO_V2_REVISION_CHECKPOINT.md) | 5,715 | 733 | `2f599a1f287f28208ed47f6467dbd644926f1ee7e9c84e153a8c27ac4bf2a416` |
| C | Receipt | [`TBHX_V2_PHASE3_06_E24_NICE_RETURN_REVISION_CHECKPOINT.md`](TBHX_V2_PHASE3_06_E24_NICE_RETURN_REVISION_CHECKPOINT.md) | 6,658 | 839 | `5d2b20c0dc65978a29e765fb3205e49675191cb17e55eb95227badc29b7af969` |
| C | Receipt | [`TBHX_V2_PHASE3_06_LIN_NICE_MOON_CHECKPOINT.md`](TBHX_V2_PHASE3_06_LIN_NICE_MOON_CHECKPOINT.md) | 6,053 | 766 | `c98b232bb5d24d958137bb2ef00a164d0a06899d67581e1cee6dd585264d7933` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_06_LIN_NICE_MOON_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE3_06_LIN_NICE_MOON_CHECKPOINT.zip.sha256) | 113 | 2 | `1f44d09f27d17853782826d24bd52924a6618be641bb760ea75ad63c88a7b991` |
| Plain | Checks | [`TBHX_V2_PHASE3_06_QC.json`](TBHX_V2_PHASE3_06_QC.json) | 1,379 | 77 | `37765789d4a63656dbaa4af524d2d535dd5cf517de3ff06211e24ba2f71ba161` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_06_REVISION_01_SHA256SUMS.txt`](TBHX_V2_PHASE3_06_REVISION_01_SHA256SUMS.txt) | 435 | 8 | `9e4130e82a66f8c06183a5348402c9bec085ddace26ee18599a2ea16b7691bee` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_06_SHA256SUMS.txt`](TBHX_V2_PHASE3_06_SHA256SUMS.txt) | 516 | 10 | `5ea35a6686c34e0a2593c72626e1a3df66eb20deb16750f0823f0ebbd54c3361` |
| Plain | Checks | [`TBHX_V2_PHASE3_07_08_QC.json`](TBHX_V2_PHASE3_07_08_QC.json) | 2,509 | 132 | `7725d418ee1594b87c6f206a4db23a07ec9246d360eccb485ecafa25e1853d00` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_07_08_SHA256SUMS.txt`](TBHX_V2_PHASE3_07_08_SHA256SUMS.txt) | 637 | 12 | `dff30b283f3245f507d4c07c087cc14f33aeacacc56ae9ed879ece543abf7902` |
| C | Receipt | [`TBHX_V2_PHASE3_07_08_YANG_CYAN_CHECKPOINT.md`](TBHX_V2_PHASE3_07_08_YANG_CYAN_CHECKPOINT.md) | 10,757 | 1,324 | `97d326d92d3945f4dacc93beb89e812b197d34fb3875246e7500e6f0dc383926` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_07_08_YANG_CYAN_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE3_07_08_YANG_CYAN_CHECKPOINT.zip.sha256) | 112 | 2 | `e8656dbf435f9ed5a1d2cf7c92e2a6cff181ea9090af5a4434e0e769198423f3` |
| Plain | Checks | [`TBHX_V2_PHASE3_09_QC.json`](TBHX_V2_PHASE3_09_QC.json) | 1,722 | 97 | `c286d64a930807923139f609010b24714ed2bf6d1a8fecf4002848c486c6c471` |
| C | Receipt | [`TBHX_V2_PHASE3_09_QUEEN_CHECKPOINT.md`](TBHX_V2_PHASE3_09_QUEEN_CHECKPOINT.md) | 16,274 | 2,240 | `758fadc33224bc3fa88f5e1fe64e112acde7e4daedd237187016ebf2810210ef` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_09_QUEEN_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE3_09_QUEEN_CHECKPOINT.zip.sha256) | 105 | 2 | `553462ec46f2aea9b8ce8ab9da8874daaddff5d824892c81e3189fabdb581102` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_09_SHA256SUMS.txt`](TBHX_V2_PHASE3_09_SHA256SUMS.txt) | 507 | 10 | `89ae56b460bd2d86f2dc284d0f7ea43cd19785154a1e577fd92522a19089a0ad` |
| C | Receipt | [`TBHX_V2_PHASE3_10_LUO_LI_CHECKPOINT.md`](TBHX_V2_PHASE3_10_LUO_LI_CHECKPOINT.md) | 8,430 | 1,095 | `57ee09997ffbe6f2385892aa070a8e043243834eed105b63d1c9a68114029dc5` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_10_LUO_LI_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE3_10_LUO_LI_CHECKPOINT.zip.sha256) | 106 | 2 | `688e282750be52c330174a7ccb2f8f78c9211fcf7af4061c57e3e741b51093ff` |
| Plain | Checks | [`TBHX_V2_PHASE3_10_QC.json`](TBHX_V2_PHASE3_10_QC.json) | 1,640 | 90 | `c2978481506fa9fc34158b6fcb6547503143bc35df4f6373c12a02a084ed8ba5` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_10_SHA256SUMS.txt`](TBHX_V2_PHASE3_10_SHA256SUMS.txt) | 518 | 10 | `189725288cf49f929c76366759275e47136c046c8be865383cd40a51d111a93d` |
| C | Receipt | [`TBHX_V2_PHASE3_11_12_GHOSTBLADE_JOHNNIES_CHECKPOINT.md`](TBHX_V2_PHASE3_11_12_GHOSTBLADE_JOHNNIES_CHECKPOINT.md) | 14,215 | 1,876 | `7e33203063c171b141b323f2c56ae9f35a8989df2cad75304c7a4624652ae93e` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_11_12_GHOSTBLADE_JOHNNIES_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE3_11_12_GHOSTBLADE_JOHNNIES_CHECKPOINT.zip.sha256) | 122 | 2 | `9c86eddfae3e70a5ca0300386ced80e1cca934f04608adf0c59dc6cbe50cf656` |
| Plain | Checks | [`TBHX_V2_PHASE3_11_12_QC.json`](TBHX_V2_PHASE3_11_12_QC.json) | 3,796 | 249 | `387b52ed3de57e9f4ac3705bf3cac9700c40d8b4eca2d6b49f8f0a2ee922f42c` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_11_12_SHA256SUMS.txt`](TBHX_V2_PHASE3_11_12_SHA256SUMS.txt) | 667 | 12 | `e21b8fd7ea0c93348be39a5dd4cd0bf8ec9a5c66a047ffbf6c3f85773c303742` |
| C | Receipt | [`TBHX_V2_PHASE3_13_DRAGON_BOY_SMILE_CHECKPOINT.md`](TBHX_V2_PHASE3_13_DRAGON_BOY_SMILE_CHECKPOINT.md) | 10,403 | 1,351 | `2f4a385693bf31a8cba57dae767f551e4362622795337c1c2024010ba6a142a0` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_13_DRAGON_BOY_SMILE_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE3_13_DRAGON_BOY_SMILE_CHECKPOINT.zip.sha256) | 116 | 2 | `54dfede6baf5d9ece4bd7ce0bb33b13b11dae99a65b7fb4ef1700a39255425b8` |
| Plain | Checks | [`TBHX_V2_PHASE3_13_QC.json`](TBHX_V2_PHASE3_13_QC.json) | 1,502 | 103 | `7ba03eb758c974e9db9e28362fa446c633db8d6de95c7b11102e5195ce544ab6` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_13_SHA256SUMS.txt`](TBHX_V2_PHASE3_13_SHA256SUMS.txt) | 523 | 10 | `639fdc61a67cecf5b594116a029505b916fd85cf9dee74e593dc912845a9e8ae` |
| C | Receipt | [`TBHX_V2_PHASE3_14_AHU_CHECKPOINT.md`](TBHX_V2_PHASE3_14_AHU_CHECKPOINT.md) | 11,287 | 1,452 | `2a2a399b8a6f51ccc2ef95c18b87395222e6dc93ec46d67a0ad9979efedede79` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_14_AHU_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE3_14_AHU_CHECKPOINT.zip.sha256) | 103 | 2 | `94fc9d574dc804ee7f7dbb171eb833d0e34301824257afcb84d2b53a71b540ce` |
| Plain | Checks | [`TBHX_V2_PHASE3_14_QC.json`](TBHX_V2_PHASE3_14_QC.json) | 3,027 | 210 | `d08fe25271f6d2de5794812efabfab09ec70a0a807d60fbf86cf0b716418e810` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_14_SHA256SUMS.txt`](TBHX_V2_PHASE3_14_SHA256SUMS.txt) | 511 | 10 | `8bc4b63a39604d36143df557e368d9c8bc08b73e06159440574f109d293f8080` |
| Plain | Checks | [`TBHX_V2_PHASE3_15_QC.json`](TBHX_V2_PHASE3_15_QC.json) | 2,811 | 175 | `3a5190e47b9c2f17796847df6f8c5c40deb982169a6ec4243fd456b930b875b1` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_15_SHA256SUMS.txt`](TBHX_V2_PHASE3_15_SHA256SUMS.txt) | 514 | 10 | `03e78918e936cf1459a9558d6fbc0dcf41fe5cad022969121e066b1de711d32c` |
| C | Receipt | [`TBHX_V2_PHASE3_15_X_ZERO_CHECKPOINT.md`](TBHX_V2_PHASE3_15_X_ZERO_CHECKPOINT.md) | 12,674 | 1,625 | `4424ee1ca4a3c2a1a850966ccf6049a38f5908b8e64aaf7f06fdcefd226074e1` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_15_X_ZERO_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE3_15_X_ZERO_CHECKPOINT.zip.sha256) | 106 | 2 | `dc70f86ab7046f1b8cbe6e9df2cdcf6122fef9fe2cb969644e14c6db501f9fdf` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_16_CLOSURE_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE3_16_CLOSURE_CHECKPOINT.zip.sha256) | 107 | 2 | `9fad3c4ecba2d273705df7bf826d3ff00dbf0ba066bbd77629d30fa4f4d32574` |
| Plain | Checks | [`TBHX_V2_PHASE3_16_CLOSURE_QC.json`](TBHX_V2_PHASE3_16_CLOSURE_QC.json) | 4,837 | 245 | `932d8820515a241a639eecfe8302a1e208c54906eaa5f9eae4e9ba325b26139a` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE3_16_CLOSURE_SHA256SUMS.txt`](TBHX_V2_PHASE3_16_CLOSURE_SHA256SUMS.txt) | 2,073 | 36 | `b1416381b923dd6295f3a9ffbccd8f39bb90517d04fea9c279541705fc45d51d` |
| C | Receipt | [`TBHX_V2_PHASE3_16_RELATIONSHIPS_CHECKPOINT.md`](TBHX_V2_PHASE3_16_RELATIONSHIPS_CHECKPOINT.md) | 11,859 | 1,481 | `868e3fa60e9ccc958c28c50c9ae74f0d7b697e1c31b239e2807e5173b835e67b` |
| C | Receipt | [`TBHX_V2_PHASE3_CLOSURE_CHECKPOINT.md`](TBHX_V2_PHASE3_CLOSURE_CHECKPOINT.md) | 11,877 | 1,446 | `ff47cca4599db8ad1285be041206e6c6150dad0855bf2cf8a355cf277cc78655` |
| C | Receipt | [`TBHX_V2_PHASE4_01_NARRATIVE_ARCHITECTURE_CHECKPOINT.md`](TBHX_V2_PHASE4_01_NARRATIVE_ARCHITECTURE_CHECKPOINT.md) | 11,616 | 1,439 | `57caa345d691b53bf034e05b0307aaf3299ab09ff2da7accb86dc75e375c3f52` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE4_01_NARRATIVE_ARCHITECTURE_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE4_01_NARRATIVE_ARCHITECTURE_CHECKPOINT.zip.sha256) | 122 | 2 | `79503dbfc8a7ad83319fdf77afd3e89e46eca9feb2dc4d95f550ee0aa1d68aea` |
| Plain | Checks | [`TBHX_V2_PHASE4_01_QC.json`](TBHX_V2_PHASE4_01_QC.json) | 4,526 | 278 | `1e52468df9b704b05da469d68157e75fcb794aa052b821e9e4956c2e87acdcc7` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE4_01_SHA256SUMS.txt`](TBHX_V2_PHASE4_01_SHA256SUMS.txt) | 654 | 12 | `f280553480ba22946f9a8d7c8c1075cd8a3a8aeccdc78a4c47ce94b6dbbd150c` |
| Plain | Checks | [`TBHX_V2_PHASE4_02_QC.json`](TBHX_V2_PHASE4_02_QC.json) | 5,284 | 346 | `4fbbcf7fc4d4a681a135282bd40f5fad69933e0872d2d3083e27e7ad095c458a` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE4_02_SHA256SUMS.txt`](TBHX_V2_PHASE4_02_SHA256SUMS.txt) | 618 | 12 | `e3608a8afd40afa397d32ff177d882839dae788a5f8307058e115311cba3797a` |
| C | Receipt | [`TBHX_V2_PHASE4_02_TRUST_FEAR_ONTOLOGY_CHECKPOINT.md`](TBHX_V2_PHASE4_02_TRUST_FEAR_ONTOLOGY_CHECKPOINT.md) | 12,166 | 1,508 | `56cb47340130249fa396439180fa88c9acc5fa3e37bb53feeec0af25f82ef73f` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE4_02_TRUST_FEAR_ONTOLOGY_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE4_02_TRUST_FEAR_ONTOLOGY_CHECKPOINT.zip.sha256) | 119 | 2 | `9f79f985ff09612487836ab5661aa575a253ca2fd9bed2666ed842959bbc243f` |
| C | Receipt | [`TBHX_V2_PHASE4_03_HEROISM_LEGITIMACY_CHECKPOINT.md`](TBHX_V2_PHASE4_03_HEROISM_LEGITIMACY_CHECKPOINT.md) | 13,380 | 1,719 | `d23b125908f09eaf4c283043e548929113256f05962299e77c3135eb55743e31` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE4_03_HEROISM_LEGITIMACY_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE4_03_HEROISM_LEGITIMACY_CHECKPOINT.zip.sha256) | 118 | 2 | `55a31d3032f4f1ea3d53e9560e2fe24747ef169a71d74bcad7c574b98d5a783a` |
| Plain | Checks | [`TBHX_V2_PHASE4_03_QC.json`](TBHX_V2_PHASE4_03_QC.json) | 3,543 | 252 | `3ba200ce7300c78c3aa5b2f6737b577985d442dbed2a16d7341e7fa101bad8f7` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE4_03_SHA256SUMS.txt`](TBHX_V2_PHASE4_03_SHA256SUMS.txt) | 626 | 12 | `cf8669c9de461389ce12fbb6668160cad02cad5ba93b087c4c5858ca4a8c4c80` |
| C | Receipt | [`TBHX_V2_PHASE4_04_INSTITUTIONS_POLITICAL_ECONOMY_CHECKPOINT.md`](TBHX_V2_PHASE4_04_INSTITUTIONS_POLITICAL_ECONOMY_CHECKPOINT.md) | 14,509 | 1,770 | `282721711b5a4e2d7e41df660df6fc912c2e836a2ccc5aefaf120884b5fa215c` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE4_04_INSTITUTIONS_POLITICAL_ECONOMY_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE4_04_INSTITUTIONS_POLITICAL_ECONOMY_CHECKPOINT.zip.sha256) | 130 | 2 | `0ccd5ab70a498287172e1ef0991701b4691467e18c33163ab79ca2ca675872b6` |
| Plain | Checks | [`TBHX_V2_PHASE4_04_QC.json`](TBHX_V2_PHASE4_04_QC.json) | 5,468 | 348 | `1abcb6e480fdc9a902c990762aa743339f94ad7b094f4e2a3d458b71ee689671` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE4_04_SHA256SUMS.txt`](TBHX_V2_PHASE4_04_SHA256SUMS.txt) | 658 | 12 | `05e72b9d0cea41d14e068825ca47767a9164bbd7775f450f13c87e59577f6038` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE4_05_CLOSURE_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE4_05_CLOSURE_CHECKPOINT.zip.sha256) | 107 | 2 | `fc3c1622b78551b826daed599bc7ad5d32314fbba87f5d246e00ece43ad7c576` |
| Plain | Checks | [`TBHX_V2_PHASE4_05_CLOSURE_QC.json`](TBHX_V2_PHASE4_05_CLOSURE_QC.json) | 5,460 | 310 | `88afe918bbfc5e36efb659674bdc4a55c7546c367cd70f06f2ad512485a28d07` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE4_05_CLOSURE_SHA256SUMS.txt`](TBHX_V2_PHASE4_05_CLOSURE_SHA256SUMS.txt) | 1,957 | 34 | `721b0e6ed19201989d58ebaf5dd454f7596282ddc35293be98ee2168e4dd404f` |
| C | Receipt | [`TBHX_V2_PHASE4_05_PUBLIC_NARRATIVE_CHECKPOINT.md`](TBHX_V2_PHASE4_05_PUBLIC_NARRATIVE_CHECKPOINT.md) | 14,741 | 1,868 | `d4a5bfafbc396d7a66b343b60f0be7e16b71b25474ee1ce2d1c8d2485ef48f71` |
| C | Receipt | [`TBHX_V2_PHASE4_CLOSURE_CHECKPOINT.md`](TBHX_V2_PHASE4_CLOSURE_CHECKPOINT.md) | 13,808 | 1,655 | `f3d9208ddddcd6e185b83dde4b31815421da1ef13ec91a0204b8f9d29310b145` |
| C | Receipt | [`TBHX_V2_PHASE5_17_LANGUAGE_VOICE_NAMING_CHECKPOINT.md`](TBHX_V2_PHASE5_17_LANGUAGE_VOICE_NAMING_CHECKPOINT.md) | 16,901 | 2,122 | `f833ace957297302b116d141bd085f4080e892747d6bee400dfa90e4e2d39e76` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE5_17_LANGUAGE_VOICE_NAMING_CHECKPOINT.zip.sha256`](TBHX_V2_PHASE5_17_LANGUAGE_VOICE_NAMING_CHECKPOINT.zip.sha256) | 121 | 2 | `3ec1c2b7c53b3413976915d01b1ea178f344a2fec3444511a7cd4f5385d99206` |
| Plain | Checks | [`TBHX_V2_PHASE5_17_QC.json`](TBHX_V2_PHASE5_17_QC.json) | 4,667 | 216 | `8be7dafbd5683b024c1f01a6ed7559d0eea018d9cc60c683bf4e9dbf641066fb` |
| Plain | Earlier hashes | [`TBHX_V2_PHASE5_17_SHA256SUMS.txt`](TBHX_V2_PHASE5_17_SHA256SUMS.txt) | 979 | 18 | `844cb1b6b5412b5087d3aa1f9affabb3939b0efebd8a22b514b7458677669f86` |
| C | Receipt | [`TBHX_V2_PHASE5_18_19_VISUAL_AND_ACOUSTIC_FORM_CHECKPOINT.md`](TBHX_V2_PHASE5_18_19_VISUAL_AND_ACOUSTIC_FORM_CHECKPOINT.md) | 20,295 | 2,633 | `fee7e3c89dcfc9ee33ad0527988a9e5e04d81cd9f00361bd9ea64b52e9d3066a` |
| C | Receipt | [`TBHX_V2_PHASE5_20_CHARACTER_MODELING_CHECKPOINT.md`](TBHX_V2_PHASE5_20_CHARACTER_MODELING_CHECKPOINT.md) | 18,313 | 2,489 | `c03c2e1c086ab95d2697634c3fb2fef559320d0aab1495b62ff8ad99a8990a38` |
| C | Receipt | [`TBHX_V2_PHASE5_20_SPEAKERS_AND_STATE_BOUNDARIES_CHECKPOINT.md`](TBHX_V2_PHASE5_20_SPEAKERS_AND_STATE_BOUNDARIES_CHECKPOINT.md) | 12,817 | 1,339 | `37586944dd5caf63e8139a586ad3a3e93c3ef3ad3e5673d7b3d1964f4996eac1` |
| C | Receipt | [`TBHX_V2_PHASE5_20_TELEPHONE_EVIDENCE_CHECKPOINT.md`](TBHX_V2_PHASE5_20_TELEPHONE_EVIDENCE_CHECKPOINT.md) | 4,192 | 440 | `0ff1c9d9669a4b1bac194221fae16a1d5a5c659fac16e70f29b923e2cb59b89d` |
| C | Receipt | [`TBHX_V2_PHASE5_CLOSURE_CHECKPOINT.md`](TBHX_V2_PHASE5_CLOSURE_CHECKPOINT.md) | 79,904 | 9,813 | `763f4d70b7aa058d5596b07b80a27fe04ee05490bed367e5eaae0d6e40a0bd53` |
| C | Receipt | [`TBHX_V2_PHASE6_CLOSURE_CHECKPOINT.md`](TBHX_V2_PHASE6_CLOSURE_CHECKPOINT.md) | 13,259 | 1,342 | `00effe21bd10cff8d488d276ddf534b297df37761219bfa9353b67d022b92c47` |
| C | Receipt | [`TBHX_V2_PHASE7_CLOSURE_CHECKPOINT.md`](TBHX_V2_PHASE7_CLOSURE_CHECKPOINT.md) | 14,728 | 1,463 | `7011eb41b29a3eee2e698c92a4b82053f2ab718fbeb252a4fa31780d83629468` |
| C | Receipt | [`TBHX_V2_PHASE7_NAMES_AND_ORDER_CHECKPOINT.md`](TBHX_V2_PHASE7_NAMES_AND_ORDER_CHECKPOINT.md) | 16,922 | 1,514 | `af2834003eb3e51fc1b7441290628aca178be347b0b9d8272209a2f5b93a12bc` |
| C | Receipt | [`TBHX_V2_PHASE7_PRIMARY_LOCATORS_CHECKPOINT.md`](TBHX_V2_PHASE7_PRIMARY_LOCATORS_CHECKPOINT.md) | 10,897 | 1,399 | `f3cad25d9fd91caf7c24a7242b2e6ad81a14fcf45afb0fe80244a23ef4021841` |
| C | Receipt | [`TBHX_V2_PHASE8_CLOSURE_CHECKPOINT.md`](TBHX_V2_PHASE8_CLOSURE_CHECKPOINT.md) | 20,307 | 1,564 | `4b25985e881ee1775756d5adff995b34c393ea60939c1cbb787972fe66719166` |
| C | Receipt | [`TBHX_V2_PORTRAITS_FROM_DOS_GLIMMER_AND_FOMO_CHECKPOINT.md`](TBHX_V2_PORTRAITS_FROM_DOS_GLIMMER_AND_FOMO_CHECKPOINT.md) | 33,424 | 4,146 | `7e6219cbf8e0c35b2fbc0d35601a452a1a5e4887c28692678791a2a80f010069` |
| C | Receipt | [`TBHX_V2_PORTRAITS_FROM_THE_FIRST_TWO_ARCS_CHECKPOINT.md`](TBHX_V2_PORTRAITS_FROM_THE_FIRST_TWO_ARCS_CHECKPOINT.md) | 28,360 | 3,674 | `831f5555b18f726a2545e52fa0bfa18f72dba8f90a1679ef9af93b20be3c537a` |
| C | Receipt | [`TBHX_V2_PORTRAITS_OF_CARE_COMPETITION_AND_THE_NEIGHBORHOOD_CHECKPOINT.md`](TBHX_V2_PORTRAITS_OF_CARE_COMPETITION_AND_THE_NEIGHBORHOOD_CHECKPOINT.md) | 24,346 | 2,958 | `2510ce81a6617e8651d4abc2cc9e4685873afedd239afc35dec83b14ce1ffdcf` |
| C | Receipt | [`TBHX_V2_REMAINING_ARCS_GEMINI_AV_INTEGRATION_CHECKPOINT.md`](TBHX_V2_REMAINING_ARCS_GEMINI_AV_INTEGRATION_CHECKPOINT.md) | 18,916 | 2,110 | `275a0f51f7dd5dce0362cfa2e3f9beac2cfd2b76e678d3dc2c9658864b92ae62` |

<a id="directory-9"></a>

### Anime bundle metadata

| State | Role | File | Bytes | Words | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| Plain | Metadata | [`bundle_validation.json`](../Anime%20bundle%20metadata/bundle_validation.json) | 4,616 | 407 | `7f2d7618e1d7e8595e188d7dfa022fb7ccba0ace98556d821a58fd1e47040af3` |
| Plain | Metadata | [`manifest.csv`](../Anime%20bundle%20metadata/manifest.csv) | 10,322 | 25 | `03df5e93b325cdf530a7a28053f71d3b4f409ebb914a80e612f70a3e53d75b0d` |
| Plain | Metadata | [`subtitle_reconstruction_report.csv`](../Anime%20bundle%20metadata/subtitle_reconstruction_report.csv) | 3,148 | 25 | `541260162a138a21f16d8ce1ab257b3a85adad148ed06fce103341394c76aaa3` |
| Plain | Metadata | [`visual_preroll_detection.json`](../Anime%20bundle%20metadata/visual_preroll_detection.json) | 31,450 | 2,543 | `20930b3a6fbd0c7d64305c07e59a6006d3664c770bb9f2487396652f66ea37e8` |

## The four release records

| File in `99 V2 Archive and Delivery` | Where to verify the bytes |
| --- | --- |
| `CORPUS_MANIFEST.md` | [Closure record](TBHX_V2_PHASE9_CLOSURE_CHECKPOINT.md) and [checksum list](SHA256SUMS.txt) |
| [DELIVERY_AUDIT.md](DELIVERY_AUDIT.md) | [Closure record](TBHX_V2_PHASE9_CLOSURE_CHECKPOINT.md) and [checksum list](SHA256SUMS.txt) |
| [TBHX_V2_PHASE9_CLOSURE_CHECKPOINT.md](TBHX_V2_PHASE9_CLOSURE_CHECKPOINT.md) | [Digest in the list](SHA256SUMS.txt), bytes and words in the delivery receipt |
| [SHA256SUMS.txt](SHA256SUMS.txt) | Digest, bytes and words in the delivery receipt. Compare the Git tree |

The list covers 319 files. The external receipt gives bytes, whitespace words and SHA-256 for each of the four files, the totals for all 320 title files and the identity of the accompanying license, reference material and ZIP. This order keeps the digests independent of the files that contain them.
