---
title: "Re:Creators — E13 Atomic Episode Transaction Checkpoint (Tranche 3 Opening, RC-GEMINI-NEON)"
artifact_id: RC_E13_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E13
source_id: RC-BD-ENC01-E13
derivative_id: RC-AVMIRROR-E13
admitted_horizon: E13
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

# Re:Creators — E13 Atomic Transaction Checkpoint (`RC-GEMINI-NEON`, Tranche 3 Opening)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E12` (`RC_E12_TRANSACTION.md`, Tranche 2 Capstone, `validate_episode_closeout.py 12` `PASSED`, `0` quarantine leaks).
- **Source & derivative lock:** `RC-BD-ENC01-E13` (`sha256: e17766a04a136aaacae888b6ed6011f35ae8ac6e4de64baa4fec6157ff51cc73`, `655,412,118` B [`625.0 MB` > `512 MB` routine transport threshold], `1421.972s`, **`5` chapters** [`Ch01` `0.000–116.033s`, `Ch02_OP` `116.033–205.997s`, `Ch03` `205.997–977.935s`, `Ch04` `977.935–1330.955s`, `Ch05_ED` `1330.955–1421.972s` — verified **ZERO post-ED coda**], `1,126` clean 1080p frames, `57` contact sheets) -> `RC-AVMIRROR-E13` (`RC_E13_av_mirror.mp4`, `74.11 MB` / `77,704,873` B, `1421.965s`, `sha256: 24b398ddd6e85716cd5290c0bed5430f575c05ba81b8aa15361b1dd48594adfc`, zero-copy CUDA `av1_cuvid -> scale_cuda -> h264_nvenc` on RTX 3080 Ti, `46.66s` encode; clock residual `0.0000s`, `r = 0.99879–0.99976`; canonical 48 kHz lossless FLAC `sha256: 098a92124547b1b1095e45d45fb8594362bb18f879780c3e0b0a1f7d1d59ce46`). Note: `extract_diagnostic_clip.py` was also patched during `E13` to enforce `-hwaccel cuda` on all short-clip/frame decode modes.
- **Text-layer audit (`RC-GAP-0001`):** `0/322` `Supplied_Japanese`, `322/322` `Whisper_ASR` (`140` `ARCHIVAL (E01–E12)` + `182` `NEW_E13`, including Whisper duplicate artifact `C179` and `12` unindexed vocalizations audited directly on lossless FLAC). All `7` `asr_corrections/ep13.json` actions audited, and its sole unresolved retry **`C232`** (`934.46–936.62s`) decisively resolved via `0.5x` FLAC as **`[AO: おのがしょぎょうをくいるきになったか]`** (`日笠陽子`). Major CN translation distortions exposed (`C027–C031` fabricated title joke erasing Meteora's `火蓋`->`幕` idiom self-correction; `C303` `納品を落とした` mistranslated `"质量下降啊"`). Zero promotion of `AO` or `Whisper_ASR` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` enforced across all canonical closeout outputs (`0` quarantine leaks; Role B line 250 negative-mention Latinization prefix and Role C lines 76/208/209 unprinted kanji for `[AO: たいぎたいよう]`/`[AO: しんぼく]` explicitly intercepted under `PRC-E13-16` and excluded from canonical artifacts). Certified `E13` printed `FRM`/`TXT` unlocks (`000201`–`001169`, `380s`, `383s`, `710.5s`, `001188`, `001379`, `Ch05` white right-column text): all `10` halftone card bilingual strings (`METEORA ÖSTERREICH` w/ umlaut `Ö`, `MONOMAGIA:THE INFINITE OVER MACHINE`, `EXCLUSIVE UNDERGROUND`, `MAGICALSLAYER MAMIKA`, `CODE・BABYLON`, `ALICETARIA OF THE SCARLET`, `YASOU KIROKU`, plus logo-less `SOTA MIZUSHINO` & `ALTAIR`), `もちもちメテオラクッション`, `17 先負 Meteora's Day`, `めると`/`かりん`/`単なるクラスメイト`, `#13 いつものより道もどり道 / “An unpredictable story that no one knows where it’s leading to.”`, Special ED `"world Étude"` (`アルタイル（CV：豊崎愛生）`), and exact `16` cast headers / `17` VAs. Still strictly quarantined: unprinted kanji (`セツナ`, `[AO: ゆな]`, `[AO: りゅうすけ]`, `[AO: はんがく]`, `[AO: くろなぎまる]`, `[AO: ぎがすまきな]`, `[AO: ほろぷしこん]`, `[AO: けいじか]`, `[AO: せいしんのいち]`, `[AO: くびき]`, `[AO: げんかい]`, `[AO: たいぎたいよう]`, `[AO: しんぼく]`), `廃墟の男` (`RC-CHAR-0029`) personal identity/origin work, unprinted Latinizations, unuttered personal-name readings (`亜希`, `友則`, `那烏也`, `瀬戸卓哉`, `西口外延`), external OST/composer names, and `Ch02_OP` / `Ch05_ED` artwork & lyrics. Zero access to `E14`–`E22`.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 10,501 | `08d727fc9d330be7be5f2c74b309b881c3b93b93a0f98b44fe518de0ad90effa` | `2026-12-10T02:28:46Z` | `N/A` (pre-exposure) |
| Role B — Source-Language & Causal | `e76be252-01f3-40f2-9e74-e3555a499f5c` | `02_specialist_lang_causal_frozen.md` | 65,935 | `d514fd8262e232aad36d895df0a2b6117edfcdfcbb3c8cdf8a32962208ffbb44` | `2026-12-10T02:55:46Z` | **`true`** |
| Role A — Principal AV Analyst | `f44bab8b-a24f-4d7c-8c29-a90702123779` | `01_principal_observation_log.md` | 45,860 | `80fc39ccd98f3befb2f21551e34475243abd1245e34c3c46a7fb949e4d315297` | `2026-12-10T03:29:29Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `f44bab8b-a24f-4d7c-8c29-a90702123779` | `01_principal_draft_reading.md` | 35,479 | `b05c83f18cb6ee0f44bc2d7e3de529b76f33883068c9faf4db9a8f5dafa5ece3` | `2026-12-10T03:29:29Z` | `N/A` (principal) |
| Role A — Neutral Packet | `f44bab8b-a24f-4d7c-8c29-a90702123779` | `01_neutral_observation_packet.md` | 12,943 | `9a184ab4868199e0f20bca64b6e7e257dcd40c39f7ca90da032804d979ff7cb9` | `2026-12-10T03:29:29Z` | `neutral_verified: true` |
| Role A — Withheld Queue | `f44bab8b-a24f-4d7c-8c29-a90702123779` | `01_withheld_adjudication_packet.md` | 21,717 | `689831c13f6b3182dff72592203b85913f2f6a7f03681393ffe5ad6b22a93000` | `2026-12-10T03:29:29Z` | `withheld_until_stage2` |
| Role C — AV & Character *(respawned cleanly after initial `6dfdddd0...` context overflow)* | `fcc20dea-c50a-4b15-8d15-3f68e2e815d4` | `03_specialist_av_character_frozen.md` | 41,724 | `6b1e4e04c2ae8742d370a82c778ead255064908d2cb6cc63ed5e206adc339d7b` | `2026-12-10T03:48:32Z` | **`true`** |
| Role D — Critical Reviewer Stage 1 | `5d1b48f1-cced-4592-af6a-9f420e9ff32f` | `04_reviewer_stage1_blind.md` | 57,825 | `4400434162319bdd922b4f12ac94f3f4e959feca099dca409f396922241af4ca` | `2026-12-10T03:56:48Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `5d1b48f1-cced-4592-af6a-9f420e9ff32f` | `04_reviewer_stage2_adjudication.md` | 42,683 | `e7a0fd04eb671fce4c9b0d8236465cfc4207fea7e0dca0964f0325d509f2dd46` | `2026-12-10T04:04:23Z` | `stage2_post_freeze` |

*(Direct Integrator earwitness/eyewitness verification independently corroborated `SP1` `水瀬いのり` vs. `SP2` `大原さやか` [`sp1_a_322_354.flac`, `sp1_b_392_430.flac`, `sp2_1088_1130.flac`], 9-ball diamond + `1103.5s` Mamika pocket drop [`billiards_1085p8.jpg`, `1103p5.jpg`, `1114p5.jpg`], both restored continuous takes [`sp1_406p0/5.jpg`, `sp2_1089p5/1090p0.jpg`], and exact `16` headers / `17` VAs + `3` key animators [`cast_mask_02..06.jpg`].)*

## 3. Queued-Claim Adjudications & `PRC-E13-01`..`16` Mandatory Repairs Summary

- **Transition distribution (`Q-E13-01..14`):** **`PRESERVE: 3`** (`Q-E13-01`, `08`, `11`), **`STRENGTHEN: 1`** (`Q-E13-02`), **`REVISE: 10`** (`Q-E13-03`–`07`, `09`, `10`, `12`, `13`, `14`), `DOWNGRADE: 0`, `REJECT: 0` *(top-level; `RC-KNOW-0091` schema row `REJECT`ed & re-homed onto `RC-CHAR-0022`/`RC-EV`/`RC-CL`)*, `OPEN: 0`.
- **Entering & carried forecasts (`RC-FC-0060..0064` + ALL `23` carried `OPEN`, strictly canonical vocabulary):** All `5` entering forecasts (`RC-FC-0060`..`0064`) and all `23` carried `OPEN` forecasts (`0026`, `0028`–`0029`, `0031`, `0034`, `0036`–`0037`, `0039`–`0040`, `0042`, `0044`, `0046`, `0048`–`0055`, `0057`–`0059`) uniformly **`PRESERVE` (`OPEN`)** (`0.0s` diegetic progression; `RC-KNOW-0088`/`0089` & `C278` noted strictly as non-diegetic evidentiary notes). New prospective forecasts **`RC-FC-0065`..`0069`** frozen for `E14+` (`0065` tightened per `PRC-E13-12`).
- **Stage 2 verdict (`REVISE` — ALL `16` mandatory repairs `PRC-E13-01`..`16` executed and verified prior to commit):**
  1. **`PRC-E13-01` (CRITICAL ID Integrity):** Corrected all `5` scrambled `RC-CHAR` IDs (`RC-STATE-0118`/`RC-REL-0147` `鹿屋瑠偉` -> `RC-CHAR-0016`; `RC-STATE-0119`/`RC-REL-0146` `弥勒寺優夜` -> `RC-CHAR-0010`; `RC-REL-0148` `アリステリア` -> `RC-CHAR-0011`; `RC-REL-0150` `煌樹まみか` -> `RC-CHAR-0009`).
  2. **`PRC-E13-02`–`05` (Speakers, Cast Count & 24 fps Long Takes):** Reassigned `C245` (`脳筋…？`) to **`アリステリア` (`日笠陽子`)** and `C283` (`Ch04` karaoke gag) to **`メテオラ` (`水瀬いのり`)** (keeping `"world Étude"` `アルタイル CV：豊崎愛生` strictly on `Ch05_ED`); fixed `Ch05_ED` `Cast` tally to **`16` headers / `17` VAs**; updated 24 fps unbroken narrative long takes `>= 10.0s` from `13` to **`15`** (`+393.184–413.330s` `20.145s`, `+1088.629–1099.682s` `11.053s`).
  3. **`PRC-E13-06`–`10` (Staging, SFX, Language & Provenance):** Locked `SP2` 9-ball diamond (Magane silver/monochrome, Mamika pocket drop `1103.4–1103.8s`, `1122.05–1122.60s` pixel-portal glitch), fixed all `4` `SP3` acting beats (`1267.5–1270.4s` frozen `弥勒寺` sunglasses charade, `1279.9–1281.5s` Suruga sketchpad peek, `1293.5s` Selesia anatomical left shoulder, `1300.5s` `ちびっと` pinch + left-eye wink), fixed `784.45–784.81s` (`1688` clips) to Blitz Talker's revolver gunshot (`000809`), applied FLAC precision (`C069` `[AO: せんめつせよ!]`, `C086` `E02` Altair, `C213` `[AO: ふんたーゔぇると]` divergence vs. `E05 000641`, `C171` `E07 C36` corroboration, `[AO: しょけいしょし]`, `C189` `フレア!`, `C303` CN mistranslation), cleaned archival episode tags, logged `C179` duplicate & `12` unindexed vocalizations, and preserved exact `001500` `MONOMAGIA:THE INFINITE OVER MACHINE`.
  4. **`PRC-E13-11`–`16` (§15.6 Schema, Forecasts, Craft Retention & Zero-Leak Guard):** Bound `RC-KNOW-0088` to named subject `RC-CHAR-0004` cross-referencing `RC-KNOW-0085`'s 10-person roster; **dropped `RC-KNOW-0091`** and housed the `店主` (`RC-CHAR-0022`) `山岸治雄` vs. `津田英三` BD credit mismatch on `RC-CHAR-0022`/`RC-EV-0129`/`0136`/`RC-CL-0116`/`0123`; harmonized forecasts uniformly to `PRESERVE` (`OPEN`) + tightened `RC-FC-0065`; preserved Role C's runtime split (`14.89%` original / `74.80%` archival), `1–4` vs. `5–10` card axis flip, `SP3` audio cues, and `4` competing interpretations; retained unambiguous `L/R/OR/mono` rails; excluded Role B's refuted `~1086–1088s` slap reading; enforced `0` quarantine leaks.

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1), Analytical Prose (§2–§5), and Ledgers (§6): `INTENTIONAL_CONCEALMENT_PRESERVED` upheld with `0` quarantine leaks across all 6 canonical closeout outputs; immutable `RC-CHAR-0001..0029` preserved with **`ZERO` new `RC-CHAR-0030+`** (`RC-CHAR-0004` & `RC-CHAR-0022` updated in place); all `6` new `RC-STATE-0115..0120` rows strictly single-subject with verified IDs; all `8` new `RC-REL-0144..0151` rows strictly single-direction `A -> B` with verified IDs; bounded named-subject discipline enforced across `RC-KNOW-0088..0090` (non-character `RC-KNOW-0091` rejected); canonical adjudication vocabulary strictly enforced.

## 5. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE`; `TXT` `PARTIAL_LIMITATION` (`0/322` `Supplied_Japanese`, `322/322` audited `Whisper_ASR`, `asr_corrections` `7/7` + unresolved retry `C232` resolved at `AO` tier, `C027–031` & `C303` CN distortions exposed, `C179` duplicate & `12` unindexed vocalizations catalogued; certified official Japanese `TXT` remains open claim-specific limitation `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md` (`v1.12-RC-GEMINI-NEON`): updated `RC-CHAR-0004` (guest `（妄想）` CV `大原さやか` `C266–271`) & `RC-CHAR-0022` (`E06` `山岸治雄` vs. `E13` `津田英三` BD cast-credit mismatch) + `E13` `16`-header / `17`-VA cast note (**`0` new `RC-CHAR-0030+`**); `RC-STATE-0115..0120`; `RC-REL-0144..0151`; `RC-WORLD-0059..0064`; `RC-KNOW-0088..0090` (`RC-KNOW-0091` dropped per `PRC-E13-11`); §6 Qualification Register retained at Tranche 2 (`E12`) baseline (next formal reassessment at Tranche 3 **`E18`** boundary).
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md` (`v1.12-RC-GEMINI-NEON`): `RC-EV-0123..0136`; `RC-CL-0110..0123`; canonical `PRESERVE` (`OPEN`) adjudications of `RC-FC-0060..0064` + all `23` carried `OPEN` forecasts; `RC-FC-0065..0069` frozen for **`E14`**.
  - `RC_SOURCE_REGISTER.md` (`v1.12-RC-GEMINI-NEON`): registered `RC-AVMIRROR-E13` & verified Japanese audio language across `Ch01`/`Ch03`/`Ch04` + Special ED `"world Étude"` credit (`Ch05_ED` artwork/lyrics quarantined).
  - `CURRENT_STATE_AND_CORPUS_MAP.md` (`v1.12-RC-GEMINI-NEON`): high-water mark advanced to **`E13`**; next authorized sequential operation **`E14`**.
