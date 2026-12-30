---
title: Manga / Anime Medium and Inspection-Lane Routing Policy
artifact_id: MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY
artifact_type: medium_inspection_lane_routing_policy
version: "1.3"
status: canonical
scope: corpus-wide routing of source media to reference methods, inspection lanes, lane claim permissions, direct frame storage and retention, and series adoption of continuous audiovisual analysis
created: 2026-10-24
last_updated: 2026-12-29
maintainer: Claude + user
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
canonical_home: governance/source-policies/MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY.md
drafted_against_commit: 47e21ad30b2dd60c8405e17db8453f05a71b2b9a
supersedes: null
superseded_by: null
---

# Manga / Anime Medium and Inspection-Lane Routing Policy

> **Route each analytical stage by the source medium, the evidence channels its claims depend on, and the inspection capability actually verified in the session. A model name, product, or subscription selects nothing by itself.**

The corpus now uses analysts whose perception differs in kind, not only in quality. Some sessions read text and inspect still images, including the sampled frames of an episode bundle. Others can inspect synchronized video and audio natively. This policy states which reference method and evidence object each medium starts from, what each inspection lane may claim, and how a series adopts continuous audiovisual work without discarding its existing method.

## 1. Responsibility boundary

This policy owns:

- the routing from source medium to corpus-level reference method and default inspection lane;
- the definition of inspection lanes and the claims each lane may assert;
- storage, retention and capacity control for extracted video frames (Section 2.3);
- the owner's current lane assignment, recorded as a dated operational fact;
- how a series declares a lane split for its method.

It does not replace:

| Responsibility | Governing document |
|---|---|
| Episode-bundle semantics and continuous-video escalation states | [Episode bundle specification](MANGA_ANIME_EPISODE_BUNDLE_SPECIFICATION.md) |
| Capability verification, environments, and stage ownership | [Execution topology policy](MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) |
| Reasoning class and model/effort resolution | [Reasoning and model-routing policy](MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md) |
| Transfer, receipt, and acceptance between sessions | [Analytical handoff contract](MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md) |
| The bundle-lane to continuous-AV relay procedure | [Audiovisual reconciliation protocol](MANGA_ANIME_AUDIOVISUAL_RECONCILIATION_PROTOCOL.md) |
| Method and architecture required before sequential analysis | [Project initiation policy](MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md) |

Repository roles in `AGENTS.md`, live authority records, and the [pre-commit checklist](../policies/CHANGE_INTEGRATION_CHECKLIST.md) continue to control who writes what and how changes reach `main`. This policy grants no source admission, write, or publication authority.

## 2. Inspection lanes

An **inspection lane** names the route by which a session actually examines evidence. Lanes are capability descriptors, not quality tiers or authority states.

| Lane | Inspection route | Typical evidence object | Capability that must be `VERIFIED` (topology Section 5) |
|---|---|---|---|
| `TEXT` | Reading text | Novel and light-novel text, scripts, transcripts, subtitle files | `filesystem_read` or an equivalent verified text route |
| `STILL_IMAGE` | Inspecting still images | Manga pages, illustrations, CGs, extracted frames | `image_inspection` |
| `BUNDLE_MEDIATED` | Sampled frames, contact sheets, and indexes, aligned to primary-language subtitles and analysis audio | An episode bundle under the bundle specification | `image_inspection`; `audio_content_inspection` only for auditory-observation claims |
| `CONTINUOUS_AV` | Native inspection of synchronized video and audio | A source episode or a continuous AV derivative, with the episode bundle as the citation coordinate system | `continuous_av_inspection` |

A session may work in more than one lane when each capability is verified. Record the lane per stage in the existing execution profile:

```yaml
execution_profile:
  inspection_lanes: [BUNDLE_MEDIATED]
  continuous_av_inspection: "UNAVAILABLE"
  audio_content_inspection: "UNVERIFIED"
```

**Reconciled** analysis is a staged route, not a fifth lane: a `BUNDLE_MEDIATED` reading is tested by a `CONTINUOUS_AV` review and integrated by its author under the [reconciliation protocol](MANGA_ANIME_AUDIOVISUAL_RECONCILIATION_PROTOCOL.md).

### 2.1 What "continuous" means here

`CONTINUOUS_AV` means the model perceives video and audio together on one timeline. It does not guarantee frame-complete vision. Some AV-capable models ingest video at a reduced sampling rate (on some surfaces, around one frame per second by default) while hearing the audio continuously. Record the effective visual sampling rate when it is known, or `UNKNOWN`, and bound motion, editing, and timing claims by it. A claim about an event shorter than the sampling interval needs a measurement, a higher-rate inspection, or a targeted clip. Holding `CONTINUOUS_AV` capability is therefore necessary but not sufficient for a fine-grained visual or synchronization claim (generic continuous-AV method, Sections 5–6).

Opening a video with ffmpeg, extracting frames, or running an ASR model is not `CONTINUOUS_AV` (topology Section 6).

### 2.2 Evidence delivery within a lane

Choose delivery fidelity for the assigned claims, retaining verified access to the source and its surrounding context. The following are delivery choices within the existing lanes, not new lanes or universal resolution settings:

| Delivery choice | Use | Limit |
|---|---|---|
| Overview | Navigation, page/spread structure, interval selection and broad layout triage | Does not establish fine lettering, expression, attribution, motion or timing |
| Ordinary analytical view | Required source inspection at a fidelity demonstrated adequate for the role, language and source characteristics | Unresolved detail must be reinspected; opening an object is not complete coverage |
| Diagnostic detail | Native or sharper source crops, surrounding pages, targeted clips, higher-rate inspection or measurements for a particular uncertainty | Preserve page/spread or temporal context; a crop can omit a speaker cue and a still cannot supply an uninspected channel |

Lower-resolution delivery is acceptable only where the relevant evidence remains adequate. It must not turn a full principal reading into index or OCR review. Small lettering, speaker tails, subtle expressions, signs, maps, silent pages and other material detail require sufficient inspection regardless of their salience to an initial hypothesis. OCR, transcripts and structural indexes assist retrieval; they do not replace the source channel needed for a claim. Record unreadability or uninspected required detail as an evidence gap rather than inferring its content.

Preserve source/derivative identity, page or time locators, reading order, crop boundaries and relevant neighboring context. Record submitted settings and effective resolution or sampling separately when exposed, leaving unknown runtime transformations unknown. Before adopting lower-fidelity delivery as a standing analytical configuration, establish its adequacy through the role-specific calibration of reasoning policy Section 17. Ordinary selection of a faithful crop or clip follows the existing capability and evidence requirements. Changing image resolution, compression or AV sampling is an evidence change, not merely a reasoning-effort change; required channel permissions and source coverage remain unchanged.

### 2.3 Direct frame inspection: storage, retention and capacity control

**Binding rule.** Decode and inspect the evidence required by the analytical method, but do not accumulate uncompressed frame dumps merely to make that inspection possible. This applies to every agent and local or cloud worker generating or handling extracted video frames, including bundle work, continuous-AV verification, game cutscenes, pixel-level diagnostics and deterministic screening. It applies equally to principal, specialist, review and audit passes. It neither changes the required inspection coverage nor authorizes dropping, downsampling or degrading evidence to meet a storage target.

#### Format and retention by purpose

| Purpose | Required storage approach | Evidentiary limit |
|---|---|---|
| Overview and navigation | Bounded JPEG contact sheets or other appropriately compressed previews, generated on demand where practical | Never substitute for a required analytical or precision view; record the preview's transform and source mapping |
| Ordinary direct inspection | Deliver claim-adequate frames in the least costly compatible representation under Section 2.2; prefer lossless storage for retained individual frames | No implied native resolution or exact pixels for a transformed or lossy view |
| Pixel-critical inspection, precision stills, or reproducible pixel-dependent measurement | Retain lossless PNG by default for active access; verified lossless WebP is preferred when storage savings justify encoding cost and every required reader supports it | Decode and verify exact canonical pixel equality; use another verified lossless format only when fidelity or compatibility requires it |
| Numerical screening, duplicate detection, frame differences, candidate selection and intermediate calculations | Stream decoded frames through bounded memory or bounded rolling scratch; persist the necessary metrics, candidate locators, settings and verification records, not an exhaustive frame sequence | Computation does not constitute model perception; retain or regenerate the frames needed for actual inspection and audit |
| Uncompressed RGB (including `.rgb` / RGB24), other raw pixel dumps, or whole-sequence persistent precision caches | Prohibited by default; a bounded exception requires a specific technical necessity, owner approval, explicit byte/frame cap, scope, expiry or checkpoint and capacity plan | Raw buffers may be transient during decoding or calculation; filesystem compression alone does not justify persistent raw retention |

Do not equate lossless container encoding with lossless extraction: preserve all pixel information relevant to the method. For example, encode and decode to the original declared dimensions, bit depth, channel order, layout and color/alpha representation; do not silently quantize, change color conversion, rescale or use a lossy WebP mode. When a format cannot represent the original pixel data, use a suitable verified lossless alternative or seek a bounded exception. Measure representative encode/decode performance and storage before selecting a standing precision format. A byte-identical canonical decoded-pixel round trip is a storage representation change, not permission to change the source sampling or delivery fidelity.

Classify retained products in the existing working manifest or execution record:

- **Source and protected analytical evidence:** admitted source objects, frozen receipts/manifests, claim-bearing or non-reproducible inspected derivatives, and any evidence whose retention the method, handoff or audit requires. Preserve them and their existing identities; keep enough contextual and adverse evidence for independent verification, not just favorable examples.
- **Reproducible working cache:** temporary frames and other deterministic intermediates explicitly declared disposable before generation, with their source, recipe, locators and regeneration test recorded. Use a bounded cache or evict at safe checkpoints, only within the authorized working scope and after checking that no dependent evidence or active reader requires those bytes. Retain the compact records of what was actually inspected and what was only screened. A successful extraction or the ability to rerun a command does not by itself make existing evidence disposable.

Retain only the material required by the governing method, provenance, reproducibility, verification and audit—not every frame decoded or screened. On-demand reconstruction is acceptable for a reproducible cache only if the admitted source remains accessible and the reconstruction has been verified. Do not silently relabel existing evidence as cache to reclaim space.

#### Capacity preflight and runtime stop

Before any controlled frame-generating batch that writes to a working or evidence storage pool, the responsible principal must record a capacity plan in the existing local execution record or checkpoint and coordinate it with other writers sharing the same storage pool. Include:

- source scope, intended frame count/rate, dimensions, bit depth, pixel format and proposed retention class; a raw upper bound (width × height × bytes per pixel × frames for packed pixels, adjusted for actual layout) and a conservative measured or bounded estimate for compressed output;
- per affected volume or quota: actual free space and capacity, existing retained data, planned additional permanent and temporary growth (including concurrent workers, duplicate staging, audio/diagnostic derivatives, encoders' working outputs, transfers and session-log growth where measurable), uncertainty allowance, peak additional allocation, and a batch/project budget;
- the free-space reserve and maximum allowed batch allocation, the measurement/checkpoint cadence, and who owns stop/recovery and authorized cache cleanup.

The default minimum reserve on each affected measurable filesystem or separately enforced working-storage quota is the **greater of 5% of usable capacity and 50 GiB** (1 GiB = 2^30 bytes). A stricter environment or owner limit wins. If this reserve is impracticable for a small or quota-limited workspace, obtain an owner-approved alternative reserve and bounded plan before proceeding; never waive protection for an unknown or unmeasurable storage pool. Free space in one volume cannot compensate for exhaustion of another.

Start a batch only when measured available space minus the conservative projected **peak additional allocation** (including overlapping reservations and a finalization allowance) remains at or above the reserve and the batch fits its approved/recorded budget. Use bounded batches rather than committing to an entire run on an uncertain compression estimate. Recheck actual free space and cumulative allocation before every batch, during long batches at a cadence that bounds possible writes before the next check, and at checkpoints. Reforecast when the source resolution, sampling, retention format, worker count, compression behavior or available capacity changes. Use a coordinated reservation or single writer where competing allocations cannot otherwise be bounded.

When available space or quota for controlled persistent writes is unverifiable, the reserve would be crossed, a budget would be exceeded, or an unexpected write rate makes the next interval unsafe, do not start further extraction. Safely stop or pause existing generation before crossing the reserve (or immediately at the next safe stopping point if already below it), preserving the last verified checkpoint and only the bounded finalization needed for durable state. Record the blocker, affected scope, actual allocation, remaining space and revised forecast. Resume only after capacity and budget compliance are established or an authorized alternative plan is verified. Do not delete protected evidence, lower required inspection coverage, falsely mark work complete or silently switch volumes to bypass this gate.

#### Integrity, model delivery and tooling

Bind each retained or reproducibly regenerated precision frame to its stable source identity/hash, stream and frame occurrence/index, source timestamp or PTS with time base and clock mapping, extraction/transform recipe and software version/settings, canonical decoded-pixel dimensions/format and SHA-256, and stored-object format and byte hash where applicable. Verify the decoded-pixel hash of every newly retained precision frame against the decoded extraction before accepting its stored representation; for replacements or migration, verify every affected frame against its recorded canonical pixel hash, not merely a sample. A pixel hash is not a source occurrence identifier: identical pixels at different timestamps retain distinct occurrence locators even if storage is deduplicated. Preserve earlier manifests and cite a stable frame/occurrence ID or source locator rather than relying on an extension-specific filename alone.

Use one format-aware frame-loading interface for new or revised extraction, inspection and measurement workflows. Preserve read compatibility with existing raw files/manifests and verify their hash semantics; require exact decoded-pixel equivalence across readers before using new representations for precision evidence. Record the format actually used, the inspection deliveries/locators, submitted and effective fidelity when known, and coverage independently of retained-file counts. A decoder, hash match or contact-sheet generation is not direct multimodal inspection. Avoid repeatedly embedding full-resolution files, raw pixel arrays or base64 in agent histories, boards or handoffs. Use bounded faithful image batches, locators and compact receipts where supported; verify the actual delivery route and treat unknown runtime/session-storage behavior as uncertainty rather than assumed zero cost.

Reusable AV tooling (including the AV Evidence Toolkit and project-local equivalents) must implement or be wrapped by the same preflight, budget/stop, retention and format-aware verification controls before unattended bulk retention. Test lossless round trips, legacy raw reads, occurrence/clock preservation, cache eviction boundaries, insufficient space, unexpected growth and interrupted batch recovery before deploying a revised bulk writer. Until the tool supports these controls, the principal must enforce them through a bounded monitored execution route or block bulk generation; tooling absence is not an exception. The governing analytical and provenance records remain in their established homes under topology Section 8; no source media, frame dumps or private paths enter analytical Git.

#### Application to existing runs

At adoption, apply this rule to all new extraction batches and to resumed or expanded runs, including active projects at their next safe checkpoint. Existing retained evidence and readers are not retroactively invalidated. This policy does not authorize deletion, overwrite, recompression, in-place conversion, relocation or migration of existing evidence. Any such remediation requires separate owner authorization, an inventory and dependency review, peak-space plan including old and new copies, a non-destructive migration candidate with complete verification and backward-compatible readers, and an explicit acceptance decision before disposal of originals. Do not perform a bulk conversion merely because the projected eventual size is smaller. Preserve historical hashes, records and all claim locators through the migration.

## 3. Medium routing

| Source medium | Usual sequential unit | Default lane | Corpus reference method | When continuous AV is added |
|---|---|---|---|---|
| Light novel, novel, web novel | Volume, chapter | `TEXT`, plus `STILL_IMAGE` for illustrations | [Generic novel method](../analytical-methods/GENERIC_NOVEL_ANALYTICAL_METHOD.md) | Not for prose. Only when an adaptation is inside the declared source boundary |
| Manga, manhwa, manhua | Chapter, volume | `STILL_IMAGE`, plus `TEXT` for lettering transcripts and translations | [Generic manga method](../analytical-methods/GENERIC_MANGA_ANALYTICAL_METHOD.md) | Not applicable to the page. Motion comics and adaptations follow the anime row |
| Anime, donghua, film, OVA, ONA | Episode, film movement | `BUNDLE_MEDIATED` | [Generic anime episode method](../analytical-methods/GENERIC_ANIME_EPISODE_ANALYTICAL_METHOD.md) | When the series declares AV-load-bearing channels (Section 6), or a claim reaches a video-escalation state other than `VIDEO_NOT_REQUIRED` |
| Game, live-service game, visual novel: scripts, commus, events, extracted data | Causal block, event, route | `TEXT`, plus `STILL_IMAGE` for cards, CGs, and sprites | [Generic game method](../analytical-methods/GENERIC_GAME_ANALYTICAL_METHOD.md) | For voiced scenes, cutscenes, and live performances inside the boundary |
| Game cutscene, music video, concert or live footage, AV-primary character study | Scene, performance, track | `CONTINUOUS_AV` | [Generic continuous-AV method](../analytical-methods/GENERIC_CONTINUOUS_AUDIOVISUAL_ANALYTICAL_METHOD.md) | Primary lane. Text and frame lanes verify wording and locators |
| Audio drama, voice lines, songs without picture | Track, line set | `CONTINUOUS_AV` session or a verified `audio_content_inspection` route | Audio passes of the generic continuous-AV method | Primary lane for delivery claims |
| Character reconstruction, any medium | Subject, state | Inherits the lanes of its evidence | [Generic character reconstruction method](../analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) | When voice or performance dimensions are assessed from AV evidence |
| Project architecture, any medium | Project | Not applicable | [Generic multi-document synthesis architecture template](../analytical-methods/GENERIC_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE_TEMPLATE.md) | The architecture names homes for AV-lane findings when a series adopts the lane |

The corpus reference methods are opt-in bootstrap references under the initiation policy (Section 3.3). None of them satisfies a project's own governing-method requirement or opens a sequential-analysis lock.

Name the source's primary language explicitly. It is Japanese for most anime and manga in the corpus, but not all: donghua are normally Mandarin, manhwa Korean. Wording claims rest on the primary-language layer. OCR-reconstructed subtitles, ASR transcripts, and a model's own listening transcription are derivatives. Record their production method and confidence, and never let a listening transcription override a better primary-language text layer.

## 4. Lane claim permissions

Each lane may assert the claims its inspection route supports. A claim outside a lane's permissions is queued for the lane that can test it, narrowed to what the lane can support, or left `OPEN`. Series evidence-label vocabularies remain valid. Where lanes mix inside one artifact, record the inspection route with the claim.

| Claim type | `BUNDLE_MEDIATED` | `CONTINUOUS_AV` |
|---|---|---|
| Exact source-language wording, register, address, honorifics | Asserts from the primary-language subtitle or transcript layer | Does not override that layer. May flag a suspected subtitle divergence for text-lane verification |
| Static composition, costume, setting, isolated expression | Asserts from clean frames | Asserts, anchored to a bundle frame or cue |
| Dialogue chronology, presence, location | Asserts | Asserts |
| Measured timing: pause length, response latency, onset, mixed-track energy | Asserts as acoustic measurement from analysis audio | Reports perceived timing as approximate. Exact values remain measurements |
| Motion, gesture or gaze trajectory, microperformance over time | Endpoint claims only (bundle spec Section 8.7). Queues path claims | Asserts as continuous observation, bounded by the effective sampling rate |
| Camera movement, transitions, editing rhythm | Shot boundaries and durations from the shot index. Queues movement and transition claims | Asserts |
| Vocal delivery: breath, tremor, voice quality, prosodic shape | Only with verified `audio_content_inspection`, as auditory observation. Otherwise measurement-bounded | Asserts as auditory observation with confidence |
| Music dramaturgy: cue entry and exit against cut, gesture, or line; development inside a song | Cue timing by measurement. Queues image–music synchronization | Asserts |
| Speaker or singer attribution where it is not textually marked | Not from camera focus alone | Only with corroboration such as lyric allocation, visible lip movement, or contrast with that character's established voice. Never from recognizing a voice actor |
| Lyric or dialogue content | From the text layer only | From the text layer only |
| Offscreen sound, sound bridges, silence, spatial sound | Silence and energy by measurement. Queues source and bridge claims | Asserts |
| Emotion, intention, motive | Inference or interpretation only | Inference or interpretation only. Perceiving delivery is not perceiving an inner state |

Either lane may contest the other only with evidence on a channel it can inspect. The reconciliation protocol (Sections 4.3 and 5.1–5.2) states how disputes between lanes are handled.

## 5. Current owner lane assignment

**Owner-reported baseline 2026-10-24; owner-authorized candidate expansion 2026-12-13.** This records the owner's division of labor and permitted routing options (`OWNER_REPORTED_WORKFLOW` under reasoning policy Section 6). The expanded options are prospective, not claims of completed calibration or prior use. They are not a provider snapshot, a capability certification, or a benchmark. Each session still verifies its capabilities under topology Section 5.

| Provider surface | Owner-assigned or candidate responsibility | Eligible lanes, conditional on actual verification |
|---|---|---|
| OpenAI ChatGPT / Work / Codex | Literary analysis and writing; sequential readings, monographs, synthesis; GPT-6.3 Astra as an additional AV principal, specialist, reviewer or integrator | `TEXT`, `STILL_IMAGE`, `BUNDLE_MEDIATED`; conditional `CONTINUOUS_AV` for an adequately verified AV surface |
| Anthropic Claude | Repository automation, tooling, governance, and scheduled maintenance agents; assigned literary analysis | `TEXT`, `STILL_IMAGE`, `BUNDLE_MEDIATED` when qualified |
| Google Gemini / Antigravity | Audiovisual analysis, performed voice, musical dramaturgy and independent review | `CONTINUOUS_AV`, other verified lanes |
| Meta Muse Code | Muse Wonder Full as an additional AV principal, specialist, reviewer or integrator; technical tooling | `TEXT`, `STILL_IMAGE`, `BUNDLE_MEDIATED`; conditional `CONTINUOUS_AV` for an adequately verified AV surface |

No provider has exclusive assignment to an inspection lane. Select from the [reasoning policy's dated candidate configurations](MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md#54-provider-neutral-audiovisual-model-resolution-checked-2026-12-13) only for the responsibilities the actual participant can perform. Provider diversity is optional; independent source-aware review remains mandatory wherever the governing execution and reconciliation protocols require it. Preserve established adequate workflows and do not change earlier recorded capabilities.

When the owner changes this assignment, update this table and its date. Series methods should name lanes, not providers, so an assignment change requires no series restructuring.

## 6. Series adoption: a lane-split method family

A series adopts continuous AV analysis by declaring a **method family**, not by replacing its method. The family has up to three members:

1. **Governing method**: the existing series method, which continues to govern sequential reading in its current lane.
2. **AV-lane companion method**: adapted from the generic continuous-AV method. It names the series' AV-load-bearing channels (for example, insert-song dramaturgy, choreography, combat geography, or a lead's vocal register), its default escalation state, and its clock and anchoring conventions.
3. **Reconciliation profile**: the claim classes that must pass through the reconciliation protocol (for example, every state-changing musical event), the queue granularity (per episode or per tranche), and any series-specific tolerance.

The members may be sections of one document or separate files, as long as each responsibility is explicit. The series architecture must also name cumulative homes for AV-lane findings, such as a voice or musical-dramaturgy ledger, in its responsibility matrix (initiation Section 6).

Adoption rules:

- Mature projects remain grandfathered (initiation Section 10). Adopt at the next natural analytical boundary, through the series' own branch and its analysis author.
- AV findings that pressure a frozen reading or checkpoint are routed as errata or claim revisions. They never rewrite the frozen artifact (archive policy; AGENT_ROUTING Section 4.2).
- A series method that worked around the absence of listening (for example, by restricting performance claims to acoustic measurement) keeps those restrictions for its bundle lane. The AV companion method states which restrictions it lifts for `CONTINUOUS_AV` claims.
- Backfill earlier units only when a missing AV observation creates a material evidence gap (initiation Section 5.12).

### 6.1 Illustrative mapping: Love Live! Superstar!! Analytical Method V2

This mapping shows how one mature method would split. It is illustrative and is not a change to that series. The series' analysis author owns any actual adoption.

| Method V2 pass | Lane after adoption |
|---|---|
| Pass 0: source lock and local extraction | `BUNDLE_MEDIATED`, plus AV-object lock and clock calibration in the AV companion |
| Passes 1–5: structure, character state, relationships, institution, cohort | `BUNDLE_MEDIATED` (governing method) |
| Pass 6: performance and musical dramaturgy, M2 and M3 events | Reconciled. Every M2 and M3 event is queued for `CONTINUOUS_AV` review |
| Pass 6B: internal performance segmentation | `CONTINUOUS_AV` primary; the bundle lane verifies lyric allocation from text |
| Pass 6C and 7A: perceptual limits and acoustic audit | Measurements stay in the bundle lane; delivery and timbre claims move to `CONTINUOUS_AV` |
| Pass 7: Japanese voice and register | `BUNDLE_MEDIATED` for wording; `CONTINUOUS_AV` for performed delivery |
| Pass 8: visual and spatial grammar | `BUNDLE_MEDIATED` for composition; `CONTINUOUS_AV` for movement and blocking |
| Pass 9: music and sound outside songs | `CONTINUOUS_AV`, with bundle-lane measurements |
| Pass 10: counterevidence | Both lanes |
| Pass 11: cumulative deltas and ledgers | The governing method's author, after reconciliation |

## 7. Non-goals

This policy creates no validator, schema, workflow, or new evidence object. It does not change episode-bundle semantics, video-escalation states, repository roles, or the reasoning policy's provider snapshot. It does not authorize any source acquisition, paid service, or new tool.

## Changelog

### v1.3 - 2026-12-29 - Direct frame storage and retention

Establishes a corpus-wide lossless precision-frame default, streaming-first numerical screening, bounded cache retention, a per-volume capacity preflight and runtime stop, and stable occurrence and decoded-pixel verification requirements. Applies at the next safe batch boundary without lowering source coverage or authorizing migration of existing evidence. Specifies operational compliance for reusable AV tooling without modifying a frozen toolkit release or granting new source or repository authority.

### v1.2 - 2026-12-13 - Additional owner-authorized AV candidates

Extends the dated owner routing assignment to allow GPT-6.3 Astra and Muse Wonder Full alongside Gemini, conditional on verified capabilities and role-specific calibration. Retains the established division of labor, lane definitions and claim permissions; no new source, spending, publication or repository authority is granted.

### v1.1 - 2026-11-28 - Claim-appropriate evidence delivery

Adds overview, ordinary analytical inspection and diagnostic detail as delivery choices within existing lanes. Requires adequate fidelity for the assigned claim, recoverable source context and truthful coverage, while keeping OCR and indexes supplementary. Links scoped calibration and distinguishes submitted from effective delivery settings. No inspection lane or claim permission changes.

### v1.0 - 2026-10-24 - Initial policy

Defines inspection lanes and their claim permissions, routes each source medium to a corpus reference method and default lane, records the owner's current lane assignment as a dated operational fact, and defines how a series adopts continuous audiovisual analysis through a lane-split method family.
