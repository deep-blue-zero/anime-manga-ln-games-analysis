---
title: "Re:Creators — E20 Atomic Episode Transaction Checkpoint (Tranche 4, RC-GEMINI-NEON)"
artifact_id: RC_E20_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E20
tranche_position: "TRANCHE_4"
source_id: RC-BD-ENC01-E20
derivative_id: RC-AVMIRROR-E20
admitted_horizon: E20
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

# Re:Creators — E20 Atomic Transaction Checkpoint (`RC-GEMINI-NEON`)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E19` (`RC_E19_TRANSACTION.md`, `validate_episode_closeout.py 19` `PASSED`, `0` quarantine leaks).
- **Source & derivative lock:** `RC-BD-ENC01-E20` (`sha256: d48bd8e83dc63f6298781c2ac7151f427c1f5bfabc28d820538fb88f2607cb8c`, `650,967,102` B [`651.0 MB` > `512 MB` routine transport threshold], `1422.057 s`, **`5` chapters** [`Ch01` cold open `0.000–43.293 s`, `Ch02` OP2 `43.293–133.008 s`, `Ch03` A-part `133.008–610.026 s`, `Ch04` B-part `610.026–1331.330 s`, `Ch05` ED2 `1331.330–1422.057 s` — verified ZERO post-ED coda/preview], `990` clean 1080p frames, `50` contact sheets) -> `RC-AVMIRROR-E20` (`RC_E20_av_mirror.mp4`, `75.94 MB` / `79,623,952` B, `1422.050 s`, `sha256: db0795c4d60a2140fa537810792b56996fcbd5b56e9fdc2525908193e724780b`, zero-copy CUDA `av1_cuvid -> scale_cuda -> h264_nvenc` on RTX 3080 Ti, `43.16 s` encode; clock residual `0.0000 s`, `r = 0.99586–0.99936`; canonical 48 kHz lossless FLAC `sha256: ae94e41c08134e6e308344932cc2c8e93a9e847bd4054d61efa73e22f0c90851`).
- **Text-layer audit (`RC-GAP-0001`):** `0/291` `Supplied_Japanese`, `291/291` `Whisper_ASR` audited directly on lossless 48 kHz FLAC + `0.30x`–`0.50x` micro-slices + 20 ms spectrogram (`C111`). Verified `6/6` `asr_corrections/ep20.json` actions (fixing `3` residual errors: `C275` `[AO: ろくふ]`, `C276` `[AO: もたらさん]`, `C277` `[AO: もちえていない]`), `6/6` unmatched JA cues (`C289–291` excluded ED2 hallucinations), and recovered unindexed `670.8–682.5 s` (`CN #135` `鹿屋` pain + `弥勒寺` + waking `シリウス`) and `1247.5–1255.0 s` (`真鑑` airport humming). Locked `C018` pure `[AO: かっさつ！はくげきれっさん！]`, `C023` `[AO: なぶりごろす]`, `C057` voiced `[AO: きぎ]`, `C111` `[AO: けされないなら、かえてやる]`, `C149–150` both `アルタイル` + unvoiced `[AO: か？]`, `C182` `6`-mora `[AO: ふかしていく]`, `C213` `[AO: しかたない]`, `C280–281` `菊地原` `[AO: すいりょくがさがっている]` + `[AO: はんのうがおきない]`, `C282–284` exact 2-voice dual unison (`0001` + `0021`), and `C285–288` 4-voice relay (`0013`->`0017`->`0008`->`0004`). Scrubbed ALL unprinted move/movement kanji (`PRC-E20-02`). Zero promotion of `AO` or `Whisper_ASR` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` upheld with **`0` quarantine leaks across ALL Stage 1, Stage 2, and canonical outputs**. `Ch02` (OP2) and `Ch05` (ED2) artwork & lyrics 100% excluded. Newly certified `E20` nomenclature: `#20 残響が消えるその前に / “Somebody receives the power of creation, and the spirit is redeveloped from their passion.”`, **`RC-CHAR-0035` (`シリウス`, uncredited `豊崎愛生` dual role, empty-vessel caveat, Latinization quarantined)**, `© 2017 Songbird`, `ハコニワ大会議` (`nekonekoP`, `3,614,304` views, `2016年 09月022日` [sic]), `USER: METEORA ÖSTERREICH` / `SCAN LATENCY 0.002%`, `かけ込み乗車禁止`, and **100% in-house `TROYCA`** (`0` outsourced main studio, `高崎とおる`/`荒井和人`/`林宏樹`, `7` AD-level, `19` KAs, `14` `劇中イラスト協力`). **`RC-CHAR-0036` strictly deferred/unminted until `E21`** (historical `RC-CHAR-0007` unmutated). Zero post-`E20` access.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 14,716 | `3dc88e1393c08fc8e6d08d0371caf6626b3f2414e21d977745981e9538fd865d` | `2026-12-11T17:18:26Z` | `N/A` (pre-exposure) |
| Role A — Principal AV Analyst | `5fd45ee2-1847-4d23-80ca-ae3d9600287e` | `01_principal_observation_log.md` | 51,821 | `a66242744e262c64686cca41381e0e95790935706839c27f0bc1d156288d07b7` | `2026-12-11T18:12:10Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `5fd45ee2-1847-4d23-80ca-ae3d9600287e` | `01_principal_draft_reading.md` | 22,408 | `e67b6023a3eeffbc0850cecf796c478140ce2724eba16a27952c612fcd13dfea` | `2026-12-11T18:12:10Z` | `N/A` (principal) |
| Role A — Neutral Packet | `5fd45ee2-1847-4d23-80ca-ae3d9600287e` | `01_neutral_observation_packet.md` | 13,653 | `d77564ddd7068eb67e60029caf0aaf51503246ead706f36349017224c70b39ca` | `2026-12-11T18:12:10Z` | `neutral_verified: true` |
| Role A — Withheld Queue | `5fd45ee2-1847-4d23-80ca-ae3d9600287e` | `01_withheld_adjudication_packet.md` | 57,434 | `cfb2ad0db4e9ea83cd2b3825273fc21c2cd662692eb03155ec72e8908128757e` | `2026-12-11T18:12:10Z` | `withheld_until_stage2` |
| Role B — Source-Language & Causal | `6dfd12d2-7082-4410-9337-d7ad16b55334` | `02_specialist_lang_causal_frozen.md` | 73,969 | `3bf9c9ce78aba20cdf4136ffd0a914548a71c4f32f018276a63a35542d655a80` | `2026-12-11T18:12:10Z` | **`true`** |
| Role C — AV & Character | `e0aac240-2eed-4db0-89a5-629f76f51a9a` | `03_specialist_av_character_frozen.md` | 70,795 | `53a19a71d1e5c63bfd59f427614ebd556a56a0ba967c5e81c8636630bdab615a` | `2026-12-11T18:12:10Z` | **`true`** |
| Role D — Critical Reviewer Stage 1 | `ea891c04-923b-457f-9a43-93fa405c5275` | `04_reviewer_stage1_blind_frozen.md` | 53,840 | `3ffc9e89e5f9b2cf73af690d52a708b4a1d943bc051f7ce2d14ee488fb84faa3` | `2026-12-11T18:36:19Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `ea891c04-923b-457f-9a43-93fa405c5275` | `04_reviewer_stage2_adjudication.md` | 34,158 | `e2e0fa6ea1c3178b69354036820311c252265365c50b53e4253a56ff09cbb3a8` | `2026-12-11T18:46:29Z` | `stage2_post_freeze` |

## 3. Queued-Claim Adjudications, `62/62` Forecasts & `PRC-E20-01..11` Execution Summary

- **Transition distribution (`Q-E20-01..12`):** **`STRENGTHEN: 3`** (`08`, `09`, `12`), **`PRESERVE: 1`** (`01`), **`REVISE: 8`** (`02`–`07`, `10`–`11`), `DOWNGRADE: 0`, `REJECT: 0`, `OPEN: 0`.
- **All `62/62` active forecasts adjudicated strictly in canonical vocabulary (`REVISE: 32`, `STRENGTHEN: 17`, `PRESERVE: 11`, `DOWNGRADE: 2`, `REJECT: 0`, `PRC-E20-10`):** Primary `RC-FC-0095` **`REVISE`** (`OPEN`), `0096` **`STRENGTHEN`** (`OPEN`), `0097` **`REVISE`** (`OPEN`), `0098` **`REVISE`** (`OPEN`), `0099` **`REVISE`** (`OPEN`); carried `OPEN` (`57` items): `16` `STRENGTHEN`, `28` `REVISE`, `11` `PRESERVE`, `2` `DOWNGRADE` (`0079`, `0083`). Five neutral, quarantine-clean prospective forecasts **`RC-FC-0100`..`0104`** frozen for **`E21`**.
- **Stage 2 verdict (`CONDITIONAL_PASS_PENDING_REPAIRS` — ALL `11` mandatory repairs `PRC-E20-01..11` executed prior to commit):**
  1. **`PRC-E20-01`–`03` (Registry, `RC-GAP-0001` & `AO` Lock):** Minted `RC-CHAR-0035` (`シリウス`); kept `RC-CHAR-0036` deferred until `E21` and removed `RC-STATE` mutation of deceased `RC-CHAR-0007` (replacing with clean single-subject `RC-STATE` rows for `0015`, `0025`, `0032`); scrubbed all unprinted spell/movement kanji into pure kana `[AO: ...]`; locked all `7` FLAC `AO` tie-breaks (`C023`, `C057` `[AO: きぎ]`, `C111`, `C149–150` `アルタイル` + `[AO: か？]`, `C182`, `C213`, `C275–281`) + `670.8–682.5 s` & `1247.5–1255.0 s` unindexed recoveries.
  2. **`PRC-E20-04`–`06` (Speakers, Visual Geometry & Verbatim `FRM`):** Fixed `C001` (`0010`), `C019` (`0032`), `C145` (`0017`), and Part B creator split (`0015` = `C154–158`/`C237–241`; `0025` = `C153`/`C249`/`C257`; `0032` = `C255`/`C258`); fixed `001241` attire (white sailor-collar dress + dark under-rim glasses), `シリウス` attire/twin-polearm + solo self-impalement (`f_0032`), `弥勒寺` `2` sabres (`F03`), `000839–000860` frame mapping (`000852` `ハコニワ大会議`), verbatim Danmaku #1/#2 strings, and `001110` `SCAN LATENCY 0.002%`.
  3. **`PRC-E20-07`–`11` (Shots, `AM`, Epistemics, Forecasts & `TROYCA` Control):** Adopted `348` audited narrative shots (`ASL 3.568 s`), `13` pure + `1` `29.279 s` optical-dissolve take (`905.25–906.00 s`), chapter RMS (`Ch03 -17.424` vs `Ch04 -22.035 dBFS`), `7.55–7.58 s` `-96.56 dBFS` vacuum, `8,661`/`8,666` PCM clips (`747` BOTH, `746` MONO, bursts `52/51/42/29`), `100%` in-house `TROYCA` (`2` Cast Cards `15` roles, ZERO Card 3, 10-bit `Y=64` black tail, ZERO coda), strictly `REPORTED` tags on `C154–162`/`C218–223`/`C224–231`, `RC-KNOW-0140`/`0141` boundaries, `RC-FC-0097` -> `REVISE` (`62/62`), and Role C's production-economy & musical-dramaturgy analysis.

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1), Analytical Prose (§2–§4), and Ledgers (§5): `INTENTIONAL_CONCEALMENT_PRESERVED` upheld with `0` quarantine leaks across ALL working and canonical outputs; immutable `RC-CHAR-0001..0034` preserved verbatim + **`RC-CHAR-0035` (`シリウス`) cleanly minted** + **`RC-CHAR-0036` deferred until `E21`** (deceased `0007` unmutated); all `16` new `RC-STATE-0201..0216` rows strictly single-subject; all `9` new `RC-REL-0227..0235` rows strictly single-direction `A -> B`; strictly bounded named `RC-CHAR` ID lists across `RC-KNOW-0138..0144` (`0` generic group labels); canonical adjudication vocabulary strictly enforced across all `62/62` forecasts.

## 5. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE`; `TXT` `PARTIAL_LIMITATION` (`0/291` `Supplied_Japanese`, `291/291` audited `Whisper_ASR`, `6/6` `asr_corrections` + `3` residual fixes + `6/6` unmatched JA cues + `CN #135` unindexed recovery resolved; certified official Japanese `TXT` remains open `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md` (`v1.19-RC-GEMINI-NEON`): **`RC-CHAR-0035` (`シリウス`) minted** (`RC-CHAR-0036` deferred until `E21`, `0007` unmutated) + `E20` `15`-role cast note; `RC-STATE-0201..0216`; `RC-REL-0227..0235`; `RC-WORLD-0105..0112`; `RC-KNOW-0138..0144`.
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md` (`v1.19-RC-GEMINI-NEON`): `RC-EV-0218..0229`; `RC-CL-0203..0214`; canonical adjudications of `RC-FC-0095..0099` + all `57` carried `OPEN` forecasts; `RC-FC-0100..0104` frozen for **`E21`**.
  - `RC_SOURCE_REGISTER.md` (`v1.19-RC-GEMINI-NEON`): registered `RC-AVMIRROR-E20` & verified Japanese audio across `Ch01`/`Ch03`/`Ch04` + masked `Ch05` credits.
  - `CURRENT_STATE_AND_CORPUS_MAP.md` (`v1.19-RC-GEMINI-NEON`): high-water mark advanced to **`E20`**; next authorized sequential operation **`E21`**.
