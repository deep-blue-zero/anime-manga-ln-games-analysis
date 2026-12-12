---
title: "Re:Creators — E10 Atomic Episode Transaction Checkpoint (RC-GEMINI-NEON)"
artifact_id: RC_E10_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E10
source_id: RC-BD-ENC01-E10
derivative_id: RC-AVMIRROR-E10
admitted_horizon: E10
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

# Re:Creators — E10 Atomic Transaction Checkpoint (`RC-GEMINI-NEON`)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E09` (`RC_E09_TRANSACTION.md`, `validate_episode_closeout.py 9` `PASSED`).
- **Source & derivative lock:** `RC-BD-ENC01-E10` (`sha256: cb5af15b3b6a3d0eb2946c550f255bca4982d0032333d29a740472524ec18c66`, `522,513,724` B [>512 MB raw MKV -> GPU mirror essential], `1422.057s`, `5` chapters, `1,015` clean 1080p frames, `412` shot-change markers, `51` contact sheets, zero post-ED coda) -> `RC-AVMIRROR-E10` (`RC_E10_av_mirror.mp4`, `73.60 MB` / `77,179,885` B, `1422.050s`, `sha256: c55a3dade80bedc19623d20b51c6734ff42e176ae32810aee9d1ae6b7919eae8`, CUDA `av1_cuvid -> h264_nvenc` on RTX 3080 Ti, `43.16s` encode; clock residual `0.0000s`, `r = 0.99686–0.99913`; canonical 48 kHz lossless FLAC `sha256: 55440be088d50478da85badacdc9e0be4d6e6f926a8069756f8e83991a9ea98b`).
- **Text-layer audit (`RC-GAP-0001`):** `0/295` `Supplied_Japanese`, `295/295` `Whisper_ASR` (`asr_corrections/ep10.json` Action #1 `#187` `763.36–763.88s` certified `100%` BGM boilerplate; Action #2 `370.76–370.84s` external cast-interview kanji **STRICTLY QUARANTINED** to `[AO: はんがく]`; `ep10_cn_omission_0277.json` `1142.09–1143.28s` recovered as Mirokuji `[AO: くそっ…]`; `C079/C080` & `C088/C089` sequential single turns; `C224–225` pure gunshot SFX hallucinations; `C294–295` pure ED-song hallucinations). Zero promotion of `AO` or `ASR` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` strictly enforced across all 4 isolated contexts and Integrator closeout (`0` hard-quarantine leaks across all 6 working files; `31` unprinted spoken-word kanji flagged in working drafts scrubbed 100% to phonetic `[AO: ...]` in canonical closeout). Certified E10 unlocks (`001346`, `001351`–`001354`, `001365`–`001368`, `001052`, `001078`, `001108`, `C194–195`, `C231`): exact `13` returning speaking roles / `13` VAs (`0` new `RC-CHAR-0027+`), **first verbatim onscreen spoken `[AO: ほろぷしこん]` (`[AO: ホロプシコン]`, ZERO unprinted Latin transliteration!)**, `© 2016 Songbird`, `@matsubara_takashi`, `akibahotnews.cm` `02:14` (`Sun 2016/12/04 02:14 AM`), `新規アイデアメモ`, `79-85185` / `57-63460` / `池袋 439 の 393-52`, `#10 動くな、死ね、甦れ！`. Still strictly quarantined: unprinted kanji (`シマザキセツナ`, `[AO: はんがく]`, `[AO: くろなぎまる]`, `[AO: ぎがすまきな]`, `[AO: けいじか]`, `[AO: ひょうしょうてんかん]`, `[AO: いんしもほう]`, `[AO: みはしら]`, `[AO: せいしんのいち]`, `[AO: かいしゃく]`, hiragana `くびき`), unuttered readings (`亜希`, `友則`, `那烏也`, `瀬戸卓哉`, `西口外延`), external OST/composer names, and `Ch02` OP / `Ch05` ED visuals & lyrics. Zero access to `E11`–`E22`.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 11,421 | `6251cdd05e8a55e34f49cc2ae0fe1be90bdf15041e00319c1b121b695d414145` | `2026-12-09T15:18:59Z` | `N/A` (pre-exposure) |
| Role B — Source-Language & Causal | `07179183-e365-4649-b1e1-a52777c79c87` | `02_specialist_lang_causal_frozen.md` | 59,174 | `3497248a4352102b46250880564de0a8438d1caec3ec71d4abb628c472e7ca9f` | `2026-12-09T16:26:58Z` | **`true`** |
| Role A — Principal AV Analyst | `7ade40ad-4cd4-4c90-8741-34f25007d6b7` | `01_principal_observation_log.md` | 54,483 | `5e920e5ce08e6dc73b505c9215c770c44f93bc531058168705df3c2fd739bdaf` | `2026-12-09T16:28:26Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `7ade40ad-4cd4-4c90-8741-34f25007d6b7` | `01_principal_draft_reading.md` | 38,319 | `e7889f623902b007c5ebd36551f616e452fe1e16050076293ee31cdb6af05ec3` | `2026-12-09T16:28:26Z` | `N/A` (principal) |
| Role A — Neutral Packet | `7ade40ad-4cd4-4c90-8741-34f25007d6b7` | `01_neutral_observation_packet.md` | 21,181 | `8119b86f6cfc76b6cc722495a4c26ef3d8969fb70dcf188a12222fcc062d073c` | `2026-12-09T16:28:26Z` | `neutral_verified: true` |
| Role A — Withheld Queue | `7ade40ad-4cd4-4c90-8741-34f25007d6b7` | `01_withheld_adjudication_packet.md` | 14,270 | `a5185a655ec48e4cbbceeb759d2e76266908a5462f116c2773adf0b2071cc58a` | `2026-12-09T16:28:26Z` | `withheld_until_stage2` |
| Role D — Critical Reviewer Stage 1 | `42647498-4f7f-4893-9d3d-07e7640679c1` | `04_reviewer_stage1_blind_frozen.md` | 55,911 | `1e563cbc1899c83f96d2eeec15be1786dcb09d81e717fe0cf1507def4fa5acf7` | `2026-12-09T16:46:26Z` | **`true`** |
| Role C — AV & Character | `760d95f0-3c39-426d-a053-8d271207e46d` | `03_specialist_av_character_frozen.md` | 66,309 | `c52bb45901e9514eebe6511c5d7e3366974b804bd98601765ebcccc30ddf5035` | `2026-12-09T22:46:19Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `42647498-4f7f-4893-9d3d-07e7640679c1` | `04_reviewer_stage2_adjudication.md` | 69,096 | `5f5fda1530637cf2c571857bda77f0cfed77151be506380657c23b555c7e5aec` | `2026-12-09T22:57:01Z` | `stage2_post_freeze` |

## 3. Queued-Claim Adjudications & All Mandatory Stage 2 Repairs Applied (`PRC-E10-01..14`)

- **Transition distribution (`Q-E10-01..14`):** **`PRESERVE: 3`** (`Q-E10-01`, `06`, `11`), **`STRENGTHEN: 1`** (`Q-E10-04`), **`REVISE: 10`** (`Q-E10-02`, `03`, `05`, `07`, `08`, `09`, `10`, `12`, `13`, `14`), `DOWNGRADE: 0` *(sub-claim epistemic downgrade executed on `RC-WORLD-0049` -> `ANCHORED + REPORTED`)*, `REJECT: 0` *(top-level; `11` Role A sub-claim `REJECT`s + `12` specialist sub-claim `REJECT`s explicitly itemized and executed)*, `OPEN: 0` *(top-level)*.
- **Entering forecasts (`RC-FC-0045..0049` + carried `OPEN`, strictly canonical vocabulary):** `0045` **`REVISE`**, `0046` **`OPEN`**, `0047` **`STRENGTHEN`**, `0048` **`REVISE`**, carried `0043` aligned to **`REVISE`**, `0049` **`REVISE`**, all other carried `OPEN` (`0026`, `0028`–`0029`, `0031`, `0034`, `0036`–`0040`, `0042`, `0044`) -> **`OPEN`**.
- **Stage 2 verdict (`CONDITIONAL PASS — MANDATORY CLOSEOUT REPAIRS REQUIRED`) — all `14` mandatory repairs executed and directly verified prior to commit:**
  1. **`PRC-E10-01`–`03` (Three Major Attribution/Staging Reversals):** Verified Blitz **never fires** at `1150s` and **Mirokuji (`鈴村健一`)** speaks `C274` **`[AO: こいつは…]`** (`1152.72–1153.68s`); directly eyewitnessed `tb01_marine_call_1073_1090.png` confirming **Marine (`RC-CHAR-0012`) is offsite at home** transferring an already-drawn earlier illustration (`[AO: このまえのイラスト]`, removing her from `RC-KNOW-0070` eyewitnesses); assigned `C275` (`[AO: これは…]`, `001164`) to **Sota (`山下大輝`)**.
  2. **`PRC-E10-04`–`07` (FLAC, Two-Phase Clone, Sword-First Reversion & Timing/Shoulder Fixes):** Fixed `C266` **`[AO: きょうかんさせんだろ!!]`**, `C277` **`[AO: すごっ!!]`** (`001176` `1180.889s`), `C175–176` `いまのわたし`, `C081` `416.10s`, `C091` before `C092–093`; directly eyewitnessed `tb04_clone_fate_1217_1293.png` confirming **two-phase cloned-mecha collapse** (wireframe freeze `1217.5s` -> **passive self-dissolution `1285.5–1286.5s`** after Altair departs) & Altair cut `1209.00s`; locked exact **sword-first reversion order (`sword 1294.75s -> shock -> coat 1297.75s -> wound re-opening 1299.25s -> dropped hilt fade 1303.75s`, `~144.5s` boost)**; fixed lance-shaft pull-off (`876.5s`), blood spray (`878.5–879.5s`), and dawn `[AO: はんがく]` behind Magane's **right shoulder** (`1317–1328s`).
  3. **`PRC-E10-08`–`11` (Props, Plates, Quarantine, Epistemic Boundaries, Missing Sota State & Forecast Alignment):** Locked `16` desktop icons + `新規アイデアメモ`, `© 2016 Songbird`, rakugo draft (`001060`), `02:14` `akibahotnews.cm`, 3 distinct plates (`79-85185` JSDF LAV, `57-63460` JSDF truck, `池袋 439 の 393-52` civilian box truck), zero `NORTH/SOUTH` arrows; certified first verbatim onscreen `[AO: ほろぷしこん]` strictly phonetically/katakana with ZERO unprinted kanji; downgraded `RC-WORLD-0049` to `ANCHORED + REPORTED`; strengthened `RC-KNOW-0072` with dual epistemic asymmetry & `RC-KNOW-0073` with `C169–170` epistemic surrender; added missing single-subject **`RC-STATE-0092` (Sota)** and aligned carried **`RC-FC-0043` -> `REVISE`**.
  4. **`PRC-E10-12`–`14` (`14` True Narrative Takes, Standardized Stereo Telemetry & Compression Restorations):** Unified `28`-span audit to **`14` true narrative takes `>= 10.0s`** (`8` full-span + `6` inner `#82`/`#125`/`#134`/`#177`/`#252`/`#366`) anchored to **solo AD `松本昌子`** + `加藤里香` + `20` key animators (`001365`/`001368`); standardized exact `s16` stereo rails (`L=8,475`, `R=8,762`, `L|R=15,662`, `51` clusters; `9.94x` `0.5*(L+R)` undercount vs `+3.0103 dBFS` `-ac 1` artifact), `-96.56 dB` post-ED floor, `788.00s` `-70.4 dB` pre-impalement micro-void, and unified `+12 dB` cue map; restored all 14 verified specialist findings (Alicetaria pronoun collapse, Sota `C121–122` title-card motto, Matsubara `C251` `[AO: クソ落書き]`, two-stage blocking reversal, ordinary-life character dossier).

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1–§2), Analytical Prose (§3–§5), and Ledgers (§6): `INTENTIONAL_CONCEALMENT_PRESERVED` upheld across every quarantined reading and unprinted kanji (`0` unprinted kanji leaks; `asr_corrections/ep10.json` Action #2 external kanji strictly withheld; `[AO: ほろぷしこん]` admitted strictly phonetically/katakana); immutable `RC-CHAR-0001..0026` verified with zero ID swaps and zero new `RC-CHAR-0027+`; all `10` new `RC-STATE-0083..0092` rows strictly single-subject (adding `0092` Sota); all `10` new `RC-REL-0111..0120` rows strictly single-direction `A -> B`; zero ambiguous pronouns; canonical adjudication vocabulary strictly enforced.

## 5. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE`; `TXT` `PARTIAL_LIMITATION` (`0` `Supplied_Japanese` + `295` audited `Whisper_ASR` + Action #1/`ep10_cn_omission_0277`/`C079–080`/`C224–225`/`C294–295` resolved; Action #2 external kanji quarantined; certified official Japanese `TXT` remains open claim-specific limitation `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md` (`v1.9-RC-GEMINI-NEON`): `0` new `RC-CHAR-0027+` (`13` returning speaking roles certified); `RC-STATE-0083..0092`; `RC-REL-0111..0120`; `RC-WORLD-0046..0051`; `RC-KNOW-0070..0075`.
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md` (`v1.9-RC-GEMINI-NEON`): `RC-EV-0091..0102`; `RC-CL-0078..0085`; `RC-FC-0045..0049` (+ carried `0043` aligned `REVISE` & other carried `OPEN`) adjudicated canonically; `RC-FC-0050..0054` frozen for `E11`.
  - `RC_SOURCE_REGISTER.md` (`v1.9-RC-GEMINI-NEON`): registered `RC-AVMIRROR-E10` & verified Japanese audio language.
  - `CURRENT_STATE_AND_CORPUS_MAP.md` (`v1.9-RC-GEMINI-NEON`): high-water mark advanced to **`E10`**; next authorized sequential operation **`E11`**.
