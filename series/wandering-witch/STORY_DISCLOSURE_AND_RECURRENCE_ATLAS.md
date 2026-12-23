---
title: "Wandering Witch — Story, Disclosure and Recurrence Atlas"
artifact_id: WW_STORY_ATLAS
artifact_type: story_disclosure_recurrence_atlas
version: "1.9"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: WW-INITIAL
authority_scope: "Cumulative index of local units, rules and open endpoints, with the full sequence constraints and recurrence edges; the edges from WW-MAIN-V05 on are in part 2 (WW_STORY_ATLAS_PART_02); the local arguments live in the readings and the unit rows in the annexes"
source_boundary: "WW-MAIN-V01 (WW-WV-0001), WW-MAIN-V02 (WW-WV-0002), WW-MAIN-V03 (WW-WV-0003), WW-MAIN-V04 (WW-WV-0004), WW-MAIN-V05 (WW-WV-0005) and WW-MAIN-V06 (WW-WV-0006) only, with the checkpoint WW-CP-01 at the end of WW-MAIN-V05; main volumes 07–25 and the 2014 Upper and Lower editions unadmitted"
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

## Recurrence edges (WW-X)

Rows WW-X-0301 to WW-X-0352 relate units of WW-MAIN-V01. Chapter numbers in them are chapters of that volume, and a section letter after the reading link is a section of that reading. Every edge marked `SAME_REFERENT_CONFIRMED` or `SAME_EVENT_RETOLD` has the reviewer's disposition, recorded in section 6 of the [transaction record](transactions/WW-TX-0001/WW_TX_0001_TRANSACTION_RECORD.md). A `SAME_EVENT_RETOLD` edge settles only that one event is told twice, not which telling is right. An `UNRESOLVED` edge records a link that a reader may want to make and the text does not support. Claims that depend on the edges still marked `POSSIBLE_SAME_REFERENT` for a chapter's narrator are listed in section I 2 of the reading. The annex holds a frozen copy (section L).

### WW-X-0301 — 第二章の語り手とイレイナ

- **Units:** WW-U-0302（WW-SUB-004）と、名のある章（WW-SUB-001）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 昔読んだ本の名が〈ニケの冒険譚〉である〔V01 s012.b0145〕〔V01 s027.b0008〕〔V01 s031.b0003〕。先生と森で修行した〔V01 s012.b0149〕〔V01 s019.b0040〕〔V01 s019.b0267〕。旅の魔女〔V01 s012.b0040–0042〕、三角帽子〔V01 s012.b0009〕、同じ話し方。
- **Meaningful variation:** 第二章の語り手は、自分の噓の理由も、立ち去った理由も説明しない。
- **Counterinstances:** 名も、魔女名も、ほかの章の出来事への言及もない。本は第十四章の国でも人気がある〔V01 s031.b0018〕。
- **Competing grouping:** 別の旅する魔女。第一巻に足場はないが、第三巻は、似た昔の旅の魔女〔V03 s028.b0232–0234〕を出す（WW-R-9093、2026-12-23）。
- **Confidence:** 高。ただし確認ではない。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。D の WW-U-0302。
- **Allowed scope of generalization:** 第二章を証拠に使う主張には、この条件を添える。

### WW-X-0302 — 第三章・第五章の語り手とイレイナ

- **Units:** WW-U-0303、WW-U-0305（WW-SUB-008）と、WW-U-0308、WW-U-0307（WW-SUB-001）。
- **Relation type:** SAME_REFERENT_CONFIRMED（査読の処分を受けた）
- **Tier:** 名の段：確認。旅路の段：共有（WW-GR-0005 の (2)、WW-R-9037）。2026-12-23。
- **Evidence of identity or analogy:** 第八章の語り手が、巨漢を会った人として言い、相手も認める〔V01 s018.b0183–0185〕。兄弟を、自分を騙そうとした二人と呼び、出会った頃は手品師だったと言って、否定されない〔V01 s018.b0189〕〔V01 s018.b0265–0266〕。その語り手は、第七章の国に滞在した〔V01 s018.b0007〕。第七章の語り手は、名を名乗る〔V01 s017.b0008〕。
- **Meaningful variation:** 第三章の本文には、名も、魔女の印もない。第五章には名がないが、語り手が自分を魔女と言い〔V01 s015.b0035〕、巨漢も魔女のお嬢さんと呼ぶ〔V01 s015.b0129〕。
- **Counterinstances:** 見つからない。
- **Competing grouping:** 別の人が同じ巨漢と兄弟に同じ経緯で会っていたという読み。足場がなく、〈数日前に会った〉という同じ一文とも合わないので、退ける。
- **Confidence:** 高。弱い環は、第八章と第七章を結ぶ国の同一（WW-X-0307）である。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。
- **Allowed scope of generalization:** 三つの章の語り手を、以後は一人として扱ってよい。

### WW-X-0303 — 第四章の語り手とイレイナ

- **Units:** WW-U-0304（WW-SUB-011）と、名のある章（WW-SUB-001）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 灰色の髪の魔女と、そう、私です、という名乗り〔V01 s014.b0328–0329〕が、第一章〔V01 s009.b0007–0009〕と合う。旅人〔V01 s014.b0100〕、三角帽子〔V01 s014.b0113〕、杖。 追記 — WW-CP-01（2026-12-23、WW-R-9021）：上に挙げた名乗りの型は、独立の支えにも補いにも数えない〔V03 s028.b0138–0140〕〔V05 s027.b0011–0012〕。
- **Meaningful variation:** 地の文の悪態がやや強い。
- **Counterinstances:** 名も、ブローチという語も、ほかの章への言及もない。
- **Competing grouping:** 同じ名乗り方をする別の灰色の髪の魔女。第一巻に足場はないが、第三巻は、灰色の髪の別の旅の魔女〔V03 s028.b0071〕と、似た昔の旅の魔女〔V03 s028.b0232–0234〕を出す。
- **Confidence:** 中から高。確認ではない。 理由：髪と身分と三角帽子〔V01 s014.b0113〕だけで、瞳の色もブローチもない。帽子は魔女一般の装いである。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。
- **Allowed scope of generalization:** 第四章を証拠に使う主張には、この条件を添える。パンを買う台詞の一致（WW-X-0342）は、同定の証拠に数えない。

### WW-X-0304 — 続きものの人物

- **Units:** 巨漢（WW-SUB-009）、妹（WW-SUB-010）、兄弟（WW-SUB-015、WW-SUB-016）。WW-U-0303、0305、0308。
- **Relation type:** SAME_REFERENT_CONFIRMED（査読の処分を受けた）
- **Evidence of identity or analogy:** 巨漢と語り手の相互の認知〔V01 s015.b0126–0132〕〔V01 s018.b0183–0185〕。妹についての問答〔V01 s015.b0145–0146〕と、本人の登場〔V01 s018.b0222–0235〕。兄弟との相互の認知〔V01 s018.b0186–0189〕〔V01 s018.b0265–0266〕。
- **Meaningful variation:** 妹は、話の中の人から、場面の人になる。兄弟は、手品師から、鍛えられる人になる。
- **Counterinstances:** 見つからない。
- **Competing grouping:** 別の筋肉の男との再会という読み。相互の認知と、妹の件が退ける。
- **Confidence:** 高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.2。
- **Allowed scope of generalization:** 三章に限る。

### WW-X-0305 — 第六章の〈東洋出身の魔女見習い〉とサヤ

- **Units:** WW-U-0306 の言及〔V01 s016.b0114〕と、WW-SUB-002。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 東方の出身〔V01 s009.b0284〕、短い黒髪〔V01 s009.b0055〕、後に魔女見習いになったこと〔V01 s011.b0016〕〔V01 s011.b0027〕、語り手が会った相手であること。巻の全文に、ほかに当てはまる人物の登場はない。
- **Meaningful variation:** 名を言わず、いつかどこかの国で、とぼかす。東国と東洋で、語が違う。
- **Counterinstances:** 第一章に、瞳の色の記述はない。
- **Competing grouping:** サヤの妹（語り手は会っていない）。書かれていない別の人。
- **Confidence:** 中から高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。
- **Allowed scope of generalization:** 第六章を第一章より後に置く根拠には、条件を付けて使う（WW-T-0310）。

### WW-X-0306 — 妹の連れ去りと、妹の言う交際

- **Units:** 第三章の巨漢の話〔V01 s013.b0054–0055〕と、第八章の妹の話〔V01 s018.b0224–0225〕。
- **Relation type:** SAME_EVENT_RETOLD（査読の処分を受けた）
- **Evidence of identity or analogy:** 兄が、連れ去られたのではなかったのかと問い、妹が、あれは、と受けて答える。兄は受け入れる〔V01 s018.b0227〕。
- **Meaningful variation:** 連れ去りが、交際相手たちとの同行になる。
- **Counterinstances:** 見つからない。
- **Competing grouping:** 妹の言う同行は、別の時の別の出来事である。問いと答えの指し方が、これを退ける。
- **Confidence:** 高。どちらの話が事実かについては、未決である。二つとも、確かめる場面がない。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.2、E 4.3。
- **Allowed scope of generalization:** 伝え聞きが覆る例として使う。当事者の話が正しい例としては使わない。

### WW-X-0307 — 第七章の国と、第八章の〈先日滞在した国〉

- **Units:** WW-U-0307 の国〔V01 s017.b0034–0037〕と、第八章の言及〔V01 s018.b0007〕。
- **Relation type:** SAME_REFERENT_CONFIRMED（査読の処分を受けた）
- **Evidence of identity or analogy:** 東西に文化が分かれているという特徴の一致。巻の中で、この特徴を持つ国は一つだけである。
- **Meaningful variation:** 第八章は、国のその後に触れない。
- **Counterinstances:** 国の名が、どちらにもない。
- **Competing grouping:** 同じ特徴を持つ別の国。足場はない。
- **Confidence:** 高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3、E 2（WW-T-0307）。
- **Allowed scope of generalization:** 第八章の語り手の同定の環として使う。

### WW-X-0308 — 第十章の語り手とイレイナ

- **Units:** WW-U-0310（WW-SUB-027）と、名のある章（WW-SUB-001）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 旅の魔女〔V01 s024.b0061〕、星のブローチと三角帽子〔V01 s024.b0151〕、ほうき〔V01 s022.b0006〕、敬体の一人称。
- **Meaningful variation:** ミナと見間違われる人である。容姿の記述は、ほとんどない。
- **Counterinstances:** 名も、ほかの章への言及もない。
- **Competing grouping:** 別の旅する魔女。第一巻に足場はないが、第三巻は、似た昔の旅の魔女〔V03 s028.b0232–0234〕を出す（WW-R-9019、2026-12-23）。
- **Confidence:** 中。確認ではない。 理由：外見も参照もなく、身分とブローチだけ。同じ種類の WW-X-0609、0646 と揃える。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。
- **Allowed scope of generalization:** 第十章を証拠に使う主張には、この条件を添える。

### WW-X-0309 — 第十一章の語り手とイレイナ

- **Units:** WW-U-0311（WW-SUB-033）と、名のある章（WW-SUB-001）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 灰色の髪、瑠璃色の瞳、星のブローチ〔V01 s025.b0007〕、名乗りの一文〔V01 s025.b0009〕。第十四章の結びの像と、語が重なる〔V01 s031.b0333–0335〕。口絵が、この章の二つの文と名を、同じ面に刷る〔V01 画像 images/00002.jpeg、配置 s002.b0001〕。 追記 — WW-CP-01（2026-12-23、WW-R-9021）：上に挙げた名乗りの型は、独立の支えにも補いにも数えない〔V03 s028.b0138–0140〕〔V05 s027.b0011–0012〕。
- **Meaningful variation:** 名を問われて答えたと書くが、答えを省く〔V01 s025.b0032–0033〕。
- **Counterinstances:** 本文に名がない。口絵は刊行の側の証拠で、本文の根拠とは分けて数える。
- **Competing grouping:** 別の灰色の髪の魔女。第一巻に足場はないが、第三巻は、灰色の髪の別の魔女〔V03 s028.b0071〕と、似た昔の旅の魔女〔V03 s028.b0232–0234〕を出す（WW-R-9093、2026-12-23）。
- **Confidence:** 高。確認ではない。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。
- **Allowed scope of generalization:** 第十一章を証拠に使う主張には、この条件を添える。

### WW-X-0310 — 第五章の竜と、第十二章の竜

- **Units:** 第五章の噂の竜〔V01 s015.b0144〕と、黒い竜（WW-SUB-041）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 竜という語の一致だけ。
- **Meaningful variation:** 第五章の竜は、この先の国にいると言われる、倒すべき伝説である。第十二章の竜は、呪いで変えられた王で、現れたのは少なくとも一か月ほど前と見積もられる〔V01 s026.b0073〕〔V01 s026.b0380–0383〕。
- **Counterinstances:** 互いへの言及がない。国の位置も分からない。
- **Competing grouping:** 同じ竜だとする読み。支えはない。
- **Confidence:** 同一とする確度は低。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3、E 6。
- **Allowed scope of generalization:** 結ばない。

### WW-X-0311 — フーラとフラン

- **Units:** WW-SUB-051（作中の本の人物）と、WW-SUB-003。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** フーラは自分のことでもある、という師の一言〔V01 s031.b0015〕。名の音が近い。
- **Meaningful variation:** フーラは見習いから魔女になり、旅人になる〔V01 s031.b0013–0014〕。師は旅人ではなく、学校にいる。
- **Counterinstances:** 師は、すぐにはぐらかす〔V01 s031.b0018〕。語り手は、変なことを言う人だと思う〔V01 s031.b0016〕。
- **Competing grouping:** 経歴が似ているという冗談。自分のほかに、別の弟子も指すという読み。
- **Confidence:** 低から中。〔外部知識の混入の疑い〕
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3、F 2。
- **Allowed scope of generalization:** 師の経歴の事実としては使わない。

### WW-X-0312 — ニケと、イレイナの母

- **Units:** WW-SUB-045 と、WW-SUB-026。
- **Relation type:** POSSIBLE_SAME_REFERENT（仮説）
- **Evidence of identity or analogy:** 本の作者の名は筆名〔V01 s027.b0010〕。ニケは最後に、田舎で普通の女性として暮らす〔V01 s031.b0014〕。母は魔法に熟練し〔V01 s027.b0036〕、旅の装いと心得と予備の帽子を持つ〔V01 s027.b0120–0133〕。師は、旅の理由として、まず母の影響を考える〔V01 s029.b0395〕。
- **Meaningful variation:** 母は、ニケの名を、娘が口にした後に手本として使う〔V01 s027.b0020〕。自分の過去は語らない。
- **Counterinstances:** 語り手は母を二度、魔道士と呼ぶ〔V01 s009.b0119〕〔V01 s027.b0036〕。本は〈随分と昔の小説〉だと言われる〔V01 s031.b0019〕。結ぶ文はない。 追記 — WW-CP-01（2026-12-23、WW-R-9023）：魔道士の語には二つの意味がある〔V01 s009.b0119–0120〕。
- **Competing grouping:** 用意のよい有能な母親と、再訪で母と話した師〔V01 s029.b0388〕。どの材料も、単独で説明がつく。
- **Confidence:** 中。〔外部知識の混入の疑い〕
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3、F 3。
- **Allowed scope of generalization:** 事実としては使わない。導かれている、とまで書く。

### WW-X-0313 — 師の会いたい人と、イレイナの母

- **Units:** 第九章の〈会いたい人〉〔V01 s021.b0012〕と、WW-SUB-026。
- **Relation type:** POSSIBLE_SAME_REFERENT（仮説）
- **Evidence of identity or analogy:** 会いたい人がいたから、ロベッタに来た。その国で、師が会った記録のある人は、母である〔V01 s029.b0388〕。両親は師に依頼をした〔V01 s019.b0229〕。
- **Meaningful variation:** 第九章では、師は相手を言わない。
- **Counterinstances:** ロベッタの住民は、ほかにもいる。会いたいという同じ動詞が後でイレイナに向けられるが〔V01 s029.b0337〕、語の一致で、根拠にならない。
- **Competing grouping:** ほかの住民。言いたくない私事のかわし。
- **Confidence:** 低から中。〔外部知識の混入の疑い〕
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3、F 2。
- **Allowed scope of generalization:** 事実としては使わない。

### WW-X-0314 — 崇高な魔女とフラン

- **Units:** 学校を運営する魔女〔V01 s029.b0067〕と、WW-SUB-003。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 門番は、その人がもうすぐ学校に来ると言う〔V01 s029.b0071〕。師は、学校に着いて門番から報告を受けた〔V01 s029.b0348〕。
- **Meaningful variation:** 師は、自分の役目を課外授業と教師の指導だと言う〔V01 s029.b0307〕。
- **Counterinstances:** 運営していると、師は言わない。
- **Competing grouping:** 別の運営者がいて、師は門番の報告を受ける立場にある。
- **Confidence:** 中から高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3、F 2。
- **Allowed scope of generalization:** 師の地位の事実としては使わない。

### WW-X-0315 — 師の〈ある国〉と王立セレステリア

- **Units:** 第九章の〈ある国〉〔V01 s021.b0010〕と、第十四章の国〔V01 s029.b0024〕。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 修行の少し前に国王に誘われた〔V01 s029.b0305〕。一年空けた〔V01 s021.b0011〕〔V01 s029.b0306〕。待っている人がいる〔V01 s021.b0013〕。学校で教える職〔V01 s029.b0307〕。
- **Meaningful variation:** 第九章では〈偉い魔女〉、第十四章では特別な授業をする先生である。
- **Counterinstances:** あの国がここだ、と言う文はない。
- **Competing grouping:** 別の国に移ったという読み。誘われた時期が修行の前なので、合いにくい。
- **Confidence:** 高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。
- **Allowed scope of generalization:** 師の居所の説明として、可能の形で使う。

### WW-X-0316 — 名乗りの定型

- **Units:** WW-U-0301、0304、0306、0308、0311、0314。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 〈そう、私です〉が五つ〔V01 s009.b0009〕〔V01 s014.b0329〕〔V01 s016.b0006〕〔V01 s018.b0006〕〔V01 s025.b0009〕、閉じる形の一つ〔V01 s031.b0340–0341〕。
- **Meaningful variation:** 置かれる所、ほめる語の有無、その後に続くものが、毎回違う（E 4.1 の表）。
- **Counterinstances:** 第二、三、五、七、九、十、十二、十三章にはない。
- **Competing grouping:** 自慢の型。外から見た像を差し出して、次の場面に試させる型。後者のほうが、六つすべてに合う。
- **Confidence:** 型の存在は高。働きは中。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.1。WW-C-0391。
- **Allowed scope of generalization:** ほめる語が減ることを、人の変化としない。

### WW-X-0317 — 関係のない物語

- **Units:** WW-U-0303、0305、0308。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 〈私には関係のない物語〉で閉じる三つの結び〔V01 s013.b0078〕〔V01 s015.b0165〕〔V01 s018.b0278〕。〈やはり〉〈やっぱり〉が足される。
- **Meaningful variation:** 第八章では、直前に後日の噂が付く〔V01 s018.b0277〕。
- **Counterinstances:** 巻の残りの十一章に、この句で閉じる章はない。
- **Competing grouping:** 冷たさの宣言。追わない範囲の標識。直前の文が、どれも別れた後の行く末を言うので、後者を採る。
- **Confidence:** 高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.2。WW-C-0392。
- **Allowed scope of generalization:** 三章に限る。

### WW-X-0318 — 関わらないという言明

- **Units:** WW-U-0304〔V01 s014.b0372〕、0310〔V01 s024.b0126〕、0312〔V01 s026.b0211〕〔V01 s026.b0304–0305〕と、WW-X-0317 の三章。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 自分が関わること、口を挟むことではない、という趣旨の言葉。
- **Meaningful variation:** 第四章は事が済んだ後の線引き。第十章は、二人の間の事への節度。第十二章は、直後に取り下げる。
- **Counterinstances:** 第二章と第六章では、関わらないと言わずに離れる。
- **Competing grouping:** 深入りしない旅人の一つの方針。場面ごとの別々の行為。後者を採る。
- **Confidence:** 中から高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.2。WW-C-0396。
- **Allowed scope of generalization:** 一つの原則の適用例として数えない。

### WW-X-0319 — 瓶の稽古

- **Units:** WW-U-0301、0309、0314。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 瓶に風を当て、倒さずに揺らす〔V01 s009.b0343–0358〕〔V01 s019.b0287–0307〕。どちらも、見ている側が、初めは失敗か謎と受け取る。
- **Meaningful variation:** 教える側と教わる側が入れ替わる。第一章では、由来も、倒さない理由も言わない。第十四章は、瓶の水の稽古で、風を使わない〔V01 s031.b0126–0160〕。
- **Counterinstances:** サヤへのほかの助言は、師の教えと結ばれていない。
- **Competing grouping:** 師の教えを受け継ぐ弟子。基礎の稽古として広く行われるもの。本文は、どちらとも言わない。
- **Confidence:** 形の一致は高。受け継ぎという読みは中。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.4。WW-C-0398。
- **Allowed scope of generalization:** 教わったことを渡す人だという、人物の性質には広げない。

### WW-X-0320 — 昇格試験の二つの語り

- **Units:** 第一章の語り手の述懐〔V01 s009.b0304–0306〕〔V01 s009.b0341〕と、第九章の合格の日〔V01 s019.b0004–0015〕。
- **Relation type:** SAME_EVENT_RETOLD（査読の処分を受けた）
- **Evidence of identity or analogy:** どちらも、イレイナが自分の受けた魔女見習いの試験を言う。合格者は一人だけである。
- **Meaningful variation:** 第一章は、二度と受けたくない争いで、風で邪魔をしたと言う。第九章の十四歳は、周りが弱すぎたと言う。
- **Counterinstances:** 何度も試験を受けたとは、どちらも言わない。第九章は、試験の中身を語らない。
- **Competing grouping:** 複数の試験を指すという読み。一度で受かったので、退ける。
- **Confidence:** 中から高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.4。
- **Allowed scope of generalization:** 同じ出来事への、時期の違う二つの評価として扱う。

### WW-X-0321 — 予備の帽子

- **Units:** 第一章でサヤに渡した帽子と〈予備〉〔V01 s009.b0499–0505〕、第十三章で母が持たせた予備〔V01 s027.b0131–0136〕。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 〈予備〉という語と、全く同じ、という言い方が合う。
- **Meaningful variation:** 台詞は、渡した帽子を〈予備〉と呼ぶ〔V01 s009.b0503–0504〕。それが母の持たせた品かどうかは言えない。
- **Counterinstances:** 約二年の間に買い替えた可能性は除けない。挿絵の二つの帽子は、根拠にしない。
- **Competing grouping:** 別に買った予備。
- **Confidence:** 中から高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。D の WW-U-0313。
- **Allowed scope of generalization:** 母の品がサヤに渡った、とは断定しない。

### WW-X-0322 — 師

- **Units:** 第一章の〈先生〉〔V01 s009.b0123〕〔V01 s009.b0231〕と、フラン〔V01 s019.b0079〕〔V01 s021.b0006〕〔V01 s027.b0039〕〔V01 s029.b0287〕。
- **Relation type:** SAME_REFERENT_CONFIRMED（査読の処分を受けた）
- **Evidence of identity or analogy:** ブローチと魔女名を与えた先生である。第十三章が、フラン先生との修行で魔女になったと言う〔V01 s027.b0039〕。第十四章で、互いに名を呼ぶ〔V01 s029.b0285–0287〕。
- **Meaningful variation:** 第一章では、名を言わない。
- **Counterinstances:** 見つからない。
- **Competing grouping:** 別の先生。魔女名を与える先生は一人である〔V01 s009.b0123〕ので、退ける。
- **Confidence:** 高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3、F 2。
- **Allowed scope of generalization:** 第二章の先生〔V01 s012.b0149〕には、WW-X-0301 の条件が付く。

### WW-X-0323 — 名のある七章のイレイナ

- **Units:** WW-U-0301、0306、0307、0309、0312、0313、0314。
- **Relation type:** SAME_REFERENT_CONFIRMED（査読の処分を受けた）
- **Tier:** 名の段：確認。旅路の段：共有（WW-GR-0005 の (2)、WW-R-9037）。2026-12-23。
- **Evidence of identity or analogy:** どの章も、本文が同じ名を与える〔V01 s009.b0172〕〔V01 s016.b0031〕〔V01 s017.b0008〕〔V01 s019.b0005〕〔V01 s026.b0063〕〔V01 s027.b0059〕〔V01 s029.b0014〕。第一、九、十二、十四章で、魔女名も合う〔V01 s009.b0123〕〔V01 s021.b0006〕〔V01 s026.b0246〕〔V01 s029.b0018〕。故郷の名が、第七、九、十三、十四章で合う〔V01 s017.b0010〕〔V01 s027.b0011〕〔V01 s031.b0109〕。
- **Meaningful variation:** 第六章と第七章には、魔女名が出ない。第十二章は、故郷の名を言わない〔V01 s026.b0061〕。
- **Counterinstances:** 見つからない。
- **Competing grouping:** 同じ名の別人。足場はない。
- **Confidence:** 高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。
- **Allowed scope of generalization:** WW-SUB-001 を、七章に使う根拠とする。

### WW-X-0324 — サヤ

- **Units:** 第一章と、第十四章の想起〔V01 s029.b0157–0160〕。
- **Relation type:** SAME_REFERENT_CONFIRMED（査読の処分を受けた）
- **Evidence of identity or analogy:** 名、空での衝突、故郷での特訓が合う〔V01 s009.b0172〕〔V01 s011.b0027〕。
- **Meaningful variation:** 第十四章では、思い出されるだけで、現れない。
- **Counterinstances:** 見つからない。
- **Competing grouping:** なし。
- **Confidence:** 高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3、F 4。
- **Allowed scope of generalization:** 第六章の見習いは、WW-X-0305 で別に扱う。

### WW-X-0325 — イレイナの両親

- **Units:** 第九章の二人〔V01 s019.b0006–0018〕と、第十三章の父と母〔V01 s027.b0046–0143〕、第十四章の母〔V01 s029.b0388〕。
- **Relation type:** SAME_REFERENT_CONFIRMED（査読の処分を受けた）
- **Evidence of identity or analogy:** 父という呼び名が二章で合う〔V01 s019.b0014〕〔V01 s027.b0047〕。もう一人を、第十三章が母と呼ぶ。故郷と師が同じである。
- **Meaningful variation:** 第九章では、母という語が出ない。第十四章の師は、母だけを言う。
- **Counterinstances:** 見つからない。
- **Competing grouping:** なし。
- **Confidence:** 高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3、F 3。
- **Allowed scope of generalization:** 母の過去については、何も広げない。

### WW-X-0326 — ニケの冒険譚

- **Units:** 第二章〔V01 s012.b0145〕〔V01 s012.b0150〕、第十三章〔V01 s027.b0008–0012〕、第十四章〔V01 s031.b0003–0018〕〔V01 s031.b0107〕に名の出る小説。
- **Relation type:** SAME_REFERENT_CONFIRMED（査読の処分を受けた）
- **Evidence of identity or analogy:** 題が同じ。主人公は魔女で、各地の体験を短編にした本である〔V01 s027.b0009〕。
- **Meaningful variation:** 第二章では、奇妙な植物の話の出所。第十三章では、憧れの源。第十四章では、師と分け合う好み。
- **Counterinstances:** 見つからない。
- **Competing grouping:** 同じ題の別の本。足場はない。
- **Confidence:** 高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.10、F 1。
- **Allowed scope of generalization:** 本の同一が、読み手の同一を証明するわけではない（WW-X-0301）。

### WW-X-0327 — ロベッタと、遠い果ての国

- **Units:** 第七、九、十三、十四章の平和国ロベッタ〔V01 s017.b0010〕〔V01 s021.b0012〕〔V01 s027.b0011〕〔V01 s031.b0109〕と、第十二章の〈遠い遠い果ての国〉〔V01 s026.b0061〕。
- **Relation type:** SAME_REFERENT_CONFIRMED（査読の処分を受けた）
- **Evidence of identity or analogy:** 第十四章が、国名と〈遠い遠い、果ての国〉を同じ台詞で言う〔V01 s031.b0109〕。第十二章の言い方は、これとほぼ同じである。
- **Meaningful variation:** 第十二章では、国名を言わない。
- **Counterinstances:** 見つからない。
- **Competing grouping:** 適当にごまかした答え。言い方が第十四章と合うので、事実をぼかした答えと見る。
- **Confidence:** 高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D の WW-U-0312。
- **Allowed scope of generalization:** 故郷の位置や性質には広げない。

### WW-X-0328 — 第六章の昔読んだ本

- **Units:** 第六章の、病気の妻と夫の話〔V01 s016.b0052–0053〕〔V01 s016.b0297–0300〕と、ニケの冒険譚。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** どちらも、語り手が昔読んだ物語である。
- **Meaningful variation:** 第六章の主人公は、妻に景色を持ち帰る夫で、ニケではない。
- **Counterinstances:** 結末を長く忘れていた。ニケの本は、ぼろぼろになるまで読み〔V01 s027.b0012〕、全話を暗唱できると言う〔V01 s031.b0009〕。
- **Competing grouping:** 短編集の一篇。別の本。後者のほうが本文に近い。
- **Confidence:** 別の本だとする確度は中。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。
- **Allowed scope of generalization:** 足りない証拠：第六章での題か作者の名。

### WW-X-0329 — 再会と再訪の言葉

- **Units:** WW-U-0301、0306、0309、0310、0313、0314 の六つの場面（E 4.5 の表）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 別れに、また、いつか、帰ってきて、と言う。
- **Meaningful variation:** 旅先で一日会っただけの相手への二つは、言った本人が取り下げる〔V01 s016.b0307〕〔V01 s024.b0164〕。一つはエミルとニノという、名を知る二人に向けたものである。師、母、サヤに関わる四つは、取り下げられない。果たされ方が語られるのは、師の一つだけで、弟子は留守だった〔V01 s029.b0388〕。
- **Counterinstances:** 第二、四、七、十一、十二章の別れには、約束がない。
- **Competing grouping:** つき合いの長さか、再び会う見込みの違い。起きた出来事の重さの違い。六例では、分けられない。
- **Confidence:** 六例の所在は高。説明は低。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.5。WW-C-0397。
- **Allowed scope of generalization:** 約束を破る人とも、守る人とも言わない。

### WW-X-0330 — 楽しみに待っていて、と、はい

- **Units:** 第九章の師と弟子〔V01 s021.b0017–0018〕、第十三章の娘と母〔V01 s027.b0145〕、第十四章の師と弟子〔V01 s031.b0323–0327〕。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 師の言葉の終わりと、娘の言葉が同じである。第九章と第十四章の最後の返事が、一字も違わない。
- **Meaningful variation:** 待つ側が、待たせる側に変わる。第十四章には、待つという語がない。
- **Counterinstances:** 第一章の後日談では、イレイナが待つと言う〔V01 s011.b0033〕。
- **Competing grouping:** 受け渡し。ありふれた別れの言葉。本文は、一致に触れない。
- **Confidence:** 一致は高。意味は中。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.4、F 2。
- **Allowed scope of generalization:** 語り手が気づいているとは書かない。

### WW-X-0331 — 急ぐという辞去

- **Units:** 第一章〔V01 s009.b0114〕、第二章〔V01 s012.b0059〕〔V01 s012.b0182〕、第五章〔V01 s015.b0088〕、第十章〔V01 s024.b0154〕、第十二章〔V01 s026.b0401〕〔V01 s026.b0423〕、第十四章〔V01 s029.b0194〕。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 別れ際に、急いでいる、先を急ぐ、急用がある、と言う。
- **Meaningful variation:** 第二章は、翌朝に急ぎではないと言い直す。第五章は、愛想笑いと並ぶ。第十二章は、本当に急いで去る。第十四章は、噓だと自分で書く。
- **Counterinstances:** 第六章では、急ぐとは言わず、ゆっくりしていられないと言う〔V01 s016.b0281〕。第三、七、八、十一章には、この句がない。
- **Competing grouping:** 口実の決まり文句。旅の都合の事実。場面ごとに違う。
- **Confidence:** 高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.5。
- **Allowed scope of generalization:** 時間の手がかりにも、噓の証拠にも、一律には使わない。

### WW-X-0332 — 長い打ち明けの四つの形

- **Units:** 第九章〔V01 s019.b0229–0256〕、第十章〔V01 s024.b0083–0116〕、第十一章〔V01 s025.b0242–0278〕、第十二章〔V01 s026.b0358–0394〕。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** それまでの出来事の裏を、一人がまとめて話す。
- **Meaningful variation:** 師の台詞、鉤括弧のない一人称、合いの手の入る台詞、語り手の三人称の要約、と違う。
- **Counterinstances:** 第一章のサヤの事情は、短いやり取りで明かされる。第四章の真相は、立ち聞きである。第十四章の師の説明は、歩きながらの短い台詞に分かれる。
- **Competing grouping:** 内容の重さに合わせた形。章ごとの変化をつける工夫。決められない。
- **Confidence:** 形の違いは高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.3、G。
- **Allowed scope of generalization:** 真実の度合いを、形から決めない。

### WW-X-0333 — 人の行き先を決める手紙

- **Units:** 第十章のアベルの手紙〔V01 s024.b0094〕〔V01 s024.b0110〕と、第十二章の手紙〔V01 s026.b0085–0102〕。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 相手の行動を決めるために、書き手が先に用意した手紙である。
- **Meaningful variation:** アベルの手紙は、本人の話では、気持ちと、死ぬ見込みと、幸せを願うことを伝える〔V01 s024.b0110〕。作り話だったことまで書いたとは言わない（WW-R-9067、2026-12-23。前は、開けば事情を明かすとした）。ミラロゼの手紙は、開いても書き手の正体を隠す。前者は話の中だけに出て、後者は全文が示される。
- **Counterinstances:** 二例だけである。
- **Competing grouping:** 愛による導きと、復讐による導きとして対にする読み。どちらも、相手の選ぶ権利を狭める。
- **Confidence:** 中から高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.3。
- **Allowed scope of generalization:** 手紙の働きの一般則にはしない。

### WW-X-0334 — 見下し合う国、譲る国

- **Units:** 第十一章〔V01 s025.b0276–0282〕、第十四章〔V01 s029.b0141〕。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 国の落ち着きが、それを保つ働きか決まりと一緒に、住人の口から説明される。
- **Meaningful variation:** 見下し合うことで鬱憤を逃がす。強い側が譲る。
- **Counterinstances:** ほかの章の土地には、当てはまらない。第七章の国は平和と言われるが〔V01 s017.b0220〕、それを保つ決まりの説明がなく、争いが決着しない理由は、互いに相手の得手を拒むことである〔V01 s017.b0153–0155〕〔V01 s017.b0199〕。第一章の国の入国の条件は〔V01 s009.b0022〕、平穏の説明としては語られない。第十四章の国には、歪みを示す証拠が薄い。
- **Competing grouping:** 住みにくい国から理想の国へ進む並び。国々の順序が決まらないので、採らない。
- **Confidence:** 中。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.6。WW-C-0400。
- **Allowed scope of generalization:** 二つの国に限る。

### WW-X-0335 — 怒りと杖

- **Units:** 第二章〔V01 s012.b0090–0092〕、第四章〔V01 s014.b0037–0041〕、第八章〔V01 s018.b0166–0174〕、第十一章〔V01 s025.b0147–0148〕。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 侮られた後に、杖に手をかけるか、魔法を使う。
- **Meaningful variation:** 二つは声に止められ、二つは実行される。人に当たるのは、第十一章だけである。第四章は、ベンチを割る。
- **Counterinstances:** 第十章では、最終手段として退ける〔V01 s022.b0052–0053〕。第十一章の罵りには、怒らない〔V01 s025.b0142〕。第十四章では、杖を出さない〔V01 s029.b0261〕。
- **Competing grouping:** 短気な人。溜めたものを、関係の薄い相手に出す人。どちらも、四例では足りない。
- **Confidence:** 事例は高。説明は低から中。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.7。WW-C-0401。
- **Allowed scope of generalization:** 三つの章の語り手の同定が条件になる。

### WW-X-0336 — 伏せて後で開く

- **Units:** 第一章〔V01 s009.b0403–0405〕〔V01 s009.b0451–0461〕、第四章〔V01 s014.b0293〕〔V01 s014.b0376〕、第八章〔V01 s018.b0153–0154〕、第十章〔V01 s024.b0136〕〔V01 s024.b0172–0200〕、第十二章〔V01 s026.b0297–0305〕。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 聞き手に、途中まで言って切り、後で中身を出す。
- **Meaningful variation:** 第八章は、語り手が忘れていた。第十章は、開いても問いが閉じない。第一、四、十章では、白丸が組をなす。
- **Counterinstances:** 第三、五、七章などには、この形がない。
- **Competing grouping:** 謎解きの作法。言いにくいことの先送り。章ごとに重みが違う。
- **Confidence:** 所在は高。働きは中。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.8。WW-C-0394。
- **Allowed scope of generalization:** 聞き手を欺く語り手だ、とは言わない。

### WW-X-0337 — 他人の事情の、三つの行く末

- **Units:** E 4.3 の表に挙げた章。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 土地や人の事情が、当事者の口から説明される。
- **Meaningful variation:** 後で覆る、別の材料で支えられる、確かめられないまま残る、の三つに分かれる。
- **Counterinstances:** 第四章の真相は、当事者が聞かれていると知らずに話す。
- **Competing grouping:** 伝聞は誤りだという型。当事者の話は正しいという型。どちらも、反例がある。
- **Confidence:** 高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.3。WW-C-0393。
- **Allowed scope of generalization:** 説明を引く時は、誰の言葉かを落とさない。

### WW-X-0338 — 理由を伏せて近づく人

- **Units:** 第一章のサヤ〔V01 s009.b0451–0482〕、第九章の師〔V01 s019.b0229–0256〕、第十四章の師〔V01 s029.b0330–0362〕。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 大事なことを伏せて、イレイナを動かすか、そばに置く。伏せる理由は揃わない。
- **Meaningful variation:** サヤは寂しさと一人になる怖さから〔V01 s009.b0479–0486〕、師は初めは依頼から、途中からは見立てから〔V01 s019.b0237–0250〕、第十四章では会いたさと授業から伏せる〔V01 s029.b0330–0337〕。応じ方は、抱き寄せる、なじった後に聞く、話を変える、と違う。
- **Counterinstances:** 第十章のアベルも、愛する人に伏せて送り出す。相手はイレイナではない。
- **Competing grouping:** 好意なら許すという型。章の順が時期の順でないので、応じ方が和らいでいくとは言えない。
- **Confidence:** 中から高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.3、F 2、F 4。
- **Allowed scope of generalization:** イレイナの応じ方の規則にはしない。

### WW-X-0339 — 善意で渡した品

- **Units:** 第一章の帽子〔V01 s009.b0501–0506〕、第二章の花束〔V01 s012.b0047–0084〕、第六章の瓶〔V01 s016.b0251–0275〕。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 誰かのために、物が手から手へ渡る。
- **Meaningful variation:** 帽子は支えになったと新聞が言う〔V01 s011.b0027〕。花束は、人を花畑へ向かわせる。瓶の幸せを見たニノがその後どうなったかは、分からない。
- **Counterinstances:** 第十三章の母の品〔V01 s027.b0120–0137〕、第十四章の花びら〔V01 s031.b0300–0315〕。
- **Competing grouping:** 善意は裏目に出るという教え。帽子が反例になる。
- **Confidence:** 中。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.11。
- **Allowed scope of generalization:** 教訓にしない。

### WW-X-0340 — 読んだ本を枠にする

- **Units:** 第二章〔V01 s012.b0145–0152〕、第六章〔V01 s016.b0052–0053〕〔V01 s016.b0297–0300〕、第八章〔V01 s018.b0135〕、第十一章〔V01 s025.b0044–0045〕〔V01 s025.b0119〕。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 目の前のことを、読んだ物語か、広く知られた昔話に重ねる。
- **Meaningful variation:** 前の二つは推論に使い、後の二つは飾りに使う。
- **Counterinstances:** 第一、三、四、五、七、十、十二章には、当たる例がない。
- **Competing grouping:** 本で世界を読み違える人。本で世界に近づく人。前者には、足場がない。
- **Confidence:** 中。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.10。WW-C-0407。
- **Allowed scope of generalization:** 第二章と第十一章には、同定の条件を添える。

### WW-X-0341 — 誰の手にも分からない

- **Units:** 第四章〔V01 s014.b0381〕と、第七章〔V01 s017.b0224〕。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 国の先のことは、誰の手にも分からない、という結び。どちらも、王に国の行方を託された後に言う。
- **Meaningful variation:** 第四章は引き受け、第七章は決めるのを断る。
- **Counterinstances:** ほかの章にはない。
- **Competing grouping:** 言い癖。王と未来という主題。
- **Confidence:** 所在は高。意味は低から中。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.11。
- **Allowed scope of generalization:** 第四章の語り手の同定の、弱い支えとしてだけ使う。

### WW-X-0342 — パンの注文

- **Units:** 第四章〔V01 s014.b0017〕と、第十四章〔V01 s029.b0085〕。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 同じ一言で、店の人にパンを求める。
- **Meaningful variation:** 第四章では、相場の三倍の値を言われ、買わずに去る。銅貨は足りるが、後で本人は〈買えなかった〉と言う〔V01 s014.b0097〕。第十四章では、銅貨一枚で買う〔V01 s029.b0087〕。
- **Counterinstances:** ほかの章の食事には、ない。
- **Competing grouping:** 言い癖。値段の対比。
- **Confidence:** 一致は高。意味は低。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.11。
- **Allowed scope of generalization:** 同定の証拠に数えない。

### WW-X-0343 — いない妹

- **Units:** 第一章のサヤの妹〔V01 s009.b0284〕〔V01 s009.b0484〕、第二章の門兵の妹〔V01 s012.b0208–0226〕、第三章の巨漢の妹〔V01 s013.b0054–0055〕。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 三章続けて、きょうだいの一人がいないことが、筋を動かす。
- **Meaningful variation:** 先に受かって帰った、花になった、連れ去られたと言われる、と違う。三人目は、後に現れる〔V01 s018.b0222〕。
- **Counterinstances:** 第四章で途切れる。第五章の兄弟は、一緒にいる。
- **Competing grouping:** 配列の工夫。偶然の重なり。
- **Confidence:** 中から低。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.11。
- **Allowed scope of generalization:** 同じ人とも、同じ主題とも言わない。

### WW-X-0344 — 決着しない争い

- **Units:** 第五章の兄弟の勝負、第七章の王と王女の争い、第八章の二人の男。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 二人が争い、第三者が裁きを求められるか、立ち会い、決着しない。
- **Meaningful variation:** 決着しない理由が違う。客から金を取る仕掛け、互いに相手の得手になる決め方を拒むこと〔V01 s017.b0153–0155〕〔V01 s017.b0199〕、当の女の子がどちらも選ばないこと。
- **Counterinstances:** 第一章の昇格試験は、決着する。
- **Competing grouping:** 争いの空しさという主題。〈旅の途中〉の二章だけの笑い。
- **Confidence:** 中。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.11。
- **Allowed scope of generalization:** 争いについての巻の立場にはしない。

### WW-X-0345 — 第十一章の旅の魔女と、母またはニケ

- **Units:** 話の中の旅の魔女（WW-SUB-036）〔V01 s025.b0252–0262〕と、WW-SUB-026、WW-SUB-045。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** 旅の魔女である。語り手と瓜二つだったと言われる〔V01 s025.b0259〕。
- **Meaningful variation:** 女性の話は、一人の申告である。名は言われない。時期は、女性の年恰好と当時の年頃から、語り手の親の世代の若い頃と推せるだけである〔V01 s025.b0058〕〔V01 s025.b0259〕〔外部知識の混入の疑い〕。
- **Counterinstances:** 語り手は、母を思い出さない。ニケの本の話にも、触れない。
- **Competing grouping:** 母の若い頃。よく似た他人。本の中の人との重ね合わせ。
- **Confidence:** 結びつきの確度は低。〔外部知識の混入の疑い〕
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3、F 3。
- **Allowed scope of generalization:** 足りない証拠：名、確かな時期、または母の経歴。結ばない。

### WW-X-0346 — 北の大国

- **Units:** 第十章の、万病薬の噂のある国〔V01 s022.b0105〕と、後の章の国々。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** 語り手は、その国へ向かうと言い〔V01 s024.b0155〕、北へ飛ぶ〔V01 s024.b0166〕。
- **Meaningful variation:** 第十一章の国へは、商人の評判を聞いて向かう〔V01 s025.b0004–0012〕。
- **Counterinstances:** 第十一章から第十四章に、北、万病薬、ミナへの言及はない。
- **Competing grouping:** 次の章の国がそれだとする読み。支えはない。
- **Confidence:** 結びつきの確度は低。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3、E 6。
- **Allowed scope of generalization:** 足りない証拠：国の位置か、ミナの消息。

### WW-X-0347 — 第十二章の地図の村

- **Units:** 第十二章の村〔V01 s026.b0005〕と、第六章の村、第十章の村。
- **Relation type:** UNRESOLVED（同一は除かれる）
- **Evidence of identity or analogy:** 村長がいる。
- **Meaningful variation:** 第十二章の村には泊まった。ほかの二つには泊まっていない〔V01 s016.b0277–0286〕〔V01 s024.b0152–0154〕。
- **Counterinstances:** 同じ村とする読みは、成り立たない。
- **Competing grouping:** この巻に書かれない村。
- **Confidence:** 別の村だとする確度は高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3、E 2（WW-T-0312）。
- **Allowed scope of generalization:** 章の連続の証拠に使わない。

### WW-X-0348 — 巨漢の故郷と、語り手の次の国

- **Units:** 第三章の、語り手が向かう国と巨漢の出身国〔V01 s013.b0010〕〔V01 s013.b0031〕、第五章と第八章の行き先〔V01 s015.b0144〕〔V01 s018.b0007〕。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** 第三章の巨漢は、語り手の行き先の国の出だと言う〔V01 s013.b0031〕。
- **Meaningful variation:** 第五章では、この先の国に竜がいると言う。第八章では、故郷へ帰る〔V01 s018.b0241〕。
- **Counterinstances:** 三つの国が同じか、別かを言う文がない。 追記 — WW-CP-01（2026-12-23、WW-R-9027）：同じ国とする読みに不利な行：〔V01 s013.b0034〕〔V01 s018.b0007〕〔V01 s018.b0008〕。
- **Competing grouping:** 同じ国。別々の国。
- **Confidence:** 決まらない。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。
- **Allowed scope of generalization:** 足りない証拠：国の名か、位置。

### WW-X-0349 — 三人の王女

- **Units:** 第七章の王女様（WW-SUB-021）〔V01 s017.b0144〕、第十一章の話の中の王女（WW-SUB-035）〔V01 s025.b0242〕、第十二章のミラロゼ（WW-SUB-040）〔V01 s026.b0085〕。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 王女という呼び名。
- **Meaningful variation:** 争う妻、美醜を逆にした人、国を滅ぼした人。
- **Counterinstances:** 互いへの言及がない。
- **Competing grouping:** 国を動かす王女という主題。三例とも、動かし方が違う。
- **Confidence:** 別人だとする確度は高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.11。
- **Allowed scope of generalization:** 同じ人として扱わない。

### WW-X-0350 — めでたし

- **Units:** 第五章〔V01 s015.b0163〕、第八章〔V01 s018.b0241〕〔V01 s018.b0269〕、第十一章〔V01 s025.b0267〕。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 昔話の結びを、今の出来事に付ける。
- **Meaningful variation:** 第五章では、語り手が、めでたくない結末に付ける〔V01 s015.b0162–0163〕。第八章の二例は、滑稽な大団円に付ける〔V01 s018.b0241〕〔V01 s018.b0269〕。第十一章では、女性が、自分の話に付ける。
- **Counterinstances:** 重い結末の章では、語り手はこの句を使わない。
- **Competing grouping:** 皮肉。話を閉じる合図。
- **Confidence:** 高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.11。
- **Allowed scope of generalization:** 第十一章の女性と語り手を結ぶ証拠にしない。

### WW-X-0351 — 国の感想を問われる

- **Units:** 第二章〔V01 s012.b0171–0172〕、第七章〔V01 s017.b0217–0221〕、第十一章〔V01 s025.b0296–0299〕、第十四章〔V01 s031.b0192–0193〕。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 土地の人に、国か景色の感想を問われて答える。
- **Meaningful variation:** 楽しかった、と答える。平和だと答えて、心の中で留保する。変だと答える。とっても、と答える。
- **Counterinstances:** ほかの章では、問われない。
- **Competing grouping:** 愛想と本音の出し分け。国ごとの違い。
- **Confidence:** 所在は高。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.6。
- **Allowed scope of generalization:** 答えを、国への評価の全体とは見ない。

### WW-X-0352 — 初めの章と終わりの章

- **Units:** WW-U-0301 と WW-U-0314。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 第十四章が、第一章の衝突を思い出す〔V01 s029.b0157〕。門での歓迎〔V01 s009.b0016〕〔V01 s029.b0024〕、若い魔法使いへの助言、三つの部材にまたがる作り、別れの贈り物がある。
- **Meaningful variation:** 魔法を使えない人を入れない国と、使えない人のために譲る国〔V01 s009.b0022〕〔V01 s029.b0141〕。贈る側と、贈られる側。
- **Counterinstances:** 旅立ちは第十三章にあり、時期の上での初めと終わりではない。
- **Competing grouping:** 理想の国への到達。作りの対。前者は、順序が決まらないので採らない。
- **Confidence:** 対の存在は中から高。意味は中。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 1。
- **Allowed scope of generalization:** 旅の進歩の証拠にしない。


Rows WW-X-0601 to WW-X-0767 relate units of WW-MAIN-V02, many of them to units of V01. Chapter numbers are V02 chapters unless 第一巻 is written. Every V02 edge marked `SAME_REFERENT_CONFIRMED` or `SAME_EVENT_RETOLD` has the reviewer's disposition and a `WW-R` row (WW-R-0601 to 0613), recorded in section 6 of the [transaction record](transactions/WW-TX-0002/WW_TX_0002_TRANSACTION_RECORD.md) and in the [evidence register](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER.md). The narrators of the eight V02 units in which no name is given keep their own `WW-SUB` identifiers and stay `POSSIBLE_SAME_REFERENT` with Elaina. WW-X-0747 (the tree) and WW-X-0767 (the rain shelter) were one proposed edge, split under WW-R-0613 so that each edge has one type. The V02 records were built from the principal's one-line rows and their locators; for edges outside the reviewed identity table, the fields for counterinstances (and, where so stated, variation and confidence) are not filled here, the argument is in the route, and the gap is an evidence debt of the reading (V02 精読 K).

### WW-X-0601 — WW-SUB-052 と WW-SUB-001

- **Units:** WW-U-0601（プロローグ）、WW-U-0301（第一巻第一章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-052 と WW-SUB-001。 主任が査読に示した材料：雲のような色の髪、黒のローブと三角帽子、星のブローチ、魔女で旅人、折り返す名乗り〔V02 s011.b0007–0010〕〔V02 s011.b0021–0022〕。 査読の処分と主任の扱い：受け入れる。強さは変わらない。第二十三行の確認で第二十四行の灰色の髪が及ぶが、確認には上げない。 〔V02 s011.b0008–0010〕〔V01 s009.b0007–0009〕 追記 — WW-CP-01（2026-12-23、WW-R-9021）：上に挙げた名乗りの型は、独立の支えにも補いにも数えない〔V03 s028.b0138–0140〕〔V05 s027.b0011–0012〕。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ身なりの別の旅の魔女。第二巻の本文に兆しはないが、名もない。第三巻は、灰色の髪の別の魔女〔V03 s028.b0071〕と、似た昔の旅の魔女〔V03 s028.b0232–0234〕を出す（WW-R-9020、2026-12-23）。別番号のまま。巻の段で添えた物語の外の材料：口絵の紹介文がプロローグの一文とイレイナの名を一つの紙面に並べる〔V02 画像 images/00002.jpeg〕〔V02 s011.b0010〕。版の側の表示なので根拠に加えない。
- **Confidence:** 中から高（査読の時は高い）。査読の第1行 KEEP_POSSIBLE。 理由：髪と身分と装い。装いは魔女一般の印で、灰色の髪の別の魔女を除けない。0746 と、WW-X-0745 により一緒に動かす。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0601。[V02 精読](readings/WW_MAIN_V02_READING.md) G、I。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0602 — 名乗りの句と折り返しの型

- **Units:** WW-U-0601（プロローグ）、WW-U-0301（第一巻第一章）、WW-U-0304（第一巻第四章）、WW-U-0306（第一巻第六章）、WW-U-0308（第一巻第八章）、WW-U-0311（第一巻第十一章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 名乗りの句と折り返しの型。 〔V02 s011.b0021–0022〕〔V01 s009.b0008–0010〕〔V01 s014.b0329〕〔V01 s016.b0006〕〔V01 s018.b0006〕〔V01 s025.b0009〕
- **Meaningful variation:** 違いは自賛と取り消しの不在、単位の最終行という位置
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0601。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0603 — 平原、草花、空の語の似寄り

- **Units:** WW-U-0601（プロローグ）、WW-U-0314（第一巻第十四章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 平原、草花、空の語の似寄り（第一巻の結び）。 〔V02 s011.b0004–0005〕〔V01 s031.b0331–0335〕
- **Meaningful variation:** 同じ場所とする材料なし
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0601。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0604 — 第一章の語り手と第一巻のイレイナ

- **Units:** WW-U-0602（第一章）、WW-U-0307（第一巻第七章）、WW-U-0314（第一巻第十四章）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Tier:** 名の段：確認。旅路の段：共有（WW-GR-0005 の (2)、WW-R-9037）。2026-12-23。
- **Evidence of identity or analogy:** 第一章の語り手と第一巻のイレイナ。 主任が査読に示した材料：門での名乗り、旅の魔女、若さ〔V02 s012.b0018–0020〕。 査読の処分と主任の扱い：SAME_REFERENT_CONFIRMED（WW-R-0601）。 〔V02 s012.b0018–0020〕〔V01 s017.b0008〕〔V01 s029.b0014〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ名の別の若い旅の魔女。兆しはない。魔女名、師、故郷、髪の色はこの章に出ない
- **Confidence:** 確認。査読の第2行 CONFIRM。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0602。[V02 精読](readings/WW_MAIN_V02_READING.md) I。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この辺が結ぶ指示物または出来事の同一だけ。解釈や性向の一般化には使わない。

### WW-X-0605 — 〈魔法使いの国〉と〈魔法使いのための国〉

- **Units:** WW-U-0602（第一章）、WW-U-0301（第一巻第一章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 〈魔法使いの国〉と〈魔法使いのための国〉。 〔V01 s009.b0022〕〔V02 s012.b0042〕
- **Meaningful variation:** 同じ国ではない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0602。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0606 — 場違いな問いの混じる入国審査

- **Units:** WW-U-0602（第一章）、WW-U-0307（第一巻第七章）、WW-U-0314（第一巻第十四章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 場違いな問いの混じる入国審査。 〔V02 s012.b0021–0028〕〔V01 s017.b0016–0020〕〔V01 s029.b0019–0022〕
- **Meaningful variation:** 反例は第一巻第十四章
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0602。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0607 — 下に見る相手で憂さを晴らす理屈

- **Units:** WW-U-0602（第一章）、WW-U-0311（第一巻第十一章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 下に見る相手で憂さを晴らす理屈。 〔V02 s012.b0109〕〔V01 s025.b0276–0282〕
- **Meaningful variation:** 語る側と利益が逆
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0602。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0608 — 軽い言葉が後に重く働く輪郭

- **Units:** WW-U-0602（第一章）、WW-U-0306（第一巻第六章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 軽い言葉が後に重く働く輪郭。 〔V02 s012.b0131〕〔V02 s012.b0160〕〔V01 s016.b0248〕
- **Meaningful variation:** 未試験。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 弱い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0602。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0609 — WW-SUB-057 と WW-SUB-001

- **Units:** WW-U-0603（第二章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-057 と WW-SUB-001。 主任が査読に示した材料：魔女様という呼び方、杖、三角帽子、ほうき、話し方〔V02 s013.b0034〕〔V02 s013.b0116〕〔V02 s013.b0126〕。 査読の処分と主任の扱い：受け入れる。高いから下げる（R-02）。 〔V02 s013.b0034〕〔V02 s013.b0116〕〔V02 s013.b0126〕
- **Meaningful variation:** 呼び方と装いは魔女一般の目印、話し方は全章に共通
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 仕事で村を回る別の魔女。旅人だという言葉も、髪の色もない。前の章の直後にあることは根拠にしない
- **Confidence:** 中程度。査読の第3行 KEEP_POSSIBLE。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0603。[V02 精読](readings/WW_MAIN_V02_READING.md) E、F。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0610 — 第一巻第四章の占い師の商売

- **Units:** WW-U-0603（第二章）、WW-U-0304（第一巻第四章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 第一巻第四章の占い師の商売。 〔V01 s014.b0157〕〔V02 s013.b0029–0031〕〔V02 s013.b0135〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0603。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0611 — 争う二つの集団の前の魔女

- **Units:** WW-U-0603（第二章）、WW-U-0307（第一巻第七章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 争う二つの集団の前の魔女（第一巻第七章）。 〔V01 s017.b0208–0209〕〔V02 s013.b0011〕〔V02 s013.b0152〕
- **Meaningful variation:** 同じ土地ではない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0603。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0612 — 伏せて後で明かす語り

- **Units:** WW-U-0603（第二章）、WW-U-0301（第一巻第一章）、WW-U-0304（第一巻第四章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 伏せて後で明かす語り（第一巻第一章、第四章）。 〔V01 s009.b0460–0461〕〔V01 s014.b0293〕〔V02 s013.b0011–0013〕〔V02 s013.b0148–0151〕
- **Meaningful variation:** ここでは反対の向きのことを言う
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0603。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0613 — 敵意の向きで得る平和

- **Units:** WW-U-0603（第二章）、WW-U-0311（第一巻第十一章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 敵意の向きで得る平和（第一巻第十一章）。 〔V01 s025.b0278–0282〕〔V02 s013.b0152〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0603。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0614 — 第三章の語り手と WW-SUB-001

- **Units:** WW-U-0604（第三章）、WW-U-0309（第一巻第九章）、WW-U-0312（第一巻第十二章）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Tier:** 名の段：確認。旅路の段：共有（WW-GR-0005 の (2)、WW-R-9037）。2026-12-23。
- **Evidence of identity or analogy:** 第三章の語り手と WW-SUB-001。 主任が査読に示した材料：名と魔女名の両方の名乗り〔V02 s014.b0193〕。第一巻の授与の場面と合う〔V01 s021.b0006〕。 査読の処分と主任の扱い：SAME_REFERENT_CONFIRMED（WW-R-0602）。 〔V02 s014.b0193〕〔V01 s021.b0006〕〔V01 s026.b0246〕
- **Meaningful variation:** 名と魔女名の両方が合う
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ名と魔女名を持つ別人。魔女名が一人に一つかどうかは、ここでは示されない。兆しはない
- **Confidence:** 確認。査読の第6行 CONFIRM。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0604。[V02 精読](readings/WW_MAIN_V02_READING.md) I。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この辺が結ぶ指示物または出来事の同一だけ。解釈や性向の一般化には使わない。

### WW-X-0615 — 自賛、問い、答え、取り消しの名乗り

- **Units:** WW-U-0604（第三章）、WW-U-0301（第一巻第一章）、WW-U-0601（プロローグ）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 自賛、問い、答え、取り消しの名乗り。 〔V02 s014.b0010–0014〕〔V01 s009.b0008–0010〕〔V02 s011.b0021–0022〕
- **Meaningful variation:** プロローグの取り消しのない型（WW-X-0602）と並べる
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0604。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0616 — 〈めでたしめでたし〉の結び

- **Units:** WW-U-0604（第三章）、WW-U-0305（第一巻第五章）、WW-U-0308（第一巻第八章）、WW-U-0311（第一巻第十一章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 〈めでたしめでたし〉の結び。 〔V02 s014.b0369–0371〕〔V01 s015.b0163〕〔V01 s018.b0241〕〔V01 s025.b0267〕
- **Meaningful variation:** ここでは語り手がすぐ打ち消す
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0604。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0617 — 隣り合う二国と王の子の結婚

- **Units:** WW-U-0604（第三章）、WW-U-0307（第一巻第七章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 隣り合う二国と王の子の結婚（第一巻第七章）。 〔V02 s014.b0093–0100〕〔V02 s016.b0061〕〔V01 s017.b0109〕〔V01 s017.b0114〕
- **Meaningful variation:** 同じ国ではない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0604。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0618 — 連れ去りをめぐる食い違う証言

- **Units:** WW-U-0604（第三章）、WW-U-0303（第一巻第三章）、WW-U-0308（第一巻第八章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 連れ去りをめぐる食い違う証言（第一巻第三章、第八章）。 〔V02 s014.b0068〕〔V02 s014.b0364〕〔V01 s013.b0054–0055〕〔V01 s018.b0224–0225〕
- **Meaningful variation:** 向きが逆
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0604。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0619 — 後日の噂を〈とか、ないとか〉でぼかす結び

- **Units:** WW-U-0604（第三章）、WW-U-0308（第一巻第八章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 後日の噂を〈とか、ないとか〉でぼかす結び（第一巻第八章）。 〔V02 s016.b0060〕〔V01 s018.b0277〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0604。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0620 — 金貨十枚という額が前章と同じ

- **Units:** WW-U-0604（第三章）、WW-U-0603（第二章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 金貨十枚という額が前章と同じ。 〔V02 s013.b0114〕〔V02 s014.b0109〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0604。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 同定の証拠にしない

### WW-X-0621 — 旅をやめた後への仮定の言及

- **Units:** WW-U-0604（第三章）、WW-U-0306（第一巻第六章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 旅をやめた後への仮定の言及（第一巻第六章）。 〔V02 s016.b0046〕〔V01 s016.b0287〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0604。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0622 — パンへの弱さ

- **Units:** WW-U-0604（第三章）、WW-U-0311（第一巻第十一章）、WW-U-0307（第一巻第七章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** パンへの弱さ。 〔V02 s014.b0170–0177〕〔V01 s025.b0121〕〔V01 s017.b0023–0024〕
- **Meaningful variation:** 第一巻第十一章の語り手の同定への支えはごく小さい
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0604。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0623 — WW-SUB-068 と WW-SUB-001

- **Units:** WW-U-0605（第四章）、WW-U-0604（第三章）、WW-U-0312（第一巻第十二章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-068 と WW-SUB-001。 主任が査読に示した材料：よそから来た若い女性、口癖の〈いや本当に。〉〔V02 s017.b0014〕〔V02 s017.b0032〕〔V02 s017.b0046〕。 査読の処分と主任の扱い：受け入れる。中から高から下げる（R-02）。第十七行の材料は対抗の理由を弱めるだけで、強さを上げない。 〔V02 s017.b0032〕〔V02 s017.b0046〕〔V02 s014.b0114〕〔V01 s026.b0018〕
- **Meaningful variation:** 口癖はありふれた言い回しで語りの声の一致を言うだけ。身分の標識はない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 別の若い旅の女性。魔女のしるしが一つもなく、〈お嬢さん〉と呼ばれる
- **Confidence:** 中程度。査読の第4行 KEEP_POSSIBLE。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0605。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0624 — 〈人は見かけによらない〉の言い回し

- **Units:** WW-U-0605（第四章）、WW-U-0304（第一巻第四章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈人は見かけによらない〉の言い回し（第一巻第四章）。 〔V02 s017.b0042〕〔V01 s014.b0322〕
- **Meaningful variation:** 意味を持たせない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0605。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0625 — 普通の国と、秘密への期待

- **Units:** WW-U-0605（第四章）、WW-U-0311（第一巻第十一章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 普通の国と、秘密への期待（第一巻第十一章）。 〔V02 s017.b0018–0027〕〔V01 s025.b0053〕
- **Meaningful variation:** ここでは期待が外れたまま終わる
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0605。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0626 — WW-SUB-071 と WW-SUB-001

- **Units:** WW-U-0606（第五章）、WW-U-0313（第一巻第十三章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-071 と WW-SUB-001。 主任が査読に示した材料：灰色の髪、魔女で旅人、名乗り、母親のお下がりの服〔V02 s018.b0007–0009〕〔V02 s018.b0203〕。第一巻の旅立ちの服と合う〔V01 s027.b0118–0120〕。 査読の処分と主任の扱い：受け入れる。経歴の一致は強さを上げるが、確認の根拠にしない。 〔V02 s018.b0007〕〔V02 s018.b0203〕〔V01 s027.b0118–0120〕 追記 — WW-CP-01（2026-12-23、WW-R-9021）：上に挙げた名乗りの型は、独立の支えにも補いにも数えない〔V03 s028.b0138–0140〕〔V05 s027.b0011–0012〕。
- **Meaningful variation:** 経歴の一致。対抗する分け方は、母の服を着る別の灰色の髪の魔女で、第二巻の本文にその兆しはない（後の巻は対抗の欄、WW-R-9093）。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 母の服を着る別の灰色の髪の魔女。第二巻に兆しはない。第三巻は、灰色の髪の別の魔女〔V03 s028.b0071〕と、似た昔の旅の魔女〔V03 s028.b0232–0234〕を出す（WW-R-9093、2026-12-23）。お下がりがどの服かは明示されない
- **Confidence:** とても高い。査読の第5行 KEEP_POSSIBLE。 追記 — WW-CP-01（2026-12-23、WW-R-9038）：確認に上げない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0606。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0627 — 名乗りの句の三度目

- **Units:** WW-U-0606（第五章）、WW-U-0601（プロローグ）、WW-U-0604（第三章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 名乗りの句の三度目。 〔V02 s018.b0007–0010〕〔V02 s011.b0021–0022〕〔V02 s014.b0011–0014〕 追記 — WW-CP-01（2026-12-23、WW-R-9038）：WW-X-0602、WW-X-0615 に続く。
- **Meaningful variation:** 称えるのは自由で、無言だけが続く
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 程度を記さない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0606。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0628 — 短い感想が相手の都合で受け取られる

- **Units:** WW-U-0606（第五章）、WW-U-0602（第一章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 短い感想が相手の都合で受け取られる（第一章）。 〔V02 s018.b0072–0075〕〔V02 s012.b0131–0133〕
- **Meaningful variation:** ここでは無害
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0606。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0629 — 意図しないまま国に影響を与える

- **Units:** WW-U-0606（第五章）、WW-U-0602（第一章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 意図しないまま国に影響を与える（第一章）。 〔V02 s018.b0184〕〔V02 s018.b0219〕〔V02 s012.b0160–0162〕
- **Meaningful variation:** 影響の向きは違う
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0606。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0630 — 奇抜な格好、普通の国という語の似寄り

- **Units:** WW-U-0606（第五章）、WW-U-0605（第四章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 奇抜な格好、普通の国という語の似寄り（前章）。 〔V02 s018.b0136〕〔V02 s017.b0018〕〔V02 s017.b0024〕
- **Meaningful variation:** 同じ国とも、泥棒の国ともしない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0606。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0631 — 見かけで人を量る国

- **Units:** WW-U-0606（第五章）、WW-U-0311（第一巻第十一章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 見かけで人を量る国（第一巻第十一章）。 〔V02 s018.b0054–0057〕〔V02 s018.b0162–0168〕〔V01 s025.b0124〕〔V01 s025.b0145–0147〕
- **Meaningful variation:** 基準の固定と入れ替わりが違う
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0606。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0632 — 金貨で態度が変わる

- **Units:** WW-U-0606（第五章）、WW-U-0603（第二章）、WW-U-0604（第三章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 金貨で態度が変わる（この巻の第二章、第三章）。 〔V02 s018.b0185–0191〕〔V02 s013.b0114–0117〕〔V02 s016.b0053〕
- **Meaningful variation:** 限定つき。第二章の語り手は名が未確認
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0606。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0633 — 第六章の語り手と WW-SUB-001

- **Units:** WW-U-0607（第六章）、WW-U-0307（第一巻第七章）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Tier:** 名の段：確認。旅路の段：共有（WW-GR-0005 の (2)、WW-R-9037）。2026-12-23。
- **Evidence of identity or analogy:** 第六章の語り手と WW-SUB-001。 主任が査読に示した材料：役人の呼び方、本人の名乗り、灰色の髪の魔女〔V02 s019.b0103–0109〕〔V02 s019.b0164〕。 査読の処分と主任の扱い：SAME_REFERENT_CONFIRMED（WW-R-0603）。 〔V02 s019.b0103〕〔V02 s019.b0109〕〔V02 s019.b0164〕〔V01 s017.b0008〕
- **Meaningful variation:** 名と身分と髪。魔女名は出ない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ名の別の旅の魔女。兆しはない。魔女名は出ない
- **Confidence:** 確認。査読の第7行 CONFIRM。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。[V02 精読](readings/WW_MAIN_V02_READING.md) I。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この辺が結ぶ指示物または出来事の同一だけ。解釈や性向の一般化には使わない。

### WW-X-0634 — 返事のない妹に話し続ける兄と姉

- **Units:** WW-U-0607（第六章）、WW-U-0302（第一巻第二章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 返事のない妹に話し続ける兄と姉（第一巻第二章）。 〔V02 s019.b0422〕〔V02 s019.b0449–0454〕〔V01 s012.b0231–0236〕
- **Meaningful variation:** 成り立ちと、語り手が留まるかどうかが違う（第一巻の側の語り手は WW-SUB-004。WW-X-0301 により POSSIBLE_SAME_REFERENT、高。確認ではない）
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0635 — 括弧のない、相手に向けた語り

- **Units:** WW-U-0607（第六章）、WW-U-0605（第四章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 括弧のない、相手に向けた語り（第四章）。 〔V02 s019.b0521–0544〕〔V02 s017.b0004–0027〕
- **Meaningful variation:** 働きは違う
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0636 — 三人称で始めて〈私〉へ移る型

- **Units:** WW-U-0607（第六章）、WW-U-0601（プロローグ）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 三人称で始めて〈私〉へ移る型（プロローグ）。 〔V02 s019.b0012〕〔V02 s019.b0103–0107〕〔V02 s011.b0021–0022〕
- **Meaningful variation:** 見る目の中心は少女で、名乗りの句はない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0637 — 旅についていくという申し出を断る

- **Units:** WW-U-0607（第六章）、WW-U-0312（第一巻第十二章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 旅についていくという申し出を断る（第一巻第十二章）。 〔V02 s019.b0621–0623〕〔V01 s026.b0410–0414〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0638 — 教えること

- **Units:** WW-U-0607（第六章）、WW-U-0301（第一巻第一章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 教えること（第一巻第一章のサヤ）。 〔V02 s019.b0278–0290〕〔V01 s009.b0331〕
- **Meaningful variation:** 上達を自分の教え方のせいかと言う所も似る
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0639 — 報酬の放棄。WW-X-0632 の、金で態度が変わる型への反例

- **Units:** WW-U-0607（第六章）、WW-U-0604（第三章）、WW-U-0606（第五章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 報酬の放棄。WW-X-0632 の、金で態度が変わる型への反例。 〔V02 s019.b0591–0595〕〔V02 s016.b0053〕〔V02 s018.b0189〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0640 — 〈逃げては駄目〉と、母の〈逃げること〉

- **Units:** WW-U-0607（第六章）、WW-U-0313（第一巻第十三章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 〈逃げては駄目〉と、母の〈逃げること〉。 〔V02 s019.b0563–0565〕〔V01 s027.b0084〕
- **Meaningful variation:** 矛盾ではない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0641 — パンを好むこと。WW-X-0622 に続く

- **Units:** WW-U-0607（第六章）、WW-U-0604（第三章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** パンを好むこと。WW-X-0622 に続く。 〔V02 s019.b0012〕〔V02 s019.b0111–0120〕〔V02 s019.b0582–0583〕〔V02 s014.b0170–0177〕
- **Meaningful variation:** 名のない章の同定には使わない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0642 — 銅貨一枚の値

- **Units:** WW-U-0607（第六章）、WW-U-0304（第一巻第四章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 銅貨一枚の値。 〔V02 s019.b0030〕〔V01 s014.b0008〕
- **Meaningful variation:** 国が違う
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0643 — 伏せて後で明かす語り。WW-X-0612 に続く

- **Units:** WW-U-0607（第六章）、WW-U-0603（第二章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 伏せて後で明かす語り。WW-X-0612 に続く。 〔V02 s019.b0124–0125〕〔V02 s019.b0145〕〔V02 s013.b0011–0013〕
- **Meaningful variation:** ここでは、反対のことは言わず、言い残す
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0644 — 章の中で二度書かれる同じ出来事

- **Units:** WW-U-0607（第六章）。
- **Relation type:** SAME_EVENT_RETOLD
- **Evidence of identity or analogy:** 章の中で二度書かれる同じ出来事（屋台の呼びかけ、役人への問い、パン屋）。 〔V02 s019.b0097–0099〕〔V02 s019.b0151–0152〕〔V02 s019.b0130〕〔V02 s019.b0519〕〔V02 s019.b0013–0025〕〔V02 s019.b0533–0537〕
- **Meaningful variation:** 語り手の結びつけ（b0141、b0522、b0523）と日の数え方が決め手。最初の動きの語り手は決まらないまま（第八行）
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 別の指示物か別の機会とする分け方。査読の処分とともに退けた（取引記録 第 6 節）。
- **Confidence:** 確認。査読の補遺 CONFIRM、三組とも、WW-R-0612。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。[V02 精読](readings/WW_MAIN_V02_READING.md) H、I、K。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この辺が結ぶ指示物または出来事の同一だけ。解釈や性向の一般化には使わない。

### WW-X-0645 — 長く留まること。第一巻の〈長居はできません〉への反例

- **Units:** WW-U-0607（第六章）、WW-U-0314（第一巻第十四章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 長く留まること。第一巻の〈長居はできません〉（WW-OE-0487）への反例。 〔V02 s019.b0285〕〔V02 s019.b0322〕〔V02 s019.b0608–0610〕〔V01 s031.b0029〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0607。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0646 — WW-SUB-085 と WW-SUB-001

- **Units:** WW-U-0608（第七章）、WW-U-0312（第一巻第十二章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-085 と WW-SUB-001。 主任が査読に示した材料：魔女で旅人、ほうき、丁寧な毒舌、〈もはや〉の意味の〈よもや〉〔V02 s021.b0008〕〔V02 s021.b0033〕。灰の魔女と名乗る章と同じ言葉の癖〔V01 s026.b0015〕〔V01 s026.b0364〕。 査読の処分と主任の扱い：受け入れる。高いから下げる（R-02）。〈よもや〉は同定の支えから外す（R-03）。 〔V02 s021.b0008〕〔V02 s021.b0033〕〔V01 s026.b0246〕
- **Meaningful variation:** 未試験。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 別の旅の魔女。名、髪、服、ブローチがない。言葉の癖は、書き手の癖でもありうる。別番号のまま
- **Confidence:** 中程度。査読の第9行 KEEP_POSSIBLE。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0608。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 〈よもや〉は同定の支えにしない。

### WW-X-0647 — 先払いを求める

- **Units:** WW-U-0608（第七章）、WW-U-0603（第二章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 先払いを求める（第二章）。 〔V02 s021.b0019〕〔V02 s013.b0039〕
- **Meaningful variation:** 理由が違う。どちらの語り手も名がない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0608。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0648 — ソリで人を引く

- **Units:** WW-U-0608（第七章）、WW-U-0604（第三章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** ソリで人を引く（第三章）。 〔V02 s021.b0031〕〔V02 s014.b0071–0073〕
- **Meaningful variation:** 同定にも前後にも使わない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0608。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0649 — 不在の人の手紙

- **Units:** WW-U-0608（第七章）、WW-U-0310（第一巻第十章）、WW-U-0312（第一巻第十二章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 不在の人の手紙（第一巻第十章、第十二章）。 〔V02 s021.b0099–0101〕〔V01 s024.b0093–0094〕〔V01 s024.b0108–0110〕〔V01 s026.b0378–0379〕
- **Meaningful variation:** ここでは宛名の人が読んだと書かれない。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 弱い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0608。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0650 — 親が残したものを子が受け取る

- **Units:** WW-U-0608（第七章）、WW-U-0606（第五章）、WW-U-0607（第六章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 親が残したものを子が受け取る（第五章、第六章）。 〔V02 s021.b0095〕〔V02 s018.b0203〕〔V02 s019.b0187〕
- **Meaningful variation:** 並びの効果にとどめる。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 低い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0608。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0651 — 〈もはや〉の意味の〈よもや〉

- **Units:** WW-U-0608（第七章）、WW-U-0610（第九章）、WW-U-0301（第一巻第一章）、WW-U-0302（第一巻第二章）、WW-U-0311（第一巻第十一章）、WW-U-0312（第一巻第十二章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈もはや〉の意味の〈よもや〉（第一巻）。 〔V02 s021.b0033〕〔V02 s024.b0052〕〔V01 s011.b0012〕〔V01 s012.b0012〕〔V01 s025.b0184〕〔V01 s026.b0015〕〔V01 s026.b0364〕
- **Meaningful variation:** 両巻の地の文に七例、本文に名の出る章にも出ない章にも出る。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0608。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この叙述の声の特徴で、同定の支えにしない（査読 R-03）

### WW-X-0652 — 第八章の語り手と WW-SUB-001

- **Units:** WW-U-0609（第八章）、WW-U-0309（第一巻第九章）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Tier:** 名の段：確認。旅路の段：共有（WW-GR-0005 の (2)、WW-R-9037）。2026-12-23。
- **Evidence of identity or analogy:** 第八章の語り手と WW-SUB-001。 主任が査読に示した材料：サヤの呼び方、地の文の魔女名、偽の文書の名〔V02 s022.b0135〕〔V02 s022.b0153〕〔V02 s022.b0307〕。帽子を譲った過去〔V02 s022.b0131〕。 査読の処分と主任の扱い：SAME_REFERENT_CONFIRMED（WW-R-0604）。 〔V02 s022.b0135〕〔V02 s022.b0153〕〔V01 s021.b0006〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ名と魔女名と過去を持つ別人。考えにくい
- **Confidence:** 確認。査読の第10行 CONFIRM。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0609。[V02 精読](readings/WW_MAIN_V02_READING.md) I。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この辺が結ぶ指示物または出来事の同一だけ。解釈や性向の一般化には使わない。

### WW-X-0653 — 第八章のサヤと WW-SUB-002

- **Units:** WW-U-0609（第八章）、WW-U-0301（第一巻第一章）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** 第八章のサヤと WW-SUB-002。 主任が査読に示した材料：名、〈ぼく〉、短い黒髪、譲られた帽子、東の故郷の習わし〔V02 s022.b0126–0132〕〔V02 s022.b0463〕〔V02 s022.b0489〕。第一巻と合う〔V01 s009.b0172〕〔V01 s009.b0499–0506〕。 査読の処分と主任の扱い：SAME_REFERENT_CONFIRMED（WW-R-0605）。第一巻第六章の見習い（WW-X-0305）には広げない。 〔V02 s022.b0126–0135〕〔V01 s009.b0172〕〔V01 s009.b0499–0506〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ名の別の人。互いに再会と認めているので、成り立たない
- **Confidence:** 確認。査読の第11行 CONFIRM。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0609。[V02 精読](readings/WW_MAIN_V02_READING.md) E、I。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この辺が結ぶ指示物または出来事の同一だけ。解釈や性向の一般化には使わない。

### WW-X-0654 — 会いに行く、待つ、という言葉

- **Units:** WW-U-0609（第八章）、WW-U-0301（第一巻第一章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 会いに行く、待つ、という言葉（第一巻第一章の後日談）。 〔V01 s011.b0030–0033〕〔V02 s022.b0494–0497〕 追記 — WW-CP-01（2026-12-23、WW-R-9038）：指すものは約束。
- **Meaningful variation:** 同じ約束が本人に届く。成就は部分的。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 別の人、物または出来事とする分け方。本文はそれを退けない。
- **Confidence:** 程度を記さない。査読の処分を得ていないので確認にしない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0609。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0655 — 分身としての贈り物

- **Units:** WW-U-0609（第八章）、WW-U-0301（第一巻第一章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 分身としての贈り物（第一巻第一章）。 〔V01 s009.b0501〕〔V02 s022.b0472〕
- **Meaningful variation:** 向きが逆
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0609。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0656 — 貰い物を避ける旅人の考え

- **Units:** WW-U-0609（第八章）、WW-U-0314（第一巻第十四章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 貰い物を避ける旅人の考え（第一巻第十四章）。 〔V01 s031.b0292–0296〕〔V02 s022.b0475–0481〕
- **Meaningful variation:** 言葉まで近い。避けようという考えは二度とも通らないが、物を受け取るのは第二巻だけである（WW-R-9091、2026-12-23）
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0609。[V02 精読](readings/WW_MAIN_V02_READING.md) F。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0657 — 代償を払う大きな術

- **Units:** WW-U-0609（第八章）、WW-U-0312（第一巻第十二章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 代償を払う大きな術（第一巻第十二章のミラロゼ）。 〔V01 s026.b0380〕〔V01 s026.b0387〕〔V02 s022.b0243–0244〕〔V02 s022.b0420〕
- **Meaningful variation:** 戻り方は同じでない。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 低い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0609。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0658 — 不満な人を追い出して成る国

- **Units:** WW-U-0609（第八章）、WW-U-0311（第一巻第十一章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 不満な人を追い出して成る国（第一巻第十一章）。 〔V01 s025.b0276〕〔V02 s022.b0261–0263〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0609。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0659 — 無報酬。WW-X-0632 への反例、WW-X-0639 に続く

- **Units:** WW-U-0609（第八章）、WW-U-0607（第六章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 無報酬（第六章）。WW-X-0632 への反例、WW-X-0639 に続く。 〔V02 s022.b0455–0458〕〔V02 s019.b0591〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0609。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0660 — 伏せて後で明かす語り。WW-X-0612、0643 に続く

- **Units:** WW-U-0609（第八章）、WW-U-0603（第二章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 伏せて後で明かす語り。WW-X-0612、0643 に続く。 〔V02 s022.b0096〕〔V02 s022.b0290–0292〕〔V02 s022.b0319–0323〕〔V02 s013.b0011–0013〕
- **Meaningful variation:** ここでは伏せていると告げる
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0609。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0661 — 〈ストレス発散〉

- **Units:** WW-U-0609（第八章）、WW-U-0602（第一章）、WW-U-0311（第一巻第十一章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈ストレス発散〉（第一巻第十一章、この巻の第一章）。 〔V02 s022.b0118〕〔V02 s012.b0109〕〔V01 s025.b0278〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0609。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0662 — 第九章の語り手と WW-SUB-001

- **Units:** WW-U-0610（第九章）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Tier:** 名の段：確認。旅路の段：共有（WW-GR-0005 の (2)、WW-R-9037）。2026-12-23。
- **Evidence of identity or analogy:** 第九章の語り手と WW-SUB-001。 主任が査読に示した材料：男への名乗り〔V02 s024.b0041〕。第一巻第一章の治療、懇願、ブローチを自分の経験として思い出し、ブローチを指で確かめる〔V02 s024.b0050–0053〕〔V01 s009.b0105〕〔V01 s009.b0270–0271〕〔V01 s009.b0461–0462〕。 査読の処分と主任の扱い：SAME_REFERENT_CONFIRMED（WW-R-0606）。 〔V02 s024.b0041〕〔V02 s024.b0050–0053〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ名で、同じ経験を持つ別の旅の魔女。考えにくい。魔女名と髪の色はこの章に出ない
- **Confidence:** 確認。査読の第12行 CONFIRM。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。[V02 精読](readings/WW_MAIN_V02_READING.md) I。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この辺が結ぶ指示物または出来事の同一だけ。解釈や性向の一般化には使わない。

### WW-X-0663 — 怪我を治した相手に頼まれる一件。語り手が自分で似ていると言う

- **Units:** WW-U-0610（第九章）、WW-U-0301（第一巻第一章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 怪我を治した相手に頼まれる一件（第一巻第一章）。語り手が自分で似ていると言う。 〔V02 s024.b0050–0053〕〔V01 s009.b0105〕〔V01 s009.b0270–0271〕〔V01 s009.b0452〕〔V01 s009.b0461–0462〕
- **Meaningful variation:** 参照される出来事は同じ、場面どうしは SITUATION_VARIATION。今度の頼み手は身分と目的を隠す。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0664 — 仲の悪い隣どうしと強すぎる武器

- **Units:** WW-U-0610（第九章）、WW-U-0603（第二章）、WW-U-0604（第三章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 仲の悪い隣どうしと強すぎる武器（この巻の第二章、第三章）。 〔V02 s013.b0142〕〔V02 s016.b0059–0061〕〔V02 s024.b0264–0268〕〔V01 s017.b0219〕
- **Meaningful variation:** 結末は三通りで、旅人が和解させる型は立たない。第一巻第七章は一つの国の二つの文化で、ここに入れない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0665 — 噓は鞘という前章の論

- **Units:** WW-U-0610（第九章）、WW-U-0609（第八章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 噓は鞘という前章の論。 〔V02 s022.b0424–0425〕〔V02 s024.b0217〕〔V02 s024.b0250〕
- **Meaningful variation:** 配列の働きで、本文どうしの参照はない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0666 — 行く末を知らないと断る結び

- **Units:** WW-U-0610（第九章）、WW-U-0304（第一巻第四章）、WW-U-0307（第一巻第七章）、WW-U-0604（第三章）、WW-U-0606（第五章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 行く末を知らないと断る結び（第一巻第四章、第七章、この巻の第三章、第五章）。 〔V02 s024.b0263–0264〕〔V01 s014.b0380–0381〕〔V01 s017.b0221–0224〕〔V02 s016.b0059〕〔V02 s018.b0217〕
- **Meaningful variation:** ここでは予測と願いを添える
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0667 — 〈先を急いでいる〉という断り。WW-X-0331 の型の続き

- **Units:** WW-U-0610（第九章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 〈先を急いでいる〉という断り。WW-X-0331 の型の続き。 〔V02 s024.b0043〕〔V02 s024.b0179〕
- **Meaningful variation:** 二度目は明らかな口実
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0668 — 文書が噓や真相を運ぶ

- **Units:** WW-U-0610（第九章）、WW-U-0608（第七章）、WW-U-0609（第八章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 文書が噓や真相を運ぶ（第七章、第八章）。 〔V02 s021.b0099–0101〕〔V02 s022.b0306〕〔V02 s024.b0125–0129〕
- **Meaningful variation:** 配列の模様。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 弱い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0669 — 伏せて後で明かす語り。WW-X-0612、0643、0660 に続く

- **Units:** WW-U-0610（第九章）、WW-U-0609（第八章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 伏せて後で明かす語り。WW-X-0612、0643、0660 に続く。 〔V02 s024.b0125–0130〕〔V02 s024.b0151〕〔V02 s024.b0230〕〔V02 s022.b0096〕
- **Meaningful variation:** ここでは紙を見せて中身を伏せ、時の印をつけて戻る
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0670 — 金と旅人

- **Units:** WW-U-0610（第九章）、WW-U-0603（第二章）。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** 金と旅人。 〔V02 s024.b0257〕〔V02 s024.b0220–0221〕〔V02 s013.b0142〕
- **Meaningful variation:** WW-X-0632、0639、0659 に関わる。第二章で両側に売った件とは対応する
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 結ぶ読み。支えが欠けるので採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 口止め料を求めるが、行方が決まらないので、どちらの型の例にもしない。

### WW-X-0671 — 〈白々しい〉

- **Units:** WW-U-0610（第九章）、WW-U-0604（第三章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈白々しい〉（第三章）。 〔V02 s024.b0162〕〔V02 s024.b0231〕〔V02 s014.b0142〕
- **Meaningful variation:** 第三章は語り手自身、ここは他人に付ける
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0672 — 恩恵の敬語〈差し上げる〉

- **Units:** WW-U-0610（第九章）、WW-U-0603（第二章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 恩恵の敬語〈差し上げる〉（第二章）。 〔V02 s024.b0174〕〔V02 s024.b0217〕〔V02 s024.b0258〕〔V02 s013.b0131〕
- **Meaningful variation:** 第二章は台詞に二度、地の文に一度〔V02 s013.b0151〕。第九章は地の文に多く、台詞にもある〔V02 s024.b0250〕。WW-X-0742 を見る。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0673 — 建前を言い直す語り

- **Units:** WW-U-0610（第九章）、WW-U-0604（第三章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 建前を言い直す語り（第三章）。 〔V02 s024.b0115–0116〕〔V02 s014.b0020〕
- **Meaningful variation:** 第三章は実利の冗談、ここは動揺の白状
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0674 — 〈もはや〉の意味の〈よもや〉。WW-X-0651 に続く

- **Units:** WW-U-0610（第九章）、WW-U-0608（第七章）、WW-U-0301（第一巻第一章）、WW-U-0312（第一巻第十二章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈もはや〉の意味の〈よもや〉。WW-X-0651 に続く。 〔V02 s024.b0052〕〔V02 s021.b0033〕〔V01 s011.b0012〕〔V01 s026.b0015〕
- **Meaningful variation:** 名乗った語り手の章にも出る。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 叙述の声の特徴で、第七章の同定の支えにしない（査読 R-03）

### WW-X-0675 — 傷を治す魔法

- **Units:** WW-U-0610（第九章）、WW-U-0301（第一巻第一章）。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** 傷を治す魔法（第一巻第一章の時間逆転の魔法）。 〔V02 s024.b0026–0027〕〔V01 s009.b0099–0100〕〔V01 s009.b0105〕
- **Meaningful variation:** 同じ魔法かは UNRESOLVED。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 結ぶ読み。支えが欠けるので採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0610。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 結ばない。

### WW-X-0676 — 第十章の語り手と WW-SUB-001

- **Units:** WW-U-0611（第十章）、WW-U-0309（第一巻第九章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 第十章の語り手（WW-SUB-100）と WW-SUB-001。 主任が査読に示した材料：〈私の師匠たるフラン先生〉と再会し、今も旅をする魔女〔V02 s025.b0004〕〔V02 s025.b0055〕〔V02 s025.b0070〕。第一巻でフランの弟子はイレイナ〔V01 s019.b0267〕〔V01 s019.b0319〕。再会の会話が第一巻の会話に続く〔V01 s031.b0003–0008〕。 査読の処分と主任の扱い：受け入れる。フランの弟子が一人だと本文は言わない。 〔V02 s025.b0004〕〔V02 s025.b0070〕〔V01 s019.b0319〕
- **Meaningful variation:** 未試験。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** フランの別の弟子で旅をする人。第一巻の生徒たちは旅人ではない。名も外見も出ない
- **Confidence:** とても高い。査読の第14行 KEEP_POSSIBLE。 追記 — WW-CP-01（2026-12-23、WW-R-9038）：査読は強さを変えなかった。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0611。[V02 精読](readings/WW_MAIN_V02_READING.md) C、E、I、J。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0677 — 第十章のフランと WW-SUB-003

- **Units:** WW-U-0611（第十章）、WW-U-0314（第一巻第十四章）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** 第十章のフランと WW-SUB-003。 主任が査読に示した材料：名、〈先生〉、弟子との再会、〈ニケの冒険譚〉への好み〔V02 s025.b0004–0005〕〔V01 s031.b0008〕。 査読の処分と主任の扱い：SAME_REFERENT_CONFIRMED（WW-R-0607）。 〔V02 s025.b0004–0005〕〔V01 s031.b0008〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ名の別の魔女。師弟の再会と本の話まで合うので考えにくい。銅像や本の〈魔女フラン〉は、同じ人を指すが、国の人々の像である
- **Confidence:** 確認。査読の第15行 CONFIRM。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0611。[V02 精読](readings/WW_MAIN_V02_READING.md) E、I。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この辺が結ぶ指示物または出来事の同一だけ。解釈や性向の一般化には使わない。

### WW-X-0678 — 師との再会

- **Units:** WW-U-0611（第十章）、WW-U-0314（第一巻第十四章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 師との再会（第一巻第十四章）。 〔V02 s025.b0004–0005〕〔V01 s029.b0284–0287〕〔V01 s031.b0003–0008〕〔V01 s031.b0048–0049〕
- **Meaningful variation:** SAME_EVENT_RETOLD は査読の処分を得ていないので立てない。INFERENCE、高い。会話は第一巻の隙間を補う。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 別の人、物または出来事とする分け方。本文はそれを退けない。
- **Confidence:** 高い。同じ出来事の別の場面と見る。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0611。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0679 — 〈ニケの冒険譚〉

- **Units:** WW-U-0611（第十章）、WW-U-0313（第一巻第十三章）、WW-U-0314（第一巻第十四章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 〈ニケの冒険譚〉（同じ作品）。 〔V02 s025.b0005〕〔V01 s027.b0008〕〔V01 s027.b0013–0016〕〔V01 s031.b0003–0015〕
- **Meaningful variation:** 師と弟子の憧れが同じ本に由来する。WW-X-0311 に材料を一つ加えるが、決め手ではない。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 別の人、物または出来事とする分け方。本文はそれを退けない。
- **Confidence:** とても高い。 追記 — WW-CP-01（2026-12-23、WW-R-9038）：題の一致。査読の処分を得ていないので確認にしない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0611。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0680 — 書店で知人の名を見つけ、立ち読みを咎められて買う

- **Units:** WW-U-0611（第十章）、WW-U-0301（第一巻第一章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 書店で知人の名を見つけ、立ち読みを咎められて買う（第一巻の後日談）。 〔V02 s025.b0064–0081〕〔V01 s011.b0013–0023〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0611。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0681 — 旅の話を聞かせてと頼む人

- **Units:** WW-U-0611（第十章）、WW-U-0313（第一巻第十三章）、WW-U-0314（第一巻第十四章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 旅の話を聞かせてと頼む人（第一巻の母）。 〔V02 s025.b0057〕〔V01 s027.b0144〕〔V01 s031.b0323〕
- **Meaningful variation:** WW-OE-0489 の約束に加わる
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0611。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0682 — 〈伝説〉の名と、入れ物の中の紙

- **Units:** WW-U-0611（第十章）、WW-U-0608（第七章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 〈伝説〉の名と、入れ物の中の紙（第七章の伝説のギャンブラー）。 〔V02 s025.b0029〕〔V02 s021.b0038〕〔V02 s021.b0101〕
- **Meaningful variation:** 未試験。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 弱い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0611。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0683 — 他人の言葉を借りて、元の向きと違う所に使う

- **Units:** WW-U-0611（第十章）、WW-U-0610（第九章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 他人の言葉を借りて、元の向きと違う所に使う（前の章の補佐官の言葉）。 〔V02 s025.b0032〕〔V02 s025.b0105〕〔V02 s024.b0148〕〔V02 s024.b0262〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0611。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0684 — フランの〈放浪者〉の名乗り

- **Units:** WW-U-0611（第十章）、WW-U-0309（第一巻第九章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** フランの〈放浪者〉の名乗り（第一巻）。 〔V01 s021.b0010〕〔V02 s025.b0005〕 追記 — WW-CP-01（2026-12-23、WW-R-9038）：指すものは師のかつての旅。
- **Meaningful variation:** かつての旅（時期は書かれない）で、全くの作り話ではなかったと分かる。矛盾しない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 別の人、物または出来事とする分け方。本文はそれを退けない。
- **Confidence:** 程度を記さない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0611。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0685 — 〈て〉止めの突っ込み

- **Units:** WW-U-0611（第十章）、WW-U-0604（第三章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈て〉止めの突っ込み（第三章）。 〔V02 s025.b0065〕〔V02 s014.b0072〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0611。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0686 — 知っていて正さない語り手

- **Units:** WW-U-0611（第十章）、WW-U-0608（第七章）、WW-U-0610（第九章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 知っていて正さない語り手（第七章、第九章）。 〔V02 s025.b0104〕〔V02 s021.b0047–0049〕〔V02 s024.b0130〕
- **Meaningful variation:** 動機はそれぞれ違う
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0611。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0687 — 三冊の本

- **Units:** WW-U-0612（第十一章）、WW-U-0611（第十章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 三冊の本（第十章）。 〔V02 s025.b0081〕〔V02 s026.b0178〕
- **Meaningful variation:** 題は出ない。別の本の読みは残る。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 別の人、物または出来事とする分け方。本文はそれを退けない。
- **Confidence:** 高い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。[V02 精読](readings/WW_MAIN_V02_READING.md) C、E、F、I。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0688 — 名乗りの問いと答え

- **Units:** WW-U-0612（第十一章）、WW-U-0601（プロローグ）、WW-U-0604（第三章）、WW-U-0606（第五章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 名乗りの問いと答え（プロローグ、第三章、第五章）。 〔V02 s026.b0039–0041〕〔V02 s026.b0227–0228〕〔V02 s011.b0021–0022〕〔V02 s014.b0011–0012〕〔V02 s018.b0008–0009〕
- **Meaningful variation:** ここでは答えが会話になり、自慢が自白になる
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0689 — 石

- **Units:** WW-U-0612（第十一章）、WW-U-0603（第二章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 石（第二章では村人が語り手に投げた）。 〔V02 s013.b0146〕〔V02 s026.b0035–0038〕
- **Meaningful variation:** 第二章の語り手は未確認
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0690 — 語り手のいた国が前後で変わる

- **Units:** WW-U-0612（第十一章）、WW-U-0602（第一章）、WW-U-0606（第五章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 語り手のいた国が前後で変わる（第一章の列車、第五章の流行）。 〔V02 s012.b0162〕〔V02 s018.b0217〕〔V02 s026.b0241〕
- **Meaningful variation:** 向きは三通り
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0691 — 美しさの自賛

- **Units:** WW-U-0612（第十一章）、WW-U-0604（第三章）、WW-U-0311（第一巻第十一章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 美しさの自賛（第三章）。 〔V02 s014.b0011〕〔V02 s026.b0237〕〔V02 s026.b0245–0247〕〔V01 s025.b0139–0140〕
- **Meaningful variation:** ここでは他人の反応が付く。第一巻第十一章は反例
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0692 — 長い滞在。WW-X-0645 に続く

- **Units:** WW-U-0612（第十一章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 長い滞在。WW-X-0645 に続く。 〔V02 s026.b0008〕〔V02 s026.b0146〕〔V02 s026.b0177〕
- **Meaningful variation:** 理由は休暇
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0693 — 体裁のよい理由の後に本音を置く

- **Units:** WW-U-0612（第十一章）、WW-U-0604（第三章）、WW-U-0610（第九章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 体裁のよい理由の後に本音を置く（第三章、第九章）。 〔V02 s026.b0171–0173〕〔V02 s014.b0019–0020〕〔V02 s024.b0115–0116〕
- **Meaningful variation:** WW-X-0673 に続く
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0694 — 〈友人〉と〈ただの知り合い〉

- **Units:** WW-U-0612（第十一章）、WW-U-0609（第八章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈友人〉と〈ただの知り合い〉（第八章）。 〔V02 s026.b0207–0212〕〔V02 s022.b0215〕
- **Meaningful variation:** 二例だけ
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0695 — 〈どこかで見たやり取り〉

- **Units:** WW-U-0612（第十一章）、WW-U-0610（第九章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈どこかで見たやり取り〉（第九章の〈どこかでやったことのあるやり取り〉）。 〔V02 s026.b0205〕〔V02 s024.b0050〕
- **Meaningful variation:** 指す先は違う
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0696 — 諺で閉じる

- **Units:** WW-U-0612（第十一章）、WW-U-0608（第七章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 諺で閉じる（第七章）。 〔V02 s026.b0243〕〔V02 s021.b0105〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0697 — 魔女の装いを外す日

- **Units:** WW-U-0612（第十一章）、WW-U-0605（第四章）、WW-U-0606（第五章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 魔女の装いを外す日。 〔V02 s026.b0008〕〔V02 s017.b0046〕〔V02 s018.b0059–0064〕
- **Meaningful variation:** 外見で語り手を同定する手順（WW-X-0316）が使えない例。第四章の語り手の同定の対抗を弱める。第五章の、帽子だけを残す魔法使い
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0698 — 傍点の働き：第十一章と第六章

- **Units:** WW-U-0612（第十一章）、WW-U-0610（第九章）、WW-U-0607（第六章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 傍点の働き：第十一章と第六章。 〔V02 s026.b0126〕〔V02 s024.b0207〕〔V02 s019.b0484〕
- **Meaningful variation:** 第十一章の傍点〔V02 s026.b0126〕は裏の意味の印ではなく、第六章の傍点〔V02 s019.b0484〕は裏の意味の印である。第九章の同じ語には傍点がない〔V02 s024.b0207〕。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。[V02 精読](readings/WW_MAIN_V02_READING.md) G。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0699 — 新聞の見出しの変質者と、第四章の泥棒の格好

- **Units:** WW-U-0612（第十一章）、WW-U-0605（第四章）。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** 新聞の見出しの変質者と、第四章の泥棒の格好。 〔V02 s026.b0012〕〔V02 s017.b0032〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 結ぶ読み。支えが欠けるので採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 結ばない

### WW-X-0700 — 第十一章の語り手と WW-SUB-001

- **Units:** WW-U-0612（第十一章）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Tier:** 名の段：確認。旅路の段：共有（WW-GR-0005 の (2)、WW-R-9037）。2026-12-23。
- **Evidence of identity or analogy:** 第十一章の語り手と WW-SUB-001。 主任が査読に示した材料：調査員への名乗り〔V02 s026.b0085〕。旅人〔V02 s026.b0084〕。前の章の三冊の本〔V02 s026.b0178〕。 査読の処分と主任の扱い：SAME_REFERENT_CONFIRMED（WW-R-0608）。第四行の強さは上げない。 〔V02 s026.b0085〕〔V02 s026.b0178〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ名の別の旅人。考えにくい。この日は魔女の格好をしていない〔V02 s026.b0008〕ので、外見の目印はない。これは 4 の対抗の分け方（魔女のしるしがない）を弱める
- **Confidence:** 確認。査読の第17行 CONFIRM。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0612。[V02 精読](readings/WW_MAIN_V02_READING.md) I。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この辺が結ぶ指示物または出来事の同一だけ。解釈や性向の一般化には使わない。

### WW-X-0701 — 第十二章の語り手と WW-SUB-001

- **Units:** WW-U-0613（第十二章）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Tier:** 名の段：確認。旅路の段：共有（WW-GR-0005 の (2)、WW-R-9037）。2026-12-23。
- **Evidence of identity or analogy:** 第十二章の語り手と WW-SUB-001。 主任が査読に示した材料：名乗り〈灰の魔女イレイナ〉〔V02 s027.b0126〕。 査読の処分と主任の扱い：SAME_REFERENT_CONFIRMED（WW-R-0609）。 〔V02 s027.b0126〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ名の別の魔女。考えにくい
- **Confidence:** 確認。査読の第18行 CONFIRM。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。[V02 精読](readings/WW_MAIN_V02_READING.md) I。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この辺が結ぶ指示物または出来事の同一だけ。解釈や性向の一般化には使わない。

### WW-X-0702 — 〈めでたしめでたし〉。WW-X-0616 に続く

- **Units:** WW-U-0613（第十二章）、WW-U-0604（第三章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 〈めでたしめでたし〉。WW-X-0616 に続く。 〔V02 s027.b0175〕〔V02 s014.b0369–0371〕
- **Meaningful variation:** ここでは打ち消さない。第一巻 WW-X-0350
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0703 — 前半の言葉が最後に本人に返る閉じ方

- **Units:** WW-U-0613（第十二章）、WW-U-0608（第七章）、WW-U-0612（第十一章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 前半の言葉が最後に本人に返る閉じ方（第七章、第十一章）。 〔V02 s027.b0177〕〔V02 s029.b0081〕〔V02 s021.b0105〕〔V02 s026.b0243〕
- **Meaningful variation:** WW-X-0696 に続く
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0704 — 同じ国への再訪

- **Units:** WW-U-0613（第十二章）、WW-U-0607（第六章）、WW-U-0306（第一巻第六章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 同じ国への再訪。この巻で唯一。第六章の〈もう戻らない〉、第一巻第六章の〈また来ます〉。 〔V02 s029.b0017–0029〕〔V02 s019.b0585〕〔V01 s016.b0286〕〔V01 s016.b0307〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0705 — ふつうに話されない言葉の二重鉤括弧

- **Units:** WW-U-0613（第十二章）、WW-U-0609（第八章）、WW-U-0611（第十章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** ふつうに話されない言葉の二重鉤括弧（第八章の筆談、第十章の用途）。 〔V02 s027.b0051〕〔V02 s022.b0221〕〔V02 s025.b0005〕
- **Meaningful variation:** 中身は章ごと
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。[V02 精読](readings/WW_MAIN_V02_READING.md) G。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0706 — 句読点のない早口で場を切り上げる

- **Units:** WW-U-0613（第十二章）、WW-U-0606（第五章）、WW-U-0610（第九章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 句読点のない早口で場を切り上げる（第五章、第九章）。 〔V02 s027.b0126〕〔V02 s018.b0035〕〔V02 s024.b0043〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0707 — 壊した物を魔法で戻す。ここでは使えない

- **Units:** WW-U-0613（第十二章）、WW-U-0612（第十一章）、WW-U-0301（第一巻第一章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 壊した物を魔法で戻す（第十一章、第一巻第一章）。ここでは使えない。 〔V02 s027.b0086〕〔V02 s026.b0080〕〔V01 s009.b0099–0101〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0708 — 〈責任〉。前の章では他人に求め、ここでは自分に当てる

- **Units:** WW-U-0613（第十二章）、WW-U-0612（第十一章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 〈責任〉。前の章では他人に求め、ここでは自分に当てる。 〔V02 s029.b0098〕〔V02 s026.b0064〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0709 — 過ぎた場面の挿絵を後の場面の途中に置く

- **Units:** WW-U-0613（第十二章）。 追記 — WW-CP-01（2026-12-23、WW-R-9038）：WW-U-0604（第三章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 過ぎた場面の挿絵を後の場面の途中に置く（第三章）。 〔V02 画像 images/00024.jpeg、配置 s028.b0001〕〔V02 画像 images/00012.jpeg、配置 s015.b0001〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0710 — 狩る側が狩られる側に似る

- **Units:** WW-U-0613（第十二章）。 追記 — WW-CP-01（2026-12-23、WW-R-9038）：WW-U-0612（第十一章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 狩る側が狩られる側に似る（第十一章の題）。 〔V02 s027.b0302–0305〕〔V02 s010.b0014〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0711 — 初めの枠を捨てるのが遅い

- **Units:** WW-U-0613（第十二章）、WW-U-0604（第三章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 初めの枠を捨てるのが遅い（第三章の恋人の取り違え）。 〔V02 s027.b0122–0150〕〔V02 s014.b0259–0261〕
- **Meaningful variation:** 未試験。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中程度。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0712 — 書かれたものによる後出しの説明

- **Units:** WW-U-0613（第十二章）、WW-U-0608（第七章）、WW-U-0610（第九章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 書かれたものによる後出しの説明（第七章の手紙、第九章の手紙）。 〔V02 s029.b0049–0078〕〔V02 s021.b0099–0101〕〔V02 s024.b0238–0241〕
- **Meaningful variation:** 未試験。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 弱い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0713 — 第十三章の語り手と WW-SUB-001

- **Units:** WW-U-0614（第十三章）、WW-U-0314（第一巻第十四章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 第十三章の語り手（WW-SUB-125）と WW-SUB-001。 主任が査読に示した材料：雲と同じような色の髪、瑠璃色の瞳、黒のローブと三角帽子、星のブローチ、魔女で旅人、名乗りの型〔V02 s030.b0006–0010〕。第一巻の結びの灰色の髪と瑠璃色の瞳〔V01 s031.b0335〕。 査読の処分と主任の扱い：受け入れる。瞳の色が加わるが、名も経歴の一致もない。 〔V02 s030.b0006–0010〕〔V01 s031.b0335〕 追記 — WW-CP-01（2026-12-23、WW-R-9021）：上に挙げた名乗りの型は、独立の支えにも補いにも数えない〔V03 s028.b0138–0140〕〔V05 s027.b0011–0012〕。
- **Meaningful variation:** 未試験。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ身なりの別の旅の魔女。第二巻に兆しはない。第三巻は、灰色の髪の別の魔女〔V03 s028.b0071〕と、似た昔の旅の魔女〔V03 s028.b0232–0234〕を出す（WW-R-9093、2026-12-23）。経歴の一致はない。巻の段で添えた物語の外の材料：あとがきが〈雪国と砂漠〉の旅人をイレイナと呼ぶ〔V02 s035.b0008〕。本文の〈砂漠〉は兵士の台詞だけで〔V02 s030.b0133〕、語り手のいる場所とは書かれない。根拠に加えない。
- **Confidence:** 高い。査読の第19行 KEEP_POSSIBLE。 追記 — WW-CP-01（2026-12-23、WW-R-9038）：査読は強さを変えなかった。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0614。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0714 — 名乗りの型

- **Units:** WW-U-0614（第十三章）、WW-U-0601（プロローグ）、WW-U-0604（第三章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 名乗りの型（WW-X-0601、WW-X-0688）。 〔V02 s030.b0009–0011〕〔V02 s011.b0021–0022〕〔V02 s014.b0011–0014〕
- **Meaningful variation:** 問いの前に惨状が置かれ、冗談がない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0614。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0715 — 大切な人の病のために故郷を出る

- **Units:** WW-U-0614（第十三章）、WW-U-0310（第一巻第十章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 大切な人の病のために故郷を出る（第一巻第十章のミナ）。 〔V02 s030.b0076–0079〕〔V01 s022.b0103〕〔V01 s024.b0090–0111〕
- **Meaningful variation:** 同じ人ではない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0614。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0716 — 死を告げる場合と告げない場合

- **Units:** WW-U-0614（第十三章）、WW-U-0607（第六章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 死を告げる場合と告げない場合（第六章）。 〔V02 s030.b0146〕〔V02 s019.b0563〕
- **Meaningful variation:** 関わりの長さと残れるかの違い
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0614。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0717 — 対立する二者の間に立つ

- **Units:** WW-U-0614（第十三章）、WW-U-0610（第九章）。 追記 — WW-CP-01（2026-12-23、WW-R-9038）：WW-U-0603（第二章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 対立する二者の間に立つ（第二章、第九章）。 〔V02 s030.b0136〕〔V02 s030.b0145〕〔V02 s024.b0233–0258〕
- **Meaningful variation:** 第二章の語り手は未確認。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 弱い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0614。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0718 — 字面に誤りのない答えで知っていることを隠す。WW-X-0686 に続く

- **Units:** WW-U-0614（第十三章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 字面に誤りのない答えで知っていることを隠す。WW-X-0686 に続く。 〔V02 s030.b0069〕〔V02 s030.b0101〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0614。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0719 — 本当に言いたいことを相手の前で言わず、地の文に置く

- **Units:** WW-U-0614（第十三章）、WW-U-0602（第一章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 本当に言いたいことを相手の前で言わず、地の文に置く（第一章の結び）。 〔V02 s030.b0151–0152〕〔V02 s012.b0178–0179〕
- **Meaningful variation:** 未試験。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 弱い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0614。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0720 — 〈申し分程度〉

- **Units:** WW-U-0614（第十三章）、WW-U-0610（第九章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈申し分程度〉（第九章）。 〔V02 s030.b0005〕〔V02 s024.b0122〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0614。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0721 — 真実と噓

- **Units:** WW-U-0614（第十三章）、WW-U-0609（第八章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 真実と噓（第八章の鞘）。 〔V02 s030.b0109〕〔V02 s022.b0399〕〔V02 s022.b0425〕
- **Meaningful variation:** この章の行いの正当化には使わない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0614。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0722 — 託された物を運ぶか返すか

- **Units:** WW-U-0614（第十三章）、WW-U-0302（第一巻第二章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 託された物を運ぶか返すか（第一巻第二章の花束）。 〔V02 s030.b0107〕〔V01 s012.b0059〕
- **Meaningful variation:** 第一巻の側の語り手は WW-SUB-004。WW-X-0301 により POSSIBLE_SAME_REFERENT、高。確認ではない。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 程度を記さない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0614。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0723 — 先の断定の強さ

- **Units:** WW-U-0614（第十三章）、WW-U-0606（第五章）、WW-U-0610（第九章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 先の断定の強さ（第五章の〈きっと〉、第九章の〈知るところではありません〉）。 〔V02 s030.b0147–0149〕〔V02 s018.b0217〕〔V02 s024.b0263〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0614。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0724 — 結果を見た後の自分への評価

- **Units:** WW-U-0614（第十三章）、WW-U-0602（第一章）、WW-U-0613（第十二章）、WW-U-0303（第一巻第三章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 結果を見た後の自分への評価（第一章では書かれない、第十二章では〈責任〉、ここでは自責）。 〔V02 s030.b0146〕〔V02 s012.b0162–0171〕〔V02 s029.b0098〕〔V01 s013.b0078〕
- **Meaningful variation:** 第一巻第三章の〈関係のない物語〉と対照
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0614。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0725 — 第十四章の語り手と WW-SUB-001

- **Units:** WW-U-0615（第十四章）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Tier:** 名の段：確認。旅路の段：共有（WW-GR-0005 の (2)、WW-R-9037）。2026-12-23。
- **Evidence of identity or analogy:** 第十四章の語り手と WW-SUB-001。 主任が査読に示した材料：名乗り〈イレイナといいます〉〈灰の魔女です〉〔V02 s031.b0060〕〔V02 s031.b0127〕。 査読の処分と主任の扱い：SAME_REFERENT_CONFIRMED（WW-R-0610）。 〔V02 s031.b0060〕〔V02 s031.b0127〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ名の別の魔女。考えにくい
- **Confidence:** 確認。査読の第20行 CONFIRM。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 精読](readings/WW_MAIN_V02_READING.md) I。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この辺が結ぶ指示物または出来事の同一だけ。解釈や性向の一般化には使わない。

### WW-X-0726 — ルシエと、口調を作る村が送った工作員

- **Units:** WW-U-0615（第十四章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** ルシエ（WW-SUB-132）と、口調を作る村が送った工作員。 主任が査読に示した材料：村は工作員を送り丸め込まれた〔V02 s031.b0046〕。ルシエは村から偵察に来た〔V02 s031.b0186–0188〕。語り手の〈どこかで聞いた話〉〔V02 s031.b0189〕。一か月後に同じ村にいて〈今回も村の意向〉〔V02 s033.b0261〕。 査読の処分と主任の扱い：受け入れる。番号はまとめない。〈今回も〉は語り手の推量。 〔V02 s031.b0046〕〔V02 s031.b0186–0189〕〔V02 s033.b0261〕
- **Meaningful variation:** 未試験。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 村が別の工作員も送った読み。本文に兆しはない。本文は同じ人だと言わない
- **Confidence:** 高い。査読の第21行 KEEP_POSSIBLE。 追記 — WW-CP-01（2026-12-23、WW-R-9038）：番号はまとめない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 精読](readings/WW_MAIN_V02_READING.md) F、J。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0727 — 黒い子猫とネコ神さま

- **Units:** WW-U-0615（第十四章）。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** 黒い子猫（WW-SUB-138）とネコ神さま（WW-SUB-131）。 主任が査読に示した材料：黒い毛と青い瞳、同じ言い回し、生まれた時期、〈最期〉、同じ名と読める文〔V02 s033.b0239〕〔V02 s033.b0281–0283〕〔V02 s033.b0296〕。 査読の処分と主任の扱い：変えない。縁の種類を UNRESOLVED の一つにそろえる（前の行は二つの種類を並べていた）。 〔V02 s033.b0239〕〔V02 s033.b0281–0283〕〔V02 s031.b0246〕〔V02 s031.b0250〕
- **Meaningful variation:** 番号は別のまま。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 似た毛並みの別の子猫に、同じ名を贈った読み。尾の数は書かれない
- **Confidence:** 未決。査読の第 22 行が確認したのは、二つを結ばない扱いである。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 精読](readings/WW_MAIN_V02_READING.md) B、J。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 生まれ変わりの証拠にも、別の猫の証拠にもしない。

### WW-X-0728 — 印刷されない名の二つの評の文

- **Units:** WW-U-0615（第十四章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 印刷されない名の二つの評の文（〈けれど〉と〈けれども〉）。 〔V02 s033.b0233〕〔V02 s033.b0296〕
- **Meaningful variation:** 同じ名は INFERENCE、高い
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 高い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 精読](readings/WW_MAIN_V02_READING.md) B。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0729 — 〈戻るという約束〉の国と第十二章の国

- **Units:** WW-U-0615（第十四章）、WW-U-0613（第十二章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 〈戻るという約束〉の国と第十二章の国。 〔V02 s033.b0248〕〔V02 s029.b0017〕〔V02 s029.b0021–0023〕
- **Meaningful variation:** 〈約束〉の語と合わない。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 別の人、物または出来事とする分け方。本文はそれを退けない。
- **Confidence:** HYPOTHESIS、低いから中。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 精読](readings/WW_MAIN_V02_READING.md) C、J。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0730 — 去った土地への再訪。ここで戻るのは国でなく村で、国の行方は話で知る

- **Units:** WW-U-0615（第十四章）、WW-U-0613（第十二章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 去った土地への再訪（WW-X-0704 に続く）。ここで戻るのは国でなく村で、国の行方は話で知る。 〔V02 s033.b0249〕〔V02 s033.b0264–0269〕〔V02 s029.b0028–0037〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0731 — 訪れた人が帰らない場所と、免れる語り手

- **Units:** WW-U-0615（第十四章）、WW-U-0302（第一巻第二章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 訪れた人が帰らない場所と、免れる語り手（第一巻第二章の花畑）。 〔V02 s031.b0038〕〔V02 s033.b0064〕〔V01 s012.b0117〕
- **Meaningful variation:** 免れる理由が、魔女であることから体質に変わる（第一巻の側の語り手は WW-SUB-004。WW-X-0301 により POSSIBLE_SAME_REFERENT、高。確認ではない）
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0732 — 使命を忘れて魅入られる使者

- **Units:** WW-U-0615（第十四章）、WW-U-0612（第十一章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 使命を忘れて魅入られる使者（第十一章の調査員）。 〔V02 s031.b0184–0192〕〔V02 s026.b0242〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0733 — 死と再び生まれること

- **Units:** WW-U-0615（第十四章）。 追記 — WW-CP-01（2026-12-23、WW-R-9027）：WW-U-0613（第十二章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 死と再び生まれること（第十二章の題）。 〔V02 s033.b0049–0054〕〔V02 s010.b0015〕〔V02 s010.b0017〕
- **Meaningful variation:** 第十二章では、死者がグールとして再び動き、性分の一部が残るとされる〔V02 s029.b0084–0096〕。第十四章の死と新しい子猫とは、同じ人が続くかどうかの示され方が違う。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 弱い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0734 — 疫病

- **Units:** WW-U-0615（第十四章）、WW-U-0614（第十三章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 疫病（第十三章）。 〔V02 s033.b0038〕〔V02 s030.b0076〕
- **Meaningful variation:** 同じ疫病とする材料はない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0735 — 杖と手。杖は魔法で出せるが握る手が要る

- **Units:** WW-U-0615（第十四章）、WW-U-0301（第一巻第一章）、WW-U-0602（第一章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 杖と手。杖は魔法で出せるが握る手が要る（第一巻第一章のブローチと道具、第一章の魔法使いと人間）。 〔V02 s031.b0345〕〔V02 s033.b0145〕〔V02 s033.b0169〕〔V01 s009.b0097〕〔V01 s009.b0206〕〔V02 s012.b0111〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0736 — 憎まれる役を共同体のために引き受け、理由を後で読み手に明かす

- **Units:** WW-U-0615（第十四章）、WW-U-0603（第二章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 憎まれる役を共同体のために引き受け、理由を後で読み手に明かす（第二章）。 〔V02 s033.b0184–0201〕〔V02 s013.b0146–0153〕
- **Meaningful variation:** 第二章の語り手は未確認
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0737 — 噓

- **Units:** WW-U-0615（第十四章）、WW-U-0609（第八章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 噓（第八章の噓のつけない国）。 〔V02 s033.b0201〕〔V02 s022.b0008〕
- **Meaningful variation:** 未試験。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 弱い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0738 — 代名詞に付く傍点

- **Units:** WW-U-0615（第十四章）、WW-U-0606（第五章）、WW-U-0607（第六章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 代名詞に付く傍点（第五章、第六章）。 〔V02 s031.b0018〕〔V02 s033.b0199〕〔V02 s018.b0163〕〔V02 s019.b0429〕
- **Meaningful variation:** 人の数と正体に関わる
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 精読](readings/WW_MAIN_V02_READING.md) G。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0739 — 聞いた身の上話を三人称の要約に移し、ダッシュの台詞で戻る

- **Units:** WW-U-0615（第十四章）、WW-U-0607（第六章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 聞いた身の上話を三人称の要約に移し、ダッシュの台詞で戻る（第六章のエリーゼ）。 〔V02 s033.b0031–0070〕〔V02 s019.b0184〕〔V02 s019.b0205〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0740 — 時間の移動の宣言

- **Units:** WW-U-0615（第十四章）、WW-U-0610（第九章）、WW-U-0614（第十三章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 時間の移動の宣言（第九章、第十三章では白丸と一文だけ）。 〔V02 s031.b0031〕〔V02 s033.b0247〕〔V02 s024.b0228–0230〕〔V02 s030.b0115–0118〕
- **Meaningful variation:** 程度の差。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 精読](readings/WW_MAIN_V02_READING.md) G。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0741 — 二重鉤括弧で引かれる規則

- **Units:** WW-U-0615（第十四章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 二重鉤括弧で引かれる規則（WW-X-0705 に続く）。 〔V02 s031.b0132〕〔V02 s031.b0136〕
- **Meaningful variation:** 掲示とは書かれない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0742 — 行いや沈黙を〈差し上げる〉で書く

- **Units:** WW-U-0615（第十四章）、WW-U-0603（第二章）、WW-U-0610（第九章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 行いや沈黙を〈差し上げる〉で書く（第二章、第九章）。 〔V02 s033.b0264〕〔V02 s013.b0151〕〔V02 s024.b0217〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 精読](readings/WW_MAIN_V02_READING.md) E、F。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0743 — パンの香りに引かれる

- **Units:** WW-U-0615（第十四章）、WW-U-0604（第三章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** パンの香りに引かれる（第三章）。 〔V02 s031.b0091–0096〕〔V02 s014.b0175–0177〕
- **Meaningful variation:** 安定した好みの候補
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 精読](readings/WW_MAIN_V02_READING.md) F。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0744 — 結果の後の自分への評価。ここでは逃げ遅れだけを振り返り、欺いたことに評価がない

- **Units:** WW-U-0615（第十四章）、WW-U-0614（第十三章）、WW-U-0613（第十二章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 結果の後の自分への評価（WW-X-0724 に続く）。ここでは逃げ遅れだけを振り返り、欺いたことに評価がない。 〔V02 s031.b0352–0357〕〔V02 s033.b0201〕〔V02 s030.b0146〕〔V02 s029.b0098〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0615。[V02 精読](readings/WW_MAIN_V02_READING.md) F。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0745 — エピローグの語り手とプロローグの語り手

- **Units:** WW-U-0616（エピローグ）、WW-U-0601（プロローグ）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** エピローグの語り手（WW-SUB-141）とプロローグの語り手（WW-SUB-052）。 主任が査読に示した材料：〈私が雨宿りした樹じゃないですか〉と、雨で少しの間この場所を借りたという地の文〔V02 s034.b0013–0014〕。プロローグの雨宿り〔V02 s011.b0004–0007〕〔V02 s011.b0020〕。 査読の処分と主任の扱い：SAME_REFERENT_CONFIRMED（WW-R-0611）。枠の作りは根拠にしない。 〔V02 s034.b0013–0014〕〔V02 s011.b0007〕〔V02 s011.b0020–0022〕
- **Meaningful variation:** 根拠は語り手の記憶
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ樹でほかの時に雨宿りした別の人。本文に兆しはない。根拠は語り手自身の記憶である
- **Confidence:** 確認。査読の第23行 CONFIRM。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 精読](readings/WW_MAIN_V02_READING.md) C、E、I、J。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この辺が結ぶ指示物または出来事の同一だけ。解釈や性向の一般化には使わない。

### WW-X-0746 — エピローグの語り手と WW-SUB-001

- **Units:** WW-U-0616（エピローグ）、WW-U-0314（第一巻第十四章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** エピローグの語り手（WW-SUB-141）と WW-SUB-001。 主任が査読に示した材料：灰色の髪、魔女でほうきの旅人、黒のローブと三角帽子、星のブローチ〔V02 s034.b0009〕、名乗りの型〔V02 s034.b0034–0035〕。第一巻の結びの灰色の髪〔V01 s031.b0335〕。巻の結びの一行が第一巻と同文〔V01 s031.b0341〕。 査読の処分と主任の扱い：受け入れる。巻の結びの同文は巻の作りの型で、同一を言わない。 〔V02 s034.b0009〕〔V01 s031.b0335〕 追記 — WW-CP-01（2026-12-23、WW-R-9021）：上に挙げた名乗りの型は、独立の支えにも補いにも数えない〔V03 s028.b0138–0140〕〔V05 s027.b0011–0012〕。
- **Meaningful variation:** 灰色の髪が初めて明記される。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ身なりの別の旅の魔女。第二巻の本文に兆しはない。名はない。第三巻は、灰色の髪の別の魔女〔V03 s028.b0071〕と、似た昔の旅の魔女〔V03 s028.b0232–0234〕を出す（WW-R-9020、2026-12-23）。巻の段で添えた物語の外の材料：第一行と同じ口絵の紹介文〔V02 画像 images/00002.jpeg〕。根拠に加えない。
- **Confidence:** 中から高（査読の時は高い）。査読の第24行 KEEP_POSSIBLE。 理由は 0601 と同じ。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0747 — エピローグの樹は、プロローグの樹

- **Units:** WW-U-0616（エピローグ）、WW-U-0601（プロローグ）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** エピローグの樹は、プロローグの樹。 〔V02 s034.b0005–0006〕〔V02 s034.b0013–0014〕〔V02 s011.b0004–0005〕
- **Meaningful variation:** 語り手の記憶による。第二十三行と一体。丘の上と平原の言い方の差は、同じ平原の中の小さな丘と読めば合う。雨宿りの縁は WW-X-0767 に分けた。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 別の指示物か別の機会とする分け方。査読の処分とともに退けた（取引記録 第 6 節）。
- **Confidence:** 確認。査読の補遺 CONFIRM、WW-R-0613。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 精読](readings/WW_MAIN_V02_READING.md) C、E、H、I、J、K。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この辺が結ぶ指示物または出来事の同一だけ。解釈や性向の一般化には使わない。

### WW-X-0748 — 巻の最後の一行〈私なのでした〉

- **Units:** WW-U-0616（エピローグ）、WW-U-0314（第一巻第十四章）、WW-U-0601（プロローグ）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 巻の最後の一行〈私なのでした〉（第一巻の結びと同文）。 〔V02 s034.b0034–0035〕〔V01 s031.b0340–0341〕〔V02 s011.b0022〕
- **Meaningful variation:** 二つの巻でこの二か所だけ。〈そう、私です〉との使い分け
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 精読](readings/WW_MAIN_V02_READING.md) G。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0749 — 問いの〈それは誰か〉

- **Units:** WW-U-0616（エピローグ）、WW-U-0612（第十一章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 問いの〈それは誰か〉（第十一章の石の場面）。 〔V02 s034.b0034〕〔V02 s026.b0040–0041〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0750 — 〈ありふれ〉て〈けれど〉良いという評価の運び

- **Units:** WW-U-0616（エピローグ）、WW-U-0615（第十四章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 〈ありふれ〉て〈けれど〉良いという評価の運び（第十四章の名）。 〔V02 s034.b0019–0020〕〔V02 s033.b0296〕
- **Meaningful variation:** 未試験。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 弱い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0751 — 〈誰にでもなく〉呟く

- **Units:** WW-U-0616（エピローグ）、WW-U-0614（第十三章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈誰にでもなく〉呟く（第十三章の謝罪）。 〔V02 s034.b0030〕〔V02 s030.b0152〕
- **Meaningful variation:** 対照の意図は HYPOTHESIS、低い。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 一致の程度は記さない。対照の意図は低い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0752 — 自分の感情を〈旅人〉の役割の言葉で言う

- **Units:** WW-U-0616（エピローグ）、WW-U-0609（第八章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 自分の感情を〈旅人〉の役割の言葉で言う（第八章）。 〔V02 s034.b0023〕〔V02 s022.b0476〕
- **Meaningful variation:** 未試験。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 弱い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 精読](readings/WW_MAIN_V02_READING.md) F。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0753 — この巻の戻り。ここは偶然。第一巻の〈もう二度と訪れることはない〉と対照

- **Units:** WW-U-0616（エピローグ）、WW-U-0613（第十二章）、WW-U-0615（第十四章）、WW-U-0306（第一巻第六章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** この巻の戻り（WW-X-0704、WW-X-0730 に続く）。ここは偶然。第一巻の〈もう二度と訪れることはない〉と対照。 〔V02 s034.b0015〕〔V02 s029.b0028〕〔V02 s033.b0248–0249〕〔V01 s016.b0307〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0754 — プロローグとエピローグの帯は同じ作り。番号付きの章とは違う

- **Units:** WW-U-0616（エピローグ）。 追記 — WW-CP-01（2026-12-23、WW-R-9038）：WW-U-0601（プロローグ）、WW-U-0615（第十四章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** プロローグとエピローグの帯は同じ作り（札の中に題）。番号付きの章とは違う。 〔V02 画像 images/00028.jpeg、配置 s034.b0001〕〔V02 画像 images/00008.jpeg、配置 s011.b0001〕〔V02 画像 images/00026.jpeg、配置 s031.b0001〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 精読](readings/WW_MAIN_V02_READING.md) G。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0755 — 〈ものですから〉

- **Units:** WW-U-0616（エピローグ）、WW-U-0601（プロローグ）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈ものですから〉（プロローグ）。 〔V02 s034.b0032〕〔V02 s011.b0014〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0756 — 人に見られない所で〈口元を緩める〉

- **Units:** WW-U-0616（エピローグ）、WW-U-0611（第十章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 人に見られない所で〈口元を緩める〉（第十章の結び）。 〔V02 s034.b0016〕〔V02 s025.b0109〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0757 — 行き先を決めずに発つ

- **Units:** WW-U-0616（エピローグ）、WW-U-0615（第十四章）、WW-U-0614（第十三章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 行き先を決めずに発つ（第十四章）。 〔V02 s034.b0024〕〔V02 s033.b0202〕〔V02 s030.b0119〕
- **Meaningful variation:** 地図で決める章もある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 弱い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0758 — プロローグの〈心を奪われる〉と第一巻第二章の花畑

- **Units:** WW-U-0601（プロローグ）、WW-U-0302（第一巻第二章）。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** プロローグの〈心を奪われる〉と第一巻第二章の花畑。 〔V02 s011.b0021〕〔V01 s012.b0024〕
- **Meaningful variation:** 語の一致のほかに支えがない（第一巻の側の語り手は WW-SUB-004。WW-X-0301 により POSSIBLE_SAME_REFERENT、高。確認ではない）
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 結ぶ読み。支えが欠けるので採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0601。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 結ばない。

### WW-X-0759 — 語り手が昔読んだ本と、第一巻のニケの本

- **Units:** WW-U-0602（第一章）。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** 語り手が昔読んだ本と、第一巻のニケの本。 〔V02 s012.b0111〕
- **Meaningful variation:** 本の名も中身も出ず、結ぶ材料がない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 結ぶ読み。支えが欠けるので採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0602。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 結ばない。

### WW-X-0760 — 語り手に石が当たらないことと第一巻第十一章の例

- **Units:** WW-U-0603（第二章）、WW-U-0311（第一巻第十一章）。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** 語り手に石が当たらないことと第一巻第十一章の例。 〔V02 s013.b0146〕〔V01 s025.b0147–0148〕
- **Meaningful variation:** 動作のほかに結びつきがない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 結ぶ読み。支えが欠けるので採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0603。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 結ばない。

### WW-X-0761 — 〈様子のおかしい国〉の一言が第一章とほぼ同じ文句

- **Units:** WW-U-0606（第五章）、WW-U-0602（第一章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 〈様子のおかしい国〉の一言が第一章とほぼ同じ文句。 〔V02 s018.b0016〕〔V02 s012.b0044〕
- **Meaningful variation:** 国のつながりは示さない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0606。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0762 — 第一巻の結びの〈国自体が滅んでいるかも〉と第十二章の滅んだ国

- **Units:** WW-U-0613（第十二章）、WW-U-0314（第一巻第十四章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 第一巻の結びの〈国自体が滅んでいるかも〉と第十二章の滅んだ国。 〔V01 s031.b0338〕〔V02 s027.b0047〕
- **Meaningful variation:** 予告ではない
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0763 — 看板を返す行いと第一巻第二章の花束

- **Units:** WW-U-0613（第十二章）、WW-U-0302（第一巻第二章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 看板を返す行いと第一巻第二章の花束。 〔V02 s029.b0099〕〔V01 s012.b0248–0254〕
- **Meaningful variation:** 死者の国を去る時の小さな行い（第一巻の側の語り手は WW-SUB-004。WW-X-0301 により POSSIBLE_SAME_REFERENT、高。確認ではない）。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 低い。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0764 — 第一巻の結びの〈魔法使いだらけの国〉と第一章の国

- **Units:** WW-U-0314（第一巻第十四章）、WW-U-0602（第一章）。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** 第一巻の結びの〈魔法使いだらけの国〉と第一章の国。 〔V01 s031.b0338〕〔V02 s012.b0004–0007〕〔V02 s012.b0042〕
- **Meaningful variation:** 続きと示す言葉がなく、空は雲がなく、この巻は雨上がりの曇り空〔V02 s012.b0004–0008〕
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 結ぶ読み。支えが欠けるので採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の 各単位。[V02 精読](readings/WW_MAIN_V02_READING.md) E、H。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 結ばない。

### WW-X-0765 — 第十三章の滅んだ村と第一巻第十二章の滅んだ国

- **Units:** WW-U-0614（第十三章）、WW-U-0312（第一巻第十二章）。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** 第十三章の滅んだ村と第一巻第十二章の滅んだ国。 〔V02 s030.b0129〕〔V01 s026.b0010〕
- **Meaningful variation:** 滅ぼしたものも生き残りも違う
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 結ぶ読み。支えが欠けるので採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の 各単位。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 結ばない。

### WW-X-0766 — 第十四章の〈馬鹿な人〉を第一巻の誰かとする読み

- **Units:** WW-U-0615（第十四章）。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** 第十四章の〈馬鹿な人〉を第一巻の誰かとする読み。 〔V02 s033.b0105〕〔V02 s033.b0109〕
- **Meaningful variation:** 猫の直前の言葉を返しただけ
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 結ぶ読み。支えが欠けるので採らない。
- **Confidence:** 行に程度を記さない（種類による）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の 各単位。[V02 精読](readings/WW_MAIN_V02_READING.md) E。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 結ばない。

### WW-X-0767 — エピローグの語り手の言う雨宿りは、プロローグの雨宿りと同じ出来事

- **Units:** WW-U-0616（エピローグ）、WW-U-0601（プロローグ）。
- **Relation type:** SAME_EVENT_RETOLD
- **Evidence of identity or analogy:** エピローグの語り手の言う雨宿りは、プロローグの雨宿りと同じ出来事。 〔V02 s034.b0013–0014〕〔V02 s011.b0004〕〔V02 s011.b0020〕
- **Meaningful variation:** WW-X-0747 から分けた。エピローグの〈雨が降ったから〉は後からの要約で、プロローグで止まった理由の独立の証拠ではない。間の章が二つの訪れの間に起きたとは言わない。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V02 精読 K の債務）。
- **Competing grouping:** 別の指示物か別の機会とする分け方。査読の処分とともに退けた（取引記録 第 6 節）。
- **Confidence:** 確認。査読の補遺 CONFIRM、WW-R-0613。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 精読](readings/WW_MAIN_V02_READING.md) C、E、H、I、J、K。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この辺が結ぶ指示物または出来事の同一だけ。解釈や性向の一般化には使わない。

Rows WW-X-0901 to WW-X-1008 relate units of WW-MAIN-V03, many of them to units of V01 and V02. Chapter numbers are V03 chapters unless 第一巻 or 第二巻 is written. Every V03 edge marked `SAME_REFERENT_CONFIRMED` or `SAME_EVENT_RETOLD` has the reviewer's disposition and a `WW-R` row (WW-R-0913 to 0923), recorded in section 6 of the [transaction record](transactions/WW-TX-0003/WW_TX_0003_TRANSACTION_RECORD.md) and in the [evidence register](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER.md). Under WW-R-0901, `WW-SUB-001` is the referent at the name tier: a confirmed narrator edge of V03 (WW-X-0914, 0922, 0928, 0943, 0960, 0976, 0990, 0997, 1008) settles that the narrator bears the name イレイナ, and the witch name where the unit gives it; it does not settle that the narrator is on one journey with the narrators of other units. The journey tier stays with the edges named in each block (among them WW-X-0998, 0999 and 1000) and with WW-OE-1002 and 1003. The narrators of V03 keep their own `WW-SUB` identifiers. Six proposed event edges (WW-X-0923, 0963, 0964, 0987, 1001, 1007) were split by the review into a match of pattern, which is an observation, and the identity of one event, which is `POSSIBLE_SAME_REFERENT`; each block records both in its later additions and carries the possible type. The proposals to confirm WW-X-0942 and 0961 were withdrawn. The V01 edges that WW-R-0902 to 0912 keep are not changed above. WW-X-0977 continues the pattern of WW-X-0657 and WW-X-0980 the series of WW-X-0350, as their blocks say; the earlier blocks are not edited. Where a row's later addition gives a second type for an extension (WW-X-0919, 0930), the edge keeps the type of its row and the addition is kept as written. The V03 records were built from the principal's one-line rows, their later additions and their locators; for most edges the fields for counterinstances (and, where so stated, variation and competing grouping) are not filled here, the argument is in the route, and the gap is an evidence debt of the reading (V03 精読 K).

### WW-X-0901 — WW-SUB-142 と WW-SUB-001

- **Units:** WW-U-0901（第一章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-142 と WW-SUB-001 の縁。POSSIBLE_SAME_REFERENT、高い。外見、身分、名乗りの句。対抗：同じ外見の別の旅の魔女（巻の段階で第十四章の条件とあわせて再検定する）。〔V03 s011.b0005–0008〕〔V03 s011.b0015–0016〕 追記 — WW-CP-01（2026-12-23、WW-R-9021）：上に挙げた名乗りの型は、独立の支えにも補いにも数えない〔V03 s028.b0138–0140〕〔V05 s027.b0011–0012〕。 追記 — WW-CP-01（2026-12-23、WW-R-9021）：型の反例は同じ巻の中に既にある（WW-X-0902 の追記）。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ外見の別の旅の魔女（巻の段階で第十四章の条件とあわせて再検定する）。
- **Confidence:** 高い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0901。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0902 — 名乗りの句（外からの描写、だれかという問い、〈そう、私です。〉）

- **Units:** WW-U-0901（第一章）、WW-U-0902（第二章）、WW-U-0903（第三章）、WW-U-0904（第四章）、WW-U-0906（第六章）、WW-U-0909（第九章）、WW-U-0911（第十一章）、WW-U-0912（第十二章）、WW-U-0913（第十三章）、WW-U-0914（第十四章）、WW-U-0301（第一巻第一章）、WW-U-0601（第二巻プロローグ）、WW-U-0614（第二巻第十三章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 名乗りの句（外からの描写、だれかという問い、〈そう、私です。〉）。FORMAL_RHYME。第一巻第一章、第二巻プロローグと第十三章。違いは自分への悪い評が問いに入ること。〔V03 s011.b0015–0016〕〔V01 s009.b0009〕〔V02 s011.b0021–0022〕〔V02 s030.b0009–0010〕
  - 追記 — 名乗りの句の縁に WW-U-0902 を加える。〔V03 s012.b0013–0014〕
  - 追記 — 名乗りの句を持たない単位として WW-U-0903 を記録する（反例の欄）。〔V03 s013.b0004–0006〕〔V03 s013.b0025–0067〕
  - 追記 — 名乗りの句を二度持つ単位として WW-U-0904 を記録する（冒頭と、覚えていない場面）。〔V03 s014.b0047–0049〕〔V03 s016.b0108–0109〕
  - 追記 — 名乗りの句を告白に使う単位として WW-U-0906 を記録する（章の中ほど、問いに自分への悪い評が入る）。〔V03 s018.b0114–0116〕
  - 追記 — 第十一章：三人称の描写の後に〈一体誰か。〉〈そう、私です。〉、さらに〈悲しいことに、私です。〉〈泣きそう。〉。三人称の部分は現在形〈彼女は魔女であり、旅人です。〉で、外からの推測を一人称の語り手が〈違いました。〉と訂正する。結びは同じ景色の段落を〈私〉で語る。〔V03 s025.b0009–0022〕〔V03 s027.b0081–0084〕
  - 追記 — 第十二章：名乗りの定型を四人が使う。師匠の台詞〈誰か知ってる？　そう、私よ〉（フランは〈変な言い回し〉と書く）、フランの区間の謎かけ、サヤの〈そう、わた──残念！〉、第四の区間の標準形。定型は語り手の同定の証拠にならない。口癖が伝わったという読みは本文が言わない。〔V03 s028.b0075–0082〕〔V03 s028.b0091〕〔V03 s028.b0139–0140〕〔V03 s028.b0202–0203〕
  - 追記 — 第十三章：標準形〈そう、私です。〉、鏡の前の〈……誰これ〉（第九章の〈私ですけど〉と同じく自分を他人のように見る）、オークションの〈…………私です、多分。いえ、ほぼ間違いなく。〉（本人の一部の髪がだれのものかを問う変形）。〔V03 s029.b0012–0013〕〔V03 s031.b0065〕〔V03 s031.b0229–0230〕〔V03 s021.b0291〕
  - 追記 — 第十四章：定型〈その魔女は、一体誰か。〉〈そう、私です。〉が目の前の別の〈私〉を指し、直後に〈私ではない私でした〉。定型が字義どおりに成り立ち、同一化が破れる。〔V03 s032.b0058–0061〕
  - 注（主任、第四章の R1）：第四章では名乗りの句が一章に二度出る（WW-E-0939、WW-E-0952）。
  - 追記 — WW-CP-01（2026-12-23、WW-R-9030）：後の巻の例：〔V05 s027.b0011–0012〕〔V05 s029.b0145–0146〕。
- **Meaningful variation:** 違いは自分への悪い評が問いに入ること。
- **Counterinstances:** 追記 — 名乗りの句を持たない単位として WW-U-0903 を記録する（反例の欄）。 ほかの反例の欄は立てていない（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 型として記録する。確度は立てていない。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0901。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0902。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0903。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0903 — 偽の占い師の商売

- **Units:** WW-U-0901（第一章）、WW-U-0304（第一巻第四章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 偽の占い師の商売。SITUATION_VARIATION。第一巻第四章（WW-U-0304）。同じ人の習い性とは一般化しない。〔V03 s011.b0011–0012〕〔V01 s014.b0112〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 型として記録する。確度は立てていない。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0901。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0904 — WW-SUB-144 と WW-SUB-001

- **Units:** WW-U-0902（第二章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-144 と WW-SUB-001 の縁。POSSIBLE_SAME_REFERENT、高い。外見と名乗りの句。〔V03 s012.b0007–0010〕〔V03 s012.b0013–0014〕 追記 — WW-CP-01（2026-12-23、WW-R-9021）：上に挙げた名乗りの型は、独立の支えにも補いにも数えない〔V03 s028.b0138–0140〕〔V05 s027.b0011–0012〕。 追記 — WW-CP-01（2026-12-23、WW-R-9021）：型の反例は同じ巻の中に既にある（WW-X-0902 の追記）。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 高い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0902。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0905 — WW-SUB-144 と WW-SUB-142 の縁（第一章と第二章の語り手）

- **Units:** WW-U-0901（第一章）、WW-U-0902（第二章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-144 と WW-SUB-142 の縁（第一章と第二章の語り手）。POSSIBLE_SAME_REFERENT、高い。同じ外見の記述と同じ句。対抗：同じ外見の別の旅の魔女。〔V03 s011.b0005–0008〕〔V03 s012.b0007–0010〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ外見の別の旅の魔女。
- **Confidence:** 高い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0901。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0902。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0906 — 〈サービス〉の語の重なり（第一章の偽の水、第二章の悪魔）

- **Units:** WW-U-0901（第一章）、WW-U-0902（第二章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈サービス〉の語の重なり（第一章の偽の水、第二章の悪魔）。LEXICAL_SIMILARITY、低い。〔V03 s011.b0061〕〔V03 s012.b0109〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 低い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0901。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0902。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0907 — 一人残った女性が死者のそばにいて国を出ることを口にする

- **Units:** WW-U-0902（第二章）、WW-U-0312（第一巻第十二章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 一人残った女性が死者のそばにいて国を出ることを口にする。SITUATION_VARIATION。第一巻第十二章（WW-U-0312、ミラロゼ）。ミラロゼは旅と同行を口にし、すぐ冗談だと引く〔V01 s026.b0414〕。〔V03 s012.b0128–0130〕〔V01 s026.b0410–0414〕
  - 注（主任、第二章の R1）：ミラロゼとの比較の差分は、原因の有無と同行の求めの有無（冗談として引かれる）。
- **Meaningful variation:** ミラロゼは自分で国を滅ぼし、これからのことはまだ何も考えていないと言う〔V01 s026.b0414〕。シャルロッテは滅びの原因ではなく、国を出て行くと言い切る〔V03 s012.b0130〕。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 型として記録する。確度は立てていない。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0902。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0908 — WW-SUB-150 と WW-SUB-001

- **Units:** WW-U-0903（第三章）、WW-U-0309（第一巻第九章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-150 と WW-SUB-001 の縁。POSSIBLE_SAME_REFERENT、とても高い。査読に回す。記事の名、魔女名、外見と、アンケートを書いた記憶。限界：名は偽りとされる文書の中だけ。対抗：記事のイレイナは別の来訪者。〔V03 s013.b0004–0006〕〔V03 s013.b0040〕〔V03 s013.b0043〕〔V01 s021.b0006〕
  - 追記 — 巻の段階：名の段の確認としてだけ査読に問う。旅路の段は確認しない（査読に問うことの第 15 行）。
  - 追記 — 査読の後：第 15 行、POSSIBLE、とても高いのまま。名は改変された記事の中だけにあるので、名の段の確認にも足りない。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 記事のイレイナは別の来訪者。
- **Confidence:** とても高い。 後の扱い：追記 — 巻の段階：名の段の確認としてだけ査読に問う。 追記 — 査読の後：第 15 行、POSSIBLE、とても高いのまま。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0903。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0909 — 遠くの席の店員（WW-SUB-152）と第一章の女性（WW-SUB-143）、カフェの国と第一章の国

- **Units:** WW-U-0901（第一章）、WW-U-0903（第三章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 遠くの席の店員（WW-SUB-152）と第一章の女性（WW-SUB-143）、カフェの国と第一章の国。POSSIBLE_SAME_REFERENT、低いから中。支え：罵倒の接客の型、顔色を確認してから帽子を被る順序。反証：レストランとカフェ、〈その日訪れた〉、流行の可能性、照合の欠如、記事の国の鎖国。〔V03 s011.b0024〕〔V03 s011.b0071–0074〕〔V03 s013.b0026〕〔V03 s013.b0030〕〔V03 s013.b0050〕〔V03 s013.b0055〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 低いから中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0901。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0903。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0910 — 〈神様〉の語（第一章の客の決まり文句、第三章の記事）

- **Units:** WW-U-0901（第一章）、WW-U-0903（第三章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈神様〉の語（第一章の客の決まり文句、第三章の記事）。LEXICAL_SIMILARITY、低い。地理の同一の根拠にしない。〔V03 s011.b0030〕〔V03 s013.b0014〕
  - 注（主任、第三章の R1）：〈神様〉の語の重なりを地理の同一の根拠にしない。記事は改変とされ、記事の国の人は外に出ないと言われる〔V03 s013.b0049〕〔V03 s013.b0058〕。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 低い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0901。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0903。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0911 — 新聞が人の言葉を当人や助言者の思いとずれた形で世に出す（第一章のインタビュー、第三章の改変記事）

- **Units:** WW-U-0901（第一章）、WW-U-0903（第三章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 新聞が人の言葉を当人や助言者の思いとずれた形で世に出す（第一章のインタビュー、第三章の改変記事）。THEMATIC_ANALOGY、中。二章の間に第二章がある。〔V03 s011.b0076–0080〕〔V03 s013.b0045–0049〕
  - 注（主任、第三章の R1）：第一章と第三章の間には第二章がある。二つの章が隣り合うという言い方は誤り。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0901。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0903。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0912 — 記事の自賛の〈麗しい〉と第一巻第一章の語り手の自賛（WW-U-0301）

- **Units:** WW-U-0903（第三章）、WW-U-0301（第一巻第一章）。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** 記事の自賛の〈麗しい〉と第一巻第一章の語り手の自賛（WW-U-0301）。UNRESOLVED。改変者の誇張か、語り手の書いたものの名残かを決める証拠がない。〔V03 s013.b0006〕〔V01 s009.b0007–0008〕
  - 注（主任、第三章の R1）：根拠は第一巻第一章の語り手の自賛の語〔V01 s009.b0007〕と記事の語〔V03 s013.b0006〕の一致。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 型として記録する。確度は立てていない（UNRESOLVED）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0903。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 本文が支えない結びつきの記録。結びつきの証拠に使わない。

### WW-X-0913 — WW-SUB-150 と WW-SUB-142 の縁（第三章と第一章の語り手）

- **Units:** WW-U-0901（第一章）、WW-U-0903（第三章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-150 と WW-SUB-142 の縁（第三章と第一章の語り手）。POSSIBLE_SAME_REFERENT、中。WW-X-0909 が成り立つ時に強まる（語り手が第一章の女性を知っている）。〔V03 s013.b0055〕〔V03 s011.b0061〕
  - 追記 — 査読の後：第 15 行の処分に従い、中から低いに下げる。この縁は WW-X-0909（語り手が第一章の女性を知っている、査読は低いから中）が成り立つ時に強まるだけで、名の段の材料は第三章にも第一章にもない。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 低い（査読の第 15 行。前は中）。 後の扱い：追記 — 査読の後：第 15 行の処分に従い、中から低いに下げる。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0901。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0903。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0914 — WW-SUB-154 と WW-SUB-001

- **Units:** WW-U-0904（第四章）、WW-U-0914（第十四章。旅路の段の条件の所在で、縁の端ではない）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-154 と WW-SUB-001 の縁。POSSIBLE_SAME_REFERENT。名の段（灰の魔女イレイナであること）はとても高く、確認の案を査読に回す。旅路の段は UNRESOLVED（第十四章の条件）。〔V03 s014.b0171〕〔V03 s014.b0218〕〔V03 s032.b0069–0070〕
  - 追記 — 巻の段階：名の段の確認としてだけ査読に問う。旅路の段は確認しない（第 8 行）。
  - 追記 — 査読の後：同定の表の第 8 行、CONFIRM。SAME_REFERENT_CONFIRMED、意味は名の段に限る（WW-R-0913）。旅路の段は UNRESOLVED。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉（第十四章）。それは名の段の確認を妨げない（WW-R-0901）。旅路の段は Evidence の追記と Confidence のとおり。
- **Confidence:** 確認。名の段。査読の同定の表の第 8 行、CONFIRM（WW-R-0913）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E、I。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-0915 — 語り手の名や像が、本人の意図と違う形で流通する（第三章の改変記事、第四章のラベル）

- **Units:** WW-U-0903（第三章）、WW-U-0904（第四章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 語り手の名や像が、本人の意図と違う形で流通する（第三章の改変記事、第四章のラベル）。SITUATION_VARIATION、中。違い：ラベルの文は語り手自身の発話に由来し、記事は改変とされる。〔V03 s013.b0004〕〔V03 s013.b0045〕〔V03 s014.b0191〕〔V03 s014.b0218–0219〕〔V03 s016.b0151–0152〕
- **Meaningful variation:** 違い：ラベルの文は語り手自身の発話に由来し、記事は改変とされる。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0903。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0916 — 旅人の通過が土地に意図しない長い影響を残す（第四章の祭りとラベル、第二巻の WW-X-0629 の WW-U-0606 と WW-U-0602）

- **Units:** WW-U-0904（第四章）、WW-U-0912（第十二章）、WW-U-0602（第二巻第一章）、WW-U-0606（第二巻第五章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 旅人の通過が土地に意図しない長い影響を残す（第四章の祭りとラベル、第二巻の WW-X-0629 の WW-U-0606 と WW-U-0602）。SITUATION_VARIATION、中。違い：本章では影響が十年後の枠でしか見えず、語り手は知らない。〔V03 s016.b0132〕〔V03 s016.b0152–0156〕
  - 追記 — 第十二章：旅の魔女の案とサヤの案が十数年にわたって壁と国を変え、最後に来た旅人は経緯を知らない。四人の旅人に分けて示される。〔V03 s028.b0054〕〔V03 s028.b0187〕〔V03 s028.b0246–0267〕〔V03 s028.b0270〕
- **Meaningful variation:** 違い：本章では影響が十年後の枠でしか見えず、語り手は知らない。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0917 — 正直さの解放（第一章の助言と結び、第四章の〈互いに正直になれる日〉）

- **Units:** WW-U-0901（第一章）、WW-U-0904（第四章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 正直さの解放（第一章の助言と結び、第四章の〈互いに正直になれる日〉）。THEMATIC_ANALOGY、中。〔V03 s011.b0053〕〔V03 s011.b0077〕〔V03 s014.b0030〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0901。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0918 — 離れるための策が関与を招く（第一章の追い払うための高値、第四章の会話を終わらせるための返事）

- **Units:** WW-U-0901（第一章）、WW-U-0904（第四章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 離れるための策が関与を招く（第一章の追い払うための高値、第四章の会話を終わらせるための返事）。SITUATION_VARIATION、低いから中。語り手の番号が違うので性向の証拠にしない。〔V03 s011.b0015〕〔V03 s014.b0104–0116〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 低いから中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0901。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0919 — 〈十年〉の語（第四章の収穫祭、目次の第八章の題、第二巻の戦争終結十周年）

- **Units:** WW-U-0904（第四章）、WW-U-0908（第八章。目次の題）、WW-U-0911（第十一章）、WW-U-0604（第二巻第三章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 〈十年〉の語（第四章の収穫祭、目次の第八章の題、第二巻の戦争終結十周年）。LEXICAL_SIMILARITY、低い。第八章で確かめる。〔V03 s014.b0004〕〔V03 s010.b0010〕〔V02 s014.b0090〕
  - 追記 — 第十一章は十年前への遡行で、第三巻で三つ目の〈十年〉の単位。意味は章ごとに違う（第四章と第八章は十年後の祭りや和解、この章は十年前に戻っても何も変わらない）。FORMAL_RHYME、中。〔V03 s025.b0147〕〔V03 s025.b0289〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中（縁の記録の追記による。第三巻の三つの〈十年〉の単位の形の韻。D 節 WW-U-0911 は単位では高いとし、統合で章ごとの意味の違いを考えて中とした）。第二巻の〈戦争終結十周年〉との重なりは LEXICAL_SIMILARITY、低いのまま。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0911。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0920 — 〈痕跡〉のルビ（第二章の〈きずあと〉、第四章の〈こんせき〉）

- **Units:** WW-U-0902（第二章）、WW-U-0904（第四章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈痕跡〉のルビ（第二章の〈きずあと〉、第四章の〈こんせき〉）。LEXICAL_SIMILARITY、中。違いが第二章の読み替えを支える。〔V03 s012.b0029〕〔V03 s014.b0005〕
- **Meaningful variation:** 違いが第二章の読み替えを支える。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0902。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0921 — 転換句〈はてさて（、）ところで〉（第二章、第四章）

- **Units:** WW-U-0902（第二章）、WW-U-0904（第四章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 転換句〈はてさて（、）ところで〉（第二章、第四章）。LEXICAL_SIMILARITY、中。口癖の一致で、同一の証拠にしない。〔V03 s012.b0012〕〔V03 s014.b0067〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0902。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0922 — WW-SUB-161 と WW-SUB-001

- **Units:** WW-U-0905（第五章）、WW-U-0914（第十四章。旅路の段の条件の所在で、縁の端ではない）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-161 と WW-SUB-001 の縁。POSSIBLE_SAME_REFERENT。名の段はとても高く、確認の案を査読に回す。旅路の段は修行の時期について区別が立ちにくい（第十四章で修行の時期は全員に共通）。〔V03 s017.b0004〕〔V03 s017.b0013〕〔V03 s032.b0531–0533〕
  - 追記 — 巻の段階：名の段の確認としてだけ査読に問う。修行の時期は全員に共通と言われるので、旅路の段の区別は立ちにくい（第 9 行）。〔V03 s032.b0533〕
  - 追記 — 査読の後：第 9 行、CONFIRM。SAME_REFERENT_CONFIRMED、名の段（WW-R-0914）。本文は、旅を始めた理由と師匠が同じで、フランのもとで修行するに至る展開まで同じだと言う〔V03 s032.b0533〕。旅路の段の区別が立ちにくいという結論は変わらない（第一部で巻の段階の言い方を言い過ぎとしたのは誤りで、閉じの確認 B-01 で改めた）。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉（第十四章）。それは名の段の確認を妨げない（WW-R-0901）。旅路の段は Evidence の追記と Confidence のとおり。
- **Confidence:** 確認。名の段。査読の同定の表の第 9 行、CONFIRM（WW-R-0914）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E、I。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-0923 — 両親の依頼による厳しい教育の語り直し（WW-U-0905 と WW-U-0309）

- **Units:** WW-U-0905（第五章）、WW-U-0309（第一巻第九章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 両親の依頼による厳しい教育の語り直し（WW-U-0905 と WW-U-0309）。SAME_EVENT_RETOLD の案（査読待ち。処分まで確定としない）。違い：第一巻の我慢の一か月が、放任と自主性の思い込みとして軽く言い直される。〔V03 s017.b0013–0014〕〔V01 s019.b0122〕〔V01 s019.b0224〕〔V01 s019.b0229〕
  - 追記 — 査読の後：第 26 行、KEEP_POSSIBLE、高い。二つに分ける。型の一致（両親の依頼で師が修行を厳しくした出来事）は OBSERVATION、高い。第一巻第九章の語り手のその一回の出来事であることは POSSIBLE、高い。第五章の語り手が第一巻の語り手と同じ旅路の上にあることを要する（R-01）。
- **Meaningful variation:** 違い：第一巻の我慢の一か月が、放任と自主性の思い込みとして軽く言い直される。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 高い。 後の扱い：追記 — 査読の後：第 26 行、KEEP_POSSIBLE、高い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0924 — 感嘆調の名乗りの型（第三章の記事、第五章の冒頭）

- **Units:** WW-U-0903（第三章）、WW-U-0905（第五章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 感嘆調の名乗りの型（第三章の記事、第五章の冒頭）。FORMAL_RHYME、高い。違い：第三章は他人の偽造と読まれ、第五章は語り手自身の演技で自分で取り消す。〔V03 s013.b0004〕〔V03 s017.b0004–0011〕
- **Meaningful variation:** 違い：第三章は他人の偽造と読まれ、第五章は語り手自身の演技で自分で取り消す。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 高い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0903。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0925 — 蝶々を追うフラン（第一巻の出会い、別れの場所、再会の会話、第五章の修行の日常）

- **Units:** WW-U-0905（第五章）、WW-U-0309（第一巻第九章）、WW-U-0314（第一巻第十四章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 蝶々を追うフラン（第一巻の出会い、別れの場所、再会の会話、第五章の修行の日常）。SITUATION_VARIATION、中。〔V01 s019.b0040〕〔V01 s021.b0014〕〔V01 s031.b0251〕〔V01 s031.b0255〕〔V03 s017.b0017〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0926 — 〈噓つきというものは〉の句（第一巻第四章の語り手の台詞、第五章の地の文）

- **Units:** WW-U-0905（第五章）、WW-U-0304（第一巻第四章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈噓つきというものは〉の句（第一巻第四章の語り手の台詞、第五章の地の文）。LEXICAL_SIMILARITY、中。中身は逆向き。同一の証拠にしない（第一巻第四章の語り手は WW-X-0303 で POSSIBLE）。〔V01 s014.b0384〕〔V03 s017.b0080〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0927 — 相槌〈へへえ〉（第四章の語り手、第五章の語り手とフラン）

- **Units:** WW-U-0904（第四章）、WW-U-0905（第五章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 相槌〈へへえ〉（第四章の語り手、第五章の語り手とフラン）。LEXICAL_SIMILARITY、低い。同一の証拠にしない。〔V03 s014.b0077〕〔V03 s014.b0093〕〔V03 s017.b0012〕〔V03 s017.b0036〕〔V03 s017.b0040〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 低い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0928 — WW-SUB-164 と WW-SUB-001

- **Units:** WW-U-0906（第六章）、WW-U-0914（第十四章。旅路の段の条件の所在で、縁の端ではない）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-164 と WW-SUB-001 の縁。POSSIBLE_SAME_REFERENT。名の段（灰の魔女イレイナであること）はとても高く、確認の案を査読に回す。旅路の段は UNRESOLVED（第十四章の条件。単位の本文にその人だけの旅路の出来事がない）。〔V03 s018.b0113〕〔V03 s018.b0304〕〔V03 s032.b0069–0070〕
  - 追記 — 巻の段階：名の段の確認としてだけ査読に問う。旅路の段は確認しない（第 10 行）。
  - 追記 — 査読の後：第 10 行、CONFIRM。SAME_REFERENT_CONFIRMED、名の段（WW-R-0915）。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉（第十四章）。それは名の段の確認を妨げない（WW-R-0901）。旅路の段は Evidence の追記と Confidence のとおり。
- **Confidence:** 確認。名の段。査読の同定の表の第 10 行、CONFIRM（WW-R-0915）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E、I。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-0929 — 新米に教える語り手（第一巻第一章のサヤ、第二巻第六章、第三巻第六章のサビーネ）

- **Units:** WW-U-0906（第六章）、WW-U-0607（第二巻第六章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 新米に教える語り手（第一巻第一章のサヤ、第二巻第六章、第三巻第六章のサビーネ）。SITUATION_VARIATION、中。違い：サヤには魔法、サビーネには旅の世間知。語り手の番号が違うので性向の証拠にしない。台帳の WW-X-0319、WW-X-0638、WW-X-0653 を参照。〔V03 s018.b0187〕〔V03 s018.b0207〕〔V02 s019.b0287〕
- **Meaningful variation:** 違い：サヤには魔法、サビーネには旅の世間知。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0930 — 若い旅人との別れと時を隔てた再会、名の前に過去の出会いで人を指す書き方（第一巻第一章と第二巻第八章のサヤ、第六章のサビーネ）

- **Units:** WW-U-0906（第六章）、WW-U-0609（第二巻第八章）、WW-U-0301（第一巻第一章。記録の文が挙げる。所在は第二巻第八章の想起〔V02 s022.b0131〕）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 若い旅人との別れと時を隔てた再会、名の前に過去の出会いで人を指す書き方（第一巻第一章と第二巻第八章のサヤ、第六章のサビーネ）。SITUATION_VARIATION、中。指し方は FORMAL_RHYME、低いから中。違い：サヤとは約束があり、サビーネとは予感だけ。台帳の WW-X-0329、WW-X-0653、WW-X-0654 を参照。〔V03 s018.b0327〕〔V03 s018.b0340〕〔V02 s022.b0131〕〔V02 s022.b0494〕
- **Meaningful variation:** 違い：サヤとは約束があり、サビーネとは予感だけ。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0931 — 表向きの評判と実際の差（第三章の記事を改変する国、第四章の産地の偽装、第六章の訳アリの材料）

- **Units:** WW-U-0903（第三章）、WW-U-0904（第四章）、WW-U-0906（第六章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 表向きの評判と実際の差（第三章の記事を改変する国、第四章の産地の偽装、第六章の訳アリの材料）。THEMATIC_ANALOGY、中。仕組みは違い、結ぶ語はない。〔V03 s016.b0054〕〔V03 s018.b0158〕〔V03 s018.b0167〕 追記 — WW-CP-01（2026-12-23、WW-R-9030）：第三章の所在：〔V03 s013.b0004–0008〕。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0932 — 〈適度が一番〉と〈普通が一番〉（第二章の語り手の結び、第六章のサビーネの結論）

- **Units:** WW-U-0902（第二章）、WW-U-0906（第六章）、WW-U-0912（第十二章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 〈適度が一番〉と〈普通が一番〉（第二章の語り手の結び、第六章のサビーネの結論）。THEMATIC_ANALOGY、中。話し手が違う。〔V03 s012.b0146〕〔V03 s018.b0351〕
  - 追記 — 第十二章の結び〈国というものは、そこに住まう人たちのもの〉と、平凡な国になるのがいいのかもしれないという推量。第六章、第二章と同じ向き。THEMATIC_ANALOGY、中。〔V03 s028.b0280–0284〕〔V03 s018.b0349〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0902。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0933 — 自分の旅や物語を〈淡々〉と言う（第二章の結び、第六章の結部）

- **Units:** WW-U-0902（第二章）、WW-U-0906（第六章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 自分の旅や物語を〈淡々〉と言う（第二章の結び、第六章の結部）。LEXICAL_SIMILARITY、低い。〔V03 s012.b0149〕〔V03 s018.b0332〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 低い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0902。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0934 — 冷たい行いを恩恵の形で言う〈差し上げる〉（第三巻）

- **Units:** WW-U-0901（第一章）、WW-U-0904（第四章）、WW-U-0906（第六章）、WW-U-0908（第八章）、WW-U-0909（第九章）、WW-U-0910（第十章）、WW-U-0911（第十一章）、WW-U-0912（第十二章）、WW-U-0913（第十三章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 冷たい行いを恩恵の形で言う〈差し上げる〉（第一章、第四章、第六章）。LEXICAL_SIMILARITY、中。同一の証拠にしない。〔V03 s011.b0055〕〔V03 s016.b0105〕〔V03 s018.b0022〕〔V03 s018.b0026〕〔V03 s018.b0216〕
  - 追記 — 第十章に〈差し上げる〉が六例あり、後半の四例は住民を欺く段取りに集まる。第三巻の分布は第一章三、第四章一、第六章三、第八章一、第九章九（大半はほうき）、第十章六。LEXICAL_SIMILARITY、中。同一の証拠にしない。〔V03 s024.b0035〕〔V03 s024.b0046〕〔V03 s024.b0136〕〔V03 s024.b0139〕〔V03 s024.b0142〕〔V03 s024.b0143〕
  - 追記 — 第十三章の〈差し上げる〉三例。〔V03 s029.b0029〕〔V03 s031.b0323〕〔V03 s031.b0339〕
  - 追記 — WW-CP-01（2026-12-23、WW-R-9030）：第十一章〔V03 s025.b0067〕と第十二章〔V03 s028.b0049〕を足し、二十八行。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** 第十二章の例〔V03 s028.b0049〕は、語り手の癖とする読みの反例。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0901。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0935 — 〈簡潔明瞭に申し上げ〉の句（第四章、第六章）

- **Units:** WW-U-0904（第四章）、WW-U-0906（第六章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈簡潔明瞭に申し上げ〉の句（第四章、第六章）。LEXICAL_SIMILARITY、低いから中。同一の証拠にしない。〔V03 s014.b0199〕〔V03 s018.b0170〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 低いから中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0936 — 倒置の名乗りの構文（第四章の語り手、第六章のサビーネ）

- **Units:** WW-U-0904（第四章）、WW-U-0906（第六章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 倒置の名乗りの構文（第四章の語り手、第六章のサビーネ）。LEXICAL_SIMILARITY、低い。話し手が違う。〔V03 s014.b0171〕〔V03 s018.b0112〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 低い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0937 — 他人の発話の中の手がかりに傍点を付けて推論の根拠にする（第四章、第六章）

- **Units:** WW-U-0904（第四章）、WW-U-0906（第六章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 他人の発話の中の手がかりに傍点を付けて推論の根拠にする（第四章、第六章）。FORMAL_RHYME、中。〔V03 s016.b0071〕〔V03 s018.b0274〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0938 — 章の中で時を大きく隔てる構造（第四章の十年後の枠、第六章の一年後の結部）

- **Units:** WW-U-0904（第四章）、WW-U-0906（第六章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 章の中で時を大きく隔てる構造（第四章の十年後の枠、第六章の一年後の結部）。FORMAL_RHYME、中。違い：第四章の枠は三人称で冒頭に置かれ、第六章の時の枠は一人称で末尾に事後に明かされる。〔V03 s014.b0004〕〔V03 s016.b0141〕〔V03 s018.b0333〕
- **Meaningful variation:** 違い：第四章の枠は三人称で冒頭に置かれ、第六章の時の枠は一人称で末尾に事後に明かされる。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0939 — 語り手が自分の噓を地の文で読み手に明かす、あるいは自分を噓をつく者と言う（第五章、第六章）

- **Units:** WW-U-0905（第五章）、WW-U-0906（第六章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 語り手が自分の噓を地の文で読み手に明かす、あるいは自分を噓をつく者と言う（第五章、第六章）。SITUATION_VARIATION、中。語り手の番号が違う（WW-SUB-161、WW-SUB-164）ので、単位をまたぐ性向の証拠にしない。〔V03 s017.b0080–0081〕〔V03 s018.b0265〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0940 — 同じ短い句が章の中で枠を作る（第二章の〈相変わらずに。〉、第六章の〈普通ですね〉）

- **Units:** WW-U-0902（第二章）、WW-U-0906（第六章）、WW-U-0914（第十四章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 同じ短い句が章の中で枠を作る（第二章の〈相変わらずに。〉、第六章の〈普通ですね〉）。FORMAL_RHYME、低いから中。〔V03 s012.b0015〕〔V03 s012.b0150〕〔V03 s018.b0341〕〔V03 s018.b0368〕
  - 追記 — 第十四章：冒頭の〈旅は出会いと別れの連続〉の段落が戦いの後にほぼ同文で置かれ、意味が別の選択をした私たちの話に限定される。〔V03 s032.b0011〕〔V03 s032.b0459〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 低いから中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0902。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0941 — お嬢様言葉の役割語が剝がれる人物と保たれる人物（第四章のローズマリー WW-SUB-157、第六章のサビーネ WW-SUB-165）

- **Units:** WW-U-0904（第四章）、WW-U-0906（第六章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** お嬢様言葉の役割語が剝がれる人物と保たれる人物（第四章のローズマリー WW-SUB-157、第六章のサビーネ WW-SUB-165）。THEMATIC_ANALOGY、低いから中。〔V03 s016.b0070〕〔V03 s018.b0064〕〔V03 s018.b0231〕〔V03 s018.b0338〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 低いから中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0942 — WW-SUB-171 と WW-SUB-161

- **Units:** WW-U-0905（第五章）、WW-U-0907（第七章）、WW-U-0914（第十四章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-171 と WW-SUB-161 の縁。POSSIBLE_SAME_REFERENT、とても高い。名、師、第五章の薬を自分の発明と言うこと、フランの〈前回のことで懲りてます〉。確認の案を査読に回す。〔V03 s019.b0018〕〔V03 s019.b0082〕〔V03 s017.b0026〕
  - 追記 — 査読の後：第 13 行、KEEP_POSSIBLE、とても高い。確認の案を取り下げる。第十四章は師匠も多くの〈私〉に同じだと言う〔V03 s032.b0533〕ので、修行の頃の記憶の共有は、同じ〈私〉か、同じ師の下で修行した別の〈私〉かを分けない（R-01）。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** とても高い。 後の扱い：追記 — 査読の後：第 13 行、KEEP_POSSIBLE、とても高い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0943 — WW-SUB-171 と WW-SUB-001

- **Units:** WW-U-0907（第七章）、WW-U-0914（第十四章。旅路の段の条件の所在で、縁の端ではない）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-171 と WW-SUB-001 の縁。POSSIBLE_SAME_REFERENT。名の段はとても高く、確認の案を査読に回す。旅路の段は修行の時期について区別が立ちにくい（第十四章で修行の時期は全員に共通）。〔V03 s019.b0140〕〔V03 s019.b0158〕〔V03 s032.b0531–0533〕
  - 追記 — 巻の段階：名の段の確認としてだけ査読に問う（第 11 行）。
  - 追記 — 査読の後：第 11 行、CONFIRM。SAME_REFERENT_CONFIRMED、名の段（WW-R-0916）。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉（第十四章）。それは名の段の確認を妨げない（WW-R-0901）。旅路の段は Evidence の追記と Confidence のとおり。
- **Confidence:** 確認。名の段。査読の同定の表の第 11 行、CONFIRM（WW-R-0916）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E、I。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-0944 — WW-SUB-172 と WW-SUB-026（イレイナの母）

- **Units:** WW-U-0907（第七章）、WW-U-0301（第一巻第一章）、WW-U-0313（第一巻第十三章）、WW-U-0314（第一巻第十四章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-172 と WW-SUB-026（イレイナの母）の縁。POSSIBLE_SAME_REFERENT、高い。根拠：内側の語り手の親であること、女性的な口調。補い：第一巻の母の魔法の熟練、フランが翌年ロベッタで母に会ったこと。対抗：父（WW-SUB-025）。WW-X-0943 の処分に依存する。〔V03 s019.b0008〕〔V03 s019.b0040〕〔V03 s019.b0179〕〔V01 s027.b0036〕〔V01 s029.b0388〕
  - 追記 — 査読の後：第 24 行、高いのまま、根拠を組み直す（R-04）。主な支えは第一巻の修行の規則〔V01 s009.b0120–0122〕で、受け手はフランの師なので魔女で、女性である蓋然性が高い。口調は補いにとどめる。反対の材料は、第一巻の語り手が母を魔道士とは思えないほど熟練していたと言う文〔V01 s027.b0036〕。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** 追記の中の反対の材料〔V01 s027.b0036〕。魔道士の語には二つの意味がある〔V01 s009.b0119–0120〕ので、反対の力は弱い。
- **Competing grouping:** 父（WW-SUB-025）。
- **Confidence:** 高い。 後の扱い：追記 — 査読の後：第 24 行、高いのまま、根拠を組み直す（R-04）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0945 — フランが師に経過を報告する関係と、第一巻のフランの〈どうしても会いたい人〉（WW-X-0313 の延長）

- **Units:** WW-U-0907（第七章）、WW-U-0309（第一巻第九章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** フランが師に経過を報告する関係と、第一巻のフランの〈どうしても会いたい人〉（WW-X-0313 の延長）。POSSIBLE_SAME_REFERENT、低いから中。本文は名指さない。〔V03 s019.b0007–0008〕〔V01 s021.b0012〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 低いから中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0946 — WW-SUB-176 と WW-SUB-162 の縁（受け手の喋る瓶と第五章の小瓶）

- **Units:** WW-U-0905（第五章）、WW-U-0907（第七章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-176 と WW-SUB-162 の縁（受け手の喋る瓶と第五章の小瓶）。POSSIBLE_SAME_REFERENT、中。第五章の小瓶は薬がほぼ空だった。薬が同じ発明であることは確定。〔V03 s019.b0034〕〔V03 s019.b0041〕〔V03 s017.b0072〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0947 — 語り手の同じ台詞を手紙と内側で二度示す（同じ単位の中）

- **Units:** WW-U-0907（第七章）。
- **Relation type:** SAME_EVENT_RETOLD
- **Evidence of identity or analogy:** 語り手の同じ台詞を手紙と内側で二度示す（同じ単位の中）。SAME_EVENT_RETOLD の案（査読待ち。処分まで確定としない）。〔V03 s019.b0013〕〔V03 s019.b0106–0107〕
  - 追記 — 査読の後：第 27 行、CONFIRM。SAME_EVENT_RETOLD（WW-R-0922）。一つの章の中の二度の提示で、旅路に依存しない。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 確認。査読の同定の表の第 27 行、CONFIRM（WW-R-0922）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING.md) E、I。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この辺が結ぶ指示物または出来事の同一だけ。解釈や性向の一般化には使わない。

### WW-X-0948 — 黒丸はイレイナの語りでない区間を記す（第三巻）

- **Units:** WW-U-0904（第四章）、WW-U-0907（第七章）、WW-U-0909（第九章）、WW-U-0912（第十二章）、WW-U-0913（第十三章）、WW-U-0914（第十四章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 黒丸が一人称の内側から外側の枠への戻りを記す（第四章、第七章）。FORMAL_RHYME、高い（第七章までの二例のすべて）。〔V03 s016.b0127〕〔V03 s019.b0170〕
  - 追記 — 第九章で、白丸の後はつねにイレイナの〈私〉、黒丸の後はつねにほうきの〈わたくし〉（十一のうち十一）。黒丸の区間どうしが続く所がある。第四章、第七章、第九章の三例には二つの言い方が合う：黒丸はイレイナ以外の声の系列を記す、または黒丸は外の層または時間の上で後の層を記す。第七章で記した〈内側から枠への戻り〉は狭すぎるので、この二つに改める。FORMAL_RHYME、高い（言い方は WW-OE-0968 で未決）。〔V03 s016.b0127〕〔V03 s019.b0170〕〔V03 s021.b0134〕〔V03 s021.b0421〕〔V03 s021.b0661〕
  - 追記 — 第十二章の黒丸三つの後はイレイナでない語り手（本の旅の魔女、フラン、サヤ）、白丸の後は WW-SUB-211。三つの黒丸の区間は時間の上で白丸の区間より前なので、〈後の層〉の言い方は成り立たない。S-FORM の数えで第三巻のここまでの黒丸十二がすべて同じ側。〔V03 s028.b0004〕〔V03 s028.b0059〕〔V03 s028.b0129〕〔V03 s028.b0196〕
  - 追記 — 第十三章の黒丸一つの後は、作中の人物として特定されない三人称の声（WW-SUB-226）でシーラとサヤを語る。黒丸はイレイナの語りでない区間を記すとだけ言え、〈作中のイレイナ以外の人物の語り〉とまでは一般化しない（S-NARR の限定）。白丸五は語り手の区間の区切り。〔V03 s031.b0376–0379〕〔V03 s031.b0404〕
  - 追記 — 第十四章は白丸十一だけで黒丸がない。短髪の私が日記を語り始める箇所にも黒丸は来ない。規則に反しないが確証もしない。〔V03 s032.b0029–0031〕〔V03 s032.b0526–0530〕
  - 注（主任、第七章の R1）：第三巻の黒丸は s016 に一つ、s019 に一つ、s021（第九章）に七つ、s028 に三つ、s031 に一つ。働きは巻の段階で確かめる。
  - 追記 — WW-CP-01（2026-12-23、WW-R-9030）：WW-C-1223、WW-F-0901、WW-F-1204 を見る。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 高い。 後の扱い：注（主任、第七章の R1）：第三巻の黒丸は s016 に一つ、s019 に一つ、s021（第九章）に七つ、s028 に三つ、s031 に一つ。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0949 — 枠の語り手が語ったはずの中身を当事者の一人称が語る差し替え（第四章の老人の語り、第七章のフランの報告）

- **Units:** WW-U-0904（第四章）、WW-U-0907（第七章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 枠の語り手が語ったはずの中身を当事者の一人称が語る差し替え（第四章の老人の語り、第七章のフランの報告）。FORMAL_RHYME、中から高。〔V03 s016.b0127〕〔V03 s019.b0077–0078〕〔V03 s019.b0174〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中から高。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0950 — 師弟の三代が似る（第五章の〈似た者同士〉、第七章の〈先生そっくり〉）

- **Units:** WW-U-0905（第五章）、WW-U-0907（第七章）、WW-U-0912（第十二章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 師弟の三代が似る（第五章の〈似た者同士〉、第七章の〈先生そっくり〉）。FORMAL_RHYME、中。語り手の番号の縁の処分に従う。〔V03 s017.b0080〕〔V03 s019.b0046〕
  - 追記 — 第十二章で、見習いのフランが灰色の髪の師匠に振り回され、師匠は答え、フランは問う。第五章でフランが語り手を振り回し、語り手に答える構図と逆向きに重なる。見習いと師の時期のフランの食への関心（同じ WW-SUB-003）。語り手の番号の縁と WW-X-0986 の処分に従う。〔V03 s028.b0064〕〔V03 s028.b0075〕〔V03 s028.b0115–0127〕〔V03 s017.b0091〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0951 — 調子に乗る弟子が痛い目を見る（第一巻第九章の両親の依頼、第七章の放置の自業自得）

- **Units:** WW-U-0907（第七章）、WW-U-0309（第一巻第九章）、WW-U-0313（第一巻第十三章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 調子に乗る弟子が痛い目を見る（第一巻第九章の両親の依頼、第七章の放置の自業自得）。SITUATION_VARIATION、中。第一巻第十三章の自己評価とは時期の上で両立する。〔V01 s019.b0236〕〔V01 s027.b0090〕〔V03 s019.b0021〕〔V03 s019.b0165〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0952 — フランと語り手の親の師弟関係を第一巻は伏せ、第三巻で明かす（WW-X-0336 の範囲の、巻をまたぐ例）

- **Units:** WW-U-0907（第七章）、WW-U-0309（第一巻第九章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** フランと語り手の親の師弟関係を第一巻は伏せ、第三巻で明かす（WW-X-0336 の範囲の、巻をまたぐ例）。SITUATION_VARIATION、中。矛盾ではない。WW-X-0942 から WW-X-0944 が成り立つ場合に限る。〔V01 s019.b0229〕〔V01 s021.b0012〕〔V03 s019.b0008〕〔V03 s019.b0025〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0953 — WW-SUB-177 と WW-SUB-001

- **Units:** WW-U-0908（第八章）、WW-U-0914（第十四章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-177 と WW-SUB-001 の縁。POSSIBLE_SAME_REFERENT。名の段はこの単位に名がないので評価できない。外見と身分の段は高い。旅路の段は UNRESOLVED（第十四章に複数のイレイナ）。〔V03 s020.b0017〕〔V03 s020.b0064〕〔V03 s032.b0069–0070〕
  - 追記 — 査読の後：第 18 行、縁の強さは中から高。名は本文に書かれない〔V03 s020.b0064〕ので、〈名は伏せられる〉の語を改めた（R-08）。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 中から高。 後の扱い：追記 — 査読の後：第 18 行、縁の強さは中から高。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0908。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0954 — WW-SUB-179 と WW-SUB-180 の縁（ベンチの生き物はノールドの妻か）

- **Units:** WW-U-0908（第八章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-179 と WW-SUB-180 の縁（ベンチの生き物はノールドの妻か）。POSSIBLE_SAME_REFERENT、中。WW-X-0955 に依存する。対抗：別の呪われた魔女、呪いと無関係の生き物。〔V03 s020.b0076〕〔V03 s020.b0097〕〔V03 s020.b0099〕〔V03 s020.b0162〕〔V03 s020.b0248〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 別の呪われた魔女、呪いと無関係の生き物。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0908。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0955 — WW-SUB-179 と WW-SUB-185 の縁（ベンチの生き物は呪われた魔女の一人か）

- **Units:** WW-U-0908（第八章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-179 と WW-SUB-185 の縁（ベンチの生き物は呪われた魔女の一人か）。POSSIBLE_SAME_REFERENT、中。似た姿、時期、呪いが十年で解けること。国の外にいる経緯は書かれない。〔V03 s020.b0097〕〔V03 s020.b0162〕〔V03 s020.b0182〕〔V03 s020.b0224〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0908。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0956 — 〈今年で十年目〉の韻（第四章の枠、第八章の章題と最後の台詞）

- **Units:** WW-U-0904（第四章）、WW-U-0908（第八章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 〈今年で十年目〉の韻（第四章の枠、第八章の章題と最後の台詞）。FORMAL_RHYME、中。同じ出来事、同じ地域の証拠はない。〔V03 s014.b0004〕〔V03 s016.b0141〕〔V03 s020.b0229〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0908。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0957 — ローブを脱いで魔女と見られにくい格好と、魔女の名乗りの強調（第四章の〈本物の魔女〉、第二巻の WW-X-0697）

- **Units:** WW-U-0904（第四章）、WW-U-0908（第八章）、WW-U-0913（第十三章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** ローブを脱いで魔女と見られにくい格好と、魔女の名乗りの強調（第四章の〈本物の魔女〉、第二巻の WW-X-0697）。SITUATION_VARIATION、中。語り手の番号が違うので性向の証拠にしない。縁の処分に依存する。〔V03 s014.b0158〕〔V03 s020.b0016〕〔V03 s020.b0064〕
  - 追記 — 第十三章：魔女と見られて萎縮されるのを避けてブローチを外す。その結果、犯人に〈魔導士〉と誤認される。〔V03 s031.b0009〕〔V03 s031.b0318–0320〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0908。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0913。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0958 — 〈まあ、〜けど〉で感情を引っ込める地の文の型（第一章、第四章、第八章）

- **Units:** WW-U-0901（第一章）、WW-U-0904（第四章）、WW-U-0908（第八章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 〈まあ、〜けど〉で感情を引っ込める地の文の型（第一章、第四章、第八章）。FORMAL_RHYME、中。話し癖は同定の証拠にしない。〔V03 s011.b0067〕〔V03 s014.b0209〕〔V03 s020.b0238〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0901。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0908。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0959 — 人が物に近いものになる呪いと、第五章、第七章の物が話し人になる筋

- **Units:** WW-U-0905（第五章）、WW-U-0907（第七章）、WW-U-0908（第八章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 人が物に近いものになる呪いと、第五章、第七章の物が話し人になる筋。THEMATIC_ANALOGY、低い。本文の結びつけはない。〔V03 s017.b0026〕〔V03 s019.b0115〕〔V03 s020.b0188〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 低い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0908。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0960 — WW-SUB-187 と WW-SUB-001

- **Units:** WW-U-0909（第九章）、WW-U-0914（第十四章。旅路の段の条件の所在で、縁の端ではない）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-187 と WW-SUB-001 の縁。POSSIBLE_SAME_REFERENT。名の段はとても高く、確認の案を査読に回す。旅路の段は UNRESOLVED（第十四章に複数のイレイナ）。〔V03 s021.b0008〕〔V03 s021.b0500–0502〕〔V03 s032.b0069–0070〕
  - 追記 — 巻の段階：名の段の確認としてだけ査読に問う。第九章の語り手は〈グールの私〉ではないという除外だけが旅路の段で言える（第 12 行）。〔V03 s021.b0651〕〔V03 s032.b0523〕
  - 追記 — 査読の後：第 12 行、CONFIRM。SAME_REFERENT_CONFIRMED、名の段（WW-R-0917）。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉（第十四章）。それは名の段の確認を妨げない（WW-R-0901）。旅路の段は Evidence の追記と Confidence のとおり。
- **Confidence:** 確認。名の段。査読の同定の表の第 12 行、CONFIRM（WW-R-0917）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E、I。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-0961 — WW-SUB-187 と WW-SUB-171（第七章の内側の語り手）

- **Units:** WW-U-0907（第七章）、WW-U-0909（第九章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-187 と WW-SUB-171（第七章の内側の語り手）の縁。POSSIBLE_SAME_REFERENT、とても高い。修行の時にフラン先生と作った魔法の記憶。確認の案を査読に回す。〔V03 s021.b0332〕〔V03 s021.b0362〕〔V03 s019.b0111–0115〕
  - 追記 — 査読の後：第 14 行、KEEP_POSSIBLE、とても高い。確認の案を取り下げる。理由は WW-X-0942 の追記と同じ。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** とても高い。 後の扱い：追記 — 査読の後：第 14 行、KEEP_POSSIBLE、とても高い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0962 — 第九章でほうきにかけた魔法と第七章の〈物を人に変える魔法〉

- **Units:** WW-U-0905（第五章）、WW-U-0907（第七章）、WW-U-0909（第九章）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** 第九章でほうきにかけた魔法と第七章の〈物を人に変える魔法〉〔V03 s019.b0115〕（同じ発明）。SAME_REFERENT の案（査読待ち）、とても高い。〈久々〉と第七章の〈それっきり〉は両立する。第五章の薬、第七章の魔法、第九章の使用の系列で、物が語る度合いが段階的に増す。WW-X-0961 に依存する。〔V03 s017.b0026〕〔V03 s019.b0115〕〔V03 s019.b0128–0130〕〔V03 s019.b0174〕〔V03 s021.b0026〕〔V03 s021.b0362〕
  - 追記 — 査読の後：第 25 行、CONFIRM（発明の種類の同一として）。SAME_REFERENT_CONFIRMED（WW-R-0921）。使い手の同一は WW-X-0942、WW-X-0961 のとおり POSSIBLE。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 確認。査読の同定の表の第 25 行、CONFIRM（WW-R-0921）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING.md) E、I。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 発明の種類の同一だけ。使い手の同一（WW-X-0942、0961）や性向の一般化には使わない。

### WW-X-0963 — 猫の国の回想と第二巻第十四章（WW-U-0615）

- **Units:** WW-U-0909（第九章）、WW-U-0615（第二巻第十四章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 猫の国の回想と第二巻第十四章（WW-U-0615）。SAME_EVENT_RETOLD の案（査読待ち。処分まで確定としない）。〈猫を拒絶する体質〉の句が一致する。WW-X-0960 に依存する。WW-OE-0696 への答えの案。〔V03 s021.b0273–0274〕〔V03 s021.b0465〕〔V02 s033.b0064〕〔V02 s033.b0079–0084〕
  - 追記 — 査読の後：第 28 行、KEEP_POSSIBLE、高い。二つに分ける。型の一致（猫に心を奪われる国から、猫を拒む体質で抜けた）は OBSERVATION、高い。第二巻第十四章の同じ一回の出来事であることは POSSIBLE、高い。台帳の WW-OE-0696 への答えの案は取り下げ、WW-OE-0696 は開いたまま。WW-F-0611 の閉じる案も取り下げた（この巻では外れていない）。
  - 注（主任、第九章の R1、査読の後に改めた）：第九章の語り手が猫を拒む体質で脱出できたと振り返ること〔V03 s021.b0274〕は、台帳の WW-OE-0696 への答えに使わない。同じ一回の出来事であることは POSSIBLE、高い（査読 R-01、第 28 行）。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 型の一致（猫に心を奪われる国から、猫を拒む体質で抜けた）だけで、第二巻第十四章の同じ一回の出来事ではないという束ね方（追記の〈二つに分ける〉）。第三巻の〈私〉は〈私〉ごとの旅路を持ちうる（WW-X-0999）。
- **Confidence:** 高い。 後の扱い：追記 — 査読の後：第 28 行、KEEP_POSSIBLE、高い。 注（主任、第九章の R1、査読の後に改めた）：第九章の語り手が猫を拒む体質で脱出できたと振り返ることは、台帳の WW-OE-0696 への答えに使わない。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0964 — ほうきのグールの苦情と第二巻第十二章（WW-U-0613）

- **Units:** WW-U-0909（第九章）、WW-U-0914（第十四章）、WW-U-0613（第二巻第十二章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** ほうきのグールの苦情と第二巻第十二章（WW-U-0613）。SAME_EVENT_RETOLD の案（査読待ち。処分まで確定としない）。刺された側から言い直す。WW-X-0960 に依存する。〔V03 s021.b0651〕〔V02 s027.b0082〕〔V02 s027.b0091〕〔V02 s027.b0261〕
  - 追記 — 査読の後：第 29 行、KEEP_POSSIBLE、高い。二つに分ける。型の一致は OBSERVATION、高い。第二巻第十二章の同じ一回の出来事であることは POSSIBLE、高い。グールのまま死者の国から逃げなかった〈私〉もいる〔V03 s032.b0523〕。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 型の一致だけで、第二巻第十二章の同じ一回の出来事ではないという束ね方（追記の〈二つに分ける〉）。第十四章の回し読みでは、グールのまま死者の楽園から逃げなかった〈私〉もいる〔V03 s032.b0523〕。
- **Confidence:** 高い。 後の扱い：追記 — 査読の後：第 29 行、KEEP_POSSIBLE、高い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0965 — 同じ文言による語りの水準の接合（第四章のラベル、第七章の台詞、第九章の〈助けてください〉）

- **Units:** WW-U-0904（第四章）、WW-U-0907（第七章）、WW-U-0909（第九章）、WW-U-0912（第十二章）、WW-U-0914（第十四章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 同じ文言による語りの水準の接合（第四章のラベル、第七章の台詞、第九章の〈助けてください〉）。FORMAL_RHYME、高い。〔V03 s014.b0218〕〔V03 s016.b0146〕〔V03 s019.b0013〕〔V03 s019.b0106〕〔V03 s021.b0030〕〔V03 s021.b0368〕
  - 追記 — 第十二章：最初の刻文が、書物の中の行為、第三の区間の壁の上の文字、第四の区間の二つの記念碑と、同じ文言のまま三つの語りの水準を移る。本巻で最も大きな例。〔V03 s028.b0043〕〔V03 s028.b0154〕〔V03 s028.b0214–0215〕
  - 追記 — 第十四章：戦いの後の空の文が目覚めの冒頭の文として繰り返され、夢と現実の水準を同じ文で結ぶ。〔V03 s032.b0451〕〔V03 s032.b0635〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 高い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0966 — 手紙で始まる〈物々語〉（第七章の往復書簡、第九章の見出しのない手紙）

- **Units:** WW-U-0907（第七章）、WW-U-0909（第九章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 手紙で始まる〈物々語〉（第七章の往復書簡、第九章の見出しのない手紙）。書き手は後に地の文で手紙を書く姿を見せられる。FORMAL_RHYME、中。〔V03 s019.b0004〕〔V03 s019.b0107〕〔V03 s021.b0004〕〔V03 s021.b0336〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0967 — 〈似る〉の言（第五章の師弟、第七章の師とその師、第九章の持ち主とほうき）

- **Units:** WW-U-0905（第五章）、WW-U-0907（第七章）、WW-U-0909（第九章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 〈似る〉の言（第五章の師弟、第七章の師とその師、第九章の持ち主とほうき）。FORMAL_RHYME、中。第五章と第九章は噓のつき方が似る。連鎖は WW-X-0944、WW-X-0961 などに依存し、性向の証拠にしない。〔V03 s017.b0080〕〔V03 s019.b0046〕〔V03 s021.b0042〕〔V03 s021.b0575〕〔V03 s021.b0636〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0968 — 持ち主の魔法で人になった持ち物（第七章の杖、第九章のほうき）

- **Units:** WW-U-0907（第七章）、WW-U-0909（第九章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 持ち主の魔法で人になった持ち物（第七章の杖、第九章のほうき）。どちらも持ち主より年上の大人の女性の姿で、杖は襲い、ほうきは救う。SITUATION_VARIATION、中から高。WW-X-0961 に依存する。〔V03 s019.b0139–0140〕〔V03 s019.b0154〕〔V03 s021.b0038〕〔V03 s021.b0649〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中から高。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0969 — 雨を嫌う言（第八章の語り手、第九章の語り手）

- **Units:** WW-U-0908（第八章）、WW-U-0909（第九章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 雨を嫌う言（第八章の語り手、第九章の語り手）。SITUATION_VARIATION、中。主体番号が違うので性向の証拠にしない。〔V03 s020.b0018〕〔V03 s021.b0077〕〔V03 s021.b0279〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0908。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0970 — WW-SUB-195 と WW-SUB-001

- **Units:** WW-U-0910（第十章）、WW-U-0914（第十四章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-195 と WW-SUB-001 の縁。POSSIBLE_SAME_REFERENT。名の段と外見の段はこの単位に材料がないので評価できない。身分の段（魔女、杖、旅人）は中。旅路の段は UNRESOLVED（第十四章に複数のイレイナ）。話し癖は証拠にしない。〔V03 s024.b0014〕〔V03 s024.b0101〕〔V03 s024.b0138〕〔V03 s032.b0069–0070〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 身分の段は中。名と外見の段は評価できない。旅路の段は UNRESOLVED。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0910。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0971 — 語り手が自分の知識や魔女の肩書を使い、事実と違う形で金を得る（第一章の偽の占い、第一巻第四章の旅の占い師と〈半額〉の看板、第六章の果物のちらつかせ、第十章の分け前と退治の申し出）

- **Units:** WW-U-0901（第一章）、WW-U-0906（第六章）、WW-U-0909（第九章）、WW-U-0910（第十章）、WW-U-0911（第十一章）、WW-U-0304（第一巻第四章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 語り手が自分の知識や魔女の肩書を使い、事実と違う形で金を得る（第一章の偽の占い、第一巻第四章の旅の占い師と〈半額〉の看板、第六章の果物のちらつかせ、第十章の分け前と退治の申し出）。WW-X-0903 を含む。反例は第九章の礼金の拒否。SITUATION_VARIATION、中。WW-X-0901、WW-X-0970 などの縁に依存し、性向の証拠にしない。〔V03 s011.b0012〕〔V01 s014.b0112〕〔V01 s014.b0202〕〔V03 s018.b0171〕〔V03 s024.b0112〕〔V03 s024.b0143〕〔V03 s023.b0010〕
  - 追記 — 第十一章で、金欠から始まり〈お金に対する執着心〉を言う語り手が、結びで報酬を受け取らない。第九章に続く二つ目の反例。〔V03 s025.b0025〕〔V03 s025.b0085〕〔V03 s027.b0086–0087〕
  - 注（主任、第十章の R1）：S-RECUR の言う第一巻第四章との差（語り手が騒ぎの片方を作る）を、主任は確かめていない。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** 反例は第九章の礼金の拒否。 第九章に続く二つ目の反例。 ほかの反例の欄は立てていない（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0901。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0972 — 魔女の肩書の使い分け（第四章の〈本物の魔女〉、第八章の名乗り、第十章の〈大変便利〉）

- **Units:** WW-U-0904（第四章）、WW-U-0908（第八章）、WW-U-0910（第十章）、WW-U-0913（第十三章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 魔女の肩書の使い分け（第四章の〈本物の魔女〉、第八章の名乗り、第十章の〈大変便利〉）。SITUATION_VARIATION、中。主体番号が違うので縁に依存し、性向の証拠にしない。〔V03 s014.b0158〕〔V03 s020.b0064〕〔V03 s024.b0138〕
  - 追記 — 第十三章：ブローチを外して〈ただの魔法使い〉として歩き、名乗りでは〈灰の魔女〉を出し、別れでは称号を交換し直す。〔V03 s031.b0001〕〔V03 s031.b0009〕〔V03 s031.b0370–0373〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0904。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0908。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0910。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0973 — 〈あくどい〉：第六章でサビーネに〈あくどいやり口〉の輩を教えた語り手と、第十章で〈少々あくどい笑み〉を浮かべる語り手

- **Units:** WW-U-0906（第六章）、WW-U-0910（第十章）。
- **Relation type:** LEXICAL_SIMILARITY
- **Evidence of identity or analogy:** 〈あくどい〉：第六章でサビーネに〈あくどいやり口〉の輩を教えた語り手と、第十章で〈少々あくどい笑み〉を浮かべる語り手。LEXICAL_SIMILARITY、中（対照を含む）。WW-X-0970 に依存する。倫理の仮説は性向の証拠にせず巻に渡す。〔V03 s018.b0187〕〔V03 s018.b0191〕〔V03 s024.b0094〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0910。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0974 — 読み手への呼びかけ（第三章の記事の文体、第九章の手紙の〈あなた〉、第十章の〈想像してみてください〉〈とお思いでしょうが〉）

- **Units:** WW-U-0903（第三章）、WW-U-0909（第九章）、WW-U-0910（第十章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 読み手への呼びかけ（第三章の記事の文体、第九章の手紙の〈あなた〉、第十章の〈想像してみてください〉〈とお思いでしょうが〉）。FORMAL_RHYME、中。挙げた三つの章の中では、第十章だけが、語り手の地の文から作中にいない読み手に向く。巻の中では第十四章にも例がある〔V03 s032.b0443〕。〔V03 s013.b0004–0008〕〔V03 s021.b0004–0006〕〔V03 s024.b0042〕〔V03 s024.b0070〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0903。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0910。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0975 — 計略の伏せと後出し（第五章の罠、第六章の〈そう、私です。〉、第九章のほうきに託す計画、第十章の伏せた指示と最後の申し出）

- **Units:** WW-U-0905（第五章）、WW-U-0906（第六章）、WW-U-0909（第九章）、WW-U-0910（第十章）、WW-U-0914（第十四章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 計略の伏せと後出し（第五章の罠、第六章の〈そう、私です。〉、第九章のほうきに託す計画、第十章の伏せた指示と最後の申し出）。FORMAL_RHYME、中から高。〔V03 s017.b0086–0087〕〔V03 s018.b0116〕〔V03 s021.b0332〕〔V03 s021.b0358〕〔V03 s024.b0095〕〔V03 s024.b0143〕
  - 追記 — 第十四章：創設者の正体に途中で気づいていたこと、他の私を追い出したのが策略だったことを事後に明かし、国が壊れたのは偶然と区別する。〔V03 s032.b0584〕〔V03 s032.b0606〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中から高。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0906。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0976 — WW-SUB-201 と WW-SUB-001

- **Units:** WW-U-0911（第十一章）、WW-U-0914（第十四章。旅路の段の条件の所在で、縁の端ではない）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-201 と WW-SUB-001 の縁。POSSIBLE_SAME_REFERENT。名の段はとても高く、確認の案を査読に回す。旅路の段は UNRESOLVED（第十四章に複数のイレイナ）。〔V03 s025.b0008〕〔V03 s025.b0089〕〔V03 s025.b0140〕〔V03 s032.b0069–0070〕
  - 追記 — 巻の段階の検定で確認の案を取り下げる。POSSIBLE_SAME_REFERENT のまま、名の段はとても高く、旅路の段は UNRESOLVED（WW-X-0998 の条件つき）。第十一章の語り手と第十三章の語り手を同時に WW-SUB-001 と確認すると二人が同じ人になり、第十四章が示す経歴の違いと矛盾する。〔V03 s025.b0266–0268〕〔V03 s032.b0519〕〔V03 s032.b0402〕
  - 追記 — 査読の後：第 2 行、名の段は CONFIRM、旅路の段は UNRESOLVED。SAME_REFERENT_CONFIRMED、名の段（WW-R-0918）。旅路の段は WW-X-0998 に依存する。巻の段階の取り下げは、名の段と旅路の段を分けない確認の案についてのもので、その判断は保つ。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉（第十四章）。それは名の段の確認を妨げない（WW-R-0901）。旅路の段は Evidence の追記と Confidence のとおり。
- **Confidence:** 確認。名の段。査読の同定の表の第 2 行、CONFIRM（WW-R-0918）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0911。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E、I。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-0977 — 自分を犠牲にして魔力を得る（第一巻第十二章の記憶の代償、第二巻第八章の声の犠牲、第三巻第十一章の規則の言とエステルの記憶）

- **Units:** WW-U-0911（第十一章）、WW-U-0312（第一巻第十二章）、WW-U-0609（第二巻第八章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 自分を犠牲にして魔力を得る（第一巻第十二章の記憶の代償、第二巻第八章の声の犠牲、第三巻第十一章の規則の言とエステルの記憶）。台帳の WW-X-0657 に加える。SITUATION_VARIATION、中。一般則として述べられるのは人物と語り手の言。〔V01 s026.b0380〕〔V02 s022.b0243〕〔V03 s025.b0187–0191〕〔V03 s027.b0071–0072〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0911。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0978 — 〈ただの旅人で、魔女で〉と第一巻第十三章の母の約束〈魔女だろうと何だろうと、あなたは旅人なの〉

- **Units:** WW-U-0911（第十一章）、WW-U-0313（第一巻第十三章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 〈ただの旅人で、魔女で〉と第一巻第十三章の母の約束〈魔女だろうと何だろうと、あなたは旅人なの〉。THEMATIC_ANALOGY、低いから中。本文は母の言葉を引かない。WW-X-0976 に依存する。〔V03 s027.b0095〕〔V01 s027.b0088〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 低いから中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0911。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0979 — 〈私は（、）怖かったのです。〉（第九章の結び、第十一章の結び）

- **Units:** WW-U-0909（第九章）、WW-U-0911（第十一章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 〈私は（、）怖かったのです。〉（第九章の結び、第十一章の結び）。FORMAL_RHYME、中。恐れの対象は違う（物の声を聞くこと、惨劇）。WW-X-0960、WW-X-0976 に依存し、性向の証拠にしない。〔V03 s023.b0019〕〔V03 s027.b0092〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0911。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0980 — 作中の物語を締める〈めでたしめでたし〉（台帳の WW-X-0350、WW-X-0616、WW-X-0702）

- **Units:** WW-U-0911（第十一章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 作中の物語を締める〈めでたしめでたし〉（台帳の WW-X-0350、WW-X-0616、WW-X-0702）。第十一章では語り手がすぐ〈ありふれた不幸な物語〉と言い換え、山場の後に〈こうして。〉〈幕を下ろした〉で同じ型が反転する。FORMAL_RHYME、中。〔V03 s025.b0048–0050〕〔V03 s027.b0048–0049〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0911。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0981 — 対になる二人を線で分けた画面に並べる挿絵（第九章は縦の線、第十一章は斜めの線）

- **Units:** WW-U-0909（第九章）、WW-U-0911（第十一章）、WW-U-0913（第十三章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 対になる二人を線で分けた画面に並べる挿絵（第九章は縦の線、第十一章は斜めの線）。FORMAL_RHYME、中。〔V03 画像 images/00018.jpeg、配置 s022.b0001〕〔V03 画像 images/00021.jpeg、配置 s026.b0001〕
  - 追記 — 第十三章の挿絵も一枚を斜線で二つの画面に分ける（第九章、第十一章に続き三例目）。主画面はシーラ、小枠は煙を払うイレイナで、出会いの二人を分ける。〔V03 画像 images/00024.jpeg、配置 s030.b0001〕〔V03 s029.b0024〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0909。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0911。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0913。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0982 — WW-SUB-203（Ａのセレナ）と WW-SUB-204（Ｂの少女）

- **Units:** WW-U-0911（第十一章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-203（Ａのセレナ）と WW-SUB-204（Ｂの少女）。POSSIBLE_SAME_REFERENT、高い。Ｂの過去が到着時点までＡと同じという前提に依存し、二人の干渉より前に用意された黒い布がこの前提を強く支える。〔V03 s025.b0297–0301〕〔V03 s025.b0465–0466〕 追記 — WW-CP-01（2026-12-23、WW-R-9074）：黒い布は、本番の強盗の身なりとして先に語られ〔V03 s025.b0277〕〔V03 s025.b0391〕、少女が認める計画〔V03 s025.b0460–0462〕と合う。強さは変えない。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 高い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0911。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0983 — WW-SUB-211 と WW-SUB-001

- **Units:** WW-U-0912（第十二章）、WW-U-0313（第一巻第十三章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-211 と WW-SUB-001 の縁。POSSIBLE_SAME_REFERENT、高い。名乗りはなく、名の頭の二字〈イレ〉を自分の名かと疑う言と、外見、〈ニケの冒険譚〉への愛着（第一巻の語り手が一番好きだった小説）。確認の案は出さず、名の段の扱いを査読に委ねる。〔V03 s028.b0199–0205〕〔V03 s028.b0276–0277〕〔V01 s027.b0008〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 高い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0984 — WW-SUB-212（第一の区間の旅の魔女）と台帳の WW-SUB-045（ニケ、主人公または作者の筆名）

- **Units:** WW-U-0912（第十二章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-212（第一の区間の旅の魔女）と台帳の WW-SUB-045（ニケ、主人公または作者の筆名）の縁。POSSIBLE_SAME_REFERENT、中。根拠は出典の一行と、第四の区間の伝聞〈作中の魔女が訪れ〉〈作者が実際に訪れ〉。抜粋の〈私〉と作者が同じ人かは明言されない。〔外部知識の混入の疑い〕〔V03 s028.b0057〕〔V03 s028.b0205–0207〕 追記 — WW-CP-01（2026-12-23、WW-R-9023）：WW-X-1517、1518、1560 を見る。強さは上げない。0986 と 1517、1518 は一緒に見直した。1517 は中、1518 は中から高、1560 は中から高である（WW-R-9063、2026-12-23）。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** 年の計算：風習は始まって十数年〔V03 s028.b0147〕。師匠は壁がまっさらな時に来て、フランと来た時は二十代の半ば〔V03 s028.b0071〕〔V03 s028.b0090〕。イレイナは十八歳〔V03 s025.b0111〕。発案が娘の誕生より前なら、十数年の上の端にしか入らない。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0985 — WW-SUB-212 と WW-SUB-213（師匠）

- **Units:** WW-U-0912（第十二章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-212 と WW-SUB-213（師匠）の縁。POSSIBLE_SAME_REFERENT、中。根拠は師匠の自慢〈そう、私よ〉と、前に来た時は壁がまっさらだったという言。フランは聞き流す。台詞の文末の一致は証拠にしない。対抗：誇張または騙り。〔外部知識の混入の疑い〕〔V03 s028.b0088–0092〕〔V03 s028.b0037〕〔V03 s028.b0094〕 追記 — WW-CP-01（2026-12-23、WW-R-9023）：WW-X-1517、1518、1560 を見る。強さは上げない。0986 と 1517、1518 は一緒に見直した。1517 は中、1518 は中から高、1560 は中から高である（WW-R-9063、2026-12-23）。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** 年の計算：風習は始まって十数年〔V03 s028.b0147〕。師匠は壁がまっさらな時に来て、フランと来た時は二十代の半ば〔V03 s028.b0071〕〔V03 s028.b0090〕。イレイナは十八歳〔V03 s025.b0111〕。発案が娘の誕生より前なら、十数年の上の端にしか入らない。
- **Competing grouping:** 誇張または騙り。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0986 — WW-SUB-213 と WW-SUB-172（第七章の手紙の受け手、フランの先生、イレイナの親）

- **Units:** WW-U-0907（第七章）、WW-U-0912（第十二章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-213 と WW-SUB-172（第七章の手紙の受け手、フランの先生、イレイナの親）の縁。POSSIBLE_SAME_REFERENT、中。根拠は〈先生〉の呼称とフランが〈一番弟子〉と呼ばれること。フランの師が一人とは書かれない。WW-X-0944 を経て WW-SUB-026 に及ぶ。老役人の見間違いとサヤの筆跡の推測は補いで、同定の根拠にしない。〔外部知識の混入の疑い〕〔V03 s028.b0071〕〔V03 s028.b0083〕〔V03 s019.b0008〕〔V03 s019.b0025〕〔V03 s028.b0159〕〔V03 s028.b0232–0234〕 追記 — WW-CP-01（2026-12-23、WW-R-9023）：WW-X-1517、1518、1560 を見る。強さは上げない。0986 と 1517、1518 は一緒に見直した。1517 は中、1518 は中から高、1560 は中から高である（WW-R-9063、2026-12-23）。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** 年の計算：風習は始まって十数年〔V03 s028.b0147〕。師匠は壁がまっさらな時に来て、フランと来た時は二十代の半ば〔V03 s028.b0071〕〔V03 s028.b0090〕。イレイナは十八歳〔V03 s025.b0111〕。発案が娘の誕生より前なら、十数年の上の端にしか入らない。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0987 — サヤの〈数年前のどこかの国のどこかの宿屋〉で見た字と、第一巻第一章で語り手が宿の受付のサヤの前で宿泊用紙に記入した場面

- **Units:** WW-U-0912（第十二章）、WW-U-0914（第十四章）、WW-U-0301（第一巻第一章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** サヤの〈数年前のどこかの国のどこかの宿屋〉で見た字と、第一巻第一章で語り手が宿の受付のサヤの前で宿泊用紙に記入した場面。SAME_EVENT_RETOLD の案（査読待ち）。短い言及だけによる。〔V03 s028.b0159〕〔V01 s009.b0167〕〔V01 s009.b0172〕
  - 追記 — 査読の後：第 30 行、KEEP_POSSIBLE、高い。二つに分ける。型の一致は OBSERVATION、高い。第一巻第一章の同じ一回の出来事であることは POSSIBLE、高い。全員が魔法使いの国でサヤに会った〔V03 s032.b0531〕。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 高い。 後の扱い：追記 — 査読の後：第 30 行、KEEP_POSSIBLE、高い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0988 — サヤと語り手の再会の約束（第二巻第八章）と、第十二章で同じ国を数週間の差で訪れて会わないこと

- **Units:** WW-U-0912（第十二章）、WW-U-0609（第二巻第八章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** サヤと語り手の再会の約束（第二巻第八章）と、第十二章で同じ国を数週間の差で訪れて会わないこと。SITUATION_VARIATION、中。台帳の WW-OE-0655 は動かさない。WW-X-0983 に依存する。〔V02 s022.b0495–0497〕〔V03 s028.b0246〕〔V03 s028.b0258〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0989 — 分かれて張り合う共同体（第一巻の米派とパン派の国、第二巻第三章の二つの都、第三巻第十二章の壁の国）

- **Units:** WW-U-0912（第十二章）、WW-U-0914（第十四章）、WW-U-0307（第一巻第七章）、WW-U-0604（第二巻第三章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 分かれて張り合う共同体（第一巻の米派とパン派の国、第二巻第三章の二つの都、第三巻第十二章の壁の国）。SITUATION_VARIATION、中。差：第十二章だけが〈まるで鏡のように〉と言う。S-RECUR の挙げる第三巻の第四章、第八章は主任が照合していない。〔V01 s017.b0037〕〔V02 s014.b0095〕〔V03 s028.b0123〕〔V03 s028.b0266〕
  - 追記 — 第十四章：同じ二人の〈私〉が互いを鏡に映して戦い、勝敗でなく力尽きて和解する（第十二章の〈まるで鏡のように〉似た国、第八章の終戦）。SITUATION_VARIATION、中。〔V03 s032.b0345〕〔V03 s032.b0443–0453〕〔V03 s032.b0481–0483〕〔V03 s028.b0123〕
- **Meaningful variation:** 差：第十二章だけが〈まるで鏡のように〉と言う。 追記 — WW-CP-01（2026-12-23、WW-R-9030）：似ているから争うと言うのは第二巻〔V02 s014.b0095〕、同じだったと知るのは第三巻〔V03 s028.b0266〕、第一巻は侮辱から争う〔V01 s017.b0173–0174〕〔V01 s017.b0205〕。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0990 — WW-SUB-219 と WW-SUB-001

- **Units:** WW-U-0913（第十三章）、WW-U-0914（第十四章。旅路の段の条件の所在で、縁の端ではない）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-219 と WW-SUB-001 の縁。POSSIBLE_SAME_REFERENT。名の段はとても高い（単位自身の名乗りと、別の人物の名での呼びかけ）。SAME_REFERENT_CONFIRMED の案を査読に回す。旅路の段は UNRESOLVED（第十四章の複数のイレイナ）。〔V03 s031.b0001〕〔V03 s031.b0330〕〔V03 s031.b0370〕
  - 追記 — 巻の段階の検定で確認の案を取り下げる。POSSIBLE_SAME_REFERENT のまま、名の段はとても高く、旅路の段は UNRESOLVED（WW-X-0999 の条件つき）。理由は WW-X-0976 の追記と同じ。〔V03 s031.b0346〕〔V03 s032.b0385〕〔V03 s032.b0391〕
  - 追記 — 査読の後：第 3 行、同じ処分。SAME_REFERENT_CONFIRMED、名の段（WW-R-0919）。旅路の段は WW-X-0999 に依存する。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉（第十四章）。それは名の段の確認を妨げない（WW-R-0901）。旅路の段は Evidence の追記と Confidence のとおり。
- **Confidence:** 確認。名の段。査読の同定の表の第 3 行、CONFIRM（WW-R-0919）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0913。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E、I。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-0991 — シーラの言う〈同じ三角帽子〉〈同じネックレス〉と、第二巻第八章でイレイナがサヤに譲った帽子、サヤが二つ買って片方をイレイナに押しつけたネックレス

- **Units:** WW-U-0913（第十三章）、WW-U-0914（第十四章）、WW-U-0609（第二巻第八章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** シーラの言う〈同じ三角帽子〉〈同じネックレス〉と、第二巻第八章でイレイナがサヤに譲った帽子、サヤが二つ買って片方をイレイナに押しつけたネックレス。POSSIBLE_SAME_REFERENT（品の同一）、高い。WW-SUB-002 の縁に依存。〔V03 s031.b0400–0402〕〔V02 s022.b0463–0466〕〔V02 s022.b0483〕
  - 追記 — 第十四章の回し読みの〈ネックレス貰って喜んでたくせに〉（話し手は特定されない）。〔V03 s032.b0523〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 高い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0913。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0992 — シーラと、第二巻でサヤが〈灰に近い感じの言葉〉を選んでもらった〈先生〉

- **Units:** WW-U-0913（第十三章）、WW-U-0301（第一巻第一章）、WW-U-0609（第二巻第八章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** シーラと、第二巻でサヤが〈灰に近い感じの言葉〉を選んでもらった〈先生〉。POSSIBLE_SAME_REFERENT、中。競合：第一巻第一章では語り手が数日サヤの〈先生〉になった。見習いの間の先生と正式な魔女の後の師匠が同じかは書かれない。〔V03 s031.b0384〕〔V02 s022.b0154〕〔V01 s009.b0387〕 追記 — WW-CP-01（2026-12-23、WW-R-9029）：妹を帰らせたのはシーラである〔V05 s029.b0438〕。中のまま。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0913。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0993 — 〈星屑〉と〈夜闇〉の交差：フランは〈星屑の魔女〉で髪は〈夜闇のように〉黒い、シーラは〈夜闇の魔女〉で髪は〈星屑のように〉光る金

- **Units:** WW-U-0905（第五章）、WW-U-0912（第十二章）、WW-U-0913（第十三章）、WW-U-0309（第一巻第九章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 〈星屑〉と〈夜闇〉の交差：フランは〈星屑の魔女〉で髪は〈夜闇のように〉黒い、シーラは〈夜闇の魔女〉で髪は〈星屑のように〉光る金。FORMAL_RHYME、中。同じ人の証拠ではない。師弟の鏡像の配列の読みは第十二章の連鎖に依存するので縁の根拠にしない。〔V03 s029.b0016〕〔V03 s029.b0037〕〔V03 s028.b0072〕〔V03 s017.b0006〕〔V01 s019.b0039〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0905。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0913。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0994 — 胸の冗談：第二巻第八章、第十二章、第十三章で他者がイレイナの胸を揶揄する

- **Units:** WW-U-0912（第十二章）、WW-U-0913（第十三章）、WW-U-0609（第二巻第八章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 胸の冗談：第二巻第八章、第十二章、第十三章で他者がイレイナの胸を揶揄する。FORMAL_RHYME、中。単位ごとに語り手の主体番号が違うので性向の証拠にしない。〔V02 s022.b0031〕〔V03 s028.b0234〕〔V03 s031.b0157〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0913。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0995 — 他者の苦痛を〈愉しい〉と言う加害者：第十一章のセレナと第十三章の人形店の店主

- **Units:** WW-U-0911（第十一章）、WW-U-0913（第十三章）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** 他者の苦痛を〈愉しい〉と言う加害者：第十一章のセレナと第十三章の人形店の店主。THEMATIC_ANALOGY、中、同じ漢字の LEXICAL の一致つき。差：被害の重さ（殺人と断髪）、語り手の応答（恐怖と怒り）。〔V03 s025.b0489〕〔V03 s031.b0313〕
- **Meaningful variation:** 差：被害の重さ（殺人と断髪）、語り手の応答（恐怖と怒り）。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中、同じ漢字の LEXICAL の一致つき。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0911。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0913。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0996 — イレイナの知らない区間で、イレイナを思う他者の行為が語られる（第七章の手紙、第十二章の第三の区間、第十三章の最後の区間）

- **Units:** WW-U-0907（第七章）、WW-U-0912（第十二章）、WW-U-0913（第十三章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** イレイナの知らない区間で、イレイナを思う他者の行為が語られる（第七章の手紙、第十二章の第三の区間、第十三章の最後の区間）。FORMAL_RHYME、中。〔V03 s019.b0170–0184〕〔V03 s028.b0129–0194〕〔V03 s031.b0378–0410〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0907。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0913。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-0997 — WW-SUB-227 と WW-SUB-001

- **Units:** WW-U-0914（第十四章）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-227 と WW-SUB-001 の縁。POSSIBLE_SAME_REFERENT。名の段はとても高いが、この単位自身が、名と外見と既刊の出来事の共有が多くのイレイナに共通することを示すので、確認の案は出さない。章をまたぐ同一には経験の連続を要する。〔V03 s032.b0069–0070〕〔V03 s032.b0531–0533〕
  - 追記 — 査読の後：第 4 行、名の段は CONFIRM。SAME_REFERENT_CONFIRMED、名の段（WW-R-0920）。第十四章が退けるのは名による旅路の段の十分性で、名の段ではない。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉（第十四章）。それは名の段の確認を妨げない（WW-R-0901）。旅路の段は Evidence の追記と Confidence のとおり。
- **Confidence:** 確認。名の段。査読の同定の表の第 4 行、CONFIRM（WW-R-0920）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E、I。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-0998 — WW-SUB-228（短髪の私）と WW-SUB-201（第十一章の語り手）

- **Units:** WW-U-0911（第十一章）、WW-U-0914（第十四章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-228（短髪の私）と WW-SUB-201（第十一章の語り手）の縁。POSSIBLE_SAME_REFERENT、高い。根拠は、ロストルフで十年遡り誰も救われなかったという本人だけの出来事の記憶と、第十一章の結びとほぼ同じ言い回し。対抗：十年を遡った〈私〉がほかにもいた。WW-OE-1002 が未決のまま成り立つ。〔V03 s032.b0402〕〔V03 s032.b0476〕〔V03 s027.b0049〕〔V03 s025.b0211〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 十年を遡った〈私〉がほかにもいた。
- **Confidence:** 高い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0911。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-0999 — WW-SUB-227 と WW-SUB-219（第十三章の語り手）

- **Units:** WW-U-0913（第十三章）、WW-U-0914（第十四章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-227 と WW-SUB-219（第十三章の語り手）の縁。POSSIBLE_SAME_REFERENT、高い。根拠は、髪を切られ翌日に犯人を捕まえたという記憶と、髪を戻したこと（短髪の私は戻さず、ほかの私は切られていない）。WW-OE-1002 が未決のまま成り立つ。〔V03 s032.b0385〕〔V03 s032.b0389〕〔V03 s032.b0391〕〔V03 s031.b0346〕 追記 — WW-CP-01（2026-12-23、WW-R-9026）：WW-X-1541 と 9002 を見る。高いのまま。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 高い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0913。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-1000 — WW-SUB-201（第十一章の語り手）と WW-SUB-219（第十三章の語り手）、WW-SUB-227

- **Units:** WW-U-0911（第十一章）、WW-U-0914（第十四章）。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** WW-SUB-201（第十一章の語り手）と WW-SUB-219（第十三章の語り手）、WW-SUB-227。UNRESOLVED。読者が同じ人と見がちな縁を本文が支えない：第十四章の語り手の記憶（二丁目のエステル、観光だけ）は第十一章の語り（二丁目殺人鬼、遡り）と両立しない。欠けている証拠：他の〈私〉が本物か偶像か（WW-OE-1002）、各章がどの〈私〉の日記か。〔V03 s032.b0398〕〔V03 s032.b0519〕〔V03 s025.b0033〕〔V03 s027.b0049〕
  - 追記 — 査読の後：第 7 行、UNRESOLVED のまま、強さは低い。第十四章の証言は、第十一章と第十三章を一人の経験とする読みを支えないが、ありえないとまでは言えない。夢の外の〈私〉の数は本文が閉じない〔V03 s032.b0190〕（R-07）。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 低い。 後の扱い：追記 — 査読の後：第 7 行、UNRESOLVED のまま、強さは低い。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0911。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 本文が支えない結びつきの記録。結びつきの証拠に使わない。

### WW-X-1001 — 第十四章の語り手が思い出す〈国民すべてが夢の中に落ち〉一人の少女だけが残された国と、第二章の出来事

- **Units:** WW-U-0902（第二章）、WW-U-0914（第十四章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 第十四章の語り手が思い出す〈国民すべてが夢の中に落ち〉一人の少女だけが残された国と、第二章の出来事。SAME_EVENT_RETOLD の案（査読待ち）。〔V03 s032.b0594–0598〕〔V03 s012.b0079–0091〕〔V03 s012.b0123〕
  - 追記 — 査読の後：第 31 行、KEEP_POSSIBLE、中。型の一致は OBSERVATION、高い。第二章の同じ一回の出来事であることは POSSIBLE、中で、WW-X-1002 に従う。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 中。 後の扱い：追記 — 査読の後：第 31 行、KEEP_POSSIBLE、中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0902。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-1002 — WW-SUB-227 と WW-SUB-144（第二章の語り手）

- **Units:** WW-U-0902（第二章）、WW-U-0914（第十四章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-227 と WW-SUB-144（第二章の語り手）の縁。POSSIBLE_SAME_REFERENT、中。根拠は出来事の記憶。対抗：全員が同じ国で同じ人に出会うので、他の〈私〉もその国を訪れた可能性。〔V03 s032.b0594–0596〕〔V03 s032.b0531〕〔V03 s012.b0007–0014〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 全員が同じ国で同じ人に出会うので、他の〈私〉もその国を訪れた可能性。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0902。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-1003 — WW-SUB-229（小悪魔な私）と WW-SUB-147（第二章の夢の悪魔）

- **Units:** WW-U-0902（第二章）、WW-U-0914（第十四章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-229（小悪魔な私）と WW-SUB-147（第二章の夢の悪魔）の縁。POSSIBLE_SAME_REFERENT、中から高い。根拠：訪れた者の姿、ねじれた角とコウモリの羽、三日、命を奪う、帰る者に一つの土産（第二章の魔法、第十四章の本）。対抗：同じ種類の別の悪魔（本文は〈とある悪魔〉と言うだけ）。〔V03 s032.b0128–0129〕〔V03 s032.b0596〕〔V03 s032.b0616〕〔V03 s032.b0649〕〔V03 s012.b0079〕〔V03 s012.b0085〕〔V03 s012.b0102–0109〕
  - 追記 — 査読の後：第 31 行、KEEP_POSSIBLE、中から高のまま。WW-LW-0936（規則の形の同一）は CONFIRM。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ種類の別の悪魔（本文は〈とある悪魔〉と言うだけ）。
- **Confidence:** 中から高い。 後の扱い：追記 — 査読の後：第 31 行、KEEP_POSSIBLE、中から高のまま。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0902。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-1004 — 作中の本の系譜：〈ニケの冒険譚〉（第十二章、第一巻）、第二巻の〈フランの冒険譚〉、第十四章の〈魔女の旅々〉（書名と同じ字）

- **Units:** WW-U-0912（第十二章）、WW-U-0914（第十四章）、WW-U-0611（第二巻第十章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 作中の本の系譜：〈ニケの冒険譚〉（第十二章、第一巻）、第二巻の〈フランの冒険譚〉、第十四章の〈魔女の旅々〉（書名と同じ字）。FORMAL_RHYME、中。書名の一致は同一の証拠ではない。〔V03 s032.b0533–0542〕〔V03 s028.b0207〕〔V02 s025.b0065–0066〕〔V03 s037.b0002〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-1005 — 〈ありがとう〉〈どういたしまして〉の組：第十一章のエステルと語り手、第十四章の短髪の私と語り手（〈イレイナさん〉）

- **Units:** WW-U-0911（第十一章）、WW-U-0914（第十四章）。
- **Relation type:** FORMAL_RHYME
- **Evidence of identity or analogy:** 〈ありがとう〉〈どういたしまして〉の組：第十一章のエステルと語り手、第十四章の短髪の私と語り手（〈イレイナさん〉）。FORMAL_RHYME、低いから中。〔V03 s025.b0238〕〔V03 s025.b0241〕〔V03 s032.b0567–0569〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 低いから中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0911。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-1006 — 恋する乙女の私の〈サヤさん〉四回と、第十二章のサヤの〈イレイナさん〉の連呼

- **Units:** WW-U-0912（第十二章）、WW-U-0914（第十四章）。
- **Relation type:** SITUATION_VARIATION
- **Evidence of identity or analogy:** 恋する乙女の私の〈サヤさん〉四回と、第十二章のサヤの〈イレイナさん〉の連呼。SITUATION_VARIATION、中。語り手本人の感情の証拠ではない。〔V03 s032.b0226–0227〕〔V03 s028.b0159〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ指示物か同じ出来事とする束ね方。この辺の種類はそれを採らない。
- **Confidence:** 中。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0912。[V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比として記すだけで、同一や規則の証拠にしない。

### WW-X-1007 — 第十四章の既刊への言及の束（滅んだ国の王女の王宮とミラロゼ、黒髪の少女に魔法を教えた国、物価を上げる国の占い師、正直者の国とサヤの再会、死者の楽園とグールの私）

- **Units:** WW-U-0914（第十四章）、WW-U-0304（第一巻第四章）、WW-U-0312（第一巻第十二章）、WW-U-0609（第二巻第八章）、WW-U-0613（第二巻第十二章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 第十四章の既刊への言及の束（滅んだ国の王女の王宮とミラロゼ、黒髪の少女に魔法を教えた国、物価を上げる国の占い師、正直者の国とサヤの再会、死者の楽園とグールの私）。SAME_EVENT_RETOLD の案（査読待ち）。回し読みの台詞の話し手は特定されない。〔V03 s032.b0048〕〔V03 s032.b0172〕〔V03 s032.b0371〕〔V03 s032.b0523〕〔V03 s032.b0531〕〔V01 s026.b0064〕〔V01 s014.b0071〕〔V02 s022.b0006〕〔V02 s027.b0040〕
  - 追記 — 査読の後：第 32 行、記憶の持ち主ごとに分ける。型の一致は OBSERVATION、高い。同じ一回の出来事であることは、主人公の私自身の記憶（王宮、魔法を教えた国）が POSSIBLE、中から高、話し手の特定されない回し読みの台詞が POSSIBLE、中。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 主人公の記憶は中から高、回し読みの台詞は中。 後の扱い：追記 — 査読の後：第 32 行、記憶の持ち主ごとに分ける。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-1008 — WW-SUB-228（第十四章の短髪の私）と WW-SUB-001 の縁、名の段

- **Units:** WW-U-0914（第十四章）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-228（第十四章の短髪の私）と WW-SUB-001 の縁、名の段。POSSIBLE_SAME_REFERENT、とても高い。主人公の私が別れ際に「どういたしまして。イレイナさん」〔V03 s032.b0569〕と名で呼び返す相手で、短髪の私も主人公の私を名で呼ぶ〔V03 s032.b0567〕。名の段の確認の案を閉じの確認に回す（査読 R-02、同定の表の第 4 行）。旅路の段は WW-X-0998 で第十一章の語り手と結ぶ。
  - 追記 — 閉じの確認：CONFIRM（名の段）。SAME_REFERENT_CONFIRMED、名の段（WW-R-0923）。単位の中で魔女名は付かないので、名だけによる（WW-R-0901 の改めた定式）。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉（第十四章）。それは名の段の確認を妨げない（WW-R-0901）。旅路の段は Evidence の追記と Confidence のとおり。
- **Confidence:** 確認。名の段。閉じの確認で CONFIRM（WW-R-0923）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0914。[V03 精読](readings/WW_MAIN_V03_READING.md) E、I。[V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

Rows WW-X-1201 to WW-X-1226 relate units of WW-MAIN-V04, some to units of V01 and V03. Chapter numbers are V04 chapters unless 第一巻 or 第三巻 is written. Every V04 edge marked `SAME_REFERENT_CONFIRMED` has the reviewer's disposition and a `WW-R` row (WW-R-1206 to 1218), recorded in section 6 of the [transaction record](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md) and in the [evidence register](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER.md). Under WW-R-0901, `WW-SUB-001` is the referent at the name tier: the nine confirmed name-tier edges of V04 (WW-X-1201, 1203, 1207, 1210, 1214, 1216, 1219, 1220, 1223) settle that the narrator of that chapter bears the name イレイナ, and the witch name where the unit gives it. The four confirmed journey-tier edges (WW-X-1202, 1215, 1217, 1224) settle that the narrators of chapters 1 and 6 to 10 are one traveller within V04; they settle nothing about the journey tier of earlier volumes. The narrators of V04 keep their own `WW-SUB` identifiers. WW-X-1218 records a name given to the wrong person through a record inside chapter 7; the reading types it NOT_SAME_REFERENT, a type that the closed vocabulary lacks (WW-GR-0004 deferred `DISTINCT_REFERENT`), so it stands here as `UNRESOLVED` in the sense of a link a reader may want to make and the text does not support. WW-X-1209 is a match of one stated dislike, typed `LEXICAL_SIMILARITY`; it is not evidence of identity. WW-X-1226 adds a counterinstance to the pattern of WW-X-0977, whose block is not edited (WW-R-1202). The V04 records were built from the principal's one-line rows, their later additions and their locators; for most edges the fields for variation, counterinstances and competing grouping are not filled here, the argument is in the route, and the gap is an evidence debt of the reading (V04 精読 K).

### WW-X-1201 — WW-SUB-234 と WW-SUB-001 の縁

- **Units:** WW-U-1201（WW-SUB-234）と、名の段の指示対象 WW-SUB-001。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-234 と WW-SUB-001 の縁。名の段。候補の段では POSSIBLE_SAME_REFERENT、とても高い。旅路の段の意味は持たない（WW-R-0901）。 〔V04 s011.b0053〕
  - 追記 — 査読の後：査読の処置：第 2 行 CONFIRM（名の段）。SAME_REFERENT_CONFIRMED（名の段、WW-R-1206）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉。それは名の段の確認を妨げない（WW-R-0901）。旅路の段はこの縁では決めない。
- **Confidence:** 確認。名の段（WW-R-1206）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1201。[V04 精読](readings/WW_MAIN_V04_READING.md) E、I。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-1202 — WW-SUB-234 と第七章〜第十章の語り手の縁

- **Units:** WW-U-1201（WW-SUB-234）と、WW-U-1207〜WW-U-1210（WW-SUB-265、272、277、282）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-234 と第七章〜第十章の語り手の縁。旅路の段。候補の段では POSSIBLE_SAME_REFERENT、高い。支えは同じ同行者、同じ呪い、同じ故郷への旅と、第十章の想起。もう一方の端の番号は WW-U-1207 以下で与え、ここに追記する。追記：第七章の語り手は WW-SUB-265、第八章は WW-SUB-272、第九章は WW-SUB-277、第十章は WW-SUB-282。 〔V04 s011.b0046–0053〕〔V04 s021.b0379–0389〕〔V04 s030.b0399–0403〕
  - 追記 — 査読の後：査読の処置：第 12 行 CONFIRM（候補より強い判断、査読 R-13）。SAME_REFERENT_CONFIRMED（旅路の段、WW-R-1218）。第一章と第八章、第九章の前後は確定しない（WW-T-1201）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** 第一章は別の二人の場面だという読み、第一章の場面が第七章より前だという読み、第十章より後だという読み。査読と主任は三つとも退けた（WW-R-1218 の Competing interpretation disposition）。
- **Confidence:** 確認。旅路の段（WW-R-1218）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1201。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1207。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1210。[V04 精読](readings/WW_MAIN_V04_READING.md) E、I。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この縁が結ぶ章の語り手が、第四巻の中で同じ一人の旅人であることだけ。既刊の語り手との旅路の段、性向の一般化には使わない。

### WW-X-1203 — WW-SUB-236 と WW-SUB-001 の縁

- **Units:** WW-U-1202（WW-SUB-236）と、名の段の指示対象 WW-SUB-001。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-236 と WW-SUB-001 の縁。名の段。候補の段では POSSIBLE_SAME_REFERENT、とても高い。旅路の段の意味は持たない。 〔V04 s012.b0190〕
  - 追記 — 査読の後：査読の処置：第 3 行 CONFIRM（名の段）。SAME_REFERENT_CONFIRMED（名の段、WW-R-1207）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉。それは名の段の確認を妨げない（WW-R-0901）。旅路の段はこの縁では決めない。
- **Confidence:** 確認。名の段（WW-R-1207）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1202。[V04 精読](readings/WW_MAIN_V04_READING.md) E、I。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-1204 — 一年後の国（屋根が連なり、魔法使いだけが許される）と第一巻第一章の国

- **Units:** WW-U-1202（第二章の一年後の区間）と、WW-U-0301（第一巻第一章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 一年後の国（屋根が連なり、魔法使いだけが許される）と第一巻第一章の国。POSSIBLE_SAME_REFERENT、中から高（E 節で第一巻の行を開き直して確かめた）。 〔V04 s014.b0195–0196〕〔V01 s009.b0022〕〔V01 s009.b0028〕
  - 追記 — 査読の後：査読の処置：第 14 行 KEEP_POSSIBLE（中から高）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 中から高（査読の第 14 行、KEEP_POSSIBLE）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1202。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-1205 — サヤの話す〈イレイナさん〉と WW-SUB-236 の縁

- **Units:** WW-U-1202（サヤの話の中の〈イレイナさん〉と WW-SUB-236）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** サヤの話す〈イレイナさん〉と WW-SUB-236 の縁。POSSIBLE_SAME_REFERENT、中。支えはユーリィの印象とサヤの仕草。 〔V04 s014.b0195–0197〕〔V04 s014.b0203〕〔V04 s014.b0213〕
  - 追記 — 査読の後：査読の処置：第 15 行 KEEP_POSSIBLE（中）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 中（第 15 行、KEEP_POSSIBLE）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1202。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-1206 — WW-SUB-241 と既刊の灰色の髪の魔女たちの縁

- **Units:** WW-U-1202（WW-SUB-241）と、既刊の灰色の髪の魔女たち（結ばない）。
- **Relation type:** UNRESOLVED
- **Evidence of identity or analogy:** WW-SUB-241 と既刊の灰色の髪の魔女たちの縁。UNRESOLVED。根拠は外見だけ（E 節）。 〔V04 s014.b0159–0163〕
  - 追記 — 査読の後：査読の処置：第 16 行 KEEP_POSSIBLE（低。状態は UNRESOLVED のまま）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 低（第 16 行、KEEP_POSSIBLE。状態は UNRESOLVED のまま）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1202。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 結びつけない。手がかりの記録だけ。

### WW-X-1207 — WW-SUB-242 と WW-SUB-001 の縁

- **Units:** WW-U-1203（WW-SUB-242）と、名の段の指示対象 WW-SUB-001。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-242 と WW-SUB-001 の縁。名の段。候補の段では POSSIBLE_SAME_REFERENT、とても高い。旅路の段の意味は持たない。 〔V04 s015.b0023〕〔V04 s015.b0029〕
  - 追記 — 査読の後：査読の処置：第 4 行 CONFIRM（名の段）。SAME_REFERENT_CONFIRMED（名の段、WW-R-1208）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉。それは名の段の確認を妨げない（WW-R-0901）。旅路の段はこの縁では決めない。
- **Confidence:** 確認。名の段（WW-R-1208）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1203。[V04 精読](readings/WW_MAIN_V04_READING.md) E、I。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-1208 — 第三章の教える日々と、第一巻第一章でサヤを教えた滞在の縁

- **Units:** WW-U-1203 と、WW-U-0301（第一巻第一章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 第三章の教える日々と、第一巻第一章でサヤを教えた滞在の縁。POSSIBLE_SAME_REFERENT、中から高。反対の材料は第一巻の昼の一人行動（E 節で確かめた）。 〔V04 s015.b0003〕〔V04 s015.b0013〕〔V01 s009.b0297〕〔V01 s009.b0304〕〔V01 s009.b0384〕
  - 追記 — 査読の後：査読の処置：第 14 行 KEEP_POSSIBLE（中から高）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 中から高（第 14 行、KEEP_POSSIBLE）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1203。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-1209 — 第三章の語り手のきのこ嫌いと、第七章の語り手の答え〈きのこ類全般〉の一致

- **Units:** WW-U-1203（WW-SUB-242）と、WW-U-1207（WW-SUB-265）。
- **Relation type:** LEXICAL_SIMILARITY（行の記録の状態は〈性質の一致〉。閉じた語彙にその型がないので、同じ語〈きのこ〉による答えの一致として置く。同一の証拠ではない）
- **Evidence of identity or analogy:** 第三章の語り手のきのこ嫌いと、第七章の語り手の答え〈きのこ類全般〉の一致。性質の一致で、旅路の段の証拠ではない 〔V04 s015.b0031〕〔V04 s021.b0306〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 一致そのものは確か。同一の証拠としての重みはない。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1203。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1207。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 二つの答えの一致の記録だけ。同一の証拠にしない。

### WW-X-1210 — WW-SUB-244 と WW-SUB-001 の縁

- **Units:** WW-U-1204（WW-SUB-244）と、名の段の指示対象 WW-SUB-001。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-244 と WW-SUB-001 の縁。名の段。候補の段では POSSIBLE_SAME_REFERENT、とても高い。旅路の段の意味は持たない。 〔V04 s016.b0094–0097〕
  - 追記 — 査読の後：査読の処置：第 5 行 CONFIRM（名の段）。SAME_REFERENT_CONFIRMED（名の段、WW-R-1209）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉。それは名の段の確認を妨げない（WW-R-0901）。旅路の段はこの縁では決めない。
- **Confidence:** 確認。名の段（WW-R-1209）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1204。[V04 精読](readings/WW_MAIN_V04_READING.md) E、I。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-1211 — WW-SUB-244 と第八章の語り手の縁

- **Units:** WW-U-1204（WW-SUB-244）と、WW-U-1208（WW-SUB-272）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-244 と第八章の語り手の縁。旅路の段。第八章の語り手が〈いつか森の中で見つけた宿屋〉の部屋を自分の記憶として語る。POSSIBLE_SAME_REFERENT、中から高。もう一方の端の番号は WW-U-1208 で与え、ここに追記する。追記：もう一方の端は WW-SUB-272。統合でも中から高を保つ。 〔V04 s016.b0069–0072〕〔V04 s016.b0085〕〔V04 s024.b0114〕
  - 追記 — 査読の後：査読の処置：第 13 行 KEEP_POSSIBLE（中から高）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 中から高（第 13 行、KEEP_POSSIBLE）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1204。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1208。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-1212 — WW-SUB-253 と WW-SUB-001 の縁

- **Units:** WW-U-1205（WW-SUB-253）と、名の段の指示対象 WW-SUB-001。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-253 と WW-SUB-001 の縁。POSSIBLE_SAME_REFERENT、中から高。名の段の確認なし（名が出ない）。根拠は身分と語り口と習慣で、対抗は別の旅の魔女。 〔V04 s017.b0011〕〔V04 s017.b0038–0039〕
  - 追記 — 査読の後：査読の処置：第 6 行 KEEP_POSSIBLE（中から高）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** 別の旅の魔女。
- **Confidence:** 中から高（第 6 行、KEEP_POSSIBLE）。 追記 — WW-CP-01（2026-12-23、WW-R-9022）：再検討は OPEN。強さは中から高のまま、習慣の一致が語り手に固有かを確かめる。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1205。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-1213 — WW-SUB-256 と WW-SUB-257 の縁

- **Units:** WW-U-1205（WW-SUB-256、WW-SUB-257）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-256 と WW-SUB-257 の縁。POSSIBLE_SAME_REFERENT、低から中 〔V04 s017.b0052〕〔V04 s017.b0076〕
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 低から中。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1205。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-1214 — WW-SUB-258 と WW-SUB-001 の縁

- **Units:** WW-U-1206（WW-SUB-258）と、名の段の指示対象 WW-SUB-001。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-258 と WW-SUB-001 の縁。名の段。候補の段では POSSIBLE_SAME_REFERENT、とても高い。旅路の段の意味は持たない。 〔V04 s018.b0105〕〔V04 s018.b0007〕
  - 追記 — 査読の後：査読の処置：第 7 行 CONFIRM（名の段）。SAME_REFERENT_CONFIRMED（名の段、WW-R-1210）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉。それは名の段の確認を妨げない（WW-R-0901）。旅路の段はこの縁では決めない。
- **Confidence:** 確認。名の段（WW-R-1210）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1206。[V04 精読](readings/WW_MAIN_V04_READING.md) E、I。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-1215 — WW-SUB-258 と第七章の語り手の縁

- **Units:** WW-U-1206（WW-SUB-258）と、WW-U-1207（WW-SUB-265）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-258 と第七章の語り手の縁。旅路の段。第七章の語り手が最近最後に訪れた国を水没街区と答え、門番が確かめる。候補の段では POSSIBLE_SAME_REFERENT、高い。もう一方の端の番号は WW-U-1207 で与え、ここに追記する。追記：もう一方の端は WW-SUB-265。 〔V04 s021.b0304–0305〕
  - 追記 — 査読の後：査読の処置：第 12 行 CONFIRM（候補より強い判断、査読 R-13）。SAME_REFERENT_CONFIRMED（旅路の段、WW-R-1215）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** 同じ名の別の魔女が同じ所を訪れたという読み。査読と主任は退けた（WW-R-1215 の Competing interpretation disposition）。
- **Confidence:** 確認。旅路の段（WW-R-1215）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1206。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1207。[V04 精読](readings/WW_MAIN_V04_READING.md) E、I。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この縁が結ぶ章の語り手が、第四巻の中で同じ一人の旅人であることだけ。既刊の語り手との旅路の段、性向の一般化には使わない。

### WW-X-1216 — WW-SUB-265 と WW-SUB-001 の縁

- **Units:** WW-U-1207（WW-SUB-265）と、名の段の指示対象 WW-SUB-001。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-265 と WW-SUB-001 の縁。名の段。候補の段では POSSIBLE_SAME_REFERENT、とても高い。旅路の段の意味は持たない。 〔V04 s021.b0354〕〔V04 s021.b0385〕
  - 追記 — 査読の後：査読の処置：第 8 行 CONFIRM（名の段）。SAME_REFERENT_CONFIRMED（名の段、WW-R-1211）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉。それは名の段の確認を妨げない（WW-R-0901）。旅路の段はこの縁では決めない。
- **Confidence:** 確認。名の段（WW-R-1211）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1207。[V04 精読](readings/WW_MAIN_V04_READING.md) E、I。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-1217 — WW-SUB-265 と第八章〜第十章の語り手の縁

- **Units:** WW-U-1207（WW-SUB-265）と、WW-U-1208（WW-SUB-272）、WW-U-1209（WW-SUB-277）、WW-U-1210（WW-SUB-282）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-265 と第八章〜第十章の語り手の縁。旅路の段。同じ同行者、同じ目的地、日数の連続（第八章の冒頭で同行して一週間）。候補の段では POSSIBLE_SAME_REFERENT、高い。もう一方の端の番号は WW-U-1208 以下で与え、ここに追記する。追記：第八章の語り手は WW-SUB-272（高い）、第九章は WW-SUB-277（高い）、第十章は WW-SUB-282（高い。第九章との直接の縁は WW-X-1224）。 〔V04 s021.b0379–0389〕〔V04 s022.b0045〕
  - 追記 — 査読の後：査読の処置：第 12 行 CONFIRM（候補より強い判断、査読 R-13）。SAME_REFERENT_CONFIRMED（旅路の段、WW-R-1216）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** 章の間で別の旅人が同行者を引き継いだという読み。査読と主任は退けた（WW-R-1216 の Competing interpretation disposition）。
- **Confidence:** 確認。旅路の段（WW-R-1216）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1207。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1208。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1209。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1210。[V04 精読](readings/WW_MAIN_V04_READING.md) E、I。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この縁が結ぶ章の語り手が、第四巻の中で同じ一人の旅人であることだけ。既刊の語り手との旅路の段、性向の一般化には使わない。

### WW-X-1218 — 第七章でアムネシア（WW-SUB-235）に付いた名と魔女名〈灰の魔女、イレイナ〉

- **Units:** WW-U-1207（WW-SUB-235 に記録の取り違えで付いた名）と、WW-SUB-001、WW-SUB-265。
- **Relation type:** UNRESOLVED（行の記録と査読の処置は NOT_SAME_REFERENT、確か。閉じた語彙に別人の型がないので、読み手が結びたくなり本文が支えない縁としてここに置く。欠けている証拠：名と魔女名の記録のほかに、アムネシアと WW-SUB-001 を結ぶものはない）
- **Evidence of identity or analogy:** 第七章でアムネシア（WW-SUB-235）に付いた名と魔女名〈灰の魔女、イレイナ〉。記録の取り違えによる誤った名指しで、WW-SUB-001 とも WW-SUB-265 とも同一ではない（NOT_SAME_REFERENT、確か）。名の段の証拠が記録を通して別人に移りうる例として、名の段の扱いの注記に残す。 〔V04 s021.b0171〕〔V04 s021.b0206〕〔V04 s021.b0229–0230〕〔V04 s021.b0365〕〔V04 s021.b0397〕
  - 追記 — 査読の後：査読の処置：第 17 行 CONFIRM（NOT_SAME_REFERENT）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** なし。名と魔女名は記録の取り違えで付いたと本文が示す。
- **Confidence:** 別人であることは確か（第 17 行、CONFIRM）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1207。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 誤った名指しの記録だけ。名の段の証拠が記録を通して別人に移りうる例として、名の段の扱いの注記に使う。同一の証拠にしない。

### WW-X-1219 — WW-SUB-272 と WW-SUB-001 の縁

- **Units:** WW-U-1208（WW-SUB-272）と、名の段の指示対象 WW-SUB-001。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-272 と WW-SUB-001 の縁。名の段。候補の段では POSSIBLE_SAME_REFERENT、とても高い。旅路の段の意味は持たない。 〔V04 s022.b0040〕〔V04 s024.b0051〕
  - 追記 — 査読の後：査読の処置：第 9 行 CONFIRM（名の段）。SAME_REFERENT_CONFIRMED（名の段、WW-R-1212）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉。それは名の段の確認を妨げない（WW-R-0901）。旅路の段はこの縁では決めない。
- **Confidence:** 確認。名の段（WW-R-1212）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1208。[V04 精読](readings/WW_MAIN_V04_READING.md) E、I。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-1220 — WW-SUB-277 と WW-SUB-001 の縁

- **Units:** WW-U-1209（WW-SUB-277）と、名の段の指示対象 WW-SUB-001。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-277 と WW-SUB-001 の縁。名の段。候補の段では POSSIBLE_SAME_REFERENT、とても高い（呼びかけによる）。旅路の段の意味は持たない。 〔V04 s025.b0213〕〔V04 s025.b0255〕
  - 追記 — 査読の後：査読の処置：第 10 行 CONFIRM（名の段）。SAME_REFERENT_CONFIRMED（名の段、WW-R-1213）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉。それは名の段の確認を妨げない（WW-R-0901）。旅路の段はこの縁では決めない。
- **Confidence:** 確認。名の段（WW-R-1213）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1209。[V04 精読](readings/WW_MAIN_V04_READING.md) E、I。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-1221 — WW-SUB-278 と第三巻第九章の語り手のほうき（〈わたくし〉、桃色の髪、持ち主にそっくり）の縁

- **Units:** WW-U-1209、WW-U-1210（WW-SUB-278）と、WW-U-0909（第三巻第九章のほうき）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** WW-SUB-278 と第三巻第九章の語り手のほうき（〈わたくし〉、桃色の髪、持ち主にそっくり）の縁。POSSIBLE_SAME_REFERENT、中（持ち主の旅路の段に依る）。S-RECUR 総合の訂正に拠る。第三巻の行は E 節で開き直して確かめた。追記：第十章でも WW-SUB-278 を使う（語り手が〈私と同じ旅路を辿ってきた私のほうき〉と呼ぶ〔V04 s030.b0101〕）。 〔V04 s025.b0262–0265〕〔V03 s021.b0038〕〔V03 s021.b0047〕
  - 追記 — 査読の後：査読の処置：第 18 行 KEEP_POSSIBLE（中）
  - 追記 — WW-TX-0006（2026-12-23）：第六巻第四章に、人の姿のほうきが三たび出る〔V06 s020.b0030〕〔V06 s020.b0040〕。呼び方の表記は第四巻と同じで、病む持ち主を見守る。目覚めた語り手は、どうしようもなくなった時にはいつも助けを求めてしまうと言う〔V06 s022.b0203〕。前にも呼んだことを含む言い方だが、いつかは言わない。縁は WW-X-1811（中）である。WW-X-1221 の強さは動かない。
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。 追記 — WW-TX-0006（2026-12-23。欄を立てていないという部分に代わる）：呼び方の表記が違う。第三巻は〈イレイナさま〉〔V03 s021.b0047〕、第四巻は〈イレイナ様〉〔V04 s025.b0255〕である。第三巻のほうきは、持ち主を助け出すために一夜だけ人の姿になり、持ち主を騙す。第四巻のほうきは、持ち主の連れを守り、第十章では元の姿のまま話す。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。 追記 — WW-TX-0006（2026-12-23。欄を立てていないという部分に代わる）：同じ持ち主の同じ魔法なら、別の機会や別のほうきでも、似た姿と話し方になりうる。第四巻の本文は、前に人の姿になったことに触れない。ただし、こんな時にしか呼び出されないと言い、前にも呼ばれたことは含ませる〔V04 s030.b0095〕。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。 追記 — WW-TX-0006（2026-12-23。欄を立てていないという部分に代わる）：旅路の違う別の〈私〉の、別のほうきである〔V03 s032.b0518–0519〕。
- **Confidence:** 中（第 18 行、KEEP_POSSIBLE）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1209。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1210。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-1222 — 物を人の姿に変える魔法と、第三巻第七章の同じ魔法の縁

- **Units:** WW-U-1209 と、WW-U-0907（第三巻第七章）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 物を人の姿に変える魔法と、第三巻第七章の同じ魔法の縁。この章の本文は既知の能力として述べる。POSSIBLE_SAME_REFERENT（同じ能力）、中から高。S-RECUR 総合の訂正に拠る。第三巻の行は E 節で開き直して確かめた。 〔V04 s025.b0265〕〔V03 s019.b0097〕〔V03 s019.b0115〕〔V03 s019.b0120–0121〕
  - 追記 — 査読の後：査読の処置：第 18 行 KEEP_POSSIBLE（中から高）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 中から高（第 18 行、KEEP_POSSIBLE）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1209。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-1223 — WW-SUB-282 と WW-SUB-001 の縁

- **Units:** WW-U-1210（WW-SUB-282）と、名の段の指示対象 WW-SUB-001。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-282 と WW-SUB-001 の縁。名の段。候補の段では POSSIBLE_SAME_REFERENT、とても高い（自己の名乗り）。年齢と魔女になった時期が第三巻第十一章と矛盾しないことは、E 節で第三巻の行を開いて確かめた（矛盾がないことを示すだけで、同一性を足さない）。旅路の段の意味は持たない。 〔V04 s028.b0087〕〔V04 s028.b0091–0093〕〔V03 s025.b0111〕〔V03 s025.b0113〕
  - 追記 — 査読の後：査読の処置：第 11 行 CONFIRM（名の段）。SAME_REFERENT_CONFIRMED（名の段、WW-R-1214）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** 同じ名の別の〈私〉。それは名の段の確認を妨げない（WW-R-0901）。旅路の段はこの縁では決めない。
- **Confidence:** 確認。名の段（WW-R-1214）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1210。[V04 精読](readings/WW_MAIN_V04_READING.md) E、I。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 名の段の同一だけ（名イレイナを持つ者。WW-R-0901）。旅路の連続、解釈、性向の一般化には使わない。

### WW-X-1224 — WW-SUB-277 と WW-SUB-282 の縁

- **Units:** WW-U-1209（WW-SUB-277）と、WW-U-1210（WW-SUB-282）。
- **Relation type:** SAME_REFERENT_CONFIRMED
- **Evidence of identity or analogy:** WW-SUB-277 と WW-SUB-282 の縁。旅路の段。語り手自身の凍結への言及、凍った街の出来事を知るほうき、その氷を真似た氷。候補の段では POSSIBLE_SAME_REFERENT、高い。 〔V04 s030.b0101–0104〕〔V04 s030.b0388〕〔V04 s030.b0460〕〔V04 s025.b0246–0247〕
  - 追記 — 査読の後：査読の処置：第 12 行 CONFIRM（候補より強い判断、査読 R-13）。SAME_REFERENT_CONFIRMED（旅路の段、WW-R-1217）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** 同じ街で凍った別の旅人が第十章の語り手だという読み。査読と主任は退けた（WW-R-1217 の Competing interpretation disposition）。
- **Confidence:** 確認。旅路の段（WW-R-1217）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1209。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1210。[V04 精読](readings/WW_MAIN_V04_READING.md) E、I。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** この縁が結ぶ章の語り手が、第四巻の中で同じ一人の旅人であることだけ。既刊の語り手との旅路の段、性向の一般化には使わない。

### WW-X-1225 — 直訴状の差出人（WW-SUB-292）と WW-SUB-279 の同一性

- **Units:** WW-U-1210（WW-SUB-292）と、WW-U-1209（WW-SUB-279）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 直訴状の差出人（WW-SUB-292）と WW-SUB-279 の同一性。名、近くの国、エストの有害物質の件の一致。POSSIBLE_SAME_REFERENT、高い。対抗は同名の別人（本文が同一性を主題化しない）。直訴状と第九章の手紙の前後は決まらない。査読（第 19 行、R-14）を受けて根拠の欄に二つを足した。時の順序は矛盾しない（ルーデラの手紙は疫病が手紙を書く一年前に起きたと言い〔V04 s025.b0350〕、アムネシアの状態は一年ほど前からとされる〔V04 s022.b0042〕。期間はどれもおおよそなので支えは弱い）。思い出話は差出人の名を〈ルーデラだか何だか〉とうろ覚えの形で語る〔V04 s030.b0215〕ので、名の一致は確かでなく、似た名の別の差出人という対抗も残る。 〔V04 s030.b0214–0216〕〔V04 s025.b0344〕〔V04 s025.b0383–0384〕〔V04 s025.b0350〕〔V04 s022.b0042〕
  - 追記 — 査読の後：査読の処置は KEEP_POSSIBLE（高い）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** 似た名の別の差出人（同名の別人）。本文は同一を主題にしない。
- **Confidence:** 高い（第 19 行、KEEP_POSSIBLE）。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1210。[V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1209。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** これに頼る主張には条件として添える。確認として使わない。

### WW-X-1226 — エリミアの魔女の血と若さの研究と、受理済みの WW-X-0977（魔力のための自己の犠牲）

- **Units:** WW-U-1210 と、WW-X-0977 の単位（WW-U-0911、WW-U-0312、WW-U-0609）。
- **Relation type:** THEMATIC_ANALOGY
- **Evidence of identity or analogy:** エリミアの魔女の血と若さの研究と、受理済みの WW-X-0977（魔力のための自己の犠牲）。THEMATIC_ANALOGY、系列への反例（他人を殺して奪う）。E 節。 〔V04 s030.b0267〕〔V04 s030.b0502〕
  - 追記 — 査読の後：査読の処置：第 24 行 CONFIRM（THEMATIC_ANALOGY、反例として）
- **Meaningful variation:** この行の記録には差の欄を立てていない。論証は Route の節にある。
- **Counterinstances:** この行の記録には反例の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Competing grouping:** この行の記録には対抗の欄を立てていない。論証は Route の節にある。
- **Confidence:** 類比として確か（第 24 行、CONFIRM）。系列への反例。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1210。[V04 精読](readings/WW_MAIN_V04_READING.md) E。[V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) L。
- **Allowed scope of generalization:** 類比と系列への反例だけ。同一の証拠にせず、系列の一般化を広げない。

*Division into parts, 2026-12-23 (WW-TX-0005).* With the V05 edges this file would have passed 768 KiB, so the register is divided as WW-GR-0004 (4) of the [boundary register](READING_BOUNDARY_AND_SYNTHESIS_REGISTER.md#gate-decisions) requires. Nothing already recorded was moved: the full blocks WW-X-0301 to WW-X-1226 stay above. The full blocks from WW-X-1501 on are in [part 2 of this atlas](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md), which carries `part_of` and the authority of the whole. The table below is the index of part 2; it carries identifiers, units, a label and the relation type, and the blocks govern.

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
| WW-X-1818 | WW-U-1808 | 第八章の語り手（WW-SUB-384）と WW-SUB-001、名の段 | POSSIBLE_SAME_REFERENT |
| WW-X-1819 | WW-U-1808 | 第八章の語り手（WW-SUB-384）と既刊の語り手、旅路の段 | UNRESOLVED |
| WW-X-1820 | WW-U-1806、WW-U-1808 | 第六章の薬瓶（WW-SUB-378）と、第八章の薬瓶（WW-SUB-390） | POSSIBLE_SAME_REFERENT |
| WW-X-1821 | WW-U-1806、WW-U-1808 | 第六章の語り手（WW-SUB-373）と第八章の語り手（WW-SUB-384）、旅路の段 | POSSIBLE_SAME_REFERENT |
| WW-X-1822 | WW-U-1805、WW-U-1808 | 第五章の母（WW-SUB-370）と第八章の母（WW-SUB-385）：娘のもとへ行く母 | SITUATION_VARIATION |
| WW-X-1823 | WW-U-1803、WW-U-1804 | 第三章のネックレスと、第四章のネックレス | UNRESOLVED |

WW-X-9001 to WW-X-9004 were added at the checkpoint WW-CP-01 (2026-12-23). `DISTINCT_REFERENT` is the relation type that WW-GR-0005 (4) adds to the closed list above.

WW-X-1801 to WW-X-1823 were added at the closeout of WW-TX-0006 (2026-12-23); they stand after the checkpoint rows because rows are appended in the order of writing.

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
| WW-OE-0397 | WW-U-0309 | フランが会いたかった人は誰か。会えたのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0313 |
| WW-OE-0398 | WW-U-0309 | フランの国はどこで、どんな地位にあるのか | PARTLY_ADDRESSED | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0315 |
| WW-OE-0399 | WW-U-0309 | 再訪の約束は果たされたか | PARTLY_ADDRESSED | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0329 |
| WW-OE-0400 | WW-U-0309 | 依頼を知った彼女は両親をどう思い、その後何を話したか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0401 | WW-U-0309 | 種明かしの後、彼女が残ると決めた経緯 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0402 | WW-U-0309 | 故郷の魔女たちが断った理由 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0403 | WW-U-0309 | 森の魔女の噂は誰が流し、誰が彼女に伝えたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0404 | WW-U-0309 | 一か月と試験はどこまで設計だったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0405 | WW-U-0309 | 教える必要がないという答えの意味 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0406 | WW-U-0309 | フランの初対面の言葉のうち、どれが騙しだったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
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
| WW-OE-0484 | WW-U-0314 | 語っている今のイレイナは、母と師のことに気づいているか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0485 | WW-U-0314 | 書斎で語られた旅の話は何だったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0486 | WW-U-0314 | 花が降らなければ、黙って去っていたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0487 | WW-U-0314 | 長居をしないという、もとの方針の理由は何か | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0488 | WW-U-0314 | 思い出を避ける考えと、忘れないという約束はどちらが残るか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0489 | WW-U-0314 | また会うという約束は果たされるか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E。WW-X-0329 |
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
| WW-OE-0655 | WW-U-0609 | 二人はまた会うか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E |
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
| WW-OE-0696 | WW-U-0615 | 猫を拒む体質と、猫を避けるという予定は後に言われるか | OPEN | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) E 追記 — WW-TX-0006（2026-12-23）：第六巻第六章で、語り手は「私はネコがだめな体質」〔V06 s028.b0192〕と言い、猫のそばでくしゃみをする〔V06 s028.b0177–0178〕。問いの前の半分（体質が後に言われるか）には、名の段で同じ名の語り手について、答えの候補が出る（WW-X-1814）。後の半分（猫を避けるという予定）には、触れる文がない。第三巻で出された答えの案は、同じ一回の出来事かが決まらないので取り下げられた。ここでは、出来事の同一を使わず、体質が言われることだけを使う。OPEN のまま。 |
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
| WW-OE-0963 | WW-U-0909 | 〈その魔法を自分の所有物に使うことはありませんでした〉の範囲と、第七章の杖 | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
| WW-OE-0964 | WW-U-0909 | 〈声は届かないものです〉という理由づけ | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E 追記 — WW-TX-0006（2026-12-23）：第六巻第四章で、人の姿のほうきは、物の声は家主に届かないと書き〔V06 s022.b0064〕、すぐ後で、届いているのかもしれないと言い〔V06 s022.b0066〕、また、届かないと書く〔V06 s022.b0069〕。向きは物から人へである。章の終わりでは、語り手が、元の姿のほうきに声に出して頼む〔V06 s022.b0206〕。返事はない。届くかどうかは決まらない。OPEN のまま。 |
| WW-OE-0965 | WW-U-0909 | ほうきが再び人の姿で話すか、〈相棒〉と呼ばれるか | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E 2026-12-23、WW-CP-01：WW-X-1221（中）が立つ場合の候補は、人の姿で話すほうき〔V04 s025.b0262〕（WW-R-9072）。OPEN のまま 追記 — WW-TX-0006（2026-12-23）：後の巻の候補：第四巻第九章と第十章（WW-X-1221）に加えて、第六巻第四章〔V06 s020.b0030–0041〕。人の姿で話すという半分は、WW-X-1811 が保たれる時だけ答えられる。〈相棒〉という呼び名は、第六巻でほうきに使われない（語で探した）。OPEN のまま。 |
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
| WW-OE-1003 | WW-U-0914 | 巻（作中の本〈魔女の旅々〉）は多くのイレイナの日記の本か | OPEN | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) E |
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
| WW-OE-1205 | WW-U-1202 | 毒は意図か習慣か | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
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
| WW-OE-1237 | WW-U-1207 | 日記〈魔女の旅々〉と読者の読む語りの関係（E 節） | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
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
| WW-OE-1262 | WW-U-1210 | アムネシアの新しい故郷と、約束の手紙 | OPEN | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) E |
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
| WW-OE-1548 | WW-U-1509 | フランの師匠の名と、作者、母との同一は本巻で名指されない〔外部知識の混入の疑い〕 | OPEN | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) E |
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
| WW-OE-1840 | WW-U-1808 | ヴィヴィアンの責めと、セラの体はどうなるか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1841 | WW-U-1808 | 学園の差は変わるか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1842 | WW-U-1808 | セラはどの道に進むか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1843 | WW-U-1808 | 数年前に着た制服は、どこのものか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |
| WW-OE-1844 | WW-U-1808 | 若返りの薬は残っているか | OPEN | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) E |

Rows WW-OE-0601 to WW-OE-0704: state at the end of WW-MAIN-V02 (s038), 2026-12-21. These are their first states, so no `WW-R` row stands behind them; all are recorded as `OPEN`. The V01 endpoints above keep their 2026-12-13 states: where a V02 unit bears on one of them (WW-OE-0488, 0489, 0490), the route is the V02 edge or annex row named in the V02 reading, and the state is not changed here.

Rows WW-OE-0901 to WW-OE-1012: state at the end of WW-MAIN-V03 (s037), 2026-12-21. These are their first states, so no `WW-R` row stands behind them; all are recorded as `OPEN`. The rows of V01 and V02 above keep their states: where a V03 unit bears on one of them, the route is the V03 edge or annex row named in the V03 reading. WW-OE-0696 and WW-OE-0655 in particular stay as they were (WW-X-0963, 0988); the review withdrew the proposed answer to WW-OE-0696.

Rows WW-OE-1201 to WW-OE-1266: state at the end of WW-MAIN-V04 (s036), 2026-12-21. These are their first states, so no `WW-R` row stands behind them; all are recorded as `OPEN`. Where a later V04 unit bears on a V04 endpoint, the annex row carries a later addition (追記) and the state is still recorded as `OPEN`. The rows of V01 to V03 above keep their states: where a V04 unit bears on one of them (WW-OE-0988, 1000, 1003), the material is recorded in WW-R-1201, 1203 and 1204 of the [evidence register](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER.md), which change no state.

Rows WW-OE-1501 to WW-OE-1557: state at the end of WW-MAIN-V05 (s034), 2026-12-23. These are their first states. Three are recorded as `PARTLY_ADDRESSED` because a later chapter of the same volume answers one part of the question and the reviewer confirmed the edge that carries the answer: WW-OE-1501 and 1502 (whose house, and who the listener is; WW-R-1514) and WW-OE-1506 (who wrote the second letter; WW-R-1524). The rest of each of the three stays open; all others are `OPEN`. The rows of V01 to V04 above keep their states: where a V05 unit bears on one of them (WW-OE-0306, 0466, 0491, 0988, 1003, 1262), the material is recorded in WW-R-1502 to 1506 of the [evidence register](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER.md), which change no state.

Rows WW-OE-1801 to WW-OE-1844: state at the end of WW-MAIN-V06 (s042), 2026-12-23. These are their first states, so no `WW-R` row stands behind them; all are recorded as `OPEN`. The rows of V01 to V05 above keep their states: where a V06 unit bears on one of them (WW-OE-0696, 0964, 0965, 0967, 0991), a dated addition stands in its Routes cell and closes nothing. The full list of the earlier rows that were looked at is in the [transaction record](transactions/WW-TX-0006/WW_TX_0006_TRANSACTION_RECORD.md).

## Knowledge and evidence routes

| Volume | Annex knowledge table | Annex evidence table |
|---|---|---|
| WW-MAIN-V01 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) C（WW-K-0301〜0516） | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) J（WW-E-0301〜0597） |
| WW-MAIN-V02 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) C（WW-K-0601〜0663） | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) J（WW-E-0601〜0814） |
| WW-MAIN-V03 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) C（WW-K-0901〜0956） | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) J（WW-E-0901〜1057） |
| WW-MAIN-V04 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) C（WW-K-1201〜1229） | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) J（WW-E-1201〜1305） |
| WW-MAIN-V05 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) C（WW-K-1501〜1535） | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) J（WW-E-1501〜1617） |
| WW-MAIN-V06 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) C（WW-K-1801〜1832） | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) J（WW-E-1801〜1892） |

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
