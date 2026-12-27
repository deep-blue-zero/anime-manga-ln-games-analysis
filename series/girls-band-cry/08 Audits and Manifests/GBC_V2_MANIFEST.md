---
series: GBC
artifact_type: manifest
scope: "Git inventory of the integrated V2 Japanese television analysis through E13"
analysis_generation: V2
status: canonical
source_boundary: "GBC-V2-SOURCE-LOCK-1.0, TV E01–E13 in Japanese, retrospective after CP4, including the adjudicated audiovisual findings and secondary Japanese SRTs under §9"
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
created: 2026-12-13
updated: 2026-12-14
---

# Girls Band Cry V2 — Release manifest

Start at the [corpus map](../CURRENT_STATE_AND_CORPUS_MAP.md). The [integrated essay](../05%20Full-Series%20Synthesis/GBC_FULL_SERIES_SYNTHESIS_V2.md) is the series argument. The [final audit](../08%20Audits%20and%20Manifests/GBC_V2_FINAL_AUDIT.md) records its independent predecessor, the admission of the second interpretation, the disagreements and the decision to accept this generation. For the permitted uses of a portrait see the [validation record](../08%20Audits%20and%20Manifests/GBC_CHARACTER_MODEL_VALIDATION_AUDIT.md). The release covers the Japanese television anime through the last image of E13 under [GBC-V2-SOURCE-LOCK-1.0](../01%20Source%20Lock%20and%20Inventory/GBC_SOURCE_LOCK.md).

## What is counted

The tree under `series/girls-band-cry/` contains **110 files** at this release. Of these, 64 have current V2 roles including this manifest. There are 61 canonical files and three working ledgers with active provisional authority. Eighteen other prior files comprise the V2 observation questionnaire retained for history, the sixteen V1 files and a repository receipt for the completed sequential run. The remaining **28 files** are noncurrent provenance copies of the `INDEPENDENT_GEMINI_AV_V1` comparison set (frozen 2026-11-22) placed under `Gemini Independent AV/` subdirectories in `02`, `03`, `04`, `05` and `08`; every Markdown file carries `status: draft_noncurrent`, `do_not_use_as_current_authority: true` and `do_not_use_as_literary_evidence: true` and must not be cited as primary or literary evidence. The receipt records earlier states of the map. Read the live entrypoint for present authority. The V1 E13 file preserves a gap and an ending supplement.

The method, architecture, Source Lock 1.0, V1 baseline, thirteen episode readings, four frozen checkpoints, sixteen V1 files and the run receipt match main at `bd5ee14566f7f892cff0cdc70711d910cc7ddb8a`. The [source inventory](../01%20Source%20Lock%20and%20Inventory/GBC_SOURCE_INVENTORY.md#13-supplemental-japanese-subtitles) now records the owner’s retroactive admission of two Japanese subtitle sets under §9. For corrections to the sequential record use the [adjudications](../08%20Audits%20and%20Manifests/GBC_INDEPENDENT_AV_RECONCILIATION.md) and the updated sections of the seven ledgers. This manifest counts Git contents only. The [source fingerprints](../06%20Evidence%20and%20Indexes/GBC_PRIMARY_SOURCE_LOCATOR_INDEX.md#source-fingerprints) identify the separate evidence. Source media, subtitle files, derived clips, raw working drafts and the outside analyst’s thirteen multi-agent checkpoints remain outside Git.

## How to verify this edition

The tables cover **109 files and 6,150,178 bytes**. The only exclusion is `08 Audits and Manifests/GBC_V2_MANIFEST.md`, whose own identity is fixed by the enclosing Git commit. The aggregate SHA-256 is `0653e5c2c337dc5793edd66ee3c64643e4a6bdd15e226f98974b1912db478e4b`. For each file in Git tree traversal order, concatenate its lowercase SHA-256, two ASCII spaces, its full path relative to the series root and one LF. Hash the UTF-8 result. Use raw Git blobs to avoid checkout conversions. The links below resolve within the same tree.

From a checkout of the release, this Python check also prints the per-file values for locating a difference. For a later checkout replace `HEAD` with the release revision.

```python
import hashlib
import subprocess

revision = "HEAD"
root = "series/girls-band-cry/"
exclude = "08 Audits and Manifests/GBC_V2_MANIFEST.md"
expected = "0653e5c2c337dc5793edd66ee3c64643e4a6bdd15e226f98974b1912db478e4b"
listing = subprocess.check_output(["git", "ls-tree", "-rz", revision, "--", root])
summary = hashlib.sha256()
count = size = 0
for row in listing.rstrip(b"\0").split(b"\0"):
    meta, name = row.split(b"\t", 1)
    path = name.decode("utf-8").removeprefix(root)
    if path == exclude:
        continue
    blob = subprocess.check_output(["git", "cat-file", "blob", meta.split()[2].decode()])
    digest = hashlib.sha256(blob).hexdigest()
    summary.update(f"{digest}  {path}\n".encode("utf-8"))
    count += 1
    size += len(blob)
    print(digest, len(blob), path)
assert (count, size, summary.hexdigest()) == (109, 6150178, expected)
```

## Release inventory

### .repository

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`completed-run-publication.json`](../.repository/completed-run-publication.json) | Run receipt | 345803 | `2df434c43a80037f347a8276bee3a37ed5ef6697dfdaf055de4bdf1afbe8eb48` |

### 00 Frameworks and Methods

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`GBC_ANALYTICAL_METHOD_V2.md`](../00%20Frameworks%20and%20Methods/GBC_ANALYTICAL_METHOD_V2.md) | analytical method | 29935 | `cf3e2b13d964cb8d68a38a11d4c5f40da002d40a59711ffef323fe93a7f9d00e` |
| [`GBC_SYNTHESIS_ARCHITECTURE_V2.md`](../00%20Frameworks%20and%20Methods/GBC_SYNTHESIS_ARCHITECTURE_V2.md) | synthesis architecture | 29858 | `7b7a2725d1a5becb7f342ee0d4cfe670424935226060895b039a92f5b5779b4d` |

### 01 Source Lock and Inventory

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`GBC_SOURCE_INVENTORY.md`](../01%20Source%20Lock%20and%20Inventory/GBC_SOURCE_INVENTORY.md) | source inventory | 16429 | `d2675076e26c8e6a3e7c01ee5f497f0be53bf28112efd3b3f20a649dcab9f790` |
| [`GBC_SOURCE_LOCK.md`](../01%20Source%20Lock%20and%20Inventory/GBC_SOURCE_LOCK.md) | source lock | 10576 | `6768797ab18f611867f1980df7d1af167c9cf1c1417b7213fe3040f1b26d42f5` |
| [`GBC_V1_BASELINE_AND_REVISION_TARGETS.md`](../01%20Source%20Lock%20and%20Inventory/GBC_V1_BASELINE_AND_REVISION_TARGETS.md) | V1 targets | 24935 | `0fcdd5a288126dabf97d6527ee22728ca7ff4cacd49117539f2651694f5ca269` |

### 02 Sequential Readings

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`GBC_E01-E04_CHECKPOINT.md`](../02%20Sequential%20Readings/GBC_E01-E04_CHECKPOINT.md) | Frozen checkpoint | 80215 | `464a9c128415dd0682bad137405a3ebe98e088e9bd18fc4c8de4899601ac5a82` |
| [`GBC_E01_DEEP_READING.md`](../02%20Sequential%20Readings/GBC_E01_DEEP_READING.md) | Episode reading | 72352 | `2aa7370d2c06b5519b5489ae7af3623d90380a4c4e7cb9c5978559c088941e65` |
| [`GBC_E02_DEEP_READING.md`](../02%20Sequential%20Readings/GBC_E02_DEEP_READING.md) | Episode reading | 74577 | `a284282de3eed5e859a479c7ef5b187f70565d7113a9e0d71e56a46d5460ead7` |
| [`GBC_E03_DEEP_READING.md`](../02%20Sequential%20Readings/GBC_E03_DEEP_READING.md) | Episode reading | 98767 | `626a3e02dcb39e9dbb4e4767f814d9d10146cbd908dbb6ee4c28d2a9b2b5191c` |
| [`GBC_E04_DEEP_READING.md`](../02%20Sequential%20Readings/GBC_E04_DEEP_READING.md) | Episode reading | 109106 | `92adc4b60f2885767945282f8e4df7fea65ba87eb7a7c7d92e3c266ce53fc9b8` |
| [`GBC_E05-E08_CHECKPOINT.md`](../02%20Sequential%20Readings/GBC_E05-E08_CHECKPOINT.md) | Frozen checkpoint | 128425 | `3f99b2a4cc707b4fb961f673e802bfebce1b44a4c5503416bbc89a32074b02c3` |
| [`GBC_E05_DEEP_READING.md`](../02%20Sequential%20Readings/GBC_E05_DEEP_READING.md) | Episode reading | 132727 | `429c95e61b50471842829f3c6ca70445b7fe56950049ed30f36202215b811461` |
| [`GBC_E06_DEEP_READING.md`](../02%20Sequential%20Readings/GBC_E06_DEEP_READING.md) | Episode reading | 126344 | `97ed8fd61ece02101e0e9b56fd64a17a062dd7693a63fa05513ba104a7d57482` |
| [`GBC_E07_DEEP_READING.md`](../02%20Sequential%20Readings/GBC_E07_DEEP_READING.md) | Episode reading | 109121 | `04174da449acd717eb9af6e7a0bf7deaaa6ea0fd1f037eef891ebf5aba4dcb33` |
| [`GBC_E08_DEEP_READING.md`](../02%20Sequential%20Readings/GBC_E08_DEEP_READING.md) | Episode reading | 105721 | `e8acd68cf5c5ec75bd6835a5b54f8cc7ab4f2688e959bec85162022735f0bf75` |
| [`GBC_E09-E11_CHECKPOINT.md`](../02%20Sequential%20Readings/GBC_E09-E11_CHECKPOINT.md) | Frozen checkpoint | 122331 | `aea1e60681a8028cf2ccc132858ea1973c2c6a7b53ca42ff226cf50087002d2f` |
| [`GBC_E09_DEEP_READING.md`](../02%20Sequential%20Readings/GBC_E09_DEEP_READING.md) | Episode reading | 90248 | `e150c1ab2e8af2e6ea7511e5018090786a3cd56eca83ea47f3d4f9f1cdd5d844` |
| [`GBC_E10_DEEP_READING.md`](../02%20Sequential%20Readings/GBC_E10_DEEP_READING.md) | Episode reading | 86939 | `9e2178a0993ec4b68e0575facfe22c89bb165f1be1e5a894afbb99e401fd8c0e` |
| [`GBC_E11_DEEP_READING.md`](../02%20Sequential%20Readings/GBC_E11_DEEP_READING.md) | Episode reading | 100969 | `aa77d88e2bb3f9dd0353394261c2816386f497e8a0f56d89ec2f64cc5f590ea4` |
| [`GBC_E12-E13_CHECKPOINT.md`](../02%20Sequential%20Readings/GBC_E12-E13_CHECKPOINT.md) | Frozen checkpoint | 15633 | `5230107c9f421f5ee5f2d87e4ed547cb620f3e53a5f6e5e2466e6c477bc4bb81` |
| [`GBC_E12_DEEP_READING.md`](../02%20Sequential%20Readings/GBC_E12_DEEP_READING.md) | Episode reading | 26932 | `7e06c0bd57c76c6565a7c5b288a48971671243ec17a2e20f6efffa98b54c315f` |
| [`GBC_E13_DEEP_READING.md`](../02%20Sequential%20Readings/GBC_E13_DEEP_READING.md) | Episode reading | 28275 | `a7164b9a736d2d69d3b1e58b302f96d46329d98664dedc2c53da60d4fe2d5057` |

#### 02 Sequential Readings/Gemini Independent AV

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`E01_AV_READING.md`](../02%20Sequential%20Readings/Gemini%20Independent%20AV/E01_AV_READING.md) | Gemini draft_noncurrent reading | 90600 | `c49a31fca07b8426471adcf87e12d5b7f9d4014107af5b7da4a5e1ea47a8e0ec` |
| [`E02_AV_READING.md`](../02%20Sequential%20Readings/Gemini%20Independent%20AV/E02_AV_READING.md) | Gemini draft_noncurrent reading | 96428 | `e5799ad250eb47657c2864a8661cb3a602c42e44742355a895941a41c873e0da` |
| [`E03_AV_READING.md`](../02%20Sequential%20Readings/Gemini%20Independent%20AV/E03_AV_READING.md) | Gemini draft_noncurrent reading | 111022 | `3c36c2de8076b9cc78b35536f23e6d4c9a83483b32219916405355f5af62aaa5` |
| [`E04_AV_READING.md`](../02%20Sequential%20Readings/Gemini%20Independent%20AV/E04_AV_READING.md) | Gemini draft_noncurrent reading | 99591 | `069af4d63f2c6ed37d250c30db9e3c80655154cc225e8b4b946c7df50c162fb8` |
| [`E05_AV_READING.md`](../02%20Sequential%20Readings/Gemini%20Independent%20AV/E05_AV_READING.md) | Gemini draft_noncurrent reading | 87198 | `d156a7c900e250e643d43783c76063af90b44f1853c5a06604f4d022d478312c` |
| [`E06_AV_READING.md`](../02%20Sequential%20Readings/Gemini%20Independent%20AV/E06_AV_READING.md) | Gemini draft_noncurrent reading | 94452 | `1c69cc773bb83f7d8a41d41ca28773533b041de432f96ff6e01951bc63945ce5` |
| [`E07_AV_READING.md`](../02%20Sequential%20Readings/Gemini%20Independent%20AV/E07_AV_READING.md) | Gemini draft_noncurrent reading | 77187 | `5f9a9504928f62fff2bc7593452736e02542b0cb94c26e1c7598585af4220924` |
| [`E08_AV_READING.md`](../02%20Sequential%20Readings/Gemini%20Independent%20AV/E08_AV_READING.md) | Gemini draft_noncurrent reading | 102343 | `6cda771a065d7109cf45bdaf347e1f6612b3f57a9cd942beeb70a5b26e7d98a5` |
| [`E09_AV_READING.md`](../02%20Sequential%20Readings/Gemini%20Independent%20AV/E09_AV_READING.md) | Gemini draft_noncurrent reading | 92223 | `4481b3d7727b70ef4db5664c7d1eb10f3d7d29c9d6496cbdbbed46524d2cf1f7` |
| [`E10_AV_READING.md`](../02%20Sequential%20Readings/Gemini%20Independent%20AV/E10_AV_READING.md) | Gemini draft_noncurrent reading | 82542 | `ec6fa6ea9334e4233eb1c928ed519a05c2525c0ffe00508339d4d011977f8d20` |
| [`E11_AV_READING.md`](../02%20Sequential%20Readings/Gemini%20Independent%20AV/E11_AV_READING.md) | Gemini draft_noncurrent reading | 109462 | `0bf24f47ac9011c4c1a8ad19bfce59808f0a1ade1a07fae71e8c27a93c9f44fc` |
| [`E12_AV_READING.md`](../02%20Sequential%20Readings/Gemini%20Independent%20AV/E12_AV_READING.md) | Gemini draft_noncurrent reading | 95106 | `82d47376c41935c00cf115190f5f6c772e106c679471276cd3dac1fe30069f10` |
| [`E13_AV_READING.md`](../02%20Sequential%20Readings/Gemini%20Independent%20AV/E13_AV_READING.md) | Gemini draft_noncurrent reading | 96130 | `5e0d181c668e39f523d15afb633a650686089f601fc9fcbc144a78d2e4faa8e5` |

### 03 Longitudinal Ledgers

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`GBC_BEHAVIORAL_RECONSTRUCTION_LEDGER.md`](../03%20Longitudinal%20Ledgers/GBC_BEHAVIORAL_RECONSTRUCTION_LEDGER.md) | Working ledger | 38581 | `15c9096290400d8a9d7bb938420a6d609ad9c5168bca6f5c840c83605167d7bd` |
| [`GBC_CHARACTER_STATE_AND_VOICE_LEDGER.md`](../03%20Longitudinal%20Ledgers/GBC_CHARACTER_STATE_AND_VOICE_LEDGER.md) | Working ledger | 30001 | `881ddf6a72d2999e8a7db6e8245441e1d3c027a2c34c6b9cd7e9c46c0da1b352` |
| [`GBC_INDUSTRY_LABOR_AND_AUTONOMY_LEDGER.md`](../03%20Longitudinal%20Ledgers/GBC_INDUSTRY_LABOR_AND_AUTONOMY_LEDGER.md) | Ledger | 13367 | `ff17f76d0e3a8f6dc40c39b26c9e185fb73e377da8ed62e237abe98f50fa4c03` |
| [`GBC_MUSIC_PERFORMANCE_AND_AUTHORSHIP_LEDGER.md`](../03%20Longitudinal%20Ledgers/GBC_MUSIC_PERFORMANCE_AND_AUTHORSHIP_LEDGER.md) | Ledger | 14411 | `eb8856417b1bf86d207a9c0971241d5f0b3311d17e2b79dc9000409fda46ae67` |
| [`GBC_RELATIONSHIP_LEDGER.md`](../03%20Longitudinal%20Ledgers/GBC_RELATIONSHIP_LEDGER.md) | Working ledger | 26488 | `d6b9085e4818d45666942aa698aa778380516a969529d6bbde79ad1e19806c7a` |
| [`GBC_V1_TO_V2_CLAIM_REVISION_LEDGER.md`](../03%20Longitudinal%20Ledgers/GBC_V1_TO_V2_CLAIM_REVISION_LEDGER.md) | Ledger | 66588 | `de02a317531ccefbd92301ba125f223b267c281bf8a81eeb2c8bc9be6e5eb412` |
| [`GBC_VISUAL_FORM_AND_DIRECTION_LEDGER.md`](../03%20Longitudinal%20Ledgers/GBC_VISUAL_FORM_AND_DIRECTION_LEDGER.md) | Ledger | 15133 | `4d16d65222a8ff86b5b15ef935cc36cebc39488c05022c6b2667b9e48ccc9a4d` |

#### 03 Longitudinal Ledgers/Gemini Independent AV

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`CHARACTER_STATE_HISTORY.md`](../03%20Longitudinal%20Ledgers/Gemini%20Independent%20AV/CHARACTER_STATE_HISTORY.md) | Gemini draft_noncurrent ledger | 59591 | `88a264932174b765903347607a77ec32e2226ec50eadf17a8d7d47188a0b1c79` |
| [`DIRECTED_RELATIONSHIP_LEDGER.md`](../03%20Longitudinal%20Ledgers/Gemini%20Independent%20AV/DIRECTED_RELATIONSHIP_LEDGER.md) | Gemini draft_noncurrent ledger | 27378 | `2ea53338fcd020dc18c5026c74fd81a308e636804fdc9bebc158358f04612e02` |
| [`EPISODE_COVERAGE_AND_PROVENANCE_LEDGER.md`](../03%20Longitudinal%20Ledgers/Gemini%20Independent%20AV/EPISODE_COVERAGE_AND_PROVENANCE_LEDGER.md) | Gemini draft_noncurrent ledger | 11668 | `9e0c824dfe44758a401505aaa718401855e2ab1972a2212c390d0116e403cd91` |
| [`INTER_AGENT_DISAGREEMENTS_AND_ADJUDICATIONS.md`](../03%20Longitudinal%20Ledgers/Gemini%20Independent%20AV/INTER_AGENT_DISAGREEMENTS_AND_ADJUDICATIONS.md) | Gemini draft_noncurrent ledger | 56426 | `5c27d723de249d1cb85cc8b2a8a687add465acc95bd8c9b1d4255131bada89e2` |
| [`MUSIC_AND_VOCAL_PERFORMANCE_LEDGER.md`](../03%20Longitudinal%20Ledgers/Gemini%20Independent%20AV/MUSIC_AND_VOCAL_PERFORMANCE_LEDGER.md) | Gemini draft_noncurrent ledger | 42188 | `b142146921d390ace7a737f3b3152606671097b49a02dc81beb77aab1f7cf2a4` |
| [`NARRATIVE_CLAIMS_AND_REVISIONS_LEDGER.md`](../03%20Longitudinal%20Ledgers/Gemini%20Independent%20AV/NARRATIVE_CLAIMS_AND_REVISIONS_LEDGER.md) | Gemini draft_noncurrent ledger | 121481 | `9e3b4c58dd0ac5ec79c31433e7b12cff9932b34bd7227378a05666e463a502ca` |
| [`UNRESOLVED_EVIDENCE_OBLIGATIONS.md`](../03%20Longitudinal%20Ledgers/Gemini%20Independent%20AV/UNRESOLVED_EVIDENCE_OBLIGATIONS.md) | Gemini draft_noncurrent ledger | 22597 | `da0da8edfc845368cdb32d84e6679332926066c6e94a2a7fb17fbe70c332afa8` |
| [`VISUAL_AND_PERFORMANCE_MOTIFS_LEDGER.md`](../03%20Longitudinal%20Ledgers/Gemini%20Independent%20AV/VISUAL_AND_PERFORMANCE_MOTIFS_LEDGER.md) | Gemini draft_noncurrent ledger | 17173 | `a477c32ffda9e287d2b1511a20e4f9916e450f33a0faa0b4cb778de4fc1a1dbc` |

### 04 Specialist Synthesis

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`GBC_DIAMOND_DUST_ENSEMBLE_SYNTHESIS.md`](../04%20Specialist%20Synthesis/GBC_DIAMOND_DUST_ENSEMBLE_SYNTHESIS.md) | Ensemble | 14657 | `af7ddbe587cab585c8fb73169c3308f03870135758a22fe6a206d1fdf266d352` |
| [`GBC_HAYASHI_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_HAYASHI_CHARACTER_MONOGRAPH.md) | Supporting portrait | 9203 | `7df9086d2b7718efc90fedaa8bf45db082eaa6691af5335fdf648021e620aa91` |
| [`GBC_HINA_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_HINA_CHARACTER_MONOGRAPH.md) | Principal portrait | 15348 | `fe7387d83e390205ab67b618a61ffbce7ce73cf67527cae70684c26e7fbbc040` |
| [`GBC_INDUSTRY_LABOR_ARTISTIC_AUTONOMY_AND_FAILURE.md`](../04%20Specialist%20Synthesis/GBC_INDUSTRY_LABOR_ARTISTIC_AUTONOMY_AND_FAILURE.md) | Specialist study | 17305 | `41bbed404860e9302200b261aee69267abb3b3e4ea9d3484f597d43456d2889d` |
| [`GBC_JAPANESE_VOICE_SPEECH_AND_VOCAL_PERFORMANCE.md`](../04%20Specialist%20Synthesis/GBC_JAPANESE_VOICE_SPEECH_AND_VOCAL_PERFORMANCE.md) | Specialist study | 17147 | `1316b05ff628a245e1c2351b1ff86d8e50d7ba57646420c390426e57f62607f1` |
| [`GBC_KYOKO_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_KYOKO_CHARACTER_MONOGRAPH.md) | Supporting portrait | 9593 | `ac80a57bb98bf63a0d30e351a6d5508ccdb028be33b0726e31087ff950955f62` |
| [`GBC_MINE_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_MINE_CHARACTER_MONOGRAPH.md) | Supporting portrait | 8419 | `68d9c167034e04c031917f8990d85d89b7b8f2a9569ab99df09f83bef9c89835` |
| [`GBC_MIURA_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_MIURA_CHARACTER_MONOGRAPH.md) | Supporting portrait | 10002 | `90beeb3e5969deb00ed5f2acd7a9051a6563551e72c7df01227ad709adf383ff` |
| [`GBC_MOMOKA_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_MOMOKA_CHARACTER_MONOGRAPH.md) | Principal portrait | 20421 | `f1a23261c89dfd6aa5bc391b14e6d73425ecc3e096aa5c00170b42daf45778fb` |
| [`GBC_MUNEO_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_MUNEO_CHARACTER_MONOGRAPH.md) | Supporting portrait | 9393 | `29fbe2ea0330d42eda7e089b37c67d50ecd4075dae23317b9c0812f2f8b41b03` |
| [`GBC_MUSIC_PERFORMANCE_AND_COLLECTIVE_AUTHORSHIP.md`](../04%20Specialist%20Synthesis/GBC_MUSIC_PERFORMANCE_AND_COLLECTIVE_AUTHORSHIP.md) | Specialist study | 22983 | `dfe1c8d2a8e613bf5aadb7b30aacdffa9720a92951ed40c7671449b575bd07a4` |
| [`GBC_NAKATA_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_NAKATA_CHARACTER_MONOGRAPH.md) | Supporting portrait | 8655 | `8d6a3ee31b71c38fef2f9c524c794f2399720ad951dfe734adeea1e591103d8a` |
| [`GBC_NANA_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_NANA_CHARACTER_MONOGRAPH.md) | Supporting portrait | 10333 | `8c37b29f14580907a7077728da9aae9f91db7d270c7f4e5daead47d336eef41b` |
| [`GBC_NINA_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_NINA_CHARACTER_MONOGRAPH.md) | Principal portrait | 24536 | `e649faf96372636a3bd2766302d9801c09cc424fc74bbb0f0b01e95f0719bdb2` |
| [`GBC_NINA_HINA_RELATIONSHIP_SYNTHESIS.md`](../04%20Specialist%20Synthesis/GBC_NINA_HINA_RELATIONSHIP_SYNTHESIS.md) | Relationship | 14316 | `66675f7ad7d1d977480339d8f643a9e9cd3347e72acce9909e3d7fc8f2124e09` |
| [`GBC_NINA_MOMOKA_RELATIONSHIP_SYNTHESIS.md`](../04%20Specialist%20Synthesis/GBC_NINA_MOMOKA_RELATIONSHIP_SYNTHESIS.md) | Relationship | 18602 | `00a0d3d0a1a0eec271068c8f0fafb719e83fd2e42a575f64b020319f57f5c2e0` |
| [`GBC_RUPA_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_RUPA_CHARACTER_MONOGRAPH.md) | Principal portrait | 17481 | `b0b44e5392541112d994ab065eee704efe53418c059780315655d23c9e0adee4` |
| [`GBC_SUBARU_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_SUBARU_CHARACTER_MONOGRAPH.md) | Principal portrait | 19909 | `b58c90685b22cd97b4068c1377d8f2387aa1c492cb53067746af54963d3efac8` |
| [`GBC_SUZUNE_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_SUZUNE_CHARACTER_MONOGRAPH.md) | Supporting portrait | 8551 | `26209af607ea0027ea16cd409405dde73d04ba0199f411aa7da35be37ff7a5b7` |
| [`GBC_TENDO_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_TENDO_CHARACTER_MONOGRAPH.md) | Supporting portrait | 8035 | `abbbbaaf6f4206d3699625bfdc31f9f92827ccb6f891122898b50814dc1eed9d` |
| [`GBC_TOGENASHI_TOGEARI_ENSEMBLE_SYNTHESIS.md`](../04%20Specialist%20Synthesis/GBC_TOGENASHI_TOGEARI_ENSEMBLE_SYNTHESIS.md) | Ensemble | 18474 | `adae6a585d74bb4cf8d1e4b4ac6b832fcf364587f9cb071a8c6bf88f2db76efd` |
| [`GBC_TOMO_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_TOMO_CHARACTER_MONOGRAPH.md) | Principal portrait | 18528 | `bed17b245123023f7d55aea69ca179f4debbd8deecdd5d0cdfa3a2e038fa564e` |
| [`GBC_VISUAL_DIRECTION_CG_ACTING_AND_PERFORMANCE_FORM.md`](../04%20Specialist%20Synthesis/GBC_VISUAL_DIRECTION_CG_ACTING_AND_PERFORMANCE_FORM.md) | Specialist study | 18873 | `61de2f45e8cbe7ce96c9360165523c900d11fa67c18734a2397fec5dba42295a` |
| [`GBC_YASUE_CHARACTER_MONOGRAPH.md`](../04%20Specialist%20Synthesis/GBC_YASUE_CHARACTER_MONOGRAPH.md) | Supporting portrait | 8417 | `ad794f29bd241dfb2ae72d2be71c7be5459945ed2c08e4fc58820d2cc6a92c03` |

#### 04 Specialist Synthesis/Gemini Independent AV

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`SERIES_CHARACTER_RECONSTRUCTIONS.md`](../04%20Specialist%20Synthesis/Gemini%20Independent%20AV/SERIES_CHARACTER_RECONSTRUCTIONS.md) | Gemini draft_noncurrent synthesis | 207756 | `d6cdc1f844039ccaf5a8773a7d8b0d556d3e4bc035939884ca3eb2cbc9f9f2c8` |
| [`SERIES_MUSICAL_DRAMATURGY_AND_AV_AUTHORSHIP.md`](../04%20Specialist%20Synthesis/Gemini%20Independent%20AV/SERIES_MUSICAL_DRAMATURGY_AND_AV_AUTHORSHIP.md) | Gemini draft_noncurrent synthesis | 75865 | `a02d90838e82aee1d70233a4ce06ad5407f5623dc57622bd83f64f940d0e0e07` |
| [`SERIES_RELATIONSHIPS_AND_ENSEMBLE_SYNTHESIS.md`](../04%20Specialist%20Synthesis/Gemini%20Independent%20AV/SERIES_RELATIONSHIPS_AND_ENSEMBLE_SYNTHESIS.md) | Gemini draft_noncurrent synthesis | 87017 | `cfbfd97fb03e68d9d1a471bb2d7606bf5fa624b8a88118ec5931938a2cef1589` |

### 05 Full-Series Synthesis

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`GBC_FULL_SERIES_SYNTHESIS_V2.md`](../05%20Full-Series%20Synthesis/GBC_FULL_SERIES_SYNTHESIS_V2.md) | Series essay | 56349 | `6f19ac491138779e31b0f7b3a702768c5ef785ed5deb74b59f5a4836a1995f09` |

#### 05 Full-Series Synthesis/Gemini Independent AV

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`SERIES_NARRATIVE_AND_THEMES_SYNTHESIS.md`](../05%20Full-Series%20Synthesis/Gemini%20Independent%20AV/SERIES_NARRATIVE_AND_THEMES_SYNTHESIS.md) | Gemini draft_noncurrent synthesis | 90551 | `a6ede110faf7af77be631c6c5b4a4e0b1a067f8bcae9cfcfa7695e827aaaffc3` |

### 06 Evidence and Indexes

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`GBC_CHARACTER_RECONSTRUCTION_EVIDENCE_MATRIX.md`](../06%20Evidence%20and%20Indexes/GBC_CHARACTER_RECONSTRUCTION_EVIDENCE_MATRIX.md) | Portrait evidence | 27315 | `60049504bb725a655343d700259aaacb943c4cdf767e31c7c49962b1d6eeed7b` |
| [`GBC_ENDING_EPILOGUE_AV_ANALYSIS.md`](../06%20Evidence%20and%20Indexes/GBC_ENDING_EPILOGUE_AV_ANALYSIS.md) | Live close and ED | 20077 | `4c192e444f30b5208904dd23707ff012ff9eda3968a6ae4bad099aca91d254fc` |
| [`GBC_JAPANESE_KEY_LINE_AND_TERMINOLOGY_INDEX.md`](../06%20Evidence%20and%20Indexes/GBC_JAPANESE_KEY_LINE_AND_TERMINOLOGY_INDEX.md) | Japanese index | 41222 | `b7bc986995bcae5b64ba6acd541a9e8f23b852889a7be12e2f964c47f60d5894` |
| [`GBC_PRIMARY_SOURCE_LOCATOR_INDEX.md`](../06%20Evidence%20and%20Indexes/GBC_PRIMARY_SOURCE_LOCATOR_INDEX.md) | Scene index | 36488 | `9a78a3b5652c94394243d54dfb6f38de4e87de5b5bbbe68d67727a5edff22245` |
| [`GBC_V1_V2_CROSSWALK.md`](../06%20Evidence%20and%20Indexes/GBC_V1_V2_CROSSWALK.md) | V1 decisions | 38216 | `073f97d05c9a0bb61a40bf6dae3022ca70eda9f8dca12b883cb19b088bdd1bd8` |

### 08 Audits and Manifests

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`GBC_CHARACTER_MODEL_VALIDATION_AUDIT.md`](../08%20Audits%20and%20Manifests/GBC_CHARACTER_MODEL_VALIDATION_AUDIT.md) | Portrait tests | 45866 | `2e288e194e613264cab796e8c0854afa3f266a186abf12837d2ea396b513e2db` |
| [`GBC_GEMINI_REINSPECTION_QUEUE.md`](../08%20Audits%20and%20Manifests/GBC_GEMINI_REINSPECTION_QUEUE.md) | V2 historical | 35821 | `09fe1277dbc1338b289482cb29fa035b51aee7d645b0ea373c87f1eb59796ac9` |
| [`GBC_INDEPENDENT_AV_RECONCILIATION.md`](../08%20Audits%20and%20Manifests/GBC_INDEPENDENT_AV_RECONCILIATION.md) | AV decisions | 186827 | `59d31f105df0c29a39be213f997d071f2f7e9cf2dbf0e8ce4831abe8df154b88` |
| [`GBC_V2_FINAL_AUDIT.md`](../08%20Audits%20and%20Manifests/GBC_V2_FINAL_AUDIT.md) | final audit | 54076 | `e5ce1a503424e562533f36f63b89804cc6caaec73e38cc3ea0e35f90773292d2` |

#### 08 Audits and Manifests/Gemini Independent AV

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`FINAL_INDEPENDENT_AUDIT.md`](../08%20Audits%20and%20Manifests/Gemini%20Independent%20AV/FINAL_INDEPENDENT_AUDIT.md) | Gemini draft_noncurrent audit | 58626 | `5ebbfee8dc657705e5a58bc181cd5b3e929e1f61e7f7e01c7d7b165a66815ed6` |
| [`FREEZE_AND_HANDOFF_MANIFEST.md`](../08%20Audits%20and%20Manifests/Gemini%20Independent%20AV/FREEZE_AND_HANDOFF_MANIFEST.md) | Gemini draft_noncurrent freeze manifest | 36190 | `f1b995c046f4a0838e3b63ff83bda669972b8728f2eab7ee9ea4c67a78ab8e18` |
| [`synthesis_session_registry.json`](../08%20Audits%20and%20Manifests/Gemini%20Independent%20AV/synthesis_session_registry.json) | Gemini provenance session registry | 1458 | `c168d83f01f69b04c7fb0668501fbab3d590fccb6e47293752a155c134db6a80` |

### 90 Legacy and Superseded/V1

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`00_README_AND_EXPORT_MANIFEST.md`](../90%20Legacy%20and%20Superseded/V1/00_README_AND_EXPORT_MANIFEST.md) | V1 control | 4329 | `cd565cf335bb6b8092aa4e731a12ee7c353131a62f32576b3e41495515b4dd6a` |
| [`GBC_E01_DEEP_READING.md`](../90%20Legacy%20and%20Superseded/V1/GBC_E01_DEEP_READING.md) | V1 analysis | 40992 | `e2206cc05319892b82408d5854034567abcc718b474063d593de0b396f5cec6d` |
| [`GBC_E02_DEEP_READING.md`](../90%20Legacy%20and%20Superseded/V1/GBC_E02_DEEP_READING.md) | V1 analysis | 43634 | `a0f563776a9daeef4fa223bcde782f2a6f9392d3d5d5e4f47de6ece8381f75e0` |
| [`GBC_E03_DEEP_READING.md`](../90%20Legacy%20and%20Superseded/V1/GBC_E03_DEEP_READING.md) | V1 analysis | 51645 | `16cbf279e09abc8f70b29c8b1cd9232e2c293ccfc9ea645f2a5dffe220ce5ebd` |
| [`GBC_E04_DEEP_READING.md`](../90%20Legacy%20and%20Superseded/V1/GBC_E04_DEEP_READING.md) | V1 analysis | 50849 | `01bbe2b71a8869360be997906ef8f272daba24ae83470a3c47657bff3b1bb792` |
| [`GBC_E05_DEEP_READING.md`](../90%20Legacy%20and%20Superseded/V1/GBC_E05_DEEP_READING.md) | V1 analysis | 62082 | `8099548338d6ee99fe80460d16af58b850a076240dfd49e667d4e0373242dbd4` |
| [`GBC_E06_DEEP_READING.md`](../90%20Legacy%20and%20Superseded/V1/GBC_E06_DEEP_READING.md) | V1 analysis | 56135 | `d1790fb71fd2685fc5450e8217052df15f3496c3134f931b30ece621ac0ffd7e` |
| [`GBC_E07_DEEP_READING.md`](../90%20Legacy%20and%20Superseded/V1/GBC_E07_DEEP_READING.md) | V1 analysis | 68060 | `e23b18ac160bc5e3f233377f466f5a6cfb8f1fac6559327eb77df749ec3572e6` |
| [`GBC_E08_DEEP_READING.md`](../90%20Legacy%20and%20Superseded/V1/GBC_E08_DEEP_READING.md) | V1 analysis | 91702 | `1be240f05762223c1e84701209a7e4499bc5a662886656125ba87e8a41469080` |
| [`GBC_E09_DEEP_READING.md`](../90%20Legacy%20and%20Superseded/V1/GBC_E09_DEEP_READING.md) | V1 analysis | 55551 | `1f15a4ff677a07d07d31b820e735e6956cd865e6ef850c931a02adaf382a65f4` |
| [`GBC_E10_DEEP_READING.md`](../90%20Legacy%20and%20Superseded/V1/GBC_E10_DEEP_READING.md) | V1 analysis | 60671 | `7443315ff192d5bac9b9842d563a11fed1594365230482d7bc34fd4f83fe5386` |
| [`GBC_E11_DEEP_READING.md`](../90%20Legacy%20and%20Superseded/V1/GBC_E11_DEEP_READING.md) | V1 analysis | 86815 | `c1ae28d93e012266817ac819dce63e878da14d15216699e6bc9a5c263b3cdf98` |
| [`GBC_E12_DEEP_READING.md`](../90%20Legacy%20and%20Superseded/V1/GBC_E12_DEEP_READING.md) | V1 analysis | 57584 | `4bf93302207a50df23dbf05b133819ad0dabf7854350c0343cc65c34b7867311` |
| [`GBC_E13_DEEP_READING.md`](../90%20Legacy%20and%20Superseded/V1/GBC_E13_DEEP_READING.md) | V1 gap and ED | 28017 | `e5b355cfc7ca756d1fd298d361ed103c6c009c594b14944515cf856e948d4098` |
| [`GIRLS BAND CRY Full Series.md`](../90%20Legacy%20and%20Superseded/V1/GIRLS%20BAND%20CRY%20Full%20Series.md) | V1 analysis | 79546 | `6e1996e5a11635030913eebb2669a73d2121659e38285eae3958d7c0e03e6c43` |
| [`SHA256SUMS.txt`](../90%20Legacy%20and%20Superseded/V1/SHA256SUMS.txt) | V1 control | 1269 | `a4e3a6892d252587cfc6769cfc2c0c9fab8e1b8b1f7f809087441b5d95845c06` |

### Series root

| File | Role | Bytes | SHA-256 of Git content |
|---|---|---:|---|
| [`CURRENT_STATE_AND_CORPUS_MAP.md`](../CURRENT_STATE_AND_CORPUS_MAP.md) | Entrypoint | 98823 | `2e6530b833f593628e8a7caaddc1cacad1f7a500c8cdad7c6278906b17344ae9` |
