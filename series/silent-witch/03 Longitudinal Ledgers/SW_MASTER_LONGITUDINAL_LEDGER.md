---
title: "Silent Witch — SW Master Longitudinal Ledger"
artifact_id: SW_MASTER_LONGITUDINAL_LEDGER
artifact_type: master_longitudinal_ledger
series: "Silent Witch: Secrets of the Silent Witch"
series_id: silent-witch
generation: V1
version: "1.23"
last_updated: "2026-12-13"
status: canonical
scope: "Exclusive cumulative state for character, relationship, knowledge, world, prospective-question, form, readiness, monograph-qualification and unit-closure records; claims and revisions split to the claims and revisions ledger on 2026-10-14; Japanese LN V01 to V13 and the companions IV -after-, IX -extra- and both -another- volumes closed and reconciled into every typed section"
source_boundary: "Japanese LN V01 to V13, IV -after-, IX -extra- and both -another- volumes, witnesses SW-LNJP-V01 to SW-LNJP-V13, SW-LNJP-AFTER04, SW-LNJP-EXTRA09, SW-LNJP-ANOTHER-UPPER and SW-LNJP-ANOTHER-LOWER, closed; no other source unit in any lane analyzed."
created: "2026-10-12"
canonical_home: "series/silent-witch/03 Longitudinal Ledgers/SW_MASTER_LONGITUDINAL_LEDGER.md"
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Master longitudinal ledger

This is the cumulative analytical home specified by [the architecture](../00%20Frameworks%20and%20Methods/SW_SYNTHESIS_ARCHITECTURE.md). It was the single home until 2026-10-14, when the load-bearing claims and their revision history moved to the [claims and revisions ledger](SW_CLAIMS_AND_REVISIONS_LEDGER.md); every other typed section remains here. The current entrypoint is [the corpus map](../CURRENT_STATE_AND_CORPUS_MAP.md). This file preserves cumulative meaning and revision history; volume readings own underlying diagnostic observations, and Drive owns raw source/locator derivatives.

## Actual initialization state

```yaml
longitudinal_state:
  state: V13_CLOSED
  committed_high_water_mark: V13
  analyzed_units: [SW-LNJP-V01, SW-LNJP-V02, SW-LNJP-V03, SW-LNJP-V04, SW-LNJP-AFTER04, SW-LNJP-V05, SW-LNJP-V06, SW-LNJP-V07, SW-LNJP-V08, SW-LNJP-V09, SW-LNJP-EXTRA09, SW-LNJP-V10, SW-LNJP-V11, SW-LNJP-V12, SW-LNJP-ANOTHER-UPPER, SW-LNJP-ANOTHER-LOWER, SW-LNJP-V13]
  frozen_units: [SW-LNJP-V01, SW-LNJP-V02, SW-LNJP-V03, SW-LNJP-V04, SW-LNJP-AFTER04, SW-LNJP-V05, SW-LNJP-V06, SW-LNJP-V07, SW-LNJP-V08, SW-LNJP-V09, SW-LNJP-EXTRA09, SW-LNJP-V10, SW-LNJP-V11, SW-LNJP-V12, SW-LNJP-ANOTHER-UPPER, SW-LNJP-ANOTHER-LOWER, SW-LNJP-V13]
  literary_observations: 3434  # V01 001..132; V02 001..120; V03 001..139; V04 001..128; AFTER04 001..166; V05 001..187; V06 001..219; V07 001..229; V08 001..300; V09 001..188; EXTRA09 001..188; V10 001..184; V11 001..240; V12 001..223; ANOTHER-UPPER 001..218; ANOTHER-LOWER reading SW-E-LNJP-ANOTHER-LOWER-001..181; V13 reading SW-E-LNJP-V13-001..392
  local_character_identities: 195  # rows of the identity table, recounted 2026-12-13; one row carries two keys
  character_models: 0
  readiness_assessments: 71  # evidence reviews SW-RD-0001..0071; no tier awarded
  claim_records: 111  # owned by the claims and revisions ledger from 2026-10-14
  revision_records: 957  # owned by the claims and revisions ledger from 2026-10-14; SW-CR-0001..0018 at V02; 0019..0044 at V03; 0045..0078 at V04, two of them corrections; 0079..0118 at AFTER04; 0119..0162 at V05; 0163..0212 at V06; 0213..0268 at V07; 0269..0330 at V08; 0331..0398 at V09; 0399..0472 at EXTRA09; 0473..0550 at V10; 0551..0634 at V11; 0635..0723 at V12; 0724..0817 at ANOTHER-UPPER; 0818..0916 at ANOTHER-LOWER; 0917..0942 at V13 (exceptions only, under the claim-review contract); 0943..0945 at the V13 longitudinal reconciliation, three corrections; 0946..0957 at the V13 product reviews, corrections
  prediction_records: 82  # prospective questions SW-P-0001..0082; thirty-five open at V13 by the section 6 index; zero predictions registered
  split_ledger_paths: ["03 Longitudinal Ledgers/SW_CLAIMS_AND_REVISIONS_LEDGER.md"]
  sequential_analysis_lock: OPEN
  sequential_analysis_lock_scope: V13_SINGLE_OPERATION_AUTHORIZED_2026-12-05; earlier CONTINUOUS_RUN_AUTHORIZED_2026-10-14, completed
```

The initialization state, preserved here as history, was NO_SOURCE_UNIT_ANALYZED at PRE_V01 with every count at zero. Those zero records were truthful absence of analysis, not findings about the novel. The records below were appended at V01 closure on 2026-10-14 from the [V01 deep reading](../02%20Sequential%20Readings/SW_V01_DEEP_READING.md). They contain no simulated dialogue and no material from any later unit. Records marked as V02 records were appended at V02 closure on 2026-10-14 from the [V02 deep reading](../02%20Sequential%20Readings/SW_V02_DEEP_READING.md) under the same rule, and records marked as V03 records at V03 closure on 2026-10-14 from the [V03 deep reading](../02%20Sequential%20Readings/SW_V03_DEEP_READING.md), and records marked as V04 records at V04 closure on 2026-10-14 from the [V04 deep reading](../02%20Sequential%20Readings/SW_V04_DEEP_READING.md), and records marked as AFTER04 records at the closure of the companion IV -after- on 2026-10-14 from the [IV -after- deep reading](../02%20Sequential%20Readings/SW_AFTER04_DEEP_READING.md), records marked as V05 records at V05 closure on 2026-10-14 from the [V05 deep reading](../02%20Sequential%20Readings/SW_V05_DEEP_READING.md), records marked as V06 records at V06 closure on 2026-10-14 from the [V06 deep reading](../02%20Sequential%20Readings/SW_V06_DEEP_READING.md), records marked as V07 records at V07 closure on 2026-10-14 from the [V07 deep reading](../02%20Sequential%20Readings/SW_V07_DEEP_READING.md), records marked as V08 records at V08 closure on 2026-10-14 from the [V08 deep reading](../02%20Sequential%20Readings/SW_V08_DEEP_READING.md), records marked as V09 records at V09 closure on 2026-10-14 from the [V09 deep reading](../02%20Sequential%20Readings/SW_V09_DEEP_READING.md), records marked as EXTRA09 records at the closure of the companion IX -extra- on 2026-10-14 from the [IX -extra- deep reading](../02%20Sequential%20Readings/SW_EXTRA09_DEEP_READING.md), records marked as V10 records at V10 closure on 2026-10-14 from the [V10 deep reading](../02%20Sequential%20Readings/SW_V10_DEEP_READING.md), records marked as V11 records at V11 closure on 2026-10-14 from the [V11 deep reading](../02%20Sequential%20Readings/SW_V11_DEEP_READING.md), records marked as V12 records at V12 closure on 2026-10-14 from the [V12 deep reading](../02%20Sequential%20Readings/SW_V12_DEEP_READING.md), records marked as ANOTHER-UPPER records at the closure of the prequel companion -another- (upper) on 2026-10-14 from the [-another- (upper) deep reading](../02%20Sequential%20Readings/SW_ANOTHER_UPPER_DEEP_READING.md), records marked as ANOTHER-LOWER records at the closure of -another- (lower) on 2026-10-14 from the [-another- (lower) deep reading](../02%20Sequential%20Readings/SW_ANOTHER_LOWER_DEEP_READING.md), and records marked as V13 records at the closure of V13 on 2026-12-06 from the [V13 deep reading](../02%20Sequential%20Readings/SW_V13_DEEP_READING.md), the first unit closed under the multi-agent source-reading configuration and the claim-review contract.

## Common record contract

Every source-bearing record carries: stable typed ID; continuity/witness/source unit; applicable diegetic interval and disclosure boundary; evidence class; canonical observation reference; exact evidence route; formulation; support; material counterevidence/rival explanation; uncertainty; created/updated boundary; and supersession/revision references where relevant.

Stable IDs are never renumbered. Source observation grammar is `SW-E-LNJP-V<NN>-<sequence>` for numbered LN units; the volume reading owns those IDs. Supplement/web IDs are separate. A published Japanese companion uses `SW-E-LNJP-<unit>-<sequence>`, for IV -after- `SW-E-LNJP-AFTER04-<sequence>`, owned by its reading. Local entity keys resolve only inspected identity evidence and are not global character enrollments.

The common fields apply to all sections. The following field lists define each section's additional exclusive responsibility; they are schemas, not populated rows.

**V01 record defaults.** Unless a row says otherwise, every V01 record has: continuity Japanese LN main track; witness and source unit `SW-LNJP-V01`; diegetic interval from three months after the Worgan dragon to one week after Thornley’s arrest; disclosure boundary V01; created and last updated at V01 closure, 2026-10-14; no supersession. The canonical observation reference is the `obs.` number in the [V01 reading](../02%20Sequential%20Readings/SW_V01_DEEP_READING.md#614-observation-register), meaning `SW-E-LNJP-V01-<nnn>`. The evidence route is that observation, then its locator, then the locally retained sealed locator package. Evidence classes use the method’s grammar abbreviated as OTE, CRB, NP, SI, WH, SP, NE, CON and UQ. Romanized names are analyst conveniences.

**V02 record defaults.** Every V02 record has: continuity Japanese LN main track; witness and source unit `SW-LNJP-V02`; diegetic interval from about two weeks after Monica’s enrolment to about six weeks after it, the evening of the delivery day; disclosure boundary V02; created and last updated at V02 closure, 2026-10-14; no supersession unless stated. Its `obs.` numbers refer to the [V02 reading](../02%20Sequential%20Readings/SW_V02_DEEP_READING.md#618-observation-register), meaning `SW-E-LNJP-V02-<nnn>`, and its bare locators to `SW-LNJP-V02`. A V01 observation cited in a V02 record is written `V01 obs. nnn`.

**V03 record defaults.** Every V03 record has: continuity Japanese LN main track; witness and source unit `SW-LNJP-V03`; diegetic interval from about a week after Casey’s removal, some six weeks into the mission, to the morning after the Coalrapton bell-ringing festival, with a prologue set at Minerva some years earlier and a secret episode shortly after the festival; disclosure boundary V03; created and last updated at V03 closure, 2026-10-14; no supersession unless stated. Its `obs.` numbers refer to the [V03 reading](../02%20Sequential%20Readings/SW_V03_DEEP_READING.md#619-observation-register), meaning `SW-E-LNJP-V03-<nnn>`, and its bare locators to `SW-LNJP-V03`. Earlier observations are written `V01 obs. nnn` or `V02 obs. nnn`.

**V04 record defaults.** Every V04 record has: continuity Japanese LN main track; witness and source unit `SW-LNJP-V04`; diegetic interval from four days before the school festival to the night of the ball, with a prologue from Monica’s tenth year and a secret episode on the ball night and the following day; disclosure boundary V04; created and last updated at V04 closure, 2026-10-14; no supersession unless stated. Its `obs.` numbers refer to the [V04 reading](../02%20Sequential%20Readings/SW_V04_DEEP_READING.md#613-observation-register), meaning `SW-E-LNJP-V04-<nnn>`, and its bare locators to `SW-LNJP-V04`. Earlier observations are written with their volume prefix.

**AFTER04 record defaults.** Every AFTER04 record has: continuity Japanese LN supplemental companion, admitted after V04 under the placement audit; witness and source unit `SW-LNJP-AFTER04`; diegetic interval from two days after the school festival to a winter holiday about four weeks later, before the winter break, with retrospective scenes about a year before the mission (prologue and first interlude), in Byron’s fourteenth, Glen’s fifteenth and Elliott’s seventh years, and two months after the black dragon; disclosure boundary AFTER04; created and last updated at the companion’s closure, 2026-10-14; no supersession unless stated. Its `obs.` numbers refer to the [IV -after- reading](../02%20Sequential%20Readings/SW_AFTER04_DEEP_READING.md#613-observation-register), meaning `SW-E-LNJP-AFTER04-<nnn>`, and its bare locators to `SW-LNJP-AFTER04`. A record resting on a retrospective scene says so; earlier observations are written with their volume prefix.

**V05 record defaults.** Every V05 record has: continuity Japanese LN main track; witness and source unit `SW-LNJP-V05`; diegetic interval from a week before the winter break to New Year’s Day, with a prologue more than half a year before the mission and a retrospective of Nero’s taming about half a year before it; disclosure boundary V05; created and last updated at V05 closure, 2026-10-14; no supersession unless stated. Its `obs.` numbers refer to the [V05 reading](../02%20Sequential%20Readings/SW_V05_DEEP_READING.md#612-observation-register), meaning `SW-E-LNJP-V05-<nnn>`, and its bare locators to `SW-LNJP-V05`. Earlier observations are written with their unit prefix.

**V06 record defaults.** Every V06 record has: continuity Japanese LN main track; witness and source unit `SW-LNJP-V06`; diegetic interval from before the solstice to the morning after the duel, about two and a half weeks into the new term; disclosure boundary V06; created and last updated at V06 closure, 2026-10-14; no supersession unless stated. Its `obs.` numbers refer to the [V06 reading](../02%20Sequential%20Readings/SW_V06_DEEP_READING.md#612-observation-register), meaning `SW-E-LNJP-V06-<nnn>`, and its bare locators to `SW-LNJP-V06`. Earlier observations are written with their unit prefix.

**V07 record defaults.** Every V07 record has: continuity Japanese LN main track; witness and source unit `SW-LNJP-V07`; diegetic interval from the forest day after the duel to early spring after Sheffield’s holiday, about six weeks, with retrospective scenes of Bartholomeus’s youth, Bridget’s childhood and the gardener’s memory of about ten years ago; disclosure boundary V07; created and last updated at V07 closure, 2026-10-14; no supersession unless stated. Its `obs.` numbers refer to the [V07 reading](../02%20Sequential%20Readings/SW_V07_DEEP_READING.md#612-observation-register), meaning `SW-E-LNJP-V07-<nnn>`, and its bare locators to `SW-LNJP-V07`. Earlier observations are written with their unit prefix.

**V08 record defaults.** Every V08 record has: continuity Japanese LN main track; witness and source unit `SW-LNJP-V08`; diegetic interval from the student assembly in the fifth week of Widdle to about two weeks before the Supreme Council, with retrospective chapters on Isaac Walker’s childhood and the substitution about ten years ago, and a prologue on the night after Venedict Rain’s arrest; disclosure boundary V08; created and last updated at V08 closure, 2026-10-14; no supersession unless stated. Its `obs.` numbers refer to the [V08 reading](../02%20Sequential%20Readings/SW_V08_DEEP_READING.md#612-observation-register), meaning `SW-E-LNJP-V08-<nnn>`, and its bare locators to `SW-LNJP-V08`. Earlier observations are written with their unit prefix.

**V09 record defaults.** Every V09 record has: continuity Japanese LN main track; witness and source unit `SW-LNJP-V09`; diegetic interval from the reveal to the council, about two weeks, then graduation and a coda to the summer about a year after graduation; disclosure boundary V09; created and last updated at V09 closure, 2026-10-14; no supersession unless stated. Its `obs.` numbers refer to the [V09 reading](../02%20Sequential%20Readings/SW_V09_DEEP_READING.md#612-observation-register), meaning `SW-E-LNJP-V09-<nnn>`, and its bare locators to `SW-LNJP-V09`. Earlier observations are written with their unit prefix.

**EXTRA09 record defaults.** Every EXTRA09 record has: continuity Japanese LN supplemental companion; witness and source unit `SW-LNJP-EXTRA09`; diegetic interval story by story, from about a year after Monica’s appointment to the summer after her move to Southerndoor, each placed by its own markers and none after V09’s last scene; disclosure boundary EXTRA09; created and last updated at the companion’s closure, 2026-10-14; no supersession unless stated. Its `obs.` numbers refer to the [IX -extra- reading](../02%20Sequential%20Readings/SW_EXTRA09_DEEP_READING.md#610-observation-register), meaning `SW-E-LNJP-EXTRA09-<nnn>`, and its bare locators to `SW-LNJP-EXTRA09`. Earlier observations are written with their unit prefix.

**V10 record defaults.** Every V10 record has: continuity Japanese LN main track; witness and source unit `SW-LNJP-V10`; diegetic interval from late summer, about two months after the move to Southerndoor, to the water-spirit festival on the last day of 秋巡月, with a coda about a month after the prison break and an interlude more than twenty years earlier; disclosure boundary V10; created and last updated at V10 closure, 2026-10-14; no supersession unless stated. Its `obs.` numbers refer to the [V10 reading](../02%20Sequential%20Readings/SW_V10_DEEP_READING.md#610-observation-register), meaning `SW-E-LNJP-V10-<nnn>`, and its bare locators to `SW-LNJP-V10`. Earlier observations are written with their unit prefix.

**V11 record defaults.** Every V11 record has: continuity Japanese LN main track; witness and source unit `SW-LNJP-V11`; diegetic interval from about two months after the prison break, through the fourth week of 秋中月, to the lecture in mid-冬招月, with an epilogue during Louis's leave and a secret episode in an earlier summer; disclosure boundary V11; created and last updated at V11 closure, 2026-10-14; no supersession unless stated. Its `obs.` numbers refer to the [V11 reading](../02%20Sequential%20Readings/SW_V11_DEEP_READING.md#610-observation-register), meaning `SW-E-LNJP-V11-<nnn>`, and its bare locators to `SW-LNJP-V11`. Earlier observations are written with their unit prefix.

**V12 record defaults.** Every V12 record has: continuity Japanese LN main track; witness and source unit `SW-LNJP-V12`; diegetic interval from the solstice holiday after the Highorn lecture through the New Year week to Mary's party the following week, with an interlude in the early summer before the prison break and a secret episode in early 冬招月; disclosure boundary V12; created and last updated at V12 closure, 2026-10-14; no supersession unless stated. Its `obs.` numbers refer to the [V12 reading](../02%20Sequential%20Readings/SW_V12_DEEP_READING.md#610-observation-register), meaning `SW-E-LNJP-V12-<nnn>`, and its bare locators to `SW-LNJP-V12`. Earlier observations are written with their unit prefix.

**ANOTHER-UPPER record defaults.** Every ANOTHER-UPPER record has: continuity Japanese LN supplemental prequel companion; witness and source unit `SW-LNJP-ANOTHER-UPPER`; diegetic interval from Louis's eleventh year in the northern brothel through his six Minerva years to his first month in the Magic Corps, with a prologue in his mid-twenties as head of the Corps and a secret episode after Carla's appointment, all before V01; disclosure boundary ANOTHER-UPPER; class REVEALED_NOT_NEW for every disclosure about the numbered track, which no record revises; created and last updated at the companion's closure, 2026-10-14; no supersession unless stated. Its `obs.` numbers refer to the [-another- (upper) reading](../02%20Sequential%20Readings/SW_ANOTHER_UPPER_DEEP_READING.md#610-observation-register), meaning `SW-E-LNJP-ANOTHER-UPPER-<nnn>`, and its bare locators to `SW-LNJP-ANOTHER-UPPER`. Earlier observations are written with their unit prefix.

**ANOTHER-LOWER record defaults.** Every ANOTHER-LOWER record has: continuity Japanese LN supplemental prequel companion; witness and source unit `SW-LNJP-ANOTHER-LOWER`; diegetic interval from the Nadin flood a little over three years after Louis's graduation, through the Sage selection about three years after the soirée, and the investiture, to his wedding half a year later and the honeymoon in Dangrots, with a secret episode in his early years as a Sage, all before V01; disclosure boundary ANOTHER-LOWER; class REVEALED_NOT_NEW for every disclosure about the numbered track, which no record revises; created and last updated at the companion's closure, 2026-10-14; no supersession unless stated. Its `obs.` numbers refer to the [-another- (lower) reading](../02%20Sequential%20Readings/SW_ANOTHER_LOWER_DEEP_READING.md#610-observation-register), meaning `SW-E-LNJP-ANOTHER-LOWER-<nnn>`, and its bare locators to `SW-LNJP-ANOTHER-LOWER`. Earlier observations are written with their unit prefix.

**Local identities at V01.** These keys resolve inspected identity only and are not global enrollments.

| Local key | Japanese name and aliases in V01 | Identity notes |
|---|---|---|
| sw.monica | モニカ・エヴァレット; 〈沈黙の魔女〉; cover name モニカ・ノートン; 同期殿, 子リス, ノートン会計 | One person under two names; the cover is known to her confidants only. |
| sw.felix | フェリクス・アーク・リディル; 第二王子; 生徒会長; マスター to Wildianu | Prologue watcher identification was inference only at V01; established from his own viewpoint at V02, SW-C-0006. |
| sw.louis | ルイス・ミラー; 〈結界の魔術師〉 | — |
| sw.cyril | シリル・アシュリー; 生徒会副会長; adopted son of the ハイオーン marquisate | — |
| sw.nero | ネロ; human-form alias バーソロミュー・アレクサンダー | Nature undisclosed. |
| sw.lynn | リィンズベルフィード; リン | Wind upper spirit. |
| sw.wildianu | ウィルディアヌ; ウィル | Water upper spirit contracted to Felix. |
| sw.isabelle | イザベル・ノートン; ケルベック伯爵令嬢 | — |
| sw.lana | ラナ・コレット | — |
| sw.elliott | エリオット・ハワード | — |
| sw.bridget | ブリジット・グレイアム | — |
| sw.neil | ニール・クレイ・メイウッド | — |
| sw.thornley | ヴィクター・ソーンリー | Removed from the school at V01. |
| sw.selma | セルマ・カーシュ | Removed at V01. |
| sw.aaron | アーロン・オブライエン | Removed at V01. |
| sw.rosalie | ロザリー・ミラー | — |

**Local identities added at V02.**

| Local key | Japanese name and aliases in V02 | Identity notes |
|---|---|---|
| sw.glen | グレン・ダドリー; 肉屋の倅 | Transfer student; apprentice mage. Identification as Louis’s disciple is inference only, SW-P-0001. |
| sw.casey | ケイシー・グローヴ; ブライト伯爵令嬢 | Also the prologue’s unnamed conspirator, identified by object, SW-C-0019. Removed from the school. |
| sw.claudia | クローディア・アシュリー; 〈歩く図書館〉 | Cyril’s adoptive sister; Neil’s fiancée. |
| sw.caroline | カロライン・シモンズ; ノルン伯爵令嬢 | The V01 staircase girl, first named in V02. To be expelled. *Corrected at V13, 2026-12-13:* her outcome is not told. Expulsion is what Cyril thinks fitting, and nothing is officially decided (V02 S20:E000279). |
| sw.maclaggan | ウィリアム・マクレガン; 〈水咬の魔術師〉 | Monica’s and Louis’s former Minerva teacher. |
| sw.lindsay | リンジー・ペイル | Dance teacher; Monica’s homeroom teacher after Thornley. |
| sw.boyd | カール・ボイド | Chess teacher. |
| sw.mary | メアリー・ハーヴェイ; 〈星詠みの魔女〉 | A Sage. |
| sw.mabel | メイベル・ヘインズ | Stage-effects lead. |
| sw.agatha | アガサ | Isabelle’s maid; also present in V01’s prologue. |
| sw.eliane | エリアーヌ; エリアーヌ・ハイアット | Felix’s second cousin; house given variously, V02 reading section 8.8. Not on stage. |
| sw.lionel | ライオネル | First prince. Not on stage. |
| sw.count-bright | ブライト伯爵 | Casey’s father. Not on stage except in memory. |
| sw.monica-father | モニカの父; named ヴェネディクト・レイン at V03 | Unnamed until V03, where his book names him, SW-C-0032. Known otherwise from memory and delirium. |
| sw.monica-uncle | 叔父 | Unnamed; the man in the V01 dream, SW-C-0003. |

**Local identities added at V03.**

| Local key | Japanese name and aliases in V03 | Identity notes |
|---|---|---|
| sw.bernie | バーニー・ジョーンズ; アンバード伯爵家の次男 | Minerva student and chess captain; the Minerva friend of V01–V02, SW-C-0027. |
| sw.rutherford | ギディオン・ラザフォード | Minerva professor; Monica’s laboratory head. In memory only. |
| sw.robert | ロベルト・ヴィンケル | Randall exchange student at the temple-affiliated academy. |
| sw.benjamin | ベンジャミン・モールディング | Serendia third-year; chess team. |
| sw.redding | レディング | Teacher of the temple-affiliated academy. |
| sw.pittman | ユージン・ピットマン | Minerva teacher; dead; his body was used to stage the impostor’s suicide, SW-C-0031. |
| sw.yuan | ユアン | Imperial agent; impersonated Pittman by body magic. Assigned names only as given in the text. |
| sw.heidi | ハイディ | Yuan’s pupil and partner. |
| sw.duke-clockford | ダライアス・ナイトレイ; クロックフォード公爵 | Felix’s maternal grandfather; first on stage at V03. |
| sw.bartholomeus | バルトロメウス; バルトロメウス・バール | Imperial craftsman; forger of the V02 crest. |
| sw.porter | ポーター; pen name ダスティン・ギュンター | Bookseller and novelist; friend of Monica’s father. |
| sw.doris | ドリス | Prostitute at Madam Cassandra’s house. |
| sw.cassandra | マダム・カサンドラ | Proprietor of the house. |
| sw.irene | アイリーン | Named in Felix’s dream as the mother of the boy addressed as Felix. Not on stage. |
| sw.felix-page | 従者の少年 | Felix’s attendant in Elliott’s memory and the page in Felix’s dream; whether these are one person is not stated. Unnamed. |
| sw.felix-friend | 友人 | The friend whose wish Felix pursues; presumed dead by Monica. Unnamed; no identity with any other key is asserted, SW-C-0022. |

**Local identities added at V04.**

| Local key | Japanese name and aliases in V04 | Identity notes |
|---|---|---|
| sw.hilda | ヒルダ・エヴァレット | Venedict Rain’s former assistant; Royal Magic Research Institute; Monica’s adoptive mother. |
| sw.matilda | マティルダ | Hilda’s housemaid. |
| sw.conrad | コンラッド・アスカム | Head of the magic-history club. |
| sw.ray | レイ・オルブライト; 〈深淵の呪術師〉 | Third of the name; head of the Albright house; a Sage. |
| sw.sylvia | シルヴィア・ノートン | Isabelle’s mother; wife of Count Kerbeck. |
| sw.henry | ヘンリー・ノートン | Isabelle’s younger brother. |
| sw.count-kerbeck | アズール・ノートン; ケルベック伯爵 | Named at V04; not on stage. |
| sw.myra | マイラ・ウェイン | Cyril’s mother. |
| sw.highorn | ハイオーン侯爵 | Claudia’s father; Cyril’s adoptive father. |
| sw.baron-collette | コレット男爵 | Lana’s father. |
| sw.baron-maywood | メイウッド男爵 | Neil’s father; a mediator. In Claudia’s memory. |
| sw.duke-leinbourg | レーンブルグ公爵 | Eliane’s father. |
| sw.albright-traitor | 裏切りの呪術師 | Unnamed; fled the Albrights ten years ago; serves a patron called 閣下; knew Venedict Rain. No identity with any other key is asserted, SW-C-0039. |
| sw.arthur | アルトゥール | Named by Yuan as a traitor whose work left a trace on Felix. Not on stage; identity withheld. |

**Local identities added at AFTER04.**

| Local key | Japanese name and aliases in AFTER04 | Identity notes |
|---|---|---|
| sw.byron | バイロン・ギャレット | Third-year; head of the magic-battle club; Sheila’s fiancé. |
| sw.sheila | シーラ・アシュバートン | Third-year; vice-head of the embroidery club; Byron’s fiancée. |
| sw.cecily | セシリー・スタンレイ | Head of the embroidery club; Wanda’s cousin. |
| sw.wanda | ワンダ・ウィルモット | Third-year; tore the grimoire page. |
| sw.lucile | ルシール | MacLaggan’s granddaughter, three or four years old. |
| sw.istreia | 地霊イストレイア | Mid-level earth spirit in rabbit form, contracted in Lucile’s family. |
| sw.count-dazvie | ダーズヴィー伯爵 | Elliott’s father; in the retrospective interlude and Elliott’s memory. |

**Local identities added at V05.**

| Local key | Japanese name and aliases in V05 | Identity notes |
|---|---|---|
| sw.bradford | ブラッドフォード・ファイアストン; 〈砲弾の魔術師〉 | A Sage; multi-reinforcement specialist. |
| sw.emmanuel | エマニュエル・ダーウィン; 〈宝玉の魔術師〉 | A Sage; enchanter and tool-maker; second-prince faction. |
| sw.raul | ラウル・ローズバーグ; 五代目〈茨の魔女〉 | A Sage; named, not on stage. |
| sw.dolly | ドリー | Bridget’s maid. |
| sw.reston | レストン | Leinbourg butler. |
| sw.barrow, sw.malet | バロー伯爵; マレ伯爵 | Falfolia envoys. |
| sw.albert | アルバート | Third prince, fourteen. |
| sw.patrick | パトリック | Albert’s attendant. |
| sw.seraphina | セラフィーナ | Bridget’s younger sister. |
| sw.hubert-dee | ヒューバード・ディー | Former Minerva student who pursued the Silent Witch; transferring to Serendia. |

**Identity disclosed at V05.** The key sw.albright-traitor is identified in the text as Barry Oates, who served at Leinbourg as the footman Peter Sams (ピーター・サムズ) and died by his own curse (V05 obs. 142, 147, 148). The patron 閣下 remains unidentified, SW-C-0039.

**Local identities added at V06.**

| Local key | Japanese name and aliases in V06 | Identity notes |
|---|---|---|
| sw.sandy | サンディ | Carrot farmer’s daughter, twelve; Monica Norton’s winter stand-in in Kerbeck. |
| sw.kerbeck-detective | 探偵 | Hired by an unnamed young lady to check Monica Norton; unnamed. |
| sw.ambrose | アンブローズ・クレイドル・リディル | The king; ill. |
| sw.wilma | ヴィルマ妃 | First queen; Lionel’s mother; a Randall princess. |
| sw.phyllis | フィリス妃 | Albert’s mother; allied with Clockford. |
| sw.carla | カーラ・マクスウェル; 〈星槍の魔女〉 | Former Sage; Louis’s senior; Magic Geography Society. |
| sw.ice-spirit | 氷霊 | An upper spirit in boy form that has forgotten its name. *V13 longitudinal reconciliation, 2026-12-06:* narrated as a boy (V06 S23:E000425), a small child with pale-gold hair and ice-blue eyes (V06 S24:E000400), speaking as わたし. Feminine English pronouns in readings are corrected by SW-ERR-0004 and SW-ERR-0011. The pale-gold hair shared with sw.bell-girl, sw.ria and sw.veronica is not evidence of identity. |
| sw.sezdio | セズディオ | Middle-rank earth spirit in wolf form. |
| sw.relva | レルヴァ | Fire upper spirit under the whistle. |
| sw.bestion | ベスティオン | Earth upper spirit under the whistle; named only. |
| sw.galanis | 〈偽王の笛ガラニス〉 | A speaking ancient tool, thought lost; held by Emmanuel. |
| sw.emmanuel-patron | あの方 | Emmanuel’s patron, who wants war; unnamed; no identity with any other key is asserted, SW-C-0053. |

**Identity notes extended at V06.** sw.raul, sw.lionel, sw.emmanuel and sw.hubert-dee are now on stage; sw.irene is named in narration as Felix’s mother, the queen who died soon after his birth (V06 obs. 043); sw.duke-clockford is named in narration as Darius Knightley (V06 obs. 024). The red-haired figure of V06 chapters three and four is linked to sw.hubert-dee by narration at V06 obs. 125. The unnamed old man of V06 chapter eight is placed as Emmanuel by the narration of the secret episode (V06 reading section 8.1). The friend in Felix’s memory who called him Ike is recorded under sw.felix-friend’s scope note only as a further unnamed appearance; no identity with sw.felix-friend or sw.felix-page is asserted, SW-C-0022.

**Local identities added at V07.**

| Local key | Japanese name and aliases in V07 | Identity notes |
|---|---|---|
| sw.isaac-walker | アイザック・ウォーカー; 殿下の従者 | The page in Bridget’s memory and the gardener’s account; blond, scarred over the right eye, from the east; died in a fire at Duke Clockford’s house about ten years ago, by the gardener’s account. No identity with sw.felix-page, sw.felix-friend or any other key is asserted, SW-C-0058. |
| sw.dr-arthur | アーサー先生 | Physician at Duke Clockford’s house before Sams; died in the same fire, by the gardener’s account. No identity with sw.arthur is asserted, SW-C-0058. |
| sw.marcy | マーシー | Former head maid at Clockford’s house; entered a convent after the fire. |
| sw.clockford-gardener | 庭師の老人 | Gardener at Clockford’s house for forty years. |
| sw.clockford-butler | 執事 | Butler at Clockford’s house. |
| sw.yuan-master | 我が君; 余 | Yuan’s master, a dark-haired man in his late twenties; unnamed. *Corrected at the V13 longitudinal reconciliation, 2026-12-06:* not unnamed; at V08 he names himself the sixteenth emperor Leonhardt Alois Maximilian Bernd Kreving (レオンハルト), the Black Lion Emperor (V08 obs. 054; 「第一六代皇帝レオンハルト」 V08 S14:E000366); see the identities disclosed at V08. |
| sw.dahmisch | ダーミッシュ | Head of the Imperial workshop where Bartholomeus and his sister trained. |
| sw.bart-sister | 妹 | Bartholomeus’s younger sister; arrested for forgery and, by hearsay, executed. *V07 record; the execution hearsay is false at V13:* she is カリーナ・バール, 〈神眼〉, pardoned and appointed by the emperor as one of the four imperial artisans and sent to Amberd, alive though Bartholomeus believes her executed (V13 obs. 007–018); alias sw.karina-baal. |
| sw.raul-sister | 姉; 四代目〈茨の魔女〉 by context | Raul’s elder sister, a former Thorn Witch; named only as his sister. |

**Identities disclosed at V07.** The key sw.ice-spirit is named in narration as Romaria (ロマリア), one of the three winter spirits of the legend (V07 obs. 068). The key sw.emmanuel-patron is identified with sw.duke-clockford by Emmanuel’s own usage of あの方 in V06 and V07 (V07 obs. 058; SW-C-0057). Neither identification is extended to 閣下 or the great noble, SW-C-0039.

**Local identities added at V08.**

| Local key | Japanese name and aliases in V08 | Identity notes |
|---|---|---|
| sw.arc | フェリクス・アーク・リディル (the original prince); アーク | The real second prince, Queen Irene’s son; frail, earth affinity; died by a fall from the roof about ten years ago. Distinct from sw.felix, the person who has borne the name since, SW-C-0063. |
| sw.colin | コリン | Isaac Walker’s baby brother; died in the dragon attack on Lugaroa. |
| sw.walker-parents | 父; 母 | Isaac Walker’s parents, a doctor and his wife in Lugaroa; killed in the dragon attack. |
| sw.labiana | ラビアナ司教 | A wealthy bishop; killed at Clockford’s order. |
| sw.rendula | レンデュラ | Wind spirit in bird form serving the emperor. |
| sw.esperne | エスペルネ | Wind spirit in bird form serving the emperor. |
| sw.lorna | シスター・ローナ | Head of the northern convent where Casey and Marcy lived. |
| sw.leonora | レオノーラ | Louis and Rosalie’s newborn daughter. |
| sw.clockford-father | 先代クロックフォード公爵 | Darius Knightley’s father; proposed peace in the war about fifty years ago and was killed by Ridill’s war party. |

**Identities disclosed at V08.** The narration discloses, from the person’s own memory, that sw.felix, the person on stage under the name Felix Arc Ridill since V01, is sw.isaac-walker, the page remade by body manipulation (V08 obs. 097, 147–150, 176; SW-C-0063). sw.felix-page is sw.isaac-walker (V08 obs. 219). sw.felix-friend is sw.arc (V08 obs. 115, 220). sw.irene is the mother of sw.arc. sw.arthur, Yuan’s Artur, is sw.dr-arthur, killed by Clockford (V08 obs. 037, 121, 156). sw.yuan-master is the emperor Leonhardt Alois Maximilian Bernd Kreving (レオンハルト), called the Black Lion Emperor (V08 obs. 054). sw.wildianu was sw.irene’s contract spirit, given by sw.arc to sw.isaac-walker, who contracted it (V08 obs. 141, 160–165). sw.marcy left after the prince’s death, hid in the northern convent and died of pneumonia the year before (V08 obs. 238, 239). The patron 閣下 remains unidentified, SW-C-0039.

**Local identities added at V09.**

| Local key | Japanese name and aliases in V09 | Identity notes |
|---|---|---|
| sw.annie | アニー | Village girl who brought Monica food at the hut. |
| sw.barrel | バーレル伯爵 | A count at the Supreme Council whose blood was used in the chalice demonstration. |
| sw.barrel-son | 書記官 | Count Barrel’s son, a clerk. |
| sw.ana | アナ | Glen’s younger sister. |
| sw.betty | ベティ | Glen’s younger sister. |
| sw.clockford-wife | 妻 | Clockford’s wife, of an impoverished noble house; killed by an assassin sent by Ridill nobles, by Mary’s account. |

**Identity notes extended at V09.** sw.felix (Isaac Walker) is recognized by the king by his own name and is Duke of Erin under the prince’s name (V09 obs. 106, 164). The patron 閣下 is not named in V09; the narration states Clockford was behind Sams’s Leinbourg dragon (S18:E000522), SW-C-0039.

**Local identities added at EXTRA09.**

| Local key | Japanese name and aliases in EXTRA09 | Identity notes |
|---|---|---|
| sw.hilda-ally | 男 (unnamed) | A tired middle-aged authority of the physicians’ association, trusted by the Mage Guild; helped Hilda escape with the chalice design. Not named. |
| sw.samus-horaceson | 〈水鏡の魔術師〉サムス・ホレイソン | A dead upper mage whose mirror was donated to Serendia; his water spirit slept in a hidden contract stone. |
| sw.loom-spirit | 風の精霊 (in a puppy) | A weak wind spirit possessing a puppy; sent to Minerva. |

**Identity notes extended at EXTRA09.** The fiancé of Mary’s first prophecy is sw.duke-clockford by the joined record (EXTRA09 obs. 151, 152; V08 obs. 294). The design materials give sw.duke-clockford a personal name, ダライアス・ナイトレイ, as paratext only; 閣下 is not used and remains unidentified by name, SW-C-0039. The prequel figures on the design pages are not entered as identities.

**Local identities added at V10.**

| Local key | Japanese name and aliases in V10 | Identity notes |
|---|---|---|
| sw.darrell-horace | ダレル・ホーリス | Neigal escapee, prisoner 1713; expelled prodigy; spirit researcher. |
| sw.rick-horace | リック・ホーリス | Darrell's younger brother, eleven; substitute contract stone for Ruferno; Flax Company member. |
| sw.ruferno | ルーフェルノ | Ocean-born higher water spirit; Darrell's partner; sealed in a stone. |
| sw.hans | ハンス | Brendan's servant, thirteen; former pickpocket. |
| sw.brendan-autred | ブレンダン・オートレッド | Knight; Irene's former escort; steward to the Duke of Erin. |
| sw.woodman | ウッドマン | Named among physicians'-association proposers of the penalty change; not identified with sw.hilda-ally. |
| sw.owen-wright | オーエン・ライト | Captain of the Magic Corps first unit; Louis's Minerva friend. |
| sw.adolf-farron | 〈風の手の魔術師〉アドルフ・ファロン | Former Sage candidate; Neigal escapee; enemy of Louis. |
| sw.cyril-father | ウェイン | Cyril's birth father, by a remark Cyril remembers. |
| sw.vilma | ヴィルマ | Queen; princess of Randall; Lionel's mother. |

**Identity notes extended at V10.** sw.wildianu served sw.irene as the maid ディアナ and uses the alias ウィルフレッド・フォレスター (V10 obs. 024, 068, 167). sw.irene is Irene Knightley, Clockford's daughter, who married the king and died bearing the second prince (V10 obs. 025, 027). sw.rosalie and sw.leonora are named in V10 narration as Louis's wife and daughter (V10 obs. 177).

**Local identities added at V11.**

| Local key | Japanese name and aliases in V11 | Identity notes |
|---|---|---|
| sw.ugo-galletti | ウーゴ・ガレッティ | Bradford's apprentice; intermediate mage from Alpatra; sensing and support. |
| sw.baldia | バルディア侯爵 | Southern marquess of the war party; Isaac's backer from the assassination plan. |
| sw.malle | マレ伯爵 | Falfolian count; admirer of Felix. Named only. |
| sw.black-lion-emperor | 黒獅子皇 | The Empire's ruler as named by Isaac and Baldia; not identified with any earlier record. *Corrected at the V13 longitudinal reconciliation, 2026-12-06:* the same person as sw.yuan-master from V08 (V08 obs. 054; 「世に言う黒獅子皇とは余のことである」 V08 S14:E000366; see the identities disclosed at V08); sw.yuan-master is the primary key and sw.black-lion-emperor its alias, under the convention used for sw.wilma and sw.vilma. |
| sw.valmberg-margrave | ヴァルムベルク辺境伯; 西の戦狼 | Imperial western margrave of the war fifty years ago; now succeeded by a grandson. Named only. |
| sw.rebecca-roseburg | レベッカ・ローズバーグ; 初代〈茨の魔女〉 | Raul's ancestor; author of 『終焉招く黒』. Historical. |
| sw.birdland-verde | バードランド・ヴェルデ; 〈治水の魔術師〉 | Former Sage; Rosalie's father. Named only. |
| sw.graham-sanders | グレアム・サンダーズ; 〈雷鳴の魔術師〉 | Former Sage; record dragon-slayer; his apprentice is rising. Named only. |
| sw.bell-girl | Unnamed; first person ぼく | Pale-gold-haired girl of non-human nature; maker and giver of the bell. Name withheld. |
| sw.sloth | スロース | The girl's tall companion. |
| sw.vanessa-dee | ヴァネッサ・ディー; née ファイアストン | Hubert's mother; Bradford's sister; head of the Dee house in fact. |
| sw.percy-dee | パーシー・ディー | Hubert's father. |

**Identity notes extended at V11.** sw.raul-sister is named メリッサ・ローズバーグ, the fourth Thorn Witch, deposed (V11 obs. 040, 047). sw.highorn is named ヴィセント・アシュリー (V11 obs. 080). sw.doris is the object of Baldia's infatuation (V11 obs. 074). sw.rosalie was born ロザリー・ヴェルデ, a Minerva classmate of Louis and Adolf and a Corps doctor (V11 obs. 125, 145). sw.byron is a married Corps member under Owen (V11 obs. 093). sw.conrad studies at Cresburn (V11 obs. 197). sw.bernie, as Earl of Amberd, manages the black chalice's rights (V11 obs. 225). sw.adolf-farron studied in MacLaggan's laboratory (V11 obs. 139). sw.carla is Louis's senior sister-apprentice (V11 obs. 012).

**Local identities added at V12.**

| Local key | Japanese name and aliases in V12 | Identity notes |
|---|---|---|
| sw.norman | ノーマン | Sechen orphan; self-taught remote caster; Hubert's apprentice; recommended to Minerva. |
| sw.simon | サイモン | Sechen's village head by rotation; woodcarver. |
| sw.sechen-villagers | ゴードン, ジェフリー, グレッグ, ライラ | Villagers who played the Witch or the villain. |
| sw.ryud-klaasen | リュド・クラーセン | Last Neigal escapee; maker of 水霊の至高; from Randall. Named only. |
| sw.samuel-sloth | サミュエル・スロース | Disgraced Randall knight of an enchantment family; drug dealer by report. Named only; not identified with sw.sloth. |
| sw.kayan | 炎霊カヤン | Calendar fire spirit; once the eggshell spirit; devoured before the prison break. |
| sw.winter-ice-spirit | 氷霊; first person ぼく | Ice spirit in a white dress with an ice bell; devoured Kayan. Identity with sw.bell-girl implied, not stated. |
| sw.frauliseel | フラウリシェル | The ice Spirit-King, as invoked by the ice spirit. Named only. |
| sw.henrik-blanke | ヘンリック・ブランケ | Margrave of Valmberg; swordsman. |
| sw.frieda-blanke | フリーダ・ブランケ | Henrik's sister; Ray's fiancée. |
| sw.adeline | アデライン・オルブライト; 二代目〈深淵の呪術師〉 | Ray's grandmother; head of the house in fact. |
| sw.ray-parents | Ray's mother and father | Dead in a curse runaway; the mother cursed herself, by Mary's account. |
| sw.aurelia | オーレリア・ハーヴェイ | Marquess Bellsting's daughter; Mary's niece; in marriage talks with Cyril. |
| sw.curtis | カーティス・アシュリー | Highorn's nephew. |
| sw.bellsting | ベルスティング侯爵 | A priestly marquess linked to the Ashleys and Mary. Named only. |
| sw.einhard-berger | アインハルト・ベルガー | An imperial suitor of Frieda. Named only. |

**Identity notes extended at V12.** sw.valmberg-margrave is named テオドール・ブランケ, sword-saint, Frieda's grandfather (V12 obs. 129, 131). sw.nero's alias バーソロミュー・アレクサンダー is used by an unnamed gold-eyed man at Monica's house (V12 obs. 214–216). sw.lynn is, by context, the passing wind spirit (V12 obs. 061, 118). sw.bradford is Hubert's uncle (V12 obs. 134). sw.carla is absent on a family matter (V12 obs. 182).

**Local identities added at ANOTHER-UPPER.**

| Local key | Japanese name and aliases in ANOTHER-UPPER | Identity notes |
|---|---|---|
| sw.shona | ショーナ | Brothel woman from the south; gave Louis his first jam; died. |
| sw.kirsch | カーシュ | Miserly owner of the Dangrots brothel; taught Louis letters and accounts. |
| sw.vivian | ヴィヴィアン | Senior brothel woman who saw Louis off. |
| sw.terence-abernathy | テレンス・アバネシー | Louis's first assigned roommate; Adolf's follower. |
| sw.goa | ゴア | Owner of the Raglisgilbe diner where Louis worked; Sally's father. |
| sw.rou | ロウ | Goa's childhood friend and helper at the diner. |
| sw.sally | サリー | Goa's daughter, a year older than Louis; married in Louis's high-2 year. |
| sw.majer | クラリス・メイジャー; 〈結界の魔女〉 by Louis's naming | Minerva barrier teacher; the Water-Mirror Mage's disciple; retired. |
| sw.horaceson | サムス・ホレイソン; 〈水鏡の魔術師〉 | Barrier master; maker of the battle barrier; dead before Louis's middle-3 festival. Named only. |
| sw.remington | レミントン | Minerva headmaster in Louis's time. |
| sw.sorrow | ソロウ | Minerva magic-battle teacher. |
| sw.allison | アリスン | Minerva law teacher with a laboratory. |
| sw.redmond | レドモンド | Minerva magical-biology teacher with a laboratory. |
| sw.nate-wall | ネイト・ウォール | Lionel's attendant and guard; Queen Vilma's man. |
| sw.sabrina-roseberg | サブリナ・ローズバーグ; 三代目〈茨の魔女〉 | A Sage of Louis's school years. Named only. |
| sw.sonia | ソニア | Rosalie's medical-school classmate. |
| sw.dangrots | ダングローツ (place) | Louis's northern home village; recorded as a place key only. |

**Identity notes extended at ANOTHER-UPPER.** sw.rutherford was the Rock-Cavern Mage (〈岩窟の魔術師〉), captain of the Royal Knights' mage unit, with the earth Spirit-King; the epithet in V12's sword-saint passage (V12 obs. 131) is thereby attached to him (obs. 104, 105). sw.maclaggan's water Spirit-King is named ルルチェラ (obs. 195). sw.rosalie is Rosalie Verde in her school years (obs. 061, 113, 114). sw.adolf-farron is Louis's Minerva classmate and Clockford's chosen candidate (obs. 070, 215). sw.owen-wright is Louis's Minerva roommate (obs. 040). sw.lionel is on stage (obs. 166–174). sw.carla becomes a Sage after Louis's graduation (obs. 215). sw.duke-clockford's personal name ダライアス・ナイトレイ is given in narrative (obs. 215). sw.raul appears as a child of six or seven (obs. 147). sw.graham-sanders is the oldest Sage of Louis's school years (obs. 154). sw.wilma and sw.vilma both fit the queen named by Nate (obs. 173); they are not merged. sw.woodman is Minerva's resident physician (obs. 118); no identity with sw.hilda-ally is asserted.

**Local identities added at ANOTHER-LOWER.**

| Local key | Japanese name and aliases in ANOTHER-LOWER | Identity notes |
|---|---|---|
| sw.anderson | アンダーソン | Magic Corps vice-head under Louis. |
| sw.hauser | ハウザー | Senior Corps infirmary doctor. |
| sw.wise | ワイズ | Corps First Unit captain. |
| sw.trajet | トラジェット | Neutral Mage Guild executive; liaison with the Corps. |
| sw.winston-barrett | ウィンストン・バレット; 〈飛翔の魔術師〉 | Long-distance flight record holder; withdrew from the Sage selection. |
| sw.clarence-hall | クラレンス・ホール | Mary's disciple; ran the selection battle. |
| sw.baries | バリエス侯爵 | Soirée host; ore for magic tools. Named only. |

**Identity notes extended at ANOTHER-LOWER.** sw.louis became Corps head and the Barrier Mage after the Nadin flood, a Sage with sw.monica, and married sw.rosalie (obs. 013, 156, 165). sw.lynn is the wind upper spirit リィンズベルフィード, contracted with Louis to be near sw.carla and loving an unnamed human (obs. 050, 095). sw.glen was a Minerva student whose runaway destroyed Rutherford's laboratory, then Louis's apprentice (obs. 038–041). sw.bernie appears as バーニー・ジョーンズ guiding sw.monica at Minerva (obs. 046). sw.monica is fifteen at the selection and a Sage with Louis (obs. 064, 156). sw.adolf-farron, the Wind-Hand Mage, is arrested for attempted murder (obs. 155). sw.owen-wright is First Unit vice-captain (obs. 075). sw.felix appears at twelve or thirteen with sw.elliott (obs. 031, 036). sw.adeline retired for sw.ray; sw.sabrina-roseberg died; sw.raul-sister held the seat briefly; sw.raul succeeded at sixteen (obs. 069). sw.graham-sanders and sw.birdland-verde retired together (obs. 143, 156). sw.woodman lobbies for deregulating body-manipulation magic (obs. 029); no identity with sw.hilda-ally is asserted.

**Local identities added at V13.**

| Local key | Japanese name and aliases in V13 | Identity notes |
|---|---|---|
| sw.clifford-anderson | クリフォード・アンダーソン; クリフ | Lana's childhood friend, four years older; son of sw.wesley-anderson; Flax Company secretary by her father's letter. |
| sw.wesley-anderson | 運送王ウェズリー・アンダーソン | Head of the Anderson Company; refused a peerage; friend of Lana's father. Named only. |
| sw.karina-baal | 〈神眼〉カリーナ・バール | One of the emperor's four artisans, 帝国魔導十字炎天四魔匠; sent to Amberd. sw.bartholomeus's younger sister by the character list; implied by the surname and her recognition of his signature (obs. 176, 368). Alias of sw.bart-sister (V07), the primary key; see the identity notes extended at V13. |
| sw.kollwitz | 〈妖精の指〉ヘルムフリート・コルヴィッツ | One of the four artisans; lace genius; maker of Kollwitz lace. |
| sw.tsetsilia | ツェツィーリア | The emperor's sister; secretly betrothed; groom unnamed. |
| sw.warren-seymour | ウォーレン・シーモア | Son of sw.seymour; Lana's rival suitor and contest opponent. |
| sw.seymour | シーモア理事 | Southerndoor guild director; head of the Seymour Company. Personal name not given. |
| sw.pollock | ポロック | Veteran embroiderer at Flax; led the strike. |
| sw.anthony | アントニー | Foreign traveller, elder brother; a Randall knight in disguise; ice magic sword. |
| sw.theodor | テオドール | Foreign traveller, younger brother; a Randall knight in disguise; named for the sword-saint Theodor Blanke (sw.valmberg-margrave). Distinct from sw.theodore. |
| sw.theodore | セオドア | Self-styled biologist near thirty; owner of the sealed jewel box. Origins withheld. |
| sw.veronica | ヴェロニカ | Ice upper spirit contracted to sw.samuel-sloth through a violet-stoned bracelet; poses as his pistol-carrying bodyguard. |
| sw.ria | リア; first person ぼく | Child-form ice spirit with a replica of 冬精霊の氷鐘; by Veronica's reply (S26:E000558) her wish is eternal winter, a strong inference. Identity with sw.bell-girl a strong inference; with sw.winter-ice-spirit implied; the chapter-five girl (obs. 111–121) recorded under this scope note as a strong inference. Not merged. |
| sw.michel | ミシェル | Employee of Sloth's shop, a veiled dancer; urged Monica to flee. Identity with the Randall knights' brother inside is a strong inference only (obs. 322); the card does not confirm it. |
| sw.mrs-knowles | ノールズ夫人 | Monica's elderly neighbour in Southerndoor. |
| sw.tyler | タイラー子爵 | Mine-owning viscount at the exhibition party. Named only. |

**Identity notes extended at V13.** sw.bart-sister (V07) is identified at V13 as カリーナ・バール: the sister Bartholomeus believes executed is named in the prologue as a forger 「贋作職人カリーナ・バール」 (S11:E000263), pardoned and appointed by the emperor (obs. 007–012), and recognizes his signature (obs. 176); the character list states the kinship (obs. 368). Following the convention used for sw.wilma and sw.vilma, sw.bart-sister is the primary key and sw.karina-baal its alias; neither key is deleted. sw.bart-sister's V07 description ("arrested for forgery and, by hearsay, executed") is kept as the V07 record; its hearsay of execution is false at V13 (proposed current description in section J). *Corrected at the V13 longitudinal reconciliation, 2026-12-06 (SW-ERR-0012; SW-K-0187):* the note read "No identity between her framer and sw.dahmisch is asserted." Her framer, the head of the workshop where her brother worked (V13 S11:E000043, E000105), is by strong inference sw.dahmisch (V07 S13:E000060–E000066), the head Bartholomeus accused and struck (V07 S13:E000084–E000090; V03 obs. 124), and the workshop head who, he says at V13, made her forge (V13 S17:E000227, E000259); no merge is needed, because the framer has no separate key. sw.cyril-father is named セシル・ウェイン (obs. 309); ウェイン is the surname; by a stranger's report he knew him at university (S25:E001174); Cyril remembers the family in アシェンダルテ. sw.black-lion-emperor is sw.yuan-master: the new Black Lion emperor names himself Leonhardt (obs. 007, 012). *V13 longitudinal reconciliation, 2026-12-06:* the identity already holds from V08 obs. 054 (see the identities disclosed at V08). sw.samuel-sloth harbours sw.ryud-klaasen (obs. 316); the identity of sw.sloth (V11) with sw.samuel-sloth is a strong inference and the keys are not merged. The V13 reading uses the English form Lude Klasen for sw.ryud-klaasen. sw.raul-sister holds the title of the Sage dismissed fastest (obs. 283). sw.bartholomeus's surname is バール (obs. 176). sw.claudia is married to sw.neil, is with child and knows Monica's circumstances (obs. 360, 366). sw.bridget is the diplomatic secretary ブリジット・グレイアム working with sw.neil (obs. 365). The Cresburn exhibit leader コンラッド・アスカム (obs. 206) is recorded under sw.conrad's scope note. Romaria (sw.ice-spirit), sw.ria and sw.veronica are distinct.

**Identity notes reconciled at completion, 2026-10-14.** The [longitudinal reconciliation](SW_LONGITUDINAL_RECONCILIATION.md), section 4, finds that sw.wilma and sw.vilma are one person, the first queen, Lionel's mother and a Randall princess. sw.wilma is the primary key and sw.vilma its alias; neither key is deleted. sw.ice-spirit (Romaria, V07 obs. 068) and sw.winter-ice-spirit (V12) are distinct and are not merged. sw.winter-ice-spirit and sw.bell-girl remain two keys with an implied, not stated, identity. Products use the English forms Bernie, Isabelle and Roseburg for sw.bernie, sw.isabelle and the house of sw.raul; the readings' variants Barney, Isabel and Roseberg are recorded there and not corrected in the frozen readings.

The AFTER04 retrospective interlude also shows a 従者の少年 serving the child Felix at Duke Clockford’s house. It is recorded under sw.felix-page’s scope note only as a further appearance of an unnamed attendant; whether it is the same person is not stated, SW-C-0022.

## 1. Character state and speech — SW-S

Owns source-bearing character changes, role constraints, ordinary behavior, self-conception and written-speech conditioning.

Fields: local key; name/title/address alias and scope; state before; represented perception/appraisal/affect; options; action/speech; consequence; state after; change kind; persistent feature; persona/private distinction; audience/recipient; register/address/silence feature; diagnostic ordinary-life basis.

Change kinds: DISPOSITION_CHANGE, KNOWLEDGE_CHANGE, ROLE_CONTEXT_CHANGE, RELATIONSHIP_CHANGE, REVEALED_NOT_NEW, UNRESOLVED. A knowledge-change summary links to SW-K for proposition ownership. A relational effect links to SW-R.

*Schema extension, 2026-10-14.* The paragraph above is the original vocabulary, kept as written. The character-state audit found that rows from IV -after- onward had drifted to terms outside it. DEVELOPMENT, in particular, was the readings' section heading copied into the Kind column, and it carried ten different senses. From 2026-10-14 each row takes one primary kind, optionally followed by one qualifier.

- DISPOSITION_CHANGE: how the character habitually perceives, appraises or responds changes in this unit, for example a fear overridden, help asked for or an anger named. It requires a before-state recorded in an earlier row or stated here, and the occasion in this unit.
- GOAL_CHANGE: what the character is trying to bring about, or the priority between aims, changes in this unit. It is shown by a stated aim, vow or resolve, or by a choice of one aim over another. Manner may stay the same while the aim changes. If both change, take the one the reading foregrounds and name the other in the state field.
- CAPACITY_CHANGE: a new or extended ability, technique or skill is first shown in this unit. It implies no change of disposition. Magic-theoretic content is owned by SW-W; link it.
- KNOWLEDGE_CHANGE: the character comes to know, suspect or lose a proposition. The proposition is owned by SW-K; link it.
- ROLE_CONTEXT_CHANGE: office, title, cover, residence or situation changes, altering what the character must or may do, usually by another's decision or an institutional act.
- RELATIONSHIP_CHANGE: the character's stance toward a named person changes, shown by an act or speech addressed to that person. The directional record is owned by SW-R; link it.
- PERSISTENCE: no change. A state already recorded in an earlier row is shown again in new circumstances or new acts. Link the earlier row.
- REVEALED_NOT_NEW: no change in this unit. A state, trait or history that held earlier is disclosed here for the first time, including any retrospective scene. When the scene's time differs from the unit's frame, say so in the state field.
- UNRESOLVED: the unit gives evidence of a state or change whose nature the reading declines to determine, such as a feeling left unnamed or a motive withheld. Name the open question, with its SW-P number if any, in Rival; uncertainty. A change whose kind is clear but whose cause is not shown is not UNRESOLVED: give its kind and write "mechanism not shown" in Process.

Qualifiers, written after a comma:

- provisional: the change is shown only in this unit's situations, and its generality is untested. Name the test or the SW-P.
- partial: the change holds in some domains and not in others. Name both in the state field.
- cumulative: the change is stated or completed here but was caused across earlier units. Link the earlier rows.
- unaware: with KNOWLEDGE_CHANGE only. The subject does not register the change.
- internal: KIND: with REVEALED_NOT_NEW only. The retrospective scene contains a change of that kind within its own time, and the Process field gives that chain. This keeps the unit defaults that fix prequel and collection records as REVEALED_NOT_NEW.

DEVELOPMENT is not a kind. A change that runs across units is an arc: record each unit's step under its own kind and link the arc's claim, for example SW-C-0084.

**Process and uncertainty fields.** Write the chain as perception → appraisal/affect → options → act/speech → consequence, with "not shown" for any link the reading does not support. Several chains may be given, each with a short label, separated by semicolons. Write "—" only where no chain applies, as in a backstory fact or a list of attributes with no decision. Never use "—" for a change row or where the mechanism is unknown; write "mechanism not shown". In Rival; uncertainty write "R: … U: …" from the reading's alternative readings, evaluations and absences, or "R: none given. U: none material." Add links to the SW-C, SW-R, SW-K or SW-P records that carry the mechanism or the open question. "Keep." and "Keep thin." are editing notes, not values.

**Rows written before this extension** keep their recorded kinds unless the audit register below lists a correction. They are read as follows: DEVELOPMENT means listed among the reading's developments for the unit, kind not analysed; CONTEXT_CHANGE means ROLE_CONTEXT_CHANGE; "capacity extended" means CAPACITY_CHANGE; ", provisional", ", partial" and " (unaware)" are qualifiers; a compound such as "REVEALED_NOT_NEW; KNOWLEDGE_CHANGE" means the second kind, with the disclosure in the state field. A bare "—" or "Keep." in an older row is not evidence that no mechanism or rival exists. Consult the unit's reading, sections 6 to 8.


Records at V01:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0001 | sw.monica | Baseline at entry: recluse by preference; underfed; numbers as work and comfort; believes herself a makeweight Sage. | REVEALED_NOT_NEW | Legend heard → stomach pain, sweat → hide → stammered evasions → secret kept by others’ assumptions. | Public legend vs private recluse; polite stammer to humans, plain to Nero. | 004, 005, 006, 013, 016 | NP, CRB | R: preference for solitude rather than fear. U: none material. |
| SW-S-0002 | sw.monica | Chantless casting understood as avoidance turned mastery; can only cast silently, so any magic exposes her. | REVEALED_NOT_NEW | Exam fear → cannot chant → remove the chant → mastery → title. | Constraint operates at school in every scene. | 007, 008, 033 | NP | R: talent independent of cause. U: deeper origin, see SW-S-0004. |
| SW-S-0003 | sw.monica | Pain, fear or exposure produce absorption in numbers. | REVEALED_NOT_NEW | Threat or pain → fear → numerical refuge → reduced awareness → comic or productive outcome. | Song series, lashes, ledgers; narrated in hiragana once. | 014, 037, 071, 072, 085 | NP | R: habit of mind only. U: none; narrator states it. Links SW-C-0002. |
| SW-S-0004 | sw.monica | Associative evidence of past harm: dream of a drinking man, a bottle and a silence rule; head-covering flinch; fear of an adult male form; rank makes truth; refusal to let others be falsely accused. | REVEALED_NOT_NEW; UNRESOLVED | Raised hand → expects a blow → covers head; injustice to another → forces speech. | Not narrated as memory, only as dream and reflex. | 037, 040, 057, 058, 059 | SI, UQ | R: dream distortion and startle. U: who, when, how often. Links SW-C-0003. |
| SW-S-0005 | sw.monica | From reflexive nod and failed greeting to thanks, requests, chosen tasks, a completed false-name introduction, an accusation, plain speech to a friend. | DISPOSITION_CHANGE, provisional | Repeated: fear → recalled duty or care → speech act forced out → recognized or rebuffed. | Fluent with non-humans, in proof, in anger at formulas, in writing; breaks on self-reference. | 041, 045, 053, 059, 087, 104, 112, 114, 115 | OTE | R: role pressure, not disposition. U: generalization to strangers untested; SW-P-0012. |
| SW-S-0006 | sw.monica | Hermit Sage → student Monica Norton under Kerbeck cover → council treasurer with public badge. | ROLE_CONTEXT_CHANGE | Coerced acceptance → cover lived → competence displayed → appointment she cannot refuse. | Cover known to confidants; badge as public marking. | 011, 012, 074, 075, 084, 114 | OTE | R: none. U: none. |
| SW-S-0007 | sw.monica | Learns that an authority can investigate instead of deferring to rank. | KNOWLEDGE_CHANGE | Expected rank to decide → Cyril’s inquiry → surprise. | — | 058, 091 | OTE, NP | R: Cyril is an exception. U: whether expectation generalizes. Links SW-K-0014. |
| SW-S-0008 | sw.monica | Self-worth unchanged: cannot be proud; talent is a curse that took father and friend; claims no attachment to people while acting on attachments. | UNRESOLVED | Praise or challenge → refusal of pride; others’ need → anonymous care. | Report reduces achievements to “various things happened”. | 026, 066, 089, 090, 093, 101, 115 | CRB, NP | R: accurate self-report about romance only. U: father’s case. Links SW-C-0014. |
| SW-S-0009 | sw.felix | Public persona of perfect courtesy and command; private 僕, game vocabulary, life as remainder; wish withheld. | REVEALED_NOT_NEW | — | 私 public, 僕 private; さて as dominance. | 020, 023, 062, 078 | OTE, NP | R: affectation. U: reason for the remainder. |
| SW-S-0010 | sw.felix | Strategic actor: year-long trap for Aaron; key test; lies to council and to Elliott; destroyed Louis’s brooch; hides magic literacy and spirit. | REVEALED_NOT_NEW | Threat or puzzle → test or trap → concealment. | Kindness and calculation coincide in act. | 069, 074, 077, 079, 121 | OTE | R: prudent ruler-in-training. U: aims. |
| SW-S-0011 | sw.felix | Model of Monica: not a civilian; purpose unknown; too incompetent to be the king’s; amusing because indifferent to him. | KNOWLEDGE_CHANGE | Observes oddities → tests → appoints to keep near. | Pet lexicon toward her. | 063, 069, 078 | OTE | R: interest beyond the game. U: open. Links SW-K-0004. |
| SW-S-0012 | sw.felix | Rapt devotion to the Silent Witch in the abstract. | REVEALED_NOT_NEW | — | Warms and flushes describing her. | 003, 024, 122 | OTE, SI | R: idealization only. U: watcher identity, SW-C-0006. |
| SW-S-0013 | sw.cyril | Loyal to Felix to the point of violence; scrupulous procedure; needs recognition; adopted, with an unsaid sentence to his mother. | REVEALED_NOT_NEW | Disrespect to Felix → rage; injury → care first; incident → inquiry. | 私; stiff archaic register; hyperbolic oaths. | 057, 080, 091, 095, 096 | NP, OTE | R: none. U: object of elided wish. |
| SW-S-0014 | sw.cyril | Memory altered after noticing the slant; constitution crisis from brooch malfunction; treated without knowing it; remembers a monster. | KNOWLEDGE_CHANGE (unaware) | Notices evidence → erased → crisis → exhausted by an unknown mage. | — | 081, 098, 099, 103 | OTE, NP | R: none. U: whether memory returns. |
| SW-S-0015 | sw.cyril | Toward Monica: hostility for disrespect → professional recognition; private unverified suspicion from her hand. | RELATIONSHIP_CHANGE | Work observed → judgment revised → introduces her by office. | Office title ノートン会計. | 080, 111, 114 | OTE, SI | R: curiosity only about the hand. U: what he concludes. Links SW-R-0011. |
| SW-S-0016 | sw.louis | Coercive politeness; mock-scriptural motto; ear-pinching; doting husband. | REVEALED_NOT_NEW | Need → coerce with charm and threat. | 私; 同期殿; imperatives under pressure. | 009, 010, 011, 094 | OTE | R: none. U: none. |
| SW-S-0017 | sw.louis | Beaten by Monica at selection; regards her as a monster in power; wants her confident; reads the order as surveillance; planted a disciple. | REVEALED_NOT_NEW | — | Private candour with Lynn. | 116, 117, 118, 119 | CRB | R: self-serving memory. U: examiners’ view. Links SW-C-0017. |
| SW-S-0018 | sw.nero | Talking familiar; reads novels; senses magic; shapeshifts; strong; dislikes cold; knows her fear responses; hides the kiss from her; vows to protect her. | REVEALED_NOT_NEW | — | オレ様; garbles human names. | 041, 072, 076, 102 | OTE, CRB | R: none. U: nature, SW-C-0013. |
| SW-S-0019 | sw.isabelle | Brave heir in the prologue; theatrical villainess; devoted collaborator; effective tactician. | REVEALED_NOT_NEW | — | わたくし; お姉様; persona switching. | 018, 019, 025, 128 | OTE | R: none. U: none. |
| SW-S-0020 | sw.lana | Brusque new-money baron’s daughter, herself mocked; becomes Monica’s first friend. | RELATIONSHIP_CHANGE | Scorn → grooming → shared wound → apology → pride. | わたし; 貴女 → モニカ. | 031, 046, 047, 083, 112 | OTE | R: uses Monica as audience. U: low. |
| SW-S-0021 | sw.thornley | Contemptuous elite teacher; wounded by Monica’s published work; organized embezzlement; used restricted magic; removed. | ROLE_CONTEXT_CHANGE | Exposure threat → erase witnesses → confronted → sealed in dream. | たまえ/かね register. | 029, 051, 104, 105, 107, 108, 109 | OTE, CRB | R: none. U: none material. |
| SW-S-0022 | sw.elliott | Vigilant guard of Felix; trap-setter; contempt for presumptuous commoners; unaccepting of Monica. | REVEALED_NOT_NEW | — | 俺; flippant over contempt. | 036, 061 | OTE | R: none. U: none. |
| SW-S-0023 | sw.bridget | Cold, exacting, strikes Monica with a fan; unaccepting. | REVEALED_NOT_NEW | — | あたくし; お前. | 070 | OTE | R: none. U: thin. |
| SW-S-0024 | sw.selma | Devotion without return; over-confession; manipulated on Monica’s inference; removed. | ROLE_CONTEXT_CHANGE | — | 私. | 064, 065 | OTE, CRB | R: own initiative. U: instigator identity rests on inference. |

Records at V02:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0025 | sw.monica | Father’s fate unknown → learned researcher of the body as number, reviled, stoned and burned as a heretic with his papers. | REVEALED_NOT_NEW | Felix’s demand for expectations → old wound → memory; poisoning → delirium of the execution. | Private memory; never spoken to anyone. | 034, 044 | CRB | R: drugged distortion; V02 section 8.1. U: research, place, date. |
| SW-S-0026 | sw.monica | Man in the V01 dream unidentified → her paternal uncle, who beat her for reciting numbers and forbade speaking of her father in public. | REVEALED_NOT_NEW | Numbers recited → bottle, poker threat → apology and promise of silence. | Child’s plea; promise to say nothing before people. | 045 | CRB | R: as above. U: duration; how it ended. |
| SW-S-0027 | sw.monica | Duties of imposed roles never considered → accepts duties as treasurer, then as Sage. | DISPOSITION_CHANGE | Elliott’s noblesse oblige → shame at avoiding duty → practice; at the climax, acts alone as the Silent Witch. | Private resolve, then public act before Casey. | 024, 033, 083 | CRB, SI | R: compliance with Felix’s pressure. U: persistence. |
| SW-S-0028 | sw.monica | Speech gains among trusted people → refusals and assertions to superiors and opponents. | DISPOSITION_CHANGE | Fact or another’s interest at stake → fear overridden → full sentences. | To Elliott, Caroline, Casey, Louis; still fails at a simple request in class. | 023, 043, 072, 095 | OTE | R: situational, not general. U: strangers. |
| SW-S-0029 | sw.monica | Terror of Nero’s human form → at ease with it. | DISPOSITION_CHANGE | Repeated contact → noticed only when Nero points it out. | Large strange men still frighten her. | 006 | CRB | R: specific to Nero. U: generalization. |
| SW-S-0030 | sw.monica | Self-exclusion as out of place → offers herself as the most out of place, as a gift. | DISPOSITION_CHANGE | Refuses Lana from imagined shame; later serves coffee from her father’s pot to friends. | Self-description in public. | 003, 031, 058 | OTE | R: none. U: none. |
| SW-S-0031 | sw.monica | Unable to say she expects nothing → says it: cannot expect anything of anyone; only numbers are safe. | REVEALED_NOT_NEW | Romance novel → incomprehension → resolution in numbers. | Private, to Nero. | 057 | CRB | R: contradicted by conduct. U: none. |
| SW-S-0032 | sw.monica | Political indifference → uses factional logic to save Casey. | ROLE_CONTEXT_CHANGE | Execution threatened → looks straight at Louis → bargains on his faction’s interest. | First negotiation she wins. | 095 | OTE | R: Louis chose to concede. U: none. |
| SW-S-0033 | sw.monica | Hides power from everyone at school → reveals herself to Casey by act and by name. | KNOWLEDGE_CHANGE | Lives at stake → ritual chant naming herself. | Before an enemy who is also a friend. | 084, 085 | OTE | R: none. U: consequences, SW-P-0019. |
| SW-S-0034 | sw.felix | Watcher inferred → watcher established; secret student of magic and fan of the Silent Witch; searching for her. | REVEALED_NOT_NEW | Isabelle’s account → memory; Louis overheard → joy and search. | Private 僕; public 私 and denial of magic. | 014, 064, 065, 087, 088 | CRB, OTE | R: none. U: none. |
| SW-S-0035 | sw.felix | Motive withheld → states he must become king without wanting anything prepared for his name; holds the role while he bears the name. | UNRESOLVED | Eliane mentioned → indifference → resolve. | Private thought; said aloud only to Elliott. | 062, 077 | CRB | R: rhetoric. U: meaning, SW-C-0022. |
| SW-S-0036 | sw.louis | Coercer with private respect → also a gift-giver, a user of an unknowing decoy, and a negotiator who spares Casey to keep Monica’s cooperation. | REVEALED_NOT_NEW | Mission interest → calculation → concession. | Courteous surface, violent reputation, private candour. | 009, 010, 096, 099 | CRB | R: pure self-interest. U: none. |
| SW-S-0037 | sw.cyril | Fair but hostile superior → concealed protector who asks to be called Cyril. | RELATIONSHIP_CHANGE | Her endangerment and illness → care disguised as duty. | Shouting register persists; gentle in dance and sickroom. | 037, 046, 059, 069, 098 | OTE | R: duty to the prince. U: none. |
| SW-S-0038 | sw.cyril | Suspicion of Monica’s hand → also links the forest mage to the Silent Witch. | KNOWLEDGE_CHANGE | Isabelle’s account of the wyverns → memory of the silent monster. | Private. | 054 | CRB | R: none. U: link to Monica. |
| SW-S-0039 | sw.elliott | Contempt → shame, a noble’s protective duty, and grudging respect for her eye. | DISPOSITION_CHANGE | Castling → self-loathing; carriage → trusts her; still calls her presumptuous. | Flippant surface over a strict code. | 020, 021, 023, 024, 063 | OTE, CRB | R: self-interest. U: future acceptance. |
| SW-S-0040 | sw.casey | — → a friend who was an assassin under orders, grieving her brothers and her land. | REVEALED_NOT_NEW | Father’s order → infiltration → staged accident → device → surrender. | Cheerful persona; resigned truth. | 027, 079, 080, 082, 097 | OTE, CRB | R: friendship partly real. U: V02 section 8.3. |
| SW-S-0041 | sw.lana | Brusque helper → public friend; her pride and loneliness as a parvenu’s daughter disclosed. | REVEALED_NOT_NEW | Out of place everywhere → wants to give the best → hurt → accepts Monica’s coffee. | Haughty manner over care. | 029, 032 | CRB | R: none. U: none. |
| SW-S-0042 | sw.claudia | — → learned, gloomy, sharp, devoted to Neil; saved Monica; refuses thanks. | REVEALED_NOT_NEW | Jealousy → surveillance; poisoning → competent first aid. | Deliberate unapproachability; changes air with Neil. | 047, 048, 050, 068 | OTE | R: none. U: SW-P-0020. |
| SW-S-0043 | sw.isabelle | Theatrical admirer → also a deliberate policy-maker for Monica’s protection. | REVEALED_NOT_NEW | Debt to the Silent Witch → villainess performance as deterrence → mirrored revenge. | Stage villainess in public, devotee in private. | 052, 055 | CRB | R: enjoyment of the role. U: none. |
| SW-S-0044 | sw.glen, sw.maclaggan, sw.bridget, sw.neil | Thin entries: Glen, generous, loud, powerful and imprecise, rule-bending; MacLaggan, fond teacher with poor eyesight and unstated knowledge; Bridget, clever and cold, unconvinced; Neil, kind, competent, sensitive about height and his engagement. | REVEALED_NOT_NEW | — | — | 015, 016, 018, 039, 041, 089 | OTE, CRB | Keep explicitly thin. |

Records at V03:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0045 | sw.monica | History before Minerva and at Minerva disclosed: a long silence; the friend Bernie who needed her dependence; the shortened-chant occasion; selection via Rutherford; an adoptive mother; father named Venedict Rain; repeated beatings by the uncle; scars. | REVEALED_NOT_NEW | Others’ memories and her own; the father’s book found. | Prologue in Bernie’s view; book scene private. | 003–009, 023, 105, 106, 121, 133 | OTE, CRB | R: Bernie’s retrospection is self-serving. U: passage from uncle to guardian. |
| SW-S-0046 | sw.monica | Wanted Bernie’s approval for years → renounces it after defending Lana. | DISPOSITION_CHANGE | Friend insulted → anger → full declaration → renunciation; eyes no longer reflect him. | To Bernie, before Lana; plain form. | 042–046 | OTE | R: momentary. U: durability, SW-P-0025. |
| SW-S-0047 | sw.monica | Asks nothing for herself → asks for a wish, names a selfish motive, reaches out first. | DISPOSITION_CHANGE | Wager → wish; theft → mourning motive; Felix hurt → offers her hand as a ghost. | To Felix as Ike; to the tool. | 025, 088, 097, 100 | OTE | R: festival exception. U: persistence. |
| SW-S-0048 | sw.monica | Cannot fly → flies by riding technique; computes combat; casts mind interference on a tool. | CAPACITY_CHANGE | Necessity → fear → recalled lessons → improvised method. | Alone; Lynn by voice. | 095–099 | OTE, NP | R: none. U: none. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0049 | sw.monica | Fear of people and touch unchanged; numbers used to bear people; secrecy toward friends continues. | UNRESOLVED | Touch → stiffening; crowds → memory; friends → partial accounts. | — | 013, 058, 076, 087, 117, 130 | OTE, CRB | R: none. U: none. |
| SW-S-0050 | sw.felix | Wish withheld → a ten-year vow to inscribe the name Felix Arc Ridill in history; must become king without wanting it; magic study forbidden to him; nights in the town gathering the duke’s malcontents. | REVEALED_NOT_NEW | Duke’s contempt → emptied obedience; special day → vow restated. | 私 to the duke and of kingship. | 061, 065, 082, 101, 103 | OTE | R: ordinary ambition. U: why the vow and the prohibition. |
| SW-S-0051 | sw.felix | Taming game → Ike: laughter, 僕, the ghost conceit, permission to value the book, mourning a friend; then the pendant as possession and farewell, and the prince’s smile restored. | RELATIONSHIP_CHANGE | Finds her → masks → kindness to her fear → morning test and gift. | 僕 as Ike; 私 resumes. | 078, 087, 100, 107, 109, 118–122 | OTE, CRB | R: performance. U: attachment’s object, SW-C-0029. |
| SW-S-0052 | sw.felix | Cluster extended: child in Elliott’s memory, dream of a boy called Felix and a page, dead friend, necessary scar, eye colours. | UNRESOLVED | — | Dream boy described from outside. | 018–020, 065, 070, 109, 112–114, 121 | OTE, CRB, UQ | No hypothesis, SW-C-0022. |
| SW-S-0053 | sw.bernie | Rescuer and helper who needed her dependence → envious rival → knows her identity and mission and covers for her, demanding gratitude. | REVEALED_NOT_NEW; KNOWLEDGE_CHANGE | Envy → accusation → defeat → impostor → protective lie. | 僕; distant 貴女 throughout. *Qualified at V13, 2026-12-13:* 貴女 is his ordinary “you” for women and not a distance kept for Monica alone. | 001–009, 035, 042, 046, 050–056 | OTE, CRB | R: repentance vs possession, V03 section 8.2. U: motive. |
| SW-S-0054 | sw.louis | Coercer and investor → also the source of the verdict that she is heartless and was chosen for it; investigator of the Empire’s role. | REVEALED_NOT_NEW | Memory of the dragon campaign → contempt and pity. | 私; candour with Casey. | 029, 072, 073, 123, 128, 130, 131 | CRB | R: his verdict is half right. U: none. |
| SW-S-0055 | sw.mary | Named Sage → eldest, comic and wilful; reads Felix’s unreadable star; permits the theft; tests Monica; sees a star of loss near hers. | REVEALED_NOT_NEW | Stars → test → silence when questioned. | あたくし; playful register. | 067–071, 093, 115, 116 | CRB | R: protective intent. U: aim, SW-P-0024. |
| SW-S-0056 | sw.elliott | Contempt for upstarts explained by his uncle’s ruin; warns Monica; remembers the child Felix. | REVEALED_NOT_NEW | Shame at castling → apology in effect → memory → warning. | 俺. | 017–022 | CRB | R: none. U: none. |
| SW-S-0057 | sw.lana | Friend → armourer and defender who names Bernie’s envy. | REVEALED_NOT_NEW | Prepares Monica; intervenes; proud. | わたし; sharp to Bernie. | 032, 044, 049 | OTE | R: none. U: none. |
| SW-S-0058 | sw.cyril, sw.claudia, sw.isabelle, sw.bridget | Thin: Cyril strongest duelist, self-blaming, protective; Claudia politically lucid, calls Felix a puppet; Isabelle explains the festival and gives up her wish; Bridget probes Monica’s education. | REVEALED_NOT_NEW | — | — | 015, 016, 038, 057, 059, 063, 066, 089 | OTE, CRB | Keep thin. |
| SW-S-0059 | sw.benjamin, sw.robert, sw.maclaggan, sw.boyd, sw.redding | Thin: Benjamin’s musical chess; Robert’s proposal; MacLaggan’s emphasized remark; Boyd’s apology; Redding’s sneer. | REVEALED_NOT_NEW | — | — | 027, 037, 040, 047 | OTE | Keep thin. |
| SW-S-0060 | sw.bartholomeus | Imperial craftsman exiled for striking his master; forger; victim of the tool; smitten with the “Silent Witch” he believes Lynn to be; takes the uniform commission. | REVEALED_NOT_NEW | — | 俺; rough. | 074, 077, 080, 090, 124 | OTE | R: none. U: none. |
| SW-S-0061 | sw.porter | Curt bookseller and novelist; father’s friend; prices the book at two gold coins. | REVEALED_NOT_NEW | — | 僕. | 102, 106, 126 | OTE | R: none. U: SW-P-0026. |
| SW-S-0062 | sw.yuan, sw.heidi | Imperial agent with an unstable face and his pupil; escape; intent to expose Felix’s and Monica’s secrets. | REVEALED_NOT_NEW | Defeat → analysis → identifies Monica as obstacle. | Yuan’s feminine register; Heidi stiff. | 051–053, 123, 125 | OTE | R: none. U: sponsor. |
| SW-S-0063 | sw.duke-clockford | Reported power → on stage: commands the school, despises Felix in private. | REVEALED_NOT_NEW | — | 私; imperative. | 060, 061, 113 | OTE | R: none. U: aims. |
| SW-S-0064 | sw.casey, sw.doris, sw.cassandra | Thin: Casey at the convent, concerned for Monica; Doris and Madam Cassandra as Felix’s night-town intermediaries. | REVEALED_NOT_NEW | — | — | 081–083, 127–131 | OTE | Keep thin. |

Records at V04:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0065 | sw.monica | Childhood after the execution completed: abuse, dissociation, loss of language, rescue and adoption by Hilda. | REVEALED_NOT_NEW | Uncle’s blows → formulas as refuge → numbers only → named by Hilda → speech returns. | Narrated soberly. | 001–008 | NP, OTE | R: none. U: none. |
| SW-S-0066 | sw.monica | Numerical dissociation as defence → as chosen combat stance → unusable against people she knows. | DISPOSITION_CHANGE | Threat to Cyril → calculation says bluff → fear prevails → defeat → renounces the refrain as an excuse. | Private; to Louis. | 085, 088, 090, 096, 097 | OTE, CRB | R: poison and fatigue. U: durability. |
| SW-S-0067 | sw.monica | Refuses help for her own problems; accepts offered help; helps a stranger unbidden. | DISPOSITION_CHANGE, partial | Own problem → no signal; offered hand → accepts; stranger lost → speaks first. | — | 031, 042, 043, 073, 107 | OTE | R: situational. U: none. |
| SW-S-0068 | sw.monica | Chooses to remain Monica Norton until the mission ends, knowing she deceives friends; expects to return to the hut; no wish to marry. | KNOWLEDGE_CHANGE | Drawer of gifts → apology to all → resolve. | Private. | 098, 110, 115 | CRB | R: none. U: none. |
| SW-S-0069 | sw.monica | Keeps Ike’s confidences from Louis. | RELATIONSHIP_CHANGE | Report → omission → loyalty to a friend. | Private. | 067 | CRB | R: none. U: consequence. |
| SW-S-0070 | sw.felix | Attachment to Monica stated in viewpoint: would give her a flower; jealous of Cyril; wants her to wear his pendant. | RELATIONSHIP_CHANGE | Sees the rose → resentment → cannot act (no freedom) → jealousy shown privately. | 僕 to Monica; 私 in public. | 057, 081, 082, 105, 114 | OTE | R: possessive play. U: nature. |
| SW-S-0071 | sw.felix | Wish to be remembered → a hero’s posthumous light, overriding his friend’s wish; Monica perceives obsession. | UNRESOLVED | Glen’s heroism → emptied gaze; stars → the constellation question. | Private to Monica. | 030, 064, 113, 116, 117 | OTE, CRB | R: rhetoric. U: meaning, SW-C-0038. |
| SW-S-0072 | sw.cyril | Background disclosed: untitled abusive father; withholding mother; adoption for Claudia’s engagement; magic as his own weapon; over-absorption. | REVEALED_NOT_NEW | — | Others’ accounts. | 015, 070, 077, 078 | OTE | R: none. U: none. |
| SW-S-0073 | sw.cyril | Concealed care → a disguised invitation, practical help, a private dance; attention to her hand. | RELATIONSHIP_CHANGE | Worry → flower as charm → covers others → notices ice and hand. | 貴様 and ノートン会計; 「レディ」 once. | 028, 029, 032, 103, 108–110 | OTE | R: duty. U: what he concludes. |
| SW-S-0074 | sw.bernie | Envious former friend → rival and future ally; leaving Minerva as heir. | DISPOSITION_CHANGE | Brother’s death → relief → confession of rivalry → offer. | 僕; エヴァレット魔法伯. | 034–038 | OTE | R: pride. U: none. |
| SW-S-0075 | sw.louis | Rutherford’s pupil, Glen’s master and decoy-maker; repeats his verdict; takes blame; withholds a hypothesis. | REVEALED_NOT_NEW | — | 私; ジジイ of his master. | 040, 049, 050, 065, 096, 120 | OTE, CRB | R: none. U: hypothesis. |
| SW-S-0076 | sw.ray | Introduced: curse-caster Sage; craves love; dreads brightness; protective once trusted; enjoys the festival. | REVEALED_NOT_NEW | Secret shared → loyalty; enemy → curse. | 俺; self-pitying litany. | 022–024, 047, 048, 094, 095 | OTE | R: none. U: none. |
| SW-S-0077 | sw.eliane | Entitled, competitive, proud; cursed fragment amplifies; final anger her own. | REVEALED_NOT_NEW | Envy → sabotage → near disaster → fury at Glen. | わたくし; sweet public manner. | 044, 054, 056, 061, 063 | OTE, NE | R: curse alone. U: none. |
| SW-S-0078 | sw.glen | Unknowing decoy → public hero and known disciple; frank charm. | ROLE_CONTEXT_CHANGE | Substitute → flight rescue → acclaim → punished for flying. | っす; 下町訛り. | 055, 062, 065, 100 | OTE | R: none. U: none. |
| SW-S-0079 | sw.isabelle, sw.sylvia, sw.henry | A family of villain performers in Monica’s service. | REVEALED_NOT_NEW | — | Hand signal; performed cruelty. | 019, 043, 046 | OTE | Keep thin. |
| SW-S-0080 | sw.claudia, sw.neil | Claudia’s love for Neil and history; Neil’s mediation and flower. | REVEALED_NOT_NEW | — | — | 010, 013, 015, 106 | OTE | Keep thin. |
| SW-S-0081 | sw.bridget | Has watched Monica fly; ten years of endurance; resolves to take back her prince. | UNRESOLVED | — | あたくし. | 027, 118 | OTE | R: none. U: SW-P-0030. |
| SW-S-0082 | sw.yuan, sw.heidi | Two aims revealed; a master; defeated, threaten, poison, escape; Yuan cursed. | REVEALED_NOT_NEW | — | アタシ; わたくし in pain. | 051, 083–094 | OTE | R: none. U: master. |
| SW-S-0083 | sw.hilda, sw.myra | Two guardians: Hilda rescued and praised; Myra withheld praise and now resolves to welcome. | REVEALED_NOT_NEW | — | — | 006–008, 074–078 | OTE | Keep thin. |
| SW-S-0084 | sw.nero, sw.albright-traitor, sw.bartholomeus, sw.maclaggan | Thin: Nero’s non-human traits; the traitor’s patron and hatred; Bartholomeus hired by Leinbourg; MacLaggan’s knowing remark. | REVEALED_NOT_NEW | — | — | 069, 092, 121–123 | OTE | Keep thin. |

Records at AFTER04:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0085 | sw.monica | Keeps nothing for its own sake → makes and keeps a charm; first birthday celebrations since Minerva; asks for a gift; first season’s card; thanks Nero. | DEVELOPMENT | Rose from Cyril → water, drying, jar → “a charm that makes me stronger” → drawer; Lana’s pouch → 「……欲しい」. | Private; to Lana, Nero, Hilda. | 039, 066, 067, 146, 147, 160, 162 | OTE | R: comic register. U: durability after departure. |
| SW-S-0086 | sw.monica | Drifted into magic → wishes to be proud of something; claims her place as a council officer. | DISPOSITION_CHANGE | Glen’s question → Cyril’s answer → recognition of her own drift → 「……誇れたら、いいな」. | Private. | 077, 079 | OTE, CRB | R: one scene. U: whether it holds. |
| SW-S-0087 | sw.monica | Reads hidden feelings; withholds, then helps when invited; thanks require courage. | DEVELOPMENT | Handkerchief reverse → silence → Sheila’s account → card decoded. | To Sheila. | 105, 118, 156–158 | OTE | R: none. U: none. |
| SW-S-0088 | sw.monica | Cover by small lies; power used only unseen; seventeen at the first day of Shelgria; retrospectively, a frightened new Sage. | REVEALED_NOT_NEW | Questioned → improvised account; threat → silent spell. | Persona to Felix, Cyril, Elliott; private power. | 004, 006, 044, 072, 083, 092, 114, 116, 119, 137 | OTE | R: none. U: none. Retrospective for 004, 006. |
| SW-S-0089 | sw.felix | Ike in daylight; denied reading by his grandfather’s surveillance; glad of a listener; attentive and teasing to Monica; marks her birthday. | DEVELOPMENT | Donation list → scheme → crowded room → disappointment → 「過ぎた贅沢だ」. | Ike persona to Monica; prince to others. | 035, 043, 059, 062, 064, 137, 138, 149 | OTE | R: performance. U: source of the birthday; addressee of 「ずるい」. |
| SW-S-0090 | sw.felix | Working prince: appraisal of officers, Neil’s succession, tolerance of Claudia, gentleness with a child. | REVEALED_NOT_NEW | — | Public. | 030, 032, 057, 086, 087 | OTE, CRB | R: none. U: none. |
| SW-S-0091 | sw.cyril | Defender of juniors; teacher of earned pride; once an isolated adopted heir hoping for a friend; sincere duellist. | REVEALED_NOT_NEW | Glen’s oath → defence → 「……頼む」; Byron’s request → duel → victory. | To Glen, Monica, Byron. | 069, 070, 071, 074, 079, 093, 097, 109, 154 | OTE | R: none. U: none. Retrospective for 069. |
| SW-S-0092 | sw.glen | Swept into apprenticeship; distrusts magic battles; takes Cyril’s lesson; good with children; MacLaggan’s unfinished question. | REVEALED_NOT_NEW | — | — | 078, 079, 081, 090, 094, 099 | OTE | R: none. U: Minerva link. Retrospective for 099. |
| SW-S-0093 | sw.byron | Duels to win back a fiancée he misread; trains dangerously; loses; vows to win before graduation. | REVEALED_NOT_NEW | — | — | 049, 068, 116, 117, 155 | OTE | Keep thin. |
| SW-S-0094 | sw.sheila | Hides a confession in blue thread; named Cyril from embarrassment; verbal tic from failed words. | REVEALED_NOT_NEW | — | — | 156 | OTE | Keep thin. |
| SW-S-0095 | sw.elliott | Creed of rank from an uncle’s suicide and a withheld earlier event; a father’s slap; friendship with Benjamin; Felix’s childhood playmate. | REVEALED_NOT_NEW | — | Private to Benjamin. | 082, 110–112, 121, 122 | OTE, CRB | R: none. U: the second event. Retrospective for 122. |
| SW-S-0096 | sw.benjamin | Loves women in love; slump cured by a new piece; turns to Bridget. | REVEALED_NOT_NEW | — | — | 101, 111, 121 | OTE | Keep thin. |
| SW-S-0097 | sw.claudia, sw.neil | Claudia ignores Felix and watches only Neil; Neil will accept a duel over her. | REVEALED_NOT_NEW | — | — | 055, 056, 061, 120, 153 | OTE | Keep thin. |
| SW-S-0098 | sw.isabelle | Villainy from a family misreading; now a method of social investigation and quiet rescue. | REVEALED_NOT_NEW | — | Performance; private devotion. | 128, 131, 140–143, 150–152 | OTE | R: none. U: none. Retrospective for 150–152. |
| SW-S-0099 | sw.lana | A handmade gift instead of a costly one; asks for coffee on her own birthday. | REVEALED_NOT_NEW | — | — | 146–148 | OTE | Keep thin. |
| SW-S-0100 | sw.hilda | Hopeless at housework; overjoyed at Monica’s first card. | REVEALED_NOT_NEW | — | — | 146, 161, 162 | OTE | Keep thin. |
| SW-S-0101 | sw.louis, sw.rosalie | Tyrant to colleagues, admirer of Monica’s ability, devoted to Rosalie, teacher of strength against unreason; Rosalie a doctor. | REVEALED_NOT_NEW | — | — | 003, 007, 010, 023–028, 099 | OTE | Retrospective throughout. |
| SW-S-0102 | sw.ray | First to speak to Monica; re-covered his primer in pink; curses for what cannot be said aloud; answers her call. | REVEALED_NOT_NEW | — | — | 011–013, 019, 139 | OTE | Retrospective for 011–019. |

Records at V05:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0103 | sw.monica | Hidden treasurer → acts openly as the Silent Witch without speech. | CONTEXT_CHANGE | Official order → veil, writing, an attendant spokesman → strain and farce. | Persona as the Witch. | 027, 028, 039, 049, 059 | OTE | R: none. U: none. |
| SW-S-0104 | sw.monica | Vow to do better among people → defeat at the table → recovery. | DEVELOPMENT | Market vow → lost negotiation → grief → Glen’s example → descends. | Private; before witnesses. | 021, 129, 130, 136, 137 | OTE | R: none. U: durability. |
| SW-S-0105 | sw.monica | Numbers as refuge → numbers as evidence; speaks as a Sage to accuse. | DISPOSITION_CHANGE | Dragon’s memory → body measurements → spoken accusation → father’s saying as declaration. | Public, to Sams. | 139, 142, 144 | OTE | R: one confrontation. U: none. |
| SW-S-0106 | sw.monica | Purpose: the mission → also her father’s innocence. | GOAL_CHANGE | Sams, facing her eyes, calls her Venedict Rain and says he sold Venedict to his patron → her father was killed for someone’s convenience; she is no longer a helpless child → vows to prove him innocent and hires Bartholomeus → Hilda’s account of the refused curse-caster and a great noble, whose name Hilda withholds → will seek the truth even at the cost of her seat; vow restated at the chime. | Private. | 147, 149, 150, 166, 167, 170, 180 | OTE | R: none. U: the patron Sams names and the great noble Hilda withholds stay unidentified and separate (section 6.4; SW-C-0039). Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0107 | sw.monica | Home and bonds: first visit to Hilda as a Sage; misses Nero; the taming retrospect. | REVEALED_NOT_NEW | — | Private. | 123, 124, 164, 168 | OTE | Retrospective for 123, 124. |
| SW-S-0108 | sw.felix | Admiration for the Witch stated at length; the paper; the wish to see her face. | DEVELOPMENT | Letter → joy → paper annotated → rescue → longing. | Private viewpoint. | 026, 034, 042, 053, 102, 133 | OTE | R: performance. U: nature of the feeling. |
| SW-S-0109 | sw.felix | Puppet performed → resistance planned. | DISPOSITION_CHANGE | Anonymous letter → empty face → near death → plan to act. | Private. | 096–100, 159 | OTE, CRB | R: his inference about Clockford. U: none. |
| SW-S-0110 | sw.felix | Knows the black dragon and the Witch’s school; withholds his own knowledge; vow ending in Arc. | KNOWLEDGE_CHANGE | Sees Nero become the black dragon; told he will be eaten if he tells → judges that a Sage with a black-dragon familiar would be made a weapon, by Clockford → keeps the secret between the two of them; meets the Witch’s questions with prepared stories → asks whether she belongs to Serendia and reads her shrug and a deliberate slip → longs to meet her; plans to search by her injured hand. The vow: not shown as a process. | Private. | 106–108, 125, 127–129, 133, 135, 160 | OTE | R: silence kept under Nero’s threat or from political judgement; the reading gives both (section 6.6). U: meaning of Arc. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0111 | sw.glen | Vow kept; cursed protecting others; mana above 250 and a past runaway. | DEVELOPMENT | — | — | 058, 079, 080, 115 | OTE | R: none. U: none. |
| SW-S-0112 | sw.cyril | Reconciliation with his mother; accepted as heir; his own vow. | DEVELOPMENT | Fear at the door → welcome → praise → vow. | Private. | 152–155, 179 | OTE | R: none. U: none. |
| SW-S-0113 | sw.ray | Master of his art with an ethic; insecure. | REVEALED_NOT_NEW | — | — | 112–114, 134, 145 | OTE | Keep thin. |
| SW-S-0114 | sw.nero | Revealed as the Worgan black dragon; chose Monica as master. | REVEALED_NOT_NEW | — | — | 106, 122–124 | OTE | Retrospective for 123, 124. |
| SW-S-0115 | sw.bartholomeus | Misreads; bargains for Lynn; catches Sams; hired. | REVEALED_NOT_NEW | — | — | 035, 057, 065, 150 | OTE | Keep thin. |
| SW-S-0116 | sw.albright-traitor | As Peter Sams: envious; puppet-curse research; sold Venedict to 閣下; consumed by his own curse. | REVEALED_NOT_NEW | — | — | 036, 140, 141, 147, 148 | OTE | U: 閣下. |
| SW-S-0117 | sw.hilda | Withholds the noble’s name to protect Monica. | REVEALED_NOT_NEW | — | — | 166, 167 | OTE | Keep thin. |
| SW-S-0118 | sw.bridget | Hired the detective; grieves alone for Felix. | REVEALED_NOT_NEW | — | — | 030, 031, 183 | OTE | U: aim. |
| SW-S-0119 | sw.albert | Forced to Serendia; suspects Felix; trusts Lionel. | REVEALED_NOT_NEW | — | — | 161, 162 | OTE | Keep thin. |
| SW-S-0120 | sw.bernie, sw.bradford, sw.emmanuel, sw.louis | Thin: Bernie’s resolve and warning; Bradford and Emmanuel on stage; Louis’s card lesson and lie. | REVEALED_NOT_NEW | — | — | 001–008, 045, 174, 181 | OTE | Keep thin. |

Records at V06:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0121 | sw.monica | Unnamed rage → named anger with a cause, spoken and used. | DISPOSITION_CHANGE | Clockford’s words → butterflies → Glen kicked → “angry” → Louis’s licence. | Private; spoken to Hubert. | 064, 154, 155, 184, 185 | OTE | R: two episodes. U: durability. |
| SW-S-0122 | sw.monica | Two selves pressed together: the Witch among schoolmates; Monica Norton’s life missed and a future offered. | DEVELOPMENT | Cyril’s courtesy → flight → Lana’s offer → guilt. | Public as the Witch; private. | 047–049, 123, 124 | OTE | R: none. U: none. |
| SW-S-0123 | sw.monica | The father’s inquiry reaches Clockford by inference. | KNOWLEDGE_CHANGE | Ray’s report → Clockford’s offer → Bartholomeus’s report → inference. | Private. | 021–025, 058, 204–206 | CRB | R: her inference. U: 閣下; the noble. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0124 | sw.monica | New high homing formula; rewrites another’s tools; frees and seals spirits. | CAPACITY_CHANGE | — | — | 159, 160, 203 | OTE | R: none. U: none. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0125 | sw.monica | Refuses help; cannot call for it; apologizes as habit. | REVEALED_NOT_NEW | Felix says he wants her to ask him for help → reason for refusing not shown → refuses; his eyes cloud; carried off by Hubert → cannot say “help” to Cyril → rescued unasked; apologizes in her collapse; Bartholomeus says a child may lean on adults → her answer not shown. | Private. | 114, 115, 130, 207; S22:E000095 | OTE | R: contrast SW-S-0067 (V04), where she accepts offered help. U: her reason for refusing is not stated; others urge her to accept help and she does not yet do so (section 6.1). Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0126 | sw.felix | The search for the Witch systematized; delight in her magic. | DEVELOPMENT | Staff checked → council asked → report. | Public and private. | 079, 080, 131 | OTE | R: none. U: none. |
| SW-S-0127 | sw.felix | Ruthless means: an order to kill; Emmanuel as an instrument; lure and concealment. | REVEALED_NOT_NEW | Arrows strike the challengers from behind → had already planned to dispose of Hubert through Wildianu if they lost; further appraisal not shown → orders Wildianu to kill Hubert as an accident → the order is overtaken and no one learns of it; after Wildianu’s report → judges Emmanuel, keeper of Clockford’s collection, useful → guides the Sages to Cyril and Glen by his uniform, unseen. *Corrected at V13, 2026-12-13:* “overtaken and no one learns of it” is withdrawn. Hubert lies unconscious after the battle, the means had been left open, and at dusk Isaac still counts the order as standing (V06 S19:E000627; V06 S22:E000146–E000161). Wildianu knows of it (SW-K-0087) and does not carry it out. | Private. | 145, 147, 149, 183, 197 | OTE | R: Clockford says Felix moves at his will, but Felix knows nothing of the offer; Monica’s puppet inference, Albert’s distrust and Glen’s view that he is plainly good are left unreconciled (section 6.3). U: motive for the order and for using Emmanuel; the act is recorded without judgement (section 8.4). Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0128 | sw.felix | Wants to be relied on; overlays a remembered friend on Monica; private 僕. | REVEALED_NOT_NEW | — | Private viewpoint. | 114, 165–167 | OTE | U: the friend. |
| SW-S-0129 | sw.glen | Minerva past told to the runaway; pain hidden; homing learned; vow kept. | REVEALED_NOT_NEW | — | — | 086–091, 101, 144 | OTE | Retrospective for 086–090. |
| SW-S-0130 | sw.cyril | Heir at court; protective senior; watches the hand; hears the title; thanks spirits. | DEVELOPMENT | Court: doubts his fitness beside Claudia. Hand: sees the Witch wince → asks after her left hand; watches Monica’s flexing left hand; hears Hubert call the figure in the fog the Silent Witch, then faints → appraisal not shown → no conclusion or act shown. Spirits: sings for them and thanks the ice spirit. | Public; private. | 018, 032, 083, 127, 152, 182, 192; S13:E000689–E000690 | OTE | R: none. U: what he concludes; the reading records what he saw and heard and shows no conclusion (section 6.2). Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0131 | sw.ray | Inquiry results; protective curses; the three youngest. | REVEALED_NOT_NEW | — | — | 021–024, 046 | OTE | Keep thin. |
| SW-S-0132 | sw.raul | On stage: plant researcher, listener through flowers, seeker of friends. | REVEALED_NOT_NEW | — | — | 019, 038, 039, 200, 201 | OTE | Keep thin. |
| SW-S-0133 | sw.hubert-dee | Hunter of strong prey; false chantless tools; bargain; defeat. | REVEALED_NOT_NEW | — | — | 118, 133, 142, 156, 160 | OTE | Keep thin. |
| SW-S-0134 | sw.emmanuel | Signed fraud; spirit-powered tools; the whistle; a patron. | REVEALED_NOT_NEW | — | — | 194, 196, 210, 211 | OTE | U: the patron. |
| SW-S-0135 | sw.duke-clockford | Offers the Witch office; claims Felix; once employed Sams. | REVEALED_NOT_NEW | — | — | 061, 063, 204 | OTE | U: 閣下; the noble. |
| SW-S-0136 | sw.isabelle | Performance in Kerbeck; diary; threat to Hubert. | REVEALED_NOT_NEW | — | — | 005, 071, 175, 176 | OTE | Keep thin. |
| SW-S-0137 | sw.albert, sw.patrick | Half a hostage; plots against Felix; friendship on Glen’s terms. | REVEALED_NOT_NEW | — | — | 107, 108, 117 | OTE | Keep thin. |
| SW-S-0138 | sw.lionel, sw.robert, sw.lana, sw.bartholomeus, sw.maclaggan, sw.carla, sw.mary, sw.louis | Thin: Lionel’s judgement of Felix; Robert’s suit; Lana’s offer; Bartholomeus’s refusal of pay; MacLaggan’s warning; Carla named; Mary’s warning; Louis’s licence. | REVEALED_NOT_NEW | — | — | 034, 050, 098, 124, 174, 185, 207, 215 | OTE | Keep thin. |

Records at V07:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0139 | sw.monica | Asks for help for the first time and accepts a civilian’s plan. | DISPOSITION_CHANGE | Lynn attacks without chant; she will run out of mana first → owes Lynn and prefers sealing to the destruction Louis allowed → hesitates to rely on a civilian she had not counted as a fighter → asks Bartholomeus for help → his plan pins Lynn inside an empty armour and she seals her. | Spoken. | 002, 004, 005, 015 | OTE | R: necessity, since she would run out of mana first; one episode. U: durability. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0140 | sw.monica | Calculates against an upper spirit and the Star Spear; destroys an ancient tool; laments a split formula. | CAPACITY_CHANGE | — | — | 006, 101, 110, 111 | OTE | R: none. U: none. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0141 | sw.monica | Saves Romaria from her own ego; does not want the Witch thanked. | REVEALED_NOT_NEW | — | Private. | 126, 127, 129 | OTE | U: none. |
| SW-S-0142 | sw.monica | Wants to know Felix; steps forward on her own; inquires into love. | GOAL_CHANGE | Raul’s invitation → decides for herself to go, unsure whether Bridget is friend or foe; later, Bridget’s account of a prince changed after illness → wants to know why Ike sometimes looks as if he has given something up, the first time she has wanted to know someone; Bridget’s devotion not to be slighted → reads and asks Lana and Claudia → provisional view that love differs for everyone. | Private. | 156, 157, 173, 179, 186, 187, 190 | OTE | R: none. U: what she concludes about Felix stays unspoken (SW-S-0143); her view of love is stated as provisional. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0143 | sw.monica | Withholds four matters from Louis; an unspoken conclusion about Felix. | KNOWLEDGE_CHANGE | Withholding: has not told Louis of the night outing, her inquiry, Bartholomeus or Raul’s knowledge → tells Nero instead. Conviction: recalls Mary losing sight of Felix’s fate → finds no hidden room → begins to say the real Felix is gone, and Bridget half knew → Arthur is Artur, and everything connects → thinks Yuan came to confirm the same suspicion → leaves the conclusion unsaid. | Private. | 143, 193, 210, 211, 213, 214 | OTE, CRB | R: Bridget’s belief that the real prince is confined is not borne out (obs. 210). U: her conclusion; the text states it in no one’s words (section 6.8). Louis also withholds from her (section 6.2; SW-S-0150). Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0144 | sw.felix | Seen through others: a sickly, shy child; changed after illness. | REVEALED_NOT_NEW | — | Others’ accounts. | 159, 165, 170, 171, 173 | CRB | U: identity cluster. |
| SW-S-0145 | sw.felix | Search stalls; passes the rose test; offers Emmanuel help. | REVEALED_NOT_NEW | — | Private and public. | 148–150, 168, 180 | OTE | U: motive. |
| SW-S-0146 | sw.cyril | Keeps his promise; carries Romaria; links the Witch’s cursed hand; apologizes. | DEVELOPMENT | Promise to the spirits → keeps it against a Sage’s advice → a frozen rose for Romaria, taken as a gift → carries her in his brooch; Ray says the Witch’s left hand must bear the curse → remembers the small Witch shielding it → conclusion not shown; feels he did nothing → resolves to learn; apologizes to Monica for failing to protect his junior. | — | 025, 061, 062, 124, 127, 144, 166 | OTE | R: none. U: what he concludes; the reading shows him remembering the Witch’s hand, not connecting it with Monica. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0147 | sw.glen | Wants to help; resents his helplessness. | REVEALED_NOT_NEW | — | — | 042, 144 | OTE | Keep thin. |
| SW-S-0148 | sw.raul | The cruel persona and the rose fortress; loneliness. | REVEALED_NOT_NEW | — | — | 035–039, 131 | OTE | U: persona or possession. |
| SW-S-0149 | sw.ray | Takes over the armour; argues against helping spirits. | REVEALED_NOT_NEW | — | — | 040, 092, 130 | OTE | Keep thin. |
| SW-S-0150 | sw.louis | Axe; former Magic Corps head; expects a daughter; withholds and tests. | REVEALED_NOT_NEW | — | — | 020, 022, 079, 136, 138 | OTE | Keep thin. |
| SW-S-0151 | sw.bartholomeus | His sister’s fate; pride lost and stubbornness kept; Mary’s patronage. | REVEALED_NOT_NEW | — | — | 008–014, 224 | OTE | Retrospective for 008–012. |
| SW-S-0152 | sw.emmanuel | Envy; the whistle; possession; flight. | REVEALED_NOT_NEW | — | — | 055–059, 103, 133 | OTE | Keep thin. |
| SW-S-0153 | sw.bridget | Her memory, belief and disguise; resolve after disappointment. | REVEALED_NOT_NEW | — | — | 158–165, 176, 194, 212 | OTE, CRB | Retrospective for 158–165. |
| SW-S-0154 | sw.mary, sw.carla, sw.lynn | Mary closes the affair and funds a helper; Carla’s Star Spear; Lynn freed. | REVEALED_NOT_NEW | — | — | 098, 117, 141, 224 | OTE | Keep thin. |
| SW-S-0155 | sw.ice-spirit, sw.sezdio | Romaria’s history; Sezdio’s plan and restraint. | REVEALED_NOT_NEW | — | — | 046, 068, 120, 140 | OTE | Retrospective for 120. |
| SW-S-0156 | sw.yuan, sw.yuan-master | Yuan’s single face for his master; the master’s resolve. | REVEALED_NOT_NEW | — | — | 220–223 | OTE | U: the master’s identity. |

Records at V08:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0157 | sw.monica | From bystander to actor: the report aloud, the threat, the bargain. | DISPOSITION_CHANGE | Practised with friends → reads the report aloud; resolves to keep the truth to herself, marked as temporary → checks her answer with Yuan → the emperor refuses to spare Felix → asks for a promise with no plan → her face empties as at chess; threatens his life → not loyalty: she does not want anything more taken → accepts terms binding her, if war comes, to end it by killing her own royal family. | Spoken; chess register. | 009, 010, 017, 039–043, 056, 060–064, 070 | OTE | R: necessity; the threat is shown as effective and the cost as hers, and the volume does not ask whether a Sage may bargain over the royal family (section 8.3). U: durability. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0158 | sw.monica | Reveals herself to Porter and the council; through Nero, Isaac learns that the Witch knows his name; asks for help. *Corrected at the V13 longitudinal reconciliation (SW-ERR-0005).* | DISPOSITION_CHANGE | Porter calls himself a bystander → she could do nothing when her father burned, but can now → shows Porter she is the Silent Witch; Nero visits Isaac, who is glad the Witch knows his name; the diary shows Isaac has misunderstood something → Wildianu offers himself → she refuses any more sacrifice → her treasures and Cyril’s rose: she will rely on others even at the cost of Monica Norton → gathers the council, Albert and Hubert, with Isabelle beside her → apologizes, puts on robe and staff, names herself and asks for help → response not shown. | Spoken: to Porter in his shop; to the council, Albert and Hubert in the Sage’s robe, Isabelle beside her. | 081, 084, 247, 259, 261, 282, 283, 286–291 | OTE | R: none. U: the response. *Resolved at the V13 longitudinal reconciliation (SW-ERR-0005):* at V08 Isaac learns through Nero only that the Silent Witch knows his name and the truth of ten years before (V08 S24:E000317, E000343); the join of the Witch with Monica Norton comes later (SW-C-0008, V09). Audited 2026-10-14 and corrected 2026-12-06 (SA-54); see the audit register at the end of this section. |
| SW-S-0159 | sw.monica | Chooses to save Isaac over clearing her father. | GOAL_CHANGE | Learns her father died for someone’s wish → does not know what to do → exposure would clear him but have Isaac executed: cannot → wants to know and to save him, though she cannot name what he is to her → the diary shows he has misunderstood something → keeps it from Louis, declining the most correct way → will use her father’s designs to save the man whose existence cost him. | Private. | 178, 182, 235, 240, 241, 247, 252, 253, 268 | OTE | R: Louis’s opposite principle, that power decides what is true; the volume grants her motive and leaves her father’s justice open (section 8.4). U: outcome. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0160 | sw.monica | Binds Felix to remember her father’s name; cannot name what he is to her. | RELATIONSHIP_CHANGE | Asks whether he would sacrifice someone for a wish; he would → she had thought sacrifice easy, but her father died for someone’s wish and she does not know what to do → he asks to be relied on → she speaks her father’s name and begs him never to forget it → runs into the rain and calls it a curse. | Spoken to Felix; private in the rain. | 177–181, 240, 300 | OTE | R: none. U: the feeling (obs. 240); why she spoke the name, which she asks herself (obs. 300). Links SW-R-0131. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0161 | sw.felix | Disclosed as Isaac Walker: a doctor’s son who lost his family to dragons. | REVEALED_NOT_NEW | — | Own memory. | 097–105 | OTE | Retrospective. |
| SW-S-0162 | sw.felix | The substitution accepted to keep the prince’s name; self-judged guilty. | REVEALED_NOT_NEW | The prince fears being forgotten → learns of the double, asks Isaac to flee and be happy → falls from the roof → Isaac judges his own existence drove him to death → told he is now Felix → chooses to become him so the name is not forgotten, a wish the narration calls childish → lights the fire over the prince and Arthur → asks not to be forgiven. | Own memory. | 106–158 | OTE | R: the prince’s last wish, that Isaac find something he loves for himself, against Isaac’s wish for the prince’s fame (sections 6.7, 6.9). U: the diary contradicts something in his understanding of the death; the text does not say what (obs. 247). Retrospective. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0163 | sw.felix | Wildianu contracted alone; the Witch’s magic as the one thing he loves. | REVEALED_NOT_NEW | — | Own memory. | 159–175 | OTE | Retrospective. |
| SW-S-0164 | sw.felix | Suborns Emmanuel against Clockford; would sacrifice for the throne. | REVEALED_NOT_NEW | — | Private and spoken. | 090–094, 177 | OTE | Keep. |
| SW-S-0165 | sw.felix | Learns the father’s case; cannot harm Monica; arrested; plans to die a villain. | DEVELOPMENT | Porter tells of his friend’s chalice and the hasty burning → certain that Clockford killed her father to protect the substitution, and that his kindness to her was hollow → by his own rule she should be removed, and he cannot wish it → arrested on a note he judges false; infers he is cut loose → hands the council to Cyril as retribution → in the tower: already a dead man; will not confess, keeps the prince’s credit, plays the villain; glad the Witch knows his name. | Private viewpoint; spoken to Cyril at the arrest and to Nero in the tower. | 197, 199, 201, 202, 205, 207, 208, 258, 260–262 | OTE | R: none. U: the misunderstanding the diary shows (obs. 247), not stated in V08. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0166 | sw.arc | Frail, kind, self-blaming; the letter; the fall. | REVEALED_NOT_NEW | — | Own viewpoint in memory. | 127–146, 245, 246 | OTE | Retrospective. |
| SW-S-0167 | sw.duke-clockford | The bishop killed; the trap; the substitution; the discard; his father’s history. | REVEALED_NOT_NEW | — | Own viewpoint in the secret episode. | 026, 145, 156, 191, 294 | OTE | U: 閣下. |
| SW-S-0168 | sw.cyril | Praises Monica; collapses as a clown; recovers his choice. | DEVELOPMENT | Arrest → truth → shouted down → resolve. | — | 193, 227–229 | OTE | Keep. |
| SW-S-0169 | sw.elliott | Knew the substitution; chose to watch. | REVEALED_NOT_NEW | — | Retrospective. | 216–226 | OTE | Keep. |
| SW-S-0170 | sw.louis | Proves the prince false; plans denunciation; becomes a father. *Corrected at V13, 2026-12-13:* he concludes that the prince is false and lacks proof (V08 S20:E000267–E000285; V09 S15:E000259–E000263). | REVEALED_NOT_NEW | — | — | 185–189, 252 | OTE | Keep thin. |
| SW-S-0171 | sw.yuan-master | The emperor’s argument against war and his bargain. | REVEALED_NOT_NEW | — | 余. | 054–066 | OTE | Keep. |
| SW-S-0172 | sw.porter, sw.hilda | The bystander and the keeper. | REVEALED_NOT_NEW | — | — | 001–006, 081–083, 264–267 | OTE | Keep thin. |
| SW-S-0173 | sw.wildianu | An unnamed love for Irene; the offer of himself. *Qualified at V13, 2026-12-13:* the feeling is unnamed. He offers six words for it, romantic love last, and cannot say which fits (V08 S25:E000356). | REVEALED_NOT_NEW | — | — | 280–282 | OTE | Keep thin. |
| SW-S-0174 | sw.albert, sw.eliane, sw.bridget, sw.casey | Albert as reserve; Eliane’s engagement; Bridget’s grief; Casey’s blessing. | REVEALED_NOT_NEW | — | — | 224, 249, 284, 285 | OTE | Keep thin. |

Records at V09:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0175 | sw.monica | Reveals herself; asks for help; leads a collective plan. | DISPOSITION_CHANGE | Eleven hear her → Isabelle vouches; Hubert tests her and she answers chantlessly → Cyril kneels; she weeps at his formality until he shouts as before; Lana is angry but still her friend → all read the prince’s diary → Isaac means to die a criminal, which could start a war; Claudia calls rescue impossible → she offers a plan whose content is withheld and will take the blame, even execution → all agree; Cyril declares the rescue. | Spoken to the council, the candidates, Claudia, Albert and Hubert. | 005–028 | OTE | R: none. U: the plan’s content is withheld until enacted (section 8.5). Continues the reveal registered at SW-S-0158; the V09 change is the response and the plan. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0176 | sw.monica | Plays the Witch at the council by script; stages a truth; silences Clockford. | DEVELOPMENT | Heels, script, charm → performance. | Public register. | 082–099 | OTE | Keep. |
| SW-S-0177 | sw.monica | Chooses Isaac’s life over her father’s name; refuses revenge; calls him a friend. | GOAL_CHANGE, cumulative | Learns the trick used Albert’s blood; she says many helped to save him → he puts her hand to his throat and offers her revenge → she cannot take it, from fear of the feeling and a wish for him to live → says she gave up clearing her father to save the man living now → reads the diary’s last page with him → a friend needs no reason. | Spoken. | 116–120, 122–126 | OTE | R: none; the refusal is framed as her choice and the prince’s wish, not as forgiveness owed (section 8.4). U: her feeling (section 8.5). The choice was made at V08 (SW-S-0159; V08 obs. 182, 253) and is here spoken to him. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0178 | sw.monica | Leaves the hut by choice; asks to be called Monica; takes an apprentice; coffee with friends. | DISPOSITION_CHANGE | Asks Cyril to call her Monica, reason not shown → decides she may go anywhere → thanks the villagers who kept her hut; Annie finds her brighter → moves to Southerndoor for convenience and to be near Lana → after a night’s debate accepts Isaac as her apprentice → glad to have people to drink coffee with. | — | 147–151, 162, 173, 182 | OTE | R: none. U: her reasons beyond permission to go anywhere, convenience and nearness to Lana are not stated; her feelings toward Isaac or Cyril are not stated (section 8.5). Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0179 | sw.felix | Refuses a name; confesses all; recognizes the Witch. | KNOWLEDGE_CHANGE | Expects execution; wants the prince mourned and his name remembered → refuses to give a name at the council → had wished to see the Witch’s face once; guesses Monica is Monica Rain and wishes her to hate him → confesses every crime, her father’s death included → the Witch enters wearing his pendant and declares him the real prince → recognizes her and calls himself a fool. | Public, before the Supreme Council; inner speech at her entrance. | 001–003, 076–081 | OTE | R: none. U: none material; the recognition answers SW-P-0003 (section 9.3). The refusal and confession carry out the V08 resolve (SW-S-0165). Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0180 | sw.felix | Reads the diary; obsession ends; loves Monica. | DISPOSITION_CHANGE | Reads the diary’s last page: the prince hoped to visit Ike as a grown man → Monica: an accident, surely, not suicide → he recalls the prince letting go with one hand to reach for a star → the obsession leaves him; she asks him to live and find joy → a friend needs no reason → he cannot help loving her and hugs her. | Private viewpoint. | 121–128 | OTE | R: suicide for his sake, as he and Clockford took it at V08; the volume adopts the accident through Monica’s “surely” and his memory (section 8.2; SW-C-0070). U: Monica’s feeling is not stated (section 8.5). Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0181 | sw.felix | Duke of Erin; visits the grave; becomes her apprentice; jealous. | ROLE_CONTEXT_CHANGE | — | — | 164–181 | OTE | Keep. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0182 | sw.cyril | Kneels; recovers; sacrifices himself against Louis; loyal. | KNOWLEDGE_CHANGE | Had half guessed from her hand → kneels and apologizes to the magic count → she weeps at his formality → shouts at “Norton treasurer” as before, and she prefers it; sees that the hooded monster he feared was beside him all along → gives her the charm; having fixed his countermeasure in advance, pulls off his brooch while chanting as Louis reaches for his throat → Louis chokes him → the absorbed surplus runs wild through the half-finished freezing spell and freezes Louis, preferring to break correctness over passive goodness (V09 S16:E000557–E000585); knowing who Isaac is, calls him the man he respects. | Formal to the magic count, then his old shouting register; respect to Isaac. | 008–011, 052, 054, 066, 067, 180 | OTE | R: none. U: none material; the recognition revises SW-C-0009 (section 9.1) and closes the hand evidence left open at SW-S-0130 and SW-S-0146. Audited 2026-10-14 and corrected 2026-12-06 (SA-55); see the audit register at the end of this section. |
| SW-S-0183 | sw.louis | First Minerva brat; barrier fighter; held off; concedes. | REVEALED_NOT_NEW | — | — | 047–072, 137 | OTE | Keep thin. |
| SW-S-0184 | sw.bridget | Coaches; grieves the clumsy prince; enters service; deflects the emperor. | DEVELOPMENT | — | — | 038, 140, 141, 155 | OTE | Keep. |
| SW-S-0185 | sw.ambrose | Knew; ratifies for the country; thanks as a father. | REVEALED_NOT_NEW | — | — | 105–109 | OTE | Keep thin. |
| SW-S-0186 | sw.duke-clockford | Silenced; recalled by Mary; expects to withdraw. | REVEALED_NOT_NEW | — | — | 099, 110–114 | OTE, CRB | U: the revenge reading. |
| SW-S-0187 | sw.yuan-master | Accepts the outcome; plans a treaty; proposes to Bridget. | REVEALED_NOT_NEW | — | — | 130, 131, 155 | OTE | Keep thin. |
| SW-S-0188 | sw.lana, sw.hubert-dee, sw.bernie, sw.bartholomeus, sw.albert, sw.glen, sw.robert, sw.neil, sw.claudia, sw.isabelle, sw.eliane | The helpers and their later lives. *Qualified at V13, 2026-12-13:* Hubert’s own viewpoint (V09 S16:E000031–E000178) is fuller than this collective row: it recalls the boy Louis, compares three kinds of strength, and gives his love of Monica’s monstrous strength. | REVEALED_NOT_NEW | — | — | 022–037, 068–070, 151–162 | OTE | Keep thin. |

Records at EXTRA09:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0189 | sw.monica | Early Sage: chosen solitude; indifference; readiness to shoot the dragon-cat. | REVEALED_NOT_NEW | — | Few words. | 019, 027, 029, 033 | OTE | Keep. |
| SW-S-0190 | sw.monica | Sage at fifteen; at the hut, wonders whether Bernie will forgive her. | REVEALED_NOT_NEW | Appointed Sage at fifteen, struggles up to her newly bought hut (047, 048) → relief at being alone, thinks solitude suits her (048) → options not shown → wonders whether Bernie will forgive her now (049) → consequence not shown. | Private. | 047–049 | OTE, CRB | R: none given. U: the reading takes this single thought (CRB) to give her flight from Minerva a motive of self-punishment (reading §6.4); the same scene records relief at being alone (048). Links SW-C-0027. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0191 | sw.monica | School year, before the festival (mirror story): once expected nothing of her future self; now fears a future self who disappoints her; hopes to finish the mission with her head held high. | REVEALED_NOT_NEW | Sent to investigate the fainting by the dance-room mirror (054) → once expected nothing of her future self, now looks away; fears a future self far from what she wishes and names it fear of self-disappointment (056, 061) → options not shown → after Felix says to change a future one does not want (062), says she hopes to finish the mission with her head held high (063) → consequence not shown. | Spoken. | 054, 056, 061–063 | OTE | R: none given. U: a retrospective scene from chapter two (reading §5.1); the reading lists it among scenes of known states, not new facts (reading §7.1). Felix's line reads ironically after V09 (reading §6.7). Links SW-C-0075. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0192 | sw.monica | Before the council asks Raul a personal favour; after it talks to Hilda at length, is pleasantly unsettled when Cyril calls her Monica and keeps that secret, and thanks Lana cleanly; the narration states that kindness once confused and shamed her. | DISPOSITION_CHANGE, cumulative | Mechanism not shown in this unit: the collection measures the change by contrast with chapter one and the narration states it at the epilogue (171). Raul: a request felt as hard because personal, not work (reading §6.3) → options not shown → asks for roses for Lana's sachet → he refuses payment (131); Cyril: he calls her Monica → pleasantly unsettled → options not shown → keeps it secret → consequence not shown (165); Lana: a hair clip for their reunion, the first ribbon kept (169) → thanks her without stumbling (171). | Spoken. | 010, 131, 165, 169, 171 | OTE | R: none given; the collection judges by contrast, not by statement (reading §8.3). U: none material. Links SW-C-0075, SW-C-0072. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0193 | sw.felix | Fan of the Witch; hidden treasures; burn order; "a future that cannot be". | REVEALED_NOT_NEW | — | Private viewpoint. | 123–125, 133–135 | OTE | Keep. |
| SW-S-0194 | sw.felix | Duke of Erin, a week a month as apprentice; bakes; glad to be "Ike". | PERSISTENCE | Bakes with Monica and ices a witch cookie in her robe (176) → sees her ice "Ike" in an apron, not a prince's costume (177) → glad: to him the apprentice matters more than the prince (177) → options, act and consequence not shown. | — | 173, 176, 177 | OTE | R: none given. U: none; the duke-and-apprentice state was recorded at V09 (V09 obs. 173, V09 obs. 181) and the collection adds scenes without changing it (reading §8.2). Continues SW-C-0073. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0195 | sw.cyril | Hidden chill; treasurer’s checks; mother’s song; secret help; apology. | REVEALED_NOT_NEW | — | Gentle when singing. | 037, 085–088, 100–102, 113 | OTE | Keep. |
| SW-S-0196 | sw.lana | School year, to the eve of the festival: sees old bruises and scars on Monica’s back; resolves to slap whoever makes a new one; asks her father for a dress that hides the back; later makes rather than buys a gift and plans the indoor picnic. *Corrected at V13, 2026-12-13:* the period runs past the festival: the gift and the picnic come after it (EXTRA09 S46, S47). | REVEALED_NOT_NEW, internal: RELATIONSHIP_CHANGE | Sees old bruises and scars on Monica's back (106) → resolves to slap whoever makes a new one (107, CRB) → options not shown → writes asking her father to remake a dress that hides the back, so that her friend can wear something lovely (108) → consequence not shown; Gift: judges gifts chosen by parents to be flattery (120) → options not shown → embroiders violets herself (120) → consequence not shown. | — | 106–108, 120, 142 | OTE | R: none given. U: the scars' origin is not stated in this unit (reading §7.1). Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0197 | sw.mary | First prophecy; boys from orphanages; resolve to mourn Clockford. | REVEALED_NOT_NEW | — | Private. | 149–154 | OTE, CRB | U: her foreseen event. |
| SW-S-0198 | sw.louis, sw.lynn, sw.hilda, sw.elliott, sw.isabelle, sw.glen, sw.raul, sw.ray | Smaller states: newly married; the heartbeat; the plan; the bystander no more; the mission; the vow; roses; delight. | REVEALED_NOT_NEW | — | — | 007, 064, 093, 096, 112, 127, 131, 158 | OTE | Keep thin. |

Records at V10:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0199 | sw.monica | New stabilising formula; two summonings at once. | CAPACITY_CHANGE | — | Ritual chant aloud. | 039, 109, 115, 120, 121 | OTE | Keep. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0200 | sw.monica | Cold anger; transmits what she was taught; asks what an adult is. | DISPOSITION_CHANGE | Learns Rick knew his brother might take Lana hostage and asks whether he betrayed her to spare him (100) → true anger, her face blank (099), not wanting Cyril to see it (101) → options not shown → searches for words she was given as a child: "You should have asked someone", and Bartholomeus's line that a child may rely on adults (101, 102); wants to be one who reaches out, like Lana, Cyril and Bartholomeus (103) → Cyril, watching, is proud of her and resolves to grow himself (139); Boat: Darrell dismisses Rick's refusal to betray Lana as "whatever" (112) → anger, the opposite of indifference (reading §6.2) → options not shown → it is not "whatever"; if it matters, be angry; she fights for what matters (113) → Rick defies his brother (114). | Spoken. | 049, 099–103, 112–114, 139, 153 | OTE | R: none given. U: what makes an adult is asked, not answered (049, 153). Links SW-C-0079, SW-C-0084. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0201 | sw.monica | A master with a standard; "welcome home". | RELATIONSHIP_CHANGE | Isaac asks to learn under her as his master (146) → resolves to think how to teach (146) → options not shown → greets him with her first "welcome home" (160) and asks him to be a mage absolutely sure of formulas, her first expectation of him, with thirty books toward it, after buying shelves for his room (040, 163, 164) → he reads it as her first expectation and shortens his goal for the first book to two months (163, 164). | — | 040, 146, 160, 163, 164 | OTE | R: none given. U: how she will teach is open; she has only resolved to think about it (146). The reading calls the standard one only she could think reasonable (reading §6.3). Links SW-C-0084, SW-R-0165. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0202 | sw.monica | Questions her unasked sealing of Romaria. | REVEALED_NOT_NEW | Hears that Ruferno called Darrell her salvation (135) → asks how her own unasked sealing of Romaria differs, calls it her ego, and concludes she saved a spirit for a person's sake and Darrell for the spirit's (135; reading §6.4) → options not shown → when Cyril thanks Monica, not the Silent Witch, and claims the responsibility for Romaria (137, 138), asks to share it as his junior (138) → spirits' consent is left open (reading §6.4). | Private. | 135, 137, 138 | CRB | R: none given. U: spirits' consent is left open; continues the unresolved argument of SW-C-0061 (reading §6.4, §8.3). Links SW-C-0061, SW-C-0080, SW-R-0171. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0203 | sw.felix | Duke and apprentice; recruits Brendan; self-judgment; fear held down. | PERSISTENCE | Needs a trusted steward while officials keep the convalescing prince away, which suits him lest zeal look like a bid for the throne (031) → chooses Brendan, a local hero driven out by his nephew, because a prince's help would look natural (142; reading §6.5) → options not shown → offers good terms as sincerity and wins him with the dead prince's pleading face (143, 145) → Brendan yields (143); Isaac dislikes himself because calculation outweighs his sincerity (145), thinks death at Brendan's hand fair if unmasked (141), and holds fear down by planning (062). | Private viewpoint. | 031, 062, 140–146 | OTE, CRB | R: manipulation; the volume presents his persuasion as effective and harmless and records his own judgment that calculation outweighs sincerity (145; reading §8.4). U: Brendan's reaction should he learn who Isaac is (141; reading §8.5). Links SW-C-0081, SW-R-0166, SW-R-0168. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0204 | sw.felix | Surfs the capture. | REVEALED_NOT_NEW | — | — | 126–128 | OTE | Keep thin. |
| SW-S-0205 | sw.cyril | Library Society; his father Wayne; fear of night water; Romaria. | REVEALED_NOT_NEW | — | Private. | 033, 037, 136–139, 157 | OTE, CRB | Keep. |
| SW-S-0206 | sw.wildianu | Spring-born; Diana; stayed for the boy; Irene’s wish. | REVEALED_NOT_NEW | — | — | 063, 070–074, 167–172 | OTE | Keep. |
| SW-S-0207 | sw.lana | Company head; responsibility; trust to rebuild. | DEVELOPMENT | — | Spoken. | 084, 134, 149–151 | OTE | Keep. |
| SW-S-0208 | sw.rick-horace, sw.darrell-horace, sw.ruferno | The brothers and the spirit. | REVEALED_NOT_NEW | — | — | 090–092, 106, 110–114, 119, 133 | OTE | Keep. |
| SW-S-0209 | sw.brendan-autred, sw.hans | Knight and servant. | REVEALED_NOT_NEW | — | — | 023, 035, 141–143, 166–169 | OTE | Keep thin. |
| SW-S-0210 | sw.louis, sw.nero, sw.bartholomeus, sw.owen-wright, sw.adolf-farron | Smaller states. | REVEALED_NOT_NEW | — | — | 012, 044, 061, 089, 154, 174–178 | OTE | Keep thin. |

Records at V11:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0211 | sw.monica | Reads and detaches a composite spell; Mirror Prison; decoy gate; twin summoning. | CAPACITY_CHANGE | — | — | 128, 148, 173, 175 | OTE | Keep. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0212 | sw.monica | Studies a master’s responsibility; three models. | GOAL_CHANGE, provisional | MacLaggan says she will understand when she teaches, and as a master she feels the weight (142) → after the battle realises she has not thought about a master's responsibility (192), sees another way to be an adult in Cyril's brooch lent to a guard (190), calls herself immature and hears Cyril say he is too (193) → options not shown → takes Cyril, MacLaggan and Bradford as models for being a master Isaac can be proud of (194) → tries to scold Isaac, is disarmed, judges herself immature (206, 207). | Private; spoken. | 142, 190, 192–194, 206, 207 | CRB | R: none given. U: the resolve is tested only comically (206, 207). Revises SW-C-0084 from transmission to deliberate study of other masters (reading §6.2). Links SW-C-0084, SW-R-0175. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0213 | sw.monica | Under the fog she slips into student speech, calls Cyril “Barney” and fears others’ eyes; after MacLaggan’s reading of Adolf she resolves at least to know that such feelings exist. | DISPOSITION_CHANGE | Fog: believes herself at Minerva in proportion to her memories (113) → fears others' eyes → options not shown → slips into student speech and calls Cyril "Barney" (111) → Cyril is angry at himself (131); Lesson: MacLaggan reads Adolf as wanting to redo his school days and to have Louis's attention (141, 143) → she lacks such an urge, could not ask her father for attention as a child, and recalls that failing to understand others broke things with Barney (143, 144) → options not shown → resolves at least to know such feelings exist (144) → repeats the reading to Louis, who laughs, and the attacks pause (152). | Student speech. | 111, 113, 131, 141, 143, 144, 152 | OTE, CRB | R: none given. U: the resolve is in her thought only (CRB); Cyril's reaction is relationship evidence, not a stated feeling (reading §6.4; SW-R-0178). Links SW-C-0088. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0214 | sw.felix | Duke’s politics; Baldia; the potion kept and refused. | REVEALED_NOT_NEW | Politics: trades intelligence on the Empire, Falfolia and Randall, and keeps Baldia, a backer from his assassination plan, as an ally under a gentleman's agreement (064–068, 073, 074); Potion: Baldia's rose tea holds a Roseburg love potion meant to tie Felix to Baldia's daughter (069, 071) → using it would be no fun; he must grant his wishes in a way he can truly smile at, for his dead friend and for Monica (077) → options not shown → keeps the vial to study and will not use it on anyone (077) → Wildianu says he chooses no means, and he laughs it off (078). | Private viewpoint. | 063–079 | OTE, CRB | R: refusal on principle; the reading gives joy and self-respect, not principle, and registers no change of disposition (reading §8.4; SW-C-0089). U: whether the refusal is ethical is kept open, and Wildianu's doubt stands (078). Links SW-C-0089, SW-R-0183. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0215 | sw.felix | Memory of his mother and a sibling; teaches Glen; disguised attendance. | REVEALED_NOT_NEW | Memory: mechanism not shown; he recalls his mother's pies and his promise to a sibling about to be born, and says he stopped remembering when Arc died and now can again (039, CRB); no cause is stated; Glen: Monica supervises the examination questions and cannot help → Isaac, who studied papers he could never sit, offers to teach (029) → calls Glen a younger brother who needs looking after (032); Lecture: attends disguised as a guard by arrangement with Isabel (205) → admits he involved her so that Monica could not scold him (207). | — | 029, 032, 039, 205, 207, 210 | OTE | R: none given. U: why the memory returns now is not stated (039; reading §6.6). Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0216 | sw.cyril | Removes his brooch to fight and calls Raul by name for the first time; the roll call; the wreath for Monica, missed; the slip “Father”; anger at himself over “Barney”; “my junior”. | RELATIONSHIP_CHANGE | Raul: fighting the pea, removes his brooch → calls Raul by name for the first time → Raul calls it friend-like (049, 050), later enjoys their quarrel (155); Fog: immune, sees the others regress (113) → shouts the old roll call → Monica answers and the others return (057, 112); Barney: Monica shows "Barney" a trust she never shows him (111) → angry at himself (131) → no act or further development shown (reading §6.4); Wreath: meant for Monica's birthday month, chance missed (061); Board game: falters that "Father" forbade vulgar games, then addresses the marquess differently (082; reading §6.7); Aftermath: asks Raul to look after his junior (158) → tells Monica he too is immature and his junior can grow (193). *Corrected at V13, 2026-12-13:* Raul’s “friend-like” answers Cyril’s threat to ban him from the house (V11 S14:E000458–E000460). The use of his name comes after it, and he answers that with a broad smile (V11 S14:E000470–E000471). | Spoken. | 049, 050, 057, 061, 082, 111–113, 131, 155, 158, 193 | OTE, CRB | R: a developing feeling for Monica; the reading records 131 as relationship evidence, not a stated feeling, and his care as unspoken and practical, in keeping with SW-C-0078 (reading §6.4, §6.7). U: none material. Links SW-C-0037, SW-C-0078, SW-R-0177, SW-R-0178. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0217 | sw.raul | Friendless childhood; fear of the book; friendship with Cyril. | REVEALED_NOT_NEW | — | — | 049, 086–089, 155, 157, 178 | OTE, CRB | Keep. |
| SW-S-0218 | sw.louis | Regressed to the Bad Boy; restored; money, violence and connections. | REVEALED_NOT_NEW | — | Northern speech under the fog. | 104, 119, 146, 149, 183, 189 | OTE | Keep. |
| SW-S-0219 | sw.adolf-farron | Prodigy, rival manqué, captured. | REVEALED_NOT_NEW | — | — | 132–137, 181, 189, 214 | OTE, CRB | Keep. |
| SW-S-0220 | sw.owen-wright | Redeems his compliance. | DEVELOPMENT | — | — | 092, 187, 188 | OTE | Keep thin. |
| SW-S-0221 | sw.bell-girl, sw.sloth | The bell’s maker; the endless winter. | REVEALED_NOT_NEW | — | — | 018–021, 218–223 | OTE | Keep thin. |
| SW-S-0222 | sw.bradford, sw.ugo-galletti, sw.maclaggan, sw.highorn, sw.raul-sister, sw.baldia, sw.vanessa-dee, sw.hubert-dee | Smaller states. | REVEALED_NOT_NEW | — | — | 024, 047, 063, 080, 096, 139, 156, 224–233 | OTE | Keep thin. |

Records at V12:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0223 | sw.monica | Reads an old-era device from a craft pattern; binds rings; rebuilt anti-curse barrier. | CAPACITY_CHANGE | — | — | 090, 091, 107, 194 | OTE | Keep. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0224 | sw.monica | Shock and tears at news of Cyril’s marriage talk and a chest that creaks; volunteers to play the villainess to spare him; shame when her dress gives way before him; all unnamed. Fears a feeling she cannot calculate and answers Isaac’s with instruments and a cold. | UNRESOLVED | Party: Curtis says Cyril has a marriage talk (161) → shocked without knowing why; her chest creaks (161, 162) → options not shown → leaves and cries, then pretends otherwise (161, 162) → consequence not shown; Plot: Raul proposes a villainess plot (169) → wish to spare Cyril embarrassment (reading §6.5) → options not shown → volunteers to play the villainess herself (170) → consequence not shown; Epilogue: her congratulations are cut off as her dress gives way and Cyril covers her (209) → shame → options not shown → says she is embarrassed (210) → consequence not shown; Isaac: he grips her wrist and says he wants her to realise how much he cares (068) → fears a feeling she cannot calculate (069) → options not shown → when he puts her hand on his racing heart, proposes to measure it with instruments, and later concludes he has a cold (070, 106) → consequence not shown. | Private; spoken. | 068–070, 106, 161, 162, 169, 170, 209, 210 | OTE, CRB | R: a romantic reading; the volume names none of these feelings and does not show, in her own words, whom they concern (reading §6.5, §8.5; SW-C-0093). U: what they will become (SW-P-0069). Links SW-R-0186, SW-R-0187. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0225 | sw.monica | As master: blames her own rule of six months’ theory when Isaac’s paper fails, and agrees that his practical training should begin, his first spell to be his own formula once finished; binds Hubert’s rings and recommends Norman. *Corrected at the V13 longitudinal reconciliation (SW-ERR-0008).* *Corrected at V13, 2026-12-13:* the six months of theory before practice are Minerva’s teaching, which she follows; she blames herself for applying it to him (V12 S20:E000173–E000178). | DISPOSITION_CHANGE | Isaac's paper, developing his paper of two winters ago, fails at a point only practice reveals (111) → blames her own rule of six months' theory (112, CRB) → options not shown → judges that his mana-control training can now begin and that his own formula, once finished, will be his first spell; the holiday work is revising the paper (112; V12 S20:E000172–E000203) → no practice is shown at V12 or V13 (*corrected at the V13 longitudinal reconciliation*); Hubert: rewrites his rings to seal his magic → asks him to tutor Norman and recommends Norman to Minerva (107). | — | 107, 111, 112 | OTE | R: none given. U: the apprenticeship's course is open (SW-P-0056). Continues SW-C-0084. Links SW-R-0186. Audited 2026-10-14 and corrected 2026-12-06 (SA-56); see the audit register at the end of this section. |
| SW-S-0226 | sw.felix | Eastern politics; road and furnace project. | DEVELOPMENT | — | Private viewpoint. | 020–029, 095, 104, 191 | OTE, CRB | Keep. |
| SW-S-0227 | sw.felix | Love stated; jealousy; prophecy of loss; Arc invoked. | RELATIONSHIP_CHANGE | Jealousy: learns she stayed at the Highorn mansion and hears her call the cipher's maker lovely (033, 077) → jealous → options not shown → grips her wrist and says he wants her to realise how much he cares, puts her hand on his racing heart (068, 070) → she proposes instruments and later diagnoses a cold (070, 106); Position: knows he is to her an indirect perpetrator, her parent's enemy → still hopes she will take his hand (105); Prophecy: Mary says he was born under the star of loss and will lose half the world in his eyes (171, 173) → thinks he still has Monica, who let him stay (172) → options: keep away from her or guard her closer (174) → choice not shown; Epilogue: sees her shame before Cyril (209, 210) → cannot move → options not shown → leaves, whispering Arc's name (211) → consequence not shown. | Private viewpoint. | 033, 068, 070, 077, 105, 106, 171–174, 209–211 | OTE, CRB | R: pursuit as harm; the volume shows force, a gripped wrist and a pinned hand, and his own retreat, treats the feeling as sincere and his position as her parent's enemy as an unresolved obstacle (reading §8.4). U: what the prophecy means is not said; recorded as prophecy, not prediction (reading §6.4; SW-P-0066). Links SW-C-0073, SW-C-0093, SW-R-0185. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0228 | sw.cyril | Asks Aurelia to decline the marriage talk, unable to promise to marry her later; feels he deceived his own heart without knowing how; aims to be respected by Monica as her senior. | UNRESOLVED | Aurelia, Mary's niece, would raise the adopted heir's standing, and the marquess tells him to choose a woman he wants to share his life with (164, 165) → appraisal not shown → options not shown → asks Aurelia to decline, saying he cannot promise to marry her later (166) → feels he deceived his own heart without knowing how (167); Later: feels useless as Highorn's heir (207) → names his aims: his adoptive father, his birth mother, and Monica's respect as her senior (208) → covers Monica when her dress gives way, red to the ears (209). | Private. | 164–167, 207–209 | OTE, CRB | R: a romantic feeling for Monica; the volume names none, and his stated aim is a senior's respect (reading §6.5; SW-C-0093). U: what the feeling will become (SW-P-0069). Links SW-C-0037, SW-C-0078, SW-R-0188. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0229 | sw.ray | Betrothal; the forbidden sentence; curse runaway; Frieda. | DEVELOPMENT | — | Spoken. | 132, 143, 145, 178, 185, 192, 204, 205 | OTE, CRB | Keep. |
| SW-S-0230 | sw.frieda-blanke, sw.henrik-blanke | Frank fiancée; dragon-killing brother. | REVEALED_NOT_NEW | — | — | 130, 157, 188–190 | OTE | Keep. |
| SW-S-0231 | sw.adeline, sw.ray-parents | Cruel guardian; the self-cursing mother. | REVEALED_NOT_NEW | — | — | 139, 185, 202, 203 | OTE | Keep. |
| SW-S-0232 | sw.hubert-dee, sw.norman | Toolmaker and sharp pupil; ancient artefacts withheld. | REVEALED_NOT_NEW | — | — | 079–085, 093, 107, 108 | OTE | Keep. |
| SW-S-0233 | sw.winter-ice-spirit, sw.kayan | Kayan devoured; the gate of audience. | REVEALED_NOT_NEW | — | — | 120–128 | OTE | Keep. |
| SW-S-0234 | sw.count-kerbeck, sw.sylvia, sw.isabelle, sw.mary, sw.louis, sw.carla, sw.nero, sw.lana | Smaller states. | REVEALED_NOT_NEW | — | — | 014, 015, 019, 094, 117, 119, 148, 171, 212–216 | OTE | Keep thin. |

Records at ANOTHER-UPPER:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0235 | sw.louis | Boyhood: brothel, jam, the textbook week, recruitment at eleven without ambition. | REVEALED_NOT_NEW | — | — | 013, 015–034 | OTE | Keep. |
| SW-S-0236 | sw.louis | The delinquent: disproportionate reprisals, theory from defeat, barriers as weapons. | REVEALED_NOT_NEW | — | — | 046, 083, 087, 108, 123, 159, 196 | OTE | Keep. |
| SW-S-0237 | sw.louis | Blind to goodwill, then apologising; love declared; the Sage vow as a marriage condition. | REVEALED_NOT_NEW, internal: GOAL_CHANGE | Goodwill: clinging to a wall, overhears Rutherford call him a giant blind to others' goodwill, and that Lionel and Rosalie had come to explain his incidents (183) → recalls Rosalie, Lionel, Owen and the people at Goa's; the words stab (184) → options not shown → gives Rosalie a flower hairpin and apologises (187) → consequence not shown; Love: Rosalie will leave to study medicine (199) → loneliness at not sharing her burden; recalls Shona's words and finds that what he wants is Rosalie's hands tending him (200, 202) → options not shown → declares his love and promises to come for her as a great mage (205) → she says she loves him (205); Vow: plans the senior-mage examination and the Corps to be proper for the woman he means to marry (207) → Birdland demands refinement, a house in the capital and a man fit to be a Sage (210) → options not shown → swears to become a Sage, asks Lionel for manners, seals his accent (210–212) → resolved to become a Sage only to marry Rosalie (212). The rumour that sent Louis to Birdland was Adolf's, unknown to Louis (215; reading §6.1). | Private; spoken. | 183, 184, 187, 199, 200, 202, 205, 207, 210–212, 215 | OTE, CRB | R: a public vocation; the narration says he resolved to become a Sage only to marry Rosalie (reading §8.2). The book's weighted judgment concerns goodwill, not violence, and graduation is a comic transformation, not a reform (reading §8.3). U: whether Birdland consents (reading §8.5). Links SW-C-0095, SW-C-0097, SW-R-0195, SW-R-0197. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0238 | sw.rosalie | Twenty mana; a Sage’s daughter; poisoning; medicine chosen; love declared. | REVEALED_NOT_NEW, internal: GOAL_CHANGE | Rope: follows Louis's tracks to stop him (113) → had never crossed the rope, fearing after-effects, trouble to others and her father's disgrace (115) → stay or cross (115) → crosses it (115) → mana poisoning; he carries her out (117), and she envies his freedom and defiance, since at her mana she may barely reach intermediate (121); Choice: watching the tournament, sees Rutherford, MacLaggan and Carla named as Sage candidates and Louis keeping pace (197) → frustration stronger than envy tells her she must choose (197) → options not shown → will leave next month to become a doctor like Woodman, thanking Louis for showing her that little mana is not everything (199) → declares her love (205); at medical school refuses suitors who come because her father is a Sage (214). | Private; spoken. | 113–117, 121, 153, 154, 197, 199, 201, 204, 205, 214 | OTE, CRB | R: Lionel calls the choice bearing her father's hopes (201); she frames it as made possible by Louis's demonstration that little mana is not everything (199) (reading §6.5). U: her father's regret (154) and her memory of his one dismissive sentence (204) never meet on the page; the relation is unresolved (reading §8.4). Links SW-R-0195, SW-R-0196. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0239 | sw.rutherford | The Rock-Cavern Mage; unique smoke; teaching by blows; a hidden high estimate. | REVEALED_NOT_NEW | — | Private estimate overheard. | 048, 104–106, 183 | OTE, CRB | Keep. |
| SW-S-0240 | sw.owen-wright, sw.adolf-farron | A clerk’s son’s dream; a noble rival’s envy, rumour and patronage. | REVEALED_NOT_NEW | — | — | 050, 078, 139, 145, 193, 215 | OTE | Keep. |
| SW-S-0241 | sw.lionel, sw.nate-wall | A prince incognito, blunt and kind, with an aim for his brothers; a dry guard. | REVEALED_NOT_NEW | — | — | 142, 166–173, 201, 211 | OTE | Keep. |
| SW-S-0242 | sw.majer, sw.maclaggan, sw.woodman | The Barrier Witch named; the Water-Biting Mage; the reluctant physician. | REVEALED_NOT_NEW | — | — | 118, 138, 149, 151, 193, 195 | OTE | Keep thin. |
| SW-S-0243 | sw.carla, sw.birdland-verde, sw.graham-sanders, sw.bradford, sw.mary, sw.raul | Sages of the time: the Star Spear; the father’s regret and outburst; the child Raul. | REVEALED_NOT_NEW | — | — | 147, 153–155, 209, 210, 215 | OTE | Keep thin. |
| SW-S-0244 | sw.duke-clockford, sw.emmanuel, sw.shona, sw.goa, sw.rou, sw.sally | The duke’s plan for the Sages; the brothel and diner figures. | REVEALED_NOT_NEW | — | — | 018, 020, 054, 203, 215 | OTE | Keep thin. |

Records at ANOTHER-LOWER:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0245 | sw.louis | Corps head and Barrier Mage; refined manner, unchanged temper; the Sages far off. | REVEALED_NOT_NEW | — | Polished speech. | 013, 016–018, 020 | OTE, CRB | Keep. |
| SW-S-0246 | sw.louis | Refinement misread: blind to how it looks, his own sarcasm overheard; investigator by old cunning; beaten by Monica, conceding yet not giving up; voice regained; carrying for others; married. | REVEALED_NOT_NEW | Refinement: greets Birdland as a perfect gentleman and does not notice how shaken Rosalie is (056, 059) → the Corps read a political marriage for the seat (061) → options not shown → tells Trajet he would not be engaged were she not the Waterworks Mage's daughter (066) → overheard, Rosalie weeps (122); she later concludes the engagement was for the seat and ends it (095, 116); Investigation: Rosalie pushed, Owen poisoned → recalls the brothel's need for cunning (083, 085) → controls information → exposes Adolf, who said roof where only stairs had been given out (136) → stamps on him as once promised (140); Selection: Monica's wordless summons breaks his barrier and she wins (107, 113) → judges she should be a Sage (114) → options not shown → will not give up, joking of darker means (114) → consequence not shown; Carriage: her memory unsealed, her first words apologise for troubling him (147) → options not shown → tells her of her father's conditions and his birth, and that with nothing to carry he will carry part of what she and Lionel bear (149, 150); in his old accent says he does not think it trouble (151) → she says she fell for a bold delinquent (153); they marry half a year after the investiture (165). | Northern accent in private. | 056, 059, 061, 066, 083–085, 095, 107, 113, 114, 116, 122, 126, 136, 140, 147, 149–151, 153, 165, 172 | OTE, CRB | R: a love story with a detective plot attached; the reading treats both strands as one, the misreading being a product of his own manner (reading §8.1). Nate states the reading the book endorses: his own conduct produced the rumours and his transformation looked fishy (126; reading §6.2). U: none material. Links SW-C-0100, SW-C-0102, SW-C-0104, SW-R-0205. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0247 | sw.rosalie | Corps doctor; doubts after overhearing Louis’s remark; amnesia from Glen’s sealing after Adolf’s push; ends the engagement as a means to the seat; memory unsealed by Louis; release; marriage. | REVEALED_NOT_NEW, internal: RELATIONSHIP_CHANGE | Doubt: overhears Louis's remark to Trajet (122) → weeps, knowing how she was thought of (122) → options not shown → act not shown → Glen, who saw her weep, later takes her fall for suicide (123); Amnesia: pushed from the roof by Adolf (136), her memory sealed by Glen (123) → diagnoses her own amnesia (071) → loves a remembered northern-accented boy and feels guilty toward her fiancé (090, 094) → from Lynn's words concludes the engagement was for the seat, and from Glen's that his kindness was too (095, 096) → ends the engagement (116) → recalls the boy, her pride in choosing medicine and his encouragement, wants to see him (132), and knows Adolf is not the one (133); Release: Louis unseals her memory and her first words apologise for troubling him (147) → in the carriage he speaks in his old accent (151) → says she fell for a bold delinquent (153); claims the fall caused her amnesia, sparing Glen official censure, motive not shown (162); marries Louis (165). | — | 052, 071, 090, 094–096, 116, 122, 123, 132, 133, 136, 147, 151, 153, 162, 165 | OTE, CRB | R: none given. U: her motive for the statement that spared Glen is not shown (162). Links SW-C-0100, SW-C-0101, SW-R-0205. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0248 | sw.glen | Runaway, confinement, apprenticeship; mercy misapplied; restricted. | REVEALED_NOT_NEW | Apprenticeship: after a mana runaway and confinement, fears magic (039, 040) → Louis offers lifelong confinement or apprenticeship, and names a third choice, to break out (041) → becomes his disciple; his fire runs wild under orders, and Louis tells him his runaway is no enemy (043, 044) → regains a fighter's pride, limited to fire attack and flight (044, 045); Sealing: having overheard Louis's remark and seen Rosalie weep (122), sees her fall → believes it suicide (123) → had decided not to use the spell (123) → seals all her memories with an incomplete, quasi-forbidden spell to prevent another attempt (118, 123), then shields his master by silence (124) → Louis names the risk, that she might never have woken (120); spared official censure by Rosalie's statement, his magic restricted by Louis (162). *Qualified at V13, 2026-12-13:* in the scene after the broken engagement he holds on to Louis’s cloak (ANOTHER-LOWER S20:E000462–E000479). | っす. | 038–045, 115, 118–124, 162 | OTE | R: mercy as an excuse; the book judges the act wrong but forgivable and does not let mercy excuse it (reading §6.3, §8.4). U: an unspoken feeling for Rosalie, noticed only by Louis, is not developed and is not given as a motive (115; reading §6.3). Links SW-C-0101, SW-R-0207, SW-R-0208. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0249 | sw.monica | Fifteen; wordless genius; terror of people; a new Sage; recluse. | REVEALED_NOT_NEW | Waiting room: Louis's polite greeting (100) → terror → options not shown → hides in a curtain and begs not to be killed, then demands a handicap or she will win (100, 101) → no handicap is allowed (101); Battle: at the bell, a wordless Spirit-King summons, a remote wind spell and an economy formula cast without chanting win the battle (107–113); she calls it only a lot of calculation (111); After: servile after victory → Louis says she won by skill and must not be servile (159) → asks how he can believe in himself; he says others believed in him; she names an adoptive mother and one friend (160) → called his fellow-intake, she fears him a little less (161) → made to repay a "debt", keeps a wordless illusion of him in the parade carriage (163). | Stammer. | 046, 047, 100, 101, 107–113, 159–163, 168 | OTE, CRB | R: none given; Louis's diagnosis that she trusts neither herself nor others is his (reading §6.5). U: her adoptive mother and friend are not named (reading §8.5). Links SW-C-0103, SW-R-0209. Audited 2026-10-14; see the audit register at the end of this section. |
| SW-S-0250 | sw.adolf-farron, sw.owen-wright | Attempted murder and coercion; arrest; the coerced friend protected. | REVEALED_NOT_NEW | — | — | 053–055, 133–140, 154–157 | OTE | Keep. |
| SW-S-0251 | sw.lionel, sw.nate-wall, sw.felix, sw.elliott | The monocle and friendship; the too-perfect prince and his friend. | REVEALED_NOT_NEW | — | — | 017, 023, 031–036, 092, 093, 142 | OTE, CRB | Keep thin. |
| SW-S-0252 | sw.rutherford, sw.majer, sw.woodman, sw.lynn | Refusals and recommendation; a teacher at work; a lobbyist; a literal spirit. | REVEALED_NOT_NEW | — | — | 029, 050, 067, 095, 103, 129–131, 170 | OTE | Keep thin. |
| SW-S-0253 | sw.birdland-verde, sw.mary, sw.graham-sanders, sw.emmanuel, sw.ray, sw.raul, sw.bradford | The Sages at the selection. | REVEALED_NOT_NEW | — | — | 060, 069, 098, 143–146 | OTE | Keep thin. |
| SW-S-0254 | sw.sally, sw.vivian, sw.shona, sw.carla | The mother saved at Nadin; Vivian's request; the grave; Carla's resignation. | REVEALED_NOT_NEW | — | — | 006, 019, 170, 172 | OTE | Keep thin. |

Records at V13:

| ID | Key | State before → after | Kind | Process: perception → appraisal/affect → options → act/speech → consequence | Persona/private; recipient; register | Obs. | Class | Rival; uncertainty |
|---|---|---|---|---|---|---|---|---|
| SW-S-0255 | sw.monica | Before: cannot spoil herself; knows no likes beyond maths and magic (041, 059). After: knows and claims her likes, buys for herself, asks her apprentice for a dish, goes out alone to find a favourite place (046, 059, 096, 276). | DISPOSITION_CHANGE, provisional | Outing: reads Lana's chatter as meant to cheer her (045) → wants to buy something for herself (045) → options not shown → buys a black-cat mug for her household (046) → shows it at home; Likes: Lana lists her likes (056) → surprise and self-discovery; calls herself greedy (059) → options not shown → accepts she cannot now give up shared coffee and pies (059) → consequence not shown; Request: Isaac asks what she wants (096) → appraisal not shown → asks for fish sauté (096) → he had already known (096); Alone: an empty house; loneliness recognised for the first time in long (275) → resolve (276) → goes out to find a favourite to show Lana (276) → meets the knights and Melissa (277–286). Reconciled: she had meant to give Isaac and Nero festival candy (391); the crowded street soon turns her thoughts to the library (391). | Private discovery; polite request to Isaac; plain to Lana. | 041, 045, 046, 056, 058, 059, 096, 275, 276 391 | OTE, CRB, NP | R: comic characterisation without lasting change (reading §6.2). U: generality away from Lana and Isaac untested; the solitary outing leads into Melissa's coercion. Links SW-C-0105, SW-R-0219, SW-R-0220. |
| SW-S-0256 | sw.monica | Before: unnamed distress and shame concerning Cyril (SW-S-0224). After: knows she loves him; believes his match broken off and him free; tells herself his embrace was the drug's doing. | KNOWLEDGE_CHANGE | Malfunction: thinks of the party; numbers will not enter (032, 033) → distress → options not shown → breaks Lana's cup and weeps (035, 036) → Lana's remedy (041); Analysis: two shocks differ in kind (102) → treats it as an unsolved problem (102) → no answer (102); Naming: Lana reports the match broken off (242) → relief, then despair at the relief (243) → Clifford names jealousy and liking (244) → the answer fits; blush and panic (245); Verification: wants to check the working (263) → reads a romance novel as a theorem (263) → cannot find the step (265); Update: Melissa asks of wife, fiancée, lover (290) → shakes her head each time (290); Embrace: Raul explains the incense (340) → agrees at once, as if persuading herself (340). *Corrected at V13, 2026-12-13:* the verification fails: she has already accepted the name, and cannot find the step. | Private; spoken to Clifford, Melissa and Raul, not to Cyril. | 032, 033, 035, 036, 039, 102, 242–245, 263–265, 290, 340 | OTE, CRB, NP | R: dependence or shame rather than love; the narration states the love in her focalization at S23:E000400 (reading §8.2). U: whether she believes the drug explanation (340). Links SW-K-0161, SW-K-0162, SW-K-0163, SW-C-0093, SW-C-0106. |
| SW-S-0257 | sw.monica | Before: asking for help learned (SW-C-0059). After: resolves to hide her love so as not to burden Cyril; asks leave merely to feel it; asks him only not to dislike her. | GOAL_CHANGE, provisional | Decision: content to work with him and be praised now and then; connection to those she deceived is enough; more would be greed (265) → fear of burdening him and many others (265) → options: reveal or hide (265) → hides (265) → consequence not shown; Permission: Melissa attacks "someone like me" (291) → asks whether liking alone may be allowed (292) → told to decide for herself (291) → consequence not shown; Request: Cyril demands to know what she is doing and offers help without accusing (330, 331, 333) → fear of being disliked (330) → lies that nothing troubles her and names the lie to herself (332) → takes his hem and asks him not to dislike her (335) → he embraces her (336). | Private; to Melissa; to Cyril. | 265, 289–292, 330–335 | OTE, CRB, NP | R: a junior's fear of losing a senior's good opinion (reading §8.2). U: whether the resolve to hide survives (SW-P-0069). Links SW-C-0106, SW-R-0215. |
| SW-S-0258 | sw.monica | Before: helped Lana when asked. After: wants to be relied on; helps as Lana's friend, not as a Sage; introduces her friends to one another. | RELATIONSHIP_CHANGE | Reciprocity: learns Lana hid her troubles to cheer her (073) → wants Lana's happiest marriage (073) → offers calculations (073); Patterns: Pollock's contempt (145) → speaks against it, then supplies the history (147, 148) → offers every valid pattern, 1,377, if Lana will rely on her (150, 151) → Lana calls her reliable (152); Thread: supplies cut off (156) → could pressure Seymour as a Sage (162) → helps as a friend and flies to Amberd (156, 162) → gold thread obtained (173). *Corrected at V13, 2026-12-13:* Lana’s reliance is not a condition of the offer; Monica says that it would make her happy (V13 S19:E000320). | Plain and warm to Lana; halting but firm to Pollock. | 073, 136, 145–156, 162, 173, 212 | OTE, CRB | R: a Sage's role pressure, refused (162). U: none material. Links SW-R-0219, SW-C-0015. |
| SW-S-0259 | sw.monica | Competence and public bearing persist; cold anger when Isaac is threatened, deferred to his signal; bathos on her own name. | PERSISTENCE | Threat: a pistol at Isaac's back (125) → cold anger; an enemy to remove (126) → Isaac's signal (126) → defers (126) → he disarms the man (128); Introduction: a loud viscount (234) → straight bearing, per Lana's advice (237) → names herself with her title (234) → Bernie remarks her growth (236); Climax: a hundred ice feathers (353) → appraisal not shown → chantless fire serpent (353) → bites her tongue on her name (356). Reconciled: the viscount first guesses her identity and Bernie means to cut him short; she confirms it with her full title (234). | Public self-presentation; stammer at the climax. | 050, 125, 126, 150, 155, 234, 236, 237, 302, 351, 353, 356 | OTE, NP | R: none given. U: none material. Links SW-S-0223, SW-S-0249. |
| SW-S-0260 | sw.felix | Before: ten years as the substitute prince erased his tastes. After: recovers meat dishes, pies and skewers, and resolves to set out his likes at Monica's table. | DISPOSITION_CHANGE, cumulative | Monica asks his favourite food (098) → nothing comes to mind (098) → memory of sick-room portions, rationing, even eating and naming the host's dish (099) *[Corrected at V13, 2026-12-13: he named the other person’s favourite or a local dish; no host is mentioned (V13 S16:E000493; SW-ERR-0040).]* → recalls meat pie and festival skewers (100) → Monica: no need to hold back in this house (101) → a place to be Isaac even if he loses all else (101). | Private viewpoint; 僕. | 096–101 | NP, CRB, OTE | R: none given; the narration states the cause without irony (reading §6.2). U: none material. Links SW-C-0105, SW-C-0081, SW-R-0218. Links SW-C-0082 (SW-CR-0942): Irene's wish that her child not forget what he likes (V10 obs. 172). |
| SW-S-0261 | sw.felix | Before: Mary's prophecy, his response open (SW-S-0227). After: reads it as the loss of Monica; resolves to act; enlists Nero. | GOAL_CHANGE, provisional | Return: believes Monica wore a girl-in-love's face before Cyril (085) → fears the balance will break (085) → options not shown → calls himself the worst for wishing Cyril nasty (086); Night: Monica asleep beside a romance novel (266) → cannot kiss her cheek now (266) → reads this life as half his world and the loss as Monica (267) → prays wordlessly, knowing prayer achieves nothing (267) → resolves to act; buys Nero's help with roast chicken (268) → plan not shown. | Private viewpoint. | 084–086, 266–268 | CRB, OTE | R: jealousy recast as fate; protection against the drug thread (reading §6.4). U: what he will do (SW-P-0078); what the prophecy means (SW-P-0066). Links SW-C-0038, SW-K-0165. |
| SW-S-0262 | sw.felix | Devotion and ruthless means persist, held at Monica's word; household care; a public declaration; she is flustered at being conspicuous, and that the words pass her by is inference; the armed coat, by the character list. *Qualified at V13, 2026-12-13:* “at Monica’s word” is limited to the V13 encounter with Clifford; at V12 he refuses her (V12 S16:E000366–E000371). The remark about a lovers’ quarrel comes from other onlookers, not from the stall women (V13 S18:E000157). | PERSISTENCE | Pistol: signals Monica not to act (126) → disarms the man in about four seconds (128) → offers the bullet back by the mouth (130) → releases him at her plea (130) → implies he meant to break the wrist (130); Street: calls her his precious person to the stall women (129) → they read a lovers' quarrel; whether she registers it is not shown, and she is flustered (inference; S18:E000171) (129); Household: lights her fire, cooks, keeps and wraps her staff, readies coat and soup (087, 161). | Courteous menace to Clifford; ritual leave-taking to Monica; a bow as "servant" to Anthony. | 087, 126–130, 158, 161, 229, 269, 368 | OTE, PX | R: none given. U: the coat's attribution rests on the card (368). Links SW-S-0227, SW-C-0065, SW-R-0217, SW-R-0246. |
| SW-S-0263 | sw.cyril | Disclosed: his father's name, Cecil Wayne; by a stranger's report a university acquaintance; the family in Ashendarte; the bar; the vow never to become like him. | REVEALED_NOT_NEW, internal: GOAL_CHANGE | Childhood: forbidden the rough districts by his mother (311) → follows his father after work (311) → sees him drunk and cursing in a bar (311) → vows never to become like him (311); Present: a stranger names him Cecil Wayne (309) → blood drains (309) → says only that the man is mistaken (309) → asks himself why his father could not have become such a man; wants a hat; tells Raul he is crowd-sick (309, 310). Reconciled: struck dumb, he covers his distress with a consenting lie to Raul (385); the stranger supposes Cecil Wayne left Ashendarte over the anti-mechanisation troubles (309). | Private memory; concealment to Raul. | 309–311 385 | OTE, CRB | R: none given. U: the father's later life is not given. Links SW-C-0037. |
| SW-S-0264 | sw.cyril | Protective anger; an embrace under a disinhibiting drug; words certified as true feeling; a wish that she want more; unaware of the drug. Feeling unnamed. | UNRESOLVED | Street: sees Monica enter a pleasure house (313) → cold anger from concern (314) → follows (314); Salon: sees her pinned (323, 337) → nearly chants an attack (337) → claims her as his companion and takes a key (323) → demands to know what she was doing and offers help without accusing (330, 331, 333); Request: she asks not to be disliked (335) → his mind goes white (S26:E000826) → embraces her before thinking (336) → narration: true feeling; he wishes she asked for more (338) → away from the incense he panics and condemns himself (339) → Raul sedates him (340). Reconciled: his visit rests on reading her cut-off congratulation as a request for advice (248); he addresses her as お前 (375) and grips her wrist to lead her out. | 私; archaic; protective. | 313, 314, 321, 323, 330–340 248, 375 | OTE, CRB, NP | R: the drug as cause; his own vocabulary is moral, not affective (reading §6.5, §8.3). U: what he feels (SW-P-0069); what Veronica wants with him (SW-P-0074). Links SW-C-0093, SW-R-0216, SW-K-0163. |
| SW-S-0265 | sw.cyril | Hidden care persists: dried fish for the cat, candy for Monica, a visit planned to hear her out; the cat's avoidance traced to his brooch. | PERSISTENCE | Cat: thinks the cat dislikes him (246) → guilt for attacking it in his runaway (246) → brings dried fish (246, 284) → the cat is absent (284); Visit: Raul says Monica cried alone (248) → thinks she wanted advice (248) → plans a visit before the holiday, with candy (251, 252, 308). Reconciled: he rather likes carrots but will not let one choose his way (392). | Candid to Raul. | 246–252, 284, 308 392 | OTE, CRB | R: none given. U: none material. Links SW-S-0228, SW-C-0078. |
| SW-S-0266 | sw.lana | First sustained account of her working life: constraints on an unmarried woman heading a company; her flaws; her reading of rivals; service; merchant pride. | REVEALED_NOT_NEW | Wager: Warren's contest (075) → reads his motive, jealousy of his father's regard (077) → options: refuse, or meet pride with pride (078) → accepts humiliating terms (078) → wins in substance, loses the vote (219, 221); Service: a poor boy at the stall (208) → treats him as a customer; a corsage as advertising (208) → explains the example to Rick (210). | わたし; formal and cold to Warren; plain to Monica. | 021–031, 061, 075–079, 145, 146, 188, 208, 210, 225 | OTE, CRB | R: none given. U: her father's view of her company is not shown directly. Links SW-C-0107, SW-W-0164. |
| SW-S-0267 | sw.lana | Before: hides her troubles; acts alone (060, 132). After: acknowledges her recklessness; lets Monica help; credits the workshop; accepted as boss. *Qualified at V13, 2026-12-13:* keeping the proposals from a grieving Monica is tact, and she meant to tell her (V13 S14:E000743; V13 S15:E000696). She had asked for Monica’s help at V06, welcomed it at V09 and declined it once at V10 (V06 S18:E000140–E000159; V09 S25:E000631–E000632; V10 S11:E000292–E000295). The self-reliant act is the night search. | DISPOSITION_CHANGE, provisional | Bars: seeks Pollock alone at night (132) → seized; rescued by Anthony (132–134) → sees her recklessness (135) → Monica's tears, Clifford's anger, Isaac's mediation (136–138) → vows not to go out alone at night (138); Help: Monica's offer (151) → accepts; calls her reliable (152); Credit: names each contribution (187) → Bartholomeus calls her his boss (188). | Plain to Monica; exclamatory. | 060, 132–138, 151, 152, 187, 188 | OTE, CRB | R: crisis behaviour only. U: generality untested. Links SW-R-0220, SW-R-0235. |
| SW-S-0268 | sw.clifford-anderson | New subject. Disclosed: a mother who dressed him as her accessory; Lana colouring his achromatic world; Lana his one exception. Shown: a proposal, an audit, leverage and force; models with his mother's smile; names Monica's feeling. | REVEALED_NOT_NEW, internal: DISPOSITION_CHANGE | Childhood: his mother dresses him to set herself off (200) → no likes or dislikes (200) → Lana dresses him for himself (200) → the world gains colour; Lana his first liked thing (201); Present: Lana apologises for exposing him (202) → most things do not matter; Lana excepted (202); Diagnosis: Monica's relief and despair (243) → analogy with himself (244) → names her jealousy and liking (244). | ボク and キミ; flat and tactless; cold leverage to Seymour. | 019, 020, 061–063, 103, 125, 127, 137, 143, 191, 199–202, 228, 239–244 | OTE, CRB, NP | R: coldness as cruelty, checked by his conduct (reading §6.7). U: the feeling's history beyond the childhood scene. Links SW-C-0110, SW-R-0221, SW-R-0227. |
| SW-S-0269 | sw.bartholomeus | Before: lifelong flight (107). After: vows not to run and keeps the vow. | GOAL_CHANGE | Blockade: refused by every supplier (105) → wants to flee and drink (107) → Monica calls him a fine adult (108) → confesses he fled his sister's execution (109) → she weeps; he thanks her (110); Chime: vows aloud not to run (117); Keeping: walks the town for cloth; persuades the strikers overnight (187) → "you are my boss" (188). *Corrected at V13, 2026-12-13:* the search for cloth comes before the spoken vow (V13 S17:E000079, E000624), so only the night with the strikers counts as keeping it. | 俺 with でさぁ; banter to Lana; candour to Monica. | 105, 107–110, 117, 119, 187, 188, 217 | OTE, CRB | R: none given. U: whether the vow holds when he learns Karina lives (SW-P-0077). Links SW-C-0108, SW-R-0223, SW-R-0235. |
| SW-S-0270 | sw.bart-sister (alias sw.karina-baal) | New subject. Before: a craftswoman in male dress, unaware she forged. After: imperial magic-technology adviser sent to Amberd; chooses not to meet her brother yet. Corrects V07's hearsay of her execution (identity notes). | ROLE_CONTEXT_CHANGE | Prison: arrested for forgeries (007) → no anger at the head; sorrow toward mother and brother (008) → her own account: no attachment to her works (010) → the emperor appoints her (011, 012); Amberd: sees her brother's name (176) → nearly breaks down (176) → hears of his regret (182) → not yet, not in his important time (183) → leaves Amberd before the exhibition (233). | あたし; childish endings; peer warmth to Monica. | 005–018, 165–183, 233 | OTE, CRB, NP | R: her reasons beyond timing are not given (183). U: the emperor's further aim (018). Links SW-C-0108, SW-R-0224, SW-R-0243. |
| SW-S-0271 | sw.bernie | Help as rivalry persists; an apology still unmade. | PERSISTENCE | Thread: Monica's distress (172) → arranges gold thread; calls her a troublesome rival (173); Apology: Karina's request (183) → says the one who owes an apology chooses its time (184) → cannot answer how to apologise to "the girl he hurt", Monica by SW-C-0027 (186); Escort: her cry for help (231) → offers his arm; tells her she has grown (231, 236). | Formal and teasing. | 170–173, 178, 184, 186, 230–238 | OTE, NP | R: none given. U: whether he apologises. Links SW-S-0188, SW-C-0027, SW-R-0225. |
| SW-S-0272 | sw.raul-sister | Ordered by her family to recover her adulterated product under threat of excommunication; coercive comedy; self-interested advice; secret protection; learns Monica's identity at the end. Reconciled at review (RV01): her attraction to Cyril, begun in V11 (V11 obs. 051), continues; she now knows his name, adoption and heirship from Raul; priorities food and shopping, then Cyril, then the clean-up; keeps Monica partly as a route to him (381, 382). | ROLE_CONTEXT_CHANGE | Order: her product sold adulterated (287) → threat of excommunication (281) → pursues the drug (287); Monica: takes her for a maid (285) → renames and drafts her (286) → pries out the love and advises self-permission as a favour to sell (288–293); Salon: swaps the house candy for her own (319); Raid: Monica's fire serpent (353) → recognises the youngest Sage (354). | Coarse, quick; nickname モニモニ. | 281, 283, 285–294, 303, 307, 319, 342–354 381, 382 | OTE, NP | R: kindness; the narration denies it (293). U: none material. Links SW-C-0087, SW-R-0233. Links SW-R-0249, SW-K-0178. |
| SW-S-0273 | sw.rick-horace | Learns letters to help Lana and writes to his brother; finds his strength of use; copies manners. | CAPACITY_CHANGE, provisional | Letters: writes to his brother (065) → learns letters to help Lana (065); Cloth: the young craftsmen and a stock-clearing (122) → his strength carries it (123) → his strength at last of use (123); Manners: watches Monica (071) → copies her (071). | Boyish; self-aware in love. | 027, 065, 066, 071, 122, 123, 210 | OTE, CRB | R: none given. U: none material. Links SW-S-0208; SW-P-0061 retired. |
| SW-S-0274 | sw.nero | Discloses that higher dragons take in what they eat, under conditions; bleeds in his other forms; grins about their source; bargains with Isaac. | REVEALED_NOT_NEW | Bargain: Isaac offers roast chicken (268) → agrees to help (268); Carriage: Isaac asks about his robe (271) → explains eating (271) → asked about his forms, grins (272) → explains that he bleeds and can die in them (273). | Bravado. | 088, 089, 247, 259–262, 268, 270–274, 368 | OTE, PX | R: the grin as bravado. U: the forms' source (SW-P-0081). Links SW-C-0013, SW-W-0167, SW-R-0232. |
| SW-S-0275 | sw.samuel-sloth, sw.ryud-klaasen, sw.veronica, sw.ria | Sloth: a disgraced Randall knight of a declining enchantment house, harbouring Lude. Lude: a weak-willed drug-maker, once of the knights' infirmary. Veronica: an ice upper spirit contracted to Sloth, seeking a person of rare constitution and attribute. Ria: a child-form ice spirit whose wish, by Veronica's reply, is eternal winter (strong inference). | REVEALED_NOT_NEW | Veronica: sees the incense's mana drawn to a silver-haired man (329) → "found at last" (329) → purpose not shown; Lude: drugged talk (326) → credits Sloth with his escape and the explosion (326) → Veronica indifferent (327). | Sloth coarse; Lude servile and polite; Veronica indifferent; Ria ぼく. | 254–258, 295–301, 305, 316, 324–329, 346–352, 368 | OTE, NP, CRB | R: Lude's report is drugged (326); Ria's identities are inferred or implied (reading §6.9). U: Veronica's aim (SW-P-0074); the outcome (SW-P-0079). Links SW-C-0109, SW-C-0086. |
| SW-S-0276 | sw.theodore | A timid self-styled biologist near thirty; his sealed box taken; bossed by Sloth; a comic shield in the raid. | REVEALED_NOT_NEW | Warehouse: wakes and sees the deal (253, 254) → sees his box in Sloth's bag (256) → protests (256) → threatened and put to work (257, 258). | Whining おれ. | 253–258, 296, 300, 303, 306, 307, 344, 345 | OTE | R: none given. U: who he is; the box (SW-P-0075). |
| SW-S-0277 | sw.warren-seymour | Before: plans to win and jilt Lana, jealous of his father's regard. After: concedes; proposes because he wants her; thinks her a good rival (card). | RELATIONSHIP_CHANGE | Proposal refused (030) → contempt (030) → a wager to humiliate (075, 077) → defeat (219) → concedes that the robe, publicity and selling were hers (221) → proposes sincerely; declined, clear-faced (221, 222). | 私 and 貴女. | 023, 030, 075, 077–080, 219, 221, 222, 368 | OTE, CRB | R: Lana's reading of his contempt is hers (030). U: none material. Links SW-R-0229. |
| SW-S-0278 | sw.seymour, sw.pollock | Seymour: a blockade out of love for a son lacking talent, checked by Clifford. Pollock: contempt as a test; recognition earned; a principle of history. | REVEALED_NOT_NEW | Seymour: his son lacks talent (227) → wants Lana as daughter-in-law (227) → blockades her suppliers (104, 227) → Clifford's leverage (228) → releases the suppliers (228); Pollock: drops her design (145) → Monica's history (148) → tests with Urka red (155) → recognises the work (160). | Seymour kindly in form; Pollock rough. | 023, 025, 104, 105, 139, 145, 149, 155, 160, 227, 228 | OTE, CRB | R: none given. U: none material. Links SW-R-0231, SW-R-0236. |
| SW-S-0279 | sw.anthony, sw.theodor, sw.michel | Randall knights in disguise hunting their order's disgraces; Anthony's ice magic sword and candy; Theodor's warning; Michel's push and offer of escape. | REVEALED_NOT_NEW | Theodor: meets Monica (278) → explains the pocket custom; a dog-shaped candy (278, 279) → warns of a noisy night (280); Michel: pushes Monica down (320) → whispers escape before a noisy night (322). | Anthony archaic; Theodor mild; Michel casual. | 051–054, 133, 134, 139, 157, 211, 277–280, 315, 316, 318, 320, 322, 368 | OTE, PX | R: Michel as merely an employee (card). U: Michel as the brother inside (strong inference); the outcome (SW-P-0079). |
| SW-S-0280 | sw.yuan-master, sw.kollwitz, sw.tsetsilia | Leonhardt visits the prison, appoints the artisans, arranges his sister's secret veil and sends Karina to Amberd; Kollwitz's lace "daughters"; Tsetsilia's secret betrothal; a coup and an assassination attempt by the card. | REVEALED_NOT_NEW | Leonhardt: sees Karina's box (011) → judges her eye (011) → appoints both artisans (012) → assigns the veil and Amberd (017, 018). | 余; comic imperial register. | 009, 011–018, 081, 369 | OTE, PX | R: none given. U: his further aim; the groom (SW-P-0080). Links SW-R-0243, SW-C-0031. |
| SW-S-0281 | sw.raul, sw.isabelle, sw.hubert-dee, sw.norman, sw.glen, sw.maclaggan, sw.majer, sw.claudia, sw.neil, sw.mrs-knowles, sw.tyler, sw.wildianu, sw.carla | Smaller states: Raul's carrot and sedative; Isabelle meets Lana; Hubert's pinch and ban; Norman fed well; Glen's banner and spice; MacLaggan and Majer judge the robes; Claudia discreet and with child; Neil a travelling mediator; Mrs Knowles's scones; Viscount Tyler; Wildianu in Erin (card); Carla's seven spells (mention). | REVEALED_NOT_NEW | *Qualified at V13, 2026-12-13:* Raul had also seen Monica crying alone, and tells Cyril so (V13 S22:E001430–E001454). | Raul calls Melissa 姉ちゃん; Claudia sharp; Isabelle お姉様. | 069, 192–215, 246–250, 260, 312, 321, 340, 341, 359–368 | OTE, PX | R: none given. U: the Ashley fate (SW-P-0076). Links SW-R-0244, SW-R-0245, SW-R-0247. |
| SW-S-0282 | sw.monica | Before: helped when asked, and joined others' plans (V12). After: takes the initiative in other people's bonds. | DISPOSITION_CHANGE, provisional | Karina: reads in Karina's face the same mixed feeling as in Bartholomeus's (181) → resolves she must tell, knowing an outsider should not (S20:E000787, S20:E000821) → tells Karina of his kindness and regret (182) → Karina declines for now; Bernie checks Monica's intervention (183, 184); Friends: wants above all to introduce Lana and Isabelle (212) → arranges the meeting (213) → Isabelle's fear of Lana's dislike is dispelled (215). | To Karina, plain; to Lana and Isabelle, warm. | 181–184, 212–216 | OTE, CRB | R: tact; her intervention is checked by Bernie and declined by Karina. U: generality untested. Links SW-C-0084, SW-R-0248. |
| SW-S-0283 | sw.monica | Before: at V03 she renounced Bernie's approval (SW-C-0014). After: asks his help and asks whether she did well. *Corrected at V13, 2026-12-13:* the cry for help to Bernie is about a sprained ankle that keeps her from the dressing room; the viscount comes after it. | RELATIONSHIP_CHANGE | Thread: supplies cut off (156) → flies to Amberd (171) → asks Bernie for gold thread, in plain speech (172) → he arranges it, calling her a troublesome rival (173); Party: sprained ankle, terror of the viscount (231, 234) → cries for his help and takes his arm (231) → asks whether she did well (390) → "so-so", after he calls her grown (236, 390). | Plain to Bernie in private, titled in public. | 171–173, 231–238, 390 | OTE | R: practical need only. U: neither speaks of the past; his apology is still unmade (186). Links SW-C-0014, SW-C-0027, SW-R-0226. |

**Audit register, 2026-10-14.** The character-state audit recorded in the [ledger architecture correction report](../08%20Audits%20and%20Manifests/SW_LEDGER_ARCHITECTURE_CORRECTION_REPORT.md) sampled 51 records against their readings and corrected the rows below. Each corrected row ends with an audit note. The original value of every changed field is kept here. Rows not listed are unchanged.

| Item | Record | Audit result | Fields changed | Original values |
|---|---|---|---|---|
| SA-01 | SW-S-0048 | Kind corrected | Kind | Kind: REVEALED_NOT_NEW; capacity extended |
| SA-02 | SW-S-0106 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty | Process: Sams’s words → Hilda’s account → vow → hires help. / Obs.: 147, 149, 150, 166, 170, 180 / Rival; uncertainty: R: none. U: none. |
| SA-03 | SW-S-0110 | MATERIAL_DEFECT | Kind, Process, Obs., Rival; uncertainty | Kind: REVEALED_NOT_NEW / Process: — / Obs.: 107, 128, 129, 135 / Rival; uncertainty: U: meaning of Arc. |
| SA-04 | SW-S-0123 | Kind corrected | Kind | Kind: DEVELOPMENT |
| SA-05 | SW-S-0124 | Kind corrected | Kind | Kind: DEVELOPMENT |
| SA-06 | SW-S-0125 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty | Process: — / Obs.: 115, 130; S22:E000095 / Rival; uncertainty: U: change. |
| SA-07 | SW-S-0127 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty | Process: — / Obs.: 147, 149, 183, 197 / Rival; uncertainty: U: motive. |
| SA-08 | SW-S-0130 | GENUINELY_UNRESOLVED | Process, Obs., Rival; uncertainty | Process: — / Obs.: 018, 083, 127, 152, 182 / Rival; uncertainty: R: none. U: what he concludes. |
| SA-09 | SW-S-0139 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty | Process: Lynn’s attack → hesitation → request → success. / Obs.: 005, 015 / Rival; uncertainty: R: one episode. U: durability. |
| SA-10 | SW-S-0140 | Kind corrected | Kind | Kind: DEVELOPMENT |
| SA-11 | SW-S-0142 | MATERIAL_DEFECT | Process, Obs., Rival; uncertainty | Process: Bridget’s account → the wish to know → the infiltration. / Obs.: 157, 179, 190 / Rival; uncertainty: R: none. U: what she concludes. |
| SA-12 | SW-S-0143 | MATERIAL_DEFECT | Kind, Process, Obs., Rival; uncertainty | Kind: REVEALED_NOT_NEW / Process: — / Obs.: 143, 211, 213 / Rival; uncertainty: U: her conclusion. |
| SA-13 | SW-S-0146 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty | Process: — / Obs.: 025, 062, 124, 166 / Rival; uncertainty: R: none. U: what he concludes. |
| SA-14 | SW-S-0157 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty | Process: The answer checked → the emperor’s refusal → threat → bargain. / Obs.: 009, 061, 064 / Rival; uncertainty: R: necessity. U: durability. |
| SA-15 | SW-S-0158 | MATERIAL_DEFECT | Process, Obs., Persona/private; recipient; register, Rival; uncertainty | Process: Diary → refusal of sacrifice → the drawer → the reveal. / Obs.: 084, 259, 283, 291 / Persona/private; recipient; register: Spoken. / Rival; uncertainty: R: none. U: the response. |
| SA-16 | SW-S-0159 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty | Process: Father’s case known → cannot → diary → resolve. / Obs.: 182, 241, 253 / Rival; uncertainty: R: none. U: outcome. |
| SA-17 | SW-S-0160 | MATERIAL_DEFECT | Kind, Process, Persona/private; recipient; register, Obs., Rival; uncertainty | Kind: REVEALED_NOT_NEW / Process: — / Persona/private; recipient; register: Private. / Obs.: 180, 181, 240 / Rival; uncertainty: U: the feeling. |
| SA-18 | SW-S-0162 | PRESENT_ELSEWHERE | Process, Rival; uncertainty | Process: — / Rival; uncertainty: Retrospective. |
| SA-19 | SW-S-0165 | PRESENT_ELSEWHERE | Process, Obs., Persona/private; recipient; register, Rival; uncertainty | Process: Porter → certainty → arrest → resolve. / Obs.: 199, 202, 208, 260 / Persona/private; recipient; register: Private. / Rival; uncertainty: U: the misunderstanding. |
| SA-20 | SW-S-0175 | PRESENT_ELSEWHERE | Process, Persona/private; recipient; register, Rival; uncertainty | Process: Reveal → tears → plan → agreement. / Persona/private; recipient; register: Spoken. / Rival; uncertainty: R: none. U: none. |
| SA-21 | SW-S-0177 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty, Kind | Process: — / Obs.: 119, 120, 126 / Rival; uncertainty: U: her feeling. / Kind: GOAL_CHANGE |
| SA-22 | SW-S-0178 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty | Process: — / Obs.: 147–151, 173, 182 / Rival; uncertainty: Keep. |
| SA-23 | SW-S-0179 | MATERIAL_DEFECT | Kind, Process, Persona/private; recipient; register, Obs., Rival; uncertainty | Kind: REVEALED_NOT_NEW / Process: — / Persona/private; recipient; register: Private. / Obs.: 076–081 / Rival; uncertainty: Keep. |
| SA-24 | SW-S-0180 | PRESENT_ELSEWHERE | Process, Rival; uncertainty | Process: Diary → accident → release. / Rival; uncertainty: R: none. U: none. |
| SA-25 | SW-S-0181 | Kind corrected | Kind | Kind: DEVELOPMENT |
| SA-26 | SW-S-0182 | MATERIAL_DEFECT | Kind, Process, Persona/private; recipient; register, Obs., Rival; uncertainty | Kind: REVEALED_NOT_NEW / Process: — / Persona/private; recipient; register: — / Obs.: 008–011, 066, 180 / Rival; uncertainty: Keep. |
| SA-27 | SW-S-0190 | PRESENT_ELSEWHERE | Process, Rival; uncertainty | Process: — / Rival; uncertainty: Keep. |
| SA-28 | SW-S-0191 | MATERIAL_DEFECT | State, Kind, Process, Obs., Rival; uncertainty | State: Fears a future self who disappoints; hopes to end the mission proudly. / Kind: DEVELOPMENT / Process: — / Obs.: 061, 063 / Rival; uncertainty: Keep. |
| SA-29 | SW-S-0192 | MATERIAL_DEFECT | State, Kind, Process, Obs., Rival; uncertainty | State: Talks to Hilda at length; asks a personal favour; thanks Lana cleanly; unsettled by her name. / Kind: DEVELOPMENT / Process: — / Obs.: 010, 131, 165, 171 / Rival; uncertainty: Keep. |
| SA-30 | SW-S-0194 | MATERIAL_DEFECT | Kind, Process, Obs., Rival; uncertainty | Kind: DEVELOPMENT / Process: — / Obs.: 173, 177 / Rival; uncertainty: Keep. |
| SA-31 | SW-S-0196 | MATERIAL_DEFECT | State, Kind, Process, Rival; uncertainty | State: Sees the scars; resolves to protect; makes gifts. / Kind: DEVELOPMENT / Process: — / Rival; uncertainty: Keep. |
| SA-32 | SW-S-0199 | Kind corrected | Kind | Kind: DEVELOPMENT |
| SA-33 | SW-S-0200 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty, Kind | Process: Anger → words recalled → advice. / Obs.: 049, 099–103, 153 / Rival; uncertainty: Keep. / Kind: DEVELOPMENT |
| SA-34 | SW-S-0201 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty, Kind | Process: — / Obs.: 040, 160, 163, 164 / Rival; uncertainty: Keep. / Kind: DEVELOPMENT |
| SA-35 | SW-S-0202 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty | Process: — / Obs.: 135, 138 / Rival; uncertainty: Keep. |
| SA-36 | SW-S-0203 | PRESENT_ELSEWHERE | Process, Rival; uncertainty, Kind | Process: — / Rival; uncertainty: Keep. / Kind: DEVELOPMENT |
| SA-37 | SW-S-0211 | Kind corrected | Kind | Kind: DEVELOPMENT |
| SA-38 | SW-S-0212 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty, Kind | Process: Realisation → models → resolve. / Obs.: 142, 192–194, 206 / Rival; uncertainty: Keep. / Kind: DEVELOPMENT |
| SA-39 | SW-S-0213 | MATERIAL_DEFECT | State, Kind, Process, Obs., Rival; uncertainty | State: Barney surfaces under the fog; resolves to know others’ feelings. / Kind: REVEALED_NOT_NEW / Process: — / Obs.: 111, 143, 144 / Rival; uncertainty: Keep. |
| SA-40 | SW-S-0214 | MATERIAL_DEFECT | Kind, Process, Rival; uncertainty | Kind: DEVELOPMENT / Process: — / Rival; uncertainty: Keep. |
| SA-41 | SW-S-0215 | GENUINELY_UNRESOLVED | Process, Obs., Rival; uncertainty | Process: — / Obs.: 029, 032, 039, 205, 210 / Rival; uncertainty: Keep. |
| SA-42 | SW-S-0216 | MATERIAL_DEFECT | State, Kind, Process, Obs., Rival; uncertainty | State: Fights unbrooched; the roll call; the wreath; “Father”; “my junior”. / Kind: DEVELOPMENT / Process: — / Obs.: 049, 057, 061, 082, 131, 158, 193 / Rival; uncertainty: Keep. |
| SA-43 | SW-S-0223 | Kind corrected | Kind | Kind: DEVELOPMENT |
| SA-44 | SW-S-0224 | MATERIAL_DEFECT | State, Kind, Process, Obs., Rival; uncertainty | State: Unnamed distress and shame concerning Cyril; blind to Isaac’s feeling. / Kind: DEVELOPMENT / Process: Shock → tears → shame. / Obs.: 069, 106, 161, 162, 210 / Rival; uncertainty: Keep. |
| SA-45 | SW-S-0225 | PRESENT_ELSEWHERE | State, Process, Rival; uncertainty, Kind | State: As master: practice begun; Norman recommended. / Process: — / Rival; uncertainty: Keep. / Kind: DEVELOPMENT |
| SA-46 | SW-S-0227 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty, Kind | Process: — / Obs.: 033, 068, 105, 171–174, 211 / Rival; uncertainty: Keep. / Kind: DEVELOPMENT |
| SA-47 | SW-S-0228 | MATERIAL_DEFECT | State, Kind, Process, Rival; uncertainty | State: Marriage talk unanswered; aim to be respected by Monica. / Kind: DEVELOPMENT / Process: — / Rival; uncertainty: Keep. |
| SA-48 | SW-S-0237 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty, Kind | Process: Malice-keen → overhearing → apology → love → vow. / Obs.: 183, 184, 187, 202, 205, 210, 212 / Rival; uncertainty: Keep. / Kind: REVEALED_NOT_NEW |
| SA-49 | SW-S-0238 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty, Kind | Process: Deference → choice. / Obs.: 113–117, 121, 197, 199, 204, 205, 214 / Rival; uncertainty: Keep. / Kind: REVEALED_NOT_NEW |
| SA-50 | SW-S-0246 | MATERIAL_DEFECT | State, Process, Obs., Rival; uncertainty | State: Investigator by old cunning; beaten by Monica and conceding; voice regained; carrying for others; married. / Process: Polish → misreading → own voice. / Obs.: 083–085, 114, 136, 150, 151, 165, 172 / Rival; uncertainty: Keep. |
| SA-51 | SW-S-0247 | MATERIAL_DEFECT | State, Process, Obs., Rival; uncertainty, Kind | State: Corps doctor; doubts; amnesia; release; marriage. / Process: Doubt → amnesia → recovery. / Obs.: 052, 071, 095, 116, 132, 151, 165 / Rival; uncertainty: Keep. / Kind: REVEALED_NOT_NEW |
| SA-52 | SW-S-0248 | PRESENT_ELSEWHERE | Process, Rival; uncertainty | Process: Fear → pride → mercy → restriction. / Rival; uncertainty: Keep. |
| SA-53 | SW-S-0249 | PRESENT_ELSEWHERE | Process, Obs., Rival; uncertainty | Process: — / Obs.: 046, 047, 100, 107–113, 159–161, 168 / Rival; uncertainty: Keep. |
| SA-54 | SW-S-0158 | MATERIAL_DEFECT | State, Rival; uncertainty | State: Reveals herself to Porter, Isaac and the council; asks for help. / Rival; uncertainty: R: none. U: the response; what Isaac learns at V08: sections 6.6 and 7.1 say she reveals herself to him through Nero, while section 7.8 (SW-K-0106) says only that he knows the Witch knows his name. |
| SA-55 | SW-S-0182 | MATERIAL_DEFECT | Process | Process (segment): gives her the charm; choked by Louis → drops his brooch, lets his excess mana run wild and freezes Louis, preferring to break correctness over passive goodness; |
| SA-56 | SW-S-0225 | MATERIAL_DEFECT | State, Process | State: As master: blames her own rule of six months’ theory when Isaac’s paper fails, and starts his practice; binds Hubert’s rings and recommends Norman. / Process (segment): → starts his practice, his first spell to be his own new formula (112) → consequence not shown; |

*SA-54 to SA-56 were added at the V13 longitudinal reconciliation, 2026-12-06. They are not audit samples: each corrects a row found wrong against the source through reading errata SW-ERR-0005, SW-ERR-0006 and SW-ERR-0008, and keeps the original values here.*

## 1A. Monograph qualification decisions — SW-MQ

Owns the project's individual character-monograph qualification decisions under initiation policy section 5.5.1 and architecture section 7. It is not a readiness record: qualification is a literary judgment that a differentiated personal portrait is supported, and it confers no reconstruction readiness. Readiness stays in section 8 (SW-RD).

Fields: ID; local key and display name; assessment boundary; outcome (QUALIFIED_PENDING, COMPLETE_AT_BOUNDARY, DEFERRED_EVIDENCE or REASSESS_AFTER_REVISION); rationale on the standard's three tests (convergent evidence; variation across contexts or interlocutors; constraints or counterexamples that rule out a generic sketch); largest gaps, each with its cause (source limit, capture gap, routing gap or unresolved conflict); next review trigger; evidence locations; monograph path, entered only once a real document exists; acceptance references for the self-containment review and the fidelity review, recorded separately; reviewer and date. An outcome change appends a new row for the subject that cites the row it replaces; earlier rows are never rewritten.

Records at V13, assessment boundary Japanese LN V01–V13 and the four companions (V13 reading 1.0, master ledger 1.21, claims ledger 1.1), reviewer the V13 architecture and role-gap reviewer, 2026-12-06, accepted by the integrator. The assessment considered every character for whom the readings or cumulative homes hold differentiated evidence, not only leads; three evidence censuses were made by independent contexts. None of the four monographs that existed at V12 had passed a section 5.5.1 review, so none is COMPLETE_AT_BOUNDARY. Tallies: 19 QUALIFIED_PENDING (4 with existing monographs, 15 new) and 54 DEFERRED_EVIDENCE. Until every QUALIFIED_PENDING subject has an accepted monograph, no gate, synthesis or release may describe the character layer as complete.

| ID | Key | Character | Outcome | Rationale | Largest gaps | Next review trigger | Evidence locations | Readiness note | Monograph path | Acceptance references |
|---|---|---|---|---|---|---|---|---|---|---|
| SW-MQ-0001 | sw.monica | Monica Everett | QUALIFIED_PENDING. Existing monograph v1.0 (V12 plus companions) is the V12-boundary portrait; a V13-boundary successor meeting §5.5.1 is required (impact §2.6: GENERAL_REVISION). | Eligibility is beyond question: interior access in every unit; development with mechanisms across thirteen numbered units and four companions. V13 materially changes the portrait in three dimensions the V12 monograph treats thinly or not at all: romantic and intimate psychology (the feeling named, verified and hidden; obs. 032–039, 102, 243–245, 263–265, 330–340; SW-C-0106; SW-CR-0920, SW-CR-0939), preferences and ordinary life (obs. 041–046, 056–059, 068, 096, 261, 276; SW-C-0105) and her relation to Bernie (SW-CR-0940). The V12 monograph lacks an operational profile, source-language speech anchors and a consolidated capabilities account (impact §3). | Her own words about the feeling are few (SW-RD-0067: source limit); whether the resolve to hide survives (SW-P-0069); the meaning she gives the embrace (obs. 340: unresolved by the text). | Acceptance of the successor (→ COMPLETE_AT_BOUNDARY); the next admitted unit; any revision of SW-C-0106, SW-C-0023 or SW-C-0093. | V13 §§6.2, 6.3, 7.1, 8.2, 8.3; SW-S-0255–0259, 0282, 0283; SW-R-0215, 0218, 0219, 0226, 0228, 0234, 0248; the V12 monograph and its sources (§14.1). | — | — | — |
| SW-MQ-0002 | sw.felix | Isaac Walker | QUALIFIED_PENDING. Existing monograph v1.0; V13-boundary successor required (impact §2.7: GENERAL_REVISION). | Extensive interior from V01 (content withheld until V08) to V13; two of the V12 thesis points move at V13: the lost tastes are narrated and partly recovered (obs. 096–101; S16:E000504; SW-CR-0942), and the prophecy is read as the loss of Monica with a resolve to act (obs. 266–268; SW-CR-0924; SW-P-0078). His love now faces a rival he has identified (obs. 085–086). The V12 monograph is weakest on preferences, capabilities and operational profile. | His plan (SW-P-0078: source limit at V13); whether the overlay of Arc has ended (source limit); his life in Erin (no Erin scenes in V13: source limit). | Acceptance of the successor; his next act toward the prophecy; any revision of SW-C-0038, SW-C-0065, SW-C-0073. | V13 §§6.2, 6.4, 7.2; SW-S-0260–0262; SW-R-0217, 0218, 0232, 0246; the V12 monograph's sources. | SW-RD-0060 UNASSESSED; 0061, 0068 INSUFFICIENT_EVIDENCE. | — | — |
| SW-MQ-0003 | sw.cyril | Cyril Ashley | QUALIFIED_PENDING. Existing monograph v1.1; V13-boundary successor required (impact §2.8: GENERAL_REVISION). | Viewpoint scenes in thirteen units. V13 discloses the father as Cecil Wayne, with Ashendarte and the remembered vow (obs. 309–311; SW-CR-0923); gives the one unpretexted act of care, under a drug, certified as true feeling (obs. 336–338); and makes him the unknowing point where Melissa's infatuation, Veronica's search and the Ashley "fate" converge (obs. 329, 367, 381). | His feeling (unnamed: source limit, and a negative constraint for any model); whether he remembers the embrace (source limit); the father's later life (source limit); Veronica's purpose (SW-P-0074). | Acceptance; any scene between Monica and Cyril; SW-P-0074, SW-P-0076. | V13 §§6.5, 7.3, 8.3; SW-S-0263–0265; SW-R-0216, 0239, 0244, 0245, 0249. | SW-RD-0064 UNASSESSED; 0065, 0069 INSUFFICIENT_EVIDENCE. | — | — |
| SW-MQ-0004 | sw.louis | Louis Miller | QUALIFIED_PENDING. Existing monograph v1.0 is current at its V12-plus-companions boundary; V13 was reviewed and contains no material Louis evidence (obs. 317 and references only; impact §2.9). The monograph does not meet §5.5.1 (no operational profile; no source-language anchors; no explicit abstention statement; impact §3), so under architecture §7 it is pending until a bounded conformance pass and both acceptance reviews are complete. WP1 C-P07 (Vivian's request) is a separate erratum. |  | Numbered-track interior is short and strategic (source limit); prequel interior arrives last (revelation order). | Completion and acceptance of the conformance pass; any unit with Louis evidence; SW-P-0053, 0071, 0073. | The existing monograph; ANOTHER-UPPER and ANOTHER-LOWER §§6–7; SW-C-0017, 0033, 0043, 0095–0104. | SW-RD-0062 UNASSESSED; 0063 INSUFFICIENT_EVIDENCE. | — | — |
| SW-MQ-0005 | sw.lana | Lana Colette | QUALIFIED_PENDING. Priority 1. | *(a) Convergent* across eleven units: care in the grammar of irritation from V01 (V01 obs. 031, 045–047) through V03 (obs. 011) to EXTRA09 (obs. 106–108); a merchant's eye from V02 (§7.7) through V06 (obs. 122) to V13 (§6.6); anger specifically at not being consulted (V09 obs. 010; V10 obs. 149). Interior in V02, V03, V09, EXTRA09, V12's secret episode and eight V13 sections. *(b) Variation:* to Monica exaggerated cheer and withheld complaint; to Warren polished manners and rank used as a check she admits (obs. 031); to Clifford unguarded shouting; to Pollock suppressed tears and endurance (obs. 145, 160); to Rick and Norman a deliberate adult example (S21:E000901; obs. 208, 210); to Isaac a friend's elder brother's courtesy chosen with thought (obs. 141); to Isabelle mutual deference (obs. 213). *(c) Constraints:* she breaks her own merchant's rule against swallowing rumours and feels guilty (obs. 242, 359); she concedes that nothing came from her alone, then adds that she studied (obs. 146); three observers name her overspending (obs. 061); her night search for Pollock is reckless and she vows not to repeat it (obs. 132–138; SW-S-0267, DISPOSITION_CHANGE, provisional). Private aims are stated (a company of her own with her father's as model, not rival; never to marry for profit; Monica's clothes only once her company is first-rate; obs. 024, 062, 225). Speech: わたし; brisk わ/のよ; formal refusal 「謹んでお断りいたします」 (V13 S22:E000234); 「もうっ、クリフの馬鹿っ！」 (V13 S29:E000027). | Pre-V13 interior is mostly seen through Monica (source structure); her father is off stage (source limit, SW-RD-0070); no SW-S rows at V04 or V08 and a folded V12 secret episode (capture gap); her adult life outside the company (source limit); a small tension between Monica's reading of her "blush" and the reading's model-not-lover account (obs. 083, 190). | Acceptance; Lana's next commercial plot; any revision of SW-C-0015, 0105, 0107. | V13 §§6.2, 6.6, 7.4, secret episode (obs. 359–367); S3 F14–F18; V02 §6.11; V03 §§6.5–6.6; EXTRA09 §§6.3, 7.4; V10 §§6.2, 7.4; V12 obs. 212–216; SW-S-0020, 0041, 0196, 0266, 0267; SW-R-0219–0222, 0230, 0235–0237, 0247; SW-C-0015, 0105, 0107. | SW-RD-0070 UNASSESSED (recognition profile; commerce and friendship domain). Qualification does not change it. | — | — |
| SW-MQ-0006 | sw.bartholomeus | Bartholomeus Baal | QUALIFIED_PENDING. Priority 1. | Interior in six units (V03 four segments; V05 chs 2–3; V06 ch. 3 and epilogue; V07 ch. 1, ch. 7 and secret episode; V10 ch. 2; V13 chs 5 and 10). *(a)* Protective adult care (V06 obs. 207, 「ガキは大人を頼っていいんだよ」 (V06 S26:E000271); V07 obs. 005, 015; V13 obs. 108–110); generalist competence and a self-rating as second-rate (V07 obs. 008; V13 obs. 109, 119, 187); comic romantic misreadings (V05 obs. 057; V10 obs. 044). *(b)* Elder-brotherly to Monica and the recipient of her first request for help (V07 obs. 005; SW-C-0052); banter, then "boss" to Lana (obs. 188); patient with the ice-spirit girl (obs. 119); a merchant's reading of Warren (obs. 224); a patron's client to Mary (V07 obs. 224). *(c)* Forger, gambler, the man who laced the Witch's cake (V03 obs. 074; V05 obs. 035, 048); flight and drink as habit against the advice he gave Monica (obs. 107); the lie that shaped his sister's fall (V07 obs. 009; obs. 109); 「誇りはなくとも、意地はある」 (V07 S13:E000153) (V07 obs. 014). *Development:* V07's retrospect gives the cause; V13 completes a change: flight, vow, vow kept (obs. 105–117, 187–188; SW-S-0269, GOAL_CHANGE; SW-CR-0925). Speech: 俺; でさぁ, ですぜ; oaths (S17:E000624); わっはー shared with Karina (obs. 377). | His years between V09 and V13 (source limit); whether the master he struck (V03 obs. 124) framed Karina (strong inference, not stated in the text: SW-K-0187; SW-ERR-0012); V05, V06 and V10 ledgered as "keep thin" (capture gap); his reaction when he learns Karina lives (SW-P-0077). | Acceptance; SW-P-0077; his next appearance. | V13 §§6.8, 6.10, 7.6; obs. 105–121, 187–189, 217–224; V07 §§6.1, 6.7, obs. 003–016, 224; V03 focalized segments, obs. 074, 077, 080, 090, 124; V05 obs. 035, 048, 057, 063, 065; V06 obs. 067–068, 207; V10 obs. 044, 102–103; SW-S-0060, 0151, 0269; SW-R-0115, 0117, 0223, 0235; SW-C-0108. | SW-RD-0071 (and 0066) INSUFFICIENT_EVIDENCE. | — | — |
| SW-MQ-0007 | sw.bernie | Bernie Jones | QUALIFIED_PENDING. Priority 2. | Interior in V03 (prologue, chs 4–5), V05 (secret episode), V09 (ch. 2 segment) and V13 (chs 8, 10). *(a)* Help given in a guarded or ungracious form with a residue of envy, across two concentrated sequences: the V03 protective lie (obs. 056), the V09 workshop lent "because Monica relied on him" (obs. 029–030), the V13 thread and escort (obs. 173, 231); envy at V03 obs. 046 (he read all her papers and took a dark satisfaction in having cared for her and trampled her) and at V13 obs. 171 (he did not know she could fly). *(b)* Rescuer, possessive helper, envious accuser, protector who demands gratitude, rival and escort to Monica; a protective liar to Cyril; formal suspicion to the impostor (V03 obs. 051); business respect to Karina and Lana (obs. 170, 230); complaint about Hubert (S20:E000855–E000859). *(c) Self-report against conduct:* he says he helped from a noble's duty, not friendship (V04 obs. 035), against V03 obs. 046; at V13 he states a principle about the timing of apologies (obs. 184) that the narration turns on his own unmade apology to "the girl he hurt" (obs. 186). Development: KNOWLEDGE_CHANGE at V03, DISPOSITION_CHANGE at V04 (envious former friend to rival and future ally), PERSISTENCE at V13 (SW-S-0053, 0074, 0271). Speech: 僕; distant 貴女 even when protecting her; formal です/ます; エヴァレット魔法伯 at the V04 parting; formal and teasing at V13 (「なんて世話の焼けるライバルだろう」 V13 S20:E000500). | His motive (repentance or possession) is withheld by design (SW-C-0027: source limit); family and his brother's death off stage (source limit); the earldom V09–V12 seen in glimpses (source limit); V05 and V09 states in clusters (capture gap). | Acceptance; his apology; his next appearance. | V03 §§6.1, 6.6–6.7, 7.3, obs. 001–009, 035, 042, 046, 050–056; V04 §6.4, obs. 034–038; V05 obs. 028, 181; V09 obs. 022–023, 029–030; EXTRA09 obs. 049; V11 obs. 111, 144, 225; V13 §7.7, obs. 165–186, 230–238, 390; SW-S-0053, 0074, 0120, 0271, 0283; SW-R-0043, 0044, 0063, 0064, 0225, 0226; SW-C-0014, 0027, 0108; WP1 C-P06 (pending). | INSUFFICIENT_EVIDENCE (SW-RD-0066, 0071). | — | — |
| SW-MQ-0008 | sw.raul | Raul Roseburg | QUALIFIED_PENDING. Priority 2. | Nine units; interior in V07, V09, V11 and V13. *(a)* The wish for friends from his own speech, the narration, Ray's view and the prequel (V06 obs. 039, 「友達がほしいんだ」 (V06 S13:E000870); V07 obs. 033–034, 131; EXTRA09 obs. 146; V11 obs. 089; ANOTHER-LOWER obs. 098); fear of his lineage (V07 obs. 023, 036, 195; V11 obs. 043, 086–088). *(b)* Cyril (first use of his name, a quarrel he enjoys, being entrusted with Monica, the V13 sedative; V11 obs. 049, 155, 158; obs. 340); Monica (fear of her recoil, relief at her unafraid hand; V11 obs. 178; he alone noticed her crying, obs. 248); Ray (friendship by insistence, SW-R-0193); Melissa (object of her envy and tampering, V11 obs. 041, 047; 姉ちゃん, obs. 341); Clockford (an invitation turned aside, V07 obs. 208–209); the grandmothers; Louis and Bradford (he withholds Romaria from them, SW-K-0092). *(c)* "Can only enchant plants" (V07 obs. 026) against the rose fortress he alone can reproduce (V11 obs. 089); a gentle manner beside a taught cruel persona, left open as performance or possession (V07 obs. 039); comic misreadings beside perceptive care (obs. 248, 321, 350; S3 F40). Development: from seeker of friends (V06) to named friendship (V11), initiative (V12, the villain's part) and attentive care (V13). Speech: オレ; wants to be called by name, not "Lord Roseburg"; self-styled 「トイレの魔女」 (V06 S13:E000364) (V06 obs. 020). | Whether the cruel persona is his or his ancestor's (source limit); his family's view of him (source limit); V13 care finding and a Raul → Monica row missing from the ledger (routing gap); V09 interior segments unitemized (capture gap); no Raul ↔ Melissa row (capture gap). | Acceptance; the next unit (V13 ends with him in Sloth's house). | V11 §§6.4–6.5, 7.4, obs. 040–062, 086–089, 155–158, 174–178; V07 §§6.3, 6.7, obs. 023–039, 131, 195, 208–209; V13 §7.7, obs. 246–250, 312–321, 340–341; S3 F40; EXTRA09 §§6.5, 7.7; V12 obs. 154, 168–169, 198; V06 §6.8; ANOTHER-UPPER obs. 147; ANOTHER-LOWER obs. 069, 098; SW-C-0087, 0088; SW-R-0177, 0184, 0193, 0245. | INSUFFICIENT_EVIDENCE (SW-RD-0066). | — | — |
| SW-MQ-0009 | sw.nero | Nero | QUALIFIED_PENDING. Priority 2. Bounded monograph; non-human subject. | Fourteen units; short viewpoint segments in V01, V02, AFTER04, EXTRA09, V08, V09, V10 and V13 (scene tables; census C). *(a)* Protective possessiveness in one recurring formula (V01 obs. 102; V04 obs. 092 「オレ様の主人を傷つけたな？」 (V04 S23:E000108); V05 obs. 105; V10 obs. 089); allegiance to strength (V05 obs. 041, 124; V10 obs. 154); appetite and an aversion to cold (V05; AFTER04; V12 obs. 018; V13 obs. 034, 247, 268). *(b)* Teasing comfort and coaching of Monica's thanks (V01 obs. 041; V08 obs. 272, 「『ありがとう』が上手くなったな」 (V08 S25:E000122)), and urging her to rely on others (V08 obs. 033); contempt and a death threat for Felix (V01 obs. 102; V05 obs. 107), then a paid alliance with Isaac and a mock-honorific game (EXTRA09 obs. 174; obs. 268); a comic duo with Lynn (V03; AFTER04); cooperation with Cyril (V08 obs. 277); fed by Lana (obs. 089). *(c)* Indifference to every human but Monica (V04 obs. 092) against repeated practical cooperation; bravado against admitted mortality in his other forms (obs. 273); resentment of Monica's cool remark about dissection (obs. 274; S3 F41); withholding the V01 kiss from his own master (V01 obs. 076); his own account of exile and of choosing Monica (V05 obs. 122–124; SW-C-0013). Speech: オレ様; お前; ご主人様 when teasing; sensory nicknames (キラキラ; ヒンヤリ, whose referent Cyril is inference, obs. 089). | Origin of his forms (SW-P-0081: source limit, implied only); his own feeling for Monica is rarely stated (source limit); focalized segments in V08–V10 and EXTRA09 reduced to one-line rows, and SW-RD-0026's "viewpoint absent" (capture gap); his role in Isaac's plan (SW-P-0078). | Acceptance; SW-P-0078, SW-P-0081. | V01 §6.10, obs. 039–041, 072, 076, 102; V05 §6.6, obs. 039–124; EXTRA09 obs. 025–044, 174; V13 §§6.9 (Nero), 7.8, obs. 259–274; S3 F41; V04 obs. 020, 073, 092; V08 obs. 033, 183, 257–259, 272, 277; V10 obs. 046–061, 089, 154; SW-C-0013; SW-S-0018, 0114, 0274; SW-R-0003, 0004, 0093, 0159, 0232. | INSUFFICIENT_EVIDENCE; SW-RD-0026 needs a correction note (impact §2.13). | — | — |
| SW-MQ-0010 | sw.hubert-dee | Hubert Dee | QUALIFIED_PENDING. Priority 2. Borderline case, decided for qualification. | Nine units; interior in V06 (chs 7–9), V09 (ch. 4 segment), V11 (secret episode) and V12 (ch. 7). *(a)* The hunter of stronger prey (V06 obs. 142; V09 obs. 007, 024; V12 obs. 080) converges with the cold rationalist he shares with his mother (V06 obs. 132–133; V11 obs. 226, 231; V12 obs. 108). *(b)* Monica: hunter, bargainer, would-be servant of his "merciless queen", paid ally, sealed and teasing (V06 obs. 133, 163; V09 obs. 022–024; V12 obs. 107; obs. 194); Glen, whom he has forgotten and calls 負け犬 (V06 obs. 094); Isaac, whom he provokes about his face (V12 obs. 085, 089); Norman, deceived and then genuinely taught (V12 obs. 083–085; S21:E000061–E000104, E000689); Vanessa; Isabelle and MacLaggan, who threaten him. *(c)* Fake chantless magic by tools as a method against low mana (V06 obs. 160); he keeps Monica in his debt instead of taking a share of the rights (V11 obs. 226); genuine pedagogy against "a master for gain" (S3 F48); a withheld secret about ancient artefacts (V12 obs. 108; SW-P-0068); a craftsman's eye on the lace (obs. 195). Speech: 「ノートン会計」 (V06 S18:E000400) (V06 obs. 129); 「じょ、お、う、さ、ま？」 (V13 S21:E000120); ディー先生 to his pupil (S1 F15). | No interior after V12 (source limit); SW-R-0191 unrevised (routing gap); the artefact secret (source limit); V09 segment unitemized (capture gap). | Acceptance; SW-P-0068; his next appearance. | V06 §§6.6, 7.4; V12 §§6.7, 7.6, 8.3, obs. 079–108; V11 obs. 224–233; V09 obs. 005–024, 048, 059, 101, 136; V13 §7.11, obs. 185, 192–196, 209; S3 F48; S1 F15; SW-C-0055, 0094; SW-R-0108, 0109, 0191. | INSUFFICIENT_EVIDENCE (SW-RD-0066). | — | — |
| SW-MQ-0011 | sw.ray | Ray Albright | QUALIFIED_PENDING. Priority 3 (unaffected by V13; production owed). | Nine units; interior in V04, V06, EXTRA09 and V12 (chs 9, 10, 12, 13, epilogue). *(a)* Craving to be loved and fear of being disliked (V04 obs. 022; AFTER04 obs. 019; V05 obs. 112; V12 obs. 137, 145, 187–188); curses as the carriers of what cannot be said to someone's face, from AFTER04 obs. 013 to the forbidden sentence 「愛してると口にしてはいけない」 (V12 S25:E000550) (V12 obs. 185; SW-C-0090). *(b)* Monica (fellow recluse; she calls curse-craft honourable work, V05 obs. 118); Louis (dragged and trodden on); Raul (friendship by insistence); Cyril (cursed on learning he is a man, V06 obs. 030); Frieda (anonymous care, exposure, acceptance; V12 obs. 143, 150, 178–179, 204–205); Adeline (cruelty and protection); Yuan (the worst-pain curse). *(c)* Self-pity against mastery and an ethic (control by curse is "scum's work"; V05 obs. 112–114, 134, 145); he says curses exist to make people suffer yet uses protective and harmless ones (V06 obs. 046; V09 obs. 097); he says humans cannot help spirits yet rides the armour to help (V07 obs. 040, 092, 130); he holds a false belief that only Mary and Adeline know is false (V12 obs. 202; SW-K-0144). Speech: 俺; 「著者、俺」 (AFTER04 S12:E000350) (AFTER04 obs. 012); a self-pitying litany; poems praised (V12 obs. 205). | Adeline from his side beyond one memory (source limit); absent from V13 (source limit); V06 and EXTRA09 interior partly itemized (capture gap); SW-S-0229 still carries the unanalysed kind DEVELOPMENT (ledger hygiene). | Acceptance; Ray's next unit; disclosure of SW-K-0144 to Ray. | V12 §§6.6, 7.4, obs. 131–205; V04 §7.4; AFTER04 §6.9; V05 §6.7; V07 §6.3; EXTRA09 §7.7; SW-C-0090; SW-K-0144; SW-S-0076, 0229; SW-R-0068, 0189, 0190, 0193. | INSUFFICIENT_EVIDENCE (SW-RD-0066). | — | — |
| SW-MQ-0012 | sw.elliott | Elliott Howard | QUALIFIED_PENDING. Priority 3. | Interior in V02 (chs 2–3, the readings' "best piece of sustained point of view"), V03 (ch. 2), V04 (segment), AFTER04 (Case III and interlude), V08 ("Elliott's memory", ch. 10), V09 (segment) and EXTRA09 (five vignettes). *(a)* A creed of rank stated or tested in five units with a biographical root, his uncle's ruin, 「無能に妬まれるか、ずる賢い奴に利用される」 (V03 S14:E000499) (V03 obs. 017–022; SW-C-0044). *(b)* Felix/Isaac: watchful friend, loathing, help (SW-R-0016, 0139, 0154); Monica: contempt, shame, respect (SW-S-0039); Cyril: taunts, truce, privately unfit as a noble yet he braids his hair (EXTRA09 obs. 114, 126); Benjamin: friend across rank (AFTER04 obs. 111); Bridget: reads her love (AFTER04 obs. 121). *(c)* His friendship with an upstart's son contradicts the creed (AFTER04 obs. 111); 「否定できたら、楽だったんだけどな」 (V08 S22:E000617) (V08 obs. 226); he cannot apologise in words but helps in act (V02 obs. 020–024); V08's retrospect in Isaac's view shows him as the boy who bullied the prince (V08 obs. 119–120), complicating his own V03 memory. Development: a real disposition change at V02 (SW-S-0039); at EXTRA09 he chooses to stop being a bystander (obs. 158). Speech: 俺; 君, 子リス, 編入生, later ノートン嬢; flippant over contempt. | What happened before he was ten (SW-P-0034: withheld, source limit); life after graduation (source limit); V04, V07, V09 and EXTRA09 compressed (capture gap). | Acceptance; SW-P-0034; reappearance. | V02 §§6.5–6.6; AFTER04 §6.7; V03 §6.3; V08 §6.8, obs. 216–226; EXTRA09 §7.5; SW-S-0022, 0039, 0095, 0169; SW-C-0044; SW-R-0015, 0016, 0139, 0154. | INSUFFICIENT_EVIDENCE. | — | — |
| SW-MQ-0013 | sw.glen | Glen Dudley | QUALIFIED_PENDING. Priority 3. | Interior in AFTER04, V05 (chs 3–5), V06 (chs 4, 7, 10), EXTRA09, V12 (ch. 11) and ANOTHER-LOWER (chs 2, 3, 9). *(a)* Generosity and frankness (V02 obs. 041; V07 obs. 042, 「助けられるんなら、助けたいじゃないすか！」 (V07 S14:E000631)); vow-keeping through practice (V05 obs. 058; V06 obs. 101; EXTRA09 obs. 127); distrust of magic battles (AFTER04 obs. 078) rooted in a runaway (ANOTHER-LOWER obs. 040). *(b)* Louis (fear, respect, doubt about his character; EXTRA09 obs. 111); Cyril (admiration; adopts his ethic of effort over Louis's "money and violence", AFTER04 obs. 090); Eliane (oblivious kindness); Hubert (grievance, 「もう、あの頃のオレじゃない」 (V06 S19:E000426)); Albert; Rosalie (gratitude, an unspoken feeling Louis notices, ANOTHER-LOWER obs. 115); Owen and Isaac (younger brother). His register barely shifts with rank, and that constancy is attested. *(c)* Cheer over hidden pain (V05 obs. 117; V06 obs. 091); the cheerful helper's illicit, quasi-forbidden memory sealing and protective silence, judged wrong but forgivable (ANOTHER-LOWER §6.3; SW-S-0248; SW-C-0101). Capacity steps: two spells (V05), homing fire (V06), the lower-mage examination (V12). Speech: オレ; っす; 下町訛り; 会長 for Isaac (obs. 260). In V13 he is present through habits others adopt (S3 F51). | Sustained interior after the prequel is short (source limit); V11–V12 not in SW-S (capture gap); the feeling for Rosalie, explicitly undeveloped (source limit). | Acceptance; next unit. | ANOTHER-LOWER §§6.3, 7.3, obs. 038–045, 115–124; AFTER04 §6.6 and interlude; V05 §6.7; V06 §6.7; V12 obs. 155–156; SW-S-0078, 0092, 0129, 0248; SW-R-0207, 0208; SW-C-0043, 0101. | INSUFFICIENT_EVIDENCE (SW-RD-0066; the readiness assessment's §8 "split arc" rationale is a readiness judgment, not a qualification one). | — | — |
| SW-MQ-0014 | sw.rosalie | Rosalie Miller, née Verde | QUALIFIED_PENDING. Priority 3. Prequel-weighted; speech capture required first. | One concentrated retrospective sequence across two volumes, with her viewpoint in about twelve chapter segments (ANOTHER-UPPER chs 6, 8, 10, 11, 12, epilogue; ANOTHER-LOWER chs 3, 5, 6, 7, 10, 11); the numbered track corroborates her as physician (V01 obs. 016; AFTER04 obs. 025; V11 obs. 213). *(b)* Louis: study companion, the rope crossing, declaration, estrangement by misreading, restoration (ANOTHER-UPPER obs. 115, 205; ANOTHER-LOWER obs. 056–059, 116, 151–153); Birdland: deference and a remembered cold sentence (ANOTHER-UPPER obs. 153, 204); Lionel; Adolf, refused (ANOTHER-LOWER obs. 054, 133); Glen, spared (obs. 162); Lynn, whose literal words mislead her (obs. 095). *(c)* Deference and self-doubt against decisive crossings; a misreading built from real evidence (SW-C-0100); competence under amnesia (ANOTHER-LOWER obs. 071, 079); first words on waking an apology (obs. 147); rival readings of her choice of medicine kept apart (ANOTHER-UPPER obs. 199, 201). Development within the sequence (SW-S-0238 GOAL_CHANGE; SW-S-0247 RELATIONSHIP_CHANGE). | Her voice and register are barely recorded (capture gap likely; source limit possible): the monograph author must reinspect the ANOTHER packages for speech before drafting item 6; her father from her side (source limit); her numbered-track adult life (source limit, external); directional rows from her side (capture gap). SW-RD-0052 and 0055's "Thin" is a readiness note and conflicts with the audited SW-S rows. | Speech capture review; acceptance; any numbered unit with Rosalie in viewpoint. | ANOTHER-UPPER §§6.5, 7.2, 8.4; ANOTHER-LOWER §§6.2–6.3, 7.2; SW-S-0238, 0247; SW-R-0088, 0195, 0196, 0205, 0206, 0208; SW-C-0095, 0096, 0100, 0101, 0104; relationship arguments §5 (finding aid). | INSUFFICIENT_EVIDENCE (SW-RD-0052, 0055, 0066). | — | — |
| SW-MQ-0015 | sw.mary | Mary Harvey | QUALIFIED_PENDING. Priority 3. Bounded portrait whose withheld aims are stated as unknown. | Fourteen units; interior in ten (V02, V03, V06, V07, V08, V09, EXTRA09, V12, ANOTHER-UPPER, ANOTHER-LOWER). *(a)* Foreknowledge and testing (V03 obs. 093, 115–116; SW-C-0034); a standing advantage in knowledge (V06 obs. 052; V09 obs. 114; V12 obs. 202–203). *(b)* Clockford: a former fiancée who notes he does not ask why she is there, foretells his end, and privately resolves to mourn him and so to live long (V08 obs. 028–030, 296; EXTRA09 obs. 151–154); Monica: tester, then grateful colleague (V03 obs. 093; V05 obs. 175); Bartholomeus: patronage won by leverage (V07 obs. 114–115, 224); Emmanuel: sorrow against Louis's wish that he vanish; Ray and Adeline: teasing and knowing; the child Raul: a secret outing (ANOTHER-UPPER obs. 147); orphan boys she raises and calls a hobby, not charity (EXTRA09 obs. 149–150); Isaac: prophecy (V12 obs. 171–173). *(c)* A comic register beside endangering a festival crowd to run a test, which the volume declines to judge (V03 §8.3); she forbids sanctions and memory sealing (V07 §6.2); generosity disowned; rumours of her decline (V12 obs. 147). Speech: あたくし; playful (「さぁ、お手並み拝見よ」 (V03 S22:E000399), V03 obs. 093; 「七賢人の星が、かげっている」 (V06 S14:E000366), V06 obs. 050). | Her aims and foreseen event (source limit by design); viewpoint segments registered almost wholly as observation without motive (mixed capture gap and source limit); absent from V13 (source limit); few SW-R rows from her (capture gap). The monograph must hold every withheld identity (the person she does not want to die; the hidden small star). | Acceptance; SW-P-0018 or SW-P-0024 advances. | EXTRA09 §6.8, obs. 148–154; V03 §§6.9, 8.3; V08 §6.4, obs. 028–031, 294–296; V09 §6.5, obs. 110–114; V07 §6.2, obs. 114–116, 141, 145, 224–225; V12 obs. 134–136, 147–148, 171–173, 201–203; V06 §6.5; SW-C-0034, 0071, 0077; SW-S-0055. | INSUFFICIENT_EVIDENCE (SW-RD-0016, 0066). | — | — |
| SW-MQ-0016 | sw.isabelle | Isabelle Norton | QUALIFIED_PENDING. Priority 3. Bounded monograph. | Interior in V01 (prologue), V02 (ch. 8), V03 (ch. 10), AFTER04 (interlude), V06 (ch. 9) and EXTRA09 ("Isabelle's mission"). *(a)* Devotion as policy from V02 to V13, with its origin in a family misreading of Louis and its method stated (withhold, frighten, rescue), the narration calling both faces true (AFTER04 §6.8; S24:E000952). *(b)* Villainess, devotee, interrogator (AFTER04), political adviser to Albert's council who presents the road project and exposes the Dees' aim (V12 obs. 016, 094, 100; 「ごめんあそばせ？」 (V12 S18:E000357)), Isaac's correspondent over a shared hobby (V11 obs. 208), a timid new acquaintance who feared Lana disliked her act (obs. 212–215; S3 F49). *(c)* Performed cruelty as care; the method's private cost; failure to popularise the Kerbeck book (AFTER04 obs. 143). Speech: わたくし; モニカお姉様; ですわ; the villainess laugh. | Interior beyond devotion (source limit); V11–V12 conduct has no SW-S or SW-R row (capture gap). | Acceptance; next unit (the card's Southerndoor sightseeing is paratext only). | AFTER04 §§6.8, 7.6; V02 §6.10; V06 §6.8; V12 §7.5, obs. 016, 020, 094, 100; V11 obs. 198, 205–208; V13 obs. 212–215; SW-C-0025; SW-S-0019, 0043, 0079, 0098; SW-R-0005, 0006, 0036, 0086, 0112, 0247. | INSUFFICIENT_EVIDENCE. | — | — |
| SW-MQ-0017 | sw.bridget | Bridget Greyham | QUALIFIED_PENDING. Priority 3. Bounded monograph concentrated in one arc. | Interior in V01 (segment), V04 (ch. 2 segment and epilogue), V05 (ch. 1 and secret episode), V07 (ch. 9 and the ch. 11 memory) and V09 (ch. 2 segment). *(a)* Ten years' devotion to the real prince (V02 obs. 039 to V09 obs. 167), with a concentrated V07 sequence. *(b)* Felix: probing and unseduced (V02 §6.8); Monica: contempt, bargain (「お前は何者です」 (V07 S24:E000394)), partnership, coach (SW-R-0121); her sister: rebuke, then a whispered 「…………殿下」 (V05 S32:E000115) (V05 obs. 182–183); Benjamin: ten refusals; the emperor: deflection (V09 obs. 155); Albert: secretary to a prince who admires her. *(c)* Her confinement hypothesis is disproved (V07 obs. 210; SW-S-0143); a cold manner over private grief; a dialect disguise prepared alone, 「これで、どうさー？」 (V07 S29:E000053) (V07); her V02 verdict on Monica reversed by her own coaching. Development: belief, knowledge, grief and a vocation (V07–V09). Speech: あたくし; お前, この娘; なさい; てよ, なくって. | Life apart from the prince and her family (source limit); terse rows (capture gap); ordinary life thin (source limit). | Acceptance; next unit (V13 places her as a diplomatic secretary working with Neil, obs. 365). | V07 §§6.5, 6.7, obs. 151–212; V09 §6.8, obs. 140–155, 167; V04 obs. 027, 118; V05 obs. 030–031, 182–183; V02 §6.8; SW-S-0153, 0184; SW-R-0120, 0121, 0148. | INSUFFICIENT_EVIDENCE. | — | — |
| SW-MQ-0018 | sw.wildianu | Wildianu | QUALIFIED_PENDING. Priority 3. Bounded monograph; non-human subject. | Interior in V06 (chs 8–9), V10 (ch. 3 and epilogue) and V12 (ch. 4); dense centres at V08 and V10. *(a)* Loyalty given as "ally", not servant (V08 obs. 165, 「……僕の、味方だ」 (V08 S19:E000178) in Isaac's memory; V09 obs. 129, 「わたくしは、あの方の味方ですから」 (V09 S22:E000074); V10 obs. 171; V11 obs. 078; V12 obs. 098); imperfect imitation of humans (V10 obs. 077; V12 obs. 059). *(b)* Isaac: instrument, conscience, carer (V06; V08 obs. 168; V10 obs. 069–070); Monica: comic partner, tea brands as fake chants (V10 obs. 075, 094), fellow scary face (V11 obs. 206); Brendan: recognition and shared mourning (V10 obs. 167–168); Irene: a feeling he cannot name, perhaps 恋慕 (V08 obs. 280). *(c)* He complies, hesitantly, with an order to have Hubert killed (V06 §8.4); he serves without understanding trust (「信頼というものが、よく分からない」 (V10 S17:E000282), V10 obs. 070); weak among upper spirits, born of a dying spring, saying he could never protect anything (V10 obs. 063–064); he offers to destroy himself to free Isaac (V08 obs. 281–282). Speech: わたくし; formal and literal. | Absent from V13 (source limit; card only); his feeling for Irene unnamed (source limit); V06 and V11–V12 conduct not in SW-S (capture gap). | Acceptance; next unit. | V10 §§6.4, 7.6, obs. 063–077, 094, 098, 128, 144, 167–172; V08 obs. 160–172, 278–282; V06 §§6.3, 8.4, obs. 147, 149; V12 obs. 028, 050, 059, 061, 097–098; V11 obs. 069, 078, 205–206; V09 obs. 129; SW-S-0173, 0206; SW-R-0013, 0143, 0167; SW-C-0082, 0089. | INSUFFICIENT_EVIDENCE. | — | — |
| SW-MQ-0019 | sw.duke-clockford | Duke Clockford, Darius Knightley | QUALIFIED_PENDING. Priority 3. Bounded external portrait; interiority as labelled inference. | Named or acting in all seventeen units; his own viewpoint only in the V08 secret episode. *(a)* Domination by contempt (V03 obs. 061, 「恥さらしが」 (V03 S18:E000160); V08 obs. 110–111, 135); using and discarding pieces (V08 obs. 029, 191, 205); politics worked through others (V06 obs. 061–063; ANOTHER-UPPER obs. 215). *(b)* A grandfatherly face to the headmaster (V03 §6.8); 「それでもアイリーンの子か」 (V08 S16:E000359) to Felix (V08 obs. 111); "that thing" for the real prince (V08 obs. 110, 145); a courteous request to the Witch, whom he can only ask, not command (V06 obs. 061–063); 「自害せよ」 (V08 S13:E000350) to the bishop (V08 obs. 026); to Mary, the remark that she "would know better" (V08 obs. 028–030; V09 obs. 110–114); patron then killer of Emmanuel; patron of Adolf; obstructer of Louis. *(c)* He refuses a foreign drug as a poison to the land (V08 obs. 024); his father was killed for proposing peace and his wife murdered by Ridill nobles (V08 obs. 294; V09 obs. 111); Neil calls him cruel but the greatest contributor to the country (V09 obs. 103); his own interior: "nothing but attachment" and 「今、戦争になれば、我が国が勝つ」 (V08 S31:E000063) (V08 obs. 293, 295). | A single interior episode (source limit); motive and the 閣下 question (SW-C-0039; SW-P-0029: withheld, and the monograph must not identify the patron); ordinary life (source limit); fate after V09 (SW-P-0055); thin SW-S rows (capture gap). The speaker of 「……あれは、恐ろしい魔女だな」 (V09 S19:E000523) (V09 obs. 114) is not named in the register and must be verified before attribution. | Acceptance; SW-P-0029, SW-P-0055. | V08 §§6.4, 7.4, obs. 020–031, 106–156, 190–191, 205–209, 293–296; V09 §6.5, obs. 086–114; V03 §6.8; V06 §§6.4, 8.2; EXTRA09 §6.8; ANOTHER-UPPER obs. 215; SW-C-0030, 0039, 0057, 0071, 0077, 0099; SW-R-0048, 0049, 0134, 0144, 0163. | INSUFFICIENT_EVIDENCE (SW-RD-0035, 0066). | — | — |
| SW-MQ-0020 | sw.raul-sister | Melissa Roseburg | DEFERRED_EVIDENCE (borderline). | Interior in V11 (chs 1–3) and V13 (chs 11–12, epilogue; CRB obs. 281, 282, 285, 349, 381, 382). The three criteria are partly met: vanity and self-interest converge (V11 obs. 041, 047; obs. 286, 293); her infatuation runs from V11 obs. 051 to obs. 381–382; she varies across Raul, Monica, Cyril, Theodore, Sloth and Veronica; the narration denies her kindness (obs. 293) while she secretly protects Monica (obs. 319, 342). **Deficiency:** the V11 evidence is short (obs. 040–051) and V13's portrait stops mid-action: the raid is unfinished (obs. 342–356), and whether her protective competence is a change or a revelation is undetermined. A portrait now would rest on one unfinished sequence in a comic register. |  | The next admitted unit (the raid continues); any scene with Cyril. | V13 §§6.3, 7.7, 8.4; S3 F39; V11 §§6.5, 7.4; SW-S-0222, 0272; SW-R-0233, 0234, 0249; SW-K-0178; SW-C-0087. V11's three focalized chapters survive in the ledger as one smaller-states line (capture gap). | — | — | — |
| SW-MQ-0021 | sw.clifford-anderson | Clifford Anderson | DEFERRED_EVIDENCE. | One dense V13 sequence with interior in chs 4, 9 and 10; a backstory (his mother's accessory; Lana colouring his world; obs. 200–201); a distinct register (ボク, キミ; 「ただの魔術オタクであるキミ」 V13 S22:E000984); counterevidence to the card's "no feeling" (obs. 201–202). **Deficiency:** the variation is one mechanism, indifference with one exception acted out by leverage or force, applied across interlocutors (SW-C-0110); no development; all contexts are Lana-centred; the reading calls him "a precise construction". This is a well-specified trait set, not yet a differentiated portrait. |  | His next appearance; any development of the Anderson Company thread (V12 obs. 019, 027, 101; obs. 142). | V13 §§6.7, 7.5; S3 F19–F21; SW-S-0268; SW-R-0221, 0222, 0227, 0228, 0246; SW-C-0110; Lana's monograph (to be produced). | — | — | — |
| SW-MQ-0022 | sw.bart-sister | Karina Baal | DEFERRED_EVIDENCE. | A dense focalized prologue (obs. 005–018, 383) and an Amberd sequence with narrated moments (obs. 164–184, 233); an ethic of making for its own sake; no anger at her framer (obs. 008); a chosen deferral (obs. 183). **Deficiency:** two sequences in one unit, and her defining relationship is unrealised on the page (they never meet). Note for the identity table: the kinship is stated in narrative, not only by the card: Bartholomeus names カリーナ as the sister whose death he fled (obs. 109, S17:E000215), and she asks that he not be told (S20:E000839, within obs. 183's range; S1 F14). |  | SW-P-0077 (their meeting); SW-P-0082. | V13 §§6.8, 7.6; SW-S-0270; SW-R-0224, 0243, 0248; SW-C-0108; the Bartholomeus monograph. | — | — | — |
| SW-MQ-0023 | sw.claudia | Claudia Maywood, née Ashley | DEFERRED_EVIDENCE (borderline). | A distinct voice (dry one-liners; お兄様 used one syllable at a time as a weapon, V02 §6.17; 「まるで笑劇ね」 (V13 S29:E000045)); interior in V02 (part of ch. 7), V04 (chs 1, 10) and an EXTRA09 vignette; devotion to Neil met by her own decision (V04 obs. 106, 「──私はニールのものなのよ」 (V04 S24:E000806)); a pose of indifference over family concern (obs. 361). **Deficiency:** interior is concentrated in V04's memory; later evidence (AFTER04, V09, EXTRA09, V13) is brief conduct; her motive structure beyond the library-defence and Neil is untested; what she knows about the Ashley line is withheld (SW-P-0020, SW-P-0076). |  | Disclosure of SW-P-0076 or SW-P-0020; a further focalized sequence. | Cyril monograph §8.3; V04 obs. 010–018, 106; V02 §7.4; V13 obs. 359–367; SW-S-0042; SW-R-0037, 0038, 0073, 0085, 0164, 0244. | — | — | — |
| SW-MQ-0024 | sw.casey | Casey Grove | DEFERRED_EVIDENCE. | A fully motivated V02 sequence (focalized memory; the order from her father; three brothers dead; 「乗馬と刺繡の約束……守れなくて、ごめんね」 (V02 S26:E000390)) with three consistent later echoes (V03 obs. 129, 131; V08 obs. 249; EXTRA09 obs. 051). **Deficiency:** her calculation is shown only in retrospect; her feeling is left open by design (SW-C-0019); her pronoun is unrecorded; later evidence is too brief to test variation. |  | SW-P-0019 advances; Casey reappears. | V02 §§6.13, 7.6; SW-S-0040; SW-R-0025, 0026, 0042, 0056, 0144; Monica monograph §6. | — | — | — |
| SW-MQ-0025 | sw.neil | Neil Clay Maywood | DEFERRED_EVIDENCE | Kindness and mediation across eight units; his father's rule becomes his career (V04 obs. 013; obs. 214, 365); one focalized chapter (V09 ch. 7). | A consistent role with few contexts; one focalization (mainly source limit; V09 chapter unrowed, capture gap). | A focalized sequence; the unnamed mediator (no identity asserted, reading §8.5). | V04 obs. 013, 106; V09 obs. 102–103; SW-R-0038, 0073, 0164. | — | — | — |
| SW-MQ-0026 | sw.albert | Albert | DEFERRED_EVIDENCE | Interior in V05, V06, V08: 「実質、人質」 (V06 S17:E000215); 「僕は、王の器じゃない」 (V08 S26:E000088); grows into the role (V09 obs. 116). | Each interior passage brief and political; no scenes after V09 (source limit); "keep thin" rows (capture gap). | Reappearance; Isaac's Valmberg alliance through him (V12 obs. 191). | V06 chs 5–6; V08 obs. 284–287; SW-R-0100, 0111, 0155. | — | — | — |
| SW-MQ-0027 | sw.rick-horace | Rick | DEFERRED_EVIDENCE | Four focalized V10 chapters and V13 ch. 3: loves his brother yet defies him, still writes to him; a self-aware love for Lana (V10 §7.4; obs. 065–066, 123). | Two sequences, a child, contexts confined to Lana's company and the "whatever" theme (source limit). | A further focalized sequence. | V10 §7.4; S3 F36; SW-S-0208, 0273; SW-R-0169, 0170, 0237. | — | — | — |
| SW-MQ-0028 | sw.hilda | Hilda Everett | DEFERRED_EVIDENCE | Focalized V08 and EXTRA09 prologues: the design taken, the wish to kill Sams, the vow to protect Rain's daughter. | Little variation (almost always with Monica); her speech register is described nowhere (probably capture gap); collaborator withheld (SW-P-0057). | Speech capture review; SW-P-0057. | V08 prologue; EXTRA09 prologue; V04 §6.1; SW-R-0087, 0097, 0138, 0157. | — | — | — |
| SW-MQ-0029 | sw.eliane | Eliane Hyatt | DEFERRED_EVIDENCE | Focalized in V04, V05, V06, V08, V09 and EXTRA09; sabotage under a curse fragment with an anger her own (SW-C-0040); later protective of Glen; hides a burned hand (EXTRA09 obs. 147). | The analytical record supports only a bounded sketch; six focalized segments are recorded compactly. Thinness is probably a capture gap, so this deferral rests on the record, not on the source. | A capture review of her focalized segments before the next qualification review. | V04 obs. 044, 054, 063; V09 obs. 157; EXTRA09 obs. 147; SW-S-0077. | — | — | — |
| SW-MQ-0030 | sw.owen-wright | Owen Wright | DEFERRED_EVIDENCE | Interior in ANOTHER-UPPER, ANOTHER-LOWER, V11; compliance judged an excuse, then the fireball stopped (V11 obs. 092, 188); his Corps aim from Bradford's rescue. | Drawn almost wholly in relation to Louis and Adolf; one moral arc; speech never quoted (capture gap). | Speech capture review; reappearance. | V11 §§6.3, 7.5; ANOTHER-LOWER obs. 075–088, 137, 154–157; ANOTHER-UPPER §6.8. | — | — | — |
| SW-MQ-0031 | sw.adolf-farron | Adolf Farron | DEFERRED_EVIDENCE | Interior in three units; envy and the wish for Louis's attention (SW-C-0085); refuses the girl's offer to ruin the world but takes her bell (V11 obs. 019); admired the Cannon Mage as a child (V11 obs. 133). | One motivational axis; no ordinary life; post-capture state unknown (source limit). His refusal (V11 obs. 019) is a real constraint not in the ledger (routing gap). | Reappearance after capture. | V11 §§6.3, 7.6, 8.2; ANOTHER-UPPER §§6.7–6.8; ANOTHER-LOWER §6.4; Louis monograph §9.8. | — | — | — |
| SW-MQ-0032 | sw.rutherford | Gideon Rutherford | DEFERRED_EVIDENCE | Interior in both prequels; blows that hid care; refused Sage candidacy; took Louis in at Vivian's request and refused her money (ANOTHER-UPPER obs. 183; ANOTHER-LOWER obs. 103–104, 170). | Almost wholly a teacher seen through pupils (source limit). | Reappearance; SW-P-0067 (Carla). | ANOTHER-UPPER §§6.4, 7.3; ANOTHER-LOWER §6.7; SW-C-0097. | — | — | — |
| SW-MQ-0033 | sw.emmanuel | Emmanuel Darwin | DEFERRED_EVIDENCE | A concentrated V06–V08 sequence with repeated interior: envy of the Sages' uniqueness, the whistle as his life's work hidden from his patron, fear of disposal (V07 obs. 055–058, 077–083, 133). | Interior confined to his place in Clockford's scheme; no ordinary life; evidence closed by his death (V08 obs. 190–191). | Only a retrospective companion disclosure. | V07 §6.4; V06 §6.5; V08 obs. 086–094; SW-C-0057; SW-R-0124, 0141. | — | — | — |
| SW-MQ-0034 | sw.lynn | Lynn | DEFERRED_EVIDENCE | Literal, bookish, irreverent service across eleven units; two interior hints: the heartbeat she does not have (EXTRA09 obs. 096) and love for an unnamed human (ANOTHER-LOWER obs. 095). | Too little interior, aim or change (source limit); capture adequate. | SW-P-0058; her beloved disclosed. | EXTRA09 §6.9; ANOTHER-LOWER obs. 008, 042, 050, 095; V07 obs. 001–017, 117. | — | — | — |
| SW-MQ-0035 | sw.yuan-master, sw.black-lion-emperor | Leonhardt, the Black Lion Emperor | DEFERRED_EVIDENCE | Pragmatic war avoidance (V08 obs. 057–059); a theatrical imperial register (余); the V13 prologue's appointments and his sister's veil (obs. 011–018). | One brief interior segment (V09); much private detail is paratext (source limit). | SW-P-0080; an interior sequence. | V08 obs. 052–066; V09 obs. 130, 155; V13 §7.11; SW-S-0156, 0171, 0187, 0280. | — | — | — |
| SW-MQ-0036 | sw.carla | Carla Maxwell | DEFERRED_EVIDENCE | Seven units, each thin; no aims, voice or change on the page; the family matter open (SW-P-0067). | As in the rationale. | SW-P-0067. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0037 | sw.birdland-verde | Birdland Verde | DEFERRED_EVIDENCE | Vivid and consistent, a reversal across both prequels, one relational axis; no SW-S row of his own (capture gap). | As in the rationale. | Reappearance. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0038 | sw.lionel | Lionel | DEFERRED_EVIDENCE | Consistent across seven units, largely Louis's friend seen by Louis; one interior chapter. | As in the rationale. | Reappearance. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0039 | sw.frieda-blanke | Frieda Blanke | DEFERRED_EVIDENCE | Differentiated within one V12 sequence on one relational axis. | As in the rationale. | Ray's next unit. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0040 | sw.maclaggan | MacLaggan | DEFERRED_EVIDENCE | A teacher across nine units with a consistent wit; one interior chapter. | As in the rationale. | Reappearance. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0041 | sw.bradford | Bradford Firestone | DEFERRED_EVIDENCE | Wide, shallow; the unrecorded common source of Owen's and Adolf's ambitions (ANOTHER-UPPER obs. 078; V11 obs. 133). | As in the rationale. | Reappearance. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0042 | sw.majer | Clarice Majer | DEFERRED_EVIDENCE | A role and one consistent value (learning; V13 obs. 205). | As in the rationale. | — | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0043 | sw.adeline | Adeline Albright | DEFERRED_EVIDENCE | Cruelty and protection in one V12 sequence; external. | As in the rationale. | Ray's next unit. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0044 | sw.yuan | Yuan | DEFERRED_EVIDENCE | Focalized segments in V03, V04, V07; a register (アタシ); service as motive (SW-S-0062, 0082, 0156). | As in the rationale. | Reappearance. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0045 | sw.darrell-horace | Darrell Horace | DEFERRED_EVIDENCE | V10 viewpoint; the "whatever" turn (V10 obs. 112, 133). | As in the rationale. | Reappearance. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0046 | sw.brendan-autred | Brendan Autred | DEFERRED_EVIDENCE | The V10 interlude; recognition of Diana (V10 obs. 167). | As in the rationale. | Learning whom he serves. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0047 | sw.ria | Ria | DEFERRED_EVIDENCE | V11 epilogue interior; V13 meeting and Sloth's office; identities at strong inference and implication. Related keys, not merged: sw.bell-girl, sw.winter-ice-spirit. | As in the rationale. | Her identity or aim stated. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0048 | sw.veronica | Veronica | DEFERRED_EVIDENCE | One concealed aim (obs. 301, 328–329). | As in the rationale. | SW-P-0074. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0049 | sw.samuel-sloth | Samuel Sloth | DEFERRED_EVIDENCE | One volume; servility and resentment of the privileged (obs. 257, 305, 346–347). Related keys, not merged: sw.sloth. | As in the rationale. | SW-P-0079. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0050 | sw.ryud-klaasen | Lude Klasen | DEFERRED_EVIDENCE | A weak-willed drug-maker; one drugged report (obs. 324–326). | As in the rationale. | SW-P-0079. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0051 | sw.theodore | Theodore | DEFERRED_EVIDENCE | Identity and box withheld (SW-P-0075). | As in the rationale. | SW-P-0075. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0052 | sw.warren-seymour | Warren Seymour | DEFERRED_EVIDENCE | One volume each; a turn (Warren) and a motive (Seymour). | As in the rationale. | Reappearance. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0053 | sw.seymour | Seymour | DEFERRED_EVIDENCE | One volume each; a turn (Warren) and a motive (Seymour). | As in the rationale. | Reappearance. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0054 | sw.pollock | Pollock | DEFERRED_EVIDENCE | One volume; contempt as a test. | As in the rationale. | Reappearance. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0055 | sw.anthony | Anthony | DEFERRED_EVIDENCE | One volume; Michel's identity with the knights' brother is strong inference only. | As in the rationale. | SW-P-0079. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0056 | sw.theodor | Theodor | DEFERRED_EVIDENCE | One volume; Michel's identity with the knights' brother is strong inference only. | As in the rationale. | SW-P-0079. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0057 | sw.michel | Michel | DEFERRED_EVIDENCE | One volume; Michel's identity with the knights' brother is strong inference only. | As in the rationale. | SW-P-0079. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0058 | sw.count-kerbeck | The Earl of Kerbeck | DEFERRED_EVIDENCE | Neutral peace politics and staged villainy (V04, AFTER04, V06, V12); external. | As in the rationale. | Reappearance. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0059 | sw.sylvia | Sylvia | DEFERRED_EVIDENCE | Neutral peace politics and staged villainy (V04, AFTER04, V06, V12); external. | As in the rationale. | Reappearance. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0060 | sw.norman | Norman | DEFERRED_EVIDENCE | V12–V13; learns by watching. | As in the rationale. | Minerva entry shown. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0061 | sw.ice-spirit | Romaria | DEFERRED_EVIDENCE | V06, V07, V10; distinct from Ria and Veronica. | As in the rationale. | SW-P-0065. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0062 | sw.kollwitz | Helmfried Kollwitz | DEFERRED_EVIDENCE | One prologue each. | As in the rationale. | SW-P-0080. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0063 | sw.tsetsilia | Tsetsilia | DEFERRED_EVIDENCE | One prologue each. | As in the rationale. | SW-P-0080. | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0064 | sw.vivian | Vivian | DEFERRED_EVIDENCE | Two scenes. | As in the rationale. | — | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0065 | sw.ambrose | King Ambrose | DEFERRED_EVIDENCE | External: knew, ratified, thanked. | As in the rationale. | — | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0066 | sw.nate-wall | Nate Wall | DEFERRED_EVIDENCE | A dry commentator in both prequels. | As in the rationale. | — | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0067 | sw.agatha | Agatha | DEFERRED_EVIDENCE | Cooks for Monica alone; nursed her (V02 §7.7; EXTRA09 obs. 068). | As in the rationale. | — | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0068 | sw.henrik-blanke | Henrik Blanke | DEFERRED_EVIDENCE | One V12 sequence. | As in the rationale. | — | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0069 | sw.benjamin | Benjamin | DEFERRED_EVIDENCE | Present but thin. | As in the rationale. | — | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0070 | sw.robert | Robert | DEFERRED_EVIDENCE | Present but thin. | As in the rationale. | — | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0071 | sw.byron | Byron | DEFERRED_EVIDENCE | Present but thin. | As in the rationale. | — | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0072 | sw.woodman | Woodman | DEFERRED_EVIDENCE | Woodman is not identified with Hilda's collaborator; Ugo is a focalizer of V11 ch. 1 only. | As in the rationale. | — | Readings and ledger as they stand. | — | — | — |
| SW-MQ-0073 | sw.ugo-galletti | Ugo | DEFERRED_EVIDENCE | Woodman is not identified with Hilda's collaborator; Ugo is a focalizer of V11 ch. 1 only. | As in the rationale. | — | Readings and ledger as they stand. | — | — | — |

Outcome records at V13, 2026-12-13, reviewer the V13 integrator. Each subject qualified above now has an accepted monograph. The rows below replace SW-MQ-0001 to SW-MQ-0019, which stand as written; where a monograph’s source review found a replaced row wrong, the new row says so. Tallies: 19 COMPLETE_AT_BOUNDARY, 54 DEFERRED_EVIDENCE. Completion is a literary judgment. It confers no reconstruction readiness, which stays in section 8.

| ID | Key | Character | Outcome | Rationale | Largest gaps | Next review trigger | Evidence locations | Readiness note | Monograph path | Acceptance references |
|---|---|---|---|---|---|---|---|---|---|---|
| SW-MQ-0074 | sw.monica | Monica Everett | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0001. | The monograph meets the standard’s three tests and has passed the self-containment review, the monograph-only retrieval probe and the fidelity review. Corrections to SW-MQ-0001: The replaced row calls the feeling “named, verified and hidden”. She accepts the name at once and only then sets out to check it (V13 S23:E000400–E000424; SW-CR-0955). | Whether the resolve to hide the feeling survives; the meaning she gives the embrace (SW-P-0069). | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | — | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_MONICA_EVERETT.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md), section 2; monograph-only retrieval probe, recorded as its own item in section 2.1. |
| SW-MQ-0075 | sw.felix | Isaac Walker | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0002. | The monograph meets the standard’s three tests and has passed the self-containment review, the monograph-only retrieval probe and the fidelity review. Corrections to SW-MQ-0002: none. | What he will do about the prophecy (SW-P-0078); his name in public after V13. | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | SW-RD-0060 UNASSESSED; 0061, 0068 INSUFFICIENT_EVIDENCE. | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_ISAAC_WALKER.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md), section 2; monograph-only retrieval probe, recorded as its own item in section 2.1. |
| SW-MQ-0076 | sw.cyril | Cyril Ashley | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0003. | The monograph meets the standard’s three tests and has passed the self-containment review, the monograph-only retrieval probe and the fidelity review. Corrections to SW-MQ-0003: none. | His feeling is never named; what he remembers of the embrace (SW-K-0163; SW-P-0069); the Ashley line (SW-P-0076). | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | SW-RD-0064 UNASSESSED; 0065, 0069 INSUFFICIENT_EVIDENCE. | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_CYRIL_ASHLEY.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md), section 2; monograph-only retrieval probe, recorded as its own item in section 2.1. |
| SW-MQ-0077 | sw.louis | Louis Miller | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0004. | The monograph meets the standard’s three tests and has passed both acceptance reviews. Corrections to SW-MQ-0004: The replaced row gave V13 obs. 317 as the only place in V13 that concerns him. There are five more references in the story (SW-ERR-0039), and none changes the account. The operational profile, source-language anchors and abstention statement that it found missing are supplied. | His inner life in the numbered volumes is given in short passages. How he learned to summon a Spirit-King (SW-P-0071) and what came of his resolve to bring Monica on the black-dragon mission (SW-P-0073) stay open. | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | SW-RD-0062 UNASSESSED; 0063 INSUFFICIENT_EVIDENCE. | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_LOUIS_MILLER.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md). |
| SW-MQ-0078 | sw.lana | Lana Colette | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0005. | The monograph meets the standard’s three tests and has passed the self-containment review, the monograph-only retrieval probe and the fidelity review. Corrections to SW-MQ-0005: V08 S26:E000170–E000295 is also Lana’s viewpoint and is missing from the replaced row. | Whether she recognises Clifford’s feeling; her answer to it. | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | SW-RD-0070 UNASSESSED (recognition profile; commerce and friendship domain). Qualification does not change it. | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_LANA_COLETTE.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md), section 2; monograph-only retrieval probe, recorded as its own item in section 2.1. |
| SW-MQ-0079 | sw.bartholomeus | Bartholomeus Baal | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0006. | The monograph meets the standard’s three tests and has passed both acceptance reviews. Corrections to SW-MQ-0006: none. | The meeting with Karina (SW-P-0077). | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | SW-RD-0071 (and 0066) INSUFFICIENT_EVIDENCE. | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_BARTHOLOMEUS_BAAL.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md). |
| SW-MQ-0080 | sw.bernie | Bernie Jones | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0007. | The monograph meets the standard’s three tests and has passed both acceptance reviews. Corrections to SW-MQ-0007: none. | The unmade apology; whether he connects Karina with Bartholomeus (SW-K-0164). | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | INSUFFICIENT_EVIDENCE (SW-RD-0066, 0071). | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_BERNIE_JONES.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md). |
| SW-MQ-0081 | sw.raul | Raul Roseburg | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0008. | The monograph meets the standard’s three tests and has passed both acceptance reviews. Corrections to SW-MQ-0008: He is on stage in eleven units, not nine. The villain’s part at V12 is Monica’s idea (V12 S26:E000643, E000755). He names friends from V06 (V06 S14:E000091), so there is no progress from seeker to named friendship. | Melissa’s side; what he fears most in his line after V13. | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | INSUFFICIENT_EVIDENCE (SW-RD-0066). | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_RAUL_ROSEBURG.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md). |
| SW-MQ-0082 | sw.nero | Nero | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0009. | The monograph meets the standard’s three tests and has passed both acceptance reviews. Corrections to SW-MQ-0009: The replaced row gives one formula and allegiance to strength. He also refuses, tries to kill at V04, and acts from kinship (V05). That he gave the wyverns no order is his own word (SW-CR-0946). At V08 Cyril helps a cat and Nero runs. | The origin of his other forms; what he would do if Monica died. | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | INSUFFICIENT_EVIDENCE (SW-RD-0026, as corrected). | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_NERO.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md). |
| SW-MQ-0083 | sw.hubert-dee | Hubert Dee | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0010. | The monograph meets the standard’s three tests and has passed both acceptance reviews. Corrections to SW-MQ-0010: “Deceived and then genuinely taught” is in the wrong order. He was teaching Norman magic before Monica’s letter and the seal (V12 S17:E000381–E000382; V12 S19:E000100–E000168). | Whether the seal still holds at V13 in the narration; what he withholds from Monica (SW-P-0068). | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | INSUFFICIENT_EVIDENCE (SW-RD-0066). | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_HUBERT_DEE.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md). |
| SW-MQ-0084 | sw.ray | Ray Albright | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0011. | The monograph meets the standard’s three tests and has passed both acceptance reviews. Corrections to SW-MQ-0011: He is on stage in ten units, not nine. | What he is told about his parents; the marriage. | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | INSUFFICIENT_EVIDENCE (SW-RD-0066). | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_RAY_ALBRIGHT.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md). |
| SW-MQ-0085 | sw.elliott | Elliott Howard | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0012. | The monograph meets the standard’s three tests and has passed both acceptance reviews. Corrections to SW-MQ-0012: V03 S14:E000499 is about Isaac and not the uncle (V08 S22:E000306–E000328). | His house and his betrothal after graduation; SW-P-0034. | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | INSUFFICIENT_EVIDENCE. | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_ELLIOTT_HOWARD.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md). |
| SW-MQ-0086 | sw.glen | Glen Dudley | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0013. | The monograph meets the standard’s three tests and has passed both acceptance reviews. Corrections to SW-MQ-0013: V02 S11, his first scene, is also his viewpoint and is missing from the replaced row. The unspoken feeling is given in Louis’s view only (ANOTHER-LOWER S20:E000409). | Whether he was ever told the cost of the sealing; his magic after the examination. | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | INSUFFICIENT_EVIDENCE (SW-RD-0066, 0071); the readiness assessment’s section 8 gives the causes. | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_GLEN_DUDLEY.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md). |
| SW-MQ-0087 | sw.rosalie | Rosalie Miller, née Verde | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0014. | The monograph meets the standard’s three tests and has passed both acceptance reviews. Corrections to SW-MQ-0014: The replaced row treats her speech as barely recorded. That was a capture gap: the monograph tabulates 253 lines. | Her inner life as a married woman is thinly evidenced. | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | INSUFFICIENT_EVIDENCE (SW-RD-0052, 0055, 0066). | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_ROSALIE_MILLER.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md). |
| SW-MQ-0088 | sw.mary | Mary Harvey | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0015. | The monograph meets the standard’s three tests and has passed both acceptance reviews. Corrections to SW-MQ-0015: Her viewpoint appears in nine units, not ten. That she let the tool be stolen on purpose is Lynn’s inference (SW-CR-0948). | What she foresees and withholds; why she tested Monica (SW-P-0024). | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | INSUFFICIENT_EVIDENCE (SW-RD-0016, 0066). | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_MARY_HARVEY.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md). |
| SW-MQ-0089 | sw.isabelle | Isabelle Norton | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0016. | The monograph meets the standard’s three tests and has passed both acceptance reviews. Corrections to SW-MQ-0016: She is not an adviser to Albert’s council. She belongs to no council, and at times advises Albert or acts with him (V12 S13:E000211); she presents Isaac’s road project under her house’s name and exposes the Dees’ aim (V12 S19:E000092, E000259–E000261; V12 S18:E000336). The origin of the act is told in three differing accounts (V01 S15:E000776–E000788; AFTER04 S25:E000077–E000082; V12 S13:E000120–E000146). | Her motives from V07 rest on speech and other viewpoints. | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | INSUFFICIENT_EVIDENCE. | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_ISABELLE_NORTON.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md). |
| SW-MQ-0090 | sw.bridget | Bridget Greyham | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0017. | The monograph meets the standard’s three tests and has passed both acceptance reviews. Corrections to SW-MQ-0017: The “ten refusals” of Benjamin are about ten by his own count (AFTER04 S21:E001406). That her coaching reverses her V02 verdict on Monica is not shown. | Her state of mind after V09. | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | INSUFFICIENT_EVIDENCE. | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_BRIDGET_GREYHAM.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md). |
| SW-MQ-0091 | sw.wildianu | Wildianu | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0018. | The monograph meets the standard’s three tests and has passed both acceptance reviews. Corrections to SW-MQ-0018: He assents, after a pause, to the order to kill Hubert and does not carry it out. No reason is given, and Isaac still counts the order as standing that evening (V06 S19:E000627–E000631; V06 S22:E000146–E000161). For his feeling for Irene he offers six words, romantic love last (V08 S25:E000356). | Why he left the order undone; what he feels for Irene. | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | INSUFFICIENT_EVIDENCE. | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_WILDIANU.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md). |
| SW-MQ-0092 | sw.duke-clockford | Duke Clockford, Darius Knightley | COMPLETE_AT_BOUNDARY (V13 and the four companions). Replaces SW-MQ-0019. | The monograph meets the standard’s three tests and has passed both acceptance reviews. Corrections to SW-MQ-0019: none. | His motives rest largely on Mary’s account; no scene shows his own view outside V08. | The next admitted unit; any correction to a claim it rests on. | The monograph and its scene account. | INSUFFICIENT_EVIDENCE (SW-RD-0035, 0066). | [Monograph](../06%20Character%20and%20Relationship%20Arguments/SW_CHARACTER_DUKE_CLOCKFORD.md) | Self-containment review and fidelity review, recorded separately in the [acceptance record](../08%20Audits%20and%20Manifests/SW_V13_MONOGRAPH_AND_PRODUCT_ACCEPTANCE_RECORD.md). |

## 2. Directional relationships and obligations — SW-R

Owns A-to-B relationship change; B-to-A is separate even within a shared episode.

Fields: actor; recipient; relation/role; actor's aim; trust/disclosure state before/after; obligation origin/terms; initiative/refusal; dependency/resources/power; concealment or disclosure act; conflict/repair; independent goals; reciprocity assessment; linked knowledge/state IDs.

Attraction, affection, loyalty, duty, dependence and understanding are separate variables. No romance score or assumed mutuality is stored.

Records at V01:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0001 | Monica → Louis | Junior Sage; avoid his anger; complete the task. | Fear with trust in his competence → unchanged; goodwill to his family. | Obeys under coercion; reports in writing. | She privately reads his motives correctly. | Asymmetric; her goal is to survive the year. | 009, 011, 094 |
| SW-R-0002 | Louis → Monica | Uses her as an incongruous instrument; wants her confident. | Respect hidden behind insult. | Holds the king’s mandate and the power of choice; feeds her sweets. | Conceals his disciple and his reading of the order. | Asymmetric; his goals include his own pride and the king’s business. | 010, 011, 116, 117, 118, 119 |
| SW-R-0003 | Monica → Nero | Comfort; candour. | Full trust → unchanged. *Qualified at V13, 2026-12-13:* at V10 Monica herself doubts that “trust” is the word: she relies on him, and that is a fact (V10 S17:E000274–E000276). | Dependent for comfort and errands. | Unaware he withholds the kiss. | Mutual in care. | 039, 041 |
| SW-R-0004 | Nero → Monica | Teasing protector; calls her his favourite. | — | Volunteers; vows violence against anyone who breaks her. | Withholds the kiss; hides his own nature from others. | Possessive; own goals undisclosed. | 072, 076, 102 |
| SW-R-0005 | Monica → Isabelle | Grateful, bewildered; defers though older. | Low → grateful acceptance. | Receives protection by staged cruelty. | Worries for Isabelle’s reputation. | Unequal in enthusiasm. | 018, 025, 082 |
| SW-R-0006 | Isabelle → Monica | Adoration; collaborator in the cover. | Knows identity from the start. | Initiates every intervention. | Performs cruelty as care. | Her own enjoyment of the role. | 019, 025, 128 |
| SW-R-0007 | Monica → Lana | First friendship; wants to be liked; plain speech by exit. | Fear → trust; fears losing her over the post. | Initiates a request to be taught. | Does not disclose identity. | Becoming mutual. | 045, 046, 082, 083, 112 |
| SW-R-0008 | Lana → Monica | Brusque care; pride in her braiding. | Scorn → friendship. | Teaches, routes her round crowds, apologizes. | — | Lana has her own outsider wound. | 031, 047, 055, 083 |
| SW-R-0009 | Monica → Felix | Ward to be guarded; fear of proximity and rank. | Thanks him, avoids him. | Cannot refuse his assignments. | Unaware of his tests, kiss and devotion to her other self. | No romantic interest shown. | 048, 075, 085, 113 |
| SW-R-0010 | Felix → Monica | Suspect, pet, game; useful accountant. | Suspicion without fear → keeps her close. | Rank and charm; stakes his office on her. | Tests her; conceals much; kisses her cheek. | Asymmetric; his aims withheld. | 036, 063, 069, 073, 075, 078, 088 |
| SW-R-0011 | Monica → Cyril | Fear of his temper; admiration of his striving. | Fear → admiration. | Accepts his training. | Anonymous treatment and brooch repair. | One-sided care; he does not know. | 089, 101, 114 |
| SW-R-0012 | Cyril → Monica | Hostility for disrespect to Felix → professional recognition. | Distrust → qualified respect; private suspicion. | Supervises, investigates on her behalf. | Nearly checks her hand; interrupted. | Developing; his goal is Felix’s and his family’s approval. | 057, 080, 091, 111, 114 |
| SW-R-0013 | Felix → Cyril | Trusts his fairness; protects him. | — | Assigns him to Monica deliberately. | Hides Wildianu from him. | Partial disclosure only. | 103, 120 |
| SW-R-0014 | Cyril → Felix | Devoted loyalty; seeks recognition. | Total trust. | Defends him with force. | Unaware of Felix’s secrets. | Asymmetric knowledge. | 023, 096 |
| SW-R-0015 | Felix → Elliott | Uses his vigilance. | — | Lies to him about the night. | — | Partial disclosure. | 079 |
| SW-R-0016 | Elliott → Felix | Watchful friend; resents solo risks. | — | Sets traps on his behalf. | — | — | 036, 061 |
| SW-R-0017 | Felix → Duke Clockford | Grandson and dependant. | — | States he cannot defy the duke. | Removes the duke’s placements. | Conflict concealed. | 062, 120 |
| SW-R-0018 | Louis → Felix | Watcher; finds him uncanny. | Distrust. | King’s mandate. | Surveillance brooch disguised as a father’s gift. | Opponents. | 009, 119 |
| SW-R-0019 | Felix → Louis | Believes Louis watches him; resents theft of his prey. | Distrust. | Destroyed the brooch. | Hides his literacy. | Opponents; misattributes the arrest. | 120, 121 |
| SW-R-0020 | Thornley → Monica | Contempt → terror and recognition. | — | Attempted erasure and destruction of her mind. | — | Ended by arrest. | 104, 107 |
| SW-R-0021 | Selma → Aaron | Devotion without return. | — | Committed crimes for him. | — | Not reciprocated. | 064, 065 |
| SW-R-0022 | Lynn → Louis | Service without reverence. | — | Courier and transport. | — | — | 094, 117 |

Records at V02:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0023 | Monica → Lana | Friend; wants to be with her. | Fear of shaming her → asks to go with her; treasures her notes. | Monica initiates a request for the first time. | Refusal repaired by Lana’s return. | Mutual; Lana has merchant ambitions. | 003, 008, 058 |
| SW-R-0024 | Lana → Monica | Friend and protector. | Pride-driven help → public claim of friendship. | Daily notes in convalescence. | Hurt at the tea, healed by the coffee. | Mutual. | 029, 031, 032 |
| SW-R-0025 | Monica → Casey | Friend, then rescuer. | Trust → knows of the discarded tea, chooses not to look → accuses → refuses to forget her. | Saves her from execution by bargaining. | Exposure; grief. | Asymmetric. | 027, 073, 090, 095 |
| SW-R-0026 | Casey → Monica | Instrument of access; ambivalent affection. | Cultivated trust → confession → farewell by name. | Uses Monica’s schedule access. | Throws away her tea to rescue her; final apology for promises. | Casey’s aim: kill or win Felix. | 082, 097 |
| SW-R-0027 | Monica → Cyril | Subordinate; growing trust; guilt. | Fear → trust; calls him Cyril. | Refuses to recant for his sake. | Lets him bear blame for the rope. | Asymmetric. | 043, 069, 098 |
| SW-R-0028 | Cyril → Monica | Concealed protector. | Fair judgment → active care disguised as duty. | Does her work; carries her; chocolate. | Apologizes for a fault not his. | Seeks the prince’s approval in parallel. | 026, 046, 059, 098 |
| SW-R-0029 | Elliott → Monica | Contempt cracked by shame and respect. | Distrust → trusts her eye; protects her as a noble. | Orders her to safety. | Cannot apologize for castling. | His code of roles. | 020, 021, 024 |
| SW-R-0030 | Monica → Elliott | Fear; unspoken debt for the idea of duty. | Unchanged outwardly. | — | Fears his anger over chess. | — | 033 |
| SW-R-0031 | Felix → Monica | Taming game, anger at harm, identification with his former self. | Suspicion → guardian presence at her bedside. | Demands she meet expectations. | Exploits her slip; joins the barbecue. | Seeks the Silent Witch, not Monica. | 036, 038, 049, 061 |
| SW-R-0032 | Monica → Felix | Wary duty. | Unchanged; registers his charm as pressure. | Must meet royal expectation. | Hides the attempt on his life. | — | 036, 038 |
| SW-R-0033 | Felix → the Silent Witch | Adoration and search. | From afar → resolved to find her. | — | Keeps her papers locked away. | Personal absorption. | 065, 087, 088 |
| SW-R-0034 | Louis → Monica | Instrumental care; values her cooperation. | Reward and warning. | Concedes on Casey for her sake. | Warns against attachment. | His faction and mission. | 009, 096, 099 |
| SW-R-0035 | Monica → Louis | Fear and trust; bargaining partner. | Trusts his word at once. | Wins a concession. | Asks his faction directly. | — | 095 |
| SW-R-0036 | Isabelle → Monica | Devotion as policy. | Unchanged; private debt explained. | Revenge on Caroline; convalescence room. | Public cruelty as cover. | Repays Kerbeck’s debt. | 052, 055 |
| SW-R-0037 | Claudia → Monica | Coerced friendship; lifesaver refusing thanks. | Jealous watching → claimed friendship. | Saves her life. | Baits her with the Silent Witch. | Devotion to Neil. | 047, 048, 050, 068 |
| SW-R-0038 | Claudia → Neil; Neil → Claudia | Devoted fiancée; dutiful, self-doubting fiancé. | — | Parents’ arrangement. | Height and rank disparity. | — | 048 |
| SW-R-0039 | Monica → Glen; Glen → Monica | Kinship in concealment; cheerful partnership. | Secret kept on both sides. | Dance partners. | Each unknowingly shields the other. | Glen’s master unnamed. | 015, 018 |
| SW-R-0040 | Felix → Glen | Suspicion because of his master. | Watchful. | Uses the dance to observe. | No link found. | — | 040 |
| SW-R-0041 | Bridget → Felix | Probing, unseduced; childhood acquaintance. | Tests his memory. | — | Underwater exchange at tea. | Her own judgment of Monica. | 039 |
| SW-R-0042 | Casey → Felix | Would-be assassin of the duke’s candidate. | — | Father’s order. | Thwarted. | Bright and Randall. | 080, 081 |

Records at V03:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0043 | Monica → Bernie | Former friend; wanted his approval. | Longing and fear → renunciation; gratitude for his cover. | She defends Lana first. | Wants to apologize; asks why he protected her. | Asymmetric. | 028, 043, 045, 058 |
| SW-R-0044 | Bernie → Monica | Envious former helper. | Contempt → knows her identity and mission; protects her cover. | Holds her secret. | Demands lifelong gratitude. | His own pride. | 004, 046, 054, 056 |
| SW-R-0045 | Monica → Felix | Guard and, for one night, fellow ghost. | Wariness → gratitude and play; wants nothing from him. | She reaches out first. | Hides her identity and mission; keeps the pendant locked away. | No romantic interest shown. | 100, 107, 119, 120, 126 |
| SW-R-0046 | Felix → Monica | Pet, fellow delinquent, keeper of Ike’s memory. | Suspected assassin → secret-sharer. | Pays for the book; gives the pendant. | Self-exposure at the throat; possessive gift. | Seeks to be remembered. | 087, 107, 118, 119 |
| SW-R-0047 | Felix → the Silent Witch | Admiration he calls first love. | Papers collected; face never seen. | Plans to meet her as king. | — | Absorption in her magic. | 103, 104 |
| SW-R-0048 | Duke Clockford → Felix | Commander and grandfather. | Public warmth; private contempt. | Commands the school; punished the boy through his page (dream). | — | The house’s authority. | 061, 113 |
| SW-R-0049 | Felix → Duke Clockford | Obedient grandson outwardly. | Emptied compliance. | Gathers nobles who resent the duke. | Concealed. | Vow to the name. | 061, 082 |
| SW-R-0050 | Felix → the friend | Mourner and promise-keeper. | — | Pursues the friend’s wish. | — | Unnamed friend, presumed dead. | 101, 109 |
| SW-R-0051 | Monica → Lana | Friend defended. | Trust; credits her with steadiness. | Defends her against Bernie. | Still hides her identity. | Mutual. | 045 |
| SW-R-0052 | Lana → Monica | Friend, armourer, defender. | Guesses without prying. | Dresses and defends her. | — | Mutual. | 032, 044, 049 |
| SW-R-0053 | Elliott → Monica | Suspicious respect; warning. | — | Teaches by warning. | Apologizes in effect. | His code. | 017, 022 |
| SW-R-0054 | Louis → Monica | Instrumental user who judges her heartless. | Unchanged. | Lends Lynn; reports. | Contemptuous verdict to Casey. | Mission. | 029, 131 |
| SW-R-0055 | Mary → Monica | Colleague, user of her computations, tester. | — | Permits a crisis to test her. | Silent when questioned. | The stars’ reading. | 070, 093, 115, 116 |
| SW-R-0056 | Casey → Monica | Former friend at a distance. | Concern. | Sends a package without her name. | Angered by Louis’s verdict. | — | 129, 131 |
| SW-R-0057 | Porter → Monica’s father | Friend. | — | Values his book. | — | — | 106 |
| SW-R-0058 | Yuan → Monica, Felix | Hunter of secrets. | — | Commissions a forged uniform. | — | Imperial mission. | 125 |

Records at V04:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0059 | Monica → Cyril | Grateful junior; borrows his “charm”. | Trust → fear for his life. | Testifies for him to his mother. | Does not know the flower’s meaning. | — | 032, 074, 090, 110, 111 |
| SW-R-0060 | Cyril → Monica | Concealed invitation and care. | Unspoken. | Gives flower, help, dance. | Calls it a charm; notices her hand. | Seeks Felix’s approval too. | 028, 032, 108–110 |
| SW-R-0061 | Monica → Felix | Guard who misses Ike. | Keeps his secrets from Louis. | — | Senses obsession. | — | 009, 067, 117 |
| SW-R-0062 | Felix → Monica | Attachment; jealousy; entrusts a wish. | — | Cannot give flowers. | Possessiveness over the pendant. | His own wish overrides. | 081, 114, 116 |
| SW-R-0063 | Monica → Bernie | Formal gratitude. | Friendship ended. | — | — | — | 038 |
| SW-R-0064 | Bernie → Monica | Rival; future ally. | Confession. | Offers help as count. | — | Heirship. | 037, 038 |
| SW-R-0065 | Louis → Monica | Indifference to her humanity; responsibility for the plan. | Withholds the hypothesis. | Takes blame. | — | Faction. | 050, 096, 119, 120 |
| SW-R-0066 | Louis → Glen | Master using an unknowing decoy. | Glen unaware. | Suit, discipline. | — | Mission. | 065, 101 |
| SW-R-0067 | Felix → Glen | Knowing use; praise. | — | Nominates him. | — | Managing Eliane. | 064, 079 |
| SW-R-0068 | Monica ↔ Ray | Fellow recluses. | Secret shared. | Invitation; rescue by curse. | — | Albright honour. | 023, 048, 094, 095 |
| SW-R-0069 | Myra → Cyril | Fearful mother → resolve to welcome. | — | Will write. | Unopened chocolate. | — | 077, 078 |
| SW-R-0070 | Cyril → Myra | Yearly invitations. | Longing. | — | — | — | 075, 076 |
| SW-R-0071 | Eliane → Felix; Eliane → Glen | Entitled pursuit; fury. | — | — | Sabotage. | The duke’s favour. | 054, 056, 063 |
| SW-R-0072 | Bridget → Felix | “My prince”, to be taken back. | — | Watching. | — | Ten-year endurance. | 027, 118 |
| SW-R-0073 | Neil ↔ Claudia | Flower given; dance. | — | Cyril makes time. | — | — | 106 |
| SW-R-0074 | The traitor → 閣下; → Venedict Rain | Dependence; hatred. | — | Puppet curse to complete. | Hiding. | Survival. | 122, 123 |

Records at AFTER04:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0075 | Monica → Felix (as Ike) | Fellow delinquent; promises help with the next scheme. | Keeps his secret; uneasy at being his subject. | Initiative from him; she consents. | Lies about Heims-Naria. | — | 044, 063, 144 |
| SW-R-0076 | Felix → Monica | Listener and fellow delinquent; care and teasing. | Shares his love of the Witch’s work. | His initiative. | Source of the birthday unstated. | — | 062, 137, 138, 149 |
| SW-R-0077 | Monica → Lana | Friendship; a gift asked for. | Open. | — | Her planned departure unspoken. | Lana’s birthday planned. | 147, 148 |
| SW-R-0078 | Lana → Monica | A handmade gift chosen with care. | Hides the work until finished. | — | — | — | 146, 147 |
| SW-R-0079 | Monica → Cyril | Admiration; takes his lesson. | — | — | Draws him away from Benjamin. | — | 079; S21:E000604–E000626 |
| SW-R-0080 | Cyril → Glen; Glen → Cyril | Protection; admiration. | Oath before the prince. | Cyril’s authority. | — | Glen’s gifts of smoked meat. | 074, 075, 093, 097 |
| SW-R-0081 | Byron → Cyril; Cyril → Byron | Rivalry and praise; hoped-for friendship. | — | Duel by request. | Byron’s misreading of Sheila. | — | 049, 069, 109, 154 |
| SW-R-0082 | Byron ↔ Sheila | Unspoken attachment on both sides. | Thread and card. | Arranged engagement. | Misunderstanding; corrected on her side. | Graduation dance hoped for. | 155, 156, 158 |
| SW-R-0083 | Elliott ↔ Benjamin | Friendship across rank. | Elliott withholds an event. | — | Against Elliott’s creed. | Benjamin’s music as support. | 111, 112 |
| SW-R-0084 | Elliott → Felix (childhood) | Playmate and teacher. | A secret about tree-climbing. | — | — | Felix’s kindness to him. | 122, 123 |
| SW-R-0085 | Claudia → Felix | Contempt without address. | — | Felix tolerates. | — | — | 055, 057, 061 |
| SW-R-0086 | Isabelle → Monica | Devotion; support as theatre and method. | — | — | — | Birthday quill. | 128, 151 |
| SW-R-0087 | Monica → Hilda; Hilda → Monica | First season’s card; joy. | — | — | — | Solstice visit hoped. | 160, 162 |
| SW-R-0088 | Louis ↔ Rosalie | Devotion; a doctor’s care. | — | — | — | — | 023–028 |
| SW-R-0089 | Louis → Glen | Harsh teaching. | — | Master’s power. | — | — | 099 |

Records at V05:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0090 | Felix → the Silent Witch | Admiration, longing; resolved to find her. | Paper shared. | His initiative. | She hides from him. | — | 042, 102, 133, 178 |
| SW-R-0091 | Monica (as the Witch) → Felix | Wants him not to give up; fears exposure; suspects him. | Writes to him; flinches. | — | Mutual concealment. | — | 055, 056, 121, 132 |
| SW-R-0092 | Felix → Nero | Keeps the secret under threat. | Disclosed. | Nero’s threat. | — | — | 107, 127 |
| SW-R-0093 | Nero → Monica | Master by choice; protective fury. | — | Dragon obeys the stronger. | — | — | 105, 124 |
| SW-R-0094 | Monica → Glen; Glen → the Witch | Secret help; wariness to trust. | — | — | Glen does not know. | — | 059, 060 |
| SW-R-0095 | Monica ↔ Ray | Respect; joint secret inquiry. | Partial: father withheld. | — | — | — | 113, 118, 121 |
| SW-R-0096 | Monica ↔ Bartholomeus | Hired helper on a mutual misunderstanding. | — | Employment. | Misreading. | — | 065, 066, 150 |
| SW-R-0097 | Monica ↔ Hilda | Homecoming; protective silence. | Partial. | — | The noble’s name. | — | 164, 167 |
| SW-R-0098 | Cyril ↔ his mother | Reconciliation. | Open. | — | Repaired. | — | 152–155 |
| SW-R-0099 | Felix → Clockford | Performed obedience; private resistance. | — | Clockford’s power. | Concealed. | — | 096, 097, 159 |
| SW-R-0100 | Albert → Felix; Albert → Lionel | Suspicion; affection. | — | — | — | — | 162 |
| SW-R-0101 | Bridget → Felix | Concealed grief. | — | — | — | — | 183 |
| SW-R-0102 | Sams → 閣下; Sams → Venedict | Dependence; guilt and terror. | — | — | — | — | 140, 147 |

Records at V06:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0103 | Felix → Monica | Attentive; wants to be relied on; overlays a remembered friend. | — | — | She refuses. | — | 114, 115, 166, 167 |
| SW-R-0104 | Monica → Felix | Fear and suspicion beside attachment to Ike. | — | — | — | — | 026, 066, 113 |
| SW-R-0105 | Monica ↔ Cyril | Respect; need of his ordinary self; protection. | — | — | Her identity hidden. | — | 048, 127, 139, 157 |
| SW-R-0106 | Monica ↔ Raul, Ray | The three youngest Sages. | Partial. | — | — | — | 039, 046, 121 |
| SW-R-0107 | Monica ↔ Lana | A shared future offered; guilt. | — | — | Her departure hidden. | — | 124, 137 |
| SW-R-0108 | Hubert → Monica; Monica → Hubert | A hunter’s fixation; fear turned to anger. | Hubert knows her. | His knowledge. | — | — | 154, 156, 163, 164 |
| SW-R-0109 | Glen → Hubert | Grievance and resolve. | — | — | — | — | 094, 101, 143 |
| SW-R-0110 | Clockford → the Witch; the Witch → Clockford | Recruitment; refusal and anger. | — | His power; her rank. | — | — | 061–065 |
| SW-R-0111 | Albert → Felix; Albert → Glen, Monica | Rivalry; friendship by plan. | — | — | — | — | 107, 108, 117 |
| SW-R-0112 | Isabelle → Monica; Isabelle → Hubert | Guardian; threat. | — | Her family’s power. | — | — | 175, 176 |
| SW-R-0113 | Louis → Emmanuel; Mary → Emmanuel | Enmity; sorrow. | — | — | — | — | 016, 190; S28:E000066 |
| SW-R-0114 | Cyril ↔ the ice spirit | Courtesy; a promised offering. | — | — | — | — | 182, 192 |
| SW-R-0115 | Bartholomeus → Monica | Elder-brotherly care. | — | — | His misreading persists. | — | 207 |
| SW-R-0116 | Robert → Monica | A suit through chess. | — | — | — | — | 098, 099 |

Records at V07:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0117 | Monica → Bartholomeus; Bartholomeus → Monica | Reliance; support funded by Mary. | — | — | His misreading persists. | — | 005, 015, 115 |
| SW-R-0118 | Monica ↔ Louis | Mutual concealment; a test. | Partial. | Rank and mission. | Each withholds. | — | 135, 136, 138, 143 |
| SW-R-0119 | Monica → Felix | The wish to know him. | — | — | Unspoken conclusion. | — | 179, 211 |
| SW-R-0120 | Bridget → Felix | Love for the boy; revulsion at the present prince. | — | — | Hidden. | — | 165, 172, 176 |
| SW-R-0121 | Bridget ↔ Monica | Bargain turned partnership. | Partial. | — | Monica withholds. | — | 153, 155, 182, 212 |
| SW-R-0122 | Cyril ↔ Romaria | A gift and a custody. | — | — | — | — | 124, 127 |
| SW-R-0123 | Raul → Cyril, Glen, Monica | Wish for friendship. | — | — | — | — | 033, 131 |
| SW-R-0124 | Emmanuel → Clockford; Emmanuel → Louis | Dependence and fear; envy. | — | Clockford’s power. | The whistle hidden. | — | 057, 058, 147 |
| SW-R-0125 | Felix → Emmanuel | An offer of help. | — | — | Motive withheld. | — | 148, 150 |
| SW-R-0126 | Sezdio → humans; Sezdio → Monica | Hostility; acknowledgement without thanks. | — | — | — | — | 045, 140 |
| SW-R-0127 | Lynn ↔ Carla | Gratitude and care. | — | — | — | — | 117 |
| SW-R-0128 | Mary → Bartholomeus; Mary → an unnamed person | Patronage; a wish to keep someone alive. | — | Leverage over the theft. | — | — | 114, 224, 225 |
| SW-R-0129 | Yuan → his master; the master → the Witch | Service; curiosity. | — | — | — | — | 220–223 |
| SW-R-0130 | The page → young Felix; young Felix → the page | Devotion; attachment, as reported. | — | — | — | — | 163, 205, 217 |

Records at V08:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0131 | Monica → Isaac | Wish to save and to know. | — | — | Unnamed feeling. | — | 235, 240, 241 |
| SW-R-0132 | Isaac → Monica | Reverence; cannot harm; glad to be remembered. | — | — | — | — | 175, 202, 261 |
| SW-R-0133 | Isaac ↔ sw.arc | Master, friend, brother; guilt. | — | — | The double hidden. | — | 115, 118, 146 |
| SW-R-0134 | Clockford → Isaac; Isaac → Clockford | Tool and discard; planned assassination. | — | Total. | Each hides. | — | 090, 106, 191, 205 |
| SW-R-0135 | Clockford → sw.arc | Contempt. | — | Total. | — | — | 110, 111, 135, 145 |
| SW-R-0136 | Monica ↔ the emperor | Bargain under threat. | — | — | — | — | 061, 064 |
| SW-R-0137 | Monica ↔ Porter | The bystander and the daughter. | — | — | — | — | 081–085 |
| SW-R-0138 | Monica ↔ Hilda | Trust; the designs given. | — | — | — | — | 264–268 |
| SW-R-0139 | Elliott ↔ Isaac | Loathing; a bystander’s watch. | — | Threat. | — | — | 219–223 |
| SW-R-0140 | Cyril → the false prince; Monica → Cyril | Loyalty to his own choice; respect. | — | — | — | — | 228, 229 |
| SW-R-0141 | Isaac → Emmanuel; Clockford → Emmanuel | Coercion; the trap. | — | — | — | — | 089–094, 190 |
| SW-R-0142 | Louis → Monica; Louis → Lionel | Withholding; loyalty. | — | — | — | — | 187, 188 |
| SW-R-0143 | Wildianu → Irene, sw.arc, Isaac | Love unnamed; service. *Qualified at V13, 2026-12-13:* the feeling is unnamed, not “love unnamed” (V08 S25:E000356). | — | — | — | — | 280–282 |
| SW-R-0144 | Mary ↔ Clockford; Monica ↔ Casey | Former fiancés; friendship renewed. | — | — | — | — | 249, 294, 296 |

Records at V09:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0145 | Monica → Isaac | Friend; master to apprentice. | — | — | — | — | 126, 173 |
| SW-R-0146 | Isaac → Monica | Love; devotion; jealousy. | — | — | Unspoken to her. | — | 128, 143, 179 |
| SW-R-0147 | Monica ↔ Cyril | Senior and junior; joint work. | — | — | — | — | 011, 146, 147, 177 |
| SW-R-0148 | Bridget → Monica and Cyril | Belief that Monica loves Cyril unawares. | — | — | — | — | 040 |
| SW-R-0149 | Monica ↔ Lana | Friendship; neighbours. | — | — | — | — | 010, 151, 162 |
| SW-R-0150 | Monica ↔ Louis | Defeat and respect. | — | — | — | — | 104, 137 |
| SW-R-0151 | The king → Isaac | Knowledge; pardon; thanks. | — | Royal. | — | — | 106, 107 |
| SW-R-0152 | Monica → Clockford | A silent threat. | — | Knowledge. | — | — | 099 |
| SW-R-0153 | Cyril → Isaac | Respect unchanged. | — | — | — | — | 180 |
| SW-R-0154 | Elliott ↔ Isaac | Mutual dislike; help. | — | — | — | — | 027, 139 |
| SW-R-0155 | The emperor → Bridget; Albert → Bridget | Proposal; admiration. | — | — | — | — | 155 |
| SW-R-0156 | Glen ↔ Eliane | Her visit; his obliviousness. | — | — | — | — | 157 |

Records at EXTRA09:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0157 | Hilda → Monica | Protection vowed; letting go. | — | — | — | — | 006, 012, 013 |
| SW-R-0158 | Louis → Monica (early) | Exasperation; his own standing; no curiosity. | — | — | — | — | 020, 023 |
| SW-R-0159 | Nero ↔ Monica (early) | Indifference met by insistence; the name learned. | — | — | — | — | 027, 029, 030 |
| SW-R-0160 | Lana → Monica | Protective resolve; gifts made; reunion. | — | — | — | — | 106–108, 120, 169 |
| SW-R-0161 | Cyril ↔ Monica | Apology; unexplained care; first name used. | — | — | — | — | 102, 137, 165 |
| SW-R-0162 | Isaac → Monica | Fan; apprentice; glad to be Ike. | — | — | — | — | 133, 173, 177 |
| SW-R-0163 | Mary → Clockford | Former fiancée; mourning resolved in advance. | — | — | — | — | 151–154 |
| SW-R-0164 | Cyril → Claudia and Neil | Secret help; brother-in-law to be. | — | — | — | — | 113 |

Records at V10:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0165 | Monica → Isaac | Teacher with a standard; welcome home. | — | — | — | — | 040, 160, 163 |
| SW-R-0166 | Isaac → Monica | Apprentice; joy; desire to learn. | — | — | — | — | 042, 146, 160 |
| SW-R-0167 | Wildianu → Isaac | Care for one who needs looking after. | — | — | — | — | 170–172 |
| SW-R-0168 | Isaac ↔ Brendan | Recruited; steward. | — | Employment. | — | — | 140–143 |
| SW-R-0169 | Rick ↔ Darrell | Love; use; defiance. | — | — | — | — | 090, 110–114, 131, 133 |
| SW-R-0170 | Lana → Rick | Employer; trust to rebuild. | — | Employment. | — | — | 149–151 |
| SW-R-0171 | Cyril ↔ Monica | Pride; shared responsibility. | — | — | — | — | 137–139 |
| SW-R-0172 | Cyril ↔ Isaac | Formality; a lantern. | — | — | — | — | 157–159 |
| SW-R-0173 | Darrell ↔ Ruferno | Each other’s other half. | — | — | — | — | 106, 119, 124 |
| SW-R-0174 | Adolf → Louis, Monica | Hatred. | — | — | — | — | 176–178 |

Records at V11:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0175 | Monica → Isaac | A master learning a master’s responsibility. | — | — | — | — | 192, 194, 206, 210 |
| SW-R-0176 | Isaac → Monica | Devoted apprentice; disguise; a paper. | — | — | — | — | 205, 207, 210 |
| SW-R-0177 | Cyril ↔ Raul | Names; a quarrel; trust. | — | — | — | — | 049, 055, 155, 158 |
| SW-R-0178 | Cyril → Monica | A present missed; “my junior”. | — | — | — | — | 061, 131, 158, 193 |
| SW-R-0179 | Louis ↔ Adolf | Indifference; hatred; capture. | — | — | — | — | 135, 170, 189 |
| SW-R-0180 | MacLaggan → Adolf | A teacher’s responsibility. | — | — | — | — | 139, 141, 191 |
| SW-R-0181 | Louis ↔ Owen | Trust; the family guarded. | — | — | — | — | 014, 186, 188 |
| SW-R-0182 | Bradford ↔ Ugo | Trust and pride. | — | Apprenticeship. | — | — | 024, 108, 185 |
| SW-R-0183 | Isaac ↔ Baldia | A backer under agreement. | — | Gentleman’s agreement. | — | — | 073, 074 |
| SW-R-0184 | Raul ↔ Monica | Fear of recoil; acceptance. *Qualified at V13, 2026-12-13:* at V13 he acts on having seen her cry: he asks Cyril for ideas to cheer her up (V13 S22:E001430–E001454). | — | — | — | — | 157, 178 |

Records at V12:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0185 | Isaac → Monica | Love stated; jealousy; hope; fear of loss. | — | — | — | — | 033, 068, 105, 211 |
| SW-R-0186 | Monica → Isaac | Master’s care; blind to his feeling. | — | — | — | — | 069, 106, 112 |
| SW-R-0187 | Monica → Cyril | Unnamed distress; shame. | — | — | — | — | 161, 162, 170, 210 |
| SW-R-0188 | Cyril → Monica | Wish for her respect; unread heart. | — | — | — | — | 167, 208, 209 |
| SW-R-0189 | Ray ↔ Frieda | Betrothal; letters; a hand kissed. *Qualified at V13, 2026-12-13:* one row holds two unequal directions; the Ray Albright monograph treats them apart. | — | Betrothal. | — | — | 150, 188, 204, 205 |
| SW-R-0190 | Adeline → Ray | Cruelty and protection. | — | — | — | — | 139, 203, S25:E000553 |
| SW-R-0191 | Hubert ↔ Norman | A master for gain; a sharp pupil. *Qualified at V13, 2026-12-06:* gain is not the whole relation. At V13 Hubert teaches Norman in earnest: to learn the faces of the senior people present, to find the highest-ranking mage by worn robes and staffs, and, as an assignment, to study how a rival company sells its robe (V13 S21:E000061–E000075, E000689; V13 obs. 192–193). A V13 specialist finding adopted at closure (V13 reading section 7.11) was not routed to this row then; routed here through the V13 downstream impact assessment. *Qualified at V13, 2026-12-13:* the teaching does not begin at V13. Hubert has improved Norman’s remote magic and calls him his apprentice before Monica’s letter (V12 S17:E000334, E000381–E000382), and questions him at the talks (V12 S19:E000100–E000168). | — | Apprenticeship. | — | — | 084, 085, 107 |
| SW-R-0192 | Isaac ↔ the Earl of Kerbeck | A pact of silence; partners. | — | Agreement. | — | — | 015, 020–027 |
| SW-R-0193 | Raul ↔ Ray | Friendship by insistence. *Qualified at V13, 2026-12-13:* the insistence is Raul’s. The two directions are unequal, and the Raul Roseburg and Ray Albright monographs treat them apart. | — | — | — | — | 154, 168, 198 |
| SW-R-0194 | The ice spirit → Kayan | Old acquaintance; devoured. | — | — | — | — | 121, 126 |

Records at ANOTHER-UPPER:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0195 | Louis ↔ Rosalie | Study companions; care; love declared; a promise to come for her. | — | Promise. | — | — | 061, 124, 189, 205 |
| SW-R-0196 | Birdland → Rosalie | Regret unspoken to her; harshness remembered. | — | — | — | — | 154, 204 |
| SW-R-0197 | Birdland ↔ Louis | Refusal under three conditions; a sworn answer. | — | — | — | — | 210 |
| SW-R-0198 | Rutherford ↔ Louis | Teacher by blows and recruiter; a giant blind to goodwill. | — | Laboratory. | — | — | 029, 048, 161, 183 |
| SW-R-0199 | Majer → Louis | Supervisor, recommender, named the Barrier Witch. | — | — | — | — | 109, 138, 150, 158 |
| SW-R-0200 | Louis ↔ Owen | Roommates; marmalade and coffee; tournament rivals. | — | — | — | — | 049, 081, 196 |
| SW-R-0201 | Adolf → Louis | Envy, theft, rumour. | — | — | — | — | 082, 143, 145, 215 |
| SW-R-0202 | Louis ↔ Lionel | Friendship; a bout; manners taught. | — | — | — | — | 171, 174, 211 |
| SW-R-0203 | Clockford → Adolf, Emmanuel | Patronage for Sage seats. | — | — | — | — | 215 |
| SW-R-0204 | Louis → Shona; the brothel women | Gratitude; their coins kept. | — | — | — | — | 020, 031, 032, 202 |

Records at ANOTHER-LOWER:

| ID | Actor → recipient | Relation and actor’s aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0205 | Louis ↔ Rosalie | Engagement; misreading; restored understanding; marriage. | — | Engagement; marriage. | — | — | 051, 116, 151, 165 |
| SW-R-0206 | Birdland → Rosalie, Louis | Letters destroyed in drink; recommendation; acknowledgement as a father. | — | Recommendation. | — | — | 051, 060, 145 |
| SW-R-0207 | Louis ↔ Glen | Master for a debt; protector and punisher. | — | Apprenticeship. | — | — | 041, 044, 117, 162 |
| SW-R-0208 | Glen → Rosalie | Gratitude; an unspoken feeling; misplaced mercy. *Qualified at V13, 2026-12-13:* the unspoken feeling is given in Louis’s view only, as one of which Glen is almost unaware (ANOTHER-LOWER S20:E000409). Glen does not name it, and it is not developed. | — | — | — | — | 115, 122, 123 |
| SW-R-0209 | Louis ↔ Monica | Defeated rival; fellow-intake; coerced help. | — | Fellow Sages. | — | — | 100, 113, 159–163, 178 |
| SW-R-0210 | Adolf → Rosalie, Owen | Attempted murder; coercion; poisoning. | — | — | — | — | 136, 137, 154 |
| SW-R-0211 | Louis ↔ Owen | Old friend protected and kept on. | — | — | — | — | 010, 157 |
| SW-R-0212 | Louis ↔ Lionel | Friendship; political alignment. | — | — | — | — | 017, 035, 142 |
| SW-R-0213 | Clockford → Louis | Obstruction of his candidacy. | — | — | — | — | 036, 067 |
| SW-R-0214 | Vivian, Rutherford → Louis | A secret arrangement for his escape. | — | — | — | — | 170 |

Records at V13:

| ID | Actor → recipient | Relation and actor's aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Obs. |
|---|---|---|---|---|---|---|---|
| SW-R-0215 | Monica → Cyril | Junior and colleague; loves him and aims not to burden him. | Unnamed distress (SW-R-0187) → named love, hidden; believes him free. | Asks only not to be disliked; initiative in the request. | Lies that nothing troubles her and names the lie; hides the feeling; attributes his embrace to the drug. | Asymmetric knowledge: he does not know. Her aims include work and the friends she deceived. | 032–039, 102, 242–245, 263–265, 290, 330–336, 340 |
| SW-R-0216 | Cyril → Monica | Senior; protective; wants her to rely on him. | Concern since the party (248) → trust that she does not lie without reason (333). | Offers help; claims her as his companion; plans a visit with candy. | Anger held in; the embrace; panic and self-condemnation; never learns of the drug. *Corrected at V13, 2026-12-13:* “never learns of the drug” overstates. He does not know of it in the scene (V13 S26:E000863); whether he learns later is open. | Feeling unnamed; aims include Highorn's heirship and research. | 248, 251, 308, 314, 323, 330–339 |
| SW-R-0217 | Isaac → Monica | Apprentice; love; aims to keep her and keep her safe. | Love stated to himself (SW-R-0185) → restraint; fear of loss. | Household service; an armed coat (card); a plan with Nero. | Hides his fear; declares her his precious person in public; restrains violence at her word. *Qualified at V13, 2026-12-13:* “at her word” holds for the V13 encounter with Clifford. At V12 she asks him, as his master, to let go of her hand, and he does not (V12 S16:E000366–E000371). | She does not register his feeling. His aims include Erin and politics. | 085–087, 091, 101, 126–130, 161, 229, 266–269, 368 |
| SW-R-0218 | Monica → Isaac | Master; household companion. Reconciled: domestic reciprocity (mugs, the dish asked for, candy meant for him); she reads his grief and technique but not his desire. | Trust → offers the house as a place to be himself. | Restrains his violence by a plea. | Defends Ike to Clifford; calls him an expert in love. | Blind to his feeling; her aims are elsewhere. | 091, 093, 096, 101, 130, 241, 269 391 |
| SW-R-0219 | Monica → Lana | Best friend; wants to be relied on. | Gratitude → offers herself, her memory and her power. | Draws patterns; flies for thread; refuses to use rank. | Fear for Lana's safety breaks her reserve. | Mutual; independent aim of becoming an adult. | 043, 049, 073, 136, 147–156, 162, 212, 226 |
| SW-R-0220 | Lana → Monica | Best friend; teaches her pleasures; protects her. | Holds back her own troubles → relies on her. | Gives the dress robe once her company is first-rate. | Keeps out of Isaac's feeling; guilt that her joy let Clifford name Monica's feeling. | Mutual; independent aim of her company. | 041, 056–060, 079, 141, 152, 225, 226, 359, 362 |
| SW-R-0221 | Clifford → Lana | Childhood friend and secretary; she is his one exception. | Unchanged attachment; disclosure of its origin to Monica only. | Proposal; audit; pistol; blackmail of the director; offer of himself. | Protection by leverage and force; she scolds him. | Asymmetric: she refuses marriage. | 019, 020, 061, 062, 125, 137, 191, 200–202, 228 |
| SW-R-0222 | Lana → Clifford | Employer and childhood friend. | Exasperation → apology for exposing him. | Accepts him as secretary; refuses marriage. | Her childhood dressing of him is the root of his liking. | Asymmetric. | 021, 062, 200, 202, 359 |
| SW-R-0223 | Bartholomeus → Karina | Elder brother; guilt. | Believes her dead; guilt at fleeing. | His boast taught her to refuse no job. | Confession to Monica; praises her appliqué unknowing. | No contact. | 107–110, 189 |
| SW-R-0224 | Karina → Bartholomeus | Younger sister. | Recognition by signature → chooses not to meet yet. | Chooses the timing; an anonymous gift of craft. | Asks Monica to keep silent. | No contact; her aims as an imperial adviser. | 008, 176, 178, 182, 183, 233 |
| SW-R-0225 | Bernie → Monica | Rival and former friend. | Guarded → helpful; recognises her growth. | Arranges thread; escorts her. | Apology unmade; keeps Karina's secret with her. | His aims as earl. | 171–173, 184, 186, 231–238 |
| SW-R-0226 | Monica → Bernie | Former friend; asks his help. Reconciled: asks whether she did well (390). | Trust in his word that she will meet Karina again. | Cries for help; accepts his arm. | — | Recipient of help. | 172, 173, 231, 233 390 |
| SW-R-0227 | Clifford → Monica | Rival over Lana. | Suspicion → candour about his own heart. | Names her feeling. | Dislikes her and Isaac; does not know she is a Sage. | Asymmetric knowledge. | 103, 127, 239–244 |
| SW-R-0228 | Monica → Clifford | Rival over Lana. | Fear → shared root recognised. | Refuses to sell Lana's time. | Defends Ike. | — | 240, 241 |
| SW-R-0229 | Warren → Lana | Suitor and rival merchant. | Contempt → respect. | Contest wager; concession; sincere proposal. | Declined, clear-faced. | Asymmetric. | 030, 075, 077, 078, 219, 221, 222 |
| SW-R-0230 | Lana → Warren | Rival merchant. | Reads his motive → courteous refusal. | Accepts his wager. | No grudge at his ambition. | Independent aim of her company. | 031, 077, 078, 222 |
| SW-R-0231 | Seymour → Lana | Guild director; wants her as daughter-in-law. | Kindly in form → covert blockade. | Blockades suppliers. | Checked by Clifford's leverage. | His aim is his son. | 023, 025, 104, 105, 227, 228 |
| SW-R-0232 | Isaac ↔ Nero | Ally by bargain. | Nero discloses rules of his nature. | Roast chicken for help. | — | Mutual use. | 260–262, 268, 270–274 |
| SW-R-0233 | Melissa → Monica | Coercive guide-keeper. | Takes her for a maid → learns she is the Silent Witch. | Renames and drafts her; advice as a favour; secret protection. | Coercion as comedy. | Her aim is her product. | 285–294, 307, 319, 354 |
| SW-R-0234 | Monica → Melissa | Drafted guide. | Fear → decisive help. | Counts cards; detects the props. | Submits to pinches. | — | 288, 292, 302, 351 |
| SW-R-0235 | Bartholomeus ↔ Lana | Guardian, then employee and boss. | Banter → "you are my boss". | Persuades the strikers; she credits him. | — | Mutual. | 029, 187, 188, 224 |
| SW-R-0236 | Pollock ↔ Lana | Craftsman and heiress. | Contempt as test → recognition. | Sews the couching. | — | — | 145, 155, 160 |
| SW-R-0237 | Lana ↔ Rick | Employer and boy. | Example given; a boy's self-aware love. | Rick learns letters for her. | Rick's jealousy kept in check. | — | 065, 066, 079, 210 |
| SW-R-0238 | Sloth ↔ Veronica | Contract of mutual use. | — | He helps her search; she guards him. | Prop pistols conceal her nature. | Independent aims. | 255, 258, 301, 352 |
| SW-R-0239 | Veronica → Cyril | Seeker and found. | Unknown to him → "found at last". | Purpose withheld. | — | Cyril unaware. | 301, 329 |
| SW-R-0240 | Ria ↔ Veronica | A shared house. | — | — | Different aims: eternal winter (Ria's, by Veronica's reply; inference) against something more important. | Independent aims. | 295, 297, 328 |
| SW-R-0241 | The ice-spirit girl → Monica and Bartholomeus | Stranger; a warning to those who pleased her. | Scorn → faint pleasure. | Warns them to go south. | — | — | 114–120 |
| SW-R-0242 | Lude → Sloth | Dependent. | Credits Sloth with his escape. | — | Drugged report. | — | 316, 324, 326 |
| SW-R-0243 | Leonhardt → Karina | Emperor and appointee. | — | Pardon by appointment; dispatch to Amberd. | — | His aims undisclosed. | 011, 012, 018, 167 |
| SW-R-0244 | Claudia → Cyril and Monica | Sister; discreet confidante. | Knows Monica's circumstances. | — | Tacit preference for a difficult someone. | — | 360, 361, 363, 364 |
| SW-R-0245 | Raul → Cyril | Friend. | — | A sedative in time. | — | — | 246–250, 312, 340 |
| SW-R-0246 | Isaac ↔ Clifford | Strangers in conflict. | — | Disarmed and threatened. | Clifford dislikes him; does not know who he is. | — | 125–130, 241 |
| SW-R-0247 | Isabelle ↔ Lana | Mutual deference. | Fear of dislike → friendly meeting. | Monica introduces them. | — | — | 212, 213, 215 |
| SW-R-0248 | Karina ↔ Monica | Peers of an age. | — | Monica intercedes; keeps the secret. | — | — | 174, 177, 179, 181–183 |
| SW-R-0249 | Melissa → Cyril | Infatuation since V11 (V11 obs. 051); now knows his name and rank; wants an introduction. | Unknown to him → unchanged. | Plans to use Monica's "master" to be introduced. | Unknown to Monica, whom she advises to keep loving. | Asymmetric and unknown; her aims include her product and the clean-up. | 381, 382 |

Relations captured at the V13 monograph reviews, 2026-12-13. The source held these directions and the ledger had no row for them. They are dated by their own units and are not V13 developments unless a V13 locator says so. The last column gives source locators in place of observation numbers.

| ID | Actor → recipient | Relation and actor's aim | Trust and disclosure, before → after | Obligation, power, initiative | Concealment, conflict, repair | Reciprocity; independent goals | Locators |
|---|---|---|---|---|---|---|---|
| SW-R-0250 | Raul → Monica | Friend who notices that she is hurt. | Finds her crying at Mary’s party and says nothing of it then; at V13 he asks Cyril for a reason and for ways to cheer her. | — | She learns only that he said she was troubled (SW-K-0186). He presses her into a comic part the same evening. | She calls him dense, and is wrong about it. | V12 S24:E000350, E000538–E000598; V13 S22:E001430–E001436, E001513 |
| SW-R-0251 | Raul → Melissa | Younger brother; wary, amused, apologetic. | — | He holds the headship she lost. | Evades her anger. Not shown to know of her envy, or that she swapped a vial of his fertiliser. | Hers is in the next row. | V11 S13:E000599–E000638; V13 S22:E001569–E001573; V13 S27:E000468–E000494 |
| SW-R-0252 | Melissa → Raul | Elder sister; envy and grievance, with reliance in a fight. | — | Removed from the headship he now holds. | Sabotages his fertiliser out of spite. | She expects him to fight beside her. | V11 S13:E000656–E000668; V11 S14:E000351–E000368; V13 S27:E000458–E000480 |
| SW-R-0253 | Glen ↔ Hubert (V09) | Allies of one evening against Louis. | Forgotten opponent (V06) → same side. | Monica’s plan sets the terms. | The old injury is not discussed between them. | Hubert wants the battle; Glen acts for Monica and the prince. | V06 S16:E000395–E000396; V09 S12:E000794–E000797; V09 S16:E000031–E000178 |
| SW-R-0254 | Ray → Adeline | Dread; he assumes malice and measures himself against her. | — | She trained him and runs the house he heads in title. | He remembers that she held him and is not shown joining the two pictures. | Hers is in the next row. | V12 S22:E000485–E000491, E000523–E000531 |
| SW-R-0255 | Adeline → Ray | Teases and torments; arranges his marriage in secret. | — | Holds the real power of the house. | Claims spite as her whole motive. She knows the truth about his parents, and nothing shows that he does. | — | V12 S22:E000438–E000469; V12 S23:E000381; V12 S26:E000828–E000870 |
| SW-R-0256 | Ray’s parents → Ray | Left him as a child so that he should “lose nothing”. | — | His father decided on the move. | Whether they meant to return is not stated. | Not reciprocal: he holds a false account of them (SW-ERR-0007). | V12 S25:E000546–E000550; V12 S26:E000828–E000855 |
| SW-R-0257 | Isabelle ↔ Isaac | Fellow devotees of Monica; partners in business. | Deceives him as the prince (V02) → speaks plainly to him as Isaac (V12). | He offers the plan and the Dees’ share; she presents them under her house’s name. | She keeps his part secret at Sechen. That she knew whose plan it was is a strong inference. | Mutual enjoyment; each has political aims. | V02 S20:E000285, E000308; V12 S14:E000116–E000188; V12 S18:E000388–E000390; V12 S19:E000261–E000274 |
| SW-R-0258 | Rosalie → Louis | Loves the rough boy; reads his polish as ambition. | Confession at the window → silence → ends the engagement → misreading ended by his account. | She treats him as a patient when he behaves like one. | Hides the hurt; asks Lynn and Glen, and not him. | His side is in SW-R-0205. | ANOTHER-LOWER S20:E000438–E000458; ANOTHER-LOWER S22:E000684–E000753 |
| SW-R-0259 | Rosalie → Birdland | Daughter who defers and believes herself unwanted. | Believes that he disdains her → learns that he set conditions out of fondness. | He decides about her marriage without telling her. | She tells him that nothing is the matter. | — | ANOTHER-UPPER S20:E000569–E000576; ANOTHER-LOWER S15:E000446; ANOTHER-LOWER S22:E000684–E000689 |
| SW-R-0260 | Rosalie → Adolf | Sees through his courtship; learns that he pushed her. | — | He thrusts her to the ground; she had tried to push him off with her one usable hand. | She does not tell Louis of the proposal in the lines tabulated for her. | — | ANOTHER-LOWER S22:E000085, E000113, E000182–E000183, E000206–E000208 |

## 3. Chronology and epistemic state — SW-K

Owns proposition-specific participant/reader knowledge and event/revelation order.

Fields: proposition ID/formulation; event and disclosure anchors; order/date certainty; knower/attributing observer; knowledge/belief/suspicion/ignorance status; evidence available to that knower; truth assessment separately; prior/current state; source of change; withheld/false information; continuity conflict.

One character's known proposition cannot be inherited by all participants. Uncertain dates remain uncertain. Event order may be partial; no invented complete calendar is required.

Records at V01:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0001 | Relative chronology: Worgan dragon in late summer; three months later Louis’s visit; arrival day with Aaron’s trial and the signboard; school day 1 flowerpot and night sighting; day 2 proof, staircase, Selma, appointment, Cyril’s erasure that evening; day 3 badge, Cyril’s crisis, Thornley’s arrest; one week later epilogue and secret episode. Mission term about one year. | S15:E000033; S15:E000169; S15:E000661; S25:E000173 | Reader | Partial order; no calendar dates. | — | 001, 022, 081, 115 |
| SW-K-0002 | Monica Norton is the Silent Witch. | S15:E000351 | Monica, Nero, Louis, Lynn, Isabelle and household: know. Thornley: guessed, in custody. Cyril: suspects. Felix, council, Lana, school: do not know. | True. | Rosalie was not told at her examination. | 107, 111, 122 |
| SW-K-0003 | Monica’s mission is to guard the second prince. | S15:E000578 | Monica, Louis, Lynn, Isabelle, Nero: know. Felix: purpose unknown to him. | True as stated order. | — | 069 |
| SW-K-0004 | Monica is an agent of the king. | S21:E000347 | Felix: considered and rejected as she is too incompetent. | True in substance. | Felix’s model, SW-S-0011. | 069 |
| SW-K-0005 | The order’s real intent is surveillance. | S27:E000253 | Louis: believes. Monica: suspects a hidden purpose. | Unverified; king not shown. | — | 034, 119 |
| SW-K-0006 | Louis has planted a disciple in the academy. | S27:E000069 | Louis, reader: know. Monica: does not. | True per Louis. | Identity withheld. | 116 |
| SW-K-0007 | Felix holds an upper-spirit contract and knows magic. | S21:E000321; S27:E000367 | Felix, Wildianu, Nero, reader: know. Cyril, council, Monica: do not. Louis: senses something. | True. | Concealed even from Cyril. | 069, 102, 121 |
| SW-K-0008 | Felix’s night outing was a decoy operation. | S19:E000526; S21:E001056 | Elliott, Monica: believe. Felix: knows it false. | False. | Purpose withheld. | 079 |
| SW-K-0009 | Felix knew of Aaron’s fraud for a year. | S21:E000994 | Felix, Wildianu, reader. Council: told otherwise. | True. | — | 074, 077 |
| SW-K-0010 | Felix kissed Monica’s cheek. | S21:E000687 | Felix, officers present, Nero, reader: know. Monica: does not. | True. | Nero withholds it. | 073, 076 |
| SW-K-0011 | Thornley organized the embezzlement and erased Aaron’s and Cyril’s memories. | S24:E000556; S24:E000573 | Monica, Louis, Lynn, council, public via press: know of the crimes. Cyril: unaware of his own erasure. | True per culprit’s own dream. | — | 108 |
| SW-K-0012 | Thornley manipulated Selma. | S24:E000282; S27:E000030 | Monica: infers and reports. | Inference; culprit’s account silent. | Instigator of Selma’s phrase unnamed in her section. | 064, 108 |
| SW-K-0013 | Monica arrested Thornley. | S24:E000641; S27:E000340 | Monica, Lynn, Louis: know. Felix, public: credit Louis. | True. | Misattribution arranged by Louis’s leak. | 120 |
| SW-K-0014 | Authorities may investigate rather than defer to rank. | S22:E000902 | Monica: learns from Cyril. | True for Cyril. | — | 091 |
| SW-K-0015 | Monica treated Cyril in the forest. | S23:E000676 | Monica, Nero, Lynn: know. Cyril: remembers a monster. Felix: told it was a tall man. | True. | — | 098, 103 |
| SW-K-0016 | Louis was beaten by Monica in the selection duel. | S27:E000225 | Louis: remembers. Monica: participant who interprets her selection as pity. | True per Louis. | Examiners’ view unstated. | 013, 117 |
| SW-K-0017 | Felix destroyed Louis’s brooch himself. | S27:E000363 | Felix, Wildianu, reader. Louis: does not know the cause. | True. | — | 121 |
| SW-K-0018 | Monica’s father is dead; she was adopted by his pupil. | S18:E000278 | Monica, reader. | True. | Names, cause and the pupil’s identity withheld. | 032, 090 |
| SW-K-0019 | Thornley’s pride was wrecked by Monica’s published formula. | S24:E000518 | Thornley. Monica: unaware. | True per Thornley. | — | 107 |
| SW-K-0020 | Nero is non-human and probably not a spirit. | S24:E000195 | Felix: intuits. Monica: knows Nero’s abilities. | Undetermined. | Nature withheld. | 102 |

Records at V02:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0021 | Interval of V02. | From about two weeks after enrolment to about six weeks; festival next month. | Reader. | Stated. | S11:E000718; S21:E000232; S22:E000137. | 120 |
| SW-K-0022 | Monica Norton is the Silent Witch. | V02 exit. | Known: Monica, Nero, Louis, Lynn, Isabelle and her maid, Casey (removed). Not known: Felix, Cyril, the school. | True. | Casey learned by act and chant. | 084, 085 |
| SW-K-0023 | An assassination attempt with a 螺炎 failed. | Delivery day. | Known: Monica, Casey, Louis, Lynn, Nero, Felix by overhearing. Not known: Cyril, Elliott, the school. | True. | Concealed by Monica and Louis. | 076, 086, 087 |
| SW-K-0024 | The Silent Witch stopped it. | Same. | Known: as above, including Felix. | True. | Louis overheard. | 087 |
| SW-K-0025 | Casey was the culprit. | Same. | Known: Monica, Louis, Lynn, Nero. Not known: Felix, council, friends. | True. | Withheld from the council. | 080, 095 |
| SW-K-0026 | The timber fell by Cyril’s oversight. | Same. | Believed: Cyril, council. | False. | Monica knows the rope was cut. | 098 |
| SW-K-0027 | Glen is Louis’s disciple. | V02. | Louis; Felix knows Glen’s master’s identity. Not known: Monica, Glen as to decoy role. | Strong inference only. | Name withheld. | 010, 015, 040 |
| SW-K-0028 | Felix was the watcher at Kerbeck. | Three months before V01. | Felix, Wildianu, reader. Not known: Monica. | True. | Felix’s viewpoint. | 064 |
| SW-K-0029 | Felix studies magic and has a spirit. | V01–V02. | Felix, Wildianu, reader; Nero suspects. Not known: Monica, council. | True. | Public denial. | 014, 065, 075 |
| SW-K-0030 | Monica’s father was burned as a heretic; her uncle abused her. | Childhood, before Minerva. | Monica, reader. | Strong inference; memory and delirium. | No date or place. | 034, 044, 045 |
| SW-K-0031 | Caroline poisoned Monica. | Third week of V02 events, approx. | Felix, Cyril, Claudia, Isabelle, teachers; rumour. | True. | Caroline to be expelled. *Corrected at V13, 2026-12-13:* nothing is officially decided. Expulsion is what Cyril thinks fitting (V02 S20:E000279). | 044, 052 |
| SW-K-0032 | The duke plans war on Randall as a step to the Empire. | — | Believed by Casey and Count Bright via Randall nobles. | Unverified report. | No scene with the duke. | 081 |
| SW-K-0033 | Claudia was following Monica over Neil. | Week before the poisoning. | Claudia, Monica, reader. | Stated by Claudia. | Whether she also suspects more, unknown. | 048, 050 |
| SW-K-0034 | MacLaggan does or does not recognize Monica. | V02. | Unknown. | Unresolved. | His remark in the secret episode. | 016, 089 |

Records at V03:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0035 | Monica Norton is the Silent Witch. | V03 exit. | Known: Monica, Nero, Louis, Lynn, Isabelle and her house, Casey, Bernie, Mary. Probable: MacLaggan. Suspicion of something: Yuan. Not known: Felix, Cyril, the council, Lana, Claudia, Glen. *Corrected at V13, 2026-12-13:* Mary is removed. At V03 she does not know of the mission (V03 S20:E000100, Monica’s viewpoint), and among the Sages only Louis and Ray know of it at V06 (V06 S13:E000764). | True. | Bernie by test. | 042, 047, 125 |
| SW-K-0036 | Monica secretly guards Felix. | V03 exit. | Known: Louis, Lynn, Nero, Isabelle, Bernie. Not known: Felix, council. | True. | Bernie inferred from her commands. | 054 |
| SW-K-0037 | Felix studies magic, admires the Silent Witch and goes out at night. | Festival night. | Known: Felix, Wildianu; Monica now knows the study, the admiration and the nights. | True. | Felix told her. | 065, 082, 103 |
| SW-K-0038 | The impostor escaped; the body in the cell was the real Pittman. | Day after the festival. | Known: Louis, Lynn; Yuan, Heidi. Monica told in part. | True per Louis and Yuan. | Withheld from the school. | 122, 123, 125 |
| SW-K-0039 | Mary let the tool be stolen. | Festival night. | Mary; Lynn infers. | Not denied. | Mary’s reason withheld. | 116 |
| SW-K-0040 | The maid is the Silent Witch. | Festival night. | Believed by Bartholomeus. | False. | Overheard word. | 124 |
| SW-K-0041 | Porter is Dustin Günther and was Venedict Rain’s friend. | Festival night and morning. | Monica, Porter. | True. | Nero’s book. | 106, 126 |
| SW-K-0042 | Felix suspected Monica of being an assassin. | Festival night. | Felix, Monica. | True as stated. | Felix told her. | 118 |
| SW-K-0043 | Ten-year markers: Felix’s vow; Mary’s unreadable star. Elliott met the child Felix at six. | About ten years before V03. | Respective speakers. | Stated. | Relation unstated. | 018, 065, 070 |
| SW-K-0044 | Casey sent Monica a package. | After the festival. | Casey, Louis. | True. | Contents withheld. | 131 |
| SW-K-0045 | Interval and dates: about two months into the mission; the tournament a week before the festival; the bell festival the next evening; Monica nearly seventeen; her father’s book published five years before, and recalled and burned at his execution, which V03 does not date; the black dragon about half a year ago. *Corrected at the V13 longitudinal reconciliation, 2026-12-06 (SW-ERR-0013):* the record read "her father’s book burned five years ago"; V04 dates the execution to when Monica was ten (SW-C-0032). | V03. | Reader. | Partial order. | — | 024, 066, 099, 105, 129 |

Records at V04:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0046 | Monica Norton is the Silent Witch. | V04 exit. | Adds Ray, Yuan, Heidi; Bridget has seen her fly; MacLaggan very probably. | True. | — | 023, 027, 069, 090 |
| SW-K-0047 | Glen is Louis’s disciple and decoy. | Festival day. | Disciple: public. Decoy: Louis, Lynn, Monica. Glen does not know. | True. | — | 065, 068 |
| SW-K-0048 | Yuan’s aims. | Festival evening. | Monica, Lynn, Louis. | Stated by Yuan. | — | 090, 091 |
| SW-K-0049 | Louis’s hypothesis. | Ball night. | Louis. | Withheld. | Kept from Monica. | 120 |
| SW-K-0050 | Ike’s confidences. | — | Monica, Felix. Not Louis. | True. | — | 067 |
| SW-K-0051 | Eliane caused the accidents. | Festival. | Felix (inferred), Eliane, Monica (the attack). | True. | Public: accident. | 061, 079 |
| SW-K-0052 | Myra came. | Festival. | Myra, Highorn, Cyril; Monica unknowingly. | True. | — | 074–078 |
| SW-K-0053 | The traitor and 閣下. | Day after. | The traitor. | Reader knows the words. | Identity withheld. | 122, 123 |
| SW-K-0054 | Casey’s handkerchief. | Festival evening. | Monica, Louis. | True. | — | 097 |
| SW-K-0055 | The flower’s meaning. | Festival. | Cyril, Lana, Felix, Elliott. | Monica does not know. | — | 071, 081, 099 |
| SW-K-0056 | Monica will leave at Felix’s graduation. | — | Monica. | Her plan. | Others assume she stays. | 098, 109 |
| SW-K-0057 | Interval and dates. | Four days before the festival to the ball; prologue from Monica’s tenth year; a year with the uncle. | Reader. | Partial order. | V03 book-date tension. | 001, 004 |

Records at AFTER04:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0058 | Monica Norton is the Silent Witch. | AFTER04 exit. | As at V04; Istreia senses her power. | Unchanged. | — | 092, 095 |
| SW-K-0059 | Monica keeps Cyril’s rose as a charm. | Case I. | Monica, Nero, Lynn. | True. | Cyril does not know. | 066 |
| SW-K-0060 | The hair charm was a curse; Cecily’s and Wanda’s parts. | Case IV. | Monica, Isabelle, Ray, Cecily. | True. | School and Felix not told. | 139–141 |
| SW-K-0061 | Byron trained in the forbidden garden. | Case III. | Monica, Byron. | True. | Covered by Monica’s lie. | 116, 119 |
| SW-K-0062 | Sheila loves Byron; the blue thread. | Epilogue. | Sheila, Monica. | True. | Byron unaware. | 156 |
| SW-K-0063 | The corsage reserves a dance. | Epilogue. | Sheila, Byron. | True. | Monica does not know. | 159 |
| SW-K-0064 | Elliott’s second turning point. | Before he was ten. | Elliott. | Unknown. | Withheld from Benjamin and the reader. | 112 |
| SW-K-0065 | MacLaggan’s concern about Glen and Minerva. | Case II. | MacLaggan. | Unknown. | Interrupted. | 094 |
| SW-K-0066 | Interval and dates. | Two days after the festival to a winter holiday; retrospective scenes from about a year to about ten years earlier. | Reader. | Partial order. | Heims-Naria date conflict. | 001, 029, 124, 133 |

Records at V05:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0067 | Nero is the Worgan black dragon. | V05. | Monica, Felix, Nero. | True. | Louis and others unaware. | 106, 111 |
| SW-K-0068 | The Silent Witch belongs to Serendia. | V05. | Felix (inferred), Monica. | True. | The school unaware. | 129 |
| SW-K-0069 | Monica Norton is the Silent Witch. | V05 exit. | As before; Bartholomeus added. | True. | Felix, Glen unaware. | 063, 064 |
| SW-K-0070 | Sams was Barry Oates and is dead. | V05. | Monica, Ray, Bartholomeus. | True. | Household believes he left; Felix believes he fled. | 148, 157 |
| SW-K-0071 | Sams sold Venedict to 閣下; Arthur named. | V05. | Monica, Bartholomeus heard. | Speaker’s claim. | Ray not told of the father. | 147; S27:E000714 |
| SW-K-0072 | A great noble pressed the execution. | Seven years ago. | Hilda; now Monica. | Hilda’s account. | Name withheld. | 166, 167 |
| SW-K-0073 | Felix’s night outing and the black flame. | V05. | Felix, Monica, Nero. | True. | Household unaware. | 109 |
| SW-K-0074 | Felix has a water spirit. | V05. | Felix, Nero, Monica. | True. | Reason unknown. | 131 |
| SW-K-0075 | Hubert Dee is transferring to Serendia. | V05. | Bernie (V05); Monica, by his letter, at V06 (V06 S15:E000179–E000225). *Corrected at the V13 longitudinal reconciliation (SW-ERR-0003).* The field read "Bernie; Monica by letter." | Reported. | — | 181 |
| SW-K-0076 | Bridget’s detective watches Monica. | V05. | Bridget, Dolly. | True. | Monica unaware. | 015, 030 |
| SW-K-0077 | Interval and dates. | A week before the break to New Year’s Day; retrospects. | Reader. | Partial order. | — | 001, 123 |

Records at V06:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0078 | Monica is the Silent Witch on a mission at Serendia. | V06. | Hubert, who infers a prince is its object. | True. | Felix, Glen, Cyril unaware. | 132, 133 |
| SW-K-0079 | The Silent Witch is at Serendia. | V06. | MacLaggan, silent. | True. | — | 174 |
| SW-K-0080 | Hubert called a small figure the Silent Witch. | The duel. | Cyril heard it. | True. | No conclusion shown. | 152 |
| SW-K-0081 | Monica and Ray suspect Clockford staged the dragon. | New Year. | Raul by eavesdropping. | Suspicion. | Monica believes only she and Ray know. | 038, 060 |
| SW-K-0082 | Clockford’s offer to the Witch. | New Year. | Clockford, Monica. | True. | Felix unaware. | 061, 066 |
| SW-K-0083 | Sams worked for Clockford from about eight years ago. | V06 epilogue. | Monica, Bartholomeus. | Reported. | — | 204, 205 |
| SW-K-0084 | Felix asked Ray about control by curse. | Before New Year. | Ray, Monica. | Ray’s report. | — | 023 |
| SW-K-0085 | Emmanuel holds Galanis. | V06. | Mary, Louis, the Sages, Monica; Felix in part. | True by the secret episode. | Bartholomeus unaware. | 180, 183; S28:E000009 |
| SW-K-0086 | Cyril and Glen were taken by spirits; the school hides it. | The duel’s evening. | Teachers, Felix, Louis, Monica. | True. | Students unaware. | 168; S23:E000276 |
| SW-K-0087 | Felix ordered Hubert’s death. | The duel. | Felix, Wildianu. | True. | Everyone else. | 149 |
| SW-K-0088 | Felix is in Kellylinden. | Next dawn. | Felix, Wildianu. | True. | The Sages. | 197 |
| SW-K-0089 | Interval and dates. | Before the solstice to the morning after the duel. | Reader. | Partial order. | — | 120; S19:E000016 |

Records at V07:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0090 | Monica is a mage with an injured left hand. | V07. | Bridget. | True. | Bridget does not know she is the Witch. | 146, 152 |
| SW-K-0091 | The Silent Witch’s left hand is cursed. | V07. | Cyril, from Ray. | True. | — | 061, 062 |
| SW-K-0092 | Romaria rests in Cyril’s brooch. | V07. | Cyril, Glen, Monica, Raul, Ray. | True. | Louis and Bradford. | 127 |
| SW-K-0093 | Monica has an undisclosed helper. | V07. | Louis suspects. | True. | Monica unaware of his suspicion. | 135 |
| SW-K-0094 | Felix met Emmanuel and offered help. | V07. | Felix, Emmanuel. | True. | The Sages. | 150 |
| SW-K-0095 | Sams served at Clockford’s house. | About ten years ago to recently. | The gardener; Monica; Bridget. | Reported. | — | 197–199 |
| SW-K-0096 | A fire killed Dr Arthur and Isaac Walker. | About ten years ago. | The gardener; Monica; Bridget. | Reported. | — | 202, 204 |
| SW-K-0097 | Bridget believes Felix false. | V07. | Bridget, Monica, Nero. | Belief. | Others. | 176 |
| SW-K-0098 | Monica’s conclusion about Felix. | V07. | Monica. | Unspoken. | Bridget in part. | 211, 213 |
| SW-K-0099 | Monica addressed Yuan by a notice. | Spring. | Monica; Yuan; his master. | True. | Louis. | 219 |
| SW-K-0100 | Emmanuel possessed; the whistle destroyed. | The forest day. | The Sages present, Mary, Carla. | True. | Clockford. | 103, 110 |
| SW-K-0101 | Interval and dates. | The forest day to early spring. | Reader. | Partial order. | — | 199, 218; S28:E000313 |

Records at V08:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0102 | The present Felix is Isaac Walker. | About ten years ago onward. | Clockford, Isaac, Elliott, Monica, Nero; Bridget, Cyril, Neil, Claudia by Elliott. *Corrected at V13, 2026-12-06:* the council who read the prince's diary at V09 also know it — Lana, Albert, Robert, Glen and Eliane (V09 obs. 025); Lana's knowledge is shown again at V13 (V13 obs. 095, 141). *Corrected at V13, 2026-12-13:* Hubert works it out aloud from the diary at V09 (V09 S12:E000458–E000471), and Isabelle is in the room where everyone present is asked to read it (V09 S12:E000431, E000451–E000452). | True. | The public. | 097, 216–224 |
| SW-K-0103 | The real prince died by a fall. | About ten years ago. | The same. | True. | The public. | 143, 220 |
| SW-K-0104 | The black chalice is Rain’s design and the motive. | V08. | Monica, Porter, Isaac, Hilda. | Narrated part; motive concluded. | Louis. | 077, 078, 265 |
| SW-K-0105 | Monica’s bargain with the emperor. | V08. | Monica, Nero, the emperor, Yuan, Heidi. | True. | Everyone else. | 064 |
| SW-K-0106 | Monica is the Silent Witch. | V08. | Porter; the council, Albert and Hubert at the close. | True. | The school at large. | 084, 291 |
| SW-K-0107 | Felix planned Clockford’s death. | V08. | Isaac; Clockford by inference. | True. | Others. | 090, 191 |
| SW-K-0108 | Emmanuel was killed and the note forged. | V08. | Clockford. | True. | Louis suspects. | 191, 251 |
| SW-K-0109 | Louis means to denounce Clockford at the garden party. | V08. | Louis, Lynn. | True. | Monica. | 187, 188 |
| SW-K-0110 | The prince’s diary and its last line. | V08. | Monica; Sister Lorna. | True. | Isaac; the reader in part. | 243–247 |
| SW-K-0111 | Wildianu is in Monica’s keeping. | V08. | Monica, Nero, Wildianu. | True. | Isaac does not know it was found. | 277–282 |
| SW-K-0112 | The official story. | V08. | Public. | False within the fiction. | — | 209, 211 |
| SW-K-0113 | Interval and dates. | The assembly to about two weeks before the council. | Reader. | Partial order. | — | 008, 254; S26:E000079 |

Records at V09:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0114 | The chalice trick used Albert’s blood. | The council. | Monica, Albert, Isaac, the conspirators. | True. | The council. | 116 |
| SW-K-0115 | The king knows Isaac’s identity. | V09. | The king, Isaac, Mary. *Qualified at V13, 2026-12-13:* Mary’s words to Clockford at V08 suggest that she knew before the council (V08 S31:E000084–E000085; V09 S19:E000515–E000522); inference. | True. | Most. | 106 |
| SW-K-0116 | The prince’s death an accident, by the diary. | About ten years ago. | Isaac, Monica, the council members. *Corrected at V13, 2026-12-13:* Monica concludes it from the diary and tells Isaac, who takes it in (V09 S20:E000164, E000206–E000214). The council members read the diary; that they conclude it was an accident is not shown. | Account. | Clockford. | 122–124 |
| SW-K-0117 | Monica knows Clockford’s part. | V09. | Monica, Clockford, Mary. | True. | The public. | 099, 114 |
| SW-K-0118 | Isaac is Monica’s apprentice. | The coda. | Their friends, Cyril. | True. | The public. | 173, 183 |
| SW-K-0119 | Monica is the Silent Witch. | V09. | The school by rumour; the court. *Corrected at V13, 2026-12-13:* among the students it is more than rumour: the fact has spread, and most half believe it before the ceremony (V09 S23:E000447–E000449). | True. | — | 082 |
| SW-K-0120 | Isaac loves Monica. | V09. | Isaac. | His viewpoint. | Monica. | 128 |
| SW-K-0121 | Interval and dates. | The council to a year after graduation. | Reader. | Partial order. | — | 138, 145; S24:E000134 |

Records at EXTRA09:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0122 | Monica became a Sage at fifteen. | Before V01. | Narration. | True. | — | 047 |
| SW-K-0123 | Hilda’s collaborators plan to relax the regulation of medical magical tools. | The prologue’s winter; to move the next year. | Hilda, the man. | Plan. | Monica. | 007, 008 |
| SW-K-0124 | The fiancé of Mary’s first prophecy is Clockford. | Before the story. | Mary, Bradford. | True by the joined record. | — | 151, 152; V08 obs. 294 |
| SW-K-0125 | Monica’s back is scarred. | V01 to V03 interval. | Lana. | True. | — | 106 |
| SW-K-0126 | Cyril blocked Thornley’s embezzlement for a year. | Two years before the transfer. | Thornley. | True. | Cyril. | 100 |
| SW-K-0127 | Interval and placement. | Before the appointment’s first year to the summer after the move. | Reader. | Partial order. | — | 002, 155, 162, 172 |

Records at V10:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0128 | Forbidden-art crimes carry life imprisonment. | V10. | The Sages; the public. | True. | — | 007 |
| SW-K-0129 | The prison was breached from outside. | A month after. | Louis, Owen. | True. | The public. | 173 |
| SW-K-0130 | Adolf Farron escaped. | A month after. | Louis, Owen. | True. | — | 176 |
| SW-K-0131 | Wildianu is a spirit; his master serves Felix. | V10. | Brendan. *Qualified at V13, 2026-12-13:* the answer was prepared by Isaac, who expected Brendan to see that Wildianu is a spirit (V10 S26:E000153–E000156). | Partly true. | Hans. | 169 |
| SW-K-0132 | Monica is the Silent Witch. | V10. | Hans, Rick, Brendan, the lord. | True. | The public. | 109, 129 |
| SW-K-0133 | The prince and the Witch are lovers. | V10. | Bartholomeus. | False. | — | 044 |
| SW-K-0134 | Interval and dates. | Late summer to the festival; a month after. | Reader. | Partial order. | — | 005, 014, 016, 173 |

Records at V11:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0135 | A child gave Adolf the bell; its owner broke the prison. | Epilogue. | Owen, Louis. | Inferred. | The public. | 216, 217 |
| SW-K-0136 | Darrell heard a bell before the explosion. | V11. | Louis; then Monica. | Testimony. | The other Sages. | 162 |
| SW-K-0137 | Isaac wants to learn under the Witch. | V11. | Brendan, Isabel. | True. | — | 079, 208 |
| SW-K-0138 | The guard at the lecture is Isaac. | V11. | Isabel, Monica. | True. | Conrad. | 202, 205 |
| SW-K-0139 | Melissa’s admirer is Highorn’s heir. | V11. | — | Unknown to her. *At V13 superseded by SW-K-0178: she has learned his name and rank from Raul.* | Melissa. | 051 |
| SW-K-0140 | A Kerbeck hot spring’s mana has risen. | An earlier summer. | Vanessa, Hubert. | Reported. | — | 232 |
| SW-K-0141 | Interval and dates. | 秋中月 week four to mid-冬招月; the leave; an earlier summer. | Reader. | Partial order. | — | 026, 042, 211, 224 |

Records at V12:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0142 | The Sechen pollution came from mourning spirits after Kayan’s death. | V12. | Wildianu, Isaac, Monica. | True. | The public, to be told of a chance meeting. | 097, 114 |
| SW-K-0143 | Isaac is born under the star of loss and will lose half the world in his eyes. | V12. | Mary, Isaac. | Prophecy. | Monica. | 171, 173 |
| SW-K-0144 | Ray’s mother cursed herself, not her husband. | V12. | Mary, Adeline. | True. | Ray. | 186, 202 |
| SW-K-0145 | The road and furnace project is Isaac’s. | V12. | Isaac, the Kerbecks, Monica. | True. | The Anderson Company. | 095, 104 |
| SW-K-0146 | Carla’s absence is a family matter. | V12. | Rutherford; Louis by inference. | Partly known. | — | 182 |
| SW-K-0147 | Ancient artefacts’ nature. | V12. | Hubert. | Withheld. | Everyone else. | 108 |
| SW-K-0148 | Interval and dates. | The interlude in early summer; the secret episode in early 冬招月; the solstice holiday to the week after the New Year. | Reader. | Partial order. | — | 128, 134, 154, 212 |

Records at ANOTHER-UPPER:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0149 | Adolf started the rumour of Birdland’s successor. | Before Louis’s graduation. | Adolf; the reader. | True. | Louis, Birdland, Rosalie. | 215 |
| SW-K-0150 | Clockford means to seat Adolf and Emmanuel within ten years. | After Carla’s appointment. | The three at the inn. | Plan. | The Sages. | 215 |
| SW-K-0151 | Rutherford’s estimate of Louis and of his blindness to goodwill. | Louis’s high-2 year. | MacLaggan; Louis by eavesdropping. | Opinion. | — | 183 |
| SW-K-0152 | Birdland’s regret over his daughter. | Louis’s middle-3 festival. | Graham Sanders. | Spoken. | Rosalie. | 154 |
| SW-K-0153 | Rutherford was the Rock-Cavern Mage. | Louis’s middle-1 year. | MacLaggan, Louis. | True. | — | 105 |
| SW-K-0154 | Interval and dates. | Arrival at the end of 春起月; entry in 秋巡月; about six school years; Felix seven in Louis’s high-1; the prologue in Louis’s mid-twenties, before V01. | Reader. | Partial order. | — | 006, 036, 125, 168, 212 |

Records at ANOTHER-LOWER:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0155 | Glen sealed Rosalie's memory. | The night of the selection. | Louis, Lionel, Nate, Rosalie. *Corrected at V13, 2026-12-13:* Lynn also knows. She brings Glen to Rosalie and is present when he confesses (ANOTHER-LOWER S22:E000601–E000608). | True. | The public. | 118, 123, 162 |
| SW-K-0156 | Owen was coerced by Adolf. | The selection. | Louis, Rosalie. | True. | The Corps; cover story. | 154, 157 |
| SW-K-0157 | Birdland ordered the letters destroyed, drunk. | Years before the engagement. | Birdland, the steward. | True. | Louis, Rosalie. | 060 |
| SW-K-0158 | Vivian asked Rutherford to take Louis. | Thirteen years earlier. | Vivian, Rutherford; the reader. Louis is not shown to learn it: Rutherford tells him only that the village is gone (ANOTHER-LOWER S24:E000164). *Corrected at the V13 longitudinal reconciliation, 2026-12-06 (SW-ERR-0009):* the field read "Rutherford; Louis, by report", which promoted reader knowledge to Louis. | True. | The epilogue's flashback, agreed without the boy's knowledge (ANOTHER-LOWER S24:E000199). | 170 |
| SW-K-0159 | Clockford crushed Louis's earlier candidacy. | The previous selection. | Felix, Elliott; Rutherford by inference. | True by report. | Louis, until told. | 036, 067 |
| SW-K-0160 | Interval and dates. | The Nadin flood a little over three years after graduation; the soirée in mid-冬招月; the selection in mid-冬中月 about three years after the soirée; the wedding half a year later. Corrected 2026-10-14 from "the next year" (ANOTHER-LOWER reading, Corrections, 1.1). | Reader. | Partial order. | — | 013, 058, 165; S16:E000426 |

Records at V13:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0161 | Monica loves Cyril. | V13 chapter ten and interlude. | Monica, Clifford and Lana: know; Claudia: told; Melissa: knows she loves someone; Isaac: believes he read it at the party; Cyril: ignorant. | Narrated in her focalization (S23:E000400). | Clifford's diagnosis; Monica conceals it from Cyril. | 085, 244, 245, 263, 290, 359 |
| SW-K-0162 | Cyril's match is broken off. | V13 chapters ten and twelve; secret episode. | Monica: believes it, and that he is free; Lana: reported it; Claudia: on hold, close to broken. | Not narrated. | Rumour; Claudia's report. Reconciled: Lana heard it at the venue and broke her own rumour rule (242); Monica never learns Claudia's correction. | 040, 242, 290, 363 |
| SW-K-0163 | Cyril was under a disinhibiting drug when he embraced Monica. | V13 chapter thirteen. | Raul: knows; Monica: told, and attributes the embrace to it; Cyril: ignorant. | True of the drug; the narration certifies his words as sincere. | — | 321, 338–340 |
| SW-K-0164 | Karina lives and is Bartholomeus's sister. | V13 prologue and chapter eight. | Karina, Monica, Bernie: know; Bartholomeus: believes her dead. *Corrected at V13, 2026-12-13:* Bernie knows that Karina has an elder brother whom she is not ready to face (V13 S20:E000839–E000845, E000901–E000907). That the brother is Bartholomeus is not shown to be known to him. | True (card states the kinship). | Karina's request for silence. | 109, 176, 181–184, 189 |
| SW-K-0165 | What Isaac will lose is Monica. | V13 interlude. | Isaac: his interpretation. | Unconfirmed. | Withheld from everyone; Nero recruited without explanation. Reconciled: to Monica the trip is presented as hosting Nero as a guest (386). *Corrected at V13, 2026-12-13:* “recruited without explanation” is withdrawn. Nero asks for the details before he agrees (V13 S23:E000603); what he is told is not shown. | 267, 268 386 |
| SW-K-0166 | The anonymous armed-coat order was Isaac's. | V13 chapter ten; character list. | Card; Lana by implication; Clifford: ignorant of the client. Reconciled: that Lana knows the client is inference from her scolding (229). | Stated by the card only. | — | 229, 368 |
| SW-K-0167 | Ria's wish is eternal winter (strong inference from Veronica's reply); Veronica has a different aim. | V13 chapter thirteen. | Ria, Veronica, reader; Monica and Bartholomeus heard only the girl's warning. | Strong inference: Veronica says Ria's wish suits her too, but that she has something more important than eternal winter (S26:E000558). | — | 120, 328 |
| SW-K-0168 | Sloth freed Lude and caused the prison explosion. | V13 chapter thirteen. | Lude: asserts it, drugged; Veronica: hears it. | Report, not narrated. | — | 326 |
| SW-K-0169 | Samuel Sloth harbours Lude Klasen. | V13 chapter twelve. | The Randall knights; reader. | Stated by the knights. | — | 316 |
| SW-K-0170 | Veronica is an ice upper spirit contracted to Sloth. | V13 epilogue. | Sloth: declares it; Melissa and Monica: learn it; reader. | True. | Prop pistols concealed it. | 351, 352 |
| SW-K-0171 | Theodore's box is sealed by two or three makers and something inside speaks. | V13 chapter twelve. | Sloth: knows the seal; he half-hears an earlier fragment of the voice; no one hears its full words. | True of the seal (Sloth's judgment); the voice is narrated. | Contents and makers withheld. | 298, 300 |
| SW-K-0172 | Monica is the Silent Witch. | V13 throughout. | Melissa: learns at the end; Clifford, the Randall knights and Michel: ignorant; Viscount Tyler: told publicly. Reconciled: Karina learns it from the staff (384); Viscount Tyler guesses it and Monica confirms (234); her stammered name kept it from Melissa (378). *Corrected at V13, 2026-12-13:* “the staff” is Monica’s own mage’s staff: Karina guesses from its length (V13 S20:E000545–E000547). | True. | — | 234, 239, 280, 354–356 378, 384 |
| SW-K-0173 | Interval and dates. | Prologue, interval to the main action not given; mid 冬中月 to the first week of 春起月; the secret episode after the exhibition, during chapters eleven to thirteen; the V01 mission about two and a half years before; the Sage selection about four years before. | Reader. | Partial order. | — | 007, 019, 028, 276, 317, 354; S29:E000071–S29:E000073 |
| SW-K-0174 | Claudia knows Monica's circumstances and is discreet. | Secret episode. | Lana; reader. | Narrated. | — | 360 |
| SW-K-0175 | Nero is the black dragon. | V13 throughout. | In Southerndoor only Monica and Isaac; Lana thinks the cat a cat and "Bartholomew Alexander" a man; Cyril thinks the cat dislikes him. | True. | — | 047, 082, 246 |
| SW-K-0176 | Monica's apprentice is the second prince. | V13 chapters seven and ten. | Lana: knows Isaac's circumstances; Bernie, Clifford and Anthony: ignorant. | True. | — Reconciled: Lana knew from V09 (V09 obs. 025); the SW-K-0102 roster omits her; correction proposed (reading §9.6). | 095, 127, 141, 158, 232 |
| SW-K-0177 | Isaac's model of Monica: she looked like a girl in love; has she become aware? | V13 chapter four; interlude. | Isaac: inference, never confirmed to him; he does not know Clifford named it. | Inference. | — | 085, 266 |
| SW-K-0178 | Melissa, taken with Cyril since V11 (V11 obs. 051), now knows his name, adoption and heirship, and means to be introduced through Monica's "master". | V13 chapters eleven and twelve. | Melissa only; her state changes from "unknown to her" (SW-K-0139) to known. | True. | Learned from Raul (S24:E000600). Supersedes SW-K-0139's "Unknown to her" as of V13. Withheld from Monica and Cyril. | 381, 382 |
| SW-K-0179 | Cyril believes Monica entered the pleasure house of her own accord and has a worry she will not tell; he took her cut-off congratulation for a request for advice. | V13 chapters ten to thirteen. | Cyril: belief. | Partly false: Melissa dragged her there, and she meant to congratulate him. | — | 248, 314, 333 |
| SW-K-0180 | "Bartholomew Alexander", whom Lana met and wants as a model, is Nero in human form; the meeting was during Monica's stay at "the chilly one's". | V12 secret episode; V13 chapters three, four and eight. | Monica, Isaac; Bartholomeus knows the human form only. | True; "chilly one" as Cyril is inference. *Qualified at V13, 2026-12-13:* earlier volumes fix the nickname on Cyril; only its use in the V12 and V13 passages is inference. | Lana does not know he is Nero or a dragon. | 082, 089, 190 |
| SW-K-0181 | Karina made the robe's gold appliqué, and has left Amberd for other work. | V13 chapters eight and ten. | Monica, Bernie, Karina. | True; the purpose of the other work is withheld. | Concealed from Bartholomeus and Lana by Monica. | 178, 218, 233 |
| SW-K-0182 | The blockade was the guild director's alone; Warren had no part. | V13 chapter ten. | The director, Clifford; narration. | True. | Warren and Lana not shown knowing. | 227, 228 |
| SW-K-0183 | Anthony and Theodor are Randall knights hunting Samuel Sloth and Lude Klasen; a brother has infiltrated Sloth's shop. | From V13 chapter two. | The knights; reader. | True. | Monica, Lana and Clifford take them for foreign travellers; the knights do not know Monica is the Silent Witch. | 054, 278, 316 |
| SW-K-0184 | Bernie still owes Monica an apology and cannot decide how to make it. | V13 chapter eight. | Bernie; narration. | True. | Monica. | 186 |
| SW-K-0185 | Lana and Isaac know Monica's likes better than she does. | V13 chapters two and four. | Lana, Isaac. | True. | Monica, until told. | 056, 057, 096 |

Records at the V13 longitudinal reconciliation, 2026-12-06:

| ID | Proposition | Anchors | Knower: status | Truth assessment | Change source; withheld information | Obs. |
|---|---|---|---|---|---|---|
| SW-K-0186 | Monica cried alone in a corridor at Mary's party before Raul found her. | V12 chapter (Mary's party); told at V13 chapter ten. | Monica: knows, and believes Raul did not notice (her impression at V12 S24:E000350); Raul: saw it and said nothing then, and tells Cyril at V13; Cyril: told; Monica: does not know Raul told him. *Corrected at V13, 2026-12-13:* Monica learns from Cyril that Raul said she was troubled (V13 S26:E000673). She is not shown learning that Raul saw her cry or told Cyril so. | True: the crying is narrated at V12 (S24:E000320–E000336); that Raul saw it is REVEALED_NOT_NEW at V13. | V13 S22:E001430–E001436. Raul's report is the occasion of Cyril's planned visit (V13 obs. 248, 251). | V13 obs. 248; V12 obs. 161 |
| SW-K-0187 | Karina's workshop head had her make the forgeries, sold them and let her alone be blamed; he is the head Bartholomeus accused of using her and struck. | Before V03 (arrest); V07 (Bartholomeus's account); V13 prologue (narration). | Bartholomeus: believes it; accused the head at V07 (S13:E000085) and says so at V13 (S17:E000227, E000259); does not know that Karina lives (SW-K-0164); Karina: knows she was used and feels no anger at the head (V13 obs. 008); the reader. | The first clause is true by V13 narration (S11:E000105); that the head is the one Bartholomeus accused and struck, and is sw.dahmisch, is a strong inference from matching descriptions (V07 S13:E000060–E000090; V13 S11:E000043; V13 S17:E000227, E000259). | V07 S13:E000084–E000090; V03 S26:E000496; V13 S17:E000227, E000259. Reading erratum SW-ERR-0012. | V07 obs. 010; V03 obs. 124; V13 obs. 007, 008, 109 |

## 4. Institutions, world and magic — SW-W

Owns cumulative operational world/institution claims and their exceptions.

Fields: domain; stated rule/doctrine; asserting source position; demonstrated operation; conditions/costs/resources; exception/failure; enforcement versus nominal rule; role/political/material constraint; mathematical or magical reasoning basis; current formulation; competing causal model; linked chronology/claim IDs.

Character explanation, institutional belief, observed mechanism and universal law remain distinguishable. A single successful demonstration does not prove an unlimited rule.

Records at V01:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0001 | Chanting | Humans must chant to shape magical power; formulas are woven by chant. | Narrator rule | Every human caster except Monica chants. | — | S15:E000357–E000358 |
| SW-W-0002 | Shortened chant | Shortened chanting halves the time but still takes seconds. | Narrator | Cyril, S17:E000447–E000448. | — | S15:E000362; S15:E000370 |
| SW-W-0003 | Chantless casting | Monica alone in the world; about eight in ten formulas; one reason she was chosen. | Narrator | Repeated throughout. | Which formulas resist is unstated. | S15:E000363–E000371 |
| SW-W-0004 | Spirits | Spirits need neither chant nor formula; have far more power; upper spirits contracted by about ten mages nationally. | Narrator | Lynn’s barrier and flight; Felix’s lizard. | — | S15:E000358; S15:E000432; S16:E000043 |
| SW-W-0005 | Spirit kinds | Lynn is wind and excels at flight; Wildianu is water and excels at illusion, weak at sensing. | Narrator | Transport; failed spying on Nero. | — | S23:E000197; S24:E000231 |
| SW-W-0006 | Spirit-king summoning | Few in the kingdom can summon a spirit king; Sheffield is the wind spirit king. | Narrator in Isabelle’s view | Prologue wyverns. | — | S12:E000008–E000009 |
| SW-W-0007 | Elements | People have an innate favoured element; many mages use only that one. | Nero’s judgment | Cyril ice-only per Nero; Monica multi-element. | Nero’s claim, not narrator law. | S24:E000027–E000028 |
| SW-W-0008 | Flight | Requires fine control and physical ability; upper-mage level; drains in about half an hour. | Narrator; Nero | Monica cannot fly. | — | S16:E000041; S23:E000194–E000195; S24:E000023–E000025 |
| SW-W-0009 | Mana in the body | Limited capacity; magic-made water carries power; excess causes poisoning; Sages tolerate more; casting consumes energy and mages favour sweets. | Narrator | Monica drinks a little magic water; flags after heavy casting. | — | S19:E000053–E000058; S25:E000049 |
| SW-W-0010 | Over-absorption | Absorption continues past capacity; must vent; five severity grades; early poisoning brings elation, later hallucination; treat by exhausting power; can be cultivated for faster recovery. | Narrator and Monica | Cyril’s crisis and treatment. | — | S23:E000262–E000269; S23:E000395; S23:E000677–E000678; S23:E000745–E000749 |
| SW-W-0011 | Magic tools | Treated gems carry formulas; usable by non-mages; very expensive; a protective formula normally guards the working formula; without it strong attack can cause misfire. | Narrator and Monica | Louis’s brooch; Cyril’s brooch reversed. | — | S15:E000501–E000506; S23:E000696–E000699 |
| SW-W-0012 | Enchantment | Imbuing objects is enchantment; Monica can rewrite a simple tool though not trained in it. | Narrator | Brooch repair. | — | S23:E000724–E000732 |
| SW-W-0013 | Spell interference | Interfering with another’s formula requires far superior skill and is wildly improper. | Narrator | Monica unpicks and reweaves Thornley’s spell. | — | S24:E000460–E000467 |
| SW-W-0014 | Mind interference | Restricted art; permitted for interrogating grave criminals or national emergency with authorization of the mages’ guild or the Seven Sages; side effects memory loss, derangement, unconsciousness; misuse costs the licence; completed form is butterfly-shaped. | Monica; narrator; old grimoires reported | Aaron, Selma, Cyril; Monica’s butterflies. | Whether a Sage may self-authorize is unresolved. | S17:E000562–E000571; S24:E000267–E000268; S24:E000495; S24:E000610 |
| SW-W-0015 | Sight magic | Far-sight and night-sight are not see-through and need line of sight. | Narrator | Night sighting from the attic. | — | S18:E000731 |
| SW-W-0016 | Seven Sages | Apex mages; staff as tall as the bearer; count-equivalent magic-count title; royal advisers; socially prominent. | Narrator; characters | — | — | S12:E000041–E000042; S16:E000221; S25:E000216 |
| SW-W-0017 | Sage selection | Two years ago one vacancy became two through a further illness; interview and attack-only duel; examiners named no ranking. | Monica; Louis | — | Examiners’ view unstated. | S15:E000835; S27:E000204–E000212 |
| SW-W-0018 | Named Sages | Barrier, Silent, Star-reading, Thorn, Cannon, Jewel; the Jewel Mage is a second-prince partisan whom Louis despises. | Characters | — | Seventh unnamed. | S25:E000218; S23:E000713–E000716 |
| SW-W-0019 | Mage institutions | Minerva trains mages; a mages’ guild licenses and disciplines; the magic corps employs upper mages; magic was once a noble monopoly. | Narrator | Thornley handed to the guild. | — | S15:E000159–E000164; S17:E000030–E000032; S27:E000053 |
| SW-W-0020 | Peerage | Duke, marquis, count, viscount, baron; lesser gentry below; dukes are royal kin; titles above count used as styles. | Louis | — | — | S16:E000177; S16:E000206 |
| SW-W-0021 | Succession | Three princes by different mothers; no heir named; second prince’s faction strongest with the duke’s backing. | Monica’s hearsay; Caroline’s belief | — | Character beliefs only. | S15:E000447–E000458; S21:E000403–E000412 |
| SW-W-0022 | Serendia Academy | Royal elite school under the duke; three great schools; donations buy privileges; council appointed by its president and bought through the duke; ledgers mismanaged for decades; dining tasted for poison. | Narrator; characters | Attic, appointments, ledgers. | — | S17:E000017–E000046; S17:E000110; S18:E000246; S24:E000328 |
| SW-W-0023 | Rank as truth | In the school’s practice a higher-ranked accuser decides truth; Cyril’s inquiry is a counterexample. | Monica’s knowledge; Cyril’s act | Staircase case. | Scope of the counterexample. | S20:E000423; S22:E000902 |
| SW-W-0024 | Dragons | Calamities; colour-named kinds superior and black worst; weak points between the eyes and in the eyes; wyverns flock around a greater dragon; Kerbeck guards the east. | Isabelle’s knowledge; Annie; narrator | Prologue. | — | S10:E000015–E000037; S10:E000097–E000156; S15:E000193–E000196 |

Records at V02:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0025 | Measuring power | Crystal scale to 250; bands 1–49, 50–99, 100–129, 130+; 200+ rare; Sages 150+ measured yearly; peaks late teens; colour shows element. | Narrator, MacLaggan | Glen breaks it past 250; Monica last 202. | Fewer than a handful exceed 250; two Sages. | S14:E000235; S14:E000271–E000282; S14:E000331–E000333 |
| SW-W-0026 | Three talents | Quantity of power, understanding of formulas, control of power. | MacLaggan | Glen: control without precision. | — | S14:E000233–E000265 |
| SW-W-0027 | Chantless casting, public account | Instant derivation of the optimal formula. | Plate, MacLaggan, Felix | — | Narrative cause differs, SW-C-0001. | S12:E000004; S14:E000240; S20:E000621–E000626 |
| SW-W-0028 | Ritual chant | Summoning a higher being needs a chant of respect that cannot be omitted. | Narrator | Monica speaks it. | — | S23:E000538–E000545 |
| SW-W-0029 | Remote casting; two spells | Remote origin at a cost in precision; holding two spells is very hard. | Narrator, Monica | Monica does both. | — | S11:E000403; S11:E000503–E000505 |
| SW-W-0030 | Body magic | All magic on human bodies forbidden in Ridill, including healing; stricter than mind interference. | Monica, narrator | — | The Empire allows limited medical magic. | S16:E000324–E000347 |
| SW-W-0031 | The Empire | Largest continental state, east; young emperor; reforms; mages emigrating; merchants waiting. | Narrator, Lana, Neil | — | — | S16:E000339–E000347; S17:E000508–E000512 |
| SW-W-0032 | Randall | Small kingdom between Ridill and the Empire; first prince’s mother’s home; chocolate technology; secret aid to Bright. | Felix, Casey | — | Cross-border aid violates interstate rules. | S21:E000440–E000446; S23:E000170–E000171 |
| SW-W-0033 | Succession and factions | Three princes, three mothers; Lionel said indifferent; Felix’s mother the late second queen; duke wants Eliane for Felix; central versus regional nobles. | Felix, Louis, Elliott, Mary, Monica | — | All reports; king and duke off stage. | S17:E000516; S21:E000443; S23:E000073; S26:E000235; S28:E000232 |
| SW-W-0034 | The east and dragons | Front line; private armies; central fear of revolt; dragon knights slow to poor counties; Kerbeck strongest, neutral. | Cyril, Isabelle, Casey | Kreme earth dragon; Bright’s losses. | — | S20:E000242–E000300; S23:E000156–E000175 |
| SW-W-0035 | Seven Sages | Jade Room for king and Sages; issued robes; Thorn Witch male, of the oldest house, plant enchantment; Star-reading Witch Mary Harvey; Cannon Mage named. | Narrator, Monica, Felix | Rose trap. | — | S18:E000085; S23:E000480–E000487; S28:E000117; S28:E000214–E000224 |
| SW-W-0036 | Academy barrier and security | Louis’s dormant barrier with detection; node in the old-garden fountain; Thorn Witch’s rewrite trap; crest and permit checks; blades banned. | Monica, Lynn, Elliott | Monica rewrites it. | Inside threats not covered. | S17:E000735–E000751; S22:E000284; S23:E000431–E000486 |
| SW-W-0037 | 螺炎 | Fixed brooch-sized assassination device; absorbs ambient power; screw-shaped fire piercing most barriers; short range; stoppable only by its user. | Monica | Smothered without oxygen. | — | S23:E000190–E000211; S25:E000086–E000099 |
| SW-W-0038 | Mind interference in interrogation | Permitted for grave criminals; may leave subjects permanently unconscious. | Louis, narrator | Withdrawn for Casey. | — | S26:E000167–E000171 |
| SW-W-0039 | Academy life | Electives two of twenty-plus; dance and tea classes; cafeteria service billed to fees; fire needs application; festival play of the founding king and seven spirit kings. | Narrator, characters | — | — | S13:E000107; S16:E000056; S17:E000595–E000602; S22:E000029–E000031; S22:E000193–E000202 |
| SW-W-0040 | Reference paratext kept apart | Card statements absent from the narrative. | Character cards | — | Not narrative evidence. | S30:E000004–S33:E000004 |

Records at V03:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0041 | Minerva | Gideon Rutherford’s laboratory produces Sages; MacLaggan taught practical magic; the journal 『ミネルヴァの泉』 appears twice a year, mostly magic research. | Bernie, Monica, narrator | — | — | S11:E000457–E000459; S23:E000151–E000153 |
| SW-W-0042 | Inter-school chess | Serendia, the temple-affiliated academy and Minerva, three a side; Serendia won last year. | Narrator, Redding | Tournament. | — | S15:E000587; S15:E000681 |
| SW-W-0043 | Magic battle | Duel in a barrier that converts damage to mana drain; physical attacks nullified after a past abuse. | Felix | Cyril’s duel. | Past student unnamed. | S13:E000558–E000577 |
| SW-W-0044 | Body magic | Forbidden worldwide except the Empire, Schwargald; dragonization grants scales, strength and speed with a weak brow; face alteration unstable after it. | Bernie, Louis, Yuan | Impostor. | — | S17:E000370–E000409; S26:E000574; S28:E000138–E000147 |
| SW-W-0045 | Seven Sages | Roster complete: Silent, Barrier, Star-reading (eldest), Jewel (Emmanuel Darwin), Thorn (Raul), Cannon (Bradford), Abyss Curse (Ray). | Mary, Felix | — | Revises SW-W-0018’s unnamed seventh. | S19:E000131; S21:E000450 |
| SW-W-0046 | Ancient tools | From an age of magic as mystery; unanalysable; wilful; irreparable; mostly national treasures. 〈星紡ぎのミラ〉 draws land mana, converts it to attack, manipulates low-resistance holders, kills male owners; sealed by a first-class barrier. | Louis, Mary, narrator | The theft and flight. | Sages resist its control. | S19:E000396–E000432; S20:E000026–E000037; S25:E000403 |
| SW-W-0047 | Magic offering | Mana release returns gathered land mana to the sky; excess mana draws spirits and dragons and harms people. | Mary, narrator | Offering seen. | — | S19:E000171–E000180; S23:E000448–E000452 |
| SW-W-0048 | Bell-ringing festival | Harvest thanks to the earth spirit king turned mourning for the dead loosed by the truant gatekeeper; animal costumes; bells; split pastry. | Isabelle, narrator | Coalrapton. | — | S18:E000438–E000475; S22:E000030; S23:E000459 |
| SW-W-0049 | Detection and flight | Detection is a speciality whose reading takes experience; flight is mana-hungry; flying limits Monica to one further spell. | Narrator | Monica. | — | S21:E000687–E000703; S22:E000487; S22:E000586 |
| SW-W-0050 | Mind interference | Quasi-forbidden, permitted only in specified situations; effective on a tool with a human will. | Narrator, Lynn | Dream on the tool. | Mary’s tolerance asserted by Lynn. | S22:E000579–E000583; S22:E000625–E000627 |
| SW-W-0051 | Spirit contract | Requires the contractor’s innate element to match the spirit’s. | The page in Felix’s dream | — | Dream source. | S25:E000247 |
| SW-W-0052 | Randall and the Empire | The 螺炎’s ruby came from the imperial Glocken mine, rarely exported; Louis fears an Empire–Randall alliance and war. | Louis | — | Hypothesis. | S28:E000112–E000154 |
| SW-W-0053 | Coalrapton night town | Brothels and stalls; nobles meet there; Porter’s shop of academic and rare books. | Narrator | Festival night. | — | S21:E000115–E000197; S23:E000106–E000121; S23:E000280 |
| SW-W-0054 | Convent refuge | Richerwood, in the northern mountains, shelters women with circumstances. | Narrator | Casey. | — | S28:E000024–E000025 |

Records at V04:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0055 | Curse-casting | Only the Albright house; distinct from magic; inherited curses; absorption of curse tools; pain-reproducing curses magic cannot undo. | Narrator, Ray | Ray’s acts. | Traitor outside. | S14:E000394–E000407; S16:E000828–E000860; S23:E000336–E000337 |
| SW-W-0056 | Curse tools | Made to make someone suffer; 〈真紅の憤怒〉 steals composure; fragments persist briefly. | Narrator | Eliane. | — | S14:E000504–E000572; S18:E000639 |
| SW-W-0057 | Royal balance | The crown retained the Rosebarg magic house and the Albright curse house to balance regional nobles and the guild. | Conrad | — | — | S13:E000371 |
| SW-W-0058 | Medical magic | The mages’ guild seeks legalization; mediators judge it premature. | Baron Maywood, Highorn | — | — | S13:E000654–E000674 |
| SW-W-0059 | Imperial body magic | Research legalized about a year ago; Yuan’s skill implies longer work; dragon forms weak to cold. | Monica | Yuan. | State or private, unknown. | S20:E000351–E000353; S22:E000052–E000053 |
| SW-W-0060 | Spell absorption | A matching mana sequence absorbs a cast spell; Kalgodias sequence of the Duran faction. | Monica | Web. | — | S20:E000477–E000479 |
| SW-W-0061 | Festival institutions | Diplomacy; play; flowers as dance reservations in the giver’s colours; ball by the duke’s invitation. | Characters, narrator | — | — | S13:E001040–E001042; S15:E000030–E000032; S28:E000017 |
| SW-W-0062 | Founding myth | Ralph and Amelia; seven tribes; the dark dragon; Ralph’s constellation made by the dark spirit king. | Narrator, Felix | — | — | S17:E000192; S26:E000322 |
| SW-W-0063 | Houses | Maywood mediators; Ashley 〈識者の家系〉; magic-talented adopted heirs once common. | Felix, Claudia, Benjamin | — | — | S13:E000541–E000547; S19:E000085–E000086 |
| SW-W-0064 | Royal Magic Research Institute | Employer of Hilda. | Narrator | — | — | S11:E000184 |
| SW-W-0065 | Magic ice | Mana-bearing, inedible, usable for chilling. | Narrator | Monica. | — | S25:E000051–E000052 |
| SW-W-0066 | Spirit contracts | Contractor and spirit sense a call at a distance. | Narrator | Lynn. | — | S14:E000189–E000193 |

Records at AFTER04:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0067 | Grimoires | Magic tools read aloud; sealed when unused; torn pages risk runaway. | Narrator | Sealing work; torn page sealed by MacLaggan. | Older tools largely replaced. | S12:E000255–E000269; S24:E000155–E000160 |
| SW-W-0068 | Rosebarg house | First Thorn Witch’s plant grimoire; the Rosebarg head always a Sage; fifth Thorn Witch now. | Narrator | Vine pit. | — | S12:E000670–E000691 |
| SW-W-0069 | Curses and charms | Dream-intrusion curse with one’s own hair; needs mana paper and training; a curse ritual involving royalty is capital. | Ray; Monica | Case IV. | Charm inverted onto the user. | S24:E000887–E000914 |
| SW-W-0070 | Spirits | Three ranks; mid-level spirits animal-formed and limited away from contractors; eye colour fixed; drawn to mana masses and high-mana land. | Narrator; Istreia | Bait with a heating tool. | — | S18:E000972–E000974; S18:E001075; S18:E001166–E001175 |
| SW-W-0071 | School and tools | Heating tool from Amberd; upper-floor water; magic-battle barrier needs land, tools and two mages. | Narrator | Case II. | Rare; costly. | S18:E000041–E000049; S18:E000421–E000424 |
| SW-W-0072 | Shelgria | Calendar month named for an ice spirit; season’s cards to family and lovers. | Narrator | Cards bought and sent. | — | S21:E000501–E000511 |
| SW-W-0073 | Charms in fashion | Dew; blue ink; hair under the pillow; popular astrology by Mary Harvey. | Louis; students | Cases I, III, IV. | Mood, by Louis’s account. | S12:E000424–E000437; S21:E000164–E000176 |
| SW-W-0074 | High-mana land | Old dormitory abandoned; mana poisoning; faster recovery tempts trainees. | Narrator; Monica | Byron’s training. | — | S15:E000589–E000598; S21:E001163–E001175 |

Records at V05:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0075 | Dragons | Ranks; upper dragons speak the spirits’ tongue; cursed dragons the worst disaster; adult dragons resist human curses. | Narrator; Nero; Ray | Leinbourg. | Willing acceptance without precedent. | S17:E000183–E000231; S24:E000472–E000489 |
| SW-W-0076 | Black dragon and black flame | Black flame burns curses and barriers; forbidden with necromancy and weather control; only in true form. | Narrator; Nero | Image-set prose. | — | S25:E000306–E000325 |
| SW-W-0077 | Curse-craft | Leaves residue; ages its user; Albright monopoly. | Ray | Sams. | — | S24:E000214–E000231; S26:E000389–E000397 |
| SW-W-0078 | Spirit contracts and affinity | Rare upper-spirit contracts; affinity inherited and fixed; middle names honour spirit kings. | Monica | Felix’s spirit. | Felix’s case unexplained. | S25:E000494–E000514 |
| SW-W-0079 | Mana | Typical about 100; Sage 150; Monica just over 200; four above 250. | Narrator; Ray | Glen. | Unofficial record. | S24:E000285–E000294 |
| SW-W-0080 | Court and Sages | New Year week; magic offerings; factions court neutral Sages; a Sage’s magic-count rank. | Narrator | Prologue; epilogue. | — | S11:E000011–E000077; S27:E000624; S28:E000018–E000024 |
| SW-W-0081 | Politics | Falfolia’s lines; the garrison; the king ill; factions realigned. | Felix | Talks. | Felix’s inferences. | S17:E000013–E000065; S27:E000254–E000260 |
| SW-W-0082 | Seasonal customs | Solstice wreaths; the Ortelia chime; ten-day solstice break. | Narrator | Market; offering. | — | S13:E000018–E000061; S13:E000356–E000375 |

Records at V06:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0083 | The Seven Sages | Seniority; factions; a rank like high nobility; the assembly’s ambitions; a proposed head of Sages. | Narrator; Louis; Clockford | Offering; banquet. | — | S13:E000051; S13:E000088; S14:E000377; S14:E000613; S23:E000040 |
| SW-W-0084 | The royal family | Ambrose; Wilma; Phyllis; Irene dead; Lionel; Albert. | Narrator | Ceremony. | — | S14:E000011–E000043 |
| SW-W-0085 | Ancient tools | Six held; one with Mary; Galanis lost; speaking; brings war. | Louis | Kellylinden. | — | S24:E000084–E000088; S24:E000149–E000153 |
| SW-W-0086 | Spirits | Dense land or contract; decline; offerings; eye colour; a forgotten name. | Narrator; spirits | Cave; forest. | — | S25:E000271–E000273; S25:E000318; S23:E000428; S24:E000334; S24:E000432 |
| SW-W-0087 | Magic battle and casting | Barrier rules; tools allowed; two spells; short chant; homing; remote casting; Magic Corps criteria. | Narrator | Duel. | Carla holds more than two. | S19:E000277–E000278; S20:E000188; S17:E000071–E000074; S19:E000478; S28:E000113 |
| SW-W-0088 | Magic tools | Enchantment limits; spirit-powered armour; ring tools; signed work. | Narrator; Bartholomeus | Forest; duel. | — | S23:E000485; S25:E000096–E000105; S20:E000297 |
| SW-W-0089 | Old houses | Roseburg plant magic and legend; Albright ethics. | Narrator; Ray | Garden; forest. | — | S13:E000406; S13:E000876–E000877; S14:E000122 |
| SW-W-0090 | Mana-dense lands | Off-limits; harmful; surveyed by a learned society. | Louis; Carla | Kellylinden. | — | S23:E000327–E000330; S22:E000252 |
| SW-W-0091 | Politics and trade | The young emperor’s tariffs; Southerndoor; garrison disputes. | Lana; Claudia; Eliane | School. | — | S18:E000122–E000128; S16:E000334 |

Records at V07:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0092 | Ancient tools | Galanis’s wars; possession; Bern’s Mirror; Mira’s drawing and spreading of mana. | Louis; narrator | Forest. | — | obs. 071, 073, 074, 109 |
| SW-W-0093 | Reflection barriers | Five grades; humans reach the second; a first-class tool. | Narrator | Forest. | — | obs. 085, 090 |
| SW-W-0094 | Spirits | Offerings; forgetting; sensing by the mana-rich; spirit-god faith; contracts. | Sezdio; Ray; narrator | Forest. | — | obs. 041, 044, 046, 070 |
| SW-W-0095 | The Roseburgs | Rose fortress; cruel persona; grandmothers rule; a feared sister. | Narrator | Forest; Clockford’s house. | — | obs. 023, 036, 037, 209 |
| SW-W-0096 | Casting | Fixed and temporary seals; formula splitting; spirit-king power. | Narrator | Forest. | — | obs. 016, 053, 094 |
| SW-W-0097 | The Empire | The war fifty years ago; body manipulation legal recently; Yuan’s master. | Narrator | — | — | obs. 073, 192, 221 |
| SW-W-0098 | Clockford’s household | Gardener; the fire; Marcy; the collection; Sages for display. | Gardener; narrator | Clockford’s house. | — | obs. 202, 203, 208 |
| SW-W-0099 | Calendar | Widdle; Sheffield’s holiday and a week’s closure. | Narrator | School. | — | S28:E000364; S25:E000210–E000211 |

Records at V08:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0100 | Body manipulation | Once on another; mana poisoning; banned in the Empire until the present emperor; scars made and erased. | Yuan; narrator | — | — | obs. 038, 045, 150, 152 |
| SW-W-0101 | Potions law | Temporary and fixed infusion; Ridill’s limit; the Roseburg exception; church enmity. | Narrator | — | — | obs. 021–023 |
| SW-W-0102 | The Empire | A young emperor; coups; spirits in his service; southern peoples subdued. | The emperor | — | — | obs. 053, 054, 065 |
| SW-W-0103 | War and mages | Mages as weapons; mana pollution; the war about fifty years ago and the old duke’s peace. | The emperor; narrator | — | — | obs. 058, 294 |
| SW-W-0104 | Upper-spirit contracts | About 150 mana; the stone; affinity bars contract; a spirit immobile without mana. | Narrator | — | — | obs. 130, 164, 262, 279 |
| SW-W-0105 | Succession and factions | Albert as reserve; Phyllis; covetous nobles; the Supreme Council. | Narrator | — | — | obs. 093, 207, 254, 284 |
| SW-W-0106 | Heredity and the chalice | Affinity inherited; the tool reads hereditary information from mana in blood. | Monica; narrator | — | — | obs. 077, 266 |
| SW-W-0107 | The prison tower | Royal and noble prisoners; anti-magic bracelet; spirit-repelling barrier. | Narrator | Castle | — | obs. 256, 263 |

Records at V09:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0108 | The black chalice | A real tool proving kinship by colour; under analysis. | Narrator | — | — | obs. 030–033, 088, 131 |
| SW-W-0109 | Magic-battle rules | Mana drain; barrier strikes, trips and chokes pass; two keepers. | Narrator | — | — | obs. 036, 050, 060, 065 |
| SW-W-0110 | Louis’s techniques | The Mirror Prison; barrier fighting. | Narrator | — | — | obs. 059, 063 |
| SW-W-0111 | Curse and plant magic | Insect-attracting curses; mana-drinking flowers. | Narrator | — | — | obs. 071 |
| SW-W-0112 | The Supreme Council | King, nobles, Sages; verdict by royal word. | Narrator | Castle | — | obs. 073–098 |
| SW-W-0113 | Succession | Renunciation; Lionel to be named; Clockford to withdraw. | Narrator | — | — | obs. 112, 132 |
| SW-W-0114 | Southerndoor and trade | Port; Alpatra; the Flax Company; mana-infused cloth. | Narrator | Southerndoor | — | obs. 151, 161 |
| SW-W-0115 | The Sages | A seat unfilled; Raul’s planned study abroad. | Narrator | — | — | obs. 135, 136, 178 |

Records at EXTRA09:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0116 | Contract stones | A spirit may sleep in its stone after its master’s death and weakens without a contract. *Corrected at V13, 2026-12-13:* the spirit has a choice. It may cut its tie to the stone and go free, or keep the tie and sleep there until a new contract (EXTRA09 S43:E002898–E002914). | Narrator | Serendia | — | obs. 060 |
| SW-W-0117 | Spirit possession | A spirit may enter an animal and alter it. | Narrator | — | — | obs. 081 |
| SW-W-0118 | Spirit offerings | Wind spirits take music; their song works like an incantation. | Narrator | — | — | obs. 080 |
| SW-W-0119 | Medical regulation | The physicians’ association and the Mage Guild move to relax the regulation of medical tools. | Narrator | Capital | — | obs. 008 |
| SW-W-0120 | Plant enchantment | Edible parts store mana; peas absorb it. | Narrator | Highorn | — | obs. 162, 163 |
| SW-W-0121 | Ancient tools | 〈星紡ぎのミラ〉 is kept by women only. | Narrator | — | — | obs. 092 |

Records at V10:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0122 | Penal law | Forbidden-art crimes: life imprisonment. | Narrator | — | — | obs. 007, 008 |
| SW-W-0123 | Neigal prison | Holds mages; curse restraints. | Narrator | North-west of the capital | — | obs. 010, 011 |
| SW-W-0124 | Human contract stones | Darrell’s art; without consent. | Narrator | — | — | obs. 110, 111 |
| SW-W-0125 | Water spirits | Strength by birthplace. | Narrator | — | — | obs. 063 |
| SW-W-0126 | Magic and magecraft | The distinction. | Narrator | — | — | obs. 079 |
| SW-W-0127 | Spirit-king summoning | Ritual chant; stabilised. | Narrator | — | — | obs. 109, 115 |
| SW-W-0128 | The water-spirit festival | The lantern ship; the flood charm. | Narrator | Southerndoor | — | obs. 016 |
| SW-W-0129 | Highorn and the Library Society | Guardians of knowledge. | Narrator | — | — | obs. 033 |

Records at V11:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0130 | The Minerva illusion | Illusion and mind interference composed, spread by fog. | Narrator | Cresburn | — | obs. 113, 114 |
| SW-W-0131 | Black flame and 『終焉招く黒』 | One of three great forbidden arts; a mage-killer. | Narrator | Cresburn | — | obs. 087, 169 |
| SW-W-0132 | Enchantment law | Temporary and fixed enchantment; the Roseburg pact. | Isaac | — | — | obs. 075 |
| SW-W-0133 | Land mana | Large barriers; mana furnaces barred where spirits or dragons live. | Narrator | — | — | obs. 116, 232 |
| SW-W-0134 | Cresburn Magic University | Built round a library; Highorn’s academic district. | Narrator | Highorn | — | obs. 042, 127 |
| SW-W-0135 | Spirit-King summoning | Water ルルチェラ, fire フレム・ブレム, wind; shared sensing. | Narrator | — | — | obs. 175, 184 |
| SW-W-0136 | Neighbours | The Black Lion Emperor; Valmberg; Falfolia; Randall. | Isaac, Baldia | — | — | obs. 064–068 |
| SW-W-0137 | Sixfold reinforcement | Bradford’s alone; the power-first doctrine. | Narrator | — | — | obs. 096, 200 |
| SW-W-0138 | Winter | The winter-spirit legend; a replica of 冬精霊の氷鐘. | Narrator | — | — | obs. 026, 219 |

Records at V12:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0139 | Calendar spirits | Kayan, named in the month 夏呼月; mourning gatherings raise mana. | Narrator | — | — | obs. 097, 120 |
| SW-W-0140 | Spirit taboos | Eating one’s kin; it lengthens power and shortens life. | Kayan | — | — | obs. 126 |
| SW-W-0141 | The gate of audience | Sought by the ice spirit; the ice Spirit-King フラウリシェル. | The ice spirit | — | — | obs. 122 |
| SW-W-0142 | Monsters and the abyss | Old-era monsters from feeling and mana; curses as abyss before monster. | Narrator | — | — | obs. 127, 193 |
| SW-W-0143 | Curses | Driven by feeling; the body as medium; the skull heirloom. | Narrator | — | — | obs. 143, 144, 184 |
| SW-W-0144 | Old-era devices | Mana-draining plate; ancient artefacts unreproducible. | Monica, Hubert | Sechen | — | obs. 091, 108 |
| SW-W-0145 | Mana furnaces and roads | North-east project; the white dragon of Mount Kalug. | Isabel, Hubert | — | — | obs. 100, 101 |
| SW-W-0146 | The Empire | シュヴァルガルト; Valmberg and the Blankes. | Narrator | West of Lidil | — | obs. 129 |
| SW-W-0147 | Kerbeck customs | Snow festival; 儚き灯りの卵殻宿. | Narrator | Kerbeck | — | obs. 006, 017 |

Records at ANOTHER-UPPER:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0148 | Minerva | Divisions, laboratories, festival as research day, triennial tournament, Raglisgilbe. | Narrator | Central region | — | obs. 035, 126, 190 |
| SW-W-0149 | Magic battle | Mana-draining barrier; physical nullification; projection to the hall. | Narrator | Minerva forest | — | obs. 074, 102, 191 |
| SW-W-0150 | Mana | Figures by rank; growth to about twenty; dense land and poisoning. | Narrator | — | — | obs. 073, 111–113 |
| SW-W-0151 | Casting | Shortened chanting; the two-spell limit; remote casting; reflecting barriers. | Narrator | — | — | obs. 068, 072, 103, 196 |
| SW-W-0152 | Healing | Healing and body-manipulation magic forbidden; tool-based treatment proposed. | Narrator | Lidil | — | obs. 118, 141 |
| SW-W-0153 | Sages and ranks | Magic counts; hereditary seats; epithets by guild; staff lengths. | Narrator, Owen | — | — | obs. 079, 086, 132, 133 |
| SW-W-0154 | Attributes and Spirit-Kings | Six common attributes; light and dark barely known; wind, earth and water Spirit-Kings named. | Narrator | — | — | obs. 008, 104, 156, 195 |
| SW-W-0155 | Custom and the north | Drinking ages by custom; rural lack of waterworks; snowbound north; Randall magic swords. | Narrator | — | — | obs. 013, 170, 178, 179 |

Records at ANOTHER-LOWER:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0156 | Sage selection | Recommendation routes; mana minimum 150; forest battle by bracelets; interviews. | Narrator | Royal castle | — | obs. 063, 105, 144 |
| SW-W-0157 | Mind interference | Quasi-forbidden; research allowed; unauthorised use costs a licence. | Lionel, Louis | — | — | obs. 092, 119 |
| SW-W-0158 | Spirits and contracts | Spirits need dense land or a contract; upper spirits carry several people. | Narrator, Lynn | — | — | obs. 008, 042, 095 |
| SW-W-0159 | Magic-tool hazards | Spirit-repelling barriers for half-finished tools; runaway from decay. | Narrator | Arsoon workshop | — | obs. 068, 128 |
| SW-W-0160 | Barriers | Wide-area barrier; Glass Phantom Castle; sealing chains; combined school barrier. | Narrator | Nadin; capital; Serendia | — | obs. 011, 130, 177 |
| SW-W-0161 | The Jade Chamber | A room for the king and the Sages, with jade pillars and a round table. | Narrator | Royal castle | — | obs. 097 |
| SW-W-0162 | Black dragons | Twice in Lidil's history; black flame said to burn even barriers. | Narrator | Kerbeck | — | obs. 175 |

Records at V13:

| ID | Domain | Current formulation | Asserting source | Demonstration; conditions and costs | Exceptions; open points | Locators |
|---|---|---|---|---|---|---|
| SW-W-0163 | Robes as tools | Robes are tools in garment form; silk takes mana better than plant fibre, metal thread better still; Kollwitz lace is wearable art, some pieces national treasures, and cannot be cut or folded. | Narrator; Bartholomeus; Hubert | The Flax robe and the Seymour robe at the exhibition. | A treasure can overwhelm the tool. | obs. 081, 106, 195, 196 |
| SW-W-0164 | Women in trade | An unmarried woman heading a company lacks credit; marriage is used to poach; a guild director can blockade suppliers; contests are decided by visitors' votes. | Seymour; narrator | Lana's suitors, the blockade, the vote. | Lana wins in substance. | obs. 023–025, 075, 104, 105, 219, 227 |
| SW-W-0165 | The Empire–Ridill technical agreement | Imperial technicians come to Amberd's workshops; Karina's identity is to be shown only to Ridill's tool-industry leaders. | Narrator; Karina | Karina at Amberd. | The emperor's further aim. | obs. 001, 018, 164, 167 |
| SW-W-0166 | Medical tools | Deregulation is raising demand for larger medical tools; a dispute among the Mage Guild, the physicians' association and the noble assembly was settled on subsidies for tool development, not full legalisation of medical magic. | Narrator; Bernie (hearsay) | Amberd's production; Sechen material raises output. | The mediator unnamed; Hilda's collaborator's part not stated. | obs. 163, 169, 185; S20:E000230 |
| SW-W-0167 | Higher dragons | Higher dragons take in the information of what they eat, under conditions; Nero must swallow a thing whole to read it (card); he bleeds and can die in his human and cat forms. | Nero; character list | His robe reproduced because he ate it. | The conditions; his forms' source (SW-P-0081). | obs. 271–273, 368 |
| SW-W-0168 | Upper spirits and contracts | An upper spirit can contract through a stone in a bracelet and pass as human with prop weapons; a wound sheds light, not blood; sustained ice bullets from a "pistol" exceed what an attack tool can do. | Melissa; Sloth; Monica's detection | Veronica at the raid. | Veronica's aim. | obs. 349, 351, 352 |
| SW-W-0169 | Winter customs and calendars | 冬精霊の氷鐘, read オルテリア・チャイム, is rung for prayer as a Ridill winter custom and used for vows; Ridill names months for spirits (冬中月 read オルテリア) where the Empire numbers them; the Ashelpike legend of the ice spirit and the white dragon's ice that does not melt; the Randall pocket-candy custom is a guild invention. | Narrator; Theodor; the girl | The chime in Southerndoor; Anthony's candy. | — | obs. 113–116, 251, 277, 278; S13:E000018 |
| SW-W-0170 | Drugs and Roseburg potions | Vikeriyuon is Lude's hallucinogenic painkiller, boosted by enchantment; the rose type adds the Roseburg love potion; Roseburgs enchant roses for sleep, aphrodisia, paralysis or antidote; their potions need the house's vials; five candies risk mana poisoning; the incense acts harder on an excess-absorption constitution. | Narrator; Raul; Melissa | The salon; Raul's sedative candy. | — | obs. 254, 304, 321, 340, 342, 343 |
| SW-W-0171 | Randall | Randall enchantment houses decline as machine technology outpaces magic; the Randall knight order hunts its own disgraced members; the brothers are named for swordsmen. | Narrator; Anthony; Theodor | The Sloths; the knights' watch. | — | obs. 054, 305, 315, 316 |
| SW-W-0172 | Minerva and its rivals | Minerva's research has shrunk; its talented were problem children; Cresburn's history exhibit, led by Conrad Ascham, may end Minerva's monopoly. | MacLaggan; Majer | The exhibition. | — | obs. 204, 206 |
| SW-W-0173 | The imperial court | The new Black Lion emperor appoints four artisans as imperial magic-technology advisers under a name he chose; a secret betrothal of his sister with a defensive veil; by the card, a coup and a failed assassination. | Narrator; Leonhardt; character list | The prologue. | The other two artisans; the groom. | obs. 012, 016, 017, 369 |
| SW-W-0174 | Magic and commerce | The Anderson Company commercialised magic tools against Clockford's faction; fresh fish by ice transport is an upper-class privilege; magic tools at the exhibition include damped wheels, cooling boxes and fuel-free heaters. | Narrator | Southerndoor; the exhibition. | — | obs. 097, 142; S21:E000020 |
| SW-W-0175 | Limits of magic | Magic cannot mend a broken cup; Monica can sustain two spells at once and Carla seven; the escapees used external aids, and Monica studies embedding her stabilising formula in tools. | Narrator; Monica | — | — | obs. 035, 069 |
| SW-W-0176 | Weakened upper spirits | Upper spirits shrink and lose animal forms when weakened. | Monica, as hearsay | Read of the chapter-five girl. | Hearsay; V12's spirit "re-formed younger" after devouring. | obs. 389 |
| SW-W-0177 | Mediation | Disputes among houses, guilds, physicians and the noble assembly are settled by mediators; Neil works as one, with the diplomatic secretary Bridget. | Narrator; Isabelle; Claudia; Bernie (hearsay) | The Kerbeck–Dee settlement; the medical-tool compromise. | The medical-tool mediator unnamed. | obs. 169, 214, 365 |
| SW-W-0178 | Firearms | Flintlocks are ordinary among urban elites; a fashionable make is inaccurate; Veronica's prop pistols pass as a bodyguard's kit. | Isaac; narrator | Clifford's pistol; Veronica's props. | — | obs. 125, 128, 351; S18:E000183 |

## 5. Load-bearing claims and revision history — SW-C / SW-CR

**Moved, 2026-10-14.** The load-bearing claims, `SW-C-0001` to `SW-C-0104`, and their revision events, `SW-CR-0001` to `SW-CR-0916`, are owned by the [claims and revisions ledger](SW_CLAIMS_AND_REVISIONS_LEDGER.md). It is their only canonical home. This section held them through master version 1.19. They were moved verbatim, with no ID renumbered, and the corrections made at migration are listed in that ledger's section 7. References elsewhere in this ledger to `SW-C` and `SW-CR` IDs resolve there. The claim-review contract that governs new revision events is that ledger's section 3.

## 6. Prospective questions and predictions — SW-P

Owns genuine prospective tests and open questions across source-unit boundaries.

Fields: ID; frozen wording; preparation boundary/reference; basis observations/claims; target opportunity; expected outcome if any; falsifying/weakening outcome; confidence basis; test status; eligible adjudicating observations; result/revision route.

Statuses: OPEN, TESTED_SUPPORTED, TESTED_COMPLICATED, TESTED_DISCONFIRMED, UNTESTED, or RETIRED_WITH_REASON. An open question needs no predicted answer. An absent opportunity is UNTESTED; a remembered later event is never a newly frozen prediction.

*Open-question index, at V13 (replaces the index at ANOTHER-LOWER).* Thirty-five of the eighty-two questions are open: SW-P-0009, 0018, 0019, 0020, 0024, 0029, 0034, 0035, 0036, 0043, 0044, 0053, 0054, 0055, 0056, 0057, 0058, 0059, 0062, 0065, 0066, 0067, 0068, 0069, 0071, 0073, 0074, 0075, 0076, 0077, 0078, 0079, 0080, 0081 and 0082. The other forty-seven are RETIRED_WITH_REASON. The [longitudinal reconciliation](SW_LONGITUDINAL_RECONCILIATION.md), section 8, groups the questions open at completion; the questions open at V13, including the nine added at V13, are grouped there at the V13 boundary. This index is derived from the status rows below; it is updated at each unit closure, and where they disagree the rows govern.

*Superseded index, at ANOTHER-LOWER (added 2026-10-14; replaced at V13).* Twenty-seven of the seventy-three questions are open: SW-P-0009, 0018, 0019, 0020, 0024, 0029, 0034, 0035, 0036, 0043, 0044, 0053, 0054, 0055, 0056, 0057, 0058, 0059, 0061, 0062, 0065, 0066, 0067, 0068, 0069, 0071 and 0073. The other forty-six are RETIRED_WITH_REASON. The [longitudinal reconciliation](SW_LONGITUDINAL_RECONCILIATION.md), section 8, groups the open questions by thread. This index is derived from the status rows below; it is updated at each unit closure, and where they disagree the rows govern.

Records at V01. All were frozen at V01 closure on 2026-10-14 in the reading’s section 9.2. None carries a predicted answer: the entry freeze registered no predictions because of disclosed prior franchise exposure, and the same reason applies at exit.

| ID | Frozen wording | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0001 | Who is the disciple Louis planted in the academy, and does Monica learn of it? | obs. 116 | A Louis-connected student or disclosure. | None. | — | RETIRED_WITH_REASON at V04: answered, Glen Dudley (V04 obs. 065). |
| SW-P-0002 | What is Felix’s wish, why is his life a remainder, and where does he go at night? | obs. 078, 079 | Felix viewpoint scenes. | None. | — | RETIRED_WITH_REASON at V08: answered, to keep the dead prince’s name in history; the remainder is Isaac Walker’s leftover life; the nights were outings (V08 obs. 166, 170). |
| SW-P-0003 | Will Felix connect Monica with the Silent Witch, and what would force it? | obs. 069, 122 | Felix witnessing or hearing of her magic. | None registered; see the bounded expectation in the reading’s section 10, which is not a prediction. | — | RETIRED_WITH_REASON at V09: he recognizes her at the council (V09 obs. 080, 081). |
| SW-P-0004 | Will Cyril verify his suspicion about her hand? | obs. 111 | Repeat of the glove scene; confrontation. | None. | — | RETIRED_WITH_REASON at V08: answered by Monica’s reveal before the council with Cyril present (V08 obs. 291). |
| SW-P-0005 | Who was the man in the dream; what happened to her father; how did talent take him? | obs. 037, 090 | Backstory disclosure. | None. | — | RETIRED_WITH_REASON at V04: answered through V02–V04 (V04 obs. 001–008). |
| SW-P-0006 | Who is the Minerva friend; does he return? | obs. 090 | A Minerva acquaintance appears. | None. | — | RETIRED_WITH_REASON at V03: answered, Bernie Jones (V03 obs. 001–009). |
| SW-P-0007 | What does the king intend, and what grounds the duke’s hold on Felix? | obs. 062, 119 | King or duke on stage. | None. | — | RETIRED_WITH_REASON at V09: the king knew and used Louis; *Qualified at V13, 2026-12-13:* that he “used” him is Isaac’s supposition (V09 S19:E000362–E000363); the duke’s hold broken (V09 obs. 106, 112). |
| SW-P-0008 | What is Nero? | obs. 102 | Disclosure of origin or powers. | None. | — | RETIRED_WITH_REASON at V05: answered, the Worgan black dragon (V05 obs. 106). |
| SW-P-0009 | Does Monica’s use of mind interference have consequences? | obs. 110 | Guild or Sage reaction. | None. | — | OPEN; UNTESTED at V02 |
| SW-P-0010 | What role does the Jewel Mage play? | obs. 100 | Further appearance. | None. | — | RETIRED_WITH_REASON at V08: suborned by Felix, killed by Clockford’s trap, blamed by a forged note (V08 obs. 094, 191, 209). |
| SW-P-0011 | Do Elliott and Bridget accept Monica; how does Elliott’s contempt meet her concealed rank? | obs. 061, 070 | Council scenes. | None. | — | RETIRED_WITH_REASON at V09: both join the rescue (V09 obs. 025). |
| SW-P-0012 | Do Monica’s speech gains persist and generalize to strangers? | obs. 112, 114 | Ordinary scenes with strangers. | None. | — | RETIRED_WITH_REASON at V09: she speaks before the council and asks openly (V09 obs. 082–099). |

Status notes and records at V02. None carries a predicted answer, for the same exposure reason. V01’s bounded expectation is discussed in the V02 reading’s section 9.3 and not scored.

| ID | Frozen wording or V02 note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0001 | V02: decoy role and traits disclosed; Glen fits; unnamed; Monica unaware. | V02 obs. 010, 015, 040, 041 | Naming or Monica learning. | None. | — | OPEN |
| SW-P-0002 | V02: must become king without desire; nights not mentioned. | V02 obs. 077 | — | None. | — | OPEN |
| SW-P-0003 | V02: Felix searches for the Witch on campus. | V02 obs. 087 | — | None. | — | OPEN |
| SW-P-0005 | V02: uncle and father’s execution disclosed; research, place, date and passage to the guardian remain. | V02 obs. 034, 044, 045 | — | None. | — | OPEN |
| SW-P-0011 | V02: Elliott shamed and protective but still calls her presumptuous; Bridget unconvinced. | V02 obs. 021, 024, 039, 063 | — | None. | — | OPEN |
| SW-P-0012 | V02: refusals, accusation and bargaining; still fails at a simple request. | V02 obs. 023, 043, 072, 095 | — | None. | — | OPEN |
| SW-P-0013 | What does MacLaggan know about Monica and Glen? | V02 obs. 016, 089 | His conduct toward either. | None. | — | RETIRED_WITH_REASON at V06: answered, he knows she is the Silent Witch and keeps silent (V06 obs. 174). |
| SW-P-0014 | What will Felix’s search for the Silent Witch lead him to do? | V02 obs. 087 | Felix scenes. | None. | — | RETIRED_WITH_REASON at V09: he finds the Witch and becomes her apprentice (V09 obs. 081, 173). |
| SW-P-0015 | What is the tournament Boyd intends for Monica? | V02 obs. 089 | Chess scenes. | None. | — | RETIRED_WITH_REASON at V03: held (V03 obs. 037–050). |
| SW-P-0016 | What explains the cluster around Felix in SW-C-0022? | V02 obs. 039, 049, 062, 093 | Any disclosure about his childhood. | None. | — | RETIRED_WITH_REASON at V08: explained, SW-C-0063. |
| SW-P-0017 | What was her father’s forbidden research, and does it relate to the Empire’s legalization of body magic? | V02 obs. 034, 035, 044 | Backstory. | None. | — | RETIRED_WITH_REASON at V08: a tool reading hereditary information from mana in blood; no Empire link stated (V08 obs. 077, 266). |
| SW-P-0018 | What event does Mary Harvey foresee? | V02 obs. 093 | — | None. | — | OPEN |
| SW-P-0019 | Do Casey’s confession, Count Bright and the Randall connection have consequences? | V02 obs. 080, 081, 096 | Political scenes. | None. | — | OPEN |
| SW-P-0020 | What does Claudia know or suspect beyond her jealousy? | V02 obs. 050, 118 | Claudia scenes. | None. | — | OPEN |

Status notes and records at V03. None carries a predicted answer, for the same exposure reason.

| ID | Frozen wording or V03 note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0001 | V03: no new evidence. | — | — | None. | — | OPEN |
| SW-P-0002 | V03: the ten-year vow; the remainder is time outside the role before kingship; nights shown. | V03 obs. 065, 082, 101 | Why the vow. | None. | — | OPEN; partly answered |
| SW-P-0003 | V03: he suspected her as an assassin instead; Yuan hunts both secrets. | V03 obs. 104, 118, 125 | — | None. | — | OPEN |
| SW-P-0004 | V03: no Cyril viewpoint on either link. | — | — | None. | — | UNTESTED |
| SW-P-0005 | V03: father named; book identified; adoptive mother mentioned; scars. | V03 obs. 023, 105, 121, 133 | Passage from uncle to guardian. | None. | — | OPEN; narrowed |
| SW-P-0007 | V03: the duke on stage; contempt; the dream’s punishment by proxy. | V03 obs. 061, 113 | Ground of the hold; the king. | None. | — | OPEN; narrowed |
| SW-P-0008 | V03: no disclosure. | — | — | None. | — | UNTESTED |
| SW-P-0009 | V03: used again on the tool; tolerated in emergency per Lynn. | V03 obs. 099 | Institutional reaction. | None. | — | OPEN |
| SW-P-0010 | V03: named Emmanuel Darwin; a brooch resembling Cyril’s bears his name. | V03 obs. 068, 085 | His appearance. | None. | — | OPEN; narrowed |
| SW-P-0011 | V03: Elliott’s warning and memory; Bridget probes. | V03 obs. 017, 022, 038 | — | None. | — | OPEN |
| SW-P-0012 | V03: sustained declarations to Bernie, the tool and Felix. | V03 obs. 045, 097, 100 | — | None. | — | OPEN |
| SW-P-0013 | V03: emphasized remark on her other talents. | V03 obs. 047 | His conduct. | None. | — | OPEN; strong evidence he knows |
| SW-P-0014 | V03: reads her papers; plans to meet her as king. | V03 obs. 103, 104 | — | None. | — | OPEN |
| SW-P-0016 | V03: cluster extended. | V03 obs. 018–020, 065, 070, 109, 112–114, 121 | Any disclosure. | None. | — | OPEN; no hypothesis |
| SW-P-0017 | V03: heredity and magical properties; no Empire link stated. | V03 obs. 105 | — | None. | — | OPEN |
| SW-P-0018 | V03: the festival night as the country’s turning point. | V03 obs. 093 | — | None. | — | OPEN |
| SW-P-0019 | V03: Louis’s alliance hypothesis; Casey’s package. | V03 obs. 128, 131 | — | None. | — | OPEN |
| SW-P-0020 | V03: political reading of the duke. | V03 obs. 059 | — | None. | — | OPEN |
| SW-P-0021 | What is in Casey’s package, and does it reach Monica? | V03 obs. 131 | Louis meeting Monica. | None. | — | RETIRED_WITH_REASON at V04: a handkerchief (V04 obs. 097). |
| SW-P-0022 | Whose is the star of loss beside Monica’s? | V03 obs. 115 | Mary scenes. | None. | — | OPEN |
| SW-P-0023 | What will Yuan and Heidi do at the festival with a forged uniform? | V03 obs. 124, 125 | The festival. | None. | — | RETIRED_WITH_REASON at V04: answered (V04 obs. 083–094). |
| SW-P-0024 | Why did Mary let the tool be stolen, and what does she expect of Monica? | V03 obs. 093, 116 | Mary’s account. | None. | — | OPEN |
| SW-P-0025 | What will Bernie do with his knowledge of her mission? | V03 obs. 054, 056 | Minerva scenes. | None. | — | RETIRED_WITH_REASON at V04: leaves Minerva, offers help (V04 obs. 036–038). |
| SW-P-0026 | Does Porter know who Monica is? | V03 obs. 106 | Porter scenes. | None. | — | RETIRED_WITH_REASON at V08: he knew her as Rain’s daughter and learns she is the Witch (V08 obs. 074, 084). |

Status notes and records at V04. None carries a predicted answer.

| ID | Frozen wording or V04 note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0002 | V04: to be remembered like a star-hero, overriding his friend’s wish. | V04 obs. 116, 117 | — | None. | — | OPEN; narrowed |
| SW-P-0004 | V04: his attention returns to her hand and the ice. | V04 obs. 108 | — | None. | — | OPEN |
| SW-P-0007 | V04: Louis wonders what the king suspected. | V04 obs. 120 | — | None. | — | OPEN |
| SW-P-0008 | V04: reptilian traits; drug-immune. | V04 obs. 092 | — | None. | — | OPEN; narrowed |
| SW-P-0011 | V04: Elliott’s truce with Cyril; Bridget hostile. | V04 obs. 072, 118 | — | None. | — | OPEN |
| SW-P-0012 | V04: initiative toward a stranger. | V04 obs. 073 | — | None. | — | OPEN |
| SW-P-0013 | V04: very probably knows. | V04 obs. 069 | — | None. | — | OPEN |
| SW-P-0016 | V04: extended. | V04 obs. 027, 091, 113, 118, 120 | — | None. | — | OPEN; no hypothesis |
| SW-P-0019 | V04: war threatened by Yuan. | V04 obs. 094 | — | None. | — | OPEN |
| SW-P-0027 | What trace did Yuan confirm on Felix; who is Arthur; who is Yuan’s master? | V04 obs. 091 | — | None. | — | RETIRED_WITH_REASON at V08: Artur’s body manipulation; Artur is the physician Arthur; the master is the emperor Leonhardt (V08 obs. 037, 044, 054). |
| SW-P-0028 | What is Louis’s hypothesis, and what will he do with it? | V04 obs. 120 | — | None. | — | RETIRED_WITH_REASON at V08: the prince is false; he means to denounce Clockford at the garden party (V08 obs. 185, 187). |
| SW-P-0029 | Who is the traitor curse-caster, who is 閣下, and what is the puppet curse? | V04 obs. 122, 123 | — | None. | — | OPEN |
| SW-P-0030 | What does Bridget want of “her prince”, and what does she know of Monica? | V04 obs. 027, 118 | — | None. | — | RETIRED_WITH_REASON at V07: answered, to find the Felix she knew (V07 obs. 176–178). |
| SW-P-0031 | What will Cyril conclude from the ice and the hand? | V04 obs. 108 | — | None. | — | RETIRED_WITH_REASON at V08: superseded by Monica’s reveal (V08 obs. 291). |
| SW-P-0032 | Why has Bartholomeus entered Leinbourg service? | V04 obs. 121 | — | None. | — | RETIRED_WITH_REASON at V05: answered, a handyman saving to find “the Witch”, now hired by Monica (V05 obs. 035, 150). |

Status notes and records at AFTER04. None carries a predicted answer.

| ID | Frozen wording or AFTER04 note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0007 | AFTER04: the grandfather checks the prince’s reading. | AFTER04 obs. 035 | — | None. | — | OPEN |
| SW-P-0011 | AFTER04: Elliott infers that Bridget’s love crosses a wall of rank. | AFTER04 obs. 121 | — | None. | — | OPEN |
| SW-P-0012 | AFTER04: plain requests and thanks. | AFTER04 obs. 147, 160 | — | None. | — | OPEN |
| SW-P-0013 | AFTER04: his unfinished question about Glen and Minerva. | AFTER04 obs. 094 | — | None. | — | OPEN |
| SW-P-0014 | AFTER04: he reads her paper and a book about her. | AFTER04 obs. 034, 144 | — | None. | — | OPEN |
| SW-P-0016 | AFTER04: the childhood interlude added. | AFTER04 obs. 122, 123 | — | None. | — | OPEN |
| SW-P-0020 | AFTER04: her contempt for Felix. | AFTER04 obs. 055 | — | None. | — | OPEN |
| SW-P-0030 | AFTER04: Elliott’s and Benjamin’s inferences about Bridget. | AFTER04 obs. 121 | — | None. | — | OPEN |
| SW-P-0033 | What links Glen to Minerva, and why does MacLaggan ask whether he can be left alone? | AFTER04 obs. 094 | — | None. | — | OPEN |
| SW-P-0034 | What happened to Elliott before he was ten? | AFTER04 obs. 112 | — | None. | — | OPEN |
| SW-P-0035 | When did the Heims-Naria job take place? | AFTER04 obs. 001, 133 | — | None. | — | OPEN |
| SW-P-0036 | Whom did Felix mean by his complaint, and how did he know Monica’s birthday? | AFTER04 obs. 064, 149 | — | None. | — | OPEN |

Every other open question was reviewed at AFTER04 without new evidence.

Status notes and records at V05. None carries a predicted answer.

| ID | Frozen wording or V05 note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0003 | V05: Felix knows the Witch is at Serendia. | V05 obs. 129, 160 | — | None. | — | OPEN; narrowed |
| SW-P-0014 | V05: his search is active. | V05 obs. 160 | — | None. | — | OPEN |
| SW-P-0029 | V05: traitor identified and dead; puppet curse described; 閣下 open. | V05 obs. 140, 148 | — | None. | — | OPEN; narrowed |
| SW-P-0033 | V05: a past mana runaway; Louis took him in. | V05 obs. 115 | — | None. | — | OPEN; narrowed |
| SW-P-0037 | What is “the truth of the black chalice”, and what does Porter know? | V05 obs. 172, 173 | — | None. | — | RETIRED_WITH_REASON at V08: Rain’s hereditary tool, named after Porter’s novel (V08 obs. 076–079). |
| SW-P-0038 | Who is the great noble behind Venedict’s execution, and is it 閣下? | V05 obs. 166, 167 | — | None. | — | RETIRED_WITH_REASON at V09: the narration states Clockford arranged the execution (V09 S18:E000277); 閣下 tracked at SW-P-0029. |
| SW-P-0039 | Why does Felix hold a water spirit against an earth name? | V05 obs. 131 | — | None. | — | RETIRED_WITH_REASON at V08: Irene’s spirit, given by the prince to Isaac, who contracted it (V08 obs. 141, 160–165). |
| SW-P-0040 | What will Hubert Dee’s transfer bring? | V05 obs. 181 | — | None. | — | RETIRED_WITH_REASON at V06: answered, he discovered her, forced a duel, lost, and was warned off (V06 obs. 133, 160, 174, 175). |

Every other open question was reviewed at V05; statuses are in the V05 reading section 9.3.

Status notes and records at V06. None carries a predicted answer.

| ID | Frozen wording or V06 note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0004 | V06: he heard the title in the fog. | V06 obs. 152 | — | None. | — | OPEN; narrowed |
| SW-P-0010 | V06: fraud, spirit power, the whistle, a patron. | V06 obs. 194, 196, 211 | — | None. | — | OPEN; narrowed |
| SW-P-0029 | V06: the failed control curse; Sams worked for Clockford. | V06 obs. 021, 204 | — | None. | — | OPEN; narrowed |
| SW-P-0033 | V06: the night battle and runaway; the result withheld. | V06 obs. 088–090 | — | None. | — | OPEN; narrowed |
| SW-P-0041 | Who is the patron who wants war, and what is the whistle’s own ambition? | V06 obs. 211, 212 | — | None. | — | RETIRED_WITH_REASON at V07: the patron is Clockford by Emmanuel’s usage; the whistle seeks war and the making of kings (V07 S15:E000458; obs. 106). |
| SW-P-0042 | What is Emmanuel’s secret weapon, and how does the affair at Kellylinden end, Lynn included? | V06 obs. 209; S28:E000034 | — | None. | — | RETIRED_WITH_REASON at V07: the reflection mirror; the whistle destroyed, Lynn freed, the affair closed (V07 obs. 085, 110, 141). |
| SW-P-0043 | Will the noble assembly bring the Sages under it, and is that what Mary’s darkening star foretells? | V06 obs. 050, 051, 187 | — | None. | — | OPEN |
| SW-P-0044 | Why did Felix ask Ray whether a living thing can be controlled by curse? | V06 obs. 023 | — | None. | — | OPEN |

Every other open question was reviewed at V06; statuses are in the V06 reading section 9.3.

Status notes and records at V07. None carries a predicted answer.

| ID | Frozen wording or V07 note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0004 | V07: he knows the Witch’s hand is cursed. | V07 obs. 061, 062 | — | None. | — | OPEN; narrowed |
| SW-P-0016 | V07: extended by the account of Felix’s past. | V07 reading section 6.8 | — | None. | — | OPEN; no hypothesis |
| SW-P-0022 | V07: Mary names a holder of the star of loss near the Witch. | V07 obs. 145 | — | None. | — | OPEN; narrowed |
| SW-P-0027 | V07: Dr Arthur died in the fire; Yuan’s master on stage, unnamed. | V07 obs. 202, 213, 221 | — | None. | — | OPEN; narrowed |
| SW-P-0039 | V07: a card says Wildianu was Queen Irene’s spirit; paratext only. | V07 reading section 7.5 | — | None. | — | OPEN |
| SW-P-0045 | What does Felix intend with Emmanuel? | V07 obs. 150 | — | None. | — | RETIRED_WITH_REASON at V08: to have him kill Clockford (V08 obs. 090). |
| SW-P-0046 | What happened in the fire at Clockford’s house about ten years ago? | V07 obs. 202, 205 | — | None. | — | RETIRED_WITH_REASON at V08: the prince’s and Arthur’s bodies burned to fake Isaac’s death (V08 obs. 155–157). |
| SW-P-0047 | Who is Yuan’s master, and what will his coming bring? | V07 obs. 221, 223 | — | None. | — | RETIRED_WITH_REASON at V08: the emperor Leonhardt; the bargain (V08 obs. 054, 064). |
| SW-P-0048 | What will Monica’s notice to Yuan bring? | V07 obs. 219 | — | None. | — | RETIRED_WITH_REASON at V08: the meeting it brought (V08 obs. 019, 035). |

Every other open question was reviewed at V07; statuses are in the V07 reading section 9.3.

Status notes and records at V08. None carries a predicted answer.

| ID | Frozen wording or V08 note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0003 | V08: he learns Monica is Rain’s daughter and that the Witch knows his name. | V08 obs. 199, 261 | — | None. | — | OPEN; narrowed |
| SW-P-0007 | V08: Louis infers the king suspected a false prince. | V08 obs. 185 | — | None. | — | OPEN; narrowed |
| SW-P-0019 | V08: Count Bright named as a channel through Randall. | V08 obs. 046 | — | None. | — | OPEN; narrowed |
| SW-P-0029 | V08: Clockford had control curses researched; 閣下 open. | V08 obs. 206 | — | None. | — | OPEN; narrowed |
| SW-P-0034 | V08: he recognized the page in the new prince. | V08 obs. 219–223 | — | None. | — | OPEN; narrowed |
| SW-P-0038 | V08: the narration states Hilda hid Clockford’s part; 閣下 open. | V08 obs. 265 | — | None. | — | OPEN; narrowed |
| SW-P-0044 | V08: Clockford had control curses researched; Felix’s reason not stated. | V08 obs. 206 | — | None. | — | OPEN; narrowed |
| SW-P-0049 | What will the Supreme Council decide, and can the chalice be built in time? | V08 obs. 254, 269 | — | None. | — | RETIRED_WITH_REASON at V09: built in time; the verdict (V09 obs. 091, 098). |
| SW-P-0050 | What is the diary’s last sentence, and what has Isaac misunderstood? | V08 obs. 246, 247 | — | None. | — | RETIRED_WITH_REASON at V09: the prince’s wish to meet Ike again; the death an accident (V09 obs. 122, 123). |
| SW-P-0051 | What does Monica ask of Mary, and what does she fetch from the castle? | V08 obs. 255, 273 | — | None. | — | RETIRED_WITH_REASON at V09: a meeting with the king (V09 obs. 113); the errand not separately stated. |
| SW-P-0052 | Will Monica’s bargain with the emperor and Louis’s plan for the garden party collide? | V08 obs. 064, 187 | — | None. | — | RETIRED_WITH_REASON at V09: Louis held off; the emperor judges the promise kept (V09 obs. 048, 130). |

Every other open question was reviewed at V08; statuses are in the V08 reading section 9.3.

Status notes and records at V09. None carries a predicted answer.

| ID | Frozen wording or V09 note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0029 | V09: Clockford behind Sams’s dragon by narration; the word 閣下 not used. *Corrected at V13, 2026-12-13:* no passage in V09 identifies 閣下, Sams’s word for his patron; the word itself occurs as an ordinary title. | V09 S18:E000522 | — | None. | — | OPEN; narrowed |
| SW-P-0053 | Who will fill the seventh Sage’s seat? | V09 obs. 135, 156 | — | None. | — | OPEN |
| SW-P-0054 | What will the emperor’s treaty and Raul’s incognito study bring? | V09 obs. 131, 178 | — | None. | — | OPEN |
| SW-P-0055 | Will Clockford keep his silence? | V09 obs. 099, 112 | — | None. | — | OPEN |
| SW-P-0056 | What will Isaac’s apprenticeship bring? | V09 obs. 173, 181 | — | None. | — | OPEN |

Every other open question was reviewed at V09; statuses are in the V09 reading section 9.3.

Status notes and records at EXTRA09. None carries a predicted answer.

| ID | Frozen wording or EXTRA09 note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0024 | EXTRA09: Mary’s lifelong relation to Clockford added; her reason not stated. | EXTRA09 obs. 151–154 | — | None. | — | OPEN |
| SW-P-0029 | EXTRA09: a design card gives Clockford a personal name; 閣下 not used; paratext only. | EXTRA09 S32 | — | None. | — | OPEN; narrowed |
| SW-P-0056 | EXTRA09: a week a month in Southerndoor; cooking. | EXTRA09 obs. 173 | — | None. | — | OPEN |
| SW-P-0057 | What will the plan to relax the regulation of medical magical tools bring, and who is Hilda’s collaborator? | EXTRA09 obs. 007, 008 | — | None. | — | OPEN |
| SW-P-0058 | What occasion does Lynn’s remembered heartbeat refer to? | EXTRA09 obs. 096, 097 | — | None. | — | OPEN |

Every other open question was reviewed at EXTRA09; statuses are in the IX -extra- reading section 9.3.

Status notes and records at V10. None carries a predicted answer.

| ID | Frozen wording or V10 note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0053 | V10: Louis is searching for a new Sage. | V10 obs. 174 | — | None. | — | OPEN; narrowed |
| SW-P-0056 | V10: shelves, a standard, thirty books. | V10 obs. 040, 163, 164 | — | None. | — | OPEN |
| SW-P-0057 | V10: the penalty changed; ウッドマン named, not identified with the collaborator. | V10 obs. 007 | — | None. | — | OPEN; narrowed |
| SW-P-0059 | Who breached Neigal prison from outside, and what was the bell? | V10 obs. 020, 173 | — | None. | — | OPEN |
| SW-P-0060 | What will Adolf Farron do? | V10 obs. 176–178 | — | None. | — | OPEN |
| SW-P-0061 | How will Rick change without Ruferno? | V10 obs. 152, 165 | — | None. | — | OPEN |

Every other open question was reviewed at V10; statuses are in the V10 reading section 9.3.

Status notes and records at V11. None carries a predicted answer.

| ID | Frozen wording or V11 note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0053 | V11: the selection is still pending. | V11 obs. 008, 098 | — | None. | — | OPEN |
| SW-P-0056 | V11: a disguise, a paper, Monica's resolve as a master. | V11 obs. 192, 205, 210 | — | None. | — | OPEN |
| SW-P-0059 | V11: an ice hand-bell, a replica made by an unnamed girl; the breaker inferred to be its owner. | V11 obs. 019, 021, 217, 219 | — | None. | — | OPEN; narrowed |
| SW-P-0060 | What will Adolf Farron do? | V10 obs. 176–178 | — | None. | — | RETIRED_WITH_REASON at V11: he attacked Louis at Cresburn and the capital, and was captured (V11 obs. 090, 181, 189). |
| SW-P-0062 | What does the pale-gold girl intend with the oldest ice spirit and the gate she cannot use? | V11 obs. 222, 223 | — | None. | — | OPEN |
| SW-P-0063 | What caused the Kerbeck hot spring's mana rise, and what will Hubert's survey bring? | V11 obs. 232, 233 | — | None. | — | OPEN |
| SW-P-0064 | What is Isaac's business with the Earl of Kerbeck? | V11 obs. 209 | — | None. | — | OPEN |
| SW-P-0065 | Why did Cyril's brooch glow in the winter wind? | V11 obs. 159, 160 | — | None. | — | OPEN |

Every other open question was reviewed at V11; statuses are in the V11 reading section 9.3.

Status notes and records at V12. None carries a predicted answer.

| ID | Frozen wording or V12 note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0018 | V12: layered ill omens seen before the prison break. | V12 obs. 148 | — | None. | — | OPEN; narrowed |
| SW-P-0022 | Whose is the star of loss beside Monica’s? | V03 obs. 115 | — | None. | — | RETIRED_WITH_REASON at V12: Mary reads Isaac as born under the star of loss (V12 obs. 171); the hidden small star of V07 remains a separate matter. |
| SW-P-0033 | V12: Rutherford says Glen blew up his laboratory. | V12 S25:E000470 | — | None. | — | OPEN; narrowed |
| SW-P-0053 | V12: the king asks that the selection be hurried. | V12 obs. 149 | — | None. | — | OPEN |
| SW-P-0056 | V12: practice agreed, not begun: mana-control training to start; his own formula, once finished, to be his first spell; the holiday task is revising the paper. *Corrected at the V13 longitudinal reconciliation (SW-ERR-0008).* The row read "practice begins with his own formula." | V12 obs. 112 | — | None. | — | OPEN |
| SW-P-0059 | V12: an ice spirit with an ice bell acted before the break. | V12 obs. 125, 128 | — | None. | — | OPEN; narrowed |
| SW-P-0062 | V12: the stated plan is to open the gate of audience for eternal winter. | V12 obs. 122, 124 | — | None. | — | OPEN; narrowed |
| SW-P-0063 | What caused the Kerbeck hot spring's mana rise, and what will Hubert's survey bring? | V11 obs. 232, 233 | — | None. | — | RETIRED_WITH_REASON at V12: mourning spirits after Kayan’s death (V12 obs. 097); the survey became the Sechen scheme and was folded into the road project (V12 obs. 094, 100, 110). |
| SW-P-0064 | What is Isaac's business with the Earl of Kerbeck? | V11 obs. 209 | — | None. | — | RETIRED_WITH_REASON at V12: a pact of silence, intelligence and the road and furnace project (V12 obs. 015, 020–027, 104). |
| SW-P-0066 | What will Isaac lose, as Mary prophesies? | V12 obs. 173 | — | None. | — | OPEN |
| SW-P-0067 | What is Carla's family matter? | V12 obs. 119, 182 | — | None. | — | OPEN |
| SW-P-0068 | What is the nature of ancient artefacts that Hubert withholds? | V12 obs. 108 | — | None. | — | OPEN |
| SW-P-0069 | What will Monica's and Cyril's unnamed feelings become? | V12 obs. 161, 162, 167, 208–210 | — | None. | — | OPEN |

Every other open question was reviewed at V12; statuses are in the V12 reading section 9.3.

Status notes and records at ANOTHER-UPPER. None carries a predicted answer.

| ID | Frozen wording or ANOTHER-UPPER note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0043 | ANOTHER-UPPER: the Sages are said to stand beyond the assembly's reach and to be politically neutral. | ANOTHER-UPPER obs. 079, 215 | — | None. | — | OPEN |
| SW-P-0070 | How does Louis go from Corps recruit to Sage, and does Birdland consent? | ANOTHER-UPPER obs. 210, 212 | The lower volume | None. | — | OPEN |
| SW-P-0071 | How does Louis come to summon the wind Spirit-King inside the Mirror Prison? | ANOTHER-UPPER obs. 008, 213 | The lower volume | None. | — | OPEN |
| SW-P-0072 | What becomes of Clockford's plan to seat Adolf within ten years? | ANOTHER-UPPER obs. 215 | The lower volume | None. | — | OPEN |

Every other open question was reviewed at ANOTHER-UPPER; statuses are in the -another- (upper) reading section 9.3.

Status notes and records at ANOTHER-LOWER. None carries a predicted answer.

| ID | Frozen wording or ANOTHER-LOWER note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0009 | ANOTHER-LOWER: mind interference is a quasi-forbidden art whose unauthorised use can cost a licence. | ANOTHER-LOWER obs. 092, 119 | — | None. | — | OPEN; narrowed |
| SW-P-0033 | What links Glen to Minerva, and why does MacLaggan ask whether he can be left alone? | AFTER04 obs. 094 | — | None. | — | RETIRED_WITH_REASON at ANOTHER-LOWER: Glen was a Minerva student whose runaway destroyed Rutherford's laboratory; confined, then taken in by Louis (ANOTHER-LOWER obs. 038, 039, 041). |
| SW-P-0067 | ANOTHER-LOWER: earlier, a relative's scandal ended Carla's tenure as a Sage; its relation to the present matter is not stated. | ANOTHER-LOWER obs. 019 | — | None. | — | OPEN; narrowed |
| SW-P-0070 | How does Louis go from Corps recruit to Sage, and does Birdland consent? | ANOTHER-UPPER obs. 210, 212 | — | None. | — | RETIRED_WITH_REASON at ANOTHER-LOWER: recommended by Birdland, a Sage when two seats opened, married to Rosalie (ANOTHER-LOWER obs. 051, 156, 165). |
| SW-P-0071 | ANOTHER-LOWER: Spirit-King summoning learned by his early twenties; how is not shown. | ANOTHER-LOWER obs. 020 | — | None. | — | OPEN; narrowed |
| SW-P-0072 | What becomes of Clockford's plan to seat Adolf within ten years? | ANOTHER-UPPER obs. 215 | — | None. | — | RETIRED_WITH_REASON at ANOTHER-LOWER: Adolf was arrested for attempted murder at the selection (ANOTHER-LOWER obs. 136, 155). |
| SW-P-0073 | What came of Louis's resolve to make the Silent Witch join the black-dragon mission? | ANOTHER-LOWER obs. 178 | Later units | None. | — | OPEN |

Every other open question was reviewed at ANOTHER-LOWER; statuses are in the -another- (lower) reading section 9.3.

Status notes and records at V13. None carries a predicted answer.

| ID | Frozen wording or V13 note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0020 | V13: Claudia knows Monica's circumstances; withholds the Ashley lore. | V13 obs. 360, 361, 367 | — | None. | — | OPEN; narrowed at V13: she knows Monica's circumstances and keeps them, and tacitly prefers a difficult someone for her brother (V13 obs. 360, 361); she also holds withheld knowledge of the Ashley line's troublesome fate (V13 obs. 367; SW-P-0076). Retirement in the reconciled candidate withdrawn at review (RV10). |
| SW-P-0054 | V13: the technical agreement brings imperial technicians and Karina to Amberd; the emperor courts Ridill's tool industry. Raul's study is not advanced. | V13 obs. 001, 018, 164, 167 | — | None. | — | OPEN; narrowed |
| SW-P-0057 | V13: the regulation dispute was settled on subsidies for medical tools, not full legalisation, by an unnamed mediator; the collaborator is not named. | V13 obs. 163, 169 | — | None. | — | OPEN; narrowed |
| SW-P-0059 | V13: Lude credits Sloth with his escape and the prison explosion, in a drugged report; Ria holds a replica bell. | V13 obs. 297, 326 | — | None. | — | OPEN; narrowed |
| SW-P-0061 | How will Rick change without Ruferno? | V10 obs. 152, 165 | — | None. | — | RETIRED_WITH_REASON at V13: he writes to his brother, learns letters to help Lana, finds his strength of use and copies Monica's manners (V13 obs. 065, 066, 071, 123). |
| SW-P-0062 | V13: by Veronica's reply, Ria's wish is eternal winter (strong inference); the chapter-five girl warns that Ridill's winter will not end; Veronica has a different aim. V11's "before spring" horizon is reached in V13 (S24:E000341) without its fulfilment shown. | V13 obs. 120, 328 | — | None. | — | OPEN; narrowed |
| SW-P-0065 | V13: the brooch leaks cold, ice-attribute mana that animals avoid; Veronica seeks a person of rare constitution and attribute and finds Cyril. The glow is not explained. | V13 obs. 246, 301, 329 | — | None. | — | OPEN |
| SW-P-0066 | V13: Isaac reads the loss as Monica; unconfirmed. | V13 obs. 267 | — | None. | — | OPEN; narrowed |
| SW-P-0069 | V13: Monica's feeling is named and hidden; Cyril's is unnamed, though his words are certified as true feeling. | V13 obs. 245, 265, 338 | — | None. | — | OPEN; narrowed |
| SW-P-0074 | What does Veronica want with Cyril, the person of rare constitution and attribute she has sought? | V13 obs. 301, 328, 329 | Later units | None. | — | OPEN |
| SW-P-0075 | What is in Theodore's sealed box, whose voice says it is hungry, and who is Theodore? | V13 obs. 256, 257, 298, 300 | Later units | None. | — | OPEN |
| SW-P-0076 | What is the troublesome fate that follows those of Ashley blood, and whom does it touch? | V13 obs. 367 | Later units | None. | — | OPEN |
| SW-P-0077 | When and how will Karina and Bartholomeus meet? | V13 obs. 183, 233 | Later units | None. | — | OPEN |
| SW-P-0078 | What does Isaac mean to do about the prophecy, with Nero's help? | V13 obs. 267, 268 | Later units | None. | — | OPEN |
| SW-P-0079 | What comes of the night at Sloth's house, for Sloth, Lude, Veronica, Ria and the knights' brother? | V13 obs. 316, 322, 352–356 | Later units | None. | — | OPEN |
| SW-P-0080 | Whom does Princess Tsetsilia secretly marry, and what of the Empire's unrest? | V13 obs. 017, 369 | Later units | None. | — | OPEN |
| SW-P-0081 | Where do Nero's human and cat forms come from? | V13 obs. 271–273, 368 | Later units | None. | — | OPEN |
| SW-P-0082 | What is Karina's other work, and what did the emperor intend in sending her? | V13 obs. 018, 167; S22:E000745 | Later units | None. | — | OPEN |

Every other open question was reviewed at V13; statuses are in the V13 reading section 9.3.

Status notes at the V13 longitudinal reconciliation, 2026-12-06. None carries a predicted answer, and no question is added, retired or changed in status; the open-question index stands.

| ID | Frozen wording or reconciliation note | Basis | Target opportunity | Expected outcome | Weakening outcome | Status |
|---|---|---|---|---|---|---|
| SW-P-0056 | V13: the household continues (key, fire, cooking, the staff, the leave-taking ritual); no practical training or first spell is shown through V13. | V13 obs. 087, 101, 161, 269 | — | None. | — | OPEN |
| SW-P-0059 | V13 reconciliation: V11 shows the replica made in the girl's hand after the explosion (V11 S11:E000277), so the bell's part in the break is the inference of Adolf, Owen and Louis; Lude's drugged report credits Sloth with his escape and refers to the explosion; in the V13 fight Melissa sees Sloth use no attack magic and guesses him an enchantment specialist (V13 S27:E000347). Who or what broke the prison is not narrated. | V11 obs. 019, 021, 022; V13 obs. 326 | — | None. | — | OPEN; narrowed |
| SW-P-0062 | V13 reconciliation: the chapter-five girl scorns people who crowd an ice spirit to have the spirit god grant wishes (V13 S17:E000506) and, to Monica's ear, sounds faintly pleased that a foreigner does not know the name Orteria (V13 obs. 114; S17:E000498). V07 told, through Romaria, that Orteria rang the winter chime and received the spirit god's protection and power, that people came to Orteria with petitions, and that men who wanted that power for war tried to capture Orteria (V07 obs. 120; V07 S23:E000335–E000355); V06 calls Orteria the winter spirit who rings the bell (V06 obs. 191). The resonance is recorded; no identity between the girl, Ria and Orteria is stated. | V06 obs. 191; V07 obs. 120; V13 obs. 114, 115 | — | None. | — | OPEN; narrowed |

## 7. Literary form, motifs and evaluation — SW-F

Owns recurring prose/form and ethical-framing patterns that warrant cumulative retrieval.

Fields: feature/domain; textual/formal mechanism; focalization/withholding/reader alignment; Japanese wording/register evidence; recurrence and changed function; affected-person access; evaluative criterion; consequences/tone; strongest rival interpretation; one-off versus promoted reason; linked claims/observations.

A scene's comic tone is distinct from its represented act and normative assessment. Avoid compulsory ethical scoring of every passage. Isolated details without cumulative significance remain in their volume reading.

Records at V01:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0001 | External focalization of power | Monica’s full power is shown through Isabelle, Cyril, Thornley and Louis; her own view narrates fear and small uses. | Reader sees awe others feel and fear she feels. | Repeated “monster” in four viewpoints. | Prologue, chapters 9 and 10, secret episode. | The staircase gives narrator praise in her view, but for a pratfall. | Governs how later power scenes should be read. | 002, 098, 106, 117 |
| SW-F-0002 | Typographic silence | Withheld words printed as dots or dashes. | Erasure shown as erasure. | Cyril’s blanked destination; elided object of his wish; elided dream content. | Chapters 8, 9, 10. | Ordinary ellipsis. | Recurs; links to the title’s silence. | 081, 096, 107 |
| SW-F-0003 | Narrator’s deadpan correction | One-line paragraphs that correct a character’s inference or name an abuse. | Keeps reader outside every character. | “The impressive one was Isabelle”; “abuse”; “human rights”. | Throughout. | Pure joke delivery. | Main evaluative voice of the series so far. | 010, 025, 092 |
| SW-F-0004 | Romance-novel intertext | Characters borrow plots, roles and nicknames from a popular novelist. | Genre self-awareness inside the story. | Cover story; villainess; “ice prince”; alias. | Chapters 1, 3, 8, 10. | Decoration. | Shapes the cover and its irony. | 012, 019, 102 |
| SW-F-0005 | Pet lexicon | Powerful people speak to Monica as an animal to be tamed, fed and disciplined. | Comic surface over asymmetry. | 子リス; taming; owner; reward. | Chapters 4–8, epilogue. | Affectionate teasing. | Central to the Felix relation. | 036, 075, 078, 092 |
| SW-F-0006 | The riddle-song’s series | The same number series serves escape, memory, explanation and punishment. | Ties comic and dark registers. | Pig counts following the sum of the two before. | Chapters 2, 4, 5, 10. | Running gag. | Four functions in one volume. | 014, 037, 049, 109 |
| SW-F-0007 | Three-layer discrepancy | Legend, observers’ misreadings, interior shown side by side. | Reader alone holds all three. | Isabelle’s praise and the narrator’s causes. | Throughout. | — | The volume’s structural engine. | 018, 131 |
| SW-F-0008 | Comedy and harm | Comic register applied to coercion, a blow and a non-consensual kiss. | Harm sometimes registered, the kiss not. | Narrator’s abuse line; paw-pad joke. | Chapters 1, 7, 8. | All harmless play. Criterion: effect on the affected person registered independently of tone. | Normative baseline for later volumes. | 010, 070, 073, 076 |
| SW-F-0009 | Edition-level disclosure order | Frontispieces and character card disclose name, scenes and lines before the text. | Packaging pre-empts prose withholding. | Character card; night-fight caption. | Front matter. | Standard LN packaging. | Disclosure order differs from narrative order. | 124, 130 |

Records at V02:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0010 | Power in Monica’s own viewpoint | Her magic narrated as calculation under constraint; awe kept in others. | Revises SW-F-0001; withholding moves from power to past. | Clock tower; horses; rope; barrier rewrite. | Prologue, chapters 3, 10, 11. | Exceptional scenes. | Changes how power scenes work from V02. | 004, 025, 086 |
| SW-F-0011 | Mirrored scenes | Paired scenes that invert or answer each other. | Reader alone sees both halves. | Dosed tea twice; hidden rescue and spoken name; hard and soft walls. | Chapters 7–8, prologue and 11, 11 and epilogue. | Coincidence. | Structural habit. | 005, 052, 084, 098 |
| SW-F-0012 | 場違い | One word tracks three outsiders and reverses meaning. | Social plot. | Refusal, charge, self-gift. | Prologue, chapter 6. | Common word. | Organizes class theme. | 003, 029, 031 |
| SW-F-0013 | Anonymity resolved by object | An unnamed agent identified by an object, not a name. | Fair-play withholding. | Red jewel, three rivets. | Prologue and chapter 11. | — | Technique for later mysteries. | 080, 111 |
| SW-F-0014 | Disclosure of the past in altered states | Backstory given in memory under stress and in delirium. | Reliability question. | Fire, bottle, poker. | Chapters 4 and 7. | Hallucination. | Governs evidential weight of backstory. | 034, 044, 045 |
| SW-F-0015 | Comedy and harm, V02 | Mercy and revenge played warmly; costs registered in the prose. | Harm to Cyril registered; revenge enjoyed. | Guilt tears; high laugh. | Chapter 8, epilogue. | All harmless. Criterion as SW-F-0008. | Normative continuity. | 052, 098 |
| SW-F-0016 | Performance and roles | Characters act parts: villainess, prince, friend, decoy, transfer student. | Masks within masks. | Isabelle’s lessons; Elliott on actors; Felix’s name. | Throughout. | Genre convention. | Links cover, Felix and Casey. | 055, 062, 116, 119 |

Records at V03:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0017 | Rival’s retrospective prologue | Monica’s origin as a Sage told inside the envious friend’s mind. | Her interior withheld; his self-indictment unintended. | Bernie’s looking away; the curse of the hut. | Prologue; answered in chapters 4–5. | Mere backstory. | Changes how the past is sourced. | 004, 007, 009 |
| SW-F-0018 | Mourning frame | Bells, burned books and the dead recur across Monica’s and Felix’s strands. | Reader alone sees both strands. | The bell lore; the book burned twice. | Chapters 6–11. | Festival colour. | Organizes the climax’s motive. | 066, 088, 105, 108, 109, 113 |
| SW-F-0019 | Masks and the ghost | Disguise as the condition of candour. | Felix’s 僕 and laughter under the mask; Monica’s outreach as a ghost. | Ike; the gatekeeper’s costume. | Chapters 8–11, epilogue. | Romance trope. | Governs the Felix relation. | 078, 087, 100, 122 |
| SW-F-0020 | Repeated lines across viewpoints | A line spoken in one strand is repeated in another. | Links without stating identity. | The page’s line and Felix’s line about value. | Chapters 11 and its continuation. | Coincidence. | Technique of the Felix cluster. | 107, 112 |
| SW-F-0021 | The authoritative wrong verdict | A knowing adult closes the volume with a judgment the reader has seen contradicted. | Dramatic irony against Louis. | Heartless witch; no feeling to expect. | Secret episode. | Louis is right about strangers. | Evaluative pattern. | 130, 131 |

Records at V04:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0022 | Sober retelling | Backstory first given in delirium retold by a narrator. | Reliability raised. | The uncle; the barn. | Prologue. | — | Changes the evidential weight of SW-C-0003. | 001–004 |
| SW-F-0023 | Misread gifts | Objects whose meaning differs between giver and receiver. | Reader sees both meanings. | Rose; necklace; pendant; handkerchief; wish. | Throughout. | Props. | Organizes the volume. | 032, 045, 097, 114, 116 |
| SW-F-0024 | Paired abused children | Monica and Cyril given parallel histories. | Chapters of others’ memories. | Violent men; withheld praise. | Prologue and chapter 7. | Coincidence. | Structural rhyme. | 002, 077 |
| SW-F-0025 | Verdict printed and reversed | Opening plate prints Louis’s verdict; the plot breaks it. | Paratext anticipates; prose refutes. | Plate; chapter 8. | Plate, chapters 4, 8, 9. | — | Evaluative pattern after SW-F-0021. | 050, 096, 124 |
| SW-F-0026 | Hero and constellation | The founding myth frames Felix’s wish. | Felix’s viewpoint withheld. | Ralph; stars. | Chapters 5–6, epilogue. | Festival colour. | Governs SW-C-0038. | 053, 064, 117 |

Records at AFTER04:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0027 | Casebook | Four cases with paired detectives; interludes of origin. | Each case focalizes a different investigator. | Headings; frontispiece album. | Whole book. | Episodic filler. | Organizes the companion. | 038, 074, 105, 140, 163 |
| SW-F-0028 | Charm theory tested | Prologue theory dismissed; every case tests it. | Monica’s rejection then practice. | 「つまりは気分です、気分」 (S12:E000437). | Prologue to epilogue. | Coincidence of motif. | Governs SW-C-0041. | 014, 015, 066, 118, 139, 158 |
| SW-F-0029 | Inventory of kept objects | A drawer of gifts from people she deceives or will leave. | Monica’s view. | The list. | Cases I and IV. | Simple sentiment. | Bears on SW-C-0035. | 067, 149 |
| SW-F-0030 | Power seen by a spirit | Only the spirit and the reader see her power. | Spirit focalization. | 「駄目です、よ」 (S18:E001215). | Cases II, III. | Slapstick. | Governs SW-C-0042. | 092, 095, 116 |

Records at V05:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0031 | The table lesson | Prologue lesson replayed against the protagonist. | Monica’s memory at the moment of loss. | 「勝負はテーブルに着く前から」 (S11:E000261). | Prologue; chapter nine. | Comic prologue. | Governs SW-C-0048. | 005–007, 129 |
| SW-F-0032 | Chime frame | A ritual sound frames vows. | Three focalizers at once. | Chime scenes. | Chapter one; epilogue. | Decoration. | Governs SW-C-0049. | 019–022, 176–180 |
| SW-F-0033 | Separate channel | The largest disclosure printed in images. | Felix’s view. | Image-set prose. | Chapter seven. | Production choice. | Bears on SW-C-0013. | 106 |
| SW-F-0034 | Plate enacted | The plate’s sentence returns at the climax. | Monica. | Plate; chapter ten. | Plate; chapter ten. | — | Pattern after SW-F-0025. | 009, 149 |

Records at V06:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0035 | Anger named | An unnamed feeling named in a later scene and licensed in a third. | Monica; Louis. | 「これは、怒りだ」 (S20:E000112). | Chapters two, eight, ten. | Character growth only. | Governs SW-C-0051. | 064, 154, 184, 185 |
| SW-F-0036 | Help refrain | The request for help returns across focalizers. | Felix; Monica; Cyril; Bartholomeus. | Five scenes. | Chapters five to eleven; epilogue. | Coincidence of phrasing. | Governs SW-C-0052. | 114, 130, 166, 182, 207 |
| SW-F-0037 | Plate assigned | The bilingual plate’s words given later to a character. | Hubert. | Plate; chapter eight. | Plate; chapter eight. | — | Pattern after SW-F-0034. | 011, 156 |
| SW-F-0038 | Traits before names | Figures enter unnamed and are named later. | Bartholomeus; Glen; the narrator. | Red hair, rings, humming; the old man. | Chapters three, four, six, eight; secret episode. | Mystery device. | Bears on SW-C-0055. | 068, 088, 094, 125, 171 |

Records at V07:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0039 | Two halves | The volume turns on one chapter from one secret to another. | Several. | Chapter eight’s two waiting scenes. | Chapter eight. | Episodic accident. | Governs SW-C-0062. | 146, 150 |
| SW-F-0040 | Legend completed | A framed legend completed by its subject’s own account. | Romaria. | Legend; her story. | Chapters four and seven. | — | Bears on SW-C-0061. | 060, 120 |
| SW-F-0041 | Plate assigned | The bilingual plate’s words given to a character. | Yuan. | Plate; epilogue. | Plate; epilogue. | — | Pattern after SW-F-0037. | 007, 222 |
| SW-F-0042 | Names in two tongues | Equivalent names in two languages as a clue. | Monica. | Iris; Bartholomew; Artur. | Chapter thirteen; epilogue. | Incidental. | Bears on SW-C-0058. | 206, 213 |

Records at V08:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0043 | Framed memory | The identity given from inside a dream framed by sleep and waking. | Isaac. | Chapters four and eight. | Chapters four to eight. | — | Governs SW-C-0063. | 097, 176 |
| SW-F-0044 | One secret thrice | The secret as conclusion, memory and consequence. | Several. | Chapters two, four to seven, eight to thirteen. | Whole volume. | — | Governs SW-C-0063. | 040, 097, 203 |
| SW-F-0045 | Document withheld | A document read in the story with its last line withheld from the reader. | Monica. | The diary. | Chapter eleven. | — | Bears on SW-P-0050. | 246, 247 |
| SW-F-0046 | Second reveal | The heroine’s self-revelation answers the hero’s. | Monica. | The epilogue. | Epilogue. | — | Bears on SW-C-0067. | 290, 291 |

Records at V09:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0047 | Trial from both sides | The trial told alternately from the accused and the advocate. | Isaac, Monica. | Chapters five and six. | Chapters five to six. | — | Governs SW-C-0069. | 080, 091 |
| SW-F-0048 | Epigraph assigned | The plate’s words given to the heroine. | Monica. | Plate; chapter six. | Plate; chapter six. | — | Pattern after SW-F-0041. | 004, 099 |
| SW-F-0049 | Coda by time skips | Short scenes across a year closing an arc. | Several. | Chapters nine to twelve. | Chapters nine to the epilogue. | — | Bears on SW-C-0074. | 135, 145, 151 |
| SW-F-0050 | Coffee ending | The opening image of solitude answered by company. | Monica. | Epilogue. | Epilogue. | — | Governs SW-C-0074. | 182 |

Records at EXTRA09:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0051 | Collection by interval | Bonus stories ordered by the main story’s intervals, each chapter labelled. | Several. | Contents; chapter headings. | Whole collection. | — | Governs SW-C-0075. | 014, 036, 109, 130, 156 |
| SW-F-0052 | Frame of new writing | Post-council scenes bracket the school years. | Hilda; Monica. | Prologue; epilogue. | Prologue to secret episode. | — | Governs SW-C-0075. | 002, 166, 172 |
| SW-F-0053 | Motto | "A new land, a new life" printed and narrated. | Monica. | Title page; epilogue. | Title page; epilogue. | — | Bears on SW-C-0075. | 170, 183 |

Records at V10:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0054 | Swapped partners | Usual pairs exchanged for comedy and contrast. | Several. | Chapters three to eight. | Chapters three to eight. | — | Afterword. | 061, 063, 182 |
| SW-F-0055 | Refrain negated | A refrain refused by others and dropped at the end. | Darrell, Rick, Monica. | Chapter seven. | Prologue to chapter eight. | — | Governs SW-C-0079. | 112–114, 133 |
| SW-F-0056 | Plate motto given | The plate’s words spoken by the heroine. | Monica. | Plate; chapter eight. | Plate; chapter eight. | — | Pattern after SW-F-0048. | 004, 122 |

Records at V11:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0057 | Threat frame | A contained plot inside a prologue and epilogue of a larger threat. | The girl. | Prologue; epilogue. | Prologue; epilogue. | — | Pattern after V10. | 018, 218 |
| SW-F-0058 | Regression as backstory | A spell that turns characters’ pasts into present action. | Louis, Monica, Raul. | Chapters six to nine. | Chapters six to nine. | — | Governs SW-C-0088. | 104, 111, 113 |
| SW-F-0059 | Plate motto given | The plate’s words spoken by the heroine. | Monica. | Plate; chapter twelve. | Plate; chapter twelve. | — | Pattern after SW-F-0056. | 004, 201 |

Records at V12:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0060 | Two stories, one spine | Joined side stories with an interlude bearing the larger plot. | Several. | Interlude. | Whole volume. | — | Afterword. | 120, 219 |
| SW-F-0061 | Villainy as protection | Characters play villains to protect others. | Monica, Raul, the Kerbecks. | Chapter thirteen. | Prologue to chapter thirteen. | — | Governs part of SW-C-0090. | 014, 094, 198, 199 |
| SW-F-0062 | Plate motto given | The plate’s words spoken by the heroine. | Monica. | Plate; chapter five. | Plate; chapter five. | — | Pattern after SW-F-0059. | 004, 087 |

Records at ANOTHER-UPPER:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0063 | Frame of results | A prologue of results whose causes the run supplies. | Louis. | Prologue. | Whole book. | — | Governs SW-C-0095. | 006, 011, 012, 031, 210 |
| SW-F-0064 | Epithets as chapter ends | Chapters close on names given or taken. | Louis, Majer. | Chapters 2, 4, 7, 8. | Run. | — | Governs part of SW-C-0098. | 058, 088, 138, 158 |
| SW-F-0065 | Warned from above | A mouthed warning before a teacher’s blow from above, repeated. | Rosalie, MacLaggan, Rutherford. | Chapter 4. | Chapters 4 and 6. | — | Comic refrain. | 069, 124 |

Records at ANOTHER-LOWER:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0066 | Mystery in a romance | A fall, amnesia and a forged note solved by planted clues. | Louis. | Chapter 4. | Chapters 4–10. | — | Governs SW-C-0102. | 075, 084, 086, 118, 136 |
| SW-F-0067 | The voice returned | Refinement as mask, the northern accent as truth. *Qualified at V13, 2026-12-13:* the facts end Rosalie’s misreading; the voice answers the guilt that follows (ANOTHER-LOWER S22:E000684–E000699, E000737–E000753). | Louis, Rosalie. | Chapter 3. | Chapters 3–11. | — | Governs SW-C-0100. | 056, 151, 153 |
| SW-F-0068 | Frame closed | The two volumes close on the frame lines of a boy who becomes a Sage and gains a family. | Narrator. | Upper prologue. | Both volumes. | — | Pattern after SW-F-0063. | 173 |

Records at V13:

| ID | Feature | Mechanism | Focalization and withholding | Wording evidence | Function and recurrence | Rival reading | Promotion reason | Obs. |
|---|---|---|---|---|---|---|---|---|
| SW-F-0069 | Matched titles: what I like | Chapter titles わたしの好きなもの and 僕の好きなもの state a theme carried by three people. | Monica, Isaac, Clifford. | Chapter titles; S14:E000694; S16:E000544. | Chapters two, four, nine and ten. | Comic characterisation only. | Governs SW-C-0105. | 056–059, 098–101, 200–202, 240 |
| SW-F-0070 | Feeling as equation | Emotion rendered as an unsolved problem, a formula and a completed equation. | Monica. | S22:E001264; obs. 090, 102. | Chapters one to the interlude. | Comic habit without bearing. | Governs SW-C-0106; continues V12 obs. 069. | 090, 102, 245, 263 |
| SW-F-0071 | Plate motto given | The plate's words are spoken by the heroine in chapter seven. | Monica. | Plate; S19:E000345. | Plate; chapter seven. | — | Continues SW-F-0062. | 004, 152 |
| SW-F-0072 | Comic coercion with a marked motive | Coercion played for comedy while the narration marks the coercer's motive. | Melissa; Clifford. | Frontispiece S04; obs. 293. | Chapters eleven to the epilogue. | Endorsement of coercion. | Bears on SW-C-0016. | 003, 286–293, 307 |
| SW-F-0073 | Dramatic irony across a prologue | The prologue gives the reader what a character does not know, for the length of the volume. | Bartholomeus; Karina. | Prologue; chapters five and eight. | Prologue to chapter ten. | — | Governs SW-C-0108. | 007–012, 109, 176, 189 |
| SW-F-0074 | Echoed lines | A phrase passes between characters or from legend to act: "ice that does not melt"; a "noisy night". | Several. | S22:E001619, S24:E000412; S24:E000530, S26:E000408. | Chapters ten to thirteen. | Coincidence. | Links the legend to Cyril's gift and the knights to Michel. | 251, 277, 280, 322 |
| SW-F-0075 | Open ending mid-fight, with bathos | The volume ends in the middle of the climax, on the heroine biting her tongue. | Melissa. | S27:E000651. | Epilogue; a first for the arc. | — | Structural change from V10 to V12. | 356, 357, 371 |
| SW-F-0076 | Narratorial counterfactual | The narrator states that rejecting a divination changed a character's future. | Cyril. | Obs. 313; card. | Chapter twelve; card. | — | Comic fate device. | 312, 313, 368 |
| SW-F-0077 | Pronoun orthography as identity | Homophonous pronouns split by script (ぼく, 僕, ボク; あたし, アタシ); ぼく used only by the ice-spirit girl. | Reader-directed; invisible in performance. | S17:E000760; S25:E000562. | Whole volume. | Editorial convention. | Carries the Ria thread before any statement. | 373 |
| SW-F-0078 | Verbal rhyme across unknowing speakers | Isaac's and Monica's 最低 for the same sin of jealousy. | Each in private. | S16:E000038; S22:E001162. | Chapters four and ten. | An ordinary word. | Links the triangle's silences. | 086, 243 |
| SW-F-0079 | Relay focalization | Secrets split between focalizers so that only the reader holds both halves. | Some twenty focalizers. | S20:E000559; S20:E001066. | Whole volume. | Episodic habit. | The volume's main engine of irony. | 176, 189, 329 |
| SW-F-0080 | Setup and payoff of an identity test | Nero's rule that spirits do not bleed decides the epilogue's unmasking. | Isaac (setup), Melissa (payoff). | S24:E000208; S27:E000546. | Chapters eleven and epilogue. | — | Fair-play disclosure. | 273, 352 |
| SW-F-0081 | Boxes that will not open | The emperor's broken treasure and Theodore's sealed box. | Karina; Sloth. | S11:E000331; S25:E000540. | Prologue; chapter twelve. | Coincidence. | Motif echo only; no identity. | 011, 298 |
| SW-F-0082 | Mirrored guides | Lana leads Monica to her likes; Melissa, the coercive mirror, leads her to a permission. | Monica. | S14:E000680; S25:E000346. | Chapters one, two, eleven and twelve. | Genre furniture. | Structures the naming arc. | 041, 058, 291 |
| SW-F-0083 | Misread relationships | "Lovers' quarrel" three times over violence; sisters; maid; servant. | Bystanders. | S18:E000157; S27:E000468. | Whole volume. | — | Comic engine of misrecognition. | 129, 285, 350 |
| SW-F-0084 | Attachment to things made | Kollwitz's lace daughters, Karina's indifference, Lana's showing-off, the lace that eats its robe. | Several. | S11:E000231; S21:E000189. | Prologue to chapter nine. | — | Maps craft onto relational style. | 006, 009, 195, 201 |
| SW-F-0085 | An absent friend's habits spread | Glen's vow ritual, high-five and meat creed live on in others. | Monica, Lana, Isaac. | S17:E000578; S19:E000677. | Several chapters. | — | Off-stage presence. | 116, 159 |
| SW-F-0086 | Protective concealment | Most secrets shield another person; Veronica and Cyril the exceptions. | Several. | S23:E000496; S20:E000839. | Whole volume. | — | The subtitle's ethic. | 060, 183, 265, 385 |
| SW-F-0087 | Petition, vow and action | Prayer at the chime, vows at it, and Isaac's "prayer alone achieves nothing". | The girl; Monica; Isaac. | S17:E000506; S17:E000536; S23:E000545. | Chapters five and the interlude. | — | Sets the ice spirit's contempt against human resolve. | 115, 116, 267 |
| SW-F-0088 | Frontispieces and clothing | Caption-card frontispiece for a returning figure; Monica's civilian silhouette held, the dress-robe once; dress as being chosen for. | Visual channel. | S02; S22:E000817; S21:E000472. | Frontispieces; images. | Commercial convention. | The visual argument of a clothing volume. | 001, 044, 200, 235 |
| SW-F-0089 | What is not pictured | The antagonists have no images; eyes hidden by lenses, glare or hair mark concealment. | Visual channel. | S36; p055, p287. | Whole image set. | Budget and convention. | Keeps two pale-gold ice spirits visually unfixed. | 061, 306 |
| SW-F-0090 | Written traces and copies | Signatures, letters and handwriting identify people; copies as forgery, tribute or disguise. | Several. | S20:E000557; S16:E000640; S11:E000327. | Whole volume. | Coincidence. | Craft volume's epistemics. | 011, 103, 176, 198 |

## 8. Reconstruction readiness — SW-RD

Owns local, domain-specific readiness decisions, not operational model rules or global grades.

Fields: local identity; continuity/state/source boundary; requested output tier/domain; readiness state; evidence variety/ordinary/recipient coverage; affirmative limitations; missing evidence; held-out/prospective test route; actual results; restrictions/abstentions; reviewer/date; existing model/evidence path only when created; prior decision/revision route.

Readiness vocabulary and tier criteria come from [the character method](../00%20Frameworks%20and%20Methods/SW_CHARACTER_RECONSTRUCTION_METHOD.md). Absence of evidence and affirmative negative evidence are separately recorded. No character is assessed in this bootstrap.

Records at V01. These are evidence reviews made under the character method after V01 closure, not models. No recognition profile, domain model, fuller reconstruction or synthetic dialogue exists; no rule IDs exist; no test has been run; no tier is awarded. Global capability assessment remains with the designated curation process and is not touched. Reviewer: the V01 sequential integrator, 2026-10-14.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0001 | sw.monica; V01 exit | Recognition profile | UNASSESSED. Evidence inventory appears adequate for a future assessment. | Ordinary life, crisis, study, work; at least eight recipients with contrasting speech; consistent fluency conditions; self-report against conduct; counterevidence recorded. | Key past withheld; much of her interior comic in register. | Speech with strangers beyond the school’s first week; reaction to disclosure. | Freeze anchors before V02; check against V02 ordinary scenes. | No profile may be drafted without separate authorization. |
| SW-RD-0002 | sw.monica; V01 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | As above. | Single volume; romance, politics, family and formal Sage duty barely sampled. | Longitudinal transitions; domains above. | Later volumes. | — |
| SW-RD-0003 | sw.felix; V01 exit | Any tier | INSUFFICIENT_EVIDENCE | Public scenes, three private scenes, two outside judgments. | Affirmative limitation: his motives are deliberately withheld and his public statements are shown to be unreliable. | His wish; the duke’s hold; his nights. | Later disclosure. | Public behaviour must not be taken as interior evidence. |
| SW-RD-0004 | sw.cyril; V01 exit | Any tier | INSUFFICIENT_EVIDENCE | Rich interior in two scenes; consistent public conduct; recipient contrast between Felix and Monica. | Few ordinary scenes. | Ordinary life; family scenes. | Later volumes. | — |
| SW-RD-0005 | sw.louis; V01 exit | Any tier | INSUFFICIENT_EVIDENCE | Coercive public scenes; candid private scene; domestic glimpse. | Only one private scene. | Professional and family conduct. | Later volumes. | — |
| SW-RD-0006 | sw.nero; V01 exit | Any tier | INSUFFICIENT_EVIDENCE | Frequent dialogue with Monica; one scene with Felix. | Nature undisclosed. | Origin and limits. | Later disclosure. | — |
| SW-RD-0007 | sw.isabelle, sw.lana; V01 exit | Any tier | INSUFFICIENT_EVIDENCE | Several scenes each. | Thin interiors. | Viewpoint scenes. | Later volumes. | Keep explicitly thin. |
| SW-RD-0008 | All other V01 identities | Any tier | INSUFFICIENT_EVIDENCE | One to three scenes each. | Thin. | — | — | Keep explicitly thin. |

Records at V02, reviewer the V02 sequential integrator, 2026-10-14. Evidence reviews only; no model, profile, dialogue or tier.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0009 | sw.monica; V02 exit | Recognition profile | UNASSESSED. Evidence now spans two volumes, many recipients, ordinary life, crisis, negotiation and disclosed history. | Adequate for a future assessment. | Key history from delirium; romance absent. | Formal Sage duties among peers; family. | Hold-out scenes from a later volume. | No profile without separate authorization. |
| SW-RD-0010 | sw.monica; V02 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | As above. | Two volumes; politics and romance thin. | Longitudinal transitions. | Later volumes. | — |
| SW-RD-0011 | sw.felix; V02 exit | Any tier | INSUFFICIENT_EVIDENCE | Rich private scenes added. | Affirmative limitation: identity cluster unexplained; public statements unreliable. | Disclosure of SW-C-0022 matters. | Later disclosure. | Public behaviour is not interior evidence. |
| SW-RD-0012 | sw.cyril, sw.louis, sw.elliott, sw.casey, sw.lana, sw.claudia, sw.isabelle and all other identities; V02 exit | Any tier | INSUFFICIENT_EVIDENCE | Cyril, Louis, Elliott and Lana gained viewpoint scenes. | Casey removed from the school. | More ordinary scenes. | Later volumes. | Keep thin entries thin. |

Records at V03, reviewer the V03 sequential integrator, 2026-10-14. Evidence reviews only; no model, profile, dialogue or tier.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0013 | sw.monica; V03 exit | Recognition profile | UNASSESSED. Evidence spans three volumes, a retrospective outside view, sustained declaration, mourning and combat. | Adequate for a future assessment. | Her past is mostly sourced through others’ memories and delirium. | Sage duty among peers; family. | Hold-out scenes from a later volume. | No profile without separate authorization. |
| SW-RD-0014 | sw.monica; V03 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | As above. | Romance, politics and family still thin. | Longitudinal transitions. | Later volumes. | — |
| SW-RD-0015 | sw.felix; V03 exit | Any tier | INSUFFICIENT_EVIDENCE | Extensive private scenes, a persona, a dream. | Affirmative limitation: identity cluster unexplained and extended; persona and role statements unreliable as interior evidence. | Disclosure of SW-C-0022 matters. | Later disclosure. | Public and persona behaviour are not interior evidence. |
| SW-RD-0016 | sw.bernie, sw.louis, sw.mary, sw.elliott, sw.lana and all other identities; V03 exit | Any tier | INSUFFICIENT_EVIDENCE | Bernie, Louis, Mary, Elliott and Bartholomeus gained viewpoint scenes. | Most new identities appear in one volume. | More ordinary scenes. | Later volumes. | Keep thin entries thin. |

Records at V04, reviewer the V04 sequential integrator, 2026-10-14. Evidence reviews only.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0017 | sw.monica; V04 exit | Recognition profile | UNASSESSED. Four volumes, a sober childhood account, combat, social initiative and attachment. | Adequate for a future assessment. | Her inner life after leaving the school untested. | Family life with Hilda; Sage duties. | Hold-out scenes. | No profile without authorization. |
| SW-RD-0018 | sw.monica; V04 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | As above. | Romance absent; politics thin. | Longitudinal transitions. | Later volumes. | — |
| SW-RD-0019 | sw.felix; V04 exit | Any tier | INSUFFICIENT_EVIDENCE | Private attachment and wish stated. | Affirmative limitation: identity cluster unexplained; wish’s meaning withheld. | SW-C-0022 disclosures. | Later disclosure. | Persona and public behaviour are not interior evidence. |
| SW-RD-0020 | sw.cyril and all other identities; V04 exit | Any tier | INSUFFICIENT_EVIDENCE | Cyril’s history and viewpoint scenes now substantial. | Cyril’s feeling unnamed by himself. | His own account. | Later volumes. | Keep thin entries thin. |

Records at AFTER04, reviewer the AFTER04 sequential integrator, 2026-10-14. Evidence reviews only.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0021 | sw.monica; AFTER04 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Ordinary-time conduct added: gifts, thanks, small lies. | Comic register; romance absent. | Longitudinal transitions. | Later volumes. | — |
| SW-RD-0022 | sw.felix; AFTER04 exit | Any tier | INSUFFICIENT_EVIDENCE | Ike in daylight; childhood interlude. | Affirmative limitation: identity cluster unexplained. | SW-C-0022 disclosures. | Later disclosure. | Persona and public behaviour are not interior evidence. |
| SW-RD-0023 | sw.cyril, sw.elliott and all other identities; AFTER04 exit | Any tier | INSUFFICIENT_EVIDENCE | Origins for Cyril, Elliott, Glen, Isabelle. | Retrospective scenes are brief. | Present-time conduct. | Later volumes. | Keep thin entries thin. |

Records at V05, reviewer the V05 sequential integrator, 2026-10-14. Evidence reviews only.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0024 | sw.monica; V05 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Public persona as the Witch; accusation; goal change. | Silence imposed by disguise. | Longitudinal transitions. | Later volumes. | — |
| SW-RD-0025 | sw.felix; V05 exit | Any tier | INSUFFICIENT_EVIDENCE | Private viewpoint on the Witch and on Clockford. | Affirmative limitation: identity cluster unexplained. | SW-C-0022 disclosures. | Later disclosure. | Persona and public behaviour are not interior evidence. |
| SW-RD-0026 | sw.nero and all other identities; V05 exit | Any tier | INSUFFICIENT_EVIDENCE | Nero’s nature disclosed. | Nero’s viewpoint absent. *Corrected 2026-12-06:* the premise was wrong when written: Nero focalizes short segments in V01 (S24:E000016–E000172) and V02 (S22:E000378–E000408), and later in IV -after-, IX -extra-, V08, V09, V10 and V13 (the readings' scene tables). The gap is a short viewpoint, not an absent one. The evidence status and the absence of a tier are unchanged. | Own account. | Later volumes. | Keep thin entries thin. |

Records at V06, reviewer the V06 sequential integrator, 2026-10-14. Evidence reviews only.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0027 | sw.monica; V06 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Anger named; two selves; inquiry advanced. | Help refused. | Longitudinal transitions. | Later volumes. | — |
| SW-RD-0028 | sw.felix; V06 exit | Any tier | INSUFFICIENT_EVIDENCE | Private viewpoint on Monica and on means. | Affirmative limitation: identity cluster unexplained. | SW-C-0022 disclosures. | Later disclosure. | Persona and public behaviour are not interior evidence. |
| SW-RD-0029 | all other identities; V06 exit | Any tier | INSUFFICIENT_EVIDENCE | New Sages and spirits on stage. | Thin. | Own accounts. | Later volumes. | Keep thin entries thin. |

Records at V07, reviewer the V07 sequential integrator, 2026-10-14. Evidence reviews only.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0030 | sw.monica; V07 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Help asked; wish to know; withheld conclusion. | Interior conclusion unspoken. | Longitudinal transitions. | Later volumes. | — |
| SW-RD-0031 | sw.felix; V07 exit | Any tier | INSUFFICIENT_EVIDENCE | Others’ accounts of his past. | Affirmative limitation: identity cluster unexplained. | SW-C-0022, SW-C-0058 disclosures. | Later disclosure. | Persona and public behaviour are not interior evidence. |
| SW-RD-0032 | all other identities; V07 exit | Any tier | INSUFFICIENT_EVIDENCE | New households and spirits on stage. | Thin. | Own accounts. | Later volumes. | Keep thin entries thin. |

Records at V08, reviewer the V08 sequential integrator, 2026-10-14. Evidence reviews only.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0033 | sw.monica; V08 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Choice of rescue; bargain; reveal. | The outcome withheld. | Longitudinal transitions. | Later volumes. | — |
| SW-RD-0034 | sw.felix (Isaac Walker); V08 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Own memory of ten years; present conduct. | Identity now disclosed; misunderstanding withheld. | Response to the diary. | Later volumes. | The persona is evidence of performance, not interior. |
| SW-RD-0035 | all other identities; V08 exit | Any tier | INSUFFICIENT_EVIDENCE | Clockford in his own viewpoint briefly. | Thin. | Own accounts. | Later volumes. | Keep thin entries thin. |

Records at V09, reviewer the V09 sequential integrator, 2026-10-14. Evidence reviews only.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0036 | sw.monica; V09 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | A completed arc of disposition change. | Her feelings toward others unstated. | Longitudinal transitions to V09. | Later volumes. | — |
| SW-RD-0037 | sw.felix (Isaac Walker); V09 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Memory, release and a new pursuit. | The new phase thin. | Later volumes. | Later volumes. | — |
| SW-RD-0038 | all other identities; V09 exit | Any tier | INSUFFICIENT_EVIDENCE | Coda sketches. | Thin. | Own accounts. | Later volumes. | Keep thin entries thin. |

Records at EXTRA09, reviewer the EXTRA09 sequential integrator, 2026-10-14. Evidence reviews only.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0039 | sw.monica; EXTRA09 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | States across the whole span, early and late. | Her inner life after the move thin. | Longitudinal transitions to EXTRA09. | Later volumes. | — |
| SW-RD-0040 | sw.cyril; EXTRA09 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Past and private conduct enlarged. | His view of Monica unstated. | Later volumes. | Later volumes. | — |
| SW-RD-0041 | all other identities; EXTRA09 exit | Any tier | INSUFFICIENT_EVIDENCE | Vignettes. | Thin. | Own accounts. | Later volumes. | Keep thin entries thin. |

Records at V10, reviewer the V10 sequential integrator, 2026-10-14. Evidence reviews only.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0042 | sw.monica; V10 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | A new phase begun. | Thin. | Longitudinal transitions to V10. | Later volumes. | — |
| SW-RD-0043 | sw.felix (Isaac Walker); V10 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Two lives shown. | Thin. | Later volumes. | Later volumes. | — |
| SW-RD-0044 | all other identities; V10 exit | Any tier | INSUFFICIENT_EVIDENCE | Arc figures. | Thin. | Own accounts. | Later volumes. | Keep thin entries thin. |

Records at V11, reviewer the V11 sequential integrator, 2026-10-14. Evidence reviews only.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0045 | sw.monica; V11 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Mastery examined. | Thin. | Longitudinal transitions to V11. | Later volumes. | — |
| SW-RD-0046 | sw.felix (Isaac Walker); V11 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Politics and apprenticeship shown. | Thin. | Later volumes. | Later volumes. | — |
| SW-RD-0047 | all other identities; V11 exit | Any tier | INSUFFICIENT_EVIDENCE | Arc figures. | Thin. | Own accounts. | Later volumes. | Keep thin entries thin. |

Records at V12, reviewer the V12 sequential integrator, 2026-10-14. Evidence reviews only.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0048 | sw.monica; V12 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Feelings begun, unnamed. | Thin. | Longitudinal transitions to V12. | Later units. | — |
| SW-RD-0049 | sw.felix (Isaac Walker); V12 exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Love and loss stated. | Thin. | Later units. | Later units. | — |
| SW-RD-0050 | all other identities; V12 exit | Any tier | INSUFFICIENT_EVIDENCE | Arc figures. | Thin. | Own accounts. | Later units. | Keep thin entries thin. |

Records at ANOTHER-UPPER, reviewer the -another- (upper) sequential integrator, 2026-10-14. Evidence reviews only.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0051 | sw.louis; ANOTHER-UPPER exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Boyhood and school years supplied. | Thin. | The lower volume; longitudinal transitions. | Later units. | — |
| SW-RD-0052 | sw.rosalie; ANOTHER-UPPER exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | School years and choice. | Thin. | Later units. | Later units. | — |
| SW-RD-0053 | all other identities; ANOTHER-UPPER exit | Any tier | INSUFFICIENT_EVIDENCE | Prequel figures. | Thin. | Own accounts. | Later units. | Keep thin entries thin. |

Records at ANOTHER-LOWER, reviewer the -another- (lower) sequential integrator, 2026-10-14. Evidence reviews only.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0054 | sw.louis; ANOTHER-LOWER exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Prequel arc complete. | Thin for adult self-representation outside the prequel. | Longitudinal transitions. | Synthesis. | — |
| SW-RD-0055 | sw.rosalie, sw.glen; ANOTHER-LOWER exit | Domain-bounded model | INSUFFICIENT_EVIDENCE | Origins supplied. | Thin. | Synthesis. | Synthesis. | — |
| SW-RD-0056 | all other identities; ANOTHER-LOWER exit | Any tier | INSUFFICIENT_EVIDENCE | Prequel figures. | Thin. | Own accounts. | Synthesis. | Keep thin entries thin. |

Records at completion, from the [reconstruction-readiness assessment](../09%20Reconstruction%20Readiness/SW_RECONSTRUCTION_READINESS_ASSESSMENT.md), reviewer the sequential integrator, 2026-10-14. Evidence reviews only: no model, rule, profile or synthetic dialogue exists, no test has been run, and BOUNDED_PROVISIONAL and DOMAIN_READY are not awarded. States A to C are defined per subject in the assessment's section 3.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0057 | sw.monica; states A to C, completion | Recognition profile | UNASSESSED. Evidence would support drafting and testing a profile per state. | Interior in every unit; twelve recipients; speech, silence and address recorded. *Corrected at V13, 2026-12-13:* interior in V01 to V12, AFTER04 and EXTRA09. A search of the two -another- volumes found none. | Comic register of interior; unnamed feeling at V12. | Adult speech with strangers. | Retrospective reproduction frozen at V08; negative-constraint checks. | No profile without separate authorization. |
| SW-RD-0058 | sw.monica; A (school and mission), C (professional magic and teaching) | Domain-bounded model | UNASSESSED | Varied scenes, ordinary behaviour, recipient contrast, counterevidence. | As SW-RD-0057. | Ordinary detail in AFTER04 and EXTRA09 not fully sampled. | As SW-RD-0057; recipient contrasts. | Named contexts only. |
| SW-RD-0059 | sw.monica; any state, intimacy and court politics; and across states | Domain-bounded model; fuller reconstruction | INSUFFICIENT_EVIDENCE | Thin for these domains. | Feelings left unnamed (SW-C-0093); no diagnosis. | Intimacy; court politics; adult life past one year. | Later units. | Must not name what the text leaves unnamed. |
| SW-RD-0060 | sw.felix (Isaac Walker); A as persona, B, C | Recognition profile; domain-bounded model for C (apprenticeship, politics) | UNASSESSED | Public conduct and two registers; interior from V08. | Persona statements unreliable by design (SW-RD-0003). | Ordinary life in A from his viewpoint. | Frozen boundary at V08; leakage checks across it. | State A models observable conduct only. |
| SW-RD-0061 | sw.felix (Isaac Walker); A interior, and across states | Domain-bounded model; fuller reconstruction | INSUFFICIENT_EVIDENCE | Interior before V08 withheld. | Motives withheld by design; the prophecy open (SW-P-0066). | Adult life after V12. | Later units. | No later knowledge in earlier states. |
| SW-RD-0062 | sw.louis; A to C; and B (Corps, selection, courtship) | Recognition profile; domain-bounded model | UNASSESSED | Inside view in the prequel; voice and register well recorded; eleven recipients. | Violence uncondemned; must be neither softened nor endorsed. | — | Prequel-frozen model against numbered-track conduct, labelled retrospective. | Prequel states know nothing of the numbered track. |
| SW-RD-0063 | sw.louis; C interior, and across states | Domain-bounded model; fuller reconstruction | INSUFFICIENT_EVIDENCE | Numbered-track view mostly external. | — | Adult interior; the years before V01. *Corrected at V13, 2026-12-13:* “the years” is too long. The text’s round dates make the time between the prequel’s end and V01 about a year, or a year and a half (ANOTHER-LOWER S24:E000039; AFTER04 S12:E000018, E000110), and some scenes of it are told. | Later units. | Bridge between B and C is inference. |
| SW-RD-0064 | sw.cyril; A to C; and A to B (council and school) | Recognition profile; domain-bounded model | UNASSESSED | Sustained interior; family and council scenes; recipient contrast. | Mirror visible mainly to the reader (SW-C-0037). | Adult role after graduation. | Frozen boundary at V09; recipient contrasts. | No knowledge of Monica's history beyond what he is shown learning. |
| SW-RD-0065 | sw.cyril; intimacy, and across states | Domain-bounded model; fuller reconstruction | INSUFFICIENT_EVIDENCE | Thin for intimacy. | Feeling unnamed; he cannot read his own heart (SW-C-0093). | Later units. | Later units. | Must not name the feeling. |
| SW-RD-0066 | all other identities; completion | Any tier | INSUFFICIENT_EVIDENCE | Arc and prequel figures. | Several hold withheld knowledge. | Sustained interiors. | Later units. | Keep thin entries thin. |

Records at V13, reviewer the V13 principal analyst, 2026-12-06. Evidence reviews only.

| ID | Identity; state boundary | Tier considered | Readiness state | Evidence variety | Affirmative limitations | Missing evidence | Test route | Restrictions |
|---|---|---|---|---|---|---|---|---|
| SW-RD-0067 | sw.monica; V13 exit | Domain-bounded model (intimacy) | INSUFFICIENT_EVIDENCE | Her feeling named, verified and hidden; a request; self-persuasion about the embrace. *Corrected at V13, 2026-12-13:* not verified. She accepts the name first and then sets out to check it (V13 S23:E000400–E000424). | One unit of named feeling; her own words are few. | Later units. | Later units. | Name the feeling as V13 names it; do not extend it to Cyril. |
| SW-RD-0068 | sw.felix (Isaac Walker); V13 exit | Domain-bounded model (household, preference) | INSUFFICIENT_EVIDENCE | Recovered preferences; household ritual; interior fear and resolve. | His plan withheld (SW-P-0078). | Later units. | Later units. | — |
| SW-RD-0069 | sw.cyril; V13 exit | Domain-bounded model; fuller reconstruction | INSUFFICIENT_EVIDENCE | The father's name and the bar; protective anger; the embrace under a drug. | Feeling unnamed (SW-C-0093). | Later units. | Later units. | Must not name the feeling. |
| SW-RD-0070 | sw.lana; V13 exit | Recognition profile; domain-bounded model (commerce, friendship) | UNASSESSED. Evidence now varies across work, friendship, family pressure, rival suitors and recipients. | Interior in several chapters; speech to Monica, Warren, Pollock, Clifford, Rick, Isaac and Claudia. | Much interior is Monica's view of her; the father is off stage. | Adult life outside the company. | Recipient contrasts within V13. | No profile without separate authorization. |
| SW-RD-0071 | all other identities; V13 exit | Any tier | INSUFFICIENT_EVIDENCE | New figures: Clifford, Bartholomeus, Karina, Sloth's house. *Corrected at V13, 2026-12-13:* Bartholomeus is not a new figure; he has been on stage since V03. V13 adds scenes for him. | Thin. | Own accounts. | Later units. | Keep thin entries thin. |

## 9. Unit closure and acceptance — SW-U

Owns cumulative transaction bookkeeping separately from claims.

*Claim-review receipt, from 2026-10-14.* For every unit closed after the claims split, the unit record also states the claim review: the claim set reviewed (for example "SW-C-0001 to SW-C-0104"), the review boundary, and the exceptions, meaning each claim that received a revision event, with its event ID. A routine review with no material bearing, or with relevant evidence and no change, writes no revision event; this receipt records it. The rule and the receipts for units closed before the split are in the [claims and revisions ledger](SW_CLAIMS_AND_REVISIONS_LEDGER.md), sections 3 and 6.

Fields: witness/unit; source lock and locator fidelity state; admitted prose/image/paratext coverage independently; inspection completed; semantic review/acceptance state; each typed responsibility's update IDs or no-material-update rationale; exit freeze; durable/committed closure reference; remaining mandatory/optional evidence; publication/audit routes.

At initialization no numbered volume, supplement, or web unit was closed. Repository-wide publication facts belong to the entrypoint/actual Git workflow; this ledger links their receipts without guessing.

Records at V01:

| Field | SW-U-V01 |
|---|---|
| Witness and unit | `SW-LNJP-V01`, Japanese LN Volume 01. |
| Source lock and locator fidelity | Byte-locked; original local locator package recovered and its six inner seals verified 2026-10-14; every quoted fragment and cited locator in the reading verified against the sealed block map. |
| Prose coverage | Complete: prologue, ten chapters, epilogue, in-volume secret episode. |
| Image coverage | Complete: all 24 image resources viewed, including frontispieces, story illustrations and the four character-reference pages. |
| Paratext coverage | Complete: contents, credits, afterword, colophon, notices, jacket. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review including later-knowledge leakage check; owner semantic acceptance not claimed. |
| SW-S | SW-S-0001 to SW-S-0024. |
| SW-R | SW-R-0001 to SW-R-0022. |
| SW-K | SW-K-0001 to SW-K-0020. |
| SW-W | SW-W-0001 to SW-W-0024. |
| SW-C / SW-CR | SW-C-0001 to SW-C-0018; no revision events because no predecessors existed. |
| SW-P | SW-P-0001 to SW-P-0012, all OPEN; no predictions. |
| SW-F | SW-F-0001 to SW-F-0009. |
| SW-RD | SW-RD-0001 to SW-RD-0008, evidence reviews only. |
| Exit freeze | `SW-FR-V01-EXIT` in the reading’s section 10. |
| Durable closure | The commit that adds the V01 reading and this record; its identity and CI receipts are in Git history, not here. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | Publisher-original EPUB comparison; printed pagination; web and companion comparisons, each requiring authorization. |
| Architecture review | First closed-volume review recorded in the synthesis architecture; one master ledger remains adequate; no split. |
| Editorial revision | 2026-10-14: reading version 1.1 named-subject and referential-clarity repair, with one recorded erratum aligning the synopsis to SW-C-0009; no claim, observation, locator, quotation or freeze changed; two ledger cells in SW-S identities and SW-R-0013 clarified from “his spirit” to Wildianu. See the V01 named-subject editorial audit. |

Records at V02:

| Field | SW-U-V02 |
|---|---|
| Witness and unit | `SW-LNJP-V02`, Japanese LN Volume 02. |
| Source lock and locator fidelity | Byte-locked 2026-10-14 in the source lock register; package built with the generalized driver; every quoted fragment and cited locator in the reading verified against the sealed block map. |
| Prose coverage | Complete: prologue, eleven chapters with continuation, epilogue, secret episode. |
| Image coverage | Complete: all 29 image resources accounted for; every admitted image viewed; preview images excluded. |
| Paratext coverage | Complete: contents, credits, afterword, colophon, notices, jacket; publisher preview excluded. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review with leakage check and name-and-reference check; owner acceptance not claimed. |
| SW-S | SW-S-0025 to SW-S-0044. |
| SW-R | SW-R-0023 to SW-R-0042. |
| SW-K | SW-K-0021 to SW-K-0034. |
| SW-W | SW-W-0025 to SW-W-0040. |
| SW-C / SW-CR | SW-C-0019 to SW-C-0026; SW-CR-0001 to SW-CR-0018 on all V01 claims. |
| SW-P | SW-P-0013 to SW-P-0020 added; twelve statuses noted; no predictions. |
| SW-F | SW-F-0010 to SW-F-0016. |
| SW-RD | SW-RD-0009 to SW-RD-0012, evidence reviews only. |
| Exit freeze | `SW-FR-V02-EXIT` in the reading’s section 10. |
| Durable closure | The commit that adds the V02 reading and these records; receipts in Git history. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | Publisher-original comparison; printed pagination; web comparison. |
| Architecture review | Not due: no supplemental admission, no ledger pressure; recorded as reviewed in the architecture at V02. |

Records at V03:

| Field | SW-U-V03 |
|---|---|
| Witness and unit | `SW-LNJP-V03`, Japanese LN Volume 03. |
| Source lock and locator fidelity | Byte-locked 2026-10-14 in the source lock register; package built with the generalized driver; every quoted fragment and cited locator in the reading verified against the sealed block map. |
| Prose coverage | Complete: prologue, eleven chapters with continuation, epilogue, secret episode. |
| Image coverage | Complete: all 31 image resources accounted for; every admitted image viewed; preview images excluded. |
| Paratext coverage | Complete: contents, credits, afterword, colophon, notices, jacket (viewed after reading); publisher preview excluded, with incidental on-screen display recorded. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review with leakage check and name-and-reference check; owner acceptance not claimed. |
| SW-S | SW-S-0045 to SW-S-0064. |
| SW-R | SW-R-0043 to SW-R-0058. |
| SW-K | SW-K-0035 to SW-K-0045. |
| SW-W | SW-W-0041 to SW-W-0054. |
| SW-C / SW-CR | SW-C-0027 to SW-C-0034; SW-CR-0019 to SW-CR-0044 on all earlier claims. |
| SW-P | SW-P-0021 to SW-P-0026 added; two retired with reason; statuses noted; no predictions. |
| SW-F | SW-F-0017 to SW-F-0021. |
| SW-RD | SW-RD-0013 to SW-RD-0016, evidence reviews only. |
| Exit freeze | `SW-FR-V03-EXIT` in the reading’s section 10. |
| Durable closure | The commit that adds the V03 reading and these records; receipts in Git history. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | Publisher-original comparison; printed pagination; web comparison. |
| Architecture review | Not due: no supplemental admission; one master ledger remains adequate; recorded as reviewed in the architecture at V03. |

Records at V04:

| Field | SW-U-V04 |
|---|---|
| Witness and unit | `SW-LNJP-V04`, Japanese LN Volume 04. |
| Source lock and locator fidelity | Byte-locked 2026-10-14; package built with the generalized driver; every quoted fragment and cited locator verified. |
| Prose coverage | Complete: prologue, eleven chapters with continuation, epilogue, secret episode. |
| Image coverage | Complete: all 32 image resources accounted for; every admitted image viewed; preview images excluded. |
| Paratext coverage | Complete: contents, credits, afterword, advertisement, colophon, notices, jacket; preview excluded. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review with leakage and name-and-reference checks; owner acceptance not claimed. |
| SW-S | SW-S-0065 to SW-S-0084. |
| SW-R | SW-R-0059 to SW-R-0074. |
| SW-K | SW-K-0046 to SW-K-0057. |
| SW-W | SW-W-0055 to SW-W-0066. |
| SW-C / SW-CR | SW-C-0035 to SW-C-0040; SW-CR-0045 to SW-CR-0078, two with correction. |
| SW-P | SW-P-0027 to SW-P-0032 added; five retired with reason; statuses noted. |
| SW-F | SW-F-0022 to SW-F-0026. |
| SW-RD | SW-RD-0017 to SW-RD-0020. |
| Exit freeze | `SW-FR-V04-EXIT` in the reading’s section 10. |
| Durable closure | The commit that adds the V04 reading and these records. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | Publisher-original comparison; printed pagination; web comparison. |
| Architecture review | Required before IV -after- is admitted; recorded in the architecture with the companion’s admission. |

Records at AFTER04:

| Field | SW-U-AFTER04 |
|---|---|
| Witness and unit | `SW-LNJP-AFTER04`, the Japanese companion IV -after-, a supplemental unit admitted after V04. |
| Source lock and locator fidelity | Byte-locked 2026-10-14; publisher-layout witness with a recorded packaging deviation; package built with the revised generalized driver; every quoted fragment and cited locator verified. |
| Prose coverage | Complete: prologue, five interludes, four cases, epilogue, secret episode. |
| Image coverage | Complete: 31 of 36 image resources viewed; the four preview images and the store image not viewed. |
| Paratext coverage | Complete: contents, credits, character reference, afterword, colophon, notices, jacket; preview excluded. |
| Placement | Story-level check in the reading’s section 10: every case inside the interval; five retrospective scenes; nothing held out. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review with leakage, name-and-reference and placement checks; owner acceptance not claimed. |
| SW-S | SW-S-0085 to SW-S-0102. |
| SW-R | SW-R-0075 to SW-R-0089. |
| SW-K | SW-K-0058 to SW-K-0066. |
| SW-W | SW-W-0067 to SW-W-0074. |
| SW-C / SW-CR | SW-C-0041 to SW-C-0044; SW-CR-0079 to SW-CR-0118 on all earlier claims. |
| SW-P | SW-P-0033 to SW-P-0036 added; statuses noted. |
| SW-F | SW-F-0027 to SW-F-0030. |
| SW-RD | SW-RD-0021 to SW-RD-0023. |
| Exit freeze | `SW-FR-AFTER04-EXIT` in the reading’s section 10. |
| Durable closure | The commit that adds the companion reading and these records. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | Publisher-original comparison; printed pagination. |
| Architecture review | Performed before admission and recorded in the architecture. |

Records at V05:

| Field | SW-U-V05 |
|---|---|
| Witness and unit | `SW-LNJP-V05`, Japanese LN Volume 05. |
| Source lock and locator fidelity | Byte-locked 2026-10-14; publisher-layout witness with a packaging deviation; every quoted fragment and cited locator verified. |
| Prose coverage | Complete, including chapter seven’s image-set prose. |
| Image coverage | 24 of 31 image resources viewed; cover, title page, contents, store image, glyph and preview images not viewed. |
| Paratext coverage | Complete; preview excluded. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review with leakage and name-and-reference checks; owner acceptance not claimed. |
| SW-S | SW-S-0103 to SW-S-0120. |
| SW-R | SW-R-0090 to SW-R-0102. |
| SW-K | SW-K-0067 to SW-K-0077. |
| SW-W | SW-W-0075 to SW-W-0082. |
| SW-C / SW-CR | SW-C-0045 to SW-C-0050; SW-CR-0119 to SW-CR-0162 on all earlier claims. |
| SW-P | SW-P-0037 to SW-P-0040 added; two retired with reason; statuses noted. |
| SW-F | SW-F-0031 to SW-F-0034. |
| SW-RD | SW-RD-0024 to SW-RD-0026. |
| Exit freeze | `SW-FR-V05-EXIT` in the reading’s section 10. |
| Durable closure | The commit that adds the V05 reading and these records. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | Publisher-original comparison; printed pagination; the unviewed identifying images. |
| Architecture review | Not due: no supplemental admission; recorded as a note in the architecture. |

Records at V06:

| Field | SW-U-V06 |
|---|---|
| Witness and unit | `SW-LNJP-V06`, Japanese LN Volume 06. |
| Source lock and locator fidelity | Byte-locked 2026-10-14; publisher-layout witness with a packaging deviation; every quoted fragment and cited locator verified. |
| Prose coverage | Complete, including chapter eight’s continuation and the secret episode. |
| Image coverage | 25 of 32 image resources viewed; cover, title page, contents, store image, glyph and preview images not viewed. |
| Paratext coverage | Complete; preview excluded. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review with leakage and name-and-reference checks; owner acceptance not claimed. |
| SW-S | SW-S-0121 to SW-S-0138. |
| SW-R | SW-R-0103 to SW-R-0116. |
| SW-K | SW-K-0078 to SW-K-0089. |
| SW-W | SW-W-0083 to SW-W-0091. |
| SW-C / SW-CR | SW-C-0051 to SW-C-0056; SW-CR-0163 to SW-CR-0212 on all earlier claims. |
| SW-P | SW-P-0041 to SW-P-0044 added; two retired with reason; statuses noted. |
| SW-F | SW-F-0035 to SW-F-0038. |
| SW-RD | SW-RD-0027 to SW-RD-0029. |
| Exit freeze | `SW-FR-V06-EXIT` in the reading’s section 10. |
| Durable closure | The commit that adds the V06 reading and these records. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | Publisher-original comparison; printed pagination; the unviewed identifying images. |
| Architecture review | Not due: no supplemental admission; recorded as a note in the architecture. |

Records at V07:

| Field | SW-U-V07 |
|---|---|
| Witness and unit | `SW-LNJP-V07`, Japanese LN Volume 07. |
| Source lock and locator fidelity | Byte-locked 2026-10-14; publisher-layout witness, `mimetype` first; every quoted fragment and cited locator verified. |
| Prose coverage | Complete, including chapter six’s continuations and the secret episode. |
| Image coverage | 24 of 33 image resources viewed; cover, title page, contents, store image, glyph and preview images not viewed. |
| Paratext coverage | Complete; preview excluded. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review with leakage and name-and-reference checks; owner acceptance not claimed. |
| SW-S | SW-S-0139 to SW-S-0156. |
| SW-R | SW-R-0117 to SW-R-0130. |
| SW-K | SW-K-0090 to SW-K-0101. |
| SW-W | SW-W-0092 to SW-W-0099. |
| SW-C / SW-CR | SW-C-0057 to SW-C-0062; SW-CR-0213 to SW-CR-0268 on all earlier claims. |
| SW-P | SW-P-0045 to SW-P-0048 added; three retired with reason; statuses noted. |
| SW-F | SW-F-0039 to SW-F-0042. |
| SW-RD | SW-RD-0030 to SW-RD-0032. |
| Exit freeze | `SW-FR-V07-EXIT` in the reading’s section 10. |
| Durable closure | The commit that adds the V07 reading and these records. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | Publisher-original comparison; printed pagination; the unviewed identifying images. |
| Architecture review | Not due: no supplemental admission; recorded as a note in the architecture. |

Records at V08:

| Field | SW-U-V08 |
|---|---|
| Witness and unit | `SW-LNJP-V08`, Japanese LN Volume 08. |
| Source lock and locator fidelity | Byte-locked 2026-10-14; publisher-layout witness, `mimetype` first; every quoted fragment and cited locator verified. |
| Prose coverage | Complete, including the epilogue’s closing line and the secret episode. |
| Image coverage | 25 of 33 image resources viewed; cover, title page, contents, store image, glyph and preview images not viewed. |
| Paratext coverage | Complete; preview excluded. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review with leakage and name-and-reference checks; owner acceptance not claimed. |
| SW-S | SW-S-0157 to SW-S-0174. |
| SW-R | SW-R-0131 to SW-R-0144. |
| SW-K | SW-K-0102 to SW-K-0113. |
| SW-W | SW-W-0100 to SW-W-0107. |
| SW-C / SW-CR | SW-C-0063 to SW-C-0068; SW-CR-0269 to SW-CR-0330 on all earlier claims. |
| SW-P | SW-P-0049 to SW-P-0052 added; fifteen retired with reason; statuses noted. |
| SW-F | SW-F-0043 to SW-F-0046. |
| SW-RD | SW-RD-0033 to SW-RD-0035. |
| Exit freeze | `SW-FR-V08-EXIT` in the reading’s section 10. |
| Durable closure | The commit that adds the V08 reading and these records. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | Publisher-original comparison; printed pagination; the unviewed identifying images. |
| Architecture review | Not due: no supplemental admission; recorded as a note in the architecture. |

Records at V09:

| Field | SW-U-V09 |
|---|---|
| Witness and unit | `SW-LNJP-V09`, Japanese LN Volume 09. |
| Source lock and locator fidelity | Byte-locked 2026-10-14; converted witness re-packaged by calibre, `mimetype` first; every quoted fragment and cited locator verified. |
| Prose coverage | Complete, including chapter eight’s continuation. |
| Image coverage | 22 of 27 image resources viewed at the witness’s low resolution; cover, title page, contents, the V10 preview and store image not viewed. |
| Paratext coverage | Complete; the V10 preview page excluded. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review with leakage and name-and-reference checks; owner acceptance not claimed. |
| SW-S | SW-S-0175 to SW-S-0188. |
| SW-R | SW-R-0145 to SW-R-0156. |
| SW-K | SW-K-0114 to SW-K-0121. |
| SW-W | SW-W-0108 to SW-W-0115. |
| SW-C / SW-CR | SW-C-0069 to SW-C-0074; SW-CR-0331 to SW-CR-0398 on all earlier claims. |
| SW-P | SW-P-0053 to SW-P-0056 added; ten retired with reason; statuses noted. |
| SW-F | SW-F-0047 to SW-F-0050. |
| SW-RD | SW-RD-0036 to SW-RD-0038. |
| Exit freeze | `SW-FR-V09-EXIT` in the reading’s section 10. |
| Durable closure | The commit that adds the V09 reading and these records. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | A full-resolution publisher witness; printed pagination; the unviewed identifying images. |
| Architecture review | Due before the IX -extra- admission: recorded as a note in the architecture. |

Records at EXTRA09:

| Field | SW-U-EXTRA09 |
|---|---|
| Witness and unit | `SW-LNJP-EXTRA09`, the Japanese companion IX -extra-. |
| Source lock and locator fidelity | Byte-locked 2026-10-14; converted EPUB 2 witness re-packaged by calibre; driver revised a second time; every quoted fragment and cited locator verified. |
| Prose coverage | Complete: prologue, fifty-four stories, epilogue and secret episode. |
| Image coverage | 39 of 43 image resources viewed; cover, title page, store image and an inline glyph not viewed. |
| Paratext coverage | Complete, including the design materials, the afterword and the provenance list. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review with leakage and name-and-reference checks; owner acceptance not claimed. |
| SW-S | SW-S-0189 to SW-S-0198. |
| SW-R | SW-R-0157 to SW-R-0164. |
| SW-K | SW-K-0122 to SW-K-0127. |
| SW-W | SW-W-0116 to SW-W-0121. |
| SW-C / SW-CR | SW-C-0075 to SW-C-0078; SW-CR-0399 to SW-CR-0472 on all earlier claims. |
| SW-P | SW-P-0057 and SW-P-0058 added; none retired; statuses noted. |
| SW-F | SW-F-0051 to SW-F-0053. |
| SW-RD | SW-RD-0039 to SW-RD-0041. |
| Exit freeze | `SW-FR-EXTRA09-EXIT` in the reading’s section 10. |
| Durable closure | The commit that adds the IX -extra- reading and these records. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | A publisher-original witness; printed pagination; the unviewed identifying images; the original bonus printings. |
| Placement | Story-level check in the reading’s section 10; one label-versus-content discrepancy recorded. |

Records at V10:

| Field | SW-U-V10 |
|---|---|
| Witness and unit | `SW-LNJP-V10`, Japanese LN Volume 10. |
| Source lock and locator fidelity | Byte-locked 2026-10-14; publisher layout with `mimetype` first; every quoted fragment and cited locator verified. |
| Prose coverage | Complete, including chapter eight's continuation. |
| Image coverage | 23 of 29 image resources viewed; cover, title page, store image and the three preview images not viewed. |
| Paratext coverage | Complete; the unrelated preview excluded. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review with leakage and name-and-reference checks; owner acceptance not claimed. |
| SW-S | SW-S-0199 to SW-S-0210. |
| SW-R | SW-R-0165 to SW-R-0174. |
| SW-K | SW-K-0128 to SW-K-0134. |
| SW-W | SW-W-0122 to SW-W-0129. |
| SW-C / SW-CR | SW-C-0079 to SW-C-0084; SW-CR-0473 to SW-CR-0550 on all earlier claims. |
| SW-P | SW-P-0059 to SW-P-0061 added; none retired; statuses noted. |
| SW-F | SW-F-0054 to SW-F-0056. |
| SW-RD | SW-RD-0042 to SW-RD-0044. |
| Exit freeze | `SW-FR-V10-EXIT` in the reading's section 10. |
| Durable closure | The commit that adds the V10 reading and these records. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | Printed pagination; the unviewed identifying images. |

Records at V11:

| Field | SW-U-V11 |
|---|---|
| Witness and unit | `SW-LNJP-V11`, Japanese LN Volume 11. |
| Source lock and locator fidelity | Byte-locked 2026-10-14; publisher layout with `mimetype` first; every quoted fragment and cited locator verified. |
| Prose coverage | Complete. |
| Image coverage | 24 of 29 image resources viewed; cover, title page, store image and the two preview images not viewed. |
| Paratext coverage | Complete; the unrelated preview excluded. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review with leakage and name-and-reference checks; owner acceptance not claimed. |
| SW-S | SW-S-0211 to SW-S-0222. |
| SW-R | SW-R-0175 to SW-R-0184. |
| SW-K | SW-K-0135 to SW-K-0141. |
| SW-W | SW-W-0130 to SW-W-0138. |
| SW-C / SW-CR | SW-C-0085 to SW-C-0089; SW-CR-0551 to SW-CR-0634 on all earlier claims. |
| SW-P | SW-P-0062 to SW-P-0065 added; SW-P-0060 retired with reason; statuses noted. |
| SW-F | SW-F-0057 to SW-F-0059. |
| SW-RD | SW-RD-0045 to SW-RD-0047. |
| Exit freeze | `SW-FR-V11-EXIT` in the reading's section 10. |
| Durable closure | The commit that adds the V11 reading and these records. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | Printed pagination; the unviewed identifying images. |

Records at V12:

| Field | SW-U-V12 |
|---|---|
| Witness and unit | `SW-LNJP-V12`, Japanese LN Volume 12. |
| Source lock and locator fidelity | Byte-locked 2026-10-14; publisher layout with `mimetype` first; every quoted fragment and cited locator verified. |
| Prose coverage | Complete, including the interlude. |
| Image coverage | 25 of 32 image resources viewed; cover, title page, store image, a contents glyph and the three preview images not viewed. |
| Paratext coverage | Complete; the unrelated preview and the letters notice excluded. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review with leakage and name-and-reference checks; owner acceptance not claimed. |
| SW-S | SW-S-0223 to SW-S-0234. |
| SW-R | SW-R-0185 to SW-R-0194. |
| SW-K | SW-K-0142 to SW-K-0148. |
| SW-W | SW-W-0139 to SW-W-0147. |
| SW-C / SW-CR | SW-C-0090 to SW-C-0094; SW-CR-0635 to SW-CR-0723 on all earlier claims. |
| SW-P | SW-P-0066 to SW-P-0069 added; SW-P-0022, SW-P-0063 and SW-P-0064 retired with reason; statuses noted. |
| SW-F | SW-F-0060 to SW-F-0062. |
| SW-RD | SW-RD-0048 to SW-RD-0050. |
| Exit freeze | `SW-FR-V12-EXIT` in the reading's section 10. |
| Durable closure | The commit that adds the V12 reading and these records. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | Printed pagination; the unviewed identifying images. |

Records at ANOTHER-UPPER:

| Field | SW-U-ANOTHER-UPPER |
|---|---|
| Witness and unit | `SW-LNJP-ANOTHER-UPPER`, Japanese LN prequel companion -another- (upper). |
| Source lock and locator fidelity | Byte-locked 2026-10-14; publisher layout with converter identifiers, `mimetype` not first; every quoted fragment and cited locator verified. |
| Prose coverage | Complete, including the secret episode. |
| Image coverage | 22 of 31 image resources viewed; cover, title page, an inline glyph, the letters notice, the four preview images and the store image not viewed. |
| Paratext coverage | Complete; the unrelated preview and the letters notice excluded. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review with leakage and name-and-reference checks; owner acceptance not claimed. |
| SW-S | SW-S-0235 to SW-S-0244. |
| SW-R | SW-R-0195 to SW-R-0204. |
| SW-K | SW-K-0149 to SW-K-0154. |
| SW-W | SW-W-0148 to SW-W-0155. |
| SW-C / SW-CR | SW-C-0095 to SW-C-0099; SW-CR-0724 to SW-CR-0817 on all earlier claims. |
| SW-P | SW-P-0070 to SW-P-0072 added; none retired; statuses noted. |
| SW-F | SW-F-0063 to SW-F-0065. |
| SW-RD | SW-RD-0051 to SW-RD-0053. |
| Exit freeze | `SW-FR-ANOTHER-UPPER-EXIT` in the reading's section 10. |
| Durable closure | The commit that adds the -another- (upper) reading and these records. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | Printed pagination; the unviewed identifying images. |

Records at ANOTHER-LOWER:

| Field | SW-U-ANOTHER-LOWER |
|---|---|
| Witness and unit | `SW-LNJP-ANOTHER-LOWER`, Japanese LN prequel companion -another- (lower). |
| Source lock and locator fidelity | Byte-locked 2026-10-14; publisher layout with `mimetype` first; every quoted fragment and cited locator verified. |
| Prose coverage | Complete, including the secret episode. |
| Image coverage | 25 of 33 image resources viewed; cover, title page, an inline glyph, the letters notice, the three preview images and the store image not viewed. |
| Paratext coverage | Complete; the unrelated preview and the letters notice excluded. |
| Inspection | Completed 2026-10-14. |
| Semantic review | Author self-review with leakage and name-and-reference checks; owner acceptance not claimed. |
| SW-S | SW-S-0245 to SW-S-0254. |
| SW-R | SW-R-0205 to SW-R-0214. |
| SW-K | SW-K-0155 to SW-K-0160. |
| SW-W | SW-W-0156 to SW-W-0162. |
| SW-C / SW-CR | SW-C-0100 to SW-C-0104; SW-CR-0818 to SW-CR-0916 on all earlier claims. |
| SW-P | SW-P-0073 added; SW-P-0033, SW-P-0070 and SW-P-0072 retired with reason; statuses noted. |
| SW-F | SW-F-0066 to SW-F-0068. |
| SW-RD | SW-RD-0054 to SW-RD-0056. |
| Exit freeze | `SW-FR-ANOTHER-LOWER-EXIT` in the reading's section 10. |
| Durable closure | The commit that adds the -another- (lower) reading and these records. |
| Remaining mandatory evidence | None. |
| Remaining optional evidence | Printed pagination; the unviewed identifying images. |

Records at V13:

| Field | SW-U-V13 |
|---|---|
| Witness and unit | `SW-LNJP-V13`, Japanese LN numbered Volume 13. |
| Source lock and locator fidelity | Byte-locked 2026-12-05 (SHA-256 `2f02f73eafecafec642118fd4d0dce28d92e49ecc36fc7565c2a3ac8db5bfb31`); Kobo-processed witness, block locators only; every cited locator and quoted fragment in sections 1, 3 and 5 to 11 verified against the sealed maps; sections 2 and 4 are the entry record and cite earlier units. |
| Prose coverage | Complete, including the interlude and the secret episode: 4,360 blocks. |
| Image coverage | 25 of 32 image resources viewed; the cover member image, title page, store image, two gaiji and two preview images not viewed. |
| Paratext coverage | Complete; the unrelated preview S39–S45 and the notices excluded. |
| Inspection | Completed 2026-12-06 by the principal analyst. |
| Semantic review | Specialist reconciliation complete (`V13_SPECIALIST_RECONCILIATION.md`). Independent method 7.1 review of v0.2: 0 Critical, 0 Major, 3 Moderate, 14 Minor; repairs and dispositions in the reconciliation file, section "Review dispositions"; the reviewer's recheck (`R3_RECHECK.md`) found all three Moderate findings resolved and all fourteen Minor repairs landed, and one new Moderate defect introduced by the repairs (the claim column of the reading's section 9.2); the integrator restored the seven formulations mechanically from the claims rows and fixed the two cosmetic residuals; method 7.1 gate PASS WITH DOCUMENTED RESIDUALS. |
| Claim review | SW-C-0001 to SW-C-0104 reviewed at the V13 boundary. Exceptions with events: SW-C-0013 (SW-CR-0917, REVISE), 0014 (0940, REVISE), 0015 (0918, STRENGTHEN), 0016 (0919, PRESERVE with reason), 0023 (0920, REVISE), 0027 (0921, REVISE), 0035 (0922, STRENGTHEN), 0037 (0923, REVISE), 0038 (0924, REVISE), 0042 (0941, STRENGTHEN), 0049 (0925, STRENGTHEN), 0059 (0926, STRENGTHEN), 0060 (0927, STRENGTHEN), 0065 (0928, STRENGTHEN), 0066 (0929, STRENGTHEN), 0073 (0930, STRENGTHEN), 0076 (0931, REVISE), 0078 (0932, STRENGTHEN), 0079 (0933, PRESERVE with reason), 0081 (0934, STRENGTHEN), 0082 (0942, STRENGTHEN), 0084 (0935, STRENGTHEN), 0086 (0936, REVISE), 0087 (0937, STRENGTHEN), 0091 (0938, PRESERVE with reason), 0093 (0939, REVISE). Relevant evidence without change, no event: SW-C-0002, 0003, 0010, 0020, 0025, 0026, 0029, 0031, 0052, 0056, 0072, 0083, 0089. No material bearing: the other 65. |
| SW-S | SW-S-0255 to SW-S-0283. |
| SW-R | SW-R-0215 to SW-R-0249. SW-R-0250 to SW-R-0260 added at the monograph reviews. |
| SW-K | SW-K-0161 to SW-K-0185; correction to SW-K-0102 proposed. |
| SW-W | SW-W-0163 to SW-W-0178. |
| SW-C / SW-CR | SW-C-0105 to SW-C-0111; SW-CR-0917 to SW-CR-0942. |
| SW-P | SW-P-0074 to SW-P-0082 added; SW-P-0061 retired with reason; SW-P-0020 narrowed; statuses noted. |
| SW-F | SW-F-0069 to SW-F-0090. |
| SW-RD | SW-RD-0067 to SW-RD-0071. |
| Exit freeze | `SW-FR-V13-EXIT` in the reading's section 10. |
| Durable closure | The V13 closure commit on `series/silent-witch`; its hash and the exact-head audit are recorded in Git and CI history. |
| Remaining mandatory evidence | None for the closure of V13. |
| Remaining optional evidence | Printed pagination; the seven unviewed images. |

## Write, amend, and split rules

The authorized sequential integrator appends source-bearing state and revision events after full unit inspection. Patch current claim/readiness views only with preserved prior events. Record every affected responsibility's material delta or explained no-update in the unit closeout. Coverage completion never mechanically promotes an inference or readiness level.

The completion audit of claims, identities, chronology and contradictions is the [longitudinal reconciliation](SW_LONGITUDINAL_RECONCILIATION.md), at the V13 boundary from version 2.0; version 1.1, the audit at the V12 boundary, is kept as [legacy](../90%20Legacy%20and%20Superseded/SW_LONGITUDINAL_RECONCILIATION_V12_BOUNDARY.md). It reads this ledger and does not replace it; any ledger change it requires is made here by targeted edit and listed in its section 9.

Correct an objective error through an explicit correction event retaining old/new evidence routes and affected homes. Later reinterpretation is a source-bounded revision, not a rewrite of the historical freeze. If a record cannot be supported, defer or mark uncertainty rather than padding a table.

*Split recorded, 2026-10-14.* Section 5, claims SW-C-0001 to SW-C-0104 and revision events SW-CR-0001 to SW-CR-0916, moved verbatim to the [claims and revisions ledger](SW_CLAIMS_AND_REVISIONS_LEDGER.md), which owns them exclusively. The reasons were the claims' own revision cadence, with every claim reviewed at every unit; their use as the primary route of every synthesis product; and their share of this file, 58 per cent. No backfill was required. The section heading stays here as a route. The [ledger architecture correction report](../08%20Audits%20and%20Manifests/SW_LEDGER_ARCHITECTURE_CORRECTION_REPORT.md) records the checks.

Split a typed responsibility only after recurring evidence establishes independent retrieval/revision pressure or a separate specialist dependency. Record exact transferred IDs, ownership, new path and necessary bounded backfill in architecture/entrypoint. Preserve historical routes and prohibit duplicate live datasets. Architecture-defined split decisions, not arbitrary row counts, govern this transition.
