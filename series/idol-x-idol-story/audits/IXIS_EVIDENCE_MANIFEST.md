---
title: "IDOL x IDOL STORY! — Evidence manifest of the first pass"
series: idol-x-idol-story
artifact_id: IXIS_EVIDENCE_MANIFEST
artifact_type: evidence_manifest
generation: IXIS-G1
version: "1.0"
status: canonical
authority_scope: "Identity of every project document at the frozen commit of the first pass and of the documents that the closing commit adds or changes; no source file, no finding, no verdict"
run_id: IXIS-RUN-20261228-V01-V12
source_boundary: "Japanese collected volumes V01 to V12 (IXIS-JP-V01-W01 to IXIS-JP-V12-W01), the assigned corpus; the end of the supply and not of the work"
basis_commit: "e295e56a387847d5f0b8dbf74bd17bb812c31cb0"
canonical_home: series/idol-x-idol-story/audits/IXIS_EVIDENCE_MANIFEST.md
created: 2026-12-29
last_updated: 2026-12-29
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
recommended_reasoning_class: ROUTINE_FAST
---

# IDOL x IDOL STORY! — Evidence manifest of the first pass

This manifest fixes which documents make up the first pass. **An independent crew does not open it before its own blind reading is frozen:** the file names alone show who is treated and how.

The frozen commit is `e295e56a387847d5f0b8dbf74bd17bb812c31cb0`. It holds 140 files of this project with 8,133,183 bytes in all. Git tree of the project directory at that commit: `d144a4c68faddb897a58adbf29d33f604eb50d65`. SHA-256 of the list of its files (one line `<SHA-256>  <path from the repository root>` for each file, the lines sorted): `706090a32c8f41c547e94165b9af0786e98d34fb228c7af0b35300be4952de79`.

**What is not here.** Neither the names nor the digests of the twelve source files are given; they belong to the private evidence plane. The [source inventory](../IXIS_SOURCE_INVENTORY.md) gives the opaque identifiers and the number of images. The raw notes of the readers and reviewers are private too and have no row.

**How to check a row.** Paths are given from `series/idol-x-idol-story/`. The version is that of the front matter; the routing descriptor has none.

```
git ls-tree -r <commit> -- series/idol-x-idol-story
git cat-file blob <blob> | sha256sum
```

| Group | Files | Bytes |
| --- | ---: | ---: |
| Foundation documents and routing descriptor | 6 | 102,492 |
| Ledgers | 4 | 2,377,097 |
| Readings | 12 | 1,530,122 |
| Checkpoints, entering freezes and reconciliation | 14 | 560,009 |
| Audits and acceptance records | 5 | 153,728 |
| Portraits | 21 | 1,282,719 |
| Studies and synthesis | 5 | 439,917 |
| Reconstruction: coverage record | 1 | 29,540 |
| Reconstruction: prediction registers at V10 | 18 | 248,840 |
| Reconstruction: evidence maps | 18 | 361,534 |
| Reconstruction: models at V12 | 18 | 695,071 |
| Reconstruction: validation records | 18 | 352,114 |
| All | 140 | 8,133,183 |

## Documents at the frozen commit

### Foundation documents and routing descriptor

| Path | Version | Bytes | Git blob | SHA-256 |
| --- | --- | ---: | --- | --- |
| `.repository/series-registry.json` | none | 1,000 | `1ca1b8f872bb2a70cc20f8ca0ef3dfa4f2aab6c2` | `9f373ef54c37d3a9ead30f10d4d150f8f4af667db87c481b9e92b84b1aa86d92` |
| `CURRENT_STATE_AND_CORPUS_MAP.md` | 3.3 | 23,852 | `8d7ed70bee310df1c720b95099590259080fcfa8` | `0667796bd9654b68c9c0f03a3c7389c7860ef08d1aed95836a02a06d5cde1595` |
| `IXIS_ANALYTICAL_METHOD.md` | 1.2 | 14,151 | `3319c1fd9de3cd1df7c64e4ad7b0b53e7d4534a7` | `76f83db66676726d025a840f60c5467a92d02c8a072efa928bdf9a62ee3d7eac` |
| `IXIS_BOOTSTRAP_REVIEW.md` | 1.0 | 3,634 | `483fcd777152b335c8e3b7358762d9a5f56ec2d5` | `da3dbc6a7ba0ddb3a98d3c1fffaf42d755c3b3fbc60a7332a59285a84df5a2d3` |
| `IXIS_SOURCE_INVENTORY.md` | 2.4 | 24,150 | `4f173a77c484d933d5336f23a126daed5a6b2c99` | `438896f0e187e5fcd373b17f688972605017cb857a961830e97a92b7ede121d1` |
| `IXIS_SYNTHESIS_ARCHITECTURE.md` | 1.10 | 35,705 | `f6fe73acfd1008a71884a43084c844d160a511fd` | `2ad0700e1433eea29b3d4d7060460f2f23fd31260705b05404f0be49057cae6d` |

### Ledgers

| Path | Version | Bytes | Git blob | SHA-256 |
| --- | --- | ---: | --- | --- |
| `IXIS_CLAIM_REVISION_LEDGER.md` | 1.21 | 703,345 | `7fe6d8fdf7b9d707f0435d9020a794243c1422eb` | `a60eea7960de23500b089eb6fea847549e11ead912772efc3442e21e5aa93c77` |
| `IXIS_PERSON_RELATIONSHIP_LEDGER.md` | 1.21 | 918,184 | `503f330450bd64cb9565af1685ffa14bf86fa12c` | `3a37af0fc77e1819b177495fa983bff6c16515083dbd45375fdaa51d947cc1dc` |
| `IXIS_PERSON_RELATIONSHIP_LEDGER_PART_02.md` | 1.2 | 212,796 | `fc20b4cc396a10576bf4189c4194f9aca15892e9` | `e86a0d352f3251736d8dd8f0204434afa050f5092f2094db061112160251ed32` |
| `IXIS_STRIP_FORM_AND_PERFORMANCE_LEDGER.md` | 1.19 | 542,772 | `d0b0c2b2c8e3fe08c2e4247d58f0fa8416915cfa` | `ea2c793d1265af7a7c2c9472d54a61a7a451432f2fc99398fec3630e9d6383e8` |

### Readings

| Path | Version | Bytes | Git blob | SHA-256 |
| --- | --- | ---: | --- | --- |
| `readings/IXIS_V01_DEEP_READING.md` | 1.1 | 102,117 | `f9465c01334afdb711cf9fab1110e7dea285da17` | `4242490b3532b91561a99bf8792c742381d8dfb8636f210390ebf140d1694057` |
| `readings/IXIS_V02_DEEP_READING.md` | 1.1 | 144,984 | `c513c1093d5be2034ebd0cd0eece4122d0fbfdd5` | `a41a07d59db8c77e8a8785e154540f4b0a6e98b724e43f3d064b799fad8cd4f8` |
| `readings/IXIS_V03_DEEP_READING.md` | 1.1 | 156,857 | `45906362ee8cc5781cda8a08120da268ab0310ef` | `92787a945e5f17e7114decd98dd19150c4fd2ed5c998872858d5f8aafae17343` |
| `readings/IXIS_V04_DEEP_READING.md` | 1.4 | 120,848 | `0d2223e5d772e05772bbde11a8b6142663f32bc8` | `33338d96ca327a0b1694558fd2c19bba2962c507b8ba984ccf8eeaecca35407d` |
| `readings/IXIS_V05_DEEP_READING.md` | 1.3 | 123,384 | `1ccac248e5b0d0b09480f13bef590d83dd347efb` | `301838d703f51c97c3ca490e5f3afadb06c684999d72d20242d928ec9e7061d6` |
| `readings/IXIS_V06_DEEP_READING.md` | 1.3 | 128,312 | `58d01fb529d3a18b88b15b2e4776de9ba9fb63cf` | `4a9198b591620bf9ae910d5c33a7941320238e7ef7d92b054e3d6309165c9248` |
| `readings/IXIS_V07_DEEP_READING.md` | 1.3 | 128,600 | `28a3ffe1ddcbe630c48e70f960cdadf6ee7988d9` | `741371e131e97b6d74d093bf1ba506c3f77142cb25887c38f59449ea0412b700` |
| `readings/IXIS_V08_DEEP_READING.md` | 1.5 | 129,174 | `3ee43b995504ee334f5d53bf701790ccc9b0f425` | `ddb21095ba370768741833fe98aa1c06492cd8d05c51b4ef9e4839d2ef01bc0f` |
| `readings/IXIS_V09_DEEP_READING.md` | 1.3 | 127,195 | `610555823050420a1be942ed6a618549e1a05276` | `ae5f9d7f0aafe54bfd83ceb9f688c10058db72b64d89bd33aefe21a75c252e64` |
| `readings/IXIS_V10_DEEP_READING.md` | 1.3 | 119,589 | `227d5169c3174f65f4e55fab0b4b6b76f56ba7bf` | `f9833787a3915e8a270e9cc1d2169692023e602cdcff13e0d7547499aa685b4e` |
| `readings/IXIS_V11_DEEP_READING.md` | 1.1 | 130,766 | `cfb4d9ee832bc2caa354512c5e18c0ed667741ec` | `dc2752245887b7176ecedbf795a475093f7f06a458360932975e9ea4bf718faf` |
| `readings/IXIS_V12_DEEP_READING.md` | 1.5 | 118,296 | `d8a6aff65eb3786085fc22fa6030ff3a5ef380fc` | `04b53257c688e1fd2953e6f2ff1c76b80c9dde1ddb877afc06f5d0ab36d3eee6` |

### Checkpoints, entering freezes and reconciliation

| Path | Version | Bytes | Git blob | SHA-256 |
| --- | --- | ---: | --- | --- |
| `checkpoints/IXIS_ENTERING_FREEZES.md` | 2.1 | 72,890 | `bc9ea40ddea3f42a504a5286ee4e07b6d31d7598` | `4097d072511ae84cfa58712d0c72ea128218b7144ecfc67651cd9cfe76a2bc3c` |
| `checkpoints/IXIS_LONGITUDINAL_RECONCILIATION.md` | 1.7 | 100,634 | `179658503275bfc6733cf39adf11fcc48a68e327` | `7aa265162d3d51614e661d277cda553e5af5ae70fcaa501a7b220e7971d81675` |
| `checkpoints/IXIS_V01_CHECKPOINT.md` | 1.0 | 18,572 | `459183f8f06f522026f8e0bcb73570578dd4415d` | `51074f6990eea56871227d159bd9c86144c3eb2ca240055834fef71307789cfe` |
| `checkpoints/IXIS_V02_CHECKPOINT.md` | 1.0 | 21,838 | `8534fc8e1353726e3c98b5e80c682a4ac31bfb50` | `449a2c97ef5586d592880c3485a43069e81299670c90c59eb70039f5fd6e4bd1` |
| `checkpoints/IXIS_V03_CHECKPOINT.md` | 1.0 | 22,219 | `bf8b043cf0851c9aee1c150a63ccf240538a48ed` | `975e287b6da3663fc43d31277a3eb4930affc617e9bead88fff9302b04090a6d` |
| `checkpoints/IXIS_V04_CHECKPOINT.md` | 1.0 | 27,133 | `01c9408b15fd7b1adffb38896230e104b0896a59` | `c9ef49750efd1a6dfdf57aca42c038b6a957f69341093e09e9c9ff5f680e7d69` |
| `checkpoints/IXIS_V05_CHECKPOINT.md` | 1.0 | 24,814 | `45bf5bd742dd312b8ff7275c502a1189ec516440` | `1e674d787a0f79849676218b22f8d13777c373d94edaacd03955cfa3b0737f0a` |
| `checkpoints/IXIS_V06_CHECKPOINT.md` | 1.0 | 27,311 | `65cd9a54e7a5eb6613aa94a2ed41705c22541796` | `1f8103a5a9835f98bb12b4a9f5d4510a2e36a2f8f6c093e77e0531213bfea8bf` |
| `checkpoints/IXIS_V07_CHECKPOINT.md` | 1.0 | 36,279 | `883ee8068f8377610bb174c2fde4045120d358be` | `a0845192d22093361668642e05b284cd85cf0b25392430a605b6fef7c01cf157` |
| `checkpoints/IXIS_V08_CHECKPOINT.md` | 1.0 | 29,186 | `0d159fb0851800ae38c52998fae7310ffb9812f8` | `aee8cbf8ecc1a86b3e2584d8fdac9af8991133324f3e0f076c697812aa638e0e` |
| `checkpoints/IXIS_V09_CHECKPOINT.md` | 1.0 | 33,124 | `7a395d2feb1ee6279054c62d09e53a00f2315542` | `17ce9d136c8d936222b48b27a53d7493cc13c37847d9fdaf0f5ef127347f2eda` |
| `checkpoints/IXIS_V10_CHECKPOINT.md` | 1.0 | 44,750 | `8224a72ec9b3843923bf89404059c9621bd73855` | `a6c96d0a87b119b1f8df2e938ff78860b5586864d152be3fcd31741dc37a11e9` |
| `checkpoints/IXIS_V11_CHECKPOINT.md` | 1.0 | 42,231 | `282f0d32caa826876640db2d3787e0f9d9bd1dcb` | `fdbd23c7a9c7692e77a5c2f103e60314ada8ec21ca7d8626fee9eb52226c8d21` |
| `checkpoints/IXIS_V12_CHECKPOINT.md` | 1.0 | 59,028 | `249015ae2d047a0bce8d20b100dd1f3581ea9df0` | `ffe92fa1f53cfa04a45f2560cde74ecf141659f4b328f3b467346b082e9a0926` |

### Audits and acceptance records

| Path | Version | Bytes | Git blob | SHA-256 |
| --- | --- | ---: | --- | --- |
| `audits/IXIS_CONVERGENCE_RECORD.md` | 1.3 | 36,871 | `5e39dc197e6ffd9390d0e20c7aef10b8dfc14bb4` | `27115fae926cea7c7fcd75f1b18e668a01ff7c9685df1932e03f67b0942c1238` |
| `audits/IXIS_FINAL_VALIDATION.md` | 1.1 | 13,737 | `37913ccc710c2e4913a0c71d9287726be0be2872` | `b3cf56a51f01182fdf267c8b5d4fd0ff1afc952c192f1120f1ff7f178b3def25` |
| `audits/IXIS_PORTRAIT_AND_STUDY_ACCEPTANCE.md` | 1.5 | 49,289 | `0513cee5fbfe53da558776fcd65b49272d6bb319` | `c50e7e32a3ef515ce74b91b2bb4c7cc04b22d68fcec521ad23c2d4518e5d5fa9` |
| `audits/IXIS_SOURCE_COMPLETION_AUDIT.md` | 1.0 | 29,644 | `5d6387d10e9165bc97500d0fc822808734dfdf18` | `a339d515f24233a042e4f62e8d75364a46855b80fc837e9764287183854f8187` |
| `audits/IXIS_SPECIALIST_READINESS_AUDIT.md` | 1.3 | 24,187 | `86542d6e9604d20a530704239124282f9cdb849a` | `2aba42d77343ebe47617d0ee26c373e4f4f223ac5a8b1728491906415067aba6` |

### Portraits

| Path | Version | Bytes | Git blob | SHA-256 |
| --- | --- | ---: | --- | --- |
| `studies/IXIS_ANON_MONOGRAPH.md` | 1.3 | 70,457 | `e96f3825f8d0cb989eb901c8ce1dc56eff741de0` | `ec5a7f93206f909a43a283af008f411bd9b62eceaedf37bf099b277edf692935` |
| `studies/IXIS_ARIA_MONOGRAPH.md` | 1.4 | 51,838 | `4fa597057db609b0091ba4336067775c337bf1b5` | `b791168df15fafadee267d353abb8d810add1a7cd62d4af4f6771584bab644d9` |
| `studies/IXIS_HIBANA_MONOGRAPH.md` | 1.2 | 72,020 | `1c4320aaa8e8db4256c8e9600ac0fd14da1f5bd7` | `426d3d3c33c473b773e5b91f60d0ffe6463c3262b7effb701d4b20dfa412fc6c` |
| `studies/IXIS_HITOE_MONOGRAPH.md` | 1.1 | 71,980 | `b594e76f362f8bc80468f19c3558a5cc8a62d2d9` | `719bb32b355a3efcc79d8a0ea9673977cccdef58d398d4040fd880f2ca79664a` |
| `studies/IXIS_IBUKI_MONOGRAPH.md` | 1.4 | 72,324 | `c2863d419793e5f4c0c4e7d0669b3771371dc627` | `4715dfb9df74be0b0a3120bcb2ba8199148ef9706e8315b59f39a0f7340e3a78` |
| `studies/IXIS_KAEDE_MONOGRAPH.md` | 1.1 | 55,177 | `13eb414c8f290ee2795846ebbb1c2b201aced0d1` | `93e47ac5e87e8bec04c04ca79afe93ee9e8b8c0980b37ab99ea254368da49e36` |
| `studies/IXIS_KARIN_MONOGRAPH.md` | 1.4 | 72,358 | `5e65de0cf9cd73d07094281e1b3a6dd1dad8d333` | `e72be122a0586acee9f58cbcde50869cb6abcd3921d30f82e2da9520aecd0df0` |
| `studies/IXIS_KOYUKI_MONOGRAPH.md` | 1.3 | 72,354 | `b96628c27cd1649ff1a5e3b55c2a68c7eca3af65` | `f3c92015322752964362d8b8d9e3d5bfefdb5fc3f95888585a6f82f1f780f20c` |
| `studies/IXIS_MEI_MONOGRAPH.md` | 1.0 | 29,021 | `59922bb2c8c4f70e4685a591b683318cb5ef29b7` | `e462f56fc0ed87964a35e35f71403174eb3a57a9fbcbb09362e042eaeca6b799` |
| `studies/IXIS_MICHIRU_MONOGRAPH.md` | 1.4 | 72,140 | `eec0210fd84276c5113854c6ea305f793095403b` | `2fe9ff372e4ce09f211f5e17a34acc26757e7bac8dcf16536c42896d5c3dec08` |
| `studies/IXIS_MIMI_MONOGRAPH.md` | 1.3 | 72,349 | `a0afc3b2adca5bb368d4094f0d112c687e5eb6d0` | `6e1eada2f9270bc5c01e552f1efd6461147c3ec56ba8029dd1a38a7fb3dafc05` |
| `studies/IXIS_MONAKA_MONOGRAPH.md` | 1.1 | 30,546 | `6b09c57e309b0a85e3e42a3a99a965ed3e09b2bd` | `2af56711d3c01ec0c04ecdd921111071b09ee50778f5323c6bfbc788ef641699` |
| `studies/IXIS_RITSU_MONOGRAPH.md` | 1.2 | 70,262 | `84e537e3bd973834b86df7c9e8498d8d0027e197` | `420d85a874e5c15e18ee7eaa301f37fdd66ea9e64a0d9a8179814e1f3c20f22a` |
| `studies/IXIS_SHIORI_MONOGRAPH.md` | 1.1 | 29,030 | `2bd47ee04979a1476d699d4205d6796ee489ccfa` | `ceb145aca6a5c66ab00211e5e20145c3274a82c391ac7b8424ab61e532018b29` |
| `studies/IXIS_SHURI_MONOGRAPH.md` | 1.2 | 55,678 | `8f1975ef84401d8b122548954ffb1eea26a4bcd9` | `1db39072ee268d705c11ea7cb10ac90e9a660142d6896fe8004824496e090e69` |
| `studies/IXIS_SUZU_MONOGRAPH.md` | 1.3 | 72,964 | `5b7fdddc87d765cd69e17eac93b9666bb8e82aae` | `52b9095c0c64f55d3a64cadee1001d0e0fab7709e42706ff9392534844de6b02` |
| `studies/IXIS_TETSURO_MONOGRAPH.md` | 1.1 | 28,704 | `21ed294fdd2ef9b5c28894c1fff6c4e76d9ddf5b` | `c7bc1480ff0cdf985ca7f7f9f41f2247825c251c5d5e0d18b7f82165bea174af` |
| `studies/IXIS_TSUBASA_MONOGRAPH.md` | 1.4 | 72,237 | `ae70dbc1f71f9f42f0e26edb6fcab87ebb7a32b8` | `fdb39f88b2de3a0a76cadb33c1d6a283edb96409bb26a23ccbefaaf0cd19f782` |
| `studies/IXIS_TSUMUGI_MONOGRAPH.md` | 1.3 | 70,440 | `25411845332b449e820516c1c43b65c3270f70d7` | `aaf4ee009c8ee68e05424b7606ff114a1d5229cec85ce56698f6c8a468dc33ad` |
| `studies/IXIS_URARA_MONOGRAPH.md` | 1.3 | 70,412 | `31ef30a523be8d65253647f3bc9d8ac61160620a` | `6649068a5739e4e58a51119bb0670887a6b27a9586f2d0e25c0d38317c08d6d2` |
| `studies/IXIS_YURI_MONOGRAPH.md` | 1.3 | 70,428 | `34634fdb5abbd59d14836ab0c5fb47f79a27abac` | `825b91466ed108e41bd98f8241221d511ede0bf15a0abc7a25ed0bebd4cc0624` |

### Studies and synthesis

| Path | Version | Bytes | Git blob | SHA-256 |
| --- | --- | ---: | --- | --- |
| `studies/IXIS_AUDITION_INSTITUTION_AND_KNOWLEDGE.md` | 1.4 | 84,003 | `a7e5f75738ea3588ea6df1c8ada4d1dfe364f09c` | `54633581a3f028cc4d5b4706d3c6e7e1f6fab8f6c54dd2c0e3804e42c9c759d7` |
| `studies/IXIS_DIRECTED_RELATIONSHIPS.md` | 1.4 | 85,590 | `cdc4194542284515c913e1664f5917201a015764` | `f9185df0c7e5217ef32734a934a399dd8b051ec8344cd70b6230b407744d4c79` |
| `studies/IXIS_EXPRESSION_PERSONA_AND_ORDINARY_LIFE.md` | 1.1 | 85,249 | `3123b986bfa45495fe3f75ae81d1140cdfc037d3` | `ed1b7afcb1255304b0bd198a6243bb280f0b0704b8e14442b667b7e9698bec2b` |
| `studies/IXIS_PAGE_FORM_AND_DEPICTED_PERFORMANCE.md` | 1.2 | 80,088 | `22ec92e38422a34b94e80d02fcfcf7dbbe9eb776` | `34be9c65fbaddb72744bbea26b654c172927547df9bcd4be3d4df42259108bc9` |
| `studies/IXIS_SERIES_SYNTHESIS.md` | 1.2 | 104,987 | `67001cd0777d937203902d0bb8499fc5dd2e3b4a` | `0f6f1c94729e9d58f284c187088656054ddaf945b1f6e8c7a8341787ff8bf899` |

### Reconstruction: coverage record

| Path | Version | Bytes | Git blob | SHA-256 |
| --- | --- | ---: | --- | --- |
| `reconstruction/IXIS_RECONSTRUCTION_COVERAGE.md` | 1.3 | 29,540 | `05a8f1cb79b9e85ddf7e132e4fe99501bc572731` | `8240d9a94a5fe040de036d39b2de1beb450ef87b35594a8038a09ab2cb87ae38` |

### Reconstruction: prediction registers at V10

| Path | Version | Bytes | Git blob | SHA-256 |
| --- | --- | ---: | --- | --- |
| `reconstruction/IXIS_ANON_PREDICTION_REGISTER_V10.md` | 1.0 | 14,589 | `7d3669e3f5a3252047ade571600978a028fadd3c` | `40ce84377e4f78fab58508eedc213129c6e0bc4e49558cba6e54aff47df916ce` |
| `reconstruction/IXIS_ARIA_PREDICTION_REGISTER_V10.md` | 1.0 | 12,317 | `a8b90e31345e942365a4fbabd00c626c8095ce5b` | `73269bd71b1544ac4af78ca7050f7234fb9e0342655731c6797eadd2ef918f0e` |
| `reconstruction/IXIS_HIBANA_PREDICTION_REGISTER_V10.md` | 1.0 | 13,736 | `a66a4a3bbf0d4f318640702ecd7d7f6f22c1a686` | `89aecb7c70a28df3022e8b77f7ecfeb0362940d88ae9ee3f7e5eb8769407a67c` |
| `reconstruction/IXIS_HITOE_PREDICTION_REGISTER_V10.md` | 1.0 | 13,959 | `1f791075269ce387d0ae7ccf0a60d75e4478ec27` | `2c69e56bebf88b6f33b3addd08e24ef712a64c0a58621fdff4e4b727e4b69101` |
| `reconstruction/IXIS_IBUKI_PREDICTION_REGISTER_V10.md` | 1.0 | 15,723 | `6dfe3a6e9c53970bf7c646b327e4c6d38cff1c3a` | `d4ed2a517ec894861ccc1f0903b3210e8338fa6e12f32ed74870b8735d06df79` |
| `reconstruction/IXIS_KAEDE_PREDICTION_REGISTER_V10.md` | 1.0 | 12,227 | `2062a2debb7e2bd4a546a2cedb23e1d0c4c13c7c` | `8868341c3ecba49bd8fc338d9dd4fb211c6987ea79bea1f85c60c8fff28ad2cc` |
| `reconstruction/IXIS_KARIN_PREDICTION_REGISTER_V10.md` | 1.0 | 15,365 | `d7f82d762de9862a5baaffc31159acc5e0f57096` | `b9f9cf1cb7c84f6b669acc0e3bfa7bd809e82085d829ecf940cf1508123803bc` |
| `reconstruction/IXIS_KOYUKI_PREDICTION_REGISTER_V10.md` | 1.0 | 14,116 | `80e5914c9cb01b5c2d571a323d858621e7ee33f4` | `4714282dc046bafef652805b70aa6b4c840ce3a49c8059133e8901154252975c` |
| `reconstruction/IXIS_MICHIRU_PREDICTION_REGISTER_V10.md` | 1.0 | 13,854 | `51f0f883617115696d18baddf3aa41d40b51d6f6` | `1d11bf7ba5c7d30922a4ef42379bfa1fcccf8c09e8866ecfe72dbecdb351a918` |
| `reconstruction/IXIS_MIMI_PREDICTION_REGISTER_V10.md` | 1.0 | 14,989 | `5eee30e8d6e4a5d5fc9d8d081cc1bdf4ccbd696c` | `451df443e5bbe1fa2d878255f2d090d6f2705f0dd2b15c91e2d5c44e90e01ea6` |
| `reconstruction/IXIS_RITSU_PREDICTION_REGISTER_V10.md` | 1.0 | 14,161 | `7498ae425670797c29b4c078b40774311bd8ebe6` | `f3d73b4d31c41833922b8881e8e019271a0bea112cef70d73d901b3c46a91631` |
| `reconstruction/IXIS_SHIORI_PREDICTION_REGISTER_V10.md` | 1.0 | 8,431 | `7bcb4531747212f1981f2bb97faf1fac9b6f2ee3` | `9f26151c83c99dc10d83ef149572f513f2fee1cbd2faf8e341b1b18f7369e2c5` |
| `reconstruction/IXIS_SHURI_PREDICTION_REGISTER_V10.md` | 1.0 | 11,123 | `5a7096631ddcc0e98a12766831fda5e090721e33` | `23f5659f41b8c488aca0f8715be9b74231951cba12d776f0606a1a322fcf599c` |
| `reconstruction/IXIS_SUZU_PREDICTION_REGISTER_V10.md` | 1.0 | 15,385 | `a224bd6253c7963d39282db1767aa93fed8de46b` | `e9d02f416cd9bc73ccbe811433c51e907e9917419146b91696da08163059e865` |
| `reconstruction/IXIS_TSUBASA_PREDICTION_REGISTER_V10.md` | 1.0 | 15,535 | `fb56f497df5266beffbd823a987deeeecfe27d78` | `86fee676c3080e7d388f16f809138472257cfdf6b2dacd8c58d6b5a9d0f669f1` |
| `reconstruction/IXIS_TSUMUGI_PREDICTION_REGISTER_V10.md` | 1.0 | 13,031 | `e8da5b25a7caf451fd2b06c89351993c7c4d716e` | `884a215c67d89b7a92ab535ac8efe2b4b25556f77d24a2e04e889b3124986019` |
| `reconstruction/IXIS_URARA_PREDICTION_REGISTER_V10.md` | 1.0 | 15,692 | `fda1314446bc791d9633ada4ce7e998bca0b728e` | `34780cba908b0aa75165331012fd9bad70b6d6a3fe1b1a5e26bcdba4b330d87b` |
| `reconstruction/IXIS_YURI_PREDICTION_REGISTER_V10.md` | 1.0 | 14,607 | `95c5280d01e4592ae27821aa6764566b68ed0f2d` | `5754a77e69aecdc5ab5e717743e5ff1bde23c7c4fc3f05a656c4d4e66c80b323` |

### Reconstruction: evidence maps

| Path | Version | Bytes | Git blob | SHA-256 |
| --- | --- | ---: | --- | --- |
| `reconstruction/IXIS_ANON_EVIDENCE_MAP.md` | 1.1 | 23,639 | `7df8b8ed92f55d60da8b4a8618256261eed6a61f` | `fd563b7cd6b56f0ebce38cd71cb105889c91655d12e7971ff9d07f7495845b83` |
| `reconstruction/IXIS_ARIA_EVIDENCE_MAP.md` | 1.1 | 21,168 | `7361e33cdbcb8d0e84b229356edb121cf548f8df` | `5bbda25f0f840969901beb58b993bd86cdef00fbf8c56014976a0f8828edd435` |
| `reconstruction/IXIS_HIBANA_EVIDENCE_MAP.md` | 1.0 | 23,281 | `52d8d971fb6a2704179a6d354976ea1d78f6551e` | `86e2199724163d118c3d0aa43ae1ba0d268a039a06ba1a8c7d98d646ff8ac3cb` |
| `reconstruction/IXIS_HITOE_EVIDENCE_MAP.md` | 1.0 | 18,685 | `d38669952d6c020ae4d39e37eb956094d3640a2b` | `4d3f914a4b428700319b8a12c62cc505ff513e3ab886ad837f62a0079a97176c` |
| `reconstruction/IXIS_IBUKI_EVIDENCE_MAP.md` | 1.0 | 19,484 | `f161fcc0ec215ffbf8a6c7696d14863ee0889815` | `8664889e74f2ba6de66a11f18e0d794b673b828198a58af2220b65349001d473` |
| `reconstruction/IXIS_KAEDE_EVIDENCE_MAP.md` | 1.1 | 19,114 | `b68b9be145b6e7b2cb76a2601371ab47f9c3b5f2` | `e52f0c01e8904a7c856c037bd65c0acfb63ee36335f8fabbe74b1b02e955eb36` |
| `reconstruction/IXIS_KARIN_EVIDENCE_MAP.md` | 1.0 | 24,555 | `803bef831341b9329cb8c6c6dbcf60a20c9f7965` | `9f00b82fa53bbb68ea8c665baf16ac94a00ff35b6e4b4b0479352d57ee3242e5` |
| `reconstruction/IXIS_KOYUKI_EVIDENCE_MAP.md` | 1.2 | 15,510 | `ca6055b9be07f103254399b216005839587a18ff` | `9832c877afa10ced6edee6eb0f4be10107d81df8e8a4156aa9323f678e6f7660` |
| `reconstruction/IXIS_MICHIRU_EVIDENCE_MAP.md` | 1.0 | 19,278 | `00efab21c0ab4ed3968c01946fa98ebba8bc1fc6` | `cadb24cfae69204513ba813f1ae90341e0560d2960f522b99ba6cdfea876ee48` |
| `reconstruction/IXIS_MIMI_EVIDENCE_MAP.md` | 1.2 | 24,552 | `022d562d5ea6c7fefac8c49ecfd7f056a591cae6` | `6de550242fef9cc01c71f000f0f1387309d5fa6ca5e8f1f37073166b3514b6c0` |
| `reconstruction/IXIS_RITSU_EVIDENCE_MAP.md` | 1.0 | 16,656 | `c87ac03276ae4d8578f6bb725517101e86e61afd` | `dae10b6b0af00d567ccce588d549f1221cbc8bb58913f071887ab0e516e68cad` |
| `reconstruction/IXIS_SHIORI_EVIDENCE_MAP.md` | 1.2 | 21,269 | `41c657edba16b635555c343d769dfdea213a2087` | `16f7769b7fbfd0000708b66689c63543737a0ecebab0b8cbeeb4365f220f7ca9` |
| `reconstruction/IXIS_SHURI_EVIDENCE_MAP.md` | 1.0 | 20,414 | `643c59b43c807b21a3faa90c3a48430a9c5db3fc` | `4a3f3a85bba76898ed4c7290554dd23b796433eea237b7068194fdfd90dc2430` |
| `reconstruction/IXIS_SUZU_EVIDENCE_MAP.md` | 1.1 | 20,496 | `aeda6deeace1c27c3528faa88934e8a45f1c316a` | `8a8988a841f0cfcb59d8ed4b972009c896e8f9edfc21c70e1e99eca0bffabac6` |
| `reconstruction/IXIS_TSUBASA_EVIDENCE_MAP.md` | 1.0 | 17,364 | `ae8cb01ebcc42cdcd6848db32796886b7da8a936` | `fa5c47748d24789170b4b842281493893d8768d8714b898546ebfbcb0d7de7c0` |
| `reconstruction/IXIS_TSUMUGI_EVIDENCE_MAP.md` | 1.0 | 15,996 | `4114f5a378152f5f9686cdd9cbd1aeb7dd0e755f` | `99e4a7d87283d6ac1ed56d0a300295f297caeb6bf4d6420e2a3a34ad542a9573` |
| `reconstruction/IXIS_URARA_EVIDENCE_MAP.md` | 1.0 | 21,315 | `145631a71d0ef7196d85c8621c34c3f688f0aeeb` | `d0c9e5a4a3be475308462d2c6d0104194181d6d505c6b37edc53550fb826ea42` |
| `reconstruction/IXIS_YURI_EVIDENCE_MAP.md` | 1.1 | 18,758 | `bb7caff6ecfff872ac4c70a16cebbeb73ec8fd39` | `b9e7051b69fdc9e479c30d3db27637014b89cdf1de9fe4a51a38ec76c97bd05b` |

### Reconstruction: models at V12

| Path | Version | Bytes | Git blob | SHA-256 |
| --- | --- | ---: | --- | --- |
| `reconstruction/IXIS_ANON_MODEL_V12.md` | 1.3 | 42,974 | `fb78fd27ef728b4da4df618e8e87c1d39c0336a5` | `671cf76df1ec574e3963c6687c5b94240199c0f091af0f453f8a24da9e96da44` |
| `reconstruction/IXIS_ARIA_MODEL_V12.md` | 1.1 | 28,700 | `929514307d19f9961ff347792c8a64ba55360c9f` | `8c12788a6675941649aad9f011a4efa6fac08ae7ea7875fd7fdf5d2e79836a53` |
| `reconstruction/IXIS_HIBANA_MODEL_V12.md` | 1.0 | 42,997 | `91c437dc2332cf9276239b2d65653acf5247431e` | `198e18c0fc9984a836ecddfb6b25d8eecef314c15970d1811747738f0dc9ecd0` |
| `reconstruction/IXIS_HITOE_MODEL_V12.md` | 1.1 | 42,367 | `8420fc7e3f66b4fb3812892072319004b67ac217` | `5d057367433bf7969027f523f12424126e1f20acb7fb4ccc9cd53df7b10c9225` |
| `reconstruction/IXIS_IBUKI_MODEL_V12.md` | 1.1 | 41,779 | `c73dfe7d36e32097d1348f522b2e8c5745480024` | `e869056d66c1db8aadc59fe6808c0a8c221454441ac6fb71156e4576d8a52fa3` |
| `reconstruction/IXIS_KAEDE_MODEL_V12.md` | 1.1 | 28,653 | `b0fcb083fb4ed3269b4a4522f4967d3f2c500303` | `2112c440fe6fe2716d3a805a31c169577e035315053458fa170cac80fc336e4d` |
| `reconstruction/IXIS_KARIN_MODEL_V12.md` | 1.1 | 41,371 | `882cdf2d4f819a23c056e32bdc90a2eaf446b7c7` | `6dd6d5163425d430be9371e97081fa48e196cb6003a3de23685ce1814ac8fa62` |
| `reconstruction/IXIS_KOYUKI_MODEL_V12.md` | 1.2 | 42,551 | `16f42e46cc54311cf7439e1554289949142ca63e` | `d56486a0c653e91f8c44e4af31cebb52118e679362522540b7738a403a280688` |
| `reconstruction/IXIS_MICHIRU_MODEL_V12.md` | 1.0 | 42,933 | `f4ad521064940bb69dc440749abf005324ebbfd9` | `281d250d84c5cd054dd3013ef496efdfba0aab34778440d5895b945a0714e729` |
| `reconstruction/IXIS_MIMI_MODEL_V12.md` | 1.1 | 43,046 | `7399f755c096924932127040b45bb6d7b031312d` | `5b59d58082df136e61b0db7b8e83dd8caf16c3dd8717e7e5b7941d90e6c2a17c` |
| `reconstruction/IXIS_RITSU_MODEL_V12.md` | 1.1 | 41,935 | `5c0a759a8a247487da5d5a97fb3625a097852e83` | `b8440e8cef440914718bdd7e25899a004fd4a48a126c1402453839ba7d2a4ab7` |
| `reconstruction/IXIS_SHIORI_MODEL_V12.md` | 1.1 | 14,478 | `ef5ab12b821fbe1e52232baab3c7b159ebd9def2` | `0e3e01b0f7f6005badb4151a021b8814b55e78033d04230eff22dac589f5959d` |
| `reconstruction/IXIS_SHURI_MODEL_V12.md` | 1.0 | 28,102 | `624cd2f5b036b44b6ac507477ed5900d6e0c96c0` | `49e11545f1c9b4bdcef04f5fddcc2ca79357949b180ce46fa80753c0f138948a` |
| `reconstruction/IXIS_SUZU_MODEL_V12.md` | 1.1 | 42,800 | `7c7b5cda10580959d3373ea377694da30ec83756` | `d8118d79ffd5b482e25a316adaec1c1c5e2f0bac6c5044cb40b60810e742d1fa` |
| `reconstruction/IXIS_TSUBASA_MODEL_V12.md` | 1.1 | 42,827 | `3b67c0f33d2e3871b622a08c54edc73741a5a14c` | `4c6fd3e1a6f0444284dc0c8c73a0cf5bdda268307e783df4c55ad1bc0d939766` |
| `reconstruction/IXIS_TSUMUGI_MODEL_V12.md` | 1.0 | 42,510 | `4b1dcfab616dd56945128ab15840a12ff146cd3d` | `46a17a511b72cf410b43ea798dc8b908c34f0a8a605ee207faef4f622fdda8c2` |
| `reconstruction/IXIS_URARA_MODEL_V12.md` | 1.3 | 42,059 | `d20ad6e585c5b71cc800bdfffcee804434d5a92c` | `1645d58f852f10a3b52f5326b77f23457b2eb59a44967698b2ce89845eb9d537` |
| `reconstruction/IXIS_YURI_MODEL_V12.md` | 1.1 | 42,989 | `3189cc36b28562cd0bd26f1d731a9b44015102f9` | `7122d974ef67eb0e07a598b1e2a9df784908dc55c6c66a0e7dbaea5e53e492a7` |

### Reconstruction: validation records

| Path | Version | Bytes | Git blob | SHA-256 |
| --- | --- | ---: | --- | --- |
| `reconstruction/IXIS_ANON_VALIDATION.md` | 1.1 | 19,414 | `9976e6883ce1eed0b0af160a1ba78a0f4f94c927` | `637035028c841e704ad2d2c40b3b4ebb299a19b9dd773bb2b09cb55ed0cb464c` |
| `reconstruction/IXIS_ARIA_VALIDATION.md` | 1.0 | 19,478 | `1a97793c2d7a51cb2ca6de4a46b5bd499971d730` | `bc505784691971e793f13ad489252de34e0034b21bd6b60a836f750e8c239465` |
| `reconstruction/IXIS_HIBANA_VALIDATION.md` | 1.1 | 19,842 | `ab534d4bf8d4cf28ff0806d1421b25c6f119d65e` | `9357cd36750255eb45fe5d7a49cd511299b59edeae5b98b4ef1fd7404b5b67cc` |
| `reconstruction/IXIS_HITOE_VALIDATION.md` | 1.0 | 17,988 | `0523c10187a784c683a24c28d9ca58ab2be32ec5` | `5298e63c877614fa517080cef26416d35caa21436bf0d3aaabf5c88426796607` |
| `reconstruction/IXIS_IBUKI_VALIDATION.md` | 1.1 | 20,172 | `b26b245f154f17ba1540655542cf0337ee79376e` | `8da223ee314a3c2b815c03e3ad7689e44d387d872bc72f191a40169fd596a436` |
| `reconstruction/IXIS_KAEDE_VALIDATION.md` | 1.2 | 19,608 | `7bb2d07f30a7b4fa8b4984a6291eb6a3bf226ebf` | `bdefb2fe0e55d26641435ae7939c68071a4a1ac0b07ddd0b876315b1795ebef9` |
| `reconstruction/IXIS_KARIN_VALIDATION.md` | 1.1 | 20,140 | `009d62d22ed4c3456c2a7eac88ebf2618130ded9` | `32423a2da38d67fb371676272bf5cda1711e54e6ce2d3958e5d3dd6df63f20cd` |
| `reconstruction/IXIS_KOYUKI_VALIDATION.md` | 1.0 | 19,362 | `34ef92f9726be8cc35c7964aa392176f6527cf13` | `aa2784a4938ca79f981876881ded25f54b6cca6dab3756844632c5b419afaba9` |
| `reconstruction/IXIS_MICHIRU_VALIDATION.md` | 1.1 | 20,757 | `eacd70e84ad7371fa5514decca948150c35a2b98` | `0e634bcbbc75fa1360c41f83b98639b5e67598d01fba9e1acd82861218759c0b` |
| `reconstruction/IXIS_MIMI_VALIDATION.md` | 1.2 | 19,931 | `6d1f2a462bc57665b06adb8801aad46c382f227b` | `fe16a2b2afed94097c23260d1478181e0d604ef3d51e7c9b278c95778f5be3e3` |
| `reconstruction/IXIS_RITSU_VALIDATION.md` | 1.0 | 18,477 | `d0045d256ec182139d84fa78d9bea163cbc66ce5` | `a8612c59caaf75085d9dcd95993045392ca9c65cf2b5ccf527e5fcaf59cb47b8` |
| `reconstruction/IXIS_SHIORI_VALIDATION.md` | 1.1 | 20,408 | `950695c07b821dc742b45e648b141d0b5b19f7d4` | `404df1826d86fd89e109b6b9d71c888461ab0272b968a37aad48b67102eb6f9b` |
| `reconstruction/IXIS_SHURI_VALIDATION.md` | 1.1 | 19,989 | `d7f764201af90930daa660ad499b882460ddae60` | `b02d430350fb8064dab39ed1bffaf1fec36d49f5fca6a70f884fe85baebf4cbe` |
| `reconstruction/IXIS_SUZU_VALIDATION.md` | 1.2 | 19,021 | `3f6904153e0db9cf8c64555818cabda33dfba46b` | `5e831e1de81997f979538997b5a0c1c1507874fb6b58bd6a604c71d7d319772a` |
| `reconstruction/IXIS_TSUBASA_VALIDATION.md` | 1.1 | 20,186 | `8a1e04bf7851ebf87eb17b3734fed7a2f31bdb36` | `5db5d2b402b5749d76e663c419d098c6c8043c96f6b1c160b85c55c70e8aefe5` |
| `reconstruction/IXIS_TSUMUGI_VALIDATION.md` | 1.0 | 18,856 | `4c370cd6e1d332454820afe31b565e7f1ffbc6f2` | `c677d67a6d6a550ef9789499d470cf2718fd084853d129ff12d1943247d6f5fd` |
| `reconstruction/IXIS_URARA_VALIDATION.md` | 1.1 | 19,302 | `2a2bc15181e7a97a0fd8431e3d8f54b4c8b9fd4f` | `c9dc70955eb50f4dc72edc09b6c328e8a8d551494f327a8dd260171e0f7dfc35` |
| `reconstruction/IXIS_YURI_VALIDATION.md` | 1.0 | 19,183 | `6f4f41bb5f556f54d4cc1324622002cabbc758de` | `98e8609f7ccee672cc9be63f78d971b0a7189de2027a4e97947013aab318125a` |

## Documents of the closing commit

The closing commit follows the frozen commit directly. It adds 3 documents beside this manifest and changes 5. The change is confined to the state of the run, the links to the new records and the histories of the documents; the [closeout](IXIS_FIRST_PASS_CLOSEOUT.md#s8) says for each what it was. No reading, checkpoint, ledger, portrait, study, evidence map, register, model or record of a test of a model is among them. This manifest cannot list itself.

| Path | State | Version | Bytes | Git blob | SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `CURRENT_STATE_AND_CORPUS_MAP.md` | changed | 3.4 | 25,280 | `113e1c2366d97165cb34e7d5ecf7dc1ec785ef50` | `90039659ab85731b67681d57a205b8aefb0848ae69c4473926fd11aef26883d1` |
| `IXIS_SOURCE_INVENTORY.md` | changed | 2.5 | 24,481 | `85864a2a50c46cc904062f93efaa652983e9ed45` | `ae8450dcc3008edf82b07dfacd2c0b06d68432f4fabc9197e0525643e8bef47c` |
| `IXIS_SYNTHESIS_ARCHITECTURE.md` | changed | 1.11 | 36,454 | `cfd27ca1fcad0d60939613a614a8ecfa850fe694` | `0b8c39878890aad1b45eecab0f69c16444ad6d5a0abb9255d069096ec3427fd9` |
| `audits/IXIS_BLIND_CREW_BASELINE.md` | new | 1.0 | 5,473 | `c1904010e8bcf721b43b490c9fd06885912ef2b5` | `5ae475dcdcbee5e78b6f54dad414e73fe46d5b913627b236386a2e7b994ad1dc` |
| `audits/IXIS_FINAL_VALIDATION.md` | changed | 1.2 | 13,760 | `deb60c33359f4b14c4446b32a6f3fdcdb22fe435` | `5adfb748603c4a521b0128b66a7734aea9e82618a2c4feb92f82421609363c8c` |
| `audits/IXIS_FIRST_PASS_CLOSEOUT.md` | new | 1.0 | 35,303 | `6de89ab78d27647f412bafcdd8ba3c32f7bb5ef3` | `08f0a5b1cf7a075ce992e4933e44b9e7232fd2ac4a02dc01cedc02dee5e5afbc` |
| `audits/IXIS_PORTRAIT_AND_STUDY_ACCEPTANCE.md` | changed | 1.6 | 49,361 | `5cb45649afc08e19d1da75f36af753f443d20daa` | `db886da634f8a292a353fbe4952cbacca79e7232ec317646f91e3f68efefdd6d` |
| `audits/IXIS_SECOND_CREW_HANDOFF.md` | new | 1.0 | 21,612 | `0851cdb17b9d269b56712522fb7aad19a8b6e31e` | `97a9c9988a9a555576a01d5b37a3ee2d1c5a7d196acaceb280a9aa4d418daf90` |
