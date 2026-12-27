---
title: Road to the Top source inventory and provenance
artifact_id: UM_RTTT_SOURCE_INVENTORY
artifact_type: source_inventory
series: uma-musume
installment: road-to-the-top
generation: V1
version: "2.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
source_boundary: "Blu-ray theatrical film UM-RTTT-2024-FILM-BD-W01 admitted as sole primary narrative corpus ([0, 5948485) ms); cross-model reconciled and blind-verified"
created: 2026-11-22
last_updated: 2026-12-04
---

# Source inventory and provenance

The owner-designated Blu-ray theatrical witness `UM-RTTT-2024-FILM-BD-W01` is the **sole admitted primary narrative corpus**, represented by one source unit, `RTTT_FILM_BD`. Its file bytes (`4,834,160,408` bytes), SHA-256 (`6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f`), streams (`video=0`, `audio=1`, `subtitle=2`), lossless FLAC derivative (`movie.complete-audio.flac`, `1,033,997,166` bytes, SHA-256 `1b7f2c48426b24e5ce352202b9179b07ff9604ab0e970b556ea99640b8c73b57`, decoded native stereo 48 kHz 24-bit PCM SHA-256 `7febfb989f9016b5541785140ae1a56ce4e857a3c33e4c275b45bc8639ccc699`), original PGS bitmap derivative (`movie.ja.original.sup`, `187,009,920` bytes, SHA-256 `d609105bff6530a7c580911f240e52f3e5445a5cc44234f4f2748bb947a04630`), and complete packet-clock extent `[0, 5948485)` ms were re-verified on 2026-12-04 and admitted through cross-model reconciliation ([Cross-Model Reconciliation Record](../05_Run_State/UM_RTTT_CROSS_MODEL_RECONCILIATION_RECORD.md)). Official distributor master byte equivalence remains unverified. See the [machine manifest](UM_RTTT_SOURCE_MANIFEST.json), [production references](UM_RTTT_PRODUCTION_METADATA.md), [AV workflow](UM_RTTT_AV_WORKFLOW.md), [film run plan](../05_Run_State/UM_RTTT_FILM_RUN_PLAN.md), [independent-team contract](../00_Method/UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md), and [current state](../../../CURRENT_STATE_AND_CORPUS_MAP.md).

The eight 2023 episodic witness records below preserve the 2026-11-22 bootstrap: two candidate sets covering E01–E04, four content-confirmed W01 identities and their full-decode results, and eight bounded-decode results. **Their current availability is unconfirmed; none is admitted or required for film completion.** Historical successful checks do not assert that those files remain locally available. Comparative edition analysis is outside the authorized operation.

Operational evidence veto: this inventory is production/technical metadata, not literary evidence. Decode success, extraction availability and title-card scouting cannot support a narrative interpretation or advance narrative exposure/analysis high-water marks.

## Current film witness and Japanese evidence route

| Field | Verified state or precise limitation |
|---|---|
| Witness / source unit | `UM-RTTT-2024-FILM-BD-W01` / `RTTT_FILM_BD` |
| Edition binding | Owner-designated theatrical Blu-ray edition, supplier-labelled VCB-Studio Main10 1080p x265/FLAC encode; exact official-disc/master byte identity and acquisition history remain unverified |
| File | Matroska, 4,834,160,408 bytes; SHA-256 `6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f` |
| Continuous film clock | Container `[00:00:00.000,01:39:08.485)`; no episode-clock offsets or episodic timestamp substitution |
| Video stream 0 | HEVC Main10, 1920×1080, `yuv420p10le`, declared `24000/1001` fps; original time base `1/1000`, start PTS 0 |
| Audio stream 1 | FLAC, Japanese `jpn` tag, Main Audio, 48,000 Hz, stereo, 24-bit; original time base `1/1000`, start PTS 0 |
| Subtitle stream 2 | Japanese `jpn`-tagged original PGS; bitmap source, not a searchable text stream |
| Full packet scan | 142,621 video, 69,709 audio and 10,042 PGS packets; exit 0, no probe errors; video first/last PTS 0/5,948,442 ms, audio 0/5,948,416 ms; final packet extents 5,948,483 ms video and 5,948,485 ms audio |
| Mechanical completeness | Complete video/audio decode passed with exit 0 and empty error output; packet counts match container tags and reach the container tail. These checks do not prove editorial completeness against an official master |
| Production identity | A sparse opening-credit sample in the requested 170–175 s region displays the work logo `ウマ娘 プリティーダービー ROAD TO THE TOP`; an ending-credit frame requested at 5,900 s visibly references `ウマ娘 プリティーダービー`. Exact selected frame PTS was not measured; these are identity/navigation locators |
| Complete audio derivative | Existing `movie.complete-audio.flac` and source audio stream 1 produce identical full native stereo48kHz24bit decoded PCM SHA-256 `7febfb989f9016b5541785140ae1a56ce4e857a3c33e4c275b45bc8639ccc699`; sample correspondence is mechanical, not listening |
| Original Japanese PGS derivative | `movie.ja.original.sup`, 187,009,920 bytes, SHA-256 `d609105bff6530a7c580911f240e52f3e5445a5cc44234f4f2748bb947a04630`; fresh source-stream copy hash matches the existing derivative |
| Searchable Japanese text | `movie.ja.hybrid.ass`, SHA-256 `5cb961851bae15e6b95b81f958e19fa8e7cc5300247e630663dfb3e2d2e798ef`; `movie.ja.hybrid.srt`, SHA-256 `d31faf40f738bd00cb7bc1b5e1d0e2f7cd878c1947bc475003210d123f7bec88`; both hashes independently checked |
| Text authority and reliability | 1,664 coalesced film-PGS captions are reported by existing technical audit. Hybrid text is machine-derived, with earlier episodic text among its reconstruction aids; it is not an independently authenticated film transcript. Verify consequential wording against the film PGS bitmap and/or adequate Japanese listening; do not admit episodic narrative evidence through a reconstruction aid |
| Synchronization | Three dispersed original PGS/source-overlay anchors and sample-exact native audio clip maps verified in the [activation receipt](../05_Run_State/UM_RTTT_FILM_READINESS_ACTIVATION.md). PGS recorded-coordinate residual is 0 ms at those anchors; Japanese ASR corroborates wording within enclosing windows. Spoken onset, perceptual AV latency and universal subtitle accuracy remain unmeasured |
| Actual perception & admission | **ADMITTED_RECONCILED (2026-12-04):** Full-film `[0, 5948485)` ms cross-model reconciliation completed over both frozen pre-reconciliation packages (`07_Pre_Reconciliation/codex/` and `gemini/`), adjudicated via verified `CONTINUOUS_AV` (`1.0 fps` + stereo audio), zero-shift `4–24 fps` native 1080p strips, native Stream 2 PGS bitmap checks, full-film 24-bit lossless FLAC DSP, and 5 audited 10-bit BT.709->16-bit sRGB colorimetry frames (see [Cross-Model Reconciliation Record](../05_Run_State/UM_RTTT_CROSS_MODEL_RECONCILIATION_RECORD.md)) |

The PGS packet tail is 5,939,183 ms; subtitle silence before the media tail is not missing film footage. Video packet durations are millisecond-quantized, so the 5,948,483 ms packet extent and the video tag `01:39:08.484` do not justify sample-exact AV ordering. Use original PTS and suitable measurements for fine timing. A source-aware reading must inspect the opening, ending and complete intervening content before claiming substantive film coverage or editorial completeness.

The existing external package contains raw frames, contact sheets, complete Japanese FLAC, PGS bitmap material and provenance. Its structural audit and prior machine outputs establish no present analyst's perception. Prior model interpretations and dialogue transcripts are not independent observations by this crew. The current authorization permits optional OpenAI audio-model use; the located file-transcription harness supplies uncertain text only and cannot certify musical listening or synchronized AV. The canonical toolkit gpt-audio-1.5 synthetic probe returned transport success but failed overall qualification (19/24; signal presence 12/12, pitch 7/12). It establishes no Japanese, musical or performed-voice qualification. The synthetic probe used no film media. Subsequent bounded Japanese QA used four source-audio transcription calls, separately recorded; it does not qualify performance/music. Each later call and capability qualification needs its own retained receipt.

The technical participant viewed 10 sparse samples within the opening 300 s, 16 sparse opening-credit samples within 170–250 s, and one ending-credit frame requested at 5,900 s. The participant also read short machine-transcript/alignment snippets in a technical pilot report. These exposures are disclosed; this participant must not be represented as a wholly unexposed prospective reader. No narrative interpretation was formed or recorded, and no Gemini findings were consulted.

## Historical bootstrap discovery scope and privacy

The configured anime extraction corpus manifest, title directories and filename inventory were checked. That manifest contained sixteen registered titles and 185 items; RTTT was absent and had no prepared title bundle. The local raw anime library filename search located two four-episode sets. A bounded analysis-workspace filename search found no RTTT study; two unrelated AV toolkit subpaths were inaccessible, so this is not a whole-disk absence claim. Source-directory enumeration found no external subtitle sidecars. No matching theatrical re-edit video was located by the bounded raw-library filename search.

Private paths, supplier filenames, command arguments, raw probe reports and tiny technical/identity assets remain in the authorized external AV workspace. Public Git carries portable witness IDs and hashes. On the workstation, the retained `PRIVATE_SOURCE_RECEIPT.json` binds each ID to its actual local source. The resumption checkpoint identifies its private location for the owner; this document deliberately contains no machine-specific source path.

## Historical witnesses and present version boundary

- `UM-RTTT-2023-ONA-E01-W01` through `E04-W01`: preferred technical candidates, supplier-labelled AMZN WEB-DL. Their embedded title cards confirm four separately numbered RTTT episodes. Container creation tags are in April–May 2023; these tags are supporting metadata, not trusted publication dates. Exact distributor/master and acquisition history remain unknown.
- `UM-RTTT-2023-ONA-E01-W02` through `E04-W02`: alternate supplier-labelled H264-AAC candidates. File availability, hashes and stream decoding were inspected; content/edition correspondence and actual spoken language were not. Do not borrow W01 timestamps or language verification for W02.
- `UM-RTTT-2024-FILM-BD-W01`: the current sole intended corpus under the 2026-12-04 owner revision. The bootstrap search had found no theatrical video; that historical absence is superseded by the supplied film binding above. Do not map episodic timestamps onto the film.
- Other franchise productions and historical racing records remain external context until separately scoped. Their presence elsewhere in the library does not admit them.

W01 is a disclosed, content-confirmed episodic witness; analysis does not require proof of byte identity with an official distributor master. Opening/end sampling plus full technical decode supports readiness but is not a frame-complete editorial-completeness comparison. Any missing or altered narrative content discovered during full inspection becomes a localized source issue.

## Historical episodic witness inventory

Durations are container durations, not asserted narrative running times. Bytes and SHA-256 were calculated from the actual existing files on 2026-11-22. The eight rows remain historical provenance; current file availability was not rechecked and none is admitted for the film operation.

| Source ID | Bytes | Duration seconds | SHA-256 |
|---|---:|---:|---|
| `UM-RTTT-2023-ONA-E01-W01` | 1065946485 | 1462.496 | `270ae37dcb332fe998b2993b0a3aa45badf45da6316a4fd70f562c33837d92d9` |
| `UM-RTTT-2023-ONA-E01-W02` | 246224263 | 1462.509 | `87ba7673d9efbc709e81f231d103f1fe465bec0ea801be740f1b88ebe1daecbd` |
| `UM-RTTT-2023-ONA-E02-W01` | 1170939665 | 1552.448 | `dbcad37a2a47ecce7dae4784927e4aaef71d7f00a0735d0a629d294f2ce3117d` |
| `UM-RTTT-2023-ONA-E02-W02` | 288213971 | 1552.486 | `e841257595861a1d304239ebeea9ff646a86bbdb645dbbb803d2c07b82eb050d` |
| `UM-RTTT-2023-ONA-E03-W01` | 962068395 | 1462.496 | `e74b86dbacba9995a7251366464a31994fb26ed6d24937736d7eab915d9abf78` |
| `UM-RTTT-2023-ONA-E03-W02` | 209587483 | 1462.509 | `9ce57eb5bc18f05463bfbfbed9c50d45947f863b6f321755ec23efc671a45a18` |
| `UM-RTTT-2023-ONA-E04-W01` | 1309161536 | 1638.464 | `db2927197e20feaf621fc5f1a3a31bb883ff88daf92f44c5726dc9cbbda5fcf6` |
| `UM-RTTT-2023-ONA-E04-W02` | 343252749 | 1638.493 | `2861b7687f7a9c941f9ef81c934bf06b909c99ee23befbcc0ce7e21eaa5365ba` |

## Historical episodic tracks, languages and text availability

Both sets use Matroska, video stream **0**, H.264, 1920×1080, yuv420p, declared 24000/1001 fps, video start 0.000 s; no chapters were reported. Each has one stereo audio stream **1** and four embedded SubRip text streams. All subtitle streams were successfully decoded to an in-memory SRT stream for technical counting/hashing; full wording was neither reviewed nor retained by that check.

| Set | Audio stream 1 | Embedded text streams, global indices | Japanese recovery status |
|---|---|---|---|
| W01 | E-AC3, 48,000 Hz, stereo, 224 kb/s, `jpn` tag | 2 English (`eng`); 3 Chinese Simplified (`chi`, titled); 4 Chinese Traditional (`chi`, titled); 5 Korean (`kor`) | Japanese tag and successful PCM extraction verified; intelligibility/wording still requires actual listening. No Japanese subtitle track located |
| W02 | AAC LC, 44,100 Hz, stereo, `zho` tag | 2 and 3 `zho` (variants untitled); 4 English (`eng`); 5 Korean (`kor`) | Actual spoken language unverified; do not reinterpret a conflicting tag as Japanese. No Japanese text track located |

Language tags are container assertions. Neither English subtitles nor another translation can independently establish exact Japanese wording. Missing Japanese captions do not require a full transcript before any analysis: a verified Japanese listening route can supply brief, source-timed quotations with translation notes. ASR may assist navigation, with uncertainty and original audio retained.

## Historical episodic production identity checks actually performed

The source-discovery agent viewed sparse first-five-minute and ending contact sheets and then clean full-resolution episode-title frames for W01. The work logo read `ウマ娘 プリティーダービー ROAD TO THE TOP`; ending samples showed production credits. The following requested source seek positions yielded visible Japanese identifiers. Exact selected frame PTS was not measured; these are navigation locators, not fine timing measurements.

| Witness | Requested source position | Visible title |
|---|---:|---|
| E01-W01 | 00:03:35.000 | 第1話 夢のはじまり |
| E02-W01 | 00:03:02.000 | 第2話 栄光の舞台 |
| E03-W01 | 00:03:02.000 | 第3話 走る理由 |
| E04-W01 | 00:03:15.000 | 第4話 想いはひとつ |

These are production identity observations only. Sparse imagery across E01–E04 exposed the source-discovery agent to later-unit pictures; that agent must not later be described as an unexposed prospective reader. No dialogue, motive, race result, motion, performance, music or narrative interpretation was recorded from those samples.

## Historical episodic technical checks and capability limits

For every witness: FFprobe metadata; SHA-256; five seconds of video/audio decode at source 10 s, midpoint, and six seconds before container end; one 96×54 frame at 10 s; one second of native-rate stereo PCM at 10 s; and decoding/counting all four embedded subtitle tracks. Every executed command passed. W01 additionally passed complete video/audio decode using FFmpeg `-xerror`, exit 0 and empty error output. Complete W02 decode was not run. These checks are nondestructive to source files.

FFmpeg and FFprobe 8.1.1 were executed. The existing AV Evidence Toolkit 1.6.0a3 launcher/probe help and `doctor` ran; prerequisites were available. Doctor reported audio/motion/image perception `NOT_VERIFIED`, which accurately does not certify this model's perception. This session inspected still images for identity only; it did not listen or perceive continuous AV.

The default Python lacks faster-whisper. A pre-existing dedicated local runtime successfully resolved/imported faster-whisper 1.2.1, ctranslate2 4.9.0 and av 16.1.0; its cached large-v3 model file exists. No RTTT ASR inference, quality validation, model installation, upload or hosted expenditure occurred. Existing title-specific ASR scripts contain hardcoded neighboring-title paths and are references, not safe RTTT launch commands.

## Historical Phase A admission actions (resolved by 2026-12-04 canonical reconciliation)

*(The table below preserves the Phase A readiness baseline recorded before cross-model reconciliation; the accompanying [machine manifest](UM_RTTT_SOURCE_MANIFEST.json) likewise retains its v1.1 Phase A baseline snapshot. All AV perception, Japanese listening, and canonical film-admission gates below were subsequently resolved on 2026-12-04 via verified `CONTINUOUS_AV`, blind high-fps native 1080p/PGS inspection, 24-bit FLAC DSP, and 16-bit colorimetry as recorded above and in [UM_RTTT_CROSS_MODEL_RECONCILIATION_RECORD.md](../05_Run_State/UM_RTTT_CROSS_MODEL_RECONCILIATION_RECORD.md).)*

| Requirement | Historical Phase A baseline | Concrete resolution / reconciled state |
|---|---|---|
| Film identity and edition | Owner/supplier-designated Blu-ray theatrical witness; exact official master unverified | Preserved disclosed film binding and production-identity receipt; official-master byte equivalence remains unverified |
| Technical availability | Current film file, hash, streams and packet extents verified | Re-verified 2026-12-04; preserved video 0/audio 1/PGS 2 mapping (`[0, 5948485)` ms) |
| Exact distributor master and editorial completeness | No official-master comparison | Limitation preserved permanently; no official-master byte claim made |
| Japanese dialogue reliability | Phase A baseline: original PGS glyph/source route verified at selected anchors with bounded ASR corroboration; no Phase A analyst listening | **Resolved 2026-12-04:** Direct Japanese audio listening + native Stream 2 PGS verification executed across all contested cues (`OBS0014`, `032`, `056`, `068`, `076`, `083`) |
| Subtitle/AV clock alignment | Phase A baseline: dispersed native PGS/source-frame anchors and exact audio sample maps verified; speech latency unmeasured | **Resolved 2026-12-04:** Zero-shift `-copyts` `4–24 fps` native 1080p strips and `20 ms` FLAC RMS checks adjudicated all load-bearing sync windows |
| Codex Phase A AV route | Historical Codex Phase A baseline: continuous AV UNAVAILABLE; native audio music/delivery transport EXPERIMENTAL/UNQUALIFIED | **Resolved 2026-12-04:** Reconciled across Gemini's synchronized continuous AV and fresh blind Phase II `CONTINUOUS_AV` + FLAC DSP verification |
| Run authorization and sequential lock | Phase A baseline: film operation authorized; architecture integration and actual execution prerequisites governed | **Resolved 2026-12-04:** Both independent packages integrated on `main` (`95fd31ad`, `e308fc75`) and canonically reconciled (`committed_high_water_mark: RTTT_FILM_BD`) |

The original episodic release is not a film-completion prerequisite. No comparative edition analysis or replacement acquisition is authorized by this source revision. A complete transcript or full-film upload is not an automatic gate; route each claim through evidence the analyst can actually inspect.

## Retained receipts

- `PRIVATE_SOURCE_RECEIPT.json` SHA-256 `d5ef2b2bd464f78bebc5bef72f284c52b2fa100a4b3d330b92f3fdb460a0f41d`: actual paths, original hashes, probes, decode/extraction results.
- `PRIVATE_SOURCE_SUPPLEMENT.json` SHA-256 `8a95a529a24817c9ed39101f7efe960c03d9287c982dd7b73204d89d58b9a725`: viewed title-card identities, subtitle technical extraction, observed runtime availability and exposure declaration.

Raw sources, copyrighted subtitles, frames and audio stay external. Later source changes get a new witness ID and receipt; never overwrite an earlier binding. A future 2023/2024 comparison requires separate admitted witnesses and an explicit interval crosswalk, not a numbering assumption.

The film technical receipt `rttt-source-verification-20261204.json`, SHA-256 `e4076cf710b91b956da95a3f05462be93e80db904fff71ed754dcd022262ee00`, records the new private binding, fresh checks and limited scouting exposure separately. The two bootstrap receipts above and the eight historical per-source records remain preserved. Technical receipts and source-language material remain external to public Git.
