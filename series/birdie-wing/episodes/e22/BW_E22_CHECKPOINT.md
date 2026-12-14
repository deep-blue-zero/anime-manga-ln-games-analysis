---
title: "Birdie Wing — BW-E22 Checkpoint"
artifact_id: BW_E22_CHECKPOINT
artifact_type: episode_checkpoint
series: birdie-wing
episode: BW-E22
season_alias: S02E09
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Accepted transaction checkpoint and exiting canonical state for BW-E22 (S02E09)"
source_boundary: "BW-E01–BW-E22 (S01E01–S02E09) admitted"
created: 2026-12-13
last_updated: 2026-12-13
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E22 Checkpoint (`S02E09`: `『オーバー・ザ・レインボー』`)

## 1. Witness Receipt, Execution Profile & Three-Role Isolation Audit

- **Witnesses & Hardware Execution:** `BW-E22-W01` (`Birdie Wing - S02E09.mkv`, `1,080,449,339` bytes, `1420.920 s`, `hevc Main 10` `1920x1080` `24000/1001 fps` `SHA256=5fb74030…`, Japanese `Main FLAC 2.0` `48000 Hz` `SHA256=fc3bbc6e…`, Jimaku SRT `294` cues `0.0 s` offset, `CHAPTERS: []`) and `BW-E22-B01` (`562` kept `1080p` frames, `29` contact sheets, `1420.920 s` stereo FLAC). Native RTX 3080 Ti NVDEC (`-hwaccel cuda`) executed with `0` errors and `0` CPU fallbacks across all three roles.
- **Deterministic Tail Quarantine (`CH-10`):** Post-ED C-part ends at `23:39.918`, hard-cutting to exact **`24` pure 10-bit black frames** (`23:39.918`–`23:40.920`, `1.002 s`; `blackdetect` `0.960 s` across `23` PTS intervals), frame-locked to the exact last non-zero `48 kHz` PCM sample at **`23:39.9185`** (`1.0015 s` strict `-∞ dB` digital zero; `silencedetect -50 dB` `23:39.719`–`23:40.920`, `1.201 s`). **Zero `次回予告` preview.**
- **Independent Multi-Agent Isolation (`blind_order_achieved: true`):**
  - **Principal & Integrator (`Gemini 4 Neon`, XHigh):** Inspected `294/294` cues, `10/10` continuous stereo MP3s, `29/29` contact sheets, `18` + `4` arbitration short `48 kHz` WAVs, and `5` + `1` arbitration NVDEC `1080p` grids; froze `principal_candidate.md` strictly prior to opening any Specialist or Reviewer artifact.
  - **Independent Specialist (`bw_independent_specialist`, `Model: inherit`, fresh context):** Blind inspection of `10/10` continuous audio, `34` short `48 kHz` WAVs, `29/29` contact sheets, and `15` NVDEC `1080p` grids -> `spec_e22_report.md`.
  - **Independent Critical Reviewer (`bw_critical_reviewer`, `Model: inherit`, fresh two-stage context):** Stage 1 blind inspection (`10/10` audio, `24` short `48 kHz` WAVs, `29/29` contact sheets, `11` NVDEC grids -> frozen unaltered `reviewer_blind_obs.md`) followed by Stage 2 adversarial cross-audit (`3` extra `48 kHz` WAVs, `12 fps` dunk burst, `1:1` native grids, `BW_E18` canon check -> `reviewer_stage2_challenges.md`).

## 2. Stage 2 Challenge & Reconciliation Ledger (`CH-01`–`CH-11`, `SC-01`–`SC-04`, `PR-01`–`PR-08`)

| ID | Summary of Challenge / Lock | Principal Arbitration & Disposition |
| --- | --- | --- |
| `CH-01` | `BW-CL-0006` canonical 3-tier `Arios` taxonomy (`BW_E18` L108 places wordmark-only clubs in Tier 3 AND already counted Eve's `1W` Driver!) | **ADOPTED (`REVISE BOTH`):** Verified directly in `BW_E18_DEEP_READING.md` L103–L109. Locked **Tier 1 = `34` (`35`, `+0` new)**, **Tier 2 = `43` (`44`, `+0` new)**, **Tier 3 = `49` (`50`, `51` if separate `B18` bag & `1W`; `+1` strictly new `Eve 3W Spoon` `11:07.130`)**, with carried-forward `1W` Driver **DESTROYED (`18:44.00`)**; Japan physical diegetic = **`0`**. |
| `CH-02` | Principal citation (`BW-E17 C0166` vs. `E19` for Alan), `Michael Barton` surname, `アラン・ハーベー`, & `5` cue-ID/quote slips | **ADOPTED (`REVISE PRINCIPAL`):** Verified `arb_c0012_alan.wav` (`アラン・ハーベー`) and exact cues (`C0087`–`C0089` `醜い言い訳だ`, `C0135`–`C0137`, `C0145`–`C0148`, `C0177`–`C0178`); standardized `Michael Barton` (`Evangeline Burton` TV chyron only). |
| `CH-03` | Verbatim forecast adjudication (`FC-02` `CONFIRMED` narrowly via `(a)` CM activity; `FC-03` strictly `(c)`; `FC-04` strictly `(a)`) | **ADOPTED (`REVISE PRINCIPAL`):** Aligned all `4` forecasts `100%` with verbatim `BW_E22_ENTERING_FREEZE.md` §3 disconfirmation criteria. |
| `CH-04` | Reconcile unmarked splits (`23+1=24`, adding `C0246` Amane→Aoi), `[ﾏｲｸ]`→`[ﾓﾆﾀ]` EQ flip (`C0171`), `4` uncaptioned blocks & false-split clearances | **ADOPTED (`REVISE BOTH`):** Directly confirmed `arb_c0246_split.wav`, `arb_c0170_171_eq.wav`, and `arb_c0292_294_ovlp.wav` (`C0293` triple overlap with uncaptioned Ichina `イヴさん！`). |
| `CH-05` | `1247.583 s` zero-bounce slam-dunk, deduced `-8` / `~205Y`, strike stroke-play `"conceded"` (`Rule 3.3c`), log Day 4 `1H` elided layup | **ADOPTED (`REVISE PRINCIPAL` / `REFINE SPECIALIST`):** Directly confirmed zero-bounce plunge inside cup at `1247.583 s` on `12 fps` `grid_arb.jpg`; marked `-8` and `~205Y` deduced; cut-elided Aisha's putt. |
| `CH-06` | `2H` rangefinder `1:1` HUD (`0` base-rule `Rule 4.3a(1)` slope breach; keep `Model Local Rule G-5`), `Rule 1.2a`/`10.3c` on Leo, compliant `6.4b`/`13.2a(2)`/`10.2b(4)` | **ADOPTED (`REVISE PRINCIPAL` / `REFINE SPECIALIST`):** Verified `260.0 s` HUD on `grid_arb.jpg`; corrected `Rule 10.2` → `Rule 1.2a`/`10.3c`; integrated all compliant rules checks. |
| `CH-07` | 3-tier lip-sync refinements (`C0004` Leo open/gritting `15.0 s`; `C0177` Tier-2 sealed-lip power-reverb crescendo; `C0156`/`C0269` misapplied `《》`) | **ADOPTED (`INTEGRATE & REFINE`):** Directly verified `15.0 s` Leo gritting teeth and `804.2 s` Eve closed lips on `grid_arb.jpg`. |
| `CH-08` | Leo's cold-open ball emblem = **two crossed broadswords** (NOT golf clubs) | **ADOPTED (`REVISE PRINCIPAL`):** Confirmed hilts/crossguards/pommels on `grid_a_arios_props.jpg` r1c1. |
| `CH-09` | Clarify Eve's `BW-E16`/`E20` prior `パパ = カズヒコ` knowledge & append dual `15歳` lock (`C0073`/`C0171`) to `BW-CL-0018` | **ADOPTED (`REVISE & APPEND`):** Integrated into §4.2, §5.1, and `BW_EVIDENCE_AND_CLAIM_LEDGER.md`. |
| `CH-10` | Reconcile exact `24` black frames (`1.002 s` vs. `blackdetect` `0.960 s`), `-50 dB` (`1419.719 s`) vs. zero-sample PCM (`1419.9185 s`), & `21:41.759` ED cut | **ADOPTED (`RECONCILE ALL THREE`):** Recorded both metrics cleanly in §1 and Source Register. |
| `CH-11` | Preserve `18H` re-drawn Burst bandages (`1084.5 s`), broken heel stub/debris (`1129.0 s`), Leo `BW-TQ-041` indexing, `BW-AC-033` `C0289` link, `C0110` Amuro, `ARBA`↔`ALBA`, glove, steak & smile-cramp | **ADOPTED (`INTEGRATE`):** Verified `1084.5 s` bandages and `1129.0 s` heel stub/debris directly on `grid_arb.jpg`; all `6` items preserved. |
| `SC-01`–`04` & `PR-01`–`08` | Reviewer Stage 1 self-corrections (`BW-E18` Tier 3/`1W`, unsigned RF & broadswords, `24` frames, `C0191`/`C0177`) & `8` three-way `PRESERVE` locks | **LOGGED & PRESERVED:** `22/22` 1P pronoun match (incl. Aisha `C0181` `わたし`), `16` ED cast roles, `0` Japan `Arios`, `BW-E22-FC-01` strong confirmation locked. |

## 3. Verbatim Forecast Adjudication Summary (`BW_E22_ENTERING_FREEZE.md` §3)

| Forecast ID | Adjudication | Verbatim Evidence Summary |
| --- | --- | --- |
| `BW-E22-FC-01` | **`CONFIRMED`** | All `3` prongs `(a)`, `(b)`, `(c)` satisfied: closes `BW-CT-030` (Day 3–4 standings, `-8` deduced walk-off Eagle victory), depicts direct Aisha/Leo head-to-head battle & backstory (Aisha `Arios` bag stays `OPEN`), and depicts Eve earning pro status alongside severe physical/driver-shattering `Burst` limits. |
| `BW-E22-FC-02` | **`CONFIRMED`** *(narrowly via sub-prong `(a)` CM/press activity ONLY)* | Tokyo `ARBA` CM rehearsal (`08:10`–`09:01`) and green-screen CM shoot (`14:49`–`21:20`) falsify the verbatim disconfirmation criterion; `ナムコ・クラシック` debut deferred to next week; `(b)` Reika & `(c)` health/Amuro/Kinue = `0`. |
| `BW-E22-FC-03` | **`CONFIRMED`** *(strictly via prong `(c)`)* | Leo explicitly speaks Alan's underworld `"monster"` past aloud (`C0012`) and clarifies his generational successor motive (`C0013`–`C0021`, `C0272`–`C0276`); `(a)` `全英` timeline, `(b)` verbalized firewall resolution (despite loud bare-`カズヒコ` tee shout), and Klein's Leo follow-up stay `OPEN`. |
| `BW-E22-FC-04` | **`CONFIRMED`** *(strictly via prong `(a)`)* | `BW-TQ-040` (`Burst`) hits acute physical/equipment breakdown and is joined by `BW-TQ-042` (`オーバー・ザ・レインボー`); `(b)` NOT met (`+0` Tier-1 `Arios`, `0` Japan; `+1` Tier-3 `3W` Spoon only); `(c)` dormant threads = `0`. |

## 4. Exiting Canonical State & Handoff Boundary (Entering `BW-E23` / `S02E10`)

- **Committed High-Water Mark (upon commit):** `BW-E22` (`S02E09`, `『オーバー・ザ・レインボー』`).
- **Competitive & Access State:** `BW-CT-030` **CLOSED** (`Winner Evangeline Burton`, `-8` deduced; `Aisha` `-6` thru `17H`, `18H` birdie cut-elided; `Janet Hunt` `-2 T5` at `9H`); `BW-AC-033` mandatory win met → **`BW-AC-039`** (European pro status achieved + `Arios` contract triggered `C0289`, **immediate medical collapse cliffhanger `OPEN`**; `Arios` `1W` driver **DESTROYED**). Aoi's **`ナムコ・クラシック`** prep starts next week (`BW-AC-038`); Reika `BW-AC-035` remains `OPEN`.
- **Epistemic Firewalls & Trackers Exiting `BW-E22`:**
  - `BW-CL-0051` (Alan underworld `"monster"` spoken aloud `C0012` + licensed `鍼灸師` `C0098`) **MATERIALLY ADVANCED**; `BW-CL-0017` (Leo successor motive) clarified; Aisha's impoverished/illiterate rescue origin disclosed (her `Arios` bag reason stays `OPEN`).
  - `BW-CL-0046`: Leo shouted bare `カズヒコ` (no surname) aloud on `18H` tee (`C0233`–`C0234`) in front of Ichina & Aisha (`0` verbalized uptake -> `OPEN`); **Michael Barton** (`BW-CL-0046`/`BW-CL-0019`) & **Eve** (`BW-CL-0039` Aoi = Amuro's daughter) remain **UNBREACHED**.
  - **Diegetic `Arios` (`BW-CL-0006`):** **Tier 1 = `34`** (`35` if separate `B18` bag), **Tier 2 = `43`** (`44`), **Tier 3 = `49`** (`50`, `51` if BOTH bag & `1W` separate — `+1` strictly new `Eve 3W Spoon`, carried-forward `1W` Driver **DESTROYED**); **Present-day Japan physical diegetic = `0` (`BW-E09`–`BW-E22`)**.
  - **Dual `15歳` lock (`C0073`/`C0171`)** appended to `BW-CL-0018`; **Kinue sling** `0/0` (resolved); **Aoi `48`-in driver** `0`; dormant S1/S2 threads (`Klein→Leo`, `Reika`, `Kinue`, `Amuro`, `Aoi headache`, `Rose`, `Catherine/Rimelda`, shipwreck-fire, Nadaminami/Kōran) all `0`.
  - **Next Cumulative Ledger IDs:** `BW-CT-032` / `BW-TQ-043` / `BW-AC-040` / `BW-PS-138` / `BW-RL-139` / `BW-E23-EV-001` / `BW-CL-0073`.
- **Next Permitted & Candidate Operation:** **`BW-E23` (`S02E10`)** — **SPECIAL UNREVIEWED MACHINE TRANSCRIPT PROTOCOL ACTIVE:** Use the `BW-E23` generated machine cue file strictly as a passage locator; verify ALL material wording, speaker attributions, and pronouns directly via `48 kHz` Japanese audio across all `3` roles; leave exact claims requiring independent verified Japanese text `OPEN` until such text exists.
