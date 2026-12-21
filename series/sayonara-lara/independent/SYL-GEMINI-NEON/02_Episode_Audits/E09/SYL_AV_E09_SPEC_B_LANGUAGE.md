---
document_id: SYL_AV_E09_SPEC_B_LANGUAGE
series: Sayonara Lara (さよならララ)
episode: E09 — 第9話「本当の愛」
specialist: Independent Blind Specialist B (Japanese Language and Vocal Performance)
audit_mode: source-grounded blind audiovisual & lossless-audio audit
blind_order_achieved: true
freeze_state: FROZEN
calibrated_clock_formula: "MKV = ABEMA - 0.125 s (deterministically verified across 00:16–23:54)"
primary_sources_audited:
  - "E09_seg1_00m00s_06m10s.mp4 (720p, 1 fps visual + continuous stereo audio)"
  - "E09_seg2_06m00s_12m10s.mp4 (720p, 1 fps visual + continuous stereo audio)"
  - "E09_seg3_12m00s_18m10s.mp4 (720p, 1 fps visual + continuous stereo audio)"
  - "E09_seg4_18m00s_24m01s.mp4 (720p, 1 fps visual + continuous stereo audio)"
  - "ep09.complete-audio.flac -> 10 focused stereo 16-bit/44.1 kHz PCM WAV clips (wav01–wav10) in spec_b_v2/"
  - "[SubsPlease] Sayonara Lara - 09 (1080p) [32419239].mkv -> 6 batched GPU 1080p stills (still_01–still_06) in spec_b_v2/"
  - "さよならララ.S01E09.本当の愛.WEBRip.ABEMA.ja[cc].srt (untouched primary Japanese CC witness, 320 cues)"
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Episode 09 (第9話「本当の愛」) — Specialist B Audit: Japanese Language, Dialect, Register, and Vocal Performance

---

## 1. Verification Protocol, Clock Calibration, Credits & Perception Limits

### 1.1 Blind Isolation & Epistemic Tagging Standard
This audit was conducted in strict blind isolation from all prior episode audits (`E01–E08`), later episodes (`E10–E12`), Principal logs, Specialist A/C drafts, critical reviews, provisional ledgers, canonical repository texts, pre-existing working media, and external web/cast lookups. All character names and cast credits are verified strictly from E09's own Ending Credits (`still_03_ed_cast_22m00s.png`).

All observations carry explicit epistemic tags:
- **`CAV`**: Directly observed in continuous audiovisual working segments (`E09_seg1`–`E09_seg4`, 1 fps video + continuous stereo audio).
- **`WAV`**: Directly audited in lossless stereo 16-bit/44.1 kHz PCM clips (`wav01`–`wav10`) decoded from `ep09.complete-audio.flac`, and/or deterministically measured via `spec_b_v2/analyze_telemetry.py` (`wave`/`numpy`).
- **`AO`**: Audio-only perceptual observation where visual confirmation is absent or obscured.
- **`TXT`**: Exact verbatim wording or timing from the untouched ABEMA Japanese CC SRT (`320` cues).
- **`FRM`**: Directly verified from one of the 6 GPU-decoded 1080p MKV stills (`still_01`–`still_06`).
- **`INF`**: Grounded inference directly constrained by primary audiovisual/textual evidence (e.g., off-screen speaker continuity).
- **`INT`**: Interpretive pragmatic or dramatic reading; never presented as raw acoustic fact.
- **`GENUINELY_OPEN`**: Unresolved ambiguity where primary E09 evidence supports competing hypotheses without forcing closure.

### 1.2 Continuous AV Inspection & Segment Overlaps
All four continuous segments were inspected once in chronological order (`CAV`), spanning `00:00`–`24:01` MKV with 10-second verification overlaps at each seam:
- `E09_seg1` (`00:00–06:10`) ↔ `E09_seg2` (`06:00–12:10`): `06:00–06:10` overlap confirms continuous balcony monologue (`#72–75`) and smartphone chat cut (`still_01_chat_06m06s.png`, `06:06.0` MKV).
- `E09_seg2` (`06:00–12:10`) ↔ `E09_seg3` (`12:00–18:10`): `12:00–12:10` overlap confirms seamless transition from Himeka's cafe confession (`#195`) to Lara's lakeside recall (`#196–197`).
- `E09_seg3` (`12:00–18:10`) ↔ `E09_seg4` (`18:00–24:01`): `18:00–18:10` overlap confirms continuous bridge silence between Luka's `……え?` (`#274`, `18:00.755` MKV) and Lara's kiss lean (`#275` at `18:16.371`).

### 1.3 Deterministic Clock Calibration (`MKV = ABEMA - 0.125 s`)
To verify zero clock drift across the full 24-minute runtime, early, mid, mid-late, and post-ED vocal energy onsets (`-26` to `-34 dBFS`, 20 ms RMS window) in lossless WAV clips (`WAV`) were compared against predicted MKV timestamps (`ABEMA - 0.125 s`, `TXT`):

| Position | ABEMA Cue # | Verbatim ABEMA Text (`TXT`) | ABEMA Start | Pred. MKV (`-0.125 s`) | Measured WAV Onset (`WAV`) | Lead (`WAV - Pred. MKV`) | Interpretation |
|---|---:|---|---:|---:|---:|---:|---|
| Early (`wav01`) | `#002` | `え！？大丈夫……！？` | `00:16.583` | `00:16.458` | `00:16.652` | `+0.194 s` | Normal broadcast CC pre-lead (~5 frames) |
| Early (`wav01`) | `#004` | `おかしな声!?` | `00:20.453` | `00:20.328` | `00:20.547` | `+0.219 s` | Normal broadcast CC pre-lead |
| Mid (`wav05`) | `#158` | `ほんで どうしたん?` | `09:58.698` | `09:58.573` | `09:58.876` | `+0.303 s` | Normal broadcast CC pre-lead |
| Mid-Late (`wav07`) | `#227` | `明日ルカに 気持ちを伝えようと思う` | `13:58.538` | `13:58.413` | `13:58.616` | `+0.203 s` | Normal broadcast CC pre-lead |
| Post-ED (`wav10`) | `#313` | `ララ……` | `23:37.584` | `23:37.459` | `23:37.703` | `+0.244 s` | Zero cumulative drift |
| Post-ED (`wav10`) | `#314` | `グレイスさま……` | `23:39.986` | `23:39.861` | `23:40.085` | `+0.224 s` | Zero cumulative drift |
| Post-ED (`wav10`) | `#318` | `コータ……急いで!` | `23:48.661` | `23:48.536` | `23:48.785` | `+0.249 s` | Zero cumulative drift |
| Post-ED (`wav10`) | `#320` | `沖島へ 向かう……！` | `23:53.933` | `23:53.808` | `23:54.022` | `+0.214 s` | Zero cumulative drift |

**Verification Result (`WAV` + `TXT`)**: The `MKV = ABEMA - 0.125 s` calibration holds with zero drift from `00:16` to `23:54`, with ABEMA closed captions consistently pre-cued `~0.19–0.30 s` ahead of vocal RMS onset (standard Japanese CC legibility lead). Note that Cue `#001` (`00:14.489` MKV) shows a longer apparent delay (`+0.374 s`, onset `00:14.863`) precisely because ABEMA's leading `……き` stutter is not audibly spoken in the lossless track (see Section 6).

### 1.4 Focused Lossless WAV Asset Set & 1080p Stills (`spec_b_v2/`)
1. **Ten stereo 16-bit/44.1 kHz PCM WAV clips** extracted cleanly from `ep09.complete-audio.flac`:
   - `wav01_karaoke_open_00m11s_00m47s.wav` (`00:11–00:47`, 36 s)
   - `wav02_atelier_drink_03m55s_04m40s.wav` (`03:55–04:40`, 45 s)
   - `wav03_bridge_balcony_04m52s_06m05s.wav` (`04:52–06:05`, 73 s)
   - `wav04_dinner_outage_08m06s_09m34s.wav` (`08:06–09:34`, 88 s)
   - `wav05_riverbank_luka_mari_09m57s_11m27s.wav` (`09:57–11:27`, 90 s)
   - `wav06_cafe_himeka_11m27s_12m03s.wav` (`11:27–12:03`, 36 s)
   - `wav07_lightsout_grace_13m45s_15m15s.wav` (`13:45–15:15`, 90 s)
   - `wav08_bridge_breakdown_18m15s_19m42s.wav` (`18:15–19:42`, 87 s)
   - `wav09_farewell_bridge_20m21s_21m37s.wav` (`20:21–21:37`, 76 s)
   - `wav10_post_ed_23m28s_23m58s.wav` (`23:28–23:58`, 30 s)
2. **Six batched GPU 1080p stills** from the primary MKV:
   - `still_01_chat_06m06s.png` (`06:06.0` MKV): Lara/Luka smartphone text chat (`21:14`, `< ルカ`).
   - `still_02_blast_15m18s.png` (`15:18.0` MKV): Tablet DNA BLAST alignment (`22:09 9月26日(土)`, `Sequence ID: MG051726.1`, `Identities: 1534/1551 (99%)`, UI typo `GebBank`).
   - `still_03_ed_cast_22m00s.png` (`22:00.5` MKV): Full E09 Cast Credits (`キャスト`).
   - `still_04_ed_sound_22m33s.png` (`22:33.0` MKV): E09 Sound Production Credits.
   - `still_05_phone_23m30s.png` (`23:30.8` MKV): Mari's smartphone incoming call (`着信 ルカ`).
   - `still_06_posted_23m48s.png` (`23:48.5` MKV): Masked figure inside boat cabin holding smartphone to right ear during `#318`.

### 1.5 Verified ED Cast & Sound Production Attribution (`FRM` / `CAV`)
Voice actors are never identified by ear; all role attributions come strictly from `still_03_ed_cast_22m00s.png` (`FRM`):

| Role (Exact Credit) | Romanized Name | Credited Performer (`FRM`) | Primary E09 Scenes (`CAV`/`WAV`) |
|---|---|---|---|
| **ララ** | Lara | 菱川花菜 | Episode lead & narrator (`00:08–21:35`) |
| **茉里** | Mari (大津茉里) | 川石奈奈 | Karaoke, balcony, dinner, riverbank, bedroom, post-ED call (`00:30–23:38`, plus `GENUINELY_OPEN` `#318–320`) |
| **グレイス** | Grace | 深見梨加 | Bedroom aquarium (`03:02–03:39`, `13:42–15:14`), telepathy (`19:03`), bridge farewell (`20:56–21:00`), underwater (`23:43–23:47`) |
| **ルカ** | Luka | 村瀬 歩 | Karaoke, atelier, park, riverbank, bridge confession/breakdown/abduction, post-ED phone call (`00:14–23:38`) |
| **リサ** | Lisa | 津田美波 | Dark monologue (`12:48`), lab DNA analysis (`15:18–15:34`), bridge abduction (silent visual), plus `GENUINELY_OPEN` `#318–320` |
| **コータ** | Kōta | 山本和臣 | Otsu dinner & power outage (`08:16–09:30`), church organ (`16:50–17:05`) |
| **祥弥** | Shōya | 大野智敬 | Lab DNA briefing (`15:19–15:26`), bridge capture unit (`20:38–20:42`) |
| **誠** | Makoto | 真殿光昭 | Otsu dinner & power outage (`08:16–09:30`) |
| **江万** | Ema | 住友七絵 | Otsu dinner (`08:10–09:33`), church (`16:47–17:02`) |
| **レオ** | Leo | 伊藤彩沙 | Park outing with Luka & Lara (`06:16–07:42`) |
| **ひめか** | Himeka | 倉丸莉子 | Montage flashback (`00:56–01:06`), cafe confession (`11:27–12:02`) |
| **ウミヘビ** | Umihebi | 勝 杏里 | Underwater address to Grace (`23:39–23:42`) |

**Sound Staff (`still_04_ed_sound_22m33s.png` `FRM` + OP `02:23` `CAV`)**: 音響監督 山田 陽; 音響効果 鋤柄 務; 整音 鶴巻慶典; 音響制作 サウンドチーム・ドンファン; 音響制作担当 有馬加奈子; 録音スタジオ studio Don Juan.

### 1.6 Perception & Measurement Limits
- Working AV video streams run at 1 fps; sub-second lip-flap alignment is not claimed from video, while audio across all 4 MP4s and 10 WAVs is continuous and lossless-verified in target passages.
- All RMS dBFS and spectral band-ratio values measure the **composite stereo broadcast mix** (voice + BGM + ambient SFX), not isolated dry voice stems; relative comparisons are explicitly contextualized against background bed levels.
- No F0/pitch Hz values are claimed; perceptual timbre/intonation observations are framed qualitatively against each speaker's within-episode baseline.

---

## 2. Chronological Dialogue, Dialect/Register & Vocal Performance Audit (`00:00–24:01` MKV)

### 2.1 Cold Open: Karaoke Room & Three-Week Montage (`00:00–01:28`, `#001–020`)
- **Karaoke Vocal Comedy & Dialect Contrast (`00:08–00:46`, `CAV` + `WAV` `wav01`)**:
  - Before `#001`, Lara emits an uncaptioned soft curious hum (`ん？`, `00:08–00:09` `CAV`) as Luka's karaoke score flops, followed by Luka's uncaptioned flustered vocal stumbles (`うっ、うっ`, `00:12–00:13` `WAV`).
  - Luka launches into youth Kansai-ben with `#001` (`00:14.489` MKV): ABEMA captions `……き 今日は調子悪いねん!`, but `wav01` preserves a clean onset `今日は 調子悪いねん!` without audible `き` stutter (`SUBTITLE_DIVERGENCE_SUSPECTED`). The explanatory Kansai final particle `ねん` frames his embarrassment as an immediate defensive excuse.
  - Lara responds in bright, earnest, polite-feminine standard Japanese (`#002–003` `え！？大丈夫……！？ / たしかに おかしな声だったけど……`; `#005` `でも……ルカらしい キレイな歌声だったわよ!`). Her blunt literal honesty (`おかしな声だったけど`) paired immediately with warm feminine particle `〜わよ` establishes her baseline: zero regional dialect, earnest storybook diction, and guileless social candor.
  - Luka's comic recoil (`#004` `おかしな声!?`, sharp high inflection) melts into flustered Kansai gratitude at `#006` (`00:25.567` MKV): ABEMA writes `せ せやんな！機械がおかしいんかな……`, whereas `wav01` captures a longer stammered chain `な、あ、せ、せやんな！` (`SUBTITLE_DIVERGENCE_SUSPECTED`) followed by rising tag `#007` `な！` (`00:28.970`) seeking Mari's corroboration, prompting an uncaptioned startled `あっ` from Lara (`00:29` `WAV`).
  - **Mari's Deadpan Grounding (`00:30–00:41`, `WAV`)**: Before speaking `#008` (`00:31.206`), Mari takes an audible straw sip and exhales softly (`ふぅっ`, `00:30–00:31` `WAV`), then delivers flat, uninflected Kansai **`しらんしらん……`** ("dunno, dunno..."). Her brisk departure (`#010–011` `ランニングしたいし / じゃ ララのことよろしく`) is casual and clipped, quietly leaving the two alone. Outside at dusk (`00:43–00:46` `WAV`), uncaptioned shy breaths/soft laughter (`はぁっ`/`ふふっ`) pass between Lara and Luka.
- **Three-Week Montage & Lexical Seeding (`00:47–01:28`, `#012–020`, `CAV` + `TXT`)**:
  - Lara's narration (`#012–013` `大会の日から三週間…… / 私たちの関係は少しずつ 変わり始めた……`; `#017–018` `日差しが少しずつ和らぎはじめる…… / 新しい日々が 紡がれていく……`) uses elevated literary standard Japanese (`紡がれていく`, measured breathy legato cadence).
  - Intercut cafe flashback (`00:56–01:06`) introduces **Himeka** in energetic standard Japanese, planting the episode's twin conceptual frames: **`王子様`** (`#014–015` `まさか…… / ララちゃんの方が先に / 王子様に出会うなんて……`) and **`本当の愛`** (`#016` `じゃあ本当の愛……見つかった……ってこと？`).
  - Lara closes the cold open with a suspended, uncompleted clause (`#019–020` `私はきっと……この人と…… / 本当の 愛を……`, `01:20–01:26`), withholding the verb — leaving unspoken whether "true love" is felt, shared, or *acquired*.

*(OP Sequence `01:28–02:58`: Uncaptioned theme song; OP audio credits at `02:23` verify `音響監督 山田 陽`, `音響効果 鋤柄 務` [`CAV`].)*

### 2.2 Act 1A: Bedroom Medicine & Grace's Archaic Skepticism (`02:58–03:45`, `#021–033`, `CAV` + `TXT`)
- Grace opens with a sharp, disdainful nasal scoff **`フン……`** (`#021`, `03:02.791`) — establishing her acoustic baseline for `#244`'s later transformation — and dismisses human medicine in formal/imperious plain register: **`私の薬とは似ても似つかない 偽物だ……`** (`#022`), **`......その場しのぎでしかない / いつまで持つかは分からんな`** (`#024–025`, clipped negative `-n` + declarative/reflective `な`).
- Lara counters gently with feminine standard markers (`#023` `でも すごく楽になったわ……`; `#027–028` `私 少しずつ 本当の愛に近づいてるって思うの / 今日も ルカに会いにいくのよ`).
- Once Lara leaves, Grace shifts into solitary, dryly probing commentary (`#029–032` `200年前とは ちがう結末が見られる…… / というわけだ / ……今度こそ 本当の愛を 手に入れられるのか? / 新たな王子との 間に`). Notice Grace's verb **`手に入れられるのか?`** ("can you obtain/get hold of it?") — the exact acquisitive phrasing Lara internalizes and later screams on the bridge (`#293`).
- Walking outside, Lara softly tests the label (`#033` `ルカが……王子……`, `03:41.162`), lingering in genuine puzzlement.

### 2.3 Act 1B: Luka's Atelier & Lakeside Dusk Bridge (`03:45–05:33`, `#034–061`, `CAV` + `WAV` `wav02`–`wav03`)
- **Atelier Painting Teasing & Overlapping Uncaptioned Speech (`03:48–04:18`, `WAV` `wav02`)**:
  - Luka commands Lara in crisp Kansai negative request `#034` (`03:48.870` `あ！動かんといて！`) and defensive Kansai `〜やから` / `〜なんや` (`#036` `もうすぐ完成やから……`; `#039` `いい作品を作るためなんやから`; `#041` `何度も描き直して当然なんや だから……`).
  - Lara's playful teasing (`#037` `そう言ってから 何度も描き直してるわ……`) triggers Luka's flustered cut-in `#038` (`なっ`, `03:57.812`), overlapping with Lara's voiceover reflection (`#040`, `#042–045`).
  - **`UNCAPTIONED_DIEGETIC_SPEECH` (`04:04–04:14` MKV, `WAV` `wav02`)**: Beneath Lara's narration (`#042–045` `時々 いじけたり……… / そっぽを向いてスネたりする / だから王子って言われても…… / 何だか違う 気がする……`), an entire diegetic exchange is clearly audible in the stereo background and completely omitted from ABEMA SRT:
    - Luka (`04:05–04:07`): `俺はララのために……`
    - Lara (`04:07–04:09`): `もっと明るい色を使ったらどう？`
    - Luka (`04:10–04:13`): `そ、そ……（そんなんじゃ）……表現できひんもん！` (preserving the distinct Kansai potential-negative **`できひん`** + petulant **`もん`**).
    - *Pragmatic value*: Hearing Luka earnestly insist he is painting "for Lara" while sulking in Kansai `できひんもん` directly illustrates Lara's voiceover claim that he isn't a storybook "prince" (`王子`).
- **Energy-Drink Comic Gag (`04:19–04:40`, `WAV` `wav02`)**:
  - Lara's deadpan literal question `#047–048` (`……なにこれ…… / 毒?`) triggers Luka's speedy Kansai dismissal `#049` (`ちゃうちゃう むしろ飲んだら元気なんで`, blending Kansai `ちゃうちゃう` + `〜なんで`).
  - At `04:32–04:35`, Lara audibly gulps (`んっ、んぐっ`) and emits a comic choking squawk **`んぎゃあぁっ！`**, while Luka shouts **`うわっ！`/`おわっ！`** (`04:33.6–04:35.1` `WAV`), followed by an uncaptioned cough/gasp (`04:38–04:39` `WAV`). ABEMA sanitizes `#050–051` to generic `キャッ` and `あっ` (`SUBTITLE_DIVERGENCE_SUSPECTED`), softening the physical comedy of Lara's voice breaking out of her normally poised timbre.
- **Bridge Dusk & Uncaptioned Quiet Chatter (`04:52–05:32`, `WAV` `wav03`)**:
  - Lara and Luka breathe out **`......綺麗`** / **`キレー……`** (`#052–053`, `04:53.301` / `04:53.501` MKV) in near-unison hushed awe, followed by simultaneous uncaptioned startled breaths (`04:55–04:57` `WAV`).
  - Luka self-corrects with a double false-start (`あ、あ、いや、でも……`) into `#054–055` (`あ……いや でも……かわいそうなことしたな…… / せっかく休んどったのに......`), using the characteristic Shiga/Kansai past-progressive **`休んどったのに`** (`-toru/-doru` aspectual).
  - **`UNCAPTIONED_DIEGETIC_SPEECH` (`05:20–05:32` MKV, `WAV` `wav03`)**: Beneath Lara's voiceover (`#059–061` `彼の中の……あたたかな気持ちが…… / 時々 かすかに見えて……心を伝う…… / そして それは胸いっぱいに広がっていく`), soft bridge-railing dialogue is clearly audible yet uncaptioned:
    - Lara (`05:20–05:23`): `……びっくりした`
    - Luka (`05:26`): `……味は？`
    - Lara (`05:28–05:32`): `……そうね……あれ、何が入ってるの？`
    - *Pragmatic contrast*: Even while Lara's interior monologue turns lyric and elevated, their audible face-to-face banter remains delightfully mundane (returning to the strange energy drink!).

### 2.4 Act 1C: Balcony Debrief with Mari & Smartphone Dialect Gag (`05:33–06:14`, `#062–076`, `CAV` + `WAV` `wav03` + `FRM` `still_01`)
- Mari reacts to Lara's confession of warm feelings with a flat, guarded **`フーン`** (`#062`, `05:33.542`) — prompting an uncaptioned questioning `ん？` from Lara (`05:35–05:36` `WAV`) — then masks awkwardness in teasing Kansai (`#063–064` `なんか......聞いてられへんけど...... / よかったやん うまくいってそうで`).
- Mari shifts to second-person Kansai **`あんた`** and cautiously probes (`#067–069` `それに あんたが今 言った…… / あたたかい 気持ち......? / それが 本当の愛……ってこと?`).
- **Deterministic Pause (`#069 -> #070`: `2.535 s`, `05:53.929 -> 05:56.464` MKV, `TXT`/`WAV`)**: After a measured 2.5 s night-breeze silence, Lara delivers an unvarnished, calm, particle-free **`ちがう`** (`#070`). Mari echoes her back in softened, surprised Kansai **`ちゃうんや......`** (`#071`, `05:57.832` — crisp standard `ちがう` ↔ Kansai `ちゃうんや` mirroring).
- **Onscreen Smartphone Chat (`still_01_chat_06m06s.png`, `06:06.0` MKV, `FRM`)**: During Lara's voiceover (`#074–076`), her phone screen (`21:14`, `< ルカ`) shows a miniature dialect comedy: Luka texts `めっちゃうれしかった / ありがとう` (followed by `音声通話 12:49`), then `聞くん忘れてた バス大丈夫？ / 酔わん？` (Kansai nominalizer `聞くん` + Kansai negative `酔わん？`, "won't you get motion-sick?"). Lara replies in puzzled hiragana **`よわん？`** — visually enacting the lexical gap between Luka's everyday Shiga/Kansai speech and Lara's literal standard Japanese (recurring aloud at `#091` `つきおう......?`).

### 2.5 Act 2A: Park Outing with Leo (`06:14–08:04`, `#077–111`, `CAV` + `TXT`)
- **Leo's Precocious Shiga/Kansai Persona**: Despite using boyish first-person **`ボク`** (`#081`, `#094`), Leo speaks punchy, confident Shiga/Kansai-ben with zero childish softening: **`邪魔しに来たで`** (`#077`), **`ちゃんとボクの面倒見なあかんで`** (`#081`, deontic `-na akan de`), **`付き合うてんの？`** (`#090`, u-onbin `付き合うて`), **`子供ちゃうねんから ごまかさんでええで`** (`#095`), **`お兄ちゃん ビビりやからなー......`** (`#097`), **`ララちゃんはどうなりたいん？`** (`#098`), **`ララちゃんが待っとったら…… / 多分 ずっと そのままやで`** (`#101–102`, Shiga/Kansai `-toru` aspectual + assertive `やで`), and **`またそれ買うてきたんー?`** (`#105`, u-onbin `買うて`).
- **Luka's Brotherly Register**: Winded from running (`#083–085` `フ〜〜…… / ハァ……ハァ…… / ちょっと……飲みもん……買うて くるわ……`), Luka drops all polite distance when snapping at Leo (`#103–106` `レオ! / お前 いらん話してそうやな! / ええやろ！別に……`), showing second-person **`お前`** exclusively with his younger brother.
- **Lara's Lexical Miscomprehension & Fixation**: When Leo asks `#090` `じゃあもう 付き合うてんの？`, Lara hesitantly echoes the unfamiliar Kansai u-onbin pronunciation **`つきおう......?`** (`#091`, `07:06.701`), highlighting her outsider status to both Kansai morphology and modern dating norms. On the bus home (`#107–111`), Leo's phrase **`ずっと そのまま`** crystallizes into an anxious mantra (`ずっと そのままじゃ / 本当の愛は手に入らない のかな……`).

### 2.6 Act 2B: Otsu Family Dinner & Power Outage (`08:04–09:38`, `#112–155`, `CAV` + `WAV` `wav04`)
This scene is the episode's richest showcase of **multigenerational Shiga/Kansai household sociolinguistics**:
- **Opening Comic Juxtaposition (`08:06–08:17`, `WAV`)**: Lara ponders aloud in dreamy feminine standard Japanese (`#112–113` `ねえ……何なのかしら…… / 本当の 愛って`), instantly punctured by Ema's sharp practical Kansai warning **`焦げてまうで!`** (`#114`, `08:10.765` MKV, `-te mau` completion + `で`). Uncaptioned Lara startled gasps (`08:13–08:15` `WAV`) resolve into triumphant `#116` `できたわ!` and an overlapping family chorus (`#117–118` `おーー` / `うまいやん`, plus uncaptioned multi-voice cheer `おおー!`, `08:16` `WAV`).
- **Address Forms & Family Roles (`08:17–08:50`, `WAV`)**:
  - **Makoto** (father) uses relaxed, genial Kansai (`#119` `それで 何やっけ……`, `#124` `おかん向きの話やな`, `#126` `牧師やからな`), referring to his mother Ema as **`おかん`**.
  - **Kōta** (older brother) reacts with lively comic Kansai (`#122` `何ちゅう話題……！`, `#130` `え！？そこまで行ってんの？`, `#134` `レオって誰!?`), plus an uncaptioned rapid startled sputter (`あ、あ、あ、あ`, `08:42–08:44` `WAV`) when Lara mentions Leo.
  - **Mari** firmly shuts Kōta down using familial **`お兄`** (`#135` `お兄 後にして`, `08:48.370` MKV) — a critical within-episode address baseline for Section 2.12 (`#318`).
  - **Ema** (grandmother/pastor) questions Lara directly with warm maternal bluntness (`#128–129` `……じゃあ聞くけど…… あんた付き合うてんの?` — audibly pronounced with smooth u-onbin **`つきおうてんの`** in `wav04` — `あのよく見る…… 線の細い……色白の……`).
- **Makoto's Lexical Pivot (`08:53–09:15`, `WAV`)**:
  - When Lara asks `#137` (`付き合わないと 本当の愛は 手に入らないの?`), Ema immediately negates the transactional premise in classic Kansai (`#138` `……そんなわけ あらへん`), while Makoto softens into reflective warmth (`#139–141` `でも 付き合うから分かることもあるな / 自分と相手の気持ちを…… / 愛の形を確かめな……進みはじめへんもんや`), pairing Shiga/Kansai negative conditional **`確かめな`** ("unless you confirm") with Kansai negative **`進みはじめへんもんや`** and a warm concluding exhale (`09:10.5` `WAV`).
  - Lara quietly repeats **`愛の……形……`** (`#142`, `09:10.825`), grafting Makoto's metaphor directly onto her quest.
  - Ema hilariously deflates Makoto's reminiscing (`#143` `そう 俺んときは……` -> `#144` `もうええ ええ`, dismissive double `ええ`), while **Mari** (`WAV` voice-timbre verified) mutters deadpan **`酔っとんな`** (`#145`, `09:16.464`, Shiga/Kansai `-toru` + `な`) and immediately pivots to food **`……これ焼けてる?`** (`#146`, `09:17.999`), answered by Makoto's casual **`ああ……やるわ`** (`#147`).
- **Power Outage Chaos & Uncaptioned Overlap (`09:24–09:34`, `WAV` `wav04`)**:
  - Breaker trips at `09:24.0` (bang) mid-sentence (`#148` `……せや ララちゃん 愛の話やったな`). In rapid overlapping household realism: Makoto `#149` `あ……` -> Ema `#150` `何してんねん` -> Makoto `#151` `あーごめん ごめん` -> **`UNCAPTIONED_DIEGETIC_SPEECH` (`09:27.5` MKV, `WAV`): Kōta audible `また落ちたん？`** (completely omitted from ABEMA SRT!) -> Mari `#152` `私 行こか` (`09:28.076`) -> Makoto `#153` `頼むわ` -> Kōta (`INF`, bright male tone) `#154` `スマホスマホ……` (`09:29.978`, audible with leading `あー、スマホ、スマホ`) -> Ema `#155` `あたしの点けるわ 待ってや……` (using first-person **`あたし`** + Kansai request **`待ってや`**).

### 2.7 Act 2C: Mari & Luka at the Dusk Riverbank (`09:38–11:27`, `#156–182`, `CAV` + `WAV` `wav05`)
- Opening setup (`09:41–09:46` `CAV`): Mari informs Luka `#156` `今日は……ララ バイトやで`, drawing Luka's quiet `#157` `……え？`.
- **Luka's Vulnerable Confession (`09:58–10:41`, `WAV` `wav05`)**:
  - Mari opens casually with Shiga/Kansai connective **`ほんで`** (`#158` `ほんで どうしたん?`, `09:58.573`).
  - Luka hesitates with an uncaptioned low `ん……` (`10:01.8` `WAV`), then opens up in quiet, breath-punctuated Kansai (`#159–167`): `ララって 不思議やんな...`, `誰にも見せられへんもんがあって…`, `そんな気いして......` (Kansai lengthened noun `気い`), `ララが......見えへんくなる......`. Lossless audio preserves tight intake breaths (`10:17`, `10:21.5`), a shaky exhale (`10:32.5`), and a self-deprecating nasal laugh-exhale (`ふっ`/`はっ`, `10:36.5` `WAV`) before `#168` (`......突然来て 変なこと言うてるよな......`, Kansai `言うてる` + confirmation `よな`).
- **Mari's Steadying Reassurance & Lexical Planting (`10:42–11:14`, `WAV` `wav05`)**:
  - Mari mirrors Luka's wording with gentle deadpan humor (`#169–170` `じゃあ 私も変なこと言うけど…… / あんたっていい奴やんな`).
  - **`SUBTITLE_DIVERGENCE_SUSPECTED` (`#171`, `10:47.489` MKV, `WAV`)**: ABEMA captions Luka's reaction as `え......?`, whereas `wav05` clearly registers a closed-mouth nasal rising **`ん？`** rather than an open vowel `え`.
  - Mari continues at her clear, grounded speaking baseline (`#176` RMS **`-28.96 dBFS`**, `WAV`) in warm Kansai (`#172` `戻ってきてん`, past-explanatory `てん`; `#175` **`ララは ちょっとずつしか進めへんから……`**; `#177` `だってあんたら ちゃんといい感じやで`, plural **`あんたら`** explicitly grouping Luka and Lara together). Crucially, Mari's **`ちょっとずつしか進めへん`** is meant as gentle reassurance — yet Luka will convert it into rigid obligation (`ちょっとずつ進めんとあかん`, `#280`) on the bridge!
  - Luka reacts with an uncaptioned moved gasp (`あ……`, `11:10.5` `WAV`) before soft `#178` `……うん……`.
- **Formal Distance & Withheld Word (`11:14–11:27`, `WAV` `wav05`)**:
  - Luka addresses Mari formally by surname **`大津さん`** (`#179–180` `……大津さんは…… / 大津さんから見たら……ララってどんな子?`); between `#179` and `#180`, Mari emits an uncaptioned soft rising **`ん？`** (`11:16.2` `WAV`).
  - Mari answers in affectionate Kansai understatement — then cuts herself off mid-noun-phrase (`#181–182`, `11:22.657–11:26.561` MKV): **`あほで おもろい奴 で…… / 大事な……`** (dropping voice trailing off without naming the noun — *friend? family? person?*; see Section 5).

### 2.8 Act 2D: Himeka's Cafe Confession, Lara's Resolve & Lisa's Shadow (`11:27–12:58`, `#183–203`, `CAV` + `WAV` `wav06`)
- **Himeka's Four-Phase Dialect Code-Switching (`11:27–12:02`, `WAV` `wav06`)**:
  1. *Hyper-excited romance advice (`#183–185`, `11:27–11:35`)*: Pure rapid-fire **standard Japanese** (`絶対つきあった方がいい 絶対絶対 / 付き合った方が良いって / その人 絶対ララちゃんのこと好き`).
  2. *Comic misunderstanding & flustered Kansai slip (`#187–189`, `11:38–11:45`)*: When Himeka confesses `#187` `実は私 この間告白された`, Lara emits an uncaptioned startled gasp (`はっ`, `11:41.9` `WAV`) and fires a bilingual-level homophonic pun — mistaking `王子` ("prince") for a classmate's name **`……央士（おうじ）さん！？`** (`#188`, `11:42.010` MKV)! Caught off guard, Himeka instantly snaps into **Kansai-ben**: `#189` **`ちゃうちゃう……ちゃうけど……`**.
  3. *Sincere reflection (`#190–192`, `11:45–11:53`)*: **`SUBTITLE_DIVERGENCE_SUSPECTED` (`#190`, `11:45.680` MKV, `WAV`)**: ABEMA captions `嬉しかったで……`, but lossless `wav06` proves Himeka cleanly pronounces standard nasal **`嬉しかったね`** (`ureshikatta ne`, NOT Kansai `で`), staying in gentle standard Japanese through `#191–192` (`人から 好意を伝えられるのって…… / 思ってたよりずっと 嬉しい...`).
  4. *Shy intimate confession (`#194–195`, `11:56–12:02`)*: Dropping into a warm, hushed smile, Himeka shifts back into full **Kansai intimacy** (`...実はな... / もう 付き合ってんねん`), drawing a soft uncaptioned `んっ` from Lara (`12:01.8` `WAV`).
- **Lara's Lakeside Synthesis & Lisa's First Line (`12:06–12:58`, `CAV` + `TXT`)**:
  - Standing by Lake Biwa, Lara replays Leo's `#196` `ずっと そのままやで` and Makoto's `#197` `愛の形を確かめな` in auditory memory, synthesizing them into urgent obligation (`#198–202`: `...私が想いを伝えることで... / 愛を形にできるなら... / 本当の愛を 手にすることができるなら…… / 私 すすまなきゃ…… / 間に合わなくなる前に……`). Notice how feminine particles vanish completely under mounting time-limit dread (`すすまなきゃ……`).
  - Hard cut to blue-haired **Lisa** (`12:47.976`, `#203`): low, quiet, chillingly flat standard Japanese **`魔女さえ……いなくなれば……`**, establishing her cold obsessive baseline.

### 2.9 Act 3A: Aquarium Care, Lights-Out Confession & Grace's Aphorism (`12:58–15:16`, `#204–244`, `CAV` + `WAV` `wav07`)
- **Aquarium Care & Domestic Kansai Intimacy (`12:59–13:46`, `CAV` + `TXT`)**:
  - Mari diagnoses Grace's lethargy in tender, practiced Kansai (`#205–206` `最近ずっと寝てるやろ / 体調悪いんやと思う`; `#210` `とりあえず 水替えてみて やな`; `#214–216` `大変やったで / 砂も草も こだわりすごいねん / 水温もな ちょっと低めで整えんとあかんし……`).
  - When Lara marvels `#217–218` (`魔女さまのこと…… / 何でも 知ってるのね`), Mari teases warmly with Kansai u-onbin adjective **`悪うなる`** (`#219–220` `……もっと知ってるで…… / 機嫌が良い時はクチが悪うなるとか……`), immediately provoking Grace's gruff interjection (`#221–222` `うるさいぞ / お前たち...全く...`).
- **Overlapping Grumbling & Monumental Lights-Out Silences (`13:46–14:36`, `WAV` `wav07`)**:
  - Grace grumbles behind aquarium bubbles (`#223` `少しは静かにできんのか`, `#225` `2人になってから 余計さわがしい……`), while Mari lets out an uncaptioned stifled snicker (`ふっ`, `13:48.5` `WAV`) and overlaps softly (`#224`/`#226` `すぐ... / 良くなりそうやな`).
  - **Silence #1 (`#226 -> #227`: `5.973 s`, `13:52.440 -> 13:58.413` MKV, `WAV`/`TXT`)**: Over steady aquarium bubbles and spare piano onset, Lara strips away all feminine sentence-final particles (`わ`/`の`/`よ`) to speak in bare, calm, grave standard Japanese (`#227`, RMS **`-36.03 dBFS`**): **`明日ルカに 気持ちを伝えようと思う`**.
  - **Silence #2 (`#227 -> #228`: `6.373 s`, `14:02.551 -> 14:08.924` MKV, `WAV`/`TXT`)**: Six full seconds of darkness pass — broken only by Mari's uncaptioned quiet intake breath (`14:06.5` `WAV`) — before Mari answers with a single understated, low-pitched **`うん...`** (`#228`, `14:08.924`).
  - Lara articulates her transactional reading of Makoto's metaphor in earnest breathy standard Japanese (`#229–233`: `私が…… / 私の気持ちをルカにあげて…… / ルカが 返してくれたら…… / それはきっと 愛の形になる…… / 私は 本当の愛を…… 手に入れられる`). Note the literal gift-exchange verbs **`あげて`** ("give") and **`返してくれたら`** ("returns [it] to me")!
  - **Silence #3 & Hushed Reassurance (`14:27–14:36`, `WAV`)**: After a `2.102 s` pause (`#233 -> #234`) and soft inhale (`14:28` `WAV`), Mari whispers **`……うん`** (`#234`), pauses another `1.468 s` (`#234 -> #235`), and offers hushed Kansai **`うまくいくで……絶対`** (`#235`, `14:32.447`, RMS **`-34.36 dBFS`** — **5.40 dB quieter** than Mari's `-28.96 dBFS` riverbank baseline `#176`). Both voice quality and prolonged pauses invite competing readings (see Section 5).
- **Grace's Aphorism, Lara's Tears & Grace's Softened `フン` (`14:37–15:15`, `WAV` `wav07`)**:
  - Following an aquarium water splash and uncaptioned exhale (`14:37–14:39.5` `WAV`), Grace delivers a formal, aphoristic, unusually resonant pronouncement (`#236–238`): **`私たちは 二度生まれる / 一度目は存在するために…… / 二度目は生きるために……`** (punctuated by an uncaptioned startled breath `はっ` at `14:43.2` `WAV`).
  - Mari instantaneously punctuates the solemnity with deadpan grounding **`……何それ`** (`#239`, `14:51.700`), preserving household balance.
  - Lara lets out an uncaptioned wet sniffle (`14:59–15:00.8` `WAV`), whispers tremulously **`魔女さま………`** (`#240`), and speaks through tears (`#241–243`, RMS `-31.89 dBFS`): **`私…… / ここへ来て…… / ここへ来て よかったわ……`** — her signature feminine particle **`わ`** returning in genuine emotional release.
  - Grace answers with **`フン……`** (`#244`, `15:12.988` MKV). Compared directly against her crisp, derisive `フン……` at `#021` (`03:02.791`), `#244` is audibly **lower, breathier, softer, and warmer** (`WAV`) — identical orthography in ABEMA SRT (`TXT`), opposite pragmatic force (`INT` grounded in `WAV`).

### 2.10 Act 3B: DNA Lab Briefing, Next-Day Monologue & Church Comic Counterpoint (`15:16–17:08`, `#245–267`, `CAV` + `FRM` `still_02` + `TXT`)
- **Lab Briefing (`15:17–15:35`, `CAV` + `FRM` `still_02_blast_15m18s.png`)**:
  - Over the tablet DNA BLAST result (`22:09 9月26日(土)`, `Sequence ID: MG051726.1`, `Identities: 1534/1551 (99%)`, `FRM`), **Shōya** speaks to Lisa in crisp, deferential **desu/masu + humble keigo** (`#246–247` `屋敷に残された痕跡から抽出したものです / おそらく……魔女のものかと` — formal nominalizer `〜ものです` and humble epistemic `〜かと`).
  - **Lisa** responds in slow, eerie, detached standard Japanese (`#245` `これは……`; `#248–249` `……もしそうだとしたら / 彼女はもう……人魚でも 人でもなく……`), cutting off before naming what Grace has become.
- **Lara's Lakeside Resolve (`15:55–16:44`, `#250–261`, `CAV` + `TXT`)**:
  - Lyric voiceover (`一度は叶わなかった 本当の愛…… / 私は……出会ってしまった…… / かけがえのない 人たちに / 運命の 人に…… / 私の この気持ちの正体は 何なのかを…… / 今日……きっと…… / それが 分かる……`), framing the day's meeting as an epistemological test of her own feelings.
- **Church Intercut: Ema & Kōta's Ironic Counterpoint (`16:47–17:05`, `#262–267`, `CAV` + `TXT`)**:
  - Seconds before Lara's doomed romantic confession, the episode cuts to Ema and Kōta chatting in relaxed, comedic Shiga/Kansai-ben: Ema (`#262` `オルガン……続けとったらよかってん` — Shiga aspectual `-tottara` + Kansai `よかってん`; `#264` `あんた次第やわ`; `#266` **`おばあちゃんは……あんたのこと 愛してるで`**) vs. Kōta (`#263` `俺 どうしたらモテるんやろ`; `#265` `俺のことはだーれも愛してくれへん……`, Kansai negative `くれへん`; `#267` `そういうんちゃうねんなー……`, drawled Kansai `ちゃうねんなー`).
  - *Pragmatic irony (`INT`)*: Ema hands out effortless, unconditional familial love (`愛してるで`) as a casual punchline immediately before Lara collapses trying to force romantic "true love" (`本当の愛`) into instant existence.

### 2.11 Act 4: Bridge Confession, Breakdown, Ambush & Grace's Farewell (`17:08–21:40`, `#268–310`, `CAV` + `WAV` `wav08`–`wav09`)
- **The Confession & Three Monumental Silences (`17:13–18:18`, `#268–275`, `CAV` + `TXT`)**:
  - Lara shifts from second-person name `ルカ` to solemn, storybook **`あなた`** (`#269–271` `今日……あなたに…… / 伝えたいことがあるの…… / わたし……あなたと 恋人になりたい`), stripping sentence-final decoration from `#271` so the request stands naked and formal.
  - **Silence A (`#271 -> #272`: `12.746 s`, `17:29.357 -> 17:42.103`)**: Twelve-plus seconds of stunned quiet before Luka responds — **completely dropping his Kansai-ben into plain, earnest standard Japanese**: **`うれしい……俺も そうなりたい`** (`#272`). When emotionally overwhelmed or guarded, Luka systematically sheds regional dialect markers.
  - **Silence B (`#272 -> #273`: `12.379 s`, `17:46.675 -> 17:59.054`)**: After they become "lovers" and stand together, nothing miraculous transforms Lara's curse; she breaks the silence with a hollow, perplexed **`……それだけ?`** (`#273`), drawing Luka's bewildered **`……え?`** (`#274`).
  - **Silence C (`#274 -> #275`: `14.114 s`, `18:02.257 -> 18:16.371`)**: Fourteen seconds of escalating physical tension (Lara leans in to kiss; Luka freezes and recoils) end in Lara's hushed **`……ルカ?`** (`#275`).
- **Luka's Kansai Panic & Lexical Echo (`18:20–18:34`, `#276–280`, `WAV` `wav08`)**:
  - **`SUBTITLE_DIVERGENCE_SUSPECTED` (`#276`, `18:20.775` MKV, `WAV`)**: ABEMA captions `イヤ ごめんっ!`, whereas lossless `wav08` clearly carries a flustered initial **`あ、いや……ごめん！`**.
  - Luka erupts back into breathless, ragged Kansai-ben punctuated by audible gasps (`#277–280`): `オレ ビビってるだけっ やけどっ……！ / ララが大事でっ / だから……こういうの はやいっていうかっ / ちょっとずつ進めんとあかんっていうか……!!`. Crucially, Luka directly reprocesses Mari's riverbank reassurance (`ちょっとずつしか進めへん`, `#175`) into deontic Kansai obligation (**`ちょっとずつ進めんとあかん`**), inadvertently colliding head-on with Lara's mortal deadline.
- **Lara's Hollow Prosodic Drop & Dynamic Collapse (`18:35–19:42`, `#281–300`, `WAV` `wav08`)**:
  - After a `1.335 s` drop (`#280 -> #281`), Lara echoes Luka's phrase in drained, eerily flat prosody (`#281` **`……ちょっとずつ……？`**, RMS **`-35.10 dBFS`**).
  - **Freeze Pause (`#281 -> #282`: `8.842 s`, `18:37.492 -> 18:46.334`)**: Punctuated by a sharp metallic chime (`18:39`) and Lara's shaky exhale (`はぁ……`, `18:42.5` `WAV`), Lara asks in an even quieter, nearly toneless whisper (`#282` **`……じゃあ いつ……？`**, RMS **`-38.65 dBFS`**).
  - Rattled, Luka retreats from Kansai back toward standard Japanese (`#284–285` `いつって……だから…… / ゆっくり進んでいきたいし……`). Lara presses colder (`#286` `ゆっくり……って いつ……？`), eliciting Luka's startled `#287` `え……` plus an uncaptioned strained breath (`19:00–19:02` `WAV`).
  - **Grace's Telepathic Interruption (`19:03–19:07`, `#288–289`, `WAV`)**: Layered with hushed aquatic texture, Grace issues an urgent plain imperative cut off mid-clause (`ララ……！待て……！ / お前は……！！`), followed by a `2.536 s` pause (`#289 -> #290`).
  - **Full Vocal & Register Collapse (`19:10–19:30`, `#290–296`, `WAV`)**: Lara breaks from trembling breathiness (`#290` `私には……もう 時間がないの……！`; `#291` `ゆっくりじゃ……形にできない……`) into a raw, sobbing, full-throated scream (`#292–293`: **`本当の愛が…… / 本当の愛が……手に入らない！！`**, RMS **`-24.87 dBFS`** — a measured **`+13.78 dB` RMS surge** above `#282`'s `-38.65 dBFS` monotone!). All storybook feminine particles (`わ`/`よ`) strip away into stark plain negation (`手に入らない！！`), followed by Luka's stunned whisper (`#294` `ララ……？`, `0.467 s` gap) and Lara's breaking plea (`#295–296` `今すぐじゃなきゃだめなのっ...... / ルカ!`, RMS **`-24.85 dBFS`**).
  - **Luka's Recoil (`19:31–19:42`, `#297–300`, `WAV`)**: Following an uncaptioned tense grunt (`19:31.5` `WAV`) and a `2.136 s` silence (`#296 -> #297`), Luka backs away in shaky disbelief (`#297` `.....何？`), stammers into contracted Kansai **`い、一体……どしたん、ララ……`** (`#298` — ABEMA captures contracted `どしたん` as `一体......どしたん ララ......`, omitting the audible initial stutter **`い、`** [`SUBTITLE_DIVERGENCE_SUSPECTED`]), and cries out the thematic fracture of the episode: **`本当の愛って...... / なに......？`** (`#299–300`).
- **Ambush, Grace's Transformation/Farewell & Abduction (`19:42–21:40`, `#301–310`, `CAV` + `WAV` `wav09`)**:
  - From `19:42` through `21:40`, an uncaptioned ethereal soprano/choral insert song swells beneath the action (`WAV`).
  - Luka calls softly `#301` (`……ララ？……`, `20:22.497`), then asks `#302` (`20:27.402`): ABEMA captions long-vowel `……どうしたん……?`, whereas lossless `wav09` registers crisp contracted **`どしたん？`** (`SUBTITLE_DIVERGENCE_SUSPECTED`). Lara emits an uncaptioned urgent gasp (`はっ！`) shoving Luka clear as Luka yelps `えっ！？` (`20:28.8–20:30.0` `WAV`), followed by an impact grunt (`うっ`, `20:34.8` `WAV`).
  - **Shōya's Register Flip (`20:38–20:42`, `#303–304`, `WAV`)**: In stark contrast to his polite lab keigo to Lisa (`#246–247`), Shōya barks harsh, clipped plain masculine field commands — **`急げ!`** (`#303`, followed by effort vocalization `うっ`) and furious **`クソッ`** (`#304`, `20:40.615`) — as Grace bursts free in giant dark feathered form.
  - **Grace's Archaic Farewell (`20:56–21:00`, `#305–306`, `WAV`)**: After uncaptioned breathless gasps of awe (`20:48.5–20:55.5` `WAV`), Grace speaks with deep, reverberant chest resonance (`RMS -24.88 dBFS`): archaic parting formula **`さらば だ……`** (`#305`), followed by a lingering, hushed **`マリ……`** (`#306`, delivered continuously as lengthened `マリ……` rather than a broken stutter, contrasting with ABEMA's segmented `ま……り……`).
  - **Abduction & Luka's Shouts (`21:10–21:37`, `#307–310`, `WAV`)**: After uncaptioned panting (`21:10.8–21:14.5` `WAV`), Luka breathes out **`な…… / なん や......`** (`#307–308`, `21:17.886–21:22.123`; low-SNR under choral vocals, consistent with ABEMA's Kansai `なん や`, verified as non-divergence with low-SNR caveat). Seeing Lisa abduct Lara, Luka sheds all soft youth Kansai cadence into raw plain masculine imperatives: **`おい！`** (`#309`, `21:25.927`), uncaptioned ragged panting (`21:27.5–21:28.8` `WAV`), and a full-throat belt **`おい……！待て！`** (`#310`, `21:34.336`, RMS **`-23.90 dBFS`** — the highest speech-passage RMS measured in the episode!).

### 2.12 ED (`21:40–23:28`) & Post-ED Coda (`23:28–23:58`, `#311–320`, `CAV` + `WAV` `wav10` + `FRM` `still_05`–`still_06`)
- **Luka's Frantic Phone Call (`23:29–23:39`, `#311–313`, `WAV` `wav10` + `FRM` `still_05_phone_23m30s.png`)**:
  - Mari's phone buzzes (`着信 ルカ`, `still_05`) over her startled waking breaths (`うっ……はぁ……はっ`, `23:29.5–23:32.0` `WAV`).
  - **`UNCAPTIONED_DIEGETIC_SPEECH` / `SUBTITLE_DIVERGENCE_SUSPECTED` (`23:32.2–23:34.2` MKV, `WAV` `wav10`)**: Through unmistakable low-level telephone bandpass EQ (`RMS -51.84 dBFS`, 80–300 Hz `17.1%`, 300–3400 Hz `72.6%`, 3.4–12 kHz `1.2%`), **two full seconds of Luka's speech before `#311` are completely omitted by ABEMA SRT**: **`大津さん……！ララが……ララが……`**, seamlessly running into `#311` (`誰かに……連れ去られて……！`) and `#312` (**`今 膳所城のとこにいんねんけど`** — local Otsu toponym *Zeze-jō* + Kansai `いんねんけど`). Linguistically, Luka preserves formal surname address **`大津さん`** even in sheer panic!
  - Mari cuts across `#312` with horrified, close-mic breathless **`ララ……`** (`#313`, `23:37.459`, RMS `-27.93 dBFS`, >3.4 kHz `10.0%` breath air) and a sharp startled gasp (`はっ！`).
- **Underwater Exchange: Umihebi & Grace (`23:39–23:47`, `#314–317`, `WAV` `wav10`)**:
  - Under low-pass aquatic rumble, **Umihebi** addresses Grace in deep, gravely deferential honorific keigo (`#314–315`: **`グレイスさま…… / その 御身体では……！`**, using `-sama` + honorific prefix `御` + unfinished deferential clause `では……`).
  - **Grace** responds with audibly hoarse, physically strained breathiness on `#316` (**`……ウダウダ言わずっ……`**, contrasting dramatically with her earlier effortless composure), then forces her remaining strength into a roaring plain imperative **`手を 貸せっ!!`** (`#317`, `23:45.166`, composite RMS `-25.70 dBFS`).
- **Final Boat / Lake Urgency (`23:48–23:56`, `#318–320`, `WAV` `wav10` + `FRM` `still_06_posted_23m48s.png`, `GENUINELY_OPEN`)**:
  - **Verbatim cues (`TXT`)**: `#318` (`23:48.536`) **`コータ……急いで!`**; `#319` (`23:51.206`) **`魔女は きっと……`**; `#320` (`23:53.808`) **`沖島へ 向かう……！`** (naming *Okishima*, Lake Biwa's inhabited island in Omihachiman, Shiga).
  - **Acoustic & Visual Evidence (`WAV` + `FRM`)**: A tense, breathless young female voice speaks at full vocal level (`#318` `-28.43 dBFS` over motorboat engine hum; `#319` `-31.34 dBFS` over wind/water rush; `#320` `-29.24 dBFS` clean shouted projection, with `90.6%` energy in 300–3400 Hz matching shouted female vocal concentration, cf. Lara `#293` `93.7%` — NOT faint earpiece bleed like Luka's `-51.84 dBFS` call). Meanwhile, `still_06_posted_23m48s.png` (`23:48.5` MKV) shows a **black-masked young man with dark hair and a pale right-side bang streak** inside a boat cabin holding a smartphone to his right ear during `#318`.
  - **Speaker Attribution (`GENUINELY_OPEN` — Competing Hypotheses)**:
    - *Hypothesis A (Lisa addressing a confederate / Kōta)*: Supported by E09's strict lexical distribution — **Lisa** and **Shōya** are the only characters in E09 who refer to Grace as bare **`魔女`** (`#203`, `#247`), whereas Lara uses `魔女さま` and Mari never uses `魔女` in E09; the speaker also uses bare given name **`コータ`** rather than Mari's established familial **`お兄`** (`#135`), and clean standard Japanese. However, `still_06` shows a black-masked youth visually echoing Shōya's mask/hair holding the phone during `コータ……急いで!`, leaving open within E09 alone whether the masked figure in the boat is Kōta or whether montage cross-cuts callers.
    - *Hypothesis B (Mari urgently calling her brother Kōta)*: Supported by immediate narrative continuity from `23:32–23:38` (Mari just learned of Lara's abduction at Zeze Castle and urgently needs Lake Biwa transport) and frantic breathless delivery; under this reading, Mari temporarily shifts from domestic `お兄` to `コータ` and uses `魔女` in crisis (with `急いで` / `沖島へ向かう` requiring no obligatory Kansai slots). However, this requires either that the masked figure in `still_06` is Kōta or that audio/video cross-cut across separate boats.
    - *Epistemic Verdict*: Marked **`GENUINELY_OPEN`** within blind E09 scope rather than over-resolved.

---

## 3. Shiga/Kansai Dialect, Register & Lexical Motif Inventory

### 3.1 Verified Regional Dialect Matrix (Shiga / Kansai Features in E09)
| Linguistic Feature | Primary E09 Examples (`TXT` / `WAV` / `FRM`) | Speakers | Pragmatic / Social Role |
|---|---|---|---|
| **U-onbin verb & adjective inflection** | `買うて くるわ` (`#085`), `買うてきたんー?` (`#105`), `付き合うてんの？` (`#090`, `#128` — audibly **`つきおうてんの`** `WAV`), `クチが悪うなる` (`#220`) | Luka, Leo, Ema, Mari | Deepest regional phonological layer; alien to Lara (`#091` `つきおう......?`) |
| **Shiga/Kansai `-toru / -doru` aspectual** | `休んどったのに` (`#055`), `待っとったら` (`#101`), `酔っとんな` (`#145`), `続けとったらよかってん` (`#262`) | Luka, Leo, Mari, Ema | Local Shiga/western-Kansai naturalness across three generations |
| **Kansai `-hen / -hin` negation** | `できひんもん!` (`04:12` `WAV` uncaptioned), `聞いてられへん` (`#063`), `そんなわけ あらへん` (`#138`), `進みはじめへん` (`#141`), `見せられへん` (`#163`), `見えへんくなる` (`#167`), `進めへん` (`#175`), `愛してくれへん` (`#265`) | Luka, Mari, Ema, Makoto, Kōta | Everyday emotional grounding; notably vanishes in Lara's & Lisa's standard Japanese |
| **Negative conditional `-na` & deontic `-(n)to akan`** | `面倒見なあかんで` (`#081`), `確かめな……進みはじめへん` (`#141`), `整えんとあかんし` (`#216`), `進めんとあかん` (`#280`) | Leo, Makoto, Mari, Luka | Advice/obligation frame — weaponized inadvertently when Luka echoes Mari (`#280`) |
| **Kansai copula, finals & connectives** | `〜ねん` (`#001`, `#095`, `#195`, `#215`, `#267`, `#312`), `せやんな` / `せや` (`#006`, `#096`, `#148`), `〜やで` (`#077`, `#102`, `#156`, `#177`, `#214`, `#235`, `#266`), `〜てん` (`#172`, `#262`), `ほんで` (`#158`), `焦げてまうで` (`#114`), `ちゃう` (`#049`, `#071`, `#189`, `#267`), `どしたん` (`#298`, `#302` `WAV`), `聞くん` / `酔わん？` (`still_01` `FRM`) | Mari, Luka, Leo, Ema, Makoto, Kōta, Himeka (selective) | Warm local intimacy; systematically shed by Luka under severe emotional overwhelm (`#272`, `#285`, `#309–310`) |
| **Local Shiga toponyms** | **`膳所城`** (Zeze Castle, Otsu — `#312`), **`沖島`** (Okishima, Lake Biwa — `#320`) | Luka, `#320` speaker | Anchors crisis geography directly in Otsu / Lake Biwa |

### 3.2 Lexical Transmission & Semantic Drift Chains Across E09
1. **`本当の愛` ("true love")**: Introduced as Himeka's romantic trope (`#016`) and Grace's acquisitive challenge (`#031` `手に入れられるのか?`) -> Lara asks if dating is required to acquire it (`#137`) -> Makoto reframes it as **`愛の形`** (`#141`, confirming mutual feelings) -> Lara literalizes `愛の形` into a transactional exchange (`#230–233` `あげて / 返してくれたら / 手に入れられる`) -> explodes on the bridge (`#293` `本当の愛が……手に入らない！！`) -> shattered into Luka's uncomprehending **`本当の愛って...... / なに......？`** (`#299–300`).
2. **`ちょっとずつ` ("little by little")**: Mari gently defends Lara's pace to Luka at the riverbank (`#175` `ララは ちょっとずつしか進めへんから……`) -> Luka internalizes it as a duty to protect Lara (`#280` `ちょっとずつ進めんとあかんっていうか……!!`) -> Lara hears it as a death sentence (`#281` `……ちょっとずつ……？`, `#291` `ゆっくりじゃ……形にできない……`).
3. **`ずっとそのまま` ("staying the same forever")**: Leo's casual playground nudge (`#101–102` `ララちゃんが待っとったら…… / 多分 ずっと そのままやで`) -> Lara's bus fixation (`#109–110`) -> Lara's lakeside trigger (`#196`), propelling her rushed confession.
4. **`王子` vs. `央士（おうじ）`**: Himeka (`#015`) and Grace (`#032`) invoke fairy-tale `王子(様)`; Lara rejects the label for Luka (`#044`, `#057`), then hilariously literalizes `おうじ` into a classmate's proper name **`央士さん！？`** (`#188`) during Himeka's confession.

---

## 4. Character-by-Character Linguistic & Vocal Profiles (All 12 ED-Credited Characters)

1. **ララ (Lara — 菱川花菜)**: Pure storybook/polite-feminine standard Japanese (`〜わ`, `〜わよ`, `〜の`, `〜のよ`, `〜かしら`), zero Kansai-ben; confused by regional forms (`よわん？` `still_01`, `つきおう......?` `#091`). Vocal baseline is clear, gentle, lyrical, and candid. **Crucial register rule**: whenever gravity, dread, or panic overtakes her, she strips away feminine sentence-final particles completely (`#070` `ちがう`, `#201` `すすまなきゃ……`, `#227` `伝えようと思う`, `#271` `恋人になりたい`, `#293` `手に入らない！！`), switching to solemn `あなた` for her confession (`#269–271`). Measured dynamic span on the bridge reaches `+13.78 dB` (`-38.65 dBFS` monotone `#282` -> `-24.87 dBFS` sob-scream `#293`).
2. **茉里 (Mari — 川石奈奈)**: Grounded, understated Shiga/Kansai-ben (`あんた`, `あんたら`, `〜やで`, `〜へん`, `〜てん`, `悪うなる`, `酔っとんな`, `お兄`). Uses dry deadpan timing (`しらんしらん……` `#008`, `酔っとんな` `#145`, `……何それ` `#239`) to anchor melodrama. Speaks warmly and practically at `-28.96 dBFS` riverbank baseline (`#176`), but drops `5.40 dB` to a low, tight, hushed `-34.36 dBFS` in the dark bedroom (`#235` `うまくいくで……絶対`), marked by long silent latencies (`6.373 s` before `#228`) and an unfinished noun phrase (`#182` `大事な……`).
3. **グレイス (Grace — 深見梨加)**: Imperious, formal/archaic plain register (`偽物だ……`, `分からんな`, `うるさいぞ`, `できんのか`, `さらば だ……`, `手を 貸せっ!!`). Uses `お前たち` / `お前` for Mari and Lara, zero dialect. Vocal arc spans four distinct modes: crisp derision (`#021` `フン……`), gruff domestic irritation (`#221–225`), solemn philosophical resonance (`#236–238` `二度生まれる` + softened warm `#244` `フン……` + reverberant farewell `#305–306` `さらば だ…… / ま……り……`), and physically spent, hoarse strain bursting into raw command underwater (`#316–317`).
4. **ルカ (Luka — 村瀬 歩)**: Expressive youth Shiga/Kansai-ben (`〜ねん`, `せやんな`, `買うてくるわ`, `休んどったのに`, `見えへんくなる`, `進めんとあかん`, `どしたん`, `膳所城のとこにいんねんけど`). Sharp interlocutor differentiation: playful/bickering `お前` with Leo (`#104`), intimate first-name `ララ` with Lara, consistent formal surname **`大津さん`** with Mari even in panicked crisis (`#179–180`, uncaptioned `23:32` `WAV`). **Crucial register rule**: drops Kansai-ben into plain standard Japanese when overwhelmed (`#272` `うれしい……俺も そうなりたい`), cornered (`#285` `ゆっくり進んでいきたいし……`), or yelling in desperate crisis (`#309–310` `おい！ / おい……！待て！`, `-23.90 dBFS`).
5. **リサ (Lisa — 津田美波)**: Cold, quiet, taut standard Japanese (`#203` `魔女さえ……いなくなれば……`, `#248–249` `彼女はもう……人魚でも 人でもなく……`), with slow elliptical pacing and zero regional markers. Consistently calls Grace bare **`魔女`**. (See `GENUINELY_OPEN` attribution for `#318–320`.)
6. **コータ (Kōta — 山本和臣)**: Energetic, comic young-adult Kansai-ben (`何ちゅう話題……！`, `モテるんやろ`, `愛してくれへん`, `そういうんちゃうねんなー……`, uncaptioned `また落ちたん？`). Animated, reactive vocal cadence functioning as domestic comic pressure-release.
7. **祥弥 (Shōya — 大野智敬)**: Extreme **vertical register split** between interlocutors/contexts: smooth, deferential formal keigo to Lisa in the lab (`#246–247` `抽出したものです / 魔女のものかと`) versus blunt, harsh plain masculine commands in field combat (`#303–304` `急げ! / クソッ`).
8. **誠 (Makoto — 真殿光昭)**: Warm, unhurried patriarchal Shiga/Kansai-ben (`何やっけ`, `おかん向きの話やな`, `牧師やからな`, `愛の形を確かめな……進みはじめへんもんや`, `頼むわ`). Low, genial vocal warmth; provides the episode's central metaphor (`愛の形`).
9. **江万 (Ema — 住友七絵)**: Mature, authoritative yet affectionate Shiga/Kansai-ben (`焦げてまうで!`, u-onbin `つきおうてんの`, `そんなわけ あらへん`, `もうええ ええ`, `あたしの点けるわ 待ってや……`, `続けとったらよかってん`, `あんた次第やわ`, `愛してるで`). Crisp, grounded matriarchal delivery uniting pastor (`牧師`) and grandmother (`おばあちゃん`).
10. **レオ (Leo — 伊藤彩沙)**: Boyish first-person **`ボク`** combined with surprisingly savvy, brisk Shiga/Kansai-ben (`邪魔しに来たで`, `見なあかんで`, `子供ちゃうねんから ごまかさんでええで`, `ビビりやからなー`, `待っとったら……ずっとそのままやで`). Confident, teasingly adult-like rhythm.
11. **ひめか (Himeka — 倉丸莉子)**: Clean **four-phase standard ↔ Kansai code-switcher** (`#014–016`, `#183–195`): bright standard Japanese for enthusiastic advice and sincere reflection (`嬉しかったね` `#190` `WAV`), snapping into natural Kansai-ben only when flustered (`ちゃうちゃう……ちゃうけど……` `#189`) or leaning in for shy intimate secrets (`実はな... / もう 付き合ってんねん` `#194–195`).
12. **ウミヘビ (Umihebi — 勝 杏里)**: Deep, resonant, gravely deferential male honorific keigo (`#314–315` `グレイスさま…… / その 御身体では……！`) through underwater acoustic filtering; cuts off mid-clause out of reverent concern.

---

## 5. Pragmatic Meaning vs. Literal Wording & Competing Interpretations

### 5.1 Withheld Words, Ellipses & Silence as Pragmatic Action
- **Mari's Cut-Off Noun Phrase (`#181–182`, `11:22–11:26`, `WAV` `wav05`, `GENUINELY_OPEN`)**: Asked by Luka what kind of girl Lara is, Mari says `あほで おもろい奴 で…… / 大事な……` and stops before supplying a head noun (`友達`? `家族`? `人`?). *Competing readings (`INT`)*: (a) Mari guards an unspoken depth of attachment to Lara (romantic, familial, or existential) that she cannot neatly categorize in front of Luka; (b) Mari deliberately leaves the sentence open out of shy Kansai reticence after already teasingly calling Lara `あほで おもろい奴`, avoiding sentimental awkwardness.
- **Mari's Lights-Out Latency & Hushed Reassurance (`#227–235`, `13:58–14:36`, `WAV` `wav07`, `GENUINELY_OPEN`)**: Mari waits **`6.373 s`** before whispering low `うん...` (`#228`), then drops `5.40 dB` below baseline to murmur `うまくいくで……絶対` (`#235`, `-34.36 dBFS`). *Competing readings (`INT`)*: (a) Wholehearted, solemn nighttime support hushed strictly out of bedroom quietness and concern over Lara's grave tone (and/or awareness of Grace's weakened state); (b) Self-suppressed wistfulness or emotional ache as Mari encourages Lara toward Luka while withholding her own feelings (`大事な……` echoing from `#182`). Acoustic evidence alone cannot adjudicate between (a) and (b); both remain live.
- **Lara's Transactional Misalignment on the Bridge (`#271–296`, `17:25–19:30`, `WAV` `wav08`, `INT`)**: Literally, Lara declares `わたし……あなたと 恋人になりたい` (`#271`), which Luka hears as an ordinary mutual romantic beginning (`#272` `うれしい……俺も そうなりたい`). Pragmatically, Lara is testing an existential survival condition (`#230–233`, `#290–293`), which is why her `……それだけ?` (`#273`) and `本当の愛が……手に入らない！！` (`#293`) sound horrifyingly instrumental to Luka (`#299–300` `本当の愛って...... / なに......？`). The tragedy unfolds precisely through **shared words carrying incompatible pragmatic frames**.
- **Grace's Identical `フン……` & Reverberant `ま……り……` (`#021` vs. `#244`; `#305–306`, `WAV` `wav07`/`wav09`, `INT`)**: On paper, `#021` and `#244` are the identical katakana string `フン……`, yet `wav07` proves `#244` is softened, lower, and warmer in response to Lara's tearful gratitude (`#243`). Similarly, Grace's `さらば だ…… / ま……り……` (`#305–306`) pairs archaic finality with a hushed personal naming of Mari alone — open to competing readings as (a) a final farewell expecting death in her weakened state (`#315`), or (b) an austere acknowledgement of the domestic bond Mari built with her (`#210–220`) as she resumes her monstrous witch form.

---

## 6. Systematic Audible Speech vs. Untouched ABEMA Japanese CC SRT Audit

Every suspected wording discrepancy, stutter omission/insertion, or uncaptioned audible diegetic line verified directly against lossless WAV (`WAV`) is logged below without silently overriding the primary ABEMA SRT witness (`TXT`).

### 6.1 Suspected Caption Divergences (`SUBTITLE_DIVERGENCE_SUSPECTED`)
| Calibrated MKV Time | ABEMA Cue # | Lossless Witness | Exact ABEMA CC Text (`TXT`) | Audited Audible Japanese (`WAV`) | Tag & Linguistic/Pragmatic Impact |
|---|---:|---|---|---|---|
| `00:14.489–00:16.458` | `#001` | `wav01` | `……き 今日は調子悪いねん!` | `今日は 調子悪いねん!` (clean onset at `00:14.863`, no audible `き` stutter) | `SUBTITLE_DIVERGENCE_SUSPECTED` (`WAV`) — ABEMA introduces a leading consonant stutter absent from the final mix (explaining `+0.374 s` onset gap vs. `#002`'s `+0.194 s`). |
| `00:25.567–00:28.970` | `#006` | `wav01` | `せ せやんな！機械がおかしいんかな……` | `な、あ、せ、せやんな！機械がおかしいんかな……` | `SUBTITLE_DIVERGENCE_SUSPECTED` (`WAV`) — ABEMA truncates Luka's longer four-beat flustered stutter chain (`な、あ、せ、せやんな！`). |
| `04:33.682–04:35.150` | `#050–051` | `wav02` | `#50 キャッ` / `#51 あっ` | Lara: gulp `んっ、んぐっ` -> squawk `んぎゃあぁっ！` / Luka: `うわっ！` (`おわっ！`) | `SUBTITLE_DIVERGENCE_SUSPECTED` (`WAV`) — ABEMA normalizes raw comic vocal breaking into polite stock interjections. |
| `10:47.489–10:48.790` | `#171` | `wav05` | `え......?` | `ん？` (closed-mouth nasal rising hum, no open `え` vowel) | `SUBTITLE_DIVERGENCE_SUSPECTED` (`WAV`) — Subtler, more guarded/reflective reaction than open-vowel surprise `え？`. |
| `11:45.680–11:47.215` | `#190` | `wav06` | `嬉しかったで……` | `嬉しかったね……` (clear alveolar nasal `ね`, NOT Kansai `で`) | `SUBTITLE_DIVERGENCE_SUSPECTED` (`WAV`) — **High dialect impact**: ABEMA mis-transcribes Himeka's clean standard return (`ね`) as Kansai (`で`), obscuring her precise 4-phase code-switching architecture. |
| `18:20.775–18:23.078` | `#276` | `wav08` | `イヤ ごめんっ!` | `あ、いや……ごめん！` | `SUBTITLE_DIVERGENCE_SUSPECTED` (`WAV`) — ABEMA drops the startled initial `あ、` and brief hesitation beat before `ごめん！`. |
| `19:34.416–19:37.385` | `#298` | `wav08` | `一体......どしたん ララ......` | `い、一体……どしたん、ララ……` | `SUBTITLE_DIVERGENCE_SUSPECTED` (`WAV`) — ABEMA accurately preserves contracted Kansai `どしたん` here, but omits Luka's terrified initial stutter `い、`. |
| `20:27.402–20:28.703` | `#302` | `wav09` | `……どうしたん……?` | `どしたん？` (short contracted Kansai `どしたん`, matching `#298`) | `SUBTITLE_DIVERGENCE_SUSPECTED` (`WAV`) — ABEMA standardizes the vowel length (`どうしたん`) contrary to Luka's clipped contracted articulation. |
| `20:58.533–21:00.235` | `#306` | `wav09` | `ま……り……` | `マリ……` (continuous breathy lengthened articulation, not broken into two glottalized syllables) | `SUBTITLE_DIVERGENCE_SUSPECTED` (`WAV`) — Minor prosodic orthographic divergence; continuous resonant breath rather than staggered pause between `ま` and `り`. |
| `23:32.200–23:35.957` | Pre-`#311` -> `#311` | `wav10` | `#311 誰かに……連れ去られて……！` | `大津さん……！ララが……ララが……誰かに連れ去られて……！` | `SUBTITLE_DIVERGENCE_SUSPECTED` / `UNCAPTIONED_DIEGETIC_SPEECH` (`WAV`) — **Major omission**: 2.0 s opening of Luka's phone call dropped by ABEMA, erasing his panic-preserved formal address **`大津さん`** and double stutter **`ララが……ララが`**. |

*(Verified Non-Divergence / Low-SNR Check: Cues `#307–308` at `21:17.886–21:22.123` [`な…… / なん や......`] sit under dense choral vocals in `wav09`, but soft nasal `なんや` is consistent with ABEMA's witness — not flagged as divergence. Similarly, `#128` `付き合うてんの?` is standard orthographic representation for Ema's audible Kansai u-onbin `つきおうてんの`.)*

### 6.2 Uncaptioned Diegetic Speech, Vocalizations & Songs (`UNCAPTIONED_DIEGETIC_SPEECH`)
| Calibrated MKV Time | Context / Adjacent Cues | Witness | Audible Content | Linguistic / Dramatic Function |
|---|---|---|---|---|
| `00:08–00:13`, `00:29–00:31`, `00:43–00:46` | Karaoke room (`#001–011`) | `CAV` / `wav01` | Lara `ん？`; Luka `うっ、うっ`; Lara `あっ`; Mari straw sip + `ふぅっ`; dusk breaths/giggle `はぁっ`/`ふふっ` | Establishes comic rhythm and Mari's deadpan timing before `しらんしらん……`. |
| `04:04–04:14` | Atelier painting (under `#042–045`) | `wav02` | Luka `俺はララのために……` -> Lara `もっと明るい色を使ったらどう？` -> Luka `そ、そ……（そんなんじゃ）……表現できひんもん！` | `UNCAPTIONED_DIEGETIC_SPEECH` — Full background Kansai bickering proving Luka's boyish sincerity beneath Lara's voiceover. |
| `04:38–04:39`, `04:55–04:57` | Drink gag / Bridge dusk | `wav02` / `wav03` | Lara cough/gasp; dual startled breaths after synchronized `綺麗` | Physical comic aftermath; shared wonder cue. |
| `05:20–05:32` | Bridge railing (under `#059–061`) | `wav03` | Lara `……びっくりした` -> Luka `……味は？` -> Lara `……そうね……あれ、何が入ってるの？` | `UNCAPTIONED_DIEGETIC_SPEECH` — Mundane drink banter ironically underpinning Lara's lyrical interior monologue. |
| `05:35–05:36` | Balcony (`#062 -> #063`) | `wav03` | Lara questioning `ん？` | Reacts directly to Mari's flat `フーン`. |
| `08:13–08:16`, `08:42–08:44`, `09:10.5` | Otsu dinner (`#115–142`) | `wav04` | Lara startled gasps; family `おおー!`; Kōta rapid sputter `あ、あ、あ、あ`; Makoto warm exhale | Household liveliness and comedic momentum. |
| `09:27.5` | Blackout overlap (`#151 -> #152`) | `wav04` | Kōta **`また落ちたん？`** (plus leading `あー、` before `#154` `スマホスマホ……`) | `UNCAPTIONED_DIEGETIC_SPEECH` — Grounds the household outage as a recurring domestic quirk. |
| `10:01.8–11:16.2` | Riverbank (`#158–180`) | `wav05` | Luka `ん……`, tight inhales (`10:17`, `10:21.5`), shaky exhale (`10:32.5`), wry nasal laugh `ふっ`/`はっ` (`10:36.5`), moved gasp `あ……` (`11:10.5`); Mari soft rising **`ん？`** (`11:16.2`) | Reveals Luka's guarded vulnerability and Mari's attentive turn-taking between `#179` and `#180`. |
| `11:41.9`, `12:01.8` | Cafe (`#187–195`) | `wav06` | Lara gasp `はっ` (before `央士さん！？`); soft `んっ` | Sets up the `王子`/`央士` comedic beat. |
| `13:48.5–15:00.8` | Lights-out bedroom (`#223–240`) | `wav07` | Mari stifled snicker `ふっ` (`13:48.5`), quiet inhales (`14:06.5`, `14:28`); splash + exhale (`14:37–14:39.5`); startled breath `はっ` (`14:43.2`); Lara wet sniffle (`14:59–15:00.8`) | Signals emotional tension behind silent pauses and triggers Lara's tearful breakthrough. |
| `18:42.5`, `19:00–19:02`, `19:31.5` | Bridge breakdown (`#281–297`) | `wav08` | Lara shaky exhale `はぁ……`; Luka strained breath; Luka tense grunt | Punctuates escalation from hollow shock to panic and recoil. |
| `19:42–21:40` | Bridge climax (`#301–310`) | `wav09` | Uncaptioned ethereal soprano/choral insert song; Lara shove gasp `はっ！` & Luka `えっ！？` (`20:28.8–20:30.0`); impact grunts (`20:34.8`, `20:45.0`); awe gasps (`20:48.5–20:55.5`); Luka panting (`21:10–21:14`, `21:27–21:28`) | Physical combat, supernatural awe, and desperate pursuit audio architecture unrepresented in SRT. |
| `23:29.5–23:32.0`, `23:38.5` | Post-ED waking (`#311–313`) | `wav10` | Mari waking gasps `うっ……はぁ……はっ`; sharp gasp `はっ！` after `#313` `ララ……` | Establishes sudden nightmare-to-reality jolt opening the coda. |

*(Non-diegetic OP [`01:28–02:58`] and ED [`21:40–23:28`] theme-song lyrics are likewise uncaptioned in the ABEMA CC SRT, consistent with broadcast convention.)*
