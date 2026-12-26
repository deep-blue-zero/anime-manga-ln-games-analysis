---
artifact_id: SYL_AV_SYNTHESIS_05_EVIDENCE_DEBT_DISPOSITION
title: "Sayonara Lara — Claim-Linked Evidence-Debt Disposition (SYL-D0001 through SYL-D0004)"
series: "Sayonara Lara (さよならララ)"
episode_boundary: "E01–E12 (Full Series)"
status: draft_noncurrent
stage_state: PROVISIONAL_SYNTHESIS_DRAFTED
audit_date: "2026-12-16"
principal_analyst: "Gemini Neon (XHigh)"
repository_basis_commit: "0b4946733f1fafdf009e85b3d6b41b48ed8df615"
canonical_debt_register: "series/sayonara-lara/08_Validation/SYL_BLOCKERS_AND_EVIDENCE_DEBTS.md"
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# *Sayonara Lara* — Claim-Linked Evidence-Debt Disposition (`E01`–`E12`)

> **Governance Rule Enforced:** No evidence debt is declared closed merely because a video file was played or a FLAC existed. Each disposition below documents that the debt's **specific evidentiary acceptance condition** in `SYL_BLOCKERS_AND_EVIDENCE_DEBTS.md` was empirically met through a verified inspection route, while retaining provisional status pending authorized canonical repository integrator adjudication.

---

## 1. Master Series-Level Evidence-Debt Disposition Table

| Debt ID | Governing Acceptance Condition (`SYL_BLOCKERS_AND_EVIDENCE_DEBTS.md`) | Full-Series Verification Executed (`E01`–`E12`) | Provisional Audit Disposition | Remaining Obligation for Canonical Integrator |
|---|---|---|---|---|
| **`SYL-D0001`** *(Direct Auditory Interpretation)* | Interval-linked observation with actual route, source ID, uncertainty, and counterreading across all assigned E01–E12 vocal, nonverbal, music, silence, comic-timing, and sound-image intervals. | `100.0%` (`17,281.455 s`) stereo `CONTINUOUS_AV` audited independently across 5 isolated contexts per episode + hundreds of lossless 16-bit PCM WAV/FLAC auditions (`ep01`–`ep12.complete-audio.flac`, `12/12` SHA-256 locks verified) + sample-exact `10 ms` digital-zero scans + RMS/SFM/F0 acoustic benchmarks + within-character baselines and counterreadings. | **`PROVISIONALLY_SATISFIED_FOR_HANDOFF`** *(All 12 episode slices E01–E12 satisfied)* | Authorized integrator review against any parallel independent AV audit; formal canonical promotion from `OPEN` to `CLOSED` in `SYL_BLOCKERS_AND_EVIDENCE_DEBTS.md`. |
| **`SYL-D0002`** *(Continuous Video, Motion, Editing & AV Sync)* | Source-linked continuous interval inspected through a verified route across all assigned E01–E12 intervals, or claim legitimately narrowed where source leaves physics open. | `100.0%` (`17,281.455 s`) continuous video across 48 overlapping NVENC MP4 segments + `6,333` derived GPU NVDEC (`-hwaccel cuda`, zero CPU decode fallbacks) multi-fps strips (`1.5–24 fps`) and native-1080p pixel crops resolving every assigned motion, strike, transformation, optical, and synchronization interval (with genuine source non-disclosures such as E12 revival physics explicitly preserved `OPEN`). | **`PROVISIONALLY_SATISFIED_FOR_HANDOFF`** *(All 12 episode slices E01–E12 satisfied)* | Authorized integrator review and reconciliation of the `25/62` revised claims (`SYL-C0001`–`C0062`) and `4` E11 scene-level `REJECT`s; formal canonical closure of `SYL-D0002`. |
| **`SYL-D0003`** *(Untouched ABEMA Caption Witness & Exact-Wording Adjudication)* | Untouched ABEMA Japanese caption witness recovered, derivative/correction history checked, and audible adjudication completed where exact wording or speaker is contested. | **Part 1 (Provenance & Derivative History):** All `12/12` untouched ABEMA Japanese CC SRT files recovered from read-only `japanese_subtitles/`, SHA-256 locked (`source_inventory_verified.json`), and deterministically diffed against aligned SRT/ASS derivatives: **`4,108 / 4,108` cues = `0` text diffs** (uniform constant-offset alignment only).<br>**Part 2 (Audible Adjudication):** Every claim-linked `SYL-D0003` lexical anchor across E01–E12 directly audited on lossless PCM; **`80` audible-vs.-caption divergence groups (`SD-E01`–`SD-E12`)** logged and triaged in `SYL_AV_NEW_FINDINGS_AND_SUBTITLE_DIVERGENCE_REGISTER.md`. | **`PROVISIONALLY_SATISFIED_WITH_OPEN_SUBTITLE_DIVERGENCE_ITEMS`** *(Untouched provenance 100% verified; 80 divergence groups routed)* | Authorized integrator must adjudicate high-impact lexical/register divergences (e.g., `SD-E01-001` `あなた` vs. `貴殿`, `SD-E01-004` omitted Carriage Minister, `SD-E05-002` `使うかな`, `SD-E10-003` `こんちゃん`, `SD-E10-006` Rowan blade line, `SD-E11-002` `人を集めろ!` vs. `兵`, `SD-E11-003` `#239` `本当は私の方がいい子だよ`, `SD-E11-005` Umihebi `はっ!`, `SD-E12-001` `まりがいーひんねん！`) before closing `SYL-D0003` canonically. |
| **`SYL-D0004`** *(Creator Context & Reception)* | Wider representative/archived external reception sampling beyond the 4 directly retrieved pages. | **OUT OF SCOPE FOR THIS PRIMARY-MEDIA AV AUDIT** (no external reception scraping or creator override performed, per Section 12 source-first rule). | **`PRESERVE_AS_IS` (Out of Scope / Unchanged)** | Separate external-reception stage only if authorized later; does not block AV reconciliation. |

---

## 2. Episode-by-Episode Claim-Linked Debt Coverage Matrix (`E01`–`E12`)

| Ep | Linked Claims | ABEMA Cues (`0` Diffs) | `SYL-D0001` Key Verified Intervals | `SYL-D0002` Key Resolved Mechanics | `SYL-D0003` Audited Divergence Groups (`SD`) |
|---|---|---|---|---|---|
| **E01** | `C0001`–`C0006` | `323` | `08:21–08:53`, `11:08–11:46`, `14:23–15:39`, `18:57–19:22`, `21:25–22:32` | Bloodless drop, 3f Prince horror, Grace's alarmed reversal, `2026-08-23` trophy lock | **`7`** (`SD-E01-001`–`007`: `貴殿`→`あなた`, omitted Carriage Minister, `火を消せ`, nonverbals) |
| **E02** | `C0007`–`C0012` | `327` | `05:04–06:00`, `07:37–09:24`, `16:34–20:18`, `21:05–21:53` | `149 s` unscored cocoa ritual / `38.29 s` master take, tongue & cheek sutures, scaly legs, cross pendant | **`9`** (`SD-E02-001`–`009`: `のじ—` cutoff, Grace overlapping `おい！`, uncaptioned vocal reactions) |
| **E03** | `C0013`–`C0017` | `399` | `06:41–08:11`, `09:49–11:09`, `16:27–18:46`, `19:09–20:55`, `23:08–24:00` | `14 s` Keiko collapse tinnitus + cross clatter, `3×` ring/monolith contraction | **`8`** (`SD-E03-001`–`008`: `すきや` IME/register, uncaptioned spar/family lines) |
| **E04** | `C0018`–`C0022` | `416` | `03:41–05:12`, `06:49–08:40`, `09:47–11:26`, `12:53–23:53` | `12.71 s` `友達` thaw, paired magenta/cyan flashes, Himeka/Ōji confession timing | **`5`** (`SD-E04-001`–`005`: Himeka Kansai `さき`, Lara `ちゃう`, uncaptioned school banter) |
| **E05** | `C0023`–`C0027` | `338` | `01:37–10:38`, `13:36–21:29`, `23:05–23:41` | `12 fps` `10:58` early monolith plant, `21:16` barbed seam-split, Lisa zero tongue scar, male `瀬田` | **`6`** (`SD-E05-001`–`006`: `使うかな`, Ishiyama uncaptioned rant, V1 back-translation `拷問や`/`ウチの掟や`) |
| **E06** | `C0028`–`C0032` | `279` | `00:11–00:26`, `02:09–14:08`, `14:15–21:10`, `22:45–23:43` | Kōta carnival rescue (NOT human boy), 7–8 LED Light Cage, `24 fps` mirror shatter, `12 fps` Luka `#279` | **`6`** (`SD-E06-001`–`006`: uncaptioned English circus barker, Horikoshi `#226–#227` split, `付いて`) |
| **E07** | `C0033`–`C0037` | `323` | `00:00–00:41`, `02:12–09:35`, `10:26–18:15`, `19:24–23:54` | `23.976 fps` glass-door dissolve, dropped palette knife, `8 fps` jaw-blade deflection, `Fall #3`, `7.090 s` DZ | **`6`** (`SD-E07-001`–`006`: `やねー`→`だね〜`, uncaptioned Luka chat readings, `23:52` family overlap) |
| **E08** | `C0038`–`C0042` | `336` | `03:43–10:00`, `12:01–14:49`, `15:01–22:28` | `12 fps` monolith Lake Biwa plunge, `6 fps` Round 3 double-flash, `44.1 s` unscored comeback, **`6x` U-18 title lock** | **`7`** (`SD-E08-001`–`007`: `安心したで`, smartphone TTS ×2, referee `ボックス！`, Kōta `んっ`, `#170` lethal whisper) |
| **E09** | `C0043`–`C0047` | `320` | `00:14–01:27`, `03:48–08:03`, `09:41–15:35`, `17:13–24:00` | Mari 3-part concealment, Kōta cheek sutures/red iris, Grace breakout (+ Umihebi) vs. **Lisa** Zeze bridge abduction & carrier proof (`21:19–21:37`) | **`8`** (`SD-E09-001`–`008`: karaoke/bird/concealment divergences, `#304 クソッ` speaker open) |
| **E10** | `C0048`–`C0052` | `341` | `00:05–02:41`, `05:42–14:05`, `15:03–22:29` | Monstrous Grace incineration, **TV monolith digital erasure (`11:45.8`)**, `20:40.333` teardrop, Umihebi boat ambush | **`10`** (`SD-E10-001`–`010`: `こんちゃん` vs. `ゴンちゃん`, Rowan `#234–#235`, uncaptioned Laura/Yoshiya/TV overlaps) |
| **E11** | `C0053`–`C0057` | `330` | `00:01–01:07`, `03:19–08:27`, `09:26–24:00` | **Umihebi+Mari frame inversion**, Annunciation triptych, `12:21` jaw split, `13:34` spear into Rigmor, `21:54` Fish-POV ED | **`5`** (`SD-E11-001`–`005`: `人を集めろ!` vs. `兵`, `#239` `本当は私の方がいい子だよ`, `#240`, Umihebi `はっ!`, `#293 あたし`) |
| **E12** | `C0058`–`C0062` | `376` | `00:00–04:24`, `06:10–12:20`, `12:20–18:14`, `18:14–24:00` | Autonomous empty-hilt strike + Latin cross shatter, non-potion scale-peeling, `3-vs-3` triptych, pearl-star morph, `12 fps` 3 blinks, `8 fps` dual-foot pain lines | **`3`** (`SD-E12-001` confirmed `まりがいーひんねん！`; `SD-E12-002` ambiguous `はっ…`; `SD-E12-003` `[CC-NORM]` `はじめたわ`) |
| **TOTAL** | **`62 / 62`** | **`4,108` (`0` diffs)** | **`100%` (`17,281.455 s`) Audited** | **`100%` (`6,333` GPU/PCM Working Assets)** | **`80` Audited Divergence Groups Routed** |

---

## 3. Proposed Next Verification & Integrator Actions

1. **Cross-Audit Adjudication:** Compare this Gemini Neon audit package against any second independent audiovisual audit (if commissioned) on the `25/62` revised canonical claims, `4` E11 scene-level `REJECT`s, and the top high-impact `SD-*` lexical divergences (`SD-E01-001/004`, `SD-E10-003/006`, `SD-E11-002/003/005`, `SD-E12-001`).
2. **Targeted Second-Pass Verification (Optional Narrow Follow-Ups Only):** Confirm `E09 #304 クソッ` speaker & `#276`/`#298` minor audio lines; verify `E10 01:51` offscreen magenta slash agent if future official storyboard/script publications ever become admitted external sources (currently genuinely unobservable in broadcast video).
3. **Canonical Promotion Order:** Do NOT overwrite frozen V1 historical episode transactions (`SYL_EP01`–`EP12_DEEP_READING.md`); integrate approved revisions via a versioned `V2_AV_AUDITED` reconciliation layer updating canonical ledgers, monographs, relationship study, series synthesis, and `SYL_BLOCKERS_AND_EVIDENCE_DEBTS.md` only upon authorized repository integration.
