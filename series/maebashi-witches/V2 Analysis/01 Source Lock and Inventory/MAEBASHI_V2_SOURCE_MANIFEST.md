---
title: Maebashi Witches V2 Source Manifest
series: MAEBASHI
artifact_type: source_manifest
scope: Intended TV episode inventory and future verified source identity
generation: V2
status: canonical
source_boundary: "Expected Japanese TV E01–E12; zero V2 source objects verified or inspected"
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Maebashi Witches — V2 source manifest

## Present source state

**Source lock: UNVERIFIED. Verified continuous-video objects: 0. V2 inspected episodes: 0.**

The expected inventory below comes from the existing [V1 corpus map](../../V1%20Analysis/00_README_AND_CORPUS_MAP.md), which identifies TV E01–E12. It is sufficient to design the episode-based method; it does not verify an edition, accessible source route, file identity, Japanese text witness, or playback/perception capability. No media was opened during foundation creation.

The intended primary language is Japanese. Broadcast, streaming, disc, and other edits are not assumed equivalent. Record the supplied edition and relevant differences before narrative admission. Do not transfer V1's bundle durations, counts, frame IDs, or timestamps onto a newly supplied encode without verification.

## Expected units

These are unit identifiers and outstanding acquisition requirements, not invented source-object records. Each unit needs a verified full-episode continuous-AV witness and appropriate Japanese text support for material wording claims.

| Unit ID | Intended unit | Continuous AV | Japanese text/alignment | V2 inspection |
|---|---|---|---|---|
| MAEBASHI-E01 | TV Episode 1 | UNVERIFIED | UNVERIFIED | NOT_STARTED |
| MAEBASHI-E02 | TV Episode 2 | UNVERIFIED | UNVERIFIED | NOT_STARTED |
| MAEBASHI-E03 | TV Episode 3 | UNVERIFIED | UNVERIFIED | NOT_STARTED |
| MAEBASHI-E04 | TV Episode 4 | UNVERIFIED | UNVERIFIED | NOT_STARTED |
| MAEBASHI-E05 | TV Episode 5 | UNVERIFIED | UNVERIFIED | NOT_STARTED |
| MAEBASHI-E06 | TV Episode 6 | UNVERIFIED | UNVERIFIED | NOT_STARTED |
| MAEBASHI-E07 | TV Episode 7 | UNVERIFIED | UNVERIFIED | NOT_STARTED |
| MAEBASHI-E08 | TV Episode 8 | UNVERIFIED | UNVERIFIED | NOT_STARTED |
| MAEBASHI-E09 | TV Episode 9 | UNVERIFIED | UNVERIFIED | NOT_STARTED |
| MAEBASHI-E10 | TV Episode 10 | UNVERIFIED | UNVERIFIED | NOT_STARTED |
| MAEBASHI-E11 | TV Episode 11 | UNVERIFIED | UNVERIFIED | NOT_STARTED |
| MAEBASHI-E12 | TV Episode 12 | UNVERIFIED | UNVERIFIED | NOT_STARTED |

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

**Verified source-object records:** none.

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

## Maintenance

The source coordinator owns this manifest; a designated integrator records accepted inspection links. Preserve old source-object records when a better witness arrives, and state which claims require rechecking. Use the [anomaly ledger](MAEBASHI_SOURCE_ANOMALY_LEDGER.md) for defects and the central claim ledger for interpretive consequences. The manifest never substitutes for the current map or a per-worker inspection receipt.
