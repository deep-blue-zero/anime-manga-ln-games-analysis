---
title: "Birdie Wing — Source Register"
artifact_id: BW_SOURCE_REGISTER
artifact_type: source_register
series: birdie-wing
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Candidate inventory, witness identities and pre-admission evidence checks"
source_boundary: "BW-E01–BW-E03 (S01E01–S01E03) admitted"
created: 2026-12-11
last_updated: 2026-12-12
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
| `BW-E01` | `S01E01` | IrizaRaws Blu-ray-derived encode (`BW-E01-W01`) | Jimaku Japanese SRT (entry `6978`, `322` cues, `0.0 s` offset; OCR/bracket defects documented) | `ADMITTED` ([E01 Checkpoint](episodes/e01/BW_E01_CHECKPOINT.md)) |
| `BW-E02` | `S01E02` | IrizaRaws Blu-ray-derived encode (`BW-E02-W01`, H.264 High 10 `yuv420p10le`) | Jimaku Japanese SRT (entry `6978`, `341` cues, piecewise `0.0 s` `< 165.632 s`, `-10.0 s` `>= 165.632 s`; bracket/split/omission audit documented) | `ADMITTED` ([E02 Checkpoint](episodes/e02/BW_E02_CHECKPOINT.md)) |
| `BW-E03` | `S01E03` | IrizaRaws Blu-ray-derived encode (`BW-E03-W01`, H.264 High 10 `yuv420p10le`) | Jimaku Japanese SRT (entry `6978`, `334` cues, piecewise `0.0 s` `< 251.985 s`, `-10.0 s` `>= 251.985 s`; `C0332`–`C0334` `次回予告` quarantined; split/speaker/orthography audit documented) | `ADMITTED` ([E03 Checkpoint](episodes/e03/BW_E03_CHECKPOINT.md)) |
| `BW-E04`–`BW-E13` | `S01E04`–`S01E13` | IrizaRaws Blu-ray-derived encode | Jimaku Japanese SRT, with aligned working derivatives | NONE |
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

## Admitted witness receipts

| Witness / derivative ID | Episode / alias | Verified stream & clock binding | Documented witness / derivative defects & bounds |
| --- | --- | --- | --- |
| `BW-E01-W01` / `BW-E01-B01` | `BW-E01` / `S01E01` | Stream-copied MKV (`1431.055 s`, H.264 `1920x1080` `23.976 fps` `SHA256=75ef21c4…`, Japanese `Main FLAC 2.0` `48000 Hz` `SHA256=1af58d9e…`, commentary excluded); bundle `605` kept frames (`shot_change_count: 0`), `31` contact sheets, `322` cues at `0.0 s` offset (5-window Whisper check). | Narrative `00:00:00`–`00:22:13.5`; ED credits `00:22:13.5`–`00:23:36` (non-E01 OP/series montage paratext-quarantined); copyright slate `00:23:37`–`00:23:39`; `次回予告` `00:23:40`–`00:23:51.055` excluded. Jimaku SRT defects: `ヴ`→`ェ` (`イヴ`→`イェ` 10/10, `ケヴィン`→`ケェィン` 4/4), dropped kanji (`C0114` `装し`→`装填し`), erroneous `《》` on aloud shouts (`C0117, C0243`), comma spacing (`C0072, C0073, C0142, C0169`), minor interjections (`C0186, C0207`), uniform `私` flattening spoken `あたし`/`わたし`. |
| `BW-E02-W01` / `BW-E02-B01` | `BW-E02` / `S01E02` | Stream-copied MKV (`Birdie Wing - S01E02.mkv`, `1421.090 s`, H.264 High 10 `yuv420p10le` `1920x1080` `23.976 fps` `SHA256=425d8390…`, Japanese `Main FLAC 2.0` `48000 Hz` `SHA256=0b0385cc…`, commentary excluded); bundle `587` kept frames (`shot_change_count: 0`), `30` contact sheets, `341` cues piecewise aligned (`0.0 s` `< 165.632 s`, `-10.0 s` `>= 165.632 s`, 7-window Whisper check). | Cold open `00:00:00`–`~00:01:02`; quarantined OP `~00:01:02`–`~00:02:32`; Part A/B `00:02:35`–`~00:20:53` (delayed title card `00:05:09`–`00:05:11.5`); quarantined ED `ヨダカ` `~00:20:53`–`~00:22:22` (copyright slate `~00:22:18`–`00:22:22`); post-ED coda `~00:22:22`–`~00:23:40`; black to `00:23:41.090`; **zero `次回予告`**. H.264 High 10 triggers RTX 3080 Ti NVDEC CPU-decode fallback (`h264_nvenc` still encodes GPU previews). SRT audit: zero `イェ` OCR errors (`イヴ` 7/7 clean); erroneous `＜＞` on aloud shouts (`C0110, C0173, C0224`); omitted Eve `うん` (`00:19:57, 00:23:15`), Lily (`00:03:49`), Aoi (`00:13:35`); `21` multi-speaker split cues (`C0311, C0233, C0234` [missing `＜＞`], `C0216, C0169, C0315` + 15 minor); `（アンリ）` credits/SRT-only; verbatim audio `7アンダー` (`C0329`). |
| `BW-E03-W01` / `BW-E03-B01` | `BW-E03` / `S01E03` | Stream-copied MKV (`Birdie Wing - S01E03.mkv`, `1431.100 s`, H.264 High 10 `yuv420p10le` `1920x1080` `23.976 fps` `SHA256=8b0b8697…`, Japanese `Main FLAC 2.0` `48000 Hz` `SHA256=aaed7fd4…`, commentary excluded); bundle `571` kept frames (`shot_change_count: 0`), `29` contact sheets, `334` cues piecewise aligned (`0.0 s` `< 251.985 s`, `-10.0 s` `>= 251.985 s`, 5-window Whisper check). | Cold open `00:00:00.0`–`00:02:26.9`; quarantined OP `Venus Line` `00:02:27.0`–`00:03:56.9`; Part A/B `00:03:57.0`–`00:22:09.9` (delayed title card `『２人だけの試合』` `00:05:21.0`–`00:05:23.5` & `雷凰女子学園` `00:12:04.5`–`00:12:07.0` recovered between `4 s` bundle frames); quarantined ED `ヨダカ` `00:22:10.0`–`00:23:39.9` (copyright slate ends `00:23:39.9`); **excluded `次回予告` `00:23:40.000`–`00:23:51.100` (`C0332`–`C0334`, `contact_sheet_029.jpg` frames `000786`–`000792`)**. H.264 High 10 triggers RTX 3080 Ti NVDEC CPU-decode fallback (`h264_nvenc` encodes GPU clips). SRT audit: `5/5` `＜＞` Bullet calls acoustically verified internal reverb + closed lips; uniform `私` hides `C0164` `あたし` vs. `わたし`; untagged speaker traps (`C0267` Eve, `C0300` Amuro, `C0287` Klein→Eve); `27` multi-speaker single cues (incl. 3-voice `C0274`) + `2` dual-register cues (`C0167, C0176`); unsubtitled Haruka `うん！` (`00:12:51.9`); ED `エミリィ` vs. SRT `エミリー` orthography drift; production continuity notes (`Julia Wells` reusing `Rachel Anderson` portrait `F:000127`; `420Y` on H3/H4; `356Y` on H9/H18; `BW-E02` `-7` vs. `BW-E03` `-9` 2-stroke seam). |

## Historical E01 reading

The extraction collection preserves a private independent S01E01 audiovisual review dated 2026-10-06, with its own source hash, selected main stereo stream, excluded commentary and evidence packet. That run used discrete frames and measured audio and did not claim direct model listening. Check its source binding separately before any future evidence comparison. Its reading and conclusions have no current analytical authority in this corpus. Disclose exposure to the review before defining independent roles and a prospective horizon, and keep its prose outside the first episode's entering packet.
