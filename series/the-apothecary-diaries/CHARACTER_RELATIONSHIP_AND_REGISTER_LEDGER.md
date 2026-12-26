---
title: "The Apothecary Diaries — Character, Relationship and Register Ledger"
artifact_id: AP_CHARACTER_LEDGER
artifact_type: character_relationship_register_ledger
version: "1.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AP-INITIAL
authority_scope: "Accepted INITIAL character/relationship/register ledger through AP-JP-V01 (AP-WV-0001): 21 §15.2 subjects (+ unnamed roster), 12 states, 16 relationships, 12 register rows, 9 ordinary-life/negative-opportunity controls, 5 descriptive coverage debts"
source_boundary: "Admitted: Japanese V01 (AP-WV-0001); authorized unadmitted: Japanese V02–V16 (AP-WV-0002–0016); separate simplified Chinese V15 (AP-WV-ZH15) strictly NOT_ADMITTED"
created: 2026-11-07
last_updated: 2026-12-26
---

# Character, relationship and register ledger

## Responsibility and source restraint

This is a cumulative routing surface for subject states, directed relations, ordinary-life evidence and written Japanese expression. No character roster, personality, relationship or voice profile is inferred from the title or external familiarity. At committed frontier **`AP-JP-V01` (`AP-WV-0001`, `AP-TX-0001`)**, `21` source-established named subjects (`AP-SUB-001`–`021`) plus an explicit `SOURCE_REQUIRED_ANONYMITY` roster have been admitted from V01 Japanese prose and verified furigana. Reconstruction readiness remains **`NOT_ASSESSED`** for all subjects, and monograph qualification (`§5.5.1`) is scheduled for cross-volume checkpoint review beginning at `AP_CP01` (`V04`).

The registers below share subject/evidence keys but cannot substitute for one another. A relationship claim requires its own directional/contextual evidence; a linguistic observation is not a personality diagnosis. Each substantive row points to full prose analysis and exact evidence routes.

## Operational schemas

| Register / key | Required fields |
|---|---|
| Subject identity `AP-SUB-nnn` | Source-established written Japanese script, source-attested kana/ruby reading (never guessed kanji), official English/Latin-script spelling or explicitly labeled project transliteration, verification status (`verified / transliterated / disputed / unknown`) with exact locator or official metadata reference (handoff §15.2), alias/hidden identity boundary, first admitted occurrence, witness/continuity, allowed name at the frontier, identity uncertainty and evidence; later identity links preserve concealment history |
| Subject state `AP-CS-nnnn` | Subject; witness/version and frontier; time/disclosure/knowledge links; situation; ordinary/crisis/ambiguous context; evidence channel; goals and alternatives; behavior/speech/interiority as observed; affect/resource/role condition; state versus disposition hypothesis; counterevidence; confidence; full argument |
| Directed relationship `AP-REL-nnnn` | A→B; frontier and context; A's knowledge/belief about B; action/speech/withholding; trust/obligation/access or other source-earned dimensions; audience and institutional conditions; evidence; rival reading; B→A link if separately supported; change mechanism |
| Written register `AP-L-nnnn` | Speaker/narrator and recipient/audience; spoken/interior/reported mode; witness and exact Japanese locator; verified short wording and ruby/base distinction; speech act/objective; register/address/modality/ellipsis; gloss and alternatives; contextual comparison; source language; interpretive claim and uncertainty |
| Opportunity/control `AP-O-nnnn` | Subject/relationship; ordinary-life or negative-evidence question; actual opportunity; stakes/resources/audience; observed action/non-action; absent-information limit; comparable contexts; evidence and counterexample; generalization ceiling |
| Reconstruction coverage obligation `AP-RC-nnnn` | Source-established subject and model boundary; evidence channel/context/relationship/time coverage; represented and absent scenarios; contradictions; written-voice evidence; excluded witnesses; held-out plan/exposure; no readiness grade unless assigned by designated independent evaluator |
| Monograph qualification, keyed by `AP-SUB-nnn` and assessment boundary | Subject; assessment boundary; outcome `QUALIFIED_PENDING / COMPLETE_AT_BOUNDARY / DEFERRED_EVIDENCE / REASSESS_AFTER_REVISION` ([initiation section 5.5.1](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)); brief source-grounded rationale naming the largest gaps; next review trigger; monograph path once a real document exists; separate self-containment and fidelity acceptance references for `COMPLETE_AT_BOUNDARY`. A reassessment appends a row; the latest row is current and earlier rows remain. An unassessed subject has no row and is neither qualified nor rejected |

Register dimensions are descriptive, not mandatory positive findings. Use `UNKNOWN` or `NOT_ESTABLISHED` with reason when the source does not supply them. Do not turn an unavailable internal state into a table entry labeled “motivation.”

## Change causes and context

A proposed character change must classify its explanation as `DISPOSITION / KNOWLEDGE / RELATIONSHIP / CONTEXT / ROLE / RESOURCE / REVEALED_NOT_NEW / UNRESOLVED`, allowing multiple live alternatives. The row records the before-state, new evidence, after-state and residual counterevidence. An apparent contradiction may arise from different audiences, stakes or information; it does not automatically prove inconsistency or duplicity.

Ordinary routine is required evidence where available, not optional texture. Preserve low-stakes choices, habitual practice and mundane conversation in full readings. Crisis scenes have special conditions. Negative evidence requires an actual opportunity and records its denominator/limitations. “No evidence found” remains different from “observed refusal.”

Directed edges stay asymmetric. Do not normalize several relationships into a single affection/trust score. Keep exact address terms and context to support changes in social distance; a shift in register may indicate role, strategy, mood or development, and the strongest competing explanation remains visible.

## Reconstruction firewall

Future model candidates route to these records but live in separate model artifacts. A policy includes trigger/stakes/state, response family, inhibitors, overrides, exceptions, support, rivals and falsifier. Observations do not become promoted policies without testing. No synthetic output enters a primary evidence cell.

The architecture specifies twelve coverage dimensions and six diagnostic scenario families, with prospective held-out prediction freezes and an independent evaluator. No monograph, register table or self-assigned confidence can stand in for that evaluation. The global character discovery/capability registries remain outside this author's ownership.

## Update and review protocol

Create subject keys only after source inspection establishes names/identities. Each accepted unit appends new states, directed-edge changes, consequential register examples and opportunities; record explicit no-change coverage where relevant. The updater links evidence IDs, full reading sections and affected claim versions. A later naming discovery adds an alias/identity event without rewriting a frozen earlier boundary.

At checkpoint, inspect whether evidence overrepresents crises, one interlocutor, asserted motives or memorable catchphrases. Preserve substantial counterexamples, ambiguity and unremarkable situations. If a source channel is missing, state the gap and restrict the dependent conclusion. A compact current-view table may aid navigation, but historical states and underlying full reasoning remain intact.

| Administrative ID | Initialized fact/gap | State at V01 (`AP-TX-0001`) | Next requirement |
|---|---|---|---|
| AP-CRA-001 | No source-established subjects or directed relationships | `CLOSED` (`AP-TX-0001`: `21` §15.2 subjects + `SOURCE_REQUIRED_ANONYMITY` roster committed) | Extend strictly from admitted V02–V16 Japanese text |
| AP-CRA-002 | No Japanese dialogue/interiority/register evidence inspected | `CLOSED` (`AP-TX-0001`: `16` directed edges + `12` verified register rows committed) | Track register shifts and focalization across V02–V16 |
| AP-CRA-003 | Ordinary/crisis/recipient/time coverage unknown; no model or held-out test exists | `PARTIALLY_POPULATED_V01` (`9` ordinary-life/negative-opportunity controls + `5` descriptive debts committed; reconstruction readiness `NOT_ASSESSED`) | Cumulative coverage & §5.5.1 monograph qualification review at `AP_CP01` (`V04`); no model evaluation in this run |

## Admitted subject identity registry (`AP-SUB-001`–`021`, §15.2 verified at `AP-JP-V01`)

All 21 in-universe romanizations below are explicitly labeled `transliterated` from source-attested `AP-JP-V01` (`AP-WV-0001`) furigana/ruby; zero external or later-volume names are imported. **Unnamed V01 figures strictly preserved under `SOURCE_REQUIRED_ANONYMITY`:** the Emperor (`帝`/`皇帝`), Former Emperor (`先帝`), Empress Dowager (`皇太后`), Imperial Younger Brother (`皇弟`), Quack Doctor (`やぶ医者`), Verdigris House Madam (`やり手婆`), Palace Bureau Chief, Lishu’s food-taster maid, drowned Food Bureau (`尚食`) maid, waste-burning eunuch, Gyokuyou’s dismissed wet nurse, poisoned banquet minister, Ch. 23 brothel figures (apprentice `禿`, courtesan, merchant’s third son), Fuyou’s childhood-friend officer, incoming replacement Pure Consort (`淑妃`), and the three kidnappers (`村人その壱、その弐、その参`).

| Subject ID | Exact V01 Japanese script | Attested V01 ruby | Standardized romanization & status | First locator | Role, alias & concealment boundary at `AP-JP-V01` exit |
|---|---|---|---|---|---|
| `AP-SUB-001` | `猫《マオ》猫《マオ》` / `小《シャオ》猫《マオ》` | `マオマオ` / `シャオマオ` | Maomao / Xiaomao (`transliterated`) | `S09 P0003`, `S11 P0003` (`S22 P0129`) | Age 17 apothecary, poison-taster, dismissed in Ch. 31, banquet temp worker; biological parents unattested. |
| `AP-SUB-002` | `壬《ジン》氏《シ》` / `壬《じん》氏《し》` | `ジンシ` / `じんし` | Jinshi (`transliterated`) | `S09 P0005`, `S15 P0003` (`S18 P0048`) | Rear Palace overseer; true identity, rank, parentage, and physical eunuch status UNCONFIRMED in V01 (`AP-D-0001`). |
| `AP-SUB-003` | `玉《ギョク》葉《ヨウ》` / `玉《ギョク》葉《ヨウ》妃` | `ギョクヨウ` | Gyokuyou (`transliterated`) | `S12 P0006` | Age 19 Noble Consort (`貴妃`), Jade Pavilion (`翡《ひ》翠《すい》宮《きゅう》`), Western lineage, mother of Lingli. |
| `AP-SUB-004` | `梨《リ》花《ファ》` / `梨《リ》花《ファ》妃` | `リファ` | Lihua (`transliterated`) | `S12 P0006` | Age 23 Wise Consort (`賢妃`), Crystal Pavilion (`水晶宮` [no ruby]), recovered after Crown Prince’s death. |
| `AP-SUB-005` | `小《シャオ》蘭《ラン》` | `シャオラン` | Xiaolan (`transliterated`) | `S14 P0017` | Cheerful rural-born lower maid and Maomao’s friend/informant. |
| `AP-SUB-006` | `鈴《リン》麗《リー》公主《ひめ》` / `小《シャオ》鈴《リン》` | `リンリー`+`ひめ` / `シャオリン` | Princess Lingli / Xiaoling (`transliterated`) | `S14 P0052`, `S15 P0011` | Infant daughter of Gyokuyou and Emperor; saved from cosmetic poisoning. |
| `AP-SUB-007` | `紅《ホン》娘《ニャン》` | `ホンニャン` | Hongniang (`transliterated`) | `S18 P0026` | Approaching 30 (`S18 P0047`) / 30 (`S40 P0046`), Jade Pavilion Head Lady-in-Waiting. |
| `AP-SUB-008` | `高《ガオ》順《シュン》` | `ガオシュン` | Gaoshun (`transliterated`) | `S20 P0082` | Late 30s, Jinshi’s deputy and 16-year lifelong guardian; martial build/military seating. |
| `AP-SUB-009` | `芙《フ》蓉《ヨウ》` / `芙《フ》蓉《ヨウ》姫` | `フヨウ` (`ふよう` pun `S24 P0003`) | Fuyou (`transliterated`) | `S20 P0049` | Senior Fourth Rank Middle Consort; vassal princess granted to childhood-friend officer (`S25 P0049`). |
| `AP-SUB-010` | `桜《イン》花《ファ》` | `インファ` | Yinghua (`transliterated`) | `S22 P0002` | Spirited Western-origin Jade Pavilion lady-in-waiting. |
| `AP-SUB-011` | `貴園《グイエン》` | `グイエン` | Guiyuan (`transliterated`) | `S33 P0071` | Gentle Jade Pavilion lady-in-waiting. |
| `AP-SUB-012` | `愛藍《アイラン》` / `愛《アイ》藍《ラン》` | `アイラン` | Ailan (`transliterated`) | `S33 P0073` (`S53 P0049`) | Tall Jade Pavilion lady-in-waiting. |
| `AP-SUB-013` | `里樹《リーシュ》` / `里《リー》樹《シュ》妃` | `リーシュ` | Lishu (`transliterated`) | `S34 P0002` (`S53 P0019`) | Age 14 Virtuous Consort (`徳妃`), Diamond Pavilion (`金《こん》剛《ごう》宮《きゅう》`); Former Emperor’s age-9 consort. |
| `AP-SUB-014` | `李《リ》白《ハク》` | `リハク` | Lihaku (`transliterated`) | `S09 P0023`, `S36 P0007` | Rising young military officer; Maomao’s guarantor and Pairin’s admirer. |
| `AP-SUB-015` | `梅《メイ》梅《メイ》` | `メイメイ` | Meimei (`transliterated`) | `S41 P0085` | One of Verdigris House’s (`緑《ろく》青《しょう》館《かん》`) Three Princesses (`三姫`). |
| `AP-SUB-016` | `白《パイ》鈴《リン》` | `パイリン` | Pairin (`transliterated`) | `S41 P0085` | One of Verdigris House’s Three Princesses, famed dancer (`S44 P0042`). |
| `AP-SUB-017` | `女《ジョ》華《カ》` | `ジョカ` | Joka (`transliterated`) | `S41 P0085` | One of Verdigris House’s Three Princesses (`S58 P0011`). |
| `AP-SUB-018` | `浩《コウ》然《ネン》` | `コウネン` | Kounen (`transliterated`; Sino-Japanese ruby `コウネン`) | `S49 P0022` | Deceased austere veteran (>50), both hearty military warrior (`豪快な武人`, `S49 P0023`, `P0030`) and capable official (`官僚`, `S49 P0087`) who cared for Jinshi in childhood; died of salt poisoning. |
| `AP-SUB-019` | `風《フォン》明《ミン》` | `フォンミン` | Fengming (`transliterated`) | `S50 P0012` | Garnet Pavilion Head Lady-in-Waiting; executed for attempting to poison Lishu (`S57 P0008`). |
| `AP-SUB-020` | `阿《アー》多《ドゥオ》妃` / `阿多妃《アードゥオ》` | `アードゥオ` | Ah-Duo (`transliterated`) | `S09 P0032`, `S53 P0020` | Age 35 departing Pure Consort (`淑妃`), Garnet Pavilion (`柘榴《ざくろ》宮《きゅう》`), Emperor’s milk-sibling, moves to Southern Detached Palace. |
| `AP-SUB-021` | `羅《ルォ》門《メン》` (earlier `おやじ` / `養父`) | `ルォメン` | Luomen (`transliterated`) | `S11 P0005`; named `S54 P0078` | Maomao’s adoptive father; former Rear Palace eunuch physician banished/mutilated 16 years prior. |

## Subject states (`AP-CS-0001`–`0012`, frontier `AP-JP-V01`)

Full prose analyses and counterevidence reside in [V01 deep reading §5](readings/AP_JP_V01_READING.md).

| State ID | Subject | Core V01 state, trajectory & change classification | Locators |
|---|---|---|---|
| `AP-CS-0001` | `AP-SUB-001` Maomao | Survivalist empiricist; hot rage limited to lethal ignorance (`S26 P0099`), distinct from cool deadpan brothel-style intimidation (`S33 P0027`–`P0029`); dismissed via purge, working part-time, approached for buyout (`S58 P0121`) (`CONTEXT / ROLE / RESOURCE`). | `S11`, `S26`, `S33`, `S57`–`S58` |
| `AP-CS-0002` | `AP-SUB-002` Jinshi | Overworked, concealed-rank overseer shifting from toy-fascination (`S20 P0058`) to non-coercive restraint (`S57 P0091`) and pleasure-district buyout (`S58 P0121`) (`RELATIONSHIP / REVEALED_NOT_NEW / DISPOSITION`). | `S18`, `S40`, `S57`–`S58` |
| `AP-CS-0003` | `AP-SUB-003` Gyokuyou | Shrewd, playful favored consort conducting Western-family intelligence tea parties while guarding her small loyal household (`REVEALED_NOT_NEW / ROLE`). | `S18`–`S19`, `S53`, `S57` |
| `AP-CS-0004` | `AP-SUB-004` Lihua | Restored physically and emotionally from toxic grief-wasting; dignified, grateful, and regaining imperial visits despite factional maids (`RESOURCE / CONTEXT / RELATIONSHIP`). | `S14`, `S26`–`S27`, `S36` |
| `AP-CS-0005` | `AP-SUB-008` Gaoshun | Unconditionally loyal yet stern 16-year guardian who quietly orchestrates Jinshi–Maomao’s reunion via Lihaku (`ROLE / REVEALED_NOT_NEW`). | `S20`, `S40`, `S54`, `S57`–`S58` |
| `AP-CS-0006` | `AP-SUB-007` Hongniang | Shrewd, practical Jade Pavilion manager shielding Maomao’s wages (`S18`) and keeping realistic measure of Maomao’s nature (`S29 P0108`) (`ROLE`). | `S18`, `S21`, `S29`, `S48` |
| `AP-CS-0007` | `AP-SUB-013` Lishu | Isolated 14-year-old consort surviving dish-swap bullying and poisoning; closes V01 with one newly responsive food-taster and Ah-Duo’s tender farewell (`CONTEXT / RELATIONSHIP`). | `S34`–`S40`, `S53`–`S56` |
| `AP-CS-0008` | `AP-SUB-020` Ah-Duo | Barren 35-year-old milk-sibling departing Rear Palace proudly for the Southern Detached Palace, unaware of Fengming’s honey guilt (`ROLE / CONTEXT`). | `S53`, `S55`–`S56` |
| `AP-CS-0009` | `AP-SUB-019` Fengming | Devoted head maid executed after confessing solely to political motive so Ah-Duo never discovers the 16-year honey secret (`KNOWLEDGE / CONTEXT`). | `S50`, `S53`, `S55`, `S57` |
| `AP-CS-0010` | `AP-SUB-021` Luomen | Patient, empirically superior exiled eunuch physician tending back-alley patients and medicinal garden; unaware of Maomao’s baby-swap thought (`REVEALED_NOT_NEW`). | `S44`–`S45`, `S54`–`S55` |
| `AP-CS-0011` | `AP-SUB-014` Lihaku | Good-natured rising officer turned Verdigris House patron devoted to Pairin and bridge for Gaoshun’s epilogue banquet (`RELATIONSHIP / CONTEXT`). | `S36`, `S41`–`S46`, `S58` |
| `AP-CS-0012` | `AP-SUB-005` Xiaolan & Quack Doctor | Warm ordinary-life anchors: Xiaolan thrives on steady meals (`S41 P0007`); Quack Doctor trades incompetent gossip for paternal kindness (`S22 P0065`–`P0068`) (`CONTEXT / ROLE`). | `S14`, `S22`, `S28`, `S41`, `S50` |

## Directed relationships (`AP-REL-0001`–`0016`, frontier `AP-JP-V01`)

| Edge ID | Direction (`A → B` / `A ↔ B` Asymmetric Summary) | Characterized stance, asymmetry & trajectory | Locators |
|---|---|---|---|
| `AP-REL-0001` | `Maomao → Jinshi` | Views him as intrusive, clingy high-ranking eunuch (`変態`) holding lethal power (`S52 P0012`), softening strictly when his facade drops (`S49 P0112`, `S56 P0101`, `S58 P0110`). | `S22`, `S37`, `S52`–`S58` |
| `AP-REL-0002` | `Jinshi → Maomao` | Shifts from manipulative toy-curiosity (`S20 P0058`) through jealous shock (`S46`) and honey-ambush domination (`S53`) to tearful refuge (`S56`), non-coercive dismissal (`S57 P0091`), and buyout (`S58`). | `S15`–`S58` |
| `AP-REL-0003` | `Maomao → Gyokuyou` | Respects political sharpness (`S53 P0007`), trusts selectively with Fuyou conjecture (`S25 P0062`), wary of teasing streak. | `S25`, `S31`, `S53` |
| `AP-REL-0004` | `Gyokuyou → Maomao` | Deep maternal gratitude (`S17 P0031`), territorial defense (`S53 P0225`), mischievous delight over Jinshi (`S46 P0074`), pragmatic acceptance of tasting risk (`S18 P0026`). | `S17`–`S18`, `S32`, `S53`, `S57` |
| `AP-REL-0005` | `Maomao → Hongniang` | Respects fair pragmatism (`S18 P0070`) and quick disciplinary head-smacks (`S21 P0043`, `S48 P0001`). | `S18`, `S21`, `S48` |
| `AP-REL-0006` | `Hongniang → Maomao` | Perceives true temperament (`S29 P0108`), shields pay (`S18 P0060`–`P0069`), tutors court speech, monitors etiquette. | `S18`, `S22`, `S29`, `S32` |
| `AP-REL-0007` | `Jade Trio → Maomao` | Protective pity built on fabricated abuse/bullying melodrama (`S22 P0011`–`P0013`, `S33 P0058`–`P0060`); Maomao leaves illusion uncorrected out of laziness. | `S19`, `S22`, `S31`, `S33` |
| `AP-REL-0008` | `Maomao → Gaoshun` | Refreshing counterbalance (`漬物` “pickled side-dish” / `清涼剤` “tonic”) against Jinshi; brief laxative grudge after honey ambush (`S53 P0209`). | `S22 P0112`, `S39 P0044`, `S53` |
| `AP-REL-0009` | `Gaoshun → Maomao` | Admires cool rationality (`S54 P0055`), addresses her affectionately as `小《シャオ》猫《マオ》` (`S22 P0129`), fears retaliatory dosing (`S54 P0063`), arranges her return. | `S22`, `S40`, `S54`, `S57`–`S58` |
| `AP-REL-0010` | `Jinshi ↔ Gaoshun` | Boyish reliance and unguarded grumbling (`S40 P0176`–`P0197`) met with unconditional loyalty (`S57 P0017`–`P0020`), stern guardianship, and covert troubleshooting (`S57 P0093`). | `S40`, `S48`, `S57`–`S58` |
| `AP-REL-0011` | `Maomao ↔ Luomen` | Quiet filial care + clinical deference (`S45 P0043`–`P0052`, `S50 P0089`) reciprocated by patient empirical teaching and protection (`S19 P0031`, `S58 P0064`). | `S11`, `S44`–`S45`, `S54`–`S55` |
| `AP-REL-0012` | `Maomao ↔ Lihua` | Mutual dignity: Maomao restores Lihua’s life and favor (`S27`); Lihua publicly honors Maomao with rose-quartz hairpin (`S36 P0018`–`P0038`). | `S26`–`S27`, `S36` |
| `AP-REL-0013` | `Maomao ↔ Lihaku` | Transactional guarantor/“cash cow” utility (`S46 P0039`) vs. Lihaku’s impressed surrender (`S43 P0003`) and cordial gratitude (`S44`, `S58 P0013`). | `S36`, `S41`–`S46`, `S58` |
| `AP-REL-0014` | `Jinshi ↔ Ah-Duo` | Rare unguarded drinking intimacy and quiet grief (`S56 P0088`–`P0100`) paired with Ah-Duo’s unmatched casual authority (`S56 P0089`); kinship unconfirmed (`AP-D-0002`). | `S56 P0088`–`P0110` |
| `AP-REL-0015` | `Ah-Duo ↔ Fengming` | Magnanimous absolution and sorrowful awareness of self-sacrifice (`S55 P0102`, `S56 P0046`–`P0054`) vs. 16-year guilty devotion accepting execution to protect Ah-Duo (`S55 P0099`–`P0150`). | `S55`–`S57` |
| `AP-REL-0016` | `Lishu ↔ Ah-Duo` | Maternal longing since age 9 (`S53 P0165`, `S55 P0073`–`P0084`, `S56 P0138`–`P0146`) answered by Ah-Duo’s instinctive maternal farewell (`S56 P0147`–`P0148`). | `S53`, `S55`–`S56` |

## Written Japanese register, ruby & focalization (`AP-L-0001`–`0012`, frontier `AP-JP-V01`)

| Linguistic ID | Feature | Attested V01 pattern, gloss & locators |
|---|---|---|
| `AP-L-0001` | Jinshi `私` → `俺` shift | Public `私` (`S15 P0048`, `S49 P0143`) breaks to `俺` unmasked (`S46 P0047`, `S56 P0069`, `P0089`, `S58 P0065`); also boyish `いけね` (“oh, shoot”, `S40 P0188`), `寒いから、やだ` (“it’s cold, so no”, `S56 P0084`). |
| `AP-L-0002` | Jinshi’s non-naming of Maomao | Shifts `君` (`S16 P0062`) → `おまえ` (`S37 P0021`, `S58 P0046`); **never speaks `猫猫` aloud anywhere in V01**. |
| `AP-L-0003` | Maomao defensive keigo | Weaponizes humble honorifics to veil insults (`S39 P0039`–`P0040`), reserves `御《ぎょ》意《い》` (“as you command”) for absolute authority (`S26 P0023`, `S53 P0096`). |
| `AP-L-0004` | Maomao pleasure-district register break | Collapses into coarse imperatives/slurs solely under lethal provocation (`S26 P0089`, `P0098`, `P0102`, `P0106`) or startled fall (`S56 P0063`); distinct from calm courtesan-style joke intimidation (`「では、言いつけられない身体にしてやる」` “Then I will make your body unable to tattle”, `S33 P0027`–`P0028`). |
| `AP-L-0005` | Ah-Duo’s androgynous register | Pairs `私` with brisk masculine-inflected endings (`先客かい？` “a prior guest?”, `男のようであろう？` “just like a man, wouldn’t you say?”, `莫迦だよな` “foolish, isn’t it”, `S56 P0010`, `P0021`, `P0044`), contrasting with feminine consort finals (`〜なくてよ`). |
| `AP-L-0006` | Zero `［傍点：…］` + `義訓` ruby irony | Zero emphasis dots across 3,767 blocks; ironic modern katakana/hiragana rubies (`狂科学者《マッドサイエンティスト》` “mad scientist” `S18 P0040`, `人間《へんたい》` “pervert [written ‘human’]” `S53 P0217`, `解雇《クビ》` “fired” `S57 P0073`, `短期就労《アルバイト》` “part-time work” `S58 P0015`). |
| `AP-L-0007` | Triangulated unaddressed speech | Maomao aims `ゆめゆめ、忘れないようにしてください` (“please never, ever forget this”, `S39 P0027`) ambiguously between Lishu and her taster (`S39 P0026`–`P0028`). |
| `AP-L-0008` | Omitted-agent misunderstanding | `一夜の夢` (“a one-night dream”, `S46 P0061`) omits Pairin, causing Jinshi to supply Maomao as Lihaku’s partner. |
| `AP-L-0009` | Referent cut & missed host | `あの子` (“that child”, `S43 P0015`) refers to Jinshi via `S43 P0018`; `家主` (“host”, `S56 P0089`) refers to Ah-Duo, missed by Maomao (`S56 P0090`). |
| `AP-L-0010` | Polysemy & cross-purposes refusal | Ah-Duo’s `いなくなってから` (“since [he] left”, `S56 P0025`, `P0120`) sparks swap theory; Maomao’s formal obedience (`S57 P0071`) reverses her intended plea (`S57 P0073`). |
| `AP-L-0011` | Mirroring formula (`嘘は言ってない`) | Identical narrator phrasing links Jinshi (`S32 P0032`–`P0033`) and Maomao (`S41 P0010`): both avoid direct lies by omitting truth. |
| `AP-L-0012` | 17 non-Maomao shifts + 4 narrator intrusions | 8 Jinshi, 4 Gaoshun, 2 Lihaku, 1 Yinghua, 1 eunuch flashback, 1 Hongniang + 4 external intrusions (`S11 P0041`, `S19 P0019`, `S31 P0021`, `S58 P0120`). |

## Ordinary-life & negative-opportunity controls (`AP-O-0001`–`0009`, frontier `AP-JP-V01`)

| Control ID | Locator | Observed opportunity, non-action / ordinary-life baseline & generalization ceiling |
|---|---|---|
| `AP-O-0001` (`NO-01`) | `S14 P0037` | Withholds east-yard silk shade-drying fix (`それを言う必要はない` “there is no need to say that”); refutes indiscriminate know-it-all conduct. |
| `AP-O-0002` (`NO-02`) | `S22 P0060`–`P0068`, `S28 P0051` | Withholds confidentiality advice from kind Quack Doctor (`そのほうが猫猫には便利だからだ` “because that is more convenient for Maomao”); shares rice crackers/matsutake. |
| `AP-O-0003` (`NO-03`) | `S25 P0046`–`P0048`, `P0092`–`P0094` | Withholds Fuyou fraud conjecture from Jinshi out of discretion and anti-speculation rigor. |
| `AP-O-0004` (`NO-04`) | `S26 P0006`–`P0007`, `P0039`, `P0099`; `S33 P0025`–`P0053` | Absorbs personal insults/spilled gruel calmly, exploding in hot emotional rage solely over deadly hoarded poison; separately uses cool, non-angry brothel-style joke intimidation (`「では、言いつけられない身体にしてやる」` “Then I will make your body unable to tattle”, `S33 P0027`–`P0029`) strictly to silence petty nagging. |
| `AP-O-0005` (`NO-05`) | `S40 P0057`–`P0062` | Declines leftover poisoned soup due to bad taste of oxidized silver (`銀は腐食が激しいからな` “because silver corrodes so badly”), controlling against suicidal-obsessive caricature. |
| `AP-O-0006` (`NO-06`) | `S45 P0085`–`P0093`, `P0139`–`P0145` | Stops knife attack, collects hush-padded fee, and walks away from brothel murder plot without reporting (`猫猫には関係ない` “it has nothing to do with Maomao”). |
| `AP-O-0007` (`NO-07`) | `S49 P0091`–`P0097`, `P0137`–`P0142` | Refuses to identify Kounen’s salt-prank peers (`（逃げるのは卑怯だよな）` “(Running away is cowardly, isn’t it)”), paired with mundane liquor enjoyment and drinking-age protest. |
| `AP-O-0008` (`NO-08`) | `S50 P0030`, `P0086`–`P0093` | Refuses corpse inspection out of obedience to Luomen’s boundary (`死体には触れるな` “do not touch corpses”). |
| `AP-O-0009` (`NO-09`) | `S16`–`S58` | Immune to Jinshi’s theatrical beauty across 10+ meetings, blushing solely at his unmasked childlike smile (`あまりに幼い笑顔` “an overly childlike smile”, `S58 P0108`–`P0110`); alongside mundane food/work baselines (`S11 P0002`, `S19 P0006`, `S29 P0101`, `S40 P0017`, `S41 P0007`, `S53 P0123`). |

## Descriptive reconstruction coverage obligations (`AP-RC-0001`–`0005`, readiness `NOT_ASSESSED`)

- **`AP-RC-0001` (`AP-SUB-001`, `NOT_ASSESSED`):** Maomao’s unattested biological parentage and pre-kidnapping childhood history.
- **`AP-RC-0002` (`AP-SUB-002`, `NOT_ASSESSED`):** Jinshi’s confirmed personal name, exact official rank, and bodily status (`AP-D-0001`).
- **`AP-RC-0003` (`AP-SUB-008`, `NOT_ASSESSED`):** Gaoshun’s reconciliation of Outer Court military seating (`S36 P0043`) with Rear Palace eunuch access.
- **`AP-RC-0004` (Institutional / Consort Roster, `NOT_ASSESSED`):** The three unnamed `宮官` bureaus among `六つの尚` (`S17 P0040`) and the incoming replacement Pure Consort (`淑妃`).
- **`AP-RC-0005` (Secondary Roster, `NOT_ASSESSED`):** Downstream trajectory of Lishu’s reformed food-taster (`S56 P0140`) and Verdigris House’s Three Princesses beyond Pairin’s brief turn.

## Update history

| History ID | Date | Change | Result |
|---|---|---|---|
| AP-CR-H001 | 2026-11-07 | Initialized evidence responsibilities and coverage gaps | No roster, characterization, reconstruction policy or readiness claim |
| AP-CR-H002 | 2026-11-18 | Added the monograph qualification register schema | No subject assessed; no qualification outcome recorded |
| AP-CR-H003 | 2026-12-26 | Added §15.2 Japanese name script, kana/ruby, official spelling/transliteration, and verification-status fields to `AP-SUB-nnn` schema at G0/G1 | Schema aligned with live handoff contract v1.6 prior to V01 admission; zero narrative subjects admitted yet |
| AP-CR-H004 | 2026-12-26 | `AP-TX-0001` (`AP-JP-V01` / `AP-WV-0001`): Registered `AP-SUB-001`–`021` (+ `SOURCE_REQUIRED_ANONYMITY` roster), `AP-CS-0001`–`0012`, `AP-REL-0001`–`0016`, `AP-L-0001`–`0012`, `AP-O-0001`–`0009`, and `AP-RC-0001`–`0005` | Established initial V01 character, relationship, register, and ordinary-life baseline (`1/16` admitted); reconstruction readiness remains `NOT_ASSESSED` |
