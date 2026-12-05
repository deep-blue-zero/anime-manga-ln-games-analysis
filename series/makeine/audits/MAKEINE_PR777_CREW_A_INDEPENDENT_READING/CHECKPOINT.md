# Crew A — Durable checkpoint

## >>> USAGE CHECKPOINT 2026-12-05 ~05:43Z — weekly all-models usage reached 99% (resets 2026-12-05T09:00Z) <<<
Per owner instruction, progress recorded here and execution PAUSED (no agents running; none launched after 99%).
Owner approved resuming after reset ("Yes, after reset"). One-shot session job scheduled for 2026-12-05 04:07 EST (09:07Z); if this session has ended, resume manually from this file.

### Accepted & frozen units (P + S + R + integrated UNIT_RECORD; per-unit `UNIT_FREEZE.sha256`)
U01 (V01+BW-V01) · U02 (V02+BW-V02) · U03 (V03+BW-V03) · U04 (V04+BW-V04) · U05 (V05+BW-V05) · U06 (V06+BW-V06)
Cumulative state after U06: `05_cumulative/NEUTRAL_STATE.md`, `05_cumulative/ANALYTIC_STATE.md` (hash snapshot `05_cumulative/AFTER_U06.sha256`).

### In-flight unit U07 (V07 + BW-V07)
- DONE: `04_units/U07_V07/PRINCIPAL_RECORD.md` (~7.8k words, all images; agent a32bbd60eaa002eaf),
  `NEUTRAL_STATE_OUT.md` (cumulative through U07, pre-review), `SPECIALIST_RECORD.md` (~7k words; agent a9bed5f1f8785d564).
  Draft hashes: `04_units/U07_V07/PRE_REVIEW_DRAFTS.sha256`.
- NOT YET RUN: U07 critical review → REVIEW.md; U07 integration → UNIT_RECORD.md + 05_cumulative update.
  NOTE: `05_cumulative/*` still reflect AFTER U06 (U07 not integrated) — correct entering state for any U07 work.
- Flags for the U07 reviewer: Rico class 1-E vs 1-F; 甘夏 age 28 (V07) vs 26 (entering state); BW-V07 is third-person without N
  (principal's MISS); principal scored 21 HIT (7 low-info)/2 PARTIAL/1 MISS — scrutinise.

### Remaining after U07
U08 SSS (whole collection + BW-V01..06 variant comparison) · U09 V08+BW-V08 · U10 V08.5+BW-V08_5 ·
U11 BW-ARTWORKS + REF-ARTWORKS visual classification · U12 V09+BW-V09 · then C/D/E synthesis (+ independent review) · A finalize · F freeze.

### Whole-workspace hash snapshot at this checkpoint: `CHECKPOINT_FILES.sha256` (47 files under 04_units/, 05_cumulative/)

### To resume (after usage reset)
1. Launch U07 reviewer with the U06 reviewer prompt pattern (tools/PROMPT_TEMPLATES.md), paths V07/BW-V07, allowed earlier
   UNIT_RECORDs U01–U06. 2. Integrate via SendMessage to a32bbd60eaa002eaf (or a fresh integrator agent given P+S+R records if
   that agent cannot be resumed). 3. Freeze U07. 4. Continue the "Precise next actions" list below from item 4.

---
## State: RESUMED 2026-12-05 ~09:10Z (usage reset to 0%). COMPLETE — FINAL FREEZE 2026-12-05 (07_freeze/F_COMPLETION_REPORT.md, FREEZE_MANIFEST.sha256). Stopped at freeze; no comparison with PR #777 / Crew B initiated

Completed (durable):
- [x] Bounded pre-analysis snapshot `00_reference_snapshot/` (rev 5cf01b4) + method docs read
- [x] 26 packages hashed; 25 extracted to `01_extraction/` (Anime Guide excluded, never opened)
- [x] Extraction verified 100% text coverage for all admitted units (`tools/verify_coverage.py`)
- [x] Reading copies `02_reading/<KEY>/partNN.txt` + INDEX.tsv
- [x] Concordance `03_concordance/CONCORDANCE.md` (+ bw_vs_sss_diffs.txt)
- [x] Deliverable A draft `A_SOURCE_AND_EXECUTION_MANIFEST.md`
- [x] `PARTICIPANT_BRIEF.md` (neutral methodology packet for every agent)

## Unit transaction design (per unit Uxx)
Dir `04_units/Uxx_<KEY>/`:
1. PRINCIPAL (fresh agent, opus) reads whole unit + all images → `PRINCIPAL_RECORD.md`, `NEUTRAL_STATE_OUT.md`
   (entering packet: PARTICIPANT_BRIEF + `05_cumulative/NEUTRAL_STATE.md` + `05_cumulative/ANALYTIC_STATE.md` + previous UNIT_RECORD)
2. SPECIALIST (fresh agent, parallel with 1; Japanese language/pragmatics + ordinary-life/conduct) → `SPECIALIST_RECORD.md`
   (entering packet: PARTICIPANT_BRIEF + NEUTRAL_STATE only — no prior interpretation)
3. CRITICAL REVIEWER (fresh agent after 1+2) → `REVIEW.md`
4. PRINCIPAL resumed (SendMessage) integrates → `UNIT_RECORD.md` (deliverable B), updates `05_cumulative/*`
Then next unit. Strictly sequential across units (disclosure barrier).

## Unit progress
| Unit | P | S | R | Integrated |
|---|---|---|---|---|
| U01 V01+BW01 | DONE PRINCIPAL_RECORD.md (~8.2k words, all 32 images viewed; 361k tokens) + NEUTRAL_STATE_OUT.md (agent a2e00f52256215f05) | DONE SPECIALIST_RECORD.md (~6.9k words, 299k tokens, 28 tool uses; viewed no illustrations) | DONE REVIEW.md (25 claims: 12 CONF, 11 REVISE, 1 REJECT, 1 UNRES; 7 images; 301k tokens; agent afbf960e4fda5f6a6) | DONE UNIT_RECORD.md (~8.9k words) + cumulative files; frozen UNIT_FREEZE.sha256 |
| U02 V02+BW02 | DONE PRINCIPAL_RECORD.md (~9.2k words; all 33 images; 1 compaction) (agent adcd94323c99b2bd0) | DONE SPECIALIST_RECORD.md (11 illus viewed; possible ±1 paragraph-number drift flagged by agent; reviewer found none in ~40 checks) | DONE REVIEW.md (42 claims: 20 CONF, 14 REVISE, 7 REJECT, 1 UNRES; agent aff1ba5246131d354) | DONE UNIT_RECORD.md (~9.4k words); frozen |
| U03 V03+BW03 | DONE PRINCIPAL_RECORD.md (~10.6k words; all images) (agent aeeaa6bc644eebae6) | DONE SPECIALIST_RECORD.md (~7.5k words; all images) | DONE REVIEW.md (32 claims: 10 CONF, 19 REVISE, 2 REJECT, 1 UNRES; 11 images) | DONE UNIT_RECORD.md (~8.3k words); frozen |
| U04 V04+BW04 | DONE PRINCIPAL_RECORD.md (~11.1k words; all images; 1 compaction) (agent a5643f865493aad6e) | DONE SPECIALIST_RECORD.md (~7.9k words; 16 images) | DONE REVIEW.md (38: 18 CONF, 17 REVISE, 2 REJECT, 1 UNRES; agent a8c08aa43c40d2661) | DONE UNIT_RECORD.md (~8.35k words); frozen |
| U05 V05+BW05 | DONE PRINCIPAL_RECORD.md (~10k words; all images; 1 compaction; 3 reconstructed quotes flagged at s002:p1122–1143) (agent a35c34fe9f18114c7) | DONE SPECIALIST_RECORD.md (~7k words; all 30 images; V05 emphasis-dot loss noted) | DONE REVIEW.md (30: 10 CONF, 12 REVISE, 6 REJECT, 2 UNRES; reviewer read ~1/3 of V05 + 13 images; agent aaf1b702e704011e1) | DONE UNIT_RECORD.md (~9.2k words); frozen. Principal withdrew "dropped characters" witness claim (grep display truncation) |
| U06 V06+BW06 | DONE PRINCIPAL_RECORD.md (~10.9k words; all 29 images; 1 compaction) (agent ae4294a5e1b2950dc) | DONE SPECIALIST_RECORD.md (S-001–052; images except 00022–25) | DONE REVIEW.md (35: 11 CONF, 19 REVISE, 3 REJECT, 2 UNRES; race: principal upheld; agent aa2669676e3874f0d) | DONE UNIT_RECORD.md (~9.3k words); frozen |
| U07 V07+BW07 | DONE PRINCIPAL_RECORD.md (~7.8k words; all images; 1 compaction) + NEUTRAL_STATE_OUT.md (agent a32bbd60eaa002eaf) | DONE SPECIALIST_RECORD.md (~7k words; images 00001–17 + BW cover; 13 locators s011→s012 per review) | DONE REVIEW.md (25: 12 CONF incl. 4 w/ rev, 12 REVISE, 1 REJECT; agent a333b397b9556800e) | DONE UNIT_RECORD.md (~8.5k words); frozen |
| U08 SSS | DONE PRINCIPAL_RECORD.md (~9.5k words; 44 works/54 pieces; all 72 images) (agent ad827623f1e03e874) | DONE SPECIALIST_RECORD.md (S-001–035; 9 of ~70 images; INCIDENT: ls exposed BW-V07–09 filenames + ruby counts on those files, no text read) | DONE REVIEW.md (30: 11 CONF, 15 REVISE, 4 REJECT; agent a36939b2ca8ae3830) | DONE UNIT_RECORD.md (~9.85k words); frozen |
| U09 V08+BW08 | DONE PRINCIPAL_RECORD.md (~8.9k words; all 32 images; 1 compaction) (agent a22a5c28ccbccfd5a) | DONE SPECIALIST_RECORD.md (~7.45k words; story+colour images) | DONE REVIEW.md (36: 12 CONF, 16 REVISE, 6 REJECT, 2 UNRES; agent adc69d90e747e5a7d) | DONE UNIT_RECORD.md (~8.75k words; 36-row dispositions; 21 preds U09-23..43); frozen UNIT_FREEZE.sha256 + AFTER_U09.sha256 |
| U10 V08.5+BW08.5 | DONE PRINCIPAL_RECORD.md (~8.9k words; 20 works; all 27 images; NEUTRAL_STATE_OUT ⏪-marked) (agent a0e4137681e791b39) | DONE SPECIALIST_RECORD.md (~8k words; focus: character evidence qualification; story images viewed, ads s051–058 skipped; 1 compaction; agent a5855922880ad9163) | DONE REVIEW.md (~6.3k words; 26 claims: 7 CONF, 13 REVISE, 5 REJECT, 1 UNRES; R-001..015; agent ada5b1aa534dad223) | DONE UNIT_RECORD.md (~8.8k words; 20-work map; 19 diagnostics; preds U10-21..36); frozen UNIT_FREEZE.sha256 + AFTER_U10.sha256 |
| U11 BW-ARTWORKS+REF-ARTWORKS | DONE PRINCIPAL_RECORD.md (~7.8k words; all 11 sheets, 4 full pages + crops; Special Talk body not read; NSO 3.26k) (agent a7cf170388f16bcac) | DONE SPECIALIST_RECORD.md (~5k words; 126 pages classified via sheets, 4 full pages + colophon opened; no qualifying prose; agent a60680eebf42e1ab1) | DONE REVIEW.md (~5.5k words; 24 BW claims: 10 CONF, 13 REVISE, 1 REJECT; 15 classification disagreements resolved; Special Talk s124 partly read → quarantined, EXP-R11; agent afc090733180809f8) | DONE UNIT_RECORD.md (76/126 published-novel pages; no qualifying prose; preds U11-13..18); frozen UNIT_FREEZE.sha256 + AFTER_U11.sha256 |
| U12 V09+BW09 | DONE PRINCIPAL_RECORD.md (~9.2k words; all 33 images; NSO ~2.5k) (agent a56a14bd0f213beec) | DONE SPECIALIST_RECORD.md (~6.3k words; 22 images; 10 end-matter images not viewed; agent a68a374c14a071dfd) | DONE REVIEW.md (30 claims: 13 CONF, 16 REVISE, 3 REJECT, 1 UNRES; agent a6c3731dae6de0209) | DONE UNIT_RECORD.md (~7.1k words; 18 diagnostics; whole-corpus prediction ledger; corpus-end section); frozen UNIT_FREEZE.sha256 + AFTER_U12.sha256. NSO changed vs PRE_REVIEW (expected: integration corrections); SPECIALIST_RECORD unchanged (spec. PRED IDs renamed only inside UNIT_RECORD) |
| SYNTH C/D/E | DONE C (~9–10k words; 236 located anchors verified; agent a6bf1c701fb3e06b2) | DONE D (35 rows/48 individuals; 11 QUALIFIED_PENDING, 11 DEFERRED; 215 anchors verified, 7 corrected; agent a9faa2462e9d62261) | DONE E (140 entries; 132/140 re-verified; agent ada469f5754267fea) | DONE review SYNTHESIS_REVIEW.md (54: 26 CONF/26 REVISE/2 REJECT; MUST fixes D×2, E×2, C none); authors revising: D REVISED (§7 disposition, §8 log; 11/11/13 unchanged); E REVISED (§12 disposition, §13 log); C REVISED (269 anchors verified). A finalized (§8 participants, §9 errata ER-01..08, §10 coverage). F frozen (agent af3d978ef718f29cb; drafts hashed 06_synthesis/PRE_REVIEW_DRAFTS.sha256). Then: authors revise (SendMessage C a6bf1c701fb3e06b2, D a9faa2462e9d62261, E ada469f5754267fea) → A finalize → F freeze |

Usage log: 93% after U01 specialist; 94% after U02 accepted; 95% after U03 accepted; 96% after U04 accepted; 97% after U05 accepted (2026-12-05 ~04:40Z); 98% after U06 specialist (~04:56Z); still 98% after U06 accepted (~05:25Z); 99% after U07 P+S (~05:43Z) → PAUSED. Reset 09:00Z; 3% after U09 frozen (~U10 launch); 5% after U11 frozen (U12 launch); 7% after U12 frozen (C/D/E launch). Coordinator verified U03 dispute: V03:s013:p0306 「自転車通学の二人」 = 八奈見と小鞠 (principal correct, reviewer wrong) (≈1% per full-volume agent).

## Precise next actions (resume plan)
1. [U06 DONE] U06: wait for/verify `04_units/U06_V06/PRINCIPAL_RECORD.md` + `NEUTRAL_STATE_OUT.md` (agent ae4294a5e1b2950dc). If missing/partial,
   relaunch principal with the U05-style principal prompt (see tools/PROMPT_TEMPLATES.md; entering state = 05_cumulative/* + U05 UNIT_RECORD).
2. U06 reviewer (fresh agent; U05-style reviewer prompt with V06/BW-V06 paths) → REVIEW.md.
3. U06 integration by principal (SendMessage to ae4294a5e1b2950dc if resumable, else fresh integrator with P+S+R records) → UNIT_RECORD.md,
   NEUTRAL_STATE_OUT → 05_cumulative/NEUTRAL_STATE.md, update ANALYTIC_STATE.md; then `sha256sum` freeze (UNIT_FREEZE.sha256, AFTER_U06.sha256).
4. Continue U07 (V07+BW-V07), U08 (SSS whole; include BW-V01..06 variant comparison using 03_concordance/bw_vs_sss_diffs.txt),
   U09 (V08+BW-V08), U10 (V08.5+BW-V08_5), U11 (BW-ARTWORKS + REF-ARTWORKS visual classification; paratext only), U12 (V09+BW-V09).
   Specialist focus rotation still unused: directed romantic interpretations; character evidence qualification; illustration (again for V08/V09).
5. [Prompts drafted: tools/SYNTHESIS_PROMPTS.md; A §8 participants table appended (synthesis reviewer row pending)] Then deliverables C (06_synthesis/C_LONGITUDINAL_SYNTHESIS.md), D (D_CHARACTER_EVIDENCE_ASSESSMENT.md), E (E_DIAGNOSTIC_REGISTER.md,
   CA-DX-NNN aggregated from unit diagnostic registers), each by a fresh DEEP_SYNTHESIS agent reading all UNIT_RECORDs + 05_cumulative,
   plus an independent critical review of C/D/E. Finalize A (append participants table from this file), then F freeze in 07_freeze/.
6. Do NOT access PR #777, current repo Makeine, or Crew-B before F freeze.

## Resume instructions
If interrupted: check which files exist in `04_units/Uxx_*`. A missing/partial record → relaunch that role with
the same brief (partial files may be kept and marked). Never give a later unit's files to an earlier-unit agent.
