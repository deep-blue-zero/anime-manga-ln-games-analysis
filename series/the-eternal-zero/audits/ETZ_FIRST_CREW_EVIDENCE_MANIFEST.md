---
title: "The Eternal Zero — first crew: evidence manifest"
series: the-eternal-zero
artifact_id: ETZ_FIRST_CREW_EVIDENCE_MANIFEST
artifact_type: audit
generation: ETZ-G1
version: "1.0"
status: canonical
authority_scope: "Identity of the five source files and of every project document at the frozen commit of the first reading, and how to verify both"
source_boundary: "Japanese manga volumes 01-05, 1,062 images; no unread volume is supplied"
basis_commit: "33456cc8c669134e273e58072b22da7573c317d3"
canonical_home: series/the-eternal-zero/audits/ETZ_FIRST_CREW_EVIDENCE_MANIFEST.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
recommended_reasoning_class: ROUTINE_FAST
created: 2026-12-31
last_updated: 2026-12-31
---

# Evidence manifest of the first reading

**Not for the second crew before its own reading of all five volumes is frozen.** The table names files whose content is the first crew's reading.

The frozen commit is `33456cc8c669134e273e58072b22da7573c317d3`. It holds 32 files of this project. This manifest and the [handoff](ETZ_FIRST_CREW_HANDOFF.md) were written after it and are not in the table; the entrypoint then changed once more, only to link them. The neutral baseline for the second crew is the commit `28178e73ef6824fb608d614b93dfdb5c000eca96`, with which the reading was opened, before its first page context began.

## Source files

| Volume | Witness | Bytes | SHA-256 of the EPUB file | Images | Check value of the images |
| --- | --- | ---: | --- | ---: | --- |
| V01 | ETZ-JP-V01-W01 | 37,897,968 | `0fcab3ebb78cf0db02d3dfb1591fdd10657e9a88dbc63b0629c697c541222ecd` | 208 | `687d6fd65ea2b40ea9d4f83d942332783f506e62e0997a3ea3c91f5e6ab6c0f7` |
| V02 | ETZ-JP-V02-W01 | 38,642,969 | `c586ef27ce842dabe51b827a80ccab604e1b75c99db4e65fb7ced6ae81a212a2` | 200 | `e535989daf8f9057a29b78b1ce67658756143757b07798306541a9629c91e9ef` |
| V03 | ETZ-JP-V03-W01 | 37,152,451 | `85ab7975ccb250d8ffe3ed69bfb975b06402394d8eefd639439d49ecef62d852` | 198 | `03ef855b8acd6cec5b1caa50cc1c959d5d15465b9235716737bcad4f293d8b32` |
| V04 | ETZ-JP-V04-W01 | 37,684,833 | `786392dbd361a08f19b8aaec16c0eb0ff1eefd0fc44e87c3def3a376637fb2d3` | 198 | `e8e337048fb08ac3e3cfa118677833ae2246030db654ab841810cc45295150a9` |
| V05 | ETZ-JP-V05-W01 | 47,816,808 | `33132b7b57c423d31b7ef2640e85e70fb532ec115c9ff4a50d5a62b2e8c3ae44` | 258 | `ff3dd14795816376a81687ba0470c47b07e69b23a69edf94adaf44282dc81c31` |

The files belong to the owner and are not in Git. The check value is the SHA-256 of the lines `iNNNN <SHA-256 of the image file>` in reading order, each ended by a line feed. File and image digests were compared again after the last page had been read, and all agreed.

## How to verify

1. **Sources.** `sha256sum` on each EPUB file, compared with the table.
2. **Documents.** `git ls-tree -r 33456cc8c669 -- series/the-eternal-zero` lists the blobs, and `git show 33456cc8c669:<path> | sha256sum` gives the digest of a file.
3. **Locators.** `V05 c37 i0126 panel 3` names volume, printed chapter, image in reading order and panel, counted from the upper right. The image digests of the private archive tie each image number to its file.

## Private archive

The page notes, the specialists' and reviewers' files, the adjudication files with every disposition, the closing checks and one inspection receipt for each of the 1,062 images are kept outside Git, because they quote the pages at length. They are packed in one archive of 661 files, 20,746,240 bytes, SHA-256 `cf95b18be44c929c9fffeadab1c8b81e615c9ec0b51aa2cab7e417d191298866`; its own list of digests has the SHA-256 `5a0551f339efef090ca054bc4e499e22d9aba03bd814a843013efdd8ac923415`. The owner holds it. The accepted documents below stand without it.

## Documents at the frozen commit

Paths are relative to `series/the-eternal-zero/`.

### (root)

| Path | Version | Status | Bytes | Git blob | SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `CURRENT_STATE_AND_CORPUS_MAP.md` | 1.12 | canonical | 10,795 | `d7ea137a9b2a` | `7cc33d1ee64950230450cafd891f2f77999e6f2f162d28a31a5fa40e23508199` |
| `ETZ_ANALYTICAL_METHOD.md` | 1.4 | canonical | 21,455 | `e247333d4e21` | `006b250b87ca1fd6f1d0df02a3b430e75f9a7740c9d071cce3b98a1bfbe0322d` |
| `ETZ_BOOTSTRAP_REVIEW.md` | 1.0 | canonical | 5,900 | `f17e61a573ab` | `48f9fcfda7a448b7af22c1bbf70417fd3c11849b4f7cadb9b16d42964213e2b8` |
| `ETZ_CLAIM_REVISION_LEDGER.md` | 1.10 | canonical | 684,266 | `ad5ddbe85aa0` | `81f3be954e7f634398850b047024dfc766115512a6adc65e174f7170443b0f36` |
| `ETZ_HISTORY_ACCOUNT_AND_PAGE_FORM_LEDGER.md` | 1.9 | canonical | 600,929 | `52c47bb9358c` | `c7b1b7e922ff90d7dfc88f7b4e8b4bf1f34e51e45aef599d23f20c024f01b57d` |
| `ETZ_PERSON_RELATIONSHIP_LEDGER.md` | 1.9 | canonical | 751,131 | `39f0def7d797` | `f76d27e76cf86dbd9e6cb2745c518a77620115335e489061908b591be09ec833` |
| `ETZ_SOURCE_INVENTORY.md` | 1.9 | canonical | 15,755 | `ea6d502e12ce` | `a0cba2025f5481cafaf055e1a7e742bf18c850edd6300a4a4b88721d2dfabca0` |
| `ETZ_SYNTHESIS_ARCHITECTURE.md` | 1.4 | canonical | 38,304 | `5bc10a1e9ac8` | `1eb8b78134ec5eb4e88a1a4b292f6beb921296b240492cb622a4da36eea42c34` |

### .repository

| Path | Version | Status | Bytes | Git blob | SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `.repository/completed-run-publication.json` | – | – | 205,672 | `d3e5379e58e9` | `cf1ac9b6d352a125a0d72c6ff3bbca07051f3be060e0e0469b925a8390621bbb` |
| `.repository/series-registry.json` | – | – | 1,224 | `f04bfb12e09a` | `e175ab0f06c00dda1872d19ab3bfb3296dec65b4aaf900a2bbc38778615c99e4` |

### audits

| Path | Version | Status | Bytes | Git blob | SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `audits/ETZ_FIRST_CREW_CLOSEOUT_AUDIT.md` | 1.1 | canonical | 67,609 | `6f1779361a7b` | `239d53850c3f4f7708c61a3b67032f25a080d475d0f2fd1b31fa0819465523b1` |
| `audits/ETZ_FIRST_VOLUME_ARCHITECTURE_REVIEW_20261230.md` | 1.0 | canonical | 7,224 | `3d416f4a974e` | `bc804958ac5e6e1223cb1ac7ff57057f764b2c27d3ec92bacfe361a26d22761c` |
| `audits/ETZ_FOUNDATION_REVIEW_20261230.md` | 1.0 | canonical | 4,155 | `4a6a6b887baa` | `3c0370822d718d033d99dc27c2a1604acc66c2a3a684cf8a1ff3e455d4e256e5` |

### checkpoints

| Path | Version | Status | Bytes | Git blob | SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `checkpoints/ETZ_V01_CHECKPOINT.md` | 1.0 | canonical | 57,125 | `be2130cc0c2c` | `7910c83b8ca4db1b7562c36efd32cdbec8a7f527646703919a14e2a85a4d4e28` |
| `checkpoints/ETZ_V01_ENTERING_FREEZE.md` | 1.0 | canonical | 4,749 | `951e0891a165` | `bcd8c651ec1f9d2f382ea3b9e892f8c557799141115af969dcebf8cb1c3f87f5` |
| `checkpoints/ETZ_V02_CHECKPOINT.md` | 1.0 | canonical | 71,152 | `a00d5f1c4cba` | `7674cb9d9301357976db00a1961eaf263955a86667730da6fcaef34e0e0b1900` |
| `checkpoints/ETZ_V02_ENTERING_FREEZE.md` | 1.0 | canonical | 3,867 | `3c3931dec072` | `7c49d76ead2f7d7dce84297432b131c459d8e24b485fe7213635c2bdaa7bb3fd` |
| `checkpoints/ETZ_V03_CHECKPOINT.md` | 1.1 | canonical | 88,914 | `4e649bb00556` | `55c32a08b6e437ecfa104eb11c5cb1bc290dbd66deea2193d2bdbf5492977c96` |
| `checkpoints/ETZ_V03_ENTERING_FREEZE.md` | 1.0 | canonical | 4,655 | `2116b853df7f` | `05373e5f1c66723490a60c174d67a41b9aeeecdbbd529dfbeca6bb70bf324d75` |
| `checkpoints/ETZ_V03_SEMANTIC_CHECKPOINT.md` | 1.1 | canonical | 29,836 | `afcf410a5cb5` | `dbee7777d68cf4fa4050afe54a3b7c38e3bf815394200ff6322188eee5dc1e23` |
| `checkpoints/ETZ_V04_CHECKPOINT.md` | 1.1 | canonical | 153,225 | `6e7a1130e061` | `65a043a770817a84f80aaf4b3b6ee9426bd3bd5a239dc83cf2731cccdb902062` |
| `checkpoints/ETZ_V04_ENTERING_FREEZE.md` | 1.0 | canonical | 7,820 | `e661cffefd4e` | `f1c6d04487cf7a7b6f66c65fc01c10f1d639548ae96da1cb6ee3bb282ab526fc` |
| `checkpoints/ETZ_V05_CHECKPOINT.md` | 1.0 | canonical | 264,725 | `700a425eb05f` | `15ce3583da220ce241f3880857b06079b8e035512197504327212380bc9fb0bb` |
| `checkpoints/ETZ_V05_ENTERING_FREEZE.md` | 1.0 | canonical | 7,812 | `c3f3bfef87a5` | `f6484e92d706069ec7f5e23b8bb47bf22318e0a381e0de93256149fad1091e6c` |
| `checkpoints/ETZ_V05_SEMANTIC_CHECKPOINT.md` | 1.1 | canonical | 48,730 | `c7e33238f21e` | `afd159dbf906b263156dbc8bb73b659837923a39bb640f40ec8495bdba9aa519` |

### ledgers

| Path | Version | Status | Bytes | Git blob | SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `ledgers/ETZ_HISTORY_ACCOUNT_AND_PAGE_FORM_V04.md` | 1.0 | canonical | 335,553 | `feff57e4bf21` | `0a09d04ca20ebd4f5a606b70a05467b246ba838faf0c8583d13e51dac4205692` |
| `ledgers/ETZ_HISTORY_ACCOUNT_AND_PAGE_FORM_V05.md` | 1.0 | canonical | 463,123 | `00b628d26d47` | `609f129a9d560a63c1d88fbab51310f1fbca71f497c2c427989dafed75d5b45a` |

### readings

| Path | Version | Status | Bytes | Git blob | SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `readings/ETZ_V01_DEEP_READING.md` | 1.3 | canonical | 158,547 | `ab1249575ed1` | `53af0501c3b483a716df03a78c03cbbede7f53eb3af00b12bf7b0c0c60e0722a` |
| `readings/ETZ_V02_DEEP_READING.md` | 1.2 | canonical | 157,032 | `01feef8c32a7` | `e85be79214238b2c9926aa0e34ff7b21df225fa4a8d7806eea768ceb5be40560` |
| `readings/ETZ_V03_DEEP_READING.md` | 1.2 | canonical | 202,559 | `59f6737651bc` | `9aaaea49ceba6ac9ff4be40f37f676cccc44cca5c2a40ff15d7062ea559181a6` |
| `readings/ETZ_V04_DEEP_READING.md` | 1.1 | canonical | 411,555 | `2765e7f043d1` | `cdfac8a064ba6c08c8cb0c2af9ee2809d7390f0568ab60e63aaff41e25cf827c` |
| `readings/ETZ_V05_DEEP_READING.md` | 1.1 | canonical | 742,409 | `042d007f2915` | `891305d3e821f5c2116f81632daf0c98cd8b8288617827ea79b55ce7e1435fca` |
