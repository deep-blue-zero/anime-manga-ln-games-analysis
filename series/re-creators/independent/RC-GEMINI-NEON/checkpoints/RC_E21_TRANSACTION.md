---
title: "Re:Creators — E21 Atomic Episode Transaction Checkpoint (Tranche 4, RC-GEMINI-NEON)"
artifact_id: RC_E21_TRANSACTION
artifact_type: episode_transaction_checkpoint
series: re-creators
run_id: RC-GEMINI-NEON
episode: E21
tranche_position: "TRANCHE_4"
source_id: RC-BD-ENC01-E21
derivative_id: RC-AVMIRROR-E21
admitted_horizon: E21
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

# Re:Creators — E21 Atomic Transaction Checkpoint (`RC-GEMINI-NEON`)

## 1. Execution, Capability, and Exposure Record

- **Basis commit:** `f0aed5a293686257a0773fbf2c09a249b73cd7de` | **Entering committed high-water mark:** `E20` (`RC_E20_TRANSACTION.md`, `validate_episode_closeout.py 20` `PASSED`, `0` quarantine leaks).
- **Source & derivative lock:** `RC-BD-ENC01-E21` (`sha256: a0af961a5d00b6344547266ae6e7f306ec7540d4ccb234098698ed7741778c7c`, `423,694,883` B, `1422.012 s`, **`5` chapters** [`Ch01` cold open `0.000–78.245 s`, `Ch02` OP2 `78.245–168.043 s`, `Ch03` A-part `168.043–801.009 s`, `Ch04` B-part `801.009–1331.330 s`, `Ch05` ED2 `1331.330–1422.012 s` — verified ZERO post-ED coda/preview], `918` clean 1080p frames, `46` contact sheets) -> `RC-AVMIRROR-E21` (`RC_E21_av_mirror.mp4`, `72.19 MB` / `75,695,310` B, `1422.005 s`, `sha256: 2ea3f5e6f5d9b803c51e623312dd5b22d916d42537b756cd13b71f4db92775bc`, zero-copy CUDA `av1_cuvid -> scale_cuda -> h264_nvenc` on RTX 3080 Ti, `43.39 s` encode; clock residual `0.0000 s`, `r = 0.99915–0.99988`; canonical 48 kHz lossless FLAC `sha256: 2e546a6b0eab33e010505ce7644e87cdd2515b3845722d700922ab8494ffcdce`).
- **Text-layer audit (`RC-GAP-0001`):** `0/310` `Supplied_Japanese`, `310/310` `Whisper_ASR` audited directly on lossless 48 kHz FLAC + `0.40x`–`0.65x` slowed micro-slices + 10 ms-hop FFT voicing proof (`C248`). Excluded **both** phantom hallucinations `C014` (`OP2` `89.16–96.04 s`) and **`C143` (`594.28–594.50 s` `また`, `nsp=0.9624`, `0` speech)** -> **`308` valid spoken Japanese cues** (retaining `C208` `797.04 s` `水篠颯太` gasp); resolved all `5` unmatched CN cues (`#239`, `#265`, `#277`, `#285`, `#298`) as boundary-split artifacts (`0` dropped Japanese sentences). Locked `C005` (`ここは`), `C006` (`被造物？`), `C020` (`現界`), **`C036` permanent mid-clause `余 -> 私` drop (`0` subsequent `余`)**, `C063` (`そうする資格`), `C106` (`怒るべき`), `C125` (`自動的で`), `C216–218` (`駅員` `野瀬育二` `1番ホーム…`), `C225` pure kana `[AO: ほろぷしこん、だいにじゅうさんがくしょう、いんがさいちく]` (`0` onscreen kanji), **`C248` unvoiced `[AO: じょうねつと、せつぼうと]` (`切望`, FFT `sib-low = +25.4 dB`, refuting ASR `絶望`)**, `C266` (`万物は流転する`), `C286` (`助けなかったんだ` vs. CN `我没能救你`), `C294–295` all `7` creators, `C306` (`追いつけただろうか` vs. CN `追上你了呢`), and Role B's full JA-vs-CN divergence log. Zero promotion of `AO` or `Whisper_ASR` to certified `TXT`.
- **Prior familiarity & paratext discipline:** `PRIOR_KNOWLEDGE_QUARANTINED` enforced across all `6` canonical outputs with **`0` quarantine leaks** (100% of Role A's `65` draft hits of the unprinted Latinization of `セツナ` and Whisper's unprinted `C225` kanji garble scrubbed prior to commit, `PRC-E21-06`). `Ch02` (OP2) and `Ch05` (ED2) artwork & lyrics 100% excluded. Newly certified `E21` nomenclature: `#21 世界は二人のために / “I love you too.”`, **`RC-CHAR-0036` (`シマザキセツナ（被造物）`, `derived_from -> RC-CHAR-0007`, pure-katakana `Ch05` Card 2 `シマザキセツナ` CV `大橋彩香`, historical `RC-CHAR-0007` kept strictly unmutated `DECEASED 2016/08/23`)**, verbatim **`Mundum divit factum, atque pulchre.` / `世界は豊かに、そして美しく`** (`ラテン語翻訳協力: 三輪清宗`), `FESTIVAL 17.7.23` / `ECFes2017.jpn` / `Songbird:@ECFes_official`, incidental `司会` (`小松未可子`, NOT `セレジア` `0002`) & `駅員` (`野瀬育二`), and **100% in-house `TROYCA`** (`0` outsourced main studio; `広江`/`高崎`/`あおき`, `後藤圭二`, `加藤誠`, `5` ADs + `2` assists, `21` KAs incl. `牧野竜一` & `加藤誠`, `10` `劇中版権・原画`). Zero `E22` access.

## 2. Cryptographic Freeze Receipts & Blind-Order Verification

| Stage / Role | Participant Context ID | Deliverable | Bytes | SHA-256 | Freeze UTC | `blind_order_achieved` |
| --- | --- | --- | ---: | --- | --- | --- |
| Entering Freeze | Main Integrator | `00_entering_freeze.md` | 14,873 | `a1e656ed006aa6471006b6d5db6c3682d8d3a027e1cbd93efe35666f9585e260` | `2026-12-11T18:52:00Z` | `N/A` (pre-exposure) |
| Role A — Principal AV Analyst | `6a00f8c2-f478-4b53-9e16-a7d72632da14` | `01_principal_observation_log.md` | 42,250 | `26c4f7127eb8ab97fe87cc0bad136c6325f7b2a52630dc5369fe92e2b5c191ad` | `2026-12-11T19:19:51Z` | `N/A` (principal) |
| Role A — Principal AV Analyst | `6a00f8c2-f478-4b53-9e16-a7d72632da14` | `01_principal_draft_reading.md` | 22,767 | `224d0e03511cea8efe6361599d0ebdebd42f1227696590dc0cd3b23727a5ec66` | `2026-12-11T19:19:51Z` | `N/A` (principal) |
| Role A — Neutral Packet | `6a00f8c2-f478-4b53-9e16-a7d72632da14` | `01_neutral_observation_packet.md` | 10,475 | `d6a7e78328ac8a3ed5493338789e77ed66bb11c7b91abdd74c927e9750507f84` | `2026-12-11T19:19:51Z` | `neutral_verified: true` |
| Role A — Withheld Queue | `6a00f8c2-f478-4b53-9e16-a7d72632da14` | `01_withheld_adjudication_packet.md` | 62,105 | `a6b17f6708c67a474f269febc12de2bad40474aa90d3bbddd68843fdb3e6df02` | `2026-12-11T19:19:51Z` | `withheld_until_stage2` |
| Role B — Source-Language & Causal | `92c8e91d-47a8-44e9-ac72-5fb8163f7ec5` | `02_specialist_lang_causal_frozen.md` | 61,246 | `f58cb29569947f63ecc4e077aa87559ff1d95931f92f1c87251810d3bca27f7d` | `2026-12-11T19:19:51Z` | **`true`** |
| Role C — AV & Character | `c23f3a36-36ff-4305-a8b9-96ff3b7c218c` | `03_specialist_av_character_frozen.md` | 59,673 | `5632d09c7ec8fb0f88492b234235fd7e18b1883fb8a64228495cee70fcf4460d` | `2026-12-11T19:19:51Z` | **`true`** |
| Role D — Critical Reviewer Stage 1 | `15097b58-1f72-4cc5-9407-c137aa348561` | `04_reviewer_stage1_blind_frozen.md` | 58,597 | `447113f6ec7c4193f1375059562cc58edb6838d782e53bbfa311530ff6536814` | `2026-12-11T19:46:50Z` | **`true`** |
| Role D — Critical Reviewer Stage 2 | `15097b58-1f72-4cc5-9407-c137aa348561` | `04_reviewer_stage2_adjudication.md` | 29,504 | `a48fdc5ea84e1a08f70240aa9232abf5202bb050566615a6c9168e563361a98b` | `2026-12-11T19:54:18Z` | `stage2_post_freeze` |

## 3. Queued-Claim Adjudications, `67/67` Forecasts & `PRC-E21-01..09` Execution Summary

- **Transition distribution (`Q-E21-01..12`):** **`STRENGTHEN: 7`** (`01`, `03`, `04`, `06`, `07`, `09`, `11`), **`REVISE: 4`** (`02`, `05`, `08`, `12`), **`PRESERVE: 1`** (`10`), `DOWNGRADE: 0`, `REJECT: 0`, `OPEN: 0`.
- **All `67/67` active forecasts adjudicated strictly in canonical vocabulary (`STRENGTHEN: 15`, `REVISE: 39`, `PRESERVE: 10`, `DOWNGRADE: 3`, `REJECT: 0`):** Primary `RC-FC-0100` **`STRENGTHEN`** (resolved in `E21` -> `0109`), `0101` **`REVISE`** (`OPEN`), `0102` **`REVISE`** (`OPEN`), `0103` **`REVISE`** (`OPEN`), `0104` **`REVISE`** (`OPEN`); carried `OPEN` (`62` items): `14` `STRENGTHEN`, `35` `REVISE`, `10` `PRESERVE`, `3` `DOWNGRADE` (`0062`, `0079`, `0083`). Five neutral, quarantine-clean prospective forecasts **`RC-FC-0105`..`0109`** frozen for series finale **`E22`**.
- **Stage 2 verdict (`CONDITIONAL_PASS_PENDING_REPAIRS` — ALL `9` mandatory repairs `PRC-E21-01..09` executed prior to commit):**
  1. **`PRC-E21-01`–`03` (Direct `1080p` Visual Tie-Breaks `tb1`–`tb4`):** Rejected erroneous `"full-rim swap"` — proved `颯太` (`0001`) and `0036` wear the **exact same dark under-rim rectangular glasses** (`tb1`); corrected `1210.5 s` hospital `駿河駿馬` (`0024`) to **lit cigarette (glowing orange-red ember) in her LEFT hand** (`tb2`); corrected `312.3–317.0 s` to `アルタイル` **aiming then lowering her sabre** (`tb3`, NO concrete drop) and added post-`975 s` **eye reversion** (shedding `シリウス` blue square-pupil heterochromia back to crimson round-pupil eyes alongside original uniform/dark knuckle-studded gauntlets, `tb4`).
  2. **`PRC-E21-04`–`06` (Shots, `AM`, Phantoms & Zero-Leak Quarantine):** Adopted reconciled **`20` verified unbroken long takes `>= 10.000 s`** (`18.060 s` overall max / `17.017 s` pure non-fade max; `1282.3–1293.1 s` optical dissolve excluded) and **`358` audited narrative shots (`ASL 3.468 s`)**; excluded both `C014` & `C143` (`308` valid cues, retaining `C208`); locked exact PCM clipping (`1,154`/`1,155` OR, `7` BOTH = `7` MONO, `5/4/4/4` bursts), `3.30–3.35 s` TPDF dither void (`1113.40–1116.75 s`), `17.450 s` dawn cutout (`1283.50–1300.95 s`), and `24` `10-bit` `Y = 64.000` black tail frames (`0` coda); scrubbed 100% of unprinted Latinizations of `セツナ`, Whisper's `C225` kanji garble, and unverified `E21` UI names (`0` leaks).
  3. **`PRC-E21-07`–`09` (Ledger Integrity & Specialist Integration):** Repaired all off-by-one `RC-EV` links inside `RC-WORLD-0113..0120`; moved unconscious `0010` (`弥勒寺`) & unconscious-until-`892 s` `0031` (`白亜翔`) out of `RC-KNOW-0145` Holders (qualifying platform listeners `0013`/`0016`/`0030`) and repaired `RC-KNOW-0147` & `RC-FC-0109` (`dark under-rim`); integrated Role B's JA-vs-CN divergence log + `5` CN split resolutions and Role C's §5.2 expressive-staging vs. production-economy controls into `RC_E21_DEEP_READING.md`.

## 4. Handoff Contract §15.6 Audit Summary

Verified across Opening/Synopsis (§1), Analytical Prose (§2–§4), and Ledgers (§5): `INTENTIONAL_CONCEALMENT_PRESERVED` upheld with `0` quarantine leaks across ALL `6` canonical commit artifacts; immutable `RC-CHAR-0001..0035` preserved verbatim (`RC-CHAR-0007` strictly unmutated `DECEASED 2016/08/23`) + **`RC-CHAR-0036` (`シマザキセツナ（被造物）`) cleanly minted** (incidental `司会`/`駅員` excluded); all `18` new `RC-STATE-0217..0234` rows strictly single-subject; all `12` new `RC-REL-0236..0247` rows strictly single-direction `A -> B`; all `8` `RC-WORLD-0113..0120` links verified exact; strictly bounded named `RC-CHAR` ID lists across `RC-KNOW-0145..0152` (`0` generic group labels); canonical adjudication vocabulary strictly enforced across all `67/67` forecasts.

## 5. Coupled State Changes & Channel Completion

- **Required channels:** `CONTINUOUS_AV`, `AO`, `FRM`, `AM` all `COMPLETE_FOR_DECLARED_SCOPE`; `TXT` `PARTIAL_LIMITATION` (`0/310` `Supplied_Japanese`, `310/310` audited `Whisper_ASR` [`308` valid cues after excluding `C014`/`C143`, `0` dropped JP dialogue sentences, `5` CN split artifacts resolved]; certified official Japanese `TXT` remains open `RC-GAP-0001`).
- **Coupled ledger IDs committed:**
  - `RC_CHARACTER_AND_WORLD_LEDGER.md` (`v1.20-RC-GEMINI-NEON`): **`RC-CHAR-0036` (`シマザキセツナ（被造物）`) minted** (`0007` strictly unmutated) + `E21` `14`-role cast note; `RC-STATE-0217..0234`; `RC-REL-0236..0247`; `RC-WORLD-0113..0120`; `RC-KNOW-0145..0152`.
  - `RC_EVIDENCE_AND_CLAIM_LEDGER.md` (`v1.20-RC-GEMINI-NEON`): `RC-EV-0230..0241`; `RC-CL-0215..0226`; canonical adjudications of `RC-FC-0100..0104` + all `62` carried `OPEN` forecasts; `RC-FC-0105..0109` frozen for series finale **`E22`**.
  - `RC_SOURCE_REGISTER.md` (`v1.20-RC-GEMINI-NEON`): registered `RC-AVMIRROR-E21` & verified Japanese audio across `Ch01`/`Ch03`/`Ch04` + masked `Ch05` credits.
  - `CURRENT_STATE_AND_CORPUS_MAP.md` (`v1.20-RC-GEMINI-NEON`): high-water mark advanced to **`E21`**; next authorized sequential operation **`E22`** (terminal boundary + Final Full-Series Multi-Character Qualification Assessment).
