---
title: "Girl meets Rock! — Current State and Corpus Map"
artifact_id: GMR_CURRENT_STATE
artifact_type: current_state_and_corpus_map
version: "2.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: GMR-INITIAL
authority_scope: "Accepted INITIAL foundation (G0/G1 passed), byte-verified V01–V12 inventory, and active continuous_sequential run GMR-RUN-20261226-V01-V12 through closed V08 (GMR-TX-0008) and longitudinal checkpoints GMR_CP01 (GMR-CP-01) and GMR_CP02 (GMR-CP-02); next operation V09 (GMR_CP03 scheduled at V09)"
source_boundary: "Japanese collected manga V01–V08 admitted and closed (GMR-WV-0001..0008; 1,634/1,634 admitted occurrences inspected across 1,638 spine occurrences; V01 i0206–i0207 & V02 i0198–i0199 sealed previews excluded; V03–V08 0 preview pages); V09–V12 byte-verified and authorized unadmitted; no audio or audiovisual witness supplied"
created: 2026-11-07
last_updated: 2026-12-29
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: GMR_ANALYTICAL_METHOD.md
  synthesis_architecture: GMR_SYNTHESIS_ARCHITECTURE.md
  method_status: canonical
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_ledgers_initialized: true
  required_day_one_infrastructure:
    - SOURCE_AND_PAGE_REGISTER.md
    - GROUP_RELATIONSHIP_AND_ROUTINE_LEDGER.md
    - DEPICTED_MUSIC_AND_PAGE_FORM_REGISTER.md
    - EVIDENCE_CLAIM_AND_REVISION_LEDGER.md
    - CHECKPOINT_AND_RECONSTRUCTION_REGISTER.md
  sequential_analysis_lock: OPEN
  next_permitted_operation: V09
sequential_execution:
  run_id: GMR-RUN-20261226-V01-V12
  mode: continuous_sequential
  unit_type: volume
  authorized_start: V01
  terminal_boundary: V12
  committed_high_water_mark: V08
  next_candidate_operation: V09
  confirmation_between_units: false
  run_state: active
recommended_reasoning_class: PREMIUM_QUALITY_FIRST
---

# Girl meets Rock! current entrypoint

**Girl meets Rock! / ふつうの軽音部**, also known by the evidence-library aliases **Futsuu no Keionbu / Futsu no Keionbu** (with `Futsu no Keionbu` verified directly on the V01 cover and spine), has the canonical root `series/girl-meets-rock/`. Verified publisher credits on `GMR-WV-0001` (`i0001`, `i0211`, `i0212`) and OPF metadata (`OPS/standard.opf`) establish **原作 クワハリ** (`Kuwahali`, original story) and **漫画 出内テツオ** (`Tetsuo Ideuchi`, OPF `file-as` `イデウチテツオ`, manga/art), publisher **集英社** (`JUMP COMICS+` / `JC DIGITAL`).

This is the single current authority route. The INITIAL foundation passed independent G0 review (`GMR-GR-0001`, with targeted live-governance riders v1.3) and G1 witness, `STILL_IMAGE` capability, and run-authorization verification (`GMR-GR-0002`). **SEQUENTIAL_ANALYSIS_LOCK = OPEN.** Owner-authorized run **`GMR-RUN-20261226-V01-V12`** (`mode: continuous_sequential`, `unit_type: volume`, `authorized_start: V01`, `terminal_boundary: V12`, `confirmation_between_units: false`, `run_state: active`) has accepted high-water mark **`V08`** (`8/12` volumes closed: `V01`–`V06` reconciled through `GMR_CP01`–`GMR_CP02`, plus `V07` [`GMR-TX-0007`] and **`V08`** [`GMR-TX-0008`, `199/199` admitted occurrences inspected, `1/1` visible printed folio `i0077` = `75` & `10/10` TOC starts at uniform `offset = -2`, `9/9` Critical Review findings adopted]; cumulative `1,634/1,634` admitted occurrences across `1,638` spine occurrences, `307` visible printed folios). The next permitted operation is **`V09`** (`GMR-JP-V09` / `GMR-WV-0009`). Planned full longitudinal reconciliation checkpoints run at most every 3 accepted volumes—**`V03` (`GMR_CP01`, closed)**, **`V06` (`GMR_CP02`, closed)**, **`V09` (`GMR_CP03`, next scheduled)**, and **`V12` (`GMR_CP04` + Synthesis-Stage Handoff `GMR-HO-0001`)**—shortened immediately for material group/state, formal, attribution, or claim revisions. No future-volume admission beyond `V12`, and no separate monograph, continuous synthesis, capability-grade, or PACTRIH run is authorized here.

## Evidence actually available

Deterministic verification on 2026-12-26 independently bound all **12 Japanese collected digital manga EPUBs (`GMR-WV-0001`–`GMR-WV-0012`, `V01`–`V12`)**: `1,022,321,596` total bytes, `100%` clean ZIP CRC, `OPS/standard.opf` (`omf.1.0`, `ja`, `集英社`, `page-progression-direction: rtl`), and `2,466` direct image-spine occurrences (`0` non-spine manifest images; uniform native `1440x2048` RGB JPEG pages; standalone front cover `i0001` followed by `(i_even = page-spread-right, i_odd = page-spread-left)` RTL facing pairs). Pre-lock `STILL_IMAGE` visual verification was confined exclusively to non-narrative `GMR-WV-0001` bibliographic apparatus (`i0001`, `i0002`, `i0208`–`i0213`, with `i0213` under-jacket bonus panel quarantined). `V01`–`V12` is a bounded inventory scope (`GMR-SG-004`), not a series-completion or story-ending claim. Serialization variants, other editions, translations, outside summaries, cross-series imports, and external recordings are excluded.

**No audio or audiovisual performance witness is supplied (`GMR-SG-003`, `SOURCE_SCOPE_LIMIT`).** Depicted singing, instrumental action, printed lettering/lyrics, audience reaction or implied graphic rhythm remain page/text evidence. They cannot establish heard timbre, pitch, vocal delivery, musical execution, tuning, tempo or an exact soundtrack. Real-world recordings and imagined performance are never admitted scene evidence.

`GMR-SG-001` (immutable bytes and `v1.0` spine-to-image maps) is **CLOSED** at G1 in the [source register](SOURCE_AND_PAGE_REGISTER.md). Per-volume chapter boundaries, true visual double-page spreads, in-volume bonus/apparatus classification, furigana/lettering legibility (`GMR-SG-002`), and on-page references/all-content language (`GMR-SG-005`) remain strictly frontier-bound and close sequentially one volume at a time as `V01`–`V12` are admitted.

## Current analytical routes

Read the [method](GMR_ANALYTICAL_METHOD.md) and [architecture](GMR_SYNTHESIS_ARCHITECTURE.md) fully.

| Initialized surface | Responsibility |
|---|---|
| [Source/page register](SOURCE_AND_PAGE_REGISTER.md) | Exact witnesses, page/component coverage and explicit absence of an audio source |
| [Group/relationship/routine ledger](GROUP_RELATIONSHIP_AND_ROUTINE_LEDGER.md) | Subject knowledge/state, directed ties, group roles and ordinary-life controls |
| [Depicted music/page form register](DEPICTED_MUSIC_AND_PAGE_FORM_REGISTER.md) | Drawn performance, lyrics/lettering, instrument depiction, audience framing and Japanese/graphic expression without invented sound |
| [Evidence/claim/revision ledger](EVIDENCE_CLAIM_AND_REVISION_LEDGER.md) | Deterministic routes, complete arguments, serious rivals and historical revisions |
| [Checkpoint/reconstruction register](CHECKPOINT_AND_RECONSTRUCTION_REGISTER.md) | Transactions, freezes, role gaps, synthesis gates and independent source-bounded model evaluation |

## Accepted sequential readings and checkpoints

| Unit | Witness | Chapters and admitted occurrences | Canonical reading | Transaction / Checkpoint | Excluded occurrences |
|---|---|---|---|---|---|
| `V01` | `GMR-WV-0001` | Ch. 1–12 (`「ギターを買う」` (“Buying a Guitar”) – `「バンドが解散する」` (“The Band Breaks Up”)) + Extra `番外編「友達を作る」` (“Making Friends”) + under-jacket `i0212`–`i0213` (`211/211` admitted occurrences inspected across `213` spine occ.; `70` printed folios `offset = 0`; `2` true continuous color spreads) | [V01 deep reading](readings/GMR_JP_V01_READING.md) | `GMR-TX-0001` (`12/12` Critical Review fixes adopted; `GMR_CP01` scheduled `<= V03`) | `i0206`–`i0207` (`次巻予告` sealed Vol. 2 preview) |
| `V02` | `GMR-WV-0002` | Ch. 13–21 (`「別の道を行く」` (“Going Separate Ways”) – `「別れ話をする」` (“Having a Breakup Talk”)) + Extra `番外編「セミの夢を見る」` (“Dreaming of a Cicada”) + jacket/under-jacket `i0203`–`i0205` (`203/203` admitted occurrences inspected across `205` spine occ.; `77` printed folios `offset = 0`; `0` cross-gutter spreads, `5` standalone splashes) | [V02 deep reading](readings/GMR_JP_V02_READING.md) | `GMR-TX-0002` (`11/11` Critical Review fixes adopted at `205/205` coverage; `GMR_CP01` confirmed on schedule at `V03`) | `i0198`–`i0199` (`次巻予告` sealed Vol. 3 preview) |
| `V03` | `GMR-WV-0003` | Ch. 22–30 (`「2学期が始まる」` (“Second Term Begins”) – `「思い出の音を聞く」` (“Hearing the Sound of Memories”)) + segregated post-freeze Extra `遠野 元いろいろ思う` (“Gen Tōno Thinks About Various Things”, `9/11` (“September 11”) flash-forward) + jacket/under-jacket `i0195`–`i0197` (`197/197` admitted occurrences inspected across `197` spine occ.; `66` printed folios `offset = 0`; `0` narrative cross-gutter spreads, `1` paratextual spread, `3` standalone splashes, `4` vertical gradient gutters) | [V03 deep reading](readings/GMR_JP_V03_READING.md) | `GMR-TX-0003` (`14/14` Critical Review fixes adopted at `197/197` coverage; next: `GMR_CP01`) | None (`0` Vol. 4 preview/ad occurrences) |
| `GMR_CP01` | `GMR-WV-0001`–`0003` | Full 3-volume longitudinal reconciliation across `V01`–`V03` (`611/611` admitted occ., `213` printed folios `offset = 0`, `15` direct `STILL_IMAGE` diagnostic re-inspections, `GMR-RG-0001`–`0008`, `GMR-MC-0001`–`0004`, `GMR-DEP-0001`–`0006`, erratum `GMR-R-0020`, `G3`/`G4`/`G5` `IN_PROGRESS`, `G10 = NOT_ASSESSED`) | [Checkpoint 01 (V01–V03)](checkpoints/GMR_CP01.md) | `GMR-CP-01` (closed; authorizes `V04`, next checkpoint `GMR_CP02 <= V06`) | `4` cumulative sealed previews (`V01 i0206`–`i0207`, `V02 i0198`–`i0199`) |
| `V04` | `GMR-WV-0004` | Ch. 31–39 (`「ヨンスが帰ってくる」` (“Yonsu Returns”) – `「レイハ荒ぶる」` (“Reiha Runs Wild”)) + segregated post-freeze Bonus `4巻おまけ漫画「文化祭を楽しむ」` (“Vol. 4 Bonus Manga: ‘Enjoying the Cultural Festival’”), Jump+ 4-koma `内田 桃の文化祭①` (“Momo Uchida's Cultural Festival 1”), Q&A #1–#4 & digital extras `i0203`–`i0205` (`205/205` admitted occurrences inspected across `205` spine occ.; `34` printed folios `offset = 0`; `2` continuous cross-gutter narrative spreads, `1` paratextual spread, `2` standalone splashes, `4` vertical gradient gutters, `5` stratified wordless pages) | [V04 deep reading](readings/GMR_JP_V04_READING.md) | `GMR-TX-0004` (`13/13` Critical Review fixes adopted at `205/205` coverage; next: `V05`, `GMR_CP02 <= V06`) | None (`0` Vol. 5 preview/ad occurrences) |
| `V05` | `GMR-WV-0005` | Ch. 40–48 (`「片鱗を示す」` (“Showing a Glimpse”) – `「問いを抱える」` (“Carrying a Question”)) + segregated inter-chapter profile/roster/Q&A #5–#7, post-freeze Bonus `5巻おまけ漫画「後輩と接する」` (“Vol. 5 Bonus Manga: ‘Interacting with Juniors’”), Jump+ 4-koma `内田 桃の文化祭②` (“Momo Uchida's Cultural Festival ②”), & digital extras `i0203`–`i0205` (`205/205` admitted occurrences inspected across `205` spine occ.; `17` printed folios `offset = 0`; `0` narrative cross-gutter spreads, `1` paratextual spread, `3` standalone splashes, `6` vertical gradient gutters, `8` stratified wordless pages) | [V05 deep reading](readings/GMR_JP_V05_READING.md) | `GMR-TX-0005` (`8/8` Critical Review fixes adopted at `205/205` coverage; next: `V06`, `GMR_CP02` at `V06`) | None (`0` Vol. 6 preview/ad occurrences) |
| `V06` | `GMR-WV-0006` | Ch. 49–57 (`「自分のことを知る」` (“Knowing Oneself”) – `「ハロウィンライブが始まる」` (“The Halloween Live Begins”)) + segregated inter-chapter Q&A #8–#12, post-freeze Bonus #1 `6巻おまけ漫画「女子にモテる」` (“Vol. 6 Bonus Manga: ‘Being Popular with Girls’”), Bonus #2 `番外編「賭けを楽しむ」` (“Extra Chapter: ‘Enjoying a Bet’”), 1st Character Popularity Poll `i0200`–`i0201`, & digital extras `i0205`–`i0207` (`207/207` admitted occurrences inspected across `207` spine occ.; `34` printed folios at uniform `offset = -2`; `0` narrative cross-gutter spreads, `1` paratextual spread, `5` narrative standalone splashes, `6` solid black-gutter pages, `6` vertical gradient gutters, `5` stratified dialogue-free pages) | [V06 deep reading](readings/GMR_JP_V06_READING.md) | `GMR-TX-0006` (`9/9` Critical Review fixes adopted at `207/207` coverage; next: `GMR_CP02` [`V01`–`V06`]) | None (`0` Vol. 7 preview/ad occurrences) |
| `GMR_CP02` | `GMR-WV-0001`–`0006` | Full 6-volume half-series longitudinal reconciliation across `V01`–`V06` (`1,228/1,228` admitted occ. across `1,232` spine occ., `298` visible printed folios [`264` at `offset = 0`, `34` in `V06` at `offset = -2`], `21` direct `STILL_IMAGE` diagnostic re-inspections across `V01`–`V06`, `GMR-RG-0001`–`0011`, `GMR-MC-0001`–`0006`, `GMR-DEP-0001`–`0007`, attributable erratum `GMR-R-0054`, `G3`/`G4`/`G5` `IN_PROGRESS`, `G10 = NOT_ASSESSED`) | [Checkpoint 02 (V01–V06)](checkpoints/GMR_CP02.md) | `GMR-CP-02` (closed; authorizes `V07`, next checkpoint `GMR_CP03 <= V09`) | `4` cumulative sealed previews (`V01 i0206`–`i0207`, `V02 i0198`–`i0199`; `0` in `V03`–`V06`) |
| `V07` | `GMR-WV-0007` | Ch. 58–66 (`「ヨンス昂ぶる」` (“Yonsu Gets Pumped Up”) – `「在りし日々を想う」` (“Thinking of Bygone Days”)) + `5` segregated `PARATEXT_PROFILE` sheets, `3` post-freeze Extras (`「バイト仲間を作る」` (“Making a Part-Time Job Coworker”), `「他のクラスを見にいく」` (“Going to See Other Classes”), `「不運に見舞われる」` (“Struck by Misfortune”)), `スペシャルサンクス！` (“Special Thanks!”), & digital extras `i0205`–`i0207` (`207/207` admitted occurrences inspected across `207` spine occ.; `8` visible printed folios at uniform `offset = -2`; `1` asymmetric continuous cross-gutter narrative spread `i0058`–`i0059`, `1` paratextual spread, `5` narrative splashes, `33` solid black-gutter flashback pages, `13` vertical gradient gutters + `2/10` hard exits falsifying V06's `100%` gradient-exit rule, `12` stratified dialogue-free pages, delayed closing title `i0125`) | [V07 deep reading](readings/GMR_JP_V07_READING.md) | `GMR-TX-0007` (`7/7` Critical Review fixes adopted at `207/207` coverage; next: `V08`, `GMR_CP03 <= V09`) | None (`0` Vol. 8 preview/ad occurrences) |
| `V08` | `GMR-WV-0008` | Ch. 67–75 (`「在りし日々に揺れる」` (“Swaying in Bygone Days”) – `「誘惑に溺れる」` (“Drowning in Temptation”)) + `6` segregated inter-chapter paratext inserts (`i0028`/`i0148`/`i0168` notes, `i0048` `Aerial Stem` roster, `i0088` first-half setlist, `i0128` Q&A), post-freeze Bonus `8巻おまけ漫画「バンドに勧誘する」` (“Vol. 8 Bonus Manga: ‘Recruiting for a Band’”), & digital extras `i0197`–`i0199` (`199/199` admitted occurrences inspected across `199` spine occ.; `1/1` visible printed folio `i0077`=`75` & `10/10` TOC starts at uniform `offset = -2`; uniform `9×20` parity, `1` sole continuous cross-gutter narrative spread `i0180`–`i0181` with Page 12 delayed Ch. 75 title, `1` paratextual spread, `39` solid black-gutter pages, `7` vertical gradient gutters across `7` flashback episodes [`5/7` = `71.4%` gradient exits vs. `2/7` = `28.6%` hard cuts], `2` Tier-B + `3` Tier-C dialogue-free pages) | [V08 deep reading](readings/GMR_JP_V08_READING.md) | `GMR-TX-0008` (`9/9` Critical Review fixes adopted at `199/199` coverage; next: `V09`, `GMR_CP03` at `V09`) | None (`0` Vol. 9 preview/ad occurrences) |

The [standing source-reading configuration](GMR_SYNTHESIS_ARCHITECTURE.md#independent-source-reading) applies at every authorized unit. The `GMR-TX` transaction retains the contribution evidence and its disposition.

## Realized execution profile, roles, and stop conditions

- **Execution topology and inspection lanes:** Owner-controlled Windows workstation (`NVIDIA GeForce RTX 3080 Ti`, `ffmpeg -hwaccel cuda` decode probe verified exit `0`; bit-exact ZIP stream extraction for native `1440x2048` single pages, high-fidelity chroma-4:4:4 RGB `2880x2048` RTL facing-spread composites, and `2x` Lanczos lossless PNG diagnostic crops preserving exact full-page `(x0, y0, x1, y1)` bounds). `inspection_lanes: [STILL_IMAGE, TEXT]`, `image_inspection: VERIFIED` across independent subagent contexts (`MediaResolution: "high"`; effective internal runtime resampling unexposed), `audio_content_inspection: NOT_APPLICABLE` / `continuous_av_inspection: NOT_APPLICABLE` (`GMR-SG-003`).
- **Standing orchestrator and multi-agent reading team ([topology §4.1](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)):** Gemini Orchestrator mode (`Carbon High` planner/orchestrator with isolated native `Gemini Neon (XHigh)` analytical subagents; serialized single-writer repository integrator; runtime model IDs left `UNKNOWN` where unexposed to subagent contexts). Each volume runs five independent `Neon XHigh` contexts: accountable Principal Reader (100% admitted-page inspection, canonical reading authorship, cross-agent reconciliation), Specialist 1 (Character, Group, Directed Relationships & Ordinary Life), Specialist 2 (Visual Form & Expressive Economy), Specialist 3 (Depicted Music & Japanese Graphic Voice), and a distinct 2-Phase Critical Reviewer (source-first decisive/contrary/out-of-list inspection before draft + adversarial post-draft audit), plus a fresh `Neon XHigh` Adjudicator if contested and fresh `Neon XHigh` Checkpoint Analysts at `GMR_CP01`–`GMR_CP04`.
- **Reasoning classes and prose standard:** Architecture and continuous synthesis use `PREMIUM_QUALITY_FIRST`; sequential volume analysis uses `SUBSTANTIVE_ANALYSIS`; checkpoints, retrospective specialists, monographs, and reconstruction models use `DEEP_SYNTHESIS`; deterministic mapping `BOUNDED_STANDARD`; checksums `ROUTINE_FAST`. All analytical prose obeys [handoff contract §15](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md) (v1.7, Analytical Monograph Register): English exposition, impersonal third-person academic voice, brief verified Japanese quotations with immediate parenthetical English translations, and §15.2 source-verified Japanese name evidence.
- **Stop conditions:** Stop immediately at the preceding accepted boundary if any authorized witness fails exact-byte/SHA-256 verification or renders unreadable, if required `STILL_IMAGE` or independent subagent participation becomes unavailable, if an unresolved authority/concurrent-edit conflict occurs, upon owner interruption, or upon reaching the terminal `V12` + `GMR_CP04` + Synthesis-Stage Handoff boundary. Resume from complete committed files and actual accepted state. Primary images, lyric/text dumps, recordings and private source identifiers stay outside Git. The [local descriptor](.repository/series-registry.json) classifies this supplied project as MANGA; housekeeping owns global routing.
