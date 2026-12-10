---
title: "Makeine — Anime performance, audiovisual form, and musical dramaturgy"
artifact_id: MAKEINE_ANIME_PERFORMANCE_LEDGER
artifact_type: anime_performance_ledger
series: makeine
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: false
authority_generation: MAKEINE-ANIME-S01-RUN-01
run_id: MK-ANIME-S01-RUN-01
source_stream: ANIME
source_boundary: "ANIME S01E01 ACCEPTED (1/12 episodes accepted under MK-ANIME-S01-RUN-01; authorized finite boundary: Season 1 S01E01-S01E12); novel baseline preserved separately; Official Anime Guide withheld until whole-run anime-native freeze; manga excluded"
canonical_home: series/makeine/ledgers/MAKEINE_ANIME_PERFORMANCE_LEDGER.md
created: 2026-12-09
last_updated: 2026-12-09
recommended_reasoning_class: SUBSTANTIVE_ANALYSIS
---

# Makeine — Anime performance, audiovisual form, and musical dramaturgy

## Responsibility and present state

This cumulative ledger is the canonical anime-native home specified by [MAKEINE_SYNTHESIS_ARCHITECTURE.md](../framework/MAKEINE_SYNTHESIS_ARCHITECTURE.md#4-responsibility-matrix-and-cumulative-homes) and [MAKEINE_ANALYTICAL_METHOD.md](../framework/MAKEINE_ANALYTICAL_METHOD.md#6-prepare-and-inspect-the-later-anime) for **performed Japanese voice, bodily/facial microacting, cinematography, blocking, editing rhythm, comedic timing, sound design, silence, and musical dramaturgy (including OP/ED form)** across the authorized anime corpus.

**Current state (2026-12-09):** Active anime-native cumulative ledger for `MK-ANIME-S01-RUN-01` (`S01E01`–`S01E12`, `continuous_sequential`). **Accepted episodes: `1 / 12` (`S01E01`). Accepted anime performance records: `10` (`MK-AP-0001`–`MK-AP-0010`); `do_not_use_as_literary_evidence: false`.** Automated `AM` candidate holds are visually verified on `CAV` prior to acceptance (pilot lesson `REV-S01E01-01`).

## Evidence-channel and clock discipline

Every record in this ledger preserves strict separation across verified evidence channels and analytical claims:

| Channel / Class | Scope and evidentiary boundary |
| :--- | :--- |
| `CAV` | Direct continuous audiovisual observation of synchronized single-audio Japanese video (`960x540` `H.264/AAC` GPU-derived continuous working copy, verified `1.0 fps` effective visual sampling rate + continuous `48 kHz` Japanese stereo audio). Claims shorter than `1.0 s` require `FRM` or `AM` corroboration. |
| `AO` | Direct auditory observation of Japanese voice delivery (prosody, pitch contour, tempo, breath, laughter, vocal strain/tremor, silence) and musical texture/ambience from synchronized continuous AV or PCM-verified `48 kHz` `16-bit` Japanese FLAC. Never identifies voice actors by ear; never substitutes listening transcription for `TXT`. |
| `FRM` | Direct still-image inspection of clean unoverlaid `1920x1080` bundle frames (`03_ai_analysis`) or contact sheets (overview only; fine details verified on full-resolution frames). |
| `TXT` | Primary-language Japanese AT-X broadcast closed-caption subtitles (`MK-WIT-AN-S01E<NN>-ATX-JA-SUB`, byte-identical to supplied originals) and directly read onscreen Japanese text/props (`FRM`/`CAV`). Embedded English Blu-ray subtitles are secondary cross-language reference only. |
| `AM` | Deterministic automated measurements (exact shot durations, cut counts/density, RMS energy, acoustic silence intervals, duration checksums) from the source witness or verified bundle indexes. |
| `HL` | Human listening or viewing observation (none claimed unless explicitly performed and recorded). |
| `INF` / `INT` | Source-supported analytical inference (`INF`) or contestable interpretation (`INT`), always explicitly distinguished from `OBSERVATION` (`CAV`/`AO`/`FRM`/`TXT`/`AM`) and paired with competing explanations (including production-convention alternatives such as held cels or limited animation). |

**Clock contract:** All timestamps cite the verified episode-bundle timeline (`HH:MM:SS.ss`), calibrated against the primary BD MKV source (`MK-WIT-AN-S01E<NN>-BD-JA`, `0.000 s` offset between video and Japanese audio across all 12 episodes; three-window Japanese subtitle onset alignment peaks `-0.1 s` to `+0.2 s`, `0.0 s` shift applied). Ordinary navigation tolerance (`±0.5 s`) never authorizes sub-second synchronization claims without `FRM`/`AM` corroboration.

**Epistemic separation:** This ledger captures **anime-native evidence only** (`source_stream: ANIME`). It must never import novel-only private interiority, novel character monograph conclusions, Official Anime Guide commentary, or adaptation-comparison judgments during `MK-ANIME-S01-RUN-01`.

## Performance-record schema

| Field | Required meaning |
| :--- | :--- |
| `ap_id` | Stable `MK-AP-0001` sequence; never renumbered |
| `unit` | Admitted anime episode (`S01E01`–`S01E12`) and dramatic movement / sequence |
| `interval_and_anchor` | Calibrated episode timestamp range, nearest Japanese cue (`C###`), and clean bundle frame filename (`FRM`) where applicable |
| `channels_and_sampling` | Actual channels inspected (`CAV [1.0 fps]`, `AO`, `FRM`, `TXT`, `AM`) plus re-view status (`RE-VIEWED` for load-bearing beats) |
| `domain` | `VOCAL_DELIVERY`, `FACIAL_BODILY_MICROACTING`, `CAMERA_BLOCKING`, `EDITING_TIMING`, `MUSIC_DRAMATURGY` (`M0`/`M1`/`M2`/`M3`), `SOUND_SILENCE`, or `OP_ED_PARATEXT` |
| `observation_and_contrast` | Descriptive audiovisual observation anchored to within-character / within-episode contrast baselines (separating observable form from inner-state inference) |
| `analytical_significance_and_alternatives` | Bounded `INF`/`INT` significance, competing explanations (including comedic/situational and production-convention alternatives), and linked `MK-EV` / `MK-CL` IDs |

## Episode Coverage & Escalation Summary (`MK-ANIME-S01-RUN-01`)

| Episode | Escalation State | Continuous AV Object (`SHA-256[:12]`) | Clock Offset / Calibration | Effective Visual Sampling | Independent AV Specialist Context | Critical Reviewer Context | Records Added | Acceptance Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `S01E01` | `VIDEO_FULL_EPISODE_ESCALATION` (completed) | `ep01_jpn_960p.mp4` (`9d70bc418a8b`) | `0.000 s` (3-window verified) | `1.0 fps` `CAV` + `48 kHz` `AO` + `21` spec / `24` prin / `43` rev `1920x1080` `FRM` + `AM` | `5513b200` (`e338e77e2c67`, `0` violations) | `29b7b18d` (`221540a36b34`, `0` violations) | `10` (`MK-AP-0001`–`0010`) | `ACCEPTED` |
| `S01E02`–`S01E12` | `VIDEO_FULL_EPISODE_ESCALATION` (planned) | Prepared & hashed | `0.000 s` (verified at prep) | `1.0 fps` `CAV` + full-res `FRM` + `CAV`-verified `AM` | Pending | Pending | `0` | `PENDING_EXECUTION` |

## Anime Performance & Audiovisual Form Records (`MK-AP-0001`+)

### `S01E01` Accepted Additions (`MK-AP-0001`–`MK-AP-0010`)

| AP ID | Unit & Movement | Interval & Verified Anchor | Channels & Sampling | Domain | Descriptive Observation & Within-Episode Contrast | Bounded Significance, Competing Alternatives & Links |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `MK-AP-0001` | `S01E01` / `M0` & `M10` | `00:00:00.00–00:01:02.78`, `00:22:18.00–00:22:21.30`; `C001`–`C013`, `C368`–`C380`; `FRM 000005`, `000037`, `000057`, `000397`, `001261` | `CAV [1.0 fps]`, `AO`, `FRM`, `TXT`, `AM` (`RE-VIEWED`) | `OP_ED_PARATEXT` | No standard OP; `2.35:1` letterboxed cold open stages a wordless Toyohashi heartbreak arc (couples -> breakup outside `ピレーネ` `000037` -> downcast girls -> Kazuhiko walking alone `00:49`) while planting a red cloth knotted to the rooftop fence (`000005`); series logo delays to `06:04` (`000397`) and handwritten Ep1 title card (`第一話 プロ幼馴染 八奈見杏菜の負けっぷり`, `001261`) closes the narrative at `22:18`. | `INF`: Frames the entire episode as an extended tonal prologue culminating in the delayed title reveal; visually foreshadows both the rooftop cloth (`001124`) and plural "losing heroine" ensemble (`21:32–21:51`). (`MK-EV-000294`, `MK-EV-000309` / `MK-CL-000168`) |
| `MK-AP-0002` | `S01E01` / `M1` & `M10` | `00:00:09.51–00:22:21.30`; `C001`–`C023`, `C045`–`C050`, `C361`, `C366` | `CAV [1.0 fps]`, `AO`, `TXT` (`RE-VIEWED`) | `VOCAL_DELIVERY` | Kazuhiko operates across three calibrated vocal bands: dry, even low-mid literary VO (`＜...＞`), pitch-mobile inner commentary (`《...》`, spiking into breathless mock-thriller alarm `C047`–`C050`), and softly guarded spoken speech that drops defensive formality on the rooftop (`C361`, `C366`). | `INF`: Acoustic gap between detached `＜...＞` poise and agile `《...》` panic exposes the defensive constructedness of his self-professed non-expectation (`C008`); `H1` standard anime narrator-vs-tsukkomi convention. (`MK-EV-000294`, `MK-EV-000308` / `MK-CL-000169`) |
| `MK-AP-0003` | `S01E01` / `M1`, `M3`, `M10` | `00:01:28–00:06:03`, `00:07:42`, `00:20:34–00:21:21`; `C038`, `C041`, `C043`, `C069`, `C071`, `C133`, `C355`–`C367`; `FRM 000144`, `000162` | `CAV [1.0 fps]`, `AO`, `FRM`, `TXT` (`RE-VIEWED`) | `VOCAL_DELIVERY` | Anna shifts rapidly from urgent pleading (`C024`–`C036`) to a breath-thin whisper (`C038`), forced gentle smile-tone (`C041`, `000162`), cracked sob (`C043`), bleak flat deadpan (`C069`) snapping instantly into sing-song `は～い！` (`C071`), and robotic katakana monotone (`C133`), before shedding all theatrical projection into slow, quiet, breath-spaced candor on the rooftop (`C355`–`C365`). | `INF`: Vocal trajectory maps front-stage performance vs. unguarded somatic realization (`C356`–`C357`). `H1` energetic comedic genre whiplash vs. `H2` defensive emotional compartmentalization. (`MK-EV-000295`, `MK-EV-000307` / `MK-CL-000170`) |
| `MK-AP-0004` | `S01E01` / `M1` | `00:02:49–00:03:24`; `C045`–`C055`; `FRM 000189`, `000215`; `AM` silences `03:06.25–03:20.24` | `CAV [1.0 fps]`, `AO`, `FRM`, `TXT`, `AM` (`RE-VIEWED`) | `SOUND_SILENCE` | Following a comic minor-key thriller build (`02:48`–`03:02`), music cuts dead (`M0`) for a tooth-crimped straw close-up (`000189`), whistling straw hiss (`03:03`–`03:06`), and a **4-silence `AM` cluster** (`2.14 s`, `1.35 s`, `1.27 s`, `2.65 s`) punctuated only by shrunken-pupil eye lock (`000215`) and two distant table chimes before the explosive spit-take (`C053`). | `INF`: Precision acoustic emptying maximizes mortification comedy and motivates Anna's abrupt migration into Kazuhiko's booth (`03:30`). (`MK-EV-000296` / `MK-CL-000170`) |
| `MK-AP-0005` | `S01E01` / `M3` | `00:07:13–00:07:45`; `C123`–`C133`; `FRM 000488` | `CAV [1.0 fps]`, `AO`, `FRM`, `TXT` (`RE-VIEWED`) | `FACIAL_BODILY_MICROACTING` | `FRM 000488` (`07:25.81`) layers three simultaneous planes: Karen's serene closed-eye hug (scored briefly with ethereal harp `07:15`), Anna's blank-eyed jagged grimace with trembling knees (`07:24`), and Sousuke's relaxed oblivious smile in lower-right background. | `INF`: Visually proves neither Karen nor Sousuke perceives Anna's distress, positioning Kazuhiko as the sole witness who fabricates an escape (`C131`–`C132`). `H1` slapstick exaggeration vs. `H2` asymmetric social trap. (`MK-EV-000299` / `MK-CL-000171`) |
| `MK-AP-0006` | `S01E01` / `M5` | `00:11:33–00:12:45`; `C204`–`C224`; `FRM 000740`, `000763`, `000783` | `CAV [1.0 fps]`, `AO`, `FRM`, `TXT` (`RE-VIEWED`) | `FACIAL_BODILY_MICROACTING` | Komari's hallway approach pairs audible deep breaths (`C204`), multi-frame radial motion-blur bowing (`000740`), realistic coughing (`C207`), tear-rimmed flush (`000763`) with cracking plain-form plea (`C215`), and smartphone screen proxy communication (`C219`–`C220`), followed by a `~3 s` Literature Club establishing shot (`000783`, `12:33–12:35`) contrasting her curled knees-to-chest sofa corner with Koto's open stance. | `INF`: Bodily withdrawal paired with solo recruitment duty establishes high social anxiety coexisting with persistence. (`MK-EV-000302` / `MK-CL-000173`) |
| `MK-AP-0007` | `S01E01` / `M8` | `00:17:33.84–00:17:51.11`; `C320`–`C325`; `FRM 001034` | `CAV [1.0 fps]`, `FRM`, `TXT`, `AM` (`RE-VIEWED`) | `CAMERA_BLOCKING` | **`#1` `CAV`-verified uncut static hold in `S01E01` (`17.27 s`)** (`REV-S01E01-01` audited automated `AM` holds and confirmed `001034` is genuinely uncut, followed by `#2` bedroom hold `13.22 s` at `13:45.62–13:58.84`). Crisp foreground frames an uninvolved classmate reading a textbook while Anna stands arms-crossed lecturing Kazuhiko and Lemon by the door. | `INF`: Multi-plane stillness embeds Anna's binary `"幼なじみか 泥棒猫か"` manifesto inside indifferent everyday classroom life (`H1` animation economy/theatrical blocking + `H2` visual deflation of romantic projection). (`MK-EV-000305` / `MK-CL-000172`) |
| `MK-AP-0008` | `S01E01` / `M10` | `00:19:11–00:21:24`; `C348`–`C367`; `FRM 001124`, `001157`, `001162`, `001166`, `001189`, `001192`; `AM` silence `20:23.12–20:26.78` (`3.67 s`) | `CAV [1.0 fps]`, `AO`, `FRM`, `TXT`, `AM` (`RE-VIEWED`) | `SOUND_SILENCE` | Kazuhiko carries Anna's maroon cloth (`001124`, `001166`, rhyming with `000005`) to the rooftop; wind and track shouts drain into the episode's **longest calibrated silence (`3.67 s`, `20:23.12–20:26.78`)** at the macro shot of airborne tear droplets (`001157`) and Anna's astonished, unperformed gaze touching her cheek (`001162`). During `C356`–`C366`, consecutive verified holds (`11.97 s`, `10.89 s`) keep them separated along the rail facing opposite ways before relaxed mutual smiles (`001189`, `001192`). | `INF`: Non-touching blocking and total acoustic emptying strip sentimentality, validating Anna's somatic breakthrough without forcing conventional romantic proximity (`H1` camaraderie vs. `H2` emerging personal pull). (`MK-EV-000307`, `MK-EV-000308` / `MK-CL-000170`, `MK-CL-000174`) |
| `MK-AP-0009` | `S01E01` / `M1`–`M10` | Full episode `M0`–`M2` map; key peaks `00:03–01:00`, `05:40–06:03`, `10:39–11:05`, `21:24–22:21`; `FRM 000392`, `001215`, `001246`, `001259` | `CAV [1.0 fps]`, `AO`, `FRM`, `TXT` (`RE-VIEWED`) | `MUSIC_DRAMATURGY` | Solo piano + warm strings establish the lyrical motif (`00:03–01:00`) and reprise full orchestra over Kazuhiko's closing monologue (`21:24–22:21`), ensemble cutaways (`21:32–21:51`, `001215`, `001222`), and rainbow-flared Yamasa chikuwa bathos (`001246`, `001259`). Meanwhile `M0` ambience leaves raw pain unscored (`01:56–02:11`, `02:34–02:48`, `16:08–17:17`, `19:54–20:26`) while parodic `M2` flourishes (melodramatic strings `01:07`, celesta romance cue `10:39`, heroic swell over fries `05:40` `000392`) satirize rom-com tropes. | `INF`: Disciplined counter-scoring separates parodic excess from genuine heartbreak, allowing humor and sincerity to coexist without mutual cancellation. (`MK-EV-000297`, `MK-EV-000308`, `MK-EV-000309` / `MK-CL-000168`, `MK-CL-000174`) |
| `MK-AP-0010` | `S01E01` / `M11` | `00:22:22–00:23:59`; `FRM 001285`, `001379`–`001381`, `001392`, `001411` | `CAV [1.0 fps]`, `AO`, `FRM`, `AM` (`RE-VIEWED`) | `OP_ED_PARATEXT` | Upbeat rock-pop ED `LOVE 2000` (credited onscreen to Anna Yanami; peak `AM` cut rate `44` & `27` cuts/min) opens in a live-action bookstore displaying real-world *Makeine* volumes (`22:22–22:32`) and blends Super-8 Toyohashi footage (trams, `文学部` plaque `23:36`, corridors, sunset fields) with animated shots of Kazuhiko & Anna, ending on dual scratched-film hearts (`001411`). `AO`-only lyrics: Chorus 1 (`22:45–22:55`) `偽物なんか興味はないの / 本当だけを見つめたい`; Chorus 2 (`23:41–23:51`) `偽物なんか興味はないわ / 本物だけ見つけたい`. | `INF`: Grounds the anime's world directly inside real Toyohashi locations while framing Anna's comedic defeat as kinetic, earnest longing rather than pure satire. (`MK-EV-000309` / `MK-CL-000168`) |

## Recurring Vocal Baselines, Musical Motifs & OP/ED Tracking (`ANIME` — Longitudinal)

- **Main Lyrical Piano-and-Strings Leitmotif:** Debuts `S01E01` `00:03–01:00` (`M0`), reprises full orchestra `21:24–22:21` (`M10`).
- **Tsuwabuki Brass/Jazz Daily-Routine Groove:** Debuts `S01E01` `06:04–06:48` (`M2`, logo card & faucet routine).
- **OP / ED Inventory (`S01E01`):** No standard OP in `S01E01` (staff credits folded into `2.35:1` cold open `00:00–01:00`); ED #1 = **`LOVE 2000`** (`22:22–23:59`, credited to Anna Yanami, mixed-media Super-8 Toyohashi footage + animation).
- **Vocal Baselines Established (`S01E01`):** Kazuhiko (3-band VO / inner / spoken), Anna (wide-range comic whiplash vs. stripped-down rooftop candor), Komari (anxious stutter/cough + cracking plain outburst), Kaju (immaculate formal *ojōsama* keigo), Lemon (buoyant sporty cadence flattening under academic doubt), Koto (smooth teasing senpai), Amanatsu (booming tomboyish faculty), Mitsuki (calm courteous plain), Chihaya (neat polite `ます`), Sousuke (earnest husky), Karen (bright warm).
