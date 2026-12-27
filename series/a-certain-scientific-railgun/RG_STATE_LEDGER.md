---
title: "A Certain Scientific Railgun — Character, relationship and knowledge states"
artifact_id: RG_STATE_LEDGER
artifact_type: longitudinal_state_ledger
series: a-certain-scientific-railgun
version: "1.69"
generation: INITIAL_BOOTSTRAP
status: canonical
authority_scope: active_sequential_state_ledger
scope: "Character, relationship and knowledge states"
source_boundary: "Japanese collected manga RG-JP-V01 through RG-JP-V09 complete & reconciled (2,009/2,009 spines accounted for, V01-V09 checkpoints frozen; 1,838 cumulative main-chapter span pages across 61 accepted chapters V01_CH001-V09_CH061; 115p V03/V05/V06/V07/V08 extras excluded; 56p V01-V09 front/back paratext technically verified); historical V01-V09 rows RG-S001-RG-S479 partitioned losslessly into ledgers/RG_STATE_LEDGER_V01_V03.md, ledgers/RG_STATE_LEDGER_V04_V06.md, and ledgers/RG_STATE_LEDGER_V07_V09.md under RG_SYNTHESIS_ARCHITECTURE.md v1.4; RG-JP-V10 queued next with V10_CH062 authorized next (V10_PARATEXT_FRONT @1-@4 strictly sealed until V10_RECONCILIATION; 0 bonus extras in RG-JP-V10); V10_CH062-V20_CH162 unread; bonus extras, V21, adaptations, translations, and all other A Certain franchise works excluded"
canonical_home: series/a-certain-scientific-railgun/RG_STATE_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# A Certain Scientific Railgun — state ledger

Current admitted narrative frontier: **`V09_RECONCILIATION`** (`RG-JP-V01`–`RG-JP-V09` complete & reconciled with frozen [checkpoints/RG_V09_CHECKPOINT.md](checkpoints/RG_V09_CHECKPOINT.md); `2,009/2,009` cumulative spines accounted for across `V01`–`V09`; `1,838` cumulative main-chapter span pages across `61` accepted chapters `V01_CH001`–`V09_CH061`; **`V10_CH062`** authorized next in `RG-JP-V10`, keeping `V10_PARATEXT_FRONT` `@1`–`@4` strictly sealed until `V10_RECONCILIATION`, `RG-RUN-20261220-V01-V20`). All rows are append-only, bounded strictly to admitted `RG-JP-V01`–`RG-JP-V09` (`V09_CH061` + `V09_RECONCILIATION`), and exclude `V10_CH062`–`V20_CH162`, bonus/extra spans, `V21`, adaptations, translations, and other franchise works.

## Archive partition index (`RG_SYNTHESIS_ARCHITECTURE.md` v1.4)

To keep every tracked text file cleanly below the repository `1 MiB` review threshold without dropping a single historical row, completed 3-volume spans are archived losslessly under `ledgers/` while this active ledger carries the current 3-volume working span (`V10`–`V12`) and remains the single canonical entrypoint for state tracking:

| Archive shard | Volumes & units | State ID range | Status |
|---|---|---|---|
| [ledgers/RG_STATE_LEDGER_V01_V03.md](ledgers/RG_STATE_LEDGER_V01_V03.md) | `RG-JP-V01`–`RG-JP-V03` (`V01_CH001`–`V03_CH017`) | `RG-S001`–`RG-S136` (`136` rows) | Frozen historical archive (lossless) |
| [ledgers/RG_STATE_LEDGER_V04_V06.md](ledgers/RG_STATE_LEDGER_V04_V06.md) | `RG-JP-V04`–`RG-JP-V06` (`V04_CH018`–`V06_CH037`) | `RG-S137`–`RG-S296` (`160` rows) | Frozen historical archive (lossless) |
| [ledgers/RG_STATE_LEDGER_V07_V09.md](ledgers/RG_STATE_LEDGER_V07_V09.md) | `RG-JP-V07`–`RG-JP-V09` (`V07_CH038`–`V09_CH061`) | `RG-S297`–`RG-S479` (`183` rows) | Frozen historical archive (lossless) |
| `RG_STATE_LEDGER.md` *(this file)* | `RG-JP-V10`–`RG-JP-V12` (`V10_CH062`+) | `RG-S480`+ (`0` active rows; awaiting `V10_CH062`) | Active sequential ledger |

## State and causality

**Row unit:** a bounded transition or diagnostic stability case in a named character, directed relation, knowledge proposition, institutional constraint or world-context condition, with stable ID (`RG-Snnn`), witness/disclosure frontier, depicted time, actor/target, entering and new formulation, evidence class, exact locators, rival interpretation or uncertainty, `predecessor`, `successor` and `valid_from`.

Character rows distinguish development, habit, stress, role/performance and reported self-understanding. Include ordinary life, mundane vulnerabilities and interpersonal contact rather than only conflict or ideology. Record directed relations (`A -> B` separate from `B -> A`), knowledge states (`known`, `believed`, `suspected`, `uncertain`, `unknown`, `misconceived`, `unshown`), institutional rules and affected ordinary persons.

**Update trigger:** accepted reading reveals material change, a diagnostic non-change or a counterexample. Append history rather than erasing earlier states.

### Active State Rows (`V10`–`V12` Active Tranche — Next Unused ID `RG-S480` at `V10_CH062`)

| ID | Record Class | Witness & Disclosure Frontier | Depicted Time | Actor / Target / Scope | Entering -> New Formulation | Exact Locators & Anchors | Uncertainty, Rival Readings & Links |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| *(queued)* | `AWAITING_V10_CH062` | `RG-JP-V10` (`V10_CH062` next) | — | Prior frontier `RG-S479` archived in [ledgers/RG_STATE_LEDGER_V07_V09.md](ledgers/RG_STATE_LEDGER_V07_V09.md) | Active `V10`–`V12` rows begin at `RG-S480` upon `V10_CH062` acceptance | [RG_V09_CHECKPOINT.md](checkpoints/RG_V09_CHECKPOINT.md) | `predecessor: RG-S479` |

Claims/form history lives separately in [RG_CLAIMS_AND_FORM.md](RG_CLAIMS_AND_FORM.md). Every unit reconciles both homes before advancing coverage.
