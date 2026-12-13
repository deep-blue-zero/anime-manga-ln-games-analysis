---
title: "Birdie Wing — BW-E23 Checkpoint"
artifact_id: BW_E23_CHECKPOINT
artifact_type: episode_checkpoint
series: birdie-wing
episode: BW-E23
season_alias: S02E10
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Accepted transaction checkpoint and exiting canonical state for BW-E23 (S02E10)"
source_boundary: "BW-E01–BW-E23 (S01E01–S02E10) admitted"
created: 2026-12-13
last_updated: 2026-12-13
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — BW-E23 Checkpoint (`S02E10`: `『夢を叶えるために』`)

## 1. Witness Receipt, Unreviewed-Transcript Compliance & Three-Role Isolation Audit

- **Witnesses & Hardware Execution:** `BW-E23-W01` (`Birdie Wing - S02E10.mkv`, `768,836,598` bytes, `1421.090 s`, `hevc Main 10` `1920x1080` `24000/1001 fps` `34,072` frames `SHA256=ddd16a5d…`, Japanese `Main FLAC 2.0` `48000 Hz` `SHA256=1b404d7a…`, Stream `2` unreviewed local CUDA `faster-whisper` SubRip `336` cues, `CHAPTERS: []`) and `BW-E23-B01` (`496` kept `1080p` frames, `25` contact sheets, `1421.090 s` `48 kHz` stereo FLAC). Native RTX 3080 Ti NVDEC (`-hwaccel cuda`) executed with `0` errors and `0` CPU fallbacks on all `BW-E23` video decodes across all three roles *(Stage 2 cross-checks against `6` admitted Season 1 H.264 Hi10P frames from `S01E01`/`S01E13` triggered expected H.264 10-bit CPU fallback, logged transparently)*.
- **Mandatory `BW-E23` Unreviewed Machine-Transcript Protocol:** All three independent roles treated `prin_dialogue.txt` (`336` unreviewed `faster-whisper` cues, `0` speaker labels) strictly as a passage locator aid, verified **`100%` of continuous Japanese stereo audio (`a01`–`a10`)** + **`100+` combined short lossless `48 kHz` WAVs** + **`1:1` native `1080p` on-screen text/credits**, caught **`5` major complete speech blackouts (`~179 s`)**, `2` OP hallucinations, and `20+` critical garbles, and quarantined all exact claims requiring independent verified Japanese text strictly as **`OPEN`** ([E23 Reading §5.4](BW_E23_DEEP_READING.md)).
- **Deterministic Tail Quarantine (`CH-08`, `PRESERVE-07`):** Final `製作 BN Pictures テレビ東京` card holds over Amane's C-part start through `1403.2 s` (gone by `1404.0 s`); C-part ends `1420.044 s`, cutting to exact **`24` black frames** (`1420.085`–`1421.045 s`, visually pure black `RGB ∈ {0,1}`, neutral chroma `stdev=0.0`, Moozzi2 10-bit dithered TV-black `Y ∈ [59,69] mean=63.9986 std=0.9709`); `-50 dB` silence begins `1419.594250 s`; sample-exact last non-zero `48 kHz` PCM frame is **`68,164,085` (`1420.085104 s`, `L=-1, R=0`)** followed by **`48,234` digital-zero samples (`1.004875 s`)**; **zero `次回予告` preview** and **zero commercial eyecatch**.
- **Independent Multi-Agent Isolation (`blind_order_achieved: true`):**
  - **Principal & Integrator (`Gemini 4 Neon`, XHigh):** Blind pass (`336/336` locator cues, `10/10` continuous audio slices, `39` + `2` arbitration short `48 kHz` WAVs, `25/25` contact sheets, `54` ED sweep frames, `20+` + `5` arbitration `1080p` frames) frozen at `principal_candidate.md` strictly prior to opening any Specialist or Reviewer artifact.
  - **Independent Specialist (`bw_independent_specialist`, `Model: inherit`, fresh context):** Blind audio-first pass (`10/10` audio, `41` short `48 kHz` WAVs, `25/25` contact sheets, `16` NVDEC `1080p` grids, deterministic NVDEC/PCM scans) -> `spec_e23_report.md`.
  - **Independent Critical Reviewer (`bw_critical_reviewer`, `Model: inherit`, fresh two-stage context):** Stage 1 blind audit (`10/10` audio, `27` short `48 kHz` WAVs, `25/25` contact sheets, `88` ED frames + `95` `1080p` frames, `1 fps` eyecatch scan -> frozen unaltered `reviewer_blind_obs.md`) followed by Stage 2 adversarial cross-examination (`4` extra `48 kHz` WAVs, `4` NVDEC/canon comparison grids -> `reviewer_stage2_challenges.md`, including `4` transparent self-corrections).

## 2. Stage 2 Challenge & Reconciliation Ledger (`CH-01`–`CH-11` + `PRESERVE-01`–`07`)

| ID | Summary of Challenge / Lock | Principal Arbitration & Disposition |
| --- | --- | --- |
| `CH-01` | **`BWM` Clubhouse Trio (`19:55`–`20:05`) — ALL 3 blind reports corrected via side-by-side `BW-E01`/`E22` proof** | **ADOPTED IN FULL:** Directly verified on `s2_grid3` p5–9 & `s2_grid4` p1–4: `19:55.3` `来たわ…` = **Janet Hunt (UNCREDITED)**; `19:57.1` `あの女…` = **Hélène Robert (`高橋ミナミ`, CREDITED Card 1, first comeback since `BW-E01`–`E03`)**; `20:02.4` `今日は負けない！イヴ！` = **Aisha Kanbatta (`芹澤 優`, CREDITED Card 1)**. |
| `CH-02` | **Eve's crimson `Arios` bag is `100%` carried forward from `BW-E21`–`E22` (`+0` NEW) — `PRESERVE` Principal, retract Specialist & Reviewer S1** | **ADOPTED IN FULL:** Directly verified on `s2_grid3` p1–4 (`BW-E21` `891.5`/`1254.0 s` vs. `BW-E23` `1384.0`/`1405.5 s`). Exiting totals UNCHANGED (**Tier 1 `34`/`35`, Tier 2 `43`/`44`, Tier 3 `49`/`50`/`51`**, Japan physical diegetic = **`0`**); `BW-E23-FC-04` confirmed strictly via `(a)` & `(c)` only (`(b)` negative). |
| `CH-03` | **`The White Hart` (`06:07.5` & `06:58.0`): BOTH Klein Clara (silent tray) & Lily Lipman (uncredited shout `C0097`) appear** | **ADOPTED IN FULL:** Directly verified on `arb_0368_whitehart.jpg`, `arb_0419_whitehart_speaker.jpg`, `arb_w_0658_whitehart.wav`, & `s2_grid1` p5–8 (`0` Leo-puzzle follow-up for Klein; `2` uncredited speaking returning characters: Lily & Janet). |
| `CH-04` | **Principal `+7`–`+11 s` slice-offset timestamp drift, missed Blackout #3 (`13:08.9`–`13:44.9`, `36 s`), & Blackout #2 boundary (`08:05.84`–`09:20.44`)** | **ADOPTED IN FULL:** Re-anchored every timestamp to deterministic `BW-E23-W01`/`B01` source clock (`OP 00:24.024–01:54.031`, `Title 03:28.42–03:32.462`, `20日後 03:32.462`) and catalogued all **`5`** Whisper blackouts (`~179 s`) accurately. |
| `CH-05` | **Year-2 March Opener dissolve chyron `バンダイナムコ・レディース・オープン` (`17:48`–`17:50.5`) — `PRESERVE` Specialist** | **ADOPTED IN FULL:** Directly verified on `arb_1070_march_chyron.jpg` & `s2_grid2` p3–5; Aoi's `3-for-3` pro win streak is `100%` named (`NAMCO CLASSIC` → `Bandai Namco Ladies Open` → `Build Strike Cup`). |
| `CH-06` | **`08:35` Room `104` flashback (`513`–`525 s`): Kinue `0/4` sling-free scenes & Amane beside Aoi** | **PARTIALLY ADOPTED / NUANCED ON `48 kHz` VOICE:** **ADOPTED** raising Kinue to **`0/4` sling-free scenes** + Room `104` + Amane standing visibly beside Aoi witnessing Kinue's answer; **QUALIFIED/REJECTED** attributing `あの、監督はどこか体が悪いのですか？` to Amane — direct `48 kHz` vocal timbre (`瀬戸麻沙美`, `s2_w03`) + `513.0 s` open-mouth lip-sync (`s2_grid1` p9) prove **Aoi** speaks the question while Amane stands beside her. |
| `CH-07` | **Fine `48 kHz` wording & rules (`体を休めること`, `チップイーグル` + `Rule 13.2a(2)`/`MLR G-10`, `もうちょっと頑張って！あと10！`, sub-mask `04:37` record `OPEN`)** | **ADOPTED IN FULL:** Directly verified on `arb_w_1110_yasumeru.wav`, `s2_w02`, & `w06`–`w07`; added sub-mask `04:36.5`–`04:38.5` Namco record phrase to explicit `OPEN` text list. |
| `CH-08` | **Title start `03:28.42`, `製作` card hold through `1403.2 s`, `24` dithered 10-bit black frames, & sample-exact PCM `68,164,085` (`48,234` zeros)** | **ADOPTED IN FULL:** Verified on `s2_grid1` p1–4, `tail_pcm.wav`, and NVDEC `blackdetect`/`showinfo`; recorded exact values in §1 and Source Register. |
| `CH-09` | **`NAFRECE AIRLINES` (`C`), `BW-E22`→`E23` collapse re-staging seam, UK `GIVE WAY`/`STOP`, & C-part guard count** | **ADOPTED WITH ONE PRECISION REJECTION:** **ADOPTED** `NAFRECE AIRLINES` (`arb_1408_nafrese.jpg`), post-ELO collapse re-staging seam, and UK road signs (`857 s`); **REJECTED** `"NOT two guards"` claim — native `1080p` `F:000797` (`00:23:35.100`) visibly depicts **`2` black-suited male guards** (one wearing dark sunglasses top-left behind the magenta-clad older woman, plus a second taller guard on frame right). |
| `CH-10`–`11` | **Pronoun self-ref additions (`この老人`, `こちら`/`こっち`/`己`, `自分`, `天鷲葵の`), locked 3-school separation (`伊達明弘`), diegetic `セント・アンリース`, & consolidated `OPEN` boundary** | **ADOPTED IN FULL:** Integrated all verified self-references, locked `Nadaminami`/`Kōran` (`伊達明弘` `s2_grid4` p6)/`Raiō`, enforced diegetic `セント・アンリース・ゴルフコース`, and tightened `OPEN` text & causal guardrails (`BWM` win `[Strongly Supported Inference / Cut-Elided]`, `[ju(ː)ha hamirairuni]` spelling `OPEN`). |
| `PRESERVE-01`–`07` | **`16`-role ED cast & staff, `Arios` `+0`, `バンダイナムコ・レディース・オープン`, Amane verbatim phone text, `48`-in `Shining Wings`, rival/ordinary-life readings, `4/4` forecasts, & tail quarantine** | **ALL `7` PRESERVED** cleanly across the canonical deep reading and all series ledgers. |

## 3. Verbatim Forecast Adjudication Summary (`BW_E23_ENTERING_FREEZE.md` §3)

| Forecast ID | Adjudication | Verbatim Evidence Summary |
| --- | --- | --- |
| `BW-E23-FC-01` | **`CONFIRMED`** | Prongs `(a)` (`上腕骨内側上顆炎` + multi-joint trauma, `2+2=4`-mo layoff, PT/rehab), `(b)` (sponsor cite, July `BWM` route, arrival at `BWM`/`セント・アンリース`), and `(c)` (Leo sunset `カズヒコ・ホダカ` reveal, Aisha cold open + `BWM` vow) all met *(Vipère `0`; Klein silent only; `1W` replacement cut-elided)*. |
| `BW-E23-FC-02` | **`CONFIRMED`** | Prongs `(a)` (`3-for-3` pro wins: `NAMCO CLASSIC` `-23` → `Bandai Namco Ladies Open` → `Build Strike Cup` → `#1` money rank → `全英`), minimal silent `(b)` (Nadaminami & Kōran TV cutaways; Reika `0`), and `(c)` (Aoi shower collapse & hereditary `変異型の結節性硬化症`, Amuro `7`-mo/`1`-yr timeline & wheelchair care, Seira/Gōzō/Kutsugi, Kinue `0/4` sling) met. |
| `BW-E23-FC-03` | **`CONFIRMED`** | Prongs `(a)` (`~10–12`-mo skips converging Eve & Aoi at `セント・アンリース・ゴルフコース` + `月の女帝`) and `(b)` (`BW-CL-0046` full-name `カズヒコ・ホダカ` spoken aloud before Eve/Ichina/Alan/Aisha with dual-surname firewall intact; new Amane→Ichina `最後のゴルフ` firewall; Michael/Eve firewalls intact) met; `(c)` dormant S1/S2 threads = `0`. |
| `BW-E23-FC-04` | **`CONFIRMED`** *(strictly `(a)` & `(c)` ONLY)* | Prongs `(a)` (`Burst` medical recurrence constraint & spring range rehab) and `(c)` (**`48インチのシャイニング・ウィングス`** returns at `20:38`, ending `BW-E15`–`E22` `0`-streak; Kinue stays `0/4` sling-free) met; **Prong `(b)` is NEGATIVE / UNCHANGED (`+0` new `Arios` items, Japan `0` streak unbroken, `CH-02`)**. |

## 4. Exiting Canonical State & Handoff Boundary (Entering `BW-E24` / `S02E11`)

- **Committed High-Water Mark (upon commit):** `BW-E23` (`S02E10`, `『夢を叶えるために』`).
- **Competitive & Access State:** `BW-CT-032` (`ナムコ・クラシック` `-23` record) & `BW-CT-033` (`バンダイナムコ・レディース・オープン` + `ビルドストライク・カップ` → `3試合連続優勝`, `#1` Japan money rank → `全英` locked) **CLOSED**; `BW-CT-034a` (`ブリティッシュ・レディース・マスターズ` / `British Women's Masters`, Eve victory `[Strongly Supported Inference / 100% Cut-Elided]`) **CLOSED/ELIDED**; **`BW-CT-034b` (`全英オープン` at `セント・アンリース・ゴルフコース`, `全英オープン 開催日当日`) OPEN** with `0` strokes played and 3-time consecutive US money-list queen **`「月の女帝」`** (`[ju(ː)ha hamirairuni]`, exact katakana/Latin spelling **`OPEN`**) arriving on-site. `BW-AC-040` (Eve `4`-mo `上腕骨内側上顆炎` rebuild; `Burst` rapid-fire still constrained; broken `1W` replacement `OPEN`) & `BW-AC-041` (Aoi restricted `3`-start medical campaign, Amuro `体調管理`, Athena backup, Kutsugi press cancellation, `48`-in `Shining Wings` return `BW-TQ-043`) **ACTIVE**.
- **Epistemic Firewalls & Trackers Exiting `BW-E23`:**
  - `BW-CL-0039`: **HEREDITARY `変異型の結節性硬化症` CONFIRMED** for Aoi within `Aoi / Amuro / Amane / Seira` (post-`精密検査` readout cut-elided); **Eve remains `100%` blind** to both Aoi's paternity and mortal illness; **NEW Amane → Ichina confidential firewall** (`最後のゴルフ`, withholding disease name, excluding Eve).
  - `BW-CL-0046`: Leo spoke **`カズヒコ・ホダカ`** aloud before **Eve, Ichina, Alan & Aisha** (`0` verbal uptake); dual-surname firewall (`ホダカ` vs. `天鷲一彦`) preserves Eve's ignorance of any `天鷲`/Aoi link; **Michael Barton** (`BW-CL-0046` & `BW-CL-0019`) stays **`100%` UNBREACHED**.
  - **Diegetic `Arios` (`BW-CL-0006`):** **UNCHANGED (`+0` new)** — **Tier 1 = `34`** (`35` if separate `B18` bag), **Tier 2 = `43`** (`44`), **Tier 3 = `49`** (`50`/`51`); **Present-day physical Japan diegetic = `0` (`BW-E09`–`BW-E23`)**.
  - **`48`-Inch Driver:** **RETURNED** (`48インチのシャイニング・ウィングス`, `᾿Αθηνᾶ` sole); **Kinue sling:** **`0/4` sling-free** (`BW-E19`–`E23`); **Aoi age:** **`15歳`** at `ナムコ・クラシック` (`~16` unstated/deduced at `全英`); **Hélène Robert** back on European tour (`CH-01`); dormant `0`-movement threads (`Reika`, `Vipère`, `Rose`, `Catherine/Rimelda`, `Klein→Leo`, `Aisha Arios bag`, `shipwreck-fire`, `Alan match history`) carried to `BW-E24`–`E25`.
  - **Explicit `BW-E23` Unreviewed-Text `OPEN` Items Carried Forward:** `[ju(ː)ha hamirairuni]` official spelling/segmentation, `04:36.5`–`04:38.5` sub-mask Namco record clause, and non-on-screen script orthography (`ホダカ`/`穂高`, etc.).
  - **Next Cumulative Ledger IDs:** `BW-CT-035` / `BW-TQ-044` / `BW-AC-042` / `BW-PS-144` / `BW-RL-144` / `BW-E24-EV-001` / `BW-CL-0076`.
- **Next Permitted & Candidate Operation:** **`BW-E24` (`S02E11`)** (Jimaku Japanese SRT resumes with aligned working derivatives; continue directly under `continuous_sequential` execution through `BW-E25`).
