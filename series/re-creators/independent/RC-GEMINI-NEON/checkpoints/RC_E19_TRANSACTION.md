---
title: "Re:Creators — E19 Atomic Episode Transaction Checkpoint (Tranche 4 Opening, RC-GEMINI-NEON)"
artifact_id: RC_E19_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E19
tranche_position: "TRANCHE_4_OPENING_COMPLETE"
source_id: RC-BD-ENC01-E19
derivative_id: RC-AVMIRROR-E19
admitted_horizon: E19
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

# Re:Creators — E19 Atomic Transaction Checkpoint (`RC-GEMINI-NEON` — Tranche 4 Opening)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E18` (`RC_E18_TRANSACTION.md`, Tranche 3 Capstone complete, `validate_episode_closeout.py 18` `PASSED`, `6/6` canonical hashes matched `00_canonical_commit_receipt.json`, `0` quarantine leaks).
- **Source & derivative lock:** `RC-BD-ENC01-E19` (`sha256: 96ddb18026db3b8a5c8cfb8a14d2e791bc88bbe51a1f0c050a6fb4a46effd0cc`, `532,230,127` B [`532.2 MB` > `512 MB` routine transport threshold], `1422.012 s`, **`5` chapters** [`Ch01` cold open `0.000–50.050 s`, `Ch02` OP2 `50.050–140.015 s`, `Ch03` A-part `140.015–795.003 s`, `Ch04` B-part `795.003–1330.996 s`, `Ch05` ED2 `1330.996–1422.012 s` — verified ZERO post-ED coda/preview], `1,157` clean 1080p frames, `58` contact sheets) -> `RC-AVMIRROR-E19` (`RC_E19_av_mirror.mp4`, `74.89 MB` / `78,524,729` B, `1422.005 s`, `sha256: eb068538506d298d15450b81247a21e288e66ee3e52e88f2d3a75213468c5c99`, zero-copy CUDA `av1_cuvid -> scale_cuda -> h264_nvenc` on RTX 3080 Ti, `44.26 s` encode; clock residual `0.0000 s`, `r = 0.99865–0.99951`; canonical 48 kHz lossless FLAC `sha256: cc2dfa4df504c71dc53067cac9504794ac49978de343b9a1486ef5f9cb7c0c73`).
- **Text-layer audit (`RC-GAP-0001`):** `0/326` `Supplied_Japanese`, `326/326` `Whisper_ASR` audited directly on lossless 48 kHz FLAC + `0.40x`–`0.65x` slowed clips. Verified `3/3` `asr_corrections/ep19.json` actions (`C179` `聖槍`, `C222` `旋律`, excluded raw segment `181`) and resolved `4/4` retained uncertainty ranges (`C222` `[AO: ぶすいのきわみ]`, `C223` `[AO: かんきゃくのきょうがさめてしまうよ]`, `C227` `[AO: しょう！]` replacing Whisper boilerplate, and **`C298` `[AO: えいしょう！ くりゅすたろす・くらなー！]`** [`[くろなー]` minor open-vowel nuance; zero final `-s`, `PRC-E19-03`]). Resolved `10/10` unpaired JP / unmatched CN cues (`C325–326` `次回予告` refuted as pure `ED2` singing hallucinations; recovered `CN#14` `0002`, `CN#228` `0030`, `CN#229` `0010`, `CN#331` `0016`, `CN#281` `-0.31 s` lag; recovered unindexed `769.5 s` `まりね` gasp, `776–789 s` `高良田` agony weep, and `1315.5 s` `颯太` gasp). Fixed `C027`/`C102–105`/`C164`/`C217`/`C253`/`C321` CN distortions (`C321` `ヒロイン` vs CN `主角`). Zero promotion of `AO` or `Whisper_ASR` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` upheld with **`0` quarantine leaks across ALL Stage 1, Stage 2, and canonical outputs** (blocking Role C's `2` uncertified orthographic renderings for `[AO: はどうえいしょう]` and `[AO: アバロン・ブリゲート]` per `PRC-E19-03`; `合田浩章` confirmed pure printed `Ch05` AD credit). `Ch02` (OP2) and `Ch05` (ED2) artwork & lyrics 100% excluded. Newly certified `E19` nomenclature: `#19 やさしさに包まれたなら / “The story continues, as long as there is someone out there, who believes in my existence.”`, **`RC-CHAR-0029` updated in place to `カロン・セイガ`** (`CV 小野大輔`, `0` new `RC-CHAR-0035+`), `轟雷活殺 コズミック 地獄拳` + red hanko `ひかゆ`, `ELIMINATION CHAMBER FESTIVAL` / `@ECFes_official`, `S E E K` -> `L O C K` HUD, insert song `"oldToday"` (`SawanoHiroyuki[nZk]:mizuki`), and **100% in-house `アニメーション制作: TROYCA`** (`0` outsourced `制作協力`, `渡部周`, `3` ADs, `20` KAs). Unprinted Latinizations and any distinct individual dark-mecha proper name remain quarantined. Zero post-`E19` access.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 15,580 | `3630284ac60713ed7335e0cbfbea72638b31102cfcd8ae615f2c125b13f62dcb` | `2026-12-11T15:57:50Z` | `N/A` (pre-exposure) |
| Role A — Principal AV Analyst | `d0cbbb6d-4792-4878-9787-bbf9853218cc` | `01_principal_observation_log.md` | 51,216 | `3c605497a6a7c02dc0e0d03f048962059a7addc6101e5630388a17e7d6d158b5` | `2026-12-11T16:27:08Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `d0cbbb6d-4792-4878-9787-bbf9853218cc` | `01_principal_draft_reading.md` | 30,288 | `63c791e2f4c9cbb5a9d68389b27028e9ae50d2d0c8fb76cc014c4143d228cc49` | `2026-12-11T16:27:08Z` | `N/A` (principal) |
| Role A — Neutral Packet | `d0cbbb6d-4792-4878-9787-bbf9853218cc` | `01_neutral_observation_packet.md` | 9,512 | `8b1ebb0ff00a3a7189c18de5ad1261a39b4b88ca9bb0b1e9980a9cb994cdc795` | `2026-12-11T16:27:08Z` | `neutral_verified: true` |
| Role A — Withheld Queue | `d0cbbb6d-4792-4878-9787-bbf9853218cc` | `01_withheld_adjudication_packet.md` | 59,243 | `fe9dc545db10a3f7caa14f1b51471b33257a7cfdaf9b62588094824911ceedd0` | `2026-12-11T16:27:08Z` | `withheld_until_stage2` |
| Role B — Source-Language & Causal | `61cb9003-51a0-40fa-a6a5-3889fb87c3b3` | `02_specialist_lang_causal_frozen.md` | 70,255 | `3a2317918a9d86a153645096c6f3e91ad8a48862cd33eef2a1fdd402298aec96` | `2026-12-11T16:27:08Z` | **`true`** |
| Role C — AV & Character | `0a93e0a6-cbbc-4f90-bc71-0b38e8d3279e` | `03_specialist_av_character_frozen.md` | 59,754 | `50b538961e60c31f574ec38cb56fbcb330b7fb33d7eba78facee8b312e9a30ed` | `2026-12-11T16:27:08Z` | **`true`** |
| Role D — Critical Reviewer Stage 1 | `6a7b6e66-2307-4701-abb0-a683c9fdeb50` | `04_reviewer_stage1_blind_frozen.md` | 57,438 | `06bf69d47b9af8e775cb940bcf87d10582b9a7d170b06625012b4079e2eb56c8` | `2026-12-11T17:03:26Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `6a7b6e66-2307-4701-abb0-a683c9fdeb50` | `04_reviewer_stage2_adjudication.md` | 33,377 | `9549108be3b5bf88d923142b57e846880e7ec8bcc2a5f5455eba1792f5636820` | `2026-12-11T17:12:02Z` | `stage2_post_freeze` |

## 3. Queued-Claim Adjudications, `57/57` Forecasts & `PRC-E19-01..12` Execution Summary

- **Transition distribution (`Q-E19-01..10`):** **`STRENGTHEN: 5`** (`01`, `02`, `03`, `05`, `10`), **`REVISE: 5`** (`04`, `06`, `07`, `08`, `09`), `PRESERVE: 0`, `DOWNGRADE: 0`, `REJECT: 0`, `OPEN: 0`.
- **All `57/57` active forecasts adjudicated strictly in canonical vocabulary (`REVISE: 28`, `STRENGTHEN: 11`, `PRESERVE: 12`, `DOWNGRADE: 5`, `REJECT: 1`, `PRC-E19-12`):** Primary `RC-FC-0090` **`REVISE`** (`OPEN`), `0091` **`REJECT`** (`OPEN`), `0092` **`REVISE`** (`OPEN`), `0093` **`REVISE`** (`OPEN`), `0094` **`REVISE`** (`OPEN`, with repaired `0025` `C208` + absent `Evaluation Tracer` rationale); carried `OPEN` (`52` items): `11` `STRENGTHEN`, `24` `REVISE`, `12` `PRESERVE`, `5` `DOWNGRADE`. Five neutral, quarantine-clean prospective forecasts **`RC-FC-0095`..`0099`** frozen for **`E20`** (exact `1246.092 s` polish in `0095`).
- **Stage 2 verdict (`CONDITIONAL_PASS_PENDING_REPAIRS` — ALL `12` mandatory repairs `PRC-E19-01..12` executed prior to commit):**
  1. **`PRC-E19-01`–`03` (Fabrication Purge, Long Takes & `AO` Lock):** Excised Role A's fabricated `Ch01` greeting (`C002` actual: `やっとお前に会えた`) & fixed `30–32 s` blast color (fiery golden-orange/yellow); purged `4` `manifest.csv` false merges and settled exact **`15`** verified unbroken long takes (`max 19.811 s`, `Ch04 max 14.932 s`, `448` narrative shots, `ASL 2.770 s`); locked `C298` **`[AO: えいしょう！ くりゅすたろす・くらなー！]`** (`[くろなー]` minor nuance, zero `-s`), `C257`/`C258–259` `AO`, and `[AO: アバロン・ブリゲート]`, blocking uncertified orthographic renderings.
  2. **`PRC-E19-04`–`06` (Speakers, Reload & Cue Normalization):** Locked `C161` (`0015` `中乃鐘昌明`), `C208` (`0025` `八頭司遼`), `C209` (`0032`), `769.5 s` gasp (`0012` `まりね`), `C193` (`0008`), `C196` (`0031` `白亜翔`), `C197` (`0029`), `C227` (`0013` `ブリッツ` + **single-round manual thumb reload**, NOT speedloader), `CN#228` (`0030`), `CN#229` (`0010` `弥勒寺`), `C235` (`0029`)/`C236` (`0016`), and **`C317` + `1315.5 s` gasp (`0001` `水篠颯太`, removing "speechless")**; normalized all cue indices to `dialogue_index.csv`.
  3. **`PRC-E19-07`–`12` (`AM`, §15.6 Hygiene, Epistemics, `TROYCA` Control & Forecasts):** Locked exact **`6`** pre-blast `-96 dBFS` pools (`1308.25–1322.08 s`) + **`1`** post-blast title void (`1328.40–1331.50 s`), `3.50 s` `< -60 dBFS` eyecatch void, triple `M3` vocal inserts (`"oldToday"` cutting `~1295.5–1297.0 s`), window-scoped surge (`+84.1 dB` `1.0 s` / `~92 dB` peak), lossless chapter RMS (`FULL -18.184`, `Ch04 -16.518 dBFS`) & PCM clipping (`OR 17,114/17,120`, `BOTH 2,544/2,545`, `MONO 2,543/2,544`, bursts `85/82/70/52`); repaired bounded named `RC-CHAR` membership in `RC-KNOW-0128`/`0131`/`0133`/`0134`; downgraded `RC-WORLD-0100` to **`REPORTED`** & scoped `C232–234` **`REPORTED`** in `RC-WORLD-0102`; locked final `0029` face **`1246.092 s`**, **100% in-house `TROYCA`** control, Role B register findings (`余->私`, `あんた->お前`, `C321` `ヒロイン`), and exact `57/57` forecasts.

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1), Analytical Prose (§2–§4), and Ledgers (§5): `INTENTIONAL_CONCEALMENT_PRESERVED` upheld with `0` quarantine leaks across ALL working and canonical outputs; immutable `RC-CHAR-0001..0034` preserved with **`RC-CHAR-0029` updated in place (`カロン・セイガ`)** and **`0` new `RC-CHAR-0035+`** minted; all `15` `RC-STATE-0186..0200` rows strictly single-subject; all `14` `RC-REL-0213..0226` rows strictly single-direction `A -> B`; strictly bounded named `RC-CHAR` ID lists across `RC-KNOW-0128..0137` (`0` generic group labels); canonical adjudication vocabulary strictly enforced across all `57/57` forecasts.

## 5. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE`; `TXT` `PARTIAL_LIMITATION` (`0/326` `Supplied_Japanese`, `326/326` audited `Whisper_ASR`, `3/3` `asr_corrections` + `4/4` retained uncertainty ranges + `10/10` unpaired/unmatched cues resolved; certified official Japanese `TXT` remains open `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md` (`v1.18-RC-GEMINI-NEON`): `RC-CHAR-0029` updated in place (`カロン・セイガ`, `CV 小野大輔`; `0` new `RC-CHAR-0035+`) + `E19` `17`-role cast note; `RC-STATE-0186..0200`; `RC-REL-0213..0226`; `RC-WORLD-0098..0104`; `RC-KNOW-0128..0137`.
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md` (`v1.18-RC-GEMINI-NEON`): `RC-EV-0206..0217`; `RC-CL-0193..0202`; canonical adjudications of `RC-FC-0090..0094` + all `52` carried `OPEN` forecasts; `RC-FC-0095..0099` frozen for **`E20`**.
  - `RC_SOURCE_REGISTER.md` (`v1.18-RC-GEMINI-NEON`): registered `RC-AVMIRROR-E19` & verified Japanese audio across `Ch01`/`Ch03`/`Ch04` + masked `Ch05` credits.
  - `CURRENT_STATE_AND_CORPUS_MAP.md` (`v1.18-RC-GEMINI-NEON`): high-water mark advanced to **`E19`**; next authorized sequential operation **`E20`**.
