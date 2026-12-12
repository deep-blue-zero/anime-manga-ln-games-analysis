---
title: "Birdie Wing — Source Register"
artifact_id: BW_SOURCE_REGISTER
artifact_type: source_register
series: birdie-wing
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Candidate inventory, witness identities and pre-admission evidence checks"
source_boundary: "No episodes admitted"
created: 2026-12-11
last_updated: 2026-12-11
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — Source Register

The candidate boundary is the original Japanese television anime's 25 numbered regular episodes. Season 1 covers overall episodes 01–13. Season 2 covers 14–25. The official series index and Blu-ray listings confirm the edition's advertised episode grouping. They supply catalog metadata. Official synopses, box extras, audio commentary, separate bonus material, games and VR are outside the narrative corpus. [Official episode index](https://www.birdie-wing.net/story/) · [Official Blu-ray listings](https://www.birdie-wing.net/blu-ray/)

## Candidate witness inventory

| Canonical episode IDs | Local season IDs | Local source family | Japanese text candidate | Admission |
| --- | --- | --- | --- | --- |
| `BW-E01`–`BW-E13` | `S01E01`–`S01E13` | IrizaRaws Blu-ray-derived encode | Jimaku Japanese SRT, with aligned working derivatives | NONE |
| `BW-E14`–`BW-E22` | `S02E01`–`S02E09` | Moozzi2 Blu-ray-derived encode | Jimaku Japanese SRT, with aligned working derivatives | NONE |
| `BW-E23` | `S02E10` | Moozzi2 Blu-ray-derived encode | Unreviewed Japanese machine transcription | NONE |
| `BW-E24`–`BW-E25` | `S02E11`–`S02E12` | Moozzi2 Blu-ray-derived encode | Jimaku Japanese SRT, with aligned working derivatives | NONE |

Season 2 uses overall number = season episode + 13. Use the overall ID in analytical records and keep the season alias in witness receipts. The encode-family names identify existing candidate files. Their correspondence to a specific commercial pressing or another cut has not been independently established.

The private Birdie Wing extraction collection has 25 softsubbed MKVs and 25 corresponding analysis archives. The season-build inventory and item records associate each episode with its input, selected Japanese stereo audio, prepared video and analysis outputs. They report stream-copy preservation of video and main stereo FLAC in the softsubbed working copies. The prepared records bind video and audio packet hashes and the subtitle preparation. A historical local bundle audit reports all 25 passing its structural checks, with Japanese cues, timestamped sampled frames, contact sheets, dialogue mappings and analysis audio. It reports no paired translated cues. These records establish prepared candidates. Inspect the specific unit's bundle layers, components and runtime access before use and classify any insufficient derivative against the [bundle specification](../../governance/source-policies/MANGA_ANIME_EPISODE_BUNDLE_SPECIFICATION.md).

The Jimaku witnesses preserve provided speaker labels in derivatives where present. Some cues have episode-specific or piecewise timing adjustments. Use the registered cue/time transform. A sampled timing audit cannot certify per-cue wording, speaker identity or phoneme onset. E23's generated cue file supplies a search aid from the main-audio clock. It lacks corresponding independent SRT evidence in this collection and its wording, speakers and completeness remain unverified. Verify material observations in Japanese audio through a suitable inspection route and keep exact claims that require independent text open until such text is verified.

## Binding a candidate to an episode transaction

- Identify the exact candidate input and main-feature components through the private inventory. Bind its digest, selected audio stream, working-copy identity and bundle/clock version in the admission receipt. Record any mismatch between season labels, source clocks, title cards or component coverage before using the witness. Distinguish in-episode material from separately packaged extras and future exposure in previews.
- Use witness IDs of the form `BW-ENN-W01`, where `NN` is the canonical overall episode number. Within that episode, register replacement encodes or materially changed files under distinct witness or derivative IDs. Record parent digest, selected tracks, retained intervals, effective sampling, and transforms to the locked source clock. Every analytical locator must be resolvable through those receipts.
- Open the required visual and text layers, verify relevant Japanese audio delivery where claims depend on listening, and map material cues, frames and short escalation clips back to the witness. Keep measurements distinct from listening. Inspect the actual package with the intended runtime and transport before relying on it. Identifiers and safe locators belong in Git. Media, archives, raw subtitle text, private locations and raw provenance receipts stay in the source workspace.

## Historical E01 reading

The extraction collection preserves a private independent S01E01 audiovisual review dated 2026-10-06, with its own source hash, selected main stereo stream, excluded commentary and evidence packet. That run used discrete frames and measured audio and did not claim direct model listening. Check its source binding separately before any future evidence comparison. Its reading and conclusions have no current analytical authority in this corpus. Disclose exposure to the review before defining independent roles and a prospective horizon, and keep its prose outside the first episode's entering packet.
