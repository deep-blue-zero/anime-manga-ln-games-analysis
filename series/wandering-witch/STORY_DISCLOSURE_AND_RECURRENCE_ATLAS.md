---
title: "Wandering Witch — Story, Disclosure and Recurrence Atlas"
artifact_id: WW_STORY_ATLAS
artifact_type: story_disclosure_recurrence_atlas
version: "1.13"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: WW-INITIAL
authority_scope: "Cumulative index of local units, rules and open endpoints, with the full sequence constraints and recurrence edges; the edges from WW-MAIN-V05 on are in part 2 (WW_STORY_ATLAS_PART_02) and those of WW-MAIN-V01 to V04 in part 3 (WW_STORY_ATLAS_PART_03); the local arguments live in the readings and the unit rows in the annexes"
source_boundary: "WW-MAIN-V01 (WW-WV-0001), WW-MAIN-V02 (WW-WV-0002), WW-MAIN-V03 (WW-WV-0003), WW-MAIN-V04 (WW-WV-0004), WW-MAIN-V05 (WW-WV-0005), WW-MAIN-V06 (WW-WV-0006), WW-MAIN-V07 (WW-WV-0007) and WW-MAIN-V08 (WW-WV-0008) only, with the checkpoint WW-CP-01 at the end of WW-MAIN-V05; main volumes 09–25 and the 2014 Upper and Lower editions unadmitted"
created: 2026-11-07
last_updated: 2026-12-23
---

# Story, disclosure and recurrence atlas

## Responsibility

This atlas relates source-established local units without replacing their full analyses. It preserves each unit's particular causal and interpretive problem, its disclosure frontier, local rules and possible connections. There are **no narrative units or recurrence findings** at INITIAL. The source's actual segmentation must be learned under an authorized run.

## Schemas

| Register / key | Required fields |
|---|---|
| Local unit `WW-U-nnnn` | Witness/version; verified chapter/section and boundaries; segmentation rationale; movements; full-reading route; source-established subjects/setting; central local question; causal conditions/options/consequences; closure/open endpoint; rival account; evidence; limits |
| Sequence constraint `WW-T-nnnn` | Two or more local/event positions; disclosure order; story/travel-time relation with uncertainty; publication/edition relation kept separate; supporting/contrary evidence; feasible alternatives; admitted frontier; mode |
| Knowledge position `WW-K-nnnn` | Narrator/focalizer/subject/reader; proposition; known/believed/rumored/withheld/unknown state; acquisition/disclosure; audience; source evidence; reliability of this act; later revision and retrospective limits |
| Recurrence edge `WW-X-nnnn` | Source units; relation type; exact identity or analogy evidence; meaningful variation; counterinstances; competing grouping; confidence; full comparative argument; allowed generalization scope |
| Local rule/condition `WW-LW-nnnn` | Unit/setting; asserted rule and speaker; observed operation/enforcement; exceptions; who benefits/is constrained; resources/choices; evaluation positions; evidence; whether any cross-unit generalization is supported |
| Open endpoint `WW-OE-nnnn` | Unit; unresolved event/motive/outcome; explicitly absent evidence versus genuine alternatives; character/reader knowledge; future test allowed only within run; linked claim/dispute; closure history |

Recurrence relation types are `SAME_REFERENT_CONFIRMED / POSSIBLE_SAME_REFERENT / SAME_EVENT_RETOLD / FORMAL_RHYME / THEMATIC_ANALOGY / SITUATION_VARIATION / LEXICAL_SIMILARITY / DISTINCT_REFERENT / UNRESOLVED`. `DISTINCT_REFERENT` was added by `WW-GR-0005` (4). A candidate link cannot be silently promoted because a synthesis prefers continuity. Same title/name or similar social function is insufficient alone.

Epistemic modes are `PROSPECTIVE_AT_BOUNDARY / RETROSPECTIVE_WITHIN_ADMITTED_BOUNDARY / EDITION_COMPARATIVE / UNRESOLVED`. Keep the earlier reader's uncertainty even after a later source resolves identity. A main/original comparison stores paired witness identities and cannot overwrite main-lane state.

## Full-argument discipline

Every local-unit record links to the developed full reading. Preserve supporting subjects, mundane activity, language, causal alternatives and ethical positions independent of their usefulness to a recurring subject's development. An atlas blurb is navigation only.

A recurrence proposal must explain selection and exclusion: which units were eligible, which differ, and whether the apparent pattern depends on cherry-picking. A local rule is not world law until evidence supports that scope. A shared structure may host contrary values or different causal mechanisms.

Chronological constraints retain unknowns; do not manufacture dates or one total travel order from disclosure sequence. An unresolved local endpoint remains an analytical result if the source withholds it. Do not search unauthorized later prose or an adaptation to complete the row.

## Update and review

*Amendment of 2026-12-11.* Under [architecture section 5.2](WW_SYNTHESIS_ARCHITECTURE.md#52-standing-reading-configuration-and-physical-layout), the full rows of `WW-U`, `WW-K`, `WW-LW` and `WW-OE` are written in the volume register annex and frozen with the reading. This atlas keeps one index line for each unit, rule and endpoint, the full `WW-T` and `WW-X` rows, and a route to each annex. Where the paragraphs below say to append local records here, that now means: write the full row in the annex and its index line here. An index line carries routes only; wider scope for a rule, or a later identity disclosure, is never written into one as free text.

Create unit keys only after actual segmentation and inspection. At unit/volume closeout, append local records, sequence and knowledge changes, local rules and candidate recurrence edges. Record a scoped no-change finding where a dimension was inspected but yielded no supported change. Add link versions; retain earlier edges and reasons when revised.

At checkpoint, retrieve the full local arguments behind central cross-unit claims. Test identity, chronology and scope separately. Review low-stakes/ordinary material and counterinstances, not only memorable conclusions. A material revision triggers the claim/dependency register and affected persona/specialist outputs.

| Administrative gap | Initial state | Operational consequence | Required next evidence |
|---|---|---|---|
| WW-AA-001 | NO_NARRATIVE_ADMITTED | No local units, places, story events or rules may be populated | Authorized primary inspection and actual boundary mapping |
| WW-AA-002 | Chapter structure and relation of chapter to local story unknown | No presumption of one chapter = one independent tale | Verified source table/spine plus source-grounded segmentation |
| WW-AA-003 | Recurrence and chronology unestablished | No traveler timeline, universal rule or thematic grouping asserted | Specific source routes, alternatives and counterexamples after admission |
| WW-AA-004 | Original/main correspondence unverified | Edition relations cannot resolve main-lane ambiguity | Separate authorized alignment operation; linked WW-SG-003 |

*State after 2026-12-13 (WW-TX-0001).* The table above is the initialized state and is kept as written. WW-AA-001: narrative is admitted for WW-MAIN-V01 only, with fourteen local units recorded below. WW-AA-002: in V01 each of the fourteen numbered chapters is one local unit; the three chapters headed 旅の途中 are separate units joined by edges, and no presumption carries over to later volumes. WW-AA-003: a partial order and fifty-two edges are recorded for V01, with alternatives and counterinstances; no complete travel order and no rule of wider scope follow from them. WW-AA-004: unchanged.

*State after 2026-12-21 (WW-TX-0002).* The initialized table is still kept as written. WW-AA-001: narrative is admitted for WW-MAIN-V01 and WW-MAIN-V02; V02 adds sixteen local units (a prologue, fourteen numbered chapters, an epilogue). WW-AA-002: in V02 each navigation unit is one local unit; the prologue and epilogue are separate units joined by edges, and no presumption carries over to later volumes. WW-AA-003: V02 adds a partial order (WW-T-0601 to 0638) and 167 edges (WW-X-0601 to 0767), with only three V02 chapters fixed after V01 chapter 14; no complete travel order and no rule of wider scope follow. WW-AA-004: unchanged.

*State after 2026-12-21 (WW-TX-0003).* The initialized table is still kept as written. WW-AA-001: narrative is admitted for WW-MAIN-V01 to WW-MAIN-V03; V03 adds fourteen local units, one for each numbered chapter. WW-AA-002: in V03 each numbered chapter is one local unit; the three chapters headed 物々語 are separate units joined by edges, and no presumption carries over to later volumes. WW-AA-003: V03 adds WW-T-0901 to 0914 and 108 edges (WW-X-0901 to 1008); its chapter fourteen shows several narrators who all bear the name イレイナ, so a confirmed narrator edge now settles the name tier only (WW-R-0901), and no complete travel order and no rule of wider scope follow. WW-AA-004: unchanged.

*State after 2026-12-21 (WW-TX-0004).* The initialized table is still kept as written. WW-AA-001: narrative is admitted for WW-MAIN-V01 to WW-MAIN-V04; V04 adds ten local units, one for each numbered chapter. WW-AA-002: in V04 each numbered chapter is one local unit; chapter 1 is a fragment of the line with アムネシア whose main part is chapters 7 to 10, and chapters 7 to 10 are separate units joined by edges; no presumption carries over to later volumes. WW-AA-003: V04 adds WW-T-1201 to 1210 and 26 edges (WW-X-1201 to 1226). Each V04 narrator has its own subject identifier; nine edges are confirmed at the name tier and four at the journey tier, which together place the narrators of chapters 1 and 6 to 10 on one journey within V04 (WW-R-1206 to 1218). This settles nothing about the journey tier of earlier volumes (WW-R-0901); no complete travel order and no rule of wider scope follow. WW-AA-004: unchanged.

*State after 2026-12-23 (WW-TX-0005).* The initialized table is still kept as written. WW-AA-001: narrative is admitted for WW-MAIN-V01 to WW-MAIN-V05; V05 adds nine local units, one for each numbered chapter. WW-AA-002: in V05 each numbered chapter is one local unit; four pairs of chapters are linked by their titles and by edges, and each chapter stays a separate unit; no presumption carries over to later volumes. WW-AA-003: V05 adds WW-T-1501 to 1516 and 67 edges (WW-X-1501 to 1567). Nineteen edges are confirmed (WW-R-1507 to 1525): five give a narrator the name イレイナ, two join the narrators of two chapters within V05, eleven concern other persons, one a map. Chapters 4, 6 (main part) and parts of chapter 9 are narrated by other persons, and three narrators are never named. No confirmed edge joins a V05 narrator named イレイナ to a narrator of an earlier volume at the journey tier; no complete travel order and no rule of wider scope follow. WW-AA-004: unchanged.

*State after 2026-12-23 (WW-TX-0006).* The initialized table is still kept as written. WW-AA-001: narrative is admitted for WW-MAIN-V01 to WW-MAIN-V06; V06 adds eight local units, one for each chapter. WW-AA-002: in V06 each chapter is one local unit; no presumption carries over to later volumes. WW-AA-003: V06 adds WW-T-1801 to 1810 and 23 edges (WW-X-1801 to 1823): 3 confirmed at the name tier (WW-R-1803 to 1805), 10 possible, 9 unresolved, 1 `SITUATION_VARIATION`. No edge of V06 is confirmed at the journey tier; no complete travel order and no rule of wider scope follow. WW-AA-004: unchanged.

*State after 2026-12-23 (WW-TX-0007).* The initialized table is still kept as written. WW-AA-001: narrative is admitted for WW-MAIN-V01 to WW-MAIN-V07; V07 adds ten local units, one for each chapter. WW-AA-002: in V07 each chapter is one local unit; chapters 7 to 10 are one continued story kept as four units, and no presumption carries over to later volumes. WW-AA-003: V07 adds WW-T-2101 to 2112 and 30 edges (WW-X-2101 to 2130). Of these, 10 are confirmed as the same referent and 4 as the same event retold, 9 are possible and 7 unresolved. No complete travel order and no rule of wider scope follow. WW-AA-004: unchanged.

*State after 2026-12-23 (WW-TX-0008).* The initialized table is still kept as written. WW-AA-001: narrative is admitted for WW-MAIN-V01 to WW-MAIN-V08; V08 adds seven local units, one for each chapter. WW-AA-002: in V08 each chapter is one local unit; chapter 1 is kept as a unit although its story is told in chapter 7, and no presumption carries over to later volumes. WW-AA-003: V08 adds WW-T-2401 to 2419 and 45 edges (WW-X-2401 to 2445). Of these, 18 are confirmed as the same referent and 1 as the same event retold, 16 are possible and 8 unresolved; 1 is a formal rhyme and 1 a variation of a situation. No complete travel order and no rule of wider scope follow. WW-AA-004: unchanged.

## Local unit index

One line per local unit. `Annex` and `Reading` route to the full record and the full argument.

| Unit | Volume and chapter | Label | Annex | Reading |
|---|---|---|---|---|
| WW-U-0301 | V01 第一章〈魔法使いの国〉 | サヤとの出会い、ブローチの紛失、飛行の稽古、半年後の新聞 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) B | [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D WW-U-0301 |
| WW-U-0302 | V01 第二章〈花のように可憐な彼女〉 | 花束、門兵の兄妹、花畑 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) B | [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D WW-U-0302 |
| WW-U-0303 | V01 第三章〈旅の途中：妹を捜す筋肉男の話〉 | 森の獣道での巨漢との出会い | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) B | [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D WW-U-0303 |
| WW-U-0304 | V01 第四章〈資金調達〉 | 占い師の商売、偽の硬貨、若い王の依頼 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) B | [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D WW-U-0304 |
| WW-U-0305 | V01 第五章〈旅の途中：勝負の決まらない二人の男の話〉 | 手品をする兄弟の勝負と、巨漢の再登場 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) B | [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D WW-U-0305 |
| WW-U-0306 | V01 第六章〈瓶詰めの幸せ〉 | 幸せを集める少年エミルと、村長の家の使用人ニノ | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) B | [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D WW-U-0306 |
| WW-U-0307 | V01 第七章〈勝負を始める前に〉 | 東西に分かれた国と、決着しない王と王女 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) B | [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D WW-U-0307 |
| WW-U-0308 | V01 第八章〈旅の途中：女の子を取り合う二人の男の話〉 | 競走の賞品とされた女の子と、二人の男 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) B | [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D WW-U-0308 |
| WW-U-0309 | V01 第九章〈魔女見習いイレイナ〉 | 合格の日と、星屑の魔女フランのもとでの一年 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) B | [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D WW-U-0309 |
| WW-U-0310 | V01 第十章〈緩やかに歩み寄る穏やかな死〉 | 病人アベルと、ミナの身代わりの依頼 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) B | [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D WW-U-0310 |
| WW-U-0311 | V01 第十一章〈不細工を虐げる国〉 | 二重の門の国と、外側の魔法使いの女性 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) B | [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D WW-U-0311 |
| WW-U-0312 | V01 第十二章〈民なき国の王女〉 | 滅んだ国の王女ミラロゼと、黒い竜 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) B | [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D WW-U-0312 |
| WW-U-0313 | V01 第十三章〈旅の始まり〉 | ニケの本、三つの約束、旅立ち | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) B | [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D WW-U-0313 |
| WW-U-0314 | V01 第十四章〈王立セレステリア〉 | 学校の国での、師フランとの再会と別れ | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) B | [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D WW-U-0314 |
| WW-U-0601 | V02 プロローグ | 樹の下の雨宿り | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0601 |
| WW-U-0602 | V02 第一章〈魔法使いのための国〉 | 魔法使いのための国の列車と発明家 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0602 |
| WW-U-0603 | V02 第二章〈平和的な武器の使い方〉 | 争う二つの村と武器の依頼 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0603 |
| WW-U-0604 | V02 第三章〈逃げる王女。追うのは誰か〉 | 逃げる王女と追う者 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0604 |
| WW-U-0605 | V02 第四章〈目撃情報〉 | すれ違った男についての証言 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0605 |
| WW-U-0606 | V02 第五章〈お洒落の先駆者たち〉 | 流行の替わる国と旅人の服 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0606 |
| WW-U-0607 | V02 第六章〈雪がとけるまでに〉 | エリーゼと役人の依頼、雪どけ | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0607 |
| WW-U-0608 | V02 第七章〈残された遺産〉 | 父の遺産を掘る男 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0608 |
| WW-U-0609 | V02 第八章〈正直者の国〉 | 噓のつけない国とサヤとの再会 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0609 |
| WW-U-0610 | V02 第九章〈爆弾の話〉 | 爆弾をめぐる二つの国 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0610 |
| WW-U-0611 | V02 第十章〈土産話〉 | 師フランとの再会と失くした原稿 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0611 |
| WW-U-0612 | V02 第十一章〈怠け者を狩る者たち〉 | 怠け者を狩る調査局 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0612 |
| WW-U-0613 | V02 第十二章〈蘇る死者の楽園〉 | グールの国と日記 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0613 |
| WW-U-0614 | V02 第十三章〈故郷のために〉 | 故郷のために狩る人々 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0614 |
| WW-U-0615 | V02 第十四章〈古びた国とネコ神さまの再生〉 | 古びた国とネコ神さま | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0615 |
| WW-U-0616 | V02 エピローグ | 樹への帰還 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) B | [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D WW-U-0616 |
| WW-U-0901 | V03 第一章〈ある女性の悩み〉 | 占い師の真似事と相談の女性 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) B | [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D WW-U-0901 |
| WW-U-0902 | V03 第二章〈安らかなまどろみ〉 | 夢に落ちた国とシャルロッテ | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) B | [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D WW-U-0902 |
| WW-U-0903 | V03 第三章〈ある日の新聞〉 | 記事を改変する国の新聞とカフェ | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) B | [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D WW-U-0903 |
| WW-U-0904 | V03 第四章〈ぶどう踏みの少女〉 | 二つの村のぶどう祭りと十年後の枠 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) B | [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D WW-U-0904 |
| WW-U-0905 | V03 第五章〈物々語：小賢しい師匠と賢しい弟子〉 | 修行の頃の話す薬 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) B | [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D WW-U-0905 |
| WW-U-0906 | V03 第六章〈甘菓子と新米旅人〉 | スイーツの国と新米旅人サビーネ | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) B | [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D WW-U-0906 |
| WW-U-0907 | V03 第七章〈物々語：賢しい弟子と生ける物〉 | 物を人に変える魔法と往復書簡 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) B | [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D WW-U-0907 |
| WW-U-0908 | V03 第八章〈十年目の終戦〉 | セリアルの終戦十年とベンチの生き物 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) B | [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D WW-U-0908 |
| WW-U-0909 | V03 第九章〈物々語：廃墟に蔓延る〉 | 人の姿のほうきと物の国 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) B | [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D WW-U-0909 |
| WW-U-0910 | V03 第十章〈狼男もしくは別の何かの話〉 | 狼男を名乗る男 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) B | [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D WW-U-0910 |
| WW-U-0911 | V03 第十一章〈遡る嘆き〉 | ロストルフの遡行とエステル | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) B | [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D WW-U-0911 |
| WW-U-0912 | V03 第十二章〈旅人が刻む壁〉 | 壁の国と四つの区間 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) B | [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D WW-U-0912 |
| WW-U-0913 | V03 第十三章〈切り裂き魔〉 | 髪を切る切り裂き魔とシーラ | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) B | [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D WW-U-0913 |
| WW-U-0914 | V03 第十四章〈ありとあらゆるありふれた灰の魔女の物語〉 | 多くの私の国と本 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) B | [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D WW-U-0914 |
| WW-U-1201 | V04 第一章〈忘却の都〉 | 水浸しの廃墟の都と記憶を失う同行者 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) B | [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D WW-U-1201 |
| WW-U-1202 | V04 第二章〈虚構の魔女〉 | スパイ組織の人形と一年後のサヤ | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) B | [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D WW-U-1202 |
| WW-U-1203 | V04 第三章〈好き嫌い〉 | サヤに魔法を教える日々と好き嫌い | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) B | [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D WW-U-1203 |
| WW-U-1204 | V04 第四章〈林檎殺人事件〉 | 森の奥の宿の林檎の事件 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) B | [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D WW-U-1204 |
| WW-U-1205 | V04 第五章〈とるに足らない物語〉 | 美食家と読書家の二つの小話 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) B | [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D WW-U-1205 |
| WW-U-1206 | V04 第六章〈水没街区〉 | 水没街区と古都ローリア | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) B | [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D WW-U-1206 文の限りは WW-R-9080（2026-12-23） |
| WW-U-1207 | V04 第七章〈忘却紀行のアムネシア〉 | アルベッドの収容所とアムネシアとの出会い | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) B | [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D WW-U-1207 |
| WW-U-1208 | V04 第八章〈勇者と飛竜と生贄と〉 | 台座の剣の村と飛竜の生贄 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) B | [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D WW-U-1208 |
| WW-U-1209 | V04 第九章〈街は氷に覆われて〉 | 氷に覆われた国とルーデラの手紙 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) B | [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D WW-U-1209 |
| WW-U-1210 | V04 第十章〈忘却帰郷のアムネシア〉 | エストの忘却帰郷の刑とアムネシアの帰郷 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) B | [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D WW-U-1210 |
| WW-U-1501 | V05 第一章〈とある魔女の過去語り〉 | 秋の古民家で、聞き手に旅の話を始める夜 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) B | [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D WW-U-1501 |
| WW-U-1502 | V05 第二章〈城下街フリージア：クチナシの伝書鳩〉 | 筆談の局員と郵便局の帽子、誤配の恋文 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) B | [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D WW-U-1502 |
| WW-U-1503 | V05 第三章〈城下街フリージア：籠の中のプルメリア〉 | 塔の王女と大怪盗の恋文、記者との出奔 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) B | [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D WW-U-1503 文の限りは WW-R-9088（2026-12-23） |
| WW-U-1504 | V05 第四章〈二人の師匠〉 | フランとシーラの師匠、骨董堂の捕縛と魔女名 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) B | [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D WW-U-1504 |
| WW-U-1505 | V05 第五章〈かわいいは正義〉 | 可愛い人を祭り上げる国と名のない語り手 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) B | [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D WW-U-1505 |
| WW-U-1506 | V05 第六章〈新婚旅行と幸せの百合の花〉 | 姉妹と新婚の二人、噂の百合の花 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) B | [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D WW-U-1506 |
| WW-U-1507 | V05 第七章〈幸せの黄色い花〉 | 枯れた花畑と黄色い花を持つ男 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) B | [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D WW-U-1507 |
| WW-U-1508 | V05 第八章〈とある少女の未来語り〉 | 市街ローレントの予言者アネモネ | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) B | [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D WW-U-1508 |
| WW-U-1509 | V05 第九章〈二人の弟子〉 | クノーツでの入れ替わりと、二組の師弟 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) B | [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D WW-U-1509 |
| WW-U-1801 | V06 第一章〈競箒〉 | ほうきの競技と、ドロシーの組 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) B | [V06 精読](readings/WW_MAIN_V06_READING_LOCAL_UNITS.md) D WW-U-1801 |
| WW-U-1802 | V06 第二章〈盗人と母〉 | 盗賊の男と、その母 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) B | [V06 精読](readings/WW_MAIN_V06_READING_LOCAL_UNITS.md) D WW-U-1802 |
| WW-U-1803 | V06 第三章〈誠実な政治家〉 | 大統領選挙と、ローリーとマシュー | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) B | [V06 精読](readings/WW_MAIN_V06_READING_LOCAL_UNITS.md) D WW-U-1803 |
| WW-U-1804 | V06 第四章〈病と魔女とほうきの物語〉 | 病む語り手と、人の姿のほうきの日記 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) B | [V06 精読](readings/WW_MAIN_V06_READING_LOCAL_UNITS.md) D WW-U-1804 |
| WW-U-1805 | V06 第五章〈呪われた奴隷〉 | 迷いの森の家と、一週間前の宿屋 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) B | [V06 精読](readings/WW_MAIN_V06_READING_LOCAL_UNITS.md) D WW-U-1805 |
| WW-U-1806 | V06 第六章〈こども魔女のイレイナさん〉 | 縮んだ語り手とプリシラ、マッチの街 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) B | [V06 精読](readings/WW_MAIN_V06_READING_LOCAL_UNITS.md) D WW-U-1806 |
| WW-U-1807 | V06 第七章〈女心を知るためには〉 | インキュバスの男への助言 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) B | [V06 精読](readings/WW_MAIN_V06_READING_LOCAL_UNITS.md) D WW-U-1807 |
| WW-U-1808 | V06 第八章〈アリアドネの七日間〉 | ラトリタ共和国の学園の七日間 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) B | [V06 精読](readings/WW_MAIN_V06_READING_LOCAL_UNITS.md) D WW-U-1808 |
| WW-U-2101 | V07 chapter 1 〈昔々、あるところに〉 (Long, Long Ago, in a Certain Place) | A second-hand bookshop, and an old tale that breaks off where it begins | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) B | [V07 reading](readings/WW_MAIN_V07_READING_LOCAL_UNITS.md) D WW-U-2101 |
| WW-U-2102 | V07 chapter 2 〈嘘まみれのシャロン様〉 (シャロン-sama, Covered in Lies) | A girl who falsely calls herself a witch, and putting down robbers | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) B | [V07 reading](readings/WW_MAIN_V07_READING_LOCAL_UNITS.md) D WW-U-2102 |
| WW-U-2103 | V07 chapter 3 〈目には見えないもの〉 (What the Eyes Cannot See) | A person who cannot see, and a person whose eyes turn people to stone | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) B | [V07 reading](readings/WW_MAIN_V07_READING_LOCAL_UNITS.md) D WW-U-2103 |
| WW-U-2104 | V07 chapter 4 〈石膏像と魔女たちの話〉 (The Story of the Plaster Statue and the Witches) | One statue of a goddess and three narrators | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) B | [V07 reading](readings/WW_MAIN_V07_READING_LOCAL_UNITS.md) D WW-U-2104 |
| WW-U-2105 | V07 chapter 5 〈美人だけの村〉 (The Village of Beauties Only) | A village before the harvest festival | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) B | [V07 reading](readings/WW_MAIN_V07_READING_LOCAL_UNITS.md) D WW-U-2105 |
| WW-U-2106 | V07 chapter 6 〈分かり合えない人とケモノの物語〉 (The Tale of a Human and a Beast Who Cannot Understand Each Other) | The dragon whose seal has come undone, and a witch | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) B | [V07 reading](readings/WW_MAIN_V07_READING_LOCAL_UNITS.md) D WW-U-2106 |
| WW-U-2107 | V07 chapter 7 〈星霜の旅々：田舎に厳しい都会の秋〉 (Journeys of the Passing Years: The City's Autumn, Hard on Country Folk) | アルテ picks up the watch | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) B | [V07 reading](readings/WW_MAIN_V07_READING_LOCAL_UNITS.md) D WW-U-2107 |
| WW-U-2108 | V07 chapter 8 〈星霜の旅々：悠久の刻〉 (Journeys of the Passing Years: The Everlasting Hours) | The library of four hundred years ago, and the owner of the watch | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) B | [V07 reading](readings/WW_MAIN_V07_READING_LOCAL_UNITS.md) D WW-U-2108 |
| WW-U-2109 | V07 chapter 9 〈星霜の旅々：花咲く記憶〉 (Journeys of the Passing Years: Memories in Bloom) | The golem's attack seven years earlier | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) B | [V07 reading](readings/WW_MAIN_V07_READING_LOCAL_UNITS.md) D WW-U-2109 |
| WW-U-2110 | V07 chapter 10 〈星霜の旅々：おともだち〉 (Journeys of the Passing Years: Friends) | The watch is thrown away, and the teacher leaves | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) B | [V07 reading](readings/WW_MAIN_V07_READING_LOCAL_UNITS.md) D WW-U-2110 |
| WW-U-2401 | V08 chapter 1 〈大切な人のための大切な日〉 (An Important Day for an Important Person) | A narrator without a name leaves a room to meet a woman without a name | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) B | [V08 reading](readings/WW_MAIN_V08_READING_LOCAL_UNITS.md) D WW-U-2401 |
| WW-U-2402 | V08 chapter 2 〈不死の病〉 (The Sickness of Not Dying) | A mage who cannot die, a poisoned pond and an epidemic | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) B | [V08 reading](readings/WW_MAIN_V08_READING_LOCAL_UNITS.md) D WW-U-2402 |
| WW-U-2403 | V08 chapter 3 〈よそはよそ〉 (Others Are Others) | Two capitals and one white flower | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) B | [V08 reading](readings/WW_MAIN_V08_READING_LOCAL_UNITS.md) D WW-U-2403 |
| WW-U-2404 | V08 chapter 4 〈悪の組織へようこそ〉 (Welcome to the Evil Organisation) | A theme café, a den of evil and a stray shot | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) B | [V08 reading](readings/WW_MAIN_V08_READING_LOCAL_UNITS.md) D WW-U-2404 |
| WW-U-2405 | V08 chapter 5 〈猫耳喫茶へようこそ〉 (Welcome to the Cat-Ear Café) | A shop with cat ears and a powder | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) B | [V08 reading](readings/WW_MAIN_V08_READING_LOCAL_UNITS.md) D WW-U-2405 |
| WW-U-2406 | V08 chapter 6 〈フレデリカ〉 (フレデリカ, Furederika) | Twin sisters and an exchanged memory | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) B | [V08 reading](readings/WW_MAIN_V08_READING_LOCAL_UNITS.md) D WW-U-2406 |
| WW-U-2407 | V08 chapter 7 〈星屑が降る夜〉 (The Night Stardust Falls) | A girl of twenty-two years before in the ruin of her country | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) B | [V08 reading](readings/WW_MAIN_V08_READING_LOCAL_UNITS.md) D WW-U-2407 |

## Sequence constraints (WW-T)

Rows WW-T-0301 to WW-T-0314 relate units of WW-MAIN-V01. Chapter numbers in them are chapters of that volume, and the argument is in [V01 精読](readings/WW_MAIN_V01_READING.md) E 2. The annex of the volume holds a frozen copy (section L).

### WW-T-0301 — イレイナの経歴の線

- **Events related:** 第十三章の幼い日の約束〔V01 s027.b0016–0030〕、第九章の合格と修行〔V01 s019.b0014–0015〕〔V01 s019.b0267〕、魔女名〔V01 s021.b0006〕、第十三章の宣言と旅立ち〔V01 s027.b0043–0149〕。
- **Order of telling:** 第九章が先、第十三章が後。第十三章の初めの場面が、最も古い。
- **Story-time relation and uncertainty:** 幼い日 → 十四歳で魔女見習い → 一年の修行 → 魔女 → 数日後に宣言 → 翌日に旅立ち。順序は確か。幼い日の年齢は書かれない。
- **Supporting evidence:** 十四歳〔V01 s019.b0026〕〔V01 s027.b0037〕。一年〔V01 s019.b0267〕。第十三章が、十四歳と師の修行を自分で挙げる〔V01 s027.b0037–0039〕。〈数日が経った頃〉〔V01 s027.b0043〕。〈その翌日〉の支度〔V01 s027.b0116〕。
- **Contrary evidence:** なし。第九章は旅に出ることに触れないが、食い違いではない。
- **Feasible alternative orderings:** なし。
- **Admitted frontier:** V01 の巻末。
- **Mode:** DIRECTLY_STATED（年齢、年数）と、二章の突き合わせによる INFERENCE。確度は高。

### WW-T-0302 — 旅立ちから第一章の本編まで、約二年

- **Events related:** 第十三章の旅立ち〔V01 s027.b0143–0149〕と、第一章の滞在〔V01 s009.b0004〕。
- **Order of telling:** 第一章が先、第十三章が十二章後。
- **Story-time relation and uncertainty:** 第一章は、旅立ちの約二年後。概数である。
- **Supporting evidence:** ブローチを二年身に着けていた〔V01 s009.b0233〕。魔女になってから旅立ちまでは数日〔V01 s027.b0043〕。
- **Contrary evidence:** 二年という数は、感慨の中の概数である。
- **Feasible alternative orderings:** なし。第一章を旅の始まりとする順序は、二年という言葉と合わない。
- **Admitted frontier:** V01 の巻末。
- **Mode:** INFERENCE。確度は高。

### WW-T-0303 — 第一章の本編から後日談まで、およそ六か月

- **Events related:** 第一章の別れ〔V01 s011.b0004–0005〕と、新聞を読む場面〔V01 s011.b0009–0033〕。
- **Order of telling:** 同じ章の中で、順に語られる。
- **Story-time relation and uncertainty:** 国を去ってから、およそ六か月後。
- **Supporting evidence:** 〔V01 s011.b0009–0011〕。
- **Contrary evidence:** なし。
- **Feasible alternative orderings:** なし。
- **Admitted frontier:** V01 の巻末。
- **Mode:** DIRECTLY_STATED。確度は高。

### WW-T-0304 — 後日談と第十四章

- **Events related:** 新聞を読む場面〔V01 s011.b0016–0033〕と、王立セレステリアの三日間。
- **Order of telling:** 第一章の後日談が先、第十四章が最後。
- **Story-time relation and uncertainty:** 第十四章は後日談より後。旅立ちからは約三年で、後日談（約二年半）と矛盾しない。
- **Supporting evidence:** イレイナは、サヤが故郷で特訓中だろうと言う〔V01 s029.b0157〕。帰郷を知ったのは新聞による〔V01 s011.b0027〕。師と別れて三年〔V01 s029.b0284〕。
- **Contrary evidence:** 別れの前にサヤと将来の計画を話した可能性は残る。ただし第一章は、それを書かない。
- **Feasible alternative orderings:** 後日談より前の旅の途中とする順序。三年と二年半の差が小さいので、年数だけでは除けない。帰郷の知識が除く。
- **Admitted frontier:** V01 の巻末。
- **Mode:** INFERENCE。確度は高。

### WW-T-0305 — 第九章の語る今と、第十四章

- **Events related:** 第九章の語る今〔V01 s019.b0025〕と、第十四章の出来事。
- **Order of telling:** 第九章が先。
- **Story-time relation and uncertainty:** 十四歳の約四年後が、第九章の語る今である。旅立ちの約三年後に当たり、第十四章の頃と重なる。どちらが先かは決まらない。
- **Supporting evidence:** 〔V01 s019.b0025–0026〕〔V01 s019.b0267〕〔V01 s029.b0284〕。
- **Contrary evidence:** 四年も三年も概数で、そのうえ〈だいたい〉〈くらい〉が付く。概数どうしの比較である。
- **Feasible alternative orderings:** 第十四章の前、同じ頃、後のどれも成り立つ。
- **Admitted frontier:** V01 の巻末。
- **Mode:** INFERENCE。確度は中。

### WW-T-0306 — 第三章、第五章、第八章

- **Events related:** 巨漢との三度の出会い。
- **Order of telling:** 章の順のとおり。
- **Story-time relation and uncertainty:** 第三章 → 数日後に第五章 → その後に第八章。間隔の数は重く見ない。
- **Supporting evidence:** 〔V01 s015.b0126–0131〕〔V01 s018.b0183–0189〕〔V01 s018.b0265–0266〕。
- **Contrary evidence:** 第五章と第八章の〈数日前〉は、同じ一文の繰り返しである。
- **Feasible alternative orderings:** なし。
- **Admitted frontier:** V01 の巻末。
- **Mode:** DIRECTLY_STATED（相互の認知）。順序の確度は高、日数の確度は低。

### WW-T-0307 — 第七章と第八章

- **Events related:** 東西に分かれた国の滞在と、森の道。
- **Order of telling:** 章の順のとおり。
- **Story-time relation and uncertainty:** 第七章が先。間隔は〈先日〉とだけ言われる。
- **Supporting evidence:** 〔V01 s018.b0007〕〔V01 s017.b0034–0037〕。
- **Contrary evidence:** 国の名は、どちらの章にもない。
- **Feasible alternative orderings:** なし。
- **Admitted frontier:** V01 の巻末。
- **Mode:** DIRECTLY_STATED と、国の同定による INFERENCE（WW-X-0307）。確度は高。

### WW-T-0308 — 第七章と、第三章および第五章

- **Events related:** 東西に分かれた国の滞在と、巨漢との初めの二度の出会い。
- **Order of telling:** 第三章、第五章、第七章の順に語られる。
- **Story-time relation and uncertainty:** 決まらない。どれも第八章より前である。
- **Supporting evidence:** 第八章が、両方を過去のこととして挙げる〔V01 s018.b0007–0008〕。
- **Contrary evidence:** 第七章の本文に、巨漢への言及はない。東洋の街並みは初めてかもしれないという一言〔V01 s017.b0040〕は、順序の手がかりにならない。
- **Feasible alternative orderings:** 第七章が第三章の前。第三章と第五章の間。第五章の後。三つとも成り立つ。
- **Admitted frontier:** V01 の巻末。
- **Mode:** UNKNOWN。

### WW-T-0309 — 第四章と第五章

- **Events related:** 偽の占いで稼いだ国と、手品の兄弟との出会い。
- **Order of telling:** 第四章が先、第五章が次。
- **Story-time relation and uncertainty:** 第四章が第五章の少し前だという仮説。
- **Supporting evidence:** 人を騙して金を稼ぐという言葉を、語り手が耳の痛い話と受ける〔V01 s015.b0140–0141〕。第四章の商売〔V01 s014.b0198〕が、その中身と合う。
- **Contrary evidence:** 耳の痛さは別のことでも説明がつく。第四章の〈数日〉は、その国での日数である。語り手が同じ人であることは、確認されていない（WW-X-0303）。
- **Feasible alternative orderings:** 前後が逆の順序。間の空いた順序。
- **Admitted frontier:** V01 の巻末。
- **Mode:** HYPOTHESIS。確度は低から中。

### WW-T-0310 — 第六章と第一章

- **Events related:** 瓶の村と、魔法使いの国。
- **Order of telling:** 第一章が先。
- **Story-time relation and uncertainty:** WW-X-0305 が成り立つなら、第六章は第一章より後である。
- **Supporting evidence:** 語り手が、以前に出会った東洋出身の魔女見習いを思い出す〔V01 s016.b0114〕。
- **Contrary evidence:** 名がない。WW-X-0305 が成り立てば、見習いという呼び名〔V01 s016.b0114〕から、後日談より後と推せる（条件つき、中）。別れの時の見込みか、緩い呼び方という読みは残る。
- **Feasible alternative orderings:** WW-X-0305 が成り立たなければ、決まらない。
- **Admitted frontier:** V01 の巻末。
- **Mode:** INFERENCE（条件付き）。確度は中。

### WW-T-0311 — 浮いている章

- **Events related:** 第二章、第四章、第十章、第十一章、第十二章。
- **Order of telling:** 章の順に語られる。
- **Story-time relation and uncertainty:** 旅の年月の中のどこにあるか、決まらない。第十二章は、魔女名を授かった後だとだけ言える〔V01 s026.b0246〕〔V01 s021.b0006〕。
- **Supporting evidence:** どの章にも、ほかの章の出来事への言及がない。
- **Contrary evidence:** 第二章は、先生との修行の後だと言う〔V01 s012.b0149〕。旅の章なら、当然の条件である。
- **Feasible alternative orderings:** どの並べ方も成り立つ。
- **Admitted frontier:** V01 の巻末。
- **Mode:** UNKNOWN。

### WW-T-0312 — 第十二章の前に泊まった村

- **Events related:** 地図を渡した村長の村〔V01 s026.b0005〕と、第六章の村、第十章の村。
- **Order of telling:** 第六章、第十章、第十二章の順。
- **Story-time relation and uncertainty:** 三つは別の村である。第十二章が第十章の直後だという読みは、支えを失う。
- **Supporting evidence:** 第十二章の村には泊まった〔V01 s026.b0005〕。第十章の村では、泊まる誘いを断った〔V01 s024.b0152–0154〕。第六章の村でも泊まっていない〔V01 s016.b0277–0286〕。
- **Contrary evidence:** なし。
- **Feasible alternative orderings:** なし（同じ村とする読みは除かれる）。
- **Admitted frontier:** V01 の巻末。
- **Mode:** OBSERVATION と INFERENCE。確度は高。

### WW-T-0313 — 〈旅の途中〉の鎖と、経歴の線

- **Events related:** 第三、五、七、八章の鎖と、第一章、後日談、第十四章の点。
- **Order of telling:** 二つの列が、入り混じって語られる。
- **Story-time relation and uncertainty:** 前後は決まらない。
- **Supporting evidence:** なし。第八章の終わりの後日の噂〔V01 s018.b0277〕は、語る今が出来事より後だとだけ示す。
- **Contrary evidence:** なし。
- **Feasible alternative orderings:** 鎖の全体が第一章より前、間、後のどれも成り立つ。
- **Admitted frontier:** V01 の巻末。
- **Mode:** UNKNOWN。

### WW-T-0314 — 章ごとの語る時点

- **Events related:** 各章の語りの今。
- **Order of telling:** 章ごと。
- **Story-time relation and uncertainty:** 一つの固定した時点から全章を語っているかどうかは、決まらない。
- **Supporting evidence:** 第九章だけが、数で示す〔V01 s019.b0025〕。記憶をぼかす箇所〔V01 s012.b0057〕〔V01 s029.b0263〕。後日の知識〔V01 s018.b0277〕。
- **Contrary evidence:** 第四章の終わりと、第十二章の隠れ場所は、場面の中の現在で語られる〔V01 s014.b0372–0381〕〔V01 s026.b0303〕。
- **Feasible alternative orderings:** 一つの時点から、言い方だけを変えて語っている。章ごとに時点が違う。どちらも成り立つ。
- **Admitted frontier:** V01 の巻末。
- **Mode:** UNKNOWN。時制を、語る位置の証拠に使わない。


Rows WW-T-0601 to WW-T-0638 relate units of WW-MAIN-V02, some to units of V01. Chapter numbers in them are V02 chapters unless 第一巻 is written. The argument is in [V02 精読](readings/WW_MAIN_V02_READING.md) E and in the unit readings of [the local-units part](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md); the annex holds a frozen copy (section L). The V02 records were built from the principal's one-line rows and their locators: where a field says that the row has no such field, the full argument is in the route and the gap is an evidence debt of the reading (V02 精読 K).

### WW-T-0601 — この雨宿りと以後の章の前後

- **Events related:** この雨宿りと以後の章の前後。 〔V02 s011.b0004〕〔V02 s011.b0020–0022〕
- **Order of telling:** 語られる単位：プロローグ。
- **Story-time relation and uncertainty:** この雨宿りと以後の章の前後（この単位では未決。U16 で見直す）
- **Supporting evidence:** 〔V02 s011.b0004〕〔V02 s011.b0020–0022〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0601。[V02 精読](readings/WW_MAIN_V02_READING.md) I。

### WW-T-0602 — プロローグの雨と第一章の冒頭の雨上がり

- **Events related:** プロローグの雨と第一章の冒頭の雨上がり。 〔V02 s011.b0017–0020〕〔V02 s012.b0004–0007〕
- **Order of telling:** 語られる単位：プロローグ、第一章。
- **Story-time relation and uncertainty:** プロローグの雨と第一章の冒頭の雨上がり。続きか別の雨か未決
- **Supporting evidence:** 〔V02 s011.b0017–0020〕〔V02 s012.b0004–0007〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0602。

### WW-T-0603 — 本来の依頼、東での仕事、西での仕事の前後

- **Events related:** 本来の依頼、東での仕事、西での仕事の前後。 〔V02 s013.b0139–0150〕
- **Order of telling:** 語られる単位：第二章。
- **Story-time relation and uncertainty:** 本来の依頼、東での仕事、西での仕事の前後。東が西より先なのは確定。依頼の時期は未決（前に傾く）
- **Supporting evidence:** 〔V02 s013.b0139–0150〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0603。

### WW-T-0604 — 秋のこの日と、プロローグの春、前の二章との前後

- **Events related:** 秋のこの日と、プロローグの春、前の二章との前後。 〔V02 s014.b0004〕〔V02 s014.b0022〕〔V02 s011.b0004〕
- **Order of telling:** 語られる単位：プロローグ、第三章。
- **Story-time relation and uncertainty:** 秋のこの日と、プロローグの春、前の二章との前後（未決）。直前の滞在は水車の都
- **Supporting evidence:** 〔V02 s014.b0004〕〔V02 s014.b0022〕〔V02 s011.b0004〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0604。

### WW-T-0605 — この日の後、別の国で噂を聞く時

- **Events related:** この日の後、別の国で噂を聞く時。 〔V02 s016.b0059–0068〕
- **Order of telling:** 語られる単位：第三章。
- **Story-time relation and uncertainty:** この日の後、別の国で噂を聞く時。語る時はさらに後
- **Supporting evidence:** 〔V02 s016.b0059–0068〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0604。

### WW-T-0606 — この日と前章との前後

- **Events related:** この日と前章との前後。 〔V02 s017.b0010–0014〕〔V02 s014.b0081〕
- **Order of telling:** 語られる単位：第三章、第四章。
- **Story-time relation and uncertainty:** この日と前章との前後（未決）。前章の貿易路とは別の道と見る
- **Supporting evidence:** 〔V02 s017.b0010–0014〕〔V02 s014.b0081〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0605。

### WW-T-0607 — 夏の名残のある秋

- **Events related:** 夏の名残のある秋。 〔V02 s018.b0004〕〔V02 s018.b0012〕〔V02 s014.b0004–0006〕
- **Order of telling:** 語られる単位：第三章、第五章。
- **Story-time relation and uncertainty:** 夏の名残のある秋。第三章の秋より早い時期に見える。同じ年なら章の順と逆。年は未決
- **Supporting evidence:** 〔V02 s018.b0004〕〔V02 s018.b0012〕〔V02 s014.b0004–0006〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0606。[V02 精読](readings/WW_MAIN_V02_READING.md) E。

### WW-T-0608 — この冬と、前の章の秋、プロローグの春との前後

- **Events related:** この冬と、前の章の秋、プロローグの春との前後。 〔V02 s019.b0004〕〔V02 s018.b0012〕〔V02 s014.b0004〕〔V02 s011.b0004〕
- **Order of telling:** 語られる単位：プロローグ、第三章、第五章、第六章。
- **Story-time relation and uncertainty:** この冬と、前の章の秋、プロローグの春との前後（未決）
- **Supporting evidence:** 〔V02 s019.b0004〕〔V02 s018.b0012〕〔V02 s014.b0004〕〔V02 s011.b0004〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。

### WW-T-0609 — 墓の前の別れと、役人への報告

- **Events related:** 墓の前の別れと、役人への報告。 〔V02 s019.b0585〕〔V02 s019.b0604〕〔V02 s019.b0608〕〔V02 s019.b0627〕
- **Order of telling:** 語られる単位：第六章。
- **Story-time relation and uncertainty:** 墓の前の別れと、役人への報告。語る順は報告が先、出来事の順は別れが先と見る（中から高）。対抗は、報告が先で再訪は見込み
- **Supporting evidence:** 〔V02 s019.b0585〕〔V02 s019.b0604〕〔V02 s019.b0608〕〔V02 s019.b0627〕
- **Contrary evidence:** 章の語る順は報告が先で、前後を示す言葉はない〔V02 s019.b0581–0604〕〔V02 s019.b0608–0642〕。〔V02 s019.b0585〕は意向、〔V02 s019.b0604〕は見込みとも取れる。（WW-R-9060、2026-12-23）
- **Feasible alternative orderings:** 対抗は、報告が先で再訪は見込み。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。

### WW-T-0610 — 初日の依頼と翌日の聞き込みが、後の動きで語り直される

- **Events related:** 初日の依頼と翌日の聞き込みが、後の動きで語り直される。 〔V02 s019.b0107–0145〕〔V02 s019.b0471–0539〕
- **Order of telling:** 語られる単位：第六章。
- **Story-time relation and uncertainty:** 初日の依頼と翌日の聞き込みが、後の動きで語り直される
- **Supporting evidence:** 〔V02 s019.b0107–0145〕〔V02 s019.b0471–0539〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。

### WW-T-0611 — この日と、ほかのすべての章との前後

- **Events related:** この日と、ほかのすべての章との前後。 〔V02 s021.b0004〕
- **Order of telling:** 語られる単位：第七章。
- **Story-time relation and uncertainty:** この日と、ほかのすべての章との前後（未決。手がかりなし）
- **Supporting evidence:** 〔V02 s021.b0004〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0608。

### WW-T-0612 — 第一巻の後日談が先、この章が後

- **Events related:** 第一巻の後日談が先、この章が後。 〔V01 s011.b0027〕〔V02 s022.b0147–0151〕
- **Order of telling:** 語られる単位：第八章、第一巻第一章。
- **Story-time relation and uncertainty:** 第一巻の後日談が先、この章が後。確定に近い
- **Supporting evidence:** 〔V01 s011.b0027〕〔V02 s022.b0147–0151〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0609。[V02 精読](readings/WW_MAIN_V02_READING.md) E。

### WW-T-0613 — 第一巻第十四章が先、この章が後

- **Events related:** 第一巻第十四章が先、この章が後。 〔V01 s029.b0157〕〔V02 s022.b0147–0153〕
- **Order of telling:** 語られる単位：第八章、第一巻第十四章。
- **Story-time relation and uncertainty:** 第一巻第十四章が先、この章が後。INFERENCE、高い。残る可能性は冗談か忘却
- **Supporting evidence:** 〔V01 s029.b0157〕〔V02 s022.b0147–0153〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 残る可能性は冗談か忘却。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。INFERENCE。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0609。[V02 精読](readings/WW_MAIN_V02_READING.md) E。

### WW-T-0614 — この章と、この巻のほかの章との前後

- **Events related:** この章と、この巻のほかの章との前後。 〔V02 s022.b0019〕〔V02 s022.b0483〕
- **Order of telling:** 語られる単位：第八章。
- **Story-time relation and uncertainty:** この章と、この巻のほかの章との前後（未決）。初夏。ネックレスは後のしるしになりうる
- **Supporting evidence:** 〔V02 s022.b0019〕〔V02 s022.b0483〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0609。

### WW-T-0615 — 章の中の時

- **Events related:** 章の中の時。 〔V02 s022.b0039〕〔V02 s022.b0100〕〔V02 s022.b0194〕〔V02 s022.b0209〕〔V02 s022.b0445〕
- **Order of telling:** 語られる単位：第八章。
- **Story-time relation and uncertainty:** 章の中の時。一日目に入国と実験、二日目に再会と侵入。後始末の長さは不明。剣の国になって半年
- **Supporting evidence:** 〔V02 s022.b0039〕〔V02 s022.b0100〕〔V02 s022.b0194〕〔V02 s022.b0209〕〔V02 s022.b0445〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0609。

### WW-T-0616 — 第一巻第六章の見習いがサヤなら、第六章はこの章より先

- **Events related:** 第一巻第六章の見習いがサヤなら、第六章はこの章より先。 〔V01 s016.b0114〕〔V02 s022.b0147〕
- **Order of telling:** 語られる単位：第八章、第一巻第六章。
- **Story-time relation and uncertainty:** 第一巻第六章の見習いがサヤなら、第六章はこの章より先。条件つきで、弱い
- **Supporting evidence:** 〔V01 s016.b0114〕〔V02 s022.b0147〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0609。[V02 精読](readings/WW_MAIN_V02_READING.md) J。

### WW-T-0617 — 第一巻第一章が先、この章が後

- **Events related:** 第一巻第一章が先、この章が後。 〔V02 s024.b0050–0053〕〔V01 s009.b0105〕〔V01 s009.b0461–0462〕
- **Order of telling:** 語られる単位：第九章、第一巻第一章。
- **Story-time relation and uncertainty:** 第一巻第一章が先、この章が後。INFERENCE、とても高い
- **Supporting evidence:** 〔V02 s024.b0050–0053〕〔V01 s009.b0105〕〔V01 s009.b0461–0462〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。INFERENCE。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。[V02 精読](readings/WW_MAIN_V02_READING.md) E。

### WW-T-0618 — この章と第八章、この巻のほかの章との前後

- **Events related:** この章と第八章、この巻のほかの章との前後。 〔V02 s024.b0053〕
- **Order of telling:** 語られる単位：第九章。
- **Story-time relation and uncertainty:** この章と第八章、この巻のほかの章との前後（未決）。ネックレスは出ない。章の並びは根拠にしない
- **Supporting evidence:** 〔V02 s024.b0053〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。

### WW-T-0619 — 章の中の時

- **Events related:** 章の中の時。 〔V02 s024.b0039〕〔V02 s024.b0167〕〔V02 s024.b0172〕〔V02 s024.b0230–0231〕
- **Order of telling:** 語られる単位：第九章。
- **Story-time relation and uncertainty:** 章の中の時。治療と爆発は同じ日、補佐官との取引はその直後、対決は一週間後。語る順は対決が先
- **Supporting evidence:** 〔V02 s024.b0039〕〔V02 s024.b0167〕〔V02 s024.b0172〕〔V02 s024.b0230–0231〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。

### WW-T-0620 — 季節

- **Events related:** 季節。 〔V02 s024.b0005–0006〕
- **Order of telling:** 語られる単位：第九章。
- **Story-time relation and uncertainty:** 季節。涼しく、落ち葉。秋らしいが、確度は低い
- **Supporting evidence:** 〔V02 s024.b0005–0006〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。

### WW-T-0621 — 会話の再会は第一巻第十四章の再会

- **Events related:** 会話の再会は第一巻第十四章の再会。 〔V02 s025.b0004–0005〕〔V01 s029.b0284–0287〕〔V01 s031.b0003–0008〕〔V01 s031.b0048–0049〕
- **Order of telling:** 語られる単位：第十章、第一巻第十四章。
- **Story-time relation and uncertainty:** 会話の再会は第一巻第十四章の再会。INFERENCE、高い。〈私もね〉が第一巻の会話に続く。別の再会の可能性は残る
- **Supporting evidence:** 〔V02 s025.b0004–0005〕〔V01 s029.b0284–0287〕〔V01 s031.b0003–0008〕〔V01 s031.b0048–0049〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 別の再会の可能性は残る。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。INFERENCE。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0611。[V02 精読](readings/WW_MAIN_V02_READING.md) E。

### WW-T-0622 — 本屋の場面は第一巻第十四章より後

- **Events related:** 本屋の場面は第一巻第十四章より後。 〔V02 s025.b0062–0064〕
- **Order of telling:** 語られる単位：第十章。 追記 — WW-CP-01（2026-12-23、WW-R-9031）：WW-U-0314（第一巻第十四章）。
- **Story-time relation and uncertainty:** 本屋の場面は第一巻第十四章より後。第八章、第九章との前後は未決 追記 — WW-CP-01（2026-12-23、WW-R-9031）：WW-T-0621 と WW-X-0676 を条件とする。INFERENCE、高い。
- **Supporting evidence:** 〔V02 s025.b0062–0064〕 追記 — WW-CP-01（2026-12-23、WW-R-9031）：〔V01 s031.b0048–0049〕。
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0611。[V02 精読](readings/WW_MAIN_V02_READING.md) E。

### WW-T-0623 — 章の中の時

- **Events related:** 章の中の時。 〔V02 s025.b0004〕〔V02 s025.b0092〕〔V02 s025.b0107〕
- **Order of telling:** 語られる単位：第十章。
- **Story-time relation and uncertainty:** 章の中の時。国王がバッグを買ったのは十年ほど前、フランの旅はそれより前。会話は〈少し前〉。語りの時点は宿の夜かその後。季節はない
- **Supporting evidence:** 〔V02 s025.b0004〕〔V02 s025.b0092〕〔V02 s025.b0107〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0611。

### WW-T-0624 — 第十章の本屋の場面が先、この章が後

- **Events related:** 第十章の本屋の場面が先、この章が後。 〔V02 s025.b0081〕〔V02 s026.b0178〕
- **Order of telling:** 語られる単位：第十章、第十一章。
- **Story-time relation and uncertainty:** 第十章の本屋の場面が先、この章が後。INFERENCE、高い。三冊の本による。第十章の語り手をイレイナとする縁（WW-X-0676、POSSIBLE_SAME_REFERENT）と三冊の本の同一（WW-X-0687）に頼る
- **Supporting evidence:** 〔V02 s025.b0081〕〔V02 s026.b0178〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。INFERENCE。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。[V02 精読](readings/WW_MAIN_V02_READING.md) C、E。

### WW-T-0625 — 第一巻第十四章、第十章、第十一章の順

- **Events related:** 第一巻第十四章、第十章、第十一章の順。 〔V02 s026.b0178〕〔V02 s025.b0004〕
- **Order of telling:** 語られる単位：第十章、第十一章。 追記 — WW-CP-01（2026-12-23、WW-R-9031）：WW-U-0314。
- **Story-time relation and uncertainty:** 第一巻第十四章、第十章、第十一章の順。第十章の会話の同定（WW-T-0621）を条件とする
- **Supporting evidence:** 〔V02 s026.b0178〕〔V02 s025.b0004〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。

### WW-T-0626 — 章の中の時

- **Events related:** 章の中の時。 〔V02 s026.b0008〕〔V02 s026.b0146〕〔V02 s026.b0177〕〔V02 s026.b0241〕
- **Order of telling:** 語られる単位：第十一章。
- **Story-time relation and uncertainty:** 章の中の時。見学の数日と、その後の数日。一週間を超えるだろう。語りの位置は国を離れた後。季節はなく、セーターは弱い手がかり
- **Supporting evidence:** 〔V02 s026.b0008〕〔V02 s026.b0146〕〔V02 s026.b0177〕〔V02 s026.b0241〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。

### WW-T-0627 — この章と第八章、第九章との前後

- **Events related:** この章と第八章、第九章との前後。 〔V02 s026.b0008〕
- **Order of telling:** 語られる単位：第十一章。
- **Story-time relation and uncertainty:** この章と第八章、第九章との前後（未決）
- **Supporting evidence:** 〔V02 s026.b0008〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。

### WW-T-0628 — 章の中の時

- **Events related:** 章の中の時。 〔V02 s027.b0117〕〔V02 s027.b0158〕〔V02 s029.b0016〕〔V02 s029.b0028〕
- **Order of telling:** 語られる単位：第十二章。
- **Story-time relation and uncertainty:** 章の中の時。滅びは一週間余り前。その日のうちに出国。一か月後に再訪
- **Supporting evidence:** 〔V02 s027.b0117〕〔V02 s027.b0158〕〔V02 s029.b0016〕〔V02 s029.b0028〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。

### WW-T-0629 — 第一巻、第八章、第十章、第十一章との前後

- **Events related:** 第一巻、第八章、第十章、第十一章との前後。 〔V02 s027.b0006〕
- **Order of telling:** 語られる単位：第十二章。
- **Story-time relation and uncertainty:** 第一巻、第八章、第十章、第十一章との前後（未決）
- **Supporting evidence:** 〔V02 s027.b0006〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。

### WW-T-0630 — 語りの位置は二度目の訪問の後

- **Events related:** 語りの位置は二度目の訪問の後。 〔V02 s029.b0023〕〔V02 s029.b0036〕〔V02 s029.b0096〕
- **Order of telling:** 語られる単位：第十二章。
- **Story-time relation and uncertainty:** 語りの位置は二度目の訪問の後
- **Supporting evidence:** 〔V02 s029.b0023〕〔V02 s029.b0036〕〔V02 s029.b0096〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。

### WW-T-0631 — 章の中の時

- **Events related:** 章の中の時。 〔V02 s030.b0078〕〔V02 s030.b0118–0119〕
- **Order of telling:** 語られる単位：第十三章。
- **Story-time relation and uncertainty:** 章の中の時。出発は三か月前、村の跡の訪問は二か月ほど前、その後に地図、今は出会いの日
- **Supporting evidence:** 〔V02 s030.b0078〕〔V02 s030.b0118–0119〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0614。

### WW-T-0632 — 村は出発からおよそ一か月のうちに滅ぶ

- **Events related:** 村は出発からおよそ一か月のうちに滅ぶ。 〔V02 s030.b0078〕〔V02 s030.b0118〕
- **Order of telling:** 語られる単位：第十三章。
- **Story-time relation and uncertainty:** 村は出発からおよそ一か月のうちに滅ぶ（INFERENCE、高い）。ほかの章との前後は未決
- **Supporting evidence:** 〔V02 s030.b0078〕〔V02 s030.b0118〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。INFERENCE。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0614。

### WW-T-0633 — 章の中の時

- **Events related:** 章の中の時。 〔V02 s031.b0031–0032〕〔V02 s031.b0372〕〔V02 s033.b0098〕〔V02 s033.b0214〕〔V02 s033.b0247〕
- **Order of telling:** 語られる単位：第十四章。
- **Story-time relation and uncertainty:** 章の中の時。昼の逃走を先に見せ、前日の同じ時刻に戻る。夕方に捕縛、夜の牢、翌日の昼に脱出、夕方の別れ、一か月と数日後の村
- **Supporting evidence:** 〔V02 s031.b0031–0032〕〔V02 s031.b0372〕〔V02 s033.b0098〕〔V02 s033.b0214〕〔V02 s033.b0247〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。

### WW-T-0634 — 猫の来歴

- **Events related:** 猫の来歴。 〔V02 s033.b0036–0068〕〔V02 s031.b0045〕〔V02 s031.b0056〕
- **Order of telling:** 語られる単位：第十四章。
- **Story-time relation and uncertainty:** 猫の来歴。四十年ほど前に誕生、十五年で疫病、二十年で死と目覚め、以後二十年。村の〈つい最近〉とは、古い国の跡で説明がつく
- **Supporting evidence:** 〔V02 s033.b0036–0068〕〔V02 s031.b0045〕〔V02 s031.b0056〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。

### WW-T-0635 — 子猫の誕生は別れの後

- **Events related:** 子猫の誕生は別れの後。 〔V02 s033.b0247〕〔V02 s033.b0281〕
- **Order of telling:** 語られる単位：第十四章。
- **Story-time relation and uncertainty:** 子猫の誕生は別れの後（生まれて一か月足らず、再訪は一か月と数日後）。母猫の身ごもりは別れの前
- **Supporting evidence:** 〔V02 s033.b0247〕〔V02 s033.b0281〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。

### WW-T-0636 — 第十二章との前後

- **Events related:** 第十二章との前後。 〔V02 s033.b0248〕〔V02 s029.b0017〕〔V02 s029.b0028〕
- **Order of telling:** 語られる単位：第十二章、第十四章。
- **Story-time relation and uncertainty:** 第十二章との前後。〈戻るという約束〉が第十二章の国なら、二つの章の本編は同じ一か月あまりに入る（HYPOTHESIS、低い〜中程度）。ほかの章との前後は未決
- **Supporting evidence:** 〔V02 s033.b0248〕〔V02 s029.b0017〕〔V02 s029.b0028〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。HYPOTHESIS。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 精読](readings/WW_MAIN_V02_READING.md) C、E。

### WW-T-0637 — エピローグはプロローグの後

- **Events related:** エピローグはプロローグの後。 〔V02 s034.b0013–0016〕
- **Order of telling:** 語られる単位：エピローグ。 追記 — WW-CP-01（2026-12-23、WW-R-9031）：WW-U-0601。
- **Story-time relation and uncertainty:** エピローグはプロローグの後（本文が明示）。どれだけ後か、間にどの章が入るかは書かれない。WW-T-0601 の一部だけが決まる
- **Supporting evidence:** 〔V02 s034.b0013–0016〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 精読](readings/WW_MAIN_V02_READING.md) C、E、I、J。

### WW-T-0638 — 季節は決められない

- **Events related:** 季節は決められない。 〔V02 s034.b0005–0006〕〔V02 s034.b0011〕〔V02 s011.b0004〕
- **Order of telling:** 語られる単位：プロローグ、エピローグ。
- **Story-time relation and uncertainty:** 季節は決められない（葉は飛ぶが、涼しい日陰と草花もある）。プロローグは春
- **Supporting evidence:** 〔V02 s034.b0005–0006〕〔V02 s034.b0011〕〔V02 s011.b0004〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある。
- **Feasible alternative orderings:** この行の記録には別の並びの欄を立てていない。論証は Route の節にある。
- **Admitted frontier:** WW-MAIN-V02 の巻末（s038）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。

Rows WW-T-0901 to WW-T-0914 relate units of WW-MAIN-V03, some to units of V01 and V02. Chapter numbers in them are V03 chapters unless 第一巻 or 第二巻 is written. The argument is in [V03 精読](readings/WW_MAIN_V03_READING.md) E and in the unit readings of [the local-units part](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md); the annex holds a frozen copy (section L). The V03 records were built from the principal's one-line rows, their later notes and their locators: where a field says that the row has no such field, the full argument is in the route and the gap is an evidence debt of the reading (V03 精読 K). WW-T-0904, 0907, 0909 and 0911 hold only while the edges they name hold; they place a chapter on one journey only in the sense those edges give (WW-R-0901).

### WW-T-0901 — 第一章と第三章の相対の順

- **Events related:** 第一章と第三章の相対の順。
- **Order of telling:** 語られる単位：WW-U-0901（第一章）、WW-U-0903（第三章）。
- **Story-time relation and uncertainty:** 第一章と第三章の相対の順。WW-X-0909 が成り立てば、第一章の占いの夜と後日の評判は、第三章のカフェより前。成り立たなければ前後は決まらない。〔V03 s011.b0070〕〔V03 s013.b0030〕〔V03 s013.b0055〕
- **Supporting evidence:** 〔V03 s011.b0070〕〔V03 s013.b0030〕〔V03 s013.b0055〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V03 の巻末（s037）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0901。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0903。[V03 精読](readings/WW_MAIN_V03_READING.md) E。

### WW-T-0902 — 第四章の内側の出来事と枠の相対の順：訪問の十年後が枠の現在

- **Events related:** 第四章の内側の出来事と枠の相対の順：訪問の十年後が枠の現在。
- **Order of telling:** 語られる単位：WW-U-0904（第四章）。
- **Story-time relation and uncertainty:** 第四章の内側の出来事と枠の相対の順：訪問の十年後が枠の現在。〔V03 s014.b0004〕〔V03 s014.b0035〕〔V03 s016.b0141〕
- **Supporting evidence:** 〔V03 s014.b0004〕〔V03 s014.b0035〕〔V03 s016.b0141〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V03 の巻末（s037）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING.md) E。

### WW-T-0903 — 初めての酒による順の制約：語り手が酒を飲む、または飲んだことに触れる単位は、同じ人で言明が正しい場合に限り、第四章より後

- **Events related:** 初めての酒による順の制約：語り手が酒を飲む、または飲んだことに触れる単位は、同じ人で言明が正しい場合に限り、第四章より後。
- **Order of telling:** 語られる単位：WW-U-0904（第四章）。
- **Story-time relation and uncertainty:** 初めての酒による順の制約：語り手が酒を飲む、または飲んだことに触れる単位は、同じ人で言明が正しい場合に限り、第四章より後。第一巻と第二巻には該当がない。〔V03 s014.b0071–0072〕〔V03 s016.b0125〕
  - 注（主任、第四章の R1）：第一巻と第二巻の本文には酒の語の行が五つあるが、語り手が飲む行はない。黒丸はない（主任の検索。WW-E-0941）。
  - 追記 — WW-CP-01（2026-12-23、WW-R-9031）：第三巻の後の章では、夢の中の酒〔V03 s032.b0510〕だけが見つかった。
- **Supporting evidence:** 〔V03 s014.b0071–0072〕〔V03 s016.b0125〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V03 の巻末（s037）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING.md) E。

### WW-T-0904 — 第五章の時の位置：第一巻第九章の依頼の告白の後、修行の一年の終わり近く、旅のどの単位よりも前（WW-X-0922 が成り立つ場合）

- **Events related:** 第五章の時の位置：第一巻第九章の依頼の告白の後、修行の一年の終わり近く、旅のどの単位よりも前（WW-X-0922 が成り立つ場合）。
- **Order of telling:** 語られる単位：WW-U-0905（第五章）、WW-U-0309（第一巻第九章）。
- **Story-time relation and uncertainty:** 第五章の時の位置：第一巻第九章の依頼の告白の後、修行の一年の終わり近く、旅のどの単位よりも前（WW-X-0922 が成り立つ場合）。〔V01 s019.b0224〕〔V01 s019.b0267〕〔V01 s019.b0312〕〔V03 s017.b0049〕
  - 注（主任、第五章の R1）：第一巻第九章の修行の順は、一か月の我慢〔V01 s019.b0122〕、依頼の告白〔V01 s019.b0224〕、期間は一年〔V01 s019.b0267〕、一年が経つ頃〔V01 s019.b0312〕。この単位は付き合いがもうすぐ一年〔V03 s017.b0049〕。
- **Supporting evidence:** 〔V01 s019.b0224〕〔V01 s019.b0267〕〔V01 s019.b0312〕〔V03 s017.b0049〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V03 の巻末（s037）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。 追記 — WW-CP-01（2026-12-23、WW-R-9031）：名の段は確認。この順は旅路の段に依り、そこは UNRESOLVED。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING.md) E。

### WW-T-0905 — 第六章の本体と結部の相対の順：本体の一年後が結部で、語りの時点は結部の再会より後

- **Events related:** 第六章の本体と結部の相対の順：本体の一年後が結部で、語りの時点は結部の再会より後。
- **Order of telling:** 語られる単位：WW-U-0906（第六章）。
- **Story-time relation and uncertainty:** 第六章の本体と結部の相対の順：本体の一年後が結部で、語りの時点は結部の再会より後。巻のほかの章との前後は決まらない。〔V03 s018.b0327〕〔V03 s018.b0333〕〔V03 s018.b0363〕
- **Supporting evidence:** 〔V03 s018.b0327〕〔V03 s018.b0333〕〔V03 s018.b0363〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V03 の巻末（s037）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING.md) E。

### WW-T-0906 — 本体の時点の語り手の年齢の手がかり：十八歳前後（INFERENCE、低いから中）

- **Events related:** 本体の時点の語り手の年齢の手がかり：十八歳前後（INFERENCE、低いから中）。
- **Order of telling:** 語られる単位：WW-U-0906（第六章）、WW-U-0309（第一巻第九章）。
- **Story-time relation and uncertainty:** 本体の時点の語り手の年齢の手がかり：十八歳前後（INFERENCE、低いから中）。第一巻の十四歳と結ぶのは WW-X-0928 の処分を待つ。〔V03 s018.b0303–0304〕〔V01 s019.b0026〕
- **Supporting evidence:** 〔V03 s018.b0303–0304〕〔V01 s019.b0026〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V03 の巻末（s037）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。 追記 — WW-CP-01（2026-12-23、WW-R-9031）：年齢の手がかりで、順の行ではない。十四歳と十八歳前後の語り手を一人の年の上に並べることは旅路の段に依り、そこは UNRESOLVED。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING.md) E。

### WW-T-0907 — 第七章の時の位置：第五章の数日後に最初の手紙、数日で魔法の完成、その後に杖の一件

- **Events related:** 第七章の時の位置：第五章の数日後に最初の手紙、数日で魔法の完成、その後に杖の一件。
- **Order of telling:** 語られる単位：WW-U-0907（第七章）、WW-U-0309（第一巻第九章）。
- **Story-time relation and uncertainty:** 第七章の時の位置：第五章の数日後に最初の手紙、数日で魔法の完成、その後に杖の一件。同じ人なら修行の一年の終わり近く、第一巻第九章の別れより前。〔V03 s019.b0012〕〔V03 s019.b0111〕〔V03 s019.b0132〕〔V01 s021.b0014〕
- **Supporting evidence:** 〔V03 s019.b0012〕〔V03 s019.b0111〕〔V03 s019.b0132〕〔V01 s021.b0014〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V03 の巻末（s037）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING.md) E。

### WW-T-0908 — 第八章の時の位置：初夏、今朝までメルネル、三日後の終戦、二日の観光、数日の滞在

- **Events related:** 第八章の時の位置：初夏、今朝までメルネル、三日後の終戦、二日の観光、数日の滞在。
- **Order of telling:** 語られる単位：WW-U-0908（第八章）。
- **Story-time relation and uncertainty:** 第八章の時の位置：初夏、今朝までメルネル、三日後の終戦、二日の観光、数日の滞在。ほかの単位との前後は決まらない。〔V03 s020.b0005–0007〕〔V03 s020.b0043〕〔V03 s020.b0139〕〔V03 s020.b0143〕〔V03 s020.b0233〕
- **Supporting evidence:** 〔V03 s020.b0005–0007〕〔V03 s020.b0043〕〔V03 s020.b0139〕〔V03 s020.b0143〕〔V03 s020.b0233〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V03 の巻末（s037）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0908。[V03 精読](readings/WW_MAIN_V03_READING.md) E。

### WW-T-0909 — 第九章の時の位置：数日の雨、雨の止んだ日の脱出の失敗と手紙、翌日のほうきの潜入とその夜の脱出、数週間後の初夏の再訪

- **Events related:** 第九章の時の位置：数日の雨、雨の止んだ日の脱出の失敗と手紙、翌日のほうきの潜入とその夜の脱出、数週間後の初夏の再訪。
- **Order of telling:** 語られる単位：WW-U-0909（第九章）。
- **Story-time relation and uncertainty:** 第九章の時の位置：数日の雨、雨の止んだ日の脱出の失敗と手紙、翌日のほうきの潜入とその夜の脱出、数週間後の初夏の再訪。語りの〈今〉はさらに後。修行の時期より後、第二巻第十二章、第十四章より後（縁の案に依存）。〔V03 s021.b0113〕〔V03 s021.b0322〕〔V03 s021.b0336〕〔V03 s021.b0495〕〔V03 s021.b0663–0664〕〔V03 s023.b0024〕
- **Supporting evidence:** 〔V03 s021.b0113〕〔V03 s021.b0322〕〔V03 s021.b0336〕〔V03 s021.b0495〕〔V03 s021.b0663–0664〕〔V03 s023.b0024〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V03 の巻末（s037）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。 追記 — WW-CP-01（2026-12-23、WW-R-9031）：名の段は確認。この順は旅路の段に依り、そこは UNRESOLVED。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING.md) E。

### WW-T-0910 — 第十章の時の位置：滞在三日目の夜、数日後、更に数日後

- **Events related:** 第十章の時の位置：滞在三日目の夜、数日後、更に数日後。
- **Order of telling:** 語られる単位：WW-U-0910（第十章）。
- **Story-time relation and uncertainty:** 第十章の時の位置：滞在三日目の夜、数日後、更に数日後。季節の語はない。ほかの単位との前後は決まらない。〔V03 s024.b0005〕〔V03 s024.b0099〕〔V03 s024.b0129〕
- **Supporting evidence:** 〔V03 s024.b0005〕〔V03 s024.b0099〕〔V03 s024.b0129〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V03 の巻末（s037）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0910。[V03 精読](readings/WW_MAIN_V03_READING.md) E。

### WW-T-0911 — 第十一章の時の位置：十一年前にエステルが国を離れ、十年前に事件、三年前に処刑

- **Events related:** 第十一章の時の位置：十一年前にエステルが国を離れ、十年前に事件、三年前に処刑。
- **Order of telling:** 語られる単位：WW-U-0911（第十一章）、WW-U-0309（第一巻第九章）。
- **Story-time relation and uncertainty:** 第十一章の時の位置：十一年前にエステルが国を離れ、十年前に事件、三年前に処刑。章の中は十二時、十年前の五時から六時、結びの三時。語り手は十八歳で、第一巻第一章より後と推す（INFERENCE、中。WW-X-0976 に依存）。〔V03 s025.b0005〕〔V03 s025.b0039–0047〕〔V03 s025.b0111〕〔V03 s025.b0161〕〔V03 s025.b0264–0266〕〔V03 s027.b0083〕〔V01 s019.b0025–0026〕
- **Supporting evidence:** 〔V03 s025.b0005〕〔V03 s025.b0039–0047〕〔V03 s025.b0111〕〔V03 s025.b0161〕〔V03 s025.b0264–0266〕〔V03 s027.b0083〕〔V01 s019.b0025–0026〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V03 の巻末（s037）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0911。[V03 精読](readings/WW_MAIN_V03_READING.md) E。

### WW-T-0912 — 第十二章の時の位置：第一の区間（発案）、第二の区間（フランの見習いの初め、壁には既に数えきれない文字がある）、第三の区間（発案から十数年後）、数日から数週間の後の撤去

- **Events related:** 第十二章の時の位置：第一の区間（発案）、第二の区間（フランの見習いの初め、壁には既に数えきれない文字がある）、第三の区間（発案から十数年後）、数日から数週間の後の撤去。
- **Order of telling:** 語られる単位：WW-U-0912（第十二章）。
- **Story-time relation and uncertainty:** 第十二章の時の位置：第一の区間（発案）、第二の区間（フランの見習いの初め、壁には既に数えきれない文字がある）、第三の区間（発案から十数年後）、数日から数週間の後の撤去、第四の区間（撤去の後、老役人は十数年ぶりと言う）。季節の語はない。〔V03 s028.b0054〕〔V03 s028.b0061〕〔V03 s028.b0089–0090〕〔V03 s028.b0147〕〔V03 s028.b0232〕〔V03 s028.b0246〕〔V03 s028.b0252〕〔V03 s028.b0258〕 追記 — WW-CP-01（2026-12-23、WW-R-9031）：見習いの頃の壁は〔V03 s028.b0089〕。書く所がなくなるのは、第三の区間の後である〔V03 s028.b0246–0249〕。
- **Supporting evidence:** 〔V03 s028.b0054〕〔V03 s028.b0061〕〔V03 s028.b0089–0090〕〔V03 s028.b0147〕〔V03 s028.b0232〕〔V03 s028.b0246〕〔V03 s028.b0252〕〔V03 s028.b0258〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V03 の巻末（s037）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING.md) E。

### WW-T-0913 — 第十三章の時の位置：一日目に入国、人形店、宿

- **Events related:** 第十三章の時の位置：一日目に入国、人形店、宿。
- **Order of telling:** 語られる単位：WW-U-0913（第十三章）。
- **Story-time relation and uncertainty:** 第十三章の時の位置：一日目に入国、人形店、宿。二日目の朝に髪、同じ日の裏オークションと捕縛と見送り。三日目にシーラが支部でサヤに会う。季節の語はない。第十二章のサヤの訪問との前後は書かれない。〔V03 s029.b0020〕〔V03 s031.b0031〕〔V03 s031.b0147〕〔V03 s031.b0381〕
- **Supporting evidence:** 〔V03 s029.b0020〕〔V03 s031.b0031〕〔V03 s031.b0147〕〔V03 s031.b0381〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V03 の巻末（s037）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0913。[V03 精読](readings/WW_MAIN_V03_READING.md) E。

### WW-T-0914 — 第十四章の時の位置：国の中の三日（一日目の昼と夜、二日目の王宮と戦いと宴、三日目の朝）、目覚めは初春

- **Events related:** 第十四章の時の位置：国の中の三日（一日目の昼と夜、二日目の王宮と戦いと宴、三日目の朝）、目覚めは初春。
- **Order of telling:** 語られる単位：WW-U-0902（第二章）、WW-U-0914（第十四章）。
- **Story-time relation and uncertainty:** 第十四章の時の位置：国の中の三日（一日目の昼と夜、二日目の王宮と戦いと宴、三日目の朝）、目覚めは初春。髪を切られたのは数週間前、ロストルフはついこの前。第八章の初夏との順序は決まらない。〔V03 s032.b0044〕〔V03 s032.b0048〕〔V03 s032.b0170〕〔V03 s032.b0385〕〔V03 s032.b0546〕〔V03 s032.b0636〕〔V03 s012.b0006〕
- **Supporting evidence:** 〔V03 s032.b0044〕〔V03 s032.b0048〕〔V03 s032.b0170〕〔V03 s032.b0385〕〔V03 s032.b0546〕〔V03 s032.b0636〕〔V03 s012.b0006〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V03 の巻末（s037）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0902。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。

Rows WW-T-1201 to WW-T-1210 relate units of WW-MAIN-V04. Chapter numbers in them are V04 chapters unless another volume is written. The argument is in [V04 精読](readings/WW_MAIN_V04_READING.md) E and in the unit readings of [the local-units part](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md); the annex holds a frozen copy (section L). The V04 records were built from the principal's one-line rows, their later notes and their locators: where a field says that the row has no such field, the full argument is in the route and the gap is an evidence debt of the reading (V04 精読 K). WW-T-1201, 1207, 1208, 1209 and 1210 place chapters on one journey only in the sense of the journey-tier edges WW-X-1202, 1215, 1217 and 1224 (WW-R-1215 to 1218).

### WW-T-1201 — 第一章の場面は、第七章の出会いの後、第十章の記憶の回復の前

- **Events related:** 第一章の場面は、第七章の出会いの後、第十章の記憶の回復の前。
- **Order of telling:** 語られる単位：WW-U-1201（第一章）、WW-U-1207（第七章）、WW-U-1208（第八章）、WW-U-1209（第九章）、WW-U-1210（第十章）。
- **Story-time relation and uncertainty:** 第一章の場面は、第七章の出会いの後、第十章の記憶の回復の前。第八章・第九章との前後は未決。追記：第十章で記憶が戻り別れるので、第七章と第十章の間に置くことを S-CHAR、S-NARR、S-RECUR も支える（高い）。〔V04 s011.b0013〕〔V04 s011.b0050〕〔V04 s021.b0379–0389〕〔V04 s030.b0399–0407〕
- **Supporting evidence:** 〔V04 s011.b0013〕〔V04 s011.b0050〕〔V04 s021.b0379–0389〕〔V04 s030.b0399–0407〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V04 の巻末（s036）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1201。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1207。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1208。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1209。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1210。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。

### WW-T-1202 — 二日目の人形の設置とボスとの面会の前後

- **Events related:** 二日目の人形の設置とボスとの面会の前後。
- **Order of telling:** 語られる単位：WW-U-1202（第二章）。
- **Story-time relation and uncertainty:** 二日目の人形の設置とボスとの面会の前後。人形が先と読むのがやや自然（INFERENCE、低から中）（状態：INFERENCE）。〔V04 s012.b0185〕〔V04 s014.b0120–0121〕
- **Supporting evidence:** 〔V04 s012.b0185〕〔V04 s014.b0120–0121〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V04 の巻末（s036）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1202。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。

### WW-T-1203 — 第三章の場面は第二章の一年後の区間より前（同じサヤを前提に、INFERENCE、高い）

- **Events related:** 第三章の場面は第二章の一年後の区間より前（同じサヤを前提に、INFERENCE、高い）。
- **Order of telling:** 語られる単位：WW-U-1202（第二章）、WW-U-1203（第三章）。
- **Story-time relation and uncertainty:** 第三章の場面は第二章の一年後の区間より前（同じサヤを前提に、INFERENCE、高い）（状態：INFERENCE）。〔V04 s015.b0013〕〔V04 s014.b0181〕〔V04 s014.b0194〕
- **Supporting evidence:** 〔V04 s015.b0013〕〔V04 s014.b0181〕〔V04 s014.b0194〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V04 の巻末（s036）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1202。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1203。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。

### WW-T-1204 — 第四章は第八章より前、二人旅の始まる第七章より前（INFERENCE、中から高。宿屋の同一 WW-X-1211 に依り、それより強くはできない。査読 R-01 を受けて高いから下げた）

- **Events related:** 第四章は第八章より前、二人旅の始まる第七章より前（INFERENCE、中から高。宿屋の同一 WW-X-1211 に依り、それより強くはできない。査読 R-01 を受けて高いから下げた）。
- **Order of telling:** 語られる単位：WW-U-1204（第四章）、WW-U-1206（第六章）、WW-U-1207（第七章）、WW-U-1208（第八章）。
- **Story-time relation and uncertainty:** 第四章は第八章より前、二人旅の始まる第七章より前（INFERENCE、中から高。宿屋の同一 WW-X-1211 に依り、それより強くはできない。査読 R-01 を受けて高いから下げた）。第六章との前後は未決（状態：INFERENCE）。〔V04 s024.b0114〕〔V04 s016.b0069〕
- **Supporting evidence:** 〔V04 s024.b0114〕〔V04 s016.b0069〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V04 の巻末（s036）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1204。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1206。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1207。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1208。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。

### WW-T-1205 — 第五章の二つの小話は同じ国の出来事で、第一が先（INFERENCE、高い）

- **Events related:** 第五章の二つの小話は同じ国の出来事で、第一が先（INFERENCE、高い）。
- **Order of telling:** 語られる単位：WW-U-1205（第五章）。
- **Story-time relation and uncertainty:** 第五章の二つの小話は同じ国の出来事で、第一が先（INFERENCE、高い）（状態：INFERENCE）。〔V04 s017.b0047〕〔V04 s017.b0051〕
- **Supporting evidence:** 〔V04 s017.b0047〕〔V04 s017.b0051〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V04 の巻末（s036）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1205。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。

### WW-T-1206 — 第六章は第七章より前（SELF_REPORT と門番の確認、〈ここ最近〉、日記の上では直前）

- **Events related:** 第六章は第七章より前（SELF_REPORT と門番の確認、〈ここ最近〉、日記の上では直前）。
- **Order of telling:** 語られる単位：WW-U-1206（第六章）、WW-U-1207（第七章）。
- **Story-time relation and uncertainty:** 第六章は第七章より前（SELF_REPORT と門番の確認、〈ここ最近〉、日記の上では直前）。季節は春先（状態：SELF_REPORT）。〔V04 s018.b0006〕〔V04 s021.b0304–0305〕
- **Supporting evidence:** 〔V04 s018.b0006〕〔V04 s021.b0304–0305〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Feasible alternative orderings:** 日記の上では、第七章の直前に訪れた国である〔V04 s021.b0302–0305〕。国でない所への立ち寄りは除けない。
- **Admitted frontier:** WW-MAIN-V04 の巻末（s036）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1206。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1207。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。

### WW-T-1207 — 第七章の時：春先の二日と、その後の何度かの朝

- **Events related:** 第七章の時：春先の二日と、その後の何度かの朝。
- **Order of telling:** 語られる単位：WW-U-1201（第一章）、WW-U-1206（第六章）、WW-U-1207（第七章）、WW-U-1208（第八章）。
- **Story-time relation and uncertainty:** 第七章の時：春先の二日と、その後の何度かの朝。第六章の後（WW-T-1206）、第一章の前（WW-T-1201）、第八章の冒頭の一週間ほど前。〔V04 s021.b0122–0123〕〔V04 s021.b0434〕〔V04 s022.b0045〕
- **Supporting evidence:** 〔V04 s021.b0122–0123〕〔V04 s021.b0434〕〔V04 s022.b0045〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V04 の巻末（s036）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1201。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1206。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1207。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1208。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。

### WW-T-1208 — 第八章の時：二日

- **Events related:** 第八章の時：二日。
- **Order of telling:** 語られる単位：WW-U-1201（第一章）、WW-U-1204（第四章）、WW-U-1207（第七章）、WW-U-1208（第八章）、WW-U-1209（第九章）。
- **Story-time relation and uncertainty:** 第八章の時：二日。一日目は到着から夜、二日目は朝の誤解と出発（枠の朝と結びの朝は同じ）。第七章の出会いからかれこれ一週間。第四章の宿の後（中から高。WW-X-1211 に依る）。第一章、第九章との前後は未決。〔V04 s022.b0045〕〔V04 s024.b0025〕〔V04 s024.b0032〕〔V04 s024.b0114〕
- **Supporting evidence:** 〔V04 s022.b0045〕〔V04 s024.b0025〕〔V04 s024.b0032〕〔V04 s024.b0114〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V04 の巻末（s036）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1201。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1204。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1207。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1208。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1209。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。

### WW-T-1209 — 第九章の時：春先の一日（入国から出国まで。アムネシアが眠った記述はない）

- **Events related:** 第九章の時：春先の一日（入国から出国まで。アムネシアが眠った記述はない）。
- **Order of telling:** 語られる単位：WW-U-1207（第七章）、WW-U-1208（第八章）、WW-U-1209（第九章）、WW-U-1210（第十章）。
- **Story-time relation and uncertainty:** 第九章の時：春先の一日（入国から出国まで。アムネシアが眠った記述はない）。第七章の出会いから一週間そこそこ。第八章との前後は未決。第十章の前。〔V04 s025.b0003〕〔V04 s025.b0019〕〔V04 s025.b0058〕〔V04 s025.b0383〕
- **Supporting evidence:** 〔V04 s025.b0003〕〔V04 s025.b0019〕〔V04 s025.b0058〕〔V04 s025.b0383〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V04 の巻末（s036）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1207。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1208。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1209。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1210。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。

### WW-T-1210 — 第十章の時：一日目に到着から作戦まで、二日目の朝十時に処刑と自供、その後数日、願いの翌日に出国

- **Events related:** 第十章の時：一日目に到着から作戦まで、二日目の朝十時に処刑と自供、その後数日、願いの翌日に出国。
- **Order of telling:** 語られる単位：WW-U-1207（第七章）、WW-U-1210（第十章）。
- **Story-time relation and uncertainty:** 第十章の時：一日目に到着から作戦まで、二日目の朝十時に処刑と自供、その後数日、願いの翌日に出国。季節の語はない。作中の過去は一年と少し前から。第七章の〈一年ほど前〉と整合。〔V04 s028.b0004〕〔V04 s028.b0177〕〔V04 s030.b0131〕〔V04 s030.b0322〕〔V04 s030.b0557〕〔V04 s030.b0569〕
- **Supporting evidence:** 〔V04 s028.b0004〕〔V04 s028.b0177〕〔V04 s030.b0131〕〔V04 s030.b0322〕〔V04 s030.b0557〕〔V04 s030.b0569〕
- **Contrary evidence:** この行の記録には反対の証拠の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Feasible alternative orderings:** 並びの決まらない部分は開いたまま（行の記述のとおり）。
- **Admitted frontier:** WW-MAIN-V04 の巻末（s036）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1207。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1210。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。

Rows WW-T-1501 to WW-T-1516 relate units of WW-MAIN-V05, some to units of V01 to V04. Chapter numbers in them are V05 chapters unless another volume is written. The argument is in [V05 精読](readings/WW_MAIN_V05_READING.md) E and in the unit readings of [the local-units part](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md); the annex holds a frozen copy (section L). No single travel order follows from them: WW-T-1502 stays open (leaning to a night inside the stay of chapter 8), and WW-T-1505, 1508 and 1514 are unresolved. The fields for contrary evidence and alternatives were written from the reading when the rows were copied here. The reviewer checked them in the second closure check; the correction made after it (WW-T-1501) has not been checked again.

### WW-T-1501 — 第四巻第十章の別れは、第一章の枠の夜より前

- **Events related:** 第四巻第十章の別れは、第一章の枠の夜より前。
- **Order of telling:** 語られる単位：WW-U-1210（V04 第十章〈忘却帰郷のアムネシア〉）、WW-U-1501（V05 第一章）。
- **Story-time relation and uncertainty:** 第四巻第十章の別れ → 第一章の枠の夜。間の長さは不明。状態：INFERENCE。
- **Supporting evidence:** 〔V05 s011.b0033〕〔V05 s011.b0037〕
- **Contrary evidence:** 語り手が第四巻第十章の語り手と同じ旅路にいることは、高いにとどまる（WW-X-1502、査読の第 11 行）。第三巻第十四章の後では、別の〈私〉という読みが原理として残る。
- **Feasible alternative orderings:** 別の〈私〉の夜なら、この制約は立たない。冒頭の話が別の別れであっても（WW-X-1503）、名の出る別れ〔V05 s011.b0033〕〔V05 s011.b0037〕はこの夜より前に残る。間の長さは不明（WW-OE-1504）。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1501。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

### WW-T-1502 — 第一章の夜は、第八章の滞在の中か、その後の再訪か

- **Events related:** 第一章の夜は、第八章の滞在の中か、その後の再訪か。
- **Order of telling:** 語られる単位：WW-U-1508（V05 第八章）、WW-U-1501（V05 第一章）。
- **Story-time relation and uncertainty:** 第八章の初対面 → 第一章の枠の夜。滞在の中（甲）か再訪（乙）か。甲に傾く。追記：第八章の単位は WW-U-1508。状態：OPEN（甲に傾く。WW-OE-1501）。
- **Supporting evidence:** 〔V05 s011.b0035–0038〕〔V05 s025.b0126〕〔V05 s025.b0372–0386〕 追記 — WW-CP-01（2026-12-23、WW-R-9085）：甲の側に、〔V05 s011.b0021〕〔V05 s011.b0033〕を足す。前からある所在のうち〔V05 s025.b0372–0373〕は、最後の夜に話がほとんど語り尽くされていたことを言う。傾きは変えない。
- **Contrary evidence:** 再訪の側に、第一章の呼び捨て〔V05 s011.b0046〕と第八章の終わりまでの〈さん〉付け〔V05 s025.b0584〕の差がある。 追記 — WW-CP-01（2026-12-23、WW-R-9085）：弱い材料として、昼から話していること〔V05 s011.b0011〕と空腹〔V05 s011.b0045〕が、第八章の習い〔V05 s025.b0255–0258〕と合わない。
- **Feasible alternative orderings:** 甲：滞在の中の一夜。乙：別れの後の再訪。どちらも残り、甲に傾く（査読の第 17 行）。甲なら、滞在が別れの後であることが要る（WW-T-1512 で満たされる）。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1508。[V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1501。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

### WW-T-1503 — 第三章は、第二章と同じ滞在の続き

- **Events related:** 第三章は、第二章と同じ滞在の続き。
- **Order of telling:** 語られる単位：WW-U-1502（V05 第二章）、WW-U-1503（V05 第三章）。
- **Story-time relation and uncertainty:** 同じ滞在の続き。第二章の入国を一日目として、第三章は三日目から始まり、パレードの日に出国。追記：祭の時の手がかり〔V05 s012.b0049〕〔V05 s012.b0312〕〔V05 s012.b0435〕は概数として両立する。季節の手がかりは第二章の寒空の語だけで弱く〔V05 s012.b0084〕、第三章に季節の語はない。状態：INFERENCE。
- **Supporting evidence:** 〔V05 s012.b0049〕〔V05 s013.b0003〕〔V05 s013.b0516–0519〕
- **Contrary evidence:** 季節の手がかりは第二章にしかない。
- **Feasible alternative orderings:** 日の数え方は概数で、一、二日の幅が残る。続きであることは動かない（WW-X-1510）。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1502。[V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1503。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

### WW-T-1504 — 第三巻第十三章は、第四章の枠の現在より前

- **Events related:** 第三巻第十三章は、第四章の枠の現在より前。
- **Order of telling:** 語られる単位：WW-U-0913（V03 第十三章〈切り裂き魔〉）、WW-U-1504（V05 第四章）。
- **Story-time relation and uncertainty:** 第三巻第十三章 → この章の枠の現在。下限は高い。去年の訪問と今年の訪問の間に入るという幅は中（煙管の問い）。追記：第四章の枠の季節は晩秋で、新月の夜である。状態：INFERENCE。
- **Supporting evidence:** 〔V05 s015.b0014〕〔V05 s015.b0027〕〔V05 s015.b0040–0041〕〔V03 s029.b0019〕
- **Contrary evidence:** 弟子に会ったという言には場所も中身もない（WW-X-1516）。
- **Feasible alternative orderings:** シーラが別の機会に会っていれば、第三巻第十三章との前後は立たない。去年と今年の訪問の間という幅は中。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1504。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

### WW-T-1505 — 第三巻第十二章の旅と、第四章の回想の旅の前後

- **Events related:** 第三巻第十二章の旅と、第四章の回想の旅の前後。
- **Order of telling:** 語られる単位：WW-U-0912（V03 第十二章〈旅人が刻む壁〉）、WW-U-1504（V05 第四章）。
- **Story-time relation and uncertainty:** 第三巻第十二章の見習いのフランの旅と、この章の回想の旅。前後は書かれない。状態：UNRESOLVED。
- **Supporting evidence:** 〔V05 s015.b0054〕〔V05 s019.b0040〕〔V03 s028.b0071〕
- **Contrary evidence:** 前後を決める文がない。
- **Feasible alternative orderings:** 第三巻第十二章の旅が先、第四章の回想が先、の二つとも残る。シーラが加わる前か後かも書かれない。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1504。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

### WW-T-1506 — 第六章の本体は、第四巻の別れの後

- **Events related:** 第六章の本体は、第四巻の別れの後。
- **Order of telling:** 語られる単位：WW-U-1207（V04 第七章〈忘却紀行のアムネシア〉）、WW-U-1208（V04 第八章〈勇者と飛竜と生贄と〉）、WW-U-1209（V04 第九章〈街は氷に覆われて〉）、WW-U-1210（V04 第十章〈忘却帰郷のアムネシア〉）、WW-U-1506（V05 第六章）。
- **Story-time relation and uncertainty:** 第四巻の出会いの直前から一か月ほど後。第四巻の別れから一、二週間ほど後（INFERENCE、中）。季節は春。状態：INFERENCE、中。
- **Supporting evidence:** 〔V05 s021.b0005〕〔V05 s021.b0236〕〔V05 s021.b0303〕
- **Contrary evidence:** 故郷を探す語が第六章に現れないこと（WW-OE-1262）。
- **Feasible alternative orderings:** 出会いから数えて一か月ほどという記憶が概数なので、別れからの長さは一、二週間より長くも短くもなりうる（査読の第 36 行、中のまま）。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1506。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

### WW-T-1507 — 第六章の本体は、第二巻第三章の後

- **Events related:** 第六章の本体は、第二巻第三章の後。
- **Order of telling:** 語られる単位：WW-U-0604（V02 第三章〈逃げる王女。追うのは誰か〉）、WW-U-1506（V05 第六章）。
- **Story-time relation and uncertainty:** 第二巻第三章の後、二人の結婚の後の新婚旅行。状態：INFERENCE。
- **Supporting evidence:** 〔V02 s016.b0062〕〔V05 s021.b0157〕
- **Contrary evidence:** 記録していない。
- **Feasible alternative orderings:** 二人の結婚から新婚旅行までの長さは不明。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1506。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

### WW-T-1508 — 第六章の最後の区間と、本体の前後

- **Events related:** 第六章の最後の区間と、本体の前後。
- **Order of telling:** 語られる単位：WW-U-1506（V05 第六章）。
- **Story-time relation and uncertainty:** 前後は決まらない。口上が先なら第四巻の後半の同行の間には置けない。状態：UNRESOLVED。
- **Supporting evidence:** 〔V05 s021.b0067〕〔V05 s023.b0047〕
- **Contrary evidence:** 語り直しか続きかを示す時の語がない。
- **Feasible alternative orderings:** 口上が先で噂が後、噂が先で口上が後、の二つとも残る。口上が先なら、第四巻後半の同行の間には置けない。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1506。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

### WW-T-1509 — 第六章の最後の区間と、第七章の冒頭は、同じ造花の商売の間

- **Events related:** 第六章の最後の区間と、第七章の冒頭は、同じ造花の商売の間。
- **Order of telling:** 語られる単位：WW-U-1506（V05 第六章）、WW-U-1507（V05 第七章）。
- **Story-time relation and uncertainty:** 同じ造花の商売の間と読める（POSSIBLE、中から高）。前後は決まらない。状態：POSSIBLE、中から高。
- **Supporting evidence:** 〔V05 s023.b0047〕〔V05 s024.b0004〕
- **Contrary evidence:** どちらの語り手も名がなく、同じ人であること（WW-X-1531）に依る。
- **Feasible alternative orderings:** 第六章の結びが先、第七章の冒頭が先、別の時の別の商売、の三つが残る。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1506。[V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1507。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

### WW-T-1510 — 第七章の章の内の時

- **Events related:** 第七章の章の内の時。
- **Order of telling:** 語られる単位：WW-U-1507（V05 第七章）。
- **Story-time relation and uncertainty:** 章の内の時。異変の始まりは訪問の約四週間前、全滅は二週間前、章の出来事は一日。状態：SELF_REPORT（作中の人物の言）。
- **Supporting evidence:** 〔V05 s024.b0054〕〔V05 s024.b0152–0157〕〔V05 s024.b0188〕
- **Contrary evidence:** 数は作中の人物の言で、確かめる手段がない。
- **Feasible alternative orderings:** 訪問の約四週間前という始まりは、枯れ始めてから茶色になるまで二週間という男の話〔V05 s024.b0157〕と、全滅が二週間前という言〔V05 s024.b0054〕を足した概数である。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1507。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

### WW-T-1511 — 第八章の章の内の時

- **Events related:** 第八章の章の内の時。
- **Order of telling:** 語られる単位：WW-U-1508（V05 第八章）。
- **Story-time relation and uncertainty:** 章の内の時。秋の満月の夜の到着から、何日かの調査、ある日の午後の資料閲覧、その夜の対話、その日の出発まで。状態：OBSERVATION。
- **Supporting evidence:** 〔V05 s025.b0168〕〔V05 s025.b0276〕〔V05 s025.b0294〕〔V05 s025.b0337〕〔V05 s025.b0366〕〔V05 s025.b0511〕
- **Contrary evidence:** 去った日の朝の区間は、対話の前の朝か、日付の変わった後の朝かが決まらない（WW-OE-1543）。
- **Feasible alternative orderings:** 調査の日数は決まらない。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1508。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

### WW-T-1512 — 第八章は、第四巻第八章と第十章の別れの後

- **Events related:** 第八章は、第四巻第八章と第十章の別れの後。
- **Order of telling:** 語られる単位：WW-U-1208（V04 第八章〈勇者と飛竜と生贄と〉）、WW-U-0914（V03 第十四章〈ありとあらゆるありふれた灰の魔女の物語〉）、WW-U-1210（V04 第十章〈忘却帰郷のアムネシア〉）、WW-U-1508（V05 第八章）。
- **Story-time relation and uncertainty:** 第四巻第八章と第三巻第十四章の出来事 → この章の読み聞かせ。さらに第四巻第十章の別れ → この章。飛竜の話の後も同行は続いて春に入り、この章は秋で語り手は一人なので、同行の間に置けない。第一章の宣言には頼らない。WW-T-1502 は決めない。状態：INFERENCE、高い（WW-X-1542 と WW-R-1216 に依る）。
- **Supporting evidence:** 〔V05 s025.b0269〕〔V05 s025.b0314〕〔V05 s025.b0113〕〔V05 s025.b0168〕〔V04 s024.b0355–0356〕〔V04 s025.b0003〕〔V04 s030.b0602〕〔V04 s032.b0012–0013〕
- **Contrary evidence:** 第三巻第十四章の後では、別の〈私〉という読みが原理として残る。
- **Feasible alternative orderings:** 別の〈私〉の旅なら、この制約は立たない。飛竜の話の後、別れの前に一人で泊まったという並びは、季節と同行の両方に合わない。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1508。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

### WW-T-1513 — 第四章の枠の現在は、第九章の前

- **Events related:** 第四章の枠の現在は、第九章の前。
- **Order of telling:** 語られる単位：WW-U-1504（V05 第四章）、WW-U-1509（V05 第九章）。
- **Story-time relation and uncertainty:** 第四章の枠の現在 → この章。前後は高い。根拠は、フランがシーラの弟子を第四章で初めて聞き、この章では知っていたこと。煙管は根拠にしない。同じ年の一続きは POSSIBLE、中。状態：前後は INFERENCE、高い。同じ年は POSSIBLE、中。
- **Supporting evidence:** 〔V05 s015.b0020–0022〕〔V05 s019.b0082–0085〕〔V05 s027.b0007〕〔V05 s029.b0298〕〔V05 s029.b0422〕
- **Contrary evidence:** 第九章は第四章の訪問に触れない。
- **Feasible alternative orderings:** 同じ年の旅行の続きか、後の年の別の旅行か。前者は中（査読の第 36 行）。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1504。[V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1509。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

### WW-T-1514 — 第八章と第九章の前後

- **Events related:** 第八章と第九章の前後。
- **Order of telling:** 語られる単位：WW-U-1508（V05 第八章）、WW-U-1509（V05 第九章）。
- **Story-time relation and uncertainty:** 第八章とこの章の前後は決まらない。配置は時の順の証拠にしない。状態：UNRESOLVED。
- **Supporting evidence:** 〔V05 s025.b0183〕〔V05 s027.b0020〕〔V05 s029.b0553〕
- **Contrary evidence:** どちらも秋で、互いに触れない。
- **Feasible alternative orderings:** 第八章が先、第九章が先、の二つとも残る。配置は証拠にしない。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1508。[V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1509。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

### WW-T-1515 — 第九章は、第一巻第一章、第二巻第八章、第三巻第十三章の後

- **Events related:** 第九章は、第一巻第一章、第二巻第八章、第三巻第十三章の後。
- **Order of telling:** 語られる単位：WW-U-0301（V01 第一章〈魔法使いの国〉）、WW-U-0609（V02 第八章〈正直者の国〉）、WW-U-0913（V03 第十三章〈切り裂き魔〉）、WW-U-1509（V05 第九章）。
- **Story-time relation and uncertainty:** 第一巻第一章、第二巻第八章、第三巻第十三章 → この章。第四巻との前後の手がかりはない。状態：INFERENCE。
- **Supporting evidence:** 〔V05 s029.b0047〕〔V05 s029.b0176〕〔V05 s029.b0431〕〔V05 s029.b0436〕
- **Contrary evidence:** 手がかりは、第三巻第十四章の〈私〉たちが分け合う範囲に入る（WW-X-1551）。
- **Feasible alternative orderings:** 第四巻の前、後、のどちらも残る。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1509。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

### WW-T-1516 — 第九章の章の内の時

- **Events related:** 第九章の章の内の時。
- **Order of telling:** 語られる単位：WW-U-1509（V05 第九章）。
- **Story-time relation and uncertainty:** 章の中の時。到着の日に入れ替わりと騒ぎ、翌日にミナとの会話、後日に返信、別れ。翌日の会話の時点で入れ替わりが解けていたかは書かれない。状態：OBSERVATION。
- **Supporting evidence:** 〔V05 s029.b0236〕〔V05 s029.b0390〕〔V05 s029.b0411〕〔V05 s029.b0451〕
- **Contrary evidence:** 翌日の会話の時に、入れ替わりが解けていたかが書かれない。
- **Feasible alternative orderings:** 返信が届くまでの日数は決まらない。
- **Admitted frontier:** WW-MAIN-V05 の巻末（s034）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1509。[V05 精読](readings/WW_MAIN_V05_READING.md) E。[V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) L。

Rows WW-T-1801 to WW-T-1810 relate units of WW-MAIN-V06, some to units of V02 and V03. Chapter numbers in them are V06 chapters unless another volume is written. They are mechanical copies of section L of the V06 annex. The route of every row is [V06 精読](readings/WW_MAIN_V06_READING_LOCAL_UNITS.md) D, at the units the row names; [V06 精読](readings/WW_MAIN_V06_READING.md) E; [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) L. WW-T-1804, 1807 and 1810 hold only on the condition their titles state.

### WW-T-1801 — 第一章冒頭の散歩は、登録の拒みと出会いより後

- **Events related:** 第一章の冒頭の散歩、登録を断られること、占いの店での出会い。
- **Order of telling:** WW-U-1801（V06 第一章）の中。散歩〔V06 s011.b0007–0025〕を先に、拒みと出会い〔V06 s011.b0032–0092〕を後に語る。
- **Story-time relation and uncertainty:** 拒みと出会い → 散歩。散歩で二人はもう連れ立ち、イレイナが頼みの中身を尋ねる。状態：INFERENCE、高い。訳は、問いの中身が出会いを前提にすること。
- **Supporting evidence:** 〔V06 s011.b0022〕〔V06 s011.b0032–0092〕
- **Contrary evidence:** 次のイレイナの区間は、改めての依頼から始まる〔V06 s011.b0097〕。
- **Feasible alternative orderings:** 散歩が依頼の直後か、同じ依頼を相手の側から書いたものかは決まらない。どちらでも、出会いより後である。
- **Admitted frontier:** WW-MAIN-V06 の巻末（s042）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。

### WW-T-1802 — 第一章の、同じ朝の二つの版

- **Events related:** ドロシーが見た朝と、イレイナが問い詰めた朝。
- **Order of telling:** WW-U-1801（V06 第一章）の中。ドロシーの区間〔V06 s011.b0276–0314〕を先に、イレイナの区間〔V06 s011.b0318–0419〕を後に語る。
- **Story-time relation and uncertainty:** 同じ朝の同じ出来事を、二人の側から語る。状態：INFERENCE、とても高い。訳は、笑い合うことと、ほうきがイレイナの手にあることが、二つの版で合うこと。
- **Supporting evidence:** 〔V06 s011.b0303–0304〕〔V06 s011.b0405–0411〕
- **Contrary evidence:** 遠くから見たドロシーの版には、言葉が届かない。二つの版の始まりと終わりは同じ長さではない。
- **Feasible alternative orderings:** 別の朝とする並びは、書き置きの後の流れに置き場がない。
- **Admitted frontier:** WW-MAIN-V06 の巻末（s042）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。

### WW-T-1803 — 第三章の章の内の時

- **Events related:** 数年前の不貞と失脚、夫の帰り、依頼、偽の手紙、取材、離婚、選挙。
- **Order of telling:** WW-U-1803（V06 第三章）の中。記者の朝から始め、依頼と手紙の作者を後で明かす。
- **Story-time relation and uncertainty:** 不貞の露見と失脚 → 今年の夫の帰り → 初日の依頼 → 二日目の手紙 → 三日目の早朝に記者が読む → 取材と新聞 → 離婚 → 語り手がコーヒーを飲む → 語り手が去る → 数日後にマシューが勝つ。状態：本文の日の数え方と会話によるものは高い、離婚から選挙までの長さは未決。
- **Supporting evidence:** 〔V06 s017.b0004〕〔V06 s017.b0126–0136〕〔V06 s017.b0162–0221〕〔V06 s017.b0251–0253〕〔V06 s017.b0304–0317〕〔V06 s017.b0343–0372〕〔V06 s019.b0004〕
- **Contrary evidence:** 取材の時の地の文は、手紙の作者を知らない形で書かれる。順ではなく、語り方の食い違いである（WW-C-1807）。
- **Feasible alternative orderings:** 見つけた限り、起きた順を替える別の並びはない。離婚の日は言われない。
- **Admitted frontier:** WW-MAIN-V06 の巻末（s042）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。

### WW-T-1804 — 第三巻第九章は、第四章より前（旅路の段が同じ時だけ）

- **Events related:** 第三巻第九章で語り手が初めて自分のほうきを人の姿にすることと、第四章でほうきに看病を頼むこと。
- **Order of telling:** WW-U-0909（V03 第九章）、WW-U-1804（V06 第四章）。
- **Story-time relation and uncertainty:** 第三巻第九章 → 第四章。状態：INFERENCE、旅路の段が同じという条件の下で高い。訳は、前者で、それまで自分の持ち物にこの魔法を使わなかったと言い、後者で、頼ることが習いになっていること。条件（WW-X-1810）は未決である。
- **Supporting evidence:** 〔V03 s023.b0016–0020〕〔V06 s022.b0203〕〔V06 s020.b0040〕
- **Contrary evidence:** 第三巻の言は、語り手の思い返しによる。
- **Feasible alternative orderings:** 二つの章の語り手が別の〈私〉なら、前後は言えない。同じ条件に掛かる WW-T-1807 と、互いの裏づけには数えない。
- **Admitted frontier:** WW-MAIN-V06 の巻末（s042）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。

### WW-T-1805 — 第五章の章の内の時

- **Events related:** 国の滅び、奴隷市、ユースティアの年月、宿屋の夜、魔女の死、森の一日。
- **Order of telling:** WW-U-1805（V06 第五章）の中。森の家の話を先に、宿屋の夜〔V06 s025.b0188–0247〕を後に語る。
- **Story-time relation and uncertainty:** 国の滅び → 奴隷市 → ユースティアの年月 → 宿屋の夜 → 魔女の死 → 森の一日。状態：INFERENCE、高い。訳は、それぞれの区間が、前の出来事を済んだこととして語ること。
- **Supporting evidence:** 〔V06 s025.b0170〕〔V06 s025.b0188〕〔V06 s025.b0280〕〔V06 s025.b0305〕
- **Contrary evidence:** 国が滅びた訳と時は、二つの証言で食い違うところがある。順は両方で同じである。
- **Feasible alternative orderings:** 宿屋の夜と魔女の死の間の日数は、数えられない。順を替える並びは見つけた限りない。
- **Admitted frontier:** WW-MAIN-V06 の巻末（s042）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。

### WW-T-1806 — 第六章の章の内の時

- **Events related:** 前日の出会いと依頼、縮んだ朝、マッチ売り、路地、役所、別れ。
- **Order of telling:** WW-U-1806（V06 第六章）の中。縮んだ朝のあらすじ〔V06 s026.b0003–0016〕を先に、前日〔V06 s026.b0020–0149〕を後に語る。黒丸の区間は、白丸の区間と短く重なる。
- **Story-time relation and uncertainty:** 前日 → 縮んだ朝 → 三日間のマッチ売り → プリシラの反撃と路地 → 役所 → 別れ。状態：とても高い。訳は、語り手が戻ることを断り、朝に追いつくこと。
- **Supporting evidence:** 〔V06 s026.b0014–0020〕〔V06 s026.b0149〕〔V06 s028.b0089〕〔V06 s028.b0289〕
- **Contrary evidence:** あらすじは、終わりに自分で取り消される〔V06 s026.b0010–0013〕。
- **Feasible alternative orderings:** 順を替える並びは見つけた限りない。
- **Admitted frontier:** WW-MAIN-V06 の巻末（s042）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。

### WW-T-1807 — 第二巻第十四章は、第六章より前（旅路の段が同じ時だけ）

- **Events related:** 第二巻第十四章で、語り手が自分の猫の体質を初めて知ることと、第六章で、初めから知っていること。
- **Order of telling:** WW-U-0615（V02 第十四章）、WW-U-1806（V06 第六章）。
- **Story-time relation and uncertainty:** 第二巻第十四章 → 第六章。状態：INFERENCE、旅路の段が同じという条件の下で高い。訳は、前者で体質を知らなかったと書き、後者で体質として語ること。条件（WW-X-1815）は未決である。
- **Supporting evidence:** 〔V02 s033.b0083〕〔V06 s028.b0192〕
- **Contrary evidence:** 第六章は、いつ知ったかを言わない。
- **Feasible alternative orderings:** 別の〈私〉がほかの折に体質を知ったなら、前後は言えない。同じ条件に掛かる WW-T-1804 と、互いの裏づけには数えない。
- **Admitted frontier:** WW-MAIN-V06 の巻末（s042）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。

### WW-T-1808 — 第七章の章の内の時

- **Events related:** 宿での出会い、街での手本、一週間、夜の街、後日の噂。
- **Order of telling:** WW-U-1807（V06 第七章）の中。語る順と起きた順は同じである。
- **Story-time relation and uncertainty:** 出会いと手本 → 一週間ほど → 出国の夜 → いつとも知れない後日の噂。状態：とても高い。訳は、本文の時の語。
- **Supporting evidence:** 〔V06 s031.b0210–0211〕〔V06 s031.b0261〕
- **Contrary evidence:** 記されていない。順を乱す語を探して、見つけた限りない。
- **Feasible alternative orderings:** 噂を聞いた日は、後のどの章とも結べない。
- **Admitted frontier:** WW-MAIN-V06 の巻末（s042）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。

### WW-T-1809 — 第八章の日の順

- **Events related:** 一か月前の家出、一日目から七日目まで。
- **Order of telling:** WW-U-1808（V06 第八章）の中。語る順は、六日目の昼、三日目の昼、一か月前の昼、三日目の夜、四日目の夕方と夜、五日目の夕方と夜、六日目の昼、一日目の昼、六日目の昼、七日目の昼である。
- **Story-time relation and uncertainty:** 一か月前 → 一日目 → （二日目は書かれない）→ 三日目 → 四日目 → 五日目 → 六日目 → 七日目。状態：とても高い。訳は、日付の見出し。
- **Supporting evidence:** 〔V06 s034.b0003〕〔V06 s034.b0076〕〔V06 s036.b0186〕〔V06 s036.b0211〕〔V06 s036.b0240〕〔V06 s036.b0290〕〔V06 s036.b0312〕〔V06 s036.b0489〕〔V06 s036.b0511〕〔V06 s036.b0614〕〔V06 s036.b0673〕〔V06 s038.b0002〕
- **Contrary evidence:** 五日目の夕方に、出会って六日ほどと言う〔V06 s036.b0408〕。見出しで数えれば五日目で、概数と読む。セラの手伝いの始まりは、一か月前と一週間前で食い違う（WW-OE-1838）。
- **Feasible alternative orderings:** 六日目の昼を、三日目の教室での物思いとする読みは、一日目と七日目の見出しに合わない。
- **Admitted frontier:** WW-MAIN-V06 の巻末（s042）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。

### WW-T-1810 — 第六章は、第八章より前（WW-X-1820 が保たれる時だけ）

- **Events related:** 第六章で若返りの薬を渡されることと、第八章でイレイナが若く見せる薬を荷から出すこと。
- **Order of telling:** WW-U-1806（V06 第六章）、WW-U-1808（V06 第八章）。
- **Story-time relation and uncertainty:** 第六章 → 第八章。状態：INFERENCE、高い。訳は、荷に入れた物が荷から出ること。WW-X-1820 の強さを上限とする。
- **Supporting evidence:** 〔V06 s028.b0383〕〔V06 s030.b0009〕〔V06 s036.b0654–0657〕
- **Contrary evidence:** 第八章は、国も少女も名指さない。前後が言える時も、続きではない。真冬〔V06 s026.b0022〕から夏の終わり〔V06 s034.b0005〕まで、少なくとも半年ほどが間に入る。
- **Feasible alternative orderings:** 二つの薬が別の品なら、前後は言えない。間にほかの章が入るかも言えない。
- **Admitted frontier:** WW-MAIN-V06 の巻末（s042）。
- **Mode:** PROSPECTIVE_AT_BOUNDARY。

Rows WW-T-2101 to WW-T-2112 relate units of WW-MAIN-V07, some to V06 chapter 8. Chapter numbers in them are V07 chapters unless another volume is written. They are mechanical copies of section L of the V07 annex, with the same routes as the edges. WW-T-2101, 2108 and 2111 hold only as far as the edges they name. WW-T-2111 keeps the conflict of the seasons between V06 and V07 open and lists the possible orders.

### WW-T-2101 — The scene of chapter 1 is before the awakening in chapter 6

- **Events related:** The meeting in the shop in chapter 1, and the dragon's awakening, the journey and the meeting again in chapter 6.
- **Order of telling:** Told in the order WW-U-2101 (chapter 1), then the recollection in WW-U-2106 (chapter 6).
- **Story-time relation and uncertainty:** Chapter 1 → request → awakening. Status: INFERENCE, very high. Reason: the recollection says that that day was the day of the request. The strength of WW-X-2104 is the upper limit.
- **Supporting evidence:** 〔V07 s025.b0352–0385〕〔V07 s023.b0093–0095〕
- **Contrary evidence:** Neither the name of the country nor the request appears in chapter 1. For the length of the journey there is only the narrator's own statement 〔V07 s011.b0011〕.
- **Feasible alternative orderings:** If the two scenes in the shop are different occasions, nothing can be said about before and after. The number of days between is not written.
- **Admitted frontier:** End of WW-MAIN-V07 (s042).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2102 — Chapter 2 is in early summer

- **Events related:** The whole of chapter 2.
- **Order of telling:** WW-U-2102 (chapter 2).
- **Story-time relation and uncertainty:** A few days in early summer 〔V07 s012.b0003–0004〕. Before or after the other chapters: UNRESOLVED.
- **Supporting evidence:** 〔V07 s012.b0003–0004〕〔V07 s014.b0495〕
- **Contrary evidence:** No sentence is found that touches on the events of another chapter.
- **Feasible alternative orderings:** It can be placed before or after any of the chapters.
- **Admitted frontier:** End of WW-MAIN-V07 (s042).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2103 — Order within chapter 3

- **Events related:** The past of the two, the commission at the palace, the meeting in the forest, the talk with ルイス (Ruisu) before entering the house, supper, エルフリーデ's (Erufurīde) wish, the help and the letter, the parting on the following day.
- **Order of telling:** WW-U-2103 (chapter 3). The letter is placed at the beginning; the past, and the talk before entering the house, come later.
- **Story-time relation and uncertainty:** The order written above. Status: OBSERVATION. The season is spring 〔V07 s015.b0033〕. Whether the time when the letter is opened in the palace is before or after the parting is not written. Before or after the other chapters: UNRESOLVED.
- **Supporting evidence:** 〔V07 s015.b0005–0027〕〔V07 s017.b0238–0241〕〔V07 s017.b0282–0288〕
- **Contrary evidence:** The order of telling and the order of happening differ, so whether the two talks are before or after supper is not settled by the order of the narration alone.
- **Feasible alternative orderings:** The scene in which the letter is read can be placed either before or after the parting.
- **Admitted frontier:** End of WW-MAIN-V07 (s042).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2104 — The three times of chapter 4

- **Events related:** The carrying of the statue by フラン (Furan) and the master, サヤ's (Saya) repair, イレイナ's (Ireina) visit.
- **Order of telling:** WW-U-2104 (chapter 4). Told in the order サヤ, イレイナ, フラン.
- **Story-time relation and uncertainty:** Carrying → about twenty years → repair (midsummer) → a few days → visit. Status: OBSERVATION. That it is after V02 chapter 8: INFERENCE, medium to high. Reason: サヤ's hair ornament and witch name 〔V02 s022.b0151〕〔V07 s020.b0033–0034〕.
- **Supporting evidence:** 〔V07 s018.b0010〕〔V07 s018.b0049〕〔V07 s020.b0013〕〔V07 s020.b0033–0034〕
- **Contrary evidence:** No sentence is found that connects it with any other scene of V02 or with any other chapter of this volume.
- **Feasible alternative orderings:** If the time when サヤ became a witch is not known, the order relative to V02 loosens.
- **Admitted frontier:** End of WW-MAIN-V07 (s042).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2105 — The statue was given about twenty years ago

- **Events related:** The giving of the statue, the time of フラン's training, the beginning of the custom in V03.
- **Order of telling:** WW-U-2104 (chapter 4), V03 chapter 12.
- **Story-time relation and uncertainty:** About twenty years ago 〔V07 s018.b0049〕 and ten-odd years 〔V03 s028.b0147〕. Both are approximate numbers. Before or after within the journey: UNRESOLVED.
- **Supporting evidence:** 〔V07 s018.b0049〕〔V03 s028.b0147〕
- **Contrary evidence:** Both numbers are rounded.
- **Feasible alternative orderings:** The numbers fit whether the carrying of the statue is before or after the writing on the wall.
- **Admitted frontier:** End of WW-MAIN-V07 (s042).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2106 — Chapter 5 is soon after the journey began

- **Events related:** The village of beauties only, and the meeting with the old woman in a town later.
- **Order of telling:** WW-U-2105 (chapter 5).
- **Story-time relation and uncertainty:** Beginning of the journey → interval of time → town. The scene in the village is likely to be the earliest of イレイナ's stories in this volume: INFERENCE, medium. Reason: there are only the narrator's own words about the time 〔V07 s021.b0003–0004〕.
- **Supporting evidence:** 〔V07 s021.b0003–0004〕〔V07 s021.b0225–0232〕
- **Contrary evidence:** She says only that she had forgotten it for a long time, and no mention of the village is found in the earlier volumes 〔V07 s021.b0226〕. There is no date by which it could be compared with the beginning of the journey and the number of years given for the brooch 〔V01 s009.b0232–0233〕.
- **Feasible alternative orderings:** Chapters 1, 2 and 3 can also be placed at an early time.
- **Admitted frontier:** End of WW-MAIN-V07 (s042).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2107 — Order of chapter 6

- **Events related:** The sealing, the rebuilding of the country of the wall, the request in the shop, the awakening and the three days' journey, the meeting again, the manuscript, the present.
- **Order of telling:** WW-U-2106 (chapter 6), WW-U-2101 (chapter 1). Told in the order legend, journey, telling of the past, meeting again, recollection.
- **Story-time relation and uncertainty:** From the sealing to the awakening, four hundred years 〔V07 s023.b0040〕. Request → awakening → journey → meeting again → a few days later. Status: OBSERVATION. Before or after the other chapters, except chapter 1: UNRESOLVED.
- **Supporting evidence:** 〔V07 s023.b0040〕〔V07 s025.b0241〕〔V07 s025.b0362–0385〕〔V07 s025.b0450–0457〕
- **Contrary evidence:** The number of years is also given as about four hundred 〔V07 s023.b0003〕.
- **Feasible alternative orderings:** The interval from the request to the awakening is not written.
- **Admitted frontier:** End of WW-MAIN-V07 (s042).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2108 — Order of chapter 7, and its place before or after V06 chapter 8

- **Events related:** The day at the age of eight, entering the academy, the announcement of failure, the watch, the work in the shop, リナリア's (Rinaria) question. The seven days of V06 chapter 8.
- **Order of telling:** WW-U-2107 (chapter 7), V06 chapter 8.
- **Story-time relation and uncertainty:** The day at the age of eight is seven years ago, entering the academy half a year ago 〔V07 s027.b0054〕. V06 chapter 8 → chapter 7: INFERENCE, medium to high from this chapter alone. With chapter 9 it rises to very high (WW-X-2123, WW-T-2111).
- **Supporting evidence:** 〔V07 s027.b0004〕〔V07 s027.b0054〕〔V07 s029.b0195〕〔V07 s027.b0067〕〔V06 s036.b0058〕
- **Contrary evidence:** The difference between the courses is a conjecture about how the institution changed.
- **Feasible alternative orderings:** Without chapter 9 the reverse order also remains.
- **Admitted frontier:** End of WW-MAIN-V07 (s042).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2109 — The two strands of chapter 8

- **Events related:** The present on the side of the teacher and the owner of the bakery, アルテ (Arute) and リナリア four hundred years ago, the present of chapter 6.
- **Order of telling:** WW-U-2108 (chapter 8). Told alternately, with white circles and black circles.
- **Story-time relation and uncertainty:** アルテ and リナリア spend ten hours, and in the present about sixty-seven hours pass 〔V07 s030.b0158–0167〕. The collapse of the academy happens during that time. Relative to the present of chapter 6, a little before or about the same time: low certainty.
- **Supporting evidence:** 〔V07 s030.b0158–0167〕〔V07 s032.b0044〕〔V07 s032.b0223–0251〕
- **Contrary evidence:** The four hundred years are an approximate number in both cases 〔V07 s023.b0003〕〔V07 s023.b0040〕〔V07 s030.b0158〕.
- **Feasible alternative orderings:** The present of chapter 6 can be placed either before or after the present of chapter 8 (WW-OE-2130).
- **Admitted frontier:** End of WW-MAIN-V07 (s042).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2110 — Calendar order of the serial; seven years earlier happens once

- **Events related:** The attack and the rescue seven years earlier, the taking home of the sand, the collapse of the academy, the sending to seven years earlier.
- **Order of telling:** WW-U-2107, WW-U-2108, WW-U-2109 (chapters 7 to 9).
- **Story-time relation and uncertainty:** The one day seven years earlier exists only once and is told from different positions. Status: INFERENCE, high. Reason: the acts that come from the future agree with the memory and the history told earlier (WW-LW-2120, WW-C-2119).
- **Supporting evidence:** 〔V07 s027.b0010–0045〕〔V07 s029.b0232〕〔V07 s033.b0003〕〔V07 s035.b0039–0042〕〔V07 s035.b0241–0250〕〔V07 s035.b0306–0329〕
- **Contrary evidence:** There is no sentence that says the past cannot be changed.
- **Feasible alternative orderings:** An order in which the past was rewritten once and the memories changed together with it. No trace of the time before the change is found.
- **Admitted frontier:** End of WW-MAIN-V07 (s042).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2111 — The attack of seven years earlier comes a few days after V06 chapter 8

- **Events related:** The seven days of V06 chapter 8, and the one day seven years earlier in chapter 9.
- **Order of telling:** WW-U-2109 (chapter 9), V06 chapter 8 (WW-U-1808).
- **Story-time relation and uncertainty:** V06 chapter 8 → a few days → attack → seven years → chapters 7 to 10. Status: INFERENCE. For the order: very high. For the interval being a few days: high.
- **Supporting evidence:** The sentence that she had been pretending to be a student until the other day 〔V07 s035.b0111〕, the words “so you had not yet left the country” 〔V07 s035.b0175〕, the words about a few days before 〔V07 s035.b0202〕.
- **Contrary evidence:** The words for the season do not agree. The sixth day in V06 is the end of summer 〔V06 s034.b0005〕; the attack seven years earlier is at the time when summer is drawing near 〔V07 s035.b0300〕 (WW-OE-2135).
- **Feasible alternative orderings:** (1) The interval is a few days as stated, and either one of the phrases for the season is loose or there is a discrepancy between the two volumes. (2) If the seasons are as stated, the interval becomes about nine months. The sentence that the stay had been more than long enough 〔V07 s035.b0087〕 fits; the other day and a few days before do not. (3) A second stay in another year. This too does not fit the other day and a few days before, nor the words “so you had not yet left”. (1) is adopted, but which phrase is loose is not decided. The interval of about half a year from midwinter to the end of summer in WW-T-1810 and WW-X-1821 shrinks to about five months if the season of V07 is adopted. The order does not change either way.
- **Admitted frontier:** End of WW-MAIN-V07 (s042).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2112 — The last return in time reaches the same time as the beginning of chapter 7

- **Events related:** The throwing of the watch from the window, the finding of the watch in chapter 7, the rebuilding, the resignation, leaving the country.
- **Order of telling:** WW-U-2107 (chapter 7), WW-U-2110 (chapter 10).
- **Story-time relation and uncertainty:** The throwing and the finding are at the same time. In the present the order is: coming back, the last return in time, the rebuilding, the resignation and the farewell party (which of these two is first is not written), leaving the country 〔V07 s036.b0022〕〔V07 s036.b0042〕〔V07 s036.b0093–0117〕〔V07 s038.b0007–0013〕. Status: OBSERVATION and INFERENCE, very high (WW-X-2129).
- **Supporting evidence:** 〔V07 s036.b0057–0089〕〔V07 s027.b0126–0138〕〔V07 s036.b0094–0096〕〔V07 s038.b0001–0010〕
- **Contrary evidence:** The point of arrival is said to be a few days before 〔V07 s036.b0062〕, but since the beginning of chapter 7 the absence of about sixty-seven hours 〔V07 s030.b0167〕 and the few days after it have passed. The words a few days are taken to be loose.
- **Feasible alternative orderings:** The reading that the thrown watch hit a different country bumpkin on a different night. It is weak, because the place, the sound and the cry agree.
- **Admitted frontier:** End of WW-MAIN-V07 (s042).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

Rows WW-T-2401 to WW-T-2419 relate units of WW-MAIN-V08, some to units of earlier volumes. Chapter numbers in them are V08 chapters unless another volume is written. They are mechanical copies of section L of the V08 annex, with the same routes as the edges. A row whose confidence names an edge holds only as far as that edge.

### WW-T-2401 — Chapter 1 and the night of chapter 7

- **Units or events related:** The departure of chapter 1; the reunion of chapter 7.
- **Order of telling:** First and last story of the volume.
- **Story-time relation with its uncertainty:** The departure lies a few days before the circled date 〔V08 s011.b0003〕, the reunion on the night of the comet 〔V08 s034.b0430–0431〕. That the circled date is the comet's day is an inference.
- **Supporting evidence:** 〔V08 s011.b0015–0016〕〔V08 s034.b0553〕
- **Contrary evidence:** None found; the date is not named.
- **Feasible alternative orderings:** An earlier or later return of the comet, if WW-X-2401 fails.
- **Confidence:** Very high, dependent on WW-X-2401.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2402 — Chapter 2 after V07 chapter 6

- **Units or events related:** WW-U-2402; V07 chapter 6.
- **Order of telling:** V07 before V08.
- **Story-time relation with its uncertainty:** The address of the old woman presupposes the meeting. Conditional on WW-X-2406 to WW-X-2408.
- **Supporting evidence:** 〔V08 s014.b0460–0467〕〔V07 s025.b0448–0459〕
- **Contrary evidence:** In V06 the narrator has never heard of a witch who can cure any illness 〔V06 s020.b0010〕; this orders nothing.
- **Feasible alternative orderings:** Knowledge by hearsay.
- **Confidence:** High on the condition.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2403 — Scenes with the reaction to cats before chapter 2

- **Units or events related:** WW-U-2402; V02, V03, V05 and V06, scenes in which イレイナ rejects cats.
- **Order of telling:** Earlier volumes first.
- **Story-time relation with its uncertainty:** If the cure lasts and one person lives all of them, those scenes lie earlier.
- **Supporting evidence:** 〔V08 s014.b0397–0399〕〔V02 s033.b0079–0084〕〔V03 s021.b0274〕〔V05 s012.b0048〕〔V06 s028.b0177–0192〕
- **Contrary evidence:** None found.
- **Feasible alternative orderings:** A cure only for a time; different lines of experience.
- **Confidence:** Medium. Two conditions are unproved.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2404 — Chapter 3 after the fall of ビエラ

- **Units or events related:** WW-U-2403; the end of ビエラ.
- **Order of telling:** Chapter 3 before chapter 7.
- **Story-time relation with its uncertainty:** Later than the fall, only if WW-X-2411 holds; otherwise undated.
- **Supporting evidence:** 〔V08 s017.b0003〕〔V08 s032.b0235〕
- **Contrary evidence:** None found.
- **Feasible alternative orderings:** Any place in the journey.
- **Confidence:** Medium, on the condition.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2405 — Chapter 4 between two parts of V04 chapter 2

- **Units or events related:** WW-U-2404; V04 chapter 2, departure of ユーリィ and the scene a year later.
- **Order of telling:** V04 before V08.
- **Story-time relation with its uncertainty:** After the departure and before the scene in which サヤ is her friend.
- **Supporting evidence:** 〔V08 s020.b0044〕〔V08 s020.b0076〕〔V04 s014.b0174〕〔V04 s014.b0181–0197〕; the country of mages admits mages only, as in V01 〔V01 s009.b0022〕.
- **Contrary evidence:** The thought that she may not have drunk coffee for a year 〔V04 s014.b0215〕. V04 tells how she came to know サヤ at the examinations and mentions no earlier collision 〔V04 s014.b0192–0194〕; since no names are exchanged here 〔V08 s020.b0074–0078〕, both can stand.
- **Feasible alternative orderings:** None that keeps サヤ unknown to her.
- **Confidence:** High.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2406 — Chapter 4 after V04 chapter 10

- **Units or events related:** WW-U-2404; V04 chapter 10; V05 chapter 6.
- **Order of telling:** V04, V05, V08.
- **Story-time relation with its uncertainty:** After アムネシア's return home; the order with V05 chapter 6 is open.
- **Supporting evidence:** 〔V08 s022.b0015–0018〕
- **Contrary evidence:** None found.
- **Feasible alternative orderings:** Before or after V05 chapter 6 〔V05 s021.b0055〕.
- **Confidence:** High for the first relation.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2407 — ユーリィ's visit to a café with cat ears before chapter 4

- **Units or events related:** WW-U-2404, WW-U-2405.
- **Order of telling:** Told in chapter 4; the shop appears in chapter 5.
- **Story-time relation with its uncertainty:** Earlier than the day of chapter 4.
- **Supporting evidence:** 〔V08 s020.b0051–0054〕
- **Contrary evidence:** None found.
- **Feasible alternative orderings:** Before or during the stay of chapter 5's narrator.
- **Confidence:** High; that it is the shop of chapter 5 depends on WW-X-2427.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2408 — Chapter 4 and V07 chapter 2

- **Units or events related:** WW-U-2404; V07 chapter 2.
- **Order of telling:** V07 before V08.
- **Story-time relation with its uncertainty:** Open.
- **Supporting evidence:** 〔V08 s020.b0131〕〔V07 s014.b0481〕
- **Contrary evidence:** None.
- **Feasible alternative orderings:** Either order.
- **Confidence:** Undecided. Missing: any mention of the one in the other.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2409 — Chapter 2 before chapter 5

- **Units or events related:** WW-U-2402, WW-U-2405.
- **Order of telling:** Chapter 2, then 5.
- **Story-time relation with its uncertainty:** Chapter 5 follows by a short time. One person lives both (WW-X-2423, confirmed).
- **Supporting evidence:** 〔V08 s025.b0015〕
- **Contrary evidence:** The later mention of the constitution as hers 〔V08 s025.b0214〕.
- **Feasible alternative orderings:** None found.
- **Confidence:** Very high.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2410 — The day of chapter 4 and the stay of chapter 5

- **Units or events related:** WW-U-2404, WW-U-2405.
- **Order of telling:** Chapter 4, then 5.
- **Story-time relation with its uncertainty:** The day of chapter 4 lies before the last scene of chapter 5; before or during a stay of at least about a week.
- **Supporting evidence:** 〔V08 s025.b0324〕〔V08 s025.b0534〕〔V08 s025.b0562–0565〕
- **Contrary evidence:** None found.
- **Feasible alternative orderings:** Before her arrival; during her stay.
- **Confidence:** Very high for the first relation, dependent on WW-X-2425.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2411 — Chapter 5 after the earlier meetings

- **Units or events related:** WW-U-2405; meetings with シーラ (Shīra), アヴィリア, ユーリィ and シャロン in V03 or V05, V04 and V07.
- **Order of telling:** Earlier volumes first.
- **Story-time relation with its uncertainty:** Later than all of them; within about a year of V04 chapter 2.
- **Supporting evidence:** 〔V08 s025.b0104〕〔V08 s025.b0171〕〔V08 s025.b0567〕〔V04 s012.b0040〕〔V04 s014.b0174〕〔V08 s012.b0006〕
- **Contrary evidence:** None found.
- **Feasible alternative orderings:** A shared past of several tellers.
- **Confidence:** High for the order, medium for the year.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2412 — The night at the fire and the comet

- **Units or events related:** WW-U-2406; the comet.
- **Order of telling:** Within the chapter.
- **Story-time relation with its uncertainty:** About ten days before the comet; the end of the chapter some days later.
- **Supporting evidence:** 〔V08 s028.b0207〕〔V08 s030.b0356〕〔V08 s030.b0498〕
- **Contrary evidence:** None found.
- **Feasible alternative orderings:** A loose “about”.
- **Confidence:** High.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2413 — The departure of chapter 1 and the end of chapter 6

- **Units or events related:** WW-U-2401, WW-U-2406.
- **Order of telling:** Chapter 1, then 6.
- **Story-time relation with its uncertainty:** At about the end of chapter 6 or later, if both wait for the same return.
- **Supporting evidence:** 〔V08 s011.b0003〕〔V08 s028.b0207〕〔V08 s030.b0498〕
- **Contrary evidence:** None found.
- **Feasible alternative orderings:** Another return.
- **Confidence:** Medium.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2414 — Four years of travel

- **Units or events related:** WW-U-2406; statements on age and training in V01 and V04.
- **Order of telling:** Earlier volumes first.
- **Story-time relation with its uncertainty:** イレイナ supposes that she has travelled for about four years 〔V08 s028.b0180–0181〕; that is not earlier than those statements.
- **Supporting evidence:** 〔V01 s019.b0025–0026〕〔V04 s028.b0091–0093〕
- **Contrary evidence:** The figure is a guess made to match the traveller's four years.
- **Feasible alternative orderings:** An earlier point in the journey.
- **Confidence:** Low to medium.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2415 — Chapter 2 before chapter 7

- **Units or events related:** WW-U-2402, WW-U-2407.
- **Order of telling:** Chapter 2, then 7.
- **Story-time relation with its uncertainty:** Earlier, if WW-X-2435 holds.
- **Supporting evidence:** 〔V08 s034.b0230〕
- **Contrary evidence:** None found.
- **Feasible alternative orderings:** None on the condition.
- **Confidence:** High, on the condition.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2416 — Chapter 6 before chapter 7

- **Units or events related:** WW-U-2406, WW-U-2407.
- **Order of telling:** Chapter 6, then 7.
- **Story-time relation with its uncertainty:** A few days earlier, if one person lives both, since イレイナ can have lived through one return only.
- **Supporting evidence:** 〔V08 s028.b0207〕〔V08 s030.b0498〕〔V08 s032.b0235〕〔V08 s034.b0189〕〔V08 s034.b0430–0431〕
- **Contrary evidence:** The calendar is tight.
- **Feasible alternative orderings:** Two tellers, or two returns.
- **Confidence:** High, on the condition.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2417 — The order of フラン's life

- **Units or events related:** WW-U-2407; V01, V03, V05.
- **Order of telling:** Out of order over the volumes.
- **Story-time relation with its uncertainty:** The week in the ruin, return, flight, years with the master (V03, V05), teaching of イレイナ (V01), reunion.
- **Supporting evidence:** 〔V08 s034.b0189〕〔V08 s034.b0487〕〔V08 s034.b0570–0576〕〔V01 s019.b0229–0237〕; ages five, ten and thirteen 〔V08 s032.b0018〕〔V08 s032.b0038〕〔V08 s032.b0037〕
- **Contrary evidence:** WW-X-2442.
- **Feasible alternative orderings:** The examinations of V05 before the years with the master.
- **Confidence:** High for the order, open for the beginning.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2418 — Chapters 5 and 7

- **Units or events related:** WW-U-2405, WW-U-2407.
- **Order of telling:** Chapter 5, then 7.
- **Story-time relation with its uncertainty:** Open; the diary mentions a friend without a name. Chapter 6 lies a few days before chapter 7 (WW-T-2416), so that the place of chapter 5 beside chapter 6 is open in the same way. Fixed is only that chapter 5 follows chapter 2 (WW-T-2409).
- **Supporting evidence:** 〔V08 s034.b0230〕
- **Contrary evidence:** None.
- **Feasible alternative orderings:** Either order.
- **Confidence:** Undecided. Missing: an event of chapter 5 in chapter 7.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

### WW-T-2419 — Six days in the ruin

- **Units or events related:** WW-U-2407.
- **Order of telling:** In order, in two voices.
- **Story-time relation with its uncertainty:** イレイナ arrives six days before the day of the comet; the girl leaves on that day at dusk.
- **Supporting evidence:** 〔V08 s034.b0189〕〔V08 s034.b0271〕〔V08 s034.b0430–0431〕〔V08 s034.b0477–0483〕
- **Contrary evidence:** None found.
- **Feasible alternative orderings:** None.
- **Confidence:** High.
- **Admitted frontier:** End of WW-MAIN-V08 (s040).
- **Mode:** PROSPECTIVE_AT_BOUNDARY.

## Recurrence edges (WW-X)

*Second division, 2026-12-23.* The full blocks WW-X-0301 to WW-X-1226 were moved from this place to [part 3 of this atlas](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_03.md), word for word, because this file was near the limit of WW-GR-0004 (4). Part 3 carries `part_of` and the authority of the whole. The table below is its index; it was taken by script from the blocks, and the blocks govern: a type with a condition, a tier or a strength is shown there in full.

| ID | Units | Label | Relation type (block in [part 3](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_03.md)) |
|---|---|---|---|
| WW-X-0301 | WW-U-0302 | 第二章の語り手とイレイナ | POSSIBLE_SAME_REFERENT |
| WW-X-0302 | WW-U-0303、WW-U-0305、WW-U-0308、WW-U-0307 | 第三章・第五章の語り手とイレイナ | SAME_REFERENT_CONFIRMED |
| WW-X-0303 | WW-U-0304 | 第四章の語り手とイレイナ | POSSIBLE_SAME_REFERENT |
| WW-X-0304 | WW-U-0303 | 続きものの人物 | SAME_REFERENT_CONFIRMED |
| WW-X-0305 | WW-U-0306 | 第六章の〈東洋出身の魔女見習い〉とサヤ | POSSIBLE_SAME_REFERENT |
| WW-X-0306 | see the block | 妹の連れ去りと、妹の言う交際 | SAME_EVENT_RETOLD |
| WW-X-0307 | WW-U-0307 | 第七章の国と、第八章の〈先日滞在した国〉 | SAME_REFERENT_CONFIRMED |
| WW-X-0308 | WW-U-0310 | 第十章の語り手とイレイナ | POSSIBLE_SAME_REFERENT |
| WW-X-0309 | WW-U-0311 | 第十一章の語り手とイレイナ | POSSIBLE_SAME_REFERENT |
| WW-X-0310 | see the block | 第五章の竜と、第十二章の竜 | LEXICAL_SIMILARITY |
| WW-X-0311 | see the block | フーラとフラン | POSSIBLE_SAME_REFERENT |
| WW-X-0312 | see the block | ニケと、イレイナの母 | POSSIBLE_SAME_REFERENT |
| WW-X-0313 | see the block | 師の会いたい人と、イレイナの母 | POSSIBLE_SAME_REFERENT |
| WW-X-0314 | see the block | 崇高な魔女とフラン | POSSIBLE_SAME_REFERENT |
| WW-X-0315 | see the block | 師の〈ある国〉と王立セレステリア | POSSIBLE_SAME_REFERENT |
| WW-X-0316 | WW-U-0301 | 名乗りの定型 | FORMAL_RHYME |
| WW-X-0317 | WW-U-0303 | 関係のない物語 | FORMAL_RHYME |
| WW-X-0318 | WW-U-0304 | 関わらないという言明 | LEXICAL_SIMILARITY |
| WW-X-0319 | WW-U-0301 | 瓶の稽古 | SITUATION_VARIATION |
| WW-X-0320 | see the block | 昇格試験の二つの語り | SAME_EVENT_RETOLD |
| WW-X-0321 | see the block | 予備の帽子 | POSSIBLE_SAME_REFERENT |
| WW-X-0322 | see the block | 師 | SAME_REFERENT_CONFIRMED |
| WW-X-0323 | WW-U-0301 | 名のある七章のイレイナ | SAME_REFERENT_CONFIRMED |
| WW-X-0324 | see the block | サヤ | SAME_REFERENT_CONFIRMED |
| WW-X-0325 | see the block | イレイナの両親 | SAME_REFERENT_CONFIRMED |
| WW-X-0326 | see the block | ニケの冒険譚 | SAME_REFERENT_CONFIRMED |
| WW-X-0327 | see the block | ロベッタと、遠い果ての国 | SAME_REFERENT_CONFIRMED |
| WW-X-0328 | see the block | 第六章の昔読んだ本 | UNRESOLVED |
| WW-X-0329 | WW-U-0301 | 再会と再訪の言葉 | SITUATION_VARIATION |
| WW-X-0330 | see the block | 楽しみに待っていて、と、はい | FORMAL_RHYME |
| WW-X-0331 | see the block | 急ぐという辞去 | FORMAL_RHYME |
| WW-X-0332 | see the block | 長い打ち明けの四つの形 | SITUATION_VARIATION |
| WW-X-0333 | see the block | 人の行き先を決める手紙 | SITUATION_VARIATION |
| WW-X-0334 | see the block | 見下し合う国、譲る国 | THEMATIC_ANALOGY |
| WW-X-0335 | see the block | 怒りと杖 | SITUATION_VARIATION |
| WW-X-0336 | see the block | 伏せて後で開く | FORMAL_RHYME |
| WW-X-0337 | see the block | 他人の事情の、三つの行く末 | SITUATION_VARIATION |
| WW-X-0338 | see the block | 理由を伏せて近づく人 | SITUATION_VARIATION |
| WW-X-0339 | see the block | 善意で渡した品 | THEMATIC_ANALOGY |
| WW-X-0340 | see the block | 読んだ本を枠にする | SITUATION_VARIATION |
| WW-X-0341 | see the block | 誰の手にも分からない | FORMAL_RHYME |
| WW-X-0342 | see the block | パンの注文 | FORMAL_RHYME |
| WW-X-0343 | see the block | いない妹 | THEMATIC_ANALOGY |
| WW-X-0344 | see the block | 決着しない争い | SITUATION_VARIATION |
| WW-X-0345 | see the block | 第十一章の旅の魔女と、母またはニケ | UNRESOLVED |
| WW-X-0346 | see the block | 北の大国 | UNRESOLVED |
| WW-X-0347 | see the block | 第十二章の地図の村 | UNRESOLVED |
| WW-X-0348 | see the block | 巨漢の故郷と、語り手の次の国 | UNRESOLVED |
| WW-X-0349 | see the block | 三人の王女 | LEXICAL_SIMILARITY |
| WW-X-0350 | see the block | めでたし | FORMAL_RHYME |
| WW-X-0351 | see the block | 国の感想を問われる | SITUATION_VARIATION |
| WW-X-0352 | WW-U-0301、WW-U-0314 | 初めの章と終わりの章 | SITUATION_VARIATION |
| WW-X-0601 | WW-U-0601、WW-U-0301 | WW-SUB-052 と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-0602 | WW-U-0601、WW-U-0301、WW-U-0304、WW-U-0306、WW-U-0308、WW-U-0311 | 名乗りの句と折り返しの型 | FORMAL_RHYME |
| WW-X-0603 | WW-U-0601、WW-U-0314 | 平原、草花、空の語の似寄り | LEXICAL_SIMILARITY |
| WW-X-0604 | WW-U-0602、WW-U-0307、WW-U-0314 | 第一章の語り手と第一巻のイレイナ | SAME_REFERENT_CONFIRMED |
| WW-X-0605 | WW-U-0602、WW-U-0301 | 〈魔法使いの国〉と〈魔法使いのための国〉 | SITUATION_VARIATION |
| WW-X-0606 | WW-U-0602、WW-U-0307、WW-U-0314 | 場違いな問いの混じる入国審査 | FORMAL_RHYME |
| WW-X-0607 | WW-U-0602、WW-U-0311 | 下に見る相手で憂さを晴らす理屈 | THEMATIC_ANALOGY |
| WW-X-0608 | WW-U-0602、WW-U-0306 | 軽い言葉が後に重く働く輪郭 | THEMATIC_ANALOGY |
| WW-X-0609 | WW-U-0603 | WW-SUB-057 と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-0610 | WW-U-0603、WW-U-0304 | 第一巻第四章の占い師の商売 | SITUATION_VARIATION |
| WW-X-0611 | WW-U-0603、WW-U-0307 | 争う二つの集団の前の魔女 | SITUATION_VARIATION |
| WW-X-0612 | WW-U-0603、WW-U-0301、WW-U-0304 | 伏せて後で明かす語り | FORMAL_RHYME |
| WW-X-0613 | WW-U-0603、WW-U-0311 | 敵意の向きで得る平和 | THEMATIC_ANALOGY |
| WW-X-0614 | WW-U-0604、WW-U-0309、WW-U-0312 | 第三章の語り手と WW-SUB-001 | SAME_REFERENT_CONFIRMED |
| WW-X-0615 | WW-U-0604、WW-U-0301、WW-U-0601 | 自賛、問い、答え、取り消しの名乗り | FORMAL_RHYME |
| WW-X-0616 | WW-U-0604、WW-U-0305、WW-U-0308、WW-U-0311 | 〈めでたしめでたし〉の結び | FORMAL_RHYME |
| WW-X-0617 | WW-U-0604、WW-U-0307 | 隣り合う二国と王の子の結婚 | SITUATION_VARIATION |
| WW-X-0618 | WW-U-0604、WW-U-0303、WW-U-0308 | 連れ去りをめぐる食い違う証言 | SITUATION_VARIATION |
| WW-X-0619 | WW-U-0604、WW-U-0308 | 後日の噂を〈とか、ないとか〉でぼかす結び | FORMAL_RHYME |
| WW-X-0620 | WW-U-0604、WW-U-0603 | 金貨十枚という額が前章と同じ | LEXICAL_SIMILARITY |
| WW-X-0621 | WW-U-0604、WW-U-0306 | 旅をやめた後への仮定の言及 | LEXICAL_SIMILARITY |
| WW-X-0622 | WW-U-0604、WW-U-0311、WW-U-0307 | パンへの弱さ | SITUATION_VARIATION |
| WW-X-0623 | WW-U-0605、WW-U-0604、WW-U-0312 | WW-SUB-068 と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-0624 | WW-U-0605、WW-U-0304 | 〈人は見かけによらない〉の言い回し | LEXICAL_SIMILARITY |
| WW-X-0625 | WW-U-0605、WW-U-0311 | 普通の国と、秘密への期待 | SITUATION_VARIATION |
| WW-X-0626 | WW-U-0606、WW-U-0313 | WW-SUB-071 と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-0627 | WW-U-0606、WW-U-0601、WW-U-0604 | 名乗りの句の三度目 | FORMAL_RHYME |
| WW-X-0628 | WW-U-0606、WW-U-0602 | 短い感想が相手の都合で受け取られる | SITUATION_VARIATION |
| WW-X-0629 | WW-U-0606、WW-U-0602 | 意図しないまま国に影響を与える | SITUATION_VARIATION |
| WW-X-0630 | WW-U-0606、WW-U-0605 | 奇抜な格好、普通の国という語の似寄り | LEXICAL_SIMILARITY |
| WW-X-0631 | WW-U-0606、WW-U-0311 | 見かけで人を量る国 | SITUATION_VARIATION |
| WW-X-0632 | WW-U-0606、WW-U-0603、WW-U-0604 | 金貨で態度が変わる | FORMAL_RHYME |
| WW-X-0633 | WW-U-0607、WW-U-0307 | 第六章の語り手と WW-SUB-001 | SAME_REFERENT_CONFIRMED |
| WW-X-0634 | WW-U-0607、WW-U-0302 | 返事のない妹に話し続ける兄と姉 | SITUATION_VARIATION |
| WW-X-0635 | WW-U-0607、WW-U-0605 | 括弧のない、相手に向けた語り | FORMAL_RHYME |
| WW-X-0636 | WW-U-0607、WW-U-0601 | 三人称で始めて〈私〉へ移る型 | FORMAL_RHYME |
| WW-X-0637 | WW-U-0607、WW-U-0312 | 旅についていくという申し出を断る | SITUATION_VARIATION |
| WW-X-0638 | WW-U-0607、WW-U-0301 | 教えること | SITUATION_VARIATION |
| WW-X-0639 | WW-U-0607、WW-U-0604、WW-U-0606 | 報酬の放棄。WW-X-0632 の、金で態度が変わる型への反例 | SITUATION_VARIATION |
| WW-X-0640 | WW-U-0607、WW-U-0313 | 〈逃げては駄目〉と、母の〈逃げること〉 | THEMATIC_ANALOGY |
| WW-X-0641 | WW-U-0607、WW-U-0604 | パンを好むこと。WW-X-0622 に続く | SITUATION_VARIATION |
| WW-X-0642 | WW-U-0607、WW-U-0304 | 銅貨一枚の値 | LEXICAL_SIMILARITY |
| WW-X-0643 | WW-U-0607、WW-U-0603 | 伏せて後で明かす語り。WW-X-0612 に続く | FORMAL_RHYME |
| WW-X-0644 | WW-U-0607 | 章の中で二度書かれる同じ出来事 | SAME_EVENT_RETOLD |
| WW-X-0645 | WW-U-0607、WW-U-0314 | 長く留まること。第一巻の〈長居はできません〉への反例 | SITUATION_VARIATION |
| WW-X-0646 | WW-U-0608、WW-U-0312 | WW-SUB-085 と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-0647 | WW-U-0608、WW-U-0603 | 先払いを求める | FORMAL_RHYME |
| WW-X-0648 | WW-U-0608、WW-U-0604 | ソリで人を引く | FORMAL_RHYME |
| WW-X-0649 | WW-U-0608、WW-U-0310、WW-U-0312 | 不在の人の手紙 | FORMAL_RHYME |
| WW-X-0650 | WW-U-0608、WW-U-0606、WW-U-0607 | 親が残したものを子が受け取る | THEMATIC_ANALOGY |
| WW-X-0651 | WW-U-0608、WW-U-0610、WW-U-0301、WW-U-0302、WW-U-0311、WW-U-0312 | 〈もはや〉の意味の〈よもや〉 | LEXICAL_SIMILARITY |
| WW-X-0652 | WW-U-0609、WW-U-0309 | 第八章の語り手と WW-SUB-001 | SAME_REFERENT_CONFIRMED |
| WW-X-0653 | WW-U-0609、WW-U-0301 | 第八章のサヤと WW-SUB-002 | SAME_REFERENT_CONFIRMED |
| WW-X-0654 | WW-U-0609、WW-U-0301 | 会いに行く、待つ、という言葉 | POSSIBLE_SAME_REFERENT |
| WW-X-0655 | WW-U-0609、WW-U-0301 | 分身としての贈り物 | SITUATION_VARIATION |
| WW-X-0656 | WW-U-0609、WW-U-0314 | 貰い物を避ける旅人の考え | FORMAL_RHYME |
| WW-X-0657 | WW-U-0609、WW-U-0312 | 代償を払う大きな術 | SITUATION_VARIATION |
| WW-X-0658 | WW-U-0609、WW-U-0311 | 不満な人を追い出して成る国 | SITUATION_VARIATION |
| WW-X-0659 | WW-U-0609、WW-U-0607 | 無報酬。WW-X-0632 への反例、WW-X-0639 に続く | SITUATION_VARIATION |
| WW-X-0660 | WW-U-0609、WW-U-0603 | 伏せて後で明かす語り。WW-X-0612、0643 に続く | FORMAL_RHYME |
| WW-X-0661 | WW-U-0609、WW-U-0602、WW-U-0311 | 〈ストレス発散〉 | LEXICAL_SIMILARITY |
| WW-X-0662 | WW-U-0610 | 第九章の語り手と WW-SUB-001 | SAME_REFERENT_CONFIRMED |
| WW-X-0663 | WW-U-0610、WW-U-0301 | 怪我を治した相手に頼まれる一件。語り手が自分で似ていると言う | SITUATION_VARIATION |
| WW-X-0664 | WW-U-0610、WW-U-0603、WW-U-0604 | 仲の悪い隣どうしと強すぎる武器 | SITUATION_VARIATION |
| WW-X-0665 | WW-U-0610、WW-U-0609 | 噓は鞘という前章の論 | THEMATIC_ANALOGY |
| WW-X-0666 | WW-U-0610、WW-U-0304、WW-U-0307、WW-U-0604、WW-U-0606 | 行く末を知らないと断る結び | FORMAL_RHYME |
| WW-X-0667 | WW-U-0610 | 〈先を急いでいる〉という断り。WW-X-0331 の型の続き | FORMAL_RHYME |
| WW-X-0668 | WW-U-0610、WW-U-0608、WW-U-0609 | 文書が噓や真相を運ぶ | FORMAL_RHYME |
| WW-X-0669 | WW-U-0610、WW-U-0609 | 伏せて後で明かす語り。WW-X-0612、0643、0660 に続く | FORMAL_RHYME |
| WW-X-0670 | WW-U-0610、WW-U-0603 | 金と旅人 | UNRESOLVED |
| WW-X-0671 | WW-U-0610、WW-U-0604 | 〈白々しい〉 | LEXICAL_SIMILARITY |
| WW-X-0672 | WW-U-0610、WW-U-0603 | 恩恵の敬語〈差し上げる〉 | FORMAL_RHYME |
| WW-X-0673 | WW-U-0610、WW-U-0604 | 建前を言い直す語り | FORMAL_RHYME |
| WW-X-0674 | WW-U-0610、WW-U-0608、WW-U-0301、WW-U-0312 | 〈もはや〉の意味の〈よもや〉。WW-X-0651 に続く | LEXICAL_SIMILARITY |
| WW-X-0675 | WW-U-0610、WW-U-0301 | 傷を治す魔法 | UNRESOLVED |
| WW-X-0676 | WW-U-0611、WW-U-0309 | 第十章の語り手と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-0677 | WW-U-0611、WW-U-0314 | 第十章のフランと WW-SUB-003 | SAME_REFERENT_CONFIRMED |
| WW-X-0678 | WW-U-0611、WW-U-0314 | 師との再会 | POSSIBLE_SAME_REFERENT |
| WW-X-0679 | WW-U-0611、WW-U-0313、WW-U-0314 | 〈ニケの冒険譚〉 | POSSIBLE_SAME_REFERENT |
| WW-X-0680 | WW-U-0611、WW-U-0301 | 書店で知人の名を見つけ、立ち読みを咎められて買う | SITUATION_VARIATION |
| WW-X-0681 | WW-U-0611、WW-U-0313、WW-U-0314 | 旅の話を聞かせてと頼む人 | SITUATION_VARIATION |
| WW-X-0682 | WW-U-0611、WW-U-0608 | 〈伝説〉の名と、入れ物の中の紙 | SITUATION_VARIATION |
| WW-X-0683 | WW-U-0611、WW-U-0610 | 他人の言葉を借りて、元の向きと違う所に使う | FORMAL_RHYME |
| WW-X-0684 | WW-U-0611、WW-U-0309 | フランの〈放浪者〉の名乗り | POSSIBLE_SAME_REFERENT |
| WW-X-0685 | WW-U-0611、WW-U-0604 | 〈て〉止めの突っ込み | LEXICAL_SIMILARITY |
| WW-X-0686 | WW-U-0611、WW-U-0608、WW-U-0610 | 知っていて正さない語り手 | SITUATION_VARIATION |
| WW-X-0687 | WW-U-0612、WW-U-0611 | 三冊の本 | POSSIBLE_SAME_REFERENT |
| WW-X-0688 | WW-U-0612、WW-U-0601、WW-U-0604、WW-U-0606 | 名乗りの問いと答え | FORMAL_RHYME |
| WW-X-0689 | WW-U-0612、WW-U-0603 | 石 | LEXICAL_SIMILARITY |
| WW-X-0690 | WW-U-0612、WW-U-0602、WW-U-0606 | 語り手のいた国が前後で変わる | SITUATION_VARIATION |
| WW-X-0691 | WW-U-0612、WW-U-0604、WW-U-0311 | 美しさの自賛 | FORMAL_RHYME |
| WW-X-0692 | WW-U-0612 | 長い滞在。WW-X-0645 に続く | SITUATION_VARIATION |
| WW-X-0693 | WW-U-0612、WW-U-0604、WW-U-0610 | 体裁のよい理由の後に本音を置く | FORMAL_RHYME |
| WW-X-0694 | WW-U-0612、WW-U-0609 | 〈友人〉と〈ただの知り合い〉 | LEXICAL_SIMILARITY |
| WW-X-0695 | WW-U-0612、WW-U-0610 | 〈どこかで見たやり取り〉 | LEXICAL_SIMILARITY |
| WW-X-0696 | WW-U-0612、WW-U-0608 | 諺で閉じる | FORMAL_RHYME |
| WW-X-0697 | WW-U-0612、WW-U-0605、WW-U-0606 | 魔女の装いを外す日 | SITUATION_VARIATION |
| WW-X-0698 | WW-U-0612、WW-U-0610、WW-U-0607 | 傍点の働き：第十一章と第六章 | FORMAL_RHYME |
| WW-X-0699 | WW-U-0612、WW-U-0605 | 新聞の見出しの変質者と、第四章の泥棒の格好 | UNRESOLVED |
| WW-X-0700 | WW-U-0612 | 第十一章の語り手と WW-SUB-001 | SAME_REFERENT_CONFIRMED |
| WW-X-0701 | WW-U-0613 | 第十二章の語り手と WW-SUB-001 | SAME_REFERENT_CONFIRMED |
| WW-X-0702 | WW-U-0613、WW-U-0604 | 〈めでたしめでたし〉。WW-X-0616 に続く | FORMAL_RHYME |
| WW-X-0703 | WW-U-0613、WW-U-0608、WW-U-0612 | 前半の言葉が最後に本人に返る閉じ方 | FORMAL_RHYME |
| WW-X-0704 | WW-U-0613、WW-U-0607、WW-U-0306 | 同じ国への再訪 | SITUATION_VARIATION |
| WW-X-0705 | WW-U-0613、WW-U-0609、WW-U-0611 | ふつうに話されない言葉の二重鉤括弧 | FORMAL_RHYME |
| WW-X-0706 | WW-U-0613、WW-U-0606、WW-U-0610 | 句読点のない早口で場を切り上げる | LEXICAL_SIMILARITY |
| WW-X-0707 | WW-U-0613、WW-U-0612、WW-U-0301 | 壊した物を魔法で戻す。ここでは使えない | SITUATION_VARIATION |
| WW-X-0708 | WW-U-0613、WW-U-0612 | 〈責任〉。前の章では他人に求め、ここでは自分に当てる | SITUATION_VARIATION |
| WW-X-0709 | WW-U-0613、WW-U-0604 | 過ぎた場面の挿絵を後の場面の途中に置く | FORMAL_RHYME |
| WW-X-0710 | WW-U-0613、WW-U-0612 | 狩る側が狩られる側に似る | THEMATIC_ANALOGY |
| WW-X-0711 | WW-U-0613、WW-U-0604 | 初めの枠を捨てるのが遅い | SITUATION_VARIATION |
| WW-X-0712 | WW-U-0613、WW-U-0608、WW-U-0610 | 書かれたものによる後出しの説明 | FORMAL_RHYME |
| WW-X-0713 | WW-U-0614、WW-U-0314 | 第十三章の語り手と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-0714 | WW-U-0614、WW-U-0601、WW-U-0604 | 名乗りの型 | FORMAL_RHYME |
| WW-X-0715 | WW-U-0614、WW-U-0310 | 大切な人の病のために故郷を出る | SITUATION_VARIATION |
| WW-X-0716 | WW-U-0614、WW-U-0607 | 死を告げる場合と告げない場合 | SITUATION_VARIATION |
| WW-X-0717 | WW-U-0614、WW-U-0610、WW-U-0603 | 対立する二者の間に立つ | SITUATION_VARIATION |
| WW-X-0718 | WW-U-0614 | 字面に誤りのない答えで知っていることを隠す。WW-X-0686 に続く | FORMAL_RHYME |
| WW-X-0719 | WW-U-0614、WW-U-0602 | 本当に言いたいことを相手の前で言わず、地の文に置く | FORMAL_RHYME |
| WW-X-0720 | WW-U-0614、WW-U-0610 | 〈申し分程度〉 | LEXICAL_SIMILARITY |
| WW-X-0721 | WW-U-0614、WW-U-0609 | 真実と噓 | THEMATIC_ANALOGY |
| WW-X-0722 | WW-U-0614、WW-U-0302 | 託された物を運ぶか返すか | SITUATION_VARIATION |
| WW-X-0723 | WW-U-0614、WW-U-0606、WW-U-0610 | 先の断定の強さ | SITUATION_VARIATION |
| WW-X-0724 | WW-U-0614、WW-U-0602、WW-U-0613、WW-U-0303 | 結果を見た後の自分への評価 | SITUATION_VARIATION |
| WW-X-0725 | WW-U-0615 | 第十四章の語り手と WW-SUB-001 | SAME_REFERENT_CONFIRMED |
| WW-X-0726 | WW-U-0615 | ルシエと、口調を作る村が送った工作員 | POSSIBLE_SAME_REFERENT |
| WW-X-0727 | WW-U-0615 | 黒い子猫とネコ神さま | UNRESOLVED |
| WW-X-0728 | WW-U-0615 | 印刷されない名の二つの評の文 | FORMAL_RHYME |
| WW-X-0729 | WW-U-0615、WW-U-0613 | 〈戻るという約束〉の国と第十二章の国 | POSSIBLE_SAME_REFERENT |
| WW-X-0730 | WW-U-0615、WW-U-0613 | 去った土地への再訪。ここで戻るのは国でなく村で、国の行方は話で知る | SITUATION_VARIATION |
| WW-X-0731 | WW-U-0615、WW-U-0302 | 訪れた人が帰らない場所と、免れる語り手 | SITUATION_VARIATION |
| WW-X-0732 | WW-U-0615、WW-U-0612 | 使命を忘れて魅入られる使者 | SITUATION_VARIATION |
| WW-X-0733 | WW-U-0615、WW-U-0613 | 死と再び生まれること | SITUATION_VARIATION |
| WW-X-0734 | WW-U-0615、WW-U-0614 | 疫病 | LEXICAL_SIMILARITY |
| WW-X-0735 | WW-U-0615、WW-U-0301、WW-U-0602 | 杖と手。杖は魔法で出せるが握る手が要る | SITUATION_VARIATION |
| WW-X-0736 | WW-U-0615、WW-U-0603 | 憎まれる役を共同体のために引き受け、理由を後で読み手に明かす | SITUATION_VARIATION |
| WW-X-0737 | WW-U-0615、WW-U-0609 | 噓 | THEMATIC_ANALOGY |
| WW-X-0738 | WW-U-0615、WW-U-0606、WW-U-0607 | 代名詞に付く傍点 | FORMAL_RHYME |
| WW-X-0739 | WW-U-0615、WW-U-0607 | 聞いた身の上話を三人称の要約に移し、ダッシュの台詞で戻る | FORMAL_RHYME |
| WW-X-0740 | WW-U-0615、WW-U-0610、WW-U-0614 | 時間の移動の宣言 | FORMAL_RHYME |
| WW-X-0741 | WW-U-0615 | 二重鉤括弧で引かれる規則 | FORMAL_RHYME |
| WW-X-0742 | WW-U-0615、WW-U-0603、WW-U-0610 | 行いや沈黙を〈差し上げる〉で書く | LEXICAL_SIMILARITY |
| WW-X-0743 | WW-U-0615、WW-U-0604 | パンの香りに引かれる | SITUATION_VARIATION |
| WW-X-0744 | WW-U-0615、WW-U-0614、WW-U-0613 | 結果の後の自分への評価。ここでは逃げ遅れだけを振り返り、欺いたことに評価がない | SITUATION_VARIATION |
| WW-X-0745 | WW-U-0616、WW-U-0601 | エピローグの語り手とプロローグの語り手 | SAME_REFERENT_CONFIRMED |
| WW-X-0746 | WW-U-0616、WW-U-0314 | エピローグの語り手と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-0747 | WW-U-0616、WW-U-0601 | エピローグの樹は、プロローグの樹 | SAME_REFERENT_CONFIRMED |
| WW-X-0748 | WW-U-0616、WW-U-0314、WW-U-0601 | 巻の最後の一行〈私なのでした〉 | FORMAL_RHYME |
| WW-X-0749 | WW-U-0616、WW-U-0612 | 問いの〈それは誰か〉 | LEXICAL_SIMILARITY |
| WW-X-0750 | WW-U-0616、WW-U-0615 | 〈ありふれ〉て〈けれど〉良いという評価の運び | FORMAL_RHYME |
| WW-X-0751 | WW-U-0616、WW-U-0614 | 〈誰にでもなく〉呟く | LEXICAL_SIMILARITY |
| WW-X-0752 | WW-U-0616、WW-U-0609 | 自分の感情を〈旅人〉の役割の言葉で言う | FORMAL_RHYME |
| WW-X-0753 | WW-U-0616、WW-U-0613、WW-U-0615、WW-U-0306 | この巻の戻り。ここは偶然。第一巻の〈もう二度と訪れることはない〉と対照 | SITUATION_VARIATION |
| WW-X-0754 | WW-U-0616、WW-U-0601、WW-U-0615 | プロローグとエピローグの帯は同じ作り。番号付きの章とは違う | FORMAL_RHYME |
| WW-X-0755 | WW-U-0616、WW-U-0601 | 〈ものですから〉 | LEXICAL_SIMILARITY |
| WW-X-0756 | WW-U-0616、WW-U-0611 | 人に見られない所で〈口元を緩める〉 | LEXICAL_SIMILARITY |
| WW-X-0757 | WW-U-0616、WW-U-0615、WW-U-0614 | 行き先を決めずに発つ | SITUATION_VARIATION |
| WW-X-0758 | WW-U-0601、WW-U-0302 | プロローグの〈心を奪われる〉と第一巻第二章の花畑 | UNRESOLVED |
| WW-X-0759 | WW-U-0602 | 語り手が昔読んだ本と、第一巻のニケの本 | UNRESOLVED |
| WW-X-0760 | WW-U-0603、WW-U-0311 | 語り手に石が当たらないことと第一巻第十一章の例 | UNRESOLVED |
| WW-X-0761 | WW-U-0606、WW-U-0602 | 〈様子のおかしい国〉の一言が第一章とほぼ同じ文句 | FORMAL_RHYME |
| WW-X-0762 | WW-U-0613、WW-U-0314 | 第一巻の結びの〈国自体が滅んでいるかも〉と第十二章の滅んだ国 | LEXICAL_SIMILARITY |
| WW-X-0763 | WW-U-0613、WW-U-0302 | 看板を返す行いと第一巻第二章の花束 | SITUATION_VARIATION |
| WW-X-0764 | WW-U-0314、WW-U-0602 | 第一巻の結びの〈魔法使いだらけの国〉と第一章の国 | UNRESOLVED |
| WW-X-0765 | WW-U-0614、WW-U-0312 | 第十三章の滅んだ村と第一巻第十二章の滅んだ国 | UNRESOLVED |
| WW-X-0766 | WW-U-0615 | 第十四章の〈馬鹿な人〉を第一巻の誰かとする読み | UNRESOLVED |
| WW-X-0767 | WW-U-0616、WW-U-0601 | エピローグの語り手の言う雨宿りは、プロローグの雨宿りと同じ出来事 | SAME_EVENT_RETOLD |
| WW-X-0901 | WW-U-0901 | WW-SUB-142 と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-0902 | WW-U-0901、WW-U-0902、WW-U-0903、WW-U-0904、WW-U-0906、WW-U-0909、WW-U-0911、WW-U-0912、WW-U-0913、WW-U-0914、WW-U-0301、WW-U-0601、WW-U-0614 | 名乗りの句（外からの描写、だれかという問い、〈そう、私です。〉） | FORMAL_RHYME |
| WW-X-0903 | WW-U-0901、WW-U-0304 | 偽の占い師の商売 | SITUATION_VARIATION |
| WW-X-0904 | WW-U-0902 | WW-SUB-144 と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-0905 | WW-U-0901、WW-U-0902 | WW-SUB-144 と WW-SUB-142 の縁（第一章と第二章の語り手） | POSSIBLE_SAME_REFERENT |
| WW-X-0906 | WW-U-0901、WW-U-0902 | 〈サービス〉の語の重なり（第一章の偽の水、第二章の悪魔） | LEXICAL_SIMILARITY |
| WW-X-0907 | WW-U-0902、WW-U-0312 | 一人残った女性が死者のそばにいて国を出ることを口にする | SITUATION_VARIATION |
| WW-X-0908 | WW-U-0903、WW-U-0309 | WW-SUB-150 と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-0909 | WW-U-0901、WW-U-0903 | 遠くの席の店員（WW-SUB-152）と第一章の女性（WW-SUB-143）、カフェの国と第一章の国 | POSSIBLE_SAME_REFERENT |
| WW-X-0910 | WW-U-0901、WW-U-0903 | 〈神様〉の語（第一章の客の決まり文句、第三章の記事） | LEXICAL_SIMILARITY |
| WW-X-0911 | WW-U-0901、WW-U-0903 | 新聞が人の言葉を当人や助言者の思いとずれた形で世に出す（第一章のインタビュー、第三章の改変記事） | THEMATIC_ANALOGY |
| WW-X-0912 | WW-U-0903、WW-U-0301 | 記事の自賛の〈麗しい〉と第一巻第一章の語り手の自賛（WW-U-0301） | UNRESOLVED |
| WW-X-0913 | WW-U-0901、WW-U-0903 | WW-SUB-150 と WW-SUB-142 の縁（第三章と第一章の語り手） | POSSIBLE_SAME_REFERENT |
| WW-X-0914 | WW-U-0904、WW-U-0914 | WW-SUB-154 と WW-SUB-001 | SAME_REFERENT_CONFIRMED |
| WW-X-0915 | WW-U-0903、WW-U-0904 | 語り手の名や像が、本人の意図と違う形で流通する（第三章の改変記事、第四章のラベル） | SITUATION_VARIATION |
| WW-X-0916 | WW-U-0904、WW-U-0912、WW-U-0602、WW-U-0606 | 旅人の通過が土地に意図しない長い影響を残す（第四章の祭りとラベル、第二巻の WW-X-0629 の WW-U-0606 と WW-U-0602） | SITUATION_VARIATION |
| WW-X-0917 | WW-U-0901、WW-U-0904 | 正直さの解放（第一章の助言と結び、第四章の〈互いに正直になれる日〉） | THEMATIC_ANALOGY |
| WW-X-0918 | WW-U-0901、WW-U-0904 | 離れるための策が関与を招く（第一章の追い払うための高値、第四章の会話を終わらせるための返事） | SITUATION_VARIATION |
| WW-X-0919 | WW-U-0904、WW-U-0908、WW-U-0911、WW-U-0604 | 〈十年〉の語（第四章の収穫祭、目次の第八章の題、第二巻の戦争終結十周年） | FORMAL_RHYME |
| WW-X-0920 | WW-U-0902、WW-U-0904 | 〈痕跡〉のルビ（第二章の〈きずあと〉、第四章の〈こんせき〉） | LEXICAL_SIMILARITY |
| WW-X-0921 | WW-U-0902、WW-U-0904 | 転換句〈はてさて（、）ところで〉（第二章、第四章） | LEXICAL_SIMILARITY |
| WW-X-0922 | WW-U-0905、WW-U-0914 | WW-SUB-161 と WW-SUB-001 | SAME_REFERENT_CONFIRMED |
| WW-X-0923 | WW-U-0905、WW-U-0309 | 両親の依頼による厳しい教育の語り直し（WW-U-0905 と WW-U-0309） | POSSIBLE_SAME_REFERENT |
| WW-X-0924 | WW-U-0903、WW-U-0905 | 感嘆調の名乗りの型（第三章の記事、第五章の冒頭） | FORMAL_RHYME |
| WW-X-0925 | WW-U-0905、WW-U-0309、WW-U-0314 | 蝶々を追うフラン（第一巻の出会い、別れの場所、再会の会話、第五章の修行の日常） | SITUATION_VARIATION |
| WW-X-0926 | WW-U-0905、WW-U-0304 | 〈噓つきというものは〉の句（第一巻第四章の語り手の台詞、第五章の地の文） | LEXICAL_SIMILARITY |
| WW-X-0927 | WW-U-0904、WW-U-0905 | 相槌〈へへえ〉（第四章の語り手、第五章の語り手とフラン） | LEXICAL_SIMILARITY |
| WW-X-0928 | WW-U-0906、WW-U-0914 | WW-SUB-164 と WW-SUB-001 | SAME_REFERENT_CONFIRMED |
| WW-X-0929 | WW-U-0906、WW-U-0607 | 新米に教える語り手（第一巻第一章のサヤ、第二巻第六章、第三巻第六章のサビーネ） | SITUATION_VARIATION |
| WW-X-0930 | WW-U-0906、WW-U-0609、WW-U-0301 | 若い旅人との別れと時を隔てた再会、名の前に過去の出会いで人を指す書き方（第一巻第一章と第二巻第八章のサヤ、第六章のサビーネ） | SITUATION_VARIATION |
| WW-X-0931 | WW-U-0903、WW-U-0904、WW-U-0906 | 表向きの評判と実際の差（第三章の記事を改変する国、第四章の産地の偽装、第六章の訳アリの材料） | THEMATIC_ANALOGY |
| WW-X-0932 | WW-U-0902、WW-U-0906、WW-U-0912 | 〈適度が一番〉と〈普通が一番〉（第二章の語り手の結び、第六章のサビーネの結論） | THEMATIC_ANALOGY |
| WW-X-0933 | WW-U-0902、WW-U-0906 | 自分の旅や物語を〈淡々〉と言う（第二章の結び、第六章の結部） | LEXICAL_SIMILARITY |
| WW-X-0934 | WW-U-0901、WW-U-0904、WW-U-0906、WW-U-0908、WW-U-0909、WW-U-0910、WW-U-0911、WW-U-0912、WW-U-0913 | 冷たい行いを恩恵の形で言う〈差し上げる〉（第三巻） | LEXICAL_SIMILARITY |
| WW-X-0935 | WW-U-0904、WW-U-0906 | 〈簡潔明瞭に申し上げ〉の句（第四章、第六章） | LEXICAL_SIMILARITY |
| WW-X-0936 | WW-U-0904、WW-U-0906 | 倒置の名乗りの構文（第四章の語り手、第六章のサビーネ） | LEXICAL_SIMILARITY |
| WW-X-0937 | WW-U-0904、WW-U-0906 | 他人の発話の中の手がかりに傍点を付けて推論の根拠にする（第四章、第六章） | FORMAL_RHYME |
| WW-X-0938 | WW-U-0904、WW-U-0906 | 章の中で時を大きく隔てる構造（第四章の十年後の枠、第六章の一年後の結部） | FORMAL_RHYME |
| WW-X-0939 | WW-U-0905、WW-U-0906 | 語り手が自分の噓を地の文で読み手に明かす、あるいは自分を噓をつく者と言う（第五章、第六章） | SITUATION_VARIATION |
| WW-X-0940 | WW-U-0902、WW-U-0906、WW-U-0914 | 同じ短い句が章の中で枠を作る（第二章の〈相変わらずに。〉、第六章の〈普通ですね〉） | FORMAL_RHYME |
| WW-X-0941 | WW-U-0904、WW-U-0906 | お嬢様言葉の役割語が剝がれる人物と保たれる人物（第四章のローズマリー WW-SUB-157、第六章のサビーネ WW-SUB-165） | THEMATIC_ANALOGY |
| WW-X-0942 | WW-U-0905、WW-U-0907、WW-U-0914 | WW-SUB-171 と WW-SUB-161 | POSSIBLE_SAME_REFERENT |
| WW-X-0943 | WW-U-0907、WW-U-0914 | WW-SUB-171 と WW-SUB-001 | SAME_REFERENT_CONFIRMED |
| WW-X-0944 | WW-U-0907、WW-U-0301、WW-U-0313、WW-U-0314 | WW-SUB-172 と WW-SUB-026（イレイナの母） | POSSIBLE_SAME_REFERENT |
| WW-X-0945 | WW-U-0907、WW-U-0309 | フランが師に経過を報告する関係と、第一巻のフランの〈どうしても会いたい人〉（WW-X-0313 の延長） | POSSIBLE_SAME_REFERENT |
| WW-X-0946 | WW-U-0905、WW-U-0907 | WW-SUB-176 と WW-SUB-162 の縁（受け手の喋る瓶と第五章の小瓶） | POSSIBLE_SAME_REFERENT |
| WW-X-0947 | WW-U-0907 | 語り手の同じ台詞を手紙と内側で二度示す（同じ単位の中） | SAME_EVENT_RETOLD |
| WW-X-0948 | WW-U-0904、WW-U-0907、WW-U-0909、WW-U-0912、WW-U-0913、WW-U-0914 | 黒丸はイレイナの語りでない区間を記す（第三巻） | FORMAL_RHYME |
| WW-X-0949 | WW-U-0904、WW-U-0907 | 枠の語り手が語ったはずの中身を当事者の一人称が語る差し替え（第四章の老人の語り、第七章のフランの報告） | FORMAL_RHYME |
| WW-X-0950 | WW-U-0905、WW-U-0907、WW-U-0912 | 師弟の三代が似る（第五章の〈似た者同士〉、第七章の〈先生そっくり〉） | FORMAL_RHYME |
| WW-X-0951 | WW-U-0907、WW-U-0309、WW-U-0313 | 調子に乗る弟子が痛い目を見る（第一巻第九章の両親の依頼、第七章の放置の自業自得） | SITUATION_VARIATION |
| WW-X-0952 | WW-U-0907、WW-U-0309 | フランと語り手の親の師弟関係を第一巻は伏せ、第三巻で明かす（WW-X-0336 の範囲の、巻をまたぐ例） | SITUATION_VARIATION |
| WW-X-0953 | WW-U-0908、WW-U-0914 | WW-SUB-177 と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-0954 | WW-U-0908 | WW-SUB-179 と WW-SUB-180 の縁（ベンチの生き物はノールドの妻か） | POSSIBLE_SAME_REFERENT |
| WW-X-0955 | WW-U-0908 | WW-SUB-179 と WW-SUB-185 の縁（ベンチの生き物は呪われた魔女の一人か） | POSSIBLE_SAME_REFERENT |
| WW-X-0956 | WW-U-0904、WW-U-0908 | 〈今年で十年目〉の韻（第四章の枠、第八章の章題と最後の台詞） | FORMAL_RHYME |
| WW-X-0957 | WW-U-0904、WW-U-0908、WW-U-0913 | ローブを脱いで魔女と見られにくい格好と、魔女の名乗りの強調（第四章の〈本物の魔女〉、第二巻の WW-X-0697） | SITUATION_VARIATION |
| WW-X-0958 | WW-U-0901、WW-U-0904、WW-U-0908 | 〈まあ、〜けど〉で感情を引っ込める地の文の型（第一章、第四章、第八章） | FORMAL_RHYME |
| WW-X-0959 | WW-U-0905、WW-U-0907、WW-U-0908 | 人が物に近いものになる呪いと、第五章、第七章の物が話し人になる筋 | THEMATIC_ANALOGY |
| WW-X-0960 | WW-U-0909、WW-U-0914 | WW-SUB-187 と WW-SUB-001 | SAME_REFERENT_CONFIRMED |
| WW-X-0961 | WW-U-0907、WW-U-0909 | WW-SUB-187 と WW-SUB-171（第七章の内側の語り手） | POSSIBLE_SAME_REFERENT |
| WW-X-0962 | WW-U-0905、WW-U-0907、WW-U-0909 | 第九章でほうきにかけた魔法と第七章の〈物を人に変える魔法〉 | SAME_REFERENT_CONFIRMED |
| WW-X-0963 | WW-U-0909、WW-U-0615 | 猫の国の回想と第二巻第十四章（WW-U-0615） | POSSIBLE_SAME_REFERENT |
| WW-X-0964 | WW-U-0909、WW-U-0914、WW-U-0613 | ほうきのグールの苦情と第二巻第十二章（WW-U-0613） | POSSIBLE_SAME_REFERENT |
| WW-X-0965 | WW-U-0904、WW-U-0907、WW-U-0909、WW-U-0912、WW-U-0914 | 同じ文言による語りの水準の接合（第四章のラベル、第七章の台詞、第九章の〈助けてください〉） | FORMAL_RHYME |
| WW-X-0966 | WW-U-0907、WW-U-0909 | 手紙で始まる〈物々語〉（第七章の往復書簡、第九章の見出しのない手紙） | FORMAL_RHYME |
| WW-X-0967 | WW-U-0905、WW-U-0907、WW-U-0909 | 〈似る〉の言（第五章の師弟、第七章の師とその師、第九章の持ち主とほうき） | FORMAL_RHYME |
| WW-X-0968 | WW-U-0907、WW-U-0909 | 持ち主の魔法で人になった持ち物（第七章の杖、第九章のほうき） | SITUATION_VARIATION |
| WW-X-0969 | WW-U-0908、WW-U-0909 | 雨を嫌う言（第八章の語り手、第九章の語り手） | SITUATION_VARIATION |
| WW-X-0970 | WW-U-0910、WW-U-0914 | WW-SUB-195 と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-0971 | WW-U-0901、WW-U-0906、WW-U-0909、WW-U-0910、WW-U-0911、WW-U-0304 | 語り手が自分の知識や魔女の肩書を使い、事実と違う形で金を得る（第一章の偽の占い、第一巻第四章の旅の占い師と〈半額〉の看板、第六章の果物のちらつかせ、第十章の分け前と退治の申し出） | SITUATION_VARIATION |
| WW-X-0972 | WW-U-0904、WW-U-0908、WW-U-0910、WW-U-0913 | 魔女の肩書の使い分け（第四章の〈本物の魔女〉、第八章の名乗り、第十章の〈大変便利〉） | SITUATION_VARIATION |
| WW-X-0973 | WW-U-0906、WW-U-0910 | 〈あくどい〉：第六章でサビーネに〈あくどいやり口〉の輩を教えた語り手と、第十章で〈少々あくどい笑み〉を浮かべる語り手 | LEXICAL_SIMILARITY |
| WW-X-0974 | WW-U-0903、WW-U-0909、WW-U-0910 | 読み手への呼びかけ（第三章の記事の文体、第九章の手紙の〈あなた〉、第十章の〈想像してみてください〉〈とお思いでしょうが〉） | FORMAL_RHYME |
| WW-X-0975 | WW-U-0905、WW-U-0906、WW-U-0909、WW-U-0910、WW-U-0914 | 計略の伏せと後出し（第五章の罠、第六章の〈そう、私です。〉、第九章のほうきに託す計画、第十章の伏せた指示と最後の申し出） | FORMAL_RHYME |
| WW-X-0976 | WW-U-0911、WW-U-0914 | WW-SUB-201 と WW-SUB-001 | SAME_REFERENT_CONFIRMED |
| WW-X-0977 | WW-U-0911、WW-U-0312、WW-U-0609 | 自分を犠牲にして魔力を得る（第一巻第十二章の記憶の代償、第二巻第八章の声の犠牲、第三巻第十一章の規則の言とエステルの記憶） | SITUATION_VARIATION |
| WW-X-0978 | WW-U-0911、WW-U-0313 | 〈ただの旅人で、魔女で〉と第一巻第十三章の母の約束〈魔女だろうと何だろうと、あなたは旅人なの〉 | THEMATIC_ANALOGY |
| WW-X-0979 | WW-U-0909、WW-U-0911 | 〈私は（、）怖かったのです。〉（第九章の結び、第十一章の結び） | FORMAL_RHYME |
| WW-X-0980 | WW-U-0911 | 作中の物語を締める〈めでたしめでたし〉（台帳の WW-X-0350、WW-X-0616、WW-X-0702） | FORMAL_RHYME |
| WW-X-0981 | WW-U-0909、WW-U-0911、WW-U-0913 | 対になる二人を線で分けた画面に並べる挿絵（第九章は縦の線、第十一章は斜めの線） | FORMAL_RHYME |
| WW-X-0982 | WW-U-0911 | WW-SUB-203（Ａのセレナ）と WW-SUB-204（Ｂの少女） | POSSIBLE_SAME_REFERENT |
| WW-X-0983 | WW-U-0912、WW-U-0313 | WW-SUB-211 と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-0984 | WW-U-0912 | WW-SUB-212（第一の区間の旅の魔女）と台帳の WW-SUB-045（ニケ、主人公または作者の筆名） | POSSIBLE_SAME_REFERENT |
| WW-X-0985 | WW-U-0912 | WW-SUB-212 と WW-SUB-213（師匠） | POSSIBLE_SAME_REFERENT |
| WW-X-0986 | WW-U-0907、WW-U-0912 | WW-SUB-213 と WW-SUB-172（第七章の手紙の受け手、フランの先生、イレイナの親） | POSSIBLE_SAME_REFERENT |
| WW-X-0987 | WW-U-0912、WW-U-0914、WW-U-0301 | サヤの〈数年前のどこかの国のどこかの宿屋〉で見た字と、第一巻第一章で語り手が宿の受付のサヤの前で宿泊用紙に記入した場面 | POSSIBLE_SAME_REFERENT |
| WW-X-0988 | WW-U-0912、WW-U-0609 | サヤと語り手の再会の約束（第二巻第八章）と、第十二章で同じ国を数週間の差で訪れて会わないこと | SITUATION_VARIATION |
| WW-X-0989 | WW-U-0912、WW-U-0914、WW-U-0307、WW-U-0604 | 分かれて張り合う共同体（第一巻の米派とパン派の国、第二巻第三章の二つの都、第三巻第十二章の壁の国） | SITUATION_VARIATION |
| WW-X-0990 | WW-U-0913、WW-U-0914 | WW-SUB-219 と WW-SUB-001 | SAME_REFERENT_CONFIRMED |
| WW-X-0991 | WW-U-0913、WW-U-0914、WW-U-0609 | シーラの言う〈同じ三角帽子〉〈同じネックレス〉と、第二巻第八章でイレイナがサヤに譲った帽子、サヤが二つ買って片方をイレイナに押しつけたネックレス | POSSIBLE_SAME_REFERENT |
| WW-X-0992 | WW-U-0913、WW-U-0301、WW-U-0609 | シーラと、第二巻でサヤが〈灰に近い感じの言葉〉を選んでもらった〈先生〉 | POSSIBLE_SAME_REFERENT |
| WW-X-0993 | WW-U-0905、WW-U-0912、WW-U-0913、WW-U-0309 | 〈星屑〉と〈夜闇〉の交差：フランは〈星屑の魔女〉で髪は〈夜闇のように〉黒い、シーラは〈夜闇の魔女〉で髪は〈星屑のように〉光る金 | FORMAL_RHYME |
| WW-X-0994 | WW-U-0912、WW-U-0913、WW-U-0609 | 胸の冗談：第二巻第八章、第十二章、第十三章で他者がイレイナの胸を揶揄する | FORMAL_RHYME |
| WW-X-0995 | WW-U-0911、WW-U-0913 | 他者の苦痛を〈愉しい〉と言う加害者：第十一章のセレナと第十三章の人形店の店主 | THEMATIC_ANALOGY |
| WW-X-0996 | WW-U-0907、WW-U-0912、WW-U-0913 | イレイナの知らない区間で、イレイナを思う他者の行為が語られる（第七章の手紙、第十二章の第三の区間、第十三章の最後の区間） | FORMAL_RHYME |
| WW-X-0997 | WW-U-0914 | WW-SUB-227 と WW-SUB-001 | SAME_REFERENT_CONFIRMED |
| WW-X-0998 | WW-U-0911、WW-U-0914 | WW-SUB-228（短髪の私）と WW-SUB-201（第十一章の語り手） | POSSIBLE_SAME_REFERENT |
| WW-X-0999 | WW-U-0913、WW-U-0914 | WW-SUB-227 と WW-SUB-219（第十三章の語り手） | POSSIBLE_SAME_REFERENT |
| WW-X-1000 | WW-U-0911、WW-U-0914 | WW-SUB-201（第十一章の語り手）と WW-SUB-219（第十三章の語り手）、WW-SUB-227 | UNRESOLVED |
| WW-X-1001 | WW-U-0902、WW-U-0914 | 第十四章の語り手が思い出す〈国民すべてが夢の中に落ち〉一人の少女だけが残された国と、第二章の出来事 | POSSIBLE_SAME_REFERENT |
| WW-X-1002 | WW-U-0902、WW-U-0914 | WW-SUB-227 と WW-SUB-144（第二章の語り手） | POSSIBLE_SAME_REFERENT |
| WW-X-1003 | WW-U-0902、WW-U-0914 | WW-SUB-229（小悪魔な私）と WW-SUB-147（第二章の夢の悪魔） | POSSIBLE_SAME_REFERENT |
| WW-X-1004 | WW-U-0912、WW-U-0914、WW-U-0611 | 作中の本の系譜：〈ニケの冒険譚〉（第十二章、第一巻）、第二巻の〈フランの冒険譚〉、第十四章の〈魔女の旅々〉（書名と同じ字） | FORMAL_RHYME |
| WW-X-1005 | WW-U-0911、WW-U-0914 | 〈ありがとう〉〈どういたしまして〉の組：第十一章のエステルと語り手、第十四章の短髪の私と語り手（〈イレイナさん〉） | FORMAL_RHYME |
| WW-X-1006 | WW-U-0912、WW-U-0914 | 恋する乙女の私の〈サヤさん〉四回と、第十二章のサヤの〈イレイナさん〉の連呼 | SITUATION_VARIATION |
| WW-X-1007 | WW-U-0914、WW-U-0304、WW-U-0312、WW-U-0609、WW-U-0613 | 第十四章の既刊への言及の束（滅んだ国の王女の王宮とミラロゼ、黒髪の少女に魔法を教えた国、物価を上げる国の占い師、正直者の国とサヤの再会、死者の楽園とグールの私） | POSSIBLE_SAME_REFERENT |
| WW-X-1008 | WW-U-0914 | WW-SUB-228（第十四章の短髪の私）と WW-SUB-001 の縁、名の段 | SAME_REFERENT_CONFIRMED |
| WW-X-1201 | WW-U-1201 | WW-SUB-234 と WW-SUB-001 の縁 | SAME_REFERENT_CONFIRMED |
| WW-X-1202 | WW-U-1201、WW-U-1207、WW-U-1210 | WW-SUB-234 と第七章〜第十章の語り手の縁 | SAME_REFERENT_CONFIRMED |
| WW-X-1203 | WW-U-1202 | WW-SUB-236 と WW-SUB-001 の縁 | SAME_REFERENT_CONFIRMED |
| WW-X-1204 | WW-U-1202、WW-U-0301 | 一年後の国（屋根が連なり、魔法使いだけが許される）と第一巻第一章の国 | POSSIBLE_SAME_REFERENT |
| WW-X-1205 | WW-U-1202 | サヤの話す〈イレイナさん〉と WW-SUB-236 の縁 | POSSIBLE_SAME_REFERENT |
| WW-X-1206 | WW-U-1202 | WW-SUB-241 と既刊の灰色の髪の魔女たちの縁 | UNRESOLVED |
| WW-X-1207 | WW-U-1203 | WW-SUB-242 と WW-SUB-001 の縁 | SAME_REFERENT_CONFIRMED |
| WW-X-1208 | WW-U-1203、WW-U-0301 | 第三章の教える日々と、第一巻第一章でサヤを教えた滞在の縁 | POSSIBLE_SAME_REFERENT |
| WW-X-1209 | WW-U-1203、WW-U-1207 | 第三章の語り手のきのこ嫌いと、第七章の語り手の答え〈きのこ類全般〉の一致 | LEXICAL_SIMILARITY |
| WW-X-1210 | WW-U-1204 | WW-SUB-244 と WW-SUB-001 の縁 | SAME_REFERENT_CONFIRMED |
| WW-X-1211 | WW-U-1204、WW-U-1208 | WW-SUB-244 と第八章の語り手の縁 | POSSIBLE_SAME_REFERENT |
| WW-X-1212 | WW-U-1205 | WW-SUB-253 と WW-SUB-001 の縁 | POSSIBLE_SAME_REFERENT |
| WW-X-1213 | WW-U-1205 | WW-SUB-256 と WW-SUB-257 の縁 | POSSIBLE_SAME_REFERENT |
| WW-X-1214 | WW-U-1206 | WW-SUB-258 と WW-SUB-001 の縁 | SAME_REFERENT_CONFIRMED |
| WW-X-1215 | WW-U-1206、WW-U-1207 | WW-SUB-258 と第七章の語り手の縁 | SAME_REFERENT_CONFIRMED |
| WW-X-1216 | WW-U-1207 | WW-SUB-265 と WW-SUB-001 の縁 | SAME_REFERENT_CONFIRMED |
| WW-X-1217 | WW-U-1207、WW-U-1208、WW-U-1209、WW-U-1210 | WW-SUB-265 と第八章〜第十章の語り手の縁 | SAME_REFERENT_CONFIRMED |
| WW-X-1218 | WW-U-1207 | 第七章でアムネシア（WW-SUB-235）に付いた名と魔女名〈灰の魔女、イレイナ〉 | UNRESOLVED |
| WW-X-1219 | WW-U-1208 | WW-SUB-272 と WW-SUB-001 の縁 | SAME_REFERENT_CONFIRMED |
| WW-X-1220 | WW-U-1209 | WW-SUB-277 と WW-SUB-001 の縁 | SAME_REFERENT_CONFIRMED |
| WW-X-1221 | WW-U-1209、WW-U-1210、WW-U-0909 | WW-SUB-278 と第三巻第九章の語り手のほうき（〈わたくし〉、桃色の髪、持ち主にそっくり）の縁 | POSSIBLE_SAME_REFERENT |
| WW-X-1222 | WW-U-1209、WW-U-0907 | 物を人の姿に変える魔法と、第三巻第七章の同じ魔法の縁 | POSSIBLE_SAME_REFERENT |
| WW-X-1223 | WW-U-1210 | WW-SUB-282 と WW-SUB-001 の縁 | SAME_REFERENT_CONFIRMED |
| WW-X-1224 | WW-U-1209、WW-U-1210 | WW-SUB-277 と WW-SUB-282 の縁 | SAME_REFERENT_CONFIRMED |
| WW-X-1225 | WW-U-1210、WW-U-1209 | 直訴状の差出人（WW-SUB-292）と WW-SUB-279 の同一性 | POSSIBLE_SAME_REFERENT |
| WW-X-1226 | WW-U-1210、WW-U-0911、WW-U-0312、WW-U-0609 | エリミアの魔女の血と若さの研究と、受理済みの WW-X-0977（魔力のための自己の犠牲） | THEMATIC_ANALOGY |

*Division into parts, 2026-12-23 (WW-TX-0005).* With the V05 edges this file would have passed 768 KiB, so the register is divided as WW-GR-0004 (4) of the [boundary register](READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md#gate-decisions) requires. Nothing already recorded was moved then: the full blocks WW-X-0301 to WW-X-1226 stayed above until the second division. The full blocks from WW-X-1501 on are in [part 2 of this atlas](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md), which carries `part_of` and the authority of the whole. The table below is the index of part 2; it carries identifiers, units, a label and the relation type, and the blocks govern.

| ID | Units | Label | Relation type (block in [part 2](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md)) |
|---|---|---|---|
| WW-X-1501 | WW-U-1501 | 第一章の語り手（WW-SUB-293）と WW-SUB-001、名の段 | SAME_REFERENT_CONFIRMED |
| WW-X-1502 | WW-U-1501、WW-U-1210 | 第一章の語り手（WW-SUB-293）と第四巻第十章の語り手（WW-SUB-282）、旅路の段 | POSSIBLE_SAME_REFERENT |
| WW-X-1503 | WW-U-1501、WW-U-1210 | 第一章冒頭の別れの話と、第四巻第十章の別れ | UNRESOLVED（SAME_EVENT_RETOLD の候補） |
| WW-X-1504 | WW-U-1501 | 聞き手の目録の各項と既刊の章 | POSSIBLE_SAME_REFERENT |
| WW-X-1505 | WW-U-1501、WW-U-1508 | 第一章の聞き手（WW-SUB-294）と第八章のアネモネ（WW-SUB-328） | SAME_REFERENT_CONFIRMED |
| WW-X-1506 | WW-U-1502 | 第二章の語り手（WW-SUB-295）と WW-SUB-001、名の段 | SAME_REFERENT_CONFIRMED |
| WW-X-1507 | WW-U-1502、WW-U-0609 | 語り手の想起する、書いて話す人と、第二巻第八章のエイヘミア（WW-SUB-089） | POSSIBLE_SAME_REFERENT |
| WW-X-1508 | WW-U-1502、WW-U-0615 | 猫を避けるという申告と、第二巻第十四章の猫を拒む体質 | LEXICAL_SIMILARITY |
| WW-X-1509 | WW-U-1503 | 第三章の語り手（WW-SUB-302）と WW-SUB-001、名の段 | SAME_REFERENT_CONFIRMED |
| WW-X-1510 | WW-U-1502、WW-U-1503 | 第二章の語り手（WW-SUB-295）と第三章の語り手（WW-SUB-302）、旅路の段 | SAME_REFERENT_CONFIRMED |
| WW-X-1511 | WW-U-1502、WW-U-1503 | 二通の恋文の書き手（WW-SUB-299）と王女プルメリア（WW-SUB-301） | SAME_REFERENT_CONFIRMED（二通目の書き手に限る。一通目は POSSIBLE_SAME_REFERENT、高い） |
| WW-X-1512 | WW-U-1503 | 記者アイリス（WW-SUB-303）と大怪盗アヤメ（WW-SUB-304） | POSSIBLE_SAME_REFERENT |
| WW-X-1513 | WW-U-1501、WW-U-1503 | 第一章の聞き手の形容と、第三章の王女の自己規定 | LEXICAL_SIMILARITY |
| WW-X-1514 | WW-U-1504 | 第四章の語り手と、フラン（WW-SUB-003） | SAME_REFERENT_CONFIRMED |
| WW-X-1515 | WW-U-1504、WW-U-0913 | 第四章のシーラと、第三巻第十三章のシーラ（WW-SUB-220） | SAME_REFERENT_CONFIRMED |
| WW-X-1516 | WW-U-1504、WW-U-0913 | シーラがフランの弟子に会ってサヤに話した件と、第三巻第十三章 | UNRESOLVED（SAME_EVENT_RETOLD の候補） |
| WW-X-1517 | WW-U-1504、WW-U-0912 | 第四章の師匠（WW-SUB-308）と、第三巻第十二章のフランの師（WW-SUB-213） | POSSIBLE_SAME_REFERENT |
| WW-X-1518 | WW-U-1504、WW-U-0907 | 第四章の師匠（WW-SUB-308）と、第三巻第七章の手紙の受け手（WW-SUB-172）〔外部知識の混入の疑い〕 | POSSIBLE_SAME_REFERENT |
| WW-X-1519 | WW-U-1504、WW-U-0309 | 師匠の魔女名の由来の答えと、第一巻のフランの答え | FORMAL_RHYME |
| WW-X-1520 | WW-U-1504 | 星屑と夜闇の魔女名の交差の由来 | FORMAL_RHYME |
| WW-X-1521 | WW-U-1505 | 第五章の名のない語り手（WW-SUB-313）と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-1522 | WW-U-1506 | 第六章のアムネシアと、第四巻のアムネシア（WW-SUB-235） | SAME_REFERENT_CONFIRMED |
| WW-X-1523 | WW-U-1506 | 第六章のアヴィリアと、第四巻のアヴィリア（WW-SUB-283） | SAME_REFERENT_CONFIRMED |
| WW-X-1524 | WW-U-1506 | ショコラが渡した地図と、第四巻第九章の地図 | SAME_REFERENT_CONFIRMED |
| WW-X-1525 | WW-U-1506、WW-U-0604 | 第六章のショコラとロザミアと、第二巻第三章の二人（WW-SUB-066、WW-SUB-065） | SAME_REFERENT_CONFIRMED |
| WW-X-1526 | WW-U-1506、WW-U-0604 | 名を尋ねる時はまず名乗れという言の、第二巻と第六章 | FORMAL_RHYME |
| WW-X-1527 | WW-U-1506 | 第六章の最後の区間の語り手（WW-SUB-317）と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-1528 | WW-U-1506 | 幸せの百合の噂の文言と、最後の区間の口上 | LEXICAL_SIMILARITY |
| WW-X-1529 | WW-U-1506 | アムネシアの引くイレイナの警句と、最後の区間の語り手の自称 | FORMAL_RHYME |
| WW-X-1530 | WW-U-1501、WW-U-1506 | 恋に恋する乙女の句の三度の使用 | LEXICAL_SIMILARITY |
| WW-X-1531 | WW-U-1506、WW-U-1507 | 第六章の最後の区間の語り手（WW-SUB-317）と第七章の語り手（WW-SUB-321）、旅路の段 | POSSIBLE_SAME_REFERENT |
| WW-X-1532 | WW-U-1507 | 第七章の語り手（WW-SUB-321）と WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-1533 | WW-U-1506、WW-U-1507 | 方角を言いよどむ口上と、噂で聞いた触れ込み | FORMAL_RHYME |
| WW-X-1534 | WW-U-1507、WW-U-1504 | 第七章の協会の魔女（WW-SUB-325）と、シーラ（WW-SUB-220） | POSSIBLE_SAME_REFERENT |
| WW-X-1535 | WW-U-1507、WW-U-0302 | 森と魔法と修業についての、第七章の語り手の言と第一巻第二章の語り手の言 | SITUATION_VARIATION |
| WW-X-1536 | WW-U-1506、WW-U-1507 | 第六章の題と第七章の題 | FORMAL_RHYME |
| WW-X-1537 | WW-U-1505、WW-U-1507 | 第五章と第七章の名のない語り手の、先回りする言い方 | LEXICAL_SIMILARITY |
| WW-X-1538 | WW-U-1508 | 第八章の語り手（WW-SUB-327）と WW-SUB-001、名の段 | SAME_REFERENT_CONFIRMED |
| WW-X-1539 | WW-U-1501、WW-U-1508 | 第一章の語り手（WW-SUB-293）と第八章の語り手（WW-SUB-327）、旅路の段 | SAME_REFERENT_CONFIRMED |
| WW-X-1540 | WW-U-1508、WW-U-0609 | 第八章のネックレスと、第二巻第八章のネックレス | POSSIBLE_SAME_REFERENT |
| WW-X-1541 | WW-U-1508、WW-U-0914 | 十六人の私の話と、第三巻第十四章 | UNRESOLVED（SAME_EVENT_RETOLD の候補） |
| WW-X-1542 | WW-U-1508、WW-U-1208 | 飛竜と宿屋のお姉さんの話と、第四巻第八章 | POSSIBLE_SAME_REFERENT |
| WW-X-1543 | WW-U-1508、WW-U-0304、WW-U-0901 | 金欠の時に占い師を装う金策 | SITUATION_VARIATION |
| WW-X-1544 | WW-U-1506、WW-U-1508 | 商売の挨拶の重なり | LEXICAL_SIMILARITY |
| WW-X-1545 | WW-U-1506、WW-U-1508 | 噂だけが先に広まることを言う二つの文 | FORMAL_RHYME |
| WW-X-1546 | WW-U-1501、WW-U-1508 | 出会いと別れの語の、抒情から金策への転用 | LEXICAL_SIMILARITY |
| WW-X-1547 | WW-U-1501、WW-U-1503、WW-U-1508 | 役を背負った少女を普通の少女に戻す結び | LEXICAL_SIMILARITY（副に THEMATIC_ANALOGY） |
| WW-X-1548 | WW-U-1504、WW-U-1508 | 金の亡者の語と、第四章の娘の文 | LEXICAL_SIMILARITY |
| WW-X-1549 | WW-U-1503、WW-U-1508 | 権力の側の依頼に現れる拒否権の語 | LEXICAL_SIMILARITY |
| WW-X-1550 | WW-U-1509 | 第九章の白丸の区間の語り手（WW-SUB-334）と WW-SUB-001、名の段 | SAME_REFERENT_CONFIRMED |
| WW-X-1551 | WW-U-1509、WW-U-0301、WW-U-0609、WW-U-0314 | 第九章の語り手（WW-SUB-334）と、第一巻第一章、第二巻第八章、第一巻第十四章の語り手、旅路の段 | POSSIBLE_SAME_REFERENT |
| WW-X-1552 | WW-U-1509、WW-U-1508、WW-U-0609 | 第九章のペンダントと、第八章と第二巻第八章のネックレス | POSSIBLE_SAME_REFERENT |
| WW-X-1553 | WW-U-1509 | 第九章のサヤと、WW-SUB-002 | SAME_REFERENT_CONFIRMED |
| WW-X-1554 | WW-U-1509、WW-U-0301 | 第九章のミナ（WW-SUB-335）と、第一巻第一章のサヤの妹 | SAME_REFERENT_CONFIRMED |
| WW-X-1555 | WW-U-1509、WW-U-1504、WW-U-0913 | 第九章のシーラと、WW-SUB-220 | SAME_REFERENT_CONFIRMED |
| WW-X-1556 | WW-U-1509、WW-U-1504 | 第九章のフランと、WW-SUB-003 | SAME_REFERENT_CONFIRMED |
| WW-X-1557 | WW-U-1509、WW-U-1504 | 第九章の骨董堂の頭領（WW-SUB-336）と、第四章の首領（WW-SUB-309） | POSSIBLE_SAME_REFERENT |
| WW-X-1558 | WW-U-1509、WW-U-1504 | 第九章の骨董堂の手下たち（WW-SUB-337）と、第四章の骨董堂（WW-SUB-310） | POSSIBLE_SAME_REFERENT（組織） |
| WW-X-1559 | WW-U-1509、WW-U-1504、WW-U-0313 | 第四章の師匠（WW-SUB-308）と、語り手の母（WW-SUB-026）〔外部知識の混入の疑い〕 | POSSIBLE_SAME_REFERENT |
| WW-X-1560 | WW-U-1509、WW-U-0314 | 師匠（WW-SUB-308）と、〈ニケの冒険譚〉の作者 | POSSIBLE_SAME_REFERENT |
| WW-X-1561 | WW-U-1509、WW-U-1504 | 第九章の返信の書き手（WW-SUB-338）と、第四章の島国の偉いお方（WW-SUB-312） | POSSIBLE_SAME_REFERENT |
| WW-X-1562 | WW-U-1509、WW-U-0314 | 母のもとに帰ってほしいというフランの頼み、第一巻と第九章 | FORMAL_RHYME |
| WW-X-1563 | WW-U-1509、WW-U-1504 | 第四章と第九章の自由の街クノーツ | POSSIBLE_SAME_REFERENT（場所） |
| WW-X-1564 | WW-U-1509、WW-U-1504 | 第四章の題と第九章の題 | FORMAL_RHYME |
| WW-X-1565 | WW-U-1509、WW-U-1210 | 語り手のフランへの好意の語と、第四巻第十章のアムネシアの同じ語 | LEXICAL_SIMILARITY |
| WW-X-1566 | WW-U-1509、WW-U-0313、WW-U-0912 | 〈ニケの冒険譚〉の五冊と、既刊の巻数の記述 | POSSIBLE_SAME_REFERENT（作中の書物） |
| WW-X-1567 | WW-U-1509、WW-U-1504 | 星屑と夜闇の、名としての交差と、髪の比喩としての当て方 | FORMAL_RHYME |
| WW-X-9001 | WW-U-1207、WW-U-0609 | 第四巻第七章の飾りと、サヤの贈った飾り | POSSIBLE_SAME_REFERENT（物） |
| WW-X-9002 | WW-U-1501、WW-U-1508、WW-U-0914 | 第五巻第一章と第八章の語り手と、第三巻第十四章の主人公 | POSSIBLE_SAME_REFERENT（旅路の段） |
| WW-X-9003 | WW-U-1207、WW-U-0914 | 第四巻の日記の題と、第三巻の本の題 | LEXICAL_SIMILARITY |
| WW-X-9004 | WW-U-0310、WW-U-1509 | 第一巻第十章のミナと、第五巻のミナ | DISTINCT_REFERENT |
| WW-X-1801 | WW-U-1801 | 第一章の語り手（WW-SUB-340）と WW-SUB-001、名の段 | POSSIBLE_SAME_REFERENT |
| WW-X-1802 | WW-U-1801 | 第一章の語り手（WW-SUB-340）と既刊の語り手、旅路の段 | UNRESOLVED |
| WW-X-1803 | WW-U-1801、WW-U-0309 | 〈昔の私の境遇〉と、第一巻第九章の十四歳の頃 | POSSIBLE_SAME_REFERENT |
| WW-X-1804 | WW-U-1801、WW-U-1804 | 第一章のほうき（WW-SUB-346）と、第四章のほうき（WW-SUB-360） | POSSIBLE_SAME_REFERENT |
| WW-X-1805 | WW-U-1802 | 第二章の語り手（WW-SUB-349）と WW-SUB-001、名の段 | POSSIBLE_SAME_REFERENT |
| WW-X-1806 | WW-U-1802 | 第二章の語り手（WW-SUB-349）と既刊の語り手、旅路の段 | UNRESOLVED |
| WW-X-1807 | WW-U-1803 | 第三章の語り手（WW-SUB-352）と WW-SUB-001、名の段 | SAME_REFERENT_CONFIRMED |
| WW-X-1808 | WW-U-1803 | 第三章の語り手（WW-SUB-352）と既刊の語り手、旅路の段 | UNRESOLVED |
| WW-X-1809 | WW-U-1804 | 第四章の語り手（WW-SUB-359）と WW-SUB-001、名の段 | SAME_REFERENT_CONFIRMED |
| WW-X-1810 | WW-U-1804 | 第四章の語り手（WW-SUB-359）と既刊の語り手、旅路の段 | UNRESOLVED |
| WW-X-1811 | WW-U-1804、WW-U-0909、WW-U-1209、WW-U-1210 | 第四章のほうき（WW-SUB-360）と、既刊の人の姿のほうき（WW-SUB-188、WW-SUB-278） | POSSIBLE_SAME_REFERENT |
| WW-X-1812 | WW-U-1805 | 第五章の語り手（WW-SUB-367）と WW-SUB-001、名の段 | POSSIBLE_SAME_REFERENT |
| WW-X-1813 | WW-U-1805 | 第五章の語り手（WW-SUB-367）と既刊の語り手、旅路の段 | UNRESOLVED |
| WW-X-1814 | WW-U-1806 | 第六章の語り手（WW-SUB-373）と WW-SUB-001、名の段 | SAME_REFERENT_CONFIRMED |
| WW-X-1815 | WW-U-1806 | 第六章の語り手（WW-SUB-373）と既刊の語り手、旅路の段 | UNRESOLVED |
| WW-X-1816 | WW-U-1807 | 第七章の語り手（WW-SUB-379）と WW-SUB-001、名の段 | POSSIBLE_SAME_REFERENT |
| WW-X-1817 | WW-U-1807 | 第七章の語り手（WW-SUB-379）と既刊の語り手、旅路の段 | UNRESOLVED |
| WW-X-1818 | WW-U-1808 | 第八章の語り手（WW-SUB-384）と WW-SUB-001、名の段 | SAME_REFERENT_CONFIRMED |
| WW-X-1819 | WW-U-1808 | 第八章の語り手（WW-SUB-384）と既刊の語り手、旅路の段 | UNRESOLVED |
| WW-X-1820 | WW-U-1806、WW-U-1808 | 第六章の薬瓶（WW-SUB-378）と、第八章の薬瓶（WW-SUB-390） | POSSIBLE_SAME_REFERENT |
| WW-X-1821 | WW-U-1806、WW-U-1808 | 第六章の語り手（WW-SUB-373）と第八章の語り手（WW-SUB-384）、旅路の段 | POSSIBLE_SAME_REFERENT |
| WW-X-1822 | WW-U-1805、WW-U-1808 | 第五章の母（WW-SUB-370）と第八章の母（WW-SUB-385）：娘のもとへ行く母 | SITUATION_VARIATION |
| WW-X-1823 | WW-U-1803、WW-U-1804 | 第三章のネックレスと、第四章のネックレス | UNRESOLVED |
| WW-X-2101 | WW-U-2101, WW-U-2106 | The narrator of chapter 1 (WW-SUB-391) and WW-SUB-001, name tier | POSSIBLE_SAME_REFERENT |
| WW-X-2102 | WW-U-2101 | The narrator of chapter 1 (WW-SUB-391) and the narrators of the earlier volumes, journey tier | UNRESOLVED |
| WW-X-2103 | WW-U-2101, WW-U-2106 | The narrator of chapter 1 (WW-SUB-391) and the narrator of chapter 6 (WW-SUB-412) | SAME_REFERENT_CONFIRMED |
| WW-X-2104 | WW-U-2101, WW-U-2106 | The meeting in the second-hand bookshop, told twice | SAME_EVENT_RETOLD |
| WW-X-2105 | WW-U-2102 | The narrator of chapter 2 (WW-SUB-393) and WW-SUB-001, name tier | POSSIBLE_SAME_REFERENT |
| WW-X-2106 | WW-U-2102 | The narrator of chapter 2 (WW-SUB-393) and the narrators of the earlier volumes, journey tier | UNRESOLVED |
| WW-X-2107 | WW-U-2103 | The narrator of chapter 3 (WW-SUB-397) and WW-SUB-001, name tier | SAME_REFERENT_CONFIRMED |
| WW-X-2108 | WW-U-2103 | The narrator of chapter 3 (WW-SUB-397) and the narrators of the earlier volumes, journey tier | UNRESOLVED |
| WW-X-2109 | WW-U-2104, WW-U-0609 | The second narrator of chapter 4 (WW-SUB-402) and WW-SUB-001, name tier | SAME_REFERENT_CONFIRMED |
| WW-X-2110 | WW-U-2104 | The second narrator of chapter 4 (WW-SUB-402) and the narrators of the earlier volumes, journey tier | UNRESOLVED |
| WW-X-2111 | WW-U-2104, WW-U-0609 | The 〈ぼく〉 (“I”) of chapter 4 and サヤ (WW-SUB-002), name tier | SAME_REFERENT_CONFIRMED |
| WW-X-2112 | WW-U-2104, WW-U-1504 | The third narrator of chapter 4 (WW-SUB-424) and フラン (WW-SUB-003), name tier | POSSIBLE_SAME_REFERENT |
| WW-X-2113 | WW-U-2104, WW-U-1504 | The master of chapter 4 (WW-SUB-403) and the master of フラン in V05 (WW-SUB-308) | POSSIBLE_SAME_REFERENT |
| WW-X-2114 | WW-U-2104, WW-U-0912 | The master of chapter 4 (WW-SUB-403) and the master of V03 chapter 12 (WW-SUB-213) | POSSIBLE_SAME_REFERENT |
| WW-X-2115 | WW-U-2105 | The narrator of chapter 5 (WW-SUB-407) and WW-SUB-001, name tier | POSSIBLE_SAME_REFERENT |
| WW-X-2116 | WW-U-2105 | The narrator of chapter 5 (WW-SUB-407) and the narrators of the earlier volumes, journey tier | UNRESOLVED |
| WW-X-2117 | WW-U-2106 | The narrator of chapter 6 (WW-SUB-412) and WW-SUB-001, name tier | POSSIBLE_SAME_REFERENT |
| WW-X-2118 | WW-U-2106 | The narrator of chapter 6 (WW-SUB-412) and the narrators of the earlier volumes, journey tier | UNRESOLVED |
| WW-X-2119 | WW-U-2107, WW-U-1808 | The Republic of ラトリタ and its National Academy, V06 chapter 8 and chapters 7 to 10 | SAME_REFERENT_CONFIRMED |
| WW-X-2120 | WW-U-2107, WW-U-2108, WW-U-1808 | The owner of the bakery (WW-SUB-419) and エリザベス of V06 (WW-SUB-385), and the shop | SAME_REFERENT_CONFIRMED |
| WW-X-2121 | WW-U-2108, WW-U-2107, WW-U-2109, WW-U-2110 | The teacher of the remedial lessons (WW-SUB-418) and WW-SUB-001, name tier | SAME_REFERENT_CONFIRMED |
| WW-X-2122 | WW-U-2108, WW-U-2110 | The teacher of the remedial lessons (WW-SUB-418) and the narrators of the earlier volumes, journey tier | UNRESOLVED |
| WW-X-2123 | WW-U-2109, WW-U-2110, WW-U-1808 | The travelling witch of seven years earlier (WW-SUB-418) and the narrator of V06 chapter 8 (WW-SUB-384), journey tier | SAME_REFERENT_CONFIRMED |
| WW-X-2124 | WW-U-2108, WW-U-2106 | ナターシャ, the witch of four hundred years ago (WW-SUB-420), and ナターシャ, the shopkeeper of the second-hand bookshop (WW-SUB-392) | SAME_REFERENT_CONFIRMED |
| WW-X-2125 | WW-U-2109, WW-U-1808 | ヴィヴィアン of chapter 9 (WW-SUB-423) and ヴィヴィアン of V06 (WW-SUB-387) | SAME_REFERENT_CONFIRMED |
| WW-X-2126 | WW-U-2109, WW-U-0911, WW-U-0914 | The travelling witch of seven years earlier (WW-SUB-418) and the narrator of V03 chapter 11 (WW-SUB-201), journey tier | POSSIBLE_SAME_REFERENT |
| WW-X-2127 | WW-U-2107, WW-U-2109 | The rescue of the eight-year-old アルテ, told three times | SAME_EVENT_RETOLD |
| WW-X-2128 | WW-U-2107, WW-U-2109 | The golem's attack seven years earlier: the lesson, the teacher's account and the scene itself | SAME_EVENT_RETOLD |
| WW-X-2129 | WW-U-2107, WW-U-2110 | The falling watch, from below and from above | SAME_EVENT_RETOLD |
| WW-X-2130 | WW-U-2107, WW-U-2108, WW-U-2109, WW-U-2110 | The watch アルテ found and リナリア's watch (WW-SUB-422) | POSSIBLE_SAME_REFERENT |
| WW-X-2401 | WW-U-2401, WW-U-2407 | The narrator of chapter 1 (WW-SUB-425) and the grown フラン (Furan) of chapter 7 (WW-SUB-003) | POSSIBLE_SAME_REFERENT |
| WW-X-2402 | WW-U-2401, WW-U-2407 | The awaited woman of chapter 1 (WW-SUB-426) and イレイナ (Ireina) of chapter 7 (WW-SUB-453) | POSSIBLE_SAME_REFERENT |
| WW-X-2403 | WW-U-2401 | The narrator of chapter 1 (WW-SUB-425) and WW-SUB-001 | UNRESOLVED |
| WW-X-2404 | WW-U-2402 | The narrator of chapter 2 (WW-SUB-427) and WW-SUB-001, name tier | SAME_REFERENT_CONFIRMED |
| WW-X-2405 | WW-U-2402 | The narrator of chapter 2 and the earlier narrators, one line of experience | UNRESOLVED |
| WW-X-2406 | WW-U-2402, WW-U-2106 | The old woman of four hundred years (WW-SUB-431) and ナターシャ (Natāsha, WW-SUB-392) | POSSIBLE_SAME_REFERENT |
| WW-X-2407 | WW-U-2402, WW-U-2106 | The sleeper of the dragon people (WW-SUB-432) and ルシェーラ (Rushēra, WW-SUB-413) | POSSIBLE_SAME_REFERENT |
| WW-X-2408 | WW-U-2402, WW-U-2106 | The narrator of chapter 2 and the narrator of V07 chapter 6 (WW-SUB-412), journey tier | POSSIBLE_SAME_REFERENT |
| WW-X-2409 | WW-U-2403 | The narrator of chapter 3 (WW-SUB-433) and WW-SUB-001, name tier | POSSIBLE_SAME_REFERENT |
| WW-X-2410 | WW-U-2403, WW-U-2402 | The narrator of chapter 3 and the other narrators named イレイナ, journey tier | UNRESOLVED |
| WW-X-2411 | WW-U-2403, WW-U-2407 | The people of the two capitals and the people of ビエラ (Biera) | POSSIBLE_SAME_REFERENT |
| WW-X-2412 | WW-U-2403, WW-U-2407 | The moonlight flower and the white flower of the shrine | POSSIBLE_SAME_REFERENT |
| WW-X-2413 | WW-U-2404, WW-U-0301 | サヤ of chapter 4 and WW-SUB-002 | SAME_REFERENT_CONFIRMED |
| WW-X-2414 | WW-U-2404, WW-U-1504, WW-U-1509 | シーラ of chapter 4 and WW-SUB-220 | SAME_REFERENT_CONFIRMED |
| WW-X-2415 | WW-U-2404, WW-U-1210, WW-U-1506 | アムネシア of chapter 4 and WW-SUB-235 | SAME_REFERENT_CONFIRMED |
| WW-X-2416 | WW-U-2404, WW-U-1202 | ユーリィ of chapter 4 and WW-SUB-237 | SAME_REFERENT_CONFIRMED |
| WW-X-2417 | WW-U-2404, WW-U-2102 | シャロン of chapter 4 and WW-SUB-394 | SAME_REFERENT_CONFIRMED |
| WW-X-2418 | WW-U-2404 | The outside narrator of chapter 4 (WW-SUB-437) and WW-SUB-001 | UNRESOLVED |
| WW-X-2419 | WW-U-2404 | The witch who refused part-timer C (WW-SUB-440) and WW-SUB-001 | POSSIBLE_SAME_REFERENT |
| WW-X-2420 | WW-U-2404, WW-U-0301, WW-U-1210 | サヤ's witch (WW-SUB-441) and アムネシア's helper (WW-SUB-442) | SAME_REFERENT_CONFIRMED |
| WW-X-2421 | WW-U-2404, WW-U-0301 | サヤ's witch (WW-SUB-441) and WW-SUB-001, name tier | SAME_REFERENT_CONFIRMED |
| WW-X-2422 | WW-U-2405 | The narrator of chapter 5 (WW-SUB-443) and WW-SUB-001, name tier | SAME_REFERENT_CONFIRMED |
| WW-X-2423 | WW-U-2402, WW-U-2405 | The narrators of chapters 5 and 2, one line of experience | SAME_REFERENT_CONFIRMED |
| WW-X-2424 | WW-U-2405, WW-U-1210, WW-U-1506 | アヴィリア of chapter 5 and WW-SUB-283 | SAME_REFERENT_CONFIRMED |
| WW-X-2425 | WW-U-2404, WW-U-2405 | The deed in the newspaper and the capture of the gang | SAME_EVENT_RETOLD |
| WW-X-2426 | WW-U-2405 | The narrator of chapter 5 and the narrators who met アヴィリア, ユーリィ and シャロン, journey tier | UNRESOLVED |
| WW-X-2427 | WW-U-2404, WW-U-2405 | The café that barred ユーリィ and the shop of ココ | POSSIBLE_SAME_REFERENT |
| WW-X-2428 | WW-U-2404, WW-U-2405 | The two in the newspaper picture, and ユーリィ (WW-SUB-237) and シャロン (WW-SUB-394) | SAME_REFERENT_CONFIRMED |
| WW-X-2429 | WW-U-2406 | The narrator of chapter 6 (WW-SUB-447) and WW-SUB-001, name tier | POSSIBLE_SAME_REFERENT |
| WW-X-2430 | WW-U-2402, WW-U-2403, WW-U-2405, WW-U-2406 | The narrator of chapter 6 and those of chapters 2, 3 and 5, journey tier | UNRESOLVED |
| WW-X-2431 | WW-U-2401, WW-U-2406 | The comet in chapters 1 and 6, as an object | SAME_REFERENT_CONFIRMED |
| WW-X-2432 | WW-U-2401, WW-U-2406, WW-U-2407 | The comet of chapters 1, 6 and 7, as an object | SAME_REFERENT_CONFIRMED |
| WW-X-2433 | WW-U-2407, WW-U-0309 | フラン of chapter 7 and WW-SUB-003 | SAME_REFERENT_CONFIRMED |
| WW-X-2434 | WW-U-2407 | The narrator of the white sections (WW-SUB-453) and WW-SUB-001, name tier | SAME_REFERENT_CONFIRMED |
| WW-X-2435 | WW-U-2402, WW-U-2407 | The narrators of chapters 7 and 2, one line of experience | POSSIBLE_SAME_REFERENT |
| WW-X-2436 | WW-U-2403, WW-U-2405, WW-U-2406, WW-U-2407 | The narrator of chapter 7 and those of chapters 3, 5 and 6, journey tier | UNRESOLVED |
| WW-X-2437 | WW-U-2407, WW-U-0314 | The farewell in V01 and in chapter 7 | FORMAL_RHYME |
| WW-X-2438 | WW-U-2407, WW-U-1504 | The travelling witch (WW-SUB-454) and the master of V05 (WW-SUB-308) | SAME_REFERENT_CONFIRMED |
| WW-X-2439 | WW-U-2407, WW-U-0912 | The travelling witch (WW-SUB-454) and the teacher of V03 chapter 12 (WW-SUB-213) | POSSIBLE_SAME_REFERENT |
| WW-X-2440 | WW-U-2407, WW-U-0907 | The travelling witch (WW-SUB-454) and the mother of イレイナ (WW-SUB-026) | POSSIBLE_SAME_REFERENT |
| WW-X-2441 | WW-U-2407, WW-U-1504 | The younger fellow disciple and シーラ (WW-SUB-220) | SAME_REFERENT_CONFIRMED |
| WW-X-2442 | WW-U-2407, WW-U-1504 | How フラン became a disciple, in V05 and V08 | UNRESOLVED |
| WW-X-2443 | WW-U-2407, WW-U-0309 | The person フラン wanted to see at all costs, and イレイナ | POSSIBLE_SAME_REFERENT |
| WW-X-2444 | WW-U-2407 | The newcomer and the singer in the visions, and the sister of the orphanage (WW-SUB-455) | POSSIBLE_SAME_REFERENT |
| WW-X-2445 | WW-U-2407, WW-U-2109 | A teacher who has met her pupil in another time and conceals it | SITUATION_VARIATION |

WW-X-9001 to WW-X-9004 were added at the checkpoint WW-CP-01 (2026-12-23). `DISTINCT_REFERENT` is the relation type that WW-GR-0005 (4) adds to the closed list above.

WW-X-1801 to WW-X-1823 were added at the closeout of WW-TX-0006 (2026-12-23); they stand after the checkpoint rows because rows are appended in the order of writing.

WW-X-2101 to WW-X-2130 were added at the closeout of WW-TX-0007 (2026-12-23), after the V06 rows, in the order of writing.

WW-X-2401 to WW-X-2445 were added at the closeout of WW-TX-0008 (2026-12-23), after the V07 rows, in the order of writing.

## Local rule index (WW-LW)

Every rule below is `LOCAL_ONLY` unless its annex record says otherwise. The label names the rule's subject and widens nothing.

| Rule | Unit | Label | Annex |
|---|---|---|---|
| WW-LW-0301 | WW-U-0301 | 入国は魔法使いに限る | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0302 | WW-U-0301 | 位階と証票 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0303 | WW-U-0301 | 魔女見習いへの昇格試験 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0304 | WW-U-0301 | 飛ぶことの推奨 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0305 | WW-U-0301 | 魔女への割引は店ごとの商慣行 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0306 | WW-U-0302 | 花の持ち込み禁止 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0307 | WW-U-0302 | 魔力と魔法使いについての語り手の説明 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0308 | WW-U-0302 | 門での応対（審査なし） | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0309 | WW-U-0303 | 近道の看板 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0310 | WW-U-0303 | 巨漢の語る森の序列と賃仕事 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0311 | WW-U-0304 | 貨幣の一般の相場 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0312 | WW-U-0304 | 偽の硬貨と三倍の値 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0313 | WW-U-0304 | 世襲の王位と失脚 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0314 | WW-U-0304 | 変身の魔法と、魔法でできないこと | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0315 | WW-U-0305 | 兄弟の故国の魔法の排除と手品の禁止 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0316 | WW-U-0305 | 告げなかった代金についての理屈 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0317 | WW-U-0305 | 銀貨一枚は宿屋一泊 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0318 | WW-U-0306 | 村長の家における人の所有と、所有者による執行 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0319 | WW-U-0306 | 主人の息子の命令は、主人の怒りへの恐れを上書きする | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0320 | WW-U-0306 | 幸せを感じた瞬間を魔力に変えて瓶に集める技 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0321 | WW-U-0306 | 魔力の効能についての語り手の一般則と、時間逆転の魔法の条件 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0322 | WW-U-0307 | 入国審査の一般則（語り手の言明） | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0323 | WW-U-0307 | 朝食の派の区分と、反対側の客を拒む看板 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0324 | WW-U-0307 | 語り手の方針：食については中立の位置を保つ | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0325 | WW-U-0307 | 王と王女の決め方の争い | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0326 | WW-U-0308 | 競走の取り決めと、賞品とされた本人の拒否 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0327 | WW-U-0308 | 魔女についての通念（ブローチと護衛） | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0328 | WW-U-0308 | 疑いと証拠と力 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0329 | WW-U-0309 | 見習いから魔女への認定 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0330 | WW-U-0309 | 師を得ることは魔女の側の裁量による | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0331 | WW-U-0309 | 両親とフランの取り決め | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0332 | WW-U-0309 | 瓶の課題で言われる、魔女に求められる加減 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0333 | WW-U-0310 | 魔女を知らない村 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0334 | WW-U-0310 | 伝染を恐れた隔離 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0335 | WW-U-0310 | 偽の帰還と偽の薬の手はず | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0336 | WW-U-0311 | 二重の門と、入域の規則 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0337 | WW-U-0311 | 内側の美醜の基準 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0338 | WW-U-0311 | 外側への給付と、届かない品物 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0339 | WW-U-0311 | 通じるが敬われない魔女の印 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0340 | WW-U-0312 | 手紙が敷く規則 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0341 | WW-U-0312 | 強い魔力を持つ者だけを通す結界 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0342 | WW-U-0312 | 記憶を代償とする呪い | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0343 | WW-U-0312 | 滅ぶ前の国の、身分と王の裁き | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0344 | WW-U-0313 | 魔女になれば旅に出てよいという家の条件 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D 文の限りは WW-R-9065（2026-12-23） |
| WW-LW-0345 | WW-U-0313 | 三つの約束 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0346 | WW-U-0314 | 入国の審査と記録 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0347 | WW-U-0314 | 王立魔法学校の立ち入り禁止 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0348 | WW-U-0314 | 綱と洗濯物による、飛ぶ側の配慮 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0349 | WW-U-0314 | 事情を伏せて連れて来る課外授業 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0601 | WW-U-0601 | 星をかたどったブローチは魔女の証である | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0602 | WW-U-0601 | 魔女はその気になれば魔法で雨を退けながらほうきで飛べる | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0603 | WW-U-0602 | 魔法を使えない人は人間ではない | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0604 | WW-U-0602 | 入国時に恋人の有無を問い、魔法を使えない恋人を持つ人には不愉快な滞在になると注意する | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0605 | WW-U-0602 | 先頭車両は魔法を使えない人々、後ろは魔法使いで、客として数えるのは魔法使いだけ | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0606 | WW-U-0603 | 強いものほど脆い | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0607 | WW-U-0603 | 武器一つにつき金貨一枚、先払い | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0608 | WW-U-0604 | 隣り合う似た二国が戦い、いまは貿易路で結ばれる | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0609 | WW-U-0604 | 同性の結婚は水車の都では公に認められていなかった | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0610 | WW-U-0606 | 流行は大きな服屋の新作と広告で替わる | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0611 | WW-U-0606 | この国の魔法使いはローブを着ず、三角帽子だけを印にする | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0612 | WW-U-0606 | 旅人から他国の服を聞き取り、服を作る | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0613 | WW-U-0607 | 国は遺児を保護し、家と食事と金を与える | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D 文の限りは WW-R-9061（2026-12-23） |
| WW-LW-0614 | WW-U-0607 | 魔女は国の面倒ごとに呼ばれる | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0615 | WW-U-0607 | 無人の店では買った人が金を箱に入れる | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0616 | WW-U-0607 | 獣人を国として差別する決まりは確認されない | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0617 | WW-U-0608 | 借金の紙に額、期日、保証人が書かれる | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0618 | WW-U-0608 | ほうきの柄にソリをつないで人を運べる | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0619 | WW-U-0609 | 王が利き手で剣を握る間、国の中では噓がつけない | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0620 | WW-U-0609 | 文字は消せるので噓を作れる | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0621 | WW-U-0609 | 問い返しや建前の形なら口でも言えるか | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0622 | WW-U-0609 | 魔法統括協会 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0623 | WW-U-0610 | 二国の間には注文と代金の取引だけがあり、裁く上の機関は現れない | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0624 | WW-U-0610 | この爆弾は一つ誤れば爆発する | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0625 | WW-U-0610 | 杖の魔法で傷と痣を消せる | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0626 | WW-U-0611 | 国王が原稿を本にして国の中で売らせる | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0627 | WW-U-0612 | サボタージュ調査局はこの国だけの機関で、出勤を管理し、怠ける者を吊るし上げる | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0628 | WW-U-0612 | 魔女は魔女らしい格好を休める | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0629 | WW-U-0613 | グールの作り物で客を楽しませる国 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0630 | WW-U-0613 | グールは噛み付きと粘膜で感染し、食べずに生き、共食いせず、鼻が弱い | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0631 | WW-U-0614 | 乾いた土地では国が遠く、野宿が続くことがある | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0632 | WW-U-0614 | 大狐の素材は近くの大国で高く売れる | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0633 | WW-U-0615 | 三つの掟と牢獄 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0634 | WW-U-0615 | 尻尾が二つの猫に触れられた人は猫に過剰な愛情を注ぐ | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D 文の限りは WW-R-9070（2026-12-23） |
| WW-LW-0635 | WW-U-0615 | 未練を残した長生きの猫は、ごく稀に尻尾が二つの魔物に生まれ変わる | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0636 | WW-U-0615 | 入国の門で猫さまが好きかだけを問う | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) D |
| WW-LW-0901 | WW-U-0901 | 客と店員の慣行と〈お客さまは神様〉の決まり文句 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0902 | WW-U-0901 | 罵倒の接客が男性客に好まれ、店が繁盛する | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0903 | WW-U-0902 | 予言者への信仰と、外れを都合よく解く慣行 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0904 | WW-U-0902 | 夢の悪魔の取引 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0905 | WW-U-0903 | 記事の国の出国時のアンケートと、感想の改変 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0906 | WW-U-0903 | 記事の国の鎖国の解除と、外に出ない国民 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0907 | WW-U-0904 | ぶどう踏みの乙女の服装、〈ふみふみ〉、ラベルの原産地の欄 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0908 | WW-U-0904 | 二つの村の合同の収穫祭のぶどうの投げ合い | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0909 | WW-U-0904 | あっちの村の偽装 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0910 | WW-U-0905 | 物に命を吹き込む薬 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0911 | WW-U-0906 | スイーツの国：よそ者は広場に集められ高値で買わされ、訳アリの原材料が厳選と謳われる | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0912 | WW-U-0906 | 外見を変える魔法（髪の色、年齢の見かけ、物への変身）は非常に疲れる | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0913 | WW-U-0906 | 子供を使って金を稼ぐ大人は世界中にいる、という語り手の主張 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0914 | WW-U-0907 | 物を人に変える魔法：変えられた物は見聞と意思を持ち、効果は一時的 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0915 | WW-U-0907 | 杖を取り上げられれば魔法使いは無力、という語り手の一般化 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0916 | WW-U-0908 | セリアルの魔女の呪い：命と引き換え、物に近い不死身の生き物にし、十年で解ける | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0917 | WW-U-0908 | セリアルは向こうの国に対して門を閉ざし、旅人には開いていた | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0918 | WW-U-0909 | 物の国の人の側の規則：心酔と奉仕、夜の正気、時間とともに弱まる抵抗、逃げようとすると動かない身体、門の外で正気 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0919 | WW-U-0909 | 物の国の物の側の規則：物の声は人に届かず、人の姿の物には聞こえる | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0920 | WW-U-0909 | 物を人に変える魔法は時間で切れ、人の姿の物は頭を弄られない | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0921 | WW-U-0909 | 深い森の魔力は心を弄ぶ性質を持つのかもしれない、というほうきの一般化 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0922 | WW-U-0910 | 〈魔法のある世界では〉こうした出来事がしばしばある、という語り手の一般化 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0923 | WW-U-0910 | 噂の中の対処の慣行 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0924 | WW-U-0910 | 魔女の身なりが住民の信用を引き出す、という語り手の経験則 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0925 | WW-U-0911 | 魔力がないとき、魔法使いは声や記憶など自分の何かを犠牲にして膨大な魔力を生み出せる | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0926 | WW-U-0911 | 時間遡行の魔法：五年間血を抜いて溜めた魔力、十年前に一時間、午後六時の鐘で戻る | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D 文の限りは WW-R-9074（2026-12-23） |
| WW-LW-0927 | WW-U-0911 | Ａ／Ｂの世界の仮説 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0928 | WW-U-0911 | 魔力を共有する指輪 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0929 | WW-U-0911 | 語り手の傷を治す魔法は時間を遡る類という自己申告 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0930 | WW-U-0912 | 壁の国の取り決めと風習の変遷 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0931 | WW-U-0912 | 〈魔法統括協会〉は魔法による事件や事故を解決し、魔法で解決できそうな依頼も受け、依頼書で魔女を派遣する | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0932 | WW-U-0913 | 人形の国の裏オークション：正規品でない、またはいわくつきの人形を、出品者も購入者も匿名で取引する | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0933 | WW-U-0913 | 〈魔法統括協会〉の支部は世界中にあり、事件の報告と犯人の引き渡しで報酬が送られる | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0934 | WW-U-0913 | 犯人の魔法：人の髪を人形に植え、魔法で人形を遠隔操作して髪を切らせる | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0935 | WW-U-0914 | 〈あなたの願いを叶える国〉の規則 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0936 | WW-U-0914 | 夢から出た人は何かを一つ持ち出せる | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-0937 | WW-U-0914 | 〈私〉たちの共通と差異 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) D |
| WW-LW-1201 | WW-U-1201 | 第一章の言う記憶の呪い（一日で記憶を失い、名も思い出せない） | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1202 | WW-U-1202 | スパイ組織の構造と掟 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1203 | WW-U-1202 | 称号の序列と、この国での魔女の珍しさ | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D 文の限りは WW-R-9078（2026-12-23） |
| WW-LW-1204 | WW-U-1202 | 封筒の燃える魔法（語り手の言、試されない） | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1205 | WW-U-1204 | 語り手の林檎の魔法（身体が動かなくなり、解けば戻る、意識は保たれる）と、その限界の自己申告 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1206 | WW-U-1204 | 森の林檎の伝説の二つの版 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1207 | WW-U-1204 | 森の奥の宿の条件（客七人、超格安の最高級の部屋、夕食付き、回収されない〈裏〉） | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1208 | WW-U-1205 | 美食家のパーティの条件（若い女の子は無料、主催者の指示と没収）と公言 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1209 | WW-U-1206 | 水没街区の捕縛、牢、サラダ、族長の裁量による解放 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1210 | WW-U-1206 | 赤い魚の毒と住民の耐性 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1211 | WW-U-1206 | 手話の約束 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D 文の限りは WW-R-9080（2026-12-23） |
| WW-LW-1212 | WW-U-1207 | 辺境のアルベッドの規則：魔法使いの入国禁止、収容所、迷惑料、本人確認 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1213 | WW-U-1207 | 信仰の都エストの規則（伝聞と黒丸の区間の地の文）：自国民の同行なしに入れない、出る部外者の記憶を消す、国民は消さない | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1214 | WW-U-1207 | アムネシアの状態：夜眠ると記憶が消える | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1215 | WW-U-1208 | 台座の剣の言い伝え：善い者にしか抜けない（村長の言） | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1216 | WW-U-1208 | 宿の部屋ごとの帳面：泊まった人が書き残す | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1217 | WW-U-1209 | 氷の国の氷：魔法の氷は時間を止める | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1218 | WW-U-1209 | 雪のワクチン：氷にまといつき溶けて癒着し、病をなかったことにする（手紙） | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1219 | WW-U-1209 | 人の姿のほうきの能力（物の声を聞く）と、時間の限り | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1220 | WW-U-1210 | 忘却帰郷の刑：大罪人だけ、記憶の呪い（文言は〈一日おき〉、観察は毎日）、服と装身具が故郷へ導く、断頭台で解く | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1221 | WW-U-1210 | 出国時の記憶の消去（エストに関する記憶だけ、国民は消されない）と、議会の約束による例外 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1222 | WW-U-1210 | エストの制度：議会、全国民が魔法を使う、魔力の税、鏡水晶（操作は正統騎士団の雑務）、外への無関心と揉め事の回避 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1223 | WW-U-1210 | 処刑の役は、記憶を失う前の因縁の深い順に回る（アヴィリアの言） | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1224 | WW-U-1210 | 語り手の解けない氷（凍った街の氷を真似る、時間を止める、杖の一打で解ける）とネズミへの変身 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1225 | WW-U-1210 | 魔女の血は永遠の若さの源になる（エリミアの主張、検証されない） | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) D |
| WW-LW-1501 | WW-U-1501 | 二人の間の語りの習い：日記の話を一つずつ語り、聞いた話は退けられる | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1502 | WW-U-1502 | 局員は書面でやり取りするという〈決まり〉（クチナシの言） | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D 文の限りは WW-R-9087（2026-12-23） |
| WW-LW-1503 | WW-U-1502 | 局員用の帽子の効果（手紙でしか話さない、仕事のことしか考えない、自分で外せない、過労死の恐れ） | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1504 | WW-U-1502 | 局長の罰（昼食抜き、減給）と求人の食い違い | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1505 | WW-U-1503 | 王女と国王の依頼は拒めない | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1506 | WW-U-1503 | 王女は侵入の後から塔の上に住まわされ、予告状の後は兵士が見張り、手紙を出せず受け取れない | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1507 | WW-U-1503 | 侵入の件は公にされず、内々に処理された | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1508 | WW-U-1503 | 王女の不在は表向き病気療養とされる | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1509 | WW-U-1504 | 師匠の三日の課題 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1510 | WW-U-1504 | 島国の道具の持ち出しの禁止と、だから島国に返す必要があったという師匠の言。次回からは見つけ次第破壊せよという、返した後の島国の求め | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1511 | WW-U-1504 | 骨董堂の罪はコソ泥で、懲役数年ほど | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1512 | WW-U-1504 | 位と胸の印（何もつけない魔導士、見習いのコサージュ、魔女のブローチ） | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1513 | WW-U-1504 | 年に一度の訪問と旅行 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1514 | WW-U-1505 | 可愛い人を見つけると祭り上げて拝む文化（伝聞の形、作動は観察できる） | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1515 | WW-U-1505 | 可愛ければ何でも許される | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1516 | WW-U-1505 | 流行の交代 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1517 | WW-U-1506 | 幸せの百合の花の噂の規則。一度も働くところを示されない | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1518 | WW-U-1506 | ロザミアの国では女性同士の結婚が普通。アムネシアの〈普通〉の自問 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1519 | WW-U-1507 | 不幸の花の規則（協会の判定の三重の伝聞） | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1520 | WW-U-1507 | 立ち入り禁止の札（協会の助言に従う） | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1521 | WW-U-1507 | 森の魔力 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1522 | WW-U-1508 | 予言は当たる | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D 文の限りは WW-R-9084（2026-12-23） |
| WW-LW-1523 | WW-U-1508 | 予見の範囲。昔話の〈すべて〉と本人の〈光景だけ〉 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1524 | WW-U-1508 | 街の二層の態度。畏れの常識と、信じたふり、不幸になったふりの慣習 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1525 | WW-U-1508 | 治安維持局と領主。巡回、紹介状、資料 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1526 | WW-U-1509 | 飴は食べた者どうしの中身を入れ替え、一日で戻り、予備はない（頭領の言） | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1527 | WW-U-1509 | 箱の煙の効果（三重の伝聞）、一日もたないこと、もう一度開けると戻ること | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1528 | WW-U-1509 | 島国の物の保管の決まりと、協会の直ちの送付、謝礼の要求と、次回からは壊せという返信 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1529 | WW-U-1509 | クノーツの反魔法の掲示と住民の視線 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1530 | WW-U-1509 | 協会の職務の割り振り（運搬、潜入捜査） | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) D |
| WW-LW-1801 | WW-U-1801 | 綱に触れれば退場、攻撃の魔法は禁止 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1802 | WW-U-1801 | 五十周年の回は二人一組 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1803 | WW-U-1801 | 競技のほうきは会場に預ける | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1804 | WW-U-1801 | 亀裂のあるほうきは思うように飛ばない | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1805 | WW-U-1801 | 選手は賭けに加われず、払い戻しもない | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1806 | WW-U-1802 | たいていの賊はブローチで引く（語り手の経験則） | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1807 | WW-U-1803 | この国に魔法使いは一人もいない | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1808 | WW-U-1803 | 名を売る理屈（ローリーの言） | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1809 | WW-U-1804 | どんな病も治せる魔女は知られない（語り手の知る範囲） | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1810 | WW-U-1804 | 人の姿のほうきの魔法。時の限りがあり、物の声を聞く | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1811 | WW-U-1804 | 特効薬は一人の薬剤師に頼る（老婆の言） | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1812 | WW-U-1805 | 迷いの森には、よほどの事情がなければ入らない | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1813 | WW-U-1805 | 呪いは、掛けた者が解くか死ぬまで消えない | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1814 | WW-U-1805 | 体液に毒を含ませる呪い。触れるだけなら害はない | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1815 | WW-U-1805 | 奴隷の売り買いと、店への戻し | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1816 | WW-U-1806 | 協会は、所属しない魔女にも急ぐ時は頼む | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1817 | WW-U-1806 | 初めの薬。一週間ほどで切れ、解除薬で戻る。記憶は残り、魔力は下がる | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1818 | WW-U-1806 | 作り直した薬は一口で一歳（作り手の言、この章では試されない） | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1819 | WW-U-1806 | 好きな妄想を見せるマッチ。操られた人とネコにも効く | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1820 | WW-U-1807 | 淫魔の生き方と、この国の店 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1821 | WW-U-1807 | 男性の淫魔は警戒され、客が取れない | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1822 | WW-U-1808 | 学園の作り：半々、マント、自分で決める時間割 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1823 | WW-U-1808 | 魔法を使えない生徒の不利：授業と就職 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1824 | WW-U-1808 | 教師の採用：受付の後の試験、席は二つ | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1825 | WW-U-1808 | ヴィヴィアンの薬。未完成、毒になる材料 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-1826 | WW-U-1808 | 若く見せる薬。七日目の昼には切れている | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) D |
| WW-LW-2101 | WW-U-2101 | Standing and reading in the second-hand bookshop, and the shopkeeper | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2102 | WW-U-2102 | Without the aptitude magic cannot be used | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2103 | WW-U-2102 | Home-made signs of a witch are accepted | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2104 | WW-U-2102 | A request that does not state its conditions | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2105 | WW-U-2103 | Conditions of the eyes that turn people to stone | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2106 | WW-U-2103 | The country uses a power, sends it away and calls it back | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2107 | WW-U-2103 | The poison, and the false purpose | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2108 | WW-U-2103 | The two cures also take away the power | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2109 | WW-U-2104 | The country that loves history | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2110 | WW-U-2104 | Something to talk about gathers people | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2111 | WW-U-2104 | Without the lost part it cannot be put back as it was | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2112 | WW-U-2105 | Who can live in the village, and the man's half year | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2113 | WW-U-2105 | The harvest festival and the change of village head | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2114 | WW-U-2105 | A village that relies on people from outside | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2115 | WW-U-2106 | The four hundred years of the seal, and the magic that changes the body | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2116 | WW-U-2106 | Making a trade of the memory of a disaster | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2117 | WW-U-2106 | How the country of the wall came about | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2118 | WW-U-2106 | The age and the magic of elves | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2119 | WW-U-2107 | Rules of the pocket watch (アルテ's trials) | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2120 | WW-U-2107 | What is done in the past, and the result known beforehand | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2121 | WW-U-2107 | Subjects and equipment of the academy | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2122 | WW-U-2107 | Buying and selling the golem's sand | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2123 | WW-U-2108 | Rules of the reversal watch (as リナリア and the watch explain them) | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2124 | WW-U-2108 | The upper limit of the sand under the floor | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2125 | WW-U-2109 | How to defeat the golem of sand | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2126 | WW-U-2109 | The instruction not to say that one comes from the future | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2127 | WW-U-2110 | The equipment of the academy stops | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) D |
| WW-LW-2401 | WW-U-2401 | The comet of twenty-two years | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2402 | WW-U-2402 | マトリシカ's body cannot die or age | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2403 | WW-U-2402 | What her blood heals | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2404 | WW-U-2402 | The pond of the witch イリス | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2405 | WW-U-2403 | Entry and fines of the Western Capital | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2406 | WW-U-2403 | The moonlight flower | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2407 | WW-U-2403 | The beast ワースタム (Wāsutamu) | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2408 | WW-U-2404 | The campaign against evil organisations | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2409 | WW-U-2404 | The attraction-style café | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2410 | WW-U-2404 | The den and its code word | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2411 | WW-U-2404 | Star and moon brooch together | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2412 | WW-U-2405 | The shop of ココ | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2413 | WW-U-2405 | Cat people and their ears | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2414 | WW-U-2405 | The powder called matatabi (silvervine) | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2415 | WW-U-2405 | The reward for private mages | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2416 | WW-U-2406 | Twins in パラストメイラ | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2417 | WW-U-2406 | Money and standing at the gate | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2418 | WW-U-2406 | Copying consciousness and memory | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2419 | WW-U-2406 | Expulsion and self-defence | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2420 | WW-U-2407 | The midnight prayer | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2421 | WW-U-2407 | The rite of the shrine | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2422 | WW-U-2407 | Silence towards outsiders | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2423 | WW-U-2407 | Strange events and passage through time | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |
| WW-LW-2424 | WW-U-2407 | Visions of the past in the ruin | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) D |

## Open endpoint index (WW-OE)

State at the end of WW-MAIN-V01 (s035), 2026-12-13. These are the first states recorded, so no `WW-R` row stands behind them. `PARTLY_ADDRESSED` means that another unit of the same volume bears on the question without settling it; the edge that records this is in the route. An edge routed from an `OPEN` row is only a candidate connection.

| Endpoint | Unit | Label | Current state | Routes |
|---|---|---|---|---|
| WW-OE-0301 | WW-U-0301 | 衝突は事故だったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0302 | WW-U-0301 | サヤはいつ返さないと決めたか。受付での指摘は素朴だったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0303 | WW-U-0301 | 〈最初から疑っていた〉の実態 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0304 | WW-U-0301 | 括弧のない六行はサヤの耳に届いたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0305 | WW-U-0301 | サヤの好意の性質 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0306 | WW-U-0301 | サヤの妹はなぜ先に帰ったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E 注（2026-12-23、WW-CP-01、WW-R-9036）：同じ疑問への語り手の答えが二つある。孤独の大切さを伝えるため〔V01 s009.b0493〕と、愛想を尽かしたから〔V05 s029.b0440〕。シーラの説明はどちらとも違う〔V05 s029.b0438〕。 |
| WW-OE-0307 | WW-U-0301 | 二人は再会するか。〈一人前〉は何を指すか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0329 |
| WW-OE-0308 | WW-U-0301 | 宝石は本物だったか。冷遇はどこまでブローチの不在によるか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0309 | WW-U-0301 | 返還の動作、別れ、出国の日。語りの時点と媒体 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0310 | WW-U-0301 | 取り出しの魔法でブローチを呼び戻せないのはなぜか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0311 | WW-U-0302 | 語り手が運んだ花束と上着はどうなったか。少女との約束は果たされたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0312 | WW-U-0302 | 語り手はなぜ出所を偽ったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0313 | WW-U-0302 | 若い門兵はなぜ花畑へ行ったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0314 | WW-U-0302 | 一日目の少女の言葉は誰の言葉か。一日目の姿はどうだったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0315 | WW-U-0302 | 少女は一日でなぜここまで変わったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0316 | WW-U-0302 | 語り手は花畑でなぜ何もせずに去ったか。介入は可能だったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0317 | WW-U-0302 | 草原の人は誰で、花束はどこから来てどこへ行くか。語り手は見た後に何をしたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0318 | WW-U-0302 | 兄妹は元に戻りうるか。兄は夜に帰るか。国の皆は招かれるか。国はどうするか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0319 | WW-U-0302 | 魔女には本当に無害か。語り手は影響を受けていたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0320 | WW-U-0302 | 翌朝、語り手は若い門兵の行き先を察していたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0321 | WW-U-0303 | 巨漢の妹は実際に連れ去られたのか。今どこにいて、どうしているか | PARTLY_ADDRESSED | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0306、WW-X-0304 |
| WW-OE-0322 | WW-U-0303 | 連れ去った者は誰か。動機と行き先は何か | PARTLY_ADDRESSED | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0306 |
| WW-OE-0323 | WW-U-0303 | 巨漢はなぜ救出を後に置くのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0324 | WW-U-0303 | 語り手はなぜ二度目を言わなかったのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0325 | WW-U-0303 | 語り手の最も強い反発は何に向けられたのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0326 | WW-U-0303 | 行き先の国はどんな国か。語り手はそこに着いたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0348 |
| WW-OE-0327 | WW-U-0303 | 連れ去りから今までどれだけ経ったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0328 | WW-U-0303 | 題の〈捜す〉は誰の視点の語か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0329 | WW-U-0303 | この章の語り手は第一章の語り手と同じ人物か。出来事は他の章の前か後か | PARTLY_ADDRESSED | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0302、WW-T-0306、WW-T-0313 |
| WW-OE-0330 | WW-U-0304 | 青年と女性は出会ったか。返金は求められたか。女性から料金を取ったか。石を買った人はどうなったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0331 | WW-U-0304 | 語り手の作戦の本来の中身は何か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0332 | WW-U-0304 | 語り手はなぜ王の依頼を引き受けたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0333 | WW-U-0304 | 条件を出した時点で、語り手は硬貨が偽物だとどこまで確信していたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0334 | WW-U-0304 | 駆けつけた兵士はなぜ側近親子の側を捕らえたか。自白はどう引き出されたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0335 | WW-U-0304 | 父子の約束と、息子の行動の中身は何か。息子はどの程度自分から加わっていたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0336 | WW-U-0304 | 看板を買ったパン屋の女性は、冒頭の屋台の女性か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0337 | WW-U-0304 | 若い王は、語り手に占いの能力がないこと、何をしたかを知ったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0338 | WW-U-0304 | 国の今後、偽の金貨の回収が住民にもたらすもの、親子の処遇。誰が王を失脚させうるのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0339 | WW-U-0304 | 蔦が飛ぶ直前の叫びは誰のものか。国民の抵抗についての地の文の疑問は声に出されたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0340 | WW-U-0304 | 偽の硬貨は何において偽か。偽造は金貨だけか。王の秘密の鑑定はどう漏れたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0341 | WW-U-0304 | この章の語り手は第一章の語り手と同じ人物か。この国は前の章の〈この先の国〉か。出来事は他の章の前か後か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0303 |
| WW-OE-0342 | WW-U-0305 | 兄弟の身の上話は事実か。魔法を排除する国は実在するか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0343 | WW-U-0305 | 口論は最初から芝居か。十五は被害者の数か。標識のない自称は地が出たものか。話者の示されない台詞はどちらのものか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0344 | WW-U-0305 | 語り手は代金を払ったか。巨漢が現れなければ払ったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0345 | WW-U-0305 | 巨漢はどこから何を聞いて、兄弟を騙す者と断じたか。いつ、何によって語り手を魔女と認めたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0346 | WW-U-0305 | 巨漢は妹を忘れていたのか、避けているのか。妹の所在と安否 | PARTLY_ADDRESSED | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0304、WW-X-0306 |
| WW-OE-0347 | WW-U-0305 | この先の国に竜はいるか。その国は巨漢の出身国か、語り手の言う次の国か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0310、WW-X-0348 |
| WW-OE-0348 | WW-U-0305 | 三人のその後。兄弟は騙しをやめるか。組の名と二人の名 | PARTLY_ADDRESSED | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0304 |
| WW-OE-0349 | WW-U-0305 | 語り手の身に覚えの中身は何か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0350 | WW-U-0305 | この章は第四章の前か後か。この章の語り手は第一章、第四章の語り手と同じ人物か | PARTLY_ADDRESSED | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0302 |
| WW-OE-0351 | WW-U-0306 | ニノは瓶の中身を見て何を思い、何を決意したか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0352 | WW-U-0306 | 語り手が〈もしかして〉で言いさしたことの中身 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0353 | WW-U-0306 | その後に村で何が起きたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0354 | WW-U-0306 | ニノの涙の意味 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0355 | WW-U-0306 | 去り際の目が初対面の時と違った原因 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0356 | WW-U-0306 | エミルはニノが買われた者であることを知っているか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0357 | WW-U-0306 | ニノは村長と客の会話を聞いたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0358 | WW-U-0306 | ニノはエミルに好意を持っているか。命令ならと笑ったのは、気持ちが伝わったためか、断る責任を免じられたためか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0359 | WW-U-0306 | 語り手が村長に言いたかったことの中身と、最後まで言わなかった理由 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0360 | WW-U-0306 | 泊まれる場所を尋ねていた語り手が、なぜ泊まらずに発ったか（その日のうちに発ったことは、高い確度の推論） | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0361 | WW-U-0306 | 別れの時点で語り手に再訪する気があったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0362 | WW-U-0306 | 語り手は、自分の助言や修復と、結末への疑いを結びつけているか。本の結末の忘却は体験の時の事実か、語りの構成か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0363 | WW-U-0306 | この村で人の売買はどう位置づけられているか。村長の仕事と資金は何か。妻はなぜ家を出たか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0364 | WW-U-0306 | 東洋出身の魔女見習いは第一章の人物か。昔読んだ本は何という本か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0305、WW-X-0328 |
| WW-OE-0365 | WW-U-0307 | 語り手に見えた裏の中身 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0366 | WW-U-0307 | 語り手は生まれと主張の交差に気づいているか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0367 | WW-U-0307 | 最後の一言の意味 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0368 | WW-U-0307 | 辞退の一言は何を諦めよと言うのか。辞退は現状を残すことを狙ったのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0369 | WW-U-0307 | 行く末を決めるとは、何を決めることか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0370 | WW-U-0307 | 二人は本当に仲が悪いのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0371 | WW-U-0307 | 二人は住民が看板を無視していることを知っているか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0372 | WW-U-0307 | 中立だという話が王宮に届いた経路と、出国の時に呼ばれた理由 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0373 | WW-U-0307 | 橋の上の男女は誰か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0374 | WW-U-0307 | 情報料の額と、払ったかどうか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0375 | WW-U-0307 | 東洋の街並みを歩くのは初めてか。東洋風の宿についての知識の出どころ | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0376 | WW-U-0307 | 門のない小さな村という言い方は第六章の村を踏まえるのか。この章と他の章の前後 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0377 | WW-U-0307 | 平和国ロベッタはどういう国か。語り手はいつそこを出たか | PARTLY_ADDRESSED | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0327、WW-T-0302 |
| WW-OE-0378 | WW-U-0307 | 国のその後 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0379 | WW-U-0307 | 数日の滞在の中身。入国の時と出国の時の門兵は同じ人か。住民はどう数えられたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0380 | WW-U-0308 | 水に眠くなる薬が入っていたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0381 | WW-U-0308 | 予備のボトルは誰のために用意されたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0382 | WW-U-0308 | 語り手はいつ水を捨てたか。何が気持ち悪かったのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0383 | WW-U-0308 | 爽やかな男は水を飲んだか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0384 | WW-U-0308 | 競走は誰が言い出したか。女の子は取り決めを望んだのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0385 | WW-U-0308 | 語り手は巨漢と兄弟に何をどう説明したか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0386 | WW-U-0308 | 問い詰めはどこまで進むはずだったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0387 | WW-U-0308 | 語り手は、小太りの男の訴えが自分に当たっていることに気づいているか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0388 | WW-U-0308 | 兄弟への勧めは皮肉か、本気か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0389 | WW-U-0308 | 兄弟の言う才能とは何か。小太りの男が呻いて案じたことは何か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0390 | WW-U-0308 | 兄妹と爽やかな男は故郷へ帰り、幸せに暮らしたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0391 | WW-U-0308 | 語り手は一座の名とその後の噂をどうして知っているのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0392 | WW-U-0308 | 巨漢の故郷と、語り手が目指している国は同じ国か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0348 |
| WW-OE-0393 | WW-U-0308 | 第七章の滞在は、第三章と第五章の出会いの前か後か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0394 | WW-U-0308 | 巨漢と兄弟はなぜその場にいたのか。どこから降りてきたのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0395 | WW-U-0308 | 同じ台詞が二行続く箇所の話者 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0396 | WW-U-0308 | 語り手はその後どこへ向かったか。目指していた国に着いたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0397 | WW-U-0309 | フランが会いたかった人は誰か。会えたのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0313 Added — WW-TX-0008 (2026-12-23): a new rival, イレイナ herself (WW-X-2443, low to medium). State unchanged. |
| WW-OE-0398 | WW-U-0309 | フランの国はどこで、どんな地位にあるのか | PARTLY_ADDRESSED | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0315 Added — WW-TX-0008 (2026-12-23): the country of her birth is ビエラ (Biera) 〔V08 s032.b0006〕; whether that is the home of V05 is open (WW-X-2442). State unchanged. |
| WW-OE-0399 | WW-U-0309 | 再訪の約束は果たされたか | PARTLY_ADDRESSED | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0329 |
| WW-OE-0400 | WW-U-0309 | 依頼を知った彼女は両親をどう思い、その後何を話したか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0401 | WW-U-0309 | 種明かしの後、彼女が残ると決めた経緯 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0402 | WW-U-0309 | 故郷の魔女たちが断った理由 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0403 | WW-U-0309 | 森の魔女の噂は誰が流し、誰が彼女に伝えたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0404 | WW-U-0309 | 一か月と試験はどこまで設計だったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E Added — WW-TX-0008 (2026-12-23): フラン knew イレイナ from the week in the ruin 〔V08 s034.b0553–0559〕. Whether that entered into the plan is not said. State unchanged. |
| WW-OE-0405 | WW-U-0309 | 教える必要がないという答えの意味 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E Added — WW-TX-0008 (2026-12-23): a further reading, that she had met her as an accomplished teacher of magic 〔V08 s034.b0553–0559〕. No sentence says so. State unchanged. |
| WW-OE-0406 | WW-U-0309 | フランの初対面の言葉のうち、どれが騙しだったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E Added — WW-TX-0008 (2026-12-23): she knew イレイナ and did not say so 〔V08 s034.b0553–0559〕. Which sentences of V01 were pretence is not said. State unchanged. |
| WW-OE-0407 | WW-U-0309 | 最後の勝利はなぜ起きたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0408 | WW-U-0309 | 当時の帽子と語る今の帽子の関係 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0321 |
| WW-OE-0409 | WW-U-0309 | 故郷には戻らないという言葉の範囲 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0410 | WW-U-0309 | 両親が払った大金はどうなったか。フランは目的の差し替えを両親に伝えたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0411 | WW-U-0309 | 冒頭の物語という語が指す範囲 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0412 | WW-U-0309 | 長い説明の文体は誰のものか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0413 | WW-U-0310 | 最後の台詞の後、小屋を出るまでに何が言われ、何がなされたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0414 | WW-U-0310 | アベルは本当に寝ると言ったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0415 | WW-U-0310 | 語り手は、承諾の時に睡眠薬のことを知っていたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0416 | WW-U-0310 | 村は今夜アベルを死なせるつもりだったか。そうしたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0417 | WW-U-0310 | ミナは今どこで、どうしているか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0418 | WW-U-0310 | 手紙は開かれたか。書かれた言葉は要約のとおりか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0419 | WW-U-0310 | 万病薬の噂は、アベルの作り話より前から村にあったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0420 | WW-U-0310 | アベルはいつ偽物だと知ったか。最初の一言は芝居か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0421 | WW-U-0310 | 馬鹿だなぁと言われたのは誰か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0422 | WW-U-0310 | でも私は、の続きは何か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0423 | WW-U-0310 | 語り手はなぜ偽りの報告をし、父に何も告げずに去ったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0424 | WW-U-0310 | 着付けをした女性たちは薬のことを知っていたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0425 | WW-U-0310 | 病は魔法で治せたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0426 | WW-U-0310 | 語り手は北の国でミナを捜すつもりか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0427 | WW-U-0311 | 女性は栞に行き当たって何をしたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0428 | WW-U-0311 | 王女は美醜の概念をどうやって逆転させたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0429 | WW-U-0311 | 由来の話はどこまで事実か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0430 | WW-U-0311 | 王女は今も治めているか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0431 | WW-U-0311 | 旅の魔女は誰で、その後どうなったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0345 |
| WW-OE-0432 | WW-U-0311 | 飛ばされた子供はどうなったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0433 | WW-U-0311 | 門で知っていると答えたのはなぜか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0434 | WW-U-0311 | 栞は何への仕返しだったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0435 | WW-U-0311 | 門兵はどうやって語り手の居場所を知ったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0436 | WW-U-0311 | 内側の人々は外側をふだんどう思っているか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0437 | WW-U-0311 | 母親の言う、不細工にされるとは何を指すか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0438 | WW-U-0311 | 貧しいのは向こうだという時、何が貧しいのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0439 | WW-U-0311 | 平謝りという語は何を伝えているか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0440 | WW-U-0311 | 女性は以前にも旅人を使ったか。声を掛けたのは友人に似ていたからか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0441 | WW-U-0311 | この国は前章の北の大国か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0346 |
| WW-OE-0442 | WW-U-0311 | 頼まれた本の題と中身、語り手の滞在日数と出国 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0443 | WW-U-0311 | 喫茶店の人々が最初に向けた笑顔は何だったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0444 | WW-U-0312 | 朝の台所で何が起きていたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0445 | WW-U-0312 | 城の地下に閉じ込められた人々はどうなったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0446 | WW-U-0312 | 語り手が最後の料理に手を付けなかったのはなぜか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0447 | WW-U-0312 | 朝食の席で決まった〈やるべきこと〉と、気が変わった時 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0448 | WW-U-0312 | 二日目の夜を語り手はどう過ごし、何を言ったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0449 | WW-U-0312 | 手紙の〈殺されてしまった者〉は誰か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0450 | WW-U-0312 | 国民まで殺したのはなぜか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0451 | WW-U-0312 | 竜の王は本当に意識を保っていたか。最期に何があったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0452 | WW-U-0312 | 国を出れば竜は追ったか。昼はどこにいたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0453 | WW-U-0312 | 国民は一人残らず死んだか。医師はどうなったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0454 | WW-U-0312 | ミラロゼはこれからどうするか。同行の申し出は冗談だったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0455 | WW-U-0312 | 腹をさする仕草の意味 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0456 | WW-U-0312 | 語り手が戻ったことを、ミラロゼはどう受け取ったか。なぜ全てを話したか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0457 | WW-U-0312 | 語り手は、ミラロゼと二人で掘った穴と、顔に付いた血をどう思ったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0458 | WW-U-0312 | 地図の村はどこか。村長は国の滅亡を知っていたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0347 |
| WW-OE-0459 | WW-U-0312 | 朝食と紅茶の材料はどこから来たか。ミラロゼはブローチを持っているか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0460 | WW-U-0312 | 記憶のない間の優しさと、戻った後の笑顔は、どう一人の人に属するか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0461 | WW-U-0313 | 三つ目の約束の前の沈黙は何だったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0462 | WW-U-0313 | 三つ目の約束は果たされるか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0463 | WW-U-0313 | 母はなぜ位に合わないほど魔法に長けているのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0312 |
| WW-OE-0464 | WW-U-0313 | 母には旅の経験があるのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0312 |
| WW-OE-0465 | WW-U-0313 | 同じ帽子がなぜ二つあるのか。予備もお下がりか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0321 |
| WW-OE-0466 | WW-U-0313 | ニケは誰か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0312 |
| WW-OE-0467 | WW-U-0313 | 両親の依頼を、イレイナと両親は話したか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0468 | WW-U-0313 | 旅の中のイレイナは、三つの約束を意識していたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0469 | WW-U-0313 | 語りは誰に向けられているか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0470 | WW-U-0313 | 父はいつ、どのように同意したのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E 2026-12-23、WW-CP-01：父自身の言〔V01 s027.b0053〕を足す（WW-R-9065） |
| WW-OE-0471 | WW-U-0313 | 母が条件を付けた意図は何か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0472 | WW-U-0313 | つくった笑顔の下に何があったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0473 | WW-U-0313 | イレイナの敬体はいつ、なぜ身についたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0474 | WW-U-0313 | 旅立ちの金は誰が用意したか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0475 | WW-U-0314 | 門兵はなぜ魔女名を聞き返し、凝視したのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0476 | WW-U-0314 | 学校を運営する崇高な魔女はフランか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0314 |
| WW-OE-0477 | WW-U-0314 | 綱の決まりに、不満を持つ魔法使いはいたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0478 | WW-U-0314 | 魔法を使えない人は、この配慮をどう思っているか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0479 | WW-U-0314 | 同僚は、なぜイレイナの名を聞いて納得したのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0480 | WW-U-0314 | 事情を伏せさせたのは、初めから授業のためか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0481 | WW-U-0314 | フランはなぜ、まず母の影響かと聞いたのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0482 | WW-U-0314 | フーラが自分のことでもあるとは、どういう意味か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0311 |
| WW-OE-0483 | WW-U-0314 | 母、ニケ、第九章の会いたかった人は同じ人か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0312、WW-X-0313 |
| WW-OE-0484 | WW-U-0314 | 語っている今のイレイナは、母と師のことに気づいているか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E Added — WW-TX-0008 (2026-12-23): three denials of the likeness, without comment 〔V08 s034.b0337–0339〕〔V08 s034.b0378〕 (WW-K-2433; compare WW-K-1528 of V05). State unchanged [suspected outside knowledge]. |
| WW-OE-0485 | WW-U-0314 | 書斎で語られた旅の話は何だったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0486 | WW-U-0314 | 花が降らなければ、黙って去っていたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0487 | WW-U-0314 | 長居をしないという、もとの方針の理由は何か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0488 | WW-U-0314 | 思い出を避ける考えと、忘れないという約束はどちらが残るか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0489 | WW-U-0314 | また会うという約束は果たされるか | CLOSED_BY_LATER_DISCLOSURE (name tier; WW-R-2426, 2026-12-23) | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0329 Added — WW-TX-0008 (2026-12-23): in V08 the bearer of the same name returns the farewell as words of her teacher 〔V08 s034.b0480–0481〕 (WW-X-2437), and afterwards the two meet 〔V08 s034.b0541–0551〕. V05 had told a meeting 〔V05 s029.b0265–0275〕 whose place after the farewell is probable only. Whether this is the イレイナ of V01 stays open at the journey tier. |
| WW-OE-0490 | WW-U-0314 | 結びに挙がる三つの国は何か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0491 | WW-U-0314 | 母のもとに帰るのはいつか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0601 | WW-U-0601 | どこへ向かう途中か、いつのことか、雨がいつ上がり、いつ発ったか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0602 | WW-U-0601 | 休む理由の順序 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0603 | WW-U-0601 | 大きな荷物の中身 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0604 | WW-U-0602 | 魔法を使えない人々の移動の今後 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0605 | WW-U-0602 | その人々が列車と変更をどう受け止めたか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0606 | WW-U-0602 | 発明家は取り違えたのか、流用したのか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0607 | WW-U-0602 | 語り手が自分の一言の結果をどう受け止め、なぜ正さなかったか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0608 | WW-U-0602 | 最後の一行は声に出されたか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0609 | WW-U-0602 | 客が戻った原因と、雨の後も続くか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0610 | WW-U-0603 | 依頼の時期と場所 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0611 | WW-U-0603 | 平和が続くか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0612 | WW-U-0603 | 怪我人の有無 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0613 | WW-U-0603 | 脆さを説明する手はずは本当にあったか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0614 | WW-U-0603 | 二つの村の不和の原因 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0615 | WW-U-0604 | 報酬が王子を選ぶ判断を動かしたか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0616 | WW-U-0604 | 国王は王子に何をどう偽ったか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0617 | WW-U-0604 | 王子が教会に入った時、ロザミアはどこにいたか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0618 | WW-U-0604 | 金貨十枚は払われたか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0619 | WW-U-0604 | 王子を打ったことの後始末 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0620 | WW-U-0604 | ソリの行方 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0621 | WW-U-0604 | 教会の式は効力をもつはずだったか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0622 | WW-U-0604 | この後イレイナは風車の都を訪れたか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0623 | WW-U-0605 | 格好は計略か、好みか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0624 | WW-U-0605 | 男の行方と正体 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0625 | WW-U-0605 | 格好がどう変だったか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0626 | WW-U-0606 | 店長の言う間違いの中身 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0627 | WW-U-0606 | 流行がいつまで続くか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0628 | WW-U-0606 | 着物を残した旅人はだれか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0629 | WW-U-0606 | お下がりがどの服を指すか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0701 | WW-U-0606 | 前に服を笑った女性と、五日目に悔しがる女性は同じ人か | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0630 | WW-U-0607 | 最初の動きの語り手 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0631 | WW-U-0607 | エリーゼに告げた範囲 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0632 | WW-U-0607 | 男を殺したことをエリーゼがどう受け止めたか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0633 | WW-U-0607 | 国へ戻るか、どう迎えられるか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0634 | WW-U-0607 | 商人二人の処罰 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0635 | WW-U-0607 | 〈もうすぐだよ〉の主語と、題の期限の中身 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0636 | WW-U-0607 | 回復の進み | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0637 | WW-U-0607 | 本文の乱れ | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0638 | WW-U-0607 | 同行の申し出を断る理由 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E 2026-12-23、WW-CP-01：断る人はイレイナである（WW-R-9059） |
| WW-OE-0639 | WW-U-0607 | 妹の分も望まれた褒美の服がどうなったか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0702 | WW-U-0607 | 無人の店に入れた銀貨が、エリーゼの過去の分を含むか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0640 | WW-U-0608 | 男が借金をどうするか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0641 | WW-U-0608 | 手紙が男に届くか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0642 | WW-U-0608 | 運んだ代金は払われたか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0643 | WW-U-0608 | 父の借金を街の人々は知っていたか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0644 | WW-U-0608 | 父はなぜ埋蔵金の噓で息子を呼んだか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0645 | WW-U-0609 | 結界は噓を止めるだけか、本音を押し出しもするか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0646 | WW-U-0609 | 王が眠る間、剣を置く間の結界 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0647 | WW-U-0609 | 謝礼の財源と額 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0648 | WW-U-0609 | 追放された人々は戻ったか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0649 | WW-U-0609 | エイヘミアの最後の言葉は本心か | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0650 | WW-U-0609 | 何が王を動かしたか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0651 | WW-U-0609 | ネックレスは後の章に出るか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0652 | WW-U-0609 | 門での一言の話し手と、規則との関係 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0653 | WW-U-0609 | サヤの先生は誰か | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0654 | WW-U-0609 | エイヘミアの恋と、剣の条件についての噓を王は知るか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0655 | WW-U-0609 | 二人はまた会うか | CLOSED_BY_LATER_DISCLOSURE (name tier; WW-R-2701, 2026-12-23) | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E Added 2026-12-23 after the review of pull request 1071 (WW-R-2701, from WW-TX-0009): in V05 chapter 9 bearers of the two names meet, at first in exchanged bodies 〔V05 s029.b0046–0047〕, after an earlier reunion 〔V05 s029.b0431〕 and with a pendant サヤ had given 〔V05 s029.b0176〕. That this lies after V02 chapter 8 is an inference (WW-T-1515). Whether this イレイナ is the one of V02 stays open at the journey tier (WW-X-1551). |
| WW-OE-0656 | WW-U-0610 | 金貨百枚の行方 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0657 | WW-U-0610 | 男の国の企みは本当か | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0658 | WW-U-0610 | 集落の死者の数と身元 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0659 | WW-U-0610 | 二国のその後と、憎しみの理由 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0660 | WW-U-0610 | 買う国は爆弾を何に使うつもりだったか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0661 | WW-U-0610 | 二重否定の一文は書き誤りか、漏れか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0662 | WW-U-0610 | 男の〈残念です〉の対象 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0663 | WW-U-0610 | 持ち帰られた部品の行方 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0664 | WW-U-0610 | 〈自業自得〉は試しか、本音か | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0665 | WW-U-0610 | 〈根強く待ち続ける〉と〈その関係〉の意味 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0666 | WW-U-0611 | フランはこれを知るか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0667 | WW-U-0611 | 商人の言う伝説の旅人は誰か | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0668 | WW-U-0611 | 商人は本気で信じたのか、売れると見込んだのか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0669 | WW-U-0611 | 未完の原稿がどう本になったか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0670 | WW-U-0611 | フランの恥は本心か、話芸か | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0671 | WW-U-0611 | 布教用の一冊の行方 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0703 | WW-U-0611 | 銅像が師に〈どことなく〉似ているのはなぜか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0672 | WW-U-0612 | 局は再開するか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0673 | WW-U-0612 | 連行された若者たちの処罰とその後 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0674 | WW-U-0612 | 若者たちはなぜ働きたくないのか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0675 | WW-U-0612 | 語り手の意図 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0676 | WW-U-0612 | 一度目に、男が固まる理由に気づいていたか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0677 | WW-U-0612 | 二度目の後、何人がどのように怠けたか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0678 | WW-U-0612 | 三冊の本の残り二冊の行方 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0679 | WW-U-0613 | 取り残された生存者がいたか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0680 | WW-U-0613 | その日の客の身元と、家族への知らせ | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0681 | WW-U-0613 | 壁の文字と張り紙の書き手 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0682 | WW-U-0613 | グールの意識 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0683 | WW-U-0613 | 国の外への感染 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0684 | WW-U-0613 | 魔法使いの男が本物を求めた動機 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0685 | WW-U-0614 | 狩りの人々がいつ、どう故郷の滅びを知るか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0686 | WW-U-0614 | 薬の行方 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0687 | WW-U-0614 | 兵士たちが狩りの人々を見つけるか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0688 | WW-U-0614 | 大狐の移動と、まだ襲われていない村 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0689 | WW-U-0614 | 〈確認しておきたいこと〉の中身 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0690 | WW-U-0614 | 故郷の村の名 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0691 | WW-U-0615 | 三つ目の掟の文面 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0692 | WW-U-0615 | 猫の昔の名と、子猫に付けた名 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0693 | WW-U-0615 | 黒い子猫は生まれ変わりか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0694 | WW-U-0615 | 別れた猫のその後と〈最期〉 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0695 | WW-U-0615 | 〈戻るという約束〉の国はどこか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0696 | WW-U-0615 | 猫を拒む体質と、猫を避けるという予定は後に言われるか | CLOSED_BY_LATER_DISCLOSURE (name tier; WW-R-2406, 2026-12-23) | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E 追記 — WW-TX-0006（2026-12-23）：第六巻第六章で、語り手は「私はネコがだめな体質」〔V06 s028.b0192〕と言い、猫のそばでくしゃみをする〔V06 s028.b0177–0178〕。問いの前の半分（体質が後に言われるか）には、名の段で同じ名の語り手について、答えの候補が出る（WW-X-1814）。後の半分（猫を避けるという予定）には、触れる文がない。第三巻で出された答えの案は、同じ一回の出来事かが決まらないので取り下げられた。ここでは、出来事の同一を使わず、体質が言われることだけを使う。OPEN のまま。 Added — WW-TX-0008 (2026-12-23): in V08 the bearer of the same name tells that the reaction is gone 〔V08 s014.b0397–0399〕 and that from now on she can do without caution 〔V08 s025.b0015〕. Whether she is the one who made the plan in V02 stays open at the journey tier; whether the loss lasts is WW-OE-2406. |
| WW-OE-0697 | WW-U-0615 | 人々は猫が喋ることを知っていたか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0698 | WW-U-0615 | 〈一番の理由〉のほかの理由 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0704 | WW-U-0615 | 入国の門の兵士と、脱出の時の門番は同じ人か | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0699 | WW-U-0616 | 次の国 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0700 | WW-U-0616 | プロローグとエピローグの間の時と、間に入る章 | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
| WW-OE-0901 | WW-U-0901 | 助言の意図と結びの〈そういう意味〉が指すもの | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0902 | WW-U-0901 | 返却の動機 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0903 | WW-U-0901 | 語り手が後日をどこで、どれだけ後に知ったか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0904 | WW-U-0901 | 後日のウェイトレスと女性の同一、女性の満足、状態の持続 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0905 | WW-U-0901 | 決まり文句の出どころの〈近くの国〉 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0906 | WW-U-0902 | ほかの国民は夢に留まることを選んだのか、悪魔が一方的に奪ったのか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0907 | WW-U-0902 | 予言の滅びと全滅の関係、〈閉じる〉の指す先 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0908 | WW-U-0902 | シャルロッテの行き先とその後 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0909 | WW-U-0902 | 悪魔の正体（外の存在か分身か）と、ほかの土地での活動 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0910 | WW-U-0902 | 去った国民のその後 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0911 | WW-U-0902 | シャルロッテが夢を断った動機 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0912 | WW-U-0903 | 語り手がアンケートに何を書いたか、記事のどこまでがそれに由来するか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0913 | WW-U-0903 | 語り手の怒りの対象 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0914 | WW-U-0903 | 改変の目的と、国の人々が外に出ない理由 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0915 | WW-U-0903 | 遠くの席の店員がだれか、帽子を深く被った理由 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0916 | WW-U-0903 | 記事の国が実際にどんな国か | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0917 | WW-U-0903 | 語り手のこの後 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0918 | WW-U-0904 | 道の上の区間で実際に何が起きたか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0919 | WW-U-0904 | 男たちのその後と、強いられていたか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0920 | WW-U-0904 | ローズマリーへの罰と改心の実態 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0921 | WW-U-0904 | 果たさなかった二度目の踏みへの村の反応と、酒の売り上げの行方 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0922 | WW-U-0904 | 枠の語り手はだれか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0923 | WW-U-0904 | 語り手が騒ぎを仕向けたか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0924 | WW-U-0904 | 村が初めから来訪する娘に踏ませるつもりだったか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0925 | WW-U-0904 | 老人が少年に実際に何を語ったか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0926 | WW-U-0905 | 罠は渡す時点から計画されていたか、後から計略と称したか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0927 | WW-U-0905 | 大量のパンの残りの行方 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0928 | WW-U-0905 | 村の困りごとの真偽と、村での薬の使われ方 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0929 | WW-U-0905 | 師匠が弟子に何を言うか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0930 | WW-U-0905 | 薬の残りと、その後の利用 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0931 | WW-U-0906 | スイーツの国での悪女騒ぎと誘拐の嫌疑のその後 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0932 | WW-U-0906 | サビーネの帰国の経緯と、家出に対する彼女の国の反応 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0933 | WW-U-0906 | 語り手が王宮に招かれた理由と、お礼の約束との関係 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0934 | WW-U-0906 | 交渉相手の〈近くの国〉はスイーツの国か | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0935 | WW-U-0906 | 果物売りの子供たちの実態とその後 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0936 | WW-U-0906 | サビーネの計画（スイーツ本と訳アリの材料）の成否 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0937 | WW-U-0906 | 〈有り金の大半〉の字義が偽りか、少額の積み重ねで両立するか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0938 | WW-U-0906 | 最後の〈普通ですね〉は同意か、文字どおりの評価か | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0939 | WW-U-0906 | サビーネの一年後の結論の源 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0940 | WW-U-0907 | 杖が戻った原因 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0941 | WW-U-0907 | 杖は本当に折られたか、語り手の受けとめと杖の替え | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0942 | WW-U-0907 | 人にされた物たち、魔法と研究資料のその後 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0943 | WW-U-0907 | 受け手の名と、母か父か | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0944 | WW-U-0907 | 破門は撤回されたか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0945 | WW-U-0907 | 放っておけの根拠と、予言が介入なしに成就したか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0946 | WW-U-0908 | ベンチの生き物の正体と、ノールドの妻の生死 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0947 | WW-U-0908 | ノールドのその後と、最後のベンチが冒頭のベンチか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0948 | WW-U-0908 | 〈向こうは今年で十年目だそうですよ〉が何を指すか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0949 | WW-U-0908 | 向こうの国が魔女たちの返還と和解の申し込みをどう受けとめるか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0950 | WW-U-0908 | 言葉のない生き物と住人がどうやって赦し合ったか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0951 | WW-U-0908 | ノールドの〈十数年〉と〈十年〉の揺れ | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0952 | WW-U-0908 | 〈興味本気〉〈協調〉は誤植か意図的な表記か | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0953 | WW-U-0908 | 花びらの銃が呪いを解いたのか、期限で解けたのか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0954 | WW-U-0908 | 語り手がノールドのことをセリアルの誰かに伝えたか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0955 | WW-U-0908 | 戦争の原因と、向こうの国が二度と攻めなかった理由 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0956 | WW-U-0909 | ほうきの〈──どうか、助けてくださいませ〉の目的語 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0957 | WW-U-0909 | 門を出ると正気に戻る理由 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0958 | WW-U-0909 | 修理場の人々と老人のその後 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0959 | WW-U-0909 | 巨人の破壊の後の物たちと〈古い国の跡〉 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0960 | WW-U-0909 | 物の国の変化の原因 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0961 | WW-U-0909 | 本が倒れたイレイナに何をしたか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0962 | WW-U-0909 | 〈数日の間お休みしていた旅人稼業〉と〈数週間〉の関係 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0963 | WW-U-0909 | 〈その魔法を自分の所有物に使うことはありませんでした〉の範囲と、第七章の杖 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E Added — WW-TX-0007 (2026-12-23): In V07 chapter 8 the teacher of the serial says that she ordinarily talks with things of her own to pass the time 〔V07 s032.b0054〕. Whether this is a habit begun after the words of V03 or the habit of another 〈私〉 (“I”) remains undecided (WW-X-2122 is undecided). Stays OPEN. |
| WW-OE-0964 | WW-U-0909 | 〈声は届かないものです〉という理由づけ | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E 追記 — WW-TX-0006（2026-12-23）：第六巻第四章で、人の姿のほうきは、物の声は家主に届かないと書き〔V06 s022.b0064〕、すぐ後で、届いているのかもしれないと言い〔V06 s022.b0066〕、また、届かないと書く〔V06 s022.b0069〕。向きは物から人へである。章の終わりでは、語り手が、元の姿のほうきに声に出して頼む〔V06 s022.b0206〕。返事はない。届くかどうかは決まらない。OPEN のまま。 |
| WW-OE-0965 | WW-U-0909 | ほうきが再び人の姿で話すか、〈相棒〉と呼ばれるか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E 2026-12-23、WW-CP-01：WW-X-1221（中）が立つ場合の候補は、人の姿で話すほうき〔V04 s025.b0262〕（WW-R-9072）。OPEN のまま 追記 — WW-TX-0006（2026-12-23）：後の巻の候補：第四巻第九章と第十章（WW-X-1221）に加えて、第六巻第四章〔V06 s020.b0030–0041〕。人の姿で話すという半分は、WW-X-1811 が保たれる時だけ答えられる。〈相棒〉という呼び名は、第六巻でほうきに使われない（語で探した）。OPEN のまま。 Added — WW-TX-0007 (2026-12-23): In V07 the broom does not speak. The place where the teacher says that she talks with things of her own 〔V07 s032.b0054〕 does not name the broom either. Stays OPEN. |
| WW-OE-0966 | WW-U-0909 | 物たちが運び出されることを救いと受けとめたか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0967 | WW-U-0909 | ほうきの話し方は台本に由来するか、イレイナが予想して台本を書いたか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E 追記 — WW-TX-0006（2026-12-23）：第六巻第四章のほうきは、台本のない用事で、同じ自称と文末で話し、日記も同じ調子で書く〔V06 s020.b0029–0030〕〔V06 s022.b0192–0193〕。同じほうきなら（WW-X-1811、中）、話し方は台本だけに由来するのではない。OPEN のまま。 |
| WW-OE-0968 | WW-U-0909 | 黒丸の規則の言い方 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0969 | WW-U-0910 | 申し出の結果 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0970 | WW-U-0910 | 金貨の数と、語られない取り立て | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0971 | WW-U-0910 | 冒頭の怯えは演技か実際か | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0972 | WW-U-0910 | 計略は初めからか、噂を見て後から思いついたか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0973 | WW-U-0910 | 〈倍は稼げます〉と〈秘密です〉が何を指すか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0974 | WW-U-0910 | 男の身の上の後半（聞き流された部分）の信頼度 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0975 | WW-U-0910 | 本文は排除を批判するのか、笑いの材料にするのか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0976 | WW-U-0911 | 魔女になった年（十四）と第一巻の経歴 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0977 | WW-U-0911 | セレナの虐待の申告の真偽 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0978 | WW-U-0911 | Ｂの世界でセレナと両親がどうなったか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0979 | WW-U-0911 | 演劇の叔父の実在 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0980 | WW-U-0911 | 記憶を失ったエステルのその後 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0981 | WW-U-0911 | 非開示の理由と〈今は、もう〉 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0982 | WW-U-0911 | 指輪を外す遅れが結果を変えたか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0983 | WW-U-0911 | 地の文の名の取り違え二か所（誤記の疑い、高い | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0984 | WW-U-0911 | 両親を連れ出す計画の会話は想定の台本か実際の会話か | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0985 | WW-U-0911 | 結びの〈白い〉家々の意味 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0986 | WW-U-0911 | Ａの世界の過去の真相がロストルフで知られるか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0987 | WW-U-0912 | 右側の役人への〈魔法の言葉〉（向こう側に既に多くの旅人の跡があった）の真偽 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0988 | WW-U-0912 | 発案者、師匠、ニケ、イレイナの母の同一性 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0989 | WW-U-0912 | 〈マイラブリーエンジェル〉の照応 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0990 | WW-U-0912 | 瓦礫の〈イレ〉の書き手 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0991 | WW-U-0912 | 〈魔法統括協会〉と〈魔法統括教会〉の表記 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E 追記 — WW-TX-0006（2026-12-23）：第六巻第六章でも、二つの表記が隣り合う。プリシラの台詞は〈魔法統括教会〉〔V06 s028.b0064〕、すぐ後の地の文は〈魔法統括協会〉〔V06 s028.b0065〕と書く。この巻のほかの所は、役人の台詞も地の文も〈協会〉と書く〔V06 s026.b0090〕〔V06 s026.b0092–0093〕〔V06 s028.b0168〕〔V06 s028.b0298〕〔V06 s030.b0019〕。〈教会〉はこの一度だけである。話す人で分けているのか、誤記なのかは、この二行からは決まらない。OPEN のまま。 |
| WW-OE-0992 | WW-U-0912 | 統合後の国の行方 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0993 | WW-U-0912 | サヤが自分の提案の結果を知るか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0994 | WW-U-0912 | 撤去の原因 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0995 | WW-U-0913 | 会場の脅しは犯人を釣り出す策か、怒りか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0996 | WW-U-0913 | 前夜に切られた髪の人形が翌日には出品されていた方法 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0997 | WW-U-0913 | 出品者も購入者も匿名のはずなのに、司会が〈切り裂き魔からの出品〉と宣伝できた理由 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0998 | WW-U-0913 | 他の被害者の髪がどうなったか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0999 | WW-U-0913 | 〈死刑よりもえぐい罰〉とサヤの行為の中身 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-1000 | WW-U-0913 | シーラとの再会、サヤがイレイナを追うか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-1001 | WW-U-0913 | 犯人の魔女の自称の真偽 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-1002 | WW-U-0914 | 他の〈私〉は本物か偶像か | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-1003 | WW-U-0914 | 巻（作中の本〈魔女の旅々〉）は多くのイレイナの日記の本か | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E Added — WW-TX-0008 (2026-12-23): she has a diary, some volumes long 〔V08 s034.b0228–0230〕. No title is given. State unchanged. |
| WW-OE-1004 | WW-U-0914 | 再現された街はだれの記憶か | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-1005 | WW-U-0914 | 追い出された他の私たちのその後と目覚め | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-1006 | WW-U-0914 | 短髪の私が髪を取り戻すか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-1007 | WW-U-0914 | 悪魔の今後と、語り手が止めない理由 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-1008 | WW-U-0914 | 〈どこぞの誰かの消し去りたい恥ずかしい過去の過ち〉の指す人 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-1009 | WW-U-0914 | 和解は語り手の解釈によるか、力尽きたことによるか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-1010 | WW-U-0914 | 眠る前の記憶 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-1011 | WW-U-0914 | 第十四章の誤記の疑い | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-1012 | WW-U-0914 | 〈物価を上げてる国では占い師の振り〉の指す旅（第一巻第四章が候補、中 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-1201 | WW-U-1201 | 記憶が戻った同行者が廃墟と約束を思い出したか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1202 | WW-U-1201 | 故郷の〈霞のように存在が空虚〉の意味と、語り手の情報源 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1203 | WW-U-1201 | 第一章の時の位置（第八章・第九章との前後）と、夏の手がかりと春の旅の緊張 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1204 | WW-U-1201 | 〈しばらくは〉忘れないという答えの対象と動機（四つの読み） | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1205 | WW-U-1202 | 毒は意図か習慣か | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E Added — WW-TX-0008 (2026-12-23): in V08 she vomits after coffee in several cafés, and no medicine is mentioned 〔V08 s020.b0036–0038〕〔V08 s020.b0054〕; once the smell of a poison is the cause 〔V08 s022.b0088–0090〕. State unchanged. |
| WW-OE-1206 | WW-U-1202 | ユーリィは依頼が作り事で解雇が芝居だったと悟ったか、魔女と父の協力を知ったか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1207 | WW-U-1202 | ボスが娘の成長を見届けられないという理由 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E 2026-12-23、WW-CP-01：本人が言うのは、この世界が汚れていることと、だから離れたいのかと言われて認めることまで。候補に行の支えはない（WW-R-9079）。OPEN のまま |
| WW-OE-1208 | WW-U-1202 | ボスの昔の灰色の髪の魔女はだれか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1209 | WW-U-1202 | サヤがハンカチと封筒から何を悟ったか、その後どうするか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E 文の限りは WW-R-9076（2026-12-23） |
| WW-OE-1210 | WW-U-1202 | 最後の〈ゲロ吐いた〉の主語と原因 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1211 | WW-U-1202 | 語り手が引き受けた理由と報酬、翌朝の来訪が予定どおりだったか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1212 | WW-U-1203 | サヤが第一の場面のきのこを食べたか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1213 | WW-U-1203 | 第三章はどの時期、どの国のことか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1214 | WW-U-1204 | マリーを動けるようにしたのは語り手の解除か | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1215 | WW-U-1204 | マリーの口の〈赤黒い液体〉は何か | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1216 | WW-U-1204 | 彼氏はなぜ名探偵の扮装をしたか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1217 | WW-U-1204 | 宿の安さの〈裏〉は何か | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1218 | WW-U-1204 | 名探偵はどこで〈サブカル女〉の呼び名を知ったか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1219 | WW-U-1204 | マリーは本当に別れるか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1220 | WW-U-1205 | 美食家がパーティをやめた理由 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1221 | WW-U-1205 | 語り手は大金を受け取ったか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1222 | WW-U-1205 | 無題の私小説の書き手、中身、見つけた国、語り手が持っていた理由、本のその後 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1223 | WW-U-1205 | 第五章の時の位置 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1224 | WW-U-1206 | 古都ローリアの国民が魚を食べたか、腹を痛めたか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1225 | WW-U-1206 | 手紙の中身と、国王がそれを読んで何をしたか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1226 | WW-U-1206 | ヴィオラの〈おねだり〉の中身と、語り手が同行した理由 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1227 | WW-U-1206 | 住民は沈められた国の子孫か | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1228 | WW-U-1206 | 古都ローリアの魔女は誰で、なぜ国を沈めたか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1229 | WW-U-1206 | 族長とアトリは壁の文字の内容を知ったか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1230 | WW-U-1206 | 最初の衝突の真の原因 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1231 | WW-U-1206 | ヴィオラとアトリのその後 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1232 | WW-U-1207 | アムネシアの状態の原因と、エストの規則との不一致 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1233 | WW-U-1207 | 〈病〉と〈呪い〉の呼び分けの理由（WW-C-1202 の材料） | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1234 | WW-U-1207 | アムネシアが本来魔法使いだったか（能力の欠如か記憶の欠如か） | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1235 | WW-U-1207 | アルベッドの記録に〈灰の魔女イレイナ〉の名で残る拘束と銅貨の迷惑料のその後 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1236 | WW-U-1207 | 結びの〈忘れました〉の意味（からかい、照れ、配慮、第一章との対照） | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1237 | WW-U-1207 | 日記〈魔女の旅々〉と読者の読む語りの関係（E 節） | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E Added — WW-TX-0008 (2026-12-23): one entry of the diary gives as a meeting what V08 chapter 2 tells at length 〔V08 s034.b0230〕 (WW-X-2435, very high). State unchanged. |
| WW-OE-1238 | WW-U-1207 | アムネシアのネックレスの贈り主 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1239 | WW-U-1208 | 最後の頁を誰が書いたか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1240 | WW-U-1208 | アムネシアが夜に最高級の部屋で何を見たか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1241 | WW-U-1208 | 語り手が部屋の日記に何を書いたか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1242 | WW-U-1208 | 村が二人の関係をどう受け取るか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1243 | WW-U-1208 | ラナが二人を男女用の部屋に泊めた理由 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1244 | WW-U-1208 | 語り手が剣を使った金儲けを実行するつもりだったか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1245 | WW-U-1209 | アムネシアがこの件を日記に書いたか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1246 | WW-U-1209 | 翌朝アムネシアは忘れるか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1247 | WW-U-1209 | 手紙の行方と、国がルーデラを悪魔として記念するか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1248 | WW-U-1209 | ルーデラの攻撃の理由と、どの程度の意識を保っていたか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1249 | WW-U-1209 | ルーデラの死のほかに氷を解く方法がなかったか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1250 | WW-U-1209 | エストの汚染の真偽と、今も続くか（第十章で確かめた。追記を見よ） | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1251 | WW-U-1209 | 氷の声が誰の意思か | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1252 | WW-U-1209 | 語り手がほうきを人の姿にした意図 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1253 | WW-U-1209 | アムネシアが手紙のエストの記述をどう受け止めたか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1254 | WW-U-1210 | ほうきが語り手に何を語ったか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1255 | WW-U-1210 | 語り手がアムネシアの殺害を知ったか、推したか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1256 | WW-U-1210 | 記憶の戻ったアムネシアが、ルーデラ殺害と直訴状の差出人を結んだか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1257 | WW-U-1210 | 〈謝らなければならない人〉が誰か、ルーデラの件を含むか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1258 | WW-U-1210 | アヴィリアが姉の報告を退けた時の本心 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1259 | WW-U-1210 | 新聞の照合（傷と刀）がどう作られたか | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1260 | WW-U-1210 | エリミアの刑 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1261 | WW-U-1210 | 地下の研究と汚染の始末、近隣の国への補償 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1262 | WW-U-1210 | アムネシアの新しい故郷と、約束の手紙 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E Added — WW-TX-0008 (2026-12-23): アムネシア (Amuneshia) travels with her sister in search of a new home 〔V08 s022.b0017〕 and looks for short work 〔V08 s022.b0042〕; none is found or named. State unchanged. |
| WW-OE-1263 | WW-U-1210 | ネックレスの〈親愛なるアムネシアへ〉の贈り主（刑の小道具か贈り物か） | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1264 | WW-U-1210 | 刑の文言の〈一日おき〉と、観察される毎日の喪失（CONTRADICTION、弱い） | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1265 | WW-U-1210 | 〈大好き〉の範囲（友情か恋愛か、本文は区別しない） | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1266 | WW-U-1210 | 国民のアヴィリアが記憶の保持の願いに含まれた理由（国民は消されないという第七章の文言との関係） | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
| WW-OE-1501 | WW-U-1501 | 古民家はだれの家か、語り手がなぜそこにいるか | PARTLY_ADDRESSED | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E。WW-R-1514 |
| WW-OE-1502 | WW-U-1501 | 聞き手はだれで、なぜ旅の話を聞きたがるか | PARTLY_ADDRESSED | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E。WW-R-1514 |
| WW-OE-1503 | WW-U-1501 | 枠の宣言がどの章にまで及ぶか | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1504 | WW-U-1501 | アムネシアとの別れから枠の秋までの時の長さ | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1505 | WW-U-1502 | 果たし状の後に何があったか | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1506 | WW-U-1502 | 恋文の書き手と届いた理由（第三章で書き手が明かされる） | PARTLY_ADDRESSED | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E。WW-R-1524 |
| WW-OE-1507 | WW-U-1502 | 帽子の前の着用者のその後 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1508 | WW-U-1502 | 帽子と魔法なしで鳩が郵便を担えるか | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1509 | WW-U-1503 | 大怪盗の本名と宛先の名。住所の出所の揺れを含む | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1510 | WW-U-1503 | 感謝の声の話者 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1511 | WW-U-1503 | 国の統治のこれからと、元国王や兵士から語り手への咎め | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1512 | WW-U-1503 | 連れ出しは告白の日の続きか、パレードの日か | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1513 | WW-U-1503 | 同じ恋文の二つの版の差 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1514 | WW-U-1503 | 王女の髪を切った経緯 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1515 | WW-U-1503 | 予告された未来：クチナシへの手紙、真相を語る日、王女の帰還 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1516 | WW-U-1504 | 師匠の娘はだれか〔外部知識の混入の疑い〕 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1517 | WW-U-1504 | 師匠の名と現在 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1518 | WW-U-1504 | 今日は何の日か | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1519 | WW-U-1504 | 師匠の課題とナイフの教えの意図 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1520 | WW-U-1504 | シーラの唾は陽動か素行か | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1521 | WW-U-1504 | ダッシュだけの台詞と、背中の震えの主 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1522 | WW-U-1504 | イレイナがこの国でサヤの話をした訪問（サヤの名が出たとは書かれない） | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E 注（2026-12-23、WW-CP-01、WW-R-9035）：第一の読みは V01 第十四章の滞在〔V01 s031.b0048–0049〕。OPEN のまま。 |
| WW-OE-1523 | WW-U-1504 | 島国の返信は逐語の文面か、語り手の戯画的な要約か | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1524 | WW-U-1505 | 好き放題と詐欺的行為の中身、だれが損をしたか | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1525 | WW-U-1505 | 話をしましょうという語りかけはだれに向くか。第一章の枠との関係 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1526 | WW-U-1505 | この話の時。時を決める語も季節の語もない | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1527 | WW-U-1506 | 冒頭の三人称の区間の語り手 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1528 | WW-U-1506 | 噂の出所 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1529 | WW-U-1506 | 最後の区間の時と場所 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1530 | WW-U-1506 | ロザミアが交流をどう知ったか | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1531 | WW-U-1506 | アヴィリアの赤面の理由（語り手が伏せる） | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E 2026-12-23、WW-CP-01：別冊の証拠の二つ目は WW-R-9057 が外す。 |
| WW-OE-1532 | WW-U-1507 | 元の管理者が語り手を送った意図 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1533 | WW-U-1507 | だれかが男に危険を告げたか | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1534 | WW-U-1507 | 語り手が真相を知った後、男に知らせたか | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1535 | WW-U-1507 | 案内板を折った者 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1536 | WW-U-1507 | 男の生死 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1537 | WW-U-1507 | 語り手の曝露 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1538 | WW-U-1507 | 屋敷をだれが任せたか（任されたと奪われた） | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1539 | WW-U-1508 | 没収された財布と水晶は返されたか | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1540 | WW-U-1508 | 語り手は領主にアネモネの正体を告げたか | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1541 | WW-U-1508 | アネモネは正体を明かし、街の人と暮らすか | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1542 | WW-U-1508 | 結びの〈何も見えない〉の意味 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1543 | WW-U-1508 | 去った日の朝の区間の時（対話の前の朝が有力、日付の変わった後の朝が対抗）と、対決の後の予言者 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1544 | WW-U-1508 | 人質の件の後に予言者が毎日現れるようになった理由。語り手の魔法を光景として見ていたか | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1545 | WW-U-1508 | 兵と毒の話と、感謝のふりの慣習の時の関係。誇張か、態度の移りか | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1546 | WW-U-1508 | 人質の件の自己成就（HYPOTHESIS、中） | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1547 | WW-U-1508 | 指名手配が会う準備になる理由 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1548 | WW-U-1509 | フランの師匠の名と、作者、母との同一は本巻で名指されない〔外部知識の混入の疑い〕 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E Added — WW-TX-0008 (2026-12-23): the girl フラン finds the travelling witch like イレイナ, who denies it three times 〔V08 s034.b0336–0339〕〔V08 s034.b0378〕; no name is given (WW-OE-2426). State unchanged [suspected outside knowledge]. |
| WW-OE-1549 | WW-U-1509 | 頭領は第四章の首領と同じ人か。年を取らない描写 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1550 | WW-U-1509 | 箱を開けた時の朦朧の原因と、語り手が煙で平常心を保てた理由 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1551 | WW-U-1509 | 地の文へのサヤの応答は、語りの水準の越境か、声に出した言への応答か | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1552 | WW-U-1509 | ミナの秘密がサヤに知られるか、姉妹の今後。ミナ自身の理由 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1553 | WW-U-1509 | 盗まれた金の行方 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1554 | WW-U-1509 | シーラの月のブローチの意味 | CLOSED_BY_LATER_DISCLOSURE（答えは前の巻にある。WW-R-9082、2026-12-23） | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E 2026-12-23、WW-CP-01：協会に登録した人の印（〔V02 s022.b0057〕〔V02 s022.b0160〕。シーラは協会で働く〔V05 s019.b0062〕。WW-R-9082） |
| WW-OE-1555 | WW-U-1509 | 頭領の身体に直接聞いたことの中身 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1556 | WW-U-1509 | 島国の返信の書き手と、毎回の中身 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-1557 | WW-U-1509 | シーラは箱の危険を知ってサヤを先に行かせたか | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
| WW-OE-9001 | WW-U-0314、WW-U-0611、WW-U-1504 | フランはいつ、どこの学校の先生になり、書きながらの旅はどこに入るか | OPEN | [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 4 節の項目 1 |
| WW-OE-1801 | WW-U-1801 | 二人一組の規則の狙い | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1802 | WW-U-1801 | 亀裂がいつ、どのようにできたか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1803 | WW-U-1801 | シェリーへの制裁の中身 | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1804 | WW-U-1801 | 母の治療の結果 | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1805 | WW-U-1801 | 母が顔を曇らせ、目を伏せた訳 | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1806 | WW-U-1801 | ドロシーは細工を知るか、察したか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1807 | WW-U-1801 | イレイナが券を買った時 | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1808 | WW-U-1802 | 耳打ちの中身と、母の本心 | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1809 | WW-U-1802 | 母が新しい仕事について行くか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1810 | WW-U-1802 | 男の新しい職と、前に襲われた人がいたか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1811 | WW-U-1803 | 夫婦の間柄と、涙の演説の本心 | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1812 | WW-U-1803 | ローリーの目的 | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1813 | WW-U-1803 | ネックレスの商いは本当か、撮らせるための芝居か | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1814 | WW-U-1803 | 薬の筋を、だれがいつ打ち合わせたか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1815 | WW-U-1803 | 選挙までの日数 | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1816 | WW-U-1803 | 語り手は、マシューが今も指示を求めていることを知るか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1817 | WW-U-1804 | 誤解が解けた場面 | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1818 | WW-U-1804 | ほかの病人に薬が渡ったか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1819 | WW-U-1804 | 元の姿のほうきが、イレイナの声を聞いたか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1820 | WW-U-1804 | 日記はだれの帳面か | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1821 | WW-U-1805 | 魔女が来た日の会話と意図 | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1822 | WW-U-1805 | 殺し方 | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1823 | WW-U-1805 | ジュリオは、イレイナの否みを信じたか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1824 | WW-U-1805 | イレイナが森に入った訳 | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1825 | WW-U-1805 | イレイナが墓の人に気づいた時 | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1826 | WW-U-1805 | ユースティアの身分 | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1827 | WW-U-1806 | プリシラは、出会いの時に相手が遣わされた魔女だと知っていたか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1828 | WW-U-1806 | 路地の罰の中身 | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1829 | WW-U-1806 | マッチの中毒の人々はどうなったか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1830 | WW-U-1806 | 作り直した薬は、だれがいつ使うか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1831 | WW-U-1806 | 黒丸の三人称の語り手はだれか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1832 | WW-U-1806 | プリシラは薬の金を返したか、説教は効いたか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1833 | WW-U-1807 | 初めの嘆きは、本気か、聞かせるためか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1834 | WW-U-1807 | サキュバスたちは、捜している魔女を見つけるか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1835 | WW-U-1807 | イレイナは、普段からこの手口を使うか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1836 | WW-U-1807 | 男は、自分を何と呼ぶか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1837 | WW-U-1808 | 二日目に何があったか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1838 | WW-U-1808 | セラの手伝いは、一か月前からか、一週間前からか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1839 | WW-U-1808 | 母を喜ばせたいという理由は、母に伝わったか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1840 | WW-U-1808 | ヴィヴィアンの責めと、セラの体はどうなるか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E Added — WW-TX-0007 (2026-12-23): In V07 chapter 9 ヴィヴィアン seven years earlier, as a member of the teaching staff, makes the student withdraw and fights 〔V07 s035.b0187–0192〕 (WW-X-2125, confirmed). Whether she was held to account, and what became of セラ (Sera), is not written. Stays OPEN. |
| WW-OE-1841 | WW-U-1808 | 学園の差は変わるか | PARTLY_ADDRESSED (WW-R-2121, 2026-12-23) | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E Added — WW-TX-0007 (2026-12-23): At the academy seven years later the two courses are a thing of the past 〔V07 s027.b0067〕. The rule on expulsion remains 〔V07 s027.b0056〕. How the difference ended, and who changed it, is not written. That the courses became one answers only the difference in the institution; what became of the students' looking down on one another is not found in the serial. |
| WW-OE-1842 | WW-U-1808 | セラはどの道に進むか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1843 | WW-U-1808 | 数年前に着た制服は、どこのものか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1844 | WW-U-1808 | 若返りの薬は残っているか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-2101 | WW-U-2101 | The narrator's name | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2102 | WW-U-2102 | When シャロン noticed the help | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2103 | WW-U-2102 | What was done about the stolen clothes, and whether the country learns the truth | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2104 | WW-U-2102 | Whether the robbers stopped | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2105 | WW-U-2102 | What シャロン does when she is next asked | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E Added — WW-TX-0008 (2026-12-23): she lets herself be flattered into a commission 〔V08 s020.b0130–0136〕. Whether that is later than V07 chapter 2 is open (WW-T-2408). State unchanged. |
| WW-OE-2106 | WW-U-2103 | Whether the cures worked | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2107 | WW-U-2103 | The reason why the people of the village died | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2108 | WW-U-2103 | The king's reaction, how the war went, the people turned to stone | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2109 | WW-U-2103 | When the two learned of each other's research | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2110 | WW-U-2104 | Who the master is [suspected outside knowledge] | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E Added — WW-TX-0008 (2026-12-23): the name of フラン's master is withheld again 〔V08 s034.b0570〕. State unchanged [suspected outside knowledge]. |
| WW-OE-2111 | WW-U-2104 | How イレイナ came to know the origin of the statue | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2112 | WW-U-2104 | サヤ's reputation, and what became of the statue | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2113 | WW-U-2104 | The statue's original face | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2114 | WW-U-2105 | The man's end | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2115 | WW-U-2105 | The boys born in the village | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2116 | WW-U-2105 | The old woman at the stall and the meat | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2117 | WW-U-2105 | Whether イレイナ thought of letting the man know | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2118 | WW-U-2105 | What became of the women who left the village | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2119 | WW-U-2106 | Whether ルシェーラ wished for the human body, and whether she forgave | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2120 | WW-U-2106 | The side of the people who were harmed | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2121 | WW-U-2106 | Whether ルシェーラ, too, is of mixed parentage | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2122 | WW-U-2106 | The reason why the narrator did not take her there directly | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2123 | WW-U-2106 | The difference between the life spans of the two | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2124 | WW-U-2107 | Who dropped the watch | CLOSED_BY_LATER_DISCLOSURE (WW-R-2120) | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E. WW-X-2129 |
| WW-OE-2125 | WW-U-2107 | The rescuer of seven years earlier | CLOSED_BY_LATER_DISCLOSURE (WW-R-2118) | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E. WW-X-2127 |
| WW-OE-2126 | WW-U-2107 | Where the golem of seven years earlier came from | CLOSED_BY_LATER_DISCLOSURE (WW-R-2119) | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E. WW-X-2128 |
| WW-OE-2127 | WW-U-2107 | The reason why リナリア knows, and the reason why she asks | PARTLY_ADDRESSED | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E. Part of the answer is in chapter 8 〔V07 s030.b0069–0083〕 |
| WW-OE-2128 | WW-U-2108 | Why the teacher is teaching at this academy | CLOSED_BY_LATER_DISCLOSURE | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E. The answer is in her own narration in chapter 10 〔V07 s036.b0098–0104〕 |
| WW-OE-2129 | WW-U-2108 | Whether the warning about the sand was passed on to the academy | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2130 | WW-U-2108 | Whether chapter 6 comes before or after the serial | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2131 | WW-U-2109 | Whether リナリア noticed that the girl she saved is アルテ | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2132 | WW-U-2109 | Whether it is right to send the disaster to the past | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2133 | WW-U-2109 | The discrepancy between the teacher's words that it is hard to believe and what she heard seven years earlier | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2134 | WW-U-2109 | Whether ヴィヴィアン is at the academy seven years later | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2135 | WW-U-2109 | The discrepancy of season between the two volumes | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2136 | WW-U-2110 | Where the second watch went | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2137 | WW-U-2110 | Whether the disaster could have been prevented | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2138 | WW-U-2110 | Whether the two noticed that they themselves made the beginning | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2139 | WW-U-2110 | What the teacher's seven years of travelling contained | OPEN | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) E |
| WW-OE-2401 | WW-U-2401 | Who the two persons are | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E. Chapter 7 makes both persons probable, WW-X-2401 (very high) and WW-X-2402 (high); neither is confirmed |
| WW-OE-2402 | WW-U-2401 | In what sense the days together began on this day | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2403 | WW-U-2402 | Why マトリシカ cannot die | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2404 | WW-U-2402 | Whether she visits the old woman, and whether she stops harming herself | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2405 | WW-U-2402 | Whether the statue is removed and the pond recovers | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2406 | WW-U-2402 | Whether イレイナ's reaction to cats is gone for good | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2407 | WW-U-2402 | Whether and how マトリシカ agreed, and when the plan was formed | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2408 | WW-U-2403 | Whether the arrested merchant is the one the official awaits, and what became of him | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2409 | WW-U-2403 | Why the East does not tell, and what イレイナ thinks of the answer | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2410 | WW-U-2404 | Whether サヤ and アムネシア learn that their witch bears one name, and why neither asks | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2411 | WW-U-2404 | Why サヤ's hat seems familiar to ユーリィ | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2412 | WW-U-2404 | What became of the injured | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2413 | WW-U-2404 | Whether サヤ or the Association learns what the shot did | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2414 | WW-U-2405 | Why she still speaks of the rejecting constitution as hers | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2415 | WW-U-2405 | What ミスティ is charged with | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2416 | WW-U-2405 | Whether anything follows for the guests | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2417 | WW-U-2405 | Whether and of whom アヴィリア is jealous | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2418 | WW-U-2405 | Whether ココ learns of the disguise | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2419 | WW-U-2405 | ミスティ's motive and penalty | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2420 | WW-U-2406 | What becomes of the traveller, her name and her eye | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2421 | WW-U-2406 | What the parents are told, and whether they learn of the exchange | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2422 | WW-U-2406 | Whether the sister at home understood the address at the table | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2423 | WW-U-2406 | Whose wish the last request is | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2424 | WW-U-2406 | How the traveller remembers the childhood as herself | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2425 | WW-U-2406 | Whether the life she took has given the sister at home what she wanted | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2426 | WW-U-2407 | Name of the travelling witch and her relation to イレイナ [suspected outside knowledge] | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2427 | WW-U-2407 | What became of the people of ビエラ | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2428 | WW-U-2407 | Whether the sacrifices had any effect | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2429 | WW-U-2407 | When and to whom the opening is told | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2430 | WW-U-2407 | Cause of the passage and of the return | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2431 | WW-U-2407 | Why フラン kept silent towards her pupil | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2432 | WW-U-2407 | Which account of フラン's beginnings holds | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2433 | WW-U-2407 | The diary's friend and the adventurer who frees slaves | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2434 | WW-U-2407 | The witch and the mage seen near the gate | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2435 | WW-U-2407 | How far the two travel together | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2436 | WW-U-2407 | “A way of not going back to the past” | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2437 | WW-U-2407 | Where the bones are | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2438 | WW-U-2407 | Whether the comet is gone | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |
| WW-OE-2439 | WW-U-2407 | Whether フラン used what she had read in the diary | OPEN | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) E |

Rows WW-OE-0601 to WW-OE-0704: state at the end of WW-MAIN-V02 (s038), 2026-12-21. These are their first states, so no `WW-R` row stands behind them; all are recorded as `OPEN`. The V01 endpoints above keep their 2026-12-13 states: where a V02 unit bears on one of them (WW-OE-0488, 0489, 0490), the route is the V02 edge or annex row named in the V02 reading, and the state is not changed here.

Rows WW-OE-0901 to WW-OE-1012: state at the end of WW-MAIN-V03 (s037), 2026-12-21. These are their first states, so no `WW-R` row stands behind them; all are recorded as `OPEN`. The rows of V01 and V02 above keep their states: where a V03 unit bears on one of them, the route is the V03 edge or annex row named in the V03 reading. WW-OE-0696 and WW-OE-0655 in particular stay as they were (WW-X-0963, 0988); the review withdrew the proposed answer to WW-OE-0696.

Rows WW-OE-1201 to WW-OE-1266: state at the end of WW-MAIN-V04 (s036), 2026-12-21. These are their first states, so no `WW-R` row stands behind them; all are recorded as `OPEN`. Where a later V04 unit bears on a V04 endpoint, the annex row carries a later addition (追記) and the state is still recorded as `OPEN`. The rows of V01 to V03 above keep their states: where a V04 unit bears on one of them (WW-OE-0988, 1000, 1003), the material is recorded in WW-R-1201, 1203 and 1204 of the [evidence register](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER.md), which change no state.

Rows WW-OE-1501 to WW-OE-1557: state at the end of WW-MAIN-V05 (s034), 2026-12-23. These are their first states. Three are recorded as `PARTLY_ADDRESSED` because a later chapter of the same volume answers one part of the question and the reviewer confirmed the edge that carries the answer: WW-OE-1501 and 1502 (whose house, and who the listener is; WW-R-1514) and WW-OE-1506 (who wrote the second letter; WW-R-1524). The rest of each of the three stays open; all others are `OPEN`. The rows of V01 to V04 above keep their states: where a V05 unit bears on one of them (WW-OE-0306, 0466, 0491, 0988, 1003, 1262), the material is recorded in WW-R-1502 to 1506 of the [evidence register](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER.md), which change no state.

Rows WW-OE-1801 to WW-OE-1844: state at the end of WW-MAIN-V06 (s042), 2026-12-23. These are their first states, so no `WW-R` row stands behind them; all are recorded as `OPEN`. The rows of V01 to V05 above keep their states: where a V06 unit bears on one of them (WW-OE-0696, 0964, 0965, 0967, 0991), a dated addition stands in its Routes cell and closes nothing. The full list of the earlier rows that were looked at is in the [transaction record](transactions/WW-TX-0006/WW_TX_0006_TRANSACTION_RECORD.md).

Rows WW-OE-2101 to WW-OE-2139: state at the end of WW-MAIN-V07 (s042), 2026-12-23. These are their first states. Five questions of chapters 7 and 8 are answered in whole or in part by a later chapter of the same volume. WW-OE-2128 (why the teacher is at the academy) is recorded as `CLOSED_BY_LATER_DISCLOSURE`, because she says it herself in chapter 10, and WW-OE-2127 (how リナリア knows, and why she asks) as `PARTLY_ADDRESSED`. WW-OE-2124, 2125 and 2126 are closed, because the reviewer confirmed the edges that carry the answers (WW-R-2120, 2118, 2119). All others are `OPEN`. WW-OE-1841 of V06 moves to `PARTLY_ADDRESSED`, since WW-X-2119 is confirmed (WW-R-2121); WW-OE-0963, 0965 and 1840 keep their states and have dated additions in their Routes cells. No other earlier row changes its state.

Rows WW-OE-2401 to WW-OE-2439: state at the end of WW-MAIN-V08 (s040), 2026-12-23. These are their first states, so no `WW-R` row stands behind them; all are recorded as `OPEN`. Chapter 7 makes the two persons of WW-OE-2401 probable, but the edges that would carry the answer (WW-X-2401, 2402) are not confirmed.

## Knowledge and evidence routes

| Volume | Annex knowledge table | Annex evidence table |
|---|---|---|
| WW-MAIN-V01 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) C（WW-K-0301〜0516） | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) J（WW-E-0301〜0597） |
| WW-MAIN-V02 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) C（WW-K-0601〜0663） | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) J（WW-E-0601〜0814） |
| WW-MAIN-V03 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) C（WW-K-0901〜0956） | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) J（WW-E-0901〜1057） |
| WW-MAIN-V04 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) C（WW-K-1201〜1229） | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) J（WW-E-1201〜1305） |
| WW-MAIN-V05 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) C（WW-K-1501〜1535） | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) J（WW-E-1501〜1617） |
| WW-MAIN-V06 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) C（WW-K-1801〜1832） | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) J（WW-E-1801〜1892） |
| WW-MAIN-V07 | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) C (WW-K-2101 to 2138) | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) J (WW-E-2101 to 2211) |
| WW-MAIN-V08 | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) C (WW-K-2401 to 2435) | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) J (WW-E-2401 to 2449) |

| History ID | Date | Operation | Result |
|---|---|---|---|
| WW-AH-001 | 2026-11-07 | Initialized atlas schemas and segmentation/recurrence gaps | Full local arguments required; zero narrative or recurrence rows |
| WW-AH-002 | 2026-12-11 | Added the routing amendment for the volume register annex | Physical home of unit-local rows changed; schemas' fields unchanged; still zero narrative or recurrence rows |
| WW-AH-003 | 2026-12-13 | Recorded the units, constraints, edges, rules and endpoints of WW-MAIN-V01 (WW-TX-0001) | 14 unit lines; WW-T-0301 to 0314; WW-X-0301 to 0352; 49 rule lines; 191 endpoint lines (none closed); routes to the annex knowledge and evidence tables; schemas and earlier text unchanged |
| WW-AH-004 | 2026-12-21 | Recorded the units, constraints, edges, rules and endpoints of WW-MAIN-V02 (WW-TX-0002) | 16 unit lines; WW-T-0601 to 0638; WW-X-0601 to 0767 (12 SAME_REFERENT_CONFIRMED and 2 SAME_EVENT_RETOLD edges with reviewer dispositions and WW-R-0601 to 0613); 36 rule lines; 104 endpoint lines (all OPEN); routes to the V02 annex knowledge and evidence tables; a dated state line under the administrative table; V01 rows, schemas and earlier text unchanged |
| WW-AH-005 | 2026-12-21 | Recorded the units, constraints, edges, rules and endpoints of WW-MAIN-V03 (WW-TX-0003) | 14 unit lines; WW-T-0901 to 0914; WW-X-0901 to 1008 (108 edges: 9 SAME_REFERENT_CONFIRMED at the name tier and 1 for a kind of invention, 1 SAME_EVENT_RETOLD, with reviewer dispositions and WW-R-0913 to 0923); 37 rule lines; 112 endpoint lines (all OPEN); routes to the V03 annex knowledge and evidence tables; a dated state line under the administrative table; earlier rows and text unchanged |
| WW-AH-006 | 2026-12-21 | Treated the reviewer's second closure addendum on the V03 rows (WW-TX-0003) | Units of WW-X-0914, 0922, 0928, 0943, 0960, 0976 and 0990 mark chapter 14 as the place of the journey-tier condition, not an end of the edge; WW-X-0919 set to FORMAL_RHYME, medium, with chapter 8 added to its Units; WW-U-0301 added to the Units of WW-X-0930; Competing grouping filled for WW-X-0963 and 0964 from their records; not reviewed again; earlier rows and text unchanged |
| WW-AH-007 | 2026-12-21 | Recorded the units, constraints, edges, rules and endpoints of WW-MAIN-V04 (WW-TX-0004) | 10 unit lines; WW-T-1201 to 1210; WW-X-1201 to 1226 (26 edges: 9 SAME_REFERENT_CONFIRMED at the name tier and 4 at the journey tier, with reviewer dispositions and WW-R-1206 to 1218; one edge the reading types NOT_SAME_REFERENT recorded as UNRESOLVED, one match of a stated dislike as LEXICAL_SIMILARITY); 25 rule lines; 66 endpoint lines (all OPEN); routes to the V04 annex knowledge and evidence tables; a dated state line under the administrative table; earlier rows and text unchanged |
| WW-AH-008 | 2026-12-23 | Recorded the units, constraints, edges, rules and endpoints of WW-MAIN-V05 (WW-TX-0005) | 9 unit lines; WW-T-1501 to 1516; WW-X-1501 to 1567 (67 edges: 19 SAME_REFERENT_CONFIRMED with reviewer dispositions and WW-R-1507 to 1525, 22 POSSIBLE_SAME_REFERENT, 3 UNRESOLVED as candidates of SAME_EVENT_RETOLD, 10 FORMAL_RHYME, 11 LEXICAL_SIMILARITY, 2 SITUATION_VARIATION); 30 rule lines; 57 endpoint lines (54 OPEN, 3 PARTLY_ADDRESSED); routes to the V05 annex knowledge and evidence tables; a dated state line under the administrative table; register divided under WW-GR-0004 (4): the V05 edges are in part 2 with an index here, earlier edges not moved; earlier rows and text unchanged |
| WW-AH-009 | 2026-12-23 | Applied the checkpoint WW-CP-01 | WW-X-9001 to 9004 (blocks in [part 2](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md)) and WW-OE-9001 added; the tier field added to ten narrator edges of V01 and V02; fields of edges and constraints of V01 to V05 changed as WW-R-9019 to 9036, 9038, 9044, 9051 and 9057 name them, WW-R-9038 covering 65 mechanical repairs; no other row changed |
| WW-AH-010 | 2026-12-23 | Applied the second correction batch of WW-CP-01, after the character monographs | Fields of edges, constraints, rules and endpoints changed as WW-R-9059 to 9061, 9063, 9065, 9067, 9070, 9072, 9074, 9076, 9078 to 9080, 9082, 9084, 9085, 9087, 9088, 9091, 9093 name them, and in [part 2](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md) as WW-R-9063, 9090; WW-X-1517, 1518 and 1560 lowered, and the ceiling note of 1559 changed with its strength kept; WW-OE-1554 closed; no new edge |
| WW-AH-011 | 2026-12-23 | Recorded the units, constraints, edges, rules and endpoints of WW-MAIN-V06 (WW-TX-0006) | 8 unit lines; WW-T-1801 to 1810; index lines of WW-X-1801 to 1823 (blocks in [part 2](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md): 3 SAME_REFERENT_CONFIRMED at the name tier with reviewer dispositions and WW-R-1803 to 1805, 10 POSSIBLE_SAME_REFERENT, 9 UNRESOLVED, 1 SITUATION_VARIATION); 26 rule lines; 44 endpoint lines (all OPEN); routes to the V06 annex knowledge and evidence tables; dated additions to WW-X-1221 (four fields) and to the Routes cells of WW-OE-0696, 0964, 0965, 0967 and 0991; a dated state line under the administrative table; earlier rows and text unchanged |
| WW-AH-012 | 2026-12-23 | Moved the blocks WW-X-0301 to 1226 to [part 3](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_03.md) (WW-GR-0004 (4)) | 353 blocks with the introductory paragraphs of their volumes, compared byte for byte; an index of them stands in their place; no wording, type or strength changed |
| WW-AH-013 | 2026-12-23 | Recorded the units, constraints, edges, rules and endpoints of WW-MAIN-V07 (WW-TX-0007) | 10 unit lines; WW-T-2101 to 2112; index lines of WW-X-2101 to 2130 (blocks in [part 2](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md): 10 SAME_REFERENT_CONFIRMED and 4 SAME_EVENT_RETOLD with reviewer dispositions and WW-R-2101 to 2103 and 2110 to 2120, 9 POSSIBLE_SAME_REFERENT, 7 UNRESOLVED); 27 rule lines; 39 endpoint lines (34 OPEN, 1 PARTLY_ADDRESSED, 4 CLOSED_BY_LATER_DISCLOSURE); routes to the V07 annex knowledge and evidence tables; WW-X-1818 set to SAME_REFERENT_CONFIRMED (WW-R-2109) and WW-OE-1841 to PARTLY_ADDRESSED (WW-R-2121); dated additions to WW-X-1559, 1818 and 1819 in part 2, to WW-X-0976, 0998, 1000 and 1008 in [part 3](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_03.md), and to the Routes cells of WW-OE-0963, 0965, 1840 and 1841; a dated state line under the administrative table; new rows and additions in English (WW-GR-0006); earlier rows and text otherwise unchanged |
| WW-AH-014 | 2026-12-23 | Recorded the units, constraints, edges, rules and endpoints of WW-MAIN-V08 (WW-TX-0008) | 7 unit lines; WW-T-2401 to 2419; index lines of WW-X-2401 to 2445 (blocks in [part 2](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md): 18 SAME_REFERENT_CONFIRMED and 1 SAME_EVENT_RETOLD with reviewer dispositions and WW-R-2407 to 2425, 16 POSSIBLE_SAME_REFERENT, 8 UNRESOLVED, 1 FORMAL_RHYME, 1 SITUATION_VARIATION); 24 rule lines; 39 endpoint lines, all OPEN; WW-X-2117, WW-X-2101 and WW-X-1517 raised to high (WW-R-2401, 2402); WW-OE-0696 and WW-OE-0489 closed at the name tier (WW-R-2406, 2426); dated additions to WW-X-0313, 0925, 0986, 1559, 2102, 2113, 2114 and 2118 and to thirteen endpoints |
| WW-AH-016 | 2026-12-23 | After the review of pull request 1071: set the state of WW-OE-0655 (WW-R-2701, brought forward from WW-TX-0009) | Closed at the name tier; the journey tier stays open with WW-X-1551. No edge, constraint or reading changed. The number WW-AH-015 belongs to WW-TX-0009 |
