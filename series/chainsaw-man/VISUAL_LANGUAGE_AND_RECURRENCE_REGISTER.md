---
title: "Chainsaw Man — Visual, Language and Recurrence Register"
artifact_id: CM_FORM_REGISTER
artifact_type: visual_language_recurrence_register
version: "2.3"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: CM-INITIAL
authority_scope: "Page grammar, Japanese/multilingual linguistic & graphic voice, rendering-register boundaries, recurrences, and readability debts through CM-JP-V10, longitudinally reconciled through immediate early CM_CP04 (CM-R-0111–0115)"
source_boundary: "Japanese main manga V01–V10 admitted, closed, and longitudinally reconciled through CM_CP04 (CM-JP-V01 / CM-WV-0001 through CM-JP-V10 / CM-WV-0010); V11–V24 unadmitted"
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
| CM-VA-001 | No page form/spread/lettering inspection | **POPULATED_THROUGH_V10** (`CM-V-0001`–`0079` [incl. `CM-V-0002.v8` confirmed `100%` across `1,754` story pp., `CM-V-0013` ringed-iris / subjugated Division 5 / canine-eyed Pochita heart ocularity, `CM-V-0014.v8` historic Pochita spacer rupture at `66/77` (`85.7%`) in-narrative / `73/85` (`85.9%`) or `73/86` (`84.9%`) total, `CM-V-0017` `66` cumulative true spreads], `CM-F-0001`–`0059`, `CM-VD-0001`–`0082` [`CM-VD-0070` closed at `V10`]) | Continues sequentially across `V11`–`V24` |
| CM-VA-002 | Japanese attribution/register evidence unknown | **POPULATED_THROUGH_V10** (`CM-L-0001`–`0088`, verified `2×` crops across `V01`–`V10` incl. `62` unique Principal crops [`70` reads] across `55` `V10` pages) | Continues sequentially across `V11`–`V24` |
| CM-VA-003 | No recurring visual/language pattern established | **RECONCILED_THROUGH_CM_CP04** (`CM-X-0001`–`0066` with mandatory counterinstances across `V01`–`V10`; `CM-X-0066` & `CM-VD-0080` reconciled via `CM-R-0111`–`0115`) | Continues sequentially from `V11` through `V24`, next checkpoint `CM_CP05` at or before `V14` |

| History ID | Date | Operation | Result |
|---|---|---|---|
| CM-VH-001 | 2026-11-07 | Initialized form/language/recurrence/debt schemas | No visual, tonal or voice findings |
| CM-VH-002 | 2026-12-26 | Integrated `CM-JP-V01` (`CM-WV-0001`) accepted reading ([V01 reading](readings/CM_JP_V01_READING.md)) | Added `CM-V-0001`–`0008`, `CM-L-0001`–`0007`, `CM-F-0001`–`0004`, `CM-X-0001`–`0006`, `CM-VD-0001`–`0005` |
| CM-VH-003 | 2026-12-26 | Integrated `CM-JP-V02` (`CM-WV-0002`) accepted reading ([V02 reading](readings/CM_JP_V02_READING.md)) | Revised `CM-V-0002` Tier 1 (extended multi-page analepsis); added `CM-V-0009`–`0015`, `CM-L-0008`–`0015`, `CM-F-0005`–`0009`, `CM-X-0007`–`0011` (plus V02 audits of `CM-X-0001`–`0006`), `CM-VD-0006`–`0012` |
| CM-VH-004 | 2026-12-26 | Integrated `CM-JP-V03` (`CM-WV-0003`) accepted reading ([V03 reading](readings/CM_JP_V03_READING.md)) | Revised `CM-V-0002` to `.v3` (autonomous scene-level analepsis across `i0050`–`i0057`, `i0097`, `i0110`–`i0113`); added `CM-V-0016`–`0022`, `CM-L-0016`–`0023`, `CM-F-0010`–`0014`, `CM-X-0012`–`0016`, `CM-VD-0013`–`0020` under `CM-TX-0003` |
| CM-VH-005 | 2026-12-26 | Integrated `CM-JP-V04` (`CM-WV-0004`) accepted reading ([V04 reading](readings/CM_JP_V04_READING.md)) under `CM-TX-0004` | Revised `CM-V-0002` to `.v4` (dual-boundary partial bracket `i0048`–`i0049`, white-margin bridge reset `i0124` P1, `4` bereavement counterinstances) and `CM-V-0014` to `.v2` (`9/9` in-narrative / `25/25` cumulative; intra-chapter parity spacer `i0150`); extended `CM-V-0013` (six-tier ocularity) & `CM-V-0017` (`22` margin breaches); added `CM-V-0023`–`0027`, `CM-L-0024`–`0031`, `CM-F-0015`–`0021`, `CM-X-0017`–`0022`, `CM-VD-0021`–`0032` |
| CM-VH-006 | 2026-12-26 | Applied `CM_CP01` (`V01`–`V04`) longitudinal formal reconciliation ([checkpoints/CM_CP01.md](checkpoints/CM_CP01.md)) | Reconciled `CM-V-0014.v2` Pochita motif-postscript count across `V02`–`V04` as `25/25` in-narrative (`8+8+9`) and `28/28` including all three post-freeze closing motif spacers (`V02 / i0188`, `V03 / i0186`, `V04 / i0190`; correcting V04's `26/26` total) plus `4/7` `V01` proto-echoes; refined `CM-V-0019` (`V03 / i0180`) precision note to "corpseless somatic erasure retaining pre-existing `i0138` gunshot shirt stain"; confirmed `32/32` `CM-VD-0001`–`0032` debts non-blocking |
| CM-VH-007 | 2026-12-26 | Integrated `CM-JP-V05` (`CM-WV-0005`) accepted reading ([V05 reading](readings/CM_JP_V05_READING.md)) under `CM-TX-0005` | Revised `CM-V-0002.v4` → `CM-V-0002.v5` (oneiric black-margin door dream `i0086`–`i0088`) & `CM-V-0014.v2` → `CM-V-0014.v3` (`33/34` in-narrative / `37/38` total after non-Pochita black act-break card `i0092` & intra-Ch. 43 dialogue-responsive parity spacer `i0176`); updated `CM-V-0013` ocular taxonomy with Angel Devil & Reze non-geometric counterinstances; added `CM-V-0028`–`0031`, `CM-L-0032`–`0041`, `CM-F-0022`–`0028`, `CM-X-0023`–`0029`, `CM-VD-0033`–`0042` |
| CM-VH-008 | 2026-12-26 | Integrated `CM-JP-V06` (`CM-WV-0006`) accepted reading ([V06 reading](readings/CM_JP_V06_READING.md)) under `CM-TX-0006` | Refined `CM-V-0002.v5` → `.v6` (`0/175` solid-black outer margins + 3 white-margin single-panel recollection controls `i0083` P2, `i0139` P5, `i0158` P6) & `CM-V-0014.v3` → `.v4` (`41/42` = `97.6%` in-narrative / `46/47` = `97.9%` incl. 5 post-freeze closers); updated `CM-V-0013` (`i0083` P2 Ocular Rosetta Stone, eyeless Bomb/Typhoon, 6-eyed Shark Beam, `i0050` P5 scarred `×`-eyelid control); added `CM-V-0032`–`0038`, `CM-L-0042`–`0051`, `CM-F-0029`–`0034`, `CM-X-0030`–`0035`, `CM-VD-0043`–`0051` |
| CM-VH-009 | 2026-12-26 | Integrated `CM-JP-V07` (`CM-WV-0007`) accepted reading ([V07 reading](readings/CM_JP_V07_READING.md)) under `CM-TX-0007` | Confirmed `CM-V-0002.v6` `100%` across `9/9` V07 black-margin story leaves (`i0008` top, `i0018` feathered diagonal spine wedge, `i0019`–`i0022` top, `i0052`–`i0054`) with white-spine exterior balcony-door control (`i0121` + crescent latch) & paratextual epistemic rider on segregated post-freeze omake `i0199`; updated `CM-V-0014.v4` → `.v5` (`49/51` = `96.1%` in-narrative / `55/57` = `96.5%` incl. 6 post-freeze closers after parity card `i0132` & eight-tentacle octopus Pochita `i0196`); extended `CM-V-0013` (`2×`-verified two-horned Fiend double-ringed irises, stitched Fiend grayscale charcoal-sclera double-ringed iris, Master starburst pupil, ponytail Fiend plain-iris contract scan); added `CM-V-0039`–`0046`, `CM-L-0052`–`0061`, `CM-F-0035`–`0041`, `CM-X-0036`–`0043`, `CM-VD-0052`–`0061` (`29` cumulative true spreads; `61/61` non-blocking debts) |
| CM-VH-010 | 2026-12-26 | Integrated `CM-JP-V08` (`CM-WV-0008`) accepted reading ([V08 reading](readings/CM_JP_V08_READING.md)) under `CM-TX-0008` | Confirmed & refined `CM-V-0002.v6` → `.v7` (`REFINED_SUBPAGE_GRANULARITY — NOT FALSIFIED`: cross-turn split black outer margins `i0063` lower ~`70%` → `i0064` upper ~`32%` vs. `6` white-spine dark present-tense controls, Hell, & Cosmo library); updated `CM-V-0014.v5` → `.v6` (`57/59` = `96.6%` in-narrative / `64/66` = `97.0%` incl. 7 post-freeze closers; `i0148`→`i0168` two-chapter flaming Pochita continuity); expanded `CM-V-0013` (Santa Claus 4-stage dynamic ocular metamorphosis, Darkness 4-head ocular hierarchy, Cosmo asymmetric dual-ocular anomaly, Violence 4 blank oval eyes, Aldo unscarred left eye) & `CM-V-0017` (`i0060` severed-arm border replacement); added `CM-V-0047`–`0060` (`CM-V-0060` tagged `POST_FREEZE_PARATEXT`), `CM-L-0062`–`0067`, `CM-F-0042`–`0045`, `CM-X-0044`–`0050`, `CM-VD-0062`–`0068` (`38` cumulative true spreads; `68/68` non-blocking debts) |
| CM-VH-011 | 2026-12-26 | Integrated `CM-JP-V09` (`CM-WV-0009`) accepted reading ([V09 reading](readings/CM_JP_V09_READING.md)) under `CM-TX-0009` | Confirmed & sharpened `CM-V-0002.v7` (`100%` across `8/8` qualifying black-margin retrospective leaves `i0013`–`i0015` & `i0084`–`i0088` [incl. `i0084` right-margin vertical monologue], decisively proven by Ch. 77–79 white-margin synchronous hallucination/counterfactual sequences & `i0043` horizontal line-screen instant flash); updated `CM-V-0013` (subjugation-induced ocular hollowing vs. eyeless pistol-skull Gun Devil), `CM-V-0014.v6` → `.v7` (`65/68` = `95.6%` in-narrative / `72/75` = `96.0%` total; unique pure-white Gun-Devil Pochita `i0110` + solid-black parity card `i0008`), & `CM-V-0017` (`14` Ch. 75–79 true spreads → `52` cumulative + `5` frame-breach classes); added `CM-V-0061`–`0069`, `CM-L-0068`–`0077`, `CM-F-0046`–`0052`, `CM-X-0051`–`0058`, & `CM-VD-0069`–`0073` (`73/73` non-blocking debts) |
| CM-VH-012 | 2026-12-26 | Applied `CM_CP03` (`V07`–`V09`, cumulative `V01`–`V09`) direct `STILL_IMAGE` reconciliation ([checkpoints/CM_CP03.md](checkpoints/CM_CP03.md)) | Reconciled `CM-V-0002.v7` → `CM-V-0002.v8` via `CM-R-0095`, restoring `CM-R-0038` (`V05 / i0086`–`i0088`) and `V07 / i0008` top-half autonomous oneiric sleep-dream alley-door solid-black outer margins alongside chronological flashbacks (including pixel-confirmed `V07 / i0052`) while preserving all four white-margin synchronous waking/dying interior & counterfactual control families (`V06 / i0139` P5; `V09 / i0027, i0043, i0129, i0142`–`i0185, i0190`–`i0191`); verified `CM-V-0014.v7` (`65/68` / `72/75`), `52` cumulative spreads, and `73/73` non-blocking `CM-VD` debts unchanged |
| CM-VH-013 | 2026-12-26 | Integrated `CM-JP-V10` (`CM-WV-0010`) accepted reading ([V10 reading](readings/CM_JP_V10_READING.md)) under `CM-TX-0010` | Confirmed `CM-V-0002.v8` `100%` across `1,754` story pp. (`0/174` black-margin story leaves; `i0057`–`i0062` white-margin waking psychic door space with `i0060`–`i0062` Makima costume shift; `i0076` left-only `~5%` white inner-spine margin); recorded historic rupture `CM-V-0014.v8` (`1/9` in-narrative Pochita spacer `i0026`, `7` black `チェンソーマン` (“Chainsaw Man”) act-break cards + `1` solid-black parity card `i0110` + `0` post-freeze Pochita → `66/77` [`85.7%`] in-narrative and `73/85` [`85.9%`] or `73/86` [`84.9%`] total); updated `CM-V-0013` (ringed-iris close-ups, blank subjugated Division 5 irises, `i0182` P2 living canine-eyed Pochita heart) and `CM-V-0017` (`14` true spreads → `66` cumulative); added `CM-V-0070`–`0079`, `CM-L-0078`–`0088`, `CM-F-0053`–`0059`, `CM-X-0059`–`0066`, `CM-VD-0074`–`0082`, and closed `CM-VD-0070` (`i0111`–`i0149` Kobeni intact arms) |
| CM-VH-014 | 2026-12-26 | Applied `CM_CP04` (`V10` / cumulative `V01`–`V10`) direct `STILL_IMAGE` visual, voice, recurrence, & debt reconciliation ([checkpoints/CM_CP04.md](checkpoints/CM_CP04.md)) via `CM-R-0111`–`0115` | Verified `CM-V-0002.v8` `100%` across `1,754` story pp. and `CM-V-0014.v8` (`66/77` / `73/85`–`86`); reconciled `CM-V-0073, 0075, 0076` (`i0068` Princi stitches / `i0069` Galgali corpse; `(i0082, i0083)` vs. `(i0084, i0085)`; `(i0092, i0093)` Hell vs. `i0105` Tokyo ceiling breach); reconciled `CM-L-0078, 0080, 0081, 0088` verbatim Japanese & plain-vs.-polite Makima register cleavage (`0` `です` (“is [polite]”)/`ます` (“does [polite]”) on `i0053`–`i0056`); revised `CM-X-0060, 0062, 0066` (retracting non-attested `i0146`–`i0148` Kobeni–Makima plea; grounding `CM-X-0066` in verified sensory tastelessness `i0135` & weaponized "family" doubling); corrected `CM-VD-0080` upstream `6`-digit Hell hand locator from `V08 / i0039` to **`V08 / i0042`** |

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

## Volume 02 (`CM-JP-V02` / `CM-WV-0002`) Form, Voice, Rendering & Recurrence Records

### Substantive Revision to `CM-V-0002` (`REVISED_AT_V02`)
Across `25` solid-black-margin pages in four V02 sequences (`i0028`–`i0032`, `i0109`–`i0118`, `i0141`–`i0143`, `i0174`–`i0181`), Sequence 4 (`i0174`–`i0181` daylight banter, gum payback, howling laughter, warm Chinese dinner) plus `i0112`–`i0114` snowballs falsify a trauma/ferality-only Tier 1 rule. **Revised Tier 1:** Solid black outer margins function as a **macro-container for any extended multi-page analepsis** (retaining elegiac mortality framing as a secondary rival reading), exiting via ink/margin dissolves (`i0032` left tail, `i0119` P1 far-right dry-brush sliver, `i0143` split margin) or clean hard cuts (`i0181`→`i0182`). **Tier 2 confirmed** (`i0051, i0070`–`i0072, i0132`). **Explicit Polarity Contrast:** Outer black gutters (`extended past`) remain strictly distinct from pitch-black inner panel fills inside white margins (`present-tense subjective abyss/isolation` on `i0042, i0092`–`i0093, i0135, i0186`).

### Page Grammar & Visual Form (`CM-V-0009`–`CM-V-0015`)

| Visual ID | Feature & Exact Locators | Effect Hypothesis & Plausible Alternative / Counter-Pattern |
|---|---|---|
| `CM-V-0009` | Five verified V02 main-narrative true spreads (`i0010`–`i0011`, `i0024`–`i0025`, `i0104`–`i0105`, `i0116`–`i0117`, `i0136`–`i0137`) | Expands cross-gutter architecture beyond action into quiet power-geometry triptych (`i0104`–`i0105`), letterboxed documentary disaster (`i0116`–`i0117`), and warped fisheye horror (`i0136`–`i0137`, with Aki silent and Himeno/Kobeni/Power carrying spoken balloon tails below `i0136`). |
| `CM-V-0010` | Locked-camera optical viewfinder to Fox Devil detonation (`i0058`–`i0061`) & blank-void limb erasure (`i0038`–`i0040`) | `i0059` shadow-puppet hand reticle and `i0061` colossal Fox head share identical architectural coordinates (`ショップ`/`特報`/AC units); `i0038` slices Denji's arm with pure white void delaying attacker reveal across the RTL turn to `i0040`. |
| `CM-V-0011` | Facing-page blast shock (`i0114`–`i0115`) & 13-year frontal match-cut (`i0124 / panels 1–2`) | Crosses black gutter directly from young Aki's shy smile into silent house detonation (`i0115`); matches wide-eyed boy Aki to deadpan suited adult Aki across a single narrow white gutter (`i0124`). |
| `CM-V-0012` | 2D orthographic RTL Möbius cutaway (`i0159`) & vertical atrium cages (`i0135, i0183`) | Harnesses Japanese right-to-left reading motion as the literal mechanism returning Aki behind Kobeni from the opposite doorway (`i0159`), bookended by figureless diagonal hotel shafts (`i0135, i0183`). |
| `CM-V-0013` | Multi-eyed concentric ringed iris extension (`i0061, i0062, i0069`) & Ghost Devil invisibility convention (`i0149, i0153`) | Fox Devil echoes Makima's concentric ringed iris geometry purely as observable graphic morphology (no ontological claim); translucent smoke-contoured linework visualizes the diegetically invisible Ghost hand choking Power (`i0153`). |
| `CM-V-0014` | Systematic motif-postscript grammar across all 8 in-narrative Pochita spacers (`i0026`–`i0168`) + post-freeze `i0188` (`POST_FREEZE_PARATEXT`) | Upgrades inter-chapter spacers from generic dividers to structured visual epilogues echoing each preceding chapter's physical/tonal hook (car, amputated forepaw, restored paw, apple slice, blush, pendulum, poked tongue, curled sleep, Himeno wig/eyepatch). |
| `CM-V-0015` | Pixel-verified V02 drawn SFX graphic strata (`i0008`–`i0187`) | Contrasts heavy katakana `ニュ` (`i0017` Bat nozzle) vs. dainty hiragana `にゅ` (`i0152` Power's blade jab), comic hollow `パ ク` over cannibalism (`i0041`), katakana spit `ペッ` (`i0044`), unvoiced `カシ カシ` (`i0082`), `バ ショ` (`i0112`), and recurring doorway `バ タ ン` (`i0075, i0083, i0114`) vs. `ガチャ` (`i0093, i0187`); clipped SFX deferred honestly to `CM-VD`. |

### Japanese Linguistic & Graphic Voice (`CM-L-0008`–`CM-L-0015`, All `EXACT_VERIFIED`)

| Voice ID | Speaker / Scope | Exact Verified Form & Control Observations |
|---|---|---|
| `CM-L-0008` | Phonetic/Graphic Ruby & Kanji Contrast (`i0017, i0032, i0078, i0098, i0120`) | Acoustic kanji/ruby fusion 「波(パ)ア！！」 (“Paa!! [wave blast]”, `i0017`); elision ruby 「早川君家(はやかわくんち)」 (“Hayakawa-kun's place”, `i0078`); Latin-ruby pun 「大丈V(だいじょうブィ)でしょう！」 (“It'll be A-O-V!”, small `ィ`, `i0120`); identical-ruby kanji contrast 「暖(あたた)かくて」 (“warm [vital comfort]”, Power `i0032`) vs. 「温(あたた)かい？」 (“warm [clinical temperature]?”, Makima `i0098`). |
| `CM-L-0009` | Denji (`i0010`–`i0183`) & Civilian Speech-Drift (`i0072`) | Four-tier sociolect: street slang with verified small/full kana (`テメん 腹(はら)ぁ`, `i0010`; `野郎(やろう)の！命(いのち)なんざぁぁ〜！知(し)るかア！！`, `i0015`–`i0016`; `いろいろ言(い)いてえ`, `i0092`); polite `です` despair to Makima (`i0096`–`i0097`); relaxed junior `〜っす`/`〜んす` exclusively to Himeno (`i0169, i0171`); and witness filtration softening `野郎` → `男` (`i0072`). |
| `CM-L-0010` | Makima (`i0078`–`i0121`) | Paternalistic katakana 「キミ」 (“you”, `i0079, i0103, i0105`), nursery/canine double-meaning 「いい子(こ)」 (“good girl/dog”, `i0079`), brief unperformed plain copula slip 「国土交通省(こくどこうつうしょう)からだ」 (“from the Ministry of Land, Infrastructure, Transport and Tourism”, `i0095`), and verified ruby 「災害等(さいがいなど)」 (“disasters and the like”, `i0119`); `0/352` interiority. |
| `CM-L-0011` | Hayakawa Aki Diachronic Shift (`i0064`–`i0182`) | Present-day nominalized command style (`i0064, i0125`), polite `です/ます` to Himeno (`i0077, i0182`), and harsh public `お前らに人権はない` (`i0129`) contrast sharply with blunt, non-keigo youth Aki (`俺はアキ よろしく`, `i0142`; `アンタの問題じゃない`, `i0179`), proving his `敬語` rigor is learned discipline. |
| `CM-L-0012` | Power (`i0029`–`i0171`) | Silent flashback boxes retain authentic archaic `〜じゃ` (`i0029`–`i0032`); binds Ch. 9 via verbatim self-echo 「馬鹿(ばか)みたいな理由(りゆう)じゃ」 (“What an idiotic reason”, `i0030`→`i0036`); coins nickname 「チョンマゲ」 (“Topknot”, `i0087`); pairs archaic syntax with modern slang/malapropisms (`ノーベル賞を発明`, `i0171`). |
| `CM-L-0013` | Himeno, Arai & Kobeni (`i0064`–`i0187`) | Himeno's causative suspicion 「食(た)べたのか 食(た)べさせたのか」 (“Did it eat it, or was it *fed* it?”, `i0123`), geminate 「キッス」 (“kiss [with tongue]”, `i0134`), double-entendre 「一肌(ひとはだ)脱(ぬ)いでやろう！」 (“I'll pitch in / bare a shoulder!”, `i0130`), and mixed-script laugh 「アハハハはハハっ！！」 (“Ahahaha-ha-haha!!”, `i0179`); Arai's formalist `自分`/`乙女`/`貴様` (`i0129`–`i0166`); Kobeni's total sociolect collapse from elongated weeping keigo (`i0163`) to bare devil-echoed imperative 「デンジ…… 食(く)わせろ…」 (“Denji…… feed him to it…”, `i0187`). |
| `CM-L-0014` | Non-Human Speech Architectures (`i0043`–`i0186`) | Leech Devil's sing-song drawl snapping into flat 「殺(ころ)す」 (“I'll kill them”, `i0043`) and heated `アタシ` (`i0054`); Fox Devil's light conversational peer register (`i0062`); unnamed hotel devil's archaic plural contractual address (`i0185`–`i0186`). |
| `CM-L-0015` | Triple Ambiguity of Ch. 16 Title & Post-Freeze Counter (`i0169`–`i0187`, `POST_FREEZE_PARATEXT` `i0189`) | 「はじめての味(あじ)」 (“First Taste”) spans first cigarette (`i0173, i0181`), indirect kiss (`i0182`–`i0183`), and eating Denji (`i0186`–`i0187`); verified ruby 「8時(じ)18分(ぷん)」 (“8:18”, `i0165`); post-freeze `i0189` narrator counts Denji and Pochita as 「二人(ふたり)」 (“two people”). |

### Rendering & Tonal Shifts (`CM-F-0005`–`CM-F-0009`)

| Shift ID | Locators | Non-Literal Framing vs. Literal Diegetic Boundary |
|---|---|---|
| `CM-F-0005` | `Ch.11 / i0085 / panel 2` | Starburst halo and monumental display kanji 「天使(てんし)」 (“Angel”) over toilet-seated Power represent ironic adolescent subjective focalization, immediately punctured by `i0089`'s pad drop. |
| `CM-F-0006` | `Ch.10 / i0053`, `Ch.11 / i0069 / panel 1` | Looming Fox Devil behind Aki in hospital room (`i0069`) and four rival-dream vignettes (`i0053`) are expository conceptual superimpositions, not literal physical manifestations. |
| `CM-F-0007` | `Ch.12 / i0089`–`i0093` | Bright comedic polka-dot halftone during pad reveal (`i0089`) strips progressively into flat gray (`i0090`), charcoal (`i0091`), and weightless black panel void (`i0092`–`i0093`) coding subjective hedonic hollowing. |
| `CM-F-0008` | `Ch.15 / i0147` | Grayscale-converted center-color wash splash (「喫茶鎖鋸」 (“Café Chainsaw”)) is non-diegetic paratextual cover art set for ironic contrast between `i0145` horror and `i0148` combat. |
| `CM-F-0009` | `Ch.16 / i0186 / panel 1` | Hotel corridor dissolves into a pitch-black vertical isolation field behind Denji during the ransom demand—non-literal psychological spotlighting marking his conversion into designated sacrifice. |

### Recurrences with Mandatory Counterinstances (`CM-X-0007`–`CM-X-0011`, plus V02 Audits of `CM-X-0001`–`0006`)
*(V01 `CM-X-0001`–`0006` updated with V02 witnesses and counterexamples in [V02 reading §10.4](readings/CM_JP_V02_READING.md).)*

| Recurrence ID | Pattern & Exact Occurrences | Proposed Function & Mandatory Counterinstances |
|---|---|---|
| `CM-X-0007` | Chewing gum & cigarettes as relational tokens (`GUM` `i0128` vs. gum payback `i0178`; cigarettes `i0173`–`i0182` vs. `V01 / i0097`) | Tracks continuity of Aki's protective loyalty and Himeno's shared-dependence bond; *counterinstance:* Denji refuses smoking and jeers at the indirect kiss (`i0183`). |
| `CM-X-0008` | Numeral `8` / closed-loop confinement & repeating architectural grids (`8階`, `8:18` `i0154`–`i0165`; grids `i0077, i0135, i0183`–`i0184`) | Spatializes institutional and supernatural entrapment; *counterinstances:* water/electricity still run (`i0169`), and intimate bonds open onto gridless sky/snow (`i0112, i0174`). |
| `CM-X-0009` | Bodily-toll contracts, sacrificial coercion & 「使(つか)える」 (“usable”) utility ethics (`i0069, i0077, i0139, i0142`–`i0143, i0151, i0163, i0186`) | Links supernatural organ payment to generational hunter attrition and parental economic coercion; *counterinstance:* transfusion reattaches Denji's arm free of contract (`i0068`), and Himeno/Aki breach utility armor (`i0140, i0178`). |
| `CM-X-0010` | Distinctive iris geometry & eye occlusion (`i0033, i0061, i0095, i0104, i0143`–`i0144, i0151`) | Differentiates alterity and bodily contract loss (Himeno's eye); *counterinstance:* ordinary humans display crisp concentric shock pupils (`i0124, i0162`) and comic panels drop fine iris detail (`i0080, i0128`). |
| `CM-X-0011` | 「頭(あたま)のネジがぶっ飛(と)んでる」 (“screws loose”) anti-fear immunity (`i0021, i0055, i0166`–`i0167, i0180`) | Explains why unhinged/deprived minds outlast fear-harvesting devils; *counterinstance:* Kobeni's `i0187` knife snap proves terror can also produce lethal unhingedness aimed at teammates. |

### Visual & Textual Readability Debts (`CM-VD-0006`–`CM-VD-0012`)

| Debt ID | Locator | Observed Limitation | Analytical Impact & Status |
|---|---|---|---|
| `CM-VD-0006` | `i0014 / panel 4`, `i0017 / panel 3` | Edge-cropped giant hollow kinetic SFX behind car catch and sonic blast resist self-sufficient kana transcription. | `LOGGED_NON_BLOCKING` (physical impacts visually clear). |
| `CM-VD-0007` | `i0019 / panel 5`, `i0008 / panel 4`, `i0040 / panel 1` | Left SFX glyph beside Denji's rubble fist (right `「ヴ」` (“v-”) legible) is finger-occluded/cropped; street signs (`「…本自動車商会」` (“…moto Automotive Co.”), `「メガネ ササキ」` (“Sasaki Eyeglasses”)) partially cropped. | `LOGGED_NON_BLOCKING` (ambient texture only). |
| `CM-VD-0008` | `i0047 / panel 2`, `i0048 / panel 3`, `i0061` | Heavy margin crops/overlap obscure whip/kick SFX (`i0047, i0048`) and trim >60% of lower-left chevron beneath `i0061`'s `「ガ」` (“ga-”), precluding unhedged `ガブ`. | `LOGGED_NON_BLOCKING` (logged honestly as `「ガ[…]」` (“ga-[…]”)). |
| `CM-VD-0009` | `i0062 / panel 4` | Smoke SFX arranges 「オ」 (“o”) right and 「フ」 (“fu”) left (`フオ` LTR against RTL reading order). | `LOGGED_NON_BLOCKING` (spatial layout note). |
| `CM-VD-0010` | `i0101 / panel 1` | Middle glyph of chair-crash `「ガ[…]ラ」` (“ga-[…]ra”) is occluded behind Denji's flipping knee and swivel chair. | `LOGGED_NON_BLOCKING` (prevents assuming `ガタン`). |
| `CM-VD-0011` | `i0109 / panel 2`, `i0124 / panels 3–4`, `i0173 / panel 3` | Hayakawa room poster calligraphy (`「遠山花近」` (“Tōyama Hanachika”, final kanji ambiguous) `10.5`), spines (`「害虫採集」` (“Insect Collecting”), `「マキゴロー」` (“Makigorō”), cropped `JC` `「ファイ[…]」` (“Fi[…]”)), right-cropped calendar (Fri–Sun clipped, exact year unattested); `HOTEL MORIN` vs. 「森野(もりの)ホテル」 (“Morino Hotel”); finger-clipped cigarette pack `ME[...]` (`i0173`). | `LOGGED_NON_BLOCKING` (zero brand/year extrapolation). |
| `CM-VD-0012` | `i0150 / panel 1`, `i0147`, `i0195` | Upper-right hollow spear-impact SFX on `i0150` margin-cropped; `i0147` grayscale-converted color splash; `i0195` colophon omits ISBN and print month/day. | `LOGGED_NON_BLOCKING` (cross-referenced in `CM-SD-0002`, `0004`). |

## Volume 03 (`CM-JP-V03` / `CM-WV-0003`) Form, Voice, Rendering & Recurrence Records

### Substantive Revision to `CM-V-0002` (`CM-V-0002.v3`, `REVISED_AT_V03`)
Refines V02's multi-page rule: across `V01`–`V03`, **solid black outer page margins encode autonomous scene-level analepsis** (1–8+ pages—spanning multi-scene `i0050`–`i0057`, **isolated single page `i0097`** bridged by `i0096 / panel 4`'s horizontal white-to-dark-gray gradient bar, and **mid-page split-margin entry `i0110`** into `i0111`–`i0113` for same-evening recall), while **white outer margins** retain fleeting 1–2 panel cognitive flashes (`i0032` six crosses, `i0035`, `i0108`, `i0136`, `i0158`) and all present-tense pitch-black inner panel fills (dread, dark bedroom, Curse void, `i0062` blackout bar).

### Page Grammar & Visual Form (`CM-V-0016`–`CM-V-0022`)

| Visual ID | Feature & Exact Locators | Effect Hypothesis & Plausible Alternative / Counter-Pattern |
|---|---|---|
| `CM-V-0016` | Four true double-page art spreads (`i0020`–`i0021`, `i0060`–`i0061`, `i0074`–`i0075`, `i0164`–`i0165`) | Symmetrical four-spread arc: right-to-left Eternity tsunami (`i0020`–`i0021`) → perpetual-motion rampage + Himeno interiority (`i0060`–`i0061`) → panoramic tatami banquet baseline (`i0074`–`i0075`) → silent wordless horizontal-speedline blood slash (`i0164`–`i0165`). |
| `CM-V-0017` | Five margin-breaking non-crossing pages (`i0150`, `i0152`, `i0163`, `i0177`, `i0183`) | Escalates frame transgression: `i0150 / panel 2` **dual-border breach** (outer-right Curse finger entry + inner-left nail exit); `i0152 / panel 2` inner-left blade arc; `i0163 / panel 1` top-margin black coat spike; `i0177 / panel 3` outward Snake hand; `i0183 / panels 3–4` `ブオン` & `ヴ` SFX outer-margin breaches (zero gutter crossings). |
| `CM-V-0018` | Wordless cross-cut ambush & acoustic massacre (`i0127`–`i0132`) | Five wordless pages cross-cutting three Tokyo pairs (`i0127`–`i0131`) release into tranquil sunlit dog-walker page `i0132` beneath **seven (`7`)** diminishing hollow white 「パン」 (“*Pan*” — distant gunshot pop) SFX. |
| `CM-V-0019` | Funerary floral echo & bloodless erasure silence (`i0167`, `i0172`, `i0180`) | Standalone floral title portrait (`i0167`) prefigures blossom-bodied Ghost (`i0172`) and 100% wordless empty uniform + lone eyepatch page (`i0180`). |
| `CM-V-0020` | Present-tense temporal-ellipsis bar binary (`i0062 / panel 3` vs. `i0090 / panel 1`) | Narrow white-margined horizontal ellipsis bars code duration tonally: solid-black bar (`i0062`) = 3 grueling days of torture vs. medium-gray stipple bar (`i0090`) = comedic drunken blackout. |
| `CM-V-0021` | Iris extension (`CM-V-0013`) & 100% spacer echo confirmation (`CM-V-0014`) | Adds vertical reptilian slit irises on `CM-S-0045` (`i0177, i0179`); confirms `8/8` narrative Pochita spacers (`i0026`–`i0166`) plus post-freeze `i0186` as exact preceding-chapter motif postscripts. |
| `CM-V-0022` | Pixel-verified V03 drawn SFX taxonomy (`i0007`–`i0184`) | Establishes exact blood-to-vomit sonic rhyme (「ゴクン」 (“*Gokun*” — audible gulp), `i0048`↔`i0096`), 「ガブ」 (“*Gabu*” — deep chomp, `i0048`), 「ングング」 (“*Ngungu*” — noisy gulp) / 「ングン」 (“*Ngun*” — gulp, `i0075, i0077`), Makima's minimalist 「スー」 (“*Sū*” — soft slide) / 「トン」 (“*Ton*” — light set-down, `i0087`–`i0089`), 「シャイイイ」 (“*Shaiii*” — blade ring, `i0145`), 「ピン」 (“*Pin*” — sharp finger flick, `i0150, i0153`), 「フオ」 (“*Fuo*” — dry whoosh, `i0152`, zero dakuten), 「バサァ」 (“*Basā*” — coat snap, `i0163`), and silent vanishing 「フォォ」 (“*Fō*” — airy dissolve) / 「フッ」 (“*Fu*” — sudden vanish, `i0174, i0176`). |

### Japanese Linguistic & Graphic Voice (`CM-L-0016`–`CM-L-0023`, All `EXACT_VERIFIED`)

| Voice ID | Speaker / Scope | Exact Verified Form & Control Observations |
|---|---|---|
| `CM-L-0016` | Eternity register collapse (`i0022`–`i0023` → `i0064`) | Imperious literary plain style collapses after 3 days into abject `です/ます`/`ください` pleading (「早(はや)く殺(ころ)してください……」 (“Please kill me quickly……”)) and mixed-script 「痛(いた)いいイイ」 (“It huuurts”). |
| `CM-L-0017` | Denji graphic phonetics, literacy & copy-paste flip (`i0043, i0049, i0060, i0077, i0085, i0183`) | Slurred `マヂい` / `よお` / `飲(の)めゃあ` (`i0049`), split ruby `完(か)〜治(んち)!!` (`i0043`), mixed `テメえら` (`i0183`), admitted semi-illiteracy (`i0077`), and twin-panel 「しません！」 (“I am NOT!”) / 「しまァす！」 (“I Aaaam!”) (`i0085`). |
| `CM-L-0018` | Himeno quadruple register & western `-ちょる` (`i0016, i0057, i0080`–`i0081, i0103`–`i0109, i0120, i0172`–`i0177`) | Playful death-plea `死んで？` (`i0016`), `早(はや)パイ` (`i0080`), dual-ellipsis sutra (`i0081`), drunk `-ちょる` (`はいっちょるよ〜…？`, `i0109`) + hiragana honorifics (`アキくん`, `デンジく〜ん`), sober `友達` (`i0120`), and quiet dying elegy (`i0172`–`i0177`). |
| `CM-L-0019` | Makima's solitary hiragana slip (`i0100 / panel 5`) | Amid `0/523` interiority and consistent kanji `デンジ君(くん)`, Makima slips once into hiragana 「あれ…？ デンジくんは？」 (“Huh…? Where's Denji-kun?”) upon noticing Himeno carried Denji off. |
| `CM-L-0020` | Ruby subversion & malapropism (`i0018, i0081, i0082, i0135`) | `薬(ヤク)` (“drugs [*yaku*]”) + `女子(おんな)子供(こども)` (`i0135`) expose yakuza nostalgia; `20歳(はたち)` (`i0081`) vs. `16歳(さい)`/`22歳(さい)`; Power's `スッパイじゃ` (`i0018`); Himeno's `キス魔(ま)` (`i0082`). |
| `CM-L-0021` | `CM-S-0045` clinical economy (`i0159`–`i0183`) | Stripped flat imperatives (`トドメをさして`, `ヘビ 丸飲(まるの)み`, `帰(かえ)れ`, `心臓(しんぞう)は傷(きず)つけないで`) coding lethal professionalism as verbal minimalism. |
| `CM-L-0022` | Lexical bridges (`i0023, i0060, i0149`–`i0153, i0171`) | Shared `永` kanji clash (`永久機関` vs. `永遠の悪魔`), *ushi-no-koku-mairi* nail-hammering double meaning of `打(う)て` (`釘を打つ`), and anatomical/existential `全部` (`i0171`). |
| `CM-L-0023` | Dual orthography & age/Latin ruby (`i0027, i0080`–`i0081, i0090`–`i0091, i0107, i0110, i0113, i0125`) | `チュッパチャプス` heading vs. `チュッパチャップス` dialogue; Latin rubies `VS(バーサス)`, `IQ(アイキュー)`, `C班(シーはん)`; numerals uniformly `NO_RUBY_PRINTED` except `20歳(はたち)`. |

### Rendering & Tonal Shifts (`CM-F-0010`–`CM-F-0014`)

| Shift ID | Locators | Non-Literal Framing vs. Literal Diegetic Boundary |
|---|---|---|
| `CM-F-0010` | `i0017`–`i0018`, `i0085` | Chipmunk cheeks, floating deadpan Power heads, and pixel-identical recycled Denji artwork on `i0085 / panels 2, 4` (strictly non-literal comedic shifts). |
| `CM-F-0011` | `i0032 / panel 7`, `i0096`–`i0097`, `i0110` | Symbolic six-cross trauma insert (`i0032`), vertical white-to-dark-gray gradient hinge (`i0096`→`i0097`), and mid-page split-margin analepsis entry (`i0110`). |
| `CM-F-0012` | `i0083`, `i0092`→`i0094`, `i0151`–`i0155` | Romantic bokeh shattering into visceral cross-hatched vomit (`i0092`→`i0094`); pitch-black disembodied Curse countdown void (`i0151, i0153, i0155`). |
| `CM-F-0013` | `i0055 / panel 5`, `i0133 / panel 6`, `i0164`–`i0165` | Horizontal ruled foreground shading isolating background Aki/Himeno (`i0055`) and `CM-S-0043` (`i0133`); pure widescreen black-and-white optical stripe field replacing street background (`i0164`–`i0165`). |
| `CM-F-0014` | `i0167` vs. `i0172, i0174`–`i0180` | Symbolic floral memorial title splash (`i0167`) sharply separated from literal diegetic blossom-bodied Ghost (`i0172`), translucent dissolving hand (`i0175`), and empty clothes/eyepatch (`i0180`). |

### Recurrences with Mandatory Counterinstances (`CM-X-0012`–`CM-X-0016`)

| Recurrence ID | Pattern & Exact Occurrences | Proposed Function & Mandatory Counterinstances |
|---|---|---|
| `CM-X-0012` | Targeted extraction of 「チェンソーの心臓(しんぞう)」 (“Chainsaw's Heart”) (`i0022, i0025, i0136, i0181, i0183`) | Unites Eternity, Gun Devil bounty, and `CM-S-0045`'s no-damage order; *counterinstance:* Denji remains totally oblivious to Pochita's past (`i0045, i0183`). |
| `CM-X-0013` | External cord-pull resurrection by Himeno's Ghost hand (`i0059, i0181`–`i0182`) | Casts Himeno's borrowed limb as Denji's recurring lifeline in life and death; *counterinstance:* Denji pulls his own cord autonomously on `i0037, i0042`. |
| `CM-X-0014` | Oral ingestion, `ゴクン` sonic rhyme & indirect kisses (`i0048`–`i0049, i0094`–`i0097, i0102, i0112`–`i0113, i0178`) | Links blood-drinking, vomit-swallowing, rat vomit, mouth-fed beer, Makima's lollipop, and Snake's swallowing whole; *counterinstances:* Denji declines sex (`i0114`) and shares egalitarian breakfast (`i0116`–`i0120`). |
| `CM-X-0015` | Flowers, graves & memorial tears (`i0032, i0051, i0057, i0167, i0172`–`i0173, i0177, i0197`) | Binds six-cross vision, four grave bouquets, floral Ghost, Aki's hidden weeping, and Himeno's dying plea; *counterinstance:* Himeno leaves no body to bury (`i0180`). |
| `CM-X-0016` | Prohibited firearms piercing mundane civility (`i0123`–`i0124, i0128`–`i0132, i0137, i0158`) | Illegal guns erupt out of train bags, elderly politeness, police tape, and ramen lunch; *counterinstances:* Power disarms `CM-S-0043` (`i0139`), merged beings survive headshots (`i0137, i0182`). |

### Visual & Textual Readability Debts (`CM-VD-0013`–`CM-VD-0020`)

| Debt ID | Locator | Observed Limitation | Analytical Impact & Status |
|---|---|---|---|
| `CM-VD-0013` | `i0010, i0024, i0039`–`i0040, i0048` | Edge-cropped combat & gore SFX across Eternity assault panels. | `LOGGED_NON_BLOCKING` (physical motion clear). |
| `CM-VD-0014` | `i0042 / panel 4` | Saw-blade occlusion covers small kana inside Eternity dialogue burst. | `LOGGED_NON_BLOCKING` (speaker intent fully clear). |
| `CM-VD-0015` | `i0111 / panel 1`, `i0124` | Cropped street/poster sign `ふじも[…]` and tiny `樹 たつき` subtext resist unhedged full transcription. | `LOGGED_NON_BLOCKING` (ambient background only). |
| `CM-VD-0016` | `i0137, i0140, i0143` | Clipped gunshot SFX and café awning `COFFEE DOU[TOL/VOL]` edge-trimmed. | `LOGGED_NON_BLOCKING` (logged honestly without brand extrapolation). |
| `CM-VD-0017` | `i0147` | Tiny dark ornamental strokes along Aki's nail-sword hilt (`釘`) merge at `764x1200`. | `LOGGED_NON_BLOCKING` (nail geometry fully clear on `i0148`–`i0153`). |
| `CM-VD-0018` | `i0151 / panel 2` | First glyph of compact impact SFX 「[?]ッ」 (“*[?]t*”) obscured by Curse void linework. | `LOGGED_NON_BLOCKING` (logged honestly as `[?]ッ`). |
| `CM-VD-0019` | `i0174, i0178, i0182` | Margin-bleed clipping on Ghost/Snake/cord-pull outer SFX tails. | `LOGGED_NON_BLOCKING` (kinetic outcomes fully verified). |
| `CM-VD-0020` | `i0195` | Digital colophon omits ISBN and print month/day (year-only `2019年` + duplicated copyright `2019, 2019`). | `LOGGED_NON_BLOCKING` (cross-referenced in `CM-SD-0007`). |

## Volume 04 (`CM-JP-V04` / `CM-WV-0004`) Form, Voice, Rendering & Recurrence Records

### Substantive Revisions & Extensions (`CM-V-0002.v4`, `CM-V-0014.v2`, `CM-V-0013`, `CM-V-0017`)
- **`CM-V-0002.v4` (`REVISED_AT_V04`):** Solid-black outer margins remain `100%` restricted to autonomous scene-level analepsis across `V01`–`V04` (bereavement-tone rival falsified by white-margin grief controls `i0018`–`i0019`, `i0058`–`i0059`, `i0074`, `i0081`–`i0082`, plus `8/8` white-margin flashes and `18/18` white-outer-margin black inner panel fills), refined to capture **intra-page feathered dry-brush entry (`i0048`) → hard diagonal exit wedge (`i0049`)** and **page-turn white cognitive-bridge reset (`i0124` P1)** following full-spread `i0122`–`i0123`.
- **`CM-V-0014.v2` (`REVISED_AT_V04`):** Thematic motif-postscript Pochita spacer law holds `9/9` in-narrative (`25/25` cumulative `V02`–`V04`) and `10/10` including post-freeze `i0190` (`26/26` total), refined positionally by intra-chapter parity spacer `i0150` (`CM-SD-0008`), converting an alignment blank into Zombie Pochita Part 2 (`i0148`→`i0150`).
- **`CM-V-0013` (Extended — Six-Tier V04 Ocular Hierarchy):** (1) Makima's hemorrhage-inducing concentric rings (`i0165`); (2) Sawatari's ringed reptilian slits; (3) Future Devil's inverted black-sclera triple rings (`i0126`–`i0133`); (4) Power's crosshairs (`i0067, i0095, i0106`); (5) New Division 4 ocularity (Shark 6 eyes, Violence 4-eyed mask, Spider zipper-bisected eyes) + concentric peephole (`i0109`); (6) ocular deprivation/enucleation (blindfolds `i0036`–`i0045`, eyeball bag `i0164`, eyeless Ghost `i0188`–`i0189`, one-eyed Pochita `i0170`). Counterinstance: plain unringed Kishibe (`i0084`–`i0171`).
- **`CM-V-0017` (Extended):** `22` V04 non-crossing margin-breaking pages, highlighted by `i0016` four-axis double bisection breach, `i0149` dual vertical splash breach, and `i0174` Shark snout inner-margin breach.

### Page Grammar & Visual Form (`CM-V-0023`–`CM-V-0027`)

| Visual ID | Feature & Exact Locators | Effect Hypothesis & Plausible Alternative / Counter-Pattern |
|---|---|---|
| `CM-V-0023` | Slanted-Inset Orchestrator DPS Trilogy (`i0036`–`i0037`, `i0146`–`i0147`, `i0188`–`i0189`) | Pairs monumental mass tableaus (`10` blindfolded convicts; debtor-zombie horde; towering floral Ghost over miniature Aki) against diagonally slanted foreground ocular strips of Makima and Sawatari (`i0188`–`i0189` bilateral 3-zone escalation carrying `■4銃は強し(完)` at `i0188` BL). |
| `CM-V-0024` | Five-Beat Ch. 34 Recto Splash Relay (`i0174`–`i0182`) | Alternating monster recto splashes (Shark → Violence → Spider → Angel) linked by verso baton-passes (`i0175, i0177, i0179, i0181`) culminate on Beat 5 (`i0182`) with human Hayakawa Aki stepping from bright doorway holding clean handkerchief and steel katana. |
| `CM-V-0025` | Intra-Page Gutter-Crossing Action & Speech-Balloon Overlap Truncation (`i0053`, `i0187`) | Kobeni's grab-arc crosses intra-page panel gutter (`i0053`); Sawatari's 「ヘビ」 (“Snake”) balloon physically overlaps and truncates Aki's surrender command (`i0187`). |
| `CM-V-0026` | Borderless Quiet-Space Suspensions & Parallelogram Collapse (`i0072` P8–`i0073` P5) | Four 「ジッ」 (“Jih”) lighter sparks release into borderless flame/Himeno apparition (`i0072` P8–`i0073` P1) and three tilting parallelogram panels leading to barefoot weeping (`i0074`). |
| `CM-V-0027` | Vertical Scale/Authority Inversions & `100%` Wordless Transition Spread (`i0003, i0120, i0142`–`i0143, i0157, i0186, i0188`–`i0189`) | Low-angle dominance/descent inversions paired with completely silent facing spread `i0142`–`i0143` holding Makima's uncontested smile directly against Kanagawa raid staging. |

### Japanese Linguistic & Graphic Voice (`CM-L-0024`–`CM-L-0031`, All `EXACT_VERIFIED`)

| Voice ID | Speaker / Scope | Exact Verified Form & Control Observations |
|---|---|---|
| `CM-L-0024` | Makima honorific-script matrix & grammatical surgery (`i0027`–`i0166`) | Kanji `デンジ君(くん)` vs. uniform hiragana `黒瀬くん`/`天童ちゃん`/`円くん`/`パワーちゃん` (confirming V03 `i0100` as solitary slip); maternal 「言(い)いなさい」 (“Say it”, `i0038, i0041`); plain-form slip `救(すく)える` (`i0141` P3); `11`-balloon eyeball reveal (`i0162`–`i0163`); compound 「必(ひつ)要(よう)悪(あく)」 (“necessary evil”, `i0160`) split into state-adjudicated 「必(ひつ)要(よう)な悪(あく)」 (“evil that is necessary”, `i0166`). |
| `CM-L-0025` | Denji granular orthography & affective script shifts (`i0014, i0069`–`i0079, i0106`–`i0107`) | Mock-honorific 「お仲(なか)間(ま)のお顔(かお)がおミンチになるぜ〜!!」 (“Your buddy's dear face is gonna become dear mince~!!”, `i0014`); katakana 「リンゴ」 (“apple”, `i0069`) softening to hiragana 「りんご」 (“apple”, `i0071`); gikun 「事(こた)あ」 (“stuff”, `i0079`); `俺達ん` (`i0106`), `オレ スゲぇ` (`i0107`); black-panel 「心(しん)臓(ぞう)」 (“heart [organ]”) vs. 「人(ひと)の心(こころ)」 (“human heart”, `i0078`). |
| `CM-L-0026` | Kishibe anti-honorific dominance & syntactic threat (`i0085`–`i0141`) | Sole character stripping Makima's honorifics (`「マキマ お前(まえ)は帰(かえ)れ」` (“Makima, you go home”), `i0085`); biting 「人(にん)間(げん)様(さま)」 (“Lord Humans”, `i0090, i0140`), canine/toy lexicon, and cross-page threat `いる内(うち)は` → `内(うち)はな` (`i0140`–`i0141`). |
| `CM-L-0027` | Kurose & Tendō Kyoto Kansai vernacular (`i0023, i0152, i0154`) | Grounded Kansai forms (`ウチら`, `やけど`, `ホンマでしたわ`, `サブイボ立つわ`, `立ってへんわ`, `応援しとくわ!!`) counterbalancing Division 4's morbid register. |
| `CM-L-0028` | Posthumous Himeno & Aki registers (`i0122`–`i0124, i0153, i0185`) | Himeno's handwritten letters soften to colloquial 「あたし」 (“I”, `i0124`); Aki fuses polite `-kudasai yo` with hostile katakana `アンタ` (`i0153`) and reduces Angel to 「悪(あく)魔(ま)」 (“Devil”, `i0185`). |
| `CM-L-0029` | Sawatari, Samurai Sword & Yakuza Boss registers (`i0056, i0144, i0158`–`i0161, i0189`) | Sawatari depersonalizes Himeno's katakana `ゴースト` into utilitarian kanji 「幽(ゆう)霊(れい)」 (“Ghost”, `i0189`); Samurai Sword barks 「女(おんな)は黙(だま)れ!!」 (“Shut up, woman!!”, `i0144`); Boss uses patronizing 「お嬢(じょう)ちゃん」 (“Little lady”, `i0159`). |
| `CM-L-0030` | Kobeni, Power, Future & New Division 4 (`i0058`–`i0060, i0085, i0132`–`i0133, i0175`–`i0183`) | Kobeni dissociative formality; Power bare 「恐(こわ)い」 (“Scary”, `i0085`); Future same-page `お前`/`オマエ` shift (`i0132`–`i0133`); Violence warm casual apology (`i0175`); Angel languid 「僕(ぼく)」 (“I”, `i0183`). |
| `CM-L-0031` | Seven preserved V04 translation ambiguities (`i0038`–`i0166`) | `一端の` (`i0038`); `民間` (`i0098`) vs. `一般市民` (`i0064`); `心臓` vs. `人の心` (`i0078`); `必要悪` (`i0160`) vs. `必要な悪` (`i0166`); temporal `内はな` (`i0141`); literal/abusive `車の中で死ね！` (`i0056`); administrative/euthanasia `処分` (`i0137`). |

### Rendering & Tonal Shifts (`CM-F-0015`–`CM-F-0021`)

| Shift ID | Locators | Non-Literal Framing vs. Literal Diegetic Boundary |
|---|---|---|
| `CM-F-0015` | `i0025, i0032`–`i0043` | Literal diegetic physics: spiral-wringing implosion (`「きゅぅぅぅ[ぅ]」` (“Kyuuuuu”), `i0039`), radial blood craters, and circular chest craters (`i0025`). |
| `CM-F-0016` | `i0067, i0149, i0191` | Non-literal painterly grayscale framing/paratext: Power fang-brushing splash (`i0067`), Aki coastal splash with pale clutching hands wrapping his collar above a vertical blood-placket "necktie" (`i0149`), and post-freeze skull-cleaving pinup (`i0191`). |
| `CM-F-0017` | `i0094, i0118` | Literal diegetic kinetic speed rendered via multi-exposure motion blur during Sensei's hunting drills. |
| `CM-F-0018` | `i0111` | Non-literal split-wall architectural X-ray framing separating corridor Sensei from apartment Denji & Power. |
| `CM-F-0019` | `i0172`–`i0174` | Literal diegetic power: solid concrete/floor liquefying into rippled waves around swimming Shark Fiend. |
| `CM-F-0020` | `i0122`–`i0124` | Literal diegetic document inserts: handwritten epistolary paper strips overlaid across black-margin hospital analepsis and white-margin bridge panel `i0124` P1. |
| `CM-F-0021` | `i0110` | Non-literal comedic prop pivot: deadpan fake eyeglasses transforming lethal trauma drills into 「超(ちょう)インテリ作(さく)戦(せん)」 (“Operation Super-Intellect”). |

### Recurrences with Mandatory Counterinstances (`CM-X-0017`–`CM-X-0022`, plus V04 Audits of `CM-X-0001`–`0016`)

| Recurrence ID | Pattern & Exact Occurrences | Proposed Function & Mandatory Counterinstances |
|---|---|---|
| `CM-X-0017` | Blood-stained cleanliness vs. unmarked authority (`i0021, i0028, i0045, i0166, i0182`) | Tracks Makima's immaculate reset and Aki's clean white handkerchief against carnage; *counterinstance:* blood-soaked Makima stepping upright through Shinkansen passengers (`i0021`). |
| `CM-X-0018` | Hands & fingers as contract, counting & choking instruments (`i0007, i0036`–`i0043, i0050, i0083, i0149, i0188`–`i0189`) | Connects Sawatari's blackened nails, Makima's palm-twisting, Kishibe's scoring fingers, `i0149` clutching collar hands, and multi-armed Ghost; *counterinstance:* Aki's cloth-shielded handkerchief offer (`i0182`–`i0183`). |
| `CM-X-0019` | Institutional exit vs. suicidal persistence (`i0060, i0063, i0099, i0124, i0153`) | Contrasts Madoka's rational resignation and Kobeni's quitting vow against Aki's lucid refusal to leave; *counterinstance:* Denji choosing Public Safety over lethal fugitive status (`i0105`). |
| `CM-X-0020` | Cranial penetration & decapitation (`i0019, i0049, i0094, i0119, i0131, i0176`–`i0180`) | Recurring fatal/non-fatal head violence from Arai's and Makima's headshots through Kishibe's forehead knife and Aki plunging his head into Future's torso; *counterinstance:* Makima's unharmed brow (`i0021`). |
| `CM-X-0021` | Rail/vehicle displacement vs. elliptical teleportation (`i0022, i0056, i0060, i0120, i0151`) | Grounds mundane transit (Shinkansen, van, freight elevator, sedan) against Makima's spatial reach from Kyoto; *counterinstance:* Makima still requires physical Shinkansen transit back to Tokyo (`i0027, i0045, i0060`). *Corrected in the [CP01 errata](CHECKPOINT_AND_MODEL_COVERAGE_REGISTER.md#errata-to-cm-cp-01-and-the-v02v04-records-2026-12-26): she travels by Shinkansen. That she requires it is not shown.* |
| `CM-X-0022` | Ear-piercing & facial-scar partnership symmetry (`i0022, i0082, i0123`) | Pairs Aki's Himeno-given ear piercings (`i0123`) with Kurose/Tendō's matching nose-bridge scars (`i0022`) and Kishibe's stitched cheek (`i0082`); *counterinstance:* unmarked Makima and civilian sister (`i0122`). |

### Visual & Textual Readability Debts (`CM-VD-0021`–`CM-VD-0032`)
*(Note: `i0013` P1 `「イィィィ」` (“Iiii”) and `i0187` P5 `「オオ」` (“Oooh”) were pixel-verified legible at `2x` and are NOT logged as debts.)*

| Debt ID | Locator | Observed Limitation | Analytical Impact & Status |
|---|---|---|---|
| `CM-VD-0021` | `i0008` P1–P2 | Margin-cropped floor-collapse impact SFX. | `LOGGED_NON_BLOCKING` (motion clear). |
| `CM-VD-0022` | `i0011, i0012, i0013, i0017` | Heavy overlap/edge clipping on combat gunfire/blade SFX. | `LOGGED_NON_BLOCKING` (combat beats verified). |
| `CM-VD-0023` | `i0032, i0034, i0040, i0042` | Halftone blood-splatter SFX partially obscured (`「パ」` (“Pa-”) legible on `i0032`; `i0039` `「きゅぅぅぅ[ぅ]」` (“Kyuuuuu”) has 4th `う` slightly left-clipped). | `LOGGED_NON_BLOCKING` (logged honestly with `[ぅ]`). |
| `CM-VD-0024` | `i0022, i0028`–`i0031` | Small station clock numerals (`i0022`) and distant Kyoto/Tokyo shopfront signs below clean stroke resolution. | `LOGGED_NON_BLOCKING` (ambient background only). |
| `CM-VD-0025` | `i0051, i0055, i0056` | Edge-cropped kinetic dash/bullet-deflection/van-retreat SFX. | `LOGGED_NON_BLOCKING` (physical choreography verified). |
| `CM-VD-0026` | `i0068, i0072, i0080, i0090` | Clipped micro-props: hospital TV chyron (`i0068`), cigarette pack `CAN...` (`i0072`), fruit box `＋今治製[薬]` (`i0080`), small IV blood-bag print (`i0090`). | `LOGGED_NON_BLOCKING` (zero brand extrapolation). |
| `CM-VD-0027` | `i0089, i0093, i0095` | Margin-bleed clipping on training impact/slash SFX. | `LOGGED_NON_BLOCKING` (outcomes clear). |
| `CM-VD-0028` | `i0112, i0114, i0116, i0119` | Vertical dark glyph block beside `「ス」` (“Sss”, `i0112`) and clipped spear/landing SFX (`i0114, i0116, i0119`; forehead `「サクッ」` (“Sakuh”) fully legible on `i0119`). | `LOGGED_NON_BLOCKING` (ambush beats verified). |
| `CM-VD-0029` | `i0122`–`i0124` | Intentionally cropped left/right edges of Himeno's handwritten domestic letters. | `LOGGED_NON_BLOCKING` (visible text transcribed verbatim). |
| `CM-VD-0030` | `i0153, i0154, i0172` | Cropped signage/props: car-window sign `タツヤ[...]` (`i0153`), soda can `Cace-C...` (`i0154`), underground garage placard (`i0172`). | `LOGGED_NON_BLOCKING` (no unprinted brand reconstruction). |
| `CM-VD-0031` | `i0175` P3 | Partial occlusion of punch-impact SFX during Shark/Violence scuffle. | `LOGGED_NON_BLOCKING` (comedy beat clear). |
| `CM-VD-0032` | `i0187` | Intact pale right-hand nails + left-nostril nosebleed wiped by left index finger during Ghost regurgitation vs. earlier nail loss (`i0007, i0050`): regrowth/vascular toll vs. drawing variance unresolved. | `LOGGED_NON_BLOCKING` (logged neutrally under `CM-I-0026`). |

## Volume 05 (`CM-JP-V05` / `CM-WV-0005`) Form, Voice, Rendering & Recurrence Records

### Substantive Revisions & Audits (`CM-V-0002.v5`, `CM-V-0014.v3`, `CM-V-0013`)
- **`CM-V-0002.v5` (`REVISED_AT_V05`, `CM-R-0038` — Displaced-Reality Outer-Margin Law):** Solid-black outer margins encode **autonomous diegetically displaced planes of reality**—both temporal scene-level analepsis (`i0012`–`i0014` exiting via white cognitive-bridge pillar `i0015` P1; `i0084` P1–P4; `i0136`–`i0137`) AND **autonomous oneiric dream-space** (`i0086`–`i0088` P1, Denji's recurring forbidden-door dream, falsifying strictly temporal-only `.v4`), verified against exhaustive white-margin night, cinema (`i0101`–`i0108`), `100%` solid-black inner-fill, single-panel flash, and omake (`i0198`–`i0199`) controls.
- **`CM-V-0014.v3` (`REVISED_AT_V05`, `CM-R-0039` — Motif-Postscript Spacer Law):** Updated to **`33/34` (`97.1%`) in-narrative** (`V02`–`V05`) and **`37/38` (`97.4%`) including 4 post-freeze chapter-closers** (`V02 / i0188`, `V03 / i0186`, `V04 / i0190`, `V05 / i0196`) after first non-Pochita solid-black title-card spacer `i0092` (dual explanation: Ch. 38 → Ch. 39 macro-arc curtain + 9-vignette volume quota absorbed by dialogue-responsive intra-chapter parity spacer `i0176`). Note `i0066` confirmed smooth blade-free hind-leg kick.
- **`CM-V-0013` (Ocular Taxonomy Audit — Two Mandatory Non-Geometric Counterinstances):** Sustained geometric codes (Makima rings, Power crosshairs, Sawatari slits, Future four-slits, Ghost stitched sockets) are decisively bounded by **Angel Devil** (`CM-S-0058`, plain circular irises, `0` rings) and **Reze** (`CM-S-0063`, plain pale-screentoned circular irises modulated strictly via gaze temperature, `CM-V-0031`).

### Page Grammar & Visual Form (`CM-V-0028`–`CM-V-0031`)

| Visual ID | Feature & Exact Locators | Effect Hypothesis & Plausible Alternative / Counter-Pattern |
|---|---|---|
| `CM-V-0028` | Five True Narrative DPS + Two Non-Crossing Cross-Spreads + `CM-V-0017` Breaches (`(i0042, i0043)`, `(i0052, i0053)`, `(i0058, i0059)`, `(i0064, i0065)`, `(i0174, i0175)`; non-crossing `(i0076, i0077)` & `(i0184, i0185)`) | Escalates from skyscraper expulsion and partial train rescue to stacked horizontal clash, silent leg-chainsaw bisection, and horizontal top-vs.-bottom lingerie pin-up; strictly distinguishes white-gutter mirror `(i0076, i0077)` and sonic rain bridge `(i0184, i0185)` from pictorial crossings. |
| `CM-V-0029` | Page-Substrate White-Gap Vertical Bisection (`i0062`) | Weaponizes the blank white paper substrate itself as the clean vertical cutting void bisecting Samurai Sword prior to `i0063`'s gore eruption. |
| `CM-V-0030` | Decompressed Silence & Fixed-Camera Grids (`i0013`–`i0014, i0016`–`i0018, i0078`–`i0079, i0104, i0108, i0133, i0153, i0186`–`i0187`) | Speech-silent chains (3-p. cigarette delivery, 5-panel silent cinema climax, cigarette discard, drain zoom) and Ozu-like fixed-camera grids (12 identical diner frames, 3-film slump montage, mirrored depopulated night school) regulate affective cadence without narration. |
| `CM-V-0031` | Gaze-Temperature Modulation Across Non-Geometric Irises (`i0122, i0130, i0167, i0184`–`i0189, i0195`) | Without geometric iris marks, Reze switches instantaneously between radiant curved warmth (`i0122, i0189`) and flat glassy predatory deadness (`i0184`–`i0188`), proving gaze geometry alone cannot diagnose covert lethality. |

### Japanese Linguistic & Graphic Voice (`CM-L-0032`–`CM-L-0041`, All `EXACT_VERIFIED`)

| Voice ID | Speaker / Scope | Exact Verified Form & Control Observations |
|---|---|---|
| `CM-L-0032` | Makima stratified honorific-script & utilitarian matrix (`i0083`–`i0137`) | Given-name `デンジ君(くん)` vs. surname `早(はや)川(かわ)君(くん)`, infantilizing `パワーちゃん` + possessive 「借(か)りていい？」 (“May I borrow her?”), rank `岸(きし)辺(べ)隊(たい)長(ちょう)`, hedges `そうです`/`かもしれません`, slang mirroring (`最強に元気`), and blunt utilitarianism (`「利(り)益(えき)になるように使(つか)えさえすればいい」` (“All you have to do is use him to your advantage”), `i0136`). |
| `CM-L-0033` | Denji selective kanji literacy & register whiplash (`i0038`–`i0173`) | Reads only 「金玉」 (“testicles”, `i0145`), explaining katakana-only café orders (`カレー`, `アイス`, `チャーハン`, `i0143`); sharply juxtaposed with four-term oral critique of Power (`ナルシストで自己中で虚言癖持ちで差別主義者だろ` (“a narcissist, self-centered, a habitual liar and a bigot, right?”), `i0173`) and guilty `です・ます` toward Makima (`i0154`). |
| `CM-L-0034` | Reze three-tier performative voice & mask slips (`i0118`–`i0195`) | Apologetic `です・ます` → playful peer `デンジ君(くん)` & masculine slang (`16歳のクセによ` (“even though you're 16”)) → curt shadow slip (`i0167`: 「キミは食(く)えて楽(たの)しけりゃいいのか？」 (“As long as you get to eat and have fun, is that enough for you?”)) → monotone 「ああ」 (“Ah”, `i0182`), bare 「台(たい)風(ふう)」 (“Typhoon”), & imperial-feminine commands (`i0188`) → benefactive pleading (`i0195`). |
| `CM-L-0035` | Non-human idiolects & exclusive `様` reverence parallel (`i0095`–`i0188`) | Typhoon's imperious katakana voice collapses instantly into deferential keigo before 「レゼ様(さま)」 (“Lady Reze”, `i0188`), paralleling Beam's bold worship of 「チェンソー様(さま)」 (“Lord Chainsaw”, `i0095`–`i0096`); Angel pairs boyish `僕` and bare `マキマ` with soft-toned misanthropy (`i0140, i0166`). |
| `CM-L-0036` | Aki multi-axis register, Denji requiem attribution & ironic echoes (`i0013`–`i0188`) | Katakana `オレ達` + `アンタ` proves `i0081`–`i0082`'s unballooned requiem voiceover belongs to Denji speaking for both men (an inference, not proof, see the [CP02 errata](CHECKPOINT_AND_MODEL_COVERAGE_REGISTER.md#errata-to-cm-cp-02-and-the-v05v06-records-2026-12-26)); ironic lexical echoes link Himeno (`i0013`) → assassin (`i0149`), Samurai Sword (`i0039`) → assassin (`i0151`), and Aki's devil `処(しょ)理(り)` (`i0138`) → Reze's human-corpse `処(しょ)理(り)` (`i0188`). |
| `CM-L-0037` | Gikun, acoustic homophones, metathesis & intrapage kanji shift (`i0018`–`i0160`) | `Easy revenge!` / 「気(き)楽(らく)に復(ふく)讐(しゅう)を！」 (“Easy revenge!”); `弾`/`タマ` pun (`i0072`); 「玉(たま)金(きん)」 (“family jewels / prize balls”, `i0077`) vs. `金玉` (`i0145`); gikun 「鎮(ちん)魂(こん)歌(レクイエム)」 (“Requiem”, `i0082`); intrapage `恐い`→`怖い` (`i0153`); bubble-censor 「畜(ちく)生(しょう)」 (“Damn it!”, `i0160`). |
| `CM-L-0038` | Verbatim horizontal Russian Cyrillic lullaby (`i0185`–`i0187`) | `11` unglossed LTR sans-serif segments (`День моего свидания с Джейн ♪` (“The day of my date with Jane ♪”) through `И ночью мы будем спать в церкви` (“And at night we will sleep in the church”)) preserving literal printed typo `увиде` (`i0186` P2), omitted `?` (`i0186` P4), omitted `ё`/commas, and unboxed outer-margin `Мы не вспомним` (`i0186` P5). |
| `CM-L-0039` | Zero-anaphora equivocation — Makima's `「あったよ」` (“There was [one] / I found it”) (`i0109`–`i0111`) | Subjectless discovery spoken with ear on Pochita's beating anatomical `心臓` after Denji asks about emotional `心`, holding both referents simultaneously suspended. |
| `CM-L-0040` | Zero-anaphora — Aki's `「もうすぐ俺も行きます」` (“Soon I will go [there] too”) & Pochita's `「絶対に開けちゃダメだ」` (“You must never open [it]”) (`i0021, i0088`) | Destinationless mortality/devotion pledge (`i0021`) and objectless door taboo (`i0088`) deliberately leaving referents open. |
| `CM-L-0041` | Dual-valence confessions & predicate-free plea (`i0018, i0105, i0195`) | `Easy revenge!` (`i0018`), Makima's passive experiential life-changed film confession (`i0105`), and Reze's bare closing 「お願(ねが)い」 (“Please”, `i0195` P3) suspending sincerity against tactical extraction. |

### Rendering & Tonal Shifts (`CM-F-0022`–`CM-F-0028`)

| Shift ID | Locators | Non-Literal Framing vs. Literal Diegetic Boundary |
|---|---|---|
| `CM-F-0022` | `i0009` P2 | Subjective precognitive coding: horizontal scan-line silhouettes mapping Future Devil's preview. |
| `CM-F-0023` | `i0020` P3 | Surreal white-meadow floral reframing of Ghost's body marking Aki's fearless transcendence. |
| `CM-F-0024` | `i0062, i0076`–`i0081` | White-substrate vertical bisection (`i0062`) and exuberant sports-manga requiem framing (`i0076`–`i0081`). |
| `CM-F-0025` | `i0067, i0173`–`i0175` | Non-literal monochrome-converted grayscale wash plates (Aki/Himeno memorial `i0067`; eroticized Reze/Makima daydream spread `(i0174, i0175)`). |
| `CM-F-0026` | `i0086`–`i0090, i0160` P3 | Heavy oneiric crosshatching (`i0086`–`i0088`) vs. comedic horizontal shock-stripes (`i0090`) and meta-graphic speech-bubble censorship (`i0160` P3). |
| `CM-F-0027` | `i0108, i0122, i0148`–`i0151, i0185`–`i0187` | Genre-register switching: chiaroscuro cinema (`i0108`), shōjo rain-blush (`i0122`), slasher-noir washroom grime & katakana devil voice (`i0148`–`i0151`), and horizontal Cyrillic script estrangement (`i0185`–`i0187`). |
| `CM-F-0028` | `i0055, i0136`–`i0137, i0148, i0171, i0191` | Architectural framing-within-framing distancing (train window, observation glass, doorway) and horizontal motion-blur festival montage (`i0191`, ambiguous blurred smile P5). |

### Recurrences with Mandatory Counterinstances (`CM-X-0023`–`CM-X-0029`)

| Recurrence ID | Pattern & Exact Occurrences | Proposed Function & Mandatory Counterinstances |
|---|---|---|
| `CM-X-0023` | Horizontal full-width scream banners (`i0050, i0082`) | Amplifies bodily agony into environmental resonance; *counterinstance:* silent open-mouthed agony (`i0079` P3). |
| `CM-X-0024` | Forbidden paper-plastered dream door (`i0086`–`i0088`) | Anchors repressed internal taboo (`CM-D-0016`); *counterinstance:* casually breached waking thresholds (`i0032, i0118, i0178`). |
| `CM-X-0025` | Sudden rainstorms driving emotional/violent pivots (`i0116, i0164, i0178`–`i0188`) | Forces phone-booth shelter, Aesop rain reflection, and rooftop murder; *counterinstance:* dry twilight fireworks overlook (`i0192`–`i0195`). |
| `CM-X-0026` | Circular swirling drain vortex (`i0149`–`i0151, i0187`–`i0188`) | Links Typhoon Devil's plumbing conduits across washroom and rooftop; *counterinstance:* tranquil moonlit pool ripples (`i0158`–`i0163`). |
| `CM-X-0027` | Fixed-axis micro-expression grids (`i0013`–`i0014, i0025, i0104`) | Measures slow relational hesitation and shared cinematic alienation; *counterinstance:* acute kinetic combat diagonals (`i0008, i0045`). |
| `CM-X-0028` | Reze's continuously worn circular-ring black choker (`i0122, i0142, i0154, i0160`–`i0163, i0174, i0185, i0189, i0194`) | Unbroken visual continuity anchor worn even during pool nudity (`i0160`–`i0163`) with zero touch/function disclosed in `V05` (`i0181` P5 verified face and wet hair only); *counterinstance:* bare-necked Denji & Makima. |
| `CM-X-0029` | Disembodied cross-cut acoustic/lyric bridges (`i0151, i0165, i0186`) + canine (`i0069`–`i0070, i0119`) & vulgarity (`i0072, i0077, i0145, i0155`) echoes | Binds contrasting scenes across space and links V01–V05 motifs; *counterinstance:* isolated dead-silent beats (`i0108, i0133`). |

### Visual & Textual Readability Debts (`CM-VD-0033`–`CM-VD-0042`)

| Debt ID | Locator | Observed Limitation | Analytical Impact & Status |
|---|---|---|---|
| `CM-VD-0033` | `i0003` | Corroded background rooftop signboard behind Angel Devil below clean glyph resolution. | `LOGGED_NON_BLOCKING` (ambient art only). |
| `CM-VD-0034` | `i0007` P2 | Clipped top glyph of Ghost roar `オオ[オ]`. | `LOGGED_NON_BLOCKING` (logged honestly). |
| `CM-VD-0035` | `i0011` P1, `i0040` P1–P2 | Occluded `ッ` (`i0011`) and edge-clipped `ギ…` / `ヴヴン` (`i0040`). | `LOGGED_NON_BLOCKING` (combat choreography clear). |
| `CM-VD-0036` | `i0026` | ~12–15 px micro-script on Pochita's cigarette (`Easy revenge!` echo) blurred at native `764x1200`. | `LOGGED_NON_BLOCKING` (confirmed on `i0018`). |
| `CM-VD-0037` | `(i0042, i0043)`, `i0044` | Stretched/cropped metallic clash SFX across skyscraper expulsion. | `LOGGED_NON_BLOCKING` (trajectory clear). |
| `CM-VD-0038` | `(i0058, i0059)` | Abstracted horizontally hatched gutter-spanning clash SFX totem. | `LOGGED_NON_BLOCKING` (graphic rhythm clear). |
| `CM-VD-0039` | `i0063` | Ink-splatter ambiguity on initial consonant `[ジ/ビ]ャア`. | `LOGGED_NON_BLOCKING` (bisection verified). |
| `CM-VD-0040` | `i0078` P4, `i0082, i0098, i0105, i0142, i0190` | `警視庁` vs. `V04 / i0171` `神奈川県警` cruiser mismatch (`CM-SD-0017`) + stylized/distant signage (`△NAIOI-YA`, poster subtext, street signs). | `LOGGED_NON_BLOCKING` (logged neutrally). |
| `CM-VD-0041` | `i0164, i0183`–`i0185` | Bleed-clipped rain and water-splash SFX glyphs. | `LOGGED_NON_BLOCKING` (sonic cadence clear). |
| `CM-VD-0042` | `i0186` P2 & P4, `i0203` | Verified print anomalies: truncated Cyrillic `увиде` (`i0186` P2), omitted `?` (`i0186` P4), duplicated `© 藤本タツキ 2020, 2020` / absent ISBN (`i0203`). | `LOGGED_NON_BLOCKING` (cross-referenced in `CM-SD-0016, 0018`). |

## Volume 06 (`CM-JP-V06` / `CM-WV-0006`) Form, Voice, Rendering & Recurrence Records

### Substantive Refinements & Audits (`CM-V-0002.v6`, `CM-V-0014.v4`, `CM-V-0013`)
- **`CM-V-0002.v6` (`REFINED_AT_V06` — Autonomous vs. Single-Panel Displaced-Reality Boundary):** `0/175` solid-black outer-margin story pages in `V06` (even darkest nocturnal bleeds `i0098, i0100` and underwater abyss `i0157`–`i0159` + empty pure-black `i0158` P5 retain crisp white outer margins; *resolved in the [CP02 errata](CHECKPOINT_AND_MODEL_COVERAGE_REGISTER.md#errata-to-cm-cp-02-and-the-v05v06-records-2026-12-26): recto full-bleed pages `i0098` and `i0100` bleed on top/right/bottom trim edges with a pure-white strip solely on the left inner spine/gutter edge, spread-halves `i0011, i0025, i0128, i0145` bleed on all four edges, `i0157` retains a white right inner-gutter strip, and `i0158` bleeds at top-tier P1 while framing P5–P6 in white gutter/inter-panel/bottom borders — restated control: `0/175` `V06` story pages carry `CM-V-0002` solid-black outer margins or black inter-panel gutters*). Crucially, all **three** embedded single-panel subjective recollection flashes—Denji's six-woman collage (`i0083` P2), Angel's seaside woman (`i0139` P5), and the moonlit pool echo (`i0158` P6)—retain crisp white outer margins, sharpening `CM-V-0002` cleanly: solid-black outer margins encode *extended, multi-panel or page-commanding autonomous displaced-reality planes*, whereas single-panel subjective flashes embedded inside present-tense pages preserve white margins and mark interiority via internal line-screen/tonal contrast (`CM-C-0039.v1`).
- **`CM-V-0014.v4` (`UPDATED_AT_V06` — Motif-Postscript Spacer Law):** All `8/8` (`100%`) in-narrative white Pochita spacers (`i0026, i0046` [upside-down bare-pawed scorched Pochita], `i0068, i0088, i0108, i0130, i0150, i0170`) + `1/1` post-freeze closing spacer (`i0190` wilted flower) verified at `2x`, updating cumulative compliance to **`41/42` (`97.6%`) in-narrative** and **`46/47` (`97.9%`) including all `5` post-freeze volume closers**.
- **`CM-V-0013` (Ocular Taxonomy Audit — `i0083` P2 Ocular Rosetta Stone):** `i0083` P2 juxtaposes Makima triple rings, Power `+` crosshairs, Reze plain shaded iris, and three humans in one frame; adds eyeless metallic Bomb (`i0022`), eyeless brain-overgrown Typhoon (`i0116`), 6-eyed round-orb Shark Beam (`i0030, i0124`–`i0129`), and unnamed receding-hairline Div. 2 hunter's non-supernatural `×`-scarred left eye (`i0050` P5) alongside occluded Violence Fiend and human-fiend Beam (`CM-VD-0051`).

### Page Grammar & Visual Form (`CM-V-0032`–`CM-V-0038`)

| Visual ID | Feature & Exact Locators | Effect Hypothesis & Plausible Alternative / Counter-Pattern |
|---|---|---|
| `CM-V-0032` | Partial Spread #1 `(i0010, i0011)` (`~1.55` pp., Ch. 44) | Right `~45%` 3-panel setup flows into left `~55%` + full `i0011` firework-backlit kiss across unbroken railing, anchoring deceptive peace prior to mutilation. |
| `CM-V-0033` | Partial Spread #2 `(i0024, i0025)` (`~1.62` pp., Ch. 44) | Right `~38%` launch stack sweeps RTL across gutter into full `i0025` road-crater impact ahead of fleeing Beam and Denji. |
| `CM-V-0034` | Partial Spread #3 `(i0128, i0129)` (`~1.57` pp., Ch. 49) | Full `i0128` merges into right `~57%` of `i0129` (left `~43%` 3-panel triad), unifying Shark-Beam skyscraper climb directly into Typhoon's vortex. |
| `CM-V-0035` | Partial Spread #4 `(i0132, i0133)` (`~0.88` pp. top band, Ch. 50) | Panoramic top band crosses gutter edge-to-edge above a strictly non-crossing lower banter/Typhoon tier. |
| `CM-V-0036` | Partial Spread #5 `(i0144, i0145)` (`~1.68` pp., largest in `V06`, Ch. 50) | Right `~32%` Typhoon scream erupts across gutter into full `i0145` as Shark-Beam and Chainsaw-Denji shred Typhoon's core (`0` undivided `2.0`-p. spreads in `V06`). |
| `CM-V-0037` | Systematized `CM-V-0017` Intra-Page Gutter/Margin Breaches (`i0031, i0047, i0052, i0056, i0059, i0073, i0082, i0086, i0089`–`0095, i0112, i0124, i0135, i0140, i0173`) | Rationed spine crossings (`5`) offset by systematic intra-page anatomical and kinetic SFX frame breaches driving combat velocity. |
| `CM-V-0038` | Non-Crossing High-Impact Facing Diptychs (`(i0020, i0021)`, `(i0022, i0023)`, `(i0066, i0067)`, `(i0158, i0159)`) | Preserves spine margins for sharp visual opposition, peaking in `(i0158, i0159)`'s pitch-black drowning blackout facing blinding white dawn decompression. |

### Japanese Linguistic & Graphic Voice (`CM-L-0042`–`CM-L-0051`, All `EXACT_VERIFIED`)

| Voice ID | Speaker / Scope | Exact Verified Form & Control Observations |
|---|---|---|
| `CM-L-0042` | Orthographic & phonetic title symmetry (`i0001, i0006, i0007, i0020, i0089, i0092`) | Spaced `バン バン バン` (Ch. 44 / subtitle / `「バン」` (“Bang”)) vs. unspaced heavier voiced `ボンボンボン` (Ch. 48 / `「ボンっ」` (“Boom!”) / nonstop `ボ` blasts). |
| `CM-L-0043` | Bilingual doublet & inter-volume elegiac frame (`i0109, i0131, i0171`) | `サメハリケーン` → `シャークネード` B-movie escalation; Ch. 52 `失(しつ)恋(れん)・花(はな)・チェンソー` directly inverts `V05 / Ch. 40` `恋(こい)・花(はな)・チェンソー`. |
| `CM-L-0044` | Reze six vocal registers, `キミ` fracture & hiragana `いった` (`i0007`–`i0184`) | Peer → maternal-sadistic `〜ね？` → sing-song bait → cool authority → defensive beach `キミ` (×3 `i0163`) snapping back to `デンジ君(くん)` (`i0164`) → unbordered dying childlike hiragana `いった` (`i0184` P1). |
| `CM-L-0045` | Denji anatomical `心(しん)臓(ぞう)` roar & beach `オレ` + `素(す)晴(ば)らしき` (`i0084, i0161`–`i0162`) | Uses anatomical `心(しん)臓(ぞう)` in both clauses (`デンジーの心(しん)臓(ぞう)` `i0084`); elevates to literary `オレ` + `素(す)晴(ば)らしき` alongside homely fishbone-in-throat metaphor (`i0161`–`i0162`). |
| `CM-L-0046` | Cross-chapter verbal relays (`i0091→i0123`; `i0153→i0183`) | Bomb's `応(おう)用(よう)` (“application”) lecture relays into Denji's epiphany (`i0123`); Denji's `初めて会った時に…` pier reproach resurfaces verbatim in Reze's dying monologue (`i0183` P4; an echo with a different verb, see the [CP02 errata](CHECKPOINT_AND_MODEL_COVERAGE_REGISTER.md#errata-to-cm-cp-02-and-the-v05v06-records-2026-12-26)). |
| `CM-L-0047` | Makima exclamation-free clinical calm (`i0177`–`i0185`) | **`0` exclamation marks** across every Makima balloon in `V06`, sustaining identical soft cadence through dog-extermination 「安(あん)心(しん)」 (“reassurance”, `i0179`) and motive-reading (`i0185` P3). |
| `CM-L-0048` | Foreign-observer deixis (`i0059` P3) | 「日(に)本(ほん)は銃(じゅう)撃(う)つとき許(きょ)可(か)制(せい)なの？」 (“In Japan, do you need a permission system to fire a gun?”, `2x`-verified `撃(う)`) signals non-Japanese frame 112 pp. before Kishibe's briefing. |
| `CM-L-0049` | Beam katakana devotion vs. Typhoon servile breakdown (`i0019, i0117`–`i0144`) | Beam's slurred `ヤヴァ`/`チギャウ` vs. Typhoon's stiff katakana `ワタクシ` reportage fracturing into hiragana panic `くるなああアアアアア!!` (“Don’t come near meeee!!”, `i0144`). |
| `CM-L-0050` | Preserved grammatical subtleties (`i0121, i0142, i0165`) | Angel's dual `彼(かの)女(じょ)` (“girlfriend” → “her”, `i0121`), Aki's adversative passive `死(し)なれる` (`i0142`), and Denji's paradoxical 「仕(し)方(かた)なくねえけど仕(し)方(かた)ねえな」 (“It’s not like it can’t be helped, yet it can’t be helped”, `i0165`). |
| `CM-L-0051` | `2x`-verified gikun, rendaku, archaic & handakuten ruby (`i0032, i0075, i0161, i0173, i0187, i0189`) | Gikun `あの娘(こ)` (`i0187`), rendaku `マジ蹴(げ)り` (`i0075`), archaic `盗(ぬすっ)人(と)` (`i0189`), handakuten `34分(ぷん)`/`8分(ぷん)` (`i0032, i0173`), and non-standard `合う` for `遭う` (`i0161`, `i0005`). |

### Rendering & Tonal Shifts (`CM-F-0029`–`CM-F-0034`)

| Shift ID | Locators | Non-Literal Framing vs. Literal Diegetic Boundary |
|---|---|---|
| `CM-F-0029` | `i0047, i0109` | Dual grayscale-converted painterly frontispieces opening the two 21-page chapters (framed floral portrait with crown/thigh breaches `i0047`; full-bleed yukata/exhaust-fan wash `i0109`). |
| `CM-F-0030` | `i0020, i0089, i0098, i0102`–`i0103` | Dual explosion rendering modes contrasting chaotic crosshatched smoke plumes against stark negative-space white bursts punched out of solid-black skies (`i0098`). |
| `CM-F-0031` | `i0083` P2, `i0139` P5 | Continuous horizontal parallel line-screen tone marking brief subjective recollection flashes inside white-margin pages. |
| `CM-F-0032` | `i0157`–`i0159` | Underwater abyssal blackout stepping to empty pure-black `i0158` P5, pivoting through pool echo `i0158` P6 into blinding white stippled sunrise (`i0159`). |
| `CM-F-0033` | `i0054, i0058` | Non-literal decorative rose-bloom graphic carnage overlays behind Bomb-Reze during Division 2 slaughter (echoing `i0047`, not literal architectural wallpaper). |
| `CM-F-0034` | `i0186` P2 | Curvilinear wide-angle/fisheye lens distortion warping Café Futamichi's gridded window and table inward around Denji's solitary bouquet grief. |

### Recurrences with Mandatory Counterinstances (`CM-X-0030`–`CM-X-0035`)

| Recurrence ID | Pattern & Exact Occurrences | Proposed Function & Mandatory Counterinstances |
|---|---|---|
| `CM-X-0030` | Neck/face intimate holds & bare-skin pin-ring (`i0011, i0016, i0164`–`i0166, i0182`) | Inverts romantic proximity into mutilation, neck-snap, and Makima's pin-blocking restraint while pairing bare-skin neck ring with chest cord (`i0164`); *counterinstance:* Aki cradling clothed Angel against pole (`i0142`). |
| `CM-X-0031` | Flowers as unconsummated attachment (`i0047, i0054, i0058, i0083, i0109, i0172`–`i0173, i0186`–`i0190`) | Links painted blooms, charity turnback flower, café bouquet, and wilted Pochita flower; *counterinstance:* Denji shoving and chewing the entire bouquet (`i0189`). |
| `CM-X-0032` | Water / coastline duality (`i0139` P5, `i0154`–`i0167`) | Pairs Angel's sunlit beach memory and pool echo against lethal ocean bind and dawn truce; *counterinstance:* even dawn shoreline openness ends in neck-snap (`i0166`–`i0167`). |
| `CM-X-0033` | Decapitation & severed-head display (`i0050`–`i0053, i0067, i0068`) | Connects Reze's body-reset self-decapitation, Nomo/Vice-Captain head trophies, and headless Pochita; *counterinstance:* Makima leaves Reze's head intact, severing right arm & impaling chest (`i0179`–`i0184`). |
| `CM-X-0034` | Narrow piped alley bookend & empty phone booth (`i0003, i0174` P5, `i0175`–`i0184`) | Inner plate `i0003` prefigures the execution alley facing Café Futamichi; *counterinstance:* `i0003` gives Reze calm command of threshold whereas `i0175`–`i0184` traps her in shadow beneath Makima and rooftop Angel. |
| `CM-X-0035` | Physical rodent materialization (`i0176`–`i0179, i0185`–`i0186`) | Turns Aesop's verbal mice into Makima's rat pillar, palm rat, and Angel's rooftop rat; *counterinstance:* Makima's parable rewrites country mice from peaceful survivors into hunted field pests killed by dogs (`i0179`). |

### Visual & Textual Readability Debts (`CM-VD-0043`–`CM-VD-0051`)

| Debt ID | Locator | Observed Limitation | Analytical Impact & Status |
|---|---|---|---|
| `CM-VD-0043` | `i0057` bottom-left | Five/six dark zigzag-banded segments beside blood drip resist definitive stylized-SFX vs. braided-debris separation at `2x`. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0044` | `i0060`–`i0061` vs. `i0066`+ | Bomb's regenerated body omits brief lines on `i0060`–`i0061`, present from `i0066` onward (`CM-SD-0023`). | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0045` | `i0120`–`i0121` vs. `i0124` | Naked regenerated Denji (`i0120`–`i0121`) appears abruptly clothed at `i0124` with zero dressing panel (`CM-SD-0023`). | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0046` | `i0078` rooftop signage | Latin `AKASAKU` (`S`/`G` borderline) clear at `2x`; adjacent rough-brushwork kanji (`赤桜` vs. `赤校`) partially ambiguous. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0047` | `i0109` Ch. 49 frontispiece | Vertical wall katakana `…ランド` clipped at top by title box; posted flyers hold non-lexical squiggly greeking. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0048` | `i0172` P4–P5, `i0174` P4 | Faint scrawled charity poster text (`i0172`); left-cropped concourse lettering reads `…スリ` (zero dakuten, `スリ` vs. `クスリ` unresolved). | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0049` | `i0136` P5, `i0181` P1 (`i0018, i0020, i0024`–`i0025, i0089, i0113`) | Obscured shirt-grip SFX (`i0136` P5) and edge-cropped impaling-spear / blast SFX resist full verbatim kana transcription. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0050` | `i0048`–`i0058` | Nomo's paired address `加藤 田辺` (`i0048` P2) never maps either surname to an individual face. | `LOGGED_NON_BLOCKING` (strict non-mapping enforced). |
| `CM-VD-0051` | `CM-S-0056`, `CM-S-0055` | Violence Fiend's eyes remain 100% mask-occluded; human-fiend Beam's eyes remain hood-occluded outside shark forms (`i0030, i0124`–`i0148`). | `LOGGED_NON_BLOCKING`. |

## Volume 07 (`CM-JP-V07` / `CM-WV-0007`) Form, Voice, Rendering & Recurrence Records

### Substantive Audits & Refinements (`CM-V-0002.v6` + Paratextual Rider, `CM-V-0014.v5`, `CM-V-0013`)
- **`CM-V-0002.v6` (`RETAINED_AT_V07` + Paratextual Epistemic Rider):** All `9/9` (`100%`) solid-black outer-margin story leaves in `V07` confirm `.v6`: (1) `i0008` top half (autonomous oneiric child-Denji dream door, snapping cleanly along a horizontal mid-page cut to white margins on `i0008` bottom); (2) `i0018` feathered diagonal black spine wedge bridging into `i0019`–`i0022` top half (Angel ramen temporal analepsis, exiting via horizontal mid-page cut on `i0022`); and (3) `i0052`–`i0054` (HQ bodyguard-briefing temporal analepsis). All controls obey `.v6`: single-panel flashes (`i0009` P6, `i0075` P4, `i0117` P6, `i0124` P1) and black-filled photo/angst frames (`i0010, i0118, i0123`) preserve white outer margins; `i0129` carries uniform gray (converted color); `i0132` is a non-narrative parity title card; and `i0121` retains a crisp white right spine gutter plus an aluminum sliding-glass-door crescent latch framing a present-tense exterior night-window shot. *Paratextual Epistemic Rider:* Segregated post-freeze omake `i0199` (`POST_FREEZE_PARATEXT`, excluded from main-narrative law versioning) deploys full solid-black outer margins for Power's fabricated memory, proving solid-black margins encode *focalized displaced-reality plane shift* rather than an infallible guarantee of objective historical veridicality.
- **`CM-V-0014.v5` (`UPDATED_AT_V07` — Motif-Postscript Spacer Law):** `8/8` (`100%`) inter-chapter white Pochita spacers (`i0028` cheering jump, `i0048` brooding/heavy-lidded crouched loaf pose, `i0068` floor-onigiri eating, `i0088` hamburger chomp, `i0108` vomiting, `i0128` wooden hinged-jaw doll, `i0152` cracked stone petrification, `i0174` cleanly decapitated head), `1` non-Pochita solid-black intra-chapter parity card (`i0132`), and `1` segregated post-freeze closing spacer (`i0196`, eight-tentacle octopus Pochita) advance cumulative `V02`–`V07` compliance to **`49/51` (`96.1%`) in-narrative** and **`55/57` (`96.5%`) total including all `6` post-freeze closers**.
- **`CM-V-0013` (`2×`-Verified Ocular Taxonomy Extension):** Strictly separating graphic morphology from unattested ontology, `V07` adds: (1) Quanxi's two-horned Fiend (`i0038` P2, `i0130`, `i0194` P4, `i0195` P2) with crisp double-ringed concentric irises (proving concentric rings are not unique to Makima and Fox Devil); (2) Quanxi's stitched Fiend (`i0130` grayscale-color wash) with dark charcoal sclera surrounding a pale double-ringed iris (linking morphologically to Tier 3 black-sclera ringed morphology); (3) Unnamed Wintry Master (`i0029` P6, `i0032` P3) with a new asterisk/starburst dark pupil (`*`) inside a pale iris ring; (4) ponytail-mouth Fiend (`i0177` P5–P6) retaining plain glossy dark irises (`0` rings) even while activating contract-diagnostic sight (`「見(み)えた」` (“I see it”)), expanding non-geometric supernatural counterinstances alongside Angel Devil and Quanxi's plain dark left eye (+ right-eye eyepatch); and (5) exposed-brain Fiend's dangling eyeball and Doll Devil victims' wide hollow white orbs with pinpoint pupils (`i0127`).

### Page Grammar & Visual Form (`CM-V-0039`–`CM-V-0046`)

| Visual ID | Feature & Exact Locators | Effect Hypothesis & Plausible Alternative / Counter-Pattern |
|---|---|---|
| `CM-V-0039` | Asymmetric Black-Margin Entry/Exit Grammar (`i0008`, `i0018 → i0022`) | Combines feathered diagonal spine-wedge entry (`i0018`) with razor-clean horizontal mid-page exit cuts (`i0008, i0022`) to transition seamlessly into and out of displaced planes without chapter breaks. |
| `CM-V-0040` | True Gutter-Crossing Spread #1 — Partial `~1.78`-p. Arrival `(i0110, i0111)` (Ch. 58) | Far-right `~22%` vertical stack (`i0110` driver/Quanxi) opens across the spine over the wrecked sedan beneath Tokyo Tower with duplicate Ch. 58 heading (`i0111`). |
| `CM-V-0041` | True Gutter-Crossing Spread #2 — Full `2.0`-p. Grayscale-Color Centerpiece `(i0130, i0131)` + Black Parity Card `i0132` (Ch. 59) | Undivided borderless tonal wash of Quanxi and her four Fiends carrying duplicate Ch. 59 heading (`i0131`), snapped off sharply by solid-black parity card `i0132` before Makima's doll-corpse entrance (`i0133`). |
| `CM-V-0042` | Architectural Night-Window Framing Control (`i0121`) | Preserves a crisp white right spine gutter, converging two-point pane borders, and a detailed aluminum sliding-glass-door crescent latch (`2×`-verified), proving present-tense exterior window framing rather than black-margin analepsis. |
| `CM-V-0043` | Six-Stage Super-Speed Delayed-Severance Choreography (`i0153, i0160`–`i0173`) & `CM-V-0017` Intra-Page Breaches (`12` pp.) | Sequences sword draw → dry-brush ink-smear dissolution → silent blade shatter → delayed head-sliding while victims still speak → fisheye massacre → horizontal panel-border slicing, paired with systematized `CM-V-0017` weapon/limb/SFX border breaches (`i0153, i0156, i0160, i0172, i0184`–`i0185, i0194`). |
| `CM-V-0044` | True Gutter-Crossing Spread #3 — Full `2.0`-p. Silent Fisheye Massacre `(i0168, i0169)` (Ch. 60) | Undivided wordless/SFX-less curvilinear fisheye bleed suspending waist-bisected dolls mid-stride across the gutter before punning signage (`たつき食道` (“Tatsuki Esophagus”), `TA TU`). |
| `CM-V-0045` | Horizontal Panel-Border Decapitation (`i0170`) & Dual-Channel Spoken/Notepad Grammar (`i0190`–`i0191`) | Weaponizes the black horizontal panel divider itself as the plane separating floating heads (`P1`) from torsos (`P2`), while `i0190`–`i0191` splits spoken retirement banter from silent unrubied handwritten conspiracy notes inside shared panels. |
| `CM-V-0046` | Five-Stratum Drawn SFX Taxonomy & Halftone-Stippled `「パ」` (“*Pa*”) (`i0011`–`i0195`, `i0199`) | Separates domestic linework (`ガチャ`, `ベチャ`, `ゴクン`), heavy brush gore/comedy (`ビチャ`, `ボリ`), metallic kinetic (`キィィィン`, `パキ`, `パッ`), hatched impact walls (`パァ`, `ド`, `オオオオ`), and a new four-panel giant halftone-stippled `「パ」` (“*Pa*”) gunshot piercing `i0194` `P1`–`P4`. |

### Japanese & Multilingual Linguistic / Graphic Voice (`CM-L-0052`–`CM-L-0061`, All `EXACT_VERIFIED`)

| Voice ID | Speaker / Scope | Exact Verified Form & Control Observations |
|---|---|---|
| `CM-L-0052` | Makima canonical negative class label & possessive custody framing (`i0015`) | 「悪(あく)魔(ま)でも魔(ま)人(じん)でもない存(そん)在(ざい)」 (“an existence that is neither devil nor Fiend”) paired with private 「私(わたし)の手(て)にさえなければいい」 (“as long as [he] isn't in *my* hands, that's enough”). Zero prohibited fan class nouns printed. |
| `CM-L-0053` | Television media renaming (`i0013`) | Broadcast chyron `恐怖!! デンノコ悪マ!?` (“Terror!! Electric-Saw Devil!?”) and anchor coinage 「デンノコ悪(あく)魔(ま)」 (“Electric-Saw Devil”) contrast civilian sensationalism against Public Safety's 「チェンソー」 (“Chainsaw”). |
| `CM-L-0054` | Denji colloquial contraction & mixed pronoun orthography (`i0045, i0050, i0145`) | Nocturnal 「俺(おれ)ん心(しん)臓(ぞう)」 (“my heart”) / 「そもそもポチタは何(なに)者(もの)なんだ？」 (“In the first place, what *is* Pochita?”) paired with intra-balloon `俺`/`オレ` alternation (`i0050` P3, `i0145` P2). |
| `CM-L-0055` | American brothers' Osaka-vs.-Kyoto dialect rehearsal (`i0066`–`i0067`) | Eldest brother practices caricatured 「ほな行(い)こか〜」 (“Well then, let's go~”) and 「行(い)きまひょか〜」 (“Shall we go~ [stereotyped Kyoto]”) before Aldo's dossier enforces Kurose's suppressed Tokyo standard Japanese. |
| `CM-L-0056` | Contagious monolexical mantra (`i0109`–`i0113`) | Exposed-brain Fiend's single-word 「ハロウィン！」 (“Halloween!”) overrides hostile motorist and `安寿司` (“Yasu-Zushi”) clerk speech into uniform chanting. |
| `CM-L-0057` | Phonetic lettering disintegration (`i0165`) & title-only naming (`i0109`) | Delayed-decapitation speech fractures into mixed katakana-hiragana forms (`「ホオイ」` (“Heyyy”), `「オおん!!」` (“ooon!!”), `「サトオ オおン」` (“Satōō ooon!”), `「アイ!!」` (“Aii!!”)); Kurose's given name `ユウタロウ` (“Yūtarō”) appears strictly in Ch. 58 headings (`i0006, i0109, i0111`). |
| `CM-L-0058` | Angel's quantified lifespan invocation & apology (`i0156`–`i0158`) | Combines apologetic 「ごめん皆(みんな)… 使(つか)わせてもらうよ」 (“Sorry, everyone… let me use this”) with quantified 「五(ご)年(ねん)使(し)用(よう)」 (“Five Years Used”) and Tamaki's coinage 「寿(じゅ)命(みょう)武(ぶ)器(き)」 (“lifespan weapon”). |
| `CM-L-0059` | Unglossed directional `ATTESTED_CHINESE` (`i0159` P6, `i0164` P3–P4) | Horizontal LTR mixed Simplified/Traditional 「小姐们！ 一如往常， 请妳们处理 剩菜剩饭了。」 (“Ladies! As usual, please take care of the leftovers.”, `i0159` P6, pairing Simplified glyphs with Traditional `妳`) vs. vertical TTB Simplified 「呵呵呵」 (“Hehehe”) / 「尸体在说话」 (“The corpses are talking”, `i0164` P3–P4), with zero printed Japanese gloss. |
| `CM-L-0060` | German print paratext (`i0043` P3) | Masthead `Katzencafé` (“Cat Café”, `ATTESTED_LATIN`) anchors Germany's Santa Claus alongside distorted filler strokes below (`CM-SD-0031`). |
| `CM-L-0061` | Dual-channel notepad insurgency & ignorance maxim (`i0190`–`i0193`) | Unrubied handwritten 「会話はマキマに聞かれている」 (“Our conversation is being listened to by Makima”) / 「マキマを殺す 協力するなら全てを教える」 (“I'm going to kill Makima. If you cooperate, I'll tell you everything”) set against spoken retirement banter and Quanxi's 「無(む)知(ち)で馬(ば)鹿(か)のまま生(い)きること」 (“living on in ignorance and foolishness”) News Reporter parable. |

### Rendering & Tonal Shifts (`CM-F-0035`–`CM-F-0041`)

| Shift ID | Locators | Non-Literal Framing vs. Literal Diegetic Boundary |
|---|---|---|
| `CM-F-0035` | `i0001, i0003, i0205`–`i0207` | Non-literal pop-color cover, monochrome stairwell inner plate, and teal/mint jacket/board paratext strictly separated from diegetic plot. |
| `CM-F-0036` | `i0033, i0118, i0120` P5, `i0123` | Parallel fox-to-boy triptych metaphor (`i0033`), white-margin black-filled snapshot montage (`i0118, i0123`), and coarse halftone photo enlargement (`i0120` P5). |
| `CM-F-0037` | `i0129`–`i0131` | Grayscale-converted originally color serialization pages (`i0129` uniform gray margins; `(i0130, i0131)` tonal wash centerfold) resetting via `i0132` to standard B&W screentone. |
| `CM-F-0038` | `i0160`–`i0162, i0171, i0180, i0184` | Literal superhuman velocity rendered via dry-brush black ink-smear dissolution snapping back to razor-sharp ink stillness (`i0163`). |
| `CM-F-0039` | `i0121` | Exterior night-window architectural framing blackout with crisp white right spine gutter and crescent latch—distinct from `CM-V-0002` displaced-plane margins. |
| `CM-F-0040` | `i0159` P6 vs. `i0164` P3–P4 | Directional typographic code-switching (horizontal LTR vs. vertical TTB `ATTESTED_CHINESE`) marking linguistic foreignness graphically without translation boxes. |
| `CM-F-0041` | `i0199` (`POST_FREEZE_PARATEXT`) | Deliberately cartoonish villainization and bespoke `パワー` (“Power”) Fiat 500 inside solid-black flashback margins visualizing Power's confabulated memory (strictly segregated paratext). |

### Recurrences with Mandatory Counterinstances (`CM-X-0036`–`CM-X-0043`)

| Recurrence ID | Pattern & Exact Occurrences | Proposed Function & Mandatory Counterinstances |
|---|---|---|
| `CM-X-0036` | Forbidden paper-plastered dream door (`i0007`–`i0008`, continuing `CM-X-0024`) | Shrinks Denji to a child before the locked door; *counterinstance:* waking apartment comfort and Makima's plain office door (`i0017`). |
| `CM-X-0037` | Shared mundane meals as lethal hinges (`i0019, i0024, i0030, i0049, i0069`–`i0077, i0112, i0116, i0135`) | Stages virtually every faction's lethal plot over ordinary food; *counterinstance:* unpunished domestic Hayakawa breakfast (`i0009`) and Tōrika wiping ketchup (`i0077`). |
| `CM-X-0038` | Vomit & nausea as anti-heroic survival vector (`i0064, i0071, i0104`–`i0107, i0108`) | Genuine amateur revulsion breaks professional assassin taxonomy and spares Aldo (`i0107`); *counterinstance:* Power's theatrical vegetable gagging (`i0070`). |
| `CM-X-0039` | Stolen skins, facial moles & canine collars (`i0032, i0051, i0066, i0100, i0104, i0115`–`i0125, i0189, i0193`) | Contrasts fungible Skin-Devil shells and Kishibe's mocked collar against fixed personal markers; *counterinstance:* Aldo stepping out in his own scarred face to shoot (`i0194`). |
| `CM-X-0040` | Willful ignorance vs. dangerous truth (`i0010, i0045, i0114, i0190`–`i0193`) | Links Denji's Enoshima retreat and Quanxi's white-fish / news-reporter ignorance ethic; *counterinstance:* Angel sharing Hell truth (`i0019`–`i0022`) and Kishibe plotting regicide (`i0190`–`i0191`). |
| `CM-X-0041` | Meta-diegetic Fujimoto/Tatsuki urban signage (`7` explicit + `2` single-kanji echoes: `藤本樹` `i0035`, `TATSUKI TATSUTA` `i0073`, `藤本医院` `i0077` P6, `"DRY" TaTuKi` `i0116`, `喫茶 タツキ` `i0129`, `HOTEL Tatsuki` `i0150`, `たつき食道`/`TATUKI`/`TA TU` `i0169`; echoes `樹屋珈琲` `i0089`, `藤` `i0125/i0127`) | Embeds wry authorial self-reference right beside slaughter; *counterinstance:* straight non-author signs (`Katzencafé`, `BURGER`, `FLEXIBLE COFFEE`, `NARA`). |
| `CM-X-0042` | Sibling bereavement mirrors (`i0026, i0123`) & overhead black birds (`i0065` P4, `13` birds `i0081` P7) | Mirrors Aki/Taiyō against Kurose's devil-eaten brother and the Gun-Devil-blasted American brothers while sustaining `V04`'s avian threshold motif without asserting unproven causal agency; *counterinstance:* serene civilian snapshots (`i0118`–`i0119`). |
| `CM-X-0043` | Vehicles as abrupt lethal/comedic vulnerability vectors (`i0058`–`i0062, i0082, i0091`–`i0103, i0109`–`i0111, i0150`) | Turns cars from everyday transit into ambush coffins and accidental battering rams; *counterinstance:* Kobeni's grounded repair-cost anxiety (`i0150` P3). |

### Visual & Textual Readability Debts (`CM-VD-0052`–`CM-VD-0061`)

| Debt ID | Locator | Observed Limitation | Analytical Impact & Status |
|---|---|---|---|
| `CM-VD-0052` | `i0012` P1 | Partially obscured graphic element beside hollow `タ` above opened office door resists single-kana certainty. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0053` | `i0024` P2/P4 | CRT TV bezel branding `SUNN[…]` has final letter occluded by hand/fork. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0054` | `i0043` P3 | Lower lines beneath crisp German `Katzencafé` masthead print distorted filler text (`CM-SD-0031`). | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0055` | `i0058` P3–P4, `i0059` P1, `i0061` P1–P3 | Margin-bleed/roof occlusion trims outer strokes of skid (`[ギ/キ]イイイ`), crash, and gunfire (`パァ[パ/ン]`) SFX. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0056` | `i0074` P1, `i0082` P1 | Edge-clipped nail-drop SFX (`コ…`) and small sedan impact mark resist unhedged phonetic transcription. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0057` | `i0115` P4, `i0121` P2 | Photo-back telephone number (`TEL [0?]13-5[…]`) cropped/smudged; floor tea label `コ[ラ/イ]ッ お茶` has degraded middle katakana. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0058` | `i0135` P3, `i0138` P2, `i0141` P2, `i0146` P2 | Vertical alley sign `ドクマメ[…]` cropped; edge-trimmed breath, stone-shatter (`…ザ…`), and Fox-paw slam SFX resist full single-string transcription. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0059` | `i0163` P4, `i0168`–`i0169`, `i0176` P3 | Clipped blade-shatter SFX (`i0163`), occluded `PARI PA[…]EIS` & blurred `たつき食道` dish labels (`i0168`–`i0169`), and edge-trimmed stomp SFX (`i0176`). | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0060` | `i0180` P2, `i0184` P1 | Edge-trimmed high-speed kick SFX glyphs during Quanxi's bare-handed combat. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0061` | `i0204`, `i0109`/`i0111`, `i0129`/`i0131` | Duplicated `© 藤本タツキ 2020, 2020` / omitted ISBN colophon (`CM-SD-0029`) & duplicate Ch. 58/59 headings (`CM-SD-0027`). | `LOGGED_NON_BLOCKING`. |

## Volume 08 (`CM-JP-V08` / `CM-WV-0008`) Form, Voice, Rendering & Recurrence Records

### Substantive Audits & Refinements (`CM-V-0002.v7`, `CM-V-0013`, `CM-V-0014.v6`, `CM-V-0017`)
- **`CM-V-0002.v7` (`REFINED_SUBPAGE_GRANULARITY — NOT FALSIFIED`):** Direct `2×` inspection of `i0063` (lower ~`70%` solid-black outer margin continuing `V07 / i0044`'s German park bench) → `i0064` (upper ~`32%` solid-black outer margin framing Germany's bilingual note before snapping back to white margins in present-time Tokyo) against `6` white-spine dark-interior present-tense controls (`i0024, i0056, i0060, i0080, i0085, i0139`), Hell (`i0043`–`i0098`), and Cosmo's brain-library (`i0174`–`i0177`) confirms the exact analeptic rule holds unbroken at cross-turn panel-band precision (Trigger 5 NOT tripped).
- **`CM-V-0013` (Ocular Morphology Breakthrough):** Adds (1) **Santa Claus's 4-stage dynamic ocular metamorphosis** (gray starburst single iris `i0028` → Makima-rhyming double/triple concentric rings post-Darkness flesh `i0101, i0104` → stark double rings with ragged starburst core replicated across stacked leg-heads at nightfall `i0140` → reverted single iris inside Cosmo's library `i0176` P8, proving concentric rings can be acquired dynamically via Primal Fear flesh); (2) **Darkness Devil's 4-head ocular hierarchy** (hollow cavities / staring rings / stitched-shut lids / sunken hollows, `i0058, i0077`); (3) **Cosmo's asymmetric dual-ocular anomaly** (dangling right optic stalk + smooth pupil-less uniform gray left oval, `i0173, i0176` P7); (4) **Violence Fiend's four blank white oval eyes** (`i0076` P4); (5) **Quanxi's right eyepatch concealing her arrow trigger** (`i0115`–`i0116`); (6) **unnamed stitched-face Fiend's dark-sclera white-ring polarity** (`i0115`–`i0184`); (7) **Kishibe/Yoshida's black blindfolds** (`i0181`–`i0187`); and (8) **Aldo's tear-filled unscarred left eye** (`i0187` P3).
- **`CM-V-0014.v6` (`UPDATED_AT_V08`):** `8/8` (`100%`) inter-chapter white Pochita spacers (`i0026` leaping, `i0046` five-finger squish, `i0066` panicked collapse, `i0086` tumbling, `i0106` barking, `i0128` arrow-clamping, `i0148` blazing flame, `i0168` inverted blazing fireball [`2×`-verified two-chapter flame gag]) plus post-freeze split closer `i0188` (`Chain` / `saw man`) advance cumulative `V02`–`V08` compliance to **`57/59` (`96.6%`) in-narrative** and **`64/66` (`97.0%`) total**.
- **`CM-V-0017` (Border/Frame Weaponization Apex):** Escalates from kinetic breaches (`i0010, i0017, i0019, i0023, i0034, i0054, i0107, i0110, i0116, i0120`–`i0121`) to full structural replacement on `i0060` (severed human arms replacing inked panel gutters) and extra-diegetic hands entering frame boundaries on `i0039` P2 and `i0064` P3.

### Page Grammar & Visual Form (`CM-V-0047`–`CM-V-0060`)

| Visual ID | Feature & Exact Locators | Effect Hypothesis & Plausible Alternative / Counter-Pattern |
|---|---|---|
| `CM-V-0047` | Split-Face Synchronized Invocation & Triple-Site Face Strip (`i0036, i0038`) | Merges elderly German proxy and distant Master across one continuous vertical seam to enact distributed puppet agency visually. |
| `CM-V-0048` | Six-Fingered Extra-Diegetic Hand & Non-Crossing Facing Diptych `(i0042, i0043)` (`i0039` P2, `i0042`–`i0043`, `i0098`) | Uses polydactyl `6`-fingered anatomy (`2×`-verified) and strict spine separation `(i0042, i0043)` to perform the Earth→Hell ontological cut across the gutter itself. |
| `CM-V-0049` | True Spread #1 — Full `2.0`-p. Hell Pastoral Dome `(i0044, i0045)` (Ch. 63) | Inverts fire-and-brimstone infernal clichés into sunlit wildflowers, cracked porcelain claw-foot bathtub, and an infinite vaulted ceiling of closed residential doors. |
| `CM-V-0050` | Surreal Amphibian Rupture & Belly-Inscribed Onomatopoeia (`i0057` P3 → `i0090` P2) | Escalates photorealistic frog balloon `「ゲコ」` (“Ribbit”) to white upright frog carrying brush-lettered `ゲコ` (“*Ribbit*”) across its inflated belly right before dismemberment. |
| `CM-V-0051` | True Spread #2 — Full `2.0`-p. Darkness Debut `(i0058, i0059)` & Borderless Corporal Arm-Grid (`i0060`) | Suspends `17` severed human arms (`10` on `i0059` + `7` on `i0058`) (`~16`–`17` on re-inspection at `CM_CP03`, depending on how overlapping limbs are divided) in `9`–`10` calligraphic/asemic clusters overhead (`0` legible 6-letter English name), then uses severed arms directly as panel borders on `i0060`. |
| `CM-V-0052` | True Spread #3 — Full `2.0`-p. White Negative-Space Cross-Slash `(i0074, i0075)` (Ch. 65) | Stark white `#`-grid incisions bisect Tamaki, Quanxi, & both Hell Fiends while deeply slashing intact-torso Power. |
| `CM-V-0053` | Untranscribable Primal-Fear Speech Glyph Balloon (`i0077` P2) | Series' first completely non-linguistic superimposed brush ideogram inside a white speech balloon, immediately puncturing Violence Fiend's torso (`i0078`). |
| `CM-V-0054` | Grayscale-Converted Originally Color Watercolor Plate (`i0107`, Ch. 67 p.1) | Frame-breaking painterly monochrome wash of serene Santa Claus contrasting restrained stillness against Ch. 67–69 kinetic chaos. |
| `CM-V-0055` | True Spread #4 `(i0118, i0119)` (Full `2.0`p) & True Spread #5 `(i0124, i0125)` (Partial ~`1.5`p) (Ch. 67) | High-key pure-white ballistic debut of barbed arrow-prow / curved projectile-arm Quanxi (tonal antithesis to `(i0058, i0059)`) and "First Devil Hunter" porcelain-shatter blast. |
| `CM-V-0056` | True Spread #6 — Partial ~`1.6`-p. Nighttime Monster-Santa Scale Display `(i0140, i0141)` (Ch. 68) | Establishes horned, twelve-armed, `16+` stacked-doll-head-legged scale against crouching Denji before left-column vanishing beats. |
| `CM-V-0057` | True Spread #7 `(i0158, i0159)` (Partial ~`0.58`p lower band) & True Spread #8 `(i0164, i0165)` (Full `2.0`p) (Ch. 69) | Unbroken lower-band chainsaw-chain tug-of-war panorama (`ギギギギ…`) culminating in foreshortened flaming blade thrusting across the spine. |
| `CM-V-0058` | True Spread #9 — Full `2.0`-p. Embossed Paperback & Infinite Library `(i0178, i0179)` (Ch. 70) | Vintage `ハロウィン` (“Halloween”) book-cover/spine fronting `22` endless book rows hiding microscopic falling Santa screaming `「ギャあ」` (“Gyaah!”) on row `10`; bookends Hell's door-dome `(i0044, i0045)`. |
| `CM-V-0059` | Pure-Black Negative-Space Triple Decapitation (`i0184` P1) & Backlit Alley Noir (`i0181`–`i0187`) | Isolates Makima's instantaneous execution in stark black void before silent gray stillness around blindfolded Kishibe. |
| `CM-V-0060` | **`POST_FREEZE_PARATEXT`:** Repeating Four-Beat Copy-Paste `ドゴ` (“*Wham*”) Punch-Grid (`i0189`–`i0191`) | Rhythmic comic repetition across Years 0–3 broken into open panoramic night stillness at Year 9 (strictly segregated from main-narrative rules). |

### Japanese & Multilingual Linguistic / Graphic Voice (`CM-L-0062`–`CM-L-0067`, All `EXACT_VERIFIED`)

| Voice ID | Speaker / Scope | Exact Verified Form & Control Observations |
|---|---|---|
| `CM-L-0062` | Santa Claus tripartite second-person orthography mirrored by Cosmo (`i0028`–`i0029, i0104, i0124, i0143, i0162`–`i0163, i0170`–`i0177`) | Separates hiragana `あなた` (“you”, rivalry), formal `貴(あ)方(なた)` (“you”, objectified Tōrika/Denji), and feminine `貴(あ)女(なた)` (“you”, peer female Quanxi/Cosmo); usurped by Cosmo inside her library while Denji cracks Santa's `です/ます` (`「恐(こわ)い」` (“Scary”), `「ああ!?」` (“Huh?!”)). |
| `CM-L-0063` | Split-voice Hell Devil contract orthography (`i0037`–`i0038`, `i0097`) | Dying proxy's katakana-warped `ワッ…タシの心(しん)臓(ぞう)…ど` (“M… my heart… and”) clears into Master's unblemished kanji (`i0038`); decapitated Tōrika's unkanjied all-hiragana `わたしのすべてをささげます` (“I offer up my everything”) sits sandwiched inside Makima's kanji (`i0097`). |
| `CM-L-0064` | Register shifts, zero-anaphora & nicknaming drift (`i0049`–`i0183`) | Makima shifts from peer pejorative (`闇(やみ)の悪(あく)魔(ま)め` (“that blasted Darkness Devil”)) & bare imperative (`呼(よ)べ` (“Summon me”)) to soft persuasion (`i0104`) and ontological erasure (`「死(し)体(たい)が喋(しゃべ)っている」` (“A corpse is talking”), `i0183`); Beam's dying zero-anaphora (`「オレ達(たち)の願(ねが)いを…」` (“Our wish…”), `i0071`); Quanxi's `デンノコ男(おとこ)` → `ノコギリ男(おとこ)` → `デンノコ` drift; Aki's literary gikun `何(ど)処(こ)` (“where”, `i0050`); Denji's split `南(な)無(む)ッ`/`三(さん)!!` (`i0132`) & Edo `こちとら` (`i0150`); Yoshida's `俺` + `です/ます` + katakana `アンタ` (`i0108`–`i0110`). |
| `CM-L-0065` | Ch. 68 vs. Ch. 69 title spacing asymmetry (`i0006, i0129, i0149`) | Closed compound `ダークパワー` (“Dark Power”, Ch. 68) contrasted against visibly spaced `シャイニング パワー` (“Shining Power”, Ch. 69) visually isolating `パワー` (“Power”). |
| `CM-L-0066` | Bilingual German note (`i0064`) & handwritten English cursive (`i0178`) | German `Makima kann dich hören.` (“Makima can hear you.”) narrows personal `dich` (“you”) specifically to acoustic `声(こえ)` (“voice”) in Japanese `声(こえ)はマキマに聞(き)かれる` (“Your voice is heard by Makima”); paired with `i0178` cursive English `You can only think of Halloween until You die`. |
| `CM-L-0067` | Pixel-verified `V08` drawn SFX lexicon (`i0057`–`i0191`) | `サッ` (“*Swish*”, Kusakabe bloody sleeve `i0068` P2; `0` SFX on `i0068` P1), `チリーン` (“*Chiriin*”, bell detonation `i0084`), `ゲコ` (“*Ribbit*”, `i0057, i0090`), `ジー` (“*Ziiip*”, Princi zipper `i0092`), `グキ` (“*Twist-crack*”, `i0094`), `ヌッ` (“*Squelch-pull*”, eye-arrow `i0115`–`i0116`), `ドボボボボボォ` (“*Glug-glug-glug*”, gasoline `i0146`), `ジャラ`/`ギギギギ` (“*Rattle*”/“*Creak*”, chain `i0150`–`i0159`), `ビチャッ` (“*Splatter*”, blood on Kishibe `i0184`); plus **`POST_FREEZE_PARATEXT`** `ドゴ` (“*Wham*”, `i0190`–`i0191`). |

### Rendering & Tonal Shifts (`CM-F-0042`–`CM-F-0045`)

| Shift ID | Locators | Non-Literal Framing vs. Literal Diegetic Boundary |
|---|---|---|
| `CM-F-0042` | `Ch. 63–66` (`i0043`–`i0085`) | Crisp sunlit pastoral meadow linework violently inverted by solid `#000000` ink-voids (`i0055`–`i0062, i0080, i0085`) and stark white negative-space slash grids (`i0074`–`i0075`). |
| `CM-F-0043` | `Ch. 67–68` (`i0117, i0123`–`i0137`) | Dry cracking ceramic/mannequin shell contours juxtaposed against wet, trembling hyper-realistic human facial musculature when civilian voices return (`i0127, i0129, i0133`). |
| `CM-F-0044` | `Ch. 68–69` (`i0146`–`i0167`) | Incandescent white negative-space flame silhouettes streaked with chaotic dry-brush hatching burning literally through Darkness's flat dark screentones. |
| `CM-F-0045` | `Ch. 70` (`i0174`–`i0187`) | Obsessive fine-line architectural penwork across Cosmo's `22` library shelves resetting sharply into high-contrast backlit alley noir. |

### Recurrences with Mandatory Counterinstances (`CM-X-0044`–`CM-X-0050`)

| Recurrence ID | Pattern & Exact Occurrences | Proposed Function & Mandatory Counterinstances |
|---|---|---|
| `CM-X-0044` | Blindfold secrecy ritual before Makima (`i0181`–`i0187`, echoing `V04` Kyoto) | Enforces non-witnessing of Makima's lethality; *counterinstances:* Yoshida lowers his blindfold afterward (`i0187` P4) whereas Kishibe keeps his tied in grief (`i0187` P6); Aki, Angel, & Princi are unblindfolded in Hell (`i0093`–`i0098`). |
| `CM-X-0045` | Seated sovereignty over human/doll bodies (`i0041, i0064, i0091`) | Escalates Master's single kneeling doll-chair (`i0041`) to Makima's mound of vanquished dolls (`i0091`); *counterinstance:* Darkness never sits, manifesting through vertical torso stacking (`i0058`) and bisected astronauts (`i0056`). |
| `CM-X-0046` | Silent ocular/gestural hemorrhage (`i0087`–`i0088, i0094`, echoing `V04` yakuza glare) | Visually equates Darkness and Makima's remote lethality; *counterinstance:* Darkness's counter-gesture violently breaks Makima's right arm (`i0095`–`i0096`), proving reciprocity. |
| `CM-X-0047` | Concealed bodily weapon-trigger (`i0115`–`i0116`, extending Denji/Katana/Reze) | Unifies weapon-merged transformation anatomy; *counterinstance:* Quanxi's trigger is pulled post-decapitation on a severed head by an ally, leaving `0` ally alive to pull it after `i0184`. |
| `CM-X-0048` | Unreeled chainsaw-chain tether (`i0150`–`i0163`, echoing `V06` shark-reins) | Adapts chain utility into combat lassoing; *counterinstance:* tethering a hostile predator turns momentarily against Denji in the doll tug-of-war (`i0158`–`i0160`). |
| `CM-X-0049` | Infinite tessellated architecture (`(i0044, i0045)` doors vs. `(i0178, i0179)` books) | Bookends `V08` with overwhelming cosmological scale; *counterinstance:* Hell's doors terrify via opaque withholding (`i0054`), whereas Cosmo's books destroy via total unfiltered disclosure (`i0176`–`i0178`). |
| `CM-X-0050` | Willful ignorance survival creed (`i0136, i0150, i0186`–`i0187`, extending `V07`) | Connects Quanxi's maxim, Denji's stubbornness, and Aldo's weeping chant; *counterinstance:* Quanxi herself breaks detachment for her Fiends (`i0145, i0182`–`i0184`) and falls. |

### Visual & Textual Readability Debts (`CM-VD-0062`–`CM-VD-0068`)

| Debt ID | Locator | Observed Limitation | Analytical Impact & Status |
|---|---|---|---|
| `CM-VD-0062` | `i0077` P2 | Darkness Devil's superimposed brush glyph is structurally untranscribable in Japanese or Latin orthography. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0063` | `i0058`–`i0059` | `17` floating severed arms (`~16`–`17` at `CM_CP03`) form `9`–`10` calligraphic/asemic clusters with `0` verified legible lexical string (refuting `"MAKIMA"` myth). | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0064` | `i0056` P1 | White circular shoulder-patch bird/branch silhouette on astronauts lacks textual identification. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0065` | `i0036, i0041, i0121, i0132, i0186`–`i0187` | Partially cropped urban signs incl. `龍 TATSU` (“Dragon TATSU”) & `[F]JMT` (`i0041`), `Angel` (`i0121`), `サコム` (“Sacom”, `i0132`), & `[C]OLORS` (`i0186`–`i0187`). | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0066` | `i0107` | Grayscale conversion of Ch. 67's originally color watercolor frontispiece compresses original magazine chromatic values. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0067` | `i0076` P4 | Unmasked Violence Fiend's four-eyed spiky-haired face carries `0` printed civil name (`CM-D-0026` kept `OPEN`). | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0068` | `i0178` lower-right | Cramped cursive ligature on `until` inside `You can only think of Halloween until You die`, corroborated directly by paired Japanese `死ぬまで` (“until you die”). | `LOGGED_NON_BLOCKING`. |

## Volume 09 (`CM-JP-V09` / `CM-WV-0009`) Form, Voice, Rendering & Recurrence Records

### Substantive Audits & Refinements (`CM-V-0002.v7`, `CM-V-0013`, `CM-V-0014.v7`, `CM-V-0017`)
- **`CM-V-0002.v7` (`CONFIRMED_100%_AND_SHARPENED_AT_V09`; reconciled to `CM-V-0002.v8` at `CM_CP03` via `CM-R-0095`):** All `8` qualifying solid-black outer-margin leaves (`i0013` split `43/57%`, `i0014`–`i0015` full = Denji cafeteria memory; `i0084` split `26/74%` with white-outlined right-margin vertical monologue, `i0085`–`i0088` full = Angel village massacre memory) strictly depict chronological retrospective past recollection (`0` exceptions across `V01`–`V09`). **Decisive negative-boundary proof:** Ch. 77–79's white-margin snowball fight (`i0142`–`i0183`) is a present-tense synchronous hallucination and `i0184`–`i0185` / `(i0190, i0191)` is counterfactual dying wish-fulfillment contradicting `V02 / i0114`–`i0115`, explaining why white outer margins hold unbroken; `i0043` P1–P2 confirms horizontal line-screening for instantaneous flashes; `i0008` parity card, white-spine dark `i0026, i0069, i0127`, dark combat `(i0108, i0109)`, and grayscale openers `i0007, i0049, i0171` corroborate all non-qualifying controls. **`CM_CP03` Reconciliation (`CM-V-0002.v8`, `CM-R-0095`, [CM_CP03 §3.1](checkpoints/CM_CP03.md)):** Direct pixel audit of `V05 / i0088` and `V07 / i0008` top half restores `CM-R-0038` alongside chronological analepsis (confirming `V07 / i0052` as genuine flashback): across all `1,580` narrative story pages in `V01`–`V09`, solid-black outer margins govern **autonomous displaced-reality planes (chronological retrospective analepsis OR autonomous sleep-dream dream-door space `V05 / i0086`–`i0088`, `V07 / i0008` top half)**, whereas synchronous waking or dying interior overlays and counterfactual projections (`V06 / i0139` P5; `V09 / i0027, i0043, i0129, i0142`–`i0185, i0190`–`i0191`) retain crisp white outer margins.
- **`CM-V-0013` (Ocularity Audit):** Makima's concentric multi-ringed irises (`i0007, i0015, i0053, i0083, i0086, i0099, i0114, i0121, i0122`) trigger subjugation-induced ocular hollowing (Angel's uniform gray pinpoint-pupil disks `i0087, i0094`; Aki's brow-shadowed unfocused irises `i0089, i0121, i0125`), contrasted with the Gun Devil's eyeless pistol-bore skull packed with weeping heads (`i0106`–`i0109`), Gun Fiend Aki's eclipsed orbit vs. Child-Aki's bright eyes (`i0140`–`i0185`), and Denji's blank blood-streaked stare (`i0187` P3).
- **`CM-V-0014.v7` (`UPDATED_AT_V09` — Motif-Postscript Spacer Law):** Adds `8` white inter-chapter spacers (`7` halftone-gray `i0028, i0048, i0070, i0090, i0130, i0150, i0170` + `1` unique unshaded pure-white-bodied Gun-Devil Pochita on `i0110`; note `i0048` hanging from displaced `n`/`m` handstraps and `i0150` firing three staggered `Chain saw man` (“Chain saw man”) bursts), `1` solid-black intra-chapter parity card (`i0008`), and `0` closing spacer → **`65/68` (`95.6%`) in-narrative** and **`72/75` (`96.0%`) total**.
- **`CM-V-0017` (Spread Rhythm & Frame Breaches):** All `14` true gutter-crossing spreads cluster exclusively in Ch. 75–79 (`0` in Ch. 71–74), advancing cumulative total to **`52`**. Five frame-breach modalities logged: `i0049` (Aki's empty left sleeve breaching border), `i0078` P2→P1 (Makima's waving right hand breaching horizontal gutter), `i0115` (death-roll columns overprinting borders/gutters), `i0131`–`i0136` (six-page `ピンポン` (“ding-dong”) siege across gutters), `i0147` P3→P2 (forehead chainsaw blade breaching Denji's tearful eye panel), and `i0177` P3→P4 (civilian woman's kitchen knife breaching gutter).

### Page Grammar & Visual Form (`CM-V-0061`–`CM-V-0069`)

| Visual ID | Feature & Exact Locators | Effect Hypothesis & Plausible Alternative / Counter-Pattern |
|---|---|---|
| `CM-V-0061` | Symmetrical 4-Column Vertical Strip Architecture (`(i0098, i0099)`) | Non-crossing facing four-pillar vertical staging uniting Times Square crowds (`FJMT` (“FJMT”)), unnamed U.S. head of state, and Control Devil Makima. |
| `CM-V-0062` | Archival Multi-Column Casualty Roll Layout (`i0103`–`i0123`) | Vertical `五十音順` (“Japanese syllabary order”) columns of `920` named dead overlaid atop apocalyptic spreads (`i0121` breaking collation order to elevate `早川アキ` (“Hayakawa Aki”) to line 5). |
| `CM-V-0063` | Abdominal Chain Ensemble Geometry (`(i0120, i0121)`, `(i0124, i0125)`) | Horizontal metal chains radiating from Makima's waist through six living/dead chests (incl. neck-sutured Sawatari `i0125`), visualizing contractual sovereignty literally. |
| `CM-V-0064` | Dual-Reality Crosscutting Montage (`i0142`–`i0187`) | Rhythmic panel-for-panel splicing between brutal ballistic street combat and white-margin Hokkaido snowfield play. |
| `CM-V-0065` | Three-Tier Horizontal Kinetic Blast Spread (`(i0144, i0145)`) | Full `2.0p` triple-band horizontal acceleration punching Denji through domestic apartment architecture into suburban sky (`パリン` (“shatter/crash”), `i0145`). |
| `CM-V-0066` | Domestic Still-Life Montage (`i0137`) | Wordless four-panel household inventory (three pairs of shoes, folded shirts, dishes, Nyāko) constructing catastrophe strictly through inert objects. |
| `CM-V-0067` | Framed Silent Counterfactual Closing Tableau (`(i0190, i0191)`) | Full-live-area white-bordered panoramic catch spread framed by three vertical tree trunks showing Child-Aki's intact gloved left hand catching Taiyō's throw. |
| `CM-V-0068` | Visceral Fleshy Halo Iconography (`i0007, i0122`–`i0126`) | Prefigured by `i0007`'s specular intestinal coils embracing Makima & Chainsaw-Denji, extruded from Makima's forehead gunshot wound (`i0122`), and scaled into a sky-spanning weapon portal (`i0126`). |
| `CM-V-0069` | Intra-Chapter Solid-Black Parity Card (`i0008`) | Parallels `V07 / i0132` by absorbing single-page color-opener offset so Ch. 71's spreads align cleanly on RTL turns. |

### Japanese & Multilingual Linguistic / Graphic Voice (`CM-L-0068`–`CM-L-0077`, All `EXACT_VERIFIED`)

| Voice ID | Speaker / Scope | Exact Verified Form & Control Observations |
|---|---|---|
| `CM-L-0068` | Makima tri-register sovereign voice (`i0014, i0055, i0061, i0083, i0086, i0093`–`i0095, i0134`) | Seamless shift between intimate feminine particles (`〜の`/`〜ね`), *ra-nuki* colloquialisms (`食(た)べれて` (“can eat”); `強(つよ)くでれる` (“can stand strong”)), and asymmetric command grammar (`これは命令(めいれい)です` (“This is an order”), `〜なさい`, `伏(ふ)せ` (“Down!”)). |
| `CM-L-0069` | Shared memory-erasure syntax (`i0078, i0084`–`i0087`) | Identical stunned interrogative structure (`あれ…？ なんでだっけ…？` (“Huh…? Why was it again…?”) in Aki `i0078` echoing Angel's `なんで今(いま)まで… 昔(むかし)の事(こと)を忘(わす)れてたんだろう` (“Why had I forgotten the past until now?”) & `あれ…？ なんで夜(よる)になってるんだ？` (“Huh…? Why has it turned to night?”), `i0084, i0087`) links Aki's devotion directly to Control Devil memory tampering. |
| `CM-L-0070` | Impersonal archival/military-report register (`i0103`–`i0126`) | Zero-pronoun nominalized documentary clauses (`以下(いか) 銃(じゅう)の悪魔(あくま)挙動記録(きょどうきろく)` (“Below: Behavioral Record of the Gun Devil”); `マキマ観測上(かんそくじょう) 29度目(どめ)の死亡(しぼう)` (“Makima's 29th observed death”)) across `25` consecutive SFX-free pages (`i0102`–`i0126`). |
| `CM-L-0071` | Pronoun & orthographic cleavage (`i0043` vs. `i0143`–`i0185`) | Adult Aki's controlled kanji `俺(おれ)` (“I”) regresses inside Gun Fiend's snowball hallucination into boyish katakana `オレ` (“I”), `オマエ` (“you”), and `トコ` (“moment/sight”, `i0182`), contrasting all-hiragana title `ゆきがっせん` (“snowball fight”, `i0151`) against kanji dialogue `雪(ゆき)合(がっ)戦(せん)` (“snowball fight”, `CM-SD-0041`). |
| `CM-L-0072` | Vocative threshold crossing (`i0136, i0139, i0147, i0165, i0174`) | Power drops `チョンマゲ` (“Topknot”) for `なあ！アキじゃろ!?` (“Hey! It's Aki, isn't it!?”) & `アキの匂(にお)いじゃ…` (“it's Aki's scent…”); Denji escalates from whispered `なあアキ` (“Right, Aki?”) to full civil name `早川(はやかわ)アキ!!` (“Hayakawa Aki!!”). |
| `CM-L-0073` | Future Devil's delayed dative pivot (`i0189`) | Split across two panels—`お前(まえ)は最悪(さいあく)な死(し)に方(かた)をしただろう` (“You died the worst possible death, didn't you?”) followed by `チェンソーの少年(しょうねん)にとってね` (“For the Chainsaw boy, that is”)—retroactively pivoting the `V04` prophecy onto Denji. |
| `CM-L-0074` | Oratorical sovereign register & verified `i0099` imperative (`i0096`–`i0099`) | High-register `我(われ)々(われ)人(じん)類(るい)` (“we, humankind”), `国(こく)民(みん)よ` (“O citizens”), and `2x`-verified `支(し)配(はい)の悪(あく)魔(ま)を殺(ころ)してほしい` (“Please kill the Control Devil”, `i0099`). |
| `CM-L-0075` | Six-page auditory saturation SFX `ピンポン` (“ding-dong”, `i0127, i0129, i0131`–`i0136`) | Hollow-outlined katakana chimes physically bridge panel gutters until halting dead on `i0136`–`i0137`. |
| `CM-L-0076` | Pixel-verified duel vs. snowfield SFX (`i0145, i0155, i0173, i0178, i0183`) | Real-world combat deploys `パリン` (“shatter/crash”, `i0145` P3, `2x`-verified), `パン` (“bang”, `i0155, i0173`), and `ザク` (“stab/slice”, `i0178`), whereas the entire snowball hallucination contains only one soft voiced snow-fall SFX: `ボッ` (“thump/poof”, `i0183` P1, `2x`-verified). |
| `CM-L-0077` | Commercial Easter eggs & household diminutives (`i0029, i0038, i0098, i0112, i0117`) | `パワ子(こ)ちゃん` (“Pawako-chan”), `ニャンボちゃん` (“Nyanbo-chan”), `FJMT` (“FJMT”), `フジモト おもち モグモグ` (“Fujimoto Mochi Munch-munch”, `i0112` `2x`-verified), and `フジモトレンタカー` (“Fujimoto Rent-a-Car”, `i0117` `2x`-verified). |

### Rendering & Tonal Shifts (`CM-F-0046`–`CM-F-0052`)

| Shift ID | Locators | Non-Literal Framing vs. Literal Diegetic Boundary |
|---|---|---|
| `CM-F-0046` | `i0007, i0049, i0171` | Grayscale-converted color openers: `i0007` specular visceral-coil embrace of Makima & Chainsaw-Denji (`2x`-verified, prefiguring `i0122`); `i0049` empty-sleeve seascape; `i0171` two-armed pre-Hell `6.12` (“June 12”) aquarium Polaroid. |
| `CM-F-0047` | `i0043` P1–P2 (`2x`-verified) | Horizontal line-screen instant memory flash replicating `V06 / i0139` P5 to separate instantaneous silent trauma flashes (Denji & Power on Hell's grass) from multi-page `CM-V-0002.v7` black-margin flashbacks. |
| `CM-F-0048` | `i0106`–`i0109, i0140`–`i0141` | Hyper-detailed mechanical ballistic inkwork and packed miniature skulls contrasting stark flat-tone coastal horizons (`i0100, i0120`). |
| `CM-F-0049` | `i0142`–`i0143, i0166`–`i0168, i0182`–`i0185, i0190`–`i0191` | Pure white snowfield minimalism and dark vertical tree trunks isolating Aki's dying vision from blackened suburban ruins (`i0161, i0180`). |
| `CM-F-0050` | `i0087, i0089, i0094, i0121, i0125` | Glazed blank-iris subjugation rendering (uniform stippled-gray disks and brow-shadowed unfocused irises) graphically marking Control Devil capture. |
| `CM-F-0051` | `i0180` P1, `i0182`, `i0187` P1–P3 | Three-stage literal/subjective fluid & gore grammar: solid-black blood droplets off Chainsaw-Denji's metallic jaw (`i0180` P1) → clear tears strictly inside Aki's snow hallucination (`i0182`) → visually ambiguous pale untoned viscous fluid (`i0187` P1–P2) and opaque solid-black blood streaks on blank human Denji (`i0187` P3), contrasting Makima's neat circular unbleeding forehead wound (`i0121`). |
| `CM-F-0052` | `i0018`–`i0025, i0034`–`i0037` | Domestic naturalist soft-linework defining the household sanctuary lost after `i0052`. |

### Recurrences with Mandatory Counterinstances (`CM-X-0051`–`CM-X-0058`)

| Recurrence ID | Pattern & Exact Occurrences | Proposed Function & Mandatory Counterinstances |
|---|---|---|
| `CM-X-0051` | Doors & thresholds (`i0017, i0027, i0127`–`i0129, i0139`–`i0140`) | Escalates taboo barrier motif; *counterinstance:* Denji explicitly turns AWAY from the metaphorical dream door (`i0027`), yet opens the literal apartment door (`i0139`) out of ordinary domestic hope (`なあアキ` (“Right, Aki?”)). |
| `CM-X-0052` | Birds / avian witnesses (`i0032, i0066, i0076, i0095`) | Continues eerie surveillance atmosphere; *counterinstance:* Hokkaido cemetery crows (`i0032`) function as comic mundane scavengers eating grave snacks rather than verified Makima surveillance vectors (`CM-D-0020`). |
| `CM-X-0053` | Canine commands & chains (`i0093` `伏(ふ)せ` (“Down!”), `i0120`–`i0125` chains, `i0130` chained Pochita) | Materializes Control Devil dominion; *counterinstance:* Denji refuses Makima's trip without realizing it (`i0015`–`i0016`), proving non-canine autonomous attachment prior to Ch. 77. |
| `CM-X-0054` | Vomiting as bodily truth (`i0013, i0031, i0033, i0046`–`i0047`) | Marks somatic recoil; *counterinstance:* unlike `V03 / i0096` or `V07 / i0107`, `i0047`'s synchronized vomiting cements joyful domestic family solidarity (`これで全員(ぜんいん)吐(は)いたな` (“Now all of us have thrown up!”)). |
| `CM-X-0055` | Snow & baseball catch (`i0001, i0031`–`i0037, i0142`–`i0191`) | Reverses `V02 / i0110`–`i0115`'s guilt trauma into counterfactual subjective absolution for Aki; *counterinstance:* transfers total waking catastrophe onto Denji (`i0187`–`i0189`). |
| `CM-X-0056` | Blood drinking / donation (`i0025`–`i0026, i0035, i0178`) | Reverses predatory feeding (`V01`–`V03`) into intimate non-erotic apology (`i0025`–`i0026`) and desperate voluntary civilian self-sacrifice (`i0178`). |
| `CM-X-0057` | Willful ignorance maxim (`V07 / i0192` → `i0027` → `i0134`) | Adopted by Denji as self-protective wisdom (`i0027`), weaponized into cruelty by Makima (`i0134`); *counterinstance:* shattered completely by Denji's lived grief (`i0187`–`i0188`). |
| `CM-X-0058` | Visceral coils & halos (`i0007` coils → `i0092` Angel's clean ring vs. `i0122`–`i0126` Makima's fleshy halo) | *Counterinstance:* Angel's clean ring symbolizes guilt-haunted weapon craftsmanship (`i0074`), whereas `i0007`'s specular coils and `i0122`–`i0126`'s fleshy halo embody visceral Control Devil dominion. |

### Visual & Textual Readability Debts (`CM-VD-0069`–`CM-VD-0073`)

| Debt ID | Locator | Observed Limitation | Analytical Impact & Status |
|---|---|---|---|
| `CM-VD-0069` | `i0009`–`i0010, i0032, i0037`–`i0038` | Micro-scale kitchen calendar digits, unheaded ryokan day grid, cemetery brushwork, and cropped `丸福 COF[FEE]` (“Marufuku Coffee”) contain no legible calendar year. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0070` | `i0010` (`0` visual panels) | Kobeni (`CM-S-0025`) is reported resigned (`i0010`) with `0` visual panels in `V09`, leaving post-Hell limb reattachment visually unverified. | **`CLOSED_AT_V10`** (`V10 / i0115`–`i0141` directly shows Kobeni alive with both arms visibly intact, `CM-R-0110`, range per `CM-R-0112`; secret contract `CM-D-0009` remains `OPEN` at `0/1,755`). |
| `CM-VD-0071` | `i0144, i0174` P4–P5 | Stylized blast lettering on `i0144` (halftone glyph spanning Tiers 2–3) and `i0174` P4–P5 (`シュ` (“shoo/whoosh”)) exhibits graphic distortion preventing rigid single-kana transcription (`i0145` P3 verified cleanly as `パリン` (“shatter/crash”)). | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0072` | `i0123, i0125, i0187` P1–P2 | Shadowed ocularity on neck-sutured Sawatari (`i0125`) obscures post-mortem vertical slits; pale untoned dripping fluid on `i0187` P1–P2 remains visually ambiguous (stylistic melting-snow echo on Sept 12); `i0123`'s `34` fatalities beneath firing Gun Devil leave Makima's survival mechanism undisclosed (`CM-D-0038`). | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0073` | `i0171` | Grayscale-converted `6.12` (“June 12”) Polaroid (no printed year) lacks narrative frame cues settling past excursion vs. counterfactual emblem (`CM-D-0039`); `V10`–`V24` remain unadmitted. | `LOGGED_NON_BLOCKING`. |

## Volume 10 (`CM-JP-V10` / `CM-WV-0010`) Form, Voice, Rendering & Recurrence Records

### Substantive Audits & Refinements (`CM-V-0002.v8`, `CM-V-0014.v8`, `CM-V-0013`, `CM-V-0017`)
- **`CM-V-0002.v8` (`CONFIRMED_100%_AND_SHARPENED_AT_V10`):** Every narrative page in `V10` (`0/174` solid-black outer-margin story leaves) upholds `CM-V-0002.v8` across all `1,754` cumulative story pages (`V01`–`V10`). Both `i0057`–`i0062` (synchronous waking psychic intrusion into the opened dream door, marked instead by Makima's instantaneous costume shift on `i0060`–`i0062` from casual apartment wear/ponytail to braided Public Safety shirt and black tie) and `i0120` P4 / `i0133` P4 (single-panel Pochita memory flashes of Denji's burger and date wishes) preserve crisp white outer margins. Two calibrated bleed controls sharpen the boundary without breaking it: `i0007` carries a `~18%` solid-black top Ch. 80 chapter-banner bleed, and `i0076` (blood-spattered Makima whispering `助(たす)けて チェンソーマン` (“Save me, Chainsaw Man”)) bleeds solid black flush to the top, right, and bottom edges while preserving a continuous `~5%` white vertical inner-spine margin along the left edge only (`F-07`).
- **`CM-V-0014.v8` (`STRUCTURAL_RUPTURE_AT_V10` — Fixed Arithmetic per `F-01`):** Following `CM_CP03`'s committed `V02`–`V09` baseline (`65/68` [`95.6%`] in-narrative; `72/75` [`96.0%`] total), `V10` prints **only one** traditional white Pochita spacer (`i0026`, Ch. 80 exit), followed immediately after Power's murder by **`7` consecutive solid-black `チェンソーマン` (“Chainsaw Man”) act-break cards** (`i0046, i0066, i0086, i0106, i0130, i0150, i0170`) plus **`1` unlabeled solid-black parity card** (`i0110`, absorbing grayscale-converted color opener `i0107`–`i0109`'s odd-page offset) (`1/9` in-narrative dividers). In segregated post-freeze paratext, `i0190` repeats the solid-black card and `i0191` carries a shirtless-Denji line-art card (`0` Pochita, `0` omake). Cumulative `V02`–`V10` totals drop sharply to **`66/77` (`85.7%`) in-narrative** (`65+1` / `68+9`) and **`73/85` (`85.9%`)** (`72+1` / `75+10`, counting `i0190` as the single closing divider slot) or **`73/86` (`84.9%`)** (`72+1` / `75+11`, counting both `i0190` and `i0191`).
- **`CM-V-0013` (Ocularity Audit):** Contrasts Makima's concentric ringed-iris close-ups (`i0050, i0076, i0103, i0183` P1) against Power's nervous sweat-beaded crosshair pupils (`i0041` P2), the blank subjugated eyes of brainwashed Special Division 5 (`i0151`–`i0155`), and Pochita's living round canine eye embedded directly inside the torn-out heart (`i0182` P2, `0` visible metal ripcord).
- **`CM-V-0017` (Spread Rhythm & Doorway Portal Geometry):** Adds **`14` true gutter-crossing art spreads** (`(i0034, i0035)`, `(i0042, i0043)`, `(i0064, i0065)`, `(i0068, i0069)`, `(i0082, i0083)`, `(i0084, i0085)`, `(i0092, i0093)`, `(i0108, i0109)`, `(i0144, i0145)`, `(i0156, i0157)`, `(i0160, i0161)`, `(i0164, i0165)`, `(i0180, i0181)`, `(i0188, i0189)`), advancing the cumulative total to **`66`** while escalating lethal doorway architecture across three scales: apartment threshold (`i0040`–`i0043`), waking psychic cellar door (`i0058`–`i0062`), and overhead Hell sky-doors `(i0092, i0093)`.

### Page Grammar & Visual Form (`CM-V-0070`–`CM-V-0079`)

| Visual ID | Feature & Exact Locators | Effect Hypothesis & Plausible Alternative / Counter-Pattern |
|---|---|---|
| `CM-V-0070` | Celestial Clouded-Globe Halo (`i0024` P4) | `2×`-verified **`8` clouded Earth-like globes** (`1` giant central globe behind Denji's head + `7` smaller satellite globes: `3` left, `4` right, `F-04`) surround Denji's face as he surrenders agency beside a husky; non-literal awe framing contrasting Ch. 88's literal orbital Earth. |
| `CM-V-0071` | Corridor Ink-Obliteration Execution Spread `(i0042, i0043)` | Turns Makima's finger-gun `ぱん` (“*Bang*”) into a full gutter-crossing black splatter wall behind Denji's open doorway, eliminating Power's torso in one quiet beat before switching the volume permanently to black act-break cards (`i0046`). |
| `CM-V-0072` | Instantaneous Costume Shift Inside White-Bordered Psychic Space (`i0060`–`i0062`) | Shifts Makima without transition from casual apartment top and loose ponytail (`i0047`–`i0059`) to braided Public Safety dress shirt and black tie inside white-margin waking dream-door space (`F-13`), marking institutional dominion without triggering `CM-V-0002` black margins. |
| `CM-V-0073` | Sutured Retainer Corridor Staging `(i0068, i0069)` (`CM-R-0115`) | Reconciled at `CM_CP04`: all `8` named portrait insets (including `プリンシ` (“Princi”) with vertical facial stitches) plus Beam's severed dark-fin head sit on **`i0068`**, while `i0069` top-right shows Galgali's headless muscular corpse & four-eyed severed head above Makima's `眷属` (“followers/retainers”) speech. |
| `CM-V-0074` | Three-Edge Black Bleed With Left Inner-Spine Margin (`i0076`) | Bleeds solid black flush to top, right, and bottom edges around blood-spattered Makima (`助(たす)けて チェンソーマン` (“Save me, Chainsaw Man”)) while retaining a crisp **`~5%` white vertical inner-spine margin along the left edge only** (`F-07`), separating dramatic darkness from `CM-V-0002` outer-margin analepsis. |
| `CM-V-0075` | Four-Armed Chainsaw Man Eruption & Portrait Diptych `(i0082, i0083)` → `(i0084, i0085)` (`CM-R-0115`) | Reconciled at `CM_CP04`: `(i0082, i0083)` already depicts the Hell Devil sliced into floating chunks (`i0082`) as four-armed Chainsaw Man lands (`i0083`, `ス チ` (“*S-ch*”)), while `(i0084, i0085)` is the borderless intestine-splatter full portrait spread of four-armed Chainsaw Man. |
| `CM-V-0076` | Hell Door-Sky Combat `(i0092, i0093)` & Tokyo Ceiling Breach (`i0104`–`i0105`) (`CM-R-0115`) | Reconciled at `CM_CP04`: `(i0092, i0093)` depicts combat inside **Hell** beneath the door sky (`地獄(じごく)のヒーロー` (“Hero of Hell”)); the full-page ceiling-door rupture back into Tokyo occurs on **`i0105`** directly after `i0104`'s cracks (`ピキ ピキ` (“*Crack-crack*”)). |
| `CM-V-0077` | Synchronized Seven-Panel Weapon-Human Trigger Montage (`i0154`–`i0155`) | Cross-cuts all seven brainwashed Special Division 5 triggers in tight rhythmic beats (`ピン` (“*Pin*”), `ギュ` (“*Tug-squelch*”) ×4, `パチン` (“*Snap*”), `シャ` (“*Shing*”) ×2, `ドュル` (“*Squelch-pull*”), RTL `カチ` (“*Click!*”), `F-06`), transforming bodily triggers into synchronized state choreography. |
| `CM-V-0078` | Five-Skyscraper Impact Spread `(i0160, i0161)` & Split-Page Combat Staging `(i0164, i0165)` / `i0166` | Upper tier of `(i0160, i0161)` P1 records **`5` struck skyscrapers** (`2` on `i0160` + `3` on `i0161` incl. far-left cratered dark-grid tower); `(i0164, i0165)` splits skewered Quanxi arrow-prow (`i0164`), headless kneeling white-shirted Reze (`i0165` P1), and long-coated Samurai Sword stride (`i0165` P2), followed by Flamethrower (`i0166` P1) and crouching Samurai Sword (`i0166` P2) (`F-07`). |
| `CM-V-0079` | Orbital Launch, Canine-Eyed Heart Ejection & Reentry Regeneration `(i0180, i0181)`–`i0187` | Transitions from voiced `ばん` (“*Bang*”) / `ばーん` (“*Baaang*”) launch into weightless black vacuum `(i0180, i0181)` to torn-out living canine-eyed Pochita heart (`i0182` P2, `0` visible metal ripcord) and fiery meteoric atmospheric regeneration (`i0184`–`i0187`). |

### Japanese Linguistic & Graphic Voice (`CM-L-0078`–`CM-L-0088`, All `EXACT_VERIFIED`)

| Voice ID | Speaker / Scope | Exact Verified Form & Control Observations |
|---|---|---|
| `CM-L-0078` | Denji & Makima canine register (`i0025, i0027`–`i0031`, `CM-R-0114`) | Reconciled at `CM_CP04`: Denji's `i0025` surrender is halting plain desiderative **`犬(いぬ)… に… なりたい マキマさんの……`** (“A dog... I want to become... Makima-san's......”), shifting into colloquial-polite `-です` (“is [polite]”) only on `i0027` (`俺(おれ)…もう…自分(じぶん)で何(なに)も考(かんが)えたくねーです…` (“I... don't want to think about anything myself anymore...”)), echoed by Makima's `お手(て)` (“Paw”) and `よしよし` (“Good boy / there, there”) (distinct from all-hiragana Ch. 81 TOC title `おてて` (“Paw / Little Hand”)). |
| `CM-L-0079` | Makima bilabial voicing shift (`i0042` vs. `i0178`–`i0179`) | Contrasts voiceless handakuten whisper `ぱん` (“*Bang*”, `i0042`) during Power's domestic execution against heavy voiced dakuten `ばん` (“*Bang*”) and elongated `ばーん` (“*Baaang*”) (`i0178`–`i0179`) during orbital ballistic bombardment. |
| `CM-L-0080` | Makima contractual disclosure register (`i0053`–`i0056` vs. `i0069`/`i0090`–`i0104`, `CM-R-0114`) | Reconciled at `CM_CP04`: across `i0053`–`i0056` Makima uses **intimate plain feminine-directive endings** (`だったんだよ` (“was, you know”), `壊すの` (“break [it]”), `きたんだよ` (“has come, you know”); **`0` `です` (“is [polite]”)/`ます` (“does [polite]”)**) with legal verb phrase `その契約(けいやく)を破棄(はき)する事(こと)` (“nullifying that contract”, `i0053`), reserving formal `です` (“is [polite]”)/`ます` (“does [polite]”) strictly for Chainsaw Man's retainers (`i0069`) and Kishibe (`i0090`–`i0104`). |
| `CM-L-0081` | Unspecified collective cover-up noun (`i0060`–`i0061`, `CM-R-0114`) | Verbatim `i0060` pairs `父親(ちちおや)` (“father”), `仕方(しかた)なく` (“having no choice”), `周(まわ)りの大人(おとな)` (“the adults around you”), and `借金(しゃっきん)` (“debt”) without naming yakuza; linking it to `CM-S-0013` remains strictly `INFERENCE` (`F-14`). |
| `CM-L-0082` | Angelic-hierarchy retainer roster (`i0068`–`i0069`) | Katakana angelology labels (`セラフィム` (“Seraphim”), `ドミニオン` (“Dominion”), `ヴァーチェ` (“Virtue”), `エンジェル` (“Angel”)) grouped alongside `プリンシ` (“Princi”), `ビーム` (“Beam”), `ガルガリ` (“Galgali”), and `パワー` (“Power”) as `眷属` (“followers/retainers”). |
| `CM-L-0083` | Weaponized distress trigger (`i0076`) | Makima deploys `助(たす)けて チェンソーマン` (“Save me, Chainsaw Man”), invoking the exact `助(たす)けて` (“Save me”) call she later characterizes (`SELF_REPORT`, `i0096`–`i0097`) as Chainsaw Man's automatic Hell summon. |
| `CM-L-0084` | Pop-cultural devotion vs. cosmic erasure (`i0096`–`i0104`) | Pairs casual katakana loanword `ファン` (“fan”) directly beside grand ontological nouns `死` (“Death”), `戦争` (“War”), `飢餓` (“Famine”), and `より良(よ)い世界` (“better world”), sustaining `CM-D-0040` sincerity ambiguity. |
| `CM-L-0085` | Ch. 85 organ-pun title (`i0006, i0107`–`i0109`) | `超(ちょう)跳(ちょう)腸(ちょう)・胃(い)胃(い)肝(かん)血(ぢ)` (“Super Jump-Intestine, Good-Stomach-Liver-Blood”) puns homophonously on upbeat slang `超調子いい感じ` (“feeling super great”), folding viscera into breezy pop diction. |
| `CM-L-0086` | Corporate coercive euphemism (`i0117` P1) | Family Burger manager's `ファミリーの平手打(ひらてう)ち` (“a family slap”) (`パシ` (“*Smack!*”)) disguises workplace battery in warm family branding, darkly parodying Makima's Movement 1 weaponization of chosen family. |
| `CM-L-0087` | Non-lexical demonic demand (`i0118`–`i0141`) | Single guttural roar `ヴァ！` (“Va!”, `i0118` P1) becomes an open semantic screen translated by terrified service workers into “bring a burger” and “go on a date.” |
| `CM-L-0088` | Canonical negative circumlocution for weapon humans (`i0151`–`i0152`, `CM-R-0114`) | Reconciled at `CM_CP04`: because Chainsaw Man allegedly ate their original category name (`SELF_REPORT`), Makima uses verbatim `彼(かれ)らは人(ひと)でも悪魔(あくま)でも魔人(まじん)でもない者達(ものたち)` (“They are beings who are neither human nor devil nor fiend”, `i0151`) and `彼(かれ)らの中(なか)にいる武器(ぶき)の悪魔達(あくまたち)` (“the Weapon Devils inside them”, `i0152`) alongside chapter title `武器(ぶき)人間(にんげん)` (“weapon humans”), precluding non-diegetic labels. |

### Rendering & Tonal Shifts (`CM-F-0053`–`CM-F-0059`)

| Shift ID | Locators | Non-Literal Framing vs. Literal Diegetic Boundary |
|---|---|---|
| `CM-F-0053` | `i0024` P4 vs. `(i0180, i0181)`–`i0187` | Non-literal `8` clouded Earth-like globes framing Denji's surrender (`i0024` P4) vs. literal outer-space Earth curvature during orbital ejection and reentry (`i0180`–`i0187`). |
| `CM-F-0054` | `(i0042, i0043)`–`i0045`, `(i0064, i0065)` | Subjective engulfing black ink wash swallowing Denji after Power's death and parricide exposure, expressing catatonic annihilation rather than literal ink immersion. |
| `CM-F-0055` | `i0077`–`i0085` | Dense chitinous crosshatching, armored plates, and visceral extruded intestine scarf visually severing four-armed Chainsaw Man from Denji's lean earlier two-armed weapon-merged silhouette (`V01`–`V09`). |
| `CM-F-0056` | `i0107`–`i0109` | Grayscale tankōbon conversion of Ch. 85's originally color opener/spread softens tonal blood separation and resets cleanly via solid-black parity card `i0110`. |
| `CM-F-0057` | `i0115`–`i0141` | Bright, flat commercial slapstick linework across `ファミリーバーガー` (“Family Burger”) and the neon dance arcade juxtaposed deadpan against instantaneous dismemberment (`i0118`–`i0127, i0136`–`i0137`). |
| `CM-F-0058` | `i0156`–`i0168` | High-velocity shattered-concrete skyscraper debris linework (`(i0160, i0161)` `5` struck towers) alternating with sharp anatomical stasis (skewered Quanxi `i0164`, headless kneeling Reze `i0165` P1). |
| `CM-F-0059` | `(i0180, i0181)`–`i0187` | Weightless solid-black orbital silence contrasting incandescent fiery atmospheric reentry streak as the thrown Pochita heart regenerates mid-fall. |

### Recurrences with Mandatory Counterinstances (`CM-X-0059`–`CM-X-0066`)

| Recurrence ID | Pattern & Exact Occurrences | Proposed Function & Mandatory Counterinstances |
|---|---|---|
| `CM-X-0059` | Handakuten `ぱん` (“*Bang*”) vs. dakuten `ばん` (“*Bang*”) / `ばーん` (“*Baaang*”) (`i0042` vs. `i0178`–`i0179`) | Graphs acoustic escalation from intimate domestic assassination to orbital bombardment; *counterinstance:* `i0178`–`i0179`'s far louder blasts fail to kill Chainsaw Man, whereas soft `ぱん` (“*Bang*”) kills Power instantly. |
| `CM-X-0060` | Escalating lethal doors (`i0040`–`i0043`, `i0058`–`i0062`, `(i0092, i0093)` → `i0104`–`i0105`, `CM-R-0115`) | Links apartment murder, psychic cellar parricide, and Hell ceiling breach (`i0104`–`i0105`); *counterinstance:* Denji opens `i0040` out of docile obedience, Makima forces `i0058` open invasively, and Chainsaw Man smashes `i0105` open destructively from Hell. |
| `CM-X-0061` | Canine subservience vs. untamable feral power (`i0016`–`i0031`, `i0077`–`i0189`) | Contrasts Makima's obedient seven huskies and `お手(て)` (“Paw”)-drilled Denji against four-armed Chainsaw Man; *counterinstance:* Chainsaw Man remains untamable yet still obeys Pochita's mundane fidelity to Denji's wishes (`i0120, i0133`). |
| `CM-X-0062` | Shared food as care, humiliation, and endurance (`i0008, i0014, i0027, i0041, i0047, i0132`–`i0135`, `CM-R-0112`) | Contrasts tasteless eel and Makima's post-murder breakfast (`i0047`) against Power's birthday cake (`i0041`), Kobeni's reassembled burger (`i0132`–`i0133`), and tasteless soft-serve (`i0135`); *counterinstance:* Makima's domestic cooking breeds terror, whereas Chainsaw Man's terrifying fast-food raid spares Kobeni and fulfills Denji's dream. |
| `CM-X-0063` | Bodily weapon-trigger pulls (`i0081` P1, `i0154`–`i0155`, extending `CM-X-0047`) | Unifies all seven Division 5 transformations into synchronized choreography (`ピン` (“*Pin*”), `ギュ` (“*Tug-squelch*”) ×4, `パチン` (“*Snap*”), `シャ` (“*Shing*”), `ドュル` (“*Squelch-pull*”), `カチ` (“*Click!*”)); *counterinstance:* `i0182` P2's torn-out living Pochita heart regenerates an entire body in space with **`0` visible metal ripcord/pull-ring**. |
| `CM-X-0064` | Makima's external tears without verbal interiority (`V05 / i0108` vs. `V10 / i0050`–`i0051`) | Links cinema weeping and post-murder laughter tears as strictly external somatic signs; *counterinstance:* both scenes preserve `0/1,755` verbal interiority, preventing simple alignment with either sincerity or pure artifice (`CM-D-0040`). |
| `CM-X-0065` | Visceral intestine scarf / halo continuity (`V09 / i0007, i0122`–`i0126` → `V10 / i0077`–`i0189`) | Transfers the coiled intestinal motif from Makima's Control halo directly onto four-armed Chainsaw Man's neck; *counterinstance:* Makima's halo projects disembodied command over chained corpses, whereas Chainsaw Man wears his own extruded viscera as solitary armor. |
| `CM-X-0066` | Sensory tastelessness & weaponized "family" doubling (`i0008`–`i0014, i0055` vs. `i0117, i0135`, **reconciled via `CM-R-0112`**) | Retracts non-attested `i0146`–`i0148` Kobeni–Makima `普通(ふつう)の生活(せいかつ)` (“normal life”) refrain; pairs Denji's post-Aki tasteless eel (`i0008`–`i0014`) with Kobeni weeping `にゃんも味(あじ)がしないいい…！` (“I can't taste anything at aaall...!”, `i0135`) and Makima's weaponized `家族` (“family”, `i0055`) with manager's `ファミリーの平手打(ひらてう)ち` (“a family slap”, `i0117`); *counterinstance:* Power's genuine birthday cake (`i0041`) and Pochita's clumsy burger/date loyalty (`i0120, i0133`). |

### Visual & Textual Readability Debts (`CM-VD-0074`–`CM-VD-0082`, Plus Closure of `CM-VD-0070`)

| Debt ID | Locator | Observed Limitation | Analytical Impact & Status |
|---|---|---|---|
| `CM-VD-0074` | `i0007` | Bank passbook `年月日` (“Date”) column is cropped/obscured beside `2×`-verified `お預り金額（円）` (“Deposit Amount [yen]”) **`*7,130,000`** (`¥7,130,000` (“7,130,000 yen”)) and clipped `差引残[高]` (“Balance”) `*7,1[30,000]`. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0075` | `i0041` P1 | `~10`–`11` thin lit candle shafts partially occlude chocolate plaque characters `デ[ン]ジくん [1]7才 / オメデトウ` (“[Happy] [1]7th Birthday, Denji-kun”) (`F-05`); age `17` cross-corroborated via `V03`/`V05`/`V07` `16歳` (“16 years old”) + `i0040` birthday. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0076` | `i0060` P1 | Partial beer-can lettering `SAP[PORO]` (“SAP[PORO]”) / `AS[AHI]` (“AS[AHI]”) and illegible micro-print newspaper columns beside Denji's dead father. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0077` | `i0016`–`i0065` | Seven huskies established on `i0016`–`i0018`, with fluctuating visible subset counts across subsequent apartment panels. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0078` | `i0033`–`i0035` | Large framed hallway wall engraving of falling winged figures carries `0` diegetic caption or printed title (strict non-importation of external artwork titles enforced). | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0079` | `i0081` P1 & `i0077` P4 | Diagonal screentoned cord-pull SFX on `i0081` P1 supports dual reading **`ザザ`** (“*Zaza*”) / **`ギギ`** (“*Gigi*”) (`F-06`), and `i0077` P4's blast-occluded abdominal-rupture glyph resists single-character certainty. | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0080` | `i0088` P2–P3 vs. **`V08 / i0042`** (`CM-R-0111`) | **`2×`-verified cross-volume continuity variance (`F-03`, upstream locator reconciled at `CM_CP04`):** Hell Devil's descending hand draws **`6` digits (`5` fingers + `1` thumb)** on **`V08 / i0042`** (correcting `V10`'s citation of `V08 / i0039`, which shows a single giant finger) versus **`5` nail-tipped digits (`4` fingers + `1` thumb)** on BOTH P2 and P3 of `V10 / i0088` (detached intestine loop + Chainsaw ear-tips sit left of pinky on P2). | `LOGGED_NON_BLOCKING` (cross-volume drawing variance locked). |
| `CM-VD-0081` | `i0107`–`i0109` | Grayscale tankōbon conversion of Ch. 85's color opener softens chromatic blood separation and duplicates the Ch. 85 title slug across `i0107` and `(i0108, i0109)` (`CM-SD-0045`). | `LOGGED_NON_BLOCKING`. |
| `CM-VD-0082` | `i0144`–`i0189` | Personal names and devil designations of the four newly introduced Special Division 5 weapon humans (`CM-S-0114`–`0117`) remain strictly unprinted (`0/174`). | `LOGGED_NON_BLOCKING` (`CM-D-0043` open). |
