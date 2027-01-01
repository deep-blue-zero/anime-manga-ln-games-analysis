---
title: "Style of Hiroshi Nohara's Lunch — evidence manifest of the first pass"
series: hiroshi-noharas-lunch
artifact_id: HNL_EVIDENCE_MANIFEST
artifact_type: evidence_manifest
generation: HNL-G1
version: "1.2"
status: canonical
authority_scope: "Identity of every project document at the frozen commit of the first pass; no source file, no finding, no verdict"
run_id: HNL-RUN-20261228-V01-V15
source_boundary: "HNL-JP-V01-W01 through HNL-JP-V15-W01, chapters 1 to 135; the end of the supply and not of the work"
basis_commit: "af4bb69e1cf61984ae132a98a33674604b608174"
canonical_home: series/hiroshi-noharas-lunch/audits/HNL_EVIDENCE_MANIFEST.md
created: 2026-12-30
last_updated: 2026-12-30
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
recommended_reasoning_class: ROUTINE_FAST
---

# Style of Hiroshi Nohara's Lunch — evidence manifest of the first pass

This manifest fixes which documents make up the first pass. **An independent crew does not open it before its own blind reading is frozen:** the file names alone show who is treated and how.

The frozen commit is `af4bb69e1cf61984ae132a98a33674604b608174`. It holds 84 files of this project with 5,514,004 bytes in all. Git tree of the project directory at that commit: `6c86ebfa1c6e01e90416d4dd4d344e97406303f0`. SHA-256 of the list of its files, one line `<SHA-256>  <path from the repository root>` for each file in the order of `git ls-tree -r`: `3fe67463570bbb531efc6573b87200305e01d887150c4969b4986c04ede56290`.

**What is not here.** Neither the names nor the digests of the fifteen source files are given; they belong to the private evidence. The [source inventory](../HNL_SOURCE_INVENTORY.md) gives the opaque identifiers, the number of images and the maps. The notes of the readers and reviewers are private too.

**What the next commit of project work adds.** This manifest, the [closeout](HNL_FIRST_PASS_CLOSEOUT.md), the [handoff](HNL_SECOND_CREW_HANDOFF.md) and the [neutral baseline](HNL_BLIND_CREW_BASELINE.md), and the entries in the [entrypoint](../CURRENT_STATE_AND_CORPUS_MAP.md) and the source inventory that name them. A manifest cannot contain its own digest; Git holds the identity of these files.

**How to check a row.** Paths are given from `series/hiroshi-noharas-lunch/`. The version is that of the front matter; for the models, registers and validation records it is the field `model_version`. A file with neither has none.

```
git ls-tree -r <commit> -- series/hiroshi-noharas-lunch
git cat-file blob <blob> | sha256sum
```

**What has changed since.** Apart from the entrypoint and the source inventory, one document differs from its row below. The inventory received the entries just named; the entrypoint received them and, on 2026-12-30, an evaluation hold. On 2026-12-30 the [people ledger for V11 to V15](../HNL_PERSON_RELATIONSHIP_LEDGER_V11_V15.md) was corrected in one control value, which still called the three models untested, and received a history row for it (HNL-PH-024). Its state after the correction: 171,039 bytes, Git blob `34a097256ff59e6167d69764b953f46ad6bfa47e`, SHA-256 `fdc2713cc021360de3fffca960ff5c2dacd4407cb201c0822b7b8debae5b57f5`. The rows below stay as they were at the frozen commit. The neutral baseline, the handoff and the closeout, which are later than that commit and therefore have no row, were corrected on the same day; the [closeout](HNL_FIRST_PASS_CLOSEOUT.md#1-identity-and-authority) says why. No row and no digest here came from the older handover instructions.

| Group | Files | Bytes |
|---|---:|---:|
| Foundation documents and routing descriptor | 6 | 133,907 |
| Ledgers | 9 | 1,169,855 |
| Readings | 15 | 1,618,400 |
| Entering states and checkpoints | 33 | 1,405,329 |
| Audits and acceptance record | 3 | 37,910 |
| Portraits, studies and synthesis | 6 | 338,694 |
| Reconstruction: evidence maps, models, registers, validation records | 12 | 809,909 |
| All | 84 | 5,514,004 |

## Documents at the frozen commit

### Foundation documents and routing descriptor

| Path | Version | Bytes | Git blob | SHA-256 |
|---|---|---:|---|---|
| `.repository/series-registry.json` | none | 1,038 | `b5b8f4412f907f2dc82dbe6bd4e4905db0ae8ec8` | `fa16def239b155f68ab4abaa11250264a99df58f95005893ae87b3df4ff7e7b9` |
| `CURRENT_STATE_AND_CORPUS_MAP.md` | 1.28 | 29,247 | `b7ac666e4a0cbea87cc7b6f30f51f09df340a8c3` | `13eb3516e4167cc62a367817670b04d6e16f0e90b6de6cdb2a18d0d06420584c` |
| `HNL_ANALYTICAL_METHOD.md` | 1.4 | 19,526 | `9eda2b272f1826ab81b5796ca507d849269d1017` | `410ea3c6daf147e13992664320a4a70ab27671397455fff63a9e9c5977992002` |
| `HNL_BOOTSTRAP_REVIEW.md` | 1.0 | 4,595 | `118389f390186ae02b1cce7f003974fcab398079` | `40b30bad91fda9213b3b903fffcc944a281a4adafcbd3775b14eeccb546bb01e` |
| `HNL_SOURCE_INVENTORY.md` | 1.21 | 45,964 | `95c861ae3b5089b04489481e93efacdda68f4d73` | `13fc5d328a8ac10faa32708d13df4a9e8560821456686bc3f84e0febf8c0db42` |
| `HNL_SYNTHESIS_ARCHITECTURE.md` | 1.7 | 33,537 | `a726e6efe0465fc36de4d4d3b3866740358aa01f` | `19835104a1e8f61370802ef60a5647f1db1027922b48ba674a2f7888e2b98ea0` |

### Ledgers

| Path | Version | Bytes | Git blob | SHA-256 |
|---|---|---:|---|---|
| `HNL_CLAIM_REVISION_LEDGER.md` | 1.7 | 111,338 | `fce4b40dcdc94398062b841dcb15daeb15d9491c` | `c812db77fd3dfbf735dbd81bfe2b8dbd367fd105b23edf162952887028d7153f` |
| `HNL_CLAIM_REVISION_LEDGER_V06_V10.md` | 1.6 | 144,263 | `4b242c81a0a08d0fe3b389c3e4655c20dd3d38d1` | `78cf08ce3e79b60dd0027c6b5f2474a30765221721eae4fb24c6c15720a3ba77` |
| `HNL_CLAIM_REVISION_LEDGER_V11_V15.md` | 1.0 | 107,584 | `e89f929d226d8c92ea437df0d89ef833611ab239` | `57661fd8c4d04546deeca5b9ee0d7601a5178ea0658a9f56002e243e1852f714` |
| `HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER.md` | 1.7 | 158,964 | `c533521586ce10841c8d0ec65c310d286206efa8` | `40ededccbb7f8aef3b42b40b4b0176eb633391d64614d0f8b268684f67e6e974` |
| `HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V06_V10.md` | 1.7 | 100,822 | `390506c722815c385e9f7784f9a3f50d4e5467c5` | `326eaa43228a569b9df4f0306ea2cfa3204c63bd008c09476efc79fefca40de9` |
| `HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V11_V15.md` | 1.0 | 135,523 | `e781363659f0d844751b82f2abff49c48b35b664` | `30e755982b106f49f514528c529e8955ad04d2c0c519700145e5a38fe0ed7792` |
| `HNL_PERSON_RELATIONSHIP_LEDGER.md` | 1.7 | 116,358 | `9d5800881ad5fc9ab7c9f6f735f7ae659443a148` | `af9d05ce75ed9cc55fe7e2d502adc6681191001fde9fee98bbb4598df6014008` |
| `HNL_PERSON_RELATIONSHIP_LEDGER_V06_V10.md` | 1.6 | 124,700 | `57d08185f0133cb719be6c3215698c748cb353fb` | `df33aa1682505c9f9820245127bf5969d11537ff3870d635c80612bd56b140f9` |
| `HNL_PERSON_RELATIONSHIP_LEDGER_V11_V15.md` | 1.0 | 170,303 | `3fd3543082401b90614154ad9393ebd7f55f58f8` | `62bf611806e070cfc3d89935092f651222f5db94bf40d0b7368dc8ed77af1607` |

### Readings

| Path | Version | Bytes | Git blob | SHA-256 |
|---|---|---:|---|---|
| `readings/HNL_V01_DEEP_READING.md` | 1.0 | 135,907 | `c8093cca3d351c959819794290f278bec9261260` | `7937de22066ed45115429b501c85e0b847635008bc2afe08d4ae0c657ab43681` |
| `readings/HNL_V02_DEEP_READING.md` | 1.0 | 121,701 | `57a2f7061ea391a2e6fb072f1e674fe9b08a3310` | `82e6c47b5a37e1ea189954edab6290cf228a6317c6a585accdb5d9683a1d5e6b` |
| `readings/HNL_V03_DEEP_READING.md` | 1.0 | 113,814 | `9799accd9cb83d036e1aabdd6a14d1eed04748a0` | `dafa2a3035241950234b294d3e02aa1eea9397193585ac4fa50059b72bf604d7` |
| `readings/HNL_V04_DEEP_READING.md` | 1.0 | 100,855 | `9491c1a3176f24ba2e7a22da284a310c676a629b` | `6827c676127179775cd05eb9e36185c7ab34bd02181f0a558d69d2787cbfa732` |
| `readings/HNL_V05_DEEP_READING.md` | 1.0 | 105,777 | `f4bceab129f21cf7e559b08a4cff1bd414d8a2bd` | `353f3520ab4637958f2b2032f093853b55ef84d552cb9fb59c80a76c55baaac2` |
| `readings/HNL_V06_DEEP_READING.md` | 1.0 | 102,046 | `71040fb8ccb8c61ac375af8d4b1016c5b7bf0a54` | `826b51e469f5859e54895f7064e05d93931437f31f02be109f328b58d06a8e44` |
| `readings/HNL_V07_DEEP_READING.md` | 1.0 | 101,532 | `9695760b82c5ceefa1a81b0f7f79a0fd97379db7` | `278b36cf6826ca3ce820665a3df132bab3f8996352538a2b05721bb1a857d3eb` |
| `readings/HNL_V08_DEEP_READING.md` | 1.0 | 101,730 | `8e15501ec7851a5c2ceade4dea1ff154bca91b65` | `3dfc5d869d1b17cf314a744ffc4206ee0de343510dc961f2371f93618527bcfc` |
| `readings/HNL_V09_DEEP_READING.md` | 1.0 | 104,690 | `1a468676af7d8d770119b54b43117f8172cb0b62` | `05c271df24d8eea73b9aa9765ca985ec16feead749c0410f2f40d51ad9f940cf` |
| `readings/HNL_V10_DEEP_READING.md` | 1.0 | 104,540 | `ee3019fc244c884ee3bf249d5b13d0d126e02f92` | `33ce943f80614a56266afe18cfead436066bfdda8f1f5403f76f73de1b791565` |
| `readings/HNL_V11_DEEP_READING.md` | 1.0 | 103,816 | `e3befb314cda68f442a32c83639dcdc442313d72` | `81b5a30999027e91940ef8ee73d574eefff41d31cf0fde4e5a47f473016145a2` |
| `readings/HNL_V12_DEEP_READING.md` | 1.0 | 107,792 | `eed315cf1d82f7555d5bd22331424d51d871d4e5` | `3960681dab4710ba8e891d8fe2d0a97d3e9fe897a2b837511afd59c71b7cb8c0` |
| `readings/HNL_V13_DEEP_READING.md` | 1.0 | 102,989 | `4019759c3ec16bb9788a671ab71b0ba8d6fb9bee` | `ed1657f136b99b71424df3a0e340c532a9d6d29900d243b39be18dffe681de1e` |
| `readings/HNL_V14_DEEP_READING.md` | 1.0 | 104,868 | `89bf0dc0ed26dc8c0218b3877232dcb6a50120e6` | `7e9faa0b00ad6c74a4e391f7048ed1a26eadd9b6ad795decc523976d2a9b959f` |
| `readings/HNL_V15_DEEP_READING.md` | 1.0 | 106,343 | `adbb49db0f6c1b68cf35ae482661a37b95037841` | `87ea0a8955bfed2c7bca85dbf5e7111ae36d920ab6384770779dfff8b2f21c7e` |

### Entering states and checkpoints

| Path | Version | Bytes | Git blob | SHA-256 |
|---|---|---:|---|---|
| `checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md` | 1.0 | 111,199 | `bd01b9f97cb9abda4cec91ca2088ed3f2bd8cfe9` | `5bbaac2bb4a2271e33eced450a18743249e221b37f2beab8e2d9f289db1c97ca` |
| `checkpoints/HNL_SEMANTIC_CHECKPOINT_V10.md` | 1.0 | 107,547 | `d5496a905bc2e9a5d8450fc4164be956146fe0db` | `4794d50200afc7fba59940e8e63eb2dc1e01a953438a77094f9b084034ca651f` |
| `checkpoints/HNL_SEMANTIC_CHECKPOINT_V15.md` | 1.0 | 109,207 | `faf7be860655ff79dea7f1409257e3c2b7a8faa0` | `2357e8b6042056e36345cdad3e529a9f0515902b8819b68c84f0f3e152784777` |
| `checkpoints/HNL_V01_CHECKPOINT.md` | 1.0 | 35,407 | `fb3fa0f24814800795384619caa04363384855ac` | `8596de871cca80bb4bd51b95df3cf8191fb2d88147a18b776f9f47de0f34624e` |
| `checkpoints/HNL_V01_ENTERING_STATE.md` | 1.0 | 3,552 | `0e46a4336cd5526ee4c28606ceec77f4f6043ca2` | `255cdb273286894601996cc0f6f04f115a8ceb35c17e016c972a565832e0c3ac` |
| `checkpoints/HNL_V02_CHECKPOINT.md` | 1.0 | 43,001 | `728a183d49edb21815dd300b446442157aab0f0e` | `67b2033f2ab47273c2e591d783b1c0130f95fe5834af4db425673c2278a8a06e` |
| `checkpoints/HNL_V02_ENTERING_STATE.md` | 1.0 | 11,884 | `9dbcacb840703cd25e4cdd4f142c238767a5c996` | `822a51944b2840589bccfa2a159e9db0d0310ed52589413c1e4b64d5ef973caa` |
| `checkpoints/HNL_V03_CHECKPOINT.md` | 1.0 | 41,066 | `fa8e84e01d1948882a54a797699781b31fd4c624` | `3c3c669e9344f64dfe675da21844addb14f518aaeb9585f85ebbf19d3d8f9e6e` |
| `checkpoints/HNL_V03_ENTERING_STATE.md` | 1.0 | 26,978 | `65962628a1be6250523e353217fc09305bd2c287` | `3062c38f10d011b262e77109a0ee080c5204b977cf7050a69f25e229899a2e57` |
| `checkpoints/HNL_V04_CHECKPOINT.md` | 1.0 | 42,861 | `8baaf90503872ab20d884d47df45bcb89877bb71` | `137f12c4e52f76b28f6fc4d0ec3bfbd072e3ee9662ac4019312a0ec2a7804302` |
| `checkpoints/HNL_V04_ENTERING_STATE.md` | 1.0 | 20,979 | `045b746d9466c9f5f56274536800afacfc345c86` | `afd7bedbc6e9604e4c34a01956eb8194398049f3ad136c1ed6560839c996d5a4` |
| `checkpoints/HNL_V05_CHECKPOINT.md` | 1.0 | 41,977 | `65847bb344c65584b3388b4e52ef8e6859153ac0` | `7f4b99e3318b49da8bc54c33f416f6bebfca87d8a804b0fd744242b75018f693` |
| `checkpoints/HNL_V05_ENTERING_STATE.md` | 1.0 | 21,581 | `7bfdad79d6e7e2a8ce0c26da884749cb4efbc546` | `ff4b4a3f4e0661a3d2c5d618c41c61357c1e92d86f7b10e5ccd252e87695493d` |
| `checkpoints/HNL_V06_CHECKPOINT.md` | 1.0 | 41,141 | `1525bcdabd6c2604bd9e9db7e6c2fc42de6d5c87` | `67af1c481a2013aa3d3d2539fdcc2abe76afa46a5f5134aec87123b06a4f0efa` |
| `checkpoints/HNL_V06_ENTERING_STATE.md` | 1.0 | 22,821 | `9ffa75ea972f94b57aa0047b8fd7f6af3ffe6a23` | `e78744a453d6fd2fcc2da856b300ea9ee0fc443b2860957490ebfbc8a39af981` |
| `checkpoints/HNL_V07_CHECKPOINT.md` | 1.0 | 39,877 | `622492e52fd6222e58bd7b41461a5f79a58f8298` | `8a251fe432a25d150831f887e247ba0bf082e01b3a714689b70f46b038d9b9e7` |
| `checkpoints/HNL_V07_ENTERING_STATE.md` | 1.0 | 17,901 | `1d7bc2d82f7ef9e23585001d46ac41fa8875331c` | `cf703bf29b2233e13d13d35ba31fe50622a9ff9acc93d3179b2b9584a12ce2bd` |
| `checkpoints/HNL_V08_CHECKPOINT.md` | 1.0 | 39,492 | `ed81bfbab7199498b26230340c3407f3233a5deb` | `87bb7e7cea64f7a78f63a75b913b1971164f3fd8c75517f127f1c39f725d30d7` |
| `checkpoints/HNL_V08_ENTERING_STATE.md` | 1.0 | 20,959 | `1559e74dc6ac5efd477468b80a57d5732647ea35` | `5e0e1a151e2261d8d497c8f489193d8b71cf8466885793f8d1bd1acab1d91cc5` |
| `checkpoints/HNL_V09_CHECKPOINT.md` | 1.0 | 42,045 | `d0b276c37e23297e2c8eb174594512b66f3c123b` | `7c4cf085872f1c99bc40f38a3807bb8346b0c53cd466930ed0c5b38009acbcbc` |
| `checkpoints/HNL_V09_ENTERING_STATE.md` | 1.0 | 23,982 | `74fc0dca8ec505297368aa634faec57fafeae5dc` | `658e2b3086f434c940ac3602ad94187da8506a475cc812e7258d1c0eba507251` |
| `checkpoints/HNL_V10_CHECKPOINT.md` | 1.0 | 51,553 | `d76e22e302b5c66310d5b75a8cce0ea2c606243e` | `df1aa6a59980957f8a58d40c44338c67fdffe18843c8eebead4d3d1b9f6b6c94` |
| `checkpoints/HNL_V10_ENTERING_STATE.md` | 1.0 | 27,148 | `8d9cd74c218f8597ebbb1b54873d7993bb412bf6` | `c814f07ef498ea6e5634a7ca2647928e60613c5464b8f4a1982d6ec094c31433` |
| `checkpoints/HNL_V11_CHECKPOINT.md` | 1.0 | 49,617 | `1f1cca88efab33a4e80cf31e7fda53cfabc59194` | `d046dfe1a25a82815f43058ff4a99cd98ca04490b6fc01cc1fa358ba423d6cd8` |
| `checkpoints/HNL_V11_ENTERING_STATE.md` | 1.0 | 23,037 | `8c433c253887e4a2998c789fba365bef39991944` | `b518c1c3c34a4d9fb8e0140cfb9389c39bc66c17d98fc386495548df314e4ba3` |
| `checkpoints/HNL_V12_CHECKPOINT.md` | 1.0 | 49,853 | `f16ac43f8535ddbad62ef4fc411801c1426e609f` | `dde8c1d231ba98bbeed8809fa519ea041315a28703c3db007267d9f1732ab0a2` |
| `checkpoints/HNL_V12_ENTERING_STATE.md` | 1.0 | 16,412 | `d234ad83ae2068731b88aaa9e6754a31d20a8830` | `73abdb9e63c11b6e08b24e13931c7132cc94d7988339ebad36107b1f94416b5d` |
| `checkpoints/HNL_V13_CHECKPOINT.md` | 1.0 | 48,914 | `7702d38193ab1374f081b1ff1fe69544d7940969` | `ca827d47472c462a79b6aae82eb608520f3d000a5338a444421914632768ea8f` |
| `checkpoints/HNL_V13_ENTERING_STATE.md` | 1.0 | 16,670 | `8e1b6792b08fd9f1e49651f427f557f52113082c` | `0875c725228b39801577510937a4e0599ec54ec98775f73b079d3f1775489dbf` |
| `checkpoints/HNL_V14_CHECKPOINT.md` | 1.0 | 57,761 | `db4bba8d4bd9a387c8cd6fa8f81a0170283febf1` | `e3b0c80043aaa963a9726762ac76ed4434cb1057281a652d70bfa03889df6b46` |
| `checkpoints/HNL_V14_ENTERING_STATE.md` | 1.0 | 18,337 | `46dca680a9bab31e9db6eceba38399b956a17ddf` | `bb0a42be81c383af96678383582e8d0ff092fb7c8d4aaf7b06cc8c510583085c` |
| `checkpoints/HNL_V15_CHECKPOINT.md` | 1.0 | 89,369 | `f52d732f8962970ed309e206730eb6eaf16d9dfc` | `3606e7bc1c06442153f9a0cad90f793c88579b0c85dda190c745167a08a9c02f` |
| `checkpoints/HNL_V15_ENTERING_STATE.md` | 1.0 | 91,201 | `13530394d811a9b103a03c8694b5002245e261d4` | `4f6263bd4a3e82afc76aa2f1f8ebf261af557460c5e37ca73bc097b872eb4212` |

### Audits and acceptance record

| Path | Version | Bytes | Git blob | SHA-256 |
|---|---|---:|---|---|
| `audits/HNL_ACCEPTANCE_RECORD.md` | 1.0 | 13,715 | `53d8ed51877208ba2ea16e446ab6f9c1b7fcfd1c` | `58ab7bdbd5e7ac6ebb0665cdc645fbf9c00aeb200388fa9249ab6bf7ed071999` |
| `audits/HNL_FOUNDATION_REVIEW.md` | 1.0 | 4,951 | `002c0ef5fc9cc410b9df904cc59c4f2e2b1d2022` | `f9625ed825f20212ef6ba00ad8d70a796cea08db5be030e9ee983da794c06d7b` |
| `audits/HNL_V01_ARCHITECTURE_REVIEW.md` | 1.0 | 19,244 | `221f74718207642a110a5a662b305f16446fee6c` | `3d5b7151d8c485433b290acac28c2faedef3b3bf267ec4307aa44cc75adf467d` |

### Portraits, studies and synthesis

| Path | Version | Bytes | Git blob | SHA-256 |
|---|---|---:|---|---|
| `studies/HNL_HIROSHI_KAWAGUCHI_RELATIONSHIP_STUDY.md` | 1.1 | 48,256 | `bcec5a1c58a5163579213bd6b530bf16691a0684` | `afee7b4ac316b15f5505e5d5df9ee093ba17f32eac84838b405f977fd0b6043b` |
| `studies/HNL_HIROSHI_NOHARA_MONOGRAPH.md` | 1.1 | 74,530 | `6fc3ce7dfa3ddd350c5d7c38ac861ca777eacb26` | `bf566c234f6392bae42024f90aea2335caccb8a8d293f25523e6774b96383bbf` |
| `studies/HNL_INTEGRATED_SERIES_SYNTHESIS.md` | 1.0 | 62,768 | `9cec92bb6c354bef3c2796a7165433ae766c7eb7` | `eaa592886fb614156d43d9da43fd7a2e40b20f262c96dae938d4575c764eda97` |
| `studies/HNL_JAPANESE_EXPRESSION_AND_PAGE_FORM_ANALYSIS.md` | 1.1 | 47,083 | `ac0ff767de583f5a5d5d2a3e74cd7467affc0b5a` | `b6d7e75c4f76e3d85061f5dd2516a7f78d7a0076f955c38af77c6326676871ac` |
| `studies/HNL_KAWAGUCHI_MONOGRAPH.md` | 1.1 | 52,093 | `0dbcfc5d64d35780d3efb5009ca9b50a6420256b` | `dbef190259b5a9cbda15d60df80c54b0cf742599168862e788bdea03482432d5` |
| `studies/HNL_SHISUGI_HARUKA_MONOGRAPH.md` | 1.1 | 53,964 | `78e6b413a27b5dd66c1ffdad3e77235d0123a74e` | `b14336f4d40dc1d57a3ab4cffefdd5a429167caf5ebbc38b2b2a975f6506bdaa` |

### Reconstruction: evidence maps, models, registers, validation records

| Path | Version | Bytes | Git blob | SHA-256 |
|---|---|---:|---|---|
| `reconstruction/HNL_HARUKA_EVIDENCE_MAP.md` | none | 67,798 | `5c4effa4f6d8d1b05baa218f2ff03a076ece119b` | `a88aa85d785f470956047b329038613bdda5814f1ec0190bda57108511a2c2fb` |
| `reconstruction/HNL_HARUKA_MODEL.md` | 1.0 | 82,219 | `6671c9cf50be6be93e042a2e201dc9583057708e` | `24a731c6403306f5e0b176454f64902b880cccfb66979280d28f3e6d811e4744` |
| `reconstruction/HNL_HARUKA_PREDICTION_REGISTER.md` | 1.0 | 21,862 | `d2d99807c624541b7e42ffd9b6b12e0e27560abe` | `90f30e89249274f23584349df4f914d6eb054cd0548432b750a68068aac5c518` |
| `reconstruction/HNL_HARUKA_VALIDATION.md` | 1.0 | 40,842 | `39f7be4c072c80cb2f854fdd0f01d200dd3eb573` | `82daf883574ca8068f41b5a77e1eb43dd742952752425d74cb10fa789a17de3e` |
| `reconstruction/HNL_HIROSHI_EVIDENCE_MAP.md` | none | 171,685 | `e4097c43911760b24cbf2982fe44afdb46d4aeef` | `5f91cdbb02def83975e4b67bdec4a6a4e1ff68ca9c5c2a38d89648157d43cbb5` |
| `reconstruction/HNL_HIROSHI_MODEL.md` | 1.2 | 109,541 | `5d1a1658dabdb3840c05049c7ee8532fec169cc3` | `e15a4af1019e5de53fe5c6e9ad3e2031e7ef28d5f8eb57f10fe99337f9930c0a` |
| `reconstruction/HNL_HIROSHI_PREDICTION_REGISTER.md` | 1.2 | 25,521 | `ae368838f252ccd9c1795bd316ce3ecafb284f44` | `734d0db11c2a2b629a08925f532e92f00728c7a0b7e80bb7f5f1b02b85d7d054` |
| `reconstruction/HNL_HIROSHI_VALIDATION.md` | 1.2 | 46,209 | `cccbc17e1bae672f9fc2a7b09df42938bd1d0df5` | `7dbc117d670531852122d9813574eefc797f05b9b0b1fca163b213580369235a` |
| `reconstruction/HNL_KAWAGUCHI_EVIDENCE_MAP.md` | none | 86,512 | `da8ca250a5a0d1e71f3f10bd7cdc7fe7ba8bd042` | `9fd5ea82872e90480151854fdda354adf7a31a6fbf3bc6f4f01d10b0c4ea689c` |
| `reconstruction/HNL_KAWAGUCHI_MODEL.md` | 1.0 | 91,715 | `ba26dfb558baead0a7bbe16f7159af842d4c6d73` | `3a1da4079a9f9980ad1a6a9c44874c822fed19b39cdf146cda237642485e6654` |
| `reconstruction/HNL_KAWAGUCHI_PREDICTION_REGISTER.md` | 1.0 | 22,837 | `40745d35a20b3e5b59bae2b5bb092e71d93cdf74` | `649b6d9eb584df390b9d8df850072deb06847ec190516b0087bf529afab3e7b5` |
| `reconstruction/HNL_KAWAGUCHI_VALIDATION.md` | 1.0 | 43,168 | `a39fb0e5dbd5467231ccc2fb3438cfbcf81ff13d` | `3f01b3a050443e5cb995c31b59c1a09f6f2bf1e0819f3f5a3d5f4f63bfa4a55b` |
