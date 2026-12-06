---
title: "Maebashi Witches — Unit Transaction & Governance Record (MAEBASHI-E12 Series Finale — TV E01–E12 Complete)"
series: MAEBASHI
run_id: MAEBASHI-V2-IND-AV-01
unit_id: MAEBASHI-E12
episode_number: 12
episode_title_ja: "最終話 魔女はもういいかなって"
artifact_id: MAEBASHI_V2_E12_UNIT_TRANSACTION
artifact_type: unit_transaction_record
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
source_boundary: "TV Episode 12 (Series Finale — FULL duration 00:00:00.000–00:23:40.963; video 1420.963 s, audio 1420.945 s; preview_quarantined: false, preview_start_sec: null; zero V1 or external exposure)"
closeout_decision: ACCEPTED_WITHIN_INDEPENDENT_RUN
sequential_tv_run_status: "12/12 COMPLETE (MAEBASHI-E01 through MAEBASHI-E12)"
---

# `MAEBASHI-E12` (Series Finale) — Unit Transaction & Independent Run Governance Record

> **Governance Scope & Authority Notice:** This transaction record audits unit `MAEBASHI-E12` (TV Series Finale: `最終話 魔女はもういいかなって`) inside blind continuous-AV run `MAEBASHI-V2-IND-AV-01`. It remains run-local `draft_noncurrent` (`do_not_use_as_current_authority: true`) until completion of independent post-series completion/role-gap audit and frozen independent retrospective. Coordinator host-transcript runtime telemetry is recorded **exclusively in §2** below and strictly excluded from both `MAEBASHI_V2_E12_INDEPENDENT_AV_READING.md` and `MAEBASHI_V2_INDEPENDENT_STATE.md`.

---

## §1. Source-Binding & Cryptographic Hash Manifest

| Bound Input Object | Declared Scope / Metrics | SHA-256 Digest |
|---|---|---|
| Raw Episode Source (`MAEBASHI-E12-RAW-WEBRIP`, 1080p HEVC-10bit AAC ASSx2) | Full series finale `00:00:00.000`–`00:23:40.963` (`1420.963 s`; **`preview_quarantined: false`**, **`preview_start_sec: null`**; `0` next-episode preview) | `ae8470e0f6bb6a3b5e355824bdf2e6f623670362adf8f1081ab4dc9850546a20` |
| Mandatory Capability Probe Clip (`probe_00m00s_00m30s.mp4`) | `00:00:00.000`–`00:00:30.030` (`2,844,775` bytes, synchronized video + 44.1 kHz Japanese audio) | `fc677d85070cb0635f51c640e61b06cd0914b651ac418b387fa68abfd702d3fc` |
| Clean Chronological AV Segments (`seg01`–`seg06`) | `6` contiguous segments spanning `00:00:00.000`–`00:23:40.970` (`clock_offset_sec: 0.000`) | Bound via `E12_segments_manifest.json` |
| Japanese Subtitle Witness (`E12_ja_cues.tsv`) | `482` main cues (`0` preview cues; `404 Dial_JP`, `3 Dial_JP2`, `13` Song 1, `15` Song 2, `47 ED_JP`) | `014ed92e4de88684cc92e2c902c4ff086ff2ca461932b26972ab49a9fedd7907` |
| Indexed Frames Manifest (`E12_frames_index.tsv`) | `719` indexed `1080p` frames (`319` `shot_change`-tagged; `316` narrative; `0` preview rows) | Verified `100.00%` against `E12_frames_index.tsv` |
| Lossless Master Audio (`E12_audio_no_preview.wav`) | `44,100 Hz` stereo PCM, `1420.945 s` (`0.000 s` drift vs. video/TSV) | Bound via `E12_segments_manifest.json` |
| Neutral Blind Worker Packet v2.0 | Standard blind analysis protocol & epistemic boundary rules | `d6dc11084291f25c0a9a3cd6184d8c6111f6271f5300ee14ab64a028cd88b380` |
| Entering Blind Cumulative State (`E11_exit_state.md`) | Cumulative state strictly through `MAEBASHI-E11` (`529,513` bytes, `1,204` lines; HWM `CLM-0129`, `HYP-0066`, `REL-0036`, `RULE-0049`, `ETH-0044`) | `e36bea6e00a0914322fe32fe6d330f4c059e17a95eaac6abfa226f8fdbef7b5f` |

---

## §2. Stage 1 Blind Execution Profile, Freeze Audit & Telemetry-Separation Receipt

- **Stage 1 Durable Freeze Timestamp:** `2026-12-05T20:55:21Z`
- **Isolation Verification:** **`all_isolated: true`** | **`violations: 0`** | **`209`** total independent primary-source reads across all five blind Stage 1 workers (zero peer-worker, V1 corpus, or external exposure).
- **Telemetry Separation Discipline (Restricted Strictly to This §2):**
  - **Coordinator Host-Transcript Runtime Audit:** `model_id_observed: gemini-4-neon-xhigh` (`Model: inherit` requested; internal effort knob beyond model suffix strictly `UNKNOWN`).
  - **Worker Self-Reported Telemetry Across All 5 Workers:** Strictly `UNKNOWN` / `UNKNOWN` in all frozen Stage 1 logs, Phase C candidate reading, Phase D critic audit, final published reading, and final cumulative state (verified `0` host-telemetry leaks in Reading and Cumulative State).

| Participant ID | Role | Frozen Stage 1 Deliverable | Size (`B`) | Lines | Independent Reads | Isolation Violations | SHA-256 Digest |
|---|---|---|---:|---:|---:|---:|---|
| `mw-principal-e12` | Principal Analyst & Run Integrator | `obs_principal.md` | `94,555` | `353` | `31` | `0` | `edfdf802ad7039d21c2332f39f276a86e73f52daad18d605feeb71143d301c52` |
| `mw-jp-voice-char-e12` | Japanese Voice, Text & Character Specialist | `obs_jp_voice_char.md` | `72,733` | `298` | `45` | `0` | `9eecfb63246470f7d5098a60ac5b40d66a9f1c1ea599c6ccb3d2dc5e2267387a` |
| `mw-music-sound-e12` | Music & Soundscape Dramaturgy Specialist | `obs_music_sound.md` | `83,599` | `355` | `65` | `0` | `9b097524866a28a38b5a8db31d9b0842d74a6963d0fd6122411c911e37d12f03` |
| `mw-visual-acting-e12` | Visual, Acting & Formal Specialist | `obs_visual_acting.md` | `65,690` | `349` | `43` | `0` | `84d2abd77ba905f8d859f74430078050459c1fbee34341ef9e0131bbc5cb2f48` |
| `mw-critic-e12` | Independent Critical Reviewer (Pre-Exposure) | `obs_critic_pre_exposure.md` | `45,097` | `189` | `25` | `0` | `0e707d9efc04799e060266a810dd2554900e06baea63c03605022b547a5aea5f` |
| *(Phase C Pre-Audit)* | Principal Candidate Integration | `candidate_reading_e12.md` | `135,312` | `564` | — | `0` | `18f9f53e8a9b13412a1168b50e5d2f24d46272b0ce26e4586de6b2ac7767009d` |
| *(Phase D Audit)* | Independent Critical Reviewer (Post-Exposure) | `critic_review_post_exposure.md` | `36,077` | `203` | — | `0` | `d19ee2379f45633819b3a1434272746e436ca560af528fe88d7d847c8d656c5e` |

---

## §3. Full-Finale Coverage Matrix (`00:00:00.000`–`00:23:40.963`, `preview_quarantined: false`)

| Modality / Channel | Authorized Scope | Observed Coverage Status | Verification Summary |
|---|---|---|---|
| **Entering Capability Probe** | `probe_00m00s_00m30s.mp4` (First AV Read) | `COMPLETE_FOR_DECLARED_SCOPE` | Verified `1.0 fps` effective visual sampling synchronized with continuous `44.1 kHz` Japanese audio across `4` visible-to-audible links (`cues 1–8`, `00:04.98–00:29`, re-verified `POST-REV-PR-E12-01`). |
| **Continuous Synchronized AV** | `seg01`–`seg06` (`00:00:00.000`–`00:23:40.970`) | `COMPLETE_FOR_DECLARED_SCOPE` | `100.00%` chronological viewing across all five Stage 1 workers covering cold open, Tokyo flashback, omitted-OP title card, Eiko confrontation, Song 1, home reconciliation, meadow negotiation, B-part dream (`11:05–16:56`), waking `休憩室`, Song 2, epilogue, OP-as-ED credits, C-part zipper stinger, and End Card. |
| **Japanese Subtitle Text** | `E12_ja_cues.tsv` (`482` main cues, `0` preview) | `COMPLETE_FOR_DECLARED_SCOPE` | `482/482` cues audited against direct audio; `14` divergence/control rows (`DIV-E12-001`–`014`) logged; programmatic quote-verification run in Phase E. |
| **High-Resolution `1080p` Stills** | `E12_frames_index.tsv` (`719` rows) | `COMPLETE_FOR_DECLARED_SCOPE` | `74` distinct indexed E12 frame IDs cited in final Reading — **`100.00%` verified** in `E12_frames_index.tsv`; native `1080p` crops/contact sheets inspected for credits (`001104`–`001153`), furigana (`000748`/`000855`), props (`000375`, `000653`, `000689`, `000709`, `000767`, `001064`, `001067`, `001133`), Azu body states (`000087`, `000587`–`000632`, `000849`, `001040`), MV1/MV2 visuals (`000308`, `000317`, `000958`, `001001`, `001011`, `001037`, `001042`), and `6 fps` zipper climax (`001164`, `001166`, `001167`). |
| **Deterministic Lossless Audio** | `E12_audio_no_preview.wav` (`1420.945 s`) | `COMPLETE_FOR_DECLARED_SCOPE` | **`100.00%` exact contiguous partition (`0.000 s` residual):** `20` `MUS-E12_0001`–`0020` (`1131.244 s`, `79.61%`) + `17` `ISL-01`–`17` (`284.832 s`, `20.05%`, incl. `VOC-E12_0001` `2.800 s`) + `5` `Z1`–`Z5` (`4.869 s`, `0.34%`); `8` E01–E11 stem locks, Reversed Door Spatial EQ, `16:56.95` mid-syllable sound bridge, and isolated pitch-preserved WAV auditions (`cue 122`, `189`, `301`, `399`, `411`, `474–482`). |

---

## §4. Phase C–E Direct Primary-Source Reconciliations & Canonical ID Crosswalk

### 4.1 Phase C Inter-Worker Reconciliations (`POST-CHK-E12-01`–`07`, Settled Against Primary Media)
1. **`POST-CHK-E12-01` (`cue 411`, `20:24–30`):** Pitch-preserved `0.72x` WAV audition proved recorded chorus sings **`「輪[リング]みたいにくるくる 空（そら）の真ん中立って」`** (`DIV-E12-009` confirmed; Music Specialist `ドーナツの` claim refuted).
2. **`POST-CHK-E12-02` (C-part `cues 474–482`, `23:12–34`):** Lossless WAV + `6 fps` strip confirmed **Keroppe (`杉田智和`)** speaks `100%` of C-part lines (`227.9 Hz` deadpan -> `+10.9` st `428.2 Hz` panic; Music Specialist `ISL-16`/`17` Yuina tag refuted).
3. **`POST-CHK-E12-03` (`000748`, `cue 301`):** `4x` `1080p` crop + WAV verified **`自称クリエイター 屑（くず） 土竜次郎（もぐじろう） 容疑者（26）`** (`5` kana; Visual typo `もぐらじろう` corrected) and spoken voiceless **`もぐたんこと`** vs. TSV `ごと` (`DIV-E12-007`).
4. **`POST-CHK-E12-04` (`001064`, `20:55.838`):** Full-res `1080p` crop verified **`12` memory orbs** in a 12-hour clockface ring around the floating Jomo train (correcting Principal/Music Stage 1 `10`-orb estimate).
5. **`POST-CHK-E12-05` (Azu body states):** Side-by-side `1080p` audit confirmed fuller body in Tokyo (`000087`), slender in shop/meadow (`000006`/`000180`/`000849`), voluntary dream street-slender (`000587`/`000591`/`000597`) -> cafe-fuller (`000606`/`000623`/`000624`/`000632`) toggle (`[DREAM-ONLY]`, correcting Principal Stage 1 `000591`), and serene fuller morning bed portrait in MV2 (`001040`).
6. **`POST-CHK-E12-06` (Linguistic, Song 1 lip-sync & title orthography):** Verified Mai `ONSCREEN_LIP` on `自分たちは` (`000047`), verified `DIV-E12-003` (`cue 122` `まぁー…`) & `DIV-E12-006` (`cue 189` `ん？ た(／だ)えかた？`), corrected Music Specialist on Song 1 Verse 1 (`cues 134, 136, 137, 138` have frontal `ONSCREEN_LIP`; only `cue 135` `OPEN`), verified `000653` Mitsumata pillar & `000375` `解答 / 今は小さな蕾でも`, and verified katakana **`『ユメミ誇レ！ユメ咲キ踊レ！』`** on both `001133` and `001067` (confirmed jointly with Critic §0.2).
7. **`POST-CHK-E12-07` (`000689`, `000572`):** Verified Keyaki Walk table prints are **E12 Eyecatch (`000560`) + E06 Eyecatch (`E06 000604`)** (correcting Principal Stage 1 E09 guess), while dream corkboard `000572` keeps its center empty.

### 4.2 Canonical Series ID Crosswalk (Continuing Cleanly From E11 High-Water Marks)
| Family | Entering E11 HWM | E12 Canonical Range Added / Adjudicated | Key Continuity Note |
|---|---|---|---|
| Locators / Spaces | `LOC-E11_0015` / `SPACE-E11_0006` | `MAEBASHI-V2-LOC-E12_0001`–`0014` & `SPACE-E12_0001`–`0010` | Movement-time locators separated cleanly from physical/magical/dream spaces; cue seams aligned (`CRIT-FIND-E12-008`/`009`). |
| Material Claims | `MAEBASHI-V2-CLM-0129` | `MAEBASHI-V2-CLM-0130`–`0145` (`16` claims) | Full finale coverage through C-part autonomous zipper & End Card. |
| Hypotheses | `MAEBASHI-V2-HYP-0066` | `MAEBASHI-V2-HYP-0001`–`0066` (**`66/66` series-end closed**) | Original E01–E11 propositions preserved 100% verbatim; exact distribution: **`38` `CONFIRMED`, `25` `PARTIALLY RESOLVED`, `3` `FALSIFIED`** (`0019`, `0024`, `0038`) + bounded residual `OPEN_AT_SERIES_END` register. |
| Character States / Behavior | `STATE-E11_0009` / `BEH-E11_0010` | `STATE-E12_0001`–`0009` & `BEH-E12_0001`–`0008` | Strict separation of waking reality vs. `[DREAM]` projections (`11:05–16:56`). |
| Voice / Divergences | `VOI-E11_0006` / `DIV-E11-018` | `VOI-E12_0001`–`0007` & `DIV-E12-001`–`014` | Includes `DIV-E12-014` cross-indexing `MUS-E12_0002`, `VOC-E12_0001`, and `MUS-E12_0010`. |
| Relationships / Interactions | `MAEBASHI-V2-REL-0036` | **`MAEBASHI-V2-REL-0037`** (`37/37` cumulative edges accounted) & `INT-E12_0001`–`0008` | Preserves split `REL-0011a`/`0011b`, superseded `REL-0026 -> REL-0030`, `REL-0027` (`お客` [CV: `田中しおり`]), and new `REL-0037` (`お客さん：花澤香菜`). |
| Music / Sound | `MUS-E11_0026` | `MUS-E12_0001`–`0020`, `ISL-01`–`17` (`VOC-E12_0001`), `Z1`–`Z5` | Exact `1420.945 s` (`100.00%`, `0.000 s` residual) + complete 12-episode `岸田勇気` spine synthesis. |
| Magic / Encounters / Ethics | `RULE-0049` / `ENC-E11_0001` / `ETH-0044` | `RULE-0050`–`0053`, `ENC-E12_0001`–`0002`, `ETH-0045`–`0048`, `ALT-E12-001`–`008` | `[DREAM-ONLY]` magic strictly quarantined; `ENC-E12_0002` obeys `"10th onscreen depicted customer arrival (in-story cumulative count [UNK])"`; `ALT-E12-008` adds pre-song co-causal test. |
| Visual Retrieval / Gaps / PECON | `OBS-E11_0014` | `OBS-E12_0001`–`0016`, `GAP-E12-01`–`08`, `PECON-E12-01`–`06` | `74` distinct `1080p` E12 frame IDs verified `100.00%` in `E12_frames_index.tsv`. |

---

## §5. Phase D–E Independent Critical Audit Adjudication & Critic §0 Self-Corrections

### 5.1 Complete Disposition of `CRIT-FIND-E12-001`–`011` (`11/11 ACCEPT_IN_FULL`)
*Every finding issued by `mw-critic-e12` (`RETURN_FOR_REVISION`: `4 BLOCKING`, `4 MATERIAL`, `3 MINOR`) was independently re-verified directly against `E12_ja_cues.tsv`, `14+` native `1080p` indexed frames, and `E11_exit_state.md` before acceptance:*

| Finding ID | Severity | Core Defect Identified | Principal Verification (`POST-REV-PR-E12-##`) | Disposition |
|---|---|---|---|---|
| `CRIT-FIND-E12-001` | **`BLOCKING`** | `13` fabricated/synthetic Japanese dialogue quotes + mis-cited cue anchors introduced during Phase C drafting (incl. probe `L77`). | `POST-REV-PR-E12-01` (automated + manual diff against `E12_ja_cues.tsv` & `probe_00m00s_00m30s.mp4`) | **`ACCEPT_IN_FULL`** — Purged 100%; every quote and cue re-anchored verbatim; automated quote audit confirmed `0` unmatched dialogue quotes. |
| `CRIT-FIND-E12-002` | **`BLOCKING`** | `9` visual/frame misdescriptions (`000547` meadow Mai vs. shop snap, `000709` clear hourglass present, `000855` Mai's phone vs. Kyoka's, `000849` upright couch vs. floor sprawl, `000666` shutter/phone vs. livestream, `16:15` sailor-uniform Eiko vs. lab coat, `000122` upright vs. deep bow/cups, `000180`/`000197`/`000208` on-body uniforms & intact counter, `000308`/`000360` rehab corridor vs. hospital bed/falling exams, `001153` Eiko rose vs. `000560` freeze). | `POST-REV-PR-E12-02` (direct visual inspection of native `1080p` indexed stills `000122`, `000180`, `000197`, `000208`, `000307`, `000308`, `000317`, `000360`, `000547`, `000666`, `000709`, `000767`, `000805`, `000849`, `000855`, `001153`) | **`ACCEPT_IN_FULL`** — All `9/9` visual/frame claims corrected across both Reading and Cumulative State. |
| `CRIT-FIND-E12-003` | **`BLOCKING`** | Erased Eiko's explicit customer-harm confession (`cue 154` `お客さんにもひどいことを`) & Yuina's apprentice-responsibility pledge (`cues 155–156`); misattributed Mai's `cue 186` to Choko. | `POST-REV-PR-E12-03` (`E12_ja_cues.tsv` `cues 152–156, 185–191` + `seg03`) | **`ACCEPT_IN_FULL`** — Restored `cues 152–156` across narrative, `REL-0010`, `ETH-0046`, `CLM-0135`, and `HYP-0065`; restricted `cues 185–186` to Mai (`REL-0015`) and `cues 190–191` to Choko (`REL-0011b`). |
| `CRIT-FIND-E12-004` | **`BLOCKING`** | Seiyū `田中しおり` used as customer character name (`REL-0027`/`ENC-E12_0002`); E05 `無難コーディネーター熊井` miscalled `"gaming identity"` and E05 stolen `マポ` misdescribed; frozen E06/E11 `HYP-0022`/`0025`/`0028`/`0042`/`0055` flattened. | `POST-REV-PR-E12-04` (direct verification against `E11_exit_state.md` `REL-0027` & `HYP` rows) | **`ACCEPT_IN_FULL`** — Restored **`お客` (CV: `田中しおり`)**, accurate E05 fashion SNS / Miss Contest repeat-voting facts (`E05 cues 321–323`), and exact `E11_exit_state.md` `HYP` continuity. |
| `CRIT-FIND-E12-005` | **`MATERIAL`** | Omitted 4 verified `obs_visual_acting.md` findings (Young Mai & Young Yua stadium cameo `001037`, 4 bronze customer-statue mirrors `001001`/`001011`, 5 water-mirror portals `000958`, donut-hole optical POV `000732`). | `POST-REV-PR-E12-05` (native `1080p` visual inspection of `000732`, `000958`, `001001`, `001011`, `001037`, `001042`) | **`ACCEPT_IN_FULL`** — All 4 visual sequences restored into `§4.1`, `§5.2`, `§7.3`, and Cumulative State. |
| `CRIT-FIND-E12-006` | **`MATERIAL`** | Over-claimed closure on `HYP-0050`/`0060`/`0061`/`0062` (exact verbatim E09 `"私の願い"` unquoted; literal `"忘れ物"` = missing `私物` `cues 28, 58, 70`). | `POST-REV-PR-E12-06` (`E12_ja_cues.tsv` `cues 27–29, 58, 70, 109–116`) | **`ACCEPT_IN_FULL`** — Bounded `HYP-0050`/`0060`/`0061`/`0062` cleanly as `PARTIALLY RESOLVED` separating disclosed doctor wound/apology from unquoted E09 wording and exam outcome. |
| `CRIT-FIND-E12-007` | **`MATERIAL`** | Missing competing-cause test for Song 1 `M3` vs. prior verbal de-escalation (`あなた` `cue 120` -> `ユイナちゃん` `cue 133` at `05:56.35`, before `05:57.80` piano onset). | `POST-REV-PR-E12-07` (`E12_ja_cues.tsv` `cues 120–133` + `MUS-E12_0006` onset `05:57.80`) | **`ACCEPT_IN_FULL`** — Added explicit co-causal analysis `ALT-E12-008` and updated `§5.2`/`§5.3`/`CLM-0133`–`0134`. |
| `CRIT-FIND-E12-008` | **`MATERIAL`** | Post-song dialogue `cue 415` (`21:05.03`) misplaced inside Song 2 (`LOC-E12_0012` / `§5.2`); non-sung sky title `001067` placed in lyric column. | `POST-REV-PR-E12-08` (`E12_ja_cues.tsv` `cues 400–415`) | **`ACCEPT_IN_FULL`** — Bounded Song 2 strictly to `cues 400–414` and moved `cue 415` to `LOC-E12_0013` (`cues 415–426`). |
| `CRIT-FIND-E12-009` | **`MINOR`** | Off-by-one cue seam boundaries on `LOC-E12_0001`–`0003` and `0009`–`0010`. | `POST-REV-PR-E12-09` (`E12_ja_cues.tsv` timestamps) | **`ACCEPT_IN_FULL`** — Aligned strictly to `1–7`, `8–44`, `45–82`, `209–277`, `278–341`. |
| `CRIT-FIND-E12-010` | **`MINOR`** | Non-dialogue uncaptioned vocals (`MUS-E12_0002`, `MUS-E12_0010`, `VOC-E12_0001`) not cross-indexed in `§6.3`. | `POST-REV-PR-E12-10` (cross-audit of `§5.1` vs. `§6.3`) | **`ACCEPT_IN_FULL`** — Added `DIV-E12-014` cross-index row in `§6.3` and Cumulative State §4.13. |
| `CRIT-FIND-E12-011` | **`MINOR`** | Handoff §15.6 referential-clarity spot-audit defects (`INCORRECT_IDENTITY_OR_ATTRIBUTION`). | `POST-REV-PR-E12-11` (three-section re-audit across synopsis, middle, conclusion) | **`ACCEPT_IN_FULL`** — All attribution flips resolved (`UNNECESSARY_GENERICIZATION: 0`, `INCORRECT_IDENTITY_OR_ATTRIBUTION: 0`). |

### 5.2 Transparent Record of Critic §0 Pre-Exposure Self-Corrections
Following Stage 1 freeze, `mw-critic-e12` audited its own frozen `obs_critic_pre_exposure.md` against primary E12 media and transparently recorded four self-corrections, all aligned with the finalized integration:
1. **Azu's Dream Cafe Body (`000606`, `000624`):** Upgraded Stage 1 unresolved note -> confirmed Azu shifts voluntarily inside Yuina's dream from street-slender (`000597`) to cafe-fuller (`000606`/`000624`, frog picture book on shelf) and back to street-slender (`000657`).
2. **Song 2 Sky Brush Calligraphy (`001067`):** Self-corrected Stage 1 hiragana `き` read -> confirmed both `001067` and `001133` read katakana **`キ`** (`ユメミ誇レ！ユメ咲キ踊レ！`).
3. **Additional Lossless Audio Divergences & *Gikun*:** Confirmed `cue 122` (`まぁー…`), `cue 189` (`ん？ た(と)えかた？`), `cue 399` (`歌お(う)`), the 3rd uncaptioned Eiko `うん` (`09:31.8`) + Mother `あっ…` (`09:19.6`), and `cue 411` *gikun* `リングみたいにくるくる` + sung `空の真ん中立って`.
4. **MV2 Audience Cameo (`20:34–20:36.75`, `001037`):** Identified the two cheering brown-haired girls amidst rainbow Keroppes as **young Kamiizumi Mai and young Hosaka Yua** (matching `E05 000818`).

---

## §6. Handoff §15.6 Named-Subject, Attribution & Automated Hygiene Receipt

- **Named-Subject & Referential Clarity:** `UNNECESSARY_GENERICIZATION: 0` | `INCORRECT_IDENTITY_OR_ATTRIBUTION: 0` across sampled synopsis, middle tables, and series-end closure. Concealed/uncredited/credit-only subjects remain explicitly bounded (`お客さん：花澤香菜` backlit silhouette; `お客` [CV: `田中しおり`]; credit-only `悟りの魔女` & `寧音` [reading `[UNK]`]; uncredited `栄子の母` & TV news anchor).
- **Encoding & Formatting Hygiene (Verified Across All 3 Deliverables):** UTF-8 (no BOM), LF `\n` (`0` `\r`), `0` trailing whitespace, `0` broken Markdown tables, `0` private filesystem paths (zero drive-letter paths or working-directory roots), `0` transient diagnostic filenames, and `0` host-harness telemetry leaks in Reading and Cumulative State.
- **Longitudinal Preservation Audit (`MAEBASHI_V2_INDEPENDENT_STATE.md` vs. `E11_exit_state.md`):** Programmatically verified `100.00%` byte-for-byte verbatim preservation of ALL prior E01–E11 non-HYP ledger rows, ALL `66/66` original `HYP-0001`–`0066` propositions & falsification triggers, and ALL `E01–E11 Frozen Delta` blocks.

---

## §7. E11 -> E12 Prospective Delta, Series-End 4-Tier Knowledge Walls & Final Published Candidate Hashes

### 7.1 E11 -> E12 Prospective Hypothesis Delta (`66/66` Series-End Adjudicated)
- **Entering E12 Open Horizon (`HYP-0061`–`0066` + carried-forward open items):** Resolved cleanly at the series-finale boundary (`00:23:40.963`) without speculative Season 2/E13 forecasting: **`38` `CONFIRMED`**, **`25` `PARTIALLY RESOLVED`** (explicitly marking every genuine series-end open facet), and **`3` `FALSIFIED`** (`HYP-0019`, `0024`, `0038`).
- **Key Finale Closures:** `GAP-E11-08` unmuted (`cues 8–44`); Eiko's doctor/rehab origin disclosed (`000308`), customer-harm apology spoken (`cue 154`), Yuina's apprentice accountability pledged (`cues 155–156`), and Eiko's bedroom door unlocked (`000479`, Reversed Door Spatial EQ); Mogutan's waking criminal arrest (`屑 土竜次郎`, 26) corroborated on **Mai's smartphone (`000855`)**; film roll reaches `0` (`001084`); and Keroppe's 12/12 back zipper unzips autonomously into white-pink radiance (`001164`, `001166`).
- **Series-End 4-Tier Active Knowledge Walls:**
  - *Tier 1 (Viewer-Only / Open to All):* C-part autonomous glowing zipper (`001164`/`001166`), Keroppe ontology & `悟りの魔女` tie, waking post-`Wither` reversal of `寧音`/`01634` customers (`GAP-E12-05`), backlit 10th customer (`001090`), Eiko's exact E09 `"私の願い"` phrasing & exam result, restored-shop `マポ` tally, final `5` camera shots (`001084`) & unfilled corkboard center (`000572`).
  - *Tier 2 (Asymmetric/Household):* Azu's fuller body withheld from Eiko (`cues 37–40`); `栄子の母` unaware of Witch-Verse/`Wither` behind desk crystal rose (`000481`).
  - *Tier 3 (Intra-Team Shared):* Restored shop, Keroppe's name attachment, post-wish solidarity, prior E03–E09 disclosures (`無難コーディネーター熊井` fashion SNS + E09 `ゲーム実況`, Choko care, Kyoka Mogutan).
  - *Tier 4 (Newly Publicly Broken in E12):* Eiko's doctor aspiration & customer-harm remorse (`109–116`, `154`), muted E11 `19:13` decision (`22–43`), Keroppe's attachment to `"ケロッペ"` (`192–193`), and Mogutan's criminal arrest (`000748` = `000855`).

### 7.2 Final Published Candidate Artifacts (Phase E Immutable Receipts)
| Published Candidate Artifact | Role | Size (`B`) | Lines | SHA-256 Digest |
|---|---|---:|---:|---|
| `MAEBASHI_V2_E12_INDEPENDENT_AV_READING.md` | Final E12 Independent Continuous-AV Reading | `156,537` | `588` | `be6ba15123af9d8d039ff1075aac207c20a3b13226459f6a991d94eb681e95c9` |
| `MAEBASHI_V2_INDEPENDENT_STATE.md` | Complete `E01`–`E12` Cumulative State Ledger (`+53,727 B` E12 delta over `E11_exit_state.md`) | `583,240` | `1,298` | `3dbb4b7f9ad7b0fb721aef782ca2022ec99ff08f3472b0258b11fb11c8ccf895` |
| `MAEBASHI_V2_E12_UNIT_TRANSACTION.md` | This E12 Unit Transaction & Governance Record | *(see Phase E verification receipt)* | *(see receipt)* | *(self-referential; reported in Coordinator receipt)* |

---

## §8. Formal Run-Local Closeout Decision

- **Unit Decision (`MAEBASHI-E12`):** **`ACCEPTED_WITHIN_INDEPENDENT_RUN`** (`status: draft_noncurrent`, `do_not_use_as_current_authority: true`).
- **Sequential Series Milestone:** All **`12/12` sequential TV episodes (`MAEBASHI-E01` through `MAEBASHI-E12`)** of *Maebashi Witches* are now complete inside blind independent run `MAEBASHI-V2-IND-AV-01` (`0` isolation violations across Stage 1, full continuous-AV coverage of every episode, `66/66` prospective hypotheses adjudicated at the series-finale horizon, `37/37` cumulative directed relationship edges accounted, and `100.00%` contiguous audio partitioning across the finale).
- **Next Authorized Stage:** Ready for Coordinator-directed post-series **independent completion / role-gap audit** and **frozen independent retrospective** prior to any V1 reconciliation.
