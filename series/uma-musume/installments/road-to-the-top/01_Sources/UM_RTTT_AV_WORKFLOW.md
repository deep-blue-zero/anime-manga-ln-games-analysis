---
title: Road to the Top bounded audiovisual workflow
artifact_id: UM_RTTT_AV_WORKFLOW
artifact_type: av_readiness_workflow
series: uma-musume
installment: road-to-the-top
generation: V1
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
source_boundary: "Sole intended Blu-ray theatrical film; technical preparation and capability accounting only"
created: 2026-11-22
last_updated: 2026-12-04
---

# Bounded audiovisual workflow

This V1.1 workflow prepares evidence from the sole intended Blu-ray theatrical witness `UM-RTTT-2024-FILM-BD-W01`, source unit `RTTT_FILM_BD`. The complete film is one substantive unit with chronological sequence checkpoints, not four episode runs. The owner has authorized the film operation; Phase B still requires the integrated architecture and actual prerequisites. Use the [source inventory](UM_RTTT_SOURCE_INVENTORY.md), [method](../00_Method/UM_RTTT_ANALYTICAL_METHOD.md), [synthesis architecture](../00_Method/UM_RTTT_SYNTHESIS_ARCHITECTURE.md), [film run plan](../05_Run_State/UM_RTTT_FILM_RUN_PLAN.md) and [independent-team contract](../00_Method/UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md). The controlling [inspection-lane policy](../../../../../governance/source-policies/MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY.md) separates file decoding from evidence a session actually inspects.

Operational evidence veto: this workflow is not literary evidence. Preparation outputs support only the channels actually inspected; successful execution alone never supports a narrative, motion, vocal or musical claim.

## 1. Bind private source and public identity

On the owner's workstation, set `RTTT_FILM_SOURCE_RECEIPT` to the private film technical receipt and `RTTT_ARTIFACT_ROOT` to an authorized external AV analysis run directory in the unified AV workspace. Preserve the historical bootstrap receipts separately. These variables are operator bindings, not paths to invent or automatically create at repository root.

```powershell
$rtttId = 'UM-RTTT-2024-FILM-BD-W01'
$rtttReceipt = Get-Content -LiteralPath $env:RTTT_FILM_SOURCE_RECEIPT -Raw | ConvertFrom-Json
$rtttWitness = $rtttReceipt.sources | Where-Object { $_.source_id -eq $rtttId }
if (@($rtttWitness).Count -ne 1) { throw 'Expected exactly one source binding' }
$rtttSource = $rtttWitness.private_path
if (-not (Test-Path -LiteralPath $rtttSource -PathType Leaf)) { throw 'Source unavailable' }
if ((Get-FileHash -LiteralPath $rtttSource -Algorithm SHA256).Hash.ToLower() -ne $rtttWitness.sha256) { throw 'Source hash changed' }
$rtttOutput = Join-Path $env:RTTT_ARTIFACT_ROOT $rtttId
New-Item -ItemType Directory -Path $rtttOutput -Force | Out-Null
ffprobe -v error -show_format -show_streams -show_chapters -of json $rtttSource |
  Set-Content -LiteralPath (Join-Path $rtttOutput 'ffprobe.json') -Encoding utf8
```

All source reads are nondestructive. Film global indices are `0:0` video, `0:1` Japanese-tagged main audio and `0:2` Japanese PGS bitmaps. The 2023 episodic stream mappings survive only as historical source records and are not reused for this film. Their current availability is unconfirmed and they are not admitted prerequisites.

## 2. Recover text and lossless working audio

The following direct FFmpeg pattern uses the verified film stream mappings. The film already supplies native FLAC; stream copy preserves its original 48 kHz, stereo, 24-bit audio. The Japanese subtitle stream is PGS and must be retained as bitmaps, rather than relabelled as a source text transcript. Existing external derivatives and their exact hashes are recorded in the inventory; reuse verified ones before creating duplicates. Keep outputs private.

```powershell
ffmpeg -nostdin -v error -i $rtttSource -map 0:2 -c:s copy (Join-Path $rtttOutput 'movie.ja.original.sup')
ffmpeg -nostdin -v error -i $rtttSource -map 0:1 -vn -c:a copy (Join-Path $rtttOutput 'japanese-working.flac')
ffprobe -v error -show_streams -show_format -of json (Join-Path $rtttOutput 'japanese-working.flac')
```

Use new output paths; the commands intentionally do not overwrite existing artifacts. The existing hybrid Japanese ASS/SRT is searchable machine reconstruction, not original text. It uses film PGS packet timing and reconstruction aids that include episodic text; that aid does not admit another edition's narrative. Verify consequential names, wording, register, punctuation and lyrics against the film PGS image and/or a capable source-language audio inspection, retaining alternatives where uncertain. Retain only necessary brief quotations and translations publicly.

OpenAI audio-model calls are explicitly authorized for this film. Authorization alone does not qualify a model's hearing, temporal resolution or musical judgment. The existing extraction file-transcription harness produces uncertain clip text, not performance observations or exact word times. The AV toolkit auditory-observer route requires its own capability/task validation and attribution. Its gpt-audio-1.5 synthetic probe returned transport success but failed overall qualification (19/24; presence 12/12, pitch 7/12), establishing no Japanese/music/performance qualification; the synthetic probe used no film. Four later film-audio transcription calls supplied only bounded language corroboration, as recorded in the readiness activation. In the Codex Phase A preparation runtime, continuous-AV inspection is unavailable/not performed; each other team verifies its own route. Preserve original audio, native clip boundaries, any normalization/resampling/channel transforms, model/configuration, request/usage receipts, observer limitations and independent-review status. Do not reuse prior model conclusions as a fresh specialist's own observation; no earlier text-output or structural-audit success establishes present audio or continuous-AV perception.

The existing generic anime pipeline and AV Evidence Toolkit remain reusable preparation infrastructure. The generic pipeline's broad defaults include softsubs, hardsubs and multiple audio formats; do not launch that batch merely to inspect an MKV. Prefer the demonstrated FFprobe/FFmpeg route, or the existing toolkit `probe INPUT OUTPUT`, for bounded readiness work. Keep new AV run products in the unified AV workspace. No new video-chunking pipeline is required.

## 3. Source clock and synchronization

Use `HH:MM:SS.mmm` on the continuous original film clock `[00:00:00.000,01:39:08.485)`, never wall time, an episode clock or another encode. Video and audio start PTS are 0 and their source time bases are `1/1000`; declared video frame rate is `24000/1001`. The full packet scan reaches the container tail, with 142,621 video and 69,709 audio packets. Millisecond packet quantization is not sample-exact timing, and frame number divided by 24 is not an exact timestamp. Retain original PTS when measuring cuts or sequence order. Evidence IDs include the film edition/witness, team namespace and stable checkpoint/record mapping under the independent-team contract.

Before the film reading, verify one early, one middle and one late anchor against selected audio, video and Japanese PGS/text references. Record for each: source ID/hash, source PTS, audible/visible/text event, subtitle cue clock, measured offset, residual error, operator, route and inspected interval. Common start tags and mechanically matched PGS packets do not prove semantic synchronization. The final Phase A [activation receipt](../05_Run_State/UM_RTTT_FILM_READINESS_ACTIVATION.md) records three source-bound PGS/frame anchors and exact submitted audio sample maps, with bounded Japanese ASR correspondence. It establishes source/navigation lineage, not exact spoken onset or perceptual AV latency; retain those unresolved precision limits. Historical episode-title seek positions are not film locators.

For a bounded extraction from source `[start,end)`, retain source start/end, selected streams, transformation, output hash, source-to-output clock map and adequate surrounding context. If timestamps are reset, explicitly record `source_time = output_time + start` only after checking actual decoded endpoints and a middle anchor. Keyframe seeking or stream copy can start before the requested point; never infer an exact map from the command alone. Ordinary navigation may use ±0.5 s only if calibration demonstrates it; cuts, breathing, acceleration and sound/image order may need frame/sample precision.

## 4. Prepare a bounded event, then inspect its actual channels

Choose an interval only after locating the event within the authorized film operation and the reader's chronological knowledge boundary. The following variable values are a reusable extraction example, not a claimed scene or race location.

```powershell
$rtttStart = 100.0
$rtttLength = 5.0
ffmpeg -nostdin -v error -ss $rtttStart -i $rtttSource -t $rtttLength -map 0:1 -vn -c:a pcm_s16le (Join-Path $rtttOutput 'event-audio.wav')
ffmpeg -nostdin -v error -ss $rtttStart -i $rtttSource -t $rtttLength -map 0:0 -vf fps=8 (Join-Path $rtttOutput 'event-%04d.png')
```

These are working derivatives. Hash them, preserve requested interval and native PTS mapping, and inspect source-quality frames/audio where the reduced route could erase the decisive detail. The bootstrap's tiny 96×54 frame and one-second PCM files test extraction only; they are not an analytical evidence bundle.

The existing package retains 3,390 clean JPG selections after 1,504 visual-dedupe removals. Its frame filenames/index coordinates are requested event times rounded to a CFR decoded-frame index, not measured original source PTS. Retained requested coordinates have a maximum 8.258-second gap and stop 6.055 seconds before the container tail. These are selection limits, not proof of absent events or perceptual coverage. Use direct source extraction and measured PTS for decisive detail, rapid cuts, deduplicated intervals and the final tail; never infer continuous inspection from the package.

Build synchronized navigation linking the original video or faithful AV derivative, native-rate audio, selected frame/shot coordinates and Japanese quotations/translation issues. Use existing toolkit temporal/performance review tooling if helpful, with its declared review and stream controls. A contact sheet is a locator, never adequate evidence for camera motion, editing rhythm, acceleration, breathing, musical timing or silence. In the BUNDLE_MEDIATED lane, sampled frame sequences remain locators and endpoint evidence. Motion-path claims require a verified CONTINUOUS_AV route, including verified effective sampling adequate to the event; a sequence of static images does not waive that requirement. Audio and musical claims additionally require their actual auditory or synchronized AV channel.

## 5. Required inspection declarations and reconciliation

For every event record, state the team and session/role, source intervals actually inspected, inspection lane, language route, effective visual sampling if known, audio handling, clock uncertainty and unavailable channels. Mark filesystem/probe/decode capability separately from still-image, audio-content and continuous-AV capability. Phase A film verification establishes technical source/derivative identities and packet-clock coverage; it does not establish listening, motion perception or continuous AV. Any later capability receipt has an explicit task/interval scope.

RTTT race staging, voice/exertion and music/image timing are load-bearing priorities. Route motion and image–music timing claims to a verified CONTINUOUS_AV route, which may inspect bounded synchronized source clips with adequate effective visual sampling. Voice-only delivery requires verified audio-content inspection. Retain measurements for exact timing; static-frame bundles never substitute for the required channel. If a route is unavailable, queue those claims and complete only the supported scope; do not mark integrated race analysis complete. No provider name proves capability, and a full-episode upload is not automatically required when an adequate bounded/local review route exists.

The film reading uses an accountable principal/integrator, genuinely independent source-aware specialists and a distinct independent critical reviewer under the project method. Preserve assignments, each participant's actual source exposure, independent observation freezes, disagreements and internal reconciliation. Codex and Gemini use separate mutable ledgers in their own pre-reconciliation directories. No cross-model findings are consumed before the team's frozen contribution. Cross-model reconciliation and canonical acceptance remain a later, separately authorized gate.

## 6. Finish admission and keep evidence external

Bind the film source ID/hash and disclosed Blu-ray provenance; verify representative Japanese evidence routes and working clocks; resolve the [readiness audit](../05_Run_State/UM_RTTT_READINESS_AUDIT.md) and [film run plan](../05_Run_State/UM_RTTT_FILM_RUN_PLAN.md). Phase B is already owner-authorized but must wait for Phase A integration into `main`, the recorded common architecture commit and an explicitly satisfied sequential lock. Record admission separately from technical availability. Exact official-master authentication remains a disclosed provenance limitation unless a claim depends on it. Unavailable continuous AV leaves motion, musical-temporal and performance questions queued; a narrower supported reading does not silently certify those channels.

Keep originals, full subtitles/ASR, raw audio, frame collections, private path bindings and tool receipts external. Commit only safe metadata, stable IDs, necessary brief quotations, source-timed observations and analytical records. A re-encode gets a new witness ID. Preserve the historical episodic hashes and checks without treating those files as presently available or admitted. Comparative edition analysis is optional future work outside this authorization; no episodic-to-film correspondence is assumed.
