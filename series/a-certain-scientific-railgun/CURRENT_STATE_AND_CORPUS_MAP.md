---
title: "A Certain Scientific Railgun — Current entrypoint"
artifact_id: RG_CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
series: a-certain-scientific-railgun
version: "1.57"
generation: INITIAL_BOOTSTRAP
status: canonical
authority_scope: active_sequential_run_entrypoint
scope: "Current entrypoint"
source_boundary: "Japanese collected manga witnesses RG-JP-V01 through RG-JP-V20 verified and bound; continuous sequential run authorized for eligible main-narrative chapters V01_CH001 through V20_CH162 with mandatory per-volume reconciliation; RG-JP-V01 through RG-JP-V07 fully reconciled (1,521/1,521 spines accounted for, V01-V07 checkpoints frozen; 108p V03/V05/V06/V07 extras excluded); RG-JP-V08 active with V08_CH045-V08_CH046 accepted (57/245 spines read; 1,426 cumulative main-chapter span pages across 46 accepted chapters; V08_EXTRA_001 @62 cleanly skipped; V08_CH047 authorized next; V08_PARATEXT_FRONT @1-@4 sealed until V08_RECONCILIATION; V08_EXTRA_001-005 7p strictly excluded/uninspected); V08_CH047-V20_CH162 unread; bonus/omake extras, later local V21 acquisition, and all other franchise works/adaptations excluded"
canonical_home: series/a-certain-scientific-railgun/CURRENT_STATE_AND_CORPUS_MAP.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
project_initialization:
  status: canonical
  architecture_lifecycle: EVOLVING
  governing_method: RG_MANGA_METHOD.md
  method_status: canonical
  synthesis_architecture: RG_SYNTHESIS_ARCHITECTURE.md
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_day_one_infrastructure:
    - RG_SOURCE_AND_FRANCHISE_MAP.md
    - RG_STATE_LEDGER.md
    - RG_CLAIMS_AND_FORM.md
    - RG_RECONSTRUCTION_CONTRACT.md
  sequential_analysis_lock: open
  next_permitted_operation: V08_CH047
sequential_execution:
  run_id: RG-RUN-20261220-V01-V20
  mode: continuous_sequential
  unit_type: chapter
  authorized_start: V01_CH001
  terminal_boundary: V20_CH162
  committed_high_water_mark: V08_CH046
  next_candidate_operation: V08_CH047
  confirmation_between_units: false
  run_state: active
supplemental_execution:
  current_state: CLOSED
  other_narrative_admission: NOT_AUTHORIZED
---

# A Certain Scientific Railgun — current state

Canonical root and continuing branch: `series/a-certain-scientific-railgun`. Japanese source identity: **とある魔術の禁書目録外伝 とある科学の超電磁砲**. This is a distinct manga project within the A Certain franchise, not an alias for another manga, a global franchise study or authorization to combine their character states.

**SEQUENTIAL_ANALYSIS_LOCK = OPEN**. Active owner-authorized run `RG-RUN-20261220-V01-V20` operates in `continuous_sequential` mode across individual published main-narrative chapter units (`unit_type: chapter`) from `V01_CH001` (`第一話 七月十六日` in `RG-JP-V01`) through `V20_CH162` (`第162話` in `RG-JP-V20`, followed by mandatory `RG-JP-V20` full-volume reconciliation). Current accepted and integrated high-water mark: **`V08_CH046`** (`RG-JP-V01`–`RG-JP-V07` fully reconciled with frozen checkpoints `RG_V01`–`RG_V07` accounting for `1,521/1,521` container spines, plus `57/245` spines read in `RG-JP-V08`, totaling `1,426` cumulative main-chapter span pages across `46` accepted chapters; zero same-model acceptance debt; PR `#1019` merged into `main` on `2026-12-23`, with post-update P2 qualifications logged append-only at `RG-C414` / `RG-S314`, and both `RG_STATE_LEDGER.md` & `RG_CLAIMS_AND_FORM.md` losslessly sharded for `V01`–`V06` under `RG_SYNTHESIS_ARCHITECTURE.md` v1.4). Next permitted and candidate operation: **`V08_CH047`** (`第47話` in `RG-JP-V08`, `@63`–`@91`, `29`p, `14` spreads; cleanly skipping excluded `V08_EXTRA_001` at `@62`, keeping `V08_PARATEXT_FRONT` `@1`–`@4` strictly sealed until `V08_RECONCILIATION` and all `5` `V08_EXTRA_001`–`V08_EXTRA_005` spans [`7`p] strictly excluded/uninspected). Supplemental and cross-franchise narrative admission remains `CLOSED` / `NOT_AUTHORIZED`.

## Active run scope, witness verification and boundaries

Owner instruction of 2026-12-20 authorizes satisfying the project initiation gate and executing a continuous first sequential reading of the twenty supplied Japanese collected tankōbon EPUB witnesses (`RG-JP-V01` through `RG-JP-V20`) without routine inter-unit confirmation, stopping only at the terminal authorized frontier (`V20_CH162` plus `V20` volume reconciliation) or a genuine blocker. Reviewed publication tranches are scheduled after `V01` (first-volume calibration), `V05`, `V10`, `V15` and `V20`.

Pre-activation verification completed on 2026-12-21 satisfied `RG-SRC-01` through `RG-SRC-06` for this bounded run:

- **Witness binding (`RG-SRC-01`):** All twenty Japanese publisher EPUB3 fixed-layout containers (`RG-JP-V01`–`RG-JP-V20`) passed independent SHA-256 digest and byte-length verification against private import and Drive propagation receipts, ZIP CRC checks, OPF manifest/spine completeness (`4,630` total spine slots and `4,630` native JPEG images; zero missing resources; zero DRM; `page-progression-direction="rtl"`). Private hashes and acquisition records remain outside public Git; reported retail provenance remains distinct from verified container facts. A later local `V21` container observed in the storage parent is outside the authorized `V01–V20` horizon and remains excluded and uninspected.
- **Non-spoiler structural mapping (`RG-SRC-02`, `RG-SRC-04`):** An isolated technical mapping process decomposed all `4,630` spine slots across `RG-JP-V01`–`RG-JP-V20` without exposing `V02–V20` story titles, thumbnails or narrative pages to analytical contexts. The authorized main-narrative sequence comprises `165` numbered chapter units (`162` contiguous integer chapters `第1話`–`第162話` plus three mid-volume 2-kanji-formula serialized decimal subchapters `V17_CH132_5`, `V17_CH132_75` and `V18_CH137_5`). Individual published chapters are selected as `unit_type: chapter` because tankōbon chapter breaks define deterministic, non-spoiler-mapped prospective disclosure frontiers while mandatory end-of-volume checkpoints reconcile multi-chapter causal sequences and full container image dispositions. Twenty-six unnumbered bonus/omake/interlude spans (`番外編`, `おまけ4コマ劇場`, `幕間4コマ劇場`, `幕間挿話`, unnumbered short stories) and the back-of-volume standalone-phrase short `V20_CH162_5` (`第162.5話`) are segregated as unadmitted non-main-narrative material unless separately authorized.
- **Perception, GPU backend and multi-agent isolation (`RG-SRC-03`, `RG-SRC-05`, `RG-SRC-06`):** Direct `STILL_IMAGE` inspection and fine-print Japanese kanji/kana/ruby legibility were verified on `RG-JP-V01` front paratext (`s001–s004`) in both the principal context and a separate read-only subagent context. Page extraction copies native publisher JPEG streams losslessly from each admitted chapter span on demand; diagnostic zoom/crop acceleration was verified on the local NVIDIA GeForce RTX 3080 Ti (`ffmpeg -hwaccel cuda`), with Python Pillow CPU canvas composition documented for sub-second lossless two-page RTL facing-spread stitching. Independent analytical participants run in separate read-only subagent contexts supplied strictly with prospective packets and scoped chapter image directories. Prior model-training familiarity with the A Certain franchise is disclosed as an analyst limitation and strictly quarantined; `A Certain Magical Index`, `Accelerator`, `Mental Out`, `Astral Buddy`, anime adaptations and translations supply zero evidence.

## Current routes

| Home | Responsibility |
|---|---|
| [RG_MANGA_METHOD.md](RG_MANGA_METHOD.md) | Project-local manga reading and evidentiary acceptance |
| [RG_SYNTHESIS_ARCHITECTURE.md](RG_SYNTHESIS_ARCHITECTURE.md) | Accumulation, sixteen duties, proportional artifact structure and completion gates |
| [RG_SOURCE_AND_FRANCHISE_MAP.md](RG_SOURCE_AND_FRANCHISE_MAP.md) | Bound witness table, unit coverage rows, locator conventions and franchise boundaries |
| [RG_STATE_LEDGER.md](RG_STATE_LEDGER.md) | Active state rows (`RG-S297`+, `V07`–`V09`) and State Archive Partition Index (per `RG_SYNTHESIS_ARCHITECTURE.md` v1.4) |
| [ledgers/RG_STATE_LEDGER_V01_V03.md](ledgers/RG_STATE_LEDGER_V01_V03.md) | Frozen historical state archive shard covering `RG-JP-V01`–`RG-JP-V03` (`RG-S001`–`RG-S136`, `V01_CH001`–`V03_CH017`) |
| [ledgers/RG_STATE_LEDGER_V04_V06.md](ledgers/RG_STATE_LEDGER_V04_V06.md) | Frozen historical state archive shard covering `RG-JP-V04`–`RG-JP-V06` (`RG-S137`–`RG-S296`, `V04_CH018`–`V06_CH037`) |
| [RG_CLAIMS_AND_FORM.md](RG_CLAIMS_AND_FORM.md) | Active claim history (`RG-C396`+), Form/register rows (`RG-F207`+), active unit transactions (`V07`+), and Archive Partition Index (per `RG_SYNTHESIS_ARCHITECTURE.md` v1.4) |
| [ledgers/RG_CLAIMS_AND_FORM_V01_V03.md](ledgers/RG_CLAIMS_AND_FORM_V01_V03.md) | Frozen historical archive shard covering `RG-JP-V01`–`RG-JP-V03` (`RG-C001`–`RG-C171`, `RG-F001`–`RG-F103`, `V01_CH001`–`V03_CH017` + `V01`–`V03` reconciliations) |
| [ledgers/RG_CLAIMS_AND_FORM_V04_V06.md](ledgers/RG_CLAIMS_AND_FORM_V04_V06.md) | Frozen historical archive shard covering `RG-JP-V04`–`RG-JP-V06` (`RG-C172`–`RG-C395`, `RG-F104`–`RG-F206`, `V04_CH018`–`V06_CH037` + `V04`–`V06` reconciliations) |
| [RG_RECONSTRUCTION_CONTRACT.md](RG_RECONSTRUCTION_CONTRACT.md) | Future state-bounded evidence/model/evaluation pathway; no readiness finding |
| [readings/RG_V01_CH001_DEEP_READING.md](readings/RG_V01_CH001_DEEP_READING.md) | Accepted canonical deep reading of `V01_CH001` (`第一話 七月十六日`, `RG-JP-V01` `@5`–`@42`) |
| [readings/RG_V01_CH002_DEEP_READING.md](readings/RG_V01_CH002_DEEP_READING.md) | Accepted canonical deep reading of `V01_CH002` (`第二話 七月十七日①`, `RG-JP-V01` `@43`–`@62`) |
| [readings/RG_V01_CH003_DEEP_READING.md](readings/RG_V01_CH003_DEEP_READING.md) | Accepted canonical deep reading of `V01_CH003` (`第三話 七月十七日②`, `RG-JP-V01` `@63`–`@88`) |
| [readings/RG_V01_CH004_DEEP_READING.md](readings/RG_V01_CH004_DEEP_READING.md) | Accepted canonical deep reading of `V01_CH004` (`第四話 七月十八日①`, `RG-JP-V01` `@89`–`@114`) |
| [readings/RG_V01_CH005_DEEP_READING.md](readings/RG_V01_CH005_DEEP_READING.md) | Accepted canonical deep reading of `V01_CH005` (`第五話 七月十八日②`, `RG-JP-V01` `@115`–`@142`) |
| [readings/RG_V01_CH006_DEEP_READING.md](readings/RG_V01_CH006_DEEP_READING.md) | Accepted canonical deep reading of `V01_CH006` (`第六話 七月十九日①`, `RG-JP-V01` `@143`–`@164`) |
| [readings/RG_V01_CH007_DEEP_READING.md](readings/RG_V01_CH007_DEEP_READING.md) | Accepted canonical deep reading of `V01_CH007` (`第七話 七月十九日②`, `RG-JP-V01` `@165`–`@193`; `@172`/`@193` `Level Upper` evidentiary claims qualified via append-only linked erratum [RG-C406](RG_CLAIMS_AND_FORM.md#erratum-v01_ch007-pr1019) / `RG-S306`) |
| [checkpoints/RG_V01_CHECKPOINT.md](checkpoints/RG_V01_CHECKPOINT.md) | Frozen Volume 01 full-container reconciliation, cross-model calibration audit, and prospective exit freeze (`RG-JP-V01`, `197/197` spines; `V01`-exit `Level Upper` verdicts qualified via append-only linked erratum [RG-C406](RG_CLAIMS_AND_FORM.md#erratum-v01_ch007-pr1019) / `RG-S306`) |
| [readings/RG_V02_CH008_DEEP_READING.md](readings/RG_V02_CH008_DEEP_READING.md) | Accepted canonical deep reading of `V02_CH008` (`第8話：七月二十日`, `RG-JP-V02` `@5`–`@42`) |
| [readings/RG_V02_CH009_DEEP_READING.md](readings/RG_V02_CH009_DEEP_READING.md) | Accepted canonical deep reading of `V02_CH009` (`第9話：七月二十一日①`, `RG-JP-V02` `@43`–`@66`; `RG-C078` combat-power vs. causal-playback boundary qualified via append-only erratum [RG-C414](RG_CLAIMS_AND_FORM.md#erratum-pr1019-p2-qualifications) / `RG-S314`) |
| [readings/RG_V02_CH010_DEEP_READING.md](readings/RG_V02_CH010_DEEP_READING.md) | Accepted canonical deep reading of `V02_CH010` (`第10話：七月二十一日②`, `RG-JP-V02` `@67`–`@104`) |
| [readings/RG_V02_CH011_DEEP_READING.md](readings/RG_V02_CH011_DEEP_READING.md) | Accepted canonical deep reading of `V02_CH011` (`第11話：七月二十四日①`, `RG-JP-V02` `@105`–`@136`) |
| [readings/RG_V02_CH012_DEEP_READING.md](readings/RG_V02_CH012_DEEP_READING.md) | Accepted canonical deep reading of `V02_CH012` (`第12話：七月二十四日②`, `RG-JP-V02` `@137`–`@168`) |
| [readings/RG_V02_CH013_DEEP_READING.md](readings/RG_V02_CH013_DEEP_READING.md) | Accepted canonical deep reading of `V02_CH013` (`第13話：七月二十四日③`, `RG-JP-V02` `@169`–`@193`, diegesis `@169`–`@190` + segregated `@191`–`@193` terminal paratext) |
| [checkpoints/RG_V02_CHECKPOINT.md](checkpoints/RG_V02_CHECKPOINT.md) | Frozen Volume 02 full-container reconciliation, cross-model audit, and prospective Volume 3 exit freeze (`RG-JP-V02`, `195/195` spines) |
| [readings/RG_V03_CH014_DEEP_READING.md](readings/RG_V03_CH014_DEEP_READING.md) | Accepted canonical deep reading of `V03_CH014` (`第14話：七月二十四日④`, `RG-JP-V03` `@5`–`@36`, diegesis `@5`–`@35` + segregated `@6` margin footnote & `@36` `ArtWorks ①`) |
| [readings/RG_V03_CH015_DEEP_READING.md](readings/RG_V03_CH015_DEEP_READING.md) | Accepted canonical deep reading of `V03_CH015` (`第15話 七月二十四日⑤`, `RG-JP-V03` `@37`–`@72`, diegesis `@37::panel/1` & `@38`–`@71` + segregated `@37` title header & `@72` `ArtWorks ②`) |
| [readings/RG_V03_CH016_DEEP_READING.md](readings/RG_V03_CH016_DEEP_READING.md) | Accepted canonical deep reading of `V03_CH016` (`第16話：七月二十四日⑥`, `RG-JP-V03` `@73`–`@108`, diegesis `@74`–`@108::p106` + segregated `@73` cover splash) |
| [readings/RG_V03_CH017_DEEP_READING.md](readings/RG_V03_CH017_DEEP_READING.md) | Accepted canonical deep reading of `V03_CH017` (`第17話：七月二十五日`, `RG-JP-V03` `@117`–`@144`, diegesis `@117` & `@119`–`@144::p142` + segregated `@118` swimsuit splash) |
| [checkpoints/RG_V03_CHECKPOINT.md](checkpoints/RG_V03_CHECKPOINT.md) | Frozen Volume 03 full-container reconciliation, cross-model audit, and prospective Volume 4 exit freeze (`RG-JP-V03`, `213/213` spines) |
| [readings/RG_V04_CH018_DEEP_READING.md](readings/RG_V04_CH018_DEEP_READING.md) | Accepted canonical deep reading of `V04_CH018` (`第18話：八月十日①`, `RG-JP-V04` `@5`–`@38`, diegesis `@5`–`@10` & `@12::p10`–`@38` + segregated `@11` delayed chapter splash) |
| [readings/RG_V04_CH019_DEEP_READING.md](readings/RG_V04_CH019_DEEP_READING.md) | Accepted canonical deep reading of `V04_CH019` (`第19話：八月十日②`, `RG-JP-V04` `@39`–`@78`, `40`p, `19` spreads) |
| [readings/RG_V04_CH020_DEEP_READING.md](readings/RG_V04_CH020_DEEP_READING.md) | Accepted canonical deep reading of `V04_CH020` (`第20話：八月十一日`, `RG-JP-V04` `@79`–`@104`, `26`p, `12` spreads, segregating `@79` splash) |
| [readings/RG_V04_CH021_DEEP_READING.md](readings/RG_V04_CH021_DEEP_READING.md) | Accepted canonical deep reading of `V04_CH021` (`第21話：八月十五日①`, `RG-JP-V04` `@105`–`@128`, `24`p, `11` spreads, segregating `@105` header, `@108` footnote & `@128` logo curtain) |
| [readings/RG_V04_CH022_DEEP_READING.md](readings/RG_V04_CH022_DEEP_READING.md) | Accepted canonical deep reading of `V04_CH022` (`第22話：八月十五日②`, `RG-JP-V04` `@129`–`@160`, `32`p, `15` spreads, segregating `@131` inverted double-portrait splash) |
| [readings/RG_V04_CH023_DEEP_READING.md](readings/RG_V04_CH023_DEEP_READING.md) | Accepted canonical deep reading of `V04_CH023` (`第23話：八月十五日③`, `RG-JP-V04` `@161`–`@195`, diegesis `@161`–`@192` + segregated `@163` splash & `@193`–`@195` terminal paratext) |
| [checkpoints/RG_V04_CHECKPOINT.md](checkpoints/RG_V04_CHECKPOINT.md) | Frozen Volume 04 full-container reconciliation, cross-model audit, and prospective Volume 5 exit freeze (`RG-JP-V04`, `197/197` spines) |
| [readings/RG_V05_CH024_DEEP_READING.md](readings/RG_V05_CH024_DEEP_READING.md) | Accepted canonical deep reading of `V05_CH024` (`第24話：八月十五日④`, `RG-JP-V05` `@5`–`@38`, diegesis `@5`–`@6` & `@8`–`@36` + segregated `@7` splash, `@37` black curtain & `@38` 4-koma omake) |
| [readings/RG_V05_CH025_DEEP_READING.md](readings/RG_V05_CH025_DEEP_READING.md) | Accepted canonical deep reading of `V05_CH025` (`第25話：八月十六日`, `RG-JP-V05` `@39`–`@70`, `32`p, `15` spreads, multi-day sabotage campaign, zero splashes/omake) |
| [readings/RG_V05_CH026_DEEP_READING.md](readings/RG_V05_CH026_DEEP_READING.md) | Accepted canonical deep reading of `V05_CH026` (`第26話：八月十九日①`, `RG-JP-V05` `@71`–`@94`, diegesis `@71`–`@74` & `@76`–`@92::p090` + segregated `@75` splash, `@93` black curtain & `@94` 4-koma omake) |
| [readings/RG_V05_CH027_DEEP_READING.md](readings/RG_V05_CH027_DEEP_READING.md) | Accepted canonical deep reading of `V05_CH027` (`第27話：八月十九日②`, `RG-JP-V05` `@95`–`@124::p122`, diegesis `@95`–`@98` & `@100::p098`–`@124::p122` + segregated `@99` four-girl `鯖` title splash) |
| [readings/RG_V05_CH028_DEEP_READING.md](readings/RG_V05_CH028_DEEP_READING.md) | Accepted canonical deep reading of `V05_CH028` (`第28話：八月十九日③`, `RG-JP-V05` `@125`–`@156`, diegesis `@125` & `@127`–`@155` + segregated `@126` splash, `@153::panel/1,2,4` hypothetical projections & `@156` 4-koma omake) |
| [readings/RG_V05_CH029_DEEP_READING.md](readings/RG_V05_CH029_DEEP_READING.md) | Accepted canonical deep reading of `V05_CH029` (`第29話：八月十九日④`, `RG-JP-V05` `@157`–`@182`, diegesis `@157`–`@159` & `@161`–`@181` + segregated `@160` splash & `@182` 4-koma omake) |
| [readings/RG_V05_CH030_DEEP_READING.md](readings/RG_V05_CH030_DEEP_READING.md) | Accepted canonical deep reading of `V05_CH030` (`第30話：八月十九日⑤`, `RG-JP-V05` `@183`–`@237`, Volume 5 finale, diegesis `@183`–`@186` & `@188`–`@232` + segregated `@187` splash & `@233`–`@237` unindexed terminal paratext) |
| [checkpoints/RG_V05_CHECKPOINT.md](checkpoints/RG_V05_CHECKPOINT.md) | Frozen Volume 05 full-container reconciliation, cross-model audit, Tranche 2 check, and prospective Volume 6 exit freeze (`RG-JP-V05`, `245/245` spines) |
| [readings/RG_V06_CH031_DEEP_READING.md](readings/RG_V06_CH031_DEEP_READING.md) | Accepted canonical deep reading of `V06_CH031` (`第31話：八月二十日①`, `RG-JP-V06` `@5`–`@37`, `33`p [`32`p diegesis + `@37` solid `#000000` blackout leaf], `16` spreads) |
| [readings/RG_V06_CH032_DEEP_READING.md](readings/RG_V06_CH032_DEEP_READING.md) | Accepted canonical deep reading of `V06_CH032` (`第32話：八月二十日②`, `RG-JP-V06` `@39`–`@64::p62`, `26`p, `12` spreads; advances onto August 21 `08/21 PM 06:38+`) |
| [readings/RG_V06_CH033_DEEP_READING.md](readings/RG_V06_CH033_DEEP_READING.md) | Accepted canonical deep reading of `V06_CH033` (`第33話：八月二十一日①`, `RG-JP-V06` `@65`–`@89::p87`, `25`p, `12` spreads; `#10031` named, District 23 breach, July 28 `Tree Diagram` destruction) |
| [readings/RG_V06_CH034_DEEP_READING.md](readings/RG_V06_CH034_DEEP_READING.md) | Accepted canonical deep reading of `V06_CH034` (`第34話：八月二十一日②`, `RG-JP-V06` `@91`–`@124::p122`, `34`p, `16` spreads; `LIVE` execution, first diegetic naming of `上条(かみじょう)`, ~8:05 PM iron-bridge confrontation & Move-1 gambit) |
| [readings/RG_V06_CH035_DEEP_READING.md](readings/RG_V06_CH035_DEEP_READING.md) | Accepted canonical deep reading of `V06_CH035` (`第35話：八月二十一日③`, `RG-JP-V06` `@125`–`@161`, `37`p [`36`p diegesis + `@161` solid `#000000` blackout leaf], `18` spreads; bridge showdown, Level 0 falsification pivot, lightning-frozen `~8:14 PM` clock vs. `PM 8:34` & container-yard confrontation) |
| [readings/RG_V06_CH036_DEEP_READING.md](readings/RG_V06_CH036_DEEP_READING.md) | Accepted canonical deep reading of `V06_CH036` (`第36話：八月二十一日④`, `RG-JP-V06` `@163`–`@195`, `33`p [`32`p diegesis + `@195` solid `#000000` blackout leaf], `16` spreads; first printing of `血流操作`/`ベクトル操作`/`粉塵爆発`/`『反射』`/oxygen limit, Mikoto bridge departure & silent `ゴキンッ` knockout) |
| [readings/RG_V06_CH037_DEEP_READING.md](readings/RG_V06_CH037_DEEP_READING.md) | Accepted canonical deep reading of `V06_CH037` (`第37話：八月二十一日⑤`, Volume 6 Finale, `RG-JP-V06` `@197`–`@241`, `45`p = `100%` diegesis, `22` spreads / `3` seamless cross-gutter spreads; right-hand deduction, `第一次実験` origin flashback & `〝反射〟`/`ただの人形`, `高電離気体(プラズマ)` & falling-coin Move-1 falsification, Mikoto/yard-Sister repair & citywide wind-turbine reversal `7巻に続く…`) |
| [checkpoints/RG_V06_CHECKPOINT.md](checkpoints/RG_V06_CHECKPOINT.md) | Frozen Volume 06 full-container reconciliation, cross-model audit, linked `V06_CH033` `@66::panel/2` 3D erratum (`RG-C395`), and prospective Volume 7 exit freeze (`RG-JP-V06`, `245/245` spines) |
| [readings/RG_V07_CH038_DEEP_READING.md](readings/RG_V07_CH038_DEEP_READING.md) | Accepted canonical deep reading of `V07_CH038` (`第38話：八月二十一日⑥`, Volume 7 Opener, `RG-JP-V07` `@5`–`@37`, `33`p [`32`p diegesis + `@37` white logo divider leaf], `16` spreads / `3` seamless cross-gutter spreads; plasma disruption via closed-loop Sister `ネットワーク`, ruby-stripped `妹だから`, `3`-page acoustic vacuum, `11`-page falling-coin bracket, childhood `12`-helicopter siege & deterrence flashback, chiasmic `最強(さいじゃく)`/`最弱(さいきょう)` right-fist knockout & double collapse) |
| [readings/RG_V07_CH039_DEEP_READING.md](readings/RG_V07_CH039_DEEP_READING.md) | Accepted canonical deep reading of `V07_CH039` (`第39話：八月二十二日`, Sisters Arc Epilogue, `RG-JP-V07` `@39`–`@56`, `18`p = `100%` continuous diegesis, `8` spreads / `0` split panels; `@54::P3–5` reader-montage boundary & relayed cessation testimony qualified via append-only erratum [RG-C414](RG_CLAIMS_AND_FORM.md#erratum-pr1019-p2-qualifications) / `RG-S314`) |
| [readings/RG_V07_CH040_DEEP_READING.md](readings/RG_V07_CH040_DEEP_READING.md) | Accepted canonical deep reading of `V07_CH040` (`第40話：派閥①`, `RG-JP-V07` `@73`–`@109`, `37`p [`35`p diegesis + segregated `@76::p74` title/profile splash & `@109` white logo divider leaf], `18` spreads / `0` split panels; Tokiwadai dual dorms & IC-card `男子禁制` `学舎の園`, `婚后光子` debut & double-blind `海原美月` misidentification, `海原光貴` `三日連続` encounters, `新学期――` `派閥` models & `食蜂様`'s `大名行列` debut, Kuroko's `78.23 m` `5/5` test & realpolitik deterrence, & Mikoto's pool-attenuated PE Railgun test) |
| [readings/RG_V07_CH041_DEEP_READING.md](readings/RG_V07_CH041_DEEP_READING.md) | Accepted canonical deep reading of `V07_CH041` (`第41話：派閥②`, `RG-JP-V07` `@111`–`@147`, `37`p [`35`p diegesis (`5`p black-guttered childhood flashback + `30`p new-term Days A–B) + segregated `@116` delayed hospital title splash & `@147` white logo divider leaf], `18` spreads / `0` split panels; Kongou's `桃李成蹊` arc, voluntary faction cancellation, `湾内さん`/`泡浮さん` joint-surname friendship & `@133::P5` `…ミサカ？` alias break; `@130::P2` roommate `大ケガ` anchor; & checkerboard library showdown identifying **`食蜂操祈(しょくほうみさき)`** [`『心理掌握』`, `電磁バリアー`, mass `洗脳力`, memory erasure & `縄張(テリトリー)り` warning]) |
| [readings/RG_V07_CH042_DEEP_READING.md](readings/RG_V07_CH042_DEEP_READING.md) | Accepted canonical deep reading of `V07_CH042` (`第42話：Rainbow’s End`, `RG-JP-V07` `@149`–`@171`, `23`p [`22`p continuous diegesis + segregated `@171` white logo divider leaf], `11` spreads / `0` split panels; Saten's indirect rainbow-chase care for Uiharu on her Judgment `非番の日`, first diegetic naming of **`大覇星祭(だいはせいさい)`** & anonymous alley crowd-control survey, `@168` black-gutter flashback revealing Uiharu's remote-`ナビ` partner injury [`RG-Q198` partial advance], `5`-page lost-hairclip foreshadowing, & Uiharu's `クジャクアスター` reciprocal repair) |
| [readings/RG_V07_CH043_DEEP_READING.md](readings/RG_V07_CH043_DEEP_READING.md) | Accepted canonical deep reading of `V07_CH043` (`第43話：交渉`, `RG-JP-V07` `@173`–`@189`, `17`p [`16`p continuous diegesis + segregated `@189` white logo divider leaf], `8` spreads / `0` split panels; `運営委員会` Level 5 `大覇星祭 選手宣誓` recruitment across all `7` Level 5s, first diegetic Level 5 roster board printing **`第二位 垣根(かきね)帝督`**, **`第四位 麦野沈利`**, **`第五位 食蜂操祈`**, & **`第七位 削板軍覇`**, post-Sisters crutch/choker `一方通行` & `ガキのおもり`, Tokiwadai's protective veto over Mikoto, `麦野`'s explicit `暗部` security, `食蜂`'s explicit `記憶改竄`/dual remotes & unnamed alphabet-tie investigator trade-off, & non-consensual `#7` proxy acceptance locking **`食蜂操祈` + `削板軍覇`**) |
| [readings/RG_V07_CH044_DEEP_READING.md](readings/RG_V07_CH044_DEEP_READING.md) | Accepted canonical deep reading of `V07_CH044` (`第44話：開会`, Volume 7 Finale, `RG-JP-V07` `@191`–`@227`, `37`p [`32`p mainline diegesis terminating above `8巻に続く…` + segregated `@196`–`@197` non-diegetic double-page title splash + segregated `@225`–`@227` unindexed Volume 7 guest art (`松竜`, `カトゆー`, `ぶりき。`)], `18` spreads / `1` cross-gutter bleed on `@196`–`@197`; Day 1 `大覇星祭` Opening Ceremony collapse resolving `RG-Q206` [`#7 削板軍覇` upstaging `#5 食蜂操祈`, `綿辺(わたなべ)先生` & `月詠(つくよみ)先生`], `『不在金属(シャドウメタル)』` urban legend, Kuroko's diegetic wheelchair confirmation [`RG-Q198`/`RG-Q203` advance], Block 7 Event 3 Three-Legged Race under `電撃使用禁止` + first diegetic **`空気の噴射(エアロハンド)`** rescue [`RG-Q197` partial resolution], Saten's encounter with `[Track-Jacket Girl / アステカのお嬢さん]` & `ハカセ`'s inaugural `『メンバー』` mission, & `食蜂`'s `★` handbag confiscation cliffhanger) |
| [checkpoints/RG_V07_CHECKPOINT.md](checkpoints/RG_V07_CHECKPOINT.md) | Frozen Volume 07 full-container reconciliation, cross-model audit (`0/7` same-model debt), `RG_STATE_LEDGER.md` v1.4 `V01`–`V06` archive sharding record, and prospective Volume 8 exit freeze (`RG-JP-V07`, `229/229` spines; `1,521/1,521` cumulative) |
| [readings/RG_V08_CH045_DEEP_READING.md](readings/RG_V08_CH045_DEEP_READING.md) | Accepted canonical deep reading of `V08_CH045` (`第45話：伏兵`, Volume 8 Opener, `RG-JP-V08` `@5`–`@32`, `28`p = `100%` continuous diegesis, `13` spreads / `0` splits; `[Mikoto's Mother / ママ]` debut & `アイツ`/`ツンツン頭` teasing, Kuroko on Judgment patrol [`RG-Q215` partial update], `長点上機学園` undefeated & `『五本指』`, `湾内`/`泡浮` disambiguation [`RG-Q197` resolved] & inadvertent substitution of `[The Sister / ミサカ]` into `バルーンハンター`, `追尾カメラ` officiating, & Level 4 `切斑芽美` eliminated by Level 0 `重石` + hidden `[Freckled Twin-Braid Telekinetic]` bush ambush via researched Tokiwadai countermeasures) |
| [readings/RG_V08_CH046_DEEP_READING.md](readings/RG_V08_CH046_DEEP_READING.md) | Accepted canonical deep reading of `V08_CH046` (`第46話：胎動`, `RG-JP-V08` `@33`–`@61`, `29`p = `100%` continuous diegesis, `14` spreads / `1` true cross-gutter spread `SPREAD_s050_R_s051_L` [`2` joined panels]; `口囃子(こばやし) 早鳥` toy-spider telepathy collapse, mud-habitus detour, strategist `馬場(ばば)`'s hidden `例の作戦` & `11:28:13` LCD watch, `婚后光子`'s unprofiled `7`-for-`1` wipeout of `野村`'s squad, `[The Sister / ミサカ]`'s `実験` alley memory & Mikoto's Gekota-masked blessing vs. hand-held-ball rule-loophole swarm & Baba's covert mechanical mosquito sting -> paper-tear `びり` DQ [`RG-Q217`/`Q218` resolved], Tokiwadai's `今大会初黒星` & `寮のトイレ掃除`, backstage Gekota-mask/`食券` transfer, & delayed left calf/lower-leg discoloration collapse beneath silent backlit silhouettes matching `食蜂操祈` & `V07_CH043`'s `[Unnamed Alphabet-Tie Investigator]`) |

The [standing source-reading team](RG_SYNTHESIS_ARCHITECTURE.md#team-for-a-source-reading) applies to every chapter unit (`V01_CH001` onward) under the owner-confirmed cross-model allocation verified via runtime probes on 2026-12-21: Principal Analyst/Integrator (**Gemini Neon, Extra High**), Independent Institutional/Causal/Knowledge Specialist (**Gemini Neon, High**, escalating to **Extra High** on evidence-dense units), Independent Character/Relationship/Japanese-and-Visual-Form Specialist when warranted (**Gemini Carbon, High**), and Independent Source-First Critical Reviewer (**Gemini Carbon, High**), with non-narrative technical work confined to **Gemini Helium** (never used for analytical or review roles). Principal and reviewer run on distinct model families to reduce correlated errors, with Carbon assigned to verification-heavy critical review and Japanese/visual perception. Each unit closes atomically before the next unit opens, and each volume closes with complete-image reconciliation and a frozen `checkpoints/RG_Vnn_CHECKPOINT.md` artifact.

## Execution profile and resumption

```yaml
execution_profile:
  product_surface: "Google Antigravity"
  tool_runtime_location: "owner-controlled local Windows workstation (isolated Railgun Git worktree and private campaign plane)"
  observation_date: "2026-12-21"
  inspection_lanes: [STILL_IMAGE, TEXT]
  capability_scope: "Japanese fixed-layout manga EPUB3 native JPEG pages (844x1200 to 1441x2048), paired RTL facing spreads, and GPU/CPU diagnostic panel and ruby crops"
  source_transport: "read-only local primary-source EPUB witnesses matched by SHA-256 to private import and Drive propagation manifests; scoped per-unit native JPEG extraction"
  filesystem_read: "VERIFIED"
  filesystem_write: "VERIFIED"
  image_inspection: "VERIFIED"
  audio_content_inspection: "NOT_APPLICABLE"
  continuous_av_inspection: "NOT_APPLICABLE"
  git_write: "VERIFIED"
  gpu_processing_backend: "NVIDIA GeForce RTX 3080 Ti (driver 617.14) verified via ffmpeg -hwaccel cuda for diagnostic crop/scale probes; direct ZIP byte extraction preserves native JPEG streams without re-encoding; Pillow 12.2.0 CPU composition used for sub-second I/O-bound RTL two-page spread stitching"
  inspection_method: "direct multimodal STILL_IMAGE page reading by principal and separate read-only subagent contexts; no ML OCR substitution"
```

Use `BOUNDED_STANDARD` for metadata/locator reconciliation; `SUBSTANTIVE_ANALYSIS` for sequential chapter readings, specialist passes, critical reviews and interpretive state updates; `DEEP_SYNTHESIS` for volume checkpoints, claim-conflict adjudication and future monograph/specialist work; `PREMIUM_QUALITY_FIRST` for milestone audits and future integrated synthesis. Stop on missing/corrupt witnesses, unresolved authority/concurrency conflict, broken context separation, source-boundary contamination, failed validation, or completion of `V20_CH162` and `V20` volume reconciliation. Resume from this entrypoint, the governing pair and committed ledgers/checkpoints, never from conversational recollection.
