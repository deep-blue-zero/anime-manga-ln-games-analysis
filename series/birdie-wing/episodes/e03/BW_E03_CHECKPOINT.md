---
title: "Birdie Wing — BW-E03 Episode Checkpoint"
artifact_id: BW_E03_CHECKPOINT
artifact_type: episode_checkpoint
series: birdie-wing
episode: BW-E03
season_alias: S01E03
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Three-role reconciliation, prospective forecast adjudication and exit state for BW-E03 (S01E03)"
source_boundary: "BW-E01–BW-E03 (S01E01–S01E03) admitted"
created: 2026-12-12
last_updated: 2026-12-12
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E03 (`S01E03`) Checkpoint

## 1. Episode Admission Receipt & Quarantine Verification

- **Admitted unit:** `BW-E03` (`S01E03`, delayed title card `『２人だけの試合』` `00:05:21.0`–`00:05:23.5`).
- **Primary witness:** `BW-E03-W01` (`Birdie Wing - S01E03.mkv`, `1431.100 s`, H.264 `High 10` `yuv420p10le` `1920x1080` `23.976 fps`, `SHA256=8b0b86972bdb98e3cd8e2915d47a1ce1d4af4c8249fd364aa7bc0e0d866b0a9d`; Japanese `Main FLAC 2.0` `48000 Hz`, `SHA256=aaed7fd44ba334c39d4f790d9918f88095148ac8d3d9d5c1f521cd39d92200fb`).
- **Derived bundle:** `BW-E03-B01` (`571` kept clean `1920x1080` frames, `29` contact sheets, `334` aligned Jimaku SRT cues piecewise-offset `0.0 s` `< 251.985 s`, `-10.0 s` `>= 251.985 s`, 5-window Whisper check; no paired English).
- **Quarantine & boundary integrity:** Cold open `00:00:00.0`–`00:02:26.9`; quarantined OP `Venus Line` `00:02:27.0`–`00:03:56.9`; narrative Part A/B `00:03:57.0`–`00:22:09.9`; quarantined ED illustrations `ヨダカ` (audited text cast/staff cards `F:000757`, `F:000760`, `F:000783`, `F:000784`) `00:22:10.0`–`00:23:39.9` (copyright slate ends `00:23:39.9`). **Excluded `次回予告` (`00:23:40.000`–`00:23:51.100`, `C0332`–`C0334`, `contact_sheet_029.jpg` frames `000786`–`000792`)** was stripped prior to narrative admission and never accessed by any role. Zero access to `BW-E04`–`BW-E25` or the historical private E01 review.
- **Hardware disclosure (`RULE[user_global]`):** H.264 `High 10` (`yuv420p10le`) exceeded RTX 3080 Ti NVDEC 8-bit H.264 capability (`Hardware is lacking required capabilities`), triggering logged CPU-decode fallback across all three roles while `h264_nvenc` handled preview video encoding.

## 2. Three-Role Participation & Inspected Channels

| Role | Model / Context | Inspected Channels & Coverage | Independence & Blind-Order Status |
| --- | --- | --- | --- |
| **Principal & Integrator** | `Gemini 4 Neon (XHigh)` (parent session) | `331/331` safe cues (`C0001`–`C0331`); `27/28` safe contact sheets (`CS001`–`003`, `005`–`028`; `CS004` OP skipped, `CS029` excluded); `31` full-res `1920x1080` frames + 2 ED safe grids; 80-frame `4 fps` H18 burst (`00:21:50`–`00:22:09.75`) + 12-tile batched shot grid; 5 lossless stereo WAV clips + 2 compact mono MP3 slices; direct post-Stage-2 verification of Reviewer's `s2_w3_c0266_c0267.wav`, `s2_h5_stop_roll_4fps.jpg`, `b2b_amane_sig`, `check_amane_h6_sig`, `check_eve_h18`, `grid_titlehunt`, `s2_h9_mouth_4fps`, `F:000280`, `F:000552`, `F:000707`. | Candidate frozen strictly prior to reading the Reviewer's Stage 1 blind log. |
| **Independent Specialist** | `bw_independent_specialist` (`Model: inherit`, isolated subagent) | `331/331` safe cues; `27/28` safe contact sheets; `44` full-res `1920x1080` frames; `21` high-fps burst grids (`<= 23:39.5`); 100% spoken narrative via 14 stereo MP3 slices + 12 lossless `48 kHz` WAV clips. Assigned golf/tournament rules, patronage/access, Japanese audio/SRT audit, and rival explanations. | Full isolation from Principal and Reviewer; read-only on `_bw_worktree`. |
| **Independent Critical Reviewer** | `bw_critical_reviewer` (`Model: inherit`, isolated subagent) | **Stage 1 (blind):** `331/331` safe cues, `27/28` safe contact sheets, full-res frames, 15 continuous narrative MP3 slices + lossless H18 WAV + GPU `h264_nvenc` H18 clip + 10+ targeted high-fps grids (`<= 23:39.9`). **Stage 2 (cross-examination):** Cross-checked both candidates plus 3 additional lossless `48 kHz` WAVs (`s2_w1`–`s2_w3`) and 4 additional `2`–`4 fps` bursts (`s2_h5_stop_roll`, `s2_aoi_1816`, `s2_h9_mouth`, `s2_h14_blue_mouth`). | `blind_order_achieved: true` (Stage 1 log frozen before viewing either candidate); read-only on `_bw_worktree`. |

## 3. Reconciliation of Independent Findings & Reviewer Challenges

### 3.1 Disposition of Adversarial Challenges (`CH-01`–`CH-06`)

| ID | Severity | Challenge Summary | Direct Principal Verification | Disposition |
| --- | --- | --- | --- | --- |
| `CH-01` | **`BLOCKING`** | Both candidates retroactively rewrote frozen forecasts in `BW_E03_ENTERING_FREEZE.md` (erasing Amane from `FC-02` and inventing a hindsight Japanese-schools `FC-04`). | Re-read verbatim `BW_E03_ENTERING_FREEZE.md` lines 60–63; confirmed drift in both drafts. | **`ADOPTED IN FULL`** — Verbatim frozen forecasts adjudicated below (§5); Raiō/`灘南` recorded as unpredicted narrative expansion. |
| `CH-02` | **`MATERIAL`** | `C0267` (`＜突き放す！＞`) is **Eve**, not Aoi; Principal line 26 grouped Eve's `C0031`/`C0033`–`C0034` under Aoi; Specialist omitted `C0300` (`亜室麗矢`) and hedged `C0287` (`Klein` → `Eve`). | Directly listened to `s2_w3_c0266_c0267.wav` (`C0266` Aoi → `C0267` Eve) and checked `F:000617`, `CS022`, `prin_aud_h17_rose.mp3`. | **`ADOPTED IN FULL`** — Corrected `C0267`, `C0031`/`C0033`–`C0034`, `C0287`; preserved `C0300` Amuro catch. |
| `CH-03` | **`MATERIAL`** | Specialist's "3-day / 54-hole" calendar claim contradicts `一昨日` pre-tournament practice and Day-1-night → `前日 夜` flow. | Cross-checked `BW-E02 F:000637` (`-7`), `BW-E03 F:000167` (`-9`), `前日 夜`, `C0045`, `C0134`, `C0139`, `C0245`. | **`ADOPTED IN FULL`** — Retracted "3-day/54-hole"; logged `-7` vs. `-9` cross-episode seam; tournament length `OPEN`. |
| `CH-04` | **`MATERIAL`** | Three golf/equipment fixes: `パッくん` is Aoi's yellow ball (not headcover); no-caddie carry-your-own-bag U15 format + Amane's silent two-hand gallery signals; Hole 5 is a `>2 s` crest dead-stop → forward gravity slope roll (not backspin). | Directly inspected `F:000400`, `F:000707`, `b2b_amane_sig`, `check_amane_h6_sig`, `s2_h5_stop_roll_4fps.jpg`. | **`ADOPTED IN FULL`** — All three mechanics and hand signals locked in [BW_E03_DEEP_READING.md](BW_E03_DEEP_READING.md) §4. |
| `CH-05` | **`MATERIAL`** | `[lion crest] Arios` count is `12` (not `8`); add `7 DANI YANG (-1)`; fix Specialist `F:000549`/`F:000552` swap; restore Lily's `RX-78-2` Gundam build (`CS012`), Aoi chest-clutch (`CS012`), `Ἀθηνᾶ` putter shaft, calm Eve H18 putt, Rose dual-epithet bridge, Anri `うち`, Hélène name order. | Directly verified `F:000280`, `check_eve_h18`, `grid_titlehunt_0519_0531.jpg`, `F:000549`, `F:000552`. | **`ADOPTED IN FULL`** — Integrated across reading and all ledgers (`BW-CL-0006` = `12` contexts). |
| `CH-06` | **`MINOR`** | Complete `27` multi-speaker single cues (incl. 3-voice `C0274`) + `2` dual-register cues; unsubtitled Haruka `うん！`, swing grunt, munching; exact OP end `00:03:56.9` & copyright end `00:23:39.9`; H18 shattering sting (`00:22:03`) + rim-contact nuance; clean receipt filenames. | Verified against direct audio & Stage 2 grids. | **`ADOPTED IN FULL`** — Incorporated cleanly across reading, source register, and ledgers. |

### 3.2 Mutual Cross-Check & Reviewer Stage 1 Self-Corrections (`PRESERVE`)
- Reviewer's Stage 2 lossless `48 kHz` WAV + `1920x1080` re-verification **confirmed Principal and Specialist correct** (explicitly retracting Reviewer's Stage 1 MP3/small-tile blind readings) on four key points: (1) `5/5` Bullet calls (`C0027`, `C0204`, `C0234`, `C0250`, `C0257`) carry genuine internal-monologue chamber reverb + closed/static lips (`s2_w1_bullets_plus_ref.wav`, `s2_h9_mouth_4fps.jpg`, `prin_6checks_lossless.wav`); (2) `C0164` is unmistakably spoken **`あたし`** (`prin_6checks_lossless.wav`, `s2_w2_c0164_atashi.wav`), refining `BW-CL-0008`; (3) `F:000752` visually matches **Rose Aleon's** tailored jacket and swept hair silhouette while leaving causality strictly `OPEN`; and (4) Eve's borrowed bag bears **`[pink rose shield crest] Rose`** (`F:000176`, `F:000528`).

## 4. Escalated Audiovisual Obligations Closed in `BW-E03`

1. **Hole 18 Climax Horseshoe Lip-Out & Backlit Flash (`00:21:46`–`00:22:09.8`, `BW-E03-EV-013`):** Closed via 4–6 fps bursts (`prin_h18_grid0/1/2.jpg`, `b7_h18_climax_6fps`), GPU `h264_nvenc` clip (`rev_climax_h18.mp4`), and lossless `48 kHz` stereo WAV (`prin_aud_h18_climax.wav`, `aud16`). Overturned initial contact-sheet thumbnail ambiguity: Aoi's ball horseshoes around the left-front rim and stops motionless outside the cup with shattering sting at `00:22:03` and zero cup-drop rattle.
2. **Hole 5 Gravity Slope Roll, Hole 9 Pin-Bank `Green Bullet` & Amane Hand Signals (`BW-E03-EV-006`, `EV-008`, `EV-009`):** Closed via `4`–`6 fps` bursts proving `>2 s` dead stop + forward slope roll on Hole 5 (zero backspin), calibrated pin-bank drop on Hole 9, and Amane's silent two-hand gallery signals.
3. **Internalized `5/5` Bullet Calls, `C0164` `あたし`, `C0267` Eve & `C0300` Amuro (`BW-E03-EV-014`):** Closed via lossless `48 kHz` WAVs and `4 fps` mouth checks.

## 5. Prospective Forecast Adjudication (Verbatim Against `BW_E03_ENTERING_FREEZE.md`)

| Forecast ID | Verbatim Frozen Summary (`BW_E03_ENTERING_FREEZE.md`) | Adjudication | Basis |
| --- | --- | --- | --- |
| `BW-E03-FC-01` (`High`) | Explains Eve's Final Day Group 6 entry (Catherine/Rose mechanism, eligibility/replacement, or tournament structure) and depicts active Final Day play by Eve and/or Aoi. | **`CONFIRMED`** | Cold open explains Catherine's main-sponsor `特別招待枠` + Rose's `"例の件"` (without replacing Hélène, active at `-2`); full Final Day play depicted for both protagonists (`BW-E03-EV-001`–`EV-013`). |
| `BW-E03-FC-02` (`High`) | Amane discovers Eve in U15 field and actively intervenes, investigates Catherine/officials, or tries to manage Aoi's focus and 7-stroke lead around Eve. | **`CONFIRMED` (focus-management disjunct only)** | Amane discovers `Eve Aleon` on her tablet (`C0042`–`C0047`) and manages Aoi's focus/motivation via silent gallery hand signals (`C0058`–`C0060`, `C0168`–`C0170`); does **NOT** investigate Catherine/officials or try to block Eve. |
| `BW-E03-FC-03` (`Medium`) | Eve's Final Day play either clashes with formal tournament rules/conditions or converges in score/course with Aoi (including new club, variant, or limit). | **`CONFIRMED` (convergence/variant/limit disjunct)** | Direct scoring & Hole 18 convergence, borrowed full bag, new `渾身のブルー・バレット` variant (`C0234`, `C0250`), and stamina/Par-3 limits (`C0291`–`C0292`, `F:000549`); **zero** formal rules breach/penalty occurs. |
| `BW-E03-FC-04` (`Medium`) | Reveals concrete terms/obligations/underworld stakes of Eve's Rose/Catherine debt, or introduces Catherine directly on screen. | **`CONFIRMED` (Catherine-appearance disjunct only)** | Catherine (`カトリーヌ`/`マダム`) appears directly on screen (`00:00:12`–`00:01:29`); concrete obligations of `"例の件"` remain strictly **withheld / `OPEN`** (`C0014`, `C0021`–`C0022`). |

*(Unpredicted narrative expansion noted separately: introduction of Raiō Girls' Academy and rival powerhouse `灘南体育女子学園` watching the livestream.)*

## 6. Exit State & Next Authorized Unit

- **Accepted high-water mark:** `BW-E03` (`S01E03`) reconciled across all three independent roles and all cumulative ledgers (`BW-CT-007` updated, `BW-CT-008`, `BW-TQ-007`–`008`, `BW-AC-007`–`008`, `BW-PS-013`–`018`, `BW-RL-012`–`016`, `BW-E03-EV-001`–`014`, `BW-CL-0001`–`0012`).
- **Next permitted and candidate operation:** `BW-E04` (`S01E04`), proceeding directly under active `continuous_sequential` authorization (`confirmation_between_units: false`) after local commit verification.
