---
title: "Maebashi Witches — E01 Independent AV Unit Transaction Record (V2)"
series: MAEBASHI
episode: 1
episode_code: E01
unit_id: MAEBASHI-E01
artifact_id: MAEBASHI_V2_E01_UNIT_TRANSACTION
artifact_type: independent_unit_transaction
generation: V2
run_id: MAEBASHI-V2-IND-AV-01
analysis_mode: independent_continuous_av_sequential_pilot
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
source_boundary: "TV Episode 01 (MAEBASHI-E01-RAW-WEBRIP, 00:00:00.000–00:23:34.950; next-episode preview quarantined); independent blind V2 run with zero V1 exposure"
---

# Maebashi Witches — E01 Independent AV Unit Transaction Record (`MAEBASHI-V2-IND-AV-01`)

**Unit / Run:** `MAEBASHI-E01` / `MAEBASHI-V2-IND-AV-01` (Substantive 5-Worker Continuous-AV Sequential Pilot)
**Closeout Decision:** **`ACCEPTED_WITHIN_INDEPENDENT_RUN`** (`draft_noncurrent`, `do_not_use_as_current_authority: true`)
**Next Authorized Candidate:** `MAEBASHI-E02` (subject to the 5 mandatory procedural upgrades adopted in §6)
**Current-Corpus Authority Status:** **UNCHANGED** (no promotion to live current corpus; zero V1 files inspected or modified)

---

## 1. Source, Clock, Sampling & Quarantine Lock

### 1.1 Cryptographic Source & Derivative Manifest (Logical Identifiers Only)

| Logical Object | Role / Boundary | Specs / Scope | Verified SHA-256 |
|---|---|---|---|
| `MAEBASHI_V2_BLIND_WORKER_PACKET.md` (v2.0) | Neutral procedural brief | Delivered prior to probe | `d6dc11084291f25c0a9a3cd6184d8c6111f6271f5300ee14ab64a028cd88b380` |
| `MAEBASHI-E01-RAW-WEBRIP` | Primary episode source | 1080p HEVC-10bit + JP AAC 44.1 kHz 2ch; 794,737,141 B; `1421.010 s` total; authorized main `00:00:00.000`–`00:23:34.950` | `25ab170c51bd5d919bdd7ba225ebac638fa295ebd965e22e64ca0719580f0c1c` |
| `probe_00m00s_00m30s.mp4` | Entering-interval capability probe | `00:00:00.000`–`00:00:30.030`, 1280x720 H.264/AAC clean AV | `a87e3f1689976954918372f0d5ced138fbb4efbbc57e34a5c7281cd6b354dac7` |
| `seg01_00m00s_04m10s.mp4` | Clean continuous-AV seg 1 (`+0.0 s`) | `00:00:00.000`–`00:04:10.004` | `bc3675a9b83b3cc7260a8eda64a3795cf8c9fa18868ad36fb41f6a2287ab5848` |
| `seg02_04m00s_08m10s.mp4` | Clean continuous-AV seg 2 (`+240.0 s`) | `00:04:00.000`–`00:08:10.041` | `659e510e675f508de58809517320be398f538066e68e54bc68b42e088d796143` |
| `seg03_08m00s_12m10s.mp4` | Clean continuous-AV seg 3 (`+480.0 s`) | `00:08:00.000`–`00:12:10.041` | `188ae199d92c6221fce94b4d003d6a801aec65c5baa6a8df88a3ef9b3b0edf42` |
| `seg04_12m00s_16m10s.mp4` | Clean continuous-AV seg 4 (`+720.0 s`) | `00:12:00.000`–`00:16:10.000` | `05ef444e5828bdbb23cd98b741aecf94e3c54731f07eaf0feb9f14452150d43b` |
| `seg05_16m00s_20m10s.mp4` | Clean continuous-AV seg 5 (`+960.0 s`) | `00:16:00.000`–`00:20:10.041` | `31054792e789965af9a180469416ada6fbb19b36aea8c88ca03c4f2dda06946c` |
| `seg06_20m00s_23m35s.mp4` | Clean continuous-AV seg 6 (`+1200.0 s`) | `00:20:00.000`–`00:23:34.964` | `f2ad5c29a4b627f4e6e96b444978caf540f8ab334c9ba870eafe24220c9e0c42` |
| `MAEBASHI-E01-JP-ASS` | Upstream fansub JP subtitle source | 520 raw dialogue/lyric lines (preview lines excluded in TSV) | `52a08aa4e3f1ed9fa203f5f0aee043b5b21e7f41fc0198ebb900a4f75aa7daeb` |
| `E01_ja_cues.tsv` | Clean JP-only text witness | 518 main cues (`cue_seq 1`–`518`, preview excluded) | `7072e1d8c5ee1799fca5b880abd7b38ee9083f46216d42e570b50e27c83a7cd7` |
| `E01_frames_index.tsv` | 1080p diagnostic frame index | 923 rows (`409` `shot_change` markers; all `< 1414.8 s`) | `885371ae3571b8b9722ca5f83b5dbc056d44eb01cda121def001074c6581e6c0` |
| `E01_audio_no_preview.wav` | Clean lossless audio track | 44.1 kHz stereo 16-bit PCM; 249,597,374 B; `1414.951 s` | `1b81e2d418e0f8e098a8413a1e24bf99dc5ed2b261421eae4f459fbfe7d7e7e5` |
| E01 Next-Episode Preview | **`OUT_OF_SCOPE` / `QUARANTINED_PARATEXT`** | `00:23:34.950`–`00:23:41.010` — **UNINSPECTED BY ALL 5 WORKERS** | `da3333b8e99200b96ebd30e7f7ca3d13043232dc78bab83a3e3d0dcca710fe3e` |

### 1.2 Clock Calibration, Sampling & Quarantine Status
- **Clock Formula & Drift:** `source_time_sec = source_start_sec + clip_time_sec` verified at **`0.000 s` offset** across all 5 workers (beginning `00:03.80`/`00:50.900`/`01:35.178`, early-mid `06:09.180`, midpoint `11:59.56`–`12:00.54` digital zero & `12:04.39`, mid-late `13:17.93`–`13:19.12` digital zero, late `19:25.80` & `22:08.22`, and end `23:34.50`–`23:34.951` digital zero).
- **Effective Delivery Sampling:** All five workers observed **`1.0 fps` video + continuous Japanese audio** on `.mp4` segments (`±0.5 s` navigation precision). Load-bearing visual motion paths were verified via `1.25`–`10.0 fps` clean subsecond extractions (`diag01`–`diag07`, `POST-CHK-01`–`09`, Stage 3 `post-review` 5 fps burst) and 1080p diagnostic stills (`< 1414.8 s`); load-bearing audio timings, RMS envelopes, digital-zero seams, and BPMs derive deterministically from `E01_audio_no_preview.wav`.
- **Quarantine & Isolation Lock:** Zero frames, cues, or media at `>= 1414.8 s` were opened. Zero V1 corpus, repository, external, or `E02+` files were accessed.

---

## 2. Five-Worker Execution Profiles, Isolation Audit & Channel Matrix

### 2.1 Execution, Probe & Pre-Freeze Cryptographic Receipt
- **Pre-Freeze Timestamp:** `freeze_utc: 2026-12-05T05:45:50Z`
- **Transcript Isolation Audit (Coordinator-Verified):** `all_isolated: true`; **`violations: 0`** across all 5 subagent transcripts (`blind_order_achieved: true` for all 5 participants).
- **Runtime Telemetry (Coordinator-Verified from Subagent Transcripts):** Requested model `Model: inherit`; observed runtime model ID **`gemini-4-neon-xhigh`** across all 5 workers; separate internal effort knob beyond model ID suffix **`UNKNOWN`** (system header `EFFORT LEVEL: 1.00`).

| Participant ID | Role | Probe Receipt SHA-256 | Stage 1 Frozen Artifact | Lines / Bytes | Stage 1 Frozen SHA-256 |
|---|---|---|---|---|---|
| `mw-principal-e01` | Principal AV Analyst & Integrator | `887c26416bab3b14cc89111bfd1c4be54f8a021edb625c05a67c61e1e8c34257` | `obs_principal.md` | `314` / `80,125` B | `234d420c5d9af4f063b7ed6a888d6a3b3da1054d5d3e6207813219944b4936e4` |
| `mw-jp-voice-char-e01` | JP Language, Voice & Character | `c2fe1911634f8539b29ca1429fa06a7500a2e5f8c0b7d31d76aceee7a435d48c` | `obs_jp_voice_char.md` | `258` / `67,621` B | `1005cb1f9fc284317c8296b6873c8554da659927aedffd8773eea5887f5c5f44` |
| `mw-music-sound-e01` | Music & Sound | `037dea97c1bfe273311c437d1355c9d99c76e8c3ae3703f15c86b2a6bf4799e7` | `obs_music_sound.md` | `297` / `66,644` B | `51b4c2c6e3388f5fe3e3725a7ee9e8bae361966519badce850df2ae3ac16824e` |
| `mw-visual-acting-e01` | Visual Direction & Embodied Acting | `b748334b19d0098e53f74d53ef1d19995bbb076420b3014feb2d4fefa28f021d` | `obs_visual_acting.md` | `349` / `65,700` B | `0811f4789f21bf23a871524f4ae7c3860cd7fc53a1ee073edda4e4531f431048` |
| `mw-critic-e01` | Independent Critical Reviewer | `6ba7f356e1d8dd1ec60d0e66e1aad603fb046af98a039bf484dd237427c1317c` | `obs_critic_pre_exposure.md` | `142` / `33,855` B | `329f431dcab456752a8724249ea03b7faec4b3f4a89a8cf6c72dc1b30a65af61` |

- **Post-Freeze Stage 2 Deliverables Audited & Reconciled:**
  - Stage 2 Candidate Draft `candidate_reading_e01.md`: `488` lines, `146,231` B, SHA-256 `1a48ee139e0ea2bb29b97bdf5dc67b80e2352d145ead0b3249446883098af4a7` (audited -> `RETURN_FOR_REVISION`).
  - Stage 2 Post-Exposure Review `critic_review_post_exposure.md`: `236` lines, SHA-256 `c8fc2978b9dab6c5a928fb43a17f795de788f01b759089167664046479dd820d`.

### 2.2 Requirement vs. Inspection Channel Coverage Matrix

| Worker | `continuous_av` (`seg01`–`06`) | `audio_content` | `japanese_text_witness` (`518` cues) | `still_frame_inspection` (`<1414.8 s`) | `deterministic_measurement` (WAV / Index) | Quarantined Preview |
|---|---|---|---|---|---|---|
| `mw-principal-e01` | `REQUIRED` -> `COMPLETE` | `REQUIRED` -> `COMPLETE` | `REQUIRED` -> `COMPLETE` (post-AV) | `OPTIONAL` -> `COMPLETE` (15 Stage 1 + 7 Stage 2 + 6 Stage 3) | `OPTIONAL` -> `COMPLETE` (Stage 2/3 WAVs) | `OUT_OF_SCOPE` (`UNINSPECTED`) |
| `mw-jp-voice-char-e01` | `REQUIRED` -> `COMPLETE` | `REQUIRED` -> `COMPLETE` | `REQUIRED` -> `COMPLETE` | `OPTIONAL` -> `PARTIAL` (index metadata) | `OPTIONAL` -> `COMPLETE` (2 WAV pause scans) | `OUT_OF_SCOPE` (`UNINSPECTED`) |
| `mw-music-sound-e01` | `REQUIRED` -> `COMPLETE` | `REQUIRED` -> `COMPLETE` | `REQUIRED` -> `COMPLETE` (post-AV) | `OPTIONAL` -> `NOT_APPLICABLE` | `OPTIONAL` -> `COMPLETE` (full WAV RMS/BPM/zeros) | `OUT_OF_SCOPE` (`UNINSPECTED`) |
| `mw-visual-acting-e01` | `REQUIRED` -> `COMPLETE` | `REQUIRED` -> `COMPLETE` | `OPTIONAL` -> `COMPLETE` (post-AV) | `REQUIRED` -> `COMPLETE` (8 1080p + 7 strips `diag01`–`07`) | `OPTIONAL` -> `COMPLETE` (409 `shot_change` table) | `OUT_OF_SCOPE` (`UNINSPECTED`) |
| `mw-critic-e01` | `REQUIRED` -> `COMPLETE` | `REQUIRED` -> `COMPLETE` | `REQUIRED` -> `COMPLETE` (post-AV) | Stage 1 `NOT_APPLICABLE` -> Stage 2 `COMPLETE` (`POST-CHK-01`–`09`) | Stage 1 `NOT_APPLICABLE` -> Stage 2 `COMPLETE` (`POST-CHK-02/03/08/10`) | `OUT_OF_SCOPE` (`UNINSPECTED`) |

---

## 3. Substantive Digest of All Five Independent Stage 1 Logs & ID Crosswalk

*Preserved here so every worker's durable evidentiary contribution survives working-cache loss.*

1. **`obs_principal.md` (`mw-principal-e01`):** Established E01's 9-movement two-attempt failure-and-repair structure; verified 1080p commuter pass (`赤城ユイナ 15才`, `大胡 ⇄ 中央前橋`, `令和7年4月1日`), Rose Avenue signs (`CAMERA AKAGI`, `アカギ商会`), blank `第一回進路希望調査`, mock exam `問2`/`問3` integral/limit text, flipped `未来 ← 前橋 → 前橋` sign, and 1080p cast credits (`小熊礼美`, `時村拓哉`, disambiguating Teacher vs. Father); caught `IN_JP_EP01` `cues 432`–`433` **`ギラギラ光ってる`** lyric divergence and `02:35`–`02:38` omitted greeting; articulated the four-pillar ethical appraisal (surveillance, rewind/consent narrowing, autonomy-preserving restraint, structural hurdles) and 5 prospective hypotheses. *(Stage 1 errors later fixed: `cue 249` misattributed to Mai; Stage 2 `PR-06` mistakenly overrode accurate Stage 1 Azu manju observation before Stage 3 restoration.)*
2. **`obs_jp_voice_char.md` (`mw-jp-voice-char-e01`):** Built the 7-character linguistic/vocal baseline matrix (`うち`/`うちら`, `アズ`, `自分`, `チョコちゃん`, `私` + sole peer `キョウカさん`, `ケロッペ`); resolved offscreen `cue 8` (Azu), `cue 212` (Azu), and `cues 246, 248, 249` (all Azu); deterministically measured the **`~0.5 s`** `悪くない` beat (`16:55.70`–`16:56.10 s`) and **`~2.5–2.7 s`** lounge tension pause (`1316.35`–`1318.90 s`); captured Choko's subdued `cue 372` pitch drop, Yuina's honest reportative `だそうです`, Mai's *anko* masking-to-delight arc, all 11 directed relationship asymmetries (`A -> B` vs. `B -> A`), and `cue 154` vocative omission. *(Stage 1 errors later fixed: false Azu custard acceptance at `21:56`–`21:57`; overstated onscreen matches for rear-shoulder `cue 80` and overhead `cues 354`–`355`.)*
3. **`obs_music_sound.md` (`mw-music-sound-e01`):** Screened all 25 musical events (`0` `M0`, `19` `M1`, `5` `M2`, `1` bounded `M3`); measured exact WAV RMS/peaks (`00:50.900` tackle `-1.18 dBFS`, transformation `mean -18.75 dBFS` peak `-0.40 dBFS`), BPMs (`「夢よ、咲け！」` `~134.2–136.0 BPM` `r=0.620`; OP-as-ED `~164.1–166.7 BPM` `r=0.674`), the **`4.0 s` ED audio L-cut (`22:06.6`–`22:10.6`)**, all **5 exact `-240.00 dBFS` digital-zero seams**, and 8 loaded near-silence troughs (`-48` to `-74 dBFS`); maintained strict 7-way attribution (`OPEN` on rapid echo/ED splits and keys); documented the **`0.7066` 12-bin chroma cosine negative control**; framed the bounded `M3` causal verdict, the preserved **partial null result** on Azu–Yuina, and the **three-way rival hypothesis** on Azu's solo (`19:40`–`19:42`). *(Stage 1 errors later fixed: missed `ギラギラ` divergence; 1 fps misread of Teacher VA as `峰村拓弥` and `18:22` hand extension as all 5.)*
4. **`obs_visual_acting.md` (`mw-visual-acting-e01`):** Produced 7 subsecond diagnostic strips (`diag01`–`diag07`, `1.25`–`10.0 fps`) and 409-marker macro editing cadence bands (`~4.82 s/cut` canal debate -> `~2.04 s/cut` insert song); proved **10 fps mechanical center-split stage-flat counter parting** (`diag07`), 2.0 s luminescent costume dissolution (`diag01`), duplicate shop/desk camera-man portrait cutaway (`diag02`/`000147`), limp wrist-pull (`diag02`), overhead pentagon vs. fractured periphery geometry, mirrored Eiko spotlights & `関東医科大学 医学部` book-push reversal (`diag03`/`000632`), 2-step ankle crowding & cross-cut blue-to-purple rose shift (`diag04`), Azu's `16:32.5` silent eyelid drop & `18:07.8` slight chin-dip (`diag05`), Azu's `20:54.5` un-furrowed neutral train gaze (`diag06`), Eiko's living-fossil (`coelacanths` + `カブトガニ`) heart-space, strict motif vs. unresolved-detail boundary, and 4 production-economy tests. *(Stage 1 errors later fixed: false Azu custard acceptance at `21:56`–`21:57`; unbounded continuous duration phrasing across Yuina's `~34 s` offscreen brooding.)*
5. **`obs_critic_pre_exposure.md` (`mw-critic-e01`):** Independently cataloged 9 attribution traps (`00:18`–`00:23` breaths, `cue 8` offscreen Azu, `cue 80` rear-shoulder, `06:33` offscreen `レジ`, `10:55`–`11:02` hologram, Teacher vs. Father, `cue 273` offscreen `バカ`, `15:44` overhead `cues 354`–`356`, `「夢よ、咲け！」` lyric authorship), flagged Azu's audible offscreen **`黙れー！`** (`13:30.5`) and TSV `ED_JP_EP01` vs. `オープニングテーマ` style divergence, preserved the in-universe surname knowledge boundary, accurately read all four veterans as exhausted (`21:10`–`21:25`) and Azu refusing Yuina's custard manju, and later validated its own 3 Stage 1 slips transparently in `critic_review_post_exposure.md` §1.3.

### 3.1 Canonical-to-Provisional ID Crosswalk

| Canonical V2 ID Family | Mapped Frozen Worker Provisional IDs |
|---|---|
| `MAEBASHI-V2-LOC-E01_0001`–`0009` | `obs_principal.md` Movements 1–9 (`P-OBS-E01-001`–`033`), `CRIT-PRE-E01-001`–`009` |
| `MAEBASHI-V2-OBS-E01_0001`–`0018` | `VA-FORM-E01-001`–`012`, `VA-ACT-E01-001`–`008`, `VA-SPACE-E01-001`–`005`, `P-OBS-E01-001`–`033`, `POST-CHK-01`–`09` |
| `MAEBASHI-V2-CLM-0001`–`0010` | Integrated causal/formal/competing claims across all 5 logs + Stage 2/3 adjudications |
| `MAEBASHI-V2-STATE-E01_0001`–`0007` | `JVC-STATE-E01-001`–`007`, `obs_principal.md` §4.2, `CRIT-PRE-E01` §3.4 |
| `MAEBASHI-V2-BEH-E01_0001`–`0007` | `JVC-BEH-E01-001`–`006`, `VA-ACT-E01-001`–`007`, `CRIT-PRE-E01` §3.3 |
| `MAEBASHI-V2-VOI-E01_0001`–`0014`, `DIV-E01-001`–`007` | `JVC-VOI-E01-001`–`014`, `JVC-DIV-E01-001`–`004`, `obs_principal.md` `DIV-E01-001`–`003`, `obs_music_sound.md` §5.2, `CRIT-PRE-E01` §3.5 |
| `MAEBASHI-V2-REL-0001`–`0011`, `MAEBASHI-V2-INT-E01_0001`–`0008` | `JVC-REL-E01-001`–`011`, `obs_principal.md` §4.3, `VA-ACT-E01-001`–`006` |
| `MAEBASHI-V2-MUS-E01_0001`–`0041` | `MS-MUS-E01-001`–`025`, `MS-SND-E01-001`–`016`, `obs_principal.md` §4.5 |
| `MAEBASHI-V2-RULE-0001`–`0009`, `MAEBASHI-V2-ENC-E01_0001`, `MAEBASHI-V2-ETH-0001`–`0004` | `obs_principal.md` §4.4, `JVC-STATE-E01-007`, `MS-MUS-E01-022`, `VA-ACT-E01-006`, `CRIT-PRE-E01` §3.2 |
| `MAEBASHI-V2-HYP-0001`–`0006` | `obs_principal.md` §4.7, `obs_jp_voice_char.md` §5.2, `obs_music_sound.md` §5.4, `obs_visual_acting.md` §5.3 |

---

## 4. Complete Critical Review Adjudication Table (`CRIT-FIND-E01-001` – `011`)

All 11 findings issued by `mw-critic-e01` (`critic_review_post_exposure.md`) were adjudicated after independent Stage 3 **`post-review`** source verification where applicable: **11 `ACCEPT_IN_FULL`, 0 `REJECT`, 0 unresolved blockers.**

| Finding ID | Severity & Category | Disposition | Integrator `post-review` Verification Basis | Propagated Edits Across Reading & State |
|---|---|---|---|---|
| `CRIT-FIND-E01-001` | **`BLOCKING`** (`FACTUAL_VISUAL_ERROR` / `FALSE_POST_RELEASE_RECONCILIATION`) | **`ACCEPT_IN_FULL`** | Stage 3 `post-review` 5 fps 12-frame burst (`21:56.0`–`21:58.2`, `seg06`) confirmed `POST-CHK-01` directly: Azu rises empty-handed straight past Yuina's outstretched white box (`21:57.0`–`21:57.2`), pivots with open empty palms (`21:57.4`), and folds empty arms (`21:57.8`–`21:58.2`) while the brown manju stays untouched in Yuina's box. | Rejected Stage 2 `PR-06` and propagated cleanly across all affected sections in Reading (Synopsis, Mov. 9, `BEH-0002`, `STATE-0001`/`0002`, `REL-0001`, `INT-0008`, `VOI-0014`, `OBS-0012`, `OBS-0017`, `PR-06`, `CLM-0008`, `HYP-0002`, §11.1) and State; regex scan verified `0` stale hits. |
| `CRIT-FIND-E01-002` | **`MATERIAL`** (`OMISSION` / `CAUSAL_OVERREACH`) | **`ACCEPT_IN_FULL`** | Verified against frozen `obs_music_sound.md` §5.4 #4 (`cues 403`–`404`, `417`–`418`, `423`). | Restored the 3-way competing explanation for Azu's poised solo (magical assist vs. pragmatic ambition vs. unvoiced buy-in) in Reading §2, §3.1 Mov. 8, §4.1 `BEH-0002`, §7.2 `MUS-0022`, §10.2 `CLM-0010`, and State §1.2/§6. |
| `CRIT-FIND-E01-003` | **`MATERIAL`** (`ATTRIBUTION_DISCIPLINE`) | **`ACCEPT_IN_FULL`** | Verified against `POST-CHK-03`/`04`/`05` and frozen logs (`cue 80` rear-shoulder `04:20.50`; `cues 354`–`356` overhead `15:44`–`15:48`; `cue 249` Azu mouth open `11:01.30`–`11:01.60`). | Added explicit attribution-basis tags (`ONSCREEN_LIP`, `TIMBRE_ONLY_REAR_OR_OVERHEAD`, `OFFSCREEN_TIMBRE`, `OPEN`) throughout Reading §6.2 (`VOI-0001`–`0014`), §10.1 `PR-02`/`PR-09`, and State §4.1; removed imprecise `000630` lip claim; added `06:33` offscreen `レジ？/レジ`. |
| `CRIT-FIND-E01-004` | **`MATERIAL`** (`FACTUAL_INACCURACY`) | **`ACCEPT_IN_FULL`** | Stage 3 `post-review` stills (`21:10.0`, `21:11.5`, `21:21.5`, `seg06`) confirmed all 4 veterans (including slumped eyes-shut Azu with 2 sweatdrops) drained vs. upright Yuina alone. | Repaired Reading §2, §3.1 Mov. 9, §4.1 `BEH-0001`/`0002`, §4.2 `STATE-0002`, §8.2 `OBS-0012`, §9.1 `RULE-0008`, §10.1 `PR-09`, §11.1/§11.3, and State §2.2/§3/§7/§9. |
| `CRIT-FIND-E01-005` | **`MATERIAL`** (`METHODOLOGICAL_OVERCLAIM`) | **`ACCEPT_IN_FULL`** | Confirmed `POST-CHK-05`: Yuina appears arms-crossed at `15:26`–`15:27`, `15:44`–`15:48`, and `16:07`–`16:09`, but is offscreen `~34 s` (`15:28`–`15:43` & `15:49`–`16:06`). | Downgraded continuous-hold wording to three observed checkpoints + bounded `[INF]` across offscreen gaps in Reading §2, §3.1 Mov. 7, §5.1 `REL-0002`, §8.2 `OBS-0011`, §10.1 `PR-09`, and State §8. |
| `CRIT-FIND-E01-006` | **`MATERIAL`** (`CONTRIBUTION_FLATTENING`) | **`ACCEPT_IN_FULL`** | Stage 3 `post-review` pair (`18:06.5` vs. `18:07.8`, `seg05`) confirmed 3-tier bow gradient (Yuina/Choko ~90°, Mai moderate, Kyoka restrained dip, Azu upright/arms-crossed yet eyes-shut slight chin-dip). | Restored bow gradient vs. total `18:22` non-extension in Reading §2, §3.1 Mov. 8, §4.1 `BEH-0002`/`0003`, §4.2 `STATE-0002`, §5.2 `INT-0007`, §8.2 `OBS-0012`, §10.1 `PR-05`, `CLM-0008`, `HYP-0002`, and State §3/§8. |
| `CRIT-FIND-E01-007` | **`MATERIAL`** (`OMISSION` / `TEXT_WITNESS_AUDIT`) | **`ACCEPT_IN_FULL`** | Stage 3 `post-review` isolated WAV (`13:29.5`–`13:34.5`) confirmed loud offscreen Azu **`黙れー！`** (`~13:30.5`–`13:31.5`); verified TSV `ED_JP_EP01` vs. onscreen `オープニングテーマ` (`22:47`). | Appended **`DIV-E01-006`** and **`DIV-E01-007`** to Reading §6.3, updated Mov. 7 / `VOI-0008` / `PR-07`, and added both to State §4.2. |
| `CRIT-FIND-E01-008` | **`MINOR`** (`CONTRIBUTION_FLATTENING`) | **`ACCEPT_IN_FULL`** | Verified against `obs_principal.md` L136/139 & `obs_critic_pre_exposure.md` §3.1 #1/#7. | Restored cold-open (`cue 6` + slap) vs. post-FF replay (`cues 296`–`297`, no slap before exit), Azu's offscreen `cue 273` (`バカ`), and `00:18`–`00:23` 1 fps non-lexical `OPEN` caveat in Reading Mov. 1, Mov. 7, `INT-0005`, `VOI-0008`, `CLM-0010`. |
| `CRIT-FIND-E01-009` | **`MINOR`** (`FACTUAL_INACCURACY`) | **`ACCEPT_IN_FULL`** | Confirmed via `POST-CHK-09` (`00:30.10`) and consistency with `OBS-0003`. | Fixed Movement 1 (`00:30.10`) `"pink sakura fusuma"` -> **`"gold-leaf sakura-wreath fusuma"`** in Reading Mov. 1, `OBS-0003`, `PR-08`, and State §8. |
| `CRIT-FIND-E01-010` | **`MINOR`** (`EPISTEMIC_BOUNDARY` / `CONTRIBUTION_FLATTENING`) | **`ACCEPT_IN_FULL`** | Confirmed via `obs_critic_pre_exposure.md` §3.4 & `obs_music_sound.md` §5.1 Re-view #4 (`0.7066` chroma negative control). | Added explicit in-universe surname boundary in Reading §1.3, §4.2, §11.1, §11.3 & State §2.1/§9; restored `0.7066` 12-bin chroma cosine negative-control caveat in Reading §7 & State §6. |
| `CRIT-FIND-E01-011` | **`MINOR`** (`PROVENANCE_HYGIENE`) | **`ACCEPT_IN_FULL`** | Verified full 64-char SHA-256 of `E01_audio_no_preview.wav`. | Replaced truncated `1b81e2d4...` with full 64-char SHA-256 `1b81e2d418e0f8e098a8413a1e24bf99dc5ed2b261421eae4f459fbfe7d7e7e5` in Reading §1.2, §7 intro, and Transaction §1.1. |

---

## 5. Handoff Section 15.6 Named-Subject & Referential-Clarity Receipt

- **Audit Coverage:** Four sampled sections audited independently by `mw-critic-e01` (Synopsis §2, Directed Relationships & Voice §5–§6, Magic Rules/Encounter/Ethics §9, Exit State & Hypotheses §11).
- **Pre-Revision Defect Counts:** `0` `UNNECESSARY_GENERICIZATION` (canonical naming discipline passed cleanly across all 4 sections), `1` `AMBIGUOUS_REFERENT`, `2` `INCORRECT_IDENTITY_OR_ATTRIBUTION` (Azu exhaustion misgrouping + rear/overhead attribution bases), `1` `KNOWLEDGE_BOUNDARY_REQUIRED` gap (in-universe surname boundary).
- **Post-Revision Resolution (All 4 Closed):**
  1. `AMBIGUOUS_REFERENT` (Synopsis `"the group switches HOME to WITCH-VERSE"`): Disambiguated cleanly into **four gesturing witches (Yuina, Kyoka, Mai, and Choko)** performing the `18:22` hand-extension while Azu stays arms-crossed, followed by **all five witches** entering the `HOME` -> `WITCH-VERSE` transformation; also disaggregated Mai and Choko's silent shop/bow/solo roles inside `MAEBASHI-V2-REL-0010` for complete symmetry.
  2. `INCORRECT_IDENTITY_OR_ATTRIBUTION` (Azu exhaustion): Corrected via `CRIT-FIND-E01-004` across Synopsis, Mov. 9, `BEH-0002`, `STATE-0002`, `RULE-0008`, and State.
  3. `INCORRECT_IDENTITY_OR_ATTRIBUTION` (Attribution bases for `cue 80`, `cues 354`–`356`, `cue 249`): Corrected via `CRIT-FIND-E01-003` with explicit attribution-basis tags.
  4. `KNOWLEDGE_BOUNDARY_REQUIRED` (In-universe surnames): Added cleanly via `CRIT-FIND-E01-010` across §1.3, §4.2, §11.1, and State §2.1.
- **Preserved Anonymity:** Unnamed bearded straw-hatted camera man (`01:51.32`, `03:54.20`) remains strictly `SOURCE_REQUIRED_ANONYMITY` (`UNKNOWN`); role-credited supporting figures (`近所のおばあちゃん`, `栄子の母`, `クラスメイト`, `先生`, `ユイナの母`) retain `JUSTIFIED_ROLE_REFERENCE`.

---

## 6. E01 Pilot Adequacy Evaluation & Five Mandatory Procedural Upgrades Adopted for E02–E12

- **Pilot Adequacy Verdict (`mw-critic-e01`, adopted):** **`CONDITIONALLY ADEQUATE — RETAIN 5-WORKER ARCHITECTURE WITH FIVE MANDATORY PROCEDURAL UPGRADES FOR E02–E12.`**
- **Empirical Justification:** Every specialist delivered non-redundant verified discoveries (10 fps stage-flat counter split, 5 exact digital-zero seams & `4.0 s` ED L-cut, `cues 246/248/249` Azu correction & measured `0.5 s`/`2.5 s` pauses, `ギラギラ` lyric divergence), AND the two-stage independent Critical Reviewer proved indispensable by refuting a **three-worker false consensus** (`CRIT-FIND-E01-001`) before canonization.
- **Five Mandatory Procedural Upgrades Adopted for E02–E12:**
  1. **Multi-Frame Burst Rule for `post-release` Action Reconciliations:** Never adjudicate a cross-worker physical-action dispute via a single indexed still (`001257`). Require a cropped `0.2–0.3 s` frame burst spanning `[start - 0.5 s, end + 1.0 s]` whenever overriding a Stage 1 observation.
  2. **Mandatory Attribution-Basis Tags on Non-Frontal Shots:** Require `mw-jp-voice-char` and Principal to tag contested/group dialogue explicitly (`ONSCREEN_LIP`, `TIMBRE_ONLY_REAR_OR_OVERHEAD`, `OFFSCREEN_TIMBRE`, `OPEN`) so visual claims cannot silently bleed across rear-shoulder or overhead cuts.
  3. **Mandatory Isolated-WAV Lyric & Overlap Spot-Check Before Declaring Zero Divergence:** Require `mw-music-sound` to audit isolated lossless WAV slices on repeated song hooks/choruses (`IN_JP`/`ED_JP`/`OP_JP`) and dense overlapping dialogue before recording zero `SUBTITLE_DIVERGENCE_SUSPECTED`.
  4. **Strict Endpoint-vs-Continuous-Path Offscreen-Gap Discipline:** Require `mw-visual-acting` and Principal to report offscreen cutaway durations explicitly whenever tracking posture continuity across multi-shot intervals (`> 10 s`).
  5. **Centralized Full-Resolution Credit & Dense-Text Verification:** Standardize 1080p full-frame verification for closing credits, VA kanji, and dense props before Stage 1 freeze (eliminating 1.0 fps kanji/handakuten misreads such as `峰村拓弥`/`岡村拓弥`/`3000マホ`).

---

## 7. Final Published Candidate Deliverables & Frozen Delta Link

| Final E01 Candidate Artifact | Lines / Bytes | Verified SHA-256 | Private Path Leaks | Authority Status |
|---|---|---|---|---|
| `MAEBASHI_V2_E01_INDEPENDENT_AV_READING.md` | `478` / `156,963` B | `13427dfb6c400082c52d6e39e9a196b17571d7db7406cb6e219c76ee0200920b` | `0` | `draft_noncurrent` |
| `MAEBASHI_V2_INDEPENDENT_STATE.md` (High-Water Mark `MAEBASHI-E01` + `E01 Frozen Delta`) | `180` / `30,606` B | `60af861e4b8880f9c206ed6d96d35d3398358a51852489d7e20d55296363eb3c` | `0` | `draft_noncurrent` |
| `MAEBASHI_V2_E01_UNIT_TRANSACTION.md` (this record) | *(verified on write)* | *(reported in closeout receipt)* | `0` | `draft_noncurrent` |

- **Frozen E01 Exit State & Delta Link:** See `MAEBASHI_V2_INDEPENDENT_STATE.md` §9 (`## E01 Frozen Delta`) for the immutable entering frontier for `MAEBASHI-E02` (`MAEBASHI-V2-HYP-0001`–`0006` frozen pre-E02; zero register points shown; four veterans' wishes, Keroppe's zipper, unnamed camera man, Eiko's real-world follow-up, and Yuina–Azu fracture all held open).

---

## 8. Closeout Decision

- **Unit Status:** `MAEBASHI-E01` -> **`ACCEPTED_WITHIN_INDEPENDENT_RUN`** (all 11 Critic findings `ACCEPT_IN_FULL` and verified across Reading & State; 0 blocking findings open; 0 private path leaks; preview quarantine unbroken).
- **Next Candidate Unit:** `MAEBASHI-E02` (entering strictly from `MAEBASHI_V2_INDEPENDENT_STATE.md` high-water mark `MAEBASHI-E01`, applying all 5 mandatory procedural upgrades from §6).
- **Current-Corpus Authority:** **UNCHANGED** (`do_not_use_as_current_authority: true` across all three candidate artifacts until dedicated post-run reconciliation and acceptance governance).
