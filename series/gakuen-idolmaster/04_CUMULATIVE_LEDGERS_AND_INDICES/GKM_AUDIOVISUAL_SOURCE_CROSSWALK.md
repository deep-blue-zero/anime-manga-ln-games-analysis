---
title: "Gakuen Idolmaster V2 - Audiovisual Source Crosswalk"
project: "Gakuen Idolmaster"
document_type: "persistent ledger"
version: "2.5"
source_lock: "GAKUMAS V2 Source Lock 1.0"
initialized: "2026-08-13"
last_updated: "2026-12-03 — Mao, Lilja and Sumika’s guarded recording identities; 2026-12-03 — Kotone guarded original and child source routes; 2026-12-03 — Manifest 41 guarded support editions; 2026-12-02 — bounded Shuka portrait and source routing"
revised: "2026-11-15"
revision_note: "v2.5 correction (source-to-analysis audit 2026-11-15; transitions REVISE in scope and STRENGTHEN): the SUGAR FLAVOR commu row now names both non-additive C4 commu versions (GKM-SAA-076); AV-HKNE-R88-05 records the Kanae step backgrounds as AV-C staging evidence (GKM-SAA-265); no media identity changed"
status: "active; Phase-3 character audiovisual crosswalk complete at 13/13"
---

# AUDIOVISUAL SOURCE CROSSWALK

> **Revision record — v2.5, 2026-11-15 (source-to-analysis audit corrections).** (1) GKM-SAA-076: the Mao-section `SUGAR FLAVOR` commu row maps to `adv_cidol-amao-3-017_01..03` while the Rinami rows map the duo to CIDOL 018; both are correct for their own character, and the row now says that the two commus are separate, non-additive C4 versions of the unit's origin. (2) GKM-SAA-265, STRENGTHEN: the `AV-HKNE-R88-05` row adds the backgrounds of two Kanae step variants. Existing cell text is kept. The earlier `last_updated` value read "2026-09-11 — RINHA-AV-20260911 bounded evidence integrated; perceptual review open".

This is a cumulative V2 project ledger. It is initialized in Phase 0 and must be updated rather than recreated as later phases add evidence.

The [Carbon recorded-edition crosswalk](../05_AUDIOVISUAL_ANALYSIS/GKM_CARBON_RECORDING_IDENTITY_CROSSWALK.tsv) resolves the November SRC and playback IDs to registered recordings, individual review objects, source-clock coordinates and edition limits. The stage and dialogue routes below retain their existing project IDs.

## Schema

| field | meaning |
| --- | --- |
| AV_source_id |  |
| internal_source_id |  |
| character |  |
| story_state |  |
| official_or_UI_title |  |
| community_title |  |
| distinctive_Japanese_anchor |  |
| public_metadata_source |  |
| supplied_raw_file |  |
| verification_status |  |

## Seed entries

No substantive entries are asserted at Phase 0. The schema is intentionally initialized before close reading so later evidence can be added without changing data conventions.

## Phase 3 — Saki machine/human audiovisual crosswalk

### Music and MV objects

| AV ID | human-facing title | Japanese title | internal story anchors | official/public identity | supplied-file naming target | verification |
| --- | --- | --- | --- | --- | --- | --- |
| AV-MUS-SAKI-001 | Fighting My Way | `Fighting My Way` | `adv_cidol-hski-3-000_01..03` | official 1st single / official MV / streaming entry | `AV-MUS-SAKI-001_Fighting_My_Way_official_MV.*` | AV supplied and inspected |
| AV-MUS-SAKI-002 | Boom Boom Pow | `Boom Boom Pow` | later repertoire audit; no unique direct ADV story claim fixed | official 2nd-single lead track | `AV-MUS-SAKI-002_Boom_Boom_Pow.*` | AV supplied and inspected |
| AV-MUS-SAKI-003 | EGO | `EGO` | external image-song layer; no unique direct ADV story claim fixed | official 2nd-single track / official MV collection | `AV-MUS-SAKI-003_EGO_official_MV.*` | AV supplied and inspected |
| AV-MUS-SAKI-004 | Campus mode!! Saki Solo | `Campus mode!! [花海咲季 Solo ver.]` | `adv_cidol-hski-3-008_01..03` | official 1st-single track | `AV-MUS-SAKI-004_Campus_mode_Saki_Solo.*` | AV supplied and inspected |
| AV-MUS-SAKI-005 | Wildest Flower | `Wildest Flower` | `adv_dear_hski_028..036`; `cidol 017` | STEP3 streaming/MV; official 3rd-single lead | `AV-MUS-SAKI-005_Wildest_Flower_official_MV.*` | AV supplied and inspected |
| AV-MUS-SAKI-006 | Gamushara ni Ikou! Saki Solo | `がむしゃらに行こう！ [花海咲季 Solo ver.]` | `adv_cidol-hski-3-015_01..03` | official 2nd-single track | `AV-MUS-SAKI-006_Gamushara_Saki_Solo.*` | AV supplied and inspected |
| AV-MUS-SAKI-007 | Saki H.I.F. prescribed song | `ガラクタロード` | P3/D-SAKI final; `adv_cidol-hski-3-018_*` variant discussion | transcript/game performance identity | `AV-MUS-SAKI-007_Garakuta_Road_Saki_HIF.*` | AV supplied and inspected |
| AV-MUS-SAKI-008 | GO MY WAY!! Saki | `GO MY WAY!!` | `adv_cidol-hski-3-019_01..03` | inherited franchise song / game performance | `AV-MUS-SAKI-008_GO_MY_WAY_Saki.*` | AV supplied and inspected |
| AV-MUS-SAKI-009 | Hajime Saki Solo | `初 [花海咲季 Solo ver.]` | P1 institutional state | official 1st-single track | `AV-MUS-SAKI-009_Hajime_Saki_Solo.*` | AV supplied and inspected |
| AV-MUS-SAKI-010 | Endless Dance Saki Solo | `ENDLESS DANCE [花海咲季 Solo ver.]` | later title/succession context | official 3rd-single announced track | `AV-MUS-SAKI-010_ENDLESS_DANCE_Saki_Solo.*` | AV supplied and inspected |
| AV-MUS-SAKI-011 | Ameagari no Iris | `雨上がりのアイリス` | U1/Re;IRIS track | official Re;IRIS single/MV | `AV-MUS-SAKI-011_Ameagari_no_Iris_ReIRIS.*` | AV supplied and inspected; unit synthesis pending |

### Dialogue objects

| AV ID | internal ID | human description | exact Japanese search anchors | supplied-file naming target | priority |
| --- | --- | --- | --- | --- | --- |
| AV-DIA-SAKI-001 | `adv_dear_hski_023.txt` | private aftermath of Ume's summer-H.I.F. victory | `最後まで、お姉ちゃんらしく振る舞えていたかしら`; `はじめて――……妹に負けちゃった`; `あなたの選択を、わたしが正解にしてみせる` | `AV-DIA-SAKI-001_adv_dear_hski_023.*` | P0 |
| AV-DIA-SAKI-002 | `adv_dear_hski_027.txt` | weakest Saki wins; Producer defines indomitability | `もっとも弱い花海咲季`; `不屈とは、倒れないことでも、折れないことでもありません`; `折れた心だって燃え上がらせる` | `AV-DIA-SAKI-002_adv_dear_hski_027.*` | P1 |
| AV-DIA-SAKI-003 | `adv_cidol-hski-3-018_01.txt` | quiet reciprocal admission of Producer/Saki weakness | internal ID plus adjacent opening lines from source bundle | `AV-DIA-SAKI-003_adv_cidol_hski_3_018_01.*` | P1 |
| AV-DIA-SAKI-004 | `adv_dear_hski_035.txt` | Producer's dream overwritten by Saki | `花海咲季で塗りつぶされてしまった`; `アイドルを輝かせる、期待っていうのよ`; `夢を見せた責任、とってあげる` | `AV-DIA-SAKI-004_adv_dear_hski_035.*` | P1 |
| AV-DIA-SAKI-005 | `adv_dear_hski_036.txt` | Prima Stella victory speech/open challenge | `これで終わりじゃないわよね`; `全員わたしについてきなさい`; `お姉ちゃんが先陣を切るわ` | `AV-DIA-SAKI-005_adv_dear_hski_036.*` | P1 |
| AV-DIA-SAKI-006 | `adv_cidol-hski-3-000_03.txt` | fear of Ume seeing the weak Saki before Fighting My Way | `実は情けないお姉ちゃんなんだってばれたら`; `ありのままの咲季さんは、弱気で見栄っ張りで強がってばかりですが`; `心のままに、不屈と勝利を歌ってくるわ` | `AV-DIA-SAKI-006_adv_cidol_hski_3_000_03.*` | P1 |


### Supplied Saki AV objects resolved

| AV identity | supplied public/whole-file identity | exact internal crosswalk | resolution |
| --- | --- | --- | --- |
| FMW commu | `【楽曲コミュ】Fighting My Way【花海咲季】【学マス】` | `adv_cidol-hski-3-000_01..03`; requested scene `_03` | inspected |
| Garakuta commu | `【ガラクタロード】花海咲季 楽曲コミュまとめ` | `adv_cidol-hski-3-018_01..03`; requested scene `_01` | inspected |
| STEP3 compilation | `花海咲季 親愛度コミュ21～27話まとめ【STEP3】` | Dear 023 and Dear 027 | inspected |
| STEP4 compilation | `花海咲季 親愛度コミュ28～37話まとめ【H.I.F編】【STEP4】` | Dear 035 and Dear 036 | inspected |
| music/MV registry | 15 supplied music/MV files representing 11 work identities | `AV-MUS-SAKI-001..011` | inspected |

The exact byte sizes, hashes, codecs, resolutions, and durations are preserved in `GKM_PHASE3_SAKI_AUDIOVISUAL_SOURCE_MANIFEST.json`.
## Phase 3 — Temari public-search crosswalk (pending acquisition)

| human-facing identity | uploader-facing search/title | internal source | state |
| --- | --- | --- | --- |
| Temari affection 1–10 | `月村手毬 親愛度コミュ1～10話まとめ` | Dear 004, 009, 010 among packet | requested |
| Temari affection 11–20 / N.I.A. | `月村手毬 親愛度コミュ11～20話まとめ N.I.A` | Dear 015–017, 019–020 | requested |
| Temari affection 21–27 / STEP3 | `月村手毬 親愛度コミュ21～27話まとめ STEP3` | Dear 022, 023, 027 | requested |
| Temari affection 28–37 / H.I.F. | `月村手毬 親愛度コミュ28～37話まとめ H.I.F STEP4` | Dear 035–037 | requested |
| `Luna say maybe` commu | `【楽曲コミュ】Luna say maybe【月村手毬】【学マス】` | `adv_cidol-ttmr-3-000_01..03` | requested |
| STEP3 song commu | `月村手毬「一体いつから」楽曲コミュ` | `adv_cidol-ttmr-3-016_01..03` | probable identity; verify on acquisition |
| `ガラクタロード` commu | `【ガラクタロード】月村手毬 楽曲コミュまとめ` | `adv_cidol-ttmr-3-018_01..03` | requested |
| `Campus mode!!` commu | `月村手毬 Campus mode 楽曲コミュ` | `adv_cidol-ttmr-3-007_01..03` | secondary |
| `がむしゃらに行こう！` commu | `月村手毬 がむしゃらに行こう 楽曲コミュ` | `adv_cidol-ttmr-3-015_01..03` | secondary |
| music/MV registry | Temari six-work core + five supplemental works | `AV-MUS-TEMARI-001..011` | pending files |

## Phase 3 — Kotone public-search crosswalk

| human-facing identity | internal source | search anchor | state |
| --- | --- | --- | --- |
| Kotone affection 1–10 | Dear 001–010 | `藤田ことね 親愛度コミュ1～10話まとめ` | requested |
| Kotone affection 11–20 / N.I.A. | Dear 011–020 | `藤田ことね 親愛度コミュ11～20話まとめ N.I.A` | requested |
| Kotone affection 21–27 / STEP3 | Dear 021–027 | `藤田ことね 親愛度コミュ21～27話まとめ STEP3` | requested |
| `世界一可愛い私` commu | `adv_cidol-fktn-3-000_01..03` | `藤田ことね 世界一可愛い私 楽曲コミュ` | requested |
| `Yellow Big Bang！` commu | `adv_cidol-fktn-3-001_01..03` | `藤田ことね Yellow Big Bang 楽曲コミュ` | requested |
| `White Night! White Wish!` commu | `adv_cidol-fktn-3-006_01..03` | `藤田ことね White Night White Wish 楽曲コミュ` | requested |
| `Campus mode!!` commu | `adv_cidol-fktn-3-007_01..03` | `藤田ことね Campus mode 楽曲コミュ` | requested |
| `雨上がりのアイリス` commu | `adv_cidol-fktn-3-011_01..03` | `藤田ことね 雨上がりのアイリス 楽曲コミュ` | requested; group performance already held |
| `自己肯定感爆上げ↑↑しゅきしゅきソング` commu | `adv_cidol-fktn-3-013_01..03` | `藤田ことね 自己肯定感爆上げ しゅきしゅきソング 楽曲コミュ` | requested |
| `がむしゃらに行こう！` commu | `adv_cidol-fktn-3-016_01..03` | `藤田ことね がむしゃらに行こう 楽曲コミュ` | requested |
| `GO MY WAY!!` commu | `adv_cidol-fktn-3-019_01..03` | `藤田ことね GO MY WAY 楽曲コミュ` | requested |


## Phase 3 — Mao public-search crosswalk

| human-facing identity | internal source | search anchor | supplied public file / state |
| --- | --- | --- | --- |
| Mao affection 1–10 | Dear 001–010 | `有村麻央 親愛度コミュ1～10話まとめ` | **STAGED/INSPECTED** — 1080p30 compilation |
| Mao post-010 / 親愛度10.5 | `adv_dear_amao_010-01` | `有村麻央 親愛度10.5 麻央 覚醒` | **STAGED/INSPECTED** — `麻央、覚醒【有村麻央】親愛度コミュ10.5話...` 1080p30 |
| Mao affection 11–20 / N.I.A. | Dear 011–020 | `有村麻央 親愛度コミュ11～20話まとめ N.I.A` | **STAGED/INSPECTED** — 720p30 compilation |
| Mao affection 21–27 | Dear 021–027 | `有村麻央 親愛度コミュ21～27話まとめ STEP3` | **STAGED/INSPECTED** — 480p30 compilation |
| Mao affection 28–37 / H.I.F. | Dear 028–037 | `有村麻央 親愛度コミュ28～37話まとめ H.I.F STEP4` | **STAGED/INSPECTED** — 480p30 compilation |
| `Fluorite` commu | `adv_cidol-amao-3-000_01..03` | `有村麻央 Fluorite 楽曲コミュ` | **STAGED/INSPECTED** — 1080p30 |
| summer dorm / `キミとセミブルー` commu | `adv_cidol-amao-3-001_01..03` | `有村麻央 キミとセミブルー 楽曲コミュ` | **STAGED/INSPECTED** — 1080p30 |
| `Feel Jewel Dream` commu | `adv_cidol-amao-3-002_01..03` | `有村麻央 Feel Jewel Dream 楽曲コミュ` | **STAGED/INSPECTED** — 1080p30 |
| `Campus mode!!` commu | `adv_cidol-amao-3-007_01..03` | `有村麻央 Campus mode 楽曲コミュ` | **STAGED/INSPECTED** — 1080p60 |
| Hinamatsuri / `雪解けに` commu | `adv_cidol-amao-3-009_01..03` | `有村麻央 雪解けに 楽曲コミュ` | **STAGED/INSPECTED** — 1080p30 |
| `ミラクルナナウ(ﾟ∀ﾟ)！` Mao commu / Osaka homecoming | `adv_cidol-amao-3-013_01..03` | exact uploader-facing title: `【楽曲コミュ】ミラクルナナウ(ﾟ∀ﾟ)！【有村麻央】【学マス】`; fallback `有村麻央 ミラクルナナウ 大阪編` | **STAGED/VERIFIED** — 1080p60, AAC-LC ~128 kbps, ~8:44; Osaka/child-actor/parents sequence confirmed |
| `見て` / Ryuugetsu Maki commu | `adv_cidol-amao-3-015_01..03` | `有村麻央 見て 楽曲コミュ` | **STAGED/INSPECTED** — 1080p60 |
| `SUGAR FLAVOR` commu | `adv_cidol-amao-3-017_01..03` | `有村麻央 姫崎莉波 SUGAR FLAVOR 楽曲コミュ` | **STAGED/INSPECTED** — 1080p60. *(2026-11-15, GKM-SAA-076)* Mao’s CIDOL 017 and Rinami’s `adv_cidol-hrnm-3-018_01..03` are separate C4 accounts. Both recall an earlier invitation from Rinami that Mao declined. Mao makes the successful proposal in 017 and Rinami makes it in 018. [Story and recording comparison](../05_AUDIOVISUAL_ANALYSIS/08_HIMESAKI_RINAMI/GKM_RINAMI_CARBON_CHARACTER_RECONCILIATION_20261125.md#ripplesign-and-the-two-accounts-of-rehearsal) |
| Mao `ガラクタロード` | P3 prescribed-song context | `有村麻央 ガラクタロード H.I.F` | **STAGED** — 1080p60 rendered performance |

**2026-08-17 Mao acquisition delta:** the expanded communication boundary is now **complete**: all eight Mao `cidol` sequences and the full Dear spine including 親愛度10.5 are staged. Song communications remain in the Dialogue/Commu source branch; authored MVs, rendered 3DMVs, and full-song objects remain in the separate Music/MV branch.

## Phase 3 - Lilja public-search crosswalk

| human-facing identity | internal source | primary public search anchor | state |
| --- | --- | --- | --- |
| Lilja affection 1-10 | Dear 001-010 | `Gakumas Katsuragi Lilja affection commu 1-10` | requested; Japanese query in dedicated request doc |
| Lilja affection 11-20 / N.I.A. | Dear 011-020 | `Gakumas Katsuragi Lilja affection commu 11-20 NIA` | requested |
| Lilja affection 21-27 / STEP3 | Dear 021-027 | `Gakumas Katsuragi Lilja affection commu 21-27 STEP3` | requested |
| Lilja affection 28-37 / H.I.F. | Dear 028-037 | `Gakumas Katsuragi Lilja affection commu 28-37 HIF` | requested |
| `Shiroisen` commu | `adv_cidol-kllj-3-000_01..03` | `Gakumas Shiroisen Katsuragi Lilja song commu` | requested |
| `Campus mode!!` commu | `adv_cidol-kllj-3-006_01..03` | `Gakumas Campus mode Katsuragi Lilja song commu` | requested |
| `Atmosphere` commu | `adv_cidol-kllj-3-015_01..03` | `Gakumas Atmosphere Katsuragi Lilja song commu` | requested |
| REVERSI / `Tokimeki Emotion` | `adv_cidol-kllj-3-017_01..03` | `Gakumas Tokimeki Emotion REVERSI commu` | requested |
| `Garakuta Road` Lilja | especially `adv_cidol-kllj-3-018_03` | `Gakumas Garakuta Road Katsuragi Lilja song commu` | requested |
| Producer-history commu | `adv_cidol-kllj-3-010_01..03` | story-description search; title unresolved | requested P1 |
## Phase 3 — China public-search crosswalk and acquired-source closure

| human-facing identity | internal source | primary public search anchor | final state |
| --- | --- | --- | --- |
| China 親愛度 1–10 | Dear 001–010 | `学マス 倉本千奈 親愛度コミュ 1～10` | COMPLETE — Drive `1qB3EZXT46_teGexgHuk26rtYvPaZjPnJ` |
| China 親愛度 11–20 / N.I.A. | Dear 011–020 | `学マス 倉本千奈 親愛度コミュ 11～20 NIA` | COMPLETE — Drive `1A01BzommAVx79yDZIOmmI5WWzUq2AQ3z` |
| China 親愛度 21–27 / STEP3 | Dear 021–027 | `学マス 倉本千奈 親愛度コミュ 21～27 STEP3` | COMPLETE — Drive `1smRVO5UvSeYn1lYmSXnaNWTE_nPhJPFC` |
| China 親愛度 28–37 / H.I.F. | Dear 028–037 | `学マス 倉本千奈 親愛度コミュ 28～37 HIF` | COMPLETE — Drive `1BP3QbrYCASrYDsGVLESp7NVPo6aJHIc2` |
| `Wonder Scale` commu | `adv_cidol-kcna-3-000_01..03` | `学マス Wonder Scale 倉本千奈 楽曲コミュ` | COMPLETE — Drive `1c1k-nX0Ld76TLOmNJ16TrdoijJjCgFwN` |
| `日々、発見的ステップ！` commu | `adv_cidol-kcna-3-001_01..03` | `学マス 日々、発見的ステップ！ 倉本千奈 楽曲コミュ` | COMPLETE — Drive `143z8j5zrzTmpKL42OMjZ6mHGJTtQKdpl` |
| `Campus mode!!` commu | `adv_cidol-kcna-3-007_01..03` | `学マス Campus mode!! 倉本千奈 楽曲コミュ` | COMPLETE — Drive `1O3nx5Lw6MrAGiIfIXT4YHvW29qaAcM3H` |
| `雪解けに` family/Kanae commu | `adv_cidol-kcna-3-009_01..03` | `学マス 雪解けに 倉本千奈 楽曲コミュ` | COMPLETE; public-title mapping resolved — Drive `1LBaT5Ei7ND3qALQB22YwTqtc-YgJvUdc` |
| `空と約束` / STEP3 new-song commu | `adv_cidol-kcna-3-014_01..03` | `学マス 空と約束 倉本千奈 楽曲コミュ` | COMPLETE; title mapping directly verified — Drive `1fymSECYmKq4OOOGgkNUUfb_8cZGgvmBy` |
| ゆめぱしー `みちなるひろがる` | `adv_cidol-kcna-3-016_01..03` | `学マス みちなるひろがる ゆめぱしー コミュ` | COMPLETE — Drive `1cmKCgdek46iLWjcatXz7jhKIubJ0Kvfp` |

Canonical audiovisual source home: `VIDEO/06_KURAMOTO_CHINA` — Drive `1Dga2iSgb1O2o0wlXQ5zMeXCZBDNtyZCk`. Full 22-file technical identity, filename, duration and SHA-256 routing is governed by `GKM_PHASE3_CHINA_AUDIOVISUAL_SOURCE_MANIFEST.json` — Drive `1Sxn-q5KegPjQMcDmF0xLX2EKsHJYNdhT`.

## Phase 3 — Hiro public-search crosswalk

| human-facing identity | internal source | primary public search anchor | state |
| --- | --- | --- | --- |
| Hiro 親愛度 1–10 | Dear 001–010 | `学マス 篠澤広 親愛度コミュ 1～10 まとめ` | requested |
| Hiro 親愛度 11–20 / N.I.A. | Dear 011–020 | `学マス 篠澤広 親愛度コミュ 11～20 NIA` | requested |
| Hiro 親愛度 21–27 / STEP3 | Dear 021–027 | `学マス 篠澤広 親愛度コミュ 21～27 STEP3` | requested |
| Hiro 親愛度 28–37 / H.I.F. | Dear 028–037 | `学マス 篠澤広 親愛度コミュ 28～37 HIF` | requested |
| `光景` | earliest solo-song communication likely cidol 000 pending public alignment | `学マス 光景 篠澤広 楽曲コミュ` | title verified; internal episode mapping to verify on acquired file |
| `コントラスト` | public song; internal commu mapping to resolve on acquisition | `学マス コントラスト 篠澤広 楽曲コミュ` | requested |
| `サンフェーデッド` | public song; late-route comparator | `学マス サンフェーデッド 篠澤広 楽曲コミュ` | requested |
| `Campus mode!!` | `adv_cidol-shro-3-007_01..03` | `学マス Campus mode!! 篠澤広 楽曲コミュ` | requested; title explicit in source |
| retrospective `かわいくなりたかった` commu | `adv_cidol-shro-3-018_01..03` | title search first; fallback `学マス 篠澤広 かわいくなりたかった コミュ` | requested; public title unresolved |

## Rinami AV source crosswalk — requested, not yet inspected

| analytical object | human-facing retrieval identity | internal textual key | priority | state |
| --- | --- | --- | --- | --- |
| foundational solo | `clumsy trick / 姫崎莉波` | CIDOL 000 | P0 | REQUESTED |
| second solo | `L.U.V / 姫崎莉波` | exact internal song-commu mapping OPEN | P1 | REQUESTED |
| STEP3 solo | `36℃ U･B･U / 姫崎莉波` | CIDOL 013 | P0 | REQUESTED |
| inherited school song | `Campus mode!! / 姫崎莉波` | CIDOL 007 | P1 | REQUESTED |
| shared forceful song | `Howling over the World / 姫崎莉波` | CIDOL 012 | P1 | REQUESTED |
| H.I.F. theme | `ガラクタロード / 姫崎莉波` | CIDOL 017 | P1 | REQUESTED |
| peer duo | `SUGAR FLAVOR / RippleSign / 姫崎莉波・有村麻央` | CIDOL 018 | P1 | REQUESTED |
| supplementary original | `歌声は君いろ / 姫崎莉波` | official title; commu mapping not asserted | P1 | OPTIONAL |
| Dear STEP1 | `姫崎莉波 親愛度コミュ1～10話まとめ【STEP1】` | Dear 001–010 + 010-01 | P0 | REQUESTED |
| Dear STEP2/NIA | `姫崎莉波 親愛度コミュ11～20話まとめ【STEP2 / N.I.A.】` | Dear 011–020 | P0 | REQUESTED |
| Dear STEP3 | `姫崎莉波 親愛度コミュ21～27話まとめ【STEP3】` | Dear 021–027 | P0 | REQUESTED |
| Dear STEP4/HIF | `姫崎莉波 親愛度コミュ28～37話まとめ【STEP4 / H.I.F.】` | Dear 028–037 | P0 | REQUESTED |

See canonical request packet: `GKM_RINAMI_AUDIOVISUAL_BASELINE_AND_REQUESTS.md`.

## Sumika AV source crosswalk — integrated baseline complete

| layer | supplied / canonical source | internal crosswalk | priority | status |
| --- | --- | --- | --- | --- |
| foundational solo | `Tame-Lie-One-Step` official MV + 3DMV + song commu | CIDOL 000 | P0 | CLOSED — INSPECTED |
| second solo | `カクシタワタシ` full released audio + 3DMV + song commu | CIDOL 002 | P0 | CLOSED — INSPECTED; **no authored official MV asserted** |
| STEP3 solo | `Love & Joy` official MV + 3DMV + song commu | CIDOL 012 | P0 | CLOSED — INSPECTED |
| REVERSI unit | `ときめきエモーション` official MV + REVERSI 3DMV + song commu | CIDOL 017 + D-SUMIKA/D-LILJA | P0 | CLOSED — INSPECTED |
| inherited school song | `Campus mode!! [紫雲清夏]` 3DMV + song commu | CIDOL 007 | P1 | CLOSED — INSPECTED |
| supplementary original | `Kira Kira` official MV | exact commu mapping not asserted | P1 | CLOSED — BREADTH INSPECTED |
| common-song breadth | `がむしゃらに行こう！`, `Howling over the World`, `ミラクルナナウ(ﾟ∀ﾟ)！` 3DMVs | shared repertoire | P1 | CLOSED — BREADTH INSPECTED |
| Dear STEP1 | `紫雲清夏 親愛度コミュ1～10話` | Dear 001–010 + 010-01 | P0 | CLOSED — DIRECTLY INSPECTED |
| Dear STEP2/NIA | `紫雲清夏 親愛度コミュ11～20話` | Dear 011–020 | P0 | CLOSED — DIRECTLY INSPECTED |
| Dear STEP3 | `紫雲清夏 親愛度コミュ21～27話` | Dear 021–027 | P0 | CLOSED — DIRECTLY INSPECTED |
| Dear STEP4/HIF | `紫雲清夏 親愛度コミュ28～37話` | Dear 028–037 | P0 | CLOSED — DIRECTLY INSPECTED via equivalent 720p30 direct-upload materialization; oversized Drive original remains provenance |

Backfill note — 2026-08-17: the logical Dear 028–037 source remains Drive `1GDVAt5evYW4KoNAxLcZW5r3-u8qkW1Vn` (549,927,147-byte provenance object). Direct inspection used the equivalent 720p30/AAC-LC chat-upload materialization (195,093,333 bytes; SHA-256 `d95d80b4df9e104b4ed8a9c6f1c3c612f5907260f2e7b426eecafb537601a591`). This closes the former late acted-source gap without increasing the logical source count.

Canonical AV authority: `GKM_SUMIKA_COMPLETE_AUDIOVISUAL_BASELINE.md`. The old request packet is superseded provenance.

**Dear 011–020 recording locator, 2026-11-25.** 学マスコミュ保管委員会 published the Sumika compilation used for both editions. The Phase 3 manifest registers `SRC-0332` as a 720p30 file (288,540,028 bytes, SHA-256 `2cb5662547df16aa4fb02b89367c81ee21836dbfb0858fb767a9773f9fe9096f`). The paired local review used `LP-MEDIA-036`, the complete 360p30 rendition with Japanese audio (YouTube formats `134+139`, SHA-256 `f54f76b5129f9abb9f55ac34c755fbc6d043ae806ad94bce468b20b8370558ed`). Its cues use that rendition’s clock. PEND-016 still requires the historical file and a match to its registered checksum. [Public upload](https://www.youtube.com/watch?v=RDhJDf7sO9o) · [Phase 3 source manifest](../05_AUDIOVISUAL_ANALYSIS/09_SHIUN_SUMIKA/GKM_PHASE3_SUMIKA_AUDIOVISUAL_SOURCE_MANIFEST.json) · [Recording identities](../05_AUDIOVISUAL_ANALYSIS/GKM_CARBON_RECORDING_IDENTITY_CROSSWALK.tsv) · [Historical-edition requirement](GKM_CARBON_RESIDUAL_EVIDENCE_REGISTER.md#historical-edition-and-acquisition)

## Phase 3 Kotone source crosswalk — 2026-08-15

| layer | canonical source/home | scope/use |
| --- | --- | --- |
| staged songs/MVs/3DMVs | source root `3DMV and Songs/Kotone` — Drive folder `1vUlGpnLCt9zOiMdnaM0FObR1Iixp1Nb2` | 15 Kotone music/performance objects |
| staged commus | source root `Commus and Dialogue/Kotone` — Drive folder `1zVoR56SE0aAquEhkB_tOY8yvyyNY3Iss` | 11 Kotone whole commu objects |
| reused group performance | Re;IRIS `雨上がりのアイリス` — Drive `1YA2Z6qmQ-A9Bc8KMzTR5Oej9hV7KTGNz` | U1 distributed-focality comparison |
| exact song-commu control | `03_idol_communications.dialogue.txt` — Drive `1ddB7hr6IR6E4QaW67ikyOZ3n015KxFgo` | complete Kotone modular song-commu text |
| exact longitudinal control | `04_dear_idol.dialogue.txt` — Drive `1wUe9NuGF-96BLOsluxy4nKK6mj32Haw7` | complete Dear 1–27 text |
| source manifest | `GKM_PHASE3_KOTONE_AUDIOVISUAL_SOURCE_MANIFEST.json` — Drive `1rowv9DYPElYiV9RzvkogluB7zFQJ9NI8` | IDs, filenames, hashes, ffprobe, metrics, availability state |
| integrated analysis | `GKM_KOTONE_COMPLETE_AUDIOVISUAL_BASELINE.md` — Drive `1-fH6a0kyr-rkfRwJZFm0tHzQB2wtkkku` | governing Phase-3 AV interpretation |
| voice specialist | `GKM_KOTONE_DIALOGUE_VOICE_ACTING_CLOSE_READING.md` — Drive `1PxIQMjD4yPQKZIRAFBLP1foLA5GMJtOj` | acted register/longitudinal analysis |
| music specialist | `GKM_KOTONE_MUSIC_MV_AND_PERFORMANCE_CLOSE_READING.md` — Drive `1eSyTmXH8p_bnYmyrcEc9FbNUa0PBKuF8` | song, MV, 3DMV and repertoire analysis |
| unavailable exact comparator | Kotone `ガラクタロード` commu/3DMV | `OPEN-SOURCE`; do not infer from Saki/Temari versions |

## Hanami Ume — completed integrated AV crosswalk — 2026-08-19

Current authority: `GKM_UME_COMPLETE_AUDIOVISUAL_BASELINE.md` — Drive `1p-MzTVcTZ_Mercqc3WxHqXi1m8UwO7bV`. Historical acquisition register: Drive `1e3jV2sDoyyRMqUE5vSVMtEa3-7iGnuJa`; **superseded / do not use as current authority**.

Canonical source root: `VIDEO/10_HANAMI_UME` — Drive `1HjfDqEL12trHfV3gUMiwy52WI8Ns19Q0`. Canonical AV analysis home: Drive `1esibxxb2TD9RpSX3bsROE5Q4JHwL2HWY`.

| source ID | Drive ID | human-facing identity | canonical video folder | status |
| --- | --- | --- | --- | --- |
| `AV-UME-001` | `1px35YzmjVoIU78fuTRv3Zl2uXVIaHSd3` | Dear 001–010 compilation | `01_DEAR_ROUTE` | INSPECTED |
| `AV-UME-002` | `15bVizFZ9E9B-753sRleWPWl1rtZs4_yn` | Dear 011–020 compilation | `01_DEAR_ROUTE` | INSPECTED |
| `AV-UME-003` | `1ZJb5vRxCgzNy1X9nod-vlOIP9NUWECJ2` | Dear 021–027 compilation | `01_DEAR_ROUTE` | INSPECTED |
| `AV-UME-004` | `1B0M_2h4OalboPH5nyPTRznPSAgAjQEcW` | Dear 028–037 compilation | `01_DEAR_ROUTE` | INSPECTED |
| `AV-UME-005` | `1y7wQiV_EvUnM0HGSjC096djouF1W5vX-` | `The Rolling Riceball` song commu | `03_SONG_COMMUS` | INSPECTED |
| `AV-UME-006` | `1Lnb0F8tLLYu81k74VOfnZmdlMZ5mEX0-` | `グースーピー` song commu | `03_SONG_COMMUS` | INSPECTED |
| `AV-UME-007` | `1uzsjWQoSfl0EBsh8SkkjZJ1AFPwg0Yg5` | `真っ白いページと水彩の主人公` song commu | `03_SONG_COMMUS` | INSPECTED |
| `AV-UME-008` | `1PwyyN_u0c_7BCGaC0vJu53GN9AUdQCeE` | `Campus mode!!` song commu | `03_SONG_COMMUS` | INSPECTED |
| `AV-UME-009` | `1bpgJbU_aOdvO-Xea5p5tKveAcn-dJH6j` | `GO MY WAY!!` song commu | `03_SONG_COMMUS` | INSPECTED |
| `AV-UME-010` | `1m1YVGoWzVCrOpyMGV7wtM7R6dgcst1Ps` | `The Rolling Riceball` 3DMV | `04_MV_3DMV_AND_PERFORMANCE` | INSPECTED |
| `AV-UME-011` | `1yYvY6KwPdt8oyP7NwSRkJ2cUhKsCbNAW` | `The Rolling Riceball` official MV | `04_MV_3DMV_AND_PERFORMANCE` | INSPECTED |
| `AV-UME-012` | `1heKNzinpdTIidaVtWFDolKFXYDtU8Q2W` | `グースーピー` 3DMV | `04_MV_3DMV_AND_PERFORMANCE` | INSPECTED |
| `AV-UME-013` | `1-snA3qhHC8fRQlkrCKQDDr4XUS_LNLVM` | `グースーピー` complete-song asset | `04_MV_3DMV_AND_PERFORMANCE` | INSPECTED |
| `AV-UME-014` | `1mMPoCM6BxEh-FHPeCBQfeQq1HucFWqhS` | `真っ白いページと水彩の主人公` official MV | `04_MV_3DMV_AND_PERFORMANCE` | INSPECTED |
| `AV-UME-015` | `10l8cob-lmo-1g7A5KDfcmA6tx42tU2NI` | `Campus mode!!` Ume 3DMV | `04_MV_3DMV_AND_PERFORMANCE` | INSPECTED |
| `AV-UME-016` | `1HFVKsVdhJq5uEIqmNX9SyZc9ETTUIyE4` | `GO MY WAY!!` Ume 3DMV | `04_MV_3DMV_AND_PERFORMANCE` | INSPECTED |
| `AV-UME-017` | `1oBtWcbACnd5eymX1Avj_b4fhTH5A4lmf` | `つよつよ最強エクササイズ` official lyric video | `04_MV_3DMV_AND_PERFORMANCE` | INSPECTED |
| `AV-UME-018` | `1KRd0cLcCGn53lbuawpu2affoXAyHLjix` | `つよつよ最強エクササイズ` complete-song asset | `04_MV_3DMV_AND_PERFORMANCE` | INSPECTED |
| `AV-UME-019` | `19LxPYQCrsd4VI0Xjwvy9xOVrX70R5TdB` | `ENDLESS DANCE` Ume 3DMV | `04_MV_3DMV_AND_PERFORMANCE` | INSPECTED |
| `AV-UME-020` | `1-mghCIkRHuDPI06Mo7JSeF3XRC-tYYFb` | `Howling over the World` Ume 3DMV | `04_MV_3DMV_AND_PERFORMANCE` | INSPECTED |
| `AV-UME-021` | `1lbp2DWiDLBRNOTc6QcE7yPh9Qb7nFy6W` | `ミラクルナナウ(ﾟ∀ﾟ)！` Ume 3DMV | `04_MV_3DMV_AND_PERFORMANCE` | INSPECTED |

Source boundary: **21 canonical logical objects / 16,654.163 seconds / 4.626 hours / 2,097,560,948 bytes**. Complete technical metadata and SHA-256 hashes live in `GKM_PHASE3_UME_AUDIOVISUAL_SOURCE_MANIFEST.json` — Drive `1DOOKkdLf8_rWhGVGN22DpVTgLc7t9fib`.

A 2160p `The Rolling Riceball` capture (Drive `12UswhS3XfELuboQMZFtUQzXRu9JwUeRE`) is retained as a noncounted resolution duplicate. The matching 1080p60 object `AV-UME-010` was fully materialized, hashed, and inspected; no evidentiary gap follows from the connector's 256 MiB transfer ceiling.

## Hataya Misuzu — textual-to-AV crosswalk

| textual claim cluster | requested AV source | verification target | status |
| --- | --- | --- | --- |
| gentle surface / enormous appetite | Dear 1–10 + `ツキノカメ` | acoustic and facial coexistence of softness and capture rhetoric | REQUESTED |
| Temari containment → conflict → rivalry | Dear 6–10 and late Dear | addressee-specific voice/body changes | REQUESTED |
| Rinha separate-road friendship | Dear 11–20 | whether old-unit intimacy survives without reunion staging | REQUESTED |
| defeat pain / stored resentment | Dear 21–27 | public composure versus private vocal fracture | REQUESTED |
| night-sky sovereignty / Prima Stella | Dear 28–37 + `VEIL` / `Superlative` | celestial image, command, tears, open-future staging | REQUESTED |
| unit plurality | Begrazia `Star-mine` + Ume/Sena shared performance | center distribution and non-SyngUp unit identity | REQUESTED |
| permanent becoming | `VEIL` | arrangement/choreography/camera progression rather than fixed completed icon | REQUESTED |

## Juo Sena / 十王星南 Phase 3 crosswalk

**Current Cosmetic recording identity — December 3, 2026.** The [NexTone-delivered 257-second full-length upload](https://www.youtube.com/watch?v=-F2atEfFnF0) and the [official 156-second Game Size lyric video](https://www.youtube.com/watch?v=gS63yuCmW50) have distinct publication clocks. Recovered SRC-0380 / LP-MEDIA-119 (SHA-256 `a691062c56c0c7b7011360b882ff26ceeb378713b78871bc187444a42e88655c`) has strong whole-program correspondence to the credited full-length audio. The stream durations differ by 20 ms and the AAC and native decoded PCM differ. The exact master or encode lineage, official visual edition and any association with episode 020 remain open. The Carbon TSV lines for SRC-0380 and LP-MEDIA-119 preserve the old attribution limit and historical custody. [Technical comparison and source limits](../05_AUDIOVISUAL_ANALYSIS/12_JUO_SENA/GKM_SENA_CARBON_PLAYBACK_SUCCESSOR.md#cosmetic-scene-and-recording-attribution--2026-12-03)


| internal source family | public identity / search target | confidence | note |
| --- | --- | --- | --- |
| `adv_dear_jsna_001`-`010` | `学マス 十王星南 親愛度 1-10` | high | request one complete compilation |
| `adv_dear_jsna_011`-`020` | `学マス 十王星南 親愛度 11-20` | high | request one complete compilation |
| `adv_dear_jsna_021`-`027` | `学マス 十王星南 親愛度 21-27 HIF` | high | request one complete compilation |
| `adv_cidol-jsna-3-000_*` | `小さな野望` song commu | high | foundational solo |
| `adv_cidol-jsna-3-002_*` | `Campus mode!!` Sena commu | high | academy/family inheritance |
| `adv_cidol-jsna-3-003_*` | Valentine / `ハッピーミルフィーユ` packet | medium/high | source narrative and commercial song relation should be inspected directly |
| `adv_cidol-jsna-3-006_*` | `Our Chant` song commu | high | institutional address |
| `adv_cidol-jsna-3-011_*` | dream-unit construction; `Choo Choo Choo` candidate | provisional | do not collapse to named-song identity until public source confirms |
| `adv_cidol-jsna-3-015_*` | `赤裸々` song commu | high | STEP3 / exposure |
| `adv_cidol-jsna-3-016_*` | `ENDLESS DANCE` song commu | high | Sena/Ume/Misuzu shared context |
| Begrazia material | `Star-mine` MV/3DMV/commu | high official metadata | group focality |

Preferred Japanese search vocabulary: `親愛度コミュ`, `楽曲コミュ`, `プロデュースコミュ`, `3DMV`, `Solo ver.`, `全話`.

## Amaya Tsubame — completed integrated AV crosswalk — 2026-08-18

Current authority: `GKM_TSUBAME_COMPLETE_AUDIOVISUAL_BASELINE.md` — Drive `1OubUGaGvDwihXTFYbcft47uYYCc7zH50`. Historical acquisition register: Drive `1suCai5rq41r_paMGM7ZRyqSSW-e5iVmi`; **superseded / do not use as current authority**.

Canonical source root: `VIDEO/13_AMAYA_TSUBAME` — Drive `1QQD0Hzx31TFQwuFIaoiIQ2mOTa5Tpb14`. Canonical AV analysis home: Drive `1Uoc7z2Vg9U0xtMDpl1J-JCli1p9yX2Kj`.

| Drive ID | supplied title / object | source type | canonical analytical role | status |
|---|---|---|---|---|
| `1ZrBWq6qUu9vcWiFedI5DjodIg9agP_8s` | 親愛度0.5 / Dear 000 | Dear scene | pre-recruitment public/institutional baseline | INSPECTED |
| `1jluj7G5vkC0hoNgv1X84AYf7DMK8-Uex` | 親愛度1–10 | Dear compilation | shell-breaking, Misuzu loss, first Sena victory, childhood origin | INSPECTED |
| `1qJVs965ADATq5XO5REWD59hSluVxgK3S` | 親愛度11–20 | Dear compilation | N.I.A., Tsukika/Shion, hero ideal | INSPECTED |
| `1G6lu0SVhPL7aU-QUqfT2jI7hZdelV4TD` | 親愛度21–27 | Dear compilation | Sena retirement crisis, separation, star quality, summer defeat, winter wager | INSPECTED |
| `1Bn28xDmkBDOORLtjgpyn4TIfoMsgY8Wu` | おでかけコミュ全20種＋選択肢 | Produce-event compilation | formal/vendor, hobby, food, comedy, lower-stakes Producer registers | INSPECTED |
| `1DK6ev-04-cM7yzEfXi_rfx8RpJIgyTJL` | `理論武装して` 楽曲コミュ | song communication | heel/dark-hero authorship and fan-facing ethics | INSPECTED |
| `1wH2VSEp3ybnkSVvyFBdDURhzAppKPXH8` | `Campus mode!!` 楽曲コミュ | song communication | inherited institutional form under Tsubame authorship | INSPECTED |
| `1wmTQvEsbk371-a4DBd6jk5PuzOEM5T2c` | `クライアイ` 楽曲コミュ | song communication | rival-love, equal invitation, public redirection | INSPECTED |
| `1quXY7-DWBCwpuZUN80aUt6efj-JUnovg` | `理論武装して` Official Music Video | authored official MV | symbolic/editorial antagonism grammar | INSPECTED |
| `1r34FrA4oJQFIS2ReudVSqOqoJxtiSHQa` | `理論武装して` Tsubame rendering | 3DMV/game performance | embodied attack, angularity, direct camera confrontation | INSPECTED |
| `1X3qKG7Nq9nbhNLhf_HV1l3XyesNZ97ob` | `Campus mode!!` Tsubame rendering | 3DMV/game performance | bright institutional address with command/weight | INSPECTED |
| `15xIMZQ_pNrY7JOEyG5_1P2qpSQRxwjKV` | `クライアイ` Tsubame rendering | 3DMV/game performance | held center, beckoning authority, equal-facing invitation | INSPECTED |
| `1nUrWHkO7m5RvpIBLVLVTBWgCYSxP0ize` | `星南と燕の日常` | event communication | low-stakes Sena/Tsubame reciprocity and ordinary intimacy | INSPECTED |
| `1c2iTFS76Qu2V08L87Mn7WkMiFumqfeU-` | SSR support `やっと見つけたぞ！` | support communication | vice-president/institutional register and ensemble care | INSPECTED |

Source boundary: **14 canonical logical objects / 14,965.243 seconds / 4.157 hours / 1,347,835,563 bytes**. Seven isolated Dear clips are retained as supplemental inspection aids and are not counted as independent evidence. Complete technical metadata and SHA-256 hashes live in `GKM_PHASE3_TSUBAME_AUDIOVISUAL_SOURCE_MANIFEST.json` — Drive `1PuIH9a6NQ7TCYlrJe35LSnMQnPhDDB63`.
## Hataya Misuzu — completed AV crosswalk

| role | canonical location |
|---|---|
| music/performance source folder | Drive `1A7P4qm7AzuAaKZqWmp9dX7FUywxIfLSu` |
| speech/Dear/song-commu source folder | Drive `1OmMLf30qrLnLm-cMVWDHMKJNb7DtTCzL` |
| AV analytical home | Drive `1l5i5TIpuWe2_6L8jNQAujugqYFj5lJ4h` |
| textual-core home / revision addendum | Drive `1jBVPX6SZQDyLk4uQ21ImbuIjXCnD40t2` |
| source manifest | `GKM_PHASE3_MISUZU_AUDIOVISUAL_SOURCE_MANIFEST.json` |
| integrated authority | `GKM_MISUZU_COMPLETE_AUDIOVISUAL_BASELINE.md` |
| dialogue specialist | `GKM_MISUZU_DIALOGUE_VOICE_ACTING_CLOSE_READING.md` |
| music/MV specialist | `GKM_MISUZU_MUSIC_MV_AND_PERFORMANCE_CLOSE_READING.md` |
| evidence/metrics | `GKM_MISUZU_AV_EVIDENCE_AND_METRICS_MATRIX.md` |

Source boundary: 27 staged objects. Dear 021–027 used the raw/streamed connector path because its file size exceeds the ordinary connector threshold; it is present and hashed.

## Phase 3 Hiro complete source crosswalk

Canonical source folders:

- Dialogue/commus: Drive `1BHIqrWfgnE9kHHEAtjP9RY4ZB7kLgWlb`
- Music/3DMV: Drive `1x_yRi49R9YvrAAkHfgDTGxB1_xBJConW`

| drive_id | title | source type | evidence class | analytical role |
|---|---|---|---|---|
| 1UELlTgEu9lKMysQKjnLbt4MEUg9XWcbi | 【学マス】篠澤広　親愛度１～１０話【アイドルコミュ】-(720p30).mp4 | dear_compilation | S1-AV | Dear 001–010 / STEP1 |
| 15PC5cF8TmNAP9vi2ccO6M4Zw476JYWE8 | 【学マス】篠澤広　親愛度１１～２０話【アイドルコミュ】-(720p30).mp4 | dear_compilation | S1-AV | Dear 011–020 / N.I.A. |
| 1EDx0YyXW11f6CNg2Too0fh-7jpaEVU9Q | 【学マス】篠澤広  親愛度コミュ21～27話まとめ【STEP3】-(720p60).mp4 | dear_compilation | S1-AV | Dear 021–027 / STEP3 |
| 1Toi0yHcoq0jV0GMcA4JalcrlLMbnFxQO | 【学マス】 篠澤広 親愛度コミュ28～37話まとめ【H.I.F編】【STEP4】-(720p60).mp4 | dear_compilation | S1-AV | Dear 028–037 / H.I.F. |
| 10ZYoYqUEiQu4D5CllwOkhiEg0tsV4Kn4 | 【楽曲コミュ】光景【篠澤広】【学マス】-(720p30).mp4 | song_commu | S1-AV | 光景 song communication |
| 1SefKMkVth430vm0qAh4xzLcK_N0mbRrt | 【楽曲コミュ】コントラスト【篠澤広】【学マス】-(720p30).mp4 | song_commu | S1-AV | コントラスト song communication |
| 1DkdQlnwXXpyg-raVxgn3Hve7IBIhGBpS | 【Campus mode!!】篠澤広 楽曲コミュまとめ【学マス】-(720p30).mp4 | song_commu | S1-AV | Campus mode!! song communication |
| 1vo_bb3APWI46ouyP8gBLDT6IKYtEoKrD | 【サンフェーデッド】篠澤広 楽曲コミュまとめ【学マス】-(720p60).mp4 | song_commu | S1-AV | サンフェーデッド song communication |
| 1bFRSUu8i-L7iU9OWTQa_9HJPEDmf08ul | 【ガラクタロード】篠澤広  楽曲コミュまとめ【学マス】-(720p60).mp4 | song_commu | S1-AV | ガラクタロード song communication / CIDOL 018 |
| 1F9TUHsTmutf8wzxJjCRLwiTXa1CKfEUf | 【楽曲コミュ】ハッピーミルフィーユ（花海佑芽ボイス実装版）【篠澤広】【学マス】-(720p30).mp4 | song_commu | S1-AV | ハッピーミルフィーユ song communication |
| 13-Fh37KmKFvRLhWFaskIJE5royX6XZh1 | 【楽曲コミュ】仮装狂騒曲【篠澤広】【学マス】-(720p30).mp4 | song_commu | S1-AV | 仮装狂騒曲 song communication |
| 1Y5zbtbMqqZw8K12HjP5Up_54Ce3jWjBk | 4K HDR「光景」 (篠澤広 ソロ SSR)【学マス⧸学園アイドルマスタ⧸Gakuen idolm@ster MV】-(720p60).mp4 | 3dmv | S1-AV | 光景 Hiro rendered performance |
| 1BJxsuu7p4m4eUFOgXlstQI9AgWGnyWbC | 【アイマスMV】どんどん上手くなる光景  篠澤 広　学園アイドルマスター　学マス-(720p60).mp4 | derivative_reception | S4-DERIVATIVE | Fan comparative montage: progressively improving 光景 |
| 14mm43MjBvXxqXvEfgpxdgpzO_hYSyvLn | 初星学園 「光景」Official Music Video (HATSUBOSHI GAKUEN - Koukei)-(720p30).mp4 | official_mv | S2-OFFICIAL-AV | 光景 authored official MV |
| 1JbU-ssxlwCzUGTnq4i2JLO-fw3EaPBxR | 4K HDR「コントラスト」 (篠澤広 ソロ2 SSR)【学マス⧸学園アイドルマスタ⧸Gakuen idolm@ster MV】-(720p60).mp4 | 3dmv | S1-AV | コントラスト Hiro rendered performance |
| 11LEGW6hntUwu7GhljqYbqWzcO2lZFwDz | コントラスト-(720p25).mp4 | full_mix_presentation | S2-AV | コントラスト full/static presentation |
| 11Sf_pH-3JhiLcAUT4xLkm8rbzYL84f8E | 4K HDR「サンフェーデッド」 (篠澤広 ソロ3 SSR)【学マス⧸学園アイドルマスタ⧸Gakuen idolm@ster MV】-(720p60).mp4 | 3dmv | S1-AV | サンフェーデッド Hiro rendered performance |
| 14gD5uR2AdNK274Z8Juh6u5pY3pWYpMfF | 初星学園 「サンフェーデッド」Official Music Video (HATSUBOSHI GAKUEN - SUNFADED)-(720p24).mp4 | official_mv | S2-OFFICIAL-AV | サンフェーデッド authored official MV |
| 1NZfazcL67wDoVoFa5nuQp-y3E2-Edzmd | 4K HDR「Campus mode!!」(篠澤広 フェスSSR)【学マス⧸学園アイドルマスタ⧸Gakuen idolm@ster MV】-(720p60).mp4 | 3dmv | S1-AV | Campus mode!! Hiro rendered performance |
| 1zPxR0JyPp4JhLxWS_zfENcC9znXerQIj | 【学マス】篠澤広「初」 3DMV-(592p30).mp4 | 3dmv | S1-AV | 初 Hiro rendered performance |
| 1OXLlFgDZOfdom_Sywd_lF_j-dimUZeqp | 4K HDR「Howling over the World」 (篠澤広 ソロ SSR)【学マス⧸学園アイドルマスタ⧸Gakuen idolm@ster MV】-(720p60).mp4 | 3dmv | S1-AV | Howling over the World Hiro rendered performance |
| 1tdzAna_WcWmo9RzC5lyLnliiyJaoDGpy | 4K HDR「がむしゃらに行こう！」 (篠澤広 SSR)【学マス⧸学園アイドルマスタ⧸Gakuen idolm@ster MV】-(720p60).mp4 | 3dmv | S1-AV | がむしゃらに行こう！ Hiro rendered performance |
| 1P75Wv4Qu1W_R6lmZRs0fGmv4VOxoXcmG | 4K HDR「ミラクルナナウ(ﾟ∀ﾟ)！」 (篠澤広 SSR)【学マス⧸学園アイドルマスタ⧸Gakuen idolm@ster MV】-(720p60).mp4 | 3dmv | S1-AV | ミラクルナナウ(ﾟ∀ﾟ)！ Hiro rendered performance |
| 1oSoTZTGZNYN4Oq3R1Lwym0cZ8jWHtvxe | 初星学園 「コンテンポラリのダンス」Official Music Video (HATSUBOSHI GAKUEN - contemporary dance)-(720p30).mp4 | official_mv | S2-OFFICIAL-AV | コンテンポラリのダンス authored official MV |
| 1K9In8GKh9pP041E6A0zg3hyX-lKdug7G | 4K HDR「ENDLESS DANCE」(篠澤広 SSR)【学マス⧸学園アイドルマスタ⧸Gakuen idolm@ster MV】-(720p60).mp4 | 3dmv | S1-AV | ENDLESS DANCE Hiro rendered performance |
| 1laiDZzcPX6UA-Hz9NHaoAvdc8bX2Q6nW | 標　倉本千奈&篠澤広(ゆめぱしー)ver-(720p30).mp4 | duet_performance | S1-AV | 標 China/Hiro duet rendering |
| 1obrkIYn5VQl-7hkwnbC0Jck6ILDQH7Tv | 4K HDR「ガラクタロード」(篠澤広フェスSSR)【学マス⧸学園アイドルマスタ⧸Gakuen idolm@ster MV】-(720p30).mp4 | 3dmv | S1-AV | ガラクタロード Hiro rendered performance |
| 19ZDDv3IlyKBryQL9U9Xi7akxuW_ZJ5zt | 4K HDR「みちなるひろがる」 (篠澤広・倉本千奈 SSR)【学マス⧸学園アイドルマスタ⧸Gakuen idolm@ster MV】-(720p30).mp4 | duet_3dmv | S1-AV | みちなるひろがる Hiro/China rendered performance |
| 1S15fh_ENDBLtY8IhjdsHo1D4B8YjKp3E | 初星学園 「みちなるひろがる」Official Music Video (HATSUBOSHI GAKUEN - Unknown Unbound)-(720p30).mp4 | official_mv | S2-OFFICIAL-AV | みちなるひろがる authored official MV |
| 1UaOzLCa1P0Yd0Npw86Tj65NFGubgbbhw | 4K HDR「ハッピーミルフィーユ」(篠澤広 バレンタインSSR)【学マス⧸学園アイドルマスタ⧸Gakuen idolm@ster MV】-(720p30).mp4 | 3dmv | S1-AV | ハッピーミルフィーユ Hiro rendered performance |
| 16urNa641Iy6wsq-EWxQaqYgyFX4r1sfM | 4K HDR「仮装狂騒曲」(篠澤広 SSR)【学マス⧸学園アイドルマスタ⧸Gakuen idolm@ster MV】-(720p30).mp4 | 3dmv | S1-AV | 仮装狂騒曲 Hiro rendered performance |
| 1K1pfcfYCj7Xgs1Z5z0bbjwoo3Go7YRiq | 【学マス】篠澤 広 誕生日記念Single「メクルメ」- Game Sizeリリックビデオ CD予約受付中！【アイドルマスター】-(720p30).mp4 | official_lyric_video | S2-OFFICIAL-AV | メクルメ official Game Size lyric video |
| 10pmdSfOxpvp5x_zUh8KwmtgzZ9ALNI5C | メクルメ-(720p25).mp4 | full_mix_presentation | S2-AV | メクルメ full/static presentation |

Open/nonblocking: `みちなるひろがる` song commu.

### Mao analytical artifact crosswalk — 2026-08-17

| artifact role | canonical file | Drive ID |
| --- | --- | --- |
| AV release entrypoint | `00_README_AND_DOCUMENT_MAP.md` | `1tzxszq9GrjJgkdt-vtAk4xuYohe4Q37q` |
| integrated authority | `GKM_MAO_COMPLETE_AUDIOVISUAL_BASELINE.md` | `1P2He-LvbmAL58F1b--_UFO5woC7Z5_2X` |
| dialogue/voice specialist | `GKM_MAO_DIALOGUE_VOICE_ACTING_CLOSE_READING.md` | `10rIzRjSsnPhdN-HR6IK96zui7XNZYbRz` |
| music/MV specialist | `GKM_MAO_MUSIC_MV_AND_PERFORMANCE_CLOSE_READING.md` | `1q6G0kqpnyz2Q53K4BJxrkb5668m9D5zK` |
| evidence/metrics matrix | `GKM_MAO_AV_EVIDENCE_AND_METRICS_MATRIX.md` | `1hgTOuK1Ni1RCIxWErtk6g1mDcmaJH5PU` |
| source manifest | `GKM_PHASE3_MAO_AUDIOVISUAL_SOURCE_MANIFEST.json` | `1WriHnhC73XX6YHBXGZItaEJqQPz01hbi` |
| textual-core revision router | `GKM_CORE_04_ARIMURA_MAO_AV_REVISION_ADDENDUM.md` | `1Fyk7bd2_ZcP2OnPHJtzJxGgZ-o76O952` |
| completion report | `GKM_PHASE3_MAO_AUDIOVISUAL_COMPLETION_REPORT.md` | `1pjY72-gNXylQUw3_lLS3Gys0GJTpf8tg` |
| immutable release | `GAKUEN_IDOLMASTER_PHASE3_MAO_INTEGRATED_AV.zip` | `1Kyr-GuziRjC-zw83nvnMOVaBe16OzW1i` |

## Kuramoto China / 倉本千奈 — completed AV crosswalk (2026-08-21)

| logical object | public/uploader identity | source class | Drive source/home | state |
|---|---|---|---|---|
| Dear 001–010 | `倉本千奈 親愛度1～10` | acted Dear compilation | `VIDEO/06_KURAMOTO_CHINA/01_DEAR_ROUTE` | inspected |
| Dear 011–020 | `倉本千奈 親愛度11～20` | acted Dear compilation | same | inspected |
| Dear 021–027 | `倉本千奈 親愛度21～27 STEP3` | acted Dear compilation | same | inspected |
| Dear 028–037 | `倉本千奈 親愛度28～37 H.I.F.` | acted Dear compilation | same | inspected |
| CIDOL 000 | `Wonder Scale` 楽曲コミュ | acted song communication | `VIDEO/06_KURAMOTO_CHINA/03_SONG_COMMUS` | inspected |
| CIDOL 001 | `日々、発見的ステップ！` 楽曲コミュ | acted song communication | same | inspected |
| CIDOL 009 | `雪解けに` 楽曲コミュ | acted song communication / family-history object | same | inspected |
| CIDOL 007 | `Campus mode!!` 楽曲コミュ | acted song communication | same | inspected |
| CIDOL 014 | `空と約束` 楽曲コミュ | acted song communication | same | inspected |
| CIDOL 016 | ゆめぱしー `みちなるひろがる` 楽曲コミュ | acted duet communication | same | inspected |
| performance/MV corpus | nine rendered performances + two authored official MVs | rendered/authored AV | `VIDEO/06_KURAMOTO_CHINA/04_MV_3DMV_AND_PERFORMANCE` | inspected |

Canonical manifest: `GKM_PHASE3_CHINA_AUDIOVISUAL_SOURCE_MANIFEST.json` — Drive `1Sxn-q5KegPjQMcDmF0xLX2EKsHJYNdhT`.


<!-- LILJA_AV_R1_UPDATE_2026-08-22 -->
## Katsuragi Lilja AV source crosswalk — integrated baseline complete

| layer | canonical source set | status | current route |
|---|---|---|---|
| Dear acting spine | Dear 001–010; 011–020; 021–027; 028–037 | COMPLETE | `VIDEO/05_KATSURAGI_LILJA/01_DEAR_ROUTE/` |
| song communications | `白線`; `Campus mode!!`; `Atmosphere`; `ときめきエモーション`; `ガラクタロード`; `極光`; `桜フォトグラフ` | COMPLETE | `VIDEO/05_KATSURAGI_LILJA/03_SONG_COMMUS/` |
| Lilja performances/MVs | `白線`; `Campus mode!!`; `Atmosphere`; `ガラクタロード`; `極光`; `ENDLESS DANCE`; `Howling over the World`; authored `白線` and `Atmosphere` MVs | COMPLETE | `VIDEO/05_KATSURAGI_LILJA/04_MV_3DMV_AND_PERFORMANCE/` |
| REVERSI shared dyad | `ときめきエモーション` 3DMV + authored official MV | COMPLETE / shared canonical object | Sumika/shared ensemble source home; cross-reference rather than duplicate |
| integrated synthesis | 22 logical AV objects | COMPLETE | `GKM_LILJA_COMPLETE_AUDIOVISUAL_BASELINE.md` |

`桜フォトグラフ` resolves internal `adv_cidol-kllj-3-010_01–03`. The old acquisition request file is superseded.

<!-- RINAMI_AV_R2_UPDATE_2026-08-22 -->
## Himesaki Rinami — final integrated AV R2 crosswalk

| form | human title | textual mapping | current AV status |
| --- | --- | --- | --- |
| Dear STEP1 | `姫崎莉波 親愛度 001–010` | `adv_dear_hrnm_001`–`010` | CLOSED — 1080p30 direct-upload analysis materialization |
| Dear STEP2 / N.I.A. | `姫崎莉波 親愛度 011–020` | `adv_dear_hrnm_011`–`020` | CLOSED — 1080p30 direct-upload analysis materialization |
| Dear STEP3 | `姫崎莉波 親愛度 021–027` | `adv_dear_hrnm_021`–`027` | CLOSED — 720p60 direct-upload R2 materialization; SHA-256 `8a774bb1f2ad3b32b8bc7fe811ed7b56ca61d4c5b569eb99da191bbd0bad2d70` |
| Dear STEP4 / H.I.F. | `姫崎莉波 親愛度 028–037` | `adv_dear_hrnm_028`–`037` | CLOSED — 720p30 direct-upload R2 materialization; SHA-256 `3bedd68001ea277ddd50242da301fff1e1818a54505266dedccd7a340a25c876` |
| foundational solo | `clumsy trick` | CIDOL 000 | CLOSED — commu + 3DMV + official MV |
| second solo | `L.U.V` | CIDOL 001 | CLOSED — commu + 3DMV + full-song presentation |
| STEP3 solo | `36℃ U･B･U` | CIDOL 013 | CLOSED — commu + 3DMV + official MV |
| inherited school song | `Campus mode!!` | CIDOL 007 | CLOSED — commu + 3DMV |
| shared forceful song | `Howling over the World` | CIDOL 012 | CLOSED — commu + 3DMV |
| H.I.F.-era repertoire | `ガラクタロード` | CIDOL 017 | CLOSED — commu + 3DMV |
| peer duo | `SUGAR FLAVOR` / RippleSign | CIDOL 018 | CLOSED — commu + Rinami/Mao 3DMV + official MV |
| supplementary authored MV | `歌声は君いろ` | public title; no commu identity asserted | CLOSED as supplementary MV |
| breadth | `ENDLESS DANCE`, `がむしゃらに行こう！`, `ミラクルナナウ`, `初` | common/seasonal repertoire | CLOSED as range controls |

R2 source note: the high-resolution Dear 021–027 and 028–037 files replace only the physical R1 analysis representatives. Audio identity was verified; route timing, exact-text control, and logical-object count remain unchanged. Current manifest authority is `GKM_PHASE3_RINAMI_AUDIOVISUAL_SOURCE_MANIFEST.json` inside the R2 release.

<!-- RINHA_AV_20260911 -->
## Kaya Rinha distributed target mapping — RINHA-AV-20260911

All 18 planned targets reference one of 12 retained physical compilations in the [source manifest](../05_AUDIOVISUAL_ANALYSIS/KAYA_RINHA/GKM_KAYA_RINHA_SOURCE_MANIFEST_AND_AUDIT.md). The [target map](../05_AUDIOVISUAL_ANALYSIS/KAYA_RINHA/SUPPORTING_DATA/target_map.json) binds unchanged RINHA-AV/RINHA-XW IDs to exact A1 paths and source SHA-256s through the manifest. Caption points confirm scene identity; conservative envelopes are not exact frame cuts or complete word alignments.

Ume11–20 is a new 1080p materialization distinct from historical 720p AV-UME-013; no byte-equivalence or independent-story credit is claimed. EVENT016 is 996×1920 portrait and its embedded chapter labels are shifted; actual main-03 captions govern its locator. Support0097-02 has nine Rinha messages and an independent fan utterance at 174.000s. All listed media were present in the September inventory. Listening and continuous-motion review remained open in that pass. The [later paired Rinha reading](../05_AUDIOVISUAL_ANALYSIS/KAYA_RINHA/GKM_KAYA_RINHA_CARBON_CHARACTER_RECONCILIATION_20261125.md) records the perceptual scopes and separate whole-container hold.


## Source Lock 1.1 — transcript refresh, 2026-11-12

The [Carbon register](../05_AUDIOVISUAL_ANALYSIS/GKM_CARBON_AV_OBSERVATION_PACKET.md#new-and-supplemental-candidates) crosswalks the new D-KOTONE, D-SENA, D-TSUBAME, E027/E028/E030, support, U1 and Kanae targets to exact Japanese A1 locators and acquisition groups. Its Rinha table retains the original IDs, hashes, byte counts and conservative windows for 12 physical recordings. Public leads identify candidate editions. Acquire or recover the exact recordings, match their native dialogue or chapter and version, and verify offsets before cutting or judging a scene.

## Source Lock 1.2 — transcript refresh, 2026-11-15

The following Kanae A1 matches have **AV-C** script authority. ADV timeline positions are from commands. Matching them to a recording and measuring its offsets are separate work. The pending cells preserve the November 15 matching state. For later recorded outcomes and residual questions, see the [current Kanae evidence table](../05_AUDIOVISUAL_ANALYSIS/14_HIWATARI_KANAE/GKM_KANAE_EVIDENCE_AND_INSPECTION.md).

| Target | A1 original and physical line | Script identity | Media match |
| --- | --- | --- | --- |
| AV-HKNE-R88-01 | `adv_dear_hkne_009.txt` L217–219, with title at `adv_dear_hkne_002.txt` L368 | `初` assessment. `sud_music_live_all-001-hkne_true-001`, `tln_live_all-001`, ADV 164.201–212.214 s, clip-in 51.0 s. | pending scene version, asset and exact observed window |
| AV-HKNE-R88-02 | `adv_cidol-hkne-3-000_01.txt` L116, L150; `adv_cidol-hkne-3-000_03.txt` L120 | `メタモルフォーゼ` demo discussion and pre-live cue `sud_bgm_adv_inst-hkne-001`. Part 01 offset 20 s. | pending edition and distinction from a standalone full song |
| AV-HKNE-R88-03 | `adv_dear_hkne_010.txt` L381 | `mov_adv_dear_ed_hkne_001`, ADV start about 313.129 s with commanded duration 165 s. | pending clip identity and playback |
| AV-HKNE-R88-04 | `adv_dear_hkne_004.txt` L373–485; `adv_dear_hkne_005.txt` L272–355 and L389–510; `adv_dear_hkne_008.txt` L504–541 and L613–722 | center mark and stand-in sound check; gift, mirror and self-appraisal; recommitment and sprint | pending complete native scene runs with captions |
| AV-HKNE-R88-05 | `adv_live_hkne_001_start/end-01..04-01.txt`; seven `adv_pstep_001_cmmn_` originals in [delta](../01_CORPUS_AUDIT_AND_SOURCE_LOCK/GKM_SOURCE_DELTA_20261115.tsv) | Paired crowd metadata for 01–03. 04 start has voice commands at L7–8. Seven `cmmn` steps bind Kanae at L2 and use `{voice_asset_id}` placeholders at L12, 10, 12, 14, 13, 14 and 11 in order of the filenames in the delta. *(2026-11-15, GKM-SAA-265, AV-C staging)* `adv_pstep_001_cmmn_before-rest-01-hkne.txt` L1 uses `env_2d_adv_outschool-kcnahouse-out-00-noon`, the same exterior as `before-rest-01-kcna`; `adv_pstep_001_cmmn_after-odekake-01-d-02.txt` L1 ends on `env_3d_adv_toschool-00-00-night`, where the base `after-odekake-01-d` uses `env_2d_adv_dormitory-gate-00-night`. This is consistent with Kanae's live-in service (`adv_dear_hkne_000-01-horizontal.txt` L623). Counterevidence: a rest-day location is not itself a statement of residence, and Produce Series 003 rest steps have no house variants. | pending dispatch and voice asset resolution |

Dear 007 L418 names a China H.I.F. monitor asset in a retrospective scene. The opening joint performance in the same script is separately framed as Kanae's dream. Use the actual assessment commands in Dear 009 to identify the pass performance. See the [AV verification queue](GKM_AUDIOVISUAL_VERIFICATION_QUEUE.md#source-lock-12--transcript-refresh-2026-11-15).

## Recorded Event 016 parts 2 and 5 — 2026-11-25

SRC-0041 binds the registered five-part Event 016 source. A preserves encoded historical picture and audio packets in the attended parent interval 487.5–610.5 s for part 2, and B in 1315.5–1414.5 s for part 5. The same parent serves the already accepted part 3 comparison. Children have separate clocks and payload SHA-256, and no whole-parent listening or full-motion inspection is credited for this follow-up. [Binding and acceptance](../05_AUDIOVISUAL_ANALYSIS/01_HANAMI_SAKI/GKM_EVENT016_HANAMI_SISTERS_PERCEPTUAL_ADJUDICATION_20261125.md).

## Tsubame support-scene scopes — 2026-11-25

The Japanese support scripts join to four exact recorded editions. Original scope is `SRC-0085` 0.200–105.700 s, `SRC-0087` 190.000–311.500 s, `SRC-0090` 260.000–380.550 s and `SRC-0092` 204.500–306.250 s. Ordered encoded audio and picture packet matches support the attended windows. Exact parent frame checks and approximate heard onsets have different precision. The whole-parent hashes establish identity. [Four support-scene adjudications](../05_AUDIOVISUAL_ANALYSIS/13_AMAYA_TSUBAME/GKM_TSUBAME_FOUR_SUPPORT_SCENE_PERCEPTUAL_ADJUDICATION_20261125.md)

## Narrow delivery reviews — 2026-11-25

The registered support ranges of SRC-0088 at 127–222 s and 234–322.65 s join `adv_csprt-3-0082_02` and `adv_csprt-3-0082_03`. SRC-0039 at 1174–1225 s joins `adv_event_001_main-05`. The [paired adjudication](../05_AUDIOVISUAL_ANALYSIS/GKM_CAFE_CINEMA_AND_NICKNAME_PERCEPTUAL_ADJUDICATION_20261125.md) identifies the measured child-to-parent offsets, written cue roles and observed delivery limits.

## Exact playback editions for five support cards — 2026-11-25

These newly reviewed editions witness already admitted Source Lock 1.2 support scripts. Original time is in seconds on the complete titled parent recording. Review occurred within the registered portions, through packet-matched derivatives. The [adjudications](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_FIVE_SUPPORT_PERCEPTUAL_ADJUDICATION_20261125.md) record full parent digests, exact source-to-child clocks, capabilities and unresolved scope.

| Locked script | Retained recording edition | Inspected original interval |
| --- | --- | --- |
| `adv_csprt-2-0018_02` | [6olQr2D94ZA](https://www.youtube.com/watch?v=6olQr2D94ZA), stream selection 137+251 | 80–174.5 s |
| `adv_csprt-2-0011_02` | [fMBRGgIgj1c](https://www.youtube.com/watch?v=fMBRGgIgj1c), stream selection 137+251-1 | 68–136.95 s |
| `adv_csprt-1-0004_01` | [8FpuXBIAx_4](https://www.youtube.com/watch?v=8FpuXBIAx_4), Japanese native episode | 0.15–89 s |
| `adv_csprt-3-0071_03` | [r41O7nY6FvI](https://www.youtube.com/watch?v=r41O7nY6FvI), Japanese native episode | 172–270.5 s |
| `adv_csprt-2-0067_02` | [x6mcJ4AOFDw](https://www.youtube.com/watch?v=x6mcJ4AOFDw), stream selection 299+140 | 113–211.95 s |

## Exact playback editions for four events — 2026-11-25

[Five guarded reviews across four events](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_FOUR_EVENT_PERCEPTUAL_ADJUDICATION_20261125.md) join existing A1 event scripts to Japanese-audio rendered editions. Two windows share the same E003 parent. The media files and playback receipts stay in local custody. Parent hashes, child hashes, offsets and scene limits appear in the linked adjudication.

| Locked script | Original edition | Attended original interval |
| --- | --- | --- |
| `adv_event_002_main-05` | [usIfiHFGTcE](https://www.youtube.com/watch?v=usIfiHFGTcE), 243+251 | 985–1046 s |
| `adv_event_003_main-02` | [zEWk-pQjFOQ](https://www.youtube.com/watch?v=zEWk-pQjFOQ), 243+251 | 585.4–669 s |
| `adv_event_003_main-03` | same E003 edition | 920.5–1034 s |
| `adv_event_004_main-04` | [eOXV4EBQ5Cs](https://www.youtube.com/watch?v=eOXV4EBQ5Cs), 137+251-1 | 733.5–931 s |
| `adv_event_008_main-02` | [Wv7SjawFhvc](https://www.youtube.com/watch?v=Wv7SjawFhvc), 399+251-1 | 246.2–404.6 s |

## Exact playback editions for the sports day and Hiroshima — 2026-11-25

The [ten-window edition table](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_SPORTS_DAY_AND_HIROSHIMA_PERCEPTUAL_ADJUDICATION_20261125.md) binds the full `KRs6HqaQdkg` sports-day and `XEmmMRaYPdI` Hiroshima recordings to five Japanese ADV chapters and ten attended extracts. W08’s three reviewers used the original-tail MKV derivative with exact audio endpoint. Its picture/container endpoints are distinct. Same-show context in another part supplies no coverage extension.

## 2026-11-25 guarded Event 022 and 024 receipt

The Event 022 parent edition is `0GYf2Vyyr-Q` and the Event 024 parent edition is `aS6q0UHUt_0`. The exact four child hashes, guard and parent intervals are recorded in the cited review. The native parent files were unopened by the three listeners per cut. Parent frames and mixed numerical signal were checked within receiving scope. The vocal language was reported by the listeners, independently of parent tags. A separate publisher game-size Rinami mix serves as a backing reference for the `ENDLESS DANCE` instrumental quotation. It supplies no character appearance or singer attribution in the event. Retain `SRC-0387` as the distinct publisher trio audio and authored picture edition with an older paired exact receipt. Keep renderer-only and solo editions distinct.

[Guarded Event 022 and 024 adjudication](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_MAO_KOTONE_AND_SHIBUYA_PERCEPTUAL_ADJUDICATION_20261125.md)

## Guarded Event 023 — 2026-11-25

Retained Japanese parent video `0Ir39nG7XgI` supplies four exact scene witnesses at revision 88. Parent ranges are A part 03 [442.5, 649), B part 04 [653, 877), C part 05 [881.5, 1097), and D part 01 [10, 180). The native observers received distinct packet-bound children, with picture and audio clocks accounted separately. The report records the parent and child digests, attended intervals and separate control samples. [Guarded Event 023 adjudication](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_EVENT_023_PRIVATE_PERFORMANCE_PERCEPTUAL_ADJUDICATION_20261125.md)

## Guarded care, chosen company and a summer photograph — 2026-11-25

The retained `0GYf2Vyyr-Q` parent provides five separately guarded windows in Event 022 parts 01 and 05. The `zEWk-pQjFOQ` parent supplies a distinct Event 003-05 guard. Both have named earlier nonoverlapping chapter reviews. The adjudication records exact parent-child digests, guarded clocks and actual modes of inspection. [Guarded care and summer adjudication](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_MAO_CARE_AND_LAST_SUMMER_PERCEPTUAL_ADJUDICATION_20261125.md)

## Guarded comparisons of the Hanami sisters — 2026-11-25

Event 026 parts 04 and 05 are distinct guards of the exact `8Nh2Uxg0XUI` edition. Support `adv_csprt-3-0052_01` is the substantive dialogue scope in the `LfFlLuVdqz4` guard. The opening of the following chapter retains a separate locator. The adjudication identifies half-open parent ranges and exact take hashes. [Guarded Event 026 and support comparison](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_HANAMI_SISTERS_EVENT_026_AND_SUPPORT_PERCEPTUAL_ADJUDICATION_20261125.md)

## Guarded council succession recording — Event 025

Retained Japanese parent 6OOnsdReyTM. The received answer scopes are China Q562, Tsubame Q562, China Q563. The case binds separate A1 cue, original parent and guarded child clocks. It reports independently observed mixed audio and sampled picture with explicit upper limits. [Guarded Event 025 adjudication](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_EVENT_025_COUNCIL_SUCCESSION_PERCEPTUAL_ADJUDICATION_20261125.md)

## Guarded Event 005 and 024 recording reuse — 2026-11-26

The Japanese Event 005 parent is NqK-qO4WvSo. Event 024 parts 02, 04 and 05 use separate guards of the same retained aS6q0UHUt_0 edition. The scoped accepted answers are Hanami Saki P0 Q472, Juo Sena P0 Q472, Hanami Ume P0 Q473, Juo Sena P0 Q473, Hanami Ume P1 Q576, Hataya Misuzu P1 Q576. Other individual requests and readiness requirements retain their own dispositions. [Guarded Event 005 and 024 adjudication](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_EVENT_005_RECRUITMENT_AND_024_COUNCIL_PLANNING_PERCEPTUAL_ADJUDICATION_20261126.md)

## Guarded Event 012 recording — 2026-11-26

The retained Japanese original Jzu7bW8VXvA supplies six distinct windows across parts 02, 03 and 05. The frame and audio guard quantities stay separate. The received person scopes are Hanami Saki P0 Q499, Hanami Saki P0 Q500, Katsuragi Lilja P0 Q499, Katsuragi Lilja P0 Q502, Shiun Sumika P0 Q500, Shiun Sumika P0 Q502. Part 04 was outside the six-window intake. Manifest 43 later received P1 Q501 once each for Katsuragi Lilja and Shiun Sumika. The two part-04 guards RC and RD use the same retained original. [Guarded Event 012 part 04](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_EVENT_012_COACHING_AND_RECIPROCAL_SUPPORT_PERCEPTUAL_ADJUDICATION_20261126.md#event-012-part-04--q501). [Guarded Event 012 adjudication](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_EVENT_012_COACHING_AND_RECIPROCAL_SUPPORT_PERCEPTUAL_ADJUDICATION_20261126.md)

## Hiro and Rinami’s recorded Event 010 and support evidence

The retained Event 010 game capture XW1e6pWd_TU supplies distinct part 04 [805.00, 997.65) and part 05 [1204.55, 1331.15) parent bounds. The separate support upload k7YRmB0RNKU supplies [0.45, 63.20) for 1-0005 part 01. These clocks belong to their named recorded editions. [Edition and recorded guards](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_HIRO_RINAMI_COLLABORATION_AND_ADVICE_PERCEPTUAL_ADJUDICATION_20261126.md).

## Recorded moon-viewing and its remembered quarrel

The Japanese recording T-OtHXvvl68 binds support story 3-0033 part 01 to [0.200, 97.900) and part 02 to [98.200, 202.983) in original seconds. The source and child clocks retain distinct audio and picture qualifications. Part 03 begins outside these guards. [Guarded moon-viewing adjudication](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_TEMARI_MISUZU_MOON_VIEWING_PERCEPTUAL_ADJUDICATION_20261126.md).

## Ume’s proposals, relationship labels and terms of approach

The original Japanese IDs kxKzSCJs6wA, YreLQRvK_zU and o9FocPc2k_k respectively bind Event 006 part 03, support 2-0047 part 02 and support 2-0000 part 01. Each comparison has separate child and original guards. Where decoded audio ends before encoded duration, retain both clocks. [Guarded Ume adjudication](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_UME_INITIATIVE_RELATIONSHIP_AND_BOUNDARIES_PERCEPTUAL_ADJUDICATION_20261126.md).

## Five guarded SyngUp support scenes

The five guards use their registered original Japanese uploads, with 0076 parts 01 and 02 and 0021 parts 02 and 03 each divided at their separate source and recording boundaries. The exact half-open original and child clocks, hashes and excluded scenes are preserved in the adjudication. [Guarded SyngUp adjudication](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_SYNGUP_FIVE_SUPPORT_PERCEPTUAL_ADJUDICATION_20261126.md).

## Events 017 and 018 recording follow-up — 2026-11-30

Event 017 uses its original Japanese game upload for three parts. Event 018 uses its distinct Japanese game upload for three parts. Ten half-open guards constrain the exact answers. Two separated Event 017 gaps, excluded start/end turns and the Q530 reserve retain their own scopes. [Scoped recording adjudication](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_EVENT017_EVENT018_PERCEPTUAL_ADJUDICATION_20261126.md#recording-and-script-location)

## Seven Saki source-to-recording joins — 2026-12-02

| Saki question | Original Japanese recording | Matched source |
| --- | --- | --- |
| Q536 | [kbofu6jdDuQ](https://www.youtube.com/watch?v=kbofu6jdDuQ) | adv_event_019_main-03 |
| Q593 | [-4JfMfopHbw](https://www.youtube.com/watch?v=-4JfMfopHbw) | adv_csprt-1-0001_02 |
| Q649 | [fQKBYA6CGb4](https://www.youtube.com/watch?v=fQKBYA6CGb4) | adv_csprt-2-0041_02 |
| Q793 | [ryp2tIz0iow](https://www.youtube.com/watch?v=ryp2tIz0iow) | adv_csprt-3-0089_03 |
| Q492 | [dgarz9sHAd0](https://www.youtube.com/watch?v=dgarz9sHAd0) | adv_event_009_main-05 |
| Q580 | [8Nh2Uxg0XUI](https://www.youtube.com/watch?v=8Nh2Uxg0XUI) | adv_event_026_main-03 |
| Q718 | [v6UzRQbjWHA](https://www.youtube.com/watch?v=v6UzRQbjWHA) | adv_csprt-3-0000_02 |

[Original and child guards](../05_AUDIOVISUAL_ANALYSIS/01_HANAMI_SAKI/GKM_PHASE7_SAKI_SEVEN_RECORDED_SCOPES_ADJUDICATION_20261130.md#recorded-windows). R04 distinguishes receiver panel anchors from the picture packet interval. The Q718 upload places Part 02 before Part 01, which lies outside the guard.

## Rinami Q515 source and recording — 2026-12-02

The Japanese original SpTFR02Ew64 carries parent guard [273.700, 345.600). The picture packets map the attended child [10.534, 82.432) to [273.701, 345.599) on the original clock, while sound retains its separately verified packet alignment. Source Lock 1.2 revision 88 Event 013 main-01 supplies the assigned dialogue and voices at L470–616, with fade at L624. The pre-guard collective L462 and present-day L623 receive no perceptual credit. [Exact edition and inspection accounting](../05_AUDIOVISUAL_ANALYSIS/08_HIMESAKI_RINAMI/GKM_RINAMI_EVENT013_CLASSROOM_PERCEPTUAL_ADJUDICATION_20261202.md#recording-and-inspection-scope)

## Shuka’s two Sena-ending source joins — 2026-12-02

SRC-0026, Sena Dear 028–037, public recording jcGJEob4Was, has SHA-256 21073da5e0c7ca1d2ee3198a61356c751297002cd8ea3f3900421f5af51bfae5, 652,245,802 bytes and duration 4,608.401 s. A joins original [4491.000, 4515.000) to child [4.017, 28.017), shift 4486.983 s. B joins original [4575.000, 4584.000) to child [5.435, 14.435), shift 4569.565 s. The four own turns join revision-88 Sena037-01 L15–21 and L99–112. The minute between guards remains excluded. SRC-0016 is a separate Misuzu compilation and cannot be substituted for her unverified welcome. [Full identity and scope record](../07_DEFINITIVE_CHARACTER_MONOGRAPHS/GKM_MURASAME_SHUKA_SOURCE_AND_SCOPE.md#s8)

## Amaya Tsubame — exact guarded joins, 2026-12-03

The eleven guarded observations from cumulative manifests 25, 28, 32 and 34 use parent and child SHA-256 identities and the pinned Japanese objects at Source Lock 1.2 rev 88. The search/recording edition IDs, matched packet counts and stream-specific rational shifts are in the [guarded recording index](../05_AUDIOVISUAL_ANALYSIS/13_AMAYA_TSUBAME/GKM_TSUBAME_GUARDED_RECORDING_INDEX_20261203.json). The two retained local media editions for Q694 and Q806 carry no asserted provider equivalence. Q798’s two interview guards share a captured parent but have separate subjects. Nominal parent ranges can differ from exact audio and video transforms. Subtitle and heard-edge limits belong to their own clocks. [Guarded Tsubame adjudication](../05_AUDIOVISUAL_ANALYSIS/13_AMAYA_TSUBAME/GKM_TSUBAME_GUARDED_DIALOGUE_AND_SONIC_SCOPE_20261203.md)

## Three guarded support editions for China, Rinami, Sena and Hiro — 2026-12-03

Three distinct original Japanese game recordings bind to three already admitted Source Lock 1.2 revision 88 scripts and five received person scopes. Original exclusion bounds, attended child bounds and actual stream projections have separate clocks. Durations, complete parent and child hashes, packet-matching rational offsets and frame anchors are in the [source and observation index](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_MANIFEST41_SOURCE_AND_OBSERVATION_INDEX_20261203.json). [Guarded adjudication](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_CHINA_RINAMI_SENA_HIRO_THREE_SUPPORT_ADJUDICATION_20261203.md)

| Guard | Pinned source and own-person scope | Original edition | Nominal original / attended child, half-open seconds |
| --- | --- | --- | --- |
| A | [adv_csprt-2-0029_02](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-2-0029_02.txt), China Q645 | [L3iNJ_5trPU](https://www.youtube.com/watch?v=L3iNJ_5trPU), retained 360p30 game capture | [113.500, 196.500) / [5.501, 88.499) |
| B | [adv_csprt-3-0006_03](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-3-0006_03.txt), China Q708 and Rinami Q708 | [ATtqCFObN-A](https://www.youtube.com/watch?v=ATtqCFObN-A), retained 360p30 game capture | [205.600, 304.200) / [7.601, 106.199) |
| C | [adv_csprt-3-0066_03](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-3-0066_03.txt), Sena Q765 and Hiro Q765 | [4AJf773uU4Y](https://www.youtube.com/watch?v=4AJf773uU4Y), retained 360p30 game capture | [214.400, 320.100) / [9.334, 115.032) |

In B the last in-cap picture is unfaded at original 304.167 s. The fade at 304.367 s and desk artwork at 304.600 s are outside the guard. In C the retained native Japanese words govern the audio identity despite the parent audio stream’s English tag. Hiro’s closing words are intelligible, with exact final vocal release open at the child cap.

## Fujita Kotone’s guarded original and child editions — 2026-12-03

Ten matched guard records carry nine new Kotone answers. D already appears in Tsubame’s public evidence and supplies a newly filed Kotone person scope. F03, F04 and R04 remain already filed comparison guards. The other nine guard records add nine unique windows. The source commit, full parent and child hashes, native observation identifiers, cue matches and stream-specific limits are bound in the accompanying index. [Exact recording and observation index](../05_AUDIOVISUAL_ANALYSIS/03_FUJITA_KOTONE/GKM_KOTONE_GUARDED_RECORDING_INDEX_20261203.json) · [Kotone guarded adjudication](../05_AUDIOVISUAL_ANALYSIS/03_FUJITA_KOTONE/GKM_KOTONE_GUARDED_DIALOGUE_AND_SONIC_SCOPE_20261203.md)

| Guard | Pinned script and own-person scope | Original edition | Nominal original / attended child, half-open seconds | Guard count change |
| --- | --- | --- | --- | --- |
| D | [adv_csprt-2-0079_02](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-2-0079_02.txt), Fujita Kotone P0 Q683 | [b-ExNeF5KGE](https://www.youtube.com/watch?v=b-ExNeF5KGE) | [99.400, 205.340) / [5.583, 111.523) | 0, already filed for Tsubame |
| K02 | [adv_csprt-2-0015_02](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-2-0015_02.txt), Fujita Kotone P0 Q619 | [L4H3WtfYUHk](https://www.youtube.com/watch?v=L4H3WtfYUHk) | [66.200, 141.400) / [4.633, 79.833) | 1 |
| K04 | [adv_csprt-2-0058_01](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-2-0058_01.txt), Fujita Kotone P0 Q676 | [PAgKJJ9XMjk](https://www.youtube.com/watch?v=PAgKJJ9XMjk) | [0.200, 121.060) / [0.233, 121.093) | 1 |
| K05 | [adv_csprt-3-0014_03](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-3-0014_03.txt), Fujita Kotone P0 Q712 | [OPHyCBhHQvQ](https://www.youtube.com/watch?v=OPHyCBhHQvQ) | [185.150, 270.120) / [6.134, 91.104) | 1 |
| F01 | [adv_event_009_main-04](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_009_main-04.txt), Fujita Kotone P1 Q491 (one part across F01/F02) | [dgarz9sHAd0](https://www.youtube.com/watch?v=dgarz9sHAd0) | [972.000, 1048.700) / [9.533, 86.233) | 1 |
| F02 | [adv_event_009_main-04](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_009_main-04.txt), Fujita Kotone P1 Q491 (one part across F01/F02) | [dgarz9sHAd0](https://www.youtube.com/watch?v=dgarz9sHAd0) | [1050.700, 1184.700) / [5.733, 139.733) | 1 |
| R01 | [adv_event_008_main-04](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_008_main-04.txt), Fujita Kotone P1 Q490 | [Wv7SjawFhvc](https://www.youtube.com/watch?v=Wv7SjawFhvc) | [920.000, 1068.400) / [7.967, 156.367) | 1 |
| R02 | [adv_event_008_main-05](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_008_main-05.txt), Fujita Kotone P1 Q490 | [Wv7SjawFhvc](https://www.youtube.com/watch?v=Wv7SjawFhvc) | [1214.000, 1302.100) / [7.967, 96.067) | 1 |
| R03 | [adv_event_026_main-02](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_026_main-02.txt), Fujita Kotone P1 Q579 | [8Nh2Uxg0XUI](https://www.youtube.com/watch?v=8Nh2Uxg0XUI) | [294.000, 418.000) / [6.486, 130.483) | 1 |
| B661 | [adv_csprt-2-0050_01](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-2-0050_01.txt), Fujita Kotone P1 Q661 | [htxt9yUSSY8](https://www.youtube.com/watch?v=htxt9yUSSY8) | video [110.800, 221.165) / [8.800, 119.165) | 1 |

In B661 the original audio projects to [110.800521542, 221.166519274) seconds. The video uses the separate limits in the table. The voice, picture, sound effects and score retain their own observation limits. Shared provider identifiers across event parts do not merge disjoint guards.

## Guarded source routes for Mao, Lilja and Sumika — 2026-12-03

The seventeen guard records include thirteen new windows and four reused Event 009 guards. These recordings support nineteen newly filed person-part answers. The historical SRC-0241 480p guard supplies a new registered Dear 022 excerpt. The lower-resolution edition is excluded. The earlier releases retain their own parent-source accounting. [Mao recording index](../05_AUDIOVISUAL_ANALYSIS/04_ARIMURA_MAO/GKM_MAO_GUARDED_RECORDING_INDEX_20261203.json) · [Lilja recording index](../05_AUDIOVISUAL_ANALYSIS/05_KATSURAGI_LILJA/GKM_LILJA_GUARDED_RECORDING_INDEX_20261203.json) · [Sumika recording index](../05_AUDIOVISUAL_ANALYSIS/09_SHIUN_SUMIKA/GKM_SUMIKA_GUARDED_RECORDING_INDEX_20261203.json).

| Guard | Pinned script and own-person scope | Edition | Original / attended child, half-open seconds | New windows |
| --- | --- | --- | --- | --- |
| 26/H07 | [adv_event_011_main-04](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_011_main-04.txt), Mao P0 Q497 | [3P0x3La8i2c](https://www.youtube.com/watch?v=3P0x3La8i2c) | [733.500, 804.000) / [8.059, 78.559) | 1 |
| 26/H08 | [adv_event_011_main-04](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_011_main-04.txt), Mao P0 Q497 | [3P0x3La8i2c](https://www.youtube.com/watch?v=3P0x3La8i2c) | [969.000, 1107.000) / [6.923, 144.923) | 1 |
| 26/H09 | [adv_event_011_main-05](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_011_main-05.txt), Mao P1 Q498 | [3P0x3La8i2c](https://www.youtube.com/watch?v=3P0x3La8i2c) | [1192.000, 1299.000) / [4.831, 111.831) | 1 |
| 26/H10 | [adv_event_020_main-02](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_020_main-02.txt), Lilja P0 Q538, Sumika P0 Q538 | [wKCUqAjZKtQ](https://www.youtube.com/watch?v=wKCUqAjZKtQ) | [438.000, 578.000) / [5.017, 145.017) | 1 |
| 26/H11 | [adv_event_020_main-05](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_020_main-05.txt), Lilja P0 Q540, Sumika P0 Q540 | [wKCUqAjZKtQ](https://www.youtube.com/watch?v=wKCUqAjZKtQ) | [1380.000, 1527.400) / [10.017, 157.417) | 1 |
| 30/A | [adv_csprt-2-0027_01](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-2-0027_01.txt), Mao P0 Q644 | [3yGZx4MEMxg](https://www.youtube.com/watch?v=3yGZx4MEMxg) | [0.161, 82.866) / [0.194, 82.899) | 1 |
| 30/B | [adv_csprt-2-0075_02](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-2-0075_02.txt), Mao P0 Q681 | [xyuvoN9GATM](https://www.youtube.com/watch?v=xyuvoN9GATM) | [94.250, 193.798) / [4.250, 103.798) | 1 |
| 30/C | [adv_csprt-1-0003_01](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-1-0003_01.txt), Mao P1 Q600 | [tRqZ5x6qx4s](https://www.youtube.com/watch?v=tRqZ5x6qx4s) | [2.751, 93.032) / [2.784, 93.065) | 1 |
| 30/D | [adv_dear_amao_022](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_dear_amao_022.txt), Mao historical Dear 022, outside numbered answers | SRC-0241, retained 480p | [607.100289062, 716.399289062) / [7.654, 116.953) | 1 |
| 31/F01 | [adv_event_009_main-04](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_009_main-04.txt), Lilja P1 Q491 (one answer across both guards) | [dgarz9sHAd0](https://www.youtube.com/watch?v=dgarz9sHAd0) | [972.000, 1048.700) / [9.533, 86.233) | 0 |
| 31/F02 | [adv_event_009_main-04](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_009_main-04.txt), Lilja P1 Q491 (one answer across both guards) | [dgarz9sHAd0](https://www.youtube.com/watch?v=dgarz9sHAd0) | [1050.700, 1184.700) / [5.733, 139.733) | 0 |
| 31/F03 | [adv_event_009_main-05](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_009_main-05.txt), Lilja P1 Q492 (F04 also contributes Lilja’s Q492 answer) | [dgarz9sHAd0](https://www.youtube.com/watch?v=dgarz9sHAd0) | [1224.300, 1286.667) / [7.200, 69.567) | 0 |
| 31/F04 | [adv_event_009_main-05](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_009_main-05.txt), Lilja P1 Q492, Sumika P1 Q492 | [dgarz9sHAd0](https://www.youtube.com/watch?v=dgarz9sHAd0) | [1287.900, 1402.067) / [6.433, 120.600) | 0 |
| 42/M01 | [adv_csprt-2-0033_02](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-2-0033_02.txt), Mao P0 Q646, Sumika P0 Q646 | [AjN19DYWyT4](https://www.youtube.com/watch?v=AjN19DYWyT4) | [98.800, 165.400) / [8.800, 75.398) | 1 |
| 42/M02 | [adv_csprt-2-0036_02](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-2-0036_02.txt), Lilja P0 Q647, Sumika P0 Q647 | [xH3_mbVGIX0](https://www.youtube.com/watch?v=xH3_mbVGIX0) | [119.550, 241.330) / [5.551, 127.329) | 1 |
| 42/M03 | [adv_csprt-3-0055_03](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-3-0055_03.txt), Lilja P0 Q761, Sumika P0 Q761 | [v_OOAbVb3M4](https://www.youtube.com/watch?v=v_OOAbVb3M4) | [111.550, 223.200) / [9.550, 121.197) | 1 |
| 35/J01 | [adv_event_004_main-04](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_004_main-04.txt), Sumika P0 Q470 | [eOXV4EBQ5Cs](https://www.youtube.com/watch?v=eOXV4EBQ5Cs) | [714.200, 733.300) / [6.200, 25.300) | 1 |

The normalized original and child caps do not certify continuity between windows. H07 and H08 leave Temari’s L419 outside the attended material. H09 starts within Temari’s L140 and ends after the heard opening of Mao’s L338. J01 ends at 733.300 s original. The earlier filed rematch starts at 733.500 s original. Sampling and qualitative hearing retain their respective limits. [Mao](../05_AUDIOVISUAL_ANALYSIS/04_ARIMURA_MAO/GKM_MAO_GUARDED_DIALOGUE_AND_SONIC_SCOPE_20261203.md) · [Lilja](../05_AUDIOVISUAL_ANALYSIS/05_KATSURAGI_LILJA/GKM_LILJA_GUARDED_DIALOGUE_AND_SONIC_SCOPE_20261203.md) · [Sumika](../05_AUDIOVISUAL_ANALYSIS/09_SHIUN_SUMIKA/GKM_SUMIKA_GUARDED_DIALOGUE_AND_SONIC_SCOPE_20261203.md).

## China’s exact new public source and clock joins — 2026-12-03

| Guard | Pinned part | Edition | Parent / child half-open seconds |
| --- | --- | --- | --- |
| 26/H01 | `adv_event_007_main-03` | [q7vJGR6y1eA](https://www.youtube.com/watch?v=q7vJGR6y1eA) · 299+251 | [686.0, 826.94) / [4.95, 145.89) |
| 26/H02 | `adv_event_007_main-04` | [q7vJGR6y1eA](https://www.youtube.com/watch?v=q7vJGR6y1eA) · 299+251 | [984.0, 1096.7) / [6.417, 119.117) |
| 26/H03 | `adv_event_007_main-05` | [q7vJGR6y1eA](https://www.youtube.com/watch?v=q7vJGR6y1eA) · 299+251 | [1097.5, 1143.0) / [4.417, 49.917) |
| 26/H04 | `adv_event_007_main-05` | [q7vJGR6y1eA](https://www.youtube.com/watch?v=q7vJGR6y1eA) · 299+251 | [1178.0, 1347.0) / [7.25, 176.25) |
| 26/H05 | `adv_event_007_main-05` | [q7vJGR6y1eA](https://www.youtube.com/watch?v=q7vJGR6y1eA) · 299+251 | [1352.0, 1422.6) / [5.917, 76.517) |
| 26/H08 | `adv_event_011_main-04` | [3P0x3La8i2c](https://www.youtube.com/watch?v=3P0x3La8i2c) · 299+251 | [969.0, 1107.0) / [6.923, 144.923) |
| 37/A | `adv_csprt-2-0068_01` | [qq4HwabOWLs](https://www.youtube.com/watch?v=qq4HwabOWLs) · 135+140 | [0.15, 82.7) / [0.184, 82.732) |
| 37/B | `adv_csprt-3-0088_03` | [SMpB6riQzGM](https://www.youtube.com/watch?v=SMpB6riQzGM) · 135+140 | [187.4, 289.4) / [5.434, 107.432) |
| 43/RA | `adv_event_002_main-01` | [usIfiHFGTcE](https://www.youtube.com/watch?v=usIfiHFGTcE) · 243+251 | [32.667, 204.68) / [10.645, 182.658) |
| 45/CX1 | `adv_event_025_main-03` | [6OOnsdReyTM](https://www.youtube.com/watch?v=6OOnsdReyTM) · 136+251 | [728.4, 831.35) / [8.433, 111.383) |
| 45/CX2 | `adv_event_025_main-04` | [6OOnsdReyTM](https://www.youtube.com/watch?v=6OOnsdReyTM) · 136+251 | [1098.6, 1207.22) / [6.633, 115.253) |
| 45/CX3 | `adv_csprt-3-0075_02` | [DVlEHNxsRAw](https://www.youtube.com/watch?v=DVlEHNxsRAw) · 247+251-1 | [142.25, 223.7) / [10.217, 91.667) |

H08 is the existing edition and clock. It receives a China scope without a new physical credit. Other caps are interpreted with authored timing and sampled pictures as separate witnesses. [Exact guarded evidence](../05_AUDIOVISUAL_ANALYSIS/06_KURAMOTO_CHINA/GKM_CHINA_GUARDED_DIALOGUE_AND_SONIC_SCOPE_20261203.md) · [Recording, guard and source keys](../05_AUDIOVISUAL_ANALYSIS/06_KURAMOTO_CHINA/GKM_CHINA_GUARDED_RECORDING_INDEX_20261203.json)

## Hiro’s five new and three reused physical guards — 2026-12-03

The eight joins use Source Lock 1.2 revision 88. Parent request, native video shift and packet ranges retain their own clocks.

| Hiro part | Exact recording and scope | Requested parent / retained child (s) | Public guard delta |
| --- | --- | --- | --- |
| P1 Q466, [adv_event_002_main-01](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_002_main-01.txt) · 43/RA | 1年2組のアイドルたち · [usIfiHFGTcE](https://www.youtube.com/watch?v=usIfiHFGTcE), 243+251 Japanese | [32.667, 204.680) / [10.645, 182.658) | Existing China guard |
| P0 Q679, [adv_csprt-2-0068_01](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-2-0068_01.txt) · 37/A | 仲良しの証 · [qq4HwabOWLs](https://www.youtube.com/watch?v=qq4HwabOWLs), 135+140 Japanese | [0.150, 82.700) / [0.184, 82.732) | Existing China guard |
| P0 Q792, [adv_csprt-3-0088_03](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-3-0088_03.txt) · 37/B | 思い出の宝箱だ、ね · [SMpB6riQzGM](https://www.youtube.com/watch?v=SMpB6riQzGM), 135+140 Japanese | [187.400, 289.400) / [5.434, 107.432) | Existing China guard |
| P0 Q621, [adv_csprt-2-0021_01](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-2-0021_01.txt) · 37/C | 第五種接近遭遇 · [1fYeebxeTkg](https://www.youtube.com/watch?v=1fYeebxeTkg), 135+140 Japanese | [0.150, 54.600) / [0.184, 54.632) | One new guard |
| P0 Q737, [adv_csprt-3-0050_03](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-3-0050_03.txt) · 46/A | あなたたちのことが好き · [eEVQ0nB4Jkw](https://www.youtube.com/watch?v=eEVQ0nB4Jkw), 134+140 Japanese | [199.250, 299.065) / [6.751, 106.564) | One new guard |
| P1 Q484, [adv_event_006_main-04](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_event_006_main-04.txt) · 48/A | 初星温泉～木枯らしに散る～ 第4話 · [kxKzSCJs6wA](https://www.youtube.com/watch?v=kxKzSCJs6wA), 137+251-1 Japanese | [864.750, 963.950) / [6.750, 105.950) | One new guard |
| P1 Q722, [adv_csprt-3-0010_01](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-3-0010_01.txt) · 48/B | 可愛いと可愛いで可愛い！ · お部屋訪問ー千奈の部屋ー · [f6LSf6cW0GM](https://www.youtube.com/watch?v=f6LSf6cW0GM), 136+140 Japanese | [0.250, 84.700) / [0.284, 84.732) | One new guard |
| P1 Q724, [adv_csprt-3-0016_02](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-3-0016_02.txt) · 48/C | 1人たりとも欠ける事なく · よくわからない同士 · [1LUofvcyGy4](https://www.youtube.com/watch?v=1LUofvcyGy4), 136+140-1 Japanese | [70.000, 147.600) / [10.001, 87.599) | One new guard |

Q483’s Event 006 part 03 remains public at [684, 754) s on the same parent as Q484. Q722 and Q737 have different parts and retained audio. Selected Japanese audio in 48/A overrides the parent `eng` tag, and 48/C excludes English 140-0. [Edition joins and scoped dispositions](../05_AUDIOVISUAL_ANALYSIS/07_SHINOSAWA_HIRO/GKM_HIRO_GUARDED_RECORDING_INDEX_20261203.json) · [AV limits](../05_AUDIOVISUAL_ANALYSIS/07_SHINOSAWA_HIRO/GKM_HIRO_GUARDED_DIALOGUE_AND_SONIC_SCOPE_20261203.md)

## Event 008 part 03 · RB on the retained Animate edition — 2026-12-03

| Guard | Person-part | Original and playback intervals |
| --- | --- | --- |
| 43/RB | Tsukimura Temari P1 Q489, `adv_event_008_main-03` | Wv7SjawFhvc, Japanese 399+251-1. Parent [690.550, 793.132) s. Child [4.317, 106.899) s. |

The shared parent already carries the part 02 fan encounter and the two separate Kotone Q490 guards in parts 04 and 05. Their disjoint intervals and credits retain their own records. [Temari’s guarded Q489 answer](../05_AUDIOVISUAL_ANALYSIS/02_TSUKIMURA_TEMARI/GKM_TEMARI_GUARDED_DIALOGUE_AND_SONIC_SCOPE_20261203.md#q489-temaris-reading-of-the-viral-clips) · [Exact recording index](../05_AUDIOVISUAL_ANALYSIS/02_TSUKIMURA_TEMARI/GKM_TEMARI_GUARDED_RECORDING_INDEX_20261203.json)

## Manifest 49 exact support sources — 2026-12-03

| Guard | Exact Japanese part and own scope | Selected original | Child cap and parent clock |
| --- | --- | --- | --- |
| 49/A | [adv_csprt-2-0025_02](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-2-0025_02.txt) · Juo Sena Q622 | [lev501YbANY](https://www.youtube.com/watch?v=lev501YbANY), Japanese 134+140 | child [0.534, 85.382) s. Parent video [501/1000, 85349/1000) s, audio [7883/15750, 9409783/110250) s |
| 49/B | [adv_csprt-2-0071_02](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-2-0071_02.txt) · Juo Sena Q680 | [PxhXnEvaAVw](https://www.youtube.com/watch?v=PxhXnEvaAVw), Japanese 134+140-1 | child [6.900, 92.998) s. Parent video [969/10, 91499/500) s, audio [203491/2100, 10087846/55125) s |
| 49/C | [adv_csprt-3-0024_03](https://github.com/DreamGallery/Campus-adv-txts/blob/f8ff5ef7b243f2f7e3b2723def31072874539ca9/Resource/adv_csprt-3-0024_03.txt) · Juo Sena Q715, Himesaki Rinami Q715 | [CgvRGd7_-N4](https://www.youtube.com/watch?v=CgvRGd7_-N4), Japanese 134+140 | child [6.300, 92.648) s. Parent video [1923/10, 34831/125) s, audio [8480453/44100, 61442219/220500) s |

All intervals are half-open. C is one physical guard with two own rows. B’s selected SR Japanese edition ends before the art dissolve and stays separate from the SSR Q768 arcade. [Exact object hashes and clause dispositions](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_MANIFEST49_GUARD_AND_OBSERVATION_INDEX_20261203.json) · [Received support interpretation](../05_AUDIOVISUAL_ANALYSIS/GKM_PHASE7_MANIFEST49_SUPPORT_PERCEPTUAL_ADJUDICATION_20261203.md)

## Temari and Misuzu guarded write-through — 2026-12-05

The eighteen guard identities below support nineteen separately received own-person answers, with ten new public physical filings and eight public reuses. U01/U03/U04 each support Temari and Misuzu; H03–H05 jointly support one Temari Q487 person-part. Every interval is half-open. The character indexes give provider/format, pinned script object and bytes, audio-specific parent bounds where distinct, the full unchanged native/receiver clause register. The nominal H02 [984,1097) bound is superseded by [984,1096.700), M29 B’s child 82.579 upper by 82.566, and TT2’s nominal parent chapter division90.000 by the adopted90.180. Q706’s retained format is137+251. Provider language and a wrapper tag are separate metadata.

| Guard / source | Parent video [s) | Child [s) | Original / child SHA-256 | Physical filing |
| --- | --- | --- | --- | --- |
| 36/U01 / Resource/adv_csprt-3-0058_03.txt | [189.5, 272.25] | [5.767, 88.517] | `fdb2529e73ea25f29ba6541abd16d18a6b94f0dc6ad42ce4c5a2a62d7128d7db` / `f18ddeb1ea5ba9802d69f6e02dce9261f586850c18344ee628e2bff87f42b247` | FIRST_PUBLIC_FILING_IN_THIS_TRANCHE |
| 36/U02 / Resource/adv_csprt-3-0065_03.txt | [237.25, 317.5] | [9.217, 89.467] | `87a3f9e33be8054112ca400c8530bc21322c38e8785ed7e2fe1a0914aeb85468` / `80a17ce07063ab40cc8987734f07f364fa6537aa35a5d63d21ddea1f6554af41` | FIRST_PUBLIC_FILING_IN_THIS_TRANCHE |
| 36/U03 / Resource/adv_csprt-3-0001_03.txt | [187, 269.4] | [7.0, 89.4] | `a8532479bbb12210b2c219924d49d7bd9143b9885880ceb982d96edfe2c851fc` / `c11c673c5e70397e849a500be569aa3573a5899821c0824f45e51981f4a0f73d` | FIRST_PUBLIC_FILING_IN_THIS_TRANCHE |
| 36/U04 / Resource/adv_csprt-3-0012_03.txt | [202.25, 277.9] | [8.383, 84.033] | `df46243957e63519089c1c0bdcbba57dd6b7981ffa707ba77c1bec1b07f3d115` / `dd5222d572a373b0641c0300159058d317ef618d3b769daf5ea85cbce54114dd` | FIRST_PUBLIC_FILING_IN_THIS_TRANCHE |
| 37/C / Resource/adv_csprt-2-0021_01.txt | [0.15, 54.6] | [0.184, 54.632] | `830b03b0ac91ac9b11c4cfaeace0fe9fc5ce35c8b5e7c30c8b8ded93c14d6dce` / `adc0a76e79f46c138d3cfb8a08ae0ede0239c6cad58c45a62312cc0b90948609` | ALREADY_PUBLIC_REUSE_ZERO_NEW_GUARD |
| 26/H01 / Resource/adv_event_007_main-03.txt | [686.0, 826.94] | [4.9500000000000455, 145.8900000000001] | `9febe1fa64b39c2923131395923a9e41d4b0c03edffaac21f4855cb84c95b1e9` / `ea0f2c1698a73bbe4fba25d759f0f9f754188edf19bda7410e95a36712f8abdb` | ALREADY_PUBLIC_REUSE_ZERO_NEW_GUARD |
| 26/H02 / Resource/adv_event_007_main-04.txt | [984.0, 1096.7] | [6.41700000000003, 119.117] | `9febe1fa64b39c2923131395923a9e41d4b0c03edffaac21f4855cb84c95b1e9` / `51259df13c7ead48c9be42e9c064c5f8feef1df7a2df5092f0390494d43aa81b` | ALREADY_PUBLIC_REUSE_ZERO_NEW_GUARD |
| 26/H03 / Resource/adv_event_007_main-05.txt | [1097.5, 1143.0] | [4.416999999999916, 49.916999999999916] | `9febe1fa64b39c2923131395923a9e41d4b0c03edffaac21f4855cb84c95b1e9` / `0cf2f1ec83a95bad9215d0bf8ebbe4579f606092faf355232a307289b3cc10ab` | ALREADY_PUBLIC_REUSE_ZERO_NEW_GUARD |
| 26/H04 / Resource/adv_event_007_main-05.txt | [1178.0, 1347.0] | [7.25, 176.25] | `9febe1fa64b39c2923131395923a9e41d4b0c03edffaac21f4855cb84c95b1e9` / `abfd4ada1d564f4f1230ed9fb4b74819c0999ce0eb2ae13089f3b92aa191f4f2` | ALREADY_PUBLIC_REUSE_ZERO_NEW_GUARD |
| 26/H05 / Resource/adv_event_007_main-05.txt | [1352.0, 1422.6] | [5.916999999999916, 76.51699999999983] | `9febe1fa64b39c2923131395923a9e41d4b0c03edffaac21f4855cb84c95b1e9` / `1250d26db8289ca235acaa4c18c9f9bd521d3b8a3fcc265db1236549b0af4460` | ALREADY_PUBLIC_REUSE_ZERO_NEW_GUARD |
| 26/H06 / Resource/adv_event_011_main-03.txt | [604.0, 723.0] | [5.085000000000036, 124.08500000000004] | `cfb37e1425f59c588d47f4fb5c84ec9a111ce55873bfdcec24d09cb0c1d5abf0` / `63323792d0e0517607ae13cea23b9aeb830653a1525a6480e1177238b36b1fa5` | FIRST_PUBLIC_FILING_IN_THIS_TRANCHE |
| 28/K02 / Resource/adv_csprt-2-0015_02.txt | [66.2, 141.4] | [4.633, 79.833] | `9519edc0170e293dcdf2751f067e1f4dcf8907e6fb75a960e2f78a8300a8392c` / `5a2d731c3c618596eda2260c4ca38a873e7195451fbebef30f523bcabd84a51e` | ALREADY_PUBLIC_REUSE_ZERO_NEW_GUARD |
| 38/TA / Resource/adv_event_019_main-02.txt | [165.121, 253.429] | [5.654, 93.962] | `11ea7d7afa8eb9f27e86f03830bdc6c29915edfeb23a1c889ca5377af085d36c` / `8ff67613a21ad77259fbe4721f87badaed8d1f31f7a08da29eab9d78448fa416` | FIRST_PUBLIC_FILING_IN_THIS_TRANCHE |
| 38/TB / Resource/adv_event_026_main-01.txt | [131.834, 216.501] | [4.318, 88.985] | `575defd7ca22162d4eb030fed50dede56290142ac40b9418d5bd40eb48fb2f7d` / `5e5e5e02a8f5a1756c26c71ee14b1f6b9e89eddfef367e391f31e269e9f1e03a` | FIRST_PUBLIC_FILING_IN_THIS_TRANCHE |
| 29/SAKI_FOUR/B / Resource/adv_csprt-1-0001_02.txt | [83.401, 160.566] | [5.401, 82.566] | `95a2170e0aa033fc15486bb00f8345acc641fa5ced526041ed4a17f3e9b6cdf9` / `be22b597453f25edad01ff5d478a539649af5b21dd5b28058aabd8fb1c344a0f` | ALREADY_PUBLIC_REUSE_ZERO_NEW_GUARD |
| 47/TT1 / Resource/adv_csprt-2-0001_01.txt | [9.5, 74.15] | [9.5, 74.15] | `0fddcfe20b05f32fabf1e2ec498f28c6d361251dffcc53cac4fc55e6f29d15b0` / `a6a7ba1eb47f140a0323a4a37bf3269a15aad0ee8e152bb7aff3d89e20052ace` | FIRST_PUBLIC_FILING_IN_THIS_TRANCHE |
| 47/TT2 / Resource/adv_csprt-2-0037_01.txt | [23.0, 90.18] | [6.5, 73.68] | `3a3d85c752a2634b3ee070c911e1e5701d7b4e5b68de6d91262c960f43312f15` / `331b1d775679b77cc887e128a2bebd39d2f6de750b6b56301028aadd2e58564d` | FIRST_PUBLIC_FILING_IN_THIS_TRANCHE |
| 47/TT3 / Resource/adv_csprt-3-0002_03.txt | [206.0, 291.04] | [7.967, 93.007] | `f76af86682933d63df716202c0f050430164a5a387258b8c58fa1eb93e909865` / `676214a81f059aa2f9d26fa2a09a31479613013e3b9e64dcfa69e1352ce2ee32` | FIRST_PUBLIC_FILING_IN_THIS_TRANCHE |

[Temari complete recording index](../05_AUDIOVISUAL_ANALYSIS/02_TSUKIMURA_TEMARI/GKM_TEMARI_GUARDED_RECORDING_INDEX_20261203.json) · [Misuzu own and comparative roles](../05_AUDIOVISUAL_ANALYSIS/11_HATAYA_MISUZU/GKM_MISUZU_GUARDED_RECORDING_INDEX_20261205.json). Exact cap checks do not establish continuous movement or isolated acoustic measures. The TT3 signed panel-hash correction preserves the original defective displays and all native clause states.

## Sena and Rinami received scopes — 2026-12-05

The performed observations below reuse the accepted native mixed-sound and sampled-picture records; this filing adds no new media inspection.

Sena receives P0 Q798 part01, Q596, Q652, Q516, Q517 and Q793, and P1 Q750, Q474, Q723, Q746 and Q775. Rinami receives P0 Q676, Q644 and Q681. Six new physical guards are 39/A,B,C and 44/A,B,C. Nine other own-person answers use previously filed physical guards. Q517 uses B/C jointly for one person-part answer. Local receiving remains 158 guards/203 answers. Individual Gate E for Sena/Rinami and Gates F/G stay open.

| Person / request | Source part | Guard(s) | Public physical increment |
| --- | --- | --- | --- |
| Himesaki Rinami P0 Q676 | `adv_csprt-2-0058_01` | 28/K04 | 0 |
| Himesaki Rinami P0 Q644 | `adv_csprt-2-0027_01` | 30/A | 0 |
| Himesaki Rinami P0 Q681 | `adv_csprt-2-0075_02` | 30/B | 0 |
| Juo Sena P0 Q798 | `adv_csprt-3-0104_01` | 25/A | 0 |
| Juo Sena P0 Q596 | `adv_csprt-1-0012_02` | 28/K01 | 0 |
| Juo Sena P0 Q652 | `adv_csprt-2-0049_01` | 28/K03 | 0 |
| Juo Sena P0 Q516 | `adv_event_013_main-04` | 39/A | 1 |
| Juo Sena P0 Q517 | `adv_event_013_main-05` | 39/B, 39/C | 2 |
| Juo Sena P0 Q793 | `adv_csprt-3-0089_03` | 29/D | 0 |
| Juo Sena P1 Q750 | `adv_csprt-3-0046_02` | 34/B | 0 |
| Juo Sena P1 Q474 | `adv_event_005_main-01` | 31/R05 | 0 |
| Juo Sena P1 Q723 | `adv_csprt-3-0011_02` | 44/A | 1 |
| Juo Sena P1 Q746 | `adv_csprt-3-0032_01` | 44/B | 1 |
| Juo Sena P1 Q775 | `adv_csprt-3-0056_01` | 44/C | 1 |

[Sena character findings](../05_AUDIOVISUAL_ANALYSIS/12_JUO_SENA/GKM_SENA_CARBON_PLAYBACK_SUCCESSOR.md#further-received-own-dialogue--2026-12-05) · [Rinami character findings](../05_AUDIOVISUAL_ANALYSIS/08_HIMESAKI_RINAMI/GKM_RINAMI_CARBON_CHARACTER_RECONCILIATION_20261125.md#further-received-own-dialogue--2026-12-05). Source Lock1.2 revision88 only.
