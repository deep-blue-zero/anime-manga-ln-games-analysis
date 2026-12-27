---
artifact_id: SYL_AV_E06_SPEC_B_LANGUAGE
series: sayonara-lara
run_id: SYL-GEMINI-NEON
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Sayonara Lara (`さよならララ`) — Episode 06 (`第6話 わたしを照らす光`)
## Independent Specialist B Audit: Japanese Language & Vocal Performance (`av-specialist-language`)

- **Audit Role:** Independent Blind Specialist B — Japanese Language & Vocal Performance (`av-specialist-language`)
- **Episode:** Episode 06 — `第6話 わたしを照らす光` (Calibrated MKV duration: `24:00.032` / `1440.032 s`; `44100 Hz`, 2 ch PCM)
- **Blind Isolation Status:** `blind_order_achieved: true` — Strictly isolated to Episode 06 primary media, Episode 06 subtitle witnesses, and E06-derived lossless PCM WAVs / GPU-decoded `1080p` stills. No canonical repository files, E01–E05/E07–E12 audits, or sibling E06 drafts were consulted.
- **Direct Audiovisual & Audio Perception Verification:**
  - Directly auditioned all 4 continuous full-episode AV segments (`00:00`–`24:01`) via `read_file`: `E06_seg1_00m00s_06m10s.mp4`, `E06_seg2_06m00s_12m10s.mp4`, `E06_seg3_12m00s_18m10s.mp4`, `E06_seg4_18m00s_24m01s.mp4`.
  - Directly auditioned 18 targeted lossless PCM WAV extracts (`specB_wav01`–`specB_wav18`, extracted `-vn -acodec pcm_s16le` from the read-only MKV) via `read_file` covering every contested overlap, acoustic filter, vocal shift, whisper, scream, uncaptioned speech bed, and dual-speaker handoff.
  - Directly inspected 34 GPU-decoded (`-hwaccel cuda`) `1080p` PNG diagnostic stills (`specB_01`–`specB_34`) via `read_file` covering speaker lip-sync, character blocking, on-screen Japanese documents/signs, and the verbatim ED cast card (`specB_22_21m21s_ed_cast.png`).
  - Deterministic cue-gap RMS/silence measurements computed from full-episode lossless PCM (`e06_full.wav`) via Python (`audit_e06.py`).
- **Primary Witnesses & Clock Convention:**
  - **Primary Japanese Text Witness:** Untouched ABEMA JP CC SRT (`さよならララ.S01E06.わたしを照らす光.WEBRip.ABEMA.ja[cc].srt`, `279` cues). All quoted Japanese dialogue is preserved **character-for-character verbatim** from this file; suspected discrepancies are flagged as `SUBTITLE_DIVERGENCE_SUSPECTED` without silently editing the primary text layer.
  - **Secondary Bundle Witness:** `SL_ep06_screenshots/dialogue_index.csv` (`279` rows, MKV-aligned clock) and MKV embedded English ASS (`263` Dialogue events).
  - **Calibrated Episode Clock:** All primary timestamps (`MM:SS.xx`) follow the calibrated **MKV / CSV clock**. Where ABEMA SRT timing is relevant (especially divergence entries), the exact ABEMA timestamp (`≈ MKV + 122 ms`) is also stated.
- **Methodological Guardrails:** Emotional impressions are never treated as acoustic measurements; no F0 or unmeasured millisecond durations are guessed; voice actors are never identified by ear (all cast attributions derive strictly from the verbatim `1080p` E06 ED cast card); within-character vocal shifts are benchmarked against within-character baselines and paired with explicit alternative explanations.

---

## 1. Programmatic Witness Audit (Untouched ABEMA JP CC SRT vs. `dialogue_index.csv` & MKV EN ASS)

### 1.1 Structural Counts, Text Diffs & Clock Offset Calibration

| Metric | Value | Notes |
|---|---:|---|
| Untouched ABEMA JP CC SRT cues | `279` | Primary verbatim Japanese text witness |
| `dialogue_index.csv` rows | `279` | 1:1 cue index match (`1`–`279`) |
| MKV EN ASS Dialogue events | `263` | Includes `31` `SIGN` events and `3` `Credits` events |
| Raw text diffs (ABEMA SRT vs. CSV `text`) | `3` | Multiline `\n` flattened to single space in Cues `143`, `153`, `234` |
| Normalized text diffs (`\n` → space) | `0` | CSV `text` preserves untouched ABEMA SRT text identically |
| Start clock offset (`ABEMA − CSV`, ms) | `+122.43 ms` mean | Median `+122.00 ms`, min `+118.00 ms`, max `+127.00 ms`, stdev `2.85 ms` |
| End clock offset (`ABEMA − CSV`, ms) | `+121.81 ms` mean | Median `+122.00 ms`, min `+113.00 ms`, max `+131.00 ms`, stdev `4.34 ms` |
| Offset outliers (`> 10 ms` from `+120 ms`) | `6` cues | Cues `55` (`+127/+130 ms`), `109` (`+127/+131 ms`), `143` (`+127/+131 ms`), `249` (`+126/+130 ms`), `250` (`+127/+130 ms`), `254` (`+127/+130 ms`) |
| CSV `speaker` column populated | `0 / 279` (`0%`) | 100% blank; bundle relies exclusively on EN-derived `paired_speaker` |
| CSV `paired_speaker == "SIGN"` overwrites | `11` cues | Spoken dialogue overwritten by concurrent on-screen title/sign cards |
| CSV `paired_speaker` blank (`<BLANK>`) | `28` cues | Vocalizations, cries, gasps, crowd cheers, and Luka's sole line (`Cue 279`) |
| Overlapping cue pairs in ABEMA SRT | `10` pairs | `02:03–02:09` (TV/living room), `07:22–07:28` & `08:19–08:40` (circus), `11:08–11:10` (cliffside) |

### 1.2 Complete `SIGN`-Overwrite Audit (`11` Cues in `dialogue_index.csv`)

When on-screen date cards, documents, or captions overlap spoken Japanese lines in the MKV EN ASS track, the automated pairing script overwrote `paired_speaker` with `SIGN` and replaced `paired_text` with the sign translation:

| Cue | MKV Clock | Verbatim ABEMA JP Text | CSV `paired_speaker` / `paired_text` | Verified Actual Speaker (AV + PCM + Visual) |
|---:|---|---|---|---|
| `6` | `01:59.40` | `今日午後6時頃 滋賀県大津市近江大橋で……` | `SIGN` / `Breaking News` | **キャスター (Newscaster)** (TV-filtered; `specB_wav02`) |
| `47` | `03:52.41` | `ふぅーん` | `SIGN` / `1783 A.D.` | **Older blue-haired mermaid sister** (EN ASS: `ROSA` `[EN-META]`; `specB_04`, `specB_wav05`) |
| `48` | `03:53.64` | `私 嬉しくて……` | `SIGN` / `1783 A.D.` | **Young red-haired mermaid sister** (EN ASS: `YOUNG LUNA` `[EN-META]`; `specB_05`, `specB_wav05`) |
| `72` | `05:05.32` | `ララ こそが……特別な プリンセスだったのだ……` | `SIGN` / `1793 A.D.` | **ローワン (Rowan)** (EN ASS `ASS#079–080`; `E06_seg1`) |
| `197` | `14:15.07` | `......コータ......` | `SIGN` / `Name: Kota Minase...` | **コータ (Kota)** (reading his own newly bestowed name softly; `specB_15`, EN ASS `ASS#183`) |
| `204` | `14:38.59` | `何だってやるわ……` | `SIGN` / `Kyoto Daily News` | **リサ (Lisa)** (voiceover closing Cue `203` over newspaper; `specB_16`, EN ASS `ASS#189`) |
| `214` | `15:22.10` | `人間の知の体系は 人魚の世界のそれとは違う` | `SIGN` / `Medical Research Facility: Otsu Branch` | **リサ (Lisa)** (flashback voiceover; EN ASS `ASS#202`) |
| `231` | `16:18.52` | `彼が一生をかけてつくった` | `SIGN` / `Horikoshi Family Grave` | **コータ (Kota)** (`specB_wav14`, EN ASS `ASS#218`) |
| `232` | `16:20.82` | `この似ても似つかないニセモノ……` | `SIGN` / `Horikoshi Family Grave` | **コータ (Kota)** (`specB_wav14`, EN ASS `ASS#219`) |
| `238` | `17:13.38` | `もうすぐ` | `SIGN` / `2026 A.D.` | **コータ (Kota)** (EN ASS `ASS#232`; `E06_seg3`) |
| `239` | `17:14.38` | `琵琶湖の湖底調査がおわります` | `SIGN` / `2026 A.D.` | **コータ (Kota)** (EN ASS `ASS#232`; `E06_seg3`) |

### 1.3 Verified Wrong-Speaker Swaps & Boundary Errors in `dialogue_index.csv` (`10` Cues)

Direct lossless PCM audition (`specB_wav02`–`specB_wav18`) combined with `1080p` lip-sync inspection confirmed **10 substantive speaker-attribution errors** in `dialogue_index.csv` (beyond `SIGN` overwrites and `<BLANK>` omissions):

| Cue(s) | MKV Clock | Verbatim ABEMA JP Text | CSV `paired_speaker` | Verified Actual Speaker(s) | Primary Evidence & Mechanical Cause of Error |
|---:|---|---|---|---|---|
| `8` | `02:03.13` | `なんやこれ` | `NEWSCASTER` | **誠 (Makoto)** | `specB_wav02`, `specB_01` (`02:04`). Dry room-mic Kansai male voice overlapping TV broadcast Cue `7`. EN ASS had `MAKOTO` (`Overlap Top`), but CSV paired to longer overlapping Cue `7` (`NEWSCASTER`). |
| `9` | `02:04.87` | `じゃあ橋使われへんのか?` | `NEWSCASTER` | **誠 (Makoto)** | `specB_wav02`, `specB_01`. Continuation of Makoto's Kansai reaction while TV newscaster finishes Cue `7`. |
| `11` | `02:07.44` | `現場では……` | `EMA` | **キャスター (Newscaster)** | `specB_wav02`, `specB_02` (`02:07`). TV bandpass-filtered female broadcast voice overlapping Ema's dry room-mic Cue `10` (`怖いなぁ……`). |
| `56` | `04:20.04` | `え？` | `YOUNG LARA` | **幼少期リサ (Young Lisa)** | `specB_wav06`, `specB_06` (`04:20`). Audibly a closed-nasal rising **`ん？`** from Young Lisa reacting to Young Lara's Cue `55` (`リサは あの子のこと すごくすきだよね`), before Young Lara explains in Cue `57`. EN ASS skipped the backchannel; CSV inherited adjacent `YOUNG LARA`. |
| `69` | `04:56.47` | `ふふふ` | `YOUNG LARA` | **幼少期リサ (Young Lisa)** | `specB_wav06`, `specB_07` (`04:56`). Soft warm chuckle matching Young Lisa's vocal timbre (and smiling face in `specB_07`) responding to Young Lara's Cue `68` (`リサの言う通りね`). EN ASS omitted the laugh; CSV inherited `YOUNG LARA`. |
| `102` | `06:59.26` | `へェ……` | `LISA` | **船長 (Captain)** | `specB_wav08`, `specB_12` (`06:59`). Deep, gruff, amused masculine drawl **`へぇぇ……`** as the ship's captain inspects the ring he snatches from Lisa, immediately preceding Lisa's panicked Cue `103` (`だめ！それは私の`). |
| `109` | `07:24.25` | `わぁ〜〜` | `TROUPE LEADER` | **観客 (Circus Audience)** | `specB_wav09`. Multi-voice crowd cheer and applause overlapping the tail of Ringmaster Cue `108` (`もう一度盛大な拍手を!!`). |
| `123` | `08:35.33` | `ワァ〜〜〜〜` | `TROUPE LEADER` | **観客 (Circus Audience)** | `specB_wav10`. Multi-voice crowd roar/applause overlapping Ringmaster Cue `124` (`ごらんあれ〜`). |
| `226` | `16:03.44` | `だが……` | `LISA/SEIZO` | **堀越清三 / 研究者 (Seizo ALONE)** | `specB_wav14`, `specB_17`. **100% solo fading, raspy elderly male voice** (Seizo). Lisa has not entered yet. Cause: EN ASS aligned `"But it seems like I am..."` (`LISA/SEIZO`) to Cue `226` due to English vs. Japanese clause ordering. |
| `227` | `16:04.78` | `その 時間が……` | `LISA` | **堀越清三 (Seizo) → リサ (Lisa) [MID-PHRASE HANDOFF]** | `specB_wav14`, `specB_17` (`16:05`), `specB_18` (`16:06`). **Actual split-phrase vocal handoff**: Seizo gasps **`その`** (accompanied by an uncaptioned dying cardiac groan `うぅ……` as he collapses onto his desk in `specB_17`), and Lisa seamlessly takes over mid-phrase at **`時間が……`** (`specB_18`), continuing solo into Cue `228` (`私にはもうないようだ`) at his grave (`specB_19`). |

**Additional CSV `paired_text` Truncation / Misalignment Artifacts (Verified against MKV EN ASS):**
- **Cue `18` (`02:21.49`):** `奴が勝手に 私から奪ったんだ 迷惑な話だ` — CSV `paired_text` retains only `"She's the one who stole it from me."`, dropping EN ASS `ASS#024` (`"What a nuisance."`).
- **Cue `105` (`07:06.37`):** `はなして！だれか！` — CSV `paired_text` retains only `"Unhand me!"`, dropping EN ASS `ASS#108` (`"Somebody help!"`).
- **Cue `119` (`08:21.78`):** `ご覧あれ` — CSV paired to Cue `118`'s English (`"Ladies and gentlemen..."`), while Cue `120` absorbed `"Behold!"`.
- **Cue `196` (`14:03.15`):** `ここは神聖な場所だ 人間は地上に帰りな` — CSV retains only `"Return to the surface, humans."`, dropping EN ASS `ASS#180` (`"This is a sacred place."`).

### 1.4 Complete Attribution of All `28` `<BLANK>` `paired_speaker` Cues

| Cue | MKV Clock | Verbatim ABEMA JP Text | Verified Speaker / Source | Acoustic & Visual Basis |
|---:|---|---|---|---|
| `50` | `03:58.85` | `ん…ん…んん〜…` | **幼少期ララ (Young Lara)** | `specB_wav05`; strained underwater swimming/reaching hum while trying to catch the anglerfish |
| `52` | `04:07.46` | `わあっ!!` | **幼少期ララ (Young Lara)** | `specB_wav05`; prolonged startled shriek when anglerfish opens its mouth (`SUBTITLE_DIVERGENCE_SUSPECTED` Tier 2) |
| `67` | `04:52.47` | `あ!` | **幼少期ララ (Young Lara)** | `specB_wav06`; amazed discovery exclamation (`おおっ！`) upon seeing the glowing fish reappear |
| `94` | `06:16.42` | `ハハハハ……` | **グレイス (Grace)** | `specB_wav07`; reverberant underwater sardonic laugh closing her ultimatum |
| `95` | `06:31.37` | `きゃあ` | **リサ (Lisa)** | `specB_wav08`; full-throated open-vowel terror scream when hauled onto the ship deck |
| `106` | `07:09.21` | `うわっ！！` | **リサ (Lisa)** | `specB_wav08`; prolonged shriek as sailors drag her away / confine her |
| `113` | `07:47.71` | `おお………！` | **観客 (Circus Audience)** | `specB_wav09` / `E06_seg2`; awed crowd murmur as the tank curtain drops |
| `114` | `07:49.88` | `わぁぁぁ〜〜〜` | **観客 (Circus Audience)** | `E06_seg2`; escalating circus crowd astonishment and applause |
| `117` | `08:05.60` | `ハッ...!` | **リサ (Lisa)** | `specB_wav10`; sharp stunned intake inside the tank as the audience stares/flashes |
| `128` | `09:14.16` | `わぁぁぁ……` | **観客 / 群衆 (Panicking Crowd)** | `E06_seg2`; distant panicked screams as fire erupts in the circus hall |
| `129` | `09:19.67` | `ハァ…ハァ…` | **リサ (Lisa)** | `E06_seg2`; weak, strained, reverberant breaths inside the darkened tank |
| `130` | `09:27.64` | `ぐぉ〜` | **ラブカ (Frilled Shark)** | `specB_wav11`, **`specB_27` (`09:27.8`)** — visually confirmed six-gilled deep-sea frilled shark (`ラブカ`, ED cast card) thrashing in adjacent tank |
| `131` | `09:34.95` | `えいっ! ぐぁ…` | **コータ (Kota) + 番人 (Circus Guard) [DUAL-SPEAKER]** | `specB_wav11`, **`specB_13`–`14` (`09:35`)** — Kota (`えいっ!`) twists behind and strikes/shoves the club-wielding guard (`ぐぁ…`) |
| `132` | `09:36.39` | `ぐぉ〜〜〜` | **ラブカ (Frilled Shark)** | `specB_wav11`, **`specB_29` (`09:37.0`)** — deeper prolonged beast roar from the frilled shark breaking loose |
| `150` | `11:08.95` | `ん……` | **リサ (Lisa)** | `specB_wav12`; soft, resolved breathy vocalization as she drinks the potion (overlapping Kota's Cue `149` `リサさま!`) |
| `251` | `18:11.97` | `あ……` | **リサ (Lisa)** | `E06_seg4`; startled realization breath waking up / noticing physical symptom |
| `252` | `18:13.77` | `あぁ！` | **リサ (Lisa)** | `E06_seg4`; sharp pained/panicked cry collapsing |
| `253`–`259` | `18:28.05`–`19:11.06` | `はぁ……はぁ` / `はぁ…はぁ…` / `はッッ` / `はぁはぁ はぁはぁ` / `はぁはぁはぁ……` / `はーー` / `はーー` | **リサ (Lisa)** | `E06_seg4`; progressive hyperventilation sequence walking to car, fleeing indoors, and collapsing as lights cut out |
| `260` | `19:28.15` | `はぁはぁはぁはぁ` | **リサ (Lisa)** | `specB_wav16`; rapid, shallow, pitch-tight hyperventilation inside pitch-black room |
| `261` | `19:38.92` | `うわぁぁぁぁぁぁん〜` | **リサ (Lisa)** | `specB_wav16`; raw, pitch-cracked breakdown wail (`SUBTITLE_DIVERGENCE_SUSPECTED` Tier 2) |
| `268` | `20:46.72` | `ん!!` | **リサ (Lisa)** | `specB_wav17`; sharp tense gasped startle upon spotting Grace's reflection in the shattered mirror |
| `279` | `23:41.47` | `ん……?` | **ルカ (Luka)** | `specB_wav18`, **`specB_23` (`23:41.0` closed) → `specB_30` (`23:41.6` lips open)** → `specB_31` (`23:42.2` cut to frozen Lara). **Luka's sole captioned vocalization in E06**, accounting for his 4th-place ED credit (`ルカ`: 村瀬 歩). |

### 1.5 ABEMA JP CC SRT Internal Orthographic Inconsistency (`表記揺れ`) Note

Even where audible dialogue matches ABEMA's lexical content, the untouched ABEMA caption witness exhibits notable internal orthographic inconsistency (`表記揺れ`) across E06:
- **First-person pronoun (Kota):** `ぼく` (Cues `141`, `143`) vs. `僕` (Cues `145`, `147`, `199`).
- **Honorific suffix:** `リサ様` (Cues `141`, `144`, `151`) vs. `リサさま` (Cues `149`, `156`, `185`, `241`, `262`, `267`); `ララ様` (Cue `244`) vs. `ララさま` (Cues `265`, `266`); `お父さま` (Cues `46`, `163`) vs. `お父様` (Cues `161`, `193`).
- **Core thematic verb (`見つける`):** `見つける` (Cues `2`, `59`, `60`, `63`, `65`, `242`) vs. `見付ける` (Cues `134`, `142`, `143`, `153`, `240`, `273`).
- **Lexical/katakana shifts:** `ニセモノ` (Cue `232`) vs. `偽物` (Cue `237`); `醜い` (Cue `74`) vs. `みにくい` (Cue `166`); `ご覧あれ` (Cue `119`) vs. `ごらんあれ〜` (Cue `124`); stylized katakana emphasis (`トビラ` Cue `186`, `コッケイ` Cue `189`, `大ゲサ` Cue `229`, `モノ` Cue `233`, `ワケ` Cue `247`, `クチ` Cue `276`).
- **Punctuation mixing:** Standard Japanese leader `……` vs. six ASCII periods `......` (Cues `89`, `152`, `153`, `197`, `199`, `249`, `250`) and triple periods `...` (Cue `117`).

---

## 2. Tiered `SUBTITLE_DIVERGENCE_SUSPECTED` Ledger

All untouched ABEMA SRT strings are preserved verbatim below; no primary text cue is silently overridden.

### Tier 1 — Genuine Typos / Omissions / Morphological Mismatches (`1` Entry)

| Flag | Cue | MKV / ABEMA Clock | Speaker | Verbatim ABEMA SRT | Audible / Expected Japanese | Evidence & Linguistic Assessment |
|---|---:|---|---|---|---|---|
| `SUBTITLE_DIVERGENCE_SUSPECTED` (Tier 1 — Kanji `誤変換`) | `199` | `14:22.14` / `14:22.26` | **コータ (Kota)** | `......僕は どこまでもあなたに着いていきます` | `……僕は どこまでもあなたに付いていきます` (`ついていきます`) | Audibly `ついていきます` ("follow you"). `着いて` (`着く`, "arrive / wear") is a classic Japanese IME homophone conversion error (`誤変換`) for `付いて` / `ついて` (`付く`, "accompany / follow"). |

### Tier 2 — Phonetic, Prosodic & Pragmatic Realization Divergences (`10` Entries)

| Flag | Cue | MKV / ABEMA Clock | Speaker | Verbatim ABEMA SRT | Audible Phonetic / Prosodic Realization | Evidence & Performance Significance |
|---|---:|---|---|---|---|---|
| `SUBTITLE_DIVERGENCE_SUSPECTED` (Tier 2 — Phonetic) | `28` | `02:53.45` / `02:53.57` | **女子小学生** | `あー…きれい……` | Clearly aspirated breathy sigh **`はぁー…きれい……`** | `specB_wav03`. Audible initial glottal fricative `[h]` makes it a hushed wonder-sigh rather than an open `あー` callout. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` (Tier 2 — Phonetic/Duration) | `52` | `04:07.46` / `04:07.58` | **幼少期ララ** | `わあっ!!` | Prolonged startled shriek **`うわぁーっ!!` / `うぎゃぁーっ!!`** | `specB_wav05`. Sustained vocalized terror-startle rather than a clipped two-mora `わあっ!!`, amplifying comic contrast with Cue `54`'s gentle `かわいいでしょ?`. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` (Tier 2 — Phonetic + Speaker) | `56` | `04:20.04` / `04:20.16` | **幼少期リサ** | `え？` | Closed-nasal rising **`ん？`** | `specB_wav06`, `specB_06`. Realized as a warm, closed-lips questioning nasal `[n↗]` (casual attentive backchannel), not an open-mouthed `え？` surprise. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` (Tier 2 — Phonetic) | `67` | `04:52.47` / `04:52.59` | **幼少期ララ** | `あ!` | Rounded-vowel astonished **`おおっ！` / `おっ！`** | `specB_wav06`. Back-rounded `[o]` exclamation of delighted discovery rather than unrounded `[a]`. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` (Tier 2 — Vocal Quality) | `95` | `06:31.37` / `06:31.49` | **リサ** | `きゃあ` | Full-throated open-vowel terror scream **`うわぁぁぁぁーっ!!` / `わぁぁぁぁーっ!!`** | `specB_wav08`. Caption conventionalizes feminine distress as `きゃあ`, whereas the actual vocal performance is a raw, unstylized, visceral panic scream without palatal onset `[kʲ]`. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` (Tier 2 — Prosodic/Duration) | `106` | `07:09.21` / `07:09.33` | **リサ** | `うわっ！！` | Prolonged guttural shriek **`うわぁーっ!!` / `うあぁーっ!!`** | `specB_wav08`. Extended desperate shriek as Lisa is hauled off deck, substantially longer and rougher than staccato `うわっ！！`. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` (Tier 2 — Dual-Speaker/Phonetic) | `131` | `09:34.95` / `09:35.07` | **コータ + 番人** | `えいっ! ぐぁ…` | Crisp consonant-onset exertion shout **`てっ！` / `えっ！`** (Kota) + deeper impact groan **`ぐあっ！` / `がっ！`** (Guard) | `specB_wav11`, `specB_13`–`14`. Combines two distinct speakers into one unseparated line; Kota's audible burst is far sharper and less playful than canonical `えいっ!`. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` (Tier 2 — Structural Handoff) | `227` | `16:04.78` / `16:04.90` | **清三 → リサ** | `その 時間が……` | **Mid-phrase vocal handoff**: Seizo gasps **`その`** (+ uncaptioned dying groan `うぅ……`) → Lisa seamlessly enters on **`時間が……`** | `specB_wav14`, `specB_17`–`18`. Caption captures exact words but provides no speaker-change delimiter for the episode's most intricate audio match-cut. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` (Tier 2 — Vocal Quality) | `261` | `19:38.92` / `19:39.04` | **リサ** | `うわぁぁぁぁぁぁん〜` | Raw, guttural, pitch-cracked open-vowel sob-wail **`うわぁぁぁぁーっ!!` / `あぁぁぁぁーっ!!`** | `specB_wav16`. Audibly broken, desperate crying without the stylized nasalized `〜ん〜` cartoon-cry coda implied by the SRT orthography. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` (Tier 2 — Phonetic) | `268` | `20:46.72` / `20:46.84` | **リサ** | `ん!!` | Sharp, glottalized tense startle gasp **`うっ!!` / `くっ!!` / `んっ!!`** | `specB_wav17`. Tighter, breath-choked shock onset than a neutral syllabic nasal. |

### Tier 3 — Normal Dialect Readings, Kanji Readings & Deliberate Phonetic Orthography (`7` Entries)

These are **not errors**; they document non-obvious standard/regional spoken readings of written ABEMA Japanese:

| Cue(s) | MKV Clock | Speaker | Verbatim ABEMA SRT | Spoken Realization | Linguistic Feature |
|---:|---|---|---|---|---|
| `8`–`9` | `02:03.13`–`02:04.87` | **誠** | `なんやこれ` / `じゃあ橋使われへんのか?` | `なんやこれ` / `じゃあ はし つかわれへんのか` | Kansai copula `や`; Kansai negative potential `〜られへん` (`使われへん`) |
| `19` | `02:26.32` | **茉里** | `ララにお姉ちゃんがおんの……?` | `おんの` (`おる` + `の`) | Kansai animate existential `おる` with `r`-assimilation (`おんの`) |
| `33` | `03:04.63` | **男子小学生** | `回遊魚って言うねんで!` | `かいゆうぎょっていうねんで` | Kansai emphatic explanatory `ねん` + assertive final particle `で` |
| `99` | `06:52.32` | **船員** | `気味わりィ` | `きみわりぃ` | Colloquial masculine vowel coalescence (`悪い [warui]` → `わりぃ [wari:]`), faithfully rendered by ABEMA |
| `245` | `17:35.50` | **リサ** | `良い？ ララ` | **`いい？ ララ`** | Standard spoken reading `いい` for kanji `良い` (never formal `よい`) |
| `275` | `22:45.41` | **茉里** | `……私もお兄とケンカしたときは` | **`おにい`** | Kansai clipped sibling address `お兄` (`おにい`) |
| `276` | `22:47.91` | **茉里** | `1ヵ月クチ利かんかったで` | **`いっかげつ くちきかんかったで`** | Kansai negative past `利かんかった` (`利かなかった`) + warm emphatic final particle `で` |

### Tier 4 — Substantive Uncaptioned Audible Speech (`2` Entries)

| Flag | MKV Clock | Speaker / Source | Audible Speech Content | Evidence & Narrative Role |
|---|---:|---|---|---|
| `SUBTITLE_DIVERGENCE_SUSPECTED` (Tier 4 — Omitted Foreign Speech) | `07:11–07:18` | **Exterior Circus Barker & Port Crowd** | Audible **English-cadence carnival hawking** (`"Step right up..."` / promotional side-show patter) layered beneath bustling foreign-port street chatter before Ringmaster Cue `107` | `specB_wav09`. Completely absent from both ABEMA JP CC SRT and MKV EN ASS. Establishes that Lisa was transported across oceans to a foreign Western freak-show / travelling menagerie before the showman's Japanese narration enters diegetically. |
| `SUBTITLE_DIVERGENCE_SUSPECTED` (Tier 4 — Overlapping Bleed) | `08:19–08:38` | **座長 (Ringmaster, dual-track montage)** | Brief uncaptioned showman interjection (**`ほら！`**) and overlapping repeating carnival phrases bleeding beneath the dual-track acoustic collage of Cues `118`–`124` | `specB_wav10`. ABEMA captures the overlapping primary phrases (`118`/`119`/`120`/`121` and `123`/`124`), but minor background montage calls drop below captioning. |

*(Non-verbal uncaptioned vocalizations—breaths, sobs, dying cardiac groan, glass-throw grunt, and Mari's `23:56` tackle effort shout—are cataloged separately in Section 5.4.)*

---

## 3. Verbatim `1080p` E06 ED Cast Card & Name Verification Audit

Extracted via GPU NVDEC (`specB_22_21m21s_ed_cast.png`, `21:21.5`). All character names and voice-actor credits below are transcribed **character-for-character verbatim** from the `1080p` credit card; no actor was identified by ear.

### 3.1 Verbatim E06 ED Cast Card (`specB_22_21m21s_ed_cast.png`)

| Left Column Role | Left Column VA | Right Column Role | Right Column VA |
|---|---|---|---|
| `ララ` | `菱川花菜` | `研究者` | `越後屋コースケ` |
| `茉里` | `川石奈奈` | `ラブカ` | `田島章寛` |
| `グレイス` | `深見梨加` | `座長` | `中務貴幸` |
| `ルカ` | `村瀬 歩` | `船長` | `松川裕輝` |
| `リサ` | `津田美波` | `船員` | `虎島貴明` / `村井雄治` |
| `コータ` | `山本和臣` | `女子小学生` | `有坂涼香` |
| `ローワン` | `てらそままさき` | `男子小学生` | `小畑穂奈美` |
| `ルナ` | `井上ほの花` | `キャスター` | `宇津宮千穂` |
| `ラウラ` | `庄司宇芽香` | — | — |
| `ローザ` | `高木美佑` | — | — |
| `誠` | `真殿光昭` | — | — |
| `江万` | `住友七絵` | — | — |

### 3.2 Voiced vs. Written vs. `[EN-META]` Name & Reading Audit

| Character / Entity | Voiced in E06 JP Audio? | Diegetic On-Screen JP Text in E06? | Status & Provenance Notes |
|---|---|---|---|
| **ララ** | **Yes** (`Cues 19, 44, 49, 72, 74, 173, 174, 175, 177, 184, 190, 193, 236, 242, 244, 245, 249, 265, 266`) | — | Fully voiced & ED-credited (`ララ`). |
| **リサ** (`潮見 リサ`) | **Given name voiced** (`Cues 12, 55, 68, 141, 144, 149, 151, 156, 164, 171, 183, 185, 241, 262, 267`); **surname unvoiced** | **Yes**: `潮見 リサ` with ruby furigana **`しおみ`** on Lake Biwa Museum nametag (`specB_03`, `02:44`) & Kyoto University of Science business card (`specB_21`, `16:51`); `潮見リサ氏` on lecture banner (`specB_20`, `16:47`) | Surname reading **`Shiomi` (`しおみ`)** is **diegetically certified by Japanese furigana** despite never being spoken aloud in E06. |
| **コータ** (`水瀬光太`) | **Given name voiced** (`Cue 197`: `......コータ......`); **surname unvoiced** | **Yes**: `氏名 水瀬光太` on Showa 22 ID booklet (`specB_15`, `14:15`, NO furigana) | Given name **`コータ`** voiced; surname reading **`Minase`** is **`[EN-META READING]`** (EN ASS `SIGN` `ASS#182`; kanji `水瀬` has no on-screen ruby). |
| **ローワン** | **Yes** (`Cues 86, 192`) | — | Fully voiced & ED-credited (`ローワン`). |
| **グレイス** | **Yes** (`Cue 84`: `魔女……グレイス……!`) | — | Voiced once in 1793 flashback; referred to as `魔女` / `魔女さま` elsewhere. CSV/EN ASS **`GON (GRACE)`** is a major **`[EN-META]` leak** (`ゴン` is neither voiced nor written anywhere in E06). |
| **堀越清三博士** (`研究者`) | **No** (referred to only as `君` [by him], `あなた` [by Lisa], `彼` [by Kota]) | **Yes**: `堀越清三博士` (`京都毎日新聞`, `specB_16`, `14:39`, NO furigana) & `堀越家之墓` (grave marker, `16:15`) | Credited on ED strictly as **`研究者`**. Readings **`Seizo`** / **`Horikoshi`** are **`[EN-META READING]`** (EN ASS `ASS#191` & speaker tag `SEIZO`). |
| **茉里**, **誠**, **江万**, **ルカ** | **No** (addressed only via `お兄` for Makoto in Cue `275`) | — | Names appear ONLY on E06 ED cast card (`茉里`, `誠`, `江万`, `ルカ`). English romanizations (`MARI`, `MAKOTO`, `EMA`, `LUKA`) are **`[EN-META]`** in E06. |
| **ルナ**, **ラウラ**, **ローザ** | **No** | — | Appear ONLY on E06 ED cast card (`ルナ`, `ラウラ`, `ローザ`). Assigning specific lines (`Cues 46–48, 75, 82–84, 89, 91`) to named sisters relies on EN ASS **`[EN-META]`** speaker labels (`YOUNG LUNA`/`LUNA`, `LAURA`, `ROSA`), not voiced E06 dialogue. |
| **女子小学生** (`SAYA` in CSV) | **No** | — | Credited on ED strictly as **`女子小学生`** (`有坂涼香`). CSV/EN ASS speaker name **`SAYA`** is an **`[EN-META]` leak** completely absent from E06 audio and credits. |
| **座長** (`TROUPE LEADER`), **ラブカ**, **船長**, **船員**, **男子小学生**, **キャスター** | **No** | — | ED generic role credits; `座長` ("troupe head / ringmaster") is rendered `TROUPE LEADER` in CSV/EN ASS. **`ラブカ`** is visually confirmed as the six-gilled **frilled shark** (`specB_27`, `specB_29`), NOT Kota's anglerfish form. |

**Notable Diegetic Japanese Print Witness Details (`1080p` verification):**
- `specB_03` (`02:44`): `滋賀県 / 琵琶湖博物館 / 潮見 リサ (しおみ)` + micro-text `この紙は琵琶湖のヨシを利用してつくられています` ("This paper is made using Lake Biwa reeds").
- `specB_15` (`14:15`): `氏名 水瀬光太 / 大正13年…6日生 / 昭和22年 / 本籍 滋賀縣蒲生郡島村2-4-… / 住所 同上` (pre-reform kanji `縣`, historic `島村` for Okishima/Shima village, red prefectural seal `滋賀縣`).
- `specB_16` (`14:39`): `京都毎日新聞` (`昭和22年（1947年） 第22878号 （日刊）`), headline **`再生医学を夢見る男 / 医科学界に光を取り戻せるか / 堀越清三博士`**, body copy in authentic 1947 pre-reform journalistic literary Japanese (`終戦の大患を経て未だ日が浅い日本 先月には新憲法施行の運びとなり… 京都中央大学博士堀越清三氏が頗る奇抜な研究に従事して居る 氏は大正十一年から此研究を始めるも大戦の余波にて夢破れた`).
- `specB_20`–`21` (`16:47–16:51`): Lecture banner `[琵琶]湖の水質と水生生物の歴史 / 京都理科大学 客員教授 潮見リサ氏`; business card `京都理科大学 / 環境生命科学部 / 水圏生物科学科 / 客員教授 / 潮見 リサ (しおみ)`.

---

## 4. Sociolinguistic Architecture: Dialect, Register, Address Forms & Thematic Lexicon

### 4.1 Five-Tier Register & Regional Dialect Stratification

Episode 06 builds its entire dramatic polarity out of **linguistic world-separation**: grounded, everyday **Shiga/Kansai Japanese** frames the present-day human home at the episode's opening (`02:03–02:28`) and post-ED epilogue (`22:45–22:50`), enclosing a 243-year historical arc conducted in elevated standard, aristocratic/royal, theatrical, and postwar scientific Japanese.

1. **Shiga/Kansai Regional Everyday Vernacular (Living Room, Museum Children & Epilogue):**
   - **誠 (`Makoto`):** `なんやこれ` (`Cue 8`), `じゃあ橋使われへんのか?` (`Cue 9`) — Kansai copula **`や`** and Kansai negative potential **`〜られへん` (`使われへん`)** spoken directly over standard NHK-style news Japanese (`Cue 7`), instantly grounding the domestic space in Otsu, Shiga.
   - **江万 (`Ema`):** `怖いなぁ……` (`Cue 10`) — falling-elongated Kansai affective particle **`なぁ`** with warm maternal timbre.
   - **茉里 (`Mari`):** `ララにお姉ちゃんがおんの……?` (`Cue 19`, Kansai animate existential **`おる` → `おんの`**); post-ED comfort baseline `……私もお兄とケンカしたときは / 1ヵ月クチ利かんかったで` (`Cues 275–276`: clipped kin term **`お兄` [`おにい`]**, Kansai negative past **`利かんかった`**, warm reassuring final particle **`で`**).
   - **男子小学生 (Museum boy):** `回遊魚って言うねんで!` (`Cue 33`: Kansai explanatory **`ねん`** + **`で`**), creating a subtle sociolinguistic contrast with Lisa's polished standard museum-docent Japanese (`それは ビワマスよ` / `……物知りで 偉いわね`, `Cues 29, 34`).

2. **Aristocratic / Royal Merfolk Register (Lisa, Rowan, Grace, Elder Sisters):**
   - **リサ (Lisa):** Consistently employs refined feminine standard/aristocratic Japanese (`〜わ`, `〜のよ`, `〜なさい`, `お父様`) even under extreme duress: `出しなさい……!` (`Cue 115`), `消えなさい` (`Cue 190`), `たぶらかしたのね` (`Cue 193`), `何だってやるわ……` (`Cue 204`), `できるワケないの……` (`Cue 247`). Only when terror strips away royal composure does she collapse from **`出しなさい……!`** (royal command) to bare **`出して……!!` / `ここから出して! ねぇ!`** (`Cues 115–116`, `125`) and desperate **`来ないで!` / `はなして！だれか！`** (`Cues 100, 105`).
   - **ローワン (Rowan):** High archaic-monarchic declamation: first-person plural **`我々`** (`Cues 79, 170`), possessive **`我が城`** / **`我が一族`** (`Cues 181–182`), literary negative obligation **`探さねばならない`** (`Cue 80`), archaic evaluative **`忌わしき`** (`Cue 168`), depreciatory plural **`醜い人間ども`** (`Cue 74`), blunt paternal imperative **`よく聞け……`** (`Cue 171`) and directive **`待つんだ……`** (`Cue 184`).
   - **グレイス (Grace):** Imperious, archaic-masculine-inflected superiority — **`頼りにならん`** (`Cue 86`), **`導いてやろう`** (`Cue 87`), **`あわれな城の者どもよ`** (`Cue 85`), **`好きにするがいい`** (`Cue 93`), **`理由など知るか`** (`Cue 17`), **`奴`** (`Cues 15, 18`), **`静かにしろ`** (`Cue 192`). Crucially, at the climax of the 1931 elevator confrontation (`Cue 196`), Grace breaks downward from solemn elevated register (**`ここは神聖な場所だ`**) into a cutting, colloquial street-level slapdown (**`人間は地上に帰りな`** — rough `V-stem + な` dismissal), weaponizing register drop to strip Lisa of royal merfolk status.

3. **Deferential Attendant `Keigo` (Kota):**
   - Kota speaks exclusively in polite `desu/masu` and honorifics toward Lisa and Lara across more than a century: `〜ですから` (`Cue 134`), `すみませんでした` (`Cue 135`), `ほめてくださいましたよね` (`Cue 142`), `皆様のもとへ` (`Cue 148`), `引き返しましょう` (`Cue 159`), `遅らせてくれるみたいです……` (`Cue 234`), `おわります` (`Cue 239`).
   - **Subtle Pragmatic Cracks:** He drops `desu/masu` only once — at the height of his emotional confession on the 1800s cliffside: **`それが僕は 嬉しかった`** (`Cue 145`, plain past `嬉しかった` immediately following polite `リサ様なんですよ` in `Cue 144`), letting unfiltered personal gratitude surface for one sentence before immediately snapping back to formal **`僕の役目はここまでです`** (`Cue 147`).

4. **Professional Institutional & Postwar Scientific Registers:**
   - **News Broadcast (`キャスター`, `Cues 6–7, 11`):** Standard Tokyo-accent `desu/masu` hard-news syntax (`突如として崩落する事故が発生しました`).
   - **Museum Docent Mask (`潮見リサ`, `Cues 23–27`):** Warm public-education `desu/masu` (`ウグイです`, `〜などになります`, `知ってもらおうと思います`), pivoting seamlessly to gentle maternal-elder standard (`ビワマスよ`, `帰るの`, `偉いわね`) when addressing individual children, then dropping instantly to clipped, cold plain interrogative **`どう?`** (`Cue 35`) the moment Kota calls on her phone.
   - **1947 Scientific Journal Prose (`堀越清三`, `Cues 212–227`, and Lisa's assimilated scientific narration `Cues 214–217`):** Elevated written-essay style (`輝かしい光に 魅せられた`, `仮定と検証`, `容易ならざるものと分かった`, `命の星が 宿っているかのような`, `光りかがやく命の本質`, `だが……その 時間が……私にはもうないようだ`). Notice how Lisa briefly adopts Seizo's intellectual vocabulary (`知の体系`, `仮定と検証`, `容易ならざるもの`) during the research montage before rejecting his lyricism with aristocratic scorn at his grave (`人間のことばは いちいち大ゲサね`, `Cue 229`).

5. **19th-Century Showman / Freak-Show Barking (`座長`, `Cues 107–112, 118–122, 124`):**
   - Hyper-formal theatrical `keigo` weaponized for dehumanizing spectacle: **`紳士淑女の皆様`**, **`ご覧あれ`**, **`紛れもない 人魚でございます！`**, **`さあさあ お手を拝借`**, **`盛大なる拍手を!`**, paired with lurid sensationalist modifiers (**`呪われた下半身と艶めかしい瞳`**). Contrasts sharply with the coarse masculine vernacular of the sailors who captured her (`おい 動いたぞ`, `気味わりィ`, `へェ……`, `Cues 96–102`).

### 4.2 Address-Form Matrix (Interlocutor-Dependent Shifts)

| Speaker | To Lisa | To Lara | To Kota | To Rowan | To Grace | To Humans / Others |
|---|---|---|---|---|---|---|
| **リサ (Lisa)** | `私` (self) | `ララ` (bare name; `Cue 44, 49, 242, 245`); shifts to distanced **`あなた`** (`Cue 249`) in bitter reproach | **`あなた`** (`Cues 41, 133, 146, 198, 263`); **`コータ`** only when bestowing the name (`Cue 197`) — **never calls him `コータ` directly in E06**; **`あの子`** (`Cues 59, 63`, anglerfish era) | **`お父様` / `お父さま`** (`Cues 161, 163, 193`) | **`魔女`** (`Cues 188, 200, 270, 274`) | `みなさん` (museum); `人間` / `憎き人間` (`Cues 208, 229`); `あなた` (`Cue 206`, seductively to Seizo) |
| **ララ (Lara)** | **`リサ`** (`Cues 55, 68`, 1783 childhood peer-like intimacy!) → **`お姉ちゃん`** (`Cues 14, 22, 278`, 2026 vulnerability & reverence) | — | `あの子` (`Cue 55`, anglerfish) | — | **`魔女さま`** (`Cue 13`, respectful) | — |
| **コータ (Kota)** | **`リサ様` / `リサさま`** (invariant); **`あなた`** (`Cues 139, 148, 199` in solemn vows) | **`ララ様` / `ララさま`** (`Cues 244, 265–266`) | `僕` / `ぼく` (self) | — | **`魔女`** (`Cues 39, 240`) | **`彼`** (`Cue 231`, empathetic third-person for Seizo — refusing Lisa's contemptuous `人間`) |
| **グレイス (Grace)** | **`奴`** (`Cues 15, 18`, to Lara); **`お前たち`** (`Cue 195`) & **`人間`** (`Cue 196`, to Lisa/Kota) | (zero/unaddressed in E06) | **`お前たち`** / **`人間`** (`Cues 195–196`) | **`ローワン`** (bare name, `Cues 86, 192`); **`お前たちの王`** (`Cue 92`) | `私` / `この私` (`Cue 87`) | `あわれな城の者ども` (`Cue 85`) |
| **ローワン (Rowan)** | **`お前`** (`Cues 164, 166, 184`) / **`リサ`** (`Cues 164, 171, 183`) | **`ララ`** (`Cues 72, 74, 173, 175, 177, 184`) | — | `私` / `我々` / `我が〜` | — | `醜い人間ども` (`Cue 74`) |
| **茉里 (Mari)** | `お姉ちゃん` (`Cue 19`, echoing Lara's kin frame) | `ララ` (`Cue 19`) | — | — | — | **`お兄`** (`Cue 275`, for Makoto) |

> **Key Sociolinguistic Discovery (Lara's Address Shift `リサ` → `お姉ちゃん`):** In the 1783 childhood flashback (`Cues 55, 68`), Young Lara addresses Young Lisa by her **bare given name (`リサ`)** (`リサは あの子のこと すごくすきだよね`, `リサの言う通りね`), whereas in 2026 (`Cues 14, 22, 278`) Lara calls her **`お姉ちゃん`** (`どうしてお姉ちゃんに脚があるの……？`, `……お姉ちゃん……`, `お姉ちゃんがね……`). This asymmetry underscores how Lara's post-resurrection perspective casts Lisa in a protective elder-sister frame even as Lisa grows increasingly estranged.

### 4.3 Thematic Lexical Chains (`光`, `見つける/見付ける`, `照らす`, `取り戻す`)

Episode 06's Japanese script is structured around an interlocked four-motif lexical braid that **inverts polarity** across the episode:

1. **`見つける` / `見付ける` ("find") — From Salvation to Predatory Fixation:**
   - **Cold Open Vow (`Cue 2`, `00:13.76`):** `いつも 私を見つけてくれた……` (ambiguous addressee at `00:13`, initially sounding romantic or sisterly).
   - **1783 Anglerfish Origin (`Cues 59, 60, 63, 65, 66`):** `あの子 何だって見つけちゃうんだから` → `どんな暗がりからだって 世界を見つけるのね` → `ほらまた見つかっちゃった`.
   - **Circus Rescue Reversal (`Cues 134, 142, 143`):** Kota's modest `見付けるの だけが 取り柄ですから……` turns into reciprocal revelation: `そんなぼくを 一番最初に見付けてくれたのは / リサ様なんですよ` — mutuality of *being seen*.
   - **Cliffside Vow (`Cue 153`, `11:19.09`):** `くらやみの中にいた私を あなたは見付けてくれた......` — resolves the Cold Open's referent as **Kota** (yet mirrors Lisa's later fixation on Lara!).
   - **2026 Desperation (`Cues 240, 242–243`):** `魔女さえ見付ければ` (Kota) → `ララ……はやく見つけて…… / 私たちを………！` (Lisa, begging Lara to find *them*).
   - **Climax Predatory Inversion (`Cue 273`, `21:05.04`):** **`やっと……見付けた…… / 魔女はやはりあの家に 居る……！`** — the tenderness of "finding in the dark" collapses into cold, hunter's target-acquisition.

2. **`光` ("light") & `照らす` ("illuminate") — Including the Hidden Onomastic Link `水瀬光太`:**
   - **Episode Title & Cold Open (`Cue 5`, `00:22.87`):** `私を照らす 光になって` (singular `私`, intimate plea).
   - **1783 Anglerfish Lure (`Cue 64`, `04:42.49`):** `きっと……あの“光”で` (quoted `"光"` in ABEMA SRT!).
   - **1793 / 1931 Royal Myth (`Cues 76, 170, 176, 178, 179`):** `この城に光を与えるプリンセス`, `ほとんど光を失って`, `光を分け与えた`, `城の……光を……`, `プリンセスだけがもつ光`.
   - **1947 Naming & Scientific Bridge (`specB_15`, `specB_16`, `Cues 212, 220, 222, 223, 225`):** Lisa names the nameless fish **`水瀬光太`** (`specB_15`), literally inscribing **`光`** into his human legal identity (`光太`) immediately after swearing `私を照らす光になって` (`Cue 155`). Moments later, the 1947 newspaper (`specB_16`) asks **`医科学界に光を取り戻せるか`** (echoing Rowan's `城の光を…取り戻したい`!), and Seizo's journal obsesses over `輝かしい光`, `見えない光`, `この光の正体`, `光りかがやく命の本質`.
   - **2026 Tragic Inversion (`Cues 249–250`, `17:49.91–17:57.08`):** Lisa mutates her own cold-open vow into a tear-broken accusation against Lara — switching singular `私` → plural **`私たち`**, intimate plea (`なって`) → negative benefactive interrogative **`照らしてくれないの......?`**: **`ララ...... あなたは その光で…… / どうして私たちを照らしてくれないの......?`**.

---

## 5. Pragmatic Force, Turn-Taking, Acoustic Filters & Uncaptioned Vocalizations

### 5.1 Literal Japanese Wording vs. Performed Pragmatic Force (and EN Subtitle Shifts)

| Cue(s) | MKV Clock | Verbatim ABEMA JP | Literal Gloss | Performed Pragmatic Force & EN Contrast |
|---:|---|---|---|---|
| `18` | `02:21.49` | `奴が勝手に 私から奪ったんだ 迷惑な話だ` | "That wretch selfishly stole it from me. What a troublesome affair." | Grace's dry, flat contempt (`迷惑な話だ`) underplays a century-spanning tragedy as mere bureaucratic annoyance; CSV dropped the entire second clause. |
| `35`, `38` | `03:10.47`, `03:17.91` | `どう?` / `そう` | "How?" / "Is that so." | Delivered in an abrupt, emotionless monotone straight after `物知りで 偉いわね` (`Cue 34`), revealing Lisa's museum-docent warmth as a performative mask. |
| `41`–`43` | `03:26.48`–`03:30.92` | `……あなたの怪我の具合はどう?` / `大丈夫です` / `ただ……` | "...How is your injury?" / "It is fine." / "It's just..." | Lisa's hesitation ellipsis (`……`) and softened contour signal genuine, restrained solicitude; Kota's clipped `大丈夫です` suppresses physical suffering, while his lingering `ただ……` acts as an unspoken warning cut off by silence (`8.77 s` gap). |
| `115`–`116` | `07:59.82`–`08:02.63` | `出しなさい……! 出して……!!` / `ここから出して! ねぇ!` | "Let me out [command]! Let me out [plea]! Let me out of here! Hey!" | **Within-line pragmatic collapse:** Lisa begins with royal aristocratic imperative (`出しなさい`), realizes her authority has zero force over human captors, and disintegrates mid-cue into naked childish begging (`出して`, `ねぇ!`). EN (`"Let me out! Right now!"`) erases the grammatical status collapse. |
| `139`, `145` | `10:27.00`, `10:46.89` | `あなたが無事ならそれでいいんです` / `それが僕は 嬉しかった` | "As long as you are safe, that is enough." / "That made *me* happy." | Kota's calm, gentle cadence turns self-sacrificial fatalism (`魔女の薬をのみました`) into serene devotion; the one-sentence drop from `desu/masu` to plain `嬉しかった` marks his deepest emotional vulnerability. |
| `196` | `14:03.15` | `ここは神聖な場所だ 人間は地上に帰りな` | "This is a sacred place. Humans, go back to the surface [dismissive]." | `帰りな` (`V-stem + な`) carries harsh, condescending shooing force; calling Lisa `人間` is an ontological insult severing her from merfolk identity. |
| `206`–`207` | `14:47.36`–`14:50.17` | `これは……あなたの…… / 新たな 夢……` | "This is... your... new dream..." | Soft, breathy, deliberate pacing performs calculated temptation—weaponizing the exact word `夢` from Seizo's newspaper headline (`再生医学を夢見る男`). |
| `229`–`230`, `235` | `16:10.75`–`16:13.82`, `16:30.77` | `人間のことばは いちいち大ゲサね` / `……そう……` | "Humans' words are exaggerated every single time." / "...I see..." | Flat, unmoved aristocratic detachment—yet alternative reading: defensive armor against admitting Seizo's `時間が私にはもうないようだ` now describes *Lisa herself*. Her hollow falling `……そう……` (`Cue 235`) refuses to credit Seizo's life's work even as it keeps her alive. |
| `245`–`248` | `17:35.50`–`17:42.27` | `良い？ ララ / 人魚と人間が愛し合うなんて…… / できるワケないの……` → `……でも……明日はちがうかもしれない` | "Listen, okay? Lara / Merfolk and humans loving each other... there's no way it can happen..." → "...But... tomorrow might be different." | Lisa's `良い？` (`いい？`) attempts authoritative elder-sister pedagogy, but shaky breath reveals desperate self-persuasion; Lara's quiet, unhurried **`明日はちがうかもしれない`** functions not as naive uncertainty but as gentle, immovable moral refusal. |
| `273`–`274` | `21:05.04`–`21:07.11` | `やっと……見付けた…… / 魔女はやはりあの家に 居る……！` | "At last... [I] found [her]... / The witch is after all at that house...!" | Vocal polarity flips 180° from trembling panic (`Cues 251–268`) to low, calm, razor-focused predatory certainty; `やはり` ("just as suspected") snaps decades of uncertainty into cold resolve. |

### 5.2 Turn-Taking, Overlaps & Pacing Architecture

- **Domestic Overlap Comedy/Realism (`02:03–02:09`, `specB_wav02`):** Four overlapping cues (`7`/`8`/`9`/`10`/`11`) stack the TV broadcast continuously beneath Makoto and Ema's unhurried Kansai commentary (`なんやこれ` → `じゃあ橋使われへんのか?` → `怖いなぁ……`), creating realistic living-room acoustic density that abruptly clears into stillness when Grace speaks (`Cue 12`, `02:09.14`).
- **Childhood Backchannel Cadence (`04:11–05:02`, `specB_wav06`):** Zero-gap rhythmic back-and-forth between Young Lara and Young Lisa (`53→54→55→56[ん？]→57→58→59→60→61`), culminating in synchronized discovery (`66→67→68→69[ふふふ]→70→71`), establishes the episode's sole warm, unhurried conversational baseline.
- **Traumatic Montage Overlaps (`08:19–08:40`, `specB_wav10`):** Unlike naturalistic dialogue overlaps, Cues `118–124` layer **the Ringmaster's own voice over itself** across two staggered tracks (`118` overlapping `119` & `120`; `120` overlapping `121`; `123` crowd roar overlapping `124`), aurally enacting repetitive circus exploitation and claustrophobic sensory overload.
- **Urgent Interruption Overlap (`11:07–11:10`, `specB_wav12`):** Kota's panicked `リサさま!` (`Cue 149`) collides with Lisa's quiet swallow/exhale `ん……` (`Cue 150`) as she drinks the witch's potion mid-protest, dramatizing unilateral agency through turn-usurpation.
- **Cross-Era Mid-Phrase Vocal Match-Cut (`16:04.78–16:09.51`, `specB_wav14`):** The episode's tightest syntactic relay hands off a single unfinished clause across decades and mortality (`だが……` [Seizo, `226`] → `その` [Seizo] / `時間が……` [Lisa, `227`] → `私にはもうないようだ` [Lisa, `228`]).

### 5.3 Acoustic Filters & Spatial Processing Map

| MKV Time Window | Cues / Audio Event | Acoustic Processing Observed (Lossless PCM) | Narrative / Spatial Function |
|---|---|---|---|
| `00:11–00:26` | `1–5` (Cold Open) | Light atmospheric hall/open-air reverb over soft BGM (`specB_wav01`) | Disembodied memory/vow framing; keeps interlocutor ambiguous until `11:19` |
| `01:59–02:09` | `6–7, 11` (TV News) | Narrow midrange **TV speaker bandpass filter**, recessed behind dry living-room mics (`specB_wav02`) | Separates public catastrophe (Omi Bridge collapse) from Makoto/Ema's intimate living room |
| `02:30–02:35` | `20–21` (Lara's memory of Lisa) | Echoing **flashback/memory reverb** | Distinguishes Lara's remembered trauma from present-tense balcony space |
| `03:10–03:32` | `35–43` (Lisa–Kota call) | **Telephone bandpass filter** applied specifically to **Lisa's side** (`35, 38, 41`), while Kota (`36–37, 39–40, 42–43`) is recorded dry/close-mic (`specB_wav04`) | Anchors acoustic perspective in Kota's physical space (survey boat/lake) while keeping Lisa distant and clipped |
| `03:48–06:19` | `46–94` (1783 & 1793 underwater) | Subtle **underwater low-pass/ambient bubble resonance** (`specB_wav05`–`07`), expanding into cavernous reverb for Rowan (`72–80`) and Grace (`81, 85–94`) | Marks deep-sea palace acoustics; Grace's deeper resonance amplifies supernatural dominance |
| `07:18–08:40` | `107–124` (Circus hall & tank) | Wide **theatrical hall reverb** on Ringmaster (`specB_wav09`–`10`); muffled/enclosed **water-tank damping** on Lisa's screams (`115–116`) and interior thoughts (`125–127`) | Traps Lisa acoustically inside glass while the showman's voice fills the exterior hall |
| `12:08–14:08` | `163–196` (Okishima ruin & elevator) | Cavernous **submerged stone-chamber reverb** on Rowan (`164–184`); **metallic/water-box boxiness + dark reverb** on Grace inside the flooded elevator (`187, 189, 192, 194–196`, `specB_wav13`) | Encloses Lisa and Kota in an inescapable acoustic trap during Grace's water assault |
| `14:56–16:07` | `208–227` (1947 research montage) | Clean, close-mic **diaristic voiceover presence** alternating Lisa and Seizo, then resolving to dry **open-air graveyard acoustics** at `16:07` (`specB_wav14`) | Bridges interior manuscript reflection into stark outdoor silence at Horikoshi's grave |
| `18:28–19:48` | `253–261` (Panic & blackout room) | Ultra-dry **close-mic claustrophobic breath capture** layered over low **heartbeat/tinnitus drone** (`specB_wav16`) | Places listener directly inside Lisa's suffocating panic attack |
| `22:59–23:57` | Epilogue time-freeze | Crisp supernatural **chime**, followed by eerie **wind/ambient vacuum** beneath foreground breath (`specB_wav18`) | Isolates Lara, Luka, and Mari outside normal temporal flow |

### 5.4 Complete Uncaptioned Vocalization Inventory (Auditioned via Lossless PCM)

These audible human/vocal events carry high dramatic or pragmatic weight but have **no cue in the ABEMA JP CC SRT**:

| MKV Clock | Speaker | Audible Vocalization | PCM Witness & Dramatic Function |
|---:|---|---|---|
| `03:56` | **幼少期ララ** | Soft playful laugh/exertion breaths swimming after anglerfish | `specB_wav05`; establishes carefree sibling harmony before 1793 tragedy |
| `06:33–06:51` | **リサ** | Shivering, muffled panicked breaths & gasps on ship deck | `specB_wav08`; sustained vulnerability beneath sailors' coarse taunts |
| `07:03–07:04` | **リサ** | Sharp struggling gasp as Captain wrenches ring away | `specB_wav08`; physical violation bridging Cues `103`–`104` |
| `08:06–08:18` | **リサ** | Muffled sobbing/terrified breaths inside tank under crowd flash | `specB_wav10`; bridges Cue `117` (`ハッ...!`) into Ringmaster montage |
| `11:09–11:13` | **リサ** | Audible liquid gulp/swallow & strained breath drinking potion | `specB_wav12`; sensory confirmation of irrevocable bodily transformation |
| `13:36` | **リサ** | Sharp terrified gasp as Grace materializes outside/inside elevator | `specB_wav13`; precedes `魔女!?` (`Cue 188`) |
| `14:07` | **リサ & コータ** | Strangled terror gasps/cries as water blasts elevator glass | `specB_wav13`; visceral physical climax of Grace's expulsion |
| `16:05` | **堀越清三 (Seizo)** | **Uncaptioned dying cardiac groan (`うぅ……`)** beneath Cue `227` (`その`) | `specB_wav14`, `specB_17`; marks exact moment of Seizo's fatal collapse at his desk |
| `16:17–16:18` | **コータ** | Soft, hesitant **pre-speech swallow-sigh** before Cue `231` (`彼が一生をかけてつくった`) | `specB_wav14`; signals Kota quietly bracing himself to gently counter Lisa's cynicism |
| `17:46–17:49` | **リサ** | **Choked, trembling sob-gasp sequence** (`っ…ひっ…`) after Lara's `明日はちがうかもしれない` | `specB_wav15`; emotional rupture directly precipitating her inversion of the episode's title line (`Cues 249–250`) |
| `19:49–19:55` | **リサ & コータ** | **Shared relief breaths**: Lisa's tiny fragile **`あ……`** (`~19:50`) answered by Kota's long, trembling exhale **`はぁ……`** (`~19:52–19:55`) | `specB_wav16`; intimate non-verbal de-escalation inside the episode's quietest sustained room hold (`-49.47 dBFS`) |
| `20:31` | **リサ** | **Sharp exertion grunt (`っ！` / `はっ！`)** hurling the potion bottle into the mirror | `specB_wav17`; precedes the episode's loudest dialogue-gap acoustic transient (`peak = -1.46 dBFS`) |
| `20:52–20:54` | **リサ** | **Double horrified gasp** staring into shattered mirror shards showing Grace | `specB_wav17`; bridges Cue `268` (`ん!!`) into Kota's `今のは……` (`Cue 269`) |
| `23:02–23:41` | **ララ** (breathing bed) | Intermittent **tense, breathy anxious panting** across the `41.85 s` time-freeze walk | `specB_wav18`; maintains psychological suspense until Luka's Cue `279` (`ん……?`) |
| `23:56` | **茉里 (Mari)** | **Sharp physical lunge/tackle exertion shout (`えいっ！` / `っ!!`)** charging forward | `specB_wav18`, **`specB_33`→`specB_26`→`specB_34`** (`23:55.5–23:56.8`); kinetic cliffhanger punctuating the cut to `To Be Continued` |

---

## 6. Within-Character Vocal Baselines & Performance Shifts (With Alternative Explanations)

*All baselines and shifts compare each character solely against their own observed vocal range across Episode 06; no acoustic shift is conflated with unmeasured F0/Hz statistics or reduced to a single emotional label.*

### 6.1 リサ (`潮見リサ` — Core Focal Performer)
- **Within-Character Baselines:**
  1. *1783 Childhood Baseline (`Cues 49, 54, 56, 58–66, 69`):* Bright, light, playful upper-mid register with smooth phrasing and warm laughter (`ふふっ`, `ふふふ`).
  2. *2026 Public Docent Mask (`Cues 23–34`):* Smooth, crisp, moderately pitched polite articulation with gentle warmth toward museum children.
  3. *Private / Historical Guarded Baseline (`Cues 35, 38, 41, 200–204, 229–230, 235–237`):* Lowered energy, clipped cadence, restrained breath support, dry aristocratic poise.
- **Major Vocal Shifts & Alternative Explanations:**
  - **Shift A — Royal Composure to Primal Terror (`06:31–08:59`, `Cues 95–127`, `specB_wav08`–`10`):** Drops from poised princess diction into raw open-vowel screaming (`95`, `106`), hurried pitch-elevated pleading (`115–116`), and finally depleted, hollow, fragmented whispering inside the tank (`125–127`: `出して…… / この場所は……嫌…… / 何も……見えない……`). *Alternative explanations:* (i) Acute psychological trauma and helplessness; (ii) physical suffocation/dehydration stress combined with muffled tank acoustics compressing upper harmonics.
  - **Shift B — Vulnerable Tenderness (`11:19–11:31`, `Cues 153–155` & Cold Open `Cues 1–5`, `specB_wav01`, `specB_wav12`):** Slowest, softest, breath-supported melodic cadence in Lisa's entire E06 range (`私を照らす光になって`). *Alternative explanations:* (i) Genuine romantic/emotional attachment to Kota; (ii) post-trauma exhaustion and acute dependency immediately following rescue and potion ingestion.
  - **Shift C — Controlled Seduction vs. Detached Cynicism (`14:47–16:31`, `Cues 206–207` vs. `228–235`, `specB_wav14`):** Low, deliberately paced, breathy invitation to Seizo (`あなたの……新たな 夢……`) contrasts with cool, flat dismissal at his grave (`人間のことばは いちいち大ゲサね` / `……そう……`). *Alternative explanations:* (i) Instrumental manipulation of a human researcher versus true underlying misanthropy; (ii) protective emotional detachment masking dread that Seizo's dying words now prophesy her own approaching dissolution.
  - **Shift D — Lakeside Rupture (`17:35–17:57`, `Cues 245–250`, `specB_wav15`) & Dark-Room Collapse (`18:11–19:43`, `Cues 251–261`, `specB_wav16`):** Rapid shallow hyperventilation culminating in cracked, guttural breakdown wailing (`Cue 261`). *Alternative explanations:* (i) Cumulative grief, jealousy of Lara's freedom, and sensory phobia of darkness triggering circus-tank PTSD; (ii) physiological withdrawal/deterioration as the imitation potion loses efficacy (`効き目が弱まってきたわ`, `もう これ以上は 効かない`).
  - **Shift E — Polarity Reversal to Icy Predatory Certainty (`21:05–21:10`, `Cues 273–274`, `specB_wav17`):** Within `20 seconds` of terror gasps (`Cue 268`, `20:46`), Lisa's voice locks into her lowest, steadiest, cleanest non-trembling delivery in the episode (`やっと……見付けた…… / 魔女はやはりあの家に 居る……！`). *Alternative explanations:* (i) Cognitive re-stabilization through obsessive externalized purpose (finding a concrete target); (ii) manic adrenaline override temporarily suppressing panic and physical symptom awareness.

### 6.2 コータ (`水瀬光太`)
- **Within-Character Baseline:** Soft, earnest, polite, mid-high youthful register with measured `desu/masu` pacing (`Cues 36–43, 134–148, 231–234, 238–241`).
- **Major Vocal Shifts & Alternative Explanations:**
  - **Shift A — Quiet Devotion to Urgent Alarm (`11:07–11:13`, `Cues 149–151`; `13:24`, `Cue 185`; `19:48`, `Cue 262`):** Volume spikes sharply and tempo compresses on every crisis call of **`リサさま!`** (`149`, `151`, `156`, `185`, `262`). *Alternative explanations:* (i) Acute protective alarm; (ii) spatial distance/acoustics requiring projection across a cliff, collapsing cavern, or dark apartment.
  - **Shift B — Stoic Composure to Trembling Desperation (`20:21–20:28`, `Cues 265–266`, `specB_wav17`):** His usually smooth deference fractures into stammered repetition (`……でも ララさまの…… / ララさまの 特別な 力さえ あれば……！`) followed by tiny shaken bewilderment (`リサさま……？`, `Cue 267`) and hushed horror (`今のは…… / まさか……ずっと 見張られていた……？`, `Cues 269, 271–272`). *Alternative explanations:* (i) Fear of watching Lisa dissolve into foam; (ii) own encroaching bodily symptoms (`あなたにも 症状が出ているはず`, `Cue 263`) weakening his breath control.

### 6.3 ララ (`ララ`)
- **Within-Character Baseline:** Young 1783 Lara (`Cues 50–53, 55, 57, 60, 67–68, 70–71`) uses bright, bouncy, open-vowel childish prosody; 2026 Lara (`Cues 13–14, 16, 22, 248, 277–278`) speaks softer, more breathy, and hesitant.
- **Notable Shift (`17:42`, `Cue 248`, `specB_wav15`):** On `……でも……明日はちがうかもしれない`, Lara preserves soft volume and gentle breathiness yet stabilizes her pitch contour without wavering—sounding quietly resolute rather than defensive. *Alternative explanations:* (i) Quiet moral conviction; (ii) tentative wishful gentleness trying not to provoke her visibly distressed sister.

### 6.4 グレイス (`グレイス`)
- **Within-Character Baseline:** Low, resonant, unhurried alto authority with dry sardonic edges (`Cues 12, 15, 17–18, 81, 85–94, 187, 189, 192, 194–196`).
- **Notable Shift (`13:47–14:07`, `Cues 192–196`, `specB_wav13`):** Pivots from amused theatrical mockery (`コッケイだな`) to hard, clipped imperative suppression (`静かにしろ`) when Lisa intrudes on Rowan's rest, ending in icy colloquial dismissal (`人間は地上に帰りな`). *Alternative explanations:* (i) Genuine protective loyalty toward Rowan's wish to sleep; (ii) territorial pride over the sanctuary she constructed.

### 6.5 ローワン (`ローワン`) & 堀越清三 (`研究者`)
- **ローワン (`Cues 72–80` vs. `164–184`):** Shifts from booming, resonant royal proclamation (`1793` throne collapse) to weak, hoarse, heavily paused, breath-starved whispers in `1931` Okishima (`あそこで…… / ララがねむっている……`), surging briefly with strained intensity only on **`我が一族の栄光を取り戻したい……！`** (`Cue 182`). *Alternative explanations:* (i) Severe physical depletion after losing his light (`ほとんど光を失って`); (ii) emotional obsession reigniting momentarily at the thought of dynastic restoration.
- **堀越清三 (`Cues 205, 212–213, 218–221, 223–227`, `specB_wav14`):** Moves from crisp curious middle-aged academic tone (`205`, `212–213`) to hushed, breathless intellectual awe (`218–225`), decaying audibly into aged, raspy, faltering gasps (`だが…… / その` + dying groan `うぅ……`, `Cues 226–227`) tracking decades of aging and terminal exhaustion.

### 6.6 Supporting Ensemble (`茉里`, `誠`, `江万`, `座長`, `ルカ`, `ラブカ`)
- **茉里 (`Cues 19, 275–276` + `23:56` effort shout):** Warm, grounded Shiga/Kansai comfort register at `22:45–22:50` contrasts sharply with her kinetic, uncaptioned action shout (`23:56`, `specB_wav18`, `specB_34`), underscoring her physical/emotional directness.
- **座長 (`Cues 107–112, 118–122, 124`):** Exaggerated theatrical vibrato, rolled emphases, and elongated showman drawls (`ごらんあれ〜`) deliberately clash with Lisa's raw naturalism.
- **ルカ (`Cue 279`, `23:41.47`):** A single low-energy, subtly puzzled breathy nasal **`ん……?`** (`specB_wav18`, `specB_30`), intentionally underplayed against the high-tension freeze frame.
- **ラブカ (`Cues 130, 132`):** Sub-bass, guttural non-human monstrous roars (`ぐぉ〜` / `ぐぉ〜〜〜`, `specB_wav11`, `specB_27`, `specB_29`), providing visceral predatory contrast to human speech in the burning menagerie.

---

## 7. Deterministic Cue-Gap Silence & RMS Floor Architecture (`e06_full.wav`)

All acoustic measurements below were computed deterministically from `e06_full.wav` (`44100 Hz`, stereo PCM, `1440.032 s`) via `audit_e06.py` (`500 ms` sliding window for `min500ms`, stereo RMS/peak in `dBFS`).

### 7.1 Structural Digital Silence vs. Dramatic Interior Holds

| Scene / Gap Span | MKV Clock Range | Duration | `meanRMS` (dBFS) | `min500ms` (dBFS) | `peak` (dBFS) | Acoustic Character & Dramatic Meaning |
|---|---|---:|---:|---:|---:|---|
| Cold Open Pre-Speech (`START → 1`) | `00:00.00–00:11.59` | `11.59 s` | `-50.74` | **`-120.00`** | `-30.44` | True digital silence at episode head rising into soft atmospheric bed |
| OP Sequence (`5 → 6`) | `00:26.41–01:59.40` | `92.99 s` | `-24.70` | **`-120.00`** | `-11.32` | Structural digital silence cut bracketing OP (`00:29–01:59`, `meanRMS -24.56`) |
| Ship Inspection Tension (`98 → 99`) | `06:48.76–06:52.32` | `3.56 s` | `-49.11` | `-55.10` | `-27.00` | Tense quiet deck hold with faint creaks/water before `気味わりィ` |
| Exterior Foreign Port (`106 → 107`) | `07:10.65–07:18.12` | `7.47 s` | `-45.22` | `-72.71` | `-28.38` | Brief near-silent scene cut rising into uncaptioned English barker bed |
| Tank Quiet Fade (`127 → 128`) | `08:59.85–09:14.16` | `14.31 s` | `-40.27` | `-70.60` | `-22.00` | Post-despair (`何も……見えない……`) drop to `-70.60 dBFS` before fire panic erupts |
| Post-Vow Sunset Hold (`155 → 156`) | `11:31.84–11:39.28` | `7.44 s` | `-37.22` | **`-120.00`** | `-15.45` | **Act-break digital silence** separating 1800s cliff vow from 1931 Okishima approach |
| Medicine Pause (`158 → 159`) | `11:44.02–11:47.18` | `3.16 s` | `-50.30` | `-61.50` | `-23.92` | Quiet outdoor hush as Lisa swallows potion on the Okishima stairs |
| Elevator → 1947 Registry Cut (`196 → 197`) | `14:07.92–14:15.07` | `7.15 s` | `-40.63` | **`-120.00`** | `-14.47` | **True digital silence cut** from Grace's water-blast expulsion to Kota's ID booklet |
| 1984–2026 Silent Montage (`235 → 236`) | `16:31.94–17:05.20` | `33.26 s` | `-42.00` | `-61.34` | `-13.30` | Wordless 42-year academic career montage (quiet piano/ambient score) |
| **Dark Room Blackout (`259 → 260`)** | `19:11.06–19:28.15` | `17.09 s` | **`-33.26`** | **`-44.22`** | `-3.05` | **Crucial Forensic Finding:** Visual blackout (`19:20–19:27`, `7.00 s`) is **NOT acoustically silent** (`meanRMS = -33.25 dBFS`, `min500ms = -44.31 dBFS`, `peak = -10.73 dBFS`) — filled with low heartbeat/tinnitus drone and Lisa's trembling breath! |
| Post-Wail Pause Before Kota (`261 → 262`) | `19:43.23–19:48.40` | `5.17 s` | `-42.55` | `-56.14` | `-18.12` | Abrupt acoustic drop after Lisa's breakdown scream as door opens |
| **Kota Relief & Potion Silence (`262 → 263`)** | `19:49.74–20:08.62` | `18.88 s` | **`-49.47`** | **`-56.99`** | `-22.00` | **Longest sustained low-floor interior dramatic silence** in E06 (broken only by uncaptioned shared relief breaths `19:49–19:55`) |
| **Quiet Symptom Pause (`263 → 264`)** | `20:11.82–20:18.13` | `6.31 s` | **`-52.57`** | `-56.28` | `-29.42` | **Quietest non-cut dialogue gap (`meanRMS = -52.57 dBFS`)** as Kota looks down in guilty silence before Lisa's `もう これ以上は 効かない……` |
| **Mirror Shatter Transient (`266 → 267`)** | `20:28.48–20:38.65` | `10.17 s` | `-30.91` | `-55.74` | **`-1.46`** | **Loudest dialogue-gap transient in E06 (`-1.46 dBFS`)** — Lisa's uncaptioned throw grunt + shattering glass |
| Post-Mirror Reflection Cut (`267 → 268`) | `20:39.95–20:46.72` | `6.77 s` | `-44.15` | **`-123.23`** | `-18.14` | Sharp near-black/digital-floor dip (`-123.23 dBFS`) priming Grace's mirror apparition |
| ED Sequence (`274 → 275`) | `21:10.68–22:45.41` | `94.73 s` | `-24.54` | **`-120.00`** | `-3.23` | Structural digital silence bracketing ED song (`21:13–22:42`, `meanRMS -24.28`) |
| Epilogue Freeze / Luka Walk (`278 → 279`) | `22:59.62–23:41.47` | `41.85 s` | `-31.89` | `-49.13` | `-7.33` | Longest non-song dialogue gap (`41.85 s`), sustained by freeze chime, wind ambience, and anxious breath |
| Post-Cue 279 Cliffhanger (`279 → END`) | `23:43.01–24:00.03` | `17.02 s` | `-30.55` | **`-120.73`** | `-7.27` | Mari's `23:56` lunge shout + cut to digital silence at `To Be Continued` |

### 7.2 Acoustic Summary Takeaway
Episode 06 reserves **true digital silence (`≤ -120 dBFS`) strictly for macro-structural transitions** (Cold Open head, OP/ED cuts, the `11:31` cliff-vow act break, the `14:07` elevator-to-1947 leap, the `20:40` pre-mirror-apparition drop, and the `23:57` cliffhanger cut). By contrast, its most intense psychological climax—the pitch-black apartment (`19:20–19:27`)—remains loudly pressured at **`-33.25 dBFS`** via heartbeat/tinnitus drone, while **true interior acoustic stillness arrives only after Kota enters** (`-49.47 dBFS` across `18.88 s`, dropping further to **`-52.57 dBFS`** across `20:11–20:18`), making the sudden **`-1.46 dBFS`** bottle-shatter explosion at `20:31` maximally jarring.

---

## 8. Diagnostic Media & Audit Asset Index (E06 Primary-Derived Only)

- **Continuous AV Segments Auditioned:** `E06_seg1_00m00s_06m10s.mp4`, `E06_seg2_06m00s_12m10s.mp4`, `E06_seg3_12m00s_18m10s.mp4`, `E06_seg4_18m00s_24m01s.mp4`.
- **Lossless PCM WAV Extracts Auditioned (`01_Working_Media\E06\diag\`):** `specB_wav01_00m10s_00m28s_cold_open.wav` through `specB_wav18_22m44s_23m59s_epilogue_cue279.wav` (18 clips) + full-episode `e06_full.wav` (for deterministic RMS).
- **GPU-Decoded `1080p` Verification Stills Inspected (`01_Working_Media\E06\diag\`):** `specB_01_02m04s_kei_ema.png` *(note: filename retains legacy `kei`; verified ED kanji is **`誠`**)* through `specB_34_23m56s8_tackle2.png` (34 stills, including `specB_22_21m21s_ed_cast.png` ED cast card, `specB_27`/`specB_29` confirming `ラブカ` frilled shark, and `specB_30` confirming `ルカ` on Cue `279`).
