---
title: "ROAD TO THE TOP — Blind Source-First AV Verification Freeze Receipt (Act I)"
artifact_id: UM_RTTT_RECEIPT_BLIND_FREEZE_ACT1
artifact_type: verification_receipt
receipt_id: RTTT-RECON-BF-ACT1
series: uma-musume
installment: road-to-the-top
generation: V1
status: supporting_receipt
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
source_unit: RTTT_FILM_BD
source_id: UM-RTTT-2024-FILM-BD-W01
source_sha256: 6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f
original_freeze_sha256: 09aaead9f805dea367385c25252e7a5eceaedfc335a4471193430c9742d3675a
original_freeze_bytes: 74974
created: 2026-12-04
---
# Blind Audiovisual Source Verification Freeze — Act I (`UM-RTTT-2024-FILM-BD-W01`)

- **Verifier**: `blind_av_verifier_act1` (strictly blind, primary-source only)
- **Verified Range**: Act I `[0, 2954000)` ms (`00:00:00.000`–`00:49:14.000`)
- **Primary Source**: `<LOCAL_SOURCE_WITNESS: UM-RTTT-2024-FILM-BD-W01.mkv>` (Stream 0 10-bit HEVC 1080p, Stream 1 Japanese FLAC audio, Stream 2 native Blu-ray PGS subtitles)
- **Extraction Method**: Zero-shift `-copyts` true-PTS extraction via `zero_shift_extract.py` (`clip`, `strip` 1–23.976 fps + `meta.json`, `pgs` / `pgs_range` native 1920x1080 bitmap overlays). All timestamps below are true source PTS (`HH:MM:SS.mmm` / seconds).

---

## Mandatory Step 1 — Verified Capability Profile (`reconcil_av_probe.mp4`)

Direct inspection via `read_file` on `<LOCAL_SYNTHETIC_PROBE: reconcil_av_probe.mp4>` verified continuous synchronized audio and 1 fps video frame sampling on MP4 playback:
- **Burned-in Timestamps & Color Transitions**:
  - `00:00`–`00:01`: Solid **RED** screen, white text `RED 00:00:00.458` (`00:00`) and `RED 00:00:01.458` (`00:01`).
  - `00:02`–`00:03`: Hard cut at `00:02` to solid **GREEN** screen, black text `GREEN 00:00:00.458` (`00:02`) and `GREEN 00:00:01.458` (`00:03`).
  - `00:04`–`00:05`: Hard cut at `00:04` to solid **BLUE** screen, white text `BLUE 00:00:00.458` (`00:04`) and `BLUE 00:00:01.458` (`00:05`).
- **Audio Tone Frequencies & Transitions**:
  - `[00:00, 00:02)` (RED): Steady pure low sine tone (~440 Hz, A4).
  - `[00:02, 00:04)` (GREEN): Clean step transition precisely at `00:02.0` to higher pure sine tone (~660 Hz, E5, a perfect fifth above).
  - `[00:04, 00:06)` (BLUE): Clean step transition precisely at `00:04.0` to highest pure sine tone (~880 Hz, A5, an octave above).
- **Operational Implication**: MP4 clips provide continuous full-fidelity audio + 1 fps visual preview; all sub-second visual timings, rapid cuts, micro-acting, bib text, and fine details below were verified via `strip` (2–23.976 fps) + native 1920x1080 PNG frames and native PGS bitmaps.

---

## B01 — Prologue, Opening Race & Opening Theme (`[57.0, 244.0]` s)

### 1. Harbor/Statue Opening End -> First Rain-Track Shot (`[57.0, 67.0]` s)
- Verified on 23.976 fps native strip (`b01/exact_cut_24fps`):
  - The harbor/carrot-torch statue fades/washes smoothly into blinding white from `00:01:03.750` onward, reaching solid pure white at **`00:01:04.690`** (`64.690 s`) and holding pure white through **`00:01:05.566`** (`65.566 s`).
  - **Exact PTS of first rain-track shot**: **`00:01:05.607`** (`65.607 s`) — hard cut from white to low-angle turf shot with mud/turf kicking up under runners' shoes in the rain.

### 2. Opening Race (`[62.0, 148.0]` s) — Runners, Bibs, Popularity Ranks, Bib `#4`, Finish Order & Graphics
- **Race Identity**: Named in audio & PGS (`00:01:14.500`) as **`弥生賞`** (Yayoi Sho); track turf/rail signage reads **`NAKAYAMA`**.
- **Runners, Bib Numbers, Names & Market-Popularity Ranks**:
  - **`#12` — `ナリタトップロード` (Narita Top Road)**: Maroon bib `#12` with `ナリタトップロード` printed below numeral (front & back); named repeatedly in commentary audio & PGS (`ナリタトップロード`). **No market-popularity rank** stated or shown for her in this race.
  - **`#6` — `アドマイヤベガ` (Admire Vega)**: Maroon bib `#6` with `アドマイヤベガ` printed below numeral; named in commentary audio & PGS (`00:01:42.000`): **`ようやく追い込んで来た 1番人気アドマイヤベガ`** (**1st favorite / `1番人気`** — the ONLY market-popularity rank stated or displayed in the opening race).
  - **Audio/PGS leader name (`00:01:07.200`–`00:01:08.400`)**: Commentator audio & PGS verbatim: `(実況) さあ 先頭に立ちましたのは / アベックブレイズですが / その差が 徐々に縮まってまいりました`. **No bib number** is stated for `アベックブレイズ` in audio/PGS.
  - **Bib `#4` Verification (`00:01:18.000`–`00:01:21.000`, native 1080p `b01/bibs_strip/f_0001.png` & `f_0004.png`)**:
    - The pink-haired runner leading on the inside rail wears maroon bib **`#4`** with crisp white katakana printed directly below `4`: **`アベックドリーム`** (*Avec Dream*).
    - **`アベックドリーム` is NEVER spoken in audio or printed in PGS**, whereas the commentator audio & PGS name **`アベックブレイズ`** (*Avec Blaze*) ten seconds earlier (`00:01:07.500`–`00:01:08.400`) during the earlier corner shot (where visible runners wear bibs `#5` and `#11`). Thus bib `#4`'s on-screen bib name (`アベックドリーム`) does **not** appear in audio or PGS, and differs from the spoken/PGS name `アベックブレイズ`.
  - **Other Visually Legible Bib Numerals (native 1080p, unnamed in audio/PGS)**:
    - **`#5`** (visible at `00:01:07.200` and `00:01:18.750` on the rail behind `#4`), **`#11`** (visible at `00:01:07.200`), **`#8`** (dark-violet-haired runner beside `#12` at `00:01:23.500`–`00:01:24.750`, tiny katakana below `8` too low-contrast/small to read cleanly -> `NOT_VISIBLE_OR_UNREADABLE`).
- **Exact Crossing Order & Visual Spacing at the Wire (`[117.0, 125.0]` s, 6 fps `b01/wire_strip` + native 1080p `f_0026.png` & `f_0027.png`)**:
  - Close-up crossing (`00:02:00.167`–`00:02:01.000`): `#12 ナリタトップロード` crosses the blue `NAKAYAMA` wire ahead of `#6 アドマイヤベガ`.
  - Wide side-on wire shot (`00:02:01.167`, `f_0026.png`):
    1. **1st**: **`#12` Narita Top Road** (blond hair, brown shorts), crossing the center green wire line.
    2. **2nd**: **`#6` Admire Vega** (dark brown hair, navy shorts/tights), trailing by roughly **~0.5–0.75 length** (her head/chest directly behind Top Road's hip/tail).
    3. **3rd**: **Unnamed long burgundy-ponytail runner** (pink shorts, dark leggings, maroon bib), trailing roughly **~1.5–2 lengths behind `#6` Admire Vega** (~2–2.5 lengths behind `#12`).
    4. **4th**: **Pink-haired `#4` (`アベックドリーム`)**, trailing another ~1–1.5 lengths behind 3rd place (`f_0027.png`).
- **Official Result Board / Distance / Going Grade**: **NONE** appears anywhere in `[62.0, 148.0]`. In the wide aerial shot (`00:02:04.167`–`00:02:09.000`, `f_0045.png`), the green infield board displays only the static `URA / Umamusume Racing Association` emblem; no result board, race distance, or track going grade graphic is shown or spoken.

### 3. Rain/Crowd Audio During Focus Shift & Pre-OP Pause (`[135.0, 149.0]` s)
- Across `00:02:15.0`–`00:02:23.0` (`135.0–143.0 s`), cheering spectator voices (`頑張ったな！`, `かっこいいぞトップロード！`), applause, and rain accompany Narita Top Road waving and laughing breathlessly (`ふふっ ふははっ`).
- At the visual focus shift to foreground-blurred Top Road and background-focused Admire Vega (`~00:02:23.0`–`00:02:27.9` / `143.0–147.9 s`): **crowd cheering and applause drop away rapidly into near-total absence (~144–145 s)**, leaving **only heavy foregrounded rainfall patter and Admire Vega's three audible heavy panting breaths** (paired with visible white vapor exhalations in close-up `145.0–147.9 s`).
- **Pre-OP Audible Pause**: **YES**. Rain and Admire Vega's final exhale cut off cleanly around **`00:02:27.8`–`00:02:27.9`** (`147.8–147.9 s`), followed by a brief dark cut frame (`00:02:28.000`) and a **distinct ~0.4–0.5 s audible pause/silence gap** before the opening song's brass fanfare bursts in at **`~00:02:28.3`–`00:02:28.4`** (`148.3–148.4 s`) as the orange-tinted aerial racetrack fades up (`00:02:28.083`–`00:02:28.333`).

### 4. Opening Song (`[148.0, 244.0]` s) — `Glorious Moment!`
- **(a) Vocal Structure & Audible Character Voice Timbre (phrase-by-phrase)**:
  - `148.3–154.5 s`: Brass/rock instrumental fanfare intro (no vocals).
  - `154.5–166.5 s` (Opening hook — `走り出した瞳が目指すのは 一度しかない "Glorious 1-One- Moment" 勝利でしか掴めない奇跡`): **3-voice unison/harmony chorus** throughout (full layered ensemble across cuts of all three, Opera O, Admire Vega, and Top Road).
  - `166.5–175.5 s`: Electric guitar instrumental break over title logo (`ウマ娘 プリティーダービー ROAD TO THE TOP`).
  - **Verse 1 (Solo alternation -> 3-voice unison)**:
    - `175.5–177.5 s` (`同じ時を彩って`): **Solo — Narita Top Road** (bright, earnest, clear soprano timbre; visual: Top Road tying shoes).
    - `177.5–179.5 s` (`輝きたちが`): **Solo — Admire Vega** (cooler, calmer, slightly deeper focused timbre; visual: Admire Vega resting).
    - `179.5–181.0 s` (`自分を見てるから`): **Solo — T.M. Opera O** (vibrant, resonant, theatrical timbre; visual: Opera O posing).
    - `181.0–185.0 s` (`限界なんて決められない 運命がライバル`): **3-voice unison/harmony** (all three running side-by-side).
  - **Pre-chorus / Bridge (Backing English calls + solo alternation -> 3-voice build)**:
    - `185.2–186.2 s`: Ensemble backing call `(Believe "Dream")`.
    - `186.2–189.8 s` (`憧れはもう挑戦になったんだ`): **Solo — Narita Top Road** (earnest bright soprano; visual: Top Road at Tracen gate).
    - `190.2–191.2 s`: Ensemble backing call `(Believe "Pride")`.
    - `191.2–194.8 s` (`舞台に立つんだって強い感情`): **Solo — T.M. Opera O** (bold resonant vibrato; visual: Opera O cape/mirror).
    - `195.0–196.0 s`: Ensemble backing call `(Believe "Yell")`.
    - `196.0–199.5 s` (`応えたい気持ちも抱きしめ`): **Solo — Admire Vega** (gentle, poignant, cool timbre; visual: Admire Vega over glowing water/stars).
    - `199.5–207.5 s` (`いま未来へゲートが開いてく レースが始まってく`): **3-voice unison building into harmony** across all three walking into the light.
  - **Chorus (`207.8–232.5 s`)**:
    - `207.8–213.5 s` (`一斉、ターフに吹く風に変わる 胸の奥の熱い想いは`): **Full 3-voice unison/harmony**.
    - `213.5–217.5 s` (`誰にも譲れはしないから`): **3-voice unison/ensemble** (Top Road's bright voice slightly prominent on top, with audible multi-voice doubling).
    - `218.0–223.5 s` (`駆け抜けてく速度は 私たちの叫びなんだ`): **Full 3-voice unison/harmony**.
    - `223.5–227.5 s` (`競い合うほどに響いてく (Running to the top!!)`): **Full 3-voice unison/harmony** + unison English call `(Running to the top!!)`.
    - `227.5–232.5 s` (`栄光という ゴールへと向かう軌跡`): **Full 3-voice unison/harmony** soaring into instrumental guitar/brass outro (`232.5–237.5 s`).
- **(b) Verbatim Onscreen Opening Song & Music Credits**:
  - At `00:03:15.0`–`00:03:16.5` (native 1080p):
    - `音響監督　金崎貴臣`
    - `音楽プロデューサー　内田哲也`
  - At `00:03:17.5`–`00:03:19.5` (native 1080p `b01/op_pgs/pgs_018_199.000.png`):
    ```
    オープニング主題歌
    「Glorious Moment!」
    作詞：松井洋平
    作曲・編曲：三好啓太
    歌
    ナリタトップロード (CV.中村カンナ)
    アドマイヤベガ (CV.咲々木 瞳)
    テイエムオペラオー (CV.徳井青空)
    ```
- **(c) Native PGS Lyrics vs. Sung Audio Mismatch Check**:
  - **No substantive wording mismatch found** across all PGS lyric frames (`b01/op_pgs`, `op_pgs_glorious`, `op_pgs_believe`, `op_pgs_chorus`, `pgs_dream`).
  - Notable exact PGS orthographies confirmed against audio:
    - `00:02:40.800`–`00:02:41.600`: PGS renders **`♪ "Glorious 1-One- Moment"`**; audio sings `"Glorious One Moment"` (stylized numeral-word pairing, matches pronunciation).
    - All parenthesized English calls are present in PGS and match audio: `♪ (Believe "Dream")` (`00:03:05.4`–`00:03:05.7`), `♪ (Believe "Pride")` (`00:03:10.5`), `♪ (Believe "Yell")` (`00:03:15.0`), `(Running to the top!!)` (`00:03:45.5`–`00:03:47.5`).
    - Exact kanji verified in PGS matching audio: `♪ 応えたい気持ちも抱きしめ` (*kotaetai*, not *kanaetai*), `♪ 一斉、ターフに吹く風に変わる`, `♪ 栄光という ゴールへと向かう軌跡` (*kiseki* = trajectory/track, contrasting with `奇跡` miracle at `00:02:43.0`–`00:02:46.0`).
- **(d) Exact Song Offset & Ambient Transition (`[237.0, 244.0]` s, `b01/op_offset_strip`)**:
  - Final rock/brass chord strikes around `00:03:56.0` (`236.0 s`) and rings out to complete silence right at **`00:03:57.500`** (`237.500 s`), synchronized with the hard cut from smiling Top Road (`00:03:57.250`) to black (`00:03:57.500`–`00:03:57.750`).
  - At **`00:03:58.000`** (`238.000 s`), the aerial dawn shot of Tracen Academy fades in from black accompanied by **dawn birdsong (chirping birds) and light morning breeze** (`238.0–242.75 s`), before hard-cutting at **`00:04:03.000`** (`243.000 s`) to Top Road's legs running on turf with rhythmic footfalls and panting.

---

## B02 — Dawn Practice, Corridor Meeting & Post-Meeting Gesture (`[242.0, 517.0]` s)

### 1. Dawn Practice Fall Check (`[242.0, 290.0]` s) & Washbasin Care (`[383.0, 412.0]` s)
- **Dawn Practice (`[242.0, 290.0]` s, `b02/fall_overview` + 6 fps `b02/stumble_strip` + `b02/after_okita.mp4`)**:
  - **No on-screen ground fall occurs** during `[242.0, 290.0]` (or `[326.0, 383.0]`). At `00:04:09.000`–`00:04:11.333` (`249.000–251.333 s`), Top Road loses balance turning wide around the orange cones, flails her arms (`00:04:10.500`), pitches slightly forward (`00:04:10.667`–`00:04:10.833`), and regains her footing upright skidding to a halt (`00:04:11.500`–`00:04:12.333`).
- **Exact Side & Anatomical Part of Abrasion (`[383.0, 412.0]` s, native 1080p `b02/wash_strip/f_0012.png`, `f_0031.png` & `b02/yayoi_pgs/pgs_014_469.500.png`)**:
  - **Exact Side**: **LEFT leg**.
  - **Exact Anatomical Part**: **Anterior / front-lateral surface of her LEFT THIGH** (specifically the exposed mid-to-upper-lower thigh skin directly **above the white top stripe of her left navy thigh-high sock** and directly **below the hem of her pleated purple uniform skirt** — **NOT** her knee or shin).
  - Verified across three separate shots: (i) front view in classroom (`00:06:28.000`–`00:06:29.500`, `f_0012.png`, green chalkboard to her left confirming front orientation, red scratch/scrape on viewer's right = her **left thigh**), (ii) washbasin rinsing (`00:06:36.0`–`00:06:36.5`) and application of a large rounded-rectangle tan adhesive dressing with white center gauze pad (`00:06:37.5`–`00:06:38.5`, `f_0031.png`, positioned squarely between skirt hem and left thigh-high sock rim), and (iii) front-view corridor shot (`00:07:49.5`–`00:07:51.0`) showing the same tan bandage on her **left front thigh**.

### 2. Cap-Wearing Trainer's Hand Gesture (`[315.0, 326.0]` s, `b02/cap_strip` + native 1080p `f_0022.png`)
- **Exact PTS**: Gesture begins at **`00:05:19.750`** (`319.750 s`, head bows & eyes close), hands reach full position at **`00:05:20.250`** (`320.250 s`), holds through **`00:05:22.250`** (`322.250 s`, ~2.0 s hold), and releases/adjusts at **`00:05:22.500`–`00:05:22.750`** (`322.500–322.750 s`).
- **Exact Hand/Cap/Face Posture (`f_0022.png`)**:
  - His **LEFT hand** reaches behind/atop the **back-left crown** of his olive-grey flat cap, tipping the cap forward so the front brim shades his brow/eyes.
  - His **RIGHT hand** (fingers loosely curled, knuckles facing outward) presses directly **underneath the front brim against his right eye / bridge of nose** (rubbing/shielding his eye beneath the lowered brim — he is not pinching the brim with his right hand).
  - At `00:05:22.500`, his right hand drops away while his **left hand slides forward to the front-left edge of the brim** to lift/readjust the cap back up as he turns right.

### 3. Corridor Flashback Race Clip (`[450.0, 460.0]` s, `b02/corridor_fb_strip`)
- **Exact `[start, end)` PTS**: Fades in from white at **`00:07:31.250`** (`451.250 s`, fully opaque by `00:07:31.500`) and hard-cuts at **`00:07:37.250`** (`457.250 s`, last race frame `00:07:37.000`; duration ~6.0 s) to Top Road watching from the stands.
- **Runner(s) & Bib Color/Number**: **Admire Vega** leading a pack of 7+ runners on sunny green turf; she wears a **GREEN bib `#4`** (with `アドマイヤベガ` printed below `4`). Trailing runners wear green and maroon bibs.
- **Race Name / Grade**: **No proper race name and no specific grade numeral (G1/G2/G3)** are shown or stated. Top Road's spoken + PGS narration states only: `いつも1番人気を背負って / 初重賞の時も 当然のように勝利して` ("first graded race").
- **Depicted Outcome**: Admire Vega pulls decisively clear of the chasing field in first place (implied victory; no finish wire is shown in the clip).

### 4. PGS + Audio Check (`[464.0, 471.0]` s) — `弥生賞は 目いっぱい...`
- Verified on native 1080p PGS bitmap (`b02/yayoi_pgs/pgs_013_468.000.png`) AND Stream 1 audio (`b02/corridor_talk.mp4` `00:18.5`–`00:20.0`):
  - **Verbatim PGS**: **`弥生賞は 目いっぱい走れました`**
  - **Verbatim Audio**: **`やよいしょうは めいっぱい はしれました`**
  - **Exact kana between `走` and `ました`**: **`れ`** (potential form `走れました`, **100% match** in both PGS and audio; NOT `り`/`走りました`).

### 5. High-Density 6 fps Corridor Handshake (`[476.0, 491.0]` s, `b02/handshake_strip` + native 1080p `f_0037.png`, `f_0040.png`, `f_0043.png`)
- **Who extends first**: **Narita Top Road** (screen-right) extends her open **right hand** first (already outstretched palm-up/open from `00:07:51.0` onward, held waiting across `00:07:56.333`–`00:08:00.167`).
- **Dark-haired runner's (Admire Vega's) hand motion before contact**:
  - `00:08:00.000`–`00:08:01.500`: Admire Vega (screen-left) slowly lifts her **right hand**, reaching hesitantly forward with fingers loosely splayed/curled downward (`00:08:00.333`–`00:08:01.333`) until just centimeters from Top Road's fingertips (`00:08:01.500`).
  - `00:08:01.667`–`00:08:02.333` (`f_0037.png`): Admire Vega **hesitates, curls/clenches her right fingers inward into a tight downward-hooked fist, and draws her hand slightly back** away from Top Road's open palm.
- **Who closes / initiates physical contact**: **NARITA TOP ROAD** initiates physical contact — moving her open right hand leftward across the gap (`00:08:02.333` -> `00:08:02.500`, `f_0040.png`) so her outstretched fingers slide under and wrap around Admire Vega's still-curled fist!
- **Postures during contact (`00:08:02.500`–`00:08:10.000`)**:
  - **Exact contact start PTS**: **`00:08:02.500`** (`482.500 s`, `f_0040.png`: Top Road's fingertips touch/slide under Admire Vega's curled knuckles).
  - `00:08:02.667`–`00:08:03.167` (`f_0043.png`): Top Road's four fingers firmly clasp underneath Admire Vega's palm/wrist while Admire Vega gasps softly (`あっ`) and her clenched fingers tentatively uncurl/drape loosely over Top Road's hand (pinky/ring hanging briefly open before settling gently around Top Road's hand across `00:08:03.333`–`00:08:04.167`).
  - `00:08:04.333`–`00:08:10.000`: Wide shot of both standing face-to-face holding right hands as the school chime rings (`~485.0 s`).
  - **Exact contact end PTS**: **`00:08:10.167`** (`490.167 s` — hands still clasped at `00:08:10.000`, break apart/pull back at `00:08:10.167`, completely separated at their sides by `00:08:10.333`; total contact duration **`~7.67 s`**).

### 6. Post-Departure Gesture & BGM Cue (`[495.0, 517.0]` s, `b02/handshake_post.mp4` + `b02/post_gesture_strip`)
- **Dark-haired runner's (Admire Vega's) exact gestures**:
  - `00:08:19.000`–`00:08:21.500`: Raises her **right hand** palm-up in front of her chest/midriff and gazes down at it.
  - `00:08:22.000`–`00:08:23.000`: Squeezes her eyes tightly shut, curls her right fingers, and pulls her right hand up to her chest.
  - `00:08:23.500`–`00:08:25.500`: Close-up — her **right hand tightly grasps and crumples the center of her white sailor-collar chest ribbon (gripping right over the white knot and golden-orange oval brooch)** into a clenched fist pressed against her chest.
  - `00:08:26.000`–`00:08:31.500`: Extreme eye close-up showing fierce resolve (`負けないから… あの子にも、誰にも。だから見ていてね… お姉ちゃんのこと`), closing her eyes at `00:08:30.500`; by the wide shot (`00:08:32.000`–`00:08:36.000`) her arm hangs lowered at her side before the hard cut at `00:08:36.500`.
- **Background Music Cue**:
  - **Onset PTS**: **`~00:08:17.5`–`00:08:18.0`** (`~497.5–498.0 s`, after the earlier handshake strings fade out during the school bell and Top Road's receding footsteps echo alone across `493–497 s`).
  - **Instrumentation**: Sparse, delicate **solo acoustic piano** (soft reverberant high/mid single notes) joined around `~504–506 s` by quiet, warm **sustained muted strings/cello pad**.
  - **Mode & Melodic Contour**: **Minor / wistful-melancholic modal** — begins with a fragile, slow, measured **descending/sighing piano motif** over quiet low pedal sustain, deepening subtly with low strings during her ribbon-clutch vow before tapering cleanly to offset at **`~00:08:36.2`–`00:08:36.5`** (`~516.2–516.5 s`) at the cut to the laptop screen.

---

## B03 — Youth Dirt Race, T.M. Opera O Intro, Dark Bedroom, Training, Flashbacks & Cafeteria (`[572.0, 985.0]` s)

### 1. Youth Dirt Track (`[572.9, 621.3]` s, `b03/youth_dirt.mp4`, `youth_dirt_strip`, `dirt_start_strip`, `dirt_end_strip`)
- **Overhead Arch Verbatim Text (`00:09:44.0`–`00:09:46.0`)**: Pink-and-white horseshoe arch over the finish/gate post reads:
  - Left side: **`ちびっこクラブ`**
  - Top center: three red/pink five-pointed stars (`★★★`)
  - Right side: **`交流大会`**
- **Exact Race Start/End PTS**: Sunset track fades to black at `00:10:00.833`–`00:10:01.000`; daylight dirt race **starts at `00:10:01.167`** (`601.167 s`) and **ends at `00:10:21.333`** (`621.333 s`, last race frame `00:10:21.167`; duration **`~20.17 s`**).
- **Approximate Runner Count**: **4 runners** visible running together on the dirt track in matching maroon-and-white tracksuits (front view `00:10:03`–`00:10:04` shows 4 runners; side homestretch `00:10:12`–`00:10:14` shows 4 runners).
- **Finish Outcome & Post-Finish Gesture**: Young Narita Top Road surges decisively ahead by several lengths and wins (`ナリタトップロード ゴールイン！ 勝ったのはナリタトップロードです！`). Immediately post-finish (`00:10:19.000`–`00:10:21.167`), she beams joyfully, panting, **raising her right arm high overhead and waving it excitedly side-to-side**.

### 2. Media/Broadcast Introduction (`[709.5, 750.0]` s, `b03/opera_intro.mp4`, `opera_intro_strip` + native 1080p `f_0022.png`, `f_0030.png`, `f_0031.png` + `opera_intro_pgs`)
- **Proper Race Title Check**:
  - **Printed visually on magazine cover (`00:12:00.000`–`00:12:01.500`, native 1080p `f_0022.png`)**: **YES!** On the bottom-right of the right magazine (`週刊トゥインクル`), bold pink/white-outlined cover text explicitly prints **`毎日杯の行方は!?`** (alongside `皐月賞`, `弥生賞制覇へのストーリー`, `春のGⅠ!! まるごと予想!`, `重賞レース データで振り返り`; left magazine `ウマ娘BOOK` prints `皐月賞に向けて、熱戦の予感!!`, `頂点を狙うウ…`, `人気のアドマイ…`).
  - **Spoken / PGS commentary (`00:12:03.0`–`00:12:23.5`)**: **NO proper title is spoken or captioned for the race T.M. Opera O just won** (only **`重賞初制覇`** — first graded stakes victory — is stated; the commentator does speak the upcoming proper race title **`日本ダービー`** with PGS furigana `にっぽん` at `00:12:19.500`: `次走は日本ダービーでしょうか`).
- **Visible Venue/Race-Number Chyron (`00:12:03.0`–`00:12:04.5`, `f_0029.png`–`f_0031.png`)**:
  - **No broadcast race-number chyron** appears on the `TAKEYA` outdoor screen. The green sign visible along the top of the screen feed is the physical infield racetrack sign passing in the camera pan, reading verbatim **`URA 阪神レース場`** (with `...ng Association` green board behind it in `f_0031.png`).
- **Bib Number**: T.M. Opera O wears **GREEN bib `#1`** with **`テイエムオペラオー`** printed below `1` (`00:12:19.5`–`00:12:29.8`).
- **Verbatim Spoken Winning Margin & Consecutive/Graded-Win Wording (Audio + PGS)**:
  - `00:12:07.500`–`00:12:09.500`: **`先頭はテイエムオペラオー 3バ身から4バ身のリード`** (audio: *san-bashin kara yon-bashin no rīdo*; PGS spells `バ身` with katakana `バ`).
  - `00:12:11.500`–`00:12:13.500`: **`見事 3連勝で 重賞初制覇です！`** (spoken & PGS verbatim: "3 consecutive wins" + "first graded-race victory").
  - `00:12:15.500`–`00:12:17.500`: `(解説) ハードな ローテーションの中 / すばらしい結果ですね`.

### 3. Eyecatch #1 & Dark Bedroom (`[743.0, 779.0]` s, `b03/eyecatch_bedroom.mp4`, `eyecatch1_strip`, `bedroom_strip` + native 1080p `eyecatch1_strip/f_0010.png` & `bedroom_strip/f_0032.png`)
- **(a) Eyecatch #1 Footwear Card (`[749.0, 754.0]` s)**:
  - **YES — LETTERBOXED** (black horizontal bars top and bottom, with the `ウマ娘 プリティーダービー ROAD TO THE TOP` logo overlapping the bottom-right black bar).
  - **Exact PTS**: **`00:12:30.000`** (`750.000 s`) through **`00:12:32.833`** (`752.833 s`; hard-cuts to night dorm exterior at **`00:12:33.000`** / `753.000 s`; exact duration **`3.000 s`**).
  - **Footwear Visual Details (`f_0010.png`)**: Pair of **purple mid-calf heeled boots** resting on sunlit beige woven tatami/flooring — dark purple chunky heels and soles edged with **gold trim**, a **gold horseshoe/U-shaped sole accent** visible on the tilted left-rear outsole, and a **greyish-white & purple ruffled ribbon bow with an oval lavender/blue gem brooch** attached at the upper side of the rear boot.
- **(b) Dark Bedroom (`[752.0, 779.0]` s)**:
  - **Dream/Flashback Imagery Visually Shown**: **NONE** (`0` frames of dream/flashback imagery).
  - **Every Visual Cut**:
    1. `00:12:33.000`–`00:12:35.000` (`753.0–755.0 s`): Exterior night shot of Tracen Academy dorms under dark-blue starry sky with clouds.
    2. `00:12:35.500`–`00:12:37.500` (`755.5–757.5 s`): Extreme close-up of T.M. Opera O's **closed left eye** with furrowed brow and glistening **sweat droplets** on her forehead/eyelid/cheek; eye **snaps wide open** at `00:12:36.500`.
    3. `00:12:38.000`–`00:12:41.000` (`758.0–761.0 s`): Medium shot in dark blue-lit bedroom — wearing navy-blue gold-trimmed pajamas, Opera O **pushes herself abruptly upright from lying down in bed into a seated posture** (`00:12:38.0`–`00:12:40.0`), clutching the mattress/blanket as blankets slide off.
    4. `00:12:41.500`–`00:12:44.500` (`761.5–764.5 s`): Close-up of Opera O sitting upright, **multiple sweat droplets** beading/running down her forehead, temples, and cheeks, wide startled eyes gradually narrowing/focusing as she turns her gaze right/down toward the bedside table (`00:12:44.0`–`00:12:44.5`).
    5. `00:12:45.000`–`00:12:48.500` (`765.0–768.5 s`): Over-the-shoulder shot past Opera O's hair onto the bedside desk (`f_0032.png`):
       - **Bedside Clock**: Analog twin-bell alarm clock with both hands pointing near **`2` (~2:10 AM)** (hour hand just past `2`, minute hand on/near `2`).
       - **Desktop 3-Panel Spiral Calendar (left to right: `4 April`, `2 February`, `3 March`)**: ALL FOUR circled dates clearly visible (also confirmed in close-up at `00:14:49.5`, `b03/cal_trophy_strip/f_0005.png`):
         - `4 April`: **Sunday `18`** circled in red.
         - `2 February`: **Saturday `6`** and **Saturday `27`** circled in red.
         - `3 March`: **Sunday `28`** circled in red.
    6. `00:12:49.000`–`00:12:51.500` (`769.0–771.5 s`): White-out flash (`00:12:49.0`) dissolving into sunny aerial track with text **`2ヶ月前`** (`00:12:50.5` onward), then trackside bench (`00:12:52.0`–`00:12:58.5`).
  - **Every Audible Sound (`753.0–769.0 s`)**:
    - `753.0–755.5 s`: Quiet nocturnal stillness / very faint night room tone (no music).
    - `755.5–757.5 s`: Sharp startled grunt/gasp (`うっ… んっ… はぁっ…`) as her eye snaps open.
    - `758.0–760.5 s`: Crisp fabric/blanket rustling as she bolts upright + heavy hurried exhale (`はぁっ`).
    - `761.0–764.5 s`: Rapid, shallow distressed panting (`はぁ… はぁ… ふぅ…`) slowing to a steadier breath + small resolute vocal click/murmur (`んっ`) as her brow hardens.
    - `765.0–768.5 s`: **Quiet room stillness with steady, distinct analog clock ticking (`tick… tick… tick…`)**; **no background music** at all during the bedroom scene; bright morning birdsong enters on the white transition into `2ヶ月前` (`~769.5 s`).

### 4. `2ヶ月前` Training Scene (`[778.0, 813.0]` s, `b03/training_2m.mp4` & `training_2m_pgs`)
- **Is an injury comeback explicitly shown AND stated?** **YES — BOTH VISUALLY AND VERBATIM IN AUDIO & PGS!**
  - **Visual (immediately preceding at `772.0–776.5 s`, `b03/bedroom_strip` `#41`–`#50`)**: T.M. Opera O sits on the blue trackside bench **unwrapping a long white bandage/athletic wrap off her left lower leg/ankle**, rolls it up, drops her red tracksuit pant leg over it, and tests/flexes her left foot on the turf (`うん、いいね`).
  - **Verbatim PGS & Stream 1 Audio Lines (`[778.0, 813.0]` s)**:
    - `00:13:08.000`: `(メイショウドトウ) す す… すごいです〜`
    - **`00:13:10.000`: `(メイショウドトウ) おケガが治ったばかりなのに`** ("Even though your injury just healed!" — explicitly states prior injury recovery in both audio & PGS!)
    - `00:13:12.000`–`00:13:14.000`: `こ… このタイム / 見てください！` (stopwatch reads `LAP-000` / `00:00'00"00`)
    - `00:13:18.000`–`00:13:20.000`: (T.M. Opera O) `アッハハハ / ついに 光の速さにまで達したようだね`
    - `00:13:22.000`–`00:13:24.000`: `(メイショウドトウ) あっ すみません / 押すボタン 間違えました`
    - **`00:13:26.000`–`00:13:28.000`**: (T.M. Opera O, after `いいんだドトウ`) **`君のおかげで あしたの未勝利戦は 勝てる気がするよ`** (explicitly names upcoming maiden race `未勝利戦`!)
    - **`00:13:30.000`–`00:13:32.000`**: **`あした勝って 次も その次も勝って`** (followed at `~813 s` by **`必ず間に合わせてみせる`**).

### 5. Flashback Race Clips (`[828.0, 845.0]` s, `b03/fb_races_strip` + 23.976 fps `b03/darkbib_24fps`)
- **Distinct Race Clip Count**: **TWO (2)** distinct race clips.
  1. **Clip 1 (Maiden Dirt Race)**:
     - **Exact `[start, end)` PTS**: White flash fade-in `00:13:49.500`–`00:13:50.250` -> sunlit stadium stands `00:13:50.000`–`00:13:51.750` -> dirt race finish shot **`00:13:52.000`–`00:13:56.000`** (`832.0–836.0 s`) -> white flash `00:13:56.250` -> cheering stands with Meisho Doto `00:13:56.500`–`00:13:58.797`.
     - **Track Surface**: **Dirt** (brown sand track).
     - **Venue Post / Race Name / Grade**: Plain striped finish post; **no venue text, race name, or grade** shown or spoken (commentator: `テイエムオペラオー、テイエムオペラオーが勝ちました！`).
     - **T.M. Opera O's Bib Color**: **WHITE bib** with black straps/markings (over white shirt and black shorts).
  2. **Clip 2 (Dark-Bib Turf Race — EVERY decoded frame checked at 23.976 fps native 1080p, `b03/darkbib_24fps` frames `#09`–`#103`)**:
     - **Exact `[start, end)` PTS**: First frame **`00:13:58.839`** (`838.839 s`, wide turf shot) -> hard cut to floral finish-wire shot **`00:14:00.340`** (`840.340 s`) -> fades into white from `00:14:02.176` reaching full white at **`00:14:02.718`–`00:14:02.759`** (`842.718–842.759 s`; cuts to grass at `00:14:03.000`).
     - **Track Surface**: **Turf** (green grass, overcast grey sky).
     - **Venue Post / Text**: Floral-arched red/white finish post with vertical text **`HANSHIN`** (`N-S-H-I-N` clearly visible behind Opera O in `f_0062.png`, `f_0078.png`, `f_0083.png`).
     - **Race Name / Grade**: **NONE** shown or spoken (commentator says only `テイエムオペラオー 2連勝です！`).
     - **T.M. Opera O's Bib Color & Numeral Legibility Test (Native 1080p)**:
       - **Bib Color**: **BLACK (dark charcoal-black)** bib with white numeral and white katakana below.
       - **Numeral Legibility**: **100% CRISPLY LEGIBLE AS `#13`!!** On native 1080p frame **`f_0014.png` (`00:13:59.047` / `839.047 s`)** (and adjacent frames `#09`–`#18`), the white numeral **`13`** on the front of T.M. Opera O's black chest bib (with `テイエムオペラオー` beneath it) is razor-sharp and completely unobscured! (The trailing blue-grey-haired runner wears black bib **`9`**.) On the back of her black bib in Shot 2 (`f_0062.png` `00:14:01.049`, `f_0078.png` `00:14:01.717`, `f_0083.png` `00:14:01.925`), the same white **`13`** is again clearly visible in 3/4 view.

### 6. Empty Stands & Cafeteria (`[855.0, 985.0]` s, `b03/stands_caf1–3`, `b03/caf_chars_strip`, `b03/leg_strip`, `b03/leg_pgs`)
- **(a) Audio Shift Out of Empty Stands (`881–894 s`)**:
  - As Opera O spreads her arms facing the empty concrete stands (`誰が主役にふさわしい存在なのかをね！`), an **imagined roaring stadium crowd cheer and heroic orchestral swell** surge in (`~883–887 s`) over sunlit white-flare beams.
  - On the dissolve to the dark-blue bedroom calendar + silver trophy (`~888–892 s`), the imagined crowd cheer **rapidly fades/recedes into a low, somber, eerie sustained bass/string drone**, which then **cuts abruptly at `~893 s`** into bustling, bright daytime **cafeteria chatter, laughter, and clinking tableware**.
- **(b) Named Characters, Pre-Speech Looks/Reactions & Oguri Cap's Delivery (`893–950 s`)**:
  - **Named Characters Visible in Cafeteria**: **T.M. Opera O** (entering with tray), **Narita Top Road** (`00:15:03.5`–`00:15:05.5`, native 1080p `f_0005.png`, chatting at a long table with unnamed companions), **Admire Vega** (`00:15:06.0`–`00:15:07.5`, native 1080p `f_0010.png`, sitting in side profile eating an onigiri beside unnamed students), and **Oguri Cap** (`00:15:11.5` onward, sitting alone behind giant food mountains).
  - **Visible Look/Reaction Before Oguri Cap Speaks (`~921 s`)**: **NONE.** Neither Narita Top Road, nor Admire Vega (who keeps her gaze fixed strictly forward/downward at her onigiri), nor any unnamed student/companion directs a look or reaction toward T.M. Opera O before Oguri Cap responds (`00:15:21`).
  - **Oguri Cap's Vocal Delivery**: Initially **muffled and cheek-stuffed** while speaking through a mouth full of food (`ん、うん、かまわない` at `~921 s`, then again after inhaling a mountain of spaghetti: `先日の毎日杯、見させてもらったが、素晴らしい走りだった` at `~932–936 s` — note Oguri Cap explicitly names **`毎日杯`** here and at `~944 s`!). Once she swallows (`~943–950 s`), her voice shifts to a **clean, clear, calm, earnest, unhurried low-mid alto** (`毎日杯は私にとっても思い入れの深いレースだから… 次のレースは決まっているのか？`).
- **(c) Under-Table Leg Cutaway (`[950.0, 966.0]` s, `b03/leg_strip` + native 1080p `f_0018.png` + `b03/leg_pgs`)**:
  - **YES — Under-table cutaway present**: Exact PTS **`00:15:56.500`** (`956.500 s`) through **`00:16:01.500`** (`961.500 s`, cuts back to Opera O's face at `00:16:02.000`; duration **`~5.5 s`**).
  - **Exact Leg/Thigh Visual Details (`f_0018.png`)**: Shows T.M. Opera O's exposed upper thighs between her pleated skirt hem and her dark navy white-striped thigh-high socks — **NO athletic wrap/bandage**, instead **3 distinct flat white/off-white adhesive poultice patches (`湿布`)** directly on bare skin:
    1. **Right upper thigh (anterior/top)**: **1 white adhesive patch** sitting just above the right sock cuff and disappearing under the skirt hem.
    2. **Left upper thigh (anterior/top)**: **1 white adhesive patch** protruding from under the pleated skirt hem.
    3. **Left outer/lateral thigh**: **1 large rectangular white/cream adhesive poultice patch** wrapping the outer thigh directly above the left sock cuff (sunlight illuminating the upper-left cream-toned edge, with a bright white rectangular center/highlight against the cool-shaded lower/right border).
  - **Exact Verbal Cause Stated (PGS + Audio verbatim)**:
    - `00:15:54.0`–`00:15:56.0`: `そのためにボクは 過酷なローテを乗り切ったのだから`
    - `00:15:58.0`: `その代償は小さくなかった`
    - `00:16:00.0`–`00:16:02.0`: `ボクの体は疲労でボロボロさ`
    - Explicitly attributed to **exhaustion/fatigue (`疲労`) from enduring a grueling race schedule (`過酷なローテ`)**.

---

## B04 — Satsuki Sho & Immediate Aftermath (`[1070.0, 1468.0]` s)

### 1. Arrival & Pre-Start (`[1070.0, 1240.0]` s, `b04/pre1–4`, `banner_strip/f_0002.png`, `pgs_1190_1211`)
- **Rain**: Overcast rainstorm starts at `1086–1089 s` with dark clouds and steady rainfall audio; rain continues across exterior crowd/umbrellas, outdoor screens, paddock/track walk, and into the starting gate.
- **Signage / Date / Post Time / Distance / Field Size**:
  - Entrance banner (`00:18:13.000`, native 1080p `f_0002.png`): Top reads **`URA 皐月賞 [GⅠ] 4.18.sun`**; lower reads **`URA 中山レース場 中央門 Center Gate`**. **No post time** is printed or spoken.
  - Distance & Field Size spoken in commentary (`1175–1180 s`): **`中山レース場 芝2000メートル、今年の皐月賞は17名で行われます`** (Turf **2000m**, **17 runners**; starting gate structure displays stalls numbered up to `18`).
- **Tunnel Reverb (`1116–1174 s`)**: Pronounced cavernous concrete tunnel reverb on booted footsteps and T.M. Opera O's booming laugh and monologue, backed by ominous low orchestral tension.
- **PA Commentary (`1226–1230 s`)**: Slightly filtered broadcast/PA audio heard outdoors over `TAKEYA` street screen amid rain/umbrellas.
- **Market-Popularity Ranks**:
  - `1108–1114 s`: **`1番人気アドマイヤベガ`** (1st favorite), **`2番人気のナリタトップロード`** (2nd favorite); analyst adds `人気的にこの2人が抜けていますね`.
  - `1212–1214 s`: Analyst repeats `2番人気ながらすごい歓声です` for Top Road.
- **Commentator Remark on Admire Vega's Pre-Race Condition (`[1190.0, 1205.0]` s, `b04/pgs_1190_1211`)**:
  - `00:19:54.8`–`00:19:56.0`: `(実況) アドマイヤベガ 今 ゲートに収まりました`
  - `00:19:58.4`–`00:19:59.6`: **`(解説) さすが 1番人気 落ち着いていますね`** ("Just as expected of the 1st favorite — she looks calm/composed").
- **Narita Top Road's Gate Number (`1231–1233 s`)**: **Gate `#7`** (yellow stall signs `5`, `6`, `7` clearly visible directly overhead).
- **Gate Acoustics & Start Clang (`1231–1234 s`)**: Music and crowd noise drop abruptly into tense quiet with only soft rainfall inside the stalls (`1231–1232.7 s`), shattered at **`~1233.0 s`** by a sharp mechanical latch click + booming metallic gate **CLANG (`ガシャン！`)** immediately unleashing full crowd roar and race commentary.

### 2. PGS + Audio Check (`[1205.0, 1210.0]` s) — Cheering `委員長` Line
- Verified via native 1080p PGS (`b04/pgs_1190_1211/pgs_015_1206.800.png`) AND focused audio (`b04/iincho_focus.mp4`):
  - **Native PGS Bitmap (`00:20:06.800`)**: **`委員長 行けよ！`** (*iinchō ikeyo!*)
  - **Spoken Japanese Audio (`~1206.5–1207.8 s`)**: **`委員長、いけるよー！`** (*iinchō ikeruyō!* — unmistakable `る` syllable!)
  - **Verdict**: **DIVERGENCE CONFIRMED** — PGS prints imperative `行けよ！` while spoken audio delivers encouraging potential `いけるよー！`.

### 3. Mid-Race Pack Geometry & Admire Vega's Slowdown (`[1260.0, 1346.0]` s, `b04/mid1.mp4` & `mid2.mp4`)
- **Pack Geometry Around Narita Top Road (`1274–1292 s`)**: **BOTH visibly boxed in on the inside rail AND deliberating internally**. Visually she is pinned right against the white inside rail (to her right) with a runner directly in front of her and tightly packed runners (including Admire Vega) immediately outside her left shoulder; spectators yell `あれじゃ動けねぇじゃん！ どうすんだよー！`, and Top Road decides internally `ここは強引に突破して… いえ！ここで脚を使うわけにはいきません！` before eventually tracking outside behind Admire Vega around the 4th corner (`1313–1321 s`).
- **Staging of Admire Vega's Slowdown (`1326–1335 s`)**: Entering the homestretch, Admire Vega strains with shortening stride in heavy rain, then drops visibly backward toward the rear-right of frame as the tracking camera pulls past her (`おっとアドマイヤベガ、ここで失速かー！`). Top Road widens her eyes (`アヤベさん！？`), surges cleanly past Admire Vega from behind, and turns her head backward in side profile watching Admire Vega fall behind.

### 4. High-Density 6 fps Satsuki Sho Climax (`[1355.0, 1395.0]` s, `b04/climax_strip` sub-sheets + native 1080p `f_0157.png`, `f_0159.png`)
- **(a) Droplet/Ripple Imagery & Continuous Camera Rotation/Inversion (`[1355.0, 1372.0]` s)**:
  - **Bracketing Runner Close-Ups**: **BOTH close-ups are NARITA TOP ROAD** — before (`00:22:37.667`–`00:22:40.500`, screaming jaw/mouth in extreme close-up against dark purple) and after (`00:22:43.667`–`00:22:45.000`, dark-backlit side-profile gasp `はっ…`).
  - **Exact Droplet/Ripple Sequence & Colors (`00:22:40.667`–`00:22:43.500`, duration `~2.83–3.00 s`)**:
    - Falling drop & crown splash (`00:22:40.667`–`00:22:41.833`): Luminous **purple/violet** droplet and **purple/violet** splash crown & concentric water ripples against black.
    - Rebound jet & rising droplet (`00:22:42.000`–`00:22:42.667`): **Violet/lavender-white** rising drop above concentric purple ripples.
    - Color shift at apex (`00:22:42.833`–`00:22:43.500`): Suspended droplet and vertical beam **shift from violet-magenta (`00:22:42.833`) to blazing GOLDEN-AMBER/ORANGE (`00:22:43.000`–`00:22:43.500`)** while the concentric ripples below remain glowing **purple/lavender-magenta**.
  - **Continuous Camera Rotation/Inversion**: **YES** — a single continuous unbroken shot begins at **`00:22:45.167`** (`1365.167 s`, aerial dive onto turf) and cuts to the commentator at **`00:22:48.667`** (`1368.667 s`, total shot duration **`3.50 s`**). Passing Top Road, the camera **rolls continuously counter-clockwise through ~180°** starting at **`00:22:47.000`** (`1367.000 s`), sweeping past T.M. Opera O's grinning face (`00:22:47.500`–`00:22:48.000`) into **full ~180° inversion (green turf at top, grey sky at bottom)** across **`00:22:48.167`–`00:22:48.500`** (roll-to-inversion duration **`~1.50–1.67 s`**, inverted hold **`~0.50 s`**).
- **(b) Wire Crossing, Non-Naturalistic Lighting/Bokeh & Result Board (`[1375.0, 1395.0]` s)**:
  - **Exact Crossing Order & Visual Margins (native 1080p `f_0157.png` at `00:23:01.000`)**:
    1. **1st**: **T.M. Opera O** (magenta/gold cape, outside/foreground), crossing clearly first by roughly a **neck to half a length (~0.4–0.5 length)**.
    2. **2nd**: **Unnamed black-and-gold-outfit dark-haired runner** (inside rail), visibly ahead of Narita Top Road by roughly a **neck (~0.25–0.35 length)**.
    3. **3rd**: **Narita Top Road** (purple outfit, middle lane), roughly **~0.75–1 length behind T.M. Opera O** (and ~a neck behind 2nd place).
  - **Non-Naturalistic Lighting/Bokeh Shift at the Wire**: **YES** — spanning **`00:23:00.667` through `00:23:01.833`** (`[1380.667, 1382.000)` s, **exact duration `~1.33 s`**), the rainy overcast finish wire freezes/super-slows into a **radiant warm golden-emerald sunlit flare with bright glowing rim highlights and large soft white/prismatic circular lens-flare bokeh orbs** (upper-left and lower-right). At **`00:23:02.000`** (`1382.000 s`), normal speed resumes and lighting **snaps instantaneously back to dull overcast rainy grey** with zero bokeh as trailing runners pass.
  - **Official Result Board**: **NONE** appears anywhere in `[1375.0, 1395.0]`.

### 5. Narita Top Road's Resolve Reset (`[1442.0, 1449.0]` s, `b04/resolve.mp4` & `resolve_strip`)
- `00:24:04.500`–`00:24:05.000`: Raises **both gloved hands** (black right glove, white left glove) palms-inward beside her cheeks, shutting her eyes tightly.
- `00:24:05.250`–`00:24:05.750`: **Slaps both cheeks simultaneously with both open palms**, producing a crisp, loud **double-handed cheek-slap foley (`パンッ!`)** (`~1445.1–1445.25 s`) and scattering raindrops outward from her cheeks.
- `00:24:06.000`: Briefly **brushes/wipes beneath both eyes with her gloved fingers/knuckles** as her eyes reopen.
- `00:24:06.250`–`00:24:08.750`: Clenches both fists gently while lowering her arms, breaking into a bright determined smile as golden sunlight breaks across her face (`悔やむのは終わりです`).

---

## B05 — Post-Satsuki Replay & Shrine Steps (`[1525.0, 1777.0]` s)

### 1. Okita's Tactical Diagnosis (`[1560.0, 1662.0]` s, `b05/replay1–2` + `b05/okita_pgs`)
Verbatim PGS & Stream 1 audio (`00:26:17.500`–`00:26:59.500`, 100% match between PGS and audio):
> - `お前さんは不器用だからな`
> - `直前の雨で 芝の状態もよくなかった`
> - `もともと小回りの中山は`
> - `ストライドの大きい お前さんには不利だ`
> - `結果的に いつもの走りが 全く出せなかった`
> - `逆に言えば 本来の走りを 完全に 出しきることができれば`
> - `お前さんは 誰にも引けは取らないはずだ`
> - `練習量は裏切らない`
> - `お前さんには`
> - `ここまで積み上げてきた 基本に忠実な王道の走りがある`
> - `その強みをさらに磨き上げて 精度を高めるんだ`

### 2. Shrine Steps (`[1696.0, 1777.0]` s, `b05/shrine1.mp4` & `shrine2.mp4`)
- **T.M. Opera O's Vocal Register Shift**:
  - **Press banter (`1696–1711 s`)**: Buoyant, bright, charismatic, higher-energy performative showmanship with a playful wink and light theatrical laugh (`ありがとう取材陣諸君… 待っていてもらえるかな？`).
  - **Steps boasting (`1717–1731 s`)**: Confident theatrical declamation (`真の覇王として君臨するのか`).
  - **Addressing Meisho Doto (`1738–1749 s`)**: Drops the flamboyant theatricality into a **warmer, lower-centered, steady, deeply sincere and genuinely encouraging register** (`今のうちに慣れておきたまえ。君もいずれ、人々の熱い期待と歓喜を一身に浴びる存在になるのだから`), before rising back into cheerful rallying spirit (`さあ、もう一本行こう、ドトウ！栄光の頂点を目指して！`, `1750–1755 s`).
- **Meisho Doto's Vocal Shift**: Shifts from nervous, stammering, high-pitched self-deprecation (`カメラがあるだけで、き、緊張しちゃってぇ…`, `1731–1737 s`) to a soft awestruck breath (`はぁ…`, `1749 s`), and finally into a **hushed, steady, stammer-free, earnest inward murmur** clutching her hands to her chest (`私も… いつかは…`, `1758–1763 s`).
- **Music Cue Transition**: Light bouncy daytime/acoustic cue under press banter fades out (`~1713 s`) into outdoor stone-step footsteps (`1714–1720 s`); gentle warm acoustic guitar/light daytime underscore plays during steps banter (`~1721–1737 s`), thinning out on Doto's anxiety before blooming seamlessly at **`~1739 s`** into a **warm, tender, emotionally swelling major-key legato strings & piano cue** across Opera O's sincere smile and Doto's quiet vow (`1739–1764 s`).

---

## B06 — Childhood Race, Campsite Mugs, Camp Dream & Eyecatch #2 (`[1810.0, 2072.0]` s)

### 1. Childhood Race Flashback (`[1825.0, 1862.0]` s, `b06/child_race.mp4`, `child_race_strip` + native 1080p `f_0004.png`)
- **Exact Banner Text (`00:30:28.000`, `f_0004.png`)**: Blue banner reading **`ポニーカップ`** (with silver horseshoe on left, sparkles, and green running-girl silhouette on right).
- **Surface**: **Green grass/turf schoolyard field** bordered by red cones and red-and-white striped bars.
- **Field Size**: At least **4 runners** visible on the grass field (`00:30:30`–`00:30:34`: young Admire Vega far ahead in 1st plus 3 trailing children far behind).
- **Finish Outcome & Immediate Post-Race Behavior**: Young Admire Vega wins easily by a wide margin, slows to a halt under the blue sky, turns to see cheering/clapping adults under the canopy, then **stares blankly as heavy tears stream silently down both cheeks (`1850–1854 s`)**, wipes her eyes with both forearms (`1855–1856 s`), and stands crying beside the cone barrier as adults hurry over to comfort her (`1857–1860 s`).

### 2. Campsite Mugs (`[1905.0, 1940.0]` & `[2045.0, 2066.0]` s, native 1080p `mugs1_strip/f_0008.png`, `f_0023.png`, `mugs2_strip/f_0017.png`)
- **Folding Tables Count**: **TWO (2)** low light-grey metal folding camp tables at night (`00:31:54`–`00:32:12` — Table 1 in front of Admire Vega's chair where she brews both mugs, and Table 2 to her right beside the tent onto which she places the pale-blue mug at `00:32:11`–`00:32:12`). At sunrise (`2045–2063 s`), **ONE (1)** folding table is shown beside the tent holding both mugs side-by-side.
- **Mugs Count & Exact Visual Details (`f_0008.png`, `f_0023.png`, `f_0017.png`)**: **TWO (2)** double-walled matte metallic/stainless-steel camping mugs with brushed-silver top bands, thin angular folding wire handles, and a **large five-pointed star** on the front:
  1. **Left Mug**: **Pale ice-blue / light powder-blue** matte body (warm firelit light makes it read light cream/silver-grey at night in `f_0008`/`f_0023`, clearly pale ice-blue in true sunrise light `f_0017.png`) with silver metallic rim, silver folding wire handle, and a **large five-pointed star** (crisp **white** in daylight `f_0017.png`; appears shadowed tan/brown in backlit night shot `f_0023.png`).
  2. **Right Mug**: **Deep navy blue** matte body with silver metallic rim, dark folding wire handle, and a **large crisp WHITE five-pointed star**.
- **Teabags & Liquid**:
  - At `00:31:52.000` (`f_0008.png`): **BOTH mugs visibly contain square white paper teabags with strings draped over their rims**.
  - **Left (pale-blue) mug** already holds steaming **warm amber / reddish-orange brewed tea** (`f_0008.png`); at `00:32:07.000` (`f_0023.png`) Admire Vega lifts its teabag out by the string and places this mug on the right-hand folding table (`00:32:11`–`00:32:12`).
  - **Right (dark-navy) mug** begins dry with its teabag inside (`f_0008.png`); Admire Vega pours hot clear water from the metallic camp kettle into it (`00:31:53.000`), brewing steaming reddish-amber tea (`camp_mid.mp4` `00:17`, `00:27`) which she holds herself.
- **Sunrise Mug Arrangement (`2045–2063 s`, `f_0017.png`)**: Both mugs sit **upright, clean, and close together side-by-side** on the single folding table (pale ice-blue mug left, deep navy mug right, handles pointing right, white stars facing front-left), **with closed shiny brushed-silver metallic lids/tops fitted snugly onto both mugs** (no steam or visible liquid).

### 3. Camp Dream Sister Voice & Music/Choral Textures (`[1810.0, 2072.0]` s, `b06/child_race.mp4`–`dream2.mp4`)
- **Younger-Sister-Labelled Voice (`2015.5–2016.2 s`: `お姉ちゃん！`)**:
  - **Pitch & Timbre**: High-pitched, light, clear, sweet, airy childlike/youthful female voice (clearly brighter and higher than Admire Vega's own cool mezzo-alto).
  - **Pacing / Affect**: Warm, joyful, bright, affectionately enthusiastic calling cadence with gentle upward lilt.
  - **Stereo & Reverb/EQ**: Centered stereo image with a **spacious, luminous dreamlike hall reverb tail** (clean full-range EQ, no harsh distortion or telephone filter).
- **All Music & Choral Textures (`[1810.0, 2072.0]` s)**:
  - `1816–1861 s`: Delicate solo piano + tender wistful legato strings under narration & childhood race crying.
  - `1862–1989 s`: Slow mournful solo cello/strings and sparse intimate piano over campfire crackle, warming gently when recalling Top Road (`1966–1986 s`), fading completely to campfire/owl/night insects by `~1989–1990 s`.
  - `1992–2002 s`: Dream entry water-ripple reverb & still silence on the starry mirror lake.
  - `2003–2042 s`: **Soaring, transcendent orchestral strings layered with wordless ethereal female choir vocalise (`Ah—` / `Oh—` angelic harmonies)** entering at `2003 s` on the sunlit blue-sky vision of her sister running, peaking on `お姉ちゃん！` (`2015–2016 s`), and sustaining poignantly beneath Admire Vega waking and sobbing in her tent (`2018–2042 s`).
  - `2043–2066 s`: Morning birdsong (`2046–2050 s`) transitioning into a **noble, resolute orchestral strings + soft wordless choral/piano swell** (`2050–2063 s`) decaying softly across Eyecatch #2.

### 4. Native 1080p Eyecatch #2 (`[2061.0, 2067.0]` s, `b06/eyecatch2_strip` + native 1080p `f_0020.png`)
- **Exact `[start, end)` PTS**: First frame **`00:34:23.167`** (`2063.167 s`), last frame **`00:34:26.000`** (`2066.000 s`; black transition frame `00:34:26.167`, town street fades in at `00:34:26.333`; duration **`~3.00 s`**). Letterboxed top and bottom with `ROAD TO THE TOP` logo bottom-right.
- **Boot Visual Details (`f_0020.png`)**:
  - **Colors & Asymmetrical Design**: Pair of asymmetrical lace-up tall/mid-calf boots standing upright against beige flooring/wall beside a chrome stand base:
    - **Left boot in frame**: **Dark navy-black exterior** with royal-blue trim/piping, dark tongue bearing a **light-blue four-pointed star**, black toe cap, brown outsole rim.
    - **Right boot in frame**: **Icy white / pale blue-white exterior** with royal-blue interior/collar trim, pale-blue tongue with **light-blue four-pointed star**, dark charcoal toe cap, brown outsole rim, gold oval emblem on outer side.
  - **Eyelet Color**: **Warm copper-orange / bronze-gold** metallic eyelets on both boots.
  - **Strap State**: **BOTH dark burgundy/maroon ankle straps are UNFASTENED / UNBUCKLED**, hanging loosely draped off to the left side of each boot.
  - **Bootlaces Status**: **COMPLETELY UNTIED** — pale ice-blue flat laces are threaded loosely up the eyelets with **long untied loose ends sprawling wide across the floor** to the left and far right (zero knots or bows).

---

## B07 — Pre-Derby Cafeteria, Sunset Paired Palms & Night Monologue (`[2096.0, 2387.0]` s)

### 1. Pre-Derby Cafeteria (`[2096.0, 2138.0]` s, `b07/cafeteria.mp4`, `plate_strip/f_0007.png`, `caf_pgs`)
- **(a) Native 1080p Plate (`00:34:58.500`–`00:34:59.500`, `f_0007.png`)**:
  - **Almost the entire meal has been eaten** (nearly empty white plate ringed with smeared reddish-brown sauce/stew streaks and chopsticks resting at upper right).
  - **Exact Remaining Food Items**: **ONE cooked orange carrot chunk/tip**, **ONE tiny green pea**, and a couple tiny red sauce flecks.
- **(b) Speaker Attribution for `プレッシャー…だよね` & Surrounding Lines (`[2115.0, 2138.0]` s, audio + lip-sync + `b07/caf_pgs`)**:
  - Note: Neither companion's name is spoken or printed in PGS (no speaker tags in `b07/caf_pgs`).
  - **`プレッシャー… だよね`** (`00:35:27.000`, `~2125–2127 s`) and **`どこに行っても ダービーのことばかりだし`** (`00:35:29.000`–`00:35:31.000`, `~2128–2131 s`): Spoken by the **dark-brown-haired student wearing a navy beret with a blue rose** (screen-right — soft, gentle, timid breathy voice; lips clearly moving while clasping both hands nervously at her chest; earlier at `2107–2112 s` she also asks `食欲、ないの？ もしかして体調が…？`).
  - **`でもでも トップロードちゃん すっごい頑張り屋さんだから きっと大丈夫だよ`** (`00:35:33.000`–`00:35:37.000`, `~2131–2137 s`): Spoken by the **pink-haired ponytail student** (screen-left — bright, energetic, cheerful childish voice; beaming and pumping both fists enthusiastically; earlier at `2103–2107 s` she also says `あれ？ トップロードちゃんがニンジン残しちゃうのって珍しいね！`).

### 2. High-Density 6 fps Sunset Extended Hands & Bottle (`[2325.0, 2356.0]` s, `b07/sunset_hands.mp4`, `sunset_strip` sub-sheets + native 1080p `f_0117.png`, `f_0125.png`)
- **Extended Hands Hold Duration**:
  - Two-shot of Opera O & Top Road extending hands: extend starting `00:38:52.833` (`2332.833 s`), reach full outstretched extension at **`00:38:53.667`** (`2333.667 s`), held through **`00:38:57.500`** (`2337.500 s`, full-extension hold **`~3.83–4.00 s`**).
  - Admire Vega reaction close-up: **`00:38:57.667`–`00:39:01.333`** (`2337.667–2341.333 s`, `~3.83 s`).
  - Close-up of **paired extended open palms**: **`00:39:01.500`–`00:39:04.000`** (`[2341.500, 2344.167)` s, exact hold **`~2.67 s`**).
  - Wide shot: Hands remain extended across `00:39:06.667`–`00:39:08.000` (`~1.33 s`) until lowered at `00:39:08.167` as Admire Vega walks past. (Total elapsed span from full extension to end of paired-palms close-up: `~10.5 s`.)
- **Cheek Blush / Facial Change on Admire Vega (`00:38:57.667`–`00:39:01.333`)**: **YES** — unmistakable **soft pink blush with faint diagonal blush hatches** directly on her cheek beneath her eye, eyes widened/softened and mouth slightly parted in touched hesitation.
- **Hand/Knuckle Motion on Plastic Bottle & Deformation/Audio Check (`00:39:04.167`–`00:39:06.500`, native 1080p `f_0117.png` vs. `f_0125.png`)**:
  - Across **`00:39:05.167`–`00:39:05.667`** (`2345.167–2345.667 s`), Admire Vega's left-hand fingers and knuckles visibly **curl/clench tighter** around the PET water bottle (`自然のめぐみ`), synchronized with a **crisp, clearly audible plastic bottle crinkle/squeeze foley sound** (`~2345.2–2345.6 s`).
  - **Visible Crease/Deformation**: **NO** — direct side-by-side comparison of native 1080p `f_0117.png` (`00:39:04.333`) and `f_0125.png` (`00:39:05.667`) confirms the bottle cylinder, edges, label, and specular highlights remain **completely smooth and visually undeformed** (the squeeze is conveyed via finger tightening + plastic crinkle audio rather than drawn plastic denting).
- **Exact Background Music Behavior**:
  - Warm acoustic guitar + strings cue plays continuously from before `2322 s` across the invitation and bottle squeeze, then **stops/cuts cleanly (abrupt final chord resolution into bare silence, NOT a long fade-out) right at `~00:39:07.5`–`00:39:08.0` (`~2347.5–2348.0 s`)** as Admire Vega says `私には関係ない` and walks past them, leaving only dry footsteps and quiet sunset breeze (`2348–2358 s`).

### 3. Night Monologue (`[2356.0, 2387.0]` s, `b07/night_mono.mp4`, `night_strip`, `night_pgs`)
- **Object Held in Hand(s)**: **YES** — immediately before and throughout **`私は独りでいい`** (`00:39:27.0`–`00:39:32.5` / `2367.0–2372.5 s`, PGS `00:39:30.000`: `(アドマイヤベガ) 私は独りでいい`), Admire Vega lifts her **LEFT hand** in front of her chest **holding the half-full plastic water bottle (green cap, pale blue/white label)** from the sunset scene, gazing down at it before lowering her arm (`00:39:33.0`) to look up at the bright blue star. During the distant wide walk-off line **`独りがいい`** (`00:39:42.500`, `2382–2384 s`), she is filmed from behind at long range so her lowered hand/object is too small/obscured to verify visually (`NOT_VISIBLE_OR_UNREADABLE` in that wide shot).
- **Ambient & Music Audio**: Night insects/crickets begin at the streetlamp cut (`~2358.0 s`), accompanied at **`~2358.5 s`** by a solitary, melancholic **solo acoustic guitar and soft solo piano cue** (supported gently by low warm strings around `2368–2380 s`), fading quietly over her solitary echoing courtyard footsteps (`2380–2385 s`) right before the hard cut to daytime Tokyo Racecourse crowd noise (`2386.0 s`).

---

## B08 — Tokyo Yushun (Derby), Result Board & Okita Cap Gesture (`[2387.0, 2891.0]` s)

### 1. Arrival & Start (`[2387.0, 2520.0]` s, `b08/derby_pre1–3`, `derby_start_pgs`, `gates_av`, `gates_op`)
- **Tunnel-to-Stands Acoustic Shift (`2406–2431 s`)**: Inside the dark concrete tunnel (`2406–2426 s`), muffled cavernous stadium roar and hollow echoing footsteps surround Okita and Top Road; as Top Road exits through blinding white light into the open sunlit stadium (`~2427 s`), acoustics **bloom explosively** from muffled tunnel reverb into full-bandwidth roaring crowd cheers and blazing brass fanfare.
- **Gate Quiet & Start Clang (`2504–2517 s`)**: Crowd roar cuts down sharply at the `日本ダービー 東京優駿` jumbotron (`2505–2506 s`) into near-total tense stillness (`2506–2514.5 s`, punctuated only by Opera O's confident breath `ふっ` and Top Road's deep steady inhale/exhale `すぅー… ふぅー`), broken at **`~2515.0 s`** by a sharp metallic **gate CLANG (`ガシャン！`)** unleashing full stadium roar and commentary (`スタートしました`).
- **Date / Distance / Field-Size Signage**:
  - Red horseshoe finish monument (`2387–2388 s`): **`日本ダービー GⅠ`** / **`6/6 SUN`**.
  - Entrance arch (`2388–2390 s`): **`URA TOKYO RACE COURSE`**, red hanging banner **`日本ダービー 6/6...`**.
  - **Distance & Field Size**: **Neither race distance (e.g. 2400m) nor numerical runner count is explicitly spoken or displayed as text** in `[2387.0, 2520.0]` (starting gate visibly shows **18 numbered stalls** `1–18`, with runners loaded across stalls up through the outer stalls).
- **Gate Bindings**:
  - **Admire Vega**: **Gate `#2`** (approaches stall `#2` behind `#1` in `gates_av/f_0003.png` at `2470.5 s`; confirmed `I: 2` on official result board).
  - **Narita Top Road**: **Gate `#11`** (enters stall right of `#10` across `2474–2476 s`; confirmed `II: 11` on official result board).
  - **T.M. Opera O**: **Gate `#14`** (enters stall `#14` immediately right of maroon-haired `#13` across `2479–2506 s`; confirmed `III: 14` on official result board).
  - **Slow-Breaking Runner (Verbatim PGS & Audio at `00:42:00.000` / `2519–2521 s`)**: **`あっと 立ち遅れたのが16番 ノーティカルツール`** (**`#16` Nautical Tool / `16番 ノーティカルツール`**).

### 2. High-Density 6 fps Admire Vega Surge & Overtake (`[2712.0, 2726.0]` s, `b08/av_overtake.mp4`, `av_overtake_strip` + native 1080p `f_0018.png`, `av_overtake_pgs`, `pgs_2723.png`)
- **Eye / Lighting Visual Effect (`f_0018.png`)**:
  - **Exact PTS**: Wide cyan-blue flare approaches across **`00:45:14.500`–`00:45:14.667`** (`2714.500–2714.667 s`); extreme close-up eye VFX peaks at **`00:45:14.833`–`00:45:15.000`** (`2714.833–2715.000 s`; total VFX span **`~0.67 s`** before streaking past frame `00:45:15.167`–`00:45:15.333`).
  - **Color & Design (`f_0018.png`)**: **Blazing electric cyan-blue / ice-blue with pure-white luminous cores** — horizontal lens-flare bars flashing across both irises PLUS two sweeping curved **comet-tail / electric plasma light trails** streaming backward from her eyes (right eye curving up past her right ear; left eye slicing diagonally back-right across her hair/shoulder) against darkened motion-blurred emerald turf.
- **Subsequent Overtake Duration / Speed**: **`00:45:15.500`–`00:45:19.000`** (`[2715.500, 2719.167)` s, duration **`~3.67 s`**) in **dramatic exaggerated super-slow-motion** (radial white/blue speed-lines & suspended flying leaves) as Admire Vega surges cleanly past Top Road on the outside, followed by Top Road's slow-motion shocked reaction (`00:45:19.167`–`00:45:21.333`, `~2.33 s`) and Admire Vega's fierce slow-motion close-up (`00:45:21.500`–`00:45:23.833`, `~2.50 s`).
- **Verbatim PGS + Audio Commentary (`[2712.0, 2726.0]` s)**:
  - `00:45:12.000`: (Top Road) `ハァ…`
  - `00:45:16.500`: `(実況) 外からアドマイヤ！`
  - `00:45:18.000`–`00:45:19.500`: `外からアドマイヤベガ！`
  - `00:45:21.000`: (Top Road) `ああっ` (audio gasp `はぁっ！`)
  - `00:45:23.000` (`pgs_2723.png`): `(アドマイヤベガ) 私だって` (audio: `私だって！`)
  - `00:45:24.000`: (Spectator girl) `アヤベさん！`
  - `00:45:25.500`: `(実況) ナリタトップロード アドマイヤベガ` (continuing into `テイエムオペラオー`).

### 3. High-Density 6 fps Derby Homestretch & Finish (`[2747.0, 2768.0]` s, `b08/derby_finish_strip` sub-sheets)
- **Rapid Homestretch Animation Shot Rhythm (`[2747.0, 2757.5]` s)**:
  - `00:45:47.000`–`00:45:47.333`: Okita shouting `行けぇー！`.
  - `00:45:47.500`–`00:45:50.000` (`~2.67 s`): Kinetic side-tracking dynamic sprint of Top Road straining forward.
  - `00:45:50.167`–`00:45:51.833` (`~1.83 s`): Extreme facial close-up sweeping down across brow/teeth/shoulder into blinding white flare.
  - `00:45:52.000`–`00:45:52.833` (`~1.00 s`): Whipping dynamic camera orbit around Top Road screaming (overhead -> low front lunge -> hand sweeping lens).
  - `00:45:53.000`–`00:45:57.500` (`~4.67 s`): Unbroken high-energy sakuga camera choreography pushing from front-on close-up (`00:45:53.0`–`00:45:54.333`) swinging around to screaming right-profile (`00:45:54.5`–`00:45:56.333`) and plunging into white-flared jaw/eye close-up (`00:45:56.5`–`00:45:57.500` white flash). Overall rhythm is **long, explosive continuous sakuga camera sweeps** (4 main cuts across 10 s) rather than staccato micro-cuts.
- **Side-On Finish-Wire Shot Exact `[start, end)` PTS**: **`00:45:57.667`** (`2757.667 s`) through **`00:45:59.833`** (`2759.833 s`, i.e., `[2757.667, 2760.000)` s; duration **`~2.33 s`**) — ultra-slow-motion side-on wire frame showing Admire Vega edging ahead of Top Road by a neck, Opera O trailing on the left.
- **Post-Wire Facial Close-Up Dilation Exact `[start, end)` PTS**:
  - Top Road gasping/screaming in warm backlit slow-motion with floating sweat drops: **`00:46:00.000`–`00:46:02.667`** (`2760.000–2762.667 s`, `~2.83 s`).
  - Admire Vega hunched panting in sunlit green-turf backlit slow-motion with floating sweat drops: **`00:46:02.833`–`00:46:05.333`** (`2762.833–2765.333 s`, `~2.67 s`).
  - Combined facial dilation span: **`[00:46:00.000, 00:46:05.500)`** (`[2760.000, 2765.500)` s; total **`~5.50 s`**).
- **Exact PTS of Cut to High Aerial Stadium Shot**: **`00:46:05.500`** (`2765.500 s`, rapidly zooming out to full Tokyo Racecourse overview).

### 4. Post-Wire Reactions — T.M. Opera O (`[2789.0, 2820.0]` s, `b08/opera_react.mp4`, `opera_react_strip` + native 1080p `f_0045.png`, `f_0049.png`)
- **Expression & Tear Check (`00:46:50.500`–`00:46:53.500`, `f_0045.png` & `f_0049.png`)**:
  - In tight right-facing profile, Opera O bows her head silently with her **eyes completely obscured behind her bangs** and her mouth pressed into a taut, solemn downturned line.
  - **Tear Rolling Down Cheek Check**: **NO tear visibly animates/rolls down her cheek** across the shot — `f_0045.png` (`2811.0 s`) and `f_0049.png` (`2813.0 s`) show an **identical static glistening moisture trail** running from beneath her bangs along her jaw to a clear hanging droplet at the underside of her chin (plus a tiny clear moisture glint near her covered eye corner/nose bridge). Because her eyes are hidden behind hair immediately post-race, whether that static moisture represents tear vs. sweat is **`SOURCE_AMBIGUOUS`** (no active rolling tear from an exposed eye is depicted).
- **Subsequent Actions (`00:46:54.000`–`00:46:59.000`)**: She lets out a quiet exhale (`ふぅ…`, `2814 s`), **lifts her head** (`00:46:55.000`–`00:46:56.000`) with a **dry-faced, composed, noble, gracious smile** directed toward Admire Vega, and **begins clapping/applauding warmly** toward Admire Vega (`00:46:56.500`–`00:46:59.000`).

### 5. Native 1080p Result Board (`[2820.0, 2840.0]` s, `b08/board_strip/f_0005.png` + wider board check `b08/okita_react_strip/f_0050.png`)
- **Close-Up Result Board (`00:47:01.500`–`00:47:04.000`, `f_0005.png`)**:
  - Header: **`東京 11R`**
  - Row **`I`**: Runner **`2`** — Margin to II: **`クビ`**
  - Row **`II`**: Runner **`11`** — Margin to III: **`1 ¼`**
  - Row **`III`**: Runner **`14`** — Margin to IV: **`2 ½`**
  - Row **`IV`**: Runner **`9`** — Margin below IV partially cropped at very bottom edge (`1 ¾` or `1 ¼` — tops of digits clipped)
  - **Finish Time**: **Not visible** in `[2820.0, 2840.0]` (cropped below bottom of frame).
  - *(Supplemental note: In the later low grass-level wide shot at `00:48:02.0`–`00:48:09.5`, native 1080p `b08/okita_react_strip/f_0050.png` reveals Row **`V`** = Runner **`1`**, IV→V margin `1 ¾` [or `1 ¼`, small/angled], and partially grass-occluded bottom LED digits reading approximately **`2:25.3`** [bottom halves clipped by foreground grass].)*

### 6. Okita Stands Reaction (`[2860.0, 2890.0]` s, `b08/okita_react.mp4`, `okita_react_strip` + native 1080p `f_0017.png`)
Sequential visible actions during Narita Top Road's breakdown:
1. `00:47:43.500`–`00:47:45.000`: Seen from behind standing motionless in the cheering stands facing the track.
2. `00:47:45.500`–`00:47:46.500`: Front 3/4 view — looks softly toward Top Road with a **warm, gentle, poignant smile** and glistening eyes.
3. `00:47:47.000`: **Closes his eyes tightly** with furrowed brow as **both hands rise upward** toward his cap.
4. `00:47:47.500`–`00:47:48.500` (`f_0017.png`): Uses **BOTH HANDS simultaneously** — **right hand gripping the right/rear crown of his olive-grey flat cap** and **left hand gripping the front cap brim** — to **pull the cap firmly downward over his eyes**, tilting his head slightly down with lips pressed tightly shut to conceal his emotion before cutting back to Top Road wailing (`00:47:49.000`) as his voiceover softly affirms `力は出し切った… よくやったぞ` (`2878–2884 s`).

---

## B09 — Post-Derby Nightmare & Night Sky (`[2890.0, 2954.0]` s)

### 1. Nightmare (`[2890.0, 2920.0]` s, `b09/nightmare.mp4`, `nightmare_strip` sub-sheets + native 1080p `f_0086.png`, `nightmare_pgs`)
- **Edge-of-Frame Visual Elements (`00:48:25.000`–`00:48:30.000`)**: Jagged, creeping **pitch-black smoky/ink-like shadow tendrils/vignette masses** encroach symmetrically inward from both the **left and right edges of the frame** as the desaturated, ghostly empty stadium dims with grainy static/rain-like specks around the shadow-eyed sister standing in Tracen uniform.
- **Cut/Punch-In to Admire Vega's Eye & Exact Duration of Reflected Iris Figure**:
  - At `00:48:28.500` (`2908.500 s`), the camera punches in tightly on the shadow-eyed sister (`私を忘れるくらい`), then **hard-cuts at `00:48:30.250` (`2910.250 s`)** to an **extreme close-up of Admire Vega's wide-open terrified left eye** (with a small trembling teardrop on her lower-right cheek).
  - Inside her dark purple/pink-lit iris (`f_0086.png`, `00:48:31.250`), the **shadow-eyed/eyeless smiling twin sister in Tracen uniform is clearly reflected centered inside her iris/pupil**!
  - Holds continuously from **`00:48:30.250`** through **`00:48:33.000`** (hard-cutting to Admire Vega jolting awake in bed at **`00:48:33.250`** / `2913.250 s`) -> **exact duration of reflected iris figure: `3.00 s` (`[2910.250, 2913.250)` s)**.
- **Sister-Labelled Voice (`(アドマイヤベガの妹)`) Characterization & B06 Reuse Check**:
  - Verbatim lines (`b09/nightmare_pgs`): `よかったね お姉ちゃん` (`2901–2902 s`), `2人と走るのは楽しかった？` (`2905–2907 s`), `私を忘れるくらい` (`2908–2910 s`).
  - **Pitch & Timbre**: Same light, high-pitched, sweet youthful female voice as B06.
  - **Pacing / Affect**: **Slow, eerily calm, flat/hollow, chillingly sweet yet accusatory/reproachful** — completely stripping away B06's warm enthusiasm.
  - **Reverb / EQ**: **Heavy, cold, cavernous dark hollow echo/reverb** layered over an eerie low-mid hollow drone/ringing that trails darkly across the eye close-up.
  - **Audio Reuse from B06 Check**: **NO — ZERO identical recording reuse.** B06 contained only a single joyful upward-lilting exclamation `お姉ちゃん！` (`2015.5 s`), whereas B09's `よかったね お姉ちゃん` is an entirely distinct slower, flatter, eerie downward-inflected delivery plus two brand-new lines.

### 2. Waking & Night Sky (`[2920.0, 2954.0]` s, `b09/wake_sky.mp4`, `wake_strip`, `sky_strip` + native 1080p `sky_strip/f_0011.png`)
- **Admire Vega's Hand-to-Chest Action (`2921–2946 s`)**:
  - After weeping with her right hand covering the right half of her face (`2921–2926 s`), a close-up of her pale-blue button-up pajama chest shows her **right hand rising and pressing flat with open spread fingers over the left side of her chest (over her heart)** (`2928–2931 s`: `高鳴ったの… あなたのための心臓なのに`).
  - At `2932 s`, her right hand **clenches tightly into a fist, grabbing and crumpling the pajama shirt fabric directly over her heart**, remaining tightly clenched in the return close-up (`2942–2945 s`: `そんな、そんなもののせいで…`), before her fingers **slowly unclench/open and drop limply away from her chest** (`00:49:05.500`–`00:49:06.000` / `2945.5–2946.0 s`) as she whispers `あなたを… 忘れた` (`2946.5–2948.0 s`).
- **Night Sky Inspection (`[2945.0, 2954.0]` s, `sky_strip` `#08`–`#18`, native 1080p `f_0011.png` at `00:49:10.000`)**:
  - Visible from **`00:49:08.500`** (`2948.500 s`) through **`00:49:13.000`** (fading smoothly to complete black across `00:49:12.000`–`00:49:13.500`, solid black by `00:49:13.500`).
  - **Exact Lunar Phase**: **100% FULL MOON** (completely circular, cratered white-silver disc centered between parted dark-indigo clouds).
  - **Brightness**: **Blazingly bright, high-luminance white-silver radiance** casting a wide luminous blue atmospheric halo and brightly rim-lighting the surrounding cloud edges.
  - **Star Visibility**: **Very faint, sparse tiny pinpoint stars** are barely visible scattered in the clear deep-blue sky gaps away from the moon's glare (heavily washed out by the full moon's brilliance; no bright prominent stars or Milky Way band visible).
