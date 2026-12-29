---
title: "Re:Creators — E22 Atomic Episode Transaction Checkpoint (Series Finale & Terminal Qualification Gate, RC-GEMINI-NEON)"
artifact_id: RC_E22_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E22
tranche_position: "TRANCHE_4_TERMINAL_BOUNDARY"
source_id: RC-BD-ENC01-E22
derivative_id: RC-AVMIRROR-E22
admitted_horizon: E22
version: "1.0-RC-GEMINI-NEON"
status: draft_noncurrent
authority_generation: RC-GEMINI-NEON
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
transaction_state: ACCEPTED_PROVISIONAL_PRIVATE_RUN
created: 2026-12-11
---

# Re:Creators — E22 Atomic Transaction Checkpoint (`RC-GEMINI-NEON`, Terminal Sequential Boundary)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E21` (`RC_E21_TRANSACTION.md`, `validate_episode_closeout.py 21` `PASSED`, `0` quarantine leaks).
- **Source & derivative lock:** `RC-BD-ENC01-E22` (`sha256: 570584a82b41a352525683a1a7bf6eb3f66a68ba7d29b9c6f84bc2d0f7d09de7`, `380,783,090` B, `1422.012 s`, **`4` chapters** [`Ch01` Part A `0.000–665.999 s` (NO standalone OP), `Ch02` Part B `665.999–1305.304 s`, `Ch03` pure monochrome white-on-black finale credit scroll `1305.304–1421.003 s` over **`オープニングテーマ　“gravityWall”`** (ZERO OP2/ED2 artwork; lyrics excluded), `Ch04` `1421.003–1422.012 s` (`24` frames exact native 10-bit studio-legal black `Y=64, U=512, V=512`, `-96.019 dBFS` stereo TPDF floor, ZERO post-ED coda, ZERO numbered `#22` title card)], `657` clean 1080p frames, `33` contact sheets) -> `RC-AVMIRROR-E22` (`RC_E22_av_mirror.mp4`, `71.65 MB` / `75,135,521` B, `1422.005 s`, `sha256: 40bb85a614bccd123d73e409ba6b07232125fea860877ad79b7ed72c4a82d34a`, zero-copy CUDA `av1_cuvid -> scale_cuda -> h264_nvenc` on RTX 3080 Ti, `43.46 s` encode; clock residual `0.0000 s`, `r = 0.99868–0.99984`; canonical 48 kHz lossless FLAC `sha256: ebcfcbf71d6026a57f1330da5914a4fb8053787044fb694b8025bd1978d66029`).
- **Text-layer audit (`RC-GAP-0001`):** `0/344` `Supplied_Japanese`, `344/344` `Whisper_ASR` audited directly on lossless 48 kHz FLAC + `0.50x` slowed micro-slices + FFT voicing proof (`C252`). Rejected `C001` (`1.10–2.24 s` phantom Whisper boilerplate over silence/celesta -> `343` valid cues); validated `raw_segment_index 97` exclusion & `C181` repair; resolved `C079` (`締め切り明後日なんだぞ！`), `C080` (`ちんたら`), `C081` (`上等！` + `おーい！法令遵守！`), `C084` (`[AO: あし]` = `アシ` assistants), `C156` (`大人気`, exposing CN `第二弹` homophone error), `C165` (`ズルをしたんだ`), `C187` (`搬送`), `C192` (`先に！`), **`C252` (`[AO: 情熱と切望と]`, FFT-confirmed unvoiced `/s/` refuting ASR `絶望`)**, **`C259` (`[AO: 天命の尽きるまで見続けていたい]`, refuting CN mortality erasure)**, `C283` (`青年部門` `AO` vs. `少年向け部門` poster badge), `C295` (`休載`), `C320–326` (`霜寒の候`, `まりね女史`, triple handoff `颯太 -> メテオラ -> 颯太`), and both CN reference omissions (`#161` `542.4–544.3 s` `ひかゆ` `[AO: いやーっ!!]`; `#336` `1228.5 s` `セレジア` PV onset + `颯太` gasp). Zero promotion of `AO` or `Whisper_ASR` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` upheld with **`0` quarantine leaks across ALL Stage 1, Stage 2, and canonical outputs**. `Ch03` verified 100% pure monochrome white-on-black (`max_chroma_dev = 2`, `0` OP2/ED2 artwork; OP1 `"gravityWall"` lyrics excluded). Newly certified `E22` nomenclature: flagship **100% in-house `TROYCA`** finale (`脚本: 広江礼威・あおきえい`, `絵コンテ: あおきえい`, `演出: 馬川奈央`, `作画監督: 牧野竜一・中井準・松本昌子`, `13` KAs led by `合田浩章・牧野竜一`, `17` billed cast roles, `0` new `RC-CHAR-0037+` minted; historical `RC-CHAR-0007` strictly unmutated `DECEASED 2016/08/23`), `浪花`, `島崎家之墓`, `2017.08.30`, `第62回 講学社漫画賞` (`62TH KOGAKUSHA COMIC AWARD`), `緋色のアリステリア × マジカルスレイヤー まみか 微笑みの花束を君に`, `閉鎖区` Vol. `8` (`2017年11月17日発売`, `両雄、並び立つ！`), `SHUNMA SURUGA`, `[…]メのひかゆは変身ヒロイン！？`, **`2017.11.18`** (`05:16`/`05:28`), **`Piclive` (`Piclive.nt`)** (`親愛なる我が兄弟たち`, `紡がれた未来`, clipped `希望[…]`), `Elemental Symphony of Vogelchevalier 2` PV, and diegetic **`Re:CREATORS`** novel title.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 18,394 | `23d8ef2daa8311e0cec2e1f07f0865d4a5472f5f95ad51125b3e69c92644483b` | `2026-12-11T20:03:03Z` | `N/A` (pre-exposure) |
| Role A — Principal AV Analyst | `6ed9c135-c87f-486d-8e5a-c4a1198de9c2` | `01_principal_observation_log.md` | 49,857 | `df9a05b036a6c41d1d01e72bb6027bc597cdeae91f2cd4919db79fef68a25425` | `2026-12-11T20:28:42Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `6ed9c135-c87f-486d-8e5a-c4a1198de9c2` | `01_principal_draft_reading.md` | 24,590 | `9b3b8edd85c367b006f702bb5b4f2bdae8435f7b14476e745e34ae288fb9757c` | `2026-12-11T20:28:42Z` | `N/A` (principal) |
| Role A — Neutral Packet | `6ed9c135-c87f-486d-8e5a-c4a1198de9c2` | `01_neutral_observation_packet.md` | 11,459 | `188214068825d16a633c791b2b8156d1697c5fb6db0c5aefe615c4e7f87ab747` | `2026-12-11T20:28:42Z` | `neutral_verified: true` |
| Role A — Withheld Queue & §5 Qual. | `6ed9c135-c87f-486d-8e5a-c4a1198de9c2` | `01_withheld_adjudication_packet.md` | 88,906 | `e5773e5804938cb82a9325defa240f6f2d61ca5a0732e3162fa2f988794cd41f` | `2026-12-11T20:28:42Z` | `withheld_until_stage2` |
| Role B — Source-Language & Causal | `70f5be9d-f6a7-439c-996f-e4fdcba44f5c` | `02_specialist_lang_causal_frozen.md` | 66,742 | `5c3837cbbb49f152d807e9ca94191fc9dc5f613c2c6c9f844daef7217a547658` | `2026-12-11T20:28:42Z` | **`true`** |
| Role C — AV & Character | `74001502-fd60-4cb5-873e-b91669022f37` | `03_specialist_av_character_frozen.md` | 81,427 | `8579367a416ac6bf205203f5dd86c71dfa4efa4375fc9fb300d4bad9d9f4e9b5` | `2026-12-11T20:28:42Z` | **`true`** |
| Role D — Critical Reviewer Stage 1 | `2619da9d-4e51-431a-802c-7ba296e13cb7` | `04_reviewer_stage1_blind_frozen.md` | 63,320 | `d9a534d64aca49ec1adf872a03179a668cbc6e411d85fdd2046aeaeed057ab32` | `2026-12-11T20:48:58Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `2619da9d-4e51-431a-802c-7ba296e13cb7` | `04_reviewer_stage2_adjudication.md` | 56,238 | `fd46ee663542854ff4621d9a7785726010babedfe8359109943cb89d6e6f8059` | `2026-12-11T21:02:52Z` | `stage2_post_freeze` |

## 3. Queued-Claim Adjudications, `71/71` Terminal Forecasts, Final Qualification Gate & `PRC-E22-01..08`

- **Transition distribution (`Q-E22-01..12`):** **`PRESERVE: 1`** (`06`), **`STRENGTHEN: 5`** (`02`, `03`, `04`, `05`, `08`), **`REVISE: 6`** (`01`, `07`, `09`, `10`, `11`, `12`), `DOWNGRADE: 0`, `REJECT: 0`, `OPEN: 0`.
- **All `71/71` active forecasts terminally adjudicated in strictly canonical vocabulary (exact set-equality PASS, `0` speculative `E23` forecasts minted):** **`STRENGTHEN: 37`, `REVISE: 25`, `OPEN: 9` (`IRREDUCIBLE_POST_SERIES_OPEN`), `PRESERVE: 0`, `DOWNGRADE: 0`, `REJECT: 0`** — Primary `RC-FC-0105` `STRENGTHEN`, `0106` `STRENGTHEN`, `0107` `REVISE`, `0108` `REVISE`, `0109` `STRENGTHEN`; carried `OPEN` (`66` items): `34` `STRENGTHEN`, `23` `REVISE`, `9` `OPEN` (`0034`, `0046`, `0051`, `0055`, `0057`, `0059`, `0064`, `0078`, `0099`).
- **Independently Audited Final `E22` Full-Series Multi-Character Qualification Gate (`36/36` Registered Subjects — Zero Preselection, `PRC-E22-08`):**
  - **`22` `QUALIFIED_PENDING`:** `18` retained from `E18` (`0001`, `0002`, `0003`, `0004`, `0007`, `0008`, `0009`, `0010`, `0011`, `0013`, `0014`, `0016`, `0017`, `0021`, `0024`, `0025`, `0030`, `0031`) + **`4` ratified Tranche 4 upgrades** (**`0012` `まりね`**, **`0015` `中乃鐘昌明`**, **`0029` `カロン・セイガ`**, **`0036` `シマザキセツナ（被造物）`**) -> all `22` exact quarantine-safe canonical monograph paths locked in `RC_CHARACTER_AND_WORLD_LEDGER.md` §6.
  - **`14` `DEFERRED_EVIDENCE`:** retaining **`0032` `大西にしお`** (Role A borderline upgrade rejected), `0034` `エリナ`, `0035` `シリウス`, and `11` closed single-episode/flashback witnesses (`0` `COMPLETE_AT_BOUNDARY` pending post-`E22` monographs; `0` `REASSESS_AFTER_REVISION`).
- **Stage 2 verdict (`CONDITIONAL_PASS_PENDING_REPAIRS` — ALL `8` mandatory repairs `PRC-E22-01..08` executed prior to commit):**
  1. `PRC-E22-01`–`02`: Replaced all `Pictor` -> `Piclive` (`Piclive.nt`), fixed Billboard #4 -> `[…]メのひかゆは変身ヒロイン！？`, kept clipped `希望[…]`, locked epilogue date `2017.11.18`.
  2. `PRC-E22-03`–`04`: Excluded `1061.4–1077.1 s` optical cross-dissolve; locked `245`/`244` audited narrative shots (`ASL 5.326 s`), `4` cross-dissolves, `27` unbroken long takes `>= 10.000 s` (`425.736 s`, `32.6%`, max `LT-21` `28.111 s`); locked native 10-bit `Ch04` `Y=64, U=512, V=512`, exact-rail PCM clipping `L=33, R=28, OR=34, BOTH=27, MONO=27` (`3`/`2` bursts), `オープニングテーマ　“gravityWall”`, and `2.850 s` climactic TPDF void (`1298.450–1301.300 s`).
  3. `PRC-E22-05`–`06`: Locked `C013=0032`, `C014–016=0008`, `C068=0030`, `C069=0034`, `C004` `[AO: …おもうが]`, `C084` `アシ`, `C192` `先に！`, `C320–326` triple handoff (`颯太 -> メテオラ -> 颯太`), `ひかゆ`–`大西` occluded cheek-proximity whisper pause & pass-behind (`796.5–802.5 s`), and `駿河`–`エリナ` forehead flick / head-pat (`829–831 s`).
  4. `PRC-E22-07`–`08`: Replaced generic phrase in `RC-KNOW-0159`, removed unverified onscreen `0014` from `RC-KNOW-0158` `講学社` holders, added bounded private-disclosure rows `RC-KNOW-0161..0163`, and committed the `22`/`14` Final `E22` Qualification Register + `22` locked monograph paths in `RC_CHARACTER_AND_WORLD_LEDGER.md` §6.

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1), Analytical Prose (§2–§4), and Ledgers (§5): `INTENTIONAL_CONCEALMENT_PRESERVED` upheld with `0` quarantine leaks across ALL working and canonical outputs; immutable `RC-CHAR-0001..0036` preserved verbatim (`0` new `RC-CHAR-0037+` minted; historical `RC-CHAR-0007` unmutated); all `22` `RC-STATE-0235..0256` rows strictly single-subject; all `22` `RC-REL-0248..0269` rows strictly single-direction `A -> B`; all `6` `RC-WORLD-0121..0126` links verified exact; strictly bounded named `RC-CHAR` ID lists across all `11` `RC-KNOW-0153..0163` rows (`0` generic group labels); canonical vocabulary strictly enforced across all `71/71` terminal forecasts and all `36/36` Final `E22` qualification assessments.

## 5. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE` across the entire `E01`–`E22` series; `TXT` `PARTIAL_LIMITATION` (`0/344` `Supplied_Japanese`, `344/344` audited `Whisper_ASR` [`343` valid cues excluding `C001`, both CN gaps `#161`/`#336` resolved]; certified official Japanese `TXT` remains corpus-wide open limitation `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md` (`v1.21-RC-GEMINI-NEON`): `0` new `RC-CHAR-0037+` + `E22` `17`-role cast note; `RC-STATE-0235..0256`; `RC-REL-0248..0269`; `RC-WORLD-0121..0126`; `RC-KNOW-0153..0163`; **§6 Final `E22` Full-Series Multi-Character Qualification Register (`36/36`: `22` `QUALIFIED_PENDING`, `14` `DEFERRED_EVIDENCE`, `22` locked canonical monograph paths)**.
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md` (`v1.21-RC-GEMINI-NEON`): `RC-EV-0242..0253`; `RC-CL-0227..0238`; terminal canonical adjudications of ALL `71/71` active forecasts (`RC-FC-0105..0109` + `66` carried `OPEN`) & `9` irreducible post-series uncertainties (`0` speculative `E23` forecasts).
  - `RC_SOURCE_REGISTER.md` (`v1.21-RC-GEMINI-NEON`): registered `RC-AVMIRROR-E22` (`22/22` series episodes complete).
  - `CURRENT_STATE_AND_CORPUS_MAP.md` (`v1.21-RC-GEMINI-NEON`): sequential high-water mark reaches terminal boundary **`E22`** (`E01`–`E22` complete); next authorized phase: **Post-`E22` Fresh-Context Character Monographs (`22`), Specialist Syntheses (`4`), Integrated Series Synthesis (`1`), Independent Dual-Finding Reviews, and Final Cryptographically Hashed Run Manifest**.
