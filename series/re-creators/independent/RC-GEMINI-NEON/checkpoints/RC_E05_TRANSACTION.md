---
title: "Re:Creators — E05 Atomic Episode Transaction Checkpoint (RC-GEMINI-NEON)"
artifact_id: RC_E05_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E05
source_id: RC-BD-ENC01-E05
derivative_id: RC-AVMIRROR-E05
admitted_horizon: E05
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

# Re:Creators — E05 Atomic Transaction Checkpoint (`RC-GEMINI-NEON`)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E04` (`RC_E04_TRANSACTION.md`, `validate_episode_closeout.py 4` `PASSED`).
- **Source & derivative lock:** `RC-BD-ENC01-E05` (`sha256: 000bb5bbce178aae01375301ea398117a9f2d45d21b730b18c19598350c14587`, `1512.022s` — `+90s` extended `877.002s` B-Part, zero post-ED coda) -> `RC-AVMIRROR-E05` (`RC_E05_av_mirror.mp4`, `72.53 MB` / `76,052,204` B, `1512.015s`, `sha256: 1cc507ed1285db6907628f1709ef177ea8b597209d0b205c17f5162c6cce8475`, zero-copy CUDA `av1_cuvid -> scale_cuda -> h264_nvenc` on RTX 3080 Ti, `48.4s` encode; clock residual `0.0000s`, `r = 0.99823–0.99987`).
- **Text-layer audit (`RC-GAP-0001`):** `0/370` `Supplied_Japanese`, `370/370` `Whisper_ASR` (plus 3 unmatched CN intervals `428.73s` & `1349.28–1352.98s` fully recovered on lossless FLAC; `C011` confirmed YouTube boilerplate hallucination). Every decisive spoken line audited directly on 48 kHz lossless FLAC (`AO`) without upgrading `AO` or `ASR-draft` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` enforced across all 4 isolated contexts. `Ch02` OP (`01:15.99–02:46.04`) and `Ch05` ED (`23:41.05–25:12.02`, zero post-ED coda on `001130`/`001132` & `2.00s` digital zero `1510–1512s`) quarantined as paratext; ED voice-cast credit overlays (`001054`/`001061`) admitted solely for official spellings (`菊地原亜希`, `鹿屋瑠偉`, `中乃鐘昌明`, `アリステリア・フェブラリィ`, `真垣`, `菱川`). Diegetic 1080p frames certified `槙野 友則` (`内閣特事対策管理監`), five inter-ministerial plaques (`海鵬 樹`, `広田 重久`, `渡邊 啓史`, `佐竹 隆一`, `西上 諒`), `高良田概` / `Gai Takarada` (Vol. `4`, `1983`/`2015`, `ウンターヴェルト軍`), `マヒロ・ユイナ`, `アルタイル` (onscreen only, unuttered), and katakana `シマザキセツナ`. Unuttered readings (`亜希`, `友則`, and 5 plaques) and unshown kanji (`シマザキセツナ`, `[AO: おおさわ たけし]`, `[AO: たからだ なおや]`, `[AO: やとうじ りょう]`, `[AO: とりつきっすいこうとうがっこう]`, `[AO: へいさく]`, `[AO: ぎがすまきな]`, `[AO: あいおーん]`) strictly quarantined. Zero access to `E06`–`E22`.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 9,088 | `0eae10528c6bfab13dc280cf88a907ade344bfa3491c60c87c56d80a80624224` | `2026-12-09T06:17:21Z` | `N/A` (pre-exposure) |
| Role C — AV & Character | `550b085e-d027-4b32-ba4e-a698a3011c71` | `03_specialist_av_character_frozen.md` | 77,985 | `294ab8885eae08a2ba46e5bd7b744a99dfcf7b892e9b4f52fb30dde7b1ca9831` | `2026-12-09T06:45:09Z` | **`true`** |
| Role B — Source-Language & Causal | `5a38f2d6-8eae-481d-8d7c-14a792d3040a` | `02_specialist_lang_causal_frozen.md` | 74,580 | `06713e5c4420d643d39f8303608fe1e30b71269134fef0931bd779da781b70fc` | `2026-12-09T06:50:05Z` | **`true`** |
| Role A — Principal AV Analyst | `5d040930-5347-47e1-8486-c46a8a1245f6` | `01_principal_observation_log.md` | 98,252 | `ea3600a3faa203ce943f379904d68d52a570259781a8d15b693145e99ee54877` | `2026-12-09T06:54:07Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `5d040930-5347-47e1-8486-c46a8a1245f6` | `01_principal_draft_reading.md` | 57,392 | `58f22cff4d6648b05f4f59e8753e92fcfa4a43f31e877b34ec5c4d1795f560bc` | `2026-12-09T06:54:07Z` | `N/A` (principal) |
| Role A — Neutral Packet | `5d040930-5347-47e1-8486-c46a8a1245f6` | `01_neutral_observation_packet.md` | 14,106 | `2b39882fc8c24524796271d539a6d0d0af7419396a093c24c59ddf8792d7f03f` | `2026-12-09T06:54:07Z` | `neutral_verified: true` |
| Role A — Withheld Queue | `5d040930-5347-47e1-8486-c46a8a1245f6` | `01_withheld_adjudication_packet.md` | 19,633 | `b3a02414176c787df3e50984c47b510f3e3a7b2aa893132eda8013589d14d4ce` | `2026-12-09T06:54:07Z` | `withheld_until_stage2` |
| Role D — Critical Reviewer Stage 1 | `a0b1a617-c84e-4f8f-a767-bf02a5f8ce3f` | `04_reviewer_stage1_blind_frozen.md` | 64,567 | `af535d1e41b806d1792649f4102ce3a861fe255e152c5308401dc43256f249c4` | `2026-12-09T07:19:52Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `a0b1a617-c84e-4f8f-a767-bf02a5f8ce3f` | `04_reviewer_stage2_adjudication.md` | 49,114 | `5d9ecf16c16d79caec8bec113b203312e9ff50deee26e9f3c6a64e079a6414ad` | `2026-12-09T07:28:34Z` | `stage2_post_freeze` |

## 3. Queued-Claim Adjudications & All Mandatory Stage 2 Repairs Applied (`PRC-E05-01..14`)

- **Transition distribution (`Q-E05-01..12`):** **`PRESERVE: 1`** (`Q-E05-03`), **`STRENGTHEN: 4`** (`Q-E05-02`, `05`, `07`, `09`), **`REVISE: 7`** (`Q-E05-01`, `04`, `06`, `08`, `10`, `11`, `12`), `DOWNGRADE: 0`, `REJECT: 0`, `OPEN: 0`. Entering forecasts `RC-FC-0020..0024`: `CONFIRMED: 1` (`0020`), `OPEN: 2` (`0021`, `0022`), `REVISE` (`PARTIALLY CONFIRMED`): `2` (`0023`, `0024`).
- **Stage 2 verdict (`REVISE_BEFORE_COMMIT`) — all 14 mandatory deterministic repairs executed prior to commit:**
  1. **`PRC-E05-01` (Hard Quarantine Purge):** Purged unuttered given-name readings (`亜希`, `友則`) and uncertified bare kanji (`[AO: おおさわ たけし]`, `[AO: しまざきさん]` paired with `TXT` `シマザキセツナ`, `[AO: やとうじ りょう]`, `[AO: とりつきっすいこうとうがっこう]`, `[AO: たからだ なおや]`, `[AO: へいさく]`).
  2. **`PRC-E05-02` (`RC-CHAR-0020` & Inter-Ministerial Plaques):** Upgraded `RC-CHAR-0020` to onscreen-certified **`内閣特事対策管理監 / 槙野 友則`** (`000497`/`000511`/`000630`, given-name reading quarantined) and logged all 5 pan-shot plaques (`海鵬 樹`, `広田 重久`, `渡邊 啓史`, `佐竹 隆一`, `西上 諒`).
  3. **`PRC-E05-03` (4 Micro-FLAC BGM Boundary Corrections):** Conference opening **`79.0s` scoreless (`544.0–623.0s`)** -> BGM entry **`623.3s`**; Ogikubo drop **`~25.2s` (`749.2–774.4s`)** -> entry **`774.4s`**; post-ellipsis uproar (`973.9–977.5s`) **scoreless** -> entry **`~978.0s`**; lounge piano exiting **`1190.2s`** -> **`~20.8s` scoreless (`1190.2–1211.0s`)** -> entry **`1211.0s`** continuing under Selesia until **`~1277.5s`**; preserved verified **`888.8s`** apology hard-cut & pure scoreless subway ambience.
  4. **`PRC-E05-04` (`001039` Calendar Correction):** Removed falsified red-ink holiday claim on `23` (`001039` prints `23` in **black**; `3` and Sundays are red; clock `~21:51–21:52`).
  5. **`PRC-E05-05`–`PRC-E05-10`:** Enforced locked IDs (blocking Role C's `RC-CHAR-0018` collision on locked `RC-CHAR-0007`); corrected `C333` -> **`菊地原さんも仲良し？`** (`も`, single mora) and `C012` speaker -> **`鹿屋瑠偉`**; restored `C155` `被害者` -> `C161` `被疑者` slip, `C234–235` conditional bargain (`自主裁量を得られるのであれば…必ず一報を入れる`), `C044` CN lore-injection quarantine (`[AO: あいおーん]`), `000969` CN DM mistranslation (`この子が愛されてくれ[れば…]`), and `000535` spoken (`気象庁`/`磁場異常`) vs onscreen (`三鷹電波観測所`/`磁気異常`) mismatch.
  6. **`PRC-E05-11`–`PRC-E05-14`:** Restored `001035` muted speaker icon, `001043` `Truth in out there.`, Vol. `4` (`000621`), `1983`/`2015` bio (`000595`), `000641` **`ウンターヴェルト軍`** `TXT` unlock, `5ch` `11/20(日)` vs `11/18(金)` texture slip, cleaned `manifest.csv` missed-cut audit (5 genuine `17–22s` holds vs 11 false positives), `[AO: そうぞうりょく]` resonance, Role B's rival realpolitik lens, Role C's glasses/window-reflection motifs, `RC-FC-0021` kept strictly `OPEN`, `RC-FC-0028` stress-test clause, and blocked all Role B/C errors.

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1–§2), Analytical Prose (§3–§7), and Ledgers (§8): `INTENTIONAL_CONCEALMENT_PRESERVED` upheld for unuttered given-name readings (`亜希`, `友則`), katakana-only `シマザキセツナ`, and onscreen-only `アルタイル`; locked `RC-CHAR-0001..0016` immutable (blocking Role C's `0007`/`0018` collision); all 10 new `RC-STATE-0036..0045` rows strictly single-subject; all 14 new `RC-REL-0051..0064` rows strictly directed `A -> B`; zero ambiguous pronouns; canonical adjudication vocabulary strictly enforced.

## 5. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE`; `TXT` `PARTIAL_LIMITATION` (`0` `Supplied_Japanese` + `370` audited `Whisper_ASR` + 3 recovered unmatched CN spans; certified official Japanese `TXT` remains open claim-specific limitation `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md`: `RC-CHAR-0017..0020` (+ E05 updates to `0001`, `0003`, `0007`, `0008`, `0010`–`0016`), `RC-STATE-0036..0045`, `RC-REL-0051..0064`, `RC-WORLD-0023..0028`, `RC-KNOW-0031..0040`.
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md`: `RC-EV-0047..0058`, `RC-CL-0038..0049` (all adjudicated), `RC-FC-0020..0024` adjudicated, `RC-FC-0025..0029` frozen for `E06`.
  - `RC_SOURCE_REGISTER.md`: registered `RC-AVMIRROR-E05` & verified Japanese audio language.
  - `CURRENT_STATE_AND_CORPUS_MAP.md`: high-water mark advanced to **`E05`**; next authorized sequential operation **`E06`**.
