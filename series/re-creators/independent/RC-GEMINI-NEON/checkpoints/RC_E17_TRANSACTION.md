---
title: "Re:Creators — E17 Atomic Episode Transaction Checkpoint (RC-GEMINI-NEON)"
artifact_id: RC_E17_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E17
source_id: RC-BD-ENC01-E17
derivative_id: RC-AVMIRROR-E17
admitted_horizon: E17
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

# Re:Creators — E17 Atomic Transaction Checkpoint (`RC-GEMINI-NEON`)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E16` (`RC_E16_TRANSACTION.md`, `validate_episode_closeout.py 16` `PASSED`, `0` quarantine leaks).
- **Source & derivative lock:** `RC-BD-ENC01-E17` (`sha256: f22f4b652ecb13052136ab60bba8f7702c87831516795ecbdea9e54c77927ba1`, `513,865,722` B [`513.9 MB` > `512 MB` routine transport threshold], `1422.012s`, **`5` chapters** [`Ch01` cold open `0.000–77.995s`, `Ch02` OP2 `77.995–168.043s`, `Ch03` A-part `168.043–659.993s`, `Ch04` B-part `659.993–1330.996s`, `Ch05` ED2 `1330.996–1422.012s` — verified ZERO post-ED coda/preview], `988` clean 1080p frames, `50` contact sheets) -> `RC-AVMIRROR-E17` (`RC_E17_av_mirror.mp4`, `73.06 MB` / `76,611,699` B, `1422.005s`, `sha256: 0e21804fe1e35b67c3ea6cc80357f4d8991af474ee7891e9b9e8f0167090aacf`, zero-copy CUDA `av1_cuvid -> scale_cuda -> h264_nvenc` on RTX 3080 Ti, `42.89s` encode; clock residual `0.0000s`, `r = 0.99678–0.99970`; canonical 48 kHz lossless FLAC `sha256: 68b8c81fa51119a340f113364dc5c7f103a2bbcf9426516b2a8253430049d06f`).
- **Text-layer audit (`RC-GAP-0001`):** `0/299` `Supplied_Japanese`, `299/299` `Whisper_ASR` (`289` diegetic + `10` paratext `C028–031`/`C294–299` verified `0` spoken dialogue) audited directly on lossless FLAC + `0.40x`–`0.65x` slowed clips. Corroborated `ep17.json` `C151` (`826.8s` `余の作法`, kept strictly `AO`) AND recovered `7` additional unpatched `世->余` cues (`C038, 117, 121, 124, 125, 143, 172`); refuted all `3` `asr_uncertainty_ranges` stock-phrase candidates as non-speech OP2/ED2 artifacts; recovered exact dual-voice Blitz+Suruga unisons (`C199`, `C225`), total hallucination `C113` (`[AO: らちがあかない！]`), `C186` (`[AO: きょうをそぐ]`), `C076` (`[AO: ばいやーる / ばいあーる]`), `C164` (`[AO: あいおにおん・あほりあ / あふぉりあ]`), `C292` Kansai non-geminate `[AO: さき]`, unindexed breath credits (`水篠颯太` `636–656s`, `高良田概` `~382.2s`), and `10` CN distortions/flattenings. Zero promotion of `AO` or `Whisper_ASR` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` upheld with **`0` quarantine leaks across ALL 5 Stage 1 working files, Stage 2 report, AND all 6 canonical closeout outputs**. `Ch02` (OP2) and `Ch05` (ED2) artwork & lyrics 100% excluded. Newly certified `E17` `FRM`/`TXT` nomenclature: `#17 世界の屋根を撃つ雨のリズム / “I mean I’m the CREATOR.”`, `MINEOKAYAMA`, `EIS-8X`, `VM PREVIEW` (`19:07:01`, `コンバージョンフィルター`), `東大泉`/`富士街道`, `LOCATION : N.STADIUM` / `TRANSRATION - COUNT` [sic], `APPROVAL : PRESENCE` (`YUYA MIROKUJI: EXCLUSIVE UNDERGROUND`), `WARNING / ▲ LOST CONTACT ▲ / 観測対象を確認できません`, `SPRIT-X-18`, `17.7.23 / ECFes2017.jpn / Songbird:@ECFes_official`, `4F Upper Stand N21~26`, `林宏樹`, `加藤里香`, `山本碧`. `RC-CHAR-0029` (`廃墟の男`, `0` appearances/credits) personal identity/origin remains 100% quarantined. Zero post-`E17` access.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 12,295 | `8e995e425ecdc35e09b448a4772ace1740d8e346b1e3ca987d151872a49512c9` | `2026-12-10T08:02:42Z` | `N/A` (pre-exposure) |
| Role A — Principal AV Analyst | `61dab297-2308-4908-a32d-53c25f0b9bf2` | `01_principal_observation_log.md` | 44,818 | `1df9a20d0caa91a9d407d1553eb55c8d8c054f8d68bdae6ff6953016330bf28d` | `2026-12-10T09:43:43Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `61dab297-2308-4908-a32d-53c25f0b9bf2` | `01_principal_draft_reading.md` | 17,677 | `3770770cfa00b90d3ea97f5d97fd9cf315cb51dedf6549c0e7f402f2cd7ba7b4` | `2026-12-10T09:43:43Z` | `N/A` (principal) |
| Role A — Neutral Packet | `61dab297-2308-4908-a32d-53c25f0b9bf2` | `01_neutral_observation_packet.md` | 24,853 | `537a4978651f99da864cc39d3826492109c4b68b2c4eabf28bcbc2c01758672a` | `2026-12-10T09:43:43Z` | `neutral_verified: true` |
| Role A — Withheld Queue | `61dab297-2308-4908-a32d-53c25f0b9bf2` | `01_withheld_adjudication_packet.md` | 46,955 | `ace0736179981c013a88662dc1c7a0ddac2ee6361ed33d0502b150741d4ab662` | `2026-12-10T09:43:43Z` | `withheld_until_stage2` |
| Role B — Source-Language & Causal | `d5097a40-5be7-4691-9089-8b6b4e8f2bb2` | `02_specialist_lang_causal_frozen.md` | 64,812 | `5ee922c8b5cf069841d0bbe46d9c719ae5734e467dcdda7ec7ca7a2d32ee4dcd` | `2026-12-10T09:43:43Z` | **`true`** |
| Role C — AV & Character | `d2b72023-6692-4194-bde2-12a55ce83631` | `03_specialist_av_character_frozen.md` | 65,910 | `3cecc8d692d7faf6ad007d65ab8b480844d4d5a23bd956da5f142e2cc6f246fb` | `2026-12-10T09:43:43Z` | **`true`** |
| Role D — Critical Reviewer Stage 1 | `3f7b0941-c46e-45bf-8d0a-602b5ebb37a9` | `04_reviewer_stage1_blind_frozen.md` | 44,367 | `6d4692ebd2b127cac99ab8d0cbfdf5b4d161f39832bea27f671e2897d9486efb` | `2026-12-10T09:59:12Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `3f7b0941-c46e-45bf-8d0a-602b5ebb37a9` | `04_reviewer_stage2_adjudication.md` | 39,798 | `dbd44f9b0fd773b2aa1cac4c38ab1026d60fd947e5d951fd0a011f2e30b61f93` | `2026-12-10T10:07:08Z` | `stage2_post_freeze` |

## 3. Queued-Claim Adjudications & `PRC-E17-01`..`11` Mandatory Repairs Summary

- **Transition distribution (`Q-E17-01..14`):** **`PRESERVE: 1`** (`Q-E17-14`), **`STRENGTHEN: 9`** (`Q-E17-01`–`03`, `05`, `07`, `09`, `10`, `12`, `13`), **`REVISE: 4`** (`Q-E17-04`, `06`, `08`, `11`), `DOWNGRADE: 0`, `REJECT: 0`, `OPEN: 0`.
- **Entering & carried forecasts (`47/47` strictly canonical vocabulary, `PRC-E17-09`):** Primary `RC-FC-0080` **`REVISE`** (`OPEN`), `0081` **`PRESERVE`** (`OPEN`), `0082` **`STRENGTHEN`** (`OPEN`), `0083` **`DOWNGRADE`** (`OPEN`), `0084` **`STRENGTHEN`** (`OPEN`); carried `OPEN` (`42` items): `19` **`STRENGTHEN`** (`0028`/`0029`/`0034`/`0037`/`0044`/`0049`/`0050`/`0052`/`0053`/`0058`/`0060`/`0061`/`0066`/`0068`/`0069`/`0073`/`0074`/`0077`/`0078`), `12` **`REVISE`** (`0031`/`0039`/`0040` [`RC-KNOW-0066` explicitly retained]/`0048`/`0051`/`0057`/`0062`/`0063`/`0064`/`0070`/`0072`/`0075`), `1` **`DOWNGRADE`** (`0079`), `10` **`PRESERVE`** (`0026`/`0036`/`0042`/`0046`/`0054`/`0055`/`0059`/`0067`/`0071`/`0076`). New prospective forecasts **`RC-FC-0085`..`0089`** frozen for **`E18`** (Tranche 3 Capstone).
- **Stage 2 verdict (`CONDITIONAL PASS` — ALL `11` mandatory repairs `PRC-E17-01`..`11` executed prior to commit):**
  1. **`PRC-E17-01`–`03` (ID Guardrail, Speaker Fixes & Gunshot Forensics):** Blocked Role B's scrambled `RC-CHAR` IDs (`0` new `0035+`); locked `C102–103` = `菊地原` ON CAMERA (`615.5s`), `C104` = MALE technician, `C108` = `菊地原`, `Ch01` cue numbers (`C001–007`/`C008–014`/`C015–017`/`C026–027`), `C055` (`鹿屋！`), `C095` (`八頭司`), `C130` (`松原`), `C177` (`メテオラ`), `RC-FC-0089` radar window (`13.4–19.7s`); locked `12`-frame empty-floor gunshot elision (`1112.500–1112.959s`) and retained BOTH Rival A (concussive/non-lethal) & Rival B (TV anime gore-restraint).
  2. **`PRC-E17-04`–`07` (`FRM`, Phonetics & Telemetry):** Locked `TRANSRATION - COUNT` countdown (`999963 -> 000000`, rejecting Role B's inverted `1M` error & noting `0` onscreen `エバリュエーショントレーサー` label), `APPROVAL : PRESENCE` bar #4 `EXCLUSIVE UNDERGROUND` & `ALTAIR` omission, `606.5s` `大西` (red hoodie) / `中乃鐘` (light-blue shirt); locked `0.40x–0.50x` phonetics (`[AO: ばいやーる / ばいあーる]`, `[AO: あいおにおん・あほりあ / あふぉりあ]`, `[AO: じぎをはかれ]`, `[AO: さき]`, `7` unpatched `世->余` cues + `余->私->私たち->我が観客` pivot); repaired PCM threshold (`94` bursts @ `0.25s` / `90` @ `0.30s`, `19,610` OR, `1,585` both, `1,580` mono); committed visually verified `26` takes `>= 10.0s` (`10` in locker room = `68.9%` of debate) + solo-`TROYCA` (`林宏樹`, `3` ADs, `17` KAs) economy control.
  3. **`PRC-E17-08`–`11` (§15.6 Hygiene, Forecasts & Specialist Retention):** Fixed `RC-KNOW-0113` (removed `0010`/`0025` from `0031`-identity non-knowers), added `RC-KNOW-0119` (asymmetric `シマザキセツナ` motive misattribution), added `RC-STATE-0170` & `RC-REL-0198` (`0014 -> 0011`), added `0004`/`0017` gunshot caveat in `RC-KNOW-0117`/`0118`; aligned `RC-FC-0082` (`STRENGTHEN`), `0083`/`0079` (`DOWNGRADE`), `0057` (`REVISE`); retained `6` `M0` corridors, `真鑑`'s churros + bag + karaage skewer, `6` JGSDF soldiers (`1310.5s`), `中学生` header (`1338.5s`), unindexed breath credits, reflective/ashtray/whiteboard motifs, `アルタイル`–`駿河` mirror, and CN flattening catches.

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1), Analytical Prose (§2–§3), and Ledgers (§4): `INTENTIONAL_CONCEALMENT_PRESERVED` upheld with `0` quarantine leaks across ALL working and canonical outputs; immutable `RC-CHAR-0001..0034` preserved with **`0` new `RC-CHAR-0035+`** minted (`0034` `エリナ` updated for living manifestation; `0029` untouched/quarantined); all `14` new `RC-STATE-0157..0170` rows strictly single-subject; all `12` new `RC-REL-0187..0198` rows strictly single-direction `A -> B`; strictly bounded named-subject lists enforced across `RC-KNOW-0113..0119` (`0` generic group labels); canonical adjudication vocabulary strictly enforced across all `47` forecasts.

## 5. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE`; `TXT` `PARTIAL_LIMITATION` (`0/299` `Supplied_Japanese`, `299/299` audited `Whisper_ASR`, `ep17.json` `C151` + `7` unpatched `世->余` cues + `3/3` stock-phrase exclusions + `C199`/`C225` dual unisons + `10` CN distortions resolved; certified official Japanese `TXT` remains open claim-specific limitation `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md` (`v1.16-RC-GEMINI-NEON`): `0` new `RC-CHAR-0035+`, `0034` `エリナ` updated + `E17` `19`-header/`20`-VA cast note; `RC-STATE-0157..0170`; `RC-REL-0187..0198`; `RC-WORLD-0085..0090`; `RC-KNOW-0113..0119` (**next episode `E18` triggers formal Tranche 3 multi-character qualification assessment in §6!**).
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md` (`v1.16-RC-GEMINI-NEON`): `RC-EV-0179..0192`; `RC-CL-0166..0179`; canonical adjudications of `RC-FC-0080..0084` + all `42` carried `OPEN` forecasts; `RC-FC-0085..0089` frozen for **`E18`**.
  - `RC_SOURCE_REGISTER.md` (`v1.16-RC-GEMINI-NEON`): registered `RC-AVMIRROR-E17` (`raw MKV 513.9 MB > 512 MB`) & verified Japanese audio across `Ch01`/`Ch03`/`Ch04` + masked `Ch05` credits.
  - `CURRENT_STATE_AND_CORPUS_MAP.md` (`v1.16-RC-GEMINI-NEON`): high-water mark advanced to **`E17`**; next authorized sequential operation **`E18`** (Tranche 3 Capstone).
