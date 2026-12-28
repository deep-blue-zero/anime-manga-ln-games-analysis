---
title: "Agents of the Four Seasons — Evidence manifest"
artifact_id: AFS_EVIDENCE_MANIFEST
artifact_type: audit
series: agents-of-the-four-seasons
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AFS-INITIAL
authority_scope: "Identity of the eight source files and of every project document at the frozen commit of the first pass, and how to reproduce both"
source_boundary: "Eight verified Japanese Dengeki Bunko books, AFS-JP-SPR1-W01 through AFS-JP-TWILIGHT-W01"
basis_commit: "cbb01b9fc0b09ddef40de71898bb122345173f89"
canonical_home: series/agents-of-the-four-seasons/audits/AFS_EVIDENCE_MANIFEST.md
created: 2026-12-28
last_updated: 2026-12-28
do_not_use_as_literary_evidence: true
recommended_reasoning_class: ROUTINE_FAST
---

# Evidence manifest

This manifest fixes what the first pass read and what it produced. The frozen commit is `cbb01b9fc0b09ddef40de71898bb122345173f89`. It holds 112 files of this project. The manifest itself, the closeout report, the handoff, the neutral baseline and the last update of the corpus map were made after it and are not in the table.

## Source files

| Order | Witness | Bytes | SHA-256 of the EPUB file | Check value of the extracted text |
| ---: | --- | ---: | --- | --- |
| 1 | AFS-JP-SPR1-W01 | 14,465,581 | `812740700b1bbc50120af97f0149e0fd61be3ae28ff84e893f16e485db0ca500` | `ca1e008a710b04d900107b1a13b95a112328521db8078e2207770139cf065e00` |
| 2 | AFS-JP-SPR2-W01 | 15,300,238 | `aef6cfa8d965b05ac53ccfe5c3156d27adaa87fe08c5803996daf1b59e522739` | `b6d59aaac1700824d4ce4f5b7de8ce73e5a4db28b30e84c0c79692d47945bbf4` |
| 3 | AFS-JP-SUM1-W01 | 8,567,060 | `1c2aecc87a6988a2e074843fc82f1ed38e4889aa705a713efa371c152751a9d7` | `219682b6357a1765044bb4e02d5fd107f0622e6a17e534e320325a258636c578` |
| 4 | AFS-JP-SUM2-W01 | 11,145,231 | `945c74d02f30f8e3088baec51945574746ba977bbc85583d0c62a52a0a495ade` | `d3e8718d92ac24b0bb81a494c101bf916272e85e5b04e6e1e8f73a88aa591a3a` |
| 5 | AFS-JP-DAWN-W01 | 9,623,975 | `40d7b4ace27a051d146056396be9986b59be987b30e1f66aa7b3eeb9f25e09a5` | `97cc41df4363e147b1e60ba8ee51ca21ecbc79b28b7ee5c50d103530612baf0e` |
| 6 | AFS-JP-AUT1-W01 | 7,401,528 | `7591edb6551783240f75201daddbf4b262f95290d02a3d24cb3d6a6c6b677d5f` | `fe23a77bf9dc9420f8fdda20069cc8562fcc38a15d4984baa06d4e10bff1b35e` |
| 7 | AFS-JP-AUT2-W01 | 10,199,450 | `a7b582a218cc15744b8ade44e598226273d999d5414d224a60f1cf5ceac6c6cd` | `d48f23e7e933eb1a949267519755459cce5d31139b22b511a0d7abce4041720f` |
| 8 | AFS-JP-TWILIGHT-W01 | 8,217,203 | `2a636261b49db5b36f390babcd0e4fca2314bb0318b3012aa9a3e50e8502130a` | `d1d37c98e113dd8ee882730ce6f7f89b7a8ea6c2b814f454afab454665ce686c` |

The files belong to the owner and are not in Git. The check value is the SHA-256 of the lines `sNNN.txt <SHA-256 of that file>`, sorted by name, for the text files that the extractor `afs-extract/2` writes (SHA-256 of the extractor `2a14ef7a68ffe45e86d74d713f6de51df1ec4ce9343f3b45aa3015aec7ebe3de`). The [neutral baseline](AFS_BLIND_CREW_BASELINE.md#locators) gives the rule by which the paragraphs are numbered, so that every locator can be found without the extractor.

## How to verify

1. **Sources.** `sha256sum` on each EPUB file, compared with the table.
2. **Documents.** In a clone of the repository, `git ls-tree -r cbb01b9fc0b0 -- series/agents-of-the-four-seasons` lists the blobs, and `git show cbb01b9fc0b0:<path> | sha256sum` gives the digest of a file.
3. **Statements.** A locator such as `TWILIGHT:s033:p0120` names book, position in the reading order and paragraph. The documents contain about 19,900 of them. A script has checked that each names an existing paragraph or picture; whether the passage supports the sentence was checked by the reviews that the [closeout report](AFS_FIRST_PASS_CLOSEOUT_REPORT.md#acceptance-evidence) describes, in some documents for every locator and in others for a sample.

## Documents at the frozen commit

Paths are relative to `series/agents-of-the-four-seasons/`.

### .repository

| Path | Version | Status | Bytes | Git blob | SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `.repository/series-registry.json` | – | – | 768 | `e08e409fa01d` | `241f5e8b91b41c7ad84e41022dc66487b781e23a17f21e3e4130c753c409e51b` |

### (root)

| Path | Version | Status | Bytes | Git blob | SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `AFS_ANALYTICAL_METHOD.md` | 1.2 | canonical | 7,109 | `b9ee9577ad26` | `86740f126abae1dcd38afcdd71d838d38ed1628c7ff435505caba1c7586fd96e` |
| `AFS_BONDS_AND_DISCLOSURE_LEDGER.md` | 2.5 | canonical | 270,366 | `f5d4cc9d5ca2` | `e1e301d954697604c3758a5c14ad99cef26991f0bea453e4b3fe9074853e5a4f` |
| `AFS_OFFICE_AND_SEASON_LEDGER.md` | 2.4 | canonical | 165,070 | `31aced8ba828` | `0970a9a9f121db5d2ccdf81898f927d688545bda02ebd2b6132f3c0801877c28` |
| `AFS_RECONSTRUCTION_SPECIFICATION.md` | 1.3 | canonical | 12,613 | `7ce01190e3b3` | `49505689eb7dbcbb4741260feec85c70eb6336a2e7994249db4bbf6dbe31d641` |
| `AFS_SOURCE_REGISTER.md` | 1.10 | canonical | 12,255 | `52e98b201bbe` | `9ed5d3db6e010dea7da29b00ec0cef9ccf1bf416deab0be35d63e27a4b960322` |
| `AFS_SYNTHESIS_ARCHITECTURE.md` | 1.5 | canonical | 17,725 | `e6d4a8adcaf6` | `636af6fd7a8e00e8a5f0b1bc25b4aa389c787d4af45a56557267a22756560634` |
| `CURRENT_STATE_AND_CORPUS_MAP.md` | 2.5 | canonical | 14,167 | `5975a8c8700a` | `a71b3e74d6ed5b59374ddb825a6a47f709bd1ee0b1d0bcb5605d9951fcb713b1` |

### audits

| Path | Version | Status | Bytes | Git blob | SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `audits/AFS_CLOSEOUT_READINESS_AUDIT.md` | 1.4 | canonical | 25,603 | `120925e4ac55` | `53b9ce45b15c7344c9a07512fcdeb906ad642113f2cfc5d6059323c7fa63df61` |
| `audits/AFS_CONVERGENCE_RECORD.md` | 1.1 | canonical | 21,667 | `81996419f3b9` | `d4e654bb5f745fa70008e713a5f5b43d81a0ddb554318789c6bba05846fc3c1f` |
| `audits/AFS_PORTRAIT_ACCEPTANCE_RECORD.md` | 1.0 | canonical | 12,771 | `32c5e916221a` | `935dd4894323177e1aac13ec7963bce7eab5ce61065227dae58e97647d8b2749` |
| `audits/AFS_RECONSTRUCTION_VALIDATION.md` | 1.2 | canonical | 83,570 | `0141e84017be` | `b4f248602defd59497eee642147356b6c7ecc95c37bcef0219dbee75f284d939` |
| `audits/AFS_UNRESOLVED_FINDING_REGISTER.md` | 1.1 | canonical | 91,269 | `0bf42859b2a0` | `f92a84847340f335e7af9c12bb6d6261dc905b6919165f0280a273a645ffe123` |

### characters

| Path | Version | Status | Bytes | Git blob | SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `characters/AFS_AYAME_MONOGRAPH.md` | 1.2 | canonical | 41,974 | `7b3d5ecb232a` | `7bbbbacff82370d788c1c58cf296992c272ff150780bf4833b2ff02ab0677283` |
| `characters/AFS_AYAME_RECONSTRUCTION_MODEL.md` | 1.0 | canonical | 20,504 | `bbc442af7984` | `96cd494ba08c45420dd063bd8592478c1501610e0d9c542abbc4aef990eea0f8` |
| `characters/AFS_CHARACTER_QUALIFICATION_REGISTER.md` | 1.5 | canonical | 120,340 | `b359db9b06e6` | `eee6265f13037936655ab31ee20b1c475af27e3585671b0de1ddd7c7fa77a45b` |
| `characters/AFS_CHLOE_MONOGRAPH.md` | 1.1 | canonical | 18,786 | `3dc3dc5ed9b8` | `5be56c9dddbeaf7d2ee2935fb25d5a70e03c82c7a6cc516b542a223ed3cdb3d1` |
| `characters/AFS_EISEN_MONOGRAPH.md` | 1.0 | canonical | 21,532 | `b7054925e7a3` | `bab0aee131e67e215838ece73b33335aefde8a9e35d222cdb1a9e3fe8ebb0645` |
| `characters/AFS_EISEN_RECONSTRUCTION_MODEL.md` | 1.1 | canonical | 12,268 | `d4ea11eacc80` | `09efcaa1819b976589dc12c3664581552717aff3957408efe24a75437cace398` |
| `characters/AFS_EKEN_MONOGRAPH.md` | 1.1 | canonical | 39,858 | `a81b01a29c9f` | `4a5d8b73836c2d92f7e604233b55ef083f1361e58fea88e17278f5beb02c2b35` |
| `characters/AFS_EKEN_RECONSTRUCTION_MODEL.md` | 1.1 | canonical | 22,134 | `f016557b7aff` | `a27d529086ebdce34b1ae2f08321416c022aa24abb340e96627ad0fca12ae9ab` |
| `characters/AFS_EVAN_BELL_MONOGRAPH.md` | 1.0 | canonical | 21,447 | `78270c793c8d` | `784ecf524976395be4dee26f973779a7855ab37406093d80cbe4a848a9270f62` |
| `characters/AFS_HAORAN_MONOGRAPH.md` | 1.0 | canonical | 14,026 | `cf22c53843d8` | `db860611ac8a4027b089baaa24b484e9469ecda2f901181cd15e206012feb613` |
| `characters/AFS_HINAGIKU_MONOGRAPH.md` | 1.1 | canonical | 49,218 | `cc29f3b235e4` | `013bce8da2e1d1d5f2bd7ce2197f9e851ff5357c2dd8cd006ba1d035bddcc6f7` |
| `characters/AFS_HINAGIKU_RECONSTRUCTION_MODEL.md` | 1.1 | canonical | 24,267 | `a852fc7e5e96` | `9826ab7a49d33bda64b020e26f682ec37bf3410cae212fbd575ff30318f8a38e` |
| `characters/AFS_ICHIZU_MONOGRAPH.md` | 1.1 | canonical | 31,416 | `84fddb51f24b` | `4ab2ea398906452b4e05ead33d1129a0ee726e9435b1b4db6ee92131bb82ce5c` |
| `characters/AFS_ICHIZU_RECONSTRUCTION_MODEL.md` | 1.0 | canonical | 22,173 | `1d668ffda4a0` | `6649b4029b58892afb4bd7f45be7c4b1070613af2aa32e55ab7dbe5b4804902f` |
| `characters/AFS_ISHIHARA_MONOGRAPH.md` | 1.0 | canonical | 18,197 | `6391ad1f7e5b` | `776290a19d39ec4cf3593e4574934592034921f84c3dd5ca9892339bb4425c71` |
| `characters/AFS_ITECHO_MONOGRAPH.md` | 1.1 | canonical | 55,079 | `172665babb24` | `f84fb1a6d93a4de67fe8caa2e2761c98e33e50aa6b39960d20cdbd06782ab55a` |
| `characters/AFS_ITECHO_RECONSTRUCTION_MODEL.md` | 1.1 | canonical | 23,818 | `d8586811879c` | `42955000d1e32b21e73e67144bdd572ffe800b338f0a9a55be6ff93c406b6bf8` |
| `characters/AFS_JUDE_MONOGRAPH.md` | 1.1 | canonical | 30,519 | `f5eb827a2e27` | `2c8524462a5f45e2c47f88c6152bd17b6fe69ee5d2af3da9a80294781c8ef91a` |
| `characters/AFS_JUDE_RECONSTRUCTION_MODEL.md` | 1.0 | canonical | 23,836 | `2d7f576fa343` | `42710c99ae96641a2c2f8e0181cd0d2f7a3484e304886f66f46b57f2e9f4e6ec` |
| `characters/AFS_KAGUYA_MONOGRAPH.md` | 1.1 | canonical | 46,030 | `c827078a3e63` | `2ae694cba810ed73ff32c178c1109d2485fda16d445d7d086ee4836a415ed79b` |
| `characters/AFS_KAGUYA_RECONSTRUCTION_MODEL.md` | 1.1 | canonical | 25,445 | `00c97c713957` | `f662d4766d1035cdd2bd07a073de14299dc1d54002adf912f4d4adf599732fd1` |
| `characters/AFS_KAYA_MONOGRAPH.md` | 1.0 | canonical | 50,144 | `f4e903e4cc9d` | `983c2d186e0c75d4a1f64e25541254160d9f0ce8d76aa7033c035085d1dac644` |
| `characters/AFS_KAYA_RECONSTRUCTION_MODEL.md` | 1.1 | canonical | 21,584 | `18207fcd1603` | `5d9752f9da5bf54020be26136d588d976b98be99485ab662cc4fa1d65cbc2183` |
| `characters/AFS_KIKKA_MONOGRAPH.md` | 1.0 | canonical | 22,407 | `a6f7c724fc4f` | `aa6c1e0794041880b3a45c90427736a6eb07eeffba346228547591fa038bc77b` |
| `characters/AFS_KOBAI_MONOGRAPH.md` | 1.1 | canonical | 25,612 | `e7247098ffd3` | `bc6835b941c4fbf3d3afa8f07773e26ef9a8b2d46478f4c31a590a98620a91da` |
| `characters/AFS_KOJIRO_MONOGRAPH.md` | 1.0 | canonical | 21,670 | `dbaedb34ed89` | `1a50ceb7c3d839d574d6e062e481f96d47b3e12940c87fb074317f8a46d01ef8` |
| `characters/AFS_LEO_MONOGRAPH.md` | 1.1 | canonical | 17,334 | `09a89b3e8c80` | `06620ae35a7b7842d12ff1a37573f4f8d27b431e6260e64a5900fc857fb851a7` |
| `characters/AFS_LIAM_MONOGRAPH.md` | 1.1 | canonical | 32,966 | `b48046dbfcdb` | `7b77c6eb171fdbaba63d1a8f339a693d9fbc5da994049409d582a8788fcc2fd7` |
| `characters/AFS_LIAM_RECONSTRUCTION_MODEL.md` | 1.0 | canonical | 23,613 | `a3136c2d59a5` | `4bd61aae9eca6e34707a125224dfb07957ec4750995eb87c8ae99719b065fdfa` |
| `characters/AFS_LOUISE_MONOGRAPH.md` | 1.0 | canonical | 15,452 | `58e0fceef922` | `7c825d27fbb309b5f5fd538249bd13328b3eaf6a9bfe1727bc3692d72440e0e7` |
| `characters/AFS_MIKAMI_MONOGRAPH.md` | 1.1 | canonical | 25,438 | `41bf9dfa53b6` | `34ca6baa1eaad3fd88ea4a3e27e2b95b1b6b4382e9494c38e0f57878f859c3f1` |
| `characters/AFS_MIKAMI_RECONSTRUCTION_MODEL.md` | 1.1 | canonical | 13,273 | `5fe2e198afb9` | `d4c85b1542ccf18961dc4e992e1392cea4b5a4bd3a54bcd6285f5b04bb5d2d74` |
| `characters/AFS_MISUZU_MONOGRAPH.md` | 1.1 | canonical | 32,972 | `dccc58fced0e` | `fb2765822c3ec20fa1746268c9bc62d65f13fe3332cb39ca6a1e062768792aaf` |
| `characters/AFS_MISUZU_RECONSTRUCTION_MODEL.md` | 1.2 | canonical | 14,655 | `902b6ba57337` | `cf75e32ad7f932ac17ba4b2370e7ecb3943950f9dedf9faa9d9a5493496b26d4` |
| `characters/AFS_NADESHIKO_MONOGRAPH.md` | 1.1 | canonical | 55,638 | `5a8f6df14f6f` | `51b7aae1aa882c5a48fab26ae415d16f1681d97eda81b9dce84fa2969234aa82` |
| `characters/AFS_NADESHIKO_RECONSTRUCTION_MODEL.md` | 1.2 | canonical | 22,260 | `170942c96902` | `f2d750b8d555b94baed624cfc37261619b537f77555adbe1bde44d232e3710bb` |
| `characters/AFS_NAGATSUKI_MONOGRAPH.md` | 1.1 | canonical | 19,051 | `65a8da6bedf2` | `0479959ba166ea08f73b55016fa645e7f63a2f8afaba9eb99cf6f74f66cb02ba` |
| `characters/AFS_NAZUNA_MONOGRAPH.md` | 1.0 | canonical | 15,034 | `ad3ec21911d6` | `920498b59332c89fa83e5ec9010176b3cb32486e35687ab5b8e8b226a6539051` |
| `characters/AFS_RAICHO_MONOGRAPH.md` | 1.1 | canonical | 44,434 | `4782a4c0d55f` | `009f7189002aa17070d939957930609ed8390a42b3242c4c1a20a47ed5a4af13` |
| `characters/AFS_RAICHO_RECONSTRUCTION_MODEL.md` | 1.0 | canonical | 19,450 | `7100d6ec0add` | `b234d2af65ac565d1a09258b56f3200f6aa8f4c4e94625dfaccd392fd1b782de` |
| `characters/AFS_RENRI_MONOGRAPH.md` | 1.1 | canonical | 46,401 | `3477dbd2fe1e` | `78c18bda8d97ffae076f804d22bd28e02c5e43c3666ae369518b543aff5f6e37` |
| `characters/AFS_RENRI_RECONSTRUCTION_MODEL.md` | 1.1 | canonical | 19,009 | `a04e20a1f1fd` | `7443c22a56315362cddd6947bdc4341ca292a055681441d0a24b877dc372922e` |
| `characters/AFS_RINDO_MONOGRAPH.md` | 1.0 | canonical | 48,894 | `59fd07857e61` | `87a0c06eb249d214322ae8ee19b9fae0a6a4ec847a039478abed480455ee3513` |
| `characters/AFS_RINDO_RECONSTRUCTION_MODEL.md` | 1.2 | canonical | 22,474 | `4fd459a2ff95` | `339c7ccb1db7ac3998081cba77e70b418bc75f922c2e2857893e306f58ddf290` |
| `characters/AFS_ROSEI_MONOGRAPH.md` | 1.2 | canonical | 50,575 | `808fe5d29d14` | `e5323be52ed7c3f370d180f7a575379dfb0c1065064c6ac39eccc95ff50f1fdd` |
| `characters/AFS_ROSEI_RECONSTRUCTION_MODEL.md` | 1.2 | canonical | 23,641 | `806f8bb344ee` | `5dbde9093a59c62a4a39e88e67169026619600d3b28dc8f7df15fa81361046e5` |
| `characters/AFS_RURI_MONOGRAPH.md` | 1.2 | canonical | 49,930 | `90472673a923` | `0236a9b305d7e3fe0d22b41fc0ce6520d78aa8918b210033e61e05a47515573a` |
| `characters/AFS_RURI_RECONSTRUCTION_MODEL.md` | 1.0 | canonical | 21,967 | `a107eeef0947` | `f3aceb6e2b2b5df5e825c7cc6656e969c0c605905b7eca175e1cb7fa751c5640` |
| `characters/AFS_SAKURA_MONOGRAPH.md` | 1.2 | canonical | 52,071 | `da8a0e95549b` | `55532cba46f3b993e51beae55c42c3d03e7ebc05e538790e767075a85e525656` |
| `characters/AFS_SAKURA_RECONSTRUCTION_MODEL.md` | 1.2 | canonical | 24,534 | `7478bd4ab77d` | `2795ee1d6906aa5395865f6f7d55a9c550d2484248624988c3583fabc1aba6f0` |
| `characters/AFS_SANEKAZURA_MONOGRAPH.md` | 1.0 | canonical | 22,878 | `69081cc1c21b` | `105d744ca94ad76cf1eada1ec94a4e99b5c1f5d8e315b8c04c555fceac0d8c0b` |
| `characters/AFS_SANEKAZURA_RECONSTRUCTION_MODEL.md` | 1.1 | canonical | 16,071 | `3bbe72fcf681` | `199ae606c1016a4c8a52fccb895a2723ac7cb5f580d3d13d9a16ff88095d1023` |
| `characters/AFS_SEIRAN_MONOGRAPH.md` | 1.1 | canonical | 27,174 | `41113f02be92` | `f561ecf47cbfca09cdba7a34e2eeb1587b038cb8493c5053954ded3f282ffde9` |
| `characters/AFS_SHIRAHAGI_MONOGRAPH.md` | 1.0 | canonical | 19,341 | `6cde55a49464` | `ed81870f833c4d52c6a5fb8857f3180ad8d2784ac1b22689cc2391f6d04b026c` |
| `characters/AFS_SHIRAHAGI_RECONSTRUCTION_MODEL.md` | 1.1 | canonical | 15,672 | `6811d1ad8378` | `65a987e0520e51fb00339460f61a56cece91e4eef4a9b106cc90f7b99f1e35d8` |
| `characters/AFS_SHUNGETSU_MONOGRAPH.md` | 1.1 | canonical | 19,749 | `96c70848878b` | `451ed51656ae8dc6268e7552715f9afac74dfff3c1406c5aa5440d2d9e6846c5` |
| `characters/AFS_SHURI_MONOGRAPH.md` | 1.0 | canonical | 21,348 | `6fabef601391` | `d432670be188a86a2b0eb8502c3c9b86755ff273cea5f00069325d51dc3cf454` |
| `characters/AFS_SOSHI_MONOGRAPH.md` | 1.0 | canonical | 23,700 | `fd93038a82b2` | `217cf099eb1892b2b5ad9255c04a0075977d20c4f573653e970b3183f6ddcf17` |
| `characters/AFS_TAIGA_MONOGRAPH.md` | 1.2 | canonical | 24,983 | `9072becb645a` | `c3de55bb3717087201ff97f76796ed21b8e6fd40ed6c2530d42379da4da16856` |
| `characters/AFS_TAIGA_RECONSTRUCTION_MODEL.md` | 1.1 | canonical | 21,886 | `1987234b7b66` | `c43733b6858504c5424ec974f5c26e5a1b6da429c11ef52589623aa8e532960a` |
| `characters/AFS_TERUYUKI_MONOGRAPH.md` | 1.0 | canonical | 21,370 | `6db6242f85ce` | `b239c1d8e293aa7450c32e304291e0152aca926cdbd9fde7699e0b6f6e2a1484` |
| `characters/AFS_TOKO_MONOGRAPH.md` | 1.0 | canonical | 22,486 | `d827455923fe` | `1be1efaed7b9d04e9fcd617c819c3cb9d0e347014a82dfce0facd1e181d95cbc` |
| `characters/AFS_TSUBAME_MONOGRAPH.md` | 1.0 | canonical | 20,787 | `657e2622eef7` | `1f12c508985362d84635040cfb7a8ff0f95ef2ee4a1f039b454c5583c54679df` |
| `characters/AFS_TSUBAME_RECONSTRUCTION_MODEL.md` | 1.1 | canonical | 16,288 | `abefcc5f79e0` | `de65ed95788e82c915c354100e933a22a5b1f4ebcae0a928db8ade7e8b583080` |
| `characters/AFS_TSUKIHI_MONOGRAPH.md` | 1.1 | canonical | 40,862 | `a8e2d909b4d5` | `2f826aef44bae6b4d1ee7df90ee9c723e34972a5a2b59038e02340ef824c2649` |
| `characters/AFS_TSUKIHI_RECONSTRUCTION_MODEL.md` | 1.1 | canonical | 24,503 | `1bc76a56c068` | `205484f0a94bd564533913139f0dc2420170b1d4e8608a50666772b68d6fe045` |
| `characters/AFS_YIJUN_MONOGRAPH.md` | 1.0 | canonical | 19,567 | `1ed59f122f1d` | `ddb54fedc3c1f467525088000588afdd47d13604aaf29bb088e1eeeaf6673238` |
| `characters/AFS_YUZURU_MONOGRAPH.md` | 1.1 | canonical | 39,377 | `a95259193933` | `b5cf28b9fdd403c7a324755e05f9d9da1b5c4b4fb43c01ab89c835e730fd7cc7` |
| `characters/AFS_YUZURU_RECONSTRUCTION_MODEL.md` | 1.2 | canonical | 20,509 | `291a985a619b` | `408a8fa33b7cce986166a62c2a95ac852586c9b071132cfce7d383d6ae52e925` |
| `characters/AFS_ZANSETSU_MONOGRAPH.md` | 1.2 | canonical | 36,896 | `3c4b5a2390fb` | `46065f52599168da80d3841f35130b53141bb921a33ff73b7f9c6bc7f6fa9626` |
| `characters/AFS_ZANSETSU_RECONSTRUCTION_MODEL.md` | 1.1 | canonical | 23,740 | `54616b1ff92b` | `fe404cf1c61d64f7070a146a8c9e25880d6634dd35069e4ea5b2e2b0efb1c8f2` |

### checkpoints

| Path | Version | Status | Bytes | Git blob | SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `checkpoints/AFS_AUT1_CHECKPOINT.md` | 1.0 | canonical | 38,984 | `54dff8e08438` | `46890d7e871e5eb63d3884e7f79b46510163dc76991d1101d7892fc106181c20` |
| `checkpoints/AFS_AUT1_ENTERING_STATE.md` | 1.0 | canonical | 7,251 | `d47cff38980b` | `7f6310918adf1482776929b1954e118b666a42cf48e8b56b3b5c36812ef9dda6` |
| `checkpoints/AFS_AUT2_CHECKPOINT.md` | 1.0 | canonical | 49,089 | `401e52652c38` | `c07c5bf13ab18cb31b24e3c05f3d31b8752dbaf9dab3939f421957f935f52f49` |
| `checkpoints/AFS_AUT2_ENTERING_STATE.md` | 1.0 | canonical | 12,629 | `892140798a32` | `f93d8a8efe46982471b6868ade775ec45d216c809c78af1571abca93637ee701` |
| `checkpoints/AFS_DAWN_CHECKPOINT.md` | 1.0 | canonical | 31,959 | `0386498d0eca` | `e068c824e039e36f91d43ab822c16fc72a8c9f15a48d36f7872366402b6a1cb4` |
| `checkpoints/AFS_DAWN_ENTERING_STATE.md` | 1.0 | canonical | 5,881 | `b35343de3720` | `109e4db10a6fa8816f1dcc8fe8cb6f86d0e787c47715c693303c40a4c7412dd7` |
| `checkpoints/AFS_SPR1_CHECKPOINT.md` | 1.0 | canonical | 20,187 | `642f0a342fa5` | `c44fa77f1073fde7fb907bd25e36855a0e63c529ce2f76b6d4c03bb802549084` |
| `checkpoints/AFS_SPR1_ENTERING_STATE.md` | 1.0 | canonical | 3,169 | `c4103cdfb042` | `4ddd2944dd018b0e2facefa74023ed9e73ff1a68e4cbf7c9da40fab894e965de` |
| `checkpoints/AFS_SPR2_CHECKPOINT.md` | 1.0 | canonical | 26,316 | `293ebcfb1a55` | `7880d4e277d23f1e163f1308daefd64f82d5225bf3b46766db4e1ffec6c63a99` |
| `checkpoints/AFS_SPR2_ENTERING_STATE.md` | 1.0 | canonical | 5,089 | `a9985230d105` | `c2197e23d2682d32c797b3d59051efb3af770c2eada7c76ac6c2a4e16d281b96` |
| `checkpoints/AFS_SUM1_CHECKPOINT.md` | 1.0 | canonical | 30,990 | `41c088ad033c` | `a072fdbf00e8dcbdabb795caaa8b47da265733f7c555f8491bb47dcfcc129396` |
| `checkpoints/AFS_SUM1_ENTERING_STATE.md` | 1.0 | canonical | 5,817 | `6cf45af690c9` | `22b5123b0e0ac33c409b5a297852cdcd44096ac618f0a4f84f017d3870718c8b` |
| `checkpoints/AFS_SUM2_CHECKPOINT.md` | 1.0 | canonical | 27,498 | `1ddf15d2044b` | `50d15fcbce54480aa1efb90c1df9d58dd74fcc1a961ee8877b661da1fd8e3511` |
| `checkpoints/AFS_SUM2_ENTERING_STATE.md` | 1.0 | canonical | 6,320 | `761923ec56c1` | `1cb5cc16f243fbbf55fc8094d54aec301632ea0a0753a358468e275fc2ea3ec1` |
| `checkpoints/AFS_TWILIGHT_CHECKPOINT.md` | 1.0 | canonical | 48,608 | `ea599abbbf7c` | `fc66e560127d37dfa751ca812764ce8a8002af30b625b9a9e5080a1402f62305` |
| `checkpoints/AFS_TWILIGHT_ENTERING_STATE.md` | 1.0 | canonical | 13,326 | `ea82c7655ab2` | `b49c455e6053c7bdff191dd8f0c7b8acb05e6ef3a9478fba2d731db00bb4d7be` |

### readings

| Path | Version | Status | Bytes | Git blob | SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `readings/AFS_AUT1_DEEP_READING.md` | 1.0 | canonical | 141,471 | `368609de31b0` | `0f702ac7a5aca8c19078d272bdb34822c17ba0463332f7410a97f992611fffc8` |
| `readings/AFS_AUT2_DEEP_READING.md` | 1.0 | canonical | 173,067 | `52d1b1d1a684` | `9442eb41506fe6b3485c3c8b02ad88b81cb4e0f47ac6867ac94a0917b7b7ea68` |
| `readings/AFS_DAWN_DEEP_READING.md` | 1.0 | canonical | 118,372 | `f217051cfb9a` | `483ce1c839ef9d5727fb039497257d0e81efc0c569e3c5361edf371cdc966862` |
| `readings/AFS_SPR1_DEEP_READING.md` | 1.0 | canonical | 75,691 | `474cd37cafc7` | `05d891931787613f31d51d84808092669c39b04fda688817a3240b2e9d55374f` |
| `readings/AFS_SPR2_DEEP_READING.md` | 1.0 | canonical | 110,270 | `b0b3632a99ec` | `c05ddf4a6369ea39c1ac8c4770faa1481ca0177e6f845915b6ac2891df259589` |
| `readings/AFS_SUM1_DEEP_READING.md` | 1.0 | canonical | 107,373 | `8137a4c92d45` | `7191ac45a9416cd4b00538498ff104fbe8251cd3cbd9fd3cf2f490865a7aba6e` |
| `readings/AFS_SUM2_DEEP_READING.md` | 1.0 | canonical | 130,763 | `11a0b5707a16` | `32d6357053ebf9a6be6d031e0dcea4f0231c572810db63e9d5d87965e217d11d` |
| `readings/AFS_TWILIGHT_DEEP_READING.md` | 1.0 | canonical | 155,672 | `eb9e8c0a2177` | `4e7b1886116697dfc284fd0ea61fa58bb0c35acfe31c046431dc8e5d1138e274` |

### studies

| Path | Version | Status | Bytes | Git blob | SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `studies/AFS_CHRONOLOGY_DISCLOSURE_AND_FOCALIZATION_STUDY.md` | 1.2 | canonical | 102,130 | `f5d7966c0013` | `0557066a2247a32f94a50225f0f1c94fc2df0cb75aee19522b4c6b3ee3271e97` |
| `studies/AFS_INTEGRATED_SERIES_SYNTHESIS.md` | 1.1 | canonical | 116,392 | `0a56d5b841fe` | `afe47df9f96f218e6890ea754df027d179104d8af096dae6f65a3160b6b7ccc7` |
| `studies/AFS_OFFICES_COSMOLOGY_AND_INSTITUTIONS_STUDY.md` | 1.3 | canonical | 91,921 | `74275308ab59` | `f953a2829edebc54f7a83e2f0de9ac3e9d2a74b22d09ef4bda3e96e7786c2730` |
| `studies/AFS_PROTECTIVE_AND_DIRECTED_BONDS_STUDY.md` | 1.1 | canonical | 101,030 | `b29969f28155` | `8838945901e60203fb604b69497d1c3e523bc2439aed6fa46a01ab297025e757` |
