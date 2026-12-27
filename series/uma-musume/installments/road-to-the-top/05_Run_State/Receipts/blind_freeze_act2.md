---
title: "ROAD TO THE TOP — Blind Source-First AV Verification Freeze Receipt (Act II)"
artifact_id: UM_RTTT_RECEIPT_BLIND_FREEZE_ACT2
artifact_type: verification_receipt
receipt_id: RTTT-RECON-BF-ACT2
series: uma-musume
installment: road-to-the-top
generation: V1
status: supporting_receipt
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
source_unit: RTTT_FILM_BD
source_id: UM-RTTT-2024-FILM-BD-W01
source_sha256: 6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f
original_freeze_sha256: a50e61929ff4a628a878a34af32a3a64526562a28676a5b9ee3590c827b5ac69
original_freeze_bytes: 60485
created: 2026-12-04
---
# Blind Source-First Audiovisual Verification Freeze — Act II (`UM-RTTT-2024-FILM-BD-W01`)

- **Verifier:** `blind_av_verifier_act2`
- **Act II Scope:** `[3053.000, 4736.000)` s (`00:50:53.000`–`01:18:56.000`)
- **Primary Sources Inspected:**
  - Blu-ray MKV: `<LOCAL_SOURCE_WITNESS: UM-RTTT-2024-FILM-BD-W01.mkv>` (via `zero_shift_extract.py`)
  - Lossless Audio: `<LOCAL_LOSSLESS_FLAC_EXTRACT: UM-RTTT-2024-FILM-BD-W01_stream1.flac>`
  - All temporary derivatives written exclusively under `<LOCAL_SCRATCH: act2_tmp/>`.

---

## Verified Capability Profile (Mandatory Step 1 Probe)

Inspected `<LOCAL_SYNTHETIC_PROBE: reconcil_av_probe.mp4>` via `read_file`:
- **Burned-in visual frames (sampled at 1 fps):**
  - `00:00`: Red full-frame (`RED 00:00:00.458`, white text)
  - `00:01`: Red full-frame (`RED 00:00:01.458`, white text)
  - `00:02`: Green full-frame (`GREEN 00:00:00.458`, black text)
  - `00:03`: Green full-frame (`GREEN 00:00:01.458`, black text)
  - `00:04`: Blue full-frame (`BLUE 00:00:00.458`, white text)
  - `00:05`: Blue full-frame (`BLUE 00:00:01.458`, white text)
- **Color & audio transitions:**
  - Exact synchronized transitions at `00:02.0` (`RED → GREEN`) and `00:04.0` (`GREEN → BLUE`).
  - Continuous audio playback perceived as three ascending steady pure sine tones locked to the color blocks: low steady tone (~440 Hz / A4) across `00:00–00:02` (RED), stepping cleanly up to a mid-high steady tone (~660–880 Hz range) across `00:02–00:04` (GREEN), and stepping cleanly up to a high steady tone (~880–1320 Hz range) across `00:04–00:06` (BLUE).
- **Operational verification methodology:** Synchronized `.mp4` clips (`read_file`) supply continuous audio + 1 fps visual reference; all sub-second motion, hand/body contact, facial/lip-sync, graphic color, signage, and boot details were inspected directly on native `1920×1080` `strip` PNGs (`4–8 fps`, PTS-verified via `meta.json`) and native `1920×1080` Blu-ray Stream 2 PGS bitmap overlays (`pgs` / `pgs_range`).

---

## B10 — Coastal Road Smartphone Drop & Subsequent Line (`[3053.0, 3098.0]` s)

**Sources inspected:** `b10_full.mp4` (`3053–3098 s`), `b10_tight.mp4` (`3079–3094 s`), `strip_pre` (`3053–3082 s`, 2 fps), `strip_drop8fps` (`3080.0–3092.5 s`, 8 fps, native 1080p `f_0002`, `f_0006`, `f_0037`, `f_0040`, `f_0041`, `f_0046`, `f_0053`, `f_0065`, `f_0069`, `f_0071`, `f_0077`, `f_0079`–`f_0089`), `pgs_drop` (`3083.5–3091.5 s`, step 0.5 s + native 1080p `pgs_002`, `pgs_007`, `pgs_014`).

1. **Before stopping (`[3053.0, 3082.0]`):**
   - Admire Vega enters at `00:51:06.000` (`3066.0 s`) **walking** (not running) along the coastal sidewalk in her red/white tracksuit jacket and maroon shorts. When Curren Chan calls out (`3067–3077 s`), Admire Vega looks back over her right shoulder without replying (`3069.5–3077.5 s`), turns forward (`3077.5–3078.0 s`), and resumes walking in side profile (`3078.5–3080.0 s`).
   - At **`00:51:20.125` (`3080.125 s`, `f_0002.png`)**, she abruptly halts mid-stride, hunches her torso forward, squeezes her eye shut in a sharp facial wince with clenched/strained mouth, and emits a sharp pained gasp (`っ！`).
   - **Leg-grab check:** She does **NOT** reach down to grab her knee, calf, or ankle. Across `3080.125–3080.875 s` (`f_0002`–`f_0008`), both hands remain at hip/upper-thigh level—her fingers tense/curl near the hem of her maroon shorts (`f_0002.png`) and her right hand lightly brushes/presses the outer edge of her shorts hem (`f_0006.png`) while she stays hunched forward.

2. **Phone-drop mechanics (`[3080.0, 3087.0]`):**
   - **Positions & ZERO physical contact:** Across `00:51:22.375–00:51:24.500` (`3082.375–3084.500 s`, `f_0020`–`f_0037`), Admire Vega stands in foreground-right hunched slightly with hair shading her eyes, facing **away** from Curren Chan, who jogs up several meters **behind** her in background-left holding her grey smartphone upright in her right hand. At `3084.250–3084.500 s` (`f_0035`–`f_0037`), Admire Vega shouts `来ないで！` while still several meters ahead of Curren Chan. **No physical contact of any kind occurs between the two runners or between Admire Vega and the phone.**
   - **Startle release & impact PTS:** Cut to Curren Chan in profile against the sunset (`00:51:24.625`, `3084.625 s`, `f_0038`): her eyes widen and she gasps (`はっ` / `ふぇっ`). At `00:51:24.875` (`3084.875 s`, `f_0040`) the phone is still in her hand; at **`00:51:25.000` (`3085.000 s`, `f_0041`)**, she jerks backward in fright, her fingers fly open, and the grey smartphone (horseshoe emblem on back) pops backward out of her grasp into mid-air behind her shoulder purely from being startled.
   - **Pavement impact & foley:** The camera tilts down tracking the falling phone past Curren Chan's black open-toed block-heeled sandals (`3085.375–3085.500 s`, `f_0044`–`f_0045`). The phone strikes the pavement corner-first right behind her left heel at **`00:51:25.625` (`3085.625 s`, `f_0046`)**, kicking up tiny specks of dust and bouncing/skidding left (`3085.750–3085.875 s`, `f_0047`–`f_0048`). Synchronized foley: crisp hard plastic/case clatter followed by two diminishing bounces (`パタン・カラン…`, `~3085.6–3086.2 s`).

3. **Between `来ないで！` and `撮らないから` (`[3086.0, 3090.0]`):**
   - `00:51:26.250–00:51:27.250` (`3086.250–3087.250 s`, `f_0051`–`f_0059`): Cuts to Admire Vega turning back in tight right-facing profile—wide shocked/remorseful eye, furrowed brow, bead of sweat on cheek, mouth parted as she lets out a quiet shocked gasp `あっ` (`~3086.4–3087.0 s`).
   - `00:51:27.375–00:51:28.250` (`3087.375–3088.250 s`, `f_0060`–`f_0067`): Her mouth closes tightly (`f_0065.png`) while she holds a pained, guilty gaze.
   - `00:51:28.375–00:51:28.750` (`3088.375–3088.750 s`, `f_0068`–`f_0071`): She squeezes her eye shut (`f_0069.png`) accompanied by a soft, subdued breathy sigh/exhale (`~3088.3–3088.7 s`).
   - `00:51:28.875–00:51:29.750` (`3088.875–3089.750 s`, `f_0072`–`f_0079`): She reopens her eye looking downward/away with knitted brows, lips still closed (`f_0077`, `f_0079`); sparse melancholic solo piano notes enter softly around `~3088.8–3089.0 s`.

4. **Line `撮らないから` (`[3089.0, 3092.0]`):**
   - **Onscreen character & native 1080p lip animation:** **Admire Vega** remains onscreen in tight profile close-up until the cut to the wide sea-wall shot at `00:51:31.125` (`3091.125 s`, `f_0090`). Native 1080p 8 fps stills prove **Admire Vega's lips animate clearly in exact syllable-by-syllable lip-sync** with `撮らないから`:
     - `3089.750 s` (`f_0079`): lips **closed**
     - `3089.875–3090.000 s` (`f_0080`–`f_0081`, `pgs_014`): lips **open** (`と-ら-`)
     - `3090.125 s` (`f_0082`): lips **closed** (`-な-`)
     - `3090.250–3090.625 s` (`f_0083`–`f_0086`): lips **open** (`-い-か-ら`)
     - `3090.750–3091.000 s` (`f_0087`–`f_0089`): lips **closed**
   - **Spoken voice timbre:** Unmistakably **Admire Vega's voice**—her hushed, quiet, breathy mezzo register (distinctly deeper and breathier than Curren Chan's high, squeaky girlish soprano), speaking softly with restrained guilt/refusal before walking away.
   - **Verbatim Blu-ray PGS bitmaps (`3083.5–3091.5 s`):**
     - `00:51:23.500` (`3083.500 s`): `アヤベさーん？`
     - `00:51:24.000–00:51:25.000` (`3084.000–3085.000 s`):
       `(アドマイヤベガ) 来ないで！`
       `(カレンチャン) はっ`
     - `00:51:26.500–00:51:27.000` (`3086.500–3087.000 s`): `あっ`
     - `00:51:30.000–00:51:31.000` (`3090.000–3091.000 s`): `撮らないから` (no speaker prefix because Admire Vega is onscreen and continuing from `あっ`).

---

## B11 — Purple Banner, Summer Festival & Midnight Surf (`[3145.0, 3383.0]` s)

**Sources inspected:** `b11_banner1.mp4`, `b11_banner2.mp4`, `strip_banner_6fps` (`3170–3195 s`, 6 fps + native 1080p `f_0037`–`f_0048`, `f_0125`, `f_0138`), `b11_fest1.mp4`, `b11_fest2.mp4`, `strip_fest_food` (`3293–3302 s`, 4 fps + native 1080p `f_0018`), `b11_surf1.mp4`, `b11_surf2.mp4`, `b11_overlap_tight.mp4` (`3361.5–3367.5 s`), native PGS PNGs (`pgs_fugaia`, `pgs_surf_sis1`, `pgs_surf_sis2`, `pgs_surf_ayabe`, `pgs_surf_ayabe2`), and 48 kHz lossless FLAC stereo RMS envelope (`3349.0–3369.0 s`).

1. **Banner scene (`[3145.0, 3195.0]`):**
   - Note: Only **one** classmate (glasses, brown hair, yellow shirt) is physically onscreen, speaking on behalf of the class (`みんなで横断幕を作り直してるんだ`).
   - **(a) Voice/prosody shift:**
     - While first seeing the purple `がんばれ ナリタトップロード` banner (`3145–3164 s`): NTR's voice is soft, warm, gently surprised, and touched (`これ…？` / `私のために…ありがとうございます`).
     - After the classmate warmly assures her `委員長はすごいんだから。次のレースは、きっと大丈夫だよ！` (`3172–3176 s`), NTR falls briefly silent, inhales sharply (`はっ！`, `~3177.5 s`), and switches abruptly into an **overly bright, loud, higher-pitched, energetic, forced-cheerful performance** (`ありがとうございます！ よーし、頑張っちゃいますよー！`, `3178–3182 s`, fists raised at her chest).
     - After the classmate walks past and exits (`3188–3190.5 s`), NTR holds her polite smile briefly (`f_0125`, `3190.667 s`), then at `~3191.0–3191.5 s` **her smile vanishes completely**, she turns toward the stairs with knitted brows and solemn shadowed eyes (`f_0138`, `3192.833 s`), and her voice drops completely out of cheerfulness into a **low, hushed, breathy, self-pressured murmur**: `やっぱり…もっと頑張らないと…` (`~3191.5–3194.2 s`).
   - **(b) Lowered hand & facial expression (`6 fps strip [3170.0, 3195.0]`):**
     - `00:52:54.000–00:52:55.833` (`3174.000–3175.833 s`, `#25`–`#36`): NTR's eyes widen slightly with an unsmiling, subtly stricken/burdened stillness as she hears `次のレースはきっと大丈夫だよ！`.
     - `00:52:56.000` (`3176.000 s`, `f_0037.png`): Close-up of her lowered left hand hanging straight and relaxed at her side against her maroon shorts, fingers extended downward past the hem.
     - **`00:52:56.167` (`3176.167 s`, `f_0038.png`)**: **Sudden, sharp involuntary inward finger-clench/spasm**—all four fingers abruptly curl inward upward over the shorts hem (fingernails curling out of sight) and her thumb tenses forward.
     - `00:52:56.333–00:52:57.500` (`3176.333–3177.500 s`, `f_0039`–`f_0046`): Her fingers ease only slightly from peak curl into a **stiff, semi-curled, tense static hold** (clearly more curved/tense than `f_0037`, held completely still for ~1.17 s—**no visible oscillation or trembling**).
     - `00:52:57.667–00:52:58.000` (`3177.667–3178.000 s`, `f_0047`–`f_0049`): Synchronized with her bright recovery gasp (`はっ！`), her arm swings swiftly forward/upward out of close-up as she pumps both fists at her chest.

2. **Summer festival (`[3260.0, 3321.0]`):**
   - **(a) Vocal timing, pitch, and tone:**
     - Haru Urara's `うえっ！？ ふがいあったよ！ ダービーあともうちょっとだったし！` (`3286.0–3290.5 s`; verbatim PGS at `3286.5 s`: `(ハルウララ) / うえっ！？ ふがいあったよ！`): high-pitched, loud, bouncy, fast, wholly earnest and innocently oblivious—played lightly comedic via her literal misparsing of NTR's `ふがいない走り` as `ふがいあった`.
     - Rice Shower's intervention (`3291.5–3304.5 s`): catches NTR's strained forced smile (`うん…そうですね`), pauses with a soft concerned blink/gasp (`あっ`, `3293.0 s`), silences Urara mid-sentence (below), and shifts into a gentle, earnest, tactful higher-soft tone to redirect the conversation (`あの、ライスたち、花火買ってきたんです！ 一緒にやりませんか？`, `3298.5–3304.5 s`).
     - Narita Top Road's sparkler refusal (`3305.0–3311.5 s`, `ありがとうございます。でも、明日の準備があるので、また今度`): polite and outwardly courteous, but audibly subdued, flatter in pitch, hurried, and guarded/stiff compared to her normal warmth; she turns and walks briskly away with a tense worried brow (`3312 s`). Urara breaks the heavy pause comically after chewing (`おいひい！ライスちゃんおかわり！`, `3315.5–3318.5 s`).
   - **(b) Exact food interaction (`[3293.0, 3302.0]`):**
     - As Haru Urara cheerfully continues `次は絶対勝てるよ！だからね—` (`3294–3296.5 s`), Rice Shower's arm enters from screen-right at **`00:54:56.000–00:54:57.500` (`3296.000–3297.500 s`, `f_0013`–`f_0019`, verified native 1080p `f_0018.png`)** and **deliberately shoves her chocolate-dipped carrot-shaped snack on a wooden stick (dark brown chocolate glaze with teal/green sprinkles over an orange carrot tip) straight into Haru Urara's open mouth** to gently hush/cut her off mid-sentence (`んっ—むぐっ！`). Urara's eyes go wide with cheeks puffed around the snack while Rice Shower gives her a serious, urgent glance (`f_0018.png`).

3. **Midnight surf (`[3321.0, 3383.0]`):**
   - **(a) Music & ambient surf:**
     - Continuous night ocean surf (`ザザー…` waves rolling on sand) begins on the cut from Curren Chan's tatami room to the starry beach at `~3334.0 s` and runs continuously through `3383.0 s`.
     - **Music onset:** `~3357.0 s` (right on Admire Vega's first choked `ごめんね…`): sparse, delicate high **solo piano** in a wistful, melancholic minor-leaning mode, joined at `~3358.5 s` (during the white flash into the sunlit flashback) by shimmering ethereal **high strings / airy synth pad** (`3358.5–3378.0 s`), deepening at `~3379.0–3382.5 s` with somber sustained **low strings & resonant piano chord** as the camera tilts to dark ocean water, fading cleanly out at **`~3382.5–3383.0 s`**.
   - **(b) Sister-labelled voice (`(アドマイヤベガの妹)` verbatim PGS at `3350.5 s`):**
     - **Pitch & timbre:** High, bright, light, youthful/childlike younger-sister soprano.
     - **Pacing & affect:** Warm, unhurried, genuinely happy, affectionate, and proud (`よかったね お姉ちゃん / ライバルができて 最高の舞台で一緒に戦えて / すごく楽しそうだった 幸せそうだった / だから 私ね…`)—no anger or hostility.
     - **Stereo placement & reverb/EQ:** Centered in stereo (lossless FLAC L/R RMS: `3349.5–3352.0 s` L=`0.04770` R=`0.04585`; `3352.5–3356.0 s` L=`0.05023` R=`0.04836`; `3360.0–3362.7 s` L=`0.04805` R=`0.04794`; `3362.8–3364.45 s` L=`0.04096` R=`0.03942`), treated with prominent **ethereal hall/dreamlike reverb** (wide diffuse tail, airy upper-mid clarity) contrasting sharply with Admire Vega's dry, close-miked sobbing voice.
   - **(c) Exact overlap/gap check (`[3349.0, 3383.0]`):**
     - Verified both aurally on tight clip `b11_overlap_tight.mp4` (`3361.5–3367.5 s`) and via 20 ms RMS grid on `movie.complete-audio.flac`:
       - Sister-labelled `だから 私ね…` (PGS `3363.5 s`: `幸せそうだった / だから 私ね…`): onset **`~3363.36 s`**, reaching `ね` across **`3364.28–3364.48 s`** (RMS `0.064–0.080`).
       - Admire Vega's frantic, sob-choked `ごめんね` (PGS `3364.5 s` & `3365.2 s`: `(アドマイヤベガ) ごめんね`): onset **`~3364.42–3364.45 s`**, ending **`~3365.08 s`** (peak RMS `0.092`).
       - **Result:** **DIRECT PHYSICAL OVERLAP / MID-PHRASE CUT-OFF WITH ZERO SILENT GAP.** Admire Vega bursts in directly on top of the vowel/reverb tail of the sister's `ね` (minimum RMS between syllables is `0.0466` at `3364.500 s`, well above the `~0.015` ambient/pad floor).

---

## B12 — Lifeguard Tower, Tree-Shadow Posture & Eyecatch #3 (`[3428.0, 3505.0]` s)

**Sources inspected:** `b12_tower1.mp4`, `b12_tower2.mp4`, `b12_tree_ec3.mp4`, `strip_tree` (`3485–3502 s`, 2 fps + native 1080p `f_0013`, `f_0016`, `f_0020`), `strip_ec3` (`3500–3505 s`, 6 fps + native 1080p `f_0013`).

1. **Lifeguard tower (`[3428.0, 3488.0]`):**
   - **Soda-mishap comedy & SFX:** Upbeat, pompous marching-strings comedy motif plays across `~3428.5–3457.0 s` as T.M. Opera O peers through miniature opera glasses (`ふーん…おやおや、困ったものだ！`). Startled by Opera O's arm swing (`3434 s`), Meisho Doto wildly juggles two cans (carrot drink + green/blue `ラムネ王` soda can) with comic clinking/sloshing SFX (`3434–3437 s`). At `3457.0–3457.5 s`, right as Opera O grandly builds to `我が大いなる野望、それは—`, she pops the shaken `ラムネ王` tab (`プシュッ！`), unleashing a massive pressurized geyser of white soda foam directly into her face (`ブシャーーーッ！！`, `3457.5–3461.0 s`) while the comedy music cuts dead on the spray. Opera O sputters wetly (`ぶぶぶぶぶっ！`) through the foam.
   - **Meisho Doto's vocal tone:** Timorous, high-pitched, quivering, and frantically apologetic (`はっ…な、何ですかぁ…？` -> breathless high-speed panic `す、すすすみません！さっき放り投げてしまったそのせいでぇー！あわわわ、ハンカチ、ハンカチ、ハンカチィー！`, `3458–3468 s`), switching instantly to adoring starry-eyed awe (`さすがですぅー！`, `3473 s`) when Opera O poses with a sparkling chime SFX (`キラーン！`, `3469.5 s`, `サイダーも滴るいい僕！`).
   - **T.M. Opera O's vocal register shift & music change:**
     - `3470.0–3488.0 s`: Warm, uplifting heroic brass/strings theme swells gently as Opera O lowers her bravado to a calmer, benevolent reflective register regarding NTR (`とにかく、未来のためにはトップロードさんに輝いていてほしいのさ…まぁ、彼女は問題なさそうだが…`).
     - **`~3489.5–3500.8 s` (sober assessment of Admire Vega):** As Opera O raises her opera glasses again (`3488.5–3489.5 s`), the warm major heroic theme **pivots at `~3489.5 s` into a dark, somber, ominous low-register minor sustained string/cello drone** (`3489.5–3504.0 s`). Opera O's voice drops ALL theatrical flourish into a **low, quiet, grave, clipped, unsmiling mezzo**: `僕に必要な光はもう一つ。だが…彼女はあまりにも危うい` (`3490.5–3499.5 s`), lowering her opera glasses with an unusually serious, troubled gaze (`3496–3500.8 s`).

2. **Tree-shadow cutaway (`[3485.0, 3502.0]`; shot runs `00:58:10.000–00:58:15.8 s` / `3490.0–3495.8 s`):**
   - Verified on native 1080p `strip_tree/f_0013.png` (`3491.0 s`), `f_0016.png` (`3492.5 s`), and `f_0020.png` (`3494.5 s`):
   - **Posture:** Admire Vega sits alone on the shaded ground under dappled green foliage with both knees drawn tightly up in front of her chest (`体育座り`), wearing her red/white tracksuit jacket, maroon shorts, and white sneakers. An open tan/yellow notebook rests balanced across her raised knees.
   - **Exact hand placement/action & visible wrap:** Her **right hand** holds a blue-and-white spouted energy-jelly pouch to her lips (`f_0013`–`f_0016`, lowering it slightly in close-up `f_0020` with tired shadowed eyes and light sweat drops). Her **left hand** reaches down along the outside of her **left lower leg / outer calf**, fingers lightly splayed/pressing gently against the outer calf (`f_0013` vs. `f_0016`, subtle protective/massaging adjustment) immediately above a **visibly wrapped white athletic bandage around her left ankle/lower shin** (her right ankle wears only a short white sock).

3. **Eyecatch #3 (`[3500.0, 3505.0]`):**
   - **Exact PTS:** Starts between `00:58:20.833` (`3500.833 s`, last Opera O frame `#06`) and **`00:58:21.000` (`3501.000 s`, `#07`)**; ends between **`00:58:24.000` (`3504.000 s`, `#25`)** and `00:58:24.167` (`3504.167 s`, cicada on tree trunk `#26`). Duration: **`~3.1–3.2 s`**.
   - **Framing & footwear details (native 1080p `strip_ec3/f_0013.png`):** Letterboxed widescreen (black top/bottom bars), warm golden sunlight from upper right casting curved shadows across a pale wall/floor, `ウマ娘 プリティーダービー ROAD TO THE TOP` logo lower-right. Tight low-angle close-up on the upper cuffs of a single pair of **golden-tan / ochre racing boots** (T.M. Opera O's boots) showing subtle scuff marks, encircled by **dark emerald-green cuff bands** with a **gold-bezeled faceted emerald-green diamond gem** on each front, topped by ornate arched/crossed golden hoop straps.
   - **Synchronized audio:** No jingle or sting. The somber low-string minor chord from Opera O's `彼女はあまりにも危うい` simply sustains and fades gently across `3501.0–3504.0 s`, hard-cutting at `~3504.1 s` to loud summer cicada buzzing.

---

## B13 — Twilight Beach Conversation & Evening BBQ (`[3610.0, 3970.0]` s)

**Sources inspected:** `b13_beach1.mp4`–`b13_beach6.mp4` (`3610–3816 s`), `strip_cap` (`3735–3755 s`, 4 fps + native 1080p `f_0032`), `strip_care` (`3780–3816 s`, 4 fps + native 1080p `f_0065`, `f_0069`, `f_0106`), `b13_bbq1.mp4`–`b13_bbq2.mp4` (`3900–3970 s`), `strip_bbq_bite` (`3900–3915 s`, 4 fps + native 1080p `f_0025`, `f_0036`).

1. **Twilight beach (`[3610.0, 3816.0]`):**
   - **(a) Okita's cap-brim gesture (`[3735.0, 3755.0]`):**
     - At `01:02:21.000–01:02:21.750` (`3741.000–3741.750 s`, `#25`–`#28`), Okita lifts his **left hand** up to lightly pinch/hold the front edge of the brim of his beige flat cap (`f_0032.png` at `3742.750 s`). His face and eyes remain **fully visible and unobstructed** (he does not pull the cap down over his face/eyes). He holds his left hand on the brim across **`3741.500–3752.000 s`** (`#27`–`#69`) while speaking calmly (`確かに怖いよな…でもやっぱり、やめるとは言わないんだな`), then lowers his left arm cleanly back down to his side at **`3752.250–3753.000 s`** (`#70`–`#73`).
   - **(b) Chronological list of EVERY physical contact/care gesture by Okita (`[3780.0, 3816.0]`):**
     1. **Two-handed shoulder hold (already initiated at `~3768.0 s`, held continuously through `3780.0–3794.5 s`):** Okita holds both of NTR's shoulders firmly (left hand with wristwatch on her right shoulder, right hand on her left shoulder; visible through `3780.000–3787.500 s` in over-the-shoulder two-shot `#01`–`#31` and continuing until he lifts his hand).
     2. **Gentle left-thumb tear wipe on right cheek/under-eye (`01:03:15.000–01:03:18.500` / `3795.000–3798.500 s`, native 1080p `f_0065`, `f_0069`):** At `3795.000–3795.500 s` (`#61`–`#63`), Okita raises his **left hand** (wristwatch visible on left wrist in `f_0069.png`); across **`3795.750–3797.500 s`** (`#64`–`#71`), he gently brushes away the tear under NTR's **right eye / across her right cheek** with the pad of his **left thumb**, then lowers his hand (`3797.750–3798.500 s`, `#72`–`#75`).
     3. **Gentle left-hand head rest / pat (`01:03:25.250–01:03:26.500+` / `3805.250–3806.500+ s`, native 1080p `f_0106`):** After NTR bows her head and cries into her own hands (`3798.750–3803.500 s`), Okita reaches forward and gently places/rests his **left hand** (wristwatch visible) atop the crown of her bowed head (`3805.250–3806.500 s`, `#102`–`#107`) right before the cut to their wet-sand reflection at `3806.750 s` (`#108`). *(No hug occurs.)*
   - **(c) Vocal pacing, pauses, breaths, overlaps, crying onset, Okita's cadence, surf & music (`[3610.0, 3816.0]`):**
     - **Ambient & music arc:** Continuous gentle twilight surf (`ザザー…`) spans the entire scene (with faint evening insects/birds at `3610–3628 s`). **No music** plays across `3610–3663.5 s`. At **`~3664.0 s`**, right after Okita's quiet blunt question `じゃあ、なんで今そんな顔してるんだ` (`3659.5–3662.5 s`), delicate solo piano enters over NTR's startled gasp seeing her reflection in the tide (`3665–3667 s`). Warm strings join around `~3685 s`, building slowly through her confession (`3690–3738 s`), softening slightly under Okita's reflective beat (`3740–3755 s`), and then surging into a lush, soaring, heartfelt **piano + full orchestral strings crescendo** across `3768–3814 s`, fading cleanly as the wet-sand reflection fades to black at `3815.0 s`.
     - **NTR vocal arc & crying onset:** Begins with overly bright, rapid forced-cheerful deflection (`3625–3658 s`, nervous little laugh `えへっ…何言ってるんですか`), cracks after seeing her reflection into shaky, hesitant, breathy pauses (`3669–3678 s`), tightens into trembling tearful confession (`怖いんです…`, `3690–3737 s`, audible quivering breaths), voice breaking high with tears welling at **`~3731–3738 s`** (`こんな弱い私、応援してもらう資格、ありません！`), audible stifled sobbing inhales at `3747–3749 s`, quiet tearful plea (`3778–3783 s`), choked `トレーナーさん…` (`3792.5 s`), and finally **full unrestrained weeping/bawling** beginning at **`~3799.0 s`** (`ごめんなさい…` dissolving into loud, cathartic open sobs across `3803–3814 s`).
     - **Overlap & Okita's cadence:** Okita speaks in a steady, low, grounded, unhurried baritone with patient listening pauses (`3613 s`, `3659 s`, `3680 s`, `3741 s`, `3754–3776 s`). At **`~3783.2 s`**, Okita **warmly interrupts/overlaps** NTR mid-sentence (`みんなもう応援したくな—` / **`応援するさ！`**) with firm, resonant conviction, softening into tender fatherly gentleness on `お前さんはよくやった` (`3797.0 s`).

2. **Evening BBQ & starry sky (`[3900.0, 3970.0]`):**
   - **(a) Food bitten & expression (`[3900.0, 3915.0]`):** A braided classmate picks up a **whole grilled/charred orange carrot (`焼きニンジン`)** with grill marks and green leafy stem using chopsticks and offers it (`3902–3905 s`). At **`01:05:06.000–01:05:06.750` (`3906.000–3906.750 s`, native 1080p `f_0025.png`)**, NTR leans in and visibly bites right off the tip of the **whole grilled carrot** (tiny sauce droplets flying onto her cheek), chewing with brightening eyes, rosy blush, and a softly delighted, warmly surprised smile (`おいしい〜！`, `3908–3909.5 s`, `f_0036.png`).
   - **(b) Vocal comparison of `頑張ります` repetitions & laughter (`[3920.0, 3960.0]`):**
     - Rep 1 (`~3940.0–3941.8 s`, `私、頑張ります！`): clear, earnest, bright, slightly breathless sincerity.
     - Rep 2 (`~3942.0–3944.0 s`, `いっぱい、頑張りますから！`): higher pitch, eagerly hurried, warmly flustered enthusiasm.
     - Rep 3 (`~3944.5–3946.5 s`, `うん！頑張ります！`): loudest, crispest, punchy upbeat resolve with emphatic nod.
     - Immediately followed by a classmate's cheerful tease (`委員長、語彙ー！`, `~3947.5 s`) and an affectionate, warm burst of group laughter (`3948.5–3951.5 s`).
   - **(c) Music & ambient across `[3950.0, 3970.0]`:**
     - Under the laughter and tilt up to the starry night sky (`3950–3952 s`), the warm **major-mode piano + lush strings** BBQ encouragement cue continues **unbroken**, flowing at `~3952.0 s` into a bright, tender, hopeful **major-key piano + gentle strings + light bell/celesta-like sparkle melody** over the signed cheering board (`トプロちゃんへ ファイトー!!`, `3952–3955 s`), NTR's balcony resolve (`次のGIIで またアヤベさんとぶつかる…私、頑張れる！`, `3955–3969 s`), and **fading cleanly out at `~3969.5–3970.0 s`** on the cut to black into B14.

---

## B14 — Foggy Dream, Waking Bandage & Vocal Delivery (`[3970.0, 4048.0]` s)

**Sources inspected:** `b14_dream.mp4` (`3970–4015 s`), `b14_wake.mp4` (`4015–4048 s`), `strip_dream` (`3970–4015 s`, 1 fps + native 1080p `f_0005`, `f_0011`, `f_0039`, `f_0041`, `f_0043`), `strip_wake` (`4015–4048 s`, 2 fps), native PGS PNGs (`pgs_dream_kikka`, `pgs_wake_laugh`, `pgs_wake_batsu`, `pgs_wake_kowashite`).

1. **Foggy dream (`[3970.0, 4015.0]`):**
   - **Visual framing:**
     - `3970.0–3974.5 s` (`f_0001`–`f_0005`): Fades from black into dense pale-grey fog over dark green grass, framed at ground level looking **between two bare lower legs and bare feet** standing upright in foreground left/right, framing **prone Admire Vega** in the background lying face-down in the grass (wearing her red/white tracksuit jacket & maroon shorts).
     - `3974.5–3979.5 s` (`f_0006`–`f_0010`): Oval blurred-edge **1st-person blinking POV** from prone Admire Vega looking up at the standing figure's **bare lower shins and bare feet** in the foggy grass (blinks black at `3977 s`).
     - `3979.5–3985.5 s` (`f_0011.png`): High-angle 3/4 wide shot revealing **both figures**: on screen-left stands the **sister figure** seen from behind/3/4-back (identical brown hair, white ponytail ribbon, blue-and-white star cover on right ear, Tracen Academy purple/white winter sailor uniform, hands clasped neatly behind her back, legs cropped below the skirt at mid-thigh though bare lower legs/feet are shown before & after), gazing down at **prone Admire Vega** sprawled face-down on the foggy grass in her red/white tracksuit, white sneakers, and white bandage on her left lower leg.
     - `3985.5–3988.5 s` (`f_0017`–`f_0019`): Ground-level profile close-up of prone Admire Vega whispering `ごめん…`.
     - `3988.5–3993.0 s` (`f_0020`–`f_0024`): Returns to **1st-person oval blinking POV** of the sister's bare lower legs and bare feet as eyelids slowly close to complete black (`3992.5–3994.5 s`).
   - **Audio floor & sister-labelled voice comparison vs. B11:**
     - **Silence/ambient floor (`3970.0–3994.5 s`):** Complete **musical silence**—only a faint, hollow, muffled dreamlike empty-air floor (no surf, no crickets until waking at `3995.0 s`).
     - **Sister-labelled voice on `でも お姉ちゃんの脚は / 菊花賞までで…` (`3989.0–3992.5 s`, verbatim PGS `pgs_dream_kikka.png` at `01:06:31.500`; audio begins with a light casual `あ、でも…`):** Retains the **exact same bright, young, innocent soprano pitch/timbre and prominent ethereal hall reverb** as B11's midnight voice, delivered in a **chillingly casual, light, gentle, matter-of-fact, non-malicious tone** (zero anger, zero ominous vocal distortion—its eeriness comes entirely from sounding just as sweet and casual as in B11 against dead silence).

2. **Waking outside tent (`[4015.0, 4048.0]`):**
   - **(a) Bandaged leg (native 1080p anatomy verification):**
     - **EXCLUSIVELY HER LEFT LEG (`左脚`)** wears the white cloth bandage/wrap (wrapping from ankle halfway up the lower calf).
     - Verified across three independent native 1080p shots:
       1. `strip_dream/f_0039.png` & `f_0041.png` (`4008.0–4010.0 s`): Overhead shot of Admire Vega lying **face-down (prone)** on the yellow sleeping pad outside her tent (backs of knees & shoe heels facing upward, head toward top of frame): screen-left = **left leg** (wrapped in tall white bandage); screen-right = **right leg** (plain short white sock, NO bandage).
       2. `strip_dream/f_0043.png` (`4012.0 s`): Flashback of Admire Vega wrapping her own bare foot/ankle on dark grass: big toe is on screen-left (medial) and little toe on screen-right (lateral) with sole angled toward viewer = anatomically her **left foot/ankle**.
       3. Matches `strip_dream/f_0011.png` (`3980.0 s`) and B12 `strip_tree/f_0013.png` (`3491.0 s`) identically.
   - **(b) Vocal delivery of laugh & spoken lines (verbatim PGS verified):**
     - `4017.0–4021.0 s` (`pgs_wake_laugh.png`: `フッ アハハ アハハハ…`): Starts with a tiny, dry breathy scoff/chuckle (`ふっ…`) lying on her stomach, then rolls onto her back flinging both arms wide open into a **high, airy, slightly brittle, hollowly relieved laugh** (`アハハッ、アハハハハ…ふぅー…`)—breathless and fragile rather than joyful.
     - `4022.0–4026.0 s` (`pgs_wake_batsu.png`: `なあんだ / ちゃんと罰があったのね`): Quiet, soft, breathy, eerily smiling tone of strange relief/acceptance.
     - `4026.5–4029.0 s` (`pgs_wake_kowashite.png`: `いいよ 壊して`) through `4044.5 s` (`菊花賞が最後だというのなら、それでいい…勝利も、歓声も、すべてあなたのもの。あなたのために勝つから。全部あげるから`): **Whisper-soft, flat-calm, gentle yet chillingly fatalistic resignation**—low unhurried mezzo, devoid of tears or panic, ending on a faint frail exhale.
   - **(c) Direct music comparison (`[4015.0, 4048.0]` vs. `[3950.0, 3970.0]`):**
     - **DIFFERENT CUE AND MELODY.** Across `4015.0–4018.5 s` there is no music (faint night crickets/outdoor ambience only). At **`~4018.5 s`** (as Admire Vega laughs), a **completely separate, sparse, melancholic minor-mode solo acoustic piano** enters with slow fragile arpeggiated figures and yearning minor chords (underpinned very faintly by soft dark sustained strings around `4027–4045 s`, fading out on a quiet piano cadence at `~4047.5 s`). It shares neither the bright major mode nor the melody of NTR's hopeful BBQ/balcony piano+strings cue in `[3950.0, 3970.0]`.

---

## B15 — Autumn Kyoto Race, Tunnel Confrontation, Mountain Road & Vending Machine (`[4049.0, 4499.5]` s)

**Sources inspected:** `b15_race1.mp4`, `b15_race2.mp4`, `b15_tunnel.mp4`, `b15_tv.mp4`, `strip_shock` (`4075–4092 s`, 6 fps), `strip_board_cheek` (`4100–4133 s`, 3 fps + native 1080p `f_0003`, `f_0040`), `strip_tunnel6fps` (`4148–4176 s`, 6 fps + native 1080p `f_0066`), `pgs_tunnel` (`4138–4155 s`, 1 s step + native 1080p `pgs_008`), `pgs_tv_g2`, `pgs_tunnel_ayabe1`, `pgs_tunnel_ayabe2`, `b15_mtn1.mp4`, `b15_mtn2.mp4`, `pgs_mtn/okita`, `pgs_mtn/ntr`, `b15_vend1.mp4`–`b15_vend3.mp4`, `b15_door.mp4`.

1. **Autumn Kyoto race (`[4049.0, 4176.0]` & TV clip `[4225.0, 4231.0]`):**
   - **(a) Proper race title check & verbatim venue/race-number/grade inventory:**
     - **NO proper race title ever appears visually or is ever spoken** anywhere across `[4049.0, 4176.0]` or `[4225.0, 4231.0]`.
     - Verbatim text shown/spoken:
       - Trackside green display (`4089–4093 s`, `4122–4125 s`): `URA / Umamusume Racing Association / KYOTO RACE COURSE`
       - Result board (`4100.0–4102.333 s`): `京都 11R`
       - Race announcer audio (`4053–4101 s`): calls `第4コーナーを回っていきます`, `ダービーの再現になるか`, `ダービーと同じ結果になってしまった`, `勝ったのはアドマイヤベガ！` (never names the race).
       - TV interview audio & verbatim PGS (`4227.5 s`, `pgs_tv_g2.png`): `ダービーに続いて先日のGⅡでも / アドマイヤベガさんに` (`先着を許していますが…`) — grade `GⅡ` only, no proper race title.
   - **(b) `京都 11R` result board (native 1080p `strip_board_cheek/f_0003.png`) & runner-to-bib bindings:**
     - Header: **`京都 11R`**
     - Rows & margins:
       - `Ⅰ` (1st): **`11`** — **Admire Vega** (confirmed via red bib `#11 アドマイヤベガ` onscreen during race & tunnel)
       - `Ⅱ` (2nd): **`8`** — **Narita Top Road** (confirmed via red bib `#8 ナリタトップロード` onscreen during race & tunnel) | margin 1st→2nd: **`クビ`**
       - `Ⅲ` (3rd): **`4`** | margin 2nd→3rd: **`1 1/2`**
       - `Ⅳ` (4th): **`1`** | margin 3rd→4th: **`1 1/4`**
       - `Ⅴ` (5th): **`5`** | margin 4th→5th: **`ハナ`**
     - Finish time: **`タイム 2.12.3`**
     - Going labels: **`芝 良`** / **`ダート 良`**
   - **(c) Shock cut & 1st-person chase shot (`[4075.0, 4092.0]`):**
     - `01:08:02.000–01:08:04.333` (`4082.000–4084.333 s`, `strip_shock` `#43`–`#57`): **Black-void-background shock close-up** (not a blank black frame, rather NTR's stunned wide-eyed face isolated against a pitch-black void background behind/left of her) right as `#11` surges past, paired with a sharp musical suspension/drop and startled gasp (`はっ…！`).
     - `01:08:04.500–01:08:06.833` (`4084.500–4086.833 s`, `#58`–`#72`): Cuts directly into a **1st-person POV chase shot** from NTR's viewpoint—her own right hand/arm pumps in foreground-right across the turf while she stares straight at `#11 アドマイヤベガ` pulling ahead along the outer rail.
   - **(d) Post-race cheek gesture & foley (`[4100.0, 4133.0]`):**
     - At **`01:08:33.000–01:08:33.333` (`4113.000–4113.333 s`, native 1080p `strip_board_cheek/f_0040.png`)**, with tears still glistening at her eyes after saying `よしっ！`, NTR raises **both open palms** and **simultaneously slaps both of her own cheeks** with a quick squinted wince (`んっ！`) and a **crisp, distinctly audible double-cheek slap foley (`パンッ！`)**, immediately lowering her hands into fierce determination (`まだまだ！`).
   - **(e) Tunnel challenge Japanese address & verb politeness (`[4133.0, 4155.0]`, verbatim PGS + audio):**
     - `4134.0 s`: `アヤベさん！`
     - `4138.0–4140.0 s`: `やっぱり アヤベさんは強いですね` — address **`アヤベさん`**, polite **`ですね`**
     - `4141.0–4142.0 s`: `すごく悔しいです` — polite **`です`**
     - **`4144.0–4148.0 s` (`pgs_008_4145.000.png`):** **`だからこそ あなたと / また 勝負がしたい`** — switches to second-person **`あなた`** AND drops `です/ます` into **plain form `勝負がしたい`** (identical in PGS & spoken audio!)
     - `4150.0–4153.0 s`: `菊花賞は もっといい走りを / してみせますから！` — returns to polite **`ます` form (`してみせますから！`)**
     - *(Admire Vega's reply at `4163–4169 s`, `pgs_tunnel_ayabe1/2.png`: `(アドマイヤベガ) / あなたの走りなんて どうでもいい` -> `私は ただ勝つだけ`)*
   - **(f) High-density 6 fps cut sequence, eye graphic color, wide holds & audio (`[4148.0, 4176.0]`):**
     - **Cut sequence (`strip_tunnel6fps`):**
       1. `4148.000–4149.333 s` (`#01`–`#09`): Close-up of NTR's clenched right fist.
       2. `4149.500–4153.000 s` (`#10`–`#31`, **dur ~3.67 s**): **Deep-focus wide tunnel hold #1** (behind NTR `#8` in daylight looking down dark tunnel to distant Admire Vega `#11`).
       3. `4153.167–4155.500 s` (`#32`–`#46`, dur ~2.50 s): Rear medium shot of Admire Vega in dark tunnel turning her head over her right shoulder (`4154.5–4155.5 s`).
       4. `4155.667–4157.333 s` (`#47`–`#57`, dur ~1.83 s): Front medium shot of NTR startled (`はっ…！`).
       5. `4157.500–4159.833 s` (`#58`–`#72`, dur ~2.50 s): Extreme tight profile close-up of Admire Vega's **right eye**—**vivid electric cyan-blue / bright cobalt-blue flame aura** erupts horizontally across her eye and temple (native 1080p `f_0066.png`: glowing ice-cyan core around iris/sclera trailing saturated cobalt/azure blue flame wisps; no purple or red).
       6. `4160.000–4162.000 s` (`#73`–`#85`, dur ~2.17 s): Close-up of stunned NTR, sweat bead sliding down left cheek.
       7. `4162.167–4166.000 s` (`#86`–`#109`, **dur ~4.00 s**): **Deep-focus wide tunnel hold #2** (behind blurred dark foreground-right Admire Vega looking up the tunnel toward tiny distant NTR silhouetted in blinding white daylight at tunnel mouth; `あなたの走りなんて どうでもいい`).
       8. `4166.167–4170.000 s` (`#110`–`#133`, dur ~4.00 s): Return to tight profile close-up of Admire Vega's eye blazing with upward-licking **electric cyan/cobalt-blue flame** (`私は ただ勝つだけ`), turning away at `4169.8–4170.0 s`.
       9. `4170.167–4174.500 s` (`#134`–`#160`, **dur ~4.50 s**): **Deep-focus wide tunnel hold #3** (behind NTR `#8` watching Admire Vega `#11` recede deep into total tunnel darkness), fading to black across `4174.667–4175.000 s` (full black by `4175.167 s`, `#164`).
     - **Exact audio behavior:** Warm uplifting orchestral cue runs `4148.0–4157.4 s` and then suffers an **ABRUPT HARD CUTOFF (NOT a fade)** at **`~4157.5 s`** locked to the cut to Admire Vega's blue-flame eye (`#58`), replaced instantaneously by a **deep sub-bass boom + icy roaring flame flare SFX (`ボォォッ`)**, followed across `4158.0–4175.0 s` by an **ominous low ambient drone, cavernous sparse single minor piano notes**, and echoing footsteps (`4170.0–4174.5 s`).

2. **Mountain road (`[4280.9, 4349.0]` — verbatim PGS + audio):**
   - **Okita's Kikuka Sho tactical plan (`4299.5–4323.5 s`, internal monologue while pacing NTR uphill in his car):**
     - `(沖田トレーナー) 菊花賞は体力勝負だ`
     - `長距離を走り抜くだけのスタミナ / そして`
     - `今までと同じ末脚勝負をしてちゃ / アドマイヤベガには勝てない`
     - `なら リスクを取ってでも / こっちがペースを握る`
     - `可能ならロングスパートで / 持続力の勝負に持ち込む`
     - `今まで俺たちが積んできた / 走りとは違うが これが最善`
   - **Narita Top Road's response:**
     - On the mountain road (`4288–4296 s`), she answers Okita's pacing shouts only with breathless determined `はいっ！` / `はいっ！`.
     - Cutting directly to the campus vending machine (`4332.5–4346.5 s`), she reflects directly on the tactical plan in quiet troubled internal monologue (verbatim PGS):
       - `(ナリタトップロード) 相手に / 得意な走りをさせないための作戦`
       - `今までと同じ走りをしても`
       - `アヤベさんにも / オペラオーちゃんにも勝てない`
       - `分かってる`
       - `分かってるけど…`
       - `私は…`

3. **Vending machine & office doorway (`[4320.0, 4499.5]`):**
   - **(a) T.M. Opera O vocal register contrast & music:**
     - `4326–4361 s`: Quiet autumn ambience, no music during NTR's doubt and Opera O's playful cold-can cheek prank (`どっしりしたキャロット`). At **`~4362.0 s`**, gentle solo piano + warm strings enter, expanding dynamically through Opera O's grandiose theatrical rant (`4368–4415 s`), then dropping cleanly to delicate reflective solo piano (`~4416–4445 s`) as NTR asks whether Opera O ever doubts herself.
     - **On `あるはずがないだろう` (`4445.5–4447.5 s`):** Exhales a confident scoff (`ふっ`), snaps eyes open, and delivers the line in a **loud, ringing, bold, proudly theatrical-declarative register** launching straight into her sunlit Overlord proclamation (`なぜならば僕の前には 果てなく伸びる覇王への道がある！`) backed by a grand, luminous **major-mode piano + sweeping strings swell** (`4446–4465 s`).
     - **On her closing question (`4466.5–4472.5 s`, `君には行くべき道が見えていないのかな…トップロードさん`):** Pauses while walking away, looks back over her shoulder with a soft warm smile, and drops ALL theatrics into a **quiet, gentle, restrained, earnest, sincere conversational register** (lower volume, unhurried, personal) as the orchestral swell subsides to sparse, tender solo piano chords that fade out gently around `~4477 s`.
   - **(b) Office doorway (`[4477.0, 4499.5]`):**
     - **Shown:** Cuts at `~4478.0 s` to Okita's desk laptop replaying the Kyoto race video (announcer audio audible); Okita studies the tape pensively in golden late-afternoon sun. At `4483.5 s`, NTR slides the office door open loudly (`ガラッ！`), stands in the doorway, marches briskly up to his desk (`4488–4491 s`), and leans slightly forward with both fists clenched resolutely at her chest; Okita looks up with quiet surprised attention (`4496–4497.5 s`). Hard cut at `~4498.0 s` to starry night sky with rustling wind.
     - **Spoken:** NTR: `トレーナーさん！` (`4483.5 s`) → Okita: `お、おう。どうした？` (`4490.0 s`) → NTR: `お願いがあります。菊花賞のことなんですけど…` (`4492.5–4495.5 s`) → Okita: `ん…？` (`4496.5 s`).
     - **Withheld:** **The substance of NTR's Kikuka Sho request/tactical proposal is completely withheld**—the scene cuts away immediately before she states what she wants to ask.

---

## B16 — CRITICAL: Courtyard Confrontation & Eyecatch #4 (`[4500.0, 4736.0]` s)

**Sources inspected:** `b16_1.mp4`–`b16_6.mp4` (`4500–4736 s`), six 8 fps hand-contact strips (`strip_c1_grab` `4581.5–4586.5 s`, `strip_c1_slap` `4600.5–4605.5 s`, `strip_c2_grab` `4635.5–4641.5 s`, `strip_c2_bags` `4649.5–4656.5 s`, `strip_c2_hold` `4676.5–4682.5 s`, `strip_c2_rel_bow` `4707.5–4716.0 s`, inspecting native 1080p `f_0016`, `f_0030`, `f_0018`, `f_0022`, `f_0036`, `f_0015`, `f_0020`, `f_0021`, `f_0037`, `f_0040`, `f_0043`), 35 native PGS bitmaps across `[4549.0, 4707.0]` (`pgs_courtyard`), `strip_ec4` (`4724–4736 s`, 6 fps + native 1080p `f_0018`, `f_0030`), and native color-audited 1080p stills `boot_card_4733.png` (+ zoomed crop `boot_card_4733_center_crop.png`) vs. `boot_card_2064.png`.

1. **Every physical hand contact in exact chronological order (`[4558.0, 4724.0]`):**
   - **Contact Event #1 (`01:16:22.750–01:16:43.000` / `4582.750–4603.000 s`, dur ~20.25 s):**
     - **Initiation & geometry:** Initiated gently by **Narita Top Road** (`strip_c1_grab` `#10`–`#18`, `4582.625–4583.625 s`, native 1080p `f_0016`, `f_0030`). NTR steps up and **encloses Admire Vega's single RIGHT hand (`右手`) inside BOTH of NTR's hands (`両手`)**, lifting it warmly between them at chest height (`4584.750–4602.750 s`). Admire Vega's dark navy schoolbag is partially visible hanging on her right side/underarm.
     - **Recipient reaction:** Admire Vega gasps startled (`あっ`, `4583.8 s`), remains frozen and passive without pulling away or gripping back across `4583–4601.5 s`, then her fingers tense/shift inside NTR's hands (`4601.625–4602.750 s`, `strip_c1_slap` `#10`–`#19`).
     - **Violent termination & foley:** At **`01:16:42.875–01:16:43.375` (`4602.875–4603.375 s`, `strip_c1_slap` `#20`–`#24`, native 1080p `f_0022.png`)**, Admire Vega **violently rips/flings her right arm outward and swats/slaps NTR's hands away** at high velocity (`やめてっ！！`), knocking NTR half a step backward with both arms thrown wide, synced with a **loud, sharp audible slap/cloth-whip foley (`バシッ！`)**.
   - **Contact Event #2 (`01:17:17.750–01:18:30.125` / `4637.750–4710.125 s`, dur ~72.38 s):**
     - **Initiation (single-hand grab):** After Admire Vega walks past (`4628–4637 s`), NTR clenches her left fist (`4631–4633 s`), runs forward, and at **`01:17:17.750` (`4637.750 s`, `strip_c2_grab` `#19`)** grabs **Admire Vega's trailing LEFT hand (`左手`)** with **NTR's RIGHT hand (`右手`)**—accompanied by an audible quick grip/cloth foley (`パシッ`) and Admire Vega's startled grunt (`っ！`) as she halts dead and snaps her head back (`#21`–`#29`). Confirmed as a **single-hand-to-single-hand clasp** in `strip_c2_grab/f_0036.png` (`4639.875 s`).
     - **Transition to two-handed hold & schoolbag/charm props:** By **`01:17:30.500` (`4650.500 s`, `strip_c2_bags` `#09`, native 1080p `f_0015.png`)**—and held continuously in close-up across `4678.125–4680.750 s` (`strip_c2_hold/f_0020.png`) through release—**NTR encloses Admire Vega's single LEFT hand (`左手`) inside BOTH of NTR's hands (`両手`)** (NTR's left hand gently over the back/side of Admire Vega's hand, NTR's right hand supporting underneath/around her palm). Visible props (`f_0015.png`): Admire Vega holds her dark navy schoolbag strap on her right shoulder with her right hand; NTR carries her dark navy schoolbag on her left shoulder decorated with a **white plush rabbit-eared teru-teru-bozu/mascot charm (purple bow) paired right beside a small orange carrot charm with green leaves**.
     - **Recipient reaction:** Admire Vega **neither slaps away nor reciprocates**—throughout the entire 72.4 s hold, her left hand stays completely still, slack, open, and unmoving inside NTR's hands (`f_0020.png`, `f_0021.png`).
     - **Release mechanics:** **Initiated gently by NTR.** Across **`01:18:29.625–01:18:30.125` (`4709.625–4710.125 s`, `strip_c2_rel_bow` `#18`–`#22`, native 1080p `f_0021.png`)**, NTR softly loosens and slides both of her hands backward off Admire Vega's fingertips (last fingertip contact breaks between `4710.000 s` and `4710.125 s`), leaving Admire Vega's passive open left hand suspended motionless in mid-air (`4710.250–4710.875 s`, `#23`–`#28`).
     - **Departure bow check:** **YES.** After stepping back and lifting her right hand to her bag strap (`4711.0–4712.0 s`, `f_0037.png`), between **`01:18:32.125` and `01:18:32.875` (`4712.125–4712.875 s`, native 1080p `f_0040.png`, `f_0043.png`)**, Narita Top Road performs a **modest, polite respectful head-and-shoulders bow (`会釈`)** toward Admire Vega before straightening (`4713.0–4713.5 s`) and walking calmly past her down the courtyard (`4713.625–4715.875 s`).

2. **Exact Japanese address terms, verb politeness forms & vocal delivery (`[4542.0, 4708.0]`):**
   - **Complete verbatim inventory of Narita Top Road's lines (Blu-ray PGS + audio):**
     - `4543.0 s`: `アヤベさん！`
     - `4549.0 s`: `私 アヤベさんに / お伝えしたいことがあって` (**`アヤベさん`**, non-final)
     - `4552.0 s`: `どうしても / 今 言っておきたくて` (non-final)
     - `4560.0 s`: `菊花賞 / クラシック最後のチャンスで`
     - **`4563.5 s` (`pgs_4563.5.png`):** **`私 あなたに勝ちます！`** — second-person **`あなた`**, polite **`勝ちます`**
     - `4569.0–4571.5 s`: `(ナリタトップロード) / 今まで何度も負けて` → `悔しくて / 泣いちゃったこともありましたけど` (polite **`ありましたけど`**)
     - `4575.0 s`: `ずっと憧れてたアヤベさんに / どうしても追いつきたくて` (**`アヤベさん`**)
     - `4579.5 s`: `アヤベさんは誰が相手でも / 関係ないって言ってましたけど` (**`アヤベさん`**, polite **`言ってましたけど`**)
     - `4582.5–4588.0 s`: `私は…` → `アヤベさんは私の目標で / ライバルなんです！` (**`アヤベさん`**, polite **`なんです`**)
     - `4594.5–4596.0 s`: `(ナリタトップロード) / だから 菊花賞` → `私らしく走って 絶対 勝ちます` (polite **`勝ちます`**)
     - `4598.0 s`: `アヤベさんを超えてみせます！` (**`アヤベさん`**, polite **`超えてみせます`**)
     - **`4641.0 s` (`pgs_4641.0.png`):** **`私は あなたと走りたい`** — second-person **`あなた`**, **PLAIN form `走りたい`** (no `です`!)
     - `4645.0–4647.5 s`: `私は アヤベさんと一緒に走るのが` → `楽しいです！` *(Note: PGS reads `楽しいです！`, spoken audio `楽しいんです！`)* — (**`アヤベさん`**, polite **`です`**)
     - `4651.0–4653.0 s`: `(ナリタトップロード) / ダービーのあと` → `あの時の映像を / 何度も見返しました` (polite **`見返しました`**)
     - `4657.0 s`: `最初は見るのも怖かったです` (polite **`怖かったです`**)
     - `4662.5–4664.5 s`: `私は自分の走りを / 完璧にやり遂げたのに` → `アヤベさんには勝てなかったから` (**`アヤベさん`**, plain causal `勝てなかったから`)
     - `4668.5 s`: `でも アヤベさんの走りは / 本当に すごいんです` (**`アヤベさん`**, polite **`すごいんです`**)
     - `4673.0 s`: `強くて きれいで / すごく楽しそうに走っていて` (non-final)
     - **`4679.0 s`:** **`(ナリタトップロード) / 私も あんなふうに走りたい`** — **PLAIN form `走りたい`** (no `です`!)
     - `4683.0 s`: `アヤベさんと一緒に これからも` (**`アヤベさん`**)
     - `4690.5 s`: `私 アヤベさんの / 一番のライバルになりたいんです` (**`アヤベさん`**, polite **`なりたいんです`**)
     - `4704.5–4707.0 s`: `だったら / 必要だって思わせてみせます` → `菊花賞で` (polite **`思わせてみせます`**)
   - **Address & politeness summary:** NTR uses **`あなた`** exactly **twice** (`4563.5 s` `私 あなたに勝ちます！` and `4641.0 s` `私は あなたと走りたい`), while using **`アヤベさん`** everywhere else (**11 times** including opening call). She maintains polite `です/ます` throughout except for **two deliberate drops into plain `〜たい` desire form** (`私は あなたと走りたい` at `4641.0 s` and `私も あんなふうに走りたい` at `4679.0 s`), plus non-final/causal clauses.
   - **Admire Vega's verbatim PGS lines (`4556–4701.5 s`):** `何？` (`4556 s`), `やめて！` (`4603.0 s`), `(アドマイヤベガ) / あなたは まぶしすぎるの` (`4608.5 s`), `あなたが近づいてくると / 星が見えなくなってしまう` (`4614.0 s`), `私は もう / 間違えるわけにはいかないの` (`4619.5 s`), `私に構わないで もう二度と` (`4625.0 s`), `(アドマイヤベガ) / 私には必要ない そんなもの` (`4699.5–4701.5 s`).
   - **Vocal delivery & turn-taking:** **Zero overlapping speech** across the courtyard confrontation (strictly clean turn-taking separated by breath intakes and stunned gasps). NTR moves from breathless urgency (`4542–4553 s`), through clear luminous conviction (`4560–4599 s`), into fierce urgent passion (`4640–4648 s`), softening into radiant, heartfelt, warm sincerity (`4651–4693 s`) and quiet smiling confidence (`4703–4707.5 s`). Admire Vega moves from terse guarded quiet (`何？`), to a **raw, explosive, voice-cracking shout** (`やめてっ！！`, `4603.0 s`), collapsing into a **trembling, tear-choked, strained breathless plea** (`あなたはまぶしすぎるの…星が見えなくなってしまう…私に構わないで、もう二度と`, `4606–4627 s`), and finally a **low, quiet, brittle, hollow monotone** (`私には必要ない、そんなもの`, `4698–4702 s`).

3. **Complete music cue arc (`[4500.0, 4736.0]`):**
   - `4500.0–4516.0 s`: **No music** — courtyard fountain rushing water and echoing footsteps only.
   - `~4516.0–4540.5 s`: Fragile, somber **solo minor piano** (Admire Vega's tragic theme) enters as she sits on the fountain rim holding her left leg (`これは罰…`), breaking/fading cleanly on NTR's sprinting footsteps (`4540.5 s`).
   - `4540.5–4552.5 s`: Ambient fountain/footsteps/panting only (no music).
   - `~4552.5–4603.0 s`: Quiet, tense-yet-earnest **solo cello/strings + delicate piano** enters, building gradually in emotional warmth and urgency through NTR's `私、あなたに勝ちます！` and `アヤベさんを超えてみせます！`.
   - `~4603.0–4638.0 s`: Cuts/pulls back abruptly on Admire Vega's violent slap `やめて！` (`4603.0 s`) into sparse, heartbroken **high solo violin/strings + fragile piano** underneath Admire Vega's trembling plea (`あなたはまぶしすぎるの…`) and departure.
   - `~4639.0–4696.5 s`: As NTR grabs her hand (`4637.75 s`), gentle earnest piano + strings re-enter (`4639–4648 s`), dipping briefly at `~4649 s` and then **swelling continuously into a luminous, soaring, major-leaning full-strings + piano emotional climax** across `4650–4696 s` (peaking at `4691–4696 s` on `一番のライバルになりたいんです！`).
   - `~4697.0–4715.8 s`: Drops cleanly down to quiet, delicate, tender **solo piano** across Admire Vega's `私には必要ない、そんなもの`, NTR's `菊花賞で`, the gentle release (`4710 s`), NTR's bow (`4712 s`), and departure—**final resonant solo piano notes fade out completely at `~4715.5–4716.0 s`**.
   - `4716.0–4733.8 s`: **Complete musical silence** — night courtyard wind/air ambience and faint fountain sound only through the receding walk, twin-shadow pan, loafer hold, and Eyecatch #4, hard-cutting at `~4733.8 s` to bright daytime Kikuka Sho stadium ambience.

4. **Shadow / loafer / Eyecatch #4 transition (`[4724.0, 4736.0]`):**
   - **Shadows behind Admire Vega (`01:18:45.167–01:18:47.667` / `4725.167–4727.667 s`, native 1080p `strip_ec4/f_0018.png`):** High-angle shot panning down to solitary Admire Vega standing on the brightly lit stone walkway—flanked by two courtyard lamps, **two symmetrical diverging V-shaped cast shadows** (twin silhouettes complete with pointed ear-shapes) splay backward/outward toward upper-left and upper-right across the paving stones behind her.
   - **Loafer hold & lighting boundary (`01:18:47.833–01:18:50.667` / `4727.833–4730.667 s`, exact hold duration `~3.00 s`, native 1080p `strip_ec4/f_0030.png`):** Ground-level close-up of Admire Vega's dark brown/maroon Mary-Jane strap loafers (gold side buckle visible on left shoe, navy knee-high socks) on screen-right facing **screen-left**. A razor-sharp **diagonal shadow boundary** splits the flagstones right beneath her feet: her foreground left loafer rests in the brightly lit lamplight triangle on the right/lower-right, while her right loafer sits directly on the dark cast-shadow edge stretching diagonally forward-left across the stones.
   - **Exact cut/match geometry into Eyecatch #4:** Hard **match cut on left-facing footwear** between `01:18:50.667` (`4730.667 s`, `#41`) and **`01:18:50.833` (`4730.833 s`, `#42`)** into the letterboxed Eyecatch #4 boot lineup (`4730.833–4733.667 s`, `#42`–`#59`, duration **`~3.0 s`**, cutting to Kikuka Sho track venue at `01:18:53.833` / `4733.833 s`, `#60`), aligning three pairs of racing boots at the same low ground-level horizon all facing **screen-left** across a bright-left-to-shadow-right gradient.
   - **Native 1080p breakdown of EVERY boot pair on Eyecatch #4 (`boot_card_4733.png` & `boot_card_4733_center_crop.png`) vs. `boot_card_2064.png`:**
     1. **Left pair (T.M. Opera O):** Bright **gold / golden-yellow** leather boots with cream-white front highlights and thin pale-grey sole trim; flared cuffs encircled by a **green ankle band** with a **gold-bezeled faceted emerald-green diamond gem** on each front; pull-on/cuffed style (no laces visible), clean and brightly sunlit.
     2. **Center pair (Admire Vega — direct comparison with `2064.020 s`):**
        - **Upper & trim:** Asymmetrical pair—glossy dark brown-black/charcoal-navy toe caps with thin tan/gold sole trim; far (left) boot has dark charcoal-black upper shaft, near (right) boot has **white / light-grey** leather upper shaft, both bordered by **vivid royal/cobalt blue** wavy/vertical eyestay piping.
        - **Eyelets:** **Warm gold / brass-gold** circular metal eyelets (4 visible rows along the near side).
        - **Laces / threading / tied status:** **Crisp white / off-white flat laces** (distinctly white/off-white under warm-to-cool shading, contrasting with the saturated cobalt-blue piping beneath; notably different from `2064.020 s`, where her laces were medium **sky-blue**!) threaded tightly in **neatly pulled, taut criss-cross X-lacing** through every gold eyelet, with **ZERO untied or trailing laces** (completely laced/secured—unlike `2064.020 s`, where long sky-blue laces sprawled completely untied across the checkered floor).
        - **Ankle strap state:** The horizontal **burgundy / maroon ankle strap** with gold-trimmed side buckle/emblem at the top of the boot shaft is **COMPLETELY CLOSED AND FASTENED** flat around the ankle (unlike `2064.020 s`, where the burgundy straps hung open/unfastened off both sides).
     3. **Right pair (Narita Top Road):** Smooth **violet-purple / plum-purple** leather boots with bold **white/cream angled chevron/stripe accents** along vamp and tall shaft, bright **gold/yellow outsole edge**; sleek pull-on style (no laces or straps visible), sitting furthest right in darker shadow beside the `ウマ娘 プリティーダービー ROAD TO THE TOP` logo.
