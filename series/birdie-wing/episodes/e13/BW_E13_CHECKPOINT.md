---
title: "Birdie Wing — BW-E13 Checkpoint"
artifact_id: BW_E13_CHECKPOINT
artifact_type: episode_checkpoint
series: birdie-wing
episode: BW-E13
season_alias: S01E13
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Transaction coverage, independent reconciliation, dispositions and exit state for BW-E13 (S01E13, Season 1 Finale)"
source_boundary: "BW-E01–BW-E13 (S01E01–S01E13) admitted"
created: 2026-12-12
last_updated: 2026-12-12
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E13 Checkpoint (`S01E13`, Season 1 Finale)

## 1. Witness coverage, quarantine & decode log

- **Canonical episode / witness:** `BW-E13` / `S01E13` (`『女子の部屋割りって 結構大事なことだと思うの』`), `BW-E13-W01` (`Birdie Wing - S01E13.mkv`, `1421.090 s`, `1,135,627,419` bytes; Stream 0 H.264 `High 10` `yuv420p10le`, `1920x1080`, `23.976 fps`, `SHA256=aa5a7f91…`; Stream 1 Japanese `Main FLAC 2.0`, `48000 Hz`, stereo, `SHA256=b5e663ad…`; Jimaku Japanese SRT entry `6978`, `350` cues `C0001`–`C0350`, piecewise `0.0 s` `< 213.980 s` / `-10.0 s` `>= 213.980 s`).
- **Pre-exposure freeze & quarantine verification:** [BW_E13_ENTERING_FREEZE.md](BW_E13_ENTERING_FREEZE.md) frozen prior to any narrative exposure (`0` post-`BW-E13` files touched; `0` exposure to historical `S01E01` review). Verified directly at `1080p` and `4 fps` that `BW-E13-W01` has **zero `Preview` chapter, zero `次回予告` cues, and zero Season 2 teaser**: final non-black frame `000831` (`00:23:40.000`) is the standard ED moonlit-water production card (`製作 BN Pictures / テレビ東京` / `©BNP/BIRDIE WING Golf Club`) cutting cleanly to digital black silence (`1419.5`–`1421.090 s`, `rms=0.000000`).
- **GPU decode / encode audit (`RULE[user_global]`):** All three roles independently ran `-hwaccel cuda` first on `Birdie Wing - S01E13.mkv`, logged the exact RTX 3080 Ti NVDEC H.264 `High 10` refusal (`Hardware is lacking required capabilities`), switched transparently to batched CPU video decoding (`<= 2` concurrent jobs), and used GPU `h264_nvenc` (`-vf format=yuv420p`) for continuous motion preview MP4s.
- **Escalation state:** `VIDEO_TARGETED_ESCALATION` — **CLOSED** across all `3` roles (`100%` `350` SRT cues, `100%` `26/26` contact sheets, `100%` continuous spoken stereo audio, `33` combined `48 kHz` lossless WAVs across roles, `12` GPU `h264_nvenc` MP4 clips, `26` high-FPS `2`–`6 fps` forensic grids, `100+` `1080p` stills/crops including all `25` distinct ED credit cards).

## 2. Independent multi-agent participation & blind order

| Role | Model / Context | Prior Exposure Boundary | Direct Witness Coverage | Independence Status |
| --- | --- | --- | --- | --- |
| **Principal & Integrator** | `Gemini 4 Neon (XHigh)` | Committed `BW-E01`–`BW-E12` + frozen `BW_E13_ENTERING_FREEZE.md` | `100%` dialogue (`C0001`–`C0350`), `26/26` contact sheets, `10/10` continuous stereo MP3s (`a01`–`a10`), `10` lossless `48 kHz` WAVs (`w01`–`w08` + `2` arbitration WAVs), `15` high-FPS grids (`2`–`6 fps`), `72` `1080p` stills/bundle JPGs/crops | Frozen pre-reconciliation (`principal_candidate.md`) strictly before opening any subagent artifact |
| **Independent Specialist** (`bw_independent_specialist`, `37a500ad-8c52-4170-b2de-d03eb4d50222`) | `Model: inherit` (fresh isolated context; per-subagent reasoning unexposed) | Committed `BW-E01`–`BW-E12` + `BW_E13_ENTERING_FREEZE.md` | `100%` `spec_dialogue.txt`, `26/26` contact sheets, `8/8` continuous audio slices, `14` lossless `48 kHz` WAVs, `4` GPU `h264_nvenc` MP4 clips, `8` `4`–`6 fps` grids, `50` `1080p` stills & ED cards | 100% blind to Principal & Reviewer (`spec_e13_report.md`); read-only on worktree |
| **Independent Critical Reviewer** (`bw_critical_reviewer`, `d9dce5ef-b426-4a60-8c2e-2e8fa45e2667`) | `Model: inherit` (fresh isolated context; per-subagent reasoning unexposed) | Committed `BW-E01`–`BW-E12` + `BW_E13_ENTERING_FREEZE.md` | Stage 1: `100%` `rev_dialogue.txt`, `26/26` contact sheets, `7` MP3s + tail WAV, `11` lossless `48 kHz` WAVs, `8` GPU `h264_nvenc` MP4s, `25` ED cards. Stage 2: `12` arbitration grids, `7` `1080p` stills, `3` additional `48 kHz` WAVs, `w01` RMS timeline | **`blind_order_achieved: true`** (Stage 1 `reviewer_blind_obs.md` frozen before Stage 2 packet; Stage 2 `reviewer_stage2_critique.md` audited both candidates & issued transparent Stage 1 self-retractions) |

## 3. Reconciliation of Stage 2 challenges (`CH-01`–`CH-12`) & dispositions

| ID | Severity | Finding / Dispute | Principal Disposition & Verification |
| --- | --- | --- | --- |
| `CH-01` | **HIGH** | Cold-open kiss (`01:30.17`–`01:31.50`): Specialist claimed lip-to-lip contact (`c01`/`g03`), tempting a post-hoc flip; Reviewer proved via `1080p` coordinate overlay (`kiss_90_20`–`91_50`) & `w01` RMS timeline that Aoi stays stationary (`X_lips≈36%–39%`) while Eve kisses **Aoi's LEFT CHEEK** (`X≈27%–29%`, `~0.9 s` hold) and `01:31.33` is a single 2D-parallax pullback frame (`la bise`, `C0028`–`C0029`). | **`ADOPTED / PRESERVED`** (`100%` confirmed on Principal's own `arb_kiss_6fps.jpg` Row 1–3 pixel geometry; Specialist lip-to-lip rejected). |
| `CH-02` | **HIGH** | Closing scene (`C0337`, `C0344`, `C0345`): Reviewer Stage 1 misattributed `C0337`/`C0345` to Amane and called `C0344` lip-synced aloud; direct arbitration (`arb_c0337_kamui.jpg`, `arb_c0344_c0345.jpg`, `arb_c0345_1080p.png`, `w08`) proved `C0337` = **Aoi**, `C0344` = static frozen grin (`0` syllable lip-flapping), `C0345` = **`100%` Ichina** (`藤田 咲`, no glasses). | **`ADOPTED`** (Reviewer Stage 1 unconditionally retracted; Principal, Specialist & SRT preserved). |
| `CH-03` | **HIGH** | Principal missed **Raiō R2 Match 8 `7H` Foursomes Rule 22.3 Odd/Even Tee-Order Violation** (`1H` odd Eve honor tee `C0111` vs. `7H` odd Eve `７番の第２打` `C0197` + Aoi S3), independently caught by both Specialist & Reviewer. | **`ADOPTED`** (integrated into Reading §3.2, `BW-CT-021`, `BW-CL-0032` with both rival explanations preserved). |
| `CH-04` | **HIGH** | Telephone POV & bandpass EQ (`C0321`–`C0333`): `3/3` confirm SRT drops `📱` on still-filtered `C0324`–`C0325`; `arb_phone_cuts.jpg` + `arb04` prove camera holds in Seira's office throughout `C0330`–`C0333` (Date speakerphone `「…」`, Seira `ええ` dry). | **`ADOPTED`** (Reviewer Stage 1 retracted on `C0331`–`C0333`; `3/3` SRT `📱` defect on `C0324`–`C0325` locked). |
| `CH-05` | **HIGH** | Principal misread Nadaminami's intermediate `370yds` hole (`000521`) as `9H`; `arb_nada_sign_1080p.png` & `arb12` prove **`8H 370yds`** (even), keeping Nadaminami `100%` Rule 22.3 compliant (`7H` odd Kaede; `8H`/`10H` even Mizuho). | **`ADOPTED`** (revised from `9H` to `8H 370yds` across all records). |
| `CH-06` | **HIGH** | Uncaptioned `16:31.5`–`16:39.5` TV PA (`w_arb_bgtv_1628_1643.wav`) proves **`２回戦 第１６試合… 高知・灘南（なだみなみ）体育女子… １０＆８… パーフェクトゲーム`**, locking Nadaminami at the bottom Final bracket pole, establishing the `11/11` `なだなん` vs. `1/1` `なだみなみ` law, and retracting Reviewer Stage 1's `兵庫` slip. | **`ADOPTED`** (integrated across Reading §3.1, §5.2, `BW-CT-021`, `BW-CL-0032`). |
| `CH-07` | **MEDIUM** | `6 fps` bursts refute Specialist's `"open-mouth"` claim on `C0168` & `C0300` (**clenched white gritted teeth**, while keeping Specialist's wet power-reverb acoustic nuance) and retract Reviewer Stage 1 on `C0143` Kuyō (frozen celebratory grin `1.67 s`, `0` syllable lip-flapping). | **`ADOPTED`** (three-tier acoustic/lip-sync taxonomy locked in Reading §5.2 & `BW-CL-0036`). |
| `CH-08` | **MEDIUM** | Multi-speaker & speaker fixes: `C0017`–`C0019` = **Amane** (fix Principal); `C0060` (`Ichina/Aoi`), `C0061` (`Aoi/Amane`), `C0062` (`Aoi/Eve`), `C0063` (`Eve/Ichina`, `17` unmarked splits) & `C0187` (**Kuyō** `抜けた！` on `burst_h7_bunker_1.jpg`) (fix Specialist); `C0088b` = **Aoi** (retract Reviewer Stage 1); `C0250` = **Amane**. | **`ADOPTED`** (`100%` verified on direct bursts/WAVs). |
| `CH-09` | **MEDIUM** | Fix Specialist Match Play errors: `"5 UP dormie 6"` is self-contradictory (`dormie 6` = `6 UP`), and `C0198` (`取れてたホール`) permits `3W/3L/1H`, `2W/2L/3H`, or `1W/1L/5H` across `H7`–`H13` (not uniquely `3W/3L/1H`). | **`ADOPTED`** (clean `net 0` + valid dormie math preserved). |
| `CH-10` | **MEDIUM** | Refute Specialist line 164: `レオ・ミラフォーデン` was already credited in `BW-E01` ED (`F:000804`), making `BW-E13` strictly first **SPOKEN** surname; retract Reviewer Stage 1 Rainbow Bullet color drift (`Blue, Red, Green, Yellow, Purple`) and bunker landing shorthand. | **`ADOPTED`** (`100%` aligned with committed `BW-E01` & freeze). |
| `CH-11` | **LOW** | Soften `"< 2-year clock"` (`C0258`) to non-quantified rejection of a 2-year timetable; fix Specialist `C0318` speaker wording (`Date` says `あんたの娘たち`, `Seira` says singular `私の娘`); transcribe overlapped `C0273` BG barb conservatively as `やる気なし[…]`; standardize Tournament Days `2/3/4` vs. Seeded Play Days `1/2/3`. | **`ADOPTED`** (applied cleanly throughout). |
| `CH-12` | **LOW** | Update existing **`BW-TQ-021`** (`In the Zone`, avoiding duplicate), shift new `BW-E13` techniques to **`BW-TQ-027`–`028`**; soften Kōran `8&7` hand-clasp causal line; preserve `4/4 CONFIRMED` forecast verdicts (`FC-04` Branches a & c explicitly un-triggered). | **`ADOPTED`** (exact ledger IDs & verdicts locked). |

## 4. Accepted exit state & unresolved Season 1 frontier

- **Committed high-water mark upon transaction commit:** **`BW-E13` (`S01E13`, Season 1 Complete)**.
- **Longitudinal counters at Season 1 close:** `[lion crest] Arios` = **`13`** (`0` across `BW-E07`–`BW-E13`); named Rainbow Bullet colors = **`5/7`** (`Blue, Red, Green, Yellow, Purple`; `2` `OPEN`); Aoi's `48`-in driver = `0` in `BW-E12`–`E13`; Kinue left-arm sling intact (`3/3` in `BW-E13`); `BW-CT-021` `OPEN` entering Tournament Day 4 Quarterfinals (`Raiō` vs. `神威女子`; `Kōran` projected SF; `Nadaminami` projected Final).
- **Material open questions carried into Season 2 (`BW-E14`–`BW-E25`):**
  1. Exact medical diagnosis, prognosis, and timeline of Reiya Amuro's concealed physical condition (`時間がないんだ` / `亜室の体のこと`), and whether Aoi, Eve, or Kinue learns of it.
  2. Shared past of the older generation (**Seira Amawashi, Reiya Amuro, Akihiro Date, Kazuhiko Hodaka, Leo Millafoden**) and exact referent(s) of Date's anti-Amawashi indictment (`“天鷲”ってヤツは… どんだけ人の人生 狂わせれば気が済むんだよ！`).
  3. How Amuro learned Eve trained under Leo Millafoden, and when/how the unexploded **`Evangeline F. Kimishima = Eve Aleon`** firewall detonates for Seira, Gōzō, Kutsugi, Date, or Nadaminami.
  4. Causal origin of Mizuho Himekawa's Kazuhiko-identical golf (obsessive footage study vs. undisclosed direct tutelage) and Stage 2 knockout outcomes (`Kamui` QF → `Kōran` SF → `Nadaminami` Final; remaining `2/7` Rainbow Bullets & `48`-in driver).
  5. Unresolved Nafrece & Season 1 carryovers: Eve's pre-amnesia origins (`KIMISHIMA`, `F.`, unremembered Japanese fluency, childhood fire), Rose Aleon's post-gunshot survival (`BW-E08`), Catherine's hitmen, Leo's `ある男`/`眠っているもの`, Kinue's post-retirement arc, and Haruka Misono's whereabouts.
- **Next governance action:** Immediately upon committing `BW-E13`, conduct the mandatory **Season 1 Architecture Review Checkpoint** (reviewing `BW_ANALYTICAL_METHOD.md`, `BW_SYNTHESIS_ARCHITECTURE.md`, and ledgers for Season 1 methodological/formal gaps and Season 1 monograph-qualification review before admitting Season 2 `BW-E14`).
