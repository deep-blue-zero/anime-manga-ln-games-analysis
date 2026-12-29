---
title: "A Certain Scientific Railgun — Character, relationship and knowledge states"
artifact_id: RG_STATE_LEDGER
artifact_type: longitudinal_state_ledger
series: a-certain-scientific-railgun
version: "1.99"
generation: INITIAL_BOOTSTRAP
status: canonical
authority_scope: active_sequential_state_ledger
scope: "Character, relationship and knowledge states"
source_boundary: "Japanese collected manga RG-JP-V01 through RG-JP-V12 complete & reconciled (2,781/2,781 spines accounted for, V01-V12 checkpoints frozen; 133p V03-V12 extras excluded; 74p V01-V12 front/back paratext technically verified; 2,574 cumulative main-chapter span pages across 88 accepted chapters V01_CH001-V12_CH088); historical V01-V12 rows RG-S001-RG-S673 partitioned losslessly under ledgers/ per RG_SYNTHESIS_ARCHITECTURE.md v1.4; RG-JP-V13 queued next (V13_PARATEXT_FRONT @1-@4 sealed until V13_RECONCILIATION; 0 bonus extras in V13; V13_CH089 authorized next); V13_CH089-V20_CH162 unread; bonus extras, V21, adaptations, translations, and all other A Certain franchise works excluded"
canonical_home: series/a-certain-scientific-railgun/RG_STATE_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# A Certain Scientific Railgun — state ledger

Current admitted narrative frontier: **`V12_CH088` (`V12_RECONCILIATION` complete)** (`RG-JP-V12` `246/246` spines reconciled and frozen at [checkpoints/RG_V12_CHECKPOINT.md](checkpoints/RG_V12_CHECKPOINT.md); `2,781/2,781` cumulative spines accounted for across `V01`–`V12`: `2,574` cumulative main-chapter span pages across `88` accepted chapters `V01_CH001`–`V12_CH088` + `133`p excluded `V03`–`V12` extras + `74`p technically verified `V01`–`V12` front/back paratext; **`V13_CH089`** authorized next in `RG-JP-V13`, keeping `V13_PARATEXT_FRONT` `@1`–`@4` strictly sealed until `V13_RECONCILIATION`, `RG-RUN-20261220-V01-V20`). All rows are append-only, bounded strictly to admitted `RG-JP-V01`–`RG-JP-V12` (`V12_CH088` `@207`–`@238` diegetic; `@239`–`@244` segregated), and exclude `V12_EXTRA_001`–`004`, `V13_CH089`–`V20_CH162`, bonus/extra spans, `V21`, adaptations, translations, and other franchise works.

## Archive partition index (`RG_SYNTHESIS_ARCHITECTURE.md` v1.4)

To keep every tracked text file cleanly below the repository `1 MiB` review threshold without dropping a single historical row, completed 3-volume spans are archived losslessly under `ledgers/` while this active ledger carries the current 3-volume working span (`V13`–`V15`) and remains the single canonical entrypoint for state tracking:

| Archive shard | Volumes & units | State ID range | Status |
|---|---|---|---|
| [ledgers/RG_STATE_LEDGER_V01_V03.md](ledgers/RG_STATE_LEDGER_V01_V03.md) | `RG-JP-V01`–`RG-JP-V03` (`V01_CH001`–`V03_CH017`) | `RG-S001`–`RG-S136` (`136` rows) | Frozen historical archive (lossless) |
| [ledgers/RG_STATE_LEDGER_V04_V06.md](ledgers/RG_STATE_LEDGER_V04_V06.md) | `RG-JP-V04`–`RG-JP-V06` (`V04_CH018`–`V06_CH037`) | `RG-S137`–`RG-S296` (`160` rows) | Frozen historical archive (lossless) |
| [ledgers/RG_STATE_LEDGER_V07_V09.md](ledgers/RG_STATE_LEDGER_V07_V09.md) | `RG-JP-V07`–`RG-JP-V09` (`V07_CH038`–`V09_CH061`) | `RG-S297`–`RG-S479` (`183` rows) | Frozen historical archive (lossless) |
| [ledgers/RG_STATE_LEDGER_V10_V12.md](ledgers/RG_STATE_LEDGER_V10_V12.md) | `RG-JP-V10`–`RG-JP-V12` (`V10_CH062`–`V12_CH088`) | `RG-S480`–`RG-S673` (`194` rows) | Frozen historical archive (lossless) |
| `RG_STATE_LEDGER.md` *(this file)* | `RG-JP-V13`–`RG-JP-V15` (`V13_CH089`+) | `RG-S674`+ (`0` active rows pending `V13_CH089`) | Active sequential ledger |

## State and causality

**Row unit:** a bounded transition or diagnostic stability case in a named character, directed relation, knowledge proposition, world/context constraint or narrative frame. Fields: `RG-Snnn`; kind; work/witness and source frontier; depicted time/uncertainty; continuity/frame; actor and target; entering state; event/action/report; new formulation; observation/inference class; native page/panel anchors; full reading heading and causal explanation; counterevidence; scope/uncertainty; predecessor/successor and validity interval. Lineage uses `predecessor`, `successor` and `valid_from`.

Character rows distinguish development, habit, stress, role/performance and reported self-understanding. Include ordinary conduct and genuine missed opportunities with their conditions. Relationship rows record A→B independently from B→A and identify what actually changes. Knowledge rows add knower/proposition, knows/believes/suspects/misunderstands/unknown, acquisition route, and contrast with reader knowledge. Context rows distinguish asserted rule, demonstrated effect and analyst generalization. A cross-title counterpart is a source-map question, not an automatic state merge. Include ordinary life, mundane vulnerabilities and interpersonal contact rather than only conflict or ideology. Knowledge states may be `known`, `believed`, `suspected`, `uncertain`, `unknown`, `misconceived` or `unshown`. Record institutional rules and affected ordinary persons.

**Update trigger:** accepted reading reveals material change, a diagnostic non-change or a counterexample. Append history; mutable current pointers never erase earlier states or their uncertainty. No-change transactions identify the reviewed dimension without inventing a row. Claims of absence require an inspected opportunity set. Unmapped chronology remains unresolved; event order does not silently become diegetic time.

### Active State Rows (`V13`–`V15` Active Tranche — Next Unused ID `RG-S674` at `V13_CH089`)

| ID | Record Class | Witness & Disclosure Frontier | Depicted Time | Actor / Target / Scope | Entering -> New Formulation | Exact Locators & Anchors | Uncertainty, Rival Readings & Links |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |

Claims/form history lives separately in [RG_CLAIMS_AND_FORM.md](RG_CLAIMS_AND_FORM.md). Every unit reconciles both homes before advancing coverage.
