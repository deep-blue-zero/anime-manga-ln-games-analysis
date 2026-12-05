---
title: "ROAD TO THE TOP — Blind Source-First AV Verification Freeze Receipt (Act III)"
artifact_id: UM_RTTT_RECEIPT_BLIND_FREEZE_ACT3
artifact_type: verification_receipt
receipt_id: RTTT-RECON-BF-ACT3
series: uma-musume
installment: road-to-the-top
generation: V1
status: supporting_receipt
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
source_unit: RTTT_FILM_BD
source_id: UM-RTTT-2024-FILM-BD-W01
source_sha256: 6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f
original_freeze_sha256: 2d37ebfefe538f920f572313a1e5702a263be7893ae36dd2875907dc12e522dc
original_freeze_bytes: 70563
created: 2026-12-04
---
# Blind Audiovisual Source Verification Freeze — Act III (`UM-RTTT-2024-FILM-BD-W01`)

- **Verifier:** `blind_av_verifier_act3` (strictly blind, source-first verification)
- **Act III Scope:** `[4733500, 5948485)` ms (`01:18:53.500` – `01:39:08.485`)
- **Primary Sources Inspected:**
  - Blu-ray MKV: `<LOCAL_SOURCE_WITNESS: UM-RTTT-2024-FILM-BD-W01.mkv>` (Video `0:v:0`, Japanese FLAC Audio `0:a:0`, Japanese PGS Subtitles `0:s:0`)
  - Lossless FLAC Audio: `<LOCAL_LOSSLESS_FLAC_EXTRACT: UM-RTTT-2024-FILM-BD-W01_stream1.flac>`
  - All extracted derivatives written strictly under `<LOCAL_SCRATCH: act3_tmp/>` via `zero_shift_extract.py`.

---

## Step 1 — Verified Capability Probe Profile (`reconcil_av_probe.mp4`)

Direct `read_file` inspection of `<LOCAL_SYNTHETIC_PROBE: reconcil_av_probe.mp4>` verified synchronized audio and video perception:
- **Video sampling & burned-in timestamps (6 frames sampled at 1 fps on MP4):**
  - `00:00`: Solid bright **RED** background, white text `RED 00:00:00.458`
  - `00:01`: Solid bright **RED** background, white text `RED 00:00:01.458`
  - `00:02`: Solid dark **GREEN** background, black text `GREEN 00:00:00.458` (**RED -> GREEN transition at `00:02.000`**)
  - `00:03`: Solid dark **GREEN** background, black text `GREEN 00:00:01.458`
  - `00:04`: Solid bright **BLUE** background, white text `BLUE 00:00:00.458` (**GREEN -> BLUE transition at `00:04.000`**)
  - `00:05`: Solid bright **BLUE** background, white text `BLUE 00:00:01.458`
- **Synchronized Audio Tones:**
  - `00:00`–`00:02` (RED): Low steady pure sine tone (~440 Hz / A4)
  - `00:02`–`00:04` (GREEN): Mid steady pure sine tone (~660 Hz / E5, upward jump right at `00:02.000`)
  - `00:04`–`00:06` (BLUE): High steady pure sine tone (~880 Hz / A5, upward jump right at `00:04.000`)
- **Operational implication:** MP4 playback yields continuous synchronized audio plus 1 fps visual sampling; all fast motion, micro-acting, graphic colors, race wire crossings, signage, PGS bitmaps, and credits below were inspected using native 1920x1080 `strip` / `pgs` PNGs alongside synchronized AV clips.

---

## B17 — Kyoto Entrance, Delayed Office Flashback, Tunnel & Kikuka Pre-Start (`[4733.5, 4945.0]` s)

### B17.1 Entrance Signage (`[4733.5, 4760.0]` s)
Inspected native 1920x1080 frames (`b17_entrance_strip/f_0001.png` `01:18:54.000`, `f_0003.png` `01:18:56.000`, `f_0004.png` `01:18:57.000`, `f_0006.png` `01:18:59.000`):
1. **Twin-swan finish-post monument (`4734.0–4736.0 s`, `f_0001.png`–`f_0003.png`):**
   - Left swan wing (brown scalloped floral medallion): **`11.7`** (top line) / **`SUN`** (bottom line).
   - Right swan wing: **`菊花賞`** above **`GI`** (small brown scalloped medallion).
   - Horizontal foreground fence rail below monument: Left rail **`KYOTO`**; Right rail **`GI`** + **`菊花賞`**.
   - Right-side background jumbotron (cropped on right edge): **`GI`** (medallion) above gold **`菊花賞`**.
2. **Kyoto Racecourse entrance archway (`4737.0–4739.0 s`, `f_0004.png`–`f_0006.png`):**
   - Circular stained-glass dome rim overhead: repeating **`KYOTO RACECOURSE`**.
   - Yellow upper chrysanthemum banner: brown medallion **`GI`** + **`[芝3,000m]`** (small faint text directly above title) + **`菊花賞`**.
   - Metallic archway fascia below banner: horse/horseshoe emblem + **`URA`** + **`京都レース場`**.
   - Dark hanging pillar sign on far left under archway: **`シンザンゲート`** (angled/partially recessed). Distant center small green hanging sign: blurred/unreadable (`NOT_VISIBLE_OR_UNREADABLE`).
3. **Post-time check:** **NO post time appears anywhere** on the swan-wing monument, fence rail, jumbotron, or entrance archway signage.

### B17.2 Delayed Office Flashback (`[4780.0, 4829.0]` s)
Verified directly against synchronized AV clip (`b17_office.mp4`) and all 16 native 1920x1080 Stream 2 PGS bitmap frames (`b17_office_pgs/cue_01`–`cue_16`):
- **Verbatim PGS transcription (exact PTS cue bounds):**
  1. `4779.275–4780.734 s` (`01:19:39.275–40.734`): `いってきます` (Narita Top Road in bright hallway)
  2. `4783.988–4786.115 s` (`01:19:43.988–46.115`): `（沖田トレーナー）` / `自分らしさを貫きたい？`
  3. `4787.241–4789.660 s` (`01:19:47.241–49.660`): `（ナリタトップロード）` / `一生に一度のレースだから`
  4. `4789.743–4793.372 s` (`01:19:49.743–53.372`): `最後まで` / `私らしさを信じたいんです`
  5. `4793.455–4795.291 s` (`01:19:53.455–55.291`): `トレーナーさんや`
  6. `4795.374–4798.294 s` (`01:19:55.374–58.294`): `応援してくれた みんなが` / `好きだって言ってくれた――`
  7. `4798.377–4800.004 s` (`01:19:58.377–01:20:00.004`): `私らしい走りを`
  8. `4800.087–4803.507 s` (`01:20:00.087–03.507`): `私自身が信じて走りたい`
  9. `4803.590–4805.134 s` (`01:20:03.590–05.134`): `（沖田トレーナー）ああ…`
  10. `4805.843–4809.263 s` (`01:20:05.843–09.263`): `その走りで勝つところを` / `みんなに見せたい`
  11. `4810.264–4813.142 s` (`01:20:10.264–13.142`): `これが` / `ナリタトップロードの走りだって`
  12. `4813.225–4815.019 s` (`01:20:13.225–15.019`): `宣言したいんです`
  13. `4816.312–4819.023 s` (`01:20:16.312–19.023`): `（沖田トレーナー）` / `そうだったよな お前さんは`
  14. `4819.857–4823.235 s` (`01:20:19.857–23.235`): `いつだって まっすぐで不器用で`
  15. `4823.319–4828.282 s` (`01:20:23.319–28.282`): `だから 俺は` / `お前さんのトレーナーになったんだ`
  16. `4829.783–4830.743 s` (`01:20:29.783–30.743`): `あっ` (present-time tunnel; NTR sees Admire Vega)
- **Sound-floor & audio bridge transitions:**
  - **Entry J-cut (`~4784.0–4785.5 s`):** Over the fluorescent hallway shot of NTR walking away (solitary footsteps fading), Okita's voice (`自分らしさを貫きたい？`) enters with light reflective memory reverb **~1.5 s BEFORE** the visual dissolve into the sunset-lit office (`~4785.5 s`).
  - **Office sound floor (`~4785.5–4824.5 s`):** Completely **unscored (ZERO BGM)**; quiet dry interior room tone with intimate voice presence, subtle cloth rustle when NTR clutches her uniform ribbon (`~4800 s`, `~4812 s`), and Okita's quiet astonished breath (`ああ…`, `4803.6 s`). Visuals cut at `~4818 s` to brief sunset/daytime training memory inserts while Okita continues over them.
  - **Exit L-cut (`~4824.5–4828.3 s`):** Visuals dissolve back to the dimly lit concrete stadium tunnel (`~4824.5 s`) with echoing solitary footsteps on the tunnel floor while Okita's final clause (`お前さんのトレーナーになったんだ`) finishes across the dark tunnel walk.

### B17.3 Tunnel & Pre-Start (`[4829.0, 4945.0]` s)
- **(a) Tunnel sequence (`[4829.0, 4903.0]` s, `b17_tunnel1.mp4` & `b17_tunnel2.mp4`):**
  - **Back-slap foley & comedic SFX:** After NTR spots Admire Vega alone in the tunnel (`4829.8–4836.5 s`), T.M. Opera O's gloved hand swings in (`4837.0 s`) and lands a loud, sharply echoing **slap impact (`~4838.0 s`)** on NTR's back. Immediately (`~4839.0–4843.5 s`), high-pitched comedic **kettle-whistle / steam-release hiss SFX** (`シューッ`) sounds alongside animated white steam puffs rising from NTR's head and Opera O's hand (`4848–4851 s`), NTR's comedic pain yelps (`4839–4843 s`), Admire Vega's deadpan grimace/sweatdrop, and Opera O's theatrical booming laugh (`はっはっはっはっ！`, `4844–4847 s`) + `リラックス、リラックス！` (`4849–4850 s`).
  - **Vocal register shift into serious challenge:** At `~4851.0 s`, gentle solo piano enters as Opera O drops her slapstick tone for a warm, grounded, earnest alto (`緊張していつもの走りができなかったなんて言ってほしくないからね… 泣いても笑っても、これがクラシック最後のレースなのだから`, `4851–4863 s`, winking at `4864 s`). At `~4866.8–4870.5 s`, a bright brass/orchestral fanfare swell + golden light flare accompanies her full commanding theatrical declaration `勝つのはこの… 僕だ！`, answered firmly by NTR (`いいえ、今度こそ私が勝ちます！`, `4871–4877 s`), Opera O's competitive smirk, and Admire Vega's quiet resolve (`私が勝つ`, `4885–4887 s`).
  - **J-cut audio bridge & synchronized footsteps (`4891.0–4904.5 s`):** At `~4891.0–4896.0 s`, a low floor-level tracking shot frames all three pairs of boots walking abreast in exact cadence (left: TMO brown boots; center: AV black/white lace-up boots; right: NTR purple boots) with **crisp synchronized footsteps** on the concrete tunnel floor. Right over the footsteps (`~4892.0 s`), a **J-cut stadium crowd roar + brass/orchestral fanfare** swells inside the dark tunnel roughly **10 seconds BEFORE** the cut to the blazing sunlit sky (`4902.25 s`) and cheering Kyoto grandstand (`4904.5 s`).
- **(b) Jumbotron odds board (`[4902.0, 4908.0]` s, `b17_odds_strip/f_0020.png` at `01:21:46.750`):**
  - Native 1080p frames show the wide trackside jumbotron displaying center gold **`GI 菊花賞`** above **`KYOTO RACE COURSE`** (left turf rail: `URA KYOTO`) and, on the right dark panel, **5 blank blue circular result rank slots** above tiny labels `タイム` / `芝` / `ダート` with **empty/unfilled value spaces**.
  - **Legibility verdict:** **NO runner numbers or odds are displayed or legible on any frame** (`NOT_VISIBLE_OR_UNREADABLE` — it is a blank pre-race result board, not an odds display).
- **(c) Starting stalls, gate-to-runner bindings & pre-start stillness (`[4905.0, 4945.0]` s, `b17_gates_strip` `zoom_gates_f0022.png`, `zoom_gates_f0031.png`, `f_0032.png`):**
  - **Stall count:** The physical starting-gate assembly contains **18 stalls total** (left inner half: **9 stalls** numbered `1`–`9` | central wheeled support divider | right outer half: **9 stalls**, of which stalls `10`–`15` carry yellow number plates and are occupied, while the **3 outermost stalls [16–18] have NO number plates and are EMPTY**). Announcer confirms **15 runners** (`15人が綺麗なスタートを切りまして`).
  - **Verified gate-to-runner bindings (cross-checked across overhead loading `f_0022.png`, front break `f_0031.png`, and top-down exit `f_0032.png`):**
    - **Gate `#1`:** **Narita Top Road** (purple/pink racewear, blonde-to-pink bob, star clip)
    - **Gate `#2`:** Unnamed runner (short beige-brown hair, teal/white top, dark brown pants, white boots with teal trim)
    - **Gate `#3`:** Unnamed runner (pale blonde-olive hair, bright lime-green ruffled top/skirt)
    - **Gate `#4`:** **T.M. Opera O** (pink/white royal racewear, pink billowing cape, gold crown)
    - **Gate `#5`:** **Rapid Builder (`ラピッドビルダー`)** (long olive-green hair, glasses, white cropped bolero over brown bodice, olive-green skirt, dark boots with purple cuffs)
    - **Gate `#6`:** Unnamed runner (dark brown/charcoal outfit, dark hair)
    - **Gate `#7`:** Unnamed runner (reddish-brown hair, white/burgundy top, dark olive/grey pants, dark-blue/teal boots)
    - **Gate `#8`:** Unnamed runner (long dark-brown hair, green/white/red outfit)
    - **Gate `#9`:** Unnamed runner (short dark hair, yellow top, dark shorts)
    - **Gate `#10`:** Unnamed runner (chestnut twin-tails, charcoal crop-top/skirt with purple-gold belt, white leggings, dark boots with lime-green straps)
    - **Gate `#11`:** Unnamed runner (dark ponytail, pale green/tan outfit, white stockings, brown boots)
    - **Gate `#12`:** Unnamed runner (orange-blonde braided hair, light-blue cropped top, royal-blue shorts, white boots with pink cuffs)
    - **Gate `#13`:** Unnamed runner (grey-brown hair, grey/white outfit — visible immediately left of AV in gate close-up `f_0023`)
    - **Gate `#14`:** **Admire Vega** (dark navy/blue dress with gold trim, blue star ear cover, white/black lace-up boots)
    - **Gate `#15`:** Unnamed runner (long black hair, glasses, black-and-gold/yellow outfit — visible immediately right foreground of AV in gate close-up `f_0023`)
  - **Pre-start gate stillness into start clang:** After gate loading (`4926–4929 s`), stadium roar recedes sharply into hushed, expectant tension with reverberant PA announcements (`枠入り完了しました` at `~4930.5 s`; `さあ行こう、頂点への道！` at `~4934.0–4936.8 s`), followed by **`~1.55 s` of near-silent frozen stillness** (`~4936.8–4938.35 s`) on the wide grass-level shot of the closed gates before the sharp metallic **start gate CLANG** begins at **`4938.35 s`** (peak impact **`4938.90 s`**, `01:22:18.900`) and the race BGM & announcer (`スタートしました！`) burst in.

---

## B18 — Kikuka Sho Early/Mid Race, Corner-4 Occlusion, Graphic Color & Memory Flashes (`[4938.0, 5168.0]` s)

### B18.1 Named Non-Lead Competitors (`[4938.0, 5370.0]` s)
Checked across continuous AV clips covering the entire race (`b18_race1..6.mp4`, `b18_gap_5304_5326.mp4`, `b19_subj1..3.mp4`, `b20_okita_homestretch.mp4`, `b20_announcer_post.mp4`) and native 1080p PGS bitmaps (`b18_names_pgs`, `b20_pgs`):
- **ONLY ONE non-lead competitor is explicitly named** in Stream 1 audio or Stream 2 PGS during the entire race:
  - **`ラピッドビルダー` (Rapid Builder — Gate `#5`, olive-green glasses runner, 3rd-place finisher)**, named **three times**:
    1. `~5159.4–5161.4 s` (`r_05_5160.405.png`): `ラピッドビルダー 突っ込んできた！`
    2. `~5296.3–5298.3 s` (`r_12_5297.271.png`): `外からラピッドビルダー テイエムオペラオー`
    3. `~5315.6–5317.6 s` (`r_20_5316.645.png`): `そうはさせじと ラピッドビルダー`
- **Gate `#3` runner check:** **NEVER named** in Stream 1 audio or Stream 2 PGS anywhere in the race.

### B18.2 Tactical Alignment (`[4938.0, 5165.0]` s vs. B17 Office Conversation)
- **What B17.2 actually contains:** In the office flashback (`4784–4828 s`), Narita Top Road does **NOT** request or agree upon a specific tactical lane/pace formula (such as wire-to-wire front-running vs. late stalking). Rather, she asks to remain true to her own straightforward running style (`自分らしさを貫きたい` / `私らしい走りを私自身が信じて走りたい`), which Okita characterizes as always `まっすぐで不器用で` ("straightforward and clumsy/uncalculated").
- **Observed pacing & lane position (`[4938.0, 5165.0]` s):**
  - Breaking from innermost **Gate `#1`**, NTR takes an **inside-rail position in 3rd** behind early pacemakers (`#2` and `#7`/`#8`) (`4948–4972 s`: `内からはナリタトップロードが行きました`, `ナリタトップロードは3番手の位置、内をついています`).
  - Both Rice Shower (`4960 s`: `少しペースが遅い`) and the announcer (`5007 s`: `ちょっとスローペースになっています`) call out the **slow pace**. Spectators worry she will repeat the Derby if she doesn't break early (`5015–5020 s`), yet NTR glances outward to check TMO & AV (`5021–5025 s`), **stays patient on the inside rail** (`5027 s`: `だがまだ動かない！`), and waits for her opening (`4973–4976 s`: `タイミングは必ず来る`; `5107–5118 s`) through the tightly bunched Corner-3 hill (`5050–5085 s`, tucked inside around 4th–5th).
  - Exiting Corner 4 (`5122–5150 s`), as the crowd roars and a clear lane opens off the rail, she unleashes a decisive, forthright surge straight through the pack (`5150–5159 s`: `ナリタトップロード動いた！ ナリタトップロードが中団を飛び出して一気に前へ！ ナリタトップロード先頭！`) to seize **outright 1st place** entering the homestretch—reconciling composed tactical patience on the rail with an honest, front-seizing stretch drive on her own terms.

### B18.3 High-Density 6 fps Strip + Native 1080p (`[5090.0, 5121.0]` s)
- **(a) Corner-4 pack congestion around T.M. Opera O & graphic color/design (`[5090.0, 5102.0]` s, `b18_c4_strip`):**
  - **Chronology & exact PTS:**
    - `5090.000–5090.667 s` (`f_0001–f_0005`): `#14` Admire Vega surges past `#5` Rapid Builder on the outside.
    - `5090.833–5091.667 s` (`f_0006–f_0011`): Cutaway to Curren Chan gasping in stands.
    - `5091.833–5092.833 s` (`f_0012–f_0018`): Tight macro close-up of T.M. Opera O's eyes snapping wide open & teeth clenching in reaction.
    - `5093.000–5095.000 s` (`f_0019–f_0031`): T.M. Opera O leans into an aggressive surge (`あとにつづくかテイエムオペラオー！`).
    - **`5095.167–5096.667 s` (`f_0032–f_0041`, exact congestion/box-in shot, ~1.50 s):** High wide-angle fisheye pullback reveals T.M. Opera O **walled off / boxed in** (`しかし前が固まってテイエムオペラオー身動きが取れない！`), hard-cutting at `5096.833 s` (`f_0042`) to Oguri Cap & Meisho Doto (`5096.833–5099.167 s`), then Curren Chan closing her eyes (`5099.333–5101.833 s`).
  - **Runners closing T.M. Opera O's lane (`f_0037.png` `5096.000 s`, `f_0040.png` `5096.500 s`):**
    - **Inside / screen-left:** **`#5` Rapid Builder** (olive-green hair, white bolero/brown bodice, olive skirt).
    - **Outside / screen-right:** **`#14` Admire Vega** (navy-blue/gold dress, blue star ear cover) cutting diagonally ahead across TMO's outer right lane.
    - **Directly ahead / bottom-center extreme foreground:** Unidentified olive/tan-haired runner (top of head/ears with dark center-bang stripe occluding direct forward path; gate binding partially occluded — `SOURCE_AMBIGUOUS` between `#3` / another front-pack olive-toned runner).
  - **Stride response:** As the three runners tighten the pocket (`5095.500–5096.667 s`), TMO's forward lean breaks; her torso lifts upright, mouth parts in check/frustration, and her stride visibly shortens/checks behind the converging wall rather than accelerating through.
  - **EXACT color & visual design of graphic (`5091.8–5096.7 s`, inspected on native 1080p `f_0017.png`, `f_0024.png`, `f_0029.png`, `f_0033.png`, `f_0037.png`, `f_0040.png`):**
    - **Eyes (`f_0017.png`, `5092.667 s`):** **NO eye flame, eye flare, or aura graphic** appears in or around T.M. Opera O's eyes (normal purple irises with standard white specular highlights). *(Note: crimson-red eye glow/trails on TMO appear much later during the homestretch sprint at `5345–5350.8 s`, NOT here.)*
    - **Turf energy/spark graphic (`5093.167–5096.667 s`, `f_0024`, `f_0029`, `f_0033`, `f_0037`, `f_0040`):** Flat luminescent **NEON YELLOW-GREEN / CHARTREUSE-LIME** glowing speed dashes, jagged lightning-like wisps, and ground sparks skimming along the green turf flanking T.M. Opera O's stride and trailing behind Admire Vega's and TMO's wakes. Objective pixel colorimetric audit of the glowing turf streaks in `f_0033.png`: `median_RGB = (220, 238, 86)`, `p95_RGB = (232, 245, 96)`, **`HSV = (67.1°, 63.9%, 93.3%)`** (pure chartreuse/yellow-lime — NOT red/orange fire, NOT magenta/purple).
- **(b) Chronological catalog of ALL rapid memory flashes (`[5107.0, 5121.0]` s, `b18_flashes_strip`):**
  - *Pre-flash:* `5107.000–5107.667 s` (`#01–#05`) NTR's boots striding on turf along inner rail -> `5107.833–5110.167 s` (`#06–#20`) macro profile of NTR's right eye running hard (`絶対に… 絶対にチャンスが来る`).
  - **Flash 1 (`5110.333–5111.167 s`, `#21–#26`, dissolves in at `5110.333 s`):** Overcast/rainy Satsuki Sho memory — NTR in racewear grimacing and shouting under grey storm clouds.
  - **Flash 2 (`5111.333–5112.167 s`, `#27–#32`, cross-dissolve at `5111.333 s`):** Sunlit Japanese Derby memory — NTR running desperately in profile on sunlit turf, zooming to clenched, grimacing close-up (`5111.833–5112.167 s`).
  - **Flash 3 (`5112.333–5113.167 s`, `#33–#38`, cross-dissolve at `5112.333 s`):** Post-Derby wide grass-level shot — NTR standing solitary on empty sunlit turf facing the left-side Derby result jumbotron and right-side grandstand.
  - **Flash 4 (`5113.333–5114.333 s`, `#39–#45`, cross-dissolves in `5113.333 s` / out `5114.333 s`):** Okita Trainer — front medium close-up in flat cap looking earnestly forward against warm sunset/violet background.
  - **Flash 5 (`5114.500–5115.167 s`, `#46–#50`, clean by `5114.500 s`):** Evening supporters gathering — over-the-shoulder from behind NTR (left) and Okita (right) facing lit festival stalls and local shopping-district supporters.
  - **Flash 6 (`5115.333–5116.333 s`, `#51–#57`, dissolves in `5115.333 s` / out `5116.333 s`):** T.M. Opera O — medium close-up in Tracen school uniform looking back with a bright smile before the sunlit archway.
  - **Flash 7 (`5116.500–5118.000 s`, `#58–#67`, fading to pure white flash at `5118.167 s` `#68`):** Admire Vega — medium rear/profile shot in Tracen uniform turning slightly in the shaded dusk courtyard colonnade.
  - *Post-flash:* `5118.333–5120.167 s` (`#69–#80`) hard return from white flash to NTR's determined eyes (`必ず！`) -> `5120.333 s` (`#81–#84`) wide low-rail shot of the pack rounding Corner 4.

---

## B19 — Kikuka Sho Subjective Sequence, Palm Touch, Wipe, Motif Test & TMO Exertion (`[5164.0, 5305.0]` s)

### B19.1 Vocal Breakdown & Silence (`[5174.0, 5205.0]` s, `b19_subj1.mp4`)
- **Immediately preceding (`5168–5184.5 s`):** Red-drenched claustrophobic panic tunnel (`負けられない… 追いつきたいのに！`, `どうして… どうして… 最後なのに…！`) with violent low-frequency distortion/rumble, desperate crying, and stumbling/faltering footwork.
- **Vocal quality on `まだ…走り…たい` (`~5185.0–5189.3 s`):** Racing roar and score **drop out abruptly** into stark, hollow, reverberant emptiness. Admire Vega's voice breaks into ragged, exhausted, breathless fragments separated by audible choking gasps (`まだ… [gasp] 走り… [gasp] たい!`), pitch rising fragilely and cracking on the final syllable `たい` as her visual field closes like eyelids into a thin horizontal red slit (`~5188–5189 s`) and cuts to pure black.
- **Quiet gap (`~5189.3–5194.0 s`, ~4.7 s):** Near-total dark silence (only faint dying vocal reverb tail around `5189.5 s`, pure silent black through `~5194.0 s`).
- **Immediately following (`~5194.0–5205.0 s`):** Blurred eye-opening into bright blue-sky reflective mirror-water course (`5194.0–5195.0 s`), immediately accompanied by the reverberant, cheerful voice of her twin sister (`うん！ そうだね！ 楽しいもんね！ あの2人と走るの！`, `~5195.0–5202.5 s`) over crystalline water-step splashes, followed by the soft **solo piano onset at `~5202.6 s`**.

### B19.2 Sister-Labelled Voice Acoustics (`[5205.0, 5260.0]` s, `b19_subj2.mp4` & FLAC stereo check)
- **Pitch & timbre:** Distinctly **higher-pitched, brighter, lighter, and more bell-clear/youthful** than Admire Vega's deeper, heavier, guarded register, while remaining recognizably vocal-cognate (same-family girlish soprano timbre).
- **Pacing & affect:** Buoyant, playful, affectionate, unhurried, and deeply comforting—lively joyous bursts (`私もね！ すっごく楽しかったよ！`) flowing into gentle, reassuring warmth (`だからお姉ちゃんは前だけを見て…`, `運命は私が持っていくから… これからは自分のレースを思いっきり楽しんでね、お姉ちゃん`).
- **Stereo placement:** **Dead center** (FLAC objective L/R balance: `+0.25 dB` across `5195–5202.5 s`, `+0.22 dB` across `5208–5218 s`), surrounded by wide stereo ambient spread (`side/mid_ratio = 0.387` dry opening -> `0.532` with music; `L/R corr = 0.740` -> `0.559`).
- **Reverb & EQ processing:** Noticeable **ethereal dream-space / hall reverb** with shimmering tails and slightly airier high-mid presence compared to AV's closer, dryer, choked foreground sobs.

### B19.3 Hand/Fingertip Contact & Separation Mechanics (`[5224.0, 5243.0]` s, `b19_palm_strip` + `b19_palm_sep_strip` + native 1080p `f_0009.png`, `f_0030.png`)
- **Posture & contact mechanics (NOT flat palm-to-palm!):**
  - Left figure (twin sister, Tracen uniform, bare right hand) and right figure (Admire Vega, racewear, fingerless-gloved left hand with gold star knuckle guard) stand face-to-face on the twilight mirror course touching **ONE hand each** (other arms relaxed at their sides, verified on native 1080p `f_0030.png`).
  - Their hands form a **symmetric open FINGERTIP-TO-FINGERTIP TENT / TRIANGLE** (palms clearly separated by a triangular air gap against the dusk sky—NOT pressed palm-to-palm flat, verified on native 1080p `f_0009.png`).
- **Exact PTS & synchronized audio:**
  - `5224.000–5224.667 s`: AV cries `待って！` reaching forward.
  - `5224.833–5225.167 s`: Profile close-up of hands approaching.
  - **`5225.333 s` (`01:27:05.333`, `f_0009.png`):** **Initial contact**—index/middle/ring/pinky fingertips touch first (thumbs meet one frame later at **`5225.500 s`**), triggering a soft pink-white glow bloom at the fingertip apex synced precisely with **warm orchestral strings joining the solo piano** + gentle chime/harp resonance.
  - `5225.333–5240.667 s`: Continuous fingertip-tent contact held across close-up (`5225.333–5228.000 s`), wide two-shot (`5228.167–5232.000 s`), over-sister's-shoulder (`5232.167–5236.500 s`), and over-AV's-shoulder (`5236.667–5239.500 s`, `お姉ちゃん`), followed by AV's stunned gasp (`5239.667–5240.500 s`).
  - **`5240.833–5241.500 s` (`b19_palm_sep_strip` `#30–#34`):** **Separation**—at `5240.667 s` thumbs have already parted; at **`5240.833 s`** upper fingertips break contact with a tiny fading light glint; `5241.000–5241.500 s` sister's bare hand recedes off screen-left while AV's gloved hand reaches into empty air. Cut at **`5241.667 s`** (`#35`) to wide shot of AV standing alone under the starry Milky Way as the score strips back to delicate acoustic guitar fingerpicking (`~5241.5 s`).
  - **Total contact duration:** `~15.50 s` (`5225.333` to `5240.833 s`).

### B19.4 Audio Reuse-vs.-New-Take Test (`[5260.0, 5282.0]` s vs. `[4640.0, 4700.0]` s)
Direct A/B listening (`b19_subj3.mp4` vs. `b19_courtyard.mp4` & `b19_motif_4560c/d.mp4`) plus lossless FLAC phase-locked vocal-band (`300–3400 Hz`) cross-correlation across all three remembered Narita Top Road lines:
- Line 1 (`私は綾部さんと一緒に走るのが楽しいです！`, `4640–4649 s` vs. `5261–5267.5 s`): `env_corr = 0.5368`, **`raw_wave_corr = 0.4316`**
- Line 2 (`私もあんな風に走りたい`, `4677–4682 s` vs. `5267–5271.5 s`): **`env_corr = 0.8267`**, **`raw_wave_corr = 0.5486`**
- Line 3 (`私、綾部さんの一番のライバルになりたいんです！`, `4687–4694.5 s` vs. `5272.5–5279.5 s`): **`env_corr = 0.8535`**, **`raw_wave_corr = 0.5604`**
- **Definitive verdict:** **IDENTICAL VOCAL STEM REUSE (reverb-processed and remixed over the new Act III orchestral score)**—NOT a newly recorded vocal take. Achieving `0.43–0.56` phase-locked raw waveform correlation over two different musical beds is only possible from the identical source voice recording.

### B19.5 Frame-by-Frame Transition Mechanism (`[5284.0, 5292.0]` s, `b19_wipe_strip` 8 fps & `b19_wipe_24fps` 24 fps)
- **Pre-wipe sky brightening (`5286.250–5288.000 s`):** While Admire Vega's boot still splashes across the reflective mirror-water track, the dark starry night sky gradually brightens into a pale dawn/morning sky over the still-reflective mirror surface (`~1.75 s`).
- **Exact transition mechanism (verified at native 24 fps, `b19_wipe_24fps` `#05–#10`):** **Foreground-boot-motivated LEFT-TO-RIGHT directional wipe** (a splashing runner's boot sweeping left-to-right across the frame wipes away the twilight mirror surface to reveal sunlit green turf behind it):
  - `5288.000 s` (`#05`): 100% reflective dawn-sky mirror course.
  - **`5288.042 s` (`#06`, wipe START):** Dark boot enters screen-left moving left-to-right; first sliver of green grass appears directly behind heel.
  - **`5288.083 s` (`#07`, MID-TRANSITION):** Splashing boot crosses center-right (~65% across frame); **~65% left = sunlit green Kyoto turf + white double rail + blue sky**, **~35% right = twilight reflective mirror course** (boot wake visibly transitions water splash into grass blades).
  - **`5288.125 s` (`#08`):** Boot hits far right edge (**~88% left = sunlit turf / ~12% right = twilight mirror**).
  - **`5288.167 s` (`#09`):** Boot exits right (~95% sunlit turf, faint feathered right edge ~5%).
  - **`5288.208 s` (`#10`, wipe COMPLETE):** 100% sunlit green Kyoto turf + white rails + blue sky.
- **Exact wipe duration:** **`~0.125–0.167 s` (3–4 frames at 24 fps)** (`5288.042` -> `5288.167/5288.208 s`).

### B19.6 Direct Musical Motif Comparison Test (`[5195.0, 5288.0]` s vs. Earlier Reference Cues)
- **Music profile of `[5195.0, 5288.0]` s:**
  - `5195.0–5202.5 s`: Unscored (sparkling mirror-water footsteps + reverberant sister voice).
  - **Onset `~5202.6 s`:** Warm, luminous **major-mode solo piano** (`5202.6–5225.3 s`).
  - `5225.3–5241.0 s`: Lush warm **strings** join piano on fingertip contact.
  - `5241.5–5256.0 s`: Pulls back to delicate **acoustic guitar fingerpicking** + soft strings/piano under starry Milky Way.
  - `5256.0–5266.5 s`: Strings & chimes swell upward on shooting star, suspending warmly under NTR's remembered voice.
  - `5267.0–5288.1 s`: Soaring **solo French horn** (`5267–5274 s`) expands into a radiant, full **heroic orchestral surge** (strings, brass, timpani/percussion ostinato as AV sprints) handing off seamlessly into the driving race score right at **`~5288.1 s`**.
  - **Choral texture check:** **ZERO wordless choir or choral voices anywhere in `[5195.0, 5288.0]` s.**
- **Direct A/B comparison with earlier cues:**
  - `[495.0, 517.0]` (hallway): Quiet minor/bittersweet solo piano + soft pad — **distinct melody & mode**.
  - `[1990.0, 2060.0]` (camping dream & waking): Sweeping strings + prominent **wordless ethereal choir ("ooh/aah")** in slow hymnic major chords — **distinct melody AND distinct choral texture** (no choir returns in `5195–5288 s`).
  - `[2320.0, 2348.0]` (sunset track hands): Warm acoustic guitar + piano + strings — **similar warm guitar+strings palette/affect**, but **different melody/progression**.
  - `[3340.0, 3380.0]` (night beach): Sparse mournful minor/ambiguous piano & dark strings over surf — **completely distinct**.
  - `[4560.0, 4725.0]` (evening courtyard): Sad minor-leaning piano + solo violin (`4560–4643 s`) shifting to tender arpeggiated piano + swelling strings (`4650–4715 s`) — shares general series orchestral timbre/warmth, **NOT the same melodic theme**.
- **Honest verdict:** `[5202.6, 5288.1]` s is a **musically distinct, purpose-composed dramatic set-piece** (not a melodic reprise or choral transformation of any of the five reference cues; similarity to `[2320, 2348]` and `[4650, 4715]` is limited to shared series-wide orchestral instrumentation and emotional warmth).

### B19.7 T.M. Opera O Exertion Sound (`[5295.0, 5305.0]` s, `b19_tmo_exert.mp4` + `r_13_5300.003.png`)
- **One sustained vocal exertion sound:** Onset **`~5299.55 s`**, rising into a fierce guttural roaring exertion yell peaking **`5299.90–5300.25 s`** and tapering through **`~5300.8 s`** (PGS cue `r_13_5300.003.png` transcribes the clenched onset as `ふんんっ…`, while Stream 1 audio erupts from `ふんんっ…` into an open fierce roar `ぐぁああーっ！` as she blasts outside `#5` Rapid Builder). No other TMO vocal exertion occurs in `[5295.0, 5305.0]` s.

---

## B20 — Okita Roar, OP Reprise Test, Homestretch Sakuga, Wire Order, Announcer & Bokeh Board (`[5325.0, 5448.0]` s)

### B20.1 Okita Roar & OP Motif Check (`[5325.0, 5350.0]` s & `[5402.0, 5412.0]` s)
- **(a) Okita's cap, hand-to-face gestures & visible tears (`b20_okita_strip1` & `b20_okita_strip2`, native 1080p `f_0013.png`, `f_0008.png`):**
  - **Cap position:** His beige flat cap stays **firmly ON his head throughout BOTH spans** (never removed; tilts forward slightly with his head bow at `5330.5–5332.5 s`).
  - **Pre-roar (`5325.0–5332.5 s`):** Uncovered glistening eyes (`5325.0–5327.5 s`) -> raises **right open palm across mouth/nose** (`5328.0–5329.5 s`) -> slides right hand **up across bridge of nose/eyes** while squeezing eyes tightly shut (`5330.0–5331.5 s`), lowering hand off-left (`5332.0–5332.5 s`). Native 1080p `f_0013.png` (`5331.000 s`) confirms **distinct visible tear beads pooling at BOTH outer closed eye corners**.
  - **Post-win (`5402.0–5408.0 s`):** Front close-up (`f_0008.png` `5405.500 s`): eyes glossy/brimming along lower rims (no tears spilling down cheeks), furrowed brows, slight cheek blush -> raises **closed right fist/knuckles directly in front of his mouth** (`5406.5–5408.0 s`, holding back tears; does not wipe his eyes).
- **(b) Verbatim shouted line (`b20_pgs/cue_01`–`cue_02` & `b20_okita_homestretch.mp4`):**
  - `5330.742–5332.327 s` (`cue_01`): PGS **`（沖田トレーナー）駆け抜けろ`** / Audio hushed-gritted **`駆け抜けろ…`**
  - `5335.121–5339.793 s` (`cue_02`): PGS **`駆け抜けろ！ 頂点への道を！`** / Audio full-throated roar **`駆け抜けろ！ 頂点への道をーっ！`**
  - **Final particle verified:** **`を`** (`頂点への道を！`) on **BOTH** Stream 2 PGS bitmap and Stream 1 spoken audio.
- **(c) Crowd / music mix (`5325–5344 s`):** At `~5328.0 s` (hand over mouth), stadium crowd roar & race BGM **damp/recede into muffled low-pass distant ambience** (NOT dead zero silence). At `~5333.0 s` (cut to solo grass-running flashback), **solemn warm orchestral strings swell up** under Okita's roar (`5335–5339 s`) with stadium roar suppressed, until full-volume music + crowd erupt back at `~5343.3 s`.
- **(d) Opening Theme (`Glorious Moment!`) motif check (`b20_op_main.mp4` `[148, 185]` vs. `5343 s` & earlier races):**
  - **YES — CONFIRMED REPRISE:** Right at **`~5343.3 s`** (`01:29:03.3`, as NTR speaks `これが私…`), a triumphant **instrumental rock/orchestral reprise of the Opening Theme (`Glorious Moment!`) chorus melody** bursts in (drums, electric guitar, brass, strings), carrying straight through the homestretch duel, finish wire (`~5358 s`), victory celebration (`5362–5413 s`), and post-race turf aftermath (`5425–5462.5 s`).
  - **Earlier race spot-checks (`b20_op_105.mp4` `105–125 s`, `b20_op_1355.mp4` `1355–1390 s`, `b20_op_2720.mp4` `2720–2765 s`, `b20_op_4070.mp4` `4070–4100 s`):** **ABSENT from ALL FOUR earlier races** (each uses non-OP dramatic race BGM). `~5343.3 s` is the **first and only** in-race reprise of the OP melody.

### B20.2 High-Density 8 fps Homestretch Sakuga, Eyes/Lighting, Wire Order & `#14` Gait (`[5338.0, 5366.0]` s, `b20_sakuga_strip`)
- **Rapid homestretch cut rhythm (`[5340.0, 5350.0]` s):**
  - `5338.000–5340.875 s`: Wide-to-tight lateral tracking on NTR striding down the homestretch.
  - `5341.000–5344.750 s`: Tight side profile (`5341.0–5342.0`) -> macro close-up of NTR's eyes (`5342.125–5344.750`, `これが私…`) -> 1-frame horizontal speed-streak whip cut at `5344.875 s`.
  - `5345.000–5346.875 s`: Front close-up of T.M. Opera O surging past `#5` Rapid Builder with **vivid crimson-red glowing eyes**, whip-smearing at `5346.875 s`.
  - `5347.000–5350.875 s`: High-velocity lateral duel shot — NTR in lead (`5347.0–5348.75`), `#5` Rapid Builder passing mid-frame (`5348.75–5349.125`), TMO surging outside with a glowing crimson eye trail (`5349.25–5350.875 s`).
- **NTR's eyes & lighting at the finish wire (`5351.000–5357.500 s`):** Ground-level sprint POV into intense backlit natural solar glare (`5351.0–5353.75 s`) -> tight side profile of NTR's eyes (`5353.875–5357.500 s`) bathed in **intense natural white-gold backlit sunlight and chromatic rainbow lens flare** (briefly squeezing eyes shut `5355.375–5355.625 s`, then opening wide in her final lunge). **NO artificial spotlighting or unnatural eye-flame graphic.**
- **Exact wire crossing order & verified gate/bib numbers (native 1080p `f_0165.png`, `f_0175.png`–`f_0180.png`, `5357.625–5360.625 s`):**
  1. **1st: `#1` Narita Top Road** (`f_0165.png`, `5358.500 s` slow-mo crossing clearly ahead by ~neck/half-length)
  2. **2nd: `#4` T.M. Opera O** (`f_0165.png` & `f_0175.png`)
  3. **3rd: `#5` Rapid Builder** (`f_0175.png`–`f_0176.png`, olive-green skirt, dark boots with purple cuffs)
  4. **4th: `#2`** (`f_0176.png`–`f_0177.png`, short beige-brown hair, teal/white top, white boots with teal trim)
  5. **5th: `#10`** (`f_0176.png`–`f_0177.png`, chestnut twin-tails, charcoal/purple-belt outfit, white leggings, lime-strap dark boots)
  6. **6th: `#14` Admire Vega** (`f_0177.png`–`f_0178.png`, `5360.000–5360.125 s`)
  7. **7th: `#12`** (`f_0178.png`–`f_0179.png`, orange-blonde braid, blue top/shorts, white boots with pink cuffs)
  8. *(8th: `#15` black/gold outfit in `f_0179.png`; 9th: `#7`, 10th: `#11` in `f_0180.png`)*
- **`#14` Admire Vega's gait across the wire (`f_0177.png`, `f_0178.png`):** **Completely unbroken, full-extension athletic galloping stride**—front left leg cleanly planted/driving forward, rear right leg fully extended straight back parallel to the turf, arms pumping cleanly in form (**ZERO limping, stumbling, or faltering**).

### B20.3 Announcer Post-Wire Call (`[5362.0, 5405.0]` s, `b20_announcer_post.mp4` & `b20_pgs/cue_04`–`cue_14`)
- **Verbatim PGS + audio transcription:**
  - `5360.689–5362.232 s`: `（観客の歓声）`
  - `5362.315–5364.734 s`: `（実況）ナリタトップロード` / `ゴールイン！`
  - `5364.818–5366.611 s`: `ナリタトップロード！`
  - `5366.695–5369.364 s`: `トップロード ついにやりました！`
  - `5369.447–5372.909 s`: `何度も何度も つかみかけては` / `すり抜けていった栄冠`
  - `5372.993–5377.122 s`: `それでも諦めずに挑み続けて` / `ついに届きました！`
  - `5377.205–5378.874 s`: `ナリタトップロード！`
  - `5378.957–5382.002 s`: `手が上がった` / `うれしい！ うれしい！`
  - `5382.085–5383.712 s`: `トップロード やったぞ！`
  - `5383.795–5385.797 s`: `トレーナーも喜んでいる！`
  - `5385.881–5389.259 s`: `（解説）クラシック戦線に` / `ふさわしい見事な走りでした`
- **Vocal quality:** The female race announcer (`実況`) completely breaks out of neutral/steady broadcast register into **breathless, high-pitched, emotionally strained celebratory shouting**—pitch soaring and voice cracking with jubilant excitement, shifting directly from formal broadcast phrasing (`-ました`) into raw personal exclamations (`うれしい！ うれしい！ トップロード やったぞ！`), followed in sharp contrast by the calm, warm, steady baritone of the male commentator (`解説`, `5385.9–5389.3 s`).

### B20.4 Post-Race Turf & Bokeh Result Board (`[5427.0, 5448.0]` s, `b20_turf_strip`)
- **(a) Boot-grounding hold & Admire Vega ear movement:**
  - **Boot-grounding hold (`5427.000–5433.250 s`, `#01–#26`):** Left boot grounds firmly at `5427.500 s` (`#03`); right boot plants behind it by `5428.250 s` (`#06`). Both boots hold completely motionless on sunlit confetti-strewn turf from **`5428.250 s` to `5433.250 s` (`~5.00 s` dual-boot static hold; `~6.00 s` from first-boot grounding to the `5433.500 s` cut)**.
  - **Admire Vega ear movement (`5433.500–5436.500 s`, `#27–#39`):**
    - `5433.500–5434.250 s` (`#27–#30`): Head bowed downward facing left; **both ears pinned/drooped forward-horizontal** over her brow.
    - **`5434.500–5435.750 s` (`#31–#36`):** As she raises her gaze skyward, **both ears lift and pivot cleanly upward** from horizontal (`5434.5–5434.75 s` rising through ~45°) to **fully upright/erect alert posture** (`5435.500–5436.500 s`) before cutting to the confetti-filled sky (`5436.750 s`).
- **(b) Strict native-1080p pixel legibility audit of out-of-focus background result board (`f_0027.png`, `f_0032.png`, `f_0037.png`, `5433.5–5436.5 s`):**
  - **Cropped rows:** Comparing against the 5-row Kyoto board geometry (`b17_odds_strip/f_0020.png`), **Rows 1 and 2 (1st & 2nd place) are COMPLETELY CROPPED OFF-FRAME above the top border**, **Row 3 (3rd place)** is partially cropped through its top half at the top frame edge, and **Rows 4 & 5 (4th & 5th place)** plus the bottom `タイム` and `芝` rows appear inside frame.
  - **Left blue rank badges:** **Completely illegible solid soft-gradient blue bokeh discs** (faint pale-white vertical glow smear inside each circle, ZERO legible numeral strokes — `NOT_VISIBLE_OR_UNREADABLE`).
  - **Yellow numbers, margins, time & going (strict pixel status):** Every character is heavily out-of-focus photographic bokeh (**NOTHING is crisply/sharply legible**):
    - Row 3 bib: cropped/blurred yellow bottom curve only (`NOT_VISIBLE_OR_UNREADABLE` by pixels alone).
    - Row 4 bib: heavily blurred yellow silhouette resembling **`2`**.
    - Row 5 bib (unobstructed in `f_0037.png`): heavily blurred two-digit yellow silhouette resembling **`10`**.
    - Right margins: upper row shows blurred yellow `1` + blurred fraction blob (`1 ½` / `1 ¾` — exact fraction `SOURCE_AMBIGUOUS`); lower row shows two heavily blurred katakana-like yellow silhouettes resembling **`クビ`**.
    - Bottom rows: left white labels (`タイム` / `芝`) are unreadable white bokeh smears; yellow time value (`f_0037.png`) shows heavily blurred blobs (`3` + blurred digits vaguely like `3:07.x`, partially occluded right by AV's face — `NOT_VISIBLE_OR_UNREADABLE` as crisp digits); bottom going character is a single heavily blurred yellow kanji blob resembling `良` (`NOT_VISIBLE_OR_UNREADABLE` as crisp strokes).

---

## B21 — Post-Race Music Map, Cue 1489 Speaker, Skewers, Triad Photo & Backstage (`[5427.0, 5580.0]` s)

### B21.1 Complete Post-Race Music Map (`[5427.0, 5568.0]` s)
- **`5427.0–5462.5 s`:** Continuing triumphant **orchestral/rock OP-reprise victory score** (carrying on from `5343.3 s`), brass/strings/rhythm sustaining warmly across AV's turf moment, TMO's concession (`5450–5452`), NTR turning around (`5453–5456`), and AV/TMO smiling (`5457–5461`), cadencing and **fading out cleanly by `~5462.5 s`** on the cut to Oguri Cap & Meisho Doto.
- **`5462.5–5483.4 s`:** **NO BGM / musical silence** — strictly diegetic stadium chatter/applause, Oguri/Doto comedic dialogue + sparkle SFX (`~5470 s`), Curren Chan's soft tears/giggle, off-screen turf triad voices (`5476–5480 s`), and smartphone camera shutter click (`~5483.0 s`).
- **`5483.5–5490.0 s`:** **Warm tender solo piano + soft sustained strings chordal coda** enters immediately on the captured triad photograph (`~5483.5 s`), holding a gentle resolved major cadence as the photo fades to black (`5488.0–5489.8 s`; resonance decays completely by `~5490.0 s`).
- **`5490.0–5492.0 s`:** **Total silence** on pure black screen (~2.0 s).
- **`5492.0–5568.0 s`:** **ZERO BGM / complete musical silence** throughout the entire backstage scene and white-out — strictly diegetic muffled arena cheering (`5492–5500 s`), metal staircase steps, plastic bottle set-down (`5500.8 s`), backstage dialogue, rhythmic distant **`「アンコール！ アンコール！」`** chants (`~5525–5568 s`), boot steps (`5552–5554 s`), and open-arena roar swelling during white-out (`5566–5568 s`). *(Winning Live piano intro begins afterward at `~5573.3 s`.)*

### B21.2 Cue 1489 (`今回は完敗だ`, `[5448.5, 5453.5]` s, `b21_cue1489_clip.mp4`, `b21_cue1489_strip`, `b21_cue1489_pgs.png`)
- **(a) PGS speaker tag:** **NO speaker tag is printed.** `b21_cue1489_pgs.png` (`5451.008 s`) displays strictly **`今回は完敗だ`** with no parenthetical speaker label.
- **(b) Speaker identity from voice timbre:** **T.M. Opera O** (unmistakable resonant, buoyant alto timbre).
- **(c) Onscreen presence & lip-sync during `[5449.9, 5452.1]` s (`b21_cue1489_strip` `#09–#22`):**
  - **BOTH** Admire Vega (left foreground, partial shadowed lower face/jaw) and **T.M. Opera O** (right mid-ground, stepping into focus holding confetti gently in her hands) are onscreen.
  - **Direct ON-SCREEN LIP-SYNC (NOT VO/off-screen):** Across **`5450.000–5451.167 s` (`#10–#17`)**, **T.M. Opera O's mouth clearly opens and animates in tight synchronization** with every syllable of `今回は完敗だ`, closing into a proud warm smile at `5451.333–5451.500 s` (`#18–#19`). Simultaneously, Admire Vega's mouth in left foreground parts slightly in quiet surprise (`5450.833–5452.000 s`, `#15–#22`).
- **(d) Vocal delivery & surrounding audio:** Warm, gracious, smiling, dignified concession delivered cleanly over the buoyant orchestral victory score and soft background crowd applause.

### B21.3 Skewers Held by Oguri Cap (`[5468.0, 5476.0]` s, native 1080p `b21_skewers_strip/f_0006.png`)
- Oguri Cap holds golden-brown panko-breaded fried food skewers (`串カツ / フライ`) drizzled with brown sauce in both hands:
  - **Right hand (screen-left):** **3 clearly countable wooden skewers** — far-left **fried shrimp (`エビフライ`)** with visible pink shrimp tail at bottom + brown sauce stripe, middle breaded cutlet skewer, and right breaded cutlet skewer with wavy brown sauce.
  - **Left hand (screen-right):** **2 clearly countable wooden skewers** of breaded cutlets with wavy brown sauce (plus a tiny dark brown-sauce edge peeking right against Meisho Doto's pink bangs on the far right, possibly a partially occluded 3rd skewer in her left hand — strictly verified visible count = **5 clearly visible wooden skewers**, possibly 6 if the occluded edge is a separate stick).

### B21.4 Curren Chan, Turf Embrace & Captured Phone Photo (`[5470.0, 5492.0]` s, `b21_photo_strip` & native 1080p `f_0090.png`)
- **(a) Curren Chan tear check (`5473.167–5483.500 s`, `#20–#82`):** Curren Chan **visibly sheds glistening tears** (`5474.833–5477.833 s`, `#30–#48`, clear tear beading/streaming at her eye corner), and **DOES NOT wipe her tear**—her hands never touch her face; she smiles warmly (`5479.000 s`), lifts her smartphone (`5481.833 s`), and taps the shutter (`5482.500–5483.333 s`).
- **(b) Turf embrace check (`5475–5484 s`):** **NO visual embrace/hug on the turf is shown onscreen.** Visuals remain on a continuous close-up of Curren Chan in the stands (`5473.167–5483.500 s`). Only **off-screen distant voices** are heard (`~5476–5480 s`): NTR cheerfully calling `綾部さん！ オペラオーちゃん！`, Admire Vega flusteredly protesting `ちょっと…!`, and TMO laughing `はっはっはっはっ！`, followed directly after Curren's shutter click (`5483.0 s`) by the captured photograph (`5483.667 s`).
- **(c) Captured triad photograph (`5483.667–5489.500 s`, native 1080p `f_0090.png` at `5484.833 s`):**
  - **LEFT — Admire Vega:** Arms **folded tightly across her chest**; head tilted slightly inward; **gentle, small closed-mouth smile with distinct rosy cheek blush**, warm eyes toward camera.
  - **CENTER — Narita Top Road:** **Left arm raised straight up high above frame** (right arm tucked down/behind—not visibly hugging); **beaming broad open-mouthed smile with eyes squeezed shut in joy (`^▽^`)** and warm blush.
  - **RIGHT — T.M. Opera O:** **Left arm bent up with fist loosely clenched near chest/collar**; head tilted slightly back; **wide boisterous open-mouthed laughing smile with eyes squeezed happily shut (`^▽^`)**.

### B21.5 Backstage Baskets, Footwear Huddle, Three-Way Fist Bump & Arena Transition (`[5495.0, 5580.0]` s)
- **Named backstage baskets (native 1080p `strip1/f_0031.png`, `f_0037.png`, `f_0145.png`, `strip2/f_0100.png`, `b21_tmo_basket_zoom.png`):**
  1. **`[ナリタ]トップロード様`:** Folded lavender fluffy towel; folded purple/white cheering towel printed `がんばれ トップロ[ード]`; pink smiling teru-teru bozu mascot doll with purple neck ribbon; small red-and-black horse-ear plush charm; **5 omamori amulets** (green `勝利`, light blue-grey `家…`, yellow/gold `必…`, red `けがな[く]`, pink patterned with red bow); clear water bottle with straw (`自然のめぐみ 天然水`) set beside basket at `5500.8 s`.
  2. **`アドマイヤベガ様`:** Folded pale sky-blue/teal towel; brown **`COCOA`** box; dark blue **`PROTEIN`** bar wrapper; brown/white **`ENERGY [VITA…]`** screw-cap jelly pouch; straw-equipped water bottle on table beside basket.
  3. **`テイエムオペラオー様`:** Folded coral-orange/peach towel; abundant bed of **red/coral roses** with green leaves; round/oval **silver-blue rimmed hand mirror** nestled amid the roses; straw-equipped water bottle beside basket.
- **Three-pair footwear huddle/circle shot:** **YES — `5551.500–5556.000 s` (`01:32:31.500–36.000`, `strip2/f_0070–f_0097`)**. Low floor-level shot framing all three pairs of boots in an inward-facing arc (LEFT: NTR purple bow boots; CENTER: TMO brown/gold-trimmed boots; RIGHT: AV black/white lace-up boots), showing NTR stepping her right foot forward (`5551.833–5552.833 s`, `負けませんから`) and AV stepping her left foot forward (`5553.833–5554.667 s`, `私だって`).
- **Three-way fist bump:**
  - **Initiation order:** (1) **T.M. Opera O** clenches and extends her right fist first (`5533.5–5534.5 s`); (2) **Narita Top Road** (`~5552 s`) and (3) **Admire Vega** (`~5554 s`) step forward during the low footwear shot; at the cut to the overhead three-shot at **`5556.167 s` (`f_0098`)**, all three fists are already touching at center (TMO right fist top, NTR right fist bottom-right, AV left fist left).
  - **Hold duration & break:** Held continuously onscreen from **`5556.167 s` through `5564.000 s`** (`~7.83 s` visible onscreen hold, cutting into tight macro fist close-up `5561.167–5564.000 s`), separating upward/outward on `では、行こうか！ / はい！` (`5564.167–5564.500 s`).
  - **Foley sound:** Crisp wooden-floor boot steps (`~5552.0 s`, `~5554.0 s`), NO cartoonish fist-impact thud onscreen—continuous muffled stadium **`「アンコール！ アンコール！」`** chants plus subtle leather/glove rustle on break (`5564.2 s`).
- **White-out arena transition (`[5565.0, 5576.0]` s, `b21_backstage_whiteout.jpg`):**
  - `5565.500–5566.167 s`: Warm golden backstage glow blooms rapidly to **pure full-frame white (`#FFFFFF`)** by `5566.167 s`.
  - `5566.167–5567.833 s` (`~1.67 s` pure white hold): Muffled backstage `「アンコール！」` chants **open up acoustically in stereo width and high-frequency brilliance**, losing backstage low-pass muffling to become live open-arena crowd roar.
  - `5568.000–5569.667 s` (`~1.67 s`): Fade-in from white reveals darkened arena filled with **uniform green lightsticks**, followed at `5571.000–5572.500 s` by spotlights snapping on, lightsticks bursting into **multicolor** (purple/gold/blue/green/pink), deafening cheering (`5571.4 s`), and cut at `5572.667 s` to backlit silhouettes of the three leads onstage right as the Winning Live piano intro starts (`~5573.3 s`).

---

## B22 — Winning Live `「イチバン星が駆ける空」` (`[5568.0, 5696.0]` s)

### B22.1 Phrase-by-Phrase Vocal Distribution (Audible Voice Timbre Separated from Onscreen Camera/Mouths)
Verified across `b22_live1..3.mp4` and exact native PGS cues (`b22_pgs/cue_01`–`cue_24`):
- `5573.3–5599.6 s`: Instrumental intro (solo piano + strings -> full band rock/pop groove entering `~5585.5 s`, no singing).
- `5599.677–5604.474 s` (`♪ 助走つけ 夢 -きたい- を超えてゆこう`): **Narita Top Road SOLO** (audible bright earnest timbre; onscreen NTR solo close-up singing).
- `5604.557–5606.267 s` (`♪ (Winding days)`): **T.M. Opera O + Admire Vega backing duet/harmony** (audible two-voice call; onscreen brief AV profile -> 3-shot with TMO & AV gesturing while NTR stands center).
- `5606.351–5612.774 s` (`♪ 自分らしい 不器用なひたむきさで`): **Narita Top Road SOLO** (audible NTR solo; onscreen 3-shot then NTR close-up singing).
- `5612.857–5617.779 s` (`♪ 伝説が 美しさ増すたび`): **T.M. Opera O SOLO** (audible resonant theatrical alto; onscreen TMO foreground center singing).
- `5617.862–5619.697 s` (`♪ (My best days)`): **Narita Top Road + Admire Vega backing call** (audible bright higher backing harmony; onscreen TMO close-up reaching out with NTR smiling on right flank).
- `5619.781–5626.037 s` (`♪ 世界中 拍手喝采 響いてく歌劇 -うた-`): **T.M. Opera O SOLO** (audible TMO solo holding sustained `うたぁー`; onscreen TMO center, briefly cutting at `5622–5623 s` to AV smiling & gesturing—AV's mouth is closed while TMO's solo sustains—then 3-shot with TMO singing center).
- `5626.871–5632.502 s` (`♪ 傷を抱く日も 導 -しるべ- のように`): **Admire Vega SOLO** (audible cool, slightly breathy alto; onscreen AV solo foreground singing).
- `5632.585–5636.047 s` (`♪ 煌めく思い 胸あるから`): **Admire Vega SOLO** (audible AV solo; onscreen AV touching hands with TMO then looking at NTR while AV sings).
- `5636.131–5640.426 s` (`♪ きっと星になれる`): **Admire Vega SOLO** (rising emotional climax into chorus pickup; onscreen AV singing foreground with NTR & TMO behind).
- `5640.510–5647.100 s` (`♪ 走り続けよう` / `♪ どんな未来でも誓うから`): **ALL THREE LEADS IN FULL UNISON + HARMONY** (audible full 3-voice chorus; onscreen wide 3-shot -> quick solo smiles of TMO, NTR, AV).
- `5647.183–5653.773 s` (`♪ 諦めないハート` / `♪ 見ていて欲しい`): **ALL THREE LEADS IN FULL UNISON + HARMONY** (onscreen 3-shot drawing glowing star trails, all three mouths singing -> crowd & Okita cutaways).
- `5653.857–5660.446 s` (`♪ キラリ瞬く` / `♪ 君と作ってく Starry heavens`): **ALL THREE LEADS IN FULL UNISON + HARMONY** (audible 3-voice unison throughout, even during NTR's foreground solo close-up `5654–5656 s` before cutting back to wide 3-shot `5657–5660 s`!).
- `5660.530–5667.871 s` (`♪ いつかの夢が` / `♪ 今日の空へ`): **ALL THREE LEADS IN FULL UNISON + HARMONY** (soaring sustained final note `空へー`; onscreen arena star-dome cutaway -> overhead 3-way circular dance pose -> rear-stage wide).
- `5667.9–5683.0 s`: Instrumental rock/orchestral outro into grand final chord (`~5682.5 s`).

### B22.2 Native PGS + Audio Deep Check (`[5599.0, 5668.0]` s, `b22_pgs_crops.jpg` + native 1080p PNGs)
*(Note: Stream 2 PGS renders alternate readings inline flanked by hyphens `kanji -reading-`, NOT small superscript furigana above kanji.)*
- **(a) `煌めく思い 胸(に)あるから` (`cue_10_5634.316.png`, `5632.585–5636.047 s`):**
  - **Verbatim PGS bitmap:** **`♪ 煌めく思い 胸あるから`** (**`に` IS OMITTED**).
  - **Sung audio (AV solo):** **`きらめく おもい むね あるから`** (**`に` IS OMITTED** on audio as well).
- **(b) EVERY kanji-with-reading pair in the song:**
  1. **`夢 -きたい-`** (`cue_03_5602.075.png`, `5599.677–5604.474 s`): PGS prints **`♪ 助走つけ`** / **`　 夢 -きたい- を超えてゆこう`** -> NTR sings **`きたい`** (`きたいを こえてゆこう`). *(By contrast, `cue_18_5661.718.png` at `5660.530–5662.907 s` prints **`♪ いつかの夢が`** with NO inline reading, and all three sing **`ゆめ`**!)*
  2. **`歌劇 -うた-`** (`cue_08_5622.909.png`, `5619.781–5626.037 s`): PGS prints **`♪ 世界中 拍手喝采`** / **`　 響いてく歌劇 -うた-`** -> TMO sings **`うた`** (`ひびいてく うたぁー`, NOT `オペラ`).
  3. **`導 -しるべ-`** (`cue_09_5629.686.png`, `5626.871–5632.502 s`): PGS prints **`♪ 傷を抱く日も`** / **`　 導 -しるべ- のように`** -> AV sings **`しるべ`** (`しるべの ように`).
- **(c) `~5648.5 s` (`cue_14_5648.747.png`, `5647.183–5650.311 s`):**
  - **Verbatim PGS bitmap:** **`♪ 諦めないハート`** (**`ハート`**, NOT `ノート`).
  - **Sung audio:** **`あきらめない はーと`** (**`ハート`**, NOT `ノート`).

### B22.3 Live Audio Mix & Closing Spoken Lines (`[5571.0, 5696.0]` s)
- **Live mix profile:** Loud open-arena cheering erupts on spotlight reveal (`5571.4–5575 s`), then **fades smoothly beneath the studio-clean vocal/instrumental mix** during the piano intro (`5574–5584 s`). Throughout the song (`5585–5682 s`), vocals and pop-rock band instrumentation dominate cleanly in studio-polished fidelity with subtle concert-hall air/reverb and restrained distant audience cheering only swelling subtly on transitions (`~5586 s`, `~5640 s`) before **massive full-arena crowd cheers & applause burst back to full foreground** right on the final cadence (`~5682.5–5688.0 s`) and die cleanly into black silence (`~5688.5–5691.5 s`).
- **Spoken lines in `[5688.0, 5696.0]` s (`b22_pgs/cue_22`, `cue_23` & `b23_ed1.mp4`):**
  - `5691.644–5693.688 s` (audio `5691.80–5692.90 s`): PGS **`♪ 位置について`** — bright multi-voice female **unison ensemble** (ED cast opening call with arena/hall reverb over pure black screen, leading directly into the ED song).
  - `5694.856–5695.815 s` (audio `5695.05–5696.20 s`): PGS **`♪ よーいどん`** — matching bright female **unison ensemble** shouted right into the metallic starting-gate **clang** (`~5695.90–5696.20 s`) launching `「うまぴょい伝説」`!

### B22.4 Stage Blocking, 2D vs. 3DCG Cuts, Costumes/Lightsticks & Closing Star-Backdrop (`b22_live_1fps` + `b22_exit_check`)
- **Relative center vs. wing/flank & solo shares (`5573–5687 s`, 115 s stage visuals):**
  - **Center placement:** **Narita Top Road** anchors center across the clear majority (~75–80%) of 3-lead wide/ensemble formations (intro `5573–5595`, verse 1 `5605–5608`, chorus 1 `5640–5649`, chorus 2 `5657–5660`, rear-stage outro `5667–5673`, and final pose `5679–5687`). **T.M. Opera O** rotates to center for her solo verse (`5612–5624 s`, ~12 s), and **Admire Vega** commands foreground focal center/right during her solo verse (`5626–5637 s`, ~11 s), returning to the wings/flanks during group choruses and finale.
  - **Solo foreground shots:** Balanced by verse (~13–14 s total for NTR across `5599–5611`, `5654–5656`, `5677–5678`; ~13 s for TMO across `5612–5623`, `5674–5675`; ~11–12 s for AV across `5626–5636`, `5676–5677`).
- **2D vs. 3DCG cuts:** Predominantly crisp **2D hand-drawn animation** for close-ups, solo verses, dramatic poses, and audience cutaways (`5573–5585`, `5594–5639`, `5645–5656`, `5674–5687`), interleaved with smooth cel-shaded **3DCG wide/tracking choreography cuts** (`5586–5593` full-body dance & bootwork, `5640–5644` chorus start wide rotation, `5657–5660` full-stage star burst, `5667–5673` long rear-stage crane shot looking out over the arena).
- **Costume & lightstick framing:** All three perform in their **racewear** (no separate concert dresses). Audience lightsticks shift from uniform green (`5569–5571 s`) to dense multicolor (purple/pink, gold/yellow, blue/cyan) paired with fan uchiwa (`ナリタトップロード`, `アドマイヤベガ`) and Okita smiling warmly waving a pink lightstick (`5594–5595 s`, `5652–5653 s`).
- **Closing star-backdrop configuration & exact exit PTS (native 1080p `f_0111.png` `5682 s`, `f_0114.png` `5685 s`, `b22_exit_check`):**
  - Final pose (`5679–5687.917 s`, viewer L-to-R: **Admire Vega [left]**, **Narita Top Road [center]**, **T.M. Opera O [right]**) backed by a faceted diamond-argyle LED stage screen displaying **three large glowing four-pointed stars** aligned directly behind each lead in their signature hues: **CYAN/BLUE star (left, AV)**, **WHITE/PINK star (center, NTR)**, **GOLD/YELLOW star (right, TMO)**, echoed on both flanking arena video towers as the camera pulls back over the glowing crowd.
  - **Exact exit PTS:** Last lit arena frame at **`5687.917 s`** (`01:34:47.917`, `mean_luma = 130.20`) -> **hard cut to pure black (`mean_luma = 0.00`) at `5688.000 s` (`01:34:48.000`)**.

---

## B23 — Ending Theme `「うまぴょい伝説」`, Complete Credits & Ending Tail (`[5691.0, 5948.485]` s)

### B23.1 Complete Native-1080p Onscreen Credit Transcription (`[5695.0, 5942.0]` s)
Verified directly from native 1920x1080 PNG frames (`b23_credits_strip/f_0014`, `f_0016`, `f_0019`, `f_0021`, `f_0076`, `f_0080`, `f_0082`, `f_0088`, `f_0089`, `f_0091`, `f_0093`):

#### A. Sound & Music Credits (Verbatim)
- **Sound Staff (`f_0076.png`, `f_0080.png`, `f_0082.png`, `~5842–5856 s`):**
  - `音響監督`：`金崎貴臣`
  - `録音`：`山口貴之`
  - `録音助手`：`齋藤　栞`
  - `音響効果`：`小山恭正`
  - `アフレコスタジオ`：`dugout studio` / `タバック`
  - `ダビングスタジオエンジニア`：`小笠原良汰`
  - `ダビングスタジオコーディネート`：`志田直之`
  - `ダビングスタジオ`：`東映デジタルセンター`
  - `音響制作担当`：`岡田拓郎` / `小澤亜美`
  - `音響制作`：`dugout`
  - `音楽プロデューサー`：`内田哲也`
  - *(Immediately followed by `編集` `MADBOX` `木村佳史子`.)*
- **Standalone `音楽` (BGM composer) credit check:** **DEFINITIVELY ABSENT — NO standalone `音楽` credit appears anywhere in `[5695.0, 5942.0]` s.**
- **Song Credits (`f_0088.png`, `f_0089.png`, `f_0091.png`, `f_0093.png`, `~5866–5884 s`):**
  1. **`オープニング主題歌`**
     - タイトル：`「Glorious Moment!」`
     - `作詞：松井洋平`
     - `作曲・編曲：三好啓太`
     - `歌`：
       - `ナリタトップロード (CV.中村カンナ)`
       - `アドマイヤベガ (CV.咲々木 瞳)`
       - `テイエムオペラオー (CV.徳井青空)`
  2. **`エンディングテーマ`**
     - タイトル：`「うまぴょい伝説」`
     - `作詞・作曲・編曲：本田晃弘`
     - `歌` (**8 credited singers total**):
       - `ナリタトップロード (CV.中村カンナ)`
       - `アドマイヤベガ (CV.咲々木 瞳)`
       - `テイエムオペラオー (CV.徳井青空)`
       - `メイショウドトウ (CV.和多田美咲)`
       - `カレンチャン (CV.篠原 侑)`
       - `ハルウララ (CV.首藤志奈)`
       - `ライスシャワー (CV.石見舞菜香)`
       - `オグリキャップ (CV.高柳知葉)`
  3. **`挿入歌`**
     - タイトル：`「イチバン星が駆ける空」`
     - `作詞：真崎エリカ`
     - `作曲・編曲：本多友紀 (Arte Refact)`
     - `歌`：
       - `ナリタトップロード (CV.中村カンナ)`
       - `アドマイヤベガ (CV.咲々木 瞳)`
       - `テイエムオペラオー (CV.徳井青空)`
  - *(Followed by `ライブ振付`: `村上雅貴 (ソリッド・キューブ)` and `ライブ振付協力`: `Jakko` / `松本 渚` / `春日麻里`.)*

#### B. Complete Cast Credit Roll (`キャスト`, Verbatim from `f_0014.png`, `f_0016.png`, `f_0019.png`, `f_0021.png`, `~5716–5738 s`)
- `ナリタトップロード`：`中村カンナ`
- `アドマイヤベガ`：`咲々木 瞳`
- `テイエムオペラオー`：`徳井青空`
- `メイショウドトウ`：`和多田美咲`
- `カレンチャン`：`篠原 侑`
- `オグリキャップ`：`高柳知葉`
- `スペシャルウィーク`：`和氣あず未`
- `キングヘイロー`：`佐伯伊織`
- `セイウンスカイ`：`鬼頭明里`
- `ハルウララ`：`首藤志奈`
- `ライスシャワー`：`石見舞菜香`
- `沖田トレーナー`：`土田 大`
- `ナレーション`：`藤井ゆきよ`
- `実況`：**`本泉莉奈`**
- `ナリタトップロードの父`：**`赤城 進`**
- `同級生`：`天希かのん` / `ブリドカットセーラ恵美` / `野村香菜子`
- `後輩`：`川口 桜` / `原 奈津子`
- `酒屋`：`最上嗣生`
- `八百屋`：`酒巻光宏`
- `花屋`：`中野さいま`
- `パン屋`：`根本優奈`
- `布団屋`：`遠藤広之`
- `街の人`：`露崎 亘`
- `ファン`：`光富崇雄` / `安田陸矢`
- `観客`：`石井一貴` / `町本成史` / `佐藤 倫` / `藤崎雄大` / `佐藤正幸` / `石黒史剛` / `三瓶雄樹` / `星 祐樹` / `田島章寛` / `堀金蒼平` / `大桃陽介` / `中込尚哉` / `高橋美咲子` / `仁見紗綾` / `秋山絵理` / `和久野愛佳` / `田中那美`
- `解説`：**`山本昌広`**
- **Specific targeted cast verifications:**
  - **Admire Vega's twin sister:** **NO separate credit appears anywhere** in the cast list.
  - **Narita Top Road's father:** **YES — credited** (`ナリタトップロードの父`：`赤城 進`).
  - **Special Week, King Halo, Seiun Sky:** **ALL THREE credited in cast** (`スペシャルウィーク`：`和氣あず未`; `キングヘイロー`：`佐伯伊織`; `セイウンスカイ`：`鬼頭明里`) — though none of the three are among the 8 credited ED singers.
  - **Exact role labels for `本泉莉奈` and `山本昌広`:** `本泉莉奈` = **`実況`** (Race Announcer); `山本昌広` = **`解説`** (Race Commentator).

### B23.2 ED Vocal Distribution & PGS Verification (`[5695.0, 5940.0]` s, `b23_ed1..6.mp4` & `b23_pgs_crops.jpg`)
- **Audible vocal distribution outline (`「うまぴょい伝説」`, 8-singer ensemble):**
  - `5691.8–5707 s`: Multi-voice unison intro calls (`位置について！ よーいどん！`) -> full-group chant/cheer call-and-response (`うーーっ (うまだっち) / うまぴょい！ うまぴょい！ / 3 2 1 Fight!!`).
  - `5707–5724 s` (Verse 1): Rapid **solo/small-group line trading with energetic ensemble interjections** (bright rapid call-and-response trades across the 8 cast voices including NTR, TMO, AV, Urara, Curren, Doto, Rice, Oguri).
  - `5725–5739 s` (Pre-chorus 1 `今日の勝利の女神は…`): Full bright ensemble harmony/unison -> group chant `ドキドキドキ…`.
  - `5740–5767 s` (Chorus 1 `君の愛馬が ずきゅんどきゅん…`): Full **8-voice unison/chorus** with punctuating solo/subset high-energy callouts (`ふっふー！`, `3 2 1 Fight!!`, `うーっ (はい!)`) and a brief solo/lead-colored soaring line on `こんなレースは はじめて` (`~5747–5751 s`, TMO/lower lead prominence!).
  - `5778–5796 s` (Verse 2 `あと5ふんー…`): Rapid-fire **solo lead lines alternating with tight group call-and-response replies** (`ねむいー / だるいー`, `ひもじー / しゃもじー`, `水着 / せーふく`, `ぱじゃまー / 寝るなー！`).
  - `5796–5813 s` (Pre-chorus 2 `今日のステージの女神は…`): Full ensemble unison -> `すきすきすき…`.
  - `5814–5840 s` (Chorus 2 `君の愛馬が…`): Full 8-voice unison chorus + callouts (`3 2 1 Fight!!`).
  - `5841–5869 s` (Bridge / rally cheer section `さあ、盛り上がってまいりました！` -> `はいはい、いかす諸君…` -> `そうだっ あと出しじゃんけんしよー！`): Rapid theatrical **solo/duo MC callouts** (NTR/TMO/Curren/Urara/etc. trading lines) answered by rowdy full-group shouts (`はぁー！？`, `しょいっ！！`).
  - `5870–5884 s` (Slow lyrical ballad bridge `この気持ち届くなら… こんなあたしじゃダメだよねー`): Softened tender ensemble unison/harmony -> massive build `うーーーーっ ばきゅーん！` (`5882–5885 s`).
  - `5885–5937 s` (Final double chorus): Full-power **8-voice unison chorus** + callouts (`3 2 1 Fight!!`, `うーっ ばい！`), ending cleanly at **`~5937.5 s`**.
- **Native PGS vs. Audio verification (`5778–5788 s` & `5862–5876 s`, `b23_pgs_crops.jpg`):**
  - **`5778–5788 s` (`ed_03`–`ed_11`):**
    - `5778.627`: `♪（3 2 1 Fight!!）`
    - `5780.024`: `♪ あと5ふんー` / `（めざめのチュウ）`
    - `5781.005`: `♪ ねむいー` / `（だるいー）`
    - `5781.713`: `♪ ひもじー` / `（しゃもじー）`
    - `5782.735`: `♪ 世紀の覚醒` / `（2度寝ー 3度寝）`
    - `5784.112`: `♪ 遅刻だ後追い` / `（馬場おも ずどーん）`
    - `5785.550`: `♪ いなづまダーッシュ！` / `（極上ジャーンプ！）`
    - `5786.948`: `♪ これって無敵の` / `（始まりまいばい）`
    - `5788.325`: `♪ めざせー攻めカワ` / `（鉄板 着まわし）`
  - **`5862–5876 s` (`ed_14`–`ed_20`):**
    - `5863.628`: `♪ そうだっ` / `あと出しじゃんけんしよー！`
    - `5864.963`: `♪（はぁー！？）`
    - `5866.528`: `♪ だっさなっきゃ負けよ` / `じゃいけん しょい！`
    - `5868.738`: `♪（しょいっ！！）` / `うーーーーーー`
    - `5871.199`: `♪ この気持ちー 届くならー`
    - `5874.097`: `♪ 君のいろーに` / `そーまーるーよー`
    - `5876.871`: `♪ こんなーー` / `あたーしじゃー`
  - **Calendar date check:** **STRICTLY lyric and countdown (`3 2 1 Fight!!`) text—ZERO calendar date text appears** in either Stream 2 PGS or Stream 1 audio.

### B23.3 Final Tail Visual Check (`[5940.0, 5948.485]` s, `b23_tail_strip` & native 1080p `f_0008.png`, `f_0016.png`, `f_0017.png`)
- `5940.0–5941.5 s` (`#01–#04`): `製作 Cygames` fades smoothly out to black by `5941.5 s`.
- `5942.0–5946.0 s` (`#05–#13`, verified at native 1080p `f_0008.png` `01:39:03.500`): Lower-right white text and logos fade in cleanly and hold sharp on pure black:
  - **`© Cygames, Inc.`**
  - Circular **`CONTENT JAPAN`** (`CJ` globe emblem)
  - Rounded-rectangle Eirin classification mark **`映倫`** / **`EIRIN`** with exact classification number **`124458`** directly below it.
- `5946.5–5948.442 s` (`#14–#17`): Clean smooth fade out across `5946.5–5947.0 s`, reaching **clean pure black** from **`5947.5 s` (`f_0016.png`) through `5948.442 s` (`f_0017.png` / EOF)** with total silence.
