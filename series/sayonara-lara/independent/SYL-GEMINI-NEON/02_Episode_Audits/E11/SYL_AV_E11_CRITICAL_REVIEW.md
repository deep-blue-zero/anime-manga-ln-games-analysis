---
artifact_id: SYL_AV_E11_CRITICAL_REVIEW
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Independent Critical Review — Sayonara Lara Episode 11 (第11話「魔女グレイス」)

- **Episode:** *Sayonara Lara* (さよならララ) — Episode 11 (`第11話「魔女グレイス」`)
- **Role:** Independent Critical Reviewer (Two-Phase Adversarial Audit)
- **Audit Scope:** Strictly E11 primary audiovisual witnesses + E11 four-draft packet (`SYL_AV_E11_OBSERVATION_LOG_FROZEN.md`, `SYL_AV_E11_SPEC_A_CHARACTER.md`, `SYL_AV_E11_SPEC_B_LANGUAGE.md`, `SYL_AV_E11_SPEC_C_FORM.md`). Zero exposure to canonical repository analyses (`series/sayonara-lara/`), `SYL_EP11_DEEP_READING.md`, or E12 files.
- **Timebase Convention:** Source MKV timeline (`00:00.000`–`24:00.896`, `23.976 fps`); untouched ABEMA Japanese CC SRT aligned via verified zero-drift constant offset **`MKV = ABEMA - 0.123 s`**.
- **Reviewer Media Directory:** `[external-av-audit-workspace]\01_Working_Media\E11\reviewer\` (read-only isolation maintained; `diag/`, `spec_a/`, `spec_b/`, `spec_c/` untouched).

---

## 0. Capability Receipt & Two-Phase Blindness Attestation

```yaml
blind_order_achieved: true
reasoning_control_observed: UNKNOWN
canonical_repo_or_e12_accessed: false
phase1_primary_sources_inspected_before_any_draft:
  continuous_av_segments_direct_read:
    - E11_seg1_00m00s_06m10s.mp4
    - E11_seg2_06m00s_12m10s.mp4
    - E11_seg3_12m00s_18m10s.mp4
    - E11_seg4_18m00s_24m01s.mp4
  japanese_srt_full_read:
    - さよならララ.S01E11.魔女グレイス.WEBRip.ABEMA.ja[cc].srt (Cues 1–330, 1322 lines)
  phase1_extracted_and_directly_inspected_media:
    stills_1080p_count: 17 # f_01..f_17 (GPU NVDEC -hwaccel cuda)
    high_fps_strips_count: 2 # strip_01 (3 fps, 12:15–12:24), strip_02 (2 fps, 23:44–23:58)
    lossless_flac_wav_clips_count: 5 # aud_01..aud_05 (48 kHz 16-bit PCM from ep11.complete-audio.flac)
phase2_drafts_inspected_100pct:
  - SYL_AV_E11_OBSERVATION_LOG_FROZEN.md (Principal)
  - SYL_AV_E11_SPEC_A_CHARACTER.md (Spec A)
  - SYL_AV_E11_SPEC_B_LANGUAGE.md (Spec B)
  - SYL_AV_E11_SPEC_C_FORM.md (Spec C)
phase2_forensic_verification_media_extracted_and_inspected:
  stills_1080p_count: 17 # verify/v01..v17 (GPU NVDEC -hwaccel cuda)
  high_fps_strips_count: 3 # verify/vstrip01 (4 fps), vstrip02 (2 fps), vstrip03 (2 fps)
  lossless_flac_wav_clips_count: 8 # verify/vaud01..vaud08 (lossless PCM)
nvdec_gpu_decoding_status: "All video extractions used -hwaccel cuda on RTX 3080 Ti with zero fallbacks."
```

**Direct Capability Verification Notes:**
1. **Continuous AV Perception (`read_file` on MP4 segments):** Independently verified full visual and spoken/musical audio perception across `E11_seg1`–`E11_seg4` (`1.0 fps` continuous visual sampling plus synchronized audio). Confirmed where `1.0 fps` misses sub-second cuts (notably `12:21.00–12:22.25` blade-split + underwater Rigmor eye-snap, and `23:48.5–23:51.5` C-part framing).
2. **High-Resolution Stills & Strips (`read_file` on JPG/PNG):** Independently resolved 1080p typography (full ED cast/staff kanji at `22:07`, `TANUTANU`, `第1位`, `JAH`, cocoa can label), finger digit placement on rings, six-petaled narcissus clasp geometry, and hair/braid silhouettes.
3. **Lossless Phonetic & Acoustic Verification (`read_file` on 48 kHz WAV clips from `ep11.complete-audio.flac`):** Independently discriminated single-mora lexical divergences (`人を集めろ!` vs. `兵を集めろ!`, `はっ!` vs. `はい`, `本当は私の方がいい子だよ` vs. ABEMA Cue 239, `あたし` vs. `わたし` at Cue 293, `娘たちを見よ` vs. `娘たちよ！見よ` at Cue 240) and voice-actor identity across Grace's metamorphosis (`小倉 唯` persisting through `13:43–14:36`, handing off to `深見梨加` at `17:03`).

---

## 1. Phase 1 Raw Independent Observations (Recorded Blind Prior to Draft Reads)

### 1.1 Verbatim Episode Structure & Cast/Staff Credit Verification (`22:07`, `f_12`)
- **Structure:** Cold open (`00:00`–`01:05`, underwater twin mermaids Young Grace & Rigmor approaching the dark ruined castle; right middle finger wearing the dark-blue/red oval royal ring at `00:04`, `f_01`) -> OP (`01:06`–`02:35`) -> **No episode title card** (`02:37` enters directly on dark water ripples framed by red coral) -> **No mid-episode eyecatch** (`12:00`–`12:25` runs unbroken through the cobalt balcony trauma) -> Story-integrated special ED (`21:54.3`–`23:28.5`, `Hearts Glow` over Mari & Kon-chan domestic montage + shattering mirror benediction) -> Unscored farewell (`23:28.5`–`23:44.5`) -> Post-credit cliffhanger C-part (`23:45.0`–`23:59.0`) -> **No Next Episode Preview (NEP)**.
- **Verbatim ED Cast Credits (`22:07.0`, `f_12_22m07s_ed_cast_credits.png`):**
  - `ララ`: 菱川花菜 | `茉里`: 川石奈奈 *(also voices Child Mari in Kansai/Shiga dialect at `21:14–21:53`)* | `グレイス`: 深見梨加 | `リサ`: 津田美波 | `ローワン`: てらそままさき | `ルナ`: 井上ほの花 | `ラウラ`: 庄司宇芽香 | `グレイス(若い頃)`: 小倉 唯 | `ローワン(若い頃)`: 土屋神葉 | `リグモア`: 石原夏織 | `老婆`: 斉藤貴美子 | `ウミヘビ`: 勝 杏里 | **`騎士`: 山元聖也** *(explicitly credited as Knight, NOT Prince)* | `人魚たち`: 上田 瞳, 天野聡美, 野田てつろう, 内田修一, 佐久間元輝.
  - Core staff verified in credits: 脚本 `青瀬宥介`, 絵コンテ・演出 `佐藤陽将`, 作画監督・ゲストキャラクターデザイン `中村真由美`.

### 1.2 Five Reviewer-Selected Non-Focal / Ordinary-Life / Minor-Character Passages (Blind Phase 1)
1. **Passage A — Elder Crone (`老婆`) & Uncredited Orange-Caped Attendant (`03:49`, `10:58–11:02`; `f_02`, `f_08`):**
   - At `03:49` (`f_02`), the Elder Crone wears a dark navy hood bearing a pale crescent-moon insignia, with pale jagged locks overhanging and concealing her eyes. Standing silently just to her left is a petite brown-haired bob-cut mermaid attendant with olive-yellow eyes, fin/gill ears, and a jagged bright-orange short cape over a teal dress.
   - At `10:58–11:02` (`f_08`), after the palace light is restored, the same Crone and orange-caped attendant stand atop a pink coral balcony watching the palace turret where Young Rowan and Rigmor stand silhouetted against warm golden lit windows (with a diagonal line of pink light beads stretching across the dark water). It is the **attendant**—not the Crone—who softly notices Rigmor's lingering sorrow over her missing twin (`お寂しそうですね……` / `ご姉妹が……`), while the Crone sternly shuts down the sentiment by insisting Rigmor has fulfilled her duty.
2. **Passage B — Sunken-Ship Annunciation Triptych & Anatomical Misreading (`04:12–04:14`; `f_03`, `f_04`):**
   - Inside the sunlit sunken wreck, Young Grace and Rigmor examine a three-panel Renaissance Annunciation triptych resting upright in a wooden frame: left panel shows a barefoot saint in salmon drapery holding a staff; center panel shows a kneeling winged angel in red facing a seated Virgin Mary in a blue cloak holding an open book; right panel shows a bearded saint holding a cross.
   - At `04:12` (`f_03`), Grace points at the lower blue robe of the seated Virgin (`2本の棒が股ぐらから生えている`). At `04:14` (`f_04`), Rigmor points unmistakably at **the kneeling angel's two wings**, asking `どうして背びれがふたつもあるの？`.
3. **Passage C — Human Courtship Peripheral Details: Knight's Sunburst Pendant & Aristocratic Household (`09:18`, `11:20.5`; `f_05`, confirmed in Phase 2 `v06`):**
   - At `09:18` (`f_05`), the Knight wears a segmented gold chain holding a downward-pointed golden sunburst pendant enclosing a pale blue-white circular gem with a faint dark oval inclusion—visually establishing his aristocratic wealth and solar/light motif before a single line of courtship dialogue is spoken.
   - Inside his manor at `11:20.5` (`v06`), while the Knight guides Grace by the waist as she holds a hand mirror, a background **human maid in a white mobcap and apron carrying folded garments** walks past on the left—an ordinary domestic marker situating Grace's brief land romance inside a staffed noble household rather than an abstract fairytale vacuum.
4. **Passage D — Umihebi Surfacing & Mirror-Chamber Retainer Discipline (`16:19`, `17:33–17:54`; `f_09`, `aud_03`):**
   - At `16:19` (`f_09`), Umihebi (`勝 杏里`) rises visibly out of the magenta mirror-chamber pool right beside Mari: a black-and-blue banded sea serpent with a pale hollow-socketed skull-like head and curved fangs.
   - Listening blind to `aud_03` (`17:33–17:54`) exposes an abrupt sociolinguistic bifurcation: Umihebi barks harsh bare imperatives (`起きろ`, `目をそらすな!`, `見届けろ`) and `お前` at Mari, yet drops immediately into reverent archaic retainer speech (`グレイスさま`, `あなた様`, and a clipped glottal **`はっ!`** at `17:42.41` where ABEMA prints polite `はい`) the instant Witch Grace speaks.
5. **Passage E — Child Mari's Dusk Rescue & Silent Custom-ED Domestic Vignettes (`21:12–22:45`; `f_11`, `f_13`–`f_16`, `v13`, `aud_04`):**
   - At `21:30` (`f_11`), Child Mari (`川石奈奈`, grounded Kansai/Shiga dialect: `あかん`, `まだ死なんでいいで`) wears an orange zip hoodie, a silver cross on a dark cord around her neck, and a teal rucksack with red boxing gloves hanging off the back, cautiously prodding the stranded fish with **one thin twig** (`f_11`, `aud_04`).
   - Across the silent custom-ED montage (`22:06–22:45`):
     - `22:12` (`f_13`): Brief silent cameo of a bearded, bespectacled adult man (Makoto) wearing an apron and carrying a shopping bag, smiling in the doorway as Child Mari kneels nose-to-glass before the new tank.
     - `22:16.5` (`f_14`): On a sunlit wooden balcony/table beside a smartphone and a dark brown cocoa can (`コ...ア`), Mari eats a fish-shaped taiyaki while **Kon-chan actively nibbles a bite of taiyaki/crust inside the ruffled glass fishbowl**.
     - `22:22` (`f_15`): Mari in a cream **`TANUTANU`** tanuki-print T-shirt hoists a golden **`第1位`** boxing-glove trophy straight toward the aquarium.
     - `22:27` (`f_16`): Older Mari peers behind the aquarium tank holding a printed sheet/pamphlet labeled **`JAH`** beside a shelf holding an amethyst geode and white quartz cluster.
     - `22:32` (`v13`, verified Phase 2): Beneath the full moon where teen Mari catches newly arrived Lara, the tiny round glass fishbowl rests on the lakeside pavement directly between Mari's feet.

### 1.3 Early Blind Phase 1 Catches & Honest Phase 2 Self-Correction
- **High-FPS Catch (`strip_01`, `12:15–12:24`):** Revealed that at `12:21.00–12:21.50` the jaw-blade splits *wide open* (with a cracked pale tongue emerging from inside the weapon), followed immediately at `12:21.75–12:22.25` by a sub-second hard cut underwater to **Rigmor** snapping her eyes open on the sharp shock gasp (`はっ!`) — completely invisible at `1.0 fps`.
- **Blind Subtitle Divergences Caught (`aud_01`, `aud_02`, `aud_03`):** Caught `Cue 180` audible **`人を集めろ!`** vs. ABEMA `兵を集めろ!`; `Cue 251` audible **`はっ!`** vs. ABEMA `はい`; and `Cue 239` (`16:41.44`) audible **`本当は私の方がいい子だよ`** vs. ABEMA `ほんとに私たちもこんな所から生まれてきたの?`.
- **Transparent Reviewer Self-Correction (Phase 1 -> Phase 2):** Inspecting small contact-sheet tiles in Phase 1 (`strip_02`, `23:44–23:58`), I initially hypothesized that the dark-purple braided hair silhouette at far left of `23:48.5–23:50.0` belonged to Lisa. Re-checking at full 1080p in Phase 2 (`v10`, `v15`, `v16`, `v17`) **refuted my own Phase 1 guess**: Lisa (`v10` left) has straight, loose, unbraided hair, whereas **Lara** wears the thick segmented dark-purple braid secured by a blue 5-pointed star clip. Shots `23:48.5–23:51.0` are over-the-shoulder reverse angles behind Lara facing Rowan; Lisa is not visible in those frames.

---

## 2. Cross-Draft Factual & Interpretive Audit Matrix

| Audit Dimension | Principal (`OBSERVATION_LOG_FROZEN`) | Spec A (`SPEC_A_CHARACTER`) | Spec B (`SPEC_B_LANGUAGE`) | Spec C (`SPEC_C_FORM`) | Reviewer Ground-Truth Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Clock Calibration (`MKV = ABEMA - 0.123 s`)** | Verified (`0.000 s` MKV origin). | Verified (`-0.123 s`). | Verified across 330 cues, zero drift (`0.000 s`). | Verified (`0.000 s` MKV origin; 123 ms offset). | **AGREED** across all 4 drafts. |
| **2. Structural Bookends (Title Card / Eyecatch / NEP)** | `E11-OBS-004` (L56): No title card; **BUT Sec. 7 Freeze Seal (L289) contradicts itself** (`"including cold open, title card..."`). | Accurately notes integrated ED and C-part. | Confirms no title card, no eyecatch, no NEP. | Pixel-verifies no title card (`strip01`), no eyecatch, no NEP. | **`MUST_FIX` (`MF-11`)** on Principal Sec. 7 boilerplate seal. |
| **3. Cast Credits & Character Names (`22:07`, `f_12`)** | Exact credits; uses cross-episode names (`Lisa`, `Kōta`, `Makoto`, `Okishima`, `Kon-chan`) without tagging cross-ep provenance. | Exact credits; rigorously keeps `リサ`/`ルナ`/`ラウラ` and `Makoto` `GENUINELY_OPEN` in blind E11 scope. | Exact credits; keeps `ルナ`/`ラウラ` open, but binds `リサ` (`INF`) to both Scene 6 and Cue 241. | Exact credits & full staff transcription (`edprop01`–`ed09`). | **`CAUTION` (`C-03`)** on Spec B's over-specific `リサ` binding for Cue 241 and Principal's untagged cross-episode naming. |
| **4. Speaker & VA Attribution (`09:26`, `10:00`, `12:22`, `12:55`, `16:17`, `16:41`)** | Mostly sound; omits sisters Cues 239 & 241 at `E11-OBS-018` (L179) and misquotes Cue 240 as `六人目の娘`. | Cleanest behavioral & speaker attribution; keeps `16:41` sisters properly scoped. | **Errors:** Cue 131 (`09:26`) assigned to Young Rowan (L55, L410); `12:22` gasp assigned to Young Grace (L54, L87, L464, L709); Cue 239 misheard; Cue 240 marked clean match. | **Severe errors:** Calls `08:11–08:42` Grace/Rowan debate; `10:00` "Elder's proclamation"; `12:55` Grace VA switch `小倉 唯 -> 深見梨加`; `16:17–16:30` "disembodied mirror voice". | **`MUST_FIX` (`MF-02`, `MF-03`, `MF-04`, `MF-05`, `MF-09`)**. |
| **5. `12:13–12:22` Cobalt Trauma & Jaw-Blade Mechanics** | Correctly self-corrects blade opening at `12:21` and closing at `12:51` (`6.1.3`); slightly over-interprets involuntary tear-forging in obs log (`E11-OBS-013`). | **Error:** Claims blade **"snapping shut"** at `12:21.17–12:21.50` (L85). Properly keeps volition `GENUINELY_OPEN`. | Clean acoustic measurements; **Error** on `12:22` shock gasp speaker (Grace instead of Rigmor). | **Catastrophic Hallucination:** Claims blade **"slices Grace's tongue"** / **"severed tongue"** / **"destroys Grace's voice"** (L53, L85, L123, L152, L224, L237); wrongly claims Knight's mouth is moving silently `12:15.5–12:20.5`. | **`MUST_FIX` (`MF-01`, `MF-03`, `MF-07`)**, **`CAUTION` (`C-04`)**, **`PRESERVE_OPEN` (`PO-02`)**. |
| **6. `13:17–13:50` Mob Attack & Rigmor's Shield** | Accurate: Rigmor intercepts spears for motionless Grace. | Accurate: Grace passive/resigned; Rigmor intercepts spears; two competing readings of passivity. | Accurate dialogue cues (`187–199`). | **Error:** Repeatedly fabricates **"dark cavern carnage" / "the massacre"** (L69, L124, L154–155, L234). *(Good catch: `blackdetect` false positive at `13:36–13:50`.)* | **`MUST_FIX` (`MF-05`)**. |
| **7. Royal Ring Geometry & Finger Placement (`00:04`, `05:37`, `07:16`, `13:29–13:34`, `14:58`)** | **Errors:** Calls `05:37` King's ring "oval dark-blue/gold" (L82); calls `13:34` Rigmor's "ring finger" (L263). Correct on `07:16` right ring finger. | Avoids finger-digit over-claims. | Not applicable (language focus). | Correct on `05:37` circular compass signet; **Error:** calls `07:16` **"middle finger"** (L220). | **`MUST_FIX` (`MF-08`)**, **`CAUTION` (`C-06`)** — animators themselves drift across fingers/hands (`[CONV]`). |
| **8. `04:14` Triptych & Grace's Narcissus Hairpin** | Correct on angel's wings (`04:14`). | Correct on angel's wings; **Minor errors:** counts white clasp as "five-pointed" at `11:20.5` and cites `17:47` (`v12` is shattered mirror frame). | **Error:** Glosses `背びれ` at Cue 53 (`04:14`, L311) as **"legs/arms"** instead of **angel's wings**. | **Minor error:** Describes `22:48`/`23:35` hairpin as "pierced by three upright pink-tipped quills" (L223 — actually hair strands). | **`MUST_FIX` (`MF-10`)**, **`CAUTION` (`C-02`)**. |
| **9. `23:42–23:58` Cliffhanger Blocking & Causality** | **Errors:** Misidentifies Lara's braided ponytail as **Lisa** (`E11-OBS-024` L237, `6.1.4` L252); claims throne is "shattering"; states flatly Rowan's beam stripped Lara's legs. | States flatly Rowan strikes again to tear away Lara's human form (`4.2.4` L125). | Clean acoustic cut documentation (`23:45` shock impact). | **Error:** Claims **"Rowan leaping from a shattered giant violet clam/throne"** (L59, L91, L167). *(Good catch: `23:42` dedupe loss of final shard going dark.)* | **`MUST_FIX` (`MF-06`)**, **`CAUTION` (`C-01`)**, **`PRESERVE_OPEN` (`PO-01`, `PO-05`)**. |
| **10. Subtitle Divergences & Vocal Register Nuances** | Catches `なみだで` (Cue 262) and dialect; misses Cue 180, Cue 239, Cue 240, Cue 251, Cue 293 `あたし`. | Captures Kansai dialect and emotional shifts cleanly. | **Standout strength:** Catches Cue 293 **`あたし`**, Cue 180 **`人を集めろ!`**, Cue 251 **`はっ!`**, Cue 35, Cue 68 `ババア`, Umihebi dual register. *(Misses exact text of Cue 239 & minor Cue 240 divergence.)* | Measures acoustics/silence rigorously; no SRT verification (per blind visual/formal scope). | **`MUST_FIX` (`MF-09`)**; preserve Spec B's verified phonetic discoveries. |
| **11. Minor-Character & Ordinary-Life Evidence** | Strong on Child Mari, Makoto cameo, `TANUTANU`, `第1位`, Lara/Kōta bluff; omits Kon-chan eating taiyaki (`22:16.5`), moonlit fishbowl (`22:32`), mobcapped maid (`11:20.5`), and sisters Cues 239/241. | Strongest behavioral portrait of Mari, Umihebi, Crone, Attendant; omits Kon-chan nibbling taiyaki, `22:32` fishbowl, `11:20.5` maid. | Strongest linguistic audit of Umihebi, Crone, Attendant, mob, courtiers, Child Mari dialect. | Strong on `22:32` moonlit fishbowl and cocoa can (`コ...ア`); omits Lara & Kōta on `08:54.5` bluff, Umihebi at `16:19`, maid at `11:20.5`. | **`CAUTION` (`C-05`)** — unify ordinary-life micro-evidence in synthesis. |

---

## 3. Actionable Issue Register

### 3.1 `MUST_FIX` (11 Verified Primary-Source Factual, Visual, or Attribution Errors)

#### `MF-01` — Spec C: Catastrophic Plot/Visual Hallucination ("Severed Tongue" / "Destroys Grace's Voice")
- **Target Draft & Locators:** `SYL_AV_E11_SPEC_C_FORM.md` — Sec. 1.1 (L53), Sec. 2.1 (L85), Sec. 4.2 (L123), Sec. 5.1 *Gap 7* (L152), Sec. 6.2 (L224), Sec. 6.3 (L237).
- **Erroneous Claim:** Repeatedly asserts that at `12:21.3`, the serrated marine jaw-blade is *"slicing Grace's tongue"*, depicts a *"severed tongue"*, creates a *"tongue-severing shock"*, and serves as *"the weapon that destroys Grace's voice."*
- **Primary-Source Refutation:**
  - `verify/vstrip01_12m15s_12m22s5_4fps.jpg` (Tiles 25–27, `12:21.00`–`12:21.50`): The closed serrated metallic-organic blade splits progressively wide open from inside itself; the cracked, pale tongue-like inner organ is **part of the monster jaw-dagger's mouth**, NOT Grace's tongue.
  - `aud_01_11m45s_12m33s_balcony_shouts.wav` (`12:24`–`12:32`) & `verify/vaud05_13m43s_rigmor_death_va.wav` (`13:43`–`14:36`): Grace's tongue is never harmed and her voice is never lost. She gasps and screams fluently 12 seconds later (`12:40`–`12:50`, Cues 183–186: `私は何を……何てことをしてしまったんだ!!`), wails throughout Rigmor's death (`13:43`–`15:11`), and speaks continuously across the rest of her life. The jaw-dagger kills the **Knight** (bloody balcony `12:24`–`12:27`, pursuing mob shouting `人を集めろ!` `12:28`–`12:32`, Grace's explicit admissions at Cue 262 `愛する者を涙で殺めた` and Cue 294 `愛する者を殺め`).
- **Required Fix:** Purge every reference to tongue-slicing / severed tongue / loss of Grace's voice from Spec C's prose before synthesis.

#### `MF-02` — Spec B: Wrong Speaker on Cue 131 (`09:26.04`, `うつくしい......`)
- **Target Draft & Locators:** `SYL_AV_E11_SPEC_B_LANGUAGE.md` — Sec. 1.3 Cast Table (L55) & Sec. 4.7 Scene 7 Table (L410).
- **Erroneous Claim:** Attributes Cue 131 (`09:26.04`, `うつくしい......`) to `ローワン(若い頃)` (`土屋神葉`).
- **Primary-Source Refutation:**
  - `verify/v04_09m26s_utsukushii.jpg` (`09:26.5`): Shows **Young Grace** in her pale yellow-cream human dress kneeling in the lakeside daffodil field gazing across the meadow at the Knight and his white horse.
  - `verify/vaud03_09m20s_cue131_133.wav` (`00:06`): Unmistakably delivered in **Young Grace's (`小倉 唯`)** breathless, hushed soprano — NOT `土屋神葉`'s tenor — right before the blackout cut (`09:28`) to Rigmor's `ローワン……あなたを……愛してる` (Cues 132–133).
- **Required Fix:** Reassign Cue 131 (`09:26.04`) from `ローワン(若い頃)` to `グレイス(若い頃)` (`小倉 唯`).

#### `MF-03` — Spec B: Wrong Vocalizer on the `12:22` Shock Gasp (`はっ!`)
- **Target Draft & Locators:** `SYL_AV_E11_SPEC_B_LANGUAGE.md` — Sec. 1.3 (L54), Sec. 2.1 Silence Table (L87), Sec. 4.8 Narrative & Cue 178 note (L446, L464), Sec. 5.5 Non-Verbal Vocalization Ledger #5 (L709).
- **Erroneous Claim:** Attributes the sharp `-20.5 dBFS` shock intake gasp `はっ!` at `12:22.0–12:22.5` to **Young Grace (`グレイス(若い頃)`)**.
- **Primary-Source Refutation:**
  - `verify/vstrip01_12m15s_12m22s5_4fps.jpg` (Tiles 28–30, `12:21.75`–`12:22.25`) + `aud_01_11m45s_12m33s_balcony_shouts.wav`: At `12:21.75`, the shot hard-cuts underwater from the splitting cobalt blade to a tight close-up of **Rigmor (`石原夏織`)** squeezing her eyes shut and then snapping her golden-blue eyes wide open (`12:22.00`–`12:22.25`) in exact synchronization with the sharp intake gasp, directly preceding her telepathic cry `グレイス……` (Cue 179, `12:25.76`).
- **Required Fix:** Reassign the `12:22` gasp from `グレイス(若い頃)` to **`リグモア` (`石原夏織`)** across Spec B's tables and prose.

#### `MF-04` — Spec C: Wrong Voice-Actor Handoff Timestamp for Grace (`12:55` vs. `17:03`)
- **Target Draft & Locators:** `SYL_AV_E11_SPEC_C_FORM.md` — Sec. 6.2 Motif Ledger (L225).
- **Erroneous Claim:** States that Grace's dual voice casting switches `小倉 唯 -> 深見梨加` **across `12:55`** (her physical Witch metamorphosis).
- **Primary-Source Refutation:**
  - `verify/vaud05_13m43s_rigmor_death_va.wav` (`13:43`–`14:36`): Direct PCM inspection confirms that even after Grace's physical metamorphosis into her clawed, red-streaked Witch body at `12:55`–`13:09`, her entire underwater rescue and dawn deathbed breakdown over Rigmor (Cues 191–192, 196–199, 204–206: `これは……ゆめか……`, `私は大馬鹿者だっ……！！`, `叶わぬ願いだったんだ……`) is **still voiced by `小倉 唯` (`グレイス(若い頃)`)**.
  - `深見梨加` (`グレイス`) does not take over until Scene 11 (`17:03`, Cue 245 `……なに`) in the dark exiled mirror chamber after the centuries/years time-skip. (Spec B Sec. 1.3 & 3.1 correctly places this boundary.)
- **Required Fix:** Correct Grace's VA handoff in Spec C from `12:55` to **`17:03` (Scene 11 exile)** — which is itself a richer audiovisual finding: Grace's physical monstrosity precedes her vocal hardening, retaining her youthful voice throughout Rigmor's death.

#### `MF-05` — Spec C: Four Blind-Audio Character/Event Misidentifications (`06:09–08:42`, `10:00–10:03`, `13:17–13:50`, `16:17–16:30`)
- **Target Draft & Locators:** `SYL_AV_E11_SPEC_C_FORM.md` — Sec. 1.2 (L67, L69), Sec. 4.2 (L121, L124), Sec. 5.1 Cue Table (L144, L147, L154–155, L160), Sec. 6.3 (L234).
- **Erroneous Claims & Primary-Source Refutations:**
  1. **`06:09–08:42` (L67, L144):** Calls `08:11–08:42` *"Grace and Rowan's debate."* **Refuted by `E11_seg2` & SRT Cues 89–128:** `06:09–08:14` is **Grace vs. Rigmor** on the sunken wreck; `08:11–08:35` is Grace swimming alone through childhood flashbacks while Young Rowan watches silently before match-dissolving (`08:35`) to Present-day King Rowan and **Lisa** (`08:37–08:55`).
  2. **`10:00–10:03` (L147):** Calls Cue 139 *"the Elder's proclamation."* **Refuted by `verify/vaud04_09m42s_cue134_139.wav` (`00:17–00:21`):** Unmistakably shouted in an energetic **young male merman courtier's voice** (`人魚たち`), NOT `老婆` (`斉藤貴美子`).
  3. **`13:17–13:50` (L69, L124, L154–155, L234):** Repeatedly labels the mob confrontation *"dark cavern carnage"* / *"the massacre."* **Refuted by `verify/vstrip03_13m25s_13m37s_2fps.jpg` & `verify/v08_13m34s_rigmor_shield.jpg`:** Transformed Grace kneels motionless in stunned passivity as armed humans lunge at her with spears; **Rigmor** bursts up out of the water to take the spear thrusts shielding Grace. Zero massacre is committed by Grace.
  4. **`16:17–16:30` (L69, L121, L160):** Calls Cues 232–234 *"the booming disembodied command / mirror voice."* **Refuted by `f_09_16m19s_umihebi_surface.jpg` (`16:19.0`) & `verify/vaud06_16m14s_umihebi_mirror.wav`:** The voice is physically embodied onscreen by **Umihebi (`ウミヘビ`, `勝 杏里`)** surfacing visibly out of the pool beside Mari (`目をそらすな!`, `見届けろ……最後まで`).
- **Required Fix:** Replace all four misidentified event/speaker labels before merging Spec C's otherwise strong music/editing timeline into synthesis.

#### `MF-06` — Principal & Spec C: Post-Credit Cliffhanger Blocking & Character Misidentifications (`23:48.5–23:51.5`)
- **Target Draft & Locators:**
  - `SYL_AV_E11_OBSERVATION_LOG_FROZEN.md` — `E11-OBS-024` (L237) & Sec. 6.1.4 Self-Correction #4 (L252).
  - `SYL_AV_E11_SPEC_C_FORM.md` — Sec. 1.1.4 (L59), Sec. 2.2 (L91), Sec. 5.1 (L167).
- **Erroneous Claims:**
  - **Principal (L237, L252):** Identifies the foreground dark-purple braided hair with blue 5-pointed star clip as **Lisa** standing at far left; also describes Rowan's purple conch throne as *"shattering."*
  - **Spec C (L59, L91, L167):** Describes **"Rowan leaping from a shattered giant violet clam/throne."**
- **Primary-Source Refutation:**
  - `verify/v10_16m05s_throne_lara.jpg` vs. `verify/v15_23m48s5_rowan_cpart.jpg`, `verify/v16_23m50s_rowan_cpart.jpg`, `verify/v17_23m51s_rowan_cpart.jpg`: In `v10`, Lisa (kneeling left) has **straight, loose, unbraided hair**, whereas **Lara** wears the thick segmented purple braid pinned with a blue 5-pointed star clip. In `v16`–`v17` (`23:50.0–23:51.0`), that foreground braid belongs to **Lara herself** viewed in an over-the-shoulder reverse angle facing Rowan — Lisa is **not visible** in `v15`–`v17`.
  - In `v16`–`v17`, King Rowan does **not** leap out of his throne, nor is the conch throne visibly shattering: Rowan remains positioned *inside* his intact glowing purple conch throne with his right arm extended horizontally gripping the glowing trident shaft, while dark shards/fabric fragments fly through the foreground from Lara's burst spell/attire.
- **Required Fix:** Remove Lisa and "shattering/leaping throne" from both Principal's and Spec C's C-part descriptions; accurately describe the `23:49–23:51` shot as an over-the-shoulder view past Lara's whipping star-clipped braid toward Rowan seated inside his glowing conch throne with right arm extended horizontally.

#### `MF-07` — Spec A & Spec C: High-FPS Micro-Motion Errors During `12:15–12:22` Cobalt Trauma
- **Target Draft & Locators:**
  - `SYL_AV_E11_SPEC_A_CHARACTER.md` — Sec. 3.2.4 (L85).
  - `SYL_AV_E11_SPEC_C_FORM.md` — Sec. 4.2 (L123), Sec. 5.1 *Gap 7* (L152).
- **Erroneous Claims & Primary-Source Refutations:**
  1. **Spec A (L85):** States that at `12:21.17–12:21.50` the jaw-blade is **"snapping shut."** **Refuted by `verify/vstrip01_12m15s_12m22s5_4fps.jpg` (Tiles 25–27, `12:21.00–12:21.50`) & `verify/vstrip02_12m50s_12m55s5_2fps.jpg` (`12:50.0–12:52.0`):** At `12:21.00–12:21.50`, the closed blade **splits progressively WIDE OPEN** (`vstrip01`); the jaw snaps *shut* over the glowing golden orb 30 seconds later at **`12:51.0–12:51.5`** (`vstrip02`, as Principal rightly self-corrected in Sec. 6.1.3).
  2. **Spec C (L123, L152):** Claims *"the Knight's moving mouth emits zero vocal sound (`12:15.5–12:20.5`)."* **Refuted by `verify/vstrip01_12m15s_12m22s5_4fps.jpg` (Tiles 5–24):** The monochrome Knight portrait appears only for **`~1.5 s` (`12:16.00–12:17.50`, Tiles 5–11)**, and his open screaming mouth is a **completely static held drawing** (`[CONV]` held frame, NOT animated lip-movement); `12:17.75–12:20.75` (Tiles 12–24) depicts **Grace's cheek and descending tear**, not the Knight.
- **Required Fix:** Correct blade direction in Spec A (`12:21` opens; `12:51` clamps shut) and correct duration + static held-frame description of the Knight shot in Spec C.

#### `MF-08` — Principal & Spec C: Ring Geometry & Finger-Placement Errors (`05:37`, `07:16`, `13:29–13:34`, `14:58`)
- **Target Draft & Locators:**
  - `SYL_AV_E11_OBSERVATION_LOG_FROZEN.md` — `E11-OBS-007` (L82), Sec. 6.2 `E11_ref_09` (L263).
  - `SYL_AV_E11_SPEC_C_FORM.md` — Sec. 6.2 Ring Ledger (L220).
- **Erroneous Claims & Primary-Source Refutations:**
  1. **Principal (`E11-OBS-007`, L82):** Identifies the deceased King's ring (`05:37`) as *"the oval dark-blue/gold royal ring."* **Refuted by `verify/v01_05m37s_king_ring.jpg` (`05:37.0`):** It is a distinct, large **circular gold signet with a bright cerulean round dial and a black central needle/slit** (Spec C is correct here).
  2. **Spec C (L220):** Claims Rigmor's ring at `07:16.0` sits on the **"middle finger."** **Refuted by `verify/v02_07m16s_rigmor_ring.jpg` (`07:16.0`):** Clearly sits on her **right hand, RING finger (4th finger)** (Principal is correct here).
  3. **Principal (L263):** Claims Rigmor's ring at `13:34` sits on her **"ring finger."** **Refuted by `verify/v07_13m29s_rigmor_ring2.jpg` (`13:29.5`) & `verify/v08_13m34s_rigmor_shield.jpg` (`13:34.0`):** Clearly sits on her **right hand, MIDDLE finger (3rd finger)**! Moreover, at `14:58.0` (`verify/v09_14m58s_rigmor_ring3.jpg`), the same ring shifts onto Rigmor's **LEFT hand, RING finger**.
- **Required Fix:** Correct all three factual errors (and see `C-06` regarding animator continuity drift across hands/digits).

#### `MF-09` — Spec B & Principal: Polyphonic Mirror Chorus Errors (`16:41–16:48`, Cues 239–241)
- **Target Draft & Locators:**
  - `SYL_AV_E11_SPEC_B_LANGUAGE.md` — Sec. 4.11 (L546–547), Sec. 5.1 Divergence Table (L679), Sec. 5.3 Clean-Match Verification (L692).
  - `SYL_AV_E11_OBSERVATION_LOG_FROZEN.md` — `E11-OBS-018` (L179).
- **Erroneous Claims & Primary-Source Refutations:**
  1. **Cue 239 (`16:41.44`, younger sister `ルナ`/`ラウラ`):** ABEMA SRT prints `ほんとに私たちもこんな所から生まれてきたの?` (a major divergence). Spec B flags it as `MEDIUM-HIGH` and tentatively transcribes *"本当に私たちと同じ(人魚)だよ(な/ね)"*. Direct lossless PCM verification in `aud_02_16m31s_16m58s_mirror_voices.wav` & `verify/vaud07_16m40s_polyphony.wav` (`00:02`–`00:04`) resolves the crisp audible line cleanly as **`本当は私の方がいい子だよ`** (*"Actually, I'm the better girl/child"* — a sibling rivalry boast that directly explains why the older sister immediately scolds them at Cue 241: `2人ともお父さまが見ていますよ……`!). Upgrade confidence to **`HIGH`**.
  2. **Cue 240 (`16:43.65`, Older Rowan):** Spec B (L692) lists Cue 240 (`娘たちよ！ 見よ わが六人目の姫君`) as a *"clean lexical match."* **Refuted by `verify/vaud07_16m40s_polyphony.wav` (`00:04`–`00:08`):** Rowan audibly proclaims **`娘たちを見よ、我が六人目の姫、ララの誕生だ`** (`娘たちを見よ` instead of `娘たちよ！ 見よ`, and `姫` instead of `姫君` — minor `SUBTITLE_DIVERGENCE_SUSPECTED` [LOW-MEDIUM]).
  3. **Principal (`E11-OBS-018`, L179):** Completely omits **both** younger/elder sisters' overlapping lines (Cues 239 & 241, leaving credited cast members `ルナ` and `ラウラ` unaccounted for in the observation log!) and misquotes Rowan's Cue 240 as `六人目の娘` rather than `六人目の姫`.
- **Required Fix:** Update Cue 239's audible transcription to `本当は私の方がいい子だよ` (`HIGH` divergence), log Cue 240's minor audible divergence (`娘たちを見よ、我が六人目の姫`), and restore Cues 239 & 241 into Principal's scene record.

#### `MF-10` — Spec B: Annunciation Triptych Anatomical Misreading (`04:14`, Cue 53)
- **Target Draft & Locators:** `SYL_AV_E11_SPEC_B_LANGUAGE.md` — Sec. 4.4 Scene 3 Table, Cue 53 (L311).
- **Erroneous Claim:** Glosses Rigmor's question `……どうして 背びれがふたつもあるの?` as *"Innocent mermaid anatomical misreading (`背びれ` for **legs/arms**)."*
- **Primary-Source Refutation:** `f_04_04m14s_triptych_hand2.jpg` (`04:14.0`): Rigmor points directly at the **two red-framed wings of the kneeling Annunciation angel**, NOT legs or arms (Principal and Spec A got this right). Grace already asked about human legs two seconds earlier (`04:12`, `f_03`, pointing at Mary's lower robe).
- **Required Fix:** Change `legs/arms` to **the kneeling angel's two wings**.

#### `MF-11` — Principal: Internal Boilerplate Self-Contradiction on Episode Title Card
- **Target Draft & Locators:** `SYL_AV_E11_OBSERVATION_LOG_FROZEN.md` — Sec. 7 Freeze Seal (L289) vs. `E11-OBS-004` (L56).
- **Contradiction:** Sec. 7 claims coverage *"including cold open, **title card**, all 16 mirror visions..."*, directly contradicting Principal's own verified `E11-OBS-004` (`"No episode title card."`) and Spec B/C's frame-by-frame confirmation.
- **Required Fix:** Delete `"title card,"` from Principal's Sec. 7 coverage statement during synthesis reconciliation.

---

### 3.2 `CAUTION` (6 Material Precision, Overstatement, & Omission Guardrails)

#### `C-01` — Causal Overstatement on the `23:42–23:57` Cliffhanger Reversion
- **Target Drafts:** Principal (`E11-OBS-024` L236, `6.1.4` L252) & Spec A (`4.2.4` L125).
- **Issue:** Both drafts assert flatly that Rowan's horizontal trident strike/beam stripped away Lara's human legs. However, `strip_02_23m44s_23m58s_cliffhanger_2fps.jpg`, `aud_05_22m48s_23m59s_ending_benediction.wav`, and Spec C's `23:42` dedupe catch show that **0.8 s before the `23:45` white flash (`23:42–23:44`)**, Grace's final glowing pink mirror shard fractures and goes completely dead grey — AND Lara's clothing simultaneously reverts from her `16:05` white human dress (`v10`) to her crimson W-chevron mermaid tunic (`v15`).
- **Guardrail:** Describe observable sequence (shard goes dark -> blinding flash & crimson horizontal slash -> Rowan seated with extended trident -> Lara reverted to tail & mermaid tunic) without collapsing causality onto a single mechanism (protect `PO-01`).

#### `C-02` — Precision Errors on Grace's White Narcissus Hair Ornament (`10:27`, `11:20.5`, `17:47`, `22:48`, `23:35`)
- **Target Drafts:** Spec A (`3.2.2` L83) & Spec C (`6.2` L223).
- **Issue:**
  - Spec A calls the white hair clasp at `11:20.5` **"five-pointed"** (seeking visual rhyme with Lara's 5-pointed star clip) and cites `17:47` as showing it. Direct 1080p checks (`verify/v05_10m27s_grace_hair1.jpg`, `verify/v06_11m20s_grace_hair2.jpg`, `verify/v12_17m47s_witch_hair.jpg`) show **6 white petals** (matching the 6-petaled lakeside daffodils/narcissi in `v04`), while `v12` at `17:47.0` actually frames a shattered mirror fragment rather than Grace's hair ornament.
  - Spec C describes the `22:48`/`23:35` flower clasp as *"pierced by three upright pink-tipped quills."* Direct inspection of `verify/v14_22m48s_grace_hair3.jpg` & `f_17_23m35s_grace_hairpin.jpg` shows those are simply Grace's own hair strands lifting upward out of her hair tie, not ornamental quills.
- **Guardrail:** Retain the genuine motif continuity (a 6-petaled white narcissus/daffodil hair ornament worn in human courtship `10:27`/`11:20.5` and retained in Grace's final benevolent mirror farewell `22:48`/`23:35`), without miscounting petals or inventing quills.

#### `C-03` — Over-Specified `リサ` Attribution for Cue 241 & Untagged Cross-Episode Naming
- **Target Drafts:** Spec B (`1.3` L50, `4.6` L390–400, `4.11` L548) & Principal (`E11-OBS-009`, `E11-OBS-018`, `E11-OBS-023`).
- **Issue:** Inside E11 alone, the names `リサ`, `ルナ`, `ラウラ`, `Kōta`, `Okishima`, `Makoto`, and `Kon-chan` are never spoken. While binding the solo elder sister in Scene 6 (`08:37–08:50`) to top-billed sister VA `津田美波` (`リサ`) is a reasonable cross-episode/billing inference, Spec B also assigns `リサ` (`INF`) to Cue 241 (`16:44.41`, `2人ともお父さまが見ていますよ……`) without verifying via voice-print against `津田美波` vs. `庄司宇芽香` (`ラウラ`) — whereas Spec A (`1.2`, `6.3`) rightly treats all three unspoken sister mappings as `GENUINELY_OPEN` within blind E11 scope. Meanwhile, Principal uses cross-episode names (`Lisa`, `Kōta`, `Okishima`, `Makoto`, `Kon-chan`) without explicitly flagging them as prior-episode continuity.
- **Guardrail:** In final synthesis, explicitly distinguish E11-internal verified names (`ララ`, `まり`, `グレイス`, `ローワン`, `リグモア`) from cross-episode continuity labels (`Lisa`, `Kōta`, `Makoto`, `Kon-chan`, `Okishima`) and keep Cue 241's exact sister identity explicitly qualified (`リサ` probable by billing/temperament, not proven E11-internally).

#### `C-04` — Interpretive Slippage Inside Principal's Frozen Observation Log
- **Target Draft:** Principal (`E11-OBS-013` L141, `E11-OBS-016` L167, `E11-OBS-020` L199).
- **Issue:** Several lines in the frozen observation log embed settled causal/psychological judgments into observation prose:
  - `E11-OBS-013`: asserts flatly *"the blade was NOT forged in premeditated hatred, but born involuntarily from her tear of devastated humiliation"* (conflating aftermath grief/testimony with observed mechanical certainty; Spec A properly holds exact mechanism `GENUINELY_OPEN`).
  - `E11-OBS-016`: summarizes Rowan as having *"forged his entire misanthropic doctrine from misreading/weaponizing that trauma"* (compressing genuine grief/trauma and deliberate ideological weaponization into a single verdict).
  - `E11-OBS-020`: labels Rowan's line *"genocidal design"* without noting the conditional/aspirational particle `にさえ` (`人を滅ぼすための福音にさえ……`) spoken in a light-drained, fevered state (the sentiment is unmistakably sinister and extreme, but phrasing should preserve its exact modal contour).
- **Guardrail:** Separate observed visual/vocal evidence from interpretive inference during synthesis, preserving competing psychological readings.

#### `C-05` — Minor-Character & Ordinary-Life Micro-Evidence Dropped Across Individual Drafts
- **Target Drafts:** Spec C (`1.2`, `5.1`), Principal (`E11-OBS-023`), Spec A (`3.4`, `4.3`), and all four drafts (`11:20.5`).
- **Omissions Verified in Primary Sources:**
  1. Spec C omits **Lara and Kōta** standing together on the sunlit bluff at `08:54.5` (`verify/v03_08m54s_bluff_pillar.jpg`), reducing the shot to a generic *"lakeside water-pillar."*
  2. Both Principal and Spec A miss that at `22:16.5` (`f_14_22m16s_ed_balcony_taiyaki.jpg`) **Kon-chan is actively eating a piece of taiyaki/crust inside the glass fishbowl** while Mari eats hers — a charming concrete detail of shared domestic life.
  3. Principal and Spec A miss the **tiny round fishbowl resting on the pavement directly between Mari's feet under the full moon** as Mari catches Lara (`22:32`, `verify/v13_22m32s_ed_moon_bowl.jpg`; caught by Spec C) — proving Grace was physically carried outside to witness the moonlit reunion.
  4. All four drafts overlook the **mobcapped human maid carrying folded linens** in the background of `11:20.5` (`verify/v06_11m20s_grace_hair2.jpg`), confirming the Knight's aristocratic domestic setting.
  5. Minor prop-text precision: `22:16.5` (`f_14`) shows a dark brown **cocoa can (`コ...ア`)** (caught by Spec C) rather than a generic drink; `22:27` (`f_16`) shows Mari holding a printed sheet/pamphlet bearing **`JAH`** (rather than a generic manga volume) beside an amethyst geode and white quartz cluster.
- **Guardrail:** Ensure synthesis integrates these verified ordinary-life details rather than dropping them in favor of abstract mythic themes.

#### `C-06` — `[CONV]` Animator Continuity Drift Across Fingers/Hands on the Royal Ring
- **Target Drafts:** All four drafts (especially Principal Sec. 6.2 & Spec C Sec. 6.2).
- **Evidence:** Direct 1080p verification proves the oval dark-blue/red royal ring moves across different digits and hands between cuts:
  - `00:04` (`f_01`) / `00:07`: Young Grace's **right hand, middle finger** (3rd).
  - `07:16` (`v02`): Rigmor's **right hand, ring finger** (4th).
  - `13:29.5` & `13:34` (`v07`, `v08`): Rigmor's **right hand, middle finger** (3rd).
  - `14:58` (`v09`): Dying Rigmor's **left hand, ring finger** (4th).
- **Guardrail:** Because E11 animators themselves drift freely across digits and hands (`[CONV]`), synthesis MUST NOT construct symbolic or marital-finger arguments from finger-digit placement. The genuine motif is the ring's **material persistence as a royal lineage emblem**, not which finger wears it.

---

### 3.3 `PRESERVE_OPEN` (7 Genuine Unresolved Ambiguities & Competing Readings to Protect)

1. **`PO-01` — Exact Mechanism & Continuity of the `23:42–23:57` Cliffhanger Reversion:**
   - Three source-compatible mechanisms coexist in `23:42–23:57` (`strip_02`, `v15`–`v17`, `aud_05`): (a) Rowan's horizontal trident strike/energy slash forcibly cancels Lara's human form; (b) Grace's expiring magic (signaled 0.8 s earlier when her last mirror shard cracks dead grey at `23:42–23:44`) terminates the leg-potion spell concurrently; (c) Lara's own latent princess light triggers defensive reversion (note her simultaneous costume shift from `16:05` white dress to crimson W-chevron mermaid tunic). It is also unresolved within E11 whether `23:45` is the exact next frame of Rowan's `16:15` swing or a subsequent strike.
2. **`PO-02` — Exact Volitional & Magical Mechanism of the Tear-Blade Killing (`12:18–12:22`):**
   - E11 never shows a physical stab (`vstrip01`). It cuts from Grace's falling tear (`12:18–12:20.75`) straight to the jaw-blade splitting open (`12:21.00–12:21.50`), then jumps to Rigmor's gasp (`12:22`) and bloody balcony (`12:24–12:27`). Separate Grace's later testimony (`傷ついた心の代償を求めるあの刃`, `愛する者を涙で殺めた`, Cues 258–262) from objective world law: whether the tear autonomously cursed/mutated the Knight's drawn sword into a devouring defense reflex or Grace struck in a dissociative blackout impulse remains open.
3. **`PO-03` — Dual Target Resonance of `愛する者を涙で殺めた` (`18:08–18:14`, Cues 261–262):**
   - Grammatically unnumbered (`愛する者`), the confession points directly to the Knight (killed by the tear-forged blade) while simultaneously echoing Rigmor (drawn to her fatal land rescue by hearing Grace's heart-cry, Cue 194). Preserve both resonances without restricting the line exclusively to one victim.
4. **`PO-04` — Grace's Initial Motive for Giving Lara the Human Potion (`16:50–17:12`):**
   - Preserve both competing readings (already well framed by Spec A `3.3.3`): (a) cynical/nihilistic validation-seeking expecting Lara's inevitable ruin (`愚かな人魚の物語の結末を`, Cue 247); (b) disguised vicarious hope concealed behind ironic armor in front of Umihebi (`汚れなき心を持つおまえなら`, Cue 298). Hold alongside the counterexample that Grace remains ruthlessly instrumental toward Rowan (`19:01–19:08`) and the sleeping merfolk (`19:27–19:42`).
5. **`PO-05` — Ontological Status of Grace After the Final Mirror Shard Cracks (`23:33–23:44`):**
   - Whether Grace walking into violet mist and the last mirror shard turning dead dark grey (`23:42–23:44`) denotes her literal death/passing or solely the exhaustion of the magic mirror's projection link (leaving Kon-chan's physical state in the real world unconfirmed within E11) must stay explicitly open.
6. **`PO-06` — Rigmor's Agency & Young Rowan's Pre-Trauma Character (`03:51–08:06`, `10:49–10:56`):**
   - Rigmor explicitly denies acting out of mere institutional duty (`プリンセスのさだめのためか` -> `ちがう`, Cues 105–106: `愛してしまったの`), yet still honors Grace's dream and dies shielding her — refusing reductive binaries of "compliant traditionalist vs. rebellious dreamer." Likewise, Young Rowan's early defense of Grace (`03:51–05:13`) and his `~2 s` shadowed glance at Rigmor's wish (`10:51`, `すべての人魚たちに`) sustain competing readings (genuine tenderness/sympathy vs. early castle-first instrumentalism or private unease about Grace).
7. **`PO-07` — World-Law vs. Character Testimony (`光` vs. `ことば`, Light-Draining, Merfolk Sleep):**
   - `老婆`'s ontological claim (`われわれは光によって生きる者…人間はことばによって生きる者…語りえぬものを拒絶する`, Cues 159–161) is an *in-world ideological thesis*, vividly instantiated by the Knight (`12:08`, `人の言葉をつかうな`) yet directly counter-evidenced by Child Mari (`21:33–21:53`), who hears a foul-mouthed fish speak in Kansai proximity and immediately cups it warmly in bare hands without rejection. Similarly, the mechanics of draining Rowan's light (`19:01–19:08`) and putting merfolk to sleep (`19:27–19:42`) exist solely as character testimony, not omniscient world-rule exposition.

---

## 4. Verified Agreements & High-Value Specialist Findings to Preserve

Despite the material fixes above, all four drafts contribute verified primary-source assets that should be preserved in canonical synthesis:
- **Principal (`OBSERVATION_LOG_FROZEN`):** Sound macro-segmentation (`24` continuous observations, `00:00–24:01`), strong self-corrections in `6.1.1–6.1.3` (Present-day Rowan sighted `v11`; Child Mari holding one thin twig `f_11`; jaw-blade opening at `12:21` and closing at `12:51` `vstrip01`/`vstrip02`), and faithful capture of Lara/Kōta on the bluff (`08:54.5`, `v03`) and Child Mari's cross/boxing-gloves/Kansai dialect.
- **Spec A (`SPEC_A_CHARACTER`):** Strongest epistemic hygiene in the packet — consistently separates `[CAV]/[FRM]/[TXT]` from `[INF]`/`[INT]`/`[CONV]`, protects `GENUINELY_OPEN` ambiguities (including blind-scope restraint on `リサ`/`ルナ`/`ラウラ` and `Makoto`), tracks Grace's multi-stage twin-rupture defense (`07:21.6–07:45.6`), Rowan's `10:51` micro-pause, and Mari's unforced ordinary-life care.
- **Spec B (`SPEC_B_LANGUAGE`):** Outstanding phonetic and sociolinguistic audit — **verified 100%** via reviewer lossless PCM (`vaud01`, `vaud02`, `vaud08`, `aud_01`, `aud_03`):
  - **Cue 293 (`20:28.61`, `vaud08`):** Betta Grace (`深見梨加`) softens `私` to vulnerable **`あたし` (`atashi`)** exactly once (`おまえ は……私に残った最後の 光……`) before reverting to formal **`わたし` (`watashi`)** at Cue 295 (`20:35.95`) — a premier character-revelation catch.
  - **Verified Subtitle Divergences:** Cue 180 audible **`人を集めろ!`** vs. ABEMA `兵を集めろ!` (`HIGH`, `aud_01`); Cue 251 audible **`はっ!`** vs. ABEMA `はい` (`HIGH`, `aud_03`); Cue 35 `どこ行った` (`LOW`, `vaud01`); Cue 68 kanji `婆` read **`ババア`** (`vaud02`).
  - **Zero-drift clock calibration (`-0.123 s` across 330 cues)** and sharp Umihebi dual-register analysis (`お前`/imperatives to Mari vs. `グレイスさま`/`あなた様`/`はっ!` to Grace).
- **Spec C (`SPEC_C_FORM`):** Valuable quantitative and formal catches (once `MF-01`, `MF-04`, `MF-05`, `MF-06`, `MF-07`, `MF-08` are corrected):
  - Full-episode digital-zero silence census and `blackdetect` **false-positive debunking at `13:36–13:50`** (genuine ultra-low-luma underwater swim rather than black-screen fade).
  - Exact identification of the deceased King's **circular compass-needle signet** (`05:37`, `v01`), the **`22:16.5` cocoa can (`コ...ア`)**, the **`22:32` tiny fishbowl between Mari's feet under the full moon (`v13`)**, the **`23:42` final mirror shard turning dead grey** (lost to perceptual dedupe), the **`#0F22DE`/`#0526D7` electric-cobalt bookend** (`12:13–12:21` <-> `23:58–23:59`), and complete verbatim ED staff credits.

---

## 5. Reviewer Primary-Source Asset Manifest

All 52 independent verification files (24 Phase 1 blind assets + 28 Phase 2 forensic verification assets) remain isolated in `[external-av-audit-workspace]\01_Working_Media\E11\reviewer\`:

- **Phase 1 Blind Stills (`17` files, GPU NVDEC):** `f_01_00m04s_ring_castle.jpg`, `f_02_03m49s_crone_attendant.jpg`, `f_03_04m12s_triptych_hand1.jpg`, `f_04_04m14s_triptych_hand2.jpg`, `f_05_09m18s_knight_pendant.jpg`, `f_06_09m46s_courtier_light.jpg`, `f_07_10m49s_rowan_rigmor.jpg`, `f_08_11m02s_crone_attendant2.jpg`, `f_09_16m19s_umihebi_surface.jpg`, `f_10_19m07s_rowan_shell.jpg`, `f_11_21m30s_child_mari_cross.jpg`, `f_12_22m07s_ed_cast_credits.png`, `f_13_22m12s_ed_makoto_room.jpg`, `f_14_22m16s_ed_balcony_taiyaki.jpg`, `f_15_22m22s_ed_trophy_tanutanu.jpg`, `f_16_22m27s_ed_manga_tank.jpg`, `f_17_23m35s_grace_hairpin.jpg`.
- **Phase 1 Blind High-FPS Strips (`2` files, GPU NVDEC):** `strip_01_12m15s_12m24s_dagger_3fps.jpg`, `strip_02_23m44s_23m58s_cliffhanger_2fps.jpg`.
- **Phase 1 Blind Lossless PCM Audio Clips (`5` files):** `aud_01_11m45s_12m33s_balcony_shouts.wav`, `aud_02_16m31s_16m58s_mirror_voices.wav`, `aud_03_17m33s_17m54s_grace_umihebi.wav`, `aud_04_21m12s_21m55s_child_mari.wav`, `aud_05_22m48s_23m59s_ending_benediction.wav`.
- **Phase 2 Forensic Verification Stills (`17` files, GPU NVDEC, `verify/`):** `v01_05m37s_king_ring.jpg`, `v02_07m16s_rigmor_ring.jpg`, `v03_08m54s_bluff_pillar.jpg`, `v04_09m26s_utsukushii.jpg`, `v05_10m27s_grace_hair1.jpg`, `v06_11m20s_grace_hair2.jpg`, `v07_13m29s_rigmor_ring2.jpg`, `v08_13m34s_rigmor_shield.jpg`, `v09_14m58s_rigmor_ring3.jpg`, `v10_16m05s_throne_lara.jpg`, `v11_16m11s_rowan_trident.jpg`, `v12_17m47s_witch_hair.jpg`, `v13_22m32s_ed_moon_bowl.jpg`, `v14_22m48s_grace_hair3.jpg`, `v15_23m48s5_rowan_cpart.jpg`, `v16_23m50s_rowan_cpart.jpg`, `v17_23m51s_rowan_cpart.jpg`.
- **Phase 2 Forensic High-FPS Strips (`3` files, GPU NVDEC, `verify/`):** `vstrip01_12m15s_12m22s5_4fps.jpg`, `vstrip02_12m50s_12m55s5_2fps.jpg`, `vstrip03_13m25s_13m37s_2fps.jpg`.
- **Phase 2 Forensic Lossless PCM Audio Clips (`8` files, `verify/`):** `vaud01_03m18s_cue35.wav`, `vaud02_04m48s_cue68.wav`, `vaud03_09m20s_cue131_133.wav`, `vaud04_09m42s_cue134_139.wav`, `vaud05_13m43s_rigmor_death_va.wav`, `vaud06_16m14s_umihebi_mirror.wav`, `vaud07_16m40s_polyphony.wav`, `vaud08_20m25s_cue293_atashi.wav`.
