---
title: "Birdie Wing — BW-E14 Entering Freeze"
artifact_id: BW_E14_ENTERING_FREEZE
artifact_type: episode_entering_freeze
series: birdie-wing
episode: BW-E14
season_alias: S02E01
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Immutable pre-exposure knowledge state and prospective forecasts entering BW-E14 (S02E01, Season 2 Premiere)"
source_boundary: "BW-E01–BW-E13 (S01E01–S01E13) admitted; Season 1 Architecture Review (v1.1) committed"
created: 2026-12-12
last_updated: 2026-12-12
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E14 Entering Freeze (`S02E01`, Season 2 Premiere)

**Freeze status:** Frozen prior to any inspection of `BW-E14` frames, contact sheets, dialogue cues, subtitles, audio, video, or episode title strings.

## 1. Entering authority and exposure boundary

- **Preceding committed high-water mark:** `BW-E13` (`S01E13`, Season 1 Finale, `『女子の部屋割りって 結構大事なことだと思うの』`, commit `e253c54ab`) + **Season 1 Architecture Review Checkpoint (`v1.1`, commit `524a64eef`, validated `PASS: phase=current snapshot=INDEX paths=13495`)**, updating [BW_ANALYTICAL_METHOD.md](../../BW_ANALYTICAL_METHOD.md) (`v1.1`), [BW_SYNTHESIS_ARCHITECTURE.md](../../BW_SYNTHESIS_ARCHITECTURE.md) (`v1.1`), [BW_CHARACTER_AND_RELATIONSHIP_LEDGER.md](../../BW_CHARACTER_AND_RELATIONSHIP_LEDGER.md) (`8` Season 1 `QUALIFIED_PENDING` subjects), and [CURRENT_STATE_AND_CORPUS_MAP.md](../../CURRENT_STATE_AND_CORPUS_MAP.md).
- **Principal analyst exposure:** `Gemini 4 Neon with Extra High reasoning` (`Gemini 4 Neon (XHigh)`). **Zero exposure** to `BW-E14`–`BW-E25` frames, contact sheets, dialogue cues, subtitle bodies, episode titles (all non-ASCII characters in `S02E01` technical metadata were programmatically masked prior to reading; tail structure was checked via numeric brightness, audio RMS, and boolean-only regex checks), synopses, audio, or previews, and zero exposure to the excluded historical `S01E01` review.
- **Planned independent participants:** Two freshly spawned isolated subagent contexts (`bw_independent_specialist` and `bw_critical_reviewer`, `Model: inherit`; per-subagent reasoning effort unexposed), scoped strictly to committed `BW-E01`–`BW-E13` state + `BW-E14` witness (`Birdie Wing - S02E01.mkv`, `1421.045 s`, **GPU `-hwaccel cuda` HEVC 10-bit decode verified**, `v1.1` method standards, `100%` continuous spoken-audio audit + lossless `48 kHz` WAVs + `4`–`12 fps` collision/parallax arbitration, and strict two-stage blind-first critical review with `blind_order_achieved: true`).

## 2. Pre-admission witness binding (`BW-E14-W01`)

Verified solely from masked `S02E01` technical preparation metadata, numeric/boolean bundle checks, `ffprobe`, and a single `-hwaccel cuda` null-muxer probe prior to opening any narrative layer:

| Field | Verified value |
| --- | --- |
| Canonical episode / alias | `BW-E14` / `S02E01` (Season 2 Premiere) |
| Witness ID / source filename | `BW-E14-W01` / `Birdie Wing - S02E01.mkv` (Moozzi2 Blu-ray-derived stream-copied softsubbed working MKV) |
| Duration / container size / chapters | `1421.045 s` (`00:23:41.045`) / `1,164,547,975` bytes / **`CHAPTERS: []`** (zero MKV chapter markers) |
| Video stream & GPU decode | Stream 0: **`hevc` `Main 10`** (`yuv420p10le`, 10-bit), `1920x1080`, `23.976 fps`, `34,071` frames; packet hash `SHA256=622aa19998678de486488788cc10f5f878d760f8f1a9da29258f1c20a06aaf78`. **RTX 3080 Ti NVDEC CONFIRMED (`-hwaccel cuda` null-muxer probe exited `0`, zero stderr)** — native GPU video decoding active for Season 2 HEVC 10-bit! |
| Selected audio stream | Stream 1: Japanese `Main FLAC 2.0`, `48000 Hz`, stereo; packet hash `SHA256=8a6a2d20855a2febfcc4f5d9b4e659c512c54efa5b9df198da25eb1714099357` |
| Subtitle provenance & clock transform | Jimaku original Japanese SRT (entry `1437`, **`280` retained cues**, `0` dropped outside video); 2-segment piecewise alignment onto Blu-ray main clock: `offset = -0.7 s` for `source_start < 194.11 s`, `offset = -10.65 s` for `source_start >= 194.11 s`, verified across `6` distributed Whisper sample windows (`25s: -0.685s [6]`, `210s: -10.665s [12]`, `450s: -10.37s [11]`, `690s: -10.745s [14]`, `930s: -10.075s [6]`, `1180s: -10.6s [13]`); sample-based timing check, not manual per-cue wording certification |
| Blind tail-structure / preview check | Boolean-only check on `C0255`–`C0280` shows `prev=False`, `brack=False` throughout; `len=1, music=True` cues span `1327.970`–`1412.820 s` (`C0269`/`C0273`/`C0279`) with final cue `C0280` ending `1416.320 s` (`88.35 s` total, leaving `4.7 s` fade-out to silence at `1420`–`1421.045 s`), indicating no `15 s` next-episode preview slot (verified cleanly during visual/audio inspection) |
| Bundle derivative (`BW-E14-B01`) | `534` kept `1920x1080` JPG frames (`000001_interval_00-00-00.000.jpg` … `000796_interval_00-23-40.000.jpg`); `27` contact sheets (`contact_sheets/contact_sheet_001.jpg`–`027.jpg`); `280`-row `dialogue_index.json` (no paired English); complete stream-copied Japanese stereo FLAC (`S02E01.complete-audio.flac`) |
| Shared source clock | Prepared MKV main timeline `00:00:00.000`–`00:23:41.045` |

## 3. Entering state summary (carried forward strictly from `BW-E01`–`BW-E13`)

- **Stage 2 National Doubles Championship Entering Day 4 Quarterfinals (`BW-CT-021`, `BW-AC-024`, `BW-CL-0032`):** At `アテナ・ゴルフコース` (48-team inaugural `第一回 全日本高校女子 ゴルフ・ダブルス選手権`, Alternate-Shot Foursomes Match Play, no caddies, shared school-crested balls), seeded **Raiō (`Match 8`, Upper Half)** defeated `出島女子学園` (`6&5`, R2 — noting a `7H` Rule 22.3 odd-hole tee anomaly) and `埼田東女子高校` (`7&5`, R3) to reach the **Quarterfinals against Hokkaido's `神威女子`**; **Kōran (`Match 1`, Upper Half)** defeated `左山高校` (`5&3`, R2 — noting a studio `14H` Rule 3.2 error) and `二本松女子学園` (`8&7`, R3) on a projected **Semifinal** collision course with Raiō; **Kōchi Nadaminami (`Match 16`, Lower Half, confirmed via uncaptioned `16:31`–`16:39` TV PA `なだみなみ`)** swept `十島女子高校` (`10&8 パーフェクトゲーム`, R2) and `諸塚女子高校` (`9&7`, R3) toward a projected **Final**.
- **Eve ↔ Aoi Alignment & Mistake Wager (`BW-PS-078`–`079`, `BW-RL-074`, `BW-CL-0031`):** After Aoi rejects Seira/Gōzō's corporate image leash (`C0020`–`C0025`) and Eve kisses Aoi's **left cheek** (`la bise`, `01:30.17`–`01:31.05`), Aoi breaks out of her R2 conservative rut in R3, choosing to enjoy aggressive golf alongside Eve (`攻めるゴルフを楽しむ`, `私が好きなのはイヴだけよ`, mutual `相棒` + fist bump). Entering the `神威女子` Quarterfinal, Eve accepts Aoi's mistake-penalty wager (`1年分のハンバーガー` if Eve errs vs. Eve's `キス` penalty if Aoi errs, bookending Eve's `チョロ` → internal `＜フフ ホントにチョロい＞`).
- **Season 1 Finale Bombshells (`BW-CL-0033`–`0035`, `BW-RL-075`–`078`):** (1) Kōran Coach **Akihiro Date (`伊達明弘`)** recognizes **Leo Millafoden's** swing (`レオ・ミラフォーデン`, first spoken surname) from Eve's R2 broadcast, and **Reiya Amuro** confirms Eve trained under Leo (`how Amuro knew` `OPEN`); (2) Amuro harbors a **concealed physical condition (`時間がないんだ` / `亜室の体のこと`)** known to both Date and **Seira Amawashi**, explaining his refusal to spend two years developing Aoi while Seira pursues the Amawashi **`5大メジャー制覇` / `アテナブランド世界一`** ambition (`medical diagnosis` & `Date's anti-"天鷲" history` `OPEN`); (3) **Mizuho Himekawa** (`247Y`/`81.3%`/`1.75`, repeatable `~270Y` drive) mirrors late **Kazuhiko Hodaka** frame-for-frame and internally claims spiritual inheritance of Kazuhiko's golf over Aoi's bloodline (`causal origin OPEN`); (4) **`Evangeline F. Kimishima = Eve Aleon` remains unexploded** for Seira, Gōzō, Kutsugi, Date, and Nadaminami.
- **Carryover counters & open threads:** `[lion crest] Arios` = **`13`** (`0` across `BW-E07`–`BW-E13`); named Rainbow Bullet colors = **`5/7`** (`Blue, Red, Green, Yellow, Purple`; `2` `OPEN`); Aoi's `48`-in driver absent in `BW-E12`–`E13`; Kinue Jingūji left-arm black sling intact (`3/3` in `BW-E13`); Nafrece/pre-amnesia/fire/`KIMISHIMA`/`F.`/Rose post-gunshot/Catherine's hitmen/Leo's `ある男` & `眠っているもの`/Haruka Misono remain `OPEN`.

## 4. Prospective forecasts (frozen pre-exposure)

| Forecast ID | Prediction | Confidence | What would disconfirm it |
| --- | --- | --- | --- |
| `BW-E14-FC-01` | `BW-E14` advances the Stage 2 knockout bracket of the `第一回 全日本高校女子 ゴルフ・ダブルス選手権` at `アテナ・ゴルフコース` into Tournament Day 4 Quarterfinals (and/or Semifinals), depicting **Raiō (`Eve & Aoi`) competing against Hokkaido's `神威女子`** (or reporting its outcome and opening the projected Upper-Half Semifinal against **`香蘭女子`**) under Alternate-Shot Foursomes rules. | High | `BW-E14` neither depicts Raiō playing `神威女子` (nor reports its outcome) nor advances the Stage 2 Quarterfinal/Semifinal bracket at `アテナ・ゴルフコース`. |
| `BW-E14-FC-02` | Following `BW-E13`'s Season 1 finale disclosures, `BW-E14` delivers **concrete new exposition, symptoms, or action on at least ONE of the older-generation Season 1 finale hooks**: (a) **Reiya Amuro's concealed physical condition (`時間がないんだ` / `亜室の体のこと`)**, (b) **Akihiro Date's shared history with Amuro, Seira, Kazuhiko Hodaka, or Leo Millafoden** (clarifying his anti-`"天鷲"` bitterness), OR (c) **Seira Amawashi, Gōzō Amawashi, or Kutsugi investigating or reacting to Eve's background / Leo Millafoden link** (including potentially exposing `Evangeline F. Kimishima = Eve Aleon`). | High | `BW-E14` adds zero new information, symptoms, dialogue, or action regarding Amuro's physical condition, Date's older-generation history with the Amawashis/Amuro/Leo/Kazuhiko, or Seira/Gōzō/Kutsugi's inquiry into Eve's identity/Leo link. |
| `BW-E14-FC-03` | Building on Eve and Aoi's `BW-E13` alignment and wager, `BW-E14` depicts **at least ONE new competitive or technical escalation in Eve & Aoi's partnership or arsenal**: (a) triggering or paying off the **hamburger-vs.-kiss mistake-penalty wager** during match play, (b) Eve unveiling a **6th named Rainbow Bullet color** (beyond `Blue, Red, Green, Yellow, Purple`) or an explicit Alternate-Shot combined doubles play with Aoi, OR (c) Aoi deploying her **`48`-inch driver** (absent in `BW-E12`–`E13`) or a new named/stylized technique against knockout opposition. | Medium | `BW-E14` depicts zero trigger or payoff of the hamburger-vs.-kiss mistake wager, zero 6th named Rainbow Bullet color or explicit combined doubles play, and zero reappearance of Aoi's `48`-inch driver or new named Aoi technique. |
| `BW-E14-FC-04` | As the Season 2 premiere (`S02E01`), `BW-E14` introduces a **new Season 2 OP/ED audiovisual package** (new song(s) and/or new OP/ED animation) AND/OR **re-engages at least ONE dormant Season 1 thread outside the immediate Athena clubhouse** (Nafrece / Leo Millafoden / Rose Aleon / Vipère / Catherine's hitmen / Klein & Lily, Eve's pre-amnesia fire/origin, Mizuho Himekawa's Kazuhiko-link origin, Kinue Jingūji's post-retirement trajectory, or Haruka Misono). | Medium | `BW-E14` retains identical Season 1 OP and ED visuals/songs verbatim AND leaves every dormant external thread (Nafrece/Leo/Rose/Vipère/Catherine/Klein & Lily, pre-amnesia fire/origin, Mizuho's Kazuhiko origin, Kinue, Haruka) completely unaddressed. |
