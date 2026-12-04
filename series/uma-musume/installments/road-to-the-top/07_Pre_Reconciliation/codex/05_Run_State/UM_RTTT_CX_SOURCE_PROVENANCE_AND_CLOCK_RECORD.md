---
title: "ROAD TO THE TOP - Codex source, provenance and clock record"
artifact_id: UM_RTTT_CX_SOURCE_PROVENANCE_AND_CLOCK_RECORD
artifact_type: source_provenance_and_clock_record
series: uma-musume
installment: road-to-the-top
generation: V1
version: "1.0"
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
source_boundary: "RTTT_FILM_BD; technical provenance and inspection coverage only"
created: 2026-12-04
team_owner: codex
analytical_basis_commit: d0a35726dd0662b13cb68d8efc002166bec87afd
---

# Source, provenance and clock record

This neutral operational record makes no narrative, character, race, musical or performance finding. The common integrated basis is `d0a35726dd0662b13cb68d8efc002166bec87afd`; main exact-head audit `47283654381` succeeded before source release. See the [checkpoint](UM_RTTT_CX_READING_CHECKPOINT.md), [coverage matrix](UM_RTTT_CX_EVIDENCE_CHANNEL_COVERAGE.md) and [participant/freeze inventory](UM_RTTT_CX_PARTICIPANT_EXPOSURE_AND_OBSERVATION_FREEZE_MANIFEST.json). Shared project state and accepted high-water are unchanged.

## Witness and technical extent

| Field | Bound fact and limit |
| --- | --- |
| Source unit / witness | `RTTT_FILM_BD` / `UM-RTTT-2024-FILM-BD-W01`; complete supplied Blu-ray theatrical film |
| Bytes / SHA-256 | 4,834,160,408 / `6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f` |
| Edition | Owner-designated theatrical Blu-ray witness; supplier-labelled Main10 1080p x265/FLAC; bounded work-logo and end-credit identity checks. Official-master authentication and comparative editorial completeness remain unverified |
| Container | Matroska, 5,948.485 seconds; continuous source clock `[0,5948485)` ms; no episode offsets |
| Video 0 | HEVC Main10, 1920x1080, `yuv420p10le`, declared `24000/1001` fps, time base `1/1000`, start PTS 0 |
| Audio 1 | Main Japanese-tagged FLAC, stereo 48,000 Hz, 24-bit, time base `1/1000`, start PTS 0; tags/decoding do not establish an analyst's hearing |
| Subtitle 2 | Original Japanese-tagged PGS bitmap stream; searchable text is a derivative |
| Mechanical verification | Fresh source hash, full video/audio decode and packet scan passed in neutral preparation; compilation now verifies receipts rather than repeating source inspection |
| Frame clock | All 142,621 decoded frames indexed, original PTS complete/strictly increasing; last PTS 5,948,442 ms, quantized duration 41 ms, recorded extent 5,948,483 ms |
| Packet/media tail | Video 142,621 packets, last PTS 5,948,442 ms and recorded end 5,948,483 ms; audio 69,709 packets, last PTS 5,948,416 ms and recorded end 5,948,485 ms; PGS 10,042 packets, last event 5,939,183 ms |

The 2-ms recorded video/container difference is a quantization distinction, not asserted unseen narrative duration or sample-exact AV ordering. Historical episodic records are not current admitted witnesses or completion prerequisites. Private paths, source media, full language derivatives, frame arrays, caches and raw API outputs remain external.

## Original Japanese and lexical derivatives

The film PGS and original audio are the primary Japanese witnesses. `movie.ja.original.sup` is 187,009,920 bytes, SHA-256 `d609105bff6530a7c580911f240e52f3e5445a5cc44234f4f2748bb947a04630`; fresh source-stream copy matched. Complete native stereo 24-bit decoded PCM from the FLAC derivative matched source audio, SHA-256 `7febfb989f9016b5541785140ae1a56ce4e857a3c33e4c275b45bc8639ccc699`. Identity is not perception.

The independent lexical-only reading projection supplies all 1,664 timed cues from 1,502 local `manga-ocr` cache records. All cache image hashes matched original PGS crops. Projection: 974,091 bytes, SHA-256 `48ab87f073caa5164730c14b5db5a86196200d91f3a064c582f41fc45b2c2f1a`; receipt `15048eb852f10b91c82a011da0c1b5d760184fbba1137514653464fb19e2fb64`; dispatch `bb736c31f79bd0b15ed428ad6f34214641e4a479f699e5d260ba60ae429f714b`. It excludes ASR/reference/vision reconciliation, inferred speakers, scene descriptions, style labels and interpretation fields. Projection construction made no API call. Status remains `MACHINE_OCR_UNVERIFIED`: lineage does not certify lexical accuracy, speaker attribution or spoken-word equivalence. Consequential wording requires actual film PGS glyph checking or an adequately verified language route.

Earlier hybrid ASS/SRT is separate machine reconstruction with episodic-text aids, not the independently read lexical authority. Recorded hashes are `5cb961851bae15e6b95b81f958e19fa8e7cc5300247e630663dfb3e2d2e798ef` (ASS) and `d31faf40f738bd00cb7bc1b5e1d0e2f7cd878c1947bc475003210d123f7bec88` (SRT). Their existence admits no episodic narrative material. No complete subtitle/transcript payload is reproduced here.

## Source clock and precision

Use original integer PTS and `HH:MM:SS.mmm`, with half-open intervals. Never reset at checkpoints or divide frame number by 24 for exact time. The canonical toolkit refused automatic high-depth processing; its guard/refusal remains intact. Direct metadata-only FFprobe fallback indexed all 142,621 frames, rendered no pixels, and claims no toolkit verification/cache compatibility.

All 3,390 declared retained ordinals resolve, with requested-coordinate differences -21 to +21 ms. Original-PTS CSV SHA-256 is `c2f8de1532b0acfac829cc5b79e03d366c1585466fde88e4127e9c71cb40e1b2`; additive map `ad8b4be49e9539d48665907b6bb5ecdfe1f3decee6a24b637d19605be863fb12`. This associates a declared ordinal with measured PTS; it does not establish JPEG pixel identity or faithful color. Existing picture coordinates remain requested/nominal unless an additive source-bound receipt establishes more.

Phase A PGS/navigation anchors cover 50.008-54.638, 3000.080-3003.667 and 5200.737-5203.031 seconds, rendered over source frames at PTS 51.009, 3001.040 and 5201.530 seconds. Original SUP/recorded PGS display-clear residual is 0 ms at selected anchors. Bounded Japanese ASR corroborates wording inside enclosing clips, not exact spoken onset or perceptual subtitle/AV latency. Four uploaded clips match source-matched native FLAC sample-for-sample; actual start offsets from requested starts are -0.166667, +0.500000, +0.833333 and +0.166667 ms. Additive maps preserve original approximate harness metadata.

An initial late chant was omitted by ASR while PGS overlay/timing matched; no clock shift is inferred. An alternate spoken anchor succeeded. The formatting addendum corrects ASS line-break-normalization diagnostics without rewriting original output. Selected success does not certify a verbatim full-film transcript, global semantic drift, or +/-0.5-second perceptual synchronization.

## Sampling, color and final stills

The dispatch has 170 overview sheets / 3,390 retained pictures, maximum sampling gap 8.258 seconds, 171 gaps over five seconds and none over ten. This is sparse sampling, not full-frame perception. Source tags are limited-range BT.709 space/transfer/primaries; high depth does not imply HDR. Existing JPEG color/pixel fidelity is not globally qualified. Fine color, cuts, movement and gaze paths require appropriate source diagnostics or measurements.

Four final 1920x1080 PNGs used explicit direct-FFmpeg conversion while preserving the toolkit guard: limited-range BT.709 input, stated ideal display-referred BT.1886 interpretation and full-range 16-bit sRGB output, bilinear chroma reconstruction, no HDR tone mapping. Thirty synthetic gray/color fixtures matched documented rounded 16-bit transform arithmetic, and decoded PNG pixels matched the source-converted RGB split. This qualifies that declared transform, not actual mastering-display authentication, subjective display calibration or continuous viewing; out-of-gamut/range clipping remains bounded.

Tail PTS: 5,943,020, 5,945,022, 5,947,024 and 5,948,442 ms. Receipt SHA-256 `50e4131bd52ae4e2cf786c14746bed2ea320381471b19166bb57f90cce618dc2`. Its generation-time `not perceived` fields concern the technical generator; principal capture 0017 later records inspecting those four stills. Preserve both histories. Four stills do not establish motion or sound.

## Capability boundary

At their original observation freezes, P/L/V/R report zero source-audio perception and zero synchronized continuous-AV perception. Supported routes are machine-text navigation, selected original PGS glyph inspection, actual still-image inspection and bounded picture/text assembly. Participant counts are not interchangeable channel coverage.

Owner OpenAI API spending authority has no ceiling. Phase A native-audio qualification failed overall: 19/24 synthetic cases, presence 12/12 and pitch 7/12. Three native `MUSIC_STRUCTURE`, `SPEECH_DELIVERY`, `PERFORMANCE_MUSIC` one-second-tone smoke calls passed plumbing and abstained. They establish no Japanese/music/acting qualification. The observer remains `EXPERIMENTAL/UNQUALIFIED`; auditory content inspection is `UNVERIFIED`, continuous AV `UNAVAILABLE` in the Codex preparation runtime. Other crews verify their own routes.

Four separate film-audio transcription requests provided bounded Japanese QA, not direct analyst hearing, vocal/music evidence or speaker authentication. Historical calculated native-audio cost is $0.0309975; separate transcription estimate $0.003525. These are retained usage estimates, not current prices, invoices or spending caps. Raw responses/journals remain external. Compiling this record added no source-media inspection, API call or Git operation.

Required motion, temporal editing, music, voice/performance, sound perspective and image-music questions remain open for claim-appropriate verification. Supported findings survive with limits. This record does not certify internal reconciliation, final package freeze, publication or canonical acceptance.

## Retained neutral receipts

Portable routes below are relative to the unified AV workspace; payloads remain external:

- `validation/20261204-rttt-film-source-verification/original-pts-frame-index-metadata-only/original-pts-index-receipt.json`: 8,009 bytes; SHA-256 `6a1539cb2393b3d94e52527d73237cd6243855475b976a237fc00848d0eae22e`.
- `validation/20261204-rttt-film-source-verification/literal-pgs-text-projection/projection-receipt.json`: 868 bytes; SHA-256 `15048eb852f10b91c82a011da0c1b5d760184fbba1137514653464fb19e2fb64`.
- `validation/20261204-rttt-film-source-verification/tail-stills-color-managed-v1/tail-stills-receipt.json`: 13,712 bytes; SHA-256 `50e4131bd52ae4e2cf786c14746bed2ea320381471b19166bb57f90cce618dc2`.
- `validation/20261204-rttt-film-source-verification/japanese-clock-anchors/japanese-clock-anchor-qa-receipt.json`: 20,629 bytes; SHA-256 `58547b768a67ac6221d40bf6729150e264ebb56a4544356f487184ae7c121ca0`.
- `validation/20261204-rttt-film-source-verification/japanese-clock-anchors/japanese-clock-anchor-qa-formatting-addendum.json`: 2,271 bytes; SHA-256 `25725abd07f54f4d25508d8dd2ab3f9b1f8bae3d5af0e36845255e74430eaa08`.

Private source-binding receipt `rttt-source-verification-20261204.json` remains external, SHA-256 `e4076cf710b91b956da95a3f05462be93e80db904fff71ed754dcd022262ee00`. Task-route assessment `validation/20261204-rttt-audio-capability/music-voice-route-assessment.json` has SHA-256 `11ada90539e025d1b0d96ab1a710f1f429084eea4845192d7640c6038b0e638c`.
