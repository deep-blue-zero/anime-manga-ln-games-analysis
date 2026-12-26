---
title: "Chainsaw Man — Visual, Language and Recurrence Register"
artifact_id: CM_FORM_REGISTER
artifact_type: visual_language_recurrence_register
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: CM-INITIAL
authority_scope: "Page grammar, Japanese linguistic/graphic voice, rendering-register boundaries, recurrences, and readability debts through CM-JP-V01"
source_boundary: "Japanese main manga V01 admitted and closed (CM-JP-V01 / CM-WV-0001); V02–V24 unadmitted"
created: 2026-11-07
last_updated: 2026-12-26
---

# Visual, language and recurrence register

## Responsibility

Track page construction, Japanese written/graphic expression and evidenced recurrence without replacing full close readings. No page or quotation is inspected at INITIAL.

## Schemas

| Record / key | Required fields |
|---|---|
| Page form `CM-V-nnnn` | Exact page/panel/spread; verified reading/facing order; framing/gaze/gutters/borders; silence/reaction/omission; described feature; effect hypothesis; rival; source frontier and full analysis |
| Japanese expression `CM-L-nnnn` | Speaker/thinker/narrator/recipient; exact balloon/region; short verified Japanese; quote state; ruby/base/address/modality/ellipsis; speech act/objective; register; gloss alternatives; graphic lettering distinction; contextual controls |
| Rendering/tonal shift `CM-F-nnnn` | Exact pages; local rendering convention; change and possible function; literal versus framing alternatives; causal/ethical limits; counterexample; full argument |
| Recurrence `CM-X-nnnn` | Paired/multiple exact occurrences; repeated and changed feature; selection basis; thematic/formal relation proposed; counterinstances; confidence; competing interpretation |
| Visual/text debt `CM-VD-nnnn` | Missing/unreadable/misordered region; affected claim; required inspection/retrieval; owner; actual resolution |

Quote states are EXACT_VERIFIED / WORKING_TRANSCRIPTION / PARAPHRASE. OCR alone is never exact verification. Sound effects are drawn sound/state/manner conventions, not performed audio. Still panels do not supply exact omitted motion. A page-turn argument needs verified facing-page layout.

## Update and anti-compression rules

After each full accepted reading append evidence with source-specific feature/effect/alternative reasoning in its full prose home. Include silent and routine pages where consequential, not only striking images. Record scoped no-material-addition when appropriate; uninspected pages never count as reviewed.

Compare voice across recipients and ordinary/pressured contexts. Trace appraisal, objective, speech act and recipient-conditioned register. Tone, symbolism and recurrence need variation and counterexamples. A stylistic change is not automatically a literal change in fictional conditions.

A corrected page mapping triggers retrieval review and claim dependency updates. Preserve prior form/voice interpretations through versioned claims. Checkpoint review tests memorable-example bias and whether a summary discarded the graphic or Japanese basis of an argument.

| Administrative ID | Initial gap | State | Closure |
|---|---|---|---|
| CM-VA-001 | No page form/spread/lettering inspection | **POPULATED_THROUGH_V01** (`CM-V-0001`–`0008`, `CM-F-0001`–`0004`, `CM-VD-0001`–`0005`) | Continues sequentially across `V02`–`V24` |
| CM-VA-002 | Japanese attribution/register evidence unknown | **POPULATED_THROUGH_V01** (`CM-L-0001`–`0007`, `46` `2x` crops) | Continues sequentially across `V02`–`V24` |
| CM-VA-003 | No recurring visual/language pattern established | **INITIALIZED_AT_V01** (`CM-X-0001`–`0006` with mandatory counterinstances) | Cross-volume verification begins at `V02`–`V04` / `CM_CP01` |

| History ID | Date | Operation | Result |
|---|---|---|---|
| CM-VH-001 | 2026-11-07 | Initialized form/language/recurrence/debt schemas | No visual, tonal or voice findings |
| CM-VH-002 | 2026-12-26 | Integrated `CM-JP-V01` (`CM-WV-0001`) accepted reading ([V01 reading](readings/CM_JP_V01_READING.md)) | Added `CM-V-0001`–`0008`, `CM-L-0001`–`0007`, `CM-F-0001`–`0004`, `CM-X-0001`–`0006`, `CM-VD-0001`–`0005` |

## Volume 01 (`CM-JP-V01` / `CM-WV-0001`) Form, Voice, Rendering & Recurrence Records

### Page Grammar & Visual Form (`CM-V-0001`–`CM-V-0008`)

| Visual ID | Feature & Exact Locators | Effect Hypothesis & Plausible Alternative / Counter-Pattern |
|---|---|---|
| `CM-V-0001` | Four true double-page art spreads (`i0006`–`i0007`, `i0048`–`i0049`, `i0052`–`i0053`, `i0188`–`i0189`) | Evolves from right-edge inset staging (Ch. 1) to sole borderless, marginless, dialogueless aerial full-bleed spread (Ch. 7); alternative: serialized tankōbon cliffhanger & opening-spread magazine layout. |
| `CM-V-0002` | Three-tier memory-coding system (`i0015`–`i0019`, `i0032` bot–`i0035`, `i0175`–`i0177` solid black gutters; `i0041`–`i0169` white gutters + horizontal halftone; `i0186` airy white gutters + light sketch) | Separates trauma/ferality from brief operational recalls and tender Pochita relief (`i0186`); `i0178` returns cleanly to white gutters. |
| `CM-V-0003` | Locked-camera twin full-page zero-SFX shock cut (`i0138`–`i0139`) | Converts the RTL center gutter into a deadpan cinematic hard cut outside Nerima Station phone booth with zero drawn SFX; alternative: spatial economy eliminating descent panels. |
| `CM-V-0004` | Decompressed silence & graphic fade (`i0030`–`i0031`, `i0107 / panels 3–5`, `i0177 / panels 4–6`) | Wordless black-void blade slashes, three horizontal commuter crowd strips, and three stepping gray-to-black fade panels regulate dread without narration. |
| `CM-V-0005` | Tripartite chapter-closing evolution (`i0059`, `i0085`, `i0109` wide pull-backs vs. `i0129`, `i0149`, `i0169` tight facial close-ups vs. `i0188`–`i0189` full-bleed spread) | Shifts from wide social/spatial framing (Ch. 1–3) to intimate/hostile interpersonal stakes (Ch. 4–6) to kinetic aerial climax (Ch. 7). |
| `CM-V-0006` | Architectural scale inversion (`i0154 / panel 1`) vs. monster scale (`i0007`, `i0026`, `i0088`, `i0164`) | Foreground silhouetted Makima towers visually over four diminutive seated state officials beneath tall arched windows. |
| `CM-V-0007` | Character-specific iris geometry vs. peak-threat eye suppression (`i0055`, `i0128`, `i0144`, `i0155`, `i0183` vs. `i0024`, `i0067`, `i0134`, `i0157`) | Concentric rings (Makima), crosshairs (Power), and circular black pupil (Bat Devil) mark alterity, counter-balanced by eye-obliteration/mouth-crops at moments of maximum coercion. |
| `CM-V-0008` | Four drawn SFX graphic strata (`i0012` `ベっ`, `i0044` `ザヴン`, `i0048`–`i0049` `ギギギ`+`ギガ`/`ギャガ` over `あああああ`, `i0075` `ピキ`, `i0097` `プッ`/`ベチャ`, `i0187` `イイイイ`) | Coarse screentone mechanical, heavy solid ink, hollow hatched vibration, and thin domestic line function strictly as graphic inscriptions (never performed audio). |

### Japanese Linguistic & Graphic Voice (`CM-L-0001`–`CM-L-0007`, All `EXACT_VERIFIED`)

| Voice ID | Speaker / Scope | Exact Verified Form & Control Observations |
|---|---|---|
| `CM-L-0001` | Denji (`i0005`–`i0186`) | Stratified `俺`/`オレ` code-switching, schooling-gap lexical errors (`ぶたい？` `i0104`, `魔人ってナニ？` `i0114`, `嘘なんとか名誉なんとか罪` `i0143`), pixel-verified full-sized `え` slang orthography (`汚え`, `臭え`, `いねえ`), and Ch. 7 split between shouted slang (`オレの胸ェ返せ！`, `i0184`) and clean plain-literary interiority (`どんな気持ちで眠ってたんだろう`, `i0186`). |
| `CM-L-0002` | Makima (`i0058`–`i0158`) | Four-tier control register (`私`/`キミ` intimate handler, agentless bureaucratic passive `悪魔として処分されます` `i0106`, civic `です/ます` `i0065`, upward `一匹`/`最近拾った子犬です` `i0155`), semantic ruby subversion `公安(ウチ)` (`i0067`), and literary ateji `浪漫的(ろうまんてき)` (`i0081`). |
| `CM-L-0003` | Hayakawa Aki (`i0091`–`i0158`) | Sharp vertical split (`俺`/`お前` rough masculine to Denji vs. strict `です/ます` to Makima) and ideological recipient-filter distortion paraphrasing Denji as 「だらだら生きたいだけ」 (“just wants to live lazily”, `i0158`). |
| `CM-L-0004` | Power (`i0128`–`i0180`) | Archaic `ワシ`/`ウヌ`/`〜じゃ` idiolect verified authentic in wilderness solitude (`i0175`–`i0177`, refuting Denji's `キャラ作り` accusation `i0143`), punctured by modern slang (`超`, `詰み`, `設定`) and stripped instantly under Makima's gaze (`でっ できるっ`, `i0144`). |
| `CM-L-0005` | Devils (`i0018`–`i0184`) | Pochita's serene `私` contract echo (`i0039`–`i0040`), Zombie Devil's boyish slang `僕` (`i0027`), Muscle Devil's gamer punk `オレ` (`i0074`), and Bat Devil's pompous full-course culinary `私`/`貴様` (`i0165`, `i0183`). |
| `CM-L-0006` | Translation Ambiguities (`i0014`–`i0152`) | Preserved double-meanings: `抱く`/`抱かれる` (active vs. passive holding `i0021` vs. hug/sex collision `i0109`), `いいなよ` (= `言いなよ` `i0062`), subjectless `死ぬまで一緒に働こうって事` (`i0106`), literal vs. figurative `俺のココで生きてる` (`i0152`), and `ナマコ` vs. `ナメコ` (`i0138`–`i0140`). |
| `CM-L-0007` | Balloon Typography (`i0016`–`i0186`) | Oval dialogue, jagged shouts, wavy/trembling terror/fragility (`i0056`, `i0144`), scalloped mutter clouds (`i0023`, `i0085`), radiating spiky memory bursts (`i0122`, `i0125`), unbordered interiority (`i0029`, `i0043`, `i0185`–`i0186`), and katakana alienation (`ムネダ？`, `i0126`). |

### Rendering & Tonal Shifts (`CM-F-0001`–`CM-F-0004`)

| Shift ID | Locators | Non-Literal Framing vs. Literal Diegetic Boundary |
|---|---|---|
| `CM-F-0001` | `i0037 / panel 2`–`i0039` vs. `i0037 / panel 1`, `i0040` | Clean bright mental dumpster-space restores Denji's hoodie, sneakers, and eyepatch for Pochita's contract dialogue, strictly demarcated from literal shirtless dismemberment (`i0037 / panel 1`) and two-eyed awakening (`i0040`). |
| `CM-F-0002` | `i0056`, `i0063`, `i0067`, `i0106`, `i0134` | Subjective focalizations of Makima—sunlit radiant halo (`i0056`), vertical ink-line face erasure (`i0067`), backlit dark screentone (`i0106`), scan-line looming silhouette (`i0134`)—code perceived allure/dread without literal physical transformation. |
| `CM-F-0003` | `i0001`, `i0061`, `i0111`, `i0197`–`i0199` | Pop-color fluorescent covers/flaps and symbolic Ch. 4 title plate (`i0111` buckled dog collar and five disembodied leashes) are non-diegetic thematic paratext, not literal story events. |
| `CM-F-0004` | `i0089`, `i0131`, `i0136`, `i0149`, `i0191` vs. `i0040`–`i0187` | Horror-stippled lust (`i0089`), afterimage heads (`i0131`), demon-Aki caricature (`i0136`), mock-shonen gravity (`i0149`), and cartoon gag rage (`i0191`) contrast sharply with persistent literal bodily changes (eye regeneration `i0040`, crust retraction `i0057`, muscle tendrils `i0075`, blood coagulation `i0137`, arm regrowth `i0167`). |

### Early Recurrences with Mandatory Counterinstances (`CM-X-0001`–`CM-X-0006`)

| Recurrence ID | Pattern & Exact Occurrences | Proposed Function & Mandatory Counterinstances |
|---|---|---|
| `CM-X-0001` | Canine servitude (`犬` / `飼われる` / `ワン`: `i0005`, `i0012`, `i0024`, `i0058`, `i0066`, `i0083`, `i0111`, `i0155`) | Links yakuza bondage to Public Safety kennel management; *counterinstances:* opportunistic joyful `ワン！` milking hand-feeding (`i0082`–`i0083`) and affectionate dog-loyalty allusion (`i0147`). |
| `CM-X-0002` | Food & scarcity baselines (`i0010`, `i0013`, `i0021`, `i0059`, `i0064`, `i0083`, `i0112`, `i0145`, bonus `i0191`) | Tracks Denji's material upgrade and hedonic ceiling; *counterinstance:* achieving abundance (`i0112`, `i0123`) produces emptiness rather than satisfaction. |
| `CM-X-0003` | Olfactory appraisal (`匂い`: `i0055`, `i0081`, `i0135`–`i0136`, `i0171`, `i0175`) | Serves as predatory/diagnostic sensory channel; *counterinstance:* Bat Devil's acute smell fails to predict Denji's revolting blood taste (`i0166`). |
| `CM-X-0004` | Doors & thresholds (`i0022`–`i0023`, `i0054`, `i0090`, `i0115`, `i0120`, `i0156`, `i0163`, `i0169`) | Frames regime shifts and ambushes; *counterinstances:* three major violent clashes unfold in open outdoor spaces (`i0070`–`i0077`, `i0138`–`i0139`, `i0183`–`i0189`). |
| `CM-X-0005` | Necktie-over-chest close-up framing (`i0124`, `i0129`, `i0152`, `i0153`) | Anchors Denji's breast fixation and restraint; *counterinstance:* at Ch. 7 climax (`i0185`–`i0186`), framing pivots completely to Pochita's starter cord and memory. |
| `CM-X-0006` | Parallel pet-loss chapter titles (`ポチタの行方` `i0061` vs. `ニャーコの行方` `i0171`) | Structural mirror binding Denji's and Power's grief across halves of V01; *counterinstance:* Pochita stays inside Denji by choice, whereas Nyāko is seized by third-party coercion. |

### Visual & Textual Readability Debts (`CM-VD-0001`–`CM-VD-0005`)

| Debt ID | Locator | Observed Limitation | Analytical Impact & Status |
|---|---|---|---|
| `CM-VD-0001` | `CM-JP-V01 / Ch.3 / i0099 / panels 2–3` | Seven identical highly stylized angular kick-rhythm SFX glyphs resist unambiguous kana transcription at `764x1200` and `2x`. | `LOGGED_NON_BLOCKING` (kinetic rhythm fully verified; no claim depends on phonetic spelling). |
| `CM-VD-0002` | `i0098` (`キ[clipped]`), `i0167` (`キキイ`/`ギギイ`), `i0185` (`ボゴ[ン]`) | Margin bleeds clip outer strokes of oversized drawn SFX. | `LOGGED_NON_BLOCKING` (physical impacts visually clear). |
| `CM-VD-0003` | `CM-JP-V01 / Ch.6 / i0161 / panels 5–6` | Stylized jagged blood-solidification SFX cluster resists single-kana certainty. | `LOGGED_NON_BLOCKING` (blood mallet formation directly visible). |
| `CM-VD-0004` | `i0044` (`ザヴン`/`ガヴン`), `i0032` (`ブワン`/`ブゥン`), `i0179` (`ゴワン`/`ゴクン`) | Halftone grain / brush-stroke proximity creates minor calligraphic reading variance on three SFX clusters. | `LOGGED_NON_BLOCKING` (dual variants explicitly retained). |
| `CM-VD-0005` | `CM-JP-V01 / Ch.6 / i0151` & `i0153` | Duplicate printed chapter header `[第6話] 使役`. | `LOGGED_NON_BLOCKING` (cross-referenced in `CM-SD-0001`). |
