---
artifact_id: SYL_AV_E04_SPEC_C_FORM
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# *Sayonara Lara* (さよならララ) — Episode 04 (`第4話 姫と王子`)
## Specialist C: Audiovisual Form & Directorial Construction Audit

- **Audit Role:** Independent Specialist C — Audiovisual Form & Directorial Construction
- **Target Episode:** Episode 04 (`第4話 姫と王子`), calibrated full runtime `00:00`–`24:01`
- **Isolation Status:** `blind_order_achieved: true`
- **Epistemic Discipline:** All observations derive exclusively from direct playback/inspection of Episode 04 primary working MP4 segments, Episode 04 bundle CSV indexes, and targeted Episode 04 1080p stills. No prior episode audits (E01–E03), later episodes (E05–E12), corpus interpretations, sibling specialist drafts, or external production/composer databases were consulted. Where staff/song names appear below, they are cited strictly as **visible on-screen credit text** from the Episode 04 primary media.

---

## 1. Blind Isolation & Direct-Inspection Receipt

```yaml
blind_order_achieved: true
specialist: "Specialist C — Audiovisual Form & Directorial Construction"
episode: "Sayonara Lara E04 (第4話 姫と王子)"
perception_verification:
  video_playback: "Directly verified via read_file on all 4 continuous MP4 segments (1.0 fps visual stream)."
  audio_playback: "Directly verified via read_file stereo audio stream across full 00:00–24:01 runtime."
  sampling_caveat: "Working MP4s sample video at 1.0 fps; sub-second transitions, micro-flashes, and exact frame-level audio-visual sync were cross-checked against manifest.csv cut timestamps and targeted 1080p stills, with remaining sub-second windows transparently flagged in Section 8."
inspected_mp4_segments:
  - "[external-av-audit-workspace]\\01_Working_Media\\E04\\E04_seg1_00m00s_06m10s.mp4 (+0s)"
  - "[external-av-audit-workspace]\\01_Working_Media\\E04\\E04_seg2_06m00s_12m10s.mp4 (+360s)"
  - "[external-av-audit-workspace]\\01_Working_Media\\E04\\E04_seg3_12m00s_18m10s.mp4 (+720s)"
  - "[external-av-audit-workspace]\\01_Working_Media\\E04\\E04_seg4_18m00s_24m01s.mp4 (+1080s)"
inspected_bundle_csvs:
  - "[external-primary-source-root]\\03_ai_analysis\\SL_ep04_screenshots\\scene_index.csv (lines 1–11, complete)"
  - "[external-primary-source-root]\\03_ai_analysis\\SL_ep04_screenshots\\manifest.csv (lines 1–714, complete)"
  - "[external-primary-source-root]\\03_ai_analysis\\SL_ep04_screenshots\\dialogue_index.csv (lines 1–114, cue calibration sample)"
inspected_1080p_stills:
  - "000034_shot-change+subtitle-start_00-00-50.300.jpg"
  - "000145_subtitle-start_00-02-40.790.jpg"
  - "000205_shot-change_00-03-42.973.jpg"
  - "000225_shot-representative_00-04-01.012.jpg"
  - "000228_shot-representative_00-04-03.640.jpg"
  - "000238_shot-change_00-04-10.375.jpg"
  - "000291_auto-visual-interval_00-05-12.000.jpg"
  - "000324_silent-gap+shot-representative_00-05-41.580.jpg"
  - "000384_shot-change_00-06-44.029.jpg"
  - "000386_shot-change_00-06-47.282.jpg"
  - "000500_subtitle-start_00-09-10.140.jpg"
  - "000533_subtitle-midpoint+shot-representative_00-09-49.430.jpg"
  - "000717_shot-change_00-13-06.745.jpg"
  - "000744_shot-change+subtitle-start_00-13-31.019.jpg"
  - "000876_shot-representative_00-16-38.332.jpg"
  - "000963_shot-change_00-18-15.220.jpg"
  - "000964_auto-visual-interval+shot-representative_00-18-16.000.jpg"
  - "001072_shot-change_00-19-56.697.jpg"
  - "001111_shot-change_00-20-40.490.jpg"
  - "001250_subtitle-start_00-23-35.210.jpg"
  - "001251_shot-change_00-23-37.709.jpg"
  - "001255_subtitle-start_00-23-45.650.jpg"
```

---

## 2. Structural & Bundle-Index Audit (`scene_index.csv` & `manifest.csv` vs. Actual Cuts)

### 2.1 Audit of `scene_index.csv` Discrepancies
`scene_index.csv` segments E04 into 10 automated blocks solely via subtitle-gap heuristics (`subtitle_gap >= 8s`), which systematically **splits across continuous audiovisual scenes** and **conflates distinct dramatic units**:

| Automated `scene_id` | Indexed Window | Actual Audiovisual Units Contained | Index Alignment Defect |
| :--- | :--- | :--- | :--- |
| **Scene 1** | `00:00.000`–`00:54.805` | Cold open living room (`00:01`–`00:49`) + first shot of dusk street couple (`00:50`–`00:54.8`) | **Mid-scene split:** severs Himeka's wide street shot (`00:50`) from her wind-swept close-up (`00:54.8`–`00:58.9`) simply because M1 fades and dialogue ends at `00:52.8`. |
| **Scene 2** | `00:54.805`–`05:48.223` | Tail of dusk street (`00:54.8`–`00:58.9`) + OP (`00:59`–`02:28`) + Bedroom & Date Montage (`02:29`–`04:07`) + Rainy Commute & Monolith (`04:08`–`05:14`) + School Arrival & Couple Sighting (`05:15`–`05:48.2`) | **Severe conflation + mid-beat split:** merges 5 distinct spatial/tonal sequences and breaks at `05:48.223` in the middle of Lara's slow-motion romantic reveal of Ouji & Himeka (`05:45`–`05:58`). |
| **Scene 3** | `05:48.223`–`10:01.351` | Tail of Couple Sighting (`05:48.2`–`05:58`) + Boxing Gym Boundary (`05:59`–`06:15`) + Green Car Lakeside (`06:16`–`06:47`) + Gym & Yoshiya Window (`06:47`–`07:38`) + Courtyard "Oshi" Debate (`07:39`–`09:04`) + Hallway Walk (`09:05`–`10:01.4`) | **Severe conflation + early cut:** cuts at `10:01.351` four seconds before Himeka finishes dragging Lara out of the hallway (`10:05.856`). |
| **Scene 4** | `10:01.351`–`12:04.474` | Hallway exit (`10:01.4`–`10:05.8`) + Empty Gym Beat (`10:06`–`10:10`) + Rooftop & Prince Flashback (`10:11`–`11:27`) + Gate Walk (`11:28`–`12:01`) + Start of Ouji Twist (`12:02`–`12:04.5`) | **Mid-twist split:** cuts at `12:04.474` right between Ouji laughing with the other girl (`12:02`–`12:04.4`) and Ouji's smile dropping (`12:04.5`–`12:07.2`). |
| **Scene 5** | `12:04.474`–`14:10.225` | Tail of Ouji Twist & Blackout (`12:04.5`–`12:12`) + Park Bench Confession & Starlight #1 (`12:13`–`13:08`) + Living-Room TV Melodrama Binge (`13:09`–`13:50`) + Night Bedroom Futon (`13:51`–`14:10.2`) | **Mid-shot split (`boundary=midgap`):** splits right as Mari parts the curtain to gaze down at sleeping Lara (`14:09`–`14:14`). |
| **Scene 6** | `14:10.225`–`14:44.343` | Tail of Night Bedroom (`14:10.2`–`14:14.8`) + Sea Witch Nightmare Flashback & Tear (`14:15`–`14:43`) | **Accurate end boundary (`14:44.343`), imprecise start (`14:10.225` vs. `14:14.8`).** |
| **Scene 7** | `14:44.343`–`18:31.111` | Daytime Gate (`14:44`–`14:53`) + Boxing Porch Confession & Flashbacks (`14:54`–`17:21`) + Sunset Rooftop Rejection (`17:22`–`17:36`) + Sunset Park Catharsis & Starlight #2 (`17:37`–`18:31.1`) | **Mid-montage split:** breaks at `18:31.111` right as Himeka asks `友達でしょ？` and before the silent 13-second triad glance montage (`18:31`–`18:44`). |
| **Scene 8** | `18:31.111`–`19:39.179` | Triad Glance Montage (`18:31`–`18:52`) + HEIWADO Seafood (`18:53`–`19:12`) + Sunset Errand (`19:13`–`19:35`) + First Wheel Cut & Checkout (`19:36`–`19:39.2`) | **Mid-montage split:** cuts in the middle of Lara paying at the Heiwado register (`19:37`–`19:40`) during the wheel cross-cutting montage. |
| **Scene 9** | `19:39.179`–`20:55.589` | Tail of Wheel Montage (`19:39.2`–`19:52`) + Kota Twilight Interception & Call Cliffhanger (`19:53`–`20:49`) + First 6s of ED (`20:50`–`20:55.6`) | **ED bleed-in:** places the boundary at the ED's golden eye-flare cut (`20:55.589`) instead of the actual ED start (`20:49.5`–`20:50`). |
| **Scene 10** | `20:55.589`–`24:00.078` | Remainder of ED (`20:55.6`–`22:18`) + Post-Credits Park Reunion & Mari (`22:19`–`23:37`) + Lisa's Car Surveillance & Horn (`23:38`–`24:00`) | **Conflates ED with post-credits epilogue** (`22:19` is the real epilogue start). |

### 2.2 Audit of `manifest.csv` Shot Detection (`scene_threshold=0.3`)
- **Strengths:** Accurately flags ~331 hard cuts down to millisecond precision (e.g., `00:54.805`, `03:59.615`, `05:57.733`, `13:06.745`, `18:15.220`, `20:45.495`, `23:37.709`), including rapid sub-second shots during the OP, hallway fluster (`09:50`–`09:55`), and Himeka's sunset turn (`18:10.8`–`18:11.8`).
- **Blind Spots & Sampling Artifacts:**
  1. **Low-contrast dissolves/fades missed:** The dark nocturnal bedroom transition into the murky cyan Sea Witch flashback (`14:14`–`14:15`) triggers no `shot_change` entry between `13:50.539` (`000755`) and `14:20.444` (`000769`), collapsing 4 distinct visual shots (bedroom master -> curtain POV -> tear close-up -> abyssal potion vial) into one unsegmented interval. Similarly, the post-credits ED fade-out (`22:17`–`22:19`) into the night park (`22:19`) is folded into `shot=331` (`22:09.538`–`22:26.763`, `17.225s`).
  2. **Critical micro-frame omissions:** Between `001250` (`23:35.210`, Lara looking down/starting to smile) and `001251` (`23:37.709`, cut inside Lisa's car), `manifest.csv` samples no frame—missing Lara's wide grin displaying her **sutured tongue scar** at `23:36`–`23:37`, which was directly caught on the continuous MP4 (`seg4 05:36`–`05:37`).
  3. **Onset vs. Peak Still Bias:** On the two chromatic starlight stingers, `manifest.csv` fires `shot_change` on the *initiation* frame (`000717` at `13:06.745` showing a tiny central cyan spark on black; `000963` at `18:15.220` showing a tiny chromatic star sparking on Lara's tear-rim), whereas the full 8-pointed burst peaks ~0.3–0.8s later (`000964` at `18:16.000`).

### 2.3 Calibrated True Audiovisual Scene Architecture (22 Units)
1. **Cold Open — Living Room TV Search** (`00:01`–`00:49`)
2. **Cold Open Coda — Dusk Street Couple** (`00:50`–`00:58`)
3. **Opening Credits (`OP`)** (`00:59`–`02:28`)
4. **Mari's Bedroom — Three Weeks Later, Date Montage & Grace's Threat** (`02:29`–`04:07`)
5. **Rainy Commute to School & Floating Monolith** (`04:08`–`05:14`)
6. **School Arrival, Hallway Encounter & Boxing Gym Containment** (`05:15`–`06:15`)
7. **Green Car Lakeside Interlude — Lisa & Kota** (`06:16`–`06:47`)
8. **Boxing Gym Mirror & Window Conversation with Yoshiya** (`06:47`–`07:38`)
9. **Courtyard "Oshi" Debate & Second Couple Sighting** (`07:39`–`09:04`)
10. **School Hallway Interview with Himeka** (`09:05`–`10:05`)
11. **Empty Boxing Gym Comic Beat** (`10:06`–`10:10`)
12. **School Rooftop & Blonde Prince Piggyback Flashback** (`10:11`–`11:27`)
13. **School Gate Walk & Ouji's Other Girl Reveal** (`11:28`–`12:12`)
14. **Lakeside Park Bench — Chocolate Bar, Confession & Starlight #1** (`12:13`–`13:08`)
15. **Living Room — TV Melodrama Binge** (`13:09`–`13:50`)
16. **Night Bedroom Futon & Sea Witch Nightmare Flashback** (`13:51`–`14:43`)
17. **Next Day — School Gate, Boxing Porch Confession, Flashbacks & Mari's Intervention** (`14:44`–`17:21`)
18. **Sunset Rooftop — Ouji's Rejection** (`17:22`–`17:36`)
19. **Sunset Lakeside Bench — Reversed Crying, Starlight #2 & "Friends" Beat** (`17:37`–`18:52`)
20. **HEIWADO Supermarket, Dusk Errand, Wheel Montage & Kota's Interception** (`18:53`–`20:49`)
21. **Ending Credits (`ED`)** (`20:50`–`22:18`)
22. **Post-Credits Epilogue — Night Park Phone Call, Mari's Arrival & Lisa's Car Surveillance** (`22:19`–`24:01`)

---

## 3. Complete Nondiegetic Music Cue Map (`M1`–`M17`, plus OP/ED)

**Dramaturgic Scale:**
- **M0 (Incidental):** Neutral/wallpaper background texture with minimal structural impact.
- **M1 (Supportive):** Reinforces established comedic, domestic, or transitional mood without redefining scene state.
- **M2 (Diagnostic):** Signals internal focalization, subjective perception, memory activation, or concealed tension.
- **M3 (State-Changing):** Actively pivots narrative register, restructures emotional/dramatic reality, or bridges major structural turns.

| Cue ID | Calibrated Window | Dur. | Status | Rating | Instrumentation, Dynamics & Formal Action | Exact Entry / Exit Anchors |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **M1** | `00:01`–`00:54` | ~53s | Nondiegetic | **M1** | Quizzical, light chamber pizzicato strings + marimba/woodwind phrases. Briefly ducks/pauses (`00:24.5`–`00:26.5`) beneath an ethereal high chime/wind-chime shimmer on the blonde-prince mental image, resuming at `00:27` across the living-room banter. | Enters on cut from black to TV UI (`00:01`); fades cleanly out at `00:54` on cut from wide street couple (`00:50`–`00:54`) to Himeka's wind-swept close-up (`00:54.8`). |
| **OP** | `00:59`–`02:28` | ~90s | Paratextual Theme | — | Full pop-rock/orchestral band with female vocal (on-screen credit `01:38`: `「さよならララ」いきものがかり`). Opens on crisp breath inhale (`00:59`), builds across splash (`01:17`) into energetic chorus, resolves gently over beach footprints (`02:18`–`02:28`). | Enters on blue shoes frame (`00:59`); decays over title logo (`02:28`). |
| **M2a** | `02:40`–`03:20` | ~40s | Nondiegetic | **M1** | Brisk, fussy pizzicato strings + bright piano/mallet ostinato. Maintains comic rhythmic propulsion across Grace/Lara's aquarium argument, the `5/6`–`5/12` date-montage swishes (`02:57`–`03:10`), and Mari's irritation inserts (`03:11`–`03:20`). | Enters on cut to aquarium reflection (`02:40`); **hard comedic cutoff** at `03:20`–`03:21` synced to Mari snapping her mechanical pen. |
| **M2b** | `03:28`–`03:39` | ~11s | Nondiegetic | **M1** | Upbeat, bouncy marimba/pizzicato reprise/extension of M2a, slightly brighter in articulation. | Enters as Mari relents (`よし今回だけやからな！`, `03:28`); stops cleanly at `03:39.5` on cut inside the fish tank. |
| **M3** | `03:43`–`03:59` | ~16s | Nondiegetic | **M2→M3** | Low sustained ominous strings/cello + dark dissonant ambient pad; gradual dynamic press downward with no melodic release. Shifts domestic dressing scene into threat. | Enters on behind-the-back shot (rooftop cross visible out window, `03:43`) as Grace warns Lara; **hard cutoff** at `03:59.6` into sub-bass boom on the Sea Witch flash. |
| **M4** | `04:10`–`05:10` | ~60s | Nondiegetic | **M1** | Steady, perpetual-motion commuting chamber cue: staccato/pizzicato strings + piano/marimba + playful woodwind melody. Rides smoothly underneath rain patter, IC ticket beep, and train rail-clacks. | Enters on Mari's narration in the genkan (`04:10`, round mirror shot); cuts/fades out right at `05:10`–`05:11` as camera cuts to the floating monolith close-up. |
| **M5** | `05:21`–`05:37` | ~16s | Nondiegetic | **M1** | Scurrying, fast-tempo plucked strings + light crisp percussion mimicking Mari's hurried pace pulling Lara past whispering students (`05:21`–`05:37`). | Enters as Mari grabs Lara's hand (`05:21`); overtaken at `05:38` by rushing wind/cymbal wash. |
| **M6** | `05:38`–`05:58` | ~20s | Nondiegetic | **M2** | **Subjective Romantic Transfiguration:** rushing wind/cymbal swell (`05:38`–`05:39`) blooms into slow romantic piano/strings (`05:40`, clasped hands rack-focus) and lush waltz with airy female chorus vocalise (`"la-la-la"`, `05:46`–`05:57`) over Ouji & Himeka + TV poster superimposition. | Enters via swell at `05:38`; **abrupt slapstick cutoff** at `05:58` synced to dry yank/thump as Mari pulls Lara off-screen. |
| **M7** | `05:59`–`06:15` | ~16s | Nondiegetic | **M1** | Cheeky, tiptoeing comedic pizzicato strings + clarinet/bassoon. Underscores boxing-club confinement and Mari's floor-rope boundary. | Enters on boxing club exterior (`05:59`); **hard cutoff** on cut-to-black + slamming gym door SFX (`06:15`). |
| **M8** | `07:39`–`08:39` | ~60s | Nondiegetic | **M1** | Sunny, jaunty plucked/acoustic strings + marimba + lighthearted woodwind phrases. Carries courtyard banter, three-phone "oshi" reveal (`08:03`–`08:10`), and naming of Ouji & Himeka (`08:29`–`08:38`). | Enters on sky-to-bench tilt (`07:39`, breaking an 83s unscored stretch); stops abruptly at `08:39` on Lara's gasp (`はっ！`). |
| **M9** | `08:40`–`08:49` | ~9s | Nondiegetic | **M2** | Shimmering reverberant strings + breezy chime/wind wash—deliberately recalling M6's subjective romantic aura (minus vocalise) as Lara sees Ouji & Himeka through the courtyard pillars and flashes again to the `姫と王子` poster (`08:45`). | Enters on symmetrical pillar reveal (`08:40`); resolves/exits at `08:49` as Lara walks out of Yoshiya's frame. |
| **M10** | `08:57`–`10:04` | ~67s | Nondiegetic | **M1** | Gentle, inquisitive, lightly rhythmic pizzicato + woodwind/piano pulse. Unifies Lara's hallway interview of Himeka across environmental still-lifes, reflections, and rising comic embarrassment. | Enters as Himeka turns around (`08:57`); cuts cleanly at `10:04`–`10:05` as Himeka drags Lara off-screen toward the stairs. |
| **M11** | `10:33`–`12:01` | ~88s | Nondiegetic | **M2→M3** | Nostalgic solo acoustic guitar arpeggios, gradually joined by sparse tender piano and warm atmospheric pads. Anchors the Blonde Prince piggyback flashback (`10:33`–`10:42`), turns fragile under the 18s rooftop master shot (`10:48`–`11:15`), warms for Mari's arrival (`11:16`–`11:27`), and **bridges seamlessly** via helicopter sky cutaway (`11:28`) into the school-gate walk (`11:31`–`12:01`), establishing a false warmth right before the twist. | Enters on cut to bare feet in daisy grass (`10:33`); **abruptly overtaken/severed** at `12:01`–`12:02` as Himeka freezes. |
| **M12** | `12:02`–`12:12` | ~10s | Nondiegetic | **M3** | Hollow descending wind-whoosh + stark, dark, melancholic low plucked harp/piano ostinato in minor register. Immediately reclassifies Ouji's smile with another girl as emotional devastation. | Strikes on reveal of Ouji & short-haired girl (`12:02`); final low plucked note rings and decays across hard cut to black (`12:11`–`12:12`). |
| **M13** | `14:15`–`14:39` | ~24s | Nondiegetic | **M3** | Deep abyssal underwater drone, low sub-bass throb, eerie watery metallic resonance (paired with heavy echo on Sea Witch's voice). Escalates as blazing finger-blades close across POV (`14:33`–`14:39`). | Enters on murky blue-green abyss/vial (`14:15`); **severed instantaneously** at `14:40` by sharp metallic scissor-snip SFX (`チョキン`). |
| **M14** | `14:40`–`17:07` *(duck/pause `15:22`–`15:32`)* | ~137s active | Nondiegetic | **M3** | **Primary Act-II Emotional Arc:** opens as sparse, aching solo piano on Lara's sleeping tear (`14:40`), **bridges directly across black (`14:43`) into bright daytime school gate (`14:44`)**, holds quiet melancholy across boxing porch (`14:54`–`15:21`), recedes completely during carriage wheel SFX (`15:22`–`15:32`), re-enters softly at `15:33` on the Prince's `運命なのかな`, swells into lush emotional strings + piano (`16:05`–`16:45`) through mermaid-reveal (`16:26`) and stitched-tongue ECU (`16:38`), then thins back to solo piano upon Mari's entrance (`16:53`–`17:07`). | Enters precisely on metallic scissor-cut to tear (`14:40`); **cuts cleanly at `17:07`** the instant Himeka breaks into genuine laughter. |
| **M15** | `17:47`–`18:52` | ~65s | Nondiegetic | **M3** | Warm, bittersweet acoustic guitar + soft Rhodes/piano & delicate strings. Swells softly through Himeka's sunset turn (`18:10`–`18:14`), pivots via **crystalline harp/chime resonance (`シャラーン`)** across Starlight #2 (`18:15`–`18:16`), then reduces to hushed solo guitar chords punctuating the silent triad glances (`18:31`–`18:44`) before resolving over golden lake reflections (`18:48`–`18:52`). | Enters gently at `17:47` (`泣いてんのあんたやん`); resolves cleanly at `18:52` on cut to HEIWADO basket. |
| **M16** | `20:16`–`20:45` | ~29s | Nondiegetic | **M3** | Dark, urgent pulsing strings + low piano/synth ostinato; steadily ratchets harmonic tension and dynamic volume through Kota's revelation of Lisa and the live call timer (`00:12`–`00:18`). | Enters immediately after Lara drops the grocery bag (`20:16`); **hard dead-stop cutoff** on cut to pitch black (`20:45.495`) right after Lisa says `ララ`. |
| **ED** | `20:50`–`22:18` | ~89s | Paratextual Theme | — | Intimate acoustic-guitar/vocal ballad building into lush electronic-pop chorus (on-screen credit `21:41`: `「Hearts Glow」Hana Hope`). | Enters on dark blue opening eye (`20:50`); fades out over glowing clamshell (`22:18`). |
| **M17a** | `22:19`–`23:37` | ~78s | Nondiegetic | **M3** | Tender, aching solo piano + warm sweeping strings. Underscores tearful park phone reunion (`22:19`–`23:10`), Kota's eerie disappearance (`23:18`), Mari's shy smile (`23:30`), and Lara's euphoric `お姉ちゃんが生きてる！` (`23:35`–`23:37`). | Enters on night park establishing shot (`22:19`); transforms abruptly via **harmonic inversion at `23:38`** (`23:37.709` cut). |
| **M17b** | `23:38`–`23:54` | ~16s | Nondiegetic | **M3** | **Chilling Harmonic Inversion:** M17a's warm warmth freezes/twists directly into a tense, sustained dissonant minor/tritone synth-string drone under Lisa's car-mirror surveillance (`23:45`–`23:50`) and jaw-clenched `でも……` (`23:51`–`23:54`). | Pivots seamlessly on hard cut inside Lisa's green car (`23:38`); **drowned out/severed at `23:55`** by the piercing diegetic car horn blast. |

---

## 4. Silence & Unscored Intervals Map (`U1`–`U16`)

*Verification note:* Every interval below was auditioned continuously on stereo MP4 audio to confirm complete absence of faint nondiegetic pizzicato, pad, or guitar underscore before classification. Intervals containing **diegetic** music (TV speakers, supermarket PA) are explicitly segregated from true silence/ambience.

| ID | Calibrated Window | Dur. | Sonic Sub-Type | Exact Acoustic Content & Directorial Function |
| :--- | :--- | :--- | :--- | :--- |
| **U1** | `00:00`–`00:01` | ~1s | Pure Black Silence | Pre-episode black leader before cold-open UI cut. |
| **U2** | `00:54`–`00:59` | ~5s | Environmental Ambience | Dusk wind gust, distant passing traffic/urban rumble over Himeka's wind-swept profile (`00:55`–`00:58`), resetting tonal gravity from domestic comedy into stark realism before the OP inhale (`00:59`). |
| **U3** | `02:29`–`02:39` | ~11s | Room Tone / Narration | Faint room tone, distant spring outdoor air, soft aquarium filter hum beneath Lara's 3-week exposition monologue (`私が地上の世界に来てから…`). Grounds domestic quietude after the high-energy OP. |
| **U4** | `03:21`–`03:27` | ~7s | Deadpan Comic Silence | Sudden vacuum created by M2a cutting on Mari's pen-snap (`03:20`); exposes awkward bedroom room tone while Mari stares Lara down (`連れていったらだまる？`). |
| **U5** | `03:40`–`03:42` | ~3s | Diegetic Underwater Hum | Aquarium glass-POV filter bubbling & faint aquatic hum isolating Grace's solemn `ララ……` before M3 dread enters (`03:43`). |
| **U6** | `04:00`–`04:09` | ~10s | Trauma SFX + Domestic Foley | Metallic sub-bass boom (`04:00`), razor-sharp scissor-snip SFX (`04:02`) over sutured tongue ECU, choked breaths (`04:04`–`04:07`), then crisp grounding cut to loafers tapping entryway tile (`04:08`–`04:09`). |
| **U7** | `05:11`–`05:20` | ~10s | Supernatural Drone → Campus Walla | Hollow low wind/hum drone (non-melodic acoustic pressure) over the floating monolith close-up (`05:11`–`05:14`), snapping into lively daytime school-gate chatter and footsteps (`05:15`–`05:20`). |
| **U8** | `06:16`–`07:38` | **~83s** | **Extended Unscored Pair** *(Idling Engine → Gym Fan/Campus Air)* | **Longest continuous unscored span in E04.** Part A (`06:16`–`06:47`): ominous idling car engine, lakeside breeze, Lisa's muffled sobs/gasp, deepening rev, stark silence under `……魔女め`. Part B (`06:47`–`07:38`): oscillating gym fan whir, mobile game SFX (`06:54`), sliding window, outdoor birds/breeze across Lara & Yoshiya's entire window scene—preserving dry, naturalistic comic timing. |
| **U9** | `08:50`–`08:56` | ~7s | Slapstick / Campus Ambience | Teacher yelling `大津！`, Yoshiya scrambling, Ouji & Himeka waving goodbye over open campus air—clean acoustic buffer separating M9's romantic swell from M10's hallway walk. |
| **U10** | `10:05`–`10:32` | ~28s | Deadpan Gym → Open Rooftop Wind | Dead quiet empty gym (`10:06`–`10:10`, Mari deadpan in doorway) bridged by Lara's pre-lapped voice (`10:09.5`) into crisp open-air rooftop wind (`10:11`–`10:32`). Withholding music until `10:33` makes M11's guitar entry on the Blonde Prince flashback land with strong emotional specificity. |
| **U11** | `12:13`–`13:08` | **~56s** | **Diegetic Rhythmic Counterpoint + Starlight #1** | **Zero nondiegetic music.** Entire park-bench scene is paced by Mari's steady, percussive jump-rope thwacks/footfalls (`12:13`–`13:05`) + lakeside leaves, pierced by a sudden wind gust during Himeka's tearful confession (`12:59`–`13:01`), abrupt rope halt (`13:06`), and a stark **heartbeat sub-bass thump (`ドクン`)** over Starlight #1 (`13:07`). |
| **U12** | `13:09`–`13:50` | ~42s | **Diegetic TV Melodrama Only** | No episode score; audio consists strictly of filtered, syrupy **diegetic TV piano/strings** from `姫と王子` (`13:09`–`13:27`) and `Prince of Mars` (`13:31`–`13:50`), UI remote blips (`13:28`–`13:30`), ticking wall clock (`13:31`), and Lara's loud sobs. |
| **U13** | `13:51`–`14:14` | ~24s | Nocturnal Room Tone | Pure night-bedroom aquarium bubble hum, quiet whispers across the divider curtain, rustling bedding, and soft sleeping breaths (`13:51`–`14:14`). |
| **U14** | `17:08`–`17:46` | ~39s | **Emotional Pivot Silence** *(Laughter → Sunset Wind → Reversed Sobbing)* | Music drops cleanly at `17:07` so Himeka's genuine laughter (`17:08`–`17:14`) rings unforced; silence continues through the **unscored sunset rooftop rejection** (`17:22`–`17:36`, pure evening wind & distant crow—refusing melodrama) and the comic-tender reveal of Lara sobbing (`17:37`–`17:46`) until M15 enters at `17:47`. |
| **U15** | `18:53`–`20:15` | **~83s** | **Diegetic Store PA → Mechanical Suspense → Twilight Crickets** | Tied for longest non-BGM stretch. Part A (`18:53`–`19:12`): cheerful **diegetic HEIWADO PA jingle** (female vocals/upbeat store pop). Part B (`19:13`–`19:35`): truck rumble, dusk street ambience, Lara humming (`19:34`). Part C (`19:36`–`19:52`): roaring tires/engine on spinning alloy wheel inserts intercut with faint checkout PA (`19:37`–`19:40`), sliding glass door chime (`19:44`), and hydraulic brake hiss to full stop (`19:49`–`19:50`). Part D (`19:53`–`20:15`): stark twilight crickets, Kota's formal voice, and bag-drop thud (`20:14`–`20:15`). |
| **U16a** | `20:45`–`20:49` | ~4s | **Pitch-Black Cliffhanger Silence** | M16 hard-cuts to absolute silence on black (`20:45`), isolating Lara's trembling whisper `はっ……お姉ちゃん……` before the ED (`20:50`). |
| **U16b** | `23:55`–`24:01` | ~6s | **Diegetic Horn Blast → Dead-Silence Card** | Sustained piercing car horn (`23:55`–`23:57`) obliterates M17b, cutting dead at `23:58` into complete silence over the flat royal-blue `つづく` card (`23:58`–`23:59`) and black tail. |

---

## 5. Cinematography, Framing, Blocking, Color/Lighting & Focalization

### 5.1 Signature Camera Architecture & Held Long Takes
Observable formal construction in E04 relies heavily on **disciplined static wide master shots** and **architectural framing** (pillars, railings, doorframes, window boxes, chain-link fences) rather than constant camera motion. While held static frames also align with TV anime **production convention** (economizing background animation and cel counts during dialogue-heavy beats), their placement at E04's emotional peaks clearly performs an **interpretive distancing/containment function**:

- **Living Room Comic Master (`00:27`–`00:39`, `12.9s`):** Flat lateral blocking aligning Lara (left), snoring Yoshiya (center), and textbook-reading Mari (right) across one plane so their clashing definitions of "prince" volley like stage farce.
- **School Rooftop Wide Master (`10:48`–`11:05`, `~18.0s`):** Symmetrical wide shot encompassing the entire mechanical stairwell shed, triple water tanks, antenna, distant Lake Biwa glass tower, and full-width safety railing. Rendering Himeka and Lara small against the vast blue sky visually underlines the fragility of Himeka's wish (`ずっと今のままでいいねん`) right before Lara counters `いつか必ず終わりが来るの`.
- **Lakeside Twin-Tree Framing (`12:21`–`12:33`, `12.5s`) & Rear Bench Hold (`12:34`–`12:43`, `10.0s`):** First shot frames the trio deep between two massive foreground tree trunks (creating a natural proscenium with dappled light and Mari jumping rope right); the next shot moves behind the green slatted bench to **withhold both girls' faces** for ten full seconds while Lara unwittingly probes Himeka's heartbreak—maximizing impact when the reverse cut (`12:48`) reveals Himeka's brimming tear.
- **Nocturnal Bedroom Curtain Master (`13:51`–`14:08`, `~18.0s`):** Static indigo master shot split vertically by the dark green room-divider curtain—visually manifesting the emotional boundary between Lara's plea (`明日も学校へ行ってもいい？`) and Mari's guarded refusals (`あかん`), until Mari physically breaches the right gap of the curtain (`14:06`–`14:08`) after Lara falls silent.
- **Boxing Club Facade Hold (`15:03`–`15:13`, `10.5s`):** Wide exterior facade bisected by sharp golden shadows and veranda pillars, tucking Himeka and Lara into the shaded right pocket during Himeka's confession of fear (`私と央士が結ばれることはない`).

### 5.2 Spatial Blocking, Foreground Occlusion & Theatrical Staging
- **Two-Tier Proscenium Window (`06:56`–`07:38`):** Yoshiya sprawled horizontally across a lower bench while Lara leans out the rectangular wooden gym window directly above him—cleanly encoding Lara's physical "containment" inside Mari's boundary vs. Yoshiya's truant freedom outside.
- **Foreground Occlusion & Depth Staging:** Punching-bag column masking frame-left (`06:50`), flowerbed blossoms carpeting the bottom third of the courtyard bench (`07:46`, `08:11`), shallow-DOF clasped hands foregrounding blurred Ouji & Himeka (`05:40`–`05:42`, `000324`), steel rooftop door opening in deep background to reveal Mari (`11:17`), narrow dark alleyway framing tiny Lara under a lone streetlight (`20:26`–`20:29`), and chain-link playground fencing creating a literal grid over Lara & Kota (`22:32`–`22:40`).
- **Withheld Faces & Delayed Reveals:** In the lakeside car interlude (`06:16`–`06:47`), the camera holds `7s` on the rear license plate (`滋賀305 ん99-99`) and `8.5s` on a distant lakeside shelter hiding the car behind hedges (`06:30`–`06:38`), withholding Lisa's full gaze until the chilling rearview mirror eye reveal (`06:44`–`06:47`, `000384`). Likewise, at `17:37`–`17:42`, sunset treetops carry messy off-screen sobbing that misdirects the audience into expecting heartbroken Himeka before revealing **Lara** bawling uncontrollably (`17:41`).

### 5.3 Subjective Viewpoint vs. External Focalization
E04 sharply polices the boundary between **external observational framing** and **subjective psychological focalization**:
1. **Aquarium Inside-Out POV (`03:40`–`03:42`, `04:05`–`04:07`):** Camera sits *inside* the water behind aquatic plants and the Betta-like fish (Grace), looking out through refractive glass at Lara dressing and then clamping her mouth in terror—literalizing Grace's surveillance/control over Lara.
2. **Lara's Romantic Transfiguration (`05:40`–`05:57`, `08:40`–`08:48`):** Abruptly abandons crisp daylight realism for soft-focus optical bloom, lens flare, slowed motion, soaring strings/vocalise (`M6`/`M9`), and **literal hard-cut mental inserts** of the TV poster `姫と王子 余命一ヶ月の僕` (`05:54`, `08:45`), visually exposing how Lara projects fictional media templates onto real teenagers.
3. **Trauma & Nightmare POV (`04:00`–`04:04`, `14:33`–`14:39`, `16:38`):** Direct first-person framing of the Sea Witch's blazing finger-blades scissoring straight into the lens (`14:33`–`14:39`) and intrusive ECUs of Lara's sutured tongue (`04:02`–`04:04`, `16:38`) momentarily rupture external realism.
4. **Himeka's Point of View (`11:51`–`11:52`, `12:02`–`12:06`):** Shallow-focus silhouette POV of Ouji & the other girl (`11:51`) shifts to crisp external framing (`12:07`–`12:10`) from behind the couple's shoulders, emphasizing Himeka's sudden social exclusion.
5. **Kota's Ceremonial Phone POV (`20:35`–`20:41`, `001111`):** High-angle subjective look down onto kneeling Kota's outstretched hands holding the live `リサ` speakerphone interface (`00:12`–`00:18`), placing the viewer directly in Lara's frozen stare.
6. **Lisa's Surveillance Focalization (`23:45`–`23:50`, `001255`):** Full-screen passenger wing-mirror framing locks us inside Lisa's unseen gaze as Lara and Mari walk past completely unaware.

### 5.4 Color, Weather & Lighting Architecture
E04 executes a deliberate **diurnal and meteorological arc** closely aligned with dramatic shifts:
- **Warm Late-Afternoon Domestic Gold (`00:12`–`00:58`):** Long amber shadows in the tatami room matching the golden-hour street coda (`00:50`–`00:58`).
- **Overcast Grey → Rain → Breaking Sunbeams (`03:43`–`05:15`):** Overcast grey sky outside the bedroom cross window (`03:43`, `000205`) deepens into slate-blue rain clouds during the tense train/umbrella commute (`04:14`–`05:00`), then parts dramatically into dazzling crepuscular sunbeams precisely when the **floating monolith** appears (`05:07`–`05:12`, `000291`) and carries into bright sunlit blue sky at school (`05:15`–`12:10`).
- **Nocturnal Indigo & Bioluminescent Abyss (`13:51`–`14:43`):** Deep cool nocturnal blue in Mari's bedroom yields to toxic murky teal/cyan underwater light slashed by blazing molten-orange scissor energy (`14:15`–`14:39`).
- **Golden Hour → Incandescent Crimson Sunset → Cold Violet Twilight → Night (`14:54`–`23:59`):** Across Act II's climax, lighting steadily warms from dappled amber on the boxing porch (`14:54`–`17:21`), deepens into stark **burnt-crimson silhouettes** on the rejection rooftop (`17:22`–`17:36`), glows molten orange over Lake Biwa during Himeka's catharsis (`17:37`–`18:52`), resets briefly to sterile fluorescent white inside HEIWADO (`18:53`–`19:12`), then plunges precipitously from amber overpass (`19:33`) into **cold violet-purple dusk** (`19:47`–`20:44`) and stark **white streetlight spotlight pools in deep navy night** (`19:59`, `22:19`–`23:57`), ending on a jarring flat **royal cobalt-blue** `つづく` card (`23:58`).

---

## 6. Editing Rhythm, Transitions, Visual Rhymes & Sound-Image Counterpoint

### 6.1 Editing Rhythm & Accelerated Montage Windows
- **Date-Jump Whip-Swish Montage (`02:57`–`03:10`):** Fixed frontal desk camera anchor with huge white serif dates (`5月6日`, `5月8日`, `5月10日`, `5月12日`) and wall-calendar continuity; crisp swish SFX transitions progressively drop Lara's vertical posture from standing right (`5/6`) to peeking upside-down behind a `世界史` textbook (`5/10`) to popping up at desk level (`5/12`) as Mari deteriorates.
- **Silent Triad Glance Volley (`18:31`–`18:44`):** After Himeka's `友達でしょ？` (`18:29`), editing locks into a rhythmic, wordless 3-way profile alternation (Lara → Mari → Himeka → Lara → Mari → Himeka → Lara → Mari, ~`1.0s`–`2.5s` per shot), paced purely by M15's sparse guitar chords until Mari finally whispers `うん` (`18:44`).
- **Spinning Alloy Wheel Cross-Cutting (`19:36`–`19:52`):** Textbook thriller parallel editing—injecting brief mechanical ECUs of a spinning car wheel (`19:36`, `19:41`, `19:48`–`19:52`) into Lara's cheerful solo errand (Heiwado checkout, HOP loyalty card, aquatic gachapon, sliding doors). As the wheel decelerates to a dead stop (`19:49`–`19:52`), the parallel tracks converge in space on Kota's voice (`ララさま`, `19:53`).

### 6.2 Deliberate Transitions, Graphic Cuts & Structural Visual Rhymes
1. **Mirror-to-Mirror Graphic Cut (`06:44`–`06:49`):** Hard cuts directly from Lisa's furious chartreuse eye inside the car rearview mirror (`000384`) to Lara deadpanning at her own reflection in red boxing headgear inside the gym mirror (`000386`)—juxtaposing lethal threat with guileless innocence via identical reflective framing.
2. **Audio Pre-Lap Bridge (`10:09.5`–`10:11`):** Lara's rooftop dialogue (`二人はお似合いだから`) begins over Mari's silent deadpan stare in the empty boxing gym before cutting to the rooftop railing.
3. **Environmental Pillow & Still-Life Cutaways:** Drying street puddle (`09:02`–`09:04`), hallway concrete sinks & health bulletin board (`09:17`–`09:24`), helicopter in clear sky (`11:28`–`11:30`), pendulum wall clock (`13:31`–`13:33`, ornate shorter hand at `IX`, slender longer hand ~2 ticks past `XII` [literally ~`9:02`, sunlit diagonal shadow]), golden covered walkway (`16:39`–`16:41` & `17:19`–`17:21`), and spherical `平和堂` cage streetlight (`19:47` twilight & `22:47` night). While such environmental cutaways reflect standard anime **production convention** (economizing animation during voiceover exposition), E04 consistently weaponizes them as temporal/color-temperature barometers (notably pairing `16:39`/`17:19` and `19:47`/`22:47`).
4. **Diegetic Truck Wipe (`19:13`):** A brown cargo truck sweeps right-to-left across the entire lens, wiping cleanly from bright fluorescent HEIWADO interior to warm sunset shopping street (`鯛めし` lantern & Shigaraki tanuki statues).
5. **Exact Structural Camera-Angle Rhymes:**
   - **Rooftop Master (`10:48`–`11:05` Bright Noon vs. `17:30`–`17:36` Crimson Sunset):** Identical symmetrical composition of water tanks, ladder, antenna, and Lake Biwa tower—first holding Himeka & Lara (scored by M11 as Lara warns "everything ends"), then holding Ouji & Himeka in stark unscored wind as that ending actually arrives.
   - **Lakeside Bench Master & Rear Hold (`12:21`–`12:43` Midday Green vs. `17:43`–`17:57` Molten Sunset):** Identical twin-tree distant framing and rear slatted-bench angle—first unscored while Himeka hides her tears behind her mask, then warmly scored (`M15`) as the crying role reverses (Lara sobbing, Himeka standing tall in golden light).
   - **Car Mirror Bookends (`06:44`–`06:47` Rearview Eye vs. `23:45`–`23:50` Wing-Mirror Surveillance):** Opens and closes Lisa's E04 thread strictly through automotive mirrors, reinforcing her hidden predatory proximity.

### 6.3 Sound-Image Counterpoint Highlights
- **Jump-Rope Metronome vs. Heartbreak (`12:13`–`13:06`):** Withholding all score in favor of Mari's athletic `thwack-step` jump-rope rhythm turns mundane background exercise into a ticking emotional pressure valve that snaps precisely as Himeka confesses her love (`12:59`–`13:06`).
- **Melodramatic TV Score vs. Real Grief (`13:09`–`13:50` vs. `17:22`–`17:36`):** Fictional TV romance (`姫と王子` / `Prince of Mars`) is drenched in syrupy diegetic strings (while Mari deadpans `しょうもな`), whereas Himeka's *actual* rejection on the sunset rooftop (`17:22`–`17:36`) receives **zero music**, highlighting the gulf between melodrama and real-life emotional restraint.
- **Scissor-Snip Cut Into Tender Solo Piano (`14:40`):** Rather than sustaining horror percussion after the Sea Witch's blades snap shut (`14:40`), the soundtrack resolves the violent metallic snip immediately into a fragile, empathetic solo piano (`M14`) over Lara's sleeping tear—converting trauma directly into empathy for Himeka's unspoken feelings.
- **Cheerful Supermarket PA vs. Lurking Threat (`19:36`–`19:46`):** Upbeat HEIWADO store jingle and cheerful cashier greeting (`ありがとうございますー`) collide jarring-cut-by-cut against roaring alloy wheels closing in outside.
- **Joyful Tongue-Scar Smile vs. Harmonic Inversion & Car Horn (`23:35`–`23:58`):** Lara's ecstatic, tear-streaked smile (`お姉ちゃんが生きてる！`, underscored by warm `M17a`, yet visually bearing her sutured tongue scar at `23:36`) slams straight into `M17b`'s dissonant tritone chill inside Lisa's parked car—and culminates not in orchestral climax, but in an abrasive, realistic **car horn blast (`23:55`–`23:57`)** sheared off into dead silence on `つづく` (`23:58`).

---

## 7. Recurring Visual & Auditory Motifs Across OP, Main Narrative & ED

| Motif | Primary-Source Occurrences (Calibrated Clock / Stills) | Observable Formal Variation & Analytical Function |
| :--- | :--- | :--- |
| **8-Pointed / Prismatic Starlight** | **OP:** `01:12`–`01:14` (4-point rainbow flare in cupped hands), `02:06`–`02:08` (mermaid embracing prismatic burst).<br>**Main Narrative:** `13:06.7`–`13:07.8` (`000717`, spark on black → 8-point chromatic burst + **heartbeat thump**), `18:15.2`–`18:16.5` (`000963`→`000964`, tiny chromatic spark on **Lara's tear-rim** → full 8-point burst + **crystalline chime**).<br>**ED:** `21:32`–`21:35` (shattered sky sun-flare), `22:07` (8-point starlight descending beam). | Acts as E04's **structural emotional punctuation** inside the main narrative (paired at `13:07` and `18:15`): visually near-identical white 8-pointed star with cyan/green/magenta chromatic fringes, but **sonically inverted** from ominous heartbeat (realization of unrequited love's pain) to luminous chime (realization that love/princes can begin anew). |
| **Mirrors, Glass & Screen Reflections** | **OP:** `01:09`–`01:11` (cloud-reflecting glass building), `01:16`–`01:21` (water reflections).<br>**Main Narrative:** `00:50` (convex street mirror, `000034`), `02:41`–`02:44` (Lara reflected on aquarium glass behind fish, `000145`), `04:10`–`04:13` (Lara doubled in entryway round mirror, `000238`), `06:44`–`06:47` (Lisa's glare in car rearview mirror, `000384`), `06:47`–`06:49` (Lara in gym mirror, `000386`), `09:10` (Lara reflected in dark locked smartphone screen), `09:50` (Himeka reflected in corridor window glass), `18:48`–`18:52` (golden Lake Biwa reflections), `23:45`–`23:50` (Lara & Mari tracked in Lisa's passenger wing mirror, `001255`).<br>**ED:** `21:11`–`21:26` (hall of painterly mirrors reflecting shifting versions of Lara), `21:32`–`21:35` (cracking sky-mirror floor). | **Dominant visual grammar of E04.** Serves three distinct formal functions: (1) **duality/identity** (Lara's self-alienation in aquarium/phone/gym/ED mirrors), (2) **guarded emotion** (Himeka glimpsed in corridor glass before denying her feelings), and (3) **predatory surveillance** (Lisa exclusively framed via car mirrors at `06:44` and `23:45`). |
| **Sutured Tongue / Voice Suppression** | `04:00`–`04:04` (Sea Witch scissor blades + ECU of open mouth revealing horizontal suture scar with 3 cross-stitches across tongue + scissor SFX, `000225`, `000228`); `14:33`–`14:40` (POV blazing orange-gold finger-scissors closing + snip SFX); `15:27`–`15:30` (mute gasping in carriage); `16:38` (ECU of sutured tongue flashing during Lara's plea `できるんだから！`, `000876`); `23:36`–`23:37` (suture scar visibly present across Lara's tongue inside her joyful wide grin `お姉ちゃんが生きてる！` in `seg4 05:36`–`05:37`). | Confirmed in 1080p (`000228`, `000876`) as a **tongue suture scar** (not closed stitched lips). Its reappearance at `23:36` during an unguarded moment of pure joy—immediately before cutting to Lisa's hostility—grounds Lara's bodily cost in concrete physical continuity rather than solely metaphorical flashback. *(Speculative interpretive note: whether the `23:36` scar is literal permanent anatomy visible whenever Lara opens wide or a deliberate directorial callback foreshadowing Lisa's threat cannot be settled from E04 alone.)* |
| **Floating Monolith** | `05:07`–`05:12` (`000291`): vertical dark-grey spindle-shaped monolith suspended high in breaking clouds, inscribed with concentric circular rings around a recessed central disc, lit by intense crepuscular sunbeams, accompanied by hollow low resonant drone (`U7`). Visible ONLY to Lara (`また見えたわ！ほらあれ見えない？`). | Visually and sonically detached from everyday Shiga realism; interrupts M4 completely (`05:10`), marking Lara's perceptual estrangement from Mari (`あんたの方がおかしい`). |
| **Screens, Interfaces & Fictional Romance** | `00:01`–`00:11` & `00:48` (FILMS Channel search `おうじ`, `Prince of Mars`, `SI-GA O-JI Survival`, `姫と王子 余命一ヶ月の僕`); `05:54` & `08:45` (mental inserts of `姫と王子` poster); `06:54` (Yoshiya's dragon RPG phone screen); `08:03`–`08:10` (3 girls' idol/comedian/VTuber lockscreens); `09:07`–`09:10` (`守山央士` contact screen, `000500`); `13:09`–`13:50` (TV melodrama playback); `20:35`–`20:41` (`リサ` live speakerphone call `00:12`–`00:18`, `001111`). | Tracks Lara's journey from **mediated second-hand romance** (TV posters & idols) toward **embodied interpersonal communication** (Himeka's confession, Mari's friendship)—only to be pulled back into mediated crisis via Kota's phone screen (`リサ`). |
| **Water, Rain & Lake Biwa** | **OP:** `01:00`–`01:22` (droplet, underwater swim, Lake Biwa bridge, barefoot water splash), `02:18`–`02:28` (shoreline footprints).<br>**Main Narrative:** Aquarium barrier (`02:40`, `03:40`, `04:05`), morning rain & umbrellas (`04:14`–`05:06`), drying curb puddle (`09:02`), Lake Biwa backdrop at lakeside car (`06:30`), school rooftop (`10:11`, `10:48`), park bench (`12:21`, `17:43`, `18:07`, `18:48`), seafood counter (`18:56`–`19:10`), pink fish playground sculpture (`22:32`, `23:18`).<br>**ED:** Deep-sea coral, jellyfish, clamshell (`21:41`–`22:16`). | Constant spatial anchor tying Shiga's mundane topography (Lake Biwa, rain, fish counter, aquarium) to Lara's maritime origins. |
| **Architectural Cross & Merfolk Anatomy / Rings** | **Cross:** OP water reflection (`01:21`); white rooftop cross outside bedroom curtain during Grace's warning (`03:43`–`03:49`, `000205`); ornate cross medallion in ED curio room (`21:05`–`21:10`).<br>**Anatomy/Emblems:** Webbed fin-ears shared by Lara (`000963`, `001250`), Sea Witch (`000225`), and Lisa (`001251`); hatched-pupil + red-rimmed horizontal eye highlight shared by Lisa (`000384`) and Kota (`001072`); golden trident emblem on Kota's tracksuit (`001251`); green-stone silver ring on Lisa's steering-wheel hand (`001251`, echoing OP ringed hands `01:02`, `01:59`, `02:09`). | Visual design grammar encodes non-human kinship and faction alignment purely through subtle character-sheet details (fin-ears, eye hatching, ring, trident) without explicit expository dialogue. |

---

## 8. Rapid-Motion & Sub-Second Escalation Windows (1.0 fps Audit Flags)

Because the calibrated continuous MP4 segments sample video at `1.0 fps`, **no negative verification** of fleeting sub-second visual motifs is claimed inside the windows below. These 12 windows warrant targeted higher-fps (e.g., 12–24 fps) or frame-accurate 1080p extraction if downstream verification requires millisecond AV sync or hidden-frame inspection:

| # | Calibrated Window | Manifest / Scene Context | Reason for Higher-FPS Escalation |
| :--- | :--- | :--- | :--- |
| **1** | `00:59`–`02:28` | Opening Credits (`OP`) | Multiple `0.42s`–`0.96s` cuts, dancing petal wipes (`01:48`–`01:58`), and rapid memory-photo flashes (`01:37`–`01:47`). |
| **2** | `02:57`–`03:10` | Date-Jump Montage (`5/6`–`5/12`) | Sub-second comic whip-pan/swish transitions (`~0.2s`–`0.4s`) between calendar days; `1.0 fps` catches only occasional smear frames (`03:00`). |
| **3** | `03:59.6`–`04:04.9` | Sea Witch Flash → Sutured Tongue ECU | Verify exact frame sync between sub-bass boom (`03:59.6`), metallic scissor SFX (`04:02`), and visual onset of tongue scar (`000228`). |
| **4** | `05:37.7`–`05:58.5` | Couple Sighting & Slapstick Yank | Dense burst (`0.42s`–`1.5s` shots 88–97), shallow-DOF hand pass, and rapid braid whip (`05:57.7`–`05:58.4`) synced to M6's slapstick cutoff. |
| **5** | `09:08`–`09:11` & `09:48`–`09:55` | Phone Lock & Corridor Window Reflections | Brief screen-lock reflection of Lara (`09:10`), corridor glass reflection of Himeka (`09:50`), and rapid `0.50s`–`1.25s` flustered reaction cuts (shots 152–155). |
| **6** | `13:05.0`–`13:09.0` | Jump-Rope Halt → **Starlight Burst #1** | Sub-second kinetic chain: sneaker landing (`13:05.9`–`13:06.7`) → tiny cyan 4-point spark (`13:06.745`, `000717`) → full 8-point chromatic burst (`13:07`) → black (`13:08`) synced to heartbeat SFX. |
| **7** | `14:33`–`14:40.5` | Sea Witch Finger-Scissor Closure → Tear | Verify exact closing frame of molten energy blades against metallic snip SFX (`14:40`) and M14 piano downbeat. |
| **8** | `16:37.5`–`16:39.2` | Boxing Porch Sutured Tongue Flash | `1.251s` intrusive ECU (`000876`); verify exact frame alignment against vocal climax (`できるんだから！`). |
| **9** | `18:10.5`–`18:16.9` | Himeka Spin → Tear Spark → **Starlight Burst #2** | Rapid `0.38s`–`0.63s` turn cuts leading into the **tear-rim chromatic spark (`18:15.220`, `000963`, invisible at 1.0 fps)** expanding into full-screen 8-point burst (`18:16.000`, `000964`) synced to crystalline chime. |
| **10** | `19:35.5`–`19:52.0` | Spinning Alloy Wheel Cross-Cutting | Rapid wheel-insert cuts (`0.75s`–`2.5s`) and braking deceleration (`19:48`–`19:52`); verify rotational cadence vs. engine/brake sound sync. |
| **11** | `20:50`–`22:18` | Ending Credits (`ED`) | Rapid mirror reflections (`21:11`–`21:26`, including pale/skeletal silhouette ~`21:23`), glass-floor shatter (`21:32`–`21:36`), and neon ribbon bursts (`21:36`–`21:41`). |
| **12** | `23:35.2`–`23:38.2` & `23:54.5`–`23:59.0` | Joyful Tongue-Scar Smile → Car Cut & Final Horn Cutoff | **High priority:** `manifest.csv` missed Lara's wide grin displaying her tongue scar at `23:36`–`23:37` (between `001250` and `001251`); extract 1080p frames to verify suture detail and exact frame sync of M17b harmonic inversion (`23:37.7`) plus final car horn onset (`23:55`) and dead-stop cutoff onto blue `つづく` (`23:58`). |

---

## 9. Synthesis: Formal Craft vs. Production Convention vs. Speculative Intent

- **Observable Formal Construction:** E04 is built on an unusually disciplined **tripartite formal engine**: (1) **extended unscored stretches** (~28% of non-OP/ED narrative runtime, anchored by `U8` [83s], `U11` [56s], `U14` [39s], and `U15` [83s]) that reserve musical cues (`M11`, `M12`, `M14`, `M15`, `M16`, `M17`) for genuine focalization and state changes; (2) **exact architectural camera-angle rhymes** (rooftop noon vs. crimson dusk; lakeside bench midday vs. sunset; rearview eye vs. wing-mirror surveillance) that visualize emotional transformation through lighting, weather, and score inversion rather than exposition; and (3) **dense reflective/optical framing** (10+ distinct mirror, glass, water, and black-screen reflections across main narrative alone) coupled with paired chromatic 8-pointed starlight stingers (`13:07` heartbeat vs. `18:15` chime).
- **Production Convention:** Static long holds during dialogue (`00:27`, `10:48`, `13:51`, `15:03`), environmental still-life cutaways (`09:17`–`09:24`, `16:39`, `19:47`), standard OP/ED bank footage, and rear-bench withheld-face framing (`12:34`) all align with economical TV anime cel/layout management—yet here they are tightly integrated with audio design (jump-rope rhythm, wind silence, lighting progression) so limitation reinforces mood rather than feeling inert.
- **Speculative Directorial Intent (Explicitly Provisional):** While on-screen credits name `絵コンテ 小出卓史` / `演出 小池裕樹` (`20:51`), attributing conscious thematic symbolism to specific micro-choices—such as the rooftop cross outside Lara's window during Grace's warning (`03:43`), the continued visibility of Lara's tongue suture scar during her ecstatic final grin (`23:36`), or the wall clock's literal `~9:02` reading during an afternoon TV binge (`13:31`, potentially an illustration artifact vs. deliberate time-skip)—remains interpretive/provisional pending cross-episode verification.
