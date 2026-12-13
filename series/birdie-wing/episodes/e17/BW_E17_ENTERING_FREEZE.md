---
title: "Birdie Wing — BW-E17 Entering Freeze"
artifact_id: BW_E17_ENTERING_FREEZE
artifact_type: episode_entering_freeze
series: birdie-wing
episode: BW-E17
season_alias: S02E04
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Immutable blind pre-exposure state entering BW-E17 (S02E04)"
source_boundary: "BW-E01–BW-E16 (S01E01–S02E03) committed; BW-E17 unexposed"
created: 2026-12-13
last_updated: 2026-12-13
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: false
---

# Birdie Wing — BW-E17 Entering Freeze (`S02E04`)

## 1. Epistemic Boundary, Prior Knowledge & Technical Pre-Check

- **Committed Preceding Checkpoint:** `BW-E16` (`S02E03`), locally validated (`PASS: phase=current snapshot=INDEX paths=13504`, `VALIDATOR_EXIT=0`) and committed at **`d50a3e2a2`** on local branch `series/birdie-wing` (`BW-E01`–`BW-E16` admitted; zero remote pushes).
- **Principal Analyst & Model Settings:** `Gemini 4 Neon with Extra High reasoning` (`Gemini 4 Neon (XHigh)`). Two fresh isolated subagents (`bw_independent_specialist` and `bw_critical_reviewer`, `Model: inherit`; per-subagent reasoning effort unexposed by runtime) will be spawned after this freeze is written, strictly adhering to two-stage blind-first critical review (`blind_order_achieved: true`).
- **Prior-Knowledge & Contamination Ledger:** Zero exposure to `BW-E17` (`S02E04`) dialogue, episode title, screenshots, contact sheets, audio, or any post-`BW-E16` (`BW-E17`–`BW-E25`) media, synopses, or excluded historical `S01E01` review material. Pre-freeze blind metadata check (`blind_probe.py S02E04`) skipped `S02E04.anchors.json` and masked all non-ASCII metadata strings.
- **Verified Witness & Bundle Pre-Check (`BW-E17-W01` / `BW-E17-B01`):**
  - Prepared video: `Birdie Wing - S02E04.mkv` (`940,784,479` bytes, `1421.045 s`, `CHAPTERS: []`; Stream `0` `hevc` `Main 10` `yuv420p10le` `1920x1080` `23.976 fps`, `SHA256=01295dd5…`; Stream `1` Japanese `FLAC 2.0` `48000 Hz`, `SHA256=9eac7a37…`; Stream `2` `subrip` Jimaku original Japanese SRT, entry `1437`, `296` cues, single-segment `offset = 0.0 s`, `dropped_outside_video: []`).
  - Hardware decode probe: **`CUDA_PROBE_RC: 0`** (RTX 3080 Ti NVDEC `-hwaccel cuda` verified cleanly).
  - Bundle inventory: `491` kept `1080p` frames (`000001_interval_00-00-00.000.jpg` through `000840_interval_00-23-40.000.jpg`), `25` contact sheets, complete stereo FLAC present.
  - Blind numeric/boolean tail check: cues `287`–`296` span `23:00.36`–`23:39.23` (`prev=False` on all `10` tail cues; active brightness `mean=172.05` at `23:40.000`, tail 2s audio `mean=-29.0 dB` / `max=-14.1 dB`), indicating an active Post-ED C-part; tail content will be explicitly inspected during admission to confirm zero unlabeled next-episode preview (`次回予告`) contamination.

## 2. Frozen Entering Narrative & Ledger State (`BW-E01`–`BW-E16`)

- **Competitive State (`BW-CT-025` CLOSED, `BW-CT-026` Flashback, `BW-AC-029`):**
  - Raiō (`Aoi Amawashi` & `Eve`) clinched the inaugural `全日本高校女子ゴルフ ダブルス選手権` **`4&3`** over `高知・灘南体育女子` (`Mizuho Himekawa` & `Kaede Oikawa`) on `15H` after Mizuho under-read her tying `S3` Eagle putt (`Rule 13.2b`, sliding past the low/front edge with zero rim contact).
  - Immediately afterward on Raiō's rooftop, Eve dissolved their doubles partnership (`仲よしこよしも終わり`) and challenged Aoi individually at the next tournament.
  - Seira Amawashi assigned Aoi a **`特別招待枠`** into October's **`日本女子オープン`** (aiming to launch her as youngest tour pro) and **flatly vetoed (`ダメよ！ / 《させない…》`) Aoi's plea to invite Eve**, erecting an institutional blockade against Eve (`BW-CL-0048`).
- **Canonical Lineage, Medical & Epistemic Firewall State:**
  - **Lineage Locks (`BW-CL-0039`, `0040`, `0046`):** **Aoi = biological daughter of `Reiya Amuro × Seira Amawashi`**; **Kazuhiko Hodaka** married pregnant Seira `16` years ago as **`婿養子` (`天鷲一彦`)** to save unborn Aoi from Gōzō's abortion demand; **Eve (`イヴァンジェリン・バートン`) = Kazuhiko's sole biological daughter (`Kazuhiko × Eleanor Barton`)**; **Aoi and Eve share ZERO biological blood (`NOT` half-sisters)**.
  - **Medical Clocks (`BW-CL-0033`, `0039`):** Prime Amuro (`RXシャフト`) collapsed mid-backswing with violet/red X-ray lightning headaches at `アテナ・ジャパンクラシック` (`BW-CT-026`, ending his career), directly paralleling Aoi's `BW-E14`/`E15` collapses (`神経調節性失神` provisional hospital clearance vs. Seira's hereditary dread). Exact clinical diagnosis name, `RXシャフト` causal role, and Amuro's present timeline (`時間がないんだ`, `3`-ball collapse) remain strictly **`[OPEN]`**.
  - **Strict Open Firewalls (`PRESERVE-03`):** Kazuhiko's death in the `8th`-birthday `ナフレス海難事故` is institutionally confirmed (`NBN NEWS CHANNEL`), whereas **Eleanor Barton's death rests solely on Eve's uncorroborated spoken claim (`BW-E16 C0253`)**. Eleanor's **`ご実家`**, the `3`–`4`-year `BW-CL-0018` age seam, the `BW-E16` zero-fire shipwreck vs. `BW-E06` flames discrepancy, and Leo's tracking method remain **`[OPEN]`**.
  - **`Evangeline F. Kimishima = Eve Aleon` Firewall Matrix:** **EXPLODED FOR SEIRA AMAWASHI ONLY** (via Amane's `C0288`–`C0289` disclosure triggering Kutsugi's `BW-E05` `アンタッチャブル` dossier recall); remains **unexploded** for `Gōzō, Kutsugi, Date, Amuro, Nadaminami`.
- **Entering Longitudinal Counters & Next Ledger IDs:**
  - Legible diegetic **`[lion crest] Arios`:** **`14`** cumulative (`BW-E16`: `+0` new legible; sharp practice ball = `Jack Bunny!!`).
  - **Rainbow Bullet Colors:** **`6/7` NAMED** (`Blue, Red, Green, Yellow, Purple, Orange`; `7th` color **`[OPEN]`**).
  - **Aoi's `48`-Inch Driver:** Absent in `BW-E16` (`0`).
  - **Kinue Jingūji Black Left-Arm Sling:** **`11/11` (`100%`)** intact across `BW-E15`–`BW-E16` (`4/4` in `BW-E16`).
  - **Next Cumulative IDs:** `BW-CT-027` / `BW-TQ-036` / `BW-AC-030` / `BW-PS-099` / `BW-RL-099` / `BW-E17-EV-001` / `BW-CL-0050`.

## 3. Immutable Pre-Exposure Forecasts (`BW-E17-FC-01`–`FC-04`)

| Forecast ID | Prediction (Frozen Pre-Exposure) | Disconfirmation Criterion |
| --- | --- | --- |
| `BW-E17-FC-01` | With Eve having terminated her doubles partnership (`BW-E16 C0262`–`C0265`) and Seira having flatly vetoed Eve's `特別招待枠` entry into October's `日本女子オープン` (`BW-E16 C0329`–`C0331`), `BW-E17` will establish a concrete alternative route or institutional obstacle for Eve's pursuit of a solo rematch with Aoi (e.g., an open amateur/final qualifying tournament, independent backing/coaching via Amuro, Date, Ichina, or Leo, or explicit confrontation over eligibility/visa/mafia risk), rather than Eve quietly receiving an Amawashi invitation. | Seira reverses her veto on-screen to grant Eve an Amawashi `特別招待枠` in `BW-E17`, OR `BW-E17` never addresses how Eve plans to play or enter a competitive event against Aoi after the Doubles breakup. |
| `BW-E17-FC-02` | Following Seira's `BW-E16` detonation of `イヴ・アレオン` (`BW-CL-0019`), `BW-E17` will show Seira actively moving to contain, monitor, or exclude Eve (through Kutsugi, Amawashi leverage, or direct intervention), while at least one major party still outside the lineage or mafia firewalls (`Gōzō, Aoi, Date, Amuro, Kutsugi, or Nadaminami`) either learns a new piece of the puzzle OR encounters direct friction from Seira's concealment of Aoi's true paternity (`Reiya Amuro`) or Eve's Kazuhiko lineage. | Neither Seira's `Eve Aleon` awareness nor the `BW-E16` paternity/lineage revelations produce any depicted institutional action, conversation, or epistemic movement in `BW-E17`. |
| `BW-E17-FC-03` | Entering October's `日本女子オープン` pro-debut push (`BW-AC-029`), `BW-E17` will directly address at least one of the twin medical clocks exposed in `BW-E14`–`BW-E16`: Aoi's recurring headaches/tinnitus (`神経調節性失神` vs. Amuro's hereditary collapse) OR Reiya Amuro's physical decline (`時間がないんだ`, `3`-ball collapse) and coaching custody over Aoi after her clash with Seira. | Neither Aoi's medical condition/headaches nor Amuro's health/coaching role is depicted, discussed, or functionally tested anywhere in `BW-E17`. |
| `BW-E17-FC-04` | Following `BW-E15`'s dual overseas live-broadcast scenes (`Leo + Aisha` designating Eve as Aisha's target; Klein warning Lily that Nafrece mafia are hunting Eve, `BW-AC-027`) and `BW-E16`'s zero present-day Leo/Nafrece screen time (`CH-02`), `BW-E17` will reintroduce at least one overseas/Nafrece thread (`Leo Millafoden`, `Aisha Khambatta`, `The White Hart` / `Klein` / `Lily`, or `Rose`/`Vipère`/`Nafrece mafia`) impacting Eve's status in Japan. | Zero overseas/Nafrece characters (`Leo`, `Aisha`, `Klein`, `Lily`, `Rose`, `Vipère`, `Catherine`, or mafia agents) appear in present-day `BW-E17` scenes or are actively contacted/introduced as an immediate present-day event. |
