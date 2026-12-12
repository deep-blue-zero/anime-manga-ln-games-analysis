---
title: "Re:Creators — E14 Atomic Episode Transaction Checkpoint (RC-GEMINI-NEON)"
artifact_id: RC_E14_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E14
source_id: RC-BD-ENC01-E14
derivative_id: RC-AVMIRROR-E14
admitted_horizon: E14
version: "1.0-RC-GEMINI-NEON"
status: draft_noncurrent
authority_generation: RC-GEMINI-NEON
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
transaction_state: ACCEPTED_PROVISIONAL_PRIVATE_RUN
created: 2026-12-10
---

# Re:Creators — E14 Atomic Transaction Checkpoint (`RC-GEMINI-NEON`)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E13` (`RC_E13_TRANSACTION.md`, `validate_episode_closeout.py 13` `PASSED`, `0` quarantine leaks).
- **Source & derivative lock:** `RC-BD-ENC01-E14` (`sha256: b006fcb1f1e01f88f980922f659dc91f95b9a2a366c3a080d2ad56c795cd1bdf`, `303,370,711` B, `1422.012s`, **`4` chapters** empirically verified: `Ch01` direct OP2 `0.000–91.008s` [ZERO cold open], `Ch02` A-part `91.008–742.992s`, `Ch03` B-part `742.992–1330.996s`, `Ch04` direct ED2 `1330.996–1422.012s` [ZERO post-ED coda, `1.001s` closing pure black + `3.155s` silence], `662` clean 1080p frames, `34` contact sheets) -> `RC-AVMIRROR-E14` (`RC_E14_av_mirror.mp4`, `63.33 MB` / `66,407,703` B, `1422.005s`, `sha256: 94ffae75119e8e99082d465709253b0f6cb1b48bd372de857280b7586a643be9`, zero-copy CUDA `av1_cuvid -> scale_cuda -> h264_nvenc` on RTX 3080 Ti, `103.53s` encode; clock residual `0.0000s`, `r = 0.99912–0.99993`; canonical 48 kHz lossless FLAC `sha256: 7a45f58b2b192b69bac85803f9d1c5fed8184cc9f8398a19b33dc48464eb28d6`).
- **Text-layer audit (`RC-GAP-0001`):** `0/324` `Supplied_Japanese`, `324/324` `Whisper_ASR` audited directly on lossless FLAC + `0.5x`/boosted passes. `C001` & retry `ep14_opening_retry_6_22.json` refuted as OP2 music hallucinations; `C002` excluded as quarantined OP2 lyric bleed; `C161` `"の"` refuted as Marine distress breath; `om0090` & `om0297` resolved as CN subtitle splits; **`om0119` (`~554.0–555.4s`) resolved as genuine untranscribed `TACプロダクツ` producer stutter `[AO: うわっ、ちょ、ま]`**; `3` unindexed `女子中学生` exclamations (`1289–1296s`) and `星河ひかゆ`'s unindexed **`[AO: えっ]` (`1326.85–1327.15s`, `-20.08 dBFS`)** recovered; `7` major CN mistranslations (`C073`, `C162`, `C174`, `C192`, `C302`/`C304–305`, `C315`) documented. Zero promotion of `AO` or `Whisper_ASR` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` passed with **`0` quarantine leaks across ALL 8 working files AND all 6 canonical closeout outputs**. `Ch01` (OP2) and `Ch04` (ED2) artwork & lyrics 100% excluded (song/artist/cast/staff verified strictly via luminance-masked white text). Newly certified `E14` `FRM`/`TXT` unlocks: **`平成29年1月6日` (`2017/01/06`)** Cabinet binder (`TG-56`, `創作物に関する官民連携協力大綱`), `ELIMINATION CHAMBER FESTIVAL / エリミネーション・チャンバー・フェス` (`1/14`, `4/22`, `5/20`, `6月末日`, `7/23` `NISSAN STADIUM`), `ボーダーワールド・コロッセオ`, `TAC|プロダクツ`, `KUNIKA VISION` `7`-franchise slate omitting `まみか`, **workroom whiteboard (`613.8–615.0s`) newly certifying printed `板額` and `ギガスマキナ`** (plus `アイオーン`, `アースメリア`, `架空東京`), `#14 ぼくらが旅に出る理由`, OP2 `"sh0ut"` (`SawanoHiroyuki[nZk]:Tielle & Gemie`, `澤野弘之`/`Tielle`), ED2 `"ルビコン"` (`三月のパンタシア`, `aokado`/`ゆうゆ、aokado`), and **`RC-CHAR-0030` = `星河ひかゆ` (`CV 夏川椎菜`, credited strictly on `Ch04` Cast Card 2; ZERO origin work, creator, abilities, or Latinization disclosed)**. Zero access to `E15`–`E22`.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 10,963 | `62afec5d20fb62af083dfa485d2e66fae1751fc803b6c956add842118c7fc4b9` | `2026-12-10T04:11:38Z` | `N/A` (pre-exposure) |
| Role C — AV & Character | `c5f0e0e8-76ca-4e34-9b7d-979186f3d02b` | `03_specialist_av_character_frozen.md` | 55,373 | `06539a9b52e84e8f6533ee59b9bfde70e2c79de878a3ab543b10d5717d153fab` | `2026-12-10T04:28:11Z` | **`true`** |
| Role B — Source-Language & Causal | `9dd7040c-3d78-485f-9279-b080fa09dce8` | `02_specialist_lang_causal_frozen.md` | 57,971 | `bb69bea7d677baf29ac7c7363301c4f9219936962737193bddf0ec53c395ebba` | `2026-12-10T04:40:12Z` | **`true`** |
| Role A — Principal AV Analyst | `e790619c-be30-4b28-ae1e-f7eec7c67847` | `01_principal_observation_log.md` | 52,913 | `8fec06d911d3ac8a8aad96a5f5c3c29259f990e1c9a325e905d518f511b0068b` | `2026-12-10T04:41:14Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `e790619c-be30-4b28-ae1e-f7eec7c67847` | `01_principal_draft_reading.md` | 37,480 | `d2b3ea45337da37691d5d1af02876814a835d8462b795f77633550aa421dbfc4` | `2026-12-10T04:41:14Z` | `N/A` (principal) |
| Role A — Neutral Packet | `e790619c-be30-4b28-ae1e-f7eec7c67847` | `01_neutral_observation_packet.md` | 17,287 | `0d9dd67a139239ebde379a896dfa9a4ac2f8ed787d2f90458a80316172b1d5f5` | `2026-12-10T04:41:14Z` | `neutral_verified: true` |
| Role A — Withheld Queue | `e790619c-be30-4b28-ae1e-f7eec7c67847` | `01_withheld_adjudication_packet.md` | 26,448 | `896137ebfc20f187964f8e80c70135233cb712323760be9a40c2276bbe7b3d58` | `2026-12-10T04:41:14Z` | `withheld_until_stage2` |
| Role D — Critical Reviewer Stage 1 | `93fab5b3-817d-4b22-8ff3-8b209f38de0f` | `04_reviewer_stage1_blind_frozen.md` | 58,830 | `1100fb53841858053e027910c31bb591e70168f03b2d267d20f13ce80c81470a` | `2026-12-10T05:06:47Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `93fab5b3-817d-4b22-8ff3-8b209f38de0f` | `04_reviewer_stage2_adjudication.md` | 32,330 | `7cf4f697b611d135461c8fa44934cb236f1481204db36b2fa5360acb24805df4` | `2026-12-10T05:16:24Z` | `stage2_post_freeze` |

*(Direct Integrator eyewitness spot-checks independently verified `dossier_98p9.jpg` [`平成29年1月6日`/`TG-56`], `kunika_500p5.jpg` [`7` logos omitting Mamika + ticker], `whiteboard_614p5.jpg` [`板額` & `ギガスマキナ` verbatim], and `titlecard_1329p5.jpg` [`#14 ぼくらが旅に出る理由`].)*

## 3. Queued-Claim Adjudications & `PRC-E14-01`..`14` Mandatory Repairs Summary

- **Transition distribution (`Q-E14-01..14`):** **`PRESERVE: 3`** (`Q-E14-01`, `03`, `14`), **`STRENGTHEN: 4`** (`Q-E14-04`, `05`, `10`, `12`), **`REVISE: 7`** (`Q-E14-02`, `06`, `07`, `08`, `09`, `11`, `13`), `DOWNGRADE: 0`, `REJECT: 0`, `OPEN: 0`.
- **Entering & carried forecasts (`33/33` strictly canonical vocabulary, `PRC-E14-12` reconciled):** Primary `RC-FC-0065` **`STRENGTHEN`** (resolved -> `0072`), `0066` **`STRENGTHEN`** (`OPEN`), `0067` **`STRENGTHEN`** (`OPEN`), `0068` **`STRENGTHEN`** (`OPEN`), `0069` **`PRESERVE`** (`OPEN`); carried `OPEN` (`28` items): `0060`/`0063` **`STRENGTHEN`** (`OPEN`); `0026`/`0028`/`0037`/`0039`/`0044`/`0048`/`0049`/`0050`/`0053`/`0058`/`0062`/`0064` **`REVISE`** (`OPEN`); `0029`/`0031`/`0034`/`0036`/`0040`/`0042`/`0046`/`0051`/`0052`/`0054`/`0055`/`0057`/`0059`/`0061` **`PRESERVE`** (`OPEN`). New prospective forecasts **`RC-FC-0070`..`0074`** frozen for `E15+`.
- **Stage 2 verdict (`REVISE` — ALL `14` mandatory repairs `PRC-E14-01`..`14` executed and verified prior to commit):**
  1. **`PRC-E14-01`–`03` (Speakers, Exact PCM Peaks & Surveillance/Sound Credits):** Fixed `136–144s` 5th figure & `C010`/`C013` speaker to **`菊地原亜希` (`RC-CHAR-0017`)**; locked exact PCM `argmax` peaks **`157.9489s`** (`-0.1616 dBFS`, Kikuchihara slap) & **`752.1674s`** (`-2.5733 dBFS`, **`八頭司遼` binder-clip snap**, replacing `~804.5s` paper toss); locked `378.0s` `3×3` wall to `アルタイル` + `ブリッツ` ONLY and `音響監督 明田川仁` (`Ch01 55s`) vs. `音響効果 小山恭正` (`Ch04 1384s`).
  2. **`PRC-E14-04`–`08` (Workroom Attribution, Sketch & Newcomer Details):** Fixed `C124` speaker to **`松原崇`** (`RC-CHAR-0008`, anchoring Yatoji's first spoken line at `C152–153`), Marine's `628.8s` rough sketch to **`セレジア` & `メテオラ`** (not Charon), `C154` speaker to **`中乃鐘昌明`** (`RC-CHAR-0015`) + `C161` = `まりね` + `C200–201` = `松原崇`, `Q21` silent reader & `C265` (`これは…`) to **`中乃鐘昌明`** (`松原` speaks `C266–267`; `[AO: これ、いきですよ]` non-`TXT`, `880.0s` paper kick logged), and added **`星河ひかゆ`'s brown puppy on red leash (`1311.0–1311.7s`)**, Mirokuji fan wave, `3` `女子中学生` street exclamations + passing street `母親` (`森なな子`, NOT `RC-CHAR-0005`), and exact `[AO: えっ]` timestamp **`1326.85–1327.15s` (`-20.08 dBFS`)**.
  3. **`PRC-E14-09`–`14` (CN Divergences, §15.6 Hygiene, Rival Hypotheses, Forecasts & Craft Retention):** Preserved `7` CN divergences (`C073`/`162`/`174`/`192`/`302`/`304–305`/`315`), `C289` `描くべきだ`, `500.5s` LED ticker, `510.2s` bookstore, `516.2s` `@ECFes_official`, `569.5s -> 613.8s` whiteboard evolution; cleaned `RC-KNOW-0091`/`0092`, explicitly labeled Character-Over-Audience gap (`RC-KNOW-0093`), decoupled `RC-KNOW-0094` & added **`RC-KNOW-0096`** (`RC-CHAR-0030` arrival blindness); locked hedged modals in `RC-WORLD-0066` & added **Altair deliberate-summoning rival hypothesis (`RC-WORLD-0058`)** to `RC-WORLD-0068`; reconciled all `6` forecast splits; preserved Role C's `7`-KA / `ZEAL VISION` economy, `42.5%` `M0` silence architecture, `43s` museum pillow-shots + Blitz cutaway, and `4` rival interpretations; verified `0` quarantine leaks.

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1), Analytical Prose (§2–§5), and Ledgers: `INTENTIONAL_CONCEALMENT_PRESERVED` upheld with **`0` quarantine leaks across all 8 working files and all 6 canonical closeout outputs**; immutable `RC-CHAR-0001..0029` preserved with **`0` scrambled IDs** and sole new differentiated role **`RC-CHAR-0030` (`星河ひかゆ`, `CV 夏川椎菜`)** admitted; all `10` new `RC-STATE-0121..0130` rows strictly single-subject; all `10` new `RC-REL-0152..0161` rows strictly single-direction `A -> B`; bounded named-subject lists enforced across `RC-KNOW-0091..0096` (zero unbounded `関係者` knowers); canonical adjudication vocabulary strictly enforced across all `33` forecasts.

## 5. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE`; `TXT` `PARTIAL_LIMITATION` (`0/324` `Supplied_Japanese`, `324/324` audited `Whisper_ASR`, `4/4` `asr_corrections` retries resolved including `om0119` untranscribed speech, `7` major CN divergences exposed; certified official Japanese `TXT` remains open claim-specific limitation `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md` (`v1.13-RC-GEMINI-NEON`): **`RC-CHAR-0030` (`星河ひかゆ`, `CV 夏川椎菜`)** added + `E14` `15`-header/`22`-VA cast note (`板額` & `ギガスマキナ` `FRM`-certified on `RC-CHAR-0010`/`0016`); `RC-STATE-0121..0130`; `RC-REL-0152..0161`; `RC-WORLD-0065..0068`; `RC-KNOW-0091..0096` (next qualification reassessment remains Tranche 3 **`E18`**).
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md` (`v1.13-RC-GEMINI-NEON`): `RC-EV-0137..0150`; `RC-CL-0124..0137`; canonical adjudications of `RC-FC-0065..0069` + all `28` carried `OPEN` forecasts; `RC-FC-0070..0074` frozen for **`E15`**.
  - `RC_SOURCE_REGISTER.md` (`v1.13-RC-GEMINI-NEON`): registered `RC-AVMIRROR-E14` & verified Japanese audio language across `Ch02`/`Ch03` + masked OP2/ED2 credits (`4`-chapter layout, zero cold open, zero post-ED coda).
  - `CURRENT_STATE_AND_CORPUS_MAP.md` (`v1.13-RC-GEMINI-NEON`): high-water mark advanced to **`E14`**; next authorized sequential operation **`E15`**.
