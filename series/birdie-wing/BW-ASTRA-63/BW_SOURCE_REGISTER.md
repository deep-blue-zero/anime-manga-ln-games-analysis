---
title: "Birdie Wing — Source Register"
artifact_id: BW_SOURCE_REGISTER
artifact_type: source_register
series: birdie-wing
version: "1.25"
status: draft_noncurrent
authority_generation: BW-ASTRA-63
authority_scope: "Independent provisional evidence inventory, noncurrent publication copy"
source_boundary: "Independent Japanese TV sequence through BW-E25"
created: 2026-12-11
last_updated: 2026-12-16
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Birdie Wing — Source Register

The candidate boundary is the original Japanese television anime's 25 numbered regular episodes. Season 1 covers overall episodes 01–13. Season 2 covers 14–25. The official series index and Blu-ray listings confirm the edition's advertised episode grouping. They supply catalog metadata. Official synopses, box extras, audio commentary, separate bonus material, games and VR are outside the narrative corpus. [Official episode index](https://www.birdie-wing.net/story/) · [Official Blu-ray listings](https://www.birdie-wing.net/blu-ray/)

All analytical identifiers in this file are local to `BW-ASTRA-63/`. Broadcast, source witness and derivative identities retain their own namespaces. This private generation has no current repository authority.

## Candidate witness inventory

| Canonical episode IDs | Local season IDs | Local source family | Japanese text candidate | Admission at initialization |
| --- | --- | --- | --- | --- |
| `BW-E01`–`BW-E13` | `S01E01`–`S01E13` | IrizaRaws Blu-ray-derived encode | Jimaku Japanese SRT, with aligned working derivatives | NONE |
| `BW-E14`–`BW-E22` | `S02E01`–`S02E09` | Moozzi2 Blu-ray-derived encode | Jimaku Japanese SRT, with aligned working derivatives | NONE |
| `BW-E23` | `S02E10` | Moozzi2 Blu-ray-derived encode | Unreviewed Japanese machine transcription | NONE |
| `BW-E24`–`BW-E25` | `S02E11`–`S02E12` | Moozzi2 Blu-ray-derived encode | Jimaku Japanese SRT, with aligned working derivatives | NONE |

Season 2 uses overall number = season episode + 13. Use the overall ID in analytical records and keep the season alias in witness receipts. The encode-family names identify existing candidate files. Their correspondence to a specific commercial pressing or another cut has not been independently established.

The private Birdie Wing extraction collection has 25 softsubbed MKVs and 25 corresponding analysis archives. The season-build inventory and item records associate each episode with its input, selected Japanese stereo audio, prepared video and analysis outputs. They report stream-copy preservation of video and main stereo FLAC in the softsubbed working copies. The prepared records bind video and audio packet hashes and the subtitle preparation. A historical local bundle audit reports all 25 passing its structural checks, with Japanese cues, timestamped sampled frames, contact sheets, dialogue mappings and analysis audio. It reports no paired translated cues. These records establish prepared candidates. Inspect the specific unit's bundle layers, components and runtime access before use and classify any insufficient derivative against the [bundle specification](../../../governance/source-policies/MANGA_ANIME_EPISODE_BUNDLE_SPECIFICATION.md).

The Jimaku witnesses preserve provided speaker labels in derivatives where present. Some cues have episode-specific or piecewise timing adjustments. Use the registered cue/time transform. A sampled timing audit cannot certify per-cue wording, speaker identity or phoneme onset. E23's generated cue file supplies a search aid from the main-audio clock. It lacks corresponding independent SRT evidence in this collection and its wording, speakers and completeness remain unverified. Verify material observations in Japanese audio through a suitable inspection route and keep exact claims that require independent text open until such text is verified.

## Binding a candidate to an episode transaction

- Identify the exact candidate input and main-feature components through the private inventory. Bind its digest, selected audio stream, working-copy identity and bundle/clock version in the admission receipt. Record any mismatch between season labels, source clocks, title cards or component coverage before using the witness. Distinguish in-episode material from separately packaged extras and future exposure in previews.
- Use witness IDs of the form `BW-ENN-W01`, where `NN` is the canonical overall episode number. Within that episode, register replacement encodes or materially changed files under distinct witness or derivative IDs. Record parent digest, selected tracks, retained intervals, effective sampling, and transforms to the locked source clock. Every analytical locator must be resolvable through those receipts.
- Open the required visual and text layers, verify relevant Japanese audio delivery where claims depend on listening, and map material cues, frames and short escalation clips back to the witness. Keep measurements distinct from listening. Inspect the actual package with the intended runtime and transport before relying on it. Identifiers and safe locators belong in Git. Media, archives, raw subtitle text, private locations and raw provenance receipts stay in the source workspace.

## Historical E01 reading

The extraction collection preserves a private independent S01E01 audiovisual review dated 2026-10-06, with its own source hash, selected main stereo stream, excluded commentary and evidence packet. That run used discrete frames and measured audio and did not claim direct model listening. Check its source binding separately before any future evidence comparison. Its reading and conclusions have no current analytical authority in this corpus. Disclose exposure to the review before defining independent roles and a prospective horizon, and keep its prose outside the first episode's entering packet.

## Independent admissions

The accepted unit and the citation clock are bound below. Use each checkpoint for the complete object hashes, retained components, audio selection, text transform, transport verification and any unresolved channel. V01 identifies the time-bounded audiovisual working copy. D01 is its image-change measurement, used only to locate possible events. The source environment retains the media and private receipts.

| Episode | Local ID | W01 input SHA-256 | Working identities | Retained seconds | Japanese text | Full binding |
| --- | --- | --- | --- | --- | --- | --- |
| BW-E01 | S01E01 | `d8573f86ba154ec4be7d052e00bf887836fe96d400eeabc0e19a92a398c59729` | BW-E01-W01, V01, D01 | [0, 1420.043) | Jimaku 6978 | [Checkpoint](episodes/e01/BW_E01_CHECKPOINT.md) |
| BW-E02 | S01E02 | `5193845c6213aa5cd346295cbcfa8dcc1cfc17ab44d8a3b0b7797e6a99b099b9` | BW-E02-W01, V01, D01 | [0, 1421.09) | Jimaku 6978 | [Checkpoint](episodes/e02/BW_E02_CHECKPOINT.md) |
| BW-E03 | S01E03 | `d6a7dd9ce7a686a5a46d1b6816e5c0a4255f5ffa3e7db5158eae504f7530557d` | BW-E03-W01, V01, D01 | [0, 1420.085) | Jimaku 6978 | [Checkpoint](episodes/e03/BW_E03_CHECKPOINT.md) |
| BW-E04 | S01E04 | `fa7a83ff402df3660d6c2a60e9b9e4db423f4331af2b362bcca57dcc8b361993` | BW-E04-W01, V01, D01 | [0, 1421.005) | Jimaku 6978 | [Checkpoint](episodes/e04/BW_E04_CHECKPOINT.md) |
| BW-E05 | S01E05 | `fdd7d6387b1cd3f3bb63cdb0b7cb1728e6ca81b6579d0b248c5698c7d72a4678` | BW-E05-W01, V01, D01 | [0, 1421.005) | Jimaku 6978 | [Checkpoint](episodes/e05/BW_E05_CHECKPOINT.md) |
| BW-E06 | S01E06 | `adb1702f3c96b8ff02f39e87b205f47310425b2d24e158dd1bf9b4f21f4a11f4` | BW-E06-W01, V01, D01 | [0, 1421.005) | Jimaku 6978 | [Checkpoint](episodes/e06/BW_E06_CHECKPOINT.md) |
| BW-E07 | S01E07 | `ee7469985fdfd925192f9f6fce1f928f7bb29df4c2dea325e5193b07919b7bec` | BW-E07-W01, V01, D01 | [0, 1421.09) | Jimaku 6978 | [Checkpoint](episodes/e07/BW_E07_CHECKPOINT.md) |
| BW-E08 | S01E08 | `1aef56eb49995f23d794ea651f13bd7a8ba9987d86723ccf8dd9344231dcd52a` | BW-E08-W01, V01, D01 | [0, 1421.045) | Jimaku 6978 | [Checkpoint](episodes/e08/BW_E08_CHECKPOINT.md) |
| BW-E09 | S01E09 | `8f05fc29ae77e7f9ef149504a3a85d5f20c8f4bd84ce7ffbf060313340ef48e0` | BW-E09-W01, V01, D01 | [0, 1420.044) | Jimaku 6978 | [Checkpoint](episodes/e09/BW_E09_CHECKPOINT.md) |
| BW-E10 | S01E10 | `7ac360da735382e57fb9903da13b6a372e5f35f8d6d5b079fd433711c443ce0d` | BW-E10-W01, V01, D01 | [0, 1421.09) | Jimaku 6978 | [Checkpoint](episodes/e10/BW_E10_CHECKPOINT.md) |
| BW-E11 | S01E11 | `a7216051d5a4df00c98695254569988882ef3f1b735c278c1331ad17eb7e36aa` | BW-E11-W01, V01, D01 | [0, 1420.92) | Jimaku 6978 | [Checkpoint](episodes/e11/BW_E11_CHECKPOINT.md) |
| BW-E12 | S01E12 | `babadfc1b48c73e18afa3c80b46eecd7f4b1d94790eb370cd8c9d7946a37f38b` | BW-E12-W01, V01, D01 | [0, 1420.002) | Jimaku 6978 | [Checkpoint](episodes/e12/BW_E12_CHECKPOINT.md) |
| BW-E13 | S01E13 | `8fae3698d45a60ed2e355e6b6ec873d5576d14f5c6147855b6d670db34434a18` | BW-E13-W01, V01, D01 | [0, 1421.09) | Jimaku 6978 | [Checkpoint](episodes/e13/BW_E13_CHECKPOINT.md) |
| BW-E14 | S02E01 | `ef625251898f1c2fec3aa6420c0ecdfbe2ca3a2c73571249fc24d895809c0c1c` | BW-E14-W01, V01, D01 | [0, 1421.045) | Jimaku 1437 | [Checkpoint](episodes/e14/BW_E14_CHECKPOINT.md) |
| BW-E15 | S02E02 | `3fe47a3cdc8b076a09300bcb87e5218f413c3b51e59255828cd19076ea6cf966` | BW-E15-W01, V01, D01 | [0, 1421.005) | Jimaku 1437 | [Checkpoint](episodes/e15/BW_E15_CHECKPOINT.md) |
| BW-E16 | S02E03 | `ac28d32489590ebfe0dd27150a93197251b931545e8206c1ac089dab28de63d4` | BW-E16-W01, V01, D01 | [0, 1421.09) | Jimaku 1437 | [Checkpoint](episodes/e16/BW_E16_CHECKPOINT.md) |
| BW-E17 | S02E04 | `4364500eee0b5b77a692e169188719e7dc9f9cd45731d72b2f0e63d4113d4b54` | BW-E17-W01, V01, D01 | [0, 1421.045) | Jimaku 1437 | [Checkpoint](episodes/e17/BW_E17_CHECKPOINT.md) |
| BW-E18 | S02E05 | `75639bd7032d5917f5dd879ce9c08b9f1761e63aeb9b049edada5bb91a3339b0` | BW-E18-W01, V01, D01 | [0, 1421.045) | Jimaku 1437 | [Checkpoint](episodes/e18/BW_E18_CHECKPOINT.md) |
| BW-E19 | S02E06 | `72ba5319f28f953fe9c6427989fc61f01480224c955afc87544600b7597404cb` | BW-E19-W01, V01, D01 | [0, 1421.09) | Jimaku 1437 | [Checkpoint](episodes/e19/BW_E19_CHECKPOINT.md) |
| BW-E20 | S02E07 | `4ba61826d8a917758f3aa9e876c80255418a0a0dfa6cdf168cafea14b05b3916` | BW-E20-W01, V01, D01 | [0, 1421.005) | Jimaku 1437 | [Checkpoint](episodes/e20/BW_E20_CHECKPOINT.md) |
| BW-E21 | S02E08 | `e869dc33debb116bd71f7237518bb04bfebf82635efd677e3ed1b2249a7013ba` | BW-E21-W01, V01, D01 | [0, 1421.045) | Jimaku 1437 | [Checkpoint](episodes/e21/BW_E21_CHECKPOINT.md) |
| BW-E22 | S02E09 | `9a3c8fa1dacd3fefdb4af964274fc4e22c22e8943adf339087adaf83c0218f97` | BW-E22-W01, V01, D01 | [0, 1420.92) | Jimaku 1437 | [Checkpoint](episodes/e22/BW_E22_CHECKPOINT.md) |
| BW-E23 | S02E10 | `99ec874d6e2432b4de59fe56c8ef16b224f33f998f05751343d67230e29ac1b0` | BW-E23-W01, V01, D01 | [0, 1421.09) | Machine retrieval only | [Checkpoint](episodes/e23/BW_E23_CHECKPOINT.md) |
| BW-E24 | S02E11 | `9a144396a9d5a484846d0514d85361076a1cc5917cd8440000e1b20bf39250d4` | BW-E24-W01, V01, D01 | [0, 1421.045) | Jimaku 1437 | [Checkpoint](episodes/e24/BW_E24_CHECKPOINT.md) |
| BW-E25 | S02E12 | `52e7a8399d33df64b87ebb8370f8371f0bf0b7ff2d184f98a300cdca5cbcc40c` | BW-E25-W01, V01, D01 | [0, 1431.14) | Jimaku 1437 | [Checkpoint](episodes/e25/BW_E25_CHECKPOINT.md) |
