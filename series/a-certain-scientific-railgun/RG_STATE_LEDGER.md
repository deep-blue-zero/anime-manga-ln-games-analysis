---
title: "A Certain Scientific Railgun — Character, relationship and knowledge states"
artifact_id: RG_STATE_LEDGER
artifact_type: longitudinal_state_ledger
series: a-certain-scientific-railgun
version: "2.29"
generation: INITIAL_BOOTSTRAP
status: canonical
authority_scope: active_sequential_state_ledger
scope: "Character, relationship and knowledge states"
source_boundary: "Japanese collected manga RG-JP-V01 through RG-JP-V15 complete & reconciled (3,459/3,459 spines accounted for, V01-V15 checkpoints frozen; 133p V03-V12 extras excluded; 98p V01-V15 front/back paratext technically verified; 3,228 cumulative main-chapter span pages across 115 accepted chapters V01_CH001-V15_CH115); historical V01-V15 rows RG-S001-RG-S838 partitioned losslessly under ledgers/ per RG_SYNTHESIS_ARCHITECTURE.md v1.4; RG-JP-V16 bound & queued (263 spines, 0 extras, V16_PARATEXT_FRONT @1-@4 and V16_PARATEXT_BACK @258-@263 strictly sealed until V16_RECONCILIATION; V16_CH116 authorized next); V16_CH116-V20_CH162 unread; bonus extras, V21, adaptations, translations, and all other A Certain franchise works excluded"
canonical_home: series/a-certain-scientific-railgun/RG_STATE_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# A Certain Scientific Railgun — state ledger

Current admitted narrative frontier: **`V15_RECONCILIATION` (`RG-JP-V15` Reconciled Complete & Frozen)** (`215/215` spines in `RG-JP-V15`; **`3,459 / 3,459`** cumulative spines across reconciled `V01`–`V15`: `3,228` cumulative main-chapter span pages across **`115` accepted chapters** `V01_CH001`–`V15_CH115` + `133`p excluded `V03`–`V12` extras + `98`p technically verified `V01`–`V15` front/back paratext; `V01`–`V15` state rows `RG-S001`–`RG-S838` archived losslessly under `ledgers/`; **`V16_CH116`** [`第116話`, `RG-JP-V16` `@5`–`@22`, `18`p, `8` spreads] authorized next, keeping `V16_PARATEXT_FRONT` `@1`–`@4` and `V16_PARATEXT_BACK` `@258`–`@263` strictly sealed until `V16_RECONCILIATION`, `RG-RUN-20261220-V01-V20`). All rows are append-only, bounded strictly to admitted `RG-JP-V01`–`RG-JP-V15`, and exclude `V16_CH116`–`V20_CH162`, bonus/extra spans, `V21`, adaptations, translations, and other franchise works.

## Archive partition index (`RG_SYNTHESIS_ARCHITECTURE.md` v1.4)

To keep every tracked text file cleanly below the repository `1 MiB` review threshold without dropping a single historical row, completed 3-volume spans are archived losslessly under `ledgers/` while this active ledger carries the current 3-volume working span (`V16`–`V18`) and remains the single canonical entrypoint for state tracking:

| Archive shard | Volumes & units | State ID range | Status |
|---|---|---|---|
| [ledgers/RG_STATE_LEDGER_V01_V03.md](ledgers/RG_STATE_LEDGER_V01_V03.md) | `RG-JP-V01`–`RG-JP-V03` (`V01_CH001`–`V03_CH017`) | `RG-S001`–`RG-S136` (`136` rows) | Frozen historical archive (lossless) |
| [ledgers/RG_STATE_LEDGER_V04_V06.md](ledgers/RG_STATE_LEDGER_V04_V06.md) | `RG-JP-V04`–`RG-JP-V06` (`V04_CH018`–`V06_CH037`) | `RG-S137`–`RG-S296` (`160` rows) | Frozen historical archive (lossless) |
| [ledgers/RG_STATE_LEDGER_V07_V09.md](ledgers/RG_STATE_LEDGER_V07_V09.md) | `RG-JP-V07`–`RG-JP-V09` (`V07_CH038`–`V09_CH061`) | `RG-S297`–`RG-S479` (`183` rows) | Frozen historical archive (lossless) |
| [ledgers/RG_STATE_LEDGER_V10_V12.md](ledgers/RG_STATE_LEDGER_V10_V12.md) | `RG-JP-V10`–`RG-JP-V12` (`V10_CH062`–`V12_CH088`) | `RG-S480`–`RG-S673` (`194` rows) | Frozen historical archive (lossless) |
| [ledgers/RG_STATE_LEDGER_V13_V15.md](ledgers/RG_STATE_LEDGER_V13_V15.md) | `RG-JP-V13`–`RG-JP-V15` (`V13_CH089`–`V15_CH115`) | `RG-S674`–`RG-S838` (`165` rows) | Frozen historical archive |
| `RG_STATE_LEDGER.md` *(this file)* | `RG-JP-V16`–`RG-JP-V18` (`V16_CH116`+) | `RG-S839`+ (`0` active rows pending `V16_CH116`) | Active sequential ledger |

## State and causality

**Row unit:** a bounded transition or diagnostic stability case in a named character, directed relation, knowledge proposition, world/context constraint or narrative frame. Fields: `RG-Snnn`; kind; work/witness and source frontier; depicted time/uncertainty; continuity/frame; actor and target; entering state; event/action/report; new formulation; observation/inference class; native page/panel anchors; full reading heading and causal explanation; counterevidence; scope/uncertainty; predecessor/successor and validity interval. Lineage uses `predecessor`, `successor` and `valid_from`.

Character rows distinguish development, habit, stress, role/performance and reported self-understanding. Include ordinary conduct and genuine missed opportunities with their conditions. Relationship rows record A→B independently from B→A and identify what actually changes. Knowledge rows add knower/proposition, knows/believes/suspects/misunderstands/unknown, acquisition route, and contrast with reader knowledge. Context rows distinguish asserted rule, demonstrated effect and analyst generalization. A cross-title counterpart is a source-map question, not an automatic state merge. Include ordinary life, mundane vulnerabilities and interpersonal contact rather than only conflict or ideology. Knowledge states may be `known`, `believed`, `suspected`, `uncertain`, `unknown`, `misconceived` or `unshown`. Record institutional rules and affected ordinary persons.

**Update trigger:** accepted reading reveals material change, a diagnostic non-change or a counterexample. Append history; mutable current pointers never erase earlier states or their uncertainty. No-change transactions identify the reviewed dimension without inventing a row. Claims of absence require an inspected opportunity set. Unmapped chronology remains unresolved; event order does not silently become diegetic time.

### Active State Rows (`V16`–`V18` Active Tranche — Next Unused ID `RG-S839` at `V16_CH116`)

| ID | Record Class | Witness & Disclosure Frontier | Depicted Time | Actor / Target / Scope | Entering -> New Formulation | Exact Locators & Anchors | Uncertainty, Rival Readings & Links |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |


Claims/form history lives separately in [RG_CLAIMS_AND_FORM.md](RG_CLAIMS_AND_FORM.md). Every unit reconciles both homes before advancing coverage.
