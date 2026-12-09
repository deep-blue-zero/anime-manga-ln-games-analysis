---
title: Maebashi Witches V2 Source Manifest
series: MAEBASHI
artifact_type: source_manifest
scope: TV episode inventory, verified source identities and Phase 2 caption and song evidence
generation: V2
status: canonical
source_boundary: "Verified technical inventory of Japanese TV WebRip E01–E12; MAEBASHI-E01–E12 inspected and frozen in MAEBASHI-V2-IND-AV-01, and reconciled against pinned 18-file V1 baseline in MAEBASHI-V2-V1-REC-01. Phase 2 registers the owner-supplied AT-X SRT archive, clock alignment and published insert-song evidence"
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Maebashi Witches — V2 source manifest

## Present source state

**Source lock: VERIFIED_TECHNICAL_INVENTORY (E01–E12 WebRip 1080p HEVC-10bit + Japanese AAC + JP-only ASS derivative + partial screenshot derivatives verified on 2026-12-05). Verified continuous-video source objects: 12 (`MAEBASHI-E01-RAW-WEBRIP` through `MAEBASHI-E12-RAW-WEBRIP`). V2 inspected episodes: 12/12 (`MAEBASHI-E01`–`MAEBASHI-E12` accepted and frozen within `MAEBASHI-V2-IND-AV-01` on `2026-12-05T22:21:32Z`, `draft_noncurrent`). V1 claim reconciliation: 12/12 episodes + 3 downstream V1 essays ACCEPTED under `MAEBASHI-V2-V1-REC-01` (`2026-12-05`), with all 6 canonical V2 longitudinal ledgers and consolidated magic/customer/institutional-ethics workspace populated.**

The twelve source MKVs sit inside the local primary-source pipeline under the directory labeled `BD Raws/`, but filenames and stream metadata identify them as **WebRip 1080p HEVC-10bit AAC ASSx2** (`Nekomoe kissaten&LoliHouse`), not Blu-ray rips (recorded as `MAEBASHI-SRC-ANOM-0001`). Every episode carries uniform stream topology: HEVC 10-bit 1920x1080 video at `24000/1001` fps (`start_time = 0.000s`), Japanese AAC 44.1 kHz 2-channel stereo audio (`0:a:0`, `language=jpn`), and two embedded bilingual ASS subtitle tracks (`JPSC` stream #2 and `JPTC` stream #3). The pre-existing `analysis_artifacts/` directories extract frames from JP-hardsubbed MKVs and contain no embedded audio (`has_audio = false`), so they are classified as `partial_episode_derivative` rather than complete `episode_bundle` objects (`MAEBASHI-SRC-ANOM-0002`). For V2 continuous-AV inspection, clean un-hardsubbed 1280x720 H.264/AAC MP4 segments (4m10s windows with 10s overlap, preview intervals quarantined prior to prospective freeze) and complete 44.1 kHz stereo PCM WAV audio are derived deterministically per episode directly from each verified raw WebRip MKV, with nominal MP4 clock formula `source_time_sec = source_start_sec + clip_time_sec`. The historic standalone WAV sample clock runs about 19 ms earlier than the matching MKV event. The JP-only ASS retains its authored cue clock (E06 hardsub duration differs by `0.001s`, `MAEBASHI-SRC-ANOM-0004`).

The intended primary language is Japanese. Broadcast, streaming, disc, and other edits are not assumed equivalent; this V2 run locks the verified WebRip edition. Do not transfer V1's bundle durations, counts, frame IDs, or timestamps onto a newly supplied encode without verification.

## Expected units

Each unit has a verified primary WebRip continuous-AV source object, JP-only ASS subtitle derivative, JP-hardsub derivative, and partial screenshot/index derivative. Narrative inspection begins only after per-worker capability verification and sequential-lock activation.

| Unit ID | Intended unit | Continuous AV | Japanese text/alignment | V2 inspection |
|---|---|---|---|---|
| MAEBASHI-E01 | TV Episode 1 | VERIFIED (`MAEBASHI-E01-RAW-WEBRIP`, 1421.010s) | VERIFIED_FANSUB_DERIVATIVE (`MAEBASHI-E01-JP-ASS`, 520 lines, 0.000s offset; preview starts 1414.950s) | ACCEPTED_WITHIN_IND_RUN (2026-12-05; `00:00:00`–`00:23:34.950`, preview quarantined) |
| MAEBASHI-E02 | TV Episode 2 | VERIFIED (`MAEBASHI-E02-RAW-WEBRIP`, 1420.963s) | VERIFIED_FANSUB_DERIVATIVE (`MAEBASHI-E02-JP-ASS`, 539 lines, 0.000s offset; preview starts 1414.910s) | ACCEPTED_WITHIN_IND_RUN (2026-12-05; `00:00:00`–`00:23:34.910`, preview quarantined) |
| MAEBASHI-E03 | TV Episode 3 | VERIFIED (`MAEBASHI-E03-RAW-WEBRIP`, 1421.010s) | VERIFIED_FANSUB_DERIVATIVE (`MAEBASHI-E03-JP-ASS`, 441 lines, 0.000s offset; preview starts 1414.950s) | ACCEPTED_WITHIN_IND_RUN (2026-12-05; `00:00:00`–`00:23:34.950`, preview quarantined) |
| MAEBASHI-E04 | TV Episode 4 | VERIFIED (`MAEBASHI-E04-RAW-WEBRIP`, 1421.010s) | VERIFIED_FANSUB_DERIVATIVE (`MAEBASHI-E04-JP-ASS`, 543 lines, 0.000s offset; preview starts 1414.950s) | ACCEPTED_WITHIN_IND_RUN (2026-12-05; `00:00:00`–`00:23:34.950`, preview quarantined) |
| MAEBASHI-E05 | TV Episode 5 | VERIFIED (`MAEBASHI-E05-RAW-WEBRIP`, 1421.056s) | VERIFIED_FANSUB_DERIVATIVE (`MAEBASHI-E05-JP-ASS`, 669 lines, 0.000s offset; preview starts 1414.990s) | ACCEPTED_WITHIN_IND_RUN (2026-12-05; `00:00:00`–`00:23:34.990`, preview quarantined) |
| MAEBASHI-E06 | TV Episode 6 | VERIFIED (`MAEBASHI-E06-RAW-WEBRIP`, 1421.103s) | VERIFIED_FANSUB_DERIVATIVE (`MAEBASHI-E06-JP-ASS`, 796 lines, 0.001s hardsub delta; preview starts 1415.030s) | ACCEPTED_WITHIN_IND_RUN (2026-12-05; `00:00:00`–`00:23:35.030`, preview quarantined) |
| MAEBASHI-E07 | TV Episode 7 | VERIFIED (`MAEBASHI-E07-RAW-WEBRIP`, 1421.056s) | VERIFIED_FANSUB_DERIVATIVE (`MAEBASHI-E07-JP-ASS`, 451 lines, 0.000s offset; preview starts 1414.990s) | ACCEPTED_WITHIN_IND_RUN (2026-12-05; `00:00:00`–`00:23:34.990`, preview quarantined) |
| MAEBASHI-E08 | TV Episode 8 | VERIFIED (`MAEBASHI-E08-RAW-WEBRIP`, 1421.056s) | VERIFIED_FANSUB_DERIVATIVE (`MAEBASHI-E08-JP-ASS`, 467 lines, 0.000s offset; preview starts 1414.990s) | ACCEPTED_WITHIN_IND_RUN (2026-12-05; `00:00:00`–`00:23:34.990`, preview quarantined) |
| MAEBASHI-E09 | TV Episode 9 | VERIFIED (`MAEBASHI-E09-RAW-WEBRIP`, 1421.103s) | VERIFIED_FANSUB_DERIVATIVE (`MAEBASHI-E09-JP-ASS`, 502 lines, 0.000s offset; preview starts 1415.030s) | ACCEPTED_WITHIN_IND_RUN (2026-12-05; `00:00:00`–`00:23:35.030`, preview quarantined) |
| MAEBASHI-E10 | TV Episode 10 | VERIFIED (`MAEBASHI-E10-RAW-WEBRIP`, 1421.010s) | VERIFIED_FANSUB_DERIVATIVE (`MAEBASHI-E10-JP-ASS`, 508 lines, 0.000s offset; preview starts 1414.950s) | ACCEPTED_WITHIN_IND_RUN (2026-12-05; `00:00:00`–`00:23:34.950`, preview quarantined) |
| MAEBASHI-E11 | TV Episode 11 | VERIFIED (`MAEBASHI-E11-RAW-WEBRIP`, 1421.103s) | VERIFIED_FANSUB_DERIVATIVE (`MAEBASHI-E11-JP-ASS`, 418 lines, 0.000s offset; preview starts 1415.030s) | ACCEPTED_WITHIN_IND_RUN (2026-12-05; `00:00:00`–`00:23:35.030`, preview quarantined) |
| MAEBASHI-E12 | TV Episode 12 | VERIFIED (`MAEBASHI-E12-RAW-WEBRIP`, 1420.963s) | VERIFIED_FANSUB_DERIVATIVE (`MAEBASHI-E12-JP-ASS`, 482 lines, 0.000s offset; no next-episode preview) | ACCEPTED_WITHIN_IND_RUN (2026-12-05; full `00:00:00`–`00:23:40.963` finale incl. post-credits epilogue & end card) |

## Source-object registration contract

The coordinator appends one record for each actual source object or derivative when it is supplied and verified. Distinct edits or transforms receive distinct IDs. A stable unit ID does not identify file bytes.

| Field group | Required contents |
|---|---|
| Identity | Stable source-object ID, unit ID, original or derivative classification, edition/release and version when known; unknowns explicit |
| Integrity | SHA-256 of accessible bytes, byte length, media duration, verification method/date; unavailable hashes remain unknown with the reason |
| Streams | Container/encode, image dimensions, encoded frame rate, Japanese audio track/channel configuration, subtitle/transcript provenance and track identity |
| Transform lineage | Parent source-object ID and digest, trim/crop/scale/resample/re-encode/transcript correction, tool/settings when relevant, changed or omitted intervals |
| Source coordinates | Source clock origin, episode boundaries, OP/ED/credits/post-credit and preview boundaries, all omitted intervals |
| Text/visual linkage | Japanese cue or text-witness IDs, bundle/partial-derivative classification, retained frames and extraction metadata, cross-modal lookup route |
| Calibration | For a full episode, normally at least beginning/middle/end alignment anchors across video, text, audio, or V1 bundle clocks; short/sparse clips use enough independent anchors for their actual claim; observed offsets/drift and correction map |
| Access | Public-safe logical access reference; actual access receipt in the permitted evidence environment; no local absolute paths, credentials, or signed media URLs in Git |
| Readiness | Available versus verified versus actually inspected; accepted purpose and limitations; open anomaly IDs and responsible verifier |

An `episode_bundle` must satisfy the [global semantic definition](../../../../governance/source-policies/MANGA_ANIME_EPISODE_BUNDLE_SPECIFICATION.md#5-minimum-semantic-contract-for-calling-an-object-an-episode-bundle). Otherwise label the actual object, such as `partial_episode_derivative`, `subtitle_derivative`, or `audio_derivative`. File decoding and frame extraction prove technical access, not continuous audiovisual perception.

**Verified source-object records (verified 2026-12-05 via `ffprobe` + SHA-256 on local primary-source pipeline `Maebashi_Witches/analysis_pipeline`):**

- **Logical access root:** `primary-source://Maebashi_Witches/analysis_pipeline/` (private local workstation evidence plane; raw media, full transcripts, and absolute paths kept outside Git).
- **Declared citation clock:** Raw WebRip MKV presentation timeline (`start_time = 0.000s`, `24000/1001` fps). Derived clean MP4 segments follow `source_time_sec = source_start_sec + clip_time_sec` as a nominal mapping. The Phase 2 audio anchors place MP4 sound within −0.5 to +1.0 ms of the source. A standalone WAV event precedes raw time by approximately 19 ms. Use the locally verified timeline for sub-frame claims.
- **Open technical anomalies affecting all units:** `MAEBASHI-SRC-ANOM-0001` (edition label), `MAEBASHI-SRC-ANOM-0002` (partial derivative classification), `MAEBASHI-SRC-ANOM-0003` (fansub JP-only ASS provenance & stripped screen/title styles).

| Source Object ID | Unit ID | Class | Bytes | Duration (s) | SHA-256 | Streams / Provenance |
|---|---|---|---:|---:|---|---|
| `MAEBASHI-E01-RAW-WEBRIP` | `MAEBASHI-E01` | Primary WebRip MKV | 794,737,141 | 1421.010 | `25ab170c51bd5d919bdd7ba225ebac638fa295ebd965e22e64ca0719580f0c1c` | HEVC 10-bit 1920x1080 24000/1001fps; AAC 44.1kHz 2ch `jpn`; embedded ASS `JPSC`/`JPTC` (`Nekomoe kissaten&LoliHouse`) |
| `MAEBASHI-E01-JP-ASS` | `MAEBASHI-E01` | `subtitle_derivative` (JP-only ASS) | 48,082 | n/a | `52a08aa4e3f1ed9fa203f5f0aee043b5b21e7f41fc0198ebb900a4f75aa7daeb` | 520 Dialogue lines; styles: `Dial_JP, Dial_JP2, ED_JP2_EP01, ED_JP_EP01, IN_JP_EP01`; filtered from `JPSC` stream #2 |
| `MAEBASHI-E01-HARDSUB` | `MAEBASHI-E01` | JP-hardsub MKV derivative | 737,390,933 | 1421.010 | `68b681fac1b398fbe68b9a04247a8c8665bf9f34a2f928db7594ed91688aeff0` | HEVC 1920x1080 + AAC `jpn` with burned JP-only ASS; delta vs raw = 0.000s |
| `MAEBASHI-E01-PARTIAL-SHOTS` | `MAEBASHI-E01` | `partial_episode_derivative` | — | 1421.010 | directory (manifest indexed) | 47 contact sheets + hardsub JPG frames + `manifest.csv`/`dialogue_index.csv`/`scene_index.csv`; `has_audio=false` |
| `MAEBASHI-E02-RAW-WEBRIP` | `MAEBASHI-E02` | Primary WebRip MKV | 609,813,985 | 1420.963 | `bf02691e3d0cf50b3d0609512c607340aa67dd8b2306e9b06c49c937cc24291e` | HEVC 10-bit 1920x1080 24000/1001fps; AAC 44.1kHz 2ch `jpn`; embedded ASS `JPSC`/`JPTC` (`Nekomoe kissaten&LoliHouse`) |
| `MAEBASHI-E02-JP-ASS` | `MAEBASHI-E02` | `subtitle_derivative` (JP-only ASS) | 50,379 | n/a | `83dbde2bb208cf1c4c4458a50f438b05d828e2efeb83562ec0c2b848dd0b0187` | 539 Dialogue lines; styles: `Dial_JP, ED_JP, OP_JP`; filtered from `JPSC` stream #2 |
| `MAEBASHI-E02-HARDSUB` | `MAEBASHI-E02` | JP-hardsub MKV derivative | 616,150,966 | 1420.963 | `9779bb7f70a7cb6ba90df51ea9041a73341a3ebc0d9b8b4521ebf41935ea7e5b` | HEVC 1920x1080 + AAC `jpn` with burned JP-only ASS; delta vs raw = 0.000s |
| `MAEBASHI-E02-PARTIAL-SHOTS` | `MAEBASHI-E02` | `partial_episode_derivative` | — | 1420.963 | directory (manifest indexed) | 39 contact sheets + hardsub JPG frames + `manifest.csv`/`dialogue_index.csv`/`scene_index.csv`; `has_audio=false` |
| `MAEBASHI-E03-RAW-WEBRIP` | `MAEBASHI-E03` | Primary WebRip MKV | 816,520,363 | 1421.010 | `564329530c65609613998b99aecb1fbe57670c8779e316099c6fcd963c187e4f` | HEVC 10-bit 1920x1080 24000/1001fps; AAC 44.1kHz 2ch `jpn`; embedded ASS `JPSC`/`JPTC` (`Nekomoe kissaten&LoliHouse`) |
| `MAEBASHI-E03-JP-ASS` | `MAEBASHI-E03` | `subtitle_derivative` (JP-only ASS) | 44,035 | n/a | `2440314fedf225594774a61d010fd47db255cfc723231010dcb72ddd30f01940` | 441 Dialogue lines; styles: `Dial_JP, ED_JP, IN_JP, OP_JP`; filtered from `JPSC` stream #2 |
| `MAEBASHI-E03-HARDSUB` | `MAEBASHI-E03` | JP-hardsub MKV derivative | 781,491,284 | 1421.010 | `f8fbe173bcf04a2eda47f8c55e268712b77c82d2879d198485ed20513bb5fac9` | HEVC 1920x1080 + AAC `jpn` with burned JP-only ASS; delta vs raw = 0.000s |
| `MAEBASHI-E03-PARTIAL-SHOTS` | `MAEBASHI-E03` | `partial_episode_derivative` | — | 1421.010 | directory (manifest indexed) | 41 contact sheets + hardsub JPG frames + `manifest.csv`/`dialogue_index.csv`/`scene_index.csv`; `has_audio=false` |
| `MAEBASHI-E04-RAW-WEBRIP` | `MAEBASHI-E04` | Primary WebRip MKV | 585,622,110 | 1421.010 | `597aebc1b6dcb353b23067c83065f9277a6f1b49d7ebeb7aa109f901750f7fea` | HEVC 10-bit 1920x1080 24000/1001fps; AAC 44.1kHz 2ch `jpn`; embedded ASS `JPSC`/`JPTC` (`Nekomoe kissaten&LoliHouse`) |
| `MAEBASHI-E04-JP-ASS` | `MAEBASHI-E04` | `subtitle_derivative` (JP-only ASS) | 51,545 | n/a | `c29f2482391b59d9e7f482d49e1946297ef4ebc7c3c7d19f64deb38ad08d4882` | 543 Dialogue lines; styles: `Dial_JP, ED_JP, OP_JP`; filtered from `JPSC` stream #2 |
| `MAEBASHI-E04-HARDSUB` | `MAEBASHI-E04` | JP-hardsub MKV derivative | 579,944,651 | 1421.010 | `0ac4cbaea441105bff7cad9c8032303a9937305ecfd2d9a0158701056b7e6b7c` | HEVC 1920x1080 + AAC `jpn` with burned JP-only ASS; delta vs raw = 0.000s |
| `MAEBASHI-E04-PARTIAL-SHOTS` | `MAEBASHI-E04` | `partial_episode_derivative` | — | 1421.010 | directory (manifest indexed) | 32 contact sheets + hardsub JPG frames + `manifest.csv`/`dialogue_index.csv`/`scene_index.csv`; `has_audio=false` |
| `MAEBASHI-E05-RAW-WEBRIP` | `MAEBASHI-E05` | Primary WebRip MKV | 757,689,097 | 1421.056 | `cdcb40a21ffcfe62296e014d173207cbc102d7a7dc6f2f568794bc35062e0612` | HEVC 10-bit 1920x1080 24000/1001fps; AAC 44.1kHz 2ch `jpn`; embedded ASS `JPSC`/`JPTC` (`Nekomoe kissaten&LoliHouse`) |
| `MAEBASHI-E05-JP-ASS` | `MAEBASHI-E05` | `subtitle_derivative` (JP-only ASS) | 74,015 | n/a | `157b812ee698c9774431b356715383ae434a920712b63c907423d3b7cec58c87` | 669 Dialogue lines; styles: `Dial_JP, ED_JP, IN_JP, OP_JP`; filtered from `JPSC` stream #2 |
| `MAEBASHI-E05-HARDSUB` | `MAEBASHI-E05` | JP-hardsub MKV derivative | 744,200,087 | 1421.056 | `fb2c96a69d55cb2a7f653d983bbb350f696ac963fe9e0736b15cdef338d09fc3` | HEVC 1920x1080 + AAC `jpn` with burned JP-only ASS; delta vs raw = 0.000s |
| `MAEBASHI-E05-PARTIAL-SHOTS` | `MAEBASHI-E05` | `partial_episode_derivative` | — | 1421.056 | directory (manifest indexed) | 46 contact sheets + hardsub JPG frames + `manifest.csv`/`dialogue_index.csv`/`scene_index.csv`; `has_audio=false` |
| `MAEBASHI-E06-RAW-WEBRIP` | `MAEBASHI-E06` | Primary WebRip MKV | 578,614,037 | 1421.103 | `acb07b13704a82a1b4475e9c3eb12f57e08a28c8f60ea4da1c55be5158cf0984` | HEVC 10-bit 1920x1080 24000/1001fps; AAC 44.1kHz 2ch `jpn`; embedded ASS `JPSC`/`JPTC` (`Nekomoe kissaten&LoliHouse`) |
| `MAEBASHI-E06-JP-ASS` | `MAEBASHI-E06` | `subtitle_derivative` (JP-only ASS) | 94,804 | n/a | `c98cda845179f4a7afcc653857082513da85db56efb039833cf0a26f11c5d7c4` | 796 Dialogue lines; styles: `Dial_JP, ED_JP, IN_JP, OP_JP`; filtered from `JPSC` stream #2 |
| `MAEBASHI-E06-HARDSUB` | `MAEBASHI-E06` | JP-hardsub MKV derivative | 544,376,371 | 1421.102 | `cc95be396fe9938ff089979978147aa591918ef9519168f67ab09d564d738c7c` | HEVC 1920x1080 + AAC `jpn` with burned JP-only ASS; delta vs raw = 0.001s |
| `MAEBASHI-E06-PARTIAL-SHOTS` | `MAEBASHI-E06` | `partial_episode_derivative` | — | 1421.103 | directory (manifest indexed) | 35 contact sheets + hardsub JPG frames + `manifest.csv`/`dialogue_index.csv`/`scene_index.csv`; `has_audio=false` |
| `MAEBASHI-E07-RAW-WEBRIP` | `MAEBASHI-E07` | Primary WebRip MKV | 569,989,906 | 1421.056 | `25bae24102c2231c4d10a7669737b10a30cf62f996c05dbca7bd028976d81a7e` | HEVC 10-bit 1920x1080 24000/1001fps; AAC 44.1kHz 2ch `jpn`; embedded ASS `JPSC`/`JPTC` (`Nekomoe kissaten&LoliHouse`) |
| `MAEBASHI-E07-JP-ASS` | `MAEBASHI-E07` | `subtitle_derivative` (JP-only ASS) | 43,736 | n/a | `8b4f4c5a13e7c31900c32779ccf29992acf4b0b0c03843e045e553efde5caaff` | 451 Dialogue lines; styles: `Dial_JP, ED_JP, OP_JP`; filtered from `JPSC` stream #2 |
| `MAEBASHI-E07-HARDSUB` | `MAEBASHI-E07` | JP-hardsub MKV derivative | 573,670,654 | 1421.056 | `811d7e47db99bb976dc1e5602aafcc6d3f2f0cf8883ac7efeb6fb2fa84eb6bd9` | HEVC 1920x1080 + AAC `jpn` with burned JP-only ASS; delta vs raw = 0.000s |
| `MAEBASHI-E07-PARTIAL-SHOTS` | `MAEBASHI-E07` | `partial_episode_derivative` | — | 1421.056 | directory (manifest indexed) | 30 contact sheets + hardsub JPG frames + `manifest.csv`/`dialogue_index.csv`/`scene_index.csv`; `has_audio=false` |
| `MAEBASHI-E08-RAW-WEBRIP` | `MAEBASHI-E08` | Primary WebRip MKV | 780,656,940 | 1421.056 | `c39ec74805cff910fc5a11cf0fb1dd2497bb1cfe8a28f6cb3d7b02666e66e9de` | HEVC 10-bit 1920x1080 24000/1001fps; AAC 44.1kHz 2ch `jpn`; embedded ASS `JPSC`/`JPTC` (`Nekomoe kissaten&LoliHouse`) |
| `MAEBASHI-E08-JP-ASS` | `MAEBASHI-E08` | `subtitle_derivative` (JP-only ASS) | 45,146 | n/a | `eb74637a2e602a31559656e412bc65b4ad05129c3b6e8d53a8b35e028aa3d001` | 467 Dialogue lines; styles: `Dial_JP, Dial_JP2, ED_JP, IN_JP, OP_JP`; filtered from `JPSC` stream #2 |
| `MAEBASHI-E08-HARDSUB` | `MAEBASHI-E08` | JP-hardsub MKV derivative | 703,802,280 | 1421.056 | `442a56f677cbb686427b27a8d8843ac8dfd771259dbe1fcc1a70cd819c04d41d` | HEVC 1920x1080 + AAC `jpn` with burned JP-only ASS; delta vs raw = 0.000s |
| `MAEBASHI-E08-PARTIAL-SHOTS` | `MAEBASHI-E08` | `partial_episode_derivative` | — | 1421.056 | directory (manifest indexed) | 41 contact sheets + hardsub JPG frames + `manifest.csv`/`dialogue_index.csv`/`scene_index.csv`; `has_audio=false` |
| `MAEBASHI-E09-RAW-WEBRIP` | `MAEBASHI-E09` | Primary WebRip MKV | 875,667,122 | 1421.103 | `b7771796cb88a324831a88c6a9d05ec56142978f5086ee35dbb15468b088fcf5` | HEVC 10-bit 1920x1080 24000/1001fps; AAC 44.1kHz 2ch `jpn`; embedded ASS `JPSC`/`JPTC` (`Nekomoe kissaten&LoliHouse`) |
| `MAEBASHI-E09-JP-ASS` | `MAEBASHI-E09` | `subtitle_derivative` (JP-only ASS) | 49,390 | n/a | `57d74a5be0d460dac16a1596d534b5d94d99f808ec59a941dfd7c2cae5a19ffa` | 502 Dialogue lines; styles: `Dial_JP, ED_JP, IN_JP_EP09, OP_JP`; filtered from `JPSC` stream #2 |
| `MAEBASHI-E09-HARDSUB` | `MAEBASHI-E09` | JP-hardsub MKV derivative | 753,464,700 | 1421.103 | `07bb6961970f2a0a808167d0c8a25024ed3f0d847d3935f89fae2063c2378b0c` | HEVC 1920x1080 + AAC `jpn` with burned JP-only ASS; delta vs raw = 0.000s |
| `MAEBASHI-E09-PARTIAL-SHOTS` | `MAEBASHI-E09` | `partial_episode_derivative` | — | 1421.103 | directory (manifest indexed) | 41 contact sheets + hardsub JPG frames + `manifest.csv`/`dialogue_index.csv`/`scene_index.csv`; `has_audio=false` |
| `MAEBASHI-E10-RAW-WEBRIP` | `MAEBASHI-E10` | Primary WebRip MKV | 600,944,790 | 1421.010 | `26e76c0b41cc1ddc4bbafe6d6d8a4c80f76eb6e739ba8d1e9d29255149b64110` | HEVC 10-bit 1920x1080 24000/1001fps; AAC 44.1kHz 2ch `jpn`; embedded ASS `JPSC`/`JPTC` (`Nekomoe kissaten&LoliHouse`) |
| `MAEBASHI-E10-JP-ASS` | `MAEBASHI-E10` | `subtitle_derivative` (JP-only ASS) | 49,583 | n/a | `fb4b5a2c1e3c78374d87e8734f8e64a3559319d653564c5d04c902917d8d15f3` | 508 Dialogue lines; styles: `Dial_JP, IN_JP_EP10, OP_JP`; filtered from `JPSC` stream #2 |
| `MAEBASHI-E10-HARDSUB` | `MAEBASHI-E10` | JP-hardsub MKV derivative | 646,570,141 | 1421.010 | `0ecfc388df511c87b60b9ab805e652f0ad833207d6c5669cc8f106788cc324b7` | HEVC 1920x1080 + AAC `jpn` with burned JP-only ASS; delta vs raw = 0.000s |
| `MAEBASHI-E10-PARTIAL-SHOTS` | `MAEBASHI-E10` | `partial_episode_derivative` | — | 1421.010 | directory (manifest indexed) | 39 contact sheets + hardsub JPG frames + `manifest.csv`/`dialogue_index.csv`/`scene_index.csv`; `has_audio=false` |
| `MAEBASHI-E11-RAW-WEBRIP` | `MAEBASHI-E11` | Primary WebRip MKV | 728,091,721 | 1421.103 | `80e76ba2a3e73b687c08ecd10dd3f9671034eedbe002ad76de56d782909ff5d5` | HEVC 10-bit 1920x1080 24000/1001fps; AAC 44.1kHz 2ch `jpn`; embedded ASS `JPSC`/`JPTC` (`Nekomoe kissaten&LoliHouse`) |
| `MAEBASHI-E11-JP-ASS` | `MAEBASHI-E11` | `subtitle_derivative` (JP-only ASS) | 40,246 | n/a | `a8167e802aac1217e4c78b42333ab36416cccae1bff9e9be9694e9f3281d6464` | 418 Dialogue lines; styles: `Dial_JP, Dial_JP2, ED_JP, IN_JP_EP11, OP_JP`; filtered from `JPSC` stream #2 |
| `MAEBASHI-E11-HARDSUB` | `MAEBASHI-E11` | JP-hardsub MKV derivative | 693,405,615 | 1421.103 | `b533191fff59f9eba1b5b39037179adb9109f9b0f26f37b6a727e05490cd8c16` | HEVC 1920x1080 + AAC `jpn` with burned JP-only ASS; delta vs raw = 0.000s |
| `MAEBASHI-E11-PARTIAL-SHOTS` | `MAEBASHI-E11` | `partial_episode_derivative` | — | 1421.103 | directory (manifest indexed) | 37 contact sheets + hardsub JPG frames + `manifest.csv`/`dialogue_index.csv`/`scene_index.csv`; `has_audio=false` |
| `MAEBASHI-E12-RAW-WEBRIP` | `MAEBASHI-E12` | Primary WebRip MKV | 656,533,379 | 1420.963 | `ae8470e0f6bb6a3b5e355824bdf2e6f623670362adf8f1081ab4dc9850546a20` | HEVC 10-bit 1920x1080 24000/1001fps; AAC 44.1kHz 2ch `jpn`; embedded ASS `JPSC`/`JPTC` (`Nekomoe kissaten&LoliHouse`) |
| `MAEBASHI-E12-JP-ASS` | `MAEBASHI-E12` | `subtitle_derivative` (JP-only ASS) | 48,361 | n/a | `e7338b1e74ae874e03317e57f3f686d1b34a8c235040a6d969518035e1196c04` | 482 Dialogue lines; styles: `Dial_JP, Dial_JP2, ED_JP, IN_JP_EP12`; filtered from `JPSC` stream #2 |
| `MAEBASHI-E12-HARDSUB` | `MAEBASHI-E12` | JP-hardsub MKV derivative | 674,368,192 | 1420.963 | `b40542e915ff8c5084cdc43f66b73eb2157628aab6e1a0fa8ba806b6952dc7f8` | HEVC 1920x1080 + AAC `jpn` with burned JP-only ASS; delta vs raw = 0.000s |
| `MAEBASHI-E12-PARTIAL-SHOTS` | `MAEBASHI-E12` | `partial_episode_derivative` | — | 1420.963 | directory (manifest indexed) | 36 contact sheets + hardsub JPG frames + `manifest.csv`/`dialogue_index.csv`/`scene_index.csv`; `has_audio=false` |

## Source-lock and evidence-use rules

1. Preserve the original source identity and connect every derivative to its parent. Verify unit and edition rather than inferring them from a filename.
2. Confirm all required episode segments and Japanese audio are present. Treat a missing tail, muted interval, subtitle mismatch, or silent track substitution as an anomaly.
3. Calibrate clocks before comparing exact locators. Technical setup can establish mappings without exposing later scene content to blind workers. Their initial perception probe stays at the permitted entering frontier; content-bearing middle/end anchors are verified after their first ordered inspection, or the exposure is recorded and affected prospective captures lose that status. Keep raw and corrected coordinates when an offset or nonlinear mapping is needed; do not infer frame-level accuracy from coarse alignment.
4. Record the evidence fidelity actually available to each participant in the [AV coverage index](../07%20Audits%20and%20Manifests/MAEBASHI_AV_COVERAGE_AND_RECONCILIATION_INDEX.md). An encode's frame rate is not the model's effective visual sampling rate.
5. Resolve any source issue that prevents the assigned claim or disclose a bounded unavailable channel. A required material channel cannot be silently downgraded to optional.
6. Activate narrative work only under the current map's actual run authorization and OPEN lock. Verifying an inventory alone authorizes no reading.

Source locking may proceed per episode when the authorized run permits it; later units need not be uploaded into an earlier reader's context. The full run cannot be called complete until every required unit and channel has a recoverable inspection record.

## V1 comparison corpus

At reconciliation dispatch, pin the exact Git commit and full V1 file set in the comparison receipt. Include all twelve readings and their appended refinements. The [V1 manifest](../../V1%20Analysis/MANIFEST.md) and map provide retained provenance; original source availability still requires separate verification. The V1 transcript is a recovery source, not a replacement for corrected structured readings.

Keep that comparison receipt, V1 sources, profile excerpts, and audit questions outside the independent workers' packets until the entire independent run freezes. Cross-series comparisons and the completed-series Yuina piece are retrospective V1 derivatives; include them only in the declared audit scope after the corresponding whole-TV evidence boundary exists. Do not admit their other series as new primary evidence.

**Pinned V1 comparison receipt (`MAEBASHI-V2-V1-REC-01` — RELEASED `2026-12-05T22:28:59Z`, RECONCILIATION COMPLETE):**

- **Pinned repository HEAD commit at V1 release:** `175c83c3d6bdafd7f6c1236abee4b4edc2ecdf17` (`PR #811`, exact-head `Repository integration audit` passed `527/527`, Actions run `47577090502`).
- **Pinned `V1 Analysis/` subtree last commit:** `518f14ae4d4bb36c88fbea4cc152f95dc92d1ce9` (`18` untouched V1 files; full SHA-256 baseline receipt recorded in [MAEBASHI_AV_COVERAGE_AND_RECONCILIATION_INDEX.md](../07%20Audits%20and%20Manifests/MAEBASHI_AV_COVERAGE_AND_RECONCILIATION_INDEX.md) §5).
- **Reconciliation coverage & scope boundary:** All `12` V1 episode readings (including every appended audiovisual clip refinement and explicit self-correction pass) plus all `3` completed-series downstream V1 specialist/comparative essays (`MAEBASHI_YUINA_CHARACTER_ROLE_ANALYSIS.md`, `MAEBASHI_CHOCO_KOTONE_COMPARATIVE_ANALYSIS.md`, `MAEBASHI_CROSS_SERIES_INTERACTION_REFERENCE.md`) were audited (`254` material claims total) under `MAEBASHI-V2-V1-REC-01` with 24 targeted clip returns in two Stage B contexts. The E12 lyric observer had seen the subtitle before the clip. All `7` external non-Maebashi anime/game franchises referenced in the V1 comparative essays remain strictly `OUT_OF_SCOPE / NOT_INSPECTED`; no supplemental narrative materials were admitted. All `18` original V1 files and all `26` frozen independent V2 files remain byte-identical and preserved untouched.

## Phase 2 caption and lyric witnesses

The owner supplied a ZIP labelled shincaps AT-X, SHA-256 `3f57a73ab1eaf15217c8151fd473b81f92701ae4becd5a6c855271bf6497d94f`. It contains 4,480 UTF-8 SRT blocks over 12 episodes. The files supply an additional written witness, including speaker names when explicitly marked. The original broadcast stream, styling and upstream caption lineage were unavailable. Some blocks contain multiple speakers. Interpret comparisons using matched cues rather than applying a global shift. Across 1,683 unique dialogue anchors the early/late median offsets (AT-X minus WebRip) were +32.32/+42.35 s in E02 and +31.72/+41.69 s in E12. Source intervals in current analytical ledgers use the WebRip clock unless otherwise stated.

| Supplement ID | SRT blocks | Member SHA-256 |
|---|---:|---|
| MAEBASHI-E01-ATX-SRT | 400 | `9ad86ef5dafd3d347319c538c92d5039d757310addd59ab17e41fb7c096f8e85` |
| MAEBASHI-E02-ATX-SRT | 392 | `6a4021834bddbf41f839f774c959b8cc8811d9eb45b66af85c26634ab6005c20` |
| MAEBASHI-E03-ATX-SRT | 354 | `7bd2d71957a038ead268efe8a506118644ce5721f434416b500fd07b14e22221` |
| MAEBASHI-E04-ATX-SRT | 398 | `e28e2b82c4eb793dece1aa9b0840a3c29a0b29d619bf63381edd786884afc0ca` |
| MAEBASHI-E05-ATX-SRT | 401 | `594a2dcb099ce25c720bb085864eba6cb02f49e7b17e1fee10131eb798f930e2` |
| MAEBASHI-E06-ATX-SRT | 381 | `e7e07da58a1ab49796ae2f9d74d64ea0fa2113b2d7433776bd7ca8492c3bbf89` |
| MAEBASHI-E07-ATX-SRT | 353 | `e0826472547d06026a1c28e756ea76d8a8aac30277cba3329194f681fafe7e32` |
| MAEBASHI-E08-ATX-SRT | 354 | `50d3fe7812fb2740399c0fc0e693d49267dc9899d3372eac9e59eae1418e8f86` |
| MAEBASHI-E09-ATX-SRT | 359 | `517bcd7bca456964d2dbfa87c2fbdf0fdc5ed437609be336f28d89adce85038a` |
| MAEBASHI-E10-ATX-SRT | 371 | `40f3392c004b2e6d9a685e635e29473069c74f60eae18070fbfb6f2780893cae` |
| MAEBASHI-E11-ATX-SRT | 329 | `3be73d98b451498c19421fc30e5e607a43240e183351988b86fec3fa8f4da851` |
| MAEBASHI-E12-ATX-SRT | 388 | `ec2af45386582b891083c448f24957244af15e44da18657bbc72e22a109f1e2f` |

The owner’s two E02 captioned stills and same-line pitch and timbre comparison, E06/E08 observations, E08 captioned still and two public insert-song lyric references are attributed individually in the [Phase 2 correction record](../07%20Audits%20and%20Manifests/Reconciliation/MAEBASHI_V2_PHASE2_CORRECTION_RECORD.md). The songs and captions serve the already admitted E01–E12 narrative boundary.

## Maintenance

The source coordinator owns this manifest; a designated integrator records accepted inspection links. Preserve old source-object records when a better witness arrives, and state which claims require rechecking. Use the [anomaly ledger](MAEBASHI_SOURCE_ANOMALY_LEDGER.md) for defects and the central claim ledger for interpretive consequences. The manifest never substitutes for the current map or a per-worker inspection receipt.
