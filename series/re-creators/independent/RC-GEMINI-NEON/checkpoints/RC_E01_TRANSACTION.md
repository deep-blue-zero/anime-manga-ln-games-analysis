---
title: "Re:Creators — E01 Atomic Episode Transaction Checkpoint (RC-GEMINI-NEON)"
artifact_id: RC_E01_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E01
source_id: RC-BD-ENC01-E01
derivative_id: RC-AVMIRROR-E01
admitted_horizon: E01
version: "1.0-RC-GEMINI-NEON"
status: draft_noncurrent
authority_generation: RC-GEMINI-NEON
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
transaction_state: ACCEPTED_PROVISIONAL_PRIVATE_RUN
created: 2026-12-09
---

# Re:Creators — E01 Atomic Transaction Checkpoint (`RC-GEMINI-NEON`)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de`
- **Source & derivative lock:** `RC-BD-ENC01-E01` (`sha256: 1ff193854afd21cd7af910123464b5986842edd3e6842a5b3916d55388bbaddf`, `1289.087s`) -> `RC-AVMIRROR-E01` (`RC_E01_av_mirror_under100m.mp4`, `67.62 MB`, `1289.080s`, `sha256: ea68380120f60d56433525e5c493289de41cf8ea816e057a4cb062423ec21641`, `av1_cuvid -> h264_nvenc` RTX 3080 Ti; clock residual `0.0000s` across beginning/middle/end anchors).
- **Runtime transport finding:** Empirical `100 MB` `read_file` hard cap observed on initial `116.01 MB` mirror; mitigated via `<85 MB` full-episode GPU mirror + lossless 48 kHz FLAC slicing (`extract_diagnostic_clip.py --mode flac_slice`).
- **Prior familiarity & quarantine:** `PRIOR_KNOWLEDGE_QUARANTINED` across all four independent contexts; broadcast-cut KaimeiSubs lines `#228–#260` (`>1289.087s`) quarantined and excluded. Zero access to `E02`–`E22` or external secondary sources.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 4,812 | `ff9a4681dc1955204227f4a0ad9c07f1d691a42dfb5d6cfe5f8ce4f28759eaab` | `2026-12-09T02:21:55Z` | `N/A` (pre-exposure) |
| Role B — Source-Language & Causal | `efd32318-42c4-4e5c-9fb9-dca5967ab0ab` | `02_specialist_lang_causal_frozen.md` | 58,101 | `87dad107ec079de3c983964252c72fc8f9a33a65689330735cc8316101c663af` | `2026-12-09T02:46:40Z` | **`true`** |
| Role A — Principal AV Analyst | `dd4b5be1-1fc6-47a8-bfe4-683139be36ad` | `01_principal_observation_log.md` | 40,635 | `afbf2b158425f95077db1e2c7d50c1433e2d00b62cfa2a7e75e2c2598e282e23` | `2026-12-09T02:50:32Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `dd4b5be1-1fc6-47a8-bfe4-683139be36ad` | `01_principal_draft_reading.md` | 75,598 | `ce583099c780c6bc26f28c4e7232ee02d4e82cfea9a108eaa9c0f60cecf01a94` | `2026-12-09T02:50:32Z` | `N/A` (principal) |
| Role A — Neutral Packet | `dd4b5be1-1fc6-47a8-bfe4-683139be36ad` | `01_neutral_observation_packet.md` | 7,330 | `a47066ff964b23585f246b59ddd4a0a9b8623dc7774d9a11e81fcbed3b481757` | `2026-12-09T02:50:32Z` | `neutral_verified: true` |
| Role A — Withheld Queue | `dd4b5be1-1fc6-47a8-bfe4-683139be36ad` | `01_withheld_adjudication_packet.md` | 10,794 | `9a9024fca9030e31050be545b15436ab4d49a7798f3cfcc619b4bea9229ad9e3` | `2026-12-09T02:50:32Z` | `withheld_until_stage2` |
| Role C — AV & Character Specialist | `d61dd816-bab6-4052-a21a-44cbfeb0f128` | `03_specialist_av_character_frozen.md` | 77,891 | `900dda53f285896cc59d324f4e3fa0f9bb0e3c001589022da25efe18b6e2cdaf` | `2026-12-09T02:52:49Z` | **`true`** |
| Role D — Critical Reviewer Stage 1 | `3413f6a2-e6ff-4dda-8b51-68a7689dabd4` | `04_reviewer_stage1_blind_frozen.md` | 62,479 | `0b403131e4d6a38bc438e409f1848647090bb93a109a93dfd81c9faf3ff2be26` | `2026-12-09T03:07:43Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `3413f6a2-e6ff-4dda-8b51-68a7689dabd4` | `04_reviewer_stage2_adjudication.md` | 48,001 | `5a0c0f5f73d6cdeff04309df1f865d2f9d59c8a71852c5b1118c56812cbab491` | `2026-12-09T03:14:35Z` | `stage2_post_freeze` |

## 3. Queued-Claim Adjudication & Integrator Dispositions (`Q-E01-01`..`Q-E01-12`)

- **Transition distribution:** **`PRESERVE: 4`** (`Q-E01-05`, `Q-E01-06`, `Q-E01-08`, `Q-E01-09`), **`STRENGTHEN: 4`** (`Q-E01-03`, `Q-E01-04`, `Q-E01-07`, `Q-E01-10`), **`REVISE: 4`** (`Q-E01-01`, `Q-E01-02`, `Q-E01-11`, `Q-E01-12`), `DOWNGRADE: 0`, `REJECT: 0`, `OPEN: 0`.
- **Stage 2 verdict:** `ACCEPT_WITH_MANDATORY_REVISIONS_NO_RETURN_ROUND_REQUIRED`. All 7 deterministic Stage 2 cross-checks (`PRC-01`..`PRC-07`) and Integrator direct verification (`E01_integ_cue208_211_975.00_1008.00_lossless.flac`, `000075`, `001149`, `001173`) were applied in full to `RC_E01_DEEP_READING.md`:
  1. Removed hallucinated `"brown knit beanie"` on Sota (`PRC-03`, `000114`/`000116` bareheaded).
  2. Corrected Cue 211 across all occurrences to canonical `我らが世界に変革。神々の地に制裁を。` (`PRC-01`, Integrator FLAC verification).
  3. Corrected inverted stylus sequence (`03:15.5–03:16.75` vertical lift -> `03:21` sigh -> `03:22.5` clack + `000202` color-wheel reflection, `PRC-04`) and `000154` credit `笹塚明人 [劇場版 蒼のヴァレイン]` (`PRC-05`).
  4. Corrected cold-open station attendant motion (pivots body/back away during **male** PA, `PRC-06`) and braided girl's steep downward head drop (`01:27.50–01:27.78`, `000091`).
  5. Moderated Meteora's `18:01` subtle closed-eye downward tilt/aversion (`PRC-06`) in reading and `RC-KNOW-0003`, and added Selesia's second silent farewell phrase (`18:33.25–18:34.75`) + `18:03–18:22` breathing hush.
  6. Fixed all draft bookkeeping (`今週分…まだだった` gloss, `"three times"`, `C01`–`C11` cue IDs separated from `M0`–`M3` screening taxonomy, `12:47–13:16` scoreless beat, canonical `精霊機想曲フォーゲルシュバリエ`, and exact `RC-EV` count).

## 4. Cross-Agent Material Adoptions & Filtered Errors

- **Adopted from Role B (`02_*`):** `000825` Shuto Expressway temporary security closure explaining Sota's `いいから！` (`13:50`, `PRC-07`); Princess's exact 3-slip `余`/`私` pronoun architecture & `アヴァロン・ブリゲード` lore ignorance (`11:09–11:19`); `Lamarck Kernel` plain-Japanese register contrast (`000247`) & H3 catalyst hypothesis; complete `AO`/`TXT-S`/`CN` divergence audit (Cues `15, 33–34, 43–44, 48, 50, 69, 74, 97, 102, 121, 141, 152–157, 184, 187, 208, 211, 214–217, 220`); Selesia's 4-stage pronoun arc; and Sota-vs-Selesia epistemic split on Meteora's name at `19:14` (`RC-KNOW-0006`).
- **Adopted from Role C (`03_*`):** Quantitative 4-gear `307`-shot editing rhythm; `-95.9 dB` bedroom kneel hard-cut (`590.85–591.35s`) + `2.95s` pre-softening pause + Ch01/02 & Ch02/03 boundary silences; mid-bar rocket-to-marimba deflation (`16:44.5`); cyan digital voxel vs geometric rune-circle opposition; Sota's full-body desynchronization (`000315`); verticality arc; cold-open three measured steps (`70.75–72.00s`); overpass continuity (`avspec_5`); mother's shared eye hue (`000465`).
- **Adopted from Role D Stage 1 OOQ (`04_stage1`):** Exact ~3-month seasonal/broadcast timeline (`2016/08/23` -> `10月29日` poster `000099` -> `Nov 17–18`, bedroom clocks `7:30`/`8:05`); 5th IP `悠久大戦 メガロスフィア` (`000053`); full dual-injury tracking (hand `06:17`->`15:47`, neck `07:29`->`18:29`); `000202` color-wheel lens reflection; `001175` shattered-glass doorway framing.
- **Filtered out (not imported):** 7 minor Role C errors (`Akihabara` vs Shinjuku `000021`, `female` PA, `000069` vs `000037` glare, `04:19` cockpit misread, `000441` nonexistent kitchen clock `PRC-07`, `駅員` vs `整備員` / Title Card in Ch03 / echoed `N.T.Y.`, unfinished slash vs verified thrown saber) and 2 transparently self-corrected Stage 1 Reviewer errors (`PRC-01` Cue 208 `悍ましい` retraction; `PRC-05` uncropped `000154` names).

## 5. Handoff Contract §15.6 Named-Subject & Referential-Clarity Audit

Sampled across opening/synopsis (`§3`), middle analytical & relationship sections (`§4–§6`), and conclusion/ledger deltas (`§9–§13`):
- **Compliant classifications:** `SOURCE_REQUIRED_ANONYMITY` (red-glasses braided girl, `軍服の姫君`, retrospective `彼女`), `KNOWLEDGE_BOUNDARY_REQUIRED` (Meteora's surname credit-only), `JUSTIFIED_ROLE_REFERENCE` (station attendant, Sota's mother, Mini Cooper driver, hangar mechanic).
- **Defects repaired before acceptance:** (1) `INCORRECT_IDENTITY_OR_ATTRIBUTION` — removed nonexistent knit beanie (`§5.1`) and corrected Cue 211 quote (`§3`, `§6.1`, `RC-EV-0011`); (2) `AMBIGUOUS_REFERENT` — clarified `此処に現界するとは` as manifesting in Sota's room before Sota himself (`§5.2`, `RC-REL-0003`); (3) `UNNECESSARY_GENERICIZATION` — restored named `Sota Mizushino` (`§9`) and `red-glasses braided girl` (`§9`); (4) `KNOWLEDGE_BOUNDARY_REQUIRED` — added explicit Sota-vs-Selesia epistemic split on Meteora's name at `19:14` (`RC-KNOW-0006`).

## 6. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV` (`COMPLETE_FOR_DECLARED_SCOPE`), `AO` (`COMPLETE_FOR_DECLARED_SCOPE`), `FRM` (`COMPLETE_FOR_DECLARED_SCOPE`), `AM` (`COMPLETE_FOR_DECLARED_SCOPE`), `TXT` (`PARTIAL_LIMITATION`: aligned KaimeiSubs + audited Whisper ASR; certified official Japanese `TXT` remains open claim-specific limitation `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md`: `RC-CHAR-0001..0007`, `RC-STATE-0001..0008`, `RC-REL-0001..0009`, `RC-WORLD-0001..0006`, `RC-KNOW-0001..0009`.
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md`: `RC-EV-0001..0015`, `RC-CL-0001..0012` (all adjudicated), `RC-FC-0001..0004` (`CONFIRMED`), `RC-FC-0005..0009` (`FROZEN_FOR_E02`).
  - `RC_SOURCE_REGISTER.md`: registered `RC-AVMIRROR-E01` & verified Japanese audio language.
  - `CURRENT_STATE_AND_CORPUS_MAP.md`: high-water mark advanced to **`E01`**; next authorized sequential operation **`E02`**.
