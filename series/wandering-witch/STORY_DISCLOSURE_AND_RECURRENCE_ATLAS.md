---
title: "Wandering Witch — Story, Disclosure and Recurrence Atlas"
artifact_id: WW_STORY_ATLAS
artifact_type: story_disclosure_recurrence_atlas
version: "1.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: WW-INITIAL
authority_scope: "Cumulative index of local units, rules and open endpoints, with the full sequence constraints and recurrence edges; the local arguments live in the readings and the unit rows in the annexes"
source_boundary: "WW-MAIN-V01 (WW-WV-0001) only; main volumes 02–25 and the 2014 Upper and Lower editions unadmitted"
created: 2026-11-07
last_updated: 2026-12-13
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

Recurrence relation types are `SAME_REFERENT_CONFIRMED / POSSIBLE_SAME_REFERENT / SAME_EVENT_RETOLD / FORMAL_RHYME / THEMATIC_ANALOGY / SITUATION_VARIATION / LEXICAL_SIMILARITY / UNRESOLVED`. A candidate link cannot be silently promoted because a synthesis prefers continuity. Same title/name or similar social function is insufficient alone.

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
- **Contrary evidence:** 名がない。後日談との前後は、成り立っても決まらない。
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

## Recurrence edges (WW-X)

Rows WW-X-0301 to WW-X-0352 relate units of WW-MAIN-V01. Chapter numbers in them are chapters of that volume, and a section letter after the reading link is a section of that reading. Every edge marked `SAME_REFERENT_CONFIRMED` or `SAME_EVENT_RETOLD` has the reviewer's disposition, recorded in section 6 of the [transaction record](transactions/WW-TX-0001/WW_TX_0001_TRANSACTION_RECORD.md). A `SAME_EVENT_RETOLD` edge settles only that one event is told twice, not which telling is right. An `UNRESOLVED` edge records a link that a reader may want to make and the text does not support. Claims that depend on the edges still marked `POSSIBLE_SAME_REFERENT` for a chapter's narrator are listed in section I 2 of the reading. The annex holds a frozen copy (section L).

### WW-X-0301 — 第二章の語り手とイレイナ

- **Units:** WW-U-0302（WW-SUB-004）と、名のある章（WW-SUB-001）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 昔読んだ本の名が〈ニケの冒険譚〉である〔V01 s012.b0145〕〔V01 s027.b0008〕〔V01 s031.b0003〕。先生と森で修行した〔V01 s012.b0149〕〔V01 s019.b0040〕〔V01 s019.b0267〕。旅の魔女〔V01 s012.b0040–0042〕、三角帽子〔V01 s012.b0009〕、同じ話し方。
- **Meaningful variation:** 第二章の語り手は、自分の噓の理由も、立ち去った理由も説明しない。
- **Counterinstances:** 名も、魔女名も、ほかの章の出来事への言及もない。本は第十四章の国でも人気がある〔V01 s031.b0018〕。
- **Competing grouping:** 別の旅する魔女。本文の足場はない。
- **Confidence:** 高。ただし確認ではない。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。D の WW-U-0302。
- **Allowed scope of generalization:** 第二章を証拠に使う主張には、この条件を添える。

### WW-X-0302 — 第三章・第五章の語り手とイレイナ

- **Units:** WW-U-0303、WW-U-0305（WW-SUB-008）と、WW-U-0308、WW-U-0307（WW-SUB-001）。
- **Relation type:** SAME_REFERENT_CONFIRMED（査読の処分を受けた）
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
- **Evidence of identity or analogy:** 灰色の髪の魔女と、そう、私です、という名乗り〔V01 s014.b0328–0329〕が、第一章〔V01 s009.b0007–0009〕と合う。旅人〔V01 s014.b0100〕、三角帽子〔V01 s014.b0113〕、杖。
- **Meaningful variation:** 地の文の悪態がやや強い。
- **Counterinstances:** 名も、ブローチという語も、ほかの章への言及もない。
- **Competing grouping:** 同じ名乗り方をする別の灰色の髪の魔女。足場はない。
- **Confidence:** 高。確認ではない。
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
- **Competing grouping:** 別の旅する魔女。足場はない。
- **Confidence:** 高。確認ではない。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。
- **Allowed scope of generalization:** 第十章を証拠に使う主張には、この条件を添える。

### WW-X-0309 — 第十一章の語り手とイレイナ

- **Units:** WW-U-0311（WW-SUB-033）と、名のある章（WW-SUB-001）。
- **Relation type:** POSSIBLE_SAME_REFERENT
- **Evidence of identity or analogy:** 灰色の髪、瑠璃色の瞳、星のブローチ〔V01 s025.b0007〕、名乗りの一文〔V01 s025.b0009〕。第十四章の結びの像と、語が重なる〔V01 s031.b0333–0335〕。口絵が、この章の二つの文と名を、同じ面に刷る〔V01 画像 images/00002.jpeg、配置 s002.b0001〕。
- **Meaningful variation:** 名を問われて答えたと書くが、答えを省く〔V01 s025.b0032–0033〕。
- **Counterinstances:** 本文に名がない。口絵は刊行の側の証拠で、本文の根拠とは分けて数える。
- **Competing grouping:** 別の灰色の髪の魔女。足場はない。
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
- **Counterinstances:** 語り手は母を二度、魔道士と呼ぶ〔V01 s009.b0119〕〔V01 s027.b0036〕。本は〈随分と昔の小説〉だと言われる〔V01 s031.b0019〕。結ぶ文はない。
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
- **Meaningful variation:** アベルの手紙は、開けば事情を明かす。ミラロゼの手紙は、開いても書き手の正体を隠す。前者は話の中だけに出て、後者は全文が示される。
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
- **Meaningful variation:** 女性の話は、一人の申告である。時期も、名も、言われない。
- **Counterinstances:** 語り手は、母を思い出さない。ニケの本の話にも、触れない。
- **Competing grouping:** 母の若い頃。よく似た他人。本の中の人との重ね合わせ。
- **Confidence:** 結びつきの確度は低。〔外部知識の混入の疑い〕
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3、F 3。
- **Allowed scope of generalization:** 足りない証拠：名、時期、または母の経歴。結ばない。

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
- **Counterinstances:** 三つの国が同じか、別かを言う文がない。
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
- **Meaningful variation:** 第五章と第八章では、語り手が、めでたくない結末に付ける。第十一章では、女性が、自分の話に付ける。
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
| WW-LW-0344 | WW-U-0313 | 魔女になれば旅に出てよいという家の条件 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0345 | WW-U-0313 | 三つの約束 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0346 | WW-U-0314 | 入国の審査と記録 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0347 | WW-U-0314 | 王立魔法学校の立ち入り禁止 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0348 | WW-U-0314 | 綱と洗濯物による、飛ぶ側の配慮 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |
| WW-LW-0349 | WW-U-0314 | 事情を伏せて連れて来る課外授業 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) D |

## Open endpoint index (WW-OE)

State at the end of WW-MAIN-V01 (s035), 2026-12-13. These are the first states recorded, so no `WW-R` row stands behind them. `PARTLY_ADDRESSED` means that another unit of the same volume bears on the question without settling it; the edge that records this is in the route. An edge routed from an `OPEN` row is only a candidate connection.

| Endpoint | Unit | Label | Current state | Routes |
|---|---|---|---|---|
| WW-OE-0301 | WW-U-0301 | 衝突は事故だったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0302 | WW-U-0301 | サヤはいつ返さないと決めたか。受付での指摘は素朴だったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0303 | WW-U-0301 | 〈最初から疑っていた〉の実態 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0304 | WW-U-0301 | 括弧のない六行はサヤの耳に届いたか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0305 | WW-U-0301 | サヤの好意の性質 | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
| WW-OE-0306 | WW-U-0301 | サヤの妹はなぜ先に帰ったか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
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
| WW-OE-0470 | WW-U-0313 | 父はいつ、どのように同意したのか | OPEN | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) E |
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

## Knowledge and evidence routes

| Volume | Annex knowledge table | Annex evidence table |
|---|---|---|
| WW-MAIN-V01 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) C（WW-K-0301〜0516） | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) J（WW-E-0301〜0597） |

| History ID | Date | Operation | Result |
|---|---|---|---|
| WW-AH-001 | 2026-11-07 | Initialized atlas schemas and segmentation/recurrence gaps | Full local arguments required; zero narrative or recurrence rows |
| WW-AH-002 | 2026-12-11 | Added the routing amendment for the volume register annex | Physical home of unit-local rows changed; schemas' fields unchanged; still zero narrative or recurrence rows |
| WW-AH-003 | 2026-12-13 | Recorded the units, constraints, edges, rules and endpoints of WW-MAIN-V01 (WW-TX-0001) | 14 unit lines; WW-T-0301 to 0314; WW-X-0301 to 0352; 49 rule lines; 191 endpoint lines (none closed); routes to the annex knowledge and evidence tables; schemas and earlier text unchanged |
