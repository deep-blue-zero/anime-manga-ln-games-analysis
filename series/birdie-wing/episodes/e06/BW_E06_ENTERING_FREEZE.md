---
title: "Birdie Wing — BW-E06 Entering Freeze"
artifact_id: BW_E06_ENTERING_FREEZE
artifact_type: episode_entering_freeze
series: birdie-wing
episode: BW-E06
season_alias: S01E06
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Immutable pre-exposure knowledge state and prospective forecasts entering BW-E06"
source_boundary: "BW-E01–BW-E05 (S01E01–S01E05) admitted"
created: 2026-12-12
last_updated: 2026-12-12
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E06 Entering Freeze

**Freeze status:** Frozen prior to any inspection of `BW-E06` frames, contact sheets, dialogue cues, subtitles, audio, or video.

## 1. Entering authority and exposure boundary

- **Preceding committed high-water mark:** `BW-E05` (`S01E05`) accepted and committed (`2e9fc4723`) across [BW_E05_DEEP_READING.md](../e05/BW_E05_DEEP_READING.md), [BW_E05_CHECKPOINT.md](../e05/BW_E05_CHECKPOINT.md), and all cumulative ledgers.
- **Principal analyst exposure:** `Gemini 4 Neon with Extra High reasoning` (`Gemini 4 Neon (XHigh)`). Zero exposure to `BW-E06`–`BW-E25` frames, contact sheets, dialogue cues, subtitle bodies, synopses, audio, or previews, and zero exposure to the excluded historical `S01E01` review. **Incidental metadata disclosure:** During technical metadata binding (`S01E06.anchors.json`), the unmasked original Jimaku subtitle filename inadvertently exposed the Japanese episode title string (`「反逆の狼煙」`). Prospective forecast credit for `BW-E06-FC-01`–`FC-02` is therefore noted with that incidental title-string caveat; all four forecasts below are derived strictly from committed `BW-E01`–`BW-E05` exit threads, and neither independent subagent will be given the subtitle filename.
- **Planned independent participants:** Two freshly spawned isolated subagent contexts (`bw_independent_specialist` and `bw_critical_reviewer`, `Model: inherit`; per-subagent reasoning effort unexposed), scoped strictly to `BW-E01`–`BW-E05` committed state + `BW-E06` witness, enforcing strict programmatic quarantine of any `次回予告` tail / post-episode cues (`>= 00:23:40.000` / detected preview slate), full continuous spoken-audio audit + targeted lossless `48 kHz` WAVs + high-fps bursts, and blind-first two-stage critical review.

## 2. Pre-admission witness binding (`BW-E06-W01`)

Verified solely from `S01E06` technical preparation metadata, bundle technical stats, and `ffprobe` prior to opening any narrative layer:

| Field | Verified value |
| --- | --- |
| Canonical episode / alias | `BW-E06` / `S01E06` |
| Witness ID / source filename | `BW-E06-W01` / `Birdie Wing - S01E06.mkv` (IrizaRaws Blu-ray-derived stream-copied softsubbed working MKV) |
| Duration / container size | `1421.005 s` (`00:23:41.005`) / `1,089,838,805` bytes |
| Video stream | Stream 0: H.264 **`High 10`** (`yuv420p10le`, 10-bit), `1920x1080`, `23.976 fps`; packet hash `SHA256=746ccb66c77b7a9abc63d93dab154a0a3b3d010cb67e23e1b227e919f82d0361` *(expected RTX 3080 Ti NVDEC High-10 CPU-decode fallback + GPU `h264_nvenc` preview encode; explicitly logged per call)* |
| Selected audio stream | Stream 1: Japanese `Main FLAC 2.0`, `48000 Hz`, stereo (source audio stream index `1`; commentary excluded); packet hash `SHA256=738b68a59d0445de34afbbdeab3d1d3486442cff60b0fce469b9f9a20d8bcd61` |
| Subtitle provenance & clock transform | Jimaku original Japanese SRT (entry `6978`, `357` retained cues; `3` post-video tail cues `1432.231`–`1438.904 s` already dropped outside Blu-ray duration); piecewise alignment onto Blu-ray main clock: `offset = 0.0 s` for `source_start < 128.629 s`, `offset = -10.0 s` for `source_start >= 128.629 s` (Blu-ray Part A starts `117.033 s`), verified across 6 distributed Whisper sample windows (`210s: -9.866s`, `450s: -9.805s`, `690s: -9.635s`, `930s: -9.854s`, `1180s: -9.699s`, `1325s: -10.210s`) plus targeted opening anchors; sample-based timing check, not manual per-cue wording certification |
| Bundle derivative (`BW-E06-B01`) | `525` kept clean `1920x1080` JPG frames (`851` pre-dedupe; `326` removed by dedupe; `shot_change_count: 0`; no burned subtitles), `27` contact sheets, `357`-row `dialogue_index` (no paired English), heuristic `scene_index` (`4` segments), stream-copied complete Japanese stereo FLAC |
| Shared source clock | Prepared MKV main timeline `00:00:00.000`–`00:23:41.005` (aligned Japanese subtitles and sampled frames mapped to locked MKV clock) |

## 3. Entering state summary (carried forward strictly from `BW-E01`–`BW-E05`)

- **Competitive state:** Back in Nafrece, emotionally hollow Eve (`抜け殻`/`腑抜け`) played Kevin in an informal `500`-purse 3-hole match (`BW-CT-010`, outcome cut-elided after Eve dropped a listless pink-wing ball into a bunker). Steered into Japanese VR golf (`REALTY GOLF` / `REARITY GOLF`, `Room 545`, `BW-CT-011`) by Klein on Rose's covert dime, Eve invoked `弾丸 装填` (`C0203`, close dry whisper) and shouted `直撃のブルー・バレット！` dry aloud (`C0204`) for `250 yds` (`1st Today / 13th All-Time`) and a bogey-free **`062 (-10)`** (H15 Eagle `3`), placing `02nd EVE` behind `01st ALTHEA` (`14th PLAYING`)—who proved to be **Aoi Amawashi** disguised in a masked white-winged avatar swinging her Amane-banned **`48`-inch driver** freely. After Eve rejected a VR tutorial handicap and Aoi claimed earned Honor on her undefeated real-world record (`BW-CT-005` Hole 14 win + `BW-CT-008` Final-Day tie), they played an exhausting head-to-head VR match (`BW-CT-012`, exact score strictly withheld when Eve cut off `C0314` `けれど 勝負は…` and repudiated VR verdicts as unreal).
- **Access, patronage and institutional state:** In Japan, press called Aoi `アテナブランドの歩く広告塔` (rumored pro turn within 6 months) and domestic rivals **Mizuho Himekawa** (last year's #1 female amateur) and **Kaede Oikawa** (`灘南体育女子学園` carried from `BW-E03`) warned they will not yield the high-school title; Raiō Girls' Academy did not appear. Seira Amawashi mobilized her Investigation Department (`調査部`, Investigator **Kutsugi `矩継` [`くつぎし`]**), confirming **`イヴ・アレオン` does not exist among all Nafrece citizens aged `<=15` (probable pseudonym)** and entered U15 via strong recommendation from an **`アンタッチャブル` mafia-linked sponsor**, prompting Seira's ironic dismissal (`生きている場所が違いすぎるわ`). In Nafrece, **Mr. Nicholas complied** on the Yorkland land-title transfer; Catherine green-lit **`Casino resort project_file.no.0004_01_casino floor`**, paid Rose cash, and pitched recruiting Eve as an exploitable house player (`ファンに奉仕させれば`), which Rose sharply refused and warned Catherine against. Rose paid Klein (`謝礼 / 先行投資だよ 回収はする / Win-Win`) to steer Eve to VR, wiretapped `Room 545` live telemetry and `Voice Chat Log`, and is strongly inferred to have spoofed Aoi's `"イヴ"` email (`00:11:37`).
- **Character and knowledge boundaries:** Aoi and Eve reconciled emotionally in VR (with Aoi dropping into an isolated plain-form **`あたし`** at `C0247` before restoring keigo + `わたし`, and extending her right pinky `指切り` asking Eve to meet in reality as an **official tournament entrant**, `特別枠ではなく 正式な大会出場選手として`, `C0321`–`C0325`). Mid-reply (`わた…`), Eve abruptly pixelated into forced `LOGOUT` (`F:000810`), lifted her `▽`-marked HMD off with both her own hands (`F:000812`–`000814`), and saw **Lily Lipman** weeping inside the booth: **`なくなる… 姐さんの店が… 私[わたし]たちの家が…！ なくなっちゃうよ～！`** (`C0331`–`C0335`). Neither Aoi nor Seira/Amane knows of the other's side; Eve knows nothing of Rose's VR manipulation/wiretap, Klein's payoff, Seira's investigation, or U15 H18 laser sabotage.
- **Carryover open questions (`BW-CL-0009`–`0014`):** Who threatens `The White Hart` (Catherine's Yorkland casino redevelopment vs. Nicholas retaliation vs. landlord/municipal clearance); abrupt `LOGOUT` trigger; spoofed `"イヴ"` email / Rose's `回収はする` endgame & `"例の件"` discharge; withheld VR & Kevin match outcomes; Eve's non-citizen barrier vs. Aoi's official-entrant promise; Vipère's present-time role; **Leo Millafoden's** & **Kazuhiko Hodaka's (`穂鷹一彦`)** fates; Aoi's `BW-E02` nostalgia; Eve's actual origins & the children's parentage; and Raiō Girls' Academy vs. `灘南`.

## 4. Prospective forecasts (frozen pre-exposure)

| Forecast ID | Prediction | Confidence | What would disconfirm it |
| --- | --- | --- | --- |
| `BW-E06-FC-01` | `BW-E06` directly addresses `BW-E05`'s closing cliffhanger at `The White Hart` — disclosing the concrete cause and responsible party threatening Klein Clara's bar and the household (`姐さんの店が… 私たちの家が… なくなっちゃうよ～！`) and showing Eve, Klein, or Lily taking concrete action in response. | High | `BW-E06` neither reveals the concrete cause/agent threatening `The White Hart` nor depicts Eve, Klein, or Lily taking action in response to the threat. |
| `BW-E06-FC-02` | `BW-E06` directly connects the Nafrece underworld patronage arc (`Rose Aleon`, `Catherine`, `Mr. Nicholas`, or `Vipère`) to the episode's central conflict — either revealing that Catherine's newly green-lit Yorkland casino redevelopment (`BW-E05 C0124`–`C0126`) or Nicholas's retaliation threatens `The White Hart`, OR showing Eve confronting Rose, Catherine, or a mafia proxy over her home, debt, or VR manipulation. | High | Neither Rose, Catherine, Nicholas, nor Vipère plays a direct role in `BW-E06`'s central conflict, and the crisis at `The White Hart` has no revealed connection to Catherine's casino, Nicholas, or Rose. |
| `BW-E06-FC-03` | `BW-E06` features either (a) a consequential new real-world or VR golf match/confrontation for Eve driven by the household crisis or Rose/Catherine's patronage, OR (b) Aoi Amawashi's Japanese school/domestic golf arc advancing via **Raiō Girls' Academy (`雷凰女子学園`)** (Ichina Saotome, Haruka Misono, coaches Amuro/Kinue) or an on-course clash with **`灘南`** rivals Mizuho Himekawa / Kaede Oikawa. | Medium | `BW-E06` contains neither a consequential new golf contest/shot confrontation for Eve nor any appearance/advancement of Raiō Girls' Academy or Mizuho/Kaede in Japan. |
| `BW-E06-FC-04` | `BW-E06` either discloses concrete new backstory on Eve's actual legal/family origins (`01/01` DOB / surname-less past / `The White Hart` children's past / **Leo Millafoden** & Rose's link) OR opens a concrete institutional/geographic pathway that could let undocumented Eve leave Nafrece / pursue Aoi's official-tournament promise (`特別枠ではなく 正式な大会出場選手として`). | Medium | `BW-E06` supplies zero concrete new backstory on Eve's/the children's origins or Leo Millafoden AND opens no concrete institutional/geographic pathway toward official tournament eligibility or Japan. |
